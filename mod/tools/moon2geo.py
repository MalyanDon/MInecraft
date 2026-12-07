"""Moon mob display rigs (moon/mobs_rigs.py: parts with rest pose c/q and alternate pose cB/qB) -> GeckoLib bodies.
The body rides the mob's vanilla base exactly like the display parts did, so the model is shifted down by the base's
seat height (ATT, same numbers as stage_d BASE). Animations come from wild2geo: walk = rest <-> pose B, attack = pose B."""
import os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(__file__))
import wild2geo, boss2geo

boss2geo.STYLE.update({
    "black_stained_glass": ("smooth", (26, 24, 30), (50, 46, 56)), "gray_stained_glass": ("smooth", (70, 72, 78), (96, 98, 104)),
    "white_stained_glass": ("smooth", (220, 226, 230), (240, 244, 246)), "lime_stained_glass": ("smooth", (120, 200, 40), (170, 240, 90)),
    "purple_stained_glass": ("smooth", (120, 50, 170), (160, 90, 210)), "cyan_concrete": ("smooth", (22, 120, 136), (40, 150, 166)),
    "magenta_concrete": ("smooth", (170, 48, 160), (200, 80, 190)), "gray_carpet": ("fur", (62, 68, 72), (48, 52, 56)),
    "iron_bars": ("metal", (110, 112, 116), (160, 162, 166)), "mud_bricks": ("bricks", (138, 104, 78), (110, 82, 60)),
    "polished_basalt": ("streaks", (88, 88, 92), (66, 66, 72)), "sculk": ("crying", (12, 30, 40), (40, 160, 170)),
    "slime_block": ("smooth", (110, 190, 90), (150, 220, 120)), "smooth_stone": ("smooth", (160, 160, 160), (140, 140, 140)),
    "tuff_bricks": ("bricks", (98, 102, 92), (76, 80, 70)), "verdant_froglight": ("glow", (210, 240, 190), (240, 255, 220)),
    "warped_wart_block": ("rough", (22, 120, 116), (14, 90, 86)), "white_terracotta": ("hide", (210, 178, 160), (190, 158, 140)),
})
ATT = {"mite": 0.3, "crawler": 1.17, "stalker": 2.73, "drifter": 0.8, "golem": 3.3, "mooncalf": 2.8, "selenite": 2.24, "spitter": 2.24,
       "brute": 3.12, "mdrone": 1.8, "turret": 1.2, "miner": 2.15, "sentinel": 3.12, "wraith": 1.6}

def qmat(q):
    x, y, z, w = q
    return np.array([[1 - 2 * (y * y + z * z), 2 * (x * y - z * w), 2 * (x * z + y * w)],
                     [2 * (x * y + z * w), 1 - 2 * (x * x + z * z), 2 * (y * z - x * w)],
                     [2 * (x * z - y * w), 2 * (y * z + x * w), 1 - 2 * (x * x + y * y)]])

def disp(c, q, s, att):
    R = qmat(q); L = R @ np.diag(s)
    M = np.eye(4); M[:3, :3] = L; M[:3, 3] = np.array(c) - L @ np.array([0.5, 0.5, 0.5]) - np.array([0, att, 0])
    return M

if __name__ == "__main__":
    sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "moon"))
    import mobs_rigs as mr
    out = sys.argv[1]
    for k in (sys.argv[2:] or list(ATT)):
        rig = mr.RIGS[k]; att = ATT[k]
        parts = [{"name": f"q{i}", "block": p["b"].replace("minecraft:", "").split("[")[0], "bright": p["glow"],
                  "pivot": tuple(np.array(p["c"]) - np.array([0, att, 0]))} for i, p in enumerate(rig)]
        A = [disp(p["c"], p["q"], p["s"], att) for p in rig]; B = [disp(p["cB"], p["qB"], p["s"], att) for p in rig]
        pm = {"idle": A, "walk_a": A, "walk_b": B, "attack": B}
        print(k, wild2geo.build(f"moon_{k}", parts, pm, ["idle", "walk_a", "walk_b", "attack"], None, out))
