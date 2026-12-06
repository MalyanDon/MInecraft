# Stormtalon server report
time: 2026-12-06 15:17:01 UTC  (20:47 IST)
## Commands from requests/commands.txt
> function moon:test/rescue
```
Running function moon:test/rescue
```
> data get storage moon:dbg r
```
Storage moon:dbg has the following contents: {dim: "moon:moon", z: 3203, x: 2670, y: 67}
```
(waited 270 s)
> function moon:test/show_home_now
```
Running function moon:test/show_home_now
```
(waited 2 s)
> function moon:test/show_status
```
Running function moon:test/show_status
```
> data get storage moon:dbg show
```
Storage moon:dbg has the following contents: {shini_hp: 20.0f, reaver_pos: [2987.78963649833d, 150.0d, 2992.272671623706d], shini_pos: [722.0607569602616d, 66.0d, 364.2146110522643d], reavers: 0, shini_dim: "minecraft:overworld", left_s: 0, ended: 1b, reaver_hp: 313.0f, home: {dim: "minecraft:overworld", z: 365.0d, x: 720.0d, y: 66.0d}}
```
### log lines during these commands
```
[15:17:04] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[15:17:05] [RCON Client /127.0.0.1 #139/INFO]: Thread RCON Client /127.0.0.1 shutting down
[15:17:05] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[15:17:05] [RCON Client /127.0.0.1 #140/INFO]: Thread RCON Client /127.0.0.1 shutting down
[15:17:45] [Server thread/INFO]: Player Shini standing on air - force-sending blocks below
[15:17:57] [Server thread/INFO]: Player Shini standing on air - force-sending blocks below
[15:18:18] [Server thread/INFO]: Player Shini standing on air - force-sending blocks below
[15:18:31] [Server thread/INFO]: Player Shini standing on air - force-sending blocks below
[15:18:52] [Server thread/INFO]: Player Shini standing on air - force-sending blocks below
[15:19:03] [Server thread/INFO]: Player Shini standing on air - force-sending blocks below
[15:19:15] [Server thread/INFO]: System chat: Shini has made the advancement [Nobody Home]
[15:19:42] [Server thread/INFO]: Player Shini standing on air - force-sending blocks below
[15:19:54] [Server thread/INFO]: Player Shini standing on air - force-sending blocks below
[15:20:07] [Server thread/INFO]: Player Shini standing on air - force-sending blocks below
[15:20:14] [Server thread/INFO]: System chat: Shini has reached the goal [The North Mine]
[15:20:23] [Server thread/INFO]: Player Shini standing on air - force-sending blocks below
[15:20:33] [Server thread/INFO]: Player Shini standing on air - force-sending blocks below
[15:21:35] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[15:21:35] [RCON Client /127.0.0.1 #141/INFO]: Thread RCON Client /127.0.0.1 shutting down
[15:21:37] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[15:21:37] [RCON Client /127.0.0.1 #142/INFO]: Thread RCON Client /127.0.0.1 shutting down
[15:21:37] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[15:21:37] [RCON Client /127.0.0.1 #143/INFO]: Thread RCON Client /127.0.0.1 shutting down
[15:21:39] [Server thread/INFO]: Player Shini standing on air - force-sending blocks below
```
## Status
```
There are 2 of a max of 10 players online: [AFK] Farmbot, Shini
installed datapack: v9
```
## Last stormtalon/error log lines
```
[15:02:32] [Worker-Main-12/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/click_effects.mcfunction, ignoring
[15:02:32] [Worker-Main-12/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/both.mcfunction, ignoring
[15:02:32] [Worker-Main-12/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/enable/global_sitting.mcfunction, ignoring
[15:02:32] [Worker-Main-12/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/enable/block_sitting.mcfunction, ignoring
[15:02:32] [Worker-Main-12/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/disable/global_sitting.mcfunction, ignoring
[15:02:32] [Worker-Main-12/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/disable/block_sitting.mcfunction, ignoring
[15:15:05] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[15:15:05] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[15:15:05] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Multi-version packs cannot support minimum version of less than 15, since this will leave versions in range unable to load pack.
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[15:15:07] [Worker-Main-14/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/stairs.mcfunction, ignoring
[15:15:07] [Worker-Main-14/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/slab.mcfunction, ignoring
[15:15:07] [Worker-Main-14/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/click_effects.mcfunction, ignoring
[15:15:07] [Worker-Main-14/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/both.mcfunction, ignoring
[15:15:07] [Worker-Main-14/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/enable/global_sitting.mcfunction, ignoring
[15:15:07] [Worker-Main-14/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/enable/block_sitting.mcfunction, ignoring
[15:15:07] [Worker-Main-14/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/disable/global_sitting.mcfunction, ignoring
[15:15:07] [Worker-Main-14/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/disable/block_sitting.mcfunction, ignoring
[15:15:30] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[15:15:30] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[15:15:30] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Multi-version packs cannot support minimum version of less than 15, since this will leave versions in range unable to load pack.
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[15:15:32] [Worker-Main-14/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/stairs.mcfunction, ignoring
[15:15:32] [Worker-Main-14/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/slab.mcfunction, ignoring
[15:15:32] [Worker-Main-14/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/click_effects.mcfunction, ignoring
[15:15:32] [Worker-Main-14/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/both.mcfunction, ignoring
[15:15:32] [Worker-Main-14/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/enable/global_sitting.mcfunction, ignoring
[15:15:32] [Worker-Main-14/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/enable/block_sitting.mcfunction, ignoring
[15:15:32] [Worker-Main-14/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/disable/global_sitting.mcfunction, ignoring
[15:15:32] [Worker-Main-14/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/disable/block_sitting.mcfunction, ignoring
```
