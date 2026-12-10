# exec()'d by build_wild.py before the files are written: Bounty Board + Waystones.
# Uses FILES / fn / jdump from build_wild.

# ======================================================================================  BOUNTY BOARD
# /trigger bounty opens the board (a dialog). 3 daily + 2 weekly bounties, the same for everybody, rotated by server time.
# Kill bounties count kills (vanilla kill statistics on the mod creatures) from when you were first online in that period.
# Bring bounties count the items in your inventory; claiming takes them.
B = "beastsmp:"
def T(s): return " ".join(w.capitalize() for w in s.split("_"))
NAMES = {"lion": "Lions", "lioness": "Lionesses", "tiger": "Tigers", "hippo": "Hippos", "rhino": "Rhinos", "grizzly": "Grizzly Bears",
         "gorilla": "Gorillas", "cobra": "King Cobras", "scorpion": "Giant Scorpions", "crocodile": "Crocodiles", "shark": "Sharks", "kraken": "Kraken"}
DAILY = [("kill", "lion", 3), ("kill", "lioness", 4), ("kill", "tiger", 2), ("kill", "hippo", 2), ("kill", "rhino", 2), ("kill", "grizzly", 2),
         ("kill", "gorilla", 2), ("kill", "cobra", 3), ("kill", "scorpion", 3), ("kill", "crocodile", 2), ("kill", "shark", 2),
         ("bring", "lion_pelt", 3), ("bring", "shark_tooth", 6), ("bring", "venom_gland", 3), ("bring", "croc_scale", 5), ("bring", "chitin_plate", 4),
         ("bring", "bear_claw", 3), ("bring", "thick_hide", 3), ("bring", "raw_savanna_meat", 8)]
WEEKLY = [("kill", "kraken", 1), ("kill", "shark", 6), ("kill", "tiger", 5), ("kill", "rhino", 4),
          ("bring", "silverback_fur", 4), ("bring", "kraken_beak", 1), ("bring", "rhino_horn", 3)]
assert len(DAILY) == 19 and len(WEEKLY) == 7   # primes: r + i*k (mod N) never repeats a bounty
POOLS = {"d": DAILY, "w": WEEKLY}
SLOTS = [(1, "d"), (2, "d"), (3, "d"), (4, "w"), (5, "w")]
DAY, WEEK = 1728000, 12096000      # 24 h / 7 days of server time (ticks)
def label(b):
    t, what, n = b
    if t == "kill": return f"Hunt {n} {NAMES[what] if n > 1 or what == 'kraken' else NAMES[what][:-1]}" if what != "kraken" else ("Slay a Kraken" if n == 1 else f"Slay {n} Kraken")
    if what == "shark_tooth": return f"Bring {n} Shark Teeth"
    return f"Bring {n} {T(what)}{'s' if n > 1 and not what.endswith(('s', 'fur', 'meat', 'ink')) else ''}"

KINDS = sorted({b[1] for p in POOLS.values() for b in p if b[0] == "kill"})
FILES["load"] += "".join(f"scoreboard objectives add wild.k.{k} minecraft.killed:beastsmp.{k}\n" for k in KINDS)
FILES["load"] += "".join(f"scoreboard objectives add wild.{o}{s} dummy\n" for o in ("bp", "bb", "bc") for s, _ in SLOTS)
FILES["load"] += """scoreboard objectives add wild.bdp dummy
scoreboard objectives add wild.bwp dummy
scoreboard objectives add wild.bdone dummy
scoreboard objectives add bounty trigger
scoreboard objectives add waystone trigger
scoreboard objectives add wild.wsid dummy
scoreboard objectives add wild.wscd dummy
scoreboard players set #c19 wild 19
scoreboard players set #c7 wild 7
scoreboard players set #c2 wild 2
scoreboard players set #cday wild %d
scoreboard players set #cweek wild %d
scoreboard players set #chour wild 72000
execute unless data storage wild:ws list run data modify storage wild:ws list set value []
function wild:bounty/needs
""" % (DAY, WEEK)
FILES["tick"] += """execute as @a[scores={bounty=1..}] at @s run function wild:bounty/trig
execute as @a[scores={waystone=1..}] at @s run function wild:ws/go
execute as @e[type=minecraft:interaction,tag=ws.hit] if data entity @s interaction at @s run function wild:ws/use
execute as @e[type=minecraft:interaction,tag=ws.hit] if data entity @s attack at @s run function wild:ws/hit
"""
FILES["second"] += """function wild:bounty/second
function wild:ws/second
"""
jdump("wild/predicate/sneaking.json", {"type": "minecraft:entity_properties", "entity": "this", "predicate": {"flags": {"is_sneaking": True}}})

fn("bounty/second", """
execute store result score #gt wild run time query gametime
scoreboard players operation #day wild = #gt wild
scoreboard players operation #day wild /= #cday wild
scoreboard players operation #week wild = #gt wild
scoreboard players operation #week wild /= #cweek wild
execute unless score #day wild = #lday wild run function wild:bounty/rotate_day
execute unless score #week wild = #lweek wild run function wild:bounty/rotate_week
scoreboard players enable @a bounty
execute as @a run function wild:bounty/psec
""")
def rotate(slots, n, cn):
    a, rest = slots[0], slots[1:]
    out = [f"execute store result score #r wild run random value 0..{n-1}", f"execute store result score #k wild run random value 1..{n-1}",
           f"scoreboard players operation #b{a} wild = #r wild"]
    prev = a
    for s in rest:
        out += [f"scoreboard players operation #b{s} wild = #b{prev} wild", f"scoreboard players operation #b{s} wild += #k wild",
                f"scoreboard players operation #b{s} wild %= {cn} wild"]
        prev = s
    return "\n".join(out)
fn("bounty/rotate_day", rotate([1, 2, 3], 19, "#c19") + """
scoreboard players operation #lday wild = #day wild
function wild:bounty/needs
tellraw @a [{text:"[Bounty Board] ",color:"gold"},{text:"New daily bounties are up. ",color:"yellow"},{text:"/trigger bounty",color:"aqua",click_event:{action:"run_command",command:"/trigger bounty"}}]
""")
fn("bounty/rotate_week", rotate([4, 5], 7, "#c7") + """
scoreboard players operation #lweek wild = #week wild
function wild:bounty/needs
tellraw @a [{text:"[Bounty Board] ",color:"gold"},{text:"New weekly bounties are up. ",color:"yellow"},{text:"/trigger bounty",color:"aqua",click_event:{action:"run_command",command:"/trigger bounty"}}]
""")
fn("bounty/needs", "\n".join(f"execute if score #b{s} wild matches {i} run scoreboard players set #n{s} wild {b[2]}"
                              for s, p in SLOTS for i, b in enumerate(POOLS[p])))
for s, p in SLOTS:
    fn(f"bounty/base{s}", "\n".join(
        (f"execute if score #b{s} wild matches {i} run scoreboard players operation @s wild.bb{s} = @s wild.k.{b[1]}" if b[0] == "kill"
         else f"execute if score #b{s} wild matches {i} run scoreboard players set @s wild.bb{s} 0") for i, b in enumerate(POOLS[p])))
fn("bounty/prog", "\n".join(
    (f"execute if score #b{s} wild matches {i} run scoreboard players operation @s wild.bp{s} = @s wild.k.{b[1]}\n"
     f"execute if score #b{s} wild matches {i} run scoreboard players operation @s wild.bp{s} -= @s wild.bb{s}") if b[0] == "kill"
    else f"execute if score #b{s} wild matches {i} store result score @s wild.bp{s} run clear @s {B}{b[1]} 0"
    for s, p in SLOTS for i, b in enumerate(POOLS[p])))
fn("bounty/new_day_p", """
scoreboard players operation @s wild.bdp = #day wild
""" + "".join(f"scoreboard players set @s wild.bc{s} 0\nfunction wild:bounty/base{s}\n" for s in (1, 2, 3)))
fn("bounty/new_week_p", """
scoreboard players operation @s wild.bwp = #week wild
""" + "".join(f"scoreboard players set @s wild.bc{s} 0\nfunction wild:bounty/base{s}\n" for s in (4, 5)))
fn("bounty/psec", "".join(f"scoreboard players add @s wild.k.{k} 0\n" for k in KINDS) + """execute unless score @s wild.bdp = #day wild run function wild:bounty/new_day_p
execute unless score @s wild.bwp = #week wild run function wild:bounty/new_week_p
function wild:bounty/prog
""" + "".join(f"execute if score @s wild.bc{s} matches 0 if score @s wild.bp{s} >= #n{s} wild run function wild:bounty/ready{s}\n" for s, _ in SLOTS))
for s, p in SLOTS:
    fn(f"bounty/ready{s}", f"""
scoreboard players set @s wild.bc{s} 1
playsound minecraft:entity.player.levelup player @s ~ ~ ~ 0.6 1.6
tellraw @s [{{text:"[Bounty Board] ",color:"gold"}},{{text:"{'Weekly' if p == 'w' else 'Daily'} bounty complete! ",color:"green"}},{{text:"[Claim reward]",color:"aqua",underlined:true,click_event:{{action:"run_command",command:"/trigger bounty"}}}}]
""")
    # board line + claim button for each possible bounty in this slot
    for i, b in enumerate(POOLS[p]):
        lab = label(b)
        fn(f"bounty/line/{p}{i}", f'$data modify storage wild:bb ui.body append value {{type:"minecraft:plain_message",width:320,contents:{{text:"",extra:[{{text:"$(icon) ",color:"$(ic)"}},{{text:"{lab}",color:"white"}},{{text:"   $(p) / {b[2]}",color:"$(c)"}}]}}}}')
        fn(f"bounty/act/{p}{i}", f'$data modify storage wild:bb ui.acts append value {{label:{{text:"Claim: {lab}",color:"green"}},width:300,action:{{type:"minecraft:run_command",command:"/trigger bounty set 1$(s)"}}}}')
    fn(f"bounty/slot{s}", f"""
scoreboard players operation #p wild = @s wild.bp{s}
scoreboard players operation #p wild < #n{s} wild
execute if score #p wild matches ..-1 run scoreboard players set #p wild 0
execute store result storage wild:bb arg.p int 1 run scoreboard players get #p wild
data modify storage wild:bb arg merge value {{icon:"•",ic:"gray",c:"yellow",s:{s}}}
execute if score @s wild.bp{s} >= #n{s} wild run data modify storage wild:bb arg merge value {{icon:"★",ic:"gold",c:"green"}}
execute if score @s wild.bc{s} matches 2 run data modify storage wild:bb arg merge value {{icon:"✔",ic:"dark_green",c:"dark_green"}}
""" + "\n".join(f"execute if score #b{s} wild matches {i} run function wild:bounty/line/{p}{i} with storage wild:bb arg" for i in range(len(POOLS[p]))) + "\n"
        + "\n".join(f"execute if score #b{s} wild matches {i} if score @s wild.bc{s} matches ..1 if score @s wild.bp{s} >= #n{s} wild run function wild:bounty/act/{p}{i} with storage wild:bb arg" for i in range(len(POOLS[p]))))
    take = "\n".join(f"execute if score #b{s} wild matches {i} run clear @s {B}{b[1]} {b[2]}" for i, b in enumerate(POOLS[p]) if b[0] == "bring")
    weekly = p == "w"
    fn(f"bounty/claim{s}", f"""
function wild:bounty/prog
execute if score @s wild.bc{s} matches 2 run return run tellraw @s {{text:"You already claimed that bounty.",color:"gray"}}
execute unless score @s wild.bp{s} >= #n{s} wild run return run tellraw @s {{text:"That bounty isn't finished yet.",color:"red"}}
{take}
scoreboard players set @s wild.bc{s} 2
scoreboard players add @s wild.bdone 1
loot give @s loot wild:bounty/{'weekly' if weekly else 'daily'}
xp add @s {300 if weekly else 60} points
playsound minecraft:ui.toast.challenge_complete player @s ~ ~ ~ 0.7 1.2
tellraw @s [{{text:"[Bounty Board] ",color:"gold"}},{{text:"Reward claimed!",color:"green"}}]
""")
fn("bounty/hdr", '$data modify storage wild:bb ui.body append value {type:"minecraft:plain_message",width:320,contents:{text:"$(t)",color:"gold",bold:true,extra:[{text:"   $(r)",color:"gray",bold:false}]}}')
fn("bounty/trig", """
execute if score @s bounty matches 11 run function wild:bounty/claim1
execute if score @s bounty matches 12 run function wild:bounty/claim2
execute if score @s bounty matches 13 run function wild:bounty/claim3
execute if score @s bounty matches 14 run function wild:bounty/claim4
execute if score @s bounty matches 15 run function wild:bounty/claim5
scoreboard players set @s bounty 0
scoreboard players enable @s bounty
function wild:bounty/open
""")
fn("bounty/open", """
function wild:bounty/second
data modify storage wild:bb ui set value {body:[],acts:[]}
scoreboard players operation #h wild = #day wild
scoreboard players add #h wild 1
scoreboard players operation #h wild *= #cday wild
scoreboard players operation #h wild -= #gt wild
scoreboard players operation #h wild /= #chour wild
scoreboard players add #h wild 1
execute store result storage wild:bb arg.h int 1 run scoreboard players get #h wild
function wild:bounty/hdr_d with storage wild:bb arg
function wild:bounty/slot1
function wild:bounty/slot2
function wild:bounty/slot3
data modify storage wild:bb ui.body append value {type:"minecraft:plain_message",width:320,contents:{text:" "}}
scoreboard players operation #h wild = #week wild
scoreboard players add #h wild 1
scoreboard players operation #h wild *= #cweek wild
scoreboard players operation #h wild -= #gt wild
scoreboard players operation #h wild /= #cday wild
scoreboard players add #h wild 1
execute store result storage wild:bb arg.h int 1 run scoreboard players get #h wild
function wild:bounty/hdr_w with storage wild:bb arg
function wild:bounty/slot4
function wild:bounty/slot5
data modify storage wild:bb ui.body append value {type:"minecraft:plain_message",width:320,contents:{text:"Kills count from when you were first online in each period. Bring-bounties take the items when you claim.",color:"dark_gray",italic:true}}
execute store result storage wild:bb arg.n int 1 run scoreboard players get @s wild.bdone
function wild:bounty/hdr_n with storage wild:bb arg
data modify storage wild:bb ui.acts append value {label:{text:"Refresh",color:"yellow"},width:300,action:{type:"minecraft:run_command",command:"/trigger bounty"}}
function wild:bounty/show with storage wild:bb ui
""")
fn("bounty/hdr_d", '$data modify storage wild:bb ui.body append value {type:"minecraft:plain_message",width:320,contents:{text:"DAILY BOUNTIES",color:"gold",bold:true,extra:[{text:"   new ones in $(h) h",color:"gray",bold:false}]}}')
fn("bounty/hdr_w", '$data modify storage wild:bb ui.body append value {type:"minecraft:plain_message",width:320,contents:{text:"WEEKLY BOUNTIES",color:"light_purple",bold:true,extra:[{text:"   new ones in $(h) day(s)",color:"gray",bold:false}]}}')
fn("bounty/hdr_n", '$data modify storage wild:bb ui.body append value {type:"minecraft:plain_message",width:320,contents:{text:"Bounties completed: $(n)",color:"gray"}}')
fn("bounty/show", '$dialog show @s {type:"minecraft:multi_action",title:{text:"Bounty Board",color:"gold",bold:true},can_close_with_escape:true,columns:1,body:$(body),actions:$(acts)}')
del FILES["bounty/hdr"]

ENCH = ["venom", "bleed", "abyss", "maul", "predator", "rending", "thick_skin", "goring", "stinger", "vigor", "might", "prowl", "croc_skin", "gills"]
def ent(item, lo, hi, w=1, extra=None):
    fs = [{"type": "minecraft:set_count", "count": {"type": "minecraft:uniform", "min": lo, "max": hi}}] + (extra or [])
    return {"type": "minecraft:item", "name": item, "weight": w, "modifier": {"type": "minecraft:sequence", "functions": fs}}
def CHART(k):
    dest, nm, col = {"warren": ("#wild:on_beast_warren_maps", "Beast Warren Chart", "gold"), "keep": ("#wild:on_hollow_crypt_maps", "Hollow Crypt Chart", "dark_aqua")}[k]
    return {"type": "minecraft:item", "name": "minecraft:buried_trial_chambers_map", "weight": 1, "modifier": {"type": "minecraft:sequence", "functions": [
        {"type": "minecraft:exploration_map", "decoration": "minecraft:red_x", "destination": dest, "search_radius": 100, "skip_existing_chunks": True, "zoom": 2},
        {"type": "minecraft:set_components", "components": {"minecraft:item_name": {"text": nm, "color": col}}}]}}
jdump("wild/loot_table/bounty/daily.json", {"type": "minecraft:command", "pools": [
    {"rolls": 1, "entries": [ent("minecraft:emerald", 6, 10)]},
    {"rolls": 1, "entries": [ent("minecraft:golden_carrot", 6, 10, 3), ent("minecraft:iron_ingot", 5, 9, 3), ent("minecraft:arrow", 16, 24, 2),
                             ent(B + "seared_shark_steak", 3, 5, 2), ent(B + "savanna_steak", 3, 5, 2), ent("minecraft:diamond", 1, 1, 1),
                             ent("minecraft:experience_bottle", 4, 8, 2)]},
    {"rolls": 1, "condition": {"type": "minecraft:random_chance", "chance": 0.1}, "entries": [CHART("warren"), CHART("keep")]}]})
jdump("wild/loot_table/bounty/weekly.json", {"type": "minecraft:command", "pools": [
    {"rolls": 1, "entries": [ent("minecraft:diamond", 2, 3)]},
    {"rolls": 1, "entries": [ent("minecraft:emerald", 16, 24)]},
    {"rolls": 1, "entries": [ent("minecraft:book", 1, 1, 1, [{"type": "minecraft:enchant_randomly", "options": [B + e for e in ENCH]}])]},
    {"rolls": 1, "condition": {"type": "minecraft:random_chance", "chance": 0.5}, "entries": [ent("minecraft:netherite_scrap", 1, 1)]},
    {"rolls": 1, "condition": {"type": "minecraft:random_chance", "chance": 0.6}, "entries": [CHART("warren"), CHART("keep")]}]})

# ======================================================================================  WAYSTONES
# Craft a Waystone (ender pearl, croc scales, rhino horn, chiseled stone bricks), place it anywhere.
# Right-click it: discover it + open the travel menu (every waystone you have discovered). Travel costs 3 levels.
# Hold a renamed name tag and right-click to name it (owner). Sneak + punch to pick it back up (owner).
WS_COMP = ('{"minecraft:custom_data":{waystone:1b},"minecraft:item_name":{text:"Waystone",color:"aqua"},"minecraft:enchantment_glint_override":true,'
           '"minecraft:lore":[{text:"Place it, then right-click it to travel",color:"gray",italic:false},{text:"between the waystones you have found.",color:"gray",italic:false}]}')
WS_ITEM = ('minecraft:lodestone[minecraft:custom_data={waystone:1b},minecraft:item_name={text:"Waystone",color:"aqua"},minecraft:enchantment_glint_override=true,'
           'minecraft:lore=[{text:"Place it, then right-click it to travel",color:"gray",italic:false},{text:"between the waystones you have found.",color:"gray",italic:false}]]')
jdump("wild/recipe/waystone.json", {"type": "minecraft:crafting_shaped", "category": "misc", "pattern": [" P ", "SHS", "BBB"],
      "key": {"P": "minecraft:ender_pearl", "S": B + "croc_scale", "H": B + "rhino_horn", "B": "minecraft:chiseled_stone_bricks"},
      "result": {"id": "minecraft:lodestone", "count": 1, "components": {
          "minecraft:custom_data": {"waystone": True}, "minecraft:item_name": {"text": "Waystone", "color": "aqua"}, "minecraft:enchantment_glint_override": True,
          "minecraft:lore": [{"text": "Place it, then right-click it to travel", "color": "gray", "italic": False},
                             {"text": "between the waystones you have found.", "color": "gray", "italic": False}]}}})
jdump("wild/advancement/ws/place.json", {"criteria": {"c": {"trigger": "minecraft:placed_block", "conditions": {"location": {"type": "minecraft:all_of", "terms": [
    {"type": "minecraft:location_check", "predicate": {"block": {"blocks": "minecraft:lodestone"}}},
    {"type": "minecraft:match_tool", "predicate": {"items": "minecraft:lodestone", "predicates": {"minecraft:custom_data": {"waystone": True}}}}]}}}},
    "rewards": {"function": "wild:ws/placed"}})
fn("ws/placed", """
advancement revoke @s only wild:ws/place
scoreboard players set #ray wild 0
execute anchored eyes positioned ^ ^ ^ run function wild:ws/ray
""")
fn("ws/ray", """
execute if block ~ ~ ~ minecraft:lodestone align xyz positioned ~0.5 ~ ~0.5 unless entity @e[type=minecraft:marker,tag=ws.m,distance=..0.5] run return run function wild:ws/create
scoreboard players add #ray wild 1
execute if score #ray wild matches 40.. run return run tellraw @s {text:"The waystone could not attune here - break it and place it again.",color:"red"}
execute positioned ^ ^ ^0.2 run function wild:ws/ray
""")
fn("ws/create", """
scoreboard players add #wsnext wild 1
summon minecraft:marker ~ ~ ~ {Tags:["ws.m","ws.new"]}
summon minecraft:interaction ~ ~ ~ {Tags:["ws.hit","ws.new"],width:1.04f,height:1.02f,response:1b}
summon minecraft:text_display ~ ~1.35 ~ {Tags:["ws.txt","ws.new"],billboard:"center",background:0,shadow:1b,text:{text:"Waystone",color:"aqua"}}
scoreboard players operation @e[tag=ws.new,distance=..2] wild.wsid = #wsnext wild
data modify entity @e[type=minecraft:marker,tag=ws.new,distance=..1,limit=1] data.owner set from entity @s UUID
data modify storage wild:wsui ent set value {}
execute store result storage wild:wsui ent.id int 1 run scoreboard players get #wsnext wild
execute store result score #x wild run data get entity @e[type=minecraft:marker,tag=ws.new,distance=..1,limit=1] Pos[0] 2
execute store result score #y wild run data get entity @e[type=minecraft:marker,tag=ws.new,distance=..1,limit=1] Pos[1] 1
execute store result score #z wild run data get entity @e[type=minecraft:marker,tag=ws.new,distance=..1,limit=1] Pos[2] 2
scoreboard players operation #x wild /= #c2 wild
scoreboard players operation #z wild /= #c2 wild
execute store result storage wild:wsui ent.x int 1 run scoreboard players get #x wild
execute store result storage wild:wsui ent.y int 1 run scoreboard players get #y wild
execute store result storage wild:wsui ent.z int 1 run scoreboard players get #z wild
scoreboard players add #y wild 1
execute store result storage wild:wsui ent.ty int 1 run scoreboard players get #y wild
data modify storage wild:wsui ent.dim set from entity @s Dimension
function wild:ws/defname with storage wild:wsui ent
data modify storage wild:ws list append from storage wild:wsui ent
function wild:ws/discover with storage wild:wsui ent
tag @e[tag=ws.new,distance=..2] remove ws.new
particle minecraft:reverse_portal ~ ~1 ~ 0.4 0.6 0.4 0.05 60
playsound minecraft:block.respawn_anchor.charge block @a[distance=..16] ~ ~ ~ 1 1.2
tellraw @s [{text:"Waystone attuned! ",color:"aqua"},{text:"Right-click it to travel (3 levels). Rename it: right-click with a renamed name tag. Pick it up: sneak + punch.",color:"gray"}]
""")
fn("ws/defname", '$data modify storage wild:wsui ent.name set value "Waystone #$(id)"\n$data modify entity @e[type=minecraft:text_display,tag=ws.new,distance=..2,limit=1] text set value {text:"Waystone #$(id)",color:"aqua"}')
fn("ws/discover", '$execute unless entity @s[tag=ws.k.$(id)] run tellraw @s {text:"Waystone discovered - you can now travel here from any waystone.",color:"aqua"}\n$execute unless entity @s[tag=ws.k.$(id)] run playsound minecraft:block.amethyst_block.resonate player @s ~ ~ ~ 1 1.4\n$tag @s add ws.k.$(id)')
fn("ws/use", """
scoreboard players add #ws_uses wild 1
scoreboard players operation #ws wild = @s wild.wsid
execute on target run function wild:ws/use_p
data remove entity @s interaction
""")
fn("ws/use_p", """
execute store result storage wild:wsui me.id int 1 run scoreboard players get #ws wild
function wild:ws/discover with storage wild:wsui me
execute if items entity @s weapon.mainhand minecraft:name_tag[minecraft:custom_name] run return run function wild:ws/rename
function wild:ws/menu
""")
fn("ws/is_owner", """
# 1 if the player running this owns the waystone #ws (or is in creative)
execute if entity @s[gamemode=creative] run return 1
data modify storage wild:wsui u set from entity @s UUID
data remove storage wild:wsui o
execute as @e[type=minecraft:marker,tag=ws.m,distance=..2] if score @s wild.wsid = #ws wild run data modify storage wild:wsui o set from entity @s data.owner
execute store success score #ne wild run data modify storage wild:wsui u set from storage wild:wsui o
execute if score #ne wild matches 0 run return 1
return 0
""")
fn("ws/rename", """
execute unless function wild:ws/is_owner run return run title @s actionbar {text:"Only the waystone's owner can rename it",color:"red"}
data remove storage wild:wsui nm
data modify storage wild:wsui nm set from entity @s SelectedItem.components."minecraft:custom_name"
execute unless data storage wild:wsui nm run data modify storage wild:wsui nm set from entity @s equipment.mainhand.components."minecraft:custom_name"
execute unless data storage wild:wsui nm run return run tellraw @s {text:"Couldn't read the name tag's name.",color:"red"}
data modify storage wild:wsui txt set value {text:"",color:"aqua",extra:[]}
data modify storage wild:wsui txt.extra append from storage wild:wsui nm
execute as @e[type=minecraft:text_display,tag=ws.txt,distance=..3] if score @s wild.wsid = #ws wild run data modify entity @s text set from storage wild:wsui txt
function wild:ws/rename_list with storage wild:wsui me
execute unless entity @s[gamemode=creative] run item modify entity @s weapon.mainhand {type:"minecraft:set_count",count:-1,add:true}
playsound minecraft:block.enchantment_table.use player @s ~ ~ ~ 1 1.2
tellraw @s [{text:"Waystone renamed to ",color:"aqua"},{storage:"wild:wsui",nbt:"nm",interpret:true}]
""")
fn("ws/rename_list", "$data modify storage wild:ws list[{id:$(id)}].name set from storage wild:wsui nm")
fn("ws/menu", """
data modify storage wild:wsui ui set value {body:[],acts:[]}
data modify storage wild:wsui it set from storage wild:ws list
function wild:ws/menu_next
execute unless data storage wild:wsui ui.acts[0] run data modify storage wild:wsui ui.body append value {type:"minecraft:plain_message",width:300,contents:{text:"You haven't found any other waystone yet. Right-click a waystone to remember it.",color:"gray"}}
execute if data storage wild:wsui ui.acts[0] run data modify storage wild:wsui ui.body append value {type:"minecraft:plain_message",width:300,contents:{text:"Pick a destination. Travel costs 3 levels.",color:"gray"}}
data modify storage wild:wsui ui.acts append value {label:{text:"Stay here",color:"gray"},width:300}
function wild:ws/show with storage wild:wsui ui
""")
fn("ws/show", '$dialog show @s {type:"minecraft:multi_action",title:{text:"Waystone",color:"aqua",bold:true},can_close_with_escape:true,columns:1,body:$(body),actions:$(acts)}')
fn("ws/menu_next", """
execute unless data storage wild:wsui it[0] run return 0
data modify storage wild:wsui e set from storage wild:wsui it[0]
data remove storage wild:wsui it[0]
function wild:ws/menu_one with storage wild:wsui e
function wild:ws/menu_next
""")
fn("ws/menu_one", """
$execute unless entity @s[tag=ws.k.$(id)] run return 0
$execute if score #ws wild matches $(id) run return 0
data modify storage wild:wsui a set value {label:"",tooltip:"",width:300,action:{type:"minecraft:run_command",command:""}}
data modify storage wild:wsui a.label set from storage wild:wsui e.name
$data modify storage wild:wsui a.tooltip set value {text:"$(x) $(y) $(z)  ($(dim))"}
$data modify storage wild:wsui a.action.command set value "/trigger waystone set $(id)"
data modify storage wild:wsui ui.acts append from storage wild:wsui a
""")
fn("ws/go", """
execute store result storage wild:wsui g.id int 1 run scoreboard players get @s waystone
scoreboard players set @s waystone 0
scoreboard players enable @s waystone
execute if score @s wild.wscd matches 1.. run return run title @s actionbar {text:"The waystone is still recharging...",color:"gray"}
execute unless entity @e[type=minecraft:marker,tag=ws.m,distance=..6] run return run title @s actionbar {text:"Stand next to a waystone to travel",color:"red"}
function wild:ws/go_id with storage wild:wsui g
""")
fn("ws/go_id", """
$execute unless entity @s[tag=ws.k.$(id)] run return run title @s actionbar {text:"You haven't discovered that waystone",color:"red"}
data remove storage wild:wsui t
$data modify storage wild:wsui t set from storage wild:ws list[{id:$(id)}]
execute unless data storage wild:wsui t.id run return run tellraw @s {text:"That waystone has been destroyed.",color:"red"}
execute unless entity @s[level=3..] unless entity @s[gamemode=creative] run return run title @s actionbar {text:"You need 3 levels to travel",color:"red"}
execute unless entity @s[gamemode=creative] run xp add @s -3 levels
scoreboard players set @s wild.wscd 5
particle minecraft:reverse_portal ~ ~1 ~ 0.4 0.8 0.4 0.1 80
playsound minecraft:entity.enderman.teleport player @a[distance=..16] ~ ~ ~ 1 0.8
function wild:ws/tp with storage wild:wsui t
execute at @s run particle minecraft:reverse_portal ~ ~1 ~ 0.4 0.8 0.4 0.1 80
execute at @s run playsound minecraft:block.respawn_anchor.deplete player @a[distance=..16] ~ ~ ~ 1 1.4
""")
fn("ws/tp", "$execute in $(dim) positioned $(x) $(ty) $(z) align xyz run tp @s ~0.5 ~ ~0.5")
fn("ws/hit", """
scoreboard players operation #ws wild = @s wild.wsid
execute on attacker run function wild:ws/hit_p
data remove entity @s attack
""")
fn("ws/hit_p", """
execute unless predicate wild:sneaking run return run title @s actionbar {text:"Sneak + punch to pick up this waystone (owner only)",color:"gray"}
execute unless function wild:ws/is_owner run return run title @s actionbar {text:"Only the waystone's owner can pick it up",color:"red"}
function wild:ws/remove
give @s %s
playsound minecraft:block.stone.break block @a[distance=..16] ~ ~ ~ 1 0.8
""" % WS_ITEM)
fn("ws/remove", """
# at the waystone block (interaction/marker position), #ws = its id
execute store result storage wild:wsui me.id int 1 run scoreboard players get #ws wild
function wild:ws/unlist with storage wild:wsui me
execute as @e[tag=ws.m,distance=..2] if score @s wild.wsid = #ws wild run kill @s
execute as @e[tag=ws.hit,distance=..2] if score @s wild.wsid = #ws wild run kill @s
execute as @e[tag=ws.txt,distance=..3] if score @s wild.wsid = #ws wild run kill @s
execute if block ~ ~ ~ minecraft:lodestone run setblock ~ ~ ~ minecraft:air
""")
fn("ws/unlist", "$data remove storage wild:ws list[{id:$(id)}]")
fn("ws/second", """
scoreboard players enable @a waystone
scoreboard players remove @a[scores={wild.wscd=1..}] wild.wscd 1
execute as @e[type=minecraft:marker,tag=ws.m] at @s unless block ~ ~ ~ minecraft:lodestone run function wild:ws/broken
execute as @e[type=minecraft:marker,tag=ws.m] at @s if entity @a[distance=..12] run particle minecraft:enchant ~ ~1.2 ~ 0.3 0.3 0.3 0.4 6
""")
fn("ws/broken", """
# destroyed some other way (explosion, piston, creative): turn the plain lodestone drop back into a Waystone
scoreboard players operation #ws wild = @s wild.wsid
kill @e[type=minecraft:item,distance=..3,limit=1,sort=nearest,nbt={Item:{id:"minecraft:lodestone"}}]
summon minecraft:item ~ ~0.5 ~ {Item:{id:"minecraft:lodestone",count:1,components:%s}}
function wild:ws/remove
""" % WS_COMP)
fn("test/ws_give", f"give @s {WS_ITEM}")
fn("test/ws_status", """
data modify storage wild:dbg ws set value {}
data modify storage wild:dbg ws.list set from storage wild:ws list
execute store result storage wild:dbg ws.markers int 1 if entity @e[type=minecraft:marker,tag=ws.m]
execute store result storage wild:dbg ws.next int 1 run scoreboard players get #wsnext wild
""")
fn("test/bounty_status", "data modify storage wild:dbg b set value {}\n" + "\n".join(
    f"execute store result storage wild:dbg b.s{s} int 1 run scoreboard players get #b{s} wild\nexecute store result storage wild:dbg b.n{s} int 1 run scoreboard players get #n{s} wild" for s, _ in SLOTS)
    + "\nexecute store result storage wild:dbg b.day int 1 run scoreboard players get #day wild\nexecute store result storage wild:dbg b.week int 1 run scoreboard players get #week wild")
print("hunt: bounty board (%d daily, %d weekly) + waystones" % (len(DAILY), len(WEEKLY)))

# ======================================================================================  QA (MoonTester bot, far away at 5000/5000 on a glass platform)
QB = "@a[name=MoonTester,limit=1]"
fn("test/qa_hunt", f"""
data modify storage wild:dbg qa set value {{}}
execute in minecraft:overworld run forceload add 4990 4990 5050 5050
execute in minecraft:overworld run fill 5000 220 5000 5040 220 5040 minecraft:glass
execute in minecraft:overworld run tp {QB} 5010.5 221 5010.5
execute in minecraft:overworld run setblock 5008 221 5010 minecraft:lodestone
execute in minecraft:overworld run setblock 5030 221 5030 minecraft:lodestone
execute in minecraft:overworld as {QB} positioned 5008.5 221 5010.5 run function wild:ws/create
execute store result storage wild:dbg qa.ws1 int 1 run scoreboard players get #wsnext wild
execute in minecraft:overworld as {QB} positioned 5030.5 221 5030.5 run function wild:ws/create
execute store result storage wild:dbg qa.ws2 int 1 run scoreboard players get #wsnext wild
effect give {QB} minecraft:resistance 60 4 true
xp set {QB} 10 levels
scoreboard players operation #ws wild = #wsnext wild
scoreboard players remove #ws wild 1
execute in minecraft:overworld as {QB} at @s run function wild:ws/menu
execute store result storage wild:dbg qa.menu_buttons int 1 run data get storage wild:wsui ui.acts
scoreboard players operation {QB} waystone = #wsnext wild
schedule function wild:test/qa_hunt2 3s
""")
fn("test/qa_hunt2", f"""
data modify storage wild:dbg qa.after_tp set from entity {QB} Pos
execute store result storage wild:dbg qa.levels_after int 1 run xp query {QB} levels
data modify storage wild:dbg qa.list set from storage wild:ws list
# rename ws2 with a name tag (simulated right-click: the interaction remembers the bot)
item replace entity {QB} weapon.mainhand with minecraft:name_tag[minecraft:custom_name="Bot Base"]
execute in minecraft:overworld as @e[type=minecraft:interaction,tag=ws.hit,x=5030,y=221,z=5030,distance=..2] run data modify entity @s interaction set value {{player:[I;0,0,0,0],timestamp:1L}}
execute in minecraft:overworld as @e[type=minecraft:interaction,tag=ws.hit,x=5030,y=221,z=5030,distance=..2] run data modify entity @s interaction.player set from entity {QB} UUID
# bounty: borrow daily slot 3 for a bring-bounty test (restored right after)
scoreboard players operation #sv wild = #b3 wild
scoreboard players set #b3 wild 11
function wild:bounty/needs
scoreboard players set {QB} wild.bc3 0
clear {QB}
give {QB} beastsmp:lion_pelt 3
execute as {QB} run function wild:bounty/prog
execute store result storage wild:dbg qa.b_prog int 1 run scoreboard players get {QB} wild.bp3
execute store result storage wild:dbg qa.b_need int 1 run scoreboard players get #n3 wild
execute as {QB} at @s run function wild:bounty/claim3
execute store result storage wild:dbg qa.b_pelts_left int 1 run clear {QB} beastsmp:lion_pelt 0
execute store result storage wild:dbg qa.b_emeralds int 1 run clear {QB} minecraft:emerald 0
execute store result storage wild:dbg qa.b_state int 1 run scoreboard players get {QB} wild.bc3
scoreboard players operation #b3 wild = #sv wild
function wild:bounty/needs
execute store success storage wild:dbg qa.board_shown int 1 as {QB} run function wild:bounty/open
# kill bounty stat: kill a cobra as the bot
execute store result score #k0 wild run scoreboard players get {QB} wild.k.cobra
execute in minecraft:overworld run summon beastsmp:cobra 5020 221 5020 {{Tags:["qa.h"]}}
execute in minecraft:overworld run damage @e[type=beastsmp:cobra,tag=qa.h,limit=1] 200 minecraft:player_attack by {QB}
# mounts: a tamed rhino must leave its player alone, and can be ridden
execute in minecraft:overworld run summon beastsmp:rhino 5025 221 5025 {{Tags:["qa.h","beast.tamed"],PersistenceRequired:1b}}
schedule function wild:test/qa_hunt3 4s
""")
fn("test/qa_hunt3", f"""
execute store result score #k1 wild run scoreboard players get {QB} wild.k.cobra
scoreboard players operation #k1 wild -= #k0 wild
execute store result storage wild:dbg qa.cobra_kill_counted int 1 run scoreboard players get #k1 wild
execute in minecraft:overworld as @e[type=minecraft:text_display,tag=ws.txt,x=5030,y=222,z=5030,distance=..2] run data modify storage wild:dbg qa.ws2_label set from entity @s text
execute store result storage wild:dbg qa.bot_health float 1 run data get entity {QB} Health
execute in minecraft:overworld store success storage wild:dbg qa.rhino_has_target int 1 if data entity @e[type=beastsmp:rhino,tag=qa.h,limit=1] AngryAt
execute in minecraft:overworld run ride {QB} mount @e[type=beastsmp:rhino,tag=qa.h,limit=1]
execute store success storage wild:dbg qa.riding int 1 if entity {QB} on vehicle if entity @s[type=beastsmp:rhino]
# break ws1 the hard way: it must drop a Waystone item and leave the list
execute in minecraft:overworld run setblock 5008 221 5010 minecraft:air destroy
schedule function wild:test/qa_hunt4 3s
""")
fn("test/qa_hunt4", f"""
execute in minecraft:overworld store result storage wild:dbg qa.ws1_drop int 1 if entity @e[type=minecraft:item,x=5008,y=221,z=5010,distance=..3,nbt={{Item:{{components:{{"minecraft:custom_data":{{waystone:1b}}}}}}}}]
execute store result storage wild:dbg qa.list_after_break int 1 run data get storage wild:ws list
execute store result storage wild:dbg qa.ws_markers int 1 if entity @e[type=minecraft:marker,tag=ws.m]
ride {QB} dismount
execute in minecraft:overworld run kill @e[tag=qa.h]
execute in minecraft:overworld run kill @e[type=minecraft:item,x=5008,y=221,z=5010,distance=..4]
execute in minecraft:overworld positioned 5030.5 221 5030.5 run scoreboard players operation #ws wild = @e[type=minecraft:marker,tag=ws.m,distance=..1,limit=1] wild.wsid
execute in minecraft:overworld positioned 5030.5 221 5030.5 run function wild:ws/remove
execute in minecraft:overworld run fill 5000 220 5000 5040 220 5040 minecraft:air
clear {QB}
xp set {QB} 0 levels
execute in minecraft:overworld run forceload remove 4990 4990 5050 5050
data modify storage wild:dbg qa.done set value 1b
""")
fn("test/qa_rename", f"""
data modify storage wild:dbg qr set value {{}}
execute in minecraft:overworld run forceload add 4990 4990 5050 5050
execute in minecraft:overworld run fill 5000 220 5000 5040 220 5040 minecraft:glass
execute in minecraft:overworld run tp {QB} 5028.5 221 5030.5
execute in minecraft:overworld run setblock 5030 221 5030 minecraft:lodestone
execute in minecraft:overworld as {QB} positioned 5030.5 221 5030.5 run function wild:ws/create
item replace entity {QB} weapon.mainhand with minecraft:name_tag[minecraft:custom_name="Bot Base"]
data modify storage wild:dbg qr.held set from entity {QB} SelectedItem
execute in minecraft:overworld as @e[type=minecraft:interaction,tag=ws.hit,x=5030,y=221,z=5030,distance=..2] run data modify entity @s interaction set value {{player:[I;0,0,0,0],timestamp:1L}}
execute in minecraft:overworld as @e[type=minecraft:interaction,tag=ws.hit,x=5030,y=221,z=5030,distance=..2] run data modify entity @s interaction.player set from entity {QB} UUID
effect give {QB} minecraft:resistance 30 4 true
execute in minecraft:overworld run summon beastsmp:rhino 5025 221 5025 {{Tags:["qa.h","beast.tamed"],PersistenceRequired:1b}}
data modify storage wild:dbg qr.ia set from entity @e[type=minecraft:interaction,tag=ws.hit,x=5030,y=221,z=5030,distance=..2,limit=1] interaction
execute store result storage wild:dbg qr.uses0 int 1 run scoreboard players get #ws_uses wild
schedule function wild:test/qa_rename2 2s
""")
fn("test/qa_rename2", f"""
execute in minecraft:overworld as @e[type=minecraft:text_display,tag=ws.txt,x=5030,y=222,z=5030,distance=..2] run data modify storage wild:dbg qr.label set from entity @s text
data modify storage wild:dbg qr.list set from storage wild:ws list
execute store result storage wild:dbg qr.uses1 int 1 run scoreboard players get #ws_uses wild
execute in minecraft:overworld positioned 5030.5 221 5030.5 run scoreboard players operation #ws wild = @e[type=minecraft:marker,tag=ws.m,distance=..1,limit=1] wild.wsid
execute in minecraft:overworld positioned 5030.5 221 5030.5 store result storage wild:dbg qr.owner int 1 as {QB} run function wild:ws/is_owner
execute in minecraft:overworld positioned 5030.5 221 5030.5 as {QB} run function wild:ws/use_p
execute in minecraft:overworld as @e[type=minecraft:text_display,tag=ws.txt,x=5030,y=222,z=5030,distance=..2] run data modify storage wild:dbg qr.label2 set from entity @s text
execute store result storage wild:dbg qr.tags_left int 1 if items entity {QB} weapon.mainhand minecraft:name_tag
execute in minecraft:overworld run ride {QB} mount @e[type=beastsmp:rhino,tag=qa.h,limit=1]
execute store success storage wild:dbg qr.riding int 1 as {QB} on vehicle if entity @s[type=beastsmp:rhino]
ride {QB} dismount
execute in minecraft:overworld run kill @e[tag=qa.h]
execute in minecraft:overworld positioned 5030.5 221 5030.5 run scoreboard players operation #ws wild = @e[type=minecraft:marker,tag=ws.m,distance=..1,limit=1] wild.wsid
execute in minecraft:overworld positioned 5030.5 221 5030.5 run function wild:ws/remove
execute in minecraft:overworld run fill 5000 220 5000 5040 220 5040 minecraft:air
clear {QB}
execute in minecraft:overworld run forceload remove 4990 4990 5050 5050
""")
