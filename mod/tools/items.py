"""Beast SMP items: hand-drawn 16x16 sprites (ASCII art + auto shading), item models, lang, recipes,
custom enchantments and armour sets (equipment assets + 64x32 armour textures).
usage: python3 items.py ../src/main/resources
Everything here is original art made for Beast SMP."""
import json, os, random, sys
from PIL import Image

OUT = sys.argv[1] if len(sys.argv) > 1 else "../src/main/resources"
NS = "beastsmp"
A = os.path.join(OUT, "assets", NS)
D = os.path.join(OUT, "data", NS)

def jdump(path, obj):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w") as f: json.dump(obj, f, indent=1)

def clamp(c): return tuple(max(0, min(255, int(round(v)))) for v in c)
def mul(c, k): return clamp([v * k for v in c])
def mix(a, b, t): return clamp([x + (y - x) * t for x, y in zip(a, b)])

# ------------------------------------------------------------------ sprite engine
def sprite(rows, pal, seed=0, noise=0.05, shade=True, outline=None):
    """rows: 16 strings; '.' = clear, 'o' = outline (darkest of the neighbouring colour unless pal has 'o')."""
    rng = random.Random(seed)
    H, W = len(rows), len(rows[0])
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); px = im.load()
    def at(x, y): return rows[y][x] if 0 <= x < W and 0 <= y < H else "."
    for y in range(H):
        for x in range(W):
            ch = rows[y][x]
            if ch == ".": continue
            if ch == "o" and "o" not in pal:
                # outline takes a dark version of the nearest fill colour
                near = [at(x + dx, y + dy) for dx, dy in ((0, 1), (1, 0), (-1, 0), (0, -1), (1, 1), (-1, -1), (1, -1), (-1, 1))]
                near = [n for n in near if n not in ".o" and n in pal]
                c = mul(pal[near[0]][:3], 0.42) if near else (30, 24, 20)
                px[x, y] = c + (255,); continue
            c = pal[ch]
            if len(c) == 4: px[x, y] = c; continue
            k = 1 + rng.uniform(-noise, noise)
            if shade and ch not in "wW":       # light from the top-left
                if at(x, y - 1) in ".o" or at(x - 1, y) in ".o": k *= 1.13
                if at(x, y + 1) in ".o" or at(x + 1, y) in ".o": k *= 0.82
            px[x, y] = mul(c, k) + (255,)
    return im

def save_item(name, im, handheld=False):
    p = os.path.join(A, "textures", "item", name + ".png"); os.makedirs(os.path.dirname(p), exist_ok=True); im.save(p)
    jdump(os.path.join(A, "models", "item", name + ".json"),
          {"parent": "minecraft:item/handheld" if handheld else "minecraft:item/generated", "textures": {"layer0": f"{NS}:item/{name}"}})
    jdump(os.path.join(A, "items", name + ".json"), {"model": {"type": "minecraft:model", "model": f"{NS}:item/{name}"}})

# ------------------------------------------------------------------ shapes
RUG = ["................",
       "...oo......oo...",
       "..oaao....oaao..",
       "..oaaaoooooaao..",
       "...oaaammaaao...",
       "....oammmmao....",
       "...oaammmmaao...",
       "..oaaaaaaaaaao..",
       ".oaaaaaaaaaaaao.",
       ".oaaaaaaaaaaaao.",
       "..oaaaaaaaaaao..",
       "...oaaaaaaaao...",
       "...oaaaaaaaao...",
       "..oaaoaaaaoaao..",
       "..oaao.oo.oaao..",
       "...oo......oo..."]
PAL_LION = {"a": (214, 164, 74), "m": (122, 74, 34)}
def stripes(rows, ch, new, every=3):
    out = []
    for y, r in enumerate(rows):
        s = list(r)
        for x, c in enumerate(s):
            if c == ch and (x * 2 + y) % (every * 2) in (0, 1) and 3 < y < 14: s[x] = new
        out.append("".join(s))
    return out

SPR = {}
SPR["lion_pelt"] = (RUG, PAL_LION)
SPR["tiger_pelt"] = (stripes([r.replace("m", "a") for r in RUG], "a", "s", 3), {"a": (228, 128, 42), "s": (36, 24, 18)})
SPR["bear_hide"] = ([r.replace("m", "a") for r in RUG], {"a": (112, 74, 44)})
SPR["silverback_fur"] = (["................",
                          "................",
                          ".....oooooo.....",
                          "...ooaaaaaaoo...",
                          "..oaaasaasaaao..",
                          "..oassssssssao..",
                          ".oaasssssssaaao.",
                          ".oaaaaaaaaaaaao.",
                          ".ottttttttttttto",
                          ".oaaaaaaaaaaaao.",
                          ".oaaaaaaaaaaaao.",
                          "..oaaaaaaaaaao..",
                          "...ooaaaaaaoo...",
                          ".....oooooo.....",
                          "................",
                          "................"], {"a": (58, 54, 60), "s": (186, 186, 192), "t": (120, 84, 50)})
SPR["thick_hide"] = (["................",
                      "................",
                      "..oooooooooooo..",
                      ".oaaaaaaaaaaaaao",
                      ".oawaaaaaaaaaaao",
                      ".oaaaaadaaaaaao.",
                      ".oaaaaaaaaadaao.",
                      ".oaadaaaaaaaaao.",
                      ".oaaaaaaadaaaao.",
                      ".oaaaaaaaaaaaao.",
                      ".odddddddddddddo",
                      ".obbbbbbbbbbbbbo",
                      "..obbbbbbbbbbbo.",
                      "...ooooooooooo..",
                      "................",
                      "................"], {"a": (128, 118, 108), "d": (92, 84, 78), "b": (100, 92, 84), "w": (160, 150, 140)})
SPR["bear_claw"] = (["................",
                     "................",
                     "..........oo....",
                     ".........owo....",
                     "......oo.owwo...",
                     ".....owo.owwo...",
                     "....owwo.owwo...",
                     "....owwo..owwo..",
                     "...owwo...owwo..",
                     "...owwo..owwo...",
                     "...odddooddddo..",
                     "...odddddddddo..",
                     "....odddddddo...",
                     ".....ooooooo....",
                     "................",
                     "................"], {"w": (234, 226, 204), "d": (96, 64, 40)})
SPR["rhino_horn"] = (["................",
                      "..............o.",
                      ".............owo",
                      "............owwo",
                      "...........owwo.",
                      "..........owwwo.",
                      ".........owwwo..",
                      "........owwwwo..",
                      ".......owwwwo...",
                      "......owwwwwo...",
                      ".....owwwwwo....",
                      "....odwwwwwo....",
                      "...oddwwwwo.....",
                      "...oddddwwo.....",
                      "....oooooo......",
                      "................"], {"w": (206, 194, 168), "d": (130, 120, 104)})
SPR["hippo_tusk"] = (["................",
                      "...oo...........",
                      "..owwo..........",
                      "..owwwo.........",
                      "...owwwo........",
                      "...owwwwo.......",
                      "....owwwwo......",
                      "....owwwwwo.....",
                      ".....owwwwwo....",
                      "......owwwwwo...",
                      ".......owwwwwo..",
                      "........owwwwwo.",
                      "........oyyyyyo.",
                      ".........oyyyyo.",
                      "..........oooo..",
                      "................"], {"w": (244, 238, 220), "y": (204, 186, 140)})
SPR["croc_scale"] = (["................",
                      "................",
                      ".....oooooo.....",
                      "....oaaaaaao....",
                      "...oaaarraaao...",
                      "..oaaaarraaaao..",
                      "..oaabarrabaao..",
                      "..oaaaarraaaao..",
                      "..oaabarrabaao..",
                      "..oaaaarraaaao..",
                      "...oaaarraaao...",
                      "....oaaaaaao....",
                      ".....oooooo.....",
                      "................",
                      "................",
                      "................"], {"a": (70, 98, 46), "r": (124, 150, 80), "b": (44, 62, 30)})
SPR["shark_tooth"] = (["................",
                       ".......oo.......",
                       "......owwo......",
                       "......owwo......",
                       ".....owwwwo.....",
                       ".....owwwwo.....",
                       "....owwwwwwo....",
                       "...oowwwwwwoo...",
                       "...owwwwwwwwo...",
                       "..oowwwwwwwwoo..",
                       "..owwwwwwwwwwo..",
                       "..oggggggggggo..",
                       "...oggggggggo...",
                       "....oooooooo....",
                       "................",
                       "................"], {"w": (244, 244, 238), "g": (170, 166, 156)})
SPR["shark_fin"] = (["................",
                     "..........oo....",
                     ".........oao....",
                     "........oaao....",
                     ".......oaaao....",
                     "......oaaaao....",
                     ".....oaaaaaao...",
                     "....oaaaaaaao...",
                     "...oaaaaaaaaao..",
                     "..oaaaaaaaaaaao.",
                     ".oaaaaaaaaaaaaao",
                     ".obbbbbbbbbbbbbo",
                     "..oooooooooooo..",
                     "................",
                     "................",
                     "................"], {"a": (98, 112, 128), "b": (214, 220, 226)})
SPR["kraken_beak"] = (["................",
                       "................",
                       ".....ooooo......",
                       "....oaaaaaoo....",
                       "...oaawaaaaao...",
                       "..oaawaaaaaaao..",
                       "..oaaaaaaoaaaao.",
                       "..oaaaaaao.oaao.",
                       "..oaaaaaao..oao.",
                       "...oaaaaao..oo..",
                       "....oaaaao......",
                       ".....oaaao......",
                       "......oao.......",
                       ".......o........",
                       "................",
                       "................"], {"a": (54, 34, 66), "w": (150, 120, 170)})
SPR["kraken_ink"] = (["................",
                      ".......oo.......",
                      "......oaao......",
                      "......oaao......",
                      ".....oaaaao.....",
                      "....oaawaaao....",
                      "...oaawaaaaao...",
                      "...oaaaaaaaao...",
                      "..oaaaaaaaaaao..",
                      "..oaaaaaaaaaao..",
                      "..oaaaaaaaaapo..",
                      "...oaaaaaappo...",
                      "....oaaappao....",
                      ".....oooooo.....",
                      "................",
                      "................"], {"a": (40, 22, 58), "w": (130, 96, 170), "p": (96, 40, 140)})
SPR["cobra_fang"] = (["................",
                      "...oooooo.......",
                      "..owwwwwwo......",
                      "..owwwwwwwo.....",
                      "...owwwwwwo.....",
                      "....owwwwwo.....",
                      ".....owwwwo.....",
                      "......owwwo.....",
                      ".......owwo.....",
                      "........owo.....",
                      "........owo.....",
                      ".........oo.....",
                      ".........gg.....",
                      ".........gg.....",
                      "..........g.....",
                      "................"], {"w": (240, 238, 226), "g": (120, 220, 60, 255)})
SPR["venom_gland"] = (["................",
                       "................",
                       "......oooo......",
                       ".....oaaaao.....",
                       "....oaawaaao....",
                       "...oaawaaaaao...",
                       "...oaaavaaaao...",
                       "..oaaavaavaaao..",
                       "..oaavaaaavaao..",
                       "..oaaaaaaaaaao..",
                       "...oaaaaaaaao...",
                       "....oaaaaaao....",
                       ".....oooooo.....",
                       "................",
                       "................",
                       "................"], {"a": (110, 190, 50), "w": (200, 250, 140), "v": (60, 110, 30)})
SPR["scorpion_stinger"] = (["................",
                            "..........oooo..",
                            ".........orrro..",
                            ".........orro...",
                            "........oaaao...",
                            ".......oaaao....",
                            "......oaaaao....",
                            ".....oaaaao.....",
                            "....oaaaao......",
                            "...oaaaaao......",
                            "...oaaaao.......",
                            "..oaaaao........",
                            "..odddo.........",
                            "..oooo..........",
                            "................",
                            "................"], {"a": (204, 140, 56), "d": (130, 80, 30), "r": (200, 40, 36)})
SPR["chitin_plate"] = (["................",
                        "................",
                        "...oooooooooo...",
                        "..oaaaaaaaaaao..",
                        "..oaawaaaaaaao..",
                        "..odddddddddddo.",
                        "..oaaaaaaaaaao..",
                        "..oaawaaaaaaao..",
                        "..odddddddddddo.",
                        "..oaaaaaaaaaao..",
                        "..oaawaaaaaaao..",
                        "...oaaaaaaaao...",
                        "....oooooooo....",
                        "................",
                        "................",
                        "................"], {"a": (190, 128, 52), "d": (120, 74, 28), "w": (240, 196, 120)})
# ---- food: one shape, raw and cooked palettes
SLAB = ["................",
        "................",
        "....oooooo......",
        "...oaaaaaaoo....",
        "..oaaffaaaaaoo..",
        "..oaafaaaaaaaao.",
        ".oaaaaaaaaaaaao.",
        ".oaaaaaaffaaaao.",
        ".oaaaaaaafaaaao.",
        ".oaaaaaaaaaaao..",
        "..oaaaaaaaaaao..",
        "...ooaaaaaaao...",
        ".....ooooooo....",
        "................",
        "................",
        "................"]
HAUNCH = ["................",
          "................",
          ".......ooooo....",
          "......oaaaaao...",
          ".....oaaaaaaao..",
          ".....oaafaaaao..",
          ".....oaaaaaaao..",
          "......oaaaaaao..",
          ".....oaaaaaao...",
          "....owoaaaoo....",
          "...owwwooo......",
          "..owwwo.........",
          "..oww o.........",
          "...oo...........",
          "................",
          "................"]
HAUNCH = [r.replace(" ", "o") for r in HAUNCH]
TAIL = ["................",
        "................",
        "................",
        "..oooo..........",
        ".ossaaoo........",
        ".osaaaaaoo......",
        ".osaafaaaaoo....",
        "..oaaaaaaaaaoo..",
        "...ooaaaaaaaaao.",
        ".....oosaaaaso..",
        ".......oossso...",
        ".........ooo....",
        "................",
        "................",
        "................",
        "................"]
STEAK = ["................",
         "................",
         ".....oooooo.....",
         "...ooffffffoo...",
         "..offaaaaaaffo..",
         "..ofaaaaaaaafo..",
         ".ofaaaaaaaaaafo.",
         ".ofaaaaaaaaaafo.",
         ".ofaaaaaaaaaafo.",
         ".ofaaaaaaaaaafo.",
         "..ofaaaaaaaafo..",
         "..offaaaaaaffo..",
         "...ooffffffoo...",
         ".....oooooo.....",
         "................",
         "................"]
TENTACLE = ["................",
            "..........ooo...",
            ".........oaaao..",
            "........oaasao..",
            "........oaao.o..",
            ".......oaao.....",
            "......oasao.....",
            ".....oaaao......",
            "....oasao.......",
            "...oaaao........",
            "..oasao.........",
            "..oaao..........",
            "..oao...........",
            "...o............",
            "................",
            "................"]
RINGS = ["................",
         "................",
         "...oooo.........",
         "..oaaaao........",
         ".oaao.oao.oooo..",
         ".oao...oaoaaaao.",
         ".oaao.oaoaao.oao",
         "..oaaaaoaao...oa",
         "...oooooaao.oaao",
         ".........oaaaao.",
         "...oooo...oooo..",
         "..oaaaao........",
         ".oaao.oao.......",
         ".oaao.oao.......",
         "..oaaaao........",
         "...oooo........."]
FOOD = [  # (raw id, cooked id, shape, raw palette, cooked palette)
    ("raw_savanna_meat", "savanna_steak", SLAB, {"a": (196, 70, 66), "f": (238, 214, 200)}, {"a": (128, 72, 40), "f": (196, 150, 100)}),
    ("raw_bear_haunch", "roast_bear_haunch", HAUNCH, {"a": (180, 60, 60), "f": (236, 208, 196), "w": (236, 230, 214)},
     {"a": (140, 82, 40), "f": (200, 150, 90), "w": (236, 230, 214)}),
    ("raw_croc_tail", "grilled_croc_tail", TAIL, {"a": (226, 150, 140), "f": (246, 214, 204), "s": (78, 104, 50)},
     {"a": (180, 120, 70), "f": (220, 180, 120), "s": (60, 70, 36)}),
    ("raw_shark_steak", "seared_shark_steak", STEAK, {"a": (222, 168, 166), "f": (150, 160, 172)}, {"a": (186, 140, 96), "f": (110, 96, 84)}),
    ("raw_tentacle", "calamari", TENTACLE, {"a": (156, 70, 120), "s": (236, 190, 210)}, None),
]
CALAMARI = (RINGS, {"a": (226, 180, 90)})
NUTRITION = {"raw_savanna_meat": (3, 0.3), "savanna_steak": (9, 0.9), "raw_bear_haunch": (4, 0.3), "roast_bear_haunch": (10, 0.9),
             "raw_croc_tail": (3, 0.3), "grilled_croc_tail": (8, 0.8), "raw_shark_steak": (3, 0.3), "seared_shark_steak": (8, 0.8),
             "raw_tentacle": (2, 0.2), "calamari": (7, 0.7)}

MATERIALS = ["lion_pelt", "tiger_pelt", "bear_hide", "bear_claw", "silverback_fur", "thick_hide", "rhino_horn", "hippo_tusk",
             "croc_scale", "shark_tooth", "shark_fin", "kraken_beak", "kraken_ink", "cobra_fang", "venom_gland", "scorpion_stinger", "chitin_plate"]
NAMES = {"lion_pelt": "Lion Pelt", "tiger_pelt": "Tiger Pelt", "bear_hide": "Grizzly Hide", "bear_claw": "Grizzly Claw",
         "silverback_fur": "Silverback Fur", "thick_hide": "Thick Hide", "rhino_horn": "Rhino Horn", "hippo_tusk": "Hippo Tusk",
         "croc_scale": "Crocodile Scale", "shark_tooth": "Shark Tooth", "shark_fin": "Shark Fin", "kraken_beak": "Kraken Beak",
         "kraken_ink": "Kraken Ink", "cobra_fang": "Cobra Fang", "venom_gland": "Venom Gland", "scorpion_stinger": "Scorpion Stinger",
         "chitin_plate": "Chitin Plate", "raw_savanna_meat": "Raw Savanna Meat", "savanna_steak": "Savanna Steak",
         "raw_bear_haunch": "Raw Bear Haunch", "roast_bear_haunch": "Roast Bear Haunch", "raw_croc_tail": "Raw Crocodile Tail",
         "grilled_croc_tail": "Grilled Crocodile Tail", "raw_shark_steak": "Raw Shark Steak", "seared_shark_steak": "Seared Shark Steak",
         "raw_tentacle": "Raw Kraken Tentacle", "calamari": "Calamari"}

# ------------------------------------------------------------------ armour sets
HELM = ["................", "................", "....oooooooo....", "...oaaaaaaaao...", "..oabaaaaaaaao..", "..oaaaaaaaaaao..",
        "..oaaooooooaao..", "..oao......oao..", "..oao......oao..", "..ooo......ooo..", "................", "................",
        "................", "................", "................", "................"]
CHEST = ["................", "..ooo......ooo..", ".oaaaoooooooaaao", ".oabaaaaaaaaaaao", ".oaaaaaaaaaaaaao", ".ooooaaaaaaaoooo",
         "....oaaaaaaao...", "....oaaaaaaao...", "....oaaaaaaao...", "....oaaaaaaao...", "....oaaaaaaao...", "....oaaaaaaao...",
         "....ooooooooo...", "................", "................", "................"]
LEGS = ["................", "................", "...oooooooooo...", "...oaaaaaaaao...", "...oabaaaaaaao..", "...oaaaoooaaao..",
        "...oaaao.oaaao..", "...oaaao.oaaao..", "...oaaao.oaaao..", "...oaaao.oaaao..", "...oaaao.oaaao..", "...oaaao.oaaao..",
        "...ooooo.ooooo..", "................", "................", "................"]
BOOTS = ["................", "................", "................", "................", "................", "................",
         "...oooo..oooo...", "...oaao..oaao...", "...oaao..oaao...", "...oaao..oaao...", "..oaaao..oaaao..", ".oabaao..oabaao.",
         ".oooooo..oooooo.", "................", "................", "................"]
PIECES = [("helmet", "leather_helmet", "head", HELM, ["MMM", "M M"]),
          ("chestplate", "leather_chestplate", "chest", CHEST, ["M M", "MMM", "MMM"]),
          ("leggings", "leather_leggings", "legs", LEGS, ["MMM", "M M", "M M"]),
          ("boots", "leather_boots", "feet", BOOTS, ["M M", "M M"])]
DUR = {"helmet": 11, "chestplate": 16, "leggings": 15, "boots": 13}
SETS = {
    # id: (name, material item or tag, base colour, accent, pattern, per-piece armour, toughness, extra modifiers per piece, lore)
    "pride": ("Pridehunter", "#beastsmp:lion_pelts", (210, 160, 70), (120, 72, 32), "mane", (2, 6, 5, 2), 0,
              [("minecraft:attack_damage", 0.5, "add_value")], "Set: +2 attack damage"),
    "stalker": ("Tiger Stalker", f"{NS}:tiger_pelt", (226, 128, 42), (32, 22, 16), "stripes", (2, 6, 5, 2), 0,
                [("minecraft:movement_speed", 0.03, "add_multiplied_base"), ("minecraft:sneaking_speed", 0.08, "add_value")], "Set: +12% speed, faster sneaking"),
    "grizzly": ("Grizzly", "#beastsmp:heavy_furs", (110, 74, 44), (178, 150, 112), "fur", (3, 7, 6, 3), 1,
                [("minecraft:max_health", 2, "add_value")], "Set: +4 hearts"),
    "ironhide": ("Ironhide", f"{NS}:thick_hide", (126, 118, 110), (200, 190, 170), "plates", (3, 8, 6, 3), 2,
                 [("minecraft:knockback_resistance", 0.1, "add_value")], "Set: 40% knockback resistance"),
    "scale": ("Crocscale", f"{NS}:croc_scale", (72, 100, 46), (130, 156, 84), "scales", (2, 6, 5, 2), 0,
              [("minecraft:water_movement_efficiency", 0.1, "add_value"), ("minecraft:oxygen_bonus", 0.5, "add_value")], "Set: swim faster, breathe longer"),
}

def armour_icon(rows, base, accent, pattern, seed):
    rr = []
    for y, r in enumerate(rows):
        s = list(r)
        for x, c in enumerate(s):
            if c != "a": continue
            if pattern == "stripes" and (x + y * 2) % 5 == 0: s[x] = "s"
            if pattern == "scales" and (x + (y % 2)) % 3 == 0: s[x] = "s"
            if pattern == "plates" and y % 3 == 0: s[x] = "s"
            if pattern == "mane" and y <= 4: s[x] = "s"
            if pattern == "fur" and (x * 7 + y * 3) % 11 == 0: s[x] = "s"
        rr.append("".join(s))
    return sprite(rr, {"a": base, "b": mul(base, 1.3), "s": accent}, seed=seed)

def armour_texture(base, accent, pattern, seed, legs_layer):
    """64x32 humanoid armour layout, painted procedurally (fur, stripes, scales, plates)."""
    rng = random.Random(seed)
    im = Image.new("RGBA", (64, 32), (0, 0, 0, 0)); px = im.load()
    def paint(x0, y0, x1, y1):
        for y in range(y0, y1):
            for x in range(x0, x1):
                k = 1 + rng.uniform(-0.08, 0.08)
                c = base
                if pattern == "stripes" and (x + 2 * y) % 7 in (0, 1): c = accent
                if pattern == "scales" and ((x // 2 + y // 2) % 2 == 0) and (x + y) % 2 == 0: c = mix(base, accent, 0.6)
                if pattern == "plates" and y % 4 == 0: c = mul(base, 0.7)
                if pattern == "fur" and rng.random() < 0.18: c = mix(base, accent, 0.5)
                if pattern == "mane" and rng.random() < 0.10: c = mul(base, 1.15)
                px[x, y] = mul(c, k) + (255,)
    if not legs_layer:
        paint(0, 0, 32, 16)                       # helmet (head box)
        if pattern == "mane":                     # a mane ruff on the helmet's sides and back
            for (x0, x1) in ((0, 8), (16, 32)):
                for y in range(8, 16):
                    for x in range(x0, x1):
                        if rng.random() < 0.8: px[x, y] = mul(accent, 1 + rng.uniform(-0.15, 0.15)) + (255,)
        paint(16, 16, 40, 32)                     # chestplate body
        paint(40, 16, 56, 32)                     # chestplate arms
        paint(0, 26, 16, 32)                      # boots (lower legs)
        for x in range(0, 16): px[x, 26] = mul(accent, 0.9) + (255,)
    else:
        paint(16, 26, 40, 32)                     # belt / hips
        paint(0, 16, 16, 30)                      # legs
    return im

def build():
    lang = {}
    for i, m in enumerate(MATERIALS):
        rows, pal = SPR[m]
        save_item(m, sprite(rows, pal, seed=i)); lang[f"item.{NS}.{m}"] = NAMES[m]
    for i, (raw, cooked, shape, praw, pcooked) in enumerate(FOOD):
        save_item(raw, sprite(shape, praw, seed=100 + i)); lang[f"item.{NS}.{raw}"] = NAMES[raw]
        if pcooked: save_item(cooked, sprite(shape, pcooked, seed=200 + i))
        else: save_item(cooked, sprite(*CALAMARI, seed=300))
        lang[f"item.{NS}.{cooked}"] = NAMES[cooked]
    # ---- weapons (item models used through the item_model component)
    W = {
        "venom_fang": (["................", "..............o.", ".............owo", "............owgo", "...........owgo.", "..........owgo..",
                        ".........owgo...", "........owgo....", ".......owgo.....", "...oo.owgo......", "...oddwgo.......", "....oddo........",
                        "...obdddo.......", "..obbo.oo.......", ".obbo...........", "..oo............"],
                       {"w": (236, 236, 224), "g": (130, 220, 80), "d": (40, 60, 30), "b": (90, 60, 36)}),
        "shark_sword": (["................", ".............oo.", "............owwo", "...........owwo.", "..........owwo..", ".........owwwo..",
                         "........owwo.o..", ".......owwo.....", "......owwwo.....", "...o.owwo.o.....", "...ooowo........", "....odo.........",
                         "...obdoo........", "..obbo..........", ".obbo...........", "..oo............"],
                        {"w": (230, 232, 236), "d": (70, 76, 84), "b": (100, 70, 44)}),
        "horn_spear": (["..............oo", ".............owo", "............owwo", "...........owwo.", "..........owdo..", ".........obdo...",
                        "........obbo....", ".......obbo.....", "......obbo......", ".....obbo.......", "....obbo........", "...obbo.........",
                        "..obbo..........", ".obbo...........", ".oo.............", "................"],
                       {"w": (210, 198, 172), "d": (150, 140, 120), "b": (120, 84, 50)}),
        "tusk_maul": (["................", "........ooooo...", ".......owwwwwo..", "......owwwwwwwo.", "......owwwwwwwo.", ".......owwwwwo..",
                       "......obooooo...", ".....obo........", "....obo.........", "...obo..........", "..obo...........", ".obo............",
                       ".oo.............", "................", "................", "................"],
                      {"w": (240, 232, 210), "b": (110, 76, 46)}),
        "grizzly_claws": (["................", "................", "..o...o...o.....", ".owo.owo.owo....", ".owo.owo.owo....", ".owo.owo.owo....",
                           ".owwoowwoowwo...", "..obbbbbbbbbo...", "..obbbbbbbbbo...", "..obbbbbbbbbo...", "...obbbbbbbo....", "....obbbbbo.....",
                           "....odddddo.....", ".....ooooo......", "................", "................"],
                          {"w": (234, 226, 204), "b": (112, 74, 44), "d": (70, 46, 28)}),
        "shark_fin_soup": (["................", "................", "................", ".......o........", "......oao.......", ".....oaaoo......",
                            "..oooooooooooo..", ".obbbbbbbbbbbbo.", ".obsbbbbbbbsbbo.", "..obbbbbbbbbbo..", "..owwwwwwwwwwo..", "...owwwwwwwwo...",
                            "....owwwwwwo....", ".....oooooo.....", "................", "................"],
                           {"a": (98, 112, 128), "b": (176, 190, 150), "s": (230, 236, 210), "w": (130, 92, 56)}),
    }
    for i, (n, (rows, pal)) in enumerate(W.items()):
        save_item(n, sprite(rows, pal, seed=400 + i), handheld=n != "shark_fin_soup")
    # ---- armour sets: icons, equipment assets, textures, recipes
    for si, (sid, (sname, mat, base, accent, pattern, armor, tough, extra, lore)) in enumerate(SETS.items()):
        for pi, (piece, vanilla, slot, rows, pattern_rows) in enumerate(PIECES):
            save_item(f"{sid}_{piece}", armour_icon(rows, base, accent, pattern, si * 10 + pi))
        tex = os.path.join(A, "textures", "entity", "equipment")
        for layer, legs in (("humanoid", False), ("humanoid_leggings", True)):
            p = os.path.join(tex, layer, sid + ".png"); os.makedirs(os.path.dirname(p), exist_ok=True)
            armour_texture(base, accent, pattern, si, legs).save(p)
        jdump(os.path.join(A, "equipment", sid + ".json"),
              {"layers": {"humanoid": [{"texture": f"{NS}:{sid}"}], "humanoid_leggings": [{"texture": f"{NS}:{sid}"}]}})
        for pi, (piece, vanilla, slot, rows, pattern_rows) in enumerate(PIECES):
            mods = [{"type": "minecraft:armor", "id": f"{NS}:{sid}_{piece}_armor", "amount": armor[pi], "operation": "add_value", "slot": slot}]
            if tough: mods.append({"type": "minecraft:armor_toughness", "id": f"{NS}:{sid}_{piece}_tough", "amount": tough, "operation": "add_value", "slot": slot})
            for k, (att, amt, op) in enumerate(extra):
                mods.append({"type": att, "id": f"{NS}:{sid}_{piece}_x{k}", "amount": amt, "operation": op, "slot": slot})
            comps = {"minecraft:item_name": {"translate": f"item.{NS}.{sid}_{piece}"}, "minecraft:item_model": f"{NS}:{sid}_{piece}",
                     "minecraft:equippable": {"slot": slot, "asset_id": f"{NS}:{sid}", "equip_sound": "minecraft:item.armor.equip_leather"},
                     "minecraft:attribute_modifiers": mods, "minecraft:max_damage": DUR[piece] * (25 if tough else 18),
                     "minecraft:rarity": "uncommon", "minecraft:custom_data": {"beastsmp": {"set": sid}},
                     "minecraft:lore": [{"text": lore, "color": "gray", "italic": False}],
                     "minecraft:repairable": {"items": mat}}
            jdump(os.path.join(D, "recipe", f"{sid}_{piece}.json"),
                  {"type": "minecraft:crafting_shaped", "category": "equipment", "pattern": pattern_rows, "key": {"M": mat},
                   "result": {"id": f"minecraft:{vanilla}", "count": 1, "components": comps}})
            lang[f"item.{NS}.{sid}_{piece}"] = f"{sname} {piece.capitalize()}"
    jdump(os.path.join(D, "tags", "item", "lion_pelts.json"), {"values": [f"{NS}:lion_pelt"]})
    jdump(os.path.join(D, "tags", "item", "heavy_furs.json"), {"values": [f"{NS}:bear_hide", f"{NS}:silverback_fur"]})
    # ---- custom enchantments: crafted as books from animal parts, put on ANY weapon / armour (netherite too) in an anvil
    def lin(base, per): return {"type": "minecraft:linear", "base": base, "per_level_above_first": per}
    def ench(name, desc, items, effects, color, slots=("mainhand",), max_level=2, exclusive=None):
        e = {"description": {"text": desc, "color": color}, "supported_items": items, "weight": 1, "max_level": max_level,
             "min_cost": {"base": 99, "per_level_above_first": 0}, "max_cost": {"base": 100, "per_level_above_first": 0},
             "anvil_cost": 4, "slots": list(slots), "effects": effects}
        if exclusive: e["exclusive_set"] = exclusive
        jdump(os.path.join(D, "enchantment", name + ".json"), e)
    def fx(eff, dur, per, amp, to="victim"):
        return {"enchanted": "attacker", "affected": to, "effect": {"type": "minecraft:apply_mob_effect", "to_apply": eff,
                "min_duration": lin(dur, per), "max_duration": lin(dur, per), "min_amplifier": amp, "max_amplifier": amp}}
    def attr(aid, att, base, per, op="add_value"):
        return {"id": f"{NS}:enchantment.{aid}", "attribute": att, "amount": lin(base, per), "operation": op}
    W_ = "#minecraft:enchantable/weapon"
    ONHIT = f"#{NS}:exclusive_set/on_hit"
    E = {  # id: (name, colour, book ingredients, writer)
        "venom": ("Venom", "dark_green", ["cobra_fang", "venom_gland", "venom_gland"],
                  lambda: ench("venom", "Venom", W_, {"minecraft:post_attack": [fx("minecraft:poison", 4, 3, 1)]}, "dark_green", exclusive=ONHIT)),
        "bleed": ("Serrated", "dark_red", ["shark_tooth", "shark_tooth", "shark_tooth"],
                  lambda: ench("bleed", "Serrated", W_, {"minecraft:post_attack": [fx("minecraft:wither", 3, 2, 0)]}, "dark_red", exclusive=ONHIT)),
        "abyss": ("Abyssal Grip", "dark_purple", ["kraken_beak", "kraken_ink", "kraken_ink"],
                  lambda: ench("abyss", "Abyssal Grip", W_, {"minecraft:post_attack": [fx("minecraft:slowness", 2, 1, 2), fx("minecraft:darkness", 3, 1, 0)]}, "dark_purple", exclusive=ONHIT)),
        "maul": ("Bone Breaker", "gold", ["hippo_tusk", "hippo_tusk"],
                 lambda: ench("maul", "Bone Breaker", W_, {"minecraft:post_attack": [fx("minecraft:weakness", 3, 2, 0), fx("minecraft:slowness", 2, 1, 1)]}, "gold", exclusive=ONHIT)),
        "predator": ("Predator", "gold", ["lion_pelt", "raw_savanna_meat", "raw_savanna_meat"],
                     lambda: ench("predator", "Predator", W_, {"minecraft:post_attack": [fx("minecraft:regeneration", 2, 1, 0, to="attacker")]}, "gold", exclusive=ONHIT)),
        "rending": ("Rending", "red", ["bear_claw", "bear_claw", "bear_claw"],
                    lambda: ench("rending", "Rending", "#minecraft:enchantable/sharp_weapon", {"minecraft:damage": [{"effect": {"type": "minecraft:add", "value": lin(2.0, 1.5)}}]},
                                 "red", exclusive="#minecraft:exclusive_set/damage")),
        "goring": ("Goring", "white", ["rhino_horn"],
                   lambda: ench("goring", "Goring", "#minecraft:enchantable/melee_weapon", {"minecraft:knockback": [{"effect": {"type": "minecraft:add", "value": lin(1.0, 1.0)}}]}, "white")),
        "stinger": ("Stinger", "gold", ["scorpion_stinger", "scorpion_stinger"],
                    lambda: ench("stinger", "Stinger", ["minecraft:bow", "minecraft:crossbow"],
                                 {"minecraft:post_attack": [fx("minecraft:poison", 4, 2, 1), fx("minecraft:slowness", 3, 1, 1)]}, "gold")),
        "thick_skin": ("Thick Skin", "gray", ["thick_hide", "thick_hide", "thick_hide"],
                       lambda: ench("thick_skin", "Thick Skin", "#minecraft:enchantable/armor",
                                    {"minecraft:damage_protection": [{"effect": {"type": "minecraft:add", "value": lin(2, 2)},
                                     "requirements": {"type": "minecraft:damage_source_properties", "predicate": {"tags": [{"expected": False, "id": "#minecraft:bypasses_invulnerability"}]}}}]}, "gray",
                                    slots=("armor",), exclusive="#minecraft:exclusive_set/armor")),
        "vigor": ("Grizzly Vigor", "gold", ["bear_hide", "bear_hide", "roast_bear_haunch"],
                  lambda: ench("vigor", "Grizzly Vigor", "#minecraft:enchantable/chest_armor",
                               {"minecraft:attributes": [attr("vigor", "minecraft:max_health", 4, 2)]}, "gold", slots=("chest",))),
        "might": ("Silverback Might", "gray", ["silverback_fur", "silverback_fur", "silverback_fur"],
                  lambda: ench("might", "Silverback Might", "#minecraft:enchantable/leg_armor",
                               {"minecraft:attributes": [attr("might_kb", "minecraft:knockback_resistance", 0.2, 0.15),
                                                         attr("might_atk", "minecraft:attack_knockback", 0.5, 0.5)]}, "gray", slots=("legs",))),
        "prowl": ("Prowl", "gold", ["tiger_pelt", "tiger_pelt"],
                  lambda: ench("prowl", "Prowl", "#minecraft:enchantable/foot_armor",
                               {"minecraft:attributes": [attr("prowl", "minecraft:movement_speed", 0.08, 0.06, "add_multiplied_base")]}, "gold", slots=("feet",))),
        "croc_skin": ("Swamp Stride", "dark_green", ["croc_scale", "croc_scale", "croc_scale"],
                      lambda: ench("croc_skin", "Swamp Stride", "#minecraft:enchantable/leg_armor",
                                   {"minecraft:attributes": [attr("croc", "minecraft:water_movement_efficiency", 0.33, 0.33)]}, "dark_green", slots=("legs",))),
        "gills": ("Kraken Gills", "dark_aqua", ["kraken_ink", "shark_fin"],
                  lambda: ench("gills", "Kraken Gills", "#minecraft:enchantable/head_armor",
                               {"minecraft:attributes": [attr("gills", "minecraft:oxygen_bonus", 2, 2),
                                                         attr("gills_mine", "minecraft:submerged_mining_speed", 0.5, 0.5)]}, "dark_aqua", slots=("head",))),
    }
    for eid, (nm, col, ings, write) in E.items():
        write()
        jdump(os.path.join(D, "recipe", f"book_{eid}.json"), {
            "type": "minecraft:crafting_shapeless", "category": "misc", "ingredients": ["minecraft:book"] + [f"{NS}:{i}" for i in ings],
            "result": {"id": "minecraft:enchanted_book", "count": 1, "components": {"minecraft:stored_enchantments": {f"{NS}:{eid}": 1}}}})
    jdump(os.path.join(D, "tags", "enchantment", "exclusive_set", "on_hit.json"),
          {"values": [f"{NS}:{e}" for e in ("venom", "bleed", "abyss", "maul", "predator")]})
    jdump(os.path.join(OUT, "data", "minecraft", "tags", "enchantment", "exclusive_set", "damage.json"), {"replace": False, "values": [f"{NS}:rending"]})
    jdump(os.path.join(OUT, "data", "minecraft", "tags", "enchantment", "exclusive_set", "armor.json"), {"replace": False, "values": [f"{NS}:thick_skin"]})
    # ---- weapon recipes (vanilla bases + components)
    def weapon(rid, vanilla, pattern, key, name, color, model, dmg, spd, enchants, lore, extra=None, count=1):
        comps = {"minecraft:item_name": {"text": name, "color": color}, "minecraft:rarity": "rare",
                 "minecraft:custom_data": {"beastsmp": {"weapon": rid}}, "minecraft:lore": [{"text": lore, "color": "gray", "italic": False}]}
        if model: comps["minecraft:item_model"] = f"{NS}:{model}"
        if dmg is not None:
            comps["minecraft:attribute_modifiers"] = [
                {"type": "minecraft:attack_damage", "id": "minecraft:base_attack_damage", "amount": dmg, "operation": "add_value", "slot": "mainhand"},
                {"type": "minecraft:attack_speed", "id": "minecraft:base_attack_speed", "amount": spd, "operation": "add_value", "slot": "mainhand"}]
        if enchants: comps["minecraft:enchantments"] = enchants
        if extra: comps.update(extra)
        r = {"type": "minecraft:crafting_shaped", "category": "equipment", "pattern": pattern, "key": key,
             "result": {"id": f"minecraft:{vanilla}", "count": count, "components": comps}}
        jdump(os.path.join(D, "recipe", rid + ".json"), r)
    S = "minecraft:stick"
    weapon("venom_fang", "iron_sword", ["  F", " V ", "S  "], {"F": f"{NS}:cobra_fang", "V": f"{NS}:venom_gland", "S": S},
           "Venom Fang", "dark_green", "venom_fang", 5, -1.8, {f"{NS}:venom": 1}, "Fast. Every cut poisons.")
    weapon("shark_sword", "iron_sword", [" T ", " T ", " S "], {"T": f"{NS}:shark_tooth", "S": S},
           "Serrated Shark Sword", "white", "shark_sword", 6.5, -2.4, {f"{NS}:bleed": 1}, "Every cut bleeds (withers).")
    weapon("horn_spear", "iron_spear", ["  H", " S ", "S  "], {"H": f"{NS}:rhino_horn", "S": S},
           "Horn Spear", "white", "horn_spear", None, None, {"minecraft:knockback": 2, "minecraft:sharpness": 2}, "Charges like a rhino.")
    weapon("tusk_maul", "iron_axe", ["TIT", " S ", " S "], {"T": f"{NS}:hippo_tusk", "I": "minecraft:iron_block", "S": S},
           "Tusk Maul", "gold", "tusk_maul", 11, -3.3, {f"{NS}:maul": 1, "minecraft:knockback": 1}, "Slow and crushing.")
    weapon("grizzly_claws", "iron_sword", ["CCC", "LHL"], {"C": f"{NS}:bear_claw", "L": "minecraft:leather", "H": f"{NS}:bear_hide"},
           "Grizzly Claws", "gold", "grizzly_claws", 4.5, -1.2, {"minecraft:sweeping_edge": 3}, "Rake everything around you.")
    weapon("abyssal_trident", "trident", ["IBI", "IPI", " P "], {"I": f"{NS}:kraken_ink", "B": f"{NS}:kraken_beak", "P": "minecraft:prismarine_shard"},
           "Abyssal Trident", "dark_purple", None, None, None, {f"{NS}:abyss": 1, "minecraft:impaling": 3, "minecraft:loyalty": 3},
           "Torn from the Kraken's maw.")
    weapon("chitin_shield", "shield", ["CIC", "CCC", " C "], {"C": f"{NS}:chitin_plate", "I": "minecraft:iron_ingot"},
           "Chitin Shield", "gold", None, None, None, None, "Twice as tough as wood.", extra={"minecraft:max_damage": 900})
    # stinger arrows
    jdump(os.path.join(D, "recipe", "stinger_arrows.json"), {
        "type": "minecraft:crafting_shaped", "category": "equipment", "pattern": ["AAA", "ASA", "AAA"],
        "key": {"A": "minecraft:arrow", "S": f"{NS}:scorpion_stinger"},
        "result": {"id": "minecraft:tipped_arrow", "count": 8, "components": {
            "minecraft:item_name": {"text": "Stinger Arrow", "color": "gold"},
            "minecraft:potion_contents": {"custom_color": 13542464, "custom_effects": [
                {"id": "minecraft:poison", "duration": 100, "amplifier": 1}, {"id": "minecraft:slowness", "duration": 100, "amplifier": 1}]}}}})
    # ---- food: cooking + specials
    for raw, cooked, *_r in FOOD:
        for typ, t in (("smelting", 200), ("smoking", 100), ("campfire_cooking", 600)):
            jdump(os.path.join(D, "recipe", f"{cooked}_{typ}.json"), {"type": f"minecraft:{typ}", "category": "food",
                  "ingredient": f"{NS}:{raw}", "result": {"id": f"{NS}:{cooked}"}, "experience": 0.35, "cookingtime": t})
    jdump(os.path.join(D, "recipe", "shark_fin_soup.json"), {
        "type": "minecraft:crafting_shapeless", "category": "misc",
        "ingredients": ["minecraft:bowl", f"{NS}:shark_fin", "minecraft:dried_kelp", "minecraft:brown_mushroom"],
        "result": {"id": "minecraft:suspicious_stew", "count": 1, "components": {
            "minecraft:item_name": {"text": "Shark Fin Soup", "color": "aqua"}, "minecraft:item_model": f"{NS}:shark_fin_soup",
            "minecraft:suspicious_stew_effects": [{"id": "minecraft:water_breathing", "duration": 1800}, {"id": "minecraft:dolphins_grace", "duration": 600}],
            "minecraft:lore": [{"text": "Water breathing 90 s, Dolphin's Grace 30 s", "color": "gray", "italic": False}]}}})
    jdump(os.path.join(D, "recipe", "ink_night_vision.json"), {
        "type": "minecraft:crafting_shapeless", "category": "misc", "ingredients": ["minecraft:glass_bottle", f"{NS}:kraken_ink", f"{NS}:kraken_ink"],
        "result": {"id": "minecraft:potion", "count": 1, "components": {
            "minecraft:item_name": {"text": "Abyssal Draught", "color": "dark_purple"},
            "minecraft:potion_contents": {"custom_color": 3412040, "custom_effects": [
                {"id": "minecraft:night_vision", "duration": 9600}, {"id": "minecraft:water_breathing", "duration": 4800}]}}}})
    jdump(os.path.join(D, "recipe", "ink_to_dye.json"), {"type": "minecraft:crafting_shapeless", "category": "misc",
          "ingredients": [f"{NS}:kraken_ink"], "result": {"id": "minecraft:black_dye", "count": 3}})
    jdump(os.path.join(D, "recipe", "hide_to_leather.json"), {"type": "minecraft:crafting_shapeless", "category": "misc",
          "ingredients": [f"{NS}:thick_hide"], "result": {"id": "minecraft:leather", "count": 3}})
    # lang
    lp = os.path.join(A, "lang", "en_us.json")
    cur = json.load(open(lp)) if os.path.exists(lp) else {}
    cur.update(lang); cur["itemGroup.beastsmp.beasts"] = "Beast SMP"
    jdump(lp, cur)
    # recipe book: unlock everything once
    rids = sorted(f[:-5] for f in os.listdir(os.path.join(D, "recipe")))
    jdump(os.path.join(D, "advancement", "recipes", "all.json"), {"criteria": {"c": {"trigger": "minecraft:tick"}},
          "rewards": {"recipes": [f"{NS}:{r}" for r in rids]}})
    print(len(MATERIALS), "materials,", len(FOOD) * 2, "foods,", len(SETS), "armour sets,", len(rids), "recipes")

if __name__ == "__main__":
    build()
