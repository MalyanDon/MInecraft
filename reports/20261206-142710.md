# Stormtalon server report
time: 2026-12-06 14:23:01 UTC  (19:53 IST)
## Installed Moon v50 (sha1 a741398c0547154713a050aca21ddda8b1c553e1), previous one backed up as Moon_Datapack-20261206-142305.zip
```
Traceback (most recent call last):
  File "/usr/local/bin/mcrcon", line 86, in <module>
    sys.exit(main(sys.argv))
             ^^^^^^^^^^^^^^
  File "/usr/local/bin/mcrcon", line 75, in main
    _, out = rcon_packet(sock, 2, 2, cmd)
             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/usr/local/bin/mcrcon", line 18, in rcon_packet
    raw_len = sock.recv(4)
              ^^^^^^^^^^^^
TimeoutError: timed out
```
### log after /reload
```
[14:23:05] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[14:23:05] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[14:23:05] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Multi-version packs cannot support minimum version of less than 15, since this will leave versions in range unable to load pack.
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
```
## Installed Wild v11 (sha1 9a9c8b959bd147e33d9416e5b5ba87fe9e081a94)
```
Traceback (most recent call last):
  File "/usr/local/bin/mcrcon", line 86, in <module>
    sys.exit(main(sys.argv))
             ^^^^^^^^^^^^^^
  File "/usr/local/bin/mcrcon", line 75, in main
    _, out = rcon_packet(sock, 2, 2, cmd)
             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/usr/local/bin/mcrcon", line 18, in rcon_packet
    raw_len = sock.recv(4)
              ^^^^^^^^^^^^
TimeoutError: timed out
```
### log after /reload
```
[14:23:23] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[14:23:23] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[14:23:23] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Multi-version packs cannot support minimum version of less than 15, since this will leave versions in range unable to load pack.
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
```
## Blueprints rebuilt from designs/
```
Blueprints: 38 design(s)
  [725791] Carpet Duper: 21x10x40, 2492 blocks, 1843 ghosts  (Carpet_Duper.litematic)
  [473913] Concrete Converter: 14x29x22, 456 blocks, 332 ghosts  (Concrete_Converter.litematic)
  [12225] Concrete Converter Compact 90k: 6x8x8, 194 blocks, 140 ghosts  (Concrete_Converter_Compact_90k.litematic)
  [611850] Digital Clock Giant: 47x19x31, 5548 blocks, 4188 ghosts  (Digital_Clock_Giant.litematic)
  [336705] Dorm Room Interior: 15x6x8, 473 blocks, 119 ghosts  (Dorm_Room_Interior.litematic)
  [381753] Enderman XP Farm: 39x52x39, 3453 blocks, 2020 ghosts  (Enderman_XP_Farm.litematic)
  [862445] Example House: 9x6x6, 163 blocks, 66 ghosts  (Example_House.litematic)
  [279250] Gold Farm Overworld Part: 18x61x17, 1440 blocks, 1295 ghosts  (Gold_Farm_Overworld_Part.litematic)
  [495885] Gold Farm Simple: 25x128x27, 3681 blocks, 956 ghosts  (Gold_Farm_Simple.litematic)
  [653288] Gunpowder Farm: 31x16x32, 1852 blocks, 1335 ghosts  (Gunpowder_Farm.litematic)
  [604113] Highway Section: 19x3x18, 725 blocks, 117 ghosts  (Highway_Section.litematic)
  [222613] Hoglin Farm: 26x128x23, 1079 blocks, 707 ghosts  (Hoglin_Farm.litematic)
  [218188] Iron Farm Portal: 29x42x35, 1927 blocks, 961 ghosts  (Iron_Farm_Portal.litematic)
  [741675] Iron Farm Simple: 21x11x8, 272 blocks, 236 ghosts  (Iron_Farm_Simple.litematic)
  [506771] Magma Cube Farm Overworld: 23x17x14, 1614 blocks, 1121 ghosts  (Magma_Cube_Farm_Overworld.litematic)
  [539762] Medieval House: 39x22x39, 6691 blocks, 4413 ghosts  (Medieval_House.schem)
  [274839] Minecart Loader: 4x3x4, 25 blocks, 21 ghosts  (Minecart_Loader.litematic)
  [660738] Mob Farm Tower: 35x37x35, 3939 blocks, 2725 ghosts  (Mob_Farm_Tower.litematic)
  [62200] Moon Rocket: 7x17x6, 166 blocks, 133 ghosts  (Moon_Rocket.nbt)
  [570479] Office Building: 15x26x37, 6097 blocks, 1915 ghosts  (Office_Building.litematic)
  [213976] Railway 128 Blocks: 128x2x7, 1360 blocks, 784 ghosts  (Railway_128_Blocks.litematic)
  [665587] Redstone 16bit Adder DD16bCCA: 14x26x32, 2894 blocks, 2269 ghosts  (Redstone_16bit_Adder_DD16bCCA.schem)
  [327038] Redstone Clock 1: 10x8x8, 249 blocks, 201 ghosts  (Redstone_Clock_1.litematic)
  [125823] Redstone Clock 2: 10x8x9, 300 blocks, 235 ghosts  (Redstone_Clock_2.litematic)
  [378399] Redstone Clock 3: 9x8x9, 295 blocks, 230 ghosts  (Redstone_Clock_3.litematic)
  [573084] Redstone Clock 4: 9x8x8, 293 blocks, 227 ghosts  (Redstone_Clock_4.litematic)
  [189454] Sand Duper: 9x8x6, 145 blocks, 54 ghosts  (Sand_Duper.litematic)
  [207283] Sand Duper Compact: 9x6x9, 223 blocks, 194 ghosts  (Sand_Duper_Compact.litematic)
  [577001] Trading Hall: 24x6x10, 285 blocks, 228 ghosts  (Trading_Hall.litematic)
  [76436] Trading Hall Zombie Discounts: 24x8x10, 345 blocks, 278 ghosts  (Trading_Hall_Zombie_Discounts.litematic)
  [260605] Train Car: 6x6x7, 141 blocks, 91 ghosts  (Train_Car.litematic)
  [375442] Tree Farm Compact: 18x20x13, 756 blocks, 572 ghosts  (Tree_Farm_Compact.litematic)
  [730906] Tree Farm Versatile: 16x52x13, 1170 blocks, 542 ghosts  (Tree_Farm_Versatile.litematic)
  [161152] Villager Breeder: 13x10x23, 557 blocks, 557 ghosts  (Villager_Breeder.litematic)
  [296677] Villager Crop Farm: 25x8x11, 766 blocks, 766 ghosts  (Villager_Crop_Farm.litematic)
  [197079] Witch Farm: 19x14x13, 652 blocks, 508 ghosts  (Witch_Farm.litematic)
  [252104] Wither Skeleton Farm Nether: 31x23x48, 9267 blocks, 5224 ghosts  (Wither_Skeleton_Farm_Nether.litematic)
  [435498] Wither Skeleton Farm Overworld: 18x31x21, 902 blocks, 818 ghosts  (Wither_Skeleton_Farm_Overworld.litematic)
```
Traceback (most recent call last):
  File "/usr/local/bin/mcrcon", line 86, in <module>
    sys.exit(main(sys.argv))
             ^^^^^^^^^^^^^^
  File "/usr/local/bin/mcrcon", line 75, in main
    _, out = rcon_packet(sock, 2, 2, cmd)
             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/usr/local/bin/mcrcon", line 18, in rcon_packet
    raw_len = sock.recv(4)
              ^^^^^^^^^^^^
TimeoutError: timed out
### log after /reload
```
[14:23:48] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[14:23:48] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[14:23:48] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Multi-version packs cannot support minimum version of less than 15, since this will leave versions in range unable to load pack.
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[14:23:50] [Worker-Main-7/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/stairs.mcfunction, ignoring
[14:23:50] [Worker-Main-7/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/slab.mcfunction, ignoring
[14:23:50] [Worker-Main-7/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/click_effects.mcfunction, ignoring
[14:23:50] [Worker-Main-7/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/both.mcfunction, ignoring
[14:23:50] [Worker-Main-7/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/enable/global_sitting.mcfunction, ignoring
[14:23:50] [Worker-Main-7/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/enable/block_sitting.mcfunction, ignoring
[14:23:50] [Worker-Main-7/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/disable/global_sitting.mcfunction, ignoring
[14:23:50] [Worker-Main-7/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/disable/block_sitting.mcfunction, ignoring
```
## Commands from requests/commands.txt
(waited 15 s)
> list
```
There are 2 of a max of 10 players online: [AFK] Farmbot, Shini
```
> function moon:test/qa_reaver_rig
```
Running function moon:test/qa_reaver_rig
```
(waited 7 s)
> data get storage moon:dbg qa.rr
```
Storage moon:dbg has the following contents: {parts: 0, done: 1b, bases: 0}
```
> player MoonTester spawn at 3000 150 3000 facing 0 0 in moon:moon in survival
```

```
(waited 5 s)
> function moon:test/qa_wild
```
Running function moon:test/qa_wild
```
(waited 125 s)
> data get storage moon:dbg qa.wild
```
Storage moon:dbg has the following contents: {lion: {item: {id: "minecraft:rabbit_hide", count: 1, components: {"minecraft:item_model": "minecraft:leather", "minecraft:custom_data": {wild: {lion_pelt: 1b}}, "minecraft:lore": [{italic: 0b, color: "gray", text: "Golden fur from the savanna."}], "minecraft:item_name": {color: "gold", text: "Lion Pelt"}}}, alive: 1, deaths: 0, drops: 2, dmg_x10: 27}, crocodile: {item: {id: "minecraft:turtle_scute", count: 2, components: {"minecraft:lore": [{italic: 0b, color: "gray", text: "Armoured hide. Four make swamp boots."}], "minecraft:item_name": {color: "dark_green", text: "Crocodile Scute"}, "minecraft:custom_data": {wild: {croc_scute: 1b}}}}, alive: 1, deaths: 0, drops: 2, dmg_x10: 62}, rhino: {item: {id: "minecraft:bone", count: 1, components: {"minecraft:item_model": "minecraft:goat_horn", "minecraft:custom_data": {wild: {rhino_horn: 1b}}, "minecraft:lore": [{italic: 0b, color: "gray", text: "Tip it on a spear."}], "minecraft:item_name": {color: "white", text: "Rhino Horn"}}}, alive: 1, deaths: 0, drops: 2, dmg_x10: 41}, hippo: {item: {id: "minecraft:bone", count: 1, components: {"minecraft:item_model": "minecraft:goat_horn", "minecraft:custom_data": {wild: {hippo_tusk: 1b}}, "minecraft:lore": [{italic: 0b, color: "gray", text: "Ivory-white and very heavy."}], "minecraft:item_name": {color: "white", text: "Hippo Tusk"}}}, alive: 1, deaths: 0, drops: 2, dmg_x10: 37}, tiger: {item: {id: "minecraft:rabbit_hide", count: 1, components: {"minecraft:item_model": "minecraft:leather", "minecraft:custom_data": {wild: {tiger_pelt: 1b}}, "minecraft:lore": [{italic: 0b, color: "gray", text: "Striped fur from the jungle."}], "minecraft:item_name": {color: "gold", text: "Tiger Pelt"}}}, alive: 1, deaths: 0, drops: 2, dmg_x10: 44}, lioness: {item: {id: "minecraft:mutton", count: 3, components: {"minecraft:item_name": "Lion Shank"}}, alive: 1, deaths: 0, drops: 1, dmg_x10: 31}, gorilla: {item: {id: "minecraft:rabbit_hide", count: 1, components: {"minecraft:item_model": "minecraft:gray_dye", "minecraft:custom_data": {wild: {silverback_fur: 1b}}, "minecraft:lore": [{italic: 0b, color: "gray", text: "From the jungle's king."}], "minecraft:item_name": {color: "gray", text: "Silverback Fur"}}}, alive: 1, deaths: 0, drops: 1, dmg_x10: 11}, shark: {item: {id: "minecraft:ghast_tear", count: 4, components: {"minecraft:lore": [{italic: 0b, color: "gray", text: "Serrated. Three of these make a fine blade."}], "minecraft:item_name": {color: "white", text: "Shark Tooth"}, "minecraft:custom_data": {wild: {shark_tooth: 1b}}}}, alive: 1, deaths: 0, drops: 2, dmg_x10: 48}, grizzly: {item: {id: "minecraft:flint", count: 2, components: {"minecraft:item_model": "minecraft:bone", "minecraft:custom_data": {wild: {bear_claw: 1b}}, "minecraft:lore": [{italic: 0b, color: "gray", text: "As long as your hand."}], "minecraft:item_name": {color: "white", text: "Grizzly Claw"}}}, alive: 1, deaths: 0, drops: 2, dmg_x10: 8}, scorpion: {item: {id: "minecraft:flint", count: 1, components: {"minecraft:item_model": "minecraft:arrow", "minecraft:custom_data": {wild: {scorpion_stinger: 1b}}, "minecraft:lore": [{italic: 0b, color: "gray", text: "Handle with care."}], "minecraft:item_name": {color: "gold", text: "Scorpion Stinger"}}}, alive: 1, deaths: 0, drops: 1, dmg_x10: 33}, cobra: {item: {id: "minecraft:spider_eye", count: 1, components: {"minecraft:item_model": "minecraft:prismarine_shard", "minecraft:custom_data": {wild: {cobra_fang: 1b}}, "minecraft:lore": [{italic: 0b, color: "gray", text: "Still drips venom."}], "minecraft:item_name": {color: "dark_green", text: "Cobra Fang"}}}, alive: 1, deaths: 0, drops: 2, dmg_x10: 20}, kraken: {alive: 1, deaths: 0, drops: 0, dmg_x10: 22}}
```
> function moon:test/qa_croc
```
Running function moon:test/qa_croc
```
(waited 25 s)
> data get storage moon:dbg qa.croc
```
Storage moon:dbg has the following contents: {bot_deaths: 0, hp_start: 50.0f, hitboxes: 1, done: 1b, hits: 31, hitboxes_left: 1, hp_now: 43.0f, killed: 0b}
```
> function moon:test/qa_bot_home
```
Running function moon:test/qa_bot_home
```
(waited 2 s)
> player MoonTester kill
```

```
### log lines during these commands
```
Interaction['Interaction'/40052, l='ServerLevel[world]', x=5021.27, y=296.75, z=5025.50]: Failed to decode value '{player:[I;-2062980551,943143027,-2057370103,-816598857]}' from field 'attack': No key timestamp in MapLike[{player:[I;-2062980551,943143027,-2057370103,-816598857]}]
[14:26:46] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
Interaction['Interaction'/40052, l='ServerLevel[world]', x=5021.27, y=296.75, z=5025.50]: Failed to decode value '{timestamp:1L}' from field 'attack': No key player in MapLike[{timestamp:1L}]
[14:26:46] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
Interaction['Interaction'/40052, l='ServerLevel[world]', x=5021.27, y=297.66, z=5025.50]: Failed to decode value '{player:[I;-2062980551,943143027,-2057370103,-816598857]}' from field 'attack': No key timestamp in MapLike[{player:[I;-2062980551,943143027,-2057370103,-816598857]}]
[14:26:46] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
Interaction['Interaction'/40052, l='ServerLevel[world]', x=5021.27, y=297.66, z=5025.50]: Failed to decode value '{timestamp:1L}' from field 'attack': No key player in MapLike[{timestamp:1L}]
[14:26:47] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
Interaction['Interaction'/40052, l='ServerLevel[world]', x=5021.27, y=297.17, z=5025.50]: Failed to decode value '{player:[I;-2062980551,943143027,-2057370103,-816598857]}' from field 'attack': No key timestamp in MapLike[{player:[I;-2062980551,943143027,-2057370103,-816598857]}]
[14:26:47] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
Interaction['Interaction'/40052, l='ServerLevel[world]', x=5021.27, y=297.17, z=5025.50]: Failed to decode value '{timestamp:1L}' from field 'attack': No key player in MapLike[{timestamp:1L}]
[14:26:47] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
Interaction['Interaction'/40052, l='ServerLevel[world]', x=5021.27, y=296.54, z=5025.50]: Failed to decode value '{player:[I;-2062980551,943143027,-2057370103,-816598857]}' from field 'attack': No key timestamp in MapLike[{player:[I;-2062980551,943143027,-2057370103,-816598857]}]
[14:26:47] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
Interaction['Interaction'/40052, l='ServerLevel[world]', x=5021.27, y=296.54, z=5025.50]: Failed to decode value '{timestamp:1L}' from field 'attack': No key player in MapLike[{timestamp:1L}]
[14:26:48] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
Interaction['Interaction'/40052, l='ServerLevel[world]', x=5021.27, y=296.85, z=5025.50]: Failed to decode value '{player:[I;-2062980551,943143027,-2057370103,-816598857]}' from field 'attack': No key timestamp in MapLike[{player:[I;-2062980551,943143027,-2057370103,-816598857]}]
[14:26:48] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
Interaction['Interaction'/40052, l='ServerLevel[world]', x=5021.27, y=296.85, z=5025.50]: Failed to decode value '{timestamp:1L}' from field 'attack': No key player in MapLike[{timestamp:1L}]
[14:26:48] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
Interaction['Interaction'/40052, l='ServerLevel[world]', x=5021.27, y=297.74, z=5025.50]: Failed to decode value '{player:[I;-2062980551,943143027,-2057370103,-816598857]}' from field 'attack': No key timestamp in MapLike[{player:[I;-2062980551,943143027,-2057370103,-816598857]}]
[14:26:48] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
Interaction['Interaction'/40052, l='ServerLevel[world]', x=5021.27, y=297.74, z=5025.50]: Failed to decode value '{timestamp:1L}' from field 'attack': No key player in MapLike[{timestamp:1L}]
[14:26:49] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
Interaction['Interaction'/40052, l='ServerLevel[world]', x=5021.27, y=297.25, z=5025.50]: Failed to decode value '{player:[I;-2062980551,943143027,-2057370103,-816598857]}' from field 'attack': No key timestamp in MapLike[{player:[I;-2062980551,943143027,-2057370103,-816598857]}]
[14:26:49] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
Interaction['Interaction'/40052, l='ServerLevel[world]', x=5021.27, y=297.25, z=5025.50]: Failed to decode value '{timestamp:1L}' from field 'attack': No key player in MapLike[{timestamp:1L}]
[14:26:49] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
Interaction['Interaction'/40052, l='ServerLevel[world]', x=5021.29, y=296.62, z=5025.42]: Failed to decode value '{player:[I;-2062980551,943143027,-2057370103,-816598857]}' from field 'attack': No key timestamp in MapLike[{player:[I;-2062980551,943143027,-2057370103,-816598857]}]
[14:26:49] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
Interaction['Interaction'/40052, l='ServerLevel[world]', x=5021.29, y=296.62, z=5025.42]: Failed to decode value '{timestamp:1L}' from field 'attack': No key player in MapLike[{timestamp:1L}]
[14:26:50] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
Interaction['Interaction'/40052, l='ServerLevel[world]', x=5021.66, y=295.97, z=5024.65]: Failed to decode value '{player:[I;-2062980551,943143027,-2057370103,-816598857]}' from field 'attack': No key timestamp in MapLike[{player:[I;-2062980551,943143027,-2057370103,-816598857]}]
[14:26:50] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
Interaction['Interaction'/40052, l='ServerLevel[world]', x=5021.66, y=295.97, z=5024.65]: Failed to decode value '{timestamp:1L}' from field 'attack': No key player in MapLike[{timestamp:1L}]
[14:26:50] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
Interaction['Interaction'/40052, l='ServerLevel[world]', x=5022.10, y=295.90, z=5023.54]: Failed to decode value '{player:[I;-2062980551,943143027,-2057370103,-816598857]}' from field 'attack': No key timestamp in MapLike[{player:[I;-2062980551,943143027,-2057370103,-816598857]}]
[14:26:50] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
Interaction['Interaction'/40052, l='ServerLevel[world]', x=5022.10, y=295.90, z=5023.54]: Failed to decode value '{timestamp:1L}' from field 'attack': No key player in MapLike[{timestamp:1L}]
[14:26:51] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
Interaction['Interaction'/40052, l='ServerLevel[world]', x=5021.21, y=298.07, z=5023.75]: Failed to decode value '{player:[I;-2062980551,943143027,-2057370103,-816598857]}' from field 'attack': No key timestamp in MapLike[{player:[I;-2062980551,943143027,-2057370103,-816598857]}]
[14:26:51] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
Interaction['Interaction'/40052, l='ServerLevel[world]', x=5021.21, y=298.07, z=5023.75]: Failed to decode value '{timestamp:1L}' from field 'attack': No key player in MapLike[{timestamp:1L}]
[14:26:51] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
Interaction['Interaction'/40052, l='ServerLevel[world]', x=5021.21, y=297.90, z=5023.68]: Failed to decode value '{player:[I;-2062980551,943143027,-2057370103,-816598857]}' from field 'attack': No key timestamp in MapLike[{player:[I;-2062980551,943143027,-2057370103,-816598857]}]
[14:26:51] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
Interaction['Interaction'/40052, l='ServerLevel[world]', x=5021.21, y=297.90, z=5023.68]: Failed to decode value '{timestamp:1L}' from field 'attack': No key player in MapLike[{timestamp:1L}]
[14:26:52] [Server thread/INFO]: Player Shini standing on air - force-sending blocks below
[14:26:52] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
Interaction['Interaction'/40052, l='ServerLevel[world]', x=5021.21, y=297.90, z=5023.68]: Failed to decode value '{player:[I;-2062980551,943143027,-2057370103,-816598857]}' from field 'attack': No key timestamp in MapLike[{player:[I;-2062980551,943143027,-2057370103,-816598857]}]
[14:26:52] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
Interaction['Interaction'/40052, l='ServerLevel[world]', x=5021.21, y=297.90, z=5023.68]: Failed to decode value '{timestamp:1L}' from field 'attack': No key player in MapLike[{timestamp:1L}]
[14:26:52] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
Interaction['Interaction'/40052, l='ServerLevel[world]', x=5021.21, y=297.90, z=5023.68]: Failed to decode value '{player:[I;-2062980551,943143027,-2057370103,-816598857]}' from field 'attack': No key timestamp in MapLike[{player:[I;-2062980551,943143027,-2057370103,-816598857]}]
[14:26:52] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
Interaction['Interaction'/40052, l='ServerLevel[world]', x=5021.21, y=297.90, z=5023.68]: Failed to decode value '{timestamp:1L}' from field 'attack': No key player in MapLike[{timestamp:1L}]
[14:26:53] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
Interaction['Interaction'/40052, l='ServerLevel[world]', x=5021.21, y=297.90, z=5023.68]: Failed to decode value '{player:[I;-2062980551,943143027,-2057370103,-816598857]}' from field 'attack': No key timestamp in MapLike[{player:[I;-2062980551,943143027,-2057370103,-816598857]}]
[14:26:53] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
Interaction['Interaction'/40052, l='ServerLevel[world]', x=5021.21, y=297.90, z=5023.68]: Failed to decode value '{timestamp:1L}' from field 'attack': No key player in MapLike[{timestamp:1L}]
[14:26:53] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
Interaction['Interaction'/40052, l='ServerLevel[world]', x=5021.21, y=297.90, z=5023.68]: Failed to decode value '{player:[I;-2062980551,943143027,-2057370103,-816598857]}' from field 'attack': No key timestamp in MapLike[{player:[I;-2062980551,943143027,-2057370103,-816598857]}]
[14:26:53] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
Interaction['Interaction'/40052, l='ServerLevel[world]', x=5021.21, y=297.90, z=5023.68]: Failed to decode value '{timestamp:1L}' from field 'attack': No key player in MapLike[{timestamp:1L}]
[14:26:54] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
Interaction['Interaction'/40052, l='ServerLevel[world]', x=5021.21, y=298.75, z=5023.68]: Failed to decode value '{player:[I;-2062980551,943143027,-2057370103,-816598857]}' from field 'attack': No key timestamp in MapLike[{player:[I;-2062980551,943143027,-2057370103,-816598857]}]
[14:26:54] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
Interaction['Interaction'/40052, l='ServerLevel[world]', x=5021.21, y=298.75, z=5023.68]: Failed to decode value '{timestamp:1L}' from field 'attack': No key player in MapLike[{timestamp:1L}]
[14:26:54] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
Interaction['Interaction'/40052, l='ServerLevel[world]', x=5020.74, y=300.45, z=5023.56]: Failed to decode value '{player:[I;-2062980551,943143027,-2057370103,-816598857]}' from field 'attack': No key timestamp in MapLike[{player:[I;-2062980551,943143027,-2057370103,-816598857]}]
[14:26:54] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
Interaction['Interaction'/40052, l='ServerLevel[world]', x=5020.74, y=300.45, z=5023.56]: Failed to decode value '{timestamp:1L}' from field 'attack': No key player in MapLike[{timestamp:1L}]
[14:26:55] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
Interaction['Interaction'/40052, l='ServerLevel[world]', x=5019.72, y=299.90, z=5025.16]: Failed to decode value '{player:[I;-2062980551,943143027,-2057370103,-816598857]}' from field 'attack': No key timestamp in MapLike[{player:[I;-2062980551,943143027,-2057370103,-816598857]}]
[14:26:55] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
Interaction['Interaction'/40052, l='ServerLevel[world]', x=5019.72, y=299.90, z=5025.16]: Failed to decode value '{timestamp:1L}' from field 'attack': No key player in MapLike[{timestamp:1L}]
[14:26:55] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
Interaction['Interaction'/40052, l='ServerLevel[world]', x=5019.69, y=299.90, z=5025.58]: Failed to decode value '{player:[I;-2062980551,943143027,-2057370103,-816598857]}' from field 'attack': No key timestamp in MapLike[{player:[I;-2062980551,943143027,-2057370103,-816598857]}]
[14:26:55] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
Interaction['Interaction'/40052, l='ServerLevel[world]', x=5019.69, y=299.90, z=5025.58]: Failed to decode value '{timestamp:1L}' from field 'attack': No key player in MapLike[{timestamp:1L}]
[14:26:56] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
Interaction['Interaction'/40052, l='ServerLevel[world]', x=5018.97, y=299.90, z=5026.40]: Failed to decode value '{player:[I;-2062980551,943143027,-2057370103,-816598857]}' from field 'attack': No key timestamp in MapLike[{player:[I;-2062980551,943143027,-2057370103,-816598857]}]
[14:26:56] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
Interaction['Interaction'/40052, l='ServerLevel[world]', x=5018.97, y=299.90, z=5026.40]: Failed to decode value '{timestamp:1L}' from field 'attack': No key player in MapLike[{timestamp:1L}]
[14:26:56] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
Interaction['Interaction'/40052, l='ServerLevel[world]', x=5018.61, y=299.90, z=5027.12]: Failed to decode value '{player:[I;-2062980551,943143027,-2057370103,-816598857]}' from field 'attack': No key timestamp in MapLike[{player:[I;-2062980551,943143027,-2057370103,-816598857]}]
[14:26:56] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
Interaction['Interaction'/40052, l='ServerLevel[world]', x=5018.61, y=299.90, z=5027.12]: Failed to decode value '{timestamp:1L}' from field 'attack': No key player in MapLike[{timestamp:1L}]
[14:26:57] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
Interaction['Interaction'/40052, l='ServerLevel[world]', x=5018.60, y=299.90, z=5027.16]: Failed to decode value '{player:[I;-2062980551,943143027,-2057370103,-816598857]}' from field 'attack': No key timestamp in MapLike[{player:[I;-2062980551,943143027,-2057370103,-816598857]}]
[14:26:57] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
Interaction['Interaction'/40052, l='ServerLevel[world]', x=5018.60, y=299.90, z=5027.16]: Failed to decode value '{timestamp:1L}' from field 'attack': No key player in MapLike[{timestamp:1L}]
[14:26:57] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
Interaction['Interaction'/40052, l='ServerLevel[world]', x=5018.05, y=299.90, z=5027.83]: Failed to decode value '{player:[I;-2062980551,943143027,-2057370103,-816598857]}' from field 'attack': No key timestamp in MapLike[{player:[I;-2062980551,943143027,-2057370103,-816598857]}]
[14:26:57] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
Interaction['Interaction'/40052, l='ServerLevel[world]', x=5018.05, y=299.90, z=5027.83]: Failed to decode value '{timestamp:1L}' from field 'attack': No key player in MapLike[{timestamp:1L}]
[14:26:58] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
Interaction['Interaction'/40052, l='ServerLevel[world]', x=5017.61, y=299.90, z=5028.98]: Failed to decode value '{player:[I;-2062980551,943143027,-2057370103,-816598857]}' from field 'attack': No key timestamp in MapLike[{player:[I;-2062980551,943143027,-2057370103,-816598857]}]
[14:26:58] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
Interaction['Interaction'/40052, l='ServerLevel[world]', x=5017.61, y=299.90, z=5028.98]: Failed to decode value '{timestamp:1L}' from field 'attack': No key player in MapLike[{timestamp:1L}]
[14:26:58] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
Interaction['Interaction'/40052, l='ServerLevel[world]', x=5016.85, y=299.90, z=5029.43]: Failed to decode value '{player:[I;-2062980551,943143027,-2057370103,-816598857]}' from field 'attack': No key timestamp in MapLike[{player:[I;-2062980551,943143027,-2057370103,-816598857]}]
[14:26:58] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
Interaction['Interaction'/40052, l='ServerLevel[world]', x=5016.85, y=299.90, z=5029.43]: Failed to decode value '{timestamp:1L}' from field 'attack': No key player in MapLike[{timestamp:1L}]
[14:26:59] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
Interaction['Interaction'/40052, l='ServerLevel[world]', x=5015.37, y=299.90, z=5030.90]: Failed to decode value '{player:[I;-2062980551,943143027,-2057370103,-816598857]}' from field 'attack': No key timestamp in MapLike[{player:[I;-2062980551,943143027,-2057370103,-816598857]}]
[14:26:59] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
Interaction['Interaction'/40052, l='ServerLevel[world]', x=5015.37, y=299.90, z=5030.90]: Failed to decode value '{timestamp:1L}' from field 'attack': No key player in MapLike[{timestamp:1L}]
[14:26:59] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
Interaction['Interaction'/40052, l='ServerLevel[world]', x=5015.28, y=299.90, z=5030.93]: Failed to decode value '{player:[I;-2062980551,943143027,-2057370103,-816598857]}' from field 'attack': No key timestamp in MapLike[{player:[I;-2062980551,943143027,-2057370103,-816598857]}]
[14:26:59] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
Interaction['Interaction'/40052, l='ServerLevel[world]', x=5015.28, y=299.90, z=5030.93]: Failed to decode value '{timestamp:1L}' from field 'attack': No key player in MapLike[{timestamp:1L}]
[14:27:04] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[14:27:04] [RCON Client /127.0.0.1 #70/INFO]: Thread RCON Client /127.0.0.1 shutting down
[14:27:04] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[14:27:04] [RCON Client /127.0.0.1 #71/INFO]: Thread RCON Client /127.0.0.1 shutting down
[14:27:07] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[14:27:07] [Server thread/INFO]: MoonTester lost connection: Killed
[14:27:07] [Server thread/INFO]: System chat: MoonTester left the game
[14:27:07] [RCON Client /127.0.0.1 #72/INFO]: Thread RCON Client /127.0.0.1 shutting down
```
## Status
```
There are 2 of a max of 10 players online: [AFK] Farmbot, Shini
installed datapack: v9
```
## Last stormtalon/error log lines
```
[14:26:50] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
[14:26:50] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
[14:26:50] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
[14:26:50] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
[14:26:51] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
[14:26:51] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
[14:26:51] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
[14:26:51] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
[14:26:52] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
[14:26:52] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
[14:26:52] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
[14:26:52] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
[14:26:53] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
[14:26:53] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
[14:26:53] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
[14:26:53] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
[14:26:54] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
[14:26:54] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
[14:26:54] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
[14:26:54] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
[14:26:55] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
[14:26:55] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
[14:26:55] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
[14:26:55] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
[14:26:56] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
[14:26:56] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
[14:26:56] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
[14:26:56] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
[14:26:57] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
[14:26:57] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
[14:26:57] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
[14:26:57] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
[14:26:58] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
[14:26:58] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
[14:26:58] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
[14:26:58] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
[14:26:59] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
[14:26:59] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
[14:26:59] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
[14:26:59] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
```
