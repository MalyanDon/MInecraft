package net.beastsmp.entity;

import com.geckolib.animatable.manager.AnimatableManager;
import com.geckolib.animation.AnimationController;
import com.geckolib.animation.RawAnimation;
import com.geckolib.animation.object.PlayState;
import net.minecraft.world.entity.Entity;
import net.minecraft.world.entity.EntityType;
import net.minecraft.world.entity.LivingEntity;
import net.minecraft.world.entity.Mob;
import net.minecraft.world.level.Level;

/**
 * The animated body of a Moon mob. It rides the mob's vanilla base (which keeps its tested AI: phantom swoops,
 * vex phasing, blaze shots, shulker bullets ...) in place of the old block-display rig, and animates from what the
 * base does: walks while it moves, strikes while it swings. The datapack still handles death effects and loot
 * (tag moon.dcore on the body), and kills it when the base dies.
 */
public class MoonBody extends BossModel {
	private static final RawAnimation IDLE = RawAnimation.begin().thenLoop("misc.idle");
	private static final RawAnimation WALK = RawAnimation.begin().thenLoop("move.walk");
	private static final RawAnimation RUN = RawAnimation.begin().thenLoop("move.run");
	private static final RawAnimation ATTACK = RawAnimation.begin().thenPlay("attack.swing");

	public MoonBody(EntityType<? extends Mob> type, Level level) {
		super(type, level);
	}

	@Override protected String bodyTag() { return "moon.dbody"; }
	@Override protected boolean orphaned() { return !this.isPassenger(); }
	/** a mob riding another mob would normally steer it (like a chicken jockey); the body must never do that */
	@Override public boolean canControlVehicle() { return false; }

	@Override
	public void tick() {
		super.tick();
		if (this.getVehicle() instanceof LivingEntity v) {
			this.setYRot(v.getYRot());
			this.setYBodyRot(v.yBodyRot);
			this.setYHeadRot(v.yBodyRot);
		}
		// Lunar Stalker: near-invisible until you're close
		if (!this.level().isClientSide() && this.tickCount % 5 == 0 && this.getType() == ModEntities.MOON_BODIES.get(2))
			this.setInvisible(this.level().getNearestPlayer(this, 7.0) == null);
	}

	@Override
	public void registerControllers(final AnimatableManager.ControllerRegistrar controllers) {
		controllers.add(new AnimationController<MoonBody>("body", 4, test -> {
			Entity v = test.animatable().getVehicle();
			if (v instanceof LivingEntity le && le.isSwinging()) return test.setAndContinue(ATTACK);
			if (v != null) {
				double dx = v.getX() - v.xo, dz = v.getZ() - v.zo;
				double sp = dx * dx + dz * dz;
				if (sp > 0.03) return test.setAndContinue(RUN);   // > ~0.17 blocks/tick: charging / fleeing
				if (sp > 0.0004) return test.setAndContinue(WALK);
			}
			return test.setAndContinue(IDLE);
		}));
	}
}
