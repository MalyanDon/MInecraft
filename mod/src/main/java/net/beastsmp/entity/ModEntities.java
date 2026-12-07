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

import java.util.List;

public final class ModEntities {
	public static final ResourceKey<EntityType<?>> VOID_REAVER_KEY =
			ResourceKey.create(Registries.ENTITY_TYPE, Identifier.fromNamespaceAndPath(BeastSMP.MOD_ID, "void_reaver"));

	public static final EntityType<VoidReaver> VOID_REAVER = FabricEntityType.Builder
			.createMob(VoidReaver::new, MobCategory.MONSTER, builder -> builder.defaultAttributes(VoidReaver::createAttributes))
			.sized(2.4f, 3.6f)
			.clientTrackingRange(10)
			.fireImmune()
			.build(VOID_REAVER_KEY);

	// animated bodies for the datapack bosses (World Bosses)
	public static final EntityType<BossModel> THORNHEART = boss("thornheart", 3.0f, 9.0f);
	public static final EntityType<BossModel> INFERNAL = boss("infernal", 3.0f, 9.0f);
	public static final EntityType<BossModel> PRIMORDIAL = boss("primordial", 4.0f, 13.0f);
	public static final List<EntityType<BossModel>> BOSS_MODELS = List.of(THORNHEART, INFERNAL, PRIMORDIAL);

	private static EntityType<BossModel> boss(String id, float w, float h) {
		ResourceKey<EntityType<?>> key = ResourceKey.create(Registries.ENTITY_TYPE, Identifier.fromNamespaceAndPath(BeastSMP.MOD_ID, id));
		EntityType<BossModel> type = FabricEntityType.Builder
				.createMob(BossModel::new, MobCategory.MISC, builder -> builder.defaultAttributes(BossModel::createAttributes))
				.sized(w, h)
				.clientTrackingRange(16)
				.fireImmune()
				.build(key);
		return Registry.register(BuiltInRegistries.ENTITY_TYPE, key, type);
	}

	private ModEntities() {}

	public static void init() {
		Registry.register(BuiltInRegistries.ENTITY_TYPE, VOID_REAVER_KEY, VOID_REAVER);
	}
}
