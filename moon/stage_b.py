# Stage B: story start (distress call -> crashed satellite -> Selene Outpost), colonists, Commander, quests.
# exec()'d by build_moon.py before the function files are written, so it shares fn/jdump/structure_nbt/OUT/... with it.
import math as _m, math

SAT_X, SAT_Z = 460, 140          # crashed relay satellite SELENE-7
OUT_X, OUT_Z = 900, 520          # Selene Outpost (centre of the command dome)
FLOOR_DROP = 1                   # design y=0 is the surface block; the site is flattened into a plaza (outpost_v2)
RADIO = '{text:"[Selene radio] ",color:"dark_aqua"}'

# ===================================================================================  helpers
def B(n, **pr): return ("minecraft:" + n, {k: str(v).lower() if isinstance(v, bool) else str(v) for k, v in pr.items()})
AIR = B("air")

def dome(blk, cx, cz, R, floor_mat, ground=FLOOR_DROP):
    """hemisphere shell (glass above ground, concrete below), ribbed; floor disc; air inside"""
    for x in range(-R, R + 1):
        for z in range(-R, R + 1):
            for y in range(0, R + 1):
                d = _m.sqrt(x * x + y * y + z * z)
                p = (cx + x, y, cz + z)
                if d <= R - 1:
                    blk[p] = AIR
                elif d <= R:
                    rib = x == 0 or z == 0 or abs(x) == abs(z) or y in (ground + 1, int(R * 0.72))
                    if y <= ground:
                        blk[p] = B("white_concrete")
                    else:
                        blk[p] = B("white_concrete") if rib else B("glass")
            fd = _m.hypot(x, z)
            if fd <= R:
                blk[(cx + x, 0, cz + z)] = floor_mat(x, z, fd)
                blk[(cx + x, -1, cz + z)] = B("polished_basalt")
                blk[(cx + x, -2, cz + z)] = B("smooth_basalt")

def tunnel(blk, x0, z0, x1, z1):
    """straight corridor along x or z: 3 wide inside, 4 high, solid walls/ceiling, lit every 4 blocks"""
    along_x = z0 == z1
    a0, a1 = (x0, x1) if along_x else (z0, z1)
    step = 1 if a1 >= a0 else -1
    for i, a in enumerate(range(a0, a1 + step, step)):
        for w in range(-2, 3):
            px, pz = (a, z0 + w) if along_x else (x0 + w, a)
            for y in range(-2, 6):
                p = (px, y, pz)
                if blk.get(p) == AIR: continue                   # never wall off a dome's inside
                if y < 0: blk[p] = B("smooth_basalt")
                elif y == 0: blk[p] = B("smooth_quartz") if abs(w) < 2 else B("white_concrete")
                elif y == 5: blk[p] = B("sea_lantern") if (w == 0 and i % 4 == 0) else B("light_gray_concrete")
                elif abs(w) == 2: blk[p] = B("white_concrete")
                else: blk[p] = AIR

def put(blk, x, y, z, b): blk[(x, y, z)] = b

# ===================================================================================  Selene Outpost
def outpost_blocks():
    blk = {}
    ring = lambda x, z, d: B("light_gray_concrete") if int(d) % 4 == 0 else B("smooth_quartz")
    stripes = lambda x, z, d: B("yellow_concrete") if (x + z) % 6 in (0, 1, 2) and int(d) % 7 == 3 else B("gray_concrete")
    tiles = lambda x, z, d: B("white_concrete") if (x // 2 + z // 2) % 2 else B("light_gray_concrete")
    soil = lambda x, z, d: B("smooth_quartz")
    # five domes: command (centre), hydroponics N, trade E, habitat S, hangar W
    D = {"cmd": (0, 0, 14), "hyd": (0, -30, 10), "trd": (30, 0, 10), "hab": (0, 30, 10), "hng": (-31, 0, 11)}
    dome(blk, 0, 0, 14, ring)
    dome(blk, 0, -30, 10, soil)
    dome(blk, 30, 0, 10, tiles)
    dome(blk, 0, 30, 10, tiles)
    dome(blk, -31, 0, 11, stripes)
    tunnel(blk, 0, -13, 0, -21); tunnel(blk, 13, 0, 21, 0); tunnel(blk, 0, 13, 0, 21); tunnel(blk, -13, 0, -21, 0)
    # ---- command dome: holo-table, consoles, radio mast
    for x in range(-2, 3):
        for z in range(-2, 3):
            put(blk, x, 1, z, B("polished_blackstone") if max(abs(x), abs(z)) == 2 else B("lodestone"))
    for (x, z) in [(-2, -2), (2, -2), (-2, 2), (2, 2)]: put(blk, x, 2, z, B("end_rod"))
    put(blk, 0, 2, 0, B("beacon"))
    for i, a in enumerate(range(0, 360, 30)):
        x, z = round(9 * _m.cos(_m.radians(a))), round(9 * _m.sin(_m.radians(a)))
        put(blk, x, 1, z, B("polished_blackstone_slab", type="bottom"))
        put(blk, x, 2, z, B("daylight_detector") if i % 2 else B("target"))
    for y in range(1, 6): put(blk, 0, y + 9, 13 - y // 3, AIR)
    for y in range(13, 22): put(blk, 0, y, 0, B("iron_bars") if y < 20 else B("lightning_rod"))
    put(blk, 0, 14, 0, B("white_concrete"))
    # ---- hydroponics: crop rows under the dome, grow lights
    for x in range(-7, 8):
        for z in range(-37, -22):
            if _m.hypot(x, z + 30) > 8.5: continue
            if x % 3 == 0:
                put(blk, x, 0, z, B("smooth_quartz"))
            else:
                put(blk, x, 0, z, B("farmland", moisture=7))
                crop = ["wheat", "carrots", "potatoes", "beetroots"][(x + 8) % 4]
                put(blk, x, 1, z, B(crop, age=3 if crop == "beetroots" else 7))
    for z in (-34, -26): put(blk, 0, 6, z, B("ochre_froglight")); put(blk, 0, 7, z, B("iron_chain", axis="y"))
    for (x, z) in [(-6, -30), (6, -30)]: put(blk, x, 1, z, B("composter", level=3))
    # ---- trading hall: work stalls around the edge
    stalls = ["barrel", "smithing_table", "blast_furnace", "cartography_table", "brewing_stand", "fletching_table", "stonecutter", "loom"]
    for i, s in enumerate(stalls):
        a = _m.radians(i * 45)
        x, z = 30 + round(7 * _m.cos(a)), round(7 * _m.sin(a))
        put(blk, x, 1, z, B(s, facing="west") if s in ("blast_furnace", "stonecutter", "loom", "barrel") and s != "barrel" else B(s))
    put(blk, 30, 1, 0, B("sea_lantern"))
    # ---- habitat: beds around the wall, kitchen, med bay
    for i in range(6):
        a = _m.radians(30 + i * 24)
        x, z = round(7 * _m.cos(a)), 30 + round(7 * _m.sin(a))
        put(blk, x, 1, z, B("white_bed", part="head", facing="south"))
        put(blk, x, 1, z - 1, B("white_bed", part="foot", facing="south"))
    put(blk, -6, 1, 27, B("smoker", facing="east")); put(blk, -6, 1, 28, B("crafting_table")); put(blk, -6, 1, 29, B("cauldron"))
    put(blk, 6, 1, 26, B("brewing_stand")); put(blk, 5, 1, 26, B("white_concrete")); put(blk, 0, 1, 30, B("bookshelf"))
    # ---- hangar: crates, workbench, landing pad mark
    for (x, z) in [(-36, -5), (-36, 5), (-35, -6), (-35, 6)]: put(blk, x, 1, z, B("barrel"))
    put(blk, -26, 1, -6, B("anvil", facing="north")); put(blk, -26, 1, 6, B("crafting_table"))
    for x in range(-34, -27):
        for z in range(-3, 4): put(blk, x, 0, z, B("black_concrete") if (x + z) % 2 else B("yellow_concrete"))
    # ---- airlock: corridor west out of the hangar, stairs up to a surface hut with two iron doors
    tunnel(blk, -42, 0, -50, 0)
    for i in range(FLOOR_DROP + 1):
        x = -51 - i
        for z in range(-2, 3):
            for y in range(-1, i + 7):
                p = (x, y, z)
                if abs(z) == 2 or y == i + 6: blk[p] = B("white_concrete")
                elif y < i: blk[p] = B("smooth_basalt")
                elif y == i: blk[p] = B("quartz_stairs", facing="west", half="bottom") if i < FLOOR_DROP else B("smooth_quartz")
                else: blk[p] = AIR
    hx = -51 - FLOOR_DROP - 1
    for dx in range(0, 4):
        for z in range(-2, 3):
            for y in range(FLOOR_DROP - 1, FLOOR_DROP + 6):
                p = (hx - dx, y, z)
                wall = dx == 3 or abs(z) == 2 or y in (FLOOR_DROP - 1, FLOOR_DROP + 5)
                blk[p] = (B("white_concrete") if y != FLOOR_DROP - 1 else B("smooth_quartz")) if wall else AIR
    for d, x in ((0, hx - 3), (1, hx + 1)):
        blk[(x, FLOOR_DROP, 0)] = B("iron_door", facing="west", half="lower", hinge="left", open="false", powered="false")
        blk[(x, FLOOR_DROP + 1, 0)] = B("iron_door", facing="west", half="upper", hinge="left", open="false", powered="false")
    blk[(hx - 3, FLOOR_DROP + 1, 1)] = B("white_concrete"); blk[(hx - 4, FLOOR_DROP + 1, 1)] = B("polished_blackstone_button", face="wall", facing="west")
    blk[(hx - 2, FLOOR_DROP + 1, 1)] = B("polished_blackstone_button", face="wall", facing="east")
    blk[(hx, FLOOR_DROP + 1, 1)] = B("polished_blackstone_button", face="wall", facing="west")
    blk[(hx + 2, FLOOR_DROP + 1, 1)] = B("polished_blackstone_button", face="wall", facing="east")
    # guide lights outside the airlock: two tall lit pillars
    for z in (-4, 4):
        for y in range(FLOOR_DROP - 2, FLOOR_DROP + 7): blk[(hx - 4, y, z)] = B("white_concrete") if y < FLOOR_DROP + 6 else B("sea_lantern")
        blk[(hx - 4, FLOOR_DROP + 7, z)] = B("end_rod")
    # solar farm north-east (raised panels)
    for x in range(14, 27, 3):
        for z in range(-26, -13, 2):
            for y in range(FLOOR_DROP - 1, FLOOR_DROP + 2): blk[(x, y, z)] = B("iron_bars")
            blk[(x, FLOOR_DROP + 2, z)] = B("daylight_detector")
            blk[(x + 1, FLOOR_DROP + 2, z)] = B("daylight_detector")
    return blk, hx

import importlib.util as _iu
_sp = _iu.spec_from_file_location('outpost_v2', os.path.join(os.path.dirname(os.path.abspath(__file__)) if '__file__' in globals() else 'moon', 'outpost_v2.py'))
_ov = _iu.module_from_spec(_sp); _sp.loader.exec_module(_ov)
OUTPOST = _ov.build()
mn = tuple(min(p[i] for p in OUTPOST) for i in range(3))
open(os.path.join(OUT, "data/moon/structure/selene_outpost.nbt"), "wb").write(structure_nbt(OUTPOST))
# design (x,y,z) -> relative to the surface point above the command-dome centre: (x, y - FLOOR_DROP, z)
def rel(x, y, z): return f"~{x} ~{y - FLOOR_DROP} ~{z}"
PLACE = f"place template moon:selene_outpost ~{mn[0]} ~{mn[1] - FLOOR_DROP} ~{mn[2]}"

# ===================================================================================  crashed satellite SELENE-7
def satellite_blocks():
    blk = {}
    # impact gouge
    for x in range(-9, 10):
        for z in range(-5, 6):
            dd = (x / 9) ** 2 + (z / 5) ** 2
            if dd <= 1:
                depth = int(3 * (1 - dd)) + 1
                for y in range(-depth, 3): blk[(x, y, z)] = AIR
                blk[(x, -depth - 1, z)] = B("gray_concrete_powder") if (x + z) % 3 else B("basalt", axis="y")
    # body (tilted cylinder of iron/blackstone), solar wings, dish
    for i in range(-4, 5):
        y = -2 + (i + 4) // 3
        for (a, b) in [(0, 0), (0, 1), (1, 0), (1, 1), (0, -1), (-1, 0)]:
            blk[(i, y + a, b)] = B("iron_block") if (i + a + b) % 3 else B("polished_blackstone")
    for z in range(2, 8):
        for i in (-2, -1, 0, 1):
            blk[(i, -1 + (z > 5), z)] = B("daylight_detector")
    for z in range(-8, -2):
        for i in (-1, 0, 1, 2):
            if (i + z) % 4: blk[(i, -2, z)] = B("daylight_detector", inverted=True)
    blk[(5, 0, 0)] = B("lightning_rod", facing="east"); blk[(6, 1, 0)] = B("iron_bars"); blk[(-5, -1, 0)] = B("iron_chain", axis="x")
    for (x, z) in [(3, 2), (-3, -2), (2, -3), (-6, 1)]: blk[(x, -1, z)] = B("iron_trapdoor", facing="north", half="bottom", open="false")
    blk[(0, -1, 0)] = B("crying_obsidian")      # the core the player walks up to
    return blk

SAT = satellite_blocks()
smn = tuple(min(p[i] for p in SAT) for i in range(3))
open(os.path.join(OUT, "data/moon/structure/selene7_wreck.nbt"), "wb").write(structure_nbt(SAT))
SAT_PLACE = f"place template moon:selene7_wreck ~{smn[0]} ~{smn[1]} ~{smn[2]}"

# ===================================================================================  items
TRACK_SAT = ('minecraft:compass[minecraft:item_name={text:"Distress Signal Tracker",color:"dark_aqua"},'
             f'minecraft:lodestone_tracker={{target:{{pos:[I;{SAT_X},90,{SAT_Z}],dimension:"moon:moon"}},tracked:false}},'
             'minecraft:lore=[{text:"Points to the SELENE-7 signal",color:"gray",italic:false}]]')
TRACK_OUT = ('minecraft:compass[minecraft:item_name={text:"Selene Outpost Beacon",color:"aqua"},'
             f'minecraft:lodestone_tracker={{target:{{pos:[I;{OUT_X - 64},90,{OUT_Z}],dimension:"moon:moon"}},tracked:false}},'
             'minecraft:lore=[{text:"Points to the Outpost airlock",color:"gray",italic:false}]]')
SIGLOG = ('minecraft:paper[minecraft:item_name={text:"SELENE-7 Signal Log",color:"gold"},minecraft:rarity="rare",'
          'minecraft:custom_data={moon:{siglog:1b}},minecraft:enchantment_glint_override=true,'
          'minecraft:lore=[{text:"Recovered from the wreck. Deliver to Selene Outpost.",color:"gray",italic:false}]]')
BOOK = ('minecraft:written_book[minecraft:written_book_content={title:"SELENE-7 Log",author:"SELENE-7",pages:['
        '"SELENE-7 RELAY\\nAUTO-LOG\\n\\nDay 412: Helium-3 traffic from the North Mine stopped. Harvesters not answering.",'
        '"Day 413: Seismic spike under the mine. Not a moonquake. Rhythmic. Like something breathing.",'
        '"Day 414: Strong signal from a crater to the far side. Not ours. Pattern repeats at every lunar sunrise.",'
        '"Day 415: Orbit decaying. Impact imminent. Relay to SELENE OUTPOST: '
        f'{OUT_X} / {OUT_Z}. Do not go to the mine alone."]}}]')
INSIGNIA = ('minecraft:nether_star[minecraft:item_name={text:"Selene Insignia",color:"aqua"},minecraft:rarity="epic",'
            'minecraft:custom_data={moon:{insignia:1b}},minecraft:lore=[{text:"Colonist of Selene Outpost",color:"gray",italic:false}]]')

# ===================================================================================  NPCs
def offers(rows):
    out = []
    for buy, buyb, sell in rows:
        r = f"{{buy:{buy},sell:{sell},maxUses:2147483647,rewardExp:0b,xp:0,priceMultiplier:0f"
        if buyb: r += f",buyB:{buyb}"
        out.append(r + "}")
    return "{Recipes:[" + ",".join(out) + "]}"
def I(item, n=1, comp=None): return f'{{id:"minecraft:{item}",count:{n}' + (f",components:{comp}" if comp else "") + "}"
# same components as the crafted canister (so they stack)
CAN_C = '{"minecraft:item_model":"minecraft:glass_bottle","minecraft:max_stack_size":16,"minecraft:item_name":{text:"Oxygen Canister",color:"aqua"},"minecraft:custom_data":{moon:{o2:1b}},"minecraft:lore":[{text:"+5 minutes of oxygen",color:"gray",italic:false}]}'
TRADERS = [
    ("Quartermaster Okafor", "armorer", (5, 1, -5), [
        (I("gold_ingot", 3), None, I("command_block", 2, CAN_C)),
        (I("gold_ingot", 10), None, I("command_block", 8, CAN_C)),
        (I("gold_ingot", 6), I("iron_ingot", 4), I("phantom_membrane", 2)),
    ]),
    ("Botanist Ines", "farmer", (-5, 1, -5), [
        (I("gold_ingot", 1), None, I("bread", 6)),
        (I("gold_ingot", 2), None, I("baked_potato", 12)),
        (I("gold_ingot", 4), None, I("golden_carrot", 6)),
        (I("bone_meal", 16), None, I("gold_ingot", 1)),
    ]),
    ("Engineer Haruto", "toolsmith", (5, 1, 5), [
        (I("gold_ingot", 4), None, I("blaze_rod", 8)),
        (I("gold_ingot", 3), None, I("fire_charge", 8)),
        (I("gold_ingot", 8), None, I("diamond_pickaxe")),
    ]),
    ("Geologist Mara", "cartographer", (-5, 1, 5), [
        (I("raw_copper", 12), None, I("gold_ingot", 1)),
        (I("diamond", 1), None, I("gold_ingot", 6)),
        (I("amethyst_shard", 8), None, I("gold_ingot", 1)),
        (I("gold_ingot", 2), None, I("spyglass")),
    ]),
    ("Medic Sato", "cleric", (0, 1, 7), [
        (I("gold_ingot", 3), None, I("potion", 1, '{"minecraft:potion_contents":{potion:"minecraft:strong_healing"}}')),
        (I("gold_ingot", 5), None, I("potion", 1, '{"minecraft:potion_contents":{potion:"minecraft:long_fire_resistance"}}')),
        (I("gold_ingot", 2), None, I("golden_apple", 1)),
    ]),
]
# trader positions are around the trade dome centre (30,0); the medic stands in the habitat dome
def npc_pos(name, p):
    if name.startswith("Medic"): return (-5, 1, 37)
    k = [t[0] for t in TRADERS].index(name)
    a = math.radians(k * 60 + 30)
    return (34 + round(4.5 * math.cos(a)), 1, round(4.5 * math.sin(a)))
summons = []
for name, prof, p, rows in TRADERS:
    x, y, z = npc_pos(name, p)
    summons.append(f'summon minecraft:villager {rel(x, y, z)} {{Tags:["moon.npc","moon.colonist"],CustomName:{{text:"{name}",color:"aqua"}},'
                   f'CustomNameVisible:1b,PersistenceRequired:1b,Invulnerable:1b,VillagerData:{{profession:"minecraft:{prof}",level:5,type:"minecraft:snow"}},'
                   f'Offers:{offers(rows)}}}')
# the Commander: stands still at the holo-table; an interaction box on top catches the right-click
summons.append(f'summon minecraft:villager {rel(0, 1, 5)} {{Tags:["moon.npc","moon.cmdr_v"],CustomName:{{text:"Commander Vega",color:"gold",bold:true}},'
               'CustomNameVisible:1b,PersistenceRequired:1b,Invulnerable:1b,NoAI:1b,Silent:1b,Rotation:[180f,0f],VillagerData:{profession:"minecraft:nitwit",level:1,type:"minecraft:snow"}}')
summons.append(f'summon minecraft:interaction {rel(0, 1, 5)} {{Tags:["moon.npc","moon.cmdr"],width:1.0f,height:2.0f,response:1b}}')
summons.append(f'summon minecraft:marker {rel(0, 3, 0)} {{Tags:["moon.outpost"]}}')

# ===================================================================================  placement (first player within ~200 blocks)
fn("outpost/check", f"""
# once a second (global): place the Outpost / satellite the first time a player comes near
execute unless score #outpost moon matches 1.. in moon:moon positioned {OUT_X} 100 {OUT_Z} if entity @a[distance=..230] run function moon:outpost/prepare
execute unless score #sat moon matches 1.. in moon:moon positioned {SAT_X} 100 {SAT_Z} if entity @a[distance=..200] run function moon:sat/prepare
execute if score #outpost moon matches 2 in moon:moon positioned {OUT_X} 100 {OUT_Z} if entity @a[distance=..90] as @e[type=minecraft:marker,tag=moon.outpost,distance=..90,limit=1] at @s run function moon:outpost/screens
""")
fn("outpost/prepare", f"""
scoreboard players set #outpost moon 1
execute in moon:moon run forceload add {OUT_X + mn[0]} {OUT_Z + mn[2]} {OUT_X + max(p[0] for p in OUTPOST)} {OUT_Z + max(p[2] for p in OUTPOST)}
schedule function moon:outpost/place 3s
""")
fn("outpost/place", f"""
execute in moon:moon positioned {OUT_X} 0 {OUT_Z} positioned over world_surface run function moon:outpost/place_here
execute in moon:moon run forceload remove {OUT_X + mn[0]} {OUT_Z + mn[2]} {OUT_X + max(p[0] for p in OUTPOST)} {OUT_Z + max(p[2] for p in OUTPOST)}
scoreboard players set #outpost moon 2
""")
fn("sat/prepare", f"""
scoreboard players set #sat moon 1
execute in moon:moon run forceload add {SAT_X - 16} {SAT_Z - 16} {SAT_X + 16} {SAT_Z + 16}
schedule function moon:sat/place 3s
""")
fn("sat/place", f"""
execute in moon:moon positioned {SAT_X} 0 {SAT_Z} positioned over world_surface run function moon:sat/place_here
execute in moon:moon run forceload remove {SAT_X - 16} {SAT_Z - 16} {SAT_X + 16} {SAT_Z + 16}
scoreboard players set #sat moon 2
""")
fn("sat/place_here", f"""
{SAT_PLACE}
kill @e[type=minecraft:marker,tag=moon.sat,distance=..30]
summon minecraft:marker ~ ~-1 ~ {{Tags:["moon.sat"]}}
function moon:sat/loot
""")

# ===================================================================================  inside the Outpost: pressurised
fn("outpost/inside", """
# as a player: 1 = inside the Outpost's sealed domes/corridors (near the centre and under a roof)
execute unless entity @e[type=minecraft:marker,tag=moon.outpost,distance=..62] run return 0
execute if function moon:exposed run return 0
return 1
""")
fn("outpost/breathe", """
scoreboard players add @s moon.o2 10
execute if items entity @s armor.head minecraft:structure_block[minecraft:custom_data~{moon:{helmet:1b}}] unless items entity @s armor.head *[minecraft:custom_data~{moon:{lhelm:1b}}] if score @s moon.o2 matches 301.. run scoreboard players set @s moon.o2 300
execute if score @s moon.o2 matches 601.. run scoreboard players set @s moon.o2 600
execute unless items entity @s armor.head minecraft:structure_block[minecraft:custom_data~{moon:{helmet:1b}}] if score @s moon.o2 matches 16.. run scoreboard players set @s moon.o2 15
title @s actionbar [{text:"SELENE OUTPOST ",color:"aqua",bold:true},{text:"pressurised - air refilling  ",color:"gray"},{score:{name:"@s",objective:"moon.o2"},color:"white"},{text:"s",color:"gray"}]
""")

# ===================================================================================  story (per player, once a second while on the Moon)
fn("story/tick", f"""
execute if score @s moon.story matches 0 run scoreboard players add @s moon.st 1
execute if score @s moon.story matches 0 if score @s moon.st matches 45.. run function moon:story/distress
execute if score @s moon.story matches 1 if entity @e[type=minecraft:marker,tag=moon.sat,distance=..7] run function moon:story/found_sat
execute if score @s moon.story matches 1..2 if entity @e[type=minecraft:marker,tag=moon.outpost,distance=..70] run function moon:story/reach_outpost
execute if score @s moon.story matches 1 if score #sat moon matches 2 at @e[type=minecraft:marker,tag=moon.sat,distance=..40] run particle minecraft:electric_spark ~ ~1.5 ~ 1.5 0.8 1.5 0.1 12
""")
fn("story/distress", f"""
scoreboard players set @s moon.story 1
advancement grant @s only moon:story/distress
playsound minecraft:block.note_block.bit master @s ~ ~ ~ 1 0.5
playsound minecraft:block.beacon.ambient master @s ~ ~ ~ 1 2
tellraw @s [{RADIO},{{text:"...kssh... this is relay SELENE-7... orbit decaying... going down near ",color:"gray",italic:true}},{{text:"X {SAT_X}  Z {SAT_Z}",color:"yellow",bold:true}},{{text:" ...the mine... don't... kssshh",color:"gray",italic:true}}]
give @s {TRACK_SAT}
tellraw @s {{text:"(You picked up the signal: a Distress Signal Tracker compass points to it.)",color:"dark_gray"}}
""")
fn("story/found_sat", f"""
scoreboard players set @s moon.story 2
advancement grant @s only moon:story/satellite
playsound minecraft:block.respawn_anchor.deplete master @s ~ ~ ~ 1 1.4
give @s {SIGLOG}
give @s {BOOK}
give @s {TRACK_OUT}
title @s times 10 60 20
title @s subtitle {{text:"Its last log points to Selene Outpost",color:"gray"}}
title @s title {{text:"SELENE-7",color:"gold",bold:true}}
tellraw @s [{RADIO},{{text:"Signal log recovered. Selene Outpost is at ",color:"gray"}},{{text:"X {OUT_X}  Z {OUT_Z}",color:"yellow",bold:true}},{{text:". Enter through the airlock on its west side.",color:"gray"}}]
""")
fn("story/reach_outpost", f"""
scoreboard players set @s moon.story 3
advancement grant @s only moon:story/outpost
title @s times 10 70 20
title @s subtitle {{text:"Five domes. Forty people. One way home.",color:"gray",italic:true}}
title @s title {{text:"SELENE OUTPOST",color:"aqua",bold:true}}
tellraw @s [{RADIO},{{text:"Welcome, traveller. Airlock is on the west side. Inside the domes the air is free. Commander Vega is in the central dome.",color:"aqua"}}]
""")

# ===================================================================================  Commander Vega: right-click -> dialog -> /trigger moon.talk
jdump("moon/advancement/npc_click.json", {"criteria": {"c": {"trigger": "minecraft:player_interacted_with_entity", "conditions": {
    "entity": {"type": "minecraft:entity_properties", "entity": "this", "predicate": {"minecraft:entity_type": "minecraft:interaction"}}}}},
    "rewards": {"function": "moon:npc/click"}})
fn("npc/click", """
advancement revoke @s only moon:npc_click
execute as @e[type=minecraft:interaction,tag=moon.cmdr,distance=..8] if data entity @s interaction run function moon:npc/cmdr_clicked
""")
fn("npc/cmdr_clicked", """
data remove entity @s interaction
execute on target run function moon:npc/cmdr_open
""")
fn("npc/cmdr_open", """
scoreboard players enable @s moon.talk
execute unless score @s moon.story matches 4.. run function moon:npc/cmdr_first
execute if score @s moon.story matches 4.. run dialog show @s moon:cmdr_hub
""")
fn("npc/cmdr_first", """
scoreboard players set @s moon.story 4
advancement grant @s only moon:story/commander
dialog show @s moon:cmdr_intro
""")
def mdialog(name, title, lines, actions):
    jdump(f"moon/dialog/{name}.json", {"type": "minecraft:multi_action", "title": title, "can_close_with_escape": True, "columns": 1,
          "body": [{"type": "minecraft:plain_message", "width": 320, "contents": l} for l in lines],
          "actions": [{"label": lab, "width": 260, "action": {"type": "minecraft:run_command", "command": f"/trigger moon.talk set {v}"}} for lab, v in actions]})
CMD = {"text": "COMMANDER VEGA", "color": "gold", "bold": True}
mdialog("cmdr_intro", CMD, [
    {"text": "\"You came in on that rocket? Then you're either brave or lost. Out here those look the same.\"", "color": "white"},
    {"text": "\"Selene Outpost: forty of us, five domes, half underground. The Sun cooks the surface to 127 degrees, night freezes it to minus 173. Under a roof you live.\"", "color": "gray"},
    {"text": "\"Three weeks ago the Helium-3 harvesters at the North Mine went dark. Then our relay satellite fell out of the sky. Then the signals started.\"", "color": "gray"},
    {"text": "\"I could use someone who isn't on my payroll.\"", "color": "yellow"}],
    [({"text": "What do you need?", "color": "green"}, 9), ({"text": "Tell me about this place", "color": "aqua"}, 4)])
mdialog("cmdr_hub", CMD, [
    {"text": "\"What have you got for me?\"", "color": "white"},
    {"text": "Missions: deliver the SELENE-7 Signal Log  -  bring 32 Packed Ice from Earth (our water)  -  show me a full Spacesuit.", "color": "gray"}],
    [({"text": "Hand over the Signal Log", "color": "gold"}, 1), ({"text": "Deliver 32 Packed Ice", "color": "aqua"}, 2),
     ({"text": "Show my Spacesuit", "color": "white"}, 3), ({"text": "Any news?", "color": "yellow"}, 5), ({"text": "Tell me about this place", "color": "gray"}, 4)])
mdialog("cmdr_lore", CMD, [
    {"text": "\"The domes keep the air in and the radiation out. Glass up top, regolith all around: underground, it's a steady 17 degrees.\"", "color": "gray"},
    {"text": "\"Okafor sells air. Ines grows food in Hydroponics. Haruto fuels rockets. Mara buys what you dig up. Sato patches you up. Gold is money here: the Moon is full of it.\"", "color": "gray"},
    {"text": "\"Beds in the Habitat dome will hold your spawn. And when the radio says SOLAR FLARE, get under a roof. Suits won't save you.\"", "color": "yellow"}],
    [({"text": "Back", "color": "green"}, 9)])
mdialog("cmdr_news", CMD, [
    {"text": "\"The North Mine is still silent. The miners we sent never came back.\"", "color": "gray"},
    {"text": "\"And that signal SELENE-7 logged? It pulses every lunar sunrise, from a crater on the far side. Something old is out there.\"", "color": "gray"},
    {"text": "\"When we're ready to go after either, you'll hear it on the radio first.\"", "color": "yellow"}],
    [({"text": "Back", "color": "green"}, 9)])
SUIT = "*[minecraft:custom_data~{moon:{suit:1b}}]"
fn("npc/talk", f"""
# trigger moon.talk: 1 log, 2 ice, 3 suit, 4 lore, 5 news, 9 hub
execute if score @s moon.talk matches 1 run function moon:npc/q_log
execute if score @s moon.talk matches 2 run function moon:npc/q_ice
execute if score @s moon.talk matches 3 run function moon:npc/q_suit
execute if score @s moon.talk matches 4 run dialog show @s moon:cmdr_lore
execute if score @s moon.talk matches 5 run dialog show @s moon:cmdr_news
execute if score @s moon.talk matches 9 run dialog show @s moon:cmdr_hub
scoreboard players set @s moon.talk 0
scoreboard players enable @s moon.talk
""")
V = '{text:"[Commander Vega] ",color:"gold"}'
fn("npc/q_log", f"""
execute unless entity @e[type=minecraft:villager,tag=moon.cmdr_v,distance=..8] run return run tellraw @s {{text:"Talk to Commander Vega in person.",color:"gray"}}
execute if score @s moon.q1 matches 1 run return run tellraw @s [{V},{{text:"\\"You already brought it. I've read it ten times.\\"",color:"gray"}}]
execute unless items entity @s container.* minecraft:paper[minecraft:custom_data~{{moon:{{siglog:1b}}}}] run return run tellraw @s [{V},{{text:"\\"No log on you. SELENE-7 went down at X {SAT_X}, Z {SAT_Z}.\\"",color:"gray"}}]
clear @s minecraft:paper[minecraft:custom_data~{{moon:{{siglog:1b}}}}] 1
scoreboard players set @s moon.q1 1
advancement grant @s only moon:story/q_log
give @s {CANISTER} 8
give @s minecraft:gold_ingot 16
playsound minecraft:entity.player.levelup master @s ~ ~ ~ 0.6 1.2
tellraw @s [{V},{{text:"\\"'Rhythmic. Like something breathing.' ...Under my mine. Thank you. Take these: 8 canisters and some gold.\\"",color:"white"}}]
""")
fn("npc/q_ice", f"""
execute unless entity @e[type=minecraft:villager,tag=moon.cmdr_v,distance=..8] run return run tellraw @s {{text:"Talk to Commander Vega in person.",color:"gray"}}
execute if score @s moon.q2 matches 1 run return run tellraw @s [{V},{{text:"\\"The ice you brought is keeping Hydroponics alive. Thank you.\\"",color:"gray"}}]
execute store result score #ice moon run clear @s minecraft:packed_ice 0
execute if score #ice moon matches ..31 run return run tellraw @s [{V},{{text:"\\"We melt ice for water and oxygen. I need 32 Packed Ice from Earth; you have ",color:"gray"}},{{score:{{name:"#ice",objective:"moon"}},color:"yellow"}},{{text:".\\"",color:"gray"}}]
clear @s minecraft:packed_ice 32
scoreboard players set @s moon.q2 1
advancement grant @s only moon:story/q_ice
give @s minecraft:diamond 4
give @s minecraft:gold_ingot 32
playsound minecraft:entity.player.levelup master @s ~ ~ ~ 0.6 1.2
tellraw @s [{V},{{text:"\\"Ice! Real water for a month. Here: diamonds and gold. You've earned them.\\"",color:"white"}}]
""")
fn("npc/q_suit", f"""
execute unless entity @e[type=minecraft:villager,tag=moon.cmdr_v,distance=..8] run return run tellraw @s {{text:"Talk to Commander Vega in person.",color:"gray"}}
execute if score @s moon.q3 matches 1 run return run tellraw @s [{V},{{text:"\\"Looking sharp, colonist.\\"",color:"gray"}}]
execute unless items entity @s armor.head minecraft:structure_block[minecraft:custom_data~{{moon:{{helmet:1b}}}}] run return run function moon:npc/q_suit_no
execute unless items entity @s armor.chest {SUIT} run return run function moon:npc/q_suit_no
execute unless items entity @s armor.legs {SUIT} run return run function moon:npc/q_suit_no
execute unless items entity @s armor.feet {SUIT} run return run function moon:npc/q_suit_no
scoreboard players set @s moon.q3 1
advancement grant @s only moon:story/q_suit
give @s {INSIGNIA}
give @s {CANISTER} 16
playsound minecraft:ui.toast.challenge_complete master @s ~ ~ ~ 0.6 1
tellraw @s [{V},{{text:"\\"Full suit, helmet sealed. You're one of us now. Wear the insignia, and take 16 canisters.\\"",color:"white"}}]
""")
fn("npc/q_suit_no", f"""
tellraw @s [{V},{{text:"\\"Helmet, torso, leggings, boots: all four, worn. Then we talk.\\"",color:"gray"}}]
return 0
""")

# ===================================================================================  quest tab
def adv(name, parent, icon, title, desc, frame="task", hidden=False):
    a = {"criteria": {"c": {"trigger": "minecraft:impossible"}},
         "display": {"icon": {"id": f"minecraft:{icon}"}, "title": {"text": title}, "description": {"text": desc},
                     "frame": frame, "show_toast": True, "announce_to_chat": True, "hidden": hidden}}
    if parent: a["parent"] = f"moon:story/{parent}"
    else: a["display"]["background"] = "minecraft:block/light_gray_concrete_powder"
    jdump(f"moon/advancement/story/{name}.json", a)
adv("root", None, "end_stone", "The Moon", "Weak gravity. No air. Secrets.")
adv("distress", "root", "compass", "Mayday", "Pick up SELENE-7's distress call")
adv("satellite", "distress", "daylight_detector", "Fallen Star", "Find the crashed relay satellite")
adv("outpost", "satellite", "glass", "Selene Outpost", "Reach the colony under the domes")
adv("commander", "outpost", "lodestone", "Chain of Command", "Meet Commander Vega")
adv("q_log", "commander", "paper", "Breathing Under the Mine", "Deliver the SELENE-7 Signal Log", "goal")
adv("q_ice", "commander", "packed_ice", "Water From Earth", "Bring 32 Packed Ice to the colony", "goal")
adv("q_suit", "commander", "nether_star", "One of Us", "Show Vega a full Spacesuit", "challenge")

# ===================================================================================  server tests (allowlisted: function moon:test/*)
fn("test/build_sites", """
# places SELENE-7 and the Outpost now (normally they appear when the first player comes near)
execute unless score #sat moon matches 1.. run function moon:sat/prepare
execute unless score #outpost moon matches 1.. run function moon:outpost/prepare
""")
fn("test/sites_report", f"""
data remove storage moon:dbg b
execute store result storage moon:dbg b.sat int 1 run scoreboard players get #sat moon
execute store result storage moon:dbg b.outpost int 1 run scoreboard players get #outpost moon
execute in moon:moon run forceload add {OUT_X - 8} {OUT_Z - 8} {OUT_X + 8} {OUT_Z + 8}
schedule function moon:test/sites_report2 2s
""")
fn("test/sites_report2", f"""
execute in moon:moon positioned {OUT_X} 100 {OUT_Z} store result storage moon:dbg b.npcs int 1 if entity @e[type=minecraft:villager,tag=moon.npc,distance=..120]
execute in moon:moon positioned {OUT_X} 100 {OUT_Z} store result storage moon:dbg b.markers int 1 if entity @e[type=minecraft:marker,tag=moon.outpost,distance=..120]
execute in moon:moon positioned {OUT_X} 100 {OUT_Z} store result storage moon:dbg b.cmdr_box int 1 if entity @e[type=minecraft:interaction,tag=moon.cmdr,distance=..120]
execute in moon:moon positioned {OUT_X} 100 {OUT_Z} as @e[type=minecraft:villager,tag=moon.colonist,distance=..120,limit=1,sort=nearest] store result storage moon:dbg b.trades int 1 run data get entity @s Offers.Recipes
execute in moon:moon positioned {OUT_X} 100 {OUT_Z} as @e[type=minecraft:villager,tag=moon.colonist,distance=..120,limit=1,sort=nearest] run data modify storage moon:dbg b.trader set from entity @s CustomName
execute in moon:moon positioned {OUT_X} 100 {OUT_Z} as @e[type=minecraft:villager,tag=moon.colonist,distance=..120,limit=1,sort=nearest] run data modify storage moon:dbg b.trade0 set from entity @s Offers.Recipes[0].sell
execute in moon:moon as @e[type=minecraft:marker,tag=moon.outpost,limit=1] store result storage moon:dbg b.floor_y int 1 run data get entity @s Pos[1]
execute in moon:moon at @e[type=minecraft:marker,tag=moon.outpost,limit=1] store success storage moon:dbg b.holo_table byte 1 if block ~ ~-2 ~ minecraft:light_blue_stained_glass
execute in moon:moon at @e[type=minecraft:marker,tag=moon.outpost,limit=1] store success storage moon:dbg b.globe byte 1 if block ~ ~6 ~ #minecraft:impermeable
execute in moon:moon run forceload remove {OUT_X - 8} {OUT_Z - 8} {OUT_X + 8} {OUT_Z + 8}
""")

fn("test/probe", """
data remove storage moon:dbg p
execute in moon:moon run forceload add 892 512 908 528
execute in moon:moon run forceload add 452 132 468 148
schedule function moon:test/probe2 2s
""")
fn("test/probe2", """
execute in moon:moon at @e[type=minecraft:marker,tag=moon.outpost,limit=1] positioned ~ ~ ~ if block ~ ~ ~ minecraft:lodestone run data modify storage moon:dbg p.o0 set value "lodestone"
execute in moon:moon at @e[type=minecraft:marker,tag=moon.outpost,limit=1] positioned ~ ~ ~ if block ~ ~ ~ minecraft:beacon run data modify storage moon:dbg p.o0 set value "beacon"
execute in moon:moon at @e[type=minecraft:marker,tag=moon.outpost,limit=1] positioned ~ ~ ~ if block ~ ~ ~ minecraft:smooth_quartz run data modify storage moon:dbg p.o0 set value "smooth_quartz"
execute in moon:moon at @e[type=minecraft:marker,tag=moon.outpost,limit=1] positioned ~ ~ ~ if block ~ ~ ~ minecraft:light_gray_concrete run data modify storage moon:dbg p.o0 set value "light_gray_concrete"
execute in moon:moon at @e[type=minecraft:marker,tag=moon.outpost,limit=1] positioned ~ ~ ~ if block ~ ~ ~ minecraft:white_concrete run data modify storage moon:dbg p.o0 set value "white_concrete"
execute in moon:moon at @e[type=minecraft:marker,tag=moon.outpost,limit=1] positioned ~ ~ ~ if block ~ ~ ~ minecraft:glass run data modify storage moon:dbg p.o0 set value "glass"
execute in moon:moon at @e[type=minecraft:marker,tag=moon.outpost,limit=1] positioned ~ ~ ~ if block ~ ~ ~ minecraft:air run data modify storage moon:dbg p.o0 set value "air"
execute in moon:moon at @e[type=minecraft:marker,tag=moon.outpost,limit=1] positioned ~ ~ ~ if block ~ ~ ~ minecraft:gray_concrete_powder run data modify storage moon:dbg p.o0 set value "gray_concrete_powder"
execute in moon:moon at @e[type=minecraft:marker,tag=moon.outpost,limit=1] positioned ~ ~ ~ if block ~ ~ ~ minecraft:light_gray_concrete_powder run data modify storage moon:dbg p.o0 set value "light_gray_concrete_powder"
execute in moon:moon at @e[type=minecraft:marker,tag=moon.outpost,limit=1] positioned ~ ~ ~ if block ~ ~ ~ minecraft:calcite run data modify storage moon:dbg p.o0 set value "calcite"
execute in moon:moon at @e[type=minecraft:marker,tag=moon.outpost,limit=1] positioned ~ ~ ~ if block ~ ~ ~ minecraft:basalt run data modify storage moon:dbg p.o0 set value "basalt"
execute in moon:moon at @e[type=minecraft:marker,tag=moon.outpost,limit=1] positioned ~ ~ ~ if block ~ ~ ~ minecraft:smooth_basalt run data modify storage moon:dbg p.o0 set value "smooth_basalt"
execute in moon:moon at @e[type=minecraft:marker,tag=moon.outpost,limit=1] positioned ~ ~ ~ if block ~ ~ ~ minecraft:polished_basalt run data modify storage moon:dbg p.o0 set value "polished_basalt"
execute in moon:moon at @e[type=minecraft:marker,tag=moon.outpost,limit=1] positioned ~ ~ ~ if block ~ ~ ~ minecraft:andesite run data modify storage moon:dbg p.o0 set value "andesite"
execute in moon:moon at @e[type=minecraft:marker,tag=moon.outpost,limit=1] positioned ~ ~ ~ if block ~ ~ ~ minecraft:crying_obsidian run data modify storage moon:dbg p.o0 set value "crying_obsidian"
execute in moon:moon at @e[type=minecraft:marker,tag=moon.outpost,limit=1] positioned ~ ~ ~ if block ~ ~ ~ minecraft:iron_block run data modify storage moon:dbg p.o0 set value "iron_block"
execute in moon:moon at @e[type=minecraft:marker,tag=moon.outpost,limit=1] positioned ~ ~-1 ~ if block ~ ~ ~ minecraft:lodestone run data modify storage moon:dbg p.o_1 set value "lodestone"
execute in moon:moon at @e[type=minecraft:marker,tag=moon.outpost,limit=1] positioned ~ ~-1 ~ if block ~ ~ ~ minecraft:beacon run data modify storage moon:dbg p.o_1 set value "beacon"
execute in moon:moon at @e[type=minecraft:marker,tag=moon.outpost,limit=1] positioned ~ ~-1 ~ if block ~ ~ ~ minecraft:smooth_quartz run data modify storage moon:dbg p.o_1 set value "smooth_quartz"
execute in moon:moon at @e[type=minecraft:marker,tag=moon.outpost,limit=1] positioned ~ ~-1 ~ if block ~ ~ ~ minecraft:light_gray_concrete run data modify storage moon:dbg p.o_1 set value "light_gray_concrete"
execute in moon:moon at @e[type=minecraft:marker,tag=moon.outpost,limit=1] positioned ~ ~-1 ~ if block ~ ~ ~ minecraft:white_concrete run data modify storage moon:dbg p.o_1 set value "white_concrete"
execute in moon:moon at @e[type=minecraft:marker,tag=moon.outpost,limit=1] positioned ~ ~-1 ~ if block ~ ~ ~ minecraft:glass run data modify storage moon:dbg p.o_1 set value "glass"
execute in moon:moon at @e[type=minecraft:marker,tag=moon.outpost,limit=1] positioned ~ ~-1 ~ if block ~ ~ ~ minecraft:air run data modify storage moon:dbg p.o_1 set value "air"
execute in moon:moon at @e[type=minecraft:marker,tag=moon.outpost,limit=1] positioned ~ ~-1 ~ if block ~ ~ ~ minecraft:gray_concrete_powder run data modify storage moon:dbg p.o_1 set value "gray_concrete_powder"
execute in moon:moon at @e[type=minecraft:marker,tag=moon.outpost,limit=1] positioned ~ ~-1 ~ if block ~ ~ ~ minecraft:light_gray_concrete_powder run data modify storage moon:dbg p.o_1 set value "light_gray_concrete_powder"
execute in moon:moon at @e[type=minecraft:marker,tag=moon.outpost,limit=1] positioned ~ ~-1 ~ if block ~ ~ ~ minecraft:calcite run data modify storage moon:dbg p.o_1 set value "calcite"
execute in moon:moon at @e[type=minecraft:marker,tag=moon.outpost,limit=1] positioned ~ ~-1 ~ if block ~ ~ ~ minecraft:basalt run data modify storage moon:dbg p.o_1 set value "basalt"
execute in moon:moon at @e[type=minecraft:marker,tag=moon.outpost,limit=1] positioned ~ ~-1 ~ if block ~ ~ ~ minecraft:smooth_basalt run data modify storage moon:dbg p.o_1 set value "smooth_basalt"
execute in moon:moon at @e[type=minecraft:marker,tag=moon.outpost,limit=1] positioned ~ ~-1 ~ if block ~ ~ ~ minecraft:polished_basalt run data modify storage moon:dbg p.o_1 set value "polished_basalt"
execute in moon:moon at @e[type=minecraft:marker,tag=moon.outpost,limit=1] positioned ~ ~-1 ~ if block ~ ~ ~ minecraft:andesite run data modify storage moon:dbg p.o_1 set value "andesite"
execute in moon:moon at @e[type=minecraft:marker,tag=moon.outpost,limit=1] positioned ~ ~-1 ~ if block ~ ~ ~ minecraft:crying_obsidian run data modify storage moon:dbg p.o_1 set value "crying_obsidian"
execute in moon:moon at @e[type=minecraft:marker,tag=moon.outpost,limit=1] positioned ~ ~-1 ~ if block ~ ~ ~ minecraft:iron_block run data modify storage moon:dbg p.o_1 set value "iron_block"
execute in moon:moon at @e[type=minecraft:marker,tag=moon.outpost,limit=1] positioned ~ ~1 ~ if block ~ ~ ~ minecraft:lodestone run data modify storage moon:dbg p.o1 set value "lodestone"
execute in moon:moon at @e[type=minecraft:marker,tag=moon.outpost,limit=1] positioned ~ ~1 ~ if block ~ ~ ~ minecraft:beacon run data modify storage moon:dbg p.o1 set value "beacon"
execute in moon:moon at @e[type=minecraft:marker,tag=moon.outpost,limit=1] positioned ~ ~1 ~ if block ~ ~ ~ minecraft:smooth_quartz run data modify storage moon:dbg p.o1 set value "smooth_quartz"
execute in moon:moon at @e[type=minecraft:marker,tag=moon.outpost,limit=1] positioned ~ ~1 ~ if block ~ ~ ~ minecraft:light_gray_concrete run data modify storage moon:dbg p.o1 set value "light_gray_concrete"
execute in moon:moon at @e[type=minecraft:marker,tag=moon.outpost,limit=1] positioned ~ ~1 ~ if block ~ ~ ~ minecraft:white_concrete run data modify storage moon:dbg p.o1 set value "white_concrete"
execute in moon:moon at @e[type=minecraft:marker,tag=moon.outpost,limit=1] positioned ~ ~1 ~ if block ~ ~ ~ minecraft:glass run data modify storage moon:dbg p.o1 set value "glass"
execute in moon:moon at @e[type=minecraft:marker,tag=moon.outpost,limit=1] positioned ~ ~1 ~ if block ~ ~ ~ minecraft:air run data modify storage moon:dbg p.o1 set value "air"
execute in moon:moon at @e[type=minecraft:marker,tag=moon.outpost,limit=1] positioned ~ ~1 ~ if block ~ ~ ~ minecraft:gray_concrete_powder run data modify storage moon:dbg p.o1 set value "gray_concrete_powder"
execute in moon:moon at @e[type=minecraft:marker,tag=moon.outpost,limit=1] positioned ~ ~1 ~ if block ~ ~ ~ minecraft:light_gray_concrete_powder run data modify storage moon:dbg p.o1 set value "light_gray_concrete_powder"
execute in moon:moon at @e[type=minecraft:marker,tag=moon.outpost,limit=1] positioned ~ ~1 ~ if block ~ ~ ~ minecraft:calcite run data modify storage moon:dbg p.o1 set value "calcite"
execute in moon:moon at @e[type=minecraft:marker,tag=moon.outpost,limit=1] positioned ~ ~1 ~ if block ~ ~ ~ minecraft:basalt run data modify storage moon:dbg p.o1 set value "basalt"
execute in moon:moon at @e[type=minecraft:marker,tag=moon.outpost,limit=1] positioned ~ ~1 ~ if block ~ ~ ~ minecraft:smooth_basalt run data modify storage moon:dbg p.o1 set value "smooth_basalt"
execute in moon:moon at @e[type=minecraft:marker,tag=moon.outpost,limit=1] positioned ~ ~1 ~ if block ~ ~ ~ minecraft:polished_basalt run data modify storage moon:dbg p.o1 set value "polished_basalt"
execute in moon:moon at @e[type=minecraft:marker,tag=moon.outpost,limit=1] positioned ~ ~1 ~ if block ~ ~ ~ minecraft:andesite run data modify storage moon:dbg p.o1 set value "andesite"
execute in moon:moon at @e[type=minecraft:marker,tag=moon.outpost,limit=1] positioned ~ ~1 ~ if block ~ ~ ~ minecraft:crying_obsidian run data modify storage moon:dbg p.o1 set value "crying_obsidian"
execute in moon:moon at @e[type=minecraft:marker,tag=moon.outpost,limit=1] positioned ~ ~1 ~ if block ~ ~ ~ minecraft:iron_block run data modify storage moon:dbg p.o1 set value "iron_block"
execute in moon:moon at @e[type=minecraft:marker,tag=moon.outpost,limit=1] positioned ~ ~13 ~ if block ~ ~ ~ minecraft:lodestone run data modify storage moon:dbg p.oTop set value "lodestone"
execute in moon:moon at @e[type=minecraft:marker,tag=moon.outpost,limit=1] positioned ~ ~13 ~ if block ~ ~ ~ minecraft:beacon run data modify storage moon:dbg p.oTop set value "beacon"
execute in moon:moon at @e[type=minecraft:marker,tag=moon.outpost,limit=1] positioned ~ ~13 ~ if block ~ ~ ~ minecraft:smooth_quartz run data modify storage moon:dbg p.oTop set value "smooth_quartz"
execute in moon:moon at @e[type=minecraft:marker,tag=moon.outpost,limit=1] positioned ~ ~13 ~ if block ~ ~ ~ minecraft:light_gray_concrete run data modify storage moon:dbg p.oTop set value "light_gray_concrete"
execute in moon:moon at @e[type=minecraft:marker,tag=moon.outpost,limit=1] positioned ~ ~13 ~ if block ~ ~ ~ minecraft:white_concrete run data modify storage moon:dbg p.oTop set value "white_concrete"
execute in moon:moon at @e[type=minecraft:marker,tag=moon.outpost,limit=1] positioned ~ ~13 ~ if block ~ ~ ~ minecraft:glass run data modify storage moon:dbg p.oTop set value "glass"
execute in moon:moon at @e[type=minecraft:marker,tag=moon.outpost,limit=1] positioned ~ ~13 ~ if block ~ ~ ~ minecraft:air run data modify storage moon:dbg p.oTop set value "air"
execute in moon:moon at @e[type=minecraft:marker,tag=moon.outpost,limit=1] positioned ~ ~13 ~ if block ~ ~ ~ minecraft:gray_concrete_powder run data modify storage moon:dbg p.oTop set value "gray_concrete_powder"
execute in moon:moon at @e[type=minecraft:marker,tag=moon.outpost,limit=1] positioned ~ ~13 ~ if block ~ ~ ~ minecraft:light_gray_concrete_powder run data modify storage moon:dbg p.oTop set value "light_gray_concrete_powder"
execute in moon:moon at @e[type=minecraft:marker,tag=moon.outpost,limit=1] positioned ~ ~13 ~ if block ~ ~ ~ minecraft:calcite run data modify storage moon:dbg p.oTop set value "calcite"
execute in moon:moon at @e[type=minecraft:marker,tag=moon.outpost,limit=1] positioned ~ ~13 ~ if block ~ ~ ~ minecraft:basalt run data modify storage moon:dbg p.oTop set value "basalt"
execute in moon:moon at @e[type=minecraft:marker,tag=moon.outpost,limit=1] positioned ~ ~13 ~ if block ~ ~ ~ minecraft:smooth_basalt run data modify storage moon:dbg p.oTop set value "smooth_basalt"
execute in moon:moon at @e[type=minecraft:marker,tag=moon.outpost,limit=1] positioned ~ ~13 ~ if block ~ ~ ~ minecraft:polished_basalt run data modify storage moon:dbg p.oTop set value "polished_basalt"
execute in moon:moon at @e[type=minecraft:marker,tag=moon.outpost,limit=1] positioned ~ ~13 ~ if block ~ ~ ~ minecraft:andesite run data modify storage moon:dbg p.oTop set value "andesite"
execute in moon:moon at @e[type=minecraft:marker,tag=moon.outpost,limit=1] positioned ~ ~13 ~ if block ~ ~ ~ minecraft:crying_obsidian run data modify storage moon:dbg p.oTop set value "crying_obsidian"
execute in moon:moon at @e[type=minecraft:marker,tag=moon.outpost,limit=1] positioned ~ ~13 ~ if block ~ ~ ~ minecraft:iron_block run data modify storage moon:dbg p.oTop set value "iron_block"
execute in moon:moon at @e[type=minecraft:marker,tag=moon.sat,limit=1] positioned ~ ~ ~ if block ~ ~ ~ minecraft:lodestone run data modify storage moon:dbg p.s0 set value "lodestone"
execute in moon:moon at @e[type=minecraft:marker,tag=moon.sat,limit=1] positioned ~ ~ ~ if block ~ ~ ~ minecraft:beacon run data modify storage moon:dbg p.s0 set value "beacon"
execute in moon:moon at @e[type=minecraft:marker,tag=moon.sat,limit=1] positioned ~ ~ ~ if block ~ ~ ~ minecraft:smooth_quartz run data modify storage moon:dbg p.s0 set value "smooth_quartz"
execute in moon:moon at @e[type=minecraft:marker,tag=moon.sat,limit=1] positioned ~ ~ ~ if block ~ ~ ~ minecraft:light_gray_concrete run data modify storage moon:dbg p.s0 set value "light_gray_concrete"
execute in moon:moon at @e[type=minecraft:marker,tag=moon.sat,limit=1] positioned ~ ~ ~ if block ~ ~ ~ minecraft:white_concrete run data modify storage moon:dbg p.s0 set value "white_concrete"
execute in moon:moon at @e[type=minecraft:marker,tag=moon.sat,limit=1] positioned ~ ~ ~ if block ~ ~ ~ minecraft:glass run data modify storage moon:dbg p.s0 set value "glass"
execute in moon:moon at @e[type=minecraft:marker,tag=moon.sat,limit=1] positioned ~ ~ ~ if block ~ ~ ~ minecraft:air run data modify storage moon:dbg p.s0 set value "air"
execute in moon:moon at @e[type=minecraft:marker,tag=moon.sat,limit=1] positioned ~ ~ ~ if block ~ ~ ~ minecraft:gray_concrete_powder run data modify storage moon:dbg p.s0 set value "gray_concrete_powder"
execute in moon:moon at @e[type=minecraft:marker,tag=moon.sat,limit=1] positioned ~ ~ ~ if block ~ ~ ~ minecraft:light_gray_concrete_powder run data modify storage moon:dbg p.s0 set value "light_gray_concrete_powder"
execute in moon:moon at @e[type=minecraft:marker,tag=moon.sat,limit=1] positioned ~ ~ ~ if block ~ ~ ~ minecraft:calcite run data modify storage moon:dbg p.s0 set value "calcite"
execute in moon:moon at @e[type=minecraft:marker,tag=moon.sat,limit=1] positioned ~ ~ ~ if block ~ ~ ~ minecraft:basalt run data modify storage moon:dbg p.s0 set value "basalt"
execute in moon:moon at @e[type=minecraft:marker,tag=moon.sat,limit=1] positioned ~ ~ ~ if block ~ ~ ~ minecraft:smooth_basalt run data modify storage moon:dbg p.s0 set value "smooth_basalt"
execute in moon:moon at @e[type=minecraft:marker,tag=moon.sat,limit=1] positioned ~ ~ ~ if block ~ ~ ~ minecraft:polished_basalt run data modify storage moon:dbg p.s0 set value "polished_basalt"
execute in moon:moon at @e[type=minecraft:marker,tag=moon.sat,limit=1] positioned ~ ~ ~ if block ~ ~ ~ minecraft:andesite run data modify storage moon:dbg p.s0 set value "andesite"
execute in moon:moon at @e[type=minecraft:marker,tag=moon.sat,limit=1] positioned ~ ~ ~ if block ~ ~ ~ minecraft:crying_obsidian run data modify storage moon:dbg p.s0 set value "crying_obsidian"
execute in moon:moon at @e[type=minecraft:marker,tag=moon.sat,limit=1] positioned ~ ~ ~ if block ~ ~ ~ minecraft:iron_block run data modify storage moon:dbg p.s0 set value "iron_block"
execute in moon:moon as @e[type=minecraft:marker,tag=moon.outpost,limit=1] run data modify storage moon:dbg p.opos set from entity @s Pos
execute in moon:moon as @e[type=minecraft:marker,tag=moon.sat,limit=1] run data modify storage moon:dbg p.spos set from entity @s Pos
execute in moon:moon run forceload remove 892 512 908 528
execute in moon:moon run forceload remove 452 132 468 148
""")
fn("test/tpl", """
data remove storage moon:dbg t
execute in moon:moon run forceload add 3000 3000 3040 3040
schedule function moon:test/tpl2 3s
""")
fn("test/tpl2", f"""
execute in moon:moon store success storage moon:dbg t.sat_ok byte 1 run place template moon:selene7_wreck 3010 150 3010
execute in moon:moon store success storage moon:dbg t.crater_ok byte 1 run place template moon:crater_small 3025 150 3025
execute in moon:moon store success storage moon:dbg t.core byte 1 if block {3010 - smn[0]} {150 - smn[1] - 1} {3010 - smn[2]} minecraft:crying_obsidian
execute in moon:moon store success storage moon:dbg t.anyblock byte 1 unless blocks 3010 150 3010 3030 160 3030 3010 200 3010 all
execute in moon:moon run fill 3000 140 3000 3020 170 3040 minecraft:air
execute in moon:moon run fill 3021 140 3000 3040 170 3040 minecraft:air
execute in moon:moon run forceload remove 3000 3000 3040 3040
""")
fn("test/rebuild_sites", """
scoreboard players set #sat moon 0
scoreboard players set #outpost moon 0
function moon:test/build_sites
""")

# ---- upgrade the already-placed v1 outpost (anchored at surface y=56) to v2: the v2 plaza clears/overwrites it
fn("test/upgrade_outpost", f"""
execute in moon:moon run forceload add {OUT_X + mn[0]} {OUT_Z + mn[2]} {OUT_X + max(p[0] for p in OUTPOST)} {OUT_Z + max(p[2] for p in OUTPOST)}
schedule function moon:test/upgrade_outpost2 3s
""")
fn("test/upgrade_outpost2", f"""
execute in moon:moon positioned {OUT_X} 56 {OUT_Z} run function moon:outpost/place_here
execute in moon:moon run forceload remove {OUT_X + mn[0]} {OUT_Z + mn[2]} {OUT_X + max(p[0] for p in OUTPOST)} {OUT_Z + max(p[2] for p in OUTPOST)}
""")


# ===================================================================================  Interior v3: live screens + props (display entities)
def _yaw(dx, dz): return round(math.degrees(math.atan2(-dx, dz)), 1)
def _argb(a, r, g, b):
    v = (a << 24) | (r << 16) | (g << 8) | b
    return v - (1 << 32) if v >= 1 << 31 else v
def relf(x, y, z): return f"~{round(x, 3)} ~{round(y - FLOOR_DROP, 3)} ~{round(z, 3)}"
DECOR = []
def screen(tag, x, y, z, face, text, scale=0.5, w=1.6, h=0.9, bg=(200, 4, 14, 30), bezel=True, lw=220):
    """text_display screen at design (x,y,z) (bottom-centre of the text), facing (dx,dz); optional black bezel behind it"""
    yaw = _yaw(*face)
    DECOR.append(f'summon minecraft:text_display {relf(x, y, z)} {{Tags:["moon.decor","{tag}"],billboard:"fixed",Rotation:[{yaw}f,0f],'
                 f'background:{_argb(*bg)},line_width:{lw},brightness:{{block:15,sky:15}},text:{text},'
                 f'transformation:{{left_rotation:[0f,0f,0f,1f],right_rotation:[0f,0f,0f,1f],translation:[0f,0f,0f],scale:[{scale}f,{scale}f,{scale}f]}}}}')
    if bezel:
        DECOR.append(f'summon minecraft:block_display {relf(x, y, z)} {{Tags:["moon.decor"],Rotation:[{yaw}f,0f],block_state:"minecraft:black_concrete",brightness:{{block:8,sky:8}},'
                     f'transformation:{{left_rotation:[0f,0f,0f,1f],right_rotation:[0f,0f,0f,1f],translation:[{-w / 2}f,-0.1f,-0.07f],scale:[{w}f,{h}f,0.05f]}}}}')
def prop(x, y, z, block, sx, sy, sz, yaw=0, ty=0.0):
    DECOR.append(f'summon minecraft:block_display {relf(x, y, z)} {{Tags:["moon.decor"],Rotation:[{yaw}f,0f],block_state:"minecraft:{block}",'
                 f'transformation:{{left_rotation:[0f,0f,0f,1f],right_rotation:[0f,0f,0f,1f],translation:[{-sx / 2}f,{ty}f,{-sz / 2}f],scale:[{sx}f,{sy}f,{sz}f]}}}}')
def T(*parts):  # parts: (text, color[, bold])
    return "[" + ",".join('{text:"%s",color:"%s"%s}' % (t.replace('"', '\\"').replace("\n", "\\n"), c, ",bold:true" if len(p) > 2 and p[2] else "") for p in parts for t, c in [p[:2]]) + "]"

# ---- command dome: mission screen (north wall), 6 consoles, holo labels
screen("moon.scr_main", 0.5, 2.25, -10.92, (0, 1), T(("SELENE OUTPOST  MISSION CONTROL", "gold", True), ("\n\nbooting...", "gray")), scale=0.85, bezel=False, lw=300, bg=(150, 0, 10, 25))
CONSOLES = [(20, "LIFE SUPPORT", T(("LIFE SUPPORT\n", "aqua", True), ("O2  98.2%  ", "white"), ("||||||||||", "green"), ("\nCO2 scrubbers ", "gray"), ("OK", "green"), ("\nPressure 101 kPa", "gray"))),
            (60, "POWER", T(("POWER GRID\n", "yellow", True), ("booting...", "gray"))),
            (140, "COMMS", T(("COMMS\n", "aqua", True), ("Earth uplink  ", "gray"), ("ONLINE\n", "green"), ("SELENE-7  ", "gray"), ("LOST\n", "red"), ("Unknown signal  ", "gray"), ("!!", "gold", True))),
            (200, "SEISMIC", T(("SEISMIC\n", "light_purple", True), ("booting...", "gray"))),
            (260, "NAV", T(("NAVIGATION\n", "aqua", True), ("booting...", "gray"))),
            (320, "HYDRO", T(("HYDROPONICS\n", "green", True), ("Yield  ", "gray"), ("112%\n", "green"), ("Water reclaim  ", "gray"), ("98%\n", "green"), ("Crops: wheat carrot potato beet", "dark_green")))]
for a, name, txt in CONSOLES:
    r = math.radians(a); dx, dz = math.cos(r), math.sin(r)
    bx, bz = round(7 * dx), round(7 * dz)
    screen(f"moon.scr_{name.lower().replace(' ', '_')}", bx + 0.5 + dx * 0.05, 2.12, bz + 0.5 + dz * 0.05, (dx, dz), txt, scale=0.32, w=1.05, h=0.62)
    prop(bx + 0.5 + dx * 0.55, 2.0, bz + 0.5 + dz * 0.55, "polished_blackstone_slab", 0.7, 0.06, 0.28, yaw=_yaw(dx, dz))      # keyboard
DECOR.append(f'summon minecraft:text_display {relf(0.5, 10.4, 0.5)} {{Tags:["moon.decor"],billboard:"center",background:0,brightness:{{block:15,sky:15}},'
             f'text:{T(("EARTH", "aqua", True), (" 384,400 km", "gray"))},transformation:{{left_rotation:[0f,0f,0f,1f],right_rotation:[0f,0f,0f,1f],translation:[0f,0f,0f],scale:[0.6f,0.6f,0.6f]}}}}')
DECOR.append(f'summon minecraft:block_display {relf(0.5, 7.2, 0.5)} {{Tags:["moon.decor","moon.orbit"],teleport_duration:2,block_state:"minecraft:white_concrete",brightness:{{block:15,sky:15}},'
             'transformation:{left_rotation:[0f,0f,0f,1f],right_rotation:[0f,0f,0f,1f],translation:[3.1f,-0.2f,-0.2f],scale:[0.4f,0.4f,0.4f]}}')
# ---- other rooms
screen("moon.scr_hydro", 0.5, 4.6, -23.6, (0, -1), T(("HYDROPONICS BAY\n", "green", True), ("Every crop here grew under the Sun you just walked through.", "gray")), scale=0.42, w=2.4, h=0.8)
STALL_TXT = ["Quartermaster Okafor\nAir canisters & seals", "Botanist Ines\nFresh food", "Engineer Haruto\nRocket fuel & tools",
             "Geologist Mara\nBuys ores & gems", "Medic Sato\n(see Habitat dome)", "Supply depot\nCrafting & storage"]
for k, label in enumerate(STALL_TXT):
    a = math.radians(k * 60 + 30); dx, dz = math.cos(a), math.sin(a)
    screen("moon.scr_stall", 34.5 + 6.2 * dx, 3.05, 0.5 + 6.2 * dz, (-dx, -dz), T((label.split("\n")[0] + "\n", "gold", True), (label.split("\n")[1], "white")), scale=0.36, w=1.7, h=0.6)
screen("moon.scr_news", 4.5, 2.1, 26.9, (0, 1), T(("EARTH NEWS\n", "red", True), ("booting...", "gray")), scale=0.36, w=2.2, h=0.9)
screen("moon.scr_med", -5.5, 1.6, 40.4, (0, -1), T(("MED BAY\n", "red", True), ("Heart  ", "gray"), ("72 bpm  ", "white"), ("^v^v^^v", "red"), ("\nBlood O2  ", "gray"), ("99%", "green")), scale=0.34, w=1.4, h=0.7)
screen("moon.scr_hangar", -37.5, 3.0, -8.9, (0, 1), T(("ROCKET BAY\n", "gold", True), ("From the Moon: ", "gray"), ("8 blaze rods + 8 fire charges\n", "white"), ("From Earth: ", "gray"), ("16 + 16, a Stormtalon Feather, a Dragon's Breath\n", "white"),
       ("Fuel sold by Engineer Haruto (Bazaar, east dome)\n", "gray"), ("Build your rocket on any open ground: see the Moon Rocket blueprint.", "dark_gray")), scale=0.42, w=3.6, h=1.2)
screen("moon.scr_airlock_in", -58.5, 2.4, -2.38, (0, 1), T(("AIRLOCK\n", "aqua", True), ("Pressure  ", "gray"), ("|||||||||| OK\n", "green"), ("Close both doors. Helmet on outside.", "yellow")), scale=0.34, w=1.6, h=0.75)
screen("moon.scr_welcome", -63.06, 3.5, 0.5, (-1, 0), T(("SELENE OUTPOST\n", "aqua", True), ("Airlock  -  pressurised inside", "gray")), scale=0.55, w=2.6, h=0.75)
screen("moon.scr_under", -7.95, -4.6, 34.5, (1, 0), T(("HABITAT LEVEL -1\n", "aqua", True), ("Quiet hours 22:00 - 06:00", "gray")), scale=0.36, w=1.7, h=0.6)

# ---- live updates (once a second, only while someone is near the Outpost)
fn("outpost/screens", f"""
# as the Outpost marker
scoreboard players operation #sm moon = #lt moon
execute if score #day moon matches 1 run scoreboard players set #sx moon 23500
execute if score #day moon matches 0 run scoreboard players set #sx moon 48500
execute if score #day moon matches 0 if score #lt moon matches ..499 run scoreboard players set #sx moon 500
scoreboard players operation #sx moon -= #sm moon
scoreboard players set #c1200 moon 1200
scoreboard players operation #sx moon /= #c1200 moon
execute store result storage moon:scr mins int 1 run scoreboard players get #sx moon
execute if score #day moon matches 1 run data modify storage moon:scr phase set value "LUNAR DAY - sunset in"
execute if score #day moon matches 0 run data modify storage moon:scr phase set value "LUNAR NIGHT - sunrise in"
execute if score #day moon matches 1 run data modify storage moon:scr surf set value "127 C"
execute if score #day moon matches 0 run data modify storage moon:scr surf set value "-173 C"
data modify storage moon:scr flare set value "none"
data modify storage moon:scr fcol set value "green"
execute if score #flare moon matches 31.. run data modify storage moon:scr flare set value "INCOMING - take cover"
execute if score #flare moon matches 31.. run data modify storage moon:scr fcol set value "gold"
execute if score #flare moon matches 1..30 run data modify storage moon:scr flare set value "ACTIVE - stay under a roof"
execute if score #flare moon matches 1..30 run data modify storage moon:scr fcol set value "red"
data modify storage moon:scr quake set value "calm  ._._._._._._._."
data modify storage moon:scr qcol set value "green"
execute if score #quake moon matches 1.. run data modify storage moon:scr quake set value "MOONQUAKE  ^v^v^V^v^V^v^v"
execute if score #quake moon matches 1.. run data modify storage moon:scr qcol set value "red"
execute store result storage moon:scr flights int 1 run scoreboard players get #flight moon
execute store result storage moon:scr rockets int 1 run scoreboard players get #ids moon
data modify storage moon:scr solar set value "412 kW"
execute if score #day moon matches 0 run data modify storage moon:scr solar set value "0 kW - on batteries"
scoreboard players add #news moon 1
execute if score #news moon matches 50.. run scoreboard players set #news moon 0
execute if score #news moon matches 0..9 run data modify storage moon:scr news set value "Helium-3 prices hit record high on Earth"
execute if score #news moon matches 10..19 run data modify storage moon:scr news set value "Selene Outpost wins 'Best View in the Solar System'"
execute if score #news moon matches 20..29 run data modify storage moon:scr news set value "Scientists baffled by repeating signal from lunar far side"
execute if score #news moon matches 30..39 run data modify storage moon:scr news set value "North Mine contractor 'not answering calls'"
execute if score #news moon matches 40..49 run data modify storage moon:scr news set value "Saturn mission planning begins - volunteers wanted"
function moon:outpost/screens_set with storage moon:scr
execute as @e[type=minecraft:block_display,tag=moon.orbit,distance=..20] at @s run tp @s ~ ~ ~ ~6 ~
""")
fn("outpost/screens_set", f"""
$data modify entity @e[type=minecraft:text_display,tag=moon.scr_main,distance=..30,limit=1] text set value [{{text:"SELENE OUTPOST  MISSION CONTROL\\n\\n",color:"gold",bold:true}},{{text:"$(phase) ",color:"gray"}},{{text:"$(mins) min\\n",color:"white"}},{{text:"Surface temp  ",color:"gray"}},{{text:"$(surf)",color:"yellow"}},{{text:"    shelter 17 C\\n",color:"gray"}},{{text:"Solar flare  ",color:"gray"}},{{text:"$(flare)\\n",color:"$(fcol)"}},{{text:"Seismic  ",color:"gray"}},{{text:"$(quake)\\n",color:"$(qcol)"}},{{text:"North Mine  ",color:"gray"}},{{text:"NO SIGNAL",color:"red",bold:true}},{{text:"     SELENE-7  ",color:"gray"}},{{text:"LOST\\n",color:"red"}},{{text:"Rockets in flight: $(flights)    registered: $(rockets)",color:"aqua"}}]
$data modify entity @e[type=minecraft:text_display,tag=moon.scr_power,distance=..30,limit=1] text set value [{{text:"POWER GRID\\n",color:"yellow",bold:true}},{{text:"Solar  ",color:"gray"}},{{text:"$(solar)\\n",color:"white"}},{{text:"Batteries  ",color:"gray"}},{{text:"76%  ||||||||  \\n",color:"green"}},{{text:"Load  248 kW",color:"gray"}}]
$data modify entity @e[type=minecraft:text_display,tag=moon.scr_seismic,distance=..30,limit=1] text set value [{{text:"SEISMIC\\n",color:"light_purple",bold:true}},{{text:"$(quake)\\n",color:"$(qcol)"}},{{text:"North Mine: rhythmic signal\\n",color:"gold"}},{{text:"depth ~2 km, period 11 s",color:"gray"}}]
$data modify entity @e[type=minecraft:text_display,tag=moon.scr_nav,distance=..30,limit=1] text set value [{{text:"NAVIGATION\\n",color:"aqua",bold:true}},{{text:"Rockets in flight  $(flights)\\n",color:"white"}},{{text:"Registered rockets  $(rockets)\\n",color:"gray"}},{{text:"$(phase) $(mins) min",color:"gray"}}]
$data modify entity @e[type=minecraft:text_display,tag=moon.scr_news,distance=..60,limit=1] text set value [{{text:"EARTH NEWS\\n",color:"red",bold:true}},{{text:"$(news)",color:"white"}}]
""")

fn("outpost/place_here", f"""
{PLACE}
kill @e[type=!minecraft:player,tag=moon.npc,distance=..80]
kill @e[type=minecraft:marker,tag=moon.outpost,distance=..80]
kill @e[type=!minecraft:player,tag=moon.decor,distance=..90]
function moon:outpost/loot
function moon:people/outpost_spawn
""" + "\n".join(summons) + "\n" + "\n".join(DECOR) + "\n")
fn("test/screens_report", f"""
execute in moon:moon run forceload add {OUT_X - 40} {OUT_Z - 15} {OUT_X + 40} {OUT_Z + 45}
schedule function moon:test/screens_report2 3s
""")
fn("test/screens_report2", f"""
data remove storage moon:dbg s2
execute in moon:moon positioned {OUT_X} 60 {OUT_Z} store result storage moon:dbg s2.decor int 1 if entity @e[tag=moon.decor,distance=..90]
execute in moon:moon positioned {OUT_X} 60 {OUT_Z} store result storage moon:dbg s2.screens int 1 if entity @e[type=minecraft:text_display,tag=moon.decor,distance=..90]
execute in moon:moon positioned {OUT_X} 60 {OUT_Z} as @e[type=minecraft:text_display,tag=moon.scr_main,distance=..90,limit=1] run data modify storage moon:dbg s2.main set from entity @s text
execute in moon:moon positioned {OUT_X} 60 {OUT_Z} as @e[type=minecraft:text_display,tag=moon.scr_news,distance=..90,limit=1] run data modify storage moon:dbg s2.news set from entity @s text[1].text
execute in moon:moon positioned {OUT_X} 60 {OUT_Z} store result storage moon:dbg s2.npcs int 1 if entity @e[type=minecraft:villager,tag=moon.npc,distance=..90]
execute in moon:moon run forceload remove {OUT_X - 40} {OUT_Z - 15} {OUT_X + 40} {OUT_Z + 45}
""")
fn("test/screens_live", f"""
execute in moon:moon run forceload add {OUT_X - 40} {OUT_Z - 15} {OUT_X + 40} {OUT_Z + 45}
schedule function moon:test/screens_live2 3s
""")
fn("test/screens_live2", f"""
execute in moon:moon positioned {OUT_X} 60 {OUT_Z} as @e[type=minecraft:marker,tag=moon.outpost,distance=..90,limit=1] at @s run function moon:outpost/screens
data remove storage moon:dbg s3
execute in moon:moon positioned {OUT_X} 60 {OUT_Z} as @e[type=minecraft:text_display,tag=moon.scr_main,distance=..90,limit=1] run data modify storage moon:dbg s3.main set from entity @s text
execute in moon:moon positioned {OUT_X} 60 {OUT_Z} as @e[type=minecraft:text_display,tag=moon.scr_news,distance=..90,limit=1] run data modify storage moon:dbg s3.news set from entity @s text
data modify storage moon:dbg s3.scr set from storage moon:scr
execute in moon:moon run forceload remove {OUT_X - 40} {OUT_Z - 15} {OUT_X + 40} {OUT_Z + 45}
""")

# ===================================================================================  loot (filled with /loot insert right after placement)
CAN_COMP = {"minecraft:item_model": "minecraft:glass_bottle", "minecraft:max_stack_size": 16,
            "minecraft:item_name": {"text": "Oxygen Canister", "color": "aqua"}, "minecraft:custom_data": {"moon": {"o2": True}},
            "minecraft:lore": [{"text": "+5 minutes of oxygen", "color": "gray", "italic": False}]}
def E(item, w, lo=1, hi=1, comps=None):
    e = {"type": "minecraft:item", "name": f"minecraft:{item}", "weight": w}
    mods = []
    if hi > 1: mods.append({"type": "minecraft:set_count", "count": {"type": "minecraft:uniform", "min": lo, "max": hi}})
    if comps: mods.append({"type": "minecraft:set_components", "components": comps})
    if len(mods) == 1: e["modifier"] = mods[0]
    elif mods: e["modifier"] = {"type": "minecraft:sequence", "functions": mods}
    return e
CAN = lambda w, lo, hi: E("command_block", w, lo, hi, CAN_COMP)
def LT(name, lo, hi, entries, extra=None):
    pools = [{"rolls": {"type": "minecraft:uniform", "min": lo, "max": hi}, "entries": entries}]
    if extra: pools.append(extra)
    jdump(f"moon/loot_table/chests/{name}.json", {"type": "minecraft:chest", "pools": pools})
LT("satellite", 4, 7, [E("iron_ingot", 20, 2, 6), E("copper_ingot", 20, 4, 10), E("redstone", 18, 4, 12), E("gold_nugget", 18, 6, 18),
   E("glowstone_dust", 10, 2, 8), E("daylight_detector", 8, 1, 2), E("phantom_membrane", 8, 1, 3), E("ender_pearl", 5, 1, 2),
   E("spyglass", 4), E("diamond", 3, 1, 2), CAN(12, 1, 3)])
LT("hangar", 3, 6, [E("blaze_rod", 20, 2, 6), E("fire_charge", 20, 2, 6), E("iron_ingot", 15, 2, 8), E("lantern", 8, 1, 3),
   E("tnt", 4, 1, 3), E("iron_chain", 8, 2, 6), E("rail", 8, 4, 12), CAN(12, 1, 2), E("diamond_pickaxe", 1)])
LT("quarters", 3, 5, [E("bread", 15, 2, 6), E("baked_potato", 15, 3, 8), E("cooked_beef", 10, 2, 5), E("book", 8, 1, 3), E("paper", 8, 2, 8),
   E("gold_ingot", 12, 1, 4), E("emerald", 8, 1, 3), E("name_tag", 4), E("golden_apple", 3), E("compass", 4), E("clock", 4),
   E("music_disc_otherside", 1), E("music_disc_mellohi", 2), CAN(14, 1, 2)])
LT("hydroponics", 3, 5, [E("wheat_seeds", 15, 4, 12), E("carrot", 12, 2, 8), E("potato", 12, 2, 8), E("beetroot_seeds", 10, 3, 9),
   E("bone_meal", 15, 4, 12), E("moss_block", 6, 2, 6), E("azalea", 5, 1, 2), E("glow_berries", 6, 2, 6), E("melon_seeds", 4, 1, 4)])
LT("cargo", 3, 6, [E("glass", 15, 8, 24), E("white_concrete", 15, 8, 24), E("quartz", 10, 8, 16), E("sea_lantern", 8, 2, 6),
   E("scaffolding", 8, 6, 16), E("copper_block", 6, 1, 3), E("iron_block", 3, 1, 2), E("redstone", 8, 6, 16), CAN(8, 1, 3)])
LT("medbay", 2, 4, [E("potion", 15, 1, 1, {"minecraft:potion_contents": {"potion": "minecraft:strong_healing"}}),
   E("potion", 10, 1, 1, {"minecraft:potion_contents": {"potion": "minecraft:long_regeneration"}}),
   E("potion", 8, 1, 1, {"minecraft:potion_contents": {"potion": "minecraft:long_fire_resistance"}}),
   E("golden_apple", 6), E("golden_carrot", 10, 2, 6), E("honey_bottle", 8, 1, 3)])
LT("kitchen", 2, 4, [E("bread", 15, 3, 8), E("cookie", 10, 4, 12), E("pumpkin_pie", 8, 1, 3), E("cooked_chicken", 10, 2, 5), E("baked_potato", 12, 3, 8)])
# containers: existing template barrels (hangar crates, bunk lockers, kitchen) + chests set here; (design x,y,z, table, set-block or None)
LOOT_SPOTS = ([(-46, 1, 4, "hangar", None), (-46, 1, 6, "hangar", None), (-45, 1, 7, "hangar", None), (-45, 3, 7, "hangar", None), (-47, 1, 2, "hangar", None)]
              + [(x, -7, z, "quarters", None) for x in (-5, -1, 3, 7) for z in (28, 40)]
              + [(8, 1, 33, "kitchen", None),
                 (-9, 1, -37, "hydroponics", "barrel[facing=up]"), (-7, 1, 40, "medbay", "chest[facing=north]"),
                 (-28, 1, 13, "cargo", "chest[facing=west]"), (-28, 1, 19, "cargo", "chest[facing=west]")])
fn("outpost/loot", "\n".join(
    (f"setblock {rel(x, y, z)} minecraft:{blk}\n" if blk else "") + f"loot insert {rel(x, y, z)} loot moon:chests/{t}"
    for x, y, z, t, blk in LOOT_SPOTS))
fn("sat/loot", "setblock ~ ~ ~ minecraft:chest[facing=east]\nloot insert ~ ~ ~ loot moon:chests/satellite")
fn("test/fill_loot", f"""
execute in moon:moon run forceload add {OUT_X + mn[0]} {OUT_Z + mn[2]} {OUT_X + max(p[0] for p in OUTPOST)} {OUT_Z + max(p[2] for p in OUTPOST)}
execute in moon:moon run forceload add {SAT_X - 16} {SAT_Z - 16} {SAT_X + 16} {SAT_Z + 16}
schedule function moon:test/fill_loot2 3s
""")
fn("test/fill_loot2", f"""
execute in moon:moon positioned {OUT_X} 56 {OUT_Z} run function moon:outpost/loot
execute in moon:moon positioned {SAT_X} 80 {SAT_Z} run function moon:sat/loot
data remove storage moon:dbg L
execute in moon:moon positioned {OUT_X} 56 {OUT_Z} store result storage moon:dbg L.hangar int 1 run data get block {rel(-46, 1, 4)} Items
execute in moon:moon positioned {OUT_X} 56 {OUT_Z} store result storage moon:dbg L.locker int 1 run data get block {rel(-5, -7, 28)} Items
execute in moon:moon positioned {OUT_X} 56 {OUT_Z} store result storage moon:dbg L.cargo int 1 run data get block {rel(-28, 1, 13)} Items
execute in moon:moon positioned {SAT_X} 80 {SAT_Z} store result storage moon:dbg L.satellite int 1 run data get block ~ ~ ~ Items
execute in moon:moon positioned {SAT_X} 80 {SAT_Z} run data modify storage moon:dbg L.sat_items set from block ~ ~ ~ Items
execute in moon:moon run forceload remove {OUT_X + mn[0]} {OUT_Z + mn[2]} {OUT_X + max(p[0] for p in OUTPOST)} {OUT_Z + max(p[2] for p in OUTPOST)}
execute in moon:moon run forceload remove {SAT_X - 16} {SAT_Z - 16} {SAT_X + 16} {SAT_Z + 16}
""")
fn("test/sat_fill", f"""
execute in moon:moon run forceload add {SAT_X - 16} {SAT_Z - 16} {SAT_X + 16} {SAT_Z + 16}
schedule function moon:test/sat_fill2 3s
""")
fn("test/sat_fill2", f"""
execute in moon:moon positioned {SAT_X} 80 {SAT_Z} run function moon:sat/loot
execute in moon:moon run forceload remove {SAT_X - 16} {SAT_Z - 16} {SAT_X + 16} {SAT_Z + 16}
""")
fn("test/loot_report", f"""
execute in moon:moon run forceload add {OUT_X + mn[0]} {OUT_Z + mn[2]} {OUT_X + max(p[0] for p in OUTPOST)} {OUT_Z + max(p[2] for p in OUTPOST)}
execute in moon:moon run forceload add {SAT_X - 16} {SAT_Z - 16} {SAT_X + 16} {SAT_Z + 16}
schedule function moon:test/loot_report2 3s
""")
fn("test/loot_report2", f"""
data remove storage moon:dbg L
execute in moon:moon positioned {OUT_X} 56 {OUT_Z} store result storage moon:dbg L.hangar int 1 run data get block {rel(-46, 1, 4)} Items
execute in moon:moon positioned {OUT_X} 56 {OUT_Z} store result storage moon:dbg L.locker int 1 run data get block {rel(-5, -7, 28)} Items
execute in moon:moon positioned {OUT_X} 56 {OUT_Z} store result storage moon:dbg L.cargo int 1 run data get block {rel(-28, 1, 13)} Items
execute in moon:moon positioned {OUT_X} 56 {OUT_Z} store result storage moon:dbg L.medbay int 1 run data get block {rel(-7, 1, 40)} Items
execute in moon:moon positioned {SAT_X} 80 {SAT_Z} store result storage moon:dbg L.satellite int 1 run data get block ~ ~ ~ Items
execute in moon:moon positioned {SAT_X} 80 {SAT_Z} run data modify storage moon:dbg L.sat_items set from block ~ ~ ~ Items
execute in moon:moon run forceload remove {OUT_X + mn[0]} {OUT_Z + mn[2]} {OUT_X + max(p[0] for p in OUTPOST)} {OUT_Z + max(p[2] for p in OUTPOST)}
execute in moon:moon run forceload remove {SAT_X - 16} {SAT_Z - 16} {SAT_X + 16} {SAT_Z + 16}
""")
