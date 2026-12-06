# Stormtalon server report
time: 2026-12-06 14:29:01 UTC  (19:59 IST)
## Installed Moon v51 (sha1 55a4255b7700ba4e0583b52a47a71c289f16630d), previous one backed up as Moon_Datapack-20261206-142905.zip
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
[14:29:05] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[14:29:05] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[14:29:05] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Multi-version packs cannot support minimum version of less than 15, since this will leave versions in range unable to load pack.
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
```
## Installed Wild v12 (sha1 7d946dce52e1bb14ee7d2f20170f301c3bc5bef7)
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
[14:29:23] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[14:29:23] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[14:29:23] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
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
[14:29:48] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[14:29:48] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[14:29:48] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Multi-version packs cannot support minimum version of less than 15, since this will leave versions in range unable to load pack.
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[14:29:51] [Worker-Main-8/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/stairs.mcfunction, ignoring
[14:29:51] [Worker-Main-8/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/slab.mcfunction, ignoring
[14:29:51] [Worker-Main-8/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/click_effects.mcfunction, ignoring
[14:29:51] [Worker-Main-8/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/both.mcfunction, ignoring
[14:29:51] [Worker-Main-8/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/enable/global_sitting.mcfunction, ignoring
[14:29:51] [Worker-Main-8/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/enable/block_sitting.mcfunction, ignoring
[14:29:51] [Worker-Main-8/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/disable/global_sitting.mcfunction, ignoring
[14:29:51] [Worker-Main-8/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/disable/block_sitting.mcfunction, ignoring
```
## Commands from requests/commands.txt
(waited 15 s)
> player MoonTester spawn at 3000 150 2990 facing 0 0 in moon:moon in survival
```

```
(waited 5 s)
> function moon:test/qa_reaver_rig
```
Running function moon:test/qa_reaver_rig
```
(waited 8 s)
> data get storage moon:dbg qa.rr
```
Storage moon:dbg has the following contents: {parts: 79, done: 1b, bases: 1}
```
> function moon:test/qa_croc
```
Running function moon:test/qa_croc
```
(waited 35 s)
> data get storage moon:dbg qa.croc
```
Storage moon:dbg has the following contents: {bot_deaths: 0, hp_start: 50.0f, hitboxes: 1, done: 1b, hits: 31, hitboxes_left: 1, hp_now: 50.0f, killed: 0b}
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
[14:30:43] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
Interaction['Interaction'/43845, l='ServerLevel[world]', x=5014.62, y=299.90, z=5025.50]: Failed to decode value '{player:[I;-2062980551,943143027,-2057370103,-816598857]}' from field 'attack': No key timestamp in MapLike[{player:[I;-2062980551,943143027,-2057370103,-816598857]}]
[14:30:43] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
Interaction['Interaction'/43845, l='ServerLevel[world]', x=5014.62, y=299.90, z=5025.50]: Failed to decode value '{timestamp:1L}' from field 'attack': No key player in MapLike[{timestamp:1L}]
[14:30:43] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
Interaction['Interaction'/43845, l='ServerLevel[world]', x=5011.18, y=299.90, z=5025.50]: Failed to decode value '{player:[I;-2062980551,943143027,-2057370103,-816598857]}' from field 'attack': No key timestamp in MapLike[{player:[I;-2062980551,943143027,-2057370103,-816598857]}]
[14:30:43] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
Interaction['Interaction'/43845, l='ServerLevel[world]', x=5011.18, y=299.90, z=5025.50]: Failed to decode value '{timestamp:1L}' from field 'attack': No key player in MapLike[{timestamp:1L}]
[14:30:44] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
Interaction['Interaction'/43845, l='ServerLevel[world]', x=5011.17, y=299.90, z=5025.50]: Failed to decode value '{player:[I;-2062980551,943143027,-2057370103,-816598857]}' from field 'attack': No key timestamp in MapLike[{player:[I;-2062980551,943143027,-2057370103,-816598857]}]
[14:30:44] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
Interaction['Interaction'/43845, l='ServerLevel[world]', x=5011.17, y=299.90, z=5025.50]: Failed to decode value '{timestamp:1L}' from field 'attack': No key player in MapLike[{timestamp:1L}]
[14:30:45] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
Interaction['Interaction'/43845, l='ServerLevel[world]', x=5012.79, y=299.90, z=5025.48]: Failed to decode value '{player:[I;-2062980551,943143027,-2057370103,-816598857]}' from field 'attack': No key timestamp in MapLike[{player:[I;-2062980551,943143027,-2057370103,-816598857]}]
[14:30:45] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
Interaction['Interaction'/43845, l='ServerLevel[world]', x=5012.79, y=299.90, z=5025.48]: Failed to decode value '{timestamp:1L}' from field 'attack': No key player in MapLike[{timestamp:1L}]
[14:30:46] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
Interaction['Interaction'/43845, l='ServerLevel[world]', x=5014.69, y=299.90, z=5025.49]: Failed to decode value '{player:[I;-2062980551,943143027,-2057370103,-816598857]}' from field 'attack': No key timestamp in MapLike[{player:[I;-2062980551,943143027,-2057370103,-816598857]}]
[14:30:46] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
Interaction['Interaction'/43845, l='ServerLevel[world]', x=5014.69, y=299.90, z=5025.49]: Failed to decode value '{timestamp:1L}' from field 'attack': No key player in MapLike[{timestamp:1L}]
[14:30:46] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
Interaction['Interaction'/43845, l='ServerLevel[world]', x=5016.60, y=299.90, z=5025.50]: Failed to decode value '{player:[I;-2062980551,943143027,-2057370103,-816598857]}' from field 'attack': No key timestamp in MapLike[{player:[I;-2062980551,943143027,-2057370103,-816598857]}]
[14:30:46] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
Interaction['Interaction'/43845, l='ServerLevel[world]', x=5016.60, y=299.90, z=5025.50]: Failed to decode value '{timestamp:1L}' from field 'attack': No key player in MapLike[{timestamp:1L}]
[14:30:47] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
Interaction['Interaction'/43845, l='ServerLevel[world]', x=5020.30, y=300.74, z=5025.70]: Failed to decode value '{player:[I;-2062980551,943143027,-2057370103,-816598857]}' from field 'attack': No key timestamp in MapLike[{player:[I;-2062980551,943143027,-2057370103,-816598857]}]
[14:30:47] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
Interaction['Interaction'/43845, l='ServerLevel[world]', x=5020.30, y=300.74, z=5025.70]: Failed to decode value '{timestamp:1L}' from field 'attack': No key player in MapLike[{timestamp:1L}]
[14:30:48] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
Interaction['Interaction'/43845, l='ServerLevel[world]', x=5020.55, y=299.90, z=5025.42]: Failed to decode value '{player:[I;-2062980551,943143027,-2057370103,-816598857]}' from field 'attack': No key timestamp in MapLike[{player:[I;-2062980551,943143027,-2057370103,-816598857]}]
[14:30:48] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
Interaction['Interaction'/43845, l='ServerLevel[world]', x=5020.55, y=299.90, z=5025.42]: Failed to decode value '{timestamp:1L}' from field 'attack': No key player in MapLike[{timestamp:1L}]
[14:30:49] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
Interaction['Interaction'/43845, l='ServerLevel[world]', x=5020.51, y=299.90, z=5027.07]: Failed to decode value '{player:[I;-2062980551,943143027,-2057370103,-816598857]}' from field 'attack': No key timestamp in MapLike[{player:[I;-2062980551,943143027,-2057370103,-816598857]}]
[14:30:49] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
Interaction['Interaction'/43845, l='ServerLevel[world]', x=5020.51, y=299.90, z=5027.07]: Failed to decode value '{timestamp:1L}' from field 'attack': No key player in MapLike[{timestamp:1L}]
[14:30:49] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
Interaction['Interaction'/43845, l='ServerLevel[world]', x=5020.66, y=299.90, z=5027.41]: Failed to decode value '{player:[I;-2062980551,943143027,-2057370103,-816598857]}' from field 'attack': No key timestamp in MapLike[{player:[I;-2062980551,943143027,-2057370103,-816598857]}]
[14:30:49] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
Interaction['Interaction'/43845, l='ServerLevel[world]', x=5020.66, y=299.90, z=5027.41]: Failed to decode value '{timestamp:1L}' from field 'attack': No key player in MapLike[{timestamp:1L}]
[14:30:50] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
Interaction['Interaction'/43845, l='ServerLevel[world]', x=5021.74, y=298.86, z=5028.75]: Failed to decode value '{player:[I;-2062980551,943143027,-2057370103,-816598857]}' from field 'attack': No key timestamp in MapLike[{player:[I;-2062980551,943143027,-2057370103,-816598857]}]
[14:30:50] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
Interaction['Interaction'/43845, l='ServerLevel[world]', x=5021.74, y=298.86, z=5028.75]: Failed to decode value '{timestamp:1L}' from field 'attack': No key player in MapLike[{timestamp:1L}]
[14:30:51] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
Interaction['Interaction'/43845, l='ServerLevel[world]', x=5023.07, y=298.19, z=5029.45]: Failed to decode value '{player:[I;-2062980551,943143027,-2057370103,-816598857]}' from field 'attack': No key timestamp in MapLike[{player:[I;-2062980551,943143027,-2057370103,-816598857]}]
[14:30:51] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
Interaction['Interaction'/43845, l='ServerLevel[world]', x=5023.07, y=298.19, z=5029.45]: Failed to decode value '{timestamp:1L}' from field 'attack': No key player in MapLike[{timestamp:1L}]
[14:30:52] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
Interaction['Interaction'/43845, l='ServerLevel[world]', x=5025.21, y=298.58, z=5030.36]: Failed to decode value '{player:[I;-2062980551,943143027,-2057370103,-816598857]}' from field 'attack': No key timestamp in MapLike[{player:[I;-2062980551,943143027,-2057370103,-816598857]}]
[14:30:52] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
Interaction['Interaction'/43845, l='ServerLevel[world]', x=5025.21, y=298.58, z=5030.36]: Failed to decode value '{timestamp:1L}' from field 'attack': No key player in MapLike[{timestamp:1L}]
[14:30:52] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
Interaction['Interaction'/43845, l='ServerLevel[world]', x=5025.23, y=298.32, z=5030.36]: Failed to decode value '{player:[I;-2062980551,943143027,-2057370103,-816598857]}' from field 'attack': No key timestamp in MapLike[{player:[I;-2062980551,943143027,-2057370103,-816598857]}]
[14:30:52] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
Interaction['Interaction'/43845, l='ServerLevel[world]', x=5025.23, y=298.32, z=5030.36]: Failed to decode value '{timestamp:1L}' from field 'attack': No key player in MapLike[{timestamp:1L}]
[14:30:53] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
Interaction['Interaction'/43845, l='ServerLevel[world]', x=5025.73, y=297.98, z=5030.32]: Failed to decode value '{player:[I;-2062980551,943143027,-2057370103,-816598857]}' from field 'attack': No key timestamp in MapLike[{player:[I;-2062980551,943143027,-2057370103,-816598857]}]
[14:30:53] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
Interaction['Interaction'/43845, l='ServerLevel[world]', x=5025.73, y=297.98, z=5030.32]: Failed to decode value '{timestamp:1L}' from field 'attack': No key player in MapLike[{timestamp:1L}]
[14:30:54] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
Interaction['Interaction'/43845, l='ServerLevel[world]', x=5026.34, y=297.97, z=5030.31]: Failed to decode value '{player:[I;-2062980551,943143027,-2057370103,-816598857]}' from field 'attack': No key timestamp in MapLike[{player:[I;-2062980551,943143027,-2057370103,-816598857]}]
[14:30:54] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
Interaction['Interaction'/43845, l='ServerLevel[world]', x=5026.34, y=297.97, z=5030.31]: Failed to decode value '{timestamp:1L}' from field 'attack': No key player in MapLike[{timestamp:1L}]
[14:30:55] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
Interaction['Interaction'/43845, l='ServerLevel[world]', x=5027.04, y=297.99, z=5030.32]: Failed to decode value '{player:[I;-2062980551,943143027,-2057370103,-816598857]}' from field 'attack': No key timestamp in MapLike[{player:[I;-2062980551,943143027,-2057370103,-816598857]}]
[14:30:55] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
Interaction['Interaction'/43845, l='ServerLevel[world]', x=5027.04, y=297.99, z=5030.32]: Failed to decode value '{timestamp:1L}' from field 'attack': No key player in MapLike[{timestamp:1L}]
[14:30:55] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
Interaction['Interaction'/43845, l='ServerLevel[world]', x=5029.35, y=298.42, z=5030.49]: Failed to decode value '{player:[I;-2062980551,943143027,-2057370103,-816598857]}' from field 'attack': No key timestamp in MapLike[{player:[I;-2062980551,943143027,-2057370103,-816598857]}]
[14:30:55] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
Interaction['Interaction'/43845, l='ServerLevel[world]', x=5029.35, y=298.42, z=5030.49]: Failed to decode value '{timestamp:1L}' from field 'attack': No key player in MapLike[{timestamp:1L}]
[14:30:56] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
Interaction['Interaction'/43845, l='ServerLevel[world]', x=5029.35, y=298.18, z=5030.46]: Failed to decode value '{player:[I;-2062980551,943143027,-2057370103,-816598857]}' from field 'attack': No key timestamp in MapLike[{player:[I;-2062980551,943143027,-2057370103,-816598857]}]
[14:30:56] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
Interaction['Interaction'/43845, l='ServerLevel[world]', x=5029.35, y=298.18, z=5030.46]: Failed to decode value '{timestamp:1L}' from field 'attack': No key player in MapLike[{timestamp:1L}]
[14:30:57] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
Interaction['Interaction'/43845, l='ServerLevel[world]', x=5029.39, y=298.06, z=5030.46]: Failed to decode value '{player:[I;-2062980551,943143027,-2057370103,-816598857]}' from field 'attack': No key timestamp in MapLike[{player:[I;-2062980551,943143027,-2057370103,-816598857]}]
[14:30:57] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
Interaction['Interaction'/43845, l='ServerLevel[world]', x=5029.39, y=298.06, z=5030.46]: Failed to decode value '{timestamp:1L}' from field 'attack': No key player in MapLike[{timestamp:1L}]
[14:30:58] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
Interaction['Interaction'/43845, l='ServerLevel[world]', x=5029.63, y=297.96, z=5030.46]: Failed to decode value '{player:[I;-2062980551,943143027,-2057370103,-816598857]}' from field 'attack': No key timestamp in MapLike[{player:[I;-2062980551,943143027,-2057370103,-816598857]}]
[14:30:58] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
Interaction['Interaction'/43845, l='ServerLevel[world]', x=5029.63, y=297.96, z=5030.46]: Failed to decode value '{timestamp:1L}' from field 'attack': No key player in MapLike[{timestamp:1L}]
[14:30:58] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
Interaction['Interaction'/43845, l='ServerLevel[world]', x=5030.07, y=297.96, z=5030.46]: Failed to decode value '{player:[I;-2062980551,943143027,-2057370103,-816598857]}' from field 'attack': No key timestamp in MapLike[{player:[I;-2062980551,943143027,-2057370103,-816598857]}]
[14:30:58] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
Interaction['Interaction'/43845, l='ServerLevel[world]', x=5030.07, y=297.96, z=5030.46]: Failed to decode value '{timestamp:1L}' from field 'attack': No key player in MapLike[{timestamp:1L}]
[14:30:59] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
Interaction['Interaction'/43845, l='ServerLevel[world]', x=5029.73, y=297.99, z=5030.23]: Failed to decode value '{player:[I;-2062980551,943143027,-2057370103,-816598857]}' from field 'attack': No key timestamp in MapLike[{player:[I;-2062980551,943143027,-2057370103,-816598857]}]
[14:30:59] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
Interaction['Interaction'/43845, l='ServerLevel[world]', x=5029.73, y=297.99, z=5030.23]: Failed to decode value '{timestamp:1L}' from field 'attack': No key player in MapLike[{timestamp:1L}]
[14:31:00] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
Interaction['Interaction'/43845, l='ServerLevel[world]', x=5029.65, y=298.01, z=5030.18]: Failed to decode value '{player:[I;-2062980551,943143027,-2057370103,-816598857]}' from field 'attack': No key timestamp in MapLike[{player:[I;-2062980551,943143027,-2057370103,-816598857]}]
[14:31:00] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
Interaction['Interaction'/43845, l='ServerLevel[world]', x=5029.65, y=298.01, z=5030.18]: Failed to decode value '{timestamp:1L}' from field 'attack': No key player in MapLike[{timestamp:1L}]
[14:31:01] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
Interaction['Interaction'/43845, l='ServerLevel[world]', x=5029.30, y=298.00, z=5029.76]: Failed to decode value '{player:[I;-2062980551,943143027,-2057370103,-816598857]}' from field 'attack': No key timestamp in MapLike[{player:[I;-2062980551,943143027,-2057370103,-816598857]}]
[14:31:01] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
Interaction['Interaction'/43845, l='ServerLevel[world]', x=5029.30, y=298.00, z=5029.76]: Failed to decode value '{timestamp:1L}' from field 'attack': No key player in MapLike[{timestamp:1L}]
[14:31:01] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
Interaction['Interaction'/43845, l='ServerLevel[world]', x=5029.03, y=298.01, z=5029.30]: Failed to decode value '{player:[I;-2062980551,943143027,-2057370103,-816598857]}' from field 'attack': No key timestamp in MapLike[{player:[I;-2062980551,943143027,-2057370103,-816598857]}]
[14:31:01] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
Interaction['Interaction'/43845, l='ServerLevel[world]', x=5029.03, y=298.01, z=5029.30]: Failed to decode value '{timestamp:1L}' from field 'attack': No key player in MapLike[{timestamp:1L}]
[14:31:02] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
Interaction['Interaction'/43845, l='ServerLevel[world]', x=5029.39, y=298.02, z=5029.34]: Failed to decode value '{player:[I;-2062980551,943143027,-2057370103,-816598857]}' from field 'attack': No key timestamp in MapLike[{player:[I;-2062980551,943143027,-2057370103,-816598857]}]
[14:31:02] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
Interaction['Interaction'/43845, l='ServerLevel[world]', x=5029.39, y=298.02, z=5029.34]: Failed to decode value '{timestamp:1L}' from field 'attack': No key player in MapLike[{timestamp:1L}]
[14:31:03] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
Interaction['Interaction'/43845, l='ServerLevel[world]', x=5029.80, y=298.02, z=5029.39]: Failed to decode value '{player:[I;-2062980551,943143027,-2057370103,-816598857]}' from field 'attack': No key timestamp in MapLike[{player:[I;-2062980551,943143027,-2057370103,-816598857]}]
[14:31:03] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
Interaction['Interaction'/43845, l='ServerLevel[world]', x=5029.80, y=298.02, z=5029.39]: Failed to decode value '{timestamp:1L}' from field 'attack': No key player in MapLike[{timestamp:1L}]
[14:31:11] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[14:31:11] [RCON Client /127.0.0.1 #81/INFO]: Thread RCON Client /127.0.0.1 shutting down
[14:31:11] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[14:31:11] [RCON Client /127.0.0.1 #82/INFO]: Thread RCON Client /127.0.0.1 shutting down
[14:31:13] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[14:31:13] [Server thread/INFO]: MoonTester lost connection: Killed
[14:31:13] [Server thread/INFO]: System chat: MoonTester left the game
[14:31:13] [RCON Client /127.0.0.1 #83/INFO]: Thread RCON Client /127.0.0.1 shutting down
```
## Status
```
There are 1 of a max of 10 players online: [AFK] Farmbot
installed datapack: v9
```
## Last stormtalon/error log lines
```
[14:30:49] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
[14:30:49] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
[14:30:49] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
[14:30:49] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
[14:30:50] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
[14:30:50] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
[14:30:51] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
[14:30:51] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
[14:30:52] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
[14:30:52] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
[14:30:52] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
[14:30:52] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
[14:30:53] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
[14:30:53] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
[14:30:54] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
[14:30:54] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
[14:30:55] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
[14:30:55] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
[14:30:55] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
[14:30:55] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
[14:30:56] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
[14:30:56] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
[14:30:57] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
[14:30:57] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
[14:30:58] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
[14:30:58] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
[14:30:58] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
[14:30:58] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
[14:30:59] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
[14:30:59] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
[14:31:00] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
[14:31:00] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
[14:31:01] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
[14:31:01] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
[14:31:01] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
[14:31:01] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
[14:31:02] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
[14:31:02] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
[14:31:03] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
[14:31:03] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
```
