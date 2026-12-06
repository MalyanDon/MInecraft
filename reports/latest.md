# Stormtalon server report
time: 2026-12-06 05:26:01 UTC  (10:56 IST)
## Installed Moon v18 (sha1 412c502100939b587a6a25c77958d9e28ad769de), previous one backed up as Moon_Datapack-20261206-052604.zip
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
[05:26:04] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[05:26:04] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[05:26:04] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Multi-version packs cannot support minimum version of less than 15, since this will leave versions in range unable to load pack.
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
```
## Commands from requests/commands.txt
(waited 30 s)
> function moon:test/upgrade_outpost
```
Running function moon:test/upgrade_outpost
```
(waited 10 s)
> function moon:test/sat_fill
```
Running function moon:test/sat_fill
```
(waited 6 s)
> function moon:test/loot_report
```
Running function moon:test/loot_report
```
(waited 6 s)
> REFUSED (not on the Stormtalon allowlist): data get storage moon:dbg L
### log lines during these commands
```
[05:26:53] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[05:26:53] [RCON Client /127.0.0.1 #53/INFO]: Thread RCON Client /127.0.0.1 shutting down
[05:26:56] [Server thread/INFO]: Villager Villager['Medic Sato'/7820, l='ServerLevel[world]', x=892.50, y=56.00, z=557.50] died, message: 'Medic Sato was killed'
[05:26:56] [Server thread/INFO]: Villager Villager['Commander Vega'/7990, l='ServerLevel[world]', x=900.50, y=56.00, z=525.50] died, message: 'Commander Vega was killed'
[05:26:56] [Server thread/INFO]: Villager Villager['Engineer Haruto'/8007, l='ServerLevel[world]', x=924.21, y=56.00, z=520.50] died, message: 'Engineer Haruto was killed'
[05:26:56] [Server thread/INFO]: Villager Villager['Geologist Mara'/8010, l='ServerLevel[world]', x=927.73, y=56.00, z=519.69] died, message: 'Geologist Mara was killed'
[05:26:56] [Server thread/INFO]: Villager Villager['Quartermaster Okafor'/8008, l='ServerLevel[world]', x=938.61, y=56.00, z=522.40] died, message: 'Quartermaster Okafor was killed'
[05:26:56] [Server thread/INFO]: Villager Villager['Botanist Ines'/8009, l='ServerLevel[world]', x=928.15, y=56.00, z=520.61] died, message: 'Botanist Ines was killed'
[05:27:03] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[05:27:03] [RCON Client /127.0.0.1 #54/INFO]: Thread RCON Client /127.0.0.1 shutting down
[05:27:09] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[05:27:09] [RCON Client /127.0.0.1 #55/INFO]: Thread RCON Client /127.0.0.1 shutting down
```
## Status
```
There are 1 of a max of 10 players online: [AFK] Farmbot
installed datapack: v9
```
## Last stormtalon/error log lines
```
[05:23:07] [Worker-Main-10/ERROR]: Registry loading errors:
> Errors in registry minecraft:loot_table:
>> Errors in element moon:chests/cargo:
java.lang.IllegalStateException: Failed to parse moon:chests/cargo from pack file/Moon_Datapack.zip
Caused by: java.lang.IllegalStateException: Failed to parse either. First: No key functions in MapLike[{"type":"minecraft:sequence","modifiers":[{"type":"minecraft:set_count","count":{"type":"minecraft:uniform","min":1,"max":3}},{"type":"minecraft:set_components","components":{"minecraft:item_model":"minecraft:glass_bottle","minecraft:max_stack_size":16,"minecraft:item_name":{"text":"Oxygen Canister","color":"aqua"},"minecraft:custom_data":{"moon":{"o2":true}},"minecraft:lore":[{"text":"+5 minutes of oxygen","color":"gray","italic":false}]}}]}]; Second: Failed to parse either. First: Not a string: {"type":"minecraft:sequence","modifiers":[{"type":"minecraft:set_count","count":{"type":"minecraft:uniform","min":1,"max":3}},{"type":"minecraft:set_components","components":{"minecraft:item_model":"minecraft:glass_bottle","minecraft:max_stack_size":16,"minecraft:item_name":{"text":"Oxygen Canister","color":"aqua"},"minecraft:custom_data":{"moon":{"o2":true}},"minecraft:lore":[{"text":"+5 minutes of oxygen","color":"gray","italic":false}]}}]}; Second: Failed to parse either. First: Not a json array: {"type":"minecraft:sequence","modifiers":[{"type":"minecraft:set_count","count":{"type":"minecraft:uniform","min":1,"max":3}},{"type":"minecraft:set_components","components":{"minecraft:item_model":"minecraft:glass_bottle","minecraft:max_stack_size":16,"minecraft:item_name":{"text":"Oxygen Canister","color":"aqua"},"minecraft:custom_data":{"moon":{"o2":true}},"minecraft:lore":[{"text":"+5 minutes of oxygen","color":"gray","italic":false}]}}]}; Second: No key functions in MapLike[{"type":"minecraft:sequence","modifiers":[{"type":"minecraft:set_count","count":{"type":"minecraft:uniform","min":1,"max":3}},{"type":"minecraft:set_components","components":{"minecraft:item_model":"minecraft:glass_bottle","minecraft:max_stack_size":16,"minecraft:item_name":{"text":"Oxygen Canister","color":"aqua"},"minecraft:custom_data":{"moon":{"o2":true}},"minecraft:lore":[{"text":"+5 minutes of oxygen","color":"gray","italic":false}]}}]}]
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
>> Errors in element moon:chests/hangar:
java.lang.IllegalStateException: Failed to parse moon:chests/hangar from pack file/Moon_Datapack.zip
Caused by: java.lang.IllegalStateException: Failed to parse either. First: No key functions in MapLike[{"type":"minecraft:sequence","modifiers":[{"type":"minecraft:set_count","count":{"type":"minecraft:uniform","min":1,"max":2}},{"type":"minecraft:set_components","components":{"minecraft:item_model":"minecraft:glass_bottle","minecraft:max_stack_size":16,"minecraft:item_name":{"text":"Oxygen Canister","color":"aqua"},"minecraft:custom_data":{"moon":{"o2":true}},"minecraft:lore":[{"text":"+5 minutes of oxygen","color":"gray","italic":false}]}}]}]; Second: Failed to parse either. First: Not a string: {"type":"minecraft:sequence","modifiers":[{"type":"minecraft:set_count","count":{"type":"minecraft:uniform","min":1,"max":2}},{"type":"minecraft:set_components","components":{"minecraft:item_model":"minecraft:glass_bottle","minecraft:max_stack_size":16,"minecraft:item_name":{"text":"Oxygen Canister","color":"aqua"},"minecraft:custom_data":{"moon":{"o2":true}},"minecraft:lore":[{"text":"+5 minutes of oxygen","color":"gray","italic":false}]}}]}; Second: Failed to parse either. First: Not a json array: {"type":"minecraft:sequence","modifiers":[{"type":"minecraft:set_count","count":{"type":"minecraft:uniform","min":1,"max":2}},{"type":"minecraft:set_components","components":{"minecraft:item_model":"minecraft:glass_bottle","minecraft:max_stack_size":16,"minecraft:item_name":{"text":"Oxygen Canister","color":"aqua"},"minecraft:custom_data":{"moon":{"o2":true}},"minecraft:lore":[{"text":"+5 minutes of oxygen","color":"gray","italic":false}]}}]}; Second: No key functions in MapLike[{"type":"minecraft:sequence","modifiers":[{"type":"minecraft:set_count","count":{"type":"minecraft:uniform","min":1,"max":2}},{"type":"minecraft:set_components","components":{"minecraft:item_model":"minecraft:glass_bottle","minecraft:max_stack_size":16,"minecraft:item_name":{"text":"Oxygen Canister","color":"aqua"},"minecraft:custom_data":{"moon":{"o2":true}},"minecraft:lore":[{"text":"+5 minutes of oxygen","color":"gray","italic":false}]}}]}]; Unknown registry key in ResourceKey[minecraft:root / minecraft:item]: minecraft:chain
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
>> Errors in element moon:chests/quarters:
java.lang.IllegalStateException: Failed to parse moon:chests/quarters from pack file/Moon_Datapack.zip
Caused by: java.lang.IllegalStateException: Failed to parse either. First: No key functions in MapLike[{"type":"minecraft:sequence","modifiers":[{"type":"minecraft:set_count","count":{"type":"minecraft:uniform","min":1,"max":2}},{"type":"minecraft:set_components","components":{"minecraft:item_model":"minecraft:glass_bottle","minecraft:max_stack_size":16,"minecraft:item_name":{"text":"Oxygen Canister","color":"aqua"},"minecraft:custom_data":{"moon":{"o2":true}},"minecraft:lore":[{"text":"+5 minutes of oxygen","color":"gray","italic":false}]}}]}]; Second: Failed to parse either. First: Not a string: {"type":"minecraft:sequence","modifiers":[{"type":"minecraft:set_count","count":{"type":"minecraft:uniform","min":1,"max":2}},{"type":"minecraft:set_components","components":{"minecraft:item_model":"minecraft:glass_bottle","minecraft:max_stack_size":16,"minecraft:item_name":{"text":"Oxygen Canister","color":"aqua"},"minecraft:custom_data":{"moon":{"o2":true}},"minecraft:lore":[{"text":"+5 minutes of oxygen","color":"gray","italic":false}]}}]}; Second: Failed to parse either. First: Not a json array: {"type":"minecraft:sequence","modifiers":[{"type":"minecraft:set_count","count":{"type":"minecraft:uniform","min":1,"max":2}},{"type":"minecraft:set_components","components":{"minecraft:item_model":"minecraft:glass_bottle","minecraft:max_stack_size":16,"minecraft:item_name":{"text":"Oxygen Canister","color":"aqua"},"minecraft:custom_data":{"moon":{"o2":true}},"minecraft:lore":[{"text":"+5 minutes of oxygen","color":"gray","italic":false}]}}]}; Second: No key functions in MapLike[{"type":"minecraft:sequence","modifiers":[{"type":"minecraft:set_count","count":{"type":"minecraft:uniform","min":1,"max":2}},{"type":"minecraft:set_components","components":{"minecraft:item_model":"minecraft:glass_bottle","minecraft:max_stack_size":16,"minecraft:item_name":{"text":"Oxygen Canister","color":"aqua"},"minecraft:custom_data":{"moon":{"o2":true}},"minecraft:lore":[{"text":"+5 minutes of oxygen","color":"gray","italic":false}]}}]}]
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
>> Errors in element moon:chests/satellite:
java.lang.IllegalStateException: Failed to parse moon:chests/satellite from pack file/Moon_Datapack.zip
Caused by: java.lang.IllegalStateException: Failed to parse either. First: No key functions in MapLike[{"type":"minecraft:sequence","modifiers":[{"type":"minecraft:set_count","count":{"type":"minecraft:uniform","min":1,"max":3}},{"type":"minecraft:set_components","components":{"minecraft:item_model":"minecraft:glass_bottle","minecraft:max_stack_size":16,"minecraft:item_name":{"text":"Oxygen Canister","color":"aqua"},"minecraft:custom_data":{"moon":{"o2":true}},"minecraft:lore":[{"text":"+5 minutes of oxygen","color":"gray","italic":false}]}}]}]; Second: Failed to parse either. First: Not a string: {"type":"minecraft:sequence","modifiers":[{"type":"minecraft:set_count","count":{"type":"minecraft:uniform","min":1,"max":3}},{"type":"minecraft:set_components","components":{"minecraft:item_model":"minecraft:glass_bottle","minecraft:max_stack_size":16,"minecraft:item_name":{"text":"Oxygen Canister","color":"aqua"},"minecraft:custom_data":{"moon":{"o2":true}},"minecraft:lore":[{"text":"+5 minutes of oxygen","color":"gray","italic":false}]}}]}; Second: Failed to parse either. First: Not a json array: {"type":"minecraft:sequence","modifiers":[{"type":"minecraft:set_count","count":{"type":"minecraft:uniform","min":1,"max":3}},{"type":"minecraft:set_components","components":{"minecraft:item_model":"minecraft:glass_bottle","minecraft:max_stack_size":16,"minecraft:item_name":{"text":"Oxygen Canister","color":"aqua"},"minecraft:custom_data":{"moon":{"o2":true}},"minecraft:lore":[{"text":"+5 minutes of oxygen","color":"gray","italic":false}]}}]}; Second: No key functions in MapLike[{"type":"minecraft:sequence","modifiers":[{"type":"minecraft:set_count","count":{"type":"minecraft:uniform","min":1,"max":3}},{"type":"minecraft:set_components","components":{"minecraft:item_model":"minecraft:glass_bottle","minecraft:max_stack_size":16,"minecraft:item_name":{"text":"Oxygen Canister","color":"aqua"},"minecraft:custom_data":{"moon":{"o2":true}},"minecraft:lore":[{"text":"+5 minutes of oxygen","color":"gray","italic":false}]}}]}]
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
java.util.concurrent.CompletionException: net.minecraft.ReportedException: Registry Loading
	at java.base/java.util.concurrent.CompletableFuture.wrapInCompletionException(CompletableFuture.java:323)
Caused by: net.minecraft.ReportedException: Registry Loading
	at knot//net.minecraft.resources.RegistryDataLoader.logErrors(RegistryDataLoader.java:294)
Caused by: java.lang.IllegalStateException: Failed to load registries due to errors
[05:26:04] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[05:26:04] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[05:26:04] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Multi-version packs cannot support minimum version of less than 15, since this will leave versions in range unable to load pack.
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[05:26:06] [Worker-Main-12/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/stairs.mcfunction, ignoring
[05:26:06] [Worker-Main-12/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/slab.mcfunction, ignoring
[05:26:06] [Worker-Main-12/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/click_effects.mcfunction, ignoring
[05:26:06] [Worker-Main-12/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/both.mcfunction, ignoring
[05:26:06] [Worker-Main-12/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/enable/global_sitting.mcfunction, ignoring
[05:26:06] [Worker-Main-12/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/enable/block_sitting.mcfunction, ignoring
[05:26:06] [Worker-Main-12/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/disable/global_sitting.mcfunction, ignoring
[05:26:06] [Worker-Main-12/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/disable/block_sitting.mcfunction, ignoring
```
