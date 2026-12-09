"""Beast SMP creatures v3: rounder bodies (bevelled boxes), stronger silhouettes, more detail.
Same bone names as v2 so every attack animation keeps working; the v2 animation sets are reused (cobra gets new idle/walk).
Front = -Z, +x = creature's left, units = model pixels (16 = 1 block)."""
import math, os, sys, random
sys.path.insert(0, os.path.dirname(__file__))
from beastkit import Model, Paint, Fur, eyes, both, stripes, spots, cyc, clamp, mix
import beasts2
from beasts2 import kraken_anims, Z0

def rbox(bone, c, s, paint, r=1.0, rot=(0, 0, 0)):
    """bevelled box: three overlapping boxes so edges read rounded instead of sharp"""
    cx, cy, cz = c; sx, sy, sz = s
    r = min(r, sx / 3, sy / 3, sz / 3)
    kw = dict(rot=rot, pivot=c) if any(rot) else {}
    for d in ((sx, sy - 2 * r, sz - 2 * r), (sx - 2 * r, sy, sz - 2 * r), (sx - 2 * r, sy - 2 * r, sz)):
        bone.cube(tuple(c[i] - d[i] / 2 for i in range(3)), d, paint, **kw)     # cube(), never the (patchable) box()

def with_anims(m, src):
    """copy the v2 animation set (same bone names)"""
    m.anims = {k: v for k, v in src().anims.items()}
    return m

def ring_pattern(color, inner=None, faces=("up",)):
    """oval ring mark (cobra spectacle)"""
    def f(im, face, rng, cube):
        if face not in faces: return
        w, h = im.size; px = im.load()
        cx, cy = w / 2, h * 0.55
        for y in range(h):
            for x in range(w):
                d = ((x - cx) / (w * 0.32)) ** 2 + ((y - cy) / (h * 0.22)) ** 2
                if 0.55 < d < 1.0: px[x, y] = clamp(color) + (255,)
                elif inner and d <= 0.55: px[x, y] = clamp(inner) + (255,)
    return f

def bands(color, every=8, width=2, faces=("east", "west", "up")):
    """crossbands along the length (z) of a cube"""
    def f(im, face, rng, cube):
        if face not in faces: return
        w, h = im.size; px = im.load()
        horiz = face == "up"            # up face: z runs along image y
        n = h if horiz else w
        for s0 in range(every // 2, n, every):
            for d in range(width):
                a = s0 + d
                if a >= n: continue
                for k in range(w if horiz else h):
                    if rng.random() < 0.9:
                        if horiz: px[k, a] = clamp(color) + (255,)
                        else: px[a, k] = clamp(color) + (255,)
    return f

def scales_overlay(dark=0.82, every=3):
    """small diamond scale grid"""
    def f(im, face, rng, cube):
        w, h = im.size; px = im.load()
        for y in range(h):
            for x in range(w):
                if (x + y) % every == 0 or (x - y) % every == 0:
                    c = px[x, y]; px[x, y] = clamp([v * dark for v in c[:3]]) + (255,)
    return f


# ====================================================================== KRAKEN v3: colossal armoured octopus-squid
def kraken():
    m = Model("kraken", seed=21)
    rr = random.Random(21)
    skin = Fur((112, 22, 40), belly=(190, 96, 92), back=(62, 8, 26), strand=0.12, dark=0.86, light=1.07,
               pattern=spots((150, 44, 62), r=1))
    skin_l = Fur((134, 36, 52), belly=(206, 118, 108), back=(82, 16, 32), strand=0.1)
    plate = Fur((58, 12, 28), back=(34, 6, 16), strand=0.08, pattern=spots((22, 2, 10), r=2))
    sucker = Paint((236, 182, 164), noise=0.05, pattern=spots((150, 62, 70), r=2, faces=("down", "up", "east", "west")))
    lum = Paint((70, 250, 236), noise=0.03)
    bone_c = Paint((230, 220, 198), noise=0.04)
    beak = Paint((26, 20, 22), noise=0.05)
    Y = 34
    body = m.bone("body", (0, Y, 4))
    secs = [(16, 34, 32, 16), (31, 33, 31, 14), (44, 28, 26, 12), (55, 21, 20, 10), (63, 14, 14, 8), (69, 7, 7, 5)]
    for i, (z, w, h, L) in enumerate(secs):
        y = Y + 2 + i * 0.8
        rbox(body, (0, y, z), (w, h, L), skin, r=4 if i < 3 else 2)
        if i < 5:
            body.box((0, y + h / 2 - 0.2, z), (w * 0.72, 2.2, L * 0.8), plate, rot=(-5, 0, 0))            # armour plate
            body.box((0, y + h / 2 + 0.6, z - L * 0.35), (w * 0.6, 0.8, 1.2), bone_c)                      # plate rim
        for sx in (-1, 1):                                                                                  # glowing veins
            body.box((sx * (w / 2 + 0.05), y + h * 0.12, z), (0.4, 1.0, L * 0.7), lum, glow=True)
            body.box((sx * (w / 2 + 0.05), y - h * 0.18, z - L * 0.2), (0.4, 0.8, L * 0.45), lum, glow=True)
    for sx in (-1, 1):                                                                                      # wide fins, two lobes
        body.box((sx * 14, Y + 6, 62), (22, 2.6, 18), skin_l, rot=(0, sx * 24, sx * -10))
        body.box((sx * 20, Y + 5.2, 70), (14, 2, 10), skin_l, rot=(0, sx * 40, sx * -14))
        body.box((sx * 24.5, Y + 4.6, 62), (1.0, 0.6, 14), lum, rot=(0, sx * 24, sx * -10), glow=True)
    for k in range(8):                                                                                      # curved bone spines on the ridge
        z = 9 + k * 7.8; hgt = 9 - abs(k - 2) * 1.1
        yb = Y + 18.5 - k * 0.9
        body.box((0, yb + hgt / 2, z), (2.8, hgt, 3.2), bone_c, rot=(-30, 0, 0))
        body.box((0, yb + hgt + 1.2, z + 2.6), (1.6, 3.4, 1.8), bone_c, rot=(-55, 0, 0))
    head = body.bone("head", (0, Y, 2))
    rbox(head, (0, Y, -1), (31, 27, 17), skin_l, r=4)
    head.box((0, Y + 12.4, -2), (24, 4, 15), plate)                                                         # armoured crown
    for k in range(5): head.box((-8 + k * 4, Y + 14.8, -6 + (k % 2)), (1.6, 3.2, 1.6), bone_c, rot=(-20, 0, 0))   # crown studs
    for sx in (-1, 1):
        head.box((sx * 15.6, Y + 3, -3), (0.8, 11, 12), Paint((255, 184, 24), noise=0.04), glow=True)        # eye
        head.box((sx * 16.0, Y + 3, -3), (0.6, 10, 2.6), Paint((8, 4, 2), noise=0.0))                        # slit pupil
        head.box((sx * 15.3, Y + 9.4, -3), (2.4, 2.6, 15), plate, rot=(0, 0, sx * -12))                      # heavy brow
        head.box((sx * 15.3, Y - 3.6, -3), (1.8, 1.8, 13), plate)
        h1 = head.box((sx * 12, Y + 13, 3), (3.4, 3.4, 9), bone_c, rot=(-28, sx * -10, sx * -22))           # swept-back horns
        head.box((sx * 14.2, Y + 16.4, 9.6), (2.4, 2.4, 7), bone_c, rot=(-48, sx * -14, sx * -26))
        head.box((sx * 15.6, Y + 20.4, 14), (1.4, 1.4, 4.5), bone_c, rot=(-70, sx * -16, sx * -28))
    # the maw: ring of hooked teeth around a black beak
    head.box((0, Y - 1, -9.8), (14, 13, 1.2), Paint((44, 8, 18), noise=0.05))
    for i in range(16):
        a = 2 * math.pi * i / 16
        head.box((6.4 * math.sin(a), Y - 1 + 5.8 * math.cos(a), -11), (1.2, 1.2, 3.2), bone_c,
                 rot=(-18 * math.cos(a), 18 * math.sin(a), 0))
    head.box((0, Y - 0.5, -11.2), (6, 6, 3), beak)
    head.box((0, Y - 2.6, -13.2), (3.6, 3, 2.6), beak, rot=(25, 0, 0))
    # 8 arms: thick bases, flared out, tips curl back in like a grasping cage
    for i in range(8):
        a = math.radians(22.5 + 45 * i)
        sx, sy = math.sin(a), math.cos(a)
        px, py = 11.5 * sx, Y + 10.5 * sy
        parent = head; z0 = -9
        for j in range(5):
            L = 15 - j * 1.6; th = 8.6 - j * 1.45
            if j == 0: r = (30 * sy, -30 * sx, 0)
            else: c = -8 - j * 2.5 + rr.uniform(-2, 2); r = (c * sy, -c * sx, rr.uniform(-6, 6))
            b = parent.bone(f"arm{i}_{j}", (px, py, z0), rot=r)
            rbox(b, (px, py, z0 - L / 2), (th, th, L), skin, r=1.2 if th > 4 else 0.6)
            b.box((px - sx * th * 0.34, py - sy * th * 0.34, z0 - L / 2), (th * 0.7, th * 0.7, L * 0.92), sucker)
            if j < 4:
                for q in range(2):
                    b.box((px + sx * th * 0.5, py + sy * th * 0.5, z0 - L * (0.3 + q * 0.4)), (1.4, 1.4, 2.4), bone_c,
                          rot=(30 * sy, -30 * sx, 0))                                                         # hooks on the outer side
            b.box((px + sx * th * 0.47, py + sy * th * 0.47, z0 - L / 2), (0.4, 0.4, L * 0.6), lum, glow=True)
            parent = b; z0 -= L
        parent.box((px, py, z0 - 2.5), (1.8, 1.8, 5), bone_c, rot=(-25 * sy, 25 * sx, 0))                     # tip claw
    # 2 feeding tentacles with spiked clubs
    for side in (-1, 1):
        parent = head; px, py, z0 = side * 5, Y - 6, -11
        for j in range(7):
            L = 13
            b = parent.bone(f"tent{'l' if side > 0 else 'r'}_{j}", (px, py, z0),
                            rot=((-12, -side * 6, 0) if j == 0 else (rr.uniform(-6, 6), rr.uniform(-6, 6), 0)))
            rbox(b, (px, py, z0 - L / 2), (3.8, 3.8, L), skin_l, r=0.6)
            b.box((px, py - 1.6, z0 - L / 2), (2.6, 1.0, L * 0.9), sucker)
            parent = b; z0 -= L
        rbox(parent, (px, py, z0 - 6), (9, 6, 13), plate, r=1.5)
        parent.box((px, py - 2.6, z0 - 6), (7, 1.4, 12), sucker)
        for k in range(8):
            ang = 2 * math.pi * k / 8
            parent.box((px + 4.6 * math.sin(ang), py + 3.4 * math.cos(ang), z0 - 3 - (k % 4) * 2.6), (1.0, 1.0, 3.0), bone_c,
                       rot=(-60 * math.cos(ang), 60 * math.sin(ang), 0))
        parent.box((px, py, z0 - 13.5), (2, 2, 3.5), bone_c)
    kraken_anims(m)
    return m


# ====================================================================== KING COBRA v3: coiled at rest, head up, spectacled hood
def cobra():
    m = Model("cobra", seed=47)
    olive, dark, pale = (70, 68, 34), (34, 32, 18), (206, 196, 140)
    scale = Fur(olive, belly=(222, 212, 160), back=dark, strand=0.05, dark=0.95, light=1.04,
                pattern=bands((214, 202, 130), every=9, width=1), overlay=scales_overlay(0.88))
    head_p = Fur((78, 74, 38), belly=(226, 216, 168), back=(46, 44, 24), strand=0.05, overlay=scales_overlay(0.9, 4))
    NSEG = 12
    body = m.bone("body", (0, 3, -2))
    segs = []; rest = []
    prev = body; z = -2
    for i in range(NSEG):
        w = 6.6 if i < 3 else 6.6 - 4.6 * (i - 3) / (NSEG - 4)
        L = 4.8
        yaw = 0 if i == 0 else (12 if i < 3 else 30)                     # the rear body wraps into a coil
        b = prev.bone(f"seg{i}", (0, 3, z), rot=(0, yaw, 0)) if i > 0 else prev
        rbox(b, (0, 3, z + L / 2), (w, w * 0.78, L + 0.7), scale, r=1.0 if w > 3 else 0.4)
        segs.append(b.name); rest.append(yaw); prev = b; z += L
    neck = body.bone("neck", (0, 3, -2))
    rbox(neck, (0, 3.2, -8.5), (6.0, 4.8, 13), scale, r=1.0)
    neck.box((0, 1.2, -8.5), (4.4, 1.2, 12), Fur((226, 216, 168), strand=0.04, pattern=stripes((180, 170, 120), every=3, axis="h", faces=("down",))))
    hd = neck.bone("head", (0, 3.2, -15))
    rbox(hd, (0, 3.6, -18.6), (7.4, 4.2, 7.6), head_p, r=1.0)
    hd.box((0, 5.9, -18.2), (6.2, 0.8, 6.0), Fur((54, 50, 26), strand=0.03))                      # big crown scales
    hd.box((0, 3.4, -22.9), (5.0, 3.0, 1.6), head_p)                                                # snout
    for sx in (-1, 1):
        hd.box((sx * 3.62, 4.4, -20.2), (0.3, 1.5, 1.8), Paint((236, 186, 36), noise=0), glow=True)
        hd.box((sx * 3.72, 4.4, -20.2), (0.2, 1.5, 0.5), Paint((8, 6, 4), noise=0))
        hd.box((sx * 3.3, 5.5, -20.0), (1.2, 0.6, 2.6), Paint((38, 34, 18), noise=0.03))           # brow scale
    jaw = hd.bone("jaw", (0, 1.8, -15.5))
    jaw.box((0, 1.6, -19.2), (5.6, 1.1, 7.2), Fur((226, 216, 168), strand=0.05))
    jaw.box((0, 1.3, -23.6), (0.5, 0.3, 2.6), Paint((190, 30, 44), noise=0))                       # forked tongue
    for sx in (-1, 1):
        jaw.box((sx * 0.5, 1.3, -25.2), (0.3, 0.3, 1.0), Paint((190, 30, 44), noise=0), rot=(0, sx * 20, 0))
        hd.box((sx * 1.6, 2.1, -22.0), (0.45, 1.5, 0.45), Paint((244, 242, 234), noise=0))           # fangs
        hood = neck.bone(f"hood_{'l' if sx > 0 else 'r'}", (sx * 2.2, 3.0, -11))
        hp = Fur((90, 84, 46), belly=(222, 212, 160), strand=0.05,
                 pattern=ring_pattern((26, 22, 12), inner=(206, 196, 140), faces=("up",)),
                 overlay=bands((40, 36, 20), every=4, width=1, faces=("down",)))
        hp_plain = Fur((90, 84, 46), belly=(222, 212, 160), strand=0.05, overlay=bands((40, 36, 20), every=4, width=1, faces=("down",)))
        for off, w_, L_ in ((2.4, 2.4, 12.5), (4.6, 2.4, 11.0), (6.8, 2.2, 8.2), (8.5, 1.4, 4.6)):   # oval hood, wide in the middle
            hood.box((sx * off, 3.6, -10.4), (w_, 1.0, L_), hp if off == 4.6 else hp_plain)
        hood.box((sx * 9.1, 3.6, -10.4), (0.6, 0.8, 3.0), Fur(dark, strand=0.03))
    # ---- animations
    with_anims(m, beasts2.cobra)
    a = m.anims
    n = 12; T = 1.2
    straighten = {s: rest[i] for i, s in enumerate(segs)}
    # slither: the coil unwinds into a travelling S-wave (anim rotation adds to the rest yaw)
    tr = {s: cyc(T, n, lambda p, i=i, s=s: (0, -straighten[s] + 18 * math.sin(2 * math.pi * (p - i * 0.11)), 0)) for i, s in enumerate(segs)}
    tr["neck"] = cyc(T, n, lambda p: (14, -10 * math.sin(2 * math.pi * p), 0))
    tr["head"] = cyc(T, n, lambda p: (-12, 0, 0))
    a.pop("move.walk", None); a.pop("move.run", None)
    m.anim("move.walk", T, True, **tr)
    m.anim("move.run", 0.7, True, **{k: [(t * 0.7 / T, v) for t, v in fr] for k, fr in tr.items()})
    # idle: coiled, front third raised, head level and swaying, tongue flicks, hood half-open
    a.pop("misc.idle", None)
    m.anim("misc.idle", 4.0, True,
           neck=cyc(4.0, 8, lambda p: (48 + 3 * math.sin(2 * math.pi * p), 10 * math.sin(2 * math.pi * p), 0)),
           head=cyc(4.0, 8, lambda p: (-46 - 3 * math.sin(2 * math.pi * p), -6 * math.sin(2 * math.pi * p), 0)),
           jaw=[(0, Z0), (1.0, (14, 0, 0)), (1.12, Z0), (1.24, (14, 0, 0)), (1.36, Z0), (2.9, Z0), (3.02, (14, 0, 0)), (3.14, Z0), (4.0, Z0)],
           **{f"seg{i}": cyc(4.0, 8, lambda p, i=i: (0, 2 * math.sin(2 * math.pi * (p - i * 0.08)), 0)) for i in range(1, 4)})
    for an in ("misc.idle",):
        a[an]["bones"]["hood_l"] = {"scale": [(0, (0.55, 1, 0.85))]}
        a[an]["bones"]["hood_r"] = {"scale": [(0, (0.55, 1, 0.85))]}
    for an in ("move.walk", "move.run"):
        a[an]["bones"]["hood_l"] = {"scale": [(0, (0.25, 1, 0.6))]}
        a[an]["bones"]["hood_r"] = {"scale": [(0, (0.25, 1, 0.6))]}
    return m


# ====================================================================== CROCODILE v3: heavy saltwater croc
def crocodile():
    m = Model("crocodile", seed=59)
    sk = Fur((70, 82, 44), belly=(206, 196, 146), back=(46, 56, 30), strand=0.06, dark=0.88, light=1.06,
             pattern=spots((38, 46, 24), r=2), overlay=scales_overlay(0.9, 4))
    belly_p = Fur((208, 198, 148), strand=0.04, overlay=scales_overlay(0.88, 3))
    scute = Fur((42, 50, 28), back=(30, 36, 20), strand=0.05)
    tooth = Paint((240, 236, 218), noise=0.02); gum = Paint((176, 96, 90), noise=0.04)
    body = m.bone("body", (0, 5.5, 0))
    rbox(body, (0, 5.6, 0), (17, 8, 28), sk, r=2)
    rbox(body, (0, 3.4, 0), (14, 3, 24), belly_p, r=1)
    for i in range(7):
        for sx, hgt in ((-4.6, 1.6), (-1.6, 2.2), (1.6, 2.2), (4.6, 1.6)):
            body.box((sx, 9.6 + hgt / 2 - 0.6, -11.5 + i * 3.9), (2.0, hgt, 2.8), scute, rot=(-8, 0, 0))
        for sx in (-1, 1): body.box((sx * 7.6, 8.4, -10 + i * 3.6), (1.4, 1.2, 2.0), scute)
    neck = body.bone("neck", (0, 6, -13))
    rbox(neck, (0, 6.0, -15.5), (13, 7, 6), sk, r=1.5)
    for sx in (-1.6, 1.6): neck.box((sx, 9.6, -15.5), (1.8, 1.8, 2.4), scute)
    head = neck.bone("head", (0, 6.5, -18))
    rbox(head, (0, 7.0, -22.5), (11, 5.6, 9), sk, r=1.5)                     # skull
    for sx in (-1, 1): head.box((sx * 5.0, 6.0, -21), (2.4, 4.2, 6), sk)     # jaw muscles
    rbox(head, (0, 6.6, -33), (8.0, 3.6, 15), sk, r=0.8)                      # long snout
    rbox(head, (0, 6.5, -41.2), (8.8, 3.4, 3.4), sk, r=0.8)                   # bulbous tip
    head.box((0, 8.4, -40.6), (3.4, 0.8, 2.0), sk)                            # nostril mound
    for sx in (-1, 1):
        head.box((sx * 0.8, 8.85, -40.8), (0.7, 0.3, 0.7), Paint((24, 24, 16), noise=0))
        head.box((sx * 3.4, 10.2, -23.4), (2.8, 1.8, 3.2), sk)               # eye turrets
        head.box((sx * 3.4, 11.15, -23.6), (1.8, 0.3, 1.6), Paint((236, 200, 40), noise=0), glow=True)
        head.box((sx * 3.4, 11.2, -23.6), (0.4, 0.3, 1.4), Paint((10, 8, 4), noise=0))
        head.box((sx * 3.4, 11.4, -22.3), (2.6, 0.6, 1.0), scute)            # brow plate
        for k in range(8):                                                    # upper teeth hang over the lower jaw
            zz = -26 - k * 2.1
            head.box((sx * 3.7, 4.4, zz), (0.55, 1.6 + (0.6 if k in (0, 5) else 0), 0.6), tooth)
        head.box((sx * 3.9, 6.6, -35.6), (0.6, 3.0, 0.7), tooth)              # the famous 4th tooth, outside the snout
    jaw = head.bone("jaw", (0, 5, -19))
    rbox(jaw, (0, 4.0, -30), (8.4, 2.4, 22), belly_p, r=0.6)
    jaw.box((0, 5.25, -30), (7.0, 0.3, 20), gum)
    for sx in (-1, 1):
        for k in range(8): jaw.box((sx * 3.3, 5.8, -24.5 - k * 2.4), (0.5, 1.4, 0.55), tooth)
    # legs: thick, sprawled, clawed and webbed
    claw = Paint((40, 36, 26), noise=0.03)
    for nm, z, up_s, lo_s in (("fl", -8, (6, 3.4, 3.8), (3.2, 5, 3.2)), ("bl", 9, (7, 4.2, 4.6), (3.6, 5, 3.6))):
        a = body.bone(f"leg_{nm}", (7.5, 5, z), rot=(0, 0, 50))
        rbox(a, (10, 5, z), up_s, sk, r=0.8)
        b = a.bone(f"knee_{nm}", (12.6, 5, z), rot=(0, 0, -95))
        rbox(b, (12.6, 2.8, z), lo_s, sk, r=0.6)
        b.box((12.8, 0.6, z - 1.2), (4.6, 1.2, 5), sk)
        for q in range(4): b.box((11.2 + q * 1.1, 0.5, z - 4.2), (0.5, 0.8, 1.6), claw)
    prev = body; z = 13
    for i in range(6):
        t = prev.bone(f"tail{i + 1}", (0, 5.5, z))
        w = 12 - i * 1.8; hh = 6.6 - i * 0.75
        rbox(t, (0, 5.4 - i * 0.25, z + 3.5), (w, hh, 7.2), sk, r=1.0 if w > 5 else 0.5)
        for sx in (-1, 1):                                                     # double crest, merging into one
            if i < 3: t.box((sx * 1.6, 5.4 - i * 0.25 + hh / 2 + 1.0, z + 3.5), (1.4, 2.4 - i * 0.3, 5.4), scute)
        if i >= 3: t.box((0, 5.4 - i * 0.25 + hh / 2 + 1.2, z + 3.5), (1.4, 2.6, 5.6), scute)
        prev = t; z += 7
    m.mirror()
    return with_anims(m, beasts2.crocodile)


# ====================================================================== GRIZZLY v3: shoulder hump, dished face, silver-tipped coat
def grizzly():
    m = Model("grizzly", seed=41)
    fur = Fur((118, 80, 46), belly=(90, 58, 34), back=(96, 64, 38), strand=0.75, tip=(176, 146, 108))
    furd = Fur((96, 64, 38), belly=(80, 52, 30), back=(84, 56, 34), strand=0.7)
    ruff = Fur((132, 94, 58), back=(160, 128, 92), strand=0.9, tip=(190, 162, 124))
    muz = Fur((176, 136, 96), belly=(156, 118, 80), strand=0.3); claw = Paint((236, 228, 206), noise=0.03); dark = Paint((24, 16, 12), noise=0)
    body = m.bone("body", (0, 20, 4))
    rbox(body, (0, 20, 7), (18, 17, 27), fur, r=3)
    rbox(body, (0, 28.5, -3), (15, 7, 13), Fur((124, 86, 52), back=(146, 112, 76), strand=0.8, tip=(176, 146, 108)), r=2.5, rot=(-6, 0, 0))  # hump
    rbox(body, (0, 20, -7), (18, 18, 7), fur, r=3)
    rbox(body, (0, 11.8, 4), (13, 3, 20), furd, r=1)                                   # belly
    for sx in (-1, 1): body.box((sx * 8.6, 19, -8), (2.6, 10, 5), ruff, rot=(0, 0, sx * 8))   # neck ruff
    head = body.bone("head", (0, 23, -11))
    rbox(head, (0, 24, -17), (13, 11, 11), Fur((126, 88, 52), back=(150, 116, 80), strand=0.5), r=2)
    head.box((0, 28.6, -19), (9, 2.4, 6), Fur((110, 76, 44), strand=0.4), rot=(14, 0, 0))   # forehead slope
    rbox(head, (0, 21.6, -26), (7.4, 6, 8), muz, r=1.2)                                   # long muzzle
    head.box((0, 24.8, -25.2), (4.6, 1.6, 6), muz, rot=(8, 0, 0))                         # dished bridge
    rbox(head, (0, 23.4, -30.1), (4.2, 2.8, 1.2), dark, r=0.3)                            # nose
    for sx in (-1, 1):
        head.box((sx * 3.6, 26.0, -22.65), (1.2, 1.1, 0.3), Paint((18, 10, 6), noise=0))  # small eyes
        head.box((sx * 3.6, 26.1, -22.7), (0.4, 0.4, 0.3), Paint((210, 200, 180), noise=0))
        head.box((sx * 3.6, 27.2, -22.5), (2.0, 0.8, 0.6), Fur((84, 56, 32), strand=0.3))  # brow
        ear = Fur((100, 68, 40), back=(70, 46, 26), strand=0.5)
        rbox(head, (sx * 5.2, 30.2, -14.5), (3.6, 3.6, 2.2), ear, r=0.6)
        head.box((sx * 5.2, 30.0, -15.7), (2.0, 2.0, 0.3), Paint((60, 40, 30), noise=0.04))
        head.box((sx * 6.4, 22.6, -17), (1.6, 6, 7), ruff)                                # cheek fur
    jaw = head.bone("jaw", (0, 19.5, -21))
    rbox(jaw, (0, 18.4, -25.4), (6.4, 2.2, 7.6), muz, r=0.6)
    jaw.box((0, 19.55, -25.4), (5.2, 0.3, 6.6), Paint((150, 70, 70), noise=0.04))
    for sx in (-1, 1):
        jaw.box((sx * 2.0, 20.3, -28.6), (0.8, 1.6, 0.8), claw)
        head.box((sx * 2.0, 20.0, -28.8), (0.8, 1.6, 0.8), claw)
    def paw(b, x, z, big):
        rbox(b, (x, 1.4, z - 1), (7.6 if big else 7, 2.8, 8.4), furd, r=0.7)
        for k in range(5):
            b.box((x - 2.8 + k * 1.4, 0.7, z - 5.8 - (1.0 if big else 0)), (0.8, 0.9, 2.8 if big else 1.8), claw, rot=(14, 0, 0))
    a = body.bone("leg_fl", (5.6, 18, -6))
    rbox(a, (5.8, 12.6, -6), (7.8, 13, 9), fur, r=1.5)
    b = a.bone("knee_fl", (5.8, 8, -6)); rbox(b, (5.8, 5, -6), (6.8, 7, 7.2), fur, r=1.2); paw(b, 5.8, -6.5, True)
    a = body.bone("leg_bl", (5.6, 18, 14))
    rbox(a, (6.0, 13, 14.5), (8.0, 13, 10), fur, r=1.6)
    b = a.bone("knee_bl", (5.8, 8, 15)); rbox(b, (5.8, 5, 15), (6.8, 7, 7.2), fur, r=1.2); paw(b, 5.8, 14.5, False)
    t = body.bone("tail1", (0, 24, 20), rot=(40, 0, 0)); rbox(t, (0, 24, 21.5), (3.4, 3.4, 3.4), fur, r=0.8)
    m.mirror()
    return with_anims(m, beasts2.grizzly)


# ====================================================================== GORILLA v3: huge silverback
def gorilla():
    m = Model("gorilla", seed=43)
    fur = Fur((68, 64, 66), belly=(52, 48, 50), back=(58, 54, 56), strand=0.85, light=1.22, dark=0.78, tip=(34, 32, 34))
    silver = Fur((188, 186, 188), back=(150, 148, 152), strand=0.85, tip=(120, 118, 122))
    skin_ = Fur((46, 42, 44), belly=(38, 34, 36), strand=0.04, dark=0.9); dark = Paint((14, 12, 14), noise=0)
    body = m.bone("body", (0, 22, 4), rot=(22, 0, 0))
    rbox(body, (0, 22, 2), (16, 15, 17), fur, r=2.5)
    rbox(body, (0, 27, -3), (23, 9, 10), fur, r=2.5)                          # massive shoulders / traps
    rbox(body, (0, 28.6, 4), (16.4, 2.4, 15.6), silver, r=0.8)               # silver saddle
    rbox(body, (0, 22, 11), (15, 12, 7), fur, r=2)
    rbox(body, (0, 27.9, 12), (14.4, 1.6, 6.4), silver, r=0.5)
    for sx in (-1, 1):
        body.box((sx * 8.1, 25.6, 6), (0.6, 5.6, 14), silver)
        body.box((sx * 3.4, 21, -6.1), (6.6, 6.4, 2.4), skin_)               # pectorals
        body.box((sx * 11, 27.5, -2), (4, 7.5, 9), fur, rot=(0, 0, sx * 12))  # shaggy shoulders
    body.box((0, 16.2, -4.8), (9, 4, 2), skin_)                              # belly skin
    head = body.bone("head", (0, 29, -6), rot=(-26, 0, 0))
    rbox(head, (0, 31, -9), (10, 10.5, 9.5), fur, r=1.6)
    rbox(head, (0, 37, -7), (6.4, 5, 8.6), fur, r=1.2)                       # sagittal crest
    head.box((0, 40, -6.4), (3.6, 2.4, 6.4), fur)
    for sx in (-1, 1): head.box((sx * 5.6, 30.5, -8), (1.8, 6.6, 6.4), fur)
    face = Paint((50, 46, 48), noise=0.04, overlay=eyes((110, 62, 28), pupil=(8, 6, 6), y=3, gap=2, size=2, brow=(22, 20, 22)))
    head.box((0, 31.6, -14.2), (8.4, 6, 1.6), face)
    rbox(head, (0, 35.1, -14.2), (9.6, 1.8, 2.6), skin_, r=0.4)              # brow ridge
    rbox(head, (0, 28.4, -15.0), (7.4, 5.0, 3.6), skin_, r=0.8)              # muzzle
    for sx in (-1, 1): head.box((sx * 1.4, 30.1, -16.85), (1.5, 1.3, 0.3), dark)   # nostrils
    jaw = head.bone("jaw", (0, 27, -11))
    rbox(jaw, (0, 25.8, -13.8), (6.6, 2.2, 4.4), skin_, r=0.5)
    for sx in (-1, 1):
        jaw.box((sx * 1.8, 27.2, -15.6), (0.7, 1.4, 0.7), Paint((236, 230, 210), noise=0.02))   # canines
        head.box((sx * 5.2, 31, -9), (1, 2.4, 2), skin_)                    # ears
    a = body.bone("leg_fl", (10.5, 26, -3), rot=(-22, 0, 0))
    rbox(a, (12.2, 19.5, -3), (8.4, 15, 8.4), fur, r=1.8)                    # bulging upper arm
    b = a.bone("knee_fl", (12.2, 12.5, -3))
    rbox(b, (12.2, 7.4, -3), (8.0, 11.5, 8.0), fur, r=1.6)                   # huge forearm
    b.box((13.4, 9, -3), (2.4, 6, 6), Fur((60, 56, 58), strand=0.9, tip=(30, 28, 30)))   # hair tufts
    rbox(b, (12.2, 1.6, -3.8), (8.0, 3.6, 8.0), skin_, r=0.8)               # knuckle fist
    for q in range(4): b.box((9.6 + q * 1.8, 0.5, -7.6), (1.4, 1.2, 1.0), skin_)
    a = body.bone("leg_bl", (5, 16, 9), rot=(-22, 0, 0))
    rbox(a, (5.5, 11.5, 10), (6.6, 9.5, 7.6), fur, r=1.4)
    b = a.bone("knee_bl", (5.5, 7, 10))
    rbox(b, (5.5, 3.6, 10.5), (5.8, 7, 5.8), fur, r=1.2)
    rbox(b, (5.5, 0.9, 9.0), (6.4, 1.8, 8.6), skin_, r=0.5)
    m.mirror()
    return with_anims(m, beasts2.gorilla)


# ====================================================================== RHINO v3: armour-plated
def rhino():
    m = Model("rhino", seed=37)
    sk = Fur((134, 128, 122), belly=(156, 150, 144), back=(108, 104, 98), strand=0.12, dark=0.9, light=1.05,
             pattern=spots((112, 106, 100), r=1), overlay=scales_overlay(0.95, 5))
    fold = Fur((112, 106, 100), back=(96, 92, 86), strand=0.08)
    horn = Paint((198, 188, 160), noise=0.05); horn_d = Paint((150, 138, 112), noise=0.05); dark = Paint((30, 26, 24), noise=0)
    body = m.bone("body", (0, 18, 0))
    rbox(body, (0, 18, 3), (19, 17, 31), sk, r=3)
    rbox(body, (0, 27, -6), (13, 4.6, 12), sk, r=1.5, rot=(-8, 0, 0))                    # shoulder hump
    rbox(body, (0, 19, -12), (18, 15.5, 6), sk, r=2.5)
    for z in (-7.5, 9.5):                                                                 # armour fold lines (raised)
        rbox(body, (0, 18.6, z), (19.8, 15.6, 1.4), fold, r=0.4)
    for sx in (-1, 1):
        rbox(body, (sx * 9.2, 19, -1), (1.4, 12, 12), fold, r=0.4)                        # shield plate (shoulder)
        rbox(body, (sx * 9.2, 19, 14), (1.4, 12, 9), fold, r=0.4)                         # hip plate
    rbox(body, (0, 10.2, 3), (14, 2, 24), sk, r=0.6)
    head = body.bone("head", (0, 21, -14), rot=(-22, 0, 0))
    rbox(head, (0, 21, -22), (11, 10.5, 14), sk, r=2)
    rbox(head, (0, 19.6, -32), (9.4, 8, 8.4), sk, r=1.5)
    head.box((0, 16.2, -36.4), (3.6, 3, 1.8), sk)                                         # hooked lip
    rbox(head, (0, 25.4, -33.4), (5.6, 6, 5.8), horn_d, r=0.8)
    head.box((0, 29.8, -35.2), (4.2, 5.2, 4.2), horn, rot=(-14, 0, 0))
    head.box((0, 33.6, -37.4), (3.0, 4.6, 3.0), horn, rot=(-24, 0, 0))
    head.box((0, 36.8, -39.6), (2.0, 3.8, 2.0), horn, rot=(-34, 0, 0))
    head.box((0, 39.2, -42.0), (1.2, 2.8, 1.2), horn, rot=(-46, 0, 0))                    # great curved horn
    rbox(head, (0, 27.2, -26.6), (3.6, 4.8, 3.6), horn_d, r=0.5)
    head.box((0, 30.2, -27.2), (2.2, 2.4, 2.2), horn, rot=(-14, 0, 0))                    # rear horn
    for sx in (-1, 1):
        head.box((sx * 5.6, 22.6, -26), (0.4, 1.3, 1.8), dark)
        head.box((sx * 5.5, 23.6, -26), (0.6, 0.6, 2.4), fold)                            # heavy lid
        e = head.box((sx * 4.4, 30.4, -16), (2.4, 5, 2.4), sk, rot=(0, 0, sx * -16))      # tube ears + hair tufts
        head.box((sx * 5.2, 33.2, -16), (1.4, 1.6, 1.4), Paint((70, 60, 50), noise=0.06), rot=(0, 0, sx * -16))
    jaw = head.bone("jaw", (0, 17.5, -26))
    rbox(jaw, (0, 16.6, -32), (7.6, 2.2, 8), sk, r=0.5)
    toe = Paint((86, 80, 74), noise=0.04)
    for nm, z, up_s in (("fl", -9, (7.4, 9, 8)), ("bl", 12, (8, 10, 9))):
        a = body.bone(f"leg_{nm}", (5.8, 13, z))
        rbox(a, (5.8, 10, z), up_s, sk, r=1.4)
        b = a.bone(f"knee_{nm}", (5.8, 6.5, z))
        rbox(b, (5.8, 3.6, z), (6.8, 6, 6.8), sk, r=1.0)
        rbox(b, (5.8, 0.8, z - 0.3), (7.4, 1.6, 7.6), toe, r=0.4)
        for q in (-2.4, 0, 2.4): b.box((5.8 + q, 0.7, z - 4.1), (1.8, 1.4, 1.0), Paint((210, 200, 176), noise=0.04))
    t = body.bone("tail1", (0, 22, 18), rot=(65, 0, 0)); t.box((0, 22, 21), (1.6, 1.6, 7), sk); t.box((0, 22, 25), (2.4, 2.4, 2.4), Paint((50, 44, 40), noise=0.05))
    m.mirror()
    return with_anims(m, beasts2.rhino)


# ====================================================================== HIPPO v3: barrel body, huge gape, tusks
def hippo():
    m = Model("hippo", seed=31)
    sk = Fur((110, 96, 108), belly=(204, 156, 156), back=(80, 70, 82), strand=0.1, dark=0.92, light=1.06,
             pattern=spots((132, 104, 114), r=1))
    pink = Fur((214, 154, 152), belly=(226, 176, 172), strand=0.06)
    dark = Paint((36, 26, 30), noise=0.03); ivory = Paint((240, 232, 210), noise=0.03)
    body = m.bone("body", (0, 17, 0))
    rbox(body, (0, 17.5, 2), (24, 19, 33), sk, r=5)                         # barrel
    rbox(body, (0, 17.5, -12), (21, 17, 7), sk, r=4)
    rbox(body, (0, 8.2, 3), (19, 3, 27), Fur((186, 140, 142), strand=0.06), r=1.2)   # sagging belly
    for sx in (-1, 1): body.box((sx * 9, 10.5, 3), (5, 3, 24), pink)         # pink skin where the legs join
    head = body.bone("head", (0, 20, -15))
    rbox(head, (0, 22.5, -21), (15, 11, 12), sk, r=2.5)
    rbox(head, (0, 22, -31.5), (19, 9.5, 11), sk, r=2.5)                     # huge muzzle
    rbox(head, (0, 18.4, -31), (17, 3, 10.5), pink, r=0.8)                   # upper lip
    for sx in (-1, 1):
        head.box((sx * 6.2, 21, -32), (5, 6, 7), sk)                         # cheek bulges
        rbox(head, (sx * 4.8, 28.2, -24), (3.8, 2.6, 3.8), sk, r=0.6)        # eye turrets on top
        head.box((sx * 4.8, 28.6, -25.95), (1.8, 1.2, 0.3), Paint((30, 18, 14), noise=0))
        head.box((sx * 4.8, 27.5, -25.95), (2.4, 0.5, 0.3), pink)
        rbox(head, (sx * 5.4, 29.2, -18.6), (2.4, 2.6, 1.4), sk, r=0.4)      # little ears
        head.box((sx * 3.8, 26.9, -35.4), (2.6, 1.2, 1.8), dark)             # nostrils on top
        rbox(head, (sx * 3.8, 26.4, -35.0), (3.6, 1.4, 3.0), sk, r=0.4)
    jaw = head.bone("jaw", (0, 18.5, -18))
    rbox(jaw, (0, 16, -28.5), (17, 4.6, 19), sk, r=1.2)
    jaw.box((0, 18.4, -29), (14.6, 0.6, 16), pink)
    jaw.box((0, 18.8, -24), (6, 0.8, 6), Paint((200, 110, 120), noise=0.05))  # tongue
    for sx in (-1, 1):
        jaw.box((sx * 6.6, 21.4, -35), (2.4, 5.6, 2.4), ivory, rot=(-12, 0, sx * -6))   # big tusks
        jaw.box((sx * 3.2, 20.2, -36.6), (1.6, 3, 1.6), ivory)
    foot = Paint((70, 58, 66), noise=0.04)
    for nm, z, up_s in (("fl", -9, (8, 7.5, 8)), ("bl", 12, (8.6, 8.5, 9))):
        a = body.bone(f"leg_{nm}", (7, 12, z))
        rbox(a, (7, 9.5, z), up_s, sk, r=1.5)
        b = a.bone(f"knee_{nm}", (7, 6, z))
        rbox(b, (7, 3.4, z), (7, 6, 7), sk, r=1.0)
        rbox(b, (7, 0.8, z - 0.4), (8, 1.6, 8), foot, r=0.4)
        for q in (-2.6, -0.9, 0.9, 2.6): b.box((7 + q, 0.6, z - 4.4), (1.3, 1.2, 0.8), Paint((60, 50, 54), noise=0.03))
    t = body.bone("tail1", (0, 20, 18), rot=(55, 0, 0)); t.box((0, 20, 21), (3, 2, 7), sk); t.box((0, 20, 24.5), (4, 1, 2), sk)
    m.mirror()
    return with_anims(m, beasts2.hippo)


# ====================================================================== SCORPION v3: emperor-style, serrated claws
def scorpion():
    m = Model("scorpion", seed=53)
    chit = Fur((168, 110, 50), belly=(206, 160, 96), back=(110, 66, 28), strand=0.06, dark=0.88, light=1.1)
    dark_c = Fur((74, 46, 22), back=(50, 30, 14), strand=0.05)
    gloss = Paint((214, 160, 92), noise=0.05)
    sting_p = Fur((44, 22, 16), strand=0.04); venom = Paint((220, 44, 40), noise=0.05); tooth = Paint((60, 36, 18), noise=0.03)
    body = m.bone("body", (0, 6, 0))
    rbox(body, (0, 6, -4), (13, 5, 13), chit, r=1.2)                                   # carapace
    body.box((0, 8.7, -4), (8.6, 1, 9.4), dark_c)
    body.box((0, 9.3, -6.5), (3.0, 0.6, 3.0), gloss)
    for sx in (-1, 1):
        body.box((sx * 1.0, 9.4, -9), (1.0, 0.8, 1.0), Paint((8, 6, 4), noise=0))       # median eyes
        for q in range(3): body.box((sx * (4.6 + q * 0.6), 8.6, -9.6 + q * 0.7), (0.6, 0.6, 0.6), Paint((8, 6, 4), noise=0))   # lateral eyes
    for i in range(5):                                                                  # abdomen plates with ridges
        y = 6 - i * 0.2
        rbox(body, (0, y, 3.8 + i * 3.6), (11.6 - i * 0.6, 4.8 - i * 0.2, 3.8), chit if i % 2 == 0 else dark_c, r=0.8)
        body.box((0, y + 2.5 - i * 0.1, 3.8 + i * 3.6), (8 - i * 0.5, 0.5, 2.0), gloss)
    for i in range(4):
        z = -6.5 + i * 3.8
        a = body.bone(f"leg{i}_l", (5.8, 6.5, z), rot=(0, -30 + i * 20, 34))
        rbox(a, (11.0, 6.5, z), (11, 2.4, 2.4), chit, r=0.4)
        a.box((15.8, 6.5, z), (1.6, 2.8, 2.8), dark_c)
        b = a.bone(f"foot{i}_l", (16.2, 6.5, z), rot=(0, 0, -16))
        rbox(b, (16.2, 0.8, z), (2.0, 11.6, 2.0), dark_c, r=0.3)
        b.box((16.2, -5.3, z), (1.0, 1.4, 1.0), tooth)
    a = body.bone("arm_l", (4.8, 6.5, -9), rot=(0, 30, 10))
    rbox(a, (6.8, 6.5, -13), (3.2, 3.0, 8.4), chit, r=0.5)
    f = a.bone("fore_l", (6.8, 6.5, -17), rot=(0, -50, 0))
    rbox(f, (6.8, 6.5, -20), (3.4, 3.0, 6.6), chit, r=0.5)
    for q in range(3): f.box((8.4, 7.6, -18 - q * 2), (0.7, 1.0, 0.7), tooth)           # spines
    c = f.bone("claw_l", (6.8, 6.5, -23))
    rbox(c, (6.8, 6.5, -27), (8.4, 6.2, 9.2), chit, r=1.4)                              # big bulbous claw palm
    c.box((6.8, 9.5, -27), (5, 0.6, 6), gloss)
    rbox(c, (8.8, 6.5, -34), (3.2, 4.0, 6.6), dark_c, r=0.5)                            # fixed finger
    for q in range(4): c.box((7.3, 6.5, -32 - q * 1.5), (0.6, 1.4, 0.6), tooth)          # serrations
    mv = c.bone("pinch_l", (4.8, 6.5, -31))
    rbox(mv, (4.6, 6.5, -34.2), (2.8, 3.6, 7.0), dark_c, r=0.5)
    for q in range(4): mv.box((6.1, 6.5, -32 - q * 1.5), (0.6, 1.4, 0.6), tooth)
    prev = body; y, z = 6.5, 20.5
    for i in range(6):
        t = prev.bone(f"tail{i + 1}", (0, y, z), rot=((-38 if i == 0 else -26), 0, 0))
        rbox(t, (0, y, z + 2.3), (4.2 - i * 0.3, 3.8 - i * 0.25, 4.8), chit if i % 2 == 0 else dark_c, r=0.6)
        t.box((0, y + 2.0 - i * 0.12, z + 2.3), (1.2, 0.6, 3.6), gloss)
        for sx in (-1, 1): t.box((sx * (2.2 - i * 0.15), y, z + 2.3), (0.5, 0.8, 3.0), dark_c)   # keels
        prev = t; z += 4.4
    rbox(prev, (0, y - 0.4, z + 2.0), (4.0, 4.0, 4.4), sting_p, r=1.0)                  # bulb (telson)
    prev.box((0, y - 2.4, z + 4.6), (1.2, 1.2, 3.2), sting_p, rot=(35, 0, 0))
    prev.box((0, y - 4.0, z + 5.9), (0.7, 0.7, 2.2), venom, rot=(70, 0, 0), glow=True)
    m.mirror()
    return with_anims(m, beasts2.scorpion)


ALL = dict(beasts2.ALL)
ALL.update({"kraken": kraken, "cobra": cobra, "crocodile": crocodile, "grizzly": grizzly, "gorilla": gorilla,
            "rhino": rhino, "hippo": hippo, "scorpion": scorpion})
V3 = ["kraken", "cobra", "crocodile", "grizzly", "gorilla", "rhino", "hippo", "scorpion"]




# ====================================================================== BIG CATS v3: same proven rig, bevelled forms + face detail
import beastkit as _bk

def _bevelled(build, min_dim=2.6):
    """run a v2 builder with every chunky box bevelled (rounded edges)"""
    orig = _bk.Bone.box
    def box(self, center, size, paint, **kw):
        if min(size) >= min_dim and not any(kw.get("rot", (0, 0, 0))):
            r = min(1.2, min(size) / 4)
            rbox(self, center, size, paint, r=r)
            return self
        return orig(self, center, size, paint, **kw)
    _bk.Bone.box = box
    try: return build()
    finally: _bk.Bone.box = orig

def _cat_face(m, k, whisker=(246, 242, 232), stripes_c=None, ruff=None):
    h = m.by["head"]
    S = lambda *v: tuple(x * k for x in v)
    wp = Paint(whisker, noise=0.02)
    for sx in (-1, 1):
        for q in range(3):                                                   # whiskers
            h.box(S(sx * 5.4, 23.6 + q * 0.7, -30.5), S(4.2, 0.2, 0.2), wp, rot=(0, sx * (12 - q * 8), sx * (q - 1) * 8))
        h.box(S(sx * 3.4, 22.2, -31.6), S(1.2, 0.5, 0.4), Paint((60, 40, 32), noise=0.02))   # mouth corners
        if ruff:                                                             # white cheek ruffs (tiger)
            h.box(S(sx * 4.9, 22.9, -24.8), S(1.4, 3.4, 3.6), Fur(ruff, strand=0.8, tip=(200, 196, 188)), rot=(0, sx * 8, sx * -10))
    if stripes_c:
        sp = Paint(stripes_c, noise=0.03)
        for q, (x, w) in enumerate(((0, 1.0), (-1.6, 0.8), (1.6, 0.8))):     # forehead stripes
            h.box(S(x, 30.05, -24 - q * 0.6), S(w, 0.2, 3.4 - q * 0.8), sp)
        for sx in (-1, 1):
            for q in range(3):                                               # side-of-face stripes
                h.box(S(sx * 4.56, 27.5 - q * 1.6, -22 - q * 0.4), S(0.2, 0.6, 3.6 - q * 0.6), sp, rot=(0, 0, sx * 20))
    return m

def lion():
    return _cat_face(_bevelled(beasts2.lion), 1.0)

def lioness():
    return _cat_face(_bevelled(beasts2.lioness), 0.92)

def tiger():
    return _cat_face(_bevelled(beasts2.tiger), 1.1, stripes_c=(26, 18, 14), ruff=(244, 240, 230))

ALL.update({"lion": lion, "lioness": lioness, "tiger": tiger})
V3 += ["lion", "lioness", "tiger"]



# ====================================================================== v4 COMBAT ANIMATIONS (new attack patterns)
def _copy(m, src, dst):
    m.anims[dst] = m.anims[src]

def cat_combat(m, maned=False):
    z = Z0
    # pin: front paws pressing the prey down, three savage bites, tail lashing
    bites = []
    for k, t0 in enumerate((0.35, 0.85, 1.35)):
        bites += [(t0, (-6, (8 if k % 2 else -8), 0)), (t0 + 0.15, (-28, 0, 0)), (t0 + 0.32, (-8, 0, 0))]
    m.anim("attack.pin", 2.0, False,
           body=[(0, z), (0.25, (-10, 0, 0)), (1.75, (-10, 0, 0)), (2.0, z)],
           body__pos=[(0, z), (0.25, (0, -3, -3)), (1.75, (0, -3, -3)), (2.0, z)],
           leg_fl=[(0, z), (0.25, (55, 0, 6)), (1.75, (50, 0, 6)), (2.0, z)], leg_fr=[(0, z), (0.25, (55, 0, -6)), (1.75, (50, 0, -6)), (2.0, z)],
           knee_fl=[(0, z), (0.25, (-35, 0, 0)), (1.75, (-35, 0, 0)), (2.0, z)], knee_fr=[(0, z), (0.25, (-35, 0, 0)), (1.75, (-35, 0, 0)), (2.0, z)],
           leg_bl=[(0, z), (0.25, (-20, 0, 0)), (1.75, (-20, 0, 0)), (2.0, z)], leg_br=[(0, z), (0.25, (-20, 0, 0)), (1.75, (-20, 0, 0)), (2.0, z)],
           neck=[(0, z)] + bites + [(2.0, z)],
           jaw=[(0, z)] + sum([[(t0, (40, 0, 0)), (t0 + 0.15, (0, 0, 0)), (t0 + 0.3, (25, 0, 0))] for t0 in (0.35, 0.85, 1.35)], []) + [(2.0, z)],
           tail1=[(0, z), (0.4, (0, 30, 0)), (0.8, (0, -30, 0)), (1.2, (0, 30, 0)), (1.6, (0, -30, 0)), (2.0, z)])
    # rake: rear up and slash right-left-right while driving forward
    m.anim("attack.rake", 1.3, False,
           body=[(0, z), (0.15, (22, 0, 0)), (1.0, (22, 0, 0)), (1.3, z)],
           body__pos=[(0, z), (0.15, (0, 1, 0)), (1.0, (0, 1, -4)), (1.3, z)],
           leg_fr=[(0, z), (0.12, (95, 0, -25)), (0.27, (40, 0, 30)), (0.45, (60, 0, 0)), (0.75, (95, 0, -25)), (0.9, (40, 0, 30)), (1.3, z)],
           leg_fl=[(0, z), (0.3, (60, 0, 0)), (0.45, (95, 0, 25)), (0.6, (40, 0, -30)), (1.3, z)],
           knee_fr=[(0, z), (0.12, (-30, 0, 0)), (0.27, z), (0.75, (-30, 0, 0)), (0.9, z), (1.3, z)],
           knee_fl=[(0, z), (0.45, (-30, 0, 0)), (0.6, z), (1.3, z)],
           leg_bl=[(0, z), (0.15, (26, 0, 0)), (1.0, (26, 0, 0)), (1.3, z)], leg_br=[(0, z), (0.15, (26, 0, 0)), (1.0, (26, 0, 0)), (1.3, z)],
           head=[(0, z), (0.2, (-14, 10, 0)), (0.55, (-14, -10, 0)), (0.9, (-14, 10, 0)), (1.3, z)],
           jaw=[(0, z), (0.15, (32, 0, 0)), (1.0, (32, 0, 0)), (1.3, z)])
    # ambush: belly-low stalk with twitching tail, then an explosive leap
    m.anim("attack.ambush", 1.7, False,
           body=[(0, z), (0.4, (-6, 0, 0)), (1.0, (-6, 0, 0)), (1.15, (18, 0, 0)), (1.45, (-6, 0, 0)), (1.7, z)],
           body__pos=[(0, z), (0.4, (0, -5, 2)), (1.0, (0, -5, 3)), (1.15, (0, 4, -3)), (1.45, (0, 1, 0)), (1.7, z)],
           leg_fl=[(0, z), (0.4, (-30, 0, 0)), (1.0, (-30, 0, 0)), (1.15, (80, 0, 0)), (1.45, (40, 0, 0)), (1.7, z)],
           leg_fr=[(0, z), (0.4, (-30, 0, 0)), (1.0, (-30, 0, 0)), (1.15, (80, 0, 0)), (1.45, (40, 0, 0)), (1.7, z)],
           knee_fl=[(0, z), (0.4, (50, 0, 0)), (1.0, (50, 0, 0)), (1.15, (-10, 0, 0)), (1.7, z)],
           knee_fr=[(0, z), (0.4, (50, 0, 0)), (1.0, (50, 0, 0)), (1.15, (-10, 0, 0)), (1.7, z)],
           leg_bl=[(0, z), (0.4, (40, 0, 0)), (1.0, (40, 0, 0)), (1.15, (-60, 0, 0)), (1.45, (-20, 0, 0)), (1.7, z)],
           leg_br=[(0, z), (0.4, (40, 0, 0)), (1.0, (40, 0, 0)), (1.15, (-60, 0, 0)), (1.45, (-20, 0, 0)), (1.7, z)],
           head=[(0, z), (0.4, (6, 0, 0)), (1.0, (6, 0, 0)), (1.15, (-14, 0, 0)), (1.7, z)],
           jaw=[(0, z), (1.05, z), (1.15, (40, 0, 0)), (1.45, (40, 0, 0)), (1.55, z), (1.7, z)],
           tail1=[(0, z), (0.4, (-30, 0, 0)), (0.55, (-30, 14, 0)), (0.7, (-30, -14, 0)), (0.85, (-30, 14, 0)), (1.0, (-30, 0, 0)), (1.15, (20, 0, 0)), (1.7, z)],
           tail3=[(0, z), (0.5, (0, 30, 0)), (0.6, (0, -30, 0)), (0.7, (0, 30, 0)), (0.8, (0, -30, 0)), (0.9, (0, 30, 0)), (1.0, z), (1.7, z)])
    _copy(m, "attack.bite", "attack.hamstring")

def heavy_combat(m, kind):
    z = Z0
    if kind == "hippo":
        # gape: the famous threat yawn, then a snapping shockwave
        m.anim("attack.gape", 1.5, False,
               head=[(0, z), (0.5, (38, 0, 0)), (1.0, (38, 0, 0)), (1.15, (-12, 0, 0)), (1.5, z)],
               jaw=[(0, z), (0.5, (80, 0, 0)), (1.0, (80, 0, 0)), (1.12, z), (1.5, z)],
               body=[(0, z), (0.5, (8, 0, 0)), (1.0, (8, 0, 0)), (1.15, (-4, 0, 0)), (1.5, z)],
               leg_fl=[(0, z), (0.5, (-10, 0, 0)), (1.15, (14, 0, 0)), (1.5, z)], leg_fr=[(0, z), (0.5, (-10, 0, 0)), (1.15, (14, 0, 0)), (1.5, z)])
        m.anim("attack.trample", 2.0, False,
               head=[(0, z), (0.3, (-14, 0, 0)), (1.8, (-14, 0, 0)), (2.0, z)],
               body=[(i * 0.2, ((4 if i % 2 else -4), 0, (3 if i % 2 else -3))) for i in range(10)] + [(2.0, z)],
               **{lg: [(i * 0.2, (((30 if (i + (lg[-1] == "r")) % 2 else -30)), 0, 0)) for i in range(10)] + [(2.0, z)] for lg in ("leg_fl", "leg_fr", "leg_bl", "leg_br")})
    if kind == "rhino":
        # stomp: rear the front half up and drive both front feet into the ground
        m.anim("attack.stomp", 1.3, False,
               body=[(0, z), (0.5, (24, 0, 0)), (0.65, (-6, 0, 0)), (1.3, z)],
               body__pos=[(0, z), (0.5, (0, 3, 3)), (0.65, (0, -1, 0)), (1.3, z)],
               leg_fl=[(0, z), (0.5, (60, 0, 0)), (0.65, (-10, 0, 0)), (1.3, z)], leg_fr=[(0, z), (0.5, (60, 0, 0)), (0.65, (-10, 0, 0)), (1.3, z)],
               knee_fl=[(0, z), (0.5, (-50, 0, 0)), (0.65, z)], knee_fr=[(0, z), (0.5, (-50, 0, 0)), (0.65, z)],
               leg_bl=[(0, z), (0.5, (-24, 0, 0)), (0.65, z)], leg_br=[(0, z), (0.5, (-24, 0, 0)), (0.65, z)],
               head=[(0, z), (0.5, (-20, 0, 0)), (0.65, (-30, 0, 0)), (1.3, z)])
        m.anim("attack.toss", 0.9, False, head=[(0, z), (0.3, (-34, 0, 0)), (0.5, (46, 0, 0)), (0.9, z)],
               body=[(0, z), (0.3, (-6, 0, 0)), (0.5, (8, 0, 0)), (0.9, z)],
               leg_bl=[(0, z), (0.3, (20, 0, 0)), (0.5, (-15, 0, 0)), (0.9, z)], leg_br=[(0, z), (0.3, (20, 0, 0)), (0.5, (-15, 0, 0)), (0.9, z)])
    if kind == "grizzly":
        # bear hug: rise up, wrap both arms around the prey and crush
        m.anim("attack.hug", 2.2, False,
               body=[(0, z), (0.4, (62, 0, 0)), (1.9, (62, 0, 0)), (2.2, z)],
               body__pos=[(0, z), (0.4, (0, 2, 6)), (1.9, (0, 2, 4)), (2.2, z)],
               head=[(0, z), (0.4, (-50, 0, 0)), (0.8, (-70, 0, 0)), (1.2, (-55, 10, 0)), (1.6, (-70, -10, 0)), (1.9, (-50, 0, 0)), (2.2, z)],
               jaw=[(0, z), (0.4, (40, 0, 0)), (0.6, (10, 0, 0)), (1.0, (40, 0, 0)), (1.2, (10, 0, 0)), (1.6, (40, 0, 0)), (1.9, z)],
               leg_fl=[(0, z), (0.4, (-90, 0, -50)), (0.6, (-80, 0, 20)), (1.0, (-80, 0, 26)), (1.4, (-80, 0, 18)), (1.9, (-80, 0, 26)), (2.2, z)],
               leg_fr=[(0, z), (0.4, (-90, 0, 50)), (0.6, (-80, 0, -20)), (1.0, (-80, 0, -26)), (1.4, (-80, 0, -18)), (1.9, (-80, 0, -26)), (2.2, z)],
               knee_fl=[(0, z), (0.4, (-20, 0, 0)), (0.6, (-60, 0, 0)), (1.9, (-60, 0, 0)), (2.2, z)],
               knee_fr=[(0, z), (0.4, (-20, 0, 0)), (0.6, (-60, 0, 0)), (1.9, (-60, 0, 0)), (2.2, z)],
               leg_bl=[(0, z), (0.4, (-62, 0, 0)), (1.9, (-62, 0, 0)), (2.2, z)], leg_br=[(0, z), (0.4, (-62, 0, 0)), (1.9, (-62, 0, 0)), (2.2, z)])
        m.anim("attack.rush", 1.6, False, head=[(0, z), (0.2, (-10, 0, 0)), (1.4, (-10, 0, 0)), (1.6, z)],
               body=[(i * 0.16, ((5 if i % 2 else -3), 0, 0)) for i in range(10)] + [(1.6, z)],
               **{lg: [(i * 0.16, (((40 if (i + (lg in ("leg_fr", "leg_bl"))) % 2 else -40)), 0, 0)) for i in range(10)] + [(1.6, z)] for lg in ("leg_fl", "leg_fr", "leg_bl", "leg_br")})
    if kind == "gorilla":
        # leap smash: crouch, launch with both fists overhead, hammer down on landing
        m.anim("attack.leap", 1.5, False,
               body=[(0, z), (0.35, (10, 0, 0)), (0.6, (55, 0, 0)), (1.0, (55, 0, 0)), (1.12, (-15, 0, 0)), (1.5, z)],
               body__pos=[(0, z), (0.35, (0, -4, 0)), (0.6, (0, 2, 0)), (1.12, (0, -2, 0)), (1.5, z)],
               leg_fl=[(0, z), (0.35, (20, 0, 0)), (0.6, (-160, 0, 15)), (1.0, (-160, 0, 15)), (1.12, (25, 0, 0)), (1.5, z)],
               leg_fr=[(0, z), (0.35, (20, 0, 0)), (0.6, (-160, 0, -15)), (1.0, (-160, 0, -15)), (1.12, (25, 0, 0)), (1.5, z)],
               leg_bl=[(0, z), (0.35, (40, 0, 0)), (0.6, (-30, 0, 0)), (1.12, (20, 0, 0)), (1.5, z)], leg_br=[(0, z), (0.35, (40, 0, 0)), (0.6, (-30, 0, 0)), (1.12, (20, 0, 0)), (1.5, z)],
               head=[(0, z), (0.6, (-40, 0, 0)), (1.12, (10, 0, 0)), (1.5, z)], jaw=[(0, z), (0.5, (35, 0, 0)), (1.2, (35, 0, 0)), (1.5, z)])
        # barrage: rapid alternating hammer-fists
        fl, fr = [(0, z)], [(0, z)]
        for k in range(6):
            t0 = 0.15 + k * 0.22
            (fl if k % 2 == 0 else fr).extend([(t0, (-130, 0, 0)), (t0 + 0.11, (30, 0, 0))])
        fl.append((1.6, z)); fr.append((1.6, z))
        m.anim("attack.barrage", 1.6, False, leg_fl=sorted(fl), leg_fr=sorted(fr),
               body=[(0, z), (0.15, (30, 0, 0)), (1.4, (30, 0, 0)), (1.6, z)],
               head=[(0, z), (0.15, (-25, 0, 0)), (1.4, (-25, 0, 0)), (1.6, z)], jaw=[(0, z), (0.15, (35, 0, 0)), (1.4, (35, 0, 0)), (1.6, z)])

def cobra_combat(m):
    z = Z0
    m.anim("attack.flare", 1.3, False,
           neck=[(0, z), (0.3, (80, 0, 0)), (0.6, (80, 12, 0)), (0.9, (80, -12, 0)), (1.1, (80, 0, 0)), (1.3, z)],
           head=[(0, z), (0.3, (-76, 0, 0)), (1.1, (-76, 0, 0)), (1.3, z)],
           jaw=[(0, z), (0.3, (60, 0, 0)), (1.1, (60, 0, 0)), (1.3, z)],
           hood_l__scale=[(0, (0.55, 1, 0.85)), (0.3, (1.4, 1, 1.1)), (1.1, (1.4, 1, 1.1)), (1.3, (0.55, 1, 0.85))],
           hood_r__scale=[(0, (0.55, 1, 0.85)), (0.3, (1.4, 1, 1.1)), (1.1, (1.4, 1, 1.1)), (1.3, (0.55, 1, 0.85))])

def scorpion_combat(m):
    z = Z0
    legs = [f"leg{i}_{s}" for i in range(4) for s in ("l", "r")]
    tails = [f"tail{i}" for i in range(1, 7)]
    tr = {"body__pos": [(0, z), (0.6, (0, -9, 0)), (2.5, (0, -9, 0)), (2.7, (0, 5, 0)), (3.0, z)],
          "body": [(0, z), (0.6, (-10, 0, 0)), (2.5, (-10, 0, 0)), (2.7, (14, 0, 0)), (3.0, z)]}
    for i, lg in enumerate(legs):
        tr[lg] = [(k * 0.1, (0, 0, (18 if (k + i) % 2 else -10))) for k in range(7)] + [(2.5, z), (2.7, (0, 0, 30)), (3.0, z)]
    for tb in tails: tr[tb] = [(0, z), (0.6, (10, 0, 0)), (2.5, (10, 0, 0)), (2.7, (-14, 0, 0)), (3.0, z)]
    m.anim("attack.burrow", 3.0, False, **tr)
    tr = {"body": [(k * 0.1, (0, -36 * k, 0)) for k in range(11)]}
    for tb in tails: tr[tb] = [(0, z), (0.2, (30, 0, 0)), (0.8, (30, 0, 0)), (1.0, z)]
    m.anim("attack.sweep", 1.0, False, **tr)

def croc_combat(m):
    z = Z0
    tails = [f"tail{i}" for i in range(1, 7)]
    tr = {"body": [(0, z), (0.25, (0, -18, 0)), (0.45, (0, 26, 0)), (0.9, z)]}
    for i, tb in enumerate(tails):
        tr[tb] = [(0, z), (0.25, (0, -14 - 3 * i, 0)), (0.45 + i * 0.03, (0, 26 + 4 * i, 0)), (0.9, z)]
    m.anim("attack.tailwhip", 0.9, False, **tr)
    m.anim("attack.ambush", 1.2, False, body__pos=[(0, (0, -3.5, 0)), (0.5, (0, -4, 1)), (0.7, (0, 2, -8)), (1.2, z)],
           head=[(0, z), (0.5, (16, 0, 0)), (0.7, (-6, 0, 0)), (1.2, z)],
           jaw=[(0, z), (0.5, (65, 0, 0)), (0.68, (65, 0, 0)), (0.78, z), (1.2, z)])

def kraken_combat(m):
    z = Z0
    arms = [[f"arm{i}_{j}" for j in range(5)] for i in range(8)]
    # erupt: every arm rears back and spreads, then whips down (tentacles burst from the sea floor in game)
    tr = {}
    for i, chain in enumerate(arms):
        a = math.radians(22.5 + 45 * i); sx, sy = math.sin(a), math.cos(a)
        for j, bn in enumerate(chain):
            up = 55 if j == 0 else 12
            dn = -35 if j == 0 else -16
            tr[bn] = [(0, z), (0.7, (up * sy, -up * sx, 0)), (1.0, (dn * sy, -dn * sx, 0)), (1.8, z)]
    tr["body"] = [(0, z), (0.7, (16, 0, 0)), (1.0, (-10, 0, 0)), (1.8, z)]
    tr["body__scale"] = [(0, (1, 1, 1)), (0.7, (1.1, 1.1, 1.0)), (1.0, (0.95, 0.95, 1.05)), (1.8, (1, 1, 1))]
    m.anim("attack.erupt", 1.8, False, **tr)
    # tidal wave: mantle swells, every arm flares fully open, then a massive push
    tr = {}
    for i, chain in enumerate(arms):
        a = math.radians(22.5 + 45 * i); sx, sy = math.sin(a), math.cos(a)
        for j, bn in enumerate(chain):
            v = 40 if j == 0 else 8
            tr[bn] = [(0, z), (0.8, (v * sy, -v * sx, 0)), (1.1, (-v * 0.4 * sy, v * 0.4 * sx, 0)), (1.6, z)]
    tr["body__scale"] = [(0, (1, 1, 1)), (0.8, (1.18, 1.18, 0.95)), (1.05, (0.86, 0.86, 1.1)), (1.6, (1, 1, 1))]
    m.anim("attack.wave", 1.6, False, **tr)
    _copy(m, "attack.grab", "attack.drag")

def _with_combat(build, fn, *a):
    def go():
        m = build(); fn(m, *a); return m
    return go

for _n, _fn, _a in (("lion", cat_combat, (True,)), ("lioness", cat_combat, ()), ("tiger", cat_combat, ()),
                    ("hippo", heavy_combat, ("hippo",)), ("rhino", heavy_combat, ("rhino",)), ("grizzly", heavy_combat, ("grizzly",)),
                    ("gorilla", heavy_combat, ("gorilla",)), ("cobra", cobra_combat, ()), ("scorpion", scorpion_combat, ()),
                    ("crocodile", croc_combat, ()), ("kraken", kraken_combat, ())):
    ALL[_n] = _with_combat(ALL[_n], _fn, *_a)



# ====================================================================== v5 ANIMATION POLISH (attack movement quality)
# Classic animation principles applied to every attack: anticipation (wind-ups pushed further and held a beat),
# snappy strikes (accelerate into the hit), follow-through (overshoot and settle), smooth everything else,
# and tails/necks that lag behind the body (secondary motion).
def _mag(a, b): return max(abs(x - y) for x, y in zip(a, b))

def _polish_track(frames, ch, length):
    fr = [list(f[:2]) + [None] for f in sorted(frames, key=lambda f: f[0])]
    if len(fr) < 2: return [tuple(f[:2]) for f in fr]
    if len(fr) >= 5:                                                 # continuous spins / rolls stay linear
        for ax in range(3):
            ds = [fr[i][1][ax] - fr[i - 1][1][ax] for i in range(1, len(fr))]
            big = [d for d in ds if abs(d) > 1e-6]
            if len(big) >= 4 and (all(d > 0 for d in big) or all(d < 0 for d in big)) and max(abs(d) for d in big) >= 30:
                return [tuple(f[:2]) for f in fr]
    fast_rot, fast_pos = (150.0, 14.0), (20.0, 2.0)
    thr_speed, thr_size = fast_rot if ch == "rotation" else fast_pos
    if ch == "scale": thr_speed, thr_size = 3.0, 0.25
    n = len(fr)
    fast = [False] * n; speed = [0.0] * n
    for i in range(1, n):
        dt = max(1e-3, fr[i][0] - fr[i - 1][0]); d = _mag(fr[i][1], fr[i - 1][1])
        speed[i] = d / dt
        fast[i] = speed[i] > thr_speed and d >= thr_size
    def rev(i):   # does segment i+1 go back the way segment i came?
        a = [x - y for x, y in zip(fr[i][1], fr[i - 1][1])]; b = [x - y for x, y in zip(fr[i + 1][1], fr[i][1])]
        return sum(x * y for x, y in zip(a, b)) < 0
    windup = [False] * n
    for i in range(1, n - 1):
        windup[i] = fast[i + 1] and speed[i] < speed[i + 1] and rev(i)
    out = []
    for i in range(n):
        t, v, _ = fr[i]
        ease = None
        if i > 0:
            if windup[i]: ease = "easeOutQuad"                      # wind-up decelerates into the cocked pose
            elif fast[i]: ease = "easeInCubic"                      # accelerate into the hit, stop dead on contact
            elif fast[i - 1]: ease = "easeOutBack"                  # follow-through: overshoot then settle
            else: ease = "easeInOutSine"                            # everything else eases in and out
        if 0 < i < n - 1 and fast[i + 1] and (windup[i] or not fast[i]) and ch != "scale":
            # anticipation: wind further back, and reach the wind-up a beat early so it holds
            nxt = fr[i + 1][1]
            v2 = tuple(a + 0.14 * (a - b) for a, b in zip(v, nxt))
            hold = min(0.07, (t - fr[i - 1][0]) * 0.35)
            if hold > 0.02:
                out.append((round(t - hold, 3), v2, ease))
                out.append((t, v2, "linear"))
                continue
            v = v2
        out.append((t, tuple(v), ease))
    # dedupe times
    res, seen = [], set()
    for f in out:
        if f[0] in seen or f[0] < 0 or f[0] > length + 1e-6: continue
        seen.add(f[0]); res.append(f)
    return sorted(res, key=lambda f: f[0])

def _secondary(a, chain, src="body", lag=0.06, k=(-0.9, -1.2)):
    """tails trail the body: delayed, opposed copy of the body's swing, plus a whip on each fast body move"""
    bones = a["bones"]
    if any(c in bones for c in chain) or src not in bones or "rotation" not in bones[src]: return
    body = sorted(bones[src]["rotation"], key=lambda f: f[0]); L = a["length"]
    for j, c in enumerate(chain, 1):
        d = lag * j; s = 1 + 0.25 * (j - 1)
        fr = [(0, Z0)]
        for f in body:
            t = round(min(L, f[0] + d), 3)
            if 0 < t < L: fr.append((t, (k[0] * f[1][0] * s, k[1] * f[1][1] * s, 0)))
        fr.append((L, Z0))
        bones[c] = {"rotation": sorted({f[0]: f for f in fr}.values(), key=lambda f: f[0])}

TAILS = {"lion": ["tail1", "tail2", "tail3"], "lioness": ["tail1", "tail2", "tail3"], "tiger": ["tail1", "tail2", "tail3"],
         "crocodile": [f"tail{i}" for i in range(1, 7)], "scorpion": [], "hippo": ["tail1"], "rhino": ["tail1"], "grizzly": ["tail1"]}

# whole-body involvement for attacks that only moved the head/limbs: the body lunges, braces and recoils
BODY_EXTRA = {
    ("hippo", "attack.chomp"): dict(body__pos=[(0, Z0), (0.35, (0, 0.5, 2)), (0.55, (0, -1, -4)), (1.0, Z0)],
                                    leg_fl=[(0, Z0), (0.35, (-8, 0, 0)), (0.55, (16, 0, 0)), (1.0, Z0)], leg_fr=[(0, Z0), (0.35, (-8, 0, 0)), (0.55, (16, 0, 0)), (1.0, Z0)]),
    ("hippo", "attack.charge"): dict(body=[(0, Z0), (0.3, (-6, 0, 0)), (1.4, (-6, 0, 0)), (1.6, Z0)]),
    ("rhino", "attack.gore"): dict(body__pos=[(0, Z0), (0.25, (0, -1, 2)), (0.45, (0, 0.5, -4)), (0.8, Z0)],
                                   leg_fl=[(0, Z0), (0.25, (-10, 0, 0)), (0.45, (18, 0, 0)), (0.8, Z0)], leg_fr=[(0, Z0), (0.25, (-10, 0, 0)), (0.45, (18, 0, 0)), (0.8, Z0)]),
    ("rhino", "attack.charge"): dict(body=[(0, Z0), (0.2, (-8, 0, 0)), (1.6, (-8, 0, 0)), (1.8, Z0)]),
    ("rhino", "attack.toss"): dict(body__pos=[(0, Z0), (0.3, (0, -1, 1)), (0.5, (0, 1, -3)), (0.9, Z0)]),
    ("scorpion", "attack.sting"): dict(body__pos=[(0, Z0), (0.35, (0, 0.5, 2)), (0.5, (0, -0.5, -3)), (0.9, Z0)],
                                       arm_l=[(0, Z0), (0.35, (0, -25, 0)), (0.6, (0, -25, 0)), (0.9, Z0)], arm_r=[(0, Z0), (0.35, (0, 25, 0)), (0.6, (0, 25, 0)), (0.9, Z0)]),
    ("scorpion", "attack.pinch"): dict(body__pos=[(0, Z0), (0.25, (0, 0, 1.5)), (0.4, (0, 0, -2.5)), (0.8, Z0)],
                                       tail1=[(0, Z0), (0.25, (-10, 0, 0)), (0.4, (8, 0, 0)), (0.8, Z0)]),
    ("cobra", "attack.strike"): dict(seg1=[(0, Z0), (0.2, (0, 14, 0)), (0.32, (0, -8, 0)), (0.6, Z0)], seg2=[(0, Z0), (0.2, (0, -14, 0)), (0.32, (0, 8, 0)), (0.6, Z0)],
                                     hood_l__scale=[(0, (0.55, 1, 0.85)), (0.18, (1.3, 1, 1.05)), (0.45, (1.3, 1, 1.05)), (0.6, (0.55, 1, 0.85))],
                                     hood_r__scale=[(0, (0.55, 1, 0.85)), (0.18, (1.3, 1, 1.05)), (0.45, (1.3, 1, 1.05)), (0.6, (0.55, 1, 0.85))]),
    ("grizzly", "attack.swipe"): dict(body__pos=[(0, Z0), (0.2, (0, 1, 1)), (0.35, (0, 1, -2)), (0.6, (0, 1, -3)), (1.0, Z0)]),
    ("gorilla", "attack.throw"): dict(body__pos=[(0, Z0), (0.3, (0, -2, 1)), (0.6, (0, 1, -2)), (1.1, Z0)],
                                      leg_bl=[(0, Z0), (0.3, (20, 0, 0)), (0.6, (-15, 0, 0)), (1.1, Z0)], leg_br=[(0, Z0), (0.3, (20, 0, 0)), (0.6, (-15, 0, 0)), (1.1, Z0)]),
    ("gorilla", "attack.pound"): dict(body__pos=[(0, Z0), (0.45, (0, 3, 1)), (0.65, (0, -2.5, -1)), (0.8, (0, -1.5, 0)), (1.2, Z0)],
                                      leg_bl=[(0, Z0), (0.45, (-15, 0, 0)), (0.65, (25, 0, 0)), (1.2, Z0)], leg_br=[(0, Z0), (0.45, (-15, 0, 0)), (0.65, (25, 0, 0)), (1.2, Z0)]),
    ("crocodile", "attack.lunge"): dict(**{f"tail{i}": [(0, Z0), (0.2, (0, 10 + 3 * i, 0)), (0.35, (0, -12 - 3 * i, 0)), (0.7, Z0)] for i in range(1, 7)}),
    ("lion", "attack.bite"): dict(leg_fl=[(0, Z0), (0.2, (-10, 0, 0)), (0.32, (22, 0, 0)), (0.6, Z0)], leg_fr=[(0, Z0), (0.2, (-10, 0, 0)), (0.32, (22, 0, 0)), (0.6, Z0)],
                                  body__pos=[(0, Z0), (0.2, (0, 0, 1)), (0.32, (0, -0.5, -2.5)), (0.6, Z0)]),
}
BODY_EXTRA[("lioness", "attack.bite")] = BODY_EXTRA[("lion", "attack.bite")]
BODY_EXTRA[("tiger", "attack.bite")] = BODY_EXTRA[("lion", "attack.bite")]

def polish(m):
    for (mn, an), tracks in BODY_EXTRA.items():
        if mn != m.name or an not in m.anims: continue
        a = m.anims[an]
        for k, frames in tracks.items():
            bn, ch = (k[:-5], "position") if k.endswith("__pos") else ((k[:-7], "scale") if k.endswith("__scale") else (k, "rotation"))
            a["bones"].setdefault(bn, {}).setdefault(ch, list(frames))
    done = set()
    for an, a in m.anims.items():
        if not an.startswith("attack.") or id(a) in done: continue
        done.add(id(a))
        _secondary(a, TAILS.get(m.name, []))
        for bn, chs in a["bones"].items():
            for ch in list(chs):
                chs[ch] = _polish_track(chs[ch], ch, a["length"])
    return m

def _with_polish(build):
    def go(): return polish(build())
    return go

for _n in ("lion", "lioness", "tiger", "hippo", "rhino", "grizzly", "gorilla", "cobra", "scorpion", "crocodile", "kraken"):
    ALL[_n] = _with_polish(ALL[_n])


if __name__ == "__main__":
    out = sys.argv[1]
    for n in (sys.argv[2:] or V3):
        m = ALL[n](); m.export(out, tex_w=512, density=2)
        print(n, len(m.bones), "bones", sum(len(b.cubes) for b in m.bones), "cubes")