package net.beastsmp.entity;

import net.beastsmp.BeastSMP;
import net.fabricmc.fabric.api.object.builder.v1.entity.FabricEntityType;
import net.minecraft.core.Registry;
import net.minecraft.core.registries.BuiltInRegistries;
import net.minecraft.core.registries.Registries;
import net.minecraft.resources.Identifier;
import net.minecraft.resources.ResourceKey;
import net.minecraft.world.entity.EntityType;
import net.minecraft.world.entity.MobCategory;

public final class ModEntities {
	public static final ResourceKey<EntityType<?>> VOID_REAVER_KEY =
			ResourceKey.create(Registries.ENTITY_TYPE, Identifier.fromNamespaceAndPath(BeastSMP.MOD_ID, "void_reaver"));

	public static final EntityType<VoidReaver> VOID_REAVER = FabricEntityType.Builder
			.createMob(VoidReaver::new, MobCategory.MONSTER, builder -> builder.defaultAttributes(VoidReaver::createAttributes))
			.sized(2.4f, 3.6f)
			.clientTrackingRange(10)
			.fireImmune()
			.build(VOID_REAVER_KEY);

	private ModEntities() {}

	public static void init() {
		Registry.register(BuiltInRegistries.ENTITY_TYPE, VOID_REAVER_KEY, VOID_REAVER);
	}
}
