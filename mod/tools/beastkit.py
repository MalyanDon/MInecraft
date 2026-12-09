"""Beast kit: author GeckoLib creatures in Python, vanilla style.

Authoring space ("model space"): pixels (16 = 1 block), y up, the creature FACES -Z (front = north, like Blockbench),
+x = the creature's left. Rotations are Euler degrees (ax, ay, az) applied as M = Rz*Ry*Rx (verified convention).
Export to bedrock/GeckoLib: x mirrored -> point (-x, y, z), rotation (-ax, -ay, az), anim position (-dx, dy, dz).

Textures: one texel per model pixel (like vanilla mobs). Every cube face gets its own rectangle in the atlas, painted
by the cube's painter (crisp pixel art: fur noise, belly/back shading, stripes, spots, eyes ...).
"""
import json, math, os, random
import numpy as np
from PIL import Image, ImageDraw

# ------------------------------------------------------------------ math
def rx(a): c, s = math.cos(a), math.sin(a); return np.array([[1, 0, 0], [0, c, -s], [0, s, c]])
def ry(a): c, s = math.cos(a), math.sin(a); return np.array([[c, 0, s], [0, 1, 0], [-s, 0, c]])
def rz(a): c, s = math.cos(a), math.sin(a); return np.array([[c, -s, 0], [s, c, 0], [0, 0, 1]])
def euler(r): r = np.radians(r); return rz(r[2]) @ ry(r[1]) @ rx(r[0])
def M4(R=None, t=(0, 0, 0)):
    M = np.eye(4)
    if R is not None: M[:3, :3] = R
    M[:3, 3] = t; return M

# ------------------------------------------------------------------ colours / painting
def clamp(c): return tuple(int(max(0, min(255, v))) for v in c)
def mix(a, b, t): return tuple(a[i] * (1 - t) + b[i] * t for i in range(3))
def shade(c, f): return clamp([v * f for v in c])

class Paint:
    """A face painter. Called as paint(face, w, h, rng, cube) -> RGBA image (w x h).
    face in north/south/east/west/up/down (bedrock names after export; 'north' = front)."""
    def __init__(self, base, belly=None, back=None, noise=0.08, speck=None, pattern=None, glow=False, overlay=None):
        self.base, self.belly, self.back, self.noise = base, belly, back, noise
        self.speck, self.pattern, self.glow, self.overlay = speck, pattern, glow, overlay
    def __call__(self, face, w, h, rng, cube):
        im = Image.new("RGBA", (w, h)); px = im.load()
        for y in range(h):
            for x in range(w):
                c = self.base
                t = y / max(1, h - 1)
                if face in ("north", "south", "east", "west"):
                    if self.back is not None: c = mix(self.back, c, min(1, t * 2.2))
                    if self.belly is not None and t > 0.62: c = mix(c, self.belly, min(1, (t - 0.62) * 2.6))
                elif face == "up" and self.back is not None: c = self.back
                elif face == "down" and self.belly is not None: c = self.belly
                f = 1 + rng.uniform(-self.noise, self.noise)
                if face == "up": f *= 1.06
                if face == "down": f *= 0.82
                c = shade(c, f)
                if self.speck and rng.random() < self.speck[1]: c = self.speck[0]
                px[x, y] = clamp(c) + (255,)
        if self.pattern: self.pattern(im, face, rng, cube)
        if self.overlay: self.overlay(im, face, rng, cube)
        return im

class Fur(Paint):
    """realistic fur: dorsal->flank->belly gradient, short directional strands, darker edges (ambient occlusion)"""
    def __init__(self, base, belly=None, back=None, strand=0.45, dark=0.86, light=1.09, tip=None, **kw):
        super().__init__(base, belly, back, noise=0.035, **kw)
        self.strand, self.dark, self.light, self.tip = strand, dark, light, tip
    def __call__(self, face, w, h, rng, cube):
        ov, self.overlay = self.overlay, None
        im = super().__call__(face, w, h, rng, cube); px = im.load()
        self.overlay = ov
        # strands: short streaks flowing down (sides) / back-to-front (top)
        for _ in range(int(w * h * self.strand / 3)):
            x, y = rng.randrange(w), rng.randrange(h)
            f = self.light if rng.random() < 0.5 else self.dark
            L = rng.randint(2, 4)
            for k in range(L):
                yy = y + k if face != "up" else y
                xx = x if face != "up" else x + k
                if 0 <= xx < w and 0 <= yy < h:
                    c = px[xx, yy]; px[xx, yy] = clamp([v * (1 + (f - 1) * (1 - k / L)) for v in c[:3]]) + (255,)
        # ambient occlusion on the lower edge of side faces, soft rim light on the top edge
        if face in ("north", "south", "east", "west") and h >= 4:
            for x in range(w):
                for k, f in ((h - 1, 0.78), (h - 2, 0.88), (0, 1.08)):
                    c = px[x, k]; px[x, k] = clamp([v * f for v in c[:3]]) + (255,)
        if self.tip and face in ("north", "south", "east", "west"):
            for x in range(w):
                for y in range(h - max(1, h // 4), h):
                    if rng.random() < 0.55: px[x, y] = clamp(mix(px[x, y][:3], self.tip, 0.6)) + (255,)
        if self.overlay: self.overlay(im, face, rng, cube)
        return im

def stripes(color, every=4, width=1, wobble=1, faces=("east", "west", "up"), axis="v"):
    """dark stripes across a face (tiger)"""
    def f(im, face, rng, cube):
        if face not in faces: return
        w, h = im.size; px = im.load()
        n = w if axis == "v" else h
        for s0 in range(1, n, every):
            off = 0
            for k in range(h if axis == "v" else w):
                off = max(-wobble, min(wobble, off + rng.choice((-1, 0, 0, 1))))
                for d in range(width):
                    a = s0 + off + d
                    if axis == "v" and 0 <= a < w and rng.random() > 0.08: px[a, k] = clamp(color) + (255,)
                    if axis == "h" and 0 <= a < h and rng.random() > 0.08: px[k, a] = clamp(color) + (255,)
    return f

def spots(color, n=6, r=1, faces=("east", "west", "up")):
    def f(im, face, rng, cube):
        if face not in faces: return
        w, h = im.size; d = ImageDraw.Draw(im)
        for _ in range(max(1, n * w * h // 200)):
            x, y = rng.randrange(w), rng.randrange(h)
            d.rectangle([x, y, x + r - 1, y + r - 1], fill=clamp(color) + (255,))
    return f

def eyes(iris, pupil=(10, 8, 8), y=None, gap=None, size=2, glow=False, brow=None):
    """paints a pair of eyes on the front (north) face"""
    def f(im, face, rng, cube):
        if face != "north": return
        w, h = im.size; px = im.load()
        yy = h // 3 if y is None else y
        g = max(1, w // 4) if gap is None else gap
        for cx in (w // 2 - g - size // 2, w // 2 + g - (size + 1) // 2):
            for dx in range(size):
                for dy in range(max(1, size - 1)):
                    X, Y = cx + dx, yy + dy
                    if 0 <= X < w and 0 <= Y < h: px[X, Y] = clamp(iris) + (255,)
            if 0 <= cx + size // 2 < w and 0 <= yy < h: px[cx + (size // 2 if size > 1 else 0), yy] = clamp(pupil) + (255,)
            if brow and 0 <= yy - 1 < h:
                for dx in range(size + 1):
                    if 0 <= cx + dx - 1 < w: px[cx + dx - 1, yy - 1] = clamp(brow) + (255,)
    f.glow_rgb = iris if glow else None
    return f

def cat_face(iris=(226, 170, 40), line=(40, 26, 20)):
    """big-cat eyes on a cranium front face: almond eye, dark eye-line, black slit pupil, light patch above"""
    def f(im, face, rng, cube):
        if face != "north": return
        w, h = im.size; px = im.load()
        ey = int(h * 0.55)
        for side in (-1, 1):
            cx = w // 2 + side * int(w * 0.24)
            for dx in range(-2, 3):
                for dy in range(-1, 2):
                    X, Y = cx + dx, ey + dy
                    if not (0 <= X < w and 0 <= Y < h): continue
                    if abs(dx) == 2 and dy != 0: continue
                    px[X, Y] = clamp(iris) + (255,)
            for dy in (-1, 0, 1):
                if 0 <= ey + dy < h: px[cx, ey + dy] = (12, 8, 6, 255)
            for dx in range(-3, 4):          # eye-line below + outer corner flick
                X = cx + dx
                if 0 <= X < w and 0 <= ey + 2 < h: px[X, ey + 2] = clamp(line) + (255,)
            X = cx + side * 3
            if 0 <= X < w and 0 <= ey + 1 < h: px[X, ey + 1] = clamp(line) + (255,)
            for dx in range(-2, 3):          # light brow patch
                X = cx + dx
                if 0 <= X < w and 0 <= ey - 3 < h: px[X, ey - 3] = clamp(mix(px[X, ey - 3][:3], (250, 236, 200), 0.5)) + (255,)
        for y in range(h):                  # dark tear line from inner corner down
            pass
    return f

def muzzle_face(nose_c=(54, 32, 28), mouth=(70, 44, 36), spots_c=(120, 92, 70)):
    def f(im, face, rng, cube):
        if face != "north": return
        w, h = im.size; px = im.load()
        nw = max(2, w // 3)
        for dx in range(nw):                 # nose pad at the top
            for dy in range(2):
                X = w // 2 - nw // 2 + dx
                if 0 <= X < w and dy < h: px[X, dy] = clamp(nose_c) + (255,)
        cx = w // 2
        for y in range(2, max(3, h // 2)):    # philtrum
            px[cx, y] = clamp(mouth) + (255,)
        my = h // 2
        for dx in range(-w // 3, w // 3 + 1):   # mouth line
            X = cx + dx; Y = my + (1 if abs(dx) > w // 5 else 0)
            if 0 <= X < w and 0 <= Y < h: px[X, Y] = clamp(mouth) + (255,)
        for side in (-1, 1):                  # whisker spots
            for k in range(3):
                X = cx + side * (2 + k * 2); Y = my - 2 + (k % 2)
                if 0 <= X < w and 0 <= Y < h: px[X, Y] = clamp(spots_c) + (255,)
    return f

def nose(color, y_from_bottom=2, width=2):
    def f(im, face, rng, cube):
        if face != "north": return
        w, h = im.size; px = im.load()
        for dx in range(width):
            X = w // 2 - width // 2 + dx; Y = h - 1 - y_from_bottom
            if 0 <= X < w and 0 <= Y < h: px[X, Y] = clamp(color) + (255,)
    return f

def both(*fs):
    def f(im, face, rng, cube):
        for g in fs: g(im, face, rng, cube)
    return f

# ------------------------------------------------------------------ model
class Cube:
    def __init__(self, origin, size, paint, rot=(0, 0, 0), pivot=None, inflate=0.0, glow=False):
        self.origin, self.size = np.array(origin, float), np.array(size, float)
        self.paint, self.rot, self.inflate, self.glow = paint, np.array(rot, float), inflate, glow
        self.pivot = np.array(pivot if pivot is not None else self.origin + self.size / 2, float)

class Bone:
    def __init__(self, model, name, pivot, parent=None, rot=(0, 0, 0)):
        self.model, self.name, self.pivot, self.parent = model, name, np.array(pivot, float), parent
        self.rot = np.array(rot, float); self.cubes = []
    def cube(self, origin, size, paint, **kw):
        self.cubes.append(Cube(origin, size, paint, **kw)); return self
    def box(self, center, size, paint, **kw):
        """cube by its centre"""
        c, s = np.array(center, float), np.array(size, float)
        return self.cube(c - s / 2, s, paint, **kw)
    def bone(self, name, pivot, rot=(0, 0, 0)):
        return self.model.bone(name, pivot, parent=self, rot=rot)

class Model:
    def __init__(self, name, seed=1):
        self.name, self.bones, self.anims, self.seed = name, [], {}, seed
        self.by = {}
    def bone(self, name, pivot, parent=None, rot=(0, 0, 0)):
        b = Bone(self, name, pivot, parent, rot); self.bones.append(b); self.by[name] = b; return b
    def mirror(self, pairs=(("_fl", "_fr"), ("_ml", "_mr"), ("_bl", "_br"), ("_l", "_r"))):
        """mirror every left bone (suffix _fl/_ml/_bl/_l) into its right twin (x -> -x)"""
        def twin(name):
            for a, b in pairs:
                if name.endswith(a): return name[:-len(a)] + b
            return None
        for b in list(self.bones):
            tn = twin(b.name)
            if tn is None or tn in self.by: continue
            par = b.parent
            if par is not None and twin(par.name): par = self.by[twin(par.name)]
            nb = self.bone(tn, b.pivot * [-1, 1, 1], parent=par, rot=b.rot * [1, -1, -1])
            for c in b.cubes:
                o = c.origin.copy(); o[0] = -(c.origin[0] + c.size[0])
                nb.cubes.append(Cube(o, c.size, c.paint, rot=c.rot * [1, -1, -1], pivot=c.pivot * [-1, 1, 1], inflate=c.inflate, glow=c.glow))
        # keep parents before children
        order, seen = [], set()
        def add(b):
            if b.name in seen: return
            if b.parent is not None: add(b.parent)
            seen.add(b.name); order.append(b)
        for b in self.bones: add(b)
        self.bones = order

    # -------------------------------------------------------------- animation authoring
    def anim(self, name, length, loop=True, **tracks):
        """tracks: bone=[(t, (rx,ry,rz)), ...] rotations in model space; bone__pos=[(t,(x,y,z)), ...]"""
        a = self.anims.setdefault(name, {"length": length, "loop": loop, "bones": {}})
        for k, frames in tracks.items():
            bn, ch = (k[:-5], "position") if k.endswith("__pos") else ((k[:-7], "scale") if k.endswith("__scale") else (k, "rotation"))
            if bn == "jaw" and ch == "rotation":          # jaws are authored as "how far open": open = lower jaw tips DOWN
                frames = [(f[0], (-f[1][0], f[1][1], f[1][2])) + tuple(f[2:]) for f in frames]
            a["bones"].setdefault(bn, {})[ch] = sorted(frames, key=lambda f: f[0])
        return a

    # -------------------------------------------------------------- export
    def export(self, outdir, modid="beastsmp", tex_w=256, density=1, yoff=0.0):
        """yoff (px): shift the whole model vertically (bodies that ride a mob sit at its seat height)"""
        rng = random.Random(self.seed)
        # 1) paint every face, pack into atlas
        faces = []
        for b in self.bones:
            for ci, c in enumerate(b.cubes):
                sx, sy, sz = [max(1, int(round(v * density))) for v in c.size]
                dims = {"north": (sx, sy), "south": (sx, sy), "east": (sz, sy), "west": (sz, sy), "up": (sx, sz), "down": (sx, sz)}
                for fname, (w, h) in dims.items():
                    faces.append((b, ci, fname, w, h, c.paint(fname, w, h, rng, c)))
        # shelf pack (tallest first)
        order = sorted(range(len(faces)), key=lambda i: -faces[i][4])
        x = y = rowh = 0; place = {}
        for i in order:
            w, h = faces[i][3], faces[i][4]
            if x + w > tex_w: x = 0; y += rowh; rowh = 0
            if w > tex_w: raise ValueError(f"face {w}px wider than atlas")
            place[i] = (x, y); x += w; rowh = max(rowh, h)
        H = 1 << max(4, (y + rowh - 1).bit_length())
        tex = Image.new("RGBA", (tex_w, H), (0, 0, 0, 0)); glow = Image.new("RGBA", (tex_w, H), (0, 0, 0, 0))
        uv = {}
        for i, (b, ci, fname, w, h, im) in enumerate(faces):
            px_, py_ = place[i]; tex.paste(im, (px_, py_))
            c = b.cubes[ci]
            if c.glow: glow.paste(im, (px_, py_))
            g = getattr(c.paint, "overlay", None)
            if g is not None and getattr(g, "glow_rgb", None) is not None:   # glowing eyes only
                src = im.load(); dst = glow.load()
                for yy in range(h):
                    for xx in range(w):
                        if src[xx, yy][:3] == clamp(g.glow_rgb): dst[px_ + xx, py_ + yy] = src[xx, yy]
            uv.setdefault((b.name, ci), {})[fname] = {"uv": [px_, py_], "uv_size": [w, h]}
        # bedrock east/west are mirrored with x: swap so painting stays on the intended side
        bones = []
        for b in self.bones:
            jb = {"name": b.name, "pivot": [round(-b.pivot[0], 4), round(b.pivot[1] + yoff, 4), round(b.pivot[2], 4)]}
            if b.parent is not None: jb["parent"] = b.parent.name
            if np.any(np.abs(b.rot) > 1e-6): jb["rotation"] = [round(-b.rot[0], 3), round(-b.rot[1], 3), round(b.rot[2], 3)]
            cubes = []
            for ci, c in enumerate(b.cubes):
                o, s = c.origin, c.size
                jc = {"origin": [round(-(o[0] + s[0]), 4), round(o[1] + yoff, 4), round(o[2], 4)], "size": [round(v, 4) for v in s],
                      "uv": {k: v for k, v in uv[(b.name, ci)].items()}}
                if c.inflate: jc["inflate"] = c.inflate
                if np.any(np.abs(c.rot) > 1e-6):
                    jc["pivot"] = [round(-c.pivot[0], 4), round(c.pivot[1] + yoff, 4), round(c.pivot[2], 4)]
                    jc["rotation"] = [round(-c.rot[0], 3), round(-c.rot[1], 3), round(c.rot[2], 3)]
                cubes.append(jc)
            if cubes: jb["cubes"] = cubes
            bones.append(jb)
        lo, hi = self.bounds()
        geo = {"format_version": "1.12.0", "minecraft:geometry": [{"description": {
            "identifier": f"geometry.{self.name}", "texture_width": tex_w, "texture_height": H,
            "visible_bounds_width": round(max(hi[0] - lo[0], hi[2] - lo[2]) / 16 + 2, 1), "visible_bounds_height": round(hi[1] / 16 + 1.5, 1),
            "visible_bounds_offset": [0, round(hi[1] / 32, 2), 0]}, "bones": bones}]}
        anims = {}
        for an, a in self.anims.items():
            jbones = {}
            for bn, chs in a["bones"].items():
                jb = {}
                for ch, frames in chs.items():
                    d = {}
                    for fr in frames:
                        t, v = fr[0], list(fr[1])
                        if ch == "rotation": v = [-v[0], -v[1], v[2]]
                        elif ch == "position": v = [-v[0], v[1], v[2]]
                        vec = [round(x, 3) for x in v]
                        key = f"{t:.3f}".rstrip("0").rstrip(".") or "0"
                        # optional 3rd element: GeckoLib easing for the transition INTO this keyframe
                        d[key] = {"vector": vec, "easing": fr[2]} if len(fr) > 2 and fr[2] else vec
                    jb[ch] = d
                jbones[bn] = jb
            loop = a["loop"]
            anims[an] = {"loop": loop, "animation_length": a["length"], "bones": jbones}
        base = os.path.join(outdir, "assets", modid)
        for sub in ("geckolib/models/entity", "geckolib/animations/entity", "textures/entity"):
            os.makedirs(os.path.join(base, sub), exist_ok=True)
        json.dump(geo, open(os.path.join(base, "geckolib/models/entity", f"{self.name}.geo.json"), "w"))
        json.dump({"format_version": "1.8.0", "animations": anims}, open(os.path.join(base, "geckolib/animations/entity", f"{self.name}.animation.json"), "w"))
        tex.save(os.path.join(base, "textures/entity", f"{self.name}.png")); glow.save(os.path.join(base, "textures/entity", f"{self.name}_glowmask.png"))
        return os.path.join(base, "geckolib/models/entity", f"{self.name}.geo.json")

    def bounds(self):
        pts = []
        for b in self.bones:
            for c in b.cubes:
                pts += [c.origin, c.origin + c.size]
        pts = np.array(pts); return pts.min(0), pts.max(0)

# ------------------------------------------------------------------ animation helpers
def cyc(length, n, f):
    """sample a periodic function f(phase 0..1) -> value at n keyframes"""
    return [(round(length * i / n, 4), f(i / n)) for i in range(n + 1)]
def sinr(amp, phase=0.0, axis=0, base=(0, 0, 0)):
    def f(p):
        v = list(base); v[axis] += amp * math.sin(2 * math.pi * (p + phase)); return tuple(v)
    return f
def keys(*pairs): return list(pairs)
