# Stormtalon server report
time: 2026-12-05 16:19:01 UTC  (21:49 IST)
## Blueprints rebuilt from designs/
```
Blueprints: 1 design(s)
  [218315] example house: 9x6x6, 163 blocks, 66 ghosts  (example_house.litematic)
```
[16:19:04] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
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
[16:19:04] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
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
[16:19:04] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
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
[16:19:04] [Server thread/INFO]: System chat: Reloading!
[16:19:05] [Worker-Main-4/INFO]: Loaded 2054 advancements
[16:19:05] [Worker-Main-4/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/stairs.mcfunction, ignoring
[16:19:05] [Worker-Main-4/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/slab.mcfunction, ignoring
[16:19:05] [Worker-Main-4/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/click_effects.mcfunction, ignoring
[16:19:05] [Worker-Main-4/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/both.mcfunction, ignoring
[16:19:05] [Worker-Main-4/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/enable/global_sitting.mcfunction, ignoring
[16:19:05] [Worker-Main-4/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/enable/block_sitting.mcfunction, ignoring
[16:19:05] [Worker-Main-4/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/disable/global_sitting.mcfunction, ignoring
[16:19:05] [Worker-Main-4/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/disable/block_sitting.mcfunction, ignoring
[16:19:06] [ForkJoinPool.commonPool-worker-3/INFO]: Loaded 261 translation keys
[16:19:06] [Server thread/WARN]: Can't keep up! Is the server overloaded? Running 2143ms or 42 ticks behind
### log after /reload
```
[16:19:04] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[16:19:04] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[16:19:04] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Multi-version packs cannot support minimum version of less than 15, since this will leave versions in range unable to load pack.
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[16:19:05] [Worker-Main-4/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/stairs.mcfunction, ignoring
[16:19:05] [Worker-Main-4/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/slab.mcfunction, ignoring
[16:19:05] [Worker-Main-4/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/click_effects.mcfunction, ignoring
[16:19:05] [Worker-Main-4/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/both.mcfunction, ignoring
[16:19:05] [Worker-Main-4/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/enable/global_sitting.mcfunction, ignoring
[16:19:05] [Worker-Main-4/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/enable/block_sitting.mcfunction, ignoring
[16:19:05] [Worker-Main-4/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/disable/global_sitting.mcfunction, ignoring
[16:19:05] [Worker-Main-4/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/disable/block_sitting.mcfunction, ignoring
```
## Commands from requests/commands.txt
(waited 20 s)
> function bp:load
```
[16:19:36] [Server thread/INFO]: System chat: Running function bp:load
```
> function stormtalon:dbg/status
```
[16:19:40] [Server thread/INFO]: System chat: Running function stormtalon:dbg/status
```
### log lines during these commands
```
[16:19:36] [Server thread/INFO]: System chat: Running function bp:load
[16:19:40] [Server thread/INFO]: System chat: Running function stormtalon:dbg/status
```
## Status
```
[16:19:47] [Server thread/INFO]: System chat: There are 1 of a max of 10 players online: [AFK] Farmbot
installed datapack: v7
```
## Last stormtalon/error log lines
```
[15:04:07] [Server thread/INFO]: System chat: Running function stormtalon:dbg/status
[15:04:11] [Server thread/INFO]: System chat: Storage stormtalon:dbg has the following contents: {state: 0, boss_alive: 0, anim: "idle", attack: 0, maxhp: 15000, targets: 0, minions: 0, phase: 2, arena_centre: 0, rig_parts: 0, cooldown: 0, locked: 1, test_mode: 1, ritual_tick: 0, hp: 9978}
[16:18:04] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[16:18:04] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[16:18:04] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[16:18:04] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Multi-version packs cannot support minimum version of less than 15, since this will leave versions in range unable to load pack.
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[16:18:05] [Worker-Main-4/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/stairs.mcfunction, ignoring
[16:18:05] [Worker-Main-4/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/slab.mcfunction, ignoring
[16:18:05] [Worker-Main-4/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/click_effects.mcfunction, ignoring
[16:18:05] [Worker-Main-4/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/both.mcfunction, ignoring
[16:18:05] [Worker-Main-4/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/enable/global_sitting.mcfunction, ignoring
[16:18:05] [Worker-Main-4/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/enable/block_sitting.mcfunction, ignoring
[16:18:05] [Worker-Main-4/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/disable/global_sitting.mcfunction, ignoring
[16:18:05] [Worker-Main-4/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/disable/block_sitting.mcfunction, ignoring
[16:19:04] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[16:19:04] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[16:19:04] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Multi-version packs cannot support minimum version of less than 15, since this will leave versions in range unable to load pack.
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[16:19:05] [Worker-Main-4/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/stairs.mcfunction, ignoring
[16:19:05] [Worker-Main-4/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/slab.mcfunction, ignoring
[16:19:05] [Worker-Main-4/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/click_effects.mcfunction, ignoring
[16:19:05] [Worker-Main-4/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/both.mcfunction, ignoring
[16:19:05] [Worker-Main-4/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/enable/global_sitting.mcfunction, ignoring
[16:19:05] [Worker-Main-4/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/enable/block_sitting.mcfunction, ignoring
[16:19:05] [Worker-Main-4/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/disable/global_sitting.mcfunction, ignoring
[16:19:05] [Worker-Main-4/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/disable/block_sitting.mcfunction, ignoring
[16:19:40] [Server thread/INFO]: System chat: Running function stormtalon:dbg/status
```
