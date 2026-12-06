# Story missions from Commander Vega that follow the player through Stages E/F.
# exec()'d after all other stages; overrides stage_b's Vega hub dialog and npc/talk.
def _stage_story():
    V = '{text:"[Commander Vega] ",color:"gold"}'
    near = 'execute unless entity @e[type=minecraft:villager,tag=moon.cmdr_v,distance=..8] run return run tellraw @s {text:"Talk to Commander Vega in person.",color:"gray"}'
    CMD = {"text": "COMMANDER VEGA", "color": "gold", "bold": True}
    mdialog("cmdr_hub", CMD, [
        {"text": "\"What have you got for me?\"", "color": "white"},
        {"text": "Colony jobs: the SELENE-7 log, 32 Packed Ice, a full Spacesuit.", "color": "gray"},
        {"text": "The big picture: the silent North Mine, the thing at its heart, the far-side Monolith, and whatever it is guarding.", "color": "gray"}],
        [({"text": "Hand over the Signal Log", "color": "gold"}, 1), ({"text": "Deliver 32 Packed Ice", "color": "aqua"}, 2),
         ({"text": "Show my Spacesuit", "color": "white"}, 3),
         ({"text": "Report: I went into the North Mine", "color": "yellow"}, 6),
         ({"text": "Report: Harvester Prime is scrap", "color": "red"}, 7),
         ({"text": "Report: the Monolith woke up", "color": "light_purple"}, 8),
         ({"text": "Report: the Colossus has fallen", "color": "dark_purple"}, 11),
         ({"text": "Any news?", "color": "yellow"}, 5), ({"text": "Tell me about this place", "color": "gray"}, 4)])
    mdialog("cmdr_news", CMD, [
        {"text": "\"The North Mine went silent three weeks ago. Its rhythm still shows on Okonkwo's seismograph: something big is moving down there.\"", "color": "gray"},
        {"text": "\"The Selenites in the lava tubes have been restless since. Their queen, the Grand Lunar, guards something - a shard of the same crystal.\"", "color": "gray"},
        {"text": "\"And the far-side Monolith pulses every sunrise. Beat whatever guards it and it may show us where the signal really comes from.\"", "color": "gray"},
        {"text": "\"Four Core Shards. One Temple. I don't like how well that fits.\"", "color": "yellow"}],
        [({"text": "Back", "color": "green"}, 9)])
    def mission(n, adv, score, text_missing, text_done, reward_cmds, reward_line):
        fn(f"npc/m{n}", f"""
{near}
execute if score @s {score} matches 1 run return run tellraw @s [{V},{{text:"\\"{text_done}\\"",color:"gray"}}]
execute unless entity @s[advancements={{{adv}=true}}] run return run tellraw @s [{V},{{text:"\\"{text_missing}\\"",color:"gray"}}]
scoreboard players set @s {score} 1
{reward_cmds}
playsound minecraft:ui.toast.challenge_complete master @s ~ ~ ~ 0.6 1
tellraw @s [{V},{{text:"\\"{reward_line}\\"",color:"white"}}]
""")
    mission(6, "moon:e1/mine", "moon.q4", "Nobody has reported back from the North Mine yet. Find one - they're spread across the Moon - and go inside.",
            "You already told me. Okonkwo's still shaking.",
            f"give @s {CANISTER} 8\ngive @s minecraft:gold_ingot 24\nadvancement grant @s only moon:story/m_mine",
            "You went in? And came back. Take air and gold - and if you go deeper, bring friends.")
    mission(7, "moon:boss/harvester", "moon.q5", "That machine is still down there. Sneak on the heavy core in the mine's deepest chamber - if you dare.",
            "The mine is quiet now. Good quiet.",
            f"give @s {ITEM['lunarite_ingot']} 2\ngive @s {ITEM['he3']} 3\ngive @s minecraft:diamond 6\nadvancement grant @s only moon:story/m_harvester",
            "Harvester Prime, scrapped. Its core shard is yours - keep it safe. Lunarite and Helium-3 from the colony stores.")
    mission(8, "moon:e2/monolith_wake", "moon.q6", "Nobody's seen the Monolith wake. Be near one at lunar sunrise.",
            "That beam. I can still see it when I close my eyes.",
            f"give @s {ITEM['he3']} 4\ngive @s minecraft:golden_apple 4\ngive @s minecraft:gold_ingot 48\nadvancement grant @s only moon:story/m_monolith",
            "It woke for you. Beat its Sentinel and it should point us to the source. Take these.")
    mission(11, "moon:boss/colossus", "moon.q7", "The Temple still stands. Bring all four Core Shards and end this.",
            "Hero of Selene. The colony owes you everything.",
            f"give @s {ITEM['lunarite_ingot']} 6\ngive @s minecraft:enchanted_golden_apple 2\ngive @s minecraft:netherite_ingot 2\ngive @s {INSIGNIA}\nadvancement grant @s only moon:story/m_colossus\ntitle @s times 10 80 20\ntitle @s subtitle {{text:\"The Moon is quiet again. Saturn is waiting.\",color:\"gray\"}}\ntitle @s title {{text:\"HERO OF SELENE\",color:\"gold\",bold:true}}",
            "You did it. The signal has stopped. Next stop: Saturn's moons - the Colossus Heart will fuel that rocket.")
    fn("npc/talk", """
# trigger moon.talk: 1 log, 2 ice, 3 suit, 4 lore, 5 news, 6 mine, 7 harvester, 8 monolith, 9 hub, 11 colossus
execute if score @s moon.talk matches 1 run function moon:npc/q_log
execute if score @s moon.talk matches 2 run function moon:npc/q_ice
execute if score @s moon.talk matches 3 run function moon:npc/q_suit
execute if score @s moon.talk matches 4 run dialog show @s moon:cmdr_lore
execute if score @s moon.talk matches 5 run dialog show @s moon:cmdr_news
execute if score @s moon.talk matches 6 run function moon:npc/m6
execute if score @s moon.talk matches 7 run function moon:npc/m7
execute if score @s moon.talk matches 8 run function moon:npc/m8
execute if score @s moon.talk matches 9 run dialog show @s moon:cmdr_hub
execute if score @s moon.talk matches 11 run function moon:npc/m11
scoreboard players set @s moon.talk 0
scoreboard players enable @s moon.talk
""")
    for nm, parent, icon, title, desc, frame in (("m_mine", "commander", "rail", "Into the Dark", "Report the North Mine to Vega", "task"),
                                                 ("m_harvester", "m_mine", "raw_iron_block", "Scrap Metal", "Report Harvester Prime's defeat to Vega", "goal"),
                                                 ("m_monolith", "commander", "obsidian", "Sunrise Signal", "Report the waking Monolith to Vega", "goal"),
                                                 ("m_colossus", "m_monolith", "heavy_core", "Hero of Selene", "Report the Colossus's fall to Vega", "challenge")):
        jdump(f"moon/advancement/story/{nm}.json", {"parent": f"moon:story/{parent}", "criteria": {"c": {"trigger": "minecraft:impossible"}},
              "display": {"icon": {"id": f"minecraft:{icon}"}, "title": {"text": title}, "description": {"text": desc}, "frame": frame,
                          "show_toast": True, "announce_to_chat": True, "hidden": False}})
    # all five bosses: summon each once far away, count rigs, despawn (server self-test)
    ids = ["harvester", "grand_lunar", "monolith", "warden", "colossus"]
    fn("test/boss_all", """
execute in moon:moon run forceload add 2950 2950 3050 3050
schedule function moon:test/boss_all2 3s
""")
    fn("test/boss_all2", "\n".join(
        ["execute in moon:moon run fill 2950 149 2950 3050 149 2965 minecraft:andesite",
         "execute in moon:moon run fill 2950 149 2966 3050 149 2981 minecraft:andesite"]
        + [f"execute in moon:moon positioned {2960 + i * 20} 150 2970 rotated 0 0 run function moon:boss/test/summon_{b}" for i, b in enumerate(ids)]
        + ["schedule function moon:test/boss_all3 40t"]))
    fn("test/boss_all3", """
function moon:boss/test/status
data modify storage moon:dbg bosses set from storage moon:boss st
function moon:boss/test/despawn_all
execute in moon:moon run fill 2950 149 2950 3050 149 2965 minecraft:air
execute in moon:moon run fill 2950 149 2966 3050 149 2981 minecraft:air
execute in moon:moon run forceload remove 2950 2950 3050 3050
""")
_stage_story(); del _stage_story
