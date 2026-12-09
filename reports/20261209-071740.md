# Stormtalon server report
time: 2026-12-09 07:12:01 UTC  (12:42 IST)
## Installed Moon v79 (sha1 bcbbe5d421f71127f0a3ddf6fa217b4410a3cc98), previous one backed up as Moon_Datapack-20261209-071205.zip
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
[07:12:05] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[07:12:05] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[07:12:05] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Multi-version packs cannot support minimum version of less than 15, since this will leave versions in range unable to load pack.
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
```
## Commands from requests/commands.txt
(waited 40 s)
> list
```
There are 1 of a max of 10 players online: [AFK] Farmbot
```
> player MoonTester spawn at 3000 150 2990 facing 0 0 in moon:moon in survival
```

```
(waited 5 s)
> function moon:test/qa_scan
```
Running function moon:test/qa_scan
```
(waited 25 s)
> data get storage moon:dbg qa.scan
```
Storage moon:dbg has the following contents: {e2_citadel: {name: "Lunar Citadel", z: 2012, x: 2808, color: "dark_purple", dz: 2190, dx: 2143, d: 2187, hint: "the Citadel Warden holds the gate"}, item: {"minecraft:rarity": "rare", "minecraft:custom_data": {moon: {scanner: 1b}}, "minecraft:lore": [{italic: 0b, color: "gray", text: "Sneak while holding it to scan."}, {italic: 0b, color: "gray", text: "Each scan locks the next kind of site:"}, {italic: 0b, color: "dark_aqua", text: "North Mine, Selenite Hive, Monolith, Lunar Citadel."}], "minecraft:item_name": {color: "aqua", text: "Survey Scanner"}}, e2_monolith: {name: "The Monolith", z: 4903, x: 1903, color: "dark_gray", dz: 560, dx: 1040, d: 1020, hint: "the Monolith Sentinel wakes at sunrise"}, e2_hive: {name: "Selenite Hive", z: 2079, x: 2126, color: "light_purple", dz: 136, dx: 80, d: 150, hint: "the Grand Lunar's throne room"}, e1_mine: {name: "North Mine", z: 2453, x: 2086, color: "gold", dz: 257, dx: 400, d: 407, hint: "Harvester Prime sleeps in its deepest chamber"}}
```
> data get storage moon:dbg qa.scan_done
```
Storage moon:dbg has the following contents: 1b
```
> function moon:test/qa_worldbosses
```
Running function moon:test/qa_worldbosses
```
(waited 150 s)
> data get storage moon:dbg qa.wb
```
Storage moon:dbg has the following contents: {infernal: {parts: 0, body_left: 0, hits: 1, defeated: 1b, worldbreaker: 0, summoned: 0, loot_items: 0, killed: 1b, body: 0}, primordial: {parts: 0, body_left: 0, hits: 1, defeated: 1b, worldbreaker: 0, summoned: 0, loot_items: 0, killed: 1b, body: 0}, thornheart: {parts: 0, body_left: 0, hits: 1, defeated: 1b, worldbreaker: 0, summoned: 0, loot_items: 0, killed: 1b, body: 0}}
```
(waited 90 s)
> data get storage moon:dbg qa.wb
```
Storage moon:dbg has the following contents: {infernal: {parts: 0, body_left: 0, hits: 1, defeated: 1b, worldbreaker: 0, summoned: 0, loot_items: 0, killed: 1b, body: 0}, primordial: {parts: 0, body_left: 0, hits: 1, defeated: 1b, worldbreaker: 0, summoned: 0, loot_items: 0, killed: 1b, body: 0}, thornheart: {parts: 0, body_left: 0, hits: 1, defeated: 1b, worldbreaker: 0, summoned: 0, loot_items: 0, killed: 1b, body: 0}}
```
> data get storage moon:dbg qa.wb_done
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
Can only manipulate existing players
```
### log lines during these commands
```
[07:13:04] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[07:13:04] [RCON Client /127.0.0.1 #18/INFO]: Thread RCON Client /127.0.0.1 shutting down
[07:13:04] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[07:13:04] [RCON Client /127.0.0.1 #19/INFO]: Thread RCON Client /127.0.0.1 shutting down
[07:13:04] [Server thread/INFO]: MoonTester[local] logged in with entity id 1917 at (3000.5, 150.0, 2990.5)
[07:13:04] [Server thread/INFO]: [Essential Commands] Loading PlayerData for player with uuid '85096a39-3837-3873-855f-0609cf53b0b7'.
[07:13:04] [Server thread/INFO]: System chat: MoonTester joined the game
[07:13:04] [Server thread/INFO]: [Essential Commands] Loading PlayerProfile for player with uuid '85096a39-3837-3873-855f-0609cf53b0b7'.
[07:13:04] [Server thread/INFO]: Not sending network capabilities to MoonTester as JamLib is not installed
[07:13:04] [Server thread/ERROR]: Some mod tried to create a chunk update packet, without the packet context present! This will cause issues!
[07:13:04] [Server thread/ERROR]: Please report this to mods in the stack-trace below!
java.lang.IllegalStateException
	at knot//eu.pb4.polymer.core.impl.PolymerImplUtils.warnMissingContextChunkPacket(PolymerImplUtils.java:283)
	at knot//net.minecraft.network.protocol.game.ClientboundLevelChunkPacketData$BlockEntityInfo.modifyExpressionValue$dah000$polymer-core$changeNbt(ClientboundLevelChunkPacketData.java:1026)
	at knot//net.minecraft.network.protocol.game.ClientboundLevelChunkPacketData$BlockEntityInfo.create(ClientboundLevelChunkPacketData.java:132)
	at knot//net.minecraft.network.protocol.game.ClientboundLevelChunkPacketData.<init>(ClientboundLevelChunkPacketData.java:58)
	at knot//net.minecraft.network.protocol.game.ClientboundLevelChunkWithLightPacket.mixinextras$bridge$newClientboundLevelChunkPacketData$24(ClientboundLevelChunkWithLightPacket.java)
	at knot//net.minecraft.network.protocol.game.ClientboundLevelChunkWithLightPacket.mdb0507a$antixray$lambda$setChunkPacketInfoArgument$0$1(ClientboundLevelChunkWithLightPacket.java:566)
	at java.base/jdk.internal.vm.ScopedValueContainer.callWithoutScope(ScopedValueContainer.java:162)
	at java.base/jdk.internal.vm.ScopedValueContainer.call(ScopedValueContainer.java:147)
	at java.base/java.lang.ScopedValue$Carrier.call(ScopedValue.java:419)
	at knot//net.minecraft.network.protocol.game.ClientboundLevelChunkWithLightPacket.wrapOperation$zzi000$antixray$setChunkPacketInfoArgument(ClientboundLevelChunkWithLightPacket.java:566)
	at knot//net.minecraft.network.protocol.game.ClientboundLevelChunkWithLightPacket.<init>(ClientboundLevelChunkWithLightPacket.java:31)
	at knot//net.minecraft.server.network.PlayerChunkSender.mixinextras$bridge$newClientboundLevelChunkWithLightPacket$26(PlayerChunkSender.java)
	at knot//net.minecraft.server.network.PlayerChunkSender.mdb0507a$polymer-core$lambda$addContext$0$1(PlayerChunkSender.java:2526)
	at java.base/jdk.internal.vm.ScopedValueContainer.callWithoutScope(ScopedValueContainer.java:162)
	at java.base/jdk.internal.vm.ScopedValueContainer.call(ScopedValueContainer.java:147)
	at java.base/java.lang.ScopedValue$Carrier.call(ScopedValue.java:419)
	at knot//net.fabricmc.fabric.api.networking.v1.context.PacketContext.supplyWithContext(PacketContext.java:175)
	at knot//net.minecraft.server.network.PlayerChunkSender.wrapOperation$dae000$polymer-core$addContext(PlayerChunkSender.java:2526)
	at knot//net.minecraft.server.network.PlayerChunkSender.wrapOperation$dae000$polymer-core$addContext$mixinextras$bridge$23(PlayerChunkSender.java)
	at knot//net.minecraft.server.network.PlayerChunkSender.sendChunk(PlayerChunkSender.java:87)
	at knot//net.minecraft.server.network.PlayerChunkSender.mixinextras$bridge$sendChunk$24(PlayerChunkSender.java)
	at knot//net.minecraft.server.network.PlayerChunkSender.mdb0507a$antixray$lambda$setBatchStartPacketArgument$0$0(PlayerChunkSender.java:557)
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
[07:13:09] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[07:13:09] [RCON Client /127.0.0.1 #20/INFO]: Thread RCON Client /127.0.0.1 shutting down
[07:13:12] [Server thread/INFO]: Locating element moon:e1_mine took 3 ms
[07:13:12] [Server thread/INFO]: Locating element moon:e1_mine took 0 ms
[07:13:12] [Server thread/INFO]: Locating element moon:e1_mine took 8 ms
[07:13:12] [Server thread/INFO]: Locating element moon:e2_hive took 0 ms
[07:13:12] [Server thread/INFO]: Locating element moon:e2_hive took 0 ms
[07:13:12] [Server thread/INFO]: Locating element moon:e2_hive took 0 ms
[07:13:12] [Server thread/INFO]: Locating element moon:e2_monolith took 193 ms
[07:13:12] [Server thread/INFO]: Locating element moon:e2_monolith took 29 ms
[07:13:12] [Server thread/INFO]: Locating element moon:e2_monolith took 97 ms
[07:13:12] [Server thread/INFO]: Locating element moon:e2_citadel took 5 ms
[07:13:12] [Server thread/INFO]: Locating element moon:e2_citadel took 80 ms
[07:13:12] [Server thread/INFO]: Locating element moon:e2_citadel took 0 ms
[07:13:21] [Server thread/INFO]: System chat: MoonTester fell from a high place
[07:13:21] [Server thread/INFO]: MoonTester lost connection: MoonTester died
[07:13:21] [Server thread/INFO]: System chat: MoonTester left the game
[07:13:34] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[07:13:34] [RCON Client /127.0.0.1 #21/INFO]: Thread RCON Client /127.0.0.1 shutting down
[07:13:34] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[07:13:34] [RCON Client /127.0.0.1 #22/INFO]: Thread RCON Client /127.0.0.1 shutting down
[07:13:34] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[07:13:34] [RCON Client /127.0.0.1 #23/INFO]: Thread RCON Client /127.0.0.1 shutting down
[07:16:04] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[07:16:04] [RCON Client /127.0.0.1 #24/INFO]: Thread RCON Client /127.0.0.1 shutting down
[07:17:34] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[07:17:34] [RCON Client /127.0.0.1 #25/INFO]: Thread RCON Client /127.0.0.1 shutting down
[07:17:34] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[07:17:34] [RCON Client /127.0.0.1 #26/INFO]: Thread RCON Client /127.0.0.1 shutting down
[07:17:34] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[07:17:34] [RCON Client /127.0.0.1 #27/INFO]: Thread RCON Client /127.0.0.1 shutting down
[07:17:36] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[07:17:36] [RCON Client /127.0.0.1 #28/INFO]: Thread RCON Client /127.0.0.1 shutting down
```
## Status
```
There are 1 of a max of 10 players online: [AFK] Farmbot
installed datapack: v10
```
## Last stormtalon/error log lines
```
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[07:02:05] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[07:02:05] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Multi-version packs cannot support minimum version of less than 15, since this will leave versions in range unable to load pack.
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[07:02:08] [Worker-Main-2/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/stairs.mcfunction, ignoring
[07:02:08] [Worker-Main-2/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/slab.mcfunction, ignoring
[07:02:08] [Worker-Main-2/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/click_effects.mcfunction, ignoring
[07:02:08] [Worker-Main-2/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/both.mcfunction, ignoring
[07:02:08] [Worker-Main-2/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/enable/global_sitting.mcfunction, ignoring
[07:02:08] [Worker-Main-2/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/enable/block_sitting.mcfunction, ignoring
[07:02:08] [Worker-Main-2/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/disable/global_sitting.mcfunction, ignoring
[07:02:08] [Worker-Main-2/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/disable/block_sitting.mcfunction, ignoring
[07:03:04] [Server thread/ERROR]: Some mod tried to create a chunk update packet, without the packet context present! This will cause issues!
[07:03:04] [Server thread/ERROR]: Please report this to mods in the stack-trace below!
java.lang.IllegalStateException
[07:08:18] [Server thread/INFO]: /198.46.182.214:61169 lost connection: Internal Exception: io.netty.handler.codec.DecoderException: java.io.IOException: Packet login/serverbound/minecraft:hello (ServerboundHelloPacket) was larger than I expected, found 1 bytes extra whilst reading packet serverbound/minecraft:hello
[07:12:05] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[07:12:05] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[07:12:05] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Multi-version packs cannot support minimum version of less than 15, since this will leave versions in range unable to load pack.
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[07:12:08] [Worker-Main-3/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/stairs.mcfunction, ignoring
[07:12:08] [Worker-Main-3/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/slab.mcfunction, ignoring
[07:12:08] [Worker-Main-3/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/click_effects.mcfunction, ignoring
[07:12:08] [Worker-Main-3/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/both.mcfunction, ignoring
[07:12:08] [Worker-Main-3/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/enable/global_sitting.mcfunction, ignoring
[07:12:08] [Worker-Main-3/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/enable/block_sitting.mcfunction, ignoring
[07:12:08] [Worker-Main-3/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/disable/global_sitting.mcfunction, ignoring
[07:12:08] [Worker-Main-3/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/disable/block_sitting.mcfunction, ignoring
[07:13:04] [Server thread/ERROR]: Some mod tried to create a chunk update packet, without the packet context present! This will cause issues!
[07:13:04] [Server thread/ERROR]: Please report this to mods in the stack-trace below!
java.lang.IllegalStateException
```
