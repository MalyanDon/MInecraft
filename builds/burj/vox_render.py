"""Raycast renderer for a voxel volume A[x,y,z] (palette indices) -> image, orthographic 3/4 view with sun shading."""
import math
import numpy as np
from PIL import Image

def render(A, colors, yaw=35.0, pitch=18.0, scale=1.0, region=None, bg=(150, 195, 240), sun=(0.55, 0.75, -0.35), alpha_idx=()):
    """region = (y0, y1) to render a horizontal slice of the tower (close-ups); scale = pixels per block"""
    sx, sy, sz = A.shape
    y0, y1 = region or (0, sy)
    cy, cp, sy_, sp = math.cos(math.radians(yaw)), math.cos(math.radians(pitch)), math.sin(math.radians(yaw)), math.sin(math.radians(pitch))
    d = np.array([-sy_ * cp, -sp, -cy * cp])               # view direction (into the scene)
    right = np.array([cy, 0, -sy_]); up = np.cross(right, d); up /= np.linalg.norm(up)
    ctr = np.array([sx / 2, (y0 + y1) / 2, sz / 2])
    half_w = (abs(right[0]) * sx + abs(right[2]) * sz) / 2 + 2
    half_h = (abs(up[1]) * (y1 - y0) + abs(up[0]) * sx + abs(up[2]) * sz) / 2 + 2
    W, H = int(2 * half_w * scale), int(2 * half_h * scale)
    us = (np.arange(W) - W / 2) / scale; vs = (H / 2 - np.arange(H)) / scale
    U, V = np.meshgrid(us, vs)
    R = max(sx, sz, y1 - y0) * 1.5
    O = ctr[None, None, :] + U[..., None] * right + V[..., None] * up - d * R
    O = O.reshape(-1, 3); n = O.shape[0]
    col = np.zeros((n, 3)); col[:] = bg
    hit = np.zeros(n, bool)
    step = 0.5 / 1.0
    t = 0.0
    nsteps = int(2 * R / step)
    D = np.broadcast_to(d, (n, 3))
    prev = np.floor(O).astype(int)
    L = np.array(sun) / np.linalg.norm(sun)
    alive = np.ones(n, bool)
    for k in range(nsteps):
        P = O + D * t
        ix = np.floor(P).astype(int)
        inb = alive & (ix[:, 0] >= 0) & (ix[:, 0] < sx) & (ix[:, 1] >= y0) & (ix[:, 1] < y1) & (ix[:, 2] >= 0) & (ix[:, 2] < sz)
        idx = np.nonzero(inb)[0]
        if idx.size:
            v = A[ix[idx, 0], ix[idx, 1], ix[idx, 2]]
            solid = v != 0
            h = idx[solid]
            if h.size:
                diff = ix[h] - prev[h]
                nrm = np.zeros((h.size, 3)); ax = np.argmax(np.abs(diff), axis=1)
                nrm[np.arange(h.size), ax] = -np.sign(diff[np.arange(h.size), ax])
                lam = 0.55 + 0.45 * np.clip(nrm @ L, 0, 1)
                c = colors[v[solid]].astype(float)
                col[h] = c * lam[:, None]
                alive[h] = False
        prev = ix
        t += step
        if not alive.any(): break
    img = col.reshape(H, W, 3).clip(0, 255).astype(np.uint8)
    return Image.fromarray(img)
