#!/usr/bin/env python3
"""Wild Earth: big dangerous real animals in the Overworld (separate datapack, namespace wild:).
usage: python3 build_wild.py OUT_DIR [--previews]
Each animal = an invisible vanilla base mob (AI + hitbox + attributes) + a block_display rig that is teleported onto it
every tick (no riding, so base-mob pose changes never shift the model) and animated with interpolated poses."""
import json, math, os, sys, shutil
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from wild_models import MODELS, pose_matrix

OUT = sys.argv[1]
if os.path.exists(OUT): shutil.rmtree(OUT)
D = os.path.join(OUT, "data")
FILES = {}
def fn(path, body): FILES[path] = body.strip("\n") + "\n"
def jdump(rel, obj):
    p = os.path.join(D, rel); os.makedirs(os.path.dirname(p), exist_ok=True); json.dump(obj, open(p, "w"), indent=1)

os.makedirs(OUT, exist_ok=True)
json.dump({"pack": {"description": "Wild Earth: big dangerous animals in the Overworld", "min_format": 121, "max_format": 121}},
          open(os.path.join(OUT, "pack.mcmeta"), "w"))
jdump("minecraft/tags/function/load.json", {"values": ["wild:load"]})
jdump("minecraft/tags/function/tick.json", {"values": ["wild:tick"]})

def mat(m): return "[" + ",".join(f"{v:.4f}f".replace("-0.0000f", "0f").replace("0.0000f", "0f") for v in m) + "]"

# ======================================================================================  animals
# kind: base mob, stats, where. HP/damage chosen so a well-geared player wins, an unprepared one runs.
A = {
 "shark":    dict(base="drowned", name="Great White Shark", hp=60, dmg=9, spd=0.27, kb=0.6, scale=1.1, swim=True, follow=40, water=True),
 "kraken":   dict(base="drowned", name="Kraken", hp=90, dmg=7, spd=0.22, kb=0.9, scale=1.4, swim=True, follow=32, water=True),
 "crocodile": dict(base="drowned", name="Crocodile", hp=50, dmg=8, spd=0.24, kb=0.5, scale=0.9, swim=True, follow=24, water=False),
 "lion":     dict(base="hoglin", name="Lion", hp=50, dmg=8, spd=0.33, kb=0.6, scale=1.0, follow=32),
 "lioness":  dict(base="hoglin", name="Lioness", hp=40, dmg=7, spd=0.36, kb=0.5, scale=0.9, follow=32),
 "tiger":    dict(base="hoglin", name="Tiger", hp=55, dmg=9, spd=0.34, kb=0.6, scale=1.0, follow=32),
 "hippo":    dict(base="hoglin", name="Hippopotamus", hp=80, dmg=10, spd=0.27, kb=0.9, scale=1.25, follow=20),
 "rhino":    dict(base="hoglin", name="Rhinoceros", hp=90, dmg=10, spd=0.25, kb=1.0, scale=1.35, follow=24),
 "grizzly":  dict(base="polar_bear", name="Grizzly Bear", hp=70, dmg=10, spd=0.27, kb=0.8, scale=1.1, follow=24),
 "gorilla":  dict(base="polar_bear", name="Gorilla", hp=60, dmg=11, spd=0.28, kb=0.8, scale=1.0, follow=20),
 "cobra":    dict(base="endermite", name="King Cobra", hp=16, dmg=4, spd=0.30, kb=0.0, scale=1.6, follow=16),
 "scorpion": dict(base="cave_spider", name="Giant Scorpion", hp=30, dmg=5, spd=0.32, kb=0.2, scale=2.4, follow=24),
}
MOD = {"lion", "lioness", "tiger", "hippo", "rhino", "grizzly", "gorilla", "cobra", "scorpion", "shark", "kraken", "crocodile"}   # Beast SMP mod creatures (real AI + GeckoLib model)
BASES = sorted({a["base"] for a in A.values()})
jdump("wild/tags/entity_type/bases.json", {"values": [f"minecraft:{b}" for b in BASES] + [f"beastsmp:{k}" for k in sorted(MOD)]})
jdump("wild/tags/entity_type/farm.json", {"values": ["minecraft:" + x for x in ("cow", "sheep", "pig", "chicken", "horse", "donkey", "mule", "goat", "llama", "rabbit", "mooshroom", "camel")]})
jdump("wild/tags/block/passable.json", {"values": ["#minecraft:replaceable", "minecraft:water", "minecraft:seagrass", "minecraft:tall_seagrass", "minecraft:lily_pad", "#minecraft:small_flowers", "minecraft:short_grass", "minecraft:tall_grass", "minecraft:fern", "minecraft:large_fern"]})
jdump("wild/predicate/in_village.json", {"type": "minecraft:location_check", "predicate": {"structures": "#minecraft:village"}})
fn("village_zone", """
# 1 if the centre of a village is within 144 blocks (villages are ~100 blocks across; their fields and paths count too).
# /locate finds the village start even when no villager is loaded; failure (none in range) = not a village zone.
execute unless dimension minecraft:overworld run return 0
execute store success score #vf wild store result score #vd wild run locate structure #minecraft:village
execute if score #vf wild matches 1 if score #vd wild matches ..144 run return 1
return 0
""")
fn("zone_check", """
# every 20 s: an animal standing in a village zone with nobody around leaves quietly (old spawns, wanderers)
scoreboard players set @s wild.vz 0
execute if entity @a[distance=..24] run return 0
execute if function wild:village_ring run function wild:despawn
""")
fn("village_ring", "\n".join(f"execute positioned ~{dx} ~ ~{dz} if predicate wild:in_village run return 1"
    for dx, dz in ((0, 0), (64, 0), (-64, 0), (0, 64), (0, -64), (112, 0), (-112, 0), (0, 112), (0, -112),
                   (80, 80), (-80, 80), (80, -80), (-80, -80))) + "\nreturn 0")
fn("village_near", """
# 1 if this spot, or any spot 64 blocks away, is inside a village
execute if predicate wild:in_village run return 1
execute positioned ~64 ~ ~ if predicate wild:in_village run return 1
execute positioned ~-64 ~ ~ if predicate wild:in_village run return 1
execute positioned ~ ~ ~64 if predicate wild:in_village run return 1
execute positioned ~ ~ ~-64 if predicate wild:in_village run return 1
return 0
""")
jdump("wild/tags/entity_type/guarded.json", {"values": ["minecraft:villager", "minecraft:iron_golem"]})

# ---------------------------------------------------------------- loot items (vanilla bases + custom_data)
def comp(name, color, key, lore, model=None, extra=None):
    c = {"minecraft:item_name": {"text": name, "color": color}, "minecraft:custom_data": {"wild": {key: True}},
         "minecraft:lore": [{"text": lore, "color": "gray", "italic": False}]}
    if model: c["minecraft:item_model"] = f"minecraft:{model}"
    if extra: c.update(extra)
    return c
MAT = {  # key: (base item, components)
 "shark_tooth": ("ghast_tear", comp("Shark Tooth", "white", "shark_tooth", "Serrated. Three of these make a fine blade.")),
 "shark_fin": ("dried_kelp", comp("Shark Fin", "gray", "shark_fin", "A trophy from the deep.", "phantom_membrane")),
 "kraken_beak": ("nautilus_shell", comp("Kraken Beak", "dark_purple", "kraken_beak", "Hard as stone, sharp as glass.")),
 "croc_scute": ("turtle_scute", comp("Crocodile Scute", "dark_green", "croc_scute", "Armoured hide. Four make swamp boots.")),
 "lion_pelt": ("rabbit_hide", comp("Lion Pelt", "gold", "lion_pelt", "Golden fur from the savanna.", "leather")),
 "tiger_pelt": ("rabbit_hide", comp("Tiger Pelt", "gold", "tiger_pelt", "Striped fur from the jungle.", "leather")),
 "bear_claw": ("flint", comp("Grizzly Claw", "white", "bear_claw", "As long as your hand.", "bone")),
 "hippo_tusk": ("bone", comp("Hippo Tusk", "white", "hippo_tusk", "Ivory-white and very heavy.", "goat_horn")),
 "rhino_horn": ("bone", comp("Rhino Horn", "white", "rhino_horn", "Tip it on a spear.", "goat_horn")),
 "silverback_fur": ("rabbit_hide", comp("Silverback Fur", "gray", "silverback_fur", "From the jungle's king.", "gray_dye")),
 "cobra_fang": ("spider_eye", comp("Cobra Fang", "dark_green", "cobra_fang", "Still drips venom.", "prismarine_shard")),
 "scorpion_stinger": ("flint", comp("Scorpion Stinger", "gold", "scorpion_stinger", "Handle with care.", "arrow")),
}
MEAT = {"shark": ("cod", "Shark Steak"), "crocodile": ("rabbit", "Crocodile Tail"), "hippo": ("beef", "Hippo Haunch"),
        "rhino": ("beef", "Rhino Rump"), "lion": ("mutton", "Lion Shank"), "lioness": ("mutton", "Lion Shank"),
        "tiger": ("mutton", "Tiger Shank"), "grizzly": ("porkchop", "Bear Haunch"), "kraken": ("cod", "Kraken Tentacle")}
TROPHY = {  # rare finished gear dropped directly
 "lion": ("leather_chestplate", {"minecraft:item_name": {"text": "Lion Mane Mantle", "color": "gold"}, "minecraft:rarity": "rare",
          "minecraft:dyed_color": 13274166, "minecraft:custom_data": {"wild": {"mantle": True}},
          "minecraft:attribute_modifiers": [{"type": "minecraft:armor", "id": "wild:mantle_a", "amount": 6, "operation": "add_value", "slot": "chest"},
                                            {"type": "minecraft:knockback_resistance", "id": "wild:mantle_k", "amount": 0.2, "operation": "add_value", "slot": "chest"}],
          "minecraft:lore": [{"text": "Taken from the king of the savanna", "color": "gray", "italic": False}],
          "minecraft:tooltip_display": {"hidden_components": ["minecraft:dyed_color"]}}),
 "grizzly": ("leather_chestplate", {"minecraft:item_name": {"text": "Grizzly Coat", "color": "gold"}, "minecraft:rarity": "rare",
          "minecraft:dyed_color": 6697779, "minecraft:custom_data": {"wild": {"grizzly_coat": True}},
          "minecraft:attribute_modifiers": [{"type": "minecraft:armor", "id": "wild:coat_a", "amount": 7, "operation": "add_value", "slot": "chest"},
                                            {"type": "minecraft:armor_toughness", "id": "wild:coat_t", "amount": 2, "operation": "add_value", "slot": "chest"}],
          "minecraft:lore": [{"text": "Warm, heavy, and earned", "color": "gray", "italic": False}],
          "minecraft:tooltip_display": {"hidden_components": ["minecraft:dyed_color"]}}),
 "kraken": ("heart_of_the_sea", {"minecraft:item_name": {"text": "Kraken's Heart", "color": "dark_purple"}, "minecraft:rarity": "epic",
          "minecraft:custom_data": {"wild": {"kraken_heart": True}}, "minecraft:enchantment_glint_override": True,
          "minecraft:lore": [{"text": "Still beats, faintly. Builds a conduit.", "color": "gray", "italic": False}]}),
}
B = "beastsmp:"
DROPS = {  # (item, min, max, chance)
 "lion": [(B+"lion_pelt", 1, 2, 1.0), (B+"raw_savanna_meat", 1, 3, 1.0)],
 "lioness": [(B+"lion_pelt", 1, 1, 1.0), (B+"raw_savanna_meat", 1, 2, 1.0)],
 "tiger": [(B+"tiger_pelt", 1, 2, 1.0), (B+"raw_savanna_meat", 1, 3, 1.0)],
 "hippo": [(B+"thick_hide", 1, 2, 1.0), (B+"hippo_tusk", 1, 1, 0.6), (B+"raw_savanna_meat", 2, 4, 1.0)],
 "rhino": [(B+"thick_hide", 1, 2, 1.0), (B+"rhino_horn", 1, 1, 1.0), (B+"raw_savanna_meat", 2, 3, 1.0)],
 "grizzly": [(B+"bear_hide", 1, 2, 1.0), (B+"bear_claw", 1, 3, 1.0), (B+"raw_bear_haunch", 1, 3, 1.0)],
 "gorilla": [(B+"silverback_fur", 1, 2, 1.0)],
 "cobra": [(B+"cobra_fang", 1, 2, 1.0), (B+"venom_gland", 1, 1, 0.5)],
 "scorpion": [(B+"scorpion_stinger", 1, 1, 1.0), (B+"chitin_plate", 1, 2, 1.0)],
 "crocodile": [(B+"croc_scale", 1, 3, 1.0), (B+"raw_croc_tail", 1, 2, 1.0)],
 "shark": [(B+"shark_tooth", 2, 4, 1.0), (B+"shark_fin", 1, 1, 0.5), (B+"raw_shark_steak", 1, 3, 1.0)],
 "kraken": [(B+"kraken_beak", 1, 1, 1.0), (B+"kraken_ink", 2, 4, 1.0), (B+"raw_tentacle", 3, 6, 1.0)],
}
TROPHY_CH = {"lion": 0.12, "grizzly": 0.10, "kraken": 0.25}
for kind, drops in DROPS.items():
    pools = []
    for item, lo, hi, ch in drops:
        e = {"type": "minecraft:item", "name": item, "modifier": {"type": "minecraft:sequence", "functions": [
            {"type": "minecraft:set_count", "count": {"type": "minecraft:uniform", "min": lo, "max": hi}},
            {"type": "minecraft:enchanted_count_increase", "enchantment": "minecraft:looting", "count": {"type": "minecraft:uniform", "min": 0, "max": 1}}]}}
        p = {"rolls": 1, "entries": [e]}
        if ch < 1: p["condition"] = {"type": "minecraft:random_chance", "chance": ch}
        pools.append(p)
    if kind in TROPHY:
        base, c = TROPHY[kind]
        pools.append({"rolls": 1, "condition": {"type": "minecraft:all_of", "terms": [{"type": "minecraft:killed_by_player"}, {"type": "minecraft:random_chance", "chance": TROPHY_CH[kind]}]},
                      "entries": [{"type": "minecraft:item", "name": f"minecraft:{base}", "modifier": {"type": "minecraft:set_components", "components": c}}]})
    if kind == "cobra":
        pools.append({"rolls": 1, "condition": {"type": "minecraft:random_chance", "chance": 0.5},
                      "entries": [{"type": "minecraft:item", "name": "minecraft:tipped_arrow", "modifier": {"type": "minecraft:sequence", "functions": [
                          {"type": "minecraft:set_count", "count": {"type": "minecraft:uniform", "min": 4, "max": 8}},
                          {"type": "minecraft:set_components", "components": {"minecraft:potion_contents": {"potion": "minecraft:strong_poison"}}}]}}]})
    jdump(f"wild/loot_table/entities/{kind}.json", {"type": "minecraft:entity", "pools": pools})

# recipes live in the Beast SMP mod now (real items: armour sets, weapons, food)

# ======================================================================================  spawning
# biome -> weighted kinds; land kinds need natural ground, water kinds need water depth
def eqp(base):  # strip random equipment the base mob may roll on summon
    if base in ("drowned",): return "item replace entity @s weapon.mainhand with minecraft:air\nitem replace entity @s weapon.offhand with minecraft:air\n"
    return ""
HB = {"crocodile": (1.9, 0.9), "shark": (2.3, 1.3), "kraken": (2.6, 2.0)}   # hitbox size for the water animals
for kind, a in A.items():
    base = a["base"]
    attrs = [("max_health", a["hp"]), ("attack_damage", a["dmg"]), ("movement_speed", a["spd"]), ("knockback_resistance", a["kb"]),
             ("scale", a["scale"]), ("follow_range", a["follow"]), ("burning_time", 0)]
    if a.get("swim"): attrs.append(("water_movement_efficiency", 1.0))
    if kind in ("rhino", "hippo"): attrs.append(("attack_knockback", 2.0))
    if kind in ("gorilla", "grizzly"): attrs.append(("attack_knockback", 1.2))
    if kind in ("lion", "lioness", "tiger"): attrs.append(("jump_strength", 0.6)) if base not in ("hoglin",) else None
    at = ",".join(f'{{id:"minecraft:{k}",base:{v}d}}' for k, v in attrs)
    extra = {"hoglin": "IsImmuneToZombification:1b,CannotBeHunted:1b,", "drowned": "IsBaby:0b,CanBreakDoors:0b,", "endermite": "Lifetime:0,",
             "polar_bear": "", "cave_spider": ""}[base]
    nbt = (f'{{Tags:["wild.animal","wild.{kind}","wild.new"],CustomName:{{text:"{a["name"]}",color:"gold"}},Silent:1b,PersistenceRequired:1b,CanPickUpLoot:0b,{extra}'
           f'DeathLootTable:"wild:entities/{kind}",Health:{a["hp"]}f,attributes:[{at}],'
           'active_effects:[{id:"minecraft:invisibility",duration:-1,amplifier:0b,show_particles:0b}]}')
    m = MODELS[kind]
    parts = []
    for p in m["parts"]:
        tags = ["wild.part", f"wild.p.{kind}.{p['name']}", "wild.npart"] + (["wild.core"] if p["name"] == m["core"] else [])
        parts.append(f'summon minecraft:block_display ~ ~ ~ {{Tags:{json.dumps(tags)},block_state:"minecraft:{p["block"]}",teleport_duration:2,'
                     f'interpolation_duration:4,view_range:1.6f,brightness:{{block:12,sky:15}},transformation:{mat(pose_matrix(kind, p, "idle"))}}}' if p.get("bright")
                     else f'summon minecraft:block_display ~ ~ ~ {{Tags:{json.dumps(tags)},block_state:"minecraft:{p["block"]}",teleport_duration:2,'
                     f'interpolation_duration:4,view_range:1.6f,transformation:{mat(pose_matrix(kind, p, "idle"))}}}')
    if kind in MOD:
        fn(f"spawn/{kind}", f"""
# a {a['name']}: Beast SMP mod creature (its own AI, hitbox and animated model)
summon beastsmp:{kind} ~ ~ ~ {{Tags:["wild.animal","wild.{kind}","wild.mod","wild.new"],PersistenceRequired:1b,DeathLootTable:"wild:entities/{kind}"}}
execute as @e[type=beastsmp:{kind},tag=wild.new,limit=1,sort=nearest] at @s run function wild:spawn/{kind}_init
""")
        fn(f"spawn/{kind}_init", """
tag @s remove wild.new
scoreboard players add #next wild.id 1
scoreboard players operation @s wild.id = #next wild.id
scoreboard players set @s wild.pose 0
""")
        continue
    fn(f"spawn/{kind}", f"""
# a {a['name']}: invisible {base} (AI, hitbox, stats) + display-block model glued on every tick
summon minecraft:{base} ~ ~ ~ {nbt}
execute as @e[type=minecraft:{base},tag=wild.new,limit=1,sort=nearest] at @s run function wild:spawn/{kind}_init
""")
    fn(f"spawn/{kind}_init", f"""
tag @s remove wild.new
{eqp(base)}scoreboard players add #next wild.id 1
scoreboard players operation @s wild.id = #next wild.id
scoreboard players set @s wild.pose 0
""" + "\n".join(parts) + f"""
""" + (f"""summon minecraft:interaction ~ ~ ~ {{Tags:["wild.hit","wild.nhit"],width:{HB[kind][0]}f,height:{HB[kind][1]}f,response:1b}}
scoreboard players operation @e[type=minecraft:interaction,tag=wild.nhit,distance=..2] wild.id = #next wild.id
tag @e[type=minecraft:interaction,tag=wild.nhit,distance=..2] remove wild.nhit
""" if kind in HB else "") + f"""scoreboard players operation @e[type=minecraft:block_display,tag=wild.npart,distance=..2] wild.id = #next wild.id
tag @e[type=minecraft:block_display,tag=wild.npart,distance=..2] remove wild.npart
""")
    # poses
    for pose in m["poses"]:
        lines = []
        for p in m["parts"]:
            if pose != "idle" and not p.get("anim") and not m.get("whole_body_poses", {}).get(pose): continue
            lines.append(f'execute if entity @s[tag=wild.p.{kind}.{p["name"]}] run data merge entity @s {{transformation:{mat(pose_matrix(kind, p, pose))},start_interpolation:0,interpolation_duration:3}}')
        fn(f"pose/{kind}/{pose}", "\n".join(lines))

# ---------------------------------------------------------------- spawn selection around players
ANY_SURV = "gamemode=!creative,gamemode=!spectator"
fn("spawn_try", """
# as + at an eligible survival player in the Overworld, once a second (already passed the random chance)
execute store result score #near wild if entity @e[tag=wild.animal,distance=..72]
execute if score #near wild >= #cap_player wild run return 0
execute store result storage wild:sp dx int 1 run random value -48..48
execute store result storage wild:sp dz int 1 run random value -48..48
execute store result score #dx wild run data get storage wild:sp dx
execute store result score #dz wild run data get storage wild:sp dz
execute if score #dx wild matches -23..23 if score #dz wild matches -23..23 run return 0
function wild:spawn_at with storage wild:sp
""")
fn("spawn_at", """
$execute positioned ~$(dx) ~ ~$(dz) positioned over motion_blocking_no_leaves run function wild:spawn_here
""")
# safety + biome choice at the candidate surface position
LAND = "#wild:natural_ground"
jdump("wild/tags/block/natural_ground.json", {"values": ["minecraft:" + b for b in (
    "grass_block", "dirt", "coarse_dirt", "podzol", "rooted_dirt", "mud", "sand", "red_sand", "terracotta", "red_terracotta", "orange_terracotta",
    "yellow_terracotta", "brown_terracotta", "white_terracotta", "light_gray_terracotta", "moss_block", "mycelium", "gravel", "stone", "sandstone", "red_sandstone",
    "snow_block", "packed_mud", "clay")]})
fn("spawn_here", f"""
# never near villagers/golems/traders, other players, or farm-animal pens; only natural ground or open water
scoreboard players add #st_try wild 1
execute if entity @e[type=#wild:guarded,distance=..72] run return run scoreboard players add #st_village wild 1
execute if function wild:village_near run return run scoreboard players add #st_village wild 1
execute if entity @a[distance=..20] run return run scoreboard players add #st_player wild 1
# a farm pen = many animals packed tight; natural herds of cows/sheep/pigs (3-4 spread out) do NOT block spawning
execute store result score #farm wild if entity @e[type=#wild:farm,distance=..8]
execute if score #farm wild matches 8.. run return run scoreboard players add #st_farm wild 1
execute if function wild:village_zone run return run scoreboard players add #st_village wild 1
execute if block ~ ~-1 ~ minecraft:water run return run function wild:spawn_water
execute unless block ~ ~-1 ~ {LAND} run return run scoreboard players add #st_ground wild 1
execute if entity @e[tag=wild.animal,distance=..16] run return run scoreboard players add #st_crowd wild 1
scoreboard players add #st_land wild 1
function wild:spawn_pick
""")
fn("spawn_pick", """
# biome -> animal (called by the roaming spawner and by world-generated dens)
execute if biome ~ ~ ~ #minecraft:is_savanna run return run function wild:pick/savanna
execute if biome ~ ~ ~ #minecraft:is_jungle run return run function wild:pick/jungle
execute if biome ~ ~ ~ minecraft:swamp run return run function wild:spawn/crocodile
execute if biome ~ ~ ~ minecraft:mangrove_swamp run return run function wild:spawn/crocodile
execute if biome ~ ~ ~ #minecraft:is_taiga run return run function wild:spawn/grizzly
execute if biome ~ ~ ~ minecraft:old_growth_birch_forest run return run function wild:spawn/grizzly
execute if biome ~ ~ ~ minecraft:dark_forest run return run function wild:spawn/grizzly
execute if biome ~ ~ ~ minecraft:desert run return run function wild:pick/desert
execute if biome ~ ~ ~ #minecraft:is_badlands run return run function wild:pick/badlands
execute if biome ~ ~ ~ #minecraft:is_forest run return run function wild:spawn/grizzly
execute if biome ~ ~ ~ minecraft:plains run return run function wild:pick/plains
execute if biome ~ ~ ~ minecraft:sunflower_plains run return run function wild:pick/plains
execute if biome ~ ~ ~ minecraft:meadow run return run function wild:pick/plains
""")
fn("spawn_water", """
execute if entity @e[tag=wild.animal,distance=..24] run return 0
execute if biome ~ ~ ~ #minecraft:is_deep_ocean unless block ~ ~-10 ~ minecraft:water run return 0
execute if biome ~ ~ ~ #minecraft:is_deep_ocean positioned ~ ~-6 ~ run return run function wild:pick/deep_ocean
execute if biome ~ ~ ~ #minecraft:is_ocean unless block ~ ~-6 ~ minecraft:water run return 0
execute if biome ~ ~ ~ #minecraft:is_ocean positioned ~ ~-4 ~ run return run function wild:spawn/shark
execute if biome ~ ~ ~ minecraft:swamp positioned ~ ~-1 ~ run return run function wild:spawn/crocodile
execute if biome ~ ~ ~ minecraft:mangrove_swamp positioned ~ ~-1 ~ run return run function wild:spawn/crocodile
execute if biome ~ ~ ~ #minecraft:is_river if block ~ ~-2 ~ minecraft:water positioned ~ ~-1 ~ run return run function wild:pick/river
""")
fn("pick/savanna", """
execute store result score #r wild run random value 1..100
execute if score #r wild matches 1..45 run return run function wild:spawn/pride
execute if score #r wild matches 46..75 run return run function wild:spawn/rhino
return run function wild:spawn/hippo
""")
fn("pick/jungle", """
execute store result score #r wild run random value 1..100
execute if score #r wild matches 1..45 run return run function wild:spawn/tiger
execute if score #r wild matches 46..75 run return run function wild:spawn/gorilla
return run function wild:spawn/cobra
""")
fn("pick/desert", """
execute if score #night wild matches 1 run return run function wild:spawn/scorpion
execute store result score #r wild run random value 1..100
execute if score #r wild matches 1..70 run return run function wild:spawn/cobra
return run function wild:spawn/scorpion
""")
fn("pick/badlands", """
execute if score #night wild matches 1 run return run function wild:spawn/scorpion
execute store result score #r wild run random value 1..100
execute if score #r wild matches 1..50 run return run function wild:spawn/cobra
return run function wild:spawn/scorpion
""")
fn("pick/plains", """
execute store result score #r wild run random value 1..100
execute if score #r wild matches 1..45 run return run function wild:spawn/rhino
execute if score #r wild matches 46..70 run return run function wild:spawn/pride
""")
fn("pick/deep_ocean", """
execute if score #night wild matches 1 if predicate {type:"minecraft:random_chance",chance:0.35} run return run function wild:spawn/kraken
return run function wild:spawn/shark
""")
fn("pick/river", """
execute if biome ~ ~ ~ minecraft:river run return run function wild:spawn/crocodile
""")
fn("spawn/pride", """
function wild:spawn/lion
execute positioned ~2 ~ ~1 run function wild:spawn/lioness
execute if predicate {type:"minecraft:random_chance",chance:0.6} positioned ~-2 ~ ~2 run function wild:spawn/lioness
""")
jdump("wild/predicate/moving.json", {"type": "minecraft:entity_properties", "entity": "this", "predicate": {"minecraft:movement": {"horizontal_speed": {"min": 0.6}}}})
jdump("wild/predicate/in_water.json", {"type": "minecraft:entity_properties", "entity": "this", "predicate": {"minecraft:flags": {"is_in_water": True}}})

# ======================================================================================  load / tick / second
fn("load", """
scoreboard objectives add wild dummy
scoreboard objectives add wild.id dummy
scoreboard objectives add wild.pose dummy
scoreboard objectives add wild.px dummy
scoreboard objectives add wild.pz dummy
scoreboard objectives add wild.stk dummy
scoreboard objectives add wild.t dummy
scoreboard objectives add wild.dry dummy
scoreboard objectives add wild.hurt minecraft.custom:minecraft.damage_taken
scoreboard objectives add wild.kills dummy
scoreboard objectives add wild.vz dummy
execute unless data storage wild:config spawning run data modify storage wild:config spawning set value 1b
execute unless data storage wild:config rate run data modify storage wild:config rate set value 100
scoreboard players set #cap_player wild 6
scoreboard players set #cap_total wild 30
scoreboard players set #c20 wild 20
scoreboard players set #c3 wild 3
""")
fn("tick", """
scoreboard players add #clock wild 1
scoreboard players operation #m wild = #clock wild
scoreboard players operation #m wild %= #c20 wild
execute if score #m wild matches 0 run function wild:second
execute as @e[type=#wild:bases,tag=wild.animal,tag=!wild.mod] at @s run function wild:follow
scoreboard players operation #m4 wild = #clock wild
scoreboard players set #c4 wild 4
scoreboard players operation #m4 wild %= #c3 wild
execute if score #m4 wild matches 0 as @e[type=#wild:bases,tag=wild.animal,tag=!wild.mod] at @s run function wild:animate
""")
fn("follow", """
scoreboard players operation #cur wild.id = @s wild.id
execute as @e[type=minecraft:block_display,tag=wild.part,distance=..10] if score @s wild.id = #cur wild.id run tp @s ~ ~ ~ ~ 0
execute if entity @s[type=minecraft:drowned] run function wild:hitbox
""")
fn("hitbox", """
# water animals: an interaction box sits on the model; a player's hit on it is passed to the animal with the player's own attack damage
tag @s add wild.cur
execute as @e[type=minecraft:interaction,tag=wild.hit,distance=..10] if score @s wild.id = #cur wild.id run function wild:hitbox_one
tag @s remove wild.cur
""")
fn("hitbox_one", """
tp @s ~ ~-0.1 ~
execute unless data entity @s attack run return 0
scoreboard players add #hb_seen wild 1
execute on attacker run scoreboard players add #hb_att wild 1
execute on attacker store result storage wild:hit d double 0.1 run attribute @s minecraft:attack_damage get 10
execute on attacker run function wild:hit_do with storage wild:hit
data remove entity @s attack
""")
fn("hit_do", """
scoreboard players add #hb_do wild 1
$data modify storage wild:dbg hb_last set value "$(d)"
$damage @e[tag=wild.cur,limit=1] $(d) minecraft:player_attack by @s
""")
ANIM = "\n".join(f"execute if entity @s[tag=wild.{k}] run return run function wild:anim/{k}" for k in A if k not in MOD)
fn("animate", ANIM)
for kind, a in A.items():
    if kind in MOD: continue
    m = MODELS[kind]
    poses = m["poses"]
    attack = "attack" if "attack" in poses else "idle"
    special = m.get("special_pose")  # e.g. crouch/stand/hood/roll
    lines = [f"scoreboard players operation #cur wild.id = @s wild.id",
             f"scoreboard players set #want wild 0"]
    lines.append(f"execute if entity @s[predicate=wild:moving] run scoreboard players set #want wild 1")
    lines.append(f"execute if score #want wild matches 1 if score @s wild.pose matches 1 run scoreboard players set #want wild 2")
    if special: lines.append(f"execute if entity @s[tag=wild.sp] run scoreboard players set #want wild 4")
    lines.append(f"execute if entity @a[{ANY_SURV},distance=..{3.2 * a['scale']:.1f}] run scoreboard players set #want wild 3")
    lines.append("execute if score #want wild matches 0 if score @s wild.pose matches 0 run return 0")
    lines.append("scoreboard players operation @s wild.pose = #want wild")
    pm = {0: "idle", 1: "walk_a", 2: "walk_b", 3: attack, 4: special or "idle"}
    for v, pn in pm.items():
        lines.append(f"execute if score #want wild matches {v} as @e[type=minecraft:block_display,tag=wild.part,distance=..10] if score @s wild.id = #cur wild.id run function wild:pose/{kind}/{pn}")
    fn(f"anim/{kind}", "\n".join(lines))

# ---------------------------------------------------------------- once a second: spawning, behaviours, safety, cleanup
fn("second", f"""
# night = overworld clock 13000..23000
execute in minecraft:overworld store result score #tod wild run time query time
scoreboard players set #c24k wild 24000
scoreboard players operation #tod wild %= #c24k wild
scoreboard players set #night wild 0
execute if score #tod wild matches 13000..23000 run scoreboard players set #night wild 1
# spawning (config: storage wild:config spawning 0/1, rate 0..400 = % of normal)
execute store result score #rate wild run data get storage wild:config rate
execute store result score #total wild if entity @e[type=#wild:bases,tag=wild.animal]
execute if data storage wild:config {{spawning:1b}} if score #total wild < #cap_total wild as @a[{ANY_SURV}] at @s if dimension minecraft:overworld unless entity @s[name=Farmbot] unless entity @s[name=FarmBot] run function wild:spawn_roll
# behaviours + safety
execute as @e[type=#wild:bases,tag=wild.animal] at @s run function wild:life
# orphaned models (their animal died or was removed): death effect + cleanup
execute as @e[type=minecraft:block_display,tag=wild.core] at @s run function wild:core_check
# blood in the water
execute as @a[scores={{wild.hurt=1..}},{ANY_SURV}] at @s if predicate wild:in_water run function wild:blood
scoreboard players reset @a wild.hurt
""")
fn("spawn_roll", """
# base chance 25% per second per player, scaled by rate (like cows/sheep: a new animal every ~10-20 s in a matching biome)
execute store result score #roll wild run random value 1..400
scoreboard players operation #lim wild = #rate wild
execute if score #roll wild <= #lim wild run function wild:spawn_try
""")
fn("life", f"""
scoreboard players operation #cur wild.id = @s wild.id
# despawn if nobody is near, or if it wandered close to a village
execute unless entity @a[distance=..128] run return run function wild:despawn
execute if entity @e[type=#wild:guarded,distance=..40] run return run function wild:despawn
execute if function wild:village_near run return run function wild:despawn
scoreboard players add @s wild.vz 1
execute if score @s wild.vz matches 20.. run function wild:zone_check
execute unless entity @s[tag=wild.mod] run function wild:unstick
execute if entity @s[tag=wild.mod] run return 0
execute if entity @s[tag=wild.shark] run function wild:b/shark
execute if entity @s[tag=wild.kraken] run function wild:b/kraken
execute if entity @s[tag=wild.crocodile] run function wild:b/crocodile
execute if entity @s[tag=wild.lion] run function wild:b/big_cat
execute if entity @s[tag=wild.lioness] run function wild:b/big_cat
execute if entity @s[tag=wild.tiger] run function wild:b/tiger
execute if entity @s[tag=wild.rhino] run function wild:b/charger
execute if entity @s[tag=wild.hippo] run function wild:b/charger
execute if entity @s[tag=wild.grizzly] run function wild:b/grizzly
execute if entity @s[tag=wild.gorilla] run function wild:b/gorilla
execute if entity @s[tag=wild.cobra] run function wild:b/cobra
execute if entity @s[tag=wild.scorpion] run function wild:b/scorpion
""")
fn("unstick", f"""
execute store result score #x wild run data get entity @s Pos[0] 4
execute store result score #z wild run data get entity @s Pos[2] 4
scoreboard players set #same wild 0
execute if score #x wild = @s wild.px if score #z wild = @s wild.pz run scoreboard players set #same wild 1
scoreboard players operation @s wild.px = #x wild
scoreboard players operation @s wild.pz = #z wild
execute if score #same wild matches 0 run return run scoreboard players set @s wild.stk 0
execute unless entity @a[{ANY_SURV},distance=2.5..20] run return run scoreboard players set @s wild.stk 0
scoreboard players add @s wild.stk 1
# hop over the obstacle toward the player (a real jump with momentum, no teleport)
execute if score @s wild.stk matches 2.. facing entity @p[{ANY_SURV},distance=..20] feet rotated ~ 0 positioned 0.0 0.0 0.0 positioned ^ ^ ^0.32 run summon minecraft:marker ~ ~ ~ {{Tags:["wild.vec"]}}
execute if score @s wild.stk matches 2.. run data modify entity @s Motion set from entity @e[type=minecraft:marker,tag=wild.vec,limit=1] Pos
execute if score @s wild.stk matches 2.. run data modify entity @s Motion[1] set value 0.48d
kill @e[type=minecraft:marker,tag=wild.vec]
execute if score @s wild.stk matches 2.. run scoreboard players set @s wild.stk 0
""")
fn("despawn", """
execute as @e[type=minecraft:block_display,tag=wild.part,distance=..12] if score @s wild.id = #cur wild.id run kill @s
execute as @e[type=minecraft:interaction,tag=wild.hit,distance=..12] if score @s wild.id = #cur wild.id run kill @s
tp @s ~ -400 ~
kill @s
""")
fn("core_check", f"""
scoreboard players operation #cur wild.id = @s wild.id
scoreboard players set #found wild 0
execute as @e[type=#wild:bases,tag=wild.animal,distance=..12] if score @s wild.id = #cur wild.id run scoreboard players set #found wild 1
execute if score #found wild matches 1 run return 0
particle minecraft:poof ~ ~0.6 ~ 0.6 0.4 0.6 0.02 14
execute as @a[{ANY_SURV},distance=..24,limit=1,sort=nearest] run function wild:credit
execute as @e[type=minecraft:block_display,tag=wild.part,distance=..12] if score @s wild.id = #cur wild.id run kill @s
execute as @e[type=minecraft:interaction,tag=wild.hit,distance=..12] if score @s wild.id = #cur wild.id run kill @s
""")
CREDIT = "\n".join(f"execute if entity @e[type=minecraft:block_display,tag=wild.p.{k}.{MODELS[k]['core']},tag=wild.core,distance=..24,limit=1,sort=nearest] run advancement grant @s only wild:kill/{k}" for k in A)
fn("credit", "scoreboard players add @s wild.kills 1\n" + CREDIT)
fn("credit_mod", "scoreboard players add @s wild.kills 1")

# ---------------------------------------------------------------- behaviours
NEAR = lambda r: f"@a[{ANY_SURV},distance=..{r},limit=1,sort=nearest]"
fn("lunge", """
# as an animal: dash 2 blocks toward the nearest survival player (only through air/water)
execute facing entity @a[gamemode=!creative,gamemode=!spectator,distance=..12,limit=1,sort=nearest] feet if block ^ ^0.5 ^1 #wild:passable if block ^ ^0.5 ^2 #wild:passable run tp @s ^ ^ ^2
""")
jdump("wild/tags/block/passable.json", {"values": ["#minecraft:air", "minecraft:water", "minecraft:short_grass", "minecraft:tall_grass", "minecraft:fern",
                                                   "minecraft:large_fern", "minecraft:seagrass", "minecraft:tall_seagrass", "minecraft:kelp", "minecraft:kelp_plant", "minecraft:dead_bush"]})
fn("b/shark", f"""
# out of water too long -> gone; near a swimmer: lunge bites; breach at surface prey
execute unless predicate wild:in_water run scoreboard players add @s wild.dry 1
execute if predicate wild:in_water run scoreboard players set @s wild.dry 0
execute if score @s wild.dry matches 4.. run return run function wild:despawn
scoreboard players add @s wild.t 1
execute if score @s wild.t matches 3.. if entity {NEAR(7)} run function wild:shark_bite
execute if entity @s[tag=wild.frenzy] run effect give @s minecraft:speed 2 1 true
particle minecraft:bubble ~ ~0.4 ~ 0.6 0.2 0.6 0 4
""")
fn("shark_bite", """
scoreboard players set @s wild.t 0
function wild:lunge
playsound minecraft:entity.drowned.swim hostile @a[distance=..24] ~ ~ ~ 1 0.6
execute if entity @a[gamemode=!creative,gamemode=!spectator,distance=..7,predicate=!wild:in_water] if block ~ ~1 ~ minecraft:water unless block ~ ~2 ~ minecraft:water run function wild:breach
""")
fn("breach", """
data modify entity @s Motion[1] set value 0.75d
particle minecraft:splash ~ ~1.5 ~ 1 0.4 1 0.4 40
playsound minecraft:entity.dolphin.splash hostile @a[distance=..32] ~ ~ ~ 1.4 0.6
""")
fn("blood", """
# a hurt swimmer: sharks within 64 go into a frenzy; deep ocean may call one in
particle minecraft:dust{color:[0.6,0.0,0.0],scale:1.4} ~ ~0.6 ~ 0.6 0.4 0.6 0 16
tag @e[tag=wild.shark,distance=..64] add wild.frenzy
execute if biome ~ ~ ~ #minecraft:is_ocean if data storage wild:config {spawning:1b} if predicate {type:"minecraft:random_chance",chance:0.15} unless entity @e[tag=wild.shark,distance=..64] positioned ~12 ~-3 ~8 if block ~ ~ ~ minecraft:water unless entity @e[type=#wild:guarded,distance=..64] run function wild:spawn/shark
""")
fn("b/kraken", f"""
execute unless predicate wild:in_water run scoreboard players add @s wild.dry 1
execute if predicate wild:in_water run scoreboard players set @s wild.dry 0
execute if score @s wild.dry matches 3.. run return run function wild:despawn
scoreboard players add @s wild.t 1
execute if score @s wild.t matches 4.. as {NEAR(6)} if predicate wild:in_water at @s run function wild:kraken_grab
""")
fn("kraken_grab", """
# tentacles drag the swimmer down (negative levitation = sinking) in a cloud of ink
effect give @s minecraft:levitation 2 251 true
effect give @s minecraft:slowness 3 2 true
effect give @s minecraft:blindness 2 0 true
particle minecraft:squid_ink ~ ~1 ~ 1 1 1 0.05 40
playsound minecraft:entity.squid.squirt hostile @a[distance=..24] ~ ~ ~ 1.5 0.5
execute as @e[tag=wild.kraken,distance=..8] run scoreboard players set @s wild.t 0
""")
fn("b/crocodile", f"""
# lurks submerged (eyes at the surface); grabs and death-rolls swimmers or bank-walkers next to the water
scoreboard players add @s wild.t 1
tag @s remove wild.sp
execute if score @s wild.t matches 4 as {NEAR(2.4)} at @s run function wild:croc_roll
execute if entity {NEAR(10)} unless entity {NEAR(3)} if predicate wild:in_water run tag @s add wild.sp
execute if score @s wild.t matches 6.. if entity {NEAR(6)} run function wild:lunge
execute if score @s wild.t matches 6.. run scoreboard players set @s wild.t 2
""")
fn("croc_roll", """
effect give @s minecraft:slowness 1 1 true
execute if predicate wild:in_water run effect give @s minecraft:levitation 1 254 true
playsound minecraft:entity.generic.splash hostile @a[distance=..24] ~ ~ ~ 1.2 0.7
particle minecraft:splash ~ ~0.8 ~ 0.8 0.3 0.8 0.3 30
execute as @e[tag=wild.crocodile,distance=..4] run tag @s add wild.roll
""")
fn("b/big_cat", f"""
# crouch-stalk from far, roar once in range, pounce from close
tag @s remove wild.sp
execute if entity {NEAR(18)} unless entity {NEAR(7)} run tag @s add wild.sp
execute if entity @s[tag=wild.sp] run effect give @s minecraft:slowness 2 0 true
scoreboard players add @s wild.t 1
execute if entity @s[tag=wild.lion] if score @s wild.t matches 8.. if entity {NEAR(20)} run function wild:roar
execute if score @s wild.t matches 3.. if entity {NEAR(7)} unless entity {NEAR(2)} run function wild:pounce
""")
fn("roar", """
scoreboard players set @s wild.t 0
playsound minecraft:entity.ravager.roar hostile @a[distance=..48] ~ ~ ~ 1.6 0.75
particle minecraft:sonic_boom ~ ~1.3 ~ 0 0 0 0 1
""")
fn("pounce", """
scoreboard players set @s wild.t 0
effect give @s minecraft:speed 2 2 true
data modify entity @s Motion[1] set value 0.42d
function wild:lunge
playsound minecraft:entity.hoglin.attack hostile @a[distance=..24] ~ ~ ~ 1 0.6
""")
fn("b/tiger", f"""
# stealth: rustling grass near its prey is the only tell; then a burst pounce
tag @s remove wild.sp
execute if entity {NEAR(22)} unless entity {NEAR(6)} run tag @s add wild.sp
execute if entity @s[tag=wild.sp] run effect give @s minecraft:slowness 2 1 true
execute if entity @s[tag=wild.sp] if predicate {{type:"minecraft:random_chance",chance:0.5}} as {NEAR(22)} at @s run playsound minecraft:block.grass.step ambient @s ^1.5 ^ ^-3 0.8 0.7
scoreboard players add @s wild.t 1
execute if score @s wild.t matches 3.. if entity {NEAR(6)} unless entity {NEAR(2)} run function wild:pounce
""")
fn("b/charger", f"""
# rhino / hippo: head down, sprint, huge knockback (attack_knockback attribute)
scoreboard players add @s wild.t 1
execute if score @s wild.t matches 5.. if entity {NEAR(14)} unless entity {NEAR(3)} run function wild:charge
""")
fn("charge", """
scoreboard players set @s wild.t 0
effect give @s minecraft:speed 3 2 true
playsound minecraft:entity.ravager.roar hostile @a[distance=..40] ~ ~ ~ 1.2 1.2
particle minecraft:campfire_cosy_smoke ~ ~0.2 ~ 0.6 0.1 0.6 0.01 6
""")
fn("b/grizzly", f"""
# territorial: a player inside 16 blocks makes it furious (polar-bear anger targeted at that player)
execute if entity {NEAR(16)} run data modify entity @s AngryAt set from entity {NEAR(16)} UUID
execute if entity {NEAR(16)} run data modify entity @s AngerTime set value 200
tag @s remove wild.sp
execute if entity {NEAR(3)} run tag @s add wild.sp
scoreboard players add @s wild.t 1
execute if score @s wild.t matches 10.. if entity {NEAR(16)} run function wild:growl
""")
fn("growl", """
scoreboard players set @s wild.t 0
playsound minecraft:entity.polar_bear.warning hostile @a[distance=..32] ~ ~ ~ 1.5 0.6
""")
fn("b/gorilla", """
# neutral until hit (vanilla polar-bear anger); when angry it beats its chest before the slam
tag @s remove wild.sp
execute if data entity @s AngryAt run tag @s add wild.sp
scoreboard players add @s wild.t 1
execute if entity @s[tag=wild.sp] if score @s wild.t matches 4.. run function wild:chest_beat
""")
fn("chest_beat", """
scoreboard players set @s wild.t 0
playsound minecraft:block.note_block.basedrum hostile @a[distance=..32] ~ ~ ~ 1.6 0.6
playsound minecraft:block.note_block.basedrum hostile @a[distance=..32] ~ ~ ~ 1.6 0.7
""")
fn("b/cobra", f"""
data modify entity @s Lifetime set value 0
tag @s remove wild.sp
execute if entity {NEAR(6)} run tag @s add wild.sp
scoreboard players add @s wild.t 1
execute if entity @s[tag=wild.sp] if score @s wild.t matches 3.. run function wild:hiss
""")
fn("hiss", """
scoreboard players set @s wild.t 0
playsound minecraft:entity.cat.hiss hostile @a[distance=..16] ~ ~ ~ 1 0.5
""")
fn("b/scorpion", f"""
tag @s remove wild.sp
execute if entity {NEAR(3)} run tag @s add wild.sp
""")
# venom: advancement on being hurt by an endermite (cobra) or cave spider (scorpion) - only our tagged ones apply extra effects
for nm, et, fnn in (("cobra_bite", "endermite", "venom_cobra"), ("scorpion_sting", "cave_spider", "venom_scorpion")):
    jdump(f"wild/advancement/hit/{nm}.json", {"criteria": {"c": {"trigger": "minecraft:entity_hurt_player", "conditions": {"damage": {"type": {
        "source_entity": {"minecraft:entity_type": f"minecraft:{et}"}}}}}}, "rewards": {"function": f"wild:{fnn}"}})
fn("venom_cobra", """
advancement revoke @s only wild:hit/cobra_bite
execute if entity @e[type=minecraft:endermite,tag=wild.cobra,distance=..5] run effect give @s minecraft:poison 8 1
""")
fn("venom_scorpion", """
advancement revoke @s only wild:hit/scorpion_sting
execute if entity @e[type=minecraft:cave_spider,tag=wild.scorpion,distance=..6] run effect give @s minecraft:slowness 5 1
execute if entity @e[type=minecraft:cave_spider,tag=wild.scorpion,distance=..6] run effect give @s minecraft:poison 5 0
""")

# ======================================================================================  advancements tab
def adv(name, parent, icon, title, desc, frame="task", crit=None):
    a = {"criteria": crit or {"c": {"trigger": "minecraft:impossible"}},
         "display": {"icon": {"id": f"minecraft:{icon}"}, "title": {"text": title}, "description": {"text": desc}, "frame": frame,
                     "show_toast": True, "announce_to_chat": True, "hidden": False}}
    if parent: a["parent"] = f"wild:{parent}"
    else: a["display"]["background"] = "minecraft:block/grass_block_top"
    k = name.split("/")[-1]
    if name.startswith("kill/") and k in MOD:   # mod creatures: a real kill counts
        a["criteria"]["m"] = {"trigger": "minecraft:player_killed_entity", "conditions": {"entity": {"type": "minecraft:entity_properties", "entity": "this", "predicate": {"minecraft:entity_type": f"beastsmp:{k}"}}}}
        a["requirements"] = [["c", "m"]]
        a["rewards"] = {"function": "wild:credit_mod"}
    jdump(f"wild/advancement/{name}.json", a)
adv("root", None, "bone", "Wild Earth", "The big animals are back. Some of them are hungry.", crit={"c": {"trigger": "minecraft:tick"}})
ICON = {"shark": "ghast_tear", "kraken": "nautilus_shell", "crocodile": "turtle_scute", "lion": "rabbit_hide", "lioness": "rabbit_hide",
        "tiger": "orange_dye", "hippo": "goat_horn", "rhino": "goat_horn", "grizzly": "bone", "gorilla": "gray_dye", "cobra": "spider_eye", "scorpion": "arrow"}
FR = {"kraken": "challenge", "shark": "goal", "rhino": "goal", "grizzly": "goal", "tiger": "goal"}
for k, a in A.items():
    adv(f"kill/{k}", "root", ICON[k], f"{a['name']} Hunter", f"Defeat a {a['name']}", FR.get(k, "task"))

# ======================================================================================  admin / test
for k in A: fn(f"test/summon_{k}", f"function wild:spawn/{k}")
fn("test/summon_pride", "function wild:spawn/pride")
fn("test/full_check", """
execute in minecraft:overworld run forceload add 5000 5000 5040 5040
schedule function wild:test/full_check2 3s
""")
fn("test/full_check2", "execute in minecraft:overworld run fill 5000 299 5000 5040 299 5040 minecraft:grass_block\n" + "\n".join(
    f"execute in minecraft:overworld positioned {5004 + (i % 4) * 9} 300 {5004 + (i // 4) * 9} run function wild:spawn/{k}" for i, k in enumerate(A))
    + "\nfunction wild:test/status\ndata modify storage wild:dbg now set from storage wild:dbg s\nschedule function wild:test/full_check3 40t")
fn("test/full_check3", """
function wild:test/status
data modify storage wild:dbg later set from storage wild:dbg s
function wild:test/clear
execute in minecraft:overworld run fill 5000 299 5000 5040 299 5040 minecraft:air
execute in minecraft:overworld run forceload remove 5000 5000 5040 5040
""")
fn("test/clear", """
execute as @e[type=#wild:bases,tag=wild.animal] run tp @s ~ -400 ~
kill @e[type=#wild:bases,tag=wild.animal]
kill @e[type=minecraft:block_display,tag=wild.part]
kill @e[type=minecraft:interaction,tag=wild.hit]
""")
fn("config/on", 'data modify storage wild:config spawning set value 1b\ntellraw @s {text:"Wild Earth spawning ON",color:"green"}')
fn("config/off", 'data modify storage wild:config spawning set value 0b\ntellraw @s {text:"Wild Earth spawning OFF",color:"red"}')
fn("test/village_audit", """
# every loaded wild animal that is near villagers or inside/near a village: where, what, why it is still there
data modify storage wild:dbg va set value {near: [], total: 0, near_count: 0, villagers: 0, players: []}
execute store result storage wild:dbg va.total int 1 if entity @e[type=#wild:bases,tag=wild.animal]
execute store result storage wild:dbg va.villagers int 1 if entity @e[type=#wild:guarded]
execute as @e[type=#wild:bases,tag=wild.animal] at @s run function wild:test/va_one
execute store result storage wild:dbg va.near_count int 1 run data get storage wild:dbg va.near
execute as @a at @s run function wild:test/va_player
""")
fn("test/va_one", """
scoreboard players set #va wild 0
execute if entity @e[type=#wild:guarded,distance=..72] run scoreboard players set #va wild 1
execute if function wild:village_near run scoreboard players add #va wild 2
execute if function wild:village_zone run scoreboard players add #va wild 4
execute if score #va wild matches 0 run return 0
data modify storage wild:dbg tmp set value {}
data modify storage wild:dbg tmp.pos set from entity @s Pos
data modify storage wild:dbg tmp.tags set from entity @s Tags
data modify storage wild:dbg tmp.type set from entity @s id
execute store result storage wild:dbg tmp.why int 1 run scoreboard players get #va wild
execute store result storage wild:dbg tmp.villager_dist int 1 if entity @e[type=#wild:guarded,distance=..40]
execute store result storage wild:dbg tmp.player_near int 1 if entity @a[distance=..64]
data modify storage wild:dbg va.near append from storage wild:dbg tmp
""")
fn("test/va_player", """
data modify storage wild:dbg tmp set value {}
data modify storage wild:dbg tmp.name set from entity @s Pos
execute store result storage wild:dbg tmp.villagers_48 int 1 if entity @e[type=#wild:guarded,distance=..48]
execute store result storage wild:dbg tmp.animals_96 int 1 if entity @e[type=#wild:bases,tag=wild.animal,distance=..96]
execute store result storage wild:dbg tmp.in_village int 1 run function wild:village_near
execute store result storage wild:dbg tmp.village_dist int 1 run locate structure #minecraft:village
data modify storage wild:dbg va.players append from storage wild:dbg tmp
""")
fn("test/status", """
data modify storage wild:dbg s set value {}
execute store result storage wild:dbg s.st.try int 1 run scoreboard players get #st_try wild
execute store result storage wild:dbg s.hb.seen int 1 run scoreboard players get #hb_seen wild
execute store result storage wild:dbg s.hb.attacker int 1 run scoreboard players get #hb_att wild
execute store result storage wild:dbg s.hb.do int 1 run scoreboard players get #hb_do wild
execute store result storage wild:dbg s.st.village int 1 run scoreboard players get #st_village wild
execute store result storage wild:dbg s.st.player int 1 run scoreboard players get #st_player wild
execute store result storage wild:dbg s.st.farm int 1 run scoreboard players get #st_farm wild
execute store result storage wild:dbg s.st.ground int 1 run scoreboard players get #st_ground wild
execute store result storage wild:dbg s.st.crowd int 1 run scoreboard players get #st_crowd wild
execute store result storage wild:dbg s.st.land_ok int 1 run scoreboard players get #st_land wild
execute store result storage wild:dbg s.animals int 1 if entity @e[type=#wild:bases,tag=wild.animal]
execute store result storage wild:dbg s.parts int 1 if entity @e[type=minecraft:block_display,tag=wild.part]
data modify storage wild:dbg s.config set from storage wild:config
""")


# ======================================================================================  dens (placed by world generation, like vanilla herds)
# Every new chunk area in a land biome with wild animals may get an invisible den marker (a 1-block structure with a marker entity).
# When a survival player comes within 64 blocks (but not closer than 16), the den produces its animal(s) right there; after that it rests 5 min.
import gzip, io, struct
def _nbt(root):
    f = io.BytesIO()
    def ws(t): b = t.encode(); f.write(struct.pack(">H", len(b))); f.write(b)
    def tid(v):
        if isinstance(v, float): return 6
        if isinstance(v, int): return 3
        if isinstance(v, str): return 8
        if isinstance(v, list): return 9
        if isinstance(v, dict): return 10
    def pay(v):
        t = tid(v)
        if t == 6: f.write(struct.pack(">d", v))
        elif t == 3: f.write(struct.pack(">i", v))
        elif t == 8: ws(v)
        elif t == 9:
            f.write(struct.pack(">bi", tid(v[0]) if v else 0, len(v)))
            for e in v: pay(e)
        elif t == 10:
            for k, e in v.items(): f.write(struct.pack(">b", tid(e))); ws(k); pay(e)
            f.write(b"\0")
    f.write(b"\x0a"); ws(""); pay(root)
    return gzip.compress(f.getvalue())
def den_template(tags):
    return _nbt({"DataVersion": 5023, "size": [1, 1, 1], "palette": [{"id": "minecraft:structure_void"}], "blocks": [{"pos": [0, 0, 0], "state": 0}],
                 "entities": [{"pos": [0.5, 0.5, 0.5], "blockPos": [0, 0, 0], "nbt": {"id": "minecraft:marker", "Tags": tags}}]})
# den worldgen (structure, pool, set, biome tag) ships in the Moon datapack: see moon/stage_dens.py
fn("den/check", f"""
# as + at a den marker, once a second
execute if score @s wild.t matches 1.. run return run scoreboard players remove @s wild.t 1
execute unless entity @a[distance=..64,{ANY_SURV}] run return 0
execute if entity @a[distance=..16] run return 0
execute if entity @e[type=#wild:guarded,distance=..72] run return run kill @s
execute if function wild:village_near run return run kill @s
execute if function wild:village_zone run return run kill @s
execute if score #total wild >= #cap_total wild run return 0
execute if entity @e[tag=wild.animal,distance=..32] run return 0
scoreboard players set @s wild.t 300
scoreboard players add #st_den wild 1
execute positioned over motion_blocking_no_leaves run function wild:den/pop
""")
fn("den/pop", """
execute if block ~ ~-1 ~ minecraft:water run return run function wild:spawn_water
execute if block ~ ~-1 ~ #wild:natural_ground run function wild:spawn_pick
""")
FILES["second"] += "execute if data storage wild:config {spawning:1b} as @e[type=minecraft:marker,tag=wild.den] at @s run function wild:den/check\n"
FILES["test/status"] += ("execute store result storage wild:dbg s.dens_loaded int 1 if entity @e[type=minecraft:marker,tag=wild.den]\n"
                         "execute store result storage wild:dbg s.st.den_pops int 1 run scoreboard players get #st_den wild\n")

exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "stage_hunt.py")).read())

for path, body in FILES.items():
    p = os.path.join(D, "wild", "function", path + ".mcfunction"); os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, "w").write(body)
print(f"wild: {len(A)} animals, {len(FILES)} functions, {sum(len(MODELS[k]['parts']) for k in A)} model parts")

if "--previews" in sys.argv:
    from wild_models import preview_all
    preview_all("/tmp")
