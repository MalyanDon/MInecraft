# Stormtalon server report
time: 2026-12-06 12:30:01 UTC  (18:00 IST)
## Installed Wild v8 (sha1 e1575f3791a599803ab9887eee9c173c198af6cd)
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
[12:30:04] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[12:30:04] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[12:30:04] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Multi-version packs cannot support minimum version of less than 15, since this will leave versions in range unable to load pack.
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
```
## Commands from requests/commands.txt
(waited 20 s)
> player MoonTester spawn at 3000 150 3000 facing 0 0 in moon:moon in survival
```

```
(waited 5 s)
> function moon:test/qa_ws_swamp
```
Running function moon:test/qa_ws_swamp
```
(waited 240 s)
> data get storage moon:dbg qa.ws
```
Storage moon:dbg has the following contents: {bot_deaths: 0, pos: [-143.5d, 67.0d, 844.5d], tried: 4, rate: 100, animals_20s: 3, done: 1b, animals_60s: 6, animals_150s: 6, wild_config: {rate: 100, spawning: 1b}, example: {color: "gold", text: "Crocodile"}, animals_world_60s: 6, herd_animals_64: 18, total: 6, traders_near: 0, biome: "swamp", gamemode: 0, villagers_near: 0, animals_world_150s: 6}
```
> function wild:test/status
```
Running function wild:test/status
```
> data get storage wild:dbg
```
Storage wild:dbg has the following contents: {later: {parts: 0, animals: 0, config: {rate: 100, spawning: 0b}}, now: {parts: 701, animals: 12, config: {rate: 100, spawning: 0b}}, s: {parts: 612, st: {village: 0, land_ok: 7, farm: 0, player: 0, crowd: 2, ground: 0, try: 10}, config: {rate: 100, spawning: 1b}, animals: 6}}
```
> function moon:test/qa_ws_plains
```
Running function moon:test/qa_ws_plains
```
(waited 240 s)
> data get storage moon:dbg qa.ws
```
Storage moon:dbg has the following contents: {bot_deaths: 0, pos: [-184.5d, 70.0d, -942.5d], tried: 20, rate: 100, animals_20s: 2, done: 1b, animals_60s: 6, animals_150s: 6, wild_config: {rate: 100, spawning: 1b}, example: {color: "gold", text: "Lioness"}, animals_world_60s: 6, herd_animals_64: 5, total: 6, traders_near: 0, biome: "plains", gamemode: 0, villagers_near: 0, animals_world_150s: 6}
```
> function wild:test/status
```
Running function wild:test/status
```
> data get storage wild:dbg
```
Storage wild:dbg has the following contents: {later: {parts: 0, animals: 0, config: {rate: 100, spawning: 0b}}, now: {parts: 701, animals: 12, config: {rate: 100, spawning: 0b}}, s: {parts: 567, st: {village: 0, land_ok: 15, farm: 0, player: 0, crowd: 2, ground: 0, try: 27}, config: {rate: 100, spawning: 1b}, animals: 8}}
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
[12:30:42] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[12:30:42] [RCON Client /127.0.0.1 #234/INFO]: Thread RCON Client /127.0.0.1 shutting down
[12:30:43] [Server thread/INFO]: MoonTester[local] logged in with entity id 71239 at (3000.5, 150.0, 3000.5)
[12:30:43] [Server thread/INFO]: [Essential Commands] Loading PlayerData for player with uuid '85096a39-3837-3873-855f-0609cf53b0b7'.
[12:30:43] [Server thread/INFO]: System chat: MoonTester joined the game
[12:30:43] [Server thread/INFO]: [Essential Commands] Loading PlayerProfile for player with uuid '85096a39-3837-3873-855f-0609cf53b0b7'.
[12:30:43] [Server thread/INFO]: Not sending network capabilities to MoonTester as JamLib is not installed
[12:30:43] [Server thread/ERROR]: Some mod tried to create a chunk update packet, without the packet context present! This will cause issues!
[12:30:43] [Server thread/ERROR]: Please report this to mods in the stack-trace below!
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
[12:30:47] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[12:30:47] [RCON Client /127.0.0.1 #235/INFO]: Thread RCON Client /127.0.0.1 shutting down
[12:34:48] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[12:34:48] [RCON Client /127.0.0.1 #236/INFO]: Thread RCON Client /127.0.0.1 shutting down
[12:34:48] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[12:34:48] [RCON Client /127.0.0.1 #237/INFO]: Thread RCON Client /127.0.0.1 shutting down
[12:34:48] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[12:34:48] [RCON Client /127.0.0.1 #238/INFO]: Thread RCON Client /127.0.0.1 shutting down
[12:34:48] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[12:34:48] [RCON Client /127.0.0.1 #239/INFO]: Thread RCON Client /127.0.0.1 shutting down
[12:38:48] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[12:38:48] [RCON Client /127.0.0.1 #240/INFO]: Thread RCON Client /127.0.0.1 shutting down
[12:38:48] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[12:38:48] [RCON Client /127.0.0.1 #241/INFO]: Thread RCON Client /127.0.0.1 shutting down
[12:38:48] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[12:38:48] [RCON Client /127.0.0.1 #242/INFO]: Thread RCON Client /127.0.0.1 shutting down
[12:38:48] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[12:38:48] [RCON Client /127.0.0.1 #243/INFO]: Thread RCON Client /127.0.0.1 shutting down
[12:38:50] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[12:38:50] [Server thread/INFO]: MoonTester lost connection: Killed
[12:38:50] [Server thread/INFO]: System chat: MoonTester left the game
[12:38:50] [RCON Client /127.0.0.1 #244/INFO]: Thread RCON Client /127.0.0.1 shutting down
```
## Status
```
There are 1 of a max of 10 players online: [AFK] Farmbot
installed datapack: v9
```
## Last stormtalon/error log lines
```
[12:19:29] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[12:19:29] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[12:19:29] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Multi-version packs cannot support minimum version of less than 15, since this will leave versions in range unable to load pack.
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[12:19:32] [Worker-Main-18/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/stairs.mcfunction, ignoring
[12:19:32] [Worker-Main-18/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/slab.mcfunction, ignoring
[12:19:32] [Worker-Main-18/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/click_effects.mcfunction, ignoring
[12:19:32] [Worker-Main-18/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/both.mcfunction, ignoring
[12:19:32] [Worker-Main-18/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/enable/global_sitting.mcfunction, ignoring
[12:19:32] [Worker-Main-18/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/enable/block_sitting.mcfunction, ignoring
[12:19:32] [Worker-Main-18/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/disable/global_sitting.mcfunction, ignoring
[12:19:32] [Worker-Main-18/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/disable/block_sitting.mcfunction, ignoring
[12:20:09] [Server thread/ERROR]: Some mod tried to create a chunk update packet, without the packet context present! This will cause issues!
[12:20:09] [Server thread/ERROR]: Please report this to mods in the stack-trace below!
java.lang.IllegalStateException
[12:30:04] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[12:30:04] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[12:30:04] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Multi-version packs cannot support minimum version of less than 15, since this will leave versions in range unable to load pack.
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[12:30:06] [Worker-Main-19/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/stairs.mcfunction, ignoring
[12:30:06] [Worker-Main-19/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/slab.mcfunction, ignoring
[12:30:06] [Worker-Main-19/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/click_effects.mcfunction, ignoring
[12:30:06] [Worker-Main-19/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/both.mcfunction, ignoring
[12:30:06] [Worker-Main-19/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/enable/global_sitting.mcfunction, ignoring
[12:30:06] [Worker-Main-19/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/enable/block_sitting.mcfunction, ignoring
[12:30:06] [Worker-Main-19/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/disable/global_sitting.mcfunction, ignoring
[12:30:06] [Worker-Main-19/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/disable/block_sitting.mcfunction, ignoring
[12:30:43] [Server thread/ERROR]: Some mod tried to create a chunk update packet, without the packet context present! This will cause issues!
[12:30:43] [Server thread/ERROR]: Please report this to mods in the stack-trace below!
java.lang.IllegalStateException
```
