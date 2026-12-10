# Stormtalon server report
time: 2026-12-10 07:35:01 UTC  (13:05 IST)
## Commands from requests/commands.txt
> data get storage wild:dbg
```
Storage wild:dbg has the following contents: {qa: {ws2: 2, list_after_break: 1, bot_health: 20.0f, b_pelts_left: 0, done: 1b, ws_markers: 1, ws1_drop: 1, cobra_kill_counted: 1, b_prog: 3, ws2_label: {color: "aqua", text: "Waystone #2"}, levels_after: 7, menu_buttons: 2, after_tp: [5030.5d, 222.0d, 5030.5d], b_state: 2, rhino_has_target: 0, ws1: 1, b_need: 3, b_emeralds: 10, list: [{name: "Waystone #1", dim: "minecraft:overworld", y: 221, id: 1, z: 5010, x: 5008, ty: 222}, {name: "Waystone #2", dim: "minecraft:overworld", y: 221, id: 2, z: 5030, x: 5030, ty: 222}]}, b: {n4: 1, n3: 5, n2: 3, day: 10, n1: 3, s2: 11, s4: 5, s3: 14, s1: 8, s5: 2, week: 1, n5: 5}, now: {parts: 701, animals: 12, config: {rate: 100, spawning: 0b}}, qr: {owner: 1, uses0: 1, uses1: 2, tags_left: 0, label2: {color: "aqua", extra: ["Bot Base"], text: ""}, ia: {timestamp: 1L, player: [I; -2062980551, 943143027, -2057370103, -816598857]}, riding: 1, held: {id: "minecraft:name_tag", count: 1, components: {"minecraft:custom_name": "Bot Base"}}, label: {color: "aqua", extra: ["Bot Base"], text: ""}, list: [{name: "Bot Base", dim: "minecraft:overworld", y: 221, id: 5, z: 5030, x: 5030, ty: 222}]}, later: {parts: 0, animals: 0, config: {rate: 100, spawning: 0b}}, hb_last: "8", va: {total: 0, near_count: 0, players: [], villagers: 98, near: []}, s: {parts: 0, config: {rate: 100, spawning: 1b}, st: {crowd: 67, den_pops: 1, village: 434, ground: 93, land_ok: 496, farm: 6, try: 1719, player: 0}, hb: {do: 18, seen: 18, attacker: 18}, animals: 0, dens_loaded: 0}}
```
> player MoonTester kill
```

```
### log lines during these commands
```
[07:35:04] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[07:35:04] [RCON Client /127.0.0.1 #50/INFO]: Thread RCON Client /127.0.0.1 shutting down
[07:35:04] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[07:35:04] [Server thread/INFO]: MoonTester lost connection: Killed
[07:35:04] [Server thread/INFO]: System chat: MoonTester left the game
[07:35:04] [RCON Client /127.0.0.1 #51/INFO]: Thread RCON Client /127.0.0.1 shutting down
```
## Status
```
There are 1 of a max of 10 players online: [AFK] Farmbot
installed datapack: v11
```
## Last stormtalon/error log lines
```
[07:26:07] [Worker-Main-5/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/enable/block_sitting.mcfunction, ignoring
[07:26:07] [Worker-Main-5/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/disable/global_sitting.mcfunction, ignoring
[07:26:07] [Worker-Main-5/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/disable/block_sitting.mcfunction, ignoring
[07:30:04] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[07:30:04] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[07:30:04] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Multi-version packs cannot support minimum version of less than 15, since this will leave versions in range unable to load pack.
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[07:30:07] [Worker-Main-6/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/stairs.mcfunction, ignoring
[07:30:07] [Worker-Main-6/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/slab.mcfunction, ignoring
[07:30:07] [Worker-Main-6/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/click_effects.mcfunction, ignoring
[07:30:07] [Worker-Main-6/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/both.mcfunction, ignoring
[07:30:07] [Worker-Main-6/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/enable/global_sitting.mcfunction, ignoring
[07:30:07] [Worker-Main-6/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/enable/block_sitting.mcfunction, ignoring
[07:30:07] [Worker-Main-6/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/disable/global_sitting.mcfunction, ignoring
[07:30:07] [Worker-Main-6/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/disable/block_sitting.mcfunction, ignoring
[07:30:23] [Server thread/ERROR]: Some mod tried to create a chunk update packet, without the packet context present! This will cause issues!
[07:30:23] [Server thread/ERROR]: Please report this to mods in the stack-trace below!
java.lang.IllegalStateException
[07:33:04] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[07:33:04] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[07:33:04] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Multi-version packs cannot support minimum version of less than 15, since this will leave versions in range unable to load pack.
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[07:33:07] [Worker-Main-7/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/stairs.mcfunction, ignoring
[07:33:07] [Worker-Main-7/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/slab.mcfunction, ignoring
[07:33:07] [Worker-Main-7/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/click_effects.mcfunction, ignoring
[07:33:07] [Worker-Main-7/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/both.mcfunction, ignoring
[07:33:07] [Worker-Main-7/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/enable/global_sitting.mcfunction, ignoring
[07:33:07] [Worker-Main-7/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/enable/block_sitting.mcfunction, ignoring
[07:33:07] [Worker-Main-7/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/disable/global_sitting.mcfunction, ignoring
[07:33:07] [Worker-Main-7/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/disable/block_sitting.mcfunction, ignoring
```
