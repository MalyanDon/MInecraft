"""Burj Khalifa, Sydney Opera House, Empire State Building, Petronas Towers.
Sydney Opera House is 1:1. The three skyscrapers are taller than Minecraft's 384-block build height, so they are scaled
just enough to fit (factor in each description)."""
import math, sys, os
import numpy as np
sys.path.insert(0, os.path.dirname(__file__))
from vox import Build, reg_octagon

def floors(B, x0, x1, z0, z1, y0, y1, step, mask_fn, mat):
    for y in np.arange(y0, y1, step):
        B.mask(x0, x1, y, y + 1, z0, z1, mask_fn, mat, only=["air"])

# ============================================================================ BURJ KHALIFA
def burj():
    s = 368 / 828
    B = Build("Burj Khalifa (1:2.25)", (90, 372, 90), origin=(45, 0, 45), desc="Burj Khalifa, Dubai - 828 m scaled 1:2.25 (368 blocks) to fit the build height")
    GL, FIN, CORE, BASE = "light_blue_stained_glass", "iron_block", "light_gray_stained_glass", "polished_andesite"
    B.box(-44, 44, 0, 1, -44, 44, "smooth_stone"); B.cyl(0, 0, 40, 0, 1, "water", inner=30); B.cyl(0, 0, 44, 0, 1, "grass_block", inner=40)
    dirs = [math.radians(a) for a in (90, 210, 330)]
    top_struct = 585 * s                                         # top of the occupied building; spire above
    # each wing steps back in turn (spiral of setbacks): 9 setbacks per wing
    def wing_len(k, y):
        steps = 9; frac = y / (top_struct * 0.95)
        n = np.floor(frac * steps + k / 3.0)
        return np.clip(31 - n * 2.6, 7.5, 31)
    def body(X, Y, Z):
        r = np.sqrt(X * X + Z * Z)
        k = r <= 8.5 * (1 - Y / (top_struct * 1.35))               # hexagonal-ish core
        for i, a in enumerate(dirs):
            u = X * math.cos(a) + Z * math.sin(a); v = -X * math.sin(a) + Z * math.cos(a)
            L = wing_len(i, Y)
            w = 6.8 - 2.2 * np.clip(Y / top_struct, 0, 1)
            wing = (u >= 0) & (u <= L) & (np.abs(v) <= w) | ((u - L) ** 2 + v * v <= w * w)
            k |= wing
        return k & (Y < top_struct)
    B.mask(-44, 44, 1, top_struct + 1, -44, 44, body, GL)
    # vertical stainless fins every 2 blocks + horizontal bands at each setback
    B.mask(-44, 44, 1, top_struct + 1, -44, 44, lambda X, Y, Z: body(X, Y, Z) & ((np.floor(X) + np.floor(Z)) % 3 == 0), FIN, only=[GL])
    B.mask(-44, 44, 1, top_struct + 1, -44, 44, lambda X, Y, Z: body(X, Y, Z) & (np.floor(Y) % 11 == 0), CORE, only=[GL, FIN])
    # hollow the inside, keep a floor every 6 blocks
    inner = lambda X, Y, Z: body(X + 0 * Y, Y, Z) & body(X * 1.0, Y, Z) & (np.sqrt(X * X + Z * Z) > 0)
    def hollow(X, Y, Z):
        e = np.ones(np.broadcast_shapes(X.shape, Y.shape, Z.shape), bool)
        for dx, dz in ((1.5, 0), (-1.5, 0), (0, 1.5), (0, -1.5)):
            e &= body(X + dx, Y, Z + dz)
        return e & (Y > 2) & (np.floor(Y) % 6 != 0)
    B.mask(-44, 44, 1, top_struct, -44, 44, hollow, "air")
    # spire: tapering, with service rings
    B.revolve(0, 0, top_struct, 368 - top_struct, lambda t: 3.2 * (1 - t) ** 1.2 + 0.5, FIN)
    for y in range(int(top_struct) + 6, 360, 9): B.cyl(0, 0, 3.5 * (1 - (y - top_struct) / (368 - top_struct)) + 1.0, y, y + 1, CORE)
    B.box(-0.5, 0.5, 360, 368, -0.5, 0.5, FIN)
    B.box(-12, 12, 1, 6, -12, 12, BASE, only=["air"])                        # entrance podium
    return B

# ============================================================================ SYDNEY OPERA HOUSE
def opera():
    """1:1. Podium 183 x 120 m of pink granite with the Monumental Steps; Concert Hall (west) and Joan Sutherland Theatre
    (east) each under nested shells - highest 67 m - facing the harbour, amber glass walls in the shell mouths;
    Bennelong restaurant shells on the south-west. Harbour water on three sides."""
    B = Build("Sydney Opera House (1:1)", (210, 72, 170), origin=(105, 3, 75), desc="Sydney Opera House - real size")
    POD, POD2, T1, T2, GLS = "polished_granite", "granite", "white_concrete", "smooth_quartz", "orange_stained_glass"
    B.box(-105, 105, -3, 0, -75, 95, "water")
    B.box(-20, 20, -3, 0, 70, 95, "smooth_stone")                                # Macquarie St forecourt (south)
    PH = 6.0
    def podium(X, Y, Z):
        # tapering toward the harbour (north = -z)
        w = 60 + (Z + 75) * 0.05
        return (np.abs(X) <= w) & (Z >= -80) & (Z <= 70)
    B.mask(-90, 90, -2, PH, -81, 71, podium, POD)
    B.mask(-90, 90, PH - 1, PH, -81, 71, podium, POD2)
    for k in range(10):                                                          # Monumental Steps (south)
        B.box(-44, 44, PH - 1 - k * 0.6, PH - k * 0.6, 70 + k, 71 + k, "polished_granite")
    def shell(cx, z_back, z_front, h_front, hw, facing=-1, base=PH, thick=1.3):
        L = abs(z_front - z_back)
        def surf(X, Y, Z):
            t = np.clip((Z - z_back) / (z_front - z_back), 0, 1)
            inside_t = ((Z - z_back) * np.sign(z_front - z_back) >= 0) & ((Z - z_front) * np.sign(z_front - z_back) <= 0)
            ridge = base + 6 + (h_front - base - 6) * t ** 1.6
            W = hw * (0.55 + 0.45 * t)
            v = (X - cx) / W
            Hn = (ridge - base) / W; c = (Hn * Hn - 1) / 2
            ys = base + W * np.sqrt(np.maximum(0, (1 + c) ** 2 - (np.minimum(np.abs(v), 1) + c) ** 2))   # pointed (two-centred) sail
            k = inside_t & (np.abs(v) <= 1) & (Y <= ys) & (Y >= ys - thick)
            return k
        def mouth(X, Y, Z):
            v = (X - cx) / hw
            Hn = (h_front - base) / hw; c = (Hn * Hn - 1) / 2
            ys = base + hw * np.sqrt(np.maximum(0, (1 + c) ** 2 - (np.minimum(np.abs(v), 1) + c) ** 2))
            return (np.abs(Z - z_front) < 0.6) & (np.abs(v) <= 1) & (Y <= ys - thick) & (Y >= base)
        x0, x1 = cx - hw - 1, cx + hw + 1
        z0, z1 = min(z_back, z_front) - 1, max(z_back, z_front) + 1
        B.mask(x0, x1, base, h_front + 2, z0, z1, surf, T1)
        B.mask(x0, x1, base, h_front + 2, z0, z1, lambda X, Y, Z: surf(X, Y, Z) & (((np.floor(X) + np.floor(Y * 0.7) + np.floor(Z)) % 2) == 0), T2, only=[T1])
        B.mask(x0, x1, base, h_front + 2, z0, z1, mouth, GLS)
    # Concert Hall (west, x ~ -28) and Theatre (east, x ~ +30): three nested shells facing north + one facing south
    for cx, scale in ((-28, 1.0), (31, 0.86)):
        shell(cx, 10, -62, 67 * scale + PH * 0, 21 * scale)
        shell(cx, 26, -30, 57 * scale, 20 * scale)
        shell(cx, 40, 0, 45 * scale, 18 * scale)
        shell(cx, 6, 44, 36 * scale, 16 * scale)                                 # rear shell facing south
        B.mask(cx - 22, cx + 22, PH, PH + 4, -62, 44, lambda X, Y, Z, cx=cx, sc=scale: np.abs(X - cx) < 15 * sc, "polished_granite", only=["air"])   # hall body
    # Bennelong restaurant (south-west)
    shell(-62, 60, 38, 24, 10); shell(-62, 52, 62, 18, 8)
    # forecourt lamps + harbour railing
    for z in range(-70, 60, 10):
        for x in (-80, 80):
            B.box(x - 0.5, x + 0.5, PH, PH + 1, z - 0.5, z + 0.5, "iron_bars")
    return B

# ============================================================================ EMPIRE STATE BUILDING
def empire_state():
    s = 0.85
    B = Build("Empire State Building (1:1.18)", (120, 380, 60), origin=(60, 0, 30), desc="Empire State Building, New York - 443 m scaled 1:1.18 (376 blocks) to fit the build height")
    LS, WIN, SP, CROWN, LIT = "smooth_stone", "gray_stained_glass", "light_gray_concrete", "smooth_quartz", "sea_lantern"
    def tier(w, d, y0, y1):
        B.boxc(0, 0, w, d, y0, y1, LS)
        # window columns: alternating limestone piers and glass/spandrel strips
        def pat(X, Y, Z, w=w, d=d):
            onx = (np.abs(np.abs(X) - w / 2) < 0.6); onz = (np.abs(np.abs(Z) - d / 2) < 0.6)
            col = ((np.floor(X) % 3 == 1) & onz) | ((np.floor(Z) % 3 == 1) & onx)
            return col & (np.floor(Y) % 3 != 0)
        B.mask(-w / 2 - 1, w / 2 + 1, y0 + 1, y1 - 1, -d / 2 - 1, d / 2 + 1, pat, WIN)
        B.mask(-w / 2 - 1, w / 2 + 1, y0 + 1, y1 - 1, -d / 2 - 1, d / 2 + 1, lambda X, Y, Z: pat(X, Y + 1, Z) & (np.floor(Y) % 3 == 0) & False, SP)
        B.boxc(0, 0, w - 2, d - 2, y0 + 1, y1 - 1, "air")
        for y in range(int(y0) + 4, int(y1), 4): B.boxc(0, 0, w - 2, d - 2, y, y + 1, SP)
    tier(110, 50, 0, 22)                     # 5-storey base
    tier(94, 44, 22, 60)
    tier(78, 40, 60, 90)
    tier(58, 36, 90, 102)
    tier(50, 34, 102, 270)                   # the great shaft
    # the 6th-floor wings' vertical spines (the famous pier lines)
    for x in range(-24, 25, 6):
        for zz in (-17.5, 17.5): B.box(x - 0.5, x + 0.5, 102, 270, zz - 0.5, zz + 0.5, CROWN)
    tier(42, 28, 270, 276); tier(34, 22, 276, 282); tier(26, 18, 282, 288)
    # observatory (86th) and the Art Deco mooring mast with its lit crown bands
    B.boxc(0, 0, 22, 16, 288, 290, CROWN); B.boxc(0, 0, 23, 17, 290, 291.5, "iron_bars"); B.boxc(0, 0, 21, 15, 290, 291.5, "air")
    for y0, r in ((291.5, 8.5), (300, 7.0), (308, 5.6), (314, 4.4)):
        B.poly_prism(reg_octagon(0, 0, r), y0, y0 + 8 if y0 < 314 else y0 + 9, CROWN)
        B.poly_prism(reg_octagon(0, 0, r + 0.4), y0 + 6.5, y0 + 7.5, LIT)
        for k in range(8):
            a = math.pi / 8 + k * math.pi / 4
            B.box(r * math.cos(a) - 0.5, r * math.cos(a) + 0.5, y0 + 1, y0 + 6, r * math.sin(a) - 0.5, r * math.sin(a) + 0.5, WIN, only=[CROWN])
    B.revolve(0, 0, 323, 9, lambda t: 3.4 * (1 - t) + 1.1, "iron_block")
    B.box(-1, 1, 332, 340, -1, 1, "iron_block")
    B.box(-0.5, 0.5, 340, 376, -0.5, 0.5, "iron_block")
    B.box(-0.5, 0.5, 370, 372, -0.5, 0.5, "redstone_lamp[lit=true]")
    # entrance (5th Avenue, west) with the canopy
    B.box(-56, -55, 1, 9, -6, 6, "air"); B.box(-58, -55, 9, 10, -7, 7, "polished_blackstone")
    return B

# ============================================================================ PETRONAS TOWERS
def petronas():
    s = 375 / 451.9
    B = Build("Petronas Twin Towers (1:1.2)", (110, 380, 60), origin=(55, 0, 30), desc="Petronas Towers, Kuala Lumpur - 451.9 m scaled 1:1.2 (375 blocks) to fit the build height")
    ST, GL, GL2, PIN = "iron_block", "light_gray_stained_glass", "gray_stained_glass", "iron_block"
    B.box(-55, 55, 0, 1, -30, 30, "smooth_stone")
    sep = 24                                                     # tower centres at x = +-24 (58.4 m * 0.83 / 2)
    def star(X, Z, R):
        """8-pointed star (two squares) with circular infill between the points (the tower plan)"""
        sq1 = np.maximum(np.abs(X), np.abs(Z)) <= R * 0.78
        u = (X + Z) / math.sqrt(2); v = (X - Z) / math.sqrt(2)
        sq2 = np.maximum(np.abs(u), np.abs(v)) <= R * 0.78
        circ = X * X + Z * Z <= (R * 0.86) ** 2
        return sq1 | sq2 | circ
    tiers = [(0, 300, 19.0), (300, 312, 16.5), (312, 322, 14.0), (322, 330, 11.5), (330, 336, 9.0), (336, 342, 7.0)]
    for side in (-1, 1):
        cx = side * sep
        for (y0, y1, R) in tiers:
            B.mask(cx - 20, cx + 20, y0 + 1, y1 + 1, -20, 20, lambda X, Y, Z, R=R: star(X - cx, Z, R) & ~star(X - cx, Z, R - 1.2), GL)
            B.mask(cx - 20, cx + 20, y0 + 1, y1 + 1, -20, 20, lambda X, Y, Z, R=R: star(X - cx, Z, R) & ~star(X - cx, Z, R - 1.2) & (np.floor(Y) % 3 == 0), ST)
            B.mask(cx - 20, cx + 20, y0 + 1, y1 + 1, -20, 20, lambda X, Y, Z, R=R: star(X - cx, Z, R) & ~star(X - cx, Z, R - 1.2) & (np.floor(Y) % 3 == 1) & ((np.floor(X) + np.floor(Z)) % 4 == 0), GL2, only=[GL])
            for y in range(int(y0) + 8, int(y1), 8):
                B.mask(cx - 20, cx + 20, y, y + 1, -20, 20, lambda X, Y, Z, R=R: star(X - cx, Z, R - 1.2), "smooth_stone")
        # pinnacle with rings and the "ball and spike"
        B.revolve(cx, 0, 342, 30, lambda t: 3.0 * (1 - t) ** 1.3 + 0.4, PIN)
        for y in range(344, 368, 4): B.cyl(cx, 0, 3.4 * (1 - (y - 342) / 30) + 0.9, y, y + 1, GL)
        B.sphere(cx, 352, 0, 2.1, PIN)
        B.box(cx - 0.5, cx + 0.5, 368, 376, -0.5, 0.5, PIN)
        # podium (Suria KLCC) stub
        B.box(cx - 22, cx + 22, 1, 8, -22, 22, "light_gray_concrete", only=["air"])
    # the double-deck Skybridge at floors 41-42 (scaled ~141 m) with its inverted-V legs
    yb = 141
    B.box(-sep + 16, sep - 16, yb, yb + 5, -2.5, 2.5, GL2); B.box(-sep + 16, sep - 16, yb, yb + 1, -2.5, 2.5, ST); B.box(-sep + 16, sep - 16, yb + 4, yb + 5, -2.5, 2.5, ST)
    for s_ in (-1, 1):
        B.line((s_ * (sep - 16), 120, 0), (0, yb, 0), 0.7, ST)
    return B

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "."
    which = sys.argv[2:] or ["burj", "opera", "empire", "petronas"]
    names = {"burj": (burj, "Burj_Khalifa"), "opera": (opera, "Sydney_Opera_House"), "empire": (empire_state, "Empire_State_Building"), "petronas": (petronas, "Petronas_Towers")}
    for w in which:
        fn, name = names[w]
        B = fn(); B.save_npz(os.path.join(out, name + ".npz")); B.save_litematic(os.path.join(out, name + ".litematic"))
        print(name, B.g.shape, sum(B.count().values()), "blocks", flush=True)
