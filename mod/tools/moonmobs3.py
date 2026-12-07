"""Moon mobs v3: the v2 designs with bevelled (rounded) forms. Same bones/animations."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
import moonmobs
from beasts3 import _bevelled

if __name__ == "__main__":
    out = sys.argv[1]
    for n in (sys.argv[2:] or list(moonmobs.ALL)):
        m = _bevelled(moonmobs.ALL[n], min_dim=2.2)
        m.export(out, tex_w=512, density=2, yoff=-moonmobs.ATT[n] * 16)
        print(n, len(m.bones), "bones", sum(len(b.cubes) for b in m.bones), "cubes")
