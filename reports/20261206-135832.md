# Stormtalon server report
time: 2026-12-06 13:57:01 UTC  (19:27 IST)
## Commands from requests/commands.txt
(waited 5 s)
> list
```
There are 2 of a max of 10 players online: [AFK] Farmbot, Shini
```
> function moon:test/qa_players
```
Running function moon:test/qa_players
```
> data get storage moon:dbg qa.pl
```
Storage moon:dbg has the following contents: [{jungle: 0, dim: "minecraft:overworld", pos: [2076.4525591053657d, 68.0d, 3565.3791255614487d], desert: 0, savanna: 0, animals_96: 0, gamemode: 0, villagers_48: 0}]
```
(waited 40 s)
> function moon:test/qa_players
```
Running function moon:test/qa_players
```
> data get storage moon:dbg qa.pl
```
Storage moon:dbg has the following contents: [{jungle: 0, dim: "minecraft:overworld", pos: [1861.699999988079d, 62.0d, 3440.731544073406d], desert: 0, savanna: 0, animals_96: 1, gamemode: 0, nearest: {color: "gold", text: "Crocodile"}, ground_ok: 0, villagers_48: 0}]
```
(waited 40 s)
> function moon:test/qa_players
```
Running function moon:test/qa_players
```
> data get storage moon:dbg qa.pl
```
Storage moon:dbg has the following contents: [{jungle: 0, dim: "minecraft:overworld", pos: [2014.9702977297015d, 62.900830473244206d, 3516.127849323177d], desert: 0, savanna: 0, animals_96: 5, gamemode: 0, nearest: {color: "gold", text: "Crocodile"}, ground_ok: 0, villagers_48: 0}]
```
> data get storage moon:dbg qa.pl_world_animals
```
Storage moon:dbg has the following contents: 7
```
> function wild:test/status
```
Running function wild:test/status
```
> data get storage wild:dbg
```
Storage wild:dbg has the following contents: {later: {parts: 0, animals: 0, config: {rate: 100, spawning: 0b}}, now: {parts: 701, animals: 12, config: {rate: 100, spawning: 0b}}, s: {parts: 714, st: {village: 2, land_ok: 49, farm: 0, player: 0, crowd: 12, den_pops: 1, ground: 2, try: 110}, config: {rate: 100, spawning: 1b}, dens_loaded: 0, animals: 7}}
```
### log lines during these commands
```
[13:57:04] [Server thread/INFO]: System chat: Shini fell from a high place
[13:57:09] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[13:57:09] [RCON Client /127.0.0.1 #23/INFO]: Thread RCON Client /127.0.0.1 shutting down
[13:57:09] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[13:57:09] [RCON Client /127.0.0.1 #24/INFO]: Thread RCON Client /127.0.0.1 shutting down
[13:57:09] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[13:57:09] [RCON Client /127.0.0.1 #25/INFO]: Thread RCON Client /127.0.0.1 shutting down
[13:57:44] [Server thread/INFO]: Player Shini standing on air - force-sending blocks below
[13:57:49] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[13:57:49] [RCON Client /127.0.0.1 #26/INFO]: Thread RCON Client /127.0.0.1 shutting down
[13:57:49] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[13:57:49] [RCON Client /127.0.0.1 #27/INFO]: Thread RCON Client /127.0.0.1 shutting down
[13:57:58] [Server thread/INFO]: Player Shini standing on air - force-sending blocks below
[13:58:16] [Server thread/INFO]: Player Shini standing on air - force-sending blocks below
[13:58:27] [Server thread/INFO]: Player Shini standing on air - force-sending blocks below
[13:58:29] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[13:58:29] [RCON Client /127.0.0.1 #28/INFO]: Thread RCON Client /127.0.0.1 shutting down
[13:58:29] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[13:58:29] [RCON Client /127.0.0.1 #29/INFO]: Thread RCON Client /127.0.0.1 shutting down
[13:58:29] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[13:58:29] [RCON Client /127.0.0.1 #30/INFO]: Thread RCON Client /127.0.0.1 shutting down
[13:58:29] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[13:58:29] [RCON Client /127.0.0.1 #31/INFO]: Thread RCON Client /127.0.0.1 shutting down
[13:58:29] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[13:58:29] [RCON Client /127.0.0.1 #32/INFO]: Thread RCON Client /127.0.0.1 shutting down
```
## Status
```
There are 2 of a max of 10 players online: [AFK] Farmbot, Shini
installed datapack: v9
```
## Last stormtalon/error log lines
```
	at knot//io.netty.channel.DefaultChannelPipeline$HeadContext.exceptionCaught(DefaultChannelPipeline.java:1396)
	at knot//io.netty.channel.DefaultChannelPipeline.fireExceptionCaught(DefaultChannelPipeline.java:890)
	at knot//io.netty.channel.epoll.AbstractEpollStreamChannel$EpollStreamUnsafe.handleReadException(AbstractEpollStreamChannel.java:732)
[13:46:06] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[13:46:06] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[13:46:06] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Multi-version packs cannot support minimum version of less than 15, since this will leave versions in range unable to load pack.
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[13:46:08] [Worker-Main-2/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/stairs.mcfunction, ignoring
[13:46:08] [Worker-Main-2/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/slab.mcfunction, ignoring
[13:46:08] [Worker-Main-2/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/click_effects.mcfunction, ignoring
[13:46:08] [Worker-Main-2/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/both.mcfunction, ignoring
[13:46:08] [Worker-Main-2/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/enable/global_sitting.mcfunction, ignoring
[13:46:08] [Worker-Main-2/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/enable/block_sitting.mcfunction, ignoring
[13:46:08] [Worker-Main-2/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/disable/global_sitting.mcfunction, ignoring
[13:46:08] [Worker-Main-2/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/disable/block_sitting.mcfunction, ignoring
[13:46:31] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[13:46:31] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[13:46:31] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Multi-version packs cannot support minimum version of less than 15, since this will leave versions in range unable to load pack.
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[13:46:33] [Worker-Main-2/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/stairs.mcfunction, ignoring
[13:46:33] [Worker-Main-2/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/slab.mcfunction, ignoring
[13:46:33] [Worker-Main-2/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/click_effects.mcfunction, ignoring
[13:46:33] [Worker-Main-2/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/both.mcfunction, ignoring
[13:46:33] [Worker-Main-2/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/enable/global_sitting.mcfunction, ignoring
[13:46:33] [Worker-Main-2/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/enable/block_sitting.mcfunction, ignoring
[13:46:33] [Worker-Main-2/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/disable/global_sitting.mcfunction, ignoring
[13:46:33] [Worker-Main-2/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/disable/block_sitting.mcfunction, ignoring
[13:47:04] [Server thread/ERROR]: Some mod tried to create a chunk update packet, without the packet context present! This will cause issues!
[13:47:04] [Server thread/ERROR]: Please report this to mods in the stack-trace below!
java.lang.IllegalStateException
```
