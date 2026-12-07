"""Beast SMP creatures v2 (detailed). Front = -Z, +x = creature's left, units = model pixels (16 = 1 block).
Textures at 2 texels per pixel, painted fur with strands, gradients and occlusion."""
import math, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from beastkit import Model, Paint, Fur, eyes, nose, both, stripes, spots, cat_face, muzzle_face, cyc
from beasts import quad_anims, cat_attacks

def ring(bone, center, radius, n, size, paint, z, start=0, spread=360, tilt=0.0):
    """radial tufts around a centre in the x-y plane (a mane ring)"""
    cx, cy = center
    for i in range(n):
        a = math.radians(start + spread * i / n)
        x, y = cx + radius * math.sin(a), cy + radius * math.cos(a)
        bone.box((x, y, z), size, paint, rot=(tilt, 0, -math.degrees(a)))

def lion_like(name, coat, belly, back, mane=None, mane_in=None, mane_tip=None, k=1.0, seed=7, stripe=None, eye=(226, 170, 40)):
    m = Model(name, seed=seed)
    S = lambda *v: tuple(x * k for x in v)
    pat = stripes(stripe, every=5, width=2, wobble=1, faces=("east", "west", "up", "south")) if stripe else None
    fur = Fur(coat, belly=belly, back=back, strand=0.55, pattern=pat)
    fur_plain = Fur(coat, belly=belly, back=back, strand=0.55)
    cream = Fur(belly, belly=belly, back=coat, strand=0.3)
    dark = Paint((62, 40, 34), noise=0.04)
    body = m.bone("body", S(0, 18, 0))
    body.box(S(0, 17, -7), S(13, 14, 12), fur)                       # deep chest
    body.box(S(0, 17.5, 2), S(11, 11, 8), fur)                        # waist
    body.box(S(0, 18, 9), S(12, 12, 8), fur)                          # hips
    body.box(S(0, 23.6, 2), S(9, 2, 19), fur)                         # topline
    for sx in (-1, 1):
        body.box(S(sx * 4.6, 23.4, -8), S(3, 3, 6), fur, rot=(0, 0, sx * 10))     # shoulder blades
    body.box(S(0, 10.4, -3), S(9, 2, 11), Fur(belly, belly=belly, strand=0.4, tip=back))   # belly fringe
    if mane:
        mp = Fur(mane, back=mane_tip, strand=0.9, tip=mane_tip)
        mpi = Fur(mane_in or mane, back=mane, strand=0.9, tip=mane)
        body.box(S(0, 11.5, -12.5), S(9, 8, 5), mp, rot=(-15, 0, 0))               # chest mane
        body.box(S(0, 8.5, -11.5), S(6, 5, 4), mp, rot=(-8, 0, 0))
    neck = body.bone("neck", S(0, 21, -12), rot=((16 if mane else -9), 0, 0))
    if mane: neck.box(S(0, 22, -15.5), S(9, 10, 8), fur_plain)
    else:
        neck.box(S(0, 20.5, -15.5), S(8, 8, 9), fur_plain, rot=(-8, 0, 0))                # long low neck
        neck.box(S(0, 17.6, -15), S(6, 3, 7), Fur(belly, belly=belly, strand=0.3), rot=(-14, 0, 0))   # throat
    if mane:
        neck.box(S(0, 23.5, -14), S(15, 15, 9), mp)                                 # back mane over neck and shoulders
        neck.box(S(0, 26, -9), S(12, 9, 6), mp, rot=(-12, 0, 0))
    head = neck.bone("head", S(0, 25, -19), rot=((-16 if mane else 7), 0, 0))
    hf = Fur(coat, belly=belly, back=back, strand=0.35, overlay=cat_face(eye))
    head.box(S(0, 26, -23), S(9, 8, 8), hf)                                         # cranium
    head.box(S(0, 28.6, -27.3), S(9, 1.8, 1.4), fur_plain)                          # brow
    for sx in (-1, 1):
        head.box(S(sx * 4.3, 23.6, -25), S(2, 5, 5), cream)                         # cheeks
        head.box(S(sx * 3.4, 30.4, -21), S(3, 3, 1.4), Fur(back, back=(60, 40, 30), strand=0.3), rot=(0, 0, sx * -12))   # ears
    head.box(S(0, 23, -29.5), S(7, 5, 5), Fur(belly, belly=belly, back=coat, strand=0.25, overlay=muzzle_face()))   # muzzle
    head.box(S(0, 25.6, -29), S(3, 2, 5.2), fur_plain, rot=(10, 0, 0))             # nose bridge
    for sx in (-1, 1):                                                              # eyes: raised so they always read
        head.box(S(sx * 2.7, 25.9, -27.12), S(2.2, 1.3, 0.3), Paint(eye, noise=0.03))
        head.box(S(sx * 2.7, 25.9, -27.3), S(0.5, 1.3, 0.2), Paint((14, 10, 8), noise=0.0))
        head.box(S(sx * 2.7, 26.75, -27.25), S(2.6, 0.45, 0.4), Paint((58, 38, 28), noise=0.03))       # upper lid line
        head.box(S(sx * 3.3, 24.9, -27.2), S(1.0, 0.8, 0.3), Paint((236, 222, 196), noise=0.03))      # light under-eye patch
    head.box(S(0, 25.5, -32.1), S(3.4, 1.4, 0.8), dark)                             # nose leather
    jaw = head.bone("jaw", S(0, 21.5, -27))
    jaw.box(S(0, 20.3, -29.6), S(5, 1.6, 5), cream)
    for sx in (-1, 1):
        jaw.box(S(sx * 1.6, 21.4, -31.6), S(0.8, 1.4, 0.8), Paint((238, 234, 216), noise=0.02))
    jaw.box(S(0, 19.6, -28), S(4, 1, 3), Fur(belly, strand=0.5, tip=back))         # chin whiskers
    if mane:
        import random
        rr = random.Random(seed)
        mn = head.bone("mane", S(0, 25, -22))
        mn.box(S(0, 25.5, -18), S(13, 14, 9), mpi)                                   # core behind the face
        # face ruff: short tufts hugging the face, swept back
        for i in range(14):
            a = math.radians(-150 + 300 * i / 13)
            r = 6.2 + rr.uniform(-0.4, 0.6)
            mn.box(S(r * math.sin(a), 24.5 + r * math.cos(a), -21.5 + rr.uniform(-0.6, 0.6)),
                   S(3.2 + rr.uniform(0, 1), 5.5 + rr.uniform(0, 2), 5), mpi, rot=(-22 + rr.uniform(-8, 8), 0, -math.degrees(a) + rr.uniform(-10, 10)))
        # outer shag: long dark locks pointing out and back, uneven outline
        for i in range(18):
            a = math.radians(-165 + 330 * i / 17)
            r = 8.2 + rr.uniform(-0.8, 1.2)
            L = 7 + rr.uniform(0, 3)
            mn.box(S(r * math.sin(a), 24.5 + r * math.cos(a), -17 + rr.uniform(-1, 1.5)),
                   S(4 + rr.uniform(0, 1.5), L, 8 + rr.uniform(0, 3)), mp, rot=(-30 + rr.uniform(-10, 10), 0, -math.degrees(a) + rr.uniform(-12, 12)))
        # top crest + locks down the nape
        for j in range(4):
            mn.box(S(rr.uniform(-2, 2), 31 + rr.uniform(-0.5, 0.5), -15 + j * 3.2), S(7 - j * 0.8, 4, 4.5), mp, rot=(-18 - j * 6, 0, rr.uniform(-8, 8)))
    # legs
    paw = Fur(belly, belly=belly, back=coat, strand=0.3)
    fl = body.bone("leg_fl", S(4.5, 19, -8))
    fl.box(S(4.9, 16.5, -8), S(5, 9, 6.5), fur)
    fl.box(S(4.7, 10, -8), S(4.6, 8, 5), fur)
    flk = fl.bone("knee_fl", S(4.6, 6.5, -8))
    flk.box(S(4.7, 3.8, -8.2), S(4.2, 5.5, 4.2), fur)
    flk.box(S(4.7, 1.2, -9.4), S(5.2, 2.4, 5.8), paw)
    bl = body.bone("leg_bl", S(4.6, 19, 9))
    bl.box(S(5.0, 15.5, 9.5), S(5.6, 11.5, 8.5), fur)
    blk = bl.bone("knee_bl", S(4.6, 10.5, 11))
    blk.box(S(4.7, 6, 12), S(4.2, 9, 4.2), fur, rot=(-16, 0, 0))
    blk.box(S(4.7, 1.2, 12.3), S(5.2, 2.4, 5.8), paw)
    # tail with a dark tuft
    t1 = body.bone("tail1", S(0, 22, 13), rot=(55, 0, 0))
    t1.cube(S(-1.1, 21, 13), S(2.2, 2.2, 7), fur_plain)
    t2 = t1.bone("tail2", S(0, 22, 20), rot=(-25, 0, 0))
    t2.cube(S(-1, 21.1, 20), S(2, 2, 7), fur_plain)
    t3 = t2.bone("tail3", S(0, 22, 27), rot=(-20, 0, 0))
    t3.cube(S(-0.9, 21.2, 27), S(1.8, 1.8, 5), fur_plain)
    tuft = Fur(mane_tip or (70, 44, 26), back=(50, 32, 20), strand=0.8)
    t3.box(S(0, 22, 33.5), S(3.4, 3.4, 4), tuft)
    t3.box(S(0, 22, 35.8), S(2.4, 2.4, 1.6), tuft)
    m.mirror()
    legs = {"fl": ("leg_fl", "knee_fl"), "fr": ("leg_fr", "knee_fr"), "bl": ("leg_bl", "knee_bl"), "br": ("leg_br", "knee_br")}
    quad_anims(m, legs)
    cat_attacks(m, k, bool(mane))
    return m

def lion():
    return lion_like("lion", coat=(206, 158, 92), belly=(238, 216, 172), back=(176, 126, 62),
                     mane=(128, 76, 36), mane_in=(168, 110, 52), mane_tip=(74, 42, 20), k=1.0, seed=7)

def lioness():
    return lion_like("lioness", coat=(204, 160, 98), belly=(238, 220, 180), back=(178, 132, 72), mane=None, mane_tip=(80, 52, 30), k=0.92, seed=9,
                     eye=(214, 176, 60))

def tiger():
    return lion_like("tiger", coat=(222, 120, 38), belly=(240, 234, 222), back=(196, 98, 28), mane=None, mane_tip=(24, 18, 14), k=1.1, seed=13,
                     stripe=(26, 18, 14), eye=(196, 210, 90))

ALL = {"lion": lion, "lioness": lioness, "tiger": tiger}


# ====================================================================== KRAKEN
def kraken():
    import random
    m = Model("kraken", seed=21)
    rr = random.Random(21)
    skin = Fur((92, 22, 36), belly=(170, 86, 84), back=(54, 10, 24), strand=0.12, dark=0.9, light=1.05)
    skin_l = Fur((118, 32, 46), belly=(196, 112, 104), back=(74, 16, 30), strand=0.1)
    hide = Fur((64, 16, 28), back=(40, 8, 18), strand=0.1, pattern=spots((30, 4, 12), r=2))
    sucker = Paint((222, 168, 150), noise=0.05, pattern=spots((140, 60, 64), r=2, faces=("down",)))
    lum = Paint((90, 240, 230), noise=0.04)
    bone_c = Paint((222, 214, 190), noise=0.04)
    Y = 34
    body = m.bone("body", (0, Y, 4))
    for i, (z, w, h, L) in enumerate([(16, 32, 30, 16), (31, 30, 28, 14), (44, 25, 24, 12), (55, 19, 18, 10), (63, 12, 12, 8), (69, 6, 6, 5)]):
        body.box((0, Y + 2 + i * 0.7, z), (w, h, L), hide if i % 2 else skin)
    for sx in (-1, 1):
        body.box((sx * 11, Y + 6, 64), (16, 2.5, 15), skin_l, rot=(0, sx * 22, sx * -8))          # fins
        for k in range(6):                                                                       # bioluminescent rows
            body.box((sx * (15.6 - k * 1.3), Y + 4 - k * 0.2, 12 + k * 8), (0.6, 1.6, 2.4), lum, glow=True)
            body.box((sx * (13.5 - k * 1.2), Y - 6 + k * 0.4, 14 + k * 8), (0.6, 1.2, 1.8), lum, glow=True)
    for k in range(7):                                                                           # bone spikes down the ridge
        z = 10 + k * 8.5; hgt = 7 - abs(k - 2) * 0.8
        body.box((0, Y + 17 + hgt / 2 - k * 0.6, z), (2.4, hgt, 3), bone_c, rot=(-25, 0, 0))
    head = body.bone("head", (0, Y, 2))
    head.box((0, Y, -1), (28, 24, 16), skin_l)
    head.box((0, Y + 10, -2), (22, 6, 14), hide)                                                 # armoured crown
    for sx in (-1, 1):
        head.box((sx * 14.2, Y + 2, -2), (0.8, 10, 10), Paint((255, 190, 30), noise=0.04), glow=True)   # eye
        head.box((sx * 14.5, Y + 2, -2), (0.6, 8, 2.4), Paint((8, 4, 2), noise=0.0))                    # slit pupil
        head.box((sx * 14.0, Y + 7.6, -2), (1.6, 2.4, 13), hide, rot=(0, 0, sx * -10))                  # heavy brow
        head.box((sx * 14.0, Y - 3.6, -2), (1.4, 1.6, 11), hide)
    head.box((0, Y - 3, -11), (11, 10, 5), Paint((34, 26, 26), noise=0.05))                      # beak
    head.box((0, Y - 5, -14), (6, 4, 3), Paint((20, 14, 14), noise=0.04))
    for i in range(8):
        a = math.radians(22.5 + 45 * i)
        sx, sy = math.sin(a), math.cos(a)
        px, py = 11 * sx, Y + 10 * sy
        parent = head; z0 = -9
        for j in range(5):
            L = 14 - j * 1.8; th = 7 - j * 1.15
            b = parent.bone(f"arm{i}_{j}", (px, py, z0), rot=((24 * sy, -24 * sx, 0) if j == 0 else (rr.uniform(4, 10) * sy, -rr.uniform(4, 10) * sx, 0)))
            b.box((px, py, z0 - L / 2), (th, th, L), skin)
            b.box((px - sx * th * 0.32, py - sy * th * 0.32, z0 - L / 2), (th * 0.72, th * 0.72, L * 0.9), sucker)
            if j < 3:
                b.box((px + sx * th * 0.45, py + sy * th * 0.45, z0 - L / 2), (1.2, 1.2, 2), bone_c)  # hooks on the outer side
            parent = b; z0 -= L
        parent.box((px, py, z0 - 2), (1.6, 1.6, 4), skin_l)
    for side in (-1, 1):
        parent = head; px, py, z0 = side * 5, Y - 6, -11
        for j in range(7):
            L = 13
            b = parent.bone(f"tent{'l' if side > 0 else 'r'}_{j}", (px, py, z0), rot=((-12, -side * 6, 0) if j == 0 else (rr.uniform(-6, 6), rr.uniform(-6, 6), 0)))
            b.box((px, py, z0 - L / 2), (3.4, 3.4, L), skin_l)
            parent = b; z0 -= L
        parent.box((px, py, z0 - 5), (8, 5, 11), hide)
        parent.box((px, py - 2.2, z0 - 5), (6.5, 1.4, 10), sucker)
        for k in range(4):
            parent.box((px + (k % 2 * 2 - 1) * 2, py - 3.4, z0 - 2 - k * 2.4), (0.8, 1.8, 0.8), bone_c)
    kraken_anims(m)
    return m

def kraken_anims(m):
    z = (0, 0, 0)
    arms = [[f"arm{i}_{j}" for j in range(5)] for i in range(8)]
    tents = [[f"tent{s}_{j}" for j in range(7)] for s in ("l", "r")]
    def wave(T, amp, n=12, speed=1.0, lift=0.0):
        tr = {}
        for i, chain in enumerate(arms):
            a = math.radians(22.5 + 45 * i); sx, sy = math.sin(a), math.cos(a)
            for j, bn in enumerate(chain):
                tr[bn] = [(round(T * k / n, 4), ((amp * math.sin(2 * math.pi * (k / n * speed - j * 0.18 - i * 0.12)) + lift) * sy,
                                                 -(amp * math.sin(2 * math.pi * (k / n * speed - j * 0.18 - i * 0.12)) + lift) * sx, 0)) for k in range(n + 1)]
        for s, chain in enumerate(tents):
            for j, bn in enumerate(chain):
                tr[bn] = [(round(T * k / n, 4), (amp * 0.8 * math.sin(2 * math.pi * (k / n - j * 0.15 - s * 0.5)),
                                                 amp * 0.6 * math.cos(2 * math.pi * (k / n - j * 0.15 - s * 0.5)), 0)) for k in range(n + 1)]
        return tr
    tr = wave(4.0, 9); tr["body__pos"] = [(0, z), (2.0, (0, 2, 0)), (4.0, z)]
    tr["body__scale"] = [(0, (1, 1, 1)), (1.0, (1.04, 1.04, 0.98)), (2.0, (1, 1, 1)), (3.0, (1.04, 1.04, 0.98)), (4.0, (1, 1, 1))]
    m.anim("misc.idle", 4.0, True, **tr)
    # swim: jet pulses, arms streamline back together then flare
    tr = {}
    for i, chain in enumerate(arms):
        a = math.radians(22.5 + 45 * i); sx, sy = math.sin(a), math.cos(a)
        for j, bn in enumerate(chain):
            tr[bn] = [(0, (-20 * sy * (j == 0), 20 * sx * (j == 0), 0)), (0.6, (14 * sy, -14 * sx, 0)), (1.2, (-20 * sy * (j == 0), 20 * sx * (j == 0), 0))]
    tr["body__scale"] = [(0, (1, 1, 1)), (0.3, (0.9, 0.9, 1.05)), (0.6, (1.06, 1.06, 0.97)), (1.2, (1, 1, 1))]
    m.anim("move.walk", 1.2, True, **tr)
    m.anim("move.run", 0.8, True, **{k: [(t * 0.66, v) for t, v in fr] for k, fr in tr.items()})
    # grab: both feeding tentacles shoot straight forward, clubs snap shut, drag back
    tr = {}
    for s, chain in enumerate(tents):
        for j, bn in enumerate(chain):
            tr[bn] = [(0, z), (0.3, ((-6 if j == 0 else 0), 0, 0)), (0.5, ((-6 if j == 0 else 0), 0, 0)), (0.9, ((20 if j > 2 else 6), 0, 0)), (1.4, z)]
    tr["head"] = [(0, z), (0.3, (-6, 0, 0)), (0.9, (8, 0, 0)), (1.4, z)]
    m.anim("attack.grab", 1.4, False, **tr)
    # slam: arms rear up high then crash down
    tr = {}
    for i, chain in enumerate(arms):
        for j, bn in enumerate(chain):
            tr[bn] = [(0, z), (0.5, ((50 if j == 0 else 18), 0, 0)), (0.75, ((-40 if j == 0 else -12), 0, 0)), (1.3, z)]
    tr["body"] = [(0, z), (0.5, (14, 0, 0)), (0.75, (-12, 0, 0)), (1.3, z)]
    m.anim("attack.slam", 1.3, False, **tr)
    # ink: mantle squeezes, body kicks back
    m.anim("attack.ink", 0.9, False, body__scale=[(0, (1, 1, 1)), (0.2, (1.12, 1.12, 0.95)), (0.35, (0.82, 0.82, 1.08)), (0.9, (1, 1, 1))],
           body__pos=[(0, z), (0.35, (0, 0, 10)), (0.9, z)])
    # whirlpool: arms spread wide, whole body spins
    tr = wave(4.0, 14, n=32, speed=4.0)
    tr["body"] = [(i * 0.25, (0, 0, 90 * i)) for i in range(17)]
    m.anim("attack.whirl", 4.0, False, **tr)
    tr = {"body": [(0, z), (2.0, (0, 0, 160))], "body__pos": [(0, z), (2.0, (0, -14, 0))]}
    for chain in arms:
        for bn in chain: tr[bn] = [(0, z), (2.0, (-8, 0, 0))]
    m.anim("misc.die", 2.0, "hold_on_last_frame", **tr)
    m.anims["attack.swing"] = m.anims["attack.slam"]

ALL["kraken"] = kraken


# ====================================================================== shared helpers for the heavy animals
def leg2(parent, name, hip, up_size, up_c, knee, lo_size, lo_c, foot_size, foot_c, fur, foot, rot_lo=(0, 0, 0)):
    a = parent.bone(f"leg_{name}", hip)
    a.box(up_c, up_size, fur)
    b = a.bone(f"knee_{name}", knee)
    b.box(lo_c, lo_size, fur, rot=rot_lo)
    b.box(foot_c, foot_size, foot)
    return a, b

def heavy_anims(m, legs, stride=16, knee=14, walk_len=1.3, run_len=0.8, head="head", tail=("tail1",), body="body"):
    n = 8
    def legs_tr(T, amp, kamp, ph):
        tr = {}
        for k, (up, lo) in legs.items():
            p0 = ph[k]
            tr[up] = cyc(T, n, lambda p, p0=p0: (amp * math.sin(2 * math.pi * (p + p0)), 0, 0))
            tr[lo] = cyc(T, n, lambda p, p0=p0, k=k: ((-1 if k[0] == "f" else 1) * kamp * max(0.0, math.sin(2 * math.pi * (p + p0 + 0.25))), 0, 0))
        return tr
    tr = legs_tr(walk_len, stride, knee, {"fl": 0, "br": 0, "fr": 0.5, "bl": 0.5})
    tr[body] = cyc(walk_len, n, lambda p: (0, 2.0 * math.sin(2 * math.pi * p), 1.6 * math.sin(2 * math.pi * p)))
    tr[body + "__pos"] = cyc(walk_len, n, lambda p: (0, 0.4 * math.sin(4 * math.pi * p), 0))
    tr[head] = cyc(walk_len, n, lambda p: (2 * math.sin(4 * math.pi * p + 0.5), 0, 0))
    for i, t in enumerate(tail): tr[t] = cyc(walk_len, n, lambda p, i=i: (0, 10 * math.sin(2 * math.pi * (p - i * 0.15)), 0))
    m.anim("move.walk", walk_len, True, **tr)
    tr = legs_tr(run_len, stride * 1.5, knee * 1.6, {"fl": 0, "fr": 0.1, "bl": 0.5, "br": 0.6})
    tr[body] = cyc(run_len, n, lambda p: (4 * math.sin(2 * math.pi * p), 0, 0))
    tr[body + "__pos"] = cyc(run_len, n, lambda p: (0, 1.0 * math.sin(2 * math.pi * p + 1), 0))
    tr[head] = cyc(run_len, n, lambda p: (-6 + 4 * math.sin(2 * math.pi * p), 0, 0))
    m.anim("move.run", run_len, True, **tr)
    tr = {body + "__pos": cyc(4.0, n, lambda p: (0, 0.35 * math.sin(2 * math.pi * p), 0)),
          head: [(0, (0, 0, 0)), (1.3, (-3, 12, 0)), (2.2, (-3, 12, 0)), (3.0, (2, -10, 0)), (4.0, (0, 0, 0))]}
    for i, t in enumerate(tail): tr[t] = cyc(4.0, n, lambda p, i=i: (0, 14 * math.sin(2 * math.pi * (p * 2 - i * 0.2)), 0))
    m.anim("misc.idle", 4.0, True, **tr)
    tr = {body: [(0, (0, 0, 0)), (1.0, (0, 0, 85))], body + "__pos": [(0, (0, 0, 0)), (1.0, (0, -6, 0))]}
    m.anim("misc.die", 1.0, "hold_on_last_frame", **tr)

def skin(c, belly=None, back=None, folds=None, spots_c=None):
    pat = stripes(folds, every=6, width=1, wobble=0, faces=("east", "west", "up"), axis="v") if folds else (spots(spots_c, r=2) if spots_c else None)
    return Fur(c, belly=belly, back=back, strand=0.12, dark=0.92, light=1.05, pattern=pat)

Z0 = (0, 0, 0)

# ====================================================================== HIPPO
def hippo():
    m = Model("hippo", seed=31)
    sk = skin((112, 98, 108), belly=(198, 152, 152), back=(86, 74, 86))
    pink = skin((206, 150, 150), belly=(220, 170, 168))
    dark = Paint((40, 30, 34), noise=0.03); ivory = Paint((236, 228, 206), noise=0.03)
    body = m.bone("body", (0, 17, 0))
    body.box((0, 17, 2), (22, 18, 32), sk)
    body.box((0, 17.5, -12), (20, 17, 6), sk)
    body.box((0, 25.6, 4), (16, 2, 24), sk)
    for sx in (-1, 1): body.box((sx * 11.4, 16, 2), (1.6, 14, 28), sk)             # rounded flanks
    body.box((0, 7.4, 3), (18, 2, 26), skin((180, 140, 142), belly=(198, 152, 152)))   # sagging belly
    head = body.bone("head", (0, 20, -15))
    head.box((0, 22, -21), (14, 10, 12), skin((112, 98, 108), back=(86, 74, 86), spots_c=(150, 110, 116)))
    head.box((0, 21.5, -31), (17, 9, 10), sk)                                    # big muzzle
    head.box((0, 18.2, -30.5), (15, 2.6, 10), pink)                              # upper lip
    for sx in (-1, 1):
        head.box((sx * 4.6, 27.6, -24), (3, 2, 3), sk)                           # eye bumps
        head.box((sx * 4.6, 28.0, -25.6), (1.6, 1.2, 0.4), Paint((30, 20, 16), noise=0))
        head.box((sx * 5.4, 28.5, -18.5), (2, 2.4, 1.2), sk)                     # ears
        head.box((sx * 3.8, 26.1, -35.2), (2.4, 1, 1.6), dark)                   # nostrils
    jaw = head.bone("jaw", (0, 18.5, -18))
    jaw.box((0, 16.2, -28), (15, 4.4, 18), sk)
    jaw.box((0, 18.4, -28.5), (13, 0.6, 15), pink)                               # inside of the mouth
    for sx in (-1, 1):
        jaw.box((sx * 6, 20.6, -34.5), (2, 4.4, 2), ivory, rot=(-10, 0, 0))     # tusks
        jaw.box((sx * 3, 19.6, -35.6), (1.4, 2.4, 1.4), ivory)
    leg2(body, "fl", (6.5, 12, -9), (7, 7, 7), (6.5, 9.5, -9), (6.5, 6, -9), (6.5, 6, 6.5), (6.5, 3, -9), (7.5, 1.5, 7.5), (6.5, 0.75, -9.4), sk, Paint((70, 60, 66), noise=0.04))
    leg2(body, "bl", (6.5, 12, 12), (7.5, 8, 8), (6.5, 9.5, 12), (6.5, 6, 12), (6.5, 6, 6.5), (6.5, 3, 12), (7.5, 1.5, 7.5), (6.5, 0.75, 11.6), sk, Paint((70, 60, 66), noise=0.04))
    t = body.bone("tail1", (0, 20, 18), rot=(55, 0, 0)); t.box((0, 20, 21), (3, 2, 7), sk)
    m.mirror()
    legs = {"fl": ("leg_fl", "knee_fl"), "fr": ("leg_fr", "knee_fr"), "bl": ("leg_bl", "knee_bl"), "br": ("leg_br", "knee_br")}
    heavy_anims(m, legs, stride=14, knee=10, walk_len=1.4)
    m.anim("attack.chomp", 1.0, False, head=[(0, Z0), (0.35, (24, 0, 0)), (0.55, (-10, 0, 0)), (1.0, Z0)],
           jaw=[(0, Z0), (0.35, (78, 0, 0)), (0.5, (78, 0, 0)), (0.6, (0, 0, 0)), (1.0, Z0)],
           body=[(0, Z0), (0.35, (6, 0, 0)), (0.55, (-6, 0, 0)), (1.0, Z0)], body__pos=[(0, Z0), (0.55, (0, 0, -3)), (1.0, Z0)])
    m.anim("attack.charge", 1.6, False, head=[(0, Z0), (0.3, (-14, 0, 0)), (1.4, (-14, 0, 0)), (1.6, Z0)],
           jaw=[(0, Z0), (0.3, (40, 0, 0)), (1.4, (40, 0, 0)), (1.6, Z0)])
    m.anims["attack.swing"] = m.anims["attack.chomp"]
    return m

# ====================================================================== RHINO
def rhino():
    m = Model("rhino", seed=37)
    sk = skin((132, 126, 120), belly=(154, 148, 142), back=(108, 104, 98))
    horn = Paint((196, 186, 160), noise=0.05, back=(150, 140, 116)); dark = Paint((40, 34, 30), noise=0)
    body = m.bone("body", (0, 18, 0))
    body.box((0, 18, 3), (18, 17, 30), sk)
    body.box((0, 26.8, -6), (12, 4, 12), sk, rot=(-8, 0, 0))                     # shoulder hump
    body.box((0, 19, -12), (17, 15, 6), sk)
    for z, w in ((-7, 0), (9, 0)):                                                 # skin fold ridges (shoulder, flank)
        body.box((0, 18.4, z), (18.8, 15, 1.2), skin((116, 110, 104)), rot=(0, 0, 0))
    body.box((0, 10.2, 3), (14, 2, 24), sk)                                        # belly
    head = body.bone("head", (0, 21, -14), rot=(-22, 0, 0))
    head.box((0, 21, -22), (10, 10, 14), sk)
    head.box((0, 19.8, -32), (9, 8, 8), sk)
    head.box((0, 25.2, -33.4), (5.2, 6, 5.6), horn)
    head.box((0, 29.6, -35), (3.6, 5, 3.8), horn, rot=(-18, 0, 0))
    head.box((0, 33.2, -37.2), (2.2, 4.4, 2.4), horn, rot=(-30, 0, 0))
    head.box((0, 36, -39.2), (1.2, 2.6, 1.2), horn, rot=(-40, 0, 0))              # great horn, sweeping forward
    head.box((0, 26.4, -26.5), (3, 4, 3), horn)                                   # rear horn
    for sx in (-1, 1):
        head.box((sx * 5.1, 22.4, -26), (0.4, 1.2, 1.6), dark)                    # small eyes
        head.box((sx * 4.2, 30, -16), (2, 4.6, 2), sk, rot=(0, 0, sx * -16))     # tube ears
    jaw = head.bone("jaw", (0, 17.5, -26))
    jaw.box((0, 16.6, -32), (7, 2, 8), sk)
    leg2(body, "fl", (5.6, 13, -9), (6.5, 8, 7), (5.6, 10, -9), (5.6, 6.5, -9), (6, 6, 6), (5.6, 3.5, -9), (6.6, 1.6, 6.8), (5.6, 0.8, -9.3), sk, Paint((80, 76, 72), noise=0.04))
    leg2(body, "bl", (5.6, 13, 12), (7, 9, 8), (5.6, 10, 12), (5.6, 6.5, 12), (6, 6, 6), (5.6, 3.5, 12), (6.6, 1.6, 6.8), (5.6, 0.8, 11.7), sk, Paint((80, 76, 72), noise=0.04))
    t = body.bone("tail1", (0, 22, 18), rot=(65, 0, 0)); t.box((0, 22, 21), (1.6, 1.6, 7), sk); t.box((0, 22, 25), (2.4, 2.4, 2), Paint((50, 44, 40), noise=0.05))
    m.mirror()
    legs = {"fl": ("leg_fl", "knee_fl"), "fr": ("leg_fr", "knee_fr"), "bl": ("leg_bl", "knee_bl"), "br": ("leg_br", "knee_br")}
    heavy_anims(m, legs, stride=16, knee=12)
    # charge wind-up: front leg scrapes the ground, head swings low
    tr = {"leg_fr": [(i * 0.125, ((-30 if i % 2 else 25), 0, 0)) for i in range(9)],
          "knee_fr": [(i * 0.125, ((-30 if i % 2 == 0 else 0), 0, 0)) for i in range(9)],
          "head": [(0, Z0), (0.25, (-18, 10, 0)), (0.5, (-18, -10, 0)), (0.75, (-18, 10, 0)), (1.0, (-20, 0, 0))],
          "body": [(0, Z0), (1.0, (-4, 0, 0))]}
    m.anim("attack.scrape", 1.0, False, **tr)
    m.anim("attack.charge", 1.8, False, head=[(0, (-20, 0, 0)), (1.6, (-20, 0, 0)), (1.8, Z0)])
    m.anim("attack.gore", 0.8, False, head=[(0, Z0), (0.25, (-26, 0, 0)), (0.45, (34, 0, 0)), (0.8, Z0)],
           body=[(0, Z0), (0.45, (6, 0, 0)), (0.8, Z0)])
    m.anims["attack.swing"] = m.anims["attack.gore"]
    return m

# ====================================================================== GRIZZLY
def grizzly():
    m = Model("grizzly", seed=41)
    fur = Fur((116, 78, 46), belly=(96, 62, 36), back=(92, 60, 36), strand=0.7, tip=(150, 116, 80))
    furl = Fur((132, 92, 56), belly=(110, 74, 44), back=(104, 70, 42), strand=0.6)
    muz = Fur((168, 128, 88), belly=(150, 110, 74), strand=0.3); claw = Paint((230, 222, 200), noise=0.03); dark = Paint((26, 18, 14), noise=0)
    body = m.bone("body", (0, 20, 4))
    body.box((0, 20, 6), (16, 16, 26), fur)
    body.box((0, 27.5, -4), (13, 6, 12), fur, rot=(-6, 0, 0))                    # shoulder hump
    body.box((0, 20, -8), (17, 17, 6), fur)
    head = body.bone("head", (0, 23, -11))
    head.box((0, 23, -17), (12, 11, 11), Fur((122, 84, 50), back=(96, 64, 38), strand=0.5,
                                            overlay=eyes((20, 12, 8), pupil=(250, 250, 250), y=None, gap=3, size=2)))
    head.box((0, 20.5, -24.5), (7, 6, 6), muz)
    head.box((0, 22.8, -27.6), (3.2, 2, 0.8), dark)                                # nose
    for sx in (-1, 1): head.box((sx * 4.8, 29.6, -15), (3.4, 3.4, 2), fur)         # round ears
    jaw = head.bone("jaw", (0, 19, -20))
    jaw.box((0, 18, -24), (6, 2, 6), muz)
    for sx in (-1, 1): jaw.box((sx * 1.8, 19.6, -26.6), (0.8, 1.4, 0.8), claw)
    def paw(b, x, z):
        b.box((x, 1.2, z - 1), (7, 2.4, 8), furl)
        for k in range(4): b.box((x - 2.4 + k * 1.6, 0.6, z - 5.6), (0.8, 1.0, 2.2), claw)
    a = body.bone("leg_fl", (5.5, 18, -6)); a.box((5.6, 13, -6), (7, 12, 8), fur)
    b = a.bone("knee_fl", (5.6, 8, -6)); b.box((5.6, 5, -6), (6, 7, 6.5), fur); paw(b, 5.6, -6.5)
    a = body.bone("leg_bl", (5.5, 18, 14)); a.box((5.8, 13, 14), (7, 12, 9), fur)
    b = a.bone("knee_bl", (5.6, 8, 15)); b.box((5.6, 5, 15), (6, 7, 6.5), fur); paw(b, 5.6, 14.5)
    t = body.bone("tail1", (0, 24, 19), rot=(40, 0, 0)); t.box((0, 24, 20.5), (3, 3, 3), fur)
    m.mirror()
    legs = {"fl": ("leg_fl", "knee_fl"), "fr": ("leg_fr", "knee_fr"), "bl": ("leg_bl", "knee_bl"), "br": ("leg_br", "knee_br")}
    heavy_anims(m, legs, stride=18, knee=16, walk_len=1.2)
    stand = dict(body=[(0, Z0), (0.4, (62, 0, 0))], body__pos=[(0, Z0), (0.4, (0, 2, 6))],
                 head=[(0, Z0), (0.4, (-50, 0, 0))],
                 leg_fl=[(0, Z0), (0.4, (-40, 0, -14))], leg_fr=[(0, Z0), (0.4, (-40, 0, 14))],
                 knee_fl=[(0, Z0), (0.4, (-40, 0, 0))], knee_fr=[(0, Z0), (0.4, (-40, 0, 0))],
                 leg_bl=[(0, Z0), (0.4, (-62, 0, 0))], leg_br=[(0, Z0), (0.4, (-62, 0, 0))])
    m.anim("pose.stand", 0.4, "hold_on_last_frame", **stand)
    def seq(frames): return [(t, v) for t, v in frames]
    m.anim("attack.slam", 1.4, False,
           body=[(0, Z0), (0.45, (62, 0, 0)), (0.8, (62, 0, 0)), (0.95, (-6, 0, 0)), (1.4, Z0)],
           body__pos=[(0, Z0), (0.45, (0, 2, 6)), (0.8, (0, 3, 6)), (0.95, (0, -1, 0)), (1.4, Z0)],
           head=[(0, Z0), (0.45, (-50, 0, 0)), (0.95, (10, 0, 0)), (1.4, Z0)],
           jaw=[(0, Z0), (0.45, (35, 0, 0)), (0.95, (35, 0, 0)), (1.4, Z0)],
           leg_fl=[(0, Z0), (0.45, (-70, 0, -10)), (0.8, (-110, 0, -10)), (0.95, (30, 0, 0)), (1.4, Z0)],
           leg_fr=[(0, Z0), (0.45, (-70, 0, 10)), (0.8, (-110, 0, 10)), (0.95, (30, 0, 0)), (1.4, Z0)],
           leg_bl=[(0, Z0), (0.45, (-62, 0, 0)), (0.8, (-62, 0, 0)), (0.95, Z0)], leg_br=[(0, Z0), (0.45, (-62, 0, 0)), (0.8, (-62, 0, 0)), (0.95, Z0)])
    m.anim("attack.swipe", 1.0, False,
           body=[(0, Z0), (0.2, (18, 0, 0)), (0.6, (18, 0, 0)), (1.0, Z0)],
           leg_fr=[(0, Z0), (0.2, (80, 0, 30)), (0.35, (40, 0, -30)), (1.0, Z0)],
           leg_fl=[(0, Z0), (0.45, (80, 0, -30)), (0.6, (40, 0, 30)), (1.0, Z0)],
           head=[(0, Z0), (0.3, (-10, 14, 0)), (0.6, (-10, -14, 0)), (1.0, Z0)], jaw=[(0, Z0), (0.2, (30, 0, 0)), (0.7, (30, 0, 0)), (1.0, Z0)])
    m.anim("attack.roar", 1.6, False, body=[(0, Z0), (0.3, (8, 0, 0)), (1.3, (8, 0, 0)), (1.6, Z0)],
           head=[(0, Z0), (0.3, (14, 0, 0)), (0.7, (14, 10, 0)), (1.0, (14, -10, 0)), (1.3, (14, 0, 0)), (1.6, Z0)],
           jaw=[(0, Z0), (0.3, (44, 0, 0)), (1.3, (44, 0, 0)), (1.6, Z0)])
    m.anims["attack.swing"] = m.anims["attack.swipe"]
    return m

ALL.update({"hippo": hippo, "rhino": rhino, "grizzly": grizzly})


# ====================================================================== GORILLA (knuckle-walking silverback)
def gorilla():
    m = Model("gorilla", seed=43)
    fur = Fur((58, 54, 56), belly=(44, 40, 42), back=(48, 44, 46), strand=0.8, light=1.18, dark=0.8, tip=(30, 28, 30))
    silver = Fur((170, 168, 170), back=(136, 134, 138), strand=0.8, tip=(110, 108, 112))
    skin_ = Fur((78, 72, 72), belly=(66, 60, 60), strand=0.05, dark=0.92); dark = Paint((18, 16, 18), noise=0)
    body = m.bone("body", (0, 22, 4), rot=(22, 0, 0))                     # torso pitched up: knuckle-walking stance
    body.box((0, 22, 2), (15, 14, 16), fur)
    body.box((0, 26.5, -3), (20, 8, 9), fur)                               # massive shoulders
    body.box((0, 28.9, 4), (15.2, 1.2, 15.2), silver)                     # silver saddle, flush with the back
    body.box((0, 22, 11), (14, 12, 6), fur)
    body.box((0, 28.1, 12.5), (14.2, 0.6, 6.2), silver)
    for sx in (-1, 1): body.box((sx * 7.55, 26.5, 5), (0.4, 4, 13), silver)
    for sx in (-1, 1): body.box((sx * 3.2, 21, -5.6), (6, 6, 2), skin_)      # pectorals
    head = body.bone("head", (0, 29, -6), rot=(-26, 0, 0))
    head.box((0, 31, -9), (9, 10, 9), fur)
    head.box((0, 36.8, -7.2), (6, 4, 8), fur)                              # sagittal crest
    head.box((0, 39.2, -6.6), (3.6, 2, 6), fur)
    for sx in (-1, 1):
        head.box((sx * 5.2, 30.5, -8), (1.6, 6, 6), fur)                   # cheek fur
        body.box((sx * 9.5, 27.5, -2), (4, 7, 9), fur, rot=(0, 0, sx * 12))  # shaggy shoulders
    head.box((0, 31.5, -13.8), (8, 5.5, 1.6), Paint((76, 70, 70), noise=0.04, overlay=eyes((96, 52, 24), pupil=(8, 6, 6), y=3, gap=2, size=2, brow=(30, 28, 28))))
    head.box((0, 34.6, -13.9), (9, 1.6, 2.2), skin_)                       # brow ridge
    head.box((0, 28.4, -14.6), (7, 4.6, 3.4), skin_)                       # muzzle
    for sx in (-1, 1): head.box((sx * 1.3, 29.9, -16.35), (1.4, 1.2, 0.3), dark)   # flared nostrils
    jaw = head.bone("jaw", (0, 27, -11))
    jaw.box((0, 26, -13.4), (6, 2, 4), skin_)
    for sx in (-1, 1): head.box((sx * 4.8, 31, -9), (1, 2.4, 2), skin_)  # ears
    # long arms (knuckle walkers): shoulder -> elbow -> fist
    a = body.bone("leg_fl", (10, 26, -3), rot=(-22, 0, 0))
    a.box((11.6, 19.5, -3), (7.4, 14, 7.4), fur)
    b = a.bone("knee_fl", (11.6, 13, -3))
    b.box((11.6, 7.2, -3), (6.8, 12, 6.8), fur)
    b.box((11.6, 1.4, -3.8), (7.4, 3.4, 7.4), skin_)
    # short legs
    a = body.bone("leg_bl", (5, 16, 9), rot=(-22, 0, 0))
    a.box((5.5, 11.5, 10), (6, 9, 7), fur)
    b = a.bone("knee_bl", (5.5, 7, 10))
    b.box((5.5, 3.6, 10.5), (5.4, 7, 5.4), fur)
    b.box((5.5, 0.8, 9.2), (6, 1.8, 8), skin_)
    m.mirror()
    legs = {"fl": ("leg_fl", "knee_fl"), "fr": ("leg_fr", "knee_fr"), "bl": ("leg_bl", "knee_bl"), "br": ("leg_br", "knee_br")}
    heavy_anims(m, legs, stride=20, knee=12, walk_len=1.1, tail=())
    # chest beat: rear up, alternating fists on the chest
    tr = dict(body=[(0, Z0), (0.3, (45, 0, 0)), (1.4, (45, 0, 0)), (1.7, Z0)], body__pos=[(0, Z0), (0.3, (0, 3, 2)), (1.4, (0, 3, 2)), (1.7, Z0)],
              head=[(0, Z0), (0.3, (-40, 0, 0)), (1.4, (-30, 0, 0)), (1.7, Z0)], jaw=[(0, Z0), (0.3, (30, 0, 0)), (1.4, (30, 0, 0)), (1.7, Z0)])
    beat_l = [(0, Z0)] + [(0.3 + 0.2 * i, ((-80 if i % 2 == 0 else -40), 0, 20)) for i in range(6)] + [(1.7, Z0)]
    beat_r = [(0, Z0)] + [(0.3 + 0.2 * i, ((-40 if i % 2 == 0 else -80), 0, -20)) for i in range(6)] + [(1.7, Z0)]
    tr.update(leg_fl=beat_l, leg_fr=beat_r, knee_fl=[(0, Z0), (0.3, (-100, 0, 0)), (1.4, (-100, 0, 0)), (1.7, Z0)],
              knee_fr=[(0, Z0), (0.3, (-100, 0, 0)), (1.4, (-100, 0, 0)), (1.7, Z0)])
    m.anim("pose.beat", 1.7, False, **tr)
    m.anims["attack.beat"] = m.anims["pose.beat"]
    # ground pound: both fists high, then smash
    m.anim("attack.pound", 1.2, False,
           body=[(0, Z0), (0.45, (40, 0, 0)), (0.65, (-10, 0, 0)), (1.2, Z0)],
           head=[(0, Z0), (0.45, (-35, 0, 0)), (0.65, (5, 0, 0)), (1.2, Z0)], jaw=[(0, Z0), (0.45, (30, 0, 0)), (0.8, (30, 0, 0)), (1.2, Z0)],
           leg_fl=[(0, Z0), (0.45, (-150, 0, 10)), (0.65, (20, 0, 0)), (1.2, Z0)], leg_fr=[(0, Z0), (0.45, (-150, 0, -10)), (0.65, (20, 0, 0)), (1.2, Z0)])
    # grab & throw: sweep up with the right arm
    m.anim("attack.throw", 1.1, False,
           body=[(0, Z0), (0.3, (-10, 20, 0)), (0.6, (20, -30, 0)), (1.1, Z0)],
           leg_fr=[(0, Z0), (0.3, (40, 0, -20)), (0.6, (-150, 0, 20)), (1.1, Z0)],
           knee_fr=[(0, Z0), (0.3, (-30, 0, 0)), (0.6, (0, 0, 0)), (1.1, Z0)],
           head=[(0, Z0), (0.6, (-15, 20, 0)), (1.1, Z0)], jaw=[(0, Z0), (0.3, (30, 0, 0)), (0.8, (30, 0, 0)), (1.1, Z0)])
    m.anims["attack.swing"] = m.anims["attack.throw"]
    return m

# ====================================================================== KING COBRA
def cobra():
    m = Model("cobra", seed=47)
    scale = Fur((78, 74, 40), belly=(214, 204, 150), back=(56, 54, 30), strand=0.05, dark=0.95, light=1.04,
                pattern=stripes((196, 186, 120), every=7, width=1, wobble=0, faces=("east", "west", "up"), axis="h"))
    head_p = Fur((70, 66, 36), belly=(220, 210, 160), back=(50, 48, 26), strand=0.05)
    NSEG = 12
    prev = m.bone("body", (0, 2.6, -2))
    segs = []
    z = -2
    for i in range(NSEG):
        w = 5.6 - 4.0 * max(0, (i - 3)) / (NSEG - 4) if i > 3 else 5.6
        L = 4.6
        b = prev.bone(f"seg{i}", (0, 2.6, z), rot=(0, 34 * math.sin(i * 0.95 + 0.6), 0)) if i > 0 else prev
        b.box((0, 2.6, z + L / 2), (w, w * 0.8, L + 0.6), scale)
        segs.append(b.name); prev = b; z += L
    head = m.by["body"].bone("neck", (0, 2.6, -2))
    head.box((0, 2.8, -8), (5.4, 4.4, 12), scale)                          # long neck: rears up for the hood
    hd = head.bone("head", (0, 2.8, -14))
    hd.box((0, 3.0, -17.2), (6.2, 3.6, 6.4), head_p)
    hd.box((0, 4.9, -16.8), (4.6, 0.6, 4.6), Fur((60, 56, 30), strand=0.05))
    for sx in (-1, 1):
        hd.box((sx * 2.65, 3.4, -18.4), (0.3, 1.2, 1.4), Paint((240, 196, 40), noise=0))
        hd.box((sx * 2.75, 3.4, -18.4), (0.2, 1.2, 0.5), Paint((10, 6, 4), noise=0))
    jaw = hd.bone("jaw", (0, 1.4, -15))
    jaw.box((0, 1.2, -17.4), (4.4, 1, 5), Fur((214, 204, 150), strand=0.05))
    jaw.box((0, 1.0, -20.6), (0.4, 0.3, 2.2), Paint((180, 30, 40), noise=0))            # forked tongue
    for sx in (-1, 1):
        hd.box((sx * 1.4, 1.9, -19.4), (0.4, 1.2, 0.4), Paint((240, 238, 230), noise=0))  # fangs
        hood = head.bone(f"hood_{'l' if sx > 0 else 'r'}", (sx * 2, 2.6, -11))
        hood.box((sx * 4.4, 3.4, -9.5), (5.4, 0.9, 11), Fur((84, 78, 44), belly=(214, 204, 150), strand=0.05,
                 pattern=stripes((30, 26, 16), every=3, width=1, wobble=0, faces=("up", "down"), axis="v")))
    # slither: travelling yaw wave down the body
    n = 12
    T = 1.2
    tr = {s: cyc(T, n, lambda p, i=i: (0, 18 * math.sin(2 * math.pi * (p - i * 0.11)), 0)) for i, s in enumerate(["body"] + segs[1:])}
    tr["neck"] = cyc(T, n, lambda p: (0, -10 * math.sin(2 * math.pi * p), 0))
    m.anim("move.walk", T, True, **tr)
    m.anim("move.run", 0.7, True, **{k: [(t * 0.7 / T, v) for t, v in fr] for k, fr in tr.items()})
    tr = {s: cyc(4.0, 8, lambda p, i=i: (0, 6 * math.sin(2 * math.pi * (p - i * 0.08)), 0)) for i, s in enumerate(["body"] + segs[1:])}
    tr["jaw"] = [(0, Z0), (1.0, (20, 0, 0)), (1.15, Z0), (2.6, Z0), (2.75, (20, 0, 0)), (2.9, Z0), (4.0, Z0)]
    m.anim("misc.idle", 4.0, True, **tr)
    # hood up: neck + first segments stand up, hood plates flare, sway
    rise = {"neck": [(0, Z0), (0.35, (78, 0, 0))], "head": [(0, Z0), (0.35, (-74, 0, 0))],

            "hood_l": [(0, Z0), (0.35, (0, 0, 0))], "hood_r": [(0, Z0), (0.35, (0, 0, 0))],
            "hood_l__scale": [(0, (0.25, 1, 0.6)), (0.35, (1.2, 1, 1.05))], "hood_r__scale": [(0, (0.25, 1, 0.6)), (0.35, (1.2, 1, 1.05))]}
    m.anim("pose.hood", 0.35, "hold_on_last_frame", **rise)
    m.anim("attack.strike", 0.6, False, neck=[(0, Z0), (0.2, (60, 0, 0)), (0.32, (-10, 0, 0)), (0.6, Z0)],
           neck__pos=[(0, Z0), (0.2, (0, 0, 3)), (0.32, (0, 0, -6)), (0.6, Z0)],
           head=[(0, Z0), (0.2, (-40, 0, 0)), (0.32, (10, 0, 0)), (0.6, Z0)], jaw=[(0, Z0), (0.2, (55, 0, 0)), (0.32, (55, 0, 0)), (0.4, Z0)])
    m.anim("attack.spit", 0.9, False, neck=[(0, Z0), (0.35, (75, 0, 0)), (0.5, (55, 0, 0)), (0.9, Z0)],
           head=[(0, Z0), (0.35, (-60, 0, 0)), (0.5, (-40, 0, 0)), (0.9, Z0)], jaw=[(0, Z0), (0.4, (40, 0, 0)), (0.6, (40, 0, 0)), (0.9, Z0)],
           hood_l__scale=[(0, (0.25, 1, 0.6)), (0.3, (1.25, 1, 1.05)), (0.9, (0.25, 1, 0.6))], hood_r__scale=[(0, (0.25, 1, 0.6)), (0.3, (1.25, 1, 1.05)), (0.9, (0.25, 1, 0.6))])
    m.anim("misc.die", 1.0, "hold_on_last_frame", body=[(0, Z0), (1.0, (0, 0, 170))])
    m.anims["attack.swing"] = m.anims["attack.strike"]
    # hood folded flat at rest
    for an in ("misc.idle", "move.walk", "move.run"):
        m.anims[an]["bones"]["hood_l"] = {"scale": [(0, (0.25, 1, 0.6))]}
        m.anims[an]["bones"]["hood_r"] = {"scale": [(0, (0.25, 1, 0.6))]}
    return m

# ====================================================================== GIANT SCORPION
def scorpion():
    m = Model("scorpion", seed=53)
    chit = Fur((176, 120, 58), belly=(204, 160, 96), back=(120, 76, 34), strand=0.06, dark=0.9, light=1.06)
    dark_c = Fur((80, 52, 26), back=(56, 36, 18), strand=0.05)
    sting_p = Paint((40, 20, 14), noise=0.04); venom = Paint((210, 40, 40), noise=0.05)
    body = m.bone("body", (0, 6, 0))
    body.box((0, 6, -4), (12, 5, 12), chit)                               # carapace
    body.box((0, 8.7, -4), (8, 1, 9), dark_c)
    for sx in (-1, 1):
        body.box((sx * 1.4, 8.9, -9), (1, 1, 1), Paint((10, 8, 6), noise=0))   # eyes
    for i in range(4):                                                     # abdomen plates
        body.box((0, 6 - i * 0.2, 4 + i * 4.2), (11 - i * 0.6, 4.6 - i * 0.2, 4.4), chit if i % 2 == 0 else dark_c)
    # 4 legs per side, 2 bones each
    for i in range(4):
        z = -6 + i * 3.6
        a = body.bone(f"leg{i}_l", (5.5, 6.5, z), rot=(0, -30 + i * 20, 32))
        a.box((11.0, 6.5, z), (11, 2.2, 2.2), chit)                     # femur: up and out
        b = a.bone(f"foot{i}_l", (16.2, 6.5, z), rot=(0, 0, -16))
        b.box((16.2, 0.5, z), (1.9, 12, 1.9), dark_c)                   # tibia: down and out to the ground
    # pincers: arm -> forearm -> claw (fixed + moving finger)
    a = body.bone("arm_l", (4.5, 6.5, -9), rot=(0, 30, 10))
    a.box((6.5, 6.5, -13), (2.6, 2.4, 8), chit)
    f = a.bone("fore_l", (6.5, 6.5, -17), rot=(0, -50, 0))
    f.box((6.5, 6.5, -20), (2.6, 2.4, 6), chit)
    c = f.bone("claw_l", (6.5, 6.5, -23))
    c.box((6.5, 6.5, -26.5), (6.6, 5.0, 8), chit)                          # big claw palm
    c.box((8.3, 6.5, -32.5), (2.6, 3.4, 5.4), dark_c)                        # fixed finger
    mv = c.bone("pinch_l", (4.8, 6.5, -30))
    mv.box((4.8, 6.5, -33), (2.2, 3.0, 6.0), dark_c)
    # tail: 6 segments arching over the back, stinger
    prev = body; y, z = 6.5, 20.5
    names = []
    for i in range(6):
        t = prev.bone(f"tail{i + 1}", (0, y, z), rot=((-38 if i == 0 else -26), 0, 0))
        t.box((0, y, z + 2.2), (3.6 - i * 0.25, 3.2 - i * 0.2, 4.6), chit if i % 2 == 0 else dark_c)
        names.append(t.name); prev = t; z += 4.4
    prev.box((0, y, z + 1.6), (3.2, 3.2, 3.4), sting_p)
    prev.box((0, y - 1.4, z + 4), (0.9, 0.9, 3), venom, rot=(30, 0, 0), glow=True)
    m.mirror()
    n = 8; T = 0.9
    tr = {}
    for i in range(4):
        for side, ph in (("l", 0.0), ("r", 0.5)):
            p0 = ph + (0.5 if i % 2 else 0)
            tr[f"leg{i}_{side}"] = cyc(T, n, lambda p, p0=p0, side=side: (0, (1 if side == "l" else -1) * 16 * math.sin(2 * math.pi * (p + p0)), 0))
            tr[f"foot{i}_{side}"] = cyc(T, n, lambda p, p0=p0, side=side: (0, 0, (1 if side == "l" else -1) * 10 * max(0, math.sin(2 * math.pi * (p + p0 + 0.25)))))
    for i, tb in enumerate(names): tr[tb] = cyc(T, n, lambda p, i=i: (2 * math.sin(2 * math.pi * (p - i * 0.1)), 0, 0))
    tr["body__pos"] = cyc(T, n, lambda p: (0, 0.3 * math.sin(4 * math.pi * p), 0))
    m.anim("move.walk", T, True, **tr)
    m.anim("move.run", 0.55, True, **{k: [(t * 0.55 / T, v) for t, v in fr] for k, fr in tr.items()})
    tr = {"pinch_l": [(0, Z0), (0.4, (0, 30, 0)), (0.6, Z0), (2.0, Z0), (2.3, (0, 30, 0)), (2.5, Z0), (4, Z0)],
          "pinch_r": [(0, Z0), (1.2, Z0), (1.5, (0, -30, 0)), (1.7, Z0), (4, Z0)]}
    for i, tb in enumerate(names): tr[tb] = cyc(4.0, n, lambda p, i=i: (3 * math.sin(2 * math.pi * (p - i * 0.08)), 4 * math.sin(2 * math.pi * p), 0))
    m.anim("misc.idle", 4.0, True, **tr)
    m.anim("attack.pinch", 0.8, False,
           arm_l=[(0, Z0), (0.25, (0, -20, 0)), (0.4, (0, 10, 0)), (0.8, Z0)], arm_r=[(0, Z0), (0.25, (0, 20, 0)), (0.4, (0, -10, 0)), (0.8, Z0)],
           fore_l=[(0, Z0), (0.25, (0, -20, 0)), (0.4, (0, 30, 0)), (0.8, Z0)], fore_r=[(0, Z0), (0.25, (0, 20, 0)), (0.4, (0, -30, 0)), (0.8, Z0)],
           pinch_l=[(0, Z0), (0.25, (0, 40, 0)), (0.4, Z0)], pinch_r=[(0, Z0), (0.25, (0, -40, 0)), (0.4, Z0)])
    tr = {names[0]: [(0, Z0), (0.35, (-14, 0, 0)), (0.5, (30, 0, 0)), (0.9, Z0)]}
    for tb in names[1:]: tr[tb] = [(0, Z0), (0.35, (-10, 0, 0)), (0.5, (22, 0, 0)), (0.9, Z0)]
    tr["body"] = [(0, Z0), (0.35, (4, 0, 0)), (0.5, (-6, 0, 0)), (0.9, Z0)]
    m.anim("attack.sting", 0.9, False, **tr)
    m.anim("misc.die", 1.0, "hold_on_last_frame", body=[(0, Z0), (1.0, (0, 0, 180))], body__pos=[(0, Z0), (1.0, (0, 6, 0))])
    m.anims["attack.swing"] = m.anims["attack.pinch"]
    return m

# ====================================================================== CROCODILE
def crocodile():
    m = Model("crocodile", seed=59)
    sk = Fur((72, 84, 48), belly=(196, 186, 136), back=(52, 62, 34), strand=0.06, dark=0.9, light=1.05,
             pattern=spots((40, 48, 26), r=2))
    scute = Paint((44, 52, 30), noise=0.06); tooth = Paint((236, 232, 214), noise=0.02); belly_p = Fur((196, 186, 136), strand=0.05)
    body = m.bone("body", (0, 5, 0))
    body.box((0, 5, 0), (14, 7, 26), sk)
    for i in range(6):
        for sx in (-1, 0, 1):
            body.box((sx * 3.4, 8.9, -10 + i * 4.2), (1.8, 1.2, 2.4), scute)          # back scutes
    neck = body.bone("neck", (0, 5.5, -13))
    neck.box((0, 5.4, -15), (11, 6, 5), sk)
    head = neck.bone("head", (0, 6, -17))
    head.box((0, 6.4, -21), (9, 4.6, 8), sk)
    head.box((0, 6.2, -31), (6.4, 3.2, 13), sk)                                       # long upper snout
    head.box((0, 6.0, -38.2), (7.2, 3.0, 2.6), sk)
    for sx in (-1, 1):
        head.box((sx * 3.2, 9.1, -21.5), (2.4, 1.6, 2.6), sk)                          # eye bumps
        head.box((sx * 3.2, 9.95, -21.8), (1.2, 0.4, 1.0), Paint((230, 200, 40), noise=0), glow=True)
        for k in range(6): head.box((sx * 3.0, 4.2, -26 - k * 2.2), (0.5, 1.2, 0.5), tooth)
        head.box((sx * 1.6, 7.9, -39), (0.8, 0.4, 0.8), Paint((30, 30, 20), noise=0))   # nostrils
    jaw = head.bone("jaw", (0, 4.6, -19))
    jaw.box((0, 3.8, -29), (6.6, 1.8, 20), belly_p)
    for sx in (-1, 1):
        for k in range(6): jaw.box((sx * 2.8, 5.0, -24 - k * 2.4), (0.5, 1.0, 0.5), tooth)
    # sprawled legs
    a = body.bone("leg_fl", (7, 4.5, -8), rot=(0, 0, 50))
    a.box((9, 4.5, -8), (5, 2.8, 3), sk)
    b = a.bone("knee_fl", (11.4, 4.5, -8), rot=(0, 0, -95))
    b.box((11.4, 2.5, -8), (2.6, 4.4, 2.6), sk)
    b.box((11.6, 0.6, -9), (3.6, 1.2, 4), sk)
    a = body.bone("leg_bl", (7, 4.5, 9), rot=(0, 0, 50))
    a.box((9.4, 4.5, 9), (5.6, 3.4, 3.6), sk)
    b = a.bone("knee_bl", (12, 4.5, 9), rot=(0, 0, -95))
    b.box((12, 2.5, 9), (3, 4.4, 3), sk)
    b.box((12.2, 0.6, 10), (4, 1.2, 4.6), sk)
    prev = body; z = 13
    tails = []
    for i in range(6):
        t = prev.bone(f"tail{i + 1}", (0, 5, z))
        w = 10 - i * 1.5
        t.box((0, 5 - i * 0.2, z + 3.5), (w, 5.6 - i * 0.6, 7), sk)
        t.box((0, 8.2 - i * 0.5, z + 3.5), (1.4, 1.6, 6), scute)
        tails.append(t.name); prev = t; z += 7
    m.mirror()
    n = 8; T = 1.4
    tr = {}
    for k, (up, lo), ph in (("fl", ("leg_fl", "knee_fl"), 0), ("br", ("leg_br", "knee_br"), 0), ("fr", ("leg_fr", "knee_fr"), 0.5), ("bl", ("leg_bl", "knee_bl"), 0.5)):
        sgn = 1 if k[1] == "l" else -1
        tr[up] = cyc(T, n, lambda p, ph=ph, sgn=sgn: (0, sgn * 30 * math.sin(2 * math.pi * (p + ph)), sgn * 12 * max(0, math.sin(2 * math.pi * (p + ph + 0.25)))))
    tr["body"] = cyc(T, n, lambda p: (0, 8 * math.sin(2 * math.pi * p), 0))
    tr["neck"] = cyc(T, n, lambda p: (0, -6 * math.sin(2 * math.pi * p), 0))
    for i, tb in enumerate(tails): tr[tb] = cyc(T, n, lambda p, i=i: (0, -10 * math.sin(2 * math.pi * (p - 0.12 * (i + 1))), 0))
    m.anim("move.walk", T, True, **tr)
    # run = swim: legs tucked, big tail sweeps
    tr = {up: [(0, (0, (30 if up.endswith("l") else -30), 0))] for up in ("leg_fl", "leg_bl", "leg_fr", "leg_br")}
    for i, tb in enumerate(tails): tr[tb] = cyc(0.9, n, lambda p, i=i: (0, 22 * math.sin(2 * math.pi * (p - 0.13 * (i + 1))), 0))
    tr["body"] = cyc(0.9, n, lambda p: (0, 6 * math.sin(2 * math.pi * p), 0))
    m.anim("move.run", 0.9, True, **tr)
    tr = {tb: cyc(5.0, n, lambda p, i=i: (0, 6 * math.sin(2 * math.pi * (p - 0.1 * i)), 0)) for i, tb in enumerate(tails)}
    tr["jaw"] = [(0, Z0), (2.0, Z0), (2.4, (30, 0, 0)), (3.6, (30, 0, 0)), (4.0, Z0), (5.0, Z0)]      # basking gape
    m.anim("misc.idle", 5.0, True, **tr)
    m.anim("pose.lurk", 0.4, "hold_on_last_frame", body__pos=[(0, Z0), (0.4, (0, -3.5, 0))],
           **{up: [(0, Z0), (0.4, (0, (40 if up.endswith("l") else -40), 0))] for up in ("leg_fl", "leg_bl", "leg_fr", "leg_br")})
    m.anim("attack.lunge", 0.7, False, body__pos=[(0, Z0), (0.2, (0, 1, 2)), (0.35, (0, 1, -5)), (0.7, Z0)],
           head=[(0, Z0), (0.2, (12, 0, 0)), (0.35, (-4, 0, 0)), (0.7, Z0)], jaw=[(0, Z0), (0.2, (55, 0, 0)), (0.33, (55, 0, 0)), (0.42, Z0)])
    tr = {"body": [(i * 0.25, (0, 0, 180 * i)) for i in range(9)], "jaw": [(0, Z0), (0.1, (10, 0, 0)), (2.0, (10, 0, 0))]}
    for i, tb in enumerate(tails): tr[tb] = [(0, Z0), (0.3, (0, 25, 0)), (2.0, (0, 25, 0))]
    m.anim("attack.roll", 2.0, False, **tr)
    m.anim("misc.die", 1.0, "hold_on_last_frame", body=[(0, Z0), (1.0, (0, 0, 180))], body__pos=[(0, Z0), (1.0, (0, 8, 0))])
    m.anims["attack.swing"] = m.anims["attack.lunge"]
    return m

ALL.update({"gorilla": gorilla, "cobra": cobra, "scorpion": scorpion, "crocodile": crocodile})

if __name__ == "__main__":
    out = sys.argv[1]
    for n in (sys.argv[2:] or list(ALL)):
        m = ALL[n](); m.export(out, tex_w=512, density=2)
        print(n, len(m.bones), "bones", sum(len(b.cubes) for b in m.bones), "cubes")
