# Stormtalon server report
time: 2026-12-06 13:42:01 UTC  (19:12 IST)
## Commands from requests/commands.txt
(waited 10 s)
> player MoonTester spawn at 3000 150 3000 facing 0 0 in moon:moon in survival
```

```
(waited 5 s)
> function moon:test/qa_dens
```
Running function moon:test/qa_dens
```
(waited 140 s)
> data get storage moon:dbg qa.dens
```
Storage moon:dbg has the following contents: {moon_markers_200: 17, earth_markers_200: 2, earth_den_pops: 0, done: 1b, moon_den_pops: 3, moon_mobs_48: 22, earth_animals_after_40s: 5, earth_animals_100: 2}
```
> function wild:test/status
```
Running function wild:test/status
```
> data get storage wild:dbg
```
Storage wild:dbg has the following contents: {later: {parts: 0, animals: 0, config: {rate: 100, spawning: 0b}}, now: {parts: 701, animals: 12, config: {rate: 100, spawning: 0b}}, s: {parts: 0, st: {village: 0, land_ok: 31, farm: 0, player: 0, crowd: 8, den_pops: 0, ground: 1, try: 69}, config: {rate: 100, spawning: 1b}, dens_loaded: 0, animals: 0}}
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
[13:42:14] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[13:42:14] [RCON Client /127.0.0.1 #7/INFO]: Thread RCON Client /127.0.0.1 shutting down
[13:42:14] [Server thread/INFO]: MoonTester[local] logged in with entity id 797 at (3000.5, 150.0, 3000.5)
[13:42:15] [Server thread/INFO]: [Essential Commands] Loading PlayerData for player with uuid '85096a39-3837-3873-855f-0609cf53b0b7'.
[13:42:15] [Server thread/INFO]: System chat: MoonTester joined the game
[13:42:15] [Server thread/INFO]: [Essential Commands] Loading PlayerProfile for player with uuid '85096a39-3837-3873-855f-0609cf53b0b7'.
[13:42:15] [Server thread/INFO]: Not sending network capabilities to MoonTester as JamLib is not installed
[13:42:19] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[13:42:19] [RCON Client /127.0.0.1 #8/INFO]: Thread RCON Client /127.0.0.1 shutting down
[13:42:24] [spark-monitoring-2-thread-4/WARN]: Timed out waiting for world statistics
[13:44:39] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[13:44:39] [RCON Client /127.0.0.1 #9/INFO]: Thread RCON Client /127.0.0.1 shutting down
[13:44:39] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[13:44:39] [RCON Client /127.0.0.1 #10/INFO]: Thread RCON Client /127.0.0.1 shutting down
[13:44:39] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[13:44:39] [RCON Client /127.0.0.1 #11/INFO]: Thread RCON Client /127.0.0.1 shutting down
[13:44:39] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[13:44:39] [RCON Client /127.0.0.1 #12/INFO]: Thread RCON Client /127.0.0.1 shutting down
[13:44:41] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[13:44:41] [Server thread/INFO]: MoonTester lost connection: Killed
[13:44:41] [Server thread/INFO]: System chat: MoonTester left the game
[13:44:41] [RCON Client /127.0.0.1 #13/INFO]: Thread RCON Client /127.0.0.1 shutting down
```
## Status
```
There are 1 of a max of 10 players online: Farmbot
installed datapack: v9
```
## Last stormtalon/error log lines
```
[13:39:29] [main/WARN]: Error loading class: com/simibubi/create/content/kinetics/base/BlockBreakingKineticBlockEntity (java.lang.ClassNotFoundException: com/simibubi/create/content/kinetics/base/BlockBreakingKineticBlockEntity)
[13:39:45] [main/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[13:39:45] [main/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Multi-version packs cannot support minimum version of less than 15, since this will leave versions in range unable to load pack.
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[13:39:45] [main/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[13:39:45] [main/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Multi-version packs cannot support minimum version of less than 15, since this will leave versions in range unable to load pack.
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[13:39:45] [main/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[13:39:45] [main/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[13:39:45] [main/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Multi-version packs cannot support minimum version of less than 15, since this will leave versions in range unable to load pack.
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[13:39:51] [Worker-Main-1/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/stairs.mcfunction, ignoring
[13:39:51] [Worker-Main-1/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/slab.mcfunction, ignoring
[13:39:51] [Worker-Main-1/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/click_effects.mcfunction, ignoring
[13:39:51] [Worker-Main-1/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/both.mcfunction, ignoring
[13:39:51] [Worker-Main-1/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/enable/global_sitting.mcfunction, ignoring
[13:39:51] [Worker-Main-1/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/enable/block_sitting.mcfunction, ignoring
[13:39:51] [Worker-Main-1/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/disable/global_sitting.mcfunction, ignoring
[13:39:51] [Worker-Main-1/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/disable/block_sitting.mcfunction, ignoring
[13:40:28] [Server thread/ERROR]: Some mod tried to create a chunk update packet, without the packet context present! This will cause issues!
[13:40:28] [Server thread/ERROR]: Please report this to mods in the stack-trace below!
java.lang.IllegalStateException
```
