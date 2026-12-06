# Stormtalon server report
time: 2026-12-06 06:11:01 UTC  (11:41 IST)
## Installed Moon v22 (sha1 7980a32ba870bf85e1c07d6a869f78a7ac3e712d), previous one backed up as Moon_Datapack-20261206-061105.zip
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
[06:11:05] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[06:11:05] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[06:11:05] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Multi-version packs cannot support minimum version of less than 15, since this will leave versions in range unable to load pack.
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
```
## Commands from requests/commands.txt
(waited 30 s)
> function moon:e1/test/locate
```
Running function moon:e1/test/locate
```
> function moon:e2/test/status
```
Running function moon:e2/test/status
```
> function moon:people/test/spawn_now
```
Running function moon:people/test/spawn_now
```
(waited 8 s)
> function moon:people/test/report
```
Running function moon:people/test/report
```
> function moon:test/full_check
```
Running function moon:test/full_check
```
(waited 10 s)
> data get storage moon:dbg
```
Storage moon:dbg has the following contents: {c: {polar: 1b, clock: 180106, temp_tick: 1b, maria: 1b, he3: 1b, craters: 1b}, m: {parts: 0, mobs: 0, cores: 0}, z: {mobs: {parts: 0, cores: 0, mobs: 0}, boss: {parts: 70, state: 0, max: 11000, arenas: 1, hp: 11000, fx: 0, atk: 0, bosses: 1}}, t: {core: 0b, anyblock: 0b, sat_ok: 1b, crater_ok: 1b}, s2: {decor: 47, npcs: 6, main: {color: "gold", extra: [{color: "gray", text: "\n\nbooting..."}], bold: 1b, text: "SELENE OUTPOST  MISSION CONTROL"}, screens: 21}, s3: {main: {color: "gold", extra: [{color: "gray", text: "LUNAR DAY - sunset in "}, {color: "white", text: "16 min\n"}, {color: "gray", text: "Surface temp  "}, {color: "yellow", text: "127 C"}, {color: "gray", text: "    shelter 17 C\n"}, {color: "gray", text: "Solar flare  "}, {color: "green", text: "none\n"}, {color: "gray", text: "Seismic  "}, {color: "green", text: "calm  ._._._._._._._.\n"}, {color: "gray", text: "North Mine  "}, {color: "red", bold: 1b, text: "NO SIGNAL"}, {color: "gray", text: "     SELENE-7  "}, {color: "red", text: "LOST\n"}, {color: "aqua", text: "Rockets in flight: 0    registered: 0"}], bold: 1b, text: "SELENE OUTPOST  MISSION CONTROL\n\n"}, scr: {qcol: "green", news: "Helium-3 prices hit record high on Earth", surf: "127 C", flights: 0, mins: 16, solar: "412 kW", fcol: "green", rockets: 0, quake: "calm  ._._._._._._._.", phase: "LUNAR DAY - sunset in", flare: "none"}, news: {color: "red", extra: [{color: "white", text: "Helium-3 prices hit record high on Earth"}], bold: 1b, text: "EARTH NEWS\n"}}, e2: {citadel: 1b, citadel_dist: 2230, temple: 0, hive: 1b, monolith: 1b}, p: {o_1: "light_gray_concrete", opos: [900.5d, 53.0d, 520.5d], o1: "beacon", oTop: "white_concrete", o0: "lodestone", s0: "crying_obsidian", spos: [460.5d, 79.0d, 140.5d]}, L: {cargo: 4, hangar: 3, sat_items: [{Slot: 0b, count: 10, id: "minecraft:iron_ingot"}, {Slot: 1b, count: 9, id: "minecraft:copper_ingot"}, {Slot: 2b, count: 9, id: "minecraft:gold_nugget"}, {Slot: 3b, count: 1, components: {"minecraft:item_model": "minecraft:glass_bottle", "minecraft:custom_data": {moon: {o2: 1b}}, "minecraft:max_stack_size": 16, "minecraft:lore": [{italic: 0b, text: "+5 minutes of oxygen", color: "gray"}], "minecraft:item_name": {color: "aqua", text: "Oxygen Canister"}}, id: "minecraft:command_block"}], locker: 4, satellite: 4, medbay: 2}, s: {flight: 0, rockets: 0}, e1: {wreck: 1b, ruin: 1b, mine: 1b}, ppl: {boxes: 11, kids: 2, people: 13}, b: {sat: 2, outpost: 2, trade0: {id: "minecraft:blaze_rod", count: 8}, trader: {color: "aqua", text: "Engineer Haruto"}, trades: 3, cmdr_box: 1, globe: 1b, holo_table: 1b, npcs: 6, floor_y: 58, markers: 1}}
```
### log lines during these commands
```
[06:11:53] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[06:11:54] [Server thread/INFO]: Locating element moon:e1_mine took 249 ms
[06:11:54] [Server thread/INFO]: Locating element moon:e1_wreck took 23 ms
[06:11:54] [Server thread/INFO]: Locating element moon:e1_ruin took 14 ms
[06:11:54] [RCON Client /127.0.0.1 #8/INFO]: Thread RCON Client /127.0.0.1 shutting down
[06:11:54] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[06:11:54] [Server thread/INFO]: Locating element moon:e2_hive took 168 ms
[06:11:54] [Server thread/INFO]: Locating element moon:e2_monolith took 89 ms
[06:11:54] [Server thread/INFO]: Locating element moon:e2_citadel took 92 ms
[06:11:54] [Server thread/INFO]: Locating element moon:e2_citadel took 0 ms
[06:11:54] [RCON Client /127.0.0.1 #9/INFO]: Thread RCON Client /127.0.0.1 shutting down
[06:11:54] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[06:11:55] [RCON Client /127.0.0.1 #10/INFO]: Thread RCON Client /127.0.0.1 shutting down
[06:12:03] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[06:12:03] [RCON Client /127.0.0.1 #11/INFO]: Thread RCON Client /127.0.0.1 shutting down
[06:12:03] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[06:12:04] [RCON Client /127.0.0.1 #12/INFO]: Thread RCON Client /127.0.0.1 shutting down
[06:12:14] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[06:12:14] [RCON Client /127.0.0.1 #13/INFO]: Thread RCON Client /127.0.0.1 shutting down
```
## Status
```
There are 1 of a max of 10 players online: Farmbot
installed datapack: v9
```
## Last stormtalon/error log lines
```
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
[06:11:05] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[06:11:05] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[06:11:05] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Multi-version packs cannot support minimum version of less than 15, since this will leave versions in range unable to load pack.
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[06:11:08] [Worker-Main-2/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/stairs.mcfunction, ignoring
[06:11:08] [Worker-Main-2/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/slab.mcfunction, ignoring
[06:11:08] [Worker-Main-2/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/click_effects.mcfunction, ignoring
[06:11:08] [Worker-Main-2/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/both.mcfunction, ignoring
[06:11:08] [Worker-Main-2/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/enable/global_sitting.mcfunction, ignoring
[06:11:08] [Worker-Main-2/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/enable/block_sitting.mcfunction, ignoring
[06:11:08] [Worker-Main-2/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/disable/global_sitting.mcfunction, ignoring
[06:11:08] [Worker-Main-2/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/disable/block_sitting.mcfunction, ignoring
```
