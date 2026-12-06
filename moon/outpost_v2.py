# Selene Outpost v2 - proper sci-fi base. Pure geometry: returns {(x,y,z): (block, props)}.
# Design frame: y=0 is the regolith surface / interior floor level; +x east, +z south. Command dome at the origin.
# Inspirations: ESA regolith-shielded domes, Andy Weir's Artemis (linked bubbles, living quarters below ground),
# Moon (2009) Sarang base, The Expanse corridors.
import math

def B(n, **pr): return ("minecraft:" + n, {k: (str(v).lower() if isinstance(v, bool) else str(v)) for k, v in pr.items()})
AIR = B("air")
REG = B("light_gray_concrete_powder")      # regolith top
FRAME = B("smooth_quartz")
FRAME2 = B("light_gray_concrete")
GLASS = B("glass")
TINT = B("light_gray_stained_glass")
LIGHT = B("sea_lantern")
FACE = {(1, 0): "east", (-1, 0): "west", (0, 1): "south", (0, -1): "north"}

class Site:
    def __init__(self): self.b = {}
    def set(self, x, y, z, blk, keep_air=False):
        p = (x, y, z)
        if keep_air and self.b.get(p) == AIR: return
        self.b[p] = blk
    def get(self, x, y, z): return self.b.get((x, y, z))
    def box(self, x0, y0, z0, x1, y1, z1, blk):
        for x in range(min(x0, x1), max(x0, x1) + 1):
            for y in range(min(y0, y1), max(y0, y1) + 1):
                for z in range(min(z0, z1), max(z0, z1) + 1): self.b[(x, y, z)] = blk

# ------------------------------------------------------------------ plaza: flatten the site
def plaza(s, R):
    for x in range(-R, R + 1):
        for z in range(-R, R + 1):
            d = math.hypot(x * 0.9, z)
            if d > R: continue
            for y in range(-3, 0): s.set(x, y, z, B("andesite"))
            s.set(x, 0, z, B("gray_concrete_powder") if (x * 7 + z * 13) % 11 == 0 else REG)
            for y in range(1, 12 if d < R - 4 else 7): s.set(x, y, z, AIR)

# ------------------------------------------------------------------ geodesic dome with regolith berm
def dome(s, cx, cz, R, floor, berm=True):
    rings = max(3, R // 4)
    for x in range(-R - 4, R + 5):
        for z in range(-R - 4, R + 5):
            fd = math.hypot(x, z)
            for y in range(0, R + 1):
                d = math.sqrt(x * x + y * y + z * z)
                p = (cx + x, y, cz + z)
                if d <= R - 1:
                    s.b[p] = AIR
                elif d <= R:
                    lat = math.degrees(math.asin(min(1, y / R)))
                    band = int(lat / (90 / rings))
                    lon = (math.degrees(math.atan2(z, x)) + 360) % 360
                    n = max(5, int(9 * math.cos(math.radians(lat))))
                    off = (180 / n) if band % 2 else 0
                    edge_lat = abs(lat - round(lat / (90 / rings)) * (90 / rings)) < 90 / R * 0.38
                    seg = 360 / n
                    edge_lon = abs(((lon + off) % seg) - seg / 2) > seg / 2 - (180 / (math.pi * max(1.0, fd))) * 0.5
                    if y <= 1: s.b[p] = FRAME2
                    elif y == 2 and int(lon) % 20 < 4: s.b[p] = LIGHT             # base light ring
                    elif (edge_lat and lat < 78) or (edge_lon and lat < 70) or fd < 1.5: s.b[p] = FRAME
                    else: s.b[p] = TINT if (band + int(lon / seg)) % 7 == 0 else GLASS
                elif berm and y <= 2 and d <= R + 3 - y:                         # regolith shielding berm
                    s.b[p] = REG if y == 2 or d > R + 2 - y else B("andesite")
            if fd <= R - 0.5:
                s.b[(cx + x, 0, cz + z)] = floor(x, z, fd)
                s.b[(cx + x, -1, cz + z)] = B("polished_basalt")

# ------------------------------------------------------------------ tube corridor (ribbed, windowed, beveled)
def corridor(s, x0, z0, x1, z1):
    ax = z0 == z1
    a0, a1 = (x0, x1) if ax else (z0, z1)
    st = 1 if a1 >= a0 else -1
    for i, a in enumerate(range(a0, a1 + st, st)):
        rib = i % 4 == 0
        for w in range(-3, 4):
            x, z = (a, z0 + w) if ax else (x0 + w, a)
            side = (0, 1 if w > 0 else -1) if ax else (1 if w > 0 else -1, 0)
            for y in range(-1, 7):
                p = (x, y, z)
                if s.b.get(p) == AIR and abs(w) <= 1 and 1 <= y <= 4: continue
                if s.b.get(p) == AIR and y >= 1 and abs(w) <= 2: continue          # never cut into a dome
                aw = abs(w)
                if aw == 3:
                    if y <= 1: s.b[p] = REG if y == 1 else B("andesite")              # little berm along the tube
                    continue
                if y == -1: s.b[p] = B("polished_basalt"); continue
                if y == 0: s.b[p] = B("smooth_quartz") if aw <= 1 else FRAME2; continue
                if aw == 2:
                    if y in (1, 4): s.b[p] = FRAME if rib else FRAME2
                    elif y in (2, 3): s.b[p] = FRAME if rib else GLASS
                    elif y == 5: s.b[p] = B("smooth_quartz_stairs", facing=FACE[(-side[0], -side[1])], half="top") if not rib else FRAME
                    continue
                if y == 5: s.b[p] = (LIGHT if (rib and w == 0) else (FRAME if rib else FRAME2)); continue
                if y == 6:
                    if rib: s.b[p] = FRAME
                    continue
                s.b[p] = AIR

# ------------------------------------------------------------------ interiors
def command_dome(s):
    R = 16
    def fl(x, z, d):
        if d < 4: return B("polished_blackstone")
        return B("light_gray_concrete") if int(d) in (5, 10, 15) else (B("smooth_quartz") if int(math.degrees(math.atan2(z, x)) // 15) % 2 else B("quartz_block"))
    dome(s, 0, 0, R, fl)
    # holo-table: dark ring, glowing glass top, Earth hologram floating above
    for x in range(-3, 4):
        for z in range(-3, 4):
            d = math.hypot(x, z)
            if d <= 3.2: s.set(x, 1, z, B("polished_blackstone") if d > 2.2 else B("light_blue_stained_glass"))
            if 2.2 < d <= 3.2: s.set(x, 2, z, B("polished_blackstone_slab", type="bottom"))
    s.set(0, 2, 0, B("end_rod", facing="up"))
    for x in range(-2, 3):
        for y in range(5, 10):
            for z in range(-2, 3):
                d = math.sqrt(x * x + (y - 7) ** 2 + z * z)
                if d <= 2.3:
                    land = (x * 3 + y * 5 + z * 7) % 5 in (0, 1)
                    s.set(x, y, z, B("lime_stained_glass") if land else B("light_blue_stained_glass"))
    # console ring with chairs, facing the table
    for a in range(0, 360, 20):
        if 80 <= a <= 100: continue                       # gap toward the south tunnel / Commander
        r = math.radians(a)
        x, z = round(7 * math.cos(r)), round(7 * math.sin(r))
        xo, zo = round(8 * math.cos(r)), round(8 * math.sin(r))
        s.set(x, 1, z, B("polished_blackstone"))
        s.set(x, 2, z, B("daylight_detector") if a % 40 else B("light_blue_stained_glass"))
        dx, dz = (1 if math.cos(r) > 0.5 else -1 if math.cos(r) < -0.5 else 0), (1 if math.sin(r) > 0.5 else -1 if math.sin(r) < -0.5 else 0)
        if (dx, dz) in FACE: s.set(xo, 1, zo, B("quartz_stairs", facing=FACE[(-dx, -dz)] if False else FACE[(dx, dz)]))
    # mezzanine ring (y=6) with railing and a stair up on the west
    for x in range(-R, R + 1):
        for z in range(-R, R + 1):
            d = math.hypot(x, z)
            if 11 <= d <= 14.3 and math.sqrt(d * d + 36) < R - 1:
                s.set(x, 6, z, B("smooth_quartz_slab", type="top"))
                if d < 11.8: s.set(x, 7, z, B("iron_bars"))
                elif (x + z) % 9 == 0: s.set(x, 7, z, B("potted_fern") if (x % 2) else B("lantern"))
    for i in range(6):
        s.set(-10 + i, 1 + i, 10, B("quartz_stairs", facing="east")); s.set(-10 + i, 1 + i, 11, B("quartz_stairs", facing="east"))
        for y in range(2 + i, 6): s.set(-10 + i, y, 10, AIR); s.set(-10 + i, y, 11, AIR)
    s.set(-4, 6, 10, AIR); s.set(-4, 7, 10, AIR); s.set(-4, 6, 11, AIR); s.set(-4, 7, 11, AIR)
    # big mission screen on the north side
    for x in range(-5, 6):
        for y in range(2, 6):
            edge = abs(x) == 5 or y in (2, 5)
            s.set(x, y, -12, B("black_concrete") if edge else (B("cyan_stained_glass") if (x * x + y) % 4 == 0 else B("black_stained_glass")))
    # hanging lights and planters
    for a in range(0, 360, 45):
        r = math.radians(a + 22)
        x, z = round(6 * math.cos(r)), round(6 * math.sin(r))
        s.set(x, 13, z, B("iron_chain", axis="y")); s.set(x, 12, z, B("iron_chain", axis="y")); s.set(x, 11, z, B("pearlescent_froglight"))
    for a in range(10, 360, 40):
        r = math.radians(a)
        x, z = round(14.5 * math.cos(r)), round(14.5 * math.sin(r))
        if math.hypot(x, z) < R - 1:
            s.set(x, 1, z, B("moss_block")); s.set(x, 2, z, B("flowering_azalea"))
    # comms mast through the top
    for y in range(R, R + 10): s.set(0, y, 0, B("iron_bars") if y < R + 9 else B("lightning_rod"))
    s.set(0, R + 4, 1, B("end_rod", facing="south")); s.set(0, R + 4, -1, B("end_rod", facing="north"))

def hydroponics(s, cx, cz):
    R = 11
    dome(s, cx, cz, R, lambda x, z, d: B("mud_bricks") if abs(x) % 4 == 0 else B("smooth_quartz"))
    crops = ["wheat", "carrots", "potatoes", "beetroots"]
    for x in range(-8, 9):
        for z in range(-8, 9):
            if math.hypot(x, z) > 8.6: continue
            if x % 4 == 0:
                if z % 3 == 0: s.set(cx + x, 0, cz + z, B("light_blue_stained_glass"))      # "irrigation" channel look
                continue
            c = crops[(x // 4 + 2) % 4]
            s.set(cx + x, 0, cz + z, B("farmland", moisture=7)); s.set(cx + x, 1, cz + z, B(c, age=3 if c == "beetroots" else 7))
            if abs(z) <= 6 and math.hypot(x, z) < 7.5:                                           # second tier on a rack
                s.set(cx + x, 3, cz + z, B("farmland", moisture=7)); s.set(cx + x, 4, cz + z, B(crops[(x // 4 + 3) % 4], age=3 if crops[(x // 4 + 3) % 4] == "beetroots" else 7))
                if x % 4 in (1, 3) and abs(z) == 6: s.set(cx + x, 1, cz + z, B("iron_bars")); s.set(cx + x, 2, cz + z, B("iron_bars"))
                if x % 4 == 2: s.set(cx + x, 2, cz + z, B("ochre_froglight") if z % 3 == 0 else AIR)
    # living tree in the middle
    for y in range(1, 6): s.set(cx, y, cz, B("stripped_birch_log", axis="y"))
    for x in range(-2, 3):
        for y in range(5, 9):
            for z in range(-2, 3):
                if math.sqrt(x * x + (y - 6.5) ** 2 + z * z) <= 2.4 and s.get(cx + x, y, cz + z) in (AIR, None):
                    s.set(cx + x, y, cz + z, B("flowering_azalea_leaves", persistent=True) if (x + y + z) % 3 else B("azalea_leaves", persistent=True))
    for (x, z) in [(-9, 0), (9, 0)]: s.set(cx + x, 1, cz + z, B("composter", level=4))

def bazaar(s, cx, cz):
    R = 11
    dome(s, cx, cz, R, lambda x, z, d: B("cut_sandstone") if int(d) % 3 == 0 else B("smooth_sandstone"))
    stalls = [("smithing_table", "cyan"), ("blast_furnace", "orange"), ("cartography_table", "white"),
              ("brewing_stand", "light_blue"), ("barrel", "yellow"), ("stonecutter", "lime")]
    for i, (ws, col) in enumerate(stalls):
        a = math.radians(i * 60 + 30)
        ox, oz = math.cos(a), math.sin(a)
        bx, bz = cx + round(7 * ox), cz + round(7 * oz)
        tx, tz = (round(-oz), round(ox))              # tangent
        for t in (-1, 0, 1):
            s.set(bx + tx * t, 1, bz + tz * t, B("stripped_spruce_log", axis="y") if t == 0 else B("spruce_planks"))
            s.set(bx + tx * t + round(ox), 4, bz + tz * t + round(oz), B(f"{col}_wool"))
            s.set(bx + tx * t, 4, bz + tz * t, B(f"{col}_wool"))
        for t in (-2, 2):
            for y in range(1, 4): s.set(bx + tx * t + round(ox), y, bz + tz * t + round(oz), B("spruce_fence"))
        s.set(bx + tx * 0, 2, bz + tz * 0, B(ws) if ws not in ("blast_furnace", "stonecutter") else B(ws, facing=FACE.get((-round(ox), -round(oz)), "north")))
        s.set(bx + tx, 2, bz + tz, B("decorated_pot")); s.set(bx - tx, 2, bz - tz, B("lantern"))
    # central chandelier and benches
    for y in range(6, R - 1): s.set(cx, y, cz, B("iron_chain", axis="y"))
    s.set(cx, 5, cz, B("sea_lantern")); s.set(cx, 4, cz, B("lantern", hanging=True))
    for (dx, dz) in [(2, 0), (-2, 0), (0, 2), (0, -2)]: s.set(cx + dx, 1, cz + dz, B("smooth_quartz_slab", type="bottom"))

def habitat(s, cx, cz):
    R = 11
    dome(s, cx, cz, R, lambda x, z, d: B("oak_planks") if d < 8 else B("smooth_quartz"))
    # mess hall: two long tables with stools, kitchen along the east wall
    for z in (-2, 2):
        for x in range(-4, 5):
            s.set(cx + x, 1, cz + z, B("smooth_quartz_slab", type="top"))
            if x % 2 == 0: s.set(cx + x, 1, cz + z - 1, B("oak_stairs", facing="south")); s.set(cx + x, 1, cz + z + 1, B("oak_stairs", facing="north"))
    for i, k in enumerate(["smoker", "furnace", "barrel", "cauldron", "crafting_table"]):
        s.set(cx + 8, 1, cz - 3 + i, B(k, facing="west") if k in ("smoker", "furnace") else B(k))
        s.set(cx + 8, 3, cz - 3 + i, B("spruce_trapdoor", facing="west", half="top", open="false"))
    # med bay on the west: beds + brewing + white partitions
    for i, z in enumerate((-4, 0, 4)):
        s.set(cx - 8, 1, cz + z, B("white_bed", part="head", facing="west")); s.set(cx - 7, 1, cz + z, B("white_bed", part="foot", facing="west"))
        s.set(cx - 8, 1, cz + z + 1, B("white_stained_glass_pane")); s.set(cx - 7, 1, cz + z + 1, B("white_stained_glass_pane"))
    s.set(cx - 6, 1, cz + 6, B("brewing_stand")); s.set(cx - 5, 1, cz + 6, B("white_concrete"))
    for (dx, dz) in [(0, -7), (0, 7)]: s.set(cx + dx, 6, cz + dz, B("pearlescent_froglight"))
    # stairs down to the underground quarters (Artemis-style: the city continues below)
    for i in range(6):
        for w in (0, 1):
            s.set(cx - 2 + w, -i, cz - 7 + i, B("quartz_stairs", facing="south"))
            for y in range(-i + 1, 1): s.set(cx - 2 + w, y, cz - 7 + i, AIR)
    # underground level y=-7..-1 : corridor + 8 bunk rooms + lounge
    s.box(cx - 9, -8, cz - 8, cx + 9, -1, cz + 8, B("white_concrete"))
    s.box(cx - 8, -7, cz - 7, cx + 8, -2, cz + 7, AIR)
    s.box(cx - 8, -8, cz - 7, cx + 8, -8, cz + 7, B("smooth_quartz"))
    for x in range(-8, 9):
        s.set(cx + x, -8, cz, B("light_gray_concrete"))
        if x % 4 == 0: s.set(cx + x, -1, cz, LIGHT)
    for k, x0 in enumerate(range(-8, 9, 4)):
        for side in (-1, 1):
            if k == 4: continue
            zw = cz + side * 2
            for x in range(x0, x0 + 5): s.set(cx + x, -7, zw, B("white_concrete")); s.set(cx + x, -6, zw, B("white_concrete")); s.set(cx + x, -5, zw, B("white_concrete"))
            s.set(cx + x0 + 2, -7, zw, AIR); s.set(cx + x0 + 2, -6, zw, AIR)
            for y in range(-7, -1): s.set(cx + x0, y, cz + side * 3, B("white_concrete")); s.set(cx + x0, y, cz + side * 7, B("white_concrete"))
            bz = cz + side * 5
            s.set(cx + x0 + 1, -7, bz, B("light_blue_bed", part="head", facing="west")); s.set(cx + x0 + 2, -7, bz, B("light_blue_bed", part="foot", facing="west"))
            s.set(cx + x0 + 3, -7, bz + side, B("barrel")); s.set(cx + x0 + 1, -4, bz, B("pearlescent_froglight"))
    s.set(cx - 2, -7, cz - 1, B("air"))

def hangar(s, cx, cz):
    R = 13
    dome(s, cx, cz, R, lambda x, z, d: (B("yellow_concrete") if (int(math.degrees(math.atan2(z, x))) // 10) % 2 else B("black_concrete")) if 9 <= d <= 10 else B("gray_concrete"))
    # landing pad in the middle
    for x in range(-6, 7):
        for z in range(-6, 7):
            d = math.hypot(x, z)
            if d <= 6.3: s.set(cx + x, 0, cz + z, B("polished_andesite") if d < 5.3 else B("white_concrete"))
    for (x, z) in [(-5, -5), (5, -5), (-5, 5), (5, 5)]: s.set(cx + x, 0, cz + z, LIGHT)
    # parked rover
    for x in range(-2, 3):
        for z in range(-1, 2):
            s.set(cx + x, 2, cz - 9 + z, B("white_concrete"))
    for (x, z) in [(-2, -1), (2, -1), (-2, 1), (2, 1)]: s.set(cx + x, 1, cz - 9 + z, B("black_concrete"))
    s.set(cx + 1, 3, cz - 9, B("light_blue_stained_glass")); s.set(cx + 2, 3, cz - 9, B("light_blue_stained_glass")); s.set(cx - 2, 3, cz - 9, B("lightning_rod"))
    # crates, tool wall
    for (x, z, h) in [(-9, 4, 2), (-9, 6, 1), (-8, 7, 3), (-10, 2, 1)]:
        for y in range(1, h + 1): s.set(cx + x, y, cz + z, B("barrel") if y % 2 else B("stripped_dark_oak_wood", axis="y"))
    s.set(cx + 9, 1, cz + 4, B("anvil", facing="north")); s.set(cx + 9, 1, cz + 5, B("grindstone", face="floor", facing="north")); s.set(cx + 9, 1, cz + 6, B("smithing_table"))

# ------------------------------------------------------------------ exterior
def airlock(s, x_out):
    """west airlock building at x_out..x_out-6, doors on its west face, hazard floor, beacons"""
    for x in range(x_out - 6, x_out + 1):
        for z in range(-3, 4):
            for y in range(-1, 6):
                edge = x in (x_out - 6, x_out) or abs(z) == 3 or y in (-1, 5)
                s.set(x, y, z, (B("yellow_concrete") if (x + z) % 2 else B("black_concrete")) if (y == 0 and not edge) else (FRAME2 if edge else AIR))
                if y == 0 and edge: s.set(x, y, z, FRAME2)
    for x in (x_out - 6, x_out - 3):
        if x == x_out - 3:
            for z in range(-2, 3):
                for y in range(1, 5): s.set(x, y, z, FRAME2)
        s.set(x, 1, 0, B("iron_door", facing="west", half="lower", hinge="left", open=False, powered=False))
        s.set(x, 2, 0, B("iron_door", facing="west", half="upper", hinge="left", open=False, powered=False))
        s.set(x - 1, 2, 1, B("polished_blackstone_button", face="wall", facing="west")); s.set(x + 1, 2, 1, B("polished_blackstone_button", face="wall", facing="east"))
        if s.get(x - 1, 2, 1) and x - 1 < x_out - 6: pass
    s.set(x_out, 1, 0, AIR); s.set(x_out, 2, 0, AIR)
    s.set(x_out - 1, 4, 0, B("red_stained_glass")); s.set(x_out - 4, 4, 0, LIGHT)
    for z in (-5, 5):
        for y in range(1, 6): s.set(x_out - 6, y, z, FRAME)
        s.set(x_out - 6, 6, z, B("sea_lantern")); s.set(x_out - 6, 7, z, B("end_rod", facing="up"))
    for i in range(1, 6):                                    # lit path leading away from the door
        for z in (-3, 3):
            s.set(x_out - 6 - i * 5, 1, z, FRAME); s.set(x_out - 6 - i * 5, 2, z, B("end_rod", facing="up"))

def landing_pad(s, cx, cz):
    for x in range(-10, 11):
        for z in range(-10, 11):
            d = max(abs(x) * 0.87 + abs(z) * 0.5, abs(z))     # hexagon
            if d > 10: continue
            s.set(cx + x, 0, cz + z, B("yellow_concrete") if 9 <= d <= 10 and (x + z) % 3 else (B("polished_andesite") if d < 9 else B("black_concrete")))
            if d > 9.4 and (x * 5 + z) % 7 == 0: s.set(cx + x, 1, cz + z, B("end_rod", facing="up"))
            for y in range(1, 6):
                if s.get(cx + x, y, cz + z) != B("end_rod", facing="up"): s.set(cx + x, y, cz + z, AIR)
    for (x, z) in [(-1, -3), (-1, -2), (-1, -1), (-1, 0), (-1, 1), (-1, 2), (-1, 3), (3, -3), (3, -2), (3, -1), (3, 0), (3, 1), (3, 2), (3, 3), (0, 0), (1, 0), (2, 0)]:
        s.set(cx + x - 1, 0, cz + z, B("white_concrete"))  # big H
    # parked lander (decor) on the pad's corner
    lx, lz = cx + 5, cz - 5
    for (dx, dz) in [(-2, -2), (2, -2), (-2, 2), (2, 2)]:
        s.set(lx + dx, 1, lz + dz, B("iron_bars")); s.set(lx + dx, 2, lz + dz, B("iron_bars"))
    for x in range(-2, 3):
        for z in range(-2, 3):
            if abs(x) + abs(z) <= 3:
                s.set(lx + x, 3, lz + z, B("white_concrete")); s.set(lx + x, 4, lz + z, B("gold_block") if abs(x) + abs(z) == 3 else B("white_concrete"))
    for x in range(-1, 2):
        for z in range(-1, 2): s.set(lx + x, 5, lz + z, B("light_gray_concrete"))
    s.set(lx, 6, lz, B("light_blue_stained_glass")); s.set(lx, 7, lz, B("lightning_rod")); s.set(lx, 2, lz, B("blast_furnace", facing="north"))

def comms_tower(s, cx, cz, H=24):
    for y in range(1, H):
        for (dx, dz) in [(-1, -1), (1, -1), (-1, 1), (1, 1)]: s.set(cx + dx, y, cz + dz, B("iron_bars"))
        if y % 4 == 0:
            for (dx, dz) in [(0, -1), (0, 1), (-1, 0), (1, 0)]: s.set(cx + dx, y, cz + dz, B("iron_chain", axis="x" if dz else "z"))
    s.set(cx, H, cz, FRAME)
    # dish (bowl tilted toward Earth-ish, made of slabs)
    for x in range(-4, 5):
        for z in range(-4, 5):
            d = math.hypot(x, z)
            if d <= 4.3:
                y = H + 1 + int(d * d / 7)
                s.set(cx + x, y, cz + z, B("smooth_quartz_slab", type="bottom") if d > 1 else B("iron_block"))
    s.set(cx, H + 2, cz, B("lightning_rod")); s.set(cx, H + 3, cz, B("red_stained_glass")); s.set(cx, H - 1, cz, B("redstone_block"))
    for y in range(0, -3, -1): s.box(cx - 2, y, cz - 2, cx + 2, y, cz + 2, B("polished_basalt"))

def solar_field(s, x0, z0, rows=5, length=11):
    for r in range(rows):
        z = z0 + r * 4
        for i in range(length):
            x = x0 + i
            s.set(x, 1, z, B("iron_bars")) if i % 3 == 0 else None
            s.set(x, 2, z, B("daylight_detector")); s.set(x, 2, z + 1, B("daylight_detector")); s.set(x, 3, z + 1, B("daylight_detector", inverted=True)) if False else None
            s.set(x, 1, z + 1, B("smooth_stone_slab", type="top"))

def fuel_tanks(s, cx, cz):
    for k, (dx, dz) in enumerate([(0, 0), (6, 0), (3, 5)]):
        for y in range(1, 9):
            for x in range(-2, 3):
                for z in range(-2, 3):
                    if math.hypot(x, z) <= 2.3:
                        s.set(cx + dx + x, y, cz + dz + z, B("orange_concrete") if y in (3, 6) else B("white_concrete"))
        s.set(cx + dx, 9, cz + dz, B("iron_block")); s.set(cx + dx, 10, cz + dz, B("lightning_rod"))
    for x in range(0, 7): s.set(cx + x, 2, cz - 3, B("iron_bars"))

def containers(s, cx, cz):
    cols = ["orange", "cyan", "white", "red", "blue"]
    for k, (dx, dz, dy) in enumerate([(0, 0, 0), (0, 4, 0), (0, 0, 3), (6, 1, 0), (6, 5, 0)]):
        c = cols[k % len(cols)]
        for x in range(0, 5):
            for z in range(0, 3):
                for y in range(1, 4):
                    s.set(cx + dx + x, y + dy, cz + dz + z, B(f"{c}_concrete") if (x not in (0, 4)) else B("iron_block"))

def letters(s, text, x0, z0):
    font = {"S": ["01111", "10000", "01110", "00001", "11110"], "E": ["11111", "10000", "11110", "10000", "11111"],
            "L": ["10000", "10000", "10000", "10000", "11111"], "N": ["10001", "11001", "10101", "10011", "10001"]}
    for k, ch in enumerate(text):
        for r, row in enumerate(font[ch]):
            for c, v in enumerate(row):
                if v == "1":
                    for sx in range(2):
                        for sz in range(2): s.set(x0 + (k * 6 + c) * 2 + sx, 0, z0 + r * 2 + sz, LIGHT)

# ------------------------------------------------------------------ assemble
def build():
    s = Site()
    plaza(s, 58)
    command_dome(s)
    hydroponics(s, 0, -34)
    bazaar(s, 34, 0)
    habitat(s, 0, 34)
    hangar(s, -37, 0)
    corridor(s, 0, -15, 0, -24); corridor(s, 15, 0, 24, 0); corridor(s, 0, 15, 0, 24); corridor(s, -15, 0, -25, 0)
    corridor(s, -50, 0, -56, 0)
    airlock(s, -57)
    landing_pad(s, 32, -32)
    comms_tower(s, 26, 26)
    solar_field(s, -50, -40, rows=5, length=13); solar_field(s, -50, 22, rows=5, length=13)
    fuel_tanks(s, -24, -16)
    containers(s, -27, 14)
    letters(s, "SELENE", -32, 46)
    return s.b

if __name__ == "__main__":
    b = build(); print(len(b))
