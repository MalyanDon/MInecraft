# Stormtalon server report
time: 2026-12-09 09:47:01 UTC  (15:17 IST)
## Installed Wild v19 (sha1 f460fe88ce12c91b5cadd24f1f68dc16415ed5c4)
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
[09:47:05] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[09:47:05] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[09:47:05] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Multi-version packs cannot support minimum version of less than 15, since this will leave versions in range unable to load pack.
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[09:47:22] [Server thread/WARN]: Ignored advancement 'wild:recipes' in progress file ./world/players/advancements/f900d864-ed4f-4003-99b0-6f23a14f266b.json - it doesn't exist anymore?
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
> function moon:test/qa_items
```
Running function moon:test/qa_items
```
(waited 3 s)
> data get storage moon:dbg qa.items
```
Storage moon:dbg has the following contents: {r: {grilled_croc_tail_smoking: 1, scale_chestplate: 1, grizzly_helmet: 1, seared_shark_steak_smelting: 1, pride_chestplate: 1, pride_boots: 1, venom_fang: 1, hide_to_leather: 1, stalker_helmet: 1, stalker_boots: 1, grizzly_leggings: 1, savanna_steak_smelting: 1, grizzly_claws: 1, tusk_maul: 1, scale_leggings: 1, savanna_steak_campfire_cooking: 1, roast_bear_haunch_smoking: 1, ironhide_helmet: 1, horn_spear: 1, grilled_croc_tail_smelting: 1, grizzly_boots: 1, roast_bear_haunch_campfire_cooking: 1, stalker_chestplate: 1, shark_sword: 1, roast_bear_haunch_smelting: 1, ink_night_vision: 1, shark_fin_soup: 1, seared_shark_steak_smoking: 1, scale_boots: 1, ironhide_boots: 1, ironhide_leggings: 1, seared_shark_steak_campfire_cooking: 1, scale_helmet: 1, savanna_steak_smoking: 1, grilled_croc_tail_campfire_cooking: 1, ironhide_chestplate: 1, calamari_smoking: 1, calamari_smelting: 1, chitin_shield: 1, abyssal_trident: 1, grizzly_chestplate: 1, pride_helmet: 1, pride_leggings: 1, ink_to_dye: 1, stinger_arrows: 1, stalker_leggings: 1, calamari_campfire_cooking: 1}, first: {crocodile: "beastsmp:croc_scale", lion: "beastsmp:lion_pelt", rhino: "beastsmp:thick_hide", hippo: "beastsmp:thick_hide", tiger: "beastsmp:tiger_pelt", gorilla: "beastsmp:silverback_fur", shark: "beastsmp:shark_tooth", grizzly: "beastsmp:bear_hide", scorpion: "beastsmp:scorpion_stinger", cobra: "beastsmp:cobra_fang", kraken: "beastsmp:kraken_beak"}, loot: {crocodile: 2, lion: 2, rhino: 3, hippo: 3, tiger: 2, gorilla: 1, shark: 2, grizzly: 3, scorpion: 2, cobra: 3, kraken: 3}}
```
> data get storage moon:dbg qa.items_done
```
Storage moon:dbg has the following contents: 1b
```
> function moon:test/qa_wild
```
Running function moon:test/qa_wild
```
(waited 170 s)
> data get storage moon:dbg qa.wild
```
Storage moon:dbg has the following contents: {lion: {item: {id: "beastsmp:lion_pelt", count: 2}, credit: 1, alive: 1, is_mod: 1, near_bot: 1, deaths: 0, drops: 2, dmg_x10: 194}, crocodile: {item: {id: "beastsmp:croc_scale", count: 3}, credit: 1, alive: 1, is_mod: 1, near_bot: 1, deaths: 0, drops: 2, dmg_x10: 248}, rhino: {item: {id: "beastsmp:thick_hide", count: 1}, credit: 1, alive: 1, is_mod: 1, near_bot: 1, deaths: 0, drops: 3, dmg_x10: 120}, hippo: {item: {id: "beastsmp:thick_hide", count: 2}, credit: 1, alive: 1, is_mod: 1, near_bot: 1, deaths: 0, drops: 2, dmg_x10: 200}, tiger: {item: {id: "beastsmp:raw_savanna_meat", count: 3}, credit: 1, alive: 1, is_mod: 1, near_bot: 1, deaths: 0, drops: 1, dmg_x10: 252}, lioness: {item: {id: "beastsmp:lion_pelt", count: 1}, credit: 1, alive: 1, is_mod: 1, near_bot: 0, deaths: 0, drops: 2, dmg_x10: 141}, gorilla: {item: {id: "beastsmp:silverback_fur", count: 2}, credit: 1, alive: 1, is_mod: 1, near_bot: 0, deaths: 0, drops: 1, dmg_x10: 0}, shark: {item: {id: "beastsmp:shark_tooth", count: 4}, credit: 1, alive: 1, is_mod: 1, near_bot: 1, deaths: 0, drops: 3, dmg_x10: 144}, grizzly: {item: {id: "beastsmp:bear_hide", count: 1}, credit: 1, alive: 1, is_mod: 1, near_bot: 1, deaths: 0, drops: 3, dmg_x10: 240}, scorpion: {item: {id: "beastsmp:scorpion_stinger", count: 1}, credit: 1, alive: 1, is_mod: 1, near_bot: 0, deaths: 0, drops: 2, dmg_x10: 164}, cobra: {item: {id: "beastsmp:cobra_fang", count: 2}, credit: 1, alive: 1, is_mod: 1, near_bot: 1, deaths: 0, drops: 2, dmg_x10: 112}, kraken: {item: {id: "beastsmp:kraken_beak", count: 1}, credit: 1, alive: 1, is_mod: 1, near_bot: 1, deaths: 0, drops: 3, dmg_x10: 170}}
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
[09:48:03] [RCON Client /127.0.0.1 #21/INFO]: Thread RCON Client /127.0.0.1 shutting down
[09:48:03] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[09:48:03] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[09:48:03] [RCON Client /127.0.0.1 #22/INFO]: Thread RCON Client /127.0.0.1 shutting down
[09:48:03] [Server thread/WARN]: Ignored advancement 'wild:recipes' in progress file ./world/players/advancements/85096a39-3837-3873-855f-0609cf53b0b7.json - it doesn't exist anymore?
[09:48:03] [Server thread/INFO]: MoonTester[local] logged in with entity id 1683 at (3000.5, 150.0, 2990.5)
[09:48:03] [Server thread/INFO]: [Essential Commands] Loading PlayerData for player with uuid '85096a39-3837-3873-855f-0609cf53b0b7'.
[09:48:03] [Server thread/INFO]: System chat: MoonTester joined the game
[09:48:03] [Server thread/INFO]: [Essential Commands] Loading PlayerProfile for player with uuid '85096a39-3837-3873-855f-0609cf53b0b7'.
[09:48:03] [Server thread/INFO]: Not sending network capabilities to MoonTester as JamLib is not installed
[09:48:03] [Server thread/ERROR]: Tried to load unrecognized recipe: ResourceKey[minecraft:recipe / wild:shark_tooth_sword] removed now.
[09:48:03] [Server thread/ERROR]: Tried to load unrecognized recipe: ResourceKey[minecraft:recipe / wild:horn_spear] removed now.
[09:48:03] [Server thread/ERROR]: Tried to load unrecognized recipe: ResourceKey[minecraft:recipe / wild:croc_boots] removed now.
[09:48:03] [Server thread/ERROR]: Tried to load unrecognized recipe: ResourceKey[minecraft:recipe / wild:shark_tooth_sword] removed now.
[09:48:03] [Server thread/ERROR]: Tried to load unrecognized recipe: ResourceKey[minecraft:recipe / wild:horn_spear] removed now.
[09:48:03] [Server thread/ERROR]: Tried to load unrecognized recipe: ResourceKey[minecraft:recipe / wild:croc_boots] removed now.
[09:48:03] [Server thread/ERROR]: Some mod tried to create a chunk update packet, without the packet context present! This will cause issues!
[09:48:03] [Server thread/ERROR]: Please report this to mods in the stack-trace below!
java.lang.IllegalStateException
	at knot//eu.pb4.polymer.core.impl.PolymerImplUtils.warnMissingContextChunkPacket(PolymerImplUtils.java:283)
	at knot//net.minecraft.network.protocol.game.ClientboundLevelChunkPacketData$BlockEntityInfo.modifyExpressionValue$dah000$polymer-core$changeNbt(ClientboundLevelChunkPacketData.java:1026)
	at knot//net.minecraft.network.protocol.game.ClientboundLevelChunkPacketData$BlockEntityInfo.create(ClientboundLevelChunkPacketData.java:132)
	at knot//net.minecraft.network.protocol.game.ClientboundLevelChunkPacketData.<init>(ClientboundLevelChunkPacketData.java:58)
	at knot//net.minecraft.network.protocol.game.ClientboundLevelChunkWithLightPacket.mixinextras$bridge$newClientboundLevelChunkPacketData$24(ClientboundLevelChunkWithLightPacket.java)
	at knot//net.minecraft.network.protocol.game.ClientboundLevelChunkWithLightPacket.md57b6bf$antixray$lambda$setChunkPacketInfoArgument$0$1(ClientboundLevelChunkWithLightPacket.java:566)
	at java.base/jdk.internal.vm.ScopedValueContainer.callWithoutScope(ScopedValueContainer.java:162)
	at java.base/jdk.internal.vm.ScopedValueContainer.call(ScopedValueContainer.java:147)
	at java.base/java.lang.ScopedValue$Carrier.call(ScopedValue.java:419)
	at knot//net.minecraft.network.protocol.game.ClientboundLevelChunkWithLightPacket.wrapOperation$zzi000$antixray$setChunkPacketInfoArgument(ClientboundLevelChunkWithLightPacket.java:566)
	at knot//net.minecraft.network.protocol.game.ClientboundLevelChunkWithLightPacket.<init>(ClientboundLevelChunkWithLightPacket.java:31)
	at knot//net.minecraft.server.network.PlayerChunkSender.mixinextras$bridge$newClientboundLevelChunkWithLightPacket$26(PlayerChunkSender.java)
	at knot//net.minecraft.server.network.PlayerChunkSender.md57b6bf$polymer-core$lambda$addContext$0$1(PlayerChunkSender.java:2526)
	at java.base/jdk.internal.vm.ScopedValueContainer.callWithoutScope(ScopedValueContainer.java:162)
	at java.base/jdk.internal.vm.ScopedValueContainer.call(ScopedValueContainer.java:147)
	at java.base/java.lang.ScopedValue$Carrier.call(ScopedValue.java:419)
	at knot//net.fabricmc.fabric.api.networking.v1.context.PacketContext.supplyWithContext(PacketContext.java:175)
	at knot//net.minecraft.server.network.PlayerChunkSender.wrapOperation$dae000$polymer-core$addContext(PlayerChunkSender.java:2526)
	at knot//net.minecraft.server.network.PlayerChunkSender.wrapOperation$dae000$polymer-core$addContext$mixinextras$bridge$23(PlayerChunkSender.java)
	at knot//net.minecraft.server.network.PlayerChunkSender.sendChunk(PlayerChunkSender.java:87)
	at knot//net.minecraft.server.network.PlayerChunkSender.mixinextras$bridge$sendChunk$24(PlayerChunkSender.java)
	at knot//net.minecraft.server.network.PlayerChunkSender.md57b6bf$antixray$lambda$setBatchStartPacketArgument$0$0(PlayerChunkSender.java:557)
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
[09:48:08] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[09:48:08] [RCON Client /127.0.0.1 #23/INFO]: Thread RCON Client /127.0.0.1 shutting down
[09:48:11] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[09:48:11] [RCON Client /127.0.0.1 #24/INFO]: Thread RCON Client /127.0.0.1 shutting down
[09:48:11] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[09:48:11] [RCON Client /127.0.0.1 #25/INFO]: Thread RCON Client /127.0.0.1 shutting down
[09:48:11] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[09:48:11] [RCON Client /127.0.0.1 #26/INFO]: Thread RCON Client /127.0.0.1 shutting down
[09:48:21] [Server thread/INFO]: System chat: MoonTester has reached the goal [Great White Shark Hunter]
[09:48:30] [Server thread/INFO]: System chat: MoonTester has completed the challenge [Kraken Hunter]
[09:48:40] [Server thread/INFO]: System chat: MoonTester has made the advancement [Crocodile Hunter]
[09:48:49] [Server thread/INFO]: System chat: MoonTester has made the advancement [Lion Hunter]
[09:48:59] [Server thread/INFO]: System chat: MoonTester has made the advancement [Lioness Hunter]
[09:49:08] [Server thread/INFO]: System chat: MoonTester has reached the goal [Tiger Hunter]
[09:49:18] [Server thread/INFO]: System chat: MoonTester has made the advancement [Hippopotamus Hunter]
[09:49:27] [Server thread/INFO]: System chat: MoonTester has reached the goal [Rhinoceros Hunter]
[09:49:37] [Server thread/INFO]: System chat: MoonTester has reached the goal [Grizzly Bear Hunter]
[09:49:46] [Server thread/INFO]: System chat: MoonTester has made the advancement [Gorilla Hunter]
[09:49:56] [Server thread/INFO]: System chat: MoonTester has made the advancement [King Cobra Hunter]
[09:50:05] [Server thread/INFO]: System chat: MoonTester has made the advancement [Giant Scorpion Hunter]
[09:51:01] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[09:51:01] [RCON Client /127.0.0.1 #27/INFO]: Thread RCON Client /127.0.0.1 shutting down
[09:51:01] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[09:51:01] [RCON Client /127.0.0.1 #28/INFO]: Thread RCON Client /127.0.0.1 shutting down
[09:51:01] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[09:51:01] [RCON Client /127.0.0.1 #29/INFO]: Thread RCON Client /127.0.0.1 shutting down
[09:51:03] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[09:51:03] [Server thread/INFO]: MoonTester lost connection: Killed
[09:51:03] [Server thread/INFO]: System chat: MoonTester left the game
[09:51:03] [RCON Client /127.0.0.1 #30/INFO]: Thread RCON Client /127.0.0.1 shutting down
```
## Status
```
There are 1 of a max of 10 players online: Farmbot
installed datapack: v11
```
## Last stormtalon/error log lines
```
[09:41:24] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Multi-version packs cannot support minimum version of less than 15, since this will leave versions in range unable to load pack.
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[09:41:28] [Worker-Main-2/ERROR]: Registry loading errors:
> Errors in registry minecraft:predicate:
>> Errors in element wild:village_near:
java.lang.IllegalStateException: Failed to parse wild:village_near from pack file/Wild_Datapack.zip
Caused by: java.lang.IllegalStateException: No key type in MapLike[{"condition":"minecraft:any_of","terms":[{"condition":"minecraft:location_check","offsetX":0,"offsetZ":0,"predicate":{"structures":"#minecraft:village"}},{"condition":"minecraft:location_check","offsetX":64,"offsetZ":0,"predicate":{"structures":"#minecraft:village"}},{"condition":"minecraft:location_check","offsetX":-64,"offsetZ":0,"predicate":{"structures":"#minecraft:village"}},{"condition":"minecraft:location_check","offsetX":0,"offsetZ":64,"predicate":{"structures":"#minecraft:village"}},{"condition":"minecraft:location_check","offsetX":0,"offsetZ":-64,"predicate":{"structures":"#minecraft:village"}}]}]
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
java.util.concurrent.CompletionException: net.minecraft.ReportedException: Registry Loading
	at java.base/java.util.concurrent.CompletableFuture.wrapInCompletionException(CompletableFuture.java:323)
Caused by: net.minecraft.ReportedException: Registry Loading
	at knot//net.minecraft.resources.RegistryDataLoader.logErrors(RegistryDataLoader.java:294)
Caused by: java.lang.IllegalStateException: Failed to load registries due to errors
[09:47:05] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[09:47:05] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[09:47:05] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Multi-version packs cannot support minimum version of less than 15, since this will leave versions in range unable to load pack.
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[09:47:08] [Worker-Main-4/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/stairs.mcfunction, ignoring
[09:47:08] [Worker-Main-4/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/slab.mcfunction, ignoring
[09:47:08] [Worker-Main-4/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/click_effects.mcfunction, ignoring
[09:47:08] [Worker-Main-4/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/both.mcfunction, ignoring
[09:47:08] [Worker-Main-4/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/enable/global_sitting.mcfunction, ignoring
[09:47:08] [Worker-Main-4/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/enable/block_sitting.mcfunction, ignoring
[09:47:08] [Worker-Main-4/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/disable/global_sitting.mcfunction, ignoring
[09:47:08] [Worker-Main-4/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/disable/block_sitting.mcfunction, ignoring
[09:48:03] [Server thread/ERROR]: Tried to load unrecognized recipe: ResourceKey[minecraft:recipe / wild:shark_tooth_sword] removed now.
[09:48:03] [Server thread/ERROR]: Tried to load unrecognized recipe: ResourceKey[minecraft:recipe / wild:horn_spear] removed now.
[09:48:03] [Server thread/ERROR]: Tried to load unrecognized recipe: ResourceKey[minecraft:recipe / wild:croc_boots] removed now.
[09:48:03] [Server thread/ERROR]: Tried to load unrecognized recipe: ResourceKey[minecraft:recipe / wild:shark_tooth_sword] removed now.
[09:48:03] [Server thread/ERROR]: Tried to load unrecognized recipe: ResourceKey[minecraft:recipe / wild:horn_spear] removed now.
[09:48:03] [Server thread/ERROR]: Tried to load unrecognized recipe: ResourceKey[minecraft:recipe / wild:croc_boots] removed now.
[09:48:03] [Server thread/ERROR]: Some mod tried to create a chunk update packet, without the packet context present! This will cause issues!
[09:48:03] [Server thread/ERROR]: Please report this to mods in the stack-trace below!
java.lang.IllegalStateException
```
