# Stage E2 geometry: Selenite Hive, Monolith, Lunar Citadel, Ancient Temple.
# Each builder returns (blocks, markers): blocks {(x,y,z): (id, props)}, markers [(x,y,z, [tags])] in design coords.
import math, random, gzip, io, struct

def B(n, **pr): return ("minecraft:" + n, {k: (str(v).lower() if isinstance(v, bool) else str(v)) for k, v in pr.items()})
AIR = B("air")

class S:
    def __init__(self): self.b = {}; self.m = []
    def set(self, x, y, z, blk): self.b[(int(x), int(y), int(z))] = blk
    def get(self, x, y, z): return self.b.get((int(x), int(y), int(z)))
    def mark(self, x, y, z, *tags): self.m.append((x + 0.5, y, z + 0.5, list(tags)))
    def soft(self, x, y, z, blk):          # only where nothing structural is set yet (or air)
        p = (int(x), int(y), int(z))
        if p not in self.b or self.b[p] == AIR: self.b[p] = blk

# ------------------------------------------------------------------ NBT (with doubles / bytes for template entities)
class D(float): pass
class Byte(int): pass
def nbt_bytes(root):
    f = io.BytesIO()
    def ws(s): b = s.encode(); f.write(struct.pack(">H", len(b))); f.write(b)
    def tag(v):
        if isinstance(v, Byte) or isinstance(v, bool): return 1
        if isinstance(v, D) or isinstance(v, float): return 6
        if isinstance(v, int): return 3
        if isinstance(v, str): return 8
        if isinstance(v, dict): return 10
        if isinstance(v, list): return 9
    def pay(v):
        t = tag(v)
        if t == 1: f.write(struct.pack(">b", int(v)))
        elif t == 6: f.write(struct.pack(">d", float(v)))
        elif t == 3: f.write(struct.pack(">i", v))
        elif t == 8: ws(v)
        elif t == 9:
            f.write(struct.pack(">bi", tag(v[0]) if v else 0, len(v)))
            for e in v: pay(e)
        elif t == 10:
            for k, e in v.items(): f.write(struct.pack(">b", tag(e))); ws(k); pay(e)
            f.write(b"\0")
    f.write(b"\x0a"); ws(""); pay(root)
    return gzip.compress(f.getvalue(), mtime=0)

def template(blocks, markers, data_version):
    """-> (nbt bytes, min corner). 26.3 palette keys id/properties; markers become template entities"""
    xs, ys, zs = zip(*blocks)
    mn = (min(xs), min(ys), min(zs))
    pal, idx, out = [], {}, []
    for p, (n, pr) in sorted(blocks.items()):
        key = (n, tuple(sorted(pr.items())))
        if key not in idx: idx[key] = len(pal); pal.append(dict(id=n, **({"properties": dict(pr)} if pr else {})))
        out.append({"pos": [p[0] - mn[0], p[1] - mn[1], p[2] - mn[2]], "state": idx[key]})
    ents = []
    for (x, y, z, tags) in markers:
        rx, ry, rz = x - mn[0], y - mn[1], z - mn[2]
        ents.append({"pos": [D(rx), D(ry), D(rz)], "blockPos": [int(math.floor(rx)), int(math.floor(ry)), int(math.floor(rz))],
                     "nbt": {"id": "minecraft:marker", "Tags": tags}})
    size = [max(xs) - mn[0] + 1, max(ys) - mn[1] + 1, max(zs) - mn[2] + 1]
    root = {"DataVersion": data_version, "size": size, "palette": pal, "blocks": out}
    root["entities"] = ents if ents else []
    return nbt_bytes(root), mn

# ------------------------------------------------------------------ shared primitives
def sphere(s, cx, cy, cz, r, shell, inner=AIR, thick=2.0, rnd=None, floor_y=None):
    R = int(math.ceil(r))
    for x in range(-R, R + 1):
        for y in range(-R, R + 1):
            for z in range(-R, R + 1):
                d = math.sqrt(x * x + y * y + z * z)
                if floor_y is not None and cy + y < floor_y: continue
                if d <= r - thick: s.set(cx + x, cy + y, cz + z, inner)
                elif d <= r: s.set(cx + x, cy + y, cz + z, shell(rnd) if callable(shell) else shell)

def tube(s, a, b, r, shell, floor_blk=None, rnd=None, squash=0.85):
    """organic tunnel from point a to b (x,y,z): air core radius r, walls 2 thick"""
    ax, ay, az = a; bx, by, bz = b
    L = max(1, int(math.dist(a, b)))
    for i in range(L + 1):
        t = i / L
        cx, cy, cz = ax + (bx - ax) * t, ay + (by - ay) * t, az + (bz - az) * t
        rr = r + (0.6 * math.sin(i * 0.7) if rnd else 0)
        R = int(rr + 3)
        for x in range(-R, R + 1):
            for y in range(-R, R + 1):
                for z in range(-R, R + 1):
                    d = math.sqrt(x * x + (y / squash) ** 2 + z * z)
                    p = (int(round(cx + x)), int(round(cy + y)), int(round(cz + z)))
                    if d <= rr:
                        if floor_blk and y <= -rr * squash + 1.2: s.b[p] = floor_blk
                        else: s.b[p] = AIR
                    elif d <= rr + 2 and s.b.get(p) != AIR:
                        s.b[p] = shell(rnd) if callable(shell) else shell

def hexprism(s, cx, cz, r, y0, h, wall, floor_blk, ceil_blk):
    for x in range(-r - 2, r + 3):
        for z in range(-r - 2, r + 3):
            # hexagon (pointy along x): |z| <= r*sqrt3/2 and |x|*... standard
            q = max(abs(z) * 2 / math.sqrt(3), abs(x) + abs(z) / math.sqrt(3))
            for y in range(y0 - 1, y0 + h + 2):
                p = (cx + x, y, cz + z)
                if q <= r - 0.5:
                    if y == y0 - 1: s.b[p] = floor_blk
                    elif y == y0 + h + 1: s.b[p] = ceil_blk
                    elif s.b.get(p) is None or y > y0 - 1: s.b[p] = AIR
                elif q <= r + 1.5:
                    if s.b.get(p) != AIR: s.b[p] = wall

# =================================================================== SELENITE HIVE (underground, via skylight pit + lava tube)
HIVE_TOP = 34          # design y of the surface where the pit opens
def hive():
    s = S(); rnd = random.Random(62101)
    resin = lambda r: (B("resin_bricks") if r.random() < 0.55 else B("honeycomb_block") if r.random() < 0.8 else B("shroomlight"))
    basalt = lambda r: (B("basalt", axis="y") if r.random() < 0.5 else B("blackstone") if r.random() < 0.85 else B("glow_lichen", down=True, up=False, north=False, south=False, east=False, west=False) if False else B("smooth_basalt"))
    # --- skylight pit at the origin: cylinder r=5 from floor y=0 to the surface, spiral ledge down the wall
    for y in range(-1, HIVE_TOP + 8):
        for x in range(-7, 8):
            for z in range(-7, 8):
                d = math.hypot(x, z)
                if d <= 5:
                    s.set(x, y, z, B("smooth_basalt") if y == -1 else AIR)
                elif d <= 7 and y <= HIVE_TOP:
                    if s.get(x, y, z) != AIR: s.set(x, y, z, basalt(rnd))
    for i in range(HIVE_TOP * 3):
        a = math.radians(i * 12)
        y = HIVE_TOP - i // 3
        if y < 1: break
        for rr in (4, 5):
            s.set(round(rr * math.cos(a)), y - 1, round(rr * math.sin(a)), B("smooth_basalt_slab", type="top") if False else B("polished_basalt", axis="y"))
    for a in range(0, 360, 8):                      # raised rim at the surface
        r = math.radians(a)
        for rr in (6, 7):
            x, z = round(rr * math.cos(r)), round(rr * math.sin(r))
            s.set(x, HIVE_TOP + 1, z, B("basalt", axis="y")); s.set(x, HIVE_TOP, z, B("basalt", axis="y"))
    for y in range(2, HIVE_TOP, 5):
        a = math.radians(y * 37); s.set(round(5.9 * math.cos(a)), y, round(5.9 * math.sin(a)), B("ochre_froglight"))
    # --- lava tube from the pit bottom toward the hive (+x +z)
    tube(s, (2, 3, 2), (24, 3, 24), 4.2, basalt, floor_blk=B("smooth_basalt"), rnd=rnd)
    for i in range(0, 23, 4):
        s.set(4 + i, 7, 4 + i, B("shroomlight"))
    # --- hive centre (throne room) at (48, 0, 48)
    HX, HZ = 48, 48
    tube(s, (24, 3, 24), (36, 3, 36), 3.4, resin, floor_blk=B("honeycomb_block"), rnd=rnd)
    sphere(s, HX, -3, HZ, 17.5, resin, rnd=rnd, floor_y=-3)
    for x in range(-17, 18):                         # hex-tiled throne room floor
        for z in range(-17, 18):
            if math.hypot(x, z) <= 16.5:
                hx = (x + 1000) % 6; hz = (z + 1000) % 6
                s.set(HX + x, 0, HZ + z, B("resin_block") if hx == 0 or hz == 0 else B("honeycomb_block"))
                for y in (-1, -2, -3): s.set(HX + x, y, HZ + z, B("resin_bricks"))
                for y in range(1, 15):
                    if math.sqrt(x * x + (y + 3) ** 2 + z * z) <= 15.5: s.set(HX + x, y, HZ + z, AIR)
    for k in range(6):                               # organic pillars
        a = math.radians(k * 60 + 30); px, pz = HX + round(11 * math.cos(a)), HZ + round(11 * math.sin(a))
        for y in range(1, 15):
            w = 1 if 3 < y < 11 else 2
            for dx in range(-w, w + 1):
                for dz in range(-w, w + 1):
                    if dx * dx + dz * dz <= w * w + 0.5 and math.sqrt((px - HX + dx) ** 2 + (y + 3) ** 2 + (pz - HZ + dz) ** 2) <= 16.5:
                        s.set(px + dx, y, pz + dz, B("chiseled_resin_bricks") if y in (1, 14) else B("honeycomb_block"))
        s.set(px, 8, pz, B("shroomlight"))
    # altar: 3x3 polished blackstone bricks, honeycomb block centre, heavy core on top; throne behind it
    for dx in (-1, 0, 1):
        for dz in (-1, 0, 1): s.set(HX + dx, 1, HZ + dz, B("polished_blackstone_bricks"))
    s.set(HX, 1, HZ, B("honeycomb_block")); s.set(HX, 2, HZ, B("heavy_core", waterlogged=False))
    s.mark(HX, 2, HZ, "moon.e2_altar", "moon.e2_altar_hive")
    for dx in (-2, -1, 0, 1, 2):
        for y in (1, 2, 3, 4): s.set(HX + dx, y, HZ - 6, B("chiseled_resin_bricks") if y < 4 or abs(dx) == 2 else B("resin_bricks"))
        s.set(HX + dx, 1, HZ - 5, B("resin_brick_stairs", facing="south", half="bottom", shape="straight", waterlogged=False))
    s.set(HX, 6, HZ - 6, B("ochre_froglight")); s.set(HX, 5, HZ - 6, B("chiseled_resin_bricks"))
    for k in range(8):
        a = math.radians(k * 45 + 22); s.set(HX + round(14 * math.cos(a)), 13, HZ + round(14 * math.sin(a)) if False else HZ + round(4 * math.sin(a)), AIR) if False else None
    # --- six hexagonal cells around the throne room, joined by tunnels
    cells = ["pen", "eggs", "nursery", "storage", "garden", "barracks"]
    for k, kind in enumerate(cells):
        a = math.radians(k * 60)
        cx, cz = HX + round(31 * math.cos(a)), HZ + round(31 * math.sin(a))
        r = 9 if kind == "pen" else 7
        tube(s, (HX + round(15 * math.cos(a)), 3, HZ + round(15 * math.sin(a))), (cx - round((r - 1) * math.cos(a)), 3, cz - round((r - 1) * math.sin(a))), 2.8, resin, floor_blk=B("honeycomb_block"), rnd=rnd)
        hexprism(s, cx, cz, r, 1, 7, B("resin_bricks"), B("honeycomb_block"), B("honeycomb_block"))
        s.set(cx, 8, cz, B("shroomlight"))
        for j in range(6):                            # honeycomb wall niches
            b = math.radians(j * 60 + 30); wx, wz = cx + round((r + 0.3) * math.cos(b)), cz + round((r + 0.3) * math.sin(b))
            s.set(wx, 3, wz, B("shroomlight") if j % 2 else B("honeycomb_block"))
        if kind == "pen":
            for x in range(-8, 9):
                for z in range(-8, 9):
                    if max(abs(z) * 2 / math.sqrt(3), abs(x) + abs(z) / math.sqrt(3)) <= 8:
                        s.set(cx + x, 0, cz + z, B("moss_block") if rnd.random() < 0.8 else B("pale_moss_block"))
                        if rnd.random() < 0.08: s.set(cx + x, 1, cz + z, B("brown_mushroom") if rnd.random() < 0.6 else B("red_mushroom"))
            for x in range(-5, 6, 5):
                s.mark(cx + x, 1, cz, "moon.e2_sp", "moon.e2_sp_calf")
            for j in range(-3, 4):                     # feeding trough
                s.set(cx + j, 1, cz + 6, B("composter", level=7))
        elif kind == "eggs":
            for x in range(-5, 6):
                for z in range(-5, 6):
                    if math.hypot(x, z) <= 5.5:
                        s.set(cx + x, 0, cz + z, B("moss_block"))
                        if rnd.random() < 0.18: s.set(cx + x, 1, cz + z, B("sniffer_egg", hatch=0) if rnd.random() < 0.5 else B("turtle_egg", eggs=rnd.randint(1, 4), hatch=0))
            s.mark(cx, 1, cz + 4, "moon.e2_sp", "moon.e2_sp_hive")
        elif kind == "nursery":
            for j in range(10):
                x, z = rnd.randint(-5, 5), rnd.randint(-5, 5)
                for y in range(1, rnd.randint(2, 4)): s.set(cx + x, y, cz + z, B("resin_block") if y == 1 else B("honeycomb_block"))
            s.mark(cx, 1, cz, "moon.e2_sp", "moon.e2_sp_hive")
        elif kind == "storage":
            for j in range(8):
                b = math.radians(j * 45); s.set(cx + round(5 * math.cos(b)), 1, cz + round(5 * math.sin(b)), B("barrel", facing="up", open=False))
            for dx, dz in ((0, 0), (1, 0), (0, 1)): s.set(cx + dx, 1, cz + dz, B("honeycomb_block")); s.set(cx + dx, 2, cz + dz, B("barrel", facing="up", open=False))
        elif kind == "garden":
            for x in range(-5, 6):
                for z in range(-5, 6):
                    if math.hypot(x, z) <= 5.5:
                        if rnd.random() < 0.5:
                            s.set(cx + x, 0, cz + z, B("crimson_nylium") if rnd.random() < 0.5 else B("warped_nylium"))
                            if rnd.random() < 0.3: s.set(cx + x, 1, cz + z, B("crimson_fungus") if rnd.random() < 0.5 else B("warped_fungus"))
            for j in range(5):
                x, z = rnd.randint(-4, 4), rnd.randint(-4, 4)
                for y in range(1, 4): s.set(cx + x, y, cz + z, B("mushroom_stem", up=True, down=True, north=True, south=True, east=True, west=True))
                for dx in (-1, 0, 1):
                    for dz in (-1, 0, 1): s.set(cx + x + dx, 4, cz + z + dz, B("shroomlight") if dx == dz == 0 else B("red_mushroom_block", up=True, down=False, north=True, south=True, east=True, west=True))
            s.mark(cx, 1, cz, "moon.e2_sp", "moon.e2_sp_hive")
        elif kind == "barracks":
            for j in range(6):
                b = math.radians(j * 60); s.set(cx + round(5 * math.cos(b)), 1, cz + round(5 * math.sin(b)), B("resin_block"))
            s.mark(cx - 3, 1, cz, "moon.e2_sp", "moon.e2_sp_hive"); s.mark(cx + 3, 1, cz, "moon.e2_sp", "moon.e2_sp_hive")
        s.mark(HX + round(22 * math.cos(a)), 2, HZ + round(22 * math.sin(a)), "moon.e2_sp", "moon.e2_sp_hive")   # tunnel guards
    for k in range(6):
        a = math.radians(k * 60 + 30); s.mark(HX + round(8 * math.cos(a)), 1, HZ + round(8 * math.sin(a)), "moon.e2_sp", "moon.e2_sp_throne")
    s.mark(14, 1, 14, "moon.e2_sp", "moon.e2_sp_hive")
    # extra barrels in the throne room flanking the throne
    s.set(HX - 4, 1, HZ - 7, B("barrel", facing="up", open=False)); s.set(HX + 4, 1, HZ - 7, B("barrel", facing="up", open=False))
    return s.b, s.m

# =================================================================== MONOLITH (crater + 1:4:9 slab + arena)
def monolith():
    s = S(); rnd = random.Random(62111)
    R, FLOOR = 34, 0          # bowl radius; arena floor design y=0; surface at y=6
    SURF = 6
    for x in range(-R - 6, R + 7):
        for z in range(-R - 6, R + 7):
            d = math.hypot(x, z)
            if d > R + 6: continue
            if d <= 30:
                for y in range(-3, 0): s.set(x, y, z, B("andesite"))
                ring = abs(d - 24) < 0.7
                spoke = d > 26 and int((math.degrees(math.atan2(z, x)) + 360) % 360) % 30 < 2
                s.set(x, 0, z, B("chiseled_polished_blackstone") if ring and int(math.degrees(math.atan2(z, x))) % 12 < 6 else
                      (B("polished_blackstone") if ring or spoke else (B("calcite") if rnd.random() < 0.85 else B("light_gray_concrete_powder"))))
                for y in range(1, SURF + 14): s.set(x, y, z, AIR)
            else:
                t = (d - 30) / (R + 6 - 30)                       # bowl wall up to the rim
                top = int(round(SURF * min(1, t * 1.4))) + (2 if 0.55 < t < 0.85 else 0)
                for y in range(-3, top + 1): s.set(x, y, z, B("light_gray_concrete_powder") if y == top else B("calcite"))
                for y in range(top + 1, SURF + 14): s.set(x, y, z, AIR)
    # the slab: 2 deep x 8 wide x 18 tall (1:4:9), at the north side, facing the altar
    for x in range(-4, 4):
        for z in (-17, -16):
            for y in range(1, 19): s.set(x, y, z, B("obsidian") if z == -17 else B("black_concrete"))
    s.mark(0, 9, -15, "moon.e2_monolith")
    # altar: heavy core on obsidian, ring of glyph stones
    s.set(0, 1, 0, B("obsidian")); s.set(0, 2, 0, B("heavy_core", waterlogged=False))
    s.mark(0, 2, 0, "moon.e2_altar", "moon.e2_altar_monolith")
    for k in range(8):
        a = math.radians(k * 45)
        x, z = round(5 * math.cos(a)), round(5 * math.sin(a)); s.set(x, 1, z, B("chiseled_polished_blackstone"))
        x, z = round(27 * math.cos(a)), round(27 * math.sin(a))     # 8 small obelisks on the glyph ring
        for y in range(1, 5): s.set(x, y, z, B("polished_blackstone"))
        s.set(x, 5, z, B("crying_obsidian")); s.set(x, 6, z, B("end_rod", facing="up"))
    return s.b, s.m

# =================================================================== LUNAR CITADEL (towers, bridges, lift, top arena)
def octagon(x, z, r): return max(abs(x), abs(z), (abs(x) + abs(z)) / 1.4142) <= r
def citadel():
    s = S(); rnd = random.Random(62121)
    WALL, BAND, FLOOR, GLASS, LIGHT, ACC = B("polished_deepslate"), B("calcite"), B("end_stone_bricks"), B("tinted_glass"), B("sea_lantern"), B("amethyst_block")
    # base plaza
    for x in range(-34, 35):
        for z in range(-34, 35):
            d = math.hypot(x, z)
            if d <= 34:
                for y in range(-3, 0): s.set(x, y, z, B("deepslate_tiles"))
                s.set(x, 0, z, B("polished_deepslate") if int(d) % 6 == 0 else B("deepslate_tiles") if (x + z) % 2 else B("calcite"))
                for y in range(1, 8): s.set(x, y, z, AIR)
    def tower(cx, cz, r, h, main=False):
        for y in range(0, h + 1):
            for x in range(-r - 1, r + 2):
                for z in range(-r - 1, r + 2):
                    if not octagon(x, z, r + 0.5): continue
                    edge = not octagon(x, z, r - 0.5)
                    p = (cx + x, y, cz + z)
                    if y == 0 or (y % 8 == 0 and not edge): s.b[p] = FLOOR if not (main and abs(x) <= 1 and abs(z) <= 1) else (FLOOR if y == 0 else AIR)
                    elif edge:
                        if y % 8 == 4 and (x == 0 or z == 0 or abs(x) == abs(z)): s.b[p] = GLASS
                        elif y % 8 == 0: s.b[p] = BAND
                        elif y % 8 == 6 and (x + z) % 3 == 0: s.b[p] = ACC
                        else: s.b[p] = WALL
                    else: s.b[p] = AIR
            if y % 8 == 7:
                for (dx, dz) in ((r - 1, 0), (-r + 1, 0), (0, r - 1), (0, -r + 1)): s.set(cx + dx, y, cz + dz, LIGHT)
        # spire roof
        for k in range(0, r + 2):
            rr = r - k
            for x in range(-r, r + 1):
                for z in range(-r, r + 1):
                    if octagon(x, z, rr + 0.5) and not octagon(x, z, rr - 0.5):
                        s.set(cx + x, h + 1 + k, cz + z, WALL if k % 2 == 0 else ACC)
        s.set(cx, h + r + 3, cz, B("end_rod", facing="up"))
        # doors
        for y in (1, 2, 3):
            s.set(cx + r, y, cz, AIR); s.set(cx + r + 1, y, cz, AIR)
            s.set(cx, y, cz + r, AIR); s.set(cx, y, cz + r + 1, AIR)
    tower(0, 0, 9, 48, main=True)
    tower(28, 0, 6, 36)
    tower(0, 28, 6, 30)
    tower(-24, -18, 5, 24)
    # gravity lift in the main tower: open column 3x3 from 1 to 47, end-rod ring
    for y in range(1, 49):
        for dx in (-1, 0, 1):
            for dz in (-1, 0, 1): s.set(dx, y, dz, AIR)
        if y % 4 == 0:
            for dx, dz in ((2, 2), (-2, 2), (2, -2), (-2, -2)): s.set(dx, y, dz, B("end_rod", facing="up"))
    s.mark(0, 1, 0, "moon.e2_lift"); s.mark(0, 47, 0, "moon.e2_lift_top")
    # bridges (main -> B at y=24, main -> C at y=16, main -> D at y=8)
    def bridge(a, b, y):
        (ax, az), (bx, bz) = a, b
        L = int(math.dist(a, b))
        for i in range(L + 1):
            t = i / L; x, z = ax + (bx - ax) * t, az + (bz - az) * t
            nx, nz = -(bz - az) / L, (bx - ax) / L
            for w in (-2, -1, 0, 1, 2):
                px, pz = round(x + nx * w), round(z + nz * w)
                s.soft(px, y, pz, B("deepslate_tiles") if abs(w) < 2 else BAND)
                if abs(w) == 2: s.soft(px, y + 1, pz, B("polished_deepslate_wall", up=True, north="none", south="none", east="none", west="none", waterlogged=False))
                for yy in (y + 1, y + 2, y + 3):
                    if abs(w) < 2 and s.get(px, yy, pz) in (WALL, GLASS, ACC, BAND): s.set(px, yy, pz, AIR)
            if i % 6 == 3: s.soft(round(x), y - 1, round(z), LIGHT)
    bridge((9, 0), (22, 0), 24); bridge((0, 9), (0, 22), 16); bridge((-6, -6), (-20, -15), 8)
    for (x, z, y) in ((15, 0, 25), (0, 15, 17)): s.mark(x, y, z, "moon.e2_sp", "moon.e2_sp_cit")
    # rooms: loot chests and spawn points on the main tower floors
    for lvl in range(1, 6):
        y = lvl * 8 + 1
        for k in range(4):
            a = math.radians(k * 90 + 45); x, z = round(6 * math.cos(a)), round(6 * math.sin(a))
            if k == lvl % 4: s.set(x, y, z, B("chest", facing="north", type="single", waterlogged=False))
            elif k == (lvl + 2) % 4: s.mark(x, y, z, "moon.e2_sp", "moon.e2_sp_cit")
        s.set(5, y, 0, ACC); s.set(-5, y, 0, ACC)
    for (cx, cz, r, h) in ((28, 0, 6, 36), (0, 28, 6, 30), (-24, -18, 5, 24)):
        s.set(cx + 3, 9, cz, B("chest", facing="north", type="single", waterlogged=False)); s.mark(cx - 2, 1, cz, "moon.e2_sp", "moon.e2_sp_cit")
    # treasure vault (y=41) : the jetpack chest
    s.set(0, 41, 6, B("trapped_chest", facing="north", type="single", waterlogged=False))
    for dx in (-1, 1): s.set(dx, 41, 6, ACC)
    s.set(0, 42, 7, B("ochre_froglight"))
    # top arena: disc r=15 at y=49 cantilevered over the main tower, parapet, heavy core on purpur
    for x in range(-16, 17):
        for z in range(-16, 17):
            d = math.hypot(x, z)
            if d <= 15.5:
                s.set(x, 49, z, B("purpur_block") if d < 1 else (B("calcite") if int(d) % 5 == 0 else B("end_stone_bricks")))
                for y in range(50, 58): s.set(x, y, z, AIR)
                if d > 9.5:
                    s.set(x, 48, z, WALL)
                    if d > 12: s.set(x, 47, z, WALL)
            if 15 < d <= 16.5:
                s.set(x, 49, z, WALL); s.set(x, 50, z, B("polished_deepslate_wall", up=True, north="none", south="none", east="none", west="none", waterlogged=False))
    for k in range(8):
        a = math.radians(k * 45); x, z = round(14 * math.cos(a)), round(14 * math.sin(a))
        for y in range(50, 54): s.set(x, y, z, B("amethyst_block") if y < 53 else LIGHT)
    s.set(0, 50, 0, B("heavy_core", waterlogged=False))
    for dx in (-1, 0, 1):
        for dz in (-1, 0, 1): s.set(dx, 49, dz, B("purpur_block"))
    s.mark(0, 50, 0, "moon.e2_altar", "moon.e2_altar_citadel")
    s.mark(0, 50, 2, "moon.e2_lift_top")
    # lift exits onto the arena through a hatch (keep 3x3 open above the lift)
    for dx in (-1, 0, 1):
        for dz in (2, 3, 4): s.set(dx, 49, dz, B("end_stone_bricks"))
    # alien pylons on the plaza
    for k in range(6):
        a = math.radians(k * 60 + 15); x, z = round(30 * math.cos(a)), round(30 * math.sin(a))
        for y in range(1, 9): s.set(x, y, z, B("polished_deepslate") if y < 8 else B("amethyst_cluster", facing="up", waterlogged=False))
        s.set(x, 4, z, LIGHT)
    return s.b, s.m

# =================================================================== ANCIENT TEMPLE (final arena)
def temple():
    s = S(); rnd = random.Random(62131)
    R = 26
    vein = lambda: B("amethyst_block") if rnd.random() < 0.6 else B("crying_obsidian")
    # plinth + arena floor
    for x in range(-R - 6, R + 7):
        for z in range(-R - 6, R + 7):
            d = math.hypot(x, z)
            if d > R + 6: continue
            for y in range(-4, 0): s.set(x, y, z, B("deepslate_bricks"))
            if d <= R:
                ring = int(d) % 6 == 0
                s.set(x, 0, z, B("chiseled_deepslate") if ring else B("polished_deepslate") if (x + z) % 2 else B("deepslate_tiles"))
            else:
                s.set(x, 0, z, B("deepslate_bricks"))
            for y in range(1, 30): s.set(x, y, z, AIR)
    # outer wall r 27..29, height 22, crystal veins
    for x in range(-R - 4, R + 5):
        for z in range(-R - 4, R + 5):
            d = math.hypot(x, z)
            if R + 0.5 < d <= R + 3.5:
                for y in range(1, 23):
                    v = ((int(math.degrees(math.atan2(z, x))) + y * 7) % 23 == 0)
                    s.set(x, y, z, vein() if v and d < R + 1.6 else (B("chiseled_deepslate") if y % 7 == 0 else B("deepslate_bricks")))
                    if v and d < R + 1.6 and rnd.random() < 0.3: s.set(x, y, z, B("sea_lantern"))
    # 16 pillars at r=22
    for k in range(16):
        a = math.radians(k * 22.5); px, pz = round(22 * math.cos(a)), round(22 * math.sin(a))
        for y in range(1, 21):
            for dx in (-1, 0, 1):
                for dz in (-1, 0, 1):
                    s.set(px + dx, y, pz + dz, B("polished_deepslate") if abs(dx) + abs(dz) < 2 else B("deepslate_tiles"))
            if y % 5 == 0: s.set(px, y, pz, vein())
        for dx in (-1, 0, 1):
            for dz in (-1, 0, 1): s.set(px + dx, 21, pz + dz, B("ochre_froglight") if dx == dz == 0 else B("chiseled_deepslate"))
    # antechambers N and S: halls 9 wide, 20 long, 10 tall, statues; gate in the wall
    for sgn in (-1, 1):
        for i in range(0, 21):
            z = sgn * (R + 2 + i)
            for x in range(-6, 7):
                for y in range(0, 12):
                    edge = abs(x) == 6 or y in (0, 11)
                    s.set(x, y, z, (B("polished_deepslate") if y == 0 and abs(x) < 6 else B("deepslate_bricks")) if edge else AIR)
            if i % 5 == 2:
                for xx in (-5, 5):
                    for y in range(1, 8): s.set(xx, y, z, B("chiseled_deepslate") if y in (1, 7) else B("polished_deepslate"))
                    s.set(xx, 8, z, B("amethyst_cluster", facing="up", waterlogged=False))
            if i % 4 == 0: s.set(0, 10, z, B("ochre_froglight"))
        for x in range(-4, 5):                         # gate through the arena wall
            for y in range(1, 10):
                for d in range(R - 1, R + 4): s.set(x, y, sgn * d, AIR)
        for x in range(-6, 7):                         # entrance stairs at the far end
            for k in range(4): s.set(x, k, sgn * (R + 23 + k), B("deepslate_brick_stairs", facing="south" if sgn > 0 else "north", half="bottom", shape="straight", waterlogged=False))
        # guardian statue in each hall (Colossus likeness)
        zc = sgn * (R + 12)
        for y in range(1, 9):
            w = 2 if 3 <= y <= 6 else 1
            for dx in range(-w, w + 1): s.set(dx, y, zc, B("polished_blackstone") if y < 8 else B("amethyst_block"))
        s.set(0, 7, zc - sgn, B("crying_obsidian"))
    # altar: reinforced deepslate + heavy core; obelisk ring
    s.set(0, 1, 0, B("reinforced_deepslate")); s.set(0, 2, 0, B("heavy_core", waterlogged=False))
    s.mark(0, 2, 0, "moon.e2_altar", "moon.e2_altar_temple")
    for k in range(8):
        a = math.radians(k * 45); x, z = round(6 * math.cos(a)), round(6 * math.sin(a))
        for y in range(1, 4): s.set(x, y, z, B("polished_deepslate"))
        s.set(x, 4, z, B("amethyst_block")); s.set(x, 5, z, B("amethyst_cluster", facing="up", waterlogged=False))
    # treasury behind the altar (east alcove in the wall)
    for x in range(R - 2, R + 3):
        for z in (-2, -1, 0, 1, 2):
            for y in range(1, 5): s.set(x, y, z, AIR)
    s.set(R + 1, 1, 0, B("chest", facing="west", type="single", waterlogged=False))
    s.set(R + 1, 1, -1, B("chest", facing="west", type="single", waterlogged=False))
    s.set(R + 1, 4, 0, B("sea_lantern"))
    return s.b, s.m
