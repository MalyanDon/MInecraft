"""Eiffel Tower, Colosseum, Elizabeth Tower (Big Ben), Leaning Tower of Pisa - 1 block = 1 m."""
import math, sys, os
import numpy as np
sys.path.insert(0, os.path.dirname(__file__))
from vox import Build, onion, arch_plane, octagon, reg_octagon

# ============================================================================ EIFFEL TOWER
def eiffel():
    """330 m with antenna. 125 m square base; 1st floor 57.6 m, 2nd 115.7 m, top 276 m.
    Four lattice legs (box trusses: corner chords, X-bracing, ties) merging above the 2nd floor; the great arches."""
    B = Build("Eiffel Tower (1:1)", (150, 332, 150), origin=(75, 0, 75), desc="Eiffel Tower, Paris - real size, 330 m")
    CH, BR, FL, DK = "brown_terracotta", "brown_terracotta", "spruce_planks", "dark_oak_planks"
    B.box(-74, 74, 0, 1, -74, 74, "grass_block"); B.box(-74, 74, 0, 1, -9, 9, "gravel"); B.box(-9, 9, 0, 1, -74, 74, "gravel")
    def o(h): return 62.5 * math.exp(-h / 99.5) + 4.5 * h / 300
    def i(h): return max(0.0, 37.5 - h * 0.335)
    levels = [0, 6, 12, 19, 26, 33, 40, 47, 52, 57.6, 64, 71, 78, 85, 92, 99, 106, 112, 115.7, 124, 134, 145, 157, 170, 184, 199, 214, 230, 246, 262, 276, 288, 300]
    for sx in (-1, 1):
        for sz in (-1, 1):
            for a, b in zip(levels, levels[1:]):
                ia, ib = i(a), i(b); oa, ob = o(a), o(b)
                if ia > 0.5:      # separate leg: box truss between inner and outer
                    ca = [(sx * oa, sz * oa), (sx * oa, sz * ia), (sx * ia, sz * ia), (sx * ia, sz * oa)]
                    cb = [(sx * ob, sz * ob), (sx * ob, sz * max(ib, 0)), (sx * max(ib, 0), sz * max(ib, 0)), (sx * max(ib, 0), sz * ob)]
                else:             # merged shaft: this quadrant's share is one quarter of the square
                    ca = [(sx * oa, sz * oa), (sx * oa, 0), (0, 0), (0, sz * oa)]
                    cb = [(sx * ob, sz * ob), (sx * ob, 0), (0, 0), (0, sz * ob)]
                r_ch = 1.0 if b < 60 else (0.8 if b < 130 else 0.6)
                for k in range(4):
                    if ia <= 0.5 and k == 2: continue                          # no chord at the shaft centre
                    if ia <= 0.5 and k in (1, 3): pass
                    B.line((ca[k][0], a, ca[k][1]), (cb[k][0], b, cb[k][1]), r_ch, CH)
                for k in range(4):                                              # faces: X bracing + tie at the top
                    k2 = (k + 1) % 4
                    if ia <= 0.5 and (k == 1 or k == 2): continue               # inner faces vanish in the shaft
                    B.line((ca[k][0], a, ca[k][1]), (cb[k2][0], b, cb[k2][1]), 0.5, BR)
                    B.line((ca[k2][0], a, ca[k2][1]), (cb[k][0], b, cb[k][1]), 0.5, BR)
                    B.line((cb[k][0], b, cb[k][1]), (cb[k2][0], b, cb[k2][1]), 0.55, BR)
    # the four great decorative arches under the 1st floor
    for f in range(4):
        pts = []
        for k in range(41):
            t = k / 40; u = -1 + 2 * t
            x = u * 36.5; y = 39 * math.sqrt(max(0.0, 1 - u * u)) ** 0.9
            d = o(max(y, 0)) - 1.5
            pts.append((x, y, d))
        for (x0, y0, d0), (x1, y1, d1) in zip(pts, pts[1:]):
            for dd in (0, -1.6):
                P0 = [(x0, y0, d0 + dd), (d0 + dd, y0, x0), (x0, y0, -d0 - dd), (-d0 - dd, y0, x0)][f]
                P1 = [(x1, y1, d1 + dd), (d1 + dd, y1, x1), (x1, y1, -d1 - dd), (-d1 - dd, y1, x1)][f]
                B.line(P0, P1, 0.8, CH)
    # 1st floor: deck, gallery with arcade frieze, railing
    h1 = 57.6; o1 = o(h1)
    B.box(-o1 - 1.5, o1 + 1.5, h1 - 1, h1 + 1, -o1 - 1.5, o1 + 1.5, FL)
    B.box(-o1 + 7, o1 - 7, h1 - 1, h1 + 1, -o1 + 7, o1 - 7, "air")
    for s in (-1, 1):
        for (x0, x1, z0, z1) in ((-o1 - 1.5, o1 + 1.5, s * (o1 + 1.5) - 1, s * (o1 + 1.5)), (s * (o1 + 1.5) - 1, s * (o1 + 1.5), -o1 - 1.5, o1 + 1.5)):
            B.box(min(x0, x1), max(x0, x1), h1 - 6, h1 - 1, min(z0, z1), max(z0, z1), CH)
    for k in range(-34, 35, 4):                                              # arcade frieze openings
        for (x, z, ax) in ((k, -(o1 + 1.5) + 0.5, "x"), (k, (o1 + 1.5) - 0.5, "x"), (-(o1 + 1.5) + 0.5, k, "z"), ((o1 + 1.5) - 0.5, k, "z")):
            if ax == "x": B.mask(x - 1.6, x + 1.6, h1 - 5.5, h1 - 1.5, z - 1, z + 1, lambda X, Y, Z, x=x: Build.round_arch(X - x, Y - (h1 - 5.5), 2.6, 2.0), "air")
            else: B.mask(x - 1, x + 1, h1 - 5.5, h1 - 1.5, z - 1.6, z + 1.6, lambda X, Y, Z, z=z: Build.round_arch(Z - z, Y - (h1 - 5.5), 2.6, 2.0), "air")
    B.box(-o1 - 1.5, o1 + 1.5, h1 + 1, h1 + 2.5, -o1 - 1.5, o1 + 1.5, "iron_bars")
    B.box(-o1 - 0.5, o1 + 0.5, h1 + 1, h1 + 2.5, -o1 - 0.5, o1 + 0.5, "air")
    B.box(-o1 + 3, o1 - 3, h1 + 1, h1 + 5, o1 - 9, o1 - 3, "glass")                              # pavilion
    # 2nd floor
    h2 = 115.7; o2 = o(h2)
    B.box(-o2 - 1, o2 + 1, h2 - 1, h2 + 1, -o2 - 1, o2 + 1, FL)
    B.box(-o2 - 1, o2 + 1, h2 + 1, h2 + 2.5, -o2 - 1, o2 + 1, "iron_bars"); B.box(-o2, o2, h2 + 1, h2 + 2.5, -o2, o2, "air")
    B.box(-o2 - 1, o2 + 1, h2 - 3, h2 - 1, -o2 - 1, o2 + 1, CH); B.box(-o2, o2, h2 - 3, h2 - 1, -o2, o2, "air")
    B.box(-6, 6, h2 + 1, h2 + 6, -6, 6, "glass"); B.box(-5, 5, h2 + 1, h2 + 6, -5, 5, "air")
    # summit: deck, enclosed observation cabin, Eiffel's apartment, campanile, antennas
    h3 = 276; o3 = o(h3)
    B.box(-o3 - 1.5, o3 + 1.5, h3 - 1, h3 + 1, -o3 - 1.5, o3 + 1.5, FL)
    B.box(-o3 - 1.5, o3 + 1.5, h3 + 1, h3 + 2.5, -o3 - 1.5, o3 + 1.5, "iron_bars"); B.box(-o3 - 0.5, o3 + 0.5, h3 + 1, h3 + 2.5, -o3 - 0.5, o3 + 0.5, "air")
    B.box(-6, 6, h3 + 1, h3 + 6, -6, 6, "glass"); B.box(-5, 5, h3 + 1, h3 + 6, -5, 5, "air")
    B.box(-6.5, 6.5, h3 + 6, h3 + 7, -6.5, 6.5, CH)
    B.box(-4.5, 4.5, h3 + 7, h3 + 12, -4.5, 4.5, CH); B.box(-3.5, 3.5, h3 + 7, h3 + 12, -3.5, 3.5, "air")
    B.revolve(0, 0, h3 + 12, 8, lambda t: 4.5 * (1 - t) + 1, CH)                                   # campanile/lighthouse
    B.cyl(0, 0, 1.2, 296, 300, "sea_lantern")
    B.box(-1, 1, 300, 316, -1, 1, "white_concrete"); B.box(-0.5, 0.5, 316, 324, -0.5, 0.5, "red_concrete"); B.box(-0.5, 0.5, 324, 330, -0.5, 0.5, "white_concrete")
    return B

# ============================================================================ COLOSSEUM
def colosseum():
    """189 x 156 m ellipse, 48 m high. Outer wall: three arcade storeys of 80 arches + attic; ruined south side where only
    the inner ring stands; cavea of vaulted seating sectors, podium, arena with exposed hypogeum and a partial floor."""
    B = Build("Colosseum (1:1)", (196, 52, 164), origin=(98, 2, 82), desc="Colosseum, Rome - real size (as it stands today)")
    TRV, TRV2, COL, BRK, ST = "white_terracotta", "smooth_sandstone", "calcite", "bricks", "stone_bricks"
    a0, b0 = 94.5, 78.0
    B.box(-98, 98, -2, -1, -82, 82, "stone"); B.box(-98, 98, -1, 0, -82, 82, "smooth_stone")
    def rho(X, Z, a, b): return np.sqrt((X / a) ** 2 + (Z / b) ** 2)
    def bay(X, Z, n=80):
        phi = np.arctan2(Z / b0, X / a0)
        f = (phi / (2 * math.pi) * n) % 1.0
        return (f - 0.5) * (2 * math.pi * math.sqrt((a0 * a0 + b0 * b0) / 2) / n)    # metres from bay centre
    def ruin_ok(X, Z, Y):
        # the outer ring survives on the north side; on the south only up to a ragged stub
        south = Z > -12 + 8 * np.sin(X / 9.0)
        stub = 4 + 6 * (np.sin(X / 4.3) * 0.5 + 0.5)
        return ~south | (Y < stub)
    # outer wall (2 rings: facade + first ambulatory wall)
    for (ra, thick, hmax, outer) in ((1.0, 2.6, 48, True), (0.93, 2.2, 36, False)):
        a, b = a0 * ra, b0 * ra
        def wall(X, Y, Z, a=a, b=b, thick=thick, outer=outer):
            r = rho(X, Z, a, b)
            k = (r <= 1.0) & (r >= 1.0 - thick / b) & (Y < hmax)
            u = bay(X, Z); v = Y
            arches = (Build.round_arch(u, v - 0.5, 4.2, 4.6)) | (Build.round_arch(u, v - 11.5, 4.2, 4.3) & (v < 21)) | (Build.round_arch(u, v - 22.5, 4.2, 4.3) & (v < 32))
            k &= ~arches
            if outer:
                win = (np.abs(u) < 0.9) & (np.abs(v - 39) < 1.2) & ((np.floor(((np.arctan2(Z / b0, X / a0)) / (2 * math.pi) * 80)) % 2) == 0)
                k &= ~win
                k &= ruin_ok(X, Z, Y)
            return k
        B.mask(-a - 1, a + 1, 0, hmax, -b - 1, b + 1, wall, TRV)
    # engaged columns + entablatures on the facade
    def cols(X, Y, Z):
        r = rho(X, Z, a0 + 0.8, b0 + 0.8); u = bay(X, Z)
        k = (r <= 1.0) & (r >= 1.0 - 1.3 / b0) & (np.abs(np.abs(u) - 3.2) < 0.55) & (Y < 33)
        return k & ruin_ok(X, Z, Y)
    B.mask(-a0 - 2, a0 + 2, 0, 33, -b0 - 2, b0 + 2, cols, COL)
    def ent(X, Y, Z):
        r = rho(X, Z, a0 + 1.0, b0 + 1.0)
        band = ((Y >= 10.3) & (Y < 11.5)) | ((Y >= 21.3) & (Y < 22.5)) | ((Y >= 32.3) & (Y < 33.5)) | ((Y >= 46.8) & (Y < 48))
        return (r <= 1.0) & (r >= 1.0 - 2.2 / b0) & band & ruin_ok(X, Z, Y)
    B.mask(-a0 - 2, a0 + 2, 0, 48, -b0 - 2, b0 + 2, ent, TRV2)
    # cavea: radial walls + raked seating (ruined brick), ambulatory ring walls
    ap, bp = 43.5, 27.5                                    # arena
    ai, bi = a0 * 0.9, b0 * 0.9
    def seat_y(X, Z):
        r = rho(X, Z, ai, bi); r0 = rho(ap + 4, 0, ai, bi)
        u = np.clip((r - r0) / (1 - r0), 0, 1)
        return 4.5 + 26 * u
    def cavea(X, Y, Z):
        r = rho(X, Z, ai, bi); ra = rho(X, Z, ap + 4, bp + 4)
        inside = (r <= 1.0) & (ra >= 1.0)
        top = seat_y(X, Z)
        surface = inside & (Y <= top) & (Y > top - 2.2)
        phi = np.arctan2(Z / bi, X / ai)
        radial = inside & (Y <= top) & ((phi / (2 * math.pi) * 80) % 1.0 < 0.18)
        rings = inside & (Y <= top) & ((np.abs(r - 0.93) < 0.012) | (np.abs(r - 0.8) < 0.012) | (np.abs(r - 0.68) < 0.014))
        k = surface | radial | rings
        # ruin: the marble seats are gone; brick vault stubs, more broken on the south
        broken = (np.sin(X * 0.37) + np.cos(Z * 0.41) + np.sin((X + Z) * 0.13)) > (1.3 if True else 0)
        return k & ~(broken & (Y > top - 1.0))
    B.mask(-ai - 1, ai + 1, 0, 32, -bi - 1, bi + 1, cavea, BRK)
    B.mask(-ai - 1, ai + 1, 0, 32, -bi - 1, bi + 1, lambda X, Y, Z: (Y > seat_y(X, Z) - 1.0) & (rho(X, Z, ai, bi) <= 1) & (rho(X, Z, ap + 4, bp + 4) >= 1), TRV, only=[BRK])
    # podium wall around the arena
    B.mask(-ap - 5, ap + 5, -1, 4.5, -bp - 5, bp + 5, lambda X, Y, Z: (rho(X, Z, ap + 4, bp + 4) <= 1) & (rho(X, Z, ap + 2, bp + 2) >= 1), TRV)
    # arena: hypogeum (sunken walls) with a reconstructed wooden floor over the east end
    B.mask(-ap - 2, ap + 2, -2, 0, -bp - 2, bp + 2, lambda X, Y, Z: rho(X, Z, ap + 2, bp + 2) <= 1, "air")
    B.mask(-ap - 2, ap + 2, -2, -1, -bp - 2, bp + 2, lambda X, Y, Z: rho(X, Z, ap + 2, bp + 2) <= 1, "packed_mud")
    def hypo(X, Y, Z):
        inside = rho(X, Z, ap + 1, bp + 1) <= 1
        walls = (np.abs(Z % 5.0 - 2.5) > 2.0) | (np.abs(X) < 0.6) | (np.abs(np.abs(X) - 20) < 0.5)
        gaps = (np.abs(X % 9 - 4.5) < 0.8)
        return inside & walls & ~gaps & (Y < 2)
    B.mask(-ap - 1, ap + 1, -1, 2, -bp - 1, bp + 1, hypo, BRK)
    B.mask(-ap - 1, ap + 1, 1.5, 2.5, -bp - 1, bp + 1, lambda X, Y, Z: (rho(X, Z, ap + 1, bp + 1) <= 1) & (X > 18), "spruce_planks")
    return B

# ============================================================================ ELIZABETH TOWER (BIG BEN)
def big_ben():
    """96 m Gothic Revival clock tower: 12 m square shaft of Anston limestone, clock stage with 7 m dials at ~55 m,
    belfry, gabled base of the cast-iron spire, Ayrton Light, cross and orb finial."""
    B = Build("Elizabeth Tower - Big Ben (1:1)", (44, 100, 44), origin=(22, 0, 22), desc="Elizabeth Tower (Big Ben), London - real size")
    S, S2, CUT, CH, IR, GL = "smooth_sandstone", "sandstone", "cut_sandstone", "chiseled_sandstone", "deepslate_tiles", "gold_block"
    B.box(-21, 21, 0, 1, -21, 21, "smooth_stone")
    B.box(-6.5, 6.5, 1, 52, -6.5, 6.5, S)
    for k in range(-6, 7, 2):                                        # vertical gothic panelling: pilasters
        for (x, z) in ((k, -6.5), (k, 6.5), (-6.5, k), (6.5, k)):
            B.box(x - 0.5, x + 0.5, 3, 52, z - 0.5, z + 0.5, CUT)
    for y in range(8, 52, 6):                                        # window slits and string courses
        B.box(-6.9, 6.9, y, y + 0.6, -6.9, 6.9, CUT)
        for k in (-3, 3):
            for nz in (-1, 1):
                B.box(k - 0.5, k + 0.5, y + 1.5, y + 4.5, nz * 6.5 - 0.5, nz * 6.5 + 0.5, "gray_stained_glass")
                B.box(nz * 6.5 - 0.5, nz * 6.5 + 0.5, y + 1.5, y + 4.5, k - 0.5, k + 0.5, "gray_stained_glass")
    B.box(-7, 7, 1, 3, -7, 7, S2)
    # clock stage
    B.box(-7.5, 7.5, 52, 64, -7.5, 7.5, S)
    for (nx, nz) in ((0, -1), (0, 1), (1, 0), (-1, 0)):
        def dial(X, Y, Z, nx=nx, nz=nz):
            u = X if nz else Z; d = (Z * nz if nz else X * nx)
            r = np.sqrt(u * u + (Y - 58) ** 2)
            return (r <= 3.6) & (d > 7.0) & (d < 8.0)
        def ring(X, Y, Z, nx=nx, nz=nz):
            u = X if nz else Z; d = (Z * nz if nz else X * nx)
            r = np.sqrt(u * u + (Y - 58) ** 2)
            return (r <= 4.4) & (r > 3.6) & (d > 7.0) & (d < 8.0)
        B.mask(-9, 9, 53, 63, -9, 9, ring, GL); B.mask(-9, 9, 53, 63, -9, 9, dial, "white_stained_glass")
        def hands(X, Y, Z, nx=nx, nz=nz):
            u = X if nz else Z; d = (Z * nz if nz else X * nx)
            return (d > 7.4) & (d < 8.2) & (((np.abs(u) < 0.5) & (Y > 58) & (Y < 61.2)) | ((np.abs(Y - 58.5) < 0.5) & (u > -0.2) & (u < 2.4)))
        B.mask(-9, 9, 53, 63, -9, 9, hands, "black_concrete")
        for k in range(12):
            a = k * math.pi / 6; uu, vv = 3.1 * math.cos(a), 58 + 3.1 * math.sin(a)
            if nz: B.box(uu - 0.5, uu + 0.5, vv - 0.5, vv + 0.5, nz * 7.5 - 0.5 if nz > 0 else -8, nz * 7.5 + 0.5 if nz > 0 else -7.5 + 0.0, "black_concrete", only=["white_stained_glass"])
            else: B.box(nx * 7.5 - 0.5 if nx > 0 else -8, nx * 7.5 + 0.5 if nx > 0 else -7.5, vv - 0.5, vv + 0.5, uu - 0.5, uu + 0.5, "black_concrete", only=["white_stained_glass"])
    B.box(-7.8, 7.8, 63.5, 64.5, -7.8, 7.8, CH)
    for sx in (-1, 1):
        for sz in (-1, 1):                                            # corner pinnacles
            B.box(sx * 7 - 0.8, sx * 7 + 0.8, 52, 67, sz * 7 - 0.8, sz * 7 + 0.8, CUT)
            B.revolve(sx * 7, sz * 7, 67, 3, lambda t: 0.9 * (1 - t) + 0.15, GL)
    # belfry (open arcade, the bells inside)
    B.box(-6.8, 6.8, 64, 73, -6.8, 6.8, S)
    for (nx, nz) in ((0, -1), (0, 1), (1, 0), (-1, 0)):
        for c in (-3.5, 0, 3.5):
            px, pz = (c, nz * 6.8) if nz else (nx * 6.8, c)
            arch_plane(B, px, pz, nx, nz, 65, 2.6, 6.5, 4.0, 1.5, None, frame=CH)
    B.box(-5.3, 5.3, 64.5, 72, -5.3, 5.3, "air")
    B.revolve(0, 0, 66, 3.5, lambda t: 1.2 + 1.6 * t, "gold_block", shell=0.7)    # Great Bell
    B.box(-7.2, 7.2, 72.5, 73.5, -7.2, 7.2, CH)
    # spire base with gables, the iron spire, Ayrton Light, orb and cross
    B.box(-6.3, 6.3, 73.5, 78, -6.3, 6.3, IR)
    for (nx, nz) in ((0, -1), (0, 1), (1, 0), (-1, 0)):
        def gable(X, Y, Z, nx=nx, nz=nz):
            u = X if nz else Z; d = (Z * nz if nz else X * nx)
            return (d > 5.3) & (d < 6.8) & (Y - 73.5 < 8 - np.abs(u) * 1.6)
        B.mask(-8, 8, 73.5, 82, -8, 8, gable, IR)
        px, pz = (0, nz * 6.8) if nz else (nx * 6.8, 0)
        arch_plane(B, px, pz, nx, nz, 75, 2.2, 3.6, 2.2, 0.6, GL)
    B.revolve(0, 0, 78, 17, lambda t: 5.6 * (1 - t) ** 1.6 + 0.4, IR)
    B.box(-2.5, 2.5, 84, 87, -2.5, 2.5, "glass"); B.box(-2.8, 2.8, 87, 87.6, -2.8, 2.8, GL)          # Ayrton Light
    B.box(-0.5, 0.5, 94, 98, -0.5, 0.5, GL); B.sphere(0, 95.5, 0, 0.9, GL); B.box(-1.5, 1.5, 97, 98, -0.5, 0.5, GL)
    for sx in (-1, 1):
        for sz in (-1, 1):
            B.revolve(sx * 5, sz * 5, 77, 6, lambda t: 0.8 * (1 - t) + 0.1, IR)
            B.box(sx * 5 - 0.5, sx * 5 + 0.5, 83, 84, sz * 5 - 0.5, sz * 5 + 0.5, GL)
    return B

# ============================================================================ LEANING TOWER OF PISA
def pisa():
    """56.7 m (high side), 15.5 m base, leaning ~4 degrees to the south. Ground storey of blind arcading, six open gallery
    storeys of 30 columns each, smaller belfry on top. White marble with grey bands."""
    B = Build("Leaning Tower of Pisa (1:1)", (40, 60, 44), origin=(20, 0, 18), desc="Leaning Tower of Pisa - real size, real lean")
    M, M2, G, COL = "smooth_quartz", "quartz_block", "light_gray_concrete", "quartz_pillar"
    B.box(-19, 19, 0, 1, -17, 25, "grass_block")
    tilt = math.radians(3.97)
    c, s = math.cos(tilt), math.sin(tilt)
    def local(X, Y, Z):          # lean toward +z as a per-layer shear (keeps every gallery crisp, like a real build)
        return X, Y + 0 * Z, Z - np.round(Y * math.tan(tilt))
    storeys = [(0, 11.3)] + [(11.3 + 6.95 * k, 11.3 + 6.95 * (k + 1)) for k in range(6)]
    belfry = (53.0, 57.5)
    def shape(Xl, Yl, Zl):
        r = np.sqrt(Xl ** 2 + Zl ** 2); th = np.arctan2(Zl, Xl)
        out = np.zeros(np.broadcast_shapes(Xl.shape, Yl.shape, Zl.shape), np.uint8)   # 0 air, 1 wall, 2 column, 3 band, 4 floor
        # core wall
        core = (r <= 6.6) & (r >= 4.4) & (Yl >= 0) & (Yl < 53)
        out = np.where(core, 1, out)
        # ground storey: blind arcade on the outer skin
        g = (r <= 7.75) & (r > 6.6) & (Yl >= 0) & (Yl < 11.3)
        f15 = ((th / (2 * math.pi) * 15) % 1.0 - 0.5) * (2 * math.pi * 7.7 / 15)
        blind = Build.round_arch(f15, Yl - 0.5, 2.4, 7.5)
        out = np.where(g & ~(blind & (r > 7.1)), 1, out)
        # galleries: floor slab + ring of columns + arcade band at the top of each storey
        for (y0, y1) in storeys[1:]:
            floor = (r <= 7.9) & (r > 6.6) & (Yl >= y0) & (Yl < y0 + 0.9)
            f30 = ((th / (2 * math.pi) * 16) % 1.0 - 0.5) * (2 * math.pi * 7.4 / 16)
            col = (np.abs(np.abs(f30) - 1.45) < 0.55) & (np.abs(r - 7.4) < 0.6) & (Yl >= y0 + 0.9) & (Yl < y1 - 1.6)
            arc = (r <= 7.9) & (r > 6.9) & (Yl >= y1 - 2.2) & (Yl < y1) & ~Build.round_arch(f30, Yl - (y1 - 4.4), 1.9, 2.0)
            out = np.where(floor, 4, out); out = np.where(col, 2, out); out = np.where(arc, 3, out)
        # belfry
        bf = (r <= 5.4) & (r >= 4.2) & (Yl >= 53) & (Yl < 57.5)
        f12 = ((th / (2 * math.pi) * 12) % 1.0 - 0.5) * (2 * math.pi * 5.3 / 12)
        out = np.where(bf & ~(Build.round_arch(f12, Yl - 53.5, 1.4, 2.4) & (Yl < 57)), 1, out)
        out = np.where((r <= 7.9) & (Yl >= 52.3) & (Yl < 53) , 4, out)
        # grey marble bands on the core
        band = core & ((np.floor(Yl / 1.2) % 4) == 0) & (r > 6.0)
        out = np.where(band & (out == 1), 3, out)
        return out
    def mk(v):
        return lambda X, Y, Z: shape(*local(X, Y, Z)) == v
    for v, mat in ((1, M), (2, COL), (3, G), (4, M2)):
        B.mask(-10, 10, 0.5, 59, -10, 14, mk(v), mat)
    return B

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "."
    which = sys.argv[2:] or ["eiffel", "colosseum", "big_ben", "pisa"]
    names = {"eiffel": (eiffel, "Eiffel_Tower"), "colosseum": (colosseum, "Colosseum"), "big_ben": (big_ben, "Big_Ben"), "pisa": (pisa, "Leaning_Tower_of_Pisa")}
    for w in which:
        fn, name = names[w]
        B = fn(); B.save_npz(os.path.join(out, name + ".npz")); B.save_litematic(os.path.join(out, name + ".litematic"))
        print(name, B.g.shape, sum(B.count().values()), "blocks", flush=True)
