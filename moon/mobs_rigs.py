"""Moon mob rigs (pure geometry). Each part: dict(b=block_state, s=(sx,sy,sz), c=centre, q=quaternion [x,y,z,w],
cB=pose-B centre, qB=pose-B quaternion, glow=bool). Coordinates are world blocks relative to the mob's feet, rig faces +z.
Pose A = idle/walk, pose B = attack/stride (they alternate every 6 ticks with interpolation)."""
import math

# ------------------------------------------------------------------ math
def qmul(a, b):
    ax, ay, az, aw = a; bx, by, bz, bw = b
    return [aw * bx + ax * bw + ay * bz - az * by, aw * by - ax * bz + ay * bw + az * bx,
            aw * bz + ax * by - ay * bx + az * bw, aw * bw - ax * bx - ay * by - az * bz]
def qaxis(axis, deg):
    a = math.radians(deg) / 2; s = math.sin(a)
    return [axis[0] * s, axis[1] * s, axis[2] * s, math.cos(a)]
def qeuler(x=0, y=0, z=0):  # rotate about X, then Y, then Z (intrinsic order applied right-to-left: Rz*Ry*Rx)
    return qmul(qaxis((0, 0, 1), z), qmul(qaxis((0, 1, 0), y), qaxis((1, 0, 0), x)))
def qrot(q, v):
    x, y, z, w = q
    u = (x, y, z)
    def cr(a, b): return (a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0])
    t = cr(u, v); t = (2 * t[0], 2 * t[1], 2 * t[2])
    c2 = cr(u, t)
    return (v[0] + w * t[0] + c2[0], v[1] + w * t[1] + c2[1], v[2] + w * t[2] + c2[2])
def q_from_y(d):
    l = math.sqrt(sum(c * c for c in d)); d = [c / l for c in d]
    dot = d[1]
    if dot > 0.9999: return [0, 0, 0, 1]
    if dot < -0.9999: return [1, 0, 0, 0]
    ax = (d[2], 0.0, -d[0])  # y x d
    al = math.sqrt(ax[0] ** 2 + ax[2] ** 2)
    return qaxis((ax[0] / al, 0, ax[2] / al), math.degrees(math.acos(dot)))

# ------------------------------------------------------------------ part builders
def box(b, s, c, e=(0, 0, 0), dc=None, eB=None, glow=False):
    q = qeuler(*e)
    cB = tuple(c[i] + dc[i] for i in range(3)) if dc else tuple(c)
    qB = qeuler(*eB) if eB is not None else q
    return dict(b=b, s=tuple(s), c=tuple(c), q=q, cB=cB, qB=qB, glow=glow)
def limb(b, A, Bp, t, A2=None, B2=None, glow=False, tz=None):
    """box from point A to point Bp, thickness t (and tz); optional pose-B end points"""
    def mk(A, Bp):
        d = [Bp[i] - A[i] for i in range(3)]
        L = math.sqrt(sum(x * x for x in d))
        return tuple((A[i] + Bp[i]) / 2 for i in range(3)), q_from_y(d), L
    c, q, L = mk(A, Bp)
    cB, qB, _ = mk(A2 or A, B2 or Bp)
    return dict(b=b, s=(t, L, tz or t), c=c, q=q, cB=cB, qB=qB, glow=glow)
def mirror(p):
    m = dict(p)
    m["c"] = (-p["c"][0], p["c"][1], p["c"][2]); m["cB"] = (-p["cB"][0], p["cB"][1], p["cB"][2])
    m["q"] = [p["q"][0], -p["q"][1], -p["q"][2], p["q"][3]]; m["qB"] = [p["qB"][0], -p["qB"][1], -p["qB"][2], p["qB"][3]]
    return m
def sym(parts): return parts + [mirror(p) for p in parts]
def scale_rig(parts, k):
    out = []
    for p in parts:
        m = dict(p); m["s"] = tuple(v * k for v in p["s"]); m["c"] = tuple(v * k for v in p["c"]); m["cB"] = tuple(v * k for v in p["cB"]); out.append(m)
    return out
def X(p, dx):  # shift a point
    return (p[0] + dx[0], p[1] + dx[1], p[2] + dx[2])

BS, DS, TUFF, BAS, OBS = "minecraft:polished_blackstone", "minecraft:polished_deepslate", "minecraft:tuff", "minecraft:polished_basalt", "minecraft:obsidian"
BLK, GRY, BONE, CALC = "minecraft:black_concrete", "minecraft:gray_concrete", "minecraft:bone_block", "minecraft:calcite"
RED, CYAN = "minecraft:redstone_block", "minecraft:cyan_concrete"

RIGS = {}

# ------------------------------------------------------------------ Regolith Mite: jagged dark beetle, serrated mandibles, red eye dots
def mite():
    p = [box(BS, (0.5, 0.22, 0.36), (0, 0.24, 0.12), (-8, 0, 0)),
         box("minecraft:blackstone", (0.44, 0.2, 0.32), (0, 0.22, -0.18), (6, 0, 0)),
         box(BS, (0.32, 0.16, 0.24), (0, 0.19, -0.44), (14, 0, 0)),
         box(BLK, (0.34, 0.18, 0.24), (0, 0.22, 0.42), (-10, 0, 0), dc=(0, 0.03, 0.02), eB=(-22, 0, 0)),
         box("minecraft:tuff", (0.4, 0.08, 0.7), (0, 0.13, -0.05))]
    for z, h in ((0.2, 0.2), (-0.02, 0.24), (-0.25, 0.2), (-0.45, 0.14)):
        p.append(box(BS, (0.06, h, 0.06), (0, 0.34 + h / 3, z), (-35, 0, 0)))
    side = [box(GRY, (0.04, 0.05, 0.3), (0.1, 0.18, 0.64), (0, -25, 0), dc=(0.04, 0, -0.02), eB=(0, -55, 0)),
            box(RED, (0.06, 0.05, 0.03), (0.09, 0.28, 0.55), glow=True),
            box(RED, (0.03, 0.03, 0.02), (0.15, 0.25, 0.52), glow=True),
            box("minecraft:black_concrete", (0.02, 0.02, 0.32), (0.08, 0.3, 0.68), (-28, -18, 0))]
    for i, z in enumerate((0.22, 0.0, -0.24)):
        sw = 18 if i % 2 else -18
        side.append(limb(GRY, (0.18, 0.16, z), (0.48, 0.0, z + 0.06), 0.045,
                         A2=(0.18, 0.18, z), B2=(0.46, 0.04, z + 0.06 + math.sin(math.radians(sw)) * 0.2)))
    return p + sym(side)
RIGS["mite"] = mite()

# ------------------------------------------------------------------ Moon Crawler: long bone-pale predator, ridged spine, toothed jaw, cyan eyes
def crawler():
    p = [box(CALC, (0.85, 0.5, 0.85), (0, 0.85, 0.35), (-5, 0, 0)),
         box("minecraft:smooth_stone", (0.75, 0.45, 0.85), (0, 0.8, -0.45), (6, 0, 0)),
         box(TUFF, (0.7, 0.12, 1.6), (0, 0.6, -0.05)),
         box(CALC, (0.42, 0.36, 0.42), (0, 0.95, 0.92), (-20, 0, 0)),
         box(CALC, (0.46, 0.24, 0.78), (0, 1.02, 1.42), (6, 0, 0), dc=(0, 0.06, 0), eB=(-8, 0, 0)),
         box(TUFF, (0.4, 0.1, 0.66), (0, 0.84, 1.38), (0, 0, 0), dc=(0, -0.12, -0.02), eB=(32, 0, 0)),
         box(BLK, (0.36, 0.06, 0.5), (0, 0.92, 1.45))]
    # spine ridge
    for i, z in enumerate((0.75, 0.45, 0.15, -0.15, -0.45, -0.75)):
        p.append(box(BONE, (0.09, 0.34 - abs(z) * 0.12, 0.09), (0, 1.2 - abs(z) * 0.08, z), (-38, 0, 0)))
    # tail with lash
    for i, (w, z) in enumerate(((0.42, -1.05), (0.32, -1.5), (0.22, -1.95), (0.14, -2.38))):
        p.append(box(CALC if i % 2 == 0 else "minecraft:smooth_stone", (w, w * 0.75, 0.48), (0, 0.78 - i * 0.07, z), (8 * i, 0, 0), dc=(0.07 * (i + 1), 0, 0), eB=(8 * i, 14 * (i + 1), 0)))
    p.append(box(BONE, (0.08, 0.08, 0.45), (0, 0.5, -2.8), (-20, 0, 0), dc=(0.36, 0, -0.05), eB=(-20, 50, 0)))
    side = [box(CYAN, (0.09, 0.07, 0.03), (0.17, 1.1, 1.8), glow=True), box(CYAN, (0.05, 0.05, 0.03), (0.13, 1.14, 1.62), glow=True)]
    for z in (1.15, 1.3, 1.45, 1.6, 1.75):    # teeth on the upper jaw
        side.append(box("minecraft:white_concrete", (0.04, 0.1, 0.04), (0.17, 0.86, z), (0, 0, 8)))
    for i, z in enumerate((0.55, 0.05, -0.45)):
        up = i % 2
        side.append(limb(CALC, (0.38, 0.85, z), (0.95, 1.25, z + 0.1), 0.13,
                         A2=(0.38, 0.88, z), B2=(0.95, 1.45 if up else 1.15, z + (0.35 if up else -0.1))))
        side.append(limb("minecraft:smooth_stone", (0.95, 1.25, z + 0.1), (1.1, 0.0, z + 0.25), 0.1,
                         A2=(0.95, 1.45 if up else 1.15, z + (0.35 if up else -0.1)), B2=(1.1, 0.15 if up else 0.0, z + (0.55 if up else 0.15))))
        side.append(box(BONE, (0.05, 0.05, 0.22), (1.1, 0.03, z + 0.36), (0, 0, 0), dc=(0, 0.15 if up else 0, 0.3 if up else -0.1)))
    return p + sym(side)
RIGS["crawler"] = crawler()

# ------------------------------------------------------------------ Lunar Stalker: 2.9-block gaunt hunched shadow, slit eyes, finger-claws
def stalker():
    p = [box(BLK, (0.44, 0.22, 0.26), (0, 1.45, 0)),
         box(BLK, (0.36, 0.6, 0.22), (0, 1.82, 0.04), (16, 0, 0)),
         box(BS, (0.52, 0.5, 0.3), (0, 2.25, 0.22), (32, 0, 0)),
         limb(BLK, (0, 2.45, 0.32), (0, 2.62, 0.55), 0.14),
         box(BLK, (0.3, 0.3, 0.46), (0, 2.66, 0.68), (18, 0, 0), dc=(0, 0.02, 0.05), eB=(4, 0, 0)),
         box(OBS, (0.26, 0.08, 0.3), (0, 2.5, 0.78), (30, 0, 0), dc=(0, -0.05, 0), eB=(55, 0, 0))]
    for i, y in enumerate((1.95, 2.08, 2.21)):
        p.append(box("minecraft:gray_concrete", (0.54, 0.035, 0.04), (0, y, 0.36 + i * 0.04), (32, 0, 0)))
    for i, (y, z) in enumerate(((2.45, 0.02), (2.2, -0.08), (1.95, -0.12), (1.7, -0.12))):
        p.append(box(BS, (0.05, 0.24, 0.05), (0, y, z), (-45, 0, 0)))
    for i, x in enumerate((-0.18, 0, 0.18)):
        p.append(box("minecraft:black_stained_glass", (0.16, 0.95, 0.03), (x, 1.5, -0.2), (10, 0, 0), dc=(0.03 * (i - 1), 0, -0.06), eB=(22, 0, 0)))
    side = [box(RED, (0.1, 0.022, 0.02), (0.07, 2.72, 0.915), (0, 0, -8), glow=True),
            limb(BLK, (0.16, 1.45, 0.05), (0.18, 0.78, 0.28), 0.16, A2=(0.16, 1.45, 0.05), B2=(0.18, 0.82, 0.4)),
            limb(BLK, (0.18, 0.78, 0.28), (0.16, 0.06, 0.0), 0.13, A2=(0.18, 0.82, 0.4), B2=(0.16, 0.1, 0.25)),
            box(BS, (0.12, 0.06, 0.34), (0.16, 0.03, 0.12)),
            limb(BLK, (0.34, 2.3, 0.28), (0.44, 1.5, 0.42), 0.12, B2=(0.42, 2.05, 0.95)),
            limb(BLK, (0.44, 1.5, 0.42), (0.46, 0.75, 0.62), 0.1, A2=(0.42, 2.05, 0.95), B2=(0.46, 2.35, 1.6))]
    for k, dx in enumerate((-0.05, 0.0, 0.05)):
        side.append(limb(OBS, (0.46 + dx, 0.75, 0.62), (0.48 + dx * 2, 0.32, 0.86), 0.03, A2=(0.46 + dx, 2.35, 1.6), B2=(0.5 + dx * 2, 2.55, 2.0)))
    return p + sym(side)
RIGS["stalker"] = stalker()

# ------------------------------------------------------------------ Void Drifter: tinted bell, violet core, barbed swaying tentacles
def drifter():
    p = [box("minecraft:tinted_glass", (1.6, 0.7, 1.6), (0, 0.65, 0), dc=(0, 0.08, 0)),
         box(OBS, (1.1, 0.26, 1.1), (0, 1.1, 0), dc=(0, 0.08, 0)),
         box("minecraft:crying_obsidian", (0.55, 0.42, 0.55), (0, 0.6, 0), dc=(0, 0.08, 0), glow=True),
         box("minecraft:purple_stained_glass", (1.3, 0.5, 1.3), (0, 0.55, 0), dc=(0, 0.08, 0)),
         box(BLK, (0.4, 0.22, 0.4), (0, 0.22, 0), dc=(0, 0.08, 0))]
    for k in range(8):
        a = k * 45
        r = math.radians(a)
        p.append(box("minecraft:purple_stained_glass", (0.42, 0.28, 0.05), (0.8 * math.sin(r), 0.28, 0.8 * math.cos(r)), (30, a, 0), dc=(0, 0.12, 0), eB=(55, a, 0)))
    for k in range(6):
        r = math.radians(k * 60 + 30); x, z = 0.45 * math.sin(r), 0.45 * math.cos(r)
        sx, sz = math.sin(r) * 0.12, math.cos(r) * 0.12
        prev = (x, 0.2, z); prevB = (x, 0.28, z)
        for j in range(3):
            nxt = (x + sx * (j + 1) * 0.5, -0.5 - j * 0.65, z + sz * (j + 1) * 0.5)
            nxtB = (x - sx * (j + 1) * 1.2, -0.42 - j * 0.6, z - sz * (j + 1) * 1.2)
            p.append(limb(BLK if j < 2 else "minecraft:crying_obsidian", prev, nxt, 0.075 - j * 0.015, A2=prevB, B2=nxtB))
            prev, prevB = nxt, nxtB
        p.append(box(OBS, (0.04, 0.16, 0.04), (x + sx, -0.9, z + sz), (0, k * 60, 45), dc=(-sx * 2.2, 0.06, -sz * 2.2)))
    return p
RIGS["drifter"] = drifter()

# ------------------------------------------------------------------ Crystal Golem: 3.4-block rock titan, amethyst spikes, glowing chest core, huge fists
def golem():
    p = [box(TUFF, (1.4, 0.5, 1.0), (0, 1.45, 0)),
         box("minecraft:deepslate_tiles", (2.1, 1.35, 1.35), (0, 2.3, 0.1), (12, 0, 0)),
         box("minecraft:cobbled_deepslate", (1.6, 0.4, 1.1), (0, 3.0, 0.15), (12, 0, 0)),
         box("minecraft:amethyst_block", (0.55, 0.55, 0.12), (0, 2.3, 0.82), (12, 0, 0), glow=True),
         box("minecraft:crying_obsidian", (0.2, 0.7, 0.08), (0, 2.25, 0.86), (12, 0, 0), glow=True),
         box(BAS, (0.62, 0.52, 0.62), (0, 3.05, 0.72), (10, 0, 0), dc=(0, -0.08, 0.06), eB=(24, 0, 0)),
         box("minecraft:amethyst_block", (0.4, 0.06, 0.04), (0, 3.08, 1.04), (10, 0, 0), dc=(0, -0.08, 0.06), eB=(24, 0, 0), glow=True)]
    for (x, y, z, ex, ez, L) in ((0, 3.2, -0.4, -40, 0, 1.0), (0.45, 3.05, -0.45, -50, -18, 0.85), (-0.45, 3.05, -0.45, -50, 18, 0.85),
                                (0.2, 2.6, -0.6, -60, -10, 0.75), (-0.2, 2.6, -0.6, -60, 10, 0.75), (0, 2.0, -0.62, -70, 0, 0.6),
                                (0.55, 2.2, -0.55, -62, -25, 0.55), (-0.55, 2.2, -0.55, -62, 25, 0.55)):
        p.append(box("minecraft:amethyst_block", (0.22, L, 0.22), (x, y, z), (ex, 0, ez)))
    side = [limb(BAS, (0.55, 1.35, 0), (0.6, 0.15, 0.05), 0.68, A2=(0.55, 1.35, 0), B2=(0.6, 0.15, -0.1)),
            box("minecraft:cobbled_deepslate", (0.85, 0.28, 1.05), (0.6, 0.14, 0.15)),
            box(TUFF, (0.95, 0.75, 0.95), (1.2, 2.85, 0.05), (0, 0, -12)),
            limb(BAS, (1.3, 2.65, 0.1), (1.45, 1.55, 0.25), 0.6, B2=(1.5, 3.45, 0.6)),
            limb("minecraft:deepslate_tiles", (1.45, 1.55, 0.25), (1.5, 0.75, 0.5), 0.72, A2=(1.5, 3.45, 0.6), B2=(1.4, 4.0, 1.0)),
            box("minecraft:cobbled_deepslate", (0.95, 0.85, 0.95), (1.5, 0.55, 0.55), dc=(-0.1, 3.75, 0.55), eB=(-30, 0, 0)),
            box("minecraft:amethyst_block", (0.2, 0.7, 0.2), (1.35, 3.35, -0.05), (-20, 0, -28)),
            box("minecraft:amethyst_block", (0.16, 0.5, 0.16), (1.55, 3.2, 0.25), (15, 0, -40)),
            box("minecraft:amethyst_block", (0.08, 0.06, 0.04), (0.17, 3.1, 1.04), (10, 0, 0), dc=(0, -0.08, 0.06), eB=(24, 0, 0), glow=True)]
    return p + sym(side)
RIGS["golem"] = golem()

# ------------------------------------------------------------------ Mooncalf: grotesque armoured grub, circular toothed maw
def mooncalf():
    p = []
    segs = [(1.5, 1.4, 0.9, 1.9), (1.7, 1.6, 0.95, 0.95), (1.75, 1.65, 0.95, 0.0), (1.6, 1.5, 0.9, -0.95), (1.35, 1.25, 0.85, -1.85), (1.05, 0.95, 0.75, -2.65), (0.7, 0.62, 0.6, -3.3)]
    for i, (w, h, d, z) in enumerate(segs):
        bob = 0.08 if i % 2 else -0.06
        p.append(box("minecraft:white_terracotta", (w, h, d), (0, h / 2 + 0.05, z), dc=(0, bob, 0)))
        p.append(box("minecraft:tuff_bricks" if i % 2 else "minecraft:mud_bricks", (w + 0.08, 0.22, d * 0.8), (0, h + 0.12, z), (-6, 0, 0), dc=(0, bob, 0)))
        if 0 < i < 6:
            p.append(box(BLK, (w * 0.4, 0.1, 0.12), (0, 0.05, z + d / 2), dc=(0, 0, 0.05 if i % 2 else -0.05)))
    p += [box("minecraft:pink_terracotta", (1.5, 1.42, 0.5), (0, 0.8, 2.5), dc=(0, 0.06, 0.05)),
          box(BLK, (0.9, 0.9, 0.08), (0, 0.8, 2.76), dc=(0, 0.06, 0.08)),
          box("minecraft:red_terracotta", (0.5, 0.5, 0.06), (0, 0.8, 2.72), dc=(0, 0.06, 0.08))]
    for k in range(10):
        a = k * 36; r = math.radians(a)
        p.append(box(BONE, (0.1, 0.26, 0.1), (0.48 * math.sin(r), 0.8 + 0.48 * math.cos(r), 2.82), (25, 0, -a),
                     dc=(0.14 * math.sin(r), 0.06 + 0.14 * math.cos(r), 0.08), eB=(55, 0, -a)))
    side = [box(BLK, (0.08, 0.08, 0.04), (0.6, 1.25, 2.6)), box(BLK, (0.06, 0.06, 0.04), (0.66, 1.05, 2.55))]
    return p + sym(side)
RIGS["mooncalf"] = mooncalf()

# ------------------------------------------------------------------ Selenites: chitinous insect soldiers (drone / spitter / brute)
def selenite(variant):
    C1, C2, C3 = ("minecraft:black_terracotta", "minecraft:green_terracotta", "minecraft:brown_terracotta")
    if variant == "spitter": C1, C2, C3 = "minecraft:brown_terracotta", "minecraft:green_terracotta", "minecraft:black_terracotta"
    p = [box(C1, (0.5, 0.48, 0.4), (0, 1.48, 0.05), (12, 0, 0)),
         box(C2, (0.54, 0.34, 0.06), (0, 1.5, 0.27), (12, 0, 0)),
         box(C2, (0.36, 0.3, 0.4), (0, 1.97, 0.2), (18, 0, 0), dc=(0, 0.02, 0.05), eB=(6, 0, 0)),
         box(C1, (0.3, 0.12, 0.28), (0, 2.14, 0.12), (10, 0, 0), dc=(0, 0.02, 0.05), eB=(0, 0, 0)),
         box(C1, (0.44, 0.2, 0.26), (0, 1.12, -0.02))]
    if variant == "spitter":
        p += [box("minecraft:slime_block", (0.78, 0.78, 0.85), (0, 1.15, -0.55), (-18, 0, 0), dc=(0, 0.04, -0.04)),
              box("minecraft:verdant_froglight", (0.5, 0.5, 0.58), (0, 1.15, -0.55), (-18, 0, 0), dc=(0, 0.04, -0.04), glow=True),
              limb(C3, (0, 1.88, 0.38), (0, 1.75, 0.7), 0.07, B2=(0, 1.9, 0.78))]
    else:
        p += [box(C3, (0.58, 0.62, 0.78), (0, 1.1, -0.5), (-22, 0, 0), dc=(0, 0.03, -0.03)),
              box(C1, (0.62, 0.12, 0.6), (0, 1.42, -0.55), (-22, 0, 0), dc=(0, 0.03, -0.03))]
    for z in (0.02, -0.25, -0.52):
        p.append(box(C1, (0.06, 0.2, 0.06), (0, 1.62 - (z + 0.5) * -0.3, z - 0.05), (-40, 0, 0)))
    side = [box("minecraft:shroomlight", (0.14, 0.14, 0.09), (0.15, 2.02, 0.36), (0, 22, 0), glow=True),
            box(C1, (0.05, 0.05, 0.3), (0.08, 1.86, 0.48), (0, -18, 0), dc=(0.03, 0, -0.02), eB=(0, -48, 0)),
            limb(C3, (0.1, 2.2, 0.25), (0.25, 2.62, 0.05), 0.025, B2=(0.32, 2.55, 0.35)),
            box(C1, (0.08, 0.3, 0.08), (0.3, 1.82, -0.02), (0, 0, -30)),
            limb(C1, (0.24, 1.6, 0.0), (0.12, 0.85, 0.22), 0.13, A2=(0.24, 1.6, 0.0), B2=(0.12, 0.9, 0.35)),
            limb(C3, (0.12, 0.85, 0.22), (0.14, 0.06, -0.05), 0.11, A2=(0.12, 0.9, 0.35), B2=(0.14, 0.1, 0.2)),
            box(C1, (0.1, 0.06, 0.3), (0.14, 0.03, 0.05)),
            limb(C2, (0.3, 1.66, 0.12), (0.42, 1.3, 0.3), 0.08, B2=(0.44, 1.7, 0.55)),
            limb(C2, (0.42, 1.3, 0.3), (0.4, 1.0, 0.62), 0.07, A2=(0.44, 1.7, 0.55), B2=(0.4, 1.85, 0.95)),
            limb(C3, (0.26, 1.42, 0.16), (0.36, 1.2, 0.42), 0.06, B2=(0.36, 1.45, 0.62)),
            limb(C1, (0.36, 1.2, 0.42), (0.3, 1.25, 0.66), 0.05, A2=(0.36, 1.45, 0.62), B2=(0.3, 1.58, 0.86))]
    parts = p + sym(side)
    if variant == "selenite":
        parts += [limb("minecraft:iron_block", (0.4, 0.7, 0.45), (0.4, 2.6, 0.75), 0.05, A2=(0.4, 1.0, 0.85), B2=(0.4, 2.2, 1.85)),
                  limb(GRY, (0.4, 2.6, 0.75), (0.4, 2.95, 0.82), 0.12, A2=(0.4, 2.2, 1.85), B2=(0.4, 2.35, 2.2), tz=0.03)]
    return parts
RIGS["selenite"] = selenite("selenite")
RIGS["spitter"] = selenite("spitter")
def brute():
    base = scale_rig(selenite("brute"), 1.45)
    extra = [box("minecraft:polished_blackstone_bricks", (0.95, 0.3, 0.7), (0, 2.45, 0.05), (12, 0, 0)),
             box("minecraft:polished_blackstone_bricks", (0.85, 0.22, 0.95), (0, 1.95, -0.75), (-22, 0, 0))]
    side = [limb(BONE, (0.15, 3.15, 0.2), (0.35, 3.55, 0.05), 0.09, B2=(0.38, 3.6, 0.15)),
            limb(BONE, (0.35, 3.55, 0.05), (0.32, 3.8, 0.35), 0.07, A2=(0.38, 3.6, 0.15), B2=(0.34, 3.88, 0.42)),
            box("minecraft:polished_blackstone_bricks", (0.5, 0.35, 0.5), (0.5, 2.55, 0.0), (0, 0, -15)),
            box(BS, (0.08, 0.35, 0.08), (0.58, 2.8, -0.05), (0, 0, -25)),
            limb("minecraft:black_terracotta", (0.55, 2.35, 0.1), (0.75, 1.6, 0.45), 0.2, B2=(0.75, 2.75, 0.75)),
            limb("minecraft:black_terracotta", (0.75, 1.6, 0.45), (0.7, 1.0, 0.9), 0.24, A2=(0.75, 2.75, 0.75), B2=(0.7, 3.1, 1.4)),
            box(BS, (0.3, 0.3, 0.32), (0.7, 0.9, 1.02), dc=(0, 2.25, 0.5))]
    return base + extra + sym(side)
RIGS["brute"] = brute()

# ------------------------------------------------------------------ Mining Drone: industrial hazard-striped robot, red lens, laser emitter, rotors
def mdrone():
    p = [box(GRY, (0.75, 0.42, 0.75), (0, 1.15, 0), dc=(0, 0.06, 0)),
         box(BLK, (0.6, 0.12, 0.6), (0, 1.42, 0), dc=(0, 0.06, 0)),
         box("minecraft:yellow_concrete", (0.78, 0.08, 0.78), (0, 1.0, 0), dc=(0, 0.06, 0)),
         box(BLK, (0.8, 0.04, 0.8), (0, 1.06, 0), dc=(0, 0.06, 0)),
         box(BLK, (0.32, 0.3, 0.1), (0, 1.17, 0.4), dc=(0, 0.06, 0)),
         box(RED, (0.2, 0.2, 0.04), (0, 1.17, 0.46), dc=(0, 0.06, 0), glow=True),
         box(DS, (0.14, 0.14, 0.45), (0, 0.88, 0.25), (8, 0, 0), dc=(0, 0.06, -0.06)),
         box(RED, (0.07, 0.07, 0.04), (0, 0.85, 0.48), dc=(0, 0.06, -0.06), glow=True),
         box("minecraft:lightning_rod", (0.3, 0.45, 0.3), (0.12, 1.65, -0.15), dc=(0, 0.06, 0))]
    side = []
    for sz in (1, -1):
        a = 45 if sz > 0 else 135
        side.append(box(BS, (0.06, 0.06, 0.62), (0.32, 1.25, 0.32 * sz), (0, a, 0), dc=(0, 0.06, 0)))
        side.append(box("minecraft:gray_carpet", (0.5, 0.06, 0.5), (0.55, 1.32, 0.55 * sz), (0, 0, 0), dc=(0, 0.06, 0), eB=(0, 45, 0)))
        side.append(box("minecraft:magma_block", (0.06, 0.12, 0.2), (0.39, 1.12, 0.1 * sz), dc=(0, 0.06, 0), glow=True))
    return p + sym(side)
RIGS["mdrone"] = mdrone()

# ------------------------------------------------------------------ Sentry Turret: armoured dome, twin barrels, red scanner
def turret():
    p = [box("minecraft:deepslate_tiles", (1.2, 0.22, 1.2), (0, 0.11, 0)),
         box(GRY, (0.9, 0.45, 0.9), (0, 0.45, 0)),
         box(BS, (0.8, 0.32, 0.8), (0, 0.82, -0.02)),
         box(BS, (0.5, 0.15, 0.5), (0, 1.02, -0.05)),
         box(BLK, (0.45, 0.16, 0.08), (0, 0.78, 0.42)),
         box(RED, (0.32, 0.06, 0.04), (0, 0.8, 0.465), glow=True),
         box("minecraft:yellow_concrete", (0.92, 0.06, 0.92), (0, 0.62, 0)),
         box(BLK, (0.94, 0.03, 0.94), (0, 0.66, 0))]
    side = [box(BLK, (0.13, 0.13, 0.9), (0.2, 0.6, 0.65), dc=(0, 0, -0.2)),
            box(DS, (0.17, 0.17, 0.12), (0.2, 0.6, 1.08), dc=(0, 0, -0.2)),
            box("minecraft:magma_block", (0.08, 0.08, 0.03), (0.2, 0.6, 1.15), dc=(0, 0, -0.2), glow=True),
            limb(DS, (0.35, 0.22, 0.35), (0.62, 0.0, 0.62), 0.1),
            limb(DS, (0.35, 0.22, -0.35), (0.62, 0.0, -0.62), 0.1),
            box("minecraft:yellow_concrete", (0.12, 0.25, 0.32), (0.5, 0.45, -0.1))]
    return p + sym(side)
RIGS["turret"] = turret()

# ------------------------------------------------------------------ Mutated Miner: torn suit, cracked glowing visor, tumours, one long mutated arm
def miner():
    p = [box("minecraft:orange_terracotta", (0.52, 0.62, 0.3), (0, 1.3, 0.05), (14, 0, 0)),
         box(BLK, (0.2, 0.2, 0.32), (0.12, 1.15, 0.06), (14, 0, 20)),
         box("minecraft:gray_concrete", (0.46, 0.18, 0.26), (0, 0.95, 0)),
         box("minecraft:white_stained_glass", (0.44, 0.42, 0.44), (0, 1.84, 0.18), (22, 0, 8), dc=(0, -0.04, 0.05), eB=(34, 0, 14)),
         box("minecraft:lime_stained_glass", (0.3, 0.12, 0.04), (0, 1.86, 0.41), (22, 0, 8), dc=(0, -0.04, 0.05), eB=(34, 0, 14), glow=True),
         box("minecraft:verdant_froglight", (0.1, 0.06, 0.04), (0.06, 1.87, 0.40), (22, 0, 8), dc=(0, -0.04, 0.05), eB=(34, 0, 14), glow=True),
         box(DS, (0.4, 0.5, 0.18), (0, 1.35, -0.2), (14, 0, 0)),
         limb("minecraft:iron_bars", (0.12, 1.55, -0.28), (0.25, 1.95, -0.1), 0.05),
         box("minecraft:nether_wart_block", (0.32, 0.28, 0.3), (0.26, 1.68, 0.0), (10, 20, 15)),
         box("minecraft:warped_wart_block", (0.22, 0.2, 0.22), (0.36, 1.55, 0.12), (0, 35, 0)),
         box("minecraft:sculk", (0.36, 0.3, 0.28), (-0.22, 1.62, -0.05), (0, -20, -12)),
         box("minecraft:nether_wart_block", (0.18, 0.18, 0.18), (-0.08, 1.15, 0.22), (20, 10, 0)),
         limb("minecraft:orange_terracotta", (-0.3, 1.55, 0.1), (-0.36, 1.05, 0.3), 0.14, B2=(-0.36, 1.4, 0.6)),
         limb(GRY, (-0.36, 1.05, 0.3), (-0.34, 0.75, 0.45), 0.12, A2=(-0.36, 1.4, 0.6), B2=(-0.34, 1.45, 0.95)),
         limb("minecraft:sculk", (0.3, 1.55, 0.1), (0.42, 0.95, 0.4), 0.17, B2=(0.42, 1.55, 0.75)),
         limb("minecraft:nether_wart_block", (0.42, 0.95, 0.4), (0.44, 0.2, 0.6), 0.15, A2=(0.42, 1.55, 0.75), B2=(0.44, 1.75, 1.45))]
    for k, dx in enumerate((-0.05, 0.03, 0.1)):
        p.append(limb(BONE, (0.44 + dx * 0.5, 0.2, 0.6), (0.46 + dx, -0.05, 0.82), 0.035, A2=(0.44 + dx * 0.5, 1.75, 1.45), B2=(0.46 + dx, 1.8, 1.75)))
    side = [limb(GRY, (0.12, 0.95, 0.0), (0.14, 0.48, 0.12), 0.17, B2=(0.14, 0.5, 0.25)),
            limb("minecraft:orange_terracotta", (0.14, 0.48, 0.12), (0.13, 0.05, -0.02), 0.15, A2=(0.14, 0.5, 0.25), B2=(0.13, 0.08, 0.15)),
            box(BLK, (0.17, 0.1, 0.28), (0.13, 0.05, 0.05))]
    return p + sym(side)
RIGS["miner"] = miner()

# ------------------------------------------------------------------ Citadel Sentinel: 3.1-block ancient knight construct, cyan visor, halberd
def sentinel():
    p = [box("minecraft:deepslate_tiles", (0.7, 0.85, 0.42), (0, 2.0, 0)),
         box(OBS, (0.5, 0.35, 0.36), (0, 1.48, 0)),
         box("minecraft:polished_deepslate", (0.62, 0.2, 0.4), (0, 1.25, 0)),
         box("minecraft:deepslate_tiles", (0.42, 0.5, 0.44), (0, 2.72, 0.02), dc=(0, 0, 0.02)),
         box(BLK, (0.36, 0.06, 0.04), (0, 2.76, 0.245)),
         box(CYAN, (0.3, 0.035, 0.03), (0, 2.76, 0.26), glow=True),
         box(DS, (0.08, 0.35, 0.36), (0, 3.08, 0.02)),
         box(CYAN, (0.05, 0.6, 0.03), (0, 2.0, 0.215), glow=True),
         box("minecraft:gray_stained_glass", (0.6, 1.2, 0.04), (0, 1.75, -0.25), (6, 0, 0), dc=(0, 0, -0.08), eB=(16, 0, 0))]
    side = [box(OBS, (0.42, 0.28, 0.5), (0.48, 2.45, 0.0), (0, 0, -18)),
            box(DS, (0.08, 0.35, 0.08), (0.58, 2.7, 0.0), (0, 0, -30)),
            limb("minecraft:deepslate_tiles", (0.18, 1.2, 0.0), (0.2, 0.62, 0.08), 0.24, B2=(0.2, 0.65, 0.22)),
            limb(DS, (0.2, 0.62, 0.08), (0.18, 0.06, 0.0), 0.2, A2=(0.2, 0.65, 0.22), B2=(0.18, 0.08, 0.18)),
            box(OBS, (0.22, 0.1, 0.36), (0.18, 0.05, 0.06)),
            limb("minecraft:deepslate_tiles", (0.48, 2.3, 0.0), (0.55, 1.7, 0.2), 0.18, B2=(0.55, 2.15, 0.6)),
            limb(DS, (0.55, 1.7, 0.2), (0.52, 1.35, 0.55), 0.16, A2=(0.55, 2.15, 0.6), B2=(0.52, 2.55, 0.9))]
    halberd = [limb(DS, (0.52, 0.2, 0.62), (0.52, 3.4, 0.4), 0.07, A2=(0.52, 1.6, 0.6), B2=(0.52, 3.6, 2.2)),
               limb("minecraft:dark_prismarine", (0.52, 2.9, 0.47), (0.52, 3.35, 0.82), 0.05, A2=(0.52, 3.2, 1.6), B2=(0.52, 3.3, 2.1), tz=0.42),
               limb(CYAN, (0.52, 3.3, 0.41), (0.52, 3.75, 0.38), 0.05, A2=(0.52, 3.55, 2.15), B2=(0.52, 3.68, 2.6), glow=True)]
    return p + sym(side) + halberd
RIGS["sentinel"] = sentinel()

# ------------------------------------------------------------------ Phase Wraith: ragged dark robes, bone skull mask, purple eyes, trailing wisps
def wraith():
    p = [box(BLK, (0.62, 0.8, 0.45), (0, 1.25, 0), dc=(0, 0.08, 0)),
         box("minecraft:black_wool", (0.66, 0.5, 0.56), (0, 1.75, 0.02), dc=(0, 0.08, 0)),
         box(BONE, (0.3, 0.34, 0.08), (0, 1.72, 0.28), dc=(0, 0.08, 0)),
         box(BLK, (0.18, 0.06, 0.04), (0, 1.62, 0.33), dc=(0, 0.08, 0)),
         box("minecraft:purple_wool", (0.7, 0.12, 0.6), (0, 2.02, 0.0), (-8, 0, 0), dc=(0, 0.08, 0))]
    for i in range(6):
        x = -0.28 + i * 0.112
        L = 0.8 + (i % 3) * 0.25
        p.append(box("minecraft:black_wool" if i % 2 else "minecraft:purple_wool", (0.1, L, 0.06), (x, 0.85 - L / 2, -0.05 + (i % 2) * 0.12), (8, 0, 0),
                     dc=(0.05 * (1 if i % 2 else -1), 0.08, -0.12), eB=(24, 0, 0)))
    for i in range(3):
        p.append(box("minecraft:purple_stained_glass", (0.18, 0.5, 0.04), (-0.18 + i * 0.18, 0.1 - i * 0.12, -0.15), (12, 0, 0), dc=(0.08 * (i - 1), 0.12, -0.2), eB=(30, 0, 0)))
    side = [box("minecraft:magenta_concrete", (0.07, 0.06, 0.02), (0.07, 1.77, 0.33), dc=(0, 0.08, 0), glow=True),
            limb(BLK, (0.3, 1.6, 0.05), (0.42, 1.15, 0.3), 0.14, A2=(0.3, 1.68, 0.05), B2=(0.42, 1.72, 0.65)),
            limb(BONE, (0.42, 1.15, 0.3), (0.44, 0.95, 0.5), 0.07, A2=(0.42, 1.72, 0.65), B2=(0.44, 1.85, 0.95))]
    for k, dx in enumerate((-0.04, 0.0, 0.04)):
        side.append(limb(BONE, (0.44 + dx, 0.95, 0.5), (0.46 + dx * 2, 0.7, 0.68), 0.025, A2=(0.44 + dx, 1.85, 0.95), B2=(0.46 + dx * 2, 1.95, 1.25)))
    return p + sym(side)
RIGS["wraith"] = wraith()

# ------------------------------------------------------------------ Void Reaver: endgame apex predator - hunched obsidian quadruped, scythe forelimbs, glowing void eyes
def reaver():
    PUR, CRY, AME = "minecraft:purple_concrete", "minecraft:crying_obsidian", "minecraft:amethyst_block"
    p = [box(OBS, (1.25, 0.95, 2.1), (0, 2.0, -0.1), dc=(0, 0.06, 0)),
         box(CRY, (1.05, 0.85, 0.7), (0, 2.25, 0.85), (14, 0, 0), dc=(0, 0.06, 0)),
         box(BLK, (1.0, 0.6, 0.9), (0, 1.6, -0.9), (-6, 0, 0)),
         limb(BLK, (0, 2.45, 1.1), (0, 2.75, 1.75), 0.48, A2=(0, 2.5, 1.1), B2=(0, 2.6, 1.85)),
         box(BLK, (0.72, 0.55, 0.95), (0, 2.8, 2.05), (8, 0, 0), dc=(0, -0.12, 0.12), eB=(-4, 0, 0)),
         box(OBS, (0.62, 0.16, 0.85), (0, 2.48, 2.1), (22, 0, 0), dc=(0, -0.16, 0.12), eB=(48, 0, 0)),
         box(PUR, (0.5, 0.05, 0.6), (0, 2.58, 2.15), (22, 0, 0), dc=(0, -0.16, 0.12), eB=(40, 0, 0), glow=True)]
    for i, z in enumerate((-1.0, -0.55, -0.1, 0.35, 0.8)):
        p.append(box(BS, (0.13, 0.55 - abs(z) * 0.15, 0.13), (0, 2.65, z), (-32, 0, 0), dc=(0, 0.06, 0)))
    for i, (a, b, t) in enumerate((((0, 1.8, -1.2), (0, 1.65, -1.9), 0.38), ((0, 1.65, -1.9), (0, 1.35, -2.6), 0.28), ((0, 1.35, -2.6), (0, 1.0, -3.2), 0.18))):
        p.append(limb(BLK if i < 2 else OBS, a, b, t, A2=(a[0] + 0.25 * i, a[1], a[2]), B2=(b[0] + 0.3 * (i + 1), b[1], b[2])))
    p.append(box(AME, (0.22, 0.22, 0.4), (0, 0.95, -3.4), (20, 0, 0), dc=(0.95, 0, 0), glow=True))
    side = [box("minecraft:magenta_concrete", (0.14, 0.07, 0.02), (0.2, 2.92, 2.53), dc=(0, -0.12, 0.12), glow=True),
            box("minecraft:red_concrete", (0.06, 0.05, 0.02), (0.34, 2.78, 2.5), dc=(0, -0.12, 0.12), glow=True),
            box(BONE, (0.06, 0.18, 0.06), (0.22, 2.32, 2.45), (12, 0, 0), dc=(0, -0.16, 0.12)),
            box(BONE, (0.06, 0.14, 0.06), (0.1, 2.33, 2.5), (12, 0, 0), dc=(0, -0.16, 0.12)),
            # rear legs
            limb(BLK, (0.55, 1.75, -0.8), (0.8, 0.95, -1.05), 0.34, A2=(0.55, 1.8, -0.8), B2=(0.82, 1.0, -0.6)),
            limb(OBS, (0.8, 0.95, -1.05), (0.72, 0.05, -0.7), 0.24, A2=(0.82, 1.0, -0.6), B2=(0.74, 0.1, -0.2)),
            box(BS, (0.32, 0.1, 0.5), (0.72, 0.05, -0.55)),
            # front legs
            limb(BLK, (0.6, 1.85, 0.5), (0.85, 1.0, 0.7), 0.3, A2=(0.6, 1.9, 0.5), B2=(0.85, 1.05, 0.25)),
            limb(OBS, (0.85, 1.0, 0.7), (0.78, 0.05, 0.85), 0.22, A2=(0.85, 1.05, 0.25), B2=(0.8, 0.1, 0.4)),
            box(BS, (0.3, 0.1, 0.45), (0.78, 0.05, 0.95)),
            # scythe forelimbs (raised in pose B)
            limb(BLK, (0.6, 2.4, 1.1), (1.0, 1.95, 1.75), 0.24, A2=(0.6, 2.5, 1.1), B2=(1.0, 3.2, 1.55)),
            limb(OBS, (1.0, 1.95, 1.75), (0.9, 1.15, 2.6), 0.09, A2=(1.0, 3.2, 1.55), B2=(0.95, 3.85, 2.55), tz=0.42),
            limb(AME, (1.0, 1.9, 1.95), (0.92, 1.12, 2.82), 0.04, A2=(1.0, 3.25, 1.75), B2=(0.97, 3.75, 2.8), tz=0.08, glow=True)]
    return p + sym(side)
RIGS["reaver"] = reaver()

if __name__ == "__main__":
    for k, v in RIGS.items(): print(k, len(v))
