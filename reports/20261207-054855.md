# Stormtalon server report
time: 2026-12-07 05:44:01 UTC  (11:14 IST)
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
Storage moon:dbg has the following contents: {infernal: {parts: 0, body_on_boss: 1, hp_start: 13000, worldbreaker: 0, trophies: 0, hits: 16, offering_left: 0, defeated: 1b, atk: 3, phase: 3, summoned: 1, loot_items: 6, deaths: 0, killed: 1b, body: 1, dmg_x10: 132, body_left: 0}, primordial: {parts: 0, body_on_boss: 1, hp_start: 32000, worldbreaker: 0, trophies: 0, hits: 15, offering_left: 4, defeated: 1b, atk: 1, phase: 2, summoned: 1, loot_items: 5, deaths: 0, killed: 1b, body: 1, dmg_x10: 320, body_left: 0}, thornheart: {parts: 0, body_on_boss: 1, hp_start: 14000, worldbreaker: 0, trophies: 0, hits: 17, offering_left: 0, defeated: 1b, atk: 4, phase: 3, summoned: 1, loot_items: 9, deaths: 0, killed: 1b, body: 1, dmg_x10: 112, body_left: 0}}
```
(waited 90 s)
> data get storage moon:dbg qa.wb
```
Storage moon:dbg has the following contents: {infernal: {parts: 0, body_on_boss: 1, hp_start: 13000, worldbreaker: 0, trophies: 0, hits: 16, offering_left: 0, defeated: 1b, atk: 3, phase: 3, summoned: 1, loot_items: 6, deaths: 0, killed: 1b, body: 1, dmg_x10: 132, body_left: 0}, primordial: {parts: 0, body_on_boss: 1, hp_start: 32000, worldbreaker: 0, trophies: 0, hits: 15, offering_left: 4, defeated: 1b, atk: 1, phase: 2, summoned: 1, loot_items: 5, deaths: 0, killed: 1b, body: 1, dmg_x10: 320, body_left: 0}, thornheart: {parts: 0, body_on_boss: 1, hp_start: 14000, worldbreaker: 0, trophies: 0, hits: 17, offering_left: 0, defeated: 1b, atk: 4, phase: 3, summoned: 1, loot_items: 9, deaths: 0, killed: 1b, body: 1, dmg_x10: 112, body_left: 0}}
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

```
### log lines during these commands
```
[05:44:44] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[05:44:44] [RCON Client /127.0.0.1 #7/INFO]: Thread RCON Client /127.0.0.1 shutting down
[05:44:45] [Server thread/INFO]: MoonTester[local] logged in with entity id 691 at (3000.5, 150.0, 2990.5)
[05:44:45] [Server thread/INFO]: [Essential Commands] Loading PlayerData for player with uuid '85096a39-3837-3873-855f-0609cf53b0b7'.
[05:44:45] [Server thread/INFO]: System chat: MoonTester joined the game
[05:44:45] [Server thread/INFO]: [Essential Commands] Loading PlayerProfile for player with uuid '85096a39-3837-3873-855f-0609cf53b0b7'.
[05:44:45] [Server thread/INFO]: Not sending network capabilities to MoonTester as JamLib is not installed
[05:44:49] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[05:44:49] [RCON Client /127.0.0.1 #8/INFO]: Thread RCON Client /127.0.0.1 shutting down
[05:47:19] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[05:47:19] [RCON Client /127.0.0.1 #9/INFO]: Thread RCON Client /127.0.0.1 shutting down
[05:48:49] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[05:48:49] [RCON Client /127.0.0.1 #10/INFO]: Thread RCON Client /127.0.0.1 shutting down
[05:48:49] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[05:48:49] [RCON Client /127.0.0.1 #11/INFO]: Thread RCON Client /127.0.0.1 shutting down
[05:48:49] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[05:48:49] [RCON Client /127.0.0.1 #12/INFO]: Thread RCON Client /127.0.0.1 shutting down
[05:48:52] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[05:48:52] [RCON Client /127.0.0.1 #13/INFO]: Thread RCON Client /127.0.0.1 shutting down
[05:48:52] [Server thread/INFO]: MoonTester lost connection: Killed
[05:48:52] [Server thread/INFO]: System chat: MoonTester left the game
```
## Status
```
There are 1 of a max of 10 players online: Farmbot
installed datapack: v9
```
## Last stormtalon/error log lines
```
[05:42:16] [main/WARN]: Error loading class: com/simibubi/create/content/kinetics/base/BlockBreakingKineticBlockEntity (java.lang.ClassNotFoundException: com/simibubi/create/content/kinetics/base/BlockBreakingKineticBlockEntity)
[05:42:33] [main/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[05:42:33] [main/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Multi-version packs cannot support minimum version of less than 15, since this will leave versions in range unable to load pack.
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[05:42:33] [main/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[05:42:33] [main/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Multi-version packs cannot support minimum version of less than 15, since this will leave versions in range unable to load pack.
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[05:42:33] [main/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[05:42:33] [main/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[05:42:33] [main/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Multi-version packs cannot support minimum version of less than 15, since this will leave versions in range unable to load pack.
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[05:42:39] [Worker-Main-1/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/stairs.mcfunction, ignoring
[05:42:39] [Worker-Main-1/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/slab.mcfunction, ignoring
[05:42:39] [Worker-Main-1/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/click_effects.mcfunction, ignoring
[05:42:39] [Worker-Main-1/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/both.mcfunction, ignoring
[05:42:39] [Worker-Main-1/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/enable/global_sitting.mcfunction, ignoring
[05:42:39] [Worker-Main-1/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/enable/block_sitting.mcfunction, ignoring
[05:42:39] [Worker-Main-1/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/disable/global_sitting.mcfunction, ignoring
[05:42:39] [Worker-Main-1/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/disable/block_sitting.mcfunction, ignoring
[05:42:50] [spark-monitoring-2-thread-2/INFO]: [STDERR]: Uncaught exception thrown in thread spark-monitoring-2-thread-2
[05:42:50] [spark-monitoring-2-thread-2/INFO]: [STDERR]: java.lang.NullPointerException: Cannot invoke "net.minecraft.server.players.PlayerList.getPlayers()" because the return value of "net.minecraft.server.MinecraftServer.getPlayerList()" is null
[05:43:18] [Server thread/ERROR]: Some mod tried to create a chunk update packet, without the packet context present! This will cause issues!
[05:43:18] [Server thread/ERROR]: Please report this to mods in the stack-trace below!
java.lang.IllegalStateException
```
