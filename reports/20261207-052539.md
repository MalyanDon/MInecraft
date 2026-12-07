# Stormtalon server report
time: 2026-12-07 05:20:01 UTC  (10:50 IST)
## Installed Moon v63 (sha1 5820648b8e2a88119f80e9786e34ddc48c344797), previous one backed up as Moon_Datapack-20261207-052005.zip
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
[05:20:05] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[05:20:05] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[05:20:05] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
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
[05:20:30] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[05:20:30] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[05:20:30] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Multi-version packs cannot support minimum version of less than 15, since this will leave versions in range unable to load pack.
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[05:20:33] [Worker-Main-1/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/stairs.mcfunction, ignoring
[05:20:33] [Worker-Main-1/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/slab.mcfunction, ignoring
[05:20:33] [Worker-Main-1/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/click_effects.mcfunction, ignoring
[05:20:33] [Worker-Main-1/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/both.mcfunction, ignoring
[05:20:33] [Worker-Main-1/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/enable/global_sitting.mcfunction, ignoring
[05:20:33] [Worker-Main-1/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/enable/block_sitting.mcfunction, ignoring
[05:20:33] [Worker-Main-1/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/disable/global_sitting.mcfunction, ignoring
[05:20:33] [Worker-Main-1/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/disable/block_sitting.mcfunction, ignoring
```
## Commands from requests/commands.txt
(waited 40 s)
> player MoonTester spawn at 3000 150 2990 facing 0 0 in moon:moon in survival
```

```
(waited 5 s)
> function moon:test/qa_worldbosses
```
Running function moon:test/qa_worldbosses
```
(waited 150 s)
> data get storage moon:dbg qa.wb
```
Storage moon:dbg has the following contents: {infernal: {parts: 0, body_left: 0, trophies: 0, hits: 1, offering_left: 98, defeated: 1b, worldbreaker: 0, summoned: 0, loot_items: 1, deaths: 0, killed: 1b, body: 0, dmg_x10: 59}, primordial: {parts: 0, body_left: 0, trophies: 0, hits: 1, offering_left: 105, defeated: 1b, worldbreaker: 0, summoned: 0, loot_items: 0, deaths: 0, killed: 1b, body: 0, dmg_x10: 0}, thornheart: {parts: 0, body_left: 0, trophies: 0, hits: 1, offering_left: 98, defeated: 1b, worldbreaker: 0, summoned: 0, loot_items: 1, deaths: 0, killed: 1b, body: 0, dmg_x10: 48}}
```
(waited 90 s)
> data get storage moon:dbg qa.wb
```
Storage moon:dbg has the following contents: {infernal: {parts: 0, body_left: 0, trophies: 0, hits: 1, offering_left: 98, defeated: 1b, worldbreaker: 0, summoned: 0, loot_items: 1, deaths: 0, killed: 1b, body: 0, dmg_x10: 59}, primordial: {parts: 0, body_left: 0, trophies: 0, hits: 1, offering_left: 105, defeated: 1b, worldbreaker: 0, summoned: 0, loot_items: 0, deaths: 0, killed: 1b, body: 0, dmg_x10: 0}, thornheart: {parts: 0, body_left: 0, trophies: 0, hits: 1, offering_left: 98, defeated: 1b, worldbreaker: 0, summoned: 0, loot_items: 1, deaths: 0, killed: 1b, body: 0, dmg_x10: 48}}
```
> data get storage moon:dbg qa.wb_done
```
Storage moon:dbg has the following contents: 1b
```
> function moon:test/qa_bot_home
```
Running function moon:test/qa_bot_home
```
(waited 2 s)
> player MoonTester kill
```
Can only manipulate existing players
```
### log lines during these commands
```
[05:21:28] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[05:21:28] [RCON Client /127.0.0.1 #9/INFO]: Thread RCON Client /127.0.0.1 shutting down
[05:21:29] [Server thread/INFO]: MoonTester[local] logged in with entity id 717 at (3000.5, 150.0, 2990.5)
[05:21:29] [Server thread/INFO]: [Essential Commands] Loading PlayerData for player with uuid '85096a39-3837-3873-855f-0609cf53b0b7'.
[05:21:29] [Server thread/INFO]: System chat: MoonTester joined the game
[05:21:29] [Server thread/INFO]: [Essential Commands] Loading PlayerProfile for player with uuid '85096a39-3837-3873-855f-0609cf53b0b7'.
[05:21:29] [Server thread/INFO]: Not sending network capabilities to MoonTester as JamLib is not installed
[05:21:33] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[05:21:34] [RCON Client /127.0.0.1 #10/INFO]: Thread RCON Client /127.0.0.1 shutting down
[05:21:42] [Server thread/INFO]: Could not place Overworld Boss Shrine at 5960 6088 in ResourceKey[minecraft:dimension / minecraft:overworld] (no usable terrain). Trying candidate 1 at 5592 6040 next.
[05:22:05] [Server thread/INFO]: System chat: MoonTester has made the advancement [Incendium]
[05:24:04] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[05:24:04] [RCON Client /127.0.0.1 #11/INFO]: Thread RCON Client /127.0.0.1 shutting down
[05:24:34] [Server thread/INFO]: Could not place Overworld Boss Shrine at 6248 6200 in ResourceKey[minecraft:dimension / minecraft:overworld] (no usable terrain). Trying candidate 1 at 6024 6440 next.
[05:24:53] [Server thread/INFO]: System chat: MoonTester was slain by Great White Shark
[05:24:53] [Server thread/INFO]: MoonTester lost connection: MoonTester died
[05:24:53] [Server thread/INFO]: System chat: MoonTester left the game
[05:25:34] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[05:25:34] [RCON Client /127.0.0.1 #12/INFO]: Thread RCON Client /127.0.0.1 shutting down
[05:25:34] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[05:25:34] [RCON Client /127.0.0.1 #13/INFO]: Thread RCON Client /127.0.0.1 shutting down
[05:25:34] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[05:25:34] [RCON Client /127.0.0.1 #14/INFO]: Thread RCON Client /127.0.0.1 shutting down
[05:25:36] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[05:25:36] [RCON Client /127.0.0.1 #15/INFO]: Thread RCON Client /127.0.0.1 shutting down
```
## Status
```
There are 1 of a max of 10 players online: Farmbot
installed datapack: v9
```
## Last stormtalon/error log lines
```
[05:18:43] [Worker-Main-1/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/enable/block_sitting.mcfunction, ignoring
[05:18:43] [Worker-Main-1/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/disable/global_sitting.mcfunction, ignoring
[05:18:43] [Worker-Main-1/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/disable/block_sitting.mcfunction, ignoring
[05:19:23] [Server thread/ERROR]: Some mod tried to create a chunk update packet, without the packet context present! This will cause issues!
[05:19:23] [Server thread/ERROR]: Please report this to mods in the stack-trace below!
java.lang.IllegalStateException
[05:20:05] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[05:20:05] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[05:20:05] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Multi-version packs cannot support minimum version of less than 15, since this will leave versions in range unable to load pack.
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[05:20:07] [Worker-Main-1/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/stairs.mcfunction, ignoring
[05:20:07] [Worker-Main-1/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/slab.mcfunction, ignoring
[05:20:07] [Worker-Main-1/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/click_effects.mcfunction, ignoring
[05:20:07] [Worker-Main-1/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/both.mcfunction, ignoring
[05:20:07] [Worker-Main-1/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/enable/global_sitting.mcfunction, ignoring
[05:20:07] [Worker-Main-1/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/enable/block_sitting.mcfunction, ignoring
[05:20:07] [Worker-Main-1/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/disable/global_sitting.mcfunction, ignoring
[05:20:07] [Worker-Main-1/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/disable/block_sitting.mcfunction, ignoring
[05:20:30] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[05:20:30] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[05:20:30] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Multi-version packs cannot support minimum version of less than 15, since this will leave versions in range unable to load pack.
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[05:20:33] [Worker-Main-1/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/stairs.mcfunction, ignoring
[05:20:33] [Worker-Main-1/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/slab.mcfunction, ignoring
[05:20:33] [Worker-Main-1/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/click_effects.mcfunction, ignoring
[05:20:33] [Worker-Main-1/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/both.mcfunction, ignoring
[05:20:33] [Worker-Main-1/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/enable/global_sitting.mcfunction, ignoring
[05:20:33] [Worker-Main-1/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/enable/block_sitting.mcfunction, ignoring
[05:20:33] [Worker-Main-1/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/disable/global_sitting.mcfunction, ignoring
[05:20:33] [Worker-Main-1/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/disable/block_sitting.mcfunction, ignoring
```
