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
	public static final EntityType<BossModel> THORNHEART = boss("thornheart", 6.0f, 9.0f);
	public static final EntityType<BossModel> INFERNAL = boss("infernal", 6.0f, 9.0f);
	public static final EntityType<BossModel> PRIMORDIAL = boss("primordial", 8.0f, 13.0f);
	// Moon bosses
	public static final EntityType<BossModel> HARVESTER = boss("harvester", 6.0f, 7.0f);
	public static final EntityType<BossModel> GRAND_LUNAR = boss("grand_lunar", 6.0f, 10.0f);
	public static final EntityType<BossModel> MONOLITH = boss("monolith", 6.0f, 12.0f);
	public static final EntityType<BossModel> WARDEN = boss("warden", 5.0f, 7.0f);
	public static final EntityType<BossModel> COLOSSUS = boss("colossus", 9.0f, 16.0f);
	public static final List<EntityType<BossModel>> BOSS_MODELS = List.of(THORNHEART, INFERNAL, PRIMORDIAL, HARVESTER, GRAND_LUNAR, MONOLITH, WARDEN, COLOSSUS);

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

	// Stormtalon (End griffin): original Blockbench model + animations; scaled 3.6x by its renderer
	public static final ResourceKey<EntityType<?>> STORMTALON_KEY =
			ResourceKey.create(Registries.ENTITY_TYPE, Identifier.fromNamespaceAndPath(BeastSMP.MOD_ID, "stormtalon"));
	public static final EntityType<StormtalonModel> STORMTALON = Registry.register(BuiltInRegistries.ENTITY_TYPE, STORMTALON_KEY,
			FabricEntityType.Builder.createMob(StormtalonModel::new, MobCategory.MISC, b -> b.defaultAttributes(BossModel::createAttributes))
					.sized(6.0f, 6.0f).clientTrackingRange(16).fireImmune().build(STORMTALON_KEY));

	private ModEntities() {}

	public static void init() {
		Registry.register(BuiltInRegistries.ENTITY_TYPE, VOID_REAVER_KEY, VOID_REAVER);
	}
}
