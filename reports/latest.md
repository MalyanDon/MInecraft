# Stormtalon server report
time: 2026-12-06 12:08:01 UTC  (17:38 IST)
## Installed Moon v44 (sha1 e97158aca5f5e1b42460017054fa91cc630d0233), previous one backed up as Moon_Datapack-20261206-120804.zip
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
[12:08:05] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[12:08:05] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[12:08:05] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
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
[12:08:29] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[12:08:29] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[12:08:29] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Multi-version packs cannot support minimum version of less than 15, since this will leave versions in range unable to load pack.
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[12:08:31] [Worker-Main-16/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/stairs.mcfunction, ignoring
[12:08:31] [Worker-Main-16/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/slab.mcfunction, ignoring
[12:08:31] [Worker-Main-16/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/click_effects.mcfunction, ignoring
[12:08:31] [Worker-Main-16/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/both.mcfunction, ignoring
[12:08:31] [Worker-Main-16/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/enable/global_sitting.mcfunction, ignoring
[12:08:31] [Worker-Main-16/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/enable/block_sitting.mcfunction, ignoring
[12:08:31] [Worker-Main-16/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/disable/global_sitting.mcfunction, ignoring
[12:08:31] [Worker-Main-16/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/disable/block_sitting.mcfunction, ignoring
```
## Commands from requests/commands.txt
(waited 10 s)
> list
```
There are 2 of a max of 10 players online: [AFK] Farmbot, Shini
```
> function moon:test/qa_players
```
Running function moon:test/qa_players
```
> data get storage moon:dbg qa
```
Storage moon:dbg has the following contents: {wild_done: 1b, mobs: {brute: {alive: 1, o2: 292, drops: 0, dmg_x10: 156}, mdrone: {alive: 1, o2: 292, drops: 1, dmg_x10: 68}, crawler: {alive: 1, o2: 292, drops: 1, dmg_x10: 18}, selenite: {item: {color: "gray", text: "Regolith Chitin"}, alive: 1, o2: 292, drops: 2, dmg_x10: 36}, sentinel: {alive: 1, o2: 292, drops: 1, dmg_x10: 102}, golem: {alive: 1, o2: 292, drops: 3, dmg_x10: 34}, turret: {alive: 1, o2: 292, drops: 1, dmg_x10: 30}, drifter: {alive: 1, o2: 272, drops: 0, dmg_x10: 9}, wraith: {item: {color: "dark_purple", text: "Void Essence"}, alive: 1, o2: 292, drops: 1, dmg_x10: 12}, miner: {alive: 1, o2: 292, drops: 1, dmg_x10: 62}, spitter: {alive: 1, o2: 292, drops: 3, dmg_x10: 16}, stalker: {alive: 1, o2: 292, drops: 1, dmg_x10: 51}, mite: {alive: 1, o2: 292, drops: 0, dmg_x10: 6}, mooncalf: {alive: 1, o2: 292, drops: 0, dmg_x10: 0}}, mobs_done: 1b, pl: [{jungle: 0, dim: "minecraft:overworld", pos: [-2267.699999988079d, 70.0d, 2671.699999988079d], desert: 1, savanna: 0, animals_96: 0, gamemode: 0, ground_ok: 1, villagers_48: 0}], bosses_done: 1b, bosses: {grand_lunar: {shards_in_inv: 1, hp_start: 9000, defeated_flag: 1b, hits: 15, hp_now: -945, phase: 3, base_pos: [3004.5201580668086d, 150.0d, 3000.463432904839d], bot_pos: [2993.9385841397166d, 150.0d, 2998.690654251213d], loot_items: 5, o2: 285, bot_in_fight: 0, deaths: 0, killed: 1b, dmg_x10: 52}, colossus: {shards_in_inv: 0, hp_start: 24000, defeated_flag: 1b, hits: 42, hp_now: -260, phase: 3, base_pos: [2982.2988631771245d, 150.0d, 3000.3540772616534d], bot_pos: [2960.0940348009126d, 134.2364366530642d, 3000.354021141022d], loot_items: 0, o2: 285, bot_in_fight: 0, deaths: 0, killed: 1b, dmg_x10: 60}, monolith: {shards_in_inv: 1, hp_start: 9000, defeated_flag: 1b, hits: 15, hp_now: -765, phase: 3, base_pos: [3022.3458167833796d, 155.11279144260462d, 3001.367996731969d], bot_pos: [2988.3486276775607d, 150.0d, 2998.6906480194625d], loot_items: 7, o2: 285, bot_in_fight: 0, deaths: 0, killed: 1b, dmg_x10: 40}, harvester: {shards_in_inv: 1, hp_start: 9000, defeated_flag: 1b, hits: 15, hp_now: -594, phase: 3, base_pos: [2999.9803256398577d, 150.0d, 3002.975768478649d], bot_pos: [2995.4567994799977d, 150.0d, 2999.6660102098945d], loot_items: 5, o2: 285, bot_in_fight: 0, deaths: 0, killed: 1b, dmg_x10: 38}, warden: {shards_in_inv: 0, hp_start: 11000, defeated_flag: 1b, hits: 35, hp_now: -517, phase: 3, base_pos: [2997.0680055064076d, 150.0d, 2998.710387186525d], bot_pos: [2973.618867516366d, 156.11756325462272d, 3000.3540168613313d], loot_items: 6, o2: 285, bot_in_fight: 0, deaths: 0, killed: 1b, dmg_x10: 17}}, ms: {bot_deaths: 0, pos: [2000.5d, 75.0d, 2000.5d], mobs_60s: 12, k_20s: {brute: 0, mdrone: 0, crawler: 1, selenite: 0, sentinel: 0, golem: 0, turret: 0, drifter: 1, wraith: 0, miner: 0, spitter: 0, stalker: 0, mite: 6, mooncalf: 0}, done: 1b, k_60s: {brute: 0, mdrone: 0, crawler: 4, selenite: 0, sentinel: 0, golem: 0, turret: 0, drifter: 1, wraith: 0, miner: 0, spitter: 0, stalker: 0, mite: 6, mooncalf: 1}, mobs_20s: 8, k_150s: {brute: 0, mdrone: 0, crawler: 1, selenite: 0, sentinel: 0, golem: 0, turret: 0, drifter: 3, wraith: 0, miner: 0, spitter: 0, stalker: 0, mite: 4, mooncalf: 5}, day: 1, open_sky: 1b, mobs_150s: 13}, pl_night: 1, rocket_done: 1b, ws: {bot_deaths: 0, pos: [-1292.5d, 63.0d, -534.5d], tried: 18, rate: 100, animals_20s: 2, done: 1b, animals_60s: 4, animals_150s: 8, wild_config: {rate: 100, spawning: 1b}, example: {color: "gold", text: "Crocodile"}, animals_world_60s: 4, total: 8, traders_near: 0, gamemode: 0, villagers_near: 0, animals_world_150s: 8}, pl_world_animals: 0, storm_done: 1b, storm: {feathers_in_inv: 6, boss_alive: 1, hits: 33, hp_now: -14506, deaths: 0, drops: 1, killed: 1b, after: {state: 10, boss_alive: 0, anim: "death", attack: 0, maxhp: 15000, targets: 0, minions: 0, phase: 2, arena_centre: 1, cooldown: 0, rig_parts: 0, test_mode: 1, locked: 0, ritual_tick: 0, hp: -14506}, dmg_x10: 128, status: {state: 0, boss_alive: 1, anim: "idle", attack: 0, maxhp: 15000, targets: 1, minions: 
```
(waited 45 s)
> function moon:test/qa_players
```
Running function moon:test/qa_players
```
> data get storage moon:dbg qa.pl
```
Storage moon:dbg has the following contents: [{jungle: 0, dim: "minecraft:overworld", pos: [-2309.511222332323d, 109.20454243071678d, 2563.266067306073d], desert: 0, savanna: 0, animals_96: 0, gamemode: 0, ground_ok: 1, villagers_48: 0}]
```
(waited 45 s)
> function moon:test/qa_players
```
Running function moon:test/qa_players
```
> data get storage moon:dbg qa.pl
```
Storage moon:dbg has the following contents: [{jungle: 0, dim: "minecraft:overworld", pos: [-2659.2182124194824d, 70.77876659706511d, 2819.677123029899d], desert: 0, savanna: 0, animals_96: 0, gamemode: 0, ground_ok: 0, villagers_48: 0}]
```
> data get storage moon:dbg qa.pl_world_animals
```
Storage moon:dbg has the following contents: 0
```
> data get storage moon:dbg qa.pl_night
```
Storage moon:dbg has the following contents: 0
```
### log lines during these commands
```
[12:08:49] [Server thread/INFO]: Player Shini standing on air - force-sending blocks below
[12:08:58] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[12:08:58] [RCON Client /127.0.0.1 #187/INFO]: Thread RCON Client /127.0.0.1 shutting down
[12:08:58] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[12:08:58] [RCON Client /127.0.0.1 #188/INFO]: Thread RCON Client /127.0.0.1 shutting down
[12:08:58] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[12:08:58] [RCON Client /127.0.0.1 #189/INFO]: Thread RCON Client /127.0.0.1 shutting down
[12:09:07] [Server thread/INFO]: Player Shini standing on air - force-sending blocks below
[12:09:19] [Server thread/INFO]: Player Shini standing on air - force-sending blocks below
[12:09:43] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[12:09:43] [RCON Client /127.0.0.1 #190/INFO]: Thread RCON Client /127.0.0.1 shutting down
[12:09:43] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[12:09:43] [RCON Client /127.0.0.1 #191/INFO]: Thread RCON Client /127.0.0.1 shutting down
[12:10:28] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[12:10:28] [RCON Client /127.0.0.1 #192/INFO]: Thread RCON Client /127.0.0.1 shutting down
[12:10:28] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[12:10:28] [RCON Client /127.0.0.1 #193/INFO]: Thread RCON Client /127.0.0.1 shutting down
[12:10:28] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[12:10:28] [RCON Client /127.0.0.1 #194/INFO]: Thread RCON Client /127.0.0.1 shutting down
[12:10:28] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[12:10:28] [RCON Client /127.0.0.1 #195/INFO]: Thread RCON Client /127.0.0.1 shutting down
```
## Status
```
There are 2 of a max of 10 players online: [AFK] Farmbot, Shini
installed datapack: v9
```
## Last stormtalon/error log lines
```
[11:57:32] [Worker-Main-15/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/enable/block_sitting.mcfunction, ignoring
[11:57:32] [Worker-Main-15/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/disable/global_sitting.mcfunction, ignoring
[11:57:32] [Worker-Main-15/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/disable/block_sitting.mcfunction, ignoring
[11:58:08] [Server thread/ERROR]: Some mod tried to create a chunk update packet, without the packet context present! This will cause issues!
[11:58:08] [Server thread/ERROR]: Please report this to mods in the stack-trace below!
java.lang.IllegalStateException
[12:08:05] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[12:08:05] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[12:08:05] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Multi-version packs cannot support minimum version of less than 15, since this will leave versions in range unable to load pack.
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[12:08:07] [Worker-Main-16/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/stairs.mcfunction, ignoring
[12:08:07] [Worker-Main-16/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/slab.mcfunction, ignoring
[12:08:07] [Worker-Main-16/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/click_effects.mcfunction, ignoring
[12:08:07] [Worker-Main-16/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/both.mcfunction, ignoring
[12:08:07] [Worker-Main-16/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/enable/global_sitting.mcfunction, ignoring
[12:08:07] [Worker-Main-16/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/enable/block_sitting.mcfunction, ignoring
[12:08:07] [Worker-Main-16/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/disable/global_sitting.mcfunction, ignoring
[12:08:07] [Worker-Main-16/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/disable/block_sitting.mcfunction, ignoring
[12:08:29] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[12:08:29] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[12:08:29] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Multi-version packs cannot support minimum version of less than 15, since this will leave versions in range unable to load pack.
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[12:08:31] [Worker-Main-16/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/stairs.mcfunction, ignoring
[12:08:31] [Worker-Main-16/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/slab.mcfunction, ignoring
[12:08:31] [Worker-Main-16/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/click_effects.mcfunction, ignoring
[12:08:31] [Worker-Main-16/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/both.mcfunction, ignoring
[12:08:31] [Worker-Main-16/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/enable/global_sitting.mcfunction, ignoring
[12:08:31] [Worker-Main-16/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/enable/block_sitting.mcfunction, ignoring
[12:08:31] [Worker-Main-16/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/disable/global_sitting.mcfunction, ignoring
[12:08:31] [Worker-Main-16/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/disable/block_sitting.mcfunction, ignoring
```
