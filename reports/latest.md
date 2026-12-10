# Stormtalon server report
time: 2026-12-10 07:30:01 UTC  (13:00 IST)
## Installed Wild v26 (sha1 c8fe689195b538d55870068bab6416b8312c6218)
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
[07:30:04] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[07:30:04] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[07:30:04] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Multi-version packs cannot support minimum version of less than 15, since this will leave versions in range unable to load pack.
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
```
## Commands from requests/commands.txt
> list
```
There are 1 of a max of 10 players online: Farmbot
```
> player MoonTester spawn at 0 120 0 facing 0 0 in moon:moon in survival
```

```
> function wild:test/qa_rename
```
Running function wild:test/qa_rename
```
### log lines during these commands
```
[07:30:22] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[07:30:22] [RCON Client /127.0.0.1 #38/INFO]: Thread RCON Client /127.0.0.1 shutting down
[07:30:22] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[07:30:22] [RCON Client /127.0.0.1 #39/INFO]: Thread RCON Client /127.0.0.1 shutting down
[07:30:23] [Server thread/INFO]: MoonTester[local] logged in with entity id 2667 at (0.5, 120.0, 0.5)
[07:30:23] [Server thread/INFO]: [Essential Commands] Loading PlayerData for player with uuid '85096a39-3837-3873-855f-0609cf53b0b7'.
[07:30:23] [Server thread/INFO]: System chat: MoonTester joined the game
[07:30:23] [Server thread/INFO]: [Essential Commands] Loading PlayerProfile for player with uuid '85096a39-3837-3873-855f-0609cf53b0b7'.
[07:30:23] [Server thread/INFO]: Not sending network capabilities to MoonTester as JamLib is not installed
[07:30:23] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[07:30:23] [RCON Client /127.0.0.1 #40/INFO]: Thread RCON Client /127.0.0.1 shutting down
[07:30:23] [Server thread/ERROR]: Some mod tried to create a chunk update packet, without the packet context present! This will cause issues!
[07:30:23] [Server thread/ERROR]: Please report this to mods in the stack-trace below!
java.lang.IllegalStateException
	at knot//eu.pb4.polymer.core.impl.PolymerImplUtils.warnMissingContextChunkPacket(PolymerImplUtils.java:283)
	at knot//net.minecraft.network.protocol.game.ClientboundLevelChunkPacketData$BlockEntityInfo.modifyExpressionValue$dah000$polymer-core$changeNbt(ClientboundLevelChunkPacketData.java:1026)
	at knot//net.minecraft.network.protocol.game.ClientboundLevelChunkPacketData$BlockEntityInfo.create(ClientboundLevelChunkPacketData.java:132)
	at knot//net.minecraft.network.protocol.game.ClientboundLevelChunkPacketData.<init>(ClientboundLevelChunkPacketData.java:58)
	at knot//net.minecraft.network.protocol.game.ClientboundLevelChunkWithLightPacket.mixinextras$bridge$newClientboundLevelChunkPacketData$24(ClientboundLevelChunkWithLightPacket.java)
	at knot//net.minecraft.network.protocol.game.ClientboundLevelChunkWithLightPacket.mda8fde3$antixray$lambda$setChunkPacketInfoArgument$0$1(ClientboundLevelChunkWithLightPacket.java:566)
	at java.base/jdk.internal.vm.ScopedValueContainer.callWithoutScope(ScopedValueContainer.java:162)
	at java.base/jdk.internal.vm.ScopedValueContainer.call(ScopedValueContainer.java:147)
	at java.base/java.lang.ScopedValue$Carrier.call(ScopedValue.java:419)
	at knot//net.minecraft.network.protocol.game.ClientboundLevelChunkWithLightPacket.wrapOperation$zzi000$antixray$setChunkPacketInfoArgument(ClientboundLevelChunkWithLightPacket.java:566)
	at knot//net.minecraft.network.protocol.game.ClientboundLevelChunkWithLightPacket.<init>(ClientboundLevelChunkWithLightPacket.java:31)
	at knot//net.minecraft.server.network.PlayerChunkSender.mixinextras$bridge$newClientboundLevelChunkWithLightPacket$26(PlayerChunkSender.java)
	at knot//net.minecraft.server.network.PlayerChunkSender.mda8fde3$polymer-core$lambda$addContext$0$1(PlayerChunkSender.java:2526)
	at java.base/jdk.internal.vm.ScopedValueContainer.callWithoutScope(ScopedValueContainer.java:162)
	at java.base/jdk.internal.vm.ScopedValueContainer.call(ScopedValueContainer.java:147)
	at java.base/java.lang.ScopedValue$Carrier.call(ScopedValue.java:419)
	at knot//net.fabricmc.fabric.api.networking.v1.context.PacketContext.supplyWithContext(PacketContext.java:175)
	at knot//net.minecraft.server.network.PlayerChunkSender.wrapOperation$dae000$polymer-core$addContext(PlayerChunkSender.java:2526)
	at knot//net.minecraft.server.network.PlayerChunkSender.wrapOperation$dae000$polymer-core$addContext$mixinextras$bridge$23(PlayerChunkSender.java)
	at knot//net.minecraft.server.network.PlayerChunkSender.sendChunk(PlayerChunkSender.java:87)
	at knot//net.minecraft.server.network.PlayerChunkSender.mixinextras$bridge$sendChunk$24(PlayerChunkSender.java)
	at knot//net.minecraft.server.network.PlayerChunkSender.mda8fde3$antixray$lambda$setBatchStartPacketArgument$0$0(PlayerChunkSender.java:557)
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
[07:30:23] [Server thread/INFO]: Locating element #minecraft:village (minecraft:village_desert) took 0 ms
```
## Status
```
There are 2 of a max of 10 players online: Farmbot, MoonTester
installed datapack: v11
```
## Last stormtalon/error log lines
```
[07:22:23] [Server thread/ERROR]: Some mod tried to create a chunk update packet, without the packet context present! This will cause issues!
[07:22:23] [Server thread/ERROR]: Please report this to mods in the stack-trace below!
java.lang.IllegalStateException
[07:26:04] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[07:26:04] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[07:26:04] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Multi-version packs cannot support minimum version of less than 15, since this will leave versions in range unable to load pack.
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[07:26:07] [Worker-Main-5/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/stairs.mcfunction, ignoring
[07:26:07] [Worker-Main-5/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/slab.mcfunction, ignoring
[07:26:07] [Worker-Main-5/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/click_effects.mcfunction, ignoring
[07:26:07] [Worker-Main-5/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/both.mcfunction, ignoring
[07:26:07] [Worker-Main-5/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/enable/global_sitting.mcfunction, ignoring
[07:26:07] [Worker-Main-5/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/enable/block_sitting.mcfunction, ignoring
[07:26:07] [Worker-Main-5/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/disable/global_sitting.mcfunction, ignoring
[07:26:07] [Worker-Main-5/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/disable/block_sitting.mcfunction, ignoring
[07:30:04] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[07:30:04] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[07:30:04] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Multi-version packs cannot support minimum version of less than 15, since this will leave versions in range unable to load pack.
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[07:30:07] [Worker-Main-6/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/stairs.mcfunction, ignoring
[07:30:07] [Worker-Main-6/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/slab.mcfunction, ignoring
[07:30:07] [Worker-Main-6/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/click_effects.mcfunction, ignoring
[07:30:07] [Worker-Main-6/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/both.mcfunction, ignoring
[07:30:07] [Worker-Main-6/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/enable/global_sitting.mcfunction, ignoring
[07:30:07] [Worker-Main-6/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/enable/block_sitting.mcfunction, ignoring
[07:30:07] [Worker-Main-6/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/disable/global_sitting.mcfunction, ignoring
[07:30:07] [Worker-Main-6/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/disable/block_sitting.mcfunction, ignoring
[07:30:23] [Server thread/ERROR]: Some mod tried to create a chunk update packet, without the packet context present! This will cause issues!
[07:30:23] [Server thread/ERROR]: Please report this to mods in the stack-trace below!
java.lang.IllegalStateException
```
