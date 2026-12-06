# Stage C: biomes + rare materials + gear. exec()'d by build_moon.py (shares fn/jdump/recipe/structure_nbt/crater/OUT/...).
# Items use op-only base items (players can't craft, place or otherwise obtain them), so recipes can't be cheated.
import random as _rnd

# ===================================================================================  items
def _item(base, model, name, color, key, lore, rarity="rare", glint=False, extra=""):
    return (f'minecraft:{base}[minecraft:item_model="minecraft:{model}",minecraft:item_name={{text:"{name}",color:"{color}"}},'
            f'minecraft:rarity="{rarity}",minecraft:custom_data={{moon:{{{key}:1b}}}},minecraft:max_stack_size=64,'
            + ("minecraft:enchantment_glint_override=true," if glint else "")
            + f'minecraft:lore=[{{text:"{lore}",color:"gray",italic:false}}]{extra}]')
def _comp(model, name, color, key, lore, rarity="rare", glint=False):
    c = {"minecraft:item_model": f"minecraft:{model}", "minecraft:item_name": {"text": name, "color": color}, "minecraft:rarity": rarity,
         "minecraft:custom_data": {"moon": {key: True}}, "minecraft:max_stack_size": 64,
         "minecraft:lore": [{"text": lore, "color": "gray", "italic": False}]}
    if glint: c["minecraft:enchantment_glint_override"] = True
    return c
MATS = {
    "raw_lunarite": ("chain_command_block", "echo_shard", "Raw Lunarite", "light_purple", "Deep Moon crystal. Blast it into scrap.", "rare", False),
    "lunarite_scrap": ("test_instance_block", "netherite_scrap", "Lunarite Scrap", "light_purple", "4 scrap + 4 gold = 1 Lunarite Ingot", "rare", False),
    "lunarite_ingot": ("repeating_command_block", "netherite_ingot", "Lunarite Ingot", "light_purple", "The strongest metal on the Moon", "epic", True),
    "he3": ("command_block_minecart", "prismarine_crystals", "Helium-3 Crystal", "aqua", "Fusion fuel. Upgrade template for Lunarite gear.", "epic", True),
    "meteorite": ("test_block", "raw_iron", "Meteorite Iron", "gold", "Fell from the sky during a meteor shower", "rare", False),
}
ITEM = {k: _item(b, m, n, c, k, l, r, g) for k, (b, m, n, c, l, r, g) in MATS.items()}
COMP = {k: _comp(m, n, c, k, l, r, g) for k, (b, m, n, c, l, r, g) in MATS.items()}
BASE = {k: v[0] for k, v in MATS.items()}
def res(k, n=1): return {"id": f"minecraft:{BASE[k]}", "count": n, "components": COMP[k]}

recipe("lunarite_scrap_blast", {"type": "minecraft:blasting", "category": "misc", "ingredient": "minecraft:chain_command_block",
       "result": res("lunarite_scrap"), "experience": 2.0, "cookingtime": 200})
recipe("lunarite_scrap_smelt", {"type": "minecraft:smelting", "category": "misc", "ingredient": "minecraft:chain_command_block",
       "result": res("lunarite_scrap"), "experience": 2.0, "cookingtime": 400})
recipe("lunarite_ingot", {"type": "minecraft:crafting_shapeless", "category": "misc",
       "ingredients": ["minecraft:test_instance_block"] * 4 + ["minecraft:gold_ingot"] * 4, "result": res("lunarite_ingot")})

# Lunarite gear: smithing table, template = Helium-3 Crystal, addition = Lunarite Ingot
def mods(*m): return [{"type": f"minecraft:{t}", "id": f"moon:lun_{t.split(':')[-1]}_{slot}", "amount": a, "operation": "add_value", "slot": slot} for t, a, slot in m]
GEAR = [
    ("lun_sword", "netherite_sword", "Lunarite Sword", mods(("attack_damage", 10, "mainhand"), ("attack_speed", -2.4, "mainhand")), "Hits harder than netherite"),
    ("lun_pickaxe", "netherite_pickaxe", "Lunarite Pickaxe", mods(("attack_damage", 6, "mainhand"), ("attack_speed", -2.8, "mainhand"), ("mining_efficiency", 18, "mainhand")), "Mines Lunarite like butter"),
    ("lun_axe", "netherite_axe", "Lunarite Axe", mods(("attack_damage", 11, "mainhand"), ("attack_speed", -3.0, "mainhand"), ("mining_efficiency", 12, "mainhand")), ""),
    ("lun_shovel", "netherite_shovel", "Lunarite Shovel", mods(("attack_damage", 6.5, "mainhand"), ("attack_speed", -3.0, "mainhand"), ("mining_efficiency", 14, "mainhand")), ""),
]
for key, base, name, am, lore in GEAR:
    comps = {"minecraft:item_name": {"text": name, "color": "light_purple"}, "minecraft:rarity": "epic", "minecraft:custom_data": {"moon": {"lunarite": True}},
             "minecraft:attribute_modifiers": am}
    if lore: comps["minecraft:lore"] = [{"text": lore, "color": "gray", "italic": False}]
    recipe(key, {"type": "minecraft:smithing_transform", "template": "minecraft:command_block_minecart", "base": f"minecraft:{base}",
                 "addition": "minecraft:repeating_command_block", "result": {"id": f"minecraft:{base}", "count": 1, "components": comps}})
# Lunarite spacesuit (flare-proof when complete) and Lunarite Space Helmet (600 s of air)
SUITL = [("lsuit_chest", "leather_chestplate", "chest", "Lunarite Suit Torso", 9, 3), ("lsuit_legs", "leather_leggings", "legs", "Lunarite Suit Leggings", 7, 3),
         ("lsuit_boots", "leather_boots", "feet", "Lunarite Suit Boots", 4, 3)]
for key, base, slot, name, arm, tough in SUITL:
    comps = {"minecraft:item_name": {"text": name, "color": "light_purple"}, "minecraft:rarity": "epic", "minecraft:dyed_color": 6040215,
             "minecraft:custom_data": {"moon": {"suit": True, "lsuit": True}}, "minecraft:enchantment_glint_override": True,
             "minecraft:attribute_modifiers": [{"type": "minecraft:armor", "id": f"moon:lsuit_{slot}", "amount": arm, "operation": "add_value", "slot": slot},
                                               {"type": "minecraft:armor_toughness", "id": f"moon:lsuit_t_{slot}", "amount": tough, "operation": "add_value", "slot": slot}],
             "minecraft:lore": [{"text": "Full Lunarite suit + helmet: solar flares can't hurt you", "color": "gray", "italic": False}],
             "minecraft:tooltip_display": {"hidden_components": ["minecraft:dyed_color"]}}
    recipe(key, {"type": "minecraft:smithing_transform", "template": "minecraft:command_block_minecart", "base": f"minecraft:{base}",
                 "addition": "minecraft:repeating_command_block", "result": {"id": f"minecraft:{base}", "count": 1, "components": comps}})
recipe("lsuit_helmet", {"type": "minecraft:smithing_transform", "template": "minecraft:command_block_minecart", "base": "minecraft:structure_block",
       "addition": "minecraft:repeating_command_block", "result": {"id": "minecraft:structure_block", "count": 1, "components": {
           "minecraft:item_model": "minecraft:tinted_glass", "minecraft:equippable": {"slot": "head", "swappable": True}, "minecraft:max_stack_size": 1,
           "minecraft:item_name": {"text": "Lunarite Space Helmet", "color": "light_purple"}, "minecraft:rarity": "epic",
           "minecraft:custom_data": {"moon": {"helmet": True, "lhelm": True}}, "minecraft:enchantment_glint_override": True,
           "minecraft:attribute_modifiers": [{"type": "minecraft:armor", "id": "moon:lhelm", "amount": 4, "operation": "add_value", "slot": "head"}],
           "minecraft:lore": [{"text": "Holds 10 minutes of air (600 s)", "color": "gray", "italic": False}]}}})
# Meteorite Pickaxe: 3 Meteorite Iron + 2 sticks
recipe("meteorite_pickaxe", {"type": "minecraft:crafting_shaped", "category": "equipment", "pattern": ["MMM", " S ", " S "],
       "key": {"M": "minecraft:test_block", "S": "minecraft:stick"}, "result": {"id": "minecraft:diamond_pickaxe", "count": 1, "components": {
           "minecraft:item_name": {"text": "Meteorite Pickaxe", "color": "gold"}, "minecraft:rarity": "rare", "minecraft:custom_data": {"moon": {"metpick": True}},
           "minecraft:attribute_modifiers": [{"type": "minecraft:attack_damage", "id": "moon:met_dmg", "amount": 5, "operation": "add_value", "slot": "mainhand"},
                                             {"type": "minecraft:attack_speed", "id": "moon:met_spd", "amount": -2.8, "operation": "add_value", "slot": "mainhand"},
                                             {"type": "minecraft:mining_efficiency", "id": "moon:met_eff", "amount": 10, "operation": "add_value", "slot": "mainhand"}],
           "minecraft:lore": [{"text": "Counts as a diamond pickaxe for Lunarite", "color": "gray", "italic": False}]}}})
STAGE_C_RECIPES = ["lunarite_scrap_blast", "lunarite_scrap_smelt", "lunarite_ingot", "meteorite_pickaxe", "lsuit_helmet"] + [g[0] for g in GEAR] + [s[0] for s in SUITL]

# ===================================================================================  biomes
SURF = ["moon:lunar_surface", "moon:highlands", "moon:maria", "moon:crater_fields", "moon:polar_ice"]
jdump("moon/tags/worldgen/biome/surface.json", {"values": SURF})
jdump("moon/worldgen/feature/lunarite.json", {"type": "minecraft:scattered_ore", "discard_chance_on_air_exposure": 1.0, "size": 2, "targets": [
    {"state": "minecraft:budding_amethyst", "target": {"predicate_type": "minecraft:block_match", "block": "minecraft:andesite"}},
    {"state": "minecraft:budding_amethyst", "target": {"predicate_type": "minecraft:block_match", "block": "minecraft:deepslate"}}]})
jdump("moon/worldgen/placed_feature/lunarite.json", {"feature": "moon:lunarite", "placement": [
    {"type": "minecraft:rarity_filter", "chance": 2}, {"type": "minecraft:in_square"},
    {"type": "minecraft:height_range", "height": {"type": "minecraft:uniform", "min_inclusive": {"absolute": -62}, "max_inclusive": {"absolute": -20}}},
    {"type": "minecraft:biome"}]})
jdump("moon/worldgen/feature/moon_gold.json", {"type": "minecraft:ore", "discard_chance_on_air_exposure": 0.0, "size": 9, "targets": [
    {"state": "minecraft:gold_ore", "target": {"predicate_type": "minecraft:block_match", "block": "minecraft:andesite"}},
    {"state": "minecraft:deepslate_gold_ore", "target": {"predicate_type": "minecraft:block_match", "block": "minecraft:deepslate"}}]})
jdump("moon/worldgen/placed_feature/moon_gold.json", {"feature": "moon:moon_gold", "placement": [
    {"type": "minecraft:count", "count": 6}, {"type": "minecraft:in_square"},
    {"type": "minecraft:height_range", "height": {"type": "minecraft:trapezoid", "min_inclusive": {"absolute": -60}, "max_inclusive": {"absolute": 60}}},
    {"type": "minecraft:biome"}]})
for nm, st, size, cnt, lo, hi in (("lunar_ice", "minecraft:blue_ice", 10, 4, -30, 50), ("lunar_packed_ice", "minecraft:packed_ice", 18, 5, -10, 70)):
    jdump(f"moon/worldgen/feature/{nm}.json", {"type": "minecraft:ore", "discard_chance_on_air_exposure": 0.0, "size": size, "targets": [
        {"state": st, "target": {"predicate_type": "minecraft:block_match", "block": "minecraft:andesite"}},
        {"state": st, "target": {"predicate_type": "minecraft:block_match", "block": "minecraft:calcite"}}]})
    jdump(f"moon/worldgen/placed_feature/{nm}.json", {"feature": f"moon:{nm}", "placement": [
        {"type": "minecraft:count", "count": cnt}, {"type": "minecraft:in_square"},
        {"type": "minecraft:height_range", "height": {"type": "minecraft:uniform", "min_inclusive": {"absolute": lo}, "max_inclusive": {"absolute": hi}}},
        {"type": "minecraft:biome"}]})
ORES = ["minecraft:ore_copper", "minecraft:ore_gold", "moon:moon_gold", "minecraft:ore_diamond_medium", "moon:lunarite"]
def biome(name, extra_ores=(), temp=0.5):
    jdump(f"moon/worldgen/biome/{name}.json", {
        "attributes": {"minecraft:gameplay/natural_mob_spawns": {"argument": {"spawn_costs": {}, "spawns_by_category": {}}, "modifier": "overlay"}},
        "carvers": [], "downfall": 0.0, "effects": {"water_color": "#3f76e4"},
        "features": [[], [], [], [], [], [], ORES + list(extra_ores), [], [], [], []],
        "has_precipitation": False, "temperature": temp})
biome("highlands"); biome("maria"); biome("crater_fields"); biome("polar_ice", ("moon:lunar_ice", "moon:lunar_packed_ice"), temp=-0.7)
def P(t, h, w): return {"temperature": t, "humidity": h, "continentalness": [-1.0, 1.0], "erosion": [-1.0, 1.0], "weirdness": w, "depth": 0.0, "offset": 0.0}
jdump("moon/dimension/moon.json", {"type": "moon:moon", "generator": {"type": "minecraft:noise", "settings": "moon:moon", "biome_source": {
    "type": "minecraft:multi_noise", "biomes": [
        {"biome": "moon:maria", "parameters": P([-0.45, 1.0], [0.15, 1.0], [-1.0, 1.0])},
        {"biome": "moon:highlands", "parameters": P([-0.45, 1.0], [-1.0, 0.15], [-1.0, 0.25])},
        {"biome": "moon:crater_fields", "parameters": P([-0.45, 1.0], [-1.0, 0.15], [0.25, 1.0])},
        {"biome": "moon:polar_ice", "parameters": P([-1.0, -0.45], [-1.0, 1.0], [-1.0, 1.0])}]}}})
# surface materials per biome (the old lunar_surface keeps its patchy rule)
Bk = lambda b: {"type": "minecraft:block", "result_state": b}
def floor_rule(top, under): return {"type": "minecraft:sequence", "sequence": [
    {"type": "minecraft:condition", "if_true": "minecraft:on_floor", "then_run": Bk(top)},
    {"type": "minecraft:condition", "if_true": "minecraft:under_floor", "then_run": Bk(under)}]}
_mr = json.load(open(os.path.join(OUT, "data/moon/worldgen/material_rule/moon.json")))
_surface_seq = _mr["sequence"][1]["then_run"]["sequence"]
_surface_seq[0:0] = [
    {"type": "minecraft:condition", "if_true": {"type": "minecraft:biome", "biome_is": ["moon:maria"]}, "then_run": floor_rule("minecraft:gray_concrete_powder", "minecraft:smooth_basalt")},
    {"type": "minecraft:condition", "if_true": {"type": "minecraft:biome", "biome_is": ["moon:polar_ice"]}, "then_run": {"type": "minecraft:sequence", "sequence": [
        {"type": "minecraft:condition", "if_true": {"type": "minecraft:noise_threshold", "is_3d": False, "noise": "minecraft:surface", "min_threshold": 0.15, "max_threshold": 10.0},
         "then_run": floor_rule("minecraft:packed_ice", "minecraft:packed_ice")},
        floor_rule("minecraft:white_concrete_powder", "minecraft:calcite")]}},
    {"type": "minecraft:condition", "if_true": {"type": "minecraft:biome", "biome_is": ["moon:highlands", "moon:crater_fields"]}, "then_run": floor_rule("minecraft:light_gray_concrete_powder", "minecraft:calcite")},
]
jdump("moon/worldgen/material_rule/moon.json", _mr)
# craters spawn in every Moon biome; crater fields get an extra dense set; Helium-3 craters are rare
for nm in ("crater_small", "crater_medium", "crater_large"):
    p = os.path.join(OUT, f"data/moon/worldgen/structure/{nm}.json"); d = json.load(open(p)); d["biomes"] = "#moon:surface"; json.dump(d, open(p, "w"), indent=1)
p = os.path.join(OUT, "data/moon/worldgen/structure/crater_small.json"); d = json.load(open(p)); d["biomes"] = "#moon:crater_fields"
jdump("moon/tags/worldgen/biome/crater_fields.json", {"values": ["moon:crater_fields"]})
jdump("moon/worldgen/structure/crater_field.json", d)
jdump("moon/worldgen/structure_set/crater_field.json", {"placement": {"type": "minecraft:random_spread", "salt": 61130, "separation": 1, "spacing": 4},
      "structures": [{"structure": "moon:crater_field", "weight": 1}]})
# Helium-3 crater: a large crater with a glowing crystal garden (amethyst clusters on calcite) in the middle
_blk, _S = crater(18, 9, 61140)
_mn = min(p[1] for p in _blk)
_floor = {}
for (x, y, z), b in _blk.items():
    if b[0] != "minecraft:air" and math.hypot(x, z) < 7: _floor[(x, z)] = max(_floor.get((x, z), -999), y)
_r = _rnd.Random(7)
for (x, z), y in _floor.items():
    d = math.hypot(x, z)
    if d < 6.5 and _r.random() < 0.45:
        _blk[(x, y, z)] = ("minecraft:calcite", {})
        _blk[(x, y + 1, z)] = ("minecraft:amethyst_cluster", {"facing": "up", "waterlogged": "false"}) if _r.random() < 0.55 else ("minecraft:large_amethyst_bud", {"facing": "up", "waterlogged": "false"})
open(os.path.join(OUT, "data/moon/structure/he3_crater.nbt"), "wb").write(structure_nbt(_blk))
jdump("moon/worldgen/template_pool/he3_crater.json", {"elements": [{"element": {"element_type": "minecraft:single_pool_element",
      "location": "moon:he3_crater", "processors": {"processors": []}, "projection": "rigid"}, "weight": 1}], "fallback": "minecraft:empty"})
jdump("moon/worldgen/structure/he3_crater.json", {"type": "minecraft:jigsaw", "biomes": "#moon:surface", "max_distance_from_center": 26,
      "project_start_to_heightmap": "WORLD_SURFACE_WG", "size": 1, "spawn_overrides": {}, "start_height": {"absolute": -(_S - _mn)},
      "start_pool": "moon:he3_crater", "step": "surface_structures", "terrain_adaptation": "none", "use_expansion_hack": False})
jdump("moon/worldgen/structure_set/he3_crater.json", {"placement": {"type": "minecraft:random_spread", "salt": 61141, "separation": 14, "spacing": 36},
      "structures": [{"structure": "moon:he3_crater", "weight": 1}]})

# ===================================================================================  mining: Lunarite (budding amethyst) and Helium-3 (amethyst clusters)
fn("mat/lunarite", f"""
# as a player on the Moon who just broke budding amethyst (Lunarite ore)
scoreboard players set @s moon.mlu 0
execute unless items entity @s weapon.mainhand #moon:lunarite_tools run return run function moon:mat/too_hard
give @s {ITEM["raw_lunarite"]} 1
playsound minecraft:block.amethyst_block.resonate master @s ~ ~ ~ 1 0.6
particle minecraft:witch ~ ~1 ~ 0.4 0.4 0.4 0 12
advancement grant @s only moon:mat/lunarite
""")
fn("mat/too_hard", """
title @s actionbar {text:"Lunarite crumbled - it needs a diamond (or better) pickaxe",color:"red"}
playsound minecraft:block.amethyst_block.break master @s ~ ~ ~ 1 0.5
""")
jdump("moon/tags/item/lunarite_tools.json", {"values": ["minecraft:diamond_pickaxe", "minecraft:netherite_pickaxe"]})
fn("mat/he3", """
# as a player on the Moon who just broke an amethyst cluster: its shards (or the cluster item) turn into Helium-3
scoreboard players set @s moon.mhe 0
function moon:mat/he3_convert
schedule function moon:mat/he3_late 2t append
""")
fn("mat/he3_convert", f"""
execute as @e[type=minecraft:item,distance=..7] if items entity @s contents minecraft:amethyst_shard run item replace entity @s contents with {ITEM["he3"]} 1
execute as @e[type=minecraft:item,distance=..7] if items entity @s contents minecraft:amethyst_cluster run item replace entity @s contents with {ITEM["he3"]} 1
""")
fn("mat/he3_late", "execute as @a at @s if dimension moon:moon run function moon:mat/he3_convert")

# ===================================================================================  meteor showers (lunar night)
jdump("moon/loot_table/meteor.json", {"type": "minecraft:chest", "pools": [
    {"rolls": 1, "entries": [{"type": "minecraft:item", "name": "minecraft:test_block", "modifier": {"type": "minecraft:sequence", "functions": [
        {"type": "minecraft:set_count", "count": {"type": "minecraft:uniform", "min": 2, "max": 4}},
        {"type": "minecraft:set_components", "components": COMP["meteorite"]}]}}]},
    {"rolls": 1, "entries": [{"type": "minecraft:empty", "weight": 85},
                             {"type": "minecraft:item", "name": "minecraft:command_block_minecart", "weight": 15, "modifier": {"type": "minecraft:set_components", "components": COMP["he3"]}}]}]})
fn("meteor/second", """
# global, once a second
execute if score #meteor moon matches 1.. run scoreboard players remove #meteor moon 1
execute if score #clockok moon matches 1 if score #day moon matches 0 unless score #meteor moon matches 1.. if predicate {type:"minecraft:random_chance",chance:0.0025} run function moon:meteor/shower_start
execute if score #meteor moon matches 1.. as @a[gamemode=!spectator,predicate=moon:sky] at @s if dimension moon:moon if predicate {type:"minecraft:random_chance",chance:0.18} run function moon:meteor/spawn
""")
RADIO_C = '{text:"[Selene radio] ",color:"dark_aqua"}'
fn("meteor/shower_start", f"""
scoreboard players set #meteor moon 45
execute as @a at @s if dimension moon:moon run tellraw @s [{RADIO_C},{{text:"Meteor shower overhead! Watch the sky - and grab the Meteorite Iron where they land.",color:"gold"}}]
execute as @a at @s if dimension moon:moon run playsound minecraft:item.trident.thunder master @s ~ ~ ~ 0.5 0.6
""")
fn("meteor/spawn", """
execute store result storage moon:met dx int 1 run random value -28..28
execute store result storage moon:met dz int 1 run random value -28..28
function moon:meteor/spawn_at with storage moon:met
""")
fn("meteor/spawn_at", """
$execute positioned ~$(dx) ~ ~$(dz) positioned over motion_blocking unless entity @e[type=minecraft:marker,tag=moon.outpost,distance=..80] if block ~ ~-1 ~ #moon:regolith run summon minecraft:block_display ~ ~70 ~ {Tags:["moon.meteor"],teleport_duration:1,block_state:"minecraft:magma_block",brightness:{block:15,sky:15},transformation:{left_rotation:[0.2f,0.3f,0.1f,0.92f],right_rotation:[0f,0f,0f,1f],translation:[-0.7f,-0.7f,-0.7f],scale:[1.4f,1.4f,1.4f]}}
""")
jdump("moon/tags/block/regolith.json", {"values": ["minecraft:light_gray_concrete_powder", "minecraft:gray_concrete_powder", "minecraft:white_concrete_powder", "minecraft:calcite", "minecraft:smooth_basalt", "minecraft:andesite"]})
fn("meteor/tick", """
# as a falling meteor, every tick
tp @s ~ ~-1.6 ~
particle minecraft:flame ~ ~1 ~ 0.3 0.3 0.3 0.02 6
particle minecraft:large_smoke ~ ~1.6 ~ 0.2 0.4 0.2 0.01 3
scoreboard players add @s moon.age 1
execute unless block ~ ~-1 ~ #minecraft:air run return run function moon:meteor/impact
execute if score @s moon.age matches 80.. run kill @s
""")
fn("meteor/impact", """
particle minecraft:explosion_emitter ~ ~ ~ 0 0 0 0 1
particle minecraft:lava ~ ~ ~ 1.5 0.5 1.5 0 20
playsound minecraft:entity.generic.explode block @a[distance=..64] ~ ~ ~ 2 0.7
execute as @a[distance=..3.5,gamemode=!creative,gamemode=!spectator] run damage @s 8 minecraft:fireworks
fill ~-1 ~-1 ~-1 ~1 ~0 ~1 minecraft:air replace #moon:regolith
setblock ~ ~-2 ~ minecraft:magma_block
fill ~-2 ~-1 ~-2 ~2 ~-1 ~2 minecraft:blackstone replace #moon:regolith
loot spawn ~ ~ ~ loot moon:meteor
kill @s
""")

# ===================================================================================  advancements for the new materials
def adv_c(name, parent, icon, title, desc, frame="task"):
    jdump(f"moon/advancement/mat/{name}.json", {"parent": f"moon:{parent}", "criteria": {"c": {"trigger": "minecraft:impossible"}},
          "display": {"icon": {"id": f"minecraft:{icon}"}, "title": {"text": title}, "description": {"text": desc}, "frame": frame,
                      "show_toast": True, "announce_to_chat": True, "hidden": False}})
adv_c("lunarite", "story/root", "budding_amethyst", "Deeper Than Debris", "Mine Lunarite with a diamond pickaxe", "goal")
for nm, key, title, desc, frame in (("he3", "he3", "Fusion Fuel", "Harvest a Helium-3 Crystal", "goal"),
                                    ("meteorite", "meteorite", "Starfall", "Pick up Meteorite Iron", "task"),
                                    ("ingot", "lunarite_ingot", "Moon Metal", "Forge a Lunarite Ingot", "challenge")):
    jdump(f"moon/advancement/mat/{nm}.json", {"parent": "moon:mat/lunarite" if nm == "ingot" else "moon:story/root",
          "criteria": {"c": {"trigger": "minecraft:inventory_changed", "conditions": {"items": [{"items": f"minecraft:{BASE[key]}", "predicates": {"minecraft:custom_data": {"moon": {key: True}}}}]}}},
          "display": {"icon": {"id": f"minecraft:{MATS[key][1]}"}, "title": {"text": title}, "description": {"text": desc}, "frame": frame,
                      "show_toast": True, "announce_to_chat": True, "hidden": False}})

# ===================================================================================  tests
fn("test/give_mats", f"""
give @s {ITEM["raw_lunarite"]} 4
give @s {ITEM["lunarite_ingot"]} 4
give @s {ITEM["he3"]} 4
give @s {ITEM["meteorite"]} 6
""")

# ---- recipe book: unlock everything above with the other Moon recipes
_ap = os.path.join(OUT, "data/moon/advancement/recipes.json"); _a = json.load(open(_ap))
_a["rewards"]["recipes"] += [f"moon:{r}" for r in STAGE_C_RECIPES]
json.dump(_a, open(_ap, "w"), indent=1)
fn("mat/flareproof", """
execute unless items entity @s armor.head *[minecraft:custom_data~{moon:{lhelm:1b}}] run return 0
execute unless items entity @s armor.chest *[minecraft:custom_data~{moon:{lsuit:1b}}] run return 0
execute unless items entity @s armor.legs *[minecraft:custom_data~{moon:{lsuit:1b}}] run return 0
execute unless items entity @s armor.feet *[minecraft:custom_data~{moon:{lsuit:1b}}] run return 0
return 1
""")
fn("test/stage_c", """
data remove storage moon:dbg c
execute in moon:moon positioned 3000 100 3000 store success storage moon:dbg c.polar byte 1 run locate biome moon:polar_ice
execute in moon:moon positioned 3000 100 3000 store success storage moon:dbg c.maria byte 1 run locate biome moon:maria
execute in moon:moon positioned 3000 100 3000 store success storage moon:dbg c.craters byte 1 run locate biome moon:crater_fields
execute in moon:moon positioned 3000 100 3000 store success storage moon:dbg c.he3 byte 1 run locate structure moon:he3_crater
execute store success storage moon:dbg c.temp_tick byte 1 run function moon:mat/flareproof
execute store result storage moon:dbg c.clock int 1 run time of moon:lunar query time
""")
