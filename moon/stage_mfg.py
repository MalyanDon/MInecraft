# Manufacturing tier + Moon Field Manual. exec()'d by build_moon.py after stage_g (shares fn/FILES/recipe/OUT/json/os).
# - Life-Support Module: a real intermediate part (crafting table) that the Spacesuit Torso now needs instead of a bare canister.
# - Moon Field Manual: a book that explains every recipe and where each ingredient comes from, because the vanilla
#   recipe book can only show the base item icon of custom ingredients (e.g. a Command Block icon for the Oxygen Canister).
def _stage_mfg():
    LSM = {"minecraft:item_model": "minecraft:observer", "minecraft:item_name": {"text": "Life-Support Module", "color": "aqua"},
           "minecraft:rarity": "rare", "minecraft:custom_data": {"moon": {"lsm": True}}, "minecraft:max_stack_size": 16,
           "minecraft:lore": [{"text": "CO2 scrubber + O2 regulator", "color": "gray", "italic": False},
                              {"text": "Goes in the middle of a Spacesuit Torso", "color": "dark_gray", "italic": False}]}
    recipe("life_support_module", {"type": "minecraft:crafting_shaped", "category": "misc", "pattern": ["CRC", "ROR", "CGC"],
           "key": {"C": "minecraft:copper_ingot", "R": "minecraft:redstone", "O": "minecraft:command_block", "G": "minecraft:gold_ingot"},
           "result": {"id": "minecraft:reinforced_deepslate", "count": 1, "components": LSM}})
    p = os.path.join(OUT, "data/moon/recipe/suit_chest.json"); r = json.load(open(p))
    r["key"]["C"] = "minecraft:reinforced_deepslate"
    open(p, "w").write(json.dumps(r, indent=1))
    ap = os.path.join(OUT, "data/moon/advancement/recipes.json"); a = json.load(open(ap))
    a["rewards"]["recipes"].append("moon:life_support_module")
    open(ap, "w").write(json.dumps(a, indent=1))

    def page(*lines): return json.dumps("\n".join(lines))
    pages = [
        page("MOON FIELD MANUAL", "", "Everything you need", "to reach the Moon,", "survive it and gear up.", "", "1 Getting there", "2 Spacesuit", "3 Air", "4 Moon materials", "5 Lunarite gear", "6 Danger"),
        page("1 GETTING THERE", "", "Build the rocket from", "the Blueprints design", "'Moon_Rocket'.", "Fuel barrel (Earth):", "16 Blaze Rods", "16 Fire Charges", "1 Stormtalon Feather", "1 Dragon's Breath"),
        page("Stand on the cockpit", "beacon, hold sneak", "~2 s, then confirm", "in the launch screen.", "", "Going home needs only", "8 rods + 8 charges", "and your Earth pad", "must still stand."),
        page("2 SPACESUIT", "(crafting table)", "", "Space Helmet:", "iron/glass/tinted glass", "", "Life-Support Module:", "copper - redstone - copper", "redstone - O2 CANISTER - redstone", "copper - gold - copper"),
        page("Spacesuit Torso:", "wool-iron-wool", "wool-LS MODULE-wool", "wool-iron-wool", "", "Legs: wool+iron", "+phantom membrane", "Boots: membrane+iron", "", "Book icons look odd:", "the canister shows as a", "Command Block, the module", "as Reinforced Deepslate."),
        page("3 AIR", "", "Oxygen Canister", "(shapeless):", "glass bottle + 2 leaves", "+ kelp.", "Gel Canister: 2 Drifter", "Gel (Drifters, Wraiths)", "+ glass bottle.", "", "Domes, the outpost and", "the underground village", "refill your air."),
        page("4 MOON MATERIALS", "", "Raw Lunarite: purple", "budding crystal in", "Moon rock. Needs a", "diamond+ pickaxe.", "Furnace/blast furnace", "-> Lunarite Scrap.", "4 scrap + 4 gold", "-> Lunarite Ingot."),
        page("Helium-3: break the", "glowing crystals in", "He-3 craters or find", "them in meteors.", "", "Meteorite Iron: meteor", "showers at lunar night.", "3 + 2 sticks =", "Meteorite Pickaxe", "(mines Lunarite)."),
        page("5 LUNARITE GEAR", "(smithing table)", "", "Template: Helium-3", "Base: netherite tool,", "or the leather suit", "Addition: Lunarite Ingot", "", "Insulated Suit:", "Template: Crawler Hide", "Base: leather armour", "Addition: Regolith Chitin"),
        page("6 DANGER", "", "Day +127C, night -173C:", "full suit + helmet.", "Solar flares: get under", "a roof (Lunarite suit", "resists them).", "Avoid red vents, the", "reactor zone, grey dust", "pools and the dust", "storm at sunrise/sunset."),
        page("Talk to Commander Vega", "at the outpost for", "missions. Five bosses", "guard the Moon; each", "drops a Core Shard.", "", "Lost this book?", "/trigger moon.manual"),
    ]
    BOOK = ('minecraft:written_book[minecraft:written_book_content={title:"Moon Field Manual",author:"Selene Outpost",pages:['
            + ",".join(pages) + "]}]")
    fn("manual/give", f"""
scoreboard players set @s moon.manual 0
give @s {BOOK} 1
tellraw @s [{{text:"[Moon] ",color:"aqua"}},{{text:"Moon Field Manual added: recipes, materials and where to find them.",color:"gray"}}]
""")
    FILES["load"] += "scoreboard objectives add moon.manual trigger\n"
    FILES["second"] += ("scoreboard players enable @a moon.manual\n"
                        "execute as @a[scores={moon.manual=1..}] run function moon:manual/give\n"
                        "execute as @a[tag=!moon.manual_got] run function moon:manual/first\n")
    fn("manual/first", """
tag @s add moon.manual_got
function moon:manual/give
""")
    # spiders are neutral in daylight: let the crawler stalk and pounce from 2..16 blocks, so it is hostile on the sunlit surface too
    FILES["mob/second"] = FILES["mob/second"].replace("if entity @a[distance=4..12,gamemode=!creative,gamemode=!spectator] if predicate {type:\"minecraft:random_chance\",chance:0.35} run function moon:mob/crawler/pounce",
        "if entity @a[distance=2..16,gamemode=!creative,gamemode=!spectator] if predicate {type:\"minecraft:random_chance\",chance:0.6} run function moon:mob/crawler/pounce")
    FILES["mob/crawler/pounce"] = FILES["mob/crawler/pounce"].replace("@p[distance=..12,", "@p[distance=..16,")
    FILES["mob/second"] += ("execute as @e[type=minecraft:spider,tag=moon.mob.crawler] at @s facing entity @p[distance=3..16,gamemode=!creative,gamemode=!spectator] feet "
                            "positioned ^ ^ ^1.4 if block ~ ~ ~ #minecraft:replaceable if block ~ ~1 ~ #minecraft:replaceable run tp @s ~ ~ ~ ~ ~\n")
    FILES["mob/second"] += (
        "execute as @e[type=minecraft:spider,tag=moon.mob.crawler] at @s if predicate {type:\"minecraft:random_chance\",chance:0.6} run damage @p[distance=..3,gamemode=!creative,gamemode=!spectator] 4 minecraft:mob_attack by @s\n"
        "execute as @e[type=minecraft:wither_skeleton,tag=moon.mob.sentinel] at @s if predicate {type:\"minecraft:random_chance\",chance:0.5} run damage @p[distance=..3,gamemode=!creative,gamemode=!spectator] 8 minecraft:mob_attack by @s\n")
_stage_mfg(); del _stage_mfg
