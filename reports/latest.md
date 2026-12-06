# Stormtalon server report
time: 2026-12-06 06:15:01 UTC  (11:45 IST)
## Installed Moon v23 (sha1 95b1a761de6225d7e95474fb0993b835d7a0c861), previous one backed up as Moon_Datapack-20261206-061505.zip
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
[06:15:05] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[06:15:05] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[06:15:05] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Multi-version packs cannot support minimum version of less than 15, since this will leave versions in range unable to load pack.
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
```
## Installed Wild v1 (sha1 33a9ac03f115ab777226639ead3cc8c376860567)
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
[06:15:23] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[06:15:23] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[06:15:23] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Multi-version packs cannot support minimum version of less than 15, since this will leave versions in range unable to load pack.
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[06:15:37] [Server thread/INFO]: System chat: Farmbot has made the advancement [Wild Earth]
```
## Commands from requests/commands.txt
(waited 20 s)
> function wild:config/off
```
Running function wild:config/off
```
> function wild:test/full_check
```
Running function wild:test/full_check
```
> function moon:test/full_check
```
Running function moon:test/full_check
```
(waited 10 s)
> data get storage wild:dbg
```
Storage wild:dbg has the following contents: {later: {parts: 0, animals: 0, config: {rate: 100, spawning: 0b}}, s: {parts: 0, animals: 0, config: {rate: 100, spawning: 0b}}, now: {parts: 701, animals: 12, config: {rate: 100, spawning: 0b}}}
```
> data get storage moon:dbg z
```
Storage moon:dbg has the following contents: {mobs_now: {parts: 446, cores: 14, mobs: 14}, mobs: {parts: 0, cores: 0, mobs: 0}, boss: {parts: 70, state: 0, max: 11000, arenas: 1, hp: 11000, fx: 0, atk: 0, bosses: 1}}
```
### log lines during these commands
```
[06:16:01] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[06:16:01] [RCON Client /127.0.0.1 #17/INFO]: Thread RCON Client /127.0.0.1 shutting down
[06:16:01] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[06:16:02] [RCON Client /127.0.0.1 #18/INFO]: Thread RCON Client /127.0.0.1 shutting down
[06:16:02] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[06:16:02] [RCON Client /127.0.0.1 #19/INFO]: Thread RCON Client /127.0.0.1 shutting down
[06:16:12] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[06:16:12] [RCON Client /127.0.0.1 #20/INFO]: Thread RCON Client /127.0.0.1 shutting down
[06:16:12] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[06:16:12] [RCON Client /127.0.0.1 #21/INFO]: Thread RCON Client /127.0.0.1 shutting down
```
## Status
```
There are 1 of a max of 10 players online: Farmbot
installed datapack: v9
```
## Last stormtalon/error log lines
```
[06:11:08] [Worker-Main-2/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/click_effects.mcfunction, ignoring
[06:11:08] [Worker-Main-2/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/both.mcfunction, ignoring
[06:11:08] [Worker-Main-2/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/enable/global_sitting.mcfunction, ignoring
[06:11:08] [Worker-Main-2/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/enable/block_sitting.mcfunction, ignoring
[06:11:08] [Worker-Main-2/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/disable/global_sitting.mcfunction, ignoring
[06:11:08] [Worker-Main-2/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/disable/block_sitting.mcfunction, ignoring
[06:15:05] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[06:15:05] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[06:15:05] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Multi-version packs cannot support minimum version of less than 15, since this will leave versions in range unable to load pack.
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[06:15:06] [Worker-Main-3/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/stairs.mcfunction, ignoring
[06:15:06] [Worker-Main-3/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/slab.mcfunction, ignoring
[06:15:06] [Worker-Main-3/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/click_effects.mcfunction, ignoring
[06:15:06] [Worker-Main-3/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/both.mcfunction, ignoring
[06:15:06] [Worker-Main-3/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/enable/global_sitting.mcfunction, ignoring
[06:15:06] [Worker-Main-3/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/enable/block_sitting.mcfunction, ignoring
[06:15:06] [Worker-Main-3/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/disable/global_sitting.mcfunction, ignoring
[06:15:06] [Worker-Main-3/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/disable/block_sitting.mcfunction, ignoring
[06:15:23] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[06:15:23] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[06:15:23] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Multi-version packs cannot support minimum version of less than 15, since this will leave versions in range unable to load pack.
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[06:15:26] [Worker-Main-3/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/stairs.mcfunction, ignoring
[06:15:26] [Worker-Main-3/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/slab.mcfunction, ignoring
[06:15:26] [Worker-Main-3/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/click_effects.mcfunction, ignoring
[06:15:26] [Worker-Main-3/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/both.mcfunction, ignoring
[06:15:26] [Worker-Main-3/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/enable/global_sitting.mcfunction, ignoring
[06:15:26] [Worker-Main-3/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/enable/block_sitting.mcfunction, ignoring
[06:15:26] [Worker-Main-3/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/disable/global_sitting.mcfunction, ignoring
[06:15:26] [Worker-Main-3/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/disable/block_sitting.mcfunction, ignoring
```
