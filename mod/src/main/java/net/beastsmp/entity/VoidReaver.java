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
import net.minecraft.network.chat.Component;
import net.minecraft.server.level.ServerLevel;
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
 * - Enrage below 40 % health: faster, slashes more often, lance cooldown halved.
 */
public class VoidReaver extends Monster implements GeoEntity {
	private static final RawAnimation REND = RawAnimation.begin().thenPlay("attack.swing");
	private static final RawAnimation CHARGE = RawAnimation.begin().thenPlay("attack.cast");
	private final AnimatableInstanceCache geoCache = GeckoLibUtil.createInstanceCache(this);

	private int skillTimer = 0;     // seconds-ish counter for the lance
	private int chargeTicks = -1;   // >= 0 while charging the lance
	private Vec3 lanceFrom = Vec3.ZERO, lanceDir = Vec3.ZERO;
	private boolean enraged = false;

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

		if (this.chargeTicks >= 0) { tickCharge(level); return; }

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
			for (double k = 2; k <= 26; k += 2) {
				Vec3 pt = this.lanceFrom.add(this.lanceDir.scale(k));
				level.sendParticles(ParticleTypes.WITCH, pt.x, pt.y, pt.z, 2, 0.05, 0.05, 0.05, 0.0);
			}
		}
		if (this.chargeTicks < 20) return;
		this.chargeTicks = -1;
		level.playSound(null, this.getX(), this.getY(), this.getZ(), SoundEvents.WARDEN_SONIC_BOOM, SoundSource.HOSTILE, 2.0f, 0.7f);
		for (double k = 2; k <= 26; k += 2) {
			Vec3 pt = this.lanceFrom.add(this.lanceDir.scale(k));
			level.sendParticles(ParticleTypes.SONIC_BOOM, pt.x, pt.y, pt.z, 1, 0, 0, 0, 0);
		}
		for (Player p : playersNear(28.0)) {
			Vec3 c = p.position().add(0, p.getBbHeight() / 2, 0);
			Vec3 rel = c.subtract(this.lanceFrom);
			double t = Math.max(0, Math.min(26, rel.dot(this.lanceDir)));
			if (rel.subtract(this.lanceDir.scale(t)).length() <= 1.7)
				p.hurtServer(level, this.damageSources().sonicBoom(this), 10.0f);
		}
	}

	private void enrage(ServerLevel level) {
		this.enraged = true;
		AttributeInstance speed = this.getAttribute(Attributes.MOVEMENT_SPEED);
		if (speed != null) speed.setBaseValue(0.38);
		level.playSound(null, this.getX(), this.getY(), this.getZ(), SoundEvents.WARDEN_ROAR, SoundSource.HOSTILE, 2.0f, 0.7f);
		level.sendParticles(ParticleTypes.SCULK_SOUL, this.getX(), this.getY() + 2, this.getZ(), 40, 1.2, 1, 1.2, 0.05);
		for (Player p : playersNear(32.0))
			p.displayClientMessage(Component.literal("The Void Reaver is enraged!").withStyle(s -> s.withColor(0xAA00AA).withBold(true)), true);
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
