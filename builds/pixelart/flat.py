"""Photo -> flat pixel-art wall (.litematic), cleaner version.
White balance / tone fixes, edge-preserving smoothing, CIELAB match with a grey-keeping penalty, light dithering.
usage: flat.py photo.png width out.litematic "Name" [--wb] [--gamma g] [--sat s] [--warm w] [--dither d] [--cut cutout.png]
"""
import sys, os, argparse, numpy as np
from PIL import Image, ImageFilter, ImageEnhance
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "burj"))
from pixelart import palette, to_lab

def prep(im, wb, gamma, sat, warm, clahe=0.0):
    if clahe:                                            # local contrast: lifts faces in shadow
        import cv2
        lab = cv2.cvtColor(np.asarray(im), cv2.COLOR_RGB2LAB)
        lab[..., 0] = cv2.createCLAHE(clipLimit=clahe, tileGridSize=(6, 6)).apply(lab[..., 0])
        im = Image.fromarray(cv2.cvtColor(lab, cv2.COLOR_LAB2RGB))
    if gamma != 1.0:
        im = Image.fromarray((255 * (np.asarray(im, float) / 255) ** gamma).astype(np.uint8))
    if sat != 1.0: im = ImageEnhance.Color(im).enhance(sat)
    a = np.asarray(im, float)
    if warm: a = a * [1 + warm, 1 + warm * 0.3, 1 - warm]
    if wb:
        f = a.reshape(-1, 3); lum = f.mean(1); hi = f[lum >= np.percentile(lum, 97)].mean(0)
        g = hi.mean() / hi; a = a * g
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))

def convert(src, width, out, name, wb=False, gamma=1.0, sat=1.0, warm=0.0, dither=0.35, cut=None, clahe=0.0):
    import burj
    names, cols = palette(); lab = to_lab(cols); cB = np.hypot(lab[:, 1], lab[:, 2])
    im = prep(Image.open(src).convert("RGB"), wb, gamma, sat, warm, clahe)
    h = round(im.height * width / im.width)
    # smooth at ~3x the target size so skin/sky become clean areas, then downsample
    big = im.resize((width * 3, h * 3), Image.LANCZOS).filter(ImageFilter.MedianFilter(3)).filter(ImageFilter.ModeFilter(3))
    small = np.asarray(big.resize((width, h), Image.LANCZOS), float)
    keep = None
    if cut:
        keep = np.asarray(Image.open(cut).convert("RGBA").resize((width, h), Image.LANCZOS))[..., 3] > 110
    L = to_lab(small); idx = np.zeros((h, width), int)
    W = np.array([1.0, 0.9, 0.9])
    for y in range(h):
        for x in range(width):
            p = L[y, x]; cP = np.hypot(p[1], p[2])
            d = (((lab - p) * W) ** 2).sum(1)
            if cP < 22: d += 2.0 * np.maximum(0, cB - cP - 4) ** 2        # keep greys/blacks neutral
            k = int(d.argmin()); idx[y, x] = k
            err = (p - lab[k]) * dither
            if x + 1 < width: L[y, x + 1] += err * 7 / 16
            if y + 1 < h:
                if x > 0: L[y + 1, x - 1] += err * 3 / 16
                L[y + 1, x] += err * 5 / 16
                if x + 1 < width: L[y + 1, x + 1] += err / 16
    burj.PAL[:] = ["minecraft:air"]; burj.PIDX.clear(); burj.PIDX["minecraft:air"] = 0
    pid = [burj.B(n) for n in names]
    A = np.zeros((width, h, 1), np.uint8)
    for y in range(h):
        for x in range(width):
            if keep is None or keep[y, x]:
                A[x, h - 1 - y, 0] = pid[idx[y, x]]
    burj.A = A
    total = burj.write_litematic(out, name=name)
    prev = cols[idx].astype(np.uint8)
    if keep is not None: prev[~keep] = 255
    sc = max(2, 900 // max(width, h))
    Image.fromarray(prev).resize((width * sc, h * sc), Image.NEAREST).save(out.rsplit(".", 1)[0] + " preview.png")
    return width, h, total

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    for k in ("src", "width", "out", "name"): ap.add_argument(k)
    ap.add_argument("--wb", action="store_true"); ap.add_argument("--gamma", type=float, default=1.0)
    ap.add_argument("--sat", type=float, default=1.0); ap.add_argument("--warm", type=float, default=0.0)
    ap.add_argument("--dither", type=float, default=0.35); ap.add_argument("--cut"); ap.add_argument("--clahe", type=float, default=0.0)
    g = ap.parse_args()
    print(convert(g.src, int(g.width), g.out, g.name, g.wb, g.gamma, g.sat, g.warm, g.dither, g.cut, g.clahe))
