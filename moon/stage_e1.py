# Stage E1 (Structures I): Abandoned Helium-3 Mine (+ Harvester Prime boss chamber), Harvester Wrecks, Ruined Outposts.
# exec()'d by build_moon.py after stage_c; everything lives inside _stage_e1() so nothing leaks into the shared globals.
# Hooks for build_moon.py: call `function moon:e1/load` from moon:load and `function moon:e1/second` from moon:second.
def _stage_e1():
    import importlib.util as _iu, os as _os, json as _json
    _here = _os.path.dirname(_os.path.abspath(__file__)) if "__file__" in globals() else "moon"
    _sp = _iu.spec_from_file_location("e1_geo", _os.path.join(_here, "e1_geo.py"))
    G = _iu.module_from_spec(_sp); _sp.loader.exec_module(G)

    # ---------- template writer with block-entity nbt (chest/barrel LootTable) - 26.3 palette keys id/properties
    def write_template(name, blocks, nbts):
        mnx = min(p[0] for p in blocks); mny = min(p[1] for p in blocks); mnz = min(p[2] for p in blocks)
        pal, idx, out = [], {}, []
        for p, (n, pr) in sorted(blocks.items()):
            key = (n, tuple(sorted(pr.items())))
            if key not in idx:
                idx[key] = len(pal); pal.append(dict(id=n, **({"properties": dict(pr)} if pr else {})))
            e = {"pos": [p[0] - mnx, p[1] - mny, p[2] - mnz], "state": idx[key]}
            if p in nbts: e["nbt"] = nbts[p]
            out.append(e)
        size = [max(p[0] for p in blocks) - mnx + 1, max(p[1] for p in blocks) - mny + 1, max(p[2] for p in blocks) - mnz + 1]
        open(_os.path.join(OUT, f"data/moon/structure/{name}.nbt"), "wb").write(
            nbt_bytes({"DataVersion": DATA_VERSION, "size": size, "palette": pal, "blocks": out, "entities": []}))
        return mny, size

    def jig(name, elements, S, spacing, separation, salt, maxd, step="surface_structures"):
        _json.dump({"elements": [{"element": {"element_type": "minecraft:single_pool_element", "location": f"moon:{loc}",
                                               "processors": {"processors": []}, "projection": "rigid"}, "weight": w} for loc, w in elements],
                    "fallback": "minecraft:empty"},
                   open(_mk(f"data/moon/worldgen/template_pool/{name}.json"), "w"), indent=1)
        _json.dump({"type": "minecraft:jigsaw", "biomes": "#moon:surface", "max_distance_from_center": maxd,
                    "project_start_to_heightmap": "WORLD_SURFACE_WG", "size": 1, "spawn_overrides": {}, "start_height": {"absolute": -S},
                    "start_pool": f"moon:{name}", "step": step, "terrain_adaptation": "none", "use_expansion_hack": False},
                   open(_mk(f"data/moon/worldgen/structure/{name}.json"), "w"), indent=1)
        _json.dump({"placement": {"type": "minecraft:random_spread", "salt": salt, "separation": separation, "spacing": spacing},
                    "structures": [{"structure": f"moon:{name}", "weight": 1}]},
                   open(_mk(f"data/moon/worldgen/structure_set/{name}.json"), "w"), indent=1)
    def _mk(rel_):
        p = _os.path.join(OUT, rel_); _os.makedirs(_os.path.dirname(p), exist_ok=True); return p

    # ---------- build the templates (variants of one structure share the same depth -> same start_height)
    E1 = {}
    for nm, builder, seeds in (("e1_mine", lambda sd: G.mine(sd), (62010, 62011)),
                               ("e1_wreck", lambda sd: G.wreck(sd), (62020, 62021)),
                               ("e1_ruin", None, (0, 1, 2))):
        tmpl, mins = [], set()
        for k, sd in enumerate(seeds):
            b, n, info = (G.ruin(62030 + sd, sd) if nm == "e1_ruin" else builder(sd))
            mny, size = write_template(f"{nm}_{k}", b, n)
            mins.add(mny); tmpl.append((f"{nm}_{k}", 1)); E1[f"{nm}_{k}"] = (b, n, info, size)
        assert len(mins) == 1, (nm, mins)
        E1[nm] = -mins.pop()                 # S: template y of the ground surface
    jig("e1_mine", [("e1_mine_0", 1), ("e1_mine_1", 1)], E1["e1_mine"], 32, 12, 62001, 96, "underground_structures")
    jig("e1_wreck", [("e1_wreck_0", 1), ("e1_wreck_1", 1)], E1["e1_wreck"], 24, 8, 62002, 40)
    jig("e1_ruin", [("e1_ruin_0", 2), ("e1_ruin_1", 1), ("e1_ruin_2", 1)], E1["e1_ruin"], 20, 7, 62003, 24)

    # ---------- predicates: "inside this structure" (any part of it)
    for nm in ("mine", "wreck", "ruin"):
        jdump(f"moon/predicate/e1/in_{nm}.json", {"type": "minecraft:location_check", "predicate": {"structures": f"moon:e1_{nm}"}})

    # ---------- loot (26.3 format)
    CANC = {"minecraft:item_model": "minecraft:glass_bottle", "minecraft:max_stack_size": 16, "minecraft:item_name": {"text": "Oxygen Canister", "color": "aqua"},
            "minecraft:custom_data": {"moon": {"o2": True}}, "minecraft:lore": [{"text": "+5 minutes of oxygen", "color": "gray", "italic": False}]}
    def mat(model, name, color, key, lore, rarity):
        return {"minecraft:item_model": f"minecraft:{model}", "minecraft:item_name": {"text": name, "color": color}, "minecraft:rarity": rarity,
                "minecraft:custom_data": {"moon": {key: True}}, "minecraft:max_stack_size": 64, "minecraft:lore": [{"text": lore, "color": "gray", "italic": False}]}
    SCRAP = mat("netherite_scrap", "Lunarite Scrap", "light_purple", "lunarite_scrap", "4 scrap + 4 gold = 1 Lunarite Ingot", "rare")
    HE3 = dict(mat("prismarine_crystals", "Helium-3 Crystal", "aqua", "he3", "Fusion fuel. Upgrade template for Lunarite gear.", "epic"), **{"minecraft:enchantment_glint_override": True})
    METE = mat("raw_iron", "Meteorite Iron", "gold", "meteorite", "Fell from the sky during a meteor shower", "rare")
    def E(item, w, lo=1, hi=1, comps=None, mods=None):
        e = {"type": "minecraft:item", "name": f"minecraft:{item}", "weight": w}
        m = list(mods or [])
        if hi > 1: m.append({"type": "minecraft:set_count", "count": {"type": "minecraft:uniform", "min": lo, "max": hi}})
        if comps: m.append({"type": "minecraft:set_components", "components": comps})
        if len(m) == 1: e["modifier"] = m[0]
        elif m: e["modifier"] = {"type": "minecraft:sequence", "functions": m}
        return e
    BOOK = lambda w: E("book", w, mods=[{"type": "minecraft:enchant_randomly", "options": "#minecraft:on_random_loot"}])
    def LT(name, lo, hi, entries, bonus=None):
        pools = [{"rolls": {"type": "minecraft:uniform", "min": lo, "max": hi}, "entries": entries}]
        if bonus: pools.append(bonus)
        jdump(f"moon/loot_table/chests/{name}.json", {"type": "minecraft:chest", "pools": pools})
    rare = lambda entries, empty: {"rolls": 1, "entries": [{"type": "minecraft:empty", "weight": empty}] + entries}
    LT("e1_mine_supply", 4, 7, [E("rail", 15, 4, 16), E("powered_rail", 6, 2, 6), E("iron_ingot", 15, 2, 7), E("gold_ingot", 12, 2, 6), E("tnt", 6, 1, 4),
       E("torch", 8, 4, 12), E("iron_pickaxe", 4), E("lantern", 6, 1, 3), E("bread", 8, 2, 5), E("command_block", 10, 1, 2, CANC)],
       rare([E("test_instance_block", 1, 1, 1, SCRAP)], 9))
    LT("e1_mine_dorm", 3, 6, [E("bread", 14, 2, 6), E("cooked_beef", 10, 1, 4), E("gold_ingot", 12, 1, 4), E("emerald", 8, 1, 3), E("paper", 8, 2, 6),
       E("book", 6, 1, 2), E("clock", 4), E("compass", 4), E("name_tag", 3), E("music_disc_13", 2), E("music_disc_far", 2), E("command_block", 12, 1, 2, CANC), BOOK(4)])
    LT("e1_mine_processing", 4, 7, [E("raw_iron", 14, 4, 12), E("raw_gold", 12, 3, 9), E("raw_copper", 12, 6, 16), E("redstone", 10, 4, 12), E("iron_ingot", 10, 2, 6),
       E("gold_ingot", 10, 2, 6), E("diamond", 3, 1, 2), E("blaze_rod", 6, 2, 4), E("command_block", 8, 1, 2, CANC)],
       rare([E("test_instance_block", 3, 1, 2, SCRAP), E("command_block_minecart", 1, 1, 1, HE3)], 8))
    LT("e1_mine_treasure", 5, 8, [E("diamond", 12, 2, 5), E("gold_block", 8, 1, 2), E("emerald", 10, 3, 8), E("enchanted_golden_apple", 1), E("golden_apple", 8, 1, 3),
       E("netherite_scrap", 4, 1, 2), E("music_disc_pigstep", 2), E("diamond_pickaxe", 4), BOOK(10),
       E("test_instance_block", 10, 1, 3, SCRAP), E("command_block_minecart", 6, 1, 2, HE3), E("command_block", 10, 2, 4, CANC)],
       {"rolls": 1, "entries": [E("netherite_upgrade_smithing_template", 1), {"type": "minecraft:empty", "weight": 2}]})
    LT("e1_wreck", 3, 6, [E("iron_ingot", 15, 3, 9), E("copper_ingot", 14, 4, 12), E("redstone", 10, 4, 10), E("gold_nugget", 12, 6, 18), E("daylight_detector", 6, 1, 3),
       E("iron_block", 3, 1, 1), E("command_block", 10, 1, 3, CANC), E("test_block", 6, 1, 3, METE)],
       rare([E("command_block_minecart", 1, 1, 1, HE3)], 6))
    LT("e1_ruin", 3, 5, [E("bread", 12, 2, 5), E("baked_potato", 10, 2, 6), E("glass", 10, 4, 12), E("white_concrete", 10, 4, 12), E("gold_ingot", 10, 1, 4),
       E("paper", 6, 2, 6), E("compass", 3), E("spyglass", 3), E("command_block", 12, 1, 3, CANC), E("phantom_membrane", 5, 1, 2)])

    # ---------- runtime: radio on discovery, mob waves inside the mine (calls the mob helper by name at runtime)
    RADIO = '{text:"[Selene radio] ",color:"dark_aqua"}'
    def disc(name, title, desc, icon, struct, frame, msg):
        jdump(f"moon/advancement/e1/{name}.json", {"parent": "moon:story/root", "criteria": {"c": {"trigger": "minecraft:location", "conditions": {
              "player": {"type": "minecraft:entity_properties", "entity": "this", "predicate": {"minecraft:location": {"structures": struct}}}}}},
              "display": {"icon": {"id": f"minecraft:{icon}"}, "title": {"text": title}, "description": {"text": desc}, "frame": frame,
                          "show_toast": True, "announce_to_chat": True, "hidden": False},
              "rewards": {"function": f"moon:e1/found_{name}"}})
        fn(f"e1/found_{name}", f"tellraw @s [{RADIO},{{text:\"{msg}\",color:\"gray\"}}]\nplaysound minecraft:block.note_block.bit master @s ~ ~ ~ 0.8 0.6")
    disc("mine", "The North Mine", "Find an abandoned Helium-3 mine", "rail", "moon:e1_mine", "goal",
         "Vega here. That's a Helium-3 mine. Ours went silent the same way. Watch the vents - and if you find a heavy core on a raw iron plinth deep down, don't touch it alone.")
    disc("wreck", "Dead Harvester", "Find a crashed Helium-3 harvester", "yellow_concrete", "moon:e1_wreck", "task",
         "A harvester wreck. Those things weigh 900 tonnes. Something knocked it over. Salvage what you can.")
    disc("ruin", "Nobody Home", "Find a ruined outpost", "white_concrete", "moon:e1_ruin", "task",
         "An old colony module. Abandoned before Selene was built. Check the lockers.")
    fn("e1/load", "scoreboard objectives add moon.e1cd dummy")
    fn("e1/second", """
# global, once a second: mob waves for players inside a mine (underground mostly)
execute as @a[gamemode=!spectator,gamemode=!creative] at @s if dimension moon:moon if predicate moon:e1/in_mine run function moon:e1/player
""")
    fn("e1/player", """
scoreboard players remove @s[scores={moon.e1cd=1..}] moon.e1cd 1
execute if score @s moon.e1cd matches 1.. run return 0
execute store result score #e1n moon run execute if entity @e[tag=moon.mob,distance=..24]
execute if score #e1n moon matches 5.. run return 0
execute if predicate moon:sky unless predicate {type:"minecraft:random_chance",chance:0.08} run return 0
execute unless predicate {type:"minecraft:random_chance",chance:0.3} run return 0
execute store result score @s moon.e1cd run random value 10..20
function moon:e1/spawn_wave
""")
    fn("e1/spawn_wave", """
# as a player inside the mine: 1-3 mobs. Underground: miners 60%, drones 30%, turrets 10%. Surface plant: drones.
execute store result score #e1k moon run random value 1..100
data modify storage moon:e1 c.k set value "mutated_miner"
execute if score #e1k moon matches 61..90 run data modify storage moon:e1 c.k set value "mining_drone"
execute if score #e1k moon matches 91.. run data modify storage moon:e1 c.k set value "sentry_turret"
execute if predicate moon:sky run data modify storage moon:e1 c.k set value "mining_drone"
execute store result score #e1c moon run random value 1..3
function moon:e1/spawn_one
execute if score #e1c moon matches 2.. run function moon:e1/spawn_one
execute if score #e1c moon matches 3.. run function moon:e1/spawn_one
""")
    fn("e1/spawn_one", """
execute store result storage moon:e1 c.dx int 1 run random value -10..10
execute store result storage moon:e1 c.dz int 1 run random value -10..10
function moon:e1/spawn_at with storage moon:e1 c
""")
    fn("e1/spawn_at", "$execute positioned ~$(dx) ~ ~$(dz) unless entity @a[distance=..4] if predicate moon:e1/in_mine run function moon:e1/spawn_col")
    fn("e1/spawn_col", "\n".join(f"execute positioned ~ ~{dy} ~ if function moon:e1/spot_ok run return run function moon:e1/call with storage moon:e1 c"
                                 for dy in (0, -1, 1, -2, 2, -3, 3)))
    fn("e1/spot_ok", """
execute unless block ~ ~ ~ #minecraft:air run return 0
execute unless block ~ ~1 ~ #minecraft:air run return 0
execute if block ~ ~-1 ~ #minecraft:air run return 0
return 1
""")
    # resolved at runtime: if the mob pack isn't there yet this just fails quietly
    fn("e1/call", "$function moon:mob/$(k)/spawn")
    fn("e1/test/locate", """
data remove storage moon:dbg e1
execute in moon:moon positioned 3000 100 3000 store success storage moon:dbg e1.mine byte 1 run locate structure moon:e1_mine
execute in moon:moon positioned 3000 100 3000 store success storage moon:dbg e1.wreck byte 1 run locate structure moon:e1_wreck
execute in moon:moon positioned 3000 100 3000 store success storage moon:dbg e1.ruin byte 1 run locate structure moon:e1_ruin
""")
    return E1

_E1_INFO = _stage_e1()
