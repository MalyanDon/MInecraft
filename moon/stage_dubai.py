# ======================================================================  DUBAI: a flat desert world tall enough for a 1:1 Burj Khalifa
# Build height -64 .. 1023 (vanilla overworld stops at 320). /trigger dubai = go there; again = back to where you were.
def _stage_dubai():
    ow = vanilla("dimension_type/overworld.json")
    ow.update({"min_y": -64, "height": 1088, "logical_height": 1088})
    jdump("dubai/dimension_type/dubai.json", ow)
    jdump("dubai/dimension/dubai.json", {"type": "dubai:dubai", "generator": {"type": "minecraft:flat", "settings": {
        "biome": "minecraft:desert", "lakes": False, "features": False, "structure_overrides": [],
        "layers": [{"block": "minecraft:bedrock", "height": 1}, {"block": "minecraft:sandstone", "height": 59},
                   {"block": "minecraft:sand", "height": 4}]}}})
    jdump("minecraft/tags/function/load.json", {"values": ["moon:load", "moon:dubai/load"]})
    jdump("minecraft/tags/function/tick.json", {"values": ["moon:tick", "moon:dubai/tick"]})
    fn("dubai/load", """
scoreboard objectives add dubai trigger
scoreboard objectives add dubai.x dummy
scoreboard objectives add dubai.y dummy
scoreboard objectives add dubai.z dummy
scoreboard objectives add dubai.d dummy
""")
    fn("dubai/tick", """
scoreboard players enable @a dubai
execute as @a[scores={dubai=1..}] at @s run function moon:dubai/use
""")
    fn("dubai/use", """
scoreboard players set @s dubai 0
execute if dimension dubai:dubai run return run function moon:dubai/leave
# remember where you came from
execute store result score @s dubai.x run data get entity @s Pos[0]
execute store result score @s dubai.y run data get entity @s Pos[1]
execute store result score @s dubai.z run data get entity @s Pos[2]
scoreboard players set @s dubai.d 0
execute if dimension minecraft:the_nether run scoreboard players set @s dubai.d 1
execute if dimension minecraft:the_end run scoreboard players set @s dubai.d 2
execute if dimension moon:moon run scoreboard players set @s dubai.d 3
effect give @s minecraft:resistance 5 4 true
execute in dubai:dubai run tp @s 0.5 0 -100.5 0 0
tellraw @s [{"text":"Welcome to Dubai. ","color":"gold"},{"text":"Build height up to y=1023. Place the Burj Khalifa schematic with its corner at -110 0 -110 so the tower stands at 0 0. /trigger dubai again to go back.","color":"gray"}]
""")
    fn("dubai/leave", """
execute store result storage moon:dubai r.x int 1 run scoreboard players get @s dubai.x
execute store result storage moon:dubai r.y int 1 run scoreboard players get @s dubai.y
execute store result storage moon:dubai r.z int 1 run scoreboard players get @s dubai.z
data modify storage moon:dubai r.d set value "minecraft:overworld"
execute if score @s dubai.d matches 1 run data modify storage moon:dubai r.d set value "minecraft:the_nether"
execute if score @s dubai.d matches 2 run data modify storage moon:dubai r.d set value "minecraft:the_end"
execute if score @s dubai.d matches 3 run data modify storage moon:dubai r.d set value "moon:moon"
execute unless score @s dubai.x = @s dubai.x run return run execute in minecraft:overworld run tp @s 712 64 352
effect give @s minecraft:resistance 5 4 true
function moon:dubai/back with storage moon:dubai r
""")
    fn("dubai/back", "$execute in $(d) run tp @s $(x) $(y) $(z)")
    fn("test/beast_dubai", """
# owner: go to Dubai
execute as @a[name=BeastGamerX19,limit=1] at @s run function moon:dubai/use
""")
_stage_dubai(); del _stage_dubai
