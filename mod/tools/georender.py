"""Software preview renderer for GeckoLib/bedrock geo.json + animation + texture (what the game will show, roughly).
Bedrock -> model space: x mirrored; bone rot (bx,by,bz) -> model euler (-bx,-by,bz) as M=Rz*Ry*Rx; anim pos x negated.
Bone: M = parent * T(pos) * T(pivot) * R * T(-pivot). Each face is drawn texel by texel (painter's algorithm) with
nearest sampling and simple directional light. usage: georender.py name out.png [anim time ...]"""
import json, math, os, sys
import numpy as np
from PIL import Image, ImageDraw

sys.path.insert(0, os.path.dirname(__file__))
from beastkit import euler

def load(base, name):
    g = json.load(open(f"{base}/geckolib/models/entity/{name}.geo.json"))["minecraft:geometry"][0]
    a = json.load(open(f"{base}/geckolib/animations/entity/{name}.animation.json"))["animations"]
    tex = Image.open(f"{base}/textures/entity/{name}.png").convert("RGBA")
    return g, a, tex

def interp(track, t, length):
    ks = sorted((float(k), v) for k, v in track.items())
    if not ks: return None
    if t <= ks[0][0]: return np.array(ks[0][1], float)
    if t >= ks[-1][0]: return np.array(ks[-1][1], float)
    for (t0, v0), (t1, v1) in zip(ks, ks[1:]):
        if t0 <= t <= t1:
            f = 0 if t1 == t0 else (t - t0) / (t1 - t0)
            return np.array(v0, float) * (1 - f) + np.array(v1, float) * f

def bone_mats(g, anims=(), t=0.0):
    mats, by = {}, {b["name"]: b for b in g["bones"]}
    def M(b):
        if b["name"] in mats: return mats[b["name"]]
        piv = np.array(b["pivot"], float) * [-1, 1, 1]
        rot = np.array(b.get("rotation", [0, 0, 0]), float)
        pos = np.zeros(3)
        for a in anims:
            tr = a["bones"].get(b["name"], {})
            if "rotation" in tr:
                v = interp(tr["rotation"], t, a["animation_length"])
                if v is not None: rot = rot + v
            if "position" in tr:
                v = interp(tr["position"], t, a["animation_length"])
                if v is not None: pos = pos + v
        R = euler([-rot[0], -rot[1], rot[2]])
        L = np.eye(4); L[:3, :3] = R
        T1 = np.eye(4); T1[:3, 3] = piv; T0 = np.eye(4); T0[:3, 3] = -piv; TP = np.eye(4); TP[:3, 3] = pos * [-1, 1, 1]
        loc = TP @ T1 @ L @ T0
        m = (M(by[b["parent"]]) @ loc) if b.get("parent") else loc
        mats[b["name"]] = m; return m
    for b in g["bones"]: M(b)
    return mats

FACES = {  # face -> (corner order on the unit cube as (u0v0, u1v0, u1v1, u0v1)), normal ; in bedrock cube space
    "north": ([(1, 1, 0), (0, 1, 0), (0, 0, 0), (1, 0, 0)], (0, 0, -1)),
    "south": ([(0, 1, 1), (1, 1, 1), (1, 0, 1), (0, 0, 1)], (0, 0, 1)),
    "east":  ([(1, 1, 1), (1, 1, 0), (1, 0, 0), (1, 0, 1)], (1, 0, 0)),
    "west":  ([(0, 1, 0), (0, 1, 1), (0, 0, 1), (0, 0, 0)], (-1, 0, 0)),
    "up":    ([(1, 1, 1), (0, 1, 1), (0, 1, 0), (1, 1, 0)], (0, 1, 0)),
    "down":  ([(1, 0, 0), (0, 0, 0), (0, 0, 1), (1, 0, 1)], (0, -1, 0)),
}

def quads(g, tex, mats):
    out = []
    W, H = tex.size; tp = tex.load()
    for b in g["bones"]:
        Mb = mats[b["name"]]
        for c in b.get("cubes", []):
            o = np.array(c["origin"], float); s = np.array(c["size"], float); inf = c.get("inflate", 0)
            o = o - inf; s = s + 2 * inf
            Rc = np.eye(4)
            if "rotation" in c:
                piv = np.array(c["pivot"], float) * [-1, 1, 1]; r = c["rotation"]
                R = euler([-r[0], -r[1], r[2]])
                T1 = np.eye(4); T1[:3, 3] = piv; T0 = np.eye(4); T0[:3, 3] = -piv; L = np.eye(4); L[:3, :3] = R
                Rc = T1 @ L @ T0
            for fname, (corners, nrm) in FACES.items():
                f = c["uv"].get(fname)
                if not f: continue
                u0, v0 = f["uv"]; uw, vh = f["uv_size"]
                P = []
                for (cx, cy, cz) in corners:
                    p = o + s * [cx, cy, cz]          # bedrock coords
                    p = np.array([-p[0], p[1], p[2], 1.0])  # -> model space
                    P.append((Mb @ Rc @ p)[:3])
                P = np.array(P)
                n = np.cross(P[1] - P[0], P[3] - P[0]); nn = np.linalg.norm(n)
                n = n / nn if nn > 1e-9 else n
                nu, nv = max(1, int(round(abs(uw)))), max(1, int(round(abs(vh))))
                for j in range(nv):
                    for i in range(nu):
                        tx, ty = int(u0 + i), int(v0 + j)
                        if not (0 <= tx < W and 0 <= ty < H): continue
                        col = tp[tx, ty]
                        if col[3] < 8: continue
                        a, bq = i / nu, j / nv; a2, b2 = (i + 1) / nu, (j + 1) / nv
                        def at(uu, vv):
                            top = P[0] + (P[1] - P[0]) * uu; bot = P[3] + (P[2] - P[3]) * uu
                            return top + (bot - top) * vv
                        out.append(([at(a, bq), at(a2, bq), at(a2, b2), at(a, b2)], col, n))
    return out

def render(g, tex, mats, yaw=35, pitch=20, size=420, bg=(28, 30, 36), scale=None, light=(0.4, 0.8, -0.45)):
    qs = quads(g, tex, mats)
    R = euler([pitch, yaw, 0])
    pts = np.array([p for q in qs for p in q[0]])
    view = (R @ pts.T).T
    lo, hi = view.min(0), view.max(0)
    span = max(hi[0] - lo[0], hi[1] - lo[1]) or 1
    k = scale or (size * 0.86 / span)
    cx, cy = (lo[0] + hi[0]) / 2, (lo[1] + hi[1]) / 2
    L = np.array(light); L = L / np.linalg.norm(L)
    items = []
    for poly, col, n in qs:
        vp = [(R @ p) for p in poly]
        z = sum(v[2] for v in vp) / 4
        nw = R @ n
        if nw[2] > 0.02: continue          # back faces (camera looks along +z)
        sh = 0.55 + 0.45 * max(0, float(np.dot(n, -L) * -1 if False else np.dot(n, L)))
        c = tuple(int(min(255, col[i] * sh)) for i in range(3))
        items.append((z, [(size / 2 + (v[0] - cx) * k, size / 2 - (v[1] - cy) * k) for v in vp], c))
    items.sort(key=lambda it: -it[0])
    im = Image.new("RGB", (size, size), bg); d = ImageDraw.Draw(im)
    for z, poly, c in items: d.polygon(poly, fill=c, outline=c)
    return im

def sheet(base, name, out, poses=(("idle", None, 0.0),), views=((35, 18), (90, 8), (200, 22)), size=360):
    g, A, tex = load(base, name)
    rows = []
    for label, an, t in poses:
        mats = bone_mats(g, [A[an]] if an else [], t)
        row = [render(g, tex, mats, yaw=y, pitch=p, size=size) for y, p in views]
        rows.append((label, row))
    W = size * len(views); im = Image.new("RGB", (W, (size + 22) * len(rows)), (20, 20, 24)); d = ImageDraw.Draw(im)
    for r, (label, row) in enumerate(rows):
        d.text((8, r * (size + 22) + 4), label, fill=(230, 230, 230))
        for c, img in enumerate(row): im.paste(img, (c * size, r * (size + 22) + 22))
    im.save(out); return out

if __name__ == "__main__":
    base, name, out = sys.argv[1], sys.argv[2], sys.argv[3]
    sheet(base, name, out)
