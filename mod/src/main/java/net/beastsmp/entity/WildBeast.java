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
import net.minecraft.world.entity.MoverType;
import net.minecraft.world.entity.ai.control.SmoothSwimmingLookControl;
import net.minecraft.world.entity.ai.control.SmoothSwimmingMoveControl;
import net.minecraft.world.entity.ai.goal.FloatGoal;
import net.minecraft.world.entity.ai.goal.RandomStrollGoal;
import net.minecraft.world.entity.ai.goal.RandomSwimmingGoal;
import net.minecraft.world.entity.ai.navigation.AmphibiousPathNavigation;
import net.minecraft.world.entity.ai.navigation.PathNavigation;
import net.minecraft.world.entity.ai.navigation.WaterBoundPathNavigation;
import net.minecraft.world.level.pathfinder.PathType;
import net.minecraft.world.phys.Vec3;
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
	/** follow = territory: how close you must get before it notices you (and how far it chases) */
	public enum Kind {
		LION("lion", 50, 8, 0.33, 0.6, 14, 0, "crouch", true, false, true),
		LIONESS("lioness", 40, 7, 0.36, 0.5, 14, 0, "crouch", true, false, true),
		TIGER("tiger", 55, 9, 0.34, 0.6, 16, 0, "crouch", true, false, false),
		HIPPO("hippo", 80, 10, 0.27, 0.9, 10, 2.0, null, false, false, false),
		RHINO("rhino", 90, 10, 0.25, 1.0, 12, 2.0, null, false, false, false),
		GRIZZLY("grizzly", 70, 10, 0.27, 0.8, 12, 1.2, "stand", false, false, false),
		GORILLA("gorilla", 60, 11, 0.28, 0.8, 16, 1.2, "beat", false, true, false),
		COBRA("cobra", 16, 4, 0.30, 0.0, 7, 0, "hood", false, false, false),
		SCORPION("scorpion", 30, 5, 0.32, 0.2, 9, 0, null, false, false, false),
		// water: 1 = water only, 2 = amphibious
		SHARK("shark", 60, 9, 1.6, 1.0, 20, 0, null, false, false, false, 1),
		KRAKEN("kraken", 400, 14, 1.15, 1.0, 32, 0, null, false, false, false, 1),
		CROCODILE("crocodile", 50, 8, 0.48, 0.5, 10, 0, "lurk", false, false, false, 2);

		public final String id, special;
		final double hp, dmg, speed, kbRes, follow, attackKb;
		final boolean leaps, neutral, pack;
		final int water;
		Kind(String id, double hp, double dmg, double speed, double kbRes, double follow, double attackKb, String special,
			 boolean leaps, boolean neutral, boolean pack) {
			this(id, hp, dmg, speed, kbRes, follow, attackKb, special, leaps, neutral, pack, 0);
		}
		Kind(String id, double hp, double dmg, double speed, double kbRes, double follow, double attackKb, String special,
			 boolean leaps, boolean neutral, boolean pack, int water) {
			this.id = id; this.hp = hp; this.dmg = dmg; this.speed = speed; this.kbRes = kbRes; this.follow = follow;
			this.attackKb = attackKb; this.special = special; this.leaps = leaps; this.neutral = neutral; this.pack = pack; this.water = water;
		}
	}

	private static final EntityDataAccessor<Boolean> SPECIAL = SynchedEntityData.defineId(WildBeast.class, EntityDataSerializers.BOOLEAN);
	private static final EntityDataAccessor<Boolean> AGGRO = SynchedEntityData.defineId(WildBeast.class, EntityDataSerializers.BOOLEAN);
	private static final EntityDataAccessor<Boolean> SITTING = SynchedEntityData.defineId(WildBeast.class, EntityDataSerializers.BOOLEAN);
	/** redesigned (v2) models: own run, signature moves and attack animations */
	public static final java.util.Set<String> V2 = java.util.Set.of("lion", "lioness", "tiger", "hippo", "rhino", "grizzly", "gorilla", "cobra", "scorpion", "crocodile", "kraken", "shark");
	/** set by a move once it has landed its hit (pounce) */
	public boolean moveHit;
	/** direction locked at the start of a charge */
	public net.minecraft.world.phys.Vec3 moveDir = net.minecraft.world.phys.Vec3.ZERO;
	/** players already hit by the current move (shockwaves, charges) */
	public final java.util.Set<Integer> hitIds = new java.util.HashSet<>();
	/** marked spots for telegraphed attacks (tentacle eruptions, leap landing) */
	public final java.util.List<Vec3> marks = new java.util.ArrayList<>();
	/** ticks of spacing (circling / backing off) after a move */
	public int recover;
	private boolean raged;
	private final AnimatableInstanceCache geoCache = GeckoLibUtil.createInstanceCache(this);
	/** filled at registration; the kind must come from the type because Mob's constructor builds the goals before our fields exist */
	public static final java.util.Map<EntityType<?>, Kind> KIND_BY_TYPE = new java.util.HashMap<>();

	public WildBeast(EntityType<? extends Monster> type, Level level) {
		super(type, level);
		this.xpReward = this.kind() == Kind.KRAKEN ? 150 : 10;
		if (this.kind().water > 0) {
			this.moveControl = this.kind().water == 1 ? new SmoothSwimmingMoveControl(this, 85, 10, 0.02f, 0.1f, true)   // dolphin
					: new SmoothSwimmingMoveControl(this, 85, 10, 0.2f, 0.5f, false);                    // axolotl-like
			this.lookControl = new SmoothSwimmingLookControl(this, 10);
			this.setPathfindingMalus(PathType.WATER, 0.0f);
		}
	}

	@Override
	protected PathNavigation createNavigation(Level level) {
		Kind k = this.kind();
		if (k != null && k.water == 1) return new WaterBoundPathNavigation(this, level);
		if (k != null && k.water == 2) return new AmphibiousPathNavigation(this, level);
		return super.createNavigation(level);
	}

	@Override public boolean canBreatheUnderwater() { return this.kind().water > 0; }
	@Override public boolean isPushedByFluid() { return this.kind().water == 0; }

	@Override
	public void travel(Vec3 input) {
		if (this.kind().water > 0 && this.isInWater()) {
			this.moveRelative(this.getSpeed(), input);
			this.move(MoverType.SELF, this.getDeltaMovement());
			this.setDeltaMovement(this.getDeltaMovement().scale(0.9));
			if (this.getTarget() == null) this.setDeltaMovement(this.getDeltaMovement().add(0.0, -0.005, 0.0));
		} else super.travel(input);
	}

	public Kind kind() { return KIND_BY_TYPE.get(this.getType()); }

	// ================================================================ taming & riding (rhino, grizzly, shark)
	// Owner and state live in entity tags (saved with the entity, no extra save code):
	//   beast.tamed, beast.owner.<uuid>, beast.stay. Tamed beasts lose "wild.animal" so the Wild datapack never despawns them.
	public static boolean tameable(Kind k) { return k == Kind.RHINO || k == Kind.GRIZZLY || k == Kind.SHARK; }
	private int calm;
	private java.util.UUID calmFor, ownerCache;

	public boolean isTamed() { return this.entityTags().contains("beast.tamed"); }

	public java.util.UUID ownerId() {
		if (this.ownerCache == null) for (String t : this.entityTags())
			if (t.startsWith("beast.owner.")) { try { this.ownerCache = java.util.UUID.fromString(t.substring(12)); } catch (IllegalArgumentException ignored) { } }
		return this.ownerCache;
	}

	public Player owner() {
		java.util.UUID id = ownerId();
		return id == null ? null : this.level().getPlayerByUUID(id);
	}

	private boolean isFood(net.minecraft.world.item.ItemStack s) {
		return switch (this.kind()) {
			case RHINO -> s.is(net.minecraft.world.item.Items.HAY_BLOCK) || s.is(net.minecraft.world.item.Items.WHEAT);
			case GRIZZLY -> s.is(net.minecraft.world.item.Items.HONEY_BOTTLE) || s.is(net.minecraft.world.item.Items.SALMON)
					|| s.is(net.minecraft.world.item.Items.SWEET_BERRIES) || s.is(net.minecraft.world.item.Items.HONEYCOMB);
			case SHARK -> s.is(net.minecraft.world.item.Items.COD) || s.is(net.minecraft.world.item.Items.SALMON)
					|| s.is(net.minecraft.world.item.Items.TROPICAL_FISH);
			default -> false;
		};
	}

	/** 1 in N per feed; the rhino likes hay blocks best */
	private int tameOdds(net.minecraft.world.item.ItemStack s) {
		return switch (this.kind()) {
			case RHINO -> s.is(net.minecraft.world.item.Items.HAY_BLOCK) ? 4 : 10;
			case GRIZZLY -> s.is(net.minecraft.world.item.Items.HONEY_BOTTLE) || s.is(net.minecraft.world.item.Items.HONEYCOMB) ? 4 : 6;
			default -> 6;
		};
	}

	private static String title(String id) { return Character.toUpperCase(id.charAt(0)) + id.substring(1); }

	private void say(Player p, String text, int color) {
		if (p instanceof net.minecraft.server.level.ServerPlayer sp)
			sp.sendSystemMessage(net.minecraft.network.chat.Component.literal(text).withColor(color), true);
	}

	@Override
	protected net.minecraft.world.InteractionResult mobInteract(Player player, net.minecraft.world.InteractionHand hand) {
		net.minecraft.world.item.ItemStack stack = player.getItemInHand(hand);
		if (!tameable(this.kind())) return super.mobInteract(player, hand);
		if (!(this.level() instanceof ServerLevel sl)) return isFood(stack) || this.isTamed() ? net.minecraft.world.InteractionResult.SUCCESS : super.mobInteract(player, hand);
		if (this.isTamed()) {
			if (!player.getUUID().equals(ownerId())) { say(player, "This " + title(this.kind().id) + " only answers to its owner", 0xFF7755); return net.minecraft.world.InteractionResult.FAIL; }
			if (isFood(stack) && this.getHealth() < this.getMaxHealth()) {
				stack.consume(1, player);
				this.triggerAnim("eat", "eat");
				this.heal(8f);
				sl.sendParticles(net.minecraft.core.particles.ParticleTypes.HEART, this.getX(), this.getY() + this.getBbHeight(), this.getZ(), 3, 0.4, 0.3, 0.4, 0);
				return net.minecraft.world.InteractionResult.SUCCESS;
			}
			if (player.isShiftKeyDown()) {
				boolean stay = !this.entityTags().contains("beast.stay");
				if (stay) this.addTag("beast.stay"); else this.removeTag("beast.stay");
				this.getNavigation().stop();
				say(player, title(this.kind().id) + (stay ? ": staying here" : ": following you"), 0x9FE07A);
				return net.minecraft.world.InteractionResult.SUCCESS;
			}
			if (!this.isVehicle() && !player.isPassenger()) {
				this.setTarget(null);
				this.getNavigation().stop();
				player.startRiding(this);
				return net.minecraft.world.InteractionResult.SUCCESS;
			}
			return net.minecraft.world.InteractionResult.PASS;
		}
		if (!isFood(stack)) return super.mobInteract(player, hand);
		if (this.kind() == Kind.SHARK && !this.isInWater()) return net.minecraft.world.InteractionResult.PASS;
		stack.consume(1, player);
		this.calm = 200;
		this.calmFor = player.getUUID();
		if (this.getTarget() == player) this.setTarget(null);
		this.heal(4f);
		this.triggerAnim("eat", "eat");
		this.playSound(SoundEvents.FOX_EAT, 1.0f, 0.7f);
		if (this.getRandom().nextInt(tameOdds(stack)) == 0) {
			this.addTag("beast.tamed");
			this.addTag("beast.owner." + player.getUUID());
			this.ownerCache = player.getUUID();
			this.removeTag("wild.animal");
			this.removeTag("wild.new");
			this.setPersistenceRequired();
			this.setTarget(null);
			this.setCustomName(net.minecraft.network.chat.Component.literal(player.getName().getString() + "'s " + title(this.kind().id)).withColor(0xFFD27A));
			sl.sendParticles(net.minecraft.core.particles.ParticleTypes.HEART, this.getX(), this.getY() + this.getBbHeight(), this.getZ(), 12, 0.6, 0.4, 0.6, 0);
			this.playSound(SoundEvents.PLAYER_LEVELUP, 1.0f, 0.8f);
			say(player, "Tamed! Right-click to ride, sneak + right-click to make it stay or follow", 0x9FE07A);
		} else {
			sl.sendParticles(net.minecraft.core.particles.ParticleTypes.SMOKE, this.getX(), this.getY() + this.getBbHeight(), this.getZ(), 6, 0.4, 0.3, 0.4, 0.02);
			say(player, "The " + title(this.kind().id) + " calms down for a moment... keep feeding it", 0xD8C48A);
		}
		return net.minecraft.world.InteractionResult.SUCCESS;
	}

	@Override
	public boolean canAttack(LivingEntity target) {
		if (target instanceof Player p) {
			if (this.isTamed()) return false;
			if (this.calm > 0 && p.getUUID().equals(this.calmFor)) return false;
		}
		if (target instanceof WildBeast wb && this.isTamed() && wb.isTamed() && java.util.Objects.equals(wb.ownerId(), this.ownerId())) return false;
		return super.canAttack(target);
	}

	@Override
	public boolean hurtServer(ServerLevel level, DamageSource source, float amount) {
		if (source.getEntity() instanceof Player p) {
			if (p.getUUID().equals(this.calmFor)) this.calm = 0;   // hitting it while it eats breaks the calm
			if (this.isTamed() && p.getUUID().equals(ownerId()) && !p.isCreative()) return false;   // no friendly fire from the owner
		}
		if (this.isTamed() && this.getFirstPassenger() != null && source.getEntity() == this.getFirstPassenger()) return false;
		return super.hurtServer(level, source, amount);
	}

	@Override
	public LivingEntity getControllingPassenger() {
		if (this.getFirstPassenger() instanceof Player p) return p;
		return super.getControllingPassenger();
	}

	@Override
	protected void tickRidden(Player player, Vec3 input) {
		super.tickRidden(player, input);
		this.setRot(player.getYRot(), this.kind() == Kind.SHARK ? player.getXRot() * 0.5f : 0f);
		this.yRotO = this.yBodyRot = this.yHeadRot = this.getYRot();
	}

	@Override
	protected Vec3 getRiddenInput(Player player, Vec3 input) {
		float side = player.xxa * 0.5f, fwd = player.zza;
		if (fwd <= 0f) fwd *= 0.3f;
		if (this.kind() == Kind.SHARK && this.isInWater()) {
			// steer up and down by looking: the shark dives where you look
			double pitch = Math.toRadians(player.getXRot());
			return new Vec3(side, -Math.sin(pitch) * fwd, Math.cos(pitch) * fwd);
		}
		return new Vec3(side, 0.0, fwd);
	}

	@Override
	protected float getRiddenSpeed(Player player) {
		float base = (float) this.getAttributeValue(Attributes.MOVEMENT_SPEED);
		if (this.kind() == Kind.SHARK) return this.isInWater() ? base * 0.03f : base * 0.05f;
		return base * (this.kind() == Kind.RHINO ? 1.05f : 1.0f);
	}

	@Override
	public boolean isPreventingPlayerRest(ServerLevel level, Player player) { return !this.isTamed() && super.isPreventingPlayerRest(level, player); }

	@Override
	public boolean removeWhenFarAway(double distance) { return !this.isTamed() && super.removeWhenFarAway(distance); }

	/** server tick for tamed beasts: follow / stay, defend the owner, rider perks */
	private void tamedTick(ServerLevel sl) {
		if (this.getTarget() instanceof Player) this.setTarget(null);
		boolean sitting = this.entityTags().contains("beast.stay") && !this.isVehicle() && this.getTarget() == null && !this.isInWater();
		if (sitting != this.entityData.get(SITTING)) this.entityData.set(SITTING, sitting);
		Player owner = owner();
		if (this.isVehicle()) {
			this.getNavigation().stop();
			this.setTarget(null);
			if (this.kind() == Kind.SHARK && this.getFirstPassenger() instanceof Player rider && this.tickCount % 20 == 0)
				rider.addEffect(new MobEffectInstance(MobEffects.CONDUIT_POWER, 60, 0, true, false, true));
			return;
		}
		if (this.entityTags().contains("beast.stay")) { this.getNavigation().stop(); return; }
		if (owner == null || owner.level() != this.level() || owner.isSpectator()) return;
		if (this.tickCount % 20 == 0) {
			LivingEntity foe = owner.getLastHurtByMob();
			if (foe == null || foe == this || !foe.isAlive()) foe = owner.getLastHurtMob();
			if (foe != null && foe != this && foe.isAlive() && !(foe instanceof Player) && this.canAttack(foe) && foe.distanceToSqr(this) < 24 * 24
					&& foe.getType().getCategory() == net.minecraft.world.entity.MobCategory.MONSTER)
				this.setTarget(foe);
		}
		if (this.getTarget() != null) return;
		double d = this.distanceToSqr(owner);
		boolean ownerOk = this.kind() == Kind.SHARK ? owner.isInWater() : owner.onGround();
		if (d > 28 * 28 && ownerOk) {
			this.teleportTo(owner.getX(), owner.getY(), owner.getZ());
			this.getNavigation().stop();
		} else if (d > 7 * 7 && this.tickCount % 10 == 0) this.getNavigation().moveTo(owner, 1.15);
		else if (d < 3 * 3) this.getNavigation().stop();
	}

	public static AttributeSupplier.Builder attributes(Kind k) {
		AttributeSupplier.Builder b = Monster.createMonsterAttributes()
				.add(Attributes.MAX_HEALTH, k.hp).add(Attributes.ATTACK_DAMAGE, k.dmg).add(Attributes.MOVEMENT_SPEED, k.speed)
				.add(Attributes.KNOCKBACK_RESISTANCE, k.kbRes).add(Attributes.FOLLOW_RANGE, k.follow)
				.add(Attributes.STEP_HEIGHT, 1.1);
		if (k.attackKb > 0) b.add(Attributes.ATTACK_KNOCKBACK, k.attackKb);
		if (k == Kind.KRAKEN) b.add(Attributes.ARMOR, 14.0).add(Attributes.ARMOR_TOUGHNESS, 8.0);
		return b;
	}

	@Override
	protected void defineSynchedData(SynchedEntityData.Builder builder) {
		super.defineSynchedData(builder);
		builder.define(SPECIAL, false);
		builder.define(AGGRO, false);
		builder.define(SITTING, false);
	}

	@Override
	protected void registerGoals() {
		if (this.kind().water == 0) this.goalSelector.addGoal(0, new FloatGoal(this));
		if (!BeastMoves.movesFor(this.kind()).isEmpty()) this.goalSelector.addGoal(1, new BeastMoves.MovesGoal(this));
		else if (this.kind().leaps) this.goalSelector.addGoal(2, new LeapAtTargetGoal(this, 0.42f));
		if (BeastMoves.spacing(this.kind()) != BeastMoves.Spacing.NONE) this.goalSelector.addGoal(2, new BeastMoves.SpacingGoal(this));
		this.goalSelector.addGoal(3, new MeleeAttackGoal(this, 1.2, true));
		if (this.kind().water > 0) this.goalSelector.addGoal(5, new RandomSwimmingGoal(this, 1.0, 10));
		if (this.kind().water != 1) this.goalSelector.addGoal(6, this.kind().water == 2 ? new RandomStrollGoal(this, 0.8) : new WaterAvoidingRandomStrollGoal(this, 0.8));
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
		if (this.calm > 0) this.calm--;
		if (this.level() instanceof ServerLevel tsl && this.isTamed()) tamedTick(tsl);
		else if (this.calm > 0 && this.getTarget() instanceof Player p && p.getUUID().equals(this.calmFor)) this.setTarget(null);
		if (this.level() instanceof ServerLevel && this.tickCount % 5 == 0) {
			boolean sp = this.kind().special != null && (this.entityTags().contains("wild.sp")
					|| (this.kind() == Kind.GORILLA && this.getTarget() != null && this.tickCount % 100 < 25));
			if (sp != this.entityData.get(SPECIAL)) this.entityData.set(SPECIAL, sp);
			boolean aggro = this.getTarget() != null;
			if (!this.raged && this.getHealth() < this.getMaxHealth() * 0.5f && this.level() instanceof ServerLevel sl) {
				this.raged = true;   // rage: faster, and the rage-only moves unlock (see BeastMoves)
				this.addEffect(new MobEffectInstance(MobEffects.SPEED, 20 * 600, 0));
				sl.sendParticles(net.minecraft.core.particles.ParticleTypes.ANGRY_VILLAGER, this.getX(), this.getY() + this.getBbHeight(), this.getZ(), 8, 0.6, 0.4, 0.6, 0);
				SoundEvent hs = this.getHurtSound(this.damageSources().generic());
				if (hs != null) sl.playSound(null, this.getX(), this.getY(), this.getZ(), hs, net.minecraft.sounds.SoundSource.HOSTILE, 2.0f, 0.5f);
			}
			if (aggro != this.entityData.get(AGGRO)) this.entityData.set(AGGRO, aggro);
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
			case SHARK -> SoundEvents.GUARDIAN_HURT;
			case KRAKEN -> SoundEvents.SQUID_HURT;
			case CROCODILE -> SoundEvents.TURTLE_HURT;
		};
	}
	@Override protected SoundEvent getDeathSound() {
		return switch (this.kind()) {
			case LION, LIONESS, TIGER -> SoundEvents.HOGLIN_DEATH;
			case HIPPO, RHINO -> SoundEvents.RAVAGER_DEATH;
			case GRIZZLY, GORILLA -> SoundEvents.POLAR_BEAR_DEATH;
			case COBRA -> SoundEvents.SILVERFISH_DEATH;
			case SCORPION -> SoundEvents.SPIDER_DEATH;
			case SHARK -> SoundEvents.GUARDIAN_DEATH;
			case KRAKEN -> SoundEvents.SQUID_DEATH;
			case CROCODILE -> SoundEvents.TURTLE_DEATH;
		};
	}
	@Override public float getVoicePitch() { return super.getVoicePitch() * 0.75f; }

	@Override
	public void registerControllers(final AnimatableManager.ControllerRegistrar controllers) {
		if (V2.contains(this.kind().id)) {
			RawAnimation idle = RawAnimation.begin().thenLoop("misc.idle"), walk = RawAnimation.begin().thenLoop("move.walk"),
					run = RawAnimation.begin().thenLoop("move.run"), swim = RawAnimation.begin().thenLoop("misc.swim"),
					sit = RawAnimation.begin().thenPlay("misc.sit_down").thenLoop("misc.sit");
			boolean swims = this.kind() != Kind.SHARK && this.kind() != Kind.KRAKEN && this.kind() != Kind.COBRA && this.kind() != Kind.SCORPION;
			controllers.add(new AnimationController<WildBeast>("base", 4, test -> {
				WildBeast b = test.animatable();
				if (swims && b.isInWater() && !b.onGround()) return test.setAndContinue(swim);
				if (b.entityData.get(SITTING)) return test.setAndContinue(sit);
				if (!test.isMoving()) return test.setAndContinue(idle);
				return test.setAndContinue(b.entityData.get(AGGRO) || b.isVehicle() ? run : walk);
			}));
			AnimationController<WildBeast> eat = new AnimationController<>("eat", 2, test -> PlayState.STOP);
			eat.triggerableAnim("eat", RawAnimation.begin().thenPlay("misc.eat"));
			controllers.add(eat);
		} else controllers.add(DefaultAnimations.genericWalkIdleController());
		if (!BeastMoves.movesFor(this.kind()).isEmpty()) {
			AnimationController<WildBeast> mv = new AnimationController<>("moves", 3, test -> PlayState.STOP);
			for (String a : BeastMoves.animsFor(this.kind())) mv.triggerableAnim(a, RawAnimation.begin().thenPlay("attack." + a));
			controllers.add(mv);
		}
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
