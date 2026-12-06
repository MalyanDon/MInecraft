# Stage D: Moon mobs. exec()'d by build_moon.py after stage_c (shares fn/jdump/recipe/OUT/CAN_COMP/COMP/ITEM/...).
# Everything lives inside _stage_d() so no helper names leak into the shared namespace.
# Each mob = an invisible vanilla base (AI + hitbox) carrying a multi-part block_display rig as passengers.
# Hooks to wire (parent): moon:mob/load (load), moon:mob/tick (every tick), moon:mob/second (once a second),
#   moon:mob/player (as + at each player on the Moon, once a second), moon:mob/suit_rate (inside temp/tick right
#   after #rate is computed: insulated suit pieces slow heating/freezing further).

def _stage_d():
    import json as _j, math as _m

    def q(x): return f"{round(x, 3)}f"
    # ------------------------------------------------------------------ rig definitions
    # part = (block_state, (sx,sy,sz), (cx,cy,cz) centre relative to the mob's feet (world blocks, rig faces +z),
    #         pose-B translation delta or None, extra flags: "glow" full-bright)
    def P(b, s, c, d=None, glow=False): return (b, s, c, d, glow)
    G = True
    RIGS = {}
    # Regolith Mite: fist-sized grey beetle, black shell, red eyes, scuttling legs
    RIGS["mite"] = [P("minecraft:polished_blackstone", (0.46, 0.2, 0.56), (0, 0.2, 0)),
                    P("minecraft:gray_concrete", (0.36, 0.1, 0.5), (0, 0.11, 0)),
                    P("minecraft:gray_concrete", (0.28, 0.16, 0.2), (0, 0.16, 0.36), (0, 0.02, 0.02)),
                    P("minecraft:red_concrete", (0.06, 0.06, 0.03), (0.08, 0.2, 0.47), glow=G),
                    P("minecraft:red_concrete", (0.06, 0.06, 0.03), (-0.08, 0.2, 0.47), glow=G),
                    P("minecraft:black_concrete", (0.03, 0.03, 0.22), (0.07, 0.22, 0.56), (0.02, 0.03, 0)),
                    P("minecraft:black_concrete", (0.03, 0.03, 0.22), (-0.07, 0.22, 0.56), (-0.02, 0.03, 0))] + [
                    P("minecraft:light_gray_concrete", (0.62, 0.04, 0.05), (0, 0.06, z), (0, 0, 0.06 if i % 2 else -0.06)) for i, z in enumerate((-0.17, 0.03, 0.22))]
    # Moon Crawler: pale six-legged lizard, glowing cyan eyes, long tail
    RIGS["crawler"] = [P("minecraft:calcite", (0.62, 0.34, 1.15), (0, 0.48, 0), (0, 0.04, 0)),
                       P("minecraft:white_concrete_powder", (0.5, 0.06, 1.0), (0, 0.67, 0)),
                       P("minecraft:calcite", (0.46, 0.3, 0.46), (0, 0.55, 0.76), (0, 0.05, 0.03)),
                       P("minecraft:light_gray_concrete", (0.4, 0.08, 0.36), (0, 0.38, 0.85), (0, -0.07, 0.02)),
                       P("minecraft:cyan_concrete", (0.08, 0.06, 0.03), (0.13, 0.64, 0.99), glow=G),
                       P("minecraft:cyan_concrete", (0.08, 0.06, 0.03), (-0.13, 0.64, 0.99), glow=G),
                       P("minecraft:calcite", (0.32, 0.22, 0.55), (0, 0.45, -0.82), (0.06, 0, 0)),
                       P("minecraft:calcite", (0.18, 0.14, 0.5), (0, 0.42, -1.3), (0.14, 0.02, 0))] + [
                       P("minecraft:light_gray_concrete", (0.7, 0.1, 0.12), (sx * 0.5, 0.33, z), (0, 0.1 if (i + (sx > 0)) % 2 else -0.04, 0))
                       for i, z in enumerate((-0.38, 0.05, 0.46)) for sx in (1, -1)]
    # Lunar Stalker: tall thin shadow with white pinprick eyes and a ragged cloak (only visible up close)
    RIGS["stalker"] = [P("minecraft:black_concrete", (0.44, 0.9, 0.24), (0, 1.38, 0)),
                       P("minecraft:black_concrete", (0.34, 0.42, 0.34), (0, 2.06, 0.02), (0, 0, 0.04)),
                       P("minecraft:white_concrete", (0.06, 0.04, 0.02), (0.08, 2.1, 0.2), glow=G),
                       P("minecraft:white_concrete", (0.06, 0.04, 0.02), (-0.08, 2.1, 0.2), glow=G),
                       P("minecraft:black_concrete", (0.11, 1.05, 0.11), (0.31, 1.22, 0), (0, 0, 0.16)),
                       P("minecraft:black_concrete", (0.11, 1.05, 0.11), (-0.31, 1.22, 0), (0, 0, -0.16)),
                       P("minecraft:black_concrete", (0.13, 0.95, 0.13), (0.11, 0.47, 0), (0, 0, -0.1)),
                       P("minecraft:black_concrete", (0.13, 0.95, 0.13), (-0.11, 0.47, 0), (0, 0, 0.1)),
                       P("minecraft:black_stained_glass", (0.62, 1.0, 0.04), (0, 1.25, -0.16), (0, 0, -0.05))]
    # Void Drifter: glowing jellyfish bell with trailing tentacles
    RIGS["drifter"] = [P("minecraft:light_blue_stained_glass", (1.0, 0.55, 1.0), (0, 0.45, 0), (0, 0.06, 0), glow=G),
                       P("minecraft:sea_lantern", (0.5, 0.28, 0.5), (0, 0.42, 0), (0, 0.05, 0), glow=G),
                       P("minecraft:purple_stained_glass", (1.14, 0.1, 1.14), (0, 0.16, 0), (0, 0.1, 0), glow=G)] + [
                       P("minecraft:magenta_stained_glass", (0.06, 1.25, 0.06), (0.32 * _m.cos(a), -0.5, 0.32 * _m.sin(a)), (0, 0.18 if i % 2 else 0.06, 0), glow=G)
                       for i, a in enumerate([k * 2 * _m.pi / 5 for k in range(5)])]
    # Crystal Golem: amethyst body, calcite head, crystal shoulders, budding-amethyst fists
    RIGS["golem"] = [P("minecraft:amethyst_block", (1.3, 1.1, 0.9), (0, 1.55, 0)),
                     P("minecraft:calcite", (0.62, 0.5, 0.6), (0, 2.35, 0.1), (0, 0, 0.06)),
                     P("minecraft:light_blue_concrete", (0.38, 0.08, 0.04), (0, 2.4, 0.41), glow=G),
                     P("minecraft:amethyst_cluster", (0.8, 0.8, 0.8), (0.62, 2.25, 0)),
                     P("minecraft:amethyst_cluster", (0.8, 0.8, 0.8), (-0.62, 2.25, 0)),
                     P("minecraft:budding_amethyst", (0.45, 1.25, 0.45), (0.92, 1.15, 0.05), (0, 0.55, 0.3)),
                     P("minecraft:budding_amethyst", (0.45, 1.25, 0.45), (-0.92, 1.15, 0.05), (0, 0.55, 0.3)),
                     P("minecraft:calcite", (0.46, 0.95, 0.5), (0.34, 0.48, 0), (0, 0, 0.12)),
                     P("minecraft:calcite", (0.46, 0.95, 0.5), (-0.34, 0.48, 0), (0, 0, -0.12))]
    # Mooncalf: huge segmented pale worm-beast (H.G. Wells), slow and gentle
    RIGS["mooncalf"] = [P("minecraft:pink_terracotta", (1.2, 1.1, 1.0), (0, 0.85, 1.25), (0, 0.08, 0)),
                        P("minecraft:brown_terracotta", (0.7, 0.3, 0.1), (0, 0.55, 1.78)),
                        P("minecraft:black_concrete", (0.1, 0.1, 0.04), (0.38, 1.12, 1.76)),
                        P("minecraft:black_concrete", (0.1, 0.1, 0.04), (-0.38, 1.12, 1.76)),
                        P("minecraft:white_terracotta", (1.4, 1.3, 0.95), (0, 0.85, 0.35), (0, -0.06, 0)),
                        P("minecraft:pink_terracotta", (1.35, 1.25, 0.9), (0, 0.8, -0.55), (0, 0.08, 0)),
                        P("minecraft:white_terracotta", (1.15, 1.05, 0.85), (0, 0.7, -1.4), (0, -0.06, 0)),
                        P("minecraft:pink_terracotta", (0.85, 0.75, 0.75), (0, 0.55, -2.15), (0.08, 0.06, 0)),
                        P("minecraft:white_terracotta", (0.5, 0.45, 0.55), (0, 0.4, -2.75), (0.16, 0, 0))]
    # Selenites (insect-folk of the lunar hives): green carapace, compound eyes, antennae
    def selenite(main, belly, extra):
        return [P(main, (0.5, 0.6, 0.32), (0, 1.25, 0)),
                P(belly, (0.44, 0.5, 0.55), (0, 0.85, -0.3), (0, 0.04, -0.03)),
                P(main, (0.36, 0.34, 0.36), (0, 1.75, 0.06), (0, 0, 0.04)),
                P("minecraft:red_concrete", (0.12, 0.12, 0.05), (0.12, 1.8, 0.24), glow=G),
                P("minecraft:red_concrete", (0.12, 0.12, 0.05), (-0.12, 1.8, 0.24), glow=G),
                P("minecraft:black_concrete", (0.03, 0.35, 0.03), (0.1, 2.08, 0.15), (0.04, 0, 0.03)),
                P("minecraft:black_concrete", (0.03, 0.35, 0.03), (-0.1, 2.08, 0.15), (-0.04, 0, 0.03)),
                P(belly, (0.1, 0.7, 0.1), (0.32, 1.15, 0.05), (0, 0, 0.14)),
                P(belly, (0.1, 0.7, 0.1), (-0.32, 1.15, 0.05), (0, 0, -0.14)),
                P(belly, (0.08, 0.5, 0.08), (0.27, 0.95, 0.12), (0, 0.06, 0.1)),
                P(belly, (0.08, 0.5, 0.08), (-0.27, 0.95, 0.12), (0, 0.06, -0.1)),
                P(main, (0.12, 0.8, 0.12), (0.12, 0.4, 0), (0, 0, -0.1)),
                P(main, (0.12, 0.8, 0.12), (-0.12, 0.4, 0), (0, 0, 0.1))] + extra
    RIGS["selenite"] = selenite("minecraft:green_concrete", "minecraft:green_terracotta",
                                [P("minecraft:iron_block", (0.05, 1.7, 0.05), (0.38, 1.1, 0.2), (0, 0, 0.25)),
                                 P("minecraft:light_gray_concrete", (0.1, 0.25, 0.04), (0.38, 2.05, 0.2), (0, 0, 0.25))])
    RIGS["spitter"] = selenite("minecraft:lime_terracotta", "minecraft:yellow_terracotta",
                               [P("minecraft:lime_stained_glass", (0.55, 0.55, 0.5), (0, 1.15, -0.45), (0, 0.04, -0.05), glow=G),
                                P("minecraft:slime_block", (0.3, 0.3, 0.28), (0, 1.15, -0.45), glow=G)])
    RIGS["brute"] = [(b, tuple(v * 1.45 for v in s), tuple(v * 1.45 for v in c), tuple(v * 1.45 for v in d) if d else None, g) for b, s, c, d, g in
                     selenite("minecraft:black_terracotta", "minecraft:green_terracotta",
                              [P("minecraft:black_terracotta", (0.13, 0.6, 0.13), (0.38, 1.35, 0.1), (0, 0.15, 0.15)),
                               P("minecraft:black_terracotta", (0.13, 0.6, 0.13), (-0.38, 1.35, 0.1), (0, 0.15, 0.15)),
                               P("minecraft:polished_blackstone", (0.62, 0.2, 0.36), (0, 1.58, 0.0))])]
    # Mining Drone: hovering robot with glass dome, red eye, four rotor arms
    RIGS["mdrone"] = [P("minecraft:iron_block", (0.6, 0.36, 0.6), (0, 1.0, 0), (0, 0.05, 0)),
                      P("minecraft:light_blue_stained_glass", (0.38, 0.24, 0.38), (0, 1.27, 0), (0, 0.05, 0), glow=G),
                      P("minecraft:redstone_block", (0.16, 0.12, 0.04), (0, 1.0, 0.31), (0, 0.05, 0), glow=G),
                      P("minecraft:black_concrete", (0.2, 0.08, 0.2), (0, 0.78, 0), (0, 0.05, 0))] + [
                      P("minecraft:iron_block", (0.05, 0.05, 0.45), (0.38 * sx, 1.08, 0.38 * sz), (0, 0.05, 0)) for sx, sz in ((1, 1), (1, -1), (-1, 1), (-1, -1))] + [
                      P("minecraft:white_carpet", (0.42, 0.06, 0.42), (0.45 * sx, 1.16, 0.45 * sz), (0, 0.05, 0)) for sx, sz in ((1, 1), (1, -1), (-1, 1), (-1, -1))]
    # Sentry Turret: armoured housing on a plate, black barrel, red sensor (swivels to face you)
    RIGS["turret"] = [P("minecraft:polished_deepslate", (1.0, 0.25, 1.0), (0, 0.13, 0)),
                      P("minecraft:iron_block", (0.78, 0.5, 0.78), (0, 0.55, 0)),
                      P("minecraft:gray_concrete", (0.86, 0.12, 0.86), (0, 0.84, 0)),
                      P("minecraft:black_concrete", (0.18, 0.18, 0.75), (0, 0.6, 0.6), (0, 0, -0.18)),
                      P("minecraft:redstone_block", (0.3, 0.1, 0.04), (0, 0.72, 0.4), glow=G)]
    # Mutated Miner: torn orange suit, cracked helmet, green growths
    RIGS["miner"] = [P("minecraft:orange_concrete", (0.5, 0.65, 0.28), (0, 1.15, 0), (0, -0.03, 0.03)),
                     P("minecraft:white_stained_glass", (0.44, 0.44, 0.44), (0, 1.72, 0.03), (0, -0.04, 0.06)),
                     P("minecraft:green_terracotta", (0.3, 0.3, 0.3), (0, 1.7, 0.03), (0, -0.04, 0.06)),
                     P("minecraft:moss_block", (0.22, 0.22, 0.2), (0.16, 1.4, -0.12)),
                     P("minecraft:sculk", (0.3, 0.2, 0.2), (-0.1, 0.95, 0.1)),
                     P("minecraft:orange_concrete", (0.15, 0.7, 0.15), (0.33, 1.1, 0.12), (0, 0.05, 0.2)),
                     P("minecraft:green_terracotta", (0.15, 0.7, 0.15), (-0.33, 1.1, 0.12), (0, 0.05, 0.2)),
                     P("minecraft:gray_concrete", (0.17, 0.82, 0.17), (0.12, 0.41, 0), (0, 0, -0.12)),
                     P("minecraft:gray_concrete", (0.17, 0.82, 0.17), (-0.12, 0.41, 0), (0, 0, 0.12)),
                     P("minecraft:yellow_concrete", (0.5, 0.06, 0.29), (0, 1.0, 0))]
    # Citadel Sentinel: ancient armoured guard, dark prismarine plates, glowing visor
    RIGS["sentinel"] = [P("minecraft:dark_prismarine", (0.62, 0.8, 0.36), (0, 1.55, 0)),
                        P("minecraft:prismarine_bricks", (0.7, 0.18, 0.4), (0, 1.95, 0)),
                        P("minecraft:dark_prismarine", (0.42, 0.46, 0.42), (0, 2.27, 0.02), (0, 0, 0.03)),
                        P("minecraft:sea_lantern", (0.34, 0.06, 0.04), (0, 2.3, 0.24), glow=G),
                        P("minecraft:prismarine_bricks", (0.16, 0.86, 0.16), (0.42, 1.45, 0.05), (0, 0, 0.18)),
                        P("minecraft:prismarine_bricks", (0.16, 0.86, 0.16), (-0.42, 1.45, 0.05), (0, 0, -0.18)),
                        P("minecraft:dark_prismarine", (0.2, 1.05, 0.2), (0.15, 0.53, 0), (0, 0, -0.12)),
                        P("minecraft:dark_prismarine", (0.2, 1.05, 0.2), (-0.15, 0.53, 0), (0, 0, 0.12)),
                        P("minecraft:cyan_concrete", (0.64, 0.05, 0.37), (0, 1.25, 0), glow=G)]
    # Phase Wraith: hooded translucent robe, magenta eyes, wispy tail
    RIGS["wraith"] = [P("minecraft:purple_stained_glass", (0.7, 1.0, 0.5), (0, 0.9, 0), (0, 0.08, 0), glow=G),
                      P("minecraft:magenta_stained_glass", (0.45, 0.6, 0.35), (0, 0.15, -0.05), (0.06, 0.1, 0), glow=G),
                      P("minecraft:black_concrete", (0.46, 0.46, 0.46), (0, 1.62, 0), (0, 0.08, 0)),
                      P("minecraft:purple_stained_glass", (0.56, 0.5, 0.56), (0, 1.66, -0.03), (0, 0.08, 0), glow=G),
                      P("minecraft:magenta_concrete", (0.08, 0.06, 0.02), (0.1, 1.64, 0.24), (0, 0.08, 0), glow=G),
                      P("minecraft:magenta_concrete", (0.08, 0.06, 0.02), (-0.1, 1.64, 0.24), (0, 0.08, 0), glow=G),
                      P("minecraft:purple_stained_glass", (0.12, 0.8, 0.12), (0.4, 1.0, 0.1), (0, 0.1, 0.12), glow=G),
                      P("minecraft:purple_stained_glass", (0.12, 0.8, 0.12), (-0.4, 1.0, 0.1), (0, 0.1, 0.12), glow=G)]

    # ------------------------------------------------------------------ base mobs
    # kind: (entity, scale, hp, attack, speed, attach height (passenger point, world blocks), name, colour, extra NBT)
    BASE = {
        "mite": ("silverfish", 0.8, 6, 1.5, 0.3, 0.24, "Regolith Mite", "gray", ""),
        "crawler": ("spider", 1.0, 24, 4, 0.32, 0.77, "Moon Crawler", "white", ""),
        "stalker": ("husk", 1.15, 40, 7, 0.3, 2.24, "Lunar Stalker", "dark_gray", ",IsBaby:0b,CanPickUpLoot:0b"),
        "drifter": ("phantom", 1.0, 20, 4, 0.0, 0.5, "Void Drifter", "light_purple", ",size:0"),
        "golem": ("ravager", 1.0, 80, 9, 0.28, 2.2, "Crystal Golem", "light_purple", ""),
        "mooncalf": ("sniffer", 1.4, 60, 0, 0.12, 2.45, "Mooncalf", "white", ""),
        "selenite": ("husk", 1.0, 30, 5, 0.27, 1.95, "Selenite Drone", "green", ",IsBaby:0b,CanPickUpLoot:0b"),
        "spitter": ("witch", 1.0, 24, 2, 0.25, 1.95, "Selenite Spitter", "yellow", ",CanPickUpLoot:0b"),
        "brute": ("vindicator", 1.45, 90, 12, 0.3, 2.83, "Selenite Brute", "dark_green", ",CanPickUpLoot:0b"),
        "mdrone": ("blaze", 0.9, 30, 4, 0.23, 1.62, "Mining Drone", "gray", ""),
        "turret": ("shulker", 1.0, 40, 4, 0.0, 1.0, "Sentry Turret", "red", ""),
        "miner": ("husk", 1.0, 34, 6, 0.26, 1.95, "Mutated Miner", "gold", ",IsBaby:0b,CanPickUpLoot:0b"),
        "sentinel": ("wither_skeleton", 1.25, 60, 10, 0.27, 3.0, "Citadel Sentinel", "aqua", ",CanPickUpLoot:0b"),
        "wraith": ("vex", 1.6, 50, 7, 0.0, 1.28, "Phase Wraith", "dark_purple", ""),
    }
    O2_DRAINERS = ("drifter", "wraith")
    VIEW = {"stalker": 0.12}                # near-invisible until close
    ROT_SKIP = ("turret",)                  # turrets swivel to face their target instead

    def part_nbt(kind, i, p, attach):
        b, s, c, d, glow = p
        t = (c[0] - s[0] / 2, c[1] - attach - s[1] / 2, c[2] - s[2] / 2)
        tags = f'"moon.dpart","moon.dp.{kind}.{i}"' + (f',"moon.dcore","moon.dk.{kind}"' if i == 0 else "")
        nbt = (f'{{id:"minecraft:block_display",Tags:[{tags}],block_state:"{b}",interpolation_duration:5,teleport_duration:1,'
               f'transformation:{{left_rotation:[0f,0f,0f,1f],right_rotation:[0f,0f,0f,1f],translation:[{q(t[0])},{q(t[1])},{q(t[2])}],scale:[{q(s[0])},{q(s[1])},{q(s[2])}]}}')
        if glow: nbt += ",brightness:{block:15,sky:15}"
        if kind in VIEW: nbt += f",view_range:{VIEW[kind]}f"
        return nbt + "}"
    def pose_tr(p, attach, delta):
        b, s, c, d, glow = p
        dx, dy, dz = delta if delta else (0, 0, 0)
        return f"[{q(c[0] - s[0] / 2 + dx)},{q(c[1] - attach - s[1] / 2 + dy)},{q(c[2] - s[2] / 2 + dz)}]"

    # ------------------------------------------------------------------ spawn functions
    for kind, (ent, sc, hp, atk, spd, att, name, col, extra) in BASE.items():
        rig = RIGS[kind]
        attrs = [f'{{id:"minecraft:scale",base:{sc}d}}', f'{{id:"minecraft:max_health",base:{hp}d}}', '{id:"minecraft:follow_range",base:32d}']
        if atk: attrs.append(f'{{id:"minecraft:attack_damage",base:{atk}d}}')
        if spd: attrs.append(f'{{id:"minecraft:movement_speed",base:{spd}d}}')
        tags = f'"moon.mob","moon.mob.{kind}"' + (',"moon.odrain"' if kind in O2_DRAINERS else "")
        effects = '{id:"minecraft:invisibility",duration:-1,amplifier:0b,show_particles:0b}'
        if ent in ("phantom", "spider", "silverfish", "ravager", "blaze", "vex"):
            effects += ',{id:"minecraft:fire_resistance",duration:-1,amplifier:0b,show_particles:0b}'
        passengers = ",".join(part_nbt(kind, i, p, att) for i, p in enumerate(rig))
        fn(f"mob/{kind}/spawn", f"""
# {name}: invisible {ent} (AI + hitbox) carrying a {len(rig)}-part display rig
summon minecraft:{ent} ~ ~ ~ {{Tags:[{tags}],CustomName:{{text:"{name}",color:"{col}"}},Silent:1b,Health:{hp}f,attributes:[{",".join(attrs)}],active_effects:[{effects}],Passengers:[{passengers}]{extra}}}
""")

    # ------------------------------------------------------------------ animation (2 poses, every 6 ticks), facing, cleanup
    anim_a, anim_b = [], []
    for kind, (ent, sc, hp, atk, spd, att, name, col, extra) in BASE.items():
        moving = [(i, p) for i, p in enumerate(RIGS[kind]) if p[3]]
        if not moving: continue
        la = [f"execute as @e[type=minecraft:block_display,tag=moon.dp.{kind}.{i}] run data merge entity @s {{start_interpolation:0,transformation:{{translation:{pose_tr(p, att, None)}}}}}" for i, p in moving]
        lb = [f"execute as @e[type=minecraft:block_display,tag=moon.dp.{kind}.{i}] run data merge entity @s {{start_interpolation:0,transformation:{{translation:{pose_tr(p, att, p[3])}}}}}" for i, p in moving]
        fn(f"mob/{kind}/pose_a", "\n".join(la)); fn(f"mob/{kind}/pose_b", "\n".join(lb))
        anim_a.append(f"execute if entity @e[type=minecraft:{ent},tag=moon.mob.{kind},limit=1] run function moon:mob/{kind}/pose_a")
        anim_b.append(f"execute if entity @e[type=minecraft:{ent},tag=moon.mob.{kind},limit=1] run function moon:mob/{kind}/pose_b")
    fn("mob/anim_a", "\n".join(anim_a)); fn("mob/anim_b", "\n".join(anim_b))

    fn("mob/load", """
scoreboard objectives add moon.d dummy
scoreboard objectives add moon.dage dummy
scoreboard objectives add moon.dcd dummy
scoreboard objectives add moon.dgc dummy
scoreboard objectives add moon.ddmg minecraft.custom:minecraft.damage_taken
scoreboard objectives add moon.dhe minecraft.mined:minecraft.amethyst_cluster
""")
    fn("mob/tick", f"""
# every tick: rigs face where their mob faces, turrets swivel, projectiles fly, oxygen drains, animation
execute if entity @e[tag=moon.mob,limit=1] run function moon:mob/tick_mobs
execute as @e[type=minecraft:item_display,tag=moon.dbolt] at @s run function moon:mob/bolt/fly
execute as @a[scores={{moon.ddmg=1..}}] at @s if dimension moon:moon if entity @e[tag=moon.odrain,distance=..3.5] run function moon:mob/o2drain
scoreboard players set @a[scores={{moon.ddmg=1..}}] moon.ddmg 0
execute as @a[scores={{moon.dhe=1..}}] at @s if dimension moon:moon run function moon:mob/golem/woken
scoreboard players set @a[scores={{moon.dhe=1..}}] moon.dhe 0
""")
    fn("mob/tick_mobs", f"""
execute as @e[tag=moon.mob,tag=!moon.mob.turret] rotated as @s on passengers run rotate @s ~ 0
execute as @e[type=minecraft:shulker,tag=moon.mob.turret] at @s if entity @a[distance=..20,gamemode=!spectator] facing entity @p[distance=..20,gamemode=!spectator] eyes on passengers run rotate @s ~ 0
scoreboard players add #da moon.d 1
execute if score #da moon.d matches 6 run function moon:mob/anim_b
execute if score #da moon.d matches 12.. run function moon:mob/anim_a
execute if score #da moon.d matches 12.. run scoreboard players set #da moon.d 0
scoreboard players operation #dc moon.d = #da moon.d
scoreboard players set #c3 moon.d 3
scoreboard players operation #dc moon.d %= #c3 moon.d
execute if score #dc moon.d matches 0 as @e[type=minecraft:block_display,tag=moon.dpart] unless function moon:mob/hasveh at @s run function moon:mob/orphan
""")
    fn("mob/hasveh", "execute on vehicle run return 1\nreturn 0")

    # ------------------------------------------------------------------ death: effects, loot, bestiary, purge vanilla drops
    DEATH_FX = {
        "mite": 'particle minecraft:block{block_state:"minecraft:gray_concrete_powder"} ~ ~0.2 ~ 0.3 0.2 0.3 0 25\nplaysound minecraft:entity.silverfish.death hostile @a[distance=..16] ~ ~ ~ 0.8 0.7',
        "crawler": 'particle minecraft:block{block_state:"minecraft:calcite"} ~ ~0.5 ~ 0.5 0.3 0.8 0 40\nplaysound minecraft:entity.spider.death hostile @a[distance=..16] ~ ~ ~ 1 0.6',
        "stalker": "particle minecraft:large_smoke ~ ~1.2 ~ 0.3 0.8 0.3 0.02 40\nparticle minecraft:sculk_soul ~ ~1.5 ~ 0.2 0.4 0.2 0.02 8\nplaysound minecraft:entity.warden.death hostile @a[distance=..20] ~ ~ ~ 0.6 1.6",
        "drifter": "particle minecraft:glow ~ ~0.3 ~ 0.6 0.6 0.6 0 30\nparticle minecraft:end_rod ~ ~0.3 ~ 0.4 0.4 0.4 0.03 15\nplaysound minecraft:block.amethyst_block.chime hostile @a[distance=..20] ~ ~ ~ 1 0.5",
        "golem": 'particle minecraft:block{block_state:"minecraft:amethyst_block"} ~ ~1.5 ~ 0.8 1 0.8 0 80\nplaysound minecraft:block.amethyst_cluster.break hostile @a[distance=..24] ~ ~ ~ 2 0.5\nplaysound minecraft:entity.ravager.death hostile @a[distance=..24] ~ ~ ~ 1 0.7',
        "mooncalf": 'particle minecraft:block{block_state:"minecraft:pink_terracotta"} ~ ~1 ~ 1 0.6 1.5 0 50\nplaysound minecraft:entity.sniffer.death neutral @a[distance=..20] ~ ~ ~ 1 0.6',
        "selenite": "particle minecraft:item_slime ~ ~1 ~ 0.3 0.6 0.3 0 25\nplaysound minecraft:entity.silverfish.death hostile @a[distance=..16] ~ ~ ~ 1 0.5",
        "spitter": "particle minecraft:item_slime ~ ~1 ~ 0.4 0.6 0.4 0 40\nparticle minecraft:witch ~ ~1 ~ 0.3 0.5 0.3 0 15\nplaysound minecraft:block.slime_block.break hostile @a[distance=..16] ~ ~ ~ 1 0.6",
        "brute": 'particle minecraft:block{block_state:"minecraft:black_terracotta"} ~ ~1.5 ~ 0.6 1 0.6 0 60\nplaysound minecraft:entity.ravager.death hostile @a[distance=..24] ~ ~ ~ 1 1.3',
        "mdrone": "particle minecraft:explosion ~ ~1 ~ 0 0 0 0 1\nparticle minecraft:electric_spark ~ ~1 ~ 0.4 0.4 0.4 0.3 25\nparticle minecraft:large_smoke ~ ~1 ~ 0.2 0.2 0.2 0.02 10\nplaysound minecraft:entity.generic.explode hostile @a[distance=..24] ~ ~ ~ 0.6 1.6",
        "turret": "particle minecraft:electric_spark ~ ~0.7 ~ 0.4 0.3 0.4 0.3 30\nparticle minecraft:large_smoke ~ ~0.7 ~ 0.3 0.3 0.3 0.02 12\nplaysound minecraft:block.iron_door.close hostile @a[distance=..20] ~ ~ ~ 1 0.5",
        "miner": "particle minecraft:poof ~ ~1 ~ 0.3 0.6 0.3 0.02 15\nparticle minecraft:spore_blossom_air ~ ~1 ~ 0.3 0.6 0.3 0 15\nplaysound minecraft:entity.husk.death hostile @a[distance=..16] ~ ~ ~ 1 0.7",
        "sentinel": "particle minecraft:electric_spark ~ ~1.8 ~ 0.4 1 0.4 0.2 30\nparticle minecraft:end_rod ~ ~1.8 ~ 0.3 0.8 0.3 0.05 15\nplaysound minecraft:block.beacon.deactivate hostile @a[distance=..24] ~ ~ ~ 1 0.8",
        "wraith": "particle minecraft:reverse_portal ~ ~1 ~ 0.4 0.8 0.4 0.3 60\nparticle minecraft:portal ~ ~1 ~ 0.4 0.8 0.4 0.5 40\nplaysound minecraft:entity.vex.death hostile @a[distance=..20] ~ ~ ~ 1 0.5",
    }
    fn("mob/orphan", "\n".join([f"execute if entity @s[tag=moon.dcore,tag=moon.dk.{k}] run function moon:mob/{k}/died" for k in BASE] + ["kill @s"]))
    for k in BASE:
        fn(f"mob/{k}/died", f"""
# at the core rig part of a {BASE[k][6]} whose body just died
{DEATH_FX[k]}
execute as @e[type=minecraft:item,distance=..3] if items entity @s contents #moon:mob_purge run kill @s
loot spawn ~ ~0.5 ~ loot moon:mob/{k}
advancement grant @p[distance=..24,gamemode=!spectator] only moon:mob/{k}
""")
    jdump("moon/tags/item/mob_purge.json", {"values": ["minecraft:string", "minecraft:spider_eye", "minecraft:rotten_flesh", "minecraft:phantom_membrane",
          "minecraft:saddle", "minecraft:glass_bottle", "minecraft:stick", "minecraft:sugar", "minecraft:redstone", "minecraft:glowstone_dust",
          "minecraft:gunpowder", "minecraft:emerald", "minecraft:blaze_rod", "minecraft:shulker_shell", "minecraft:coal", "minecraft:bone",
          "minecraft:wither_skeleton_skull", "minecraft:iron_axe", "minecraft:stone_sword", "minecraft:iron_ingot", "minecraft:carrot",
          "minecraft:potato", "minecraft:arrow", "minecraft:potion", "minecraft:moss_block"]})

    # ------------------------------------------------------------------ drops / items (unique bases nobody can get in survival)
    def comp(model, name, color, key, lore, extra=None):
        c = {"minecraft:item_model": f"minecraft:{model}", "minecraft:item_name": {"text": name, "color": color}, "minecraft:max_stack_size": 64,
             "minecraft:custom_data": {"moon": {key: True}}, "minecraft:lore": [{"text": lore, "color": "gray", "italic": False}]}
        if extra: c.update(extra)
        return c
    DROP = {
        "chitin": ("frogspawn", comp("turtle_scute", "Regolith Chitin", "gray", "chitin", "Hard shell plate from a Regolith Mite")),
        "hide": ("debug_stick", comp("rabbit_hide", "Crawler Hide", "white", "hide", "Insulating skin of a Moon Crawler")),
        "essence": ("petrified_oak_slab", comp("ender_eye", "Void Essence", "dark_purple", "essence", "Condensed shadow. It is cold to the touch.")),
        "gel": ("light", comp("slime_ball", "Drifter Gel", "light_purple", "gel", "Holds oxygen like a sponge. 2 gel + bottle = canister",
                              {"minecraft:enchantment_glint_override": True})),
        "gland": ("structure_void", comp("fermented_spider_eye", "Selenite Acid Gland", "yellow", "gland", "Burns through metal")),
        "meat": ("cooked_beef", comp("cooked_beef", "Mooncalf Meat", "gold", "mcmeat", "Dried in the vacuum. Very filling.",
                                      {"minecraft:food": {"nutrition": 10, "saturation": 14.0}, "minecraft:max_stack_size": 64})),
    }
    def ent(item_key, w=1, lo=1, hi=1, chance=None):
        base, c = DROP[item_key] if item_key in DROP else (None, None)
        e = {"type": "minecraft:item", "name": f"minecraft:{base}", "weight": w}
        mods = []
        if hi > 1: mods.append({"type": "minecraft:set_count", "count": {"type": "minecraft:uniform", "min": lo, "max": hi}})
        mods.append({"type": "minecraft:set_components", "components": c})
        e["modifier"] = mods[0] if len(mods) == 1 else {"type": "minecraft:sequence", "functions": mods}
        return e
    def vent(item, w=1, lo=1, hi=1, comps=None):
        e = {"type": "minecraft:item", "name": f"minecraft:{item}", "weight": w}
        mods = []
        if hi > 1: mods.append({"type": "minecraft:set_count", "count": {"type": "minecraft:uniform", "min": lo, "max": hi}})
        if comps: mods.append({"type": "minecraft:set_components", "components": comps})
        if mods: e["modifier"] = mods[0] if len(mods) == 1 else {"type": "minecraft:sequence", "functions": mods}
        return e
    def pool(entries, rolls=1, empty=0):
        if empty: entries = entries + [{"type": "minecraft:empty", "weight": empty}]
        return {"rolls": rolls, "entries": entries}
    he3 = vent("jigsaw", 1, 1, 1, COMP["he3"]); met = vent("test_block", 1, 1, 2, COMP["meteorite"]); can = vent("command_block", 1, 1, 1, CAN_COMP)
    LOOT = {
        "mite": [pool([ent("chitin", 1, 1, 2)], 1, 1)],
        "crawler": [pool([ent("hide", 1, 1, 2)]), pool([ent("chitin")], 1, 3)],
        "stalker": [pool([ent("essence", 1, 1, 2)]), pool([vent("ender_pearl")], 1, 4)],
        "drifter": [pool([ent("gel", 1, 1, 3)])],
        "golem": [pool([he3], 1, 2), pool([vent("amethyst_shard", 1, 4, 10)]), pool([vent("calcite", 1, 2, 6)])],
        "mooncalf": [pool([ent("meat", 1, 2, 4)]), pool([vent("leather", 1, 2, 5)])],
        "selenite": [pool([ent("chitin", 1, 1, 2)]), pool([vent("gold_nugget", 1, 3, 9)], 1, 1)],
        "spitter": [pool([ent("gland")], 1, 1), pool([ent("chitin")], 1, 2)],
        "brute": [pool([ent("chitin", 1, 2, 4)]), pool([vent("gold_ingot", 1, 1, 3)]), pool([ent("gland")], 1, 2)],
        "mdrone": [pool([vent("redstone", 2, 2, 6), vent("copper_ingot", 2, 1, 4), vent("iron_nugget", 2, 3, 9)]), pool([met], 1, 6)],
        "turret": [pool([vent("iron_nugget", 1, 4, 12), vent("redstone", 1, 2, 5)]), pool([vent("observer")], 1, 5)],
        "miner": [pool([vent("gold_nugget", 2, 2, 8), vent("bread", 1, 1, 2), vent("torch", 1, 2, 6)]), pool([can], 1, 4)],
        "sentinel": [pool([vent("prismarine_crystals", 1, 2, 6), vent("prismarine_shard", 1, 2, 5)]), pool([he3], 1, 3)],
        "wraith": [pool([ent("essence", 1, 1, 3)]), pool([ent("gel")], 1, 2)],
    }
    for k, pools in LOOT.items():
        jdump(f"moon/loot_table/mob/{k}.json", {"type": "minecraft:entity", "pools": pools})

    # recipes: Insulated Suit (smithing: template Crawler Hide, addition Regolith Chitin) and Gel Canister
    INS = [("insulated_chest", "leather_chestplate", "chest", "Insulated Suit Torso", 8), ("insulated_legs", "leather_leggings", "legs", "Insulated Suit Leggings", 6),
           ("insulated_boots", "leather_boots", "feet", "Insulated Suit Boots", 3)]
    rec = []
    for key, base, slot, name, arm in INS:
        recipe(key, {"type": "minecraft:smithing_transform", "template": "minecraft:debug_stick", "base": f"minecraft:{base}", "addition": "minecraft:frogspawn",
                     "result": {"id": f"minecraft:{base}", "count": 1, "components": {
                         "minecraft:item_name": {"text": name, "color": "white"}, "minecraft:rarity": "rare", "minecraft:dyed_color": 14540253,
                         "minecraft:custom_data": {"moon": {"suit": True, "insul": True}},
                         "minecraft:attribute_modifiers": [{"type": "minecraft:armor", "id": f"moon:insul_{slot}", "amount": arm, "operation": "add_value", "slot": slot},
                                                           {"type": "minecraft:armor_toughness", "id": f"moon:insul_t_{slot}", "amount": 1, "operation": "add_value", "slot": slot}],
                         "minecraft:lore": [{"text": "Insulated with Crawler Hide and Regolith Chitin:", "color": "gray", "italic": False},
                                            {"text": "heats and freezes slower, even when not complete", "color": "gray", "italic": False}],
                         "minecraft:tooltip_display": {"hidden_components": ["minecraft:dyed_color"]}}}})
        rec.append(key)
    recipe("gel_canister", {"type": "minecraft:crafting_shapeless", "category": "misc", "ingredients": ["minecraft:light", "minecraft:light", "minecraft:glass_bottle"],
                            "result": {"id": "minecraft:command_block", "count": 1, "components": CAN_COMP}})
    rec.append("gel_canister")
    recipe("void_lantern", {"type": "minecraft:crafting_shaped", "category": "misc", "pattern": ["IEI", "EGE", "IEI"],
                            "key": {"I": "minecraft:iron_nugget", "E": "minecraft:petrified_oak_slab", "G": "minecraft:glowstone"},
                            "result": {"id": "minecraft:soul_lantern", "count": 2, "components": {"minecraft:item_name": {"text": "Void Lantern", "color": "dark_purple"},
                                       "minecraft:lore": [{"text": "Lunar Stalkers burn in torchlight", "color": "gray", "italic": False}]}}})
    rec.append("void_lantern")
    _ap = os.path.join(OUT, "data/moon/advancement/recipes.json"); _a = _j.load(open(_ap))
    _a["rewards"]["recipes"] += [f"moon:{r}" for r in rec]
    _j.dump(_a, open(_ap, "w"), indent=1)
    fn("mob/suit_rate", """
# called inside temp/tick right after #rate is set: each insulated piece worn slows heating/freezing by 1 more
execute if items entity @s armor.chest *[minecraft:custom_data~{moon:{insul:1b}}] run scoreboard players remove #rate moon 1
execute if items entity @s armor.legs *[minecraft:custom_data~{moon:{insul:1b}}] run scoreboard players remove #rate moon 1
execute if items entity @s armor.feet *[minecraft:custom_data~{moon:{insul:1b}}] run scoreboard players remove #rate moon 1
execute if score #rate moon matches ..-1 run scoreboard players set #rate moon 0
""")

    # ------------------------------------------------------------------ behaviours (once a second)
    fn("mob/second", """
execute unless entity @e[tag=moon.mob,limit=1] run return 0
execute as @e[tag=moon.mob] at @s unless entity @a[distance=..80] run function moon:mob/despawn
execute as @e[type=minecraft:spider,tag=moon.mob.crawler] at @s if entity @a[distance=4..12,gamemode=!creative,gamemode=!spectator] if predicate {type:"minecraft:random_chance",chance:0.35} run function moon:mob/crawler/pounce
execute as @e[type=minecraft:husk,tag=moon.mob.stalker] at @s run function moon:mob/stalker/light
execute as @e[type=minecraft:ravager,tag=moon.mob.golem] at @s if entity @a[distance=..5,gamemode=!creative,gamemode=!spectator] if predicate {type:"minecraft:random_chance",chance:0.4} run function moon:mob/golem/slam
execute as @e[type=minecraft:witch,tag=moon.mob.spitter] at @s if entity @a[distance=3..16,gamemode=!creative,gamemode=!spectator] if predicate {type:"minecraft:random_chance",chance:0.5} run function moon:mob/bolt/shoot_acid
execute as @e[type=minecraft:vindicator,tag=moon.mob.brute] at @s if entity @a[distance=..2.8,gamemode=!creative,gamemode=!spectator] if predicate {type:"minecraft:random_chance",chance:0.35} run function moon:mob/brute/throw
execute as @e[type=minecraft:blaze,tag=moon.mob.mdrone] at @s if entity @a[distance=..18,gamemode=!creative,gamemode=!spectator] if predicate {type:"minecraft:random_chance",chance:0.45} run function moon:mob/bolt/shoot_laser
execute as @e[type=minecraft:vex,tag=moon.mob.wraith] at @s if entity @a[distance=..16,gamemode=!creative,gamemode=!spectator] if predicate {type:"minecraft:random_chance",chance:0.25} run function moon:mob/wraith/blink
execute as @e[type=minecraft:sniffer,tag=moon.mob.mooncalf] at @s if predicate {type:"minecraft:random_chance",chance:0.05} run playsound minecraft:entity.sniffer.idle neutral @a[distance=..24] ~ ~ ~ 1 0.5
""")
    fn("mob/despawn", """
execute on passengers run kill @s
tp @s ~ -400 ~
kill @s
""")
    # Crawler pounce: launches itself at you; in low gravity that's a long, floating leap
    fn("mob/crawler/pounce", """
execute facing entity @p[distance=..12,gamemode=!creative,gamemode=!spectator] feet positioned 0.0 0.0 0.0 positioned ^ ^ ^1.05 run summon minecraft:marker ~ ~0.45 ~ {Tags:["moon.dvec"]}
data modify entity @s Motion set from entity @e[type=minecraft:marker,tag=moon.dvec,limit=1] Pos
kill @e[type=minecraft:marker,tag=moon.dvec]
playsound minecraft:entity.spider.ambient hostile @a[distance=..16] ~ ~ ~ 1 0.5
""")
    # Stalker: dissolves in sunlight (lunar day, open sky) and torchlight (bright light under a roof)
    jdump("moon/predicate/mob_bright.json", {"type": "minecraft:location_check", "predicate": {"light": {"light": {"min": 11}}}})
    fn("mob/stalker/light", """
execute if score #day moon matches 1 if predicate moon:sky run return run function moon:mob/stalker/burn
execute unless predicate moon:sky if predicate moon:mob_bright run function moon:mob/stalker/burn
""")
    fn("mob/stalker/burn", """
damage @s 4 minecraft:in_fire
particle minecraft:large_smoke ~ ~1.4 ~ 0.25 0.6 0.25 0.02 10
playsound minecraft:block.fire.extinguish hostile @a[distance=..12] ~ ~ ~ 0.6 1.5
""")
    # Crystal Golem: ground slam (wind burst flings you in low gravity) + crystal shards in a ring
    fn("mob/golem/slam", """
playsound minecraft:entity.ravager.roar hostile @a[distance=..24] ~ ~ ~ 1 0.7
playsound minecraft:block.amethyst_cluster.break hostile @a[distance=..24] ~ ~ ~ 1.5 0.6
particle minecraft:block{block_state:"minecraft:amethyst_block"} ~ ~0.3 ~ 2 0.2 2 0 80
execute as @a[distance=..5,gamemode=!creative,gamemode=!spectator] run damage @s 6 minecraft:mob_attack by @n[type=minecraft:ravager,tag=moon.mob.golem]
summon minecraft:breeze_wind_charge ~ ~0.2 ~ {Motion:[0.0d,-1.0d,0.0d]}
execute rotated 0 0 run function moon:mob/bolt/shard_ring
""")
    fn("mob/bolt/shard_ring", "\n".join(
        f"execute rotated {a} 0 positioned ^ ^1.6 ^1 summon minecraft:item_display run function moon:mob/bolt/init_shard" for a in range(0, 360, 45)))
    fn("mob/bolt/init_shard", """
data merge entity @s {Tags:["moon.dbolt","moon.db.shard"],item:{id:"minecraft:amethyst_shard",count:1},teleport_duration:1,brightness:{block:15,sky:15},transformation:{left_rotation:[0f,0f,0f,1f],right_rotation:[0f,0f,0f,1f],translation:[0f,0f,0f],scale:[0.7f,0.7f,0.7f]}}
rotate @s ~ ~
""")
    fn("mob/golem/woken", """
# as a player who just broke a Helium-3 crystal cluster: wake a guardian (one per area, 90 s per-player cooldown)
execute if score @s moon.dgc matches 1.. run return 0
execute if entity @e[type=minecraft:ravager,tag=moon.mob.golem,distance=..40] run return 0
scoreboard players set @s moon.dgc 90
tellraw @s {text:"The crystals hum... something in the crater is waking up.",color:"light_purple",italic:true}
playsound minecraft:block.amethyst_block.resonate hostile @s ~ ~ ~ 1.5 0.5
execute store result storage moon:mob dx int 1 run random value -8..8
execute store result storage moon:mob dz int 1 run random value -8..8
function moon:mob/golem/woken_at with storage moon:mob
""")
    fn("mob/golem/woken_at", """
$execute positioned ~$(dx) ~ ~$(dz) positioned over motion_blocking run function moon:mob/golem/spawn
""")
    # Brute: grabs and hurls you (a wind burst under your feet; low gravity does the rest)
    fn("mob/brute/throw", """
execute as @p[distance=..2.8,gamemode=!creative,gamemode=!spectator] at @s run summon minecraft:wind_charge ~ ~-0.3 ~ {Motion:[0.0d,-1.0d,0.0d]}
execute as @p[distance=..2.8,gamemode=!creative,gamemode=!spectator] run damage @s 6 minecraft:mob_attack by @n[type=minecraft:vindicator,tag=moon.mob.brute]
playsound minecraft:entity.ravager.attack hostile @a[distance=..16] ~ ~ ~ 1 1.4
""")
    # Wraith: phases behind you
    fn("mob/wraith/blink", """
particle minecraft:reverse_portal ~ ~1 ~ 0.3 0.6 0.3 0.2 25
execute at @p[distance=..16,gamemode=!creative,gamemode=!spectator] rotated as @p[distance=..1] positioned ^ ^ ^-2.5 if block ~ ~ ~ #minecraft:air if block ~ ~1 ~ #minecraft:air run tp @s ~ ~ ~ facing entity @p[distance=..4] eyes
playsound minecraft:entity.enderman.teleport hostile @a[distance=..16] ~ ~ ~ 1 0.6
""")
    # oxygen theft (Void Drifter sting, Phase Wraith touch)
    fn("mob/o2drain", """
scoreboard players remove @s moon.o2 20
execute if score @s moon.o2 matches ..0 run scoreboard players set @s moon.o2 0
particle minecraft:bubble_pop ~ ~1.6 ~ 0.3 0.3 0.3 0.05 20
title @s actionbar {text:"Your oxygen is being drained! (-20 s)",color:"aqua",bold:true}
playsound minecraft:block.bubble_column.whirlpool_inside hostile @s ~ ~ ~ 0.8 1.6
""")
    # projectiles: acid (eats armour), laser, crystal shard
    jdump("moon/item_modifier/mob_acid.json", {"type": "minecraft:set_damage", "damage": -0.04, "add": True})
    fn("mob/bolt/shoot_acid", """
execute anchored eyes positioned ^ ^ ^0.8 facing entity @p[distance=..16,gamemode=!creative,gamemode=!spectator] eyes summon minecraft:item_display run function moon:mob/bolt/init_acid
playsound minecraft:entity.llama.spit hostile @a[distance=..16] ~ ~ ~ 1 0.6
""")
    fn("mob/bolt/init_acid", """
data merge entity @s {Tags:["moon.dbolt","moon.db.acid"],item:{id:"minecraft:slime_ball",count:1},teleport_duration:1,brightness:{block:15,sky:15},transformation:{left_rotation:[0f,0f,0f,1f],right_rotation:[0f,0f,0f,1f],translation:[0f,0f,0f],scale:[0.6f,0.6f,0.6f]}}
rotate @s ~ ~
""")
    fn("mob/bolt/shoot_laser", """
execute positioned ~ ~0.9 ~ facing entity @p[distance=..18,gamemode=!creative,gamemode=!spectator] eyes positioned ^ ^ ^0.7 summon minecraft:item_display run function moon:mob/bolt/init_laser
playsound minecraft:block.beacon.power_select hostile @a[distance=..20] ~ ~ ~ 0.6 2
""")
    fn("mob/bolt/init_laser", """
data merge entity @s {Tags:["moon.dbolt","moon.db.laser"],item:{id:"minecraft:redstone_torch",count:1},teleport_duration:1,brightness:{block:15,sky:15},transformation:{left_rotation:[0f,0f,0f,1f],right_rotation:[0f,0f,0f,1f],translation:[0f,0f,0f],scale:[0.5f,0.5f,0.9f]}}
rotate @s ~ ~
""")
    fn("mob/bolt/fly", """
# as a projectile, every tick: move 1.1 blocks forward, hit a player or a wall, expire after 1.5 s
tp @s ^ ^ ^1.1
scoreboard players add @s moon.dage 1
execute if entity @s[tag=moon.db.acid] run particle minecraft:item_slime ~ ~ ~ 0.05 0.05 0.05 0 2
execute if entity @s[tag=moon.db.laser] run particle minecraft:dust{color:[1.0,0.1,0.1],scale:1.0} ~ ~ ~ 0 0 0 0 2
execute if entity @s[tag=moon.db.shard] run particle minecraft:end_rod ~ ~ ~ 0 0 0 0 1
execute if entity @a[distance=..1.4,gamemode=!creative,gamemode=!spectator] run return run function moon:mob/bolt/hit
execute unless block ~ ~ ~ #minecraft:air run return run kill @s
execute if score @s moon.dage matches 30.. run kill @s
""")
    fn("mob/bolt/hit", """
execute if entity @s[tag=moon.db.acid] as @a[distance=..1.6,gamemode=!creative,gamemode=!spectator] run function moon:mob/bolt/acid_hit
execute if entity @s[tag=moon.db.laser] as @a[distance=..1.6,gamemode=!creative,gamemode=!spectator] run damage @s 5 minecraft:magic
execute if entity @s[tag=moon.db.shard] as @a[distance=..1.6,gamemode=!creative,gamemode=!spectator] run function moon:mob/bolt/shard_hit
kill @s
""")
    fn("mob/bolt/acid_hit", """
damage @s 3 minecraft:magic
item modify entity @s armor.head moon:mob_acid
item modify entity @s armor.chest moon:mob_acid
item modify entity @s armor.legs moon:mob_acid
item modify entity @s armor.feet moon:mob_acid
particle minecraft:item_slime ~ ~1 ~ 0.3 0.5 0.3 0 15
playsound minecraft:block.lava.extinguish hostile @s ~ ~ ~ 0.8 1.6
title @s actionbar {text:"Acid! Your armour is corroding",color:"yellow"}
""")
    fn("mob/bolt/shard_hit", """
damage @s 4 minecraft:magic
effect give @s minecraft:slowness 2 1
particle minecraft:end_rod ~ ~1 ~ 0.2 0.4 0.2 0.05 8
""")

    # ------------------------------------------------------------------ natural spawning (as + at each player on the Moon, once a second)
    fn("mob/player", """
scoreboard players remove @s[scores={moon.dgc=1..}] moon.dgc 1
execute if entity @s[gamemode=spectator] run return 0
execute if entity @e[type=minecraft:marker,tag=moon.outpost,distance=..90] run return 0
execute if function moon:outpost/inside run return 0
execute store result score #dn moon.d if entity @e[tag=moon.mob,distance=..48]
execute if score #dn moon.d matches 8.. run return 0
execute if predicate moon:sky run return run function moon:mob/nat_surface
execute if entity @s[y=-64,dy=100] run function moon:mob/nat_cave
""")
    fn("mob/nat_surface", """
# open sky. Night: mite swarms, stalkers, drifters. Day: the odd drifter over the craters.
execute if score #day moon matches 0 if predicate {type:"minecraft:random_chance",chance:0.025} run return run function moon:mob/try_surface {kind:"mite_swarm"}
execute if score #day moon matches 0 if predicate {type:"minecraft:random_chance",chance:0.012} run return run function moon:mob/try_surface {kind:"stalker"}
execute if score #day moon matches 0 if predicate {type:"minecraft:random_chance",chance:0.015} run return run function moon:mob/try_air {kind:"drifter"}
execute if score #day moon matches 1 if predicate {type:"minecraft:random_chance",chance:0.004} run return run function moon:mob/try_air {kind:"drifter"}
execute if predicate {type:"minecraft:random_chance",chance:0.004} run function moon:mob/try_surface {kind:"crawler"}
""")
    fn("mob/nat_cave", """
# under a roof below y=36 (caves, lava tubes): crawlers, the odd mite pack, rare mooncalf herds deep down
execute if predicate {type:"minecraft:random_chance",chance:0.02} run return run function moon:mob/try_cave {kind:"crawler"}
execute if predicate {type:"minecraft:random_chance",chance:0.006} run return run function moon:mob/try_cave {kind:"mite_swarm"}
execute if entity @s[y=-64,dy=84] if predicate {type:"minecraft:random_chance",chance:0.004} run function moon:mob/try_cave {kind:"mooncalf_herd"}
""")
    fn("mob/try_surface", """
execute store result storage moon:mob dx int 1 run random value -24..24
execute store result storage moon:mob dz int 1 run random value -24..24
$data modify storage moon:mob kind set value "$(kind)"
function moon:mob/try_surface_at with storage moon:mob
""")
    fn("mob/try_surface_at", """
$execute positioned ~$(dx) ~ ~$(dz) positioned over motion_blocking if block ~ ~-1 ~ #moon:regolith unless entity @a[distance=..9] unless entity @e[type=minecraft:marker,tag=moon.outpost,distance=..90] run function moon:mob/$(kind)/spawn
""")
    fn("mob/try_air", """
execute store result storage moon:mob dx int 1 run random value -20..20
execute store result storage moon:mob dz int 1 run random value -20..20
$data modify storage moon:mob kind set value "$(kind)"
function moon:mob/try_air_at with storage moon:mob
""")
    fn("mob/try_air_at", """
$execute positioned ~$(dx) ~ ~$(dz) positioned over motion_blocking positioned ~ ~14 ~ if block ~ ~ ~ #minecraft:air unless entity @e[type=minecraft:marker,tag=moon.outpost,distance=..90] run function moon:mob/$(kind)/spawn
""")
    jdump("moon/predicate/mob_dark.json", {"type": "minecraft:location_check", "predicate": {"light": {"light": {"max": 7}}}})
    fn("mob/try_cave", """
execute store result storage moon:mob dx int 1 run random value -16..16
execute store result storage moon:mob dy int 1 run random value -4..4
execute store result storage moon:mob dz int 1 run random value -16..16
$data modify storage moon:mob kind set value "$(kind)"
function moon:mob/try_cave_at with storage moon:mob
""")
    fn("mob/try_cave_at", """
$execute positioned ~$(dx) ~$(dy) ~$(dz) align y if block ~ ~ ~ #minecraft:air if block ~ ~1 ~ #minecraft:air if block ~ ~2 ~ #minecraft:air unless block ~ ~-1 ~ #minecraft:air unless predicate moon:sky_at if predicate moon:mob_dark unless entity @a[distance=..8] run function moon:mob/$(kind)/spawn
""")
    jdump("moon/predicate/sky_at.json", {"type": "minecraft:location_check", "predicate": {"can_see_sky": True}})
    fn("mob/mite_swarm/spawn", """
# a swarm bursts out of the regolith
particle minecraft:block{block_state:"minecraft:light_gray_concrete_powder"} ~ ~0.3 ~ 1.2 0.3 1.2 0 60
playsound minecraft:entity.silverfish.ambient hostile @a[distance=..24] ~ ~ ~ 1.5 0.6
function moon:mob/mite/spawn
function moon:mob/mite/spawn
function moon:mob/mite/spawn
execute positioned ~1 ~ ~ run function moon:mob/mite/spawn
execute if predicate {type:"minecraft:random_chance",chance:0.6} positioned ~-1 ~ ~1 run function moon:mob/mite/spawn
execute if predicate {type:"minecraft:random_chance",chance:0.5} positioned ~ ~ ~-1 run function moon:mob/mite/spawn
execute if predicate {type:"minecraft:random_chance",chance:0.4} positioned ~1 ~ ~1 run function moon:mob/mite/spawn
""")
    fn("mob/mooncalf_herd/spawn", "function moon:mob/mooncalf/spawn\nexecute if predicate {type:\"minecraft:random_chance\",chance:0.5} positioned ~3 ~ ~2 run function moon:mob/mooncalf/spawn")

    # ------------------------------------------------------------------ structure API (spawn a themed group here; capped per area)
    def group(name, cap_tags, parts, note):
        lines = [f"# {note}", f"execute if entity @e[tag=moon.mob,{cap_tags},distance=..24] run return 0"]
        for kind, dx, dz, chance in parts:
            pre = f'execute if predicate {{type:"minecraft:random_chance",chance:{chance}}} ' if chance < 1 else "execute "
            lines.append(f"{pre}positioned ~{dx} ~ ~{dz} run function moon:mob/{kind}/spawn")
        fn(f"mob/area_spawn/{name}", "\n".join(lines))
    group("hive", "tag=moon.mob.selenite", [("selenite", 0, 0, 1), ("selenite", 2, 1, 1), ("selenite", -2, 1, 0.7), ("spitter", 0, -3, 1), ("spitter", 3, -2, 0.5), ("brute", 0, 3, 0.35)],
          "Selenite Hive room: 2-3 drones, 1-2 spitters, sometimes a brute")
    group("hive_throne", "tag=moon.mob.brute", [("brute", 2, 0, 1), ("brute", -2, 0, 1), ("spitter", 0, 3, 1), ("spitter", 0, -3, 1)],
          "Grand Lunar's guard: 2 brutes + 2 spitters")
    group("mine", "tag=moon.mob.miner", [("miner", 0, 0, 1), ("miner", 2, -1, 1), ("miner", -2, 1, 0.6), ("mdrone", 0, 2, 0.6)],
          "Abandoned mine tunnel: 2-3 mutated miners (+ a drone)")
    group("mine_vent", "tag=moon.mob.miner", [("miner", 0, 0, 1), ("miner", 1, 0, 1), ("miner", 0, 1, 0.5)],
          "Vent ambush: miners burst out (blinds nearby players briefly)")
    fn("mob/area_spawn/mine_vent", FILES["mob/area_spawn/mine_vent"] + "\nparticle minecraft:large_smoke ~ ~0.5 ~ 0.6 0.4 0.6 0.05 40\neffect give @a[distance=..8] minecraft:blindness 2 0 true\nplaysound minecraft:block.iron_trapdoor.open hostile @a[distance=..16] ~ ~ ~ 1 0.5")
    group("mine_drones", "tag=moon.mob.mdrone", [("mdrone", 0, 0, 1), ("mdrone", 3, 0, 0.7)], "Mine control room: 1-2 mining drones")
    group("citadel", "tag=moon.mob.sentinel", [("sentinel", 0, 0, 1), ("sentinel", 3, 0, 0.7), ("wraith", 0, 3, 0.8)], "Lunar Citadel hall: sentinels + a wraith")
    group("citadel_wraiths", "tag=moon.mob.wraith", [("wraith", 0, 0, 1), ("wraith", 2, 2, 0.7), ("wraith", -2, 2, 0.5)], "Citadel vault: phase wraiths")
    fn("mob/area_spawn/turret", "# one Sentry Turret fixed to the block it is summoned in (call at the exact spot)\nexecute if entity @e[type=minecraft:shulker,tag=moon.mob.turret,distance=..1.5] run return 0\nfunction moon:mob/turret/spawn")

    # ------------------------------------------------------------------ bestiary advancements
    jdump("moon/advancement/mob/root.json", {"parent": "moon:story/root", "criteria": {"c": {"trigger": "minecraft:impossible"}},
          "display": {"icon": {"id": "minecraft:spider_eye"}, "title": {"text": "Lunar Bestiary"}, "description": {"text": "Things live on the Moon after all"},
                      "frame": "task", "show_toast": False, "announce_to_chat": False, "hidden": True}})
    ICON = {"mite": "turtle_scute", "crawler": "rabbit_hide", "stalker": "ender_eye", "drifter": "slime_ball", "golem": "amethyst_cluster", "mooncalf": "cooked_beef",
            "selenite": "trident", "spitter": "fermented_spider_eye", "brute": "black_terracotta", "mdrone": "observer", "turret": "dispenser",
            "miner": "orange_concrete", "sentinel": "prismarine_crystals", "wraith": "purple_stained_glass"}
    for k, b in BASE.items():
        jdump(f"moon/advancement/mob/{k}.json", {"parent": "moon:story/root", "criteria": {"c": {"trigger": "minecraft:impossible"}},
              "display": {"icon": {"id": f"minecraft:{ICON[k]}"}, "title": {"text": b[6]}, "description": {"text": f"Defeat a {b[6]}"},
                          "frame": "goal" if k in ("golem", "brute", "sentinel", "wraith") else "task", "show_toast": True, "announce_to_chat": True, "hidden": False}})

    # ------------------------------------------------------------------ tests (allowlisted moon:test/*)
    fn("test/mobs_spawn_all", "\n".join(f"execute positioned ~{(i % 5) * 4} ~ ~{(i // 5) * 4} run function moon:mob/{k}/spawn" for i, k in enumerate(BASE)))
    fn("test/mobs_report", """
data remove storage moon:dbg m
execute store result storage moon:dbg m.mobs int 1 if entity @e[tag=moon.mob]
execute store result storage moon:dbg m.parts int 1 if entity @e[type=minecraft:block_display,tag=moon.dpart]
execute store result storage moon:dbg m.cores int 1 if entity @e[type=minecraft:block_display,tag=moon.dcore]
""")
    fn("test/mobs_clear", "execute as @e[tag=moon.mob] run function moon:mob/despawn\nkill @e[type=minecraft:block_display,tag=moon.dpart]\nkill @e[type=minecraft:item_display,tag=moon.dbolt]")
    return RIGS, BASE

_STAGE_D_RIGS, _STAGE_D_BASE = _stage_d()
