# Stormtalon server report
time: 2026-12-06 12:16:01 UTC  (17:46 IST)
## Installed Wild v7 (sha1 e8c27c4a517c93e9d8799b96965557461ee9de89)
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
[12:16:04] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[12:16:04] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[12:16:04] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Multi-version packs cannot support minimum version of less than 15, since this will leave versions in range unable to load pack.
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
```
## Commands from requests/commands.txt
(waited 10 s)
> list
```
There are 1 of a max of 10 players online: [AFK] Farmbot
```
> function moon:test/qa_players
```
Running function moon:test/qa_players
```
> data get storage moon:dbg qa.pl
```
Found no elements matching qa.pl
```
(waited 45 s)
> function moon:test/qa_players
```
Running function moon:test/qa_players
```
> data get storage moon:dbg qa.pl
```
Found no elements matching qa.pl
```
(waited 45 s)
> function moon:test/qa_players
```
Running function moon:test/qa_players
```
> data get storage moon:dbg qa.pl
```
Found no elements matching qa.pl
```
> data get storage moon:dbg qa.pl_world_animals
```
Storage moon:dbg has the following contents: 0
```
> function wild:test/status
```
Running function wild:test/status
```
> data get storage wild:dbg
```
Storage wild:dbg has the following contents: {later: {parts: 0, animals: 0, config: {rate: 100, spawning: 0b}}, now: {parts: 701, animals: 12, config: {rate: 100, spawning: 0b}}, s: {parts: 0, st: {village: 0, land_ok: 0, farm: 0, player: 0, crowd: 0, ground: 0, try: 0}, config: {rate: 100, spawning: 1b}, animals: 0}}
```
### log lines during these commands
```
[12:16:32] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[12:16:32] [RCON Client /127.0.0.1 #209/INFO]: Thread RCON Client /127.0.0.1 shutting down
[12:16:32] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[12:16:32] [RCON Client /127.0.0.1 #210/INFO]: Thread RCON Client /127.0.0.1 shutting down
[12:16:32] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[12:16:32] [RCON Client /127.0.0.1 #211/INFO]: Thread RCON Client /127.0.0.1 shutting down
[12:17:17] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[12:17:17] [RCON Client /127.0.0.1 #212/INFO]: Thread RCON Client /127.0.0.1 shutting down
[12:17:17] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[12:17:17] [RCON Client /127.0.0.1 #213/INFO]: Thread RCON Client /127.0.0.1 shutting down
[12:18:02] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[12:18:02] [RCON Client /127.0.0.1 #214/INFO]: Thread RCON Client /127.0.0.1 shutting down
[12:18:02] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[12:18:02] [RCON Client /127.0.0.1 #215/INFO]: Thread RCON Client /127.0.0.1 shutting down
[12:18:02] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[12:18:02] [RCON Client /127.0.0.1 #216/INFO]: Thread RCON Client /127.0.0.1 shutting down
[12:18:02] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[12:18:02] [RCON Client /127.0.0.1 #217/INFO]: Thread RCON Client /127.0.0.1 shutting down
[12:18:02] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[12:18:02] [RCON Client /127.0.0.1 #218/INFO]: Thread RCON Client /127.0.0.1 shutting down
```
## Status
```
There are 1 of a max of 10 players online: [AFK] Farmbot
installed datapack: v9
```
## Last stormtalon/error log lines
```
[12:08:31] [Worker-Main-16/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/click_effects.mcfunction, ignoring
[12:08:31] [Worker-Main-16/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/both.mcfunction, ignoring
[12:08:31] [Worker-Main-16/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/enable/global_sitting.mcfunction, ignoring
[12:08:31] [Worker-Main-16/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/enable/block_sitting.mcfunction, ignoring
[12:08:31] [Worker-Main-16/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/disable/global_sitting.mcfunction, ignoring
[12:08:31] [Worker-Main-16/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/disable/block_sitting.mcfunction, ignoring
[12:12:04] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[12:12:04] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[12:12:04] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Multi-version packs cannot support minimum version of less than 15, since this will leave versions in range unable to load pack.
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[12:12:06] [Worker-Main-16/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/stairs.mcfunction, ignoring
[12:12:06] [Worker-Main-16/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/slab.mcfunction, ignoring
[12:12:06] [Worker-Main-16/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/click_effects.mcfunction, ignoring
[12:12:06] [Worker-Main-16/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/both.mcfunction, ignoring
[12:12:06] [Worker-Main-16/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/enable/global_sitting.mcfunction, ignoring
[12:12:06] [Worker-Main-16/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/enable/block_sitting.mcfunction, ignoring
[12:12:06] [Worker-Main-16/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/disable/global_sitting.mcfunction, ignoring
[12:12:06] [Worker-Main-16/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/disable/block_sitting.mcfunction, ignoring
[12:16:04] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[12:16:04] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[12:16:04] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Multi-version packs cannot support minimum version of less than 15, since this will leave versions in range unable to load pack.
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[12:16:06] [Worker-Main-17/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/stairs.mcfunction, ignoring
[12:16:06] [Worker-Main-17/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/slab.mcfunction, ignoring
[12:16:06] [Worker-Main-17/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/click_effects.mcfunction, ignoring
[12:16:06] [Worker-Main-17/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/both.mcfunction, ignoring
[12:16:06] [Worker-Main-17/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/enable/global_sitting.mcfunction, ignoring
[12:16:06] [Worker-Main-17/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/enable/block_sitting.mcfunction, ignoring
[12:16:06] [Worker-Main-17/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/disable/global_sitting.mcfunction, ignoring
[12:16:06] [Worker-Main-17/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/disable/block_sitting.mcfunction, ignoring
```
