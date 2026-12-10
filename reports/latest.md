# Stormtalon server report
time: 2026-12-10 17:56:01 UTC  (23:26 IST)
## Commands from requests/commands.txt
> list
```
connect failed: [Errno 111] Connection refused
```
### log lines during these commands
```
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
	at knot//net.minecraft.server.packs.resources.ResourceMetadata$2.getSection(ResourceMetadata.java:40)
	at knot//net.fabricmc.fabric.impl.resource.pack.ModNioPackResources.getMetadataSection(ModNioPackResources.java:286)
	at knot//net.minecraft.server.packs.repository.Pack.readPackMetadata(Pack.java:58)
	at knot//net.minecraft.server.packs.repository.Pack.readMetaAndCreate(Pack.java:43)
	at knot//net.fabricmc.fabric.impl.resource.pack.ModResourcePackCreator.registerModPack(ModResourcePackCreator.java:122)
	at knot//net.fabricmc.fabric.impl.resource.pack.ModResourcePackCreator.loadPacks(ModResourcePackCreator.java:106)
	at knot//net.fabricmc.fabric.impl.resource.pack.ModPackResourcesUtil.createDefaultDataConfiguration(ModPackResourcesUtil.java:240)
	at knot//net.minecraft.server.dedicated.DedicatedServerProperties.redirect$cad000$fabric-resource-loader-v1$replaceDefaultDataConfiguration(DedicatedServerProperties.java:533)
	at knot//net.minecraft.server.dedicated.DedicatedServerProperties.<init>(DedicatedServerProperties.java:149)
	at knot//net.minecraft.server.dedicated.DedicatedServerProperties.fromFile(DedicatedServerProperties.java:156)
	at knot//net.minecraft.server.dedicated.DedicatedServerSettings.<init>(DedicatedServerSettings.java:12)
	at knot//net.minecraft.server.Main.main(Main.java:117)
	at net.fabricmc.loader.impl.game.minecraft.MinecraftGameProvider.launch(MinecraftGameProvider.java:517)
	at net.fabricmc.loader.impl.launch.knot.Knot.launch(Knot.java:72)
	at net.fabricmc.loader.impl.launch.knot.KnotServer.main(KnotServer.java:23)
	at net.fabricmc.loader.impl.launch.server.FabricServerLauncher.main(FabricServerLauncher.java:69)
[17:56:06] [main/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
	at knot//net.minecraft.server.packs.resources.ResourceMetadata$2.getSection(ResourceMetadata.java:40)
	at knot//net.fabricmc.fabric.impl.resource.pack.ModNioPackResources.getMetadataSection(ModNioPackResources.java:286)
	at knot//net.minecraft.server.packs.repository.Pack.readPackMetadata(Pack.java:58)
	at knot//net.minecraft.server.packs.repository.Pack.readMetaAndCreate(Pack.java:43)
	at knot//net.fabricmc.fabric.impl.resource.pack.ModResourcePackCreator.registerModPack(ModResourcePackCreator.java:122)
	at knot//net.fabricmc.fabric.impl.resource.pack.ModResourcePackCreator.loadPacks(ModResourcePackCreator.java:106)
	at knot//net.fabricmc.fabric.impl.resource.pack.ModPackResourcesUtil.createDefaultDataConfiguration(ModPackResourcesUtil.java:240)
	at knot//net.minecraft.server.dedicated.DedicatedServerProperties.redirect$cad000$fabric-resource-loader-v1$replaceDefaultDataConfiguration(DedicatedServerProperties.java:533)
	at knot//net.minecraft.server.dedicated.DedicatedServerProperties.<init>(DedicatedServerProperties.java:150)
	at knot//net.minecraft.server.dedicated.DedicatedServerProperties.fromFile(DedicatedServerProperties.java:156)
	at knot//net.minecraft.server.dedicated.DedicatedServerSettings.<init>(DedicatedServerSettings.java:12)
	at knot//net.minecraft.server.Main.main(Main.java:117)
	at net.fabricmc.loader.impl.game.minecraft.MinecraftGameProvider.launch(MinecraftGameProvider.java:517)
	at net.fabricmc.loader.impl.launch.knot.Knot.launch(Knot.java:72)
	at net.fabricmc.loader.impl.launch.knot.KnotServer.main(KnotServer.java:23)
	at net.fabricmc.loader.impl.launch.server.FabricServerLauncher.main(FabricServerLauncher.java:69)
[17:56:06] [main/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Multi-version packs cannot support minimum version of less than 15, since this will leave versions in range unable to load pack.
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
	at knot//net.minecraft.server.packs.resources.ResourceMetadata$2.getSection(ResourceMetadata.java:40)
	at knot//net.fabricmc.fabric.impl.resource.pack.ModNioPackResources.getMetadataSection(ModNioPackResources.java:286)
	at knot//net.minecraft.server.packs.repository.Pack.readPackMetadata(Pack.java:58)
	at knot//net.minecraft.server.packs.repository.Pack.readMetaAndCreate(Pack.java:43)
	at knot//net.fabricmc.fabric.impl.resource.pack.ModResourcePackCreator.registerModPack(ModResourcePackCreator.java:122)
	at knot//net.fabricmc.fabric.impl.resource.pack.ModResourcePackCreator.loadPacks(ModResourcePackCreator.java:106)
	at knot//net.fabricmc.fabric.impl.resource.pack.ModPackResourcesUtil.createDefaultDataConfiguration(ModPackResourcesUtil.java:240)
	at knot//net.minecraft.server.dedicated.DedicatedServerProperties.redirect$cad000$fabric-resource-loader-v1$replaceDefaultDataConfiguration(DedicatedServerProperties.java:533)
	at knot//net.minecraft.server.dedicated.DedicatedServerProperties.<init>(DedicatedServerProperties.java:150)
	at knot//net.minecraft.server.dedicated.DedicatedServerProperties.fromFile(DedicatedServerProperties.java:156)
	at knot//net.minecraft.server.dedicated.DedicatedServerSettings.<init>(DedicatedServerSettings.java:12)
	at knot//net.minecraft.server.Main.main(Main.java:117)
	at net.fabricmc.loader.impl.game.minecraft.MinecraftGameProvider.launch(MinecraftGameProvider.java:517)
	at net.fabricmc.loader.impl.launch.knot.Knot.launch(Knot.java:72)
	at net.fabricmc.loader.impl.launch.knot.KnotServer.main(KnotServer.java:23)
	at net.fabricmc.loader.impl.launch.server.FabricServerLauncher.main(FabricServerLauncher.java:69)
[17:56:06] [main/INFO]: Environment: Environment[discoveryUrl=https://discovery.minecraftservices.com/minecraft/client, name=PROD]
[17:56:07] [main/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
	at knot//net.minecraft.server.packs.resources.ResourceMetadata$2.getSection(ResourceMetadata.java:40)
	at knot//net.minecraft.server.packs.AbstractPackMetadataResources.getMetadataSection(AbstractPackMetadataResources.java:26)
	at knot//net.minecraft.server.packs.repository.Pack.readPackMetadata(Pack.java:58)
	at knot//net.minecraft.server.packs.repository.Pack.readMetaAndCreate(Pack.java:43)
	at knot//net.minecraft.server.packs.repository.FolderRepositorySource.lambda$loadPacks$0(FolderRepositorySource.java:63)
	at knot//net.minecraft.server.packs.repository.FolderRepositorySource.discoverPacks(FolderRepositorySource.java:94)
	at knot//net.minecraft.server.packs.repository.FolderRepositorySource.loadPacks(FolderRepositorySource.java:59)
	at knot//net.minecraft.server.packs.repository.PackRepository.discoverAvailable(PackRepository.java:43)
	at knot//net.minecraft.server.packs.repository.PackRepository.reload(PackRepository.java:36)
	at knot//net.minecraft.server.MinecraftServer.configurePackRepository(MinecraftServer.java:1561)
	at knot//net.minecraft.server.WorldLoader$PackConfig.createResourceManager(WorldLoader.java:87)
	at java.base/java.util.concurrent.CompletableFuture$AsyncSupply.run(CompletableFuture.java:1789)
	at knot//net.minecraft.util.Util.blockUntilDone(Util.java:1118)
	at knot//net.minecraft.util.Util.blockUntilDone(Util.java:1106)
	at knot//net.minecraft.server.Main.main(Main.java:177)
	at net.fabricmc.loader.impl.game.minecraft.MinecraftGameProvider.launch(MinecraftGameProvider.java:517)
	at net.fabricmc.loader.impl.launch.knot.Knot.launch(Knot.java:72)
	at net.fabricmc.loader.impl.launch.knot.KnotServer.main(KnotServer.java:23)
	at net.fabricmc.loader.impl.launch.server.FabricServerLauncher.main(FabricServerLauncher.java:69)
[17:56:07] [main/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
	at knot//net.minecraft.server.packs.resources.ResourceMetadata$2.getSection(ResourceMetadata.java:40)
	at knot//net.fabricmc.fabric.impl.resource.pack.ModNioPackResources.getMetadataSection(ModNioPackResources.java:286)
	at knot//net.minecraft.server.packs.repository.Pack.readPackMetadata(Pack.java:58)
	at knot//net.minecraft.server.packs.repository.Pack.readMetaAndCreate(Pack.java:43)
	at knot//net.fabricmc.fabric.impl.resource.pack.ModResourcePackCreator.registerModPack(ModResourcePackCreator.java:122)
	at knot//net.fabricmc.fabric.impl.resource.pack.ModResourcePackCreator.loadPacks(ModResourcePackCreator.java:106)
	at knot//net.minecraft.server.packs.repository.PackRepository.discoverAvailable(PackRepository.java:43)
	at knot//net.minecraft.server.packs.repository.PackRepository.reload(PackRepository.java:36)
	at knot//net.minecraft.server.MinecraftServer.configurePackRepository(MinecraftServer.java:1561)
	at knot//net.minecraft.server.WorldLoader$PackConfig.createResourceManager(WorldLoader.java:87)
	at java.base/java.util.concurrent.CompletableFuture$AsyncSupply.run(CompletableFuture.java:1789)
	at knot//net.minecraft.util.Util.blockUntilDone(Util.java:1118)
	at knot//net.minecraft.util.Util.blockUntilDone(Util.java:1106)
	at knot//net.minecraft.server.Main.main(Main.java:177)
	at net.fabricmc.loader.impl.game.minecraft.MinecraftGameProvider.launch(MinecraftGameProvider.java:517)
	at net.fabricmc.loader.impl.launch.knot.Knot.launch(Knot.java:72)
	at net.fabricmc.loader.impl.launch.knot.KnotServer.main(KnotServer.java:23)
	at net.fabricmc.loader.impl.launch.server.FabricServerLauncher.main(FabricServerLauncher.java:69)
[17:56:07] [main/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Multi-version packs cannot support minimum version of less than 15, since this will leave versions in range unable to load pack.
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
	at knot//net.minecraft.server.packs.resources.ResourceMetadata$2.getSection(ResourceMetadata.java:40)
	at knot//net.fabricmc.fabric.impl.resource.pack.ModNioPackResources.getMetadataSection(ModNioPackResources.java:286)
	at knot//net.minecraft.server.packs.repository.Pack.readPackMetadata(Pack.java:58)
	at knot//net.minecraft.server.packs.repository.Pack.readMetaAndCreate(Pack.java:43)
	at knot//net.fabricmc.fabric.impl.resource.pack.ModResourcePackCreator.registerModPack(ModResourcePackCreator.java:122)
	at knot//net.fabricmc.fabric.impl.resource.pack.ModResourcePackCreator.loadPacks(ModResourcePackCreator.java:106)
	at knot//net.minecraft.server.packs.repository.PackRepository.discoverAvailable(PackRepository.java:43)
	at knot//net.minecraft.server.packs.repository.PackRepository.reload(PackRepository.java:36)
	at knot//net.minecraft.server.MinecraftServer.configurePackRepository(MinecraftServer.java:1561)
	at knot//net.minecraft.server.WorldLoader$PackConfig.createResourceManager(WorldLoader.java:87)
	at java.base/java.util.concurrent.CompletableFuture$AsyncSupply.run(CompletableFuture.java:1789)
	at knot//net.minecraft.util.Util.blockUntilDone(Util.java:1118)
	at knot//net.minecraft.util.Util.blockUntilDone(Util.java:1106)
	at knot//net.minecraft.server.Main.main(Main.java:177)
	at net.fabricmc.loader.impl.game.minecraft.MinecraftGameProvider.launch(MinecraftGameProvider.java:517)
	at net.fabricmc.loader.impl.launch.knot.Knot.launch(Knot.java:72)
	at net.fabricmc.loader.impl.launch.knot.KnotServer.main(KnotServer.java:23)
	at net.fabricmc.loader.impl.launch.server.FabricServerLauncher.main(FabricServerLauncher.java:69)
```
## Status
```
connect failed: [Errno 111] Connection refused
installed datapack: v11
```
## Last stormtalon/error log lines
```
[17:55:52] [main/WARN]: Error loading class: com/simibubi/create/content/kinetics/base/BlockBreakingKineticBlockEntity (java.lang.ClassNotFoundException: com/simibubi/create/content/kinetics/base/BlockBreakingKineticBlockEntity)
[17:56:06] [main/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[17:56:06] [main/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Multi-version packs cannot support minimum version of less than 15, since this will leave versions in range unable to load pack.
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[17:56:06] [main/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[17:56:06] [main/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Multi-version packs cannot support minimum version of less than 15, since this will leave versions in range unable to load pack.
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[17:56:07] [main/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[17:56:07] [main/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[17:56:07] [main/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Multi-version packs cannot support minimum version of less than 15, since this will leave versions in range unable to load pack.
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
```
