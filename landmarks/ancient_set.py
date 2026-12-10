"""Great Pyramid of Giza, Great Sphinx, Parthenon, Stonehenge - 1 block = 1 m, as they stand today."""
import math, sys, os
import numpy as np
sys.path.insert(0, os.path.dirname(__file__))
from vox import Build, reg_octagon

def noise3(X, Y, Z, s=1.0):
    return (np.sin(X * 0.71 * s + Y * 0.13) + np.sin(Z * 0.63 * s - Y * 0.29) + np.sin((X + Z) * 0.37 * s + Y * 0.53)) / 3

# ============================================================================ GREAT PYRAMID
def pyramid():
    """Khufu: 230.3 m base, 138.5 m today (146.6 m originally); casing gone so the stepped core shows.
    Hollow (4 m skin) with the real interior: entrance and descending passage, ascending passage, Grand Gallery,
    Queen's Chamber, King's Chamber with relieving chambers, subterranean chamber stub."""
    B = Build("Great Pyramid of Giza (1:1)", (240, 142, 240), origin=(120, 2, 120), desc="Pyramid of Khufu - real size, 138.5 m as it stands today")
    S, S2, CUT, GR = "smooth_sandstone", "sandstone", "cut_sandstone", "polished_granite"
    B.box(-120, 120, -2, 0, -120, 120, "sand")
    half = 115.15; slope = 1.272
    def body(X, Y, Z):
        w = half - Y / slope
        return (np.maximum(np.abs(X), np.abs(Z)) <= w) & (Y >= 0) & (Y < 138.5)
    def inner(X, Y, Z):
        w = half - Y / slope - 4.0
        return (np.maximum(np.abs(X), np.abs(Z)) <= w) & (Y >= 1) & (Y < 134)
    B.mask(-117, 117, 0, 139, -117, 117, body, S)
    B.mask(-117, 117, 0, 139, -117, 117, lambda X, Y, Z: body(X, Y, Z) & (np.floor(Y) % 2 == 1), S2, only=[S])   # course lines
    B.mask(-117, 117, 0, 139, -117, 117, lambda X, Y, Z: body(X, Y, Z) & (noise3(X, Y, Z, 2.0) > 0.62), CUT, only=[S, S2])   # weathering
    B.mask(-117, 117, 0, 139, -117, 117, inner, "air")
    B.box(-5, 5, 138, 139, -5, 5, S)                                     # the flat summit platform
    B.box(-0.5, 0.5, 139, 141, -0.5, 0.5, "oak_fence")                   # survey mast
    # north entrance (17 m up, 7.29 m east of centre line), descending passage at 26.5 degrees
    ex = 7.3
    for t in np.linspace(0, 1, 80):
        y = 17 - t * 47; z = -half + 17 / slope + t * 47 / math.tan(math.radians(26.5))
        if z > -20: break
        B.box(ex - 0.6, ex + 0.6, max(y, -1), y + 1.2, z - 0.6, z + 0.6, "air")
    B.box(ex - 1.5, ex + 1.5, 17, 19, -half + 17 / slope - 2, -half + 17 / slope + 3, CUT)            # chevron gable over the entrance
    B.box(ex - 0.6, ex + 0.6, 17, 18.2, -half + 17 / slope - 2, -half + 17 / slope + 3, "air")
    # interior structures (inside the hollow skin they stand as stone blocks with their rooms)
    # ascending passage + Grand Gallery (47 m long, 8.6 m high, rising at 26 degrees) to the King's Chamber
    gx = ex
    B.line((gx, 21, -30), (gx, 21 + 39 * math.tan(math.radians(26)), 9), 2.4, S)
    B.line((gx, 21, -30), (gx, 21 + 39 * math.tan(math.radians(26)), 9), 0.7, "air")
    g0 = (gx, 21 + 39 * math.tan(math.radians(26)), 9)
    for k in range(48):
        z = 9 + k * math.cos(math.radians(26)); y = g0[1] + k * math.sin(math.radians(26))
        B.box(gx - 2.5, gx + 2.5, y - 1, y + 9.6, z - 0.6, z + 0.6, S)
        for w, h in ((2.1, 2.3), (1.7, 4.6), (1.3, 6.9), (1.0, 8.6)):                   # corbelled vault
            B.box(gx - w / 2 - 0.5, gx + w / 2 + 0.5, y, y + h, z - 0.6, z + 0.6, "air")
    kz = 9 + 47 * math.cos(math.radians(26)) + 4; ky = 43
    B.box(gx - 7, gx + 7, ky - 2, ky + 18, kz - 4, kz + 4, GR)                            # King's Chamber block (granite)
    B.box(gx - 5.24, gx + 5.24, ky, ky + 5.8, kz - 2.6, kz + 2.6, "air")
    B.box(gx - 1.5, gx + 1.5, ky, ky + 1, kz - 0.5, kz + 0.5, GR); B.box(gx - 1.0, gx + 1.0, ky, ky + 1, kz - 0.1, kz + 0.1, GR)   # sarcophagus
    for k in range(5): B.box(gx - 5.24, gx + 5.24, ky + 7 + k * 2.2, ky + 8 + k * 2.2, kz - 2.6, kz + 2.6, "air")   # relieving chambers
    B.mask(gx - 7, gx + 7, ky + 17, ky + 21, kz - 4, kz + 4, lambda X, Y, Z: (Y - (ky + 17)) < 4 - np.abs(X - gx) * 0.6, S)   # gable
    B.box(gx - 0.6, gx + 0.6, ky, ky + 1.2, kz - 4.5, kz - 2.6, "air")
    B.box(gx - 6, gx + 6, 18, 29, -4, 4, S); B.box(gx - 2.6, gx + 2.6, 21, 27.2, -2.9, 2.9, "air")     # Queen's Chamber
    B.box(gx - 0.6, gx + 0.6, 21, 22.2, -30, -2.9, "air")
    for (ax, az) in ((1, 0), (-1, 0)):                                                       # air shafts
        B.line((gx + ax * 5, ky + 2, kz), (gx + ax * 60, ky + 2 + 55 * 0.85, kz), 0.5, "air", only=["air", S, GR])
    return B

# ============================================================================ GREAT SPHINX
def sphinx():
    """73 m long, 20 m high, 19 m wide; recumbent lion with a pharaoh's head (nemes headdress), weathered body,
    paws stretched forward with the Dream Stele between them; set in its quarried enclosure."""
    B = Build("Great Sphinx of Giza (1:1)", (100, 26, 60), origin=(50, 4, 30), desc="Great Sphinx - real size")
    S, S2, CUT, LIME = "smooth_sandstone", "sandstone", "cut_sandstone", "cut_sandstone"
    B.box(-50, 50, -4, 0, -30, 30, "sand")
    B.box(-45, 45, -4, 0, -15, 15, "air"); B.box(-45, 45, -4, -3, -15, 15, "sandstone")               # enclosure floor
    def ell(X, Y, Z, c, r):
        return ((X - c[0]) / r[0]) ** 2 + ((Y - c[1]) / r[1]) ** 2 + ((Z - c[2]) / r[2]) ** 2 <= 1
    # body: head end at -x (east)
    def body(X, Y, Z):
        k = ell(X, Y, Z, (4, 3, 0), (26, 10, 9))                                            # torso
        k |= ell(X, Y, Z, (-15, 5, 0), (10, 12, 8.5))                                       # chest
        k |= ell(X, Y, Z, (22, 3, 0), (10, 9, 9.5))                                         # haunches
        for s in (-1, 1):
            k |= ell(X, Y, Z, (20, 1, s * 7), (9, 6, 3))                                    # back legs folded
            k |= (np.abs(Z - s * 5.5) < 2.0) & (X > -38) & (X < -14) & (Y < 1.5) & (Y > -3)   # fore paws
            k |= ell(X, Y, Z, (-37, -1, s * 5.5), (2, 2.2, 2.2))
        k |= ell(X, Y, Z, (33, 0, 0), (3, 3, 4)) | ((np.abs(Z + 8.5) < 1) & (X > 10) & (X < 34) & (Y < -1.5) & (Y > -3))  # tail curled round
        return k & (Y > -3.5)
    B.mask(-40, 40, -4, 16, -12, 12, body, S)
    B.mask(-40, 40, -4, 16, -12, 12, lambda X, Y, Z: body(X, Y, Z) & ((np.floor(Y) % 3) == 0), LIME, only=[S])     # weathered layers
    B.mask(-40, 40, -4, 16, -12, 12, lambda X, Y, Z: body(X, Y, Z) & (noise3(X, Y, Z, 2.2) > 0.55), S2, only=[S, LIME])
    # neck and head with nemes headdress
    def head(X, Y, Z):
        k = (np.abs(X + 16) < 4.0) & (np.abs(Z) < 4.6) & (Y > 9) & (Y < 15)                 # neck
        k |= (np.abs(X + 19.2) < 2.6) & (np.abs(Z) < 3.2) & (Y > 12) & (Y < 20.5)           # face block
        nemes = (X > -19.0) & (X < -12.5) & (Y > 11) & (Y < 21.5) & (np.abs(Z) < 5.6 - np.maximum(0, (Y - 16.5)) * 0.7)
        lappets = (X > -20.5) & (X < -16.5) & (Y > 9.5) & (Y < 16.5) & (np.abs(Z) > 2.8) & (np.abs(Z) < 4.8)
        return k | nemes | lappets
    B.mask(-24, -10, 9, 22, -7, 7, head, S)
    B.mask(-24, -10, 9, 22, -7, 7, lambda X, Y, Z: head(X, Y, Z) & (X > -18.6) & ((np.floor(Y * 2) % 2) == 0), CUT, only=[S])   # nemes stripes
    B.box(-22.0, -21.0, 17, 18, -2.2, -1.0, "brown_terracotta"); B.box(-22.0, -21.0, 17, 18, 1.0, 2.2, "brown_terracotta")   # eyes
    B.box(-21.9, -21.0, 15, 16, -0.6, 0.6, CUT)                                                        # (eroded) nose
    B.box(-21.7, -21.0, 14, 14.5, -1.5, 1.5, "brown_terracotta")                                      # mouth
    B.box(-21.6, -18, 20, 21, -3.4, 3.4, S)                                                           # top of the headdress
    B.box(-21.2, -19, 10, 13, -1.0, 1.0, S)                                                           # beard stump
    B.box(-14.5, -13.5, 0, 4, -2, 2, "chiseled_sandstone")                                            # Dream Stele
    return B

# ============================================================================ PARTHENON
def parthenon():
    """Doric temple, stylobate 69.5 x 30.9 m, 8 x 17 columns 10.4 m tall, entablature 3.3 m, pediments at both ends.
    Shown as today: roof gone, cella walls only in part, columns and entablature standing."""
    B = Build("Parthenon (1:1)", (86, 24, 48), origin=(43, 2, 24), desc="Parthenon, Athens - real size, as it stands today")
    M, M2, M3, COL = "smooth_quartz", "calcite", "diorite", "quartz_pillar"
    B.box(-43, 43, -2, 0, -24, 24, "stone"); B.box(-43, 43, -1, 0, -24, 24, "coarse_dirt")
    L, W = 69.5 / 2, 30.9 / 2
    for k, h in enumerate((0, 0.55, 1.1)):                                                   # crepidoma (3 steps)
        B.box(-L - 1.6 + k * 0.6, L + 1.6 - k * 0.6, h, h + 0.55, -W - 1.6 + k * 0.6, W + 1.6 - k * 0.6, M2)
    B.box(-L, L, 1.65, 2.0, -W, W, M)
    y0, yc = 2.0, 12.4
    xs = np.linspace(-L + 1.0, L - 1.0, 17); zs = np.linspace(-W + 1.0, W - 1.0, 8)
    def column(cx, cz):
        cx, cz = math.floor(cx) + 0.5, math.floor(cz) + 0.5
        B.revolve(cx, cz, y0, yc - y0, lambda t: 1.25 - 0.22 * t, COL)
        B.box(cx - 1.4, cx + 1.4, yc - 0.6, yc, cz - 1.4, cz + 1.4, M)                           # echinus + abacus
    for x in xs:
        for z in (zs[0], zs[-1]): column(x, z)
    for z in zs[1:-1]:
        for x in (xs[0], xs[-1]): column(x, z)
    # entablature: architrave, frieze (triglyphs and metopes), cornice
    B.box(-L + 0.2, L - 0.2, yc, yc + 1.35, -W + 0.2, W - 0.2, M)
    B.box(-L + 2.6, L - 2.6, yc, yc + 1.35, -W + 2.6, W - 2.6, "air")
    def frieze(X, Y, Z):
        edge = (np.maximum(np.abs(X) / (L - 0.2), np.abs(Z) / (W - 0.2)) <= 1) & ~((np.abs(X) < L - 2.6) & (np.abs(Z) < W - 2.6))
        return edge
    B.mask(-L, L, yc + 1.35, yc + 2.7, -W, W, frieze, M)
    B.mask(-L, L, yc + 1.35, yc + 2.7, -W, W, lambda X, Y, Z: frieze(X, Y, Z) & (((np.floor(X + 100) % 2) == 0) & (np.abs(np.abs(Z) - (W - 0.7)) < 0.6) | ((np.floor(Z + 100) % 2) == 0) & (np.abs(np.abs(X) - (L - 0.7)) < 0.6)), M3, only=[M])
    B.box(-L - 0.4, L + 0.4, yc + 2.7, yc + 3.3, -W - 0.4, W + 0.4, M2)
    B.box(-L + 2.0, L - 2.0, yc + 2.7, yc + 3.3, -W + 2.0, W - 2.0, "air")
    # pediments (east and west), the east one with its few remaining figures
    for s in (-1, 1):
        def ped(X, Y, Z, s=s):
            return (np.abs(X - s * (L - 1.2)) < 1.2) & (Y - (yc + 3.3) < (W + 0.4 - np.abs(Z)) * math.tan(math.radians(13.5)))
        B.mask(-L - 1, L + 1, yc + 3.3, yc + 8, -W - 1, W + 1, ped, M)
        B.mask(-L - 1, L + 1, yc + 3.3, yc + 9, -W - 1, W + 1, lambda X, Y, Z, s=s: (np.abs(X - s * (L - 0.2)) < 0.5) & (np.abs((Y - (yc + 3.3)) - (W + 0.4 - np.abs(Z)) * math.tan(math.radians(13.5))) < 0.6), M2)
    for z in (-9, -6, 5, 8):
        B.box(L - 1.6, L - 0.8, yc + 3.3, yc + 5.3, z - 0.5, z + 0.5, M3)
    # what is left of the cella (naos) walls and the inner porch columns
    B.box(-23, 23, y0, y0 + 6, -9.8, -8.8, M2); B.box(-23, -8, y0, y0 + 9, 8.8, 9.8, M2)
    B.box(14, 23, y0, y0 + 4, 8.8, 9.8, M2)
    for z in np.linspace(-7.5, 7.5, 6):
        for x in (-26, 26):
            B.revolve(math.floor(x) + 0.5, math.floor(z) + 0.5, y0, 9.5, lambda t: 1.0 - 0.15 * t, COL)
    # scaffolding and crane of the ongoing restoration, on the west end
    for z in range(-12, 13, 4):
        B.box(-L - 3.5, -L - 3, 0, 16, z - 0.25, z + 0.25, "iron_bars")
    for y in range(4, 17, 4): B.box(-L - 3.5, -L - 3, y, y + 0.5, -12, 12, "iron_bars")
    return B

# ============================================================================ STONEHENGE
def stonehenge():
    """Sarsen circle (33 m, 30 uprights, lintels), inner horseshoe of five trilithons, bluestone circle and horseshoe,
    Altar Stone, Slaughter Stone, Heel Stone, Avenue, ditch and bank (110 m). Present-day state with fallen stones."""
    B = Build("Stonehenge (1:1)", (124, 12, 150), origin=(62, 3, 62), desc="Stonehenge - real size, present-day state")
    SAR, SAR2, BLU, LICH = "andesite", "tuff", "deepslate_bricks", "mossy_cobblestone"
    B.box(-62, 62, -3, 0, -62, 88, "dirt"); B.box(-62, 62, -1, 0, -62, 88, "grass_block")
    B.cyl(0, 0, 57, -1, 0, "dirt_path", inner=53); B.cyl(0, 0, 60, 0, 1, "grass_block", inner=57)    # ditch + bank
    axis = math.radians(50)                                                                          # midsummer sunrise axis (NE)
    ux, uz = math.sin(axis), -math.cos(axis)
    for t in range(56, 88, 2):                                                                       # the Avenue
        for o in (-6, 6):
            B.box(ux * t + o * uz - 1, ux * t + o * uz + 1, 0, 1, uz * t - o * ux - 1, uz * t - o * ux + 1, "grass_block")
    def stone(cx, cz, ang, w, d, h, mat, lean=0.0, fallen=False, y0=0):
        ca, sa = math.cos(ang), math.sin(ang)
        if fallen:
            def m(X, Y, Z):
                u = (X - cx) * ca + (Z - cz) * sa; v = -(X - cx) * sa + (Z - cz) * ca
                return (np.abs(u) < w / 2) & (v > 0) & (v < h) & (Y >= y0) & (Y < y0 + d) & (noise3(X, Y, Z, 3) > -0.8)
            B.mask(cx - h - 2, cx + h + 2, y0, y0 + d + 1, cz - h - 2, cz + h + 2, m, mat)
        else:
            def m(X, Y, Z):
                u = (X - cx) * ca + (Z - cz) * sa; v = -(X - cx) * sa + (Z - cz) * ca - lean * (Y - y0)
                taper = 1 - 0.12 * (Y - y0) / h
                return (np.abs(u) < w / 2 * taper) & (np.abs(v) < d / 2) & (Y >= y0) & (Y < y0 + h)
            B.mask(cx - w - 2, cx + w + 2, y0, y0 + h + 1, cz - w - 2, cz + w + 2, m, mat)
    # sarsen circle: which uprights stand and which lintels survive (as today, NE arc best preserved)
    standing = {0, 1, 2, 3, 4, 5, 6, 7, 10, 11, 16, 21, 23, 27, 28, 29, 30} - {30}
    lintels = {(29, 0), (0, 1), (1, 2), (2, 3), (3, 4), (4, 5), (6, 7), (27, 28), (10, 11)}
    R = 15.6
    for k in range(30):
        a = axis + k * 2 * math.pi / 30
        x, z = R * math.sin(a), -R * math.cos(a)
        if k in standing or k in (29,):
            stone(x, z, a, 2.1, 1.1, 4.1, SAR if k % 3 else SAR2)
        elif k in (8, 12, 14, 19, 25):
            stone(x, z, a + 0.4, 2.1, 1.1, 4.1, SAR2, fallen=True)
        elif k in (9, 26):
            stone(x, z, a, 2.1, 1.1, 2.0, SAR)                                                         # stumps
    for (a1, a2) in lintels:
        aa, ab = axis + a1 * 2 * math.pi / 30, axis + a2 * 2 * math.pi / 30
        p0 = (R * math.sin(aa), 4.6, -R * math.cos(aa)); p1 = (R * math.sin(ab), 4.6, -R * math.cos(ab))
        B.line(p0, p1, 0.55, SAR); B.line((p0[0], 4.1, p0[2]), (p1[0], 4.1, p1[2]), 0.55, SAR)
    # trilithon horseshoe (open to the NE): heights 6.0, 6.5, 7.3 (Great Trilithon), 6.5, 6.0
    tri = [(-2.0, 6.0, True), (-1.0, 6.5, True), (0.0, 7.3, False), (1.0, 6.5, False), (2.0, 6.0, True)]
    for (pos, h, intact) in tri:
        a = axis + math.pi + pos * 0.55
        cx, cz = 9.0 * math.sin(a), -9.0 * math.cos(a)
        for s in (-1, 1):
            px, pz = cx + s * 1.5 * math.cos(a), cz + s * 1.5 * math.sin(a)
            if intact or (pos == 0.0 and s == 1): stone(px, pz, a, 1.9, 1.2, h, SAR2, lean=0.04 if pos == 0.0 else 0)
            else: stone(px, pz, a + 1.2, 1.9, 1.2, h, SAR2, fallen=True)
        if intact: B.line((cx - 2.2 * math.cos(a), h + 0.5, cz - 2.2 * math.sin(a)), (cx + 2.2 * math.cos(a), h + 0.5, cz + 2.2 * math.sin(a)), 0.6, SAR)
    # bluestones: circle and horseshoe (smaller, darker), Altar Stone under the fallen Great Trilithon
    for k in range(0, 60, 2):
        a = axis + k * 2 * math.pi / 60
        if (k * 7) % 5 == 0: continue
        stone(11.6 * math.sin(a), -11.6 * math.cos(a), a, 1.0, 0.8, 2.0 if k % 3 else 1.2, BLU)
    for k in range(-9, 10, 2):
        a = axis + math.pi + k * 0.13
        stone(6.2 * math.sin(a), -6.2 * math.cos(a), a, 0.9, 0.8, 2.4, BLU)
    stone(-1.5 * ux, -1.5 * uz, axis + math.pi / 2, 1.0, 0.6, 4.9, "dripstone_block", fallen=True)
    stone(ux * 26, uz * 26, axis, 2.1, 0.8, 6.5, SAR, fallen=True)                                   # Slaughter Stone
    stone(ux * 77, uz * 77, axis, 2.4, 2.1, 4.7, SAR2, lean=0.12)                                    # Heel Stone
    for (x, z) in ((ux * 40 + uz * 30, uz * 40 - ux * 30), (-ux * 40 - uz * 30, -uz * 40 + ux * 30)):  # station stones
        stone(x, z, 0, 1.2, 1.0, 2.0, SAR)
    B.mask(-62, 62, 0, 9, -62, 88, lambda X, Y, Z: noise3(X, Y, Z, 4) > 0.7, LICH, only=[SAR, SAR2])
    return B

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "."
    which = sys.argv[2:] or ["pyramid", "sphinx", "parthenon", "stonehenge"]
    names = {"pyramid": (pyramid, "Great_Pyramid_of_Giza"), "sphinx": (sphinx, "Great_Sphinx"), "parthenon": (parthenon, "Parthenon"), "stonehenge": (stonehenge, "Stonehenge")}
    for w in which:
        fn, name = names[w]
        B = fn(); B.save_npz(os.path.join(out, name + ".npz")); B.save_litematic(os.path.join(out, name + ".litematic"))
        print(name, B.g.shape, sum(B.count().values()), "blocks", flush=True)
