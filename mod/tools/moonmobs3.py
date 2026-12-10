"""Moon mobs v3: the v2 designs with bevelled (rounded) forms. Same bones/animations."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
import moonmobs
from beasts3 import _bevelled

import copy
def add_run(m):
    """run = the walk cycle, 35% faster and 40% bigger, leaning into it"""
    w = m.anims.get("move.walk")
    if not w or "move.run" in m.anims: return m
    k = 0.65; amp = 1.4
    r = {"length": round(w["length"] * k, 3), "loop": True, "bones": {}}
    for bn, chs in w["bones"].items():
        r["bones"][bn] = {}
        for ch, fr in chs.items():
            out = []
            for f in fr:
                v = tuple(x * (amp if ch == "rotation" else 1.25) for x in f[1])
                out.append((round(f[0] * k, 4), v) + tuple(f[2:]))
            r["bones"][bn][ch] = out
    body = r["bones"].setdefault("body", {}).setdefault("rotation", [(0, (0, 0, 0))])
    r["bones"]["body"]["rotation"] = [(f[0], (f[1][0] - 10, f[1][1], f[1][2])) + tuple(f[2:]) for f in body]
    m.anims["move.run"] = r
    return m

if __name__ == "__main__":
    out = sys.argv[1]
    for n in (sys.argv[2:] or list(moonmobs.ALL)):
        m = add_run(_bevelled(moonmobs.ALL[n], min_dim=2.2))
        m.export(out, tex_w=512, density=2, yoff=-moonmobs.ATT[n] * 16)
        print(n, len(m.bones), "bones", sum(len(b.cubes) for b in m.bones), "cubes")
