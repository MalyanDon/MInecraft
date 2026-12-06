"""Wild Earth rigs: block_display boxes, frame y=0 at the animal's feet, +z forward (+x = its left).
Part: name, block, corner a/b, pivot, group g (animation), static rotation rot (deg, about pivot).
Poses: idle, walk_a, walk_b, attack + optional special (crouch/stand/lurk/beat/hood)."""
import math

def P(name, block, a, b, g=None, pivot=None, rot=(0, 0, 0), bright=False, rpivot=None):
    a, b = tuple(min(a[i], b[i]) for i in range(3)), tuple(max(a[i], b[i]) for i in range(3))
    c = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2, (a[2] + b[2]) / 2)
    if pivot is None: pivot = c
    return {"name": name, "block": block, "a": a, "b": b, "g": g, "pivot": pivot, "rot": rot, "anim": bool(g), "bright": bright,
            "rpivot": rpivot or c}

def mirror(parts):
    """add right-side copies of parts whose name ends with _l"""
    out = []
    for p in parts:
        out.append(p)
        if p["name"].endswith("_l"):
            q = dict(p); q["name"] = p["name"][:-2] + "_r"
            q["a"] = (-p["b"][0], p["a"][1], p["a"][2]); q["b"] = (-p["a"][0], p["b"][1], p["b"][2])
            q["pivot"] = (-p["pivot"][0], p["pivot"][1], p["pivot"][2])
            q["rpivot"] = (-p["rpivot"][0], p["rpivot"][1], p["rpivot"][2])
            q["rot"] = (p["rot"][0], -p["rot"][1], -p["rot"][2])
            if p["g"] and p["g"].endswith("_l"): q["g"] = p["g"][:-2] + "_r"
            elif p["g"] in ("leg_fl", "leg_bl"): q["g"] = p["g"][:-1] + "r"
            out.append(q)
    return out

def seg(name, top, belly, z0, z1, w, h, yc, g=None, pivot=None, rot=(0, 0, 0), bf=0.36):
    """body section: top colour box + slightly wider lighter belly box on its lower part"""
    pv = pivot or (0, yc, (z0 + z1) / 2)
    return [P(name, top, (-w / 2, yc - h / 2, z0), (w / 2, yc + h / 2, z1), g, pv, rot),
            P(name + "_belly", belly, (-w / 2 - 0.01, yc - h / 2 - 0.01, z0 + 0.02), (w / 2 + 0.01, yc - h / 2 + h * bf, z1 - 0.02), g, pv, rot)]

def teeth(prefix, block, x_half, y, z0, z1, n, down, g, pivot, size=0.07, h=0.11):
    """two rows (left/right edge) of fangs along the jaw line"""
    out = []
    for i in range(n):
        z = z0 + (z1 - z0) * i / max(1, n - 1)
        for sx, side in ((1, "l"), (-1, "r")):
            x = sx * x_half * (1 - 0.35 * i / max(1, n - 1))
            ya, yb = (y - h, y) if down else (y, y + h)
            out.append(P(f"{prefix}{i}{side}", block, (x - size / 2, ya, z - size / 2), (x + size / 2, yb, z + size / 2), g, pivot, rot=(0, 45, 0)))
    return out

def leg(name, fur, a_xyz, thick, upper, lower, g, thigh_rot=0, shin_rot=0, paw=None, claws=None, pawsz=None):
    """two-segment leg hanging from hip point a_xyz=(x,y,z)"""
    x, y, z = a_xyz; t = thick
    p = [P(name + "_up", fur, (x - t / 2, y - upper, z - t / 2), (x + t / 2, y, z + t / 2), g, (x, y, z), (thigh_rot, 0, 0), rpivot=(x, y, z)),
         P(name + "_lo", fur, (x - t * 0.4, y - upper - lower + 0.05, z - t * 0.4 + math.sin(math.radians(thigh_rot)) * upper * -1),
           (x + t * 0.4, y - upper + 0.05, z + t * 0.4 + math.sin(math.radians(thigh_rot)) * upper * -1), g, (x, y, z), (shin_rot, 0, 0),
           rpivot=(x, y - upper, z + math.sin(math.radians(thigh_rot)) * upper * -1))]
    if paw:
        pw = pawsz or t * 1.15
        zf = z + math.sin(math.radians(thigh_rot)) * upper * -1
        p.append(P(name + "_paw", paw, (x - pw / 2, 0.0, zf - pw / 2), (x + pw / 2, 0.12, zf + pw / 2 + 0.08), g, (x, y, z)))
        if claws:
            for i in range(3):
                cx = x - pw / 2 + 0.05 + i * (pw - 0.1) / 2
                p.append(P(f"{name}_claw{i}", claws, (cx - 0.025, 0.0, zf + pw / 2 + 0.06), (cx + 0.025, 0.06, zf + pw / 2 + 0.16), g, (x, y, z), (20, 0, 0)))
    return p

MODELS = {}
K = "black_concrete"; RED = "red_terracotta"; WT = "white_concrete"; EYE = "yellow_concrete"

# ============================================================ Great White Shark (~5.6 long)
SG, SW = "gray_concrete", "white_concrete"
shark = []
shark += seg("snout", SG, SW, 1.9, 2.75, 0.5, 0.52, 0.86, "head", (0, 0.8, 1.2), rot=(6, 0, 0), bf=0.3)
shark += seg("head", SG, SW, 1.2, 1.95, 0.78, 0.82, 0.82, "head", (0, 0.8, 1.2), bf=0.33)
shark += seg("chest", SG, SW, 0.4, 1.25, 0.98, 1.02, 0.82)
shark += seg("body", SG, SW, -0.45, 0.45, 1.04, 1.08, 0.82)
shark += seg("flank", SG, SW, -1.25, -0.4, 0.86, 0.9, 0.84, "tail", (0, 0.84, -0.45))
shark += seg("peduncle", SG, SW, -1.95, -1.2, 0.58, 0.62, 0.86, "tail2", (0, 0.86, -1.25))
shark += seg("stalk", SG, SW, -2.45, -1.9, 0.32, 0.36, 0.88, "tail3", (0, 0.88, -1.95))
shark += [P("caudal_up", SG, (-0.05, 0.88, -2.6), (0.05, 2.05, -2.25), "tail3", (0, 0.88, -1.95), rot=(-38, 0, 0), rpivot=(0, 0.88, -2.4)),
          P("caudal_low", SG, (-0.05, 0.05, -2.5), (0.05, 0.88, -2.25), "tail3", (0, 0.88, -1.95), rot=(32, 0, 0), rpivot=(0, 0.88, -2.4)),
          P("keel_l", SG, (0.16, 0.8, -2.2), (0.22, 0.9, -1.7), "tail3", (0, 0.88, -1.95)),
          P("dorsal", SG, (-0.05, 1.3, -0.35), (0.05, 2.15, 0.35), None, (0, 1.3, 0.0), rot=(-28, 0, 0), rpivot=(0, 1.3, 0.0)),
          P("dorsal_base", SG, (-0.07, 1.25, -0.4), (0.07, 1.55, 0.5)),
          P("dorsal2", SG, (-0.04, 1.1, -1.75), (0.04, 1.38, -1.5), "tail2", (0, 0.86, -1.25), rot=(-25, 0, 0)),
          P("pectoral_l", SG, (0.45, 0.42, 0.45), (1.55, 0.49, 1.0), "fin_l", (0.45, 0.45, 0.75), rot=(0, 28, -22), rpivot=(0.45, 0.45, 0.75)),
          P("pectoral_w_l", SW, (0.45, 0.4, 0.5), (1.45, 0.42, 0.95), "fin_l", (0.45, 0.45, 0.75), rot=(0, 28, -22), rpivot=(0.45, 0.45, 0.75)),
          P("pelvic_l", SG, (0.25, 0.32, -1.0), (0.6, 0.37, -0.75), "tail", (0, 0.84, -0.45), rot=(0, 30, -30), rpivot=(0.25, 0.35, -0.85)),
          P("eye_l", K, (0.33, 0.95, 1.7), (0.4, 1.03, 1.8), "head", (0, 0.8, 1.2)),
          P("mouth", "nether_wart_block", (-0.3, 0.46, 1.35), (0.3, 0.6, 2.35), "head", (0, 0.8, 1.2)),
          P("jaw", SW, (-0.3, 0.36, 1.32), (0.3, 0.48, 2.3), "jaw", (0, 0.48, 1.35)),
          P("jaw_skin", SG, (-0.31, 0.34, 1.32), (0.31, 0.4, 2.1), "jaw", (0, 0.48, 1.35))]
for i in range(5):
    shark.append(P(f"gill{i}_l", "gray_terracotta", (0.48, 0.55, 1.0 + i * 0.09), (0.495, 1.0, 1.04 + i * 0.09), "head", (0, 0.8, 1.2)))
shark += teeth("tu", "smooth_quartz", 0.27, 0.52, 1.5, 2.3, 7, True, "head", (0, 0.8, 1.2))
shark += teeth("tl", "smooth_quartz", 0.26, 0.47, 1.45, 2.2, 7, False, "jaw", (0, 0.48, 1.35))
MODELS["shark"] = {"parts": mirror(shark), "core": "body", "poses": ["idle", "walk_a", "walk_b", "attack"],
                   "overrides": {"attack": {"jaw": (50, 0, 0), "head": (-12, 0, 0)}}}

# ============================================================ Kraken (giant squid, ~6 tall incl. arms)
R_, PU, MA = "red_terracotta", "purple_terracotta", "magenta_terracotta"
kraken = [P("mantle", R_, (-0.75, 1.2, -0.75), (0.75, 3.3, 0.75)), P("mantle_mid", R_, (-0.6, 3.3, -0.6), (0.6, 4.0, 0.6)),
          P("mantle_tip", R_, (-0.35, 4.0, -0.35), (0.35, 4.6, 0.35)),
          P("fin_l", MA, (0.35, 3.8, -0.12), (1.2, 4.4, 0.12), None, (0.35, 4.1, 0), rot=(0, 0, 25), rpivot=(0.35, 4.1, 0)),
          P("spots1", MA, (-0.76, 2.0, 0.3), (-0.74, 2.4, 0.6)), P("spots2", MA, (0.74, 2.6, -0.4), (0.76, 3.0, -0.1)),
          P("eye_l", EYE, (0.72, 1.45, 0.0), (0.8, 1.95, 0.5), bright=True), P("pupil_l", K, (0.8, 1.6, 0.15), (0.82, 1.8, 0.35)),
          P("beak", K, (-0.18, 0.9, -0.18), (0.18, 1.22, 0.18))]
for i in range(8):
    ang = math.radians(i * 45 + 22.5); cx, cz = 0.5 * math.cos(ang), 0.5 * math.sin(ang)
    g = "tent_a" if i % 2 == 0 else "tent_b"
    tilt = (-12 * math.sin(ang), 0, 12 * math.cos(ang))
    for j, (y0, y1, t) in enumerate(((0.3, 1.25, 0.15), (-0.6, 0.35, 0.12), (-1.5, -0.55, 0.09), (-2.2, -1.45, 0.06))):
        col = (PU, MA)[(i + j) % 2]
        kraken.append(P(f"arm{i}_{j}", col, (cx * (1 + j * 0.25) - t, y0, cz * (1 + j * 0.25) - t), (cx * (1 + j * 0.25) + t, y1, cz * (1 + j * 0.25) + t), g, (cx, 1.25, cz), rot=tilt, rpivot=(cx, 1.25, cz)))
for side, x in (("l", 0.25), ("r", -0.25)):
    kraken += [P(f"long_{side}", R_, (x - 0.07, -3.0, 0.22), (x + 0.07, 1.2, 0.36), "tent_a", (x, 1.2, 0.29)),
               P(f"club_{side}", MA, (x - 0.2, -3.7, 0.1), (x + 0.2, -3.0, 0.48), "tent_a", (x, 1.2, 0.29)),
               P(f"hooks_{side}", "smooth_quartz", (x - 0.21, -3.6, 0.47), (x + 0.21, -3.1, 0.5), "tent_a", (x, 1.2, 0.29))]
MODELS["kraken"] = {"parts": mirror(kraken), "core": "mantle", "poses": ["idle", "walk_a", "walk_b", "attack"]}

# ============================================================ Crocodile (~4.8 long, low, dark olive)
CG, CB, CS = "green_terracotta", "lime_terracotta", "mossy_cobblestone"
croc = []
croc += seg("chest", CG, "yellow_terracotta", 0.4, 1.2, 0.95, 0.46, 0.4, bf=0.25)
croc += seg("body", CG, "yellow_terracotta", -0.5, 0.45, 1.02, 0.5, 0.4, bf=0.25)
croc += seg("hips", CG, "yellow_terracotta", -1.2, -0.45, 0.9, 0.46, 0.4, bf=0.25)
croc += seg("neck", CG, "yellow_terracotta", 1.15, 1.6, 0.72, 0.4, 0.4, "head", (0, 0.4, 1.15), bf=0.25)
croc += [P("skull", CG, (-0.32, 0.3, 1.55), (0.32, 0.6, 2.05), "head", (0, 0.4, 1.15)),
         P("snout", CG, (-0.22, 0.36, 2.0), (0.22, 0.54, 2.95), "head", (0, 0.4, 1.15)),
         P("snout_tip", CG, (-0.25, 0.38, 2.85), (0.25, 0.56, 3.05), "head", (0, 0.4, 1.15)),
         P("nostrils", K, (-0.1, 0.56, 2.9), (0.1, 0.59, 2.98), "head", (0, 0.4, 1.15)),
         P("eyebump_l", CS, (0.14, 0.58, 1.65), (0.3, 0.72, 1.85), "head", (0, 0.4, 1.15)),
         P("eye_l", EYE, (0.17, 0.66, 1.84), (0.27, 0.72, 1.87), "head", (0, 0.4, 1.15), bright=True),
         P("mouth", "nether_wart_block", (-0.2, 0.3, 1.7), (0.2, 0.38, 2.9), "head", (0, 0.4, 1.15)),
         P("jaw", CB, (-0.2, 0.2, 1.6), (0.2, 0.32, 2.95), "jaw", (0, 0.32, 1.6)),
         P("jaw_side_l", CG, (0.2, 0.2, 1.6), (0.24, 0.34, 2.8), "jaw", (0, 0.32, 1.6))]
croc += teeth("tu", "smooth_quartz", 0.22, 0.38, 1.75, 2.95, 9, True, "head", (0, 0.4, 1.15), size=0.05, h=0.09)
croc += teeth("tl", "smooth_quartz", 0.21, 0.31, 1.7, 2.9, 9, False, "jaw", (0, 0.32, 1.6), size=0.05, h=0.08)
croc += seg("tail1", CG, CB, -2.0, -1.15, 0.72, 0.4, 0.4, "tail", (0, 0.4, -1.2), bf=0.25)
croc += seg("tail2", CG, CB, -2.75, -1.95, 0.5, 0.32, 0.4, "tail2", (0, 0.4, -2.0), bf=0.25)
croc += seg("tail3", CG, CB, -3.5, -2.7, 0.3, 0.24, 0.4, "tail3", (0, 0.4, -2.75), bf=0.25)
croc += seg("tail4", CG, CB, -4.1, -3.45, 0.14, 0.16, 0.4, "tail3", (0, 0.4, -2.75), bf=0.25)
for i, z in enumerate((-1.05, -0.75, -0.45, -0.15, 0.15, 0.45, 0.75, 1.0)):
    for sx in (0.22, -0.22):
        croc.append(P(f"scute{i}{'l' if sx > 0 else 'r'}", CS, (sx - 0.12, 0.64, z), (sx + 0.12, 0.74, z + 0.2), None, rot=(0, 0, 8 if sx > 0 else -8)))
for i, z in enumerate((-1.9, -1.6, -1.35)):
    croc.append(P(f"tscute{i}", CS, (-0.1, 0.58, z), (0.1, 0.7, z + 0.18), "tail", (0, 0.4, -1.2)))
for i, z in enumerate((-2.6, -2.3, -2.05)):
    croc.append(P(f"tscuteb{i}", CS, (-0.07, 0.54, z), (0.07, 0.64, z + 0.16), "tail2", (0, 0.4, -2.0)))
for nm, z, g in (("leg_fl", 0.8, "leg_fl"), ("leg_bl", -0.8, "leg_bl")):
    croc += [P(nm, CG, (0.45, 0.18, z - 0.12), (0.85, 0.36, z + 0.12), g, (0.45, 0.3, z), rot=(0, 0, -20), rpivot=(0.45, 0.3, z)),
             P(nm + "_lo", CG, (0.75, 0.0, z - 0.1), (0.9, 0.3, z + 0.1), g, (0.45, 0.3, z)),
             P(nm + "_foot", CB, (0.72, 0.0, z - 0.05), (1.05, 0.06, z + 0.22), g, (0.45, 0.3, z)),
             P(nm + "_claw", "smooth_quartz", (0.75, 0.0, z + 0.22), (1.02, 0.04, z + 0.3), g, (0.45, 0.3, z))]
def mirror_legs(parts):
    out = []
    for p in parts:
        out.append(p)
        if p["name"].startswith(("leg_fl", "leg_bl")):
            q = dict(p); q["name"] = p["name"].replace("leg_fl", "leg_fr").replace("leg_bl", "leg_br")
            q["a"] = (-p["b"][0], p["a"][1], p["a"][2]); q["b"] = (-p["a"][0], p["b"][1], p["b"][2])
            q["pivot"] = (-p["pivot"][0], p["pivot"][1], p["pivot"][2]); q["rot"] = (p["rot"][0], -p["rot"][1], -p["rot"][2])
            q["rpivot"] = (-p["rpivot"][0], p["rpivot"][1], p["rpivot"][2])
            q["g"] = p["g"].replace("leg_fl", "leg_fr").replace("leg_bl", "leg_br"); out.append(q)
    return out
MODELS["crocodile"] = {"parts": mirror_legs(mirror(croc)), "core": "body", "poses": ["idle", "walk_a", "walk_b", "attack", "lurk"], "special_pose": "lurk",
                       "whole_body_poses": {"lurk": True}, "whole": {"lurk": dict(dy=-0.5)},
                       "overrides": {"attack": {"jaw": (45, 0, 0), "head": (-14, 0, 0)}}}

# ============================================================ big cats (lion ~2.6 body + tail)
def bigcat(fur, belly, s, mane=None, mane_dark=None, stripes=None, tuft=None):
    pv_head = (0, 1.25 * s, 1.05 * s)
    c = []
    c += seg("chest", fur, belly, 0.45 * s, 1.1 * s, 0.7 * s, 0.75 * s, 1.08 * s, bf=0.3)
    c += seg("torso", fur, belly, -0.45 * s, 0.5 * s, 0.66 * s, 0.66 * s, 1.08 * s, bf=0.3)
    c += seg("hips", fur, belly, -1.1 * s, -0.4 * s, 0.64 * s, 0.68 * s, 1.1 * s, bf=0.3)
    c += [P("shoulder_l", fur, (0.28 * s, 0.85 * s, 0.6 * s), (0.4 * s, 1.35 * s, 1.0 * s)),
          P("haunch_l", fur, (0.27 * s, 0.85 * s, -1.05 * s), (0.38 * s, 1.35 * s, -0.55 * s))]
    c += [P("neck", fur, (-0.24 * s, 1.05 * s, 0.95 * s), (0.24 * s, 1.45 * s, 1.35 * s), "head", pv_head, rot=(-15, 0, 0)),
          P("skull", fur, (-0.26 * s, 1.18 * s, 1.3 * s), (0.26 * s, 1.62 * s, 1.75 * s), "head", pv_head),
          P("brow", fur, (-0.24 * s, 1.5 * s, 1.68 * s), (0.24 * s, 1.6 * s, 1.8 * s), "head", pv_head),
          P("muzzle", belly, (-0.16 * s, 1.16 * s, 1.72 * s), (0.16 * s, 1.38 * s, 1.98 * s), "head", pv_head),
          P("nose", K, (-0.07 * s, 1.33 * s, 1.96 * s), (0.07 * s, 1.4 * s, 2.0 * s), "head", pv_head),
          P("mouth", "nether_wart_block", (-0.13 * s, 1.11 * s, 1.6 * s), (0.13 * s, 1.17 * s, 1.95 * s), "head", pv_head),
          P("jaw", belly, (-0.14 * s, 1.03 * s, 1.55 * s), (0.14 * s, 1.12 * s, 1.93 * s), "jaw", (0, 1.12 * s, 1.55 * s)),
          P("eye_l", "orange_concrete", (0.11 * s, 1.46 * s, 1.75 * s), (0.18 * s, 1.5 * s, 1.765 * s), "head", pv_head, bright=True),
          P("pupil_l", K, (0.135 * s, 1.465 * s, 1.765 * s), (0.155 * s, 1.495 * s, 1.772 * s), "head", pv_head),
          P("ear_l", fur, (0.14 * s, 1.6 * s, 1.42 * s), (0.25 * s, 1.74 * s, 1.52 * s), "head", pv_head, rot=(0, 0, -15)),
          P("fang_l", "smooth_quartz", (0.08 * s, 1.08 * s, 1.88 * s), (0.11 * s, 1.17 * s, 1.91 * s), "head", pv_head),
          P("lfang_l", "smooth_quartz", (0.07 * s, 1.1 * s, 1.84 * s), (0.1 * s, 1.17 * s, 1.87 * s), "jaw", (0, 1.12 * s, 1.55 * s))]
    c += teeth("tu", "smooth_quartz", 0.11 * s, 1.17 * s, 1.68 * s, 1.85 * s, 3, True, "head", pv_head, size=0.035, h=0.05)
    # legs: front straight, hind angled (powerful haunches)
    c += leg("leg_fl", fur, (0.22 * s, 0.95 * s, 0.8 * s), 0.2 * s, 0.5 * s, 0.45 * s, "leg_fl", 0, 0, paw=belly, claws="smooth_quartz")
    c += leg("leg_bl", fur, (0.22 * s, 1.0 * s, -0.8 * s), 0.22 * s, 0.5 * s, 0.52 * s, "leg_bl", -18, 20, paw=belly, claws="smooth_quartz")
    # tail: a chain of small blocks along a curve (back, down, then a lifted tip) ending in the tuft
    path = [(1.12, -1.08), (1.04, -1.25), (0.95, -1.42), (0.85, -1.57), (0.74, -1.7), (0.64, -1.83), (0.57, -1.97), (0.55, -2.12), (0.58, -2.26)]
    for i, (y, z) in enumerate(path):
        t = 0.06 - 0.002 * i
        c.append(P(f"tail{i}", fur, (-t * s, (y - t) * s, (z - 0.09) * s), (t * s, (y + t) * s, (z + 0.09) * s), "tail", (0, 1.12 * s, -1.05 * s)))
    if tuft: c.append(P("tuft", tuft, (-0.09 * s, 0.48 * s, -2.48 * s), (0.09 * s, 0.68 * s, -2.24 * s), "tail", (0, 1.12 * s, -1.05 * s)))
    if mane:
        # thick collar around the face: an outer dark ring and an inner lighter ring, flowing back over the shoulders and down the chest
        ring = []
        for i in range(10):
            a = math.radians(i * 36)
            cx, cy = math.cos(a) * 0.36, 1.42 + math.sin(a) * 0.36
            ring.append((cx, cy, i))
        for cx, cy, i in ring:
            c.append(P(f"mane_o{i}", mane_dark, ((cx - 0.17) * s, (cy - 0.17) * s, 1.18 * s), ((cx + 0.17) * s, (cy + 0.17) * s, 1.62 * s), "head", pv_head,
                       rot=(0, 0, i * 36)))
            ix, iy = math.cos(math.radians(i * 36)) * 0.27, 1.42 + math.sin(math.radians(i * 36)) * 0.27
            c.append(P(f"mane_i{i}", mane, ((ix - 0.12) * s, (iy - 0.12) * s, 1.36 * s), ((ix + 0.12) * s, (iy + 0.12) * s, 1.66 * s), "head", pv_head,
                       rot=(0, 0, i * 36 + 18)))
        c += [P("mane_back", mane_dark, (-0.4 * s, 1.0 * s, 0.7 * s), (0.4 * s, 1.72 * s, 1.22 * s), None, rot=(-12, 0, 0)),
              P("mane_nape", mane, (-0.32 * s, 1.42 * s, 0.35 * s), (0.32 * s, 1.62 * s, 0.85 * s), None, rot=(-8, 0, 0)),
              P("mane_chest", mane_dark, (-0.26 * s, 0.6 * s, 0.95 * s), (0.26 * s, 1.05 * s, 1.3 * s), None, rot=(10, 0, 0)),
              P("mane_belly", mane_dark, (-0.2 * s, 0.72 * s, 0.6 * s), (0.2 * s, 0.86 * s, 1.0 * s))]
    if stripes:
        for i, z in enumerate((-0.95, -0.7, -0.45, -0.2, 0.05, 0.3, 0.55, 0.8)):
            c.append(P(f"stripe{i}", stripes, (-0.345 * s, (1.02 + 0.04 * (i % 2)) * s, z * s), (0.345 * s, 1.43 * s, (z + 0.07) * s), None, rot=(0, 0, 0)))
            c.append(P(f"stripeb{i}_l", stripes, (0.33 * s, 0.85 * s, (z + 0.05) * s), (0.345 * s, 1.1 * s, (z + 0.1) * s), None, rot=(12, 0, 0)))
        c += [P("stripe_head", stripes, (-0.22 * s, 1.6 * s, 1.45 * s), (0.22 * s, 1.63 * s, 1.55 * s), "head", pv_head),
              P("stripe_cheek_l", stripes, (0.26 * s, 1.28 * s, 1.5 * s), (0.27 * s, 1.45 * s, 1.56 * s), "head", pv_head)]
    return mirror_legs(mirror(c))
CATP = ["idle", "walk_a", "walk_b", "attack", "crouch"]
CAT_OV = {"attack": {"jaw": (42, 0, 0), "head": (-10, 0, 0), "leg_fl": (-55, 0, 0), "leg_fr": (-55, 0, 0)}}
for k, args in (("lion", ("yellow_terracotta", "smooth_sandstone", 1.08, "brown_wool", "black_terracotta", None, "brown_wool")),
                ("lioness", ("yellow_terracotta", "smooth_sandstone", 0.98, None, None, None, "brown_wool")),
                ("tiger", ("orange_wool", "white_wool", 1.15, None, None, "black_wool", None))):
    MODELS[k] = {"parts": bigcat(*args), "core": "torso", "poses": CATP, "special_pose": "crouch", "whole_body_poses": {"crouch": True},
                 "whole": {"crouch": dict(dy=-0.3, rx=4, pivot=(0, 0, 0))}, "overrides": CAT_OV}

# ============================================================ Hippo (~3.4 long, massive)
HG, HP = "gray_terracotta", "pink_terracotta"
hippo = []
hippo += seg("chest", HG, HP, 0.4, 1.2, 1.35, 1.15, 0.98, bf=0.3)
hippo += seg("body", HG, HP, -0.5, 0.45, 1.45, 1.25, 1.0, bf=0.3)
hippo += seg("rump", HG, HP, -1.25, -0.45, 1.3, 1.1, 1.0, bf=0.3)
hippo += [P("head", HG, (-0.5, 0.75, 1.15), (0.5, 1.45, 1.85), "head", (0, 1.1, 1.15)),
          P("snout", HG, (-0.58, 0.62, 1.8), (0.58, 1.12, 2.45), "head", (0, 1.1, 1.15)),
          P("snout_pink", HP, (-0.56, 0.6, 2.3), (0.56, 0.8, 2.47), "head", (0, 1.1, 1.15)),
          P("mouth", "nether_wart_block", (-0.5, 0.55, 1.5), (0.5, 0.64, 2.4), "head", (0, 1.1, 1.15)),
          P("jaw", HP, (-0.54, 0.38, 1.45), (0.54, 0.56, 2.42), "jaw", (0, 0.56, 1.45)),
          P("tusk_l", "smooth_quartz", (0.36, 0.5, 2.2), (0.46, 0.85, 2.32), "jaw", (0, 0.56, 1.45), rot=(-15, 0, 0)),
          P("tusk_up_l", "smooth_quartz", (0.3, 0.56, 2.25), (0.38, 0.68, 2.33), "head", (0, 1.1, 1.15)),
          P("nostril_l", K, (0.18, 1.1, 2.3), (0.3, 1.14, 2.4), "head", (0, 1.1, 1.15)),
          P("eyebump_l", HG, (0.25, 1.4, 1.35), (0.45, 1.55, 1.55), "head", (0, 1.1, 1.15)),
          P("eye_l", K, (0.32, 1.45, 1.55), (0.42, 1.52, 1.57), "head", (0, 1.1, 1.15)),
          P("ear_l", HP, (0.28, 1.5, 1.2), (0.42, 1.64, 1.3), "head", (0, 1.1, 1.15), rot=(0, 0, -20)),
          P("tail", HG, (-0.05, 1.05, -1.5), (0.05, 1.35, -1.25), "tail", (0, 1.35, -1.25)),
          P("tail_tuft", "black_terracotta", (-0.07, 0.95, -1.55), (0.07, 1.08, -1.4), "tail", (0, 1.35, -1.25))]
hippo += teeth("tl", "smooth_quartz", 0.4, 0.55, 1.75, 2.15, 3, False, "jaw", (0, 0.56, 1.45), size=0.06, h=0.08)
hippo += leg("leg_fl", HG, (0.45, 0.6, 0.75), 0.36, 0.3, 0.32, "leg_fl", paw=HG, pawsz=0.42)
hippo += leg("leg_bl", HG, (0.45, 0.6, -0.8), 0.38, 0.3, 0.32, "leg_bl", paw=HG, pawsz=0.44)
MODELS["hippo"] = {"parts": mirror_legs(mirror(hippo)), "core": "body", "poses": ["idle", "walk_a", "walk_b", "attack"],
                   "overrides": {"attack": {"jaw": (62, 0, 0), "head": (-28, 0, 0)}}}

# ============================================================ Rhino (~3.6 long, tuff hide)
RG, RD = "tuff", "polished_tuff"
rhino = []
rhino += seg("chest", RG, RD, 0.35, 1.05, 1.15, 1.05, 1.1, bf=0.25)
rhino += seg("body", RG, RD, -0.55, 0.4, 1.22, 1.1, 1.1, bf=0.25)
rhino += seg("rump", RG, RD, -1.3, -0.5, 1.1, 1.0, 1.12, bf=0.25)
rhino += [P("hump", RG, (-0.45, 1.55, 0.2), (0.45, 1.85, 0.95), None, (0, 1.6, 0.6), rot=(-8, 0, 0)),
          P("fold_l", RD, (0.6, 0.75, 0.3), (0.63, 1.5, 0.38)), P("fold2_l", RD, (0.6, 0.75, -0.6), (0.63, 1.45, -0.52)),
          P("neck", RG, (-0.4, 0.8, 0.95), (0.4, 1.4, 1.3), "head", (0, 1.15, 1.0)),
          P("head", RG, (-0.34, 0.65, 1.25), (0.34, 1.15, 1.95), "head", (0, 1.15, 1.0), rot=(14, 0, 0)),
          P("snout", RG, (-0.27, 0.48, 1.9), (0.27, 0.88, 2.35), "head", (0, 1.15, 1.0), rot=(14, 0, 0)),
          P("lip", RD, (-0.24, 0.44, 2.25), (0.24, 0.56, 2.4), "head", (0, 1.15, 1.0), rot=(14, 0, 0)),
          P("horn", "bone_block", (-0.1, 0.85, 2.0), (0.1, 1.55, 2.22), "head", (0, 1.15, 1.0), rot=(-8, 0, 0)),
          P("horn_tip", "calcite", (-0.05, 1.55, 2.02), (0.05, 1.82, 2.14), "head", (0, 1.15, 1.0), rot=(-18, 0, 0)),
          P("horn2", "bone_block", (-0.07, 1.0, 1.65), (0.07, 1.3, 1.8), "head", (0, 1.15, 1.0), rot=(5, 0, 0)),
          P("eye_l", K, (0.33, 0.95, 1.55), (0.36, 1.02, 1.62), "head", (0, 1.15, 1.0)),
          P("ear_l", RG, (0.18, 1.15, 1.05), (0.28, 1.42, 1.15), "head", (0, 1.15, 1.0), rot=(0, 0, -15)),
          P("tail", RG, (-0.04, 0.85, -1.6), (0.04, 1.3, -1.3), "tail", (0, 1.3, -1.3)),
          P("tail_tuft", "black_terracotta", (-0.06, 0.78, -1.65), (0.06, 0.92, -1.5), "tail", (0, 1.3, -1.3))]
rhino += leg("leg_fl", RG, (0.38, 0.75, 0.65), 0.34, 0.38, 0.4, "leg_fl", paw=RD, claws="calcite", pawsz=0.4)
rhino += leg("leg_bl", RG, (0.38, 0.8, -0.9), 0.36, 0.4, 0.42, "leg_bl", -8, 10, paw=RD, claws="calcite", pawsz=0.42)
MODELS["rhino"] = {"parts": mirror_legs(mirror(rhino)), "core": "body", "poses": ["idle", "walk_a", "walk_b", "attack"],
                   "overrides": {"attack": {"head": (28, 0, 0)}}}

# ============================================================ Grizzly (~2.7 long, ~2.8 standing)
BR, BD, SN = "brown_wool", "brown_terracotta", "packed_mud"
griz = []
griz += seg("chest", BR, BD, 0.35, 1.05, 1.0, 1.0, 1.15, bf=0.25)
griz += seg("body", BR, BD, -0.5, 0.4, 1.02, 0.98, 1.12, bf=0.25)
griz += seg("rump", BR, BD, -1.15, -0.45, 0.95, 0.95, 1.08, bf=0.25)
griz += [P("hump", BR, (-0.45, 1.5, 0.2), (0.45, 1.9, 0.95), None, (0, 1.6, 0.6), rot=(-10, 0, 0)),
         P("neck", BR, (-0.34, 1.0, 0.95), (0.34, 1.5, 1.3), "head", (0, 1.25, 1.0)),
         P("head", BR, (-0.34, 0.95, 1.25), (0.34, 1.52, 1.85), "head", (0, 1.25, 1.0)),
         P("snout", SN, (-0.17, 0.95, 1.8), (0.17, 1.22, 2.2), "head", (0, 1.25, 1.0)),
         P("nose", K, (-0.08, 1.14, 2.18), (0.08, 1.24, 2.24), "head", (0, 1.25, 1.0)),
         P("mouth", "nether_wart_block", (-0.15, 0.9, 1.75), (0.15, 0.97, 2.15), "head", (0, 1.25, 1.0)),
         P("jaw", BD, (-0.15, 0.83, 1.7), (0.15, 0.92, 2.12), "jaw", (0, 0.92, 1.7)),
         P("eye_l", K, (0.12, 1.32, 1.84), (0.2, 1.4, 1.87), "head", (0, 1.25, 1.0)),
         P("ear_l", BR, (0.2, 1.5, 1.35), (0.34, 1.68, 1.47), "head", (0, 1.25, 1.0), rot=(0, 0, -12)),
         P("fang_l", "smooth_quartz", (0.09, 0.88, 2.08), (0.12, 0.98, 2.12), "head", (0, 1.25, 1.0)),
         P("tail", BD, (-0.09, 1.1, -1.3), (0.09, 1.28, -1.12))]
griz += teeth("tu", "smooth_quartz", 0.12, 0.97, 1.82, 2.05, 3, True, "head", (0, 1.25, 1.0), size=0.04, h=0.06)
griz += leg("leg_fl", BR, (0.3, 0.95, 0.7), 0.34, 0.5, 0.45, "leg_fl", paw=BD, claws="smooth_quartz", pawsz=0.38)
griz += leg("leg_bl", BR, (0.3, 0.95, -0.8), 0.36, 0.5, 0.45, "leg_bl", -10, 12, paw=BD, claws="smooth_quartz", pawsz=0.4)
MODELS["grizzly"] = {"parts": mirror_legs(mirror(griz)), "core": "body", "poses": ["idle", "walk_a", "walk_b", "attack", "stand"], "special_pose": "stand",
                     "whole_body_poses": {"stand": True}, "whole": {"stand": dict(rx=-64, pivot=(0, 0, -0.85))},
                     "overrides": {"stand": {"leg_fl": (-40, 0, 20), "leg_fr": (-40, 0, -20), "jaw": (35, 0, 0)},
                                   "attack": {"jaw": (40, 0, 0), "leg_fl": (-70, 0, 0), "leg_fr": (-20, 0, 0)}}}

# ============================================================ Gorilla (~2.1 tall knuckle-walker)
GK, GS, GF = "black_wool", "light_gray_wool", "gray_concrete"
gor = [P("chest", GK, (-0.6, 0.85, -0.3), (0.6, 1.85, 0.45), None, (0, 1.3, 0), rot=(12, 0, 0)),
       P("pecs", GF, (-0.45, 1.2, 0.42), (0.45, 1.6, 0.5), None, (0, 1.3, 0), rot=(12, 0, 0)),
       P("belly", GK, (-0.45, 0.65, -0.35), (0.45, 1.05, 0.3)),
       P("back", GS, (-0.52, 1.0, -0.46), (0.52, 1.75, -0.28), None, (0, 1.3, 0), rot=(12, 0, 0)),
       P("hips", GK, (-0.42, 0.55, -0.55), (0.42, 0.95, -0.15)),
       P("neck", GK, (-0.28, 1.7, 0.05), (0.28, 1.95, 0.4), "head", (0, 1.8, 0.2)),
       P("head", GK, (-0.27, 1.75, 0.2), (0.27, 2.25, 0.65), "head", (0, 1.8, 0.2)),
       P("crest", GK, (-0.16, 2.2, 0.15), (0.16, 2.38, 0.5), "head", (0, 1.8, 0.2)),
       P("face", GF, (-0.2, 1.78, 0.62), (0.2, 2.08, 0.7), "head", (0, 1.8, 0.2)),
       P("brow", GK, (-0.24, 2.05, 0.62), (0.24, 2.14, 0.74), "head", (0, 1.8, 0.2)),
       P("muzzle", GF, (-0.15, 1.75, 0.68), (0.15, 1.92, 0.8), "head", (0, 1.8, 0.2)),
       P("mouth", "nether_wart_block", (-0.12, 1.74, 0.78), (0.12, 1.79, 0.81), "head", (0, 1.8, 0.2)),
       P("fang_l", "smooth_quartz", (0.06, 1.72, 0.79), (0.09, 1.79, 0.82), "head", (0, 1.8, 0.2)),
       P("eye_l", "orange_concrete", (0.08, 1.96, 0.7), (0.15, 2.01, 0.72), "head", (0, 1.8, 0.2), bright=True),
       P("upperarm_l", GK, (0.55, 1.0, 0.05), (0.9, 1.75, 0.45), "arm_l", (0.72, 1.7, 0.25), rot=(0, 0, -8), rpivot=(0.72, 1.7, 0.25)),
       P("forearm_l", GK, (0.6, 0.15, 0.1), (0.92, 1.05, 0.45), "arm_l", (0.72, 1.7, 0.25), rot=(0, 0, -8), rpivot=(0.72, 1.7, 0.25)),
       P("hand_l", GF, (0.58, 0.0, 0.08), (0.94, 0.16, 0.55), "arm_l", (0.72, 1.7, 0.25), rot=(0, 0, -8), rpivot=(0.72, 1.7, 0.25)),
       P("thigh_l", GK, (0.15, 0.3, -0.55), (0.45, 0.75, -0.15), "leg_bl", (0.3, 0.75, -0.35)),
       P("shin_l", GK, (0.17, 0.0, -0.5), (0.43, 0.35, -0.2), "leg_bl", (0.3, 0.75, -0.35)),
       P("foot_l", GF, (0.15, 0.0, -0.5), (0.45, 0.08, -0.05), "leg_bl", (0.3, 0.75, -0.35))]
def mirror_gor(parts):
    out = []
    for p in mirror(parts):
        if p["g"] == "leg_bl" and p["name"].endswith("_r"): p = dict(p); p["g"] = "leg_br"
        out.append(p)
    return out
MODELS["gorilla"] = {"parts": mirror_gor(gor), "core": "chest", "poses": ["idle", "walk_a", "walk_b", "attack", "beat"], "special_pose": "beat",
                     "overrides": {"beat": {"arm_l": (-60, 0, 38), "arm_r": (-60, 0, -38), "head": (-15, 0, 0)},
                                   "attack": {"arm_l": (-170, 0, 5), "arm_r": (-170, 0, -5), "head": (-20, 0, 0)}}}

# ============================================================ King Cobra (~3.5 long coiled, rears to 1.3)
CO, CY, CK = "brown_terracotta", "yellow_terracotta", "black_terracotta"
cobra = []
NSEG = 15
for i in range(NSEG):
    z = 0.12 - i * 0.19; w = 0.2 - 0.008 * i; h = 0.15 - 0.005 * i
    cobra.append(P(f"body{i}", CO if i % 3 else CY, (-w / 2, 0.0, z - 0.11), (w / 2, h, z + 0.11), f"wv{i}", (0, 0, z)))
    cobra.append(P(f"belly{i}", CY, (-w / 2 - 0.005, 0.0, z - 0.1), (w / 2 + 0.005, 0.04, z + 0.1), f"wv{i}", (0, 0, z)))
cobra += [P("tail_end", CO, (-0.04, 0.0, 0.12 - NSEG * 0.19 - 0.25), (0.04, 0.06, 0.12 - NSEG * 0.19 + 0.02), f"wv{NSEG - 1}", (0, 0, 0.12 - NSEG * 0.19))]
cobra += [P("neck_base", CY, (-0.09, 0.1, 0.12), (0.09, 0.34, 0.28), "neck", (0, 0.3, 0.2))]
for i, (y0, y1, z) in enumerate(((0.3, 0.6, 0.18), (0.58, 0.88, 0.22), (0.85, 1.12, 0.25))):
    cobra.append(P(f"neck{i}", CO if i % 2 else CY, (-0.08, y0, z - 0.07), (0.08, y1, z + 0.07), "neck", (0, 0.3, 0.2)))
cobra += [P("hood", CK, (-0.26, 0.7, 0.3), (0.26, 1.12, 0.34), "hood", (0, 0.3, 0.2)),
          P("hood_rim", CO, (-0.28, 0.68, 0.29), (0.28, 1.14, 0.3), "hood", (0, 0.3, 0.2)),
          P("hood_mark", CY, (-0.13, 0.8, 0.341), (0.13, 1.02, 0.35), "hood", (0, 0.3, 0.2)),
          P("hood_eye_l", K, (0.05, 0.9, 0.351), (0.1, 0.95, 0.355), "hood", (0, 0.3, 0.2)),
          P("head", CO, (-0.09, 1.1, 0.22), (0.09, 1.24, 0.52), "neck", (0, 0.3, 0.2)),
          P("snout", CY, (-0.07, 1.1, 0.5), (0.07, 1.2, 0.6), "neck", (0, 0.3, 0.2)),
          P("tongue", "red_concrete", (-0.012, 1.11, 0.6), (0.012, 1.125, 0.75), "neck", (0, 0.3, 0.2)),
          P("fang_l", "smooth_quartz", (0.03, 1.06, 0.53), (0.05, 1.11, 0.55), "neck", (0, 0.3, 0.2)),
          P("eye_l", EYE, (0.08, 1.19, 0.42), (0.095, 1.23, 0.48), "neck", (0, 0.3, 0.2), bright=True)]
def _wave(phase, amp):
    return {f"wv{i}": (0, 0, 0, amp * math.sin(i * 0.85 + phase), 0, 0) for i in range(NSEG)}
_COB = {"idle": dict(_wave(0.0, 0.16)), "hood": dict(_wave(0.0, 0.16)), "attack": dict(_wave(0.0, 0.12)),
        "walk_a": dict(_wave(math.pi / 2, 0.24)), "walk_b": dict(_wave(-math.pi / 2, 0.24))}
_COB["hood"].update({"hood": (0, 0, 0, 0, 0.14, 0, 1.55, 1.2, 1), "neck": (0, 0, 0, 0, 0.14, 0)})
_COB["attack"].update({"neck": (48, 0, 0, 0, 0.1, 0), "hood": (48, 0, 0, 0, 0.1, 0, 1.55, 1.2, 1)})
_COB["walk_a"].update({"neck": (62, 8, 0, 0, -0.12, 0), "hood": (62, 8, 0, 0, -0.12, 0, 0.6, 0.6, 1)})
_COB["walk_b"].update({"neck": (62, -8, 0, 0, -0.12, 0), "hood": (62, -8, 0, 0, -0.12, 0, 0.6, 0.6, 1)})
MODELS["cobra"] = {"parts": mirror(cobra), "core": "body2", "poses": ["idle", "walk_a", "walk_b", "attack", "hood"], "special_pose": "hood", "overrides": _COB}

# ============================================================ Giant Scorpion (~2.6 long + raised tail)
SO, SB = "orange_terracotta", "brown_terracotta"
sc = [P("cephalo", SO, (-0.4, 0.25, 0.55), (0.4, 0.55, 1.0)),
      P("eye_mound", SB, (-0.13, 0.55, 0.78), (0.13, 0.6, 0.92)),
      P("eye_l", "red_concrete", (0.025, 0.6, 0.83), (0.095, 0.66, 0.9), bright=True),
      P("eye_side_l", "red_concrete", (0.4, 0.46, 0.88), (0.43, 0.51, 0.95), bright=True),
      P("eye_side2_l", "red_concrete", (0.38, 0.47, 0.96), (0.42, 0.51, 1.01), bright=True)]
for i, (z0, z1, w) in enumerate(((0.2, 0.58, 0.92), (-0.15, 0.22, 0.98), (-0.5, -0.13, 0.94), (-0.82, -0.48, 0.84))):
    sc += [P(f"seg{i}", SO if i % 2 else SB, (-w / 2, 0.22, z0), (w / 2, 0.55, z1)), P(f"plate{i}", SB if i % 2 else SO, (-w / 2 + 0.05, 0.55, z0 + 0.03), (w / 2 - 0.05, 0.6, z1 - 0.03))]
sc += [P("arm_l", SB, (0.38, 0.32, 0.8), (0.55, 0.45, 1.45), "claw_l", (0.45, 0.38, 0.85), rot=(0, -20, 0), rpivot=(0.45, 0.38, 0.85)),
       P("claw_l", SO, (0.42, 0.25, 1.4), (0.9, 0.55, 1.95), "claw_l", (0.45, 0.38, 0.85), rot=(0, -20, 0), rpivot=(0.45, 0.38, 0.85)),
       P("pincer_a_l", SB, (0.48, 0.28, 1.95), (0.62, 0.5, 2.35), "claw_l", (0.45, 0.38, 0.85), rot=(0, -12, 0), rpivot=(0.45, 0.38, 0.85)),
       P("pincer_b_l", SB, (0.72, 0.28, 1.95), (0.86, 0.5, 2.28), "claw_l", (0.45, 0.38, 0.85), rot=(0, -30, 0))]
for i, z in enumerate((-0.6, -0.25, 0.1, 0.4)):
    g = "leg8_a" if i % 2 else "leg8_b"
    sc += [P(f"leg{i}_l", SB, (0.45, 0.32, z - 0.04), (1.05, 0.4, z + 0.04), g, (0.45, 0.36, z), rot=(0, (i - 1.5) * 12, 18), rpivot=(0.45, 0.36, z)),
           P(f"foot{i}_l", SB, (1.0, 0.0, z - 0.035), (1.07, 0.4, z + 0.035), g, (0.45, 0.36, z), rot=(0, (i - 1.5) * 12, 0), rpivot=(0.45, 0.36, z))]
tail = [((-0.3, 0.3, -1.15), (0.3, 0.56, -0.8), (-20, 0, 0)), ((-0.25, 0.42, -1.42), (0.25, 0.85, -1.1), (-50, 0, 0)),
        ((-0.22, 0.82, -1.42), (0.22, 1.25, -1.12), (-85, 0, 0)), ((-0.2, 1.18, -1.2), (0.2, 1.5, -0.85), (-125, 0, 0)),
        ((-0.18, 1.35, -0.85), (0.18, 1.6, -0.5), (-160, 0, 0))]
for i, (a, b, r) in enumerate(tail):
    sc.append(P(f"tail{i}", SO if i % 2 == 0 else SB, a, b, "sting", (0, 0.45, -0.85), rot=(r[0] + 70, 0, 0)))
sc += [P("venom", "red_terracotta", (-0.12, 1.3, -0.5), (0.12, 1.5, -0.25), "sting", (0, 0.45, -0.85)),
       P("stinger", K, (-0.05, 1.12, -0.28), (0.05, 1.36, -0.18), "sting", (0, 0.45, -0.85), rot=(-30, 0, 0))]
MODELS["scorpion"] = {"parts": mirror(sc), "core": "seg1", "poses": ["idle", "walk_a", "walk_b", "attack"],
                      "overrides": {"attack": {"sting": (42, 0, 0), "claw_l": (0, -25, 0), "claw_r": (0, 25, 0)}}}

# ================================================================== poses
BASE_RULES = {
    "walk_a": {"leg_fl": (24, 0, 0), "leg_br": (24, 0, 0), "leg_fr": (-24, 0, 0), "leg_bl": (-24, 0, 0), "tail": (0, 14, 0), "tail2": (0, 24, 0),
               "tail3": (0, 32, 0), "fin_l": (0, 0, 12), "fin_r": (0, 0, -12), "arm_l": (30, 0, 0), "arm_r": (-30, 0, 0), "tent_a": (14, 0, 6),
               "tent_b": (-14, 0, -6), "leg8_a": (0, 16, 0), "leg8_b": (0, -16, 0), "head": (0, 5, 0)},
    "attack": {"jaw": (36, 0, 0), "head": (10, 0, 0), "claw_l": (0, -22, 0), "claw_r": (0, 22, 0), "sting": (38, 0, 0), "tent_a": (-60, 0, 0),
               "tent_b": (-45, 0, 0)},
}
BASE_RULES["walk_b"] = {k: tuple(-v for v in r) for k, r in BASE_RULES["walk_a"].items()}

def _rx(t): c, s = math.cos(t), math.sin(t); return [[1, 0, 0], [0, c, -s], [0, s, c]]
def _ry(t): c, s = math.cos(t), math.sin(t); return [[c, 0, s], [0, 1, 0], [-s, 0, c]]
def _rz(t): c, s = math.cos(t), math.sin(t); return [[c, -s, 0], [s, c, 0], [0, 0, 1]]
def _mm(a, b): return [[sum(a[i][k] * b[k][j] for k in range(len(b))) for j in range(len(b[0]))] for i in range(len(a))]
def _rot(rx, ry, rz): return _mm(_ry(math.radians(ry)), _mm(_rx(math.radians(rx)), _rz(math.radians(rz))))
def _T(x, y, z): return [[1, 0, 0, x], [0, 1, 0, y], [0, 0, 1, z], [0, 0, 0, 1]]
def _S(x, y, z): return [[x, 0, 0, 0], [0, y, 0, 0], [0, 0, z, 0], [0, 0, 0, 1]]
def _R4(r): return [r[0] + [0], r[1] + [0], r[2] + [0], [0, 0, 0, 1]]

def part_pose(kind, part, pose):
    m = MODELS[kind]
    ov = m.get("overrides", {}).get(pose, {})
    v = ov.get(part["name"]) or ov.get(part["g"])
    if v is None: v = BASE_RULES.get(pose, {}).get(part["g"], (0, 0, 0))
    v = tuple(v)
    if len(v) < 9: v = v + (0, 0, 0, 1, 1, 1)[len(v) - 3:]
    return v

def pose_matrix(kind, part, pose):
    """block_display transformation (row-major 4x4): whole-body * pose rotation about pivot * static rotation about pivot * box"""
    rx, ry, rz, dx, dy, dz, sx, sy, sz = part_pose(kind, part, pose)
    a, b, pv = part["a"], part["b"], part["pivot"]
    M = _mm(_T(a[0], a[1], a[2]), _S(b[0] - a[0], b[1] - a[1], b[2] - a[2]))
    srx, sry, srz = part["rot"]; rp = part["rpivot"]
    M = _mm(_mm(_T(*rp), _mm(_R4(_rot(srx, sry, srz)), _T(-rp[0], -rp[1], -rp[2]))), M)
    L = _mm(_T(pv[0] + dx, pv[1] + dy, pv[2] + dz), _mm(_R4(_rot(rx, ry, rz)), _mm(_S(sx, sy, sz), _T(-pv[0], -pv[1], -pv[2]))))
    M = _mm(L, M)
    w = MODELS[kind].get("whole", {}).get(pose)
    if w:
        gp = w.get("pivot", (0, 0, 0))
        Gm = _mm(_T(gp[0], gp[1] + w.get("dy", 0), gp[2] + w.get("dz", 0)), _mm(_R4(_rot(w.get("rx", 0), w.get("ry", 0), w.get("rz", 0))), _T(-gp[0], -gp[1], -gp[2])))
        M = _mm(Gm, M)
    return [M[i][j] for i in range(4) for j in range(4)]

# ================================================================== previews (voxelised)
def voxels(kind, pose="idle", res=10):
    vox = {}
    for p in MODELS[kind]["parts"]:
        M = pose_matrix(kind, p, pose)
        sizes = [p["b"][i] - p["a"][i] for i in range(3)]
        steps = [max(2, int(sizes[i] * res * 1.8) + 1) for i in range(3)]
        for i in range(steps[0]):
            for j in range(steps[1]):
                for k in range(steps[2]):
                    u, v_, w = i / (steps[0] - 1), j / (steps[1] - 1), k / (steps[2] - 1)
                    x = M[0] * u + M[1] * v_ + M[2] * w + M[3]
                    y = M[4] * u + M[5] * v_ + M[6] * w + M[7]
                    z = M[8] * u + M[9] * v_ + M[10] * w + M[11]
                    vox[(round(x * res), round(y * res), round(z * res))] = ("minecraft:" + p["block"], {})
    return vox

def preview_all(outdir):
    import sys
    if "/home/claude/scripts" not in sys.path: sys.path.insert(0, "/home/claude/scripts")
    import iso
    from PIL import Image
    iso.C.update({
        "gray_concrete": (62, 66, 72), "white_concrete": (225, 228, 230), "gray_terracotta": (78, 62, 58), "pink_terracotta": (162, 78, 79),
        "red_terracotta": (143, 61, 47), "purple_terracotta": (118, 70, 86), "magenta_terracotta": (150, 88, 109), "green_terracotta": (76, 83, 42),
        "lime_terracotta": (104, 118, 53), "yellow_terracotta": (186, 133, 36), "brown_terracotta": (77, 51, 36), "black_terracotta": (37, 23, 16),
        "orange_terracotta": (162, 84, 38), "light_gray_terracotta": (135, 107, 98), "smooth_sandstone": (224, 214, 170), "sandstone": (216, 203, 155),
        "brown_wool": (114, 72, 41), "black_wool": (21, 21, 26), "white_wool": (234, 236, 236), "orange_wool": (241, 118, 20), "light_gray_wool": (142, 142, 135),
        "tuff": (108, 109, 102), "polished_tuff": (98, 104, 100), "bone_block": (229, 225, 207), "calcite": (223, 224, 220), "packed_mud": (142, 106, 79),
        "mossy_cobblestone": (101, 118, 82), "nether_wart_block": (115, 3, 2), "smooth_quartz": (236, 230, 223), "yellow_concrete": (241, 175, 21),
        "orange_concrete": (224, 97, 1), "red_concrete": (142, 33, 33), "black_concrete": (8, 10, 15)})
    imgs = []
    for kind in MODELS:
        alt = MODELS[kind].get("special_pose") or "attack"
        for pz in ("idle", "attack") + ((alt,) if alt != "attack" else ()):
            v = voxels(kind, pz)
            path = f"{outdir}/wild_{kind}{'' if pz == 'idle' else '_' + pz}.png"
            iso.render(v, path, title=f"{kind} ({pz}) - {len(MODELS[kind]['parts'])} parts", S=4)
            if pz == "attack": imgs.append(path)
    ims = [Image.open(p) for p in imgs]
    Wd = max(i.width for i in ims); Ht = max(i.height for i in ims)
    cols = 4; rows = (len(ims) + cols - 1) // cols
    g = Image.new("RGB", (Wd * cols, Ht * rows), (12, 12, 20))
    for k, im in enumerate(ims): g.paste(im, ((k % cols) * Wd + (Wd - im.width) // 2, (k // cols) * Ht + (Ht - im.height) // 2))
    g.save(f"{outdir}/wild_all.png")
