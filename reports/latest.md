# Stormtalon server report
time: 2026-12-06 14:17:01 UTC  (19:47 IST)
## Commands from requests/commands.txt
(waited 5 s)
> function moon:test/mobs_clear
```
Running function moon:test/mobs_clear
```
> function moon:test/mobs_report
```
Running function moon:test/mobs_report
```
> data get storage moon:dbg m
```
Storage moon:dbg has the following contents: {parts: 0, mobs: 0, cores: 0}
```
> REFUSED (not on the Stormtalon allowlist): execute in moon:moon run forceload add 2990 2990 3010 3010
(waited 3 s)
> REFUSED (not on the Stormtalon allowlist): execute in moon:moon positioned 3000 150 3000 run function moon:test/summon_reaver
(waited 2 s)
> function moon:test/mobs_report
```
Running function moon:test/mobs_report
```
> data get storage moon:dbg m
```
Storage moon:dbg has the following contents: {parts: 0, mobs: 0, cores: 0}
```
> function moon:test/mobs_clear
```
Running function moon:test/mobs_clear
```
> REFUSED (not on the Stormtalon allowlist): execute in moon:moon run forceload remove 2990 2990 3010 3010
### log lines during these commands
```
[14:17:09] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[14:17:09] [RCON Client /127.0.0.1 #53/INFO]: Thread RCON Client /127.0.0.1 shutting down
[14:17:09] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[14:17:09] [RCON Client /127.0.0.1 #54/INFO]: Thread RCON Client /127.0.0.1 shutting down
[14:17:09] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[14:17:09] [RCON Client /127.0.0.1 #55/INFO]: Thread RCON Client /127.0.0.1 shutting down
[14:17:12] [Server thread/INFO]: System chat: Summoned new Minecart
[14:17:14] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[14:17:14] [RCON Client /127.0.0.1 #56/INFO]: Thread RCON Client /127.0.0.1 shutting down
[14:17:14] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[14:17:14] [RCON Client /127.0.0.1 #57/INFO]: Thread RCON Client /127.0.0.1 shutting down
[14:17:14] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[14:17:14] [RCON Client /127.0.0.1 #58/INFO]: Thread RCON Client /127.0.0.1 shutting down
```
## Status
```
There are 2 of a max of 10 players online: [AFK] Farmbot, Shini
installed datapack: v9
```
## Last stormtalon/error log lines
```
[14:05:36] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
[14:05:36] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
[14:05:36] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
[14:14:05] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[14:14:05] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[14:14:05] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Multi-version packs cannot support minimum version of less than 15, since this will leave versions in range unable to load pack.
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[14:14:08] [Worker-Main-7/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/stairs.mcfunction, ignoring
[14:14:08] [Worker-Main-7/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/slab.mcfunction, ignoring
[14:14:08] [Worker-Main-7/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/click_effects.mcfunction, ignoring
[14:14:08] [Worker-Main-7/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/both.mcfunction, ignoring
[14:14:08] [Worker-Main-7/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/enable/global_sitting.mcfunction, ignoring
[14:14:08] [Worker-Main-7/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/enable/block_sitting.mcfunction, ignoring
[14:14:08] [Worker-Main-7/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/disable/global_sitting.mcfunction, ignoring
[14:14:08] [Worker-Main-7/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/disable/block_sitting.mcfunction, ignoring
[14:14:33] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[14:14:33] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[14:14:33] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Multi-version packs cannot support minimum version of less than 15, since this will leave versions in range unable to load pack.
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[14:14:35] [Worker-Main-7/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/stairs.mcfunction, ignoring
[14:14:35] [Worker-Main-7/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/slab.mcfunction, ignoring
[14:14:35] [Worker-Main-7/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/click_effects.mcfunction, ignoring
[14:14:35] [Worker-Main-7/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/both.mcfunction, ignoring
[14:14:35] [Worker-Main-7/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/enable/global_sitting.mcfunction, ignoring
[14:14:35] [Worker-Main-7/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/enable/block_sitting.mcfunction, ignoring
[14:14:35] [Worker-Main-7/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/disable/global_sitting.mcfunction, ignoring
[14:14:35] [Worker-Main-7/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/disable/block_sitting.mcfunction, ignoring
[14:15:07] [Server thread/ERROR]: Some mod tried to create a chunk update packet, without the packet context present! This will cause issues!
[14:15:07] [Server thread/ERROR]: Please report this to mods in the stack-trace below!
java.lang.IllegalStateException
```
