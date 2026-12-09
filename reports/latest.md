# Stormtalon server report
time: 2026-12-09 09:41:01 UTC  (15:11 IST)
## Installed Moon v82 (sha1 4aea13585abd18ed580266f839611692dee5090b), previous one backed up as Moon_Datapack-20261209-094104.zip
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
[09:41:05] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[09:41:05] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[09:41:05] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Multi-version packs cannot support minimum version of less than 15, since this will leave versions in range unable to load pack.
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
```
## Installed Wild v18 (sha1 4a9e864b39baba70655218daa5d4f1927e64ccac)
```

```
### log after /reload
```
[09:41:24] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[09:41:24] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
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
Storage moon:dbg has the following contents: {r: {grilled_croc_tail_smoking: 1, scale_chestplate: 1, grizzly_helmet: 1, seared_shark_steak_smelting: 1, pride_chestplate: 1, pride_boots: 1, venom_fang: 1, hide_to_leather: 1, stalker_helmet: 1, stalker_boots: 1, grizzly_leggings: 1, savanna_steak_smelting: 1, grizzly_claws: 1, tusk_maul: 1, scale_leggings: 1, savanna_steak_campfire_cooking: 1, roast_bear_haunch_smoking: 1, ironhide_helmet: 1, horn_spear: 1, grilled_croc_tail_smelting: 1, grizzly_boots: 1, roast_bear_haunch_campfire_cooking: 1, stalker_chestplate: 1, shark_sword: 1, roast_bear_haunch_smelting: 1, ink_night_vision: 1, shark_fin_soup: 1, seared_shark_steak_smoking: 1, scale_boots: 1, ironhide_boots: 1, ironhide_leggings: 1, seared_shark_steak_campfire_cooking: 1, scale_helmet: 1, savanna_steak_smoking: 1, grilled_croc_tail_campfire_cooking: 1, ironhide_chestplate: 1, calamari_smoking: 1, calamari_smelting: 1, chitin_shield: 1, abyssal_trident: 1, grizzly_chestplate: 1, pride_helmet: 1, pride_leggings: 1, ink_to_dye: 1, stinger_arrows: 1, stalker_leggings: 1, calamari_campfire_cooking: 1}, first: {crocodile: "minecraft:turtle_scute", lion: "minecraft:rabbit_hide", rhino: "minecraft:bone", hippo: "minecraft:bone", tiger: "minecraft:rabbit_hide", gorilla: "minecraft:rabbit_hide", shark: "minecraft:ghast_tear", grizzly: "minecraft:flint", scorpion: "minecraft:flint", cobra: "minecraft:spider_eye", kraken: "minecraft:nautilus_shell"}, loot: {crocodile: 2, lion: 2, rhino: 2, hippo: 2, tiger: 2, gorilla: 1, shark: 2, grizzly: 2, scorpion: 1, cobra: 2, kraken: 2}}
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
Storage moon:dbg has the following contents: {lion: {item: {id: "minecraft:rabbit_hide", count: 1, components: {"minecraft:item_model": "minecraft:leather", "minecraft:custom_data": {wild: {lion_pelt: 1b}}, "minecraft:lore": [{italic: 0b, color: "gray", text: "Golden fur from the savanna."}], "minecraft:item_name": {color: "gold", text: "Lion Pelt"}}}, credit: 1, alive: 1, is_mod: 1, near_bot: 1, deaths: 0, drops: 2, dmg_x10: 94}, crocodile: {item: {id: "minecraft:turtle_scute", count: 1, components: {"minecraft:lore": [{italic: 0b, color: "gray", text: "Armoured hide. Four make swamp boots."}], "minecraft:item_name": {color: "dark_green", text: "Crocodile Scute"}, "minecraft:custom_data": {wild: {croc_scute: 1b}}}}, credit: 1, alive: 1, is_mod: 1, near_bot: 1, deaths: 0, drops: 2, dmg_x10: 196}, rhino: {item: {id: "minecraft:bone", count: 1, components: {"minecraft:item_model": "minecraft:goat_horn", "minecraft:custom_data": {wild: {rhino_horn: 1b}}, "minecraft:lore": [{italic: 0b, color: "gray", text: "Tip it on a spear."}], "minecraft:item_name": {color: "white", text: "Rhino Horn"}}}, credit: 1, alive: 1, is_mod: 1, near_bot: 0, deaths: 0, drops: 2, dmg_x10: 80}, hippo: {item: {id: "minecraft:bone", count: 2, components: {"minecraft:item_model": "minecraft:goat_horn", "minecraft:custom_data": {wild: {hippo_tusk: 1b}}, "minecraft:lore": [{italic: 0b, color: "gray", text: "Ivory-white and very heavy."}], "minecraft:item_name": {color: "white", text: "Hippo Tusk"}}}, credit: 1, alive: 1, is_mod: 1, near_bot: 0, deaths: 0, drops: 2, dmg_x10: 179}, tiger: {item: {id: "minecraft:rabbit_hide", count: 2, components: {"minecraft:item_model": "minecraft:leather", "minecraft:custom_data": {wild: {tiger_pelt: 1b}}, "minecraft:lore": [{italic: 0b, color: "gray", text: "Striped fur from the jungle."}], "minecraft:item_name": {color: "gold", text: "Tiger Pelt"}}}, credit: 1, alive: 1, is_mod: 1, near_bot: 1, deaths: 0, drops: 1, dmg_x10: 153}, lioness: {item: {id: "minecraft:mutton", count: 2, components: {"minecraft:item_name": "Lion Shank"}}, credit: 1, alive: 1, is_mod: 1, near_bot: 1, deaths: 0, drops: 1, dmg_x10: 119}, gorilla: {item: {id: "minecraft:rabbit_hide", count: 1, components: {"minecraft:item_model": "minecraft:gray_dye", "minecraft:custom_data": {wild: {silverback_fur: 1b}}, "minecraft:lore": [{italic: 0b, color: "gray", text: "From the jungle's king."}], "minecraft:item_name": {color: "gray", text: "Silverback Fur"}}}, credit: 1, alive: 1, is_mod: 1, near_bot: 0, deaths: 0, drops: 1, dmg_x10: 0}, shark: {item: {id: "minecraft:ghast_tear", count: 2, components: {"minecraft:lore": [{italic: 0b, color: "gray", text: "Serrated. Three of these make a fine blade."}], "minecraft:item_name": {color: "white", text: "Shark Tooth"}, "minecraft:custom_data": {wild: {shark_tooth: 1b}}}}, credit: 1, alive: 1, is_mod: 1, near_bot: 0, deaths: 0, drops: 2, dmg_x10: 114}, grizzly: {item: {id: "minecraft:flint", count: 2, components: {"minecraft:item_model": "minecraft:bone", "minecraft:custom_data": {wild: {bear_claw: 1b}}, "minecraft:lore": [{italic: 0b, color: "gray", text: "As long as your hand."}], "minecraft:item_name": {color: "white", text: "Grizzly Claw"}}}, credit: 1, alive: 1, is_mod: 1, near_bot: 0, deaths: 0, drops: 2, dmg_x10: 172}, scorpion: {credit: 1, alive: 1, is_mod: 1, near_bot: 1, deaths: 0, drops: 0, dmg_x10: 140}, cobra: {item: {id: "minecraft:spider_eye", count: 2, components: {"minecraft:item_model": "minecraft:prismarine_shard", "minecraft:custom_data": {wild: {cobra_fang: 1b}}, "minecraft:lore": [{italic: 0b, color: "gray", text: "Still drips venom."}], "minecraft:item_name": {color: "dark_green", text: "Cobra Fang"}}}, credit: 1, alive: 1, is_mod: 1, near_bot: 0, deaths: 0, drops: 2, dmg_x10: 0}, kraken: {item: {id: "minecraft:cod", count: 2, components: {"minecraft:item_name": "Kraken Tentacle"}}, credit: 1, alive: 1, is_mod: 1, near_bot: 1, deaths: 0, drops: 1, dmg_x10: 128}}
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
[09:42:11] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[09:42:11] [RCON Client /127.0.0.1 #9/INFO]: Thread RCON Client /127.0.0.1 shutting down
[09:42:11] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[09:42:11] [RCON Client /127.0.0.1 #10/INFO]: Thread RCON Client /127.0.0.1 shutting down
[09:42:11] [Server thread/INFO]: MoonTester[local] logged in with entity id 862 at (3000.5, 150.0, 2990.5)
[09:42:11] [Server thread/INFO]: [Essential Commands] Loading PlayerData for player with uuid '85096a39-3837-3873-855f-0609cf53b0b7'.
[09:42:11] [Server thread/INFO]: System chat: MoonTester joined the game
[09:42:11] [Server thread/INFO]: [Essential Commands] Loading PlayerProfile for player with uuid '85096a39-3837-3873-855f-0609cf53b0b7'.
[09:42:11] [Server thread/INFO]: Not sending network capabilities to MoonTester as JamLib is not installed
[09:42:16] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[09:42:16] [RCON Client /127.0.0.1 #11/INFO]: Thread RCON Client /127.0.0.1 shutting down
[09:42:19] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[09:42:19] [RCON Client /127.0.0.1 #12/INFO]: Thread RCON Client /127.0.0.1 shutting down
[09:42:19] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[09:42:19] [RCON Client /127.0.0.1 #13/INFO]: Thread RCON Client /127.0.0.1 shutting down
[09:42:19] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[09:42:20] [RCON Client /127.0.0.1 #14/INFO]: Thread RCON Client /127.0.0.1 shutting down
[09:42:29] [Server thread/INFO]: System chat: MoonTester has reached the goal [Great White Shark Hunter]
[09:42:39] [Server thread/INFO]: System chat: MoonTester has completed the challenge [Kraken Hunter]
[09:42:48] [Server thread/INFO]: System chat: MoonTester has made the advancement [Crocodile Hunter]
[09:42:58] [Server thread/INFO]: System chat: MoonTester has made the advancement [Lion Hunter]
[09:43:07] [Server thread/INFO]: System chat: MoonTester has made the advancement [Lioness Hunter]
[09:43:17] [Server thread/INFO]: System chat: MoonTester has reached the goal [Tiger Hunter]
[09:43:26] [Server thread/INFO]: System chat: MoonTester has made the advancement [Hippopotamus Hunter]
[09:43:36] [Server thread/INFO]: System chat: MoonTester has reached the goal [Rhinoceros Hunter]
[09:43:45] [Server thread/INFO]: System chat: MoonTester has reached the goal [Grizzly Bear Hunter]
[09:43:55] [Server thread/INFO]: System chat: MoonTester has made the advancement [Gorilla Hunter]
[09:44:04] [Server thread/INFO]: System chat: MoonTester has made the advancement [King Cobra Hunter]
[09:44:14] [Server thread/INFO]: System chat: MoonTester has made the advancement [Giant Scorpion Hunter]
[09:45:10] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[09:45:10] [RCON Client /127.0.0.1 #15/INFO]: Thread RCON Client /127.0.0.1 shutting down
[09:45:10] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[09:45:10] [RCON Client /127.0.0.1 #16/INFO]: Thread RCON Client /127.0.0.1 shutting down
[09:45:10] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[09:45:10] [RCON Client /127.0.0.1 #17/INFO]: Thread RCON Client /127.0.0.1 shutting down
[09:45:12] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[09:45:12] [Server thread/INFO]: MoonTester lost connection: Killed
[09:45:12] [Server thread/INFO]: System chat: MoonTester left the game
[09:45:12] [RCON Client /127.0.0.1 #18/INFO]: Thread RCON Client /127.0.0.1 shutting down
```
## Status
```
There are 1 of a max of 10 players online: Farmbot
installed datapack: v11
```
## Last stormtalon/error log lines
```
[09:38:22] [Server thread/ERROR]: Some mod tried to create a chunk update packet, without the packet context present! This will cause issues!
[09:38:22] [Server thread/ERROR]: Please report this to mods in the stack-trace below!
java.lang.IllegalStateException
[09:41:05] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[09:41:05] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[09:41:05] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Multi-version packs cannot support minimum version of less than 15, since this will leave versions in range unable to load pack.
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[09:41:09] [Worker-Main-2/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/stairs.mcfunction, ignoring
[09:41:09] [Worker-Main-2/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/slab.mcfunction, ignoring
[09:41:09] [Worker-Main-2/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/click_effects.mcfunction, ignoring
[09:41:09] [Worker-Main-2/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/both.mcfunction, ignoring
[09:41:09] [Worker-Main-2/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/enable/global_sitting.mcfunction, ignoring
[09:41:09] [Worker-Main-2/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/enable/block_sitting.mcfunction, ignoring
[09:41:09] [Worker-Main-2/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/disable/global_sitting.mcfunction, ignoring
[09:41:09] [Worker-Main-2/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/disable/block_sitting.mcfunction, ignoring
[09:41:24] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[09:41:24] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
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
```
