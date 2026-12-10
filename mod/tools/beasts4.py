"""Beast SMP creatures v4: a properly rigged Great White shark, plus everyday motions for the land animals
(swim, lie down / sit for tamed "stay", eat when fed). Builds on beasts3 (same bones, same attack sets).

python3 beasts4.py ../src/main/resources [names...]"""
import math, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from beastkit import Paint, Fur, Model, clamp
import beasts3
from beasts3 import rbox, ALL, V3
from beasts2 import Z0

def S(a, b): return tuple(x + y for x, y in zip(a, b))

# ====================================================================== GREAT WHITE SHARK v4
def shark():
    m = Model("shark", seed=77)
    skin = Fur((106, 118, 130), belly=(236, 236, 230), back=(82, 94, 108), strand=0.03, dark=0.93, light=1.04)
    belly = Paint((236, 236, 230), noise=0.025)
    fin = Fur((92, 104, 118), back=(70, 80, 92), strand=0.03, dark=0.9, light=1.03)
    tip = Paint((58, 64, 74), noise=0.03)
    tooth = Paint((246, 244, 236), noise=0.01); gum = Paint((150, 60, 64), noise=0.04); maw = Paint((70, 24, 30), noise=0.03)
    eye = Paint((12, 12, 14), noise=0); gill = Paint((60, 68, 80), noise=0.02)
    body = m.bone("body", (0, 9, 0))
    rbox(body, (0, 9.5, -2), (13, 13, 24), skin, r=2.5)
    rbox(body, (0, 5.2, -2), (11, 3.2, 22), belly, r=1)
    for i in range(5):                                       # gill slits
        for sx in (-1, 1): body.box((sx * 6.55, 9.2, -12.5 + i * 1.7), (0.25, 6.0 - i * 0.4, 0.5), gill)
    d = body.bone("fin_d", (0, 15.5, -1))                   # tall, swept-back dorsal fin
    d.box((0, 18.0, 0.0), (1.8, 6, 7), fin, rot=(-28, 0, 0))
    d.box((0, 22.0, 2.4), (1.5, 5, 4.4), fin, rot=(-36, 0, 0))
    d.box((0, 25.0, 4.6), (1.2, 3.2, 2.4), tip, rot=(-44, 0, 0))
    p = body.bone("fin_l", (6, 6, -6))                      # pectoral fins: long, stiff, swept back and down
    p.box((11, 4.5, -3.0), (10, 1.3, 6), fin, rot=(0, -22, -18))
    p.box((16.5, 2.8, -0.6), (4, 1.0, 3.4), tip, rot=(0, -30, -24))
    head = body.bone("head", (0, 9.5, -13))
    rbox(head, (0, 10.0, -18.5), (12, 11.5, 11), skin, r=2.5)
    rbox(head, (0, 10.6, -26.5), (8.5, 8, 8), skin, r=2)     # conical snout
    rbox(head, (0, 11.2, -31.5), (5.4, 5.4, 3.4), skin, r=1.4)
    head.box((0, 7.0, -23.5), (8.6, 1.0, 12), maw)              # mouth interior
    for sx in (-1, 1):
        head.box((sx * 5.4, 12.6, -22.0), (1.0, 1.4, 1.6), eye)  # black eyes
        head.box((sx * 5.55, 13.0, -22.3), (0.3, 0.4, 0.4), Paint((200, 210, 220), noise=0))
        head.box((sx * 2.0, 12.0, -33.4), (0.8, 0.5, 0.8), eye)  # nostrils
        for k in range(7):                                        # upper teeth: big serrated triangles
            head.box((sx * (3.6 - k * 0.25), 6.4, -18.8 - k * 1.65), (0.7, 1.6 if k < 5 else 1.1, 0.7), tooth)
    head.box((0, 6.4, -30.0), (2.2, 1.3, 0.7), tooth)
    jaw = head.bone("jaw", (0, 6.5, -15))
    rbox(jaw, (0, 5.0, -22), (10, 3.2, 13), belly, r=1)
    jaw.box((0, 6.65, -22), (8.4, 0.4, 11.5), gum)
    for sx in (-1, 1):
        for k in range(6): jaw.box((sx * (3.4 - k * 0.3), 7.5, -17.5 - k * 1.7), (0.6, 1.3, 0.6), tooth)
    t1 = body.bone("tail1", (0, 9.5, 10))
    rbox(t1, (0, 9.6, 14.5), (10, 10.5, 10), skin, r=2)
    rbox(t1, (0, 5.6, 14.5), (8, 2.4, 9), belly, r=0.8)
    pv = t1.bone("fin_pl", (3, 5, 15))                     # pelvic fins
    pv.box((4.6, 3.6, 17), (4, 0.9, 3.2), fin, rot=(0, -20, -22))
    t2 = t1.bone("tail2", (0, 9.8, 19))
    rbox(t2, (0, 9.9, 22.5), (6.6, 7.6, 8), skin, r=1.4)
    t2.box((0, 14.6, 23.5), (1.0, 2.6, 2.8), fin, rot=(-30, 0, 0))   # 2nd dorsal
    t2.box((0, 5.6, 23.5), (1.0, 2.0, 2.6), fin, rot=(30, 0, 0))     # anal fin
    t3 = t2.bone("tail3", (0, 10, 26))
    rbox(t3, (0, 10.0, 29), (4.2, 4.6, 7), skin, r=1)
    for sx in (-1, 1): t3.box((sx * 2.4, 10, 30), (1.2, 1.2, 5), skin)              # caudal keels
    c = t3.bone("caudal", (0, 10, 32))                        # crescent tail: tall top lobe, shorter bottom lobe
    c.box((0, 14.5, 34.5), (1.6, 9, 4.4), fin, rot=(-38, 0, 0))
    c.box((0, 20.0, 38.6), (1.3, 5, 3.0), tip, rot=(-44, 0, 0))
    c.box((0, 6.0, 34.0), (1.6, 7, 3.6), fin, rot=(36, 0, 0))
    c.box((0, 2.4, 36.4), (1.3, 3, 2.4), tip, rot=(40, 0, 0))
    m.mirror()
    shark_anims(m)
    return m

TAIL = ("tail1", "tail2", "tail3", "caudal")
def sway(length, amp_body, amp_head, amps, n=8, phase_lag=0.12, bob=0.0, pitch=0.0, fins=4, jaw=4):
    tr = {}
    tr["body"] = [(length * i / n, (pitch, amp_body * math.sin(2 * math.pi * i / n), 0)) for i in range(n + 1)]
    tr["head"] = [(length * i / n, (0, -amp_head * math.sin(2 * math.pi * i / n), 0)) for i in range(n + 1)]
    for k, (bn, a) in enumerate(zip(TAIL, amps)):
        tr[bn] = [(length * i / n, (0, a * math.sin(2 * math.pi * (i / n - phase_lag * (k + 1))), 0)) for i in range(n + 1)]
    for s, bn in ((1, "fin_l"), (-1, "fin_r")):
        tr[bn] = [(length * i / n, (0, 0, s * fins * math.sin(2 * math.pi * i / n))) for i in range(n + 1)]
    tr["jaw"] = [(0, (jaw, 0, 0)), (length / 2, (jaw * 1.6, 0, 0)), (length, (jaw, 0, 0))]
    if bob: tr["body__pos"] = [(length * i / n, (0, bob * math.sin(2 * math.pi * i / n), 0)) for i in range(n + 1)]
    return tr

def shark_anims(m):
    z = Z0
    m.anim("misc.idle", 3.0, True, **sway(3.0, 2.5, 3, (5, 8, 11, 15), bob=0.6, fins=3, jaw=3))
    m.anim("move.walk", 1.5, True, **sway(1.5, 4, 5, (9, 13, 18, 24), fins=5, jaw=5))
    m.anim("move.run", 0.6, True, **sway(0.6, 5, 6, (12, 18, 24, 32), pitch=-3, fins=2, jaw=10))
    # ram: coil the tail (anticipation), snap forward with the jaws wide, snout lifted, then settle
    m.anim("attack.ram", 0.9, False,
           body=[(0, z), (0.25, (4, 8, 0), "easeOutQuad"), (0.38, (-6, -4, 0), "easeInQuad"), (0.6, (-3, 0, 0)), (0.9, z, "easeInOutSine")],
           body__pos=[(0, z), (0.25, (0, 0, 3), "easeOutQuad"), (0.38, (0, 0, -7), "easeInQuad"), (0.6, (0, 0, -4)), (0.9, z, "easeInOutSine")],
           head=[(0, z), (0.25, (-6, -6, 0)), (0.38, (14, 4, 0), "easeInQuad"), (0.55, (6, 0, 0)), (0.9, z)],
           jaw=[(0, z), (0.25, (10, 0, 0)), (0.36, (48, 0, 0), "easeInQuad"), (0.46, (2, 0, 0), "easeInQuad"), (0.6, (20, 0, 0)), (0.9, z)],
           tail1=[(0, z), (0.25, (0, -16, 0)), (0.38, (0, 18, 0), "easeInQuad"), (0.6, (0, -6, 0)), (0.9, z)],
           tail2=[(0, z), (0.25, (0, -22, 0)), (0.4, (0, 24, 0), "easeInQuad"), (0.62, (0, -10, 0)), (0.9, z)],
           tail3=[(0, z), (0.27, (0, -26, 0)), (0.42, (0, 30, 0), "easeInQuad"), (0.65, (0, -12, 0)), (0.9, z)],
           caudal=[(0, z), (0.3, (0, -30, 0)), (0.45, (0, 36, 0), "easeInQuad"), (0.7, (0, -14, 0)), (0.9, z)],
           fin_l=[(0, z), (0.25, (0, 0, 14)), (0.4, (0, 0, -10)), (0.9, z)], fin_r=[(0, z), (0.25, (0, 0, -14)), (0.4, (0, 0, 10)), (0.9, z)])
    # frenzy: one savage bite with a head-shake and a body roll (it is retriggered for every bite)
    m.anim("attack.frenzy", 0.35, False,
           jaw=[(0, (10, 0, 0)), (0.08, (50, 0, 0), "easeOutQuad"), (0.16, (0, 0, 0), "easeInQuad"), (0.35, (10, 0, 0))],
           head=[(0, z), (0.08, (10, 0, 0)), (0.16, (-4, 18, 0), "easeInQuad"), (0.24, (-4, -18, 0)), (0.35, z)],
           body=[(0, z), (0.16, (0, 0, 14)), (0.26, (0, 0, -14)), (0.35, z)],
           tail2=[(0, z), (0.16, (0, -20, 0)), (0.26, (0, 20, 0)), (0.35, z)], caudal=[(0, z), (0.18, (0, -28, 0)), (0.28, (0, 28, 0)), (0.35, z)])
    m.anim("attack.swing", 0.5, False,
           jaw=[(0, z), (0.15, (42, 0, 0), "easeOutQuad"), (0.25, z, "easeInQuad"), (0.5, z)],
           head=[(0, z), (0.15, (10, 0, 0)), (0.25, (-6, 0, 0), "easeInQuad"), (0.5, z)],
           body__pos=[(0, z), (0.25, (0, 0, -3), "easeInQuad"), (0.5, z)])
    m.anim("misc.eat", 0.9, False,
           jaw=[(0, z), (0.12, (36, 0, 0)), (0.24, z), (0.4, (30, 0, 0)), (0.52, z), (0.9, z)],
           head=[(0, z), (0.24, (-4, 10, 0)), (0.52, (-4, -10, 0)), (0.9, z)])
    # death: the shark stops swimming, rolls belly-up and sinks slightly
    m.anim("misc.die", 1.6, "hold_on_last_frame",
           body=[(0, z), (0.4, (0, 10, 30)), (1.6, (-8, 0, 175), "easeOutQuad")],
           body__pos=[(0, z), (1.6, (0, 12, 0), "easeOutQuad")],
           tail1=[(0, z), (0.3, (0, 20, 0)), (0.6, (0, -15, 0)), (1.6, (0, 4, 0))], caudal=[(0, z), (0.35, (0, 30, 0)), (0.7, (0, -20, 0)), (1.6, (0, 6, 0))],
           jaw=[(0, z), (0.5, (30, 0, 0)), (1.6, (14, 0, 0))],
           fin_l=[(0, z), (1.6, (0, 0, -20))], fin_r=[(0, z), (1.6, (0, 0, 20))])

ALL["shark"] = shark

# ====================================================================== everyday motions for the land animals
def rig_info(m):
    b = m.by["body"]
    big = max(b.cubes, key=lambda c: c.size[0] * c.size[1] * c.size[2])   # the torso, not hanging fur
    lo = big.origin[1]
    return dict(body_y=b.pivot[1], belly=lo)

LYING = {   # (body drop = belly height - this, front leg, front knee, back leg, back knee, head, extra)
    "lion": dict(lift=0.5), "lioness": dict(lift=0.5), "tiger": dict(lift=0.5),
    "rhino": dict(lift=0.3), "hippo": dict(lift=0.2), "grizzly": dict(lift=0.3),
}
def lie_pose(m, kind):
    """sphinx pose: belly on the ground, front legs stretched forward, back legs folded under"""
    info = rig_info(m)
    drop = -(info["belly"] - LYING[kind]["lift"])
    p = dict(body__pos=(0, drop, 0), body=(-2, 0, 0),
             leg_fl=(84, 0, 4), leg_fr=(84, 0, -4), knee_fl=(-4, 0, 0), knee_fr=(-4, 0, 0),
             leg_bl=(62, 0, 10), leg_br=(62, 0, -10), knee_bl=(-128, 0, 0), knee_br=(-128, 0, 0))
    if "neck" in m.by: p.update(neck=(22, 0, 0), head=(-16, 0, 0))
    else: p.update(head=(4, 0, 0))
    if "tail1" in m.by: p.update(tail1=(-30, 0, 0))
    return p

def sit_pose_gorilla(m):
    info = rig_info(m)
    return dict(body__pos=(0, -(info["belly"] - 1.5), 0), body=(38, 0, 0), head=(-34, 0, 0),
                leg_fl=(-30, 0, 10), leg_fr=(-30, 0, -10), knee_fl=(-40, 0, 0), knee_fr=(-40, 0, 0),
                leg_bl=(48, 0, 16), leg_br=(48, 0, -16), knee_bl=(-60, 0, 0), knee_br=(-60, 0, 0))

def croc_rest(m):
    return dict(body__pos=(0, -3.2, 0), head=(4, 0, 0), jaw=(-26, 0, 0),
                leg_fl=(0, 0, 26), leg_fr=(0, 0, -26), leg_bl=(0, 0, 26), leg_br=(0, 0, -26))

def _hold(pose, length, settle=0.0):
    """pose dict -> tracks holding it; settle>0 makes it a transition from rest"""
    tr = {}
    for k, v in pose.items():
        tr[k] = [(0, Z0), (settle, v, "easeInOutSine")] if settle else [(0, v), (length, v)]
    return tr

def add_rest(m, kind):
    if kind == "gorilla": pose = sit_pose_gorilla(m)
    elif kind == "crocodile": pose = croc_rest(m)
    else: pose = lie_pose(m, kind)
    m.anim("misc.sit_down", 0.8, "hold_on_last_frame", **_hold(pose, 0.8, settle=0.8))
    tr = _hold(pose, 4.0)
    # breathing + an occasional tail flick and head turn while resting
    by = pose.get("body__pos", (0, 0, 0)); br = pose.get("body", Z0)
    tr["body__pos"] = [(0, by), (2.0, S(by, (0, 0.35, 0)), "easeInOutSine"), (4.0, by, "easeInOutSine")]
    hb = pose.get("head", Z0)
    tr["head"] = [(0, hb), (1.2, hb), (1.8, S(hb, (0, 14, 0)), "easeInOutSine"), (2.6, S(hb, (0, 14, 0))), (3.3, hb, "easeInOutSine"), (4.0, hb)]
    if "tail1" in m.by:
        tb = pose.get("tail1", Z0)
        tr["tail1"] = [(0, tb), (2.8, tb), (3.1, S(tb, (0, 22, 0))), (3.4, S(tb, (0, -12, 0))), (3.7, tb), (4.0, tb)]
    m.anim("misc.sit", 4.0, True, **tr)

def add_eat(m, kind):
    z = Z0
    neck = "neck" in m.by
    tr = {}
    if neck: tr["neck"] = [(0, z), (0.25, (-24, 0, 0), "easeInOutSine"), (1.15, (-24, 0, 0)), (1.4, z, "easeInOutSine")]
    tr["head"] = [(0, z), (0.25, (-18 if neck else -30, 0, 0), "easeInOutSine"), (0.55, (-14 if neck else -26, 6, 0)), (0.85, (-18 if neck else -30, -6, 0)),
                  (1.15, (-18 if neck else -30, 0, 0)), (1.4, z, "easeInOutSine")]
    if "jaw" in m.by:
        tr["jaw"] = [(0, z), (0.3, (20, 0, 0)), (0.42, (2, 0, 0)), (0.6, (20, 0, 0)), (0.72, (2, 0, 0)), (0.9, (20, 0, 0)), (1.02, (2, 0, 0)), (1.4, z)]
    if "tail1" in m.by: tr["tail1"] = [(0, z), (0.4, (0, 18, 0)), (0.8, (0, -18, 0)), (1.2, (0, 18, 0)), (1.4, z)]
    m.anim("misc.eat", 1.4, False, **tr)

def add_swim(m, kind):
    """dog-paddle: head held up, front legs paddling, back legs kicking, slight roll"""
    L = 1.0; n = 8
    def c(a, ph=0.0, base=(0, 0, 0), axis=0):
        out = []
        for i in range(n + 1):
            v = list(base); v[axis] += a * math.sin(2 * math.pi * (i / n + ph)); out.append((L * i / n, tuple(v)))
        return out
    tr = dict(body=c(3, 0.25, base=(12, 0, 0)), body__pos=c(0.6, 0.0, base=(0, -2, 0), axis=1))
    if kind == "crocodile":   # crocs swim with the tail, legs tucked against the body
        tr = dict(body=c(4, 0, axis=1), head=c(5, 0.5, base=(4, 0, 0), axis=1),
                  leg_fl=[(0, (0, -60, 20)), (L, (0, -60, 20))], leg_fr=[(0, (0, 60, -20)), (L, (0, 60, -20))],
                  leg_bl=[(0, (0, -50, 20)), (L, (0, -50, 20))], leg_br=[(0, (0, 50, -20)), (L, (0, 50, -20))])
        for i in range(1, 7): tr[f"tail{i}"] = c(6 + 3 * i, -0.08 * i, axis=1)
        m.anim("misc.swim", 1.4, True, **tr); return
    tr["leg_fl"] = c(40, 0.0, base=(20, 0, 0)); tr["leg_fr"] = c(40, 0.5, base=(20, 0, 0))
    tr["knee_fl"] = c(30, 0.25, base=(-30, 0, 0)); tr["knee_fr"] = c(30, 0.75, base=(-30, 0, 0))
    tr["leg_bl"] = c(30, 0.5, base=(-10, 0, 0)); tr["leg_br"] = c(30, 0.0, base=(-10, 0, 0))
    tr["knee_bl"] = c(20, 0.75, base=(20, 0, 0)); tr["knee_br"] = c(20, 0.25, base=(20, 0, 0))
    if "neck" in m.by: tr["neck"] = c(3, 0.5, base=(-14, 0, 0)); tr["head"] = c(2, 0.5, base=(-8, 0, 0))
    else: tr["head"] = c(3, 0.5, base=(-16, 0, 0))
    if "tail1" in m.by: tr["tail1"] = c(14, 0.0, base=(-20, 0, 0), axis=1)
    m.anim("misc.swim", L, True, **tr)

LAND = ("lion", "lioness", "tiger", "hippo", "rhino", "grizzly", "gorilla", "crocodile")
def _everyday(build, kind):
    def go():
        m = build(); add_eat(m, kind); add_swim(m, kind); add_rest(m, kind); return m
    return go
for _k in LAND: ALL[_k] = _everyday(ALL[_k], _k)
for _k in ("cobra", "scorpion", "kraken"):
    ALL[_k] = (lambda b: (lambda: (lambda m: (add_eat(m, "x"), m)[1])(b())))(ALL[_k])
V4 = V3 + ["shark"]

if __name__ == "__main__":
    out = sys.argv[1]
    for n in (sys.argv[2:] or V4):
        m = ALL[n](); m.export(out, tex_w=512, density=2)
        print("exported", n)
