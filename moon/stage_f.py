# Stage F: Moon bosses - Harvester Prime, The Grand Lunar, Monolith Sentinel, Citadel Warden, Lunar Colossus.
# exec()'d by build_moon.py after stage_c (shares fn/jdump/OUT/os/json/math). Everything lives inside _stage_f().
# Pattern (from Stormtalon): invisible NoAI ravager = hitbox; real HP in score moon.fhp (tenths of HP), the ravager's
# Health is reset to 1024 every tick so it never dies; block_display rig parts follow it every tick; all logic runs
# as/at the base. Arenas: heavy_core on a type block (see SUMMON below); one fight per arena; never leaves its arena.

def _stage_f():
    import importlib.util as _iu
    _d = os.path.dirname(os.path.abspath(__file__)) if "__file__" in globals() else "/home/claude/minecraft/moon"
    if not os.path.exists(os.path.join(_d, "boss_rigs.py")): _d = "/home/claude/minecraft/moon"
    _sp = _iu.spec_from_file_location("boss_rigs", os.path.join(_d, "boss_rigs.py"))
    br = _iu.module_from_spec(_sp); _sp.loader.exec_module(br)

    COMPC = globals().get("COMP", {})            # Stage C material components (for loot), if present

    # ------------------------------------------------------------------ boss table
    #        id            kind name                      color          R   scale  base_hp per_pl armor tough  type block              speed  hover
    BOSSES = [("harvester", 1, "HARVESTER PRIME", "gold",          18, 2.6,   900,  350,   14,   6,  "raw_iron_block",         0.22,  0),
              ("grand_lunar", 2, "THE GRAND LUNAR", "light_purple", 16, 2.4,   900,  350,   10,   4,  "honeycomb_block",        0.0,   0),
              ("monolith", 3, "MONOLITH SENTINEL", "dark_gray",     30, 2.8,   900,  350,   12,   6,  "obsidian",               0.10,  3),
              ("warden", 4, "CITADEL WARDEN", "dark_purple",        14, 2.0,  1100,  400,   16,   8,  "purpur_block",           0.24,  0),
              ("colossus", 5, "LUNAR COLOSSUS", "aqua",             24, 5.0,  2400,  900,   18,  10,  "reinforced_deepslate",   0.13,  0),
              # ---- World Bosses (any dimension; summoned on a heavy core over their foundation block with an offering)
              ("thornheart", 6, "THORNHEART, THE ELDER ROOT", "dark_green", 18, 2.4, 1400, 450, 14, 6, "moss_block",          0.16,  0),
              ("infernal", 7, "THE INFERNAL SOVEREIGN", "red",             18, 2.2,  1300,  450,   12,   6,  "gilded_blackstone",      0.18,  4),
              ("primordial", 8, "THE PRIMORDIAL WORLDBREAKER", "white",    22, 3.2,  3200, 1100,   18,  10,  "crying_obsidian",        0.12,  0)]
    BY = {b[0]: b for b in BOSSES}
    POSE_STORE = []
    RIGS = {k: f() for k, f in br.RIGS.items()}
    BASE = "@e[type=minecraft:ravager,tag=moon.fbase,sort=nearest,limit=1]"
    def DMG(n): return f"damage @s {n} minecraft:mob_attack by {BASE}"
    def VALID(R, extra=""): return f"@a[tag=moon.fin,distance=..{2 * R + 12}{extra}]"
    MARK = "@e[type=minecraft:marker,tag=moon.farena,sort=nearest,limit=1]"

    # ------------------------------------------------------------------ load / tick / second
    fn("boss/load", """
scoreboard objectives add moon.fv dummy
scoreboard objectives add moon.fhp dummy
scoreboard objectives add moon.fmax dummy
scoreboard objectives add moon.fst dummy
scoreboard objectives add moon.ft dummy
scoreboard objectives add moon.fph dummy
scoreboard objectives add moon.fcd dummy
scoreboard objectives add moon.fatk dummy
scoreboard objectives add moon.fuid dummy
scoreboard objectives add moon.fkind dummy
scoreboard objectives add moon.fsn dummy
scoreboard objectives add moon.fnd dummy
scoreboard objectives add moon.fcool dummy
scoreboard objectives add moon.fpi dummy
scoreboard objectives add moon.fhit dummy
scoreboard objectives add moon.fage dummy
scoreboard objectives add moon.fhc dummy
scoreboard objectives add moon.fneed dummy
scoreboard objectives add moon.fgap dummy
scoreboard objectives add moon.fstg dummy
scoreboard objectives add moon.fstw dummy
scoreboard objectives add moon.fsw dummy
scoreboard objectives add moon.fsc dummy
scoreboard objectives add moon.fmus dummy
scoreboard objectives add moon.frt dummy
scoreboard objectives add moon.fpt dummy
scoreboard players set #c3 moon.fv 3
scoreboard players set #c2 moon.fv 2
scoreboard players set #c10 moon.fv 10
scoreboard players set #c20 moon.fv 20
scoreboard players set #c100 moon.fv 100
function moon:boss/poses_init
""")
    fn("boss/pose_part", """
execute store result storage moon:boss pa.i int 1 run scoreboard players get @s moon.fpi
function moon:boss/pose_set with storage moon:boss pa
""")
    fn("boss/pose_set", """
$data modify entity @s transformation set from storage moon:boss poses.$(b).$(p)[$(i)]
$data merge entity @s {start_interpolation:0,interpolation_duration:$(d)}
""")
    fn("boss/tick", """
scoreboard players add #ftk moon.fv 1
scoreboard players operation #par moon.fv = #ftk moon.fv
scoreboard players set #c2 moon.fv 2
scoreboard players operation #par moon.fv %= #c2 moon.fv
execute as @a[predicate=moon:sneaking] at @s if block ~ ~-0.2 ~ minecraft:heavy_core run function moon:boss/sneak
execute as @a[predicate=moon:sneaking] at @s if block ~ ~-0.2 ~ minecraft:lodestone unless block ~ ~-9.2 ~ minecraft:lodestone run function moon:boss/sneak_ws
execute as @a[scores={moon.fsn=1..},predicate=!moon:sneaking] run scoreboard players set @s moon.fsn 0
execute as @a[scores={moon.fhc=1..}] run scoreboard players remove @s moon.fhc 1
execute as @e[type=minecraft:ravager,tag=moon.fbase] at @s run function moon:boss/tick_as
execute as @e[tag=moon.ffx] at @s run function moon:boss/fx/tick
""")
    fn("boss/second", """
execute as @e[type=minecraft:marker,tag=moon.farena] at @s run function moon:boss/arena_second
""")
    fn("boss/arena_second", "\n".join(
        [f"execute if score @s moon.fkind matches {b[1]} run function moon:boss/{b[0]}/arena_second" for b in BOSSES]) + """
execute if score @s moon.fcool matches 1.. run scoreboard players remove @s moon.fcool 20
execute if score @s moon.fst matches 2 unless score @s moon.fcool matches 1.. run scoreboard players set @s moon.fst 0
""")

    # ------------------------------------------------------------------ summon: sneak 2 s on the heavy core
    fn("boss/sneak", """
scoreboard players add @s moon.fsn 1
execute if score @s moon.fsn matches 10 run particle minecraft:reverse_portal ~ ~0.2 ~ 0.6 0.1 0.6 0.02 20
execute if score @s moon.fsn matches 40 align xz positioned ~0.5 ~ ~0.5 run function moon:boss/try
""")
    fn("boss/sneak_ws", """
scoreboard players add @s moon.fsn 1
execute if score @s moon.fsn matches 10 if block ~ ~-1.2 ~ #moon:ws_foundation run particle minecraft:reverse_portal ~ ~0.2 ~ 0.6 0.1 0.6 0.02 20
execute if score @s moon.fsn matches 40 align xz positioned ~0.5 ~ ~0.5 run function moon:boss/try_ws
""")
    # a Lodestone works as the shrine core for the three World Bosses (only on their foundation blocks; silent elsewhere)
    jdump("moon/tags/block/ws_foundation.json", {"values": ["minecraft:moss_block", "minecraft:gilded_blackstone", "minecraft:crying_obsidian"]})
    fn("boss/try_ws", "\n".join(
        f"execute if block ~ ~-1.2 ~ minecraft:{b[10]} run return run function moon:boss/{b[0]}/try" for b in BOSSES if b[0] in ("thornheart", "infernal", "primordial")))
    fn("boss/try", "\n".join(
        f"execute if block ~ ~-1.2 ~ minecraft:{b[10]} run return run function moon:boss/{b[0]}/try" for b in BOSSES) + """
title @s actionbar {text:"The core is inert - it sits on the wrong foundation.",color:"gray"}
""")
    fn("boss/core_busy", """
title @s actionbar {text:"The core is already awake.",color:"gray"}
return 0
""")
    fn("boss/core_cool", """
execute store result storage moon:boss tmp.s int 1 run scoreboard players get #cool moon.fv
function moon:boss/core_cool_msg with storage moon:boss tmp
return 0
""")
    fn("boss/core_cool_msg", '$title @s actionbar [{text:"The core is dormant. It will wake again in ",color:"gray"},{text:"$(s) s",color:"white"}]')

    # ------------------------------------------------------------------ generic per-tick (as/at the base)
    fn("boss/tick_as", """
scoreboard players operation #uid moon.fv = @s moon.fuid
execute store result score #h moon.fv run data get entity @s Health 10
scoreboard players set #d moon.fv 10240
scoreboard players operation #d moon.fv -= #h moon.fv
execute if score #d moon.fv matches 1.. run data modify entity @s Health set value 1024f
execute if entity @s[tag=moon.finv] run scoreboard players set #d moon.fv 0
execute if entity @s[tag=moon.fptinv] run scoreboard players set #d moon.fv 0
execute if entity @s[tag=moon.fstag] if score #d moon.fv matches 1.. run scoreboard players operation #d moon.fv *= #c3 moon.fv
execute if entity @s[tag=moon.fstag] if score #d moon.fv matches 1.. run scoreboard players operation #d moon.fv /= #c2 moon.fv
execute if score #d moon.fv matches 1.. run scoreboard players operation @s moon.fstg += #d moon.fv
execute if score @s moon.fst matches 9 run scoreboard players set #d moon.fv 0
scoreboard players operation @s moon.fhp -= #d moon.fv
execute if score #d moon.fv matches 1.. run particle minecraft:damage_indicator ~ ~3 ~ 1 1 1 0.1 4 force
execute if score #d moon.fv matches 1.. run scoreboard players set @s moon.fnd 0
execute if score #par moon.fv matches 0 as @e[type=minecraft:block_display,tag=moon.fp,distance=..48] if score @s moon.fuid = #uid moon.fv run tp @s ~ ~ ~ ~ 0
execute as @e[tag=moon.fpm,distance=..48] if score @s moon.fuid = #uid moon.fv run tp @s ~ ~ ~ ~ 0
""" + "\n".join(f"execute if score @s moon.fkind matches {b[1]} run return run function moon:boss/{b[0]}/tick" for b in BOSSES))

    # bossbar: one per fight (id from the fight uid)
    fn("boss/bar_add", """
$bossbar add moon:fb$(uid) {text:"$(name)",color:"$(color)",bold:true}
$bossbar set moon:fb$(uid) style notched_10
$bossbar set moon:fb$(uid) color $(bar)
$bossbar set moon:fb$(uid) max $(max)
$bossbar set moon:fb$(uid) value $(max)
""")
    fn("boss/bar_upd", """
$execute store result bossbar moon:fb$(uid) value run scoreboard players get @s moon.fhp
$bossbar set moon:fb$(uid) players @a[tag=moon.fin,distance=..$(r)]
""")
    fn("boss/bar_del", "$bossbar remove moon:fb$(uid)")
    fn("boss/bar_red", "$bossbar set moon:fb$(uid) color red")
    fn("boss/music_on", """
stopsound @s music
stopsound @s record minecraft:music.dragon
playsound minecraft:music.dragon record @s ~ ~ ~ 1 1
""")
    fn("boss/stagger", """
# hit hard enough in a short window: it reels for 2.5 s and takes +50 % damage (once per 20 s)
tag @s add moon.fstag
scoreboard players set @s moon.fsw 50
scoreboard players set @s moon.fsc 400
scoreboard players set @s moon.fstg 0
playsound minecraft:block.anvil.land hostile @a[distance=..48] ~ ~ ~ 1.2 0.5
playsound minecraft:entity.iron_golem.damage hostile @a[distance=..48] ~ ~ ~ 1.6 0.5
""")
    fn("boss/stagger_tick", """
scoreboard players remove @s moon.fsw 1
particle minecraft:crit ~ ~3 ~ 1.2 0.8 1.2 0.2 6 force
particle minecraft:dust{color:[1.0,0.9,0.2],scale:1.5} ~ ~4 ~ 0.8 0.3 0.8 0 3 force
execute if score @s moon.fsw matches ..0 run tag @s remove moon.fstag
""")
    fn("boss/drag_one", """
particle minecraft:reverse_portal ~ ~1 ~ 0.4 0.8 0.4 0.05 40 force
execute at @e[type=minecraft:ravager,tag=moon.fbase,sort=nearest,limit=1] positioned ^ ^ ^4 run tp @s ~ ~0.5 ~
playsound minecraft:entity.enderman.teleport hostile @s ~ ~ ~ 1 0.6
""")
    fn("boss/bar_call", """
execute store result storage moon:boss b.uid int 1 run scoreboard players get @s moon.fuid
function moon:boss/bar_upd with storage moon:boss b
""")
    fn("boss/bar_rm", """
execute store result storage moon:boss b.uid int 1 run scoreboard players get @s moon.fuid
function moon:boss/bar_del with storage moon:boss b
""")

    # ------------------------------------------------------------------ fx entities (markers/displays with tag moon.ffx)
    fn("boss/fx/tick", """
scoreboard players add @s moon.fage 1
execute if entity @s[tag=moon.fx_rubble] run return run function moon:boss/fx/rubble
execute if entity @s[tag=moon.fx_rock] run return run function moon:boss/fx/rock
execute if entity @s[tag=moon.fx_ring] run return run function moon:boss/fx/ring
execute if entity @s[tag=moon.fx_spike] run return run function moon:boss/fx/spike
execute if entity @s[tag=moon.fx_cube] run return run function moon:boss/fx/cube
execute if entity @s[tag=moon.fx_pylon] run return run function moon:boss/fx/pylon
execute if entity @s[tag=moon.fx_shard] run return run function moon:boss/fx/shard
execute if entity @s[tag=moon.fx_vis] if score @s moon.fage matches 30.. run kill @s
execute if score @s moon.fage matches 400.. run kill @s
""")
    # rubble / crystal rain: lands where a player stood 15 ticks ago, r 2.2
    fn("boss/fx/rubble", f"""
particle minecraft:falling_dust{{block_state:"minecraft:light_gray_concrete_powder"}} ~ ~8 ~ 0.6 0.2 0.6 0 3 force
execute if score @s moon.fage matches 15 run particle minecraft:explosion ~ ~0.5 ~ 0.6 0.2 0.6 0 3 force
execute if score @s moon.fage matches 15 run playsound minecraft:block.basalt.break hostile @a[distance=..24] ~ ~ ~ 1.5 0.6
execute if score @s moon.fage matches 15 as @a[distance=..2.2,gamemode=!spectator] run function moon:boss/hit/rubble
execute if score @s moon.fage matches 15.. run kill @s
""")
    fn("boss/hit/rubble", f"""
{DMG(6)}
effect give @s minecraft:slowness 2 1 true
""")
    # falling boulder (Colossus) / void meteor (Warden): a display that drops onto a marked spot over 16 ticks
    fn("boss/fx/rock", f"""
tp @s ~ ~-1.1 ~
particle minecraft:large_smoke ~ ~1 ~ 0.3 0.3 0.3 0.01 2 force
execute if score @s moon.fage matches 16.. run particle minecraft:explosion_emitter ~ ~ ~ 0 0 0 0 1 force
execute if score @s moon.fage matches 16.. run playsound minecraft:entity.generic.explode hostile @a[distance=..40] ~ ~ ~ 1.5 0.7
execute if score @s moon.fage matches 16.. as @a[distance=..3.2,gamemode=!spectator] run function moon:boss/hit/rock
execute if score @s moon.fage matches 16.. run kill @s
""")
    fn("boss/hit/rock", f"""
{DMG(8)}
effect give @s minecraft:levitation 1 3 true
""")
    # expanding shockwave ring: radius = age * 0.55; on-ground players inside the band get hit (jump it - low gravity!)
    fn("boss/fx/ring", """
execute if score @s moon.fage matches ..1 run return 0
execute store result storage moon:boss ring.r double 0.55 run scoreboard players get @s moon.fage
scoreboard players operation #a moon.fv = @s moon.fage
scoreboard players set #c55 moon.fv 55
scoreboard players operation #a moon.fv *= #c55 moon.fv
scoreboard players remove #a moon.fv 90
execute store result storage moon:boss ring.r1 double 0.01 run scoreboard players get #a moon.fv
scoreboard players add #a moon.fv 180
execute store result storage moon:boss ring.r2 double 0.01 run scoreboard players get #a moon.fv
function moon:boss/fx/ring_draw with storage moon:boss ring
execute if score @s moon.fage matches 45.. run kill @s
""")
    ring_pts = "\n".join(f"$execute rotated {a} 0 positioned ^ ^0.15 ^$(r) run particle minecraft:dust{{color:[0.75,0.65,1.0],scale:1.6}} ~ ~ ~ 0 0 0 0 1 force" for a in range(0, 360, 15))
    fn("boss/fx/ring_draw", ring_pts + """
$execute as @a[distance=$(r1)..$(r2),gamemode=!spectator,predicate=moon:on_ground] run function moon:boss/hit/ring
""")
    fn("boss/hit/ring", f"""
execute if score @s moon.fhc matches 1.. run return 0
scoreboard players set @s moon.fhc 12
{DMG(7)}
""")
    # crystal spike: erupts under a player after 12 ticks
    fn("boss/fx/spike", """
particle minecraft:end_rod ~ ~0.1 ~ 0.4 0 0.4 0 2 force
execute if score @s moon.fage matches 12 run summon minecraft:block_display ~-0.5 ~ ~-0.5 {Tags:["moon.ffx","moon.fx_vis"],block_state:"minecraft:amethyst_cluster",brightness:{block:15,sky:15},transformation:{left_rotation:[0f,0f,0f,1f],right_rotation:[0f,0f,0f,1f],translation:[0f,0f,0f],scale:[1.2f,3f,1.2f]}}
execute if score @s moon.fage matches 12 run playsound minecraft:block.amethyst_cluster.break hostile @a[distance=..24] ~ ~ ~ 2 0.5
execute if score @s moon.fage matches 12 as @a[distance=..1.8,gamemode=!spectator] run function moon:boss/hit/spike
execute if score @s moon.fage matches 12.. run kill @s
""")
    fn("boss/hit/spike", f"""
{DMG(7)}
effect give @s minecraft:levitation 1 6 true
""")
    # monolith cube: flies straight (facing set at spawn) 0.9 b/t, hits r 1.5
    fn("boss/fx/cube", f"""
tp @s ^ ^ ^0.9
particle minecraft:squid_ink ~ ~ ~ 0.1 0.1 0.1 0 2 force
execute as @a[distance=..1.5,gamemode=!spectator] run function moon:boss/hit/cube
execute if entity @a[distance=..1.5,gamemode=!spectator] run return run kill @s
execute unless block ~ ~ ~ #minecraft:air run kill @s
execute if score @s moon.fage matches 60.. run kill @s
""")
    fn("boss/hit/cube", f"""
{DMG(7)}
effect give @s minecraft:darkness 3 0 true
""")
    # pylons (Warden shield) and crystal shards (Colossus): interaction hitboxes counting hits
    fn("boss/fx/pylon", """
particle minecraft:portal ~ ~1.5 ~ 0.4 1 0.4 0.3 4 force
execute if data entity @s attack run function moon:boss/fx/pylon_hit
""")
    fn("boss/fx/pylon_hit", """
data remove entity @s attack
scoreboard players remove @s moon.fhit 1
playsound minecraft:block.respawn_anchor.charge hostile @a[distance=..20] ~ ~ ~ 1 1.6
particle minecraft:witch ~ ~1.5 ~ 0.4 0.6 0.4 0 10 force
execute if score @s moon.fhit matches ..0 run function moon:boss/fx/pylon_break
""")
    fn("boss/fx/pylon_break", """
playsound minecraft:block.glass.break hostile @a[distance=..32] ~ ~ ~ 2 0.6
particle minecraft:explosion ~ ~1.5 ~ 0.5 0.5 0.5 0 4 force
execute as @e[type=minecraft:block_display,tag=moon.fx_pylonv,distance=..2] run kill @s
kill @s
""")
    fn("boss/fx/shard", """
particle minecraft:end_rod ~ ~1.5 ~ 0.5 1 0.5 0.02 3 force
execute if data entity @s attack run function moon:boss/fx/shard_hit
""")
    fn("boss/fx/shard_hit", """
data remove entity @s attack
scoreboard players remove @s moon.fhit 1
playsound minecraft:block.amethyst_block.hit hostile @a[distance=..20] ~ ~ ~ 1.5 0.7
execute if score @s moon.fhit matches ..0 run function moon:boss/fx/pylon_break
""")

    # ------------------------------------------------------------------ helpers used by attacks (as base)
    def slam(R, r, dmg, lev=0):
        lines = [f"particle minecraft:explosion_emitter ~ ~0.5 ~ {r / 3:.1f} 0.2 {r / 3:.1f} 0 3 force",
                 f"particle minecraft:block{{block_state:\"minecraft:light_gray_concrete_powder\"}} ~ ~0.3 ~ {r / 2:.1f} 0.2 {r / 2:.1f} 0 80 force",
                 "playsound minecraft:entity.generic.explode hostile @a[distance=..48] ~ ~ ~ 2 0.5",
                 f"execute as @a[distance=..{r},gamemode=!spectator] run {DMG(dmg)}"]
        if lev: lines.append(f"execute as @a[distance=..{r},gamemode=!spectator] run effect give @s minecraft:levitation 1 {lev} true")
        return "\n".join(lines)
    def ring(): return 'summon minecraft:marker ~ ~ ~ {Tags:["moon.ffx","moon.fx_ring"]}'
    def rubble_all(R): return f'execute as {VALID(R)} at @s run summon minecraft:marker ~ ~ ~ {{Tags:["moon.ffx","moon.fx_rubble"]}}'
    def spikes_all(R): return f'execute as {VALID(R)} at @s run summon minecraft:marker ~ ~ ~ {{Tags:["moon.ffx","moon.fx_spike"]}}'
    def rocks_all(R, block="minecraft:tuff", s=2.2):
        return (f'execute as {VALID(R)} at @s run summon minecraft:block_display ~ ~17.6 ~ {{Tags:["moon.ffx","moon.fx_rock"],teleport_duration:1,'
                f'block_state:"{block}",transformation:{{left_rotation:[0.2f,0.3f,0f,0.93f],right_rotation:[0f,0f,0f,1f],translation:[{-s / 2}f,{-s / 2}f,{-s / 2}f],scale:[{s}f,{s}f,{s}f]}}}}')
    def beam(length, dmg, h=1.0, step=2):
        return "\n".join(f"positioned ^ ^{h} ^{k} run function moon:boss/hit/beam_{dmg}" for k in range(2, length + 1, step))
    def beam_cmds(length, dmg, h=1.0, step=2, prefix="execute rotated as @s rotated ~ 0 "):
        return "\n".join(f"{prefix}positioned ^ ^{h} ^{k} run function moon:boss/hit/beam_{dmg}" for k in range(2, length + 1, step))
    for d in (6, 8, 9):
        fn(f"boss/hit/beam_{d}", f"""
particle minecraft:dust{{color:[0.6,0.9,1.0],scale:2.0}} ~ ~ ~ 0.2 0.2 0.2 0 2 force
execute as @a[distance=..1.6,gamemode=!spectator] unless score @s moon.fhc matches 1.. run function moon:boss/hit/beam_{d}_p
""")
        fn(f"boss/hit/beam_{d}_p", f"""
scoreboard players set @s moon.fhc 10
{DMG(d)}
""")
    def minion(kind, n_expr="1"):
        return f"function moon:boss/m/{kind}"
    for kind in ["mining_drone", "sentry_turret", "mutated_miner", "selenite_drone", "selenite_spitter", "selenite_brute",
                 "phase_wraith", "citadel_sentinel", "crystal_golem", "regolith_mite", "moon_crawler"]:
        # guarded call into the mob builder; anything it spawned right here is tagged as this fight's minion
        fn(f"boss/m/{kind}", f"""
function moon:boss/m/{kind}_call
tag @e[type=!minecraft:player,type=!minecraft:marker,type=!minecraft:block_display,type=!minecraft:item_display,type=!minecraft:text_display,type=!minecraft:interaction,type=!minecraft:item,distance=..3,tag=!moon.fmin,tag=!moon.boss] add moon.fmin
""")
        fn(f"boss/m/{kind}_call", f"function moon:mob/{kind}/spawn")

    # ------------------------------------------------------------------ per-boss generation
    MOD_BODIES = {"thornheart", "infernal", "primordial", "harvester", "grand_lunar", "monolith", "warden", "colossus"}
    def gen_boss(bid, kind, name, color, R, scale, hp0, hpp, armor, tough, tblock, speed, hover, attacks, arena_extra="", tick_extra="", die_extra="", phase_hp=(66, 33), pre_try="", reset_extra=""):
        rig = RIGS[bid]
        anim = br.animated_parts(rig)
        bar = {"gold": "yellow", "light_purple": "pink", "dark_gray": "white", "dark_purple": "purple", "aqua": "blue", "dark_green": "green", "red": "red", "white": "white"}[color]
        # rig parts: summoned tiny, then grow into the rest pose (40 ticks). Pose transforms live in storage
        # moon:boss poses.<bid>.<pose>[part index] (written on load); a pose change = 4 commands per animated part.
        animset = set(anim)
        parts = []
        for i, p in enumerate(rig.parts):
            blk = p["block"]
            if "[" in blk:
                nm, props = blk.split("[", 1); props = props.rstrip("]")
                bs = '{id:"minecraft:%s",properties:{%s}}' % (nm, ",".join(f'{a.split("=")[0]}:"{a.split("=")[1]}"' for a in props.split(",")))
            else: bs = f'"minecraft:{blk}"'
            br_ = ",brightness:{block:15,sky:15}" if p["glow"] else ""
            tiny = br.tsnbt((0, rig.height / 2, 0), (0, 0, 0, 1), (0.01, 0.01, 0.01))
            tags = f'"moon.fp","moon.fp_new","moon.fp.{bid}"' + (',"moon.fpa"' if i in animset else "")
            parts.append(f'summon minecraft:block_display ~ ~ ~ {{Tags:[{tags}],teleport_duration:2,interpolation_duration:40,'
                         f'block_state:{bs}{br_},transformation:{tiny}}}')
            parts.append(f"scoreboard players set @e[type=minecraft:block_display,tag=moon.fp_new,limit=1,sort=nearest] moon.fpi {i}")
            parts.append("tag @e[type=minecraft:block_display,tag=moon.fp_new,limit=1,sort=nearest] remove moon.fp_new")
        if bid in MOD_BODIES:
            # Beast SMP mod: one animated GeckoLib body instead of block displays
            fn(f"boss/{bid}/rig_spawn", f"""
summon beastsmp:{bid} ~ ~ ~ {{Tags:["moon.fp","moon.fpm","moon.fp.{bid}","moon.fp_new"]}}
execute as @e[type=beastsmp:{bid},tag=moon.fp_new,distance=..6] run scoreboard players operation @s moon.fuid = #uid moon.fv
tag @e[type=beastsmp:{bid},tag=moon.fp_new,distance=..6] remove moon.fp_new
""")
        else:
            fn(f"boss/{bid}/rig_spawn", "\n".join(parts) + f"""
execute as @e[type=minecraft:block_display,tag=moon.fp.{bid},distance=..6] unless score @s moon.fuid matches 1.. run scoreboard players operation @s moon.fuid = #uid moon.fv
schedule function moon:boss/{bid}/rig_grow 2t append
""")
        fn(f"boss/{bid}/rig_grow", f"""
data modify storage moon:boss pa set value {{b:"{bid}",p:"rest",d:40}}
execute as @e[type=minecraft:block_display,tag=moon.fp.{bid}] run function moon:boss/pose_part
""")
        POSE_STORE.append(f'data modify storage moon:boss poses.{bid} set value {{' + ",".join(
            f'{pname}:[' + ",".join(br.tsnbt(*br.transform(pt, None if pname == "rest" else pose)) for pt in rig.parts) + "]"
            for pname, pose in [("rest", None)] + [(k, v) for k, v in rig.poses.items() if k != "rest"]) + "}")
        for pname in rig.poses:
            dur = 40 if pname == "dead" else (3 if pname in ("spin", "spin2") else 6)
            sel = "moon.fp" if pname == "dead" else "moon.fpa"
            fn(f"boss/{bid}/pose/{pname}", f"""
data modify storage moon:boss pa set value {{b:"{bid}",p:"{pname}",d:{dur}}}
execute as @e[type=minecraft:block_display,tag={sel},distance=..48] if score @s moon.fuid = #uid moon.fv run function moon:boss/pose_part
""" + (f"execute as @e[type=beastsmp:{bid},tag=moon.fpm,distance=..48] if score @s moon.fuid = #uid moon.fv run tag @s add bsa.{pname}\n" if bid in MOD_BODIES else ""))

        V = VALID(R)
        # ---- try: arm the arena and start (as the summoning player, positioned on the core)
        fn(f"boss/{bid}/try", f"""
execute unless entity @e[type=minecraft:marker,tag=moon.farena,distance=..1.5] run summon minecraft:marker ~ ~ ~ {{Tags:["moon.farena","moon.farena_new"]}}
execute as @e[type=minecraft:marker,tag=moon.farena_new,distance=..1.5] run scoreboard players set @s moon.fkind {kind}
execute as @e[type=minecraft:marker,tag=moon.farena_new,distance=..1.5] run scoreboard players set @s moon.fst 0
tag @e[type=minecraft:marker,tag=moon.farena_new] remove moon.farena_new
execute if entity @e[type=minecraft:marker,tag=moon.farena,distance=..1.5,scores={{moon.fst=1}}] run return run function moon:boss/core_busy
execute store result score #cool moon.fv run scoreboard players get @e[type=minecraft:marker,tag=moon.farena,distance=..1.5,limit=1] moon.fcool
scoreboard players operation #cool moon.fv /= #c20 moon.fv
execute if entity @e[type=minecraft:marker,tag=moon.farena,distance=..1.5,scores={{moon.fst=2}}] run return run function moon:boss/core_cool
""" + ("execute unless function moon:boss/colossus/shards_ok run return run function moon:boss/colossus/shards_no\nfunction moon:boss/colossus/shards_take\n" if bid == "colossus" else "") + pre_try
           + f"""execute as @e[type=minecraft:marker,tag=moon.farena,distance=..1.5,limit=1] at @s run function moon:boss/{bid}/start
""")
        fn(f"boss/{bid}/start", f"""
# as/at the arena marker
scoreboard players set @s moon.fst 1
scoreboard players add #uidc moon.fv 1
scoreboard players operation @s moon.fuid = #uidc moon.fv
scoreboard players operation #uid moon.fv = #uidc moon.fv
function moon:boss/{bid}/arena_second
execute store result score #n moon.fv if entity @a[tag=moon.fin,distance=..{R + 4}]
execute if score #n moon.fv matches ..0 run scoreboard players set #n moon.fv 1
scoreboard players remove #n moon.fv 1
scoreboard players set #pp moon.fv {hpp * 10}
scoreboard players operation #n moon.fv *= #pp moon.fv
scoreboard players add #n moon.fv {hp0 * 10}
summon minecraft:ravager ~ ~{hover} ~ {{Tags:["moon.fbase","moon.boss","moon.boss.{bid}","moon.fnew"],CustomName:{{text:"{name.title()}",color:"{color}"}},NoAI:1b,Silent:1b,PersistenceRequired:1b,Invulnerable:0b,Health:1024f,attributes:[{{id:"minecraft:scale",base:{scale}d}},{{id:"minecraft:max_health",base:1024d}},{{id:"minecraft:knockback_resistance",base:1d}},{{id:"minecraft:armor",base:{armor}d}},{{id:"minecraft:armor_toughness",base:{tough}d}}],active_effects:[{{id:"minecraft:invisibility",duration:-1,amplifier:0b,show_particles:0b}}]}}
execute as @e[type=minecraft:ravager,tag=moon.fnew,distance=..4] run function moon:boss/{bid}/init
playsound minecraft:entity.wither.spawn hostile @a[distance=..64] ~ ~ ~ 1.4 0.6
execute as @a[distance=..5,gamemode=!spectator] run damage @s 1 minecraft:mob_attack by @e[type=minecraft:ravager,tag=moon.fbase,sort=nearest,limit=1]
""")
        fn(f"boss/{bid}/init", f"""
tag @s remove moon.fnew
tag @s add moon.finv
scoreboard players operation @s moon.fuid = #uid moon.fv
scoreboard players set @s moon.fkind {kind}
scoreboard players operation @s moon.fhp = #n moon.fv
scoreboard players operation @s moon.fmax = #n moon.fv
scoreboard players set @s moon.fst 0
scoreboard players set @s moon.ft 0
scoreboard players set @s moon.fph 1
scoreboard players set @s moon.fcd 40
scoreboard players set @s moon.fnd 0
execute at @s run function moon:boss/{bid}/rig_spawn
execute store result storage moon:boss b.uid int 1 run scoreboard players get @s moon.fuid
execute store result storage moon:boss b.max int 1 run scoreboard players get @s moon.fmax
data merge storage moon:boss {{b:{{name:"{name}",color:"{color}",bar:"{bar}",r:{2 * R + 12}}}}}
function moon:boss/bar_add with storage moon:boss b
""")
        fn(f"boss/{bid}/arena_second", f"""
# as/at the arena marker: who is fighting here (survival/adventure; creative too while a test fight runs)
tag @a[distance=..{R + 30}] remove moon.fin
tag @a[distance=..{R + 4},gamemode=!spectator,gamemode=!creative] add moon.fin
execute if entity @e[type=minecraft:ravager,tag=moon.ftest,distance=..{R + 6}] run tag @a[distance=..{R + 4},gamemode=creative] add moon.fin
execute if score @s moon.fst matches 1 unless entity @e[type=minecraft:ravager,tag=moon.boss.{bid},distance=..{R + 8}] run scoreboard players set @s moon.fst 0
{arena_extra}
""")
        # ---- the boss's own tick (as/at base)
        atk_choose = []
        for ph in (1, 2, 3):
            pool = [a for a in attacks if ph in a[2]]
            # weighted choice via random value
            tot = sum(a[3] for a in pool)
            atk_choose.append(f"execute if score @s moon.fph matches {ph} store result score #r moon.fv run random value 1..{tot}")
            acc = 0
            for a in pool:
                atk_choose.append(f"execute if score @s moon.fph matches {ph} if score #r moon.fv matches {acc + 1}..{acc + a[3]} run scoreboard players set @s moon.fatk {a[0]}")
                acc += a[3]
        fn(f"boss/{bid}/choose", "\n".join(atk_choose) + """
scoreboard players set @s moon.fst 2
scoreboard players set @s moon.ft 0
""")
        cd = {1: 34, 2: 24, 3: 14}
        # ---- engagement layer helpers (per boss)
        GAP = max(9, int(R * 0.5)) if (speed > 0 and hover == 0) else 0
        gap_lines = (f"""execute if score @s moon.fst matches 1 if entity @p[tag=moon.ftgt,distance={GAP}..] run scoreboard players add @s moon.fgap 1
execute if score @s moon.fst matches 1 unless entity @p[tag=moon.ftgt,distance={GAP}..] run scoreboard players set @s moon.fgap 0
execute if score @s moon.fst matches 1 if score @s moon.fgap matches 50.. unless entity @s[tag=moon.finv] run function moon:boss/{bid}/gap_start
execute if score @s moon.fst matches 5 run return run function moon:boss/{bid}/gap""" if GAP else "")
        fn(f"boss/{bid}/to2", f"function moon:boss/{bid}/phase2\nfunction moon:boss/{bid}/ptrans")
        fn(f"boss/{bid}/to3", f"function moon:boss/{bid}/phase3\nfunction moon:boss/{bid}/ptrans\nexecute store result storage moon:boss b.uid int 1 run scoreboard players get @s moon.fuid\nfunction moon:boss/bar_red with storage moon:boss b")
        fn(f"boss/{bid}/ptrans", f"""
# phase change: a roar that blasts everyone back, 2 s of invulnerability, the fight gets faster
tag @s add moon.fptinv
scoreboard players set @s moon.fpt 40
scoreboard players set @s moon.fstg 0
playsound minecraft:entity.ender_dragon.growl hostile @a[distance=..80] ~ ~ ~ 2 0.55
playsound minecraft:entity.warden.sonic_boom hostile @a[distance=..80] ~ ~ ~ 1.4 0.6
particle minecraft:explosion_emitter ~ ~{rig.height / 2:.1f} ~ 0 0 0 0 1 force
particle minecraft:sonic_boom ~ ~{rig.height / 2:.1f} ~ 2 1 2 0 6 force
execute as @a[tag=moon.fin,distance=..{max(8, int(scale * 3))}] run {DMG(3)}
""")
        fn(f"boss/{bid}/retarget", f"""
scoreboard players set @s moon.frt 0
tag @a[distance=..{2 * R + 40}] remove moon.ftgt
tag @r[tag=moon.fin,distance=..{2 * R + 12}] add moon.ftgt
""")
        fn(f"boss/{bid}/drag", f"""
# nobody has hurt it for 30 s (hiding, pillaring, waiting out the cooldowns): it drags everyone back in
scoreboard players set @s moon.fnd 0
playsound minecraft:entity.enderman.teleport hostile @a[distance=..64] ~ ~ ~ 2 0.5
particle minecraft:reverse_portal ~ ~2 ~ 3 2 3 0.1 200 force
execute as {V} at @s unless entity @e[type=minecraft:ravager,tag=moon.fbase,distance=..7] run function moon:boss/drag_one
""")
        if GAP:
            fn(f"boss/{bid}/gap_start", f"""
# the target keeps its distance: the boss leaps at it (red ring marks the landing spot)
scoreboard players set @s moon.fst 5
scoreboard players set @s moon.ft 0
scoreboard players set @s moon.fgap 0
playsound minecraft:entity.ravager.roar hostile @a[distance=..64] ~ ~ ~ 2 0.6
""")
            fn(f"boss/{bid}/gap", f"""
execute if score @s moon.ft matches 1..12 at @p[tag=moon.ftgt] run particle minecraft:dust{{color:[1.0,0.15,0.1],scale:2.0}} ~ ~0.1 ~ 1.4 0 1.4 0 14 force
execute if score @s moon.ft matches 12 at @p[tag=moon.ftgt] run summon minecraft:marker ~ ~ ~ {{Tags:["moon.fgapm"]}}
execute if score @s moon.ft matches 13..26 at @e[type=minecraft:marker,tag=moon.fgapm,sort=nearest,limit=1] run particle minecraft:dust{{color:[1.0,0.15,0.1],scale:2.0}} ~ ~0.1 ~ 2 0 2 0 10 force
execute if score @s moon.ft matches 13..26 if entity @e[type=minecraft:marker,tag=moon.fgapm,distance=..1.6] run scoreboard players set @s moon.ft 27
execute if score @s moon.ft matches 13..26 facing entity @e[type=minecraft:marker,tag=moon.fgapm,sort=nearest,limit=1] feet rotated ~ 0 positioned ^ ^ ^1.4 run tp @s ~ ~ ~ ~ 0
execute if score @s moon.ft matches 13..26 run particle minecraft:cloud ~ ~0.3 ~ 0.6 0.1 0.6 0.02 6 force
execute if score @s moon.ft matches 27.. run function moon:boss/{bid}/gap_land
""")
            fn(f"boss/{bid}/gap_land", f"""
kill @e[type=minecraft:marker,tag=moon.fgapm]
scoreboard players set @s moon.fst 1
scoreboard players set @s moon.fcd 12
particle minecraft:explosion ~ ~0.5 ~ 2 0.2 2 0 6 force
playsound minecraft:entity.generic.explode hostile @a[distance=..48] ~ ~ ~ 1.4 0.7
execute as @a[tag=moon.fin,distance=..{max(4.5, scale * 1.8):.1f}] run {DMG(6)}
""")
        fn(f"boss/{bid}/tick", f"""
scoreboard players add @s moon.fnd 1
execute if score @s moon.fhp matches ..0 unless score @s moon.fst matches 9 run function moon:boss/{bid}/die
execute if score @s moon.fst matches 9 run return run function moon:boss/{bid}/dying
execute unless entity {V} run scoreboard players add @s moon.fage 1
execute if entity {V} run scoreboard players set @s moon.fage 0
execute if score @s moon.fage matches 200.. run return run function moon:boss/{bid}/reset
scoreboard players add @s moon.ft 1
execute if score #uid moon.fv matches 0.. store result score #m5 moon.fv run scoreboard players get @s moon.ft
scoreboard players operation #m5 moon.fv %= #c10 moon.fv
execute if score #m5 moon.fv matches 0 run function moon:boss/bar_call
# intro: grow in, invulnerable
execute if score @s moon.fst matches 0 if score @s moon.ft matches 50.. run function moon:boss/{bid}/intro_end
execute if score @s moon.fst matches 0 run return 0
# phases
scoreboard players operation #pct moon.fv = @s moon.fhp
scoreboard players operation #pct moon.fv *= #c100 moon.fv
scoreboard players operation #pct moon.fv /= @s moon.fmax
execute if score @s moon.fph matches 1 if score #pct moon.fv matches ..{phase_hp[0]} run function moon:boss/{bid}/to2
execute if score @s moon.fph matches 2 if score #pct moon.fv matches ..{phase_hp[1]} run function moon:boss/{bid}/to3
{tick_extra}
# ---- engagement layer (every boss): soundtrack, aggro rotation, stagger, phase roar, gap-closer, anti-hiding
scoreboard players add @s moon.fmus 1
execute if score @s moon.fmus matches 1 as {V} at @s run function moon:boss/music_on
execute if score @s moon.fmus matches 1800.. run scoreboard players set @s moon.fmus 0
scoreboard players add @s moon.frt 1
execute if score @s moon.frt matches 140.. run function moon:boss/{bid}/retarget
execute unless entity @a[tag=moon.ftgt,tag=moon.fin,distance=..{2 * R + 12}] run function moon:boss/{bid}/retarget
execute if score @s moon.fpt matches 1.. run scoreboard players remove @s moon.fpt 1
execute if score @s moon.fpt matches 0 run tag @s remove moon.fptinv
execute if score @s moon.fpt matches 1.. if score @s moon.fst matches 1 run return 0
scoreboard players add @s moon.fstw 1
execute if score @s moon.fstw matches 60.. run scoreboard players set @s moon.fstg 0
execute if score @s moon.fstw matches 60.. run scoreboard players set @s moon.fstw 0
execute if score @s moon.fsc matches 1.. run scoreboard players remove @s moon.fsc 1
scoreboard players operation #thr moon.fv = @s moon.fmax
scoreboard players set #c6 moon.fv 6
scoreboard players operation #thr moon.fv *= #c6 moon.fv
scoreboard players operation #thr moon.fv /= #c100 moon.fv
execute if score @s moon.fst matches 1 unless score @s moon.fsc matches 1.. if score @s moon.fstg >= #thr moon.fv unless entity @s[tag=moon.finv] run function moon:boss/stagger
execute if entity @s[tag=moon.fstag] run return run function moon:boss/stagger_tick
execute if score @s moon.fst matches 1 if score @s moon.fnd matches 600.. if entity {V} unless entity @s[tag=moon.finv] run function moon:boss/{bid}/drag
{gap_lines}
# leash: never leave the arena
execute if entity {MARK.replace("limit=1]", f"limit=1,distance={R - 2}..]")} facing entity {MARK} feet rotated ~ 0 positioned ^ ^ ^0.8 run tp @s ~ ~ ~
# idle -> move + pick an attack
execute if score @s moon.fst matches 1 run function moon:boss/{bid}/move
execute if score @s moon.fst matches 1 run scoreboard players remove @s moon.fcd 1
execute if score @s moon.fst matches 1 if score @s moon.fcd matches ..0 if entity {V} run function moon:boss/{bid}/choose
execute if score @s moon.fst matches 2 run function moon:boss/{bid}/attack
""")
        fn(f"boss/{bid}/intro_end", f"""
scoreboard players set @s moon.fst 1
scoreboard players set @s moon.fcd 20
tag @s remove moon.finv
playsound minecraft:entity.ender_dragon.growl hostile @a[distance=..64] ~ ~ ~ 1.6 0.7
""")
        fn(f"boss/{bid}/move", (f"""
execute if entity {V} facing entity @p[tag=moon.ftgt] feet rotated ~ 0 run rotate @s ~ 0
execute if entity {V} unless entity @p[tag=moon.ftgt,distance=..{max(3, int(scale * 1.6))}] facing entity @p[tag=moon.ftgt] feet rotated ~ 0 positioned ^ ^ ^{speed} run tp @s ~ ~ ~
""" if speed > 0 else f"""
execute if entity {V} facing entity @p[tag=moon.ftgt] feet rotated ~ 0 run rotate @s ~ 0
"""))
        fn(f"boss/{bid}/attack", "\n".join(f"execute if score @s moon.fatk matches {a[0]} run return run function moon:boss/{bid}/a/{a[1]}" for a in attacks))
        fn(f"boss/{bid}/end_attack", f"""
scoreboard players set @s moon.fst 1
execute if score @s moon.fph matches 1 run scoreboard players set @s moon.fcd {cd[1]}
execute if score @s moon.fph matches 2 run scoreboard players set @s moon.fcd {cd[2]}
execute if score @s moon.fph matches 3 run scoreboard players set @s moon.fcd {cd[3]}
function moon:boss/{bid}/pose/rest
""")
        fn(f"boss/{bid}/die", f"""
scoreboard players set @s moon.fst 9
scoreboard players set @s moon.ft 0
tag @s add moon.finv
function moon:boss/{bid}/pose/dead
playsound minecraft:entity.wither.death hostile @a[distance=..80] ~ ~ ~ 1.2 0.6
function moon:boss/bar_rm
""")
        fn(f"boss/{bid}/dying", f"""
scoreboard players add @s moon.ft 1
execute if score @s moon.ft matches 1..60 run particle minecraft:explosion ~ ~{rig.height / 2:.1f} ~ {scale:.1f} {rig.height / 3:.1f} {scale:.1f} 0 2 force
execute if score @s moon.ft matches 60 run function moon:boss/{bid}/win
""")
        fn(f"boss/{bid}/win", f"""
# participants: everyone fighting here
execute as {MARK} at @s run function moon:boss/{bid}/arena_second
loot spawn ~ ~1 ~ loot moon:boss/{bid}
data modify storage moon:boss defeated.{bid} set value 1b
advancement grant {V} only moon:boss/{bid}
{die_extra}
execute as {MARK} run scoreboard players set @s moon.fst 2
execute as {MARK} run scoreboard players set @s moon.fcool 18000
function moon:boss/{bid}/cleanup
""")
        fn(f"boss/{bid}/reset", f"""
# everyone left or died: despawn, re-arm the core right away
execute as {MARK} run scoreboard players set @s moon.fst 0
function moon:boss/bar_rm
""" + ("function moon:boss/colossus/shards_refund\n" if bid == "colossus" else "") + reset_extra + f"function moon:boss/{bid}/cleanup\n")
        fn(f"boss/{bid}/cleanup", f"""
execute as @e[type=minecraft:block_display,tag=moon.fp,distance=..48] if score @s moon.fuid = #uid moon.fv run kill @s
scoreboard players operation #uid moon.fv = @s moon.fuid
execute as @e[tag=moon.fpm,distance=..48] if score @s moon.fuid = #uid moon.fv run kill @s
kill @e[tag=moon.fmin,distance=..{R + 24}]
kill @e[tag=moon.ffx,distance=..{R + 24}]
kill @e[type=minecraft:marker,tag=moon.fgapm,distance=..{2 * R + 24}]
stopsound @a[distance=..{2 * R + 40}] record minecraft:music.dragon
tag @a[distance=..{2 * R + 40}] remove moon.ftgt
tag @a[distance=..{R + 30}] remove moon.fin
kill @s
""")
        fn(f"boss/test/summon_{bid}", f"""
# TEST: summon here, ignoring shards/cooldowns; creative players count as fighters
kill @e[type=minecraft:marker,tag=moon.farena,distance=..2]
summon minecraft:marker ~ ~ ~ {{Tags:["moon.farena"]}}
scoreboard players set @e[type=minecraft:marker,tag=moon.farena,distance=..1,limit=1] moon.fkind {kind}
execute as @e[type=minecraft:marker,tag=moon.farena,distance=..1,limit=1] at @s run function moon:boss/{bid}/start
tag @e[type=minecraft:ravager,tag=moon.boss.{bid},distance=..6] add moon.ftest
""")

    # =====================================================================================  HARVESTER PRIME
    # attacks: (id, name, phases, weight)
    H = BY["harvester"]; R = H[4]; V = VALID(R)
    gen_boss(*H, attacks=[(1, "charge", (1, 2, 3), 4), (2, "sweep", (1, 2, 3), 3), (3, "vent", (1, 2, 3), 2), (4, "rubble", (1, 2, 3), 3),
                          (5, "conveyor", (2, 3), 3), (6, "drones", (2, 3), 2), (7, "rings", (3,), 3)],
             tick_extra="""execute if score @s moon.fst matches 1 store result score #m5 moon.fv run scoreboard players get @s moon.ft
scoreboard players operation #m5 moon.fv %= #c10 moon.fv
execute if score @s moon.fst matches 1 if score #m5 moon.fv matches 0 run function moon:boss/harvester/pose/spin
execute if score @s moon.fst matches 1 if score #m5 moon.fv matches 5 run function moon:boss/harvester/pose/rest""",
             die_extra=f"execute as {V} run function moon:boss/give_shard {{s:\"harvester\",n:\"Harvester Prime\"}}")
    fn("boss/harvester/phase2", """
scoreboard players set @s moon.fph 2
playsound minecraft:block.anvil.land hostile @a[distance=..48] ~ ~ ~ 1.5 0.5
function moon:boss/harvester/a/drones_spawn
""")
    fn("boss/harvester/phase3", """
scoreboard players set @s moon.fph 3
playsound minecraft:entity.iron_golem.death hostile @a[distance=..48] ~ ~ ~ 1.5 0.5
particle minecraft:large_smoke ~ ~4 ~ 2 1 2 0.05 60 force
""")
    # Drill Charge: aim at the target, then plough 0.95 b/t for up to 26 ticks; anyone within 2.6 of the drill: 9 + fling
    fn("boss/harvester/a/charge", f"""
execute if score @s moon.ft matches 1 run function moon:boss/harvester/pose/charge
execute if score @s moon.ft matches 1 facing entity @p[tag=moon.fin] feet rotated ~ 0 run rotate @s ~ 0
execute if score @s moon.ft matches 1..12 run particle minecraft:large_smoke ^ ^1 ^-3 0.6 0.4 0.6 0.02 4 force
execute if score @s moon.ft matches 12 run playsound minecraft:entity.ravager.roar hostile @a[distance=..48] ~ ~ ~ 2 0.6
execute if score @s moon.ft matches 13..38 positioned ^ ^ ^0.95 run tp @s ~ ~ ~
execute if score @s moon.ft matches 13..38 if score @s moon.ft matches 13..38 run particle minecraft:block{{block_state:"minecraft:andesite"}} ^ ^1 ^4 1 0.5 1 0 12 force
execute if score @s moon.ft matches 13..38 positioned ^ ^1 ^4 as @a[distance=..2.6,gamemode=!spectator] unless score @s moon.fhc matches 1.. run function moon:boss/harvester/hit_drill
execute if score @s moon.ft matches 13..38 if entity {MARK.replace("limit=1]", f"limit=1,distance={R - 3}..]")} run scoreboard players set @s moon.ft 39
execute if score @s moon.ft matches 39 if score @s moon.fph matches 3 unless score @s moon.fhit matches 1.. run function moon:boss/harvester/charge_again
execute if score @s moon.ft matches 46.. run scoreboard players set @s moon.fhit 0
execute if score @s moon.ft matches 46.. run function moon:boss/harvester/end_attack
""")
    fn("boss/harvester/charge_again", "scoreboard players set @s moon.fhit 1\nscoreboard players set @s moon.ft 0")
    fn("boss/harvester/hit_drill", f"""
scoreboard players set @s moon.fhc 15
{DMG(9)}
effect give @s minecraft:levitation 1 4 true
""")
    # Grinder Sweep: arms swing; front 7-block arc (ahead and to the sides): 7 + mining fatigue
    fn("boss/harvester/a/sweep", f"""
execute if score @s moon.ft matches 1 run function moon:boss/harvester/pose/sweep
execute if score @s moon.ft matches 10 run playsound minecraft:entity.player.attack.sweep hostile @a[distance=..32] ~ ~ ~ 2 0.5
execute if score @s moon.ft matches 10 positioned ^ ^ ^3 run particle minecraft:sweep_attack ~ ~1.5 ~ 3 0.4 3 0 14 force
execute if score @s moon.ft matches 10 positioned ^ ^ ^3 as @a[distance=..5,gamemode=!spectator] run function moon:boss/harvester/hit_sweep
execute if score @s moon.ft matches 24.. run function moon:boss/harvester/end_attack
""")
    fn("boss/harvester/hit_sweep", f"""
{DMG(7)}
effect give @s minecraft:mining_fatigue 6 1 true
""")
    # Heat Vent: everyone within 9: +45 body heat (Moon temperature system) and 4 dmg; phase 3: also -20 s oxygen
    fn("boss/harvester/a/vent", """
execute if score @s moon.ft matches 1 run function moon:boss/harvester/pose/vent
execute if score @s moon.ft matches 1..14 run particle minecraft:cloud ~ ~4 ~ 0.6 0.2 0.6 0.05 6 force
execute if score @s moon.ft matches 15 run playsound minecraft:block.fire.extinguish hostile @a[distance=..32] ~ ~ ~ 2 0.4
execute if score @s moon.ft matches 15 run particle minecraft:cloud ~ ~1 ~ 4 0.5 4 0.15 160 force
execute if score @s moon.ft matches 15 as @a[distance=..9,gamemode=!spectator] run function moon:boss/harvester/hit_vent
execute if score @s moon.ft matches 30.. run function moon:boss/harvester/end_attack
""")
    fn("boss/harvester/hit_vent", f"""
{DMG(4)}
scoreboard players add @s moon.heat 45
execute if score @s moon.heat matches 121.. run scoreboard players set @s moon.heat 120
execute if score {BASE} moon.fph matches 3 run scoreboard players remove @s moon.o2 20
""")
    # Rubble Rain: chunks fall on every fighter's position (15 ticks to move); twice in phase 2+
    fn("boss/harvester/a/rubble", f"""
execute if score @s moon.ft matches 1 run playsound minecraft:block.deepslate.break hostile @a[distance=..48] ~ ~ ~ 2 0.5
execute if score @s moon.ft matches 1 run {rubble_all(R)}
execute if score @s moon.ft matches 18 if score @s moon.fph matches 2.. run {rubble_all(R)}
execute if score @s moon.ft matches 36.. run function moon:boss/harvester/end_attack
""")
    # Conveyor Pull: everyone within 16 is dragged toward the drill for 30 ticks, then the grinder bites (8 within 4.5)
    fn("boss/harvester/a/conveyor", f"""
execute if score @s moon.ft matches 1 run function moon:boss/harvester/pose/charge
execute if score @s moon.ft matches 1..30 as @a[tag=moon.fin,distance=4.5..16] at @s facing entity {BASE} feet positioned ^ ^ ^0.28 run tp @s ~ ~ ~
execute if score @s moon.ft matches 1..30 run particle minecraft:crit ~ ~1 ~ 6 0.3 6 0 10 force
execute if score @s moon.ft matches 32 run function moon:boss/harvester/pose/spin
execute if score @s moon.ft matches 32 positioned ^ ^ ^2.5 as @a[distance=..4.5,gamemode=!spectator] run {DMG(8)}
execute if score @s moon.ft matches 32 run playsound minecraft:block.grindstone.use hostile @a[distance=..32] ~ ~ ~ 2 0.5
execute if score @s moon.ft matches 44.. run function moon:boss/harvester/end_attack
""")
    fn("boss/harvester/a/drones", """
execute if score @s moon.ft matches 1 run function moon:boss/harvester/a/drones_spawn
execute if score @s moon.ft matches 20.. run function moon:boss/harvester/end_attack
""")
    fn("boss/harvester/a/drones_spawn", f"""
playsound minecraft:block.beacon.activate hostile @a[distance=..48] ~ ~ ~ 1.5 1.6
execute positioned ^3 ^3 ^-2 run function moon:boss/m/mining_drone
execute positioned ^-3 ^3 ^-2 run function moon:boss/m/mining_drone
execute if entity @a[tag=moon.fin,distance=..{2 * R + 12},limit=2] positioned ^ ^ ^-6 run function moon:boss/m/mutated_miner
execute if score @s moon.fph matches 3 positioned ^5 ^ ^4 run function moon:boss/m/sentry_turret
""")
    fn("boss/harvester/a/rings", f"""
execute if score @s moon.ft matches 1 run playsound minecraft:block.anvil.land hostile @a[distance=..48] ~ ~ ~ 2 0.4
execute if score @s moon.ft matches 1 run {ring()}
execute if score @s moon.ft matches 14 run {ring()}
execute if score @s moon.ft matches 28 run {ring()}
execute if score @s moon.ft matches 40.. run function moon:boss/harvester/end_attack
""")

    # =====================================================================================  THE GRAND LUNAR (stationary on its throne)
    G = BY["grand_lunar"]; R = G[4]; V = VALID(R)
    gen_boss(*G, attacks=[(1, "spike", (1, 2, 3), 4), (2, "acid", (1, 2, 3), 3), (3, "scythe", (1, 2, 3), 3),
                          (4, "brood", (2, 3), 3), (5, "lift", (2, 3), 3), (6, "collapse", (3,), 4)],
             tick_extra="""execute store result score #m5 moon.fv run scoreboard players get @s moon.ft
scoreboard players set #c40 moon.fv 40
scoreboard players operation #m5 moon.fv %= #c40 moon.fv
execute if score @s moon.fst matches 1 if score #m5 moon.fv matches 0 run function moon:boss/grand_lunar/pose/pulse
execute if score @s moon.fst matches 1 if score #m5 moon.fv matches 20 run function moon:boss/grand_lunar/pose/rest""",
             die_extra=f"execute as {V} run function moon:boss/give_shard {{s:\"grand_lunar\",n:\"The Grand Lunar\"}}")
    fn("boss/grand_lunar/phase2", """
scoreboard players set @s moon.fph 2
playsound minecraft:entity.elder_guardian.curse hostile @a[distance=..48] ~ ~ ~ 1.5 0.6
function moon:boss/grand_lunar/a/brood_spawn
""")
    fn("boss/grand_lunar/phase3", """
scoreboard players set @s moon.fph 3
playsound minecraft:entity.elder_guardian.curse hostile @a[distance=..48] ~ ~ ~ 2 0.4
function moon:boss/m/selenite_brute
""")
    # Mind Spike: every fighter at once: 5 dmg + nausea 4 s + darkness 2 s (phase 3: also -15 s oxygen)
    fn("boss/grand_lunar/a/spike", f"""
execute if score @s moon.ft matches 1 run function moon:boss/grand_lunar/pose/cast
execute if score @s moon.ft matches 1..16 run particle minecraft:witch ~ ~6 ~ 2 1 2 0 8 force
execute if score @s moon.ft matches 16 run playsound minecraft:entity.warden.sonic_boom hostile @a[distance=..48] ~ ~ ~ 1.2 1.4
execute if score @s moon.ft matches 16 as {V} at @s run function moon:boss/grand_lunar/hit_spike
execute if score @s moon.ft matches 30.. run function moon:boss/grand_lunar/end_attack
""")
    fn("boss/grand_lunar/hit_spike", f"""
particle minecraft:sonic_boom ~ ~1 ~ 0 0 0 0 1 force
{DMG(5)}
effect give @s minecraft:nausea 4 0 true
effect give @s minecraft:darkness 2 0 true
execute if score {BASE} moon.fph matches 3 run scoreboard players remove @s moon.o2 15
""")
    # Acid Rain: acid pools under up to 3 fighters (poison + harming cloud, 6 s); 5 in phase 3
    acid = ('summon minecraft:area_effect_cloud ~ ~0.2 ~ {Tags:["moon.ffx","moon.fx_vis"],Radius:2.6f,Duration:120,RadiusPerTick:0f,WaitTime:10,'
            'ReapplicationDelay:20,custom_particle:{type:"minecraft:item_slime"},'
            'potion_contents:{custom_effects:[{id:"minecraft:poison",duration:80,amplifier:1b},{id:"minecraft:instant_damage",duration:1,amplifier:0b}]}}')
    fn("boss/grand_lunar/a/acid", f"""
execute if score @s moon.ft matches 1 run function moon:boss/grand_lunar/pose/cast
execute if score @s moon.ft matches 8 run playsound minecraft:entity.slime.squish hostile @a[distance=..40] ~ ~ ~ 2 0.5
execute if score @s moon.ft matches 8 as @a[tag=moon.fin,distance=..{2 * R + 12},limit=3,sort=random] at @s run {acid}
execute if score @s moon.ft matches 8 if score @s moon.fph matches 3 as @a[tag=moon.fin,distance=..{2 * R + 12},limit=2,sort=random] at @s positioned ^ ^ ^3 run {acid}
execute if score @s moon.ft matches 26.. run function moon:boss/grand_lunar/end_attack
""")
    # Scythe Arms: 360-degree sweep r 6: 7 dmg + knockback
    fn("boss/grand_lunar/a/scythe", f"""
execute if score @s moon.ft matches 1 run function moon:boss/grand_lunar/pose/sweep
execute if score @s moon.ft matches 10 run particle minecraft:sweep_attack ~ ~2 ~ 3.5 0.3 3.5 0 20 force
execute if score @s moon.ft matches 10 run playsound minecraft:entity.player.attack.sweep hostile @a[distance=..32] ~ ~ ~ 2 0.4
execute if score @s moon.ft matches 10 as @a[distance=..6,gamemode=!spectator] run {DMG(7)}
execute if score @s moon.ft matches 22.. run function moon:boss/grand_lunar/end_attack
""")
    fn("boss/grand_lunar/a/brood", """
execute if score @s moon.ft matches 1 run function moon:boss/grand_lunar/a/brood_spawn
execute if score @s moon.ft matches 20.. run function moon:boss/grand_lunar/end_attack
""")
    fn("boss/grand_lunar/a/brood_spawn", f"""
playsound minecraft:entity.silverfish.ambient hostile @a[distance=..48] ~ ~ ~ 2 0.5
execute positioned ^4 ^ ^3 run function moon:boss/m/selenite_drone
execute positioned ^-4 ^ ^3 run function moon:boss/m/selenite_drone
execute as @a[tag=moon.fin,distance=..{2 * R + 12},limit=3,sort=random] at @s positioned ^ ^ ^-4 run function moon:boss/m/selenite_spitter
""")
    # Psionic Lift: everyone floats (levitation 2 s), then is slammed back down: 6 dmg on landing
    fn("boss/grand_lunar/a/lift", f"""
execute if score @s moon.ft matches 1 run function moon:boss/grand_lunar/pose/cast
execute if score @s moon.ft matches 1 as {V} run effect give @s minecraft:levitation 2 3 true
execute if score @s moon.ft matches 1..40 as {V} at @s run particle minecraft:witch ~ ~ ~ 0.3 0.6 0.3 0 2 force
execute if score @s moon.ft matches 42 as {V} run effect clear @s minecraft:levitation
execute if score @s moon.ft matches 42 as {V} run {DMG(6)}
execute if score @s moon.ft matches 42 run playsound minecraft:entity.warden.attack_impact hostile @a[distance=..48] ~ ~ ~ 2 0.5
execute if score @s moon.ft matches 56.. run function moon:boss/grand_lunar/end_attack
""")
    # Hive Collapse: debris on every fighter, three waves
    fn("boss/grand_lunar/a/collapse", f"""
execute if score @s moon.ft matches 1 run playsound minecraft:block.beehive.shear hostile @a[distance=..48] ~ ~ ~ 2 0.4
execute if score @s moon.ft matches 1 run {rubble_all(R)}
execute if score @s moon.ft matches 20 run {rubble_all(R)}
execute if score @s moon.ft matches 40 run {rubble_all(R)}
execute if score @s moon.ft matches 58.. run function moon:boss/grand_lunar/end_attack
""")

    # =====================================================================================  MONOLITH SENTINEL (hovers, blinks)
    M = BY["monolith"]; R = M[4]; V = VALID(R)
    gen_boss(*M, attacks=[(1, "prism", (1, 2, 3), 4), (2, "blink", (1, 2, 3), 3), (3, "cubes", (1, 2, 3), 3),
                          (4, "invert", (2, 3), 3), (5, "signal", (3,), 3), (6, "well", (3,), 3)],
             tick_extra="""execute store result score #m5 moon.fv run scoreboard players get @s moon.ft
scoreboard players set #c40 moon.fv 40
scoreboard players operation #m5 moon.fv %= #c40 moon.fv
execute if score #m5 moon.fv matches 0 run function moon:boss/monolith/pose/spin
execute if score #m5 moon.fv matches 20 run function moon:boss/monolith/pose/spin2""",
             die_extra=f"execute as {V} run function moon:boss/give_shard {{s:\"monolith\",n:\"Monolith Sentinel\"}}\nfunction moon:boss/hook/reveal_temple")
    fn("boss/hook/reveal_temple", "function moon:boss/hook/reveal_temple_call")
    fn("boss/hook/reveal_temple_call", "function moon:e2/reveal_temple")
    fn("boss/monolith/phase2", "scoreboard players set @s moon.fph 2\nplaysound minecraft:block.beacon.power_select hostile @a[distance=..64] ~ ~ ~ 2 0.5")
    fn("boss/monolith/phase3", "scoreboard players set @s moon.fph 3\nplaysound minecraft:block.end_portal.spawn hostile @a[distance=..64] ~ ~ ~ 1 1.4")
    # Prism Beam: a 26-block beam at knee height (jump it!) sweeps a full turn in 60 ticks: 8 dmg per hit
    fn("boss/monolith/a/prism", f"""
execute if score @s moon.ft matches 1 run function moon:boss/monolith/pose/tilt
execute if score @s moon.ft matches 1 run playsound minecraft:block.beacon.activate hostile @a[distance=..64] ~ ~ ~ 2 0.6
execute if score @s moon.ft matches 8..68 run rotate @s ~6 0
""" + "\n".join(f"execute if score @s moon.ft matches 8..68 rotated as @s rotated ~ 0 positioned ^ ^{-2.6} ^{k} run function moon:boss/hit/beam_8" for k in range(2, 27, 2)) + """
execute if score @s moon.ft matches 8..68 if score @s moon.fph matches 3 rotated as @s rotated ~180 0 positioned ^ ^-2.6 ^10 run function moon:boss/hit/beam_8
execute if score @s moon.ft matches 8..68 if score @s moon.fph matches 3 rotated as @s rotated ~180 0 positioned ^ ^-2.6 ^16 run function moon:boss/hit/beam_8
execute if score @s moon.ft matches 74.. run function moon:boss/monolith/end_attack
""")
    # Blink: vanish, reappear somewhere in the arena, pulse r 6: 6 dmg + darkness
    fn("boss/monolith/a/blink", f"""
execute if score @s moon.ft matches 1 run function moon:boss/monolith/pose/open
execute if score @s moon.ft matches 6 run particle minecraft:reverse_portal ~ ~5 ~ 1.5 4 1.5 0.1 120 force
execute if score @s moon.ft matches 8 store result storage moon:boss bl.x int 1 run random value -{R - 8}..{R - 8}
execute if score @s moon.ft matches 8 store result storage moon:boss bl.z int 1 run random value -{R - 8}..{R - 8}
execute if score @s moon.ft matches 8 at {MARK} run function moon:boss/monolith/blink_to with storage moon:boss bl
execute if score @s moon.ft matches 12 run playsound minecraft:entity.enderman.teleport hostile @a[distance=..64] ~ ~ ~ 2 0.5
execute if score @s moon.ft matches 14 run particle minecraft:sonic_boom ~ ~2 ~ 3 1 3 0 8 force
execute if score @s moon.ft matches 14 as @a[distance=..6.5,gamemode=!spectator] run function moon:boss/monolith/hit_pulse
execute if score @s moon.ft matches 30.. run function moon:boss/monolith/end_attack
""")
    fn("boss/monolith/blink_to", f"$tp {BASE} ~$(x) ~{M[12]} ~$(z)")
    fn("boss/monolith/hit_pulse", f"""
{DMG(6)}
effect give @s minecraft:darkness 3 0 true
""")
    # Black Cubes: one cube fired at every fighter (3 volleys in phase 2+): 7 dmg + darkness
    cube = ('summon minecraft:block_display ~ ~ ~ {Tags:["moon.ffx","moon.fx_cube"],teleport_duration:1,block_state:"minecraft:crying_obsidian",'
            'transformation:{left_rotation:[0.2f,0.3f,0.1f,0.92f],right_rotation:[0f,0f,0f,1f],translation:[-0.35f,-0.35f,-0.35f],scale:[0.7f,0.7f,0.7f]}}')
    fn("boss/monolith/cube_init", """
tag @s add moon.ffx
tag @s add moon.fx_cube
data merge entity @s {teleport_duration:1,block_state:"minecraft:crying_obsidian",transformation:{left_rotation:[0.2f,0.3f,0.1f,0.92f],right_rotation:[0f,0f,0f,1f],translation:[-0.35f,-0.35f,-0.35f],scale:[0.7f,0.7f,0.7f]}}
tp @s ~ ~ ~ ~ ~
""")
    fn("boss/monolith/a/cubes", f"""
execute if score @s moon.ft matches 1 run function moon:boss/monolith/pose/open
execute if score @s moon.ft matches 6 run function moon:boss/monolith/cubes_fire
execute if score @s moon.ft matches 20 if score @s moon.fph matches 2.. run function moon:boss/monolith/cubes_fire
execute if score @s moon.ft matches 34 if score @s moon.fph matches 2.. run function moon:boss/monolith/cubes_fire
execute if score @s moon.ft matches 46.. run function moon:boss/monolith/end_attack
""")
    fn("boss/monolith/cubes_fire", f"""
playsound minecraft:entity.shulker.shoot hostile @a[distance=..64] ~ ~ ~ 2 0.5
execute as {V} at {BASE} positioned ~ ~5 ~ facing entity @s eyes summon minecraft:block_display run function moon:boss/monolith/cube_init
""")
    # Gravity Inversion: everyone rises (levitation 3 s) while two beams sweep at their height; then gravity returns
    fn("boss/monolith/a/invert", f"""
execute if score @s moon.ft matches 1 run function moon:boss/monolith/pose/tilt
execute if score @s moon.ft matches 1 as {V} run effect give @s minecraft:levitation 3 2 true
execute if score @s moon.ft matches 1 run playsound minecraft:block.end_portal_frame.fill hostile @a[distance=..64] ~ ~ ~ 2 0.5
execute if score @s moon.ft matches 20..60 run rotate @s ~7 0
""" + "\n".join(f"execute if score @s moon.ft matches 20..60 rotated as @s rotated ~{a} 0 positioned ^ ^5 ^{k} run function moon:boss/hit/beam_6" for a in (0, 180) for k in range(4, 25, 3)) + """
execute if score @s moon.ft matches 70.. run function moon:boss/monolith/end_attack
""")
    # Signal Overload (the TMA-1 scream): 3 pulses: everyone in the arena: 4 dmg + darkness + -20 s oxygen
    fn("boss/monolith/a/signal", f"""
execute if score @s moon.ft matches 1 run function moon:boss/monolith/pose/open
execute if score @s moon.ft matches 10 run function moon:boss/monolith/signal_pulse
execute if score @s moon.ft matches 30 run function moon:boss/monolith/signal_pulse
execute if score @s moon.ft matches 50 run function moon:boss/monolith/signal_pulse
execute if score @s moon.ft matches 64.. run function moon:boss/monolith/end_attack
""")
    fn("boss/monolith/signal_pulse", f"""
playsound minecraft:block.note_block.bit hostile @a[distance=..80] ~ ~ ~ 2 2
playsound minecraft:entity.warden.sonic_charge hostile @a[distance=..80] ~ ~ ~ 2 1.6
execute as {V} at @s run particle minecraft:sonic_boom ~ ~1 ~ 0 0 0 0 1 force
execute as {V} run {DMG(4)}
execute as {V} run effect give @s minecraft:darkness 3 0 true
execute as {V} run scoreboard players remove @s moon.o2 20
""")
    # Gravity Well: pulls everyone in for 40 ticks, then implodes: 10 dmg within 5
    fn("boss/monolith/a/well", f"""
execute if score @s moon.ft matches 1 run function moon:boss/monolith/pose/open
execute if score @s moon.ft matches 1..40 as @a[tag=moon.fin,distance=5..{2 * R + 12}] at @s facing entity {BASE} feet positioned ^ ^ ^0.3 run tp @s ~ ~ ~
execute if score @s moon.ft matches 1..40 run particle minecraft:reverse_portal ~ ~ ~ 6 1 6 0.2 30 force
execute if score @s moon.ft matches 44 run particle minecraft:explosion_emitter ~ ~ ~ 1 1 1 0 2 force
execute if score @s moon.ft matches 44 positioned ~ ~-{M[12]} ~ as @a[distance=..5,gamemode=!spectator] run {DMG(10)}
execute if score @s moon.ft matches 44 run playsound minecraft:entity.generic.explode hostile @a[distance=..48] ~ ~ ~ 2 0.5
execute if score @s moon.ft matches 58.. run function moon:boss/monolith/end_attack
""")

    # =====================================================================================  CITADEL WARDEN (shield phases)
    W = BY["warden"]; R = W[4]; V = VALID(R)
    gen_boss(*W, attacks=[(1, "cleave", (1, 2, 3), 4), (2, "bash", (1, 2, 3), 3), (3, "phase", (1, 2, 3), 3),
                          (4, "starfall", (3,), 4), (5, "minions", (2, 3), 2)],
             tick_extra="execute if entity @s[tag=moon.fshield] run function moon:boss/warden/shield_tick",
             die_extra=f"execute as {V} run function moon:boss/give_shard {{s:\"warden\",n:\"Citadel Warden\"}}")
    fn("boss/warden/phase2", "scoreboard players set @s moon.fph 2\nfunction moon:boss/warden/aegis")
    fn("boss/warden/phase3", "scoreboard players set @s moon.fph 3\nfunction moon:boss/warden/aegis")
    # Aegis: invulnerable behind a shield until the 2 (+1 per 2 extra players) pylons are destroyed (6 + 3/player hits each)
    # - or 25 s pass: then the shield detonates (10 dmg to everyone within 12) and drops anyway.
    pyl = ('summon minecraft:interaction ~ ~ ~ {Tags:["moon.ffx","moon.fx_pylon","moon.fpyl"],width:1.4f,height:3.2f,response:1b}')
    pylv = ('summon minecraft:block_display ~-0.6 ~ ~-0.6 {Tags:["moon.ffx","moon.fx_pylonv"],block_state:"minecraft:purpur_pillar",brightness:{block:15,sky:15},'
            'transformation:{left_rotation:[0f,0f,0f,1f],right_rotation:[0f,0f,0f,1f],translation:[0f,0f,0f],scale:[1.2f,3.2f,1.2f]}}')
    fn("boss/warden/aegis", f"""
tag @s add moon.fshield
tag @s add moon.finv
scoreboard players set @s moon.ft 0
scoreboard players set @s moon.fst 1
scoreboard players set @s moon.fcd 9999
scoreboard players set @s moon.fage 0
function moon:boss/warden/pose/shield
playsound minecraft:block.respawn_anchor.set_spawn hostile @a[distance=..48] ~ ~ ~ 2 0.5
execute store result score #n moon.fv if entity {V}
scoreboard players set #c3 moon.fv 3
scoreboard players operation #n moon.fv *= #c3 moon.fv
scoreboard players add #n moon.fv 6
execute at {MARK} positioned ^ ^ ^{R - 4} run {pyl}
execute at {MARK} positioned ^ ^ ^{R - 4} run {pylv}
execute at {MARK} positioned ^ ^ ^-{R - 4} run {pyl}
execute at {MARK} positioned ^ ^ ^-{R - 4} run {pylv}
execute store result score #np moon.fv if entity {V}
execute if score #np moon.fv matches 3.. at {MARK} positioned ^{R - 4} ^ ^ run {pyl}
execute if score #np moon.fv matches 3.. at {MARK} positioned ^{R - 4} ^ ^ run {pylv}
execute if score #np moon.fv matches 5.. at {MARK} positioned ^-{R - 4} ^ ^ run {pyl}
execute if score #np moon.fv matches 5.. at {MARK} positioned ^-{R - 4} ^ ^ run {pylv}
scoreboard players operation @e[type=minecraft:interaction,tag=moon.fpyl,distance=..{2 * R}] moon.fhit = #n moon.fv
function moon:boss/m/citadel_sentinel
""")
    fn("boss/warden/shield_tick", f"""
scoreboard players add @s moon.fage 0
particle minecraft:dust{{color:[0.7,0.3,1.0],scale:2}} ~ ~2.5 ~ 1.6 1.6 1.6 0 6 force
execute unless entity @e[type=minecraft:interaction,tag=moon.fpyl,distance=..{2 * R}] run return run function moon:boss/warden/shield_down
execute store result score #sh moon.fv run scoreboard players get @s moon.ft
execute if score #sh moon.fv matches 500.. run function moon:boss/warden/shield_blast
""")
    fn("boss/warden/shield_blast", f"""
particle minecraft:explosion_emitter ~ ~2 ~ 2 1 2 0 4 force
playsound minecraft:entity.generic.explode hostile @a[distance=..48] ~ ~ ~ 2 0.4
execute as @a[distance=..12,gamemode=!spectator] run {DMG(10)}
kill @e[tag=moon.fpyl,distance=..{2 * R}]
kill @e[type=minecraft:block_display,tag=moon.fx_pylonv,distance=..{2 * R}]
function moon:boss/warden/shield_down
""")
    fn("boss/warden/shield_down", """
tag @s remove moon.fshield
tag @s remove moon.finv
scoreboard players set @s moon.fcd 10
scoreboard players set @s moon.ft 0
function moon:boss/warden/pose/rest
playsound minecraft:block.glass.break hostile @a[distance=..48] ~ ~ ~ 2 0.5
""")
    # Halberd Cleave: overhead chop, front cone r 7: 9 dmg (+3 fragments in phase 3)
    fn("boss/warden/a/cleave", f"""
execute if score @s moon.ft matches 1 run function moon:boss/warden/pose/cleave
execute if score @s moon.ft matches 12 run function moon:boss/warden/pose/strike
execute if score @s moon.ft matches 14 positioned ^ ^ ^3.5 run particle minecraft:sweep_attack ~ ~1 ~ 2 0.3 2 0 10 force
execute if score @s moon.ft matches 14 run playsound minecraft:entity.player.attack.crit hostile @a[distance=..32] ~ ~ ~ 2 0.5
execute if score @s moon.ft matches 14 positioned ^ ^ ^3.5 as @a[distance=..4,gamemode=!spectator] run {DMG(9)}
execute if score @s moon.ft matches 14 if score @s moon.fph matches 3 positioned ^ ^ ^7 run {ring()}
execute if score @s moon.ft matches 28.. run function moon:boss/warden/end_attack
""")
    # Shield Bash: lunges 10 blocks at the target: 7 dmg + big knockback (the tower top is walled; it's still a long fall)
    fn("boss/warden/a/bash", f"""
execute if score @s moon.ft matches 1 run function moon:boss/warden/pose/bash
execute if score @s moon.ft matches 1 facing entity @p[tag=moon.fin] feet rotated ~ 0 run rotate @s ~ 0
execute if score @s moon.ft matches 8..18 positioned ^ ^ ^0.9 run tp @s ~ ~ ~
execute if score @s moon.ft matches 8..18 positioned ^ ^1 ^1.6 as @a[distance=..2,gamemode=!spectator] unless score @s moon.fhc matches 1.. run function moon:boss/warden/hit_bash
execute if score @s moon.ft matches 30.. run function moon:boss/warden/end_attack
""")
    fn("boss/warden/hit_bash", f"""
scoreboard players set @s moon.fhc 15
{DMG(7)}
""")
    # Phase Strike: teleports behind a random fighter and strikes: 8 dmg
    fn("boss/warden/a/phase", f"""
execute if score @s moon.ft matches 1 run particle minecraft:portal ~ ~2 ~ 1 1.5 1 0.5 80 force
execute if score @s moon.ft matches 6 as @a[tag=moon.fin,distance=..{2 * R + 12},limit=1,sort=random] at @s rotated ~ 0 positioned ^ ^ ^-2.2 run tp {BASE} ~ ~ ~ facing entity @s feet
execute if score @s moon.ft matches 6 run playsound minecraft:entity.enderman.teleport hostile @a[distance=..48] ~ ~ ~ 2 0.6
execute if score @s moon.ft matches 6 run function moon:boss/warden/pose/cleave
execute if score @s moon.ft matches 14 run function moon:boss/warden/pose/strike
execute if score @s moon.ft matches 14 positioned ^ ^ ^2.5 as @a[distance=..3,gamemode=!spectator] run {DMG(8)}
execute if score @s moon.ft matches 26.. run function moon:boss/warden/end_attack
""")
    # Starfall: void meteors drop on every fighter, 3 waves
    fn("boss/warden/a/starfall", f"""
execute if score @s moon.ft matches 1 run function moon:boss/warden/pose/cleave
execute if score @s moon.ft matches 1 run {rocks_all(R, "minecraft:crying_obsidian", 1.4)}
execute if score @s moon.ft matches 18 run {rocks_all(R, "minecraft:crying_obsidian", 1.4)}
execute if score @s moon.ft matches 36 run {rocks_all(R, "minecraft:crying_obsidian", 1.4)}
execute if score @s moon.ft matches 56.. run function moon:boss/warden/end_attack
""")
    fn("boss/warden/a/minions", """
execute if score @s moon.ft matches 1 run function moon:boss/m/phase_wraith
execute if score @s moon.ft matches 1 run function moon:boss/m/citadel_sentinel
execute if score @s moon.ft matches 16.. run function moon:boss/warden/end_attack
""")

    # =====================================================================================  LUNAR COLOSSUS
    C = BY["colossus"]; R = C[4]; V = VALID(R)
    gen_boss(*C, attacks=[(1, "slam", (1, 2, 3), 4), (2, "rings", (1, 2, 3), 3), (3, "boulders", (1, 2, 3), 3),
                          (4, "laser", (2, 3), 4), (5, "spikes", (2, 3), 3), (6, "golems", (2, 3), 1), (7, "mites", (3,), 2)],
             tick_extra="""execute if entity @s[tag=moon.fshatter] run function moon:boss/colossus/shatter_tick
execute if score @s moon.fst matches 1 store result score #m5 moon.fv run scoreboard players get @s moon.ft
scoreboard players set #c24 moon.fv 24
scoreboard players operation #m5 moon.fv %= #c24 moon.fv
execute if score @s moon.fst matches 1 if score #m5 moon.fv matches 0 run function moon:boss/colossus/pose/step_l
execute if score @s moon.fst matches 1 if score #m5 moon.fv matches 12 run function moon:boss/colossus/pose/step_r
execute if score @s moon.fst matches 1 if score #m5 moon.fv matches 0 run playsound minecraft:entity.iron_golem.step hostile @a[distance=..48] ~ ~ ~ 2 0.4""",
             die_extra=f"""execute as {V} run function moon:boss/colossus/heart_give
title {V} times 10 80 30
title {V} subtitle {{text:"Its crystal heart still beats. Saturn is within reach.",color:"aqua"}}
title {V} title {{text:"THE COLOSSUS FALLS",color:"gold",bold:true}}""", phase_hp=(60, 30))
    fn("boss/colossus/phase2", """
scoreboard players set @s moon.fph 2
playsound minecraft:block.amethyst_block.resonate hostile @a[distance=..64] ~ ~ ~ 2 0.5
function moon:boss/colossus/pose/laser
""")
    # Shatter (phase 3): invulnerable, crystal shards (3 + 1 per 2 extra players, 8 + 3/player hits each) spread in the
    # arena; while any shard stands the Colossus regains 1% of max HP per second. Destroy them all to continue.
    shardi = ('summon minecraft:interaction ~ ~ ~ {Tags:["moon.ffx","moon.fx_shard","moon.fshardx"],width:1.8f,height:3.6f,response:1b}')
    shardv = ('summon minecraft:block_display ~-0.9 ~ ~-0.9 {Tags:["moon.ffx","moon.fx_pylonv"],block_state:"minecraft:amethyst_block",brightness:{block:15,sky:15},'
              'transformation:{left_rotation:[0.1f,0.3f,0f,0.95f],right_rotation:[0f,0f,0f,1f],translation:[0f,0f,0f],scale:[1.8f,3.6f,1.8f]}}')
    fn("boss/colossus/phase3", f"""
scoreboard players set @s moon.fph 3
tag @s add moon.fshatter
tag @s add moon.finv
scoreboard players set @s moon.fst 1
scoreboard players set @s moon.fcd 9999
function moon:boss/colossus/pose/shatter
playsound minecraft:block.glass.break hostile @a[distance=..64] ~ ~ ~ 2 0.4
playsound minecraft:block.amethyst_block.break hostile @a[distance=..64] ~ ~ ~ 2 0.5
execute store result score #n moon.fv if entity {V}
scoreboard players set #c3 moon.fv 3
scoreboard players operation #n moon.fv *= #c3 moon.fv
scoreboard players add #n moon.fv 8
""" + "\n".join(f"execute at {MARK} rotated {a} 0 positioned ^ ^ ^{R - 6} run {shardi}\nexecute at {MARK} rotated {a} 0 positioned ^ ^ ^{R - 6} run {shardv}" for a in (0, 120, 240)) + f"""
execute store result score #np moon.fv if entity {V}
execute if score #np moon.fv matches 3.. at {MARK} rotated 60 0 positioned ^ ^ ^{R - 10} run {shardi}
execute if score #np moon.fv matches 3.. at {MARK} rotated 60 0 positioned ^ ^ ^{R - 10} run {shardv}
execute if score #np moon.fv matches 5.. at {MARK} rotated 180 0 positioned ^ ^ ^{R - 10} run {shardi}
execute if score #np moon.fv matches 5.. at {MARK} rotated 180 0 positioned ^ ^ ^{R - 10} run {shardv}
scoreboard players operation @e[type=minecraft:interaction,tag=moon.fshardx,distance=..{2 * R + 6}] moon.fhit = #n moon.fv
function moon:boss/m/crystal_golem
""")
    fn("boss/colossus/shatter_tick", f"""
execute store result score #m5 moon.fv run scoreboard players get @s moon.ft
scoreboard players operation #m5 moon.fv %= #c20 moon.fv
execute if score #m5 moon.fv matches 0 run function moon:boss/colossus/shatter_heal
execute unless entity @e[type=minecraft:interaction,tag=moon.fshardx,distance=..{2 * R + 6}] run function moon:boss/colossus/shatter_end
""")
    fn("boss/colossus/shatter_heal", """
scoreboard players operation #h moon.fv = @s moon.fmax
scoreboard players operation #h moon.fv /= #c100 moon.fv
scoreboard players operation @s moon.fhp += #h moon.fv
execute if score @s moon.fhp > @s moon.fmax run scoreboard players operation @s moon.fhp = @s moon.fmax
particle minecraft:end_rod ~ ~8 ~ 2 3 2 0.05 20 force
""")
    fn("boss/colossus/shatter_end", f"""
tag @s remove moon.fshatter
tag @s remove moon.finv
kill @e[type=minecraft:block_display,tag=moon.fx_pylonv,distance=..{2 * R + 6}]
scoreboard players set @s moon.fcd 10
function moon:boss/colossus/pose/rest
playsound minecraft:entity.iron_golem.damage hostile @a[distance=..64] ~ ~ ~ 2 0.4
function moon:boss/m/regolith_mite
function moon:boss/m/regolith_mite
""")
    # Titan Slam: arms up, then down: everyone within 9: 12 dmg + launched (levitation) - low gravity sends them flying
    fn("boss/colossus/a/slam", f"""
execute if score @s moon.ft matches 1 run function moon:boss/colossus/pose/raise
execute if score @s moon.ft matches 1 run playsound minecraft:entity.ravager.roar hostile @a[distance=..64] ~ ~ ~ 2 0.4
execute if score @s moon.ft matches 18 run function moon:boss/colossus/pose/slam
execute if score @s moon.ft matches 20 positioned ^ ^ ^3 run {slam(R, 9, 12, 8)}
execute if score @s moon.ft matches 20 if score @s moon.fph matches 2.. positioned ^ ^ ^3 run {ring()}
execute if score @s moon.ft matches 40.. run function moon:boss/colossus/end_attack
""")
    fn("boss/colossus/a/rings", f"""
execute if score @s moon.ft matches 1 run function moon:boss/colossus/pose/raise
execute if score @s moon.ft matches 12 run function moon:boss/colossus/pose/slam
execute if score @s moon.ft matches 14 run {ring()}
execute if score @s moon.ft matches 14 run playsound minecraft:entity.generic.explode hostile @a[distance=..64] ~ ~ ~ 2 0.4
execute if score @s moon.ft matches 26 run {ring()}
execute if score @s moon.ft matches 38 run {ring()}
execute if score @s moon.ft matches 56.. run function moon:boss/colossus/end_attack
""")
    fn("boss/colossus/a/boulders", f"""
execute if score @s moon.ft matches 1 run function moon:boss/colossus/pose/throw
execute if score @s moon.ft matches 10 run playsound minecraft:entity.iron_golem.attack hostile @a[distance=..64] ~ ~ ~ 2 0.4
execute if score @s moon.ft matches 10 run {rocks_all(R)}
execute if score @s moon.ft matches 30 if score @s moon.fph matches 2.. run {rocks_all(R)}
execute if score @s moon.ft matches 46.. run function moon:boss/colossus/end_attack
""")
    # Crystal Laser: from the chest, 24 blocks, sweeps 270 degrees over 54 ticks at chest/knee height: 9 per hit
    fn("boss/colossus/a/laser", f"""
execute if score @s moon.ft matches 1 run function moon:boss/colossus/pose/laser
execute if score @s moon.ft matches 1 run rotate @s ~-135 0
execute if score @s moon.ft matches 1 run playsound minecraft:block.beacon.activate hostile @a[distance=..64] ~ ~ ~ 2 0.5
execute if score @s moon.ft matches 12..66 run rotate @s ~5 0
""" + "\n".join(f"execute if score @s moon.ft matches 12..66 rotated as @s rotated ~ 0 positioned ^ ^1.2 ^{k} run function moon:boss/hit/beam_9" for k in range(4, 25, 2)) + """
execute if score @s moon.ft matches 72.. run function moon:boss/colossus/end_attack
""")
    fn("boss/colossus/a/spikes", f"""
execute if score @s moon.ft matches 1 run function moon:boss/colossus/pose/raise
execute if score @s moon.ft matches 8 run function moon:boss/colossus/pose/slam
execute if score @s moon.ft matches 8 run {spikes_all(R)}
execute if score @s moon.ft matches 24 run {spikes_all(R)}
execute if score @s moon.ft matches 40 if score @s moon.fph matches 3 run {spikes_all(R)}
execute if score @s moon.ft matches 56.. run function moon:boss/colossus/end_attack
""")
    fn("boss/colossus/a/golems", """
execute if score @s moon.ft matches 1 positioned ^6 ^ ^2 run function moon:boss/m/crystal_golem
execute if score @s moon.ft matches 16.. run function moon:boss/colossus/end_attack
""")
    fn("boss/colossus/a/mites", f"""
execute if score @s moon.ft matches 1 as @a[tag=moon.fin,distance=..{2 * R + 12},limit=3,sort=random] at @s positioned ^ ^ ^-3 run function moon:boss/m/regolith_mite
execute if score @s moon.ft matches 1 positioned ^-6 ^ ^2 run function moon:boss/m/moon_crawler
execute if score @s moon.ft matches 16.. run function moon:boss/colossus/end_attack
""")

    # =====================================================================================  WORLD BOSSES
    # Shrines: place a Heavy Core on the foundation block (moss block / gilded blackstone / crying obsidian), hold the offering,
    # sneak on the core for 2 s. Works in any dimension. Trophies from the first two (+ the Colossus and Reaver Hearts) wake the final boss.
    def ITEMQ(key): return f'minecraft:command_block_minecart[minecraft:custom_data~{{moon:{{trophy:"{key}"}}}}]'
    TROPHY = {"thornheart": ("Heartwood Trophy", "dark_green", "minecraft:creaking_heart", "Cut from Thornheart, the Elder Root"),
              "infernal": ("Sovereign's Crown", "red", "minecraft:gold_ingot", "Pried from the Infernal Sovereign's skull"),
              "primordial": ("Primordial Core", "white", "minecraft:nether_star", "The heart of every realm, beating as one")}
    def trophy_item(k):
        n, c, m, l = TROPHY[k]
        return (f'minecraft:command_block_minecart[minecraft:item_model="{m}",minecraft:item_name={{text:"{n}",color:"{c}"}},minecraft:rarity="epic",'
                f'minecraft:enchantment_glint_override=true,minecraft:max_stack_size=16,minecraft:custom_data={{moon:{{trophy:"{k}"}}}},'
                f'minecraft:lore=[{{text:"{l}",color:"gray",italic:false}},{{text:"World Boss trophy",color:"gold",italic:false}}]]')
    for k in TROPHY: fn(f"boss/trophy/{k}", f"give @s {trophy_item(k)} 1")
    def offering(bid, item, label):
        fn(f"boss/{bid}/offer_no", f'title @s actionbar {{text:"The shrine wants an offering: hold {label} while you kneel on the core.",color:"gold"}}\nplaysound minecraft:block.respawn_anchor.deplete master @s ~ ~ ~ 1 0.6\nreturn 0')
        fn(f"boss/{bid}/offer_refund", f"execute at {MARK} run summon minecraft:item ~ ~1.2 ~ {{Item:{{id:\"minecraft:{item}\",count:1}}}}")
        return (f"execute unless items entity @s weapon.mainhand minecraft:{item} run return run function moon:boss/{bid}/offer_no\n"
                f"item modify entity @s weapon.mainhand {{type:\"minecraft:set_count\",count:-1,add:true}}\n"
                f"playsound minecraft:block.end_portal_frame.fill hostile @a[distance=..32] ~ ~ ~ 2 0.6\n")
    def fire_hit(name, dmg):
        fn(f"boss/hit/{name}", f"""
particle minecraft:flame ~ ~ ~ 0.25 0.25 0.25 0.01 4 force
execute as @a[distance=..1.7,gamemode=!spectator] unless score @s moon.fhc matches 1.. run function moon:boss/hit/{name}_p
""")
        fn(f"boss/hit/{name}_p", f"scoreboard players set @s moon.fhc 10\n{DMG(dmg)}")
    def void_hit(name, dmg):
        fn(f"boss/hit/{name}", f"""
particle minecraft:dust{{color:[0.7,0.3,1.0],scale:2.0}} ~ ~ ~ 0.2 0.2 0.2 0 2 force
particle minecraft:reverse_portal ~ ~ ~ 0.1 0.1 0.1 0.02 2 force
execute as @a[distance=..1.7,gamemode=!spectator] unless score @s moon.fhc matches 1.. run function moon:boss/hit/{name}_p
""")
        fn(f"boss/hit/{name}_p", f"scoreboard players set @s moon.fhc 10\n{DMG(dmg)}\neffect give @s minecraft:wither 3 1 true")
    fire_hit("fire_8", 8); void_hit("void_10", 10)
    def minion_cmd(mob, extra=""):
        return f'summon minecraft:{mob} ~ ~ ~ {{Tags:["moon.fmin"],PersistenceRequired:1b{extra}}}'

    # ---------------- THORNHEART, THE ELDER ROOT (Overworld)
    T = BY["thornheart"]; R = T[4]; V = VALID(R)
    spores = ('summon minecraft:area_effect_cloud ~ ~0.2 ~ {Tags:["moon.ffx","moon.fx_vis"],Radius:3.0f,Duration:120,RadiusPerTick:0f,WaitTime:10,'
              'ReapplicationDelay:20,custom_particle:{type:"minecraft:spore_blossom_air"},'
              'potion_contents:{custom_effects:[{id:"minecraft:poison",duration:80,amplifier:1b},{id:"minecraft:weakness",duration:100,amplifier:0b}]}}')
    gen_boss(*T, attacks=[(1, "roots", (1, 2, 3), 4), (2, "lash", (1, 2, 3), 4), (3, "slam", (1, 2, 3), 3), (4, "spores", (1, 2, 3), 3),
                          (5, "bind", (2, 3), 2), (6, "thralls", (2, 3), 2), (7, "boulders", (3,), 3)],
             die_extra=f"execute as {V} run function moon:boss/trophy/thornheart",
             pre_try=offering("thornheart", "golden_apple", "a Golden Apple"),
             reset_extra="function moon:boss/thornheart/offer_refund\n")
    fn("boss/thornheart/phase2", f"scoreboard players set @s moon.fph 2\nplaysound minecraft:entity.ravager.roar hostile @a[distance=..64] ~ ~ ~ 2 0.5\nfunction moon:boss/thornheart/thralls_spawn")
    fn("boss/thornheart/phase3", "scoreboard players set @s moon.fph 3\nplaysound minecraft:block.big_dripleaf.tilt_down hostile @a[distance=..64] ~ ~ ~ 2 0.4\nparticle minecraft:spore_blossom_air ~ ~6 ~ 4 3 4 0 200 force")
    fn("boss/thornheart/a/roots", f"""
execute if score @s moon.ft matches 1 run function moon:boss/thornheart/pose/cast
execute if score @s moon.ft matches 1 run playsound minecraft:block.rooted_dirt.break hostile @a[distance=..48] ~ ~ ~ 2 0.5
execute if score @s moon.ft matches 1 run {spikes_all(R)}
execute if score @s moon.ft matches 20 if score @s moon.fph matches 2.. run {spikes_all(R)}
execute if score @s moon.ft matches 40.. run function moon:boss/thornheart/end_attack
""")
    fn("boss/thornheart/a/lash", f"""
execute if score @s moon.ft matches 1 run function moon:boss/thornheart/pose/sweep
execute if score @s moon.ft matches 1 facing entity @p[tag=moon.fin] feet rotated ~ 0 run rotate @s ~ 0
execute if score @s moon.ft matches 10 run playsound minecraft:entity.player.attack.sweep hostile @a[distance=..32] ~ ~ ~ 2 0.5
execute if score @s moon.ft matches 10 positioned ^ ^ ^3.5 run particle minecraft:sweep_attack ~ ~1.5 ~ 3 0.4 3 0 14 force
execute if score @s moon.ft matches 10 positioned ^ ^ ^3.5 as @a[distance=..5,gamemode=!spectator] run function moon:boss/thornheart/hit_lash
execute if score @s moon.ft matches 24.. run function moon:boss/thornheart/end_attack
""")
    fn("boss/thornheart/hit_lash", f"{DMG(9)}\neffect give @s minecraft:slowness 3 1 true")
    fn("boss/thornheart/a/slam", f"""
execute if score @s moon.ft matches 1 run function moon:boss/thornheart/pose/slam
execute if score @s moon.ft matches 12 run {slam(R, 7, 8).replace(chr(10), chr(10) + 'execute if score @s moon.ft matches 12 run ')}
execute if score @s moon.ft matches 12 run {ring()}
execute if score @s moon.ft matches 30.. run function moon:boss/thornheart/end_attack
""")
    fn("boss/thornheart/a/spores", f"""
execute if score @s moon.ft matches 1 run function moon:boss/thornheart/pose/cast
execute if score @s moon.ft matches 8 run playsound minecraft:block.azalea.place hostile @a[distance=..40] ~ ~ ~ 2 0.5
execute if score @s moon.ft matches 8 as @a[tag=moon.fin,distance=..{2 * R + 12},limit=3,sort=random] at @s run {spores}
execute if score @s moon.ft matches 26.. run function moon:boss/thornheart/end_attack
""")
    fn("boss/thornheart/a/bind", f"""
execute if score @s moon.ft matches 1 run function moon:boss/thornheart/pose/cast
execute if score @s moon.ft matches 1..14 as {V} at @s run particle minecraft:block{{block_state:"minecraft:rooted_dirt"}} ~ ~0.2 ~ 0.6 0.1 0.6 0 6 force
execute if score @s moon.ft matches 15 as {V} run effect give @s minecraft:slowness 3 4 true
execute if score @s moon.ft matches 15 as {V} run {DMG(4)}
execute if score @s moon.ft matches 15 run playsound minecraft:block.hanging_roots.break hostile @a[distance=..40] ~ ~ ~ 2 0.5
execute if score @s moon.ft matches 30.. run function moon:boss/thornheart/end_attack
""")
    fn("boss/thornheart/a/thralls", "execute if score @s moon.ft matches 1 run function moon:boss/thornheart/thralls_spawn\nexecute if score @s moon.ft matches 16.. run function moon:boss/thornheart/end_attack")
    fn("boss/thornheart/thralls_spawn", f"""
playsound minecraft:entity.creaking.activate hostile @a[distance=..48] ~ ~ ~ 2 0.6
execute positioned ^4 ^ ^2 run {minion_cmd("bogged")}
execute positioned ^-4 ^ ^2 run {minion_cmd("bogged")}
execute positioned ^ ^ ^-4 run {minion_cmd("zombie", ',CustomName:{text:"Rootbound Thrall",color:"dark_green"},IsBaby:0b')}
""")
    fn("boss/thornheart/a/boulders", f"""
execute if score @s moon.ft matches 1 run function moon:boss/thornheart/pose/slam
execute if score @s moon.ft matches 1 run {rocks_all(R, "minecraft:mossy_cobblestone")}
execute if score @s moon.ft matches 20 run {rocks_all(R, "minecraft:mossy_cobblestone")}
execute if score @s moon.ft matches 44.. run function moon:boss/thornheart/end_attack
""")

    # ---------------- THE INFERNAL SOVEREIGN (Nether, hovers)
    I_ = BY["infernal"]; R = I_[4]; V = VALID(R)
    lava = ('summon minecraft:area_effect_cloud ~ ~0.2 ~ {Tags:["moon.ffx","moon.fx_vis"],Radius:2.4f,Duration:80,RadiusPerTick:0f,WaitTime:20,'
            'ReapplicationDelay:20,custom_particle:{type:"minecraft:dripping_lava"},'
            'potion_contents:{custom_effects:[{id:"minecraft:instant_damage",duration:1,amplifier:0b},{id:"minecraft:slowness",duration:40,amplifier:1b}]}}')
    gen_boss(*I_, attacks=[(1, "lance", (1, 2, 3), 4), (2, "meteors", (1, 2, 3), 3), (3, "nova", (1, 2, 3), 3), (4, "rain", (2, 3), 3),
                           (5, "blazes", (2, 3), 2), (6, "inferno", (3,), 3)],
             tick_extra="""execute store result score #m5 moon.fv run scoreboard players get @s moon.ft
scoreboard players set #c40 moon.fv 40
scoreboard players operation #m5 moon.fv %= #c40 moon.fv
execute if score @s moon.fst matches 1 if score #m5 moon.fv matches 0 run function moon:boss/infernal/pose/spin
execute if score @s moon.fst matches 1 if score #m5 moon.fv matches 20 run function moon:boss/infernal/pose/rest
execute if score #m5 moon.fv matches 0 run particle minecraft:flame ~ ~3 ~ 1.5 2 1.5 0.02 30 force
execute if score #m5 moon.fv matches 0 run particle minecraft:lava ~ ~1 ~ 1 0.5 1 0 4 force""",
             die_extra=f"execute as {V} run function moon:boss/trophy/infernal",
             pre_try=offering("infernal", "ghast_tear", "a Ghast Tear"),
             reset_extra="function moon:boss/infernal/offer_refund\n")
    fn("boss/infernal/phase2", "scoreboard players set @s moon.fph 2\nplaysound minecraft:entity.blaze.death hostile @a[distance=..64] ~ ~ ~ 2 0.4\nfunction moon:boss/infernal/blazes_spawn")
    fn("boss/infernal/phase3", "scoreboard players set @s moon.fph 3\nplaysound minecraft:entity.ghast.scream hostile @a[distance=..64] ~ ~ ~ 2 0.5\nparticle minecraft:lava ~ ~2 ~ 3 2 3 0 80 force")
    fn("boss/infernal/a/lance", f"""
execute if score @s moon.ft matches 1 run function moon:boss/infernal/pose/cast
execute if score @s moon.ft matches 1 facing entity @p[tag=moon.fin] feet rotated ~ 0 run rotate @s ~ 0
execute if score @s moon.ft matches 1..14 run particle minecraft:flame ^ ^1 ^2 0.3 0.3 0.3 0.05 6 force
execute if score @s moon.ft matches 15 run playsound minecraft:entity.blaze.shoot hostile @a[distance=..48] ~ ~ ~ 2 0.5
""" + "\n".join(f"execute if score @s moon.ft matches 15..18 rotated as @s rotated ~ 0 positioned ^ ^-3.4 ^{k} run function moon:boss/hit/fire_8" for k in range(2, 27, 2)) + """
execute if score @s moon.ft matches 32.. run function moon:boss/infernal/end_attack
""")
    fn("boss/infernal/a/meteors", f"""
execute if score @s moon.ft matches 1 run function moon:boss/infernal/pose/cast
execute if score @s moon.ft matches 1 run playsound minecraft:entity.ghast.shoot hostile @a[distance=..48] ~ ~ ~ 2 0.5
execute if score @s moon.ft matches 1 run {rocks_all(R, "minecraft:magma_block")}
execute if score @s moon.ft matches 20 run {rocks_all(R, "minecraft:magma_block")}
execute if score @s moon.ft matches 40 if score @s moon.fph matches 3 run {rocks_all(R, "minecraft:magma_block")}
execute if score @s moon.ft matches 56.. run function moon:boss/infernal/end_attack
""")
    fn("boss/infernal/a/nova", f"""
execute if score @s moon.ft matches 1 run function moon:boss/infernal/pose/slam
execute if score @s moon.ft matches 1..14 run particle minecraft:flame ~ ~-2 ~ 0.5 0.5 0.5 0.1 10 force
execute if score @s moon.ft matches 15 run playsound minecraft:entity.generic.explode hostile @a[distance=..48] ~ ~ ~ 2 0.6
execute if score @s moon.ft matches 15 run particle minecraft:flame ~ ~-3 ~ 5 0.3 5 0.15 300 force
execute if score @s moon.ft matches 15 positioned ~ ~-4 ~ as @a[distance=..9,gamemode=!spectator] run {DMG(8)}
execute if score @s moon.ft matches 30.. run function moon:boss/infernal/end_attack
""")
    fn("boss/infernal/a/rain", f"""
execute if score @s moon.ft matches 1 run function moon:boss/infernal/pose/cast
execute if score @s moon.ft matches 6 as @a[tag=moon.fin,distance=..{2 * R + 12},limit=4,sort=random] at @s run {lava}
execute if score @s moon.ft matches 6 run playsound minecraft:block.lava.extinguish hostile @a[distance=..40] ~ ~ ~ 2 0.5
execute if score @s moon.ft matches 30.. run function moon:boss/infernal/end_attack
""")
    fn("boss/infernal/a/blazes", "execute if score @s moon.ft matches 1 run function moon:boss/infernal/blazes_spawn\nexecute if score @s moon.ft matches 16.. run function moon:boss/infernal/end_attack")
    fn("boss/infernal/blazes_spawn", f"""
playsound minecraft:entity.blaze.ambient hostile @a[distance=..48] ~ ~ ~ 2 0.6
execute positioned ^4 ^-2 ^2 run {minion_cmd("blaze")}
execute positioned ^-4 ^-2 ^2 run {minion_cmd("blaze")}
execute if score @s moon.fph matches 3 positioned ^ ^-3 ^-4 run {minion_cmd("magma_cube", ",Size:2")}
""")
    fn("boss/infernal/a/inferno", f"""
execute if score @s moon.ft matches 1 run playsound minecraft:item.firecharge.use hostile @a[distance=..48] ~ ~ ~ 2 0.5
execute if score @s moon.ft matches 1 positioned ~ ~-4 ~ run {ring()}
execute if score @s moon.ft matches 14 positioned ~ ~-4 ~ run {ring()}
execute if score @s moon.ft matches 28 positioned ~ ~-4 ~ run {ring()}
execute if score @s moon.ft matches 40.. run function moon:boss/infernal/end_attack
""")

    # ---------------- THE PRIMORDIAL WORLDBREAKER (final): needs the Heartwood Trophy, the Sovereign's Crown, the Colossus Heart and a Reaver Heart
    P = BY["primordial"]; R = P[4]; V = VALID(R)
    NEED = [("thornheart", ITEMQ("thornheart"), "Heartwood Trophy"), ("infernal", ITEMQ("infernal"), "Sovereign's Crown"),
            ("colossus", 'minecraft:debug_stick[minecraft:custom_data~{moon:{colossus_heart:1b}}]', "Colossus Heart"),
            ("reaver", 'minecraft:spawner[minecraft:custom_data~{moon:{reaver_heart:true}}]', "Reaver Heart")]
    fn("boss/primordial/need_ok", "\n".join(f"execute unless items entity @s container.* {q} run return 0" for k, q, n in NEED) + "\nreturn 1")
    fn("boss/primordial/need_no", 'title @s actionbar {text:"The rift needs: Heartwood Trophy, Sovereign\'s Crown, Colossus Heart and a Reaver Heart.",color:"light_purple"}\nplaysound minecraft:block.respawn_anchor.deplete master @s ~ ~ ~ 1 0.5\nreturn 0')
    fn("boss/primordial/need_take", "\n".join(f"clear @s {q} 1" for k, q, n in NEED) + "\nplaysound minecraft:block.end_portal.spawn hostile @a[distance=..64] ~ ~ ~ 1.5 0.6")
    gen_boss(*P, attacks=[(1, "hammer", (1, 2, 3), 4), (2, "rift", (1, 2, 3), 4), (3, "prism", (1, 2, 3), 3), (4, "strata", (2, 3), 3),
                          (5, "realms", (2, 3), 2), (6, "collapse", (3,), 3), (7, "void", (3,), 2)],
             tick_extra="""execute store result score #m5 moon.fv run scoreboard players get @s moon.ft
scoreboard players set #c40 moon.fv 40
scoreboard players operation #m5 moon.fv %= #c40 moon.fv
execute if score @s moon.fst matches 1 if score #m5 moon.fv matches 0 run function moon:boss/primordial/pose/spin
execute if score @s moon.fst matches 1 if score #m5 moon.fv matches 20 run function moon:boss/primordial/pose/rest""",
             die_extra=f"execute as {V} run function moon:boss/trophy/primordial\ntellraw @a [{{text:\"[World] \",color:\"gold\"}},{{text:\"The Primordial Worldbreaker has fallen. The realms are quiet again.\",color:\"white\"}}]",
             pre_try="execute unless function moon:boss/primordial/need_ok run return run function moon:boss/primordial/need_no\nfunction moon:boss/primordial/need_take\n",
             reset_extra="function moon:boss/primordial/refund\n", phase_hp=(70, 35))
    fn("boss/primordial/refund", f"execute at {MARK} run function moon:boss/primordial/refund_here")
    fn("boss/primordial/refund_here", "\n".join([
        f"summon minecraft:item ~ ~1.2 ~ {{Item:{{id:\"minecraft:command_block_minecart\",count:1}},Tags:[\"moon.wbr\"]}}\nitem replace entity @e[type=minecraft:item,tag=moon.wbr,limit=1,sort=nearest] contents with {trophy_item(k)} 1\ntag @e[type=minecraft:item,tag=moon.wbr] remove moon.wbr"
        for k in ("thornheart", "infernal")]) + "\nexecute as @p run function moon:boss/colossus/heart_give\nexecute as @p run function moon:boss/primordial/reaver_give")
    fn("boss/primordial/reaver_give", "loot give @s loot moon:mob/reaver_heart")
    jdump("moon/loot_table/mob/reaver_heart.json", {"type": "minecraft:chest", "pools": [{"rolls": 1, "entries": [{"type": "minecraft:loot_table", "value": "moon:mob/reaver"}]}]})
    fn("boss/primordial/phase2", "scoreboard players set @s moon.fph 2\nplaysound minecraft:entity.wither.ambient hostile @a[distance=..80] ~ ~ ~ 2 0.5\nfunction moon:boss/primordial/realms_spawn")
    fn("boss/primordial/phase3", "scoreboard players set @s moon.fph 3\nplaysound minecraft:entity.ender_dragon.growl hostile @a[distance=..80] ~ ~ ~ 2 0.4\nparticle minecraft:reverse_portal ~ ~8 ~ 4 4 4 0.2 300 force")
    fn("boss/primordial/a/hammer", f"""
execute if score @s moon.ft matches 1 run function moon:boss/primordial/pose/slam
execute if score @s moon.ft matches 1 facing entity @p[tag=moon.fin] feet rotated ~ 0 run rotate @s ~ 0
execute if score @s moon.ft matches 14 positioned ^ ^ ^4 run particle minecraft:explosion_emitter ~ ~0.5 ~ 2 0.2 2 0 3 force
execute if score @s moon.ft matches 14 run playsound minecraft:entity.generic.explode hostile @a[distance=..64] ~ ~ ~ 2 0.5
execute if score @s moon.ft matches 14 positioned ^ ^ ^4 as @a[distance=..8,gamemode=!spectator] run {DMG(12)}
execute if score @s moon.ft matches 14 positioned ^ ^ ^4 run {ring()}
execute if score @s moon.ft matches 34.. run function moon:boss/primordial/end_attack
""")
    fn("boss/primordial/a/rift", f"""
execute if score @s moon.ft matches 1 run function moon:boss/primordial/pose/sweep
execute if score @s moon.ft matches 1 facing entity @p[tag=moon.fin] feet rotated ~ 0 run rotate @s ~ 0
execute if score @s moon.ft matches 11 run playsound minecraft:entity.warden.attack_impact hostile @a[distance=..48] ~ ~ ~ 2 0.5
execute if score @s moon.ft matches 11 positioned ^ ^ ^4 run particle minecraft:sweep_attack ~ ~2 ~ 3.5 0.4 3.5 0 20 force
execute if score @s moon.ft matches 11 positioned ^ ^ ^4 as @a[distance=..6,gamemode=!spectator] run function moon:boss/primordial/hit_rift
execute if score @s moon.ft matches 26.. run function moon:boss/primordial/end_attack
""")
    fn("boss/primordial/hit_rift", f"{DMG(10)}\neffect give @s minecraft:wither 4 1 true")
    fn("boss/primordial/a/prism", f"""
execute if score @s moon.ft matches 1 run function moon:boss/primordial/pose/cast
execute if score @s moon.ft matches 1 run playsound minecraft:block.beacon.activate hostile @a[distance=..64] ~ ~ ~ 2 0.5
execute if score @s moon.ft matches 8..68 run rotate @s ~6 0
""" + "\n".join(f"execute if score @s moon.ft matches 8..68 rotated as @s rotated ~ 0 positioned ^ ^0.6 ^{k} run function moon:boss/hit/void_10" for k in range(3, 28, 2)) + """
execute if score @s moon.ft matches 74.. run function moon:boss/primordial/end_attack
""")
    fn("boss/primordial/a/strata", f"""
execute if score @s moon.ft matches 1 run function moon:boss/primordial/pose/cast
execute if score @s moon.ft matches 1 run {rocks_all(R, "minecraft:end_stone_bricks")}
execute if score @s moon.ft matches 18 run {spikes_all(R)}
execute if score @s moon.ft matches 30 run {rocks_all(R, "minecraft:nether_bricks")}
execute if score @s moon.ft matches 50.. run function moon:boss/primordial/end_attack
""")
    fn("boss/primordial/a/realms", "execute if score @s moon.ft matches 1 run function moon:boss/primordial/realms_spawn\nexecute if score @s moon.ft matches 16.. run function moon:boss/primordial/end_attack")
    fn("boss/primordial/realms_spawn", f"""
playsound minecraft:entity.evoker.prepare_summon hostile @a[distance=..64] ~ ~ ~ 2 0.5
execute positioned ^5 ^ ^2 run {minion_cmd("blaze")}
execute positioned ^-5 ^2 ^2 run {minion_cmd("vex")}
execute positioned ^ ^2 ^-5 run {minion_cmd("vex")}
execute positioned ^-5 ^ ^-3 run {minion_cmd("bogged")}
execute if score @s moon.fph matches 3 positioned ^5 ^ ^-3 run function moon:boss/m/phase_wraith
""")
    fn("boss/primordial/a/collapse", f"""
execute if score @s moon.ft matches 1 run function moon:boss/primordial/pose/slam
execute if score @s moon.ft matches 1 run {ring()}
execute if score @s moon.ft matches 1 run {rubble_all(R)}
execute if score @s moon.ft matches 16 run {ring()}
execute if score @s moon.ft matches 24 run {rubble_all(R)}
execute if score @s moon.ft matches 32 run {ring()}
execute if score @s moon.ft matches 52.. run function moon:boss/primordial/end_attack
""")
    fn("boss/primordial/a/void", f"""
execute if score @s moon.ft matches 1 run function moon:boss/primordial/pose/cast
execute if score @s moon.ft matches 1 run playsound minecraft:block.portal.trigger hostile @a[distance=..64] ~ ~ ~ 2 0.5
execute if score @s moon.ft matches 1..30 as @a[tag=moon.fin,distance=4..22] at @s facing entity {BASE} feet positioned ^ ^ ^0.3 run tp @s ~ ~ ~
execute if score @s moon.ft matches 1..30 run particle minecraft:reverse_portal ~ ~2 ~ 8 1 8 0.2 40 force
execute if score @s moon.ft matches 32 run particle minecraft:sonic_boom ~ ~2 ~ 2 1 2 0 6 force
execute if score @s moon.ft matches 32 run playsound minecraft:entity.warden.sonic_boom hostile @a[distance=..64] ~ ~ ~ 2 0.5
execute if score @s moon.ft matches 32 as @a[distance=..6,gamemode=!spectator] run {DMG(12)}
execute if score @s moon.ft matches 46.. run function moon:boss/primordial/end_attack
""")

    # Worldbreaker: the final reward (netherite greatsword)
    WORLDBREAKER = {"minecraft:item_name": {"text": "Worldbreaker", "color": "gold"}, "minecraft:rarity": "epic", "minecraft:enchantment_glint_override": True,
                    "minecraft:custom_data": {"moon": {"worldbreaker": True}}, "minecraft:unbreakable": {},
                    "minecraft:attribute_modifiers": [{"type": "minecraft:attack_damage", "id": "moon:wb_dmg", "amount": 15, "operation": "add_value", "slot": "mainhand"},
                                                      {"type": "minecraft:attack_speed", "id": "moon:wb_spd", "amount": -2.8, "operation": "add_value", "slot": "mainhand"},
                                                      {"type": "minecraft:entity_interaction_range", "id": "moon:wb_reach", "amount": 1.0, "operation": "add_value", "slot": "mainhand"}],
                    "minecraft:lore": [{"text": "Forged from the core of every realm.", "color": "gray", "italic": False}]}

    # ------------------------------------------------------------------ Lunar Core Shards and the Colossus Heart
    SH = {"harvester": ("Harvester Prime", "gold"), "grand_lunar": ("The Grand Lunar", "light_purple"),
          "monolith": ("Monolith Sentinel", "dark_gray"), "warden": ("Citadel Warden", "dark_purple")}
    def shard_item(s, n):
        col = SH[s][1]
        return (f'minecraft:command_block_minecart[minecraft:item_model="minecraft:echo_shard",minecraft:item_name={{text:"Lunar Core Shard",color:"{col}"}},'
                f'minecraft:rarity="epic",minecraft:enchantment_glint_override=true,minecraft:max_stack_size=16,minecraft:custom_data={{moon:{{core_shard:"{s}"}}}},'
                f'minecraft:lore=[{{text:"Torn from {n}",color:"gray",italic:false}},{{text:"Four different shards wake the Ancient Temple core",color:"dark_gray",italic:false}}]]')
    fn("boss/give_shard", """
$function moon:boss/give_shard_$(s)
""")
    for s, (n, col) in SH.items():
        fn(f"boss/give_shard_{s}", f"give @s {shard_item(s, n)} 1")
    SHQ = lambda s: f'minecraft:command_block_minecart[minecraft:custom_data~{{moon:{{core_shard:"{s}"}}}}]'
    fn("boss/colossus/shards_ok", "\n".join(
        [f"scoreboard players set #s_{s} moon.fv 0\nexecute as @a[distance=..12,gamemode=!spectator] if items entity @s container.* {SHQ(s)} run scoreboard players set #s_{s} moon.fv 1" for s in SH]
        + [f"execute unless score #s_{s} moon.fv matches 1 run return 0" for s in SH] + ["return 1"]))
    fn("boss/colossus/shards_no", """
title @s actionbar {text:"The core needs four Lunar Core Shards - one from each guardian.",color:"aqua"}
playsound minecraft:block.respawn_anchor.deplete master @s ~ ~ ~ 1 0.6
return 0
""")
    fn("boss/colossus/shards_take", "\n".join(
        f"scoreboard players set #need moon.fv 1\nexecute as @a[distance=..12,gamemode=!spectator,sort=nearest] if score #need moon.fv matches 1 if items entity @s container.* {SHQ(s)} run function moon:boss/colossus/take_{s}"
        for s in SH) + "\nplaysound minecraft:block.end_portal.spawn hostile @a[distance=..64] ~ ~ ~ 1 0.8\nparticle minecraft:end_rod ~ ~1 ~ 1 2 1 0.1 80 force")
    for s in SH:
        fn(f"boss/colossus/take_{s}", f"clear @s {SHQ(s)} 1\nscoreboard players set #need moon.fv 0")
    fn("boss/colossus/shards_refund", "execute at " + MARK + " run function moon:boss/colossus/shards_drop")
    fn("boss/colossus/shards_drop", "\n".join(f"summon minecraft:item ~ ~1.2 ~ {{Item:{{id:\"minecraft:command_block_minecart\",count:1}},Tags:[\"moon.fshard_{s}\"]}}\n"
                                               f"item replace entity @e[type=minecraft:item,tag=moon.fshard_{s},limit=1,sort=nearest] contents with {shard_item(s, n)} 1"
                                               for s, (n, c) in SH.items()))
    HEART = ('minecraft:debug_stick[minecraft:item_model="minecraft:heart_of_the_sea",minecraft:item_name={text:"Colossus Heart",color:"aqua"},minecraft:rarity="epic",'
             'minecraft:enchantment_glint_override=true,minecraft:max_stack_size=1,minecraft:custom_data={moon:{colossus_heart:1b}},'
             'minecraft:lore=[{text:"Still warm. Still pulsing.",color:"gray",italic:false},{text:"Fuel for a long-range rocket - Saturn awaits",color:"aqua",italic:false}]]')
    fn("boss/colossus/heart_give", f"give @s {HEART} 1")

    # ------------------------------------------------------------------ loot tables
    def E(item, w, lo=1, hi=1, comps=None):
        e = {"type": "minecraft:item", "name": f"minecraft:{item}", "weight": w}
        mods = []
        if hi > 1: mods.append({"type": "minecraft:set_count", "count": {"type": "minecraft:uniform", "min": lo, "max": hi}})
        if comps: mods.append({"type": "minecraft:set_components", "components": comps})
        if len(mods) == 1: e["modifier"] = mods[0]
        elif mods: e["modifier"] = {"type": "minecraft:sequence", "functions": mods}
        return e
    def MAT(key, w, lo=1, hi=1):
        base = {"raw_lunarite": "chain_command_block", "lunarite_scrap": "test_instance_block", "lunarite_ingot": "repeating_command_block",
                "he3": "command_block_minecart", "meteorite": "test_block"}[key]
        return E(base, w, lo, hi, COMPC.get(key)) if COMPC.get(key) else E("diamond", w, lo, hi)
    def BOOK(w): return {"type": "minecraft:item", "name": "minecraft:book", "weight": w, "modifier": {"type": "minecraft:enchant_randomly"}}
    def LT(bid, guaranteed, bonus, rolls=(3, 5)):
        jdump(f"moon/loot_table/boss/{bid}.json", {"type": "minecraft:chest", "pools":
              [{"rolls": 1, "entries": [g]} for g in guaranteed] +
              [{"rolls": {"type": "minecraft:uniform", "min": rolls[0], "max": rolls[1]}, "entries": bonus}]})
    LT("harvester", [MAT("lunarite_scrap", 1, 2, 4), E("diamond", 1, 3, 6)],
       [MAT("raw_lunarite", 10, 1, 3), MAT("he3", 8, 1, 2), MAT("meteorite", 10, 2, 5), E("netherite_scrap", 4), E("iron_block", 10, 2, 4), E("redstone_block", 8, 2, 4), BOOK(6)])
    LT("grand_lunar", [MAT("he3", 1, 2, 4), E("golden_apple", 1, 2, 3)],
       [E("enchanted_golden_apple", 2), E("emerald", 10, 4, 10), MAT("lunarite_scrap", 6, 1, 2), E("honey_block", 6, 2, 4), E("amethyst_shard", 8, 4, 10), BOOK(8), E("experience_bottle", 10, 4, 12)])
    LT("monolith", [MAT("lunarite_ingot", 1), MAT("he3", 1, 2, 3)],
       [E("echo_shard", 8, 2, 5), E("ender_pearl", 10, 4, 8), E("ender_eye", 6, 2, 4), E("crying_obsidian", 8, 4, 8), BOOK(8), E("experience_bottle", 10, 6, 14)])
    LT("warden", [MAT("lunarite_ingot", 1, 1, 2), E("totem_of_undying", 1)],
       [E("netherite_ingot", 3), E("diamond", 10, 3, 6), MAT("he3", 8, 1, 3), E("shulker_shell", 8, 2, 4), BOOK(10), E("experience_bottle", 10, 8, 16)])
    LT("colossus", [MAT("lunarite_ingot", 1, 3, 5), MAT("he3", 1, 6, 10), E("netherite_ingot", 1, 2, 2), E("enchanted_golden_apple", 1, 2, 2), E("totem_of_undying", 1)],
       [E("diamond_block", 6, 1, 3), MAT("meteorite", 8, 4, 8), BOOK(10), E("experience_bottle", 10, 16, 32), E("nether_star", 2)], rolls=(4, 6))

    LT("thornheart", [E("golden_apple", 1, 3, 5), E("emerald_block", 1, 2, 4)],
       [E("enchanted_golden_apple", 3), E("diamond", 10, 2, 5), E("totem_of_undying", 4), E("mossy_cobblestone", 6, 8, 16), E("experience_bottle", 10, 6, 14), BOOK(10)])
    LT("infernal", [E("netherite_scrap", 1, 2, 4), E("blaze_rod", 1, 6, 12)],
       [E("netherite_ingot", 3), E("ancient_debris", 6, 1, 3), E("gold_block", 10, 2, 5), E("magma_cream", 8, 4, 10), E("experience_bottle", 10, 8, 16), BOOK(10)])
    LT("primordial", [E("netherite_sword", 1, 1, 1, WORLDBREAKER), E("nether_star", 1, 2, 2), E("enchanted_golden_apple", 1, 3, 3), E("totem_of_undying", 1, 2, 2)],
       [E("netherite_ingot", 6, 1, 3), E("diamond_block", 8, 2, 4), E("elytra", 2), E("experience_bottle", 10, 24, 48), BOOK(10)], rolls=(5, 7))
    # ------------------------------------------------------------------ advancements (branch under moon:story/root)
    ADV = [("harvester", "story/root", "raw_iron_block", "Scrap Metal", "Defeat Harvester Prime in the Helium-3 Mine", "goal"),
           ("grand_lunar", "story/root", "honeycomb_block", "Long Live the King", "Defeat The Grand Lunar in the Selenite Hive", "goal"),
           ("monolith", "story/root", "obsidian", "Sunrise at Tycho", "Silence the Monolith Sentinel", "goal"),
           ("warden", "story/root", "purpur_block", "Breach the Citadel", "Defeat the Citadel Warden", "goal"),
           ("colossus", "boss/monolith", "heart_of_the_sea", "Heart of the Moon", "Defeat the Lunar Colossus", "challenge"),
           ("thornheart", "story/root", "moss_block", "Timber!", "Fell Thornheart, the Elder Root", "goal"),
           ("infernal", "story/root", "magma_block", "Dethroned", "Defeat the Infernal Sovereign", "goal"),
           ("primordial", "boss/colossus", "nether_star", "Worldbreaker", "Defeat the Primordial Worldbreaker", "challenge")]
    for bid, parent, icon, title, desc, frame in ADV:
        jdump(f"moon/advancement/boss/{bid}.json", {"parent": f"moon:{parent}", "criteria": {"c": {"trigger": "minecraft:impossible"}},
              "display": {"icon": {"id": f"minecraft:{icon}"}, "title": {"text": title}, "description": {"text": desc}, "frame": frame,
                          "show_toast": True, "announce_to_chat": True, "hidden": False}})

    fn("boss/poses_init", "\n".join(POSE_STORE))
    # tests
    fn("boss/test/shards", "\n".join(f"give @s {shard_item(s, n)} 1" for s, (n, c) in SH.items()))
    fn("boss/test/status", f"""
data remove storage moon:boss st
execute store result storage moon:boss st.bosses int 1 if entity @e[type=minecraft:ravager,tag=moon.fbase]
execute store result storage moon:boss st.arenas int 1 if entity @e[type=minecraft:marker,tag=moon.farena]
execute store result storage moon:boss st.parts int 1 if entity @e[type=minecraft:block_display,tag=moon.fp]
execute store result storage moon:boss st.fx int 1 if entity @e[tag=moon.ffx]
execute as @e[type=minecraft:ravager,tag=moon.fbase,limit=1,sort=nearest] store result storage moon:boss st.hp int 1 run scoreboard players get @s moon.fhp
execute as @e[type=minecraft:ravager,tag=moon.fbase,limit=1,sort=nearest] store result storage moon:boss st.max int 1 run scoreboard players get @s moon.fmax
execute as @e[type=minecraft:ravager,tag=moon.fbase,limit=1,sort=nearest] store result storage moon:boss st.state int 1 run scoreboard players get @s moon.fst
execute as @e[type=minecraft:ravager,tag=moon.fbase,limit=1,sort=nearest] store result storage moon:boss st.atk int 1 run scoreboard players get @s moon.fatk
data modify storage moon:boss st.defeated set from storage moon:boss defeated
""")
    fn("boss/test/despawn_all", """
execute as @e[type=minecraft:ravager,tag=moon.fbase] run function moon:boss/bar_rm
kill @e[type=minecraft:ravager,tag=moon.fbase]
kill @e[type=minecraft:block_display,tag=moon.fp]
kill @e[tag=moon.fpm]
kill @e[tag=moon.ffx]
kill @e[tag=moon.fmin]
scoreboard players set @e[type=minecraft:marker,tag=moon.farena] moon.fst 0
tag @a remove moon.fin
""")
    return RIGS

_stage_f()
