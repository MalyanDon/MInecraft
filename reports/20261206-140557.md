# Stormtalon server report
time: 2026-12-06 14:04:01 UTC  (19:34 IST)
## Installed Moon v48 (sha1 d795116db81808eafaa8bfa473cf60043507aca3), previous one backed up as Moon_Datapack-20261206-140405.zip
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
[14:04:05] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[14:04:05] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[14:04:05] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Multi-version packs cannot support minimum version of less than 15, since this will leave versions in range unable to load pack.
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
```
## Installed Wild v10 (sha1 7584b2415784290f0bd2a98e12feefe4397d414e)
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
[14:04:23] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[14:04:23] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[14:04:23] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Multi-version packs cannot support minimum version of less than 15, since this will leave versions in range unable to load pack.
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
```
## Blueprints rebuilt from designs/
```
Blueprints: 38 design(s)
  [725791] Carpet Duper: 21x10x40, 2492 blocks, 1843 ghosts  (Carpet_Duper.litematic)
  [473913] Concrete Converter: 14x29x22, 456 blocks, 332 ghosts  (Concrete_Converter.litematic)
  [12225] Concrete Converter Compact 90k: 6x8x8, 194 blocks, 140 ghosts  (Concrete_Converter_Compact_90k.litematic)
  [611850] Digital Clock Giant: 47x19x31, 5548 blocks, 4188 ghosts  (Digital_Clock_Giant.litematic)
  [336705] Dorm Room Interior: 15x6x8, 473 blocks, 119 ghosts  (Dorm_Room_Interior.litematic)
  [381753] Enderman XP Farm: 39x52x39, 3453 blocks, 2020 ghosts  (Enderman_XP_Farm.litematic)
  [862445] Example House: 9x6x6, 163 blocks, 66 ghosts  (Example_House.litematic)
  [279250] Gold Farm Overworld Part: 18x61x17, 1440 blocks, 1295 ghosts  (Gold_Farm_Overworld_Part.litematic)
  [495885] Gold Farm Simple: 25x128x27, 3681 blocks, 956 ghosts  (Gold_Farm_Simple.litematic)
  [653288] Gunpowder Farm: 31x16x32, 1852 blocks, 1335 ghosts  (Gunpowder_Farm.litematic)
  [604113] Highway Section: 19x3x18, 725 blocks, 117 ghosts  (Highway_Section.litematic)
  [222613] Hoglin Farm: 26x128x23, 1079 blocks, 707 ghosts  (Hoglin_Farm.litematic)
  [218188] Iron Farm Portal: 29x42x35, 1927 blocks, 961 ghosts  (Iron_Farm_Portal.litematic)
  [741675] Iron Farm Simple: 21x11x8, 272 blocks, 236 ghosts  (Iron_Farm_Simple.litematic)
  [506771] Magma Cube Farm Overworld: 23x17x14, 1614 blocks, 1121 ghosts  (Magma_Cube_Farm_Overworld.litematic)
  [539762] Medieval House: 39x22x39, 6691 blocks, 4413 ghosts  (Medieval_House.schem)
  [274839] Minecart Loader: 4x3x4, 25 blocks, 21 ghosts  (Minecart_Loader.litematic)
  [660738] Mob Farm Tower: 35x37x35, 3939 blocks, 2725 ghosts  (Mob_Farm_Tower.litematic)
  [62200] Moon Rocket: 7x17x6, 166 blocks, 133 ghosts  (Moon_Rocket.nbt)
  [570479] Office Building: 15x26x37, 6097 blocks, 1915 ghosts  (Office_Building.litematic)
  [213976] Railway 128 Blocks: 128x2x7, 1360 blocks, 784 ghosts  (Railway_128_Blocks.litematic)
  [665587] Redstone 16bit Adder DD16bCCA: 14x26x32, 2894 blocks, 2269 ghosts  (Redstone_16bit_Adder_DD16bCCA.schem)
  [327038] Redstone Clock 1: 10x8x8, 249 blocks, 201 ghosts  (Redstone_Clock_1.litematic)
  [125823] Redstone Clock 2: 10x8x9, 300 blocks, 235 ghosts  (Redstone_Clock_2.litematic)
  [378399] Redstone Clock 3: 9x8x9, 295 blocks, 230 ghosts  (Redstone_Clock_3.litematic)
  [573084] Redstone Clock 4: 9x8x8, 293 blocks, 227 ghosts  (Redstone_Clock_4.litematic)
  [189454] Sand Duper: 9x8x6, 145 blocks, 54 ghosts  (Sand_Duper.litematic)
  [207283] Sand Duper Compact: 9x6x9, 223 blocks, 194 ghosts  (Sand_Duper_Compact.litematic)
  [577001] Trading Hall: 24x6x10, 285 blocks, 228 ghosts  (Trading_Hall.litematic)
  [76436] Trading Hall Zombie Discounts: 24x8x10, 345 blocks, 278 ghosts  (Trading_Hall_Zombie_Discounts.litematic)
  [260605] Train Car: 6x6x7, 141 blocks, 91 ghosts  (Train_Car.litematic)
  [375442] Tree Farm Compact: 18x20x13, 756 blocks, 572 ghosts  (Tree_Farm_Compact.litematic)
  [730906] Tree Farm Versatile: 16x52x13, 1170 blocks, 542 ghosts  (Tree_Farm_Versatile.litematic)
  [161152] Villager Breeder: 13x10x23, 557 blocks, 557 ghosts  (Villager_Breeder.litematic)
  [296677] Villager Crop Farm: 25x8x11, 766 blocks, 766 ghosts  (Villager_Crop_Farm.litematic)
  [197079] Witch Farm: 19x14x13, 652 blocks, 508 ghosts  (Witch_Farm.litematic)
  [252104] Wither Skeleton Farm Nether: 31x23x48, 9267 blocks, 5224 ghosts  (Wither_Skeleton_Farm_Nether.litematic)
  [435498] Wither Skeleton Farm Overworld: 18x31x21, 902 blocks, 818 ghosts  (Wither_Skeleton_Farm_Overworld.litematic)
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
### log after /reload
```
[14:04:48] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[14:04:48] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[14:04:48] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Multi-version packs cannot support minimum version of less than 15, since this will leave versions in range unable to load pack.
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[14:04:50] [Worker-Main-6/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/stairs.mcfunction, ignoring
[14:04:50] [Worker-Main-6/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/slab.mcfunction, ignoring
[14:04:50] [Worker-Main-6/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/click_effects.mcfunction, ignoring
[14:04:50] [Worker-Main-6/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/both.mcfunction, ignoring
[14:04:50] [Worker-Main-6/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/enable/global_sitting.mcfunction, ignoring
[14:04:50] [Worker-Main-6/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/enable/block_sitting.mcfunction, ignoring
[14:04:50] [Worker-Main-6/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/disable/global_sitting.mcfunction, ignoring
[14:04:50] [Worker-Main-6/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/disable/block_sitting.mcfunction, ignoring
```
## Commands from requests/commands.txt
(waited 15 s)
> list
```
There are 2 of a max of 10 players online: [AFK] Farmbot, Shini
```
> player MoonTester spawn at 3000 150 3000 facing 0 0 in moon:moon in survival
```

```
(waited 5 s)
> function moon:test/qa_croc
```
Running function moon:test/qa_croc
```
(waited 25 s)
> data get storage moon:dbg qa.croc
```
Storage moon:dbg has the following contents: {bot_deaths: 0, hp_start: 50.0f, hitboxes: 1, done: 1b, hits: 17, hitboxes_left: 0, hp_now: 44.0f, killed: 1b}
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
[14:05:22] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[14:05:22] [RCON Client /127.0.0.1 #37/INFO]: Thread RCON Client /127.0.0.1 shutting down
[14:05:22] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[14:05:22] [RCON Client /127.0.0.1 #38/INFO]: Thread RCON Client /127.0.0.1 shutting down
[14:05:22] [Server thread/INFO]: MoonTester[local] logged in with entity id 13034 at (3000.5, 150.0, 3000.5)
[14:05:22] [Server thread/INFO]: [Essential Commands] Loading PlayerData for player with uuid '85096a39-3837-3873-855f-0609cf53b0b7'.
[14:05:22] [Server thread/INFO]: System chat: MoonTester joined the game
[14:05:22] [Server thread/INFO]: [Essential Commands] Loading PlayerProfile for player with uuid '85096a39-3837-3873-855f-0609cf53b0b7'.
[14:05:22] [Server thread/INFO]: Not sending network capabilities to MoonTester as JamLib is not installed
[14:05:22] [Server thread/ERROR]: Some mod tried to create a chunk update packet, without the packet context present! This will cause issues!
[14:05:22] [Server thread/ERROR]: Please report this to mods in the stack-trace below!
java.lang.IllegalStateException
	at knot//eu.pb4.polymer.core.impl.PolymerImplUtils.warnMissingContextChunkPacket(PolymerImplUtils.java:283)
	at knot//net.minecraft.network.protocol.game.ClientboundLevelChunkPacketData$BlockEntityInfo.modifyExpressionValue$dab000$polymer-core$changeNbt(ClientboundLevelChunkPacketData.java:1026)
	at knot//net.minecraft.network.protocol.game.ClientboundLevelChunkPacketData$BlockEntityInfo.create(ClientboundLevelChunkPacketData.java:132)
	at knot//net.minecraft.network.protocol.game.ClientboundLevelChunkPacketData.<init>(ClientboundLevelChunkPacketData.java:58)
	at knot//net.minecraft.network.protocol.game.ClientboundLevelChunkWithLightPacket.mixinextras$bridge$newClientboundLevelChunkPacketData$24(ClientboundLevelChunkWithLightPacket.java)
	at knot//net.minecraft.network.protocol.game.ClientboundLevelChunkWithLightPacket.mdfd957a$antixray$lambda$setChunkPacketInfoArgument$0$1(ClientboundLevelChunkWithLightPacket.java:566)
	at java.base/jdk.internal.vm.ScopedValueContainer.callWithoutScope(ScopedValueContainer.java:162)
	at java.base/jdk.internal.vm.ScopedValueContainer.call(ScopedValueContainer.java:147)
	at java.base/java.lang.ScopedValue$Carrier.call(ScopedValue.java:419)
	at knot//net.minecraft.network.protocol.game.ClientboundLevelChunkWithLightPacket.wrapOperation$zzi000$antixray$setChunkPacketInfoArgument(ClientboundLevelChunkWithLightPacket.java:566)
	at knot//net.minecraft.network.protocol.game.ClientboundLevelChunkWithLightPacket.<init>(ClientboundLevelChunkWithLightPacket.java:31)
	at knot//net.minecraft.server.network.PlayerChunkSender.mixinextras$bridge$newClientboundLevelChunkWithLightPacket$26(PlayerChunkSender.java)
	at knot//net.minecraft.server.network.PlayerChunkSender.mdfd957a$polymer-core$lambda$addContext$0$1(PlayerChunkSender.java:2526)
	at java.base/jdk.internal.vm.ScopedValueContainer.callWithoutScope(ScopedValueContainer.java:162)
	at java.base/jdk.internal.vm.ScopedValueContainer.call(ScopedValueContainer.java:147)
	at java.base/java.lang.ScopedValue$Carrier.call(ScopedValue.java:419)
	at knot//net.fabricmc.fabric.api.networking.v1.context.PacketContext.supplyWithContext(PacketContext.java:175)
	at knot//net.minecraft.server.network.PlayerChunkSender.wrapOperation$cpo000$polymer-core$addContext(PlayerChunkSender.java:2526)
	at knot//net.minecraft.server.network.PlayerChunkSender.wrapOperation$cpo000$polymer-core$addContext$mixinextras$bridge$23(PlayerChunkSender.java)
	at knot//net.minecraft.server.network.PlayerChunkSender.sendChunk(PlayerChunkSender.java:87)
	at knot//net.minecraft.server.network.PlayerChunkSender.mixinextras$bridge$sendChunk$24(PlayerChunkSender.java)
	at knot//net.minecraft.server.network.PlayerChunkSender.mdfd957a$antixray$lambda$setBatchStartPacketArgument$0$0(PlayerChunkSender.java:557)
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
[14:05:27] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[14:05:27] [RCON Client /127.0.0.1 #39/INFO]: Thread RCON Client /127.0.0.1 shutting down
[14:05:31] [Server thread/INFO]: Player Shini standing on air - force-sending blocks below
[14:05:32] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
Interaction['Interaction'/13288, l='ServerLevel[world]', x=5021.27, y=295.90, z=5025.50]: Failed to decode value '{player:[I;-2062980551,943143027,-2057370103,-816598857]}' from field 'attack': No key timestamp in MapLike[{player:[I;-2062980551,943143027,-2057370103,-816598857]}]
[14:05:32] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
Interaction['Interaction'/13288, l='ServerLevel[world]', x=5021.27, y=295.90, z=5025.50]: Failed to decode value '{timestamp:1L}' from field 'attack': No key player in MapLike[{timestamp:1L}]
[14:05:33] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
Interaction['Interaction'/13288, l='ServerLevel[world]', x=5021.27, y=295.90, z=5025.50]: Failed to decode value '{player:[I;-2062980551,943143027,-2057370103,-816598857]}' from field 'attack': No key timestamp in MapLike[{player:[I;-2062980551,943143027,-2057370103,-816598857]}]
[14:05:33] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
Interaction['Interaction'/13288, l='ServerLevel[world]', x=5021.27, y=295.90, z=5025.50]: Failed to decode value '{timestamp:1L}' from field 'attack': No key player in MapLike[{timestamp:1L}]
[14:05:33] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
Interaction['Interaction'/13288, l='ServerLevel[world]', x=5019.97, y=295.90, z=5025.50]: Failed to decode value '{player:[I;-2062980551,943143027,-2057370103,-816598857]}' from field 'attack': No key timestamp in MapLike[{player:[I;-2062980551,943143027,-2057370103,-816598857]}]
[14:05:33] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
Interaction['Interaction'/13288, l='ServerLevel[world]', x=5019.97, y=295.90, z=5025.50]: Failed to decode value '{timestamp:1L}' from field 'attack': No key player in MapLike[{timestamp:1L}]
[14:05:33] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
Interaction['Interaction'/13288, l='ServerLevel[world]', x=5019.97, y=295.90, z=5025.50]: Failed to decode value '{player:[I;-2062980551,943143027,-2057370103,-816598857]}' from field 'attack': No key timestamp in MapLike[{player:[I;-2062980551,943143027,-2057370103,-816598857]}]
[14:05:33] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
Interaction['Interaction'/13288, l='ServerLevel[world]', x=5019.97, y=295.90, z=5025.50]: Failed to decode value '{timestamp:1L}' from field 'attack': No key player in MapLike[{timestamp:1L}]
[14:05:34] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
Interaction['Interaction'/13288, l='ServerLevel[world]', x=5019.97, y=295.90, z=5025.50]: Failed to decode value '{player:[I;-2062980551,943143027,-2057370103,-816598857]}' from field 'attack': No key timestamp in MapLike[{player:[I;-2062980551,943143027,-2057370103,-816598857]}]
[14:05:34] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
Interaction['Interaction'/13288, l='ServerLevel[world]', x=5019.97, y=295.90, z=5025.50]: Failed to decode value '{timestamp:1L}' from field 'attack': No key player in MapLike[{timestamp:1L}]
[14:05:34] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
Interaction['Interaction'/13288, l='ServerLevel[world]', x=5019.97, y=295.90, z=5025.50]: Failed to decode value '{player:[I;-2062980551,943143027,-2057370103,-816598857]}' from field 'attack': No key timestamp in MapLike[{player:[I;-2062980551,943143027,-2057370103,-816598857]}]
[14:05:34] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
Interaction['Interaction'/13288, l='ServerLevel[world]', x=5019.97, y=295.90, z=5025.50]: Failed to decode value '{timestamp:1L}' from field 'attack': No key player in MapLike[{timestamp:1L}]
[14:05:35] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
Interaction['Interaction'/13288, l='ServerLevel[world]', x=5019.97, y=295.90, z=5025.50]: Failed to decode value '{player:[I;-2062980551,943143027,-2057370103,-816598857]}' from field 'attack': No key timestamp in MapLike[{player:[I;-2062980551,943143027,-2057370103,-816598857]}]
[14:05:35] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
Interaction['Interaction'/13288, l='ServerLevel[world]', x=5019.97, y=295.90, z=5025.50]: Failed to decode value '{timestamp:1L}' from field 'attack': No key player in MapLike[{timestamp:1L}]
[14:05:35] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
Interaction['Interaction'/13288, l='ServerLevel[world]', x=5019.97, y=295.90, z=5025.50]: Failed to decode value '{player:[I;-2062980551,943143027,-2057370103,-816598857]}' from field 'attack': No key timestamp in MapLike[{player:[I;-2062980551,943143027,-2057370103,-816598857]}]
[14:05:35] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
Interaction['Interaction'/13288, l='ServerLevel[world]', x=5019.97, y=295.90, z=5025.50]: Failed to decode value '{timestamp:1L}' from field 'attack': No key player in MapLike[{timestamp:1L}]
[14:05:36] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
Interaction['Interaction'/13288, l='ServerLevel[world]', x=5018.67, y=295.81, z=5025.50]: Failed to decode value '{player:[I;-2062980551,943143027,-2057370103,-816598857]}' from field 'attack': No key timestamp in MapLike[{player:[I;-2062980551,943143027,-2057370103,-816598857]}]
[14:05:36] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
Interaction['Interaction'/13288, l='ServerLevel[world]', x=5018.67, y=295.81, z=5025.50]: Failed to decode value '{timestamp:1L}' from field 'attack': No key player in MapLike[{timestamp:1L}]
[14:05:36] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
Interaction['Interaction'/13288, l='ServerLevel[world]', x=5018.53, y=290.56, z=5025.50]: Failed to decode value '{player:[I;-2062980551,943143027,-2057370103,-816598857]}' from field 'attack': No key timestamp in MapLike[{player:[I;-2062980551,943143027,-2057370103,-816598857]}]
[14:05:36] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
Interaction['Interaction'/13288, l='ServerLevel[world]', x=5018.53, y=290.56, z=5025.50]: Failed to decode value '{timestamp:1L}' from field 'attack': No key player in MapLike[{timestamp:1L}]
[14:05:52] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[14:05:52] [RCON Client /127.0.0.1 #40/INFO]: Thread RCON Client /127.0.0.1 shutting down
[14:05:52] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[14:05:52] [RCON Client /127.0.0.1 #41/INFO]: Thread RCON Client /127.0.0.1 shutting down
[14:05:54] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[14:05:54] [Server thread/INFO]: MoonTester lost connection: Killed
[14:05:54] [Server thread/INFO]: System chat: MoonTester left the game
[14:05:54] [RCON Client /127.0.0.1 #42/INFO]: Thread RCON Client /127.0.0.1 shutting down
[14:05:55] [Server thread/INFO]: Player Shini standing on air - force-sending blocks below
```
## Status
```
There are 2 of a max of 10 players online: [AFK] Farmbot, Shini
installed datapack: v9
```
## Last stormtalon/error log lines
```
[14:04:48] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[14:04:48] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[14:04:48] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Multi-version packs cannot support minimum version of less than 15, since this will leave versions in range unable to load pack.
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[14:04:50] [Worker-Main-6/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/stairs.mcfunction, ignoring
[14:04:50] [Worker-Main-6/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/slab.mcfunction, ignoring
[14:04:50] [Worker-Main-6/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/click_effects.mcfunction, ignoring
[14:04:50] [Worker-Main-6/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/both.mcfunction, ignoring
[14:04:50] [Worker-Main-6/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/enable/global_sitting.mcfunction, ignoring
[14:04:50] [Worker-Main-6/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/enable/block_sitting.mcfunction, ignoring
[14:04:50] [Worker-Main-6/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/disable/global_sitting.mcfunction, ignoring
[14:04:50] [Worker-Main-6/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/disable/block_sitting.mcfunction, ignoring
[14:05:22] [Server thread/ERROR]: Some mod tried to create a chunk update packet, without the packet context present! This will cause issues!
[14:05:22] [Server thread/ERROR]: Please report this to mods in the stack-trace below!
java.lang.IllegalStateException
[14:05:32] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
[14:05:32] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
[14:05:33] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
[14:05:33] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
[14:05:33] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
[14:05:33] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
[14:05:33] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
[14:05:33] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
[14:05:34] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
[14:05:34] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
[14:05:34] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
[14:05:34] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
[14:05:35] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
[14:05:35] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
[14:05:35] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
[14:05:35] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
[14:05:36] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
[14:05:36] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
[14:05:36] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
[14:05:36] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
```
