# Stormtalon server report
time: 2026-12-06 04:49:01 UTC  (10:19 IST)
## Installed Moon v11 (sha1 13f5f2bcffe7139e932aaddf6442b2774cbab674), previous one backed up as Moon_Datapack-20261206-044904.zip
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
[04:49:04] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[04:49:04] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[04:49:04] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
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
[04:49:29] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[04:49:29] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[04:49:29] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Multi-version packs cannot support minimum version of less than 15, since this will leave versions in range unable to load pack.
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[04:49:31] [Worker-Main-4/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/stairs.mcfunction, ignoring
[04:49:31] [Worker-Main-4/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/slab.mcfunction, ignoring
[04:49:31] [Worker-Main-4/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/click_effects.mcfunction, ignoring
[04:49:31] [Worker-Main-4/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/both.mcfunction, ignoring
[04:49:31] [Worker-Main-4/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/enable/global_sitting.mcfunction, ignoring
[04:49:31] [Worker-Main-4/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/enable/block_sitting.mcfunction, ignoring
[04:49:31] [Worker-Main-4/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/disable/global_sitting.mcfunction, ignoring
[04:49:31] [Worker-Main-4/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/disable/block_sitting.mcfunction, ignoring
```
## Commands from requests/commands.txt
(waited 25 s)
> function moon:test/rebuild_sites
```
Running function moon:test/rebuild_sites
```
(waited 15 s)
> function moon:test/probe
```
Running function moon:test/probe
```
(waited 5 s)
> data get storage moon:dbg p
```
Storage moon:dbg has the following contents: {o_1: "light_gray_concrete", o1: "beacon", oTop: "white_concrete", spos: [460.5d, 74.0d, 140.5d], opos: [900.5d, 47.0d, 520.5d], o0: "lodestone", s0: "crying_obsidian"}
```
> function moon:test/sites_report
```
Running function moon:test/sites_report
```
(waited 5 s)
> data get storage moon:dbg b
```
Storage moon:dbg has the following contents: {beacon: 1b, trade0: {id: "minecraft:bread", count: 6}, trader: {color: "aqua", text: "Botanist Ines"}, trades: 4, cmdr_box: 1, npcs: 6, floor_y: 47, markers: 1, sat: 2, outpost: 2, holo_table: 1b}
```
### log lines during these commands
```
[04:50:13] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[04:50:13] [RCON Client /127.0.0.1 #18/INFO]: Thread RCON Client /127.0.0.1 shutting down
[04:50:16] [Server thread/INFO]: Villager Villager['Commander Vega'/1237, l='ServerLevel[world]', x=900.50, y=53.00, z=517.50] died, message: 'Commander Vega was killed'
[04:50:16] [Server thread/INFO]: Villager Villager['Medic Sato'/1219, l='ServerLevel[world]', x=900.50, y=50.00, z=557.50] died, message: 'Medic Sato was killed'
[04:50:16] [Server thread/INFO]: Villager Villager['Botanist Ines'/1240, l='ServerLevel[world]', x=925.50, y=50.00, z=515.50] died, message: 'Botanist Ines was killed'
[04:50:16] [Server thread/INFO]: Villager Villager['Geologist Mara'/1241, l='ServerLevel[world]', x=925.50, y=50.00, z=525.50] died, message: 'Geologist Mara was killed'
[04:50:16] [Server thread/INFO]: Villager Villager['Quartermaster Okafor'/1283, l='ServerLevel[world]', x=935.50, y=50.00, z=515.50] died, message: 'Quartermaster Okafor was killed'
[04:50:16] [Server thread/INFO]: Villager Villager['Engineer Haruto'/1284, l='ServerLevel[world]', x=935.50, y=50.00, z=525.50] died, message: 'Engineer Haruto was killed'
[04:50:28] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[04:50:28] [RCON Client /127.0.0.1 #19/INFO]: Thread RCON Client /127.0.0.1 shutting down
[04:50:33] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[04:50:33] [RCON Client /127.0.0.1 #20/INFO]: Thread RCON Client /127.0.0.1 shutting down
[04:50:34] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[04:50:34] [RCON Client /127.0.0.1 #21/INFO]: Thread RCON Client /127.0.0.1 shutting down
[04:50:39] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[04:50:39] [RCON Client /127.0.0.1 #22/INFO]: Thread RCON Client /127.0.0.1 shutting down
```
## Status
```
There are 1 of a max of 10 players online: Farmbot
installed datapack: v9
```
## Last stormtalon/error log lines
```
[04:46:07] [Worker-Main-3/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/click_effects.mcfunction, ignoring
[04:46:07] [Worker-Main-3/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/both.mcfunction, ignoring
[04:46:07] [Worker-Main-3/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/enable/global_sitting.mcfunction, ignoring
[04:46:07] [Worker-Main-3/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/enable/block_sitting.mcfunction, ignoring
[04:46:07] [Worker-Main-3/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/disable/global_sitting.mcfunction, ignoring
[04:46:07] [Worker-Main-3/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/disable/block_sitting.mcfunction, ignoring
[04:49:04] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[04:49:04] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[04:49:04] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Multi-version packs cannot support minimum version of less than 15, since this will leave versions in range unable to load pack.
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[04:49:07] [Worker-Main-4/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/stairs.mcfunction, ignoring
[04:49:07] [Worker-Main-4/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/slab.mcfunction, ignoring
[04:49:07] [Worker-Main-4/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/click_effects.mcfunction, ignoring
[04:49:07] [Worker-Main-4/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/both.mcfunction, ignoring
[04:49:07] [Worker-Main-4/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/enable/global_sitting.mcfunction, ignoring
[04:49:07] [Worker-Main-4/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/enable/block_sitting.mcfunction, ignoring
[04:49:07] [Worker-Main-4/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/disable/global_sitting.mcfunction, ignoring
[04:49:07] [Worker-Main-4/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/disable/block_sitting.mcfunction, ignoring
[04:49:29] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[04:49:29] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[04:49:29] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Multi-version packs cannot support minimum version of less than 15, since this will leave versions in range unable to load pack.
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[04:49:31] [Worker-Main-4/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/stairs.mcfunction, ignoring
[04:49:31] [Worker-Main-4/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/slab.mcfunction, ignoring
[04:49:31] [Worker-Main-4/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/click_effects.mcfunction, ignoring
[04:49:31] [Worker-Main-4/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/both.mcfunction, ignoring
[04:49:31] [Worker-Main-4/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/enable/global_sitting.mcfunction, ignoring
[04:49:31] [Worker-Main-4/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/enable/block_sitting.mcfunction, ignoring
[04:49:31] [Worker-Main-4/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/disable/global_sitting.mcfunction, ignoring
[04:49:31] [Worker-Main-4/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/disable/block_sitting.mcfunction, ignoring
```
