"""Convert a Blockbench free-format .bbmodel (box UV, one texture) into GeckoLib 5 assets.
Blockbench internal space == java model space (front -z, Euler ZYX); bedrock export = x mirrored:
  pivot (-ox, oy, oz); rotation (-rx, -ry, rz); cube origin (-to.x, from.y, from.z);
  animation rotation (-x, -y, z), position (-x, y, z).
The model is lifted so its lowest point in the idle pose stands on y=0 (same ground offset the display rig used).
usage: bb2geo.py model.bbmodel outdir name [ground_offset_px]"""
import base64, json, os, sys

src, outdir, name = sys.argv[1], sys.argv[2], sys.argv[3]
lift = float(sys.argv[4]) if len(sys.argv) > 4 else 0.0
m = json.load(open(src))
els = {e["uuid"]: e for e in m["elements"]}
TW, TH = m["resolution"]["width"], m["resolution"]["height"]
R = lambda v: round(float(v), 4)

bones, uuid2name = [], {}
def walk(g, parent):
    o = g["origin"]; r = g.get("rotation", [0, 0, 0])
    b = {"name": g["name"], "pivot": [R(-o[0]), R(o[1] + lift), R(o[2])]}
    if parent: b["parent"] = parent
    if any(abs(v) > 1e-6 for v in r): b["rotation"] = [R(-r[0]), R(-r[1]), R(r[2])]
    cubes = []
    for c in g["children"]:
        if isinstance(c, str):
            e = els[c]; f, t = e["from"], e["to"]
            cube = {"origin": [R(-t[0]), R(f[1] + lift), R(f[2])], "size": [R(t[0] - f[0]), R(t[1] - f[1]), R(t[2] - f[2])],
                    "uv": e.get("uv_offset", [0, 0])}
            if e.get("inflate"): cube["inflate"] = e["inflate"]
            if e.get("mirror_uv"): cube["mirror"] = True
            cubes.append(cube)
    if cubes: b["cubes"] = cubes
    bones.append(b); uuid2name[g["uuid"]] = g["name"]
    for c in g["children"]:
        if isinstance(c, dict): walk(c, g["name"])
for g in m["outliner"]: walk(g, None)

geo = {"format_version": "1.12.0", "minecraft:geometry": [{"description": {
    "identifier": f"geometry.{name}", "texture_width": TW, "texture_height": TH,
    "visible_bounds_width": 8, "visible_bounds_height": 6, "visible_bounds_offset": [0, 2, 0]}, "bones": bones}]}

anims = {}
for a in m["animations"]:
    an = a["name"].split(".", 1)[1]
    bk = {}
    for u, anim in a["animators"].items():
        bn = uuid2name.get(u)
        if not bn: continue
        ch = {}
        for k in sorted(anim["keyframes"], key=lambda k: k["time"]):
            dp = k["data_points"][0]; x, y, z = (float(dp[c]) for c in "xyz")
            v = [R(-x), R(-y), R(z)] if k["channel"] == "rotation" else [R(-x), R(y), R(z)]
            ch.setdefault(k["channel"], {})[f"{k['time']:.4f}".rstrip("0").rstrip(".") or "0"] = v
        if ch: bk[bn] = ch
    loop = {"loop": True, "once": False, "hold": "hold_on_last_frame"}[a["loop"]]
    anims[f"animation.{name}.{an}"] = {"loop": loop, "animation_length": a["length"], "bones": bk}

base = os.path.join(outdir, "assets", "beastsmp")
for sub in ("geckolib/models/entity", "geckolib/animations/entity", "textures/entity"):
    os.makedirs(os.path.join(base, sub), exist_ok=True)
json.dump(geo, open(os.path.join(base, "geckolib/models/entity", f"{name}.geo.json"), "w"), indent=1)
json.dump({"format_version": "1.8.0", "animations": anims}, open(os.path.join(base, "geckolib/animations/entity", f"{name}.animation.json"), "w"), indent=1)
open(os.path.join(base, "textures/entity", f"{name}.png"), "wb").write(base64.b64decode(m["textures"][0]["source"].split(",", 1)[1]))
print(name, len(bones), "bones", sum(len(b.get("cubes", [])) for b in bones), "cubes", len(anims), "animations:", " ".join(a.split(".")[-1] for a in anims))
