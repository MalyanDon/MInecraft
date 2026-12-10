# Stormtalon server report
time: 2026-12-10 17:59:01 UTC  (23:29 IST)
## Commands from requests/commands.txt
> list
```
connect failed: [Errno 111] Connection refused
```
> function moon:test/dng_place
```
connect failed: [Errno 111] Connection refused
```
### log lines during these commands
```
```
## Status
```
connect failed: [Errno 111] Connection refused
installed datapack: v11
```
## Last stormtalon/error log lines
```
[17:58:57] [main/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[17:58:57] [main/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Multi-version packs cannot support minimum version of less than 15, since this will leave versions in range unable to load pack.
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[17:58:57] [main/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[17:58:57] [main/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Multi-version packs cannot support minimum version of less than 15, since this will leave versions in range unable to load pack.
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[17:58:57] [main/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[17:58:57] [main/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[17:58:57] [main/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Multi-version packs cannot support minimum version of less than 15, since this will leave versions in range unable to load pack.
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[17:59:03] [Worker-Main-1/ERROR]: Registry loading errors:
> Errors in registry minecraft:item_modifier:
>> Errors in element moon:dng/chart_keep:
java.lang.IllegalStateException: Failed to parse moon:dng/chart_keep from pack file/Moon_Datapack.zip
Caused by: java.lang.IllegalStateException: Not a JSON object: [{"type":"minecraft:exploration_map","decoration":"minecraft:red_x","destination":"#wild:on_hollow_crypt_maps","search_radius":100,"skip_existing_chunks":true,"zoom":2},{"type":"minecraft:set_components","components":{"minecraft:item_name":{"text":"Hollow Crypt Chart","color":"dark_aqua"}}}]
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
>> Errors in element moon:dng/chart_lunar:
java.lang.IllegalStateException: Failed to parse moon:dng/chart_lunar from pack file/Moon_Datapack.zip
Caused by: java.lang.IllegalStateException: Not a JSON object: [{"type":"minecraft:exploration_map","decoration":"minecraft:red_x","destination":"#moon:on_lunar_vault_maps","search_radius":100,"skip_existing_chunks":true,"zoom":2},{"type":"minecraft:set_components","components":{"minecraft:item_name":{"text":"Lunar Vault Chart","color":"light_purple"}}}]
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
>> Errors in element moon:dng/chart_warren:
java.lang.IllegalStateException: Failed to parse moon:dng/chart_warren from pack file/Moon_Datapack.zip
Caused by: java.lang.IllegalStateException: Not a JSON object: [{"type":"minecraft:exploration_map","decoration":"minecraft:red_x","destination":"#wild:on_beast_warren_maps","search_radius":100,"skip_existing_chunks":true,"zoom":2},{"type":"minecraft:set_components","components":{"minecraft:item_name":{"text":"Beast Warren Chart","color":"gold"}}}]
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
java.util.concurrent.ExecutionException: net.minecraft.ReportedException: Registry Loading
	at java.base/java.util.concurrent.CompletableFuture.wrapInExecutionException(CompletableFuture.java:345)
Caused by: net.minecraft.ReportedException: Registry Loading
	at knot//net.minecraft.resources.RegistryDataLoader.logErrors(RegistryDataLoader.java:294)
Caused by: java.lang.IllegalStateException: Failed to load registries due to errors
```
