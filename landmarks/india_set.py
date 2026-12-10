"""India Gate (New Delhi), Qutub Minar (Delhi), Gateway of India (Mumbai) - 1 block = 1 m."""
import math, sys, os
import numpy as np
sys.path.insert(0, os.path.dirname(__file__))
from vox import Build, onion, arch_plane, octagon, reg_octagon

# ============================================================================ INDIA GATE
def india_gate():
    """42 m tall Lutyens arch, 9.1 m main opening, buff Bharatpur sandstone on a red base; Amar Jawan Jyoti beneath."""
    B = Build("India Gate (1:1)", (90, 46, 90), origin=(45, 0, 45), desc="India Gate, New Delhi - real size")
    SD, SD2, CUT, CH, RED, RED2 = "smooth_sandstone", "sandstone", "cut_sandstone", "chiseled_sandstone", "cut_red_sandstone", "smooth_red_sandstone"
    B.cyl(0, 0, 40, 0, 1, "smooth_stone"); B.cyl(0, 0, 40, 0, 1, "grass_block", inner=30)          # plaza and lawns
    B.box(-45, 45, 0, 1, -4, 4, "smooth_stone")                                                  # Kartavya Path axis
    B.box(-14.5, 14.5, 1, 2, -6.5, 6.5, RED); B.box(-13.5, 13.5, 2, 3, -5.8, 5.8, RED2)             # stepped red base
    W2, D2 = 12.5, 5.0                                                                            # half width / depth
    B.box(-W2, W2, 3, 28, -D2, D2, SD)
    for y, h, o in ((3, 1.0, 0.4), (14.5, 1.0, 0.3), (24.5, 1.5, 0.4)):                           # string courses
        B.box(-W2 - o, W2 + o, y, y + h, -D2 - o, D2 + o, CUT)
    B.box(-W2 - 0.4, W2 + 0.4, 3, 6, -D2 - 0.4, D2 + 0.4, RED, only=[SD, CUT])                    # red dado
    # main arch (round), through z
    for nz in (-1, 1):
        arch_plane(B, 0, nz * D2, 0, nz, 3, 9.1, 18.7, 14.15, 5.0, None, kind="round", frame=CH)
    B.mask(-4.6, 4.6, 3, 21, -D2, D2, lambda X, Y, Z: Build.round_arch(X, Y - 3, 9.1, 14.15) & (Z == Z), "air")
    # small side arches through x on the short faces
    for nx in (-1, 1):
        arch_plane(B, nx * W2, 0, nx, 0, 3, 3.6, 9.8, 8.0, 7.0, None, kind="round", frame=CH)
    B.mask(-W2, W2, 3, 10, -1.8, 1.8, lambda X, Y, Z: Build.round_arch(Z, Y - 3, 3.6, 8.0) & (np.abs(X) > 4.6), "air")
    for nz in (-1, 1):                                                                            # inscription panels
        for s in (-1, 1):
            B.box(s * 8.5 - 2.5, s * 8.5 + 2.5, 8, 13, nz * D2 - 0.4 if nz < 0 else nz * D2, nz * D2 + 0.4 if nz > 0 else nz * D2, CUT)
        B.box(-3, 3, 21.5, 23.5, nz * (D2 + 0.4) - 0.5, nz * (D2 + 0.4) + 0.5, CH)                # "INDIA" tablet
    # frieze with imperial suns + big cornice
    B.box(-W2, W2, 26, 28, -D2, D2, CUT)
    for x in range(-11, 12, 3):
        for nz in (-1, 1): B.box(x - 0.5, x + 0.5, 26.5, 27.5, nz * D2 - 0.5, nz * D2 + 0.5, "orange_terracotta")
    B.box(-W2 - 1, W2 + 1, 28, 29.5, -D2 - 1, D2 + 1, CUT)
    B.box(-W2 - 1.2, W2 + 1.2, 29.5, 30, -D2 - 1.2, D2 + 1.2, "smooth_sandstone_slab[type=bottom]")
    # stepped attic
    B.box(-11, 11, 30, 35, -4.2, 4.2, SD)
    B.box(-11.3, 11.3, 34.5, 35.5, -4.5, 4.5, CUT)
    B.box(-8, 8, 35.5, 38.5, -3.2, 3.2, SD)
    B.box(-8.3, 8.3, 38, 39, -3.5, 3.5, CUT)
    B.box(-5, 5, 39, 40.5, -3, 3, SD)
    B.revolve(0, 0, 40.5, 1.5, lambda t: 3.6 - 0.4 * t, CUT, shell=1.0)                         # shallow bowl on top
    B.cyl(0, 0, 2.6, 41.5, 42, "air")
    # Amar Jawan Jyoti: black plinth, reversed rifle and helmet, four eternal flames
    B.box(-1.5, 1.5, 3, 4.5, -1.5, 1.5, "polished_blackstone")
    B.box(-0.5, 0.5, 4.5, 7, -0.5, 0.5, "iron_bars"); B.box(-0.5, 0.5, 7, 7.5, -0.5, 0.5, "dark_oak_slab[type=bottom]")
    for sx, sz in ((-3, -3), (3, -3), (-3, 3), (3, 3)):
        B.box(sx - 0.5, sx + 0.5, 3, 4, sz - 0.5, sz + 0.5, "polished_blackstone"); B.box(sx - 0.5, sx + 0.5, 4, 5, sz - 0.5, sz + 0.5, "campfire")
    return B

# ============================================================================ QUTUB MINAR
def qutub_minar():
    """72.5 m, 14.3 m base tapering to 2.75 m; five storeys with corbelled balconies.
    Storey 1: alternating round and angular flutes; 2: round flutes; 3: angular flutes; 4-5: marble and sandstone."""
    B = Build("Qutub Minar (1:1)", (46, 76, 46), origin=(23, 0, 23), desc="Qutub Minar, Delhi - real size")
    RS, CRS, SRS, CH, M = "red_sandstone", "cut_red_sandstone", "smooth_red_sandstone", "chiseled_red_sandstone", "smooth_quartz"
    B.box(-20, 20, 0, 1, -20, 20, "grass_block"); B.box(-12, 12, 0, 1, -12, 12, "smooth_stone")
    B.poly_prism(reg_octagon(0, 0, 9.6), 1, 2, CRS)
    tops = [(1.0, 29.5), (30.5, 50.5), (51.5, 61.0), (62.0, 67.5), (68.5, 72.5)]
    def R(y): return 7.15 - (7.15 - 1.5) * (y - 1) / 71.5 * 1.04
    def flute(theta, kind):
        n = 24 if kind != "angular" else 12
        ph = (theta * n / (2 * math.pi)) % 1.0
        if kind == "round": return np.abs(np.sin(np.pi * ph)) * 0.09
        if kind == "angular": return (1 - np.abs(2 * ph - 1)) * 0.11
        # alternating: lobes 0 round, 1 angular
        idx = np.floor(theta * 24 / (2 * math.pi)) % 2
        return np.where(idx == 0, np.abs(np.sin(np.pi * ph)) * 0.09, (1 - np.abs(2 * ph - 1)) * 0.11)
    for i, (y0, y1) in enumerate(tops):
        kind = ["alt", "round", "angular", None, None][i]
        def m(X, Y, Z, kind=kind):
            d = np.sqrt(X * X + Z * Z); th = np.arctan2(Z, X) % (2 * math.pi)
            rr = R(Y) * (1 + (flute(th, kind) if kind else 0))
            return d <= rr
        mat = RS if i < 3 else M
        B.mask(-9, 9, y0, y1, -9, 9, m, mat)
        # calligraphy bands (chiseled) on the first three storeys
        if i < 3:
            for yb in np.linspace(y0 + 3, y1 - 3, 3 if i == 0 else 2):
                B.mask(-9, 9, yb, yb + 1, -9, 9, lambda X, Y, Z: np.sqrt(X * X + Z * Z) <= R(Y) * 1.1, CH, only=[RS, "air"])
        else:
            for yb in (y0 + 1.5, y1 - 1.0):
                B.mask(-9, 9, yb, yb + 0.8, -9, 9, lambda X, Y, Z: np.sqrt(X * X + Z * Z) <= R(Y) * 1.05, SRS)
        # balcony: muqarnas corbels, floor, railing
        yb = y1
        r0 = R(yb)
        B.revolve(0, 0, yb - 2.2, 2.2, lambda t, r0=r0: r0 * (1.0 + 0.32 * t ** 1.4), CRS if i < 3 else SRS)
        B.cyl(0, 0, r0 * 1.32 + 0.6, yb, yb + 1, CRS if i < 4 else M)
        B.cyl(0, 0, r0 * 1.32 + 0.6, yb + 1, yb + 2, "red_sandstone_wall" if i < 4 else "diorite_wall", inner=r0 * 1.32 - 0.5)
    B.mask(-9, 9, 2, 72, -9, 9, lambda X, Y, Z: np.sqrt(X * X + Z * Z) <= np.maximum(R(Y) - 1.6, 0.5), "air")   # spiral-stair shaft
    B.box(-0.5, 0.5, 72.5, 74, -0.5, 0.5, "red_sandstone_wall")
    arch_plane(B, 0, R(2) * 1.05, 0, 1, 2, 2, 3.6, 2.4, 3, None)                                 # doorway
    return B

# ============================================================================ GATEWAY OF INDIA
def gateway_of_india():
    """26 m yellow-basalt arch on the Apollo Bunder waterfront; central pointed arch, 15 m dome hall, four corner turrets,
    side halls with jali screens; 50 m wide. Faces the harbour (east)."""
    B = Build("Gateway of India (1:1)", (70, 34, 80), origin=(30, 1, 40), desc="Gateway of India, Mumbai - real size")
    Y, Y2, CUT, CH, TR = "smooth_sandstone", "sandstone", "cut_sandstone", "chiseled_sandstone", "sandstone_wall"
    B.box(-30, 40, -1, 0, -40, 40, "water")                                                     # harbour (east = +x)
    B.box(-30, 22, -1, 0.5, -40, 40, "smooth_stone")                                             # promenade
    for k in range(4): B.box(18 + k, 22 + 0 * k, -1 + 0, 0.5 - 0.25 * k, -12, 12, "stone_slab[type=bottom]" if k else "smooth_stone")
    # plan: central block 21 (z) x 18 (x); side wings to z = +-25, depth 14
    B.box(-9, 9, 0.5, 18, -10.5, 10.5, Y)
    B.box(-7, 7, 0.5, 13.5, -25, 25, Y)
    for y, h in ((0.5, 1.2), (12.5, 1.0), (17, 1.0)):
        B.box(-9.3, 9.3, y, y + h, -10.8, 10.8, CUT)
    B.box(-7.3, 7.3, 0.5, 1.7, -25.3, 25.3, CUT); B.box(-7.3, 7.3, 12.8, 13.8, -25.3, 25.3, CUT)
    # parapets with pierced (jali) screens and little domed kiosks
    for z in range(-24, 25, 2):
        if abs(z) < 11: continue
        for x in (-7, 7): B.box(x - 0.5, x + 0.5, 13.8, 15, z - 0.5, z + 0.5, TR)
    # the great central arch, through x (east-west), 15 m wide hall inside
    for nx in (-1, 1):
        arch_plane(B, nx * 9, 0, nx, 0, 0.5, 9.5, 16.5, 9.0, 4.0, None, frame=CH, rect_frame=CUT, rect_pad=1.5)
    B.mask(-9, 9, 0.5, 18, -9, 9, lambda X, Y_, Z: Build.pointed_arch(Z, Y_ - 0.5, 9.5, 16.5, 9.0), "air")
    B.cyl(0, 0, 7.5, 1, 15, "air")                                                               # domed hall (15 m)
    B.revolve(0, 0, 15, 6, lambda t: 7.5 * math.sqrt(max(0.0, 1 - t * t)), "air")
    # side arches on the long faces of the wings and through the short faces
    for nx in (-1, 1):
        for zc in (-17.5, 17.5):
            arch_plane(B, nx * 7, zc, nx, 0, 0.5, 6, 10.5, 5.5, 3.0, None, frame=CH)
            arch_plane(B, nx * 7, zc, nx, 0, 8.8, 4.5, 3.2, 1.8, 0.5, "white_stained_glass")
    for nz in (-1, 1):
        arch_plane(B, 0, nz * 25, 0, nz, 0.5, 6, 10.5, 5.5, 3.0, None, frame=CH)
    B.mask(-5, 5, 0.5, 11.5, -25, 25, lambda X, Y_, Z: Build.pointed_arch(X, Y_ - 0.5, 6, 10.5, 5.5) & (np.abs(Z) > 10.5), "air")
    # attic storey above the central arch
    B.box(-8, 8, 18, 21.5, -9.5, 9.5, Y)
    B.box(-8.3, 8.3, 21, 22, -9.8, 9.8, CUT)
    for nx in (-1, 1):
        for zc in (-5, 0, 5): arch_plane(B, nx * 8, zc, nx, 0, 18.5, 2.4, 2.6, 1.4, 0.5, "white_stained_glass", frame=CH)
    for z in range(-9, 10, 2):
        for x in (-8, 8): B.box(x - 0.5, x + 0.5, 22, 23, z - 0.5, z + 0.5, TR)
    # the four corner turrets (minaret-like), to 26 m
    for sx in (-1, 1):
        for sz in (-1, 1):
            cx, cz = sx * 8.6, sz * 10.1
            B.poly_prism(reg_octagon(cx, cz, 1.9), 0.5, 22.5, Y)
            for yb in (8.5, 13, 18, 22.5):
                B.poly_prism(reg_octagon(cx, cz, 2.3), yb, yb + 0.7, CUT)
            for k in range(8):
                a = math.pi / 8 + k * math.pi / 4
                B.box(cx + 1.6 * math.cos(a) - 0.4, cx + 1.6 * math.cos(a) + 0.4, 23, 24.5, cz + 1.6 * math.sin(a) - 0.4, cz + 1.6 * math.sin(a) + 0.4, Y2)
            B.revolve(cx, cz, 24.5, 1.5, lambda t: 2.1 * math.sqrt(max(0.0, 1 - t * t)) + 0.2, CUT)
            B.box(cx - 0.5, cx + 0.5, 26, 26.8, cz - 0.5, cz + 0.5, CH)
    # small domed kiosks on the wing corners
    for sx in (-1, 1):
        for sz in (-1, 1):
            cx, cz = sx * 6.2, sz * 24.2
            B.poly_prism(reg_octagon(cx, cz, 1.2), 13.8, 16.5, Y)
            B.revolve(cx, cz, 16.5, 1.5, lambda t: 1.4 * math.sqrt(max(0.0, 1 - t * t)) + 0.1, CUT)
    return B

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "."
    for fn, name in ((india_gate, "India_Gate"), (qutub_minar, "Qutub_Minar"), (gateway_of_india, "Gateway_of_India")):
        B = fn(); B.save_npz(os.path.join(out, name + ".npz")); B.save_litematic(os.path.join(out, name + ".litematic"))
        print(name, B.g.shape, sum(B.count().values()), "blocks")
