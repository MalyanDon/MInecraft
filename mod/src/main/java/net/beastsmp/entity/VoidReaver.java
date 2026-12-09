package net.beastsmp.entity;

import com.geckolib.animatable.GeoEntity;
import com.geckolib.animatable.instance.AnimatableInstanceCache;
import com.geckolib.animatable.manager.AnimatableManager;
import com.geckolib.animation.AnimationController;
import com.geckolib.animation.RawAnimation;
import com.geckolib.animation.object.PlayState;
import com.geckolib.constant.DefaultAnimations;
import com.geckolib.util.GeckoLibUtil;
import net.minecraft.core.particles.ParticleTypes;
import net.minecraft.server.level.ServerBossEvent;
import net.minecraft.server.level.ServerLevel;
import net.minecraft.server.level.ServerPlayer;
import net.minecraft.world.BossEvent;
import net.minecraft.world.damagesource.DamageSource;
import net.minecraft.sounds.SoundEvent;
import net.minecraft.sounds.SoundEvents;
import net.minecraft.sounds.SoundSource;
import net.minecraft.world.effect.MobEffectInstance;
import net.minecraft.world.effect.MobEffects;
import net.minecraft.world.entity.EntityType;
import net.minecraft.world.entity.LivingEntity;
import net.minecraft.world.entity.ai.attributes.AttributeInstance;
import net.minecraft.world.entity.ai.attributes.AttributeSupplier;
import net.minecraft.world.entity.ai.attributes.Attributes;
import net.minecraft.world.entity.ai.goal.FloatGoal;
import net.minecraft.world.entity.ai.goal.LookAtPlayerGoal;
import net.minecraft.world.entity.ai.goal.MeleeAttackGoal;
import net.minecraft.world.entity.ai.goal.RandomLookAroundGoal;
import net.minecraft.world.entity.ai.goal.WaterAvoidingRandomStrollGoal;
import net.minecraft.world.entity.ai.goal.target.HurtByTargetGoal;
import net.minecraft.world.entity.ai.goal.target.NearestAttackableTargetGoal;
import net.minecraft.world.entity.monster.Monster;
import net.minecraft.world.entity.player.Player;
import net.minecraft.world.level.Level;
import net.minecraft.world.phys.Vec3;

import java.util.List;

/**
 * Void Reaver: endgame Moon apex predator.
 * - Void Rend: slash on everyone within 4 blocks; armour-piercing (sonic boom damage) + Wither.
 * - Void Lance: 1 s telegraphed charge (aim locked at the start, purple sparks show the line), then a beam: armour-piercing.
 *   Side-step during the charge to dodge it.
 * - Enrage below 40 % health: faster, slashes more often, lance cooldown halved, triple lance, Void Pull.
 * - Void Blink: keep your distance for 3 s and it tears through space and appears behind you (sculk marks the spot).
 * - Void Pull (enraged): a ring of reversed portal light, then everyone within 12 blocks is dragged in and rent.
 * - Stagger: 10 % of its health in 3 s and it reels for 2.5 s, taking +50 % damage.
 * - Boss bar while it hunts.
 */
public class VoidReaver extends Monster implements GeoEntity {
	private static final RawAnimation REND = RawAnimation.begin().thenPlay("attack.swing");
	private static final RawAnimation CHARGE = RawAnimation.begin().thenPlay("attack.cast");
	private final AnimatableInstanceCache geoCache = GeckoLibUtil.createInstanceCache(this);

	private int skillTimer = 0;     // seconds-ish counter for the lance
	private int chargeTicks = -1;   // >= 0 while charging the lance
	private Vec3 lanceFrom = Vec3.ZERO, lanceDir = Vec3.ZERO;
	private boolean enraged = false;
	private int lances = 1;           // 3 when enraged: a fan of beams
	private int farTicks = 0, blinkCd = 0, blinkTicks = -1, pullCd = 0, pullTicks = -1;
	private Vec3 blinkTo = Vec3.ZERO;
	private int stagger = 0, staggerImmune = 0, windowTicks = 0;
	private float windowDamage = 0;
	private final ServerBossEvent bossEvent = (ServerBossEvent) new ServerBossEvent(java.util.UUID.randomUUID(),
			net.minecraft.network.chat.Component.literal("Void Reaver").withStyle(net.minecraft.ChatFormatting.DARK_PURPLE),
			BossEvent.BossBarColor.PURPLE, BossEvent.BossBarOverlay.NOTCHED_10).setDarkenScreen(true);

	public VoidReaver(EntityType<? extends Monster> type, Level level) {
		super(type, level);
		this.xpReward = 60;
	}

	public static AttributeSupplier.Builder createAttributes() {
		return Monster.createMonsterAttributes()
				.add(Attributes.MAX_HEALTH, 320.0)
				.add(Attributes.ATTACK_DAMAGE, 9.0)
				.add(Attributes.MOVEMENT_SPEED, 0.30)
				.add(Attributes.ARMOR, 10.0)
				.add(Attributes.KNOCKBACK_RESISTANCE, 1.0)
				.add(Attributes.ATTACK_KNOCKBACK, 0.2)
				.add(Attributes.FOLLOW_RANGE, 40.0);
	}

	@Override
	protected void registerGoals() {
		this.goalSelector.addGoal(0, new FloatGoal(this));
		this.goalSelector.addGoal(2, new MeleeAttackGoal(this, 1.15, false));
		this.goalSelector.addGoal(6, new WaterAvoidingRandomStrollGoal(this, 0.8));
		this.goalSelector.addGoal(7, new LookAtPlayerGoal(this, Player.class, 16.0f));
		this.goalSelector.addGoal(8, new RandomLookAroundGoal(this));
		this.targetSelector.addGoal(1, new HurtByTargetGoal(this));
		this.targetSelector.addGoal(2, new NearestAttackableTargetGoal<>(this, Player.class, true));
	}

	private List<Player> playersNear(double r) {
		return this.level().getEntitiesOfClass(Player.class, this.getBoundingBox().inflate(r),
				p -> p.isAlive() && !p.isCreative() && !p.isSpectator() && p.distanceTo(this) <= r);
	}

	@Override
	protected void customServerAiStep(ServerLevel level) {
		super.customServerAiStep(level);

		if (!this.enraged && this.getHealth() < this.getMaxHealth() * 0.4f) enrage(level);
		this.bossEvent.setProgress(this.getHealth() / this.getMaxHealth());
		this.bossEvent.setVisible(this.getTarget() instanceof Player);
		if (this.blinkCd > 0) this.blinkCd--;
		if (this.pullCd > 0) this.pullCd--;
		if (this.staggerImmune > 0) this.staggerImmune--;
		if (++this.windowTicks >= 60) { this.windowTicks = 0; this.windowDamage = 0; }

		if (this.stagger > 0) {          // reeling: no skills, no movement
			this.stagger--;
			this.getNavigation().stop();
			this.setDeltaMovement(this.getDeltaMovement().multiply(0, 1, 0));
			if (this.stagger % 4 == 0) level.sendParticles(ParticleTypes.CRIT, this.getX(), this.getY() + 3, this.getZ(), 6, 0.6, 0.3, 0.6, 0.2);
			return;
		}
		if (this.chargeTicks >= 0) { tickCharge(level); return; }
		if (this.blinkTicks >= 0) { tickBlink(level); return; }
		if (this.pullTicks >= 0) { tickPull(level); return; }

		LivingEntity tgt = this.getTarget();
		if (tgt instanceof Player && tgt.distanceTo(this) > 12) this.farTicks++; else this.farTicks = 0;
		if (tgt instanceof Player && this.farTicks >= 60 && this.blinkCd == 0) { startBlink(level, tgt); return; }
		if (this.enraged && tgt instanceof Player && this.pullCd == 0 && tgt.distanceTo(this) < 11) { startPull(level); return; }

		if (this.tickCount % 20 != 0) return;
		this.skillTimer++;
		LivingEntity target = this.getTarget();

		// Void Rend
		if (!playersNear(4.0).isEmpty() && this.random.nextFloat() < (this.enraged ? 0.75f : 0.5f)) rend(level);

		// Void Lance
		int cooldown = this.enraged ? 4 : 8;
		if (target instanceof Player && this.skillTimer >= cooldown) {
			double d = target.distanceTo(this);
			if (d >= 6 && d <= 26) {
				this.skillTimer = 0;
				this.chargeTicks = 0;
				this.lanceFrom = this.position().add(0, 2.0, 0);
				this.lanceDir = target.getEyePosition().subtract(this.lanceFrom).normalize();
				this.triggerAnim("skills", "charge");
				level.playSound(null, this.getX(), this.getY(), this.getZ(), SoundEvents.WARDEN_SONIC_CHARGE, SoundSource.HOSTILE, 2.0f, 0.8f);
			}
		}
		if (this.random.nextFloat() < 0.08f)
			level.playSound(null, this.getX(), this.getY(), this.getZ(), SoundEvents.WARDEN_AMBIENT, SoundSource.HOSTILE, 1.5f, 0.6f);
	}

	private void rend(ServerLevel level) {
		this.triggerAnim("skills", "rend");
		level.sendParticles(ParticleTypes.SWEEP_ATTACK, this.getX(), this.getY() + 1.5, this.getZ(), 6, 1.5, 0.4, 1.5, 0.0);
		level.sendParticles(ParticleTypes.REVERSE_PORTAL, this.getX(), this.getY() + 1.5, this.getZ(), 30, 1.5, 0.6, 1.5, 0.2);
		level.playSound(null, this.getX(), this.getY(), this.getZ(), SoundEvents.WARDEN_ATTACK_IMPACT, SoundSource.HOSTILE, 1.4f, 0.7f);
		for (Player p : playersNear(4.0)) {
			p.hurtServer(level, this.damageSources().sonicBoom(this), 6.0f);
			p.addEffect(new MobEffectInstance(MobEffects.WITHER, 60, 1));
		}
	}

	private void tickCharge(ServerLevel level) {
		this.chargeTicks++;
		if (this.chargeTicks % 4 == 0) {
			for (Vec3 dir : lanceDirs()) for (double k = 2; k <= 26; k += 2) {
				Vec3 pt = this.lanceFrom.add(dir.scale(k));
				level.sendParticles(ParticleTypes.WITCH, pt.x, pt.y, pt.z, 2, 0.05, 0.05, 0.05, 0.0);
			}
		}
		if (this.chargeTicks < 20) return;
		this.chargeTicks = -1;
		level.playSound(null, this.getX(), this.getY(), this.getZ(), SoundEvents.WARDEN_SONIC_BOOM, SoundSource.HOSTILE, 2.0f, 0.7f);
		for (Vec3 dir : lanceDirs()) {
			for (double k = 2; k <= 26; k += 2) {
				Vec3 pt = this.lanceFrom.add(dir.scale(k));
				level.sendParticles(ParticleTypes.SONIC_BOOM, pt.x, pt.y, pt.z, 1, 0, 0, 0, 0);
			}
			for (Player p : playersNear(28.0)) {
				Vec3 c = p.position().add(0, p.getBbHeight() / 2, 0);
				Vec3 rel = c.subtract(this.lanceFrom);
				double t = Math.max(0, Math.min(26, rel.dot(dir)));
				if (rel.subtract(dir.scale(t)).length() <= 1.7)
					p.hurtServer(level, this.damageSources().sonicBoom(this), 10.0f);
			}
		}
	}

	/** the lance, plus two side beams 22 degrees out when enraged */
	private List<Vec3> lanceDirs() {
		if (this.lances < 3) return List.of(this.lanceDir);
		return List.of(this.lanceDir, this.lanceDir.yRot((float) Math.toRadians(22)), this.lanceDir.yRot((float) Math.toRadians(-22)));
	}

	// ---------------------------------------------------------------- Void Blink: appears behind a player who keeps away
	private void startBlink(ServerLevel level, LivingEntity tgt) {
		this.farTicks = 0;
		this.blinkCd = this.enraged ? 120 : 200;
		this.blinkTicks = 0;
		Vec3 back = tgt.getLookAngle().multiply(1, 0, 1);
		back = back.lengthSqr() > 1e-4 ? back.normalize() : new Vec3(0, 0, 1);
		this.blinkTo = tgt.position().subtract(back.scale(2.5));
		this.getNavigation().stop();
		level.playSound(null, this.getX(), this.getY(), this.getZ(), SoundEvents.ENDERMAN_SCREAM, SoundSource.HOSTILE, 1.6f, 0.5f);
		level.sendParticles(ParticleTypes.REVERSE_PORTAL, this.getX(), this.getY() + 1.5, this.getZ(), 60, 0.8, 1.2, 0.8, 0.1);
	}

	private void tickBlink(ServerLevel level) {
		this.blinkTicks++;
		this.setDeltaMovement(Vec3.ZERO);
		level.sendParticles(ParticleTypes.SCULK_SOUL, this.blinkTo.x, this.blinkTo.y + 0.2, this.blinkTo.z, 3, 0.5, 0.1, 0.5, 0.01);
		if (this.blinkTicks < 12) return;
		this.blinkTicks = -1;
		// never blink into a wall: fall back to the spot beside the target
		if (!level.noCollision(this, this.getBoundingBox().move(this.blinkTo.subtract(this.position())))) {
			LivingEntity t = this.getTarget();
			if (t == null) return;
			this.blinkTo = t.position();
		}
		level.sendParticles(ParticleTypes.REVERSE_PORTAL, this.getX(), this.getY() + 1.5, this.getZ(), 60, 0.8, 1.2, 0.8, 0.1);
		this.teleportTo(this.blinkTo.x, this.blinkTo.y, this.blinkTo.z);
		level.playSound(null, this.getX(), this.getY(), this.getZ(), SoundEvents.ENDERMAN_TELEPORT, SoundSource.HOSTILE, 1.6f, 0.5f);
		level.sendParticles(ParticleTypes.PORTAL, this.getX(), this.getY() + 1.5, this.getZ(), 80, 0.8, 1.2, 0.8, 0.3);
		if (this.getTarget() != null) this.lookAt(this.getTarget(), 360f, 360f);
		rend(level);
	}

	// ---------------------------------------------------------------- Void Pull (enraged)
	private void startPull(ServerLevel level) {
		this.pullCd = 240;
		this.pullTicks = 0;
		this.triggerAnim("skills", "charge");
		level.playSound(null, this.getX(), this.getY(), this.getZ(), SoundEvents.WARDEN_ROAR, SoundSource.HOSTILE, 1.8f, 1.2f);
	}

	private void tickPull(ServerLevel level) {
		this.pullTicks++;
		this.getNavigation().stop();
		if (this.pullTicks <= 16 && this.pullTicks % 3 == 0) {
			for (int i = 0; i < 40; i++) {
				double a = Math.PI * 2 * i / 40;
				level.sendParticles(ParticleTypes.REVERSE_PORTAL, this.getX() + Math.cos(a) * 12, this.getY() + 0.2, this.getZ() + Math.sin(a) * 12, 1, 0, 0.05, 0, 0);
			}
		}
		if (this.pullTicks > 16 && this.pullTicks <= 26) {
			for (Player p : playersNear(12.5)) {
				Vec3 d = this.position().subtract(p.position()).multiply(1, 0, 1);
				if (d.lengthSqr() < 4) continue;
				d = d.normalize().scale(0.55);
				p.push(d.x, 0.02, d.z);
				p.syncVelocity = true;
			}
			if (this.pullTicks % 3 == 0) level.sendParticles(ParticleTypes.PORTAL, this.getX(), this.getY() + 1, this.getZ(), 60, 4, 0.5, 4, -1.5);
		}
		if (this.pullTicks >= 28) { this.pullTicks = -1; rend(level); }
	}

	// ---------------------------------------------------------------- stagger + boss bar
	@Override
	public boolean hurtServer(ServerLevel level, DamageSource source, float amount) {
		if (this.stagger > 0) amount *= 1.5f;
		boolean hit = super.hurtServer(level, source, amount);
		if (hit) {
			this.windowDamage += amount;
			if (this.stagger == 0 && this.staggerImmune == 0 && this.windowDamage >= this.getMaxHealth() * 0.10f) {
				this.stagger = 50;
				this.staggerImmune = 400;
				this.windowDamage = 0;
				this.chargeTicks = -1; this.blinkTicks = -1; this.pullTicks = -1;
				level.playSound(null, this.getX(), this.getY(), this.getZ(), SoundEvents.ANVIL_LAND, SoundSource.HOSTILE, 1.2f, 0.5f);
			}
		}
		return hit;
	}

	@Override
	public void startSeenByPlayer(ServerPlayer player) {
		super.startSeenByPlayer(player);
		this.bossEvent.addPlayer(player);
	}

	@Override
	public void stopSeenByPlayer(ServerPlayer player) {
		super.stopSeenByPlayer(player);
		this.bossEvent.removePlayer(player);
	}

	private void enrage(ServerLevel level) {
		this.enraged = true;
		AttributeInstance speed = this.getAttribute(Attributes.MOVEMENT_SPEED);
		if (speed != null) speed.setBaseValue(0.38);
		this.lances = 3;
		level.playSound(null, this.getX(), this.getY(), this.getZ(), SoundEvents.WARDEN_ROAR, SoundSource.HOSTILE, 2.0f, 0.7f);
		level.sendParticles(ParticleTypes.SCULK_SOUL, this.getX(), this.getY() + 2, this.getZ(), 40, 1.2, 1, 1.2, 0.05);
	}

	@Override protected SoundEvent getAmbientSound() { return null; }
	@Override protected SoundEvent getHurtSound(net.minecraft.world.damagesource.DamageSource source) { return SoundEvents.WARDEN_HURT; }
	@Override protected SoundEvent getDeathSound() { return SoundEvents.WARDEN_DEATH; }

	@Override
	public void registerControllers(final AnimatableManager.ControllerRegistrar controllers) {
		controllers.add(DefaultAnimations.genericWalkIdleController());
		controllers.add(DefaultAnimations.genericAttackAnimation(DefaultAnimations.ATTACK_SWING));
		controllers.add(new AnimationController<VoidReaver>("skills", test -> PlayState.STOP)
				.triggerableAnim("rend", REND)
				.triggerableAnim("charge", CHARGE));
	}

	@Override
	public AnimatableInstanceCache getAnimatableInstanceCache() {
		return this.geoCache;
	}
}
