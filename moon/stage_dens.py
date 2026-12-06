# Moon dens: world generation places invisible den markers on the lunar surface (like vanilla herds placed with the chunk).
# When a survival player comes within 64 blocks (not closer than 14), the den produces its creatures there, then rests 4 min.
# exec()'d by build_moon.py after stage_mfg (shares fn/FILES/jdump/OUT/os). Needs a restart (new structure registry entries).
def _stage_dens():
    import gzip, io, struct
    def nbt(root):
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
    open(os.path.join(OUT, "data/moon/structure/den.nbt"), "wb").write(nbt({
        "DataVersion": 5023, "size": [1, 1, 1], "palette": [{"id": "minecraft:structure_void"}], "blocks": [{"pos": [0, 0, 0], "state": 0}],
        "entities": [{"pos": [0.5, 0.5, 0.5], "blockPos": [0, 0, 0], "nbt": {"id": "minecraft:marker", "Tags": ["moon.den"]}}]}))
    jdump("moon/worldgen/template_pool/den.json", {"elements": [{"element": {"element_type": "minecraft:single_pool_element", "location": "moon:den",
          "processors": {"processors": []}, "projection": "rigid"}, "weight": 1}], "fallback": "minecraft:empty"})
    jdump("moon/worldgen/structure/den.json", {"type": "minecraft:jigsaw", "biomes": "#moon:surface", "max_distance_from_center": 1,
          "project_start_to_heightmap": "WORLD_SURFACE_WG", "size": 1, "spawn_overrides": {}, "start_height": {"absolute": 0},
          "start_pool": "moon:den", "step": "surface_structures", "terrain_adaptation": "none", "use_expansion_hack": False})
    jdump("moon/worldgen/structure_set/den.json", {"placement": {"type": "minecraft:random_spread", "salt": 71213, "separation": 2, "spacing": 5},
          "structures": [{"structure": "moon:den", "weight": 1}]})
    # Wild Earth dens (overworld) live here too, so a bad worldgen file is rolled back with the Moon pack instead of blocking startup
    os.makedirs(os.path.join(OUT, "data/wild/structure"), exist_ok=True)
    open(os.path.join(OUT, "data/wild/structure/den.nbt"), "wb").write(nbt({
        "DataVersion": 5023, "size": [1, 1, 1], "palette": [{"id": "minecraft:structure_void"}], "blocks": [{"pos": [0, 0, 0], "state": 0}],
        "entities": [{"pos": [0.5, 0.5, 0.5], "blockPos": [0, 0, 0], "nbt": {"id": "minecraft:marker", "Tags": ["wild.den"]}}]}))
    jdump("wild/tags/worldgen/biome/den_biomes.json", {"values": ["#minecraft:is_savanna", "#minecraft:is_jungle", "#minecraft:is_taiga", "#minecraft:is_forest",
          "#minecraft:is_badlands", "minecraft:desert", "minecraft:swamp", "minecraft:mangrove_swamp", "minecraft:plains", "minecraft:sunflower_plains", "minecraft:meadow"]})
    jdump("wild/worldgen/template_pool/den.json", {"elements": [{"element": {"element_type": "minecraft:single_pool_element", "location": "wild:den",
          "processors": {"processors": []}, "projection": "rigid"}, "weight": 1}], "fallback": "minecraft:empty"})
    jdump("wild/worldgen/structure/den.json", {"type": "minecraft:jigsaw", "biomes": "#wild:den_biomes", "max_distance_from_center": 1,
          "project_start_to_heightmap": "WORLD_SURFACE_WG", "size": 1, "spawn_overrides": {}, "start_height": {"absolute": 0},
          "start_pool": "wild:den", "step": "surface_structures", "terrain_adaptation": "none", "use_expansion_hack": False})
    jdump("wild/worldgen/structure_set/den.json", {"placement": {"type": "minecraft:random_spread", "salt": 71177, "separation": 2, "spacing": 7},
          "structures": [{"structure": "wild:den", "weight": 1}]})
    fn("den/check", """
# as + at a den marker on the Moon, once a second
execute if score @s moon.d matches 1.. run return run scoreboard players remove @s moon.d 1
execute unless entity @a[distance=..64,gamemode=!creative,gamemode=!spectator] run return 0
execute if entity @a[distance=..14] run return 0
execute if entity @e[type=minecraft:marker,tag=moon.outpost,distance=..90] run return run kill @s
execute store result score #dn moon.d if entity @e[tag=moon.mob,type=!minecraft:block_display,type=!minecraft:item_display,type=!minecraft:interaction,type=!minecraft:marker,distance=..48]
execute if score #dn moon.d matches 12.. run return 0
scoreboard players set @s moon.d 240
scoreboard players add #dens moon.d 1
execute positioned over motion_blocking run function moon:den/pop
""")
    fn("den/pop", """
execute store result score #r moon.d run random value 1..100
execute if score #day moon matches 1 if score #r moon.d matches 1..50 run return run function moon:mob/mooncalf_herd/spawn
execute if score #day moon matches 1 if score #r moon.d matches 51..75 run return run function moon:mob/crawler/spawn
execute if score #day moon matches 1 positioned ~ ~10 ~ run return run function moon:mob/drifter/spawn
execute if score #r moon.d matches 1..40 run return run function moon:mob/mite_swarm/spawn
execute if score #r moon.d matches 41..70 run return run function moon:mob/stalker/spawn
execute if score #r moon.d matches 71..85 run return run function moon:mob/crawler/spawn
function moon:mob/mooncalf_herd/spawn
""")
    FILES["second"] += "execute in moon:moon as @e[type=minecraft:marker,tag=moon.den] at @s run function moon:den/check\n"
    fn("test/dens", """
execute store result storage moon:dbg dens.loaded int 1 if entity @e[type=minecraft:marker,tag=moon.den]
execute store result storage moon:dbg dens.pops int 1 run scoreboard players get #dens moon.d
""")
_stage_dens(); del _stage_dens
