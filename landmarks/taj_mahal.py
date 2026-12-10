"""Taj Mahal, Agra (1632-1653) at 1 block = 1 m.
Dimensions: plinth 95 x 95 m, 7 m high; mausoleum 57 m square with chamfered corners; pishtaq (great arch frame) 32.6 m;
drum ~7 m; onion dome 17.6 m wide x 25.6 m high; finial to 73 m; minarets ~40 m on 6.2 m bases; four corner chhatris.
South garden with the central water channel and raised lotus pool, cypress rows."""
import math, sys, os
sys.path.insert(0, os.path.dirname(__file__))
from vox import Build, onion, arch_plane, octagon, reg_octagon

W = "smooth_quartz"; TRIM = "quartz_bricks"; CARV = "chiseled_quartz_block"; PIL = "quartz_pillar"; BLK = "black_concrete"
GOLD = "gold_block"; RS = "cut_red_sandstone"; RS2 = "red_sandstone"; SLAB = "smooth_quartz_slab[type=bottom]"

def chhatri(B, cx, cz, y0, r_plat, h_cols, r_dome, h_dome, fin):
    B.poly_prism(reg_octagon(cx, cz, r_plat), y0, y0 + 1, TRIM)
    for k in range(8):
        a = math.pi / 8 + k * math.pi / 4; rr = r_plat - 0.9
        B.box(cx + rr * math.cos(a) - 0.5, cx + rr * math.cos(a) + 0.5, y0 + 1, y0 + 1 + h_cols, cz + rr * math.sin(a) - 0.5, cz + rr * math.sin(a) + 0.5, PIL)
    B.poly_prism(reg_octagon(cx, cz, r_plat + 0.3), y0 + 1 + h_cols, y0 + 2 + h_cols, CARV)          # entablature
    B.poly_prism(reg_octagon(cx, cz, r_plat - 0.4), y0 + 2 + h_cols, y0 + 2.6 + h_cols, TRIM)       # chhajja lip
    yd = y0 + 2 + h_cols
    B.revolve(cx, cz, yd, h_dome, (lambda f: (lambda t: r_dome * f(t)))(onion(0.9, 0.1)), W, slabs=SLAB)
    B.box(cx - 0.5, cx + 0.5, yd + h_dome, yd + h_dome + fin, cz - 0.5, cz + 0.5, GOLD)

def build():
    B = Build("Taj Mahal (1:1)", (126, 78, 196), origin=(63, 0, 60), desc="Taj Mahal, Agra - real size, 1 block = 1 m")
    # ---------------------------------------------------------------- garden and terrace (south)
    B.box(-56, 56, 0, 1, -56, 135, "grass_block")
    B.box(-50.5, 50.5, 0, 1, -50.5, 50.5, RS)
    B.box(-4, 4, 0, 1, 50, 135, RS)                         # causeway with the water channel
    B.box(-1.5, 1.5, 0, 1, 52, 135, "water")
    B.box(-9, 9, 0, 1, 82, 100, RS); B.box(-7, 7, 0, 1, 84, 98, "water")      # raised lotus pool
    B.box(-1.5, 1.5, 0, 1, 84, 98, "water")
    B.box(-9, 9, 1, 1.5, 82, 100, "red_sandstone_slab[type=bottom]"); B.box(-7, 7, 1, 1.5, 84, 98, "air")
    for sx in (-1, 1):                                        # cypress rows
        for z in range(58, 132, 6):
            if 80 < z < 102: continue
            x = sx * 7
            B.box(x - 0.5, x + 0.5, 1, 3, z - 0.5, z + 0.5, "dark_oak_log")
            B.revolve(x, z, 3, 8, lambda t: 1.6 * (1 - t) ** 0.7 + 0.2, "spruce_leaves[persistent=true]")
        B.box(sx * 4 - 0.5 * sx, sx * 4 + 0.5 * sx, 0, 1, 52, 135, "red_sandstone")
    # ---------------------------------------------------------------- plinth (takhtgah)
    B.box(-47.5, 47.5, 1, 7, -47.5, 47.5, W)
    B.box(-47.5, 47.5, 6, 7, -47.5, 47.5, TRIM)
    B.box(-47.8, 47.8, 1, 1.5, -47.8, 47.8, "smooth_quartz_slab[type=bottom]")
    for f, (nx, nz) in {"n": (0, -1), "s": (0, 1), "e": (1, 0), "w": (-1, 0)}.items():   # blind arcade
        for k in range(-8, 9):
            u = k * 5
            px, pz = (u, nz * 47.5) if nz else (nx * 47.5, u)
            arch_plane(B, px, pz, nx, nz, 1.5, 3, 4.4, 2.6, 1)
    for sx in (-1, 1):
        for sz in (-1, 1):
            B.poly_prism(reg_octagon(sx * 43, sz * 43, 4.6), 7, 8, TRIM)
    # ---------------------------------------------------------------- mausoleum
    H0, ROOF = 7, 33
    B.poly_prism(octagon(0, 0, 28.5, 9), H0, ROOF, W)
    B.poly_prism(octagon(0, 0, 29.0, 9.2), H0, H0 + 1, TRIM)                             # base moulding
    B.poly_prism(octagon(0, 0, 28.9, 9.1), ROOF - 1, ROOF, CARV)                       # cornice band
    for k in range(-28, 29, 2):                                                       # parapet merlons
        for f in range(4):
            x, z = [(k, -28.5), (k, 28.5), (-28.5, k), (28.5, k)][f]
            if abs(k) > 19.5: continue
            B.box(x - 0.5, x + 0.5, ROOF, ROOF + 1.5, z - 0.5, z + 0.5, TRIM)
    # pishtaqs: the great arched frames, one per face
    for nx, nz in ((0, -1), (0, 1), (1, 0), (-1, 0)):
        fx, fz = nx * 28.5, nz * 28.5
        if nz: B.box(-11, 11, H0, 40, fz - 0.5 if nz > 0 else fz - 1, fz + 1 if nz > 0 else fz + 0.5, W)
        else: B.box(fx - 0.5 if nx > 0 else fx - 1, fx + 1 if nx > 0 else fx + 0.5, H0, 40, -11, 11, W)
        px, pz = nx * 29.5, nz * 29.5
        arch_plane(B, px, pz, nx, nz, H0, 13, 25, 15, 6, None, frame=BLK, rect_frame=BLK, rect_pad=2.5)
        arch_plane(B, nx * 23.5, nz * 23.5, nx, nz, H0, 4.4, 9, 6, 4.5, None, frame=CARV)            # door to the hall
        arch_plane(B, nx * 23.5, nz * 23.5, nx, nz, 18.5, 7, 10, 6, 0.6, "white_stained_glass")      # jali screen
        for k in range(-11, 12, 2):                                                    # crenellated top of the frame
            x, z = (k, pz) if nz else (px, k)
            B.box(x - 0.5, x + 0.5, 40, 41.5, z - 0.5, z + 0.5, TRIM)
        for s in (-1, 1):                                                              # engaged columns + guldastas
            cx, cz = (s * 11, pz) if nz else (px, s * 11)
            B.cyl(cx, cz, 1.0, H0, 44, PIL)
            B.revolve(cx, cz, 44, 3, lambda t: 1.2 * (1 - t) + 0.2, CARV)
            B.box(cx - 0.5, cx + 0.5, 47, 48, cz - 0.5, cz + 0.5, GOLD)
            # side bays: two storeys of arched niches
            u = s * 15.4
            bx, bz = (u, nz * 28.5) if nz else (nx * 28.5, u)
            arch_plane(B, bx, bz, nx, nz, H0 + 1, 6, 11, 7, 3, None, frame=BLK)
            arch_plane(B, bx, bz, nx, nz, 20.5, 6, 10, 6, 3, None, frame=BLK)
            arch_plane(B, bx + nx * -2.9, bz + nz * -2.9, nx, nz, 21, 3, 6, 4, 0.6, "white_stained_glass")
    # chamfered corners: niches + guldastas
    for sx in (-1, 1):
        for sz in (-1, 1):
            nx, nz = sx / math.sqrt(2), sz / math.sqrt(2)
            cxf, czf = sx * (28.5 - 4.5), sz * (28.5 - 4.5)
            arch_plane(B, cxf, czf, nx, nz, H0 + 1, 6, 11, 7, 3, None, frame=BLK)
            arch_plane(B, cxf, czf, nx, nz, 20.5, 6, 10, 6, 3, None, frame=BLK)
            for (gx, gz) in ((sx * 28.5, sz * 19.5), (sx * 19.5, sz * 28.5)):
                B.cyl(gx, gz, 0.9, H0, 37, PIL)
                B.revolve(gx, gz, 37, 2.5, lambda t: 1.0 * (1 - t) + 0.2, CARV)
                B.box(gx - 0.5, gx + 0.5, 39.5, 40.5, gz - 0.5, gz + 0.5, GOLD)
    # interior: one tall octagonal hall under the dome, with the two cenotaphs
    B.poly_prism(octagon(0, 0, 19.5, 6.5), H0 + 1, ROOF - 2, "air")
    B.sphere(0, ROOF - 9, 0, 9.5, "air", ymin=ROOF - 9)
    B.box(-19.5, 19.5, H0, H0 + 1, -19.5, 19.5, "polished_diorite", only=[W])
    B.poly_prism(reg_octagon(0, 0, 6), H0 + 1, H0 + 2, "chiseled_quartz_block")        # jali screen base
    B.poly_prism(reg_octagon(0, 0, 6), H0 + 2, H0 + 3.5, "white_stained_glass")
    B.poly_prism(reg_octagon(0, 0, 5.2), H0 + 2, H0 + 3.5, "air")
    B.box(-1.5, 0.5, H0 + 1, H0 + 2, -1.5, 1.5, CARV); B.box(1.5, 3.5, H0 + 1, H0 + 2.4, -1.5, 1.5, CARV)
    B.box(-1, 0, H0 + 2, H0 + 2.5, -1, 1, "gold_block"); B.box(2, 3, H0 + 2.4, H0 + 2.9, -1, 1, "gold_block")
    for k in range(8):                                                                # hanging lamps
        a = k * math.pi / 4; B.box(12 * math.cos(a) - 0.5, 12 * math.cos(a) + 0.5, 20, 21, 12 * math.sin(a) - 0.5, 12 * math.sin(a) + 0.5, "lantern[hanging=true]")
    # ---------------------------------------------------------------- drum, rope moulding, onion dome, finial
    DR = ROOF + 11                                                                     # drum ~11-12 m
    B.cyl(0, 0, 9.4, ROOF, DR, W)
    for k in range(16):                                                               # drum blind arches
        a = k * math.pi / 8
        arch_plane(B, 9.4 * math.cos(a), 9.4 * math.sin(a), math.cos(a), math.sin(a), ROOF + 3, 2.2, 5.5, 3.6, 0.8, TRIM)
    B.cyl(0, 0, 9.4, ROOF + 1.5, ROOF + 2.5, BLK)                                       # inscription band
    B.cyl(0, 0, 10.0, DR, DR + 1, CARV)                                                 # twisted rope moulding
    prof = onion(0.88, 0.08)
    DH = 22.5
    B.revolve(0, 0, DR + 1, DH, lambda t: 11.4 * prof(t), W, shell=2.0, slabs=SLAB)
    top = DR + 1 + DH
    B.revolve(0, 0, top - 3.6, 3.0, lambda t: 3.4 * (1 - t) ** 0.8 + 0.4, CARV)          # lotus crown
    B.box(-0.5, 0.5, top - 1, top + 6.5, -0.5, 0.5, GOLD)                                # finial with bulbs and crescent
    B.sphere(0, top + 0.8, 0, 1.3, GOLD); B.sphere(0, top + 2.8, 0, 1.0, GOLD); B.sphere(0, top + 4.6, 0, 0.8, GOLD)
    B.box(-1.5, 1.5, top + 6.5, top + 7.5, -0.5, 0.5, GOLD); B.box(-1.5, -0.5, top + 7.5, top + 8.5, -0.5, 0.5, GOLD); B.box(0.5, 1.5, top + 7.5, top + 8.5, -0.5, 0.5, GOLD)
    for sx in (-1, 1):
        for sz in (-1, 1):
            chhatri(B, sx * 15.5, sz * 15.5, ROOF, 4.6, 6, 4.2, 6, 2.5)
    # ---------------------------------------------------------------- minarets
    for sx in (-1, 1):
        for sz in (-1, 1):
            mx, mz = sx * 43, sz * 43
            B.revolve(mx, mz, 8, 40, lambda t: 3.15 - 0.75 * t, W)
            B.revolve(mx, mz, 9, 38, lambda t: 1.9 - 0.75 * t, "air")                  # hollow, as the real stair shaft
            for yb in (20.5, 31.5, 41.5):
                B.cyl(mx, mz, 4.2, yb, yb + 1, TRIM)                                     # balcony floor on corbels
                B.revolve(mx, mz, yb - 1.5, 1.5, lambda t: 2.9 + 1.3 * t, CARV)
                B.cyl(mx, mz, 4.2, yb + 1, yb + 2, "quartz_slab[type=bottom]", inner=3.4)   # railing
                B.cyl(mx, mz, 3.3, yb - 2.5, yb - 1.5, BLK)                              # black inlay ring
            for yb in range(11, 47, 4): B.cyl(mx, mz, 3.3 - 0.75 * (yb - 8) / 40, yb, yb + 0.6, "quartz_bricks")
            chhatri(B, mx, mz, 48, 3.3, 4, 2.9, 4, 2)
    return B

if __name__ == "__main__":
    B = build()
    out = sys.argv[1] if len(sys.argv) > 1 else "."
    B.save_npz(os.path.join(out, "Taj_Mahal.npz"))
    B.save_litematic(os.path.join(out, "Taj_Mahal.litematic"))
    c = B.count(); print("Taj Mahal:", B.g.shape, sum(c.values()), "blocks"); print(sorted(c.items(), key=lambda kv: -kv[1])[:12])
