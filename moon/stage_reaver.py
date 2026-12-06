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
    fn("test/summon_reaver", "execute positioned ^ ^ ^10 run function moon:mob/reaver/spawn")
_stage_reaver(); del _stage_reaver
