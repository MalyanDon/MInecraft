"""Beast SMP creature designs (v2), authored with beastkit. Front = -Z, +x = creature's left, pixels."""
import math, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from beastkit import Model, Paint, eyes, nose, both, stripes, spots, cyc

S = math.sin; PI2 = 2 * math.pi

# ------------------------------------------------------------------ shared quadruped animation set
def quad_anims(m, legs, head="head", tail=("tail1", "tail2", "tail3"), body="body", jaw="jaw", walk_len=1.0, run_len=0.55,
               stride=24, knee=18, crouch_drop=4.0, mane=None):
    """legs: dict fl/fr/bl/br -> (upper bone, lower bone). Model-space rotations: +x swings a leg forward."""
    n = 8
    def leg_tracks(T, amp, kamp, phases, extra=None):
        tr = {}
        for k, (up, lo) in legs.items():
            ph = phases[k]
            tr[up] = cyc(T, n, lambda p, ph=ph: (amp * S(PI2 * (p + ph)), 0, 0))
            # knee folds on the back swing (lift), straight on the push
            tr[lo] = cyc(T, n, lambda p, ph=ph: (-kamp * max(0.0, S(PI2 * (p + ph + 0.25))) if k[0] == "f" else kamp * max(0.0, S(PI2 * (p + ph + 0.25))), 0, 0))
        return tr
    walk_ph = {"fl": 0.0, "br": 0.0, "fr": 0.5, "bl": 0.5}
    tr = leg_tracks(walk_len, stride, knee, walk_ph)
    tr[body + "__pos"] = cyc(walk_len, n, lambda p: (0, 0.35 * S(PI2 * p * 2), 0))
    tr[body] = cyc(walk_len, n, lambda p: (0, 2.5 * S(PI2 * p), 1.2 * S(PI2 * p)))
    tr[head] = cyc(walk_len, n, lambda p: (2.5 * S(PI2 * p * 2 + 0.6), -2 * S(PI2 * p), 0))
    for i, tb in enumerate(tail):
        tr[tb] = cyc(walk_len, n, lambda p, i=i: (3 * S(PI2 * (p * 2 - i * 0.15)), 9 * S(PI2 * (p - i * 0.12)), 0))
    m.anim("move.walk", walk_len, True, **tr)
    run_ph = {"fl": 0.0, "fr": 0.08, "bl": 0.5, "br": 0.58}   # bounding gallop
    tr = leg_tracks(run_len, stride * 1.6, knee * 1.7, run_ph)
    tr[body] = cyc(run_len, n, lambda p: (6 * S(PI2 * p), 0, 0))
    tr[body + "__pos"] = cyc(run_len, n, lambda p: (0, 1.2 * S(PI2 * p + 1.2), 0))
    tr[head] = cyc(run_len, n, lambda p: (-5 * S(PI2 * p), 0, 0))
    for i, tb in enumerate(tail):
        tr[tb] = cyc(run_len, n, lambda p, i=i: (-12 + 8 * S(PI2 * (p - i * 0.15)), 4 * S(PI2 * (p - i * 0.1)), 0))
    m.anim("move.run", run_len, True, **tr)
    # idle: breathing, tail flick, slow head look, ear twitch
    tr = {body: cyc(4.0, n, lambda p: (0.8 * S(PI2 * p), 0, 0)), body + "__pos": cyc(4.0, n, lambda p: (0, 0.3 * S(PI2 * p), 0)),
          head: [(0, (0, 0, 0)), (1.2, (2, 14, 2)), (2.0, (2, 14, 2)), (2.8, (-2, -10, -1)), (3.5, (-2, -10, -1)), (4.0, (0, 0, 0))]}
    for i, tb in enumerate(tail):
        tr[tb] = cyc(4.0, n, lambda p, i=i: (4 * S(PI2 * (p - i * 0.1)), 14 * S(PI2 * (p * 2 - i * 0.18)), 0))
    m.anim("misc.idle", 4.0, True, **tr)
    # stalk: low body, bent legs, head level and forward (held while the datapack/AI says so)
    tr = {body + "__pos": [(0, (0, 0, 0)), (0.3, (0, -crouch_drop, 0))], head: [(0, (0, 0, 0)), (0.3, (-6, 0, 0))],
          head + "__pos": [(0, (0, 0, 0)), (0.3, (0, -1, -1))]}
    for k, (up, lo) in legs.items():
        tr[up] = [(0, (0, 0, 0)), (0.3, (-28 if k[0] == "f" else 30, 0, 0))]
        tr[lo] = [(0, (0, 0, 0)), (0.3, (40 if k[0] == "f" else -42, 0, 0))]
    for tb in tail: tr[tb] = [(0, (0, 0, 0)), (0.3, (-18, 0, 0))]
    m.anim("pose.crouch", 0.3, "hold_on_last_frame", **tr)
    # death: rolls onto its side
    tr = {body: [(0, (0, 0, 0)), (0.6, (0, 0, 80)), (1.0, (0, 0, 90))], body + "__pos": [(0, (0, 0, 0)), (1.0, (0, -8, 0))],
          head: [(0, (0, 0, 0)), (1.0, (-20, 0, 10))], jaw: [(0, (0, 0, 0)), (1.0, (18, 0, 0))]}
    for k, (up, lo) in legs.items(): tr[up] = [(0, (0, 0, 0)), (1.0, (20 if k[0] == "f" else -20, 0, 0))]
    m.anim("misc.die", 1.0, "hold_on_last_frame", **tr)

# ------------------------------------------------------------------ big cat body (lion / lioness / tiger)
def big_cat(name, fur, mane_paint=None, scale=1.0, head_overlay=None, seed=3, stripes_fn=None):
    m = Model(name, seed=seed)
    k = scale
    body_paint = fur if stripes_fn is None else Paint(fur.base, fur.belly, fur.back, fur.noise, fur.speck, pattern=stripes_fn)
    body = m.bone("body", (0, 17 * k, 0))
    body.cube((-6 * k, 11 * k, -12 * k), (12 * k, 12 * k, 13 * k), body_paint)            # chest
    body.cube((-5.5 * k, 11.5 * k, 0), (11 * k, 11 * k, 12 * k), body_paint)              # hips/belly
    if mane_paint: body.cube((-5 * k, 9 * k, -13 * k), (10 * k, 5 * k, 8 * k), mane_paint)   # chest mane tuft
    neck = body.bone("neck", (0, 20 * k, -11 * k))
    neck.cube((-4 * k, 17 * k, -15 * k), (8 * k, 8 * k, 6 * k), fur)
    head = neck.bone("head", (0, 21 * k, -14 * k))
    hp = Paint(fur.base, fur.belly, fur.back, fur.noise, fur.speck, overlay=head_overlay or eyes((222, 172, 52), size=2, gap=2, brow=(70, 46, 30)))
    head.cube((-4.5 * k, 18 * k, -22 * k), (9 * k, 8 * k, 8 * k), hp)
    muzzle_p = Paint(fur.belly, fur.belly, fur.base, 0.05, overlay=nose((58, 36, 32), 3, 2))
    head.cube((-3 * k, 18 * k, -25 * k), (6 * k, 4 * k, 3 * k), muzzle_p)
    head.cube((-1 * k, 21.5 * k, -25.5 * k), (2 * k, 1 * k, 1 * k), Paint((58, 36, 32), noise=0.02))   # nose pad
    for sx in (-1, 1):
        head.cube(((sx * 3 - 1) * k, 25.5 * k, -17 * k), (2 * k, 2 * k, 1 * k), Paint(fur.back or fur.base, noise=0.05))   # ears
    jaw = head.bone("jaw", (0, 18.5 * k, -19 * k))
    jaw.cube((-2.5 * k, 16.5 * k, -24.5 * k), (5 * k, 2 * k, 5 * k), Paint(fur.belly, noise=0.05))
    jaw.cube((-2 * k, 18 * k, -24.5 * k), (1 * k, 1 * k, 1 * k), Paint((236, 232, 214), noise=0.02))     # fangs
    jaw.cube((1 * k, 18 * k, -24.5 * k), (1 * k, 1 * k, 1 * k), Paint((236, 232, 214), noise=0.02))
    if mane_paint:
        mane = head.bone("mane", (0, 22 * k, -16 * k))
        mane.cube((-8 * k, 13 * k, -18 * k), (16 * k, 17 * k, 7 * k), mane_paint)
        mane.cube((-6 * k, 15 * k, -11 * k), (12 * k, 13 * k, 4 * k), mane_paint)
    # legs: shoulder/hip -> elbow/hock -> paw
    paw = Paint(fur.belly or fur.base, noise=0.06)
    fl = body.bone("leg_fl", (3.5 * k, 18 * k, -7 * k))
    fl.cube((1.5 * k, 9 * k, -9 * k), (4 * k, 10 * k, 4 * k), fur)
    flk = fl.bone("knee_fl", (3.5 * k, 9 * k, -7 * k))
    flk.cube((1.75 * k, 2 * k, -8.75 * k), (3.5 * k, 7 * k, 3.5 * k), fur)
    flk.cube((1.5 * k, 0, -10 * k), (4 * k, 2 * k, 5 * k), paw)
    bl = body.bone("leg_bl", (3.5 * k, 18 * k, 8 * k))
    bl.cube((1 * k, 9 * k, 5 * k), (5 * k, 10 * k, 6 * k), fur)
    blk = bl.bone("knee_bl", (3.5 * k, 9.5 * k, 9 * k))
    blk.cube((2 * k, 2 * k, 7.5 * k), (3 * k, 8 * k, 3 * k), fur)
    blk.cube((1.5 * k, 0, 6 * k), (4 * k, 2 * k, 5 * k), paw)
    # tail
    t1 = body.bone("tail1", (0, 21 * k, 11.5 * k), rot=(48, 0, 0))
    t1.cube((-1 * k, 20 * k, 11.5 * k), (2 * k, 2 * k, 8 * k), fur)
    t2 = t1.bone("tail2", (0, 21 * k, 19.5 * k), rot=(-20, 0, 0))
    t2.cube((-1 * k, 20 * k, 19.5 * k), (2 * k, 2 * k, 7 * k), fur)
    t3 = t2.bone("tail3", (0, 21 * k, 26.5 * k), rot=(-12, 0, 0))
    t3.cube((-1.5 * k, 19.5 * k, 26.5 * k), (3 * k, 3 * k, 4 * k), mane_paint or Paint(fur.back or fur.base, noise=0.08))
    m.mirror()
    legs = {"fl": ("leg_fl", "knee_fl"), "fr": ("leg_fr", "knee_fr"), "bl": ("leg_bl", "knee_bl"), "br": ("leg_br", "knee_br")}
    quad_anims(m, legs)
    cat_attacks(m, k, bool(mane_paint))
    return m

def cat_attacks(m, k, maned):
    z = (0, 0, 0)
    # pounce: crouch, spring (front legs reach forward, back legs kick back), land
    m.anim("attack.pounce", 1.1, False,
           body=[(0, z), (0.3, (-8, 0, 0)), (0.45, (16, 0, 0)), (0.8, (-6, 0, 0)), (1.1, z)],
           body__pos=[(0, z), (0.3, (0, -4, 2)), (0.45, (0, 3, -2)), (0.8, (0, 1, 0)), (1.1, z)],
           leg_fl=[(0, z), (0.3, (-25, 0, 0)), (0.45, (70, 0, 0)), (0.8, (40, 0, 0)), (1.1, z)],
           leg_fr=[(0, z), (0.3, (-25, 0, 0)), (0.45, (70, 0, 0)), (0.8, (40, 0, 0)), (1.1, z)],
           knee_fl=[(0, z), (0.3, (40, 0, 0)), (0.45, (-10, 0, 0)), (1.1, z)], knee_fr=[(0, z), (0.3, (40, 0, 0)), (0.45, (-10, 0, 0)), (1.1, z)],
           leg_bl=[(0, z), (0.3, (30, 0, 0)), (0.45, (-55, 0, 0)), (0.8, (-20, 0, 0)), (1.1, z)],
           leg_br=[(0, z), (0.3, (30, 0, 0)), (0.45, (-55, 0, 0)), (0.8, (-20, 0, 0)), (1.1, z)],
           head=[(0, z), (0.3, (-6, 0, 0)), (0.45, (-12, 0, 0)), (1.1, z)],
           jaw=[(0, z), (0.4, (35, 0, 0)), (0.75, (35, 0, 0)), (0.85, (0, 0, 0)), (1.1, z)])
    # swipe: rear up on the hind legs, big right-paw slash across
    m.anim("attack.swipe", 0.8, False,
           body=[(0, z), (0.25, (24, 0, 0)), (0.45, (18, -10, 0)), (0.8, z)],
           leg_fr=[(0, z), (0.25, (95, 0, -25)), (0.42, (40, 0, 30)), (0.8, z)],
           knee_fr=[(0, z), (0.25, (-30, 0, 0)), (0.42, (0, 0, 0)), (0.8, z)],
           leg_fl=[(0, z), (0.25, (40, 0, 0)), (0.8, z)],
           leg_bl=[(0, z), (0.25, (28, 0, 0)), (0.8, z)], leg_br=[(0, z), (0.25, (28, 0, 0)), (0.8, z)],
           head=[(0, z), (0.25, (-14, 0, 0)), (0.42, (-8, -12, 0)), (0.8, z)],
           jaw=[(0, z), (0.25, (30, 0, 0)), (0.5, (30, 0, 0)), (0.8, z)])
    # bite: neck lunge, jaw snap
    m.anim("attack.bite", 0.6, False,
           neck=[(0, z), (0.2, (12, 0, 0)), (0.32, (-14, 0, 0)), (0.6, z)],
           neck__pos=[(0, z), (0.2, (0, 0, 1)), (0.32, (0, -1, -3)), (0.6, z)],
           jaw=[(0, z), (0.2, (38, 0, 0)), (0.3, (0, 0, 0)), (0.6, z)],
           body=[(0, z), (0.32, (-4, 0, 0)), (0.6, z)])
    # roar: head up, mouth wide, mane flares
    tr = dict(neck=[(0, z), (0.35, (26, 0, 0)), (1.3, (26, 0, 0)), (1.6, z)],
              head=[(0, z), (0.35, (12, 0, 0)), (0.7, (12, 8, 0)), (1.0, (12, -8, 0)), (1.3, (12, 0, 0)), (1.6, z)],
              jaw=[(0, z), (0.35, (42, 0, 0)), (1.3, (42, 0, 0)), (1.6, z)],
              body=[(0, z), (0.35, (6, 0, 0)), (1.3, (6, 0, 0)), (1.6, z)])
    if maned: tr["mane__scale"] = [(0, (1, 1, 1)), (0.35, (1.12, 1.12, 1.05)), (1.3, (1.12, 1.12, 1.05)), (1.6, (1, 1, 1))]
    m.anim("attack.roar", 1.6, False, **tr)
    m.anims["attack.swing"] = m.anims["attack.bite"]

# ------------------------------------------------------------------ designs
LION_FUR = Paint((200, 152, 86), belly=(232, 208, 160), back=(178, 128, 66), noise=0.05, speck=((176, 126, 64), 0.07))
LION_MANE = Paint((112, 62, 30), back=(92, 50, 22), noise=0.1, speck=((150, 92, 44), 0.16))

def lion(): return big_cat("lion", LION_FUR, LION_MANE, scale=1.08, seed=11)

ALL = {"lion": lion}

if __name__ == "__main__":
    out = sys.argv[1]
    for n in (sys.argv[2:] or list(ALL)):
        m = ALL[n](); p = m.export(out); print(n, len(m.bones), "bones", sum(len(b.cubes) for b in m.bones), "cubes", list(m.anims))
