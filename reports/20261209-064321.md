# Stormtalon server report
time: 2026-12-09 06:40:02 UTC  (12:10 IST)
## Commands from requests/commands.txt
(waited 5 s)
> list
```
There are 1 of a max of 10 players online: Farmbot
```
> player MoonTester spawn at 3000 150 2990 facing 0 0 in moon:moon in survival
```

```
(waited 5 s)
> function moon:test/qa_wild
```
Running function moon:test/qa_wild
```
(waited 180 s)
> data get storage moon:dbg qa.wild
```
Storage moon:dbg has the following contents: {lion: {credit: 1, alive: 1, is_mod: 1, near_bot: 1, deaths: 0, drops: 0, dmg_x10: 218}, crocodile: {item: {id: "minecraft:turtle_scute", count: 3, components: {"minecraft:lore": [{italic: 0b, color: "gray", text: "Armoured hide. Four make swamp boots."}], "minecraft:item_name": {color: "dark_green", text: "Crocodile Scute"}, "minecraft:custom_data": {wild: {croc_scute: 1b}}}}, credit: 1, alive: 1, is_mod: 1, near_bot: 0, deaths: 0, drops: 2, dmg_x10: 121}, rhino: {item: {id: "minecraft:bone", count: 1, components: {"minecraft:item_model": "minecraft:goat_horn", "minecraft:custom_data": {wild: {rhino_horn: 1b}}, "minecraft:lore": [{italic: 0b, color: "gray", text: "Tip it on a spear."}], "minecraft:item_name": {color: "white", text: "Rhino Horn"}}}, credit: 1, alive: 1, is_mod: 1, near_bot: 1, deaths: 0, drops: 1, dmg_x10: 160}, hippo: {item: {id: "minecraft:bone", count: 2, components: {"minecraft:item_model": "minecraft:goat_horn", "minecraft:custom_data": {wild: {hippo_tusk: 1b}}, "minecraft:lore": [{italic: 0b, color: "gray", text: "Ivory-white and very heavy."}], "minecraft:item_name": {color: "white", text: "Hippo Tusk"}}}, credit: 1, alive: 1, is_mod: 1, near_bot: 1, deaths: 0, drops: 2, dmg_x10: 120}, tiger: {item: {id: "minecraft:rabbit_hide", count: 2, components: {"minecraft:item_model": "minecraft:leather", "minecraft:custom_data": {wild: {tiger_pelt: 1b}}, "minecraft:lore": [{italic: 0b, color: "gray", text: "Striped fur from the jungle."}], "minecraft:item_name": {color: "gold", text: "Tiger Pelt"}}}, credit: 1, alive: 1, is_mod: 1, near_bot: 1, deaths: 0, drops: 2, dmg_x10: 143}, lioness: {item: {id: "minecraft:rabbit_hide", count: 1, components: {"minecraft:item_model": "minecraft:leather", "minecraft:custom_data": {wild: {lion_pelt: 1b}}, "minecraft:lore": [{italic: 0b, color: "gray", text: "Golden fur from the savanna."}], "minecraft:item_name": {color: "gold", text: "Lion Pelt"}}}, credit: 1, alive: 1, is_mod: 1, near_bot: 1, deaths: 0, drops: 2, dmg_x10: 196}, gorilla: {item: {id: "minecraft:rabbit_hide", count: 1, components: {"minecraft:item_model": "minecraft:gray_dye", "minecraft:custom_data": {wild: {silverback_fur: 1b}}, "minecraft:lore": [{italic: 0b, color: "gray", text: "From the jungle's king."}], "minecraft:item_name": {color: "gray", text: "Silverback Fur"}}}, credit: 1, alive: 1, is_mod: 1, near_bot: 0, deaths: 0, drops: 1, dmg_x10: 0}, shark: {item: {id: "minecraft:ghast_tear", count: 3, components: {"minecraft:lore": [{italic: 0b, color: "gray", text: "Serrated. Three of these make a fine blade."}], "minecraft:item_name": {color: "white", text: "Shark Tooth"}, "minecraft:custom_data": {wild: {shark_tooth: 1b}}}}, credit: 1, alive: 1, is_mod: 1, near_bot: 1, deaths: 0, drops: 2, dmg_x10: 114}, grizzly: {credit: 1, alive: 1, is_mod: 1, near_bot: 1, deaths: 0, drops: 0, dmg_x10: 240}, scorpion: {item: {id: "minecraft:flint", count: 1, components: {"minecraft:item_model": "minecraft:arrow", "minecraft:custom_data": {wild: {scorpion_stinger: 1b}}, "minecraft:lore": [{italic: 0b, color: "gray", text: "Handle with care."}], "minecraft:item_name": {color: "gold", text: "Scorpion Stinger"}}}, credit: 1, alive: 1, is_mod: 1, near_bot: 1, deaths: 0, drops: 1, dmg_x10: 156}, cobra: {item: {id: "minecraft:spider_eye", count: 2, components: {"minecraft:item_model": "minecraft:prismarine_shard", "minecraft:custom_data": {wild: {cobra_fang: 1b}}, "minecraft:lore": [{italic: 0b, color: "gray", text: "Still drips venom."}], "minecraft:item_name": {color: "dark_green", text: "Cobra Fang"}}}, credit: 1, alive: 1, is_mod: 1, near_bot: 1, deaths: 0, drops: 1, dmg_x10: 105}, kraken: {item: {id: "minecraft:nautilus_shell", count: 1, components: {"minecraft:lore": [{italic: 0b, color: "gray", text: "Hard as stone, sharp as glass."}], "minecraft:item_name": {color: "dark_purple", text: "Kraken Beak"}, "minecraft:custom_data": {wild: {kraken_beak: 1b}}}}, credit: 1, alive: 1, is_mod: 1, near_bot: 1, deaths: 0, drops: 1, dmg_x10: 148}}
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
[06:40:10] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[06:40:10] [RCON Client /127.0.0.1 #7/INFO]: Thread RCON Client /127.0.0.1 shutting down
[06:40:10] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[06:40:10] [RCON Client /127.0.0.1 #8/INFO]: Thread RCON Client /127.0.0.1 shutting down
[06:40:11] [Server thread/INFO]: MoonTester[local] logged in with entity id 813 at (3000.5, 150.0, 2990.5)
[06:40:11] [Server thread/INFO]: [Essential Commands] Loading PlayerData for player with uuid '85096a39-3837-3873-855f-0609cf53b0b7'.
[06:40:11] [Server thread/INFO]: System chat: MoonTester joined the game
[06:40:11] [Server thread/INFO]: [Essential Commands] Loading PlayerProfile for player with uuid '85096a39-3837-3873-855f-0609cf53b0b7'.
[06:40:11] [Server thread/INFO]: Not sending network capabilities to MoonTester as JamLib is not installed
[06:40:15] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[06:40:15] [RCON Client /127.0.0.1 #9/INFO]: Thread RCON Client /127.0.0.1 shutting down
[06:40:25] [Server thread/INFO]: System chat: MoonTester has reached the goal [Great White Shark Hunter]
[06:40:34] [Server thread/INFO]: System chat: MoonTester has completed the challenge [Kraken Hunter]
[06:40:44] [Server thread/INFO]: System chat: MoonTester has made the advancement [Crocodile Hunter]
[06:40:53] [Server thread/INFO]: System chat: MoonTester has made the advancement [Lion Hunter]
[06:41:03] [Server thread/INFO]: System chat: MoonTester has made the advancement [Lioness Hunter]
[06:41:12] [Server thread/INFO]: System chat: MoonTester has reached the goal [Tiger Hunter]
[06:41:22] [Server thread/INFO]: System chat: MoonTester has made the advancement [Hippopotamus Hunter]
[06:41:31] [Server thread/INFO]: System chat: MoonTester has reached the goal [Rhinoceros Hunter]
[06:41:41] [Server thread/INFO]: System chat: MoonTester has reached the goal [Grizzly Bear Hunter]
[06:41:50] [Server thread/INFO]: System chat: MoonTester has made the advancement [Gorilla Hunter]
[06:42:00] [Server thread/INFO]: System chat: MoonTester has made the advancement [King Cobra Hunter]
[06:42:09] [Server thread/INFO]: System chat: MoonTester has made the advancement [Giant Scorpion Hunter]
[06:43:15] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[06:43:15] [RCON Client /127.0.0.1 #10/INFO]: Thread RCON Client /127.0.0.1 shutting down
[06:43:15] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[06:43:15] [RCON Client /127.0.0.1 #11/INFO]: Thread RCON Client /127.0.0.1 shutting down
[06:43:16] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[06:43:16] [RCON Client /127.0.0.1 #12/INFO]: Thread RCON Client /127.0.0.1 shutting down
[06:43:18] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[06:43:18] [RCON Client /127.0.0.1 #13/INFO]: Thread RCON Client /127.0.0.1 shutting down
[06:43:18] [Server thread/INFO]: MoonTester lost connection: Killed
[06:43:18] [Server thread/INFO]: System chat: MoonTester left the game
```
## Status
```
There are 1 of a max of 10 players online: Farmbot
installed datapack: v10
```
## Last stormtalon/error log lines
```
[06:37:20] [main/WARN]: Error loading class: com/simibubi/create/content/kinetics/base/BlockBreakingKineticBlockEntity (java.lang.ClassNotFoundException: com/simibubi/create/content/kinetics/base/BlockBreakingKineticBlockEntity)
[06:37:35] [main/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[06:37:35] [main/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Multi-version packs cannot support minimum version of less than 15, since this will leave versions in range unable to load pack.
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[06:37:35] [main/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[06:37:35] [main/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Multi-version packs cannot support minimum version of less than 15, since this will leave versions in range unable to load pack.
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[06:37:35] [main/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[06:37:35] [main/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[06:37:35] [main/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Multi-version packs cannot support minimum version of less than 15, since this will leave versions in range unable to load pack.
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[06:37:41] [Worker-Main-1/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/stairs.mcfunction, ignoring
[06:37:41] [Worker-Main-1/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/slab.mcfunction, ignoring
[06:37:41] [Worker-Main-1/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/click_effects.mcfunction, ignoring
[06:37:41] [Worker-Main-1/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/both.mcfunction, ignoring
[06:37:41] [Worker-Main-1/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/enable/global_sitting.mcfunction, ignoring
[06:37:41] [Worker-Main-1/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/enable/block_sitting.mcfunction, ignoring
[06:37:41] [Worker-Main-1/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/disable/global_sitting.mcfunction, ignoring
[06:37:41] [Worker-Main-1/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/disable/block_sitting.mcfunction, ignoring
[06:38:20] [Server thread/ERROR]: Some mod tried to create a chunk update packet, without the packet context present! This will cause issues!
[06:38:20] [Server thread/ERROR]: Please report this to mods in the stack-trace below!
java.lang.IllegalStateException
```
