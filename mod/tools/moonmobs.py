"""Moon mob bodies v2 (beastkit). Each rides its vanilla base, so it is exported with yoff = -(seat height).
Front = -Z, +x = left, pixels. Animations used by MoonBody: misc.idle, move.walk, attack.swing."""
import math, os, sys, random
sys.path.insert(0, os.path.dirname(__file__))
from beastkit import Model, Paint, Fur, eyes, stripes, spots, cyc

Z0 = (0, 0, 0)
ATT = {"mite": 0.3, "crawler": 1.17, "stalker": 2.73, "drifter": 0.8, "golem": 3.3, "mooncalf": 2.8, "selenite": 2.24, "spitter": 2.24,
       "brute": 3.12, "mdrone": 1.8, "miner": 2.15, "sentinel": 3.12, "wraith": 1.6}
S2 = math.sin; TAU = 2 * math.pi

def rock(c, back=None, spec=None): return Fur(c, back=back or tuple(int(v * 0.8) for v in c), belly=tuple(int(v * 0.9) for v in c), strand=0.08, dark=0.88, light=1.08,
                                           pattern=spots(spec or tuple(int(v * 0.7) for v in c), r=2))
def chitin(c, back=None): return Fur(c, back=back or tuple(int(v * 0.75) for v in c), belly=tuple(min(255, int(v * 1.15)) for v in c), strand=0.05, dark=0.9, light=1.06)
def glow(c): return Paint(c, noise=0.04)
def metal(c): return Fur(c, back=tuple(int(v * 0.85) for v in c), belly=tuple(int(v * 0.8) for v in c), strand=0.02, dark=0.95, light=1.04,
                         pattern=stripes(tuple(int(v * 0.7) for v in c), every=8, width=1, wobble=0, faces=("east", "west", "north", "south"), axis="h"))

def legs_walk(m, legs, T=1.0, amp=22, lift=14, idle_bones=None):
    """legs: list of (upper, lower, phase, side) ; side=+1 left/-1 right (for sideways legs use yaw swing)"""
    n = 8; tr = {}
    for up, lo, ph, mode in legs:
        if mode == "pitch":
            tr[up] = cyc(T, n, lambda p, ph=ph: (amp * S2(TAU * (p + ph)), 0, 0))
            if lo: tr[lo] = cyc(T, n, lambda p, ph=ph: (-lift * max(0, S2(TAU * (p + ph + 0.25))), 0, 0))
        else:   # sideways (insect) legs: swing in yaw, lift in roll
            sgn = 1 if mode == "left" else -1
            tr[up] = cyc(T, n, lambda p, ph=ph, sgn=sgn: (0, sgn * amp * S2(TAU * (p + ph)), sgn * lift * max(0, S2(TAU * (p + ph + 0.25)))))
    return tr

def humanoid(m, name_body="body", arm_len=11, leg_len=11, arm_mode="swing", T=1.0, amp=30):
    tr = {"leg_l": cyc(T, 8, lambda p: (amp * S2(TAU * p), 0, 0)), "leg_r": cyc(T, 8, lambda p: (-amp * S2(TAU * p), 0, 0)),
          "arm_l": cyc(T, 8, lambda p: (-amp * 0.8 * S2(TAU * p), 0, 0)), "arm_r": cyc(T, 8, lambda p: (amp * 0.8 * S2(TAU * p), 0, 0)),
          name_body + "__pos": cyc(T, 8, lambda p: (0, 0.4 * S2(2 * TAU * p), 0))}
    m.anim("move.walk", T, True, **tr)
    m.anim("misc.idle", 3.0, True, **{name_body + "__pos": cyc(3.0, 8, lambda p: (0, 0.3 * S2(TAU * p), 0)),
                                      "arm_l": cyc(3.0, 8, lambda p: (3 * S2(TAU * p), 0, -3)), "arm_r": cyc(3.0, 8, lambda p: (3 * S2(TAU * p), 0, 3)),
                                      "head": [(0, Z0), (1.0, (0, 15, 0)), (1.6, (0, 15, 0)), (2.3, (0, -12, 0)), (3.0, Z0)]})
    m.anim("attack.swing", 0.6, False, arm_r=[(0, Z0), (0.18, (130, 0, -10)), (0.32, (-20, 0, 10)), (0.6, Z0)],
           arm_l=[(0, Z0), (0.18, (40, 0, 10)), (0.6, Z0)], body=[(0, Z0), (0.18, (6, 12, 0)), (0.32, (-8, -14, 0)), (0.6, Z0)])

# ====================================================================== REGOLITH MITE
def mite():
    m = Model("moon_mite", seed=101)
    sh = rock((132, 132, 138)); dk = rock((86, 86, 92))
    b = m.bone("body", (0, 3, 0))
    for i, (z, w, h) in enumerate([(-3, 6, 3.6), (0, 7, 4.2), (3, 6.5, 4), (6, 5, 3.4), (8.6, 3.6, 2.6)]):
        b.box((0, 2.6, z), (w, h, 3), sh if i % 2 else dk)
        b.box((0, 2.6 + h / 2 + 0.3, z), (w * 0.5, 0.8, 1.6), glow((110, 200, 255)) if i == 1 else dk)
    hd = b.bone("head", (0, 2.8, -4.5))
    hd.box((0, 2.8, -6), (5, 3.2, 3), dk)
    for sx in (-1, 1):
        hd.box((sx * 1.6, 3.6, -7.6), (1, 1, 0.4), glow((120, 220, 255)), glow=True)
        hd.box((sx * 1.2, 1.8, -8.4), (0.8, 0.8, 2.4), dk, rot=(0, sx * -25, 0))       # mandibles
    for i in range(3):
        z = -2 + i * 3
        a = b.bone(f"leg{i}_l", (3, 2.4, z), rot=(0, -10 + i * 10, 30)); a.box((5, 2.4, z), (4, 0.8, 0.8), dk)
        c = a.bone(f"foot{i}_l", (7, 2.4, z), rot=(0, 0, -25)); c.box((7, 0.6, z), (0.8, 3.6, 0.8), dk)
    m.mirror()
    tr = legs_walk(m, [(f"leg{i}_{s}", None, (i % 2) * 0.5 + (0.5 if s == "r" else 0), "left" if s == "l" else "right") for i in range(3) for s in "lr"], T=0.5, amp=22, lift=14)
    m.anim("move.walk", 0.5, True, **tr)
    m.anim("misc.idle", 2.0, True, head=cyc(2.0, 8, lambda p: (0, 10 * S2(TAU * p), 0)))
    m.anim("attack.swing", 0.4, False, head=[(0, Z0), (0.15, (-15, 0, 0)), (0.25, (12, 0, 0)), (0.4, Z0)], body__pos=[(0, Z0), (0.2, (0, 0, -2)), (0.4, Z0)])
    return m

# ====================================================================== MOON CRAWLER
def crawler():
    m = Model("moon_crawler", seed=103)
    sh = chitin((214, 214, 204)); dk = chitin((150, 150, 144)); cr = glow((170, 120, 255))
    b = m.bone("body", (0, 10, 0))
    b.box((0, 10, -2), (14, 7, 12), sh)
    b.box((0, 10, 10), (16, 9, 14), dk)                                                     # abdomen
    for k in range(5):                                                                       # crystal spines on the back
        b.box((((k % 3) - 1) * 3, 15.5 + (k % 2), 4 + k * 3), (1.6, 4 + (k % 2) * 2, 1.6), cr, rot=(-20, 0, ((k % 3) - 1) * 15), glow=True)
    hd = b.bone("head", (0, 10, -8))
    hd.box((0, 10, -11), (9, 6, 6), sh)
    for sx in (-1, 1):
        for k in range(2): hd.box((sx * (1.4 + k * 2.2), 12 - k * 0.8, -14.2), (1.2, 1.2, 0.4), glow((180, 140, 255)), glow=True)
        hd.box((sx * 2, 7.8, -15), (1.4, 1.4, 4), dk, rot=(20, sx * -20, 0))                 # fangs
    for i in range(4):
        z = -6 + i * 3.5
        a = b.bone(f"leg{i}_l", (6.5, 10, z), rot=(0, -40 + i * 26, 36)); a.box((12, 10, z), (11, 1.8, 1.8), sh)
        c = a.bone(f"foot{i}_l", (17.4, 10, z), rot=(0, 0, -20)); c.box((17.4, 4, z), (1.6, 12, 1.6), dk)
    m.mirror()
    tr = legs_walk(m, [(f"leg{i}_{s}", None, (i % 2) * 0.5 + (0.5 if s == "r" else 0), "left" if s == "l" else "right") for i in range(4) for s in "lr"], T=0.7, amp=18, lift=12)
    m.anim("move.walk", 0.7, True, **tr)
    m.anim("misc.idle", 3.0, True, body__pos=cyc(3.0, 8, lambda p: (0, 0.4 * S2(TAU * p), 0)), head=cyc(3.0, 8, lambda p: (0, 8 * S2(TAU * p), 0)))
    m.anim("attack.swing", 0.6, False, body=[(0, Z0), (0.2, (14, 0, 0)), (0.35, (-10, 0, 0)), (0.6, Z0)],
           leg0_l=[(0, Z0), (0.2, (0, -30, 60)), (0.35, (0, 10, 0)), (0.6, Z0)], leg0_r=[(0, Z0), (0.2, (0, 30, -60)), (0.35, (0, -10, 0)), (0.6, Z0)])
    return m

# ====================================================================== LUNAR STALKER (tall, gaunt shadow)
def stalker():
    m = Model("moon_stalker", seed=107)
    sk = Fur((26, 26, 34), back=(14, 14, 20), belly=(36, 36, 46), strand=0.4, light=1.25, dark=0.8)
    bone_ = Paint((60, 60, 72), noise=0.05)
    b = m.bone("body", (0, 26, 0), rot=(14, 0, 0))
    b.box((0, 30, 0), (9, 12, 5), sk)                                       # narrow ribcage
    b.box((0, 23, 0.4), (6, 4, 4), sk)
    for k in range(4): b.box((0, 26 + k * 3, 2.8), (2, 1.2, 1.4), bone_)    # spine ridge
    hd = b.bone("head", (0, 36, -1), rot=(-14, 0, 0))
    hd.box((0, 39.5, -2), (6, 7, 6), sk)
    hd.box((0, 37.2, -5.1), (4, 0.6, 0.3), glow((170, 255, 250)), glow=True)   # glowing mouth slit
    hd.box((0, 36, -4.4), (5, 2.4, 3), sk)
    for side, sx in (("l", 1), ("r", -1)):
        a = b.bone(f"arm_{side}", (sx * 5.5, 35, 0)); a.box((sx * 6.2, 28, 0), (2.4, 14, 2.4), sk)
        f = a.bone(f"fore_{side}", (sx * 6.2, 21, 0)); f.box((sx * 6.2, 14.5, -0.5), (2.2, 13, 2.2), sk)
        for k in range(3): f.box((sx * (5.4 + k * 0.8), 6.5, -1.6 + k * 0.4), (0.6, 4.4, 0.6), bone_, rot=(-15, 0, 0))   # long claws
        l = m.bone(f"leg_{side}", (sx * 2.6, 22, 0)); l.box((sx * 2.6, 15, 0), (2.8, 14, 2.8), sk)
        k_ = l.bone(f"shin_{side}", (sx * 2.6, 8, 0)); k_.box((sx * 2.6, 4, 1), (2.4, 8, 2.4), sk, rot=(10, 0, 0)); k_.box((sx * 2.6, 0.5, -0.6), (3, 1, 5), sk)
    humanoid(m, T=1.3, amp=24)
    m.anims["attack.swing"] = m.anim("attack.claw", 0.6, False,
        arm_r=[(0, Z0), (0.2, (150, 0, -20)), (0.35, (10, 0, 20)), (0.6, Z0)], arm_l=[(0, Z0), (0.3, (150, 0, 20)), (0.45, (10, 0, -20)), (0.6, Z0)],
        head=[(0, Z0), (0.2, (-20, 0, 0)), (0.6, Z0)])
    return m

# ====================================================================== VOID DRIFTER (jellyfish)
def drifter():
    m = Model("moon_drifter", seed=109)
    bell = Fur((120, 70, 190), back=(150, 100, 230), belly=(90, 50, 150), strand=0.15, light=1.15)
    inner = glow((220, 160, 255)); tent = Fur((160, 110, 230), strand=0.1)
    b = m.bone("body", (0, 18, 0))
    b.box((0, 22, 0), (16, 8, 16), bell)
    b.box((0, 26.5, 0), (11, 3, 11), bell)
    b.box((0, 28.6, 0), (6, 1.6, 6), bell)
    b.box((0, 20, 0), (9, 5, 9), inner, glow=True)                          # glowing core
    names = []
    for i in range(8):
        a = TAU * i / 8; x, z = 6 * math.sin(a), 6 * math.cos(a)
        prev = b
        for j in range(3):
            t = prev.bone(f"t{i}_{j}", (x, 18 - j * 6, z)); t.box((x, 15 - j * 6, z), (1.6 - j * 0.3, 6, 1.6 - j * 0.3), tent if j < 2 else inner, glow=(j == 2))
            names.append((t.name, i, j)); prev = t
    tr = {nm: cyc(2.4, 8, lambda p, i=i, j=j: (14 * S2(TAU * (p - j * 0.15 + i * 0.12)), 0, 10 * math.cos(TAU * (p - j * 0.15 + i * 0.12)))) for nm, i, j in names}
    tr["body__scale"] = cyc(2.4, 8, lambda p: (1 + 0.06 * S2(TAU * p), 1 - 0.05 * S2(TAU * p), 1 + 0.06 * S2(TAU * p)))
    tr["body__pos"] = cyc(2.4, 8, lambda p: (0, 1.5 * S2(TAU * p), 0))
    m.anim("misc.idle", 2.4, True, **tr)
    m.anim("move.walk", 1.2, True, **{k: [(t / 2, v) for t, v in fr] for k, fr in tr.items()})
    m.anim("attack.swing", 0.6, False, body__scale=[(0, (1, 1, 1)), (0.2, (1.25, 0.8, 1.25)), (0.4, (0.9, 1.1, 0.9)), (0.6, (1, 1, 1))])
    return m

# ====================================================================== CRYSTAL GOLEM
def golem():
    m = Model("moon_golem", seed=113)
    st = rock((104, 100, 112), spec=(78, 74, 86)); cr = glow((190, 120, 255)); core = glow((240, 190, 255))
    b = m.bone("body", (0, 30, 0), rot=(10, 0, 0))
    b.box((0, 34, 0), (22, 18, 14), st)
    b.box((0, 25, 0.5), (16, 6, 11), st)
    b.box((0, 34, -7.4), (6, 6, 1), core, glow=True)                       # glowing chest core
    rr = random.Random(5)
    for k in range(9):                                                      # amethyst growths on shoulders and back
        x = rr.choice((-1, 1)) * rr.uniform(4, 10); y = 42 + rr.uniform(-1, 2); z = rr.uniform(-3, 6)
        b.box((x, y + 3, z), (2.4, 7 + rr.uniform(0, 4), 2.4), cr, rot=(rr.uniform(-25, 25), 0, -x * 2.4), glow=True)
    hd = b.bone("head", (0, 43, -3), rot=(-10, 0, 0))
    hd.box((0, 45, -5), (9, 7, 8), st)
    for sx in (-1, 1): hd.box((sx * 2.4, 45.5, -9.1), (2, 1.2, 0.4), cr, glow=True)
    for side, sx in (("l", 1), ("r", -1)):
        a = b.bone(f"arm_{side}", (sx * 12, 40, 0)); a.box((sx * 14, 32, 0), (6, 16, 7), st)
        f = a.bone(f"fore_{side}", (sx * 14, 24, 0)); f.box((sx * 14.5, 15, -1), (8, 16, 9), st)
        f.box((sx * 15, 18, 3.5), (2, 6, 2), cr, rot=(30, 0, sx * 20), glow=True)
        l = m.bone(f"leg_{side}", (sx * 5, 22, 1)); l.box((sx * 5.5, 13, 1), (7, 14, 8), st)
        l.box((sx * 5.5, 3, 0), (8, 6, 10), st)
    humanoid(m, T=1.6, amp=18)
    m.anims["attack.swing"] = m.anim("attack.smash", 0.9, False,
        arm_l=[(0, Z0), (0.35, (160, 0, -10)), (0.55, (-10, 0, 0)), (0.9, Z0)], arm_r=[(0, Z0), (0.35, (160, 0, 10)), (0.55, (-10, 0, 0)), (0.9, Z0)],
        body=[(0, Z0), (0.35, (-14, 0, 0)), (0.55, (18, 0, 0)), (0.9, Z0)])
    return m

# ====================================================================== MOONCALF (gentle grazer)
def mooncalf():
    m = Model("moon_mooncalf", seed=127)
    fur = Fur((232, 228, 236), back=(206, 200, 214), belly=(240, 236, 244), strand=0.7, light=1.04, dark=0.9, tip=(196, 188, 210))
    skin = Fur((196, 170, 200), strand=0.1)
    b = m.bone("body", (0, 22, 0))
    b.box((0, 24, 4), (20, 18, 40), fur)
    b.box((0, 33.6, 4), (14, 3, 32), fur)
    hd = b.bone("head", (0, 26, -16), rot=(-10, 0, 0))
    hd.box((0, 25, -23), (12, 12, 12), fur)
    hd.box((0, 21, -29.6), (8, 6, 2), skin)
    for sx in (-1, 1):
        hd.box((sx * 4, 27.5, -29.3), (3, 3, 0.4), Paint((30, 24, 40), noise=0))                  # big soft eyes
        hd.box((sx * 4.4, 28.4, -29.5), (1, 1, 0.3), Paint((240, 240, 255), noise=0))
        e = hd.bone(f"ear_{'l' if sx > 0 else 'r'}", (sx * 6, 29, -21), rot=(0, 0, sx * -70))
        e.box((sx * 6, 25, -21), (2, 9, 5), fur)
    for i, z in enumerate((-10, 4, 18)):
        for side, sx in (("l", 1), ("r", -1)):
            l = b.bone(f"leg{i}_{side}", (sx * 7, 15, z)); l.box((sx * 7, 7.5, z), (5, 15, 5), fur); l.box((sx * 7, 0.8, z - 0.5), (5.6, 1.6, 6), skin)
    T = 1.6
    tr = {f"leg{i}_{s}": cyc(T, 8, lambda p, i=i, s=s: (16 * S2(TAU * (p + i * 0.33 + (0.5 if s == "r" else 0))), 0, 0)) for i in range(3) for s in "lr"}
    tr["body__pos"] = cyc(T, 8, lambda p: (0, 0.5 * S2(2 * TAU * p), 0)); tr["head"] = cyc(T, 8, lambda p: (3 * S2(2 * TAU * p), 0, 0))
    m.anim("move.walk", T, True, **tr)
    m.anim("misc.idle", 4.0, True, head=[(0, Z0), (1.2, (-25, 0, 0)), (2.6, (-25, 0, 0)), (3.4, Z0), (4.0, Z0)],
           ear_l=cyc(4.0, 8, lambda p: (0, 0, 8 * S2(2 * TAU * p))), ear_r=cyc(4.0, 8, lambda p: (0, 0, -8 * S2(2 * TAU * p))))
    m.anim("attack.swing", 0.8, False, head=[(0, Z0), (0.3, (20, 0, 0)), (0.5, (-15, 0, 0)), (0.8, Z0)])
    return m

# ====================================================================== SELENITES (insectoid family)
def selenite_base(name, seed, col, arms4=False, sac=False, brute=False):
    m = Model(name, seed=seed)
    sh = chitin(col); dk = chitin(tuple(int(v * 0.6) for v in col)); eye = glow((255, 230, 90)) if not brute else glow((255, 80, 60))
    k = 1.3 if brute else 1.0
    b = m.bone("body", (0, 22 * k, 0), rot=(12, 0, 0))
    b.box((0, 27 * k, 0), (9 * k, 10 * k, 6 * k), sh)
    b.box((0, 21 * k, 1 * k), (6 * k, 4 * k, 5 * k), dk)
    if sac:
        b.box((0, 22 * k, 6.5 * k), (10, 10, 9), glow((120, 255, 80)), glow=True)            # glowing acid sac
        b.box((0, 22 * k, 6.5 * k), (11, 11, 7), chitin((60, 110, 40)))
    if brute:
        for sx in (-1, 1): b.box((sx * 7 * k, 33 * k, 0), (5 * k, 4 * k, 7 * k), dk, rot=(0, 0, sx * -20))     # pauldrons
    hd = b.bone("head", (0, 32 * k, -1), rot=(-12, 0, 0))
    hd.box((0, 35 * k, -2 * k), (6 * k, 5 * k, 6 * k), sh)
    for sx in (-1, 1):
        hd.box((sx * 2.9 * k, 35.6 * k, -4.4 * k), (1.4, 2.4, 2.4), eye, glow=True)                         # compound eyes
        hd.box((sx * 1.6 * k, 39 * k, -3 * k), (0.6, 6, 0.6), dk, rot=(-35, 0, sx * -20))                  # antennae
        hd.box((sx * 1.3 * k, 32.6 * k, -5.2 * k), (1, 1, 2.6), dk, rot=(20, sx * -20, 0))                 # mandibles
    if brute: hd.box((0, 39.5 * k, -4 * k), (2, 5, 2), dk, rot=(-30, 0, 0))                                 # horn
    for side, sx in (("l", 1), ("r", -1)):
        a = b.bone(f"arm_{side}", (sx * 5 * k, 31 * k, 0)); a.box((sx * 5.6 * k, 25.5 * k, 0), (2 * k, 11 * k, 2 * k), sh)
        if brute:
            a.box((sx * 6.2 * k, 17 * k, -1.5), (5 * k, 6 * k, 4 * k), dk)                                  # crushing pincer
            a.box((sx * 6.2 * k, 13 * k, -3), (2 * k, 4 * k, 2 * k), dk)
        else:
            a.box((sx * 5.6 * k, 19.4 * k, -0.6), (1.4, 2.6, 1.4), dk)
        if arms4:
            a2 = b.bone(f"arm2_{side}", (sx * 4.6, 26, -0.5)); a2.box((sx * 5.6, 22, -2), (1.4, 8, 1.4), dk, rot=(-30, 0, 0))
        l = m.bone(f"leg_{side}", (sx * 2.6 * k, 20 * k, 1)); l.box((sx * 3 * k, 14 * k, 2), (2.2 * k, 12 * k, 2.2 * k), sh, rot=(-12, 0, 0))
        s_ = l.bone(f"shin_{side}", (sx * 3 * k, 8.5 * k, 3)); s_.box((sx * 3 * k, 4.2 * k, 2), (1.8 * k, 9 * k, 1.8 * k), dk, rot=(14, 0, 0))
        s_.box((sx * 3 * k, 0.4, 0.5), (2.6 * k, 0.8, 4), dk)
    humanoid(m, T=0.9, amp=26)
    if sac:
        m.anims["attack.swing"] = m.anim("attack.spit", 0.8, False, body=[(0, Z0), (0.3, (-18, 0, 0)), (0.45, (16, 0, 0)), (0.8, Z0)],
                                         head=[(0, Z0), (0.3, (-20, 0, 0)), (0.45, (16, 0, 0)), (0.8, Z0)])
    return m

def selenite(): return selenite_base("moon_selenite", 131, (110, 170, 80), arms4=True)
def spitter(): return selenite_base("moon_spitter", 137, (190, 170, 60), sac=True)
def brute(): return selenite_base("moon_brute", 139, (60, 100, 54), brute=True)

# ====================================================================== MINING DRONE
def mdrone():
    m = Model("moon_mdrone", seed=149)
    hull = metal((176, 178, 186)); dk = metal((70, 72, 80)); eye = glow((255, 40, 40)); hazard = Paint((240, 190, 30), noise=0.03,
          pattern=stripes((30, 30, 30), every=4, width=2, wobble=0, faces=("east", "west", "north", "south"), axis="v"))
    b = m.bone("body", (0, 16, 0))
    b.box((0, 18, 0), (14, 8, 14), hull)
    b.box((0, 22.6, 0), (10, 2, 10), dk)
    b.box((0, 14, 0), (10, 2, 10), hazard)
    b.box((0, 18, -7.3), (5, 3, 0.8), dk); b.box((0, 18, -7.8), (3, 1.6, 0.4), eye, glow=True)
    for i in range(4):                                                      # rotor arms + thruster pods
        a = math.radians(45 + 90 * i); x, z = 10 * math.sin(a), 10 * math.cos(a)
        b.box((x * 0.6, 21, z * 0.6), (1.6, 1.6, 8), dk, rot=(0, math.degrees(a), 0))
        r = b.bone(f"rotor{i}", (x, 23, z)); r.box((x, 23, z), (9, 0.4, 1.4), hull); r.box((x, 23, z), (1.4, 0.4, 9), hull)
        b.box((x, 21, z), (3, 3, 3), dk); b.box((x, 19.4, z), (2, 0.4, 2), glow((120, 200, 255)), glow=True)
    dr = b.bone("drill", (0, 13, -4))
    dr.box((0, 11, -6), (4, 4, 4), dk)
    for k in range(3): dr.box((0, 7 - k * 2.4, -6), (3 - k * 0.9, 2.4, 3 - k * 0.9), hazard if k == 0 else hull, rot=(0, 45 * k, 0))
    tr = {f"rotor{i}": [(0, Z0), (0.25, (0, 180, 0)), (0.5, (0, 360, 0))] for i in range(4)}
    tr["body__pos"] = cyc(0.5, 4, lambda p: (0, 0.6 * S2(TAU * p), 0))
    m.anim("misc.idle", 0.5, True, **tr)
    m.anim("move.walk", 0.5, True, **{**tr, "body": [(0, (-12, 0, 0))]})
    m.anim("attack.swing", 0.6, False, drill=[(0, Z0), (0.2, (-40, 0, 0)), (0.4, (-40, 720, 0)), (0.6, Z0)], body=[(0, Z0), (0.2, (-20, 0, 0)), (0.6, Z0)])
    return m

# ====================================================================== MUTATED MINER (infested astronaut)
def miner():
    m = Model("moon_miner", seed=151)
    suit = Fur((214, 206, 190), back=(186, 178, 160), belly=(196, 188, 170), strand=0.08, pattern=spots((140, 120, 100), r=2))
    dk = Fur((90, 84, 80), strand=0.05); glass = glow((60, 90, 70)); fungus = glow((255, 140, 60)); cap = Fur((200, 70, 50), strand=0.1)
    b = m.bone("body", (0, 21, 0), rot=(10, 0, 0))
    b.box((0, 26, 0), (9, 11, 6), suit)
    b.box((0, 27, 4.4), (6, 8, 3), dk)                                      # oxygen tank
    b.box((0, 21, 0), (8, 2, 5.6), dk)                                      # belt
    for k, (x, y, z) in enumerate(((3, 30, -3.2), (-2, 24, -3.2), (4, 22, 2), (-3, 31, 3))):
        b.box((x, y, z), (2.4, 1, 2.4), cap); b.box((x, y - 1, z), (0.8, 1.2, 0.8), fungus, glow=True)   # fungal growths
    hd = b.bone("head", (0, 32, -0.5), rot=(-10, 0, 0))
    hd.box((0, 36, -0.5), (8, 8, 8), suit)
    hd.box((0, 36.4, -4.6), (6, 5, 0.4), glass)                             # cracked visor
    hd.box((1, 37, -4.9), (2.4, 0.4, 0.2), Paint((220, 230, 220), noise=0), rot=(0, 0, 30))
    hd.box((-2, 39.6, -2), (3, 1, 3), cap); hd.box((-2, 38.8, -2), (1, 1, 1), fungus, glow=True)
    for side, sx in (("l", 1), ("r", -1)):
        a = b.bone(f"arm_{side}", (sx * 5.6, 30, 0)); a.box((sx * 6.2, 24, 0), (3, 12, 3), suit); a.box((sx * 6.2, 17.6, 0), (3.4, 2, 3.4), dk)
        l = m.bone(f"leg_{side}", (sx * 2.4, 20, 0)); l.box((sx * 2.4, 11, 0), (3.6, 18, 3.6), suit); l.box((sx * 2.4, 1, -0.6), (4, 2, 5), dk)
    m.by["arm_l"].rot = m.by["arm_l"].rot + [-70, 0, 0]; m.by["arm_r"].rot = m.by["arm_r"].rot + [-75, 0, 0]       # zombie reach
    humanoid(m, T=1.3, amp=20)
    return m

# ====================================================================== CITADEL SENTINEL (guardian robot)
def sentinel():
    m = Model("moon_sentinel", seed=157)
    pl = metal((206, 210, 220)); dk = metal((64, 68, 80)); vis = glow((90, 240, 255)); blade = glow((140, 250, 255))
    b = m.bone("body", (0, 30, 0))
    b.box((0, 36, 0), (14, 13, 8), pl)
    b.box((0, 36, -4.2), (6, 6, 0.6), vis, glow=True)                       # power core
    b.box((0, 28, 0), (10, 4, 6), dk)
    for sx in (-1, 1): b.box((sx * 9, 42, 0), (6, 4, 9), pl, rot=(0, 0, sx * -12))       # shoulder plates
    hd = b.bone("head", (0, 43, 0))
    hd.box((0, 46.5, 0), (7, 7, 7), pl)
    hd.box((0, 47, -3.7), (6, 1.4, 0.5), vis, glow=True)                    # visor
    hd.box((0, 51, 0.5), (1.6, 3, 5), dk)                                   # crest
    for side, sx in (("l", 1), ("r", -1)):
        a = b.bone(f"arm_{side}", (sx * 8.5, 40, 0)); a.box((sx * 9.5, 33, 0), (4, 13, 4), dk); a.box((sx * 9.5, 30, 0), (4.6, 5, 4.6), pl)
        if sx < 0:
            a.box((sx * 9.5, 20, -2), (1, 18, 2.6), blade, glow=True)       # energy blade
            a.box((sx * 9.5, 26.8, 0), (3, 2, 4), dk)
        else:
            a.box((sx * 11.6, 31, -1), (1.2, 12, 10), pl)                   # shield
        l = m.bone(f"leg_{side}", (sx * 3.6, 27, 0)); l.box((sx * 3.8, 19, 0), (5, 14, 5), dk); l.box((sx * 3.8, 13, -0.5), (5.6, 6, 5.6), pl)
        l.box((sx * 3.8, 5, 0), (4.4, 10, 4.4), dk); l.box((sx * 3.8, 1, -1), (5.6, 2, 8), pl)
    humanoid(m, T=1.2, amp=22)
    m.anims["attack.swing"] = m.anim("attack.slash", 0.7, False, arm_r=[(0, Z0), (0.25, (140, 0, 40)), (0.4, (20, 0, -30)), (0.7, Z0)],
                                     body=[(0, Z0), (0.25, (0, 25, 0)), (0.4, (0, -25, 0)), (0.7, Z0)])
    return m

# ====================================================================== PHASE WRAITH
def wraith():
    m = Model("moon_wraith", seed=163)
    cloak = Fur((60, 30, 90), back=(40, 18, 64), belly=(80, 44, 120), strand=0.5, light=1.2, tip=(150, 90, 230))
    eye = glow((230, 140, 255)); claw = Paint((200, 190, 220), noise=0.04)
    b = m.bone("body", (0, 12, 0))
    b.box((0, 18, 0), (10, 12, 7), cloak)
    hd = b.bone("head", (0, 24, -0.5))
    hd.box((0, 27.6, -0.5), (8, 8, 8), cloak)
    hd.box((0, 27, -4.6), (6, 5, 0.4), Paint((8, 4, 14), noise=0))         # dark hood opening
    for sx in (-1, 1): hd.box((sx * 1.6, 27.6, -4.9), (1.2, 0.8, 0.3), eye, glow=True)
    prev = b
    for j in range(4):                                                      # ghostly trailing tail
        t = prev.bone(f"tail{j}", (0, 12 - j * 4, 0.5 + j)); t.box((0, 10 - j * 4, 0.5 + j), (8 - j * 1.6, 4, 6 - j), cloak)
        prev = t
    for side, sx in (("l", 1), ("r", -1)):
        a = b.bone(f"arm_{side}", (sx * 5.5, 22, 0)); a.box((sx * 6.2, 16, -1), (3, 12, 3), cloak)
        for k in range(3): a.box((sx * (5.4 + k * 0.8), 9, -2 + k * 0.6), (0.5, 3.6, 0.5), claw)
    tr = {f"tail{j}": cyc(2.0, 8, lambda p, j=j: (10 * S2(TAU * (p - j * 0.2)), 0, 8 * math.cos(TAU * (p - j * 0.2)))) for j in range(4)}
    tr["body__pos"] = cyc(2.0, 8, lambda p: (0, 1.2 * S2(TAU * p), 0))
    tr["arm_l"] = cyc(2.0, 8, lambda p: (-20 + 8 * S2(TAU * p), 0, -10)); tr["arm_r"] = cyc(2.0, 8, lambda p: (-20 + 8 * S2(TAU * p + 1), 0, 10))
    m.anim("misc.idle", 2.0, True, **tr)
    m.anim("move.walk", 1.0, True, **{**{k: [(t / 2, v) for t, v in fr] for k, fr in tr.items()}, "body": [(0, (-20, 0, 0))]})
    m.anim("attack.swing", 0.5, False, arm_l=[(0, Z0), (0.15, (150, 0, -20)), (0.3, (10, 0, 20)), (0.5, Z0)],
           arm_r=[(0, Z0), (0.2, (150, 0, 20)), (0.35, (10, 0, -20)), (0.5, Z0)], body=[(0, Z0), (0.2, (-15, 0, 0)), (0.5, Z0)])
    return m

ALL = {"mite": mite, "crawler": crawler, "stalker": stalker, "drifter": drifter, "golem": golem, "mooncalf": mooncalf, "selenite": selenite,
       "spitter": spitter, "brute": brute, "mdrone": mdrone, "miner": miner, "sentinel": sentinel, "wraith": wraith}

if __name__ == "__main__":
    out = sys.argv[1]
    for n in (sys.argv[2:] or list(ALL)):
        m = ALL[n]()
        m.export(out, tex_w=512, density=2, yoff=-ATT[n] * 16)
        print(n, len(m.bones), "bones", sum(len(b.cubes) for b in m.bones), "cubes", sorted(m.anims))
