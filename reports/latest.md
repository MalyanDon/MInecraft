# Stormtalon server report
time: 2026-12-07 10:32:01 UTC  (16:02 IST)
## Installed Moon v77 (sha1 cc6872685b688dc1faa305f0411153cc6ba120bc), previous one backed up as Moon_Datapack-20261207-103205.zip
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
[10:32:05] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[10:32:05] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[10:32:05] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Multi-version packs cannot support minimum version of less than 15, since this will leave versions in range unable to load pack.
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
```
## Commands from requests/commands.txt
(waited 40 s)
> list
```
There are 1 of a max of 10 players online: Farmbot
```
> player MoonTester spawn at 3000 150 2990 facing 0 0 in moon:moon in survival
```

```
(waited 5 s)
> function moon:test/qa_mobs
```
Running function moon:test/qa_mobs
```
(waited 190 s)
> data get storage moon:dbg qa.mobs
```
Storage moon:dbg has the following contents: {brute: {body_left: 1, body_riding: 1, alive: 1, o2: 292, near_bot: 1, drops: 0, body: 1, dmg_x10: 278}, mdrone: {body_left: 1, body_riding: 1, alive: 1, o2: 292, near_bot: 0, drops: 0, body: 1, dmg_x10: 24}, crawler: {body_left: 0, body_riding: 1, item: {color: "white", text: "Crawler Hide"}, alive: 1, o2: 292, near_bot: 1, drops: 1, body: 1, dmg_x10: 18}, selenite: {body_left: 0, body_riding: 1, item: {color: "gray", text: "Regolith Chitin"}, alive: 1, o2: 292, near_bot: 1, drops: 1, body: 1, dmg_x10: 72}, sentinel: {body_left: 1, body_riding: 1, alive: 1, o2: 292, near_bot: 0, drops: 1, body: 1, dmg_x10: 0}, golem: {body_left: 0, body_riding: 1, alive: 1, o2: 292, near_bot: 1, drops: 3, body: 1, dmg_x10: 130}, turret: {body_left: 0, body_riding: 0, alive: 1, o2: 292, near_bot: 0, drops: 1, body: 0, dmg_x10: 28}, drifter: {body_left: 2, body_riding: 1, alive: 2, o2: 272, near_bot: 0, drops: 1, body: 2, dmg_x10: 9}, wraith: {body_left: 0, body_riding: 1, item: {color: "dark_purple", text: "Void Essence"}, alive: 1, o2: 292, near_bot: 0, drops: 2, body: 1, dmg_x10: 0}, miner: {body_left: 1, body_riding: 1, alive: 1, o2: 292, near_bot: 0, drops: 1, body: 1, dmg_x10: 24}, spitter: {body_left: 0, body_riding: 1, item: {color: "yellow", text: "Selenite Acid Gland"}, alive: 1, o2: 292, near_bot: 0, drops: 2, body: 1, dmg_x10: 16}, stalker: {body_left: 1, body_riding: 1, alive: 1, o2: 292, near_bot: 1, drops: 0, body: 1, dmg_x10: 102}, mite: {body_left: 0, body_riding: 1, alive: 1, o2: 292, near_bot: 1, drops: 0, body: 1, dmg_x10: 9}, mooncalf: {body_left: 0, body_riding: 1, item: {color: "gold", text: "Mooncalf Meat"}, alive: 1, o2: 292, near_bot: 1, drops: 2, body: 1, dmg_x10: 0}}
```
> data get storage moon:dbg qa.mobs_done
```
Storage moon:dbg has the following contents: 1b
```
> function moon:test/qa_bot_home
```
Running function moon:test/qa_bot_home
```
(waited 2 s)
> player MoonTester kill
```

```
### log lines during these commands
```
[10:32:47] [Server thread/INFO]: System chat: There are 1 of a max of 10 players online: Farmbot
[10:33:03] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[10:33:03] [RCON Client /127.0.0.1 #8/INFO]: Thread RCON Client /127.0.0.1 shutting down
[10:33:03] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[10:33:03] [RCON Client /127.0.0.1 #9/INFO]: Thread RCON Client /127.0.0.1 shutting down
[10:33:04] [Server thread/INFO]: MoonTester[local] logged in with entity id 930 at (3000.5, 150.0, 2990.5)
[10:33:04] [Server thread/INFO]: [Essential Commands] Loading PlayerData for player with uuid '85096a39-3837-3873-855f-0609cf53b0b7'.
[10:33:04] [Server thread/INFO]: System chat: MoonTester joined the game
[10:33:04] [Server thread/INFO]: [Essential Commands] Loading PlayerProfile for player with uuid '85096a39-3837-3873-855f-0609cf53b0b7'.
[10:33:04] [Server thread/INFO]: Not sending network capabilities to MoonTester as JamLib is not installed
[10:33:08] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[10:33:08] [RCON Client /127.0.0.1 #10/INFO]: Thread RCON Client /127.0.0.1 shutting down
[10:36:18] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[10:36:18] [RCON Client /127.0.0.1 #11/INFO]: Thread RCON Client /127.0.0.1 shutting down
[10:36:18] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[10:36:18] [RCON Client /127.0.0.1 #12/INFO]: Thread RCON Client /127.0.0.1 shutting down
[10:36:18] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[10:36:18] [RCON Client /127.0.0.1 #13/INFO]: Thread RCON Client /127.0.0.1 shutting down
[10:36:20] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[10:36:20] [Server thread/INFO]: MoonTester lost connection: Killed
[10:36:20] [Server thread/INFO]: System chat: MoonTester left the game
[10:36:20] [RCON Client /127.0.0.1 #14/INFO]: Thread RCON Client /127.0.0.1 shutting down
```
## Status
```
There are 1 of a max of 10 players online: Farmbot
installed datapack: v10
```
## Last stormtalon/error log lines
```
[10:30:53] [main/ERROR]: Failed to load function moon:mob/mdrone/spawn_nobody
java.util.concurrent.CompletionException: java.lang.IllegalArgumentException: Whilst parsing command on line 2: Expected whitespace to end one argument, but found trailing data at position 503: ...cles:0b}]}<--[HERE]
	at java.base/java.util.concurrent.CompletableFuture.wrapInCompletionException(CompletableFuture.java:323)
Caused by: java.lang.IllegalArgumentException: Whilst parsing command on line 2: Expected whitespace to end one argument, but found trailing data at position 503: ...cles:0b}]}<--[HERE]
[10:30:53] [main/ERROR]: Failed to load function moon:mob/miner/spawn_nobody
java.util.concurrent.CompletionException: java.lang.IllegalArgumentException: Whilst parsing command on line 2: Expected whitespace to end one argument, but found trailing data at position 470: ...cles:0b}]}<--[HERE]
	at java.base/java.util.concurrent.CompletableFuture.wrapInCompletionException(CompletableFuture.java:323)
Caused by: java.lang.IllegalArgumentException: Whilst parsing command on line 2: Expected whitespace to end one argument, but found trailing data at position 470: ...cles:0b}]}<--[HERE]
[10:30:53] [main/ERROR]: Failed to load function moon:mob/wraith/spawn_nobody
java.util.concurrent.CompletionException: java.lang.IllegalArgumentException: Whilst parsing command on line 2: Expected whitespace to end one argument, but found trailing data at position 479: ...cles:0b}]}<--[HERE]
	at java.base/java.util.concurrent.CompletableFuture.wrapInCompletionException(CompletableFuture.java:323)
Caused by: java.lang.IllegalArgumentException: Whilst parsing command on line 2: Expected whitespace to end one argument, but found trailing data at position 479: ...cles:0b}]}<--[HERE]
[10:30:53] [main/ERROR]: Failed to load function moon:mob/spitter/spawn_nobody
java.util.concurrent.CompletionException: java.lang.IllegalArgumentException: Whilst parsing command on line 2: Expected whitespace to end one argument, but found trailing data at position 435: ...cles:0b}]}<--[HERE]
	at java.base/java.util.concurrent.CompletableFuture.wrapInCompletionException(CompletableFuture.java:323)
Caused by: java.lang.IllegalArgumentException: Whilst parsing command on line 2: Expected whitespace to end one argument, but found trailing data at position 435: ...cles:0b}]}<--[HERE]
[10:30:53] [main/ERROR]: Failed to load function moon:mob/sentinel/spawn_nobody
java.util.concurrent.CompletionException: java.lang.IllegalArgumentException: Whilst parsing command on line 2: Expected whitespace to end one argument, but found trailing data at position 488: ...cles:0b}]}<--[HERE]
	at java.base/java.util.concurrent.CompletableFuture.wrapInCompletionException(CompletableFuture.java:323)
Caused by: java.lang.IllegalArgumentException: Whilst parsing command on line 2: Expected whitespace to end one argument, but found trailing data at position 488: ...cles:0b}]}<--[HERE]
[10:31:21] [Server thread/ERROR]: Some mod tried to create a chunk update packet, without the packet context present! This will cause issues!
[10:31:21] [Server thread/ERROR]: Please report this to mods in the stack-trace below!
java.lang.IllegalStateException
[10:32:05] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[10:32:05] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[10:32:05] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Multi-version packs cannot support minimum version of less than 15, since this will leave versions in range unable to load pack.
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[10:32:08] [Worker-Main-1/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/stairs.mcfunction, ignoring
[10:32:08] [Worker-Main-1/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/slab.mcfunction, ignoring
[10:32:08] [Worker-Main-1/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/click_effects.mcfunction, ignoring
[10:32:08] [Worker-Main-1/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/both.mcfunction, ignoring
[10:32:08] [Worker-Main-1/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/enable/global_sitting.mcfunction, ignoring
[10:32:08] [Worker-Main-1/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/enable/block_sitting.mcfunction, ignoring
[10:32:08] [Worker-Main-1/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/disable/global_sitting.mcfunction, ignoring
[10:32:08] [Worker-Main-1/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/disable/block_sitting.mcfunction, ignoring
```
