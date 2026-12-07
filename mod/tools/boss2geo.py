"""Convert a boss rig (moon/boss_rigs.py: parts with groups + pivot poses) into GeckoLib 5 assets.
Bones: root -> one bone per group (pivot = the group's pose pivot) + 'body' for ungrouped parts.
Animations: misc.idle (root breathes), move.walk (legs swing / hover sway), pose.<name> (held poses,
the controller blends between them), misc.die = pose.dead.
Textures: one procedurally painted 64x64 tile per block type (colour palettes chosen by hand, no vanilla art copied)."""
import json, math, os, random, sys
from PIL import Image, ImageDraw

sys.path.insert(0, os.path.dirname(__file__))
from rig2geo import to_model, pos_model, bedrock_rot, qmul, qinv  # verified conversions

P = 16.0
POSES = ["rest", "dead", "slam", "sweep", "cast", "spin", "spin2", "charge", "vent", "pulse", "open", "tilt",
         "bash", "cleave", "shield", "strike", "laser", "raise", "shatter", "step_l", "step_r", "throw"]
ALL = ["thornheart", "infernal", "primordial", "harvester", "grand_lunar", "monolith", "warden", "colossus"]

# ------------------------------------------------------------------ painting
def _noise(rng, base, var, S=64):
    im = Image.new("RGBA", (S, S)); px = im.load()
    for y in range(S):
        for x in range(S):
            v = rng.randint(-var, var)
            px[x, y] = tuple(max(0, min(255, c + v)) for c in base) + (255,)
    return im

def _shade(c, f): return tuple(max(0, min(255, int(v * f))) for v in c)

STYLE = {  # block -> (style, base colour, accent colour)
    "dark_oak_wood": ("bark", (60, 44, 28), (36, 25, 15)),
    "stripped_dark_oak_wood": ("rings", (92, 66, 40), (70, 48, 28)),
    "stripped_oak_wood": ("rings", (176, 140, 86), (140, 108, 62)),
    "mangrove_roots": ("roots", (84, 60, 40), (50, 34, 22)),
    "hanging_roots": ("roots", (150, 104, 80), (110, 74, 56)),
    "moss_block": ("moss", (88, 112, 44), (62, 86, 30)),
    "moss_carpet": ("moss", (96, 122, 48), (66, 90, 32)),
    "azalea_leaves": ("leaves", (92, 120, 40), (60, 86, 26)),
    "flowering_azalea_leaves": ("flowers", (92, 120, 40), (220, 120, 200)),
    "pointed_dripstone": ("streaks", (134, 106, 90), (100, 78, 64)),
    "shroomlight": ("glow", (246, 170, 80), (255, 230, 150)),
    "orange_concrete": ("glow", (240, 120, 20), (255, 200, 60)),
    "orange_stained_glass": ("glow", (250, 140, 40), (255, 220, 120)),
    "black_concrete": ("smooth", (14, 12, 16), (30, 26, 30)),
    "magma_block": ("magma", (110, 30, 10), (255, 140, 30)),
    "polished_blackstone": ("smooth", (52, 46, 56), (38, 33, 40)),
    "polished_blackstone_bricks": ("bricks", (48, 42, 50), (28, 24, 30)),
    "blackstone": ("rough", (42, 36, 42), (26, 22, 28)),
    "gilded_blackstone": ("gilded", (44, 38, 44), (236, 180, 40)),
    "deepslate_tiles": ("tiles", (54, 54, 60), (34, 34, 38)),
    "chiseled_deepslate": ("tiles", (66, 66, 72), (40, 40, 46)),
    "end_stone_bricks": ("bricks", (226, 228, 170), (180, 182, 130)),
    "nether_bricks": ("bricks", (60, 24, 30), (34, 12, 16)),
    "purpur_block": ("tiles", (170, 120, 170), (130, 88, 130)),
    "crying_obsidian": ("crying", (34, 10, 60), (170, 60, 255)),
    "obsidian": ("rough", (20, 14, 32), (60, 40, 90)),
    "end_rod": ("glow", (240, 236, 250), (255, 255, 255)),
    "amethyst_block": ("crystal", (150, 96, 220), (230, 190, 255)),
    "amethyst_cluster": ("crystal", (170, 110, 235), (245, 210, 255)),
    "sea_lantern": ("glow", (190, 230, 220), (240, 255, 250)),
    "purple_concrete": ("glow", (120, 40, 170), (190, 100, 240)),
    "netherite_block": ("metal", (66, 60, 64), (110, 102, 108)),
    "iron_block": ("metal", (200, 200, 204), (236, 236, 240)),
    "iron_chain": ("metal", (60, 64, 76), (100, 104, 118)),
    "lightning_rod": ("metal", (190, 110, 70), (230, 150, 100)),
    "polished_deepslate": ("smooth", (70, 70, 76), (50, 50, 56)),
    "cobbled_deepslate": ("rough", (74, 74, 80), (46, 46, 52)),
    "redstone_block": ("glow", (190, 20, 10), (255, 80, 60)),
    "yellow_concrete": ("glow", (240, 190, 30), (255, 230, 120)),
    "cyan_stained_glass": ("glow", (60, 200, 220), (180, 250, 255)),
    "light_blue_stained_glass": ("glow", (110, 180, 240), (210, 240, 255)),
    "tinted_glass": ("smooth", (44, 36, 50), (70, 60, 80)),
    "dark_prismarine": ("tiles", (52, 92, 76), (32, 62, 50)),
    "black_wool": ("rough", (24, 22, 28), (40, 36, 44)),
    "purple_wool": ("rough", (110, 40, 150), (140, 60, 180)),
    "basalt": ("streaks", (80, 80, 86), (56, 56, 62)),
    "budding_amethyst": ("crystal", (140, 90, 200), (220, 170, 255)),
    "calcite": ("smooth", (222, 224, 220), (200, 202, 198)),
    "tuff": ("rough", (108, 110, 100), (84, 86, 78)),
}

def paint(block, seed):
    st, base, acc = STYLE.get(block.split("[")[0], ("rough", (120, 120, 120), (90, 90, 90)))
    rng = random.Random(seed); S = 64
    im = _noise(rng, base, 7); d = ImageDraw.Draw(im)
    if st == "bark":
        for x in range(0, S, 3):
            w = rng.randint(0, 2); d.line([(x + w, 0), (x + rng.randint(-2, 2), S)], fill=acc + (255,))
        for _ in range(6):
            y = rng.randrange(S); x = rng.randrange(S); d.ellipse([x - 3, y - 2, x + 3, y + 2], outline=_shade(acc, 0.7) + (255,))
    elif st == "rings":
        for r in range(4, 46, 5): d.ellipse([32 - r, 32 - r, 32 + r, 32 + r], outline=acc + (255,))
    elif st == "roots":
        im = _noise(rng, _shade(base, 0.5), 5); d = ImageDraw.Draw(im)
        for _ in range(14):
            x, y = rng.randrange(S), 0
            while y < S:
                nx = x + rng.randint(-3, 3); d.line([(x, y), (nx, y + 4)], fill=base + (255,), width=2); x, y = nx, y + 4
    elif st in ("moss", "leaves", "flowers"):
        for _ in range(260):
            x, y = rng.randrange(S), rng.randrange(S); r = rng.randint(1, 3)
            c = _shade(base, rng.uniform(0.7, 1.3)); d.ellipse([x - r, y - r, x + r, y + r], fill=c + (255,))
        if st == "flowers":
            for _ in range(18):
                x, y = rng.randrange(S), rng.randrange(S); d.ellipse([x - 2, y - 2, x + 2, y + 2], fill=acc + (255,))
    elif st == "streaks":
        for x in range(0, S, 4): d.line([(x, 0), (x + rng.randint(-1, 1), S)], fill=acc + (255,))
    elif st == "glow":
        for _ in range(30):
            x, y = rng.randrange(S), rng.randrange(S); d.point((x, y), fill=acc + (255,))
    elif st == "magma":
        for _ in range(12):
            x, y = rng.randrange(S), rng.randrange(S)
            for _ in range(10):
                nx, ny = x + rng.randint(-4, 4), y + rng.randint(-4, 4); d.line([(x, y), (nx, ny)], fill=acc + (255,), width=2); x, y = nx, ny
    elif st == "bricks":
        for y in range(0, S, 8):
            d.line([(0, y), (S, y)], fill=acc + (255,))
            off = 8 if (y // 8) % 2 else 0
            for x in range(off, S, 16): d.line([(x, y), (x, y + 7)], fill=acc + (255,))
    elif st == "tiles":
        for k in range(0, S, 16):
            d.line([(k, 0), (k, S)], fill=acc + (255,)); d.line([(0, k), (S, k)], fill=acc + (255,))
    elif st == "gilded":
        for _ in range(16):
            x, y = rng.randrange(S), rng.randrange(S); d.rectangle([x, y, x + rng.randint(1, 4), y + rng.randint(1, 3)], fill=acc + (255,))
    elif st == "crying":
        for _ in range(20):
            x, y = rng.randrange(S), rng.randrange(S); d.line([(x, y), (x, y + rng.randint(2, 8))], fill=acc + (255,), width=2)
    elif st == "crystal":
        for _ in range(10):
            x = rng.randrange(S); d.line([(x, 0), (x + rng.randint(-10, 10), S)], fill=acc + (255,), width=2)
    elif st == "metal":
        for y in range(S): d.line([(0, y), (S, y)], fill=_shade(base, 0.85 + 0.3 * math.sin(y / 6)) + (255,))
    return im, st in ("glow", "magma", "crying", "crystal")

# ------------------------------------------------------------------ geometry
def bpivot(p):  # rig-space point -> bedrock pivot (px)
    m = pos_model(p); return [round(-m[0] * P, 4), round(m[1] * P, 4), round(m[2] * P, 4)]

def anim_key(q_rig, mv_rig):
    rot = bedrock_rot(to_model(q_rig)) if q_rig else [0, 0, 0]
    m = pos_model(mv_rig)
    return rot, [round(-m[0] * P, 4), round(m[1] * P, 4), round(m[2] * P, 4)]

def build(br, name, rig, outdir, modid="beastsmp"):
    parts = rig.parts
    blocks = []
    for p in parts:
        b = p["block"].split("[")[0]
        if b not in blocks: blocks.append(b)
    cols, TS = 4, 64
    W = cols * TS; H = ((len(blocks) + cols - 1) // cols) * TS
    W2 = 1 << (W - 1).bit_length(); H2 = 1 << (H - 1).bit_length()
    tex = Image.new("RGBA", (W2, H2), (0, 0, 0, 0)); glow = Image.new("RGBA", (W2, H2), (0, 0, 0, 0))
    tile = {}
    glowing_parts = {p["block"].split("[")[0] for p in parts if p["glow"]}
    for i, b in enumerate(blocks):
        x, y = (i % cols) * TS, (i // cols) * TS; tile[b] = (x, y)
        im, g = paint(b, i * 11 + len(name)); tex.paste(im, (x, y))
        if g or b in glowing_parts: glow.paste(im, (x, y))

    # group pivots: first pose that names the group
    groups = sorted({p["g"] for p in parts if p["g"]})
    pivot = {}
    for pn, pose in rig.poses.items():
        for g, (pv, ax, ang, mv) in pose.items():
            pivot.setdefault(g, pv)
    for g in groups:
        if g not in pivot:  # never posed (legs): pivot at the top of the group
            gp = [p for p in parts if p["g"] == g]
            top = max(gp, key=lambda p: p["c"][1])
            pivot[g] = (top["c"][0], max(p["c"][1] for p in gp) + 0.3, top["c"][2])

    bones = [{"name": "root", "pivot": [0, 0, 0]}, {"name": "body", "parent": "root", "pivot": [0, 0, 0], "cubes": []}]
    gb = {}
    for g in groups:
        gb[g] = {"name": g, "parent": "root", "pivot": bpivot(pivot[g]), "cubes": []}; bones.append(gb[g])
    for p in parts:
        b = p["block"].split("[")[0]; tx, ty = tile[b]
        s = [v * P for v in p["s"]]
        cm = [v * P for v in pos_model(p["c"])]
        ctr = [-cm[0], cm[1], cm[2]]
        origin = [round(ctr[0] - s[0] / 2, 4), round(ctr[1] - s[1] / 2, 4), round(ctr[2] - s[2] / 2, 4)]
        def fuv(w, h): return {"uv": [tx + 1, ty + 1], "uv_size": [max(1, min(62, round(w))), max(1, min(62, round(h)))]}
        uv = {"north": fuv(s[0], s[1]), "south": fuv(s[0], s[1]), "east": fuv(s[2], s[1]), "west": fuv(s[2], s[1]),
              "up": fuv(s[0], s[2]), "down": fuv(s[0], s[2])}
        cube = {"origin": origin, "size": [round(v, 4) for v in s], "pivot": [round(v, 4) for v in ctr],
                "rotation": bedrock_rot(to_model(p["q"])), "uv": uv}
        (gb[p["g"]] if p["g"] else bones[1])["cubes"].append(cube)

    geo = {"format_version": "1.12.0", "minecraft:geometry": [{"description": {
        "identifier": f"geometry.{name}", "texture_width": W2, "texture_height": H2,
        "visible_bounds_width": 12, "visible_bounds_height": rig.height + 4, "visible_bounds_offset": [0, rig.height / 2, 0]},
        "bones": bones}]}

    import boss_rigs as brm
    anims = {}
    for pn in POSES:
        pose = rig.poses.get(pn) or {}
        bk = {}
        for g in groups:
            if g in pose:
                pv, ax, ang, mv = pose[g]
                q = brm.q_axis(ax, ang) if ang else (0, 0, 0, 1)
                # rotation about this pose's pivot pv, expressed about the bone pivot P0: extra shift (pv-P0) - R(pv-P0)
                P0 = pivot[g]; dv = tuple(pv[k] - P0[k] for k in range(3)); rdv = brm.q_rot(q, dv)
                mv2 = tuple(mv[k] + dv[k] - rdv[k] for k in range(3))
                rot, pos = anim_key(q if ang else None, mv2)
            else:
                rot, pos = [0, 0, 0], [0, 0, 0]
            bk[g] = {"rotation": {"0.0": rot}, "position": {"0.0": pos}}
        anims[f"pose.{pn}"] = {"loop": "hold_on_last_frame", "animation_length": 0.05, "bones": bk}
    anims["misc.die"] = anims["pose.dead"]
    anims["misc.idle"] = {"loop": True, "animation_length": 3.0, "bones": {"root": {
        "position": {"0.0": [0, 0, 0], "1.5": [0, 0.8, 0], "3.0": [0, 0, 0]},
        "rotation": {"0.0": [0, 0, 0], "1.5": [1.2, 0, 0], "3.0": [0, 0, 0]}}}}
    walk = {}
    legs = [g for g in groups if g.startswith("leg")]
    for i, g in enumerate(legs):
        a = 22 if i % 2 == 0 else -22
        walk[g] = {"rotation": {"0.0": [a, 0, 0], "0.6": [-a, 0, 0], "1.2": [a, 0, 0]}}
    for i, g in enumerate([g for g in groups if g.startswith("arm")]):
        a = -10 if i % 2 == 0 else 10
        walk[g] = {"rotation": {"0.0": [a, 0, 0], "0.6": [-a, 0, 0], "1.2": [a, 0, 0]}}
    walk["root"] = {"position": {"0.0": [0, 0, 0], "0.3": [0, 1.2 if legs else 2.0, 0], "0.6": [0, 0, 0], "0.9": [0, 1.2 if legs else 2.0, 0], "1.2": [0, 0, 0]},
                    "rotation": {"0.0": [0, 0, 2 if legs else 4], "0.6": [0, 0, -(2 if legs else 4)], "1.2": [0, 0, 2 if legs else 4]}}
    anims["move.walk"] = {"loop": True, "animation_length": 1.2, "bones": walk}

    base = os.path.join(outdir, "assets", modid)
    for sub in ("geckolib/models/entity", "geckolib/animations/entity", "textures/entity"):
        os.makedirs(os.path.join(base, sub), exist_ok=True)
    json.dump(geo, open(os.path.join(base, "geckolib/models/entity", f"{name}.geo.json"), "w"), indent=1)
    json.dump({"format_version": "1.8.0", "animations": anims}, open(os.path.join(base, "geckolib/animations/entity", f"{name}.animation.json"), "w"), indent=1)
    tex.save(os.path.join(base, "textures/entity", f"{name}.png")); glow.save(os.path.join(base, "textures/entity", f"{name}_glowmask.png"))
    return len(parts), groups, blocks

if __name__ == "__main__":
    sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "moon"))
    import boss_rigs as br
    out = sys.argv[1]
    for n in (sys.argv[2:] or ALL):
        print(n, build(br, n, br.RIGS[n](), out))
