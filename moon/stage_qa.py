# Full automated QA with the Carpet bot "MoonTester". Results -> storage moon:dbg qa.
# Sections (run from requests/commands.txt with the bot spawned in the right dimension):
#   qa/mobs    : every Moon mob fights the bot 8 s, then is killed by the bot -> damage + drops
#   qa/bosses  : every Moon boss fights the bot 15 s, then is beaten down by the bot -> phases, death, shard, loot
#   qa/wild    : every Wild Earth animal fights the bot 8 s (water ones in a pool), then is killed -> damage + drops
#   qa/storm   : Stormtalon test summon at the End arena, 45 s of fight, then beaten down -> damage, death, feathers
#   qa/rocket  : a real rocket on Earth, fuelled incl. Stormtalon Feather + Dragon's Breath, launched -> Moon, then home
def _stage_qa():
    B = "@a[name=MoonTester,limit=1]"
    MOBS = ['mite', 'crawler', 'stalker', 'drifter', 'golem', 'mooncalf', 'selenite', 'spitter', 'brute', 'mdrone', 'turret', 'miner', 'sentinel', 'wraith']
    BOSSES = ["harvester", "grand_lunar", "monolith", "warden", "colossus"]
    WILD = ['shark', 'kraken', 'crocodile', 'lion', 'lioness', 'tiger', 'hippo', 'rhino', 'grizzly', 'gorilla', 'cobra', 'scorpion']
    AQUA = {'shark', 'kraken', 'crocodile'}
    HIT = f"minecraft:player_attack by {B}"
    tough = f"""effect give {B} minecraft:resistance 900 2 true
effect give {B} minecraft:regeneration 900 3 true
effect give {B} minecraft:saturation 900 0 true
effect give {B} minecraft:instant_health 1 10 true
effect give {B} minecraft:slow_falling 900 0 true"""
    reset = f"""execute as {B} run scoreboard players set @s moon.simdmg 0
execute as {B} run scoreboard players set @s moon.simdth 0
execute as {B} run scoreboard players set @s moon.o2 300
effect give {B} minecraft:instant_health 1 10 true"""
    def chain(prefix, items, body_a, body_b, body_c, wait_a, end_fn):
        for i, k in enumerate(items):
            nxt = f"function moon:qa/{prefix}_{i + 1}" if i + 1 < len(items) else f"function moon:qa/{end_fn}"
            fn(f"qa/{prefix}_{i}", reset + "\n" + body_a(k) + f"\nschedule function moon:qa/{prefix}_{i}b {wait_a}")
            fn(f"qa/{prefix}_{i}b", body_b(k) + f"\nschedule function moon:qa/{prefix}_{i}c 30t")
            fn(f"qa/{prefix}_{i}c", body_c(k) + "\n" + nxt)
    common = ["scoreboard objectives add moon.simdmg minecraft.custom:minecraft.damage_taken",
              "scoreboard objectives add moon.simdth deathCount"]

    # ------------------------------------------------------------------ A. Moon mobs (moon:moon 3000 150 3000)
    fn("qa/mobs", "\n".join(common) + """
data remove storage moon:dbg qa.mobs
execute in moon:moon run forceload add 2980 2980 3020 3020
schedule function moon:qa/mobs_go 2s
""")
    fn("qa/mobs_go", f"""
execute in moon:moon run fill 2980 149 2980 3020 149 3020 minecraft:andesite
execute in moon:moon run fill 2980 150 2980 3020 165 3000 minecraft:air
execute in moon:moon run fill 2980 150 3001 3020 165 3020 minecraft:air
execute in moon:moon run fill 2980 150 2980 3020 156 2980 minecraft:glass
execute in moon:moon run fill 2980 150 3020 3020 156 3020 minecraft:glass
execute in moon:moon run fill 2980 150 2980 2980 156 3020 minecraft:glass
execute in moon:moon run fill 3020 150 2980 3020 156 3020 minecraft:glass
execute as {B} in moon:moon run tp @s 3000 150 3000 0 0
function moon:test/sim_equip
{tough}
execute as {B} store success storage moon:dbg qa.recipes_unlocked byte 1 if entity @s[advancements={{moon:recipes=true}}]
function moon:qa/mob_0
""")
    chain("mob", MOBS,
          lambda k: f"execute as {B} at @s positioned ~5 ~ ~ run function moon:mob/{k}/spawn",
          lambda k: (f"execute as {B} store result storage moon:dbg qa.mobs.{k}.dmg_x10 int 1 run scoreboard players get @s moon.simdmg\n"
                     f"execute as {B} store result storage moon:dbg qa.mobs.{k}.o2 int 1 run scoreboard players get @s moon.o2\n"
                     f"execute as {B} at @s store result storage moon:dbg qa.mobs.{k}.alive int 1 if entity @e[tag=moon.mob.{k},distance=..30]\n"
                     f"execute as {B} at @s store result storage moon:dbg qa.mobs.{k}.body int 1 if entity @e[type=beastsmp:moon_{k},tag=moon.dbody,distance=..30]\n"
                     f"execute as {B} at @s as @e[tag=moon.mob.{k},distance=..30,limit=1] store result storage moon:dbg qa.mobs.{k}.body_riding int 1 on passengers if entity @s[type=beastsmp:moon_{k}]\n"
                     f"execute as {B} at @s store result storage moon:dbg qa.mobs.{k}.near_bot int 1 if entity @e[tag=moon.mob.{k},distance=..4]\n"
                     f"execute as {B} at @s as @e[tag=moon.mob.{k},distance=..30] run damage @s 2000 {HIT}"),
          lambda k: (f"execute as {B} at @s store result storage moon:dbg qa.mobs.{k}.drops int 1 if entity @e[type=minecraft:item,distance=..20]\n"
                     f"execute as {B} at @s as @e[type=minecraft:item,distance=..20,limit=1] run data modify storage moon:dbg qa.mobs.{k}.item set from entity @s Item.components.\"minecraft:item_name\"\n"
                     f"execute as {B} at @s store result storage moon:dbg qa.mobs.{k}.body_left int 1 if entity @e[type=beastsmp:moon_{k},distance=..30]\n"
                     f"execute as {B} at @s run kill @e[type=minecraft:item,distance=..20]\n"
                     "function moon:test/mobs_clear"),
          "8s", "mobs_end")
    fn("qa/mobs_end", "data modify storage moon:dbg qa.mobs_done set value 1b")

    # ------------------------------------------------------------------ B. Moon bosses (same platform)
    fn("qa/bosses_arena", """
execute in moon:moon run forceload add 2960 2960 3040 3040
execute in moon:moon run fill 2970 149 2970 3030 149 2999 minecraft:andesite
execute in moon:moon run fill 2970 149 3000 3030 149 3030 minecraft:andesite
execute in moon:moon run fill 2971 150 2971 3029 165 2999 minecraft:air
execute in moon:moon run fill 2971 150 3000 3029 165 3029 minecraft:air
execute in moon:moon run fill 2970 150 2970 3030 166 2970 minecraft:glass
execute in moon:moon run fill 2970 150 3030 3030 166 3030 minecraft:glass
execute in moon:moon run fill 2970 150 2970 2970 166 3030 minecraft:glass
execute in moon:moon run fill 3030 150 2970 3030 166 3030 minecraft:glass
execute in moon:moon run fill 2970 167 2970 3030 167 3030 minecraft:glass
""")
    fn("qa/bosses", "\n".join(common) + f"""
data remove storage moon:dbg qa.bosses
function moon:qa/bosses_arena
execute as {B} in moon:moon run tp @s 3000 150 3000 0 0
function moon:test/sim_equip
{tough}
function moon:qa/boss_0
""")
    for i, b in enumerate(BOSSES):
        nxt = f"function moon:qa/boss_{i + 1}" if i + 1 < len(BOSSES) else "data modify storage moon:dbg qa.bosses_done set value 1b"
        fn(f"qa/boss_{i}", reset + f"""
execute as {B} at @s positioned ~9 ~ ~ rotated 90 0 run function moon:boss/test/summon_{b}
scoreboard players set #qah moon 0
schedule function moon:qa/boss_{i}b 15s
""")
        fn(f"qa/boss_{i}b", f"""
execute as {B} store result storage moon:dbg qa.bosses.{b}.dmg_x10 int 1 run scoreboard players get @s moon.simdmg
execute as {B} store result storage moon:dbg qa.bosses.{b}.deaths int 1 run scoreboard players get @s moon.simdth
execute as {B} store result storage moon:dbg qa.bosses.{b}.o2 int 1 run scoreboard players get @s moon.o2
execute as @e[type=minecraft:ravager,tag=moon.fbase,limit=1] store result storage moon:dbg qa.bosses.{b}.hp_start int 1 run scoreboard players get @s moon.fhp
execute store result storage moon:dbg qa.bosses.{b}.body int 1 if entity @e[type=beastsmp:{b},tag=moon.fpm]
execute as @e[type=minecraft:ravager,tag=moon.fbase,limit=1] at @s store result storage moon:dbg qa.bosses.{b}.body_on_boss int 1 if entity @e[type=beastsmp:{b},tag=moon.fpm,distance=..1]
execute store result storage moon:dbg qa.bosses.{b}.old_parts int 1 if entity @e[type=minecraft:block_display,tag=moon.fp.{b}]
effect give {B} minecraft:instant_health 1 10 true
function moon:qa/boss_{i}h
""")
        fn(f"qa/boss_{i}h", f"""
# the bot keeps hitting (and breaks pylons / crystal shards) every 10 ticks, up to 60 times
scoreboard players add #qah moon 1
execute as @e[type=minecraft:ravager,tag=moon.fbase,limit=1] run damage @s 120 {HIT}
execute as @e[type=minecraft:interaction,tag=moon.fx_pylon] run data merge entity @s {{attack:{{player:[I;1,2,3,4],timestamp:1L}}}}
execute as @e[type=minecraft:interaction,tag=moon.fx_shard] run data merge entity @s {{attack:{{player:[I;1,2,3,4],timestamp:1L}}}}
execute as @e[type=minecraft:ravager,tag=moon.fbase,limit=1] store result storage moon:dbg qa.bosses.{b}.phase int 1 run scoreboard players get @s moon.fph
execute as @e[type=minecraft:ravager,tag=moon.fbase,limit=1] store result storage moon:dbg qa.bosses.{b}.hp_now int 1 run scoreboard players get @s moon.fhp
execute store result storage moon:dbg qa.bosses.{b}.hits int 1 run scoreboard players get #qah moon
execute as @e[type=minecraft:ravager,tag=moon.fbase,limit=1] run data modify storage moon:dbg qa.bosses.{b}.base_pos set from entity @s Pos
execute as {B} run data modify storage moon:dbg qa.bosses.{b}.bot_pos set from entity @s Pos
execute store result storage moon:dbg qa.bosses.{b}.bot_in_fight int 1 if entity @a[name=MoonTester,limit=1,tag=moon.fin]
execute if entity @e[type=minecraft:ravager,tag=moon.fbase] if score #qah moon matches ..59 run return run schedule function moon:qa/boss_{i}h 10t
schedule function moon:qa/boss_{i}c 3s
""")
        fn(f"qa/boss_{i}c", f"""
execute store success storage moon:dbg qa.bosses.{b}.killed byte 1 unless entity @e[type=minecraft:ravager,tag=moon.fbase]
execute store result storage moon:dbg qa.bosses.{b}.body_left int 1 if entity @e[type=beastsmp:{b}]
data modify storage moon:dbg qa.bosses.{b}.defeated_flag set from storage moon:boss defeated.{b}
execute as {B} store result storage moon:dbg qa.bosses.{b}.shards_in_inv int 1 run clear @s minecraft:command_block_minecart[minecraft:custom_data~{{moon:{{core_shard:"{b}"}}}}] 0
execute as {B} at @s store result storage moon:dbg qa.bosses.{b}.loot_items int 1 if entity @e[type=minecraft:item,distance=..40]
execute as {B} at @s run kill @e[type=minecraft:item,distance=..40]
function moon:boss/test/despawn_all
kill @e[type=minecraft:marker,tag=moon.farena,x=2950,y=100,z=2950,dx=100,dy=100,dz=100]
{nxt}
""")

    # ------------------------------------------------------------------ C. Wild Earth (overworld 5000 300 5000; pool at 5020..5031)
    fn("qa/wild", "\n".join(common) + """
data remove storage moon:dbg qa.wild
execute in minecraft:overworld run forceload add 4990 4990 5040 5040
schedule function moon:qa/wild_go 2s
""")
    fn("qa/wild_go", f"""
execute in minecraft:overworld run fill 4995 299 4995 5035 299 5035 minecraft:grass_block
execute in minecraft:overworld run fill 4995 300 4995 5035 312 5035 minecraft:air
execute in minecraft:overworld run fill 4994 299 4994 5036 306 4994 minecraft:glass
execute in minecraft:overworld run fill 4994 299 5036 5036 306 5036 minecraft:glass
execute in minecraft:overworld run fill 4994 299 4994 4994 306 5036 minecraft:glass
execute in minecraft:overworld run fill 5036 299 4994 5036 306 5036 minecraft:glass
execute in minecraft:overworld run fill 5020 295 5020 5031 299 5031 minecraft:stone outline
execute in minecraft:overworld run fill 5021 296 5021 5030 299 5030 minecraft:water
execute as {B} in minecraft:overworld run tp @s 5005 300 5005 0 0
{tough}
function moon:qa/wild_0
""")
    chain("wild", WILD,
          lambda k: (f"execute as {B} in minecraft:overworld run tp @s 5025 297 5025\nexecute in minecraft:overworld positioned 5028 297 5028 run function wild:spawn/{k}"
                     if k in AQUA else
                     f"execute as {B} in minecraft:overworld run tp @s 5005 300 5005\nexecute in minecraft:overworld positioned 5011 300 5005 run function wild:spawn/{k}"),
          lambda k: (f"execute as {B} store result storage moon:dbg qa.wild.{k}.dmg_x10 int 1 run scoreboard players get @s moon.simdmg\n"
                     f"execute as {B} store result storage moon:dbg qa.wild.{k}.deaths int 1 run scoreboard players get @s moon.simdth\n"
                     f"execute in minecraft:overworld positioned 5015 299 5015 store result storage moon:dbg qa.wild.{k}.alive int 1 if entity @e[tag=wild.{k},distance=..40]\n"
                     f"execute in minecraft:overworld positioned 5015 299 5015 store result storage moon:dbg qa.wild.{k}.is_mod int 1 if entity @e[tag=wild.{k},tag=wild.mod,distance=..40]\n"
                     f"execute as {B} at @s store result storage moon:dbg qa.wild.{k}.near_bot int 1 if entity @e[tag=wild.{k},distance=..4]\n"
                     f"advancement revoke {B} only wild:kill/{k}\n"
                     f"execute in minecraft:overworld positioned 5015 299 5015 as @e[tag=wild.{k},distance=..40] run damage @s 2000 {HIT}"),
          lambda k: (f"execute in minecraft:overworld positioned 5015 299 5015 store result storage moon:dbg qa.wild.{k}.drops int 1 if entity @e[type=minecraft:item,distance=..40]\n"
                     f"execute in minecraft:overworld positioned 5015 299 5015 as @e[type=minecraft:item,distance=..40,limit=1] run data modify storage moon:dbg qa.wild.{k}.item set from entity @s Item\n"
                     "execute in minecraft:overworld positioned 5015 299 5015 run kill @e[type=minecraft:item,distance=..40]\n"
                     f"execute store result storage moon:dbg qa.wild.{k}.credit int 1 if entity {B[:-1]},advancements={{wild:kill/{k}=true}}]\n"
                     "function wild:test/clear"),
          "8s", "wild_end")
    fn("qa/wild_end", """
execute in minecraft:overworld run fill 5020 295 5020 5031 299 5031 minecraft:air
execute in minecraft:overworld run fill 4994 299 4994 5036 306 5036 minecraft:air
execute in minecraft:overworld run forceload remove 4990 4990 5040 5040
data modify storage moon:dbg qa.wild_done set value 1b
""")

    # ------------------------------------------------------------------ D. Stormtalon (bot spawned in the End near the arena)
    fn("qa/storm", "\n".join(common) + f"""
data remove storage moon:dbg qa.storm
execute in minecraft:the_end run forceload add 1848 -2312 2008 -2152
{tough}
effect give {B} minecraft:slow_falling 10 0 true
schedule function moon:qa/storm_a 3s
""")
    fn("qa/storm_a", f"""
execute as {B} in minecraft:the_end positioned 1928 0 -2200 positioned over motion_blocking run tp @s ~ ~ ~
{reset}
execute as {B} at @s run function stormtalon:boss/summon_test
schedule function moon:qa/storm_b 45s
""")
    fn("qa/storm_b", f"""
execute as {B} store result storage moon:dbg qa.storm.dmg_x10 int 1 run scoreboard players get @s moon.simdmg
execute as {B} store result storage moon:dbg qa.storm.deaths int 1 run scoreboard players get @s moon.simdth
execute store result storage moon:dbg qa.storm.boss_alive int 1 if entity @e[type=minecraft:ravager,tag=st.boss]
execute store result storage moon:dbg qa.storm.body int 1 if entity @e[type=beastsmp:stormtalon,tag=st.body]
execute as @e[type=minecraft:ravager,tag=st.base,limit=1] at @s store result storage moon:dbg qa.storm.body_on_boss int 1 if entity @e[type=beastsmp:stormtalon,distance=..1]
execute store result storage moon:dbg qa.storm.old_parts int 1 if entity @e[type=minecraft:item_display,tag=st.part]
function stormtalon:dbg/status
data modify storage moon:dbg qa.storm.status set from storage stormtalon:dbg s
scoreboard players set #qah moon 0
function moon:qa/storm_h
""")
    fn("qa/storm_h", f"""
scoreboard players add #qah moon 1
execute as @e[type=minecraft:ravager,tag=st.boss,limit=1] run damage @s 150 {HIT}
execute if entity @e[type=minecraft:ravager,tag=st.boss] if score #qah moon matches 20.. run function stormtalon:boss/hurt
execute store result storage moon:dbg qa.storm.hp_now int 1 run scoreboard players get #hp st.v
execute store result storage moon:dbg qa.storm.hits int 1 run scoreboard players get #qah moon
execute if entity @e[type=minecraft:ravager,tag=st.boss] if score #qah moon matches ..120 run return run schedule function moon:qa/storm_h 10t
schedule function moon:qa/storm_c 4s
""")
    fn("qa/storm_c", f"""
execute store success storage moon:dbg qa.storm.killed byte 1 unless entity @e[type=minecraft:ravager,tag=st.boss]
execute store result storage moon:dbg qa.storm.body_left int 1 if entity @e[type=beastsmp:stormtalon]
function stormtalon:dbg/status
data modify storage moon:dbg qa.storm.after set from storage stormtalon:dbg s
execute as {B} at @s store result storage moon:dbg qa.storm.drops int 1 if entity @e[type=minecraft:item,distance=..60]
execute as {B} store result storage moon:dbg qa.storm.feathers_in_inv int 1 run clear @s minecraft:jigsaw 0
execute as {B} at @s run kill @e[type=minecraft:item,distance=..60]
function stormtalon:boss/despawn
scoreboard players set #test st.v 0
execute in minecraft:the_end run forceload remove 1848 -2312 2008 -2152
data modify storage moon:dbg qa.storm_done set value 1b
""")

    # ------------------------------------------------------------------ E. Rocket round trip (Earth 5100 300 5100 -> Moon -> Earth)
    import math as _mm
    rk = dict(PAD); rk.update(R)
    blk = {p: ("minecraft:" + n, pr) for p, (n, pr) in rk.items()}
    for x in range(-4, 5):
        for z in range(-4, 5): blk.setdefault((x, -1, z), ("minecraft:stone", {}))
    rmn = tuple(min(p[i] for p in blk) for i in range(3))
    open(os.path.join(OUT, "data/moon/structure/qa_rocket.nbt"), "wb").write(structure_nbt(blk))
    bx, by, bz = 5100, 200, 5100                     # pad centre (lodestone)
    fx, fy, fz = 0, 2, -1                            # fuel barrel offset (rotation 0)
    feather = 'minecraft:jigsaw[minecraft:item_model="stormtalon:stormtalon_feather",minecraft:item_name={text:"Stormtalon Feather",color:"gold"},minecraft:rarity="epic"]'
    fn("qa/rocket", "\n".join(common) + f"""
data remove storage moon:dbg qa.rocket
execute in minecraft:overworld run forceload add {bx - 10} {bz - 10} {bx + 10} {bz + 10}
schedule function moon:qa/rocket_b 2s
""")
    fn("qa/rocket_b", f"""
execute in minecraft:overworld run fill {bx - 8} {by - 2} {bz - 8} {bx + 8} {by + 20} {bz + 8} minecraft:air
execute in minecraft:overworld run place template moon:qa_rocket {bx + rmn[0]} {by + rmn[1]} {bz + rmn[2]}
execute in minecraft:overworld run item replace block {bx + fx} {by + fy} {bz + fz} container.0 with minecraft:blaze_rod 16
execute in minecraft:overworld run item replace block {bx + fx} {by + fy} {bz + fz} container.1 with minecraft:fire_charge 16
execute in minecraft:overworld run item replace block {bx + fx} {by + fy} {bz + fz} container.2 with {feather} 1
execute in minecraft:overworld run item replace block {bx + fx} {by + fy} {bz + fz} container.3 with minecraft:dragon_breath 1
execute as {B} in minecraft:overworld run tp @s {bx}.5 {by + 10} {bz}.5 0 0
{tough}
item replace entity {B} armor.head with {HELMET}
scoreboard players enable {B} moon.launch
schedule function moon:qa/rocket_c 2s
""")
    fn("qa/rocket_c", f"""
execute as {B} at @s store result storage moon:dbg qa.rocket.ready int 1 run function moon:rocket/ready
execute as {B} run trigger moon.launch set 1
schedule function moon:qa/rocket_d 40s
""")
    fn("qa/rocket_d", f"""
execute as {B} run data modify storage moon:dbg qa.rocket.after_launch.dim set from entity @s Dimension
execute as {B} run data modify storage moon:dbg qa.rocket.after_launch.pos set from entity @s Pos
execute store result storage moon:dbg qa.rocket.after_launch.flight int 1 run scoreboard players get #flight moon
execute in minecraft:overworld store success storage moon:dbg qa.rocket.earth_pad_kept byte 1 if block {bx} {by} {bz} minecraft:lodestone
execute as {B} at @s store result storage moon:dbg qa.rocket.pad_markers_near int 1 if entity @e[type=minecraft:marker,tag=moon.pad,distance=..24]
execute as {B} at @s as @e[type=minecraft:marker,tag=moon.pad,distance=..24,sort=nearest,limit=1] run data modify storage moon:dbg qa.rocket.moon_pad set from entity @s Pos
execute as {B} at @s align xyz positioned ~0.5 ~-10 ~0.5 run function moon:qa/rocket_refuel
schedule function moon:qa/rocket_d2 1s
schedule function moon:qa/rocket_e 40s
""")
    refuel = []
    for (dx, dz) in ((0, -1), (1, 0), (0, 1), (-1, 0)):
        for slot, it in ((0, "blaze_rod"), (1, "fire_charge")):
            refuel.append(f"execute if block ~{dx} ~2 ~{dz} minecraft:barrel run item replace block ~{dx} ~2 ~{dz} container.{slot} with minecraft:{it} 8")
        refuel.append(f"execute if block ~{dx} ~2 ~{dz} minecraft:barrel run data modify storage moon:dbg qa.rocket.barrel_found set value 1b")
    fn("qa/rocket_refuel", "\n".join(refuel) + f"""
execute store success storage moon:dbg qa.rocket.landed_rocket_complete byte 1 if block ~ ~9 ~ minecraft:beacon
execute store success storage moon:dbg qa.rocket.landed_pad_lodestone byte 1 if block ~ ~ ~ minecraft:lodestone
""")
    fn("qa/rocket_d2", f"""
execute as {B} at @s store result storage moon:dbg qa.rocket.ready_home int 1 run function moon:rocket/ready
scoreboard players enable {B} moon.launch
execute as {B} run trigger moon.launch set 1
""")
    fn("qa/rocket_e", f"""
execute as {B} run data modify storage moon:dbg qa.rocket.after_return.dim set from entity @s Dimension
execute as {B} run data modify storage moon:dbg qa.rocket.after_return.pos set from entity @s Pos
execute store result storage moon:dbg qa.rocket.after_return.flight int 1 run scoreboard players get #flight moon
execute in minecraft:overworld run fill {bx - 8} {by - 2} {bz - 8} {bx + 8} {by + 20} {bz + 8} minecraft:air
execute in minecraft:overworld run forceload remove {bx - 10} {bz - 10} {bx + 10} {bz + 10}
data modify storage moon:dbg qa.rocket_done set value 1b
""")
    fn("test/qa_colossus", "\n".join(common) + f"""
function moon:qa/bosses_arena
execute as {B} in moon:moon run tp @s 3000 150 3000 0 0
function moon:test/sim_equip
{tough}
function moon:qa/boss_4
""")

    # ------------------------------------------------------------------ F. Wild Earth natural spawning: find a savanna, stand there, count
    pts = []
    for r in range(1, 7):
        for k in range(8 * r):
            a = 2 * math.pi * k / (8 * r)
            pts.append((int(r * 700 * math.cos(a)), int(r * 700 * math.sin(a))))
    fn("test/qa_wildspawn", "\n".join(common) + f"""
data remove storage moon:dbg qa.ws
{tough}
effect give {B} minecraft:slow_falling 900 0 true
function moon:qa/ws_0
""")
    for i, (x, z) in enumerate(pts):
        nxt = f"function moon:qa/ws_{i + 1}" if i + 1 < len(pts) else "data modify storage moon:dbg qa.ws.result set value \"no savanna found\""
        fn(f"qa/ws_{i}", f"""
execute as {B} in minecraft:overworld run tp @s {x} 200 {z}
schedule function moon:qa/ws_{i}c 2s
""")
        fn(f"qa/ws_{i}c", f"""
data modify storage moon:dbg qa.ws.tried set value {i + 1}
execute as {B} at @s if biome ~ ~ ~ #minecraft:is_savanna run return run function moon:qa/ws_found
{nxt}
""")
    fn("qa/ws_found", f"""
execute as {B} at @s positioned over motion_blocking run tp @s ~ ~ ~
execute as {B} run data modify storage moon:dbg qa.ws.pos set from entity @s Pos
execute as {B} run data modify storage moon:dbg qa.ws.gamemode set from entity @s playerGameType
data modify storage moon:dbg qa.ws.wild_config set from storage wild:config
schedule function moon:qa/ws_n0 20s
""")
    fn("qa/ws_n0", f"""
execute as {B} at @s store result storage moon:dbg qa.ws.animals_20s int 1 if entity @e[tag=wild.animal,distance=..100]
schedule function moon:qa/ws_n1 40s
""")
    fn("qa/ws_n1", f"""
execute as {B} at @s store result storage moon:dbg qa.ws.animals_60s int 1 if entity @e[tag=wild.animal,distance=..100]
execute store result storage moon:dbg qa.ws.animals_world_60s int 1 if entity @e[tag=wild.animal]
execute as {B} at @s store result storage moon:dbg qa.ws.villagers_near int 1 if entity @e[type=#wild:guarded,distance=..80]
execute as {B} at @s store result storage moon:dbg qa.ws.traders_near int 1 if entity @e[type=minecraft:wandering_trader,distance=..80]
schedule function moon:qa/ws_n2 90s
""")
    fn("qa/ws_n2", f"""
execute as {B} at @s store result storage moon:dbg qa.ws.animals_150s int 1 if entity @e[tag=wild.animal,distance=..100]
execute store result storage moon:dbg qa.ws.animals_world_150s int 1 if entity @e[tag=wild.animal]
execute as {B} store result storage moon:dbg qa.ws.bot_deaths int 1 run scoreboard players get @s moon.simdth
execute as {B} at @s as @e[tag=wild.animal,distance=..100,limit=1] run data modify storage moon:dbg qa.ws.example set from entity @s CustomName
execute as {B} at @s store result storage moon:dbg qa.ws.herd_animals_64 int 1 if entity @e[type=#wild:farm,distance=..64]
execute store result storage moon:dbg qa.ws.total int 1 run scoreboard players get #total wild
execute store result storage moon:dbg qa.ws.rate int 1 run scoreboard players get #rate wild
data modify storage moon:dbg qa.ws.done set value 1b
""")


    # ------------------------------------------------------------------ F2. same natural-spawn check in other biomes (swamp, plains, desert, forest)
    for bname, btest in (("swamp", "minecraft:swamp"), ("plains", "minecraft:plains"), ("desert", "minecraft:desert"), ("forest", "#minecraft:is_forest")):
        fn(f"test/qa_ws_{bname}", "\n".join(common) + f"""
data remove storage moon:dbg qa.ws
data modify storage moon:dbg qa.ws.biome set value "{bname}"
{tough}
effect give {B} minecraft:slow_falling 900 0 true
function moon:qa/ws{bname}_0
""")
        for i, (x, z) in enumerate(pts):
            nxt = f"function moon:qa/ws{bname}_{i + 1}" if i + 1 < len(pts) else "data modify storage moon:dbg qa.ws.result set value \"biome not found\""
            fn(f"qa/ws{bname}_{i}", f"""
execute as {B} in minecraft:overworld run tp @s {x + 350} 200 {z + 350}
schedule function moon:qa/ws{bname}_{i}c 2s
""")
            fn(f"qa/ws{bname}_{i}c", f"""
data modify storage moon:dbg qa.ws.tried set value {i + 1}
execute as {B} at @s if biome ~ ~ ~ {btest} run return run function moon:qa/ws_found
{nxt}
""")
    # ------------------------------------------------------------------ G. Moon natural spawning: stand on open regolith, count
    fn("test/qa_moonspawn", "\n".join(common) + f"""
data remove storage moon:dbg qa.ms
execute as {B} in moon:moon run tp @s 2000 200 2000
effect give {B} minecraft:slow_falling 900 0 true
schedule function moon:qa/ms_a 3s
""")
    fn("qa/ms_a", f"""
execute as {B} at @s positioned over motion_blocking run tp @s ~ ~ ~
function moon:test/sim_equip
{tough}
execute as {B} run data modify storage moon:dbg qa.ms.pos set from entity @s Pos
execute store result storage moon:dbg qa.ms.day int 1 run scoreboard players get #day moon
execute as {B} at @s store success storage moon:dbg qa.ms.open_sky byte 1 if predicate moon:sky
schedule function moon:qa/ms_b 20s
""")
    def cnt(t):
        return (f"execute as {B} at @s store result storage moon:dbg qa.ms.mobs_{t} int 1 if entity @e[tag=moon.mob,type=!minecraft:block_display,type=!minecraft:item_display,type=!minecraft:interaction,type=!minecraft:marker,distance=..48]\n"
                + "\n".join(f"execute as {B} at @s store result storage moon:dbg qa.ms.k_{t}.{k} int 1 if entity @e[tag=moon.mob.{k},type=!minecraft:block_display,type=!minecraft:item_display,distance=..48]" for k in MOBS))
    fn("qa/ms_b", cnt("20s") + "\nschedule function moon:qa/ms_c 40s")
    fn("qa/ms_c", cnt("60s") + "\nschedule function moon:qa/ms_d 90s")
    fn("qa/ms_d", cnt("150s") + f"""
execute as {B} store result storage moon:dbg qa.ms.bot_deaths int 1 run scoreboard players get @s moon.simdth
data modify storage moon:dbg qa.ms.done set value 1b
""")

    # ------------------------------------------------------------------ H. live check: every online player (not bots) and the Wild animals around them
    fn("test/qa_players", """
data remove storage moon:dbg qa.pl
execute as @a[name=!Farmbot,name=!FarmBot,name=!MoonTester] at @s run function moon:qa/pl_one
execute store result storage moon:dbg qa.pl_world_animals int 1 if entity @e[tag=wild.animal]
execute store result storage moon:dbg qa.pl_night int 1 run scoreboard players get #night wild
""")
    fn("qa/pl_one", """
data modify storage moon:dbg qa.pl append value {}
data modify storage moon:dbg qa.pl[-1].pos set from entity @s Pos
data modify storage moon:dbg qa.pl[-1].dim set from entity @s Dimension
data modify storage moon:dbg qa.pl[-1].gamemode set from entity @s playerGameType
execute store result storage moon:dbg qa.pl[-1].animals_96 int 1 if entity @e[tag=wild.animal,distance=..96]
execute store result storage moon:dbg qa.pl[-1].villagers_48 int 1 if entity @e[type=#wild:guarded,distance=..48]
execute store result storage moon:dbg qa.pl[-1].desert int 1 if biome ~ ~ ~ minecraft:desert
execute store result storage moon:dbg qa.pl[-1].savanna int 1 if biome ~ ~ ~ #minecraft:is_savanna
execute store result storage moon:dbg qa.pl[-1].jungle int 1 if biome ~ ~ ~ #minecraft:is_jungle
execute store result storage moon:dbg qa.pl[-1].ground_ok int 1 positioned over motion_blocking_no_leaves if block ~ ~-1 ~ #wild:natural_ground
execute as @e[tag=wild.animal,distance=..96,limit=1,sort=nearest] run data modify storage moon:dbg qa.pl[-1].nearest set from entity @s CustomName
""")

    # ------------------------------------------------------------------ I. dens in freshly generated chunks (overworld + Moon)
    fn("test/qa_dens", "\n".join(common) + f"""
data remove storage moon:dbg qa.dens
{tough}
effect give {B} minecraft:slow_falling 900 0 true
execute as {B} in minecraft:overworld run tp @s 30000 220 30000
schedule function moon:qa/dens_b 25s
""")
    fn("qa/dens_b", f"""
execute as {B} at @s store result storage moon:dbg qa.dens.earth_markers_200 int 1 if entity @e[type=minecraft:marker,tag=wild.den,distance=..200]
execute as {B} at @s store result storage moon:dbg qa.dens.earth_animals_100 int 1 if entity @e[tag=wild.animal,distance=..100]
execute as {B} at @s positioned over motion_blocking run tp @s ~ ~ ~
schedule function moon:qa/dens_c 40s
""")
    fn("qa/dens_c", f"""
execute as {B} at @s store result storage moon:dbg qa.dens.earth_animals_after_40s int 1 if entity @e[tag=wild.animal,distance=..100]
execute store result storage moon:dbg qa.dens.earth_den_pops int 1 run scoreboard players get #st_den wild
execute as {B} in moon:moon run tp @s 6000 200 6000
schedule function moon:qa/dens_d 25s
""")
    fn("qa/dens_d", f"""
execute as {B} at @s store result storage moon:dbg qa.dens.moon_markers_200 int 1 if entity @e[type=minecraft:marker,tag=moon.den,distance=..200]
execute as {B} at @s positioned over motion_blocking run tp @s ~ ~ ~
function moon:test/sim_equip
{tough}
schedule function moon:qa/dens_e 40s
""")
    fn("qa/dens_e", f"""
execute as {B} at @s store result storage moon:dbg qa.dens.moon_mobs_48 int 1 if entity @e[tag=moon.mob,type=!minecraft:block_display,type=!minecraft:item_display,type=!minecraft:interaction,type=!minecraft:marker,distance=..48]
execute store result storage moon:dbg qa.dens.moon_den_pops int 1 run scoreboard players get #dens moon.d
data modify storage moon:dbg qa.dens.done set value 1b
""")

    fn("test/qa_den_earth", "\n".join(common) + f"""
data remove storage moon:dbg qa.de
{tough}
effect give {B} minecraft:slow_falling 900 0 true
execute as {B} in minecraft:overworld run tp @s 30000 220 30000
schedule function moon:qa/de_b 15s
""")
    fn("qa/de_b", f"""
function wild:test/clear
execute as {B} at @s as @e[type=minecraft:marker,tag=wild.den,distance=..300,sort=nearest,limit=1] run data modify storage moon:dbg qa.de.den_pos set from entity @s Pos
execute as {B} at @s at @e[type=minecraft:marker,tag=wild.den,distance=..300,sort=nearest,limit=1] run tp {B} ~30 220 ~
execute as {B} at @s run scoreboard players reset @e[type=minecraft:marker,tag=wild.den,distance=..300] wild.t
schedule function moon:qa/de_c 4s
""")
    fn("qa/de_c", f"""
execute as {B} at @s positioned over motion_blocking run tp @s ~ ~ ~
execute store result storage moon:dbg qa.de.pops_before int 1 run scoreboard players get #st_den wild
schedule function moon:qa/de_d 15s
""")
    fn("qa/de_d", f"""
execute store result storage moon:dbg qa.de.pops_after int 1 run scoreboard players get #st_den wild
execute as {B} at @s store result storage moon:dbg qa.de.animals_80 int 1 if entity @e[tag=wild.animal,distance=..80]
execute as {B} at @s as @e[tag=wild.animal,distance=..80,sort=nearest,limit=1] run data modify storage moon:dbg qa.de.nearest set from entity @s CustomName
execute as {B} at @s as @e[tag=wild.animal,distance=..80,sort=nearest,limit=1] run data modify storage moon:dbg qa.de.nearest_pos set from entity @s Pos
data modify storage moon:dbg qa.de.done set value 1b
""")

    # ------------------------------------------------------------------ J. crocodile hitbox: hits on the model's interaction box must hurt and kill it
    fn("test/qa_croc", "\n".join(common) + f"""
data remove storage moon:dbg qa.croc
execute in minecraft:overworld run forceload add 4990 4990 5040 5040
schedule function moon:qa/croc_b 2s
""")
    fn("qa/croc_b", f"""
execute in minecraft:overworld run fill 4995 299 4995 5035 299 5035 minecraft:grass_block
execute in minecraft:overworld run fill 4995 300 4995 5035 310 5035 minecraft:air
execute in minecraft:overworld run fill 5020 295 5020 5031 299 5031 minecraft:stone outline
execute in minecraft:overworld run fill 5021 296 5021 5030 299 5030 minecraft:water
execute as {B} in minecraft:overworld run tp @s 5019 300 5025 -90 0
item replace entity {B} weapon.mainhand with minecraft:iron_sword
{tough}
function wild:test/clear
execute in minecraft:overworld positioned 5024 298 5025 run function wild:spawn/crocodile
scoreboard players set #qah moon 0
schedule function moon:qa/croc_c 3s
""")
    fn("qa/croc_c", f"""
execute in minecraft:overworld store result storage moon:dbg qa.croc.hitboxes int 1 if entity @e[type=minecraft:interaction,tag=wild.hit,x=5000,y=280,z=5000,dx=40,dy=40,dz=40]
execute as @e[tag=wild.crocodile,limit=1] store result storage moon:dbg qa.croc.hp_start float 1 run data get entity @s Health
function moon:qa/croc_h
""")
    fn("qa/croc_h", f"""
scoreboard players add #qah moon 1
data modify storage moon:dbg atk set value {{timestamp:1L}}
data modify storage moon:dbg atk.player set from entity {B} UUID
execute as @e[type=minecraft:interaction,tag=wild.hit,x=5000,y=280,z=5000,dx=40,dy=40,dz=40] run data modify entity @s attack set from storage moon:dbg atk
execute as @e[tag=wild.crocodile,limit=1] store result storage moon:dbg qa.croc.hp_now float 1 run data get entity @s Health
execute store result storage moon:dbg qa.croc.hits int 1 run scoreboard players get #qah moon
execute if entity @e[tag=wild.crocodile] if score #qah moon matches ..30 run return run schedule function moon:qa/croc_h 15t
schedule function moon:qa/croc_d 2s
""")
    fn("qa/croc_d", f"""
execute store success storage moon:dbg qa.croc.killed byte 1 unless entity @e[tag=wild.crocodile]
execute in minecraft:overworld store result storage moon:dbg qa.croc.hitboxes_left int 1 if entity @e[type=minecraft:interaction,tag=wild.hit,x=5000,y=280,z=5000,dx=40,dy=40,dz=40]
execute as {B} store result storage moon:dbg qa.croc.bot_deaths int 1 run scoreboard players get @s moon.simdth
function wild:test/clear
execute in minecraft:overworld run fill 4995 295 4995 5035 310 5035 minecraft:air
execute in minecraft:overworld run forceload remove 4990 4990 5040 5040
data modify storage moon:dbg qa.croc.done set value 1b
""")

    # ------------------------------------------------------------------ K. Void Reaver vs a player in full Protection IV netherite (no Resistance potion)
    fn("test/qa_reaver", "\n".join(common) + f"""
data remove storage moon:dbg qa.rv
execute in moon:moon run forceload add 2960 2960 3040 3040
execute as {B} in moon:moon run tp @s 3000 150 3000 0 0
function moon:test/sim_equip
item replace entity {B} armor.chest with minecraft:netherite_chestplate[minecraft:enchantments={{protection:4,unbreaking:3}}]
item replace entity {B} armor.legs with minecraft:netherite_leggings[minecraft:enchantments={{protection:4,unbreaking:3}}]
item replace entity {B} armor.feet with minecraft:netherite_boots[minecraft:enchantments={{protection:4,unbreaking:3}}]
effect clear {B}
effect give {B} minecraft:instant_health 1 10 true
execute as {B} run scoreboard players set @s moon.simdmg 0
execute as {B} run scoreboard players set @s moon.simdth 0
execute in moon:moon positioned 3000 150 3012 run function moon:mob/reaver/spawn
schedule function moon:qa/rv_b 15s
""")
    fn("qa/rv_b", f"""
execute as {B} store result storage moon:dbg qa.rv.dmg_taken_x10_15s int 1 run scoreboard players get @s moon.simdmg
execute as {B} store result storage moon:dbg qa.rv.bot_deaths int 1 run scoreboard players get @s moon.simdth
execute as {B} store result storage moon:dbg qa.rv.bot_hp float 1 run data get entity @s Health
execute store result storage moon:dbg qa.rv.parts int 1 if entity @e[type=minecraft:block_display,tag=moon.dpart,x=2950,y=100,z=2950,dx=100,dy=100,dz=100]
execute as @e[type=minecraft:ravager,tag=moon.mob.reaver,limit=1] store result storage moon:dbg qa.rv.reaver_hp float 1 run data get entity @s Health
effect give {B} minecraft:resistance 30 4 true
execute as @e[type=minecraft:ravager,tag=moon.mob.reaver] run damage @s 200 minecraft:player_attack by {B}
schedule function moon:qa/rv_c 1s
""")
    fn("qa/rv_c", f"""
execute as @e[type=minecraft:ravager,tag=moon.mob.reaver,limit=1] store result storage moon:dbg qa.rv.reaver_hp_after_200 float 1 run data get entity @s Health
execute store result storage moon:dbg qa.rv.enraged int 1 if entity @e[type=minecraft:ravager,tag=moon.rv_rage]
execute as @e[type=minecraft:ravager,tag=moon.mob.reaver] run damage @s 400 minecraft:player_attack by {B}
schedule function moon:qa/rv_d 2s
""")
    fn("qa/rv_d", f"""
execute store success storage moon:dbg qa.rv.killed byte 1 unless entity @e[type=minecraft:ravager,tag=moon.mob.reaver]
execute in moon:moon positioned 3000 150 3006 store result storage moon:dbg qa.rv.hearts int 1 if entity @e[type=minecraft:item,distance=..30,nbt={{Item:{{id:"minecraft:spawner"}}}}]
execute in moon:moon positioned 3000 150 3006 store result storage moon:dbg qa.rv.drops int 1 if entity @e[type=minecraft:item,distance=..30]
execute as {B} store result storage moon:dbg qa.rv.hearts_inv int 1 run clear @s minecraft:spawner 0
execute in moon:moon positioned 3000 150 3006 run kill @e[type=minecraft:item,distance=..30]
data modify storage moon:dbg qa.rv.done set value 1b
""")

    fn("test/qa_reaver_rig", f"""
data remove storage moon:dbg qa.rr
execute as {B} in moon:moon run tp @s 3000 150 2990
function moon:test/sim_equip
{tough}
execute in moon:moon run forceload add 2990 2990 3010 3010
schedule function moon:qa/rr_b 3s
""")
    fn("qa/rr_b", """
execute in moon:moon positioned 3000 151 3000 run function moon:mob/reaver/spawn
schedule function moon:qa/rr_c 2s
""")
    fn("qa/rr_c", """
execute in moon:moon positioned 3000 151 3000 store result storage moon:dbg qa.rr.bases int 1 if entity @e[type=minecraft:ravager,tag=moon.mob.reaver,distance=..20]
execute in moon:moon positioned 3000 151 3000 store result storage moon:dbg qa.rr.parts int 1 if entity @e[type=minecraft:block_display,tag=moon.dpart,distance=..20]
execute in moon:moon positioned 3000 151 3000 as @e[type=minecraft:ravager,tag=moon.mob.reaver,distance=..20] run function moon:mob/despawn
execute in moon:moon run forceload remove 2990 2990 3010 3010
data modify storage moon:dbg qa.rr.done set value 1b
""")

    # ------------------------------------------------------------------ L. World Bosses: real shrine summon (heavy core + foundation + offering), fight, kill
    WBT = [("thornheart", "minecraft:overworld", 6000, 200, 6000, "moss_block", "golden_apple"),
           ("infernal", "minecraft:the_nether", 3000, 110, 3000, "gilded_blackstone", "ghast_tear"),
           ("primordial", "minecraft:overworld", 6100, 200, 6100, "crying_obsidian", None)]
    for i, (bid, dim, x, y, z, fnd, off) in enumerate(WBT):
        nxt = f"function moon:qa/wb_{i + 1}" if i + 1 < len(WBT) else "data modify storage moon:dbg qa.wb_done set value 1b"
        give = (f"item replace entity {B} weapon.mainhand with minecraft:{off}" if off else
                f"function moon:boss/trophy/thornheart\nfunction moon:boss/trophy/infernal\nexecute as {B} run function moon:boss/colossus/heart_give\nexecute as {B} run function moon:boss/primordial/reaver_give").replace("function moon:boss/trophy", f"execute as {B} run function moon:boss/trophy")
        fn(f"qa/wb_{i}", f"""
execute in {dim} run forceload add {x - 40} {z - 40} {x + 40} {z + 40}
schedule function moon:qa/wb_{i}a 3s
""")
        fn(f"qa/wb_{i}a", f"""
execute in {dim} run fill {x - 30} {y - 1} {z - 30} {x + 30} {y - 1} {z + 30} minecraft:stone
execute in {dim} run fill {x - 30} {y} {z - 30} {x + 30} {y + 14} {z} minecraft:air
execute in {dim} run fill {x - 30} {y} {z + 1} {x + 30} {y + 14} {z + 30} minecraft:air
execute in {dim} run fill {x - 30} {y} {z - 30} {x + 30} {y + 6} {z - 30} minecraft:glass
execute in {dim} run fill {x - 30} {y} {z + 30} {x + 30} {y + 6} {z + 30} minecraft:glass
execute in {dim} run fill {x - 30} {y} {z - 30} {x - 30} {y + 6} {z + 30} minecraft:glass
execute in {dim} run fill {x + 30} {y} {z - 30} {x + 30} {y + 6} {z + 30} minecraft:glass
execute in {dim} positioned {x} {y} {z} run kill @e[type=minecraft:marker,tag=moon.farena,distance=..6]
execute in {dim} run setblock {x} {y} {z} minecraft:{fnd}
execute in {dim} run setblock {x} {y + 1} {z} minecraft:heavy_core
execute as {B} in {dim} run tp @s {x}.5 {y + 2} {z}.5
{reset}
{tough}
effect give {B} minecraft:fire_resistance 900 0 true
{give}
schedule function moon:qa/wb_{i}b 2s
""")
        fn(f"qa/wb_{i}b", f"""
execute as {B} in {dim} positioned {x}.5 {y + 2} {z}.5 run function moon:boss/try
execute store result storage moon:dbg qa.wb.{bid}.summoned int 1 if entity @e[type=minecraft:ravager,tag=moon.boss.{bid}]
execute as {B} store result storage moon:dbg qa.wb.{bid}.offering_left int 1 run clear @s *[minecraft:custom_data~{{moon:{{}}}}] 0
execute as {B} run item replace entity @s weapon.mainhand with minecraft:air
execute as {B} in {dim} run tp @s {x}.5 {y} {z - 12}.5
schedule function moon:qa/wb_{i}c 20s
""")
        fn(f"qa/wb_{i}c", f"""
execute as {B} store result storage moon:dbg qa.wb.{bid}.dmg_x10 int 1 run scoreboard players get @s moon.simdmg
execute as {B} store result storage moon:dbg qa.wb.{bid}.deaths int 1 run scoreboard players get @s moon.simdth
execute as @e[type=minecraft:ravager,tag=moon.boss.{bid},limit=1] store result storage moon:dbg qa.wb.{bid}.hp_start int 1 run scoreboard players get @s moon.fhp
execute store result storage moon:dbg qa.wb.{bid}.parts int 1 if entity @e[type=minecraft:block_display,tag=moon.fp.{bid}]
execute store result storage moon:dbg qa.wb.{bid}.body int 1 if entity @e[type=beastsmp:{bid},tag=moon.fpm]
execute as @e[type=minecraft:ravager,tag=moon.boss.{bid},limit=1] at @s store result storage moon:dbg qa.wb.{bid}.body_on_boss int 1 if entity @e[type=beastsmp:{bid},tag=moon.fpm,distance=..1]
execute as @e[type=minecraft:ravager,tag=moon.boss.{bid},limit=1] store result storage moon:dbg qa.wb.{bid}.atk int 1 run scoreboard players get @s moon.fatk
effect give {B} minecraft:instant_health 1 10 true
scoreboard players set #qah moon 0
function moon:qa/wb_{i}h
""")
        fn(f"qa/wb_{i}h", f"""
scoreboard players add #qah moon 1
execute as @e[type=minecraft:ravager,tag=moon.boss.{bid},limit=1] run damage @s 150 {HIT}
execute as @e[type=minecraft:ravager,tag=moon.boss.{bid},limit=1] store result storage moon:dbg qa.wb.{bid}.phase int 1 run scoreboard players get @s moon.fph
execute store result storage moon:dbg qa.wb.{bid}.hits int 1 run scoreboard players get #qah moon
execute if entity @e[type=minecraft:ravager,tag=moon.boss.{bid}] if score #qah moon matches ..80 run return run schedule function moon:qa/wb_{i}h 10t
schedule function moon:qa/wb_{i}d 4s
""")
        fn(f"qa/wb_{i}d", f"""
execute store success storage moon:dbg qa.wb.{bid}.killed byte 1 unless entity @e[type=minecraft:ravager,tag=moon.boss.{bid}]
execute store result storage moon:dbg qa.wb.{bid}.body_left int 1 if entity @e[type=beastsmp:{bid}]
data modify storage moon:dbg qa.wb.{bid}.defeated set from storage moon:boss defeated.{bid}
execute as {B} store result storage moon:dbg qa.wb.{bid}.trophies int 1 run clear @s minecraft:command_block_minecart[minecraft:custom_data~{{moon:{{trophy:"{bid}"}}}}] 0
execute in {dim} positioned {x} {y} {z} store result storage moon:dbg qa.wb.{bid}.loot_items int 1 if entity @e[type=minecraft:item,distance=..40]
execute in {dim} positioned {x} {y} {z} store result storage moon:dbg qa.wb.{bid}.worldbreaker int 1 if entity @e[type=minecraft:item,distance=..40,nbt={{Item:{{id:"minecraft:netherite_sword"}}}}]
execute in {dim} positioned {x} {y} {z} run kill @e[type=minecraft:item,distance=..40]
execute in {dim} positioned {x} {y} {z} run kill @e[tag=moon.fmin,distance=..60]
execute in {dim} positioned {x} {y} {z} run kill @e[type=minecraft:marker,tag=moon.farena,distance=..6]
execute in {dim} run fill {x - 30} {y - 1} {z - 30} {x + 30} {y + 14} {z} minecraft:air
execute in {dim} run fill {x - 30} {y - 1} {z + 1} {x + 30} {y + 14} {z + 30} minecraft:air
execute in {dim} run forceload remove {x - 40} {z - 40} {x + 40} {z + 40}
{nxt}
""")
    fn("test/qa_worldbosses", "\n".join(common) + "\ndata remove storage moon:dbg qa.wb\ndata remove storage moon:dbg qa.wb_done\nfunction moon:qa/wb_0")

    # ------------------------------------------------------------------ M. Beast SMP mod: real GeckoLib Void Reaver entity
    fn("test/qa_mod_reaver", "\n".join(common) + f"""
data remove storage moon:dbg qa.mr
execute in moon:moon run forceload add 2960 2960 3040 3040
execute as {B} in moon:moon run tp @s 3000 150 2990 0 0
function moon:test/sim_equip
{reset}
{tough}
execute as {B} at @s run summon beastsmp:void_reaver ~ ~ ~12 {{Tags:["moon.qa_mr"]}}
schedule function moon:qa/mr_far 8s
schedule function moon:qa/mr_b 15s
""")
    fn("qa/mr_far", f"""
# kite test: the bot steps 20 blocks away; a Void Blink should bring the Reaver right behind it within ~4 s
execute as {B} at @s run tp @s ~ ~ ~-20
""")
    fn("qa/mr_b", f"""
execute as {B} at @s store result storage moon:dbg qa.mr.reaver_within_6_after_kite int 1 if entity @e[type=beastsmp:void_reaver,tag=moon.qa_mr,distance=..6]
execute store result storage moon:dbg qa.mr.exists int 1 if entity @e[type=beastsmp:void_reaver,tag=moon.qa_mr]
execute as @e[type=beastsmp:void_reaver,tag=moon.qa_mr,limit=1] store result storage moon:dbg qa.mr.hp float 1 run data get entity @s Health
execute as @e[type=beastsmp:void_reaver,tag=moon.qa_mr,limit=1] run data modify storage moon:dbg qa.mr.pos set from entity @s Pos
execute as {B} store result storage moon:dbg qa.mr.bot_dmg_x10 int 1 run scoreboard players get @s moon.simdmg
execute as {B} store result storage moon:dbg qa.mr.bot_deaths int 1 run scoreboard players get @s moon.simdth
execute as {B} run data modify storage moon:dbg qa.mr.bot_pos set from entity @s Pos
execute as @e[type=beastsmp:void_reaver,tag=moon.qa_mr] run damage @s 220 {HIT}
schedule function moon:qa/mr_r 3s
""")
    fn("qa/mr_r", f"""
execute as @e[type=beastsmp:void_reaver,tag=moon.qa_mr,limit=1] store result storage moon:dbg qa.mr.rage_hp float 1 run data get entity @s Health
execute as @e[type=beastsmp:void_reaver,tag=moon.qa_mr,limit=1] store result storage moon:dbg qa.mr.rage_speed_x100 int 1 run attribute @s minecraft:movement_speed base get 100
execute as @e[type=beastsmp:void_reaver,tag=moon.qa_mr] run damage @s 400 {HIT}
schedule function moon:qa/mr_c 3s
""")
    fn("qa/mr_c", """
execute store success storage moon:dbg qa.mr.killed byte 1 unless entity @e[type=beastsmp:void_reaver,tag=moon.qa_mr]
data modify storage moon:dbg qa.mr.done set value 1b
""")
    # Beast SMP items: every recipe loads, every loot table drops the new items
    import os as _os
    _rd = _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "..", "mod", "src", "main", "resources", "data", "beastsmp", "recipe")
    _rids = sorted(f[:-5] for f in _os.listdir(_rd)) if _os.path.isdir(_rd) else []
    fn("test/qa_items", "data remove storage moon:dbg qa.items\n" + "\n".join(
        f"recipe take {B} beastsmp:{r}\nexecute store result storage moon:dbg qa.items.r.{r} int 1 run recipe give {B} beastsmp:{r}" for r in _rids)
       + "\n" + "\n".join(
        f"kill @e[type=minecraft:item,tag=moon.qait]\nexecute as {B} at @s run loot spawn ~ ~2 ~ loot wild:entities/{k}\n"
        f"execute as {B} at @s positioned ~ ~2 ~ run tag @e[type=minecraft:item,distance=..3] add moon.qait\n"
        f"execute store result storage moon:dbg qa.items.loot.{k} int 1 if entity @e[type=minecraft:item,tag=moon.qait]\n"
        f"execute as @e[type=minecraft:item,tag=moon.qait,limit=1] run data modify storage moon:dbg qa.items.first.{k} set from entity @s Item.id"
        for k in ("lion", "tiger", "grizzly", "rhino", "hippo", "gorilla", "cobra", "scorpion", "crocodile", "shark", "kraken"))
       + "\n" + "\n".join(
        f"execute store result storage moon:dbg qa.items.ench.{e} int 1 run item replace entity {B} hotbar.8 with minecraft:enchanted_book[stored_enchantments={{\"beastsmp:{e}\":2}}]"
        for e in sorted(f[:-5] for f in _os.listdir(_os.path.join(_rd, "..", "enchantment"))))
       + f"\nitem replace entity {B} hotbar.8 with minecraft:air"
       + "\nkill @e[type=minecraft:item,tag=moon.qait]\ndata modify storage moon:dbg qa.items_done set value 1b")
    for sec in ("mobs", "bosses", "wild", "storm", "rocket"):
        fn(f"test/qa_{sec}", f"function moon:qa/{sec}")
    fn("test/qa_bot_home", f"""
execute as {B} in minecraft:overworld run tp @s 712 64 352
effect clear {B}
""")
_stage_qa(); del _stage_qa
