# Stormtalon server report
time: 2026-12-06 09:19:01 UTC  (14:49 IST)
## Installed Moon v35 (sha1 92b43d58a94120d4b1249b9ccd6f44e45d2e6d3c), previous one backed up as Moon_Datapack-20261206-091905.zip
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
[09:19:05] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[09:19:05] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[09:19:05] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Multi-version packs cannot support minimum version of less than 15, since this will leave versions in range unable to load pack.
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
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
### log after /reload
```
[09:19:30] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[09:19:30] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[09:19:30] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Multi-version packs cannot support minimum version of less than 15, since this will leave versions in range unable to load pack.
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[09:19:33] [Worker-Main-2/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/stairs.mcfunction, ignoring
[09:19:33] [Worker-Main-2/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/slab.mcfunction, ignoring
[09:19:33] [Worker-Main-2/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/click_effects.mcfunction, ignoring
[09:19:33] [Worker-Main-2/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/both.mcfunction, ignoring
[09:19:33] [Worker-Main-2/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/enable/global_sitting.mcfunction, ignoring
[09:19:33] [Worker-Main-2/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/enable/block_sitting.mcfunction, ignoring
[09:19:33] [Worker-Main-2/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/disable/global_sitting.mcfunction, ignoring
[09:19:33] [Worker-Main-2/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/disable/block_sitting.mcfunction, ignoring
```
## Commands from requests/commands.txt
(waited 20 s)
> datapack list enabled
```
There are 28 data pack(s) enabled: [vanilla (built-in)], [antixray (Fabric mod)], [collective (Fabric mod)], [essential_commands (Fabric mod)], [fabric-convention-tags-v2 (Fabric mod)], [leavesbegone (Fabric mod)], [mr_fullbright_multiplayer (Fabric mod)], [mr_quick_shulker_boxes (Fabric mod)], [mr_sit_anywhere (Fabric mod)], [rightclickharvest (Fabric mod)], [server_translations_api (Fabric mod)], [serverbackpacks (Fabric mod)], [universal-graves (Fabric mod)], [file/nether-cook (world)], [file/farm-load (world)], [file/no-gold-weapon-drop (world)], [file/no-rotten-flesh (world)], [file/shared-rewards (world)], [file/Wither_Ascension_v6-26.3.zip (world)], [file/glow-ink-armor-26.3.zip (world)], [file/TaTesExtraTrimsV2_2_DP.zip (world)], [file/Nullscape_v2.0.1+26.3.zip (world)], [file/qrafty-end-villages.zip (world)], [file/builderswand (world)], [file/Stormtalon_Datapack.zip (world)], [file/Blueprints_Datapack.zip (world)], [file/Moon_Datapack.zip (world)], [file/Wild_Datapack.zip (world)]
```
> player MoonTester spawn at 3000 150 3000 facing 0 0 in moon:moon in survival
```

```
(waited 5 s)
> function moon:test/qa_mobs
```
Running function moon:test/qa_mobs
```
(waited 145 s)
> data get storage moon:dbg qa
```
Storage moon:dbg has the following contents: {mobs: {brute: {alive: 1, o2: 292, drops: 3, dmg_x10: 176}, mdrone: {alive: 1, o2: 292, drops: 1, dmg_x10: 36}, crawler: {alive: 1, o2: 292, drops: 1, dmg_x10: 0}, selenite: {alive: 1, o2: 292, drops: 1, dmg_x10: 36}, sentinel: {alive: 1, o2: 292, drops: 1, dmg_x10: 0}, golem: {alive: 0, o2: 292, drops: 0, dmg_x10: 14}, turret: {alive: 1, o2: 292, drops: 2, dmg_x10: 33}, drifter: {alive: 1, o2: 272, drops: 1, dmg_x10: 9}, wraith: {alive: 1, o2: 292, drops: 0, dmg_x10: 16}, miner: {alive: 1, o2: 292, drops: 0, dmg_x10: 18}, spitter: {alive: 1, o2: 292, drops: 2, dmg_x10: 20}, stalker: {alive: 1, o2: 272, drops: 2, dmg_x10: 51}, mite: {alive: 1, o2: 292, drops: 0, dmg_x10: 62}, mooncalf: {alive: 1, o2: 292, drops: 0, dmg_x10: 156}}, mobs_done: 1b, recipes_unlocked: 1b}
```
> function moon:test/qa_bosses
```
Running function moon:test/qa_bosses
```
(waited 260 s)
> data get storage moon:dbg qa
```
Storage moon:dbg has the following contents: {mobs: {brute: {alive: 1, o2: 292, drops: 3, dmg_x10: 176}, mdrone: {alive: 1, o2: 292, drops: 1, dmg_x10: 36}, crawler: {alive: 1, o2: 292, drops: 1, dmg_x10: 0}, selenite: {alive: 1, o2: 292, drops: 1, dmg_x10: 36}, sentinel: {alive: 1, o2: 292, drops: 1, dmg_x10: 0}, golem: {alive: 0, o2: 292, drops: 0, dmg_x10: 14}, turret: {alive: 1, o2: 292, drops: 2, dmg_x10: 33}, drifter: {alive: 1, o2: 272, drops: 1, dmg_x10: 9}, wraith: {alive: 1, o2: 292, drops: 0, dmg_x10: 16}, miner: {alive: 1, o2: 292, drops: 0, dmg_x10: 18}, spitter: {alive: 1, o2: 292, drops: 2, dmg_x10: 20}, stalker: {alive: 1, o2: 272, drops: 2, dmg_x10: 51}, mite: {alive: 1, o2: 292, drops: 0, dmg_x10: 62}, mooncalf: {alive: 1, o2: 292, drops: 0, dmg_x10: 156}}, mobs_done: 1b, bosses_done: 1b, bosses: {grand_lunar: {shards_in_inv: 1, hp_start: 9000, defeated_flag: 1b, hits: 15, hp_now: -945, phase: 3, loot_items: 6, o2: 285, deaths: 0, killed: 1b, dmg_x10: 32}, colossus: {shards_in_inv: 0, hp_start: 24000, hits: 29, hp_now: 5428, phase: 3, loot_items: 2, o2: 245, deaths: 0, killed: 1b, dmg_x10: 91}, monolith: {shards_in_inv: 1, hp_start: 9000, defeated_flag: 1b, hits: 15, hp_now: -765, phase: 3, loot_items: 6, o2: 285, deaths: 0, killed: 1b, dmg_x10: 48}, harvester: {shards_in_inv: 1, hp_start: 9000, defeated_flag: 1b, hits: 15, hp_now: -594, phase: 3, loot_items: 7, o2: 285, deaths: 0, killed: 1b, dmg_x10: 23}, warden: {shards_in_inv: 1, hp_start: 11000, defeated_flag: 1b, hits: 29, hp_now: -517, phase: 3, loot_items: 5, o2: 265, deaths: 0, killed: 1b, dmg_x10: 48}}, recipes_unlocked: 1b}
```
> function moon:test/qa_wild
```
Running function moon:test/qa_wild
```
(waited 125 s)
> data get storage moon:dbg qa
```
Storage moon:dbg has the following contents: {wild_done: 1b, mobs: {brute: {alive: 1, o2: 292, drops: 3, dmg_x10: 176}, mdrone: {alive: 1, o2: 292, drops: 1, dmg_x10: 36}, crawler: {alive: 1, o2: 292, drops: 1, dmg_x10: 0}, selenite: {alive: 1, o2: 292, drops: 1, dmg_x10: 36}, sentinel: {alive: 1, o2: 292, drops: 1, dmg_x10: 0}, golem: {alive: 0, o2: 292, drops: 0, dmg_x10: 14}, turret: {alive: 1, o2: 292, drops: 2, dmg_x10: 33}, drifter: {alive: 1, o2: 272, drops: 1, dmg_x10: 9}, wraith: {alive: 1, o2: 292, drops: 0, dmg_x10: 16}, miner: {alive: 1, o2: 292, drops: 0, dmg_x10: 18}, spitter: {alive: 1, o2: 292, drops: 2, dmg_x10: 20}, stalker: {alive: 1, o2: 272, drops: 2, dmg_x10: 51}, mite: {alive: 1, o2: 292, drops: 0, dmg_x10: 62}, mooncalf: {alive: 1, o2: 292, drops: 0, dmg_x10: 156}}, mobs_done: 1b, bosses_done: 1b, bosses: {grand_lunar: {shards_in_inv: 1, hp_start: 9000, defeated_flag: 1b, hits: 15, hp_now: -945, phase: 3, loot_items: 6, o2: 285, deaths: 0, killed: 1b, dmg_x10: 32}, colossus: {shards_in_inv: 0, hp_start: 24000, hits: 29, hp_now: 5428, phase: 3, loot_items: 2, o2: 245, deaths: 0, killed: 1b, dmg_x10: 91}, monolith: {shards_in_inv: 1, hp_start: 9000, defeated_flag: 1b, hits: 15, hp_now: -765, phase: 3, loot_items: 6, o2: 285, deaths: 0, killed: 1b, dmg_x10: 48}, harvester: {shards_in_inv: 1, hp_start: 9000, defeated_flag: 1b, hits: 15, hp_now: -594, phase: 3, loot_items: 7, o2: 285, deaths: 0, killed: 1b, dmg_x10: 23}, warden: {shards_in_inv: 1, hp_start: 11000, defeated_flag: 1b, hits: 29, hp_now: -517, phase: 3, loot_items: 5, o2: 265, deaths: 0, killed: 1b, dmg_x10: 48}}, recipes_unlocked: 1b, wild: {lion: {item: {id: "minecraft:rabbit_hide", count: 1, components: {"minecraft:item_model": "minecraft:leather", "minecraft:custom_data": {wild: {lion_pelt: 1b}}, "minecraft:lore": [{italic: 0b, color: "gray", text: "Golden fur from the savanna."}], "minecraft:item_name": {color: "gold", text: "Lion Pelt"}}}, alive: 1, deaths: 0, drops: 2, dmg_x10: 96}, crocodile: {item: {id: "minecraft:turtle_scute", count: 3, components: {"minecraft:lore": [{italic: 0b, color: "gray", text: "Armoured hide. Four make swamp boots."}], "minecraft:item_name": {color: "dark_green", text: "Crocodile Scute"}, "minecraft:custom_data": {wild: {croc_scute: 1b}}}}, alive: 1, deaths: 0, drops: 2, dmg_x10: 184}, rhino: {item: {id: "minecraft:bone", count: 1, components: {"minecraft:item_model": "minecraft:goat_horn", "minecraft:custom_data": {wild: {rhino_horn: 1b}}, "minecraft:lore": [{italic: 0b, color: "gray", text: "Tip it on a spear."}], "minecraft:item_name": {color: "white", text: "Rhino Horn"}}}, alive: 1, deaths: 0, drops: 2, dmg_x10: 128}, hippo: {item: {id: "minecraft:bone", count: 2, components: {"minecraft:item_model": "minecraft:goat_horn", "minecraft:custom_data": {wild: {hippo_tusk: 1b}}, "minecraft:lore": [{italic: 0b, color: "gray", text: "Ivory-white and very heavy."}], "minecraft:item_name": {color: "white", text: "Hippo Tusk"}}}, alive: 1, deaths: 0, drops: 2, dmg_x10: 136}, tiger: {item: {id: "minecraft:rabbit_hide", count: 2, components: {"minecraft:item_model": "minecraft:leather", "minecraft:custom_data": {wild: {tiger_pelt: 1b}}, "minecraft:lore": [{italic: 0b, color: "gray", text: "Striped fur from the jungle."}], "minecraft:item_name": {color: "gold", text: "Tiger Pelt"}}}, alive: 1, deaths: 0, drops: 1, dmg_x10: 240}, lioness: {item: {id: "minecraft:rabbit_hide", count: 1, components: {"minecraft:item_model": "minecraft:leather", "minecraft:custom_data": {wild: {lion_pelt: 1b}}, "minecraft:lore": [{italic: 0b, color: "gray", text: "Golden fur from the savanna."}], "minecraft:item_name": {color: "gold", text: "Lion Pelt"}}}, alive: 1, deaths: 0, drops: 2, dmg_x10: 142}, gorilla: {alive: 0, drops: 0}, shark: {item: {id: "minecraft:ghast_tear", count: 3, components: {"minecraft:lore": [{italic: 0b, color: "gray", text: "Serrated. Three of these make a fine blade."}], "minecraft:item_name": {color: "white", text: "Shark Tooth"}, "minecraft:custom_data": {wild: {shark_tooth: 1b}}}}, alive: 1, deaths: 0, dro
```
> function moon:test/qa_storm
```
Running function moon:test/qa_storm
```
(waited 125 s)
> data get storage moon:dbg qa
```
Storage moon:dbg has the following contents: {wild_done: 1b, mobs: {brute: {alive: 1, o2: 292, drops: 3, dmg_x10: 176}, mdrone: {alive: 1, o2: 292, drops: 1, dmg_x10: 36}, crawler: {alive: 1, o2: 292, drops: 1, dmg_x10: 0}, selenite: {alive: 1, o2: 292, drops: 1, dmg_x10: 36}, sentinel: {alive: 1, o2: 292, drops: 1, dmg_x10: 0}, golem: {alive: 0, o2: 292, drops: 0, dmg_x10: 14}, turret: {alive: 1, o2: 292, drops: 2, dmg_x10: 33}, drifter: {alive: 1, o2: 272, drops: 1, dmg_x10: 9}, wraith: {alive: 1, o2: 292, drops: 0, dmg_x10: 16}, miner: {alive: 1, o2: 292, drops: 0, dmg_x10: 18}, spitter: {alive: 1, o2: 292, drops: 2, dmg_x10: 20}, stalker: {alive: 1, o2: 272, drops: 2, dmg_x10: 51}, mite: {alive: 1, o2: 292, drops: 0, dmg_x10: 62}, mooncalf: {alive: 1, o2: 292, drops: 0, dmg_x10: 156}}, mobs_done: 1b, bosses_done: 1b, bosses: {grand_lunar: {shards_in_inv: 1, hp_start: 9000, defeated_flag: 1b, hits: 15, hp_now: -945, phase: 3, loot_items: 6, o2: 285, deaths: 0, killed: 1b, dmg_x10: 32}, colossus: {shards_in_inv: 0, hp_start: 24000, hits: 29, hp_now: 5428, phase: 3, loot_items: 2, o2: 245, deaths: 0, killed: 1b, dmg_x10: 91}, monolith: {shards_in_inv: 1, hp_start: 9000, defeated_flag: 1b, hits: 15, hp_now: -765, phase: 3, loot_items: 6, o2: 285, deaths: 0, killed: 1b, dmg_x10: 48}, harvester: {shards_in_inv: 1, hp_start: 9000, defeated_flag: 1b, hits: 15, hp_now: -594, phase: 3, loot_items: 7, o2: 285, deaths: 0, killed: 1b, dmg_x10: 23}, warden: {shards_in_inv: 1, hp_start: 11000, defeated_flag: 1b, hits: 29, hp_now: -517, phase: 3, loot_items: 5, o2: 265, deaths: 0, killed: 1b, dmg_x10: 48}}, storm_done: 1b, storm: {boss_alive: 0, hits: 1, hp_now: 9978, killed: 1b, after: {state: 0, boss_alive: 0, anim: "idle", attack: 0, maxhp: 15000, targets: 0, minions: 0, phase: 2, arena_centre: 1, cooldown: 0, rig_parts: 0, test_mode: 1, locked: 0, ritual_tick: 0, hp: 9978}, status: {state: 0, boss_alive: 0, anim: "idle", attack: 0, maxhp: 15000, targets: 0, minions: 0, phase: 2, arena_centre: 1, cooldown: 0, rig_parts: 0, test_mode: 1, locked: 0, ritual_tick: 0, hp: 9978}}, recipes_unlocked: 1b, wild: {lion: {item: {id: "minecraft:rabbit_hide", count: 1, components: {"minecraft:item_model": "minecraft:leather", "minecraft:custom_data": {wild: {lion_pelt: 1b}}, "minecraft:lore": [{italic: 0b, color: "gray", text: "Golden fur from the savanna."}], "minecraft:item_name": {color: "gold", text: "Lion Pelt"}}}, alive: 1, deaths: 0, drops: 2, dmg_x10: 96}, crocodile: {item: {id: "minecraft:turtle_scute", count: 3, components: {"minecraft:lore": [{italic: 0b, color: "gray", text: "Armoured hide. Four make swamp boots."}], "minecraft:item_name": {color: "dark_green", text: "Crocodile Scute"}, "minecraft:custom_data": {wild: {croc_scute: 1b}}}}, alive: 1, deaths: 0, drops: 2, dmg_x10: 184}, rhino: {item: {id: "minecraft:bone", count: 1, components: {"minecraft:item_model": "minecraft:goat_horn", "minecraft:custom_data": {wild: {rhino_horn: 1b}}, "minecraft:lore": [{italic: 0b, color: "gray", text: "Tip it on a spear."}], "minecraft:item_name": {color: "white", text: "Rhino Horn"}}}, alive: 1, deaths: 0, drops: 2, dmg_x10: 128}, hippo: {item: {id: "minecraft:bone", count: 2, components: {"minecraft:item_model": "minecraft:goat_horn", "minecraft:custom_data": {wild: {hippo_tusk: 1b}}, "minecraft:lore": [{italic: 0b, color: "gray", text: "Ivory-white and very heavy."}], "minecraft:item_name": {color: "white", text: "Hippo Tusk"}}}, alive: 1, deaths: 0, drops: 2, dmg_x10: 136}, tiger: {item: {id: "minecraft:rabbit_hide", count: 2, components: {"minecraft:item_model": "minecraft:leather", "minecraft:custom_data": {wild: {tiger_pelt: 1b}}, "minecraft:lore": [{italic: 0b, color: "gray", text: "Striped fur from the jungle."}], "minecraft:item_name": {color: "gold", text: "Tiger Pelt"}}}, alive: 1, deaths: 0, drops: 1, dmg_x10: 240}, lioness: {item: {id: "minecraft:rabbit_hide", count: 1, components: {"minecraft:item_model": "minecraft:leather", "minecraft:custom_data": {wild: {lion_pelt: 1b}}, "minecraft:lore": [{italic: 0b, color: "gray", text: 
```
> function moon:test/qa_rocket
```
Running function moon:test/qa_rocket
```
(waited 100 s)
> data get storage moon:dbg qa
```
Storage moon:dbg has the following contents: {wild_done: 1b, mobs: {brute: {alive: 1, o2: 292, drops: 3, dmg_x10: 176}, mdrone: {alive: 1, o2: 292, drops: 1, dmg_x10: 36}, crawler: {alive: 1, o2: 292, drops: 1, dmg_x10: 0}, selenite: {alive: 1, o2: 292, drops: 1, dmg_x10: 36}, sentinel: {alive: 1, o2: 292, drops: 1, dmg_x10: 0}, golem: {alive: 0, o2: 292, drops: 0, dmg_x10: 14}, turret: {alive: 1, o2: 292, drops: 2, dmg_x10: 33}, drifter: {alive: 1, o2: 272, drops: 1, dmg_x10: 9}, wraith: {alive: 1, o2: 292, drops: 0, dmg_x10: 16}, miner: {alive: 1, o2: 292, drops: 0, dmg_x10: 18}, spitter: {alive: 1, o2: 292, drops: 2, dmg_x10: 20}, stalker: {alive: 1, o2: 272, drops: 2, dmg_x10: 51}, mite: {alive: 1, o2: 292, drops: 0, dmg_x10: 62}, mooncalf: {alive: 1, o2: 292, drops: 0, dmg_x10: 156}}, mobs_done: 1b, bosses_done: 1b, bosses: {grand_lunar: {shards_in_inv: 1, hp_start: 9000, defeated_flag: 1b, hits: 15, hp_now: -945, phase: 3, loot_items: 6, o2: 285, deaths: 0, killed: 1b, dmg_x10: 32}, colossus: {shards_in_inv: 0, hp_start: 24000, hits: 29, hp_now: 5428, phase: 3, loot_items: 2, o2: 245, deaths: 0, killed: 1b, dmg_x10: 91}, monolith: {shards_in_inv: 1, hp_start: 9000, defeated_flag: 1b, hits: 15, hp_now: -765, phase: 3, loot_items: 6, o2: 285, deaths: 0, killed: 1b, dmg_x10: 48}, harvester: {shards_in_inv: 1, hp_start: 9000, defeated_flag: 1b, hits: 15, hp_now: -594, phase: 3, loot_items: 7, o2: 285, deaths: 0, killed: 1b, dmg_x10: 23}, warden: {shards_in_inv: 1, hp_start: 11000, defeated_flag: 1b, hits: 29, hp_now: -517, phase: 3, loot_items: 5, o2: 265, deaths: 0, killed: 1b, dmg_x10: 48}}, rocket_done: 1b, storm_done: 1b, storm: {boss_alive: 0, hits: 1, hp_now: 9978, killed: 1b, after: {state: 0, boss_alive: 0, anim: "idle", attack: 0, maxhp: 15000, targets: 0, minions: 0, phase: 2, arena_centre: 1, cooldown: 0, rig_parts: 0, test_mode: 1, locked: 0, ritual_tick: 0, hp: 9978}, status: {state: 0, boss_alive: 0, anim: "idle", attack: 0, maxhp: 15000, targets: 0, minions: 0, phase: 2, arena_centre: 1, cooldown: 0, rig_parts: 0, test_mode: 1, locked: 0, ritual_tick: 0, hp: 9978}}, recipes_unlocked: 1b, rocket: {earth_pad_kept: 1b, after_launch: {flight: 0}, after_return: {flight: 0}}, wild: {lion: {item: {id: "minecraft:rabbit_hide", count: 1, components: {"minecraft:item_model": "minecraft:leather", "minecraft:custom_data": {wild: {lion_pelt: 1b}}, "minecraft:lore": [{italic: 0b, color: "gray", text: "Golden fur from the savanna."}], "minecraft:item_name": {color: "gold", text: "Lion Pelt"}}}, alive: 1, deaths: 0, drops: 2, dmg_x10: 96}, crocodile: {item: {id: "minecraft:turtle_scute", count: 3, components: {"minecraft:lore": [{italic: 0b, color: "gray", text: "Armoured hide. Four make swamp boots."}], "minecraft:item_name": {color: "dark_green", text: "Crocodile Scute"}, "minecraft:custom_data": {wild: {croc_scute: 1b}}}}, alive: 1, deaths: 0, drops: 2, dmg_x10: 184}, rhino: {item: {id: "minecraft:bone", count: 1, components: {"minecraft:item_model": "minecraft:goat_horn", "minecraft:custom_data": {wild: {rhino_horn: 1b}}, "minecraft:lore": [{italic: 0b, color: "gray", text: "Tip it on a spear."}], "minecraft:item_name": {color: "white", text: "Rhino Horn"}}}, alive: 1, deaths: 0, drops: 2, dmg_x10: 128}, hippo: {item: {id: "minecraft:bone", count: 2, components: {"minecraft:item_model": "minecraft:goat_horn", "minecraft:custom_data": {wild: {hippo_tusk: 1b}}, "minecraft:lore": [{italic: 0b, color: "gray", text: "Ivory-white and very heavy."}], "minecraft:item_name": {color: "white", text: "Hippo Tusk"}}}, alive: 1, deaths: 0, drops: 2, dmg_x10: 136}, tiger: {item: {id: "minecraft:rabbit_hide", count: 2, components: {"minecraft:item_model": "minecraft:leather", "minecraft:custom_data": {wild: {tiger_pelt: 1b}}, "minecraft:lore": [{italic: 0b, color: "gray", text: "Striped fur from the jungle."}], "minecraft:item_name": {color: "gold", text: "Tiger Pelt"}}}, alive: 1, deaths: 0, drops: 1, dmg_x10: 240}, lioness: {item: {id: "minecraft:rabbit_hide", count: 1, components: {"minecraft:item_model": "minecraft:leather", "m
```
> function moon:test/qa_bot_home
```
Running function moon:test/qa_bot_home
```
> player MoonTester kill
```
Can only manipulate existing players
```
### log lines during these commands
```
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
	at knot//net.minecraft.util.thread.BlockableEventLoop.managedBlock(BlockableEventLoop.java:156)
	at knot//net.minecraft.server.MinecraftServer.waitUntilNextTick(MinecraftServer.java:859)
	at knot//net.minecraft.server.MinecraftServer.runServer(MinecraftServer.java:758)
	at knot//net.minecraft.server.MinecraftServer.lambda$spin$0(MinecraftServer.java:310)
	at java.base/java.lang.Thread.run(Thread.java:1474)
[09:20:09] [RCON Client /127.0.0.1 #16/INFO]: Thread RCON Client /127.0.0.1 shutting down
[09:20:09] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[09:20:09] [RCON Client /127.0.0.1 #17/INFO]: Thread RCON Client /127.0.0.1 shutting down
[09:20:09] [Server thread/INFO]: MoonTester[local] logged in with entity id 1743 at (3000.5, 150.0, 3000.5)
[09:20:09] [Server thread/INFO]: [Essential Commands] Loading PlayerData for player with uuid '85096a39-3837-3873-855f-0609cf53b0b7'.
[09:20:09] [Server thread/INFO]: System chat: MoonTester joined the game
[09:20:09] [Server thread/INFO]: [Essential Commands] Loading PlayerProfile for player with uuid '85096a39-3837-3873-855f-0609cf53b0b7'.
[09:20:09] [Server thread/INFO]: Not sending network capabilities to MoonTester as JamLib is not installed
[09:20:11] [Server thread/ERROR]: Some mod tried to create a chunk update packet, without the packet context present! This will cause issues!
[09:20:11] [Server thread/ERROR]: Please report this to mods in the stack-trace below!
java.lang.IllegalStateException
	at knot//eu.pb4.polymer.core.impl.PolymerImplUtils.warnMissingContextChunkPacket(PolymerImplUtils.java:283)
	at knot//net.minecraft.network.protocol.game.ClientboundLevelChunkPacketData$BlockEntityInfo.modifyExpressionValue$dab000$polymer-core$changeNbt(ClientboundLevelChunkPacketData.java:1026)
	at knot//net.minecraft.network.protocol.game.ClientboundLevelChunkPacketData$BlockEntityInfo.create(ClientboundLevelChunkPacketData.java:132)
	at knot//net.minecraft.network.protocol.game.ClientboundLevelChunkPacketData.<init>(ClientboundLevelChunkPacketData.java:58)
	at knot//net.minecraft.network.protocol.game.ClientboundLevelChunkWithLightPacket.mixinextras$bridge$newClientboundLevelChunkPacketData$24(ClientboundLevelChunkWithLightPacket.java)
	at knot//net.minecraft.network.protocol.game.ClientboundLevelChunkWithLightPacket.md41d29a$antixray$lambda$setChunkPacketInfoArgument$0$1(ClientboundLevelChunkWithLightPacket.java:566)
	at java.base/jdk.internal.vm.ScopedValueContainer.callWithoutScope(ScopedValueContainer.java:162)
	at java.base/jdk.internal.vm.ScopedValueContainer.call(ScopedValueContainer.java:147)
	at java.base/java.lang.ScopedValue$Carrier.call(ScopedValue.java:419)
	at knot//net.minecraft.network.protocol.game.ClientboundLevelChunkWithLightPacket.wrapOperation$zzi000$antixray$setChunkPacketInfoArgument(ClientboundLevelChunkWithLightPacket.java:566)
	at knot//net.minecraft.network.protocol.game.ClientboundLevelChunkWithLightPacket.<init>(ClientboundLevelChunkWithLightPacket.java:31)
	at knot//net.minecraft.server.network.PlayerChunkSender.mixinextras$bridge$newClientboundLevelChunkWithLightPacket$26(PlayerChunkSender.java)
	at knot//net.minecraft.server.network.PlayerChunkSender.md41d29a$polymer-core$lambda$addContext$0$1(PlayerChunkSender.java:2526)
	at java.base/jdk.internal.vm.ScopedValueContainer.callWithoutScope(ScopedValueContainer.java:162)
	at java.base/jdk.internal.vm.ScopedValueContainer.call(ScopedValueContainer.java:147)
	at java.base/java.lang.ScopedValue$Carrier.call(ScopedValue.java:419)
	at knot//net.fabricmc.fabric.api.networking.v1.context.PacketContext.supplyWithContext(PacketContext.java:175)
	at knot//net.minecraft.server.network.PlayerChunkSender.wrapOperation$cpo000$polymer-core$addContext(PlayerChunkSender.java:2526)
	at knot//net.minecraft.server.network.PlayerChunkSender.wrapOperation$cpo000$polymer-core$addContext$mixinextras$bridge$23(PlayerChunkSender.java)
	at knot//net.minecraft.server.network.PlayerChunkSender.sendChunk(PlayerChunkSender.java:87)
	at knot//net.minecraft.server.network.PlayerChunkSender.mixinextras$bridge$sendChunk$24(PlayerChunkSender.java)
	at knot//net.minecraft.server.network.PlayerChunkSender.md41d29a$antixray$lambda$setBatchStartPacketArgument$0$0(PlayerChunkSender.java:557)
	at java.base/jdk.internal.vm.ScopedValueContainer.runWithoutScope(ScopedValueContainer.java:112)
	at java.base/jdk.internal.vm.ScopedValueContainer.run(ScopedValueContainer.java:98)
	at java.base/java.lang.ScopedValue$Carrier.run(ScopedValue.java:466)
	at knot//net.minecraft.server.network.PlayerChunkSender.wrapOperation$zzo000$antixray$setBatchStartPacketArgument(PlayerChunkSender.java:557)
	at knot//net.minecraft.server.network.PlayerChunkSender.mixinextras$bridge$wrapOperation$zzo000$antixray$setBatchStartPacketArgument$25(PlayerChunkSender.java)
	at knot//net.minecraft.server.network.PlayerChunkSender.wrapOperation$bhe000$fabric-data-attachment-api-v1$sendInitialAttachmentData(PlayerChunkSender.java:1047)
	at knot//net.minecraft.server.network.PlayerChunkSender.sendNextChunks(PlayerChunkSender.java:80)
	at knot//net.minecraft.server.MinecraftServer.tickChildren(MinecraftServer.java:1143)
	at knot//net.minecraft.server.MinecraftServer.tickServer(MinecraftServer.java:980)
	at knot//net.minecraft.server.dedicated.DedicatedServer.tickServer(DedicatedServer.java:278)
	at knot//net.minecraft.server.MinecraftServer.processPacketsAndTick(MinecraftServer.java:1013)
	at knot//net.minecraft.server.MinecraftServer.runServer(MinecraftServer.java:752)
	at knot//net.minecraft.server.MinecraftServer.lambda$spin$0(MinecraftServer.java:310)
	at java.base/java.lang.Thread.run(Thread.java:1474)
[09:20:14] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[09:20:14] [RCON Client /127.0.0.1 #18/INFO]: Thread RCON Client /127.0.0.1 shutting down
[09:20:23] [Server thread/INFO]: System chat: MoonTester has made the advancement [Monster Hunter]
[09:20:25] [Server thread/INFO]: System chat: MoonTester has made the advancement [Regolith Mite]
[09:20:43] [Server thread/INFO]: System chat: MoonTester has made the advancement [Lunar Stalker]
[09:21:30] [Server thread/WARN]: Couldn't set damage of loot item 1 minecraft:structure_block
[09:21:40] [Server thread/INFO]: System chat: MoonTester has reached the goal [Selenite Brute]
[09:21:50] [Server thread/INFO]: System chat: MoonTester has made the advancement [Sentry Turret]
[09:22:39] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[09:22:39] [RCON Client /127.0.0.1 #19/INFO]: Thread RCON Client /127.0.0.1 shutting down
[09:22:39] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[09:22:39] [RCON Client /127.0.0.1 #20/INFO]: Thread RCON Client /127.0.0.1 shutting down
[09:23:01] [Server thread/INFO]: System chat: MoonTester has reached the goal [Scrap Metal]
[09:23:26] [Server thread/INFO]: System chat: MoonTester has reached the goal [Long Live the King]
[09:23:51] [Server thread/INFO]: System chat: MoonTester has reached the goal [Sunrise at Tycho]
[09:24:26] [Server thread/INFO]: System chat: MoonTester has reached the goal [Breach the Citadel]
[09:24:57] [Server thread/INFO]: System chat: MoonTester has made the advancement [Moon Crawler]
[09:26:59] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[09:26:59] [RCON Client /127.0.0.1 #21/INFO]: Thread RCON Client /127.0.0.1 shutting down
[09:26:59] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[09:26:59] [RCON Client /127.0.0.1 #22/INFO]: Thread RCON Client /127.0.0.1 shutting down
[09:27:10] [Server thread/INFO]: System chat: MoonTester has reached the goal [Great White Shark Hunter]
[09:27:19] [Server thread/INFO]: System chat: MoonTester has completed the challenge [Kraken Hunter]
[09:27:29] [Server thread/INFO]: System chat: MoonTester has made the advancement [Crocodile Hunter]
[09:27:48] [Server thread/INFO]: System chat: MoonTester has made the advancement [Lioness Hunter]
[09:27:57] [Server thread/INFO]: System chat: MoonTester has reached the goal [Tiger Hunter]
[09:28:07] [Server thread/INFO]: System chat: MoonTester has made the advancement [Hippopotamus Hunter]
[09:28:17] [Server thread/INFO]: System chat: MoonTester was doomed to fall by Rhinoceros
[09:28:17] [Server thread/INFO]: MoonTester lost connection: MoonTester died
[09:28:17] [Server thread/INFO]: System chat: MoonTester left the game
[09:29:04] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[09:29:04] [RCON Client /127.0.0.1 #23/INFO]: Thread RCON Client /127.0.0.1 shutting down
[09:29:05] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[09:29:05] [RCON Client /127.0.0.1 #24/INFO]: Thread RCON Client /127.0.0.1 shutting down
[09:31:10] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[09:31:10] [RCON Client /127.0.0.1 #25/INFO]: Thread RCON Client /127.0.0.1 shutting down
[09:31:10] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[09:31:10] [RCON Client /127.0.0.1 #26/INFO]: Thread RCON Client /127.0.0.1 shutting down
[09:32:50] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[09:32:50] [RCON Client /127.0.0.1 #27/INFO]: Thread RCON Client /127.0.0.1 shutting down
[09:32:50] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[09:32:50] [RCON Client /127.0.0.1 #28/INFO]: Thread RCON Client /127.0.0.1 shutting down
[09:32:50] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[09:32:50] [RCON Client /127.0.0.1 #29/INFO]: Thread RCON Client /127.0.0.1 shutting down
```
## Status
```
There are 1 of a max of 10 players online: [AFK] Farmbot
installed datapack: v9
```
## Last stormtalon/error log lines
```
[09:19:05] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Multi-version packs cannot support minimum version of less than 15, since this will leave versions in range unable to load pack.
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[09:19:08] [Worker-Main-2/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/stairs.mcfunction, ignoring
[09:19:08] [Worker-Main-2/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/slab.mcfunction, ignoring
[09:19:08] [Worker-Main-2/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/click_effects.mcfunction, ignoring
[09:19:08] [Worker-Main-2/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/both.mcfunction, ignoring
[09:19:08] [Worker-Main-2/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/enable/global_sitting.mcfunction, ignoring
[09:19:08] [Worker-Main-2/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/enable/block_sitting.mcfunction, ignoring
[09:19:08] [Worker-Main-2/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/disable/global_sitting.mcfunction, ignoring
[09:19:08] [Worker-Main-2/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/disable/block_sitting.mcfunction, ignoring
[09:19:30] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[09:19:30] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[09:19:30] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Multi-version packs cannot support minimum version of less than 15, since this will leave versions in range unable to load pack.
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[09:19:33] [Worker-Main-2/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/stairs.mcfunction, ignoring
[09:19:33] [Worker-Main-2/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/slab.mcfunction, ignoring
[09:19:33] [Worker-Main-2/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/click_effects.mcfunction, ignoring
[09:19:33] [Worker-Main-2/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/both.mcfunction, ignoring
[09:19:33] [Worker-Main-2/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/enable/global_sitting.mcfunction, ignoring
[09:19:33] [Worker-Main-2/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/enable/block_sitting.mcfunction, ignoring
[09:19:33] [Worker-Main-2/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/disable/global_sitting.mcfunction, ignoring
[09:19:33] [Worker-Main-2/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/disable/block_sitting.mcfunction, ignoring
[09:20:09] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[09:20:09] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[09:20:09] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Multi-version packs cannot support minimum version of less than 15, since this will leave versions in range unable to load pack.
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[09:20:11] [Server thread/ERROR]: Some mod tried to create a chunk update packet, without the packet context present! This will cause issues!
[09:20:11] [Server thread/ERROR]: Please report this to mods in the stack-trace below!
java.lang.IllegalStateException
```
