package net.beastsmp.item;

import net.beastsmp.BeastSMP;
import net.fabricmc.fabric.api.itemgroup.v1.ItemGroupEvents;
import net.minecraft.core.Registry;
import net.minecraft.core.registries.BuiltInRegistries;
import net.minecraft.core.registries.Registries;
import net.minecraft.resources.Identifier;
import net.minecraft.resources.ResourceKey;
import net.minecraft.world.food.FoodProperties;
import net.minecraft.world.item.CreativeModeTabs;
import net.minecraft.world.item.Item;
import net.minecraft.world.item.Rarity;

import java.util.LinkedHashMap;
import java.util.Map;

/**
 * Beast SMP drops: real items with their own textures (not renamed vanilla items).
 * Armour, weapons and dishes made from them are data-driven recipes (data/beastsmp/recipe).
 */
public final class ModItems {
	public static final Map<String, Item> ITEMS = new LinkedHashMap<>();

	private static final String[] MATERIALS = {"lion_pelt", "tiger_pelt", "bear_hide", "bear_claw", "silverback_fur", "thick_hide",
			"rhino_horn", "hippo_tusk", "croc_scale", "shark_tooth", "shark_fin", "kraken_beak", "kraken_ink", "cobra_fang", "venom_gland",
			"scorpion_stinger", "chitin_plate"};

	private ModItems() {}

	private static Item reg(String id, Item.Properties props) {
		ResourceKey<Item> key = ResourceKey.create(Registries.ITEM, Identifier.fromNamespaceAndPath(BeastSMP.MOD_ID, id));
		Item item = Registry.register(BuiltInRegistries.ITEM, key, new Item(props.setId(key)));
		ITEMS.put(id, item);
		return item;
	}

	private static void food(String id, int nutrition, float saturation) {
		reg(id, new Item.Properties().food(new FoodProperties.Builder().nutrition(nutrition).saturationModifier(saturation).build()));
	}

	public static void init() {
		for (String id : MATERIALS) {
			Item.Properties p = new Item.Properties();
			if (id.equals("kraken_beak") || id.equals("kraken_ink")) p = p.rarity(Rarity.RARE);
			reg(id, p);
		}
		food("raw_savanna_meat", 3, 0.3f);
		food("savanna_steak", 9, 0.9f);
		food("raw_bear_haunch", 4, 0.3f);
		food("roast_bear_haunch", 10, 0.9f);
		food("raw_croc_tail", 3, 0.3f);
		food("grilled_croc_tail", 8, 0.8f);
		food("raw_shark_steak", 3, 0.3f);
		food("seared_shark_steak", 8, 0.8f);
		food("raw_tentacle", 2, 0.2f);
		food("calamari", 7, 0.7f);

		ItemGroupEvents.modifyEntriesEvent(CreativeModeTabs.INGREDIENTS).register(entries -> {
			for (String id : MATERIALS) entries.accept(ITEMS.get(id));
		});
		ItemGroupEvents.modifyEntriesEvent(CreativeModeTabs.FOOD_AND_DRINKS).register(entries -> {
			for (Map.Entry<String, Item> e : ITEMS.entrySet()) if (e.getKey().contains("meat") || e.getKey().contains("steak")
					|| e.getKey().contains("haunch") || e.getKey().contains("tail") || e.getKey().contains("tentacle") || e.getKey().equals("calamari"))
				entries.accept(e.getValue());
		});
	}
}
