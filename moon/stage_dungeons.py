# Dungeons: Beast Warren + Hollow Crypt (Overworld), Lunar Vault (Moon).
# exec()'d by build_moon.py (shares fn / FILES / jdump / OUT / os / json). Worldgen -> needs a restart.
#
# Each dungeon is one big underground template (generated with the chunks, encapsulated in rock like Trial Chambers).
# When a player comes near, the earth opens: a lined shaft with a ladder is dug from the dungeon's entry hall up to a
# small shrine on the surface. Inside: trial spawners (Overworld) or wave rooms (Moon), traps, loot chests, a boss arena.
# Beating the boss opens the vault gate and gives every fighter a Key; the Vault gives each player one reward roll
# (relics: named netherite / mace / elytra with Beast SMP enchantments). Charts (explorer maps) lead to the dungeons.
def _stage_dungeons():
    import sys, math, gzip, io
    import numpy as np
    import nbtlib
    from nbtlib import tag as T
    _here = os.path.dirname(os.path.abspath(__file__)) if "__file__" in globals() else "/home/claude/minecraft/moon"
    sys.path.insert(0, os.path.join(os.path.dirname(_here), "landmarks"))
    sys.path.insert(0, "/home/claude/minecraft/landmarks")
    from vox import Build, reg_octagon

    # ------------------------------------------------------------------ template writer with block entities + entities
    class D(Build):
        def __init__(self, *a, **k):
            super().__init__(*a, **k); self.be = {}; self.ents = []; self.walls = set()
        def put(self, sl, mask, block, only=None):
            nm = block if block.startswith("minecraft:") else "minecraft:" + block
            if only is None and nm in self.walls: only = ["minecraft:structure_void"]
            super().put(sl, mask, block, only)
        def gi(self, x, y, z):
            return (int(math.floor(x + self.ox)), int(math.floor(y + self.oy)), int(math.floor(z + self.oz)))
        def setb(self, x, y, z, block, nbt=None):
            i = self.gi(x, y, z); self.g[i] = self.b(block)
            if nbt: self.be[i] = nbt
            else: self.be.pop(i, None)
        def marker(self, x, y, z, tags, data=None):
            i = self.gi(x, y, z)
            n = "{id:\"minecraft:marker\",Tags:[%s]%s}" % (",".join('"%s"' % t for t in tags), (",data:" + data) if data else "")
            self.ents.append((i, n))
        def save_structure(self, path):
            nz = np.argwhere(self.g)
            lo = nz.min(0); hi = nz.max(0) + 1
            # keep the full box (air included) so the template carves its rooms out of the rock
            lo = np.zeros(3, int); hi = np.array(self.g.shape)
            pal_list, pal_idx, blocks = [], {}, []
            for idx, name in enumerate(self.palette):
                pass
            def pstate(s):
                if "[" in s:
                    n, pr = s[:-1].split("[")
                    return n, dict(p.split("=") for p in pr.split(","))
                return s, {}
            used = np.unique(self.g)
            for u in used:
                if self.palette[u] == "minecraft:structure_void": continue
                n, pr = pstate(self.palette[u])
                comp = T.Compound({"id": T.String(n)})
                if pr: comp["properties"] = T.Compound({k: T.String(v) for k, v in pr.items()})
                pal_idx[int(u)] = len(pal_list); pal_list.append(comp)
            X, Y, Z = self.g.shape
            for x in range(X):
                for y in range(Y):
                    col = self.g[x, y]
                    for z in range(Z):
                        v = int(col[z])
                        if self.palette[v] == "minecraft:structure_void": continue
                        e = T.Compound({"pos": T.List[T.Int]([x, y, z]), "state": T.Int(pal_idx[v])})
                        if (x, y, z) in self.be: e["nbt"] = nbtlib.parse_nbt(self.be[(x, y, z)])
                        blocks.append(e)
            ents = []
            for (i, n) in self.ents:
                ents.append(T.Compound({"pos": T.List[T.Double]([i[0] + 0.5, i[1] + 0.5, i[2] + 0.5]), "blockPos": T.List[T.Int](list(i)),
                                        "nbt": nbtlib.parse_nbt(n)}))
            root = T.Compound({"DataVersion": T.Int(5023), "size": T.List[T.Int]([X, Y, Z]), "palette": T.List[T.Compound](pal_list),
                               "blocks": T.List[T.Compound](blocks), "entities": T.List[T.Compound](ents)})
            f = nbtlib.File(root, gzipped=True); os.makedirs(os.path.dirname(path), exist_ok=True); f.save(path)

    # ------------------------------------------------------------------ shared pieces
    KEY = {"warren": ('Warren Key', 'gold'), "keep": ('Crypt Key', 'dark_aqua'), "lunar": ('Lunar Key', 'light_purple')}
    def key_snbt(k):
        nm, col = KEY[k]
        return '{id:"minecraft:trial_key",count:1,components:{"minecraft:item_name":{text:"%s",color:"%s"},"minecraft:custom_data":{dng_key:"%s"},"minecraft:enchantment_glint_override":true}}' % (nm, col, k)
    def key_give(k):
        nm, col = KEY[k]
        return 'minecraft:trial_key[minecraft:item_name={text:"%s",color:"%s"},minecraft:custom_data={dng_key:"%s"},minecraft:enchantment_glint_override=true]' % (nm, col, k)
    def chest(B, x, y, z, table, facing="north", kind="chest"):
        B.setb(x, y, z, f"minecraft:{kind}[facing={facing},type=single,waterlogged=false]", '{id:"minecraft:%s",LootTable:"moon:dng/%s"}' % (kind, table))
    def barrel(B, x, y, z, table):
        B.setb(x, y, z, "minecraft:barrel[facing=up,open=false]", '{id:"minecraft:barrel",LootTable:"moon:dng/%s"}' % table)
    def spawner(B, x, y, z, cfg):
        B.setb(x, y, z, "minecraft:trial_spawner[ominous=false,trial_spawner_state=waiting_for_players]",
               '{id:"minecraft:trial_spawner",normal_config:"moon:dng/%s",ominous_config:"moon:dng/%s"}' % (cfg, cfg))
    def vault(B, x, y, z, k, facing="north"):
        B.setb(x, y, z, f"minecraft:vault[facing={facing},ominous=false,vault_state=inactive]",
               '{id:"minecraft:vault",config:{key_item:%s,loot_table:"moon:dng/vault_%s",activation_range:4.0d,deactivation_range:4.5d}}' % (key_snbt(k), k))
    def room(B, x0, x1, y0, y1, z0, z1, wall, floor=None, ceil=None):
        B.box(x0 - 1, x1 + 1, y0 - 1, y1 + 1, z0 - 1, z1 + 1, wall)
        B.box(x0, x1, y0, y1, z0, z1, "air")
        if floor: B.box(x0, x1, y0 - 1, y0, z0, z1, floor)
        if ceil: B.box(x0, x1, y1, y1 + 1, z0, z1, ceil)
    def hall_z(B, x, z0, z1, y0, w, h, wall, floor):
        room(B, x - w // 2, x + w // 2 + 1, y0, y0 + h, min(z0, z1), max(z0, z1), wall, floor)
    def hall_x(B, z, x0, x1, y0, w, h, wall, floor):
        room(B, min(x0, x1), max(x0, x1), y0, y0 + h, z - w // 2, z + w // 2 + 1, wall, floor)
    def entry_ladder(B, x, y0, y1, z, wall):
        for y in range(int(y0), int(y1) + 1):
            B.setb(x, y, z + 2, "minecraft:" + wall); B.setb(x, y, z + 1, "minecraft:ladder[facing=north,waterlogged=false]")
    def arrow_trap(B, x, zc, y0, half, axis="x", wall_block="mud_bricks"):
        """tripwire across a corridor; dispensers (with arrows) in both walls above the hooks' anchor blocks"""
        items = '[{Slot:%db,id:"minecraft:arrow",count:64}]'
        if axis == "x":   # corridor runs along z; wire spans x
            B.setb(x - half, y0, zc, "minecraft:tripwire_hook[attached=true,facing=east,powered=false]")
            B.setb(x + half, y0, zc, "minecraft:tripwire_hook[attached=true,facing=west,powered=false]")
            for xx in np.arange(x - half + 1, x + half, 1.0):
                B.setb(xx, y0, zc, "minecraft:tripwire[attached=true,disarmed=false,east=true,west=true,north=false,south=false,powered=false]")
            for s, fac in ((-1, "east"), (1, "west")):
                B.setb(x + s * (half + 1), y0, zc, f"minecraft:{wall_block}")
                for (dy, dz) in ((1, 0), (0, -1), (0, 1)):
                    B.setb(x + s * (half + 1), y0 + dy, zc + dz, f"minecraft:dispenser[facing={fac},triggered=false]",
                           '{id:"minecraft:dispenser",Items:%s}' % (items % 0))
        else:             # corridor runs along x; wire spans z
            B.setb(x, y0, zc - half, "minecraft:tripwire_hook[attached=true,facing=south,powered=false]")
            B.setb(x, y0, zc + half, "minecraft:tripwire_hook[attached=true,facing=north,powered=false]")
            for zz in np.arange(zc - half + 1, zc + half, 1.0):
                B.setb(x, y0, zz, "minecraft:tripwire[attached=true,disarmed=false,east=false,west=false,north=true,south=true,powered=false]")
            for s, fac in ((-1, "south"), (1, "north")):
                B.setb(x, y0, zc + s * (half + 1), f"minecraft:{wall_block}")
                for (dy, dx) in ((1, 0), (0, -1), (0, 1)):
                    B.setb(x + dx, y0 + dy, zc + s * (half + 1), f"minecraft:dispenser[facing={fac},triggered=false]",
                           '{id:"minecraft:dispenser",Items:%s}' % (items % 0))

    # ================================================================== 1. BEAST WARREN (Overworld, warm biomes)
    def warren():
        B = D("warren", (76, 30, 114), origin=(38, 0, 40))
        W, W2, BONE, FLOOR, ROOT = "mud_bricks", "packed_mud", "bone_block", "coarse_dirt", "rooted_dirt"
        B.box(-38, 38, 0, 30, -40, 74, "minecraft:structure_void")         # untouched rock outside the rooms
        B.walls = {"minecraft:" + W, "minecraft:" + W2}
        # entry hall (north) - the shaft arrives in its ceiling
        room(B, -5, 5, 18, 25, -38, -28, W, FLOOR)
        B.marker(0, 24, -33, ["dng.m", "dng.entry", "dng.t.warren"]); entry_ladder(B, 0, 18, 24, -33, "bone_block")
        for x in (-4, 4):
            for z in (-37, -29): B.box(x - 0.5, x + 0.5, 18, 25, z - 0.5, z + 0.5, BONE)
        B.setb(-4, 21, -33, "minecraft:skeleton_skull[rotation=4]"); B.setb(4, 21, -33, "minecraft:skeleton_skull[rotation=12]")
        # sloped descent to the hub (5 wide), with an arrow trap
        for k in range(24):
            y = 18 - k * 0.5; z = -28 + k
            B.box(-2.5, 2.5, y - 1, y + 5, z, z + 1, W)
            B.box(-1.5, 1.5, y, y + 4, z, z + 1, "air")
            B.box(-1.5, 1.5, y - 1, y, z, z + 1, "mud_brick_slab[type=top]" if k % 2 else W)
        hall_z(B, 0, -5, -14, 6, 3, 5, W, FLOOR)
        arrow_trap(B, 0, -10, 6, 1, "x", W)
        # hub: round hall r 12 with a bone totem, roots and lanterns
        B.cyl(0, 0, 13.5, 5, 19, W)
        B.cyl(0, 0, 12.5, 6, 18, "air")
        B.cyl(0, 0, 12.5, 5, 6, FLOOR)
        B.revolve(0, 0, 18, 4, lambda t: 12.5 * math.sqrt(max(0.0, 1 - t * t)), "air")
        B.revolve(0, 0, 18, 5, lambda t: 13.5 * math.sqrt(max(0.0, 1 - t * t)), W2, only=["minecraft:structure_void"])
        B.box(-1, 1, 6, 13, -1, 1, BONE); B.setb(0, 13, 0, "minecraft:skeleton_skull[rotation=0]")
        for a in range(0, 360, 45):
            x, z = 11 * math.cos(math.radians(a)), 11 * math.sin(math.radians(a))
            B.box(x - 0.5, x + 0.5, 6, 18, z - 0.5, z + 0.5, "mud_brick_wall" if a % 90 else BONE)
            B.setb(x, 17, z, "minecraft:lantern[hanging=false,waterlogged=false]")
        B.mask(-13, 13, 6, 9, -13, 13, lambda X, Y, Z: (np.sin(X * 0.9) * np.cos(Z * 1.1) > 0.75) & (X * X + Z * Z < 140) & (X * X + Z * Z > 16), "bone_block")
        spawner(B, 0, 6, 6, "warren_heavy")
        # west wing: Den of Claws
        hall_x(B, 0, -12, -17, 6, 3, 5, W, FLOOR)
        room(B, -33, -17, 6, 14, -8, 8, W, FLOOR)
        spawner(B, -25, 6, 0, "warren_claws")
        for z in (-7, 7):
            for x in (-31, -19): B.box(x - 0.5, x + 0.5, 6, 14, z - 0.5, z + 0.5, BONE)
        chest(B, -32, 6, -7, "warren_chest", "east"); chest(B, -32, 6, 7, "warren_chest", "east")
        B.mask(-33, -17, 6, 14, -8, 8, lambda X, Y, Z: (Y > 12) & (np.sin(X * 1.7 + Z * 2.3) > 0.88), "cobweb", only=["minecraft:air"])
        # east wing: the Venom Pit - a magma-floored pit with a narrow bone bridge to the loot
        hall_x(B, 0, 12, 17, 6, 3, 5, W, FLOOR)
        room(B, 17, 34, 1, 14, -9, 9, W, FLOOR)
        B.box(17, 34, 1, 2, -9, 9, "magma_block")
        B.box(17, 34, 5, 6, -1, 1, BONE)                                      # bridge
        B.box(30, 34, 1, 6, -9, 9, W); B.box(30, 34, 5, 6, -9, 9, FLOOR)       # far ledge
        B.box(23, 26, 1, 6, 4, 7, BONE); spawner(B, 24, 6, 5, "warren_venom")
        chest(B, 33, 6, -8, "warren_chest", "west"); chest(B, 33, 6, 8, "warren_chest", "west"); barrel(B, 33, 6, 0, "warren_chest")
        for z in (-9, 9):
            for x in range(18, 30, 3): B.setb(x, 3, z if z > 0 else z, "minecraft:pointed_dripstone[thickness=tip,vertical_direction=up,waterlogged=false]") if False else None
        # south: the arena corridor (second arrow trap) and the boss arena
        hall_z(B, 0, 12, 26, 6, 3, 5, W, FLOOR)
        arrow_trap(B, 0, 20, 6, 1, "x", W)
        B.cyl(0, 40, 16.5, 4, 22, W)
        B.cyl(0, 40, 15.5, 5, 21, "air")
        B.cyl(0, 40, 15.5, 4, 5, "sand"); B.mask(-16, 16, 4, 5, 24, 56, lambda X, Y, Z: np.sin(X * 0.7) * np.sin(Z * 0.6) > 0.2, FLOOR, only=["minecraft:sand"])
        B.revolve(0, 40, 21, 4, lambda t: 15.5 * math.sqrt(max(0.0, 1 - t * t)), "air")
        for a in range(0, 360, 30):                                          # rib cage of a colossal beast
            for k in range(12):
                t = k / 11
                r = 15 - 2 * math.sin(t * math.pi); y = 5 + 15 * math.sin(t * math.pi / 2)
                x, z = r * math.cos(math.radians(a)), 40 + r * math.sin(math.radians(a))
                B.box(x - 0.5, x + 0.5, y, y + 1.5, z - 0.5, z + 0.5, BONE)
        B.box(-2.5, 2.5, 6, 10, 24, 26, "air")                                # arena door
        B.marker(0, 6, 40, ["dng.m", "dng.boss", "dng.t.warren"])
        # vault room behind the iron gate
        B.box(-2.5, 2.5, 5, 9, 55, 57, "air"); B.box(-2.5, 2.5, 5, 9, 56, 57, "iron_bars[east=true,west=true,north=false,south=false,waterlogged=false]")
        room(B, -6, 6, 5, 12, 57, 69, W, "gold_block")
        B.box(-6, 6, 4, 5, 57, 69, "cut_red_sandstone"); B.box(-4, 4, 4, 5, 59, 67, "gold_block")
        vault(B, -3, 5, 67, "warren", "north"); vault(B, 3, 5, 67, "warren", "north")
        chest(B, 0, 5, 68, "warren_treasure", "north")
        for x in (-5, 5):
            B.box(x - 0.5, x + 0.5, 5, 12, 58 - 0.5, 58.5, BONE); B.setb(x, 11, 63, "minecraft:lantern[hanging=true,waterlogged=false]")
        return B

    # ================================================================== 2. HOLLOW CRYPT (Overworld, temperate)
    def crypt():
        B = D("crypt", (60, 30, 136), origin=(30, 0, 42))
        W, W2, TL, FL, PB = "deepslate_bricks", "cracked_deepslate_bricks", "deepslate_tiles", "polished_deepslate", "polished_blackstone_bricks"
        B.box(-30, 30, 0, 30, -42, 94, "minecraft:structure_void")
        B.walls = {"minecraft:" + W}
        room(B, -5, 5, 19, 26, -40, -30, W, FL)                                # entry
        B.marker(0, 25, -35, ["dng.m", "dng.entry", "dng.t.keep"]); entry_ladder(B, 0, 19, 25, -35, "polished_blackstone_bricks")
        for k in range(22):                                                    # stairs down
            y = 19 - k * 0.6; z = -30 + k
            B.box(-2.5, 2.5, y - 1, y + 5, z, z + 1, W); B.box(-1.5, 1.5, y, y + 4, z, z + 1, "air")
            B.box(-1.5, 1.5, y - 1, y, z, z + 1, "polished_deepslate_slab[type=top,waterlogged=false]" if k % 2 else FL)
        # gatehouse with a powder-snow pit trap disguised under the carpet of dust
        room(B, -4, 4, 6, 12, -9, -1, W, FL)
        B.box(-1, 2, 4, 6, -7, -3, "powder_snow")
        # the great nave: 15 wide, 44 long, columns, chandeliers, coffins, side chapels
        room(B, -7.5, 7.5, 6, 20, -1, 43, W, FL)
        B.mask(-8.5, 8.5, 20, 27, -1, 43, lambda X, Y, Z: (X * X / 72.25 + (Y - 20) ** 2 / 36 <= 1) & (X * X / 56.25 + (Y - 20) ** 2 / 30 > 1), TL)
        B.mask(-7.5, 7.5, 20, 26, -1, 43, lambda X, Y, Z: X * X / 56.25 + (Y - 20) ** 2 / 30 <= 1, "air")
        for z in range(2, 42, 6):
            for x in (-5.5, 5.5): B.box(x - 0.5, x + 0.5, 6, 20, z - 0.5, z + 0.5, PB)
            B.box(-0.5, 0.5, 14, 25, z - 0.5, z + 0.5, "chain[axis=y,waterlogged=false]")
            B.setb(0, 13, z, "minecraft:soul_lantern[hanging=true,waterlogged=false]")
            for x in (-3, 3):                                                  # stone coffins
                B.box(x - 0.5, x + 1.5, 6, 7, z + 1, z + 3.5, "polished_blackstone_slab[type=bottom,waterlogged=false]")
        for z in (8, 20, 32):                                                  # side chapels with chests
            for s in (-1, 1):
                room(B, s * 8.5 if s > 0 else -13.5, 13.5 if s > 0 else -8.5, 6, 11, z - 2.5, z + 2.5, W, FL)
                B.box(7 if s > 0 else -9, 9 if s > 0 else -7, 6, 10, z - 1.5, z + 1.5, "air")
                chest(B, s * 13, 6, z, "keep_chest", "west" if s > 0 else "east")
                B.setb(s * 12, 9, z - 2, "minecraft:soul_lantern[hanging=true,waterlogged=false]")
        spawner(B, 0, 6, 12, "crypt_guard"); spawner(B, 0, 6, 28, "crypt_arcane")
        B.mask(-7.5, 7.5, 6, 20, -1, 43, lambda X, Y, Z: (Y > 15) & (np.sin(X * 1.9 + Z * 0.7) * np.cos(Z * 1.3) > 0.72), "cobweb", only=["minecraft:air"])
        B.mask(-8.5, 8.5, 6, 20, -1, 43, lambda X, Y, Z: np.sin(X * 3.1 + Y * 1.7 + Z * 2.3) > 0.8, W2, only=["minecraft:" + W])
        # ossuary corridor with arrow traps to the throne room
        hall_z(B, 0, 43, 52, 6, 3, 5, W, FL); arrow_trap(B, 0, 47, 6, 1, "x", W)
        # throne room (boss)
        room(B, -12, 12, 6, 24, 52, 76, W, FL)
        B.box(-4, 4, 6, 8, 70, 75, PB); B.box(-1.5, 1.5, 8, 12, 73, 75, PB)
        B.setb(0, 8, 72, "minecraft:polished_blackstone_stairs[facing=south,half=bottom,shape=straight,waterlogged=false]")
        for z in (55, 61, 67):
            for x in (-10, 10):
                B.box(x - 1, x + 1, 6, 24, z - 1, z + 1, PB)
                B.setb(x, 11, z - 2 if z > 55 else z + 2, "minecraft:soul_fire") if False else None
        B.mask(-12, 12, 6, 7, 52, 76, lambda X, Y, Z: (np.abs(X) < 2) & (Z < 70), "red_carpet", only=["minecraft:air"])
        for x in (-11, 11):
            for z in (53, 75): B.box(x - 0.5, x + 0.5, 6, 7, z - 0.5, z + 0.5, "soul_sand"); B.setb(x, 7, z, "minecraft:soul_fire")
        B.marker(0, 7, 62, ["dng.m", "dng.boss", "dng.t.keep"])
        # vault crypt behind the throne
        B.box(-1.5, 1.5, 6, 10, 76, 78, "air"); B.box(-1.5, 1.5, 6, 10, 77, 78, "iron_bars[east=true,west=true,north=false,south=false,waterlogged=false]")
        room(B, -6, 6, 6, 13, 78, 90, W, "polished_blackstone")
        vault(B, -3, 6, 88, "keep", "north"); vault(B, 3, 6, 88, "keep", "north"); chest(B, 0, 6, 89, "keep_treasure", "north")
        for x in (-5, 5): B.setb(x, 12, 84, "minecraft:soul_lantern[hanging=true,waterlogged=false]")
        return B

    # ================================================================== 3. LUNAR VAULT (Moon)
    def lunar():
        B = D("lunar", (70, 30, 116), origin=(35, 0, 40))
        W, W2, TRIM, LIGHT, FL = "polished_deepslate", "purpur_block", "end_stone_bricks", "sea_lantern", "calcite"
        B.box(-35, 35, 0, 30, -40, 76, "minecraft:structure_void")
        B.walls = {"minecraft:" + W, "minecraft:" + W2}
        room(B, -5, 5, 19, 26, -38, -28, W, FL)
        B.marker(0, 25, -33, ["dng.m", "dng.entry", "dng.t.lunar"]); entry_ladder(B, 0, 19, 25, -33, "end_stone_bricks")
        for k in range(22):
            y = 19 - k * 0.6; z = -28 + k
            B.box(-2.5, 2.5, y - 1, y + 5, z, z + 1, W); B.box(-1.5, 1.5, y, y + 4, z, z + 1, "air")
            B.box(-1.5, 1.5, y - 1, y, z, z + 1, FL)
            if k % 4 == 0: B.box(-2.5, 2.5, y + 4, y + 5, z, z + 1, LIGHT)
        # Hall of Echoes (octagon) - wave room
        B.poly_prism(reg_octagon(0, 0, 14.5), 5, 19, W); B.poly_prism(reg_octagon(0, 0, 13.5), 6, 18, "air"); B.poly_prism(reg_octagon(0, 0, 13.5), 5, 6, FL)
        B.poly_prism(reg_octagon(0, 0, 4), 5, 7, TRIM); B.box(-1, 1, 7, 12, -1, 1, "amethyst_block"); B.box(-0.5, 0.5, 12, 13, -0.5, 0.5, "end_rod[facing=up]")
        for k in range(8):
            a = math.pi / 8 + k * math.pi / 4
            B.box(12 * math.cos(a) - 0.5, 12 * math.cos(a) + 0.5, 6, 18, 12 * math.sin(a) - 0.5, 12 * math.sin(a) + 0.5, "purpur_pillar[axis=y]")
            B.setb(12 * math.cos(a), 17, 12 * math.sin(a), "minecraft:sea_lantern")
        B.marker(0, 7, 6, ["dng.m", "dng.wave", "dng.g.hive"])
        hall_z(B, 0, -6, -14, 6, 3, 5, W, FL)
        # west: Mine Gallery (wave), east: Crystal Archive (wave + loot)
        hall_x(B, 0, -14, -19, 6, 3, 5, W, FL)
        room(B, -34, -19, 6, 13, -9, 9, W, "deepslate")
        B.mask(-34, -19, 6, 13, -9, 9, lambda X, Y, Z: (np.sin(X * 0.8) * np.cos(Z * 0.9) > 0.55) & (Y < 9), "raw_iron_block", only=["minecraft:air"])
        for x in (-31, -25, -22):
            B.box(x - 0.5, x + 0.5, 6, 13, -8.5, 8.5, "dark_oak_planks", only=["minecraft:air"]) if False else B.box(x - 0.5, x + 0.5, 12, 13, -9, 9, "dark_oak_planks")
        B.marker(-26, 7, 0, ["dng.m", "dng.wave", "dng.g.mine"])
        chest(B, -33, 6, -8, "lunar_chest", "east"); chest(B, -33, 6, 8, "lunar_chest", "east")
        hall_x(B, 0, 14, 19, 6, 3, 5, W, FL)
        room(B, 19, 34, 6, 15, -9, 9, W, FL)
        for z in range(-8, 9, 4):
            B.box(31, 34, 6, 14, z - 0.5, z + 0.5, "bookshelf"); B.box(19, 22, 6, 14, z - 0.5, z + 0.5, "amethyst_block")
        B.marker(27, 7, 0, ["dng.m", "dng.wave", "dng.g.brood"])
        chest(B, 33, 6, -2, "lunar_chest", "west"); chest(B, 33, 6, 2, "lunar_chest", "west"); barrel(B, 27, 6, 8, "lunar_chest")
        # south: the core - Void Reaver arena
        hall_z(B, 0, 14, 26, 6, 3, 5, W, FL); arrow_trap(B, 0, 20, 6, 1, "x", W)
        B.cyl(0, 42, 17, 4, 24, W2); B.cyl(0, 42, 16, 5, 23, "air"); B.cyl(0, 42, 16, 4, 5, "obsidian")
        B.revolve(0, 42, 23, 4, lambda t: 16 * math.sqrt(max(0.0, 1 - t * t)), "air")
        B.cyl(0, 42, 16, 4, 5, "crying_obsidian", inner=14.8)
        for a in range(0, 360, 40):
            x, z = 14 * math.cos(math.radians(a)), 42 + 14 * math.sin(math.radians(a))
            B.box(x - 0.5, x + 0.5, 5, 16, z - 0.5, z + 0.5, "end_stone_brick_wall"); B.setb(x, 16, z, "minecraft:end_rod[facing=up]")
        B.box(-2.5, 2.5, 6, 10, 24, 27, "air")
        B.marker(0, 6, 42, ["dng.m", "dng.boss", "dng.t.lunar"])
        B.box(-2.5, 2.5, 5, 9, 57, 60, "air"); B.box(-2.5, 2.5, 5, 9, 58, 59, "iron_bars[east=true,west=true,north=false,south=false,waterlogged=false]")
        room(B, -6, 6, 5, 12, 59, 72, W2, "purpur_pillar[axis=y]")
        vault(B, -3, 5, 70, "lunar", "north"); vault(B, 3, 5, 70, "lunar", "north"); chest(B, 0, 5, 71, "lunar_treasure", "north")
        for x in (-5, 5): B.box(x - 0.5, x + 0.5, 5, 12, 61, 62, LIGHT)
        return B

    # ------------------------------------------------------------------ surface shrines (placed when the dungeon opens)
    def shrine(name, ring, cap, accent):
        B = D(f"{name}_shrine", (11, 8, 11), origin=(5, 1, 5))
        B.box(-5, 6, -1, 0, -5, 6, ring)
        for (x, z) in ((-4, -4), (5, -4), (-4, 5), (5, 5)):
            B.box(x, x + 1, 0, 5, z, z + 1, ring); B.box(x, x + 1, 5, 6, z, z + 1, accent)
        B.box(-4, 6, 5, 6, -4, -3, cap); B.box(-4, 6, 5, 6, 5, 6, cap); B.box(-4, -3, 5, 6, -4, 6, cap); B.box(5, 6, 5, 6, -4, 6, cap)
        B.box(-1, 2, -1, 0, -1, 2, "air")
        return B

    for nm, fn_ in (("warren", warren), ("crypt", crypt), ("lunar", lunar)):
        b = fn_()
        b.save_structure(os.path.join(OUT, "data/moon/structure/dng", nm + ".nbt"))
        if os.environ.get("DNG_NPZ"):          # cut-away preview for Blender (rock removed, roof sliced off)
            g = b.g.copy(); g[g == b.ids.get("minecraft:structure_void", -1)] = 0
            cut = int(os.environ.get("DNG_CUT", "12")); g[:, cut:, :] = 0
            np.savez_compressed(os.path.join(os.environ["DNG_NPZ"], nm + ".npz"), g=g, palette=np.array(b.palette), name=nm)
    shrine("warren", "mud_bricks", "bone_block", "skeleton_skull[rotation=0]").save_structure(os.path.join(OUT, "data/moon/structure/dng/warren_shrine.nbt"))
    shrine("keep", "deepslate_bricks", "polished_blackstone_bricks", "soul_lantern[hanging=false,waterlogged=false]").save_structure(os.path.join(OUT, "data/moon/structure/dng/keep_shrine.nbt"))
    shrine("lunar", "purpur_block", "end_stone_bricks", "end_rod[facing=up]").save_structure(os.path.join(OUT, "data/moon/structure/dng/lunar_shrine.nbt"))

    # ------------------------------------------------------------------ worldgen
    NONE_SPAWNS = {c: {"bounding_box": "piece", "spawns": []} for c in ("ambient", "axolotls", "creature", "misc", "monster", "underground_water_creature", "water_ambient", "water_creature")}
    def world(ns, sid, tmpl, biomes, lo, hi, spacing, sep, salt):
        jdump(f"moon/worldgen/template_pool/dng_{tmpl}.json", {"elements": [{"element": {"element_type": "minecraft:single_pool_element",
              "location": f"moon:dng/{tmpl}", "processors": {"processors": []}, "projection": "rigid"}, "weight": 1}], "fallback": "minecraft:empty"})
        jdump(f"{ns}/worldgen/structure/{sid}.json", {"type": "minecraft:jigsaw", "biomes": biomes, "max_distance_from_center": 116, "size": 1,
              "spawn_overrides": NONE_SPAWNS, "start_height": {"type": "minecraft:uniform", "min_inclusive": {"absolute": lo}, "max_inclusive": {"absolute": hi}},
              "start_pool": f"moon:dng_{tmpl}", "step": "underground_structures", "terrain_adaptation": "encapsulate", "use_expansion_hack": False})
        jdump(f"{ns}/worldgen/structure_set/{sid}.json", {"placement": {"type": "minecraft:random_spread", "salt": salt, "separation": sep, "spacing": spacing},
              "structures": [{"structure": f"{ns}:{sid}", "weight": 1}]})
        jdump(f"{ns}/tags/worldgen/structure/on_{sid}_maps.json", {"values": [f"{ns}:{sid}"]})
    jdump("wild/tags/worldgen/biome/warren_biomes.json", {"values": ["#minecraft:is_savanna", "#minecraft:is_jungle", "#minecraft:is_badlands", "minecraft:desert"]})
    jdump("wild/tags/worldgen/biome/crypt_biomes.json", {"values": ["#minecraft:is_forest", "#minecraft:is_taiga", "minecraft:plains", "minecraft:meadow", "minecraft:snowy_plains",
                                                                    "minecraft:sunflower_plains", "minecraft:swamp", "minecraft:windswept_hills"]})
    world("wild", "beast_warren", "warren", "#wild:warren_biomes", -32, -12, 36, 12, 88171)
    world("wild", "hollow_crypt", "crypt", "#wild:crypt_biomes", -34, -14, 36, 12, 88291)
    world("moon", "lunar_vault", "lunar", "#moon:surface", 2, 22, 24, 8, 88413)

    # ------------------------------------------------------------------ trial spawner configs
    def tsc(name, mobs, total, simul, eject, ticks=40):
        jdump(f"moon/trial_spawner/dng/{name}.json", {"spawn_range": 5, "total_mobs": float(total), "simultaneous_mobs": float(simul),
              "total_mobs_added_per_player": 2.0, "simultaneous_mobs_added_per_player": 1.0, "ticks_between_spawn": ticks,
              "spawn_potentials": [{"data": {"entity": dict({"id": m}, **(x or {}))}, "weight": w} for m, w, x in mobs],
              "loot_tables_to_eject": [{"data": f"moon:dng/{eject}", "weight": 1}]})
    tsc("warren_claws", [("beastsmp:lion", 3, None), ("beastsmp:lioness", 3, None), ("beastsmp:tiger", 2, None)], 7, 3, "spawner_beast")
    tsc("warren_venom", [("beastsmp:cobra", 3, None), ("beastsmp:scorpion", 3, None)], 8, 3, "spawner_beast")
    tsc("warren_heavy", [("beastsmp:rhino", 2, None), ("beastsmp:grizzly", 2, None), ("beastsmp:gorilla", 1, None)], 5, 2, "spawner_beast", 60)
    tsc("crypt_guard", [("minecraft:wither_skeleton", 3, None), ("minecraft:stray", 2, None), ("minecraft:bogged", 2, None)], 10, 4, "spawner_undead", 25)
    tsc("crypt_arcane", [("minecraft:vindicator", 3, None), ("minecraft:evoker", 1, None), ("minecraft:witch", 1, None)], 8, 3, "spawner_undead", 35)

    # ------------------------------------------------------------------ loot
    BE = "beastsmp:"
    ENCH = ["venom", "bleed", "abyss", "maul", "predator", "rending", "thick_skin", "goring", "stinger", "vigor", "might", "prowl", "croc_skin", "gills"]
    def I(item, w=1, lo=1, hi=1, comps=None, mods=None):
        e = {"type": "minecraft:item", "name": item if ":" in item else "minecraft:" + item, "weight": w}
        m = []
        if hi > 1: m.append({"type": "minecraft:set_count", "count": {"type": "minecraft:uniform", "min": lo, "max": hi}})
        if comps: m.append({"type": "minecraft:set_components", "components": comps})
        m += mods or []
        if m: e["modifier"] = m[0] if len(m) == 1 else {"type": "minecraft:sequence", "functions": m}
        return e
    def P(entries, lo=1, hi=1, chance=None):
        p = {"rolls": lo if lo == hi else {"type": "minecraft:uniform", "min": lo, "max": hi}, "entries": entries}
        if chance: p["condition"] = {"type": "minecraft:random_chance", "chance": chance}
        return p
    def LT(name, pools, kind="minecraft:chest"): jdump(f"moon/loot_table/dng/{name}.json", {"type": kind, "pools": pools})
    BOOK = I("book", 1, mods=[{"type": "minecraft:enchant_randomly", "options": [BE + e for e in ENCH]}])
    BOOK_V = I("book", 1, mods=[{"type": "minecraft:enchant_with_levels", "levels": {"type": "minecraft:uniform", "min": 25, "max": 39}}])
    def chart(kind):
        dest = {"warren": "#wild:on_beast_warren_maps", "keep": "#wild:on_hollow_crypt_maps", "lunar": "#moon:on_lunar_vault_maps"}[kind]
        nm = {"warren": ("Beast Warren Chart", "gold"), "keep": ("Hollow Crypt Chart", "dark_aqua"), "lunar": ("Lunar Vault Chart", "light_purple")}[kind]
        return I("buried_trial_chambers_map", 1, mods=[{"type": "minecraft:exploration_map", "decoration": "minecraft:red_x", "destination": dest,
                                                        "search_radius": 100, "skip_existing_chunks": True, "zoom": 2},
                                                       {"type": "minecraft:set_components", "components": {"minecraft:item_name": {"text": nm[0], "color": nm[1]}}}])
    def gear(item, name, color, ench, extra=None, lore=None):
        c = {"minecraft:item_name": {"text": name, "color": color}, "minecraft:enchantments": ench, "minecraft:rarity": "epic"}
        if lore: c["minecraft:lore"] = [{"text": l, "color": "gray", "italic": True} for l in lore]
        if extra: c.update(extra)
        return I(item, 1, comps=c)
    MATS = [I(BE + m, 3, 2, 5) for m in ("lion_pelt", "venom_gland", "bear_claw", "croc_scale", "shark_tooth", "thick_hide", "chitin_plate")]
    LT("warren_chest", [P(MATS + [I(BE + "rhino_horn", 2, 1, 2), I(BE + "silverback_fur", 2, 1, 3)], 3, 5),
                        P([I("gold_ingot", 4, 3, 8), I("diamond", 2, 1, 3), I("golden_apple", 2, 1, 2), I("emerald", 3, 3, 9), I("saddle", 2), I("name_tag", 1), BOOK], 2, 3),
                        P([chart("keep"), chart("warren")], chance=0.12)])
    LT("keep_chest", [P([I("bone", 3, 4, 10), I("iron_ingot", 3, 3, 8), I("emerald", 3, 4, 10), I("experience_bottle", 3, 3, 8), I("arrow", 2, 8, 16)], 3, 5),
                      P([I("diamond", 3, 1, 4), I("golden_apple", 3, 1, 3), I("enchanted_golden_apple", 1), I("netherite_scrap", 1), BOOK_V,
                         I("diamond_sword", 1, mods=[{"type": "minecraft:enchant_with_levels", "levels": 30}]),
                         I("diamond_chestplate", 1, mods=[{"type": "minecraft:enchant_with_levels", "levels": 30}])], 2, 3),
                      P([chart("warren"), chart("keep")], chance=0.12)])
    COMPC = globals().get("COMP", {})
    lunar_mats = []
    for k, base in (("lunarite_ingot", "repeating_command_block"), ("he3", "command_block_minecart"), ("raw_lunarite", "chain_command_block")):
        if k in COMPC: lunar_mats.append(I(base, 3, 1, 4, comps=COMPC[k]))
    LT("lunar_chest", [P(lunar_mats + [I("amethyst_shard", 3, 4, 10), I("ender_pearl", 3, 2, 5), I("echo_shard", 1, 1, 2)], 3, 5),
                       P([I("diamond", 3, 2, 5), I("netherite_scrap", 2, 1, 2), I("shulker_shell", 2, 1, 2), I("golden_apple", 2, 1, 3), BOOK, BOOK_V], 2, 3),
                       P([chart("lunar")], chance=0.15)])
    LT("spawner_beast", [P(MATS + [I("golden_carrot", 3, 2, 5), I("emerald", 2, 2, 5), I("arrow", 2, 6, 12)], 1, 2)], "minecraft:chest")
    LT("spawner_undead", [P([I("bone", 3, 3, 6), I("iron_ingot", 3, 2, 5), I("emerald", 2, 2, 5), I("experience_bottle", 2, 2, 5), I("tipped_arrow", 1, 4, 8,
                         comps={"minecraft:potion_contents": {"potion": "minecraft:slowness"}})], 1, 2)], "minecraft:chest")
    LT("lunar_wave", [P(lunar_mats + [I("diamond", 2, 1, 3), I("ender_pearl", 3, 2, 4), I("amethyst_shard", 3, 3, 8), I("experience_bottle", 3, 3, 8)], 2, 4)], "minecraft:chest")
    # treasure chests behind the gates
    LT("warren_treasure", [P([I("diamond", 1, 4, 9)]), P([I("gold_block", 1, 2, 5)]), P([BOOK], 2, 2), P([I("enchanted_golden_apple", 1)], chance=0.35), P([chart("keep")])])
    LT("keep_treasure", [P([I("diamond", 1, 5, 10)]), P([I("emerald_block", 1, 2, 4)]), P([BOOK_V], 2, 2), P([I("netherite_ingot", 1)], chance=0.4), P([chart("warren")])])
    LT("lunar_treasure", [P([I("diamond", 1, 6, 12)]), P([I("netherite_scrap", 1, 2, 4)]), P([BOOK], 2, 2), P([I("enchanted_golden_apple", 1)], chance=0.5), P([chart("lunar")])])
    # vaults: one roll per player per vault - a relic + riches
    RELICS = {
        "warren": [gear("netherite_sword", "Fang of the Alpha", "gold", {"minecraft:sharpness": 5, BE + "predator": 2, BE + "bleed": 2, "minecraft:unbreaking": 3, "minecraft:mending": 1},
                        lore=["Torn from the jaw of the Ancient Alpha."]),
                   gear("netherite_chestplate", "Alpha's Mantle", "gold", {"minecraft:protection": 4, BE + "thick_skin": 2, BE + "vigor": 2, "minecraft:unbreaking": 3, "minecraft:mending": 1},
                        extra={"minecraft:trim": {"pattern": "minecraft:wild", "material": "minecraft:gold"}}),
                   gear("netherite_boots", "Stalker's Treads", "gold", {"minecraft:protection": 4, "minecraft:feather_falling": 4, BE + "prowl": 2, "minecraft:unbreaking": 3, "minecraft:mending": 1}),
                   gear("bow", "Hunter's Longbow", "gold", {"minecraft:power": 5, BE + "stinger": 2, "minecraft:infinity": 1, "minecraft:unbreaking": 3})],
        "keep": [gear("netherite_sword", "Kingsbane", "dark_aqua", {"minecraft:smite": 5, "minecraft:looting": 3, "minecraft:fire_aspect": 2, "minecraft:unbreaking": 3, "minecraft:mending": 1},
                      lore=["The Hollow King's own blade."]),
                 gear("netherite_helmet", "Hollow Crown", "dark_aqua", {"minecraft:protection": 4, "minecraft:respiration": 3, "minecraft:aqua_affinity": 1, "minecraft:unbreaking": 3, "minecraft:mending": 1},
                      extra={"minecraft:trim": {"pattern": "minecraft:silence", "material": "minecraft:amethyst"}}),
                 gear("mace", "Grave Warden's Maul", "dark_aqua", {"minecraft:density": 5, "minecraft:wind_burst": 3, "minecraft:unbreaking": 3, "minecraft:mending": 1}),
                 gear("totem_of_undying", "Totem of the Hollow", "dark_aqua", {})],
        "lunar": [gear("elytra", "Moonwing", "light_purple", {"minecraft:unbreaking": 3, "minecraft:mending": 1}, lore=["Woven from the void between stars."]),
                  gear("netherite_pickaxe", "Starforged Pick", "light_purple", {"minecraft:efficiency": 5, "minecraft:fortune": 3, "minecraft:unbreaking": 3, "minecraft:mending": 1}),
                  gear("trident", "Void-Touched Trident", "light_purple", {"minecraft:loyalty": 3, "minecraft:impaling": 5, "minecraft:channeling": 1, "minecraft:mending": 1}),
                  gear("netherite_leggings", "Lunar Aegis", "light_purple", {"minecraft:protection": 4, "minecraft:swift_sneak": 3, BE + "might": 2, "minecraft:unbreaking": 3, "minecraft:mending": 1},
                       extra={"minecraft:trim": {"pattern": "minecraft:spire", "material": "minecraft:amethyst"}})]}
    nxt = {"warren": "keep", "keep": "lunar", "lunar": "warren"}
    for k, rel in RELICS.items():
        LT(f"vault_{k}", [P(rel),
                          P([I("netherite_ingot", 2), I("enchanted_golden_apple", 2), I("diamond", 3, 6, 12), I("emerald_block", 2, 3, 6), I("totem_of_undying", 1), I("heavy_core", 1)], 2, 3),
                          P([BOOK, BOOK_V], 1, 2), P([chart(nxt[k])], chance=0.5)])
    LT("boss_warren", [P(MATS, 4, 6), P([I(BE + "rhino_horn", 1, 2, 3)]), P([I("diamond", 1, 3, 6)])], "minecraft:chest")
    LT("boss_keep", [P([I("wither_skeleton_skull", 1)], chance=0.6), P([I("diamond", 1, 3, 6)]), P([I("experience_bottle", 1, 8, 16)])], "minecraft:chest")
    LT("boss_lunar", [P([I("diamond", 1, 4, 8)]), P(lunar_mats or [I("ender_pearl", 1, 4, 8)], 2, 3)], "minecraft:chest")
    # chart item modifiers (crafted charts become real explorer maps when held in the right world)
    for k in ("warren", "keep", "lunar"):
        jdump(f"moon/item_modifier/dng/chart_{k}.json", chart(k)["modifier"])     # one JSON object (a sequence)
    jdump("moon/item_modifier/dng/chart_done.json", {"type": "minecraft:set_components", "components": {"!minecraft:custom_data": {}}})
    CH_ING = {"warren": ["minecraft:map", "minecraft:compass", BE + "lion_pelt", BE + "venom_gland"],
              "keep": ["minecraft:map", "minecraft:compass", "minecraft:soul_lantern", "minecraft:bone_block"],
              "lunar": ["minecraft:map", "minecraft:compass", "minecraft:ender_eye", "minecraft:amethyst_shard"]}
    CH_NM = {"warren": ("Uncharted Map: Beast Warren", "gold"), "keep": ("Uncharted Map: Hollow Crypt", "dark_aqua"), "lunar": ("Uncharted Map: Lunar Vault", "light_purple")}
    for k, ing in CH_ING.items():
        jdump(f"moon/recipe/dng_chart_{k}.json", {"type": "minecraft:crafting_shapeless", "category": "misc", "ingredients": ing,
              "result": {"id": "minecraft:buried_trial_chambers_map", "count": 1, "components": {
                  "minecraft:item_name": {"text": CH_NM[k][0], "color": CH_NM[k][1]}, "minecraft:custom_data": {"dng_chart": k},
                  "minecraft:lore": [{"text": "Hold it to reveal the way" + (" (on the Moon)" if k == "lunar" else " (in the Overworld)"), "color": "gray", "italic": False}]}}})

    # ------------------------------------------------------------------ functions
    FILES["load"] += """scoreboard objectives add dng.st dummy
scoreboard objectives add dng.id dummy
scoreboard objectives add dng.t dummy
scoreboard objectives add dng.cd dummy
scoreboard objectives add dng.w dummy
scoreboard objectives add dng.ph dummy
scoreboard objectives add dng.mx dummy
scoreboard objectives add dng.y dummy
scoreboard objectives add dng.chcd dummy
bossbar add moon:dng_warren {text:"The Ancient Alpha",color:"gold"}
bossbar set moon:dng_warren color yellow
bossbar set moon:dng_warren style notched_10
bossbar add moon:dng_keep {text:"The Hollow King",color:"dark_aqua"}
bossbar set moon:dng_keep color blue
bossbar set moon:dng_keep style notched_10
"""
    FILES["second"] += """execute as @e[type=minecraft:marker,tag=dng.entry,tag=!dng.open] at @s run function moon:dng/entry_check
execute as @e[type=minecraft:marker,tag=dng.boss] at @s run function moon:dng/boss_check
execute as @e[type=minecraft:marker,tag=dng.wave] at @s run function moon:dng/wave_check
execute as @e[tag=dng.bossmob] at @s run function moon:dng/boss_ai
function moon:dng/bars
scoreboard players remove @a[scores={dng.chcd=1..}] dng.chcd 1
execute as @a[scores={dng.chcd=..0}] if items entity @s weapon.mainhand *[minecraft:custom_data~{dng_chart:"warren"}] run function moon:dng/chart/warren
execute as @a[scores={dng.chcd=..0}] if items entity @s weapon.mainhand *[minecraft:custom_data~{dng_chart:"keep"}] run function moon:dng/chart/keep
execute as @a[scores={dng.chcd=..0}] if items entity @s weapon.mainhand *[minecraft:custom_data~{dng_chart:"lunar"}] run function moon:dng/chart/lunar
scoreboard players add @a dng.chcd 0
"""
    # entry: when a player is within 48 blocks (horizontally, at the surface), dig the shaft and raise the shrine
    fn("dng/entry_check", """
execute positioned over motion_blocking_no_leaves unless entity @a[distance=..40,gamemode=!spectator] run return 0
tag @s add dng.open
execute positioned over motion_blocking_no_leaves run summon minecraft:marker ~ ~ ~ {Tags:["dng.top"]}
execute store result score #top dng.y run data get entity @e[type=minecraft:marker,tag=dng.top,limit=1,sort=nearest] Pos[1]
kill @e[type=minecraft:marker,tag=dng.top]
summon minecraft:marker ~ ~ ~ {Tags:["dng.dig"]}
execute as @e[type=minecraft:marker,tag=dng.dig,limit=1,sort=nearest] at @s run function moon:dng/dig
""")
    fn("dng/dig", """
# one shaft layer per call, bottom to top: lined ring, 3x3 air, ladder on the south wall
execute store result score #y dng.y run data get entity @s Pos[1]
execute if score #y dng.y >= #top dng.y run return run function moon:dng/dig_top
fill ~-2 ~ ~-2 ~2 ~ ~2 minecraft:stone_bricks hollow
fill ~-1 ~ ~-1 ~1 ~ ~1 minecraft:air
setblock ~ ~ ~2 minecraft:stone_bricks
setblock ~ ~ ~1 minecraft:ladder[facing=north]
execute if score #y dng.y matches 0.. if predicate {type:"minecraft:random_chance",chance:0.12} run setblock ~1 ~ ~-1 minecraft:lantern
tp @s ~ ~1 ~
execute at @s run function moon:dng/dig
""")
    fn("dng/dig_top", """
execute if dimension moon:moon run place template moon:dng/lunar_shrine ~-5 ~-1 ~-5
execute unless dimension moon:moon if entity @e[type=minecraft:marker,tag=dng.t.warren,distance=..200] run place template moon:dng/warren_shrine ~-5 ~-1 ~-5
execute unless dimension moon:moon unless entity @e[type=minecraft:marker,tag=dng.t.warren,distance=..200] run place template moon:dng/keep_shrine ~-5 ~-1 ~-5
fill ~-1 ~-1 ~-1 ~1 ~3 ~1 minecraft:air
setblock ~ ~-1 ~1 minecraft:ladder[facing=north]
setblock ~ ~ ~1 minecraft:ladder[facing=north]
playsound minecraft:block.vault.open_shutter block @a[distance=..48] ~ ~ ~ 2 0.6
particle minecraft:large_smoke ~ ~1 ~ 1 1 1 0.05 80
tellraw @a[distance=..48] [{text:"The ground splits open... ",color:"gold",bold:true},{text:"a dungeon entrance has been revealed.",color:"gray"}]
kill @s
""")
    # bosses
    fn("dng/boss_check", """
execute if score @s dng.st matches 2.. run return run function moon:dng/boss_cool
execute if score @s dng.st matches 1 run return run function moon:dng/boss_fight
execute unless entity @a[distance=..13,gamemode=!creative,gamemode=!spectator] run return 0
function moon:dng/boss_start
""")
    fn("dng/boss_start", """
scoreboard players add #next dng.id 1
scoreboard players operation @s dng.id = #next dng.id
scoreboard players set @s dng.st 1
scoreboard players set @s dng.t 0
execute store result score #pl dng.t if entity @a[distance=..48,gamemode=!spectator,gamemode=!creative]
execute if entity @s[tag=dng.t.warren] run function moon:dng/boss/warren_spawn
execute if entity @s[tag=dng.t.keep] run function moon:dng/boss/keep_spawn
execute if entity @s[tag=dng.t.lunar] run function moon:dng/boss/lunar_spawn
scoreboard players operation @e[tag=dng.new,distance=..8] dng.id = @s dng.id
scoreboard players set @e[tag=dng.new,distance=..8] dng.ph 0
tag @e[tag=dng.new,distance=..8] remove dng.new
""")
    fn("dng/boss_fight", """
scoreboard players operation #id dng.id = @s dng.id
scoreboard players set #alive dng.t 0
execute as @e[tag=dng.bossmob] if score @s dng.id = #id dng.id run scoreboard players set #alive dng.t 1
execute if score #alive dng.t matches 0 run return run function moon:dng/boss_end
execute if entity @a[distance=..56,gamemode=!spectator,gamemode=!creative] run scoreboard players set @s dng.t 0
execute unless entity @a[distance=..56,gamemode=!spectator,gamemode=!creative] run scoreboard players add @s dng.t 1
execute if score @s dng.t matches 30.. run function moon:dng/boss_reset
""")
    fn("dng/boss_reset", """
scoreboard players operation #id dng.id = @s dng.id
execute as @e[tag=dng.bossmob] if score @s dng.id = #id dng.id run tp @s ~ -200 ~
execute as @e[tag=dng.bossmob] if score @s dng.id = #id dng.id run kill @s
execute as @e[tag=dng.add] if score @s dng.id = #id dng.id run tp @s ~ -200 ~
execute as @e[tag=dng.add] if score @s dng.id = #id dng.id run kill @s
scoreboard players set @s dng.st 0
""")
    fn("dng/boss_end", """
execute unless entity @a[distance=..56,gamemode=!spectator] run return run function moon:dng/boss_reset
scoreboard players set @s dng.st 2
scoreboard players set @s dng.cd 1800
execute if entity @s[tag=dng.t.warren] as @a[distance=..56,gamemode=!spectator] run give @s """ + key_give("warren") + """
execute if entity @s[tag=dng.t.keep] as @a[distance=..56,gamemode=!spectator] run give @s """ + key_give("keep") + """
execute if entity @s[tag=dng.t.lunar] as @a[distance=..56,gamemode=!spectator] run give @s """ + key_give("lunar") + """
execute if entity @s[tag=dng.t.warren] run loot spawn ~ ~1 ~ loot moon:dng/boss_warren
execute if entity @s[tag=dng.t.keep] run loot spawn ~ ~1 ~ loot moon:dng/boss_keep
execute if entity @s[tag=dng.t.lunar] run loot spawn ~ ~1 ~ loot moon:dng/boss_lunar
scoreboard players operation #id dng.id = @s dng.id
execute as @e[tag=dng.add] if score @s dng.id = #id dng.id run kill @s
fill ~-20 ~-2 ~-20 ~20 ~5 ~20 minecraft:air replace minecraft:iron_bars
title @a[distance=..56] times 10 60 20
title @a[distance=..56] subtitle {text:"The vault gate is open. Each of you holds a key.",color:"gray"}
title @a[distance=..56] title {text:"VICTORY",color:"gold",bold:true}
playsound minecraft:ui.toast.challenge_complete master @a[distance=..56] ~ ~ ~ 1 1
playsound minecraft:block.vault.open_shutter block @a[distance=..56] ~ ~ ~ 2 0.8
""")
    fn("dng/boss_cool", """
scoreboard players remove @s dng.cd 1
execute if score @s dng.cd matches ..0 run scoreboard players set @s dng.st 0
""")
    # --- Ancient Alpha (Beast Warren): giant lion, rages, calls its pride, shock-roars
    fn("dng/boss/warren_spawn", """
summon beastsmp:lion ~ ~ ~ {Tags:["dng.bossmob","dng.t.warren","dng.new"],PersistenceRequired:1b,CustomName:{text:"The Ancient Alpha",color:"gold",bold:true},attributes:[{id:"minecraft:scale",base:1.8d},{id:"minecraft:attack_damage",base:16d},{id:"minecraft:armor",base:12d},{id:"minecraft:knockback_resistance",base:0.9d},{id:"minecraft:follow_range",base:48d},{id:"minecraft:movement_speed",base:0.33d}],active_effects:[{id:"minecraft:glowing",duration:-1,amplifier:0b,show_particles:0b}]}
execute store result storage moon:dng hp int 1 run scoreboard players get #pl dng.t
function moon:dng/boss/hp with storage moon:dng
playsound minecraft:entity.ravager.roar hostile @a[distance=..48] ~ ~ ~ 2 0.6
title @a[distance=..48] times 10 50 15
title @a[distance=..48] title {text:"THE ANCIENT ALPHA",color:"gold",bold:true}
title @a[distance=..48] subtitle {text:"Lord of the Warren",color:"gray"}
""")
    fn("dng/boss/hp", """
# max health: 420 + 160 per extra player
$attribute @e[tag=dng.new,limit=1,sort=nearest] minecraft:max_health base set $(hp)
""")
    fn("dng/boss/keep_spawn", """
summon minecraft:wither_skeleton ~ ~ ~ {Tags:["dng.bossmob","dng.t.keep","dng.new"],PersistenceRequired:1b,CustomName:{text:"The Hollow King",color:"dark_aqua",bold:true},attributes:[{id:"minecraft:scale",base:1.7d},{id:"minecraft:attack_damage",base:14d},{id:"minecraft:armor",base:8d},{id:"minecraft:knockback_resistance",base:0.8d},{id:"minecraft:follow_range",base:48d},{id:"minecraft:movement_speed",base:0.3d}],equipment:{mainhand:{id:"minecraft:netherite_sword",count:1,components:{"minecraft:enchantments":{"minecraft:sharpness":4,"minecraft:fire_aspect":2}}},head:{id:"minecraft:netherite_helmet",count:1},chest:{id:"minecraft:netherite_chestplate",count:1}},drop_chances:{mainhand:0.0f,head:0.0f,chest:0.0f},active_effects:[{id:"minecraft:glowing",duration:-1,amplifier:0b,show_particles:0b},{id:"minecraft:fire_resistance",duration:-1,amplifier:0b,show_particles:0b}]}
execute store result storage moon:dng hp int 1 run scoreboard players get #pl dng.t
function moon:dng/boss/hp with storage moon:dng
playsound minecraft:entity.wither.spawn hostile @a[distance=..48] ~ ~ ~ 1 0.7
title @a[distance=..48] times 10 50 15
title @a[distance=..48] title {text:"THE HOLLOW KING",color:"dark_aqua",bold:true}
title @a[distance=..48] subtitle {text:"He does not stay buried",color:"gray"}
""")
    fn("dng/boss/lunar_spawn", """
summon beastsmp:void_reaver ~ ~1 ~ {Tags:["dng.bossmob","dng.t.lunar","dng.new"],PersistenceRequired:1b}
playsound minecraft:entity.warden.emerge hostile @a[distance=..48] ~ ~ ~ 2 0.6
title @a[distance=..48] times 10 50 15
title @a[distance=..48] title {text:"THE VOID REAVER",color:"light_purple",bold:true}
title @a[distance=..48] subtitle {text:"Keeper of the Lunar Vault",color:"gray"}
""")
    # Max HP: computed per fight from the player count, then filled
    for k, base, per in (("warren", 420, 160), ("keep", 480, 180)):
        FILES[f"dng/boss/{k}_spawn"] = FILES[f"dng/boss/{k}_spawn"].replace(
            "execute store result storage moon:dng hp int 1 run scoreboard players get #pl dng.t",
            f"scoreboard players remove #pl dng.t 1\nexecute if score #pl dng.t matches ..-1 run scoreboard players set #pl dng.t 0\n"
            f"scoreboard players operation #hp dng.t = #pl dng.t\nscoreboard players set #k dng.t {per}\nscoreboard players operation #hp dng.t *= #k dng.t\n"
            f"scoreboard players add #hp dng.t {base}\nexecute store result storage moon:dng hp int 1 run scoreboard players get #hp dng.t") + \
            "\nexecute as @e[tag=dng.new,limit=1,sort=nearest] run function moon:dng/boss/fill\n"
    fn("dng/boss/fill", """
execute store result score @s dng.mx run attribute @s minecraft:max_health get
execute store result entity @s Health float 1 run scoreboard players get @s dng.mx
""")
    fn("dng/boss_ai", """
scoreboard players add @s dng.t 1
execute store result score #h dng.t run data get entity @s Health
scoreboard players operation #f dng.t = #h dng.t
scoreboard players set #c dng.t 100
scoreboard players operation #f dng.t *= #c dng.t
execute if score @s dng.mx matches 1.. run scoreboard players operation #f dng.t /= @s dng.mx
execute if entity @s[tag=dng.t.warren] run function moon:dng/ai/warren
execute if entity @s[tag=dng.t.keep] run function moon:dng/ai/keep
execute if entity @s[tag=dng.t.lunar] run function moon:dng/ai/lunar
""")
    fn("dng/ai/warren", """
# phase changes at 66% and 33%: a shock-roar and the pride answers
execute if score @s dng.ph matches 0 if score #f dng.t matches ..66 run function moon:dng/ai/warren_phase
execute if score @s dng.ph matches 1 if score #f dng.t matches ..33 run function moon:dng/ai/warren_phase
# every 9 s: earth-shaking roar (jump it!)
execute if score @s dng.t matches 9.. run function moon:dng/ai/warren_roar
""")
    fn("dng/ai/warren_phase", """
scoreboard players add @s dng.ph 1
playsound minecraft:entity.ravager.roar hostile @a[distance=..48] ~ ~ ~ 2 0.5
particle minecraft:explosion ~ ~1 ~ 2 0.5 2 0 6
effect give @a[distance=..10,gamemode=!spectator] minecraft:slowness 3 1
execute positioned ~3 ~ ~ run summon beastsmp:lioness ~ ~ ~ {Tags:["dng.add","dng.addn"],PersistenceRequired:1b}
execute positioned ~-3 ~ ~ run summon beastsmp:lioness ~ ~ ~ {Tags:["dng.add","dng.addn"],PersistenceRequired:1b}
execute if score @s dng.ph matches 2 positioned ~ ~ ~3 run summon beastsmp:tiger ~ ~ ~ {Tags:["dng.add","dng.addn"],PersistenceRequired:1b}
execute if score @s dng.ph matches 2 run effect give @s minecraft:speed 999999 1 true
execute if score @s dng.ph matches 2 run effect give @s minecraft:strength 999999 0 true
scoreboard players operation @e[tag=dng.addn,distance=..8] dng.id = @s dng.id
tag @e[tag=dng.addn] remove dng.addn
title @a[distance=..48] actionbar {text:"The Ancient Alpha calls its pride!",color:"gold"}
""")
    fn("dng/ai/warren_roar", """
scoreboard players set @s dng.t 0
particle minecraft:sonic_boom ~ ~1 ~ 0 0 0 0 1
particle minecraft:block{block_state:"minecraft:coarse_dirt"} ~ ~0.2 ~ 4 0.1 4 0 120
playsound minecraft:entity.ravager.roar hostile @a[distance=..32] ~ ~ ~ 1.5 0.8
execute as @a[distance=..9,gamemode=!spectator,gamemode=!creative] if entity @s[nbt={OnGround:1b}] run damage @s 6 minecraft:mob_attack
execute as @a[distance=..9,gamemode=!spectator,gamemode=!creative] if entity @s[nbt={OnGround:1b}] run effect give @s minecraft:slowness 2 2
""")
    fn("dng/ai/keep", """
execute if score @s dng.ph matches 0 if score #f dng.t matches ..66 run function moon:dng/ai/keep_phase
execute if score @s dng.ph matches 1 if score #f dng.t matches ..33 run function moon:dng/ai/keep_phase
# every 7 s: a line of bone fangs erupts toward the nearest player; under 50% he also lashes with withering souls
execute if score @s dng.t matches 7.. run function moon:dng/ai/keep_fangs
execute if score #f dng.t matches ..50 if score @s dng.t matches 4 run function moon:dng/ai/keep_lash
""")
    fn("dng/ai/keep_phase", """
scoreboard players add @s dng.ph 1
playsound minecraft:entity.evoker.prepare_summon hostile @a[distance=..48] ~ ~ ~ 2 0.6
particle minecraft:soul ~ ~1.5 ~ 2 1 2 0.05 80
summon minecraft:vex ~1 ~2 ~ {Tags:["dng.add","dng.addn"],PersistenceRequired:1b}
summon minecraft:vex ~-1 ~2 ~ {Tags:["dng.add","dng.addn"],PersistenceRequired:1b}
execute if score @s dng.ph matches 1 run summon minecraft:stray ~3 ~ ~ {Tags:["dng.add","dng.addn"],PersistenceRequired:1b}
execute if score @s dng.ph matches 1 run summon minecraft:stray ~-3 ~ ~ {Tags:["dng.add","dng.addn"],PersistenceRequired:1b}
execute if score @s dng.ph matches 2 run summon minecraft:zombie ~3 ~ ~ {Tags:["dng.add","dng.addn"],PersistenceRequired:1b,equipment:{head:{id:"minecraft:iron_helmet",count:1},chest:{id:"minecraft:iron_chestplate",count:1},mainhand:{id:"minecraft:iron_sword",count:1}}}
execute if score @s dng.ph matches 2 run summon minecraft:zombie ~-3 ~ ~ {Tags:["dng.add","dng.addn"],PersistenceRequired:1b,equipment:{head:{id:"minecraft:iron_helmet",count:1},chest:{id:"minecraft:iron_chestplate",count:1},mainhand:{id:"minecraft:iron_sword",count:1}}}
execute if score @s dng.ph matches 2 run effect give @s minecraft:speed 999999 0 true
scoreboard players operation @e[tag=dng.addn,distance=..8] dng.id = @s dng.id
tag @e[tag=dng.addn] remove dng.addn
title @a[distance=..48] actionbar {text:"The Hollow King raises the dead!",color:"dark_aqua"}
""")
    fn("dng/ai/keep_fangs", """
scoreboard players set @s dng.t 0
execute facing entity @p[distance=..24,gamemode=!spectator,gamemode=!creative] feet rotated ~ 0 run function moon:dng/ai/fang_line
playsound minecraft:entity.evoker.cast_spell hostile @a[distance=..32] ~ ~ ~ 1.5 0.7
""")
    fn("dng/ai/fang_line", "\n".join(f"summon minecraft:evoker_fangs ^ ^ ^{d} {{Warmup:{d * 2}}}" for d in range(2, 16, 2)) + "\n" +
       "\n".join(f"summon minecraft:evoker_fangs ^1.2 ^ ^{d} {{Warmup:{d * 2 + 1}}}\nsummon minecraft:evoker_fangs ^-1.2 ^ ^{d} {{Warmup:{d * 2 + 1}}}" for d in range(6, 16, 4)))
    fn("dng/ai/keep_lash", """
particle minecraft:sculk_soul ~ ~1.5 ~ 4 1 4 0.02 60
playsound minecraft:particle.soul_escape hostile @a[distance=..20] ~ ~ ~ 2 0.6
effect give @a[distance=..12,gamemode=!spectator,gamemode=!creative] minecraft:wither 3 1
effect give @a[distance=..12,gamemode=!spectator,gamemode=!creative] minecraft:darkness 3 0
""")
    fn("dng/ai/lunar", """
execute if score @s dng.ph matches 0 if score #f dng.t matches ..50 run function moon:dng/ai/lunar_phase
""")
    fn("dng/ai/lunar_phase", """
scoreboard players set @s dng.ph 1
execute positioned ~4 ~ ~ run function moon:mob/stalker/spawn
execute positioned ~-4 ~ ~ run function moon:mob/stalker/spawn
execute positioned ~ ~ ~4 run function moon:mob/brute/spawn
title @a[distance=..48] actionbar {text:"The Reaver tears open the void - its spawn pour out!",color:"light_purple"}
""")
    FILES["dng/boss/lunar_spawn"] += "execute as @e[tag=dng.new,limit=1,sort=nearest] store result score @s dng.mx run attribute @s minecraft:max_health get\n"
    fn("dng/bars", """
bossbar set moon:dng_warren players
bossbar set moon:dng_keep players
execute as @e[tag=dng.bossmob,tag=dng.t.warren,limit=1] at @s run function moon:dng/bar_w
execute as @e[tag=dng.bossmob,tag=dng.t.keep,limit=1] at @s run function moon:dng/bar_k
""")
    fn("dng/bar_w", """
execute store result bossbar moon:dng_warren max run scoreboard players get @s dng.mx
execute store result bossbar moon:dng_warren value run data get entity @s Health
bossbar set moon:dng_warren players @a[distance=..56]
""")
    fn("dng/bar_k", """
execute store result bossbar moon:dng_keep max run scoreboard players get @s dng.mx
execute store result bossbar moon:dng_keep value run data get entity @s Health
bossbar set moon:dng_keep players @a[distance=..56]
""")
    # Moon wave rooms: three waves of moon creatures, then a reward burst; rearm after 30 minutes
    fn("dng/wave_check", """
execute if score @s dng.st matches 2.. run return run function moon:dng/boss_cool
execute if score @s dng.st matches 1 run return run function moon:dng/wave_run
execute unless entity @a[distance=..10,gamemode=!creative,gamemode=!spectator] run return 0
scoreboard players set @s dng.st 1
scoreboard players set @s dng.w 0
scoreboard players set @s dng.t 0
function moon:dng/wave_next
""")
    fn("dng/wave_next", """
scoreboard players add @s dng.w 1
execute if entity @s[tag=dng.g.hive] run function moon:mob/area_spawn/hive
execute if entity @s[tag=dng.g.mine] run function moon:mob/area_spawn/mine
execute if entity @s[tag=dng.g.brood] run function moon:mob/area_spawn/hive_throne
execute if score @s dng.w matches 2.. positioned ~3 ~ ~3 run function moon:mob/stalker/spawn
execute if score @s dng.w matches 3 positioned ~-3 ~ ~-3 run function moon:mob/brute/spawn
title @a[distance=..20] actionbar [{text:"Wave ",color:"light_purple"},{score:{name:"@s",objective:"dng.w"},color:"white"},{text:" / 3",color:"light_purple"}]
playsound minecraft:block.trial_spawner.spawn_mob hostile @a[distance=..24] ~ ~ ~ 1 0.7
""")
    fn("dng/wave_run", """
execute unless entity @a[distance=..32,gamemode=!spectator,gamemode=!creative] run return run scoreboard players set @s dng.st 0
execute if entity @e[tag=moon.mob,type=!minecraft:block_display,type=!minecraft:item_display,type=!minecraft:marker,type=!minecraft:interaction,distance=..22] run return 0
scoreboard players add @s dng.t 1
execute if score @s dng.t matches ..2 run return 0
scoreboard players set @s dng.t 0
execute if score @s dng.w matches ..2 run return run function moon:dng/wave_next
scoreboard players set @s dng.st 2
scoreboard players set @s dng.cd 1800
loot spawn ~ ~1 ~ loot moon:dng/lunar_wave
particle minecraft:end_rod ~ ~1.5 ~ 1 1 1 0.1 80
playsound minecraft:block.trial_spawner.eject_item block @a[distance=..24] ~ ~ ~ 1 1
title @a[distance=..24] actionbar {text:"Chamber cleared - the vault rewards you",color:"gold"}
""")
    # charts
    for k, dim, wrong in (("warren", "minecraft:overworld", "in the Overworld"), ("keep", "minecraft:overworld", "in the Overworld"), ("lunar", "moon:moon", "on the Moon")):
        fn(f"dng/chart/{k}", f"""
scoreboard players set @s dng.chcd 20
execute unless dimension {dim} run return run title @s actionbar {{text:"This chart only reveals its secret {wrong}",color:"gray"}}
item modify entity @s weapon.mainhand moon:dng/chart_{k}
execute unless items entity @s weapon.mainhand *[minecraft:map_id] run return run title @s actionbar {{text:"No dungeon within reach of this chart - travel further and try again",color:"gray"}}
item modify entity @s weapon.mainhand moon:dng/chart_done
playsound minecraft:ui.cartography_table.take_result player @s ~ ~ ~ 1 1
title @s actionbar {{text:"The chart reveals the way... follow the red X",color:"gold"}}
""")
    # QA helpers (MoonTester): stamp the templates in a test area and report
    fn("test/dng_place", """
data modify storage moon:dbg dng set value {}
execute in minecraft:overworld run forceload add 6000 6000 6100 6100
execute in minecraft:overworld store success storage moon:dbg dng.warren byte 1 run place template moon:dng/warren 6000 -40 6000
execute in minecraft:overworld store success storage moon:dbg dng.crypt byte 1 run place template moon:dng/crypt 6080 -40 6000
execute in minecraft:overworld store result storage moon:dbg dng.markers int 1 if entity @e[type=minecraft:marker,tag=dng.m,x=6000,y=-40,z=6000,distance=..200]
execute in minecraft:overworld store result storage moon:dbg dng.spawners int 1 run clone 6000 -40 6000 6076 -10 6092 6000 -40 6000 filtered minecraft:trial_spawner force
execute in minecraft:overworld store success storage moon:dbg dng.locate_w byte 1 run locate structure wild:beast_warren
execute in minecraft:overworld store success storage moon:dbg dng.locate_c byte 1 run locate structure wild:hollow_crypt
execute in moon:moon store success storage moon:dbg dng.locate_l byte 1 run locate structure moon:lunar_vault
""")

_stage_dungeons()

def _stage_dungeons_qa():
    Q = "@a[name=MoonTester,limit=1]"
    fn("test/dng_qa1", f"""
data modify storage moon:dbg dng set value {{}}
execute in minecraft:overworld run forceload add 6000 6000 6080 6120
execute in minecraft:overworld store success storage moon:dbg dng.placed_w byte 1 run place template moon:dng/warren 6000 -40 6000
execute in minecraft:overworld store result storage moon:dbg dng.markers_w int 1 if entity @e[type=minecraft:marker,tag=dng.m,x=6038,y=-30,z=6040,distance=..120]
execute in minecraft:overworld store result storage moon:dbg dng.spawner_hub byte 1 if block 6038 -34 6046 minecraft:trial_spawner
execute in minecraft:overworld store result storage moon:dbg dng.vault byte 1 if block 6035 -35 6107 minecraft:vault
execute in minecraft:overworld store result storage moon:dbg dng.gate_before byte 1 if block 6038 -34 6096 minecraft:iron_bars
execute in minecraft:overworld positioned 6038 0 6007 positioned over motion_blocking_no_leaves run tp {Q} ~ ~ ~
effect give {Q} minecraft:resistance 120 4 true
effect give {Q} minecraft:regeneration 120 4 true
schedule function moon:test/dng_qa2 4s
""")
    fn("test/dng_qa2", f"""
execute in minecraft:overworld store result storage moon:dbg dng.entry_opened int 1 if entity @e[type=minecraft:marker,tag=dng.entry,tag=dng.open,x=6038,y=-16,z=6007,distance=..3]
execute in minecraft:overworld store result storage moon:dbg dng.ladder byte 1 if block 6038 -8 6008 minecraft:ladder
execute in minecraft:overworld store result storage moon:dbg dng.shaft_air byte 1 if block 6038 -8 6007 minecraft:air
execute in minecraft:overworld run tp {Q} 6038 -34 6074
schedule function moon:test/dng_qa3 3s
""")
    fn("test/dng_qa3", f"""
execute in minecraft:overworld store result storage moon:dbg dng.boss_spawned int 1 if entity @e[tag=dng.bossmob,tag=dng.t.warren]
execute in minecraft:overworld as @e[tag=dng.bossmob,tag=dng.t.warren,limit=1] store result storage moon:dbg dng.boss_hp int 1 run data get entity @s Health
execute in minecraft:overworld as @e[tag=dng.bossmob,tag=dng.t.warren,limit=1] store result storage moon:dbg dng.boss_max int 1 run scoreboard players get @s dng.mx
execute in minecraft:overworld run kill @e[tag=dng.bossmob,tag=dng.t.warren]
item replace entity {Q} weapon.mainhand with minecraft:buried_trial_chambers_map[minecraft:custom_data={{dng_chart:"warren"}}]
schedule function moon:test/dng_qa4 4s
""")
    fn("test/dng_qa4", f"""
execute store result storage moon:dbg dng.keys int 1 run clear {Q} minecraft:trial_key 0
execute in minecraft:overworld store result storage moon:dbg dng.gate_after byte 1 if block 6038 -34 6096 minecraft:iron_bars
execute store result storage moon:dbg dng.chart_map byte 1 if items entity {Q} weapon.mainhand *[minecraft:map_id]
data modify storage moon:dbg dng.chart_item set from entity {Q} SelectedItem
execute in minecraft:overworld as @e[type=minecraft:marker,tag=dng.boss,x=6038,y=-34,z=6080,distance=..3] store result storage moon:dbg dng.boss_state int 1 run scoreboard players get @s dng.st
execute store result storage moon:dbg dng.locate_w byte 1 in minecraft:overworld run locate structure wild:beast_warren
execute store result storage moon:dbg dng.locate_c byte 1 in minecraft:overworld run locate structure wild:hollow_crypt
execute store result storage moon:dbg dng.locate_l byte 1 in moon:moon run locate structure moon:lunar_vault
execute in minecraft:overworld run kill @e[type=minecraft:marker,tag=dng.m,x=6038,y=-30,z=6040,distance=..150]
execute in minecraft:overworld run kill @e[tag=dng.add]
clear {Q}
execute in minecraft:overworld run forceload remove 6000 6000 6080 6120
data modify storage moon:dbg dng.done set value 1b
""")
_stage_dungeons_qa()

def _stage_dungeons_dbg():
    Q = "@a[name=MoonTester,limit=1]"
    fn("test/dng_dbg1", f"""
data modify storage moon:dbg dd set value {{}}
execute in minecraft:overworld run forceload add 6000 6000 6080 6120
execute in minecraft:overworld run place template moon:dng/warren 6000 -40 6000
execute in minecraft:overworld positioned 6038 0 6007 positioned over motion_blocking_no_leaves run tp {Q} ~ ~ ~
effect give {Q} minecraft:resistance 120 4 true
execute in minecraft:overworld positioned 6038 0 6007 positioned over motion_blocking_no_leaves run summon minecraft:marker ~ ~ ~ {{Tags:["dng.probe"]}}
execute in minecraft:overworld run data modify storage moon:dbg dd.probe set from entity @e[type=minecraft:marker,tag=dng.probe,limit=1] Pos
execute in minecraft:overworld run kill @e[type=minecraft:marker,tag=dng.probe]
data modify storage moon:dbg dd.bot set from entity {Q} Pos
execute in minecraft:overworld as @e[type=minecraft:marker,tag=dng.entry,x=6038,y=-16,z=6007,distance=..3] at @s store result storage moon:dbg dd.near40 int 1 positioned over motion_blocking_no_leaves if entity @a[distance=..40,gamemode=!spectator]
execute in minecraft:overworld store result storage moon:dbg dd.entry_markers int 1 if entity @e[type=minecraft:marker,tag=dng.entry,x=6038,y=-16,z=6007,distance=..3]
item replace entity {Q} weapon.mainhand with minecraft:buried_trial_chambers_map[minecraft:custom_data={{dng_chart:"warren"}}]
execute in minecraft:overworld positioned as {Q} store success storage moon:dbg dd.modify byte 1 run item modify entity {Q} weapon.mainhand moon:dng/chart_warren
data modify storage moon:dbg dd.item set from entity {Q} SelectedItem
schedule function moon:test/dng_dbg2 3s
""")
    fn("test/dng_dbg2", f"""
execute in minecraft:overworld store result storage moon:dbg dd.opened int 1 if entity @e[type=minecraft:marker,tag=dng.entry,tag=dng.open,x=6038,y=-16,z=6007,distance=..3]
execute in minecraft:overworld run tp {Q} 6038 -34 6074
schedule function moon:test/dng_dbg3 3s
""")
    fn("test/dng_dbg3", f"""
execute in minecraft:overworld as @e[type=minecraft:marker,tag=dng.boss,x=6038,y=-34,z=6080,distance=..3] run data modify storage moon:dbg dd.m1 set value {{}}
execute in minecraft:overworld as @e[type=minecraft:marker,tag=dng.boss,x=6038,y=-34,z=6080,distance=..3] store result storage moon:dbg dd.m1.st int 1 run scoreboard players get @s dng.st
execute in minecraft:overworld as @e[type=minecraft:marker,tag=dng.boss,x=6038,y=-34,z=6080,distance=..3] store result storage moon:dbg dd.m1.id int 1 run scoreboard players get @s dng.id
execute in minecraft:overworld as @e[tag=dng.bossmob,limit=1] store result storage moon:dbg dd.m1.bid int 1 run scoreboard players get @s dng.id
execute in minecraft:overworld as @e[type=minecraft:marker,tag=dng.boss,x=6038,y=-34,z=6080,distance=..3] at @s store result storage moon:dbg dd.m1.pl int 1 if entity @a[distance=..56,gamemode=!spectator]
data modify storage moon:dbg dd.bot3 set from entity {Q} Pos
execute store result storage moon:dbg dd.bothp float 1 run data get entity {Q} Health
execute in minecraft:overworld run kill @e[tag=dng.bossmob]
schedule function moon:test/dng_dbg4 3s
""")
    fn("test/dng_dbg4", f"""
execute in minecraft:overworld as @e[type=minecraft:marker,tag=dng.boss,x=6038,y=-34,z=6080,distance=..3] store result storage moon:dbg dd.st_after int 1 run scoreboard players get @s dng.st
execute store result storage moon:dbg dd.keys int 1 run clear {Q} minecraft:trial_key 0
execute in minecraft:overworld store result storage moon:dbg dd.gate int 1 if block 6038 -34 6096 minecraft:iron_bars
execute in minecraft:overworld store result storage moon:dbg dd.ladder int 1 if block 6038 -8 6008 minecraft:ladder
execute in minecraft:overworld store result storage moon:dbg dd.shaft int 1 if block 6038 -8 6007 minecraft:air
execute in minecraft:overworld store result storage moon:dbg dd.shrine int 1 if block 6034 63 6003 minecraft:mud_bricks
execute in minecraft:overworld run kill @e[type=minecraft:marker,tag=dng.m,x=6038,y=-30,z=6040,distance=..150]
execute in minecraft:overworld run kill @e[tag=dng.add]
clear {Q}
execute in minecraft:overworld run forceload remove 6000 6000 6080 6120
""")
_stage_dungeons_dbg()
fn("test/dng_ladder", "data modify storage moon:dbg dl set value {}\nexecute in minecraft:overworld run forceload add 6030 6000 6046 6016\n" + "\n".join(
    f"execute in minecraft:overworld store result storage moon:dbg dl.y{y if y >= 0 else 'm' + str(-y)} int 1 if block 6038 {y} 6008 minecraft:ladder" for y in (-15, -12, -8, 0, 20, 50, 62)) +
    "\nexecute in minecraft:overworld store result storage moon:dbg dl.support int 1 if block 6038 -8 6009 minecraft:stone_bricks"
    "\nexecute in minecraft:overworld run data modify storage moon:dbg dl.b set value 0"
    "\nexecute in minecraft:overworld store result storage moon:dbg dl.room int 1 if block 6038 -18 6008 minecraft:ladder")

fn("test/dng_lunar1", """
data modify storage moon:dbg dl2 set value {}
execute in moon:moon run forceload add 6000 6000 6070 6116
execute in moon:moon store success storage moon:dbg dl2.placed byte 1 run place template moon:dng/lunar 6000 0 6000
execute in moon:moon run tp @a[name=MoonTester,limit=1] 6035 7 6042
effect give @a[name=MoonTester,limit=1] minecraft:resistance 60 4 true
effect give @a[name=MoonTester,limit=1] minecraft:water_breathing 60 0 true
schedule function moon:test/dng_lunar2 3s
""")
fn("test/dng_lunar2", """
execute in moon:moon store result storage moon:dbg dl2.wave_mobs int 1 if entity @e[tag=moon.mob,type=!minecraft:block_display,type=!minecraft:item_display,type=!minecraft:marker,x=6035,y=7,z=6046,distance=..24]
execute in moon:moon as @e[type=minecraft:marker,tag=dng.wave,x=6035,y=7,z=6046,distance=..3] store result storage moon:dbg dl2.wave_state int 1 run scoreboard players get @s dng.st
execute in moon:moon run tp @a[name=MoonTester,limit=1] 6035 6 6076
schedule function moon:test/dng_lunar3 3s
""")
fn("test/dng_lunar3", """
execute in moon:moon store result storage moon:dbg dl2.reaver int 1 if entity @e[type=beastsmp:void_reaver,tag=dng.bossmob]
execute in moon:moon run kill @e[tag=dng.bossmob]
execute in moon:moon run kill @e[tag=moon.mob,x=6035,y=7,z=6046,distance=..40]
schedule function moon:test/dng_lunar4 3s
""")
fn("test/dng_lunar4", """
execute store result storage moon:dbg dl2.keys int 1 run clear @a[name=MoonTester,limit=1] minecraft:trial_key 0
execute in moon:moon store result storage moon:dbg dl2.gate int 1 if block 6035 6 6098 minecraft:iron_bars
execute in moon:moon run kill @e[type=minecraft:marker,tag=dng.m,x=6035,y=10,z=6040,distance=..150]
clear @a[name=MoonTester,limit=1]
execute in moon:moon run forceload remove 6000 6000 6070 6116
""")
