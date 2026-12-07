"""Beast SMP creatures v2 (detailed). Front = -Z, +x = creature's left, units = model pixels (16 = 1 block).
Textures at 2 texels per pixel, painted fur with strands, gradients and occlusion."""
import math, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from beastkit import Model, Paint, Fur, eyes, nose, both, stripes, spots, cat_face, muzzle_face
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
    neck = body.bone("neck", S(0, 21, -12), rot=(16, 0, 0))
    neck.box(S(0, 22, -15.5), S(9, 10, 8), fur_plain)
    if mane:
        neck.box(S(0, 23.5, -14), S(15, 15, 9), mp)                                 # back mane over neck and shoulders
        neck.box(S(0, 26, -9), S(12, 9, 6), mp, rot=(-12, 0, 0))
    head = neck.bone("head", S(0, 25, -19), rot=(-16, 0, 0))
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

ALL = {"lion": lion}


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

if __name__ == "__main__":
    out = sys.argv[1]
    for n in (sys.argv[2:] or list(ALL)):
        m = ALL[n](); m.export(out, tex_w=512, density=2)
        print(n, len(m.bones), "bones", sum(len(b.cubes) for b in m.bones), "cubes")
