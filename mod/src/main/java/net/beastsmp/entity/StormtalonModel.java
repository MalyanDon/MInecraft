package net.beastsmp.entity;

import com.geckolib.animatable.manager.AnimatableManager;
import com.geckolib.animation.AnimationController;
import com.geckolib.animation.RawAnimation;
import net.minecraft.network.syncher.EntityDataAccessor;
import net.minecraft.network.syncher.EntityDataSerializers;
import net.minecraft.network.syncher.SynchedEntityData;
import net.minecraft.world.entity.EntityType;
import net.minecraft.world.entity.Mob;
import net.minecraft.world.level.Level;

import java.util.HashMap;
import java.util.Map;
import java.util.Set;

/**
 * Stormtalon, the griffin of the End: the original Blockbench model and its 19 hand-made animations.
 * The Stormtalon datapack runs the fight on an invisible base (tag st.base) and asks for animations by tagging this
 * body "bsa.<anim>". Changes are triggered (smooth blend, attacks restart); the current looping animation is also
 * synced so players who arrive mid-fight see it.
 */
public class StormtalonModel extends BossModel {
	public static final String[] LOOPS = {"idle", "fly", "glide", "typhoon", "idle_enraged", "walk"};
	public static final String[] ONCE = {"roar", "takeoff", "land", "fireball", "dash", "grab", "wing_slam", "poison_breath",
			"entrance", "phase_shift", "stagger", "claw_swipe"};
	private static final Set<String> LOOP_SET = Set.of(LOOPS);
	private static final Map<String, RawAnimation> RAW = new HashMap<>();
	static {
		for (String a : LOOPS) RAW.put(a, RawAnimation.begin().thenLoop("animation.stormtalon." + a));
		for (String a : ONCE) RAW.put(a, RawAnimation.begin().thenPlay("animation.stormtalon." + a));
		RAW.put("death", RawAnimation.begin().thenPlayAndHold("animation.stormtalon.death"));
	}
	private static final EntityDataAccessor<String> LOOP =
			SynchedEntityData.defineId(StormtalonModel.class, EntityDataSerializers.STRING);

	public StormtalonModel(EntityType<? extends Mob> type, Level level) {
		super(type, level);
	}

	@Override
	protected void defineSynchedData(SynchedEntityData.Builder builder) {
		super.defineSynchedData(builder);
		builder.define(LOOP, "idle");
	}

	@Override protected String bodyTag() { return "st.body"; }
	@Override protected String ownerTag() { return "st.base"; }

	@Override
	protected void playAnim(String name) {
		if (!RAW.containsKey(name)) return;
		if (LOOP_SET.contains(name)) this.entityData.set(LOOP, name);
		this.triggerAnim("anim", name);
	}

	@Override
	public void registerControllers(final AnimatableManager.ControllerRegistrar controllers) {
		AnimationController<StormtalonModel> c = new AnimationController<>("anim", 4,
				test -> test.setAndContinue(RAW.getOrDefault(test.animatable().entityData.get(LOOP), RAW.get("idle"))));
		for (Map.Entry<String, RawAnimation> e : RAW.entrySet()) c.triggerableAnim(e.getKey(), e.getValue());
		controllers.add(c);
	}
}
