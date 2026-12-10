#!/usr/bin/env python3
"""Builds the Moon datapack (namespace moon) for Minecraft 26.3, plus the rocket blueprint for Blueprints.

usage: build_moon.py <mcmeta_data_dir> <out_datapack_dir> <designs_dir>

Stage 1 contents
  * moon:moon dimension: grey dusty highlands + dark basalt "maria", craters, black sky with bright stars,
    a low fixed sun, no weather, water evaporates, no natural mob spawns, amethyst geodes ("moon crystals"), ores
  * physics on the Moon: 1/6 gravity, big jumps, soft landings (attributes, applied/removed automatically)
  * oxygen: Space Helmet (glass worn on the head) + Oxygen Canisters; O2 bar in the action bar; suffocation without
  * the player-built Moon Rocket: build it on a lodestone launch pad (Blueprints projection "Moon Rocket"),
    fuel barrel, sneak on the beacon in the cockpit -> launch dialog -> countdown, lift-off with riders,
    fade, descent onto the Moon, rocket rebuilt as blocks; same rocket flies you back to its Earth pad
"""
import json, math, os, sys, gzip, io, struct, copy

MC, OUT, DESIGNS = sys.argv[1], sys.argv[2], sys.argv[3]
NS = "moon"
DATA_VERSION = 5023
FILES = {}
def fn(path, body): FILES[path] = body.strip("\n") + "\n"
def jdump(rel, obj):
    p = os.path.join(OUT, "data", rel); os.makedirs(os.path.dirname(p), exist_ok=True)
    json.dump(obj, open(p, "w"), indent=1)
def vanilla(rel): return json.load(open(os.path.join(MC, "data", "minecraft", rel)))

os.makedirs(OUT, exist_ok=True)
json.dump({"pack": {"description": "Moon: dimension, low gravity, oxygen, player-built rocket", "min_format": 121, "max_format": 121}},
          open(os.path.join(OUT, "pack.mcmeta"), "w"))
jdump("minecraft/tags/function/load.json", {"values": ["moon:load"]})
jdump("minecraft/tags/function/tick.json", {"values": ["moon:tick"]})

# =====================================================================================================  WORLD
# Lunar day: its own clock (overworld sleeping never skips it). 48000 ticks = 20 min scorching day + 20 min freezing night.
LUNAR = 48000
jdump("moon/world_clock/lunar.json", {})
def kf(pairs): return [{"ticks": t, "value": v} for t, v in pairs]
jdump("moon/timeline/lunar_day.json", {"clock": "moon:lunar", "period_ticks": LUNAR, "tracks": {
    # no atmosphere: black sky all the time, the Sun just moves across it (0 = noon at tick 12000)
    "minecraft:visual/sun_angle": {"ease": {"cubic_bezier": [0.362, 0.241, 0.638, 0.759]}, "keyframes": kf([(12000, 360.0), (12000, 0.0)])},
    "minecraft:gameplay/sky_light_level": {"keyframes": kf([(266, 1.0), (23734, 1.0), (27340, 0.2), (44660, 0.2)]), "modifier": "multiply"},
    "minecraft:visual/sky_light_factor": {"keyframes": kf([(1460, 1.0), (22540, 1.0), (26280, 0.22), (45720, 0.22)]), "modifier": "multiply"},
    "minecraft:visual/sky_light_color": {"keyframes": kf([(1460, "#ffffff"), (22540, "#ffffff"), (26280, "#8a8aff"), (45720, "#8a8aff")]), "modifier": "multiply"},
}})
jdump("moon/tags/timeline/lunar.json", {"values": ["#minecraft:universal", "moon:lunar_day"]})
jdump("moon/dimension_type/moon.json", {
    "ambient_light": 0.06, "coordinate_scale": 1.0, "default_clock": "moon:lunar", "has_ceiling": False,
    "has_ender_dragon_fight": False, "has_skylight": True, "height": 384,
    "infiniburn": "#minecraft:infiniburn_overworld", "logical_height": 384, "min_y": -64,
    "monster_spawn_block_light_limit": 0, "monster_spawn_light_level": 0,
    "timelines": "#moon:lunar",
    "attributes": {
        "minecraft:visual/sky_color": "#000000", "minecraft:visual/fog_color": "#07070d",
        "minecraft:visual/star_brightness": 1.0, "minecraft:visual/star_angle": 20.0,
        "minecraft:visual/moon_angle": 205.0, "minecraft:visual/moon_phase": "full_moon",
                "minecraft:visual/cloud_height": 2000.0,
        "minecraft:visual/ambient_light_color": "#30303a", "minecraft:visual/sky_light_color": "#d8d8e8",
        "minecraft:gameplay/water_evaporates": True, "minecraft:gameplay/respawn_anchor_works": False,
        "minecraft:gameplay/bed_rule": {"can_set_spawn": "always", "can_sleep": "never", "destroy_on_use": False},
        "minecraft:audio/background_music": {"default": {"max_delay": 9000, "min_delay": 1200, "replace_current_music": True, "sound": "minecraft:music.end"}},
    }})
jdump("moon/dimension/moon.json", {"type": "moon:moon", "generator": {
    "type": "minecraft:noise", "biome_source": {"type": "minecraft:fixed", "biome": "moon:lunar_surface"}, "settings": "moon:moon"}})

ns_ = vanilla("worldgen/noise_settings/overworld.json")
ns_.pop("aquifers", None)
ns_.update(default_block="minecraft:andesite", default_fluid="minecraft:air", sea_level=-64,
           material_rule="moon:moon", disable_mob_generation=True)
jdump("moon/worldgen/noise_settings/moon.json", ns_)
B = lambda b: {"type": "minecraft:block", "result_state": b}
jdump("moon/worldgen/material_rule/moon.json", {"type": "minecraft:sequence", "sequence": [
    "minecraft:bedrock_floor",
    {"type": "minecraft:condition", "if_true": {"type": "minecraft:above_preliminary_surface"}, "then_run": {"type": "minecraft:sequence", "sequence": [
        # dark basalt "maria" (lunar seas) in big patches, bright dusty highlands elsewhere
        {"type": "minecraft:condition", "if_true": {"type": "minecraft:noise_threshold", "is_3d": False, "noise": "minecraft:surface",
                                                    "min_threshold": 0.25, "max_threshold": 10.0},
         "then_run": {"type": "minecraft:sequence", "sequence": [
             {"type": "minecraft:condition", "if_true": "minecraft:on_floor", "then_run": B("minecraft:gray_concrete_powder")},
             {"type": "minecraft:condition", "if_true": "minecraft:under_floor", "then_run": B("minecraft:smooth_basalt")}]}},
        {"type": "minecraft:condition", "if_true": "minecraft:on_floor", "then_run": B("minecraft:light_gray_concrete_powder")},
        {"type": "minecraft:condition", "if_true": "minecraft:under_floor", "then_run": B("minecraft:calcite")}]}},
    {"type": "minecraft:condition", "if_true": {"type": "minecraft:vertical_gradient", "false_at_and_above": {"absolute": 8},
                                                "random_name": "moon:deep", "true_at_and_below": {"absolute": 0}},
     "then_run": B("minecraft:deepslate")}]})
jdump("moon/worldgen/biome/lunar_surface.json", {
    "attributes": {"minecraft:gameplay/natural_mob_spawns": {"argument": {"spawn_costs": {}, "spawns_by_category": {}}, "modifier": "overlay"}},
    "carvers": [], "downfall": 0.0, "effects": {"water_color": "#3f76e4"},
    "features": [[], [], ["minecraft:amethyst_geode"], [], [], [], ["minecraft:ore_copper", "minecraft:ore_gold", "minecraft:ore_diamond_medium"], [], [], [], []],
    "has_precipitation": False, "temperature": 0.5})

# ---------- crater templates (structure .nbt): air bowl + raised rim + dusty floor; outside the crater nothing is touched
def nbt_bytes(root):
    f = io.BytesIO()
    def ws(s): b = s.encode(); f.write(struct.pack(">H", len(b))); f.write(b)
    def tag(v):
        if isinstance(v, bool): return 1
        if isinstance(v, int): return 3
        if isinstance(v, str): return 8
        if isinstance(v, dict): return 10
        if isinstance(v, list): return 9
    def pay(v):
        t = tag(v)
        if t == 1: f.write(struct.pack(">b", int(v)))
        elif t == 3: f.write(struct.pack(">i", v))
        elif t == 8: ws(v)
        elif t == 9:
            f.write(struct.pack(">bi", tag(v[0]) if v else 0, len(v)))
            for e in v: pay(e)
        elif t == 10:
            for k, e in v.items(): f.write(struct.pack(">b", tag(e))); ws(k); pay(e)
            f.write(b"\0")
    f.write(b"\x0a"); ws(""); pay(root)
    return gzip.compress(f.getvalue())

def structure_nbt(blocks):
    """blocks: {(x,y,z): (name, props)} -> structure template bytes"""
    xs, ys, zs = zip(*blocks)
    mn = (min(xs), min(ys), min(zs))
    pal, idx, out = [], {}, []
    for p, (n, pr) in sorted(blocks.items()):
        key = (n, tuple(sorted(pr.items())))
        if key not in idx: idx[key] = len(pal); pal.append(dict(id=n, **({"properties": dict(pr)} if pr else {})))   # 26.3 structure palette keys
        out.append({"pos": [p[0] - mn[0], p[1] - mn[1], p[2] - mn[2]], "state": idx[key]})
    size = [max(xs) - mn[0] + 1, max(ys) - mn[1] + 1, max(zs) - mn[2] + 1]
    return nbt_bytes({"DataVersion": DATA_VERSION, "size": size, "palette": pal, "blocks": out, "entities": []})

def crater(R, D, seed):
    import random; rnd = random.Random(seed)
    S = 9 + D      # template y of the original surface level (the start is placed S below the surface)
    blk = {}
    for x in range(-R - 4, R + 5):
        for z in range(-R - 4, R + 5):
            r = math.hypot(x, z) + rnd.uniform(-0.6, 0.6)
            if r < R:
                floor = S - int(round(D * (1 - (r / R) ** 2)))
                for y in range(floor + 1, S + 6): blk[(x, y, z)] = ("minecraft:air", {})
                blk[(x, floor, z)] = ("minecraft:gray_concrete_powder" if rnd.random() < 0.7 else "minecraft:light_gray_concrete_powder", {})
                if r < R * 0.35 and rnd.random() < 0.05: blk[(x, floor + 1, z)] = ("minecraft:tuff", {})
            elif r < R + 4:
                h = int(round(3.2 * math.exp(-((r - R - 0.5) ** 2) / 2.2)))
                for y in range(S + 1, S + 1 + h): blk[(x, y, z)] = ("minecraft:calcite" if y < S + h else "minecraft:light_gray_concrete_powder", {})
                if h == 0 and rnd.random() < 0.04: blk[(x, S + 1, z)] = ("minecraft:andesite", {})
    return blk, S
os.makedirs(os.path.join(OUT, "data/moon/structure"), exist_ok=True)
for name, R, D, sp, sep, salt in (("crater_small", 6, 4, 8, 3, 61119), ("crater_medium", 11, 6, 14, 5, 61120), ("crater_large", 18, 9, 28, 10, 61121)):
    blk, S = crater(R, D, salt)
    S = S - min(p[1] for p in blk)      # template y=0 is the deepest floor block; the surface sits S above it
    open(os.path.join(OUT, f"data/moon/structure/{name}.nbt"), "wb").write(structure_nbt(blk))
    jdump(f"moon/worldgen/template_pool/{name}.json", {"elements": [{"element": {"element_type": "minecraft:single_pool_element",
          "location": f"moon:{name}", "processors": {"processors": []}, "projection": "rigid"}, "weight": 1}], "fallback": "minecraft:empty"})
    jdump(f"moon/worldgen/structure/{name}.json", {"type": "minecraft:jigsaw", "biomes": "moon:lunar_surface", "max_distance_from_center": R + 8,
          "project_start_to_heightmap": "WORLD_SURFACE_WG", "size": 1, "spawn_overrides": {}, "start_height": {"absolute": -S},
          "start_pool": f"moon:{name}", "step": "surface_structures", "terrain_adaptation": "none", "use_expansion_hack": False})
    jdump(f"moon/worldgen/structure_set/{name}.json", {"placement": {"type": "minecraft:random_spread", "salt": salt, "separation": sep, "spacing": sp},
          "structures": [{"structure": f"moon:{name}", "weight": 1}]})

# =====================================================================================================  ITEMS
HELMET = ('minecraft:structure_block[minecraft:item_model="minecraft:glass",minecraft:equippable={slot:"head",swappable:true},minecraft:max_stack_size=1,'
          'minecraft:item_name={text:"Space Helmet",color:"aqua"},minecraft:rarity="rare",minecraft:custom_data={moon:{helmet:1b}},'
          'minecraft:lore=[{text:"Lets you breathe on the Moon",color:"gray",italic:false},{text:"Uses Oxygen Canisters from your inventory",color:"gray",italic:false}]]')
CANISTER = ('minecraft:command_block[minecraft:item_model="minecraft:glass_bottle",minecraft:max_stack_size=16,'
            'minecraft:item_name={text:"Oxygen Canister",color:"aqua"},minecraft:custom_data={moon:{o2:1b}},'
            'minecraft:lore=[{text:"+5 minutes of oxygen",color:"gray",italic:false}]]')
def recipe(name, obj): jdump(f"moon/recipe/{name}.json", obj)
recipe("space_helmet", {"type": "minecraft:crafting_shaped", "category": "equipment", "pattern": ["IGI", "G G", "TGT"],
       "key": {"I": "minecraft:iron_ingot", "G": "minecraft:glass", "T": "minecraft:tinted_glass"},
       "result": {"id": "minecraft:structure_block", "count": 1, "components": {
           "minecraft:item_model": "minecraft:glass", "minecraft:equippable": {"slot": "head", "swappable": True}, "minecraft:max_stack_size": 1,
           "minecraft:item_name": {"text": "Space Helmet", "color": "aqua"}, "minecraft:rarity": "rare",
           "minecraft:custom_data": {"moon": {"helmet": True}},
           "minecraft:lore": [{"text": "Lets you breathe on the Moon", "color": "gray", "italic": False},
                              {"text": "Uses Oxygen Canisters from your inventory", "color": "gray", "italic": False}]}}})
recipe("oxygen_canister", {"type": "minecraft:crafting_shapeless", "category": "misc",
       "ingredients": ["minecraft:glass_bottle", "#minecraft:leaves", "#minecraft:leaves", "minecraft:kelp"],
       "result": {"id": "minecraft:command_block", "count": 2, "components": {
           "minecraft:item_model": "minecraft:glass_bottle", "minecraft:max_stack_size": 16,
           "minecraft:item_name": {"text": "Oxygen Canister", "color": "aqua"}, "minecraft:custom_data": {"moon": {"o2": True}},
           "minecraft:lore": [{"text": "+5 minutes of oxygen", "color": "gray", "italic": False}]}}})

jdump("moon/advancement/recipes.json", {"criteria": {"tick": {"trigger": "minecraft:tick"}},
      "rewards": {"recipes": ["moon:space_helmet", "moon:oxygen_canister", "moon:suit_chest", "moon:suit_legs", "moon:suit_boots"]}})

# =====================================================================================================  ROCKET DESIGN
# coordinates: x/z around the rocket axis, y from the launch pad (y=0). "front" (ladder, door, fuel barrel) is -z.
R = {}
PAD = {}
for x in range(-2, 3):
    for z in range(-2, 3): PAD[(x, 0, z)] = ("polished_blackstone_bricks", {})
PAD[(0, 0, 0)] = ("lodestone", {})
FACE = {(1, 0): "east", (-1, 0): "west", (0, 1): "south", (0, -1): "north"}
for x in range(-1, 2):
    for z in range(-1, 2):
        if x and z: R[(x, 1, z)] = ("crying_obsidian", {})
        elif x or z: R[(x, 1, z)] = ("blast_furnace", {"facing": FACE[(x, z)], "lit": "false"})
        else: R[(0, 1, 0)] = ("netherite_block", {})
for y in range(1, 4):
    for (x, z) in ((2, 0), (-2, 0), (0, 2)): R[(x, y, z)] = ("white_concrete", {})
for (x, z) in ((3, 0), (-3, 0), (0, 3)): R[(x, 1, z)] = ("white_concrete", {})
for y in range(2, 13):
    for x in range(-1, 2):
        for z in range(-1, 2):
            if x and z: R[(x, y, z)] = ("quartz_pillar", {"axis": "y"})
            elif x or z: R[(x, y, z)] = ("red_concrete" if y == 6 else "white_concrete", {})
            elif y <= 8: R[(0, y, 0)] = ("iron_block", {})
R[(0, 9, 0)] = ("beacon", {})
R.pop((0, 10, 0), None); R.pop((0, 11, 0), None)                       # the cockpit (air, not checked)
R[(0, 12, 0)] = ("sea_lantern", {})
for (x, z) in ((1, 0), (-1, 0), (0, 1)):
    for y in (10, 11): R[(x, y, z)] = ("tinted_glass", {})
R[(0, 10, -1)] = ("dark_oak_door", {"facing": "south", "half": "lower", "hinge": "left", "open": "false", "powered": "false"})
R[(0, 11, -1)] = ("dark_oak_door", {"facing": "south", "half": "upper", "hinge": "left", "open": "false", "powered": "false"})
R[(0, 2, -1)] = ("barrel", {"facing": "north", "open": "false"})
for y in range(3, 10): R[(0, y, -2)] = ("ladder", {"facing": "north", "waterlogged": "false"})
for x in range(-1, 2):
    for z in range(-1, 2): R[(x, 13, z)] = ("white_concrete" if (x or z) else "red_concrete", {})
for (x, z) in ((0, 0), (1, 0), (-1, 0), (0, 1), (0, -1)): R[(x, 14, z)] = ("white_concrete", {})
R[(0, 15, 0)] = ("iron_block", {})
R[(0, 16, 0)] = ("dragon_head", {"rotation": "8", "powered": "false"})
BEACON_Y = 9
FUEL = (0, 2, -1)
SEAT = (0, 10, 0)

DIRS = ["north", "east", "south", "west"]
def rot_props(props, k):
    out = {}
    for key, v in props.items():
        if key == "facing" and v in DIRS: out[key] = DIRS[(DIRS.index(v) + k) % 4]
        elif key == "axis" and v in ("x", "z") and k % 2: out[key] = "z" if v == "x" else "x"
        elif key == "rotation": out[key] = str((int(v) + 4 * k) % 16)
        else: out[key] = v
    return out
def state(n, pr): return f"minecraft:{n}" + ("[" + ",".join(f"{a}={b}" for a, b in sorted(pr.items())) + "]" if pr else "")
def bsnbt(n, pr): return ('"minecraft:%s"' % n) if not pr else ('{id:"minecraft:%s",properties:{%s}}' % (n, ",".join(f'{a}:"{b}"' for a, b in sorted(pr.items()))))  # 26.x display block_state
def loc(x, y, z): return f"^{x} ^{y - BEACON_Y} ^{z}"   # local coords from the beacon block's centre (rotation set by the caller)
YAW = {0: "0", 1: "90", 2: "180", 3: "-90"}

# blueprint for players (Blueprints projection) - pad + rocket, pad centre at the design origin
bp = {}
for (x, y, z), v in list(PAD.items()) + list(R.items()): bp[(x, y, z)] = ("minecraft:" + v[0], v[1])
open(os.path.join(DESIGNS, "Moon_Rocket.nbt"), "wb").write(structure_nbt(bp))

# check: counts wrong blocks (#bad) for the current rotation; ids only (states are free)
CHECK = [f"execute unless block {loc(x, y, z)} minecraft:{n} run scoreboard players add #bad moon 1" for (x, y, z), (n, pr) in sorted({**PAD, **R}.items())]
fn("rocket/check", "scoreboard players set #bad moon 0\n" + "\n".join(CHECK))
# blocks -> displays (one function per rotation), blocks removed, blocks rebuilt
ORDER = sorted(R, key=lambda p: (0 if R[p][0] in ("ladder", "dark_oak_door") else 1, -p[1]))   # attached blocks first, top down
fn("rocket/clear", "\n".join(f"setblock {loc(*p)} minecraft:air strict" for p in ORDER))
for k in range(4):
    disp = []
    for (x, y, z), (n, pr) in sorted(R.items()):
        if n == "dragon_head":
            disp.append(f"summon minecraft:item_display ^{x} ^{y - BEACON_Y + 0.5} ^{z} {{Tags:[\"moon.fly\",\"moon.rk\"],item:{{id:\"minecraft:dragon_head\",count:1}},teleport_duration:2,transformation:{{left_rotation:[0f,0f,0f,1f],right_rotation:[0f,0f,0f,1f],translation:[0f,0f,0f],scale:[1f,1f,1f]}}}}")
            continue
        disp.append(f"summon minecraft:block_display {loc(x, y, z)} {{Tags:[\"moon.fly\",\"moon.rk\"],block_state:{bsnbt(n, rot_props(pr, k))},"
                    "teleport_duration:2,transformation:{left_rotation:[0f,0f,0f,1f],right_rotation:[0f,0f,0f,1f],translation:[-0.5f,0f,-0.5f],scale:[1f,1f,1f]}}")
    fn(f"rocket/displays_{k}", "\n".join(disp))
    build = [f"setblock {loc(*p)} {state(R[p][0], rot_props(R[p][1], k))} strict" for p in sorted(R, key=lambda p: (1 if R[p][0] in ("ladder", "dark_oak_door") else 0, p[1]))]
    fn(f"rocket/build_{k}", "\n".join(build))
    pad = [f"setblock {loc(*p)} {state(*PAD[p])}" for p in sorted(PAD)]
    fn(f"rocket/pad_{k}", "\n".join(pad))
fn("rocket/clear_space", f"fill ^-3 ^{1 - BEACON_Y} ^-3 ^3 ^{17 - BEACON_Y} ^3 minecraft:air")
fx, fy, fz = FUEL
FUEL_AT = loc(fx, fy, fz)

# =====================================================================================================  FUNCTIONS
fn("load", """
scoreboard objectives add moon dummy
scoreboard objectives add moon.o2 dummy
scoreboard objectives add moon.heat dummy
scoreboard objectives add moon.envt dummy
scoreboard objectives add moon.sn dummy
scoreboard objectives add moon.id dummy
scoreboard objectives add moon.seen dummy
scoreboard objectives add moon.launch trigger
scoreboard objectives add moon.talk trigger
scoreboard objectives add moon.mlu minecraft.mined:minecraft.budding_amethyst
scoreboard objectives add moon.mhe minecraft.mined:minecraft.amethyst_cluster
scoreboard objectives add moon.age dummy
function moon:e1/load
function moon:e2/load
function moon:people/load
function moon:mob/load
function moon:boss/load
scoreboard objectives add moon.story dummy
scoreboard objectives add moon.st dummy
scoreboard objectives add moon.q1 dummy
scoreboard objectives add moon.q2 dummy
scoreboard objectives add moon.q3 dummy
scoreboard objectives add moon.q4 dummy
scoreboard objectives add moon.q5 dummy
scoreboard objectives add moon.q6 dummy
scoreboard objectives add moon.q7 dummy
scoreboard players set #c20 moon 20
scoreboard players set #c10 moon 10
scoreboard players set #c3 moon 3
execute unless score #ids moon matches 1.. run scoreboard players set #ids moon 0
# a restart/reload in the middle of a flight: cancel it cleanly
execute if score #flight moon matches 1.. run function moon:flight/abort
""")
fn("flight/abort", """
execute as @a[tag=moon.pass] run ride @s dismount
effect give @a[tag=moon.pass] minecraft:slow_falling 20 0 true
kill @e[tag=moon.fly]
kill @e[tag=moon.rk]
kill @e[type=minecraft:marker,tag=moon.land]
tellraw @a[tag=moon.pass] {text:"[Rocket] The flight was interrupted (server restart). The rocket did not survive - rebuild it from your blueprint.",color:"red"}
tag @a remove moon.pass
scoreboard players set #flight moon 0
""")
fn("tick", """
scoreboard players add #clock moon 1
scoreboard players operation #m moon = #clock moon
scoreboard players operation #m moon %= #c20 moon
execute if score #m moon matches 0 run function moon:second
execute as @a[scores={moon.launch=1..}] at @s run function moon:rocket/trigger
execute as @a[scores={moon.talk=1..}] at @s run function moon:npc/talk
execute as @a[scores={moon.mlu=1..}] at @s if dimension moon:moon run function moon:mat/lunarite
execute as @a[scores={moon.mlu=1..}] run scoreboard players set @s moon.mlu 0
execute as @a[scores={moon.mhe=1..}] at @s if dimension moon:moon run function moon:mat/he3
execute as @a[scores={moon.mhe=1..}] run scoreboard players set @s moon.mhe 0
execute as @e[type=minecraft:block_display,tag=moon.meteor] at @s run function moon:meteor/tick
function moon:e2/tick
function moon:people/tick
function moon:mob/tick
function moon:boss/tick
execute as @a[predicate=moon:sneaking] at @s if block ~ ~-0.2 ~ minecraft:beacon if block ~ ~-9.2 ~ minecraft:lodestone run function moon:rocket/sneak
execute as @a[scores={moon.sn=1..},predicate=!moon:sneaking] run scoreboard players set @s moon.sn 0
execute if score #flight moon matches 1.. run function moon:flight/tick
# vacuum: no gliding, no firework boosts
execute as @a[predicate=moon:gliding] at @s if dimension moon:moon run function moon:vacuum/noglide
execute in moon:moon as @e[type=minecraft:firework_rocket,distance=0..] at @s run function moon:vacuum/fizzle
""")
jdump("moon/predicate/gliding.json", {"type": "minecraft:entity_properties", "entity": "this", "predicate": {"minecraft:flags": {"is_fall_flying": True}}})
jdump("moon/predicate/on_ground.json", {"type": "minecraft:entity_properties", "entity": "this", "predicate": {"minecraft:flags": {"is_on_ground": True}}})
# an elytra loses its glider component only while it is being used on the Moon, and gets it back on landing / leaving
jdump("moon/item_modifier/noglide.json", {"type": "minecraft:sequence", "functions": [
    {"type": "minecraft:set_components", "components": {"!minecraft:glider": {}}},
    {"type": "minecraft:set_custom_data", "tag": "{moon:{noglide:1b}}"}]})
jdump("moon/item_modifier/reglide.json", {"type": "minecraft:set_components", "components": {"minecraft:glider": {}, "!minecraft:custom_data": {}}})
fn("vacuum/noglide", """
item modify entity @s armor.chest moon:noglide
title @s actionbar {text:"No air to glide on.",color:"gray",italic:true}
playsound minecraft:block.fire.extinguish player @s ~ ~ ~ 0.4 1.6
""")
fn("vacuum/fizzle", """
particle minecraft:smoke ~ ~ ~ 0.1 0.1 0.1 0.02 6
kill @s
""")
fn("vacuum/reglide", """
execute if items entity @s armor.chest *[minecraft:custom_data~{moon:{noglide:1b}}] run item modify entity @s armor.chest moon:reglide
execute if items entity @s weapon.mainhand *[minecraft:custom_data~{moon:{noglide:1b}}] run item modify entity @s weapon.mainhand moon:reglide
execute if items entity @s weapon.offhand *[minecraft:custom_data~{moon:{noglide:1b}}] run item modify entity @s weapon.offhand moon:reglide
""")
fn("vacuum/fire", """
# no oxygen, no flames (water already evaporates here, like in the Nether)
fill ~-6 ~-3 ~-6 ~6 ~3 ~6 minecraft:air replace #minecraft:fire
""")
jdump("moon/predicate/sneaking.json", {"type": "minecraft:entity_properties", "entity": "this", "predicate": {"minecraft:flags": {"is_sneaking": True}}})
fn("second", """
scoreboard players enable @a moon.launch
function moon:temp/clock
function moon:event/second
function moon:outpost/check
function moon:meteor/second
function moon:e1/second
function moon:e2/second
function moon:people/second
function moon:mob/second
function moon:boss/second
function moon:g/second
execute as @a at @s unless dimension moon:moon run function moon:vacuum/reglide
execute as @a[predicate=moon:on_ground] at @s if dimension moon:moon run function moon:vacuum/reglide
execute as @a at @s if dimension moon:moon run function moon:vacuum/fire
execute as @a at @s if dimension moon:moon run function moon:on_moon
execute as @e[tag=moon.phys] at @s unless dimension moon:moon run function moon:physics_off
execute in moon:moon as @e[distance=0..,type=!minecraft:player,type=!minecraft:item,type=!minecraft:block_display,type=!minecraft:item_display,type=!minecraft:text_display,type=!minecraft:marker,type=!minecraft:armor_stand,type=!minecraft:interaction,tag=!moon.phys,tag=!moon.mob,tag=!moon.boss,tag=!moon.fbase] run function moon:physics_on
execute in moon:moon as @e[tag=moon.phys,tag=moon.mob] run function moon:physics_off
execute in moon:moon as @e[tag=moon.phys,tag=moon.boss] run function moon:physics_off
""")
fn("on_moon", """
execute unless entity @s[tag=moon.phys] run function moon:physics_on
execute unless entity @s[tag=moon.boots] run function moon:boots_on
execute if entity @s[gamemode=!creative,gamemode=!spectator] run function moon:temp/tick
execute if entity @s[gamemode=!creative,gamemode=!spectator] run function moon:oxygen
execute unless score @s moon.seen matches 1 run function moon:first_visit
execute unless score @s moon.story matches -2147483648.. run scoreboard players set @s moon.story 0
execute if entity @s[gamemode=!spectator] run function moon:story/tick
function moon:mob/player
""")
fn("boots_on", """
tag @s add moon.boots
attribute @s minecraft:knockback_resistance modifier add moon:boots 0.7 add_value
attribute @s minecraft:explosion_knockback_resistance modifier add moon:boots_x 0.7 add_value
""")
fn("physics_on", """
tag @s add moon.phys
attribute @s minecraft:gravity modifier add moon:low_gravity -0.83 add_multiplied_total
attribute @s minecraft:jump_strength modifier add moon:jump -0.18 add_multiplied_total
attribute @s minecraft:safe_fall_distance modifier add moon:fall 9 add_value
attribute @s minecraft:fall_damage_multiplier modifier add moon:fall_mult -0.5 add_multiplied_total
""")
fn("physics_off", """
tag @s remove moon.phys
attribute @s minecraft:gravity modifier remove moon:low_gravity
attribute @s minecraft:knockback_resistance modifier remove moon:boots
attribute @s minecraft:explosion_knockback_resistance modifier remove moon:boots_x
tag @s remove moon.boots
attribute @s minecraft:jump_strength modifier remove moon:jump
attribute @s minecraft:safe_fall_distance modifier remove moon:fall
attribute @s minecraft:fall_damage_multiplier modifier remove moon:fall_mult
""")
fn("oxygen", f"""
# O2 in seconds. Helmet: up to 300, refilled by canisters. No helmet: 15 s of held breath, then suffocation.
execute if function moon:outpost/inside run return run function moon:outpost/breathe
execute if function moon:people/inside run return run function moon:people/breathe
execute unless score @s moon.o2 matches -2147483648.. run scoreboard players set @s moon.o2 15
execute if items entity @s armor.head minecraft:structure_block[minecraft:custom_data~{{moon:{{helmet:1b}}}}] if score @s moon.o2 matches ..30 if items entity @s container.* minecraft:command_block[minecraft:custom_data~{{moon:{{o2:1b}}}}] run function moon:use_canister
execute unless items entity @s armor.head minecraft:structure_block[minecraft:custom_data~{{moon:{{helmet:1b}}}}] if score @s moon.o2 matches 16.. run scoreboard players set @s moon.o2 15
scoreboard players remove @s moon.o2 1
execute if score @s moon.o2 matches ..0 run function moon:suffocate
execute if score @s moon.o2 matches ..-1 run scoreboard players set @s moon.o2 0
function moon:o2_bar
""")
fn("use_canister", """
clear @s minecraft:command_block[minecraft:custom_data~{moon:{o2:1b}}] 1
scoreboard players add @s moon.o2 300
execute if score @s moon.o2 matches 301.. unless items entity @s armor.head *[minecraft:custom_data~{moon:{lhelm:1b}}] run scoreboard players set @s moon.o2 300
execute if score @s moon.o2 matches 601.. run scoreboard players set @s moon.o2 600
playsound minecraft:block.fire.extinguish player @s ~ ~ ~ 0.6 1.8
""")
fn("suffocate", """
damage @s 2 minecraft:drown
title @s actionbar {text:"NO OXYGEN! Wear a Space Helmet and carry Oxygen Canisters",color:"red",bold:true}
""")
STATUS = [("..-60", '{text:" FREEZING",color:"aqua",bold:true}'), ("-59..59", '{text:" ok",color:"dark_gray"}'), ("60..", '{text:" OVERHEATING",color:"red",bold:true}')]
bars = "\n".join(
    f"execute if score @s moon.o2 matches {lo}..{hi} if score @s moon.heat matches {hr} run title @s actionbar [{{text:\"O\\u2082 \",color:\"aqua\"}},{{text:\"{'|' * n}\",color:\"{c}\"}},{{text:\"{'|' * (20 - n)}\",color:\"dark_gray\"}},{{text:\" \",color:\"gray\"}},{{score:{{name:\"@s\",objective:\"moon.o2\"}},color:\"white\"}},{{text:\"s   \",color:\"gray\"}},{{score:{{name:\"@s\",objective:\"moon.envt\"}},color:\"yellow\"}},{{text:\"\\u00b0C\",color:\"yellow\"}},{st}]"
    for n, lo, hi, c in [(n, n * 15 if n else 1, n * 15 + 14 if n < 20 else 99999, "green" if n > 6 else ("yellow" if n > 2 else "red")) for n in range(0, 21)]
    for hr, st in STATUS)
fn("o2_bar", bars)
fn("first_visit", """
scoreboard players set @s moon.seen 1
advancement grant @s only moon:story/root
title @s times 20 80 20
title @s subtitle {text:"Gravity here is weak. Air is not.",color:"gray",italic:true}
title @s title {text:"THE MOON",color:"white",bold:true}
tellraw @s [{text:"\\n[Moon] ",color:"aqua"},{text:"Low gravity: you jump high and fall slowly. Keep your Space Helmet on and carry Oxygen Canisters (glass bottle + 2 leaves + kelp). Your rocket is your way home: sneak on its beacon when it has fuel.",color:"gray"}]
""")

# ---------------- rocket: sneak on the cockpit beacon for 1.5 s -> check -> dialog
fn("rocket/sneak", """
scoreboard players add @s moon.sn 1
execute if score @s moon.sn matches 30 run function moon:rocket/inspect
""")
fn("rocket/find_rot", """
# as player, positioned at the beacon centre: sets #k to the rotation that matches (or -1) and #best to the fewest wrong blocks
scoreboard players set #k moon -1
scoreboard players set #best moon 999
execute rotated 0 0 run function moon:rocket/check
execute if score #bad moon < #best moon run scoreboard players operation #best moon = #bad moon
execute if score #bad moon matches 0 run return run scoreboard players set #k moon 0
execute rotated 90 0 run function moon:rocket/check
execute if score #bad moon < #best moon run scoreboard players operation #best moon = #bad moon
execute if score #bad moon matches 0 run return run scoreboard players set #k moon 1
execute rotated 180 0 run function moon:rocket/check
execute if score #bad moon < #best moon run scoreboard players operation #best moon = #bad moon
execute if score #bad moon matches 0 run return run scoreboard players set #k moon 2
execute rotated -90 0 run function moon:rocket/check
execute if score #bad moon < #best moon run scoreboard players operation #best moon = #bad moon
execute if score #bad moon matches 0 run return run scoreboard players set #k moon 3
""")
fn("rocket/fuel_count", f"""
# positioned at the beacon centre with the rocket's rotation: #rods / #charges in the fuel barrel
execute store result score #rods moon if items block {FUEL_AT} container.* minecraft:blaze_rod
execute store result score #charges moon if items block {FUEL_AT} container.* minecraft:fire_charge
execute store result score #feather moon if items block {FUEL_AT} container.* minecraft:jigsaw[minecraft:item_model="stormtalon:stormtalon_feather"]
execute store result score #breath moon if items block {FUEL_AT} container.* minecraft:dragon_breath
""")
fn("rocket/inspect", f"""
execute if score #flight moon matches 1.. run return run tellraw @s {{text:"Another rocket is in flight right now. Try again in a moment.",color:"gray"}}
execute unless function moon:rocket/ready run return 0
execute if dimension moon:moon run return run dialog show @s moon:launch_earth
dialog show @s moon:launch_moon
""")
fn("rocket/ready", f"""
# as the player on the cockpit beacon: structure complete + fuel + a way home; explains what's missing otherwise
execute align xyz positioned ~0.5 ~-1 ~0.5 run function moon:rocket/find_rot
execute if score #k moon matches -1 run return run function moon:rocket/msg_incomplete
scoreboard players set #need moon 16
execute if dimension moon:moon run scoreboard players set #need moon 8
execute align xyz positioned ~0.5 ~-1 ~0.5 if score #k moon matches 0 rotated 0 0 run function moon:rocket/fuel_count
execute align xyz positioned ~0.5 ~-1 ~0.5 if score #k moon matches 1 rotated 90 0 run function moon:rocket/fuel_count
execute align xyz positioned ~0.5 ~-1 ~0.5 if score #k moon matches 2 rotated 180 0 run function moon:rocket/fuel_count
execute align xyz positioned ~0.5 ~-1 ~0.5 if score #k moon matches 3 rotated -90 0 run function moon:rocket/fuel_count
execute if score #rods moon < #need moon run return run function moon:rocket/no_fuel
execute if score #charges moon < #need moon run return run function moon:rocket/no_fuel
execute unless dimension moon:moon if score #feather moon matches ..0 run return run function moon:rocket/no_special
execute unless dimension moon:moon if score #breath moon matches ..0 run return run function moon:rocket/no_special
execute if dimension moon:moon unless function moon:rocket/has_home run return run function moon:rocket/msg_nohome
return 1
""")
fn("rocket/msg_incomplete", """
tellraw @s [{text:"[Rocket] ",color:"gold"},{text:"Not ready: ",color:"red"},{score:{name:"#best",objective:"moon"},color:"yellow"},{text:" block(s) missing or wrong. Open /trigger build and place the \\"Moon Rocket\\" projection on your launch pad to see what's missing.",color:"gray"}]
return 0
""")
fn("rocket/msg_nohome", """
tellraw @s {text:"This rocket was built on the Moon and has no launch pad on Earth to return to. Fly home in the rocket that brought you.",color:"red"}
return 0
""")
fn("rocket/has_home", f"""
return run execute align xyz positioned ~0.5 ~-1 ~0.5 positioned ~ ~{-BEACON_Y} ~ if entity @e[type=minecraft:marker,tag=moon.pad,distance=..0.8]
""")
fn("rocket/no_special", """
tellraw @s [{text:"[Rocket] ",color:"gold"},{text:"Fuel is in, but leaving Earth's gravity needs more: the fuel barrel must also hold ",color:"gray"},{text:"1 Stormtalon Feather",color:"gold"},{text:" (from the griffin in the End) and ",color:"gray"},{text:"1 Dragon's Breath",color:"light_purple"},{text:" (bottled from the Ender Dragon). It has ",color:"gray"},{score:{name:"#feather",objective:"moon"},color:"yellow"},{text:" feather(s) and ",color:"gray"},{score:{name:"#breath",objective:"moon"},color:"yellow"},{text:" breath.",color:"gray"}]
return 0
""")
fn("rocket/no_fuel", """
function moon:rocket/no_fuel_msg
return 0
""")
fn("rocket/no_fuel_msg", """
tellraw @s [{text:"[Rocket] ",color:"gold"},{text:"Rocket built! But the fuel barrel (by the ladder) needs ",color:"gray"},{score:{name:"#need",objective:"moon"},color:"yellow"},{text:" blaze rods and ",color:"gray"},{score:{name:"#need",objective:"moon"},color:"yellow"},{text:" fire charges. It has ",color:"gray"},{score:{name:"#rods",objective:"moon"},color:"yellow"},{text:" rods, ",color:"gray"},{score:{name:"#charges",objective:"moon"},color:"yellow"},{text:" charges.",color:"gray"}]
""")
def dialog(name, title, lines, yes):
    jdump(f"moon/dialog/{name}.json", {"type": "minecraft:confirmation", "title": title, "can_close_with_escape": True,
          "body": [{"type": "minecraft:plain_message", "width": 300, "contents": l} for l in lines],
          "yes": {"label": {"text": yes, "color": "green", "bold": True}, "action": {"type": "minecraft:run_command", "command": "/trigger moon.launch set 1"}},
          "no": {"label": {"text": "Not yet", "color": "gray"}}})
dialog("launch_moon", {"text": "MOON ROCKET", "color": "gold", "bold": True},
       [{"text": "All systems green. Fuel loaded.", "color": "green"},
        {"text": "The whole fuel barrel will be burned. Everyone standing on or right next to the rocket flies with you.", "color": "gray"},
        {"text": "Bring a Space Helmet and Oxygen Canisters: there is no air on the Moon. Pack 8 blaze rods + 8 fire charges for the trip home. Leaving Earth costs 16 + 16 plus a Stormtalon Feather and a Dragon's Breath.", "color": "yellow"}],
       "LAUNCH TO THE MOON")
dialog("launch_earth", {"text": "RETURN TO EARTH", "color": "aqua", "bold": True},
       [{"text": "Fuel loaded. Course set for your launch pad on Earth.", "color": "green"},
        {"text": "The whole fuel barrel will be burned. Everyone on or next to the rocket comes along.", "color": "gray"}],
       "LAUNCH TO EARTH")

fn("rocket/trigger", """
scoreboard players set @s moon.launch 0
execute if score #flight moon matches 1.. run return run tellraw @s {text:"Another rocket is in flight. Try again in a moment.",color:"gray"}
execute unless block ~ ~-0.2 ~ minecraft:beacon run return run tellraw @s {text:"Stand on the cockpit beacon to launch.",color:"red"}
execute unless block ~ ~-9.2 ~ minecraft:lodestone run return run tellraw @s {text:"Stand on the cockpit beacon to launch.",color:"red"}
execute unless function moon:rocket/ready run return 0
execute align xyz positioned ~0.5 ~-1 ~0.5 run function moon:launch/begin
""")

# ---------------- launch / flight / landing (one flight at a time; #flight = tick counter)
fn("launch/begin", f"""
# as the pilot, positioned at the beacon centre, #k = rotation
scoreboard players operation #fk moon = #k moon
execute if score #fk moon matches 0 rotated 0 0 run function moon:launch/begin_r
execute if score #fk moon matches 1 rotated 90 0 run function moon:launch/begin_r
execute if score #fk moon matches 2 rotated 180 0 run function moon:launch/begin_r
execute if score #fk moon matches 3 rotated -90 0 run function moon:launch/begin_r
""")
fn("launch/begin_r", f"""
# rocket id: from the pad marker (rocket has flown before) or a new one
kill @e[type=minecraft:marker,tag=moon.here]
execute positioned ^ ^{-BEACON_Y} ^ as @e[type=minecraft:marker,tag=moon.pad,distance=..0.8,limit=1] run tag @s add moon.here
execute unless entity @e[type=minecraft:marker,tag=moon.here] positioned ^ ^{-BEACON_Y} ^ run function moon:launch/new_pad
execute as @e[type=minecraft:marker,tag=moon.here,limit=1] run scoreboard players operation #id moon = @s moon.id
tag @e[type=minecraft:marker,tag=moon.here] remove moon.here
scoreboard players set #dir moon 1
execute if dimension moon:moon run scoreboard players set #dir moon 2
# fuel burned, passengers chosen, rocket turns into moving display blocks
function moon:rocket/fuel_burn
tag @a remove moon.pass
tag @s add moon.pass
execute positioned ^ ^{-BEACON_Y} ^ positioned ~-4 ~ ~-4 run tag @a[dx=8,dy=18,dz=8,gamemode=!spectator] add moon.pass
summon minecraft:marker ~ ~ ~ {{Tags:["moon.fly","moon.ctl"]}}
execute if score #fk moon matches 0 run function moon:rocket/displays_0
execute if score #fk moon matches 1 run function moon:rocket/displays_1
execute if score #fk moon matches 2 run function moon:rocket/displays_2
execute if score #fk moon matches 3 run function moon:rocket/displays_3
function moon:rocket/clear
execute as @a[tag=moon.pass] run function moon:launch/seat
scoreboard players set #flight moon 1
""")
fn("launch/new_pad", """
scoreboard players add #ids moon 1
summon minecraft:marker ~ ~ ~ {Tags:["moon.pad","moon.here"]}
scoreboard players operation @e[type=minecraft:marker,tag=moon.here] moon.id = #ids moon
""")
fn("rocket/fuel_burn", f"""
execute positioned {FUEL_AT} run function moon:rocket/empty_barrel
""")
fn("rocket/empty_barrel", "\n".join(f"item replace block ~ ~ ~ container.{i} with minecraft:air" for i in range(27)))
fn("launch/seat", f"""
# one invisible seat per passenger inside the hull; re-mounted every tick during the flight
summon minecraft:armor_stand ~ ~1 ~ {{Tags:["moon.fly","moon.seat","moon.newseat"],Invisible:1b,Marker:1b,NoGravity:1b,Invulnerable:1b,Silent:1b}}
ride @s mount @e[type=minecraft:armor_stand,tag=moon.newseat,limit=1]
tag @e[type=minecraft:armor_stand,tag=moon.newseat] remove moon.newseat
""")
fn("flight/tick", f"""
scoreboard players add #flight moon 1
execute if score #flight moon matches 700.. run return run function moon:flight/abort
execute as @a[tag=moon.pass] unless predicate moon:riding run ride @s mount @e[type=minecraft:armor_stand,tag=moon.seat,limit=1,sort=nearest]
execute as @e[type=minecraft:marker,tag=moon.ctl,limit=1] at @s run function moon:flight/step
""")
jdump("moon/predicate/riding.json", {"type": "minecraft:entity_properties", "entity": "this", "predicate": {"minecraft:vehicle": {}}})
# countdown 10 s, lift-off accelerating, fade at the top, arrival
UP = [(200, 219, "0.08"), (220, 239, "0.2"), (240, 259, "0.4"), (260, 279, "0.7"), (280, 299, "1.1")]
up_lines = "\n".join(f"execute if score #flight moon matches {a}..{b} as @e[tag=moon.fly] at @s run tp @s ~ ~{v} ~" for a, b, v in UP)
count = "\n".join(f"execute if score #flight moon matches {20 * (10 - n) + 2} run title @a[tag=moon.pass] title {{text:\"{n}\",color:\"{'red' if n <= 3 else 'gold'}\",bold:true}}" for n in range(10, 0, -1))
fn("flight/step", f"""
# as/at the controller (moves with the rocket)
execute if score #flight moon matches 2 run title @a[tag=moon.pass] times 0 25 5
execute if score #flight moon matches 2 run title @a[tag=moon.pass] subtitle {{text:"Engines spooling up...",color:"gray"}}
{count}
execute if score #flight moon matches 2..199 run particle minecraft:campfire_cosy_smoke ~ ~{1 - BEACON_Y} ~ 1.5 0.2 1.5 0.02 6 force
execute if score #flight moon matches 140..199 run particle minecraft:flame ~ ~{1 - BEACON_Y} ~ 0.6 0.1 0.6 0.05 12 force
execute if score #flight moon matches 20 run playsound minecraft:block.beacon.activate master @a[distance=..64] ~ ~ ~ 2 0.5
execute if score #flight moon matches 100 run playsound minecraft:block.respawn_anchor.charge master @a[distance=..64] ~ ~ ~ 2 0.5
execute if score #flight moon matches 160 run playsound minecraft:entity.warden.sonic_charge master @a[distance=..64] ~ ~ ~ 2 0.6
execute if score #flight moon matches 200 run title @a[tag=moon.pass] title {{text:"LIFT-OFF!",color:"gold",bold:true}}
execute if score #flight moon matches 200 run playsound minecraft:entity.generic.explode master @a[distance=..96] ~ ~ ~ 3 0.5
execute if score #flight moon matches 200 run particle minecraft:explosion_emitter ~ ~{-BEACON_Y} ~ 1 0.2 1 0 3 force
execute if score #flight moon matches 200 run particle minecraft:cloud ~ ~{-BEACON_Y} ~ 4 0.3 4 0.2 120 force
execute if score #flight moon matches 200..299 run particle minecraft:flame ~ ~{-BEACON_Y - 1} ~ 0.4 0.6 0.4 0.08 25 force
execute if score #flight moon matches 200..299 run particle minecraft:large_smoke ~ ~{-BEACON_Y - 2} ~ 0.8 1 0.8 0.05 10 force
execute if score #flight moon matches 200..299 if score #m moon matches 0 run playsound minecraft:item.firecharge.use master @a[distance=..96] ~ ~ ~ 2 0.5
{up_lines}
execute if score #flight moon matches 285 run effect give @a[tag=moon.pass] minecraft:blindness 4 0 true
execute if score #flight moon matches 290 run effect give @a[tag=moon.pass] minecraft:darkness 4 0 true
execute if score #flight moon matches 300 run function moon:flight/jump
execute if score #flight moon matches 340 run function moon:flight/arrive_start
execute if score #flight moon matches 341..426 run function moon:flight/descend
""")
fn("flight/jump", f"""
# leave: remove the Earth/Moon side rocket, move passengers + controller to the destination sky
scoreboard players set #arr moon 0
execute store result storage moon:f id int 1 run scoreboard players get #id moon
execute as @a[tag=moon.pass] run ride @s dismount
kill @e[type=minecraft:armor_stand,tag=moon.seat]
kill @e[tag=moon.rk]
kill @e[type=minecraft:marker,tag=moon.ctl]
execute if score #dir moon matches 1 run function moon:flight/to_moon with storage moon:f
execute if score #dir moon matches 2 run function moon:flight/to_earth with storage moon:f
""")
fn("flight/to_moon", """
# landing spot on the Moon for this rocket id: a grid around (200,200); remembered as the rocket's Moon pad
$scoreboard players set #x moon $(id)
scoreboard players operation #lx moon = #x moon
scoreboard players set #c8 moon 8
scoreboard players operation #lx moon %= #c8 moon
scoreboard players operation #lz moon = #x moon
scoreboard players operation #lz moon /= #c8 moon
scoreboard players set #c48 moon 48
scoreboard players operation #lx moon *= #c48 moon
scoreboard players operation #lz moon *= #c48 moon
scoreboard players add #lx moon 200
scoreboard players add #lz moon 200
execute store result storage moon:f x int 1 run scoreboard players get #lx moon
execute store result storage moon:f z int 1 run scoreboard players get #lz moon
data modify storage moon:f dim set value "moon:moon"
function moon:flight/goto with storage moon:f
""")
fn("flight/to_earth", """
$data modify storage moon:f x set from storage moon:db r$(id).x
$data modify storage moon:f z set from storage moon:db r$(id).z
$data modify storage moon:f y set from storage moon:db r$(id).y
$data modify storage moon:f dim set from storage moon:db r$(id).dim
function moon:flight/goto with storage moon:f
""")
fn("flight/goto", """
$execute in $(dim) run forceload add $(x) $(z)
$execute in $(dim) run tp @a[tag=moon.pass] $(x).5 300 $(z).5
effect give @a[tag=moon.pass] minecraft:slow_falling 6 0 true
effect give @a[tag=moon.pass] minecraft:resistance 10 4 true
$execute in $(dim) run summon minecraft:marker $(x).5 300 $(z).5 {Tags:["moon.fly","moon.ctl","moon.arr"]}
""")
fn("flight/arrive_start", f"""
# chunk is loaded now: find the ground, flatten a landing pad, put the rocket 80 blocks up
execute as @e[type=minecraft:marker,tag=moon.arr,limit=1] at @s positioned over motion_blocking run tp @s ~ ~ ~
execute as @e[type=minecraft:marker,tag=moon.arr,limit=1] at @s if score #dir moon matches 2 run function moon:flight/earth_pad_y with storage moon:f
execute as @e[type=minecraft:marker,tag=moon.arr,limit=1] at @s run function moon:flight/arrive_here
""")
fn("flight/earth_pad_y", """
# returning to Earth: land exactly on the stored pad height
$tp @s ~ $(y) ~
""")
fn("flight/arrive_here", f"""
# at the landing pad centre (pad block level). Remember the pad, build it, rocket displays 80 blocks up
execute if score #dir moon matches 1 run function moon:flight/prepare_moon_pad
kill @e[type=minecraft:marker,tag=moon.land]
execute align xyz positioned ~0.5 ~{BEACON_Y} ~0.5 run summon minecraft:marker ~ ~ ~ {{Tags:["moon.land"]}}
tp @s ~ ~{BEACON_Y + 80} ~
execute at @s if score #fk moon matches 0 rotated 0 0 run function moon:rocket/displays_0
execute at @s if score #fk moon matches 1 rotated 90 0 run function moon:rocket/displays_1
execute at @s if score #fk moon matches 2 rotated 180 0 run function moon:rocket/displays_2
execute at @s if score #fk moon matches 3 rotated -90 0 run function moon:rocket/displays_3
execute as @a[tag=moon.pass] at @s run function moon:flight/reseat
title @a[tag=moon.pass] times 5 50 10
execute if score #dir moon matches 1 run title @a[tag=moon.pass] title {{text:"Approaching the Moon",color:"white"}}
execute if score #dir moon matches 2 run title @a[tag=moon.pass] title {{text:"Re-entering Earth",color:"aqua"}}
""")
fn("flight/reseat", f"""
execute at @e[type=minecraft:marker,tag=moon.arr,limit=1] run summon minecraft:armor_stand ~ ~1 ~ {{Tags:["moon.fly","moon.seat","moon.newseat"],Invisible:1b,Marker:1b,NoGravity:1b,Invulnerable:1b,Silent:1b}}
tp @s @e[type=minecraft:armor_stand,tag=moon.newseat,limit=1]
ride @s mount @e[type=minecraft:armor_stand,tag=moon.newseat,limit=1]
tag @e[type=minecraft:armor_stand,tag=moon.newseat] remove moon.newseat
""")
fn("flight/prepare_moon_pad", f"""
# flatten and build the Moon pad, remember where this rocket's Moon pad is
execute positioned ~-4 ~1 ~-4 run fill ~ ~ ~ ~8 ~18 ~8 minecraft:air
fill ~-3 ~-1 ~-3 ~3 ~-1 ~3 minecraft:smooth_basalt
execute if score #fk moon matches 0 rotated 0 0 positioned ^ ^{BEACON_Y} ^ run function moon:rocket/pad_0
execute if score #fk moon matches 1 rotated 90 0 positioned ^ ^{BEACON_Y} ^ run function moon:rocket/pad_1
execute if score #fk moon matches 2 rotated 180 0 positioned ^ ^{BEACON_Y} ^ run function moon:rocket/pad_2
execute if score #fk moon matches 3 rotated -90 0 positioned ^ ^{BEACON_Y} ^ run function moon:rocket/pad_3
kill @e[type=minecraft:marker,tag=moon.pad,distance=..1]
summon minecraft:marker ~ ~ ~ {{Tags:["moon.pad","moon.newpad"]}}
scoreboard players operation @e[type=minecraft:marker,tag=moon.newpad] moon.id = #id moon
tag @e[type=minecraft:marker,tag=moon.newpad] remove moon.newpad
""")
DOWN = [(341, 360, "-1.6"), (361, 380, "-1.2"), (381, 400, "-0.7"), (401, 425, "-0.4")]   # 32+24+14+10 = 80
down = "\n".join(f"execute if score #flight moon matches {a}..{b} as @e[tag=moon.fly] at @s run tp @s ~ ~{v} ~" for a, b, v in DOWN)
fn("flight/descend", f"""
{down}
execute as @e[type=minecraft:marker,tag=moon.arr,limit=1] at @s run particle minecraft:flame ~ ~{-BEACON_Y - 1} ~ 0.4 0.6 0.4 0.06 20 force
execute as @e[type=minecraft:marker,tag=moon.arr,limit=1] at @s run particle minecraft:large_smoke ~ ~{-BEACON_Y - 2} ~ 1 0.6 1 0.04 6 force
execute if score #flight moon matches 401..425 as @e[type=minecraft:marker,tag=moon.arr,limit=1] at @s run particle minecraft:cloud ~ ~{-BEACON_Y - 3} ~ 3 0.2 3 0.05 15 force
execute if score #flight moon matches 426.. run function moon:flight/touchdown
""")
fn("flight/touchdown", f"""
# snap onto the pad: real blocks again, passengers out, flight over
execute as @e[type=minecraft:marker,tag=moon.land,limit=1] at @s run function moon:flight/rebuild
execute as @a[tag=moon.pass] run ride @s dismount
kill @e[type=minecraft:armor_stand,tag=moon.seat]
kill @e[tag=moon.rk]
execute as @e[type=minecraft:marker,tag=moon.land,limit=1] at @s run tp @a[tag=moon.pass] ~ ~1 ~
kill @e[type=minecraft:marker,tag=moon.land]
playsound minecraft:entity.generic.explode master @a[tag=moon.pass] ~ ~ ~ 1 1.4
execute if score #dir moon matches 1 run title @a[tag=moon.pass] title {{text:"Touchdown!",color:"gold",bold:true}}
execute if score #dir moon matches 1 run title @a[tag=moon.pass] subtitle {{text:"Welcome to the Moon",color:"white"}}
execute if score #dir moon matches 2 run title @a[tag=moon.pass] title {{text:"Welcome home",color:"aqua",bold:true}}
execute as @e[type=minecraft:marker,tag=moon.arr,limit=1] run function moon:flight/unload with storage moon:f
kill @e[type=minecraft:marker,tag=moon.ctl]
tag @a remove moon.pass
scoreboard players set #flight moon 0
""")
fn("flight/unload", "$execute in $(dim) run forceload remove $(x) $(z)")
fn("flight/rebuild", f"""
# at the beacon position of the landed rocket (rotation #fk): rocket blocks back in place
execute if score #fk moon matches 0 rotated 0 0 run function moon:rocket/build_0
execute if score #fk moon matches 1 rotated 90 0 run function moon:rocket/build_1
execute if score #fk moon matches 2 rotated 180 0 run function moon:rocket/build_2
execute if score #fk moon matches 3 rotated -90 0 run function moon:rocket/build_3
""")
# remember the Earth pad of every rocket the first time it leaves Earth (for the trip home)
FILES["launch/begin_r"] = FILES["launch/begin_r"].replace("scoreboard players set #dir moon 1\n", f"""scoreboard players set #dir moon 1
execute unless dimension moon:moon positioned ^ ^{-BEACON_Y} ^ run function moon:launch/remember_earth
""")
fn("launch/remember_earth", """
summon minecraft:marker ~ ~ ~ {Tags:["moon.tmp"]}
execute store result storage moon:db tmp.x int 1 run data get entity @e[type=minecraft:marker,tag=moon.tmp,limit=1] Pos[0]
execute store result storage moon:db tmp.y int 1 run data get entity @e[type=minecraft:marker,tag=moon.tmp,limit=1] Pos[1]
execute store result storage moon:db tmp.z int 1 run data get entity @e[type=minecraft:marker,tag=moon.tmp,limit=1] Pos[2]
data modify storage moon:db tmp.dim set from entity @s Dimension
kill @e[type=minecraft:marker,tag=moon.tmp]
execute store result storage moon:f id int 1 run scoreboard players get #id moon
function moon:launch/store_earth with storage moon:f
""")
fn("launch/store_earth", "$data modify storage moon:db r$(id) set from storage moon:db tmp")

# ---------------- test / admin helpers
fn("give/helmet", f"give @s {HELMET}")
fn("give/canisters", f"give @s {CANISTER} 16")
fn("give/rocket_kit", """
# TEST: everything needed to build one rocket + one trip of fuel
""" + "\n".join(f"give @s minecraft:{n} {c}" for n, c in sorted(
    {n: sum(1 for v in list(R.values()) + list(PAD.values()) if v[0] == n) for n in {v[0] for v in list(R.values()) + list(PAD.values())}}.items())
    if n not in ("dark_oak_door",)) + "\ngive @s minecraft:dark_oak_door 1\ngive @s minecraft:blaze_rod 24\ngive @s minecraft:fire_charge 24")
fn("test/tp_moon", """
# TEST: straight to the Moon (no rocket), 200 200
execute in moon:moon run tp @s 200 200 200
effect give @s minecraft:slow_falling 15 0 true
""")
fn("test/tp_back", "execute in minecraft:overworld run tp @s ~ 200 ~\neffect give @s minecraft:slow_falling 15 0 true")
fn("test/status", """
data modify storage moon:dbg s set value {}
execute store result storage moon:dbg s.flight int 1 run scoreboard players get #flight moon
execute store result storage moon:dbg s.rockets int 1 run scoreboard players get #ids moon
data get storage moon:dbg s
data get storage moon:db
""")


# =====================================================================================================  STAGE A: SURVIVAL
# Real Moon: about 127 C in sunlight, about -173 C at night, while pits/caves stay about 17 C (NASA LRO / Diviner).
# Sky-exposed = the full swing; any roof (cave, pit, base, even glass) = 17 C shelter.
jdump("moon/predicate/sky.json", {"type": "minecraft:entity_properties", "entity": "this", "predicate": {"minecraft:location": {"can_see_sky": True}}})
fn("temp/clock", f"""
scoreboard players set #clockok moon 0
execute store success score #clockok moon store result score #lt moon run time of moon:lunar query time
execute unless score #clockok moon matches 1 run return 0
scoreboard players set #c48k moon {LUNAR}
scoreboard players operation #lt moon %= #c48k moon
scoreboard players set #day moon 0
execute if score #lt moon matches 500..23500 run scoreboard players set #day moon 1
execute if score #day moon matches 1 unless score #wasday moon matches 1 run function moon:event/sunrise
execute if score #day moon matches 0 if score #wasday moon matches 1 run function moon:event/sunset
scoreboard players operation #wasday moon = #day moon
""")
SUIT = "*[minecraft:custom_data~{moon:{suit:1b}}]"
fn("temp/tick", f"""
# as a survival player on the Moon, once a second (off until the lunar clock exists, i.e. after the restart)
execute unless score #clockok moon matches 1 run return run scoreboard players set @s moon.heat 0
scoreboard players set @s moon.envt 17
execute if function moon:exposed if score #day moon matches 1 run scoreboard players set @s moon.envt 127
execute if function moon:exposed if score #day moon matches 0 run scoreboard players set @s moon.envt -173
execute if biome ~ ~ ~ moon:polar_ice if score @s moon.envt matches 127 run scoreboard players set @s moon.envt 40
execute if biome ~ ~ ~ moon:polar_ice if score @s moon.envt matches -173 run scoreboard players set @s moon.envt -230
# spacesuit pieces (helmet + chest + legs + boots): each one slows heating/freezing, the full suit stops it
scoreboard players set #pc moon 0
execute if items entity @s armor.head *[minecraft:custom_data~{{moon:{{helmet:1b}}}}] run scoreboard players add #pc moon 1
execute if items entity @s armor.chest {SUIT} run scoreboard players add #pc moon 1
execute if items entity @s armor.legs {SUIT} run scoreboard players add #pc moon 1
execute if items entity @s armor.feet {SUIT} run scoreboard players add #pc moon 1
scoreboard players set #rate moon 5
scoreboard players operation #rate moon -= #pc moon
execute if score #pc moon matches 4 run scoreboard players set #rate moon 0
function moon:mob/suit_rate
execute unless score @s moon.heat matches -2147483648.. run scoreboard players set @s moon.heat 0
execute if score @s moon.envt matches 100.. run scoreboard players operation @s moon.heat += #rate moon
execute if score @s moon.envt matches ..-100 run scoreboard players operation @s moon.heat -= #rate moon
execute if score @s moon.envt matches -99..99 run function moon:temp/recover
execute if score #rate moon matches 0 run function moon:temp/recover
execute if score @s moon.heat matches 121.. run scoreboard players set @s moon.heat 120
execute if score @s moon.heat matches ..-121 run scoreboard players set @s moon.heat -120
execute if score @s moon.heat matches 100.. run damage @s 2 minecraft:on_fire
execute if score @s moon.heat matches ..-100 run function moon:temp/freeze
execute if score #flare moon matches 1..30 if function moon:exposed unless function moon:mat/flareproof run function moon:event/flare_hit
""")
fn("temp/recover", """
execute if score @s moon.heat matches 3.. run scoreboard players remove @s moon.heat 3
execute if score @s moon.heat matches ..-3 run scoreboard players add @s moon.heat 3
execute if score @s moon.heat matches -2..2 run scoreboard players set @s moon.heat 0
""")
fn("temp/freeze", """
damage @s 2 minecraft:freeze
effect give @s minecraft:slowness 2 1 true
effect give @s minecraft:mining_fatigue 2 0 true
""")

# ---- spacesuit (white, iron-grade armour; the helmet is the existing Space Helmet)
def suit_piece(slot, item, name, armor, model):
    return {"id": f"minecraft:{item}", "count": 1, "components": {
        "minecraft:item_name": {"text": name, "color": "aqua"}, "minecraft:rarity": "rare",
        "minecraft:dyed_color": 15790320, "minecraft:custom_data": {"moon": {"suit": True}},
        "minecraft:lore": [{"text": "Insulated: full suit + helmet = no heat or frost", "color": "gray", "italic": False}],
        "minecraft:attribute_modifiers": [{"type": "minecraft:armor", "id": f"moon:suit_{slot}", "amount": armor, "operation": "add_value", "slot": slot}],
        "minecraft:tooltip_display": {"hidden_components": ["minecraft:dyed_color"]}}}
recipe("suit_chest", {"type": "minecraft:crafting_shaped", "category": "equipment", "pattern": ["WIW", "WCW", "WIW"],
       "key": {"W": "minecraft:white_wool", "I": "minecraft:iron_ingot", "C": "minecraft:command_block"},
       "result": suit_piece("chest", "leather_chestplate", "Spacesuit Torso", 6, "chest")})
recipe("suit_legs", {"type": "minecraft:crafting_shaped", "category": "equipment", "pattern": ["WIW", "W W", "M M"],
       "key": {"W": "minecraft:white_wool", "I": "minecraft:iron_ingot", "M": "minecraft:phantom_membrane"},
       "result": suit_piece("legs", "leather_leggings", "Spacesuit Leggings", 5, "legs")})
recipe("suit_boots", {"type": "minecraft:crafting_shaped", "category": "equipment", "pattern": ["M M", "I I"],
       "key": {"M": "minecraft:phantom_membrane", "I": "minecraft:iron_ingot"},
       "result": suit_piece("feet", "leather_boots", "Spacesuit Boots", 2, "feet")})

# ---- events: sunrise/sunset radio, solar flares (only a roof saves you), moonquakes
RADIO = '{text:"[Selene radio] ",color:"dark_aqua"}'
ON_MOON = "execute as @a at @s if dimension moon:moon run"
fn("event/sunrise", f"""{ON_MOON} tellraw @s [{RADIO},{{text:"Lunar sunrise. Surface heading to 127\\u00b0C. Suit up or stay under a roof.",color:"gold"}}]
{ON_MOON} playsound minecraft:block.beacon.activate master @s ~ ~ ~ 0.5 0.6
function moon:g/storm_start""")
fn("event/sunset", f"""{ON_MOON} tellraw @s [{RADIO},{{text:"Lunar sunset. Surface dropping to -173\\u00b0C. Find shelter or keep your suit sealed.",color:"aqua"}}]
{ON_MOON} playsound minecraft:block.beacon.deactivate master @s ~ ~ ~ 0.5 0.6
function moon:g/storm_start""")
fn("event/second", """
# solar flare: 30 s warning, then 30 s of radiation for anyone under open sky (suits don't stop it)
execute if score #flare moon matches 1.. run scoreboard players remove #flare moon 1
execute if score #clockok moon matches 1 if score #day moon matches 1 unless score #flare moon matches 1.. if predicate {type:"minecraft:random_chance",chance:0.0011} run function moon:event/flare_warn
execute if score #flare moon matches 30 run function moon:event/flare_start
execute if score #flare moon matches 1 run function moon:event/flare_end
# moonquake: shallow quakes shake for a while (Apollo seismometers recorded ones lasting over 10 minutes)
execute if score #quake moon matches 1.. run scoreboard players remove #quake moon 1
execute unless score #quake moon matches 1.. if predicate {type:"minecraft:random_chance",chance:0.0008} run function moon:event/quake_start
execute if score #quake moon matches 1.. as @a at @s if dimension moon:moon run function moon:event/quake_fx
""")
fn("event/flare_warn", f"""scoreboard players set #flare moon 60
{ON_MOON} tellraw @s [{RADIO},{{text:"SOLAR FLARE detected! Radiation hits in 30 seconds. Get under a roof or underground NOW.",color:"red",bold:true}}]
{ON_MOON} playsound minecraft:block.note_block.bit master @s ~ ~ ~ 1 0.5""")
fn("event/flare_start", f"""{ON_MOON} tellraw @s [{RADIO},{{text:"Flare impact. Stay covered for 30 seconds.",color:"red"}}]
{ON_MOON} playsound minecraft:entity.elder_guardian.curse master @s ~ ~ ~ 0.6 1.4""")
fn("event/flare_end", f"""{ON_MOON} tellraw @s [{RADIO},{{text:"Flare has passed. Surface is safe again.",color:"green"}}]""")
fn("event/flare_hit", """
damage @s 1 minecraft:wither
particle minecraft:end_rod ~ ~2 ~ 0.6 1 0.6 0.02 6
title @s actionbar {text:"RADIATION - get under a roof!",color:"red",bold:true}
""")
fn("event/quake_start", f"""execute store result score #quake moon run random value 15..40
{ON_MOON} tellraw @s [{RADIO},{{text:"Moonquake! Watch your footing.",color:"yellow"}}]
{ON_MOON} effect give @s minecraft:nausea 6 0 true""")
fn("event/quake_fx", """
playsound minecraft:block.deepslate.break ambient @s ~ ~-1 ~ 1 0.5
particle minecraft:falling_dust{block_state:"minecraft:light_gray_concrete_powder"} ~ ~3 ~ 6 2 6 0 30
effect give @s minecraft:slowness 2 0 true
""")


exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "stage_b.py")).read())
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "stage_c.py")).read())
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "stage_e1.py")).read())
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "stage_e2.py")).read())
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "stage_people.py")).read())
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "stage_d.py")).read())
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "stage_f.py")).read())
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "stage_story.py")).read())
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "stage_sim.py")).read())
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "stage_g.py")).read())
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "stage_mfg.py")).read())
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "stage_dens.py")).read())
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "stage_reaver.py")).read())
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "stage_qa.py")).read())
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "stage_dubai.py")).read())
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "stage_scan.py")).read())
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "stage_dungeons.py")).read())

# ---------------- integration self-test: spawn every mob + one boss far away, count them, clean up
fn("test/full_check", """
execute in moon:moon run forceload add 2990 2990 3040 3040
schedule function moon:test/full_check2 3s
""")
fn("test/full_check2", """
execute in moon:moon run fill 2990 149 2990 3040 149 3040 minecraft:andesite
execute in moon:moon run fill 2990 150 2990 3040 170 3015 minecraft:air
execute in moon:moon run fill 2990 150 3016 3040 170 3040 minecraft:air
execute in moon:moon positioned 3000 150 3000 run function moon:test/mobs_spawn_all
function moon:test/mobs_report
data modify storage moon:dbg z.mobs_now set from storage moon:dbg m
execute in moon:moon positioned 3028 150 3028 rotated 0 0 run function moon:boss/test/summon_warden
schedule function moon:test/full_check3 40t
""")
fn("test/full_check3", """
function moon:test/mobs_report
function moon:boss/test/status
data modify storage moon:dbg z.mobs set from storage moon:dbg m
data modify storage moon:dbg z.boss set from storage moon:boss st
schedule function moon:test/full_check4 20t
""")
fn("test/full_check4", """
function moon:test/mobs_clear
function moon:boss/test/despawn_all
execute in moon:moon run fill 2990 149 2990 3040 149 3040 minecraft:air
execute in moon:moon run forceload remove 2990 2990 3040 3040
""")

# exposure to space: is there any solid/glass block above the player's head? (glass lets sky light through, so the
# can_see_sky predicate wrongly treats glass domes as open sky - use the motion_blocking heightmap instead)
fn("exposed", """
execute positioned over motion_blocking positioned ~ ~-1.5 ~ if entity @s[dx=0,dy=-400,dz=0] run return 0
return 1
""")

for path, body in FILES.items():
    p = os.path.join(OUT, "data", "moon", "function", path + ".mcfunction"); os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, "w").write(body)
mats = {}
for v in list(R.values()) + list(PAD.values()): mats[v[0]] = mats.get(v[0], 0) + 1
print(f"moon: {len(FILES)} functions; rocket {len(R)} blocks + pad {len(PAD)}; materials: " + ", ".join(f"{n} x{c}" for n, c in sorted(mats.items(), key=lambda kv: -kv[1])))

