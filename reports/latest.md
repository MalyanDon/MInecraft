# Stormtalon server report
time: 2026-12-09 07:02:01 UTC  (12:32 IST)
## Installed Moon v78 (sha1 0e47c4b5d2f56e2bf9d291f368f309f0e2c437ff), previous one backed up as Moon_Datapack-20261209-070205.zip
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
[07:02:05] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[07:02:05] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[07:02:05] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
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
> function moon:test/qa_bosses
```
Running function moon:test/qa_bosses
```
(waited 170 s)
> data get storage moon:dbg qa.bosses
```
Storage moon:dbg has the following contents: {grand_lunar: {old_parts: 0, body_on_boss: 1, hp_start: 9000, defeated_flag: 1b, hits: 18, hp_now: -390, phase: 3, base_pos: [3007.3529219618586d, 168.0d, 3001.2973841559938d], bot_pos: [2992.6792146072544d, 168.0d, 3004.190466922138d], loot_items: 6, o2: 285, bot_in_fight: 0, deaths: 0, shards_in_inv: 1, killed: 1b, body: 1, dmg_x10: 56, body_left: 0}, colossus: {old_parts: 0, body_on_boss: 1, hp_start: 24000, defeated_flag: 1b, hits: 40, hp_now: -740, phase: 3, base_pos: [2999.9034893765247d, 168.0d, 3027.6506399228233d], bot_pos: [2966.6354314137448d, 155.0d, 3001.0501645726677d], loot_items: 0, o2: 225, bot_in_fight: 0, deaths: 0, shards_in_inv: 0, killed: 1b, body: 1, dmg_x10: 98, body_left: 0}, monolith: {old_parts: 0, body_on_boss: 1, hp_start: 9000, defeated_flag: 1b, hits: 18, hp_now: -220, phase: 3, base_pos: [3002.271959283042d, 171.0d, 3004.1978544064127d], bot_pos: [2983.9791596001933d, 168.21457000528767d, 3011.9534599694525d], loot_items: 7, o2: 265, bot_in_fight: 0, deaths: 0, shards_in_inv: 2, killed: 1b, body: 1, dmg_x10: 26, body_left: 0}, harvester: {old_parts: 0, body_on_boss: 1, hp_start: 9000, defeated_flag: 1b, hits: 18, hp_now: -61, phase: 3, base_pos: [3007.0199993324622d, 168.0d, 3000.5000632767087d], bot_pos: [2998.2895633750477d, 168.0d, 3000.499961461049d], loot_items: 7, o2: 285, bot_in_fight: 0, deaths: 0, shards_in_inv: 2, killed: 1b, body: 1, dmg_x10: 28, body_left: 0}, warden: {old_parts: 0, body_on_boss: 1, hp_start: 11000, defeated_flag: 1b, hits: 34, hp_now: -516, phase: 3, base_pos: [2997.6683527932446d, 168.0d, 3014.4528655376375d], bot_pos: [2986.9228026965748d, 172.8209974966521d, 3023.52578223464d], loot_items: 6, o2: 265, bot_in_fight: 0, deaths: 0, shards_in_inv: 2, killed: 1b, body: 1, dmg_x10: 9, body_left: 0}}
```
(waited 120 s)
> data get storage moon:dbg qa.bosses
```
Storage moon:dbg has the following contents: {grand_lunar: {old_parts: 0, body_on_boss: 1, hp_start: 9000, defeated_flag: 1b, hits: 18, hp_now: -390, phase: 3, base_pos: [3007.3529219618586d, 168.0d, 3001.2973841559938d], bot_pos: [2992.6792146072544d, 168.0d, 3004.190466922138d], loot_items: 6, o2: 285, bot_in_fight: 0, deaths: 0, shards_in_inv: 1, killed: 1b, body: 1, dmg_x10: 56, body_left: 0}, colossus: {old_parts: 0, body_on_boss: 1, hp_start: 24000, defeated_flag: 1b, hits: 40, hp_now: -740, phase: 3, base_pos: [2999.9034893765247d, 168.0d, 3027.6506399228233d], bot_pos: [2966.6354314137448d, 155.0d, 3001.0501645726677d], loot_items: 0, o2: 225, bot_in_fight: 0, deaths: 0, shards_in_inv: 0, killed: 1b, body: 1, dmg_x10: 98, body_left: 0}, monolith: {old_parts: 0, body_on_boss: 1, hp_start: 9000, defeated_flag: 1b, hits: 18, hp_now: -220, phase: 3, base_pos: [3002.271959283042d, 171.0d, 3004.1978544064127d], bot_pos: [2983.9791596001933d, 168.21457000528767d, 3011.9534599694525d], loot_items: 7, o2: 265, bot_in_fight: 0, deaths: 0, shards_in_inv: 2, killed: 1b, body: 1, dmg_x10: 26, body_left: 0}, harvester: {old_parts: 0, body_on_boss: 1, hp_start: 9000, defeated_flag: 1b, hits: 18, hp_now: -61, phase: 3, base_pos: [3007.0199993324622d, 168.0d, 3000.5000632767087d], bot_pos: [2998.2895633750477d, 168.0d, 3000.499961461049d], loot_items: 7, o2: 285, bot_in_fight: 0, deaths: 0, shards_in_inv: 2, killed: 1b, body: 1, dmg_x10: 28, body_left: 0}, warden: {old_parts: 0, body_on_boss: 1, hp_start: 11000, defeated_flag: 1b, hits: 34, hp_now: -516, phase: 3, base_pos: [2997.6683527932446d, 168.0d, 3014.4528655376375d], bot_pos: [2986.9228026965748d, 172.8209974966521d, 3023.52578223464d], loot_items: 6, o2: 265, bot_in_fight: 0, deaths: 0, shards_in_inv: 2, killed: 1b, body: 1, dmg_x10: 9, body_left: 0}}
```
> data get storage moon:dbg qa.bosses_done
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
[07:03:03] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[07:03:03] [RCON Client /127.0.0.1 #8/INFO]: Thread RCON Client /127.0.0.1 shutting down
[07:03:03] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[07:03:03] [RCON Client /127.0.0.1 #9/INFO]: Thread RCON Client /127.0.0.1 shutting down
[07:03:04] [Server thread/INFO]: MoonTester[local] logged in with entity id 1073 at (3000.5, 150.0, 2990.5)
[07:03:04] [Server thread/INFO]: [Essential Commands] Loading PlayerData for player with uuid '85096a39-3837-3873-855f-0609cf53b0b7'.
[07:03:04] [Server thread/INFO]: System chat: MoonTester joined the game
[07:03:04] [Server thread/INFO]: [Essential Commands] Loading PlayerProfile for player with uuid '85096a39-3837-3873-855f-0609cf53b0b7'.
[07:03:04] [Server thread/INFO]: Not sending network capabilities to MoonTester as JamLib is not installed
[07:03:04] [Server thread/ERROR]: Some mod tried to create a chunk update packet, without the packet context present! This will cause issues!
[07:03:04] [Server thread/ERROR]: Please report this to mods in the stack-trace below!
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
[07:03:09] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[07:03:09] [RCON Client /127.0.0.1 #10/INFO]: Thread RCON Client /127.0.0.1 shutting down
[07:05:59] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[07:05:59] [RCON Client /127.0.0.1 #11/INFO]: Thread RCON Client /127.0.0.1 shutting down
[07:07:59] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[07:07:59] [RCON Client /127.0.0.1 #12/INFO]: Thread RCON Client /127.0.0.1 shutting down
[07:07:59] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[07:07:59] [RCON Client /127.0.0.1 #13/INFO]: Thread RCON Client /127.0.0.1 shutting down
[07:07:59] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[07:07:59] [RCON Client /127.0.0.1 #14/INFO]: Thread RCON Client /127.0.0.1 shutting down
[07:08:01] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[07:08:01] [RCON Client /127.0.0.1 #15/INFO]: Thread RCON Client /127.0.0.1 shutting down
[07:08:01] [Server thread/INFO]: MoonTester lost connection: Killed
[07:08:01] [Server thread/INFO]: System chat: MoonTester left the game
```
## Status
```
There are 1 of a max of 10 players online: Farmbot
installed datapack: v10
```
## Last stormtalon/error log lines
```
[06:52:38] [main/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[06:52:38] [main/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[06:52:38] [main/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Multi-version packs cannot support minimum version of less than 15, since this will leave versions in range unable to load pack.
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[06:52:45] [Worker-Main-1/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/stairs.mcfunction, ignoring
[06:52:45] [Worker-Main-1/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/slab.mcfunction, ignoring
[06:52:45] [Worker-Main-1/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/click_effects.mcfunction, ignoring
[06:52:45] [Worker-Main-1/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/both.mcfunction, ignoring
[06:52:45] [Worker-Main-1/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/enable/global_sitting.mcfunction, ignoring
[06:52:45] [Worker-Main-1/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/enable/block_sitting.mcfunction, ignoring
[06:52:45] [Worker-Main-1/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/disable/global_sitting.mcfunction, ignoring
[06:52:45] [Worker-Main-1/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/disable/block_sitting.mcfunction, ignoring
[06:53:31] [Server thread/ERROR]: Some mod tried to create a chunk update packet, without the packet context present! This will cause issues!
[06:53:31] [Server thread/ERROR]: Please report this to mods in the stack-trace below!
java.lang.IllegalStateException
[07:02:05] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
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
```
