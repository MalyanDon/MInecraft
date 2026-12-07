# Stormtalon server report
time: 2026-12-07 06:59:01 UTC  (12:29 IST)
## Installed Moon v69 (sha1 48173fcd631300d5b13df55cc921286d9c7b9628), previous one backed up as Moon_Datapack-20261207-065905.zip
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
[06:59:05] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[06:59:05] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[06:59:05] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Multi-version packs cannot support minimum version of less than 15, since this will leave versions in range unable to load pack.
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
```
## Installed Wild v14 (sha1 1c8a81ea672a9f1d5b828bcb6610d3e2b85c0499)
```
Reloading!Reload failed; keeping old data
```
### log after /reload
```
java.lang.IllegalStateException: Failed to parse wild:kill/cobra from pack file/Wild_Datapack.zip
Caused by: java.lang.IllegalStateException: Unknown registry key in ResourceKey[minecraft:root / minecraft:loot_condition_type]: beastsmp:cobra missed input: {"m":{"trigger":"minecraft:player_killed_entity","conditions":{"entity":{"type":"beastsmp:cobra"}}}}
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
>> Errors in element wild:kill/gorilla:
java.lang.IllegalStateException: Failed to parse wild:kill/gorilla from pack file/Wild_Datapack.zip
Caused by: java.lang.IllegalStateException: Unknown registry key in ResourceKey[minecraft:root / minecraft:loot_condition_type]: beastsmp:gorilla missed input: {"m":{"trigger":"minecraft:player_killed_entity","conditions":{"entity":{"type":"beastsmp:gorilla"}}}}
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
>> Errors in element wild:kill/grizzly:
java.lang.IllegalStateException: Failed to parse wild:kill/grizzly from pack file/Wild_Datapack.zip
Caused by: java.lang.IllegalStateException: Unknown registry key in ResourceKey[minecraft:root / minecraft:loot_condition_type]: beastsmp:grizzly missed input: {"m":{"trigger":"minecraft:player_killed_entity","conditions":{"entity":{"type":"beastsmp:grizzly"}}}}
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
>> Errors in element wild:kill/hippo:
java.lang.IllegalStateException: Failed to parse wild:kill/hippo from pack file/Wild_Datapack.zip
Caused by: java.lang.IllegalStateException: Unknown registry key in ResourceKey[minecraft:root / minecraft:loot_condition_type]: beastsmp:hippo missed input: {"m":{"trigger":"minecraft:player_killed_entity","conditions":{"entity":{"type":"beastsmp:hippo"}}}}
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
>> Errors in element wild:kill/lion:
java.lang.IllegalStateException: Failed to parse wild:kill/lion from pack file/Wild_Datapack.zip
Caused by: java.lang.IllegalStateException: Unknown registry key in ResourceKey[minecraft:root / minecraft:loot_condition_type]: beastsmp:lion missed input: {"m":{"trigger":"minecraft:player_killed_entity","conditions":{"entity":{"type":"beastsmp:lion"}}}}
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
>> Errors in element wild:kill/lioness:
java.lang.IllegalStateException: Failed to parse wild:kill/lioness from pack file/Wild_Datapack.zip
Caused by: java.lang.IllegalStateException: Unknown registry key in ResourceKey[minecraft:root / minecraft:loot_condition_type]: beastsmp:lioness missed input: {"m":{"trigger":"minecraft:player_killed_entity","conditions":{"entity":{"type":"beastsmp:lioness"}}}}
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
>> Errors in element wild:kill/rhino:
java.lang.IllegalStateException: Failed to parse wild:kill/rhino from pack file/Wild_Datapack.zip
Caused by: java.lang.IllegalStateException: Unknown registry key in ResourceKey[minecraft:root / minecraft:loot_condition_type]: beastsmp:rhino missed input: {"m":{"trigger":"minecraft:player_killed_entity","conditions":{"entity":{"type":"beastsmp:rhino"}}}}
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
>> Errors in element wild:kill/scorpion:
java.lang.IllegalStateException: Failed to parse wild:kill/scorpion from pack file/Wild_Datapack.zip
Caused by: java.lang.IllegalStateException: Unknown registry key in ResourceKey[minecraft:root / minecraft:loot_condition_type]: beastsmp:scorpion missed input: {"m":{"trigger":"minecraft:player_killed_entity","conditions":{"entity":{"type":"beastsmp:scorpion"}}}}
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
>> Errors in element wild:kill/tiger:
java.lang.IllegalStateException: Failed to parse wild:kill/tiger from pack file/Wild_Datapack.zip
Caused by: java.lang.IllegalStateException: Unknown registry key in ResourceKey[minecraft:root / minecraft:loot_condition_type]: beastsmp:tiger missed input: {"m":{"trigger":"minecraft:player_killed_entity","conditions":{"entity":{"type":"beastsmp:tiger"}}}}
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
java.util.concurrent.CompletionException: net.minecraft.ReportedException: Registry Loading
	at java.base/java.util.concurrent.CompletableFuture.wrapInCompletionException(CompletableFuture.java:323)
Caused by: net.minecraft.ReportedException: Registry Loading
	at knot//net.minecraft.resources.RegistryDataLoader.logErrors(RegistryDataLoader.java:294)
Caused by: java.lang.IllegalStateException: Failed to load registries due to errors
```
## Blueprints rebuilt from designs/
```
Blueprints: 38 design(s)
  [725791] Carpet Duper: 21x10x40, 2492 blocks, 1843 ghosts  (Carpet_Duper.litematic)
  [473913] Concrete Converter: 14x29x22, 456 blocks, 332 ghosts  (Concrete_Converter.litematic)
  [12225] Concrete Converter Compact 90k: 6x8x8, 194 blocks, 140 ghosts  (Concrete_Converter_Compact_90k.litematic)
  [611850] Digital Clock Giant: 47x19x31, 5548 blocks, 4188 ghosts  (Digital_Clock_Giant.litematic)
  [336705] Dorm Room Interior: 15x6x8, 473 blocks, 119 ghosts  (Dorm_Room_Interior.litematic)
  [381753] Enderman XP Farm: 39x52x39, 3453 blocks, 2020 ghosts  (Enderman_XP_Farm.litematic)
  [862445] Example House: 9x6x6, 163 blocks, 66 ghosts  (Example_House.litematic)
  [279250] Gold Farm Overworld Part: 18x61x17, 1440 blocks, 1295 ghosts  (Gold_Farm_Overworld_Part.litematic)
  [495885] Gold Farm Simple: 25x128x27, 3681 blocks, 956 ghosts  (Gold_Farm_Simple.litematic)
  [653288] Gunpowder Farm: 31x16x32, 1852 blocks, 1335 ghosts  (Gunpowder_Farm.litematic)
  [604113] Highway Section: 19x3x18, 725 blocks, 117 ghosts  (Highway_Section.litematic)
  [222613] Hoglin Farm: 26x128x23, 1079 blocks, 707 ghosts  (Hoglin_Farm.litematic)
  [218188] Iron Farm Portal: 29x42x35, 1927 blocks, 961 ghosts  (Iron_Farm_Portal.litematic)
  [741675] Iron Farm Simple: 21x11x8, 272 blocks, 236 ghosts  (Iron_Farm_Simple.litematic)
  [506771] Magma Cube Farm Overworld: 23x17x14, 1614 blocks, 1121 ghosts  (Magma_Cube_Farm_Overworld.litematic)
  [539762] Medieval House: 39x22x39, 6691 blocks, 4413 ghosts  (Medieval_House.schem)
  [274839] Minecart Loader: 4x3x4, 25 blocks, 21 ghosts  (Minecart_Loader.litematic)
  [660738] Mob Farm Tower: 35x37x35, 3939 blocks, 2725 ghosts  (Mob_Farm_Tower.litematic)
  [62200] Moon Rocket: 7x17x6, 166 blocks, 133 ghosts  (Moon_Rocket.nbt)
  [570479] Office Building: 15x26x37, 6097 blocks, 1915 ghosts  (Office_Building.litematic)
  [213976] Railway 128 Blocks: 128x2x7, 1360 blocks, 784 ghosts  (Railway_128_Blocks.litematic)
  [665587] Redstone 16bit Adder DD16bCCA: 14x26x32, 2894 blocks, 2269 ghosts  (Redstone_16bit_Adder_DD16bCCA.schem)
  [327038] Redstone Clock 1: 10x8x8, 249 blocks, 201 ghosts  (Redstone_Clock_1.litematic)
  [125823] Redstone Clock 2: 10x8x9, 300 blocks, 235 ghosts  (Redstone_Clock_2.litematic)
  [378399] Redstone Clock 3: 9x8x9, 295 blocks, 230 ghosts  (Redstone_Clock_3.litematic)
  [573084] Redstone Clock 4: 9x8x8, 293 blocks, 227 ghosts  (Redstone_Clock_4.litematic)
  [189454] Sand Duper: 9x8x6, 145 blocks, 54 ghosts  (Sand_Duper.litematic)
  [207283] Sand Duper Compact: 9x6x9, 223 blocks, 194 ghosts  (Sand_Duper_Compact.litematic)
  [577001] Trading Hall: 24x6x10, 285 blocks, 228 ghosts  (Trading_Hall.litematic)
  [76436] Trading Hall Zombie Discounts: 24x8x10, 345 blocks, 278 ghosts  (Trading_Hall_Zombie_Discounts.litematic)
  [260605] Train Car: 6x6x7, 141 blocks, 91 ghosts  (Train_Car.litematic)
  [375442] Tree Farm Compact: 18x20x13, 756 blocks, 572 ghosts  (Tree_Farm_Compact.litematic)
  [730906] Tree Farm Versatile: 16x52x13, 1170 blocks, 542 ghosts  (Tree_Farm_Versatile.litematic)
  [161152] Villager Breeder: 13x10x23, 557 blocks, 557 ghosts  (Villager_Breeder.litematic)
  [296677] Villager Crop Farm: 25x8x11, 766 blocks, 766 ghosts  (Villager_Crop_Farm.litematic)
  [197079] Witch Farm: 19x14x13, 652 blocks, 508 ghosts  (Witch_Farm.litematic)
  [252104] Wither Skeleton Farm Nether: 31x23x48, 9267 blocks, 5224 ghosts  (Wither_Skeleton_Farm_Nether.litematic)
  [435498] Wither Skeleton Farm Overworld: 18x31x21, 902 blocks, 818 ghosts  (Wither_Skeleton_Farm_Overworld.litematic)
```
Reloading!Reload failed; keeping old data
### log after /reload
```
[06:59:41] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[06:59:41] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[06:59:41] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Multi-version packs cannot support minimum version of less than 15, since this will leave versions in range unable to load pack.
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[06:59:43] [Worker-Main-2/ERROR]: Registry loading errors:
> Errors in registry minecraft:advancement:
>> Errors in element wild:kill/cobra:
java.lang.IllegalStateException: Failed to parse wild:kill/cobra from pack file/Wild_Datapack.zip
Caused by: java.lang.IllegalStateException: Unknown registry key in ResourceKey[minecraft:root / minecraft:loot_condition_type]: beastsmp:cobra missed input: {"m":{"trigger":"minecraft:player_killed_entity","conditions":{"entity":{"type":"beastsmp:cobra"}}}}
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
>> Errors in element wild:kill/gorilla:
java.lang.IllegalStateException: Failed to parse wild:kill/gorilla from pack file/Wild_Datapack.zip
Caused by: java.lang.IllegalStateException: Unknown registry key in ResourceKey[minecraft:root / minecraft:loot_condition_type]: beastsmp:gorilla missed input: {"m":{"trigger":"minecraft:player_killed_entity","conditions":{"entity":{"type":"beastsmp:gorilla"}}}}
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
>> Errors in element wild:kill/grizzly:
java.lang.IllegalStateException: Failed to parse wild:kill/grizzly from pack file/Wild_Datapack.zip
Caused by: java.lang.IllegalStateException: Unknown registry key in ResourceKey[minecraft:root / minecraft:loot_condition_type]: beastsmp:grizzly missed input: {"m":{"trigger":"minecraft:player_killed_entity","conditions":{"entity":{"type":"beastsmp:grizzly"}}}}
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
>> Errors in element wild:kill/hippo:
java.lang.IllegalStateException: Failed to parse wild:kill/hippo from pack file/Wild_Datapack.zip
Caused by: java.lang.IllegalStateException: Unknown registry key in ResourceKey[minecraft:root / minecraft:loot_condition_type]: beastsmp:hippo missed input: {"m":{"trigger":"minecraft:player_killed_entity","conditions":{"entity":{"type":"beastsmp:hippo"}}}}
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
>> Errors in element wild:kill/lion:
java.lang.IllegalStateException: Failed to parse wild:kill/lion from pack file/Wild_Datapack.zip
Caused by: java.lang.IllegalStateException: Unknown registry key in ResourceKey[minecraft:root / minecraft:loot_condition_type]: beastsmp:lion missed input: {"m":{"trigger":"minecraft:player_killed_entity","conditions":{"entity":{"type":"beastsmp:lion"}}}}
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
>> Errors in element wild:kill/lioness:
java.lang.IllegalStateException: Failed to parse wild:kill/lioness from pack file/Wild_Datapack.zip
Caused by: java.lang.IllegalStateException: Unknown registry key in ResourceKey[minecraft:root / minecraft:loot_condition_type]: beastsmp:lioness missed input: {"m":{"trigger":"minecraft:player_killed_entity","conditions":{"entity":{"type":"beastsmp:lioness"}}}}
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
>> Errors in element wild:kill/rhino:
java.lang.IllegalStateException: Failed to parse wild:kill/rhino from pack file/Wild_Datapack.zip
Caused by: java.lang.IllegalStateException: Unknown registry key in ResourceKey[minecraft:root / minecraft:loot_condition_type]: beastsmp:rhino missed input: {"m":{"trigger":"minecraft:player_killed_entity","conditions":{"entity":{"type":"beastsmp:rhino"}}}}
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
>> Errors in element wild:kill/scorpion:
java.lang.IllegalStateException: Failed to parse wild:kill/scorpion from pack file/Wild_Datapack.zip
Caused by: java.lang.IllegalStateException: Unknown registry key in ResourceKey[minecraft:root / minecraft:loot_condition_type]: beastsmp:scorpion missed input: {"m":{"trigger":"minecraft:player_killed_entity","conditions":{"entity":{"type":"beastsmp:scorpion"}}}}
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
>> Errors in element wild:kill/tiger:
java.lang.IllegalStateException: Failed to parse wild:kill/tiger from pack file/Wild_Datapack.zip
Caused by: java.lang.IllegalStateException: Unknown registry key in ResourceKey[minecraft:root / minecraft:loot_condition_type]: beastsmp:tiger missed input: {"m":{"trigger":"minecraft:player_killed_entity","conditions":{"entity":{"type":"beastsmp:tiger"}}}}
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
java.util.concurrent.CompletionException: net.minecraft.ReportedException: Registry Loading
	at java.base/java.util.concurrent.CompletableFuture.wrapInCompletionException(CompletableFuture.java:323)
Caused by: net.minecraft.ReportedException: Registry Loading
	at knot//net.minecraft.resources.RegistryDataLoader.logErrors(RegistryDataLoader.java:294)
Caused by: java.lang.IllegalStateException: Failed to load registries due to errors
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
Storage moon:dbg has the following contents: {lion: {item: {id: "minecraft:rabbit_hide", count: 1, components: {"minecraft:item_model": "minecraft:leather", "minecraft:custom_data": {wild: {lion_pelt: 1b}}, "minecraft:lore": [{italic: 0b, color: "gray", text: "Golden fur from the savanna."}], "minecraft:item_name": {color: "gold", text: "Lion Pelt"}}}, credit: 1, alive: 1, is_mod: 0, near_bot: 1, deaths: 0, drops: 2, dmg_x10: 78}, crocodile: {item: {id: "minecraft:turtle_scute", count: 1, components: {"minecraft:lore": [{italic: 0b, color: "gray", text: "Armoured hide. Four make swamp boots."}], "minecraft:item_name": {color: "dark_green", text: "Crocodile Scute"}, "minecraft:custom_data": {wild: {croc_scute: 1b}}}}, credit: 1, alive: 1, is_mod: 0, near_bot: 1, deaths: 0, drops: 2, dmg_x10: 120}, rhino: {item: {id: "minecraft:bone", count: 1, components: {"minecraft:item_model": "minecraft:goat_horn", "minecraft:custom_data": {wild: {rhino_horn: 1b}}, "minecraft:lore": [{italic: 0b, color: "gray", text: "Tip it on a spear."}], "minecraft:item_name": {color: "white", text: "Rhino Horn"}}}, credit: 1, alive: 1, is_mod: 0, near_bot: 0, deaths: 0, drops: 2, dmg_x10: 52}, hippo: {item: {id: "minecraft:bone", count: 1, components: {"minecraft:item_model": "minecraft:goat_horn", "minecraft:custom_data": {wild: {hippo_tusk: 1b}}, "minecraft:lore": [{italic: 0b, color: "gray", text: "Ivory-white and very heavy."}], "minecraft:item_name": {color: "white", text: "Hippo Tusk"}}}, credit: 1, alive: 1, is_mod: 0, near_bot: 0, deaths: 0, drops: 2, dmg_x10: 81}, tiger: {item: {id: "minecraft:rabbit_hide", count: 1, components: {"minecraft:item_model": "minecraft:leather", "minecraft:custom_data": {wild: {tiger_pelt: 1b}}, "minecraft:lore": [{italic: 0b, color: "gray", text: "Striped fur from the jungle."}], "minecraft:item_name": {color: "gold", text: "Tiger Pelt"}}}, credit: 1, alive: 1, is_mod: 0, near_bot: 1, deaths: 0, drops: 1, dmg_x10: 128}, lioness: {item: {id: "minecraft:mutton", count: 1, components: {"minecraft:item_name": "Lion Shank"}}, credit: 1, alive: 1, is_mod: 0, near_bot: 1, deaths: 0, drops: 1, dmg_x10: 56}, gorilla: {item: {id: "minecraft:rabbit_hide", count: 1, components: {"minecraft:item_model": "minecraft:gray_dye", "minecraft:custom_data": {wild: {silverback_fur: 1b}}, "minecraft:lore": [{italic: 0b, color: "gray", text: "From the jungle's king."}], "minecraft:item_name": {color: "gray", text: "Silverback Fur"}}}, credit: 1, alive: 1, is_mod: 0, near_bot: 0, deaths: 0, drops: 1, dmg_x10: 0}, shark: {item: {id: "minecraft:ghast_tear", count: 4, components: {"minecraft:lore": [{italic: 0b, color: "gray", text: "Serrated. Three of these make a fine blade."}], "minecraft:item_name": {color: "white", text: "Shark Tooth"}, "minecraft:custom_data": {wild: {shark_tooth: 1b}}}}, credit: 1, alive: 1, is_mod: 0, near_bot: 1, deaths: 0, drops: 3, dmg_x10: 120}, grizzly: {item: {id: "minecraft:flint", count: 2, components: {"minecraft:item_model": "minecraft:bone", "minecraft:custom_data": {wild: {bear_claw: 1b}}, "minecraft:lore": [{italic: 0b, color: "gray", text: "As long as your hand."}], "minecraft:item_name": {color: "white", text: "Grizzly Claw"}}}, credit: 1, alive: 1, is_mod: 0, near_bot: 0, deaths: 0, drops: 2, dmg_x10: 0}, scorpion: {item: {id: "minecraft:flint", count: 1, components: {"minecraft:item_model": "minecraft:arrow", "minecraft:custom_data": {wild: {scorpion_stinger: 1b}}, "minecraft:lore": [{italic: 0b, color: "gray", text: "Handle with care."}], "minecraft:item_name": {color: "gold", text: "Scorpion Stinger"}}}, credit: 1, alive: 1, is_mod: 0, near_bot: 1, deaths: 0, drops: 1, dmg_x10: 141}, cobra: {credit: 1, alive: 1, is_mod: 0, near_bot: 1, deaths: 0, drops: 0, dmg_x10: 91}, kraken: {item: {id: "minecraft:cod", count: 1, components: {"minecraft:item_name": "Kraken Tentacle"}}, credit: 1, alive: 1, is_mod: 0, near_bot: 1, deaths: 0, drops: 2, dmg_x10: 45}}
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
[07:00:32] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[07:00:32] [RCON Client /127.0.0.1 #10/INFO]: Thread RCON Client /127.0.0.1 shutting down
[07:00:33] [Server thread/INFO]: MoonTester[local] logged in with entity id 848 at (3000.5, 150.0, 2990.5)
[07:00:33] [Server thread/INFO]: [Essential Commands] Loading PlayerData for player with uuid '85096a39-3837-3873-855f-0609cf53b0b7'.
[07:00:33] [Server thread/INFO]: System chat: MoonTester joined the game
[07:00:33] [Server thread/INFO]: [Essential Commands] Loading PlayerProfile for player with uuid '85096a39-3837-3873-855f-0609cf53b0b7'.
[07:00:33] [Server thread/INFO]: Not sending network capabilities to MoonTester as JamLib is not installed
[07:00:37] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[07:00:38] [RCON Client /127.0.0.1 #11/INFO]: Thread RCON Client /127.0.0.1 shutting down
[07:00:46] [Server thread/INFO]: Could not place Overworld Boss Shrine at 5080 5096 in ResourceKey[minecraft:dimension / minecraft:overworld] (no usable terrain). Trying candidate 1 at 5064 5144 next.
[07:00:48] [Server thread/INFO]: System chat: MoonTester has reached the goal [Great White Shark Hunter]
[07:00:58] [Server thread/INFO]: System chat: MoonTester has completed the challenge [Kraken Hunter]
[07:01:07] [Server thread/INFO]: System chat: MoonTester has made the advancement [Crocodile Hunter]
[07:01:17] [Server thread/INFO]: System chat: MoonTester has made the advancement [Lion Hunter]
[07:01:17] [Server thread/INFO]: Could not place Overworld Boss Shrine at 5064 5144 in ResourceKey[minecraft:dimension / minecraft:overworld] (no usable terrain). Trying candidate 2 at 5336 5384 next.
[07:01:26] [Server thread/INFO]: System chat: MoonTester has made the advancement [Lioness Hunter]
[07:01:36] [Server thread/INFO]: System chat: MoonTester has reached the goal [Tiger Hunter]
[07:01:45] [Server thread/INFO]: System chat: MoonTester has made the advancement [Hippopotamus Hunter]
[07:01:55] [Server thread/INFO]: System chat: MoonTester has reached the goal [Rhinoceros Hunter]
[07:02:04] [Server thread/INFO]: System chat: MoonTester has reached the goal [Grizzly Bear Hunter]
[07:02:14] [Server thread/INFO]: System chat: MoonTester has made the advancement [Gorilla Hunter]
[07:02:23] [Server thread/INFO]: System chat: MoonTester has made the advancement [King Cobra Hunter]
[07:02:33] [Server thread/INFO]: System chat: MoonTester has made the advancement [Giant Scorpion Hunter]
[07:03:28] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[07:03:28] [RCON Client /127.0.0.1 #12/INFO]: Thread RCON Client /127.0.0.1 shutting down
[07:03:28] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[07:03:28] [RCON Client /127.0.0.1 #13/INFO]: Thread RCON Client /127.0.0.1 shutting down
[07:03:28] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[07:03:28] [RCON Client /127.0.0.1 #14/INFO]: Thread RCON Client /127.0.0.1 shutting down
[07:03:30] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[07:03:30] [Server thread/INFO]: MoonTester lost connection: Killed
[07:03:30] [RCON Client /127.0.0.1 #15/INFO]: Thread RCON Client /127.0.0.1 shutting down
[07:03:30] [Server thread/INFO]: System chat: MoonTester left the game
```
## Status
```
There are 1 of a max of 10 players online: Farmbot
installed datapack: v10
```
## Last stormtalon/error log lines
```
java.lang.IllegalStateException: Failed to parse wild:kill/cobra from pack file/Wild_Datapack.zip
Caused by: java.lang.IllegalStateException: Unknown registry key in ResourceKey[minecraft:root / minecraft:loot_condition_type]: beastsmp:cobra missed input: {"m":{"trigger":"minecraft:player_killed_entity","conditions":{"entity":{"type":"beastsmp:cobra"}}}}
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
>> Errors in element wild:kill/gorilla:
java.lang.IllegalStateException: Failed to parse wild:kill/gorilla from pack file/Wild_Datapack.zip
Caused by: java.lang.IllegalStateException: Unknown registry key in ResourceKey[minecraft:root / minecraft:loot_condition_type]: beastsmp:gorilla missed input: {"m":{"trigger":"minecraft:player_killed_entity","conditions":{"entity":{"type":"beastsmp:gorilla"}}}}
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
>> Errors in element wild:kill/grizzly:
java.lang.IllegalStateException: Failed to parse wild:kill/grizzly from pack file/Wild_Datapack.zip
Caused by: java.lang.IllegalStateException: Unknown registry key in ResourceKey[minecraft:root / minecraft:loot_condition_type]: beastsmp:grizzly missed input: {"m":{"trigger":"minecraft:player_killed_entity","conditions":{"entity":{"type":"beastsmp:grizzly"}}}}
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
>> Errors in element wild:kill/hippo:
java.lang.IllegalStateException: Failed to parse wild:kill/hippo from pack file/Wild_Datapack.zip
Caused by: java.lang.IllegalStateException: Unknown registry key in ResourceKey[minecraft:root / minecraft:loot_condition_type]: beastsmp:hippo missed input: {"m":{"trigger":"minecraft:player_killed_entity","conditions":{"entity":{"type":"beastsmp:hippo"}}}}
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
>> Errors in element wild:kill/lion:
java.lang.IllegalStateException: Failed to parse wild:kill/lion from pack file/Wild_Datapack.zip
Caused by: java.lang.IllegalStateException: Unknown registry key in ResourceKey[minecraft:root / minecraft:loot_condition_type]: beastsmp:lion missed input: {"m":{"trigger":"minecraft:player_killed_entity","conditions":{"entity":{"type":"beastsmp:lion"}}}}
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
>> Errors in element wild:kill/lioness:
java.lang.IllegalStateException: Failed to parse wild:kill/lioness from pack file/Wild_Datapack.zip
Caused by: java.lang.IllegalStateException: Unknown registry key in ResourceKey[minecraft:root / minecraft:loot_condition_type]: beastsmp:lioness missed input: {"m":{"trigger":"minecraft:player_killed_entity","conditions":{"entity":{"type":"beastsmp:lioness"}}}}
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
>> Errors in element wild:kill/rhino:
java.lang.IllegalStateException: Failed to parse wild:kill/rhino from pack file/Wild_Datapack.zip
Caused by: java.lang.IllegalStateException: Unknown registry key in ResourceKey[minecraft:root / minecraft:loot_condition_type]: beastsmp:rhino missed input: {"m":{"trigger":"minecraft:player_killed_entity","conditions":{"entity":{"type":"beastsmp:rhino"}}}}
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
>> Errors in element wild:kill/scorpion:
java.lang.IllegalStateException: Failed to parse wild:kill/scorpion from pack file/Wild_Datapack.zip
Caused by: java.lang.IllegalStateException: Unknown registry key in ResourceKey[minecraft:root / minecraft:loot_condition_type]: beastsmp:scorpion missed input: {"m":{"trigger":"minecraft:player_killed_entity","conditions":{"entity":{"type":"beastsmp:scorpion"}}}}
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
>> Errors in element wild:kill/tiger:
java.lang.IllegalStateException: Failed to parse wild:kill/tiger from pack file/Wild_Datapack.zip
Caused by: java.lang.IllegalStateException: Unknown registry key in ResourceKey[minecraft:root / minecraft:loot_condition_type]: beastsmp:tiger missed input: {"m":{"trigger":"minecraft:player_killed_entity","conditions":{"entity":{"type":"beastsmp:tiger"}}}}
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
java.util.concurrent.CompletionException: net.minecraft.ReportedException: Registry Loading
	at java.base/java.util.concurrent.CompletableFuture.wrapInCompletionException(CompletableFuture.java:323)
Caused by: net.minecraft.ReportedException: Registry Loading
	at knot//net.minecraft.resources.RegistryDataLoader.logErrors(RegistryDataLoader.java:294)
Caused by: java.lang.IllegalStateException: Failed to load registries due to errors
```
