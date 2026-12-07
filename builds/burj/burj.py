"""Burj Khalifa at 1:1 (1 block = 1 m) as a Litematica schematic.

Real form: Y-shaped plan (three wings around a hexagonal core), 26 setbacks spiralling up the wings, 7 double-height
mechanical floors, observation decks, crown and steel spire to 828 m. Floors are 4 blocks (Minecraft needs 3 blocks of
headroom), so the top floor sits a little higher (~640) than the real 585 m; the overall height is the real 828.
Wing length/width are estimated from the tower's proportions (exact plan dimensions aren't published).
usage: burj.py out.litematic"""
import gzip, io, math, struct, sys, time
import numpy as np

H = 830
N = 220                      # plan size (x, z): tower + plaza, lake, palms, ring road
C = N // 2                   # tower axis
CORE_R = 12                  # hexagonal hub radius (centre to vertex)
WINGS = [0.0, 120.0, 240.0]  # wing directions (degrees from +z)

# ------------------------------------------------------------------ palette
PAL = ["minecraft:air"]
PIDX = {"minecraft:air": 0}
def B(state):
    if state not in PIDX: PIDX[state] = len(PAL); PAL.append(state)
    return PIDX[state]
AIR = 0
GLASS = B("minecraft:light_blue_stained_glass")
GLASS2 = B("minecraft:light_gray_stained_glass")
GLASS3 = B("minecraft:cyan_stained_glass")
FIN = B("minecraft:smooth_quartz")
FIN2 = B("minecraft:white_concrete")
MULLION = B("minecraft:light_gray_concrete")
STEEL = B("minecraft:iron_block")
SPANDREL = B("minecraft:smooth_stone")
SLAB = B("minecraft:polished_andesite")
FLOOR_RES = B("minecraft:birch_planks")
FLOOR_HOTEL = B("minecraft:dark_oak_planks")
FLOOR_LOBBY = B("minecraft:polished_diorite")
FLOOR_OFFICE = B("minecraft:light_gray_concrete_powder")
CORE = B("minecraft:smooth_quartz")
WALL = B("minecraft:white_concrete")
LIFT = B("minecraft:polished_blackstone")
LIGHT = B("minecraft:sea_lantern")
CARPET = B("minecraft:gray_carpet")
CARPET2 = B("minecraft:light_blue_carpet")
SHELF = B("minecraft:bookshelf")
PLANT = B("minecraft:potted_fern")
DESK = B("minecraft:spruce_slab[type=top,waterlogged=false]")
MACH = [B("minecraft:iron_block"), B("minecraft:blast_furnace[facing=north,lit=false]"), B("minecraft:smooth_stone"), B("minecraft:cauldron")]
LOUVRE = B("minecraft:iron_bars[east=false,north=false,south=false,west=false,waterlogged=false]")
PLAZA = B("minecraft:smooth_sandstone")
RIM = B("minecraft:prismarine_bricks")
WATER = B("minecraft:water[level=0]")
BENCH = {f: B(f"minecraft:quartz_stairs[facing={f},half=bottom,shape=straight,waterlogged=false]") for f in ("north", "south", "east", "west")}
CHAIR = {f: B(f"minecraft:oak_stairs[facing={f},half=bottom,shape=straight,waterlogged=false]") for f in ("north", "south", "east", "west")}
def bed(f, part): return B(f"minecraft:white_bed[facing={f},occupied=false,part={part}]")
def door(f, half): return B(f"minecraft:dark_oak_door[facing={f},half={half},hinge=left,open=false,powered=false]")
def ladder(f): return B(f"minecraft:ladder[facing={f},waterlogged=false]")
TIP = B("minecraft:lightning_rod[facing=up,powered=false,waterlogged=false]")
COUNTER = B("minecraft:smooth_quartz")
SINK = B("minecraft:water_cauldron[level=3]")
STOVE = B("minecraft:smoker[facing=north,lit=false]")
FRIDGE = B("minecraft:iron_block")
TV = B("minecraft:black_concrete")
SOFA = {f: B(f"minecraft:gray_wool") for f in ("north",)}
SOFA_S = {f: B(f"minecraft:spruce_stairs[facing={f},half=bottom,shape=straight,waterlogged=false]") for f in ("north", "south", "east", "west")}
TABLE = B("minecraft:dark_oak_slab[type=top,waterlogged=false]")
GOLD = B("minecraft:gold_block")
CHANDELIER = B("minecraft:lantern[hanging=true,waterlogged=false]")
CHAIN_V = B("minecraft:iron_chain[axis=y,waterlogged=false]")
LOG = B("minecraft:stripped_jungle_log[axis=y]")
LEAF = B("minecraft:jungle_leaves[distance=7,persistent=true,waterlogged=false]")
ROAD = B("minecraft:gray_concrete")
LINE = B("minecraft:white_concrete")
GRASS = B("minecraft:grass_block[snowy=false]")
POOL_FLOOR = B("minecraft:prismarine")
POOL_LIGHT = B("minecraft:sea_lantern")
FOUNTAIN = B("minecraft:light_blue_stained_glass")
BEACON_LIGHT = B("minecraft:redstone_lamp[lit=true]")

A = np.zeros((N, H, N), dtype=np.uint8)          # [x, y, z]
X, Z = np.meshgrid(np.arange(N) - C, np.arange(N) - C, indexing="ij")
DIRS = [(math.sin(math.radians(a)), math.cos(math.radians(a))) for a in WINGS]
ALONG = [X * dx + Z * dz for dx, dz in DIRS]
ACROSS = [X * dz - Z * dx for dx, dz in DIRS]
HEXD = np.max(np.stack([np.abs(X * math.cos(math.radians(30 + 60 * k)) + Z * math.sin(math.radians(30 + 60 * k))) for k in range(6)]), axis=0)

def hexagon(r): return HEXD <= r * math.cos(math.radians(30))
def wing(i, L, W):
    a, c = ALONG[i], ACROSS[i]; r = W / 2
    body = (a >= 0) & (a <= L - r) & (np.abs(c) <= r)
    tip = (a > L - r) & ((a - (L - r)) ** 2 + c ** 2 <= r * r)
    return body | tip
def plan(Ls, W):
    m = hexagon(CORE_R)
    for i, L in enumerate(Ls):
        if L > CORE_R: m = m | wing(i, L, W)
    return m
def erode(m):
    e = m.copy()
    e[1:, :] &= m[:-1, :]; e[:-1, :] &= m[1:, :]; e[:, 1:] &= m[:, :-1]; e[:, :-1] &= m[:, 1:]
    return e
def nearest_face(dx, dz):
    return ("south" if dz > 0 else "north") if abs(dz) >= abs(dx) else ("east" if dx > 0 else "west")
def opposite(f): return {"north": "south", "south": "north", "east": "west", "west": "east"}[f]

# ------------------------------------------------------------------ floors
FLOORS = []   # (y0, height, kind, number)
y = 1
def add(kind, h, n): global y; FLOORS.append((y, h, kind, n)); y += h
add("lobby", 8, 1)
n = 2
plan_kinds = ([("hotel", 7), ("armani", 8), ("mech", 1), ("res", 19), ("mech", 1), ("res", 30), ("mech", 1), ("res", 37), ("mech", 1),
               ("office", 11), ("restaurant", 1), ("skylobby", 1), ("deck", 1), ("office", 10), ("mech", 1), ("office", 9), ("deck", 1),
               ("office", 10), ("mech", 1), ("maint", 10), ("mech", 1)])
for kind, cnt in plan_kinds:
    for _ in range(cnt):
        h = 8 if kind in ("mech", "deck") else 4
        add(kind, h, n); n += 1
TOP = y                                                   # roof of the last floor

# setbacks: 26, spiralling A,B,C from 80 m to 600 m; wing lengths 50 -> 14, width 32 -> 26
SET_H = [80 + k * 23.0 for k in range(26)]
def wing_lengths(yy):
    Ls = [50.0, 50.0, 50.0]
    for k, h in enumerate(SET_H):
        if yy >= h: Ls[k % 3] -= 3.4
    return [max(0.0, L) for L in Ls]
def wing_width(yy): return 32 - 6 * min(1.0, yy / 600)

# ------------------------------------------------------------------ build
def palm(x, z, h):
    if not (2 <= x < N - 2 and 2 <= z < N - 2): return
    for yy in range(1, h + 1): A[x, yy, z] = LOG
    top = h + 1
    A[x, top, z] = LEAF
    for dx, dz in ((1, 0), (-1, 0), (0, 1), (0, -1), (1, 1), (-1, -1), (1, -1), (-1, 1)):
        for k in range(1, 4):
            xx, zz, yy = x + dx * k, z + dz * k, top - (1 if k == 3 else 0)
            if 0 <= xx < N and 0 <= zz < N: A[xx, yy, zz] = LEAF

def plaza():
    r = np.sqrt(X ** 2 + Z ** 2)
    A[:, 0, :] = PLAZA
    A[:, 0, :][(r > 72) & (r <= 82)] = ROAD                                 # ring road
    A[:, 0, :][(r > 76.6) & (r <= 77.4) & (np.floor(np.degrees(np.arctan2(Z, X))) % 6 < 3)] = LINE
    A[:, 0, :][r > 82] = GRASS
    # the lake in front of the tower (south), with a lit fountain basin
    lake = ((X / 46.0) ** 2 + ((Z - 86) / 20.0) ** 2 <= 1.0) & (Z > 58)
    A[:, 0, :][lake] = WATER
    rim = dilate(lake) & ~lake
    A[:, 0, :][rim] = RIM
    sub = lake.copy()
    A[:, 0, :][sub] = WATER
    # fountain jets: thin glass columns of varying height in an arc
    for k in range(-8, 9):
        x = C + k * 4; z = C + 82 + int(abs(k) * 0.8)
        if 0 <= x < N and 0 <= z < N:
            hgt = 3 + (8 - abs(k)) // 2
            for yy in range(1, hgt + 1): A[x, yy, z] = FOUNTAIN
            A[x, 0, z] = POOL_LIGHT
    # reflecting pools between the wings
    for i in range(3):
        a = math.radians(60 + 120 * i); dx, dz = math.sin(a), math.cos(a)
        d = np.sqrt((X - dx * 44) ** 2 + (Z - dz * 44) ** 2)
        A[:, 0, :][(d <= 9)] = WATER
        A[:, 0, :][(d > 9) & (d <= 10)] = RIM
    # palms: ring around the plaza + boulevard along the lake
    for k in range(36):
        a = 2 * math.pi * k / 36
        x, z = int(round(C + 66 * math.sin(a))), int(round(C + 66 * math.cos(a)))
        if A[x, 0, z] == PLAZA: palm(x, z, 7 + (k * 7) % 4)
    for k in range(-5, 6):
        palm(C + k * 9, C + 108, 8 + (k * 3) % 3)

def dilate(m):
    e = m.copy()
    e[1:, :] |= m[:-1, :]; e[:-1, :] |= m[1:, :]; e[:, 1:] |= m[:, :-1]; e[:, :-1] |= m[:, 1:]
    return e

THETA = np.arctan2(Z, X)
FIN_PAT = (np.floor((THETA + math.pi) * 46 / 1.0).astype(int) % 3 == 0)          # thin fins, two glass columns between
def facade(mask, y0, h, kind, next_mask=None):
    """continuous glass skin (slab edges hidden), bright stainless fins standing 1 block proud of the glass"""
    edge = mask & ~erode(mask)
    outer = dilate(mask) & ~mask
    fins = outer & FIN_PAT
    g = GLASS2 if kind == "mech" else GLASS
    for yy in range(y0 - 1, y0 + h - 1):
        A[:, yy, :][edge] = g if (yy - y0) % 4 != 3 or kind == "mech" else GLASS3
        A[:, yy, :][fins] = FIN
    if next_mask is not None:
        # setback terrace: glass parapet + the fins run up past the roof like the real tower's stepped tips
        ledge = mask & ~next_mask
        if ledge.any():
            ledge_edge = edge & ledge
            ledge_fins = fins & dilate(ledge)
            for k in range(0, 2): A[:, y0 + h - 1 + k, :][ledge_edge] = GLASS
            for k in range(0, 6): A[:, y0 + h - 1 + k, :][ledge_fins] = FIN
    return edge

def core(y0, h, kind, slab_mask):
    hexm = hexagon(CORE_R); ring = hexm & ~hexagon(CORE_R - 1)
    # core walls with openings toward the three wing corridors
    open_ = np.zeros_like(hexm)
    for i in range(3): open_ |= (np.abs(ACROSS[i]) <= 1) & (ALONG[i] > 0)
    for yy in range(y0, y0 + h - 1):
        A[:, yy, :][ring & ~open_] = CORE
    # 6 elevator shafts (solid, with doors facing the lobby)
    for k in range(6):
        a = math.radians(60 * k); px, pz = int(round(C + 7 * math.sin(a))), int(round(C + 7 * math.cos(a)))
        A[px - 1:px + 1, y0 - 1:y0 + h - 1, pz - 1:pz + 1] = LIFT
    # two ladder shafts through every slab
    for (lx, lz) in ((C - 3, C), (C + 3, C)):
        A[lx, y0 - 1:y0 + h, lz] = AIR
        A[lx, y0 - 1:y0 + h, lz + 1] = CORE
        A[lx, y0 - 1:y0 + h, lz] = ladder("north")

def interior(mask, edge, y0, h, kind, W):
    inside = mask & ~edge & ~hexagon(CORE_R)
    floor_b = {"lobby": FLOOR_LOBBY, "hotel": FLOOR_HOTEL, "armani": FLOOR_HOTEL, "res": FLOOR_RES, "office": FLOOR_OFFICE,
               "restaurant": FLOOR_HOTEL, "skylobby": FLOOR_LOBBY, "deck": FLOOR_LOBBY, "mech": SLAB, "maint": SLAB}[kind]
    A[:, y0 - 1, :][inside] = floor_b
    A[:, y0 - 1, :][hexagon(CORE_R - 1)] = FLOOR_LOBBY if kind in ("lobby", "skylobby", "deck") else SLAB
    # ceiling lights in a grid (in the slab above)
    lights = inside & (X % 6 == 0) & (Z % 6 == 0)
    A[:, y0 + h - 1, :][lights] = LIGHT
    if kind in ("res", "hotel", "armani"):
        rooms(inside, y0, h, kind, W)
    elif kind == "office":
        offices(inside, y0)
    elif kind in ("deck", "restaurant", "skylobby", "lobby"):
        lounge(inside, edge, y0, kind)
    elif kind in ("mech", "maint"):
        sel = inside & ((X * 7 + Z * 3) % 11 < 3)
        for yy in range(y0, y0 + (3 if kind == "mech" else 2)):
            A[:, yy, :][sel] = MACH[yy % len(MACH)]

def rooms(inside, y0, h, kind, W):
    """corridor down each wing, rooms both sides, partition walls every 8 m, doors, beds, rugs, shelves, plants"""
    for i in range(3):
        a, c = ALONG[i], ACROSS[i]
        w = inside & (a > CORE_R - 1)
        corridor_wall = w & (np.abs(np.round(c)) == 2)
        partition = w & (np.abs(c) > 2) & ((np.round(a) % 8) == 0)
        for yy in range(y0, y0 + h - 1):
            A[:, yy, :][corridor_wall | partition] = WALL
        dx, dz = DIRS[i]
        for side in (-1, 1):
            for k in range(2, 7):
                al = 8 * k + 4
                if not np.any(w & (np.abs(a - al) < 0.6)): continue
                # door into the room
                px, pz = C + al * dx + side * 2 * dz, C + al * dz - side * 2 * dx
                ix, iz = int(round(px)), int(round(pz))
                if not (0 <= ix < N and 0 <= iz < N) or A[ix, y0, iz] != WALL: continue
                f = nearest_face(side * dz, -side * dx)
                A[ix, y0, iz] = door(f, "lower"); A[ix, y0 + 1, iz] = door(f, "upper")
                # bed against the outer side, rug, shelf, plant
                depth = W / 2 - 3
                bx, bz = C + al * dx + side * depth * dz, C + al * dz - side * depth * dx
                ix, iz = int(round(bx)), int(round(bz))
                fb = nearest_face(-side * dz, side * dx)            # bed head toward the window
                hx, hz = {"north": (0, -1), "south": (0, 1), "east": (1, 0), "west": (-1, 0)}[fb]
                if inside[ix, iz] and inside[ix - hx, iz - hz] and A[ix, y0, iz] == AIR and A[ix - hx, y0, iz - hz] == AIR:
                    A[ix, y0, iz] = bed(fb, "head"); A[ix - hx, y0, iz - hz] = bed(fb, "foot")
                for ddx in range(-1, 2):
                    for ddz in range(-1, 2):
                        rx, rz = int(round(C + al * dx + side * (depth - 3) * dz)) + ddx, int(round(C + al * dz - side * (depth - 3) * dx)) + ddz
                        if 0 <= rx < N and 0 <= rz < N and inside[rx, rz] and A[rx, y0, rz] == AIR:
                            A[rx, y0, rz] = CARPET if kind == "res" else CARPET2
                sx, sz = int(round(C + (al - 3) * dx + side * (depth - 1) * dz)), int(round(C + (al - 3) * dz - side * (depth - 1) * dx))
                if inside[sx, sz] and A[sx, y0, sz] == AIR: A[sx, y0, sz] = SHELF; A[sx, y0 + 1, sz] = SHELF
                qx, qz = int(round(C + (al + 3) * dx + side * (depth - 1) * dz)), int(round(C + (al + 3) * dz - side * (depth - 1) * dx))
                if inside[qx, qz] and A[qx, y0, qz] == AIR: A[qx, y0, qz] = PLANT
                if kind == "res":
                    # kitchen run along the partition wall nearest the corridor: counter, sink, stove, fridge
                    for kk, blk in enumerate((COUNTER, SINK, STOVE, COUNTER, FRIDGE)):
                        kx, kz = int(round(C + (al - 3) * dx + side * (3.5 + kk) * dz)), int(round(C + (al - 3) * dz - side * (3.5 + kk) * dx))
                        if 0 <= kx < N and 0 <= kz < N and inside[kx, kz] and A[kx, y0, kz] == AIR:
                            A[kx, y0, kz] = blk
                            if blk == FRIDGE: A[kx, y0 + 1, kz] = FRIDGE
                    # living: TV on the far partition, sofa facing it, dining table + chairs
                    tx, tz = int(round(C + (al + 3) * dx + side * 4.5 * dz)), int(round(C + (al + 3) * dz - side * 4.5 * dx))
                    if inside[tx, tz] and A[tx, y0 + 1, tz] == AIR: A[tx, y0 + 1, tz] = TV
                    fs = nearest_face(dx, dz)
                    for kk in (-1, 0, 1):
                        sx_, sz_ = int(round(C + (al - 0.5) * dx + side * (4.5 + kk) * dz)), int(round(C + (al - 0.5) * dz - side * (4.5 + kk) * dx))
                        if inside[sx_, sz_] and A[sx_, y0, sz_] == AIR: A[sx_, y0, sz_] = SOFA_S[opposite(fs)]
                    tbx, tbz = int(round(C + al * dx + side * 7 * dz)), int(round(C + al * dz - side * 7 * dx))
                    if inside[tbx, tbz] and A[tbx, y0, tbz] == AIR:
                        A[tbx, y0, tbz] = TABLE
                        for ddx, ddz, f in ((1, 0, "west"), (-1, 0, "east"), (0, 1, "north"), (0, -1, "south")):
                            if inside[tbx + ddx, tbz + ddz] and A[tbx + ddx, y0, tbz + ddz] == AIR:
                                A[tbx + ddx, y0, tbz + ddz] = CHAIR[f]

def offices(inside, y0):
    for i in range(3):
        a, c = ALONG[i], ACROSS[i]
        w = inside & (a > CORE_R + 1)
        desks = w & (np.round(a) % 5 == 2) & (np.abs(c) >= 3) & (np.round(np.abs(c)) % 4 != 0)
        A[:, y0, :][desks] = DESK
        f = nearest_face(-DIRS[i][0], -DIRS[i][1])
        chairs = w & (np.round(a) % 5 == 3) & (np.abs(c) >= 3) & (np.round(np.abs(c)) % 4 != 0)
        A[:, y0, :][chairs & (A[:, y0, :] == AIR)] = CHAIR[f]
        plants = w & (np.round(a) % 10 == 0) & (np.abs(np.round(c)) == 1)
        A[:, y0, :][plants] = PLANT

def lounge(inside, edge, y0, kind):
    near_window = inside & ~erode(inside | ~inside) if False else inside & ~erode(inside)
    for f in ("north",):
        A[:, y0, :][near_window & ((X + Z) % 5 == 0)] = BENCH["north"]
    if kind == "restaurant":
        tables = inside & (X % 4 == 0) & (Z % 4 == 0) & ~near_window
        A[:, y0, :][tables] = DESK
    if kind == "lobby":
        cols = inside & (X % 9 == 0) & (Z % 9 == 0)
        for yy in range(y0, y0 + 7): A[:, yy, :][cols] = CORE
        A[:, y0, :][cols] = GOLD; A[:, y0 + 6, :][cols] = GOLD
        # reception desk in front of the core on the south wing, fountain basin, chandeliers
        for k in range(-4, 5):
            A[C + k, y0, C + 16] = GOLD if abs(k) == 4 else COUNTER
        r = np.sqrt(X ** 2 + (Z - 26) ** 2)
        A[:, y0, :][inside & (r <= 3.2) & (r > 2.2)] = RIM
        A[:, y0, :][inside & (r <= 2.2)] = WATER
        A[C, y0, C + 26] = RIM; A[C, y0 + 1, C + 26] = FOUNTAIN; A[C, y0 + 2, C + 26] = FOUNTAIN
        chand = inside & (X % 9 == 4) & (Z % 9 == 4)
        A[:, y0 + 6, :][chand] = CHAIN_V; A[:, y0 + 5, :][chand] = CHANDELIER

def pavilions():
    """glass entrance pavilions at the three wing tips (like the real ground-level entries)"""
    for i in range(3):
        dx, dz = DIRS[i]
        for k in range(46, 56):
            for w in range(-6, 7):
                x, z = int(round(C + k * dx + w * dz)), int(round(C + k * dz - w * dx))
                if not (0 <= x < N and 0 <= z < N): continue
                for yy in range(1, 6):
                    edge = abs(w) == 6 or k == 55
                    if yy == 5: A[x, yy, z] = FIN
                    elif edge: A[x, yy, z] = GLASS if (k + w) % 3 else FIN
                if A[x, 0, z] in (PLAZA,): A[x, 0, z] = FLOOR_LOBBY

def crown(y0, y1):
    """the core rises out of the wings: inner glass shaft, then an open lattice of stainless fins tapering to the spire"""
    for yy in range(y0, y1):
        t = (yy - y0) / max(1, y1 - y0)
        r = CORE_R * (1 - 0.62 * t)
        m = hexagon(r)
        ring = dilate(m) & ~m
        A[:, yy, :][ring & FIN_PAT] = FIN
        if t < 0.55:
            inner = hexagon(max(2.0, r - 3)); e = inner & ~erode(inner)
            A[:, yy, :][e] = GLASS
            if (yy - y0) % 4 == 0: A[:, yy, :][erode(inner)] = SLAB
        if (yy - y0) % 10 == 0: A[:, yy, :][ring] = FIN2                  # horizontal ring beams
        A[C, yy, C] = STEEL
        if t < 0.55: A[C, yy, C + 1] = ladder("south")

def spire(y0, y1):
    for yy in range(y0, y1):
        t = (yy - y0) / max(1, y1 - y0)
        r = 3.6 * (1 - t) + 0.7
        m = hexagon(r)
        edge = m & ~erode(m) if r > 1.6 else m
        A[:, yy, :][edge] = STEEL if (yy // 8) % 3 else FIN
    for yy in range(y1, H - 1): A[C, yy, C] = TIP if yy == H - 2 else STEEL
    A[C, H - 1, C] = AIR

def build():
    plaza()
    masks = []
    for (y0, h, kind, num) in FLOORS:
        mid = y0 + h / 2
        masks.append((plan(wing_lengths(mid), wing_width(mid)), wing_width(mid)))
    for fi, (y0, h, kind, num) in enumerate(FLOORS):
        m, W = masks[fi]
        nxt = masks[fi + 1][0] if fi + 1 < len(FLOORS) else hexagon(CORE_R)
        edge = facade(m, y0, h, kind, nxt)
        interior(m, edge, y0, h, kind, W)
        core(y0, h, kind, m)
        # roof terraces of setback ledges: slab on top of the floor (next floor's slab covers the rest)
    A[:, TOP - 1, :][plan(wing_lengths(TOP), wing_width(TOP))] = SLAB
    pavilions()
    crown(TOP, TOP + 70)
    spire(TOP + 70, H - 18)

# ------------------------------------------------------------------ litematic writer
def nbt_str(s): b = s.encode("utf-8"); return struct.pack(">H", len(b)) + b
def tag(t, name, payload): return bytes([t]) + nbt_str(name) + payload
def p_int(v): return struct.pack(">i", v)
def p_long(v): return struct.pack(">q", v)
def p_str(s): return nbt_str(s)
def p_comp(items): return b"".join(items) + b"\x00"
def p_list(t, payloads): return bytes([t]) + struct.pack(">i", len(payloads)) + b"".join(payloads)
def p_longarr(arr): return struct.pack(">i", len(arr)) + arr.astype(">i8").tobytes()
def vec3(name, x, y, z): return tag(10, name, p_comp([tag(3, "x", p_int(x)), tag(3, "y", p_int(y)), tag(3, "z", p_int(z))]))

def pack(values, bits):
    n = values.size
    out = np.zeros((n * bits + 63) // 64, dtype=np.uint64)
    v = values.astype(np.uint64)
    start = np.arange(n, dtype=np.uint64) * np.uint64(bits)
    idx = (start >> np.uint64(6)).astype(np.int64); off = start & np.uint64(63)
    np.bitwise_or.at(out, idx, v << off)
    spill = (off + np.uint64(bits)) > np.uint64(64)
    if np.any(spill):
        np.bitwise_or.at(out, idx[spill] + 1, v[spill] >> (np.uint64(64) - off[spill]))
    return out.view(np.int64)

def palette_entry(state):
    if "[" in state:
        name, props = state[:-1].split("[", 1)
        kv = [p.split("=") for p in props.split(",")]
        return p_comp([tag(8, "Name", p_str(name)), tag(10, "Properties", p_comp([tag(8, k, p_str(v)) for k, v in kv]))])
    return p_comp([tag(8, "Name", p_str(state))])

def write_litematic(path, name="Burj Khalifa 1to1"):
    sx, sy, sz = A.shape
    order = np.transpose(A, (1, 2, 0)).reshape(-1)          # index = (y * sz + z) * sx + x
    bits = max(2, int(math.ceil(math.log2(len(PAL)))))
    longs = pack(order, bits)
    total = int(np.count_nonzero(order))
    now = int(time.time() * 1000)
    region = p_comp([vec3("Position", 0, 0, 0), vec3("Size", sx, sy, sz),
                     tag(9, "BlockStatePalette", p_list(10, [palette_entry(s) for s in PAL])),
                     tag(12, "BlockStates", p_longarr(longs)),
                     tag(9, "TileEntities", p_list(10, [])), tag(9, "Entities", p_list(10, [])),
                     tag(9, "PendingBlockTicks", p_list(10, [])), tag(9, "PendingFluidTicks", p_list(10, []))])
    meta = p_comp([tag(8, "Name", p_str(name)), tag(8, "Author", p_str("Beast SMP")),
                   tag(8, "Description", p_str("Burj Khalifa at 1:1 - Y-shaped plan, 26 setbacks, interiors, crown and spire to 828 m")),
                   tag(3, "RegionCount", p_int(1)), tag(3, "TotalVolume", p_int(sx * sy * sz)), tag(3, "TotalBlocks", p_int(total)),
                   tag(4, "TimeCreated", p_long(now)), tag(4, "TimeModified", p_long(now)), vec3("EnclosingSize", sx, sy, sz)])
    root = p_comp([tag(3, "MinecraftDataVersion", p_int(5023)), tag(3, "Version", p_int(6)), tag(3, "SubVersion", p_int(1)),
                   tag(10, "Metadata", meta), tag(10, "Regions", p_comp([tag(10, name, region)]))])
    data = bytes([10]) + nbt_str("") + root
    with gzip.open(path, "wb") as f: f.write(data)
    return total

if __name__ == "__main__":
    t0 = time.time()
    build()
    total = write_litematic(sys.argv[1])
    print(f"floors={len(FLOORS)} top_floor_roof={TOP} blocks={total} palette={len(PAL)} size={A.shape} in {time.time() - t0:.1f}s")
