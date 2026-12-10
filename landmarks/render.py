"""Blender preview of a voxel build: python3 render.py build.npz out.png [--yaw 30] [--pitch 25] [--size 1200] [--samples 32]"""
import sys, math, json, numpy as np, bpy, bmesh
from mathutils import Vector

COL = {  # rough average texture colours (sRGB 0-255)
 "white_concrete": (207, 213, 214), "smooth_quartz": (236, 230, 222), "quartz_block": (235, 229, 221), "quartz_bricks": (234, 228, 219),
 "chiseled_quartz_block": (231, 226, 218), "quartz_pillar": (235, 230, 222), "smooth_quartz_slab": (236, 230, 222), "quartz_slab": (235, 229, 221),
 "polished_blackstone": (53, 48, 56), "black_concrete": (8, 10, 15), "blackstone": (42, 36, 41), "gold_block": (246, 208, 61),
 "red_sandstone": (186, 99, 29), "smooth_red_sandstone": (181, 97, 31), "cut_red_sandstone": (189, 101, 32), "red_sandstone_slab": (186, 99, 29),
 "water": (52, 92, 200), "grass_block": (95, 140, 60), "white_terracotta": (210, 178, 161), "sandstone": (216, 203, 155), "smooth_sandstone": (223, 214, 170),
 "cut_sandstone": (218, 206, 160), "chiseled_sandstone": (216, 202, 155), "sandstone_slab": (216, 203, 155), "iron_block": (220, 220, 220),
 "brown_concrete": (96, 59, 31), "light_gray_concrete": (125, 125, 115), "gray_concrete": (54, 57, 61), "stone_bricks": (122, 121, 122),
 "polished_andesite": (132, 134, 133), "andesite": (136, 136, 136), "deepslate_tiles": (54, 54, 55), "copper_block": (192, 107, 79),
 "oxidized_copper": (82, 162, 132), "weathered_copper": (108, 153, 110), "glass": (175, 213, 219), "light_blue_stained_glass": (102, 153, 216),
 "cyan_stained_glass": (76, 127, 153), "gray_stained_glass": (76, 76, 76), "black_stained_glass": (25, 25, 25), "iron_bars": (110, 110, 110),
 "mud_bricks": (137, 103, 79), "packed_mud": (142, 106, 79), "terracotta": (152, 94, 67), "bricks": (150, 97, 83), "calcite": (223, 224, 220),
 "diorite": (188, 188, 188), "polished_diorite": (192, 193, 194), "smooth_stone": (159, 159, 159), "tuff": (108, 109, 102),
 "stone": (125, 125, 125), "cobblestone": (127, 127, 127), "mossy_stone_bricks": (115, 121, 105), "dirt": (134, 96, 67),
 "brown_terracotta": (77, 51, 35), "yellow_terracotta": (186, 133, 35), "orange_terracotta": (161, 83, 37), "light_gray_terracotta": (135, 107, 98),
 "dark_oak_planks": (66, 43, 20), "spruce_planks": (114, 84, 48), "green_concrete": (73, 91, 36), "lime_concrete": (94, 168, 24),
 "red_concrete": (142, 32, 32), "blue_concrete": (44, 46, 143), "light_blue_concrete": (35, 137, 198), "yellow_concrete": (240, 175, 21),
 "glowstone": (171, 131, 84), "sea_lantern": (172, 199, 190), "end_stone_bricks": (218, 224, 162), "prismarine_bricks": (99, 171, 158),
 "chain": (60, 66, 80), "deepslate_bricks": (70, 70, 71), "polished_deepslate": (72, 72, 73), "netherite_block": (66, 61, 63),
 "dripstone_block": (134, 107, 92), "granite": (149, 103, 85), "polished_granite": (154, 106, 89), "warped_planks": (43, 104, 99),
 "copper_grate": (192, 107, 79), "waxed_copper_block": (192, 107, 79), "cut_copper": (191, 106, 80), "white_wool": (233, 236, 236),
 "snow_block": (249, 254, 254), "spruce_leaves": (46, 74, 46), "oak_leaves": (60, 110, 40), "dark_oak_log": (60, 46, 26), "oak_log": (109, 85, 50),
 "lantern": (200, 160, 90), "mud_bricks": (137, 103, 79), "packed_mud": (142, 106, 79), "coarse_dirt": (119, 85, 59), "magma_block": (142, 63, 31), "trial_spawner": (40, 60, 70), "vault": (60, 70, 80),
 "cobweb": (220, 220, 220), "skeleton_skull": (200, 200, 200), "tripwire_hook": (130, 110, 90), "dispenser": (100, 100, 100), "chest": (160, 110, 40), "barrel": (130, 95, 55),
 "deepslate_bricks": (70, 70, 71), "cracked_deepslate_bricks": (64, 64, 65), "polished_blackstone_bricks": (48, 42, 49), "soul_lantern": (90, 190, 200), "soul_sand": (81, 62, 50), "soul_fire": (60, 200, 220),
 "powder_snow": (248, 253, 253), "red_carpet": (160, 39, 34), "chain": (60, 66, 80), "purpur_block": (169, 125, 169), "purpur_pillar": (171, 129, 171), "amethyst_block": (133, 97, 191), "end_rod": (240, 235, 220),
 "raw_iron_block": (166, 135, 107), "bookshelf": (117, 94, 59), "obsidian": (15, 10, 24), "crying_obsidian": (32, 10, 60), "end_stone_brick_wall": (218, 224, 162), "mud_brick_wall": (137, 103, 79), "mud_brick_slab": (137, 103, 79), "polished_deepslate_slab": (72, 72, 73), "polished_blackstone_slab": (53, 48, 56), "polished_blackstone_stairs": (53, 48, 56), "ladder": (125, 95, 55), "tripwire": (200, 200, 200), "orange_stained_glass": (216, 127, 51), "redstone_lamp": (240, 190, 110), "coarse_dirt": (119, 85, 59), "dirt_path": (148, 122, 65), "mossy_cobblestone": (110, 118, 94), "oak_fence": (162, 130, 78), "gravel": (131, 127, 126), "sand": (219, 207, 163), "red_sand": (190, 102, 33), "smooth_quartz_stairs": (236, 230, 222), "chiseled_red_sandstone": (183, 96, 27), "red_sandstone_wall": (186, 99, 29), "sandstone_wall": (216, 203, 155),
 "diorite_wall": (188, 188, 188), "stone_slab": (159, 159, 159), "smooth_sandstone_slab": (223, 214, 170), "campfire": (90, 70, 40),
 "dark_oak_slab": (66, 43, 20), "smooth_stone_slab": (159, 159, 159), "stone_brick_wall": (122, 121, 122), "cobblestone_wall": (127, 127, 127),
 "andesite_wall": (136, 136, 136), "end_stone": (219, 222, 158), "bone_block": (229, 225, 207), "mud_brick_wall": (137, 103, 79), "white_stained_glass": (230, 235, 235), "spruce_log": (58, 37, 16), "birch_leaves": (90, 130, 60), "jungle_leaves": (50, 120, 30), "light_gray_stained_glass": (153, 153, 153), "blue_stained_glass": (51, 76, 178), "tinted_glass": (44, 38, 46),
}
def colour(block):
    n = block.split(":")[-1].split("[")[0]
    for k in (n, n.replace("_slab", ""), n.replace("_stairs", ""), n.replace("_wall", "")):
        if k in COL: return COL[k]
    h = abs(hash(n)) % 255
    return (120 + h % 100, 120, 120)

def main():
    a = sys.argv[1:]
    def opt(k, d):
        if k in a: i = a.index(k); v = a[i + 1]; del a[i:i + 2]; return type(d)(v)
        return d
    yaw = opt("--yaw", 30.0); pitch = opt("--pitch", 24.0); size = opt("--size", 1200); samples = opt("--samples", 24)
    dist = opt("--dist", 1.0)
    src, out = a[0], a[1]
    d = np.load(src); g = d["g"]; pal = list(d["palette"])
    bpy.ops.wm.read_factory_settings(use_empty=True)
    solid = g > 0
    glassy = np.array(["glass" in p or "water" in p or "bars" in p for p in pal])
    X, Y, Z = g.shape
    verts, faces, mats = [], [], []
    pad = np.pad(solid, 1)
    padg = np.pad(g, 1)
    dirs = [((1, 0, 0), [(1, 0, 0), (1, 1, 0), (1, 1, 1), (1, 0, 1)]), ((-1, 0, 0), [(0, 0, 0), (0, 0, 1), (0, 1, 1), (0, 1, 0)]),
            ((0, 1, 0), [(0, 1, 0), (0, 1, 1), (1, 1, 1), (1, 1, 0)]), ((0, -1, 0), [(0, 0, 0), (1, 0, 0), (1, 0, 1), (0, 0, 1)]),
            ((0, 0, 1), [(0, 0, 1), (1, 0, 1), (1, 1, 1), (0, 1, 1)]), ((0, 0, -1), [(0, 0, 0), (0, 1, 0), (1, 1, 0), (1, 0, 0)])]
    V = []; F = []; M = []; nv = 0
    for (dx, dy, dz), quad in dirs:
        nb = padg[1 + dx:1 + dx + X, 1 + dy:1 + dy + Y, 1 + dz:1 + dz + Z]
        exposed = solid & ((nb == 0) | (glassy[nb] & (nb != g)))
        idx = np.argwhere(exposed)
        if not len(idx): continue
        q = np.array(quad, float)
        vv = (idx[:, None, :] + q[None, :, :]).reshape(-1, 3)
        V.append(vv)
        F.append(np.arange(len(idx) * 4).reshape(-1, 4) + nv); nv += len(idx) * 4
        M.append(g[exposed[...]] if False else g[idx[:, 0], idx[:, 1], idx[:, 2]])
    V = np.concatenate(V); F = np.concatenate(F); M = np.concatenate(M)
    # blocks -> blender: x, -z, y (y up -> z up); centre on footprint
    cx, cz = X / 2, Z / 2
    VB = np.stack([V[:, 0] - cx, -(V[:, 2] - cz), V[:, 1]], 1)
    me = bpy.data.meshes.new("b")
    me.vertices.add(len(VB)); me.vertices.foreach_set("co", VB.astype(np.float32).ravel())
    me.loops.add(len(F) * 4); me.loops.foreach_set("vertex_index", F.astype(np.int32).ravel())
    me.polygons.add(len(F)); me.polygons.foreach_set("loop_start", np.arange(0, len(F) * 4, 4, dtype=np.int32))
    me.polygons.foreach_set("loop_total", np.full(len(F), 4, np.int32))
    used = sorted(set(M.tolist())); remap = {u: i for i, u in enumerate(used)}
    for u in used:
        m = bpy.data.materials.new(pal[u]); m.use_nodes = True
        c = colour(pal[u]); lin = [((v / 255) ** 2.2) for v in c]
        bs = m.node_tree.nodes["Principled BSDF"]; bs.inputs["Base Color"].default_value = (*lin, 1)
        bs.inputs["Roughness"].default_value = 0.6
        n = pal[u]
        if "gold" in n: bs.inputs["Metallic"].default_value = 0.9; bs.inputs["Roughness"].default_value = 0.3
        if "glass" in n or "water" in n:
            bs.inputs["Transmission Weight"].default_value = 0.7; bs.inputs["Roughness"].default_value = 0.05
        if "lantern" in n or "glowstone" in n: bs.inputs["Emission Color"].default_value = (*lin, 1); bs.inputs["Emission Strength"].default_value = 3
        me.materials.append(m)
    me.polygons.foreach_set("material_index", np.array([remap[int(v)] for v in M], np.int32))
    me.update(); me.validate()
    ob = bpy.data.objects.new("build", me); bpy.context.scene.collection.objects.link(ob)
    s = bpy.context.scene
    s.render.engine = "CYCLES"; s.cycles.samples = samples; s.cycles.use_denoising = True; s.cycles.device = "CPU"
    s.render.resolution_x = size; s.render.resolution_y = int(size * 0.66)
    w = bpy.data.worlds.new("w"); s.world = w; w.use_nodes = True
    bg = w.node_tree.nodes["Background"]; bg.inputs[0].default_value = (0.55, 0.7, 0.95, 1); bg.inputs[1].default_value = 0.8
    sun = bpy.data.objects.new("sun", bpy.data.lights.new("sun", "SUN")); sun.data.energy = 4.0; sun.data.angle = 0.05
    sun.rotation_euler = (math.radians(42), math.radians(8), math.radians(-40)); s.collection.objects.link(sun)
    gm = bpy.data.meshes.new("ground"); bm = bmesh.new(); bmesh.ops.create_grid(bm, x_segments=2, y_segments=2, size=max(X, Z) * 3); bm.to_mesh(gm); bm.free()
    gob = bpy.data.objects.new("ground", gm); s.collection.objects.link(gob); gob.location.z = -0.02
    gmat = bpy.data.materials.new("gm"); gmat.use_nodes = True; gmat.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value = (0.18, 0.3, 0.12, 1); gm.materials.append(gmat)
    cam = bpy.data.objects.new("cam", bpy.data.cameras.new("cam")); s.collection.objects.link(cam); s.camera = cam
    cam.data.lens = 35; cam.data.clip_end = 5000
    tgt = Vector((0, 0, Y * 0.45))
    vfov = 2 * math.atan(math.tan(math.radians(27)) * 0.66)
    dd = max(math.sqrt(X * X + Z * Z) * 0.55 / math.tan(math.radians(27)), Y * 0.62 / math.tan(vfov / 2)) * dist
    yw, pt = math.radians(yaw), math.radians(pitch)
    cam.location = tgt + Vector((dd * math.sin(yw) * math.cos(pt), -dd * math.cos(yw) * math.cos(pt), dd * math.sin(pt)))
    cam.rotation_euler = (tgt - cam.location).to_track_quat("-Z", "Y").to_euler()
    s.render.filepath = out
    bpy.ops.render.render(write_still=True)
    print("faces", len(F))
main()
