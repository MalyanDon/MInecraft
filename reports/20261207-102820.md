# Stormtalon server report
time: 2026-12-07 10:23:01 UTC  (15:53 IST)
## Commands from requests/commands.txt
(waited 40 s)
> list
```
There are 0 of a max of 10 players online: 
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
Storage moon:dbg has the following contents: {lion: {item: {id: "minecraft:rabbit_hide", count: 2, components: {"minecraft:item_model": "minecraft:leather", "minecraft:custom_data": {wild: {lion_pelt: 1b}}, "minecraft:lore": [{italic: 0b, color: "gray", text: "Golden fur from the savanna."}], "minecraft:item_name": {color: "gold", text: "Lion Pelt"}}}, credit: 1, alive: 1, is_mod: 1, near_bot: 1, deaths: 0, drops: 2, dmg_x10: 141}, crocodile: {credit: 1, alive: 1, is_mod: 1, near_bot: 0, deaths: 0, drops: 0, dmg_x10: 140}, rhino: {item: {id: "minecraft:bone", count: 1, components: {"minecraft:item_model": "minecraft:goat_horn", "minecraft:custom_data": {wild: {rhino_horn: 1b}}, "minecraft:lore": [{italic: 0b, color: "gray", text: "Tip it on a spear."}], "minecraft:item_name": {color: "white", text: "Rhino Horn"}}}, credit: 1, alive: 1, is_mod: 1, near_bot: 0, deaths: 0, drops: 2, dmg_x10: 120}, hippo: {item: {id: "minecraft:bone", count: 1, components: {"minecraft:item_model": "minecraft:goat_horn", "minecraft:custom_data": {wild: {hippo_tusk: 1b}}, "minecraft:lore": [{italic: 0b, color: "gray", text: "Ivory-white and very heavy."}], "minecraft:item_name": {color: "white", text: "Hippo Tusk"}}}, credit: 1, alive: 1, is_mod: 1, near_bot: 1, deaths: 0, drops: 2, dmg_x10: 188}, tiger: {item: {id: "minecraft:mutton", count: 3, components: {"minecraft:item_name": "Tiger Shank"}}, credit: 1, alive: 1, is_mod: 1, near_bot: 1, deaths: 0, drops: 1, dmg_x10: 275}, lioness: {item: {id: "minecraft:mutton", count: 3, components: {"minecraft:item_name": "Lion Shank"}}, credit: 1, alive: 1, is_mod: 1, near_bot: 1, deaths: 0, drops: 2, dmg_x10: 151}, gorilla: {item: {id: "minecraft:rabbit_hide", count: 2, components: {"minecraft:item_model": "minecraft:gray_dye", "minecraft:custom_data": {wild: {silverback_fur: 1b}}, "minecraft:lore": [{italic: 0b, color: "gray", text: "From the jungle's king."}], "minecraft:item_name": {color: "gray", text: "Silverback Fur"}}}, credit: 1, alive: 1, is_mod: 1, near_bot: 0, deaths: 0, drops: 1, dmg_x10: 0}, shark: {item: {id: "minecraft:cod", count: 3, components: {"minecraft:item_name": "Shark Steak"}}, credit: 1, alive: 1, is_mod: 1, near_bot: 0, deaths: 0, drops: 2, dmg_x10: 120}, grizzly: {item: {id: "minecraft:flint", count: 3, components: {"minecraft:item_model": "minecraft:bone", "minecraft:custom_data": {wild: {bear_claw: 1b}}, "minecraft:lore": [{italic: 0b, color: "gray", text: "As long as your hand."}], "minecraft:item_name": {color: "white", text: "Grizzly Claw"}}}, credit: 1, alive: 1, is_mod: 1, near_bot: 0, deaths: 0, drops: 2, dmg_x10: 136}, scorpion: {item: {id: "minecraft:flint", count: 1, components: {"minecraft:item_model": "minecraft:arrow", "minecraft:custom_data": {wild: {scorpion_stinger: 1b}}, "minecraft:lore": [{italic: 0b, color: "gray", text: "Handle with care."}], "minecraft:item_name": {color: "gold", text: "Scorpion Stinger"}}}, credit: 1, alive: 1, is_mod: 1, near_bot: 1, deaths: 0, drops: 1, dmg_x10: 169}, cobra: {credit: 1, alive: 1, is_mod: 1, near_bot: 1, deaths: 0, drops: 0, dmg_x10: 117}, kraken: {item: {id: "minecraft:nautilus_shell", count: 1, components: {"minecraft:lore": [{italic: 0b, color: "gray", text: "Hard as stone, sharp as glass."}], "minecraft:item_name": {color: "dark_purple", text: "Kraken Beak"}, "minecraft:custom_data": {wild: {kraken_beak: 1b}}}}, credit: 1, alive: 1, is_mod: 1, near_bot: 1, deaths: 0, drops: 2, dmg_x10: 181}}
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
[10:23:13] [Server thread/INFO]: BeastGamerX19 lost connection: Disconnected
[10:23:13] [Server thread/INFO]: System chat: BeastGamerX19 left the game
[10:23:25] [Server thread/INFO]: BeastGamerX19[/49.47.8.197:51900] logged in with entity id 2470 at (1514.7927337905223, 64.5, 1378.2376179143535)
[10:23:25] [Server thread/INFO]: [Essential Commands] Loading PlayerData for player with uuid '8f6014df-5e48-36f9-97ad-2e8ac7d40e3a'.
[10:23:25] [Server thread/INFO]: System chat: BeastGamerX19 joined the game
[10:23:25] [Server thread/INFO]: [Essential Commands] Loading PlayerProfile for player with uuid '8f6014df-5e48-36f9-97ad-2e8ac7d40e3a'.
[10:23:25] [Server thread/INFO]: Not sending network capabilities to BeastGamerX19 as JamLib is not installed
[10:23:29] [Server thread/INFO]: BeastGamerX19 lost connection: Disconnected
[10:23:29] [Server thread/INFO]: System chat: BeastGamerX19 left the game
[10:23:44] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[10:23:44] [RCON Client /127.0.0.1 #10/INFO]: Thread RCON Client /127.0.0.1 shutting down
[10:23:44] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[10:23:44] [RCON Client /127.0.0.1 #11/INFO]: Thread RCON Client /127.0.0.1 shutting down
[10:23:44] [Server thread/INFO]: BeastGamerX19[/49.47.8.197:42311] logged in with entity id 2641 at (1514.2531156279335, 64.5, 1378.9001442695558)
[10:23:44] [Server thread/INFO]: [Essential Commands] Loading PlayerData for player with uuid '8f6014df-5e48-36f9-97ad-2e8ac7d40e3a'.
[10:23:44] [Server thread/INFO]: System chat: BeastGamerX19 joined the game
[10:23:44] [Server thread/INFO]: [Essential Commands] Loading PlayerProfile for player with uuid '8f6014df-5e48-36f9-97ad-2e8ac7d40e3a'.
[10:23:44] [Server thread/INFO]: Not sending network capabilities to BeastGamerX19 as JamLib is not installed
[10:23:45] [Server thread/INFO]: MoonTester[local] logged in with entity id 2653 at (3000.5, 150.0, 2990.5)
[10:23:45] [Server thread/INFO]: [Essential Commands] Loading PlayerData for player with uuid '85096a39-3837-3873-855f-0609cf53b0b7'.
[10:23:45] [Server thread/INFO]: System chat: MoonTester joined the game
[10:23:45] [Server thread/INFO]: [Essential Commands] Loading PlayerProfile for player with uuid '85096a39-3837-3873-855f-0609cf53b0b7'.
[10:23:45] [Server thread/INFO]: Not sending network capabilities to MoonTester as JamLib is not installed
[10:23:49] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[10:23:50] [RCON Client /127.0.0.1 #12/INFO]: Thread RCON Client /127.0.0.1 shutting down
[10:23:59] [Server thread/INFO]: System chat: MoonTester has reached the goal [Great White Shark Hunter]
[10:24:09] [Server thread/INFO]: System chat: MoonTester has completed the challenge [Kraken Hunter]
[10:24:18] [Server thread/INFO]: System chat: MoonTester has made the advancement [Crocodile Hunter]
[10:24:28] [Server thread/INFO]: System chat: MoonTester has made the advancement [Lion Hunter]
[10:24:37] [Server thread/INFO]: System chat: MoonTester has made the advancement [Lioness Hunter]
[10:24:47] [Server thread/INFO]: System chat: MoonTester has reached the goal [Tiger Hunter]
[10:24:56] [Server thread/INFO]: System chat: MoonTester has made the advancement [Hippopotamus Hunter]
[10:25:06] [Server thread/INFO]: System chat: MoonTester has reached the goal [Rhinoceros Hunter]
[10:25:15] [Server thread/INFO]: System chat: MoonTester has reached the goal [Grizzly Bear Hunter]
[10:25:25] [Server thread/INFO]: System chat: MoonTester has made the advancement [Gorilla Hunter]
[10:25:34] [Server thread/INFO]: System chat: MoonTester has made the advancement [King Cobra Hunter]
[10:25:44] [Server thread/INFO]: System chat: MoonTester has made the advancement [Giant Scorpion Hunter]
[10:26:40] [Server thread/INFO]: BeastGamerX19 lost connection: Disconnected
[10:26:40] [Server thread/INFO]: System chat: BeastGamerX19 left the game
[10:26:50] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[10:26:50] [RCON Client /127.0.0.1 #13/INFO]: Thread RCON Client /127.0.0.1 shutting down
[10:26:50] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[10:26:50] [RCON Client /127.0.0.1 #14/INFO]: Thread RCON Client /127.0.0.1 shutting down
[10:26:50] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[10:26:50] [RCON Client /127.0.0.1 #15/INFO]: Thread RCON Client /127.0.0.1 shutting down
[10:26:52] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[10:26:52] [Server thread/INFO]: MoonTester lost connection: Killed
[10:26:52] [RCON Client /127.0.0.1 #16/INFO]: Thread RCON Client /127.0.0.1 shutting down
[10:26:52] [Server thread/INFO]: System chat: MoonTester left the game
```
## Safe restart: Moon v76;
Server is back up after 50 s.
### startup lines (moon / errors)
```
	- beastsmp 0.10.0
	- geckolib 5.5.7
[10:27:12] [main/WARN]: Error loading class: com/simibubi/create/content/kinetics/base/BlockBreakingKineticBlockEntity (java.lang.ClassNotFoundException: com/simibubi/create/content/kinetics/base/BlockBreakingKineticBlockEntity)
[10:27:24] [main/INFO]: [Beast SMP] creatures registered
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
com.google.gson.JsonParseException: Multi-version packs cannot support minimum version of less than 15, since this will leave versions in range unable to load pack.
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
com.google.gson.JsonParseException: Multi-version packs cannot support minimum version of less than 15, since this will leave versions in range unable to load pack.
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
com.google.gson.JsonParseException: Multi-version packs cannot support minimum version of less than 15, since this will leave versions in range unable to load pack.
[10:27:45] [main/ERROR]: Failed to load function moon:mob/mdrone/spawn_nobody
java.util.concurrent.CompletionException: java.lang.IllegalArgumentException: Whilst parsing command on line 2: Expected whitespace to end one argument, but found trailing data at position 503: ...cles:0b}]}<--[HERE]
	at java.base/java.util.concurrent.CompletableFuture.wrapInCompletionException(CompletableFuture.java:323)
Caused by: java.lang.IllegalArgumentException: Whilst parsing command on line 2: Expected whitespace to end one argument, but found trailing data at position 503: ...cles:0b}]}<--[HERE]
[10:27:45] [main/ERROR]: Failed to load function moon:mob/miner/spawn_nobody
java.util.concurrent.CompletionException: java.lang.IllegalArgumentException: Whilst parsing command on line 2: Expected whitespace to end one argument, but found trailing data at position 470: ...cles:0b}]}<--[HERE]
	at java.base/java.util.concurrent.CompletableFuture.wrapInCompletionException(CompletableFuture.java:323)
Caused by: java.lang.IllegalArgumentException: Whilst parsing command on line 2: Expected whitespace to end one argument, but found trailing data at position 470: ...cles:0b}]}<--[HERE]
[10:27:45] [main/ERROR]: Failed to load function moon:mob/wraith/spawn_nobody
java.util.concurrent.CompletionException: java.lang.IllegalArgumentException: Whilst parsing command on line 2: Expected whitespace to end one argument, but found trailing data at position 479: ...cles:0b}]}<--[HERE]
	at java.base/java.util.concurrent.CompletableFuture.wrapInCompletionException(CompletableFuture.java:323)
Caused by: java.lang.IllegalArgumentException: Whilst parsing command on line 2: Expected whitespace to end one argument, but found trailing data at position 479: ...cles:0b}]}<--[HERE]
[10:27:45] [main/ERROR]: Failed to load function moon:mob/spitter/spawn_nobody
java.util.concurrent.CompletionException: java.lang.IllegalArgumentException: Whilst parsing command on line 2: Expected whitespace to end one argument, but found trailing data at position 435: ...cles:0b}]}<--[HERE]
	at java.base/java.util.concurrent.CompletableFuture.wrapInCompletionException(CompletableFuture.java:323)
Caused by: java.lang.IllegalArgumentException: Whilst parsing command on line 2: Expected whitespace to end one argument, but found trailing data at position 435: ...cles:0b}]}<--[HERE]
[10:27:45] [main/ERROR]: Failed to load function moon:mob/sentinel/spawn_nobody
java.util.concurrent.CompletionException: java.lang.IllegalArgumentException: Whilst parsing command on line 2: Expected whitespace to end one argument, but found trailing data at position 488: ...cles:0b}]}<--[HERE]
	at java.base/java.util.concurrent.CompletableFuture.wrapInCompletionException(CompletableFuture.java:323)
Caused by: java.lang.IllegalArgumentException: Whilst parsing command on line 2: Expected whitespace to end one argument, but found trailing data at position 488: ...cles:0b}]}<--[HERE]
[10:27:48] [Server thread/INFO]: Done (1.379s)! For help, type "help"
[10:27:48] [Server thread/INFO]: Saving chunks for level 'ServerLevel[world]'/moon:moon
[10:27:49] [Server thread/INFO]: Possible world ids: worldbosses:worldbreaker,minecraft:overworld,moon:moon,minecraft:the_end,dubai:dubai,minecraft:the_nether
```
```
Clock moon:lunar is at 1840162 tick(s)
There are 1 of a max of 10 players online: Farmbot
```
## Status
```
There are 1 of a max of 10 players online: Farmbot
installed datapack: v10
```
## Last stormtalon/error log lines
```
[10:27:27] [main/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[10:27:27] [main/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[10:27:27] [main/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Multi-version packs cannot support minimum version of less than 15, since this will leave versions in range unable to load pack.
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[10:27:34] [Worker-Main-1/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/stairs.mcfunction, ignoring
[10:27:34] [Worker-Main-1/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/slab.mcfunction, ignoring
[10:27:34] [Worker-Main-1/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/click_effects.mcfunction, ignoring
[10:27:34] [Worker-Main-1/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/both.mcfunction, ignoring
[10:27:34] [Worker-Main-1/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/enable/global_sitting.mcfunction, ignoring
[10:27:34] [Worker-Main-1/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/enable/block_sitting.mcfunction, ignoring
[10:27:34] [Worker-Main-1/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/disable/global_sitting.mcfunction, ignoring
[10:27:34] [Worker-Main-1/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/disable/block_sitting.mcfunction, ignoring
[10:27:45] [main/ERROR]: Failed to load function moon:mob/mdrone/spawn_nobody
java.util.concurrent.CompletionException: java.lang.IllegalArgumentException: Whilst parsing command on line 2: Expected whitespace to end one argument, but found trailing data at position 503: ...cles:0b}]}<--[HERE]
	at java.base/java.util.concurrent.CompletableFuture.wrapInCompletionException(CompletableFuture.java:323)
Caused by: java.lang.IllegalArgumentException: Whilst parsing command on line 2: Expected whitespace to end one argument, but found trailing data at position 503: ...cles:0b}]}<--[HERE]
[10:27:45] [main/ERROR]: Failed to load function moon:mob/miner/spawn_nobody
java.util.concurrent.CompletionException: java.lang.IllegalArgumentException: Whilst parsing command on line 2: Expected whitespace to end one argument, but found trailing data at position 470: ...cles:0b}]}<--[HERE]
	at java.base/java.util.concurrent.CompletableFuture.wrapInCompletionException(CompletableFuture.java:323)
Caused by: java.lang.IllegalArgumentException: Whilst parsing command on line 2: Expected whitespace to end one argument, but found trailing data at position 470: ...cles:0b}]}<--[HERE]
[10:27:45] [main/ERROR]: Failed to load function moon:mob/wraith/spawn_nobody
java.util.concurrent.CompletionException: java.lang.IllegalArgumentException: Whilst parsing command on line 2: Expected whitespace to end one argument, but found trailing data at position 479: ...cles:0b}]}<--[HERE]
	at java.base/java.util.concurrent.CompletableFuture.wrapInCompletionException(CompletableFuture.java:323)
Caused by: java.lang.IllegalArgumentException: Whilst parsing command on line 2: Expected whitespace to end one argument, but found trailing data at position 479: ...cles:0b}]}<--[HERE]
[10:27:45] [main/ERROR]: Failed to load function moon:mob/spitter/spawn_nobody
java.util.concurrent.CompletionException: java.lang.IllegalArgumentException: Whilst parsing command on line 2: Expected whitespace to end one argument, but found trailing data at position 435: ...cles:0b}]}<--[HERE]
	at java.base/java.util.concurrent.CompletableFuture.wrapInCompletionException(CompletableFuture.java:323)
Caused by: java.lang.IllegalArgumentException: Whilst parsing command on line 2: Expected whitespace to end one argument, but found trailing data at position 435: ...cles:0b}]}<--[HERE]
[10:27:45] [main/ERROR]: Failed to load function moon:mob/sentinel/spawn_nobody
java.util.concurrent.CompletionException: java.lang.IllegalArgumentException: Whilst parsing command on line 2: Expected whitespace to end one argument, but found trailing data at position 488: ...cles:0b}]}<--[HERE]
	at java.base/java.util.concurrent.CompletableFuture.wrapInCompletionException(CompletableFuture.java:323)
Caused by: java.lang.IllegalArgumentException: Whilst parsing command on line 2: Expected whitespace to end one argument, but found trailing data at position 488: ...cles:0b}]}<--[HERE]
[10:28:11] [Server thread/ERROR]: Some mod tried to create a chunk update packet, without the packet context present! This will cause issues!
[10:28:11] [Server thread/ERROR]: Please report this to mods in the stack-trace below!
java.lang.IllegalStateException
```
