# Stormtalon server report
time: 2026-12-05 15:04:05 UTC  (20:34 IST)
## Commands from requests/commands.txt
> function stormtalon:dbg/status
```
[15:04:07] [Server thread/INFO]: System chat: Running function stormtalon:dbg/status
```
> data get storage stormtalon:dbg s
```
[15:04:11] [Server thread/INFO]: System chat: Storage stormtalon:dbg has the following contents: {state: 0, boss_alive: 0, anim: "idle", attack: 0, maxhp: 15000, targets: 0, minions: 0, phase: 2, arena_centre: 0, rig_parts: 0, cooldown: 0, locked: 1, test_mode: 1, ritual_tick: 0, hp: 9978}
```
### log lines during these commands
```
[15:04:07] [Server thread/INFO]: System chat: Running function stormtalon:dbg/status
[15:04:11] [Server thread/INFO]: System chat: Storage stormtalon:dbg has the following contents: {state: 0, boss_alive: 0, anim: "idle", attack: 0, maxhp: 15000, targets: 0, minions: 0, phase: 2, arena_centre: 0, rig_parts: 0, cooldown: 0, locked: 1, test_mode: 1, ritual_tick: 0, hp: 9978}
```
## Status
```
[15:04:18] [Server thread/INFO]: System chat: There are 1 of a max of 10 players online: [AFK] Farmbot
installed datapack: v7
```
## Last stormtalon/error log lines
```
[13:37:13] [main/WARN]: Error loading class: com/simibubi/create/content/kinetics/base/BlockBreakingKineticBlockEntity (java.lang.ClassNotFoundException: com/simibubi/create/content/kinetics/base/BlockBreakingKineticBlockEntity)
[13:37:27] [main/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[13:37:27] [main/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Multi-version packs cannot support minimum version of less than 15, since this will leave versions in range unable to load pack.
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[13:37:27] [main/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[13:37:27] [main/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Multi-version packs cannot support minimum version of less than 15, since this will leave versions in range unable to load pack.
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[13:37:28] [main/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[13:37:28] [main/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[13:37:28] [main/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Multi-version packs cannot support minimum version of less than 15, since this will leave versions in range unable to load pack.
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[13:37:32] [Worker-Main-1/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/stairs.mcfunction, ignoring
[13:37:32] [Worker-Main-1/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/slab.mcfunction, ignoring
[13:37:32] [Worker-Main-1/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/click_effects.mcfunction, ignoring
[13:37:32] [Worker-Main-1/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/both.mcfunction, ignoring
[13:37:32] [Worker-Main-1/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/enable/global_sitting.mcfunction, ignoring
[13:37:32] [Worker-Main-1/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/enable/block_sitting.mcfunction, ignoring
[13:37:32] [Worker-Main-1/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/disable/global_sitting.mcfunction, ignoring
[13:37:32] [Worker-Main-1/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/disable/block_sitting.mcfunction, ignoring
[13:39:49] [Server thread/ERROR]: Some mod tried to create a chunk update packet, without the packet context present! This will cause issues!
[13:39:49] [Server thread/ERROR]: Please report this to mods in the stack-trace below!
java.lang.IllegalStateException
[13:47:11] [Netty Epoll IO #1/INFO]: [STDERR]: io.netty.channel.unix.Errors$NativeIoException: recvAddress(..) failed with error(-104): Connection reset by peer
[13:47:11] [Netty Epoll IO #0/INFO]: [STDERR]: io.netty.channel.unix.Errors$NativeIoException: recvAddress(..) failed with error(-104): Connection reset by peer
[14:27:48] [Server thread/INFO]: System chat: Running function stormtalon:dbg/status
[15:04:07] [Server thread/INFO]: System chat: Running function stormtalon:dbg/status
[15:04:11] [Server thread/INFO]: System chat: Storage stormtalon:dbg has the following contents: {state: 0, boss_alive: 0, anim: "idle", attack: 0, maxhp: 15000, targets: 0, minions: 0, phase: 2, arena_centre: 0, rig_parts: 0, cooldown: 0, locked: 1, test_mode: 1, ritual_tick: 0, hp: 9978}
```
