# Stormtalon server report
time: 2026-12-07 09:56:01 UTC  (15:26 IST)
## Installed Moon v75 (sha1 a5594ea631d562af7414764f896ca8d0f1590998), previous one backed up as Moon_Datapack-20261207-095605.zip
**Moon v75 changes the dimension/terrain: a safe restart is queued (runs when no real players are online).**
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
[09:56:05] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[09:56:05] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[09:56:05] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Multi-version packs cannot support minimum version of less than 15, since this will leave versions in range unable to load pack.
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[09:56:22] [Server thread/ERROR]: Failed to load function moon:mob/mdrone/spawn_nobody
java.util.concurrent.CompletionException: java.lang.IllegalArgumentException: Whilst parsing command on line 2: Expected whitespace to end one argument, but found trailing data at position 503: ...cles:0b}]}<--[HERE]
	at java.base/java.util.concurrent.CompletableFuture.wrapInCompletionException(CompletableFuture.java:323)
Caused by: java.lang.IllegalArgumentException: Whilst parsing command on line 2: Expected whitespace to end one argument, but found trailing data at position 503: ...cles:0b}]}<--[HERE]
[09:56:22] [Server thread/ERROR]: Failed to load function moon:mob/miner/spawn_nobody
java.util.concurrent.CompletionException: java.lang.IllegalArgumentException: Whilst parsing command on line 2: Expected whitespace to end one argument, but found trailing data at position 470: ...cles:0b}]}<--[HERE]
	at java.base/java.util.concurrent.CompletableFuture.wrapInCompletionException(CompletableFuture.java:323)
Caused by: java.lang.IllegalArgumentException: Whilst parsing command on line 2: Expected whitespace to end one argument, but found trailing data at position 470: ...cles:0b}]}<--[HERE]
[09:56:22] [Server thread/ERROR]: Failed to load function moon:mob/wraith/spawn_nobody
java.util.concurrent.CompletionException: java.lang.IllegalArgumentException: Whilst parsing command on line 2: Expected whitespace to end one argument, but found trailing data at position 479: ...cles:0b}]}<--[HERE]
	at java.base/java.util.concurrent.CompletableFuture.wrapInCompletionException(CompletableFuture.java:323)
Caused by: java.lang.IllegalArgumentException: Whilst parsing command on line 2: Expected whitespace to end one argument, but found trailing data at position 479: ...cles:0b}]}<--[HERE]
[09:56:22] [Server thread/ERROR]: Failed to load function moon:mob/spitter/spawn_nobody
java.util.concurrent.CompletionException: java.lang.IllegalArgumentException: Whilst parsing command on line 2: Expected whitespace to end one argument, but found trailing data at position 435: ...cles:0b}]}<--[HERE]
	at java.base/java.util.concurrent.CompletableFuture.wrapInCompletionException(CompletableFuture.java:323)
Caused by: java.lang.IllegalArgumentException: Whilst parsing command on line 2: Expected whitespace to end one argument, but found trailing data at position 435: ...cles:0b}]}<--[HERE]
[09:56:22] [Server thread/ERROR]: Failed to load function moon:mob/sentinel/spawn_nobody
java.util.concurrent.CompletionException: java.lang.IllegalArgumentException: Whilst parsing command on line 2: Expected whitespace to end one argument, but found trailing data at position 488: ...cles:0b}]}<--[HERE]
	at java.base/java.util.concurrent.CompletableFuture.wrapInCompletionException(CompletableFuture.java:323)
Caused by: java.lang.IllegalArgumentException: Whilst parsing command on line 2: Expected whitespace to end one argument, but found trailing data at position 488: ...cles:0b}]}<--[HERE]
```
## Safe restart: Moon v75;manifest restart: load the new Dubai dimension (Moon v75) + Beast SMP 0.9.0;
Server is back up after 50 s.
### startup lines (moon / errors)
```
	- beastsmp 0.9.0
	- geckolib 5.5.7
[09:56:39] [main/WARN]: Error loading class: com/simibubi/create/content/kinetics/base/BlockBreakingKineticBlockEntity (java.lang.ClassNotFoundException: com/simibubi/create/content/kinetics/base/BlockBreakingKineticBlockEntity)
[09:56:49] [main/INFO]: [Beast SMP] creatures registered
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
com.google.gson.JsonParseException: Multi-version packs cannot support minimum version of less than 15, since this will leave versions in range unable to load pack.
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
com.google.gson.JsonParseException: Multi-version packs cannot support minimum version of less than 15, since this will leave versions in range unable to load pack.
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
com.google.gson.JsonParseException: Multi-version packs cannot support minimum version of less than 15, since this will leave versions in range unable to load pack.
[09:57:10] [main/ERROR]: Failed to load function moon:mob/mdrone/spawn_nobody
java.util.concurrent.CompletionException: java.lang.IllegalArgumentException: Whilst parsing command on line 2: Expected whitespace to end one argument, but found trailing data at position 503: ...cles:0b}]}<--[HERE]
	at java.base/java.util.concurrent.CompletableFuture.wrapInCompletionException(CompletableFuture.java:323)
Caused by: java.lang.IllegalArgumentException: Whilst parsing command on line 2: Expected whitespace to end one argument, but found trailing data at position 503: ...cles:0b}]}<--[HERE]
[09:57:10] [main/ERROR]: Failed to load function moon:mob/miner/spawn_nobody
java.util.concurrent.CompletionException: java.lang.IllegalArgumentException: Whilst parsing command on line 2: Expected whitespace to end one argument, but found trailing data at position 470: ...cles:0b}]}<--[HERE]
	at java.base/java.util.concurrent.CompletableFuture.wrapInCompletionException(CompletableFuture.java:323)
Caused by: java.lang.IllegalArgumentException: Whilst parsing command on line 2: Expected whitespace to end one argument, but found trailing data at position 470: ...cles:0b}]}<--[HERE]
[09:57:10] [main/ERROR]: Failed to load function moon:mob/wraith/spawn_nobody
java.util.concurrent.CompletionException: java.lang.IllegalArgumentException: Whilst parsing command on line 2: Expected whitespace to end one argument, but found trailing data at position 479: ...cles:0b}]}<--[HERE]
	at java.base/java.util.concurrent.CompletableFuture.wrapInCompletionException(CompletableFuture.java:323)
Caused by: java.lang.IllegalArgumentException: Whilst parsing command on line 2: Expected whitespace to end one argument, but found trailing data at position 479: ...cles:0b}]}<--[HERE]
[09:57:10] [main/ERROR]: Failed to load function moon:mob/spitter/spawn_nobody
java.util.concurrent.CompletionException: java.lang.IllegalArgumentException: Whilst parsing command on line 2: Expected whitespace to end one argument, but found trailing data at position 435: ...cles:0b}]}<--[HERE]
	at java.base/java.util.concurrent.CompletableFuture.wrapInCompletionException(CompletableFuture.java:323)
Caused by: java.lang.IllegalArgumentException: Whilst parsing command on line 2: Expected whitespace to end one argument, but found trailing data at position 435: ...cles:0b}]}<--[HERE]
[09:57:10] [main/ERROR]: Failed to load function moon:mob/sentinel/spawn_nobody
java.util.concurrent.CompletionException: java.lang.IllegalArgumentException: Whilst parsing command on line 2: Expected whitespace to end one argument, but found trailing data at position 488: ...cles:0b}]}<--[HERE]
	at java.base/java.util.concurrent.CompletableFuture.wrapInCompletionException(CompletableFuture.java:323)
Caused by: java.lang.IllegalArgumentException: Whilst parsing command on line 2: Expected whitespace to end one argument, but found trailing data at position 488: ...cles:0b}]}<--[HERE]
[09:57:13] [Server thread/INFO]: Done (1.262s)! For help, type "help"
[09:57:13] [Server thread/INFO]: Saving chunks for level 'ServerLevel[world]'/moon:moon
[09:57:14] [Server thread/INFO]: Possible world ids: worldbosses:worldbreaker,minecraft:overworld,moon:moon,minecraft:the_end,dubai:dubai,minecraft:the_nether
```
```
Clock moon:lunar is at 1806111 tick(s)
There are 1 of a max of 10 players online: Farmbot
```
## Status
```
There are 1 of a max of 10 players online: Farmbot
installed datapack: v10
```
## Last stormtalon/error log lines
```
[09:56:53] [main/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[09:56:53] [main/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[09:56:53] [main/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Multi-version packs cannot support minimum version of less than 15, since this will leave versions in range unable to load pack.
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[09:56:59] [Worker-Main-1/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/stairs.mcfunction, ignoring
[09:56:59] [Worker-Main-1/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/slab.mcfunction, ignoring
[09:56:59] [Worker-Main-1/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/click_effects.mcfunction, ignoring
[09:56:59] [Worker-Main-1/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/both.mcfunction, ignoring
[09:56:59] [Worker-Main-1/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/enable/global_sitting.mcfunction, ignoring
[09:56:59] [Worker-Main-1/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/enable/block_sitting.mcfunction, ignoring
[09:56:59] [Worker-Main-1/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/disable/global_sitting.mcfunction, ignoring
[09:56:59] [Worker-Main-1/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/disable/block_sitting.mcfunction, ignoring
[09:57:10] [main/ERROR]: Failed to load function moon:mob/mdrone/spawn_nobody
java.util.concurrent.CompletionException: java.lang.IllegalArgumentException: Whilst parsing command on line 2: Expected whitespace to end one argument, but found trailing data at position 503: ...cles:0b}]}<--[HERE]
	at java.base/java.util.concurrent.CompletableFuture.wrapInCompletionException(CompletableFuture.java:323)
Caused by: java.lang.IllegalArgumentException: Whilst parsing command on line 2: Expected whitespace to end one argument, but found trailing data at position 503: ...cles:0b}]}<--[HERE]
[09:57:10] [main/ERROR]: Failed to load function moon:mob/miner/spawn_nobody
java.util.concurrent.CompletionException: java.lang.IllegalArgumentException: Whilst parsing command on line 2: Expected whitespace to end one argument, but found trailing data at position 470: ...cles:0b}]}<--[HERE]
	at java.base/java.util.concurrent.CompletableFuture.wrapInCompletionException(CompletableFuture.java:323)
Caused by: java.lang.IllegalArgumentException: Whilst parsing command on line 2: Expected whitespace to end one argument, but found trailing data at position 470: ...cles:0b}]}<--[HERE]
[09:57:10] [main/ERROR]: Failed to load function moon:mob/wraith/spawn_nobody
java.util.concurrent.CompletionException: java.lang.IllegalArgumentException: Whilst parsing command on line 2: Expected whitespace to end one argument, but found trailing data at position 479: ...cles:0b}]}<--[HERE]
	at java.base/java.util.concurrent.CompletableFuture.wrapInCompletionException(CompletableFuture.java:323)
Caused by: java.lang.IllegalArgumentException: Whilst parsing command on line 2: Expected whitespace to end one argument, but found trailing data at position 479: ...cles:0b}]}<--[HERE]
[09:57:10] [main/ERROR]: Failed to load function moon:mob/spitter/spawn_nobody
java.util.concurrent.CompletionException: java.lang.IllegalArgumentException: Whilst parsing command on line 2: Expected whitespace to end one argument, but found trailing data at position 435: ...cles:0b}]}<--[HERE]
	at java.base/java.util.concurrent.CompletableFuture.wrapInCompletionException(CompletableFuture.java:323)
Caused by: java.lang.IllegalArgumentException: Whilst parsing command on line 2: Expected whitespace to end one argument, but found trailing data at position 435: ...cles:0b}]}<--[HERE]
[09:57:10] [main/ERROR]: Failed to load function moon:mob/sentinel/spawn_nobody
java.util.concurrent.CompletionException: java.lang.IllegalArgumentException: Whilst parsing command on line 2: Expected whitespace to end one argument, but found trailing data at position 488: ...cles:0b}]}<--[HERE]
	at java.base/java.util.concurrent.CompletableFuture.wrapInCompletionException(CompletableFuture.java:323)
Caused by: java.lang.IllegalArgumentException: Whilst parsing command on line 2: Expected whitespace to end one argument, but found trailing data at position 488: ...cles:0b}]}<--[HERE]
[09:57:40] [Server thread/ERROR]: Some mod tried to create a chunk update packet, without the packet context present! This will cause issues!
[09:57:40] [Server thread/ERROR]: Please report this to mods in the stack-trace below!
java.lang.IllegalStateException
```
