# Stage E2: Selenite Hive, Monolith, Lunar Citadel (+ Jetpack, gravity lift), Ancient Temple.
# exec()'d by build_moon.py after stage_c. Everything lives inside _stage_e2() (no global leaks).
# Hooks for the core: moon:e2/load (load), moon:e2/tick (every tick), moon:e2/second (once a second).

def _stage_e2():
    import importlib.util, os, json, math
    here = os.path.dirname(os.path.abspath(__file__)) if "__file__" in globals() else "moon"
    spec = importlib.util.spec_from_file_location("e2_geo", os.path.join(here, "e2_geo.py"))
    g = importlib.util.module_from_spec(spec); spec.loader.exec_module(g)
    _COMP = globals().get("COMP", {})                       # stage_c item components (he3, lunarite_*)
    RADIO = '{text:"[Selene radio] ",color:"dark_aqua"}'
    TX, TZ = -2400, 2600                                    # the Ancient Temple (one per world, placed on reveal)

    # ------------------------------------------------------------------ templates
    built = {}
    for name in ("hive", "monolith", "citadel", "temple"):
        blocks, marks = getattr(g, name)()
        data, mn = g.template(blocks, marks, DATA_VERSION)
        os.makedirs(os.path.join(OUT, "data/moon/structure"), exist_ok=True)
        open(os.path.join(OUT, f"data/moon/structure/e2_{name}.nbt"), "wb").write(data)
        built[name] = (blocks, marks, mn)

    def loot_rules(blocks, table_for):
        """rule processor: every chest/trapped chest/barrel state in the template gets its loot table appended"""
        rules, seen = [], set()
        for (n, pr) in blocks.values():
            short = n.split(":")[1]
            if short not in table_for: continue
            key = (n, tuple(sorted(pr.items())))
            if key in seen: continue
            seen.add(key)
            st = {"id": n, "properties": dict(pr)} if pr else {"id": n}
            rules.append({"input_predicate": {"predicate_type": "minecraft:blockstate_match", "block_state": st},
                          "location_predicate": {"predicate_type": "minecraft:always_true"}, "output_state": st,
                          "block_entity_modifier": {"type": "minecraft:append_loot", "loot_table": f"moon:chests/{table_for[short]}"}})
        return [{"processor_type": "minecraft:rule", "rules": rules}] if rules else []

    def worldgen(name, surf_y_design, placement, step, maxd, tables):
        blocks, marks, mn = built[name]
        jdump(f"moon/worldgen/template_pool/e2_{name}.json", {"elements": [{"element": {"element_type": "minecraft:single_pool_element",
              "location": f"moon:e2_{name}", "processors": {"processors": loot_rules(blocks, tables)}, "projection": "rigid"}, "weight": 1}],
              "fallback": "minecraft:empty"})
        # the design surface block (surf_y_design) lands on the top terrain block (heightmap - 1)
        jdump(f"moon/worldgen/structure/e2_{name}.json", {"type": "minecraft:jigsaw", "biomes": "#moon:surface", "max_distance_from_center": maxd,
              "project_start_to_heightmap": "WORLD_SURFACE_WG", "size": 1, "spawn_overrides": {}, "start_height": {"absolute": -(surf_y_design - mn[1]) - 1},
              "start_pool": f"moon:e2_{name}", "step": step, "terrain_adaptation": "none", "use_expansion_hack": False})
        jdump(f"moon/worldgen/structure_set/e2_{name}.json", {"placement": placement, "structures": [{"structure": f"moon:e2_{name}", "weight": 1}]})

    worldgen("hive", g.HIVE_TOP, {"type": "minecraft:random_spread", "salt": 62101, "separation": 16, "spacing": 40}, "underground_structures", 116,
             {"barrel": "e2_hive"})
    worldgen("monolith", 6, {"type": "minecraft:random_spread", "salt": 62111, "separation": 24, "spacing": 64}, "surface_structures", 100, {})
    # citadels: concentric rings around 0,0 -> the first ring sits ~1540+ blocks out (distance 35: 140 +- 44 chunks)
    worldgen("citadel", 0, {"type": "minecraft:concentric_rings", "salt": 62121, "distance": 35, "spread": 3, "count": 24,
                            "preferred_biomes": "#moon:surface"}, "surface_structures", 100, {"chest": "e2_citadel", "trapped_chest": "e2_citadel_treasure"})

    # ------------------------------------------------------------------ items
    JET_COMP = {"minecraft:item_name": {"text": "Citadel Jetpack", "color": "light_purple"}, "minecraft:rarity": "epic",
                "minecraft:custom_data": {"moon": {"jetpack": True, "suit": True, "e2_jetpack": True}},
                "minecraft:equippable": {"slot": "chest", "asset_id": "minecraft:elytra"},
                "minecraft:enchantment_glint_override": True,
                "minecraft:attribute_modifiers": [{"type": "minecraft:armor", "id": "moon:e2_jet_armor", "amount": 6, "operation": "add_value", "slot": "chest"},
                                                  {"type": "minecraft:armor_toughness", "id": "moon:e2_jet_tough", "amount": 2, "operation": "add_value", "slot": "chest"}],
                "minecraft:lore": [{"text": "Moon only: hold JUMP in the air to thrust", "color": "gray", "italic": False},
                                   {"text": "Burns Helium-3 Crystals (30 s each)", "color": "gray", "italic": False},
                                   {"text": "Insulated like a Spacesuit torso", "color": "dark_gray", "italic": False}]}
    def snbt(o):
        if isinstance(o, bool): return "true" if o else "false"
        if isinstance(o, (int, float)): return repr(o)
        if isinstance(o, str): return json.dumps(o)
        if isinstance(o, list): return "[" + ",".join(snbt(v) for v in o) + "]"
        return "{" + ",".join(f'{json.dumps(k) if ":" in k else k}:{snbt(v)}' for k, v in o.items()) + "}"
    JETPACK = "minecraft:iron_chestplate[" + ",".join(f"{k}={snbt(v)}" for k, v in JET_COMP.items()) + "]"
    TEMPLE_COMPASS = ('minecraft:compass[minecraft:item_name={text:"Temple Locator",color:"light_purple"},minecraft:rarity="epic",'
                      f'minecraft:lodestone_tracker={{target:{{pos:[I;{TX},80,{TZ}],dimension:"moon:moon"}},tracked:false}},'
                      'minecraft:custom_data={moon:{e2_tcompass:1b}},'
                      'minecraft:lore=[{text:"The Monolith showed you the way",color:"gray",italic:false}]]')

    # ------------------------------------------------------------------ loot tables (26.3 format)
    def E(item, w, lo=1, hi=1, comps=None, enchant=False):
        e = {"type": "minecraft:item", "name": f"minecraft:{item}", "weight": w}
        mods = []
        if hi > 1: mods.append({"type": "minecraft:set_count", "count": {"type": "minecraft:uniform", "min": lo, "max": hi}})
        if comps: mods.append({"type": "minecraft:set_components", "components": comps})
        if enchant: mods.append({"type": "minecraft:enchant_randomly"})
        if len(mods) == 1: e["modifier"] = mods[0]
        elif mods: e["modifier"] = {"type": "minecraft:sequence", "functions": mods}
        return e
    def M(key, w, lo=1, hi=1):                              # stage_c material by key
        base = {"he3": "command_block_minecart", "lunarite_scrap": "test_instance_block", "lunarite_ingot": "repeating_command_block", "raw_lunarite": "chain_command_block"}[key]
        return E(base, w, lo, hi, _COMP.get(key))
    def LT(name, pools): jdump(f"moon/loot_table/chests/{name}.json", {"type": "minecraft:chest", "pools": pools})
    def pool(lo, hi, entries): return {"rolls": {"type": "minecraft:uniform", "min": lo, "max": hi}, "entries": entries}
    LT("e2_hive", [pool(3, 6, [E("gold_ingot", 20, 2, 7), E("honeycomb", 15, 2, 6), E("resin_clump", 15, 3, 9), E("book", 8, 1, 1, enchant=True),
                               E("golden_apple", 5), E("diamond", 4, 1, 2), E("ender_pearl", 6, 1, 3), E("emerald", 8, 1, 4),
                               M("he3", 8, 1, 2), M("lunarite_scrap", 3), E("music_disc_relic", 1)])])
    LT("e2_citadel", [pool(4, 7, [E("diamond", 12, 1, 4), E("emerald", 12, 2, 6), E("gold_ingot", 14, 3, 9), E("book", 10, 1, 1, enchant=True),
                                  E("golden_apple", 8, 1, 2), E("enchanted_golden_apple", 1), E("netherite_scrap", 3), E("totem_of_undying", 2),
                                  E("diamond_sword", 3, enchant=True), E("diamond_chestplate", 3, enchant=True), M("he3", 10, 2, 4),
                                  M("lunarite_scrap", 5, 1, 2), M("lunarite_ingot", 1), E("music_disc_otherside", 2), E("ender_pearl", 8, 2, 4)])])
    LT("e2_citadel_treasure", [{"rolls": 1, "entries": [E("iron_chestplate", 1, comps=JET_COMP)]},
                               pool(3, 5, [E("diamond", 10, 2, 5), M("he3", 12, 3, 6), M("lunarite_ingot", 4), E("enchanted_golden_apple", 2),
                                           E("book", 10, 1, 1, enchant=True), E("totem_of_undying", 3), E("netherite_ingot", 1)])])
    LT("e2_temple", [pool(5, 8, [E("diamond_block", 6, 1, 2), M("lunarite_ingot", 6, 1, 2), M("he3", 10, 3, 6), E("enchanted_golden_apple", 4),
                                 E("book", 10, 1, 1, enchant=True), E("netherite_ingot", 3), E("totem_of_undying", 4), E("music_disc_pigstep", 2),
                                 E("nether_star", 1), E("emerald_block", 5, 1, 2)])])

    # ------------------------------------------------------------------ predicates
    for nm in ("hive", "monolith", "citadel"):
        jdump(f"moon/predicate/e2/in_{nm}.json", {"type": "minecraft:entity_properties", "entity": "this",
              "predicate": {"minecraft:location": {"structures": f"moon:e2_{nm}"}}})
    jdump("moon/predicate/e2/jump.json", {"type": "minecraft:entity_properties", "entity": "this",
          "predicate": {"minecraft:type_specific/player": {"input": {"jump": True}}}})
    jdump("moon/predicate/e2/sneak.json", {"type": "minecraft:entity_properties", "entity": "this",
          "predicate": {"minecraft:type_specific/player": {"input": {"sneak": True}}}})

    # ------------------------------------------------------------------ hooks
    fn("e2/load", """
scoreboard objectives add moon.e2 dummy
scoreboard objectives add moon.e2fuel dummy
scoreboard objectives add moon.e2tc dummy
scoreboard objectives add moon.e2t dummy
""")
    fn("e2/tick", """
# jetpacks (Moon only)
execute as @a[gamemode=!spectator] at @s if dimension moon:moon if items entity @s armor.chest *[minecraft:custom_data~{moon:{jetpack:1b}}] run function moon:e2/jet/tick
execute as @a[tag=moon.e2jet] at @s unless dimension moon:moon run function moon:e2/jet/off
# Citadel gravity lifts
execute as @e[type=minecraft:marker,tag=moon.e2_lift] at @s positioned ~-1.5 ~ ~-1.5 as @a[dx=2,dy=47,dz=2,gamemode=!spectator] run function moon:e2/lift/up
execute as @e[type=minecraft:marker,tag=moon.e2_lift_top] at @s as @a[tag=moon.e2lift,distance=..2.5] run function moon:e2/lift/top
# Monolith beams fade
execute as @e[type=minecraft:block_display,tag=moon.e2beam] run function moon:e2/beam_age
""")
    fn("e2/second", f"""
# lunar sunrise wakes nearby Monoliths
execute if score #clockok moon matches 1 if score #day moon matches 1 unless score #e2wasday moon.e2 matches 1 run function moon:e2/sunrise
execute if score #clockok moon matches 1 store result score #e2wasday moon.e2 run scoreboard players get #day moon
# per player on the Moon
execute as @a[gamemode=!spectator] at @s if dimension moon:moon run function moon:e2/player
""")
    fn("e2/player", f"""
execute if predicate moon:e2/in_hive run function moon:e2/hive_tick
execute if predicate moon:e2/in_citadel run function moon:e2/citadel_tick
execute if predicate moon:e2/in_monolith run function moon:e2/monolith_near
execute if entity @e[type=minecraft:marker,tag=moon.e2_altar_temple,distance=..34] run advancement grant @s only moon:e2/temple
""")

    # ------------------------------------------------------------------ spawning (mob builder provides moon:mob/<kind>/spawn)
    # macro call: a missing mob function only fails at runtime, never breaks this file
    fn("e2/spawn", """
$function moon:mob/$(kind)/spawn
execute as @e[distance=..3,type=!minecraft:player,type=!minecraft:marker,tag=!moon.e2s] run tag @s add moon.e2s
""")
    LIVING = "type=!minecraft:item_display,type=!minecraft:block_display,type=!minecraft:text_display,type=!minecraft:interaction,type=!minecraft:marker,type=!minecraft:item"
    fn("e2/hive_tick", f"""
# as a player inside a Selenite Hive, once a second: keep up to 10 Selenites around, mooncalves in the pen
execute store result score #n moon.e2 if entity @e[tag=moon.e2s,{LIVING},distance=..48]
execute if score #n moon.e2 matches ..9 if predicate {{type:"minecraft:random_chance",chance:0.35}} as @e[type=minecraft:marker,tag=moon.e2_sp_hive,distance=12..48,sort=random,limit=1] at @s run function moon:e2/hive_pick
execute as @e[type=minecraft:marker,tag=moon.e2_sp_calf,distance=..60] at @s unless entity @e[tag=moon.e2calf,distance=..10] if predicate {{type:"minecraft:random_chance",chance:0.05}} run function moon:e2/calf
advancement grant @s only moon:e2/hive
""")
    fn("e2/hive_pick", """
execute store result score #k moon.e2 run random value 1..10
execute if score #k moon.e2 matches 1..5 run function moon:e2/spawn {kind:"selenite_drone"}
execute if score #k moon.e2 matches 6..8 run function moon:e2/spawn {kind:"selenite_spitter"}
execute if score #k moon.e2 matches 9..10 run function moon:e2/spawn {kind:"selenite_brute"}
""")
    fn("e2/calf", """
function moon:e2/spawn {kind:"mooncalf"}
execute as @e[distance=..3,tag=moon.e2s,tag=!moon.e2calf] run tag @s add moon.e2calf
""")
    fn("e2/citadel_tick", f"""
execute store result score #n moon.e2 if entity @e[tag=moon.e2s,{LIVING},distance=..48]
execute if score #n moon.e2 matches ..7 if predicate {{type:"minecraft:random_chance",chance:0.3}} as @e[type=minecraft:marker,tag=moon.e2_sp_cit,distance=10..48,sort=random,limit=1] at @s run function moon:e2/cit_pick
advancement grant @s only moon:e2/citadel
""")
    fn("e2/cit_pick", """
execute store result score #k moon.e2 run random value 1..10
execute if score #k moon.e2 matches 1..6 run function moon:e2/spawn {kind:"citadel_sentinel"}
execute if score #k moon.e2 matches 7..10 run function moon:e2/spawn {kind:"phase_wraith"}
""")

    # ------------------------------------------------------------------ Monolith
    fn("e2/monolith_near", f"""
advancement grant @s only moon:e2/monolith
scoreboard players add @s moon.e2t 1
execute if score @s moon.e2t matches 12.. run function moon:e2/monolith_hum
execute if data storage moon:e2 {{revealed:1b}} unless score @s moon.e2tc matches 1.. run function moon:e2/temple/give_compass
""")
    fn("e2/monolith_hum", """
scoreboard players set @s moon.e2t 0
playsound minecraft:block.beacon.ambient ambient @s ~ ~ ~ 0.6 0.5
""")
    fn("e2/sunrise", "execute as @e[type=minecraft:marker,tag=moon.e2_monolith] at @s if entity @a[distance=..96] run function moon:e2/monolith_wake")
    fn("e2/monolith_wake", f"""
# as the Monolith marker (in front of the slab): sunlight touches it -> it screams at the far side of the Moon
playsound minecraft:block.beacon.power_select master @a[distance=..96] ~ ~ ~ 2 0.5
playsound minecraft:entity.elder_guardian.curse master @a[distance=..96] ~ ~ ~ 1 0.6
playsound minecraft:block.end_portal.spawn master @a[distance=..96] ~ ~ ~ 0.8 0.7
summon minecraft:block_display ~ ~-8 ~-1 {{Tags:["moon.e2beam"],block_state:"minecraft:white_stained_glass",brightness:{{block:15,sky:15}},glow_color_override:16777215,Glowing:1b,transformation:{{left_rotation:[0f,0f,0f,1f],right_rotation:[0f,0f,0f,1f],translation:[-0.4f,0f,-0.4f],scale:[0.8f,160f,0.8f]}}}}
particle minecraft:end_rod ~ ~ ~-1 0.6 6 0.6 0.05 200 force
particle minecraft:end_rod ~ ~ ~-1 0.3 0.3 0.3 0.2 40 force
execute as @a[distance=..120] run tellraw @s [{RADIO},{{text:"Sunrise on the Monolith... the far-side signal just spiked. It is coming from the black slab next to you.",color:"light_purple"}}]
execute as @a[distance=..120] run advancement grant @s only moon:e2/monolith_wake
""")
    fn("e2/beam_age", """
scoreboard players add @s moon.e2t 1
execute if score @s moon.e2t matches 200.. run kill @s
""")

    # ------------------------------------------------------------------ Ancient Temple: placed far away on reveal (one per world)
    tb, tm, tmn = built["temple"]
    def trel(x, y, z): return f"~{x} ~{y - 1} ~{z}"
    TMAX = tuple(max(p[i] for p in tb) for i in range(3))
    fl = f"{TX + tmn[0]} {TZ + tmn[2]} {TX + TMAX[0]} {TZ + TMAX[2]}"
    fn("e2/reveal_temple", f"""
# CONTRACT: callable from anywhere (boss builder calls it after the Monolith Sentinel falls). Idempotent.
execute unless score #e2temple moon.e2 matches 1.. run function moon:e2/temple/prepare
data modify storage moon:e2 revealed set value 1b
execute as @a at @s if dimension moon:moon unless score @s moon.e2tc matches 1.. run function moon:e2/temple/give_compass
""")
    fn("e2/temple/prepare", f"""
scoreboard players set #e2temple moon.e2 1
execute in moon:moon run forceload add {fl}
schedule function moon:e2/temple/place 3s
""")
    fn("e2/temple/place", f"""
execute in moon:moon positioned {TX} 0 {TZ} positioned over world_surface run function moon:e2/temple/place_here
execute in moon:moon run forceload remove {fl}
scoreboard players set #e2temple moon.e2 2
""")
    R = 26
    fn("e2/temple/place_here", f"""
place template moon:e2_temple ~{tmn[0]} ~{tmn[1] - 1} ~{tmn[2]}
loot insert {trel(R + 1, 1, 0)} loot moon:chests/e2_temple
loot insert {trel(R + 1, 1, -1)} loot moon:chests/e2_temple
""")
    fn("e2/temple/give_compass", f"""
scoreboard players set @s moon.e2tc 1
give @s {TEMPLE_COMPASS}
playsound minecraft:block.end_portal_frame.fill master @s ~ ~ ~ 1 0.6
tellraw @s [{RADIO},{{text:"The Monolith burned a location into every screen in the Outpost: ",color:"light_purple"}},{{text:"X {TX}  Z {TZ}",color:"yellow",bold:true}},{{text:". The Ancient Temple. That's where it's waiting.",color:"light_purple"}}]
""")

    # ------------------------------------------------------------------ Jetpack (Moon only, burns Helium-3)
    fn("e2/jet/tick", """
execute if predicate moon:on_ground run return run function moon:e2/jet/off
execute unless predicate moon:e2/jump run return run function moon:e2/jet/off
execute unless score @s moon.e2fuel matches 1.. run function moon:e2/jet/refuel
execute unless score @s moon.e2fuel matches 1.. run return run function moon:e2/jet/empty
scoreboard players remove @s moon.e2fuel 1
effect give @s minecraft:levitation 1 2 true
tag @s add moon.e2jet
particle minecraft:flame ~ ~0.3 ~ 0.12 0.05 0.12 0.01 3
particle minecraft:cloud ~ ~0.1 ~ 0.1 0.05 0.1 0.01 1
scoreboard players add @s moon.e2t 1
execute if score @s moon.e2t matches 10.. run function moon:e2/jet/hud
""")
    fn("e2/jet/hud", """
scoreboard players set @s moon.e2t 0
scoreboard players operation #js moon.e2 = @s moon.e2fuel
scoreboard players set #c20 moon.e2 20
scoreboard players operation #js moon.e2 /= #c20 moon.e2
execute store result score #jc moon.e2 run clear @s minecraft:command_block_minecart[minecraft:custom_data~{moon:{he3:1b}}] 0
title @s actionbar [{text:"JETPACK ",color:"light_purple",bold:true},{score:{name:"#js",objective:"moon.e2"},color:"white"},{text:"s  ",color:"gray"},{text:"He-3 x",color:"aqua"},{score:{name:"#jc",objective:"moon.e2"},color:"aqua"}]
playsound minecraft:entity.blaze.burn player @s ~ ~ ~ 0.35 1.6
""")
    fn("e2/jet/refuel", """
execute unless items entity @s container.* minecraft:command_block_minecart[minecraft:custom_data~{moon:{he3:1b}}] run return 0
clear @s minecraft:command_block_minecart[minecraft:custom_data~{moon:{he3:1b}}] 1
scoreboard players set @s moon.e2fuel 600
playsound minecraft:block.respawn_anchor.charge player @s ~ ~ ~ 0.8 1.4
""")
    fn("e2/jet/empty", """
function moon:e2/jet/off
scoreboard players add @s moon.e2t 1
execute if score @s moon.e2t matches 20.. run title @s actionbar {text:"Jetpack empty - carry Helium-3 Crystals",color:"red"}
execute if score @s moon.e2t matches 20.. run scoreboard players set @s moon.e2t 0
""")
    fn("e2/jet/off", """
execute if entity @s[tag=moon.e2jet] run effect clear @s minecraft:levitation
tag @s remove moon.e2jet
""")

    # ------------------------------------------------------------------ Citadel gravity lift
    fn("e2/lift/up", """
execute if predicate moon:e2/sneak run return run function moon:e2/lift/off
effect give @s minecraft:levitation 1 5 true
tag @s add moon.e2lift
particle minecraft:end_rod ~ ~ ~ 0.4 0.2 0.4 0.02 2
""")
    fn("e2/lift/off", """
execute if entity @s[tag=moon.e2lift] run effect clear @s minecraft:levitation
effect give @s minecraft:slow_falling 3 0 true
tag @s remove moon.e2lift
""")
    fn("e2/lift/top", """
effect clear @s minecraft:levitation
effect give @s minecraft:slow_falling 3 0 true
tag @s remove moon.e2lift
""")

    # ------------------------------------------------------------------ advancements
    def adv(name, icon, title, desc, crit, frame="task", parent="moon:story/root"):
        jdump(f"moon/advancement/e2/{name}.json", {"parent": parent, "criteria": {"c": crit},
              "display": {"icon": {"id": f"minecraft:{icon}"}, "title": {"text": title}, "description": {"text": desc}, "frame": frame,
                          "show_toast": True, "announce_to_chat": True, "hidden": False}})
    IMP = {"trigger": "minecraft:impossible"}
    adv("hive", "honeycomb_block", "The Grand Lunar's Subjects", "Enter a Selenite Hive", IMP)
    adv("monolith", "obsidian", "TMA", "Stand before the Monolith", IMP)
    adv("monolith_wake", "end_rod", "It Screamed At The Sun", "Be near a Monolith at lunar sunrise", IMP, "goal", "moon:e2/monolith")
    adv("citadel", "amethyst_block", "City of the Firstborn", "Reach a Lunar Citadel", IMP)
    adv("jetpack", "elytra", "Rocket Man", "Find a Citadel Jetpack",
        {"trigger": "minecraft:inventory_changed", "conditions": {"items": [{"items": "minecraft:iron_chestplate",
                     "predicates": {"minecraft:custom_data": {"moon": {"jetpack": True}}}}]}}, "challenge", "moon:e2/citadel")
    adv("temple", "reinforced_deepslate", "Where It Waits", "Find the Ancient Temple", IMP, "goal", "moon:e2/monolith_wake")

    # ------------------------------------------------------------------ admin / tests
    fn("e2/test/status", """
data remove storage moon:dbg e2
execute in moon:moon positioned 0 100 0 store success storage moon:dbg e2.hive byte 1 run locate structure moon:e2_hive
execute in moon:moon positioned 0 100 0 store success storage moon:dbg e2.monolith byte 1 run locate structure moon:e2_monolith
execute in moon:moon positioned 0 100 0 store success storage moon:dbg e2.citadel byte 1 run locate structure moon:e2_citadel
execute in moon:moon positioned 0 100 0 store result storage moon:dbg e2.citadel_dist int 1 run locate structure moon:e2_citadel
execute store result storage moon:dbg e2.temple int 1 run scoreboard players get #e2temple moon.e2
data modify storage moon:dbg e2.revealed set from storage moon:e2 revealed
""")
    fn("e2/test/give_jetpack", f"give @s {JETPACK}\ngive @s {globals().get('ITEM', {}).get('he3', 'minecraft:command_block_minecart')} 8")
    fn("e2/test/reveal", "function moon:e2/reveal_temple")

_stage_e2()
del _stage_e2
