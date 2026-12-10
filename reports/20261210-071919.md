# Stormtalon server report
time: 2026-12-10 07:19:01 UTC  (12:49 IST)
## Installed Wild v22 (sha1 7c54f88b2db5ed7c960dfb14f9e27f19c189fab6)
```
Reloading!Reload failed; keeping old data
```
### log after /reload
```
[07:19:04] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[07:19:04] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[07:19:04] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Multi-version packs cannot support minimum version of less than 15, since this will leave versions in range unable to load pack.
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[07:19:08] [Worker-Main-2/ERROR]: Registry loading errors:
> Errors in registry minecraft:advancement:
>> Errors in element wild:ws/place:
java.lang.IllegalStateException: Failed to parse wild:ws/place from pack file/Wild_Datapack.zip
Caused by: java.lang.IllegalStateException: Not a JSON object: [{"type":"minecraft:location_check","predicate":{"block":{"blocks":"minecraft:lodestone"}}},{"type":"minecraft:match_tool","predicate":{"items":"minecraft:lodestone","predicates":{"minecraft:custom_data":{"waystone":true}}}}] missed input: {"c":{"trigger":"minecraft:placed_block","conditions":{"location":[{"type":"minecraft:location_check","predicate":{"block":{"blocks":"minecraft:lodestone"}}},{"type":"minecraft:match_tool","predicate":{"items":"minecraft:lodestone","predicates":{"minecraft:custom_data":{"waystone":true}}}}]}}}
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
There are 1 of a max of 10 players online: Farmbot
```
> data get storage wild:dbg
```
Storage wild:dbg has the following contents: {later: {parts: 0, animals: 0, config: {rate: 100, spawning: 0b}}, hb_last: "8", va: {total: 0, near_count: 0, players: [], villagers: 98, near: []}, now: {parts: 701, animals: 12, config: {rate: 100, spawning: 0b}}, s: {parts: 0, config: {rate: 100, spawning: 1b}, st: {crowd: 67, den_pops: 1, village: 434, ground: 93, land_ok: 496, farm: 6, try: 1719, player: 0}, hb: {do: 18, seen: 18, attacker: 18}, animals: 0, dens_loaded: 0}}
```
### log lines during these commands
```
[07:19:16] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[07:19:16] [RCON Client /127.0.0.1 #8/INFO]: Thread RCON Client /127.0.0.1 shutting down
[07:19:16] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[07:19:16] [RCON Client /127.0.0.1 #9/INFO]: Thread RCON Client /127.0.0.1 shutting down
```
## Status
```
There are 1 of a max of 10 players online: Farmbot
installed datapack: v11
```
## Last stormtalon/error log lines
```
com.google.gson.JsonParseException: Multi-version packs cannot support minimum version of less than 15, since this will leave versions in range unable to load pack.
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[07:13:44] [Worker-Main-1/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/stairs.mcfunction, ignoring
[07:13:44] [Worker-Main-1/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/slab.mcfunction, ignoring
[07:13:44] [Worker-Main-1/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/click_effects.mcfunction, ignoring
[07:13:44] [Worker-Main-1/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/both.mcfunction, ignoring
[07:13:44] [Worker-Main-1/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/enable/global_sitting.mcfunction, ignoring
[07:13:44] [Worker-Main-1/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/enable/block_sitting.mcfunction, ignoring
[07:13:44] [Worker-Main-1/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/disable/global_sitting.mcfunction, ignoring
[07:13:44] [Worker-Main-1/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/disable/block_sitting.mcfunction, ignoring
[07:13:49] [Minecraft Services Discovery/ERROR]: Failed to request Minecraft Services public key
com.mojang.authlib.exceptions.MinecraftClientException: Failed to read from https://api.minecraftservices.com/publickeys due to Read timed out
Caused by: java.net.SocketTimeoutException: Read timed out
[07:13:56] [main/ERROR]: Failed to load function wild:test/va_player
java.util.concurrent.CompletionException: java.lang.IllegalArgumentException: Whilst parsing command on line 5: Unknown or incomplete command. See below for error at position 88: ...llage_near<--[HERE]
	at java.base/java.util.concurrent.CompletableFuture.wrapInCompletionException(CompletableFuture.java:323)
Caused by: java.lang.IllegalArgumentException: Whilst parsing command on line 5: Unknown or incomplete command. See below for error at position 88: ...llage_near<--[HERE]
[07:14:31] [Server thread/ERROR]: Some mod tried to create a chunk update packet, without the packet context present! This will cause issues!
[07:14:31] [Server thread/ERROR]: Please report this to mods in the stack-trace below!
java.lang.IllegalStateException
[07:19:04] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[07:19:04] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[07:19:04] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Multi-version packs cannot support minimum version of less than 15, since this will leave versions in range unable to load pack.
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[07:19:08] [Worker-Main-2/ERROR]: Registry loading errors:
> Errors in registry minecraft:advancement:
>> Errors in element wild:ws/place:
java.lang.IllegalStateException: Failed to parse wild:ws/place from pack file/Wild_Datapack.zip
Caused by: java.lang.IllegalStateException: Not a JSON object: [{"type":"minecraft:location_check","predicate":{"block":{"blocks":"minecraft:lodestone"}}},{"type":"minecraft:match_tool","predicate":{"items":"minecraft:lodestone","predicates":{"minecraft:custom_data":{"waystone":true}}}}] missed input: {"c":{"trigger":"minecraft:placed_block","conditions":{"location":[{"type":"minecraft:location_check","predicate":{"block":{"blocks":"minecraft:lodestone"}}},{"type":"minecraft:match_tool","predicate":{"items":"minecraft:lodestone","predicates":{"minecraft:custom_data":{"waystone":true}}}}]}}}
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
java.util.concurrent.CompletionException: net.minecraft.ReportedException: Registry Loading
	at java.base/java.util.concurrent.CompletableFuture.wrapInCompletionException(CompletableFuture.java:323)
Caused by: net.minecraft.ReportedException: Registry Loading
	at knot//net.minecraft.resources.RegistryDataLoader.logErrors(RegistryDataLoader.java:294)
Caused by: java.lang.IllegalStateException: Failed to load registries due to errors
```
