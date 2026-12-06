# Stormtalon server report
time: 2026-12-06 11:40:01 UTC  (17:10 IST)
## Installed Wild v4 (sha1 5de0046b8096b9c89ab96348c8fde025cb598c1a)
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
[11:40:05] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[11:40:05] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[11:40:05] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Multi-version packs cannot support minimum version of less than 15, since this will leave versions in range unable to load pack.
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
```
## Commands from requests/commands.txt
(waited 20 s)
> player MoonTester spawn at 3000 150 3000 facing 0 0 in moon:moon in survival
```

```
(waited 5 s)
> function moon:test/qa_wildspawn
```
Running function moon:test/qa_wildspawn
```
(waited 120 s)
> data get storage moon:dbg qa.ws
```
Storage moon:dbg has the following contents: {pos: [-1292.5d, 63.0d, -534.5d], tried: 18, animals_60s: 0, wild_config: {rate: 100, spawning: 1b}, animals_world_60s: 0, gamemode: 0}
```
(waited 120 s)
> data get storage moon:dbg qa.ws
```
Storage moon:dbg has the following contents: {bot_deaths: 0, pos: [-1292.5d, 63.0d, -534.5d], tried: 18, rate: 100, done: 1b, animals_60s: 0, animals_150s: 0, wild_config: {rate: 100, spawning: 1b}, animals_world_60s: 0, total: 0, gamemode: 0, animals_world_150s: 0}
```
(waited 120 s)
> data get storage moon:dbg qa.ws
```
Storage moon:dbg has the following contents: {bot_deaths: 0, pos: [-1292.5d, 63.0d, -534.5d], tried: 18, rate: 100, done: 1b, animals_60s: 0, animals_150s: 0, wild_config: {rate: 100, spawning: 1b}, animals_world_60s: 0, total: 0, gamemode: 0, animals_world_150s: 0}
```
> function wild:test/status
```
Running function wild:test/status
```
> data get storage wild:dbg
```
Storage wild:dbg has the following contents: {later: {parts: 0, animals: 0, config: {rate: 100, spawning: 0b}}, now: {parts: 701, animals: 12, config: {rate: 100, spawning: 0b}}, s: {parts: 0, animals: 0, config: {rate: 100, spawning: 1b}}}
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
[11:40:43] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[11:40:43] [RCON Client /127.0.0.1 #154/INFO]: Thread RCON Client /127.0.0.1 shutting down
[11:40:43] [Server thread/INFO]: MoonTester[local] logged in with entity id 48639 at (3000.5, 150.0, 3000.5)
[11:40:43] [Server thread/INFO]: [Essential Commands] Loading PlayerData for player with uuid '85096a39-3837-3873-855f-0609cf53b0b7'.
[11:40:43] [Server thread/INFO]: System chat: MoonTester joined the game
[11:40:43] [Server thread/INFO]: [Essential Commands] Loading PlayerProfile for player with uuid '85096a39-3837-3873-855f-0609cf53b0b7'.
[11:40:43] [Server thread/INFO]: Not sending network capabilities to MoonTester as JamLib is not installed
[11:40:43] [Server thread/ERROR]: Some mod tried to create a chunk update packet, without the packet context present! This will cause issues!
[11:40:43] [Server thread/ERROR]: Please report this to mods in the stack-trace below!
java.lang.IllegalStateException
	at knot//eu.pb4.polymer.core.impl.PolymerImplUtils.warnMissingContextChunkPacket(PolymerImplUtils.java:283)
	at knot//net.minecraft.network.protocol.game.ClientboundLevelChunkPacketData$BlockEntityInfo.modifyExpressionValue$dab000$polymer-core$changeNbt(ClientboundLevelChunkPacketData.java:1026)
	at knot//net.minecraft.network.protocol.game.ClientboundLevelChunkPacketData$BlockEntityInfo.create(ClientboundLevelChunkPacketData.java:132)
	at knot//net.minecraft.network.protocol.game.ClientboundLevelChunkPacketData.<init>(ClientboundLevelChunkPacketData.java:58)
	at knot//net.minecraft.network.protocol.game.ClientboundLevelChunkWithLightPacket.mixinextras$bridge$newClientboundLevelChunkPacketData$24(ClientboundLevelChunkWithLightPacket.java)
	at knot//net.minecraft.network.protocol.game.ClientboundLevelChunkWithLightPacket.md41d29a$antixray$lambda$setChunkPacketInfoArgument$0$1(ClientboundLevelChunkWithLightPacket.java:566)
	at java.base/jdk.internal.vm.ScopedValueContainer.callWithoutScope(ScopedValueContainer.java:162)
	at java.base/jdk.internal.vm.ScopedValueContainer.call(ScopedValueContainer.java:147)
	at java.base/java.lang.ScopedValue$Carrier.call(ScopedValue.java:419)
	at knot//net.minecraft.network.protocol.game.ClientboundLevelChunkWithLightPacket.wrapOperation$zzi000$antixray$setChunkPacketInfoArgument(ClientboundLevelChunkWithLightPacket.java:566)
	at knot//net.minecraft.network.protocol.game.ClientboundLevelChunkWithLightPacket.<init>(ClientboundLevelChunkWithLightPacket.java:31)
	at knot//net.minecraft.server.network.PlayerChunkSender.mixinextras$bridge$newClientboundLevelChunkWithLightPacket$26(PlayerChunkSender.java)
	at knot//net.minecraft.server.network.PlayerChunkSender.md41d29a$polymer-core$lambda$addContext$0$1(PlayerChunkSender.java:2526)
	at java.base/jdk.internal.vm.ScopedValueContainer.callWithoutScope(ScopedValueContainer.java:162)
	at java.base/jdk.internal.vm.ScopedValueContainer.call(ScopedValueContainer.java:147)
	at java.base/java.lang.ScopedValue$Carrier.call(ScopedValue.java:419)
	at knot//net.fabricmc.fabric.api.networking.v1.context.PacketContext.supplyWithContext(PacketContext.java:175)
	at knot//net.minecraft.server.network.PlayerChunkSender.wrapOperation$cpo000$polymer-core$addContext(PlayerChunkSender.java:2526)
	at knot//net.minecraft.server.network.PlayerChunkSender.wrapOperation$cpo000$polymer-core$addContext$mixinextras$bridge$23(PlayerChunkSender.java)
	at knot//net.minecraft.server.network.PlayerChunkSender.sendChunk(PlayerChunkSender.java:87)
	at knot//net.minecraft.server.network.PlayerChunkSender.mixinextras$bridge$sendChunk$24(PlayerChunkSender.java)
	at knot//net.minecraft.server.network.PlayerChunkSender.md41d29a$antixray$lambda$setBatchStartPacketArgument$0$0(PlayerChunkSender.java:557)
	at java.base/jdk.internal.vm.ScopedValueContainer.runWithoutScope(ScopedValueContainer.java:112)
	at java.base/jdk.internal.vm.ScopedValueContainer.run(ScopedValueContainer.java:98)
	at java.base/java.lang.ScopedValue$Carrier.run(ScopedValue.java:466)
	at knot//net.minecraft.server.network.PlayerChunkSender.wrapOperation$zzo000$antixray$setBatchStartPacketArgument(PlayerChunkSender.java:557)
	at knot//net.minecraft.server.network.PlayerChunkSender.mixinextras$bridge$wrapOperation$zzo000$antixray$setBatchStartPacketArgument$25(PlayerChunkSender.java)
	at knot//net.minecraft.server.network.PlayerChunkSender.wrapOperation$bhe000$fabric-data-attachment-api-v1$sendInitialAttachmentData(PlayerChunkSender.java:1047)
	at knot//net.minecraft.server.network.PlayerChunkSender.sendNextChunks(PlayerChunkSender.java:80)
	at knot//net.minecraft.server.MinecraftServer.tickChildren(MinecraftServer.java:1143)
	at knot//net.minecraft.server.MinecraftServer.tickServer(MinecraftServer.java:980)
	at knot//net.minecraft.server.dedicated.DedicatedServer.tickServer(DedicatedServer.java:278)
	at knot//net.minecraft.server.MinecraftServer.processPacketsAndTick(MinecraftServer.java:1013)
	at knot//net.minecraft.server.MinecraftServer.runServer(MinecraftServer.java:752)
	at knot//net.minecraft.server.MinecraftServer.lambda$spin$0(MinecraftServer.java:310)
	at java.base/java.lang.Thread.run(Thread.java:1474)
[11:40:48] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[11:40:48] [RCON Client /127.0.0.1 #155/INFO]: Thread RCON Client /127.0.0.1 shutting down
[11:41:50] [Server thread/INFO]: Player Shini standing on air - force-sending blocks below
[11:42:03] [Server thread/INFO]: Player Shini standing on air - force-sending blocks below
[11:42:34] [Server thread/INFO]: Player Shini standing on air - force-sending blocks below
[11:42:45] [Server thread/INFO]: Player Shini standing on air - force-sending blocks below
[11:42:48] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[11:42:48] [RCON Client /127.0.0.1 #156/INFO]: Thread RCON Client /127.0.0.1 shutting down
[11:43:00] [Server thread/INFO]: Player Shini standing on air - force-sending blocks below
[11:43:47] [Server thread/INFO]: Player Shini standing on air - force-sending blocks below
[11:44:10] [Server thread/INFO]: Player Shini standing on air - force-sending blocks below
[11:44:34] [Server thread/INFO]: Player Shini standing on air - force-sending blocks below
[11:44:48] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[11:44:48] [RCON Client /127.0.0.1 #157/INFO]: Thread RCON Client /127.0.0.1 shutting down
[11:45:02] [Server thread/INFO]: Player Shini standing on air - force-sending blocks below
[11:45:13] [Server thread/INFO]: Player Shini standing on air - force-sending blocks below
[11:45:25] [Server thread/INFO]: Player Shini standing on air - force-sending blocks below
[11:46:24] [Server thread/INFO]: Player Shini standing on air - force-sending blocks below
[11:46:47] [Server thread/INFO]: Player Shini standing on air - force-sending blocks below
[11:46:48] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[11:46:48] [RCON Client /127.0.0.1 #158/INFO]: Thread RCON Client /127.0.0.1 shutting down
[11:46:48] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[11:46:48] [RCON Client /127.0.0.1 #159/INFO]: Thread RCON Client /127.0.0.1 shutting down
[11:46:48] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[11:46:48] [RCON Client /127.0.0.1 #160/INFO]: Thread RCON Client /127.0.0.1 shutting down
[11:46:48] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[11:46:48] [RCON Client /127.0.0.1 #161/INFO]: Thread RCON Client /127.0.0.1 shutting down
[11:46:50] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[11:46:50] [Server thread/INFO]: MoonTester lost connection: Killed
[11:46:50] [RCON Client /127.0.0.1 #162/INFO]: Thread RCON Client /127.0.0.1 shutting down
[11:46:50] [Server thread/INFO]: System chat: MoonTester left the game
```
## Status
```
There are 2 of a max of 10 players online: [AFK] Farmbot, Shini
installed datapack: v9
```
## Last stormtalon/error log lines
```
[11:31:04] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[11:31:04] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[11:31:04] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Multi-version packs cannot support minimum version of less than 15, since this will leave versions in range unable to load pack.
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[11:31:07] [Worker-Main-11/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/stairs.mcfunction, ignoring
[11:31:07] [Worker-Main-11/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/slab.mcfunction, ignoring
[11:31:07] [Worker-Main-11/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/click_effects.mcfunction, ignoring
[11:31:07] [Worker-Main-11/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/both.mcfunction, ignoring
[11:31:07] [Worker-Main-11/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/enable/global_sitting.mcfunction, ignoring
[11:31:07] [Worker-Main-11/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/enable/block_sitting.mcfunction, ignoring
[11:31:07] [Worker-Main-11/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/disable/global_sitting.mcfunction, ignoring
[11:31:07] [Worker-Main-11/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/disable/block_sitting.mcfunction, ignoring
[11:31:43] [Server thread/ERROR]: Some mod tried to create a chunk update packet, without the packet context present! This will cause issues!
[11:31:43] [Server thread/ERROR]: Please report this to mods in the stack-trace below!
java.lang.IllegalStateException
[11:40:05] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[11:40:05] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[11:40:05] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Multi-version packs cannot support minimum version of less than 15, since this will leave versions in range unable to load pack.
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[11:40:07] [Worker-Main-13/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/stairs.mcfunction, ignoring
[11:40:07] [Worker-Main-13/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/slab.mcfunction, ignoring
[11:40:07] [Worker-Main-13/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/click_effects.mcfunction, ignoring
[11:40:07] [Worker-Main-13/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/both.mcfunction, ignoring
[11:40:07] [Worker-Main-13/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/enable/global_sitting.mcfunction, ignoring
[11:40:07] [Worker-Main-13/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/enable/block_sitting.mcfunction, ignoring
[11:40:07] [Worker-Main-13/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/disable/global_sitting.mcfunction, ignoring
[11:40:07] [Worker-Main-13/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/disable/block_sitting.mcfunction, ignoring
[11:40:43] [Server thread/ERROR]: Some mod tried to create a chunk update packet, without the packet context present! This will cause issues!
[11:40:43] [Server thread/ERROR]: Please report this to mods in the stack-trace below!
java.lang.IllegalStateException
```
