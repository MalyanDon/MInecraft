# Stormtalon server report
time: 2026-12-07 07:19:01 UTC  (12:49 IST)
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
Storage moon:dbg has the following contents: {lion: {item: {id: "minecraft:rabbit_hide", count: 1, components: {"minecraft:item_model": "minecraft:leather", "minecraft:custom_data": {wild: {lion_pelt: 1b}}, "minecraft:lore": [{italic: 0b, color: "gray", text: "Golden fur from the savanna."}], "minecraft:item_name": {color: "gold", text: "Lion Pelt"}}}, credit: 1, alive: 1, is_mod: 1, near_bot: 1, deaths: 0, drops: 2, dmg_x10: 204}, crocodile: {item: {id: "minecraft:turtle_scute", count: 3, components: {"minecraft:lore": [{italic: 0b, color: "gray", text: "Armoured hide. Four make swamp boots."}], "minecraft:item_name": {color: "dark_green", text: "Crocodile Scute"}, "minecraft:custom_data": {wild: {croc_scute: 1b}}}}, credit: 1, alive: 1, is_mod: 0, near_bot: 1, deaths: 0, drops: 2, dmg_x10: 160}, rhino: {item: {id: "minecraft:bone", count: 1, components: {"minecraft:item_model": "minecraft:goat_horn", "minecraft:custom_data": {wild: {rhino_horn: 1b}}, "minecraft:lore": [{italic: 0b, color: "gray", text: "Tip it on a spear."}], "minecraft:item_name": {color: "white", text: "Rhino Horn"}}}, credit: 1, alive: 1, is_mod: 1, near_bot: 1, deaths: 0, drops: 2, dmg_x10: 196}, hippo: {item: {id: "minecraft:bone", count: 1, components: {"minecraft:item_model": "minecraft:goat_horn", "minecraft:custom_data": {wild: {hippo_tusk: 1b}}, "minecraft:lore": [{italic: 0b, color: "gray", text: "Ivory-white and very heavy."}], "minecraft:item_name": {color: "white", text: "Hippo Tusk"}}}, credit: 1, alive: 1, is_mod: 1, near_bot: 1, deaths: 0, drops: 2, dmg_x10: 224}, tiger: {item: {id: "minecraft:mutton", count: 2, components: {"minecraft:item_name": "Tiger Shank"}}, credit: 1, alive: 1, is_mod: 1, near_bot: 1, deaths: 0, drops: 1, dmg_x10: 204}, lioness: {item: {id: "minecraft:arrow", count: 1}, credit: 1, alive: 1, is_mod: 1, near_bot: 0, deaths: 0, drops: 4, dmg_x10: 112}, gorilla: {item: {id: "minecraft:bone", count: 2}, credit: 1, alive: 1, is_mod: 1, near_bot: 0, deaths: 0, drops: 7, dmg_x10: 84}, shark: {item: {id: "minecraft:ghast_tear", count: 5, components: {"minecraft:lore": [{italic: 0b, color: "gray", text: "Serrated. Three of these make a fine blade."}], "minecraft:item_name": {color: "white", text: "Shark Tooth"}, "minecraft:custom_data": {wild: {shark_tooth: 1b}}}}, credit: 1, alive: 1, is_mod: 0, near_bot: 1, deaths: 0, drops: 2, dmg_x10: 180}, grizzly: {item: {id: "minecraft:porkchop", count: 2, components: {"minecraft:item_name": "Bear Haunch"}}, credit: 1, alive: 1, is_mod: 1, near_bot: 1, deaths: 0, drops: 1, dmg_x10: 176}, scorpion: {item: {id: "minecraft:flint", count: 1, components: {"minecraft:item_model": "minecraft:arrow", "minecraft:custom_data": {wild: {scorpion_stinger: 1b}}, "minecraft:lore": [{italic: 0b, color: "gray", text: "Handle with care."}], "minecraft:item_name": {color: "gold", text: "Scorpion Stinger"}}}, credit: 1, alive: 1, is_mod: 1, near_bot: 1, deaths: 0, drops: 1, dmg_x10: 176}, cobra: {credit: 1, alive: 1, is_mod: 1, near_bot: 1, deaths: 0, drops: 0, dmg_x10: 120}, kraken: {item: {id: "minecraft:cod", count: 3, components: {"minecraft:item_name": "Kraken Tentacle"}}, credit: 1, alive: 1, is_mod: 0, near_bot: 1, deaths: 0, drops: 2, dmg_x10: 92}}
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
[07:19:44] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[07:19:44] [RCON Client /127.0.0.1 #7/INFO]: Thread RCON Client /127.0.0.1 shutting down
[07:19:45] [Server thread/INFO]: MoonTester[local] logged in with entity id 723 at (3000.5, 150.0, 2990.5)
[07:19:45] [Server thread/INFO]: [Essential Commands] Loading PlayerData for player with uuid '85096a39-3837-3873-855f-0609cf53b0b7'.
[07:19:45] [Server thread/INFO]: System chat: MoonTester joined the game
[07:19:45] [Server thread/INFO]: [Essential Commands] Loading PlayerProfile for player with uuid '85096a39-3837-3873-855f-0609cf53b0b7'.
[07:19:45] [Server thread/INFO]: Not sending network capabilities to MoonTester as JamLib is not installed
[07:19:49] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[07:19:49] [RCON Client /127.0.0.1 #8/INFO]: Thread RCON Client /127.0.0.1 shutting down
[07:20:00] [Server thread/INFO]: System chat: MoonTester has reached the goal [Great White Shark Hunter]
[07:20:10] [Server thread/INFO]: System chat: MoonTester has completed the challenge [Kraken Hunter]
[07:20:19] [Server thread/INFO]: System chat: MoonTester has made the advancement [Crocodile Hunter]
[07:20:28] [Server thread/INFO]: System chat: MoonTester has made the advancement [Lion Hunter]
[07:20:37] [Server thread/INFO]: System chat: MoonTester has made the advancement [Lioness Hunter]
[07:20:47] [Server thread/INFO]: System chat: MoonTester has reached the goal [Tiger Hunter]
[07:20:56] [Server thread/INFO]: System chat: MoonTester has made the advancement [Hippopotamus Hunter]
[07:21:06] [Server thread/INFO]: System chat: MoonTester has reached the goal [Rhinoceros Hunter]
[07:21:15] [Server thread/INFO]: System chat: MoonTester has reached the goal [Grizzly Bear Hunter]
[07:21:25] [Server thread/INFO]: System chat: MoonTester has made the advancement [Gorilla Hunter]
[07:21:34] [Server thread/INFO]: System chat: MoonTester has made the advancement [King Cobra Hunter]
[07:21:44] [Server thread/INFO]: System chat: MoonTester has made the advancement [Giant Scorpion Hunter]
[07:22:39] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[07:22:39] [RCON Client /127.0.0.1 #9/INFO]: Thread RCON Client /127.0.0.1 shutting down
[07:22:39] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[07:22:39] [RCON Client /127.0.0.1 #10/INFO]: Thread RCON Client /127.0.0.1 shutting down
[07:22:39] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[07:22:39] [RCON Client /127.0.0.1 #11/INFO]: Thread RCON Client /127.0.0.1 shutting down
[07:22:42] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[07:22:42] [RCON Client /127.0.0.1 #12/INFO]: Thread RCON Client /127.0.0.1 shutting down
[07:22:42] [Server thread/INFO]: MoonTester lost connection: Killed
[07:22:42] [Server thread/INFO]: System chat: MoonTester left the game
```
## Status
```
There are 1 of a max of 10 players online: Farmbot
installed datapack: v10
```
## Last stormtalon/error log lines
```
[07:17:20] [main/WARN]: Error loading class: com/simibubi/create/content/kinetics/base/BlockBreakingKineticBlockEntity (java.lang.ClassNotFoundException: com/simibubi/create/content/kinetics/base/BlockBreakingKineticBlockEntity)
[07:17:35] [main/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[07:17:35] [main/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Multi-version packs cannot support minimum version of less than 15, since this will leave versions in range unable to load pack.
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[07:17:35] [main/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[07:17:35] [main/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Multi-version packs cannot support minimum version of less than 15, since this will leave versions in range unable to load pack.
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[07:17:35] [main/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[07:17:35] [main/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[07:17:35] [main/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Multi-version packs cannot support minimum version of less than 15, since this will leave versions in range unable to load pack.
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[07:17:41] [Worker-Main-1/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/stairs.mcfunction, ignoring
[07:17:41] [Worker-Main-1/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/slab.mcfunction, ignoring
[07:17:41] [Worker-Main-1/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/click_effects.mcfunction, ignoring
[07:17:41] [Worker-Main-1/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/both.mcfunction, ignoring
[07:17:41] [Worker-Main-1/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/enable/global_sitting.mcfunction, ignoring
[07:17:41] [Worker-Main-1/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/enable/block_sitting.mcfunction, ignoring
[07:17:41] [Worker-Main-1/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/disable/global_sitting.mcfunction, ignoring
[07:17:41] [Worker-Main-1/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/disable/block_sitting.mcfunction, ignoring
[07:17:50] [spark-monitoring-2-thread-1/INFO]: [STDERR]: Uncaught exception thrown in thread spark-monitoring-2-thread-1
[07:17:50] [spark-monitoring-2-thread-1/INFO]: [STDERR]: java.lang.NullPointerException: Cannot invoke "net.minecraft.server.players.PlayerList.getPlayers()" because the return value of "net.minecraft.server.MinecraftServer.getPlayerList()" is null
[07:18:21] [Server thread/ERROR]: Some mod tried to create a chunk update packet, without the packet context present! This will cause issues!
[07:18:21] [Server thread/ERROR]: Please report this to mods in the stack-trace below!
java.lang.IllegalStateException
```
