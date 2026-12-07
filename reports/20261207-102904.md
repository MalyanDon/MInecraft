# Stormtalon server report
time: 2026-12-07 10:29:01 UTC  (15:59 IST)
## Beast SMP mod 0.11.0 copied into mods/ - takes effect at the next safe restart
## Restart queued but player count can't be read (needs CMD_METHOD=rcon and a running server) - not restarting.
## Status
```
connect failed: [Errno 111] Connection refused
installed datapack: v10
```
## Last stormtalon/error log lines
```
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[10:27:27] [main/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Multi-version packs cannot support minimum version of less than 15, since this will leave versions in range unable to load pack.
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[10:27:34] [Worker-Main-1/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/stairs.mcfunction, ignoring
[10:27:34] [Worker-Main-1/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/slab.mcfunction, ignoring
[10:27:34] [Worker-Main-1/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/click_effects.mcfunction, ignoring
[10:27:34] [Worker-Main-1/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/both.mcfunction, ignoring
[10:27:34] [Worker-Main-1/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/enable/global_sitting.mcfunction, ignoring
[10:27:34] [Worker-Main-1/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/enable/block_sitting.mcfunction, ignoring
[10:27:34] [Worker-Main-1/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/disable/global_sitting.mcfunction, ignoring
[10:27:34] [Worker-Main-1/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/disable/block_sitting.mcfunction, ignoring
[10:27:45] [main/ERROR]: Failed to load function moon:mob/mdrone/spawn_nobody
java.util.concurrent.CompletionException: java.lang.IllegalArgumentException: Whilst parsing command on line 2: Expected whitespace to end one argument, but found trailing data at position 503: ...cles:0b}]}<--[HERE]
	at java.base/java.util.concurrent.CompletableFuture.wrapInCompletionException(CompletableFuture.java:323)
Caused by: java.lang.IllegalArgumentException: Whilst parsing command on line 2: Expected whitespace to end one argument, but found trailing data at position 503: ...cles:0b}]}<--[HERE]
[10:27:45] [main/ERROR]: Failed to load function moon:mob/miner/spawn_nobody
java.util.concurrent.CompletionException: java.lang.IllegalArgumentException: Whilst parsing command on line 2: Expected whitespace to end one argument, but found trailing data at position 470: ...cles:0b}]}<--[HERE]
	at java.base/java.util.concurrent.CompletableFuture.wrapInCompletionException(CompletableFuture.java:323)
Caused by: java.lang.IllegalArgumentException: Whilst parsing command on line 2: Expected whitespace to end one argument, but found trailing data at position 470: ...cles:0b}]}<--[HERE]
[10:27:45] [main/ERROR]: Failed to load function moon:mob/wraith/spawn_nobody
java.util.concurrent.CompletionException: java.lang.IllegalArgumentException: Whilst parsing command on line 2: Expected whitespace to end one argument, but found trailing data at position 479: ...cles:0b}]}<--[HERE]
	at java.base/java.util.concurrent.CompletableFuture.wrapInCompletionException(CompletableFuture.java:323)
Caused by: java.lang.IllegalArgumentException: Whilst parsing command on line 2: Expected whitespace to end one argument, but found trailing data at position 479: ...cles:0b}]}<--[HERE]
[10:27:45] [main/ERROR]: Failed to load function moon:mob/spitter/spawn_nobody
java.util.concurrent.CompletionException: java.lang.IllegalArgumentException: Whilst parsing command on line 2: Expected whitespace to end one argument, but found trailing data at position 435: ...cles:0b}]}<--[HERE]
	at java.base/java.util.concurrent.CompletableFuture.wrapInCompletionException(CompletableFuture.java:323)
Caused by: java.lang.IllegalArgumentException: Whilst parsing command on line 2: Expected whitespace to end one argument, but found trailing data at position 435: ...cles:0b}]}<--[HERE]
[10:27:45] [main/ERROR]: Failed to load function moon:mob/sentinel/spawn_nobody
java.util.concurrent.CompletionException: java.lang.IllegalArgumentException: Whilst parsing command on line 2: Expected whitespace to end one argument, but found trailing data at position 488: ...cles:0b}]}<--[HERE]
	at java.base/java.util.concurrent.CompletableFuture.wrapInCompletionException(CompletableFuture.java:323)
Caused by: java.lang.IllegalArgumentException: Whilst parsing command on line 2: Expected whitespace to end one argument, but found trailing data at position 488: ...cles:0b}]}<--[HERE]
[10:28:11] [Server thread/ERROR]: Some mod tried to create a chunk update packet, without the packet context present! This will cause issues!
[10:28:11] [Server thread/ERROR]: Please report this to mods in the stack-trace below!
java.lang.IllegalStateException
[10:28:55] [Server thread/ERROR]: Cannot create backup due to executor being terminated.
[10:28:55] [Server thread/ERROR]: Cannot create backup due to executor being terminated.
[10:28:57] [Server thread/ERROR]: Cannot create backup due to executor being terminated.
[10:28:57] [Server thread/ERROR]: Cannot create backup due to executor being terminated.
```
