package net.beastsmp.client;

import com.geckolib.renderer.GeoEntityRenderer;
import com.geckolib.renderer.layer.builtin.AutoGlowingGeoLayer;
import net.beastsmp.entity.BossModel;
import net.beastsmp.entity.ModEntities;
import net.beastsmp.entity.MoonBody;
import net.beastsmp.entity.WildBeast;
import net.minecraft.world.entity.EntityType;
import net.fabricmc.api.ClientModInitializer;
import net.fabricmc.fabric.api.client.rendering.v1.EntityRendererRegistry;

public final class BeastSMPClient implements ClientModInitializer {
	@Override
	public void onInitializeClient() {
		EntityRendererRegistry.register(ModEntities.VOID_REAVER,
				context -> new GeoEntityRenderer<>(context, ModEntities.VOID_REAVER).withRenderLayer(AutoGlowingGeoLayer::new));
		for (EntityType<WildBeast> type : ModEntities.WILD.values())
			EntityRendererRegistry.register(type, context -> new GeoEntityRenderer<>(context, type).withRenderLayer(AutoGlowingGeoLayer::new));
		for (EntityType<MoonBody> type : ModEntities.MOON_BODIES)
			EntityRendererRegistry.register(type, context -> new GeoEntityRenderer<>(context, type).withRenderLayer(AutoGlowingGeoLayer::new));
		EntityRendererRegistry.register(ModEntities.STORMTALON,
				context -> new GeoEntityRenderer<>(context, ModEntities.STORMTALON).withScale(3.6f));
		for (EntityType<BossModel> type : ModEntities.BOSS_MODELS)
			EntityRendererRegistry.register(type, context -> new GeoEntityRenderer<>(context, type).withRenderLayer(AutoGlowingGeoLayer::new));
	}
}
