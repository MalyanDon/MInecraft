"""Render GeckoLib (bedrock geo + animation) creatures in Blender, headless (pip package `bpy`).

python3 blender_preview.py <assets/beastsmp dir> <out dir> <model> [anim ...] [--fps 20] [--size 480] [--still]
Writes <out>/<model>/<anim>/0000.png ... (one frame per 1/fps s) and <out>/<model>/<anim>.mp4 if ffmpeg exists.

Coordinates: the bedrock file is converted to Blockbench space (x mirrored, as our exporter writes it),
bones are posed with GeckoLib rules (rest rotation + animated rotation, Euler applied Z*Y*X, position offsets, scale),
then Blockbench space (y up, front -z, pixels) -> Blender (z up, metres = px/16)."""
import bpy, bmesh, json, math, os, sys, subprocess, shutil
import numpy as np
from mathutils import Matrix

# ------------------------------------------------------------------ math (Blockbench space)
def rx(a): c, s = math.cos(a), math.sin(a); return np.array([[1, 0, 0, 0], [0, c, -s, 0], [0, s, c, 0], [0, 0, 0, 1]])
def ry(a): c, s = math.cos(a), math.sin(a); return np.array([[c, 0, s, 0], [0, 1, 0, 0], [-s, 0, c, 0], [0, 0, 0, 1]])
def rz(a): c, s = math.cos(a), math.sin(a); return np.array([[c, -s, 0, 0], [s, c, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1]])
def T(v): m = np.eye(4); m[:3, 3] = v; return m
def S(v): m = np.eye(4); m[0, 0], m[1, 1], m[2, 2] = v; return m
def R(deg): r = np.radians(deg); return rz(r[2]) @ ry(r[1]) @ rx(r[0])
CONV = np.array([[1, 0, 0, 0], [0, 0, -1, 0], [0, 1, 0, 0], [0, 0, 0, 1]], float) @ S((1 / 16, 1 / 16, 1 / 16))

# ------------------------------------------------------------------ GeckoLib keyframe sampling
EASE = {
    "linear": lambda t: t, "easeinsine": lambda t: 1 - math.cos(t * math.pi / 2), "easeoutsine": lambda t: math.sin(t * math.pi / 2),
    "easeinoutsine": lambda t: -(math.cos(math.pi * t) - 1) / 2, "easeinquad": lambda t: t * t, "easeoutquad": lambda t: 1 - (1 - t) ** 2,
    "easeinoutquad": lambda t: 2 * t * t if t < .5 else 1 - (-2 * t + 2) ** 2 / 2, "easeincubic": lambda t: t ** 3,
    "easeoutcubic": lambda t: 1 - (1 - t) ** 3, "easeinoutcubic": lambda t: 4 * t ** 3 if t < .5 else 1 - (-2 * t + 2) ** 3 / 2,
    "easeinback": lambda t: 2.70158 * t ** 3 - 1.70158 * t * t, "easeoutback": lambda t: 1 + 2.70158 * (t - 1) ** 3 + 1.70158 * (t - 1) ** 2,
    "easeinoutback": lambda t: ((2 * t) ** 2 * (3.5949095 * 2 * t - 2.5949095)) / 2 if t < .5 else ((2 * t - 2) ** 2 * (3.5949095 * (t * 2 - 2) + 2.5949095) + 2) / 2,
    "easeinexpo": lambda t: 0 if t == 0 else 2 ** (10 * t - 10), "easeoutexpo": lambda t: 1 if t == 1 else 1 - 2 ** (-10 * t),
    "easeoutelastic": lambda t: t if t in (0, 1) else 2 ** (-10 * t) * math.sin((t * 10 - .75) * (2 * math.pi / 3)) + 1,
    "easeoutbounce": None, "catmullrom": lambda t: t,
}
def _num(v):
    try: return float(v)
    except (TypeError, ValueError): return 0.0
def _vec(v):
    if isinstance(v, dict):
        v = v.get("vector", v.get("post", v.get("pre", [0, 0, 0])))
        if isinstance(v, dict): v = v.get("vector", [0, 0, 0])
    if not isinstance(v, (list, tuple)): v = [v, v, v]
    return np.array([_num(x) for x in v])
def track(ch):
    """list of (t, vec, easing) sorted"""
    if not isinstance(ch, dict): return [(0.0, _vec(ch), None)]
    out = []
    for k, v in ch.items():
        e = v.get("easing") if isinstance(v, dict) else None
        out.append((float(k), _vec(v), (e or "").lower() or None))
    return sorted(out, key=lambda f: f[0])
def sample(tr, t):
    if t <= tr[0][0]: return tr[0][1]
    for (t0, v0, _), (t1, v1, e) in zip(tr, tr[1:]):
        if t <= t1:
            u = (t - t0) / (t1 - t0) if t1 > t0 else 1.0
            f = EASE.get(e or "linear") or (lambda x: x)
            return v0 + (v1 - v0) * f(u)
    return tr[-1][1]

# ------------------------------------------------------------------ model
class Rig:
    def __init__(self, assets, name):
        self.name = name
        g = json.load(open(os.path.join(assets, "geckolib/models/entity", name + ".geo.json")))["minecraft:geometry"][0]
        d = g["description"]; self.tw, self.th = d["texture_width"], d["texture_height"]
        self.bones = {}
        self.order = []
        for b in g["bones"]:
            p = np.array(b.get("pivot", [0, 0, 0]), float); p[0] = -p[0]
            r = np.array(b.get("rotation", [0, 0, 0]), float); r[:2] = -r[:2]
            cubes = []
            for c in b.get("cubes", []):
                o, s = np.array(c["origin"], float), np.array(c["size"], float)
                o[0] = -(o[0] + s[0])
                cp = np.array(c.get("pivot", o + s / 2), float)
                if "pivot" in c: cp[0] = -cp[0]
                cr = np.array(c.get("rotation", [0, 0, 0]), float); cr[:2] = -cr[:2]
                cubes.append(dict(o=o, s=s, inf=c.get("inflate", 0), p=cp, r=cr, uv=c.get("uv", {})))
            self.bones[b["name"]] = dict(p=p, r=r, parent=b.get("parent"), cubes=cubes)
            self.order.append(b["name"])
        af = os.path.join(assets, "geckolib/animations/entity", name + ".animation.json")
        self.anims = json.load(open(af))["animations"] if os.path.exists(af) else {}

    def pose(self, anims_t):
        """anims_t: list of (anim_name, t) layered additively (like GeckoLib controllers). -> {bone: 4x4 world (BB space)}"""
        W = {}
        for bn in self.order:
            b = self.bones[bn]
            rot, pos, scl = b["r"].copy(), np.zeros(3), np.ones(3)
            for an, t in anims_t:
                a = self.anims.get(an)
                if not a: continue
                ch = a["bones"].get(bn)
                if not ch: continue
                if "rotation" in ch: v = sample(track(ch["rotation"]), t); rot += np.array([-v[0], -v[1], v[2]])
                if "position" in ch: v = sample(track(ch["position"]), t); pos += np.array([-v[0], v[1], v[2]])
                if "scale" in ch: scl *= sample(track(ch["scale"]), t)
            local = T(pos) @ T(b["p"]) @ R(rot) @ S(scl) @ T(-b["p"])
            W[bn] = (W[b["parent"]] if b["parent"] in W else np.eye(4)) @ local
        return W

    def bounds(self, W=None):
        pts = []
        for bn, b in self.bones.items():
            M = W[bn] if W else np.eye(4)
            for c in b["cubes"]:
                for k in range(8):
                    q = c["o"] + c["s"] * np.array([k & 1, (k >> 1) & 1, (k >> 2) & 1])
                    pts.append((M @ np.append(q, 1))[:3])
        pts = np.array(pts); return pts.min(0), pts.max(0)

# face corners in Blockbench space as (TL, TR, BR, BL) looking at the face from outside
FACES = {
    "north": ([1, 1, 0], [0, 1, 0], [0, 0, 0], [1, 0, 0]),
    "south": ([0, 1, 1], [1, 1, 1], [1, 0, 1], [0, 0, 1]),
    "east":  ([1, 1, 1], [1, 1, 0], [1, 0, 0], [1, 0, 1]),
    "west":  ([0, 1, 0], [0, 1, 1], [0, 0, 1], [0, 0, 0]),
    "up":    ([0, 1, 0], [1, 1, 0], [1, 1, 1], [0, 1, 1]),
    "down":  ([0, 0, 1], [1, 0, 1], [1, 0, 0], [0, 0, 0]),
}

def material(path, glow_path, name):
    m = bpy.data.materials.new(name); m.use_nodes = True
    nt = m.node_tree; bsdf = nt.nodes["Principled BSDF"]
    tex = nt.nodes.new("ShaderNodeTexImage"); tex.image = bpy.data.images.load(path); tex.interpolation = "Closest"
    nt.links.new(tex.outputs["Color"], bsdf.inputs["Base Color"]); nt.links.new(tex.outputs["Alpha"], bsdf.inputs["Alpha"])
    bsdf.inputs["Roughness"].default_value = 0.8
    if glow_path and os.path.exists(glow_path):
        g = nt.nodes.new("ShaderNodeTexImage"); g.image = bpy.data.images.load(glow_path); g.interpolation = "Closest"
        nt.links.new(g.outputs["Color"], bsdf.inputs["Emission Color"]); bsdf.inputs["Emission Strength"].default_value = 2.0
    m.blend_method = "CLIP" if hasattr(m, "blend_method") else None
    return m

def build(rig, assets):
    tex = os.path.join(assets, "textures/entity", rig.name + ".png")
    mat = material(tex, os.path.join(assets, "textures/entity", rig.name + "_glowmask.png"), rig.name) if os.path.exists(tex) else None
    objs = {}
    for bn, b in rig.bones.items():
        if not b["cubes"]: continue
        me = bpy.data.meshes.new(bn); bm = bmesh.new(); uvl = bm.loops.layers.uv.new()
        for c in b["cubes"]:
            o, s, inf = c["o"] - c["inf"], c["s"] + 2 * c["inf"], c["inf"]
            Mc = T(c["p"]) @ R(c["r"]) @ T(-c["p"])
            for fname, corners in FACES.items():
                f = c["uv"].get(fname)
                if not f: continue
                vs = []
                for k in corners:
                    q = (Mc @ np.append(o + s * np.array(k), 1))[:3]
                    vs.append(bm.verts.new((CONV @ np.append(q, 1))[:3]))
                try: face = bm.faces.new(vs)
                except ValueError: continue
                (u, v), (w, h) = f["uv"], f.get("uv_size", [0, 0])
                if fname == "down": v, h = v + h, -h
                uvs = [(u, v), (u + w, v), (u + w, v + h), (u, v + h)]
                for loop, (uu, vv) in zip(face.loops, uvs): loop[uvl].uv = (uu / rig.tw, 1 - vv / rig.th)
        bm.to_mesh(me); bm.free()
        if mat: me.materials.append(mat)
        ob = bpy.data.objects.new(bn, me); bpy.context.scene.collection.objects.link(ob); objs[bn] = ob
    return objs

def apply(objs, W):
    for bn, ob in objs.items():
        ob.matrix_world = Matrix((CONV @ W[bn] @ np.linalg.inv(CONV)).tolist())

def scene(size, engine):
    s = bpy.context.scene
    s.render.resolution_x, s.render.resolution_y = size, int(size * 0.75)
    s.render.film_transparent = False
    w = bpy.data.worlds.new("w"); s.world = w; w.use_nodes = True
    w.node_tree.nodes["Background"].inputs[0].default_value = (0.55, 0.62, 0.7, 1); w.node_tree.nodes["Background"].inputs[1].default_value = 0.9
    if engine == "CYCLES":
        s.render.engine = "CYCLES"; s.cycles.samples = 12; s.cycles.use_denoising = True; s.cycles.device = "CPU"
    else:
        s.render.engine = "BLENDER_WORKBENCH"
        sh = s.display.shading; sh.light = "STUDIO"; sh.color_type = "TEXTURE"; sh.show_shadows = True; sh.show_cavity = True
        sh.cavity_type = "WORLD"; sh.show_object_outline = False; sh.background_type = "VIEWPORT"; sh.background_color = (0.55, 0.62, 0.7)
        s.display.shadow_focus = 0.6
    sun = bpy.data.objects.new("sun", bpy.data.lights.new("sun", "SUN")); sun.data.energy = 3.5
    sun.rotation_euler = (math.radians(50), math.radians(10), math.radians(-35)); s.collection.objects.link(sun)
    gm = bpy.data.meshes.new("ground"); bm = bmesh.new()
    bmesh.ops.create_grid(bm, x_segments=24, y_segments=24, size=12); bm.to_mesh(gm); bm.free()
    g = bpy.data.objects.new("ground", gm); s.collection.objects.link(g)
    gmat = bpy.data.materials.new("g"); gmat.diffuse_color = (0.42, 0.55, 0.32, 1); gmat.use_nodes = True
    gmat.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value = (0.36, 0.5, 0.26, 1); gm.materials.append(gmat)
    cam = bpy.data.objects.new("cam", bpy.data.cameras.new("cam")); s.collection.objects.link(cam); s.camera = cam
    cam.data.lens = 50
    return cam, g

def frame_camera(cam, lo, hi, yaw=-35, pitch=18):
    # lo/hi in Blockbench px -> blender metres
    c = (CONV @ np.append((lo + hi) / 2, 1))[:3]
    r = max(np.linalg.norm(hi - lo) / 16 / 2, 0.4)
    d = r / math.tan(math.radians(36) / 2) * 1.15
    yw, pt = math.radians(yaw), math.radians(pitch)
    # creature faces -z (BB) = +y (blender); look from front-left
    pos = c + d * np.array([math.sin(yw) * math.cos(pt), math.cos(yw) * math.cos(pt), math.sin(pt)])
    cam.location = pos.tolist()
    dirv = c - pos; dirv /= np.linalg.norm(dirv)
    from mathutils import Vector
    cam.rotation_euler = Vector(dirv.tolist()).to_track_quat("-Z", "Y").to_euler()

def render_anim(rig, objs, cam, an, out, fps, still=False, extra=None, only=None, yaw=-35):
    a = rig.anims.get(an, {"animation_length": 1.0})
    L = float(a.get("animation_length", 1.0)) or 1.0
    n = 1 if still else max(2, int(round(L * fps)))
    # frame the camera on the whole motion
    los, his = [], []
    for i in range(0, n, max(1, n // 6)):
        lo, hi = rig.bounds(rig.pose((extra or []) + [(an, i / fps)])); los.append(lo); his.append(hi)
    lo, hi = np.min(los, 0), np.max(his, 0)
    frame_camera(cam, lo, hi, yaw=yaw)
    d = os.path.join(out, rig.name, an.replace(".", "_")); os.makedirs(d, exist_ok=True)
    for i in (range(n) if not only else sorted({int(k * n / only) for k in range(only)})):
        apply(objs, rig.pose((extra or []) + [(an, i / fps)]))
        bpy.context.scene.render.filepath = os.path.join(d, f"{i:04d}.png")
        bpy.ops.render.render(write_still=True)
    if not still and not only and shutil.which("ffmpeg"):
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(fps), "-i", os.path.join(d, "%04d.png"),
                        "-vf", "pad=ceil(iw/2)*2:ceil(ih/2)*2", "-pix_fmt", "yuv420p", os.path.join(out, rig.name, an.replace(".", "_") + ".mp4")])
    return d

if __name__ == "__main__":
    args = sys.argv[1:]
    fps = 20; size = 480; still = False; engine = "WORKBENCH"
    if "--fps" in args: i = args.index("--fps"); fps = int(args[i + 1]); del args[i:i + 2]
    if "--size" in args: i = args.index("--size"); size = int(args[i + 1]); del args[i:i + 2]
    if "--cycles" in args: args.remove("--cycles"); engine = "CYCLES"
    only = None; yaw = -35
    if "--frames" in args: i = args.index("--frames"); only = int(args[i + 1]); del args[i:i + 2]
    if "--yaw" in args: i = args.index("--yaw"); yaw = float(args[i + 1]); del args[i:i + 2]
    if "--still" in args: args.remove("--still"); still = True
    assets, out, name = args[0], args[1], args[2]
    bpy.ops.wm.read_factory_settings(use_empty=True)
    rig = Rig(assets, name)
    cam, ground = scene(size, engine)
    objs = build(rig, assets)
    lo, hi = rig.bounds()
    ground.location = (0, 0, lo[1] / 16)
    for an in (args[3:] or list(rig.anims)):
        render_anim(rig, objs, cam, an, out, fps, still, only=only, yaw=yaw)
        print("rendered", name, an, flush=True)
