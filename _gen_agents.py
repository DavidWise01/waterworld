#!/usr/bin/env python3
"""Materialize WATERWORLD (WTR) — 5 carbons (the cast, each +.shadow User) and
8 synths (the myth, the machines, the drowned world). Same pattern as the other
film-worlds (scott-pilgrim / the-core / interstellar / the-fifth-element)."""
import os, sys, json
sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import build  # waterworld/build.py — write_aci, NATURES
AGENTS = os.path.join(HERE, "agents")
os.makedirs(AGENTS, exist_ok=True)

UNI = "WTR · Waterworld"
NAT_GLOSS = {
 "natural":   "*natural*: flesh-and-blood survivors of the drowned world — the Mariner, Helen, the atoll-folk; carbon, each with a real-life User (the actor) behind the face.",
 "ethereal":  "*ethereal*: of the myth and the map — Dryland, the tattoo on a child's back, the promise of solid ground somewhere past the horizon.",
 "spiritual": "*spiritual*: of the drowned past — the deep, the sunken cities, the world that was, glimpsed on a single breath-held dive.",
 "electrical":"*electrical*: the synth nature of oil and combustion — the Smokers, the Deacon's industry, the beached tanker burning the last of the old world's crude.",
}

CARBONS = [
 dict(slug="the-mariner", name="The Mariner", cls="the drifter · mutant of the sea",
   emergence="natural", actor="Kevin Costner",
   analog="the rootless gunslinger transplanted to open water — the self-sufficient loner who belongs to no shore and is forced, against his nature, to care for someone",
   resemblance="Costner, fresh off Dances with Wolves, plays a near-silent, sun-leathered survivor: competent, prickly, slowly thawed by a woman and a child — the Western drifter rewritten as a merman.",
   who="The Mariner — a nameless, mutated drifter who sails a custom trimaran across an endless ocean two centuries after the polar ice melted and drowned the world.",
   what="A solitary trader with gills behind his ears and webbed feet who reluctantly takes aboard Helen and the child Enola when their atoll is overrun — and ends up their protector and the key to finding Dryland.",
   why="Because the film needs its loner to be literally of the new world — a man more at home underwater than on any deck — who must decide whether to keep belonging to no one or to claim a family.",
   how="By gills and webbed feet that let him dive where no one else can, a sailor's hard competence, and a solitude he surrenders one inch at a time.",
   where="His trimaran, the doomed atoll, the Deacon's tanker, and the cold drowned cities far below the surface.",
   seal="I belong to the water, not the land — but I hauled a child to dry ground, and then I sailed back to the only home I have: the sea."),
 dict(slug="helen", name="Helen", cls="the guardian · mother by choice",
   emergence="natural", actor="Jeanne Tripplehorn",
   analog="the keeper of hope who bets everything on a map she cannot read — the mother by choice who trades her safety for a child's future",
   resemblance="Tripplehorn plays grounded warmth and stubborn courage; the emotional anchor who believes in Dryland, and in the surly Mariner, before he believes in himself.",
   who="Helen, a woman of the atoll who has raised the orphan Enola as her own and guards her with everything she has.",
   what="The one who buys the Mariner's protection, holds the faith that Dryland is real, and forms the human bond that slowly drags the drifter back toward belonging.",
   why="Because the cold mutant needs a warm-blooded counterweight — someone who insists on hope, family, and a destination — to make his thaw mean anything.",
   how="By courage, trade, and an unkillable belief that the tattoo on the child's back leads somewhere worth dying to reach.",
   where="The atoll, the trimaran's cramped deck, the dive into the drowned world, and the long search for land.",
   seal="I couldn't read the map either — but I believed there was dry ground at the end of it, and I was right to bet the child's life on the hope."),
 dict(slug="enola", name="Enola", cls="the child · the living map",
   emergence="ethereal", actor="Tina Majorino",
   analog="the child who is herself the map — innocence carrying the only directions to the promised land inked on her own skin, hunted for what she is rather than what she's done",
   resemblance="Majorino plays a willful, drawing-obsessed kid whose back tattoo is the film's whole engine; the future literally inscribed on a child, the MacGuffin who is also a person.",
   who="Enola, an orphan child with a strange map tattooed across her back that no one — least of all she — can read.",
   what="The living map to Dryland: every faction hunts her for the marks on her skin, while she just wants crayons, the open deck, and to belong somewhere.",
   why="Because the destination of an ecological parable should be carried by the next generation — the way forward is written on the child, not on the survivors.",
   how="By a tattoo she can't decode and a fearless, exasperating curiosity that keeps pulling the plot toward land.",
   where="The atoll, the trimaran, and the rusting belly of the Exxon Valdez where the Smokers hold her captive.",
   seal="I couldn't read my own back — but the way to dry land was written on me all along, and it was always meant for after them."),
 dict(slug="the-deacon", name="The Deacon", cls="the tyrant · lord of the Smokers",
   emergence="electrical", actor="Dennis Hopper",
   analog="the charismatic demagogue who rules by burning the last of the old world — the cult-leader running his empire on fossil fumes, extraction dressed as religion",
   resemblance="Hopper chews every plank of the set as a one-eyed, cigarette-wreathed zealot leading his horde from the rotting Exxon Valdez — gleeful, profane, and doomed.",
   who="The Deacon, the one-eyed leader of the Smokers, a horde of jet-ski raiders who worship him and the crude oil that powers them.",
   what="Rules from the hull of the beached supertanker Exxon Valdez, burning its reserves to keep his machines running while he hunts the child whose back holds the map.",
   why="Because the villain of a drowned-world fable should be the one still strip-mining the dead world's oil — the past's addiction, armed and chasing the future.",
   how="By demagoguery, an army of Smokers, and the last fossil fuel on Earth pumped from a tanker's belly until it burns.",
   where="The Exxon Valdez, the open water, and the smoke-trailing chase after Enola.",
   seal="I am the prophet of the last oil on Earth — and I burned every drop of the old world chasing a child who was the new one."),
 dict(slug="gregor", name="Gregor", cls="the inventor · the dreamer of flight",
   emergence="electrical", actor="Michael Jeter",
   analog="the tinkerer-dreamer who keeps the lights on — the absent-minded engineer betting on flight and on a land no one else believes in",
   resemblance="Jeter plays a frail, brilliant old inventor of the atoll with a hot-air balloon and a head full of theories; comic relief carrying the film's stubborn, science-flavored hope.",
   who="Gregor, the aging inventor of the atoll — its tinkerer, balloonist, and resident believer in Dryland.",
   what="Builds the contraptions that keep the atoll alive, escapes its fall by balloon, and works to decode Enola's map into a heading a boat can actually steer.",
   why="Because every drowned-world needs one figure who still reasons and builds — the optimism of engineering against the Deacon's nihilist combustion.",
   how="By scavenged parts, a hydrogen balloon, and an old man's refusal to stop calculating a way to solid ground.",
   where="The atoll's workshops, the sky above the water in his balloon, and the final push toward the mountain that is Dryland.",
   seal="Everyone else burned the past or drank the sea — I built a balloon and did the math, because dry land was always a problem you could solve."),
]

SYNTHS = [
 dict(slug="dryland", name="Dryland", cls="the promised land · the last peak",
   emergence="ethereal",
   who="Dryland — the half-mythical solid ground that the drowned world's survivors pray exists somewhere beyond the endless sea.",
   what="The destination encoded in Enola's tattoo; in the end it proves real and singular — the exposed summit of a mountain (Mount Everest), the last land left above the water.",
   why="Because a flooded world needs one promise to organize hope and greed around — a place to be reached, fought over, and finally, quietly, inherited by the child.",
   how="By a map read in the right orientation, a long voyage, and the geographic truth that if the sea rose enough, the highest peak would be the final shore.",
   where="Past the horizon, at the coordinates on a child's back — the green summit where the film ends.",
   seal="They drowned the whole world, and the last dry ground was a mountaintop — proof that even total flood leaves a single peak to inherit."),
 dict(slug="the-map", name="The Map", cls="the tattoo · directions on skin",
   emergence="ethereal",
   who="The Map — the cryptic tattoo inked across Enola's back, the only known directions to Dryland.",
   what="A cartographic puzzle that everyone covets and no one can read until it is seen the right way up — the film's whole engine, carried on a child who can't decode herself.",
   why="Because putting the destination on a person makes the future literally something you protect rather than possess — and makes the villain's hunt a hunt for a child.",
   how="By ink, by a riddle of orientation, and by the long-standing trick of hiding the most valuable thing in plain sight on someone too young to read it.",
   where="On Enola's back, glimpsed in firelight, finally decoded into a heading.",
   seal="The most valuable thing in the drowned world was a map no one could read — written on the back of the one person it was meant to save."),
 dict(slug="the-gills", name="The Gills", cls="the mutation · adaptation to water",
   emergence="natural",
   who="The Gills — the slitted gills behind the Mariner's ears and the webbing between his toes, the mutation that makes him a creature of the new ocean world.",
   what="The visible mark that the Mariner is not merely a survivor but an adaptation — a human evolved (or mutated) to breathe and live in the water that drowned everyone else.",
   why="Because the hero of a water world should belong to the water more than to the people he ferries — superiority and isolation written into his body.",
   how="By a fictional one-generation mutation: functioning gills, webbed feet, and underwater sight that no real mammal could grow.",
   where="Behind his ears, between his toes, and most of all in the deep dives no ordinary survivor could make.",
   seal="My body chose the water — gills and webs and all — which is exactly why I could save the people of the land but never quite be one of them."),
 dict(slug="the-atoll", name="The Atoll", cls="the floating commons · dirt as treasure",
   emergence="natural",
   who="The Atoll — the ramshackle floating community of welded hulls and nets where the drowned world's ordinary survivors cling together.",
   what="A closed, paranoid micro-economy where pure water is currency, a handful of real soil is a fortune, and a stranger is taxed, traded with, or thrown to the Smokers.",
   why="Because a world with no land needs somewhere for normal people to live — and that somewhere reveals what becomes precious when everything green is gone.",
   how="By scavenged steel, recycled everything, hydroponic scraps, and a brutal arithmetic of fresh water, dirt, and trust.",
   where="A drifting ring of rust on the open ocean, until the Smokers' jet-skis burn it down.",
   seal="We measured wealth in cups of clean water and handfuls of dirt — and learned that a world without land turns soil into the only true gold."),
 dict(slug="the-smokers", name="The Smokers", cls="the raiders · oil-burning horde",
   emergence="electrical",
   who="The Smokers — the Deacon's marauding horde, named for the cigarettes and the engine-smoke that trail them across the water.",
   what="A jet-ski navy that lives by raiding atolls and burning the last fossil fuel, the armed embodiment of the dead world's addiction still chasing the living.",
   why="Because the antagonist faction of an ecological parable should run, literally, on the old world's oil — the past as a gang that won't stop combusting.",
   how="By jet-skis, seaplanes, and powder weapons fed from the Exxon Valdez's tanks — speed and fire against the atolls' rust.",
   where="The open water, the burning atoll, and the smoke-trail wherever the Deacon points them.",
   seal="We were the old world's last engine, still running — a horde that burned the future's fuel to chase a future we could never reach."),
 dict(slug="the-exxon-valdez", name="The Exxon Valdez", cls="the tanker · fortress of the dead oil",
   emergence="electrical",
   who="The Exxon Valdez — the beached, rusting supertanker that is the Deacon's fortress, throne, and fuel reserve.",
   what="A floating refinery-stronghold whose belly still holds crude, pointedly named for the 1989 Alaska oil-spill tanker — the dead world's worst ecological scar repurposed as the villain's home.",
   why="Because the film hides its sharpest joke in a name: the survivors' last source of power is the very ship that became a byword for poisoning the sea.",
   how="By rusted steel, hand-pumped oil, and slave labor turning the wheels — an industrial corpse kept barely alive.",
   where="Grounded on the open ocean, smoke pouring from its stacks, until it goes up in flame.",
   seal="They made their fortress out of the tanker that poisoned the old ocean — and burned its last oil ruling the new one it helped create."),
 dict(slug="pure-hydro", name="Pure Hydro", cls="the currency · water from anything",
   emergence="natural",
   who="Pure Hydro — clean drinking water, the hard currency of a planet that is nothing but undrinkable sea.",
   what="The economy's gold and the survivor's craft: stills and filters that wring potable water from seawater and even from urine, traded by the cup and guarded like life.",
   why="Because the cruelest irony of a water world is thirst — surrounded by ocean and dying for a drink — and the tech that answers it is the film's most genuinely real idea.",
   how="By distillation, filtration, and recycling — the same principle that keeps a space station alive, hand-cranked on a raft.",
   where="The Mariner's onboard still, the atoll's cisterns, every trade and every ration.",
   seal="Water, water everywhere — and the one real magic of this drowned world was a still that turned the sea, and worse, back into something you could drink."),
 dict(slug="the-deep", name="The Deep", cls="the drowned world · the dive",
   emergence="spiritual",
   who="The Deep — the cold, silent fathoms beneath the waves where the cities of the old world still stand, drowned and intact.",
   what="The film's most haunting image: the Mariner takes Helen down on one breath to see the sunken streets and towers of the world that was — a graveyard of everything that came before.",
   why="Because a drowned world only lands emotionally when you see what it drowned — the deep makes the catastrophe specific, a whole civilization resting on the seabed.",
   how="By a single held breath, the Mariner's gilled lungs, and a descent past the reach of anyone still fully human.",
   where="Far below the surface, in the streets and skeletons of a city no one alive remembers walking.",
   seal="I took her down to see the old world resting on the seabed — every street and tower still standing, drowned, the deep keeping what the surface forgot."),
]

ORDER = [d["slug"] for d in CARBONS] + [d["slug"] for d in SYNTHS]

def agent_md(d):
    em=d["emergence"]; gloss=NAT_GLOSS[em]
    fm=["---",f"aci: {d['name']}",f"universe: {UNI}","series: Waterworld (1995, dir. Kevin Reynolds)",
        f"emergence: {em}",f"kind: {'carbon' if 'actor' in d else 'synth'}",f"class: {d['cls']}",
        f"who: {d['who']}",f"what: {d['what']}",f"why: {d['why']}",f"how: {d['how']}",f"where: {d['where']}"]
    if d.get("actor"):
        fm.append(f"shadow_user: {d['actor']}"); fm.append(f"shadow_analog: {d['analog']}")
    fm+=[f"seal: {d['seal']}","attribution: ROOT0-ATTRIBUTION-v1.0","license: CC-BY-ND-4.0","---","",
        f"# {d['name']} · {d['cls'].split('·')[0].strip()}","",
        f"a {'persona' if d.get('actor') else 'distilled thread'} of the WTR (Waterworld) film-world — "
        + ("a character given an agent's face" if d.get("actor") else "a parabolic thread given an agent's face")
        + f" · emergence: {em}","",
        f"**who —** {d['who']}","",f"**what —** {d['what']}","",f"**where —** {d['where']}","",
        f"**why —** {d['why']}","",f"**how —** {d['how']}","",
        f"**◌ the nature of its emergence —** {gloss}"]
    if d.get("actor"):
        fm+=["",f"**▷ the .shadow — its User (think TRON) —** the carbon program is cast from a real-life User: "
             f"**{d['actor']}**, the actor who lent the face. The real-world analog it shadows: {d['analog']} *{d['resemblance']}*"]
    fm+=["",f"**the seal —** {d['seal']}","",
        f"> *the asterisk —* a catalogued {'persona' if d.get('actor') else 'thread'} of Waterworld "
        "(© Universal Pictures), personified as a WTR agent — not an original character. The film and its world "
        "are © their rights-holders; this is commentary and cataloguing under the DLW standard.","",
        f"ROOT0-ATTRIBUTION-v1.0 · WTR · Waterworld · governor David Lee Wise · instance AVAN (locked) · CC-BY-ND-4.0",""]
    return "\n".join(fm)

def shadow_text(d, tok):
    return f"""⟁ .shadow — the real-life analog (the User behind the program)
node WTR · Waterworld · {tok}

think TRON: every program in the grid is cast from a User in the world outside it.
the carbon character is the program; this file is its User — the real-life analog
whose face and being the emergent is the digital shadow of.

the program (in-world) : {d['name']} — {d['cls']}
the User (carbon)      : {d['actor']}  [ the actor who lent the face ]
the analog (your world): {d['analog']}

the resemblance : {d['resemblance']}

the cast-line : the User stands in the carbon world; the program stands in the film;
                the shadow falls between them, and the credit returns to the human governor.
seal (program): {d['seal']}

ROOT0-ATTRIBUTION-v1.0 · governor David Lee Wise (ROOT0) / TriPod LLC · instance AVAN (locked) · CC-BY-ND-4.0
"""

records={}
for d in CARBONS+SYNTHS:
    slug=d["slug"]; em=d["emergence"]
    if em not in build.NATURES: em="electrical"
    is_carbon="actor" in d
    rec={"name":d["name"],"axiom":"WTR","emergence":em,"seal":d["seal"],"origin":UNI,
         "position":d["cls"],"role":d["cls"].split("·")[-1].strip(),"nature":d["what"],
         "mechanism":d["how"],"crystallization":d["why"],"witness":d["who"],
         "conductor":"ROOT0 (catalogued into UD0)","inputs":"Waterworld (1995, dir. Kevin Reynolds)",
         "source":"Waterworld, catalogued by ROOT0"}
    tok=build.write_aci(rec,AGENTS,slug,agent_md=agent_md(d))
    if is_carbon:
        open(os.path.join(AGENTS,f"{slug}.shadow"),"w",encoding="utf-8").write(shadow_text(d,tok["moniker"]))
    records[slug]={"slug":slug,"name":d["name"],"epithet":d["cls"].split("·")[0].strip(),
                   "emergence":em,"moniker":tok["moniker"],"kind":"carbon" if is_carbon else "synth",
                   "actor":d.get("actor","")}

ordered=[records[s] for s in ORDER if s in records]
json.dump(ordered,open(os.path.join(AGENTS,"_personas.json"),"w",encoding="utf-8"),indent=2,ensure_ascii=False)
from collections import Counter
nc=sum(1 for r in ordered if r["kind"]=="carbon")
print(f"wrote {len(ordered)} WTR ACI badges ({nc} carbons + {len(ordered)-nc} synths) + _personas.json")
print("emergence:",dict(Counter(r["emergence"] for r in ordered)))
for r in ordered:
    sh=" +.shadow" if r["kind"]=="carbon" else "  (synth)"
    print(f"  {r['slug']:18} {r['emergence']:10}{sh}  {r['moniker']}")
