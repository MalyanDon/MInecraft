"""Boss rigs for the Moon pack (Stage F): block_display part lists + poses.
Model space: blocks, origin at the boss's feet centre, +z = forward (the way the boss faces), +y up.
A part = axis-aligned box (min corner x,y,z; size sx,sy,sz) of one block state, optional group for posing.
Pose = {group: (pivot(x,y,z), axis(x,y,z), angle_deg, translate(x,y,z))} - applied to every part in that group."""
import math

class Rig:
    def __init__(self, name, height):
        self.name, self.height, self.parts, self.poses = name, height, [], {}
    def box(self, block, x, y, z, sx, sy, sz, group=None, glow=False):
        self.parts.append(dict(block=block, t=(x, y, z), s=(sx, sy, sz), g=group, glow=glow)); return self
    def cbox(self, block, cx, y, cz, sx, sy, sz, group=None, glow=False):       # centred in x/z
        return self.box(block, cx - sx / 2, y, cz - sz / 2, sx, sy, sz, group, glow)
    def pose(self, name, **groups): self.poses[name] = groups; return self

# ------------------------------------------------------------------ quaternion helpers
def q_axis(axis, deg):
    ax, ay, az = axis; n = math.sqrt(ax * ax + ay * ay + az * az) or 1
    h = math.radians(deg) / 2; s = math.sin(h)
    return (ax / n * s, ay / n * s, az / n * s, math.cos(h))
def q_rot(q, v):
    x, y, z, w = q; vx, vy, vz = v
    # v' = q v q*
    ix = w * vx + y * vz - z * vy; iy = w * vy + z * vx - x * vz; iz = w * vz + x * vy - y * vx; iw = -x * vx - y * vy - z * vz
    return (ix * w + iw * -x + iy * -z - iz * -y, iy * w + iw * -y + iz * -x - ix * -z, iz * w + iw * -z + ix * -y - iy * -x)

def transform(part, pose):
    """(translation, left_rotation quaternion, scale) of a part in a pose"""
    t, s = part["t"], part["s"]
    g = part["g"]
    if not pose or g is None or g not in pose: return t, (0, 0, 0, 1), s
    pivot, axis, ang, mv = pose[g]
    q = q_axis(axis, ang) if ang else (0, 0, 0, 1)
    rel = (t[0] - pivot[0], t[1] - pivot[1], t[2] - pivot[2])
    r = q_rot(q, rel)
    return (pivot[0] + r[0] + mv[0], pivot[1] + r[1] + mv[1], pivot[2] + r[2] + mv[2]), q, s

def tsnbt(t, q, s, f=3):
    R = lambda v: f"{round(v, f)}f"
    return ("{left_rotation:[%s,%s,%s,%s],right_rotation:[0f,0f,0f,1f],translation:[%s,%s,%s],scale:[%s,%s,%s]}"
            % (R(q[0]), R(q[1]), R(q[2]), R(q[3]), R(t[0]), R(t[1]), R(t[2]), R(s[0]), R(s[1]), R(s[2])))

def animated_parts(rig):
    groups = {g for p in rig.poses.values() for g in p}
    return [i for i, p in enumerate(rig.parts) if p["g"] in groups]

def voxels(rig, pose=None, res=2):
    """rasterise for previews: {(x,y,z) in 1/res blocks: ("minecraft:block", {})}"""
    out = {}
    for p in rig.parts:
        t, q, s = transform(p, rig.poses.get(pose) if pose else None)
        nx, ny, nz = [max(1, int(round(v * res))) for v in s]
        for i in range(nx):
            for j in range(ny):
                for k in range(nz):
                    local = ((i + 0.5) / res, (j + 0.5) / res, (k + 0.5) / res)
                    v = q_rot(q, local)
                    out[(int(math.floor((t[0] + v[0]) * res)), int(math.floor((t[1] + v[1]) * res)), int(math.floor((t[2] + v[2]) * res)))] = ("minecraft:" + p["block"].split("[")[0], {})
    return out

# =====================================================================================  the rigs
def harvester():
    r = Rig("harvester", 6)
    Y, K, I, G = "yellow_concrete", "black_concrete", "iron_block", "gray_concrete"
    for sx in (-1, 1):                                                      # tank treads + wheels
        r.box(K, sx * 2.2 - (1.4 if sx < 0 else 0), 0, -3.6, 1.4, 1.3, 7.2)
        for z in (-3, -1, 1, 3): r.box("polished_deepslate", sx * 2.2 - (1.5 if sx < 0 else -0.1) + (0 if sx < 0 else -0.2), 0.25, z - 0.4, 1.6, 0.8, 0.8)
    r.box(Y, -2.2, 1.2, -3.2, 4.4, 1.8, 6.0)                                 # hull
    for i in range(6): r.box(K if i % 2 else Y, -2.25, 1.3, -3.0 + i, 0.1, 0.4, 1.0)   # hazard stripes left
    for i in range(6): r.box(K if i % 2 else Y, 2.15, 1.3, -3.0 + i, 0.1, 0.4, 1.0)
    r.box(G, -1.6, 3.0, -2.8, 3.2, 1.4, 2.6)                                 # cab
    r.box("light_blue_stained_glass", -1.4, 3.3, -0.25, 2.8, 0.9, 0.1, glow=True)
    r.box("redstone_lamp[lit=true]", -1.5, 4.4, -2.0, 0.5, 0.4, 0.5, "light", glow=True)
    r.box("redstone_lamp[lit=true]", 1.0, 4.4, -2.0, 0.5, 0.4, 0.5, "light", glow=True)
    for sx in (-1.2, 0.6): r.box("polished_blackstone", sx, 4.4, -3.0, 0.6, 1.8, 0.6)   # exhaust stacks
    r.box("cyan_stained_glass", -1.9, 3.0, -0.2, 1.0, 1.2, 1.0, glow=True)    # He-3 tanks
    r.box("cyan_stained_glass", 0.9, 3.0, -0.2, 1.0, 1.2, 1.0, glow=True)
    # drill: stacked cones on an arm, spins (two poses)
    r.box(I, -0.8, 1.6, 2.8, 1.6, 1.2, 1.0, "drill")
    for k, (w, d) in enumerate([(1.8, 0.7), (1.4, 0.7), (1.0, 0.7), (0.6, 0.6), (0.25, 0.5)]):
        r.box("iron_block" if k % 2 == 0 else "polished_deepslate", -w / 2, 2.2 - w / 2, 3.8 + k * 0.7, w, w, d, "drill")
    # grabber arms
    for sx in (-1, 1):
        r.box(G, sx * 2.6 - 0.3, 2.2, 0.5, 0.6, 0.6, 2.4, "arm_l" if sx < 0 else "arm_r")
        r.box(I, sx * 2.6 - 0.4, 1.6, 2.7, 0.8, 1.2, 0.4, "arm_l" if sx < 0 else "arm_r")
    piv = (0, 2.2, 3.0)
    r.pose("rest").pose("spin", drill=(piv, (0, 0, 1), 45, (0, 0, 0)))
    r.pose("charge", drill=(piv, (0, 0, 1), 0, (0, -0.3, 0.8)), arm_l=((-2.6, 2.5, 0.5), (0, 1, 0), 25, (0, 0, 0)), arm_r=((2.6, 2.5, 0.5), (0, 1, 0), -25, (0, 0, 0)))
    r.pose("sweep", arm_l=((-2.6, 2.5, 0.5), (0, 1, 0), -50, (0, 0, 0)), arm_r=((2.6, 2.5, 0.5), (0, 1, 0), 50, (0, 0, 0)), drill=(piv, (1, 0, 0), -15, (0, 0, 0)))
    r.pose("vent", light=((0, 4.5, -2), (0, 1, 0), 0, (0, 0.4, 0)))
    r.pose("dead", drill=(piv, (1, 0, 0), 35, (0, -1.2, 0)), arm_l=((-2.6, 2.5, 0.5), (0, 0, 1), 60, (0, -1, 0)), arm_r=((2.6, 2.5, 0.5), (0, 0, 1), -60, (0, -1, 0)))
    return r

def grand_lunar():
    r = Rig("grand_lunar", 8)
    # throne-carrier legs (insect), small body, colossal pulsing brain-case (H.G. Wells)
    for sx in (-1, 1):
        for z in (-1.4, 0, 1.4):
            r.box("black_terracotta", sx * 1.4 - 0.15, 0, z - 0.15, 0.3, 1.6, 0.3, "legs")
            r.box("black_terracotta", sx * 1.1 - 0.4 * (sx < 0), 1.5, z - 0.15, 0.7, 0.3, 0.3, "legs")
    r.cbox("magenta_terracotta", 0, 1.6, 0, 2.2, 1.6, 1.8)                    # thorax
    r.cbox("black_terracotta", 0, 3.1, 0.3, 1.0, 0.9, 1.0)                    # neck
    r.cbox("pink_concrete", 0, 3.6, 0, 4.6, 3.2, 4.2, "brain")                # brain case
    r.cbox("pink_terracotta", 0, 4.0, 0, 5.0, 2.4, 3.6, "brain")
    r.cbox("pink_terracotta", 0, 4.4, 0, 3.6, 2.2, 4.8, "brain")
    for k in range(5): r.cbox("magenta_glazed_terracotta", -1.8 + k * 0.9, 6.7, 0, 0.3, 0.2, 4.4, "brain", glow=True)   # veins
    r.cbox("shroomlight", 0, 5.0, 2.45, 0.6, 0.6, 0.15, "brain", glow=True)   # eye
    r.cbox("shroomlight", -1.1, 4.4, 2.3, 0.4, 0.4, 0.15, "brain", glow=True)
    r.cbox("shroomlight", 1.1, 4.4, 2.3, 0.4, 0.4, 0.15, "brain", glow=True)
    for sx in (-1, 1):                                                         # scythe arms + mandibles
        r.box("black_terracotta", sx * 1.4 - 0.2, 2.4, 0.2, 0.4, 0.4, 1.8, "arm_l" if sx < 0 else "arm_r")
        r.box("amethyst_block", sx * 1.4 - 0.1, 1.6, 1.8, 0.2, 1.2, 0.9, "arm_l" if sx < 0 else "arm_r", glow=True)
        r.box("black_terracotta", sx * 0.4 - 0.1, 3.2, 0.9, 0.2, 0.3, 0.6, "jaw")
    r.pose("rest").pose("pulse", brain=((0, 5, 0), (0, 1, 0), 0, (0, 0.25, 0)))
    r.pose("sweep", arm_l=((-1.4, 2.6, 0.2), (0, 1, 0), -70, (0, 0, 0)), arm_r=((1.4, 2.6, 0.2), (0, 1, 0), 70, (0, 0, 0)))
    r.pose("cast", brain=((0, 5, 0), (1, 0, 0), -12, (0, 0.6, 0)), arm_l=((-1.4, 2.6, 0.2), (0, 0, 1), 50, (0, 0, 0)), arm_r=((1.4, 2.6, 0.2), (0, 0, 1), -50, (0, 0, 0)))
    r.pose("dead", brain=((0, 3.6, 0), (1, 0, 0), 25, (0, -2.2, 0.6)), legs=((0, 0, 0), (0, 1, 0), 0, (0, -0.8, 0)))
    return r

def monolith():
    r = Rig("monolith", 11)
    # TMA: a black slab in the ratio 1:4:9, hovering, with a faint seam and orbiting fragments
    r.cbox("black_concrete", 0, 0.8, 0, 4.8, 10.8, 1.2, "slab")
    r.cbox("obsidian", 0, 0.9, 0, 4.6, 10.6, 1.25, "slab")
    r.cbox("end_rod", 0, 1.2, 0.62, 0.08, 10.0, 0.02, "slab", glow=True)
    for k in range(8):
        a = math.radians(k * 45)
        r.cbox("black_stained_glass" if k % 2 else "crying_obsidian", 4.2 * math.cos(a), 4 + 2.2 * math.sin(a * 2), 4.2 * math.sin(a), 0.7, 0.7, 0.7, "frag", glow=k % 2 == 0)
    r.pose("rest").pose("spin", frag=((0, 5, 0), (0, 1, 0), 45, (0, 0, 0)))
    r.pose("spin2", frag=((0, 5, 0), (0, 1, 0), 90, (0, 0, 0)))
    r.pose("tilt", slab=((0, 5, 0), (1, 0, 0), 20, (0, 0.5, 0)), frag=((0, 5, 0), (1, 0, 0), -30, (0, 0, 0)))
    r.pose("open", frag=((0, 5, 0), (0, 1, 0), 22, (0, 1.5, 0)), slab=((0, 5, 0), (0, 1, 0), 90, (0, 0, 0)))
    r.pose("dead", slab=((0, 0, 0), (1, 0, 0), 80, (0, -0.4, 0)), frag=((0, 5, 0), (0, 1, 0), 0, (0, -4, 0)))
    return r

def warden():
    r = Rig("warden", 6.5)
    P, E, O = "purpur_block", "end_stone_bricks", "obsidian"
    for sx in (-1, 1):                                                       # legs
        r.box(E, sx * 0.55 - 0.45, 0, -0.4, 0.9, 2.4, 0.9, "leg_l" if sx < 0 else "leg_r")
        r.box(P, sx * 0.55 - 0.5, 2.0, -0.45, 1.0, 0.5, 1.0)
    r.cbox(P, 0, 2.4, 0, 2.4, 2.2, 1.3)                                      # torso
    r.cbox("purpur_pillar", 0, 2.6, 0.66, 1.4, 1.6, 0.1)
    r.cbox(O, 0, 4.6, 0, 1.2, 1.2, 1.2)                                      # helm
    r.cbox("light_blue_stained_glass", 0, 5.05, 0.61, 0.9, 0.15, 0.05, glow=True)   # eye slit
    r.cbox("end_rod", 0, 5.8, 0, 0.12, 0.6, 0.12)
    for sx in (-1, 1): r.cbox(P, sx * 1.45, 4.0, 0, 0.9, 0.7, 1.1)            # pauldrons
    r.box("purple_wool", -1.1, 1.0, -0.8, 2.2, 3.6, 0.12, "cape")
    # right arm + halberd, left arm + tower shield
    r.box(E, 1.3, 2.4, -0.3, 0.6, 1.8, 0.6, "arm_r")
    r.box("iron_bars", 1.45, 0.4, 0.3, 0.3, 6.0, 0.3, "arm_r")
    r.box("diamond_block", 1.4, 5.6, 0.2, 0.4, 1.2, 1.0, "arm_r", glow=True)
    r.box("iron_block", 1.42, 6.6, 0.4, 0.36, 0.6, 0.36, "arm_r")
    r.box(E, -1.9, 2.4, -0.3, 0.6, 1.8, 0.6, "arm_l")
    r.box("purpur_pillar", -2.4, 1.2, 0.4, 0.2, 3.4, 1.8, "arm_l")
    r.box("crying_obsidian", -2.45, 2.4, 0.9, 0.1, 0.9, 0.8, "arm_l", glow=True)
    r.pose("rest").pose("cleave", arm_r=((1.6, 4.0, 0), (1, 0, 0), -110, (0, 0, 0)))
    r.pose("strike", arm_r=((1.6, 4.0, 0), (1, 0, 0), 40, (0, -0.2, 0.4)), leg_r=((0.55, 2.0, 0), (1, 0, 0), -20, (0, 0, 0)))
    r.pose("shield", arm_l=((-1.6, 4.0, 0), (0, 1, 0), -60, (0.8, 0, 0.7)), cape=((0, 4.4, -0.8), (1, 0, 0), 15, (0, 0, 0)))
    r.pose("bash", arm_l=((-1.6, 4.0, 0), (0, 1, 0), -70, (1.0, 0, 1.2)), leg_l=((-0.55, 2.0, 0), (1, 0, 0), -25, (0, 0, 0)))
    r.pose("dead", arm_r=((1.6, 4.0, 0), (0, 0, 1), -80, (0, -1.5, 0)), arm_l=((-1.6, 4.0, 0), (0, 0, 1), 80, (0, -1.5, 0)), cape=((0, 4.4, -0.8), (1, 0, 0), 60, (0, -1, 0)))
    return r

def colossus():
    r = Rig("colossus", 15)
    S, A, C, T = "stone_bricks", "andesite", "calcite", "tuff"
    for sx in (-1, 1):                                                       # legs
        g = "leg_l" if sx < 0 else "leg_r"
        r.box(T, sx * 2.0 - 1.1, 0, -1.2, 2.2, 1.2, 2.6, g)
        r.box(S, sx * 2.0 - 1.0, 1.0, -1.0, 2.0, 4.0, 2.0, g)
        r.box(A, sx * 2.0 - 1.15, 4.6, -1.15, 2.3, 1.2, 2.3, g)
    r.cbox(S, 0, 5.6, 0, 6.4, 4.6, 3.6)                                      # torso
    r.cbox(A, 0, 6.2, 0, 7.4, 2.4, 3.0)
    r.cbox(C, 0, 10.0, 0, 7.8, 1.6, 4.0)                                     # shoulders
    r.cbox("sea_lantern", 0, 7.4, 1.75, 1.6, 1.6, 0.3, "core", glow=True)    # glowing crystal heart
    r.cbox("light_blue_stained_glass", 0, 7.1, 1.85, 2.4, 2.2, 0.2, "core", glow=True)
    r.cbox(S, 0, 11.5, 0.3, 2.6, 2.4, 2.4, "head")                            # head
    r.cbox("sea_lantern", -0.6, 12.4, 1.52, 0.5, 0.3, 0.05, "head", glow=True)
    r.cbox("sea_lantern", 0.6, 12.4, 1.52, 0.5, 0.3, 0.05, "head", glow=True)
    for k, (x, y, z, h) in enumerate([(-2.6, 11.4, -0.6, 2.4), (2.4, 11.6, 0.2, 2.0), (-1.2, 13.6, -0.4, 1.6), (1.6, 11.6, -1.2, 2.8), (0.2, 13.8, 0.5, 1.2)]):
        r.cbox("amethyst_block" if k % 2 else "purple_stained_glass", x, y, z, 0.7, h, 0.7, "crystal", glow=True)   # crystal growths
    for sx in (-1, 1):                                                       # arms with crystal fists
        g = "arm_l" if sx < 0 else "arm_r"
        r.box(S, sx * 4.4 - 1.1, 6.4, -1.0, 2.2, 4.0, 2.0, g)
        r.box(A, sx * 4.5 - 1.2, 3.0, -1.1, 2.4, 3.6, 2.2, g)
        r.box("amethyst_block", sx * 4.5 - 1.4, 1.4, -1.4, 2.8, 2.0, 2.8, g, glow=True)
        r.box("purple_stained_glass", sx * 4.5 - 0.6, 0.8, -0.6, 1.2, 0.8, 1.2, g, glow=True)
    sl, sr = (-4.4, 10.2, 0), (4.4, 10.2, 0)
    r.pose("rest")
    r.pose("raise", arm_l=(sl, (1, 0, 0), -150, (0, 0.5, 0)), arm_r=(sr, (1, 0, 0), -150, (0, 0.5, 0)), head=((0, 11.5, 0), (1, 0, 0), -10, (0, 0, 0)))
    r.pose("slam", arm_l=(sl, (1, 0, 0), -35, (0, -1.6, 1.8)), arm_r=(sr, (1, 0, 0), -35, (0, -1.6, 1.8)), head=((0, 11.5, 0), (1, 0, 0), 15, (0, -0.3, 0.3)))
    r.pose("throw", arm_r=(sr, (1, 0, 0), -120, (0, 0, 0)), arm_l=(sl, (0, 0, 1), -20, (0, 0, 0)))
    r.pose("laser", head=((0, 11.5, 0), (1, 0, 0), 12, (0, 0, 0.4)), core=((0, 8, 1.7), (0, 1, 0), 0, (0, 0, 0.5)),
           arm_l=(sl, (0, 0, 1), -35, (0, 0, 0)), arm_r=(sr, (0, 0, 1), 35, (0, 0, 0)))
    r.pose("shatter", crystal=((0, 12, 0), (0, 1, 0), 30, (0, 2.5, 0)), core=((0, 8, 1.7), (0, 1, 0), 0, (0, 0, 1.5)),
           arm_l=(sl, (0, 0, 1), -60, (-1.5, 0, 0)), arm_r=(sr, (0, 0, 1), 60, (1.5, 0, 0)))
    r.pose("step_l", leg_l=((-2, 5, 0), (1, 0, 0), -18, (0, 0.4, 0)), arm_r=(sr, (1, 0, 0), -14, (0, 0, 0)))
    r.pose("step_r", leg_r=((2, 5, 0), (1, 0, 0), -18, (0, 0.4, 0)), arm_l=(sl, (1, 0, 0), -14, (0, 0, 0)))
    r.pose("dead", arm_l=(sl, (0, 0, 1), -90, (-1, -5, 0)), arm_r=(sr, (0, 0, 1), 90, (1, -5, 0)), head=((0, 11, 0), (1, 0, 0), 40, (0, -8, 2)),
           crystal=((0, 12, 0), (1, 0, 0), 60, (0, -9, 1)), core=((0, 8, 1.7), (1, 0, 0), 0, (0, -6, 0.5)))
    return r

RIGS = {"harvester": harvester, "grand_lunar": grand_lunar, "monolith": monolith, "warden": warden, "colossus": colossus}

if __name__ == "__main__":
    import sys
    sys.path.insert(0, "/home/claude/scripts")
    import iso
    for k, f in RIGS.items():
        rig = f()
        iso.render(voxels(rig), f"/tmp/boss_{k}.png", title=f"{k}  ({len(rig.parts)} parts)", S=5)
        for p in rig.poses:
            if p in ("slam", "raise", "shield", "cast", "open", "charge"):
                iso.render(voxels(rig, p), f"/tmp/boss_{k}_{p}.png", title=f"{k} - {p}", S=5)
        print(k, len(rig.parts), "parts", list(rig.poses))
