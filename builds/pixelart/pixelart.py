"""Photo -> vertical pixel-art wall (.litematic). Block colours = real average colours of the vanilla textures (in CIELAB)."""
import sys, os, numpy as np
from PIL import Image, ImageEnhance
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "burj"))
TEX = "/home/claude/mcmeta/a/assets/minecraft/textures/block"
CANDIDATES = []
for c in ("white","orange","magenta","light_blue","yellow","lime","pink","gray","light_gray","cyan","purple","blue","brown","green","red","black"):
    CANDIDATES += [f"{c}_concrete", f"{c}_wool", f"{c}_terracotta", f"{c}_concrete_powder"]
CANDIDATES += ["terracotta","smooth_sandstone","sandstone_top","sand","birch_planks","oak_planks","spruce_planks","dark_oak_planks","jungle_planks",
               "acacia_planks","mangrove_planks","cherry_planks","stripped_birch_log","stripped_oak_log","smooth_stone","stone","andesite","polished_andesite",
               "diorite","polished_diorite","granite","polished_granite","mud_bricks","packed_mud","deepslate","polished_deepslate","blackstone",
               "polished_blackstone","coal_block","brown_mushroom_block","mushroom_stem","bone_block_side","quartz_block_side","calcite","tuff",
               "dripstone_block","clay","dirt","honeycomb_block","pale_oak_planks","snow","quartz_block_top","smooth_basalt","white_concrete_powder","cut_sandstone","red_sandstone_top","mud","resin_block","pale_oak_log_top","lapis_block","blue_ice","packed_ice","dark_prismarine","warped_wart_block","sculk"]
NOISY = {"brown_mushroom_block", "netherrack", "soul_soil", "coarse_dirt", "granite", "diorite", "andesite", "nether_wart_block", "bone_block_side", "dirt"}
CANDIDATES = [c for c in CANDIDATES if c not in NOISY]
NAME = {"sandstone_top": "smooth_sandstone", "bone_block_side": "bone_block", "quartz_block_side": "quartz_block", "snow": "snow_block",
        "quartz_block_top": "quartz_block", "red_sandstone_top": "smooth_red_sandstone", "pale_oak_log_top": "pale_oak_wood"}

def to_lab(rgb):
    c = rgb / 255.0
    c = np.where(c > 0.04045, ((c + 0.055) / 1.055) ** 2.4, c / 12.92)
    M = np.array([[0.4124, 0.3576, 0.1805], [0.2126, 0.7152, 0.0722], [0.0193, 0.1192, 0.9505]])
    xyz = c @ M.T / np.array([0.95047, 1.0, 1.08883])
    f = np.where(xyz > 0.008856, np.cbrt(xyz), 7.787 * xyz + 16 / 116)
    return np.stack([116 * f[..., 1] - 16, 500 * (f[..., 0] - f[..., 1]), 200 * (f[..., 1] - f[..., 2])], -1)

def palette():
    names, cols = [], []
    for n in CANDIDATES:
        p = os.path.join(TEX, n + ".png")
        if not os.path.exists(p): continue
        im = np.asarray(Image.open(p).convert("RGBA"), float)[:16, :16]
        if im[..., 3].min() < 250: continue
        if im[..., :3].reshape(-1, 3).std(0).mean() > 22: continue          # skip busy textures (they read as noise)
        names.append("minecraft:" + NAME.get(n, n)); cols.append(im[..., :3].reshape(-1, 3).mean(0))
    return names, np.array(cols)

def convert(src, width, out, name):
    import burj
    names, cols = palette(); lab = to_lab(cols)
    im = Image.open(src).convert("RGB")
    from PIL import ImageOps
    im = ImageOps.autocontrast(im, cutoff=1, preserve_tone=True)
    a = np.asarray(im, float) / 255.0
    a = a ** 0.8                                         # lift the shadows (dim webcam photos)
    im = Image.fromarray((a * 255).clip(0, 255).astype(np.uint8))
    im = ImageEnhance.Contrast(im).enhance(1.12); im = ImageEnhance.Color(im).enhance(1.1)
    h = round(im.height * width / im.width)
    small = np.asarray(im.resize((width, h), Image.LANCZOS), float)
    # Floyd-Steinberg dithering in Lab for smooth gradients
    L = to_lab(small); idx = np.zeros((h, width), int)
    W8 = np.array([1.0, 0.8, 0.8])                      # weight lightness over chroma, like the eye
    for y in range(h):
        for x in range(width):
            d = (((lab - L[y, x]) * W8) ** 2).sum(1); k = int(d.argmin()); idx[y, x] = k
            err = (L[y, x] - lab[k]) * 0.25
            if x + 1 < width: L[y, x + 1] += err * 7 / 16
            if y + 1 < h:
                if x > 0: L[y + 1, x - 1] += err * 3 / 16
                L[y + 1, x] += err * 5 / 16
                if x + 1 < width: L[y + 1, x + 1] += err * 1 / 16
    # volume: x = width, y = height (top row at the top), z = 1
    burj.PAL[:] = ["minecraft:air"]; burj.PIDX.clear(); burj.PIDX["minecraft:air"] = 0
    pid = [burj.B(n) for n in names]
    A = np.zeros((width, h, 1), np.uint8)
    for y in range(h):
        for x in range(width):
            A[x, h - 1 - y, 0] = pid[idx[y, x]]
    burj.A = A
    total = burj.write_litematic(out, name=name)
    prev = (cols[idx]).astype(np.uint8)
    sc = max(2, 900 // max(width, h))
    Image.fromarray(prev).resize((width * sc, h * sc), Image.NEAREST).save(out.rsplit(".", 1)[0] + " preview.png")
    used = sorted(set(names[i] for i in idx.flat))
    return width, h, total, used

if __name__ == "__main__":
    print(convert(sys.argv[1], int(sys.argv[2]), sys.argv[3], sys.argv[4]))
