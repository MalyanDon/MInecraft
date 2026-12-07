"""Photo -> 3D statue (.litematic).

1. person cut-out mask (rembg u2net_human_seg, precomputed PNG with alpha)
2. depth map (Depth Anything V2 small, precomputed .npy)
3. body volume = "inflated" silhouette (rounded like a real body) + face/body relief from the depth map
4. front faces coloured from the photo (CIELAB match to real block-texture colours), sides/back from the same column

usage: statue.py cutout.png depth.npy height out.litematic "Name" [flip]
"""
import sys, os, numpy as np
from PIL import Image, ImageFilter
from scipy import ndimage
sys.path.insert(0, os.path.dirname(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "burj"))
from pixelart import palette, to_lab

def match(names, cols, rgb):
    """nearest block colour per pixel; punish adding colour to near-grey pixels (removes blue/purple casts)."""
    lab = to_lab(cols); P = to_lab(rgb.reshape(-1, 3).astype(float))
    cP = np.hypot(P[:, 1], P[:, 2]); cB = np.hypot(lab[:, 1], lab[:, 2])
    d = ((P[:, None, :] - lab[None]) ** 2 * np.array([1.0, 0.9, 0.9])).sum(-1)
    d += 1.5 * np.maximum(0, cB[None] - cP[:, None] - 6) ** 2 * (cP[:, None] < 14)   # keep greys grey
    return d.argmin(1).reshape(rgb.shape[:2])

def build(cut, depth, height, out, name, thick=0.62, relief=0.10, wb=None, gamma=1.0, dcut=0.0, sat=1.0, warm=0.0):
    import burj
    names, cols = palette()
    im = Image.open(cut).convert("RGBA")
    dep = np.load(depth)
    # crop to the person
    a = np.asarray(im)[..., 3].copy()
    if dcut:                                                     # drop background bits that rembg kept (chairs etc.)
        med = np.median(dep[a > 128]); a[dep < med * dcut] = 0
        im.putalpha(Image.fromarray(a))
    ys, xs = np.where(a > 128)
    box = (xs.min(), ys.min(), xs.max() + 1, ys.max() + 1)
    im = im.crop(box); dep = dep[box[1]:box[3], box[0]:box[2]]
    w = round(im.width * height / im.height); h = height
    # smooth colours (flat statue paint, no speckle) at a finer res, then downsample
    rgb = im.convert("RGB").filter(ImageFilter.MedianFilter(5))
    if gamma != 1.0:
        rgb = Image.fromarray((255 * (np.asarray(rgb, float) / 255) ** gamma).astype(np.uint8))
    if sat != 1.0 or warm:
        from PIL import ImageEnhance
        rgb = ImageEnhance.Color(rgb).enhance(sat)
        rgb = Image.fromarray(np.clip(np.asarray(rgb, float) * [1 + warm, 1 + warm * 0.3, 1 - warm], 0, 255).astype(np.uint8))
    if wb is not None:                                           # white balance from the original photo's highlights
        o = np.asarray(Image.open(wb).convert("RGB"), float).reshape(-1, 3)
        lum = o.mean(1); hi = o[lum >= np.percentile(lum, 97)].mean(0)
        g = hi.mean() / hi; g = 1 + (g - 1) * 0.8
        rgb = Image.fromarray(np.clip(np.asarray(rgb, float) * g, 0, 255).astype(np.uint8))
    rgb = np.asarray(rgb.resize((w, h), Image.LANCZOS), float)
    al = np.asarray(im.split()[3].resize((w, h), Image.LANCZOS), float) / 255
    dm = np.asarray(Image.fromarray(dep.astype(np.float32)).resize((w, h), Image.BILINEAR))
    M = al > 0.5
    lab, n = ndimage.label(M); sizes = ndimage.sum(M, lab, range(1, n + 1))
    M = lab == (1 + int(np.argmax(sizes)))                      # largest blob only
    M = ndimage.binary_fill_holes(M)
    # inflation: circular cross-section from the distance to the silhouette edge
    D = ndimage.distance_transform_edt(M)
    Dl = ndimage.distance_transform_edt(np.pad(M, ((0, 0), (0, 0)), constant_values=0))
    R = ndimage.maximum_filter(D, size=max(3, w // 6))           # local radius (limb vs torso)
    infl = np.sqrt(np.clip(2 * R * D - D * D, 0, None)) * thick
    # relief from the depth model (nose, brow, chin, chest), normalised inside the mask
    v = dm[M]; lo, hi = np.percentile(v, 2), np.percentile(v, 98)
    rel = np.clip((dm - lo) / max(1e-6, hi - lo), 0, 1) * w * relief
    rel = ndimage.gaussian_filter(rel, 0.8)
    front = np.where(M, infl + rel, 0)
    back = np.where(M, infl * 0.85, 0)
    zc = int(np.ceil(front.max())) + 1
    depthZ = zc + int(np.ceil(back.max())) + 2
    idx = match(names, cols, rgb)
    burj.PAL[:] = ["minecraft:air"]; burj.PIDX.clear(); burj.PIDX["minecraft:air"] = 0
    pid = np.array([burj.B(nm) for nm in names], np.uint8)
    PED = burj.B("minecraft:polished_blackstone"); RIM = burj.B("minecraft:chiseled_quartz_block")
    ped = 3
    A = np.zeros((w + 4, h + ped, depthZ + 4), np.uint8)
    for y in range(h):
        Y = ped + (h - 1 - y)
        for x in range(w):
            if not M[y, x]: continue
            zf = zc - int(round(front[y, x])); zb = zc + int(round(back[y, x]))
            A[w + 1 - x, Y, zf + 2: zb + 3] = pid[idx[y, x]]
    # hollow it (keep 2-block shell) so it's cheaper to build
    S = A > 0
    inner = ndimage.binary_erosion(S, iterations=2)
    A[inner] = 0
    # pedestal under the bottom cut
    foot = S[:, ped:ped + 2, :].any(1)
    foot = ndimage.binary_dilation(foot, iterations=1)
    for yy in range(ped):
        A[:, yy, :][foot] = RIM if yy == ped - 1 else PED
    # Litematica wants z = front facing north: model front is low z already
    burj.A = A
    total = burj.write_litematic(out, name=name)
    # previews: 3/4 views with sun shading
    from vox_render import render
    C = np.zeros((len(burj.PAL), 3)); C[PED] = (35, 32, 38); C[RIM] = (230, 226, 218)
    for k, p in enumerate(pid): C[p] = cols[k]
    sc = max(2.0, 420 / max(A.shape[0], A.shape[1]))
    views = [render(A, C, yaw=yw, pitch=12, scale=sc, bg=(205, 215, 228)) for yw in (180, 215, 140, 270)]
    views = [v if isinstance(v, Image.Image) else Image.fromarray(np.asarray(v, np.uint8)) for v in views]
    canvas = Image.new("RGB", (sum(v.width for v in views) + 30, max(v.height for v in views)), (205, 215, 228)); x = 0
    for v in views: canvas.paste(v, (x, 0)); x += v.width + 10
    canvas.save(out.rsplit(".", 1)[0] + " preview.png")
    return A.shape, total

if __name__ == "__main__":
    import argparse
    ap = argparse.ArgumentParser(); [ap.add_argument(k) for k in ("cut", "depth", "height", "out", "name")]
    ap.add_argument("--wb"); ap.add_argument("--gamma", type=float, default=1.0); ap.add_argument("--dcut", type=float, default=0.0)
    ap.add_argument("--sat", type=float, default=1.0); ap.add_argument("--warm", type=float, default=0.0)
    ap.add_argument("--thick", type=float, default=0.62); ap.add_argument("--relief", type=float, default=0.10)
    g = ap.parse_args()
    print(build(g.cut, g.depth, int(g.height), g.out, g.name, g.thick, g.relief, g.wb, g.gamma, g.dcut, g.sat, g.warm))
