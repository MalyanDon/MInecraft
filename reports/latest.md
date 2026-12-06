# Stormtalon server report
time: 2026-12-06 06:06:01 UTC  (11:36 IST)
## Installed Moon v21 (sha1 f4de1a199fcb336bf857806bf2fd8eeb78b94c45), previous one backed up as Moon_Datapack-20261206-060605.zip
**Moon v21 changes the dimension/terrain: a safe restart is queued (runs when no real players are online).**
```
Reloading!Reload failed; keeping old data
```
### log after /reload
```
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[06:06:05] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Multi-version packs cannot support minimum version of less than 15, since this will leave versions in range unable to load pack.
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[06:06:08] [Worker-Main-3/ERROR]: Registry loading errors:
> Errors in registry minecraft:advancement:
>> Errors in element moon:e1/mine:
java.lang.IllegalStateException: Failed to parse moon:e1/mine from pack file/Moon_Datapack.zip
Caused by: java.lang.IllegalStateException: Failed to parse either. First: Not a tag id; Second: Failed to parse either. First: Not a json array: "moon:e1_mine"; Second: Failed to get element moon:e1_mine from registry minecraft:worldgen/structure missed input: {"minecraft:location":{"structures":"moon:e1_mine"}} missed input: {"c":{"trigger":"minecraft:location","conditions":{"player":{"type":"minecraft:entity_properties","entity":"this","predicate":{"minecraft:location":{"structures":"moon:e1_mine"}}}}}}
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
>> Errors in element moon:e1/ruin:
java.lang.IllegalStateException: Failed to parse moon:e1/ruin from pack file/Moon_Datapack.zip
Caused by: java.lang.IllegalStateException: Failed to parse either. First: Not a tag id; Second: Failed to parse either. First: Not a json array: "moon:e1_ruin"; Second: Failed to get element moon:e1_ruin from registry minecraft:worldgen/structure missed input: {"minecraft:location":{"structures":"moon:e1_ruin"}} missed input: {"c":{"trigger":"minecraft:location","conditions":{"player":{"type":"minecraft:entity_properties","entity":"this","predicate":{"minecraft:location":{"structures":"moon:e1_ruin"}}}}}}
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
>> Errors in element moon:e1/wreck:
java.lang.IllegalStateException: Failed to parse moon:e1/wreck from pack file/Moon_Datapack.zip
Caused by: java.lang.IllegalStateException: Failed to parse either. First: Not a tag id; Second: Failed to parse either. First: Not a json array: "moon:e1_wreck"; Second: Failed to get element moon:e1_wreck from registry minecraft:worldgen/structure missed input: {"minecraft:location":{"structures":"moon:e1_wreck"}} missed input: {"c":{"trigger":"minecraft:location","conditions":{"player":{"type":"minecraft:entity_properties","entity":"this","predicate":{"minecraft:location":{"structures":"moon:e1_wreck"}}}}}}
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
> Errors in registry minecraft:predicate:
>> Errors in element moon:e1/in_mine:
java.lang.IllegalStateException: Failed to parse moon:e1/in_mine from pack file/Moon_Datapack.zip
Caused by: java.lang.IllegalStateException: Failed to parse either. First: Not a tag id; Second: Failed to parse either. First: Not a json array: "moon:e1_mine"; Second: Failed to get element moon:e1_mine from registry minecraft:worldgen/structure
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
>> Errors in element moon:e1/in_ruin:
java.lang.IllegalStateException: Failed to parse moon:e1/in_ruin from pack file/Moon_Datapack.zip
Caused by: java.lang.IllegalStateException: Failed to parse either. First: Not a tag id; Second: Failed to parse either. First: Not a json array: "moon:e1_ruin"; Second: Failed to get element moon:e1_ruin from registry minecraft:worldgen/structure
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
>> Errors in element moon:e1/in_wreck:
java.lang.IllegalStateException: Failed to parse moon:e1/in_wreck from pack file/Moon_Datapack.zip
Caused by: java.lang.IllegalStateException: Failed to parse either. First: Not a tag id; Second: Failed to parse either. First: Not a json array: "moon:e1_wreck"; Second: Failed to get element moon:e1_wreck from registry minecraft:worldgen/structure
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
>> Errors in element moon:e2/in_citadel:
java.lang.IllegalStateException: Failed to parse moon:e2/in_citadel from pack file/Moon_Datapack.zip
Caused by: java.lang.IllegalStateException: Failed to parse either. First: Not a tag id; Second: Failed to parse either. First: Not a json array: "moon:e2_citadel"; Second: Failed to get element moon:e2_citadel from registry minecraft:worldgen/structure missed input: {"minecraft:location":{"structures":"moon:e2_citadel"}}
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
>> Errors in element moon:e2/in_hive:
java.lang.IllegalStateException: Failed to parse moon:e2/in_hive from pack file/Moon_Datapack.zip
Caused by: java.lang.IllegalStateException: Failed to parse either. First: Not a tag id; Second: Failed to parse either. First: Not a json array: "moon:e2_hive"; Second: Failed to get element moon:e2_hive from registry minecraft:worldgen/structure missed input: {"minecraft:location":{"structures":"moon:e2_hive"}}
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
>> Errors in element moon:e2/in_monolith:
java.lang.IllegalStateException: Failed to parse moon:e2/in_monolith from pack file/Moon_Datapack.zip
Caused by: java.lang.IllegalStateException: Failed to parse either. First: Not a tag id; Second: Failed to parse either. First: Not a json array: "moon:e2_monolith"; Second: Failed to get element moon:e2_monolith from registry minecraft:worldgen/structure missed input: {"minecraft:location":{"structures":"moon:e2_monolith"}}
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
>> Errors in element moon:people/in_regolith:
java.lang.IllegalStateException: Failed to parse moon:people/in_regolith from pack file/Moon_Datapack.zip
Caused by: java.lang.IllegalStateException: Failed to parse either. First: Not a tag id; Second: Failed to parse either. First: Not a json array: "moon:station_regolith"; Second: Failed to get element moon:station_regolith from registry minecraft:worldgen/structure
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
>> Errors in element moon:people/in_seismic:
java.lang.IllegalStateException: Failed to parse moon:people/in_seismic from pack file/Moon_Datapack.zip
Caused by: java.lang.IllegalStateException: Failed to parse either. First: Not a tag id; Second: Failed to parse either. First: Not a json array: "moon:station_seismic"; Second: Failed to get element moon:station_seismic from registry minecraft:worldgen/structure
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
>> Errors in element moon:people/in_telescope:
java.lang.IllegalStateException: Failed to parse moon:people/in_telescope from pack file/Moon_Datapack.zip
Caused by: java.lang.IllegalStateException: Failed to parse either. First: Not a tag id; Second: Failed to parse either. First: Not a json array: "moon:station_telescope"; Second: Failed to get element moon:station_telescope from registry minecraft:worldgen/structure
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
java.util.concurrent.CompletionException: net.minecraft.ReportedException: Registry Loading
	at java.base/java.util.concurrent.CompletableFuture.wrapInCompletionException(CompletableFuture.java:323)
Caused by: net.minecraft.ReportedException: Registry Loading
	at knot//net.minecraft.resources.RegistryDataLoader.logErrors(RegistryDataLoader.java:294)
Caused by: java.lang.IllegalStateException: Failed to load registries due to errors
```
## Commands from requests/commands.txt
> list
```
There are 1 of a max of 10 players online: [AFK] Farmbot
```
### log lines during these commands
```
[06:06:16] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[06:06:16] [RCON Client /127.0.0.1 #12/INFO]: Thread RCON Client /127.0.0.1 shutting down
```
## Safe restart: Moon v21;
Server is back up after 50 s.
### startup lines (moon / errors)
```
[06:06:34] [main/WARN]: Error loading class: com/simibubi/create/content/kinetics/base/BlockBreakingKineticBlockEntity (java.lang.ClassNotFoundException: com/simibubi/create/content/kinetics/base/BlockBreakingKineticBlockEntity)
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
com.google.gson.JsonParseException: Multi-version packs cannot support minimum version of less than 15, since this will leave versions in range unable to load pack.
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
com.google.gson.JsonParseException: Multi-version packs cannot support minimum version of less than 15, since this will leave versions in range unable to load pack.
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
com.google.gson.JsonParseException: Multi-version packs cannot support minimum version of less than 15, since this will leave versions in range unable to load pack.
[06:07:03] [main/ERROR]: Failed to load function moon:e2/monolith_wake
java.util.concurrent.CompletionException: java.lang.IllegalArgumentException: Whilst parsing command on line 7: Can't parse particle options: No key color in MapLike[{}]
	at java.base/java.util.concurrent.CompletableFuture.wrapInCompletionException(CompletableFuture.java:323)
Caused by: java.lang.IllegalArgumentException: Whilst parsing command on line 7: Can't parse particle options: No key color in MapLike[{}]
[06:07:05] [Server thread/INFO]: Done (1.187s)! For help, type "help"
[06:07:06] [Server thread/INFO]: Saving chunks for level 'ServerLevel[world]'/moon:moon
[06:07:06] [Server thread/INFO]: Possible world ids: minecraft:overworld,moon:moon,minecraft:the_end,minecraft:the_nether
```
```
Clock moon:lunar is at 208900 tick(s)
There are 1 of a max of 10 players online: Farmbot
```
## Status
```
There are 1 of a max of 10 players online: Farmbot
installed datapack: v9
```
## Last stormtalon/error log lines
```
[06:06:34] [main/WARN]: Error loading class: com/simibubi/create/content/kinetics/base/BlockBreakingKineticBlockEntity (java.lang.ClassNotFoundException: com/simibubi/create/content/kinetics/base/BlockBreakingKineticBlockEntity)
[06:06:48] [main/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[06:06:48] [main/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Multi-version packs cannot support minimum version of less than 15, since this will leave versions in range unable to load pack.
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[06:06:48] [main/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[06:06:48] [main/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Multi-version packs cannot support minimum version of less than 15, since this will leave versions in range unable to load pack.
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[06:06:48] [main/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[06:06:48] [main/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[06:06:48] [main/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Multi-version packs cannot support minimum version of less than 15, since this will leave versions in range unable to load pack.
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[06:06:53] [Worker-Main-1/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/stairs.mcfunction, ignoring
[06:06:53] [Worker-Main-1/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/slab.mcfunction, ignoring
[06:06:53] [Worker-Main-1/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/click_effects.mcfunction, ignoring
[06:06:53] [Worker-Main-1/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/both.mcfunction, ignoring
[06:06:53] [Worker-Main-1/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/enable/global_sitting.mcfunction, ignoring
[06:06:53] [Worker-Main-1/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/enable/block_sitting.mcfunction, ignoring
[06:06:53] [Worker-Main-1/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/disable/global_sitting.mcfunction, ignoring
[06:06:53] [Worker-Main-1/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/disable/block_sitting.mcfunction, ignoring
[06:07:03] [main/ERROR]: Failed to load function moon:e2/monolith_wake
java.util.concurrent.CompletionException: java.lang.IllegalArgumentException: Whilst parsing command on line 7: Can't parse particle options: No key color in MapLike[{}]
	at java.base/java.util.concurrent.CompletableFuture.wrapInCompletionException(CompletableFuture.java:323)
Caused by: java.lang.IllegalArgumentException: Whilst parsing command on line 7: Can't parse particle options: No key color in MapLike[{}]
[06:07:34] [Server thread/ERROR]: Some mod tried to create a chunk update packet, without the packet context present! This will cause issues!
[06:07:34] [Server thread/ERROR]: Please report this to mods in the stack-trace below!
java.lang.IllegalStateException
```
