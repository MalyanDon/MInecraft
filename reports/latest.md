# Stormtalon server report
time: 2026-12-07 07:11:01 UTC  (12:41 IST)
## Installed Wild v16 (sha1 b6e406b93e5918b059527d9b6bb884fad0a62d80)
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
[07:11:04] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[07:11:04] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[07:11:04] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Multi-version packs cannot support minimum version of less than 15, since this will leave versions in range unable to load pack.
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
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
Storage moon:dbg has the following contents: {lion: {credit: 0, alive: 0, is_mod: 0, near_bot: 0, deaths: 0, drops: 0, dmg_x10: 0}, crocodile: {item: {id: "minecraft:rabbit", count: 3, components: {"minecraft:item_name": "Crocodile Tail"}}, credit: 1, alive: 1, is_mod: 0, near_bot: 0, deaths: 0, drops: 2, dmg_x10: 112}, rhino: {credit: 0, alive: 0, is_mod: 0, near_bot: 0, deaths: 0, drops: 0, dmg_x10: 0}, hippo: {credit: 0, alive: 0, is_mod: 0, near_bot: 0, deaths: 0, drops: 0, dmg_x10: 0}, tiger: {credit: 0, alive: 0, is_mod: 0, near_bot: 0, deaths: 0, drops: 0, dmg_x10: 0}, lioness: {credit: 0, alive: 0, is_mod: 0, near_bot: 0, deaths: 0, drops: 0, dmg_x10: 0}, gorilla: {credit: 0, alive: 0, is_mod: 0, near_bot: 0, deaths: 0, drops: 0, dmg_x10: 0}, shark: {item: {id: "minecraft:ghast_tear", count: 4, components: {"minecraft:lore": [{italic: 0b, color: "gray", text: "Serrated. Three of these make a fine blade."}], "minecraft:item_name": {color: "white", text: "Shark Tooth"}, "minecraft:custom_data": {wild: {shark_tooth: 1b}}}}, credit: 1, alive: 1, is_mod: 0, near_bot: 1, deaths: 0, drops: 2, dmg_x10: 180}, grizzly: {credit: 0, alive: 0, is_mod: 0, near_bot: 0, deaths: 0, drops: 0, dmg_x10: 0}, scorpion: {credit: 0, alive: 0, is_mod: 0, near_bot: 0, deaths: 0, drops: 0, dmg_x10: 0}, cobra: {credit: 0, alive: 0, is_mod: 0, near_bot: 0, deaths: 0, drops: 0, dmg_x10: 0}, kraken: {item: {id: "minecraft:nautilus_shell", count: 1, components: {"minecraft:lore": [{italic: 0b, color: "gray", text: "Hard as stone, sharp as glass."}], "minecraft:item_name": {color: "dark_purple", text: "Kraken Beak"}, "minecraft:custom_data": {wild: {kraken_beak: 1b}}}}, credit: 1, alive: 1, is_mod: 0, near_bot: 1, deaths: 0, drops: 1, dmg_x10: 64}}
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
	at knot//net.minecraft.commands.execution.CommandQueueEntry.execute(CommandQueueEntry.java)
	at knot//net.minecraft.commands.execution.ExecutionContext.runCommandQueue(ExecutionContext.java:106)
	at knot//net.minecraft.commands.Commands.executeCommandInContext(Commands.java:438)
	at knot//net.minecraft.server.ServerFunctionManager.execute(ServerFunctionManager.java:71)
	at knot//net.minecraft.world.level.timers.FunctionCallback.lambda$handle$0(FunctionCallback.java:17)
	at java.base/java.util.Optional.ifPresent(Optional.java:178)
	at knot//net.minecraft.world.level.timers.FunctionCallback.handle(FunctionCallback.java:17)
	at knot//net.minecraft.world.level.timers.FunctionCallback.handle(FunctionCallback.java:9)
	at knot//net.minecraft.world.level.timers.TimerQueue.tick(TimerQueue.java:102)
	at knot//net.minecraft.server.level.ServerLevel.tickTime(ServerLevel.java:495)
	at knot//net.minecraft.server.level.ServerLevel.tick(ServerLevel.java:385)
	at knot//net.minecraft.server.MinecraftServer.tickChildren(MinecraftServer.java:1116)
	at knot//net.minecraft.server.MinecraftServer.tickServer(MinecraftServer.java:980)
	at knot//net.minecraft.server.dedicated.DedicatedServer.tickServer(DedicatedServer.java:278)
	at knot//net.minecraft.server.MinecraftServer.processPacketsAndTick(MinecraftServer.java:1013)
	at knot//net.minecraft.server.MinecraftServer.runServer(MinecraftServer.java:752)
	at knot//net.minecraft.server.MinecraftServer.lambda$spin$0(MinecraftServer.java:310)
	at java.base/java.lang.Thread.run(Thread.java:1474)
[07:13:44] [Server thread/WARN]: Exception loading entity: 
java.lang.NullPointerException: Cannot read field "leaps" because "this.kind" is null
	at knot//net.beastsmp.entity.WildBeast.registerGoals(WildBeast.java:92)
	at knot//net.minecraft.world.entity.Mob.<init>(Mob.java:172)
	at knot//net.minecraft.world.entity.PathfinderMob.<init>(PathfinderMob.java:17)
	at knot//net.minecraft.world.entity.monster.Monster.<init>(Monster.java:32)
	at knot//net.beastsmp.entity.WildBeast.<init>(WildBeast.java:69)
	at knot//net.beastsmp.entity.ModEntities.lambda$static$2(ModEntities.java:64)
	at knot//net.minecraft.world.entity.EntityType.create(EntityType.java:294)
	at knot//net.minecraft.world.entity.EntityType.lambda$create$0(EntityType.java:298)
	at java.base/java.util.Optional.map(Optional.java:260)
	at knot//net.minecraft.world.entity.EntityType.create(EntityType.java:298)
	at knot//net.minecraft.world.entity.EntityType.loadStaticEntity(EntityType.java:397)
	at knot//net.minecraft.world.entity.EntityType.loadEntityRecursive(EntityType.java:362)
	at knot//net.minecraft.world.entity.EntityType.loadEntityRecursive(EntityType.java:347)
	at knot//net.minecraft.server.commands.SummonCommand.createEntity(SummonCommand.java:75)
	at knot//net.minecraft.server.commands.SummonCommand.spawnEntity(SummonCommand.java:94)
	at knot//net.minecraft.server.commands.SummonCommand.lambda$register$2(SummonCommand.java:54)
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
	at knot//net.minecraft.server.ServerFunctionManager.execute(ServerFunctionManager.java:71)
	at knot//net.minecraft.world.level.timers.FunctionCallback.lambda$handle$0(FunctionCallback.java:17)
	at java.base/java.util.Optional.ifPresent(Optional.java:178)
	at knot//net.minecraft.world.level.timers.FunctionCallback.handle(FunctionCallback.java:17)
	at knot//net.minecraft.world.level.timers.FunctionCallback.handle(FunctionCallback.java:9)
	at knot//net.minecraft.world.level.timers.TimerQueue.tick(TimerQueue.java:102)
	at knot//net.minecraft.server.level.ServerLevel.tickTime(ServerLevel.java:495)
	at knot//net.minecraft.server.level.ServerLevel.tick(ServerLevel.java:385)
	at knot//net.minecraft.server.MinecraftServer.tickChildren(MinecraftServer.java:1116)
	at knot//net.minecraft.server.MinecraftServer.tickServer(MinecraftServer.java:980)
	at knot//net.minecraft.server.dedicated.DedicatedServer.tickServer(DedicatedServer.java:278)
	at knot//net.minecraft.server.MinecraftServer.processPacketsAndTick(MinecraftServer.java:1013)
	at knot//net.minecraft.server.MinecraftServer.runServer(MinecraftServer.java:752)
	at knot//net.minecraft.server.MinecraftServer.lambda$spin$0(MinecraftServer.java:310)
	at java.base/java.lang.Thread.run(Thread.java:1474)
[07:13:54] [Server thread/WARN]: Exception loading entity: 
java.lang.NullPointerException: Cannot read field "leaps" because "this.kind" is null
	at knot//net.beastsmp.entity.WildBeast.registerGoals(WildBeast.java:92)
	at knot//net.minecraft.world.entity.Mob.<init>(Mob.java:172)
	at knot//net.minecraft.world.entity.PathfinderMob.<init>(PathfinderMob.java:17)
	at knot//net.minecraft.world.entity.monster.Monster.<init>(Monster.java:32)
	at knot//net.beastsmp.entity.WildBeast.<init>(WildBeast.java:69)
	at knot//net.beastsmp.entity.ModEntities.lambda$static$2(ModEntities.java:64)
	at knot//net.minecraft.world.entity.EntityType.create(EntityType.java:294)
	at knot//net.minecraft.world.entity.EntityType.lambda$create$0(EntityType.java:298)
	at java.base/java.util.Optional.map(Optional.java:260)
	at knot//net.minecraft.world.entity.EntityType.create(EntityType.java:298)
	at knot//net.minecraft.world.entity.EntityType.loadStaticEntity(EntityType.java:397)
	at knot//net.minecraft.world.entity.EntityType.loadEntityRecursive(EntityType.java:362)
	at knot//net.minecraft.world.entity.EntityType.loadEntityRecursive(EntityType.java:347)
	at knot//net.minecraft.server.commands.SummonCommand.createEntity(SummonCommand.java:75)
	at knot//net.minecraft.server.commands.SummonCommand.spawnEntity(SummonCommand.java:94)
	at knot//net.minecraft.server.commands.SummonCommand.lambda$register$2(SummonCommand.java:54)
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
	at knot//net.minecraft.server.ServerFunctionManager.execute(ServerFunctionManager.java:71)
	at knot//net.minecraft.world.level.timers.FunctionCallback.lambda$handle$0(FunctionCallback.java:17)
	at java.base/java.util.Optional.ifPresent(Optional.java:178)
	at knot//net.minecraft.world.level.timers.FunctionCallback.handle(FunctionCallback.java:17)
	at knot//net.minecraft.world.level.timers.FunctionCallback.handle(FunctionCallback.java:9)
	at knot//net.minecraft.world.level.timers.TimerQueue.tick(TimerQueue.java:102)
	at knot//net.minecraft.server.level.ServerLevel.tickTime(ServerLevel.java:495)
	at knot//net.minecraft.server.level.ServerLevel.tick(ServerLevel.java:385)
	at knot//net.minecraft.server.MinecraftServer.tickChildren(MinecraftServer.java:1116)
	at knot//net.minecraft.server.MinecraftServer.tickServer(MinecraftServer.java:980)
	at knot//net.minecraft.server.dedicated.DedicatedServer.tickServer(DedicatedServer.java:278)
	at knot//net.minecraft.server.MinecraftServer.processPacketsAndTick(MinecraftServer.java:1013)
	at knot//net.minecraft.server.MinecraftServer.runServer(MinecraftServer.java:752)
	at knot//net.minecraft.server.MinecraftServer.lambda$spin$0(MinecraftServer.java:310)
	at java.base/java.lang.Thread.run(Thread.java:1474)
[07:14:58] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[07:14:58] [RCON Client /127.0.0.1 #28/INFO]: Thread RCON Client /127.0.0.1 shutting down
[07:14:58] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[07:14:58] [RCON Client /127.0.0.1 #29/INFO]: Thread RCON Client /127.0.0.1 shutting down
[07:14:58] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[07:14:58] [RCON Client /127.0.0.1 #30/INFO]: Thread RCON Client /127.0.0.1 shutting down
[07:15:00] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[07:15:00] [Server thread/INFO]: MoonTester lost connection: Killed
[07:15:00] [Server thread/INFO]: System chat: MoonTester left the game
[07:15:00] [RCON Client /127.0.0.1 #31/INFO]: Thread RCON Client /127.0.0.1 shutting down
```
## Status
```
There are 1 of a max of 10 players online: [AFK] Farmbot
installed datapack: v10
```
## Last stormtalon/error log lines
```
[07:05:55] [Server thread/ERROR]: Please report this to mods in the stack-trace below!
java.lang.IllegalStateException
[07:11:04] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[07:11:04] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[07:11:04] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Multi-version packs cannot support minimum version of less than 15, since this will leave versions in range unable to load pack.
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[07:11:06] [Worker-Main-6/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/stairs.mcfunction, ignoring
[07:11:06] [Worker-Main-6/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/slab.mcfunction, ignoring
[07:11:06] [Worker-Main-6/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/click_effects.mcfunction, ignoring
[07:11:06] [Worker-Main-6/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/both.mcfunction, ignoring
[07:11:06] [Worker-Main-6/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/enable/global_sitting.mcfunction, ignoring
[07:11:06] [Worker-Main-6/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/enable/block_sitting.mcfunction, ignoring
[07:11:06] [Worker-Main-6/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/disable/global_sitting.mcfunction, ignoring
[07:11:06] [Worker-Main-6/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/disable/block_sitting.mcfunction, ignoring
[07:12:02] [Server thread/ERROR]: Some mod tried to create a chunk update packet, without the packet context present! This will cause issues!
[07:12:02] [Server thread/ERROR]: Please report this to mods in the stack-trace below!
java.lang.IllegalStateException
[07:12:38] [Server thread/WARN]: Exception loading entity: 
java.lang.NullPointerException: Cannot read field "leaps" because "this.kind" is null
[07:12:47] [Server thread/WARN]: Exception loading entity: 
java.lang.NullPointerException: Cannot read field "leaps" because "this.kind" is null
[07:12:57] [Server thread/WARN]: Exception loading entity: 
java.lang.NullPointerException: Cannot read field "leaps" because "this.kind" is null
[07:13:06] [Server thread/WARN]: Exception loading entity: 
java.lang.NullPointerException: Cannot read field "leaps" because "this.kind" is null
[07:13:16] [Server thread/WARN]: Exception loading entity: 
java.lang.NullPointerException: Cannot read field "leaps" because "this.kind" is null
[07:13:25] [Server thread/WARN]: Exception loading entity: 
java.lang.NullPointerException: Cannot read field "leaps" because "this.kind" is null
[07:13:35] [Server thread/WARN]: Exception loading entity: 
java.lang.NullPointerException: Cannot read field "leaps" because "this.kind" is null
[07:13:44] [Server thread/WARN]: Exception loading entity: 
java.lang.NullPointerException: Cannot read field "leaps" because "this.kind" is null
[07:13:54] [Server thread/WARN]: Exception loading entity: 
java.lang.NullPointerException: Cannot read field "leaps" because "this.kind" is null
```
