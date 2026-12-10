# Stormtalon server report
time: 2026-12-10 17:42:01 UTC  (23:12 IST)
## Installed Moon v85 (sha1 743f036ea25a28ebf0396e45af1074cb55a67478), previous one backed up as Moon_Datapack-20261210-174205.zip
**Moon v85 changes the dimension/terrain: a safe restart is queued (runs when no real players are online).**
```
Reloading!Reload failed; keeping old data
```
### log after /reload
```
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[17:42:07] [Server thread/ERROR]: Couldn't load tag moon:on_lunar_vault_maps as it is missing following references: moon:lunar_vault (from file/Moon_Datapack.zip)
[17:42:07] [Server thread/ERROR]: Couldn't load tag wild:on_beast_warren_maps as it is missing following references: wild:beast_warren (from file/Moon_Datapack.zip)
[17:42:07] [Server thread/ERROR]: Couldn't load tag wild:on_hollow_crypt_maps as it is missing following references: wild:hollow_crypt (from file/Moon_Datapack.zip)
[17:42:09] [Worker-Main-2/ERROR]: Registry loading errors:
> Errors in registry minecraft:item_modifier:
>> Errors in element moon:dng/chart_keep:
java.lang.IllegalStateException: Failed to parse moon:dng/chart_keep from pack file/Moon_Datapack.zip
Caused by: java.lang.IllegalStateException: Not a JSON object: [{"type":"minecraft:exploration_map","decoration":"minecraft:red_x","destination":"#wild:on_hollow_crypt_maps","search_radius":100,"skip_existing_chunks":true,"zoom":2},{"type":"minecraft:set_components","components":{"minecraft:item_name":{"text":"Hollow Crypt Chart","color":"dark_aqua"}}}]
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
>> Errors in element moon:dng/chart_lunar:
java.lang.IllegalStateException: Failed to parse moon:dng/chart_lunar from pack file/Moon_Datapack.zip
Caused by: java.lang.IllegalStateException: Not a JSON object: [{"type":"minecraft:exploration_map","decoration":"minecraft:red_x","destination":"#moon:on_lunar_vault_maps","search_radius":100,"skip_existing_chunks":true,"zoom":2},{"type":"minecraft:set_components","components":{"minecraft:item_name":{"text":"Lunar Vault Chart","color":"light_purple"}}}]
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
>> Errors in element moon:dng/chart_warren:
java.lang.IllegalStateException: Failed to parse moon:dng/chart_warren from pack file/Moon_Datapack.zip
Caused by: java.lang.IllegalStateException: Not a JSON object: [{"type":"minecraft:exploration_map","decoration":"minecraft:red_x","destination":"#wild:on_beast_warren_maps","search_radius":100,"skip_existing_chunks":true,"zoom":2},{"type":"minecraft:set_components","components":{"minecraft:item_name":{"text":"Beast Warren Chart","color":"gold"}}}]
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
> Errors in registry minecraft:loot_table:
>> Errors in element moon:dng/keep_chest:
java.lang.IllegalStateException: Failed to parse moon:dng/keep_chest from pack file/Moon_Datapack.zip
Caused by: java.lang.IllegalStateException: Missing tag: 'wild:on_hollow_crypt_maps' in 'minecraft:worldgen/structure'; Missing tag: 'wild:on_beast_warren_maps' in 'minecraft:worldgen/structure'
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
>> Errors in element moon:dng/keep_treasure:
java.lang.IllegalStateException: Failed to parse moon:dng/keep_treasure from pack file/Moon_Datapack.zip
Caused by: java.lang.IllegalStateException: Missing tag: 'wild:on_beast_warren_maps' in 'minecraft:worldgen/structure'
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
>> Errors in element moon:dng/lunar_chest:
java.lang.IllegalStateException: Failed to parse moon:dng/lunar_chest from pack file/Moon_Datapack.zip
Caused by: java.lang.IllegalStateException: Missing tag: 'moon:on_lunar_vault_maps' in 'minecraft:worldgen/structure'
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
>> Errors in element moon:dng/lunar_treasure:
java.lang.IllegalStateException: Failed to parse moon:dng/lunar_treasure from pack file/Moon_Datapack.zip
Caused by: java.lang.IllegalStateException: Missing tag: 'moon:on_lunar_vault_maps' in 'minecraft:worldgen/structure'
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
>> Errors in element moon:dng/vault_keep:
java.lang.IllegalStateException: Failed to parse moon:dng/vault_keep from pack file/Moon_Datapack.zip
Caused by: java.lang.IllegalStateException: Missing tag: 'moon:on_lunar_vault_maps' in 'minecraft:worldgen/structure'
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
>> Errors in element moon:dng/vault_lunar:
java.lang.IllegalStateException: Failed to parse moon:dng/vault_lunar from pack file/Moon_Datapack.zip
Caused by: java.lang.IllegalStateException: Missing tag: 'wild:on_beast_warren_maps' in 'minecraft:worldgen/structure'
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
>> Errors in element moon:dng/vault_warren:
java.lang.IllegalStateException: Failed to parse moon:dng/vault_warren from pack file/Moon_Datapack.zip
Caused by: java.lang.IllegalStateException: Missing tag: 'wild:on_hollow_crypt_maps' in 'minecraft:worldgen/structure'
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
>> Errors in element moon:dng/warren_chest:
java.lang.IllegalStateException: Failed to parse moon:dng/warren_chest from pack file/Moon_Datapack.zip
Caused by: java.lang.IllegalStateException: Missing tag: 'wild:on_beast_warren_maps' in 'minecraft:worldgen/structure'; Missing tag: 'wild:on_hollow_crypt_maps' in 'minecraft:worldgen/structure'
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
>> Errors in element moon:dng/warren_treasure:
java.lang.IllegalStateException: Failed to parse moon:dng/warren_treasure from pack file/Moon_Datapack.zip
Caused by: java.lang.IllegalStateException: Missing tag: 'wild:on_hollow_crypt_maps' in 'minecraft:worldgen/structure'
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
java.util.concurrent.CompletionException: net.minecraft.ReportedException: Registry Loading
	at java.base/java.util.concurrent.CompletableFuture.wrapInCompletionException(CompletableFuture.java:323)
Caused by: net.minecraft.ReportedException: Registry Loading
	at knot//net.minecraft.resources.RegistryDataLoader.logErrors(RegistryDataLoader.java:294)
Caused by: java.lang.IllegalStateException: Failed to load registries due to errors
```
## Installed Wild v28 (sha1 5653f44749e8aa50c89e9d4ae6a0b7cd6027bfe5)
```
Reloading!Reload failed; keeping old data
```
### log after /reload
```
java.lang.IllegalStateException: Failed to parse moon:dng/keep_chest from pack file/Moon_Datapack.zip
Caused by: java.lang.IllegalStateException: Missing tag: 'wild:on_hollow_crypt_maps' in 'minecraft:worldgen/structure'; Missing tag: 'wild:on_beast_warren_maps' in 'minecraft:worldgen/structure'
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
>> Errors in element moon:dng/keep_treasure:
java.lang.IllegalStateException: Failed to parse moon:dng/keep_treasure from pack file/Moon_Datapack.zip
Caused by: java.lang.IllegalStateException: Missing tag: 'wild:on_beast_warren_maps' in 'minecraft:worldgen/structure'
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
>> Errors in element moon:dng/lunar_chest:
java.lang.IllegalStateException: Failed to parse moon:dng/lunar_chest from pack file/Moon_Datapack.zip
Caused by: java.lang.IllegalStateException: Missing tag: 'moon:on_lunar_vault_maps' in 'minecraft:worldgen/structure'
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
>> Errors in element moon:dng/lunar_treasure:
java.lang.IllegalStateException: Failed to parse moon:dng/lunar_treasure from pack file/Moon_Datapack.zip
Caused by: java.lang.IllegalStateException: Missing tag: 'moon:on_lunar_vault_maps' in 'minecraft:worldgen/structure'
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
>> Errors in element moon:dng/vault_keep:
java.lang.IllegalStateException: Failed to parse moon:dng/vault_keep from pack file/Moon_Datapack.zip
Caused by: java.lang.IllegalStateException: Missing tag: 'moon:on_lunar_vault_maps' in 'minecraft:worldgen/structure'
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
>> Errors in element moon:dng/vault_lunar:
java.lang.IllegalStateException: Failed to parse moon:dng/vault_lunar from pack file/Moon_Datapack.zip
Caused by: java.lang.IllegalStateException: Missing tag: 'wild:on_beast_warren_maps' in 'minecraft:worldgen/structure'
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
>> Errors in element moon:dng/vault_warren:
java.lang.IllegalStateException: Failed to parse moon:dng/vault_warren from pack file/Moon_Datapack.zip
Caused by: java.lang.IllegalStateException: Missing tag: 'wild:on_hollow_crypt_maps' in 'minecraft:worldgen/structure'
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
>> Errors in element moon:dng/warren_chest:
java.lang.IllegalStateException: Failed to parse moon:dng/warren_chest from pack file/Moon_Datapack.zip
Caused by: java.lang.IllegalStateException: Missing tag: 'wild:on_beast_warren_maps' in 'minecraft:worldgen/structure'; Missing tag: 'wild:on_hollow_crypt_maps' in 'minecraft:worldgen/structure'
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
>> Errors in element moon:dng/warren_treasure:
java.lang.IllegalStateException: Failed to parse moon:dng/warren_treasure from pack file/Moon_Datapack.zip
Caused by: java.lang.IllegalStateException: Missing tag: 'wild:on_hollow_crypt_maps' in 'minecraft:worldgen/structure'
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
java.util.concurrent.CompletionException: net.minecraft.ReportedException: Registry Loading
	at java.base/java.util.concurrent.CompletableFuture.wrapInCompletionException(CompletableFuture.java:323)
Caused by: net.minecraft.ReportedException: Registry Loading
	at knot//net.minecraft.resources.RegistryDataLoader.logErrors(RegistryDataLoader.java:294)
Caused by: java.lang.IllegalStateException: Failed to load registries due to errors
```
## Safe restart: Moon v85;
**Server did not come back within 6 minutes - rolling back the Moon pack and restarting again.**
restored /opt/minecraft/backups/stormtalon-auto/Moon_Datapack-20261210-174205.zip
### last 80 log lines
```
	   |-- polymer-sound-patcher 0.18.7+26.3
	   \-- polymer-virtual-entity 0.18.7+26.3
	        \-- polymer-common 0.18.7+26.3
	- potionstacking 1.1.5-26.3
	- puzzleslib 26.3.18
	- quickcure 1.1.0
	- rightclickharvest 4.7.0+26.3.x
	- scalablelux 0.3.0-alpha.0.6+26.3
	- serverbackpacks 1.6+26.3
	   |-- server_translations_api 3.2.0+26.3
	   \-- sgui 2.2.0+26.3
	- servercore 1.5.21+26.3
	   |-- org_yaml_snakeyaml 2.7
	   |-- placeholder-api 3.2.0+26.3
	   |-- space_arim_dazzleconf_dazzleconf-core 1.3.0-M2
	   \-- space_arim_dazzleconf_dazzleconf-ext-snakeyaml 1.3.0-M2
	- servux 0.12.3
	- skinrestorer 2.11.1+26.3-fabric
	   \-- org_mineskin_java-client 3.4.0
	- spark 1.10.187
	   \-- fabric-permissions-api-v0 0.7.0
	- styledplayerlist 3.13.0+26.3
	   |-- placeholder-api 3.2.0+26.3
	   |-- player-data-api 0.11.0+26.2
	   \-- predicate-api 0.10.0+26.3
	- the-block-keeps-ticking 1.3.0
	- universal-graves 3.13.0+26.3
	   |-- common-protection-api 2.0.0
	   |-- placeholder-api 3.2.0+26.3
	   |-- predicate-api 0.10.0+26.3
	   |-- server_translations_api 3.2.0+26.3
	   \-- sgui 2.2.0+26.3
	- veinminer 2.13.1
	   |-- de_miraculixx_core 2.13.1
	   |-- de_miraculixx_veinminer-common 2.13.1
	   \-- fabric-permissions-api-v0 0.7.0
	- worldbosses 2.1.0
	- yet_another_config_lib_v3 3.9.7+26.3-fabric
	   |-- org_quiltmc_parsers_gson 0.2.1
	   \-- org_quiltmc_parsers_json 0.2.1
[17:54:23] [main/INFO]: SpongePowered MIXIN Subsystem Version=0.8.7 Source=file:/opt/minecraft/libraries/net/fabricmc/sponge-mixin/0.17.5+mixin.0.8.7/sponge-mixin-0.17.5+mixin.0.8.7.jar Service=Knot/Fabric Env=SERVER
[17:54:24] [main/INFO]: Initializing com.ishland.c2me.base.mixin
[17:54:24] [main/INFO]: CPU name: Neoverse-N1
[17:54:24] [main/INFO]: Detected 2 available physical CPUs, 2 available logical CPUs
[17:54:24] [main/INFO]: Detected 2 available physical CPUs, 2 available logical CPUs
[17:54:24] [main/INFO]: Global Executor Parallelism: 1 configured, 1 evaluated, 1 default evaluated
[17:54:24] [main/INFO]: Initializing com.ishland.c2me.fixes.chunkio.threading_issues.mixin
[17:54:24] [main/INFO]: Initializing com.ishland.c2me.fixes.general.threading_issues.mixin
[17:54:24] [main/INFO]: Initializing com.ishland.c2me.fixes.worldgen.threading_issues.mixin
[17:54:24] [main/INFO]: Initializing com.ishland.c2me.fixes.worldgen.vanilla_bugs.mixin
[17:54:24] [main/INFO]: Initializing com.ishland.c2me.notickvd.mixin
[17:54:24] [main/INFO]: Initializing com.ishland.c2me.opts.allocs.mixin
[17:54:24] [main/INFO]: Initializing com.ishland.c2me.opts.chunkio.mixin
[17:54:24] [main/INFO]: Initializing com.ishland.c2me.opts.math.mixin
[17:54:24] [main/INFO]: Initializing com.ishland.c2me.opts.natives_math.mixin
[17:54:24] [main/WARN]: Cannot find native library linux-aarch_64-libc2me-opts-natives-math.so, possibly unsupported platform for native acceleration
[17:54:24] [main/INFO]: Disabling com.ishland.c2me.opts.natives_math.mixin
[17:54:24] [main/INFO]: Initializing com.ishland.c2me.opts.scheduling.mixin
[17:54:24] [main/INFO]: Initializing com.ishland.c2me.opts.worldgen.general.mixin
[17:54:24] [main/INFO]: Initializing com.ishland.c2me.opts.worldgen.vanilla.mixin
[17:54:24] [main/INFO]: Initializing com.ishland.c2me.rewrites.chunk_serializer.mixin
[17:54:24] [main/INFO]: Disabling config ioSystem.gcFreeChunkSerializer: Incompatible with architectury@22.0.5 (*) (defined in c2me)
[17:54:24] [main/INFO]: Disabling com.ishland.c2me.rewrites.chunk_serializer.mixin
[17:54:24] [main/INFO]: Initializing com.ishland.c2me.rewrites.chunksystem.mixin
[17:54:24] [main/INFO]: Initializing com.ishland.c2me.rewrites.chunkio.mixin
[17:54:24] [main/INFO]: Initializing com.ishland.c2me.server.utils.mixin
[17:54:24] [main/INFO]: Initializing com.ishland.c2me.threading.lighting.mixin
[17:54:24] [main/INFO]: Loaded configuration file for Lithium: 170 options available, 0 override(s) found.
[17:54:24] [main/WARN]: Reference map 'potionstacking.refmap.json' for potionstacking.mixins.json could not be read. If this is a development environment you can ignore this message
[17:54:24] [main/WARN]: Reference map 'skinrestorer.refmap.json' for skinrestorer.mixins.json could not be read. If this is a development environment you can ignore this message
[17:54:24] [main/WARN]: Reference map 'skinrestorer.refmap.json' for skinrestorer.fabric.mixins.json could not be read. If this is a development environment you can ignore this message
[17:54:24] [main/WARN]: Reference map 'yet_another_config_lib_v3.refmap.json' for yacl.mixins.json could not be read. If this is a development environment you can ignore this message
[17:54:24] [main/WARN]: Reference map 'yet_another_config_lib_v3.refmap.json' for yacl-fabric.mixins.json could not be read. If this is a development environment you can ignore this message
[17:54:26] [main/WARN]: Error loading class: com/simibubi/create/content/kinetics/base/BlockBreakingKineticBlockEntity (java.lang.ClassNotFoundException: com/simibubi/create/content/kinetics/base/BlockBreakingKineticBlockEntity)
[17:54:26] [main/INFO]: Initializing MixinExtras via com.llamalad7.mixinextras.service.MixinExtrasServiceImpl(version=0.5.5).
[17:54:30] [main/WARN]: Method overwrite conflict for getClimateSettings in architectury.mixins.json:BiomeAccessor from mod architectury, previously written by carpet.mixins.Biome_scarpetMixin. Skipping method.
[17:54:37] [main/INFO]: Successfully initialized antixray for fabric
[17:54:37] [main/INFO]: [Beast SMP] creatures registered
[17:54:37] [main/INFO]: Loading Collective version 8.86.
[17:54:37] [main/INFO]: [EssentialCommands]: Mod Load Initiated.
```
## Status
```
connect failed: [Errno 111] Connection refused
installed datapack: v11
```
## Last stormtalon/error log lines
```
[17:54:26] [main/WARN]: Error loading class: com/simibubi/create/content/kinetics/base/BlockBreakingKineticBlockEntity (java.lang.ClassNotFoundException: com/simibubi/create/content/kinetics/base/BlockBreakingKineticBlockEntity)
```
