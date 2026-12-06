# Stormtalon server report
time: 2026-12-06 12:12:01 UTC  (17:42 IST)
## Installed Wild v6 (sha1 2deeecb0adaba82654f3061e5f670a35e179d302)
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
[12:12:04] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[12:12:04] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[12:12:04] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Multi-version packs cannot support minimum version of less than 15, since this will leave versions in range unable to load pack.
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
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
Storage moon:dbg has the following contents: {wild_done: 1b, mobs: {brute: {alive: 1, o2: 292, drops: 0, dmg_x10: 156}, mdrone: {alive: 1, o2: 292, drops: 1, dmg_x10: 68}, crawler: {alive: 1, o2: 292, drops: 1, dmg_x10: 18}, selenite: {item: {color: "gray", text: "Regolith Chitin"}, alive: 1, o2: 292, drops: 2, dmg_x10: 36}, sentinel: {alive: 1, o2: 292, drops: 1, dmg_x10: 102}, golem: {alive: 1, o2: 292, drops: 3, dmg_x10: 34}, turret: {alive: 1, o2: 292, drops: 1, dmg_x10: 30}, drifter: {alive: 1, o2: 272, drops: 0, dmg_x10: 9}, wraith: {item: {color: "dark_purple", text: "Void Essence"}, alive: 1, o2: 292, drops: 1, dmg_x10: 12}, miner: {alive: 1, o2: 292, drops: 1, dmg_x10: 62}, spitter: {alive: 1, o2: 292, drops: 3, dmg_x10: 16}, stalker: {alive: 1, o2: 292, drops: 1, dmg_x10: 51}, mite: {alive: 1, o2: 292, drops: 0, dmg_x10: 6}, mooncalf: {alive: 1, o2: 292, drops: 0, dmg_x10: 0}}, mobs_done: 1b, pl: [{jungle: 0, dim: "minecraft:overworld", pos: [1920.7025754454592d, 64.0d, 3452.178995463313d], desert: 0, savanna: 0, animals_96: 0, gamemode: 0, ground_ok: 1, villagers_48: 0}], bosses_done: 1b, bosses: {grand_lunar: {shards_in_inv: 1, hp_start: 9000, defeated_flag: 1b, hits: 15, hp_now: -945, phase: 3, base_pos: [3004.5201580668086d, 150.0d, 3000.463432904839d], bot_pos: [2993.9385841397166d, 150.0d, 2998.690654251213d], loot_items: 5, o2: 285, bot_in_fight: 0, deaths: 0, killed: 1b, dmg_x10: 52}, colossus: {shards_in_inv: 0, hp_start: 24000, defeated_flag: 1b, hits: 42, hp_now: -260, phase: 3, base_pos: [2982.2988631771245d, 150.0d, 3000.3540772616534d], bot_pos: [2960.0940348009126d, 134.2364366530642d, 3000.354021141022d], loot_items: 0, o2: 285, bot_in_fight: 0, deaths: 0, killed: 1b, dmg_x10: 60}, monolith: {shards_in_inv: 1, hp_start: 9000, defeated_flag: 1b, hits: 15, hp_now: -765, phase: 3, base_pos: [3022.3458167833796d, 155.11279144260462d, 3001.367996731969d], bot_pos: [2988.3486276775607d, 150.0d, 2998.6906480194625d], loot_items: 7, o2: 285, bot_in_fight: 0, deaths: 0, killed: 1b, dmg_x10: 40}, harvester: {shards_in_inv: 1, hp_start: 9000, defeated_flag: 1b, hits: 15, hp_now: -594, phase: 3, base_pos: [2999.9803256398577d, 150.0d, 3002.975768478649d], bot_pos: [2995.4567994799977d, 150.0d, 2999.6660102098945d], loot_items: 5, o2: 285, bot_in_fight: 0, deaths: 0, killed: 1b, dmg_x10: 38}, warden: {shards_in_inv: 0, hp_start: 11000, defeated_flag: 1b, hits: 35, hp_now: -517, phase: 3, base_pos: [2997.0680055064076d, 150.0d, 2998.710387186525d], bot_pos: [2973.618867516366d, 156.11756325462272d, 3000.3540168613313d], loot_items: 6, o2: 285, bot_in_fight: 0, deaths: 0, killed: 1b, dmg_x10: 17}}, ms: {bot_deaths: 0, pos: [2000.5d, 75.0d, 2000.5d], mobs_60s: 12, k_20s: {brute: 0, mdrone: 0, crawler: 1, selenite: 0, sentinel: 0, golem: 0, turret: 0, drifter: 1, wraith: 0, miner: 0, spitter: 0, stalker: 0, mite: 6, mooncalf: 0}, done: 1b, k_60s: {brute: 0, mdrone: 0, crawler: 4, selenite: 0, sentinel: 0, golem: 0, turret: 0, drifter: 1, wraith: 0, miner: 0, spitter: 0, stalker: 0, mite: 6, mooncalf: 1}, mobs_20s: 8, k_150s: {brute: 0, mdrone: 0, crawler: 1, selenite: 0, sentinel: 0, golem: 0, turret: 0, drifter: 3, wraith: 0, miner: 0, spitter: 0, stalker: 0, mite: 4, mooncalf: 5}, day: 1, open_sky: 1b, mobs_150s: 13}, pl_night: 0, rocket_done: 1b, ws: {bot_deaths: 0, pos: [-1292.5d, 63.0d, -534.5d], tried: 18, rate: 100, animals_20s: 2, done: 1b, animals_60s: 4, animals_150s: 8, wild_config: {rate: 100, spawning: 1b}, example: {color: "gold", text: "Crocodile"}, animals_world_60s: 4, total: 8, traders_near: 0, gamemode: 0, villagers_near: 0, animals_world_150s: 8}, pl_world_animals: 0, storm_done: 1b, storm: {feathers_in_inv: 6, boss_alive: 1, hits: 33, hp_now: -14506, deaths: 0, drops: 1, killed: 1b, after: {state: 10, boss_alive: 0, anim: "death", attack: 0, maxhp: 15000, targets: 0, minions: 0, phase: 2, arena_centre: 1, cooldown: 0, rig_parts: 0, test_mode: 1, locked: 0, ritual_tick: 0, hp: -14506}, dmg_x10: 128, status: {state: 0, boss_alive: 1, anim: "idle", attack: 0, maxhp: 15000, targets: 1, minions: 
```
(waited 45 s)
> function moon:test/qa_players
```
Running function moon:test/qa_players
```
> data get storage moon:dbg qa.pl
```
Storage moon:dbg has the following contents: [{jungle: 0, dim: "minecraft:overworld", pos: [2062.187256414596d, 126.64429570421609d, 3463.0495637344443d], desert: 0, savanna: 0, animals_96: 0, gamemode: 0, ground_ok: 1, villagers_48: 0}]
```
(waited 45 s)
> function moon:test/qa_players
```
Running function moon:test/qa_players
```
> data get storage moon:dbg qa.pl
```
Storage moon:dbg has the following contents: [{jungle: 0, dim: "minecraft:overworld", pos: [2124.5989077250842d, 69.0d, 3450.699999988079d], desert: 0, savanna: 0, animals_96: 0, gamemode: 0, ground_ok: 1, villagers_48: 0}]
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
[12:12:29] [Server thread/INFO]: Player Shini standing on air - force-sending blocks below
[12:12:32] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[12:12:32] [RCON Client /127.0.0.1 #198/INFO]: Thread RCON Client /127.0.0.1 shutting down
[12:12:32] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[12:12:32] [RCON Client /127.0.0.1 #199/INFO]: Thread RCON Client /127.0.0.1 shutting down
[12:12:32] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[12:12:32] [RCON Client /127.0.0.1 #200/INFO]: Thread RCON Client /127.0.0.1 shutting down
[12:12:39] [Server thread/INFO]: Player Shini standing on air - force-sending blocks below
[12:12:50] [Server thread/INFO]: Player Shini standing on air - force-sending blocks below
[12:13:00] [Server thread/INFO]: Player Shini standing on air - force-sending blocks below
[12:13:12] [Server thread/INFO]: Player Shini standing on air - force-sending blocks below
[12:13:17] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[12:13:17] [RCON Client /127.0.0.1 #201/INFO]: Thread RCON Client /127.0.0.1 shutting down
[12:13:17] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[12:13:17] [RCON Client /127.0.0.1 #202/INFO]: Thread RCON Client /127.0.0.1 shutting down
[12:13:32] [Server thread/INFO]: Player Shini standing on air - force-sending blocks below
[12:13:57] [Server thread/INFO]: Player Shini standing on air - force-sending blocks below
[12:14:02] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[12:14:02] [RCON Client /127.0.0.1 #203/INFO]: Thread RCON Client /127.0.0.1 shutting down
[12:14:03] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[12:14:03] [RCON Client /127.0.0.1 #204/INFO]: Thread RCON Client /127.0.0.1 shutting down
[12:14:03] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[12:14:03] [RCON Client /127.0.0.1 #205/INFO]: Thread RCON Client /127.0.0.1 shutting down
[12:14:03] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[12:14:03] [RCON Client /127.0.0.1 #206/INFO]: Thread RCON Client /127.0.0.1 shutting down
```
## Status
```
There are 2 of a max of 10 players online: [AFK] Farmbot, Shini
installed datapack: v9
```
## Last stormtalon/error log lines
```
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
[12:12:04] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[12:12:04] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[12:12:04] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Multi-version packs cannot support minimum version of less than 15, since this will leave versions in range unable to load pack.
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[12:12:06] [Worker-Main-16/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/stairs.mcfunction, ignoring
[12:12:06] [Worker-Main-16/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/slab.mcfunction, ignoring
[12:12:06] [Worker-Main-16/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/click_effects.mcfunction, ignoring
[12:12:06] [Worker-Main-16/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/both.mcfunction, ignoring
[12:12:06] [Worker-Main-16/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/enable/global_sitting.mcfunction, ignoring
[12:12:06] [Worker-Main-16/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/enable/block_sitting.mcfunction, ignoring
[12:12:06] [Worker-Main-16/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/disable/global_sitting.mcfunction, ignoring
[12:12:06] [Worker-Main-16/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/disable/block_sitting.mcfunction, ignoring
```
