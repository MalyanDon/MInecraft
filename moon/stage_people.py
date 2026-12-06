# Stage People: Selene Outpost residents + worldgen research stations with scientists.
# exec()'d by build_moon.py right after stage_c.py (uses stage_b/stage_c globals: rel, relf, _yaw, _argb, T, OUT_X, OUT_Z,
# FLOOR_DROP, CANISTER, ITEM, COMP, BASE, structure_nbt, fn, jdump, OUT, math, json, os).
# Everything lives inside _stage_people() so no names leak into the shared build namespace.

def _stage_people():
    import math as M

    PFX = "moon:people/"
    def esc(t): return t.replace("\\", "\\\\").replace('"', '\\"')

    # ------------------------------------------------------------------ dialogs (registry -> needs a restart)
    def pdialog(name, title, color, lines, actions):
        jdump(f"moon/dialog/people/{name}.json", {
            "type": "minecraft:multi_action", "title": {"text": title, "color": color, "bold": True}, "can_close_with_escape": True, "columns": 1,
            "body": [{"type": "minecraft:plain_message", "width": 330, "contents": (l if isinstance(l, dict) else {"text": l, "color": "gray"})} for l in lines],
            "actions": [{"label": {"text": lab, "color": col}, "width": 270,
                         "action": {"type": "minecraft:run_command", "command": f"/trigger moon.ptalk set {v}"}} for lab, col, v in actions]})

    # ------------------------------------------------------------------ the people
    # pos = design coords of the block they stand in (outpost_v2 frame: floor y=0, feet at y=1); face = (dx,dz) they look toward
    def ring(a, r): return (round(r * M.cos(M.radians(a)) - 0.5), round(r * M.sin(M.radians(a)) - 0.5))
    def toward_center(x, z, cx=0, cz=0): return (cx - (x + 0.5), cz - (z + 0.5))
    lx, lz = ring(200, 9.3); kx, kz = ring(20, 10.3); nx, nz = ring(60, 9.3)
    HE3 = ("minecraft:command_block_minecart[minecraft:custom_data~{moon:{he3:1b}}]", "Helium-3 Crystal")
    MET = ("minecraft:test_block[minecraft:custom_data~{moon:{meteorite:1b}}]", "Meteorite Iron")
    ING = ("minecraft:repeating_command_block[minecraft:custom_data~{moon:{lunarite_ingot:1b}}]", "Lunarite Ingot")
    GIVE_CAN = lambda n: f"give @s {CANISTER} {n}"
    STAR_CHART = ('minecraft:written_book[minecraft:written_book_content={title:"Selene Star Chart",author:"Prof. Anaya Rao",pages:['
                  '"LUNAR DAY\\nThe Moon keeps its own clock: about 20 minutes of sunlight, then 20 minutes of night. Sleeping on Earth does not skip it.",'
                  '"SUNLIGHT\\nNo air, no shade: open ground reaches 127 C by day and -173 C at night. Any roof, cave or pit holds a steady 17 C.",'
                  '"FLARES\\nRadio gives 30 seconds of warning, then 30 seconds of radiation. Suits do NOT stop it. Get under a roof. Only a full Lunarite suit and helmet shrug it off.",'
                  '"METEORS\\nShowers come at night. Burning rocks hit within ~30 blocks of you: stay clear of the impact, then collect the Meteorite Iron."]}]')

    R = [
        dict(id=1, key="lena", name="Dr. Lena Okonkwo", role="Seismologist", color="light_purple", prof="cartographer", pos=(lx, 1, lz), face=toward_center(lx, lz),
             greet=["\"Shh - listen. Can you feel that? No? The seismometers can.\"",
                    "Lena watches the SEISMIC console day and night. Her coffee is always cold."],
             work=["\"Apollo left seismometers here in the 1970s. They recorded shallow moonquakes that ran for more than ten minutes - the Moon rings like a bell because it's so dry.\"",
                   "\"Three weeks ago a new signal started under the North Mine: a pulse every 11 seconds, about 2 km down. Quakes don't keep time. Something does.\""],
             tips=["Moonquakes come without warning and last 15-40 seconds: the ground rumbles, dust falls and you'll be slowed and dizzy. Don't fight at a cliff edge.",
                   "The SEISMIC console in this dome shows 'calm' or 'MOONQUAKE' live. The big screen does too.",
                   "If you ever go near the North Mine, listen for the thumping. Don't go alone."],
             quest=dict(item=("minecraft:sculk_sensor", "Sculk Sensor"), n=1, ask="I need a Sculk Sensor from Earth's deep dark to listen to the mine properly.",
                        done="\"It's twitching already... 11 seconds. Every time. Thank you - take this Helium-3 we found, and some gold.\"",
                        rewards=[f"give @s {ITEM['he3']} 1", "give @s minecraft:gold_ingot 12"], adv=("Listening Post", "sculk_sensor"))),
        dict(id=2, key="kai", name="Kai Moreno", role="Life Support Engineer", color="aqua", prof="toolsmith", pos=(kx, 1, kz), face=toward_center(kx, kz),
             greet=["\"Every breath you take in here went through my scrubbers. You're welcome.\"",
                    "Kai runs the LIFE SUPPORT console and talks to the air recyclers like they're pets."],
             work=["\"The domes are pressurised: inside them, and in the tunnels, your air refills on its own. Step outside and you're on your helmet.\"",
                   "\"Our oxygen comes from melted ice and from what we crack out of the regolith. That's why the Commander wants Packed Ice from Earth.\""],
             tips=["A Space Helmet holds 300 seconds of air. When you drop to 30 s, it uses an Oxygen Canister from your inventory automatically (+300 s).",
                   "No helmet? You can hold your breath for 15 seconds. Then you start taking damage every second.",
                   "Canisters: glass bottle + 2 leaves + kelp, or 2 for 3 gold from Okafor in the Bazaar. A Lunarite Space Helmet holds 600 seconds."],
             quest=dict(item=HE3, n=1, ask="Bring me one Helium-3 Crystal. A fusion cell would let me run the scrubbers twice as hard.",
                        done="\"Oh, she's beautiful. Fusion-grade. Here - eight canisters and gold. Breathe easy.\"",
                        rewards=[GIVE_CAN(8), "give @s minecraft:gold_ingot 16"], adv=("Fusion Spark", "prismarine_crystals"))),
        dict(id=3, key="nadia", name="Nadia Volkova", role="Helium-3 Refinery Lead", color="gold", prof="armorer", pos=(nx, 1, nz), face=toward_center(nx, nz),
             greet=["\"Helium-3 pays for everything you see. Every dome, every meal, every canister.\"",
                    "Nadia ran the North Mine's refinery until the harvesters went dark. She hasn't slept well since."],
             work=["\"The solar wind has been sprinkling helium-3 into the lunar dust for billions of years. One tonne of it could power a city for a year - if fusion ever works at scale.\"",
                   "\"Our harvesters scraped it out of the regolith at the North Mine. Then, three weeks ago: nothing. No telemetry, no miners, no answer.\""],
             tips=["Pure Helium-3 grows as glowing crystal gardens in the middle of rare craters - roughly one every 500 blocks. Break the clusters to harvest the crystals.",
                   "Helium-3 is the smithing TEMPLATE for all Lunarite gear: Helium-3 + item + Lunarite Ingot at a smithing table.",
                   "Meteor showers sometimes drop Helium-3 too."],
             quest=dict(item=HE3, n=3, ask="Bring me three Helium-3 Crystals and I'll trade you refinery stock: a full Lunarite Ingot.",
                        done="\"Three crystals. The refinery breathes again. Here - one Lunarite Ingot, straight off my last shipment.\"",
                        rewards=[f"give @s {ITEM['lunarite_ingot']} 1"], adv=("Refinery Restart", "netherite_ingot"))),
        dict(id=4, key="anaya", name="Prof. Anaya Rao", role="Astronomer", color="yellow", prof="librarian", pos=(26, 1, 21), face=(0, -1),
             greet=["\"You can see Earth from here all day long. It never sets - the Moon always shows it the same face.\"",
                    "Anaya keeps the comms tower dish pointed at Earth and her telescope pointed at everything else."],
             work=["\"There's no air up here, so the sky is black even at noon. The Sun just crawls across it.\"",
                   "\"And there's a signal. From a crater on the far side. It pulses at every lunar sunrise - exactly like an old story about a black slab dug up in a crater. I don't like old stories coming true.\""],
             tips=["The Moon runs on its own clock: about 20 minutes of daylight, then 20 minutes of night. The mission-control screen shows the countdown.",
                   "SOLAR FLARES happen by day: 30 s radio warning, then 30 s of radiation under open sky. Suits don't stop it - get under a roof. Only a full Lunarite suit + Lunarite helmet is immune.",
                   "METEOR SHOWERS happen at night. Rocks land within about 30 blocks of you and hit hard (4 hearts). Afterwards, pick up the Meteorite Iron."],
             quest=dict(item=MET, n=3, ask="Bring me 3 Meteorite Iron. Fresh space rock tells me where the showers come from.",
                        done="\"Iron-nickel, still with its fusion crust! Take two diamonds and my star chart.\"",
                        rewards=["give @s minecraft:diamond 2", f"give @s {STAR_CHART}"], adv=("Starfall Survey", "spyglass"))),
        dict(id=5, key="felix", name="Dr. Felix Hart", role="Xenobiologist", color="green", prof="farmer", pos=(4, 1, -31), face=(-1, 0),
             greet=["\"Officially, there is no life on the Moon. Unofficially... someone has been chewing our sensor cables in the lava tubes.\"",
                    "Felix studies the hydroponic crops - and anything else that moves."],
             work=["\"Every crop in this dome grew under the same Sun that cooks the surface. Light, yes. Air and water, we make.\"",
                   "\"There are tracks in the dust near the lava tubes. Six-legged. Dragging something. The miners used to joke about 'mooncalves' and 'Selenites' from an old book. They stopped joking.\""],
             tips=["Lava tubes and pits stay around 17 C all lunar day and night - perfect shelter, and you'll find them all over the Moon.",
                   "Nothing grows wild up here. Bring food from Earth, or buy it from Ines in the Bazaar.",
                   "Water can't be poured on the Moon - it boils off instantly - and fire won't burn without air."],
             quest=dict(item=("minecraft:glow_berries", "Glow Berries"), n=8, ask="I need 8 Glow Berries from Earth's caves. Bioluminescent plants under low gravity... imagine!",
                        done="\"Look at them glow! For science - and for you: two golden apples and some gold.\"",
                        rewards=["give @s minecraft:golden_apple 2", "give @s minecraft:gold_ingot 8"], adv=("Lunar Botany", "glow_berries"))),
        dict(id=6, key="rhea", name="Capt. Rhea Solberg", role="Pilot", color="aqua", prof="fletcher", pos=(-33, 1, -9), face=(-1, 0),
             greet=["\"Two hundred landings and not one of them pretty. Gravity's only a sixth of Earth's - you'd think it'd be easier.\"",
                    "Rhea flies the colony's supply runs and fixes the rover when nobody's looking."],
             work=["\"Want your own rocket? Build it from the Moon Rocket blueprint - the design's in the Blueprints menu.\"",
                   "\"Elytra? Forget it. Wings need air. Fireworks just fizzle out up here.\""],
             tips=["Rockets need fuel in the barrel next to the ladder: 8 blaze rods + 8 fire charges to fly home from here. Leaving Earth takes 16 + 16, plus a Stormtalon Feather and a Dragon\'s Breath. Haruto in the Bazaar sells both - and pack fuel for the trip home!",
                   "To launch: stand on the cockpit beacon and sneak for 1.5 seconds. Everyone standing on or right next to the rocket flies with you.",
                   "Low gravity: you jump about three times higher and falls hurt much less. Use it - but don't jump off a crater rim without thinking."],
             quest=None),
        dict(id=7, key="marco", name="Chef Marco Bellini", role="Cook", color="gold", prof="butcher", pos=(7, 1, 33), face=(1, 0),
             greet=["\"Welcome to the only kitchen within 384,000 kilometres! Sit, sit. Nobody leaves my mess hall hungry.\"",
                    "Marco can make hydroponic potatoes taste like home. Nobody knows how."],
             work=["\"No cows on the Moon, no chickens, no fish. Everything is grown in Hydroponics or flown in from Earth.\"",
                   "\"Gold is money up here - the Moon is full of it. Pay me in gold and I'll feed you.\""],
             tips=["Your heat and cold meter recovers fastest in here: any roof keeps you at a steady 17 C.",
                   "Beds in this dome set your respawn point. You can't sleep through the lunar night, though - nobody can.",
                   "Gold ore is much more common on the Moon than on Earth."],
             quest=None, buys=[("Moon Pie (2 pumpkin pies) - 1 gold", 1, "minecraft:pumpkin_pie", 2), ("Lunar Stew (rabbit stew) - 2 gold", 2, "minecraft:rabbit_stew", 1),
                               ("Crew Meal (6 baked potatoes) - 1 gold", 1, "minecraft:baked_potato", 6)]),
        dict(id=8, key="gus", name="Old Gus Brennan", role="Retired Miner", color="gray", prof="mason", pos=(-2, 1, 33), face=(0, -1), sit=True,
             greet=["\"Thirty years I dug that mine. Thirty years. And now they tell me it's 'not answering'.\"",
                    "Gus sits at the mess table telling stories to anyone who'll listen. Most of them are true."],
             work=["\"The deep rock up here has these purple crystals - Lunarite. Tougher than netherite once you forge it. But you hit it with anything less than diamond and it just crumbles to dust.\"",
                   "\"The last week before the mine went dark, the harvesters kept stopping by themselves. And the thumping. Every eleven seconds. You don't forget that.\""],
             tips=["Lunarite only forms deep down - between y -62 and -20 - and never touches air. Tunnel blind and you'll find it.",
                   "Mine it with a diamond, netherite, Meteorite or Lunarite pickaxe. Blast the Raw Lunarite into scrap, then 4 scrap + 4 gold makes an ingot.",
                   "The mine's to the north. If anyone goes in there... bring friends, and bring a lot of air."],
             quest=None),
        dict(id=9, key="sofia", name="Sofia Reyes", role="Teacher", color="white", prof="librarian", pos=(6, -7, 34), face=(-1, 0),
             greet=["\"Welcome to Level -1! Mind the children - and mind the quiet hours.\"",
                    "Sofia teaches the outpost's kids in the underground quarters, where the regolith above keeps the radiation out."],
             work=["\"Like the old Artemis designs: the domes you see are only the top of the city. The safe part is underground.\"",
                   "\"Two metres of moon dust over your head stops most of the radiation. That's why we sleep down here.\""],
             tips=["Underground is always 17 C and safe from solar flares.",
                   "Each bunk room has a locker. Some of the miners left things behind...",
                   "Keep a bed somewhere on the Moon so you don't respawn on Earth."],
             quest=None),
        dict(id=10, key="tobi", name="Tobi", role="Kid", color="yellow", prof="none", pos=(-3, -7, 34), face=(1, 0), baby=True, walk=True,
             greet=["\"Are you an astronaut? A REAL one? Did you fly here?\"",
                    "Tobi was born on the Moon. He's never seen rain."],
             work=["\"I can jump THIS high! On Earth you can only jump a little. That's so sad.\"",
                   "\"Mina says there's a monster in the lava tubes. There's not. Probably.\""],
             tips=["\"If you find purple glowy crystals really deep, don't hit them with a stone pickaxe. They go poof. Grandpa Gus says you need diamond.\"",
                   "\"When the radio says FLARE you have to come inside. Those are the rules.\""],
             quest=None),
        dict(id=11, key="mina", name="Mina", role="Kid", color="light_purple", prof="none", pos=(1, -7, 34), face=(-1, 0), baby=True, walk=True,
             greet=["\"Shhh! I'm hiding from Tobi. Don't tell him.\"",
                    "Mina wants to be a pilot like Captain Solberg."],
             work=["\"At night the ground gets SO cold. Like minus a hundred and seventy! Mum says your suit has to be all one piece or the cold gets in.\"",
                   "\"I saw a falling star land outside once. It made a hole and it was all black and shiny inside.\""],
             tips=["\"Wear the WHOLE spacesuit. Helmet, top, trousers, boots. Each bit helps, but all four means you don't get hot or cold at all.\"",
                   "\"Shooting stars only come at night. Captain Rhea says they're made of iron.\""],
             quest=None),
        dict(id=12, key="dex", name="Dex Calloway", role="\"Import Specialist\"", color="dark_green", prof="leatherworker", pos=(41, 1, 0), face=(-1, 0),
             greet=["\"Psst. Over here. You look like someone who appreciates... rare goods.\"",
                    "Dex runs a stall that isn't on the Bazaar map. Officially, he repairs suits."],
             work=["\"Everything has a price on the Moon. Air, water, a quiet word with the right supply pilot.\"",
                   "\"Don't tell Varga about me. He thinks I'm a 'suit technician'. I am. Sometimes.\""],
             tips=["\"Helium-3 craters glow in the dark. Look for the light.\"",
                   "\"Meteor showers at night drop iron that sells well to Mara. Stay out of the impact zone.\""],
             quest=None, buys=[("Raw Lunarite - 24 gold", 24, "RAW_LUNARITE", 1), ("Helium-3 Crystal - 32 gold", 32, "HE3", 1),
                               ("4 Ender Pearls - 10 gold", 10, "minecraft:ender_pearl", 4)]),
        dict(id=13, key="tomas", name="Chief Tomas Varga", role="Head of Security", color="red", prof="weaponsmith", pos=(-48, 1, 3), face=(0, -1),
             greet=["\"Airlock rules: helmet on, both doors shut, nobody goes north without telling me.\"",
                    "Varga guards the west airlock and trusts nobody, least of all Dex."],
             work=["\"Since the mine went dark I've lost four people up there. Nobody goes to the North Mine without proper gear.\"",
                   "\"Proper gear means Lunarite. The full suit stops flares cold.\""],
             tips=["Outside, open ground hits 127 C in sunlight and -173 C at night. Heat or frost builds up while you're exposed; get under any roof to recover.",
                   "Each Spacesuit piece slows heating and freezing. Full Spacesuit + Space Helmet: no heat, no frost at all. The torso needs an Oxygen Canister to craft.",
                   "The polar ice fields are different: only 40 C by day, but -230 C at night."],
             quest=dict(item=ING, n=1, ask="Show me you can forge real gear: hand in one Lunarite Ingot for my armoury.",
                        done="\"Good metal. You'll do. Take two Helium-3 crystals and some gold - you'll need them for a full suit.\"",
                        rewards=[f"give @s {ITEM['he3']} 2", "give @s minecraft:gold_ingot 24"], adv=("Armoury Contribution", "iron_sword"))),
    ]
    # field-station scientists (one shared personality per station type; names vary per station)
    ST = [
        dict(id=14, key="st_telescope", stype="telescope", name_pool=["Dr. Yuki Tanaka", "Dr. Ben Achebe", "Dr. Ilse Voss"], role="Radio Astronomer", color="yellow", prof="librarian",
             greet=["\"Close the door - you're letting the vacuum in. Joke. Mostly.\"",
                    "A tiny station, three big dishes, one tired astronomer listening to the far side."],
             work=["\"The dishes outside track the far-side signal. It's strongest at lunar sunrise and dead quiet at night.\"",
                   "\"Pattern analysis says it's not natural. It's counting. Whatever's out there has been counting for a very long time.\""],
             tips=["This station is pressurised: your air refills inside.",
                   "The far-side signal pulses at every lunar sunrise. When Selene Outpost is ready to go after it, you'll hear it on the radio."],
             gift=(["give @s minecraft:spyglass 1", GIVE_CAN(4)], "\"Take a spyglass and a few canisters. Long walk back.\"")),
        dict(id=15, key="st_seismic", stype="seismic", name_pool=["Dr. Ivo Brandt", "Dr. Paloma Ruiz", "Dr. Sami Haddad"], role="Geophysicist", color="light_purple", prof="cartographer",
             greet=["\"Don't stomp. Please. Every footstep shows up on my traces.\"",
                    "A seismic hut surrounded by geophone spikes and a small test drill."],
             work=["\"I listen to the whole Moon from here. Moonquakes, meteor impacts - and that 11-second pulse under the North Mine, clear as a drum.\"",
                   "\"The pulse is getting stronger. Slowly. Like it's waking up.\""],
             tips=["Moonquakes slow you down and make you dizzy for a moment. Don't stand near crater edges when one hits.",
                   "This station is pressurised: your air refills inside."],
             gift=([GIVE_CAN(4), "give @s minecraft:gold_ingot 6"], "\"Canisters and a little gold. Field pay.\"")),
        dict(id=16, key="st_regolith", stype="regolith", name_pool=["Dr. Amara Diallo", "Dr. Hugo Lindqvist", "Dr. Mei Chen"], role="Geochemist", color="gold", prof="armorer",
             greet=["\"Every bag of dust out there is a billion years of solar wind. Isn't it gorgeous?\"",
                    "A regolith lab full of sample bins, sieves and one very excited geochemist."],
             work=["\"Bright highland dust is old anorthosite. Dark mare dust is basalt from ancient lava floods. The craters dig both up.\"",
                   "\"Helium-3 sits in the top layer of dust. The richest pockets crystallise in a few rare craters.\""],
             tips=["Polar regions have ice under the surface - packed and blue ice. Melted, it's water and oxygen.",
                   "This station is pressurised: your air refills inside."],
             quest=dict(item=("minecraft:light_gray_concrete_powder", "Light Gray Concrete Powder (highland regolith)"), n=32,
                        ask="Bring me 32 samples of highland regolith - the light grey surface dust.",
                        done="\"Thirty-two pristine samples! Here: canisters and gold for your trouble.\"",
                        rewards=[GIVE_CAN(6), "give @s minecraft:gold_ingot 10"], adv=("Dust Collector", "light_gray_concrete_powder"))),
    ]
    ALL = R + ST
    for p in ALL:
        if p.get("quest"): p["quest"]["obj"] = f"moon.pq{p['id']}"

    def say(p, txt): return f'tellraw @s [{{text:"[{esc(p.get("name", p["role"]))}] ",color:"{p["color"]}"}},{{text:"{esc(txt)}",color:"white"}}]'
    def near(p): return f"@e[type=minecraft:villager,tag=moon.person.{p['key']},distance=..8]"

    # ------------------------------------------------------------------ dialogs + talk dispatch
    talk = []
    for p in ALL:
        k, i = p["key"], p["id"]
        title = p.get("name", p["role"]).upper() if "name" in p else p["role"].upper()
        acts = [("What do you do here?", "aqua", i * 10 + 3), ("Any survival tips?", "green", i * 10 + 1)]
        if p.get("quest"): acts.append((f"Mission: {p['quest']['n']}x {p['quest']['item'][1]}", "gold", i * 10 + 2))
        if p.get("gift"): acts.append(("Need anything? / Supplies", "gold", i * 10 + 2))
        for j, b in enumerate(p.get("buys", [])): acts.append((b[0], "yellow", i * 10 + 4 + j))
        acts.append(("Goodbye", "gray", i * 10 + 9))
        body = [{"text": p["greet"][0], "color": "white"}, p["greet"][1]] + ([{"text": "Mission: " + p["quest"]["ask"], "color": "yellow"}] if p.get("quest") else [])
        pdialog(k, title + ("" if "name" not in p else "  -  " + p["role"].upper()) if "name" in p else title, p["color"], body, acts)
        pdialog(k + "_work", title, p["color"], [{"text": l, "color": "white"} for l in p["work"]], [("Back", "green", i * 10 + 8), ("Goodbye", "gray", i * 10 + 9)])
        pdialog(k + "_tips", title + "  -  TIPS", p["color"], [{"text": "• " + l, "color": "white"} for l in p["tips"]], [("Back", "green", i * 10 + 8), ("Goodbye", "gray", i * 10 + 9)])
        talk += [f"execute if score @s moon.ptalk matches {i*10+1} run dialog show @s {PFX}{k}_tips",
                 f"execute if score @s moon.ptalk matches {i*10+3} run dialog show @s {PFX}{k}_work",
                 f"execute if score @s moon.ptalk matches {i*10+8} run dialog show @s {PFX}{k}"]
        if p.get("quest") or p.get("gift"): talk.append(f"execute if score @s moon.ptalk matches {i*10+2} run function {PFX}q/{k}")
        for j, b in enumerate(p.get("buys", [])): talk.append(f"execute if score @s moon.ptalk matches {i*10+4+j} run function {PFX}buy/{k}_{j}")
    fn("people/talk", "\n".join(talk) + "\nscoreboard players set @s moon.ptalk 0\nscoreboard players enable @s moon.ptalk\n")

    # ------------------------------------------------------------------ quests, gifts, purchases
    for p in ALL:
        k = p["key"]
        if p.get("quest"):
            q = p["quest"]; pred, label = (q["item"] if isinstance(q["item"], tuple) else (q["item"], q["item"]))
            fn(f"people/q/{k}", "\n".join([
                f'execute unless entity {near(p)} run return run tellraw @s {{text:"Talk to them in person.",color:"gray"}}',
                f"execute if score @s {q['obj']} matches 1 run return run {say(p, 'You already did that for me - thank you!')}",
                f"execute store result score #pn moon run clear @s {pred} 0",
                f"execute if score #pn moon matches ..{q['n'] - 1} run return run {say(p, q['ask'] + ' (you have ')[:-1]} ,{{score:{{name:\"#pn\",objective:\"moon\"}},color:\"yellow\"}},{{text:\"/{q['n']})\",color:\"white\"}}]",
                f"clear @s {pred} {q['n']}",
                f"scoreboard players set @s {q['obj']} 1",
                *q["rewards"],
                f"advancement grant @s only moon:people/q_{k}",
                "playsound minecraft:entity.player.levelup master @s ~ ~ ~ 0.6 1.2",
                say(p, q["done"])]))
        elif p.get("gift"):
            cmds, txt = p["gift"]
            fn(f"people/q/{k}", "\n".join([
                f'execute unless entity {near(p)} run return run tellraw @s {{text:"Talk to them in person.",color:"gray"}}',
                f"execute if entity @s[tag=moon.pgift.{k}] run return run {say(p, 'Sorry, that was all I could spare. Good luck out there.')}",
                f"tag @s add moon.pgift.{k}", *cmds, "playsound minecraft:entity.item.pickup master @s ~ ~ ~ 0.6 1", say(p, txt)]))
        for j, (label, cost, item, n) in enumerate(p.get("buys", [])):
            give = (f"give @s {ITEM['raw_lunarite']} {n}" if item == "RAW_LUNARITE" else f"give @s {ITEM['he3']} {n}" if item == "HE3" else f"give @s {item} {n}")
            fn(f"people/buy/{k}_{j}", "\n".join([
                f'execute unless entity {near(p)} run return run tellraw @s {{text:"Talk to them in person.",color:"gray"}}',
                "execute store result score #pg moon run clear @s minecraft:gold_ingot 0",
                f"execute if score #pg moon matches ..{cost - 1} run return run {say(p, f'That one costs {cost} gold. Come back when you have it.')}",
                f"clear @s minecraft:gold_ingot {cost}", give,
                "playsound minecraft:entity.villager.yes master @s ~ ~ ~ 0.8 1", say(p, "Pleasure doing business.")]))

    # ------------------------------------------------------------------ opening a resident (click) + census
    for p in ALL:
        k = p["key"]
        fn(f"people/open/{k}", "\n".join([
            "scoreboard players enable @s moon.ptalk",
            f"execute unless entity @s[tag=moon.met.{k}] run function {PFX}met/{k}",
            f"dialog show @s {PFX}{k}"]))
        fn(f"people/met/{k}", f"tag @s add moon.met.{k}\nscoreboard players add @s moon.pmet 1\nexecute if score @s moon.pmet matches 10 run function {PFX}census")
    fn("people/census", """
advancement grant @s only moon:people/census
give @s minecraft:gold_ingot 16
tellraw @s [{text:"[Selene radio] ",color:"dark_aqua"},{text:"You've met ten of us. Welcome to the family, colonist. (+16 gold)",color:"aqua"}]
""")
    jdump("moon/advancement/people/click.json", {"criteria": {"c": {"trigger": "minecraft:player_interacted_with_entity", "conditions": {
        "entity": {"type": "minecraft:entity_properties", "entity": "this", "predicate": {"minecraft:entity_type": "minecraft:interaction"}}}}},
        "rewards": {"function": "moon:people/click"}})
    jdump("moon/advancement/people/click_v.json", {"criteria": {"c": {"trigger": "minecraft:player_interacted_with_entity", "conditions": {
        "entity": {"type": "minecraft:entity_properties", "entity": "this", "predicate": {"minecraft:entity_type": "minecraft:villager"}}}}},
        "rewards": {"function": "moon:people/click_v"}})
    fn("people/click", "advancement revoke @s only moon:people/click\n" + "\n".join(
        f"execute as @e[type=minecraft:interaction,tag=moon.pc.{p['key']},distance=..8] if data entity @s interaction run function {PFX}clicked/{p['key']}" for p in ALL if not p.get("walk")))
    for p in ALL:
        if p.get("walk"): continue
        fn(f"people/clicked/{p['key']}", f"data remove entity @s interaction\nexecute on target run function {PFX}open/{p['key']}")
    walkers = [p for p in ALL if p.get("walk")]
    fn("people/click_v", "advancement revoke @s only moon:people/click_v\ntag @s add moon.pclk\n"
       "execute as @e[type=minecraft:villager,tag=moon.pwalk,distance=..5,sort=nearest,limit=1] run function moon:people/walk_pick\ntag @s remove moon.pclk")
    fn("people/walk_pick", "\n".join(f"execute if entity @s[tag=moon.person.{p['key']}] as @a[tag=moon.pclk,limit=1] run function {PFX}open/{p['key']}" for p in walkers))

    # ------------------------------------------------------------------ advancements
    def adv_p(name, parent, icon, title, desc, frame="task"):
        jdump(f"moon/advancement/people/{name}.json", {"parent": parent, "criteria": {"c": {"trigger": "minecraft:impossible"}},
              "display": {"icon": {"id": f"minecraft:{icon}"}, "title": {"text": title}, "description": {"text": desc}, "frame": frame,
                          "show_toast": True, "announce_to_chat": True, "hidden": False}})
    adv_p("census", "moon:story/outpost", "player_head", "Census Taker", "Talk to ten different people on the Moon", "goal")
    for p in ALL:
        if p.get("quest"):
            t, icon = p["quest"]["adv"]
            adv_p(f"q_{p['key']}", "moon:people/census" if False else "moon:story/outpost", icon, t, f"Complete {p.get('name', p['role'])}'s mission")

    # ------------------------------------------------------------------ summoning the Outpost residents (called at the Outpost anchor)
    def summon_person(p, x, y, z, name, extra_tags=()):
        fx, fz = p["face"]; yaw = _yaw(fx, fz)
        tags = ",".join(f'"{t}"' for t in ["moon.npc", "moon.pperson", f"moon.person.{p['key']}"] + list(extra_tags) + (["moon.pwalk"] if p.get("walk") else []))
        vd = f'VillagerData:{{profession:"minecraft:{p["prof"]}",level:5,type:"minecraft:snow"}}'
        ai = "" if p.get("walk") else "NoAI:1b,"
        age = "Age:-2147483000," if p.get("baby") else ""
        out = [f'summon minecraft:villager {relf(x + 0.5, y + (0.5 if p.get("sit") else 0.0), z + 0.5)} {{Tags:[{tags}],CustomName:{{text:"{esc(name)}",color:"{p["color"]}"}},'
               f'CustomNameVisible:1b,PersistenceRequired:1b,Invulnerable:1b,{ai}{age}Silent:{"0b" if p.get("walk") else "1b"},Rotation:[{yaw}f,0f],{vd},Offers:{{Recipes:[]}}}}']
        if not p.get("walk"):
            out.append(f'summon minecraft:interaction {relf(x + 0.5, y + (0.5 if p.get("sit") else 0.0), z + 0.5)} {{Tags:["moon.npc","moon.pperson","moon.pc.{p["key"]}"],width:0.9f,height:2.0f,response:1b}}')
        return out
    spawn = ["kill @e[type=!minecraft:player,tag=moon.pperson,distance=..95]"]
    for p in R:
        x, y, z = p["pos"]; spawn += summon_person(p, x, y, z, p["name"])
    fn("people/outpost_spawn", "\n".join(spawn))
    PEOPLE_POS = {p["key"]: p["pos"] for p in R}

    # ------------------------------------------------------------------ research stations (worldgen)
    def Bk(n, **pr): return ("minecraft:" + n, {a: (str(v).lower() if isinstance(v, bool) else str(v)) for a, v in pr.items()})
    AIRB = Bk("air")
    def hab(b):
        """half-cylinder hab module along x (x -5..5), radius 3.5, floor y=0, single iron-door airlock on the west end"""
        for x in range(-5, 6):
            for z in range(-4, 5):
                for y in range(-1, 6):
                    d = M.hypot(z, y - 0.5)
                    p = (x, y, z)
                    if y <= 0:
                        if abs(z) <= 3: b[p] = Bk("smooth_quartz") if y == 0 else Bk("polished_basalt")
                        continue
                    if abs(x) == 5:
                        if d <= 3.5: b[p] = Bk("white_concrete")
                        continue
                    if d <= 2.6: b[p] = AIRB
                    elif d <= 3.6: b[p] = Bk("glass") if (y in (2, 3) and x % 2 == 0 and abs(x) < 4) else (Bk("light_gray_concrete") if x in (-4, 4) else Bk("white_concrete"))
        b[(-5, 1, 0)] = Bk("iron_door", facing="west", half="lower", hinge="left", open=False, powered=False)
        b[(-5, 2, 0)] = Bk("iron_door", facing="west", half="upper", hinge="left", open=False, powered=False)
        b[(-5, 2, 1)] = Bk("white_concrete"); b[(-4, 2, 1)] = Bk("polished_blackstone_button", face="wall", facing="east")
        b[(-6, 2, 1)] = Bk("polished_blackstone_button", face="wall", facing="west")
        b[(-6, 0, 0)] = Bk("smooth_quartz_slab", type="bottom")
        # interior: bunk, bench, chest, lights
        b[(4, 1, 1)] = Bk("white_bed", part="head", facing="east"); b[(3, 1, 1)] = Bk("white_bed", part="foot", facing="east")
        b[(3, 1, -1)] = Bk("chest", facing="north")
        b[(1, 1, -2)] = Bk("crafting_table"); b[(0, 1, -2)] = Bk("smithing_table"); b[(-1, 1, -2)] = Bk("brewing_stand")
        for x in (-2, 2): b[(x, 4, 0)] = Bk("sea_lantern")
        # antenna mast through the roof: the station's highest block is a single lightning rod (used to find the station)
        return b
    def mast(b, H):
        for y in range(4, H): b[(0, y, 0)] = Bk("iron_bars") if y > 4 else Bk("white_concrete")
        b[(0, H, 0)] = Bk("lightning_rod")
        return H
    def dish(b, cx, cz, h=5):
        for y in range(1, h): b[(cx, y, cz)] = Bk("iron_bars")
        for x in range(-2, 3):
            for z in range(-2, 3):
                d = M.hypot(x, z)
                if d <= 2.4: b[(cx + x, h + (1 if d > 1.5 else 0), cz + z)] = Bk("smooth_quartz_slab", type="bottom") if d > 0.5 else Bk("iron_block")
        b[(cx, h + 1, cz)] = Bk("end_rod", facing="up")
        for y in range(-1, 1): b[(cx, y, cz)] = Bk("polished_basalt")
    def pad(b, R):
        for x in range(-R, R + 1):
            for z in range(-R, R + 1):
                if M.hypot(x * 0.9, z) <= R and (x, 0, z) not in b: b[(x, 0, z)] = Bk("light_gray_concrete_powder")
    STN = {}
    b = hab({}); H = mast(b, 11)
    for (cx, cz) in [(-9, 6), (9, 6), (0, -9)]: dish(b, cx, cz)
    for x in range(-8, 9):
        if (x, 1, 6) not in b: b[(x, 1, 6)] = Bk("iron_chain", axis="x")
    pad(b, 12); STN["telescope"] = (b, H, "Radio Telescope Array")
    b = hab({}); H = mast(b, 9)
    for (gx, gz) in [(-8, -6), (-8, 6), (8, -6), (8, 6), (0, -7), (0, 7), (-10, 0)]:
        b[(gx, 0, gz)] = Bk("polished_basalt"); b[(gx, 1, gz)] = Bk("target"); b[(gx, 2, gz)] = Bk("end_rod", facing="up")
    for (dx, dz) in [(-1, -1), (1, -1), (-1, 1), (1, 1)]:
        for y in range(1, 7): b[(9 + dx, y, dz)] = Bk("iron_bars")
    for y in range(1, 7): b[(9, y, 0)] = Bk("iron_chain", axis="y")
    b[(9, 7, 0)] = Bk("anvil", facing="north"); b[(9, 0, 0)] = Bk("blast_furnace", facing="west"); b[(8, 1, 2)] = Bk("barrel", facing="up")
    pad(b, 11); STN["seismic"] = (b, H, "Seismic Monitoring Hut")
    b = hab({}); H = mast(b, 8)
    for i, (sx, sz) in enumerate([(-8, -4), (-8, 4), (8, -4), (8, 4)]):
        for dx in (-1, 0, 1):
            for dz in (-1, 0, 1):
                b[(sx + dx, 1, sz + dz)] = Bk("smooth_stone_slab", type="bottom") if (dx or dz) else Bk(["light_gray_concrete_powder", "gray_concrete_powder", "white_concrete_powder", "calcite"][i])
    for dx in (-1, 0, 1):
        for dz in (-1, 0, 1): b[(0 + dx, 1, -8 + dz)] = Bk("scaffolding", distance=0, bottom=False, waterlogged=False)
    for x in range(6, 9):
        for y in range(1, 4):
            for z in range(-9, -6):
                edge = x in (6, 8) or y == 3 or z in (-9, -7)
                b[(x, y, z)] = Bk("glass") if edge else (Bk("flowering_azalea") if y == 2 else Bk("moss_block"))
    for (px, pz) in [(-3, 6), (-2, 6), (-1, 6), (2, 6)]: b[(px, 1, pz)] = Bk("decorated_pot")
    pad(b, 11); STN["regolith"] = (b, H, "Regolith Sample Lab")

    for i, (stype, (blk, H, title)) in enumerate(STN.items()):
        mn = tuple(min(p[a] for p in blk) for a in range(3))
        assert max(p[1] for p in blk) == H and sum(1 for v in blk.values() if v[0] == "minecraft:lightning_rod") == 1
        open(os.path.join(OUT, f"data/moon/structure/station_{stype}.nbt"), "wb").write(structure_nbt(blk))
        jdump(f"moon/worldgen/template_pool/station_{stype}.json", {"elements": [{"element": {"element_type": "minecraft:single_pool_element",
              "location": f"moon:station_{stype}", "processors": {"processors": []}, "projection": "rigid"}, "weight": 1}], "fallback": "minecraft:empty"})
        jdump(f"moon/worldgen/structure/station_{stype}.json", {"type": "minecraft:jigsaw", "biomes": "#moon:surface", "max_distance_from_center": 20,
              "project_start_to_heightmap": "WORLD_SURFACE_WG", "size": 1, "spawn_overrides": {}, "start_height": {"absolute": mn[1] - 1},
              "start_pool": f"moon:station_{stype}", "step": "surface_structures", "terrain_adaptation": "beard_thin", "use_expansion_hack": False})
        jdump(f"moon/worldgen/structure_set/station_{stype}.json", {"placement": {"type": "minecraft:random_spread", "salt": 62301 + i, "separation": 16, "spacing": 40},
              "structures": [{"structure": f"moon:station_{stype}", "weight": 1}]})
        jdump(f"moon/predicate/people/in_{stype}.json", {"type": "minecraft:location_check", "predicate": {"structures": f"moon:station_{stype}"}})
        STN[stype] = (blk, H, title, mn)

    # station discovery: while a player stands inside a station that has no marker yet, find its antenna (the one lightning rod at the top)
    scan_offsets = [(dx, dz) for dx in range(-14, 15) for dz in range(-14, 15)]
    for s in ST:
        stype = s["stype"]; blk, H, title, mn = STN[stype]
        def at(x, y, z): return f"~{x} ~{y - H - 1} ~{z}"            # from the air block just above the antenna top
        def atf(x, y, z): return f"~{round(x, 3)} ~{round(y - H - 1, 3)} ~{round(z, 3)}"
        fn(f"people/scan_{stype}", "execute if entity @e[type=minecraft:marker,tag=moon.pstation,distance=..32] run return 0\n" + "\n".join(
            f"execute align xz positioned ~{dx + 0.5} 0 ~{dz + 0.5} positioned over world_surface if block ~ ~-1 ~ minecraft:lightning_rod run return run function {PFX}found_{stype}"
            for dx, dz in scan_offsets))
        found = [f'summon minecraft:marker {atf(0, 1, 0)} {{Tags:["moon.pstation","moon.pst_{stype}"]}}',
                 f"loot insert {at(3, 1, -1)} loot moon:people/station_{stype}",
                 "execute store result score #pr moon run random value 0..2"]
        x, y, z = (1, 1, 1)
        for ni, nm in enumerate(s["name_pool"]):
            found.append(f'execute if score #pr moon matches {ni} run summon minecraft:villager {atf(x, y, z)} {{Tags:["moon.npc","moon.pperson","moon.person.{s["key"]}"],'
                         f'CustomName:{{text:"{esc(nm)}",color:"{s["color"]}"}},CustomNameVisible:1b,PersistenceRequired:1b,Invulnerable:1b,NoAI:1b,Silent:1b,Rotation:[90f,0f],'
                         f'VillagerData:{{profession:"minecraft:{s["prof"]}",level:5,type:"minecraft:snow"}},Offers:{{Recipes:[]}}}}')
        found.append(f'summon minecraft:interaction {atf(x, y, z)} {{Tags:["moon.npc","moon.pperson","moon.pc.{s["key"]}"],width:0.9f,height:2.0f,response:1b}}')
        # screen inside the hab, on the north curved wall, facing south
        scr_txt = {"telescope": [("FAR-SIDE SIGNAL\\n", "yellow", True), ("tracking...  pulse at sunrise\\n", "white"), ("pattern: ", "gray"), ("NOT NATURAL", "red", True)],
                   "seismic": [("SEISMIC TRACE\\n", "light_purple", True), ("North Mine pulse  every 11 s\\n", "white"), ("amplitude ", "gray"), ("RISING", "gold", True)],
                   "regolith": [("SAMPLE ANALYSIS\\n", "gold", True), ("He-3  12 ppb   ilmenite 4%\\n", "white"), ("polar ice: ", "gray"), ("CONFIRMED", "green", True)]}[stype]
        txt = "[" + ",".join('{text:"%s",color:"%s"%s}' % (t, c, ",bold:true" if len(e) > 2 else "") for e in scr_txt for t, c in [e[:2]]) + "]"
        found.append(f'summon minecraft:text_display {atf(-1.5, 1.85, -1.35)} {{Tags:["moon.decor"],billboard:"fixed",Rotation:[0f,0f],background:{_argb(210, 4, 14, 30)},'
                     f'line_width:200,brightness:{{block:15,sky:15}},text:{txt},transformation:{{left_rotation:[0f,0f,0f,1f],right_rotation:[0f,0f,0f,1f],translation:[0f,0f,0f],scale:[0.32f,0.32f,0.32f]}}}}')
        found.append(f'tellraw @a[distance=..40] [{{text:"[Field station] ",color:"dark_aqua"}},{{text:"{title} - pressurised. Someone is inside.",color:"aqua"}}]')
        fn(f"people/found_{stype}", "\n".join(found))
    # station loot
    def E(item, w, lo=1, hi=1, comps=None):
        e = {"type": "minecraft:item", "name": f"minecraft:{item}", "weight": w}
        mods = []
        if hi > 1: mods.append({"type": "minecraft:set_count", "count": {"type": "minecraft:uniform", "min": lo, "max": hi}})
        if comps: mods.append({"type": "minecraft:set_components", "components": comps})
        if len(mods) == 1: e["modifier"] = mods[0]
        elif mods: e["modifier"] = {"type": "minecraft:sequence", "functions": mods}
        return e
    CANC = {"minecraft:item_model": "minecraft:glass_bottle", "minecraft:max_stack_size": 16, "minecraft:item_name": {"text": "Oxygen Canister", "color": "aqua"},
            "minecraft:custom_data": {"moon": {"o2": True}}, "minecraft:lore": [{"text": "+5 minutes of oxygen", "color": "gray", "italic": False}]}
    common = [E("command_block", 14, 1, 3, CANC), E("bread", 10, 2, 5), E("gold_ingot", 10, 1, 4), E("iron_ingot", 8, 1, 4), E("paper", 6, 2, 6)]
    extra = {"telescope": [E("spyglass", 4), E("redstone", 8, 3, 9), E("compass", 4), E("ender_pearl", 3, 1, 2)],
             "seismic": [E("sculk_sensor", 2), E("tnt", 3, 1, 2), E("rail", 6, 4, 10), E("diamond", 2)],
             "regolith": [E("glass_bottle", 8, 2, 6), E("bone_meal", 8, 4, 10), E("calcite", 6, 4, 12), E("test_block", 3, 1, 2, COMP["meteorite"])]}
    for stype in ("telescope", "seismic", "regolith"):
        jdump(f"moon/loot_table/people/station_{stype}.json", {"type": "minecraft:chest", "pools": [{"rolls": {"type": "minecraft:uniform", "min": 3, "max": 6}, "entries": common + extra[stype]}]})

    # ------------------------------------------------------------------ pressurised stations (oxygen hook)
    fn("people/inside", """
# as a player: 1 = inside a field station (near its floor marker and under a roof)
execute unless entity @e[type=minecraft:marker,tag=moon.pstation,distance=..6] run return 0
execute if function moon:exposed run return 0
return 1
""")
    fn("people/breathe", """
scoreboard players add @s moon.o2 10
execute if items entity @s armor.head minecraft:structure_block[minecraft:custom_data~{moon:{helmet:1b}}] unless items entity @s armor.head *[minecraft:custom_data~{moon:{lhelm:1b}}] if score @s moon.o2 matches 301.. run scoreboard players set @s moon.o2 300
execute if score @s moon.o2 matches 601.. run scoreboard players set @s moon.o2 600
execute unless items entity @s armor.head minecraft:structure_block[minecraft:custom_data~{moon:{helmet:1b}}] if score @s moon.o2 matches 16.. run scoreboard players set @s moon.o2 15
title @s actionbar [{text:"FIELD STATION ",color:"aqua",bold:true},{text:"pressurised - air refilling  ",color:"gray"},{score:{name:"@s",objective:"moon.o2"},color:"white"},{text:"s",color:"gray"}]
""")

    # ------------------------------------------------------------------ hooks
    fn("people/load", "\n".join(["scoreboard objectives add moon.ptalk trigger", "scoreboard objectives add moon.pmet dummy"] +
                                [f"scoreboard objectives add {p['quest']['obj']} dummy" for p in ALL if p.get("quest")]))
    fn("people/tick", "execute as @a[scores={moon.ptalk=1..}] at @s run function moon:people/talk")
    fn("people/second", "scoreboard players enable @a moon.ptalk\n" + "\n".join(
        f"execute as @a[gamemode=!spectator] at @s if dimension moon:moon if predicate moon:people/in_{s['stype']} run function {PFX}scan_{s['stype']}" for s in ST))
    # tests
    fn("people/test/report", f"""
data remove storage moon:dbg ppl
execute in moon:moon run forceload add {OUT_X - 60} {OUT_Z - 40} {OUT_X + 45} {OUT_Z + 45}
schedule function moon:people/test/report2 3s
""")
    fn("people/test/report2", f"""
execute in moon:moon positioned {OUT_X} 56 {OUT_Z} store result storage moon:dbg ppl.people int 1 if entity @e[type=minecraft:villager,tag=moon.pperson,distance=..95]
execute in moon:moon positioned {OUT_X} 56 {OUT_Z} store result storage moon:dbg ppl.boxes int 1 if entity @e[type=minecraft:interaction,tag=moon.pperson,distance=..95]
execute in moon:moon positioned {OUT_X} 56 {OUT_Z} store result storage moon:dbg ppl.kids int 1 if entity @e[type=minecraft:villager,tag=moon.pwalk,distance=..95]
execute in moon:moon run forceload remove {OUT_X - 60} {OUT_Z - 40} {OUT_X + 45} {OUT_Z + 45}
""")
    fn("people/test/spawn_now", f"""
execute in moon:moon run forceload add {OUT_X - 60} {OUT_Z - 40} {OUT_X + 45} {OUT_Z + 45}
schedule function moon:people/test/spawn_now2 3s
""")
    fn("people/test/spawn_now2", f"""
execute in moon:moon positioned {OUT_X} 56 {OUT_Z} run function moon:people/outpost_spawn
execute in moon:moon run forceload remove {OUT_X - 60} {OUT_Z - 40} {OUT_X + 45} {OUT_Z + 45}
""")
    return R, ST, STN, PEOPLE_POS

PEOPLE_R, PEOPLE_ST, PEOPLE_STN, PEOPLE_POS = _stage_people()
del _stage_people
