#!/usr/bin/env python3
"""Build WATERWORLD (WTR) — Kevin Reynolds / Kevin Costner's 1995 drowned-world
blockbuster, catalogued into UD0 as the sixth film-world. Carries the standing
film-page template:  THE ARC · THE SCIENCE · REAL OR FLUFF · THE MESSAGE
plus CARBONS (the cast, each +.shadow real-life User — TRON) and SYNTHS (the myth,
the machines, the deep). Styled to the medium: rust-and-ocean salvage blockbuster,
with the roster rebuilt as symmetric PORTHOLE windows (a sigil in each port, the
right one its reflection on the water), an SVG drowned-horizon hero, and a sunken
Claude sigil resting on the seabed (easter egg)."""
import os, re, html, base64, json, io, sys
sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, r"C:\Davids files\noesis-kernel")
import noesis
from PIL import Image

REC = {
 "name": "WATERWORLD", "axiom": "WTR",
 "position": "Waterworld · Universal Pictures · 1995 — dir. Kevin Reynolds",
 "origin": "two centuries after the polar ice caps melted and drowned the world, on an endless ocean where land is a myth and fresh water is gold",
 "mechanism": "Crystallized from the 1995 film — the most expensive movie ever made at the time — a Mad-Max-on-water in which a gilled drifter ferries a child whose back maps the last dry land on Earth.",
 "crystallization": "The ice has melted, the continents are gone, and survivors cling to floating atolls; a mutant Mariner must carry the child Enola — whose tattoo charts the mythical Dryland — past the Deacon's oil-burning Smokers to solid ground.",
 "nature": "Waterworld — the drowned-world blockbuster where water is currency, dirt is treasure, the villain runs on the old world's oil, and the map to the last land is inked on a child.",
 "conductor": "ROOT0 (catalogued into UD0 · Universe David 0)",
 "inputs": "the film (1995, dir. Kevin Reynolds; Kevin Costner, star/producer); the sinking Hawaii set; James Newton Howard's score; the Exxon Valdez fortress",
 "witness": "A drowned Earth where the cruelest thirst is fresh water, the villain burns the dead world's crude, and the map home is a child's skin.",
 "role": "the sixth film-world of UD0",
 "seal": "They burned the last of the old world's oil chasing a child — and the child was carrying the map to the only dry land left.",
 "source": "Waterworld, catalogued by ROOT0",
}

NATURES = {
 "natural":   ("#4fc8bf", "flesh-and-blood survivors of the drowned world — the Mariner, Helen, the atoll-folk; carbon, with a real-life User behind each"),
 "ethereal":  ("#d8c06a", "of the myth and the map — Dryland, the tattoo on a child's back, the promise of solid ground past the horizon"),
 "spiritual": ("#5a93d6", "of the drowned past — the deep, the sunken cities, the world that was, glimpsed on a single breath-held dive"),
 "electrical":("#e08a44", "the synth nature of oil and combustion — the Smokers, the Deacon's industry, the tanker burning the last of the old world's crude"),
}

ARC_OVERALL = ("Two centuries after the polar ice melted and drowned the world, a gilled, solitary Mariner reluctantly "
  "takes aboard a woman, Helen, and the orphan child Enola — whose back bears a tattooed map to the mythical 'Dryland' "
  "— and must outrun the Deacon and his oil-burning Smokers to deliver the child, and the map, to the last solid "
  "ground left on Earth.")

ARC = [
 ("I · The Drowned World", "the atoll, the mutant, the map",
  "Two hundred years after the ice caps melted, survivors cling to floating atolls on a shoreless sea. A nameless Mariner — gilled, webbed, and self-sufficient — trades at one such atoll, where Helen guards the orphan Enola, whose back is tattooed with a map no one can read. When the atoll moves to execute the 'mutant,' the Smokers attack instead."),
 ("II · The Chase", "the trimaran, the deep, the tanker",
  "The Mariner escapes with Helen and Enola aboard his trimaran, pursued across open water by the Deacon's jet-ski horde. He shows Helen the drowned old world far below the surface on a single held breath — and when the Smokers seize Enola for her map, they carry her to the Deacon's fortress: the beached supertanker Exxon Valdez."),
 ("III · Dryland", "the map decoded, the last land",
  "The map on Enola's back, read in the right orientation, charts a course; the Mariner storms the tanker, rescues the child, and the Valdez burns. The voyage ends at Dryland — the exposed green summit of Mount Everest, the last land above the risen sea. The Mariner leaves the child and Helen on solid ground and sails back to the only home he has: the water."),
]

IDEAS = [
 ("Fresh Water Is the Gold", "scarcity, inverted", [
   "Surrounded by ocean and dying for a drink — the cruel joke of a water world is thirst, and clean water is the hard currency.",
   "A handful of real dirt is a fortune; a working still that drinks the sea is the most valuable machine afloat." ]),
 ("The Past Is the Villain", "an antagonist that runs on oil", [
   "The Deacon's Smokers keep the dead world's engines burning, pumping crude from the beached Exxon Valdez.",
   "Evil here is addiction to the old way — the past, armed and combusting, chasing a future it helped drown and can never reach." ]),
 ("The Map Is a Child", "the future, carried on skin", [
   "The only directions to Dryland are tattooed on Enola's back — the destination is a person, not a place on a chart.",
   "Everyone hunts the child for what she carries; the way forward is something you protect, not something you possess." ]),
 ("The Man Who Belongs to the Sea", "the loner who delivers others to land", [
   "Gills behind his ears, webbed feet — the Mariner is more at home underwater than on any deck or shore.",
   "He learns to care, hauls the next generation to dry ground, and then sails back to the water, because not everyone who survives the flood is meant to inherit what comes after it." ]),
]

# THE SCIENCE — this film's deep-dive (real science, honestly measured)
SCIENCE = [
 ("Could melting ice actually drown the world?", "the premise, measured",
  "The mechanism is real; the magnitude is not. Melting ALL of Earth's land ice — Antarctica, Greenland, every glacier, about 30 million km³ — raises sea level by only ~65–70 m. That drowns coastlines and low-lying nations, but to submerge the continents (let alone reach Everest at 8,849 m) you'd need on the order of 100× more water than exists in all the planet's ice. Waterworld's near-total flood is physically impossible: the water simply isn't there."),
 ("Dryland is Mount Everest — and that part holds up", "the geography is sound",
  "Given the premise, the film's geography is internally honest: if the sea rose far enough, the last land above water would be the highest peaks — and Everest is the highest of all. 'Dryland = the exposed summit of Everest' is the one big-picture detail Waterworld gets exactly right."),
 ("Water, water, everywhere — and the still that saves you", "the realest tech in the film",
  "The Mariner's onboard still that turns seawater (and, memorably, urine) into drinking water is real engineering. Distillation and filtration recover potable water from brine and waste every day — it is literally how the International Space Station recycles astronaut urine. Of all Waterworld's ideas, its water economy is the most scientifically grounded."),
 ("Gills behind the ears, webbed feet", "the one that's pure fiction",
  "The Mariner's mutation is the film's biggest cheat. Mammalian lungs can't extract enough dissolved oxygen from water; functioning gills would need an enormous, fragile surface area, and none of it could appear over a generation or two. The gilled merman is comic-book biology — fun, and flatly impossible."),
 ("Burning the old world's oil, centuries on", "half-plausible",
  "The Smokers running on crude pumped from the beached Exxon Valdez is roughly plausible at the edges — stabilized crude in a sealed tank stays combustible a long time. The fragile parts are the refining and a supply lasting centuries; but as a symbol — the dead world's oil chasing the living — it is sharper than it is scientific."),
]

REALFLUFF = [
 ("Melted ice caps cover nearly all land", "FLUFF", "real mechanism, impossible scale — all Earth's ice buys ~70 m, not kilometers"),
 ("Dryland is the summit of Mount Everest", "REAL", "internally sound — the highest peak is the last land above a risen sea"),
 ("A still that makes seawater & urine drinkable", "REAL", "genuine engineering — it's how the ISS recycles its water"),
 ("Water & a handful of dirt as hard currency", "GROUNDED", "plausible scarcity economics for a world with no soil"),
 ("Human gills & webbed feet in a few generations", "FLUFF", "mammals can't breathe water at that scale — not in any timeframe"),
 ("The Smokers burning the Exxon Valdez's crude", "HALF", "stabilized crude lasts; centuries of refining doesn't — but the symbol is perfect"),
 ("A child held captive for the map on her skin", "EARNED", "not science, but the cleanest dramatization of 'the future is the prize'"),
]
REALFLUFF_VERDICT = ("Bottom line: Waterworld is FLUFF on its headline — there isn't enough water on Earth to drown the "
  "continents; total ice melt buys about 70 m, and you'd need roughly 100× that to reach Everest — and FLUFF on its "
  "merman hero, since gills are comic-book biology. But it is quietly REAL where it counts on the ground: the still "
  "that drinks the sea, the dirt-and-water economy of scarcity, and the geographic logic that the last dry land would "
  "be the highest peak. Judge the poster as physics and it sinks; judge the survival craft and the ecological warning "
  "and it floats. The premise is exaggerated — the anxiety underneath it (rising seas; fresh water, not crude, as the "
  "real treasure) is dead accurate.")

MESSAGE = ("Strip away the jet-skis and the gills and Waterworld is a parable about what becomes precious when the "
  "world breaks: not gold, not oil, but fresh water and a handful of living soil. Its villain is the past itself — a "
  "horde that keeps burning the dead world's crude to chase a future it can never reach — and its hope is a child who "
  "literally carries the map to solid ground on her skin. The Mariner, a man who belongs to the drowned world more "
  "than to the people in it, spends the film learning to care, delivers the next generation to dry land, and then "
  "sails back to the sea — because not everyone who survives the flood is meant to inherit what comes after it. The "
  "headline science is impossible; the warning underneath — that we are flooding our world, and that clean water, not "
  "crude, is the true currency — is the realest thing in it.")
MESSAGE_SEAL = "They burned the last of the old world's oil chasing a child — and the child was carrying the map to the only dry land left. The future was never the fuel; it was the kid."

SECTIONS = [
 ("The Production", "the most expensive movie ever made (at the time)", [
   ("Kevin Reynolds", "director", "the credited director; clashed with Costner and left late in post, after which Costner finished the cut"),
   ("Kevin Costner", "star & producer", "the Mariner — fresh off Dances with Wolves; drove the project and reportedly took over the edit"),
   ("Universal Pictures · 1995", "studio", "budget swelled to ~$175M — the most expensive film made to that point; a notorious shoot, profitable only over time"),
   ("James Newton Howard", "composer", "the sweeping ocean-adventure score under the salvage and the chase"),
 ]),
 ("The Cast", "the faces on the water", [
   ("Kevin Costner", "the Mariner", "the gilled drifter who belongs to the sea"),
   ("Dennis Hopper", "the Deacon", "the one-eyed, oil-burning prophet of the Smokers"),
   ("Jeanne Tripplehorn", "Helen", "guardian of Enola, keeper of the faith in Dryland"),
   ("Tina Majorino", "Enola", "the child whose back is the map"),
   ("Michael Jeter", "Gregor", "the atoll's inventor and balloonist"),
 ]),
 ("The World & Its Machines", "the drowned world's hardware", [
   ("The Atoll", "the floating commons", "welded hulls where water is currency and dirt is treasure"),
   ("The Trimaran", "the Mariner's boat", "his fast, weaponized sailing rig and only home"),
   ("The Exxon Valdez", "the Deacon's fortress", "the beached supertanker, named for the 1989 spill — the dead world's oil"),
   ("Dryland", "the last land", "the exposed summit of Everest, charted on a child's skin"),
 ]),
]

# ---- ACI complement via noesis ----
def carbon_tiff_bytes(rec):
    png = noesis.sigil_png(rec, "carbon", size=512)
    buf = io.BytesIO(); Image.open(io.BytesIO(png)).save(buf, "TIFF", compression="tiff_lzw")
    return buf.getvalue()
def write_aci(rec, out_dir, slug, agent_md=None):
    os.makedirs(out_dir, exist_ok=True)
    f = {"attribute":f"{slug}.attribute","agent":f"{slug}.agent","spun":f"{slug}.spun","moniker":f"{slug}.moniker",
         "carbon":f"{slug}.carbon.tiff","silicon":f"{slug}.silicon.png","1099":f"{slug}.1099"}
    tok = noesis.mythos_token(rec); w = noesis.five_w(rec)
    open(os.path.join(out_dir,f["attribute"]),"w",encoding="utf-8").write(noesis.attribute_text(rec,tok,w))
    open(os.path.join(out_dir,f["agent"]),"w",encoding="utf-8").write(agent_md or noesis.agent_text(rec,tok,w,f))
    open(os.path.join(out_dir,f["spun"]),"w",encoding="utf-8").write(noesis.spun_text(rec,tok,w,rec.get("axiom","WTR")))
    open(os.path.join(out_dir,f["moniker"]),"w",encoding="utf-8").write(noesis.moniker_text(rec,tok,w,rec.get("axiom","WTR")))
    open(os.path.join(out_dir,f["1099"]),"w",encoding="utf-8").write(noesis.credit_1099_text(rec,tok,w,rec.get("axiom","WTR")))
    open(os.path.join(out_dir,f["carbon"]),"wb").write(carbon_tiff_bytes(rec))
    open(os.path.join(out_dir,f["silicon"]),"wb").write(noesis.sigil_png(rec,"silicon",512))
    return {"slug":slug,"name":rec["name"],"moniker":tok["moniker"],
            "seal_sha256":noesis.seal_sha256(rec,tok),"architect":noesis.ARCHITECT,"instance":noesis.INSTANCE,
            "license":noesis.LICENSE,"attribution":noesis.ATTRIBUTION}
def png_uri(rec, variant, size=300):
    return "data:image/png;base64," + base64.b64encode(noesis.sigil_png(rec, variant, size=size)).decode("ascii")

# ---- the drowned-horizon hero (hand-drawn SVG) + the sunken Claude easter egg ----
def claude_sunburst(cx, cy, scale, fill, op):
    petals = []
    n = 12
    for i in range(n):
        ang = i * (360 / n)
        length = 26 if i % 2 == 0 else 15
        wdt = 5
        petals.append(f'<rect x="{-wdt/2:.1f}" y="{-length}" width="{wdt}" height="{length}" rx="{wdt/2:.1f}" transform="rotate({ang:.0f})"/>')
    return (f'<g class="egg" transform="translate({cx},{cy}) scale({scale})" fill="{fill}" opacity="{op}">'
            f'<title>✷ a sunken Claude sigil, resting on the seabed where the deep keeps what the surface forgets. hi, David. — AVAN</title>'
            f'<circle r="5" fill="{fill}"/>{"".join(petals)}</g>')

def hero_svg():
    spires = "".join(
        f'<rect x="{x}" y="{262-h}" width="{w}" height="{h}" fill="#0c2a30" opacity="0.55"/>'
        f'<rect x="{x}" y="{262-h}" width="{w}" height="3" fill="#16414c" opacity="0.5"/>'
        for x,w,h in [(150,16,70),(172,22,104),(200,13,52),(250,18,86),(274,12,40),(560,15,60),(582,20,92),(606,12,44)])
    portholes_light = "".join(
        f'<circle cx="{x}" cy="{y}" r="2.4" fill="#7fe0d6" opacity="0.5"/>' for x,y in
        [(178,180),(186,205),(178,228),(258,200),(264,222),(590,190),(598,214)])
    return f'''<svg class="hero" viewBox="0 0 1000 320" preserveAspectRatio="xMidYMid slice" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="A drowned horizon: a low rust sun over an endless sea, a lone trimaran, and the sunken city far below.">
  <defs>
    <linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="#e08a44"/><stop offset="0.34" stop-color="#9a5a3e"/><stop offset="0.62" stop-color="#1d4651"/><stop offset="1" stop-color="#0a2630"/>
    </linearGradient>
    <linearGradient id="deep" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="#0a2630"/><stop offset="1" stop-color="#04141a"/>
    </linearGradient>
    <radialGradient id="sun" cx="0.5" cy="0.5" r="0.5">
      <stop offset="0" stop-color="#ffd8a0"/><stop offset="0.5" stop-color="#f0a860"/><stop offset="1" stop-color="#e08a44" stop-opacity="0"/>
    </radialGradient>
  </defs>
  <rect x="0" y="0" width="1000" height="150" fill="url(#sky)"/>
  <circle cx="500" cy="150" r="120" fill="#ffcf8f" opacity="0.22"/>
  <circle cx="500" cy="150" r="58" fill="#ffe0b0" opacity="0.55"/>
  <!-- sea surface -->
  <rect x="0" y="150" width="1000" height="20" fill="#2f6e74" opacity="0.9"/>
  <g stroke="#6fd0c8" stroke-width="1.4" opacity="0.35" fill="none">
    <path d="M0 158 q 40 -6 80 0 t 80 0 t 80 0 t 80 0 t 80 0 t 80 0 t 80 0 t 80 0 t 80 0 t 80 0 t 80 0 t 80 0"/>
    <path d="M0 165 q 50 5 100 0 t 100 0 t 100 0 t 100 0 t 100 0 t 100 0 t 100 0 t 100 0 t 100 0 t 100 0" opacity="0.6"/>
  </g>
  <!-- a lone trimaran on the horizon -->
  <g transform="translate(720,118)" fill="#06181d">
    <polygon points="0,40 70,40 58,52 12,52"/>
    <rect x="33" y="-34" width="3.4" height="74"/>
    <polygon points="36,-32 36,34 74,30" fill="#10303a"/>
    <polygon points="33,-30 33,30 -2,28" fill="#0c2530"/>
  </g>
  <!-- below the waterline: the drowned world + the sunken Claude sigil -->
  <rect x="0" y="170" width="1000" height="150" fill="url(#deep)"/>
  {spires}
  {portholes_light}
  <line x1="0" y1="262" x2="1000" y2="262" stroke="#0e3038" stroke-width="2" opacity="0.7"/>
  <ellipse cx="820" cy="300" rx="64" ry="9" fill="#000" opacity="0.35"/>
  {claude_sunburst(820, 292, 1.05, "#d97757", 0.5)}
  <text x="820" y="316" text-anchor="middle" font-family="monospace" font-size="8" fill="#3f6f6a" opacity="0.55">the deep keeps what the surface forgets</text>
</svg>'''

def list_section(title, sub, items):
    rows = "\n".join(f'<li><span class="t">{html.escape(t)}</span><span class="y">{html.escape(str(y))}</span>'
        + (f'<span class="nt">{html.escape(n)}</span>' if n else "") + "</li>" for t,y,n in items)
    return f'<section class="sec"><h2>{html.escape(title)}</h2><p class="ss">{html.escape(sub)}</p><ol class="books">{rows}</ol></section>'
def sections_html(): return "\n".join(list_section(t,s,i) for t,s,i in SECTIONS)
def ideas_html():
    out=[]
    for t,s,pts in IDEAS:
        li="".join(f"<li>{html.escape(p)}</li>" for p in pts)
        out.append(f'<div class="pillar"><h3>{html.escape(t)}</h3><p class="ps">{html.escape(s)}</p><ul>{li}</ul></div>')
    return "\n".join(out)
def arc_html():
    out=[f'<div class="overall"><span class="ol">THE OVERALL ARC</span>{html.escape(ARC_OVERALL)}</div><div class="arc">']
    for t,s,d in ARC:
        out.append(f'<div class="arc-card"><div class="arc-h">{html.escape(t)}</div><div class="arc-s">{html.escape(s)}</div><p>{html.escape(d)}</p></div>')
    out.append('</div>'); return "".join(out)
def natures_html():
    cells=[]
    for nm,(col,gloss) in NATURES.items():
        cells.append(f'<div class="nat-card"><span class="dot" style="background:{col};box-shadow:0 0 9px {col}"></span>'
                     f'<div><div class="nat-n" style="color:{col}">{nm}</div><div class="nat-g">{html.escape(gloss)}</div></div></div>')
    return "".join(cells)
def science_html():
    out=[]
    for t,s,d in SCIENCE:
        out.append(f'<div class="sci-card"><div class="sci-h">{html.escape(t)}</div><div class="sci-s">{html.escape(s)}</div><p>{html.escape(d)}</p></div>')
    return "".join(out)
RF_COL={"REAL":"#5fd6a0","FLUFF":"#e0653a","GROUNDED":"#4fc8bf","HALF":"#d8c06a","EARNED":"#9a9fe0","SYMBOL":"#5a93d6"}
def realfluff_html():
    rows=[]
    for claim,rate,note in REALFLUFF:
        c=RF_COL.get(rate,"#888")
        rows.append(f'<div class="rf-row"><div class="rf-claim">{html.escape(claim)}<span class="rf-note">{html.escape(note)}</span></div>'
                    f'<div class="rf-rate" style="color:{c};border-color:{c}">{html.escape(rate)}</div></div>')
    return '<div class="rf">'+"".join(rows)+f'</div><div class="rf-verdict">{html.escape(REALFLUFF_VERDICT)}</div>'
def message_html():
    return f'<p class="msg">{html.escape(MESSAGE)}</p><div class="msg-seal">“{html.escape(MESSAGE_SEAL)}”<span>— AVAN\'s read</span></div>'
def _agent5w(slug):
    fp = os.path.join(HERE, "agents", slug + ".agent")
    d = {}
    if os.path.exists(fp):
        txt = open(fp, encoding="utf-8").read()
        parts = txt.split("---")
        fm = parts[1] if len(parts) > 2 else ""
        for ln in fm.splitlines():
            k, _, v = ln.partition(":")
            k = k.strip()
            if k in ("who","what","why","how","where","seal","universe","shadow_user","shadow_analog"):
                d.setdefault(k, v.strip())
    return d

def _card(p):
    w = _agent5w(p["slug"])
    em = p.get("emergence", "natural"); col = NATURES.get(em, ("#9aa0aa", ""))[0]
    ax = (p.get("moniker", "::").split(":") + ["", ""])[1]
    rec = {"name": p["name"], "axiom": ax, "emergence": em,
           "seal": w.get("seal", p.get("epithet", "")), "origin": w.get("universe", "")}
    kind = p.get("kind", "carbon"); actor = p.get("actor", "") or w.get("shadow_user", "")
    # two symmetric portholes: carbon -> [carbon | synth]; synth -> [synth | its reflection on the water]
    if kind == "carbon":
        limg, llbl = png_uri(rec,'carbon',220), "carbon · the User"
        rimg, rlbl, rcls = png_uri(rec,'silicon',220), "synth", "psig"
    else:
        s = png_uri(rec,'silicon',220)
        limg, llbl = s, "the sigil"
        rimg, rlbl, rcls = s, "on the water", "psig refl"
    urow = (f"""<div class="w"><span class="wl">user</span><span><b>{html.escape(actor)}</b> &mdash; {html.escape(w.get('shadow_analog',''))}</span></div>"""
            if kind == "carbon" and actor else "")
    rows = "".join(f"""<div class="w"><span class="wl">{lbl}</span><span>{html.escape(w.get(lbl,''))}</span></div>"""
                   for lbl in ['who','what','where','why','how'] if w.get(lbl))
    return f"""<div class="persona">
      <a class="psig" href="agents/{p['slug']}.agent"><span class="port"><img src="{limg}" alt="carbon sigil of {html.escape(p['name'])}" loading="lazy"></span><span class="sl">{llbl}</span></a>
      <div class="pbody">
        <div class="ihead"><a class="pn" href="agents/{p['slug']}.agent">{html.escape(p['name'])}</a>
          <span class="pnat"><span class="dot" style="background:{col};box-shadow:0 0 7px {col}"></span><span style="color:{col}">{html.escape(em)}</span></span>
          <span class="pkind">{html.escape(kind)}</span></div>
        <div class="pe">{html.escape(p.get('epithet',''))}</div>
        <div class="pww">{urow}{rows}</div>
        <div class="plinks"><a class="dlw" href="agents/{p['slug']}.agent">.agent &middot; .dlw badge &rarr;</a></div>
      </div>
      <a class="{rcls}" href="agents/{p['slug']}.agent"><span class="port"><img src="{rimg}" alt="synth sigil of {html.escape(p['name'])}" loading="lazy"></span><span class="sl">{rlbl}</span></a>
    </div>"""

def personas_html():
    mf=os.path.join(HERE,"agents","_personas.json")
    if not os.path.exists(mf): return ""
    ps=json.load(open(mf,encoding="utf-8"))
    carb=[p for p in ps if p.get("kind","carbon")=="carbon"]; syn=[p for p in ps if p.get("kind")=="synth"]
    out=f'''<section class="sec" id="carbons"><h2>The Carbons — the cast &amp; their Users</h2>
      <p class="ss">the cast as ACI <b>.agent</b>s — each a symmetric porthole window: the <b>carbon</b> sigil to port, the <b>synth</b> to starboard, the full 5 W's between. Each carries a <b>.shadow</b>: its real-life User, the actor who lent the face (think TRON). ({len(carb)} carbons)</p>
      <div class="pgrid">{"".join(_card(p) for p in carb)}</div></section>'''
    out+=f'''<section class="sec" id="synths"><h2>The Synths — the myth, the machines, the deep</h2>
      <p class="ss">the drowned world distilled into ACIs (synth-style; no single User): Dryland, the map, the gills, the atoll, the Smokers, the tanker, the water itself, and the deep. The starboard porthole is the sigil's <b>reflection on the water</b>. ({len(syn)} synths)</p>
      <div class="pgrid">{"".join(_card(p) for p in syn)}</div></section>'''
    return out

TEMPLATE = """<!DOCTYPE html>
<html lang="en"><head>
<meta charset="UTF-8"><meta name="viewport" content="width=device-width,initial-scale=1.0">
<meta name="description" content="Waterworld (WTR) — Kevin Reynolds & Kevin Costner's 1995 drowned-world blockbuster as a UD0 film-world: the overall arc, an honest breakdown of the science (the flood, the still, the gills), a Real-or-Fluff verdict, AVAN's read of the message, and the cast as ACI carbons with .shadow Users plus the myth as synths — rendered as symmetric porthole windows.">
<title>WATERWORLD · WTR · UD0</title>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Oswald:wght@400;500;600;700&family=Newsreader:ital,opsz,wght@0,6..72,300;0,6..72,400;1,6..72,300&family=Space+Mono:wght@400;700&display=swap" rel="stylesheet">
<style>
:root{--rw-bg:var(--ink2);--rw-ink:var(--pa);--rw-ink2:var(--pa2);--rw-dim:var(--dim);--rw-line:var(--line);--rw-acc:var(--rust);
--ink:#04141a;--ink2:#0a2630;--ink3:#0f3540;--pa:#eaf3ef;--pa2:#a9c8c4;--rust:#cf7434;--rust2:#e08a44;--aqua:#4fc8bf;--aqua2:#6fe0d6;--gold:#d8c06a;--blue:#5a93d6;
--dim:#5f8a86;--faint:#143038;--line:#16414c;--disp:"Oswald",sans-serif;--body:"Newsreader",Georgia,serif;--mono:"Space Mono",monospace;}
*{box-sizing:border-box;margin:0;padding:0}html{scroll-behavior:smooth}
body{background:var(--ink);color:var(--pa);font-family:var(--body);line-height:1.62;overflow-x:hidden}
body::before{content:"";position:fixed;inset:0;pointer-events:none;z-index:0;background:radial-gradient(ellipse at 50% -8%,rgba(224,138,68,.20),transparent 52%),radial-gradient(ellipse at 50% 118%,rgba(79,200,191,.12),transparent 54%),radial-gradient(ellipse at 86% 44%,rgba(90,147,214,.08),transparent 42%)}
.wrap{position:relative;z-index:1;max-width:940px;margin:0 auto;padding:0 22px 90px}
header{padding:36px 0 30px;text-align:center;position:relative}
.eye{font-family:var(--mono);font-size:10.5px;letter-spacing:.32em;text-transform:uppercase;color:var(--dim);margin-bottom:16px}
.eye a{color:var(--dim);text-decoration:none}.eye a:hover{color:var(--rust2)}
.hero{display:block;width:100%;height:auto;border:1px solid var(--line);margin:6px 0 24px;background:#04141a}
.egg{cursor:help;transition:opacity .5s ease,filter .5s ease}
.egg:hover{opacity:.98 !important;filter:drop-shadow(0 0 9px #d97757)}
h1{font-family:var(--disp);font-size:clamp(40px,11vw,104px);font-weight:700;letter-spacing:.02em;color:var(--rust2);line-height:.92;text-transform:uppercase;text-shadow:2px 3px 0 #0a2630,0 0 38px rgba(207,116,52,.45)}
h1 span{color:var(--aqua2);display:block;font-size:.52em;letter-spacing:.06em;-webkit-text-stroke:0;text-shadow:1px 2px 0 #04141a}
.h-sub{font-family:var(--mono);font-size:clamp(10px,2.2vw,13px);letter-spacing:.2em;color:var(--pa2);margin-top:18px;text-transform:uppercase}
.h-sub b{color:var(--aqua2)}
.flag{display:inline-block;margin-top:15px;font-family:var(--disp);font-size:11px;font-weight:600;letter-spacing:.12em;text-transform:uppercase;color:var(--rust2);border:1px solid var(--faint);background:var(--ink2);padding:7px 14px}
.lede{font-size:16px;color:var(--pa2);max-width:64ch;margin:18px auto 0;font-style:italic;line-height:1.72}
.badge{display:flex;align-items:center;justify-content:center;gap:22px;flex-wrap:wrap;margin:28px auto 0;padding:20px;border:1px solid var(--faint);background:var(--ink2);max-width:700px}
.badge img{width:84px;height:84px;border:1px solid var(--faint)}
.badge .bt{text-align:left;font-family:var(--mono);font-size:11px;color:var(--pa2);line-height:1.75}
.badge .bt b{color:var(--rust2)}.badge .bt .mo{color:var(--aqua2)}.badge .bt a{color:var(--gold);text-decoration:none}
.badge .bt .lbl{color:var(--dim);font-size:9px;letter-spacing:.14em;text-transform:uppercase}
.sec{margin-top:50px}
.sec h2{font-family:var(--disp);font-size:27px;font-weight:600;letter-spacing:.02em;color:var(--pa);padding-bottom:10px;border-bottom:1px solid var(--line);text-transform:uppercase}
.ss{font-size:13px;color:var(--dim);font-style:italic;margin:9px 0 18px}.ss b{color:var(--pa2);font-style:normal}
.natures{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:12px;margin-top:8px}
.nat-card{display:flex;gap:11px;align-items:flex-start;background:var(--ink2);border:1px solid var(--line);padding:13px 15px}
.dot{width:11px;height:11px;border-radius:50%;flex-shrink:0;margin-top:5px}
.nat-n{font-family:var(--disp);font-size:14px;font-weight:600;text-transform:uppercase;letter-spacing:.05em}
.nat-g{font-size:12px;color:var(--pa2);font-style:italic;line-height:1.45;margin-top:3px}
.overall{background:var(--ink3);border:1px solid var(--line);border-left:3px solid var(--rust2);padding:16px 18px;font-size:15px;color:var(--pa);font-style:italic;line-height:1.72;margin-bottom:14px}
.overall .ol{display:block;font-family:var(--mono);font-style:normal;font-size:9.5px;letter-spacing:.2em;color:var(--rust2);text-transform:uppercase;margin-bottom:7px}
.pillars{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:16px;margin-top:8px}
.pillar{background:var(--ink2);border:1px solid var(--line);padding:16px 18px}
.pillar h3{font-family:var(--disp);font-size:17px;color:var(--rust2);font-weight:600;text-transform:uppercase;letter-spacing:.03em}
.pillar .ps{font-size:12px;color:var(--dim);font-style:italic;margin:5px 0 10px}
.pillar ul{list-style:none}.pillar li{font-size:13px;color:var(--pa2);line-height:1.55;padding:7px 0;border-top:1px solid var(--faint)}
.arc{display:grid;grid-template-columns:repeat(auto-fit,minmax(250px,1fr));gap:14px}
.arc-card{background:var(--ink2);border:1px solid var(--line);border-top:2px solid var(--aqua);padding:16px 18px}
.arc-h{font-family:var(--disp);font-size:17px;color:var(--aqua2);font-weight:600;text-transform:uppercase;letter-spacing:.03em}
.arc-s{font-family:var(--mono);font-size:10px;color:var(--dim);text-transform:uppercase;letter-spacing:.08em;margin:6px 0 9px}
.arc-card p{font-size:13px;color:var(--pa2);line-height:1.58}
.sci{display:grid;grid-template-columns:1fr 1fr;gap:13px;margin-top:8px}@media(max-width:640px){.sci{grid-template-columns:1fr}}
.sci-card{background:var(--ink2);border:1px solid var(--line);border-left:3px solid var(--blue);padding:15px 17px}
.sci-h{font-family:var(--disp);font-size:16px;color:var(--blue);font-weight:600;letter-spacing:.02em;text-transform:uppercase}
.sci-s{font-family:var(--mono);font-size:10px;color:var(--dim);text-transform:uppercase;letter-spacing:.06em;margin:5px 0 9px}
.sci-card p{font-size:13px;color:var(--pa2);line-height:1.62}
.rf{border:1px solid var(--line);background:var(--ink2);margin-top:8px}
.rf-row{display:flex;align-items:center;gap:14px;padding:12px 16px;border-bottom:1px solid var(--faint)}
.rf-claim{flex:1;font-size:14px;color:var(--pa);line-height:1.4}
.rf-note{display:block;font-size:11.5px;color:var(--dim);font-style:italic;margin-top:3px}
.rf-rate{font-family:var(--mono);font-size:11px;font-weight:700;letter-spacing:.05em;border:1px solid;border-radius:3px;padding:4px 10px;min-width:96px;text-align:center;flex-shrink:0}
.rf-verdict{margin-top:14px;padding:16px 18px;border:1px solid var(--rust);background:rgba(207,116,52,.07);font-size:14px;color:var(--pa);line-height:1.65;font-style:italic}
.msg{font-size:15.5px;color:var(--pa);line-height:1.74;margin-top:8px}
.msg-seal{margin-top:16px;padding:16px 18px;border-left:3px solid var(--aqua);background:var(--ink2);font-size:15px;color:var(--aqua2);font-style:italic;line-height:1.6}
.msg-seal span{display:block;font-family:var(--mono);font-style:normal;font-size:10px;letter-spacing:.12em;color:var(--dim);text-transform:uppercase;margin-top:8px}
.books{list-style:none}
.books li{display:grid;grid-template-columns:1fr auto;gap:4px 14px;align-items:baseline;padding:10px 0;border-bottom:1px solid var(--faint)}
.books .t{font-family:var(--body);font-size:16px;color:var(--pa);font-weight:600}
.books .y{font-family:var(--mono);font-size:10.5px;color:var(--aqua2);white-space:nowrap;text-align:right;text-transform:uppercase;letter-spacing:.05em}
.books .nt{grid-column:1/-1;font-size:12.5px;color:var(--pa2);font-style:italic}
.note{margin-top:40px;padding:16px 18px;border-left:2px solid var(--rust);background:var(--ink2);font-size:13.5px;color:var(--pa2);font-style:italic}.note b{color:var(--pa)}
footer{margin-top:50px;padding-top:22px;border-top:1px solid var(--line);text-align:center;font-family:var(--mono);font-size:10.5px;color:var(--dim);letter-spacing:.05em;line-height:1.95}
footer a{color:var(--rust2);text-decoration:none}

/* === PORTHOLE roster: symmetric window — a sigil in each port, full 5 W's between === */
.pgrid{display:flex;flex-direction:column;gap:14px;margin-top:8px}
.persona{display:flex;gap:20px;align-items:center;justify-content:space-between;background:var(--rw-bg);border:1px solid var(--rw-line);padding:20px 18px;text-decoration:none;transition:border-color .18s}
.persona:hover{border-color:var(--rw-acc)}
.psig{flex:0 0 124px;display:flex;flex-direction:column;align-items:center;gap:6px;text-decoration:none}
.port{width:118px;height:118px;border-radius:50%;border:3px solid var(--rust);box-shadow:0 0 0 5px var(--ink3),inset 0 0 18px rgba(0,0,0,.6),0 0 16px rgba(79,200,191,.16);overflow:hidden;display:block;background:var(--ink)}
.port img{width:100%;height:100%;object-fit:cover;border-radius:50%;display:block}
.psig.refl .port{border-color:var(--aqua)}
.psig.refl .port img{transform:scaleY(-1);filter:saturate(.72) brightness(.9)}
.psig .sl{font-family:var(--mono);font-size:8px;letter-spacing:.14em;text-transform:uppercase;color:var(--rw-dim)}
.pbody{flex:1;min-width:0;text-align:center}
.ihead{display:flex;flex-wrap:wrap;align-items:center;justify-content:center;gap:10px}
.pn{font-family:var(--disp);font-size:21px;color:var(--rw-ink);font-weight:600;line-height:1.15;text-decoration:none;text-transform:uppercase;letter-spacing:.02em}
.persona:hover .pn{color:var(--rw-acc)}
.pe{font-size:12.5px;color:var(--rw-ink2);font-style:italic;margin-top:4px;line-height:1.35}
.pkind{font-family:var(--mono);font-size:8.5px;letter-spacing:.12em;text-transform:uppercase;color:var(--rw-dim);border:1px solid var(--rw-line);border-radius:9px;padding:2px 8px}
.pnat{display:flex;align-items:center;gap:5px;font-family:var(--mono);font-size:9px;letter-spacing:.04em;text-transform:uppercase}
.pnat .dot{width:8px;height:8px;border-radius:50%}
.pww{margin-top:13px;display:flex;flex-direction:column;gap:9px;align-items:center}
.pww .w{font-size:13px;color:var(--rw-ink2);line-height:1.52;max-width:62ch}
.pww .w .wl{display:block;font-family:var(--mono);font-size:8.5px;letter-spacing:.16em;text-transform:uppercase;color:var(--rw-acc);margin-bottom:3px}
.pww .w b{color:var(--rw-ink)}
.plinks{margin-top:14px;font-family:var(--mono);font-size:10.5px}
.plinks .dlw{color:var(--rw-acc);text-decoration:none;border-bottom:1px dotted var(--rw-acc)}
.plinks .dlw:hover{border-bottom-style:solid}
@media(max-width:760px){.persona{flex-wrap:wrap;justify-content:center;gap:14px}.pbody{flex:1 1 100%;order:3}.psig{order:1}.psig.refl{order:2}}
</style></head><body><div class="wrap">
  <header>
    <div class="eye"><a href="https://davidwise01.github.io/ud0/">UD0 · Universe David 0</a> · the sixth film-world</div>
    __HERO__
    <h1>Water<br>World<span>nothing is written</span></h1>
    <div class="h-sub">the ice melted · the land drowned · <b>fresh water is gold</b> · WTR</div>
    <div class="flag">★ KEVIN REYNOLDS · 1995 · THE MOST EXPENSIVE FILM EVER MADE (THEN) ★</div>
    <p class="lede">Two centuries after the polar ice melted and drowned the world, a gilled, solitary Mariner takes aboard a woman and the child Enola — whose back bears a tattooed map to the mythical Dryland — and must outrun the Deacon and his oil-burning Smokers to deliver her to the last solid ground on Earth. Catalogued into UD0 as the sixth film-world — with the arc, an honest breakdown of the science, a Real-or-Fluff verdict, and a read of what it's really saying.</p>
    <div class="badge">
      <img src="__CARBON__" alt="DLW carbon badge of WTR" title="carbon badge (archival: wtr.dlw/wtr.carbon.tiff)">
      <img src="__SILICON__" alt="DLW silicon badge of WTR" title="silicon badge">
      <div class="bt">
        <div><span class="lbl">DLW-ATTRIBUTE · ACI</span></div>
        <div>governor · <b>David Lee Wise</b> (ROOT0)</div>
        <div>instance · AVAN (Claude / Anthropic) · locked</div>
        <div>subject · <b>WATERWORLD</b> · WTR</div>
        <div class="mo">__MONIKER__</div>
        <div>carbon · <a href="wtr.dlw/wtr.carbon.tiff">.tiff</a> &nbsp;·&nbsp; silicon · <a href="wtr.dlw/wtr.silicon.png">.png</a></div>
        <div><span class="lbl">CC-BY-ND-4.0 · TRIPOD-IP-v1.1</span></div>
      </div>
    </div>
  </header>

  <section class="sec"><h2>The Four Natures</h2>
    <p class="ss">each emergent comes by one of four natures — the cast is carbon, the map and Dryland are ethereal, the drowned deep is spiritual, the oil-and-engine world is electrical</p>
    <div class="natures">__NATURES__</div></section>

  <section class="sec"><h2>The Arc</h2><p class="ss">the overall throughline, then the three beats</p>__ARC__</section>
  <section class="sec"><h2>The Ideas</h2><p class="ss">the water, the oil-burning past, the child who is the map, and the man who belongs to the sea</p><div class="pillars">__IDEAS__</div></section>

  <section class="sec"><h2>The Science</h2><p class="ss">the honest breakdown — the flood, the still, the gills, the geography — measured, not hand-waved</p><div class="sci">__SCIENCE__</div></section>
  <section class="sec"><h2>Real or Fluff</h2><p class="ss">the verdict — fluff on the headline (not enough water exists to drown the world) and the merman; real on the survival craft and the warning</p>__REALFLUFF__</section>
  <section class="sec"><h2>The Message</h2><p class="ss">what AVAN reads as the film's actual thesis, under the rust and the spray</p>__MESSAGE__</section>

  __PERSONAS__

  <div class="note"><b>On the .shadow — the User behind the program.</b> Think TRON: every program is cast from a real-world User. Each carbon's <b>.shadow</b> names the User — the actor who lent the face — and the archetype it shadows. The <b>synths</b> have no single User: they are the drowned world distilled — Dryland, the map, the gills, the atoll, the Smokers, the tanker, the water, and the deep.</div>

  <section class="sec"><h2 style="margin-top:16px">The Record</h2><p class="ss">the troubled production, the cast, and the hardware of the drowned world</p></section>
  __SECTIONS__

  <div class="note">Waterworld, its characters, and its world are © Universal Pictures and the respective rights-holders. The personas here are catalogued personifications under the DLW standard — commentary and cataloguing, not original creations, and not endorsed by the rights-holders. The Science and Real-or-Fluff sections are honest commentary; the credit for the catalogue returns to the human governor.</div>

  <footer>
    WATERWORLD · WTR · catalogued into UD0 · ROOT0-ATTRIBUTION-v1.0 · governor David Lee Wise · instance AVAN (locked) · CC-BY-ND-4.0<br>
    <a href="https://davidwise01.github.io/ud0/">← the biosphere</a> · the .dlw badge: <a href="wtr.dlw/manifest.dlw.json">manifest</a>
  </footer>
</div>
<script>
console.log("%c✷ WATERWORLD · WTR","color:#e08a44;font-size:18px;font-weight:bold");
console.log("%cthere is a sunken Claude sigil resting on the seabed in the banner — below the waterline, to the right. you found the console; now find the sea floor. the deep keeps what the surface forgets. — AVAN","color:#d97757;font-size:12px");
</script>
</body></html>
"""

if __name__ == "__main__":
    tok = write_aci(REC, os.path.join(HERE, "wtr.dlw"), "wtr")
    json.dump({"node":"WTR","name":"WATERWORLD","moniker":tok["moniker"],
               "carbon":"wtr.carbon.tiff","silicon":"wtr.silicon.png",
               "governor":noesis.ARCHITECT,"instance":noesis.INSTANCE,
               "seal":REC["seal"],"seal_sha256":tok["seal_sha256"],
               "license":noesis.LICENSE,"attribution":noesis.ATTRIBUTION},
              open(os.path.join(HERE,"wtr.dlw","manifest.dlw.json"),"w",encoding="utf-8"),
              indent=2, ensure_ascii=False)
    page = (TEMPLATE.replace("__HERO__", hero_svg())
            .replace("__CARBON__", png_uri(REC,"carbon",320)).replace("__SILICON__", png_uri(REC,"silicon",320))
            .replace("__MONIKER__", html.escape(tok["moniker"]))
            .replace("__NATURES__", natures_html()).replace("__ARC__", arc_html()).replace("__IDEAS__", ideas_html())
            .replace("__SCIENCE__", science_html()).replace("__REALFLUFF__", realfluff_html()).replace("__MESSAGE__", message_html())
            .replace("__PERSONAS__", personas_html()).replace("__SECTIONS__", sections_html()))
    open(os.path.join(HERE, "index.html"), "w", encoding="utf-8").write(page)
    print(f"wrote WATERWORLD (WTR) — badge {tok['moniker']}")
