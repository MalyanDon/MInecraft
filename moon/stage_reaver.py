# Void Reaver: endgame Moon apex predator, built to threaten players in full Protection IV netherite.
# Its two signature attacks use the sonic_boom damage type, which ignores armour and Protection (Resistance and absorption still help).
#  - Void Rend: slash on everyone within 4 blocks (6 true damage + Wither), most seconds while you stand in its reach.
#  - Void Lance: 1 s telegraph (warden charge sound + purple sparks along the aim), then a beam along the aimed line:
#    10 true damage to everyone in it. The aim is locked at the start of the charge, so side-stepping dodges it.
#  - Enrage under 40 % HP: faster, slashes more often, lance cooldown halved.
# Spawns: rarely on the open surface at lunar night (one per area), and sometimes from Moon dens at night.
# exec()'d by build_moon.py after stage_mfg (needs stage_d's mob/<kind>/spawn and moon:mob/second).
def _stage_reaver():
    ANY = "gamemode=!creative,gamemode=!spectator"
    FILES["load"] += "scoreboard objectives add moon.rv dummy\n"
    FILES["mob/second"] += "execute as @e[type=minecraft:ravager,tag=moon.mob.reaver] at @s run function moon:reaver/brain\n"
    fn("reaver/brain", f"""
scoreboard players add @s moon.rv 1
execute store result score #h moon.rv run data get entity @s Health
execute if score #h moon.rv matches ..128 unless entity @s[tag=moon.rv_rage] run function moon:reaver/rage
execute if entity @s[tag=moon.rv_ch] run return run function moon:reaver/lance_fire
execute if entity @a[distance=..4,{ANY}] unless entity @s[tag=moon.rv_rage] if predicate {{type:"minecraft:random_chance",chance:0.5}} run function moon:reaver/rend
execute if entity @a[distance=..4,{ANY}] if entity @s[tag=moon.rv_rage] if predicate {{type:"minecraft:random_chance",chance:0.75}} run function moon:reaver/rend
execute if score @s moon.rv matches 8.. unless entity @s[tag=moon.rv_rage] if entity @a[distance=6..26,{ANY}] run function moon:reaver/lance_charge
execute if score @s moon.rv matches 4.. if entity @s[tag=moon.rv_rage] if entity @a[distance=6..26,{ANY}] run function moon:reaver/lance_charge
execute if predicate {{type:"minecraft:random_chance",chance:0.08}} run playsound minecraft:entity.warden.ambient hostile @a[distance=..40] ~ ~ ~ 1.5 0.6
""")
    fn("reaver/rend", f"""
particle minecraft:sweep_attack ~ ~1.5 ~ 1.5 0.4 1.5 0 6
particle minecraft:reverse_portal ~ ~1.5 ~ 1.5 0.6 1.5 0.2 30
playsound minecraft:entity.warden.attack_impact hostile @a[distance=..24] ~ ~ ~ 1.4 0.7
execute as @a[distance=..4,{ANY}] run effect give @s minecraft:wither 3 1
tag @s add moon.rv_self
execute as @a[distance=..4,{ANY}] run damage @s 6 minecraft:sonic_boom by @e[type=minecraft:ravager,tag=moon.rv_self,limit=1]
tag @s remove moon.rv_self
""")
    fn("reaver/rage", """
tag @s add moon.rv_rage
attribute @s minecraft:movement_speed base set 0.38
playsound minecraft:entity.warden.roar hostile @a[distance=..48] ~ ~ ~ 2 0.7
particle minecraft:sculk_soul ~ ~2 ~ 1.2 1 1.2 0.05 40
title @a[distance=..32] actionbar {text:"The Void Reaver is enraged!",color:"dark_purple",bold:true}
""")
    fn("reaver/lance_charge", f"""
scoreboard players set @s moon.rv 0
tag @s add moon.rv_ch
summon minecraft:marker ~ ~2 ~ {{Tags:["moon.rv_aim","moon.rv_new"]}}
execute as @e[type=minecraft:marker,tag=moon.rv_new,limit=1,sort=nearest] at @s run tp @s ~ ~ ~ facing entity @p[distance=..26,{ANY}] eyes
tag @e[type=minecraft:marker,tag=moon.rv_new] remove moon.rv_new
playsound minecraft:entity.warden.sonic_charge hostile @a[distance=..48] ~ ~ ~ 2 0.8
execute rotated as @e[type=minecraft:marker,tag=moon.rv_aim,limit=1,sort=nearest] positioned ~ ~2 ~ run function moon:reaver/aim_fx
""")
    fn("reaver/aim_fx", "\n".join(f"particle minecraft:dust{{color:[0.6,0.1,0.9],scale:1.6}} ^ ^ ^{d} 0.05 0.05 0.05 0 2 force" for d in range(2, 26, 2)))
    fn("reaver/lance_fire", """
tag @s remove moon.rv_ch
playsound minecraft:entity.warden.sonic_boom hostile @a[distance=..48] ~ ~ ~ 2 0.7
scoreboard players set #rvs moon.rv 0
tag @s add moon.rv_self
execute rotated as @e[type=minecraft:marker,tag=moon.rv_aim,limit=1,sort=nearest] positioned ~ ~2 ~ run function moon:reaver/beam
tag @a remove moon.rv_hit
tag @s remove moon.rv_self
kill @e[type=minecraft:marker,tag=moon.rv_aim,limit=1,sort=nearest]
""")
    fn("reaver/beam", f"""
execute if score #rvs moon.rv matches 1.. run particle minecraft:sonic_boom ~ ~ ~ 0 0 0 0 1 force
execute as @a[distance=..1.7,{ANY},tag=!moon.rv_hit] run damage @s 10 minecraft:sonic_boom by @e[type=minecraft:ravager,tag=moon.rv_self,limit=1]
tag @a[distance=..1.7,{ANY}] add moon.rv_hit
scoreboard players add #rvs moon.rv 2
execute if score #rvs moon.rv matches ..26 positioned ^ ^ ^2 if block ~ ~ ~ #minecraft:replaceable run function moon:reaver/beam
""")
    # spawning: rare at lunar night on the open surface, at most one per area; dens at night sometimes produce one
    FILES["mob/nat_surface"] = FILES["mob/nat_surface"].replace(
        "# night: mite swarms",
        "execute if score #day moon matches 0 unless entity @e[type=minecraft:ravager,tag=moon.mob.reaver,distance=..150] if predicate {type:\"minecraft:random_chance\",chance:0.006} run return run function moon:mob/try_surface {kind:\"reaver\"}\n# night: mite swarms", 1)
    FILES["den/pop"] = FILES["den/pop"].replace(
        "execute if score #r moon.d matches 1..40 run return run function moon:mob/mite_swarm/spawn",
        "execute if score #r moon.d matches 96..100 unless entity @e[type=minecraft:ravager,tag=moon.mob.reaver,distance=..150] run return run function moon:mob/reaver/spawn\n"
        "execute if score #r moon.d matches 1..40 run return run function moon:mob/mite_swarm/spawn", 1)
    # cleanup: a despawned/dead reaver leaves no aim marker behind
    FILES["mob/second"] += "execute as @e[type=minecraft:marker,tag=moon.rv_aim] at @s unless entity @e[type=minecraft:ravager,tag=moon.mob.reaver,distance=..4] run kill @s\n"
    # heavy and grounded: barely any knockback (in low gravity a normal ravager hit launches players out of the arena)
    FILES["mob/reaver/spawn"] = FILES["mob/reaver/spawn"].replace('{id:"minecraft:movement_speed",base:0.31d}]',
        '{id:"minecraft:movement_speed",base:0.31d},{id:"minecraft:attack_knockback",base:0.2d},{id:"minecraft:knockback_resistance",base:1.0d}]', 1)
    # Beast SMP mod is on the server: natural Reavers are now the real GeckoLib creature (abilities live in Java).
    # The block-display version stays available as mob/reaver/spawn_dp.
    FILES["mob/reaver/spawn_dp"] = FILES["mob/reaver/spawn"]
    FILES["mob/reaver/spawn"] = 'summon beastsmp:void_reaver ~ ~ ~ {Tags:["moon.mob","moon.mob.reaver"],CustomName:{text:"Void Reaver",color:"dark_purple"}}\n'
    for k in ("mob/nat_surface", "den/pop"):
        FILES[k] = FILES[k].replace("@e[type=minecraft:ravager,tag=moon.mob.reaver,distance=..150]", "@e[tag=moon.mob.reaver,distance=..150]")
    fn("test/summon_reaver", "execute positioned ^ ^ ^10 run function moon:mob/reaver/spawn")

    # ---------------- live showcase: bring a player (Shini) safely in front of a Void Reaver, then back where they were
    S = "@a[name=Shini,limit=1]"
    fn("test/show_reaver", f"""
execute unless entity {S} run return run data modify storage moon:dbg show.err set value "Shini not online"
data remove storage moon:dbg show
execute as {S} store result storage moon:dbg show.home.x double 1 run data get entity @s Pos[0]
execute as {S} store result storage moon:dbg show.home.y double 1 run data get entity @s Pos[1]
execute as {S} store result storage moon:dbg show.home.z double 1 run data get entity @s Pos[2]
execute as {S} run data modify storage moon:dbg show.home.dim set from entity @s Dimension
execute in moon:moon run forceload add 2960 2960 3040 3040
execute in moon:moon run fill 2966 149 2966 3034 149 3034 minecraft:andesite
execute in moon:moon run fill 2967 150 2967 3033 160 2999 minecraft:air
execute in moon:moon run fill 2967 150 3000 3033 160 3033 minecraft:air
execute in moon:moon run fill 2966 150 2966 3034 154 2966 minecraft:glass
execute in moon:moon run fill 2966 150 3034 3034 154 3034 minecraft:glass
execute in moon:moon run fill 2966 150 2966 2966 154 3034 minecraft:glass
execute in moon:moon run fill 3034 150 2966 3034 154 3034 minecraft:glass
execute as {S} in moon:moon run tp @s 3000 150 2985 0 0
effect give {S} minecraft:resistance 300 3 true
effect give {S} minecraft:regeneration 300 1 true
effect give {S} minecraft:fire_resistance 300 0 true
effect give {S} minecraft:saturation 300 0 true
effect give {S} minecraft:night_vision 300 0 true
scoreboard players set #show moon.rv 300
schedule function moon:test/show_keep 1s
schedule function moon:test/show_spawn 3s
tellraw {S} [{{text:"[Selene radio] ",color:"dark_aqua"}},{{text:"Test arena: a Void Reaver is coming. You are shielded (Resistance IV, regeneration, air + heat handled) for 5 minutes, then you go back exactly where you were. Watch for its purple aim line - side-step the lance!",color:"aqua"}}]
""")
    # wait up to 30 min for Shini to (re)join, warn him, then start the showcase 15 s later
    fn("test/show_wait", """
scoreboard players set #showw moon.rv 1800
schedule function moon:test/show_wait_tick 1s
""")
    fn("test/show_wait_tick", f"""
scoreboard players remove #showw moon.rv 1
execute if score #showw moon.rv matches ..0 run return 0
execute unless entity {S} run return run schedule function moon:test/show_wait_tick 1s
tellraw {S} [{{text:"[Selene radio] ",color:"dark_aqua"}},{{text:"Beast set up a Void Reaver test for you. In 15 seconds you'll be taken to the Moon test arena - shielded - and brought back here after 5 minutes.",color:"aqua"}}]
data modify storage moon:dbg show_wait.started set value 1b
schedule function moon:test/show_reaver 15s
""")
    fn("test/show_spawn", """
execute in moon:moon positioned 3000 151 3002 run function moon:mob/reaver/spawn
execute in moon:moon run playsound minecraft:entity.warden.emerge hostile @a[x=3000,y=150,z=3000,distance=..60] 3000 151 3002 2 0.7
""")
    fn("test/show_keep", f"""
execute if score #show moon.rv matches ..0 run return run function moon:test/show_end
scoreboard players remove #show moon.rv 1
execute as {S} run scoreboard players set @s moon.heat 0
execute as {S} run scoreboard players set @s moon.o2 300
schedule function moon:test/show_keep 1s
""")
    fn("test/show_end", f"""
scoreboard players set #show moon.rv 0
schedule clear moon:test/show_keep
execute in moon:moon as @e[type=minecraft:ravager,tag=moon.mob.reaver,x=2960,y=120,z=2960,dx=80,dy=60,dz=80] run function moon:mob/despawn
execute as {S} if dimension moon:moon if entity @s[x=2960,y=120,z=2960,dx=80,dy=60,dz=80] run function moon:test/show_home with storage moon:dbg show.home
effect clear {S} minecraft:resistance
effect clear {S} minecraft:night_vision
execute in moon:moon run forceload remove 2960 2960 3040 3040
data modify storage moon:dbg show.ended set value 1b
""")
    fn("test/show_home_now", f"""
execute as {S} run function moon:test/show_home with storage moon:dbg show.home
effect clear {S} minecraft:resistance
effect clear {S} minecraft:night_vision
""")
    fn("test/show_home", "$execute in $(dim) run tp @s $(x) $(y) $(z)\ntellraw @s {text:\"[Selene radio] Test over - you are back where you were.\",color:\"aqua\"}")
    fn("test/show_status", f"""
execute store result storage moon:dbg show.left_s int 1 run scoreboard players get #show moon.rv
execute store result storage moon:dbg show.reavers int 1 if entity @e[type=minecraft:ravager,tag=moon.mob.reaver]
execute as @e[type=minecraft:ravager,tag=moon.mob.reaver,limit=1] store result storage moon:dbg show.reaver_hp float 1 run data get entity @s Health
execute as @e[type=minecraft:ravager,tag=moon.mob.reaver,limit=1] run data modify storage moon:dbg show.reaver_pos set from entity @s Pos
execute as {S} store result storage moon:dbg show.shini_hp float 1 run data get entity @s Health
execute as {S} run data modify storage moon:dbg show.shini_pos set from entity @s Pos
execute as {S} run data modify storage moon:dbg show.shini_dim set from entity @s Dimension
""")

    # ---------------- bring "Amos" back to the Overworld when he is (or comes) online: to his bed/respawn point, else the hub
    fn("test/amos_home", """
scoreboard players set #amos moon.rv 3600
schedule function moon:test/amos_tick 1s
""")
    fn("test/amos_tick", """
scoreboard players remove #amos moon.rv 1
execute if score #amos moon.rv matches ..0 run return 0
execute unless entity @a[name=Amos] run return run schedule function moon:test/amos_tick 1s
execute as @a[name=Amos,limit=1] run function moon:test/amos_go
""")
    fn("test/amos_go", """
data remove storage moon:dbg amos
data modify storage moon:dbg amos.from set from entity @s Dimension
data modify storage moon:dbg amos.respawn set from entity @s respawn
execute store result storage moon:dbg amos.r.x int 1 run data get entity @s respawn.pos[0]
execute store result storage moon:dbg amos.r.y int 1 run data get entity @s respawn.pos[1]
execute store result storage moon:dbg amos.r.z int 1 run data get entity @s respawn.pos[2]
data modify storage moon:dbg amos.r.dim set from entity @s respawn.dimension
execute if data storage moon:dbg amos.respawn if data storage moon:dbg amos.r{dim:"minecraft:overworld"} run return run function moon:test/amos_tp with storage moon:dbg amos.r
execute in minecraft:overworld run tp @s 712 64 352
data modify storage moon:dbg amos.done set value "hub"
""")
    fn("test/amos_tp", "$execute in minecraft:overworld run tp @s $(x) $(y) $(z)\ndata modify storage moon:dbg amos.done set value \"bed\"\ntellraw @s {text:\"[Selene radio] Back on Earth.\",color:\"aqua\"}")
def _beast_tp():
    fn("test/beast_moon", """
# owner request: send BeastGamerX19 to the Moon (Selene Outpost plaza), safe ground found by spreadplayers
execute unless entity @a[name=BeastGamerX19,limit=1] run return run data modify storage moon:dbg beast_tp set value "not online"
effect give @a[name=BeastGamerX19,limit=1] minecraft:slow_falling 10 0 true
execute in moon:moon run spreadplayers 900 520 0 6 false @a[name=BeastGamerX19,limit=1]
execute as @a[name=BeastGamerX19,limit=1] run data modify storage moon:dbg beast_tp set from entity @s Pos
execute as @a[name=BeastGamerX19,limit=1] run data modify storage moon:dbg beast_dim set from entity @s Dimension
""")
    fn("test/beast_reaver", """
# owner request: a Void Reaver 8 blocks in front of BeastGamerX19 (on the ground)
execute unless entity @a[name=BeastGamerX19,limit=1] run return run data modify storage moon:dbg beast_rv set value "not online"
execute as @a[name=BeastGamerX19,limit=1] at @s rotated ~ 0 positioned ^ ^ ^8 positioned over motion_blocking_no_leaves run summon beastsmp:void_reaver ~ ~ ~ {Tags:["moon.mob","moon.mob.reaver"]}
execute as @a[name=BeastGamerX19,limit=1] at @s store result storage moon:dbg beast_rv int 1 if entity @e[type=beastsmp:void_reaver,distance=..14]
""")
_beast_tp(); del _beast_tp
_stage_reaver(); del _stage_reaver
