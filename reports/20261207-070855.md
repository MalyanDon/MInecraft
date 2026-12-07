# Stormtalon server report
time: 2026-12-07 07:05:01 UTC  (12:35 IST)
## Installed Wild v15 (sha1 1febaf6f766619dc248f2be719556b49cedef322)
```
Reloading!Reload failed; keeping old data
```
### log after /reload
```
java.lang.IllegalStateException: Failed to parse wild:kill/cobra from pack file/Wild_Datapack.zip
Caused by: java.lang.IllegalStateException: No key type in MapLike[{"minecraft:entity_type":"beastsmp:cobra"}] missed input: {"m":{"trigger":"minecraft:player_killed_entity","conditions":{"entity":{"minecraft:entity_type":"beastsmp:cobra"}}}}
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
>> Errors in element wild:kill/gorilla:
java.lang.IllegalStateException: Failed to parse wild:kill/gorilla from pack file/Wild_Datapack.zip
Caused by: java.lang.IllegalStateException: No key type in MapLike[{"minecraft:entity_type":"beastsmp:gorilla"}] missed input: {"m":{"trigger":"minecraft:player_killed_entity","conditions":{"entity":{"minecraft:entity_type":"beastsmp:gorilla"}}}}
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
>> Errors in element wild:kill/grizzly:
java.lang.IllegalStateException: Failed to parse wild:kill/grizzly from pack file/Wild_Datapack.zip
Caused by: java.lang.IllegalStateException: No key type in MapLike[{"minecraft:entity_type":"beastsmp:grizzly"}] missed input: {"m":{"trigger":"minecraft:player_killed_entity","conditions":{"entity":{"minecraft:entity_type":"beastsmp:grizzly"}}}}
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
>> Errors in element wild:kill/hippo:
java.lang.IllegalStateException: Failed to parse wild:kill/hippo from pack file/Wild_Datapack.zip
Caused by: java.lang.IllegalStateException: No key type in MapLike[{"minecraft:entity_type":"beastsmp:hippo"}] missed input: {"m":{"trigger":"minecraft:player_killed_entity","conditions":{"entity":{"minecraft:entity_type":"beastsmp:hippo"}}}}
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
>> Errors in element wild:kill/lion:
java.lang.IllegalStateException: Failed to parse wild:kill/lion from pack file/Wild_Datapack.zip
Caused by: java.lang.IllegalStateException: No key type in MapLike[{"minecraft:entity_type":"beastsmp:lion"}] missed input: {"m":{"trigger":"minecraft:player_killed_entity","conditions":{"entity":{"minecraft:entity_type":"beastsmp:lion"}}}}
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
>> Errors in element wild:kill/lioness:
java.lang.IllegalStateException: Failed to parse wild:kill/lioness from pack file/Wild_Datapack.zip
Caused by: java.lang.IllegalStateException: No key type in MapLike[{"minecraft:entity_type":"beastsmp:lioness"}] missed input: {"m":{"trigger":"minecraft:player_killed_entity","conditions":{"entity":{"minecraft:entity_type":"beastsmp:lioness"}}}}
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
>> Errors in element wild:kill/rhino:
java.lang.IllegalStateException: Failed to parse wild:kill/rhino from pack file/Wild_Datapack.zip
Caused by: java.lang.IllegalStateException: No key type in MapLike[{"minecraft:entity_type":"beastsmp:rhino"}] missed input: {"m":{"trigger":"minecraft:player_killed_entity","conditions":{"entity":{"minecraft:entity_type":"beastsmp:rhino"}}}}
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
>> Errors in element wild:kill/scorpion:
java.lang.IllegalStateException: Failed to parse wild:kill/scorpion from pack file/Wild_Datapack.zip
Caused by: java.lang.IllegalStateException: No key type in MapLike[{"minecraft:entity_type":"beastsmp:scorpion"}] missed input: {"m":{"trigger":"minecraft:player_killed_entity","conditions":{"entity":{"minecraft:entity_type":"beastsmp:scorpion"}}}}
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
>> Errors in element wild:kill/tiger:
java.lang.IllegalStateException: Failed to parse wild:kill/tiger from pack file/Wild_Datapack.zip
Caused by: java.lang.IllegalStateException: No key type in MapLike[{"minecraft:entity_type":"beastsmp:tiger"}] missed input: {"m":{"trigger":"minecraft:player_killed_entity","conditions":{"entity":{"minecraft:entity_type":"beastsmp:tiger"}}}}
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
java.util.concurrent.CompletionException: net.minecraft.ReportedException: Registry Loading
	at java.base/java.util.concurrent.CompletableFuture.wrapInCompletionException(CompletableFuture.java:323)
Caused by: net.minecraft.ReportedException: Registry Loading
	at knot//net.minecraft.resources.RegistryDataLoader.logErrors(RegistryDataLoader.java:294)
Caused by: java.lang.IllegalStateException: Failed to load registries due to errors
```
## Commands from requests/commands.txt
(waited 40 s)
> player MoonTester spawn at 3000 150 2990 facing 0 0 in moon:moon in survival
```

```
(waited 5 s)
> function moon:test/qa_wild
```
Running function moon:test/qa_wild
```
(waited 170 s)
> data get storage moon:dbg qa.wild
```
Storage moon:dbg has the following contents: {lion: {item: {id: "minecraft:rabbit_hide", count: 2, components: {"minecraft:item_model": "minecraft:leather", "minecraft:custom_data": {wild: {lion_pelt: 1b}}, "minecraft:lore": [{italic: 0b, color: "gray", text: "Golden fur from the savanna."}], "minecraft:item_name": {color: "gold", text: "Lion Pelt"}}}, credit: 1, alive: 1, is_mod: 0, near_bot: 0, deaths: 0, drops: 2, dmg_x10: 201}, crocodile: {credit: 1, alive: 1, is_mod: 0, near_bot: 1, deaths: 0, drops: 0, dmg_x10: 184}, rhino: {item: {id: "minecraft:bone", count: 1, components: {"minecraft:item_model": "minecraft:goat_horn", "minecraft:custom_data": {wild: {rhino_horn: 1b}}, "minecraft:lore": [{italic: 0b, color: "gray", text: "Tip it on a spear."}], "minecraft:item_name": {color: "white", text: "Rhino Horn"}}}, credit: 0, alive: 1, is_mod: 0, near_bot: 0, deaths: 0, drops: 2, dmg_x10: 0}, hippo: {item: {id: "minecraft:bone", count: 2, components: {"minecraft:item_model": "minecraft:goat_horn", "minecraft:custom_data": {wild: {hippo_tusk: 1b}}, "minecraft:lore": [{italic: 0b, color: "gray", text: "Ivory-white and very heavy."}], "minecraft:item_name": {color: "white", text: "Hippo Tusk"}}}, credit: 0, alive: 1, is_mod: 0, near_bot: 0, deaths: 0, drops: 2, dmg_x10: 20}, tiger: {item: {id: "minecraft:rabbit_hide", count: 1, components: {"minecraft:item_model": "minecraft:leather", "minecraft:custom_data": {wild: {tiger_pelt: 1b}}, "minecraft:lore": [{italic: 0b, color: "gray", text: "Striped fur from the jungle."}], "minecraft:item_name": {color: "gold", text: "Tiger Pelt"}}}, credit: 0, alive: 1, is_mod: 0, near_bot: 0, deaths: 0, drops: 2, dmg_x10: 0}, lioness: {item: {id: "minecraft:bone", count: 1}, credit: 0, alive: 0, is_mod: 0, near_bot: 0, deaths: 0, drops: 1, dmg_x10: 30}, gorilla: {item: {id: "minecraft:rabbit_hide", count: 2, components: {"minecraft:item_model": "minecraft:gray_dye", "minecraft:custom_data": {wild: {silverback_fur: 1b}}, "minecraft:lore": [{italic: 0b, color: "gray", text: "From the jungle's king."}], "minecraft:item_name": {color: "gray", text: "Silverback Fur"}}}, credit: 0, alive: 1, is_mod: 0, near_bot: 0, deaths: 0, drops: 1, dmg_x10: 16}, shark: {item: {id: "minecraft:cod", count: 2, components: {"minecraft:item_name": "Shark Steak"}}, credit: 1, alive: 1, is_mod: 0, near_bot: 1, deaths: 0, drops: 2, dmg_x10: 108}, grizzly: {item: {id: "minecraft:flint", count: 3, components: {"minecraft:item_model": "minecraft:bone", "minecraft:custom_data": {wild: {bear_claw: 1b}}, "minecraft:lore": [{italic: 0b, color: "gray", text: "As long as your hand."}], "minecraft:item_name": {color: "white", text: "Grizzly Claw"}}}, credit: 0, alive: 1, is_mod: 0, near_bot: 0, deaths: 0, drops: 2, dmg_x10: 24}, scorpion: {credit: 0, alive: 0, is_mod: 0, near_bot: 0, deaths: 0, drops: 0, dmg_x10: 0}, cobra: {item: {id: "minecraft:spider_eye", count: 1, components: {"minecraft:item_model": "minecraft:prismarine_shard", "minecraft:custom_data": {wild: {cobra_fang: 1b}}, "minecraft:lore": [{italic: 0b, color: "gray", text: "Still drips venom."}], "minecraft:item_name": {color: "dark_green", text: "Cobra Fang"}}}, credit: 0, alive: 0, is_mod: 0, near_bot: 0, deaths: 0, drops: 1, dmg_x10: 16}, kraken: {item: {id: "minecraft:nautilus_shell", count: 1, components: {"minecraft:lore": [{italic: 0b, color: "gray", text: "Hard as stone, sharp as glass."}], "minecraft:item_name": {color: "dark_purple", text: "Kraken Beak"}, "minecraft:custom_data": {wild: {kraken_beak: 1b}}}}, credit: 1, alive: 1, is_mod: 0, near_bot: 1, deaths: 0, drops: 1, dmg_x10: 84}}
```
> data get storage moon:dbg qa.wild_done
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
[07:05:55] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[07:05:55] [RCON Client /127.0.0.1 #18/INFO]: Thread RCON Client /127.0.0.1 shutting down
[07:05:55] [Server thread/INFO]: MoonTester[local] logged in with entity id 4342 at (3000.5, 150.0, 2990.5)
[07:05:55] [Server thread/INFO]: [Essential Commands] Loading PlayerData for player with uuid '85096a39-3837-3873-855f-0609cf53b0b7'.
[07:05:55] [Server thread/INFO]: System chat: MoonTester joined the game
[07:05:55] [Server thread/INFO]: [Essential Commands] Loading PlayerProfile for player with uuid '85096a39-3837-3873-855f-0609cf53b0b7'.
[07:05:55] [Server thread/INFO]: Not sending network capabilities to MoonTester as JamLib is not installed
[07:05:55] [Server thread/ERROR]: Some mod tried to create a chunk update packet, without the packet context present! This will cause issues!
[07:05:55] [Server thread/ERROR]: Please report this to mods in the stack-trace below!
java.lang.IllegalStateException
	at knot//eu.pb4.polymer.core.impl.PolymerImplUtils.warnMissingContextChunkPacket(PolymerImplUtils.java:283)
	at knot//net.minecraft.network.protocol.game.ClientboundLevelChunkPacketData$BlockEntityInfo.modifyExpressionValue$dah000$polymer-core$changeNbt(ClientboundLevelChunkPacketData.java:1026)
	at knot//net.minecraft.network.protocol.game.ClientboundLevelChunkPacketData$BlockEntityInfo.create(ClientboundLevelChunkPacketData.java:132)
	at knot//net.minecraft.network.protocol.game.ClientboundLevelChunkPacketData.<init>(ClientboundLevelChunkPacketData.java:58)
	at knot//net.minecraft.network.protocol.game.ClientboundLevelChunkWithLightPacket.mixinextras$bridge$newClientboundLevelChunkPacketData$24(ClientboundLevelChunkWithLightPacket.java)
	at knot//net.minecraft.network.protocol.game.ClientboundLevelChunkWithLightPacket.mdf78ca6$antixray$lambda$setChunkPacketInfoArgument$0$1(ClientboundLevelChunkWithLightPacket.java:566)
	at java.base/jdk.internal.vm.ScopedValueContainer.callWithoutScope(ScopedValueContainer.java:162)
	at java.base/jdk.internal.vm.ScopedValueContainer.call(ScopedValueContainer.java:147)
	at java.base/java.lang.ScopedValue$Carrier.call(ScopedValue.java:419)
	at knot//net.minecraft.network.protocol.game.ClientboundLevelChunkWithLightPacket.wrapOperation$zzi000$antixray$setChunkPacketInfoArgument(ClientboundLevelChunkWithLightPacket.java:566)
	at knot//net.minecraft.network.protocol.game.ClientboundLevelChunkWithLightPacket.<init>(ClientboundLevelChunkWithLightPacket.java:31)
	at knot//net.minecraft.server.network.PlayerChunkSender.mixinextras$bridge$newClientboundLevelChunkWithLightPacket$26(PlayerChunkSender.java)
	at knot//net.minecraft.server.network.PlayerChunkSender.mdf78ca6$polymer-core$lambda$addContext$0$1(PlayerChunkSender.java:2526)
	at java.base/jdk.internal.vm.ScopedValueContainer.callWithoutScope(ScopedValueContainer.java:162)
	at java.base/jdk.internal.vm.ScopedValueContainer.call(ScopedValueContainer.java:147)
	at java.base/java.lang.ScopedValue$Carrier.call(ScopedValue.java:419)
	at knot//net.fabricmc.fabric.api.networking.v1.context.PacketContext.supplyWithContext(PacketContext.java:175)
	at knot//net.minecraft.server.network.PlayerChunkSender.wrapOperation$dae000$polymer-core$addContext(PlayerChunkSender.java:2526)
	at knot//net.minecraft.server.network.PlayerChunkSender.wrapOperation$dae000$polymer-core$addContext$mixinextras$bridge$23(PlayerChunkSender.java)
	at knot//net.minecraft.server.network.PlayerChunkSender.sendChunk(PlayerChunkSender.java:87)
	at knot//net.minecraft.server.network.PlayerChunkSender.mixinextras$bridge$sendChunk$24(PlayerChunkSender.java)
	at knot//net.minecraft.server.network.PlayerChunkSender.mdf78ca6$antixray$lambda$setBatchStartPacketArgument$0$0(PlayerChunkSender.java:557)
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
[07:06:00] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[07:06:00] [RCON Client /127.0.0.1 #19/INFO]: Thread RCON Client /127.0.0.1 shutting down
[07:06:10] [Server thread/INFO]: System chat: MoonTester has reached the goal [Great White Shark Hunter]
[07:06:19] [Server thread/INFO]: System chat: MoonTester has completed the challenge [Kraken Hunter]
[07:06:29] [Server thread/INFO]: System chat: MoonTester has made the advancement [Crocodile Hunter]
[07:06:38] [Server thread/INFO]: System chat: MoonTester has made the advancement [Lion Hunter]
[07:08:50] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[07:08:50] [RCON Client /127.0.0.1 #20/INFO]: Thread RCON Client /127.0.0.1 shutting down
[07:08:50] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[07:08:50] [RCON Client /127.0.0.1 #21/INFO]: Thread RCON Client /127.0.0.1 shutting down
[07:08:50] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[07:08:50] [RCON Client /127.0.0.1 #22/INFO]: Thread RCON Client /127.0.0.1 shutting down
[07:08:52] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[07:08:52] [Server thread/INFO]: MoonTester lost connection: Killed
[07:08:52] [RCON Client /127.0.0.1 #23/INFO]: Thread RCON Client /127.0.0.1 shutting down
[07:08:52] [Server thread/INFO]: System chat: MoonTester left the game
```
## Status
```
There are 1 of a max of 10 players online: Farmbot
installed datapack: v10
```
## Last stormtalon/error log lines
```
>> Errors in element wild:kill/gorilla:
java.lang.IllegalStateException: Failed to parse wild:kill/gorilla from pack file/Wild_Datapack.zip
Caused by: java.lang.IllegalStateException: No key type in MapLike[{"minecraft:entity_type":"beastsmp:gorilla"}] missed input: {"m":{"trigger":"minecraft:player_killed_entity","conditions":{"entity":{"minecraft:entity_type":"beastsmp:gorilla"}}}}
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
>> Errors in element wild:kill/grizzly:
java.lang.IllegalStateException: Failed to parse wild:kill/grizzly from pack file/Wild_Datapack.zip
Caused by: java.lang.IllegalStateException: No key type in MapLike[{"minecraft:entity_type":"beastsmp:grizzly"}] missed input: {"m":{"trigger":"minecraft:player_killed_entity","conditions":{"entity":{"minecraft:entity_type":"beastsmp:grizzly"}}}}
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
>> Errors in element wild:kill/hippo:
java.lang.IllegalStateException: Failed to parse wild:kill/hippo from pack file/Wild_Datapack.zip
Caused by: java.lang.IllegalStateException: No key type in MapLike[{"minecraft:entity_type":"beastsmp:hippo"}] missed input: {"m":{"trigger":"minecraft:player_killed_entity","conditions":{"entity":{"minecraft:entity_type":"beastsmp:hippo"}}}}
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
>> Errors in element wild:kill/lion:
java.lang.IllegalStateException: Failed to parse wild:kill/lion from pack file/Wild_Datapack.zip
Caused by: java.lang.IllegalStateException: No key type in MapLike[{"minecraft:entity_type":"beastsmp:lion"}] missed input: {"m":{"trigger":"minecraft:player_killed_entity","conditions":{"entity":{"minecraft:entity_type":"beastsmp:lion"}}}}
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
>> Errors in element wild:kill/lioness:
java.lang.IllegalStateException: Failed to parse wild:kill/lioness from pack file/Wild_Datapack.zip
Caused by: java.lang.IllegalStateException: No key type in MapLike[{"minecraft:entity_type":"beastsmp:lioness"}] missed input: {"m":{"trigger":"minecraft:player_killed_entity","conditions":{"entity":{"minecraft:entity_type":"beastsmp:lioness"}}}}
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
>> Errors in element wild:kill/rhino:
java.lang.IllegalStateException: Failed to parse wild:kill/rhino from pack file/Wild_Datapack.zip
Caused by: java.lang.IllegalStateException: No key type in MapLike[{"minecraft:entity_type":"beastsmp:rhino"}] missed input: {"m":{"trigger":"minecraft:player_killed_entity","conditions":{"entity":{"minecraft:entity_type":"beastsmp:rhino"}}}}
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
>> Errors in element wild:kill/scorpion:
java.lang.IllegalStateException: Failed to parse wild:kill/scorpion from pack file/Wild_Datapack.zip
Caused by: java.lang.IllegalStateException: No key type in MapLike[{"minecraft:entity_type":"beastsmp:scorpion"}] missed input: {"m":{"trigger":"minecraft:player_killed_entity","conditions":{"entity":{"minecraft:entity_type":"beastsmp:scorpion"}}}}
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
>> Errors in element wild:kill/tiger:
java.lang.IllegalStateException: Failed to parse wild:kill/tiger from pack file/Wild_Datapack.zip
Caused by: java.lang.IllegalStateException: No key type in MapLike[{"minecraft:entity_type":"beastsmp:tiger"}] missed input: {"m":{"trigger":"minecraft:player_killed_entity","conditions":{"entity":{"minecraft:entity_type":"beastsmp:tiger"}}}}
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
java.util.concurrent.CompletionException: net.minecraft.ReportedException: Registry Loading
	at java.base/java.util.concurrent.CompletableFuture.wrapInCompletionException(CompletableFuture.java:323)
Caused by: net.minecraft.ReportedException: Registry Loading
	at knot//net.minecraft.resources.RegistryDataLoader.logErrors(RegistryDataLoader.java:294)
Caused by: java.lang.IllegalStateException: Failed to load registries due to errors
[07:05:55] [Server thread/ERROR]: Some mod tried to create a chunk update packet, without the packet context present! This will cause issues!
[07:05:55] [Server thread/ERROR]: Please report this to mods in the stack-trace below!
java.lang.IllegalStateException
```
