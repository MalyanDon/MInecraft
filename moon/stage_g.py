# Stage G: Moon hazards. exec()'d after the other stages.
# Gas vent fields (outgassing, Apollo/LRO transient phenomena), irradiated reactor crash sites, dust sinkholes
# ("Sea of Thirst", Clarke), charged dust storms at the terminator (lunar horizon glow), and a radiation belt up high.
def _stage_g():
    import math, random
    RADIO = '{text:"[Selene radio] ",color:"dark_aqua"}'
    def write_tpl(name, blocks, nbts):
        mnx = min(p[0] for p in blocks); mny = min(p[1] for p in blocks); mnz = min(p[2] for p in blocks)
        pal, idx, out = [], {}, []
        for p, (n, pr) in sorted(blocks.items()):
            key = (n, tuple(sorted(pr.items())))
            if key not in idx: idx[key] = len(pal); pal.append(dict(id=n, **({"properties": dict(pr)} if pr else {})))
            e = {"pos": [p[0] - mnx, p[1] - mny, p[2] - mnz], "state": idx[key]}
            if p in nbts: e["nbt"] = nbts[p]
            out.append(e)
        size = [max(p[i] for p in blocks) - (mnx, mny, mnz)[i] + 1 for i in range(3)]
        open(os.path.join(OUT, f"data/moon/structure/{name}.nbt"), "wb").write(
            nbt_bytes({"DataVersion": DATA_VERSION, "size": size, "palette": pal, "blocks": out, "entities": []}))
    def jig(name, blk, biomes, spacing, sep, salt, sink=0, nbts=None):
        write_tpl(name, blk, nbts or {})
        mn = min(p[1] for p in blk)
        jdump(f"moon/worldgen/template_pool/{name}.json", {"elements": [{"element": {"element_type": "minecraft:single_pool_element",
              "location": f"moon:{name}", "processors": {"processors": []}, "projection": "rigid"}, "weight": 1}], "fallback": "minecraft:empty"})
        jdump(f"moon/worldgen/structure/{name}.json", {"type": "minecraft:jigsaw", "biomes": biomes, "max_distance_from_center": 40,
              "project_start_to_heightmap": "WORLD_SURFACE_WG", "size": 1, "spawn_overrides": {}, "start_height": {"absolute": mn - sink},
              "start_pool": f"moon:{name}", "step": "surface_structures", "terrain_adaptation": "beard_thin", "use_expansion_hack": False})
        jdump(f"moon/worldgen/structure_set/{name}.json", {"placement": {"type": "minecraft:random_spread", "salt": salt, "separation": sep, "spacing": spacing},
              "structures": [{"structure": f"moon:{name}", "weight": 1}]})
        jdump(f"moon/predicate/g/in_{name}.json", {"type": "minecraft:location_check", "predicate": {"structures": f"moon:{name}"}})
    Bk = lambda n, **p: ("minecraft:" + n, {k: str(v) for k, v in p.items()})
    AIR = Bk("air")

    # ---- gas vent field: cracked tiles (the vents), fissures, basalt crust
    r = random.Random(62401); vf = {}
    for x in range(-12, 13):
        for z in range(-12, 13):
            d = math.hypot(x, z * 1.2)
            if d > 12: continue
            vf[(x, -1, z)] = Bk("smooth_basalt") if r.random() < 0.6 else Bk("tuff")
            vf[(x, 0, z)] = Bk("gray_concrete_powder") if r.random() < 0.7 else Bk("smooth_basalt")
            for y in range(1, 4): vf[(x, y, z)] = AIR
    for k in range(9):
        a = r.uniform(0, 2 * math.pi); rr = r.uniform(0, 9)
        cx, cz = round(rr * math.cos(a)), round(rr * math.sin(a))
        for dx in (-1, 0, 1):
            for dz in (-1, 0, 1):
                if abs(dx) + abs(dz) < 2: vf[(cx + dx, 0, cz + dz)] = Bk("cracked_deepslate_tiles")
        vf[(cx, -1, cz)] = Bk("magma_block")
        vf[(cx + 2, 1, cz)] = Bk("pointed_dripstone", vertical_direction="up", thickness="tip", waterlogged="false")
    jig("g_vents", vf, "#moon:surface", 22, 8, 62401, sink=1)
    fn("g/vents", f"""
# as a player inside a vent field, once a second
execute if block ~ ~-1 ~ minecraft:cracked_deepslate_tiles if predicate {{type:"minecraft:random_chance",chance:0.35}} run function moon:g/erupt
execute if predicate {{type:"minecraft:random_chance",chance:0.5}} run particle minecraft:campfire_cosy_smoke ~ ~ ~ 8 0.2 8 0.01 4
execute if predicate {{type:"minecraft:random_chance",chance:0.2}} run playsound minecraft:block.fire.extinguish ambient @s ~ ~ ~ 0.4 0.5
""")
    fn("g/erupt", """
particle minecraft:cloud ~ ~0.2 ~ 0.4 1.5 0.4 0.15 60
particle minecraft:large_smoke ~ ~1 ~ 0.4 2 0.4 0.05 30
playsound minecraft:entity.breeze.wind_burst player @a[distance=..16] ~ ~ ~ 1.2 0.6
effect give @s minecraft:levitation 1 18 true
scoreboard players remove @s[gamemode=!creative] moon.o2 20
title @s actionbar {text:"Gas vent! -20 s of air",color:"yellow"}
""")

    # ---- irradiated crash site: a dead fission reactor module half-buried in a scorched crater
    rz = {}
    for x in range(-14, 15):
        for z in range(-14, 15):
            d = math.hypot(x, z)
            if d > 14: continue
            depth = int(3 * max(0, 1 - d / 12))
            for y in range(-depth, 6): rz[(x, y, z)] = AIR
            rz[(x, -depth - 1, z)] = Bk("blackstone") if r.random() < 0.3 else (Bk("gray_concrete_powder") if d > 6 else Bk("basalt", axis="y"))
            if d < 9 and r.random() < 0.08: rz[(x, -depth, z)] = Bk("verdant_froglight")        # glowing contaminated debris
    for y in range(-3, 6):                                                                         # tilted reactor vessel
        for x in range(-3, 4):
            for z in range(-3, 4):
                if math.hypot(x - y * 0.3, z) <= 3.2 and (abs(math.hypot(x - y * 0.3, z) - 3) < 0.9 or y in (-3, 5)):
                    rz[(x, y, z)] = Bk("iron_block") if (x + y + z) % 4 else Bk("lime_stained_glass")
    rz[(0, 0, 0)] = Bk("sea_lantern"); rz[(0, 1, 0)] = Bk("verdant_froglight")
    for a in range(0, 360, 45):
        px, pz = round(9 * math.cos(math.radians(a))), round(9 * math.sin(math.radians(a)))
        rz[(px, 0, pz)] = Bk("yellow_concrete"); rz[(px, 1, pz)] = Bk("black_concrete"); rz[(px, 2, pz)] = Bk("yellow_concrete")  # warning posts
    rz[(4, -1, -5)] = Bk("chest", facing="north", type="single", waterlogged="false")
    jig("g_reactor", rz, "#moon:surface", 44, 16, 62402, sink=2,
        nbts={(4, -1, -5): {"id": "minecraft:chest", "LootTable": "moon:chests/g_reactor", "loot_table": "moon:chests/g_reactor"}})
    jdump("moon/loot_table/chests/g_reactor.json", {"type": "minecraft:chest", "pools": [{"rolls": {"type": "minecraft:uniform", "min": 3, "max": 5}, "entries": [
        {"type": "minecraft:item", "name": "minecraft:command_block_minecart", "weight": 10, "modifier": {"type": "minecraft:set_components", "components": COMP["he3"]}},
        {"type": "minecraft:item", "name": "minecraft:test_instance_block", "weight": 8, "modifier": {"type": "minecraft:set_components", "components": COMP["lunarite_scrap"]}},
        {"type": "minecraft:item", "name": "minecraft:redstone_block", "weight": 10},
        {"type": "minecraft:item", "name": "minecraft:diamond", "weight": 6, "modifier": {"type": "minecraft:set_count", "count": {"type": "minecraft:uniform", "min": 1, "max": 3}}},
        {"type": "minecraft:item", "name": "minecraft:golden_apple", "weight": 4}]}]})
    fn("g/reactor", """
# as a player inside an irradiated crash site, once a second (only a full Lunarite suit + helmet blocks it)
execute if predicate {type:"minecraft:random_chance",chance:0.6} run playsound minecraft:block.note_block.hat ambient @s ~ ~ ~ 0.5 2
execute if predicate {type:"minecraft:random_chance",chance:0.6} run playsound minecraft:block.note_block.hat ambient @s ~ ~ ~ 0.4 1.8
execute if function moon:mat/flareproof run return run title @s actionbar {text:"Radiation: high  -  Lunarite suit holding",color:"green"}
particle minecraft:happy_villager ~ ~1 ~ 0.5 0.8 0.5 0 3
execute if entity @s[gamemode=!creative] run damage @s 1 minecraft:wither
title @s actionbar {text:"RADIATION  -  get out or wear a full Lunarite suit",color:"green",bold:true}
""")

    # ---- dust sinkhole: fine dust you sink into (powder snow), freezing; spacesuit boots let you walk on it
    ds = {}
    for x in range(-7, 8):
        for z in range(-5, 6):
            d = math.hypot(x / 7, z / 5)
            if d > 1: continue
            for y in range(-3, 1): ds[(x, y, z)] = Bk("powder_snow")
            ds[(x, -4, z)] = Bk("smooth_basalt")
            ds[(x, 1, z)] = AIR
    jig("g_dust", ds, "#moon:maria_or_surface", 9, 3, 62403, sink=0)
    jdump("moon/tags/worldgen/biome/maria_or_surface.json", {"values": ["moon:maria", "moon:highlands"]})

    # ---- charged dust storm at sunrise/sunset (lunar horizon glow) and the radiation belt above y 180
    fn("g/second", f"""
execute if score #dstorm moon matches 1.. run scoreboard players remove #dstorm moon 1
execute as @a[gamemode=!spectator] at @s if dimension moon:moon run function moon:g/player
""")
    fn("g/player", f"""
execute if predicate moon:g/in_g_vents run function moon:g/vents
execute if predicate moon:g/in_g_reactor run function moon:g/reactor
execute if score #dstorm moon matches 1.. if function moon:exposed run function moon:g/storm
execute if entity @s[y=180,dy=400] if function moon:exposed unless function moon:mat/flareproof run function moon:g/belt
""")
    fn("g/storm_start", f"""
scoreboard players set #dstorm moon 60
execute as @a at @s if dimension moon:moon run tellraw @s [{RADIO},{{text:"Terminator dust storm! Charged regolith is lifting off the surface. Get under a roof or seal your full suit.",color:"gold"}}]
""")
    fn("g/storm", """
particle minecraft:white_ash ~ ~1 ~ 6 3 6 0.02 60
particle minecraft:electric_spark ~ ~1 ~ 2 1 2 0.2 6
effect give @s minecraft:slowness 2 0 true
execute unless function moon:g/full_suit if score #dstorm moon matches 1.. if predicate {type:"minecraft:random_chance",chance:0.33} run function moon:g/shock
""")
    fn("g/shock", """
damage @s[gamemode=!creative] 2 minecraft:lightning_bolt
playsound minecraft:entity.lightning_bolt.thunder ambient @s ~ ~ ~ 0.15 2
title @s actionbar {text:"Static discharge! Seal your full suit",color:"yellow"}
""")
    fn("g/full_suit", """
execute unless items entity @s armor.head *[minecraft:custom_data~{moon:{helmet:1b}}] run return 0
execute unless items entity @s armor.chest *[minecraft:custom_data~{moon:{suit:1b}}] run return 0
execute unless items entity @s armor.legs *[minecraft:custom_data~{moon:{suit:1b}}] run return 0
execute unless items entity @s armor.feet *[minecraft:custom_data~{moon:{suit:1b}}] run return 0
return 1
""")
    fn("g/belt", """
damage @s[gamemode=!creative] 1 minecraft:wither
playsound minecraft:block.note_block.hat ambient @s ~ ~ ~ 0.6 2
title @s actionbar {text:"RADIATION BELT - fly lower (or wear a full Lunarite suit)",color:"green",bold:true}
""")
    # tests
    fn("test/hazards", """
data remove storage moon:dbg g
execute in moon:moon run forceload add 3100 3100 3140 3140
schedule function moon:test/hazards2 3s
""")
    fn("test/hazards2", """
execute in moon:moon run place template moon:g_reactor 3105 150 3105
execute in moon:moon run data modify storage moon:dbg g.reactor_chest set from block 3123 153 3114
execute in moon:moon run fill 3100 145 3100 3135 160 3135 minecraft:air
execute in moon:moon run forceload remove 3100 3100 3140 3140
execute in moon:moon positioned 3000 100 3000 store success storage moon:dbg g.vents byte 1 run locate structure moon:g_vents
execute in moon:moon positioned 3000 100 3000 store success storage moon:dbg g.reactor byte 1 run locate structure moon:g_reactor
execute in moon:moon positioned 3000 100 3000 store success storage moon:dbg g.dust byte 1 run locate structure moon:g_dust
""")
_stage_g(); del _stage_g
