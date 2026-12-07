"""Convert Wild Earth display rigs (wild/wild_models.py: parts with per-pose 4x4 display matrices) into GeckoLib 5 assets.
One bone per part, pivot = the part's joint pivot (hip/shoulder/neck), so poses rotate limbs in arcs.
Animations: misc.idle (breathing), move.walk (walk_a <-> walk_b), attack.swing (idle -> attack -> idle),
pose.<special> (crouch / stand / hood / lurk / beat, held), misc.die (falls on its side).
Glow comes only from parts the rig marks bright (eyes)."""
import json, math, os, sys
import numpy as np
from PIL import Image

sys.path.insert(0, os.path.dirname(__file__))
from rig2geo import to_model, pos_model, bedrock_rot
import boss2geo

P = 16.0
boss2geo.STYLE.update({
    "black_terracotta": ("hide", (40, 26, 20), (26, 16, 12)), "brown_terracotta": ("hide", (82, 54, 38), (62, 40, 28)),
    "gray_terracotta": ("hide", (62, 46, 40), (46, 34, 30)), "green_terracotta": ("hide", (78, 86, 44), (58, 66, 32)),
    "lime_terracotta": ("hide", (106, 120, 56), (84, 98, 42)), "magenta_terracotta": ("hide", (150, 88, 108), (122, 68, 88)),
    "orange_terracotta": ("hide", (164, 86, 40), (134, 66, 28)), "pink_terracotta": ("hide", (164, 80, 80), (136, 62, 62)),
    "purple_terracotta": ("hide", (118, 70, 86), (96, 54, 70)), "red_terracotta": ("hide", (144, 62, 48), (116, 46, 36)),
    "yellow_terracotta": ("hide", (188, 134, 38), (160, 110, 28)),
    "brown_wool": ("fur", (116, 74, 42), (88, 54, 30)), "light_gray_wool": ("fur", (144, 144, 136), (118, 118, 112)),
    "orange_wool": ("fur", (232, 116, 24), (196, 90, 16)), "white_wool": ("fur", (232, 234, 234), (204, 206, 206)),
    "bone_block": ("streaks", (228, 224, 206), (200, 196, 176)), "gray_concrete": ("smooth", (56, 60, 64), (44, 46, 50)),
    "red_concrete": ("smooth", (142, 34, 34), (112, 24, 24)), "white_concrete": ("smooth", (208, 214, 214), (190, 196, 196)),
    "mossy_cobblestone": ("rough", (108, 116, 94), (78, 92, 60)), "nether_wart_block": ("rough", (118, 6, 6), (90, 2, 2)),
    "packed_mud": ("rough", (142, 106, 80), (118, 86, 62)), "polished_tuff": ("smooth", (98, 104, 100), (82, 88, 84)),
    "smooth_quartz": ("smooth", (236, 230, 222), (220, 214, 206)), "smooth_sandstone": ("smooth", (222, 212, 168), (204, 194, 150)),
    "black_concrete": ("smooth", (16, 16, 20), (30, 30, 34)), "yellow_concrete": ("smooth", (240, 190, 30), (255, 220, 90)),
    "orange_concrete": ("smooth", (224, 98, 2), (240, 130, 30)),
})
_orig_paint = boss2geo.paint
def paint(block, seed):
    st = boss2geo.STYLE.get(block.split("[")[0], ("rough", (120, 120, 120), (90, 90, 90)))[0]
    if st in ("hide", "fur"):
        import random
        from PIL import ImageDraw
        _, base, acc = boss2geo.STYLE[block]
        rng = random.Random(seed); S = 64
        im = boss2geo._noise(rng, base, 5 if st == "hide" else 9); d = ImageDraw.Draw(im)
        if st == "fur":
            for _ in range(160):
                x, y = rng.randrange(S), rng.randrange(S)
                d.line([(x, y), (x + rng.randint(-1, 1), y + rng.randint(2, 5))], fill=acc + (255,))
        else:
            for _ in range(40):
                x, y = rng.randrange(S), rng.randrange(S); r = rng.randint(2, 5)
                d.ellipse([x - r, y - r, x + r, y + r], fill=boss2geo._shade(base, rng.uniform(0.88, 1.08)) + (255,))
        return im, False
    im, _ = _orig_paint(block, seed)
    return im, False

def decompose(L):
    s = np.linalg.norm(L, axis=0); s[s < 1e-9] = 1e-9
    R = L / s
    if np.linalg.det(R) < 0: R[:, 0] *= -1; s[0] *= -1
    return R, s

def mat2q(R):
    t = R[0, 0] + R[1, 1] + R[2, 2]
    if t > 0:
        S = math.sqrt(t + 1.0) * 2; return [(R[2, 1] - R[1, 2]) / S, (R[0, 2] - R[2, 0]) / S, (R[1, 0] - R[0, 1]) / S, 0.25 * S]
    if R[0, 0] > R[1, 1] and R[0, 0] > R[2, 2]:
        S = math.sqrt(1.0 + R[0, 0] - R[1, 1] - R[2, 2]) * 2; return [0.25 * S, (R[0, 1] + R[1, 0]) / S, (R[0, 2] + R[2, 0]) / S, (R[2, 1] - R[1, 2]) / S]
    if R[1, 1] > R[2, 2]:
        S = math.sqrt(1.0 + R[1, 1] - R[0, 0] - R[2, 2]) * 2; return [(R[0, 1] + R[1, 0]) / S, 0.25 * S, (R[1, 2] + R[2, 1]) / S, (R[0, 2] - R[2, 0]) / S]
    S = math.sqrt(1.0 + R[2, 2] - R[0, 0] - R[1, 1]) * 2; return [(R[0, 2] + R[2, 0]) / S, (R[1, 2] + R[2, 1]) / S, 0.25 * S, (R[1, 0] - R[0, 1]) / S]

def bvec(v):  # rig-space vector/point -> bedrock px (x mirrored, z flipped twice = kept? see pos_model)
    m = pos_model(v); return [round(-m[0] * P, 4), round(m[1] * P, 4), round(m[2] * P, 4)]

def build(name, parts, pose_mats, poses, special, outdir, modid="beastsmp"):
    """parts: [{name, block, bright, pivot}], pose_mats[pose][i] = 4x4 numpy display matrix (unit cube -> rig space)."""
    blocks = []
    for p in parts:
        b = p["block"].split("[")[0]
        if b not in blocks: blocks.append(b)
    cols, TS = 4, 64
    W = cols * TS; H = ((len(blocks) + cols - 1) // cols) * TS
    W2 = 1 << (W - 1).bit_length(); H2 = 1 << (H - 1).bit_length()
    tex = Image.new("RGBA", (W2, H2), (0, 0, 0, 0)); glow = Image.new("RGBA", (W2, H2), (0, 0, 0, 0))
    tile = {}
    bright = {p["block"].split("[")[0] for p in parts if p.get("bright")}
    for i, b in enumerate(blocks):
        x, y = (i % cols) * TS, (i // cols) * TS; tile[b] = (x, y)
        im, _ = paint(b, i * 13 + len(name)); tex.paste(im, (x, y))
        if b in bright: glow.paste(im, (x, y))

    bones = [{"name": "root", "pivot": [0, 0, 0]}]
    keys = {pose: {} for pose in poses}
    minx = miny = minz = 1e9; maxx = maxy = maxz = -1e9
    for i, p in enumerate(parts):
        M = pose_mats["idle"][i]; L = M[:3, :3]; t = M[:3, 3]
        R, s = decompose(L)
        c = t + L @ np.array([0.5, 0.5, 0.5])
        b = p["block"].split("[")[0]; tx, ty = tile[b]
        size = [abs(v) * P for v in s]
        ctr = bvec(c)
        origin = [round(ctr[k] - size[k] / 2, 4) for k in range(3)]
        def fuv(w, h): return {"uv": [tx + 1, ty + 1], "uv_size": [max(1, min(62, round(w))), max(1, min(62, round(h)))]}
        uv = {"north": fuv(size[0], size[1]), "south": fuv(size[0], size[1]), "east": fuv(size[2], size[1]), "west": fuv(size[2], size[1]),
              "up": fuv(size[0], size[2]), "down": fuv(size[0], size[2])}
        piv = np.array(p["pivot"], float)
        bn = f"p{i}_{p['name']}"[:40]
        bones.append({"name": bn, "parent": "root", "pivot": bvec(piv), "cubes": [{"origin": origin, "size": [round(v, 4) for v in size],
                      "pivot": ctr, "rotation": bedrock_rot(to_model(mat2q(R))), "uv": uv}]})
        for corner in ((0, 0, 0), (1, 1, 1)):
            q = t + L @ np.array(corner, float)
            minx, miny, minz = min(minx, q[0]), min(miny, q[1]), min(minz, q[2]); maxx, maxy, maxz = max(maxx, q[0]), max(maxy, q[1]), max(maxz, q[2])
        # pose deltas: D = M_pose * M_idle^-1, expressed as rotation about the joint pivot + translation + scale
        Mi = np.eye(4); Mi[:3, :3] = L; Mi[:3, 3] = t
        for pose in poses:
            if pose == "idle": continue
            Mp = np.eye(4); Mp[:3, :3] = pose_mats[pose][i][:3, :3]; Mp[:3, 3] = pose_mats[pose][i][:3, 3]
            D = Mp @ np.linalg.inv(Mi)
            Ld = D[:3, :3]; Rd, sd = decompose(Ld)
            d = (D @ np.append(piv, 1))[:3] - piv
            rot = bedrock_rot(to_model(mat2q(Rd)))
            if max(abs(v) for v in rot) < 0.05 and np.linalg.norm(d) < 1e-4 and np.allclose(sd, 1, atol=1e-3): continue
            k = {"rotation": rot, "position": bvec(d)}
            if not np.allclose(sd, 1, atol=1e-3): k["scale"] = [round(float(abs(v)), 4) for v in sd]
            keys[pose][bn] = k

    zero = {"rotation": [0, 0, 0], "position": [0, 0, 0], "scale": [1, 1, 1]}
    def track(frames):  # frames: [(time, keyset or None)] -> bones
        out = {}
        names = set().union(*[set(k or {}) for _, k in frames])
        for bn in names:
            ch = {}
            for t, k in frames:
                kv = (k or {}).get(bn, {})
                for c in ("rotation", "position", "scale"):
                    if any(c in (kk or {}).get(bn, {}) for _, kk in frames):
                        ch.setdefault(c, {})[f"{t:.2f}"] = kv.get(c, zero[c])
            out[bn] = ch
        return out
    L_ = max(maxx - minx, maxz - minz)
    anims = {
        "misc.idle": {"loop": True, "animation_length": 3.0, "bones": {"root": {"scale": {"0.0": [1, 1, 1], "1.5": [1.0, 1.02, 1.01], "3.0": [1, 1, 1]}}}},
        "move.walk": {"loop": True, "animation_length": 0.8, "bones": track([(0.0, keys.get("walk_a")), (0.4, keys.get("walk_b")), (0.8, keys.get("walk_a"))])},
        "attack.swing": {"loop": False, "animation_length": 0.6, "bones": track([(0.0, None), (0.2, keys.get("attack")), (0.6, None)])},
        "misc.die": {"loop": "hold_on_last_frame", "animation_length": 1.0,
                     "bones": {"root": {"rotation": {"0.0": [0, 0, 0], "1.0": [0, 0, 90]}, "position": {"0.0": [0, 0, 0], "1.0": [0, round((maxx - minx) * 8, 2), 0]}}}},
    }
    if special:
        anims[f"pose.{special}"] = {"loop": "hold_on_last_frame", "animation_length": 0.3, "bones": track([(0.0, None), (0.3, keys.get(special))])}
    geo = {"format_version": "1.12.0", "minecraft:geometry": [{"description": {
        "identifier": f"geometry.{name}", "texture_width": W2, "texture_height": H2,
        "visible_bounds_width": round(L_ + 2, 1), "visible_bounds_height": round(maxy + 1.5, 1), "visible_bounds_offset": [0, round(maxy / 2, 2), 0]},
        "bones": bones}]}
    base = os.path.join(outdir, "assets", modid)
    for sub in ("geckolib/models/entity", "geckolib/animations/entity", "textures/entity"):
        os.makedirs(os.path.join(base, sub), exist_ok=True)
    json.dump(geo, open(os.path.join(base, "geckolib/models/entity", f"{name}.geo.json"), "w"))
    json.dump({"format_version": "1.8.0", "animations": anims}, open(os.path.join(base, "geckolib/animations/entity", f"{name}.animation.json"), "w"))
    tex.save(os.path.join(base, "textures/entity", f"{name}.png")); glow.save(os.path.join(base, "textures/entity", f"{name}_glowmask.png"))
    return dict(parts=len(parts), w=round(maxx - minx, 2), h=round(maxy - miny, 2), l=round(maxz - minz, 2), feet=round(miny, 2))

if __name__ == "__main__":
    sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "wild"))
    import wild_models as wm
    out = sys.argv[1]; kinds = sys.argv[2:] or list(wm.MODELS)
    dims = {}
    for k in kinds:
        m = wm.MODELS[k]
        pm = {pose: [np.array(wm.pose_matrix(k, p, pose), float).reshape(4, 4) for p in m["parts"]] for pose in m["poses"]}
        parts = [{"name": p["name"], "block": p["block"], "bright": p.get("bright"), "pivot": p["pivot"]} for p in m["parts"]]
        dims[k] = build(k, parts, pm, m["poses"], m.get("special_pose"), out)
        print(k, dims[k])
    json.dump(dims, open(os.path.join(os.path.dirname(__file__), "wild_dims.json"), "w"), indent=1)
