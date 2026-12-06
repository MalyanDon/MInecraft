# Live simulation test with a Carpet fake player "MoonTester" (spawned/killed from requests/commands.txt).
# Measures natural Moon spawns + damage over 90 s at lunar night, a boss's damage over 20 s, and a lion on Earth.
def _stage_sim():
    B = "@a[name=MoonTester,limit=1]"
    def stack(d): return d["id"] + "[" + ",".join(f"{k}={json.dumps(v)}" for k, v in d["components"].items()) + "]"
    SUIT_ITEMS = {"chest": stack(suit_piece("chest", "leather_chestplate", "Spacesuit Torso", 6, "chest")),
                  "legs": stack(suit_piece("legs", "leather_leggings", "Spacesuit Leggings", 5, "legs")),
                  "feet": stack(suit_piece("feet", "leather_boots", "Spacesuit Boots", 2, "feet"))}
    fn("test/sim_setup", """
scoreboard objectives add moon.simdmg minecraft.custom:minecraft.damage_taken
scoreboard objectives add moon.simdth deathCount
data remove storage moon:dbg sim
execute in moon:moon run forceload add 2980 2980 3020 3020
schedule function moon:test/sim_setup2 2s
""")
    fn("test/sim_setup2", """
execute in moon:moon run fill 2980 149 2980 3020 149 3020 minecraft:andesite
execute in moon:moon run fill 2980 150 2980 3020 165 3000 minecraft:air
execute in moon:moon run fill 2980 150 3001 3020 165 3020 minecraft:air
time of moon:lunar set 36000
""")
    fn("test/sim_equip", f"""
execute as {B} at @s positioned over motion_blocking run tp @s ~ ~ ~
effect give {B} minecraft:resistance 600 2 true
effect give {B} minecraft:regeneration 600 3 true
execute as {B} run scoreboard players set @s moon.simdmg 0
execute as {B} run scoreboard players set @s moon.simdth 0
execute as {B} run scoreboard players set @s moon.o2 300
item replace entity {B} armor.head with {HELMET}
item replace entity {B} armor.chest with {SUIT_ITEMS["chest"]}
item replace entity {B} armor.legs with {SUIT_ITEMS["legs"]}
item replace entity {B} armor.feet with {SUIT_ITEMS["feet"]}
give {B} {CANISTER} 8
data modify storage moon:dbg sim.start_time set value 1b
execute as {B} store result storage moon:dbg sim.hp0 float 1 run data get entity @s Health
scoreboard players set #simt moon 0
function moon:test/sim_sample
""")
    fn("test/sim_sample", f"""
# every 10 s for 90 s: nearby Moon mobs by kind + damage taken so far
scoreboard players add #simt moon 1
data modify storage moon:dbg sim.log append value {{}}
execute store result storage moon:dbg sim.log[-1].t int 10 run scoreboard players get #simt moon
execute as {B} at @s store result storage moon:dbg sim.log[-1].mobs int 1 if entity @e[tag=moon.mob,distance=..64]
execute as {B} at @s store result storage moon:dbg sim.log[-1].mites int 1 if entity @e[tag=moon.mob.regolith_mite,distance=..64]
execute as {B} at @s store result storage moon:dbg sim.log[-1].crawlers int 1 if entity @e[tag=moon.mob.moon_crawler,distance=..64]
execute as {B} at @s store result storage moon:dbg sim.log[-1].stalkers int 1 if entity @e[tag=moon.mob.lunar_stalker,distance=..64]
execute as {B} at @s store result storage moon:dbg sim.log[-1].drifters int 1 if entity @e[tag=moon.mob.void_drifter,distance=..64]
execute as {B} store result storage moon:dbg sim.log[-1].dmg_x10 int 1 run scoreboard players get @s moon.simdmg
execute as {B} store result storage moon:dbg sim.log[-1].hp int 1 run data get entity @s Health
execute as {B} store result storage moon:dbg sim.log[-1].o2 int 1 run scoreboard players get @s moon.o2
execute as {B} store result storage moon:dbg sim.log[-1].deaths int 1 run scoreboard players get @s moon.simdth
execute if score #simt moon matches ..5 run schedule function moon:test/sim_sample 10s
""")
    fn("test/sim_boss", f"""
# heal, then summon Harvester Prime 10 blocks away and measure 20 s of its damage
function moon:test/mobs_clear
effect give {B} minecraft:instant_health 1 10 true
execute as {B} run scoreboard players set @s moon.simdmg 0
execute as {B} run scoreboard players set @s moon.simdth 0
execute as {B} at @s positioned ~10 ~ ~ rotated 90 0 run function moon:boss/test/summon_harvester
schedule function moon:test/sim_boss2 20s
""")
    fn("test/sim_boss2", f"""
execute as {B} store result storage moon:dbg sim.boss_dmg_x10 int 1 run scoreboard players get @s moon.simdmg
execute as {B} store result storage moon:dbg sim.boss_deaths int 1 run scoreboard players get @s moon.simdth
execute as {B} store result storage moon:dbg sim.boss_hp_after int 1 run data get entity @s Health
function moon:boss/test/status
data modify storage moon:dbg sim.boss set from storage moon:boss st
function moon:boss/test/despawn_all
""")
    fn("test/sim_wild", f"""
# Earth: a lion 6 blocks from the tester, 12 s of damage
execute in minecraft:overworld run forceload add 5000 5000 5020 5020
execute in minecraft:overworld run fill 5000 299 5000 5020 299 5020 minecraft:grass_block
execute as {B} in minecraft:overworld run tp @s 5010 300 5010
effect give {B} minecraft:instant_health 1 10 true
execute as {B} run scoreboard players set @s moon.simdmg 0
execute as {B} run scoreboard players set @s moon.simdth 0
schedule function moon:test/sim_wild2 2s
""")
    fn("test/sim_wild2", f"""
execute in minecraft:overworld positioned 5016 300 5010 run function wild:spawn/lion
schedule function moon:test/sim_wild3 12s
""")
    fn("test/sim_wild3", f"""
execute as {B} store result storage moon:dbg sim.lion_dmg_x10 int 1 run scoreboard players get @s moon.simdmg
execute as {B} store result storage moon:dbg sim.lion_deaths int 1 run scoreboard players get @s moon.simdth
execute in minecraft:overworld positioned 5010 300 5010 store result storage moon:dbg sim.wild_near int 1 if entity @e[tag=wild.animal,distance=..30]
execute in minecraft:overworld as @e[tag=wild.lion,distance=0..] run kill @s
schedule function moon:test/sim_wild4 1s
""")
    fn("test/sim_wild4", """
execute in minecraft:overworld positioned 5010 300 5010 store result storage moon:dbg sim.lion_drops int 1 if entity @e[type=minecraft:item,distance=..30]
execute in minecraft:overworld positioned 5010 300 5010 as @e[type=minecraft:item,distance=..30,limit=3] run data modify storage moon:dbg sim.lion_items append from entity @s Item
""")
    fn("test/sim_end", """
function moon:test/mobs_clear
function moon:boss/test/despawn_all
function wild:test/clear
execute in moon:moon run fill 2980 149 2980 3020 149 3020 minecraft:air
execute in moon:moon run forceload remove 2980 2980 3020 3020
execute in minecraft:overworld run fill 5000 299 5000 5020 299 5020 minecraft:air
execute in minecraft:overworld run forceload remove 5000 5000 5020 5020
""")
_stage_sim(); del _stage_sim

fn("test/hy_probe", "data modify storage moon:dbg vis[-1].hy set from entity @s Pos[1]\nkill @s")
fn("test/hy_probe2", "data modify storage moon:dbg vis[-1].hy_surface set from entity @s Pos[1]\nkill @s")
def _stage_visit():
    V = "@a[name=!Beastgamerx19,name=!Farmbot,name=!FarmBot,name=!MoonTester,gamemode=!spectator]"
    fn("test/visitor_tp", f"""
# bring every online visitor (not the owner, not bots) safely into Selene Outpost's pressurised command dome
execute as {V} in moon:moon run tp @s 903 56 529 -150 0
give {V} {HELMET}
give {V} {CANISTER} 4
tellraw {V} [{{text:"[Selene radio] ",color:"dark_aqua"}},{{text:"Welcome to the Moon. You're inside Selene Outpost - the domes are pressurised. Wear the Space Helmet before you go outside, and talk to Commander Vega by the holo-table.",color:"aqua"}}]
""")
    fn("test/visitor_report", f"""
data remove storage moon:dbg vis
execute as {V} at @s run function moon:test/visitor_one
""")
    fn("test/visitor_one", """
data modify storage moon:dbg vis append value {}
data modify storage moon:dbg vis[-1].name set from entity @s CustomName
data modify storage moon:dbg vis[-1].pos set from entity @s Pos
data modify storage moon:dbg vis[-1].dim set from entity @s Dimension
data modify storage moon:dbg vis[-1].head set from entity @s equipment.head.components."minecraft:item_name".text
execute store result storage moon:dbg vis[-1].hp int 1 run data get entity @s Health
execute store result storage moon:dbg vis[-1].o2 int 1 run scoreboard players get @s moon.o2
execute store result storage moon:dbg vis[-1].env_temp int 1 run scoreboard players get @s moon.envt
execute store result storage moon:dbg vis[-1].body_heat int 1 run scoreboard players get @s moon.heat
execute store result storage moon:dbg vis[-1].story int 1 run scoreboard players get @s moon.story
execute store result storage moon:dbg vis[-1].pressurised int 1 run function moon:outpost/inside
execute store result storage moon:dbg vis[-1].exposed int 1 run function moon:exposed
execute store success storage moon:dbg vis[-1].skypred byte 1 if predicate moon:sky
execute positioned over motion_blocking summon minecraft:marker run function moon:test/hy_probe
execute positioned over world_surface summon minecraft:marker run function moon:test/hy_probe2
execute store success storage moon:dbg vis[-1].marker_near byte 1 if entity @e[type=minecraft:marker,tag=moon.outpost,distance=..62]
execute store result storage moon:dbg vis[-1].gravity double 1000 run attribute @s minecraft:gravity get
""")
_stage_visit(); del _stage_visit

def _stage_rescue():
    V = "@a[name=!Beastgamerx19,name=!Farmbot,name=!FarmBot,name=!MoonTester]"
    fn("test/rescue", f"""
# visitors: back to where they died (to collect their items) with 5 minutes of god mode
execute as {V} run function moon:test/rescue_one
""")
    fn("test/rescue_one", """
data remove storage moon:dbg r
data modify storage moon:dbg r.dim set from entity @s LastDeathLocation.dimension
execute store result storage moon:dbg r.x int 1 run data get entity @s LastDeathLocation.pos[0]
execute store result storage moon:dbg r.y int 1 run data get entity @s LastDeathLocation.pos[1]
execute store result storage moon:dbg r.z int 1 run data get entity @s LastDeathLocation.pos[2]
effect give @s minecraft:resistance 300 4 true
effect give @s minecraft:regeneration 300 2 true
effect give @s minecraft:saturation 300 0 true
effect give @s minecraft:fire_resistance 300 0 true
effect give @s minecraft:slow_falling 20 0 true
scoreboard players set @s moon.heat 0
scoreboard players set @s moon.o2 300
execute if data storage moon:dbg r.dim run function moon:test/rescue_tp with storage moon:dbg r
tellraw @s [{text:"[Selene radio] ",color:"dark_aqua"},{text:"Sorry about that - our dome sensors failed. You're back where you fell, with 5 minutes of full protection. Grab your gear.",color:"aqua"}]
""")
    fn("test/rescue_tp", "$execute in $(dim) run tp @s $(x) $(y) $(z)")
_stage_rescue(); del _stage_rescue

def _stage_sim2():
    B = "@a[name=MoonTester,limit=1]"
    V = "@a[name=!Beastgamerx19,name=!Farmbot,name=!FarmBot,name=!MoonTester]"
    fn("test/visitor_home", f"""
execute as {V} in minecraft:overworld run tp @s 712 64 352
gamemode survival {V}
effect clear {V}
tellraw {V} [{{text:"[Selene radio] ",color:"dark_aqua"}},{{text:"Back home on Earth. Come back to the Moon with a rocket when you're ready!",color:"aqua"}}]
""")
    fn("test/sim_outpost", f"""
# tester into the Habitat dome: must read pressurised, 17 C, air refilling
execute as {B} in moon:moon run tp @s 904 56 549
execute as {B} run scoreboard players set @s moon.o2 100
execute as {B} run scoreboard players set @s moon.heat -60
schedule function moon:test/sim_outpost2 12s
""")
    fn("test/sim_outpost2", f"""
execute as {B} at @s store result storage moon:dbg sim.outpost.pressurised int 1 run function moon:outpost/inside
execute as {B} at @s store result storage moon:dbg sim.outpost.exposed int 1 run function moon:exposed
execute as {B} store result storage moon:dbg sim.outpost.o2_after_12s int 1 run scoreboard players get @s moon.o2
execute as {B} store result storage moon:dbg sim.outpost.heat_after_12s int 1 run scoreboard players get @s moon.heat
execute as {B} store result storage moon:dbg sim.outpost.temp int 1 run scoreboard players get @s moon.envt
""")
_stage_sim2(); del _stage_sim2
