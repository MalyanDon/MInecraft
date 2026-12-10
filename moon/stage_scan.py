# Survey Scanner: the Moon's boss sites (North Mine, Selenite Hive, Monolith, Lunar Citadel) are hundreds of blocks
# apart and nothing pointed to them, so players never found the bosses. The scanner is a compass: sneak while holding it
# to lock onto the nearest site of the next kind. Position = triangulated from three /locate distances
# (here, +128 east, +128 south), then written into the compass's lodestone target.
# exec()'d by build_moon.py after stage_dubai (shares fn/FILES/jdump).
def _stage_scan():
    SITES = [("e1_mine", "North Mine", "Harvester Prime sleeps in its deepest chamber", "gold"),
             ("e2_hive", "Selenite Hive", "the Grand Lunar's throne room", "light_purple"),
             ("e2_monolith", "The Monolith", "the Monolith Sentinel wakes at sunrise", "dark_gray"),
             ("e2_citadel", "Lunar Citadel", "the Citadel Warden holds the gate", "dark_purple")]
    SCANNER = ('minecraft:compass[minecraft:item_name={text:"Survey Scanner",color:"aqua"},minecraft:rarity="rare",'
               'minecraft:custom_data={moon:{scanner:1b}},'
               'minecraft:lore=[{text:"Sneak while holding it to scan.",color:"gray",italic:false},'
               '{text:"Each scan locks the next kind of site:",color:"gray",italic:false},'
               '{text:"North Mine, Selenite Hive, Monolith, Lunar Citadel.",color:"dark_aqua",italic:false}]]')
    HOLD = "if items entity @s weapon.mainhand minecraft:compass[minecraft:custom_data~{moon:{scanner:1b}}]"
    fn("scan/load", """
scoreboard objectives add moon.scs dummy
scoreboard objectives add moon.sct dummy
scoreboard objectives add moon.scg dummy
scoreboard objectives add moon.sc dummy
scoreboard players set #B moon.sc 24
scoreboard players set #2B moon.sc 48
scoreboard players set #BB moon.sc 576
scoreboard players set #c4 moon.sc 4
scoreboard players set #m1 moon.sc -1
""")
    fn("scan/second", f"""
execute as @a[gamemode=!spectator] at @s if dimension moon:moon unless score @s moon.scg matches 1.. run function moon:scan/give
execute as @a[scores={{moon.scs=..-1}}] run scoreboard players add @s moon.scs 1
execute as @a[predicate=moon:sneaking] at @s if dimension moon:moon {HOLD} unless score @s moon.scs matches ..-1 run function moon:scan/hold
execute as @a[predicate=!moon:sneaking,scores={{moon.scs=1..}}] run scoreboard players set @s moon.scs 0
""")
    fn("scan/give", f"""
scoreboard players set @s moon.scg 1
give @s {SCANNER}
tellraw @s [{{text:"[Commander Vega] ",color:"gold"}},{{text:"\\"Take a Survey Scanner. Sneak while you hold it and it points to the nearest mine, hive, monolith or citadel - one kind per scan.\\"",color:"gray"}}]
""")
    fn("scan/hold", """
scoreboard players add @s moon.scs 1
particle minecraft:electric_spark ~ ~1 ~ 0.4 0.5 0.4 0.05 6
execute if score @s moon.scs matches 2.. run function moon:scan/run
""")
    fn("scan/run", "scoreboard players set @s moon.scs -4\n"
       "scoreboard players add @s moon.sct 1\n"
       "execute if score @s moon.sct matches 4.. run scoreboard players set @s moon.sct 0\n"
       + "\n".join(f"execute if score @s moon.sct matches {i} run return run function moon:scan/site_{sid}" for i, (sid, *_r) in enumerate(SITES)))
    for sid, name, hint, col in SITES:
        fn(f"scan/site_{sid}", f"""
playsound minecraft:block.beacon.activate player @s ~ ~ ~ 0.6 1.8
execute store result score #d0 moon.sc run locate structure moon:{sid}
execute if score #d0 moon.sc matches ..0 run return run title @s actionbar {{text:"{name}: no signal in range",color:"gray"}}
execute positioned ~24 ~ ~ store result score #dx moon.sc run locate structure moon:{sid}
execute positioned ~ ~ ~24 store result score #dz moon.sc run locate structure moon:{sid}
data modify storage moon:scan s set value {{name:"{name}",hint:"{hint}",color:"{col}"}}
function moon:scan/solve
""")
    fn("scan/solve", """
# x = px + (d0^2 - dx^2 + 24^2) / 48, same for z (short baseline: all three probes see the same site)
execute store result score #px moon.sc run data get entity @s Pos[0]
execute store result score #pz moon.sc run data get entity @s Pos[2]
scoreboard players operation #a moon.sc = #d0 moon.sc
scoreboard players operation #a moon.sc *= #d0 moon.sc
scoreboard players operation #b moon.sc = #dx moon.sc
scoreboard players operation #b moon.sc *= #dx moon.sc
scoreboard players operation #tx moon.sc = #a moon.sc
scoreboard players operation #tx moon.sc -= #b moon.sc
scoreboard players operation #tx moon.sc += #BB moon.sc
scoreboard players operation #tx moon.sc /= #2B moon.sc
scoreboard players operation #tx moon.sc += #px moon.sc
scoreboard players operation #b moon.sc = #dz moon.sc
scoreboard players operation #b moon.sc *= #dz moon.sc
scoreboard players operation #tz moon.sc = #a moon.sc
scoreboard players operation #tz moon.sc -= #b moon.sc
scoreboard players operation #tz moon.sc += #BB moon.sc
scoreboard players operation #tz moon.sc /= #2B moon.sc
scoreboard players operation #tz moon.sc += #pz moon.sc
# sanity: (tx-px)^2 + (tz-pz)^2 must be close to d0^2, otherwise the probes saw different sites
scoreboard players operation #ex moon.sc = #tx moon.sc
scoreboard players operation #ex moon.sc -= #px moon.sc
scoreboard players operation #ex moon.sc *= #ex moon.sc
scoreboard players operation #ez moon.sc = #tz moon.sc
scoreboard players operation #ez moon.sc -= #pz moon.sc
scoreboard players operation #ez moon.sc *= #ez moon.sc
scoreboard players operation #ex moon.sc += #ez moon.sc
scoreboard players operation #ex moon.sc -= #a moon.sc
execute if score #ex moon.sc matches ..-1 run scoreboard players operation #ex moon.sc *= #m1 moon.sc
scoreboard players operation #tol moon.sc = #a moon.sc
scoreboard players operation #tol moon.sc /= #c4 moon.sc
execute if score #ex moon.sc > #tol moon.sc run return run function moon:scan/faint with storage moon:scan s
execute store result storage moon:scan s.x int 1 run scoreboard players get #tx moon.sc
execute store result storage moon:scan s.z int 1 run scoreboard players get #tz moon.sc
execute store result storage moon:scan s.d int 1 run scoreboard players get #d0 moon.sc
function moon:scan/apply with storage moon:scan s
""")
    fn("scan/faint", """
$title @s actionbar [{text:"$(name) ",color:"$(color)",bold:true},{text:"signal too faint to fix - move a little and scan again",color:"gray"}]
playsound minecraft:block.note_block.bass player @s ~ ~ ~ 0.8 0.8
""")
    fn("scan/apply", """
$item modify entity @s weapon.mainhand {function:"minecraft:set_components",components:{"minecraft:lodestone_tracker":{target:{pos:[I;$(x),80,$(z)],dimension:"moon:moon"},tracked:false},"minecraft:item_name":{text:"Survey Scanner: $(name)",color:"$(color)"}}}
$title @s actionbar [{text:"$(name) ",color:"$(color)",bold:true},{text:"$(d) m - $(hint)",color:"gray"}]
playsound minecraft:block.note_block.chime player @s ~ ~ ~ 0.8 1.6
""")

    # ---- Hunter's Codex: every boss on the server, where it lives and how to wake it (given once to everyone)
    def page(*lines): return json.dumps("\n".join(lines))
    pages = [
        page("HUNTER'S CODEX", "", "Every boss on this", "server: where it", "lives and how to", "wake it.", "", "Moon bosses p.2-5", "World bosses p.6-7", "Others p.8", "", "Lost it?", "/trigger moon.codex"),
        page("WAKING A BOSS", "", "Most bosses sleep on", "a Heavy Core set on", "their foundation", "block. Stand on the", "core and hold sneak", "for 2 seconds.", "", "Bring friends: it", "grows stronger with", "every fighter, and", "hits back harder."),
        page("HARVESTER PRIME", "Moon - North Mine,", "deepest chamber.", "Core on Raw Iron.", "", "THE GRAND LUNAR", "Moon - Selenite Hive,", "the throne room.", "Core on Honeycomb.", "", "Each Moon boss drops", "a Core Shard."),
        page("MONOLITH SENTINEL", "Moon - the far-side", "Monolith. It wakes", "at lunar sunrise.", "Core on Obsidian.", "", "CITADEL WARDEN", "Moon - the Lunar", "Citadel's gate hall.", "Core on Purpur."),
        page("LUNAR COLOSSUS", "Moon - the Ancient", "Temple (a Temple", "Locator appears once", "it is revealed).", "Core on Reinforced", "Deepslate. Bring all", "four Core Shards.", "", "Drops the Colossus", "Heart."),
        page("FINDING THEM", "", "On the Moon, sneak", "with the Survey", "Scanner in hand: it", "locks onto the", "nearest Mine, Hive,", "Monolith or Citadel,", "one kind per scan.", "", "Commander Vega gives", "you one."),
        page("WORLD BOSSES", "Any dimension. Make", "a shrine: a Heavy", "Core OR a Lodestone", "on its block, hold", "the offering, sneak", "2 seconds.", "", "THORNHEART", "Moss Block +", "Golden Apple", "", "INFERNAL SOVEREIGN", "Gilded Blackstone +", "Ghast Tear"),
        page("THE PRIMORDIAL", "WORLDBREAKER", "Crying Obsidian.", "Carry: Heartwood", "Trophy, Sovereign's", "Crown, Colossus", "Heart, Reaver Heart.", "", "VOID REAVER", "Hunts the Moon's", "surface at lunar", "night. Drops the", "Reaver Heart."),
        page("STORMTALON", "The End - the storm", "altar. Drop on it:", "1 Totem of Undying,", "1 Enchanted Golden", "Apple, 8 Breeze Rods,", "16 Phantom", "Membranes.", "", "Its feathers fuel", "the Moon rocket."),
        page("BOUNTY BOARD", "/trigger bounty", "3 daily and 2 weekly", "hunts. Finish one,", "then claim it there.", "", "WAYSTONES", "Craft: ender pearl,", "2 croc scales, rhino", "horn, 3 chiseled", "stone bricks. Click", "to travel (3 lvls)."),
        page("DUNGEONS", "Beast Warren (hot", "lands) & Hollow", "Crypt lie deep under", "the Overworld; the", "Lunar Vault under", "the Moon. Charts", "show the way: craft", "map+compass+relic", "or win bounties.", "Beat the boss for a", "Key - open a Vault."),
        page("MOUNTS", "Feed until tamed:", "Rhino - hay bale", "Grizzly - honey,", "  salmon, berries", "Shark - raw fish", "  (in the water)", "", "Right-click: ride", "Sneak + right-click:", "stay / follow", "Fed food heals them."),
    ]
    CODEX = ('minecraft:written_book[minecraft:written_book_content={title:"Hunter\'s Codex",author:"Beast SMP",pages:['
             + ",".join(pages) + "]}]")
    fn("codex/give", f"""
scoreboard players set @s moon.codex 0
tag @s add moon.codex_got
give @s {CODEX} 1
tellraw @s [{{text:"[Beast SMP] ",color:"gold"}},{{text:"Hunter's Codex added: every boss, where it lives and how to wake it.",color:"gray"}}]
""")
    fn("scan/test_give", f"give @s {SCANNER}")
    B = "@a[name=MoonTester,limit=1]"
    fn("test/qa_scan", f"""
data remove storage moon:dbg qa.scan
execute as {B} in moon:moon run tp @s 2000 200 2000
effect give {B} minecraft:slow_falling 60 0 true
effect give {B} minecraft:resistance 60 4 true
function moon:test/sim_equip
execute as {B} run item replace entity @s weapon.mainhand with {SCANNER}
schedule function moon:test/qa_scan_b 3s
""")
    fn("test/qa_scan_b", f"\n".join(
        f"execute as {B} at @s run function moon:scan/site_{sid}\n"
        f"data modify storage moon:dbg qa.scan.{sid} set from storage moon:scan s\n"
        f"execute store result storage moon:dbg qa.scan.{sid}.err int 1 run scoreboard players get #ex moon.sc\n"
        f"execute store result storage moon:dbg qa.scan.{sid}.tol int 1 run scoreboard players get #tol moon.sc\n"
        f"execute store result storage moon:dbg qa.scan.{sid}.dx int 1 run scoreboard players get #dx moon.sc\n"
        f"execute store result storage moon:dbg qa.scan.{sid}.dz int 1 run scoreboard players get #dz moon.sc\n"
        f"data modify storage moon:scan s set value {{}}" for sid, *_r in SITES)
        + f"\nexecute as {B} run data modify storage moon:dbg qa.scan.item set from entity @s SelectedItem.components\nexecute as {B} run data modify storage moon:dbg qa.scan.bot set from entity @s Pos\nexecute as {B} in moon:moon run tp @s 3000 150 2990\ndata modify storage moon:dbg qa.scan_done set value 1b")

_stage_scan()
FILES["load"] = FILES["load"] + "function moon:scan/load\n"
FILES["second"] = FILES["second"] + "function moon:scan/second\n"
FILES["load"] += "scoreboard objectives add moon.codex trigger\n"
FILES["second"] += ("scoreboard players enable @a moon.codex\n"
                    "execute as @a[scores={moon.codex=1..}] run function moon:codex/give\n"
                    "execute as @a[tag=!moon.codex_got,gamemode=!spectator] run function moon:codex/give\n")
