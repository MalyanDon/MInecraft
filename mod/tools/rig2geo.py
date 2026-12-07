"""Convert a display-block rig (moon/mobs_rigs.py format) into GeckoLib 5 assets:
geo.json (one bone per part, cube rotation = rest pose), animation.json (idle / walk / attack from pose B),
a texture atlas (one painted 64x64 tile per material) and a matching _glowmask.png.
Coordinates: rig = blocks, feet at y=0, faces +z.  GeckoLib entity models face -z, bedrock x is mirrored."""
import json, math, os, random, sys
from PIL import Image, ImageDraw

def qmul(a, b):
    ax, ay, az, aw = a; bx, by, bz, bw = b
    return [aw*bx+ax*bw+ay*bz-az*by, aw*by-ax*bz+ay*bw+az*bx, aw*bz+ax*by-ay*bx+az*bw, aw*bw-ax*bx-ay*by-az*bz]
def qinv(q): return [-q[0], -q[1], -q[2], q[3]]
def qmat(q):
    x, y, z, w = q
    return [[1-2*(y*y+z*z), 2*(x*y-z*w), 2*(x*z+y*w)], [2*(x*y+z*w), 1-2*(x*x+z*z), 2*(y*z-x*w)], [2*(x*z-y*w), 2*(y*z+x*w), 1-2*(x*x+y*y)]]
Y180 = [0, 1, 0, 0]
def to_model(q): return qmul(qmul(Y180, q), qinv(Y180))           # rig space -> java model space (front -z)
def pos_model(c): return (-c[0], c[1], -c[2])
def euler_zyx(q):
    """M = Rz(az) Ry(ay) Rx(ax) -> (ax, ay, az) radians"""
    m = qmat(q)
    ay = math.asin(max(-1, min(1, -m[2][0])))
    if abs(m[2][0]) < 0.99999:
        ax = math.atan2(m[2][1], m[2][2]); az = math.atan2(m[1][0], m[0][0])
    else:
        ax = math.atan2(-m[1][2], m[1][1]); az = 0.0
    return ax, ay, az
def bedrock_rot(qm):
    ax, ay, az = euler_zyx(qm)
    return [round(-math.degrees(ax), 3), round(-math.degrees(ay), 3), round(math.degrees(az), 3)]
P = 16.0

# ------------------------------------------------------------ materials -> painted tiles
def noise_tile(rng, base, var, size=64):
    im = Image.new("RGBA", (size, size)); px = im.load()
    for y in range(size):
        for x in range(size):
            v = rng.randint(-var, var)
            px[x, y] = tuple(max(0, min(255, c + v)) for c in base) + (255,)
    return im
def paint(kind, seed):
    rng = random.Random(seed); S = 64
    if kind == "plate":          # dark violet-black chitin plates with lit rims
        im = noise_tile(rng, (28, 20, 38), 6); d = ImageDraw.Draw(im)
        for y in range(0, S, 16):
            d.line([(0, y), (S, y)], fill=(70, 50, 95, 255)); d.line([(0, y + 1), (S, y + 1)], fill=(12, 8, 18, 255))
            off = 8 if (y // 16) % 2 else 0
            for x in range(off, S, 16): d.line([(x, y), (x, y + 15)], fill=(12, 8, 18, 255))
        for _ in range(40):
            x, y = rng.randrange(S), rng.randrange(S); d.point((x, y), fill=(95, 70, 130, 255))
        return im
    if kind == "flesh":          # sinew: near-black with purple veins
        im = noise_tile(rng, (18, 12, 22), 5); d = ImageDraw.Draw(im)
        for _ in range(7):
            x, y = rng.randrange(S), rng.randrange(S)
            for _ in range(30):
                nx, ny = x + rng.randint(-3, 3), y + rng.randint(0, 3)
                d.line([(x, y), (nx, ny)], fill=(90, 30, 130, 255)); x, y = nx % S, ny % S
        return im
    if kind == "spike":
        im = noise_tile(rng, (52, 46, 58), 8); d = ImageDraw.Draw(im)
        for x in range(0, S, 4): d.line([(x, 0), (x, S)], fill=(38, 33, 44, 255))
        return im
    if kind == "bone":
        im = noise_tile(rng, (222, 214, 190), 10); d = ImageDraw.Draw(im)
        for y in range(0, S, 12): d.line([(0, y), (S, y + 3)], fill=(180, 170, 145, 255))
        return im
    if kind == "crystal":        # amethyst blade, bright core -> glow
        im = Image.new("RGBA", (S, S)); d = ImageDraw.Draw(im)
        for y in range(S):
            t = y / S; d.line([(0, y), (S, y)], fill=(int(150 + 80 * t), int(80 + 60 * t), 255, 255))
        for _ in range(12):
            x = rng.randrange(S); d.line([(x, 0), (x + rng.randint(-8, 8), S)], fill=(240, 210, 255, 255))
        return im
    if kind == "glow_purple":
        im = noise_tile(rng, (150, 60, 220), 20); return im
    if kind == "eye_magenta":
        im = Image.new("RGBA", (S, S), (230, 60, 210, 255)); d = ImageDraw.Draw(im)
        d.rectangle([S // 2 - 3, 4, S // 2 + 3, S - 4], fill=(20, 0, 20, 255)); return im
    if kind == "eye_red":
        return noise_tile(rng, (230, 30, 30), 15)
    return noise_tile(rng, (120, 120, 120), 10)

BLOCK_KIND = {"minecraft:obsidian": "plate", "minecraft:black_concrete": "flesh", "minecraft:polished_blackstone": "spike",
              "minecraft:bone_block": "bone", "minecraft:amethyst_block": "crystal", "minecraft:crying_obsidian": "glow_purple",
              "minecraft:purple_concrete": "glow_purple", "minecraft:magenta_concrete": "eye_magenta", "minecraft:red_concrete": "eye_red"}
GLOWING = {"crystal", "glow_purple", "eye_magenta", "eye_red"}

def build(name, parts, outdir, modid, classify):
    kinds = []
    for p in parts:
        k = BLOCK_KIND.get(p["b"], "plate")
        if k not in kinds: kinds.append(k)
    cols = 4; TS = 64
    W = cols * TS; H = ((len(kinds) + cols - 1) // cols) * TS
    W2 = 1
    while W2 < W: W2 *= 2
    H2 = 1
    while H2 < H: H2 *= 2
    tex = Image.new("RGBA", (W2, H2), (0, 0, 0, 0)); glow = Image.new("RGBA", (W2, H2), (0, 0, 0, 0))
    tile_at = {}
    for i, k in enumerate(kinds):
        x, y = (i % cols) * TS, (i // cols) * TS; tile_at[k] = (x, y)
        t = paint(k, i * 7 + 3); tex.paste(t, (x, y))
        if k in GLOWING or any(p.get("glow") and BLOCK_KIND.get(p["b"]) == k for p in parts): glow.paste(t, (x, y))
    bones, anims_walk, anims_atk, anims_idle = [], {}, {}, {}
    for i, p in enumerate(parts):
        k = BLOCK_KIND.get(p["b"], "plate"); tx, ty = tile_at[k]
        s = [v * P for v in p["s"]]
        cA = [v * P for v in pos_model(p["c"])]; cB = [v * P for v in pos_model(p["cB"])]
        qA = to_model(p["q"]); qB = to_model(p["qB"])
        origin = [round(-cA[0] - s[0] / 2, 4), round(cA[1] - s[1] / 2, 4), round(cA[2] - s[2] / 2, 4)]
        pivot = [round(-cA[0], 4), round(cA[1], 4), round(cA[2], 4)]
        def fuv(w, h):
            return {"uv": [tx + 1, ty + 1], "uv_size": [max(1, min(62, round(w))), max(1, min(62, round(h)))]}
        uv = {"north": fuv(s[0], s[1]), "south": fuv(s[0], s[1]), "east": fuv(s[2], s[1]), "west": fuv(s[2], s[1]),
              "up": fuv(s[0], s[2]), "down": fuv(s[0], s[2])}
        bn = f"p{i}"
        bones.append({"name": bn, "pivot": pivot, "cubes": [{"origin": origin, "size": [round(v, 4) for v in s],
                      "pivot": pivot, "rotation": bedrock_rot(qA), "uv": uv}]})
        dq = qmul(qB, qinv(qA)); moved = any(abs(a - b) > 1e-3 for a, b in zip(cA, cB)) or abs(dq[3]) < 0.99999
        if moved:
            key = {"rotation": bedrock_rot(dq), "position": [round(-(cB[0] - cA[0]), 4), round(cB[1] - cA[1], 4), round(cB[2] - cA[2], 4)]}
            (anims_atk if classify(p) == "attack" else anims_walk)[bn] = key
        if p["c"][1] > 1.4: anims_idle[bn] = True
    geo = {"format_version": "1.12.0", "minecraft:geometry": [{"description": {"identifier": f"geometry.{name}", "texture_width": W2, "texture_height": H2,
           "visible_bounds_width": 6, "visible_bounds_height": 6, "visible_bounds_offset": [0, 2, 0]}, "bones": bones}]}
    zero = {"rotation": [0, 0, 0], "position": [0, 0, 0]}
    def cyc(keys, length, loop=True):
        out = {}
        for bn, k in keys.items():
            out[bn] = {"rotation": {"0.0": zero["rotation"], f"{length / 2:.2f}": k["rotation"], f"{length:.2f}": zero["rotation"]},
                       "position": {"0.0": zero["position"], f"{length / 2:.2f}": k["position"], f"{length:.2f}": zero["position"]}}
        return out
    idle = {bn: {"position": {"0.0": [0, 0, 0], "1.5": [0, 0.6, 0], "3.0": [0, 0, 0]}} for bn in anims_idle}
    walk = cyc(anims_walk, 0.8)
    for bn in anims_idle:
        walk.setdefault(bn, {})["position"] = walk.get(bn, {}).get("position") or {"0.0": [0, 0, 0], "0.4": [0, 0.5, 0], "0.8": [0, 0, 0]}
    atk = cyc(anims_atk, 0.6)
    cast = {bn: {"rotation": {"0.0": [0, 0, 0], "0.35": k["rotation"], "1.0": k["rotation"]},
                 "position": {"0.0": [0, 0, 0], "0.35": k["position"], "1.0": k["position"]}} for bn, k in anims_atk.items()}
    death = {bn: {"rotation": {"0.0": [0, 0, 0], "1.2": [0, 0, 80]}, "position": {"0.0": [0, 0, 0], "1.2": [0, -10, 0]}} for bn in [b["name"] for b in bones]}
    anim = {"format_version": "1.8.0", "animations": {
        "misc.idle": {"loop": True, "animation_length": 3.0, "bones": idle},
        "move.walk": {"loop": True, "animation_length": 0.8, "bones": walk},
        "attack.swing": {"loop": False, "animation_length": 0.6, "bones": atk},
        "attack.cast": {"loop": False, "animation_length": 1.0, "bones": cast},
        "misc.die": {"loop": "hold_on_last_frame", "animation_length": 1.2, "bones": death}}}
    base = os.path.join(outdir, "assets", modid)
    for sub in ("geckolib/models/entity", "geckolib/animations/entity", "textures/entity"):
        os.makedirs(os.path.join(base, sub), exist_ok=True)
    json.dump(geo, open(os.path.join(base, "geckolib/models/entity", f"{name}.geo.json"), "w"), indent=1)
    json.dump(anim, open(os.path.join(base, "geckolib/animations/entity", f"{name}.animation.json"), "w"), indent=1)
    tex.save(os.path.join(base, "textures/entity", f"{name}.png")); glow.save(os.path.join(base, "textures/entity", f"{name}_glowmask.png"))
    return len(bones), len(anims_walk), len(anims_atk)

if __name__ == "__main__":
    sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "moon"))
    import mobs_rigs as mr
    out = sys.argv[1]
    def reaver_cls(p):
        c = p["c"]
        return "attack" if (c[2] > 0.9 and c[1] > 1.6) else "walk"
    print("void_reaver", build("void_reaver", mr.RIGS["reaver"], out, "beastsmp", reaver_cls))
