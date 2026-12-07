package net.beastsmp.client;

import com.geckolib.renderer.GeoEntityRenderer;
import com.geckolib.renderer.layer.builtin.AutoGlowingGeoLayer;
import net.beastsmp.entity.ModEntities;
import net.fabricmc.api.ClientModInitializer;
import net.fabricmc.fabric.api.client.rendering.v1.EntityRendererRegistry;

public final class BeastSMPClient implements ClientModInitializer {
	@Override
	public void onInitializeClient() {
		EntityRendererRegistry.register(ModEntities.VOID_REAVER,
				context -> new GeoEntityRenderer<>(context, ModEntities.VOID_REAVER).withRenderLayer(AutoGlowingGeoLayer::new));
	}
}
