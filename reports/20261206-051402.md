# Stormtalon server report
time: 2026-12-06 05:13:01 UTC  (10:43 IST)
## Installed Moon v16 (sha1 f1d6d46ade0ef9a8b4605397e6e1f6a16754afa4), previous one backed up as Moon_Datapack-20261206-051305.zip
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
[05:13:05] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[05:13:05] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[05:13:05] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Multi-version packs cannot support minimum version of less than 15, since this will leave versions in range unable to load pack.
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
```
## Commands from requests/commands.txt
(waited 30 s)
> function moon:test/screens_live
```
Running function moon:test/screens_live
```
(waited 6 s)
> data get storage moon:dbg s3
```
Storage moon:dbg has the following contents: {scr: {qcol: "green", news: "Helium-3 prices hit record high on Earth", surf: "127 C", flights: 0, mins: 16, solar: "412 kW", fcol: "green", rockets: 0, quake: "calm  ._._._._._._._.", phase: "LUNAR DAY - sunset in", flare: "none"}, news: {color: "red", extra: [{color: "white", text: "Helium-3 prices hit record high on Earth"}], bold: 1b, text: "EARTH NEWS\n"}, main: {color: "gold", extra: [{color: "gray", text: "LUNAR DAY - sunset in "}, {color: "white", text: "16 min\n"}, {color: "gray", text: "Surface temp  "}, {color: "yellow", text: "127 C"}, {color: "gray", text: "    shelter 17 C\n"}, {color: "gray", text: "Solar flare  "}, {color: "green", text: "none\n"}, {color: "gray", text: "Seismic  "}, {color: "green", text: "calm  ._._._._._._._.\n"}, {color: "gray", text: "North Mine  "}, {color: "red", bold: 1b, text: "NO SIGNAL"}, {color: "gray", text: "     SELENE-7  "}, {color: "red", text: "LOST\n"}, {color: "aqua", text: "Rockets in flight: 0    registered: 0"}], bold: 1b, text: "SELENE OUTPOST  MISSION CONTROL\n\n"}}
```
### log lines during these commands
```
[05:13:53] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[05:13:53] [RCON Client /127.0.0.1 #46/INFO]: Thread RCON Client /127.0.0.1 shutting down
[05:13:59] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[05:13:59] [RCON Client /127.0.0.1 #47/INFO]: Thread RCON Client /127.0.0.1 shutting down
```
## Status
```
There are 1 of a max of 10 players online: [AFK] Farmbot
installed datapack: v9
```
## Last stormtalon/error log lines
```
[05:07:06] [Worker-Main-7/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/click_effects.mcfunction, ignoring
[05:07:06] [Worker-Main-7/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/both.mcfunction, ignoring
[05:07:06] [Worker-Main-7/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/enable/global_sitting.mcfunction, ignoring
[05:07:06] [Worker-Main-7/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/enable/block_sitting.mcfunction, ignoring
[05:07:06] [Worker-Main-7/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/disable/global_sitting.mcfunction, ignoring
[05:07:06] [Worker-Main-7/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/disable/block_sitting.mcfunction, ignoring
[05:10:04] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[05:10:04] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[05:10:04] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Multi-version packs cannot support minimum version of less than 15, since this will leave versions in range unable to load pack.
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[05:10:07] [Worker-Main-8/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/stairs.mcfunction, ignoring
[05:10:07] [Worker-Main-8/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/slab.mcfunction, ignoring
[05:10:07] [Worker-Main-8/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/click_effects.mcfunction, ignoring
[05:10:07] [Worker-Main-8/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/both.mcfunction, ignoring
[05:10:07] [Worker-Main-8/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/enable/global_sitting.mcfunction, ignoring
[05:10:07] [Worker-Main-8/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/enable/block_sitting.mcfunction, ignoring
[05:10:07] [Worker-Main-8/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/disable/global_sitting.mcfunction, ignoring
[05:10:07] [Worker-Main-8/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/disable/block_sitting.mcfunction, ignoring
[05:13:05] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[05:13:05] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[05:13:05] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Multi-version packs cannot support minimum version of less than 15, since this will leave versions in range unable to load pack.
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[05:13:07] [Worker-Main-9/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/stairs.mcfunction, ignoring
[05:13:07] [Worker-Main-9/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/slab.mcfunction, ignoring
[05:13:07] [Worker-Main-9/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/click_effects.mcfunction, ignoring
[05:13:07] [Worker-Main-9/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/both.mcfunction, ignoring
[05:13:07] [Worker-Main-9/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/enable/global_sitting.mcfunction, ignoring
[05:13:07] [Worker-Main-9/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/enable/block_sitting.mcfunction, ignoring
[05:13:07] [Worker-Main-9/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/disable/global_sitting.mcfunction, ignoring
[05:13:07] [Worker-Main-9/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/disable/block_sitting.mcfunction, ignoring
```
