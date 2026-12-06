# Stormtalon server report
time: 2026-12-06 08:33:01 UTC  (14:03 IST)
## Installed Moon v31 (sha1 40bfb2baef0c6d5fd69714788ceb288c55a817c0), previous one backed up as Moon_Datapack-20261206-083305.zip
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
[08:33:05] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[08:33:05] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[08:33:05] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Multi-version packs cannot support minimum version of less than 15, since this will leave versions in range unable to load pack.
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
```
## Commands from requests/commands.txt
(waited 15 s)
> function moon:test/sim_setup
```
Running function moon:test/sim_setup
```
(waited 5 s)
> player MoonTester spawn at 3000 151 3000 facing 0 0 in moon:moon in survival
```

```
(waited 5 s)
> function moon:test/sim_equip
```
Running function moon:test/sim_equip
```
(waited 95 s)
> function moon:test/sim_boss
```
Running function moon:test/sim_boss
```
(waited 24 s)
> function moon:test/sim_wild
```
Running function moon:test/sim_wild
```
(waited 16 s)
> function moon:test/sim_outpost
```
Running function moon:test/sim_outpost
```
(waited 15 s)
> function moon:test/sim_end
```
Running function moon:test/sim_end
```
> player MoonTester kill
```
Can only manipulate existing players
```
> data get storage moon:dbg sim
```
Storage moon:dbg has the following contents: {wild_near: 1, start_time: 1b, boss_dmg_x10: 72, log: [{drifters: 0, o2: 300, mobs: 0, crawlers: 0, t: 10, deaths: 0, stalkers: 0, mites: 0, hp: 20, dmg_x10: 0}, {drifters: 0, o2: 290, mobs: 0, crawlers: 0, t: 20, deaths: 0, stalkers: 0, mites: 0, hp: 20, dmg_x10: 0}, {drifters: 0, o2: 280, mobs: 0, crawlers: 0, t: 30, deaths: 0, stalkers: 0, mites: 0, hp: 20, dmg_x10: 0}, {drifters: 0, o2: 270, mobs: 0, crawlers: 0, t: 40, deaths: 0, stalkers: 0, mites: 0, hp: 20, dmg_x10: 0}, {drifters: 0, o2: 260, mobs: 0, crawlers: 0, t: 50, deaths: 0, stalkers: 0, mites: 0, hp: 20, dmg_x10: 0}, {drifters: 0, o2: 250, mobs: 0, crawlers: 0, t: 60, deaths: 0, stalkers: 0, mites: 0, hp: 20, dmg_x10: 0}, {drifters: 0, o2: 240, mobs: 0, crawlers: 0, t: 70, deaths: 0, stalkers: 0, mites: 0, hp: 20, dmg_x10: 0}, {drifters: 0, o2: 230, mobs: 0, crawlers: 0, t: 80, deaths: 0, stalkers: 0, mites: 0, hp: 20, dmg_x10: 0}, {drifters: 0, o2: 220, mobs: 0, crawlers: 0, t: 90, deaths: 0, stalkers: 0, mites: 0, hp: 20, dmg_x10: 0}], boss: {parts: 146, state: 2, max: 9000, arenas: 7, hp: 9000, fx: 0, atk: 2, bosses: 1}, hp0: 20.0f, boss_hp_after: 16, boss_deaths: 0}
```
### log lines during these commands
```
[08:33:26] [Server thread/INFO]: Player H4desPlayz standing on air - force-sending blocks below
[08:33:39] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[08:33:39] [RCON Client /127.0.0.1 #48/INFO]: Thread RCON Client /127.0.0.1 shutting down
[08:33:44] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[08:33:44] [RCON Client /127.0.0.1 #49/INFO]: Thread RCON Client /127.0.0.1 shutting down
[08:33:44] [Server thread/INFO]: MoonTester[local] logged in with entity id 16145 at (3000.5, 151.0, 3000.5)
[08:33:44] [Server thread/INFO]: [Essential Commands] Loading PlayerData for player with uuid '85096a39-3837-3873-855f-0609cf53b0b7'.
[08:33:44] [Server thread/INFO]: System chat: MoonTester joined the game
[08:33:44] [Server thread/INFO]: [Essential Commands] Loading PlayerProfile for player with uuid '85096a39-3837-3873-855f-0609cf53b0b7'.
[08:33:44] [Server thread/INFO]: Not sending network capabilities to MoonTester as JamLib is not installed
[08:33:44] [Server thread/ERROR]: Some mod tried to create a chunk update packet, without the packet context present! This will cause issues!
[08:33:44] [Server thread/ERROR]: Please report this to mods in the stack-trace below!
java.lang.IllegalStateException
	at knot//eu.pb4.polymer.core.impl.PolymerImplUtils.warnMissingContextChunkPacket(PolymerImplUtils.java:283)
	at knot//net.minecraft.network.protocol.game.ClientboundLevelChunkPacketData$BlockEntityInfo.modifyExpressionValue$dab000$polymer-core$changeNbt(ClientboundLevelChunkPacketData.java:1026)
	at knot//net.minecraft.network.protocol.game.ClientboundLevelChunkPacketData$BlockEntityInfo.create(ClientboundLevelChunkPacketData.java:132)
	at knot//net.minecraft.network.protocol.game.ClientboundLevelChunkPacketData.<init>(ClientboundLevelChunkPacketData.java:58)
	at knot//net.minecraft.network.protocol.game.ClientboundLevelChunkWithLightPacket.mixinextras$bridge$newClientboundLevelChunkPacketData$24(ClientboundLevelChunkWithLightPacket.java)
	at knot//net.minecraft.network.protocol.game.ClientboundLevelChunkWithLightPacket.md5723eb$antixray$lambda$setChunkPacketInfoArgument$0$1(ClientboundLevelChunkWithLightPacket.java:566)
	at java.base/jdk.internal.vm.ScopedValueContainer.callWithoutScope(ScopedValueContainer.java:162)
	at java.base/jdk.internal.vm.ScopedValueContainer.call(ScopedValueContainer.java:147)
	at java.base/java.lang.ScopedValue$Carrier.call(ScopedValue.java:419)
	at knot//net.minecraft.network.protocol.game.ClientboundLevelChunkWithLightPacket.wrapOperation$zzi000$antixray$setChunkPacketInfoArgument(ClientboundLevelChunkWithLightPacket.java:566)
	at knot//net.minecraft.network.protocol.game.ClientboundLevelChunkWithLightPacket.<init>(ClientboundLevelChunkWithLightPacket.java:31)
	at knot//net.minecraft.server.network.PlayerChunkSender.mixinextras$bridge$newClientboundLevelChunkWithLightPacket$26(PlayerChunkSender.java)
	at knot//net.minecraft.server.network.PlayerChunkSender.md5723eb$polymer-core$lambda$addContext$0$1(PlayerChunkSender.java:2526)
	at java.base/jdk.internal.vm.ScopedValueContainer.callWithoutScope(ScopedValueContainer.java:162)
	at java.base/jdk.internal.vm.ScopedValueContainer.call(ScopedValueContainer.java:147)
	at java.base/java.lang.ScopedValue$Carrier.call(ScopedValue.java:419)
	at knot//net.fabricmc.fabric.api.networking.v1.context.PacketContext.supplyWithContext(PacketContext.java:175)
	at knot//net.minecraft.server.network.PlayerChunkSender.wrapOperation$cpo000$polymer-core$addContext(PlayerChunkSender.java:2526)
	at knot//net.minecraft.server.network.PlayerChunkSender.wrapOperation$cpo000$polymer-core$addContext$mixinextras$bridge$23(PlayerChunkSender.java)
	at knot//net.minecraft.server.network.PlayerChunkSender.sendChunk(PlayerChunkSender.java:87)
	at knot//net.minecraft.server.network.PlayerChunkSender.mixinextras$bridge$sendChunk$24(PlayerChunkSender.java)
	at knot//net.minecraft.server.network.PlayerChunkSender.md5723eb$antixray$lambda$setBatchStartPacketArgument$0$0(PlayerChunkSender.java:557)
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
[08:33:49] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[08:33:49] [RCON Client /127.0.0.1 #50/INFO]: Thread RCON Client /127.0.0.1 shutting down
[08:34:23] [Server thread/INFO]: System chat: MoonTester has made the advancement [Mayday]
[08:35:03] [Server thread/INFO]: Player H4desPlayz standing on air - force-sending blocks below
[08:35:24] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[08:35:24] [RCON Client /127.0.0.1 #51/INFO]: Thread RCON Client /127.0.0.1 shutting down
[08:35:24] [Server thread/INFO]: Player H4desPlayz standing on air - force-sending blocks below
[08:35:48] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[08:35:48] [RCON Client /127.0.0.1 #52/INFO]: Thread RCON Client /127.0.0.1 shutting down
[08:36:02] [Server thread/INFO]: System chat: MoonTester was slain by Hoglin
[08:36:02] [Server thread/INFO]: MoonTester lost connection: MoonTester died
[08:36:02] [Server thread/INFO]: System chat: MoonTester left the game
[08:36:04] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[08:36:04] [RCON Client /127.0.0.1 #53/INFO]: Thread RCON Client /127.0.0.1 shutting down
[08:36:07] [Server thread/INFO]: Player H4desPlayz standing on air - force-sending blocks below
[08:36:19] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[08:36:19] [RCON Client /127.0.0.1 #54/INFO]: Thread RCON Client /127.0.0.1 shutting down
[08:36:19] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[08:36:19] [RCON Client /127.0.0.1 #55/INFO]: Thread RCON Client /127.0.0.1 shutting down
[08:36:19] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[08:36:19] [RCON Client /127.0.0.1 #56/INFO]: Thread RCON Client /127.0.0.1 shutting down
```
## Status
```
There are 2 of a max of 10 players online: [AFK] Farmbot, H4desPlayz
installed datapack: v9
```
## Last stormtalon/error log lines
```
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[08:28:05] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[08:28:05] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Multi-version packs cannot support minimum version of less than 15, since this will leave versions in range unable to load pack.
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[08:28:07] [Worker-Main-8/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/stairs.mcfunction, ignoring
[08:28:07] [Worker-Main-8/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/slab.mcfunction, ignoring
[08:28:07] [Worker-Main-8/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/click_effects.mcfunction, ignoring
[08:28:07] [Worker-Main-8/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/both.mcfunction, ignoring
[08:28:07] [Worker-Main-8/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/enable/global_sitting.mcfunction, ignoring
[08:28:07] [Worker-Main-8/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/enable/block_sitting.mcfunction, ignoring
[08:28:07] [Worker-Main-8/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/disable/global_sitting.mcfunction, ignoring
[08:28:07] [Worker-Main-8/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/disable/block_sitting.mcfunction, ignoring
MinecraftClientHttpException[type=HTTP_ERROR, status=404, response=ErrorResponse[path=/users/profiles/minecraft/moontester, error=null, errorMessage=Couldn't find any profile with name moontester, details=null]]
	at knot//com.mojang.authlib.minecraft.client.MinecraftClient.buildHttpException(MinecraftClient.java:170)
MinecraftClientHttpException[type=HTTP_ERROR, status=404, response=ErrorResponse[path=/users/profiles/minecraft/moontester, error=null, errorMessage=Couldn't find any profile with name moontester, details=null]]
	at knot//com.mojang.authlib.minecraft.client.MinecraftClient.buildHttpException(MinecraftClient.java:170)
[08:33:05] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[08:33:05] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[08:33:05] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Multi-version packs cannot support minimum version of less than 15, since this will leave versions in range unable to load pack.
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[08:33:07] [Worker-Main-9/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/stairs.mcfunction, ignoring
[08:33:07] [Worker-Main-9/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/slab.mcfunction, ignoring
[08:33:07] [Worker-Main-9/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/click_effects.mcfunction, ignoring
[08:33:07] [Worker-Main-9/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/both.mcfunction, ignoring
[08:33:07] [Worker-Main-9/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/enable/global_sitting.mcfunction, ignoring
[08:33:07] [Worker-Main-9/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/enable/block_sitting.mcfunction, ignoring
[08:33:07] [Worker-Main-9/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/disable/global_sitting.mcfunction, ignoring
[08:33:07] [Worker-Main-9/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/disable/block_sitting.mcfunction, ignoring
[08:33:44] [Server thread/ERROR]: Some mod tried to create a chunk update packet, without the packet context present! This will cause issues!
[08:33:44] [Server thread/ERROR]: Please report this to mods in the stack-trace below!
java.lang.IllegalStateException
```
