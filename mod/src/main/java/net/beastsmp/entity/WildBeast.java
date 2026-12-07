package net.beastsmp.entity;

import com.geckolib.animatable.GeoEntity;
import com.geckolib.animatable.instance.AnimatableInstanceCache;
import com.geckolib.animatable.manager.AnimatableManager;
import com.geckolib.animation.AnimationController;
import com.geckolib.animation.RawAnimation;
import com.geckolib.animation.object.PlayState;
import com.geckolib.constant.DefaultAnimations;
import com.geckolib.util.GeckoLibUtil;
import net.minecraft.network.syncher.EntityDataAccessor;
import net.minecraft.network.syncher.EntityDataSerializers;
import net.minecraft.network.syncher.SynchedEntityData;
import net.minecraft.server.level.ServerLevel;
import net.minecraft.sounds.SoundEvent;
import net.minecraft.sounds.SoundEvents;
import net.minecraft.world.damagesource.DamageSource;
import net.minecraft.world.effect.MobEffectInstance;
import net.minecraft.world.effect.MobEffects;
import net.minecraft.world.entity.Entity;
import net.minecraft.world.entity.EntityType;
import net.minecraft.world.entity.LivingEntity;
import net.minecraft.world.entity.ai.attributes.AttributeSupplier;
import net.minecraft.world.entity.ai.attributes.Attributes;
import net.minecraft.world.entity.ai.goal.FloatGoal;
import net.minecraft.world.entity.ai.goal.LeapAtTargetGoal;
import net.minecraft.world.entity.ai.goal.LookAtPlayerGoal;
import net.minecraft.world.entity.ai.goal.MeleeAttackGoal;
import net.minecraft.world.entity.ai.goal.RandomLookAroundGoal;
import net.minecraft.world.entity.ai.goal.WaterAvoidingRandomStrollGoal;
import net.minecraft.world.entity.ai.goal.target.HurtByTargetGoal;
import net.minecraft.world.entity.ai.goal.target.NearestAttackableTargetGoal;
import net.minecraft.world.entity.monster.Monster;
import net.minecraft.world.entity.player.Player;
import net.minecraft.world.level.Level;

/**
 * A Wild Earth animal (lion, tiger, rhino, cobra ...). Real pathfinding and hitbox; the Wild Earth datapack still owns
 * spawning, caps, despawn, loot and the special moves (pounce, charge, roar ...) through the #wild:bases tag.
 * The datapack's "wild.sp" tag (stalking / standing / hood up / chest beat) plays the animal's special pose.
 */
public class WildBeast extends Monster implements GeoEntity {
	public enum Kind {
		LION("lion", 50, 8, 0.33, 0.6, 32, 0, "crouch", true, false, true),
		LIONESS("lioness", 40, 7, 0.36, 0.5, 32, 0, "crouch", true, false, true),
		TIGER("tiger", 55, 9, 0.34, 0.6, 32, 0, "crouch", true, false, false),
		HIPPO("hippo", 80, 10, 0.27, 0.9, 20, 2.0, null, false, false, false),
		RHINO("rhino", 90, 10, 0.25, 1.0, 24, 2.0, null, false, false, false),
		GRIZZLY("grizzly", 70, 10, 0.27, 0.8, 24, 1.2, "stand", false, false, false),
		GORILLA("gorilla", 60, 11, 0.28, 0.8, 20, 1.2, "beat", false, true, false),
		COBRA("cobra", 16, 4, 0.30, 0.0, 16, 0, "hood", false, false, false),
		SCORPION("scorpion", 30, 5, 0.32, 0.2, 24, 0, null, false, false, false);

		public final String id, special;
		final double hp, dmg, speed, kbRes, follow, attackKb;
		final boolean leaps, neutral, pack;
		Kind(String id, double hp, double dmg, double speed, double kbRes, double follow, double attackKb, String special,
			 boolean leaps, boolean neutral, boolean pack) {
			this.id = id; this.hp = hp; this.dmg = dmg; this.speed = speed; this.kbRes = kbRes; this.follow = follow;
			this.attackKb = attackKb; this.special = special; this.leaps = leaps; this.neutral = neutral; this.pack = pack;
		}
	}

	private static final EntityDataAccessor<Boolean> SPECIAL = SynchedEntityData.defineId(WildBeast.class, EntityDataSerializers.BOOLEAN);
	private final AnimatableInstanceCache geoCache = GeckoLibUtil.createInstanceCache(this);
	/** filled at registration; the kind must come from the type because Mob's constructor builds the goals before our fields exist */
	public static final java.util.Map<EntityType<?>, Kind> KIND_BY_TYPE = new java.util.HashMap<>();

	public WildBeast(EntityType<? extends Monster> type, Level level) {
		super(type, level);
		this.xpReward = 10;
	}

	public Kind kind() { return KIND_BY_TYPE.get(this.getType()); }

	public static AttributeSupplier.Builder attributes(Kind k) {
		AttributeSupplier.Builder b = Monster.createMonsterAttributes()
				.add(Attributes.MAX_HEALTH, k.hp).add(Attributes.ATTACK_DAMAGE, k.dmg).add(Attributes.MOVEMENT_SPEED, k.speed)
				.add(Attributes.KNOCKBACK_RESISTANCE, k.kbRes).add(Attributes.FOLLOW_RANGE, k.follow)
				.add(Attributes.STEP_HEIGHT, 1.1);
		if (k.attackKb > 0) b.add(Attributes.ATTACK_KNOCKBACK, k.attackKb);
		return b;
	}

	@Override
	protected void defineSynchedData(SynchedEntityData.Builder builder) {
		super.defineSynchedData(builder);
		builder.define(SPECIAL, false);
	}

	@Override
	protected void registerGoals() {
		this.goalSelector.addGoal(0, new FloatGoal(this));
		if (this.kind().leaps) this.goalSelector.addGoal(2, new LeapAtTargetGoal(this, 0.42f));
		this.goalSelector.addGoal(3, new MeleeAttackGoal(this, 1.2, true));
		this.goalSelector.addGoal(6, new WaterAvoidingRandomStrollGoal(this, 0.8));
		this.goalSelector.addGoal(7, new LookAtPlayerGoal(this, Player.class, 10.0f));
		this.goalSelector.addGoal(8, new RandomLookAroundGoal(this));
		HurtByTargetGoal hurt = new HurtByTargetGoal(this);
		if (this.kind().pack) hurt.setAlertOthers();
		this.targetSelector.addGoal(1, hurt);
		if (!this.kind().neutral) this.targetSelector.addGoal(2, new NearestAttackableTargetGoal<>(this, Player.class, true));
	}

	@Override
	public void tick() {
		super.tick();
		if (this.level() instanceof ServerLevel && this.tickCount % 5 == 0) {
			boolean sp = this.kind().special != null && (this.entityTags().contains("wild.sp")
					|| (this.kind() == Kind.GORILLA && this.getTarget() != null && this.tickCount % 100 < 25));
			if (sp != this.entityData.get(SPECIAL)) this.entityData.set(SPECIAL, sp);
		}
	}

	@Override
	public boolean doHurtTarget(ServerLevel level, Entity target) {
		boolean hit = super.doHurtTarget(level, target);
		if (hit && target instanceof LivingEntity living) {
			if (this.kind() == Kind.COBRA) living.addEffect(new MobEffectInstance(MobEffects.POISON, 160, 1), this);
			if (this.kind() == Kind.SCORPION) {
				living.addEffect(new MobEffectInstance(MobEffects.POISON, 100, 0), this);
				living.addEffect(new MobEffectInstance(MobEffects.SLOWNESS, 100, 1), this);
			}
		}
		return hit;
	}

	@Override protected SoundEvent getAmbientSound() { return null; }
	@Override protected SoundEvent getHurtSound(DamageSource source) {
		return switch (this.kind()) {
			case LION, LIONESS, TIGER -> SoundEvents.HOGLIN_HURT;
			case HIPPO, RHINO -> SoundEvents.RAVAGER_HURT;
			case GRIZZLY, GORILLA -> SoundEvents.POLAR_BEAR_HURT;
			case COBRA -> SoundEvents.SILVERFISH_HURT;
			case SCORPION -> SoundEvents.SPIDER_HURT;
		};
	}
	@Override protected SoundEvent getDeathSound() {
		return switch (this.kind()) {
			case LION, LIONESS, TIGER -> SoundEvents.HOGLIN_DEATH;
			case HIPPO, RHINO -> SoundEvents.RAVAGER_DEATH;
			case GRIZZLY, GORILLA -> SoundEvents.POLAR_BEAR_DEATH;
			case COBRA -> SoundEvents.SILVERFISH_DEATH;
			case SCORPION -> SoundEvents.SPIDER_DEATH;
		};
	}
	@Override public float getVoicePitch() { return super.getVoicePitch() * 0.75f; }

	@Override
	public void registerControllers(final AnimatableManager.ControllerRegistrar controllers) {
		controllers.add(DefaultAnimations.genericWalkIdleController());
		controllers.add(DefaultAnimations.genericAttackAnimation(DefaultAnimations.ATTACK_SWING));
		if (this.kind().special != null) {
			RawAnimation pose = RawAnimation.begin().thenPlayAndHold("pose." + this.kind().special);
			controllers.add(new AnimationController<WildBeast>("special", 4,
					test -> test.animatable().entityData.get(SPECIAL) ? test.setAndContinue(pose) : PlayState.STOP));
		}
	}

	@Override
	public AnimatableInstanceCache getAnimatableInstanceCache() {
		return this.geoCache;
	}
}
