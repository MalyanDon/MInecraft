package net.beastsmp.entity;

import com.geckolib.animatable.GeoEntity;
import com.geckolib.animatable.instance.AnimatableInstanceCache;
import com.geckolib.animatable.manager.AnimatableManager;
import com.geckolib.animation.AnimationController;
import com.geckolib.animation.RawAnimation;
import com.geckolib.animation.object.PlayState;
import com.geckolib.constant.DefaultAnimations;
import com.geckolib.util.GeckoLibUtil;
import net.minecraft.server.level.ServerLevel;
import net.minecraft.world.damagesource.DamageSource;
import net.minecraft.world.damagesource.DamageTypes;
import net.minecraft.world.entity.Entity;
import net.minecraft.world.entity.EntityType;
import net.minecraft.world.entity.Mob;
import net.minecraft.world.entity.ai.attributes.AttributeSupplier;
import net.minecraft.world.entity.ai.attributes.Attributes;
import net.minecraft.world.level.Level;

import java.util.ArrayList;
import java.util.List;

/**
 * The animated body of a datapack-driven boss (World Bosses, Moon bosses).
 * The fight itself (hitbox, health, attacks, phases, bossbar, loot) stays in the Moon datapack on an invisible base mob;
 * this entity is only the model: the datapack teleports it onto the base every tick and plays poses by tagging it
 * "bsa.<pose>" (rest, slam, sweep, cast, spin, dead). Poses blend smoothly; legs walk while it moves.
 * It cannot be hit, pushed or targeted. Spawned by the datapack (tag moon.fp) it removes itself if its boss is gone.
 */
public class BossModel extends Mob implements GeoEntity {
	public static final String[] POSES = {"rest", "dead", "slam", "sweep", "cast", "spin", "spin2", "charge", "vent", "pulse", "open", "tilt",
			"bash", "cleave", "shield", "strike", "laser", "raise", "shatter", "step_l", "step_r", "throw"};
	private final AnimatableInstanceCache geoCache = GeckoLibUtil.createInstanceCache(this);
	private int orphanChecks = 0;

	public BossModel(EntityType<? extends Mob> type, Level level) {
		super(type, level);
		this.setNoAi(true);
		this.setNoGravity(true);
		this.setPermanentlyInvulnerable(true);
		this.setSilent(true);
		this.noPhysics = true;
		this.setPersistenceRequired();
	}

	public static AttributeSupplier.Builder createAttributes() {
		return Mob.createMobAttributes().add(Attributes.MAX_HEALTH, 100.0).add(Attributes.KNOCKBACK_RESISTANCE, 1.0);
	}

	@Override
	public void tick() {
		super.tick();
		// face exactly where the datapack points the boss
		this.setYBodyRot(this.getYRot());
		this.setYHeadRot(this.getYRot());
		if (this.level() instanceof ServerLevel) {
			List<String> play = new ArrayList<>();
			for (String t : this.entityTags()) if (t.startsWith("bsa.")) play.add(t);
			for (String t : play) {
				this.removeTag(t);
				this.playAnim(t.substring(4));
			}
			if (this.entityTags().contains(this.bodyTag()) && this.tickCount % 20 == 0) {
				this.orphanChecks = this.orphaned() ? this.orphanChecks + 1 : 0;
				if (this.orphanChecks >= 5) this.discard();
			}
		}
	}

	/** tag the datapack puts on bodies it spawned (those remove themselves when their boss is gone) */
	protected String bodyTag() { return "moon.fp"; }
	/** tag of the datapack's boss base mob */
	protected String ownerTag() { return "moon.fbase"; }
	/** true while this body has lost its boss (checked once a second; 5 in a row removes it) */
	protected boolean orphaned() {
		return this.level().getEntities(this, this.getBoundingBox().inflate(16), e -> e.entityTags().contains(this.ownerTag())).isEmpty();
	}

	/** server side: play a named animation requested by the datapack */
	protected void playAnim(String name) { this.triggerAnim("pose", "pose." + name); }

	@Override
	public boolean hurtServer(ServerLevel level, DamageSource source, float amount) {
		// only /kill (and the void) removes it; players' weapons hit the boss's real hitbox, not the body
		if (source.is(DamageTypes.GENERIC_KILL) || source.is(DamageTypes.FELL_OUT_OF_WORLD)) { this.discard(); return true; }
		return false;
	}
	@Override public boolean isPickable() { return false; }
	@Override public boolean isPushable() { return false; }
	@Override protected void doPush(Entity entity) {}
	@Override public boolean canBeCollidedWith(Entity other) { return false; }
	@Override public boolean removeWhenFarAway(double distance) { return false; }
	@Override public boolean shouldShowName() { return false; }

	@Override
	public void registerControllers(final AnimatableManager.ControllerRegistrar controllers) {
		controllers.add(DefaultAnimations.genericWalkIdleController());
		AnimationController<BossModel> pose = new AnimationController<>("pose", 5, test -> PlayState.STOP);
		for (String p : POSES) pose.triggerableAnim("pose." + p, RawAnimation.begin().thenPlayAndHold("pose." + p));
		controllers.add(pose);
	}

	@Override
	public AnimatableInstanceCache getAnimatableInstanceCache() {
		return this.geoCache;
	}
}
