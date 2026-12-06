# Structures I geometry: Abandoned Helium-3 Mine, Harvester Wreck, Ruined Outpost.
# Pure python. Each builder returns (blocks, nbts, S, info):
#   blocks {(x,y,z): ("minecraft:id", {props})}, nbts {(x,y,z): {block-entity nbt}}, S = template y of the ground surface,
#   info = dict of named design points (relative to the template, before the min-corner shift).
# Design frame: y=0 is the ground surface (S is computed as -min_y), +x east, +z south.
import math, random

def B(n, **pr): return ("minecraft:" + n, {k: (str(v).lower() if isinstance(v, bool) else str(v)) for k, v in pr.items()})
AIR = B("air")
FACE = {(1, 0): "east", (-1, 0): "west", (0, 1): "south", (0, -1): "north"}

class S_:
    def __init__(self, seed):
        self.b, self.n, self.r = {}, {}, random.Random(seed)
    def set(self, x, y, z, blk): self.b[(x, y, z)] = blk
    def get(self, x, y, z): return self.b.get((x, y, z))
    def box(self, x0, y0, z0, x1, y1, z1, blk):
        for x in range(min(x0, x1), max(x0, x1) + 1):
            for y in range(min(y0, y1), max(y0, y1) + 1):
                for z in range(min(z0, z1), max(z0, z1) + 1): self.b[(x, y, z)] = blk
    def hollow(self, x0, y0, z0, x1, y1, z1, wall, floor=None, ceil=None):
        self.box(x0, y0, z0, x1, y1, z1, wall)
        self.box(x0 + 1, y0 + 1, z0 + 1, x1 - 1, y1 - 1, z1 - 1, AIR)
        if floor: self.box(x0 + 1, y0, z0 + 1, x1 - 1, y0, z1 - 1, floor)
        if ceil: self.box(x0 + 1, y1, z0 + 1, x1 - 1, y1, z1 - 1, ceil)
    def chest(self, x, y, z, table, facing="north", barrel=False):
        if barrel: self.set(x, y, z, B("barrel", facing="up", open=False))
        else: self.set(x, y, z, B("chest", facing=facing, type="single", waterlogged=False))
        self.n[(x, y, z)] = {"id": "minecraft:barrel" if barrel else "minecraft:chest", "LootTable": f"moon:chests/{table}", "Items": []}

ROCK = [B("andesite"), B("andesite"), B("tuff"), B("andesite"), B("cobbled_deepslate")]
def rock(s): return s.r.choice(ROCK)

# ------------------------------------------------------------------ underground pieces
def tunnel(s, x0, z0, x1, z1, fy, broken=0.25, rails=True, vents=True):
    """5-wide (3 inside), 5-high mine tunnel with rock shell, supports every 4, rail, dim/broken lamps, ceiling vents"""
    ax = z0 == z1
    a0, a1 = (x0, x1) if ax else (z0, z1)
    st = 1 if a1 >= a0 else -1
    for i, a in enumerate(range(a0, a1 + st, st)):
        sup = i % 4 == 0
        for w in range(-2, 3):
            x, z = (a, z0 + w) if ax else (x0 + w, a)
            for y in range(fy - 1, fy + 6):
                p = (x, y, z)
                cur = s.b.get(p)
                if cur == AIR and abs(w) <= 1 and fy + 1 <= y <= fy + 4: continue
                if cur is not None and cur != AIR and cur[0] not in ("minecraft:andesite", "minecraft:tuff", "minecraft:cobbled_deepslate") and abs(w) == 2: continue
                aw = abs(w)
                if y == fy - 1: s.b[p] = B("andesite")
                elif y == fy: s.b[p] = (B("gravel") if s.r.random() < 0.3 else B("tuff")) if aw <= 1 else rock(s)
                elif y == fy + 5: s.b[p] = rock(s)
                elif aw == 2:
                    if sup and y <= fy + 3: s.b[p] = B("deepslate_tile_wall", up=True, north="none", south="none", east="none", west="none", waterlogged=False)
                    else: s.b[p] = rock(s)
                elif y == fy + 4 and sup: s.b[p] = B("polished_deepslate_slab", type="top", waterlogged=False)
                else: s.b[p] = AIR
        x, z = (a, z0) if ax else (x0, a)
        if rails and s.b.get((x, fy + 1, z)) == AIR:
            s.b[(x, fy + 1, z)] = B("rail", shape="east_west" if ax else "north_south", waterlogged=False)
        if sup and i % 8 == 0:
            s.b[(x, fy + 4, z)] = B("redstone_lamp", lit=False) if s.r.random() < 0.75 else B("lantern", hanging=True, waterlogged=False)
        if vents and i % 11 == 5:
            s.b[(x, fy + 5, z)] = B("iron_trapdoor", facing="north", half="top", open=False, powered=False, waterlogged=False)
            s.b[(x, fy + 6, z)] = AIR; s.b[(x, fy + 7, z)] = AIR
        if broken and s.r.random() < broken * 0.08:                 # fallen rubble
            ox, oz = (0, s.r.choice((-1, 1))) if ax else (s.r.choice((-1, 1)), 0)
            if s.b.get((x + ox, fy + 1, z + oz)) == AIR: s.b[(x + ox, fy + 1, z + oz)] = B("cobblestone") if s.r.random() < 0.5 else B("andesite_slab", type="bottom", waterlogged=False)

def room(s, cx, cz, fy, hx, hz, h, floor):
    """rock-shelled room centred at (cx,cz), half-sizes hx/hz, inner height h"""
    for x in range(cx - hx - 1, cx + hx + 2):
        for z in range(cz - hz - 1, cz + hz + 2):
            for y in range(fy - 1, fy + h + 2):
                edge = abs(x - cx) == hx + 1 or abs(z - cz) == hz + 1 or y in (fy - 1, fy + h + 1)
                s.b[(x, y, z)] = rock(s) if edge else (floor if y == fy else AIR)

def lunarite_vein(s, x, y, z, n):
    for _ in range(n):
        s.b[(x, y, z)] = B("budding_amethyst")
        x += s.r.choice((-1, 0, 1)); y += s.r.choice((0, 1)); z += s.r.choice((-1, 0, 1))

# ------------------------------------------------------------------ surface pieces
def plaza(s, R, y_clear=16):
    for x in range(-R, R + 1):
        for z in range(-R, R + 1):
            d = math.hypot(x, z)
            if d > R: continue
            for y in range(-4, 0): s.b.setdefault((x, y, z), B("andesite"))
            s.b[(x, 0, z)] = B("gray_concrete_powder") if s.r.random() < 0.25 else B("light_gray_concrete_powder")
            for y in range(1, y_clear if d < R - 3 else 6): s.b[(x, y, z)] = AIR

def silo(s, cx, cz, r=3, h=14):
    for y in range(1, h + 1):
        for x in range(-r, r + 1):
            for z in range(-r, r + 1):
                d = math.hypot(x, z)
                if r - 1 < d <= r + 0.3: s.b[(cx + x, y, cz + z)] = B("orange_concrete") if y % 5 == 0 else B("white_concrete")
                elif d <= r - 1: s.b[(cx + x, y, cz + z)] = B("gray_concrete_powder") if y < h // 2 else AIR
    for x in range(-r, r + 1):
        for z in range(-r, r + 1):
            if math.hypot(x, z) <= r + 0.3: s.b[(cx + x, h + 1, cz + z)] = B("weathered_cut_copper")
    s.b[(cx, h + 2, cz)] = B("lightning_rod", facing="up", powered=False, waterlogged=False)
    for y in range(1, h + 1): s.b[(cx + r + 1, y, cz)] = B("ladder", facing="east", waterlogged=False)

def harvester(s, cx, cy, cz, L=18, W=9, H=7, wreck=0.0, tilt=0):
    """Moon (2009)-style helium-3 harvester: tracked body, drill drum at the front (+x), cab, intake stacks. wreck>0 removes pieces."""
    r = s.r
    def put(x, y, z, blk):
        yy = cy + y + (int(tilt * x / L) if tilt else 0)
        if wreck and r.random() < wreck * 0.35 and blk != AIR: return
        s.b[(cx + x, yy, cz + z)] = blk
    for x in range(-L // 2, L // 2 + 1):
        for z in (-W // 2, W // 2):                     # tracks
            for dz in (0, -1 if z < 0 else 1):
                for y in range(0, 3):
                    put(x, y, z + dz, B("black_concrete") if (x + y) % 3 else B("gray_concrete"))
        for z in range(-W // 2 + 1, W // 2):            # body
            for y in range(2, H):
                edge = y in (2, H - 1) or abs(z) == W // 2 - 1 or abs(x) == L // 2
                if edge: put(x, y, z, B("yellow_concrete") if (x // 2 + y) % 4 else B("black_concrete"))
                else: put(x, y, z, AIR)
    for z in range(-W // 2, W // 2 + 1):                # drill drum
        for y in range(1, 6):
            for dx in (1, 2):
                if (y - 3) ** 2 + (dx - 1.5) ** 2 * 4 <= 7:
                    put(L // 2 + dx, y, z, B("polished_deepslate") if (z + y) % 2 else B("iron_block"))
        if z % 2 == 0: put(L // 2 + 3, 3, z, B("pointed_dripstone", thickness="tip", vertical_direction="up", waterlogged=False))
    for x in range(L // 2 - 4, L // 2 - 1):             # cab
        for z in range(-2, 3):
            for y in range(H, H + 3):
                edge = y == H + 2 or abs(z) == 2 or x in (L // 2 - 4, L // 2 - 2)
                put(x, y, z, (B("light_blue_stained_glass") if (y == H + 1 and abs(z) < 2) else B("white_concrete")) if edge else AIR)
    for (x, z) in [(-L // 2 + 2, -2), (-L // 2 + 2, 2), (-L // 2 + 5, 0)]:   # intake stacks
        for y in range(H, H + 4): put(x, y, z, B("iron_block") if y < H + 3 else B("iron_bars", waterlogged=False))
    return (cx + L // 2 - 3, cy + H, cz)              # a spot inside the cab

# ------------------------------------------------------------------ MINE
def mine(seed):
    s = S_(seed); r = s.r
    info = {}
    plaza(s, 34)
    # headframe over the main shaft at the origin
    for (dx, dz) in [(-3, -3), (3, -3), (-3, 3), (3, 3)]:
        for y in range(1, 23):
            k = (22 - y) / 22
            x, z = round(dx * (0.45 + 0.55 * k)), round(dz * (0.45 + 0.55 * k))
            s.set(x, y, z, B("polished_blackstone") if y % 6 else B("iron_block"))
    for y in (6, 12, 18):
        for i in range(-2, 3):
            for (x, z) in [(i, -2), (i, 2), (-2, i), (2, i)]: s.set(x, y, z, B("iron_bars", waterlogged=False, north="false", south="false", east="false", west="false"))
    for a in range(0, 360, 30):                        # sheave wheel
        x, y = round(3 * math.cos(math.radians(a))), round(3 * math.sin(math.radians(a)))
        s.set(x, 23 + y, 0, B("weathered_cut_copper"))
    s.set(0, 23, 0, B("iron_block"))
    for y in range(1, 23): s.set(0, y, 0, B("iron_chain", axis="y", waterlogged=False))
    # the shaft: 5x5, down to level B (y=-28); ladder on the north wall; platforms
    LA, LB, LC = -14, -28, -38                        # level floors (C = boss chamber floor)
    for y in range(LB, 1):
        for x in range(-3, 4):
            for z in range(-3, 4):
                edge = abs(x) == 3 or abs(z) == 3
                s.set(x, y, z, (B("polished_deepslate") if y % 7 == 0 else rock(s)) if edge else AIR)
        s.set(0, y, -2, B("ladder", facing="south", waterlogged=False))
    s.box(-2, LB, -2, 2, LB, 2, B("polished_deepslate"))
    for x in range(-2, 3):
        for z in range(-2, 3):
            if z >= 0: s.set(x, LA, z, B("polished_deepslate_slab", type="top", waterlogged=False))
    s.set(0, LB, -2, B("polished_deepslate")); s.set(0, LA, -2, AIR)
    # processing hall (east)
    s.hollow(8, 0, -9, 30, 10, 5, B("light_gray_concrete"), floor=B("polished_andesite"), ceil=B("gray_concrete"))
    for x in range(10, 29, 3):
        for y in (5, 6): s.set(x, y, -9, B("gray_stained_glass")); s.set(x, y, 5, B("gray_stained_glass"))
    s.box(8, 1, -3, 8, 4, -1, AIR)                    # big door toward the shaft
    for x in range(10, 28):                           # conveyor
        s.set(x, 2, -6, B("smooth_stone_slab", type="top", waterlogged=False)); s.set(x, 3, -6, B("black_carpet"))
        if x % 4 == 0: s.set(x, 1, -6, B("iron_bars", waterlogged=False, north="false", south="false", east="false", west="false"))
    for i, (blk, x) in enumerate([("blast_furnace", 12), ("grindstone", 15), ("anvil", 18), ("hopper", 21), ("blast_furnace", 24), ("cauldron", 27)]):
        if blk == "blast_furnace": s.set(x, 1, -3, B(blk, facing="north", lit=False))
        elif blk == "grindstone": s.set(x, 1, -3, B(blk, face="floor", facing="north"))
        elif blk == "anvil": s.set(x, 1, -3, B("damaged_anvil", facing="north"))
        elif blk == "hopper": s.set(x, 1, -3, B(blk, facing="down", enabled=True))
        else: s.set(x, 1, -3, B(blk))
    for x in range(10, 29, 2):                        # ore piles inside
        if r.random() < 0.5: s.set(x, 1, 2, B("raw_iron_block") if r.random() < 0.3 else B("gravel"))
    # control room (mezzanine, dark)
    s.box(22, 5, -8, 29, 5, 4, B("polished_andesite"))
    for x in range(23, 29):
        s.set(x, 6, 3, B("polished_blackstone_slab", type="bottom", waterlogged=False)); s.set(x, 7, 4, B("black_stained_glass"))
    for i in range(5): s.set(17 + i, 1 + i, 4, B("andesite_stairs", facing="east", half="bottom", shape="straight", waterlogged=False))
    s.set(25, 6, 2, B("lectern", facing="south", has_book=False, powered=False)); s.set(27, 6, 1, B("redstone_lamp", lit=False))
    s.chest(28, 6, -7, "e1_mine_processing", facing="west")
    # silos + conveyor gantry
    for (x, z) in [(-14, -18), (-5, -21), (4, -22)]: silo(s, x, z)
    for x in range(-14, 12):
        s.set(x, 12, -13, B("smooth_stone_slab", type="bottom", waterlogged=False)); s.set(x, 13, -13, B("black_carpet"))
        if x % 5 == 0:
            for y in range(1, 12): s.set(x, y, -13, B("iron_bars", waterlogged=False, north="false", south="false", east="false", west="false"))
    # outside ore piles
    for (px, pz, rr) in [(-18, 8, 4), (16, 14, 3), (-8, 20, 3)]:
        for x in range(-rr, rr + 1):
            for z in range(-rr, rr + 1):
                h = int(rr - math.hypot(x, z) + 0.5)
                for y in range(1, h + 1): s.set(px + x, y, pz + z, B("gravel") if r.random() < 0.6 else B("gray_concrete_powder"))
    # the dead harvester parked beside the plant
    cab = harvester(s, -20, 0, 18)
    s.chest(cab[0], cab[1] + 1, cab[2] - 1, "e1_wreck", facing="west")
    info["cab"] = cab
    # fence posts with dead lamps
    for a in range(0, 360, 24):
        x, z = round(31 * math.cos(math.radians(a))), round(31 * math.sin(math.radians(a)))
        for y in range(1, 4): s.set(x, y, z, B("iron_bars", waterlogged=False, north="false", south="false", east="false", west="false"))
        s.set(x, 4, z, B("lightning_rod", facing="up", powered=False, waterlogged=False))
    # ---------------- LEVEL A (y=-14): mineshaft-style branching network
    tunnel(s, 0, 4, 0, 44, LA)                         # south trunk (also leads over the boss level)
    tunnel(s, 4, 0, 44, 0, LA)                         # east
    tunnel(s, -4, 0, -44, 0, LA)                       # west
    tunnel(s, 0, -4, 0, -29, LA)                       # north
    for k in range(1, 4):                              # side branches every 10 blocks
        tunnel(s, 2, 10 * k, 18 + r.randint(0, 8), 10 * k, LA)
        tunnel(s, -2, 10 * k, -18 - r.randint(0, 8), 10 * k, LA)
        tunnel(s, 10 * k, 2, 10 * k, 16 + r.randint(0, 6), LA)
        tunnel(s, -10 * k, -2, -10 * k, -16 - r.randint(0, 6), LA)
    # processing hall A (east end)
    room(s, 44, 0, LA, 9, 6, 7, B("polished_andesite"))
    for x in range(37, 52):
        s.set(x, LA + 1, -3, B("rail", shape="east_west", waterlogged=False))
        if x % 3 == 0: s.set(x, LA + 1, 3, B("blast_furnace", facing="north", lit=False))
    for x in (38, 44, 50):
        for y in range(LA + 1, LA + 8): s.set(x, y, -6, B("polished_deepslate"))
        s.set(x, LA + 6, -5, B("redstone_lamp", lit=False))
    s.chest(51, LA + 1, 5, "e1_mine_processing", facing="west"); s.chest(37, LA + 1, 5, "e1_mine_supply", barrel=True)
    # dormitory (north end)
    DZ = -36
    room(s, 0, DZ, LA, 8, 6, 5, B("spruce_planks"))
    for i, x in enumerate(range(-7, 8, 3)):
        for side in (-1, 1):
            z = DZ + side * 5
            s.set(x, LA + 1, z, B("gray_bed", part="head", facing="south" if side > 0 else "north", occupied=False))
            s.set(x, LA + 1, z - side, B("gray_bed", part="foot", facing="south" if side > 0 else "north", occupied=False))
            if i % 2 == 0: s.chest(x + 1, LA + 1, z, "e1_mine_dorm", barrel=True)
    for x in range(-3, 4):
        s.set(x, LA + 1, DZ, B("spruce_slab", type="top", waterlogged=False))
    s.set(-6, LA + 1, DZ, B("smoker", facing="east", lit=False)); s.set(0, LA + 5, DZ, B("lantern", hanging=True, waterlogged=False))
    # collapsed, dust-flooded western section
    room(s, -42, 0, LA, 7, 5, 5, B("tuff"))
    for x in range(-49, -35):
        for z in range(-5, 6):
            h = max(0, int(4 - abs(x + 42) * 0.4 - abs(z) * 0.3 + r.random() * 2))
            for y in range(LA + 1, LA + 1 + h): s.set(x, y, z, B("gray_concrete_powder") if r.random() < 0.7 else B("cobblestone"))
    lunarite_vein(s, -49, LA + 1, 4, 3)
    lunarite_vein(s, 46, LA + 2, -7, 2)
    lunarite_vein(s, 3, LA + 1, 33, 2)
    s.chest(-36, LA + 1, -5, "e1_mine_supply", facing="east")
    # ---------------- LEVEL B (y=-28): long corridor to the boss chamber, side store rooms
    tunnel(s, 0, 4, 0, 26, LB, broken=0.6)
    tunnel(s, 4, 12, 22, 12, LB); room(s, 26, 12, LB, 4, 4, 4, B("polished_andesite"))
    s.chest(28, LB + 1, 10, "e1_mine_supply", facing="west"); s.chest(28, LB + 1, 14, "e1_mine_processing", facing="west")
    tunnel(s, -4, 18, -22, 18, LB); room(s, -26, 18, LB, 4, 4, 4, B("tuff"))
    lunarite_vein(s, -30, LB + 2, 18, 3)
    # ramp from level B down to the boss chamber floor (LC)
    for i in range(LB - LC + 1):
        z = 27 + i
        for x in range(-2, 3):
            for y in range(LB - i - 1, LB - i + 6):
                edge = abs(x) == 2 or y in (LB - i - 1, LB - i + 5)
                s.set(x, y, z, rock(s) if edge else (B("polished_deepslate_stairs", facing="north", half="bottom", shape="straight", waterlogged=False) if y == LB - i else AIR))
    # blast door frame
    for x in range(-3, 4):
        for y in range(LC, LC + 7):
            if abs(x) == 3 or y == LC + 6: s.set(x, y, 38, B("iron_block"))
    # ---------------- BOSS CHAMBER (Harvester Prime): radius 19, height 15, centre (0, LC, 58)
    CX, CZ, R, H = 0, 58, 19, 15
    for x in range(-R - 1, R + 2):
        for z in range(-R - 1, R + 2):
            d = math.hypot(x, z)
            if d > R + 1: continue
            for y in range(LC - 1, LC + H + 2):
                hy = H * math.sqrt(max(0.0, 1 - (d / (R + 1)) ** 2)) if d <= R + 1 else 0
                top = LC + 4 + int(hy * 0.75)
                if y == LC - 1 or (d > R and y <= top) or y > top: s.set(CX + x, y, CZ + z, rock(s) if y > top + 1 or d > R or y == LC - 1 else B("polished_deepslate"))
                elif y == LC: s.set(CX + x, y, CZ + z, B("polished_deepslate") if int(d) % 5 else B("yellow_concrete") if (int(math.degrees(math.atan2(z, x))) // 15) % 2 else B("black_concrete"))
                else: s.set(CX + x, y, CZ + z, AIR)
    for a in range(0, 360, 45):                        # support pillars + hanging chains + dim lamps
        x, z = round(14 * math.cos(math.radians(a))), round(14 * math.sin(math.radians(a)))
        for y in range(LC + 1, LC + 13):
            if s.get(CX + x, y, CZ + z) == AIR: s.set(CX + x, y, CZ + z, B("polished_blackstone_bricks") if y % 4 else B("iron_block"))
        x2, z2 = round(8 * math.cos(math.radians(a + 22))), round(8 * math.sin(math.radians(a + 22)))
        for y in range(LC + 9, LC + 14):
            if s.get(CX + x2, y, CZ + z2) == AIR: s.set(CX + x2, y, CZ + z2, B("iron_chain", axis="y", waterlogged=False))
        if s.get(CX + x2, LC + 8, CZ + z2) == AIR: s.set(CX + x2, LC + 8, CZ + z2, B("redstone_lamp", lit=False) if a % 90 else B("lantern", hanging=True, waterlogged=False))
    for a in range(10, 360, 40):                       # dead machinery around the edge
        x, z = round(17 * math.cos(math.radians(a))), round(17 * math.sin(math.radians(a)))
        s.set(CX + x, LC + 1, CZ + z, B("blast_furnace", facing="north", lit=False) if a % 80 else B("iron_block"))
        s.set(CX + x, LC + 2, CZ + z, B("hopper", facing="down", enabled=True))
    s.box(CX - 1, LC, CZ - 1, CX + 1, LC, CZ + 1, B("polished_blackstone_bricks"))   # 3x3 summoning platform
    s.set(CX, LC + 1, CZ, B("raw_iron_block"))
    s.set(CX, LC + 2, CZ, B("heavy_core", waterlogged=False))
    info["boss_core"] = (CX, LC + 2, CZ)
    # treasure vault behind the chamber (east)
    room(s, CX + R + 5, CZ, LC, 3, 3, 4, B("polished_blackstone_bricks"))
    for x in range(CX + R - 1, CX + R + 2):
        for z in range(-1, 2):
            for y in range(LC + 1, LC + 4): s.set(x, y, CZ + z, AIR)
    s.chest(CX + R + 7, LC + 1, CZ - 2, "e1_mine_treasure", facing="west"); s.chest(CX + R + 7, LC + 1, CZ + 2, "e1_mine_treasure", facing="west")
    info["levels"] = (LA, LB, LC)
    return s.b, s.n, info

# ------------------------------------------------------------------ HARVESTER WRECK
def wreck(seed):
    s = S_(seed); r = s.r
    # impact gouge
    for x in range(-18, 19):
        for z in range(-8, 9):
            dd = (x / 18) ** 2 + (z / 8) ** 2
            if dd <= 1:
                depth = int(4 * (1 - dd)) + 1
                for y in range(-depth, 8): s.set(x, y, z, AIR)
                s.set(x, -depth - 1, z, B("gray_concrete_powder") if r.random() < 0.6 else B("smooth_basalt"))
                for y in range(-depth - 4, -depth - 1): s.set(x, y, z, B("andesite"))
    cab = harvester(s, -2, -3, 0, L=20, W=9, H=7, wreck=0.25, tilt=3)
    s.chest(cab[0] - 1, cab[1] - 1, cab[2], "e1_wreck", facing="west")
    for _ in range(26):                                # scattered debris
        x, z = r.randint(-26, 26), r.randint(-14, 14)
        if abs(x) < 12 and abs(z) < 6: continue
        s.set(x, 1, z, r.choice([B("yellow_concrete"), B("black_concrete"), B("iron_block"), B("iron_bars", waterlogged=False, north="false", south="false", east="false", west="false"), B("polished_deepslate")]))
        s.set(x, 0, z, B("light_gray_concrete_powder"))
    s.chest(14, 1, 6, "e1_wreck", barrel=True)
    s.set(14, 0, 6, B("andesite"))
    for x in range(-24, -18):                          # broken drum rolled away
        for y in range(1, 4):
            for z in (-1, 0, 1): s.set(x, y, z + 9, B("polished_deepslate") if (x + y) % 2 else B("iron_block"))
    return s.b, s.n, {"cab": cab}

# ------------------------------------------------------------------ RUINED OUTPOST
def ruin(seed, kind):
    s = S_(seed); r = s.r
    for x in range(-16, 17):
        for z in range(-16, 17):
            if math.hypot(x, z) <= 16:
                for y in range(-3, 0): s.set(x, y, z, B("andesite"))
                s.set(x, 0, z, B("light_gray_concrete_powder"))
                for y in range(1, 10): s.set(x, y, z, AIR)
    if kind == 0:                                      # half-collapsed dome
        R = 8
        for x in range(-R, R + 1):
            for z in range(-R, R + 1):
                for y in range(0, R + 1):
                    d = math.sqrt(x * x + y * y + z * z)
                    if R - 1 < d <= R:
                        broken = (x + z > 3 and y > 2) or r.random() < 0.18
                        if broken: continue
                        s.set(x, y + 1, z, B("white_concrete") if (x == 0 or z == 0 or y in (1, 5)) else B("glass"))
                if math.hypot(x, z) <= R - 1: s.set(x, 0, z, B("smooth_quartz") if r.random() < 0.8 else B("gray_concrete_powder"))
        for (x, z) in [(3, 4), (5, 2), (4, 5), (6, 3)]: s.set(x, 1, z, B("glass") if r.random() < 0.3 else B("light_gray_concrete_powder"))
        s.set(-4, 1, -3, B("white_bed", part="head", facing="west", occupied=False)); s.set(-3, 1, -3, B("white_bed", part="foot", facing="west", occupied=False))
        s.set(-5, 1, 2, B("black_stained_glass")); s.set(-5, 2, 2, B("black_stained_glass"))
        s.chest(-2, 1, 4, "e1_ruin", facing="north")
        s.chest(2, 1, -5, "e1_ruin", barrel=True)
    else:                                              # cluster of hab modules
        mods = [(-7, -3), (2, -3), (-7, 5)] if kind == 1 else [(-4, -5), (5, -5), (-4, 4), (5, 4)]
        for i, (mx, mz) in enumerate(mods):
            for x in range(mx, mx + 8):
                for z in range(mz, mz + 6):
                    for y in range(1, 6):
                        edge = x in (mx, mx + 7) or z in (mz, mz + 5) or y in (1, 5)
                        if not edge: s.set(x, y, z, AIR); continue
                        if r.random() < 0.12 and y > 1: continue      # holes
                        s.set(x, y, z, B("light_blue_stained_glass") if (y == 3 and (x - mx) % 3 == 1 and z in (mz, mz + 5)) else B("white_concrete"))
            s.set(mx + 2, 2, mz + 2, B("barrel", facing="up", open=False))
            s.chest(mx + 5, 2, mz + 3, "e1_ruin", facing="west" if i % 2 else "north")
            s.set(mx + 3, 2, mz + 4, B("black_stained_glass"))
            s.set(mx + 3, 1, mz, AIR); s.set(mx + 3, 2, mz, AIR)
        for x in range(-12, -6):                       # toppled solar mast
            s.set(x, 1, -10, B("iron_bars", waterlogged=False, north="false", south="false", east="false", west="false"))
            s.set(x, 1, -11, B("daylight_detector", inverted=False, power=0))
    return s.b, s.n, {}
