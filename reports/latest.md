# Stormtalon server report
time: 2026-12-09 10:32:01 UTC  (16:02 IST)
## Installed Moon v83 (sha1 64103f5f09f0583647d3a8f6ec85d631b46b6d26), previous one backed up as Moon_Datapack-20261209-103204.zip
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
[10:32:05] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[10:32:05] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[10:32:05] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Multi-version packs cannot support minimum version of less than 15, since this will leave versions in range unable to load pack.
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
```
## Commands from requests/commands.txt
(waited 60 s)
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
> data get storage moon:dbg qa.items.ench
```
Storage moon:dbg has the following contents: {abyss: 1, might: 1, vigor: 1, maul: 1, prowl: 1, rending: 1, venom: 1, stinger: 1, gills: 1, predator: 1, goring: 1, croc_skin: 1, thick_skin: 1, bleed: 1}
```
> data get storage moon:dbg qa.items.r
```
Storage moon:dbg has the following contents: {book_might: 1, scale_chestplate: 1, book_thick_skin: 1, grizzly_helmet: 1, seared_shark_steak_smelting: 1, book_vigor: 1, venom_fang: 1, stalker_helmet: 1, tusk_maul: 1, scale_leggings: 1, ironhide_helmet: 1, roast_bear_haunch_smoking: 1, horn_spear: 1, grizzly_boots: 1, roast_bear_haunch_campfire_cooking: 1, stalker_chestplate: 1, ink_night_vision: 1, book_predator: 1, ironhide_boots: 1, grilled_croc_tail_campfire_cooking: 1, book_bleed: 1, savanna_steak_smoking: 1, book_prowl: 1, calamari_smelting: 1, seared_shark_steak_campfire_cooking: 1, grizzly_chestplate: 1, chitin_shield: 1, ink_to_dye: 1, stinger_arrows: 1, stalker_leggings: 1, grilled_croc_tail_smoking: 1, book_rending: 1, book_stinger: 1, book_maul: 1, pride_chestplate: 1, pride_boots: 1, book_venom: 1, hide_to_leather: 1, stalker_boots: 1, grizzly_leggings: 1, savanna_steak_smelting: 1, grizzly_claws: 1, savanna_steak_campfire_cooking: 1, book_goring: 1, grilled_croc_tail_smelting: 1, roast_bear_haunch_smelting: 1, book_abyss: 1, shark_fin_soup: 1, book_croc_skin: 1, scale_boots: 1, seared_shark_steak_smoking: 1, ironhide_leggings: 1, ironhide_chestplate: 1, shark_sword: 1, calamari_smoking: 1, abyssal_trident: 1, pride_helmet: 1, scale_helmet: 1, pride_leggings: 1, book_gills: 1, calamari_campfire_cooking: 1}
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
[10:32:23] [ForkJoinPool.commonPool-worker-1/INFO]: Loaded 261 translation keys
[10:32:24] [RCON Client /127.0.0.1 #7/INFO]: Thread RCON Client /127.0.0.1 shutting down
[10:33:23] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[10:33:23] [RCON Client /127.0.0.1 #8/INFO]: Thread RCON Client /127.0.0.1 shutting down
[10:33:23] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[10:33:23] [RCON Client /127.0.0.1 #9/INFO]: Thread RCON Client /127.0.0.1 shutting down
[10:33:23] [Server thread/INFO]: MoonTester[local] logged in with entity id 739 at (3000.5, 150.0, 2990.5)
[10:33:23] [Server thread/INFO]: [Essential Commands] Loading PlayerData for player with uuid '85096a39-3837-3873-855f-0609cf53b0b7'.
[10:33:23] [Server thread/INFO]: System chat: MoonTester joined the game
[10:33:23] [Server thread/INFO]: [Essential Commands] Loading PlayerProfile for player with uuid '85096a39-3837-3873-855f-0609cf53b0b7'.
[10:33:23] [Server thread/INFO]: Not sending network capabilities to MoonTester as JamLib is not installed
[10:33:28] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[10:33:28] [RCON Client /127.0.0.1 #10/INFO]: Thread RCON Client /127.0.0.1 shutting down
[10:33:31] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[10:33:31] [RCON Client /127.0.0.1 #11/INFO]: Thread RCON Client /127.0.0.1 shutting down
[10:33:31] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[10:33:31] [RCON Client /127.0.0.1 #12/INFO]: Thread RCON Client /127.0.0.1 shutting down
[10:33:31] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[10:33:31] [RCON Client /127.0.0.1 #13/INFO]: Thread RCON Client /127.0.0.1 shutting down
[10:33:33] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[10:33:33] [Server thread/INFO]: MoonTester lost connection: Killed
[10:33:33] [Server thread/INFO]: System chat: MoonTester left the game
[10:33:33] [RCON Client /127.0.0.1 #14/INFO]: Thread RCON Client /127.0.0.1 shutting down
```
## Status
```
There are 1 of a max of 10 players online: Farmbot
installed datapack: v11
```
## Last stormtalon/error log lines
```
[10:30:38] [main/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[10:30:38] [main/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Multi-version packs cannot support minimum version of less than 15, since this will leave versions in range unable to load pack.
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[10:30:45] [Worker-Main-1/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/stairs.mcfunction, ignoring
[10:30:45] [Worker-Main-1/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/slab.mcfunction, ignoring
[10:30:45] [Worker-Main-1/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/click_effects.mcfunction, ignoring
[10:30:45] [Worker-Main-1/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/both.mcfunction, ignoring
[10:30:45] [Worker-Main-1/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/enable/global_sitting.mcfunction, ignoring
[10:30:45] [Worker-Main-1/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/enable/block_sitting.mcfunction, ignoring
[10:30:45] [Worker-Main-1/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/disable/global_sitting.mcfunction, ignoring
[10:30:45] [Worker-Main-1/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/disable/block_sitting.mcfunction, ignoring
[10:31:31] [Server thread/ERROR]: Tried to load unrecognized recipe: ResourceKey[minecraft:recipe / wild:horn_spear] removed now.
[10:31:31] [Server thread/ERROR]: Tried to load unrecognized recipe: ResourceKey[minecraft:recipe / wild:shark_tooth_sword] removed now.
[10:31:31] [Server thread/ERROR]: Tried to load unrecognized recipe: ResourceKey[minecraft:recipe / wild:croc_boots] removed now.
[10:31:31] [Server thread/ERROR]: Tried to load unrecognized recipe: ResourceKey[minecraft:recipe / wild:horn_spear] removed now.
[10:31:31] [Server thread/ERROR]: Tried to load unrecognized recipe: ResourceKey[minecraft:recipe / wild:shark_tooth_sword] removed now.
[10:31:31] [Server thread/ERROR]: Tried to load unrecognized recipe: ResourceKey[minecraft:recipe / wild:croc_boots] removed now.
[10:31:31] [Server thread/ERROR]: Some mod tried to create a chunk update packet, without the packet context present! This will cause issues!
[10:31:31] [Server thread/ERROR]: Please report this to mods in the stack-trace below!
java.lang.IllegalStateException
[10:32:05] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[10:32:05] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[10:32:05] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Multi-version packs cannot support minimum version of less than 15, since this will leave versions in range unable to load pack.
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[10:32:08] [Worker-Main-1/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/stairs.mcfunction, ignoring
[10:32:08] [Worker-Main-1/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/slab.mcfunction, ignoring
[10:32:08] [Worker-Main-1/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/click_effects.mcfunction, ignoring
[10:32:08] [Worker-Main-1/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/both.mcfunction, ignoring
[10:32:08] [Worker-Main-1/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/enable/global_sitting.mcfunction, ignoring
[10:32:08] [Worker-Main-1/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/enable/block_sitting.mcfunction, ignoring
[10:32:08] [Worker-Main-1/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/disable/global_sitting.mcfunction, ignoring
[10:32:08] [Worker-Main-1/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/disable/block_sitting.mcfunction, ignoring
```
