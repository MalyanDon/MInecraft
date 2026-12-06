"""Boss rigs for the Moon pack (Stage F) - menacing, detailed block_display rigs.
Model space: blocks, origin at the boss's feet centre, +z = forward, +y up.
Part = box with centre c, size s and its own rotation qb (quaternion), block state, optional group, glow flag.
Pose = {group: (pivot, axis, angle_deg, translate)} applied on top of the part's own rotation."""
import math, random

# ------------------------------------------------------------------ quaternions
def q_axis(axis, deg):
    ax, ay, az = axis; n = math.sqrt(ax * ax + ay * ay + az * az) or 1.0
    h = math.radians(deg) / 2; s = math.sin(h)
    return (ax / n * s, ay / n * s, az / n * s, math.cos(h))
def q_mul(a, b):
    ax, ay, az, aw = a; bx, by, bz, bw = b
    return (aw * bx + ax * bw + ay * bz - az * by, aw * by - ax * bz + ay * bw + az * bx,
            aw * bz + ax * by - ay * bx + az * bw, aw * bw - ax * bx - ay * by - az * bz)
def q_rot(q, v):
    x, y, z, w = q
    t = (2 * (y * v[2] - z * v[1]), 2 * (z * v[0] - x * v[2]), 2 * (x * v[1] - y * v[0]))
    return (v[0] + w * t[0] + (y * t[2] - z * t[1]), v[1] + w * t[1] + (z * t[0] - x * t[2]), v[2] + w * t[2] + (x * t[1] - y * t[0]))
def q_from_to(u, v):
    nu = math.sqrt(sum(a * a for a in u)); nv = math.sqrt(sum(a * a for a in v))
    u = [a / nu for a in u]; v = [a / nv for a in v]
    d = sum(a * b for a, b in zip(u, v))
    if d > 0.99999: return (0.0, 0.0, 0.0, 1.0)
    if d < -0.99999: return (1.0, 0.0, 0.0, 0.0)
    ax = (u[1] * v[2] - u[2] * v[1], u[2] * v[0] - u[0] * v[2], u[0] * v[1] - u[1] * v[0])
    return q_axis(ax, math.degrees(math.acos(d)))
I = (0.0, 0.0, 0.0, 1.0)
def Q(*rots):
    """compose rotations given as (axis, deg) applied left to right"""
    q = I
    for ax, dg in rots: q = q_mul(q_axis(ax, dg), q)
    return q
X, Y, Z = (1, 0, 0), (0, 1, 0), (0, 0, 1)

class Rig:
    def __init__(self, name, height):
        self.name, self.height, self.parts, self.poses = name, height, [], {}
    def add(self, block, c, s, q=I, g=None, glow=False):
        self.parts.append(dict(block=block, c=tuple(c), s=tuple(s), q=q, g=g, glow=glow)); return self
    def seg(self, block, a, b, w, d=None, g=None, glow=False, roll=0):
        """box stretched from point a to point b (thickness w x d)"""
        d = w if d is None else d
        v = (b[0] - a[0], b[1] - a[1], b[2] - a[2]); L = math.sqrt(sum(x * x for x in v))
        q = q_from_to((0, 1, 0), v)
        if roll: q = q_mul(q, q_axis((0, 1, 0), roll))
        return self.add(block, ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2, (a[2] + b[2]) / 2), (w, L, d), q, g, glow)
    def spike(self, block, base, tip, w, n=3, g=None, glow=False):
        """tapering spike made of n segments"""
        for i in range(n):
            f0, f1 = i / n, (i + 1) / n
            a = tuple(base[k] + (tip[k] - base[k]) * f0 for k in range(3)); b = tuple(base[k] + (tip[k] - base[k]) * f1 for k in range(3))
            self.seg(block, a, b, w * (1 - f0 * 0.75), g=g, glow=glow)
        return self
    def mirror(self, fn):
        for sx in (-1, 1): fn(sx)
        return self
    def pose(self, name, **groups): self.poses[name] = groups; return self

def transform(part, pose):
    """(translation, left_rotation, scale) for a part in a pose"""
    c, s, qb = part["c"], part["s"], part["q"]
    h = q_rot(qb, (s[0] / 2, s[1] / 2, s[2] / 2))
    t = (c[0] - h[0], c[1] - h[1], c[2] - h[2])
    g = part["g"]
    if not pose or g is None or g not in pose: return t, qb, s
    pivot, axis, ang, mv = pose[g]
    q = q_axis(axis, ang) if ang else I
    r = q_rot(q, (t[0] - pivot[0], t[1] - pivot[1], t[2] - pivot[2]))
    return (pivot[0] + r[0] + mv[0], pivot[1] + r[1] + mv[1], pivot[2] + r[2] + mv[2]), q_mul(q, qb), s

def tsnbt(t, q, s, f=3):
    R = lambda v: f"{round(v, f)}f"
    return ("{left_rotation:[%s,%s,%s,%s],right_rotation:[0f,0f,0f,1f],translation:[%s,%s,%s],scale:[%s,%s,%s]}"
            % (R(q[0]), R(q[1]), R(q[2]), R(q[3]), R(t[0]), R(t[1]), R(t[2]), R(s[0]), R(s[1]), R(s[2])))

def animated_parts(rig):
    groups = {g for p in rig.poses.values() for g in p}
    return [i for i, p in enumerate(rig.parts) if p["g"] in groups]

def voxels(rig, pose=None, res=3):
    out = {}
    for p in rig.parts:
        t, q, s = transform(p, rig.poses.get(pose) if pose else None)
        nx, ny, nz = [max(1, int(round(v * res))) for v in s]
        for i in range(nx):
            for j in range(ny):
                for k in range(nz):
                    v = q_rot(q, ((i + 0.5) / nx * s[0], (j + 0.5) / ny * s[1], (k + 0.5) / nz * s[2]))
                    out[(int(math.floor((t[0] + v[0]) * res)), int(math.floor((t[1] + v[1]) * res)), int(math.floor((t[2] + v[2]) * res)))] = \
                        ("minecraft:" + p["block"].split("[")[0], {"glow": p["glow"]})
    return out

# =====================================================================================  HARVESTER PRIME
def harvester():
    r = Rig("harvester", 7)
    rnd = random.Random(11)
    # tank treads: belts of plates, sprockets, angled at front/back
    def tread(sx):
        x = sx * 2.9
        r.add("polished_deepslate", (x, 0.9, 0), (1.5, 1.4, 8.4))
        for k in range(9):
            z = -4.0 + k * 1.0
            r.add("blackstone" if k % 2 else "polished_blackstone", (x, 0.15, z), (1.7, 0.3, 0.7))
            r.add("blackstone" if k % 2 == 0 else "polished_blackstone", (x, 1.65, z), (1.7, 0.3, 0.7))
        for z, a in ((4.5, 40), (-4.5, -40)):
            r.add("polished_blackstone", (x, 0.9, z), (1.7, 1.5, 0.6), Q((X, a)))
        for z in (-3, -1, 1, 3):
            r.add("iron_block", (x + sx * 0.8, 0.9, z), (0.2, 0.9, 0.9), Q((X, 45)))
    r.mirror(tread)
    # hull (netherite core, grimy hazard plates)
    r.add("netherite_block", (0, 2.4, -0.4), (4.6, 1.6, 7.4))
    r.add("polished_deepslate", (0, 1.7, -0.4), (5.0, 0.4, 7.8))
    for k in range(7):
        z = -3.6 + k * 1.1
        for sx in (-1, 1):
            blk = ("yellow_concrete", "black_concrete", "blackstone")[0 if k % 2 == 0 else (1 if rnd.random() < 0.7 else 2)]
            r.add(blk, (sx * 2.45, 2.5, z), (0.25, 1.3, 1.05), Q((Z, sx * -12)))
    for k in range(4):                                                     # sloped roof plates
        r.add("polished_deepslate" if k % 2 else "deepslate_tiles", (0, 3.35 + k * 0.05, -3.4 + k * 1.2), (4.2, 0.3, 1.25), Q((X, -8)))
    # cab with dark glass and red sensor eyes
    r.add("netherite_block", (0, 3.9, 1.6), (3.0, 1.6, 2.2))
    r.add("tinted_glass", (0, 4.0, 2.75), (2.6, 0.8, 0.12), Q((X, -15)))
    for x in (-0.9, -0.3, 0.3, 0.9): r.add("redstone_block", (x, 4.05, 2.85), (0.28, 0.18, 0.08), Q((X, -15)), g="eyes", glow=True)
    r.add("iron_block", (0, 4.8, 1.4), (2.0, 0.2, 1.4))
    r.add("lightning_rod", (1.2, 5.3, 1.2), (0.15, 0.9, 0.15))
    # exhaust stacks with glowing magma, angled back
    for x in (-1.6, -0.5, 0.6):
        r.seg("netherite_block", (x, 3.2, -3.0), (x, 6.0, -3.8), 0.55)
        r.add("magma_block", (x, 6.05, -3.85), (0.5, 0.3, 0.5), Q((X, -16)), g="vent", glow=True)
    # He-3 tanks and pipes
    for sx in (-1, 1):
        r.seg("iron_block", (sx * 1.7, 3.4, -1.6), (sx * 1.7, 3.4, 0.3), 0.8)
        r.add("cyan_stained_glass", (sx * 1.7, 3.4, -0.65), (0.6, 0.6, 0.6), g="vent", glow=True)
        r.seg("iron_chain", (sx * 1.3, 3.0, 0.4), (sx * 0.6, 2.4, 3.0), 0.12)
    # drill drum: radial blades + teeth, spins around +z
    piv = (0, 2.4, 3.8)
    r.add("netherite_block", (0, 2.4, 3.6), (2.2, 2.2, 1.2), g="drill")
    for k in range(8):
        a = k * 45
        r.add("polished_deepslate", (0, 2.4, 4.8), (0.5, 3.4, 2.0), Q((Z, a)), g="drill")
        for j, (rad, z) in enumerate(((1.45, 4.3), (1.25, 5.1), (0.9, 5.8))):
            ang = math.radians(a + 22 + j * 15)
            r.add("iron_block", (math.cos(ang) * rad, 2.4 + math.sin(ang) * rad, z), (0.35, 0.35, 0.55), Q((Z, a + 45), (X, 25)), g="drill")
    r.spike("iron_block", (0, 2.4, 5.6), (0, 2.4, 7.2), 0.9, n=3, g="drill")
    # hydraulic arms with three-finger claws
    def arm(sx):
        g = "arm_l" if sx < 0 else "arm_r"
        sh = (sx * 2.7, 3.0, 1.0); el = (sx * 3.4, 2.6, 3.2); wr = (sx * 2.8, 1.6, 4.6)
        r.seg("netherite_block", sh, el, 0.7, g=g)
        r.seg("polished_blackstone", el, wr, 0.55, g=g)
        r.seg("iron_block", (sh[0] - sx * 0.3, sh[1] - 0.4, sh[2]), (el[0] - sx * 0.3, el[1] - 0.5, el[2]), 0.18, g=g)   # piston
        r.add("yellow_concrete", el, (0.8, 0.8, 0.8), Q((Y, 45)), g=g)
        for f, dy in enumerate((-0.4, 0.0, 0.4)):
            r.spike("iron_block", wr, (wr[0] + sx * 0.4 * (f - 1), wr[1] + dy - 0.6, wr[2] + 1.2), 0.25, n=2, g=g)
    r.mirror(arm)
    r.pose("rest")
    r.pose("spin", drill=(piv, Z, 22.5, (0, 0, 0)))
    r.pose("charge", drill=(piv, Z, 45, (0, -0.3, 0.9)), arm_l=((-2.7, 3.0, 1.0), Y, 30, (0, 0, 0)), arm_r=((2.7, 3.0, 1.0), Y, -30, (0, 0, 0)), eyes=((0, 4, 2.8), Y, 0, (0, 0, 0.05)))
    r.pose("sweep", arm_l=((-2.7, 3.0, 1.0), Y, -65, (0, 0.4, 0)), arm_r=((2.7, 3.0, 1.0), Y, 65, (0, 0.4, 0)), drill=(piv, X, -20, (0, 0.6, 0)))
    r.pose("vent", vent=((0, 6, -3.8), Y, 0, (0, 0.5, 0)), arm_l=((-2.7, 3.0, 1.0), Z, -25, (0, 0, 0)), arm_r=((2.7, 3.0, 1.0), Z, 25, (0, 0, 0)))
    r.pose("dead", drill=(piv, X, 40, (0, -1.4, 0.3)), arm_l=((-2.7, 3.0, 1.0), Z, 70, (0, -1.4, 0)), arm_r=((2.7, 3.0, 1.0), Z, -70, (0, -1.4, 0)),
           vent=((0, 6, -3.8), X, 30, (0, -2, 0)), eyes=((0, 4, 2.8), Y, 0, (0, -0.5, 0)))
    return r

# =====================================================================================  THE GRAND LUNAR
def grand_lunar():
    r = Rig("grand_lunar", 10)
    # throne of black stone with spikes
    r.add("polished_blackstone_bricks", (0, 0.5, -0.6), (5.6, 1.0, 4.8))
    r.add("gilded_blackstone", (0, 1.15, -0.6), (4.4, 0.3, 3.8))
    r.add("polished_blackstone_bricks", (0, 2.6, -2.8), (5.0, 3.2, 0.8))
    for k, x in enumerate((-2.4, -1.2, 0, 1.2, 2.4)):
        r.spike("blackstone", (x, 4.1, -2.8), (x * 1.2, 6.4 + (1.0 if k == 2 else 0.4 * (k % 2)), -3.4), 0.6, n=3)
    # six spindly legs gripping the throne
    for sx in (-1, 1):
        for k, z in enumerate((-1.3, 0.0, 1.3)):
            hip = (sx * 0.9, 2.6, z); knee = (sx * 2.6, 3.4, z * 1.4); foot = (sx * 2.9, 1.1, z * 1.6 + 0.3)
            r.seg("polished_deepslate", hip, knee, 0.32, g="legs")
            r.seg("deepslate_tiles", knee, foot, 0.26, g="legs")
            r.spike("obsidian", foot, (foot[0] + sx * 0.3, 0.9, foot[2] + 0.5), 0.2, n=2, g="legs")
    # many-segmented thorax (stacked chitin plates)
    for k in range(6):
        w = 2.4 - abs(k - 2.2) * 0.35
        r.add("obsidian" if k % 2 else "polished_blackstone", (0, 2.0 + k * 0.42, 0.15 * k), (w, 0.45, w * 0.8), Q((X, -10)))
    r.add("dark_prismarine", (0, 4.6, 0.8), (1.0, 0.8, 1.0))
    # bloated cranium crown: layered dark plates with glowing psionic veins
    for k, (y, w, d) in enumerate(((5.6, 3.8, 3.4), (6.4, 4.8, 4.2), (7.3, 5.2, 4.6), (8.2, 4.6, 4.0), (8.9, 3.4, 3.0), (9.4, 2.0, 1.8))):
        r.add("polished_blackstone" if k % 2 else "blackstone", (0, y, 0.6), (w, 0.95, d), g="brain")
    for k in range(9):
        ang = k * 40
        rr = 2.45
        r.add("amethyst_block", (math.sin(math.radians(ang)) * rr, 7.6, 0.6 + math.cos(math.radians(ang)) * rr * 0.9), (0.18, 2.6, 0.18),
              Q((Z, 20 * math.cos(math.radians(ang))), (Y, ang)), g="brain", glow=True)
    for k in range(5):
        r.add("crying_obsidian", (-1.6 + k * 0.8, 9.0 + 0.3 * (k % 2), 0.6), (0.3, 0.3, 2.6), Q((Y, 15 * (k - 2))), g="brain", glow=True)
    for k, (x, y) in enumerate(((-1.4, 6.6), (1.4, 6.6), (-0.9, 7.2), (0.9, 7.2), (-1.7, 7.3), (1.7, 7.3))):   # compound eyes
        r.add("redstone_block", (x, y, 2.75), (0.55 if k < 2 else 0.35, 0.45 if k < 2 else 0.3, 0.2), Q((Y, -20 if x < 0 else 20)), g="brain", glow=True)
    # mandibles (jaw)
    for sx in (-1, 1):
        r.seg("obsidian", (sx * 0.6, 5.6, 2.2), (sx * 1.1, 4.8, 3.4), 0.3, g="jaw")
        r.spike("blackstone", (sx * 1.1, 4.8, 3.4), (sx * 0.3, 4.4, 4.0), 0.28, n=2, g="jaw")
    # four arms with scythe claws (glowing blade edges)
    def arm(sx, up, g):
        sh = (sx * 1.2, 4.2 if up else 3.4, 0.6); el = (sx * 2.6, 5.4 if up else 3.0, 1.8); hd = (sx * 2.2, 6.6 if up else 3.6, 3.4)
        r.seg("polished_deepslate", sh, el, 0.3, g=g); r.seg("deepslate_tiles", el, hd, 0.26, g=g)
        r.seg("blackstone", hd, (hd[0] - sx * 0.4, hd[1] - 1.8, hd[2] + 0.8), 0.22, d=0.6, g=g)
        r.seg("amethyst_block", (hd[0] - sx * 0.1, hd[1] - 0.2, hd[2] + 0.35), (hd[0] - sx * 0.5, hd[1] - 1.9, hd[2] + 1.05), 0.06, d=0.25, g=g, glow=True)
    for sx in (-1, 1):
        arm(sx, True, "arm_l" if sx < 0 else "arm_r"); arm(sx, False, "arm2_l" if sx < 0 else "arm2_r")
    sl, sr = (-1.2, 4.2, 0.6), (1.2, 4.2, 0.6)
    r.pose("rest").pose("pulse", brain=((0, 7.5, 0.6), Y, 0, (0, 0.3, 0)), jaw=((0, 5.6, 2.2), X, 15, (0, 0, 0)))
    r.pose("sweep", arm_l=(sl, Y, -80, (0, 0, 0)), arm_r=(sr, Y, 80, (0, 0, 0)), arm2_l=((-1.2, 3.4, 0.6), Y, -60, (0, 0, 0)), arm2_r=((1.2, 3.4, 0.6), Y, 60, (0, 0, 0)), jaw=((0, 5.6, 2.2), X, 25, (0, 0, 0)))
    r.pose("cast", brain=((0, 7.5, 0.6), X, -10, (0, 0.8, 0)), arm_l=(sl, Z, -55, (0, 0.5, 0)), arm_r=(sr, Z, 55, (0, 0.5, 0)), jaw=((0, 5.6, 2.2), X, 35, (0, 0, 0)))
    r.pose("dead", brain=((0, 5.6, 0.6), X, 30, (0, -3, 1.2)), legs=((0, 2.6, 0), Y, 0, (0, -1, 0)), arm_l=(sl, Z, 70, (0, -2, 0)), arm_r=(sr, Z, -70, (0, -2, 0)),
           arm2_l=((-1.2, 3.4, 0.6), Z, 70, (0, -1.5, 0)), arm2_r=((1.2, 3.4, 0.6), Z, -70, (0, -1.5, 0)), jaw=((0, 5.6, 2.2), X, 50, (0, -2.5, 1)))
    return r

# =====================================================================================  MONOLITH SENTINEL
def monolith():
    r = Rig("monolith", 12)
    rnd = random.Random(5)
    # the slab, 1:4:9, with fractured edges and a blazing eye
    r.add("obsidian", (0, 6.2, 0), (4.8, 10.8, 1.2), g="slab")
    r.add("black_concrete", (0, 6.2, 0), (4.6, 10.6, 1.26), g="slab")
    for k in range(10):
        y = 1.4 + k * 1.05
        sx = 1 if k % 2 else -1
        r.add("crying_obsidian" if k % 4 == 0 else "obsidian", (sx * 2.45, y, 0), (0.3, 0.9, 1.0), Q((Z, rnd.uniform(-25, 25))), g="slab", glow=k % 4 == 0)
    r.add("sea_lantern", (0, 8.0, 0.64), (0.9, 0.9, 0.1), g="eye", glow=True)
    r.add("light_blue_stained_glass", (0, 8.0, 0.7), (1.8, 0.35, 0.05), g="eye", glow=True)
    r.add("light_blue_stained_glass", (0, 8.0, 0.7), (0.35, 1.8, 0.05), g="eye", glow=True)
    for a in (0, 45, 90, 135):
        r.add("end_rod", (0, 8.0, 0.75), (0.08, 2.6, 0.04), Q((Z, a)), g="eye", glow=True)
    r.add("end_rod", (0, 1.2, 0.62), (0.06, 9.8, 0.02), g="slab", glow=True)
    # two rune rings at angles
    for ring, (tilt, rad, y, blk) in enumerate(((Q((X, 70), (Z, 15)), 4.4, 6.5, "crying_obsidian"), (Q((Z, 65), (X, -20)), 5.4, 6.0, "amethyst_block"))):
        for k in range(16):
            a = math.radians(k * 22.5)
            p = q_rot(tilt, (math.cos(a) * rad, 0, math.sin(a) * rad))
            r.add(blk, (p[0], y + p[1], p[2]), (0.5, 0.18, 0.9), q_mul(tilt, q_axis(Y, -k * 22.5)), g=f"ring{ring + 1}", glow=True)
    # fractured obsidian shards orbiting
    for k in range(22):
        a = rnd.uniform(0, 360); rad = rnd.uniform(3.2, 6.5); y = rnd.uniform(1.5, 11.5)
        sz = rnd.uniform(0.4, 1.3)
        r.add("obsidian" if k % 3 else "black_concrete", (math.cos(math.radians(a)) * rad, y, math.sin(math.radians(a)) * rad), (sz * 0.6, sz * 1.6, sz * 0.5),
              Q((X, rnd.uniform(0, 360)), (Y, rnd.uniform(0, 360)), (Z, rnd.uniform(0, 360))), g="frag")
    for k in range(5):                                                     # spikes hanging below
        a = math.radians(k * 72)
        r.spike("obsidian", (math.cos(a) * 1.2, 1.0, math.sin(a) * 0.4), (math.cos(a) * 1.6, -1.2, math.sin(a) * 0.6), 0.4, n=2, g="slab")
    c = (0, 6.2, 0)
    r.pose("rest")
    r.pose("spin", frag=(c, Y, 30, (0, 0, 0)), ring1=(c, Y, 25, (0, 0, 0)), ring2=(c, Y, -20, (0, 0, 0)))
    r.pose("spin2", frag=(c, Y, 60, (0, 0, 0)), ring1=(c, Y, 50, (0, 0, 0)), ring2=(c, Y, -40, (0, 0, 0)))
    r.pose("tilt", slab=(c, X, 18, (0, 0.6, 0)), eye=(c, X, 18, (0, 0.6, 0)), ring1=(c, X, -25, (0, 0, 0)), frag=(c, Y, 15, (0, 0, 0)))
    r.pose("open", frag=(c, Y, 20, (0, 1.2, 0)), ring1=(c, Y, 90, (0, 1.0, 0)), ring2=(c, Y, -90, (0, -1.0, 0)), eye=(c, Y, 0, (0, 0, 0.3)))
    r.pose("dead", slab=((0, 0, 0), X, 80, (0, -0.4, 0)), eye=((0, 0, 0), X, 80, (0, -0.4, 0)), frag=(c, Y, 0, (0, -5.5, 0)),
           ring1=(c, X, 90, (0, -5, 0)), ring2=(c, Z, 90, (0, -5, 0)))
    return r

# =====================================================================================  CITADEL WARDEN
def warden():
    r = Rig("warden", 7)
    D, T, O, B = "polished_deepslate", "deepslate_tiles", "obsidian", "polished_blackstone"
    def leg(sx):
        g = "leg_l" if sx < 0 else "leg_r"
        r.add(T, (sx * 0.6, 0.25, 0.15), (0.9, 0.5, 1.3), g=g)                       # sabaton
        r.seg(D, (sx * 0.6, 0.5, 0), (sx * 0.62, 1.6, 0.1), 0.75, g=g)
        r.add(O, (sx * 0.62, 1.7, 0.35), (0.65, 0.5, 0.35), Q((X, -20)), g=g)        # knee plate
        r.spike(O, (sx * 0.62, 1.8, 0.45), (sx * 0.7, 2.0, 1.0), 0.25, n=2, g=g)
        r.seg(D, (sx * 0.62, 1.8, 0.05), (sx * 0.55, 2.8, 0), 0.85, g=g)
        r.add(T, (sx * 0.95, 2.6, 0), (0.25, 0.9, 1.0), Q((Z, sx * -10)), g=g)
    r.mirror(leg)
    # torso: layered plates, glowing rune core
    r.add(B, (0, 3.0, 0), (1.9, 0.6, 1.2))
    for k in range(3): r.add(T if k % 2 else D, (0, 3.3 + k * 0.32, 0.1), (1.7 - k * 0.05, 0.3, 1.25), Q((X, -6)))
    r.add(D, (0, 4.6, 0), (2.4, 1.6, 1.4))
    r.add(O, (0, 4.7, 0.62), (1.8, 1.2, 0.2), Q((X, 8)))
    for sx in (-1, 1): r.add(T, (sx * 0.75, 4.6, 0.72), (0.7, 1.4, 0.15), Q((Y, sx * 25)))
    r.add("crying_obsidian", (0, 4.75, 0.78), (0.45, 0.6, 0.08), g="core", glow=True)
    # pauldrons: stacked, spiked
    for sx in (-1, 1):
        for k in range(3):
            r.add(O if k % 2 else T, (sx * (1.45 + k * 0.08), 5.45 - k * 0.3, 0), (1.1 - k * 0.1, 0.3, 1.5 - k * 0.1), Q((Z, sx * -(20 + k * 8))))
        r.spike(O, (sx * 1.6, 5.7, 0), (sx * 2.3, 6.6, -0.2), 0.35, n=3)
    # horned helm with glowing visor slit
    r.add(O, (0, 6.0, 0.05), (1.0, 1.1, 1.05), g="head")
    r.add(D, (0, 6.6, 0.0), (1.1, 0.25, 1.15), g="head")
    r.add("sea_lantern", (0, 6.05, 0.58), (0.75, 0.1, 0.04), g="head", glow=True)
    r.add(T, (0, 5.75, 0.6), (0.9, 0.35, 0.1), Q((X, -20)), g="head")
    for sx in (-1, 1):
        a = (sx * 0.5, 6.4, 0); b = (sx * 1.2, 6.9, -0.2); c = (sx * 1.4, 7.6, -0.6); d = (sx * 1.2, 8.1, -1.1)
        r.seg(B, a, b, 0.32, g="head"); r.seg(B, b, c, 0.26, g="head"); r.seg("blackstone", c, d, 0.18, g="head")
    # tattered cape strips
    for k in range(7):
        x = -1.0 + k * 0.33
        L = 3.0 + (0.8 if k % 2 else 0) - (0.6 if k in (0, 6) else 0)
        r.add("black_wool" if k % 3 else "purple_wool", (x, 5.2 - L / 2, -0.85 - L * 0.06), (0.32, L, 0.08), Q((X, 6 + k % 3 * 3), (Z, (k - 3) * 2)), g="cape")
    # right arm + halberd (glowing edge)
    sh = (1.5, 5.0, 0)
    def rarm():
        r.seg(D, sh, (1.6, 3.9, 0.3), 0.55, g="arm_r"); r.seg(T, (1.6, 3.9, 0.3), (1.6, 3.2, 0.9), 0.5, g="arm_r")
        r.seg("netherite_block", (1.6, -0.2, 1.2), (1.6, 7.2, 0.8), 0.22, g="arm_r")
        r.add("iron_block", (1.6, 6.3, 1.45), (0.12, 1.4, 1.1), Q((X, -5)), g="arm_r")
        r.add("amethyst_block", (1.6, 6.3, 2.05), (0.1, 1.5, 0.12), Q((X, -5)), g="arm_r", glow=True)
        r.spike("iron_block", (1.6, 7.0, 0.85), (1.6, 8.3, 0.75), 0.3, n=3, g="arm_r")
        r.spike("polished_blackstone", (1.6, 6.3, 0.75), (1.6, 6.6, -0.3), 0.25, n=2, g="arm_r")
    rarm()
    # left arm + tower shield with glowing sigil
    sl = (-1.5, 5.0, 0)
    r.seg(D, sl, (-1.7, 3.9, 0.3), 0.55, g="arm_l"); r.seg(T, (-1.7, 3.9, 0.3), (-1.8, 3.4, 0.9), 0.5, g="arm_l")
    r.add(T, (-2.2, 3.2, 0.95), (0.25, 3.6, 2.0), g="arm_l")
    r.add(O, (-2.32, 3.2, 0.95), (0.08, 3.8, 2.2), g="arm_l")
    r.add("crying_obsidian", (-2.38, 3.5, 0.95), (0.06, 1.2, 0.25), g="arm_l", glow=True)
    r.add("crying_obsidian", (-2.38, 3.7, 0.95), (0.06, 0.25, 1.0), g="arm_l", glow=True)
    r.spike(O, (-2.3, 5.1, 0.95), (-2.35, 5.9, 1.0), 0.3, n=2, g="arm_l")
    r.pose("rest")
    r.pose("cleave", arm_r=(sh, X, -125, (0, 0.2, 0)), head=((0, 5.8, 0), X, -8, (0, 0, 0)), cape=((0, 5.2, -0.8), X, 12, (0, 0, 0)))
    r.pose("strike", arm_r=(sh, X, 50, (0, -0.3, 0.6)), leg_r=((0.6, 2.8, 0), X, -22, (0, 0, 0)), head=((0, 5.8, 0), X, 12, (0, 0, 0.1)))
    r.pose("shield", arm_l=(sl, Y, -55, (0.9, 0, 0.8)), cape=((0, 5.2, -0.8), X, 18, (0, 0, 0)), core=((0, 4.7, 0.8), Y, 0, (0, 0, 0.05)))
    r.pose("bash", arm_l=(sl, Y, -70, (1.1, 0, 1.4)), leg_l=((-0.6, 2.8, 0), X, -28, (0, 0, 0)), cape=((0, 5.2, -0.8), X, 30, (0, 0, 0)))
    r.pose("dead", arm_r=(sh, Z, -80, (0, -1.6, 0)), arm_l=(sl, Z, 80, (0, -1.6, 0)), head=((0, 5.8, 0), X, 50, (0, -2.5, 0.5)),
           cape=((0, 5.2, -0.8), X, 70, (0, -1.5, 0)), core=((0, 4.7, 0.8), Y, 0, (0, -2, 0)))
    return r

# =====================================================================================  LUNAR COLOSSUS
def colossus():
    r = Rig("colossus", 16)
    rnd = random.Random(23)
    ROCK = ["basalt", "tuff", "polished_deepslate", "cobbled_deepslate", "blackstone", "deepslate_tiles"]
    def rock(): return rnd.choice(ROCK)
    # legs: thick, bowed
    def leg(sx):
        g = "leg_l" if sx < 0 else "leg_r"
        hip = (sx * 2.3, 5.4, -0.6); knee = (sx * 2.9, 2.8, 0.6); ank = (sx * 2.7, 0.8, 0.0)
        r.seg(rock(), hip, knee, 2.2, g=g); r.seg(rock(), knee, ank, 1.9, g=g)
        r.add("basalt", (sx * 2.7, 0.45, 0.5), (2.6, 0.9, 3.2), g=g)
        for k in range(3): r.spike("blackstone", (sx * 2.7 + (k - 1) * 0.8, 0.5, 1.9), (sx * 2.7 + (k - 1) * 1.0, 0.2, 2.8), 0.5, n=2, g=g)
        r.add("magma_block", ((hip[0] + knee[0]) / 2 + sx * 1.0, (hip[1] + knee[1]) / 2, (hip[2] + knee[2]) / 2), (0.15, 1.8, 0.3), Q((Z, sx * 12)), g=g, glow=True)
        r.spike("amethyst_block", knee, (knee[0] + sx * 0.6, knee[1] + 0.6, knee[2] + 1.6), 0.7, n=2, g=g, glow=True)
    r.mirror(leg)
    # hunched torso: forward-leaning boulder mass with glowing cracks
    lean = Q((X, 24))
    def T(p):  # rotate a torso-space point around the hips
        v = q_rot(lean, (p[0], p[1] - 5.6, p[2])); return (v[0], v[1] + 5.6, v[2])
    for (x, y, z, sx, sy, sz) in [(0, 6.4, 0, 6.6, 2.0, 4.0), (0, 8.2, 0.2, 7.6, 2.2, 4.4), (0, 10.2, 0.4, 8.6, 2.2, 4.6), (0, 11.9, 0.2, 9.4, 1.6, 4.4)]:
        r.add(rock(), T((x, y, z)), (sx, sy, sz), lean)
    for k in range(18):                                                     # rubble plates on the body
        x = rnd.uniform(-4, 4); y = rnd.uniform(6, 12); z = rnd.choice((-2.4, 2.5)) + rnd.uniform(-0.2, 0.2)
        r.add(rock(), T((x, y, z)), (rnd.uniform(1.0, 2.2), rnd.uniform(0.8, 1.6), 0.6), q_mul(lean, Q((Z, rnd.uniform(-25, 25)), (X, rnd.uniform(-10, 10)))))
    for k in range(8):                                                      # magma veins
        x = rnd.uniform(-3.5, 3.5); y = rnd.uniform(6.5, 11.5)
        r.add("magma_block", T((x, y, 2.62)), (0.14, rnd.uniform(1.2, 2.6), 0.08), q_mul(lean, Q((Z, rnd.uniform(-40, 40)))), g="veins", glow=True)
    # crystal heart (budding amethyst + magma core) in the chest
    r.add("magma_block", T((0, 9.0, 2.5)), (1.4, 1.4, 0.5), lean, g="core", glow=True)
    r.add("amethyst_block", T((0, 9.0, 2.75)), (2.2, 2.2, 0.3), q_mul(lean, Q((Z, 45))), g="core", glow=True)
    for a in (0, 90, 180, 270):
        r.spike("budding_amethyst", T((0, 9.0, 2.7)), T((1.7 * math.cos(math.radians(a)), 9.0 + 1.7 * math.sin(math.radians(a)), 3.4)), 0.5, n=2, g="core", glow=True)
    # crystal spines erupting from back and shoulders
    for k in range(14):
        x = rnd.uniform(-4.2, 4.2); y = rnd.uniform(9.5, 12.6)
        base = T((x, y, -2.0)); tip = T((x * 1.25, y + rnd.uniform(1.8, 3.6), -2.0 - rnd.uniform(1.5, 3.0)))
        r.spike("amethyst_block" if k % 3 else "budding_amethyst", base, tip, rnd.uniform(0.5, 0.9), n=2, g="crystal", glow=True)
    # skull head: brow, sockets, jaw - burning eyes
    hc = T((0, 13.2, 1.4))
    r.add("deepslate_tiles", hc, (2.8, 2.2, 2.6), lean, g="head")
    r.add("blackstone", (hc[0], hc[1] + 0.9, hc[2] + 0.7), (3.2, 0.6, 1.4), q_mul(lean, Q((X, -15))), g="head")
    for sx in (-1, 1):
        r.add("black_concrete", (hc[0] + sx * 0.7, hc[1] + 0.35, hc[2] + 1.25), (0.8, 0.6, 0.3), lean, g="head")
        r.add("shroomlight", (hc[0] + sx * 0.7, hc[1] + 0.35, hc[2] + 1.38), (0.45, 0.3, 0.1), lean, g="head", glow=True)
        r.spike("basalt", (hc[0] + sx * 1.2, hc[1] + 0.9, hc[2]), (hc[0] + sx * 2.2, hc[1] + 2.0, hc[2] - 1.0), 0.6, n=3, g="head")
    r.add("polished_blackstone", (hc[0], hc[1] - 1.1, hc[2] + 1.1), (2.2, 0.7, 1.6), lean, g="jaw")
    for k in range(4): r.add("calcite", (hc[0] - 0.75 + k * 0.5, hc[1] - 0.8, hc[2] + 1.9), (0.2, 0.35, 0.2), lean, g="jaw")
    # arms: huge, hanging to the ground, crystal-studded fists
    def arm(sx):
        g = "arm_l" if sx < 0 else "arm_r"
        sh = T((sx * 5.0, 11.6, 0.4)); el = (sx * 6.6, 6.4, 2.2); wr = (sx * 6.2, 2.4, 3.2)
        r.add(rock(), sh, (3.0, 2.6, 3.0), q_mul(lean, Q((Z, sx * -15))), g=g)
        r.seg(rock(), sh, el, 2.2, g=g); r.seg(rock(), el, wr, 2.0, g=g)
        r.add("magma_block", (sx * 6.9, 4.4, 2.8), (0.12, 2.2, 0.3), Q((Z, sx * 6)), g=g, glow=True)
        r.add("basalt", (wr[0], 1.3, wr[2] + 0.3), (2.8, 2.2, 2.8), g=g)                    # fist
        for k in range(4): r.add("polished_blackstone", (wr[0] - 0.9 + k * 0.6, 1.0, wr[2] + 1.75), (0.55, 0.7, 0.5), g=g)   # knuckles
        for k in range(3):
            r.spike("amethyst_block", (sx * 6.8 + sx * 0.2 * k, 5.6 - k * 1.2, 1.6), (sx * 8.0 + sx * 0.3 * k, 6.2 - k * 1.2, 0.6), 0.55, n=2, g=g, glow=True)
    r.mirror(arm)
    sl, sr = T((-5.0, 11.6, 0.4)), T((5.0, 11.6, 0.4))
    r.pose("rest")
    r.pose("raise", arm_l=(sl, X, -165, (0, 1.2, -1.0)), arm_r=(sr, X, -165, (0, 1.2, -1.0)), head=(hc, X, -18, (0, 0.3, -0.3)), jaw=(hc, X, -10, (0, -0.4, 0)))
    r.pose("slam", arm_l=(sl, X, -10, (0, -1.0, 2.4)), arm_r=(sr, X, -10, (0, -1.0, 2.4)), head=(hc, X, 20, (0, -0.6, 0.6)), jaw=(hc, X, 28, (0, -0.8, 0.4)))
    r.pose("throw", arm_r=(sr, X, -140, (0, 0.6, -0.6)), arm_l=(sl, Z, -25, (0, 0, 0)), head=(hc, Y, 15, (0, 0, 0)))
    r.pose("laser", head=(hc, X, 15, (0, -0.3, 0.6)), jaw=(hc, X, 35, (0, -0.9, 0.5)), core=((0, 9, 2.6), Y, 0, (0, 0, 0.6)),
           arm_l=(sl, Z, -40, (0, 0, 0)), arm_r=(sr, Z, 40, (0, 0, 0)))
    r.pose("shatter", crystal=((0, 12, -2), X, -25, (0, 2.0, -1.5)), core=((0, 9, 2.6), Y, 0, (0, 0, 1.4)), veins=((0, 9, 2.6), Y, 0, (0, 0, 0.2)),
           arm_l=(sl, Z, -70, (-1.6, 0, 0)), arm_r=(sr, Z, 70, (1.6, 0, 0)), jaw=(hc, X, 40, (0, -1, 0.5)))
    r.pose("step_l", leg_l=((-2.3, 5.4, -0.6), X, -16, (0, 0.5, 0)), arm_r=(sr, X, -12, (0, 0, 0)), arm_l=(sl, X, 8, (0, 0, 0)))
    r.pose("step_r", leg_r=((2.3, 5.4, -0.6), X, -16, (0, 0.5, 0)), arm_l=(sl, X, -12, (0, 0, 0)), arm_r=(sr, X, 8, (0, 0, 0)))
    r.pose("dead", arm_l=(sl, Z, -85, (-1.5, -7, 0)), arm_r=(sr, Z, 85, (1.5, -7, 0)), head=(hc, X, 45, (0, -10, 3)), jaw=(hc, X, 60, (0, -10.5, 3.2)),
           crystal=((0, 12, -2), X, 70, (0, -10, 1)), core=((0, 9, 2.6), X, 0, (0, -6, 0.5)), veins=((0, 9, 2.6), Y, 0, (0, -5, 0.3)))
    return r

# =====================================================================================  THORNHEART, THE ELDER ROOT (Overworld world boss)
def thornheart():
    r = Rig("thornheart", 9)
    W, Wd, M, L = "dark_oak_wood", "stripped_dark_oak_wood", "moss_block", "azalea_leaves"
    rnd = random.Random(31)
    # root-legs: thick gnarled roots spreading into the ground
    for sx in (-1, 1):
        g = "leg_l" if sx < 0 else "leg_r"
        hip = (sx * 1.0, 3.2, 0)
        knee = (sx * 1.7, 1.8, 0.5)
        r.seg(W, hip, knee, 1.0, g=g)
        r.seg(W, knee, (sx * 1.8, 0.2, 0.7), 0.9, g=g)
        for k in range(4):
            ang = math.radians(-60 + k * 40)
            r.seg("mangrove_roots", (sx * 1.8, 0.3, 0.7), (sx * 1.8 + math.sin(ang) * 1.4, 0.05, 0.7 + math.cos(ang) * 1.4), 0.3, g=g)
    # trunk torso, bark plates, moss
    r.add(W, (0, 4.6, 0), (2.6, 3.0, 2.0))
    for k in range(6):
        y = 3.4 + k * 0.5
        r.add(Wd if k % 2 else W, (0, y, 1.0), (2.2 - abs(k - 2.5) * 0.15, 0.45, 0.2), Q((X, 6)))
    r.add(M, (0, 6.1, -0.2), (2.9, 0.7, 2.3))
    for k in range(10):
        x = -1.3 + k * 0.29
        r.add("moss_carpet" if k % 2 else "hanging_roots", (x, 5.4 - (k % 3) * 0.3, -1.05), (0.3, 1.2 + (k % 3) * 0.4, 0.05), Q((X, 5)), g="moss")
    # glowing heartwood core (weak point look)
    r.add("shroomlight", (0, 4.6, 1.02), (0.7, 0.9, 0.1), g="core", glow=True)
    for sx in (-1, 1): r.add(Wd, (sx * 0.5, 4.6, 1.05), (0.2, 1.3, 0.12), Q((Z, sx * 15)))
    # head: knotted stump face, amber eyes, jaw of splinters
    r.add(W, (0, 7.2, 0.3), (1.8, 1.5, 1.6), g="head")
    r.add(Wd, (0, 6.5, 1.0), (1.4, 0.4, 0.6), Q((X, 20)), g="jaw")
    for k in range(5): r.spike("stripped_oak_wood", (-0.6 + k * 0.3, 6.45, 1.25), (-0.6 + k * 0.3, 6.0, 1.45), 0.12, n=2, g="jaw")
    for sx in (-1, 1):
        r.add("orange_concrete", (sx * 0.45, 7.35, 1.12), (0.3, 0.2, 0.06), g="head", glow=True)
        r.add("black_concrete", (sx * 0.45, 7.35, 1.14), (0.12, 0.12, 0.04), g="head")
        r.add(W, (sx * 0.45, 7.6, 1.1), (0.55, 0.15, 0.15), Q((Z, sx * -18)), g="head")
    # crown: branches and leaf masses with flowering azalea
    for k in range(7):
        ang = math.radians(k * 51)
        tip = (math.sin(ang) * 2.2, 9.3 + (k % 2) * 0.6, math.cos(ang) * 1.6 - 0.3)
        r.seg(W, (0, 7.8, 0.2), tip, 0.35, g="head")
        r.add(L if k % 3 else "flowering_azalea_leaves", tip, (1.4, 1.0, 1.4), Q((Y, k * 20)), g="head")
    # arms: great branch-limbs with thorn clusters and a root-fist
    for sx in (-1, 1):
        g = "arm_l" if sx < 0 else "arm_r"
        sh = (sx * 1.5, 5.6, 0)
        el = (sx * 2.8, 4.4, 0.8)
        wr = (sx * 3.1, 2.6, 1.6)
        r.seg(W, sh, el, 0.8, g=g)
        r.seg(W, el, wr, 0.7, g=g)
        r.add(Wd, wr, (1.3, 1.1, 1.3), Q((Y, 20)), g=g)
        for f in range(4):
            ang = math.radians(-50 + f * 33)
            r.spike(W, wr, (wr[0] + sx * 0.4 * math.sin(ang), wr[1] - 1.1, wr[2] + 0.9 * math.cos(ang)), 0.25, n=2, g=g)
        for t in range(5):
            a = (sh[0] + (el[0] - sh[0]) * t / 5, sh[1] + (el[1] - sh[1]) * t / 5, sh[2] + (el[2] - sh[2]) * t / 5)
            r.spike("pointed_dripstone", a, (a[0] + sx * 0.5, a[1] + 0.6, a[2] - 0.2), 0.14, n=2, g=g)
        r.add(L, (el[0], el[1] + 0.6, el[2]), (1.0, 0.7, 1.0), g=g)
    r.pose("rest")
    r.pose("slam", arm_l=((-1.5, 5.6, 0), X, -150, (0, 0.3, 0)), arm_r=((1.5, 5.6, 0), X, -150, (0, 0.3, 0)), head=((0, 6.6, 0), X, -12, (0, 0, 0)))
    r.pose("sweep", arm_r=((1.5, 5.6, 0), Y, 80, (0, 0.2, 0.4)), arm_l=((-1.5, 5.6, 0), Y, 40, (0, 0, 0)), head=((0, 6.6, 0), Y, 20, (0, 0, 0)))
    r.pose("cast", head=((0, 6.6, 0), X, -25, (0, 0.2, 0)), jaw=((0, 6.6, 0.8), X, 35, (0, -0.2, 0.1)), core=((0, 4.6, 1), Y, 0, (0, 0, 0.12)),
           arm_l=((-1.5, 5.6, 0), Z, 45, (0, 0, 0)), arm_r=((1.5, 5.6, 0), Z, -45, (0, 0, 0)), moss=((0, 5.4, -1), X, -20, (0, 0, 0)))
    r.pose("dead", head=((0, 6.6, 0), X, 60, (0, -3.0, 0.8)), arm_l=((-1.5, 5.6, 0), Z, -70, (0, -2.4, 0)), arm_r=((1.5, 5.6, 0), Z, 70, (0, -2.4, 0)),
           core=((0, 4.6, 1), Y, 0, (0, -2.5, 0)), jaw=((0, 6.6, 0.8), X, 80, (0, -3.0, 0.8)), moss=((0, 5.4, -1), X, 40, (0, -2.5, 0)))
    return r

# =====================================================================================  THE INFERNAL SOVEREIGN (Nether world boss, hovering)
def infernal():
    r = Rig("infernal", 9)
    BS, BB, MG, GB = "polished_blackstone", "polished_blackstone_bricks", "magma_block", "gilded_blackstone"
    # no legs: a tapering tail of burning rock that trails into embers
    for k in range(5):
        w = 1.6 - k * 0.28
        r.add(BS if k % 2 else MG, (0, 2.6 - k * 0.55, -0.1 * k), (w, 0.55, w), Q((Y, k * 18)), g="tail", glow=(k % 2 == 0))
    # torso: armoured chest plates over a molten core
    r.add(BB, (0, 4.2, 0), (2.8, 2.4, 1.6))
    r.add("shroomlight", (0, 4.3, 0.82), (1.0, 1.2, 0.1), g="core", glow=True)
    for sx in (-1, 1):
        r.add(GB, (sx * 0.85, 4.4, 0.85), (0.9, 1.9, 0.15), Q((Y, sx * 20)))
        r.add(BS, (sx * 1.25, 3.3, 0.6), (0.6, 0.6, 0.6), Q((Z, sx * 30)))
    for k in range(4): r.add(MG, (0, 3.2 + k * 0.05, 0.9 - k * 0.1), (2.2 - k * 0.4, 0.15, 0.1), glow=True)
    # pauldrons with horns
    for sx in (-1, 1):
        r.add(GB, (sx * 1.8, 5.5, 0), (1.3, 0.6, 1.5), Q((Z, sx * -18)))
        r.spike(BS, (sx * 2.0, 5.8, 0), (sx * 2.9, 7.2, -0.4), 0.45, n=3)
    # head: crowned skull of blackstone, burning eye sockets, crown of horns
    r.add(BS, (0, 6.3, 0.15), (1.2, 1.2, 1.2), g="head")
    r.add(BB, (0, 5.75, 0.55), (1.0, 0.3, 0.5), Q((X, 15)), g="head")
    for sx in (-1, 1): r.add("orange_concrete", (sx * 0.3, 6.4, 0.76), (0.28, 0.16, 0.04), g="head", glow=True)
    for k in range(7):
        ang = math.radians(-90 + k * 30)
        b = (math.sin(ang) * 0.6, 6.9, math.cos(ang) * 0.6 * 0.8 + 0.15)
        r.spike(GB if k % 2 else BS, b, (b[0] * 1.6, 8.0 + (0.5 if k == 3 else 0), b[2] * 1.3 - 0.2), 0.22, n=2, g="head")
    # arms raised with flaming fists
    for sx in (-1, 1):
        g = "arm_l" if sx < 0 else "arm_r"
        sh = (sx * 1.8, 5.2, 0); el = (sx * 2.7, 4.0, 0.6); fs = (sx * 2.9, 3.0, 1.4)
        r.seg(BS, sh, el, 0.7, g=g)
        r.seg(BB, el, fs, 0.6, g=g)
        r.add(MG, fs, (0.9, 0.9, 0.9), Q((Y, 45)), g=g, glow=True)
        r.add("orange_stained_glass", fs, (1.3, 1.3, 1.3), Q((Y, 20), (X, 20)), g=g, glow=True)
    # orbiting blaze-armour plates (spin pose rotates them)
    for k in range(8):
        a = k * 45
        rad = 3.6
        c = (math.sin(math.radians(a)) * rad, 4.4 + (0.6 if k % 2 else -0.6), math.cos(math.radians(a)) * rad)
        r.add(GB if k % 2 else MG, c, (0.25, 1.2, 0.7), Q((Y, a)), g="orbit", glow=(k % 2 == 0))
    r.pose("rest")
    r.pose("spin", orbit=((0, 4.4, 0), Y, 22.5, (0, 0, 0)))
    r.pose("cast", arm_l=((-1.8, 5.2, 0), X, -140, (0, 0.2, 0)), arm_r=((1.8, 5.2, 0), X, -140, (0, 0.2, 0)), head=((0, 6.0, 0), X, -20, (0, 0, 0)),
           core=((0, 4.3, 0.8), Y, 0, (0, 0, 0.15)), orbit=((0, 4.4, 0), Y, 45, (0, 0.6, 0)))
    r.pose("slam", arm_l=((-1.8, 5.2, 0), X, -60, (0, -0.4, 0.6)), arm_r=((1.8, 5.2, 0), X, -60, (0, -0.4, 0.6)), tail=((0, 2.6, 0), X, 20, (0, 0, 0)))
    r.pose("sweep", arm_r=((1.8, 5.2, 0), Y, 90, (0, 0.2, 0.6)), arm_l=((-1.8, 5.2, 0), Y, 30, (0, 0, 0)), orbit=((0, 4.4, 0), Y, -45, (0, 0, 0)))
    r.pose("dead", head=((0, 6.0, 0), X, 60, (0, -3.5, 0.8)), arm_l=((-1.8, 5.2, 0), Z, -80, (0, -3, 0)), arm_r=((1.8, 5.2, 0), Z, 80, (0, -3, 0)),
           orbit=((0, 4.4, 0), X, 90, (0, -3.8, 0)), core=((0, 4.3, 0.8), Y, 0, (0, -3, 0)), tail=((0, 2.6, 0), X, 70, (0, -1.5, 0)))
    return r

# =====================================================================================  THE PRIMORDIAL WORLDBREAKER (final world boss)
def primordial():
    r = Rig("primordial", 13)
    rnd = random.Random(47)
    REALMS = ["deepslate_tiles", "end_stone_bricks", "nether_bricks", "moss_block", "purpur_block", "blackstone", "calcite"]
    # legs: pillars of mixed realms
    for sx in (-1, 1):
        g = "leg_l" if sx < 0 else "leg_r"
        for k in range(5):
            r.add(REALMS[(k + (sx > 0)) % len(REALMS)], (sx * 1.6, 0.6 + k * 1.0, 0.1 * (k % 2)), (1.6 - k * 0.05, 1.0, 1.6), Q((Y, rnd.uniform(-12, 12))), g=g)
    # torso: stacked strata (each realm a layer) with a void rift down the middle
    for k in range(6):
        r.add(REALMS[k % len(REALMS)], (0, 5.6 + k * 0.75, 0), (4.4 - abs(k - 2.5) * 0.4, 0.75, 2.6), Q((Y, (k % 2) * 6 - 3)))
    r.add("crying_obsidian", (0, 7.4, 1.32), (0.5, 4.0, 0.1), g="core", glow=True)
    r.add("end_rod", (0, 7.4, 1.38), (0.12, 3.6, 0.05), g="core", glow=True)
    # shoulders: floating crystal masses
    for sx in (-1, 1):
        r.add("amethyst_block", (sx * 2.9, 9.8, 0), (1.6, 1.4, 1.6), Q((Y, 45), (X, 20)), glow=True)
        r.spike("amethyst_cluster", (sx * 3.0, 10.4, 0), (sx * 3.6, 12.0, -0.3), 0.5, n=2, glow=True)
    # head: a cracked stone mask with a single cosmic eye; halo of crystals
    r.add("deepslate_tiles", (0, 11.0, 0.2), (1.8, 1.8, 1.6), g="head")
    r.add("chiseled_deepslate", (0, 10.3, 0.85), (1.4, 0.4, 0.3), g="head")
    r.add("sea_lantern", (0, 11.15, 1.02), (0.7, 0.5, 0.08), g="head", glow=True)
    r.add("purple_concrete", (0, 11.15, 1.07), (0.25, 0.3, 0.04), g="head", glow=True)
    for k in range(12):
        a = math.radians(k * 30)
        r.add("amethyst_block" if k % 2 else "end_rod", (math.sin(a) * 2.2, 11.4 + math.cos(a) * 2.2, -0.6), (0.3, 0.7, 0.3), Q((Z, -k * 30)), g="halo", glow=True)
    # arms: right = realm hammer, left = rift claw
    sh_r, sh_l = (2.6, 9.0, 0), (-2.6, 9.0, 0)
    r.seg("nether_bricks", sh_r, (3.6, 7.0, 0.6), 1.0, g="arm_r")
    r.seg("blackstone", (3.6, 7.0, 0.6), (3.9, 5.0, 1.4), 0.9, g="arm_r")
    r.seg("netherite_block", (3.9, 5.0, 1.4), (3.9, 2.4, 2.4), 0.35, g="arm_r")
    r.add("obsidian", (3.9, 2.2, 2.5), (2.4, 1.6, 1.6), Q((X, 20)), g="arm_r")
    r.add("magma_block", (3.9, 2.2, 3.32), (1.8, 1.0, 0.1), Q((X, 20)), g="arm_r", glow=True)
    r.seg("end_stone_bricks", sh_l, (-3.6, 7.0, 0.6), 1.0, g="arm_l")
    r.seg("purpur_block", (-3.6, 7.0, 0.6), (-3.9, 5.2, 1.6), 0.85, g="arm_l")
    for f in range(4):
        ang = math.radians(-45 + f * 30)
        r.spike("crying_obsidian", (-3.9, 5.2, 1.6), (-3.9 + math.sin(ang) * 0.8, 4.0, 1.6 + math.cos(ang) * 1.6), 0.3, n=3, g="arm_l", glow=True)
    r.pose("rest")
    r.pose("slam", arm_r=(sh_r, X, -150, (0, 0.5, 0)), arm_l=(sh_l, X, -60, (0, 0, 0.4)), head=((0, 10.2, 0), X, -10, (0, 0, 0)))
    r.pose("sweep", arm_l=(sh_l, Y, -90, (0, 0.2, 0.8)), arm_r=(sh_r, Y, -30, (0, 0, 0)), halo=((0, 11.4, -0.6), Z, 60, (0, 0, 0)))
    r.pose("cast", arm_l=(sh_l, Z, 110, (0, 0.5, 0)), arm_r=(sh_r, Z, -110, (0, 0.5, 0)), head=((0, 10.2, 0), X, -25, (0, 0.2, 0)),
           halo=((0, 11.4, -0.6), Z, 90, (0, 0.6, 0)), core=((0, 7.4, 1.3), Y, 0, (0, 0, 0.2)))
    r.pose("spin", halo=((0, 11.4, -0.6), Z, 30, (0, 0, 0)))
    r.pose("dead", head=((0, 10.2, 0), X, 70, (0, -5, 1)), arm_l=(sh_l, Z, -60, (0, -4, 0)), arm_r=(sh_r, Z, 60, (0, -4, 0)),
           halo=((0, 11.4, -0.6), X, 90, (0, -6, 0)), core=((0, 7.4, 1.3), Y, 0, (0, -4, 0)))
    return r

RIGS = {"harvester": harvester, "grand_lunar": grand_lunar, "monolith": monolith, "warden": warden, "colossus": colossus,
        "thornheart": thornheart, "infernal": infernal, "primordial": primordial}
ATTACK_POSE = {"harvester": "charge", "grand_lunar": "cast", "monolith": "open", "warden": "cleave", "colossus": "slam",
               "thornheart": "slam", "infernal": "cast", "primordial": "slam"}
