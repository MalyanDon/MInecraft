# Stormtalon server report
time: 2026-12-10 07:20:02 UTC  (12:50 IST)
## Installed Wild v23 (sha1 d1c7daf0dde586fbd63f10d90d2d0c5878dde6ef)
```
Reloading!Reload failed; keeping old data
```
### log after /reload
```
[07:20:05] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[07:20:05] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[07:20:05] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Multi-version packs cannot support minimum version of less than 15, since this will leave versions in range unable to load pack.
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[07:20:08] [Worker-Main-2/ERROR]: Registry loading errors:
> Errors in registry minecraft:advancement:
>> Errors in element wild:ws/place:
java.lang.IllegalStateException: Failed to parse wild:ws/place from pack file/Wild_Datapack.zip
Caused by: java.lang.IllegalStateException: Not a JSON object: [{"type":"minecraft:location_check","predicate":{"block":{"blocks":"minecraft:lodestone"}}},{"type":"minecraft:match_tool","predicate":{"items":"minecraft:lodestone","predicates":{"minecraft:custom_data":{"waystone":true}}}}] missed input: {"c":{"trigger":"minecraft:placed_block","conditions":{"location":[{"type":"minecraft:location_check","predicate":{"block":{"blocks":"minecraft:lodestone"}}},{"type":"minecraft:match_tool","predicate":{"items":"minecraft:lodestone","predicates":{"minecraft:custom_data":{"waystone":true}}}}]}}}
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
java.util.concurrent.CompletionException: net.minecraft.ReportedException: Registry Loading
	at java.base/java.util.concurrent.CompletableFuture.wrapInCompletionException(CompletableFuture.java:323)
Caused by: net.minecraft.ReportedException: Registry Loading
	at knot//net.minecraft.resources.RegistryDataLoader.logErrors(RegistryDataLoader.java:294)
Caused by: java.lang.IllegalStateException: Failed to load registries due to errors
```
## Commands from requests/commands.txt
> list
```
There are 1 of a max of 10 players online: Farmbot
```
> reload
```
Reloading!Reload failed; keeping old data
```
> player MoonTester spawn at 0 120 0 facing 0 0 in moon:moon in survival
```

```
> function wild:test/qa_hunt
```
Unknown function wild:test/qa_hunt
```
> function wild:test/bounty_status
```
Unknown function wild:test/bounty_status
```
### log lines during these commands
```
	at knot//net.minecraft.server.MinecraftServer.doRunTask(MinecraftServer.java:193)
	at knot//net.minecraft.util.thread.BlockableEventLoop.pollTask(BlockableEventLoop.java:147)
	at knot//net.minecraft.server.MinecraftServer.pollTaskInternal(MinecraftServer.java:894)
	at knot//net.minecraft.server.MinecraftServer.pollTask(MinecraftServer.java:888)
	at knot//net.minecraft.util.thread.BlockableEventLoop.runAllTasks(BlockableEventLoop.java:127)
	at knot//net.minecraft.server.MinecraftServer.waitUntilNextTick(MinecraftServer.java:856)
	at knot//net.minecraft.server.MinecraftServer.runServer(MinecraftServer.java:758)
	at knot//net.minecraft.server.MinecraftServer.lambda$spin$0(MinecraftServer.java:310)
	at java.base/java.lang.Thread.run(Thread.java:1474)
[07:20:16] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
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
	at knot//net.minecraft.server.dedicated.DedicatedServer.lambda$runCommand$0(DedicatedServer.java:698)
	at knot//net.minecraft.util.thread.BlockableEventLoop.lambda$submitAsync$0(BlockableEventLoop.java:75)
	at java.base/java.util.concurrent.CompletableFuture$AsyncSupply.run(CompletableFuture.java:1789)
	at knot//net.minecraft.server.TickTask.run(TickTask.java:18)
	at knot//net.minecraft.util.thread.BlockableEventLoop.doRunTask(BlockableEventLoop.java:173)
	at knot//net.minecraft.util.thread.ReentrantBlockableEventLoop.doRunTask(ReentrantBlockableEventLoop.java:23)
	at knot//net.minecraft.server.MinecraftServer.doRunTask(MinecraftServer.java:912)
	at knot//net.minecraft.server.MinecraftServer.doRunTask(MinecraftServer.java:193)
	at knot//net.minecraft.util.thread.BlockableEventLoop.pollTask(BlockableEventLoop.java:147)
	at knot//net.minecraft.server.MinecraftServer.pollTaskInternal(MinecraftServer.java:894)
	at knot//net.minecraft.server.MinecraftServer.pollTask(MinecraftServer.java:888)
	at knot//net.minecraft.util.thread.BlockableEventLoop.runAllTasks(BlockableEventLoop.java:127)
	at knot//net.minecraft.server.MinecraftServer.waitUntilNextTick(MinecraftServer.java:856)
	at knot//net.minecraft.server.MinecraftServer.runServer(MinecraftServer.java:758)
	at knot//net.minecraft.server.MinecraftServer.lambda$spin$0(MinecraftServer.java:310)
	at java.base/java.lang.Thread.run(Thread.java:1474)
[07:20:19] [Worker-Main-2/ERROR]: Registry loading errors:
> Errors in registry minecraft:advancement:
>> Errors in element wild:ws/place:
java.lang.IllegalStateException: Failed to parse wild:ws/place from pack file/Wild_Datapack.zip
	at knot//net.minecraft.resources.RegistryLoadTask$PendingRegistration.loadFromResource(RegistryLoadTask.java:111)
	at knot//net.minecraft.resources.ResourceManagerRegistryLoadTask.mixinextras$bridge$loadFromResource$19(ResourceManagerRegistryLoadTask.java)
	at knot//net.minecraft.resources.ResourceManagerRegistryLoadTask.wrapOperation$ben000$fabric-advancement-api-v1$modifyAdvancement(ResourceManagerRegistryLoadTask.java:550)
	at knot//net.minecraft.resources.ResourceManagerRegistryLoadTask.mixinextras$bridge$wrapOperation$ben000$fabric-advancement-api-v1$modifyAdvancement$21(ResourceManagerRegistryLoadTask.java)
	at knot//net.minecraft.resources.ResourceManagerRegistryLoadTask.wrapOperation$bmc000$fabric-loot-api-v3$modifyLootTable(ResourceManagerRegistryLoadTask.java:1550)
	at knot//net.minecraft.resources.ResourceManagerRegistryLoadTask.mixinextras$bridge$wrapOperation$bmc000$fabric-loot-api-v3$modifyLootTable$22(ResourceManagerRegistryLoadTask.java)
	at knot//net.minecraft.resources.ResourceManagerRegistryLoadTask.mda8fde3$fabric-resource-conditions-api-v1$lambda$loadFromResource$0$2(ResourceManagerRegistryLoadTask.java:2048)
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
Caused by: java.lang.IllegalStateException: Not a JSON object: [{"type":"minecraft:location_check","predicate":{"block":{"blocks":"minecraft:lodestone"}}},{"type":"minecraft:match_tool","predicate":{"items":"minecraft:lodestone","predicates":{"minecraft:custom_data":{"waystone":true}}}}] missed input: {"c":{"trigger":"minecraft:placed_block","conditions":{"location":[{"type":"minecraft:location_check","predicate":{"block":{"blocks":"minecraft:lodestone"}}},{"type":"minecraft:match_tool","predicate":{"items":"minecraft:lodestone","predicates":{"minecraft:custom_data":{"waystone":true}}}}]}}}
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
	at knot//com.mojang.serialization.DataResult.getOrThrow(DataResult.java:81)
	at knot//net.minecraft.resources.RegistryLoadTask$PendingRegistration.loadFromResource(RegistryLoadTask.java:109)
	... 19 more

[07:20:20] [Server thread/WARN]: Failed to execute reload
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
	at knot//net.minecraft.resources.RegistryDataLoader.mda8fde3$fabric-registry-sync-v0$lambda$thenApplyAsync$1$1(RegistryDataLoader.java:565)
	at java.base/jdk.internal.vm.ScopedValueContainer.callWithoutScope(ScopedValueContainer.java:162)
	at java.base/jdk.internal.vm.ScopedValueContainer.call(ScopedValueContainer.java:147)
	at java.base/java.lang.ScopedValue$Carrier.call(ScopedValue.java:419)
	at knot//net.minecraft.resources.RegistryDataLoader.mda8fde3$fabric-registry-sync-v0$lambda$thenApplyAsync$0$0(RegistryDataLoader.java:565)
	at java.base/java.util.concurrent.CompletableFuture$UniApply.tryFire(CompletableFuture.java:667)
	... 5 more
Caused by: java.lang.IllegalStateException: Failed to load registries due to errors
	at knot//net.minecraft.resources.RegistryDataLoader.createReportWithBriefInfo(RegistryDataLoader.java:313)
	... 13 more
[07:20:20] [RCON Client /127.0.0.1 #13/INFO]: Thread RCON Client /127.0.0.1 shutting down
[07:20:20] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[07:20:20] [RCON Client /127.0.0.1 #14/INFO]: Thread RCON Client /127.0.0.1 shutting down
[07:20:20] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[07:20:20] [RCON Client /127.0.0.1 #15/INFO]: Thread RCON Client /127.0.0.1 shutting down
[07:20:20] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[07:20:20] [RCON Client /127.0.0.1 #16/INFO]: Thread RCON Client /127.0.0.1 shutting down
[07:20:20] [Server thread/INFO]: MoonTester[local] logged in with entity id 943 at (0.5, 120.0, 0.5)
[07:20:20] [Server thread/INFO]: [Essential Commands] Loading PlayerData for player with uuid '85096a39-3837-3873-855f-0609cf53b0b7'.
[07:20:20] [Server thread/INFO]: System chat: MoonTester joined the game
[07:20:20] [Server thread/INFO]: [Essential Commands] Loading PlayerProfile for player with uuid '85096a39-3837-3873-855f-0609cf53b0b7'.
[07:20:20] [Server thread/INFO]: Not sending network capabilities to MoonTester as JamLib is not installed
```
## Status
```
There are 2 of a max of 10 players online: Farmbot, MoonTester
installed datapack: v11
```
## Last stormtalon/error log lines
```
[07:20:05] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[07:20:05] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[07:20:05] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Multi-version packs cannot support minimum version of less than 15, since this will leave versions in range unable to load pack.
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[07:20:08] [Worker-Main-2/ERROR]: Registry loading errors:
> Errors in registry minecraft:advancement:
>> Errors in element wild:ws/place:
java.lang.IllegalStateException: Failed to parse wild:ws/place from pack file/Wild_Datapack.zip
Caused by: java.lang.IllegalStateException: Not a JSON object: [{"type":"minecraft:location_check","predicate":{"block":{"blocks":"minecraft:lodestone"}}},{"type":"minecraft:match_tool","predicate":{"items":"minecraft:lodestone","predicates":{"minecraft:custom_data":{"waystone":true}}}}] missed input: {"c":{"trigger":"minecraft:placed_block","conditions":{"location":[{"type":"minecraft:location_check","predicate":{"block":{"blocks":"minecraft:lodestone"}}},{"type":"minecraft:match_tool","predicate":{"items":"minecraft:lodestone","predicates":{"minecraft:custom_data":{"waystone":true}}}}]}}}
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
java.util.concurrent.CompletionException: net.minecraft.ReportedException: Registry Loading
	at java.base/java.util.concurrent.CompletableFuture.wrapInCompletionException(CompletableFuture.java:323)
Caused by: net.minecraft.ReportedException: Registry Loading
	at knot//net.minecraft.resources.RegistryDataLoader.logErrors(RegistryDataLoader.java:294)
Caused by: java.lang.IllegalStateException: Failed to load registries due to errors
[07:20:16] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[07:20:16] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[07:20:16] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Multi-version packs cannot support minimum version of less than 15, since this will leave versions in range unable to load pack.
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[07:20:19] [Worker-Main-2/ERROR]: Registry loading errors:
> Errors in registry minecraft:advancement:
>> Errors in element wild:ws/place:
java.lang.IllegalStateException: Failed to parse wild:ws/place from pack file/Wild_Datapack.zip
Caused by: java.lang.IllegalStateException: Not a JSON object: [{"type":"minecraft:location_check","predicate":{"block":{"blocks":"minecraft:lodestone"}}},{"type":"minecraft:match_tool","predicate":{"items":"minecraft:lodestone","predicates":{"minecraft:custom_data":{"waystone":true}}}}] missed input: {"c":{"trigger":"minecraft:placed_block","conditions":{"location":[{"type":"minecraft:location_check","predicate":{"block":{"blocks":"minecraft:lodestone"}}},{"type":"minecraft:match_tool","predicate":{"items":"minecraft:lodestone","predicates":{"minecraft:custom_data":{"waystone":true}}}}]}}}
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
java.util.concurrent.CompletionException: net.minecraft.ReportedException: Registry Loading
	at java.base/java.util.concurrent.CompletableFuture.wrapInCompletionException(CompletableFuture.java:323)
Caused by: net.minecraft.ReportedException: Registry Loading
	at knot//net.minecraft.resources.RegistryDataLoader.logErrors(RegistryDataLoader.java:294)
Caused by: java.lang.IllegalStateException: Failed to load registries due to errors
```
