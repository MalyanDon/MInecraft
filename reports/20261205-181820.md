# Stormtalon server report
time: 2026-12-05 18:18:01 UTC  (23:48 IST)
## Installed Moon v2 (sha1 3f3c801b7c37b311ecc4c5f3d1b5e34ddc4cf0ec), previous one backed up as Moon_Datapack-20261205-181804.zip
```
[18:18:04] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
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
	at knot//net.minecraft.server.commands.ReloadCommand.discoverNewPacks(ReloadCommand.java:30)
	at knot//net.minecraft.server.commands.ReloadCommand.lambda$register$0(ReloadCommand.java:51)
	at knot//com.mojang.brigadier.context.ContextChain.runExecutable$mixinextras$wrapped$10(ContextChain.java:73)
	at knot//com.mojang.brigadier.context.ContextChain.mixinextras$bridge$runExecutable$mixinextras$wrapped$10$11(ContextChain.java)
	at knot//com.mojang.brigadier.context.ContextChain.wrapMethod$bjc000$fabric-entity-events-v1$onRunExecutable(ContextChain.java:1057)
	at knot//com.mojang.brigadier.context.ContextChain.runExecutable(ContextChain.java)
	at knot//net.minecraft.commands.execution.tasks.ExecuteCommand.execute(ExecuteCommand.java:29)
	at knot//net.minecraft.commands.execution.tasks.ExecuteCommand.execute(ExecuteCommand.java:13)
	at knot//net.minecraft.commands.execution.UnboundEntryAction.lambda$bind$0(UnboundEntryAction.java:8)
	at knot//net.minecraft.commands.execution.CommandQueueEntry.execute$mixinextras$wrapped$8(CommandQueueEntry.java:8)
	at knot//net.minecraft.commands.execution.CommandQueueEntry.mixinextras$bridge$execute$mixinextras$wrapped$8$9(CommandQueueEntry.java)
	at knot//net.minecraft.commands.execution.CommandQueueEntry.wrapMethod$bjb000$fabric-entity-events-v1$onExecute(CommandQueueEntry.java:549)
	at knot//net.minecraft.commands.execution.CommandQueueEntry.execute(CommandQueueEntry.java)
	at knot//net.minecraft.commands.execution.ExecutionContext.runCommandQueue(ExecutionContext.java:106)
	at knot//net.minecraft.commands.Commands.executeCommandInContext(Commands.java:438)
	at knot//net.minecraft.commands.Commands.performCommand(Commands.java:370)
	at knot//net.minecraft.commands.Commands.performPrefixedCommand(Commands.java:356)
	at knot//net.minecraft.server.dedicated.DedicatedServer.handleConsoleInputs(DedicatedServer.java:412)
	at knot//net.minecraft.server.dedicated.DedicatedServer.tickConnection(DedicatedServer.java:402)
	at knot//net.minecraft.server.MinecraftServer.tickChildren(MinecraftServer.java:1127)
	at knot//net.minecraft.server.MinecraftServer.tickServer(MinecraftServer.java:980)
	at knot//net.minecraft.server.dedicated.DedicatedServer.tickServer(DedicatedServer.java:278)
	at knot//net.minecraft.server.MinecraftServer.processPacketsAndTick(MinecraftServer.java:1013)
	at knot//net.minecraft.server.MinecraftServer.runServer(MinecraftServer.java:752)
	at knot//net.minecraft.server.MinecraftServer.lambda$spin$0(MinecraftServer.java:310)
	at java.base/java.lang.Thread.run(Thread.java:1474)
[18:18:04] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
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
	at knot//net.minecraft.server.commands.ReloadCommand.discoverNewPacks(ReloadCommand.java:30)
	at knot//net.minecraft.server.commands.ReloadCommand.lambda$register$0(ReloadCommand.java:51)
	at knot//com.mojang.brigadier.context.ContextChain.runExecutable$mixinextras$wrapped$10(ContextChain.java:73)
	at knot//com.mojang.brigadier.context.ContextChain.mixinextras$bridge$runExecutable$mixinextras$wrapped$10$11(ContextChain.java)
	at knot//com.mojang.brigadier.context.ContextChain.wrapMethod$bjc000$fabric-entity-events-v1$onRunExecutable(ContextChain.java:1057)
	at knot//com.mojang.brigadier.context.ContextChain.runExecutable(ContextChain.java)
	at knot//net.minecraft.commands.execution.tasks.ExecuteCommand.execute(ExecuteCommand.java:29)
	at knot//net.minecraft.commands.execution.tasks.ExecuteCommand.execute(ExecuteCommand.java:13)
	at knot//net.minecraft.commands.execution.UnboundEntryAction.lambda$bind$0(UnboundEntryAction.java:8)
	at knot//net.minecraft.commands.execution.CommandQueueEntry.execute$mixinextras$wrapped$8(CommandQueueEntry.java:8)
	at knot//net.minecraft.commands.execution.CommandQueueEntry.mixinextras$bridge$execute$mixinextras$wrapped$8$9(CommandQueueEntry.java)
	at knot//net.minecraft.commands.execution.CommandQueueEntry.wrapMethod$bjb000$fabric-entity-events-v1$onExecute(CommandQueueEntry.java:549)
	at knot//net.minecraft.commands.execution.CommandQueueEntry.execute(CommandQueueEntry.java)
	at knot//net.minecraft.commands.execution.ExecutionContext.runCommandQueue(ExecutionContext.java:106)
	at knot//net.minecraft.commands.Commands.executeCommandInContext(Commands.java:438)
	at knot//net.minecraft.commands.Commands.performCommand(Commands.java:370)
	at knot//net.minecraft.commands.Commands.performPrefixedCommand(Commands.java:356)
	at knot//net.minecraft.server.dedicated.DedicatedServer.handleConsoleInputs(DedicatedServer.java:412)
	at knot//net.minecraft.server.dedicated.DedicatedServer.tickConnection(DedicatedServer.java:402)
	at knot//net.minecraft.server.MinecraftServer.tickChildren(MinecraftServer.java:1127)
	at knot//net.minecraft.server.MinecraftServer.tickServer(MinecraftServer.java:980)
	at knot//net.minecraft.server.dedicated.DedicatedServer.tickServer(DedicatedServer.java:278)
	at knot//net.minecraft.server.MinecraftServer.processPacketsAndTick(MinecraftServer.java:1013)
	at knot//net.minecraft.server.MinecraftServer.runServer(MinecraftServer.java:752)
	at knot//net.minecraft.server.MinecraftServer.lambda$spin$0(MinecraftServer.java:310)
	at java.base/java.lang.Thread.run(Thread.java:1474)
[18:18:04] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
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
	at knot//net.minecraft.server.commands.ReloadCommand.discoverNewPacks(ReloadCommand.java:30)
	at knot//net.minecraft.server.commands.ReloadCommand.lambda$register$0(ReloadCommand.java:51)
	at knot//com.mojang.brigadier.context.ContextChain.runExecutable$mixinextras$wrapped$10(ContextChain.java:73)
	at knot//com.mojang.brigadier.context.ContextChain.mixinextras$bridge$runExecutable$mixinextras$wrapped$10$11(ContextChain.java)
	at knot//com.mojang.brigadier.context.ContextChain.wrapMethod$bjc000$fabric-entity-events-v1$onRunExecutable(ContextChain.java:1057)
	at knot//com.mojang.brigadier.context.ContextChain.runExecutable(ContextChain.java)
	at knot//net.minecraft.commands.execution.tasks.ExecuteCommand.execute(ExecuteCommand.java:29)
	at knot//net.minecraft.commands.execution.tasks.ExecuteCommand.execute(ExecuteCommand.java:13)
	at knot//net.minecraft.commands.execution.UnboundEntryAction.lambda$bind$0(UnboundEntryAction.java:8)
	at knot//net.minecraft.commands.execution.CommandQueueEntry.execute$mixinextras$wrapped$8(CommandQueueEntry.java:8)
	at knot//net.minecraft.commands.execution.CommandQueueEntry.mixinextras$bridge$execute$mixinextras$wrapped$8$9(CommandQueueEntry.java)
	at knot//net.minecraft.commands.execution.CommandQueueEntry.wrapMethod$bjb000$fabric-entity-events-v1$onExecute(CommandQueueEntry.java:549)
	at knot//net.minecraft.commands.execution.CommandQueueEntry.execute(CommandQueueEntry.java)
	at knot//net.minecraft.commands.execution.ExecutionContext.runCommandQueue(ExecutionContext.java:106)
	at knot//net.minecraft.commands.Commands.executeCommandInContext(Commands.java:438)
	at knot//net.minecraft.commands.Commands.performCommand(Commands.java:370)
	at knot//net.minecraft.commands.Commands.performPrefixedCommand(Commands.java:356)
	at knot//net.minecraft.server.dedicated.DedicatedServer.handleConsoleInputs(DedicatedServer.java:412)
	at knot//net.minecraft.server.dedicated.DedicatedServer.tickConnection(DedicatedServer.java:402)
	at knot//net.minecraft.server.MinecraftServer.tickChildren(MinecraftServer.java:1127)
	at knot//net.minecraft.server.MinecraftServer.tickServer(MinecraftServer.java:980)
	at knot//net.minecraft.server.dedicated.DedicatedServer.tickServer(DedicatedServer.java:278)
	at knot//net.minecraft.server.MinecraftServer.processPacketsAndTick(MinecraftServer.java:1013)
	at knot//net.minecraft.server.MinecraftServer.runServer(MinecraftServer.java:752)
	at knot//net.minecraft.server.MinecraftServer.lambda$spin$0(MinecraftServer.java:310)
	at java.base/java.lang.Thread.run(Thread.java:1474)
[18:18:04] [Server thread/INFO]: System chat: Reloading!
[18:18:06] [Worker-Main-6/ERROR]: Registry loading errors:
> Errors in registry minecraft:item_modifier:
>> Errors in element moon:noglide:
java.lang.IllegalStateException: Failed to parse moon:noglide from pack file/Moon_Datapack.zip
	at knot//net.minecraft.resources.RegistryLoadTask$PendingRegistration.loadFromResource(RegistryLoadTask.java:111)
	at knot//net.minecraft.resources.ResourceManagerRegistryLoadTask.mixinextras$bridge$loadFromResource$19(ResourceManagerRegistryLoadTask.java)
	at knot//net.minecraft.resources.ResourceManagerRegistryLoadTask.wrapOperation$ben000$fabric-advancement-api-v1$modifyAdvancement(ResourceManagerRegistryLoadTask.java:550)
	at knot//net.minecraft.resources.ResourceManagerRegistryLoadTask.mixinextras$bridge$wrapOperation$ben000$fabric-advancement-api-v1$modifyAdvancement$21(ResourceManagerRegistryLoadTask.java)
	at knot//net.minecraft.resources.ResourceManagerRegistryLoadTask.wrapOperation$bmc000$fabric-loot-api-v3$modifyLootTable(ResourceManagerRegistryLoadTask.java:1550)
	at knot//net.minecraft.resources.ResourceManagerRegistryLoadTask.mixinextras$bridge$wrapOperation$bmc000$fabric-loot-api-v3$modifyLootTable$22(ResourceManagerRegistryLoadTask.java)
	at knot//net.minecraft.resources.ResourceManagerRegistryLoadTask.mdc9c8cb$fabric-resource-conditions-api-v1$lambda$loadFromResource$0$2(ResourceManagerRegistryLoadTask.java:2048)
	at java.base/jdk.internal.vm.ScopedValueContainer.callWithoutScope(ScopedValueContainer.java:162)
	at java.base/jdk.internal.vm.ScopedValueContainer.call(ScopedValueContainer.java:147)
	at java.base/java.lang.ScopedValue$Carrier.call(ScopedValue.java:419)
	at knot//net.minecraft.resources.ResourceManagerRegistryLoadTask.wrapOperation$caa000$fabric-resource-conditions-api-v1$loadFromResource(ResourceManagerRegistryLoadTask.java:2048)
	at knot//net.minecraft.resources.ResourceManagerRegistryLoadTask.lambda$load$2(ResourceManagerRegistryLoadTask.java:46)
	at knot//net.minecraft.util.thread.ParallelMapTransform$Container.applyOperation(ParallelMapTransform.java:89)
	at knot//net.minecraft.util.thread.ParallelMapTransform$BatchedTaskSplitter.lambda$createTask$0(ParallelMapTransform.java:213)
	at java.base/java.util.concurrent.CompletableFuture$AsyncRun.run(CompletableFuture.java:1825)
	at java.base/java.util.concurrent.CompletableFuture$AsyncRun.exec(CompletableFuture.java:1817)
	at java.base/java.util.concurrent.ForkJoinTask.doExec(ForkJoinTask.java:511)
	at java.base/java.util.concurrent.ForkJoinPool$WorkQueue.topLevelExec(ForkJoinPool.java:1450)
	at java.base/java.util.concurrent.ForkJoinPool.runWorker(ForkJoinPool.java:2019)
	at java.base/java.util.concurrent.ForkJoinWorkerThread.run(ForkJoinWorkerThread.java:187)
Caused by: java.lang.IllegalStateException: Not a JSON object: [{"function":"minecraft:set_components","components":{"!minecraft:glider":{}}},{"function":"minecraft:set_custom_data","tag":"{moon:{noglide:1b}}"}]
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
	at knot//com.mojang.serialization.DataResult.getOrThrow(DataResult.java:81)
	at knot//net.minecraft.resources.RegistryLoadTask$PendingRegistration.loadFromResource(RegistryLoadTask.java:109)
	... 19 more
>> Errors in element moon:reglide:
java.lang.IllegalStateException: Failed to parse moon:reglide from pack file/Moon_Datapack.zip
	at knot//net.minecraft.resources.RegistryLoadTask$PendingRegistration.loadFromResource(RegistryLoadTask.java:111)
	at knot//net.minecraft.resources.ResourceManagerRegistryLoadTask.mixinextras$bridge$loadFromResource$19(ResourceManagerRegistryLoadTask.java)
	at knot//net.minecraft.resources.ResourceManagerRegistryLoadTask.wrapOperation$ben000$fabric-advancement-api-v1$modifyAdvancement(ResourceManagerRegistryLoadTask.java:550)
	at knot//net.minecraft.resources.ResourceManagerRegistryLoadTask.mixinextras$bridge$wrapOperation$ben000$fabric-advancement-api-v1$modifyAdvancement$21(ResourceManagerRegistryLoadTask.java)
	at knot//net.minecraft.resources.ResourceManagerRegistryLoadTask.wrapOperation$bmc000$fabric-loot-api-v3$modifyLootTable(ResourceManagerRegistryLoadTask.java:1550)
	at knot//net.minecraft.resources.ResourceManagerRegistryLoadTask.mixinextras$bridge$wrapOperation$bmc000$fabric-loot-api-v3$modifyLootTable$22(ResourceManagerRegistryLoadTask.java)
	at knot//net.minecraft.resources.ResourceManagerRegistryLoadTask.mdc9c8cb$fabric-resource-conditions-api-v1$lambda$loadFromResource$0$2(ResourceManagerRegistryLoadTask.java:2048)
	at java.base/jdk.internal.vm.ScopedValueContainer.callWithoutScope(ScopedValueContainer.java:162)
	at java.base/jdk.internal.vm.ScopedValueContainer.call(ScopedValueContainer.java:147)
	at java.base/java.lang.ScopedValue$Carrier.call(ScopedValue.java:419)
	at knot//net.minecraft.resources.ResourceManagerRegistryLoadTask.wrapOperation$caa000$fabric-resource-conditions-api-v1$loadFromResource(ResourceManagerRegistryLoadTask.java:2048)
	at knot//net.minecraft.resources.ResourceManagerRegistryLoadTask.lambda$load$2(ResourceManagerRegistryLoadTask.java:46)
	at knot//net.minecraft.util.thread.ParallelMapTransform$Container.applyOperation(ParallelMapTransform.java:89)
	at knot//net.minecraft.util.thread.ParallelMapTransform$BatchedTaskSplitter.lambda$createTask$0(ParallelMapTransform.java:213)
	at java.base/java.util.concurrent.CompletableFuture$AsyncRun.run(CompletableFuture.java:1825)
	at java.base/java.util.concurrent.CompletableFuture$AsyncRun.exec(CompletableFuture.java:1817)
	at java.base/java.util.concurrent.ForkJoinTask.doExec(ForkJoinTask.java:511)
	at java.base/java.util.concurrent.ForkJoinPool$WorkQueue.topLevelExec(ForkJoinPool.java:1450)
	at java.base/java.util.concurrent.ForkJoinPool.runWorker(ForkJoinPool.java:2019)
	at java.base/java.util.concurrent.ForkJoinWorkerThread.run(ForkJoinWorkerThread.java:187)
Caused by: java.lang.IllegalStateException: Not a JSON object: [{"function":"minecraft:set_components","components":{"minecraft:glider":{},"!minecraft:custom_data":{}}}]
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
	at knot//com.mojang.serialization.DataResult.getOrThrow(DataResult.java:81)
	at knot//net.minecraft.resources.RegistryLoadTask$PendingRegistration.loadFromResource(RegistryLoadTask.java:109)
	... 19 more

[18:18:06] [Server thread/WARN]: Failed to execute reload
java.util.concurrent.CompletionException: net.minecraft.ReportedException: Registry Loading
	at java.base/java.util.concurrent.CompletableFuture.wrapInCompletionException(CompletableFuture.java:323)
	at java.base/java.util.concurrent.CompletableFuture.encodeThrowable(CompletableFuture.java:359)
	at java.base/java.util.concurrent.CompletableFuture.completeThrowable(CompletableFuture.java:364)
	at java.base/java.util.concurrent.CompletableFuture$UniApply.tryFire(CompletableFuture.java:670)
	at java.base/java.util.concurrent.CompletableFuture$Completion.exec(CompletableFuture.java:504)
	at java.base/java.util.concurrent.ForkJoinTask.doExec(ForkJoinTask.java:511)
	at java.base/java.util.concurrent.ForkJoinPool$WorkQueue.topLevelExec(ForkJoinPool.java:1450)
	at java.base/java.util.concurrent.ForkJoinPool.runWorker(ForkJoinPool.java:2019)
	at java.base/java.util.concurrent.ForkJoinWorkerThread.run(ForkJoinWorkerThread.java:187)
Caused by: net.minecraft.ReportedException: Registry Loading
	at knot//net.minecraft.resources.RegistryDataLoader.createReportWithBriefInfo(RegistryDataLoader.java:329)
	at knot//net.minecraft.resources.RegistryDataLoader.logErrors(RegistryDataLoader.java:294)
	at knot//net.minecraft.resources.RegistryDataLoader.lambda$load$2(RegistryDataLoader.java:263)
	at knot//net.minecraft.resources.RegistryDataLoader.mdc9c8cb$fabric-registry-sync-v0$lambda$thenApplyAsync$1$1(RegistryDataLoader.java:565)
	at java.base/jdk.internal.vm.ScopedValueContainer.callWithoutScope(ScopedValueContainer.java:162)
	at java.base/jdk.internal.vm.ScopedValueContainer.call(ScopedValueContainer.java:147)
	at java.base/java.lang.ScopedValue$Carrier.call(ScopedValue.java:419)
	at knot//net.minecraft.resources.RegistryDataLoader.mdc9c8cb$fabric-registry-sync-v0$lambda$thenApplyAsync$0$0(RegistryDataLoader.java:565)
	at java.base/java.util.concurrent.CompletableFuture$UniApply.tryFire(CompletableFuture.java:667)
	... 5 more
Caused by: java.lang.IllegalStateException: Failed to load registries due to errors
	at knot//net.minecraft.resources.RegistryDataLoader.createReportWithBriefInfo(RegistryDataLoader.java:313)
	... 13 more
[18:18:06] [Server thread/INFO]: System chat: Reload failed; keeping old data
[18:18:06] [Server thread/WARN]: Can't keep up! Is the server overloaded? Running 2260ms or 45 ticks behind
[18:18:06] [Server thread/INFO]: Player Shini standing on air - force-sending blocks below
```
### log after /reload
```
[18:18:04] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[18:18:04] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[18:18:04] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Multi-version packs cannot support minimum version of less than 15, since this will leave versions in range unable to load pack.
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[18:18:06] [Worker-Main-6/ERROR]: Registry loading errors:
> Errors in registry minecraft:item_modifier:
>> Errors in element moon:noglide:
java.lang.IllegalStateException: Failed to parse moon:noglide from pack file/Moon_Datapack.zip
Caused by: java.lang.IllegalStateException: Not a JSON object: [{"function":"minecraft:set_components","components":{"!minecraft:glider":{}}},{"function":"minecraft:set_custom_data","tag":"{moon:{noglide:1b}}"}]
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
>> Errors in element moon:reglide:
java.lang.IllegalStateException: Failed to parse moon:reglide from pack file/Moon_Datapack.zip
Caused by: java.lang.IllegalStateException: Not a JSON object: [{"function":"minecraft:set_components","components":{"minecraft:glider":{},"!minecraft:custom_data":{}}}]
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
java.util.concurrent.CompletionException: net.minecraft.ReportedException: Registry Loading
	at java.base/java.util.concurrent.CompletableFuture.wrapInCompletionException(CompletableFuture.java:323)
Caused by: net.minecraft.ReportedException: Registry Loading
	at knot//net.minecraft.resources.RegistryDataLoader.logErrors(RegistryDataLoader.java:294)
Caused by: java.lang.IllegalStateException: Failed to load registries due to errors
```
## Status
```
[18:18:16] [Server thread/INFO]: System chat: There are 2 of a max of 10 players online: [AFK] Farmbot, Shini
installed datapack: v9
```
## Last stormtalon/error log lines
```
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[18:11:11] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[18:11:11] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Multi-version packs cannot support minimum version of less than 15, since this will leave versions in range unable to load pack.
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[18:11:14] [Worker-Main-5/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/stairs.mcfunction, ignoring
[18:11:14] [Worker-Main-5/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/slab.mcfunction, ignoring
[18:11:14] [Worker-Main-5/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/click_effects.mcfunction, ignoring
[18:11:14] [Worker-Main-5/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/both.mcfunction, ignoring
[18:11:14] [Worker-Main-5/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/enable/global_sitting.mcfunction, ignoring
[18:11:14] [Worker-Main-5/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/enable/block_sitting.mcfunction, ignoring
[18:11:14] [Worker-Main-5/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/disable/global_sitting.mcfunction, ignoring
[18:11:14] [Worker-Main-5/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/disable/block_sitting.mcfunction, ignoring
[18:18:04] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[18:18:04] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[18:18:04] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Multi-version packs cannot support minimum version of less than 15, since this will leave versions in range unable to load pack.
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[18:18:06] [Worker-Main-6/ERROR]: Registry loading errors:
> Errors in registry minecraft:item_modifier:
>> Errors in element moon:noglide:
java.lang.IllegalStateException: Failed to parse moon:noglide from pack file/Moon_Datapack.zip
Caused by: java.lang.IllegalStateException: Not a JSON object: [{"function":"minecraft:set_components","components":{"!minecraft:glider":{}}},{"function":"minecraft:set_custom_data","tag":"{moon:{noglide:1b}}"}]
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
>> Errors in element moon:reglide:
java.lang.IllegalStateException: Failed to parse moon:reglide from pack file/Moon_Datapack.zip
Caused by: java.lang.IllegalStateException: Not a JSON object: [{"function":"minecraft:set_components","components":{"minecraft:glider":{},"!minecraft:custom_data":{}}}]
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
java.util.concurrent.CompletionException: net.minecraft.ReportedException: Registry Loading
	at java.base/java.util.concurrent.CompletableFuture.wrapInCompletionException(CompletableFuture.java:323)
Caused by: net.minecraft.ReportedException: Registry Loading
	at knot//net.minecraft.resources.RegistryDataLoader.logErrors(RegistryDataLoader.java:294)
Caused by: java.lang.IllegalStateException: Failed to load registries due to errors
```
