"""Voxel kit for real-size landmark builds (1 block = 1 m).

A Build is a numpy grid of palette indices. Shapes are evaluated on block centres, so every primitive is exact
to the metre. Curved surfaces (domes, cones) get a half-slab pass so their outlines read smoother.
Export: .litematic (Litematica) and a Blender preview render (render.py)."""
import math
import numpy as np

AIR = "minecraft:air"

class Build:
    def __init__(self, name, size, origin=(0, 0, 0), author="Beast SMP", desc=""):
        """size = (X, Y, Z) blocks; origin = grid index of world (0,0,0) (x east, y up, z south)"""
        self.name, self.author, self.desc = name, author, desc
        self.X, self.Y, self.Z = size
        self.ox, self.oy, self.oz = origin
        self.palette = [AIR]
        self.ids = {AIR: 0}
        self.g = np.zeros(size, dtype=np.uint16)
        x = np.arange(self.X) - self.ox + 0.5
        y = np.arange(self.Y) - self.oy + 0.5
        z = np.arange(self.Z) - self.oz + 0.5
        self.x, self.y, self.z = x, y, z

    # ---------------------------------------------------------------- palette / raw access
    def b(self, block):
        if block is None: return 0
        if not block.startswith("minecraft:"): block = "minecraft:" + block
        if block not in self.ids: self.ids[block] = len(self.palette); self.palette.append(block)
        return self.ids[block]

    def _rng(self, lo, hi, axis):
        """index slice covering world coords [lo, hi) on an axis (block centres inside)"""
        o = (self.ox, self.oy, self.oz)[axis]; n = (self.X, self.Y, self.Z)[axis]
        a = max(0, int(math.floor(lo + o))); c = min(n, int(math.ceil(hi + o)))
        return slice(a, max(a, c))

    def region(self, x0, x1, y0, y1, z0, z1):
        sx, sy, sz = self._rng(x0, x1, 0), self._rng(y0, y1, 1), self._rng(z0, z1, 2)
        X = self.x[sx][:, None, None]; Y = self.y[sy][None, :, None]; Z = self.z[sz][None, None, :]
        return (sx, sy, sz), X, Y, Z

    def put(self, sl, mask, block, only=None):
        sub = self.g[sl]
        if only is not None:
            ok = np.isin(sub, [self.b(o) for o in only]); mask = mask & ok
        sub[np.broadcast_to(mask, sub.shape)] = self.b(block)

    def fill(self, x0, x1, y0, y1, z0, z1, mask_fn, block, only=None):
        sl, X, Y, Z = self.region(x0, x1, y0, y1, z0, z1)
        if 0 in self.g[sl].shape: return
        self.put(sl, mask_fn(X, Y, Z), block, only)

    # ---------------------------------------------------------------- primitives (world coords, metres)
    def box(self, x0, x1, y0, y1, z0, z1, block, only=None):
        self.fill(x0, x1, y0, y1, z0, z1, lambda X, Y, Z: np.ones(np.broadcast_shapes(X.shape, Y.shape, Z.shape), bool), block, only)

    def boxc(self, cx, cz, w, d, y0, y1, block, only=None):
        self.box(cx - w / 2, cx + w / 2, y0, y1, cz - d / 2, cz + d / 2, block, only)

    def cyl(self, cx, cz, r, y0, y1, block, inner=None, only=None):
        def m(X, Y, Z):
            d = (X - cx) ** 2 + (Z - cz) ** 2 + 0 * Y
            k = d <= r * r
            if inner is not None: k &= d > inner * inner
            return k
        self.fill(cx - r - 1, cx + r + 1, y0, y1, cz - r - 1, cz + r + 1, m, block, only)

    def poly_prism(self, pts, y0, y1, block, only=None, inset=0.0):
        """convex or concave polygon [(x,z)...] extruded between y0 and y1"""
        P = np.array(pts, float)
        xs, zs = P[:, 0], P[:, 1]
        def m(X, Y, Z):
            inside = np.zeros(np.broadcast_shapes(X.shape, Z.shape), bool)
            n = len(P)
            for i in range(n):
                xa, za = P[i]; xb, zb = P[(i + 1) % n]
                cond = ((za > Z) != (zb > Z)) & (X < (xb - xa) * (Z - za) / (zb - za + 1e-12) + xa)
                inside ^= cond
            return inside & np.ones_like(Y, bool)
        self.fill(xs.min() - 1, xs.max() + 1, y0, y1, zs.min() - 1, zs.max() + 1, m, block, only)

    def revolve(self, cx, cz, y0, h, rfun, block, shell=None, only=None, slabs=None):
        """solid of revolution: radius rfun(t) at t=(y-y0)/h in [0,1]. shell: wall thickness (hollow inside)."""
        rmax = max(rfun(t) for t in np.linspace(0, 1, 101))
        def m(X, Y, Z):
            t = np.clip((Y - y0) / h, 0, 1)
            R = np.vectorize(rfun)(t) if not hasattr(rfun, "np") else rfun(t)
            d = np.sqrt((X - cx) ** 2 + (Z - cz) ** 2)
            k = (d <= R) & (Y >= y0) & (Y <= y0 + h)
            if shell is not None: k &= d > R - shell
            return k
        self.fill(cx - rmax - 1, cx + rmax + 1, y0, y0 + h, cz - rmax - 1, cz + rmax + 1, m, block, only)
        if slabs:   # half-block refinement of the top surface of the curve
            def ms(X, Y, Z):
                d = np.sqrt((X - cx) ** 2 + (Z - cz) ** 2)
                lo_t = np.clip((Y - 0.25 - y0) / h, 0, 1); hi_t = np.clip((Y + 0.25 - y0) / h, 0, 1)
                f = np.vectorize(rfun)
                return (d <= f(lo_t)) & (d > f(hi_t)) & (Y >= y0) & (Y <= y0 + h + 1)
            sl, X, Y, Z = self.region(cx - rmax - 1, cx + rmax + 1, y0, y0 + h + 1, cz - rmax - 1, cz + rmax + 1)
            mk = ms(X, Y, Z) & (self.g[sl] == 0)
            self.put(sl, mk, slabs)

    def sphere(self, cx, cy, cz, r, block, inner=None, only=None, ymin=-1e9):
        def m(X, Y, Z):
            d = (X - cx) ** 2 + (Y - cy) ** 2 + (Z - cz) ** 2
            k = (d <= r * r) & (Y >= ymin)
            if inner is not None: k &= d > inner * inner
            return k
        self.fill(cx - r - 1, cx + r + 1, cy - r - 1, cy + r + 1, cz - r - 1, cz + r + 1, m, block, only)

    def mask(self, x0, x1, y0, y1, z0, z1, fn, block, only=None):
        """arbitrary shape: fn(X,Y,Z)->bool in world coords"""
        self.fill(x0, x1, y0, y1, z0, z1, fn, block, only)

    def line(self, p0, p1, r, block, only=None):
        """round beam (truss member) of radius r from p0 to p1"""
        p0, p1 = np.array(p0, float), np.array(p1, float)
        lo, hi = np.minimum(p0, p1) - r - 1, np.maximum(p0, p1) + r + 1
        d = p1 - p0; L2 = max(float(d @ d), 1e-9)
        def m(X, Y, Z):
            t = np.clip(((X - p0[0]) * d[0] + (Y - p0[1]) * d[1] + (Z - p0[2]) * d[2]) / L2, 0, 1)
            qx, qy, qz = p0[0] + t * d[0] - X, p0[1] + t * d[1] - Y, p0[2] + t * d[2] - Z
            return qx * qx + qy * qy + qz * qz <= r * r
        self.fill(lo[0], hi[0], lo[1], hi[1], lo[2], hi[2], m, block, only)

    # ---------------------------------------------------------------- arches
    @staticmethod
    def pointed_arch(u, v, w, h, spring):
        """inside a two-centred (Mughal/Gothic) arch opening: u = across (0 centre), v = up from base.
        w = width, spring = height where the curve starts, h = total height to the apex."""
        r = w * 0.5
        rise = max(h - spring, 0.01)
        # two circles centred on the springing line, offset so they meet at the apex
        c = (rise * rise - r * r) / (2 * r) if rise > r else 0.0
        R = r + c
        inside_rect = (np.abs(u) <= r) & (v >= 0) & (v <= spring)
        uu = np.abs(u)
        inside_curve = (v > spring) & ((uu + c) ** 2 + (v - spring) ** 2 <= R * R) & (uu <= r)
        return inside_rect | inside_curve

    @staticmethod
    def round_arch(u, v, w, spring):
        r = w / 2
        return ((np.abs(u) <= r) & (v >= 0) & (v <= spring)) | ((u * u + (v - spring) ** 2 <= r * r) & (v > spring))

    def arch_cut(self, face, c, base, w, h, spring, depth, block=None, kind="pointed", outward=0.0, frame=None, frame_w=1):
        """carve (or fill with `block`) an arch on a wall facing `face` ('n','s','e','w').
        c = position along the wall, base = y of the opening, depth = how deep into the wall from `outward` (the wall face coord).
        frame: block for a 1-block border around the opening on the wall face."""
        sgn = {"n": -1, "s": 1, "e": 1, "w": -1}[face]
        along_x = face in ("n", "s")
        def shape(U, V, ww, hh, sp):
            return self.pointed_arch(U, V, ww, hh, sp) if kind == "pointed" else self.round_arch(U, V, ww, sp)
        d0, d1 = (outward - depth, outward) if sgn > 0 else (outward, outward + depth)
        def m(X, Y, Z):
            U = (X - c) if along_x else (Z - c); V = Y - base
            return shape(U, V, w, h, spring) & np.ones_like(X * Y * Z, bool)
        if along_x: self.mask(c - w, c + w, base, base + h + 1, d0, d1, m, block)
        else: self.mask(d0, d1, base, base + h + 1, c - w, c + w, m, block)
        if frame:
            f0, f1 = (outward - 1, outward) if sgn > 0 else (outward, outward + 1)
            def mf(X, Y, Z):
                U = (X - c) if along_x else (Z - c); V = Y - base
                outer = shape(U, V + frame_w * 0, w + 2 * frame_w, h + frame_w, spring)
                return outer & ~shape(U, V, w, h, spring) & np.ones_like(X * Y * Z, bool)
            g = self.g
            if along_x: self.mask(c - w - 2, c + w + 2, base, base + h + frame_w + 1, f0, f1, mf, frame, only=None)
            else: self.mask(f0, f1, base, base + h + frame_w + 1, c - w - 2, c + w + 2, mf, frame, only=None)

    # ---------------------------------------------------------------- symmetry helpers
    def sym4(self, fn):
        """call fn(face) for the 4 faces n,e,s,w"""
        for f in "nesw": fn(f)

    # ---------------------------------------------------------------- output
    def count(self):
        n = np.bincount(self.g.ravel(), minlength=len(self.palette))
        return {self.palette[i]: int(c) for i, c in enumerate(n) if i and c}

    def crop(self):
        nz = np.argwhere(self.g)
        lo, hi = nz.min(0), nz.max(0) + 1
        self.g = self.g[lo[0]:hi[0], lo[1]:hi[1], lo[2]:hi[2]].copy()
        self.X, self.Y, self.Z = self.g.shape
        self.ox -= lo[0]; self.oy -= lo[1]; self.oz -= lo[2]

    def save_litematic(self, path):
        from litemapy import Region, Schematic, BlockState
        self.crop()
        reg = Region(0, 0, 0, self.X, self.Y, self.Z)
        pal = []
        for s in self.palette:
            if "[" in s:
                name, props = s[:-1].split("[")
                pal.append(BlockState(name, **{k: v for k, v in (p.split("=") for p in props.split(","))}))
            else: pal.append(BlockState(s))
        reg._Region__palette = pal
        reg._Region__blocks = self.g.astype(np.uint32)
        sch = reg.as_schematic(name=self.name, author=self.author, description=self.desc)
        sch.save(path)
        return path

    def save_npz(self, path):
        np.savez_compressed(path, g=self.g, palette=np.array(self.palette), name=self.name)
        return path

def onion(base=0.92, neck=0.06):
    """onion / Mughal dome profile r(t)/Rmax, t = 0 (springing) .. 1 (tip)"""
    pts = [(0, base), (0.1, 0.975), (0.22, 1.0), (0.36, 0.985), (0.5, 0.91), (0.62, 0.78), (0.72, 0.6), (0.8, 0.42), (0.87, 0.26), (0.93, 0.13), (1.0, neck)]
    ts, rs = zip(*pts)
    return lambda t: float(np.interp(t, ts, rs))

def arch_plane(B, px, pz, nx, nz, base, w, h, spring, depth, block=None, kind="pointed", frame=None, frame_w=1, rect_frame=None, rect_pad=2):
    """arch on any vertical wall: (px,pz) = point on the wall face at the arch centre, (nx,nz) = outward normal.
    Carves `depth` into the wall (block None = air) and optionally draws a border on the face."""
    nl = math.hypot(nx, nz); nx, nz = nx / nl, nz / nl
    tx, tz = -nz, nx                                   # along-wall direction
    R = w + 4 + rect_pad
    def UVD(X, Y, Z):
        U = (X - px) * tx + (Z - pz) * tz; D = -((X - px) * nx + (Z - pz) * nz); V = Y - base
        return U, V, D
    def shape(U, V, ww, hh, sp):
        return Build.pointed_arch(U, V, ww, hh, sp) if kind == "pointed" else Build.round_arch(U, V, ww, sp)
    box = (px - R - depth, px + R + depth, base - 1, base + h + rect_pad + 3, pz - R - depth, pz + R + depth)
    B.mask(*box, lambda X, Y, Z: (lambda U, V, D: shape(U, V, w, h, spring) & (D >= -0.01) & (D < depth))(*UVD(X, Y, Z)), block)
    if frame:
        B.mask(*box, lambda X, Y, Z: (lambda U, V, D: shape(U, V, w + 2 * frame_w, h + frame_w, spring) & ~shape(U, V, w, h, spring)
                                      & (D >= -0.01) & (D < 1))(*UVD(X, Y, Z)), frame, only=None)
    if rect_frame:
        hw = w / 2 + rect_pad; top = h + rect_pad
        B.mask(*box, lambda X, Y, Z: (lambda U, V, D: (((np.abs(np.abs(U) - hw) < 0.5) & (V >= 0) & (V <= top)) |
                                                       ((np.abs(V - top) < 0.5) & (np.abs(U) <= hw + 0.5))) & (D >= -0.01) & (D < 1))(*UVD(X, Y, Z)), rect_frame)

def octagon(cx, cz, half, chamfer):
    h, c = half, chamfer
    return [(cx - h + c, cz - h), (cx + h - c, cz - h), (cx + h, cz - h + c), (cx + h, cz + h - c),
            (cx + h - c, cz + h), (cx - h + c, cz + h), (cx - h, cz + h - c), (cx - h, cz - h + c)]

def reg_octagon(cx, cz, r):
    return [(cx + r * math.cos(math.pi / 8 + k * math.pi / 4), cz + r * math.sin(math.pi / 8 + k * math.pi / 4)) for k in range(8)]
