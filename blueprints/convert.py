#!/usr/bin/env python3
"""Blueprints: turn .litematic / .schem / .nbt designs into a Minecraft 26.3 datapack (namespace bp).

In game (vanilla clients, no mods):  /trigger build
  - pick a design, "Place here" -> glowing ghost blocks appear in front of you
  - move / rotate / layer modes (all, one layer, up to a layer)
  - ghosts vanish when the right block is placed, turn red when a wrong block is there
  - material list, progress in the action bar
Projection only: the server never places or removes blocks.

usage: convert.py <designs_dir> <out_datapack_dir> [--report report.txt]
Pure python 3 standard library (runs on the server too)."""
import gzip, io, json, math, os, re, struct, sys, zlib

HERE = os.path.dirname(os.path.abspath(__file__))
MC = json.load(open(os.path.join(HERE, "mcdata_26.3.json")))
ITEMS = set(MC["items"])
BLOCKS = MC["blocks"]
MAX_BLOCKS, MAX_DIM, MAX_BOX = 12000, 128, 4
SKIP = {"air", "cave_air", "void_air", "structure_void", "moving_piston", "piston_head", "bubble_column", "fire", "soul_fire", "light"}
NOT_FULL = re.compile(r"stairs|slab|fence|wall|pane|door|trapdoor|button|lever|torch|sign|rail|carpet|bed|chest|lantern|chain|bars|"
                      r"flower|sapling|plate|banner|head|skull|candle|pot|rod|vine|leaves|glass|ladder|scaffolding|snow|layer|cake|"
                      r"anvil|bell|campfire|grindstone|lectern|hopper|cauldron|composter|stonecutter|enchanting|brewing|daylight|"
                      r"farmland|path|dripleaf|amethyst_bud|cluster|coral|kelp|grass$|fern|bush|roots|fungus|mushroom$|azalea|"
                      r"tripwire|redstone|repeater|comparator|frame|piston|water|lava|cobweb|spawner|conduit|beacon|honey|slime|"
                      r"pointed|sculk_sensor|shrieker|vein|lichen|spore|petals|hanging|mangrove_propagule|pickle|egg|frogspawn|"
                      r"cactus|bamboo|sugar_cane|crop|wheat|carrots|potatoes|beetroots|stem|cocoa|berry|nether_wart|torchflower|pitcher")
ITEM_OF = {"wall_torch": "torch", "soul_wall_torch": "soul_torch", "redstone_wall_torch": "redstone_torch", "redstone_wire": "redstone",
           "tripwire": "string", "carrots": "carrot", "potatoes": "potato", "beetroots": "beetroot_seeds", "wheat": "wheat_seeds",
           "cocoa": "cocoa_beans", "sweet_berry_bush": "sweet_berries", "water_cauldron": "cauldron", "lava_cauldron": "cauldron",
           "powder_snow_cauldron": "cauldron", "melon_stem": "melon_seeds", "pumpkin_stem": "pumpkin_seeds", "attached_melon_stem": "melon_seeds",
           "attached_pumpkin_stem": "pumpkin_seeds", "big_dripleaf_stem": "big_dripleaf", "cave_vines": "glow_berries",
           "cave_vines_plant": "glow_berries", "kelp_plant": "kelp", "twisting_vines_plant": "twisting_vines",
           "weeping_vines_plant": "weeping_vines", "tall_seagrass": "seagrass", "torchflower_crop": "torchflower_seeds",
           "pitcher_crop": "pitcher_pod", "frosted_ice": "ice", "bamboo_sapling": "bamboo"}


# ---------------------------------------------------------------- NBT
def read_nbt(raw):
    try: raw = gzip.decompress(raw)
    except OSError:
        try: raw = zlib.decompress(raw)
        except zlib.error: pass
    f = io.BytesIO(raw)
    def rd(fmt): return struct.unpack(">" + fmt, f.read(struct.calcsize(">" + fmt)))[0]
    def rs(): n = rd("H"); return f.read(n).decode("utf-8", "replace")
    def payload(t):
        if t == 1: return rd("b")
        if t == 2: return rd("h")
        if t == 3: return rd("i")
        if t == 4: return rd("q")
        if t == 5: return rd("f")
        if t == 6: return rd("d")
        if t == 7: n = rd("i"); return f.read(n)
        if t == 8: return rs()
        if t == 9:
            et = rd("b"); n = rd("i"); return [payload(et) for _ in range(n)]
        if t == 10:
            d = {}
            while True:
                tt = rd("b")
                if tt == 0: return d
                k = rs(); d[k] = payload(tt)
        if t == 11: n = rd("i"); return list(struct.unpack(f">{n}i", f.read(4 * n)))
        if t == 12: n = rd("i"); return list(struct.unpack(f">{n}q", f.read(8 * n)))
        raise ValueError(f"bad NBT tag {t}")
    t = rd("b"); rs(); return payload(t)


def state_str(name, props):
    name = name if ":" in name else "minecraft:" + name
    return name + ("[" + ",".join(f"{k}={v}" for k, v in sorted(props.items())) + "]" if props else "")


def parse_state(s):
    m = re.match(r"([a-z0-9_:.\-/]+)(?:\[(.*)\])?$", s.strip())
    name = m.group(1); name = name if ":" in name else "minecraft:" + name
    props = dict(kv.split("=", 1) for kv in m.group(2).split(",")) if m.group(2) else {}
    return name, props


# ---------------------------------------------------------------- formats -> {(x,y,z): (name, props)}
def load_litematic(root):
    out = {}
    regs = root["Regions"]
    mins = []
    for r in regs.values():
        p, s = r["Position"], r["Size"]
        mins.append([p[a] + (s[a] + 1 if s[a] < 0 else 0) for a in "xyz"])
    gmin = [min(m[i] for m in mins) for i in range(3)]
    for r, mn in zip(regs.values(), mins):
        sx, sy, sz = (abs(r["Size"][a]) for a in "xyz")
        pal = [(e["Name"], {k: str(v) for k, v in e.get("Properties", {}).items()}) for e in r["BlockStatePalette"]]
        bits = max(2, (len(pal) - 1).bit_length()); mask = (1 << bits) - 1
        arr = [v & 0xFFFFFFFFFFFFFFFF for v in r["BlockStates"]]
        for i in range(sx * sy * sz):
            so = i * bits; si = so >> 6; ei = ((i + 1) * bits - 1) >> 6; sb = so & 63
            v = (arr[si] >> sb) & mask if si == ei else ((arr[si] >> sb) | (arr[ei] << (64 - sb))) & mask
            x = i % sx; z = (i // sx) % sz; y = i // (sx * sz)
            out[(x + mn[0] - gmin[0], y + mn[1] - gmin[1], z + mn[2] - gmin[2])] = pal[v]
    return out


def varints(b):
    vals, i = [], 0
    while i < len(b):
        v = s = 0
        while True:
            c = b[i]; i += 1; v |= (c & 0x7F) << s; s += 7
            if not c & 0x80: break
        vals.append(v)
    return vals


def load_schem(root):
    if "Schematic" in root and isinstance(root["Schematic"], dict): root = root["Schematic"]
    W, H, L = root["Width"] & 0xFFFF, root["Height"] & 0xFFFF, root["Length"] & 0xFFFF
    if "Blocks" in root: pal, data = root["Blocks"]["Palette"], root["Blocks"]["Data"]      # Sponge v3
    else: pal, data = root["Palette"], root["BlockData"]                                     # Sponge v2
    inv = {v: parse_state(k) for k, v in pal.items()}
    out = {}
    for i, v in enumerate(varints(data)):
        x = i % W; z = (i // W) % L; y = i // (W * L)
        out[(x, y, z)] = inv[v]
    return out


def load_structure(root):
    pal = root["palette"] if "palette" in root else root["palettes"][0]
    pal = [(e.get("Name") or e.get("id"), {k: str(v) for k, v in (e.get("Properties") or e.get("properties") or {}).items()}) for e in pal]
    return {tuple(b["pos"]): pal[b["state"]] for b in root["blocks"]}


# ---------------------------------------------------------------- rotation
DIRS = ["north", "east", "south", "west"]
def rot_word(w, k): return DIRS[(DIRS.index(w) + k) % 4] if w in DIRS else w
def rot_props(name, props, k):
    if not k: return dict(props)
    out = {}
    for key, v in props.items():
        if key in DIRS: out[rot_word(key, k)] = v                       # fence/wall/vine connections
        elif key == "facing": out[key] = rot_word(v, k)
        elif key == "axis" and v in ("x", "z") and k % 2: out[key] = "z" if v == "x" else "x"
        elif key == "rotation": out[key] = str((int(v) + 4 * k) % 16)
        elif key == "shape" and "rail" in name:
            if v.startswith("ascending_"): out[key] = "ascending_" + rot_word(v[10:], k)
            elif v in ("north_south", "east_west"): out[key] = v if k % 2 == 0 else ("east_west" if v == "north_south" else "north_south")
            else:
                a, b = v.split("_"); a, b = rot_word(a, k), rot_word(b, k)
                out[key] = f"{a}_{b}" if (a in ("north", "south")) else f"{b}_{a}"
        else: out[key] = v
    return out
def rot_xz(x, z, k):
    for _ in range(k): x, z = -z, x
    return x, z


# ---------------------------------------------------------------- one design
class Design:
    def __init__(self, path, part=None):
        """part = (index, count, y_from, y_to): one horizontal band of an oversized design. Every band keeps the
        WHOLE design's anchor corner and size, so all parts are placed at the same spot with the same rotation."""
        self.path = path; self.file = os.path.basename(path)
        self.name = re.sub(r"[_\-]+", " ", os.path.splitext(self.file)[0]).strip()[:32] or "design"
        self.id = zlib.crc32(self.file.encode()) % 900000 + 1000
        root = read_nbt(open(path, "rb").read())
        ext = self.file.lower().rsplit(".", 1)[-1]
        blocks = {"litematic": load_litematic, "schem": load_schem, "schematic": load_schem, "nbt": load_structure}[ext](root)
        self.blocks = {}
        for p, (n, pr) in blocks.items():
            short = n.split(":", 1)[1] if n.startswith("minecraft:") else None
            if short is None or short in SKIP or short not in BLOCKS: continue
            pr = {k: v for k, v in pr.items() if k in BLOCKS[short]}
            self.blocks[p] = (short, pr)
        if not self.blocks: raise ValueError("no placeable vanilla blocks")
        xs, ys, zs = zip(*self.blocks)
        mn = (min(xs), min(ys), min(zs))
        self.blocks = {(x - mn[0], y - mn[1], z - mn[2]): v for (x, y, z), v in self.blocks.items()}
        self.W, self.H, self.L = max(xs) - mn[0] + 1, max(ys) - mn[1] + 1, max(zs) - mn[2] + 1
        self.all_blocks = len(self.blocks)
        if part is not None:
            i, n, y0, y1 = part
            self.blocks = {p: v for p, v in self.blocks.items() if y0 <= p[1] <= y1}
            self.name = (self.name[:20] + f" part {i}of{n}")[:32]
            self.id = zlib.crc32(f"{self.file}#{i}".encode()) % 900000 + 1000
        if len(self.blocks) > MAX_BLOCKS: raise ValueError(f"too big: {len(self.blocks)} blocks (max {MAX_BLOCKS})")
        if max(self.W, self.H, self.L) > MAX_DIM: raise ValueError(f"too big: {self.W}x{self.H}x{self.L} (max {MAX_DIM} per side)")

    def item_of(self, short, props):
        if props.get("half") == "upper" or props.get("part") == "head": return None   # second half of doors/beds/tall plants
        if short.startswith("potted_"): return "flower_pot"
        it = ITEM_OF.get(short, short)
        if "wall_" in it and it not in ITEMS: it = it.replace("wall_", "")
        return it if it in ITEMS else None

    def boxes(self):
        """greedy rectangles (max MAX_BOX x MAX_BOX) of identical full-cube states inside each layer"""
        done, out = set(), []
        for (x, y, z) in sorted(self.blocks, key=lambda p: (p[1], p[2], p[0])):
            if (x, y, z) in done: continue
            short, pr = self.blocks[(x, y, z)]
            st = state_str(short, pr)
            full = not NOT_FULL.search(short) and set(pr) <= {"axis"}
            w = d = 1
            if full:
                while w < MAX_BOX and (x + w, y, z) not in done and (x + w, y, z) in self.blocks and state_str(*self.blocks[(x + w, y, z)]) == st: w += 1
                while d < MAX_BOX and all((x + i, y, z + d) not in done and (x + i, y, z + d) in self.blocks and
                                          state_str(*self.blocks[(x + i, y, z + d)]) == st for i in range(w)): d += 1
            cells = [(x + i, y, z + j) for i in range(w) for j in range(d)]
            done.update(cells)
            out.append(dict(x=x, y=y, z=z, w=w, d=d, short=short, props=pr, cells=cells))
        return out


# ---------------------------------------------------------------- datapack
def snbt_str(s): return json.dumps(s)
def block_state_snbt(short, pr):
    # 26.x display block_state: "minecraft:x" or {id:"minecraft:x",properties:{k:"v"}} (the old Name/Properties map is rejected)
    if not pr: return '"minecraft:%s"' % short
    return '{id:"minecraft:%s",properties:{%s}}' % (short, ",".join(f'{k}:"{v}"' for k, v in sorted(pr.items())))


def world_off(d, x, y, z, k):
    """design cell -> offset from the anchor, for rotation k (0 = the design's +z faces where the player looked)"""
    lx, lz = x - d.W // 2, z + 2
    wx, wz = rot_xz(lx, lz, k)
    return wx, y, wz


def split_design(path, budget=MAX_BLOCKS - 500):
    """oversized design -> horizontal bands of whole layers, each under the projection limit"""
    global MAX_BLOCKS
    keep, MAX_BLOCKS = MAX_BLOCKS, 10 ** 9
    try: whole = Design(path)
    finally: MAX_BLOCKS = keep
    per = {}
    for (x, y, z) in whole.blocks: per[y] = per.get(y, 0) + 1
    bands, cur, y0 = [], 0, 0
    for y in range(whole.H):
        c = per.get(y, 0)
        if c > budget: raise ValueError(f"layer {y} alone has {c} blocks (max {budget})")
        if cur + c > budget: bands.append((y0, y - 1)); y0, cur = y, 0
        cur += c
    bands.append((y0, whole.H - 1))
    return [Design(path, (i + 1, len(bands), a, b)) for i, (a, b) in enumerate(bands)]


def build(designs_dir, out, report):
    designs, errors = [], []
    for f in sorted(os.listdir(designs_dir)):
        if not f.lower().endswith((".litematic", ".schem", ".schematic", ".nbt")): continue
        path = os.path.join(designs_dir, f)
        try: designs.append(Design(path))
        except ValueError as e:
            if "blocks (max" not in str(e): errors.append(f"{f}: {e}"); continue
            try: designs.extend(split_design(path))
            except Exception as e2: errors.append(f"{f}: {e2}")
        except Exception as e: errors.append(f"{f}: {e}")
    ids = {}
    for d in designs:
        while d.id in ids: d.id += 1
        ids[d.id] = d
    F = os.path.join(out, "data", "bp", "function")
    def fn(p, body):
        full = os.path.join(F, p + ".mcfunction"); os.makedirs(os.path.dirname(full), exist_ok=True)
        open(full, "w").write(body.strip("\n") + "\n")
    os.makedirs(out, exist_ok=True)
    json.dump({"pack": {"description": "Blueprints: ghost projections (/trigger build)", "min_format": 121, "max_format": 121}},
              open(os.path.join(out, "pack.mcmeta"), "w"))
    tags = os.path.join(out, "data", "minecraft", "tags", "function"); os.makedirs(tags, exist_ok=True)
    json.dump({"values": ["bp:load"]}, open(os.path.join(tags, "load.json"), "w"))
    json.dump({"values": ["bp:tick"]}, open(os.path.join(tags, "tick.json"), "w"))
    write_core(fn, designs)
    pd = os.path.join(out, "data", "bp", "predicate", "key"); os.makedirs(pd, exist_ok=True)
    for k in ("forward", "backward", "left", "right", "jump", "sneak", "sprint"):
        json.dump({"type": "minecraft:entity_properties", "entity": "this",
                   "predicate": {"minecraft:type_specific/player": {"input": {k: True}}}},
                  open(os.path.join(pd, k + ".json"), "w"), indent=1)
    rep = [f"Blueprints: {len(designs)} design(s)"]
    for d in designs:
        n = write_design(fn, d)
        rep.append(f"  [{d.id}] {d.name}: {d.W}x{d.H}x{d.L}, {len(d.blocks)} blocks, {n} ghosts  ({d.file})")
    for e in errors: rep.append("  SKIPPED " + e)
    open(report, "w").write("\n".join(rep) + "\n")
    print("\n".join(rep))


def write_design(fn, d):
    P = f"d/{d.id}"
    boxes = d.boxes()
    cells_by_layer = {}
    # ghosts per layer (all 4 rotations in one file, picked by #r)
    for bi, b in enumerate(boxes):
        lines = cells_by_layer.setdefault(b["y"], [])
        for k in range(4):
            pr = rot_props(b["short"], b["props"], k)
            xs, zs = [], []
            for (cx, cy, cz) in b["cells"]:
                wx, wy, wz = world_off(d, cx, cy, cz, k); xs.append(wx); zs.append(wz)
            x0, z0 = min(xs), min(zs); sx, sz = max(xs) - x0 + 1, max(zs) - z0 + 1
            bs = block_state_snbt(b['short'], pr)
            lines.append(f"execute if score #r bp matches {k} positioned ~{x0} ~{b['y']} ~{z0} run function bp:g "
                         f"{{s:'{bs}',x:{sx - 0.08:.2f},z:{sz - 0.08:.2f},b:{bi},c:{len(b['cells'])}}}")
        # check function for this ghost: 2 = complete, 1 = a wrong block is in the way, 0 = still missing
        ck = ["scoreboard players set #st bp 1", "scoreboard players set #wr bp 0"]
        for (cx, cy, cz) in b["cells"]:
            lx, ly, lz = cx - d.W // 2, cy, cz + 2          # ^left ^up ^forward, run from the anchor block's centre
            ck.append(f"execute unless block ^{lx} ^{ly} ^{lz} minecraft:{b['short']} run scoreboard players set #st bp 0")
            ck.append(f"execute unless block ^{lx} ^{ly} ^{lz} #minecraft:replaceable unless block ^{lx} ^{ly} ^{lz} minecraft:{b['short']} run scoreboard players set #wr bp 1")
        ck += ["execute if score #wr bp matches 1 run return 1", "execute if score #st bp matches 0 run return 0", "return 2"]
        fn(f"{P}/c/{bi}", "\n".join(ck))
    for y in range(d.H):
        fn(f"{P}/l/{y}", "\n".join(cells_by_layer.get(y, [])) or "return 0")
        fn(f"{P}/has/{y}", "return 1")
    # show modes
    # info + materials
    mats = {}
    for (short, pr) in d.blocks.values():
        it = d.item_of(short, pr)
        if it: mats[it] = mats.get(it, 0) + 1
    ml = [f"tellraw @s [{{text:\"\\n{d.name}\",color:\"gold\",bold:true}},{{text:\" - materials ({sum(mats.values())} items)\",color:\"gray\"}}]"]
    for it, n in sorted(mats.items(), key=lambda kv: -kv[1])[:40]:
        st = f"{n // 64} st + {n % 64}" if n >= 64 else str(n)
        ml.append(f"tellraw @s [{{text:\" {n:>5}  \",color:\"yellow\"}},{{translate:\"{('block' if it in BLOCKS else 'item')}.minecraft.{it}\",color:\"white\"}},{{text:\"  ({st})\",color:\"dark_gray\"}}]")
    if len(mats) > 40: ml.append(f"tellraw @s {{text:\" ...and {len(mats) - 40} more kinds\",color:\"gray\"}}")
    ml.append('tellraw @s [{text:"(open chat with T to scroll) ",color:"dark_gray"},{text:"[Menu]",color:"gold",click_event:{action:"run_command",command:"/trigger build set 1"}}]')
    fn(f"{P}/materials", "\n".join(ml))
    fn(f"{P}/info", f"""
scoreboard players set @s bp.cells {len(d.blocks)}
scoreboard players set @s bp.height {d.H - 1}
data modify entity @s data.name set value {snbt_str(d.name)}
""")
    return len(boxes)


def write_core(fn, designs):
    reg_menu = []
    for d in designs:
        reg_menu.append(f"tellraw @s [{{text:\"  > \",color:\"dark_gray\"}},{{text:\"{d.name}\",color:\"aqua\",click_event:{{action:\"run_command\",command:\"/trigger build set {d.id}\"}},"
                        f"hover_event:{{action:\"show_text\",value:\"{d.W}x{d.H}x{d.L}, {len(d.blocks)} blocks - click to pick\"}}}}]")
    if not designs: reg_menu.append("tellraw @s {text:\"  (no designs yet - send a .litematic/.schem/.nbt file)\",color:\"gray\"}")
    fn("list", "\n".join(reg_menu))
    fn("pick", "\n".join(f"execute if score @s build matches {d.id} run return run function bp:picked {{name:{snbt_str(d.name)}}}" for d in designs)
       + "\nreturn fail")
    fn("valid_design", "\n".join(f"execute if score #d bp matches {d.id} run return 1" for d in designs) + "\nreturn 0")
    fn("call", "$function bp:d/$(d)/$(f)")
    fn("load", """
scoreboard objectives add build trigger
scoreboard objectives add bp dummy
scoreboard objectives add bp.pid dummy
scoreboard objectives add bp.own dummy
scoreboard objectives add bp.sel dummy
scoreboard objectives add bp.box dummy
scoreboard objectives add bp.cells dummy
scoreboard objectives add bp.design dummy
scoreboard objectives add bp.rot dummy
scoreboard objectives add bp.mode dummy
scoreboard objectives add bp.layer dummy
scoreboard objectives add bp.height dummy
scoreboard objectives add bp.next dummy
scoreboard objectives add bp.cd dummy
scoreboard players set #zero bp 0
kill @e[type=minecraft:block_display,tag=bp.g]
execute as @e[type=minecraft:marker,tag=bp.a] at @s run function bp:proj/show
""")
    fn("spawn_tick", """
# as + at an anchor that still has layers to show: one layer this tick
scoreboard players operation #r bp = @s bp.rot
scoreboard players operation #pid bp = @s bp.pid
execute store result storage bp:c d int 1 run scoreboard players get @s bp.design
execute store result storage bp:c y int 1 run scoreboard players get @s bp.next
function bp:spawn_layer with storage bp:c
execute as @e[type=minecraft:block_display,tag=bp.g] unless score @s bp.pid matches 1.. run scoreboard players operation @s bp.pid = #pid bp
scoreboard players add @s bp.next 1
execute if score @s bp.mode matches 1 run scoreboard players set @s bp.next -1
execute if score @s bp.mode matches 2 if score @s bp.next > @s bp.layer run scoreboard players set @s bp.next -1
execute if score @s bp.next > @s bp.height run scoreboard players set @s bp.next -1
""")
    fn("spawn_layer", "$execute if function bp:d/$(d)/has/$(y) run function bp:d/$(d)/l/$(y)")
    fn("tick", """
scoreboard players add #clock bp 1
scoreboard players operation #m bp = #clock bp
scoreboard players set #c20 bp 20
scoreboard players operation #m bp %= #c20 bp
execute if score #m bp matches 0 run scoreboard players enable @a build
execute as @a[scores={build=1..}] at @s run function bp:menu/act
execute if entity @e[type=minecraft:block_display,tag=bp.g,limit=1] as @a at @s as @e[type=minecraft:block_display,tag=bp.g,distance=..40,limit=24,sort=random] run function bp:check
execute if score #m bp matches 10 as @e[type=minecraft:marker,tag=bp.a] run function bp:progress
execute as @e[type=minecraft:marker,tag=bp.a,scores={bp.next=0..}] at @s run function bp:spawn_tick
execute as @a if items entity @s weapon.mainhand minecraft:stick[minecraft:custom_data~{bp:{wand:1b}}] at @s run function bp:wand/tick
""")
    # ---------------- menu
    B = lambda label, n, color="green", hover="": (f"{{text:\"[{label}]\",color:\"{color}\",click_event:{{action:\"run_command\",command:\"/trigger build set {n}\"}}"
                                                 + (f",hover_event:{{action:\"show_text\",value:\"{hover}\"}}" if hover else "") + "}")
    S = "{text:\" \"}"
    fn("menu/act", f"""
execute if score @s build matches 1 run function bp:menu/show
execute if score @s build matches 101 run function bp:proj/place
execute if score @s build matches 102 run function bp:proj/move {{x:1,y:0,z:0}}
execute if score @s build matches 103 run function bp:proj/move {{x:-1,y:0,z:0}}
execute if score @s build matches 104 run function bp:proj/move {{x:0,y:0,z:1}}
execute if score @s build matches 105 run function bp:proj/move {{x:0,y:0,z:-1}}
execute if score @s build matches 106 run function bp:proj/move {{x:0,y:1,z:0}}
execute if score @s build matches 107 run function bp:proj/move {{x:0,y:-1,z:0}}
execute if score @s build matches 108 run function bp:proj/rotate
execute if score @s build matches 109 run function bp:proj/mode
execute if score @s build matches 110 run function bp:proj/layer {{n:1}}
execute if score @s build matches 111 run function bp:proj/layer {{n:-1}}
execute if score @s build matches 112 run function bp:proj/materials
execute if score @s build matches 113 run function bp:proj/remove
execute if score @s build matches 116 run function bp:proj/refresh
execute if score @s build matches 117 run function bp:wand/give
execute if score @s build matches 1000.. run function bp:pick
execute unless score @s build matches 1 unless score @s build matches 112 run function bp:menu/controls
scoreboard players set @s build 0
scoreboard players enable @s build
""")
    fn("menu/show", f"""
tellraw @s {{text:"\\n===== BLUEPRINTS =====",color:"gold",bold:true}}
tellraw @s {{text:"Designs (click one):",color:"gray"}}
function bp:list
function bp:menu/controls
""")
    fn("menu/controls", f"""
tellraw @s [{B("Place here", 101, "green", "Put the selected design in front of you")},{S},{B("Remove", 113, "red", "Delete your projection")},{S},{B("Materials", 112, "yellow")},{S},{B("Refresh", 116, "gray", "Re-show ghosts")},{S},{B("Get Wand", 117, "gold", "Hold it: W/A/S/D move the ghost, Space up, Shift down, Ctrl rotate")}]
tellraw @s [{{text:"Move ",color:"gray"}},{B("X+", 102, "aqua")},{B("X-", 103, "aqua")},{S},{B("Z+", 104, "aqua")},{B("Z-", 105, "aqua")},{S},{B("Up", 106, "aqua")},{B("Down", 107, "aqua")},{S},{B("Rotate", 108, "light_purple")}]
tellraw @s [{{text:"Layers ",color:"gray"}},{B("Mode: all / one / up to", 109, "aqua", "Cycle the layer mode")},{S},{B("Layer +", 110, "aqua")},{B("Layer -", 111, "aqua")},{S},{B("All designs", 1, "gold", "Show the design list again")}]
""")
    fn("picked", """
scoreboard players operation @s bp.sel = @s build
$tellraw @s [{text:"Selected: ",color:"gray"},{text:"$(name)",color:"aqua"},{text:" - click [Place here]",color:"gray"}]
execute if score @s bp.own matches 1.. run tellraw @s {text:"(placing it will replace your current projection)",color:"dark_gray"}
""")
    fn("wand/tick", """# as + at a player holding the Blueprint Wand (the wand's own modifiers stop walking and jumping)
execute if score #m bp matches 0 run title @s actionbar [{text:"Wand: ",color:"gold"},{text:"W A S D",color:"aqua"},{text:" move  ",color:"gray"},{text:"Space",color:"aqua"},{text:" up  ",color:"gray"},{text:"Shift",color:"aqua"},{text:" down  ",color:"gray"},{text:"Ctrl",color:"aqua"},{text:" rotate",color:"gray"}]
execute if score #m bp matches 10 run title @s actionbar [{text:"Wand: ",color:"gold"},{text:"W A S D",color:"aqua"},{text:" move  ",color:"gray"},{text:"Space",color:"aqua"},{text:" up  ",color:"gray"},{text:"Shift",color:"aqua"},{text:" down  ",color:"gray"},{text:"Ctrl",color:"aqua"},{text:" rotate",color:"gray"}]
execute if score @s bp.cd matches 1.. run return run scoreboard players remove @s bp.cd 1
execute unless score @s bp.own matches 1.. run return 0
scoreboard players set #wr bp 0
execute if entity @s[y_rotation=45..135] run scoreboard players set #wr bp 1
execute if entity @s[y_rotation=135..225] run scoreboard players set #wr bp 2
execute if entity @s[y_rotation=-180..-135] run scoreboard players set #wr bp 2
execute if entity @s[y_rotation=-135..-45] run scoreboard players set #wr bp 3
execute if score #wr bp matches 0 if predicate bp:key/forward run function bp:wand/go {x:0,y:0,z:1}
execute if score #wr bp matches 0 if predicate bp:key/right run function bp:wand/go {x:-1,y:0,z:0}
execute if score #wr bp matches 0 if predicate bp:key/backward run function bp:wand/go {x:0,y:0,z:-1}
execute if score #wr bp matches 0 if predicate bp:key/left run function bp:wand/go {x:1,y:0,z:0}
execute if score #wr bp matches 1 if predicate bp:key/forward run function bp:wand/go {x:-1,y:0,z:0}
execute if score #wr bp matches 1 if predicate bp:key/right run function bp:wand/go {x:0,y:0,z:-1}
execute if score #wr bp matches 1 if predicate bp:key/backward run function bp:wand/go {x:1,y:0,z:0}
execute if score #wr bp matches 1 if predicate bp:key/left run function bp:wand/go {x:0,y:0,z:1}
execute if score #wr bp matches 2 if predicate bp:key/forward run function bp:wand/go {x:0,y:0,z:-1}
execute if score #wr bp matches 2 if predicate bp:key/right run function bp:wand/go {x:1,y:0,z:0}
execute if score #wr bp matches 2 if predicate bp:key/backward run function bp:wand/go {x:0,y:0,z:1}
execute if score #wr bp matches 2 if predicate bp:key/left run function bp:wand/go {x:-1,y:0,z:0}
execute if score #wr bp matches 3 if predicate bp:key/forward run function bp:wand/go {x:1,y:0,z:0}
execute if score #wr bp matches 3 if predicate bp:key/right run function bp:wand/go {x:0,y:0,z:1}
execute if score #wr bp matches 3 if predicate bp:key/backward run function bp:wand/go {x:-1,y:0,z:0}
execute if score #wr bp matches 3 if predicate bp:key/left run function bp:wand/go {x:0,y:0,z:-1}
execute if predicate bp:key/jump run function bp:wand/go {x:0,y:1,z:0}
execute if predicate bp:key/sneak run function bp:wand/go {x:0,y:-1,z:0}
execute if predicate bp:key/sprint run function bp:wand/rotate""")
    fn("wand/go", """
$function bp:proj/move {x:$(x),y:$(y),z:$(z)}
scoreboard players set @s bp.cd 3
playsound minecraft:ui.button.click master @s ~ ~ ~ 0.3 1.6
""")
    fn("wand/rotate", """
function bp:proj/rotate
scoreboard players set @s bp.cd 8
playsound minecraft:ui.button.click master @s ~ ~ ~ 0.3 1.2
""")
    fn("wand/give", """
clear @s minecraft:stick[minecraft:custom_data~{bp:{wand:1b}}]
give @s minecraft:stick[minecraft:custom_data={bp:{wand:1b}},minecraft:item_name={text:"Blueprint Wand",color:"gold"},minecraft:enchantment_glint_override=true,minecraft:max_stack_size=1,minecraft:lore=[{text:"Hold: W/A/S/D move the ghost",color:"gray",italic:false},{text:"Space up, Shift down, Ctrl rotate",color:"gray",italic:false},{text:"You stand still while holding it",color:"dark_gray",italic:false}],minecraft:attribute_modifiers=[{type:"minecraft:movement_speed",id:"bp:wand_still",amount:-1,operation:"add_multiplied_total",slot:"mainhand"},{type:"minecraft:jump_strength",id:"bp:wand_nojump",amount:-1,operation:"add_multiplied_total",slot:"mainhand"}],minecraft:tooltip_display={hidden_components:["minecraft:attribute_modifiers"]}]
tellraw @s {text:"Blueprint Wand given. Hold it to move your projection with W/A/S/D.",color:"gold"}
""")
    # ---------------- projection = an anchor marker; the player's bp.own points at its bp.pid
    own = "execute as @e[type=minecraft:marker,tag=bp.a] if score @s bp.pid = #pid bp"
    fn("proj/mine", """
# sets #pid to the player's projection; fails if they have none
execute unless score @s bp.own matches 1.. run return run function bp:proj/none
scoreboard players operation #pid bp = @s bp.own
execute unless function bp:proj/exists run return run function bp:proj/lost
return 1
""")
    fn("proj/none", "tellraw @s {text:\"You have no projection yet: pick a design and click [Place here].\",color:\"red\"}\nreturn 0")
    fn("proj/exists", """
scoreboard players set #ex bp 0
execute as @e[type=minecraft:marker,tag=bp.a] if score @s bp.pid = #pid bp run scoreboard players set #ex bp 1
return run scoreboard players get #ex bp
""")
    fn("proj/lost", "scoreboard players reset @s bp.own\ntellraw @s {text:\"Your projection is gone (removed or unloaded).\",color:\"red\"}\nreturn 0")
    fn("proj/place", f"""
execute unless score @s bp.sel matches 1.. run return run tellraw @s {{text:"Pick a design first.",color:"red"}}
scoreboard players operation #d bp = @s bp.sel
execute unless function bp:valid_design run return run tellraw @s {{text:"That design no longer exists.",color:"red"}}
execute if score @s bp.own matches 1.. run function bp:proj/remove
scoreboard players add #pidc bp 1
scoreboard players operation #pid bp = #pidc bp
scoreboard players operation @s bp.own = #pid bp
execute align xyz run summon minecraft:marker ~ ~ ~ {{Tags:["bp.a","bp.new"]}}
execute as @e[type=minecraft:marker,tag=bp.new] run function bp:proj/init
execute if entity @s[y_rotation=-45..45] run scoreboard players set #r bp 0
execute if entity @s[y_rotation=45..135] run scoreboard players set #r bp 1
execute if entity @s[y_rotation=135..225] run scoreboard players set #r bp 2
execute if entity @s[y_rotation=-180..-135] run scoreboard players set #r bp 2
execute if entity @s[y_rotation=-135..-45] run scoreboard players set #r bp 3
{own} run scoreboard players operation @s bp.rot = #r bp
{own} at @s run function bp:proj/show
tellraw @s {{text:"Projection placed. Ghost blocks vanish as you build them; red = wrong block.",color:"green"}}
""")
    fn("proj/init", """
tag @s remove bp.new
scoreboard players operation @s bp.pid = #pid bp
scoreboard players operation @s bp.design = #d bp
scoreboard players set @s bp.mode 0
scoreboard players set @s bp.layer 0
execute store result storage bp:c d int 1 run scoreboard players get #d bp
data modify storage bp:c f set value "info"
function bp:call with storage bp:c
""")
    fn("proj/show", """
# as + at the anchor: removes its ghosts and re-summons them for the current mode/layer/rotation
scoreboard players operation #pid bp = @s bp.pid
execute as @e[type=minecraft:block_display,tag=bp.g] if score @s bp.pid = #pid bp run kill @s
scoreboard players operation #r bp = @s bp.rot
scoreboard players operation #L bp = @s bp.layer
execute store result storage bp:c d int 1 run scoreboard players get @s bp.design
# ghosts are spawned one layer per tick by bp:spawn_tick (huge designs would hit the per-tick command limit)
scoreboard players set @s bp.next 0
execute if score @s bp.mode matches 1 run scoreboard players operation @s bp.next = @s bp.layer
""")
    fn("proj/move", f"""
execute unless function bp:proj/mine run return 0
$execute as @e[type=minecraft:block_display,tag=bp.g] if score @s bp.pid = #pid bp at @s run tp @s ~$(x) ~$(y) ~$(z)
${own} at @s run tp @s ~$(x) ~$(y) ~$(z)
""")
    fn("proj/rotate", f"""
execute unless function bp:proj/mine run return 0
{own} run scoreboard players add @s bp.rot 1
{own} if score @s bp.rot matches 4.. run scoreboard players set @s bp.rot 0
{own} at @s run function bp:proj/show
""")
    fn("proj/mode", f"""
execute unless function bp:proj/mine run return 0
{own} run scoreboard players add @s bp.mode 1
{own} if score @s bp.mode matches 3.. run scoreboard players set @s bp.mode 0
{own} at @s run function bp:proj/show
{own} run scoreboard players operation #md bp = @s bp.mode
execute if score #md bp matches 0 run tellraw @s {{text:"Layer mode: ALL layers",color:"aqua"}}
execute if score #md bp matches 1 run tellraw @s {{text:"Layer mode: ONE layer (use Layer +/-)",color:"aqua"}}
execute if score #md bp matches 2 run tellraw @s {{text:"Layer mode: UP TO a layer (use Layer +/-)",color:"aqua"}}
""")
    fn("proj/layer", f"""
execute unless function bp:proj/mine run return 0
${own} run scoreboard players add @s bp.layer $(n)
{own} if score @s bp.layer matches ..-1 run scoreboard players set @s bp.layer 0
{own} if score @s bp.layer > @s bp.height run scoreboard players operation @s bp.layer = @s bp.height
{own} at @s run function bp:proj/show
""")
    fn("proj/refresh", f"execute unless function bp:proj/mine run return 0\n{own} at @s run function bp:proj/show")
    fn("proj/materials", f"""
execute unless score @s bp.own matches 1.. unless score @s bp.sel matches 1.. run return run tellraw @s {{text:"Pick a design first (click one in the list).",color:"red"}}
execute unless score @s bp.own matches 1.. run return run function bp:proj/materials_sel
execute unless function bp:proj/mine run return 0
{own} store result storage bp:c d int 1 run scoreboard players get @s bp.design
data modify storage bp:c f set value "materials"
function bp:call with storage bp:c
""")
    fn("proj/materials_sel", """
scoreboard players operation #d bp = @s bp.sel
execute unless function bp:valid_design run return run tellraw @s {text:"That design no longer exists.",color:"red"}
execute store result storage bp:c d int 1 run scoreboard players get @s bp.sel
data modify storage bp:c f set value "materials"
function bp:call with storage bp:c
""")
    fn("proj/remove", f"""
execute unless score @s bp.own matches 1.. run return 0
scoreboard players operation #pid bp = @s bp.own
execute as @e[type=minecraft:block_display,tag=bp.g] if score @s bp.pid = #pid bp run kill @s
{own} run kill @s
scoreboard players reset @s bp.own
tellraw @s {{text:"Projection removed.",color:"gray"}}
""")
    # ---------------- self-test (run from the server console; results in storage bp:dbg)
    first = designs[0].id if designs else 0
    fn("dbg/selftest", """
data remove storage bp:dbg r
data modify storage bp:dbg r.step set value "start"
execute store result storage bp:dbg r.anchors_before int 1 if entity @e[type=minecraft:marker,tag=bp.a]
execute in minecraft:the_end positioned 1928 140 -2232 run summon minecraft:armor_stand ~ ~ ~ {Tags:["bp.dbg"],NoGravity:1b,Invisible:1b}
execute store result storage bp:dbg r.stand int 1 if entity @e[type=minecraft:armor_stand,tag=bp.dbg]
execute as @e[type=minecraft:armor_stand,tag=bp.dbg,limit=1] at @s run function bp:dbg/run
schedule function bp:dbg/later 3s
""")
    fn("dbg/run", f"""
data modify storage bp:dbg r.step set value "run"
scoreboard players set @s build {first}
function bp:menu/act
execute store result storage bp:dbg r.sel int 1 run scoreboard players get @s bp.sel
scoreboard players operation #d bp = @s bp.sel
execute store result storage bp:dbg r.valid int 1 run function bp:valid_design
data modify storage bp:dbg r.step set value "before_place"
execute store result storage bp:dbg r.place_ret int 1 run function bp:proj/place
data modify storage bp:dbg r.step set value "after_place"
execute store result storage bp:dbg r.own int 1 run scoreboard players get @s bp.own
execute store result storage bp:dbg r.anchors int 1 if entity @e[type=minecraft:marker,tag=bp.a]
execute store result storage bp:dbg r.mine int 1 run function bp:proj/mine
execute store result storage bp:dbg r.materials_ret int 1 run function bp:proj/materials
data modify storage bp:dbg r.step set value "after_materials"
scoreboard players set @s build 101
function bp:menu/act
data modify storage bp:dbg r.step set value "after_menu_place"
""")
    fn("dbg/probe", """
data remove storage bp:dbg p
execute in minecraft:the_end positioned 1928 150 -2232 run summon minecraft:block_display ~ ~ ~ {Tags:["bp.probe","bp.p1"],block_state:{id:"minecraft:repeater",Properties:{facing:"west",delay:"3"}}}
execute in minecraft:the_end positioned 1928 150 -2232 run summon minecraft:block_display ~ ~ ~ {Tags:["bp.probe","bp.p2"],block_state:{id:"minecraft:repeater",properties:{facing:"west",delay:"3"}}}
execute in minecraft:the_end positioned 1928 150 -2232 run summon minecraft:block_display ~ ~ ~ {Tags:["bp.probe","bp.p3"],block_state:"minecraft:repeater"}
data modify storage bp:dbg p.p1 set from entity @e[type=minecraft:block_display,tag=bp.p1,limit=1] block_state
data modify storage bp:dbg p.p2 set from entity @e[type=minecraft:block_display,tag=bp.p2,limit=1] block_state
data modify storage bp:dbg p.p3 set from entity @e[type=minecraft:block_display,tag=bp.p3,limit=1] block_state
kill @e[type=minecraft:block_display,tag=bp.probe]
""")
    fn("dbg/cleanup", """
# removes self-test projections left above the Stormtalon arena
execute in minecraft:the_end positioned 1928 140 -2232 run kill @e[type=minecraft:block_display,tag=bp.g,distance=..80]
execute in minecraft:the_end positioned 1928 140 -2232 run kill @e[type=minecraft:marker,tag=bp.a,distance=..80]
execute in minecraft:the_end positioned 1928 140 -2232 run kill @e[type=minecraft:armor_stand,tag=bp.dbg,distance=..80]
execute store result storage bp:dbg c.anchors_left int 1 if entity @e[type=minecraft:marker,tag=bp.a]
execute store result storage bp:dbg c.ghosts_left int 1 if entity @e[type=minecraft:block_display,tag=bp.g]
""")
    own_s = "execute as @e[type=minecraft:marker,tag=bp.a] if score @s bp.pid = #pid bp"
    fn("dbg/later", f"""
# 3 s after placing: full ghost count, then exercise every button as the test stand
execute as @e[type=minecraft:armor_stand,tag=bp.dbg,limit=1] run scoreboard players operation #pid bp = @s bp.own
scoreboard players set #cnt bp 0\nexecute as @e[type=minecraft:block_display,tag=bp.g] if score @s bp.pid = #pid bp run scoreboard players add #cnt bp 1\nexecute store result storage bp:dbg r.ghosts_full int 1 run scoreboard players get #cnt bp
data modify storage bp:dbg r.ghost_state set from entity @e[type=minecraft:block_display,tag=bp.g,limit=1,sort=random] block_state
{own_s} store result storage bp:dbg r.x0 double 1 run data get entity @s Pos[0]
execute as @e[type=minecraft:armor_stand,tag=bp.dbg,limit=1] at @s run function bp:proj/move {{x:1,y:0,z:0}}
{own_s} store result storage bp:dbg r.x1 double 1 run data get entity @s Pos[0]
execute as @e[type=minecraft:armor_stand,tag=bp.dbg,limit=1] at @s run function bp:proj/rotate
{own_s} store result storage bp:dbg r.rot int 1 run scoreboard players get @s bp.rot
execute as @e[type=minecraft:armor_stand,tag=bp.dbg,limit=1] at @s run function bp:proj/mode
{own_s} store result storage bp:dbg r.mode int 1 run scoreboard players get @s bp.mode
execute as @e[type=minecraft:armor_stand,tag=bp.dbg,limit=1] at @s run function bp:proj/layer {{n:1}}
{own_s} store result storage bp:dbg r.layer int 1 run scoreboard players get @s bp.layer
execute store result storage bp:dbg r.materials_ok int 1 as @e[type=minecraft:armor_stand,tag=bp.dbg,limit=1] at @s run function bp:proj/mine
schedule function bp:dbg/later2 2s
""")
    fn("dbg/later2", """
execute as @e[type=minecraft:armor_stand,tag=bp.dbg,limit=1] run scoreboard players operation #pid bp = @s bp.own
scoreboard players set #cnt bp 0\nexecute as @e[type=minecraft:block_display,tag=bp.g] if score @s bp.pid = #pid bp run scoreboard players add #cnt bp 1\nexecute store result storage bp:dbg r.ghosts_one_layer int 1 run scoreboard players get #cnt bp
execute as @e[type=minecraft:armor_stand,tag=bp.dbg] run function bp:proj/remove
scoreboard players set #cnt bp 0\nexecute as @e[type=minecraft:block_display,tag=bp.g] if score @s bp.pid = #pid bp run scoreboard players add #cnt bp 1\nexecute store result storage bp:dbg r.ghosts_after_remove int 1 run scoreboard players get #cnt bp
kill @e[type=minecraft:armor_stand,tag=bp.dbg]
data modify storage bp:dbg r.step set value "done"
""")
    # ---------------- ghost checking (as a ghost)
    fn("check", """
scoreboard players operation #pid bp = @s bp.pid
execute store result storage bp:c b int 1 run scoreboard players get @s bp.box
scoreboard players set #res bp -1
execute as @e[type=minecraft:marker,tag=bp.a] if score @s bp.pid = #pid bp at @s run function bp:check_at
execute if score #res bp matches -1 run return run kill @s
execute if score #res bp matches 2 run return run kill @s
execute if score #res bp matches 1 run data merge entity @s {glow_color_override:16724787}
execute if score #res bp matches 0 run data merge entity @s {glow_color_override:5636095}
""")
    fn("check_at", """
scoreboard players operation #r bp = @s bp.rot
execute store result storage bp:c d int 1 run scoreboard players get @s bp.design
execute store result score #res bp run function bp:check_rot
""")
    fn("check_box", "$return run function bp:d/$(d)/c/$(b)")
    fn("check_rot", """
execute if score #r bp matches 0 positioned ~0.5 ~ ~0.5 rotated 0 0 run return run function bp:check_box with storage bp:c
execute if score #r bp matches 1 positioned ~0.5 ~ ~0.5 rotated 90 0 run return run function bp:check_box with storage bp:c
execute if score #r bp matches 2 positioned ~0.5 ~ ~0.5 rotated 180 0 run return run function bp:check_box with storage bp:c
execute if score #r bp matches 3 positioned ~0.5 ~ ~0.5 rotated -90 0 run return run function bp:check_box with storage bp:c
""")
    fn("g", """
$summon minecraft:block_display ~ ~ ~ {Tags:["bp.g","bp.nb"],block_state:$(s),Glowing:1b,glow_color_override:5636095,brightness:{sky:15,block:15},view_range:0.6f,transformation:{left_rotation:[0f,0f,0f,1f],right_rotation:[0f,0f,0f,1f],translation:[0.04f,0.04f,0.04f],scale:[$(x)f,0.92f,$(z)f]}}
$scoreboard players set @e[type=minecraft:block_display,tag=bp.nb] bp.box $(b)
$scoreboard players set @e[type=minecraft:block_display,tag=bp.nb] bp.cells $(c)
tag @e[type=minecraft:block_display,tag=bp.nb] remove bp.nb
""")
    # ---------------- progress (as an anchor, every second)
    fn("progress", """
scoreboard players operation #pid bp = @s bp.pid
scoreboard players set #rem bp 0
execute as @e[type=minecraft:block_display,tag=bp.g] if score @s bp.pid = #pid bp run scoreboard players operation #rem bp += @s bp.cells
scoreboard players operation #done bp = @s bp.cells
scoreboard players operation #done bp -= #rem bp
scoreboard players set #pct bp 100
scoreboard players operation #pct bp *= #done bp
scoreboard players operation #pct bp /= @s bp.cells
execute if score @s bp.mode matches 1.. run scoreboard players set #pct bp -1
execute if score @s bp.next matches 0.. run scoreboard players set #pct bp -2
scoreboard players operation #lay bp = @s bp.layer
scoreboard players add #lay bp 1
scoreboard players operation #hgt bp = @s bp.height
scoreboard players add #hgt bp 1
execute as @a if score @s bp.own = #pid bp run function bp:progress_show
""")
    fn("progress_show", """
execute if score #pct bp matches 0.. run title @s actionbar [{text:"Blueprint ",color:"gold"},{score:{name:"#pct",objective:"bp"},color:"yellow"},{text:"% built",color:"yellow"}]
execute if score #pct bp matches -2 run title @s actionbar {text:"Blueprint: projecting layers...",color:"gold"}
execute if score #pct bp matches -1 run title @s actionbar [{text:"Blueprint layer ",color:"gold"},{score:{name:"#lay",objective:"bp"},color:"yellow"},{text:"/",color:"gray"},{score:{name:"#hgt",objective:"bp"},color:"yellow"}]
""")


if __name__ == "__main__":
    a = sys.argv[1:]
    rep = a[a.index("--report") + 1] if "--report" in a else os.devnull
    build(a[0], a[1], rep)
