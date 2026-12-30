#!/usr/bin/env python3
"""Build the disease trading cards in ``docs/explainers/cards/``.

A card is one self-contained HTML page for one disorder entry: a trigger, a
central mechanism, a signature finding, a treatment and a rarity score on the
front, and on the back a plain-language account of where each line came from.

Every displayed fact is read from the entry's YAML, and every quoted phrase is
asserted to be an exact fragment of it, so a card cannot be rebuilt from an
entry that no longer says what the card says: the build stops and names the
phrase. Three things are this script's own and are not in any entry: which row
of each section a card shows (the ``card_*`` recipes below, with the reason on
the card's back), the rarity stars (``TIERS``, from ``rate_per_100000``), and
the artwork.

The stars compare a rate with fixed thresholds whatever the record measures,
so a card always prints the population and the measure beside them: a
prevalence among exposed workers and an annual incidence in one country are
not the same claim.

To add a card, write a ``card_<name>`` recipe and add it to ``CARDS``, link the
new page from ``docs/explainers/index.md``, and run ``just check-explainers``.
Look at both faces in a browser: the card has a fixed size and nothing here
measures whether the text fits.

Usage
-----
    python scripts/make_disease_cards.py               # rebuild every card
    python scripts/make_disease_cards.py --root PATH   # in another checkout
"""

from __future__ import annotations

import base64
import html
import io
import math
import subprocess
from pathlib import Path

import typer
import yaml
from PIL import Image

REPO = Path(".")
CARD_DIR = Path("docs/explainers/cards")
LOGO_PATH = Path("docs/assets/images/dismech_logo_color.png")
LOGO_HEIGHT = 66
# The explainer gate's limit on one embedded data: URI.
MAX_LOGO_CHARS = 10 * 1024


def e(value: object) -> str:
    """HTML-escape a value for the page."""
    return html.escape(str(value))


def norm(text: object) -> str:
    """Collapse whitespace, so a folded YAML scalar compares as one line."""
    return " ".join(str(text).split())


def cap(text: str) -> str:
    return text[0].upper() + text[1:]


def pct(rate_per_100000: float) -> str:
    return f"{rate_per_100000 / 1000:g}%"


def logo_data_uri() -> str:
    """The project logo, shrunk so each card stays one small file."""
    image = Image.open(REPO / LOGO_PATH).convert("RGBA")
    width = round(image.width * LOGO_HEIGHT / image.height)
    image = image.resize((width, LOGO_HEIGHT), Image.LANCZOS)
    buffer = io.BytesIO()
    image.save(buffer, "PNG", optimize=True)
    uri = "data:image/png;base64," + base64.b64encode(buffer.getvalue()).decode()
    assert len(uri) < MAX_LOGO_CHARS, len(uri)
    return uri


# Lower bound in cases per 100,000, and the stars a rate at or above it earns.
TIERS = [(100, 1), (10, 2), (1, 3), (0.1, 4), (0, 5)]
STAR_RULE = (
    "Stars count from one (more than 1 in 1,000) to five (fewer than 1 in a million)"
)


def frag(text, piece):
    """Return ``piece`` only if it is an exact fragment of ``text``."""
    assert piece in norm(text), piece
    return piece


class Entry:
    def __init__(self, slug):
        self.slug = slug
        self.path = REPO / "kb/disorders" / f"{slug}.yaml"
        self.d = yaml.safe_load(self.path.read_text(encoding="utf-8"))
        self.date = subprocess.run(
            ["git", "-C", str(REPO), "log", "-1", "--format=%cs", "--", str(self.path)],
            capture_output=True,
            text=True,
            check=True,
        ).stdout.strip()

    def row(self, section, name):
        rows = [r for r in self.d[section] if r.get("name") == name]
        assert len(rows) == 1, (section, name)
        return rows[0]

    def triggers(self):
        return [
            r
            for r in self.d["environmental"]
            if any(
                m.get("environmental_effect") == "TRIGGERS"
                for m in r.get("influences_mechanisms", [])
            )
        ]

    def trigger(self, name):
        r = self.row("environmental", name)
        assert r in self.triggers(), name
        return r


# ---------------------------------------------------------------- artwork


def svg(body, defs=""):
    return (
        f'<svg viewBox="0 0 360 170" preserveAspectRatio="xMidYMid slice" aria-hidden="true">'
        f"<defs>{defs}</defs>{body}</svg>"
    )


def hexagon(x, y, s):
    pts = " ".join(
        f"{x + s * math.cos(math.pi / 3 * k):.1f},{y + s * math.sin(math.pi / 3 * k):.1f}"
        for k in range(6)
    )
    return f'<polygon class="be" points="{pts}"/>'


def art_granuloma():
    def ring(n, r, size, cls, phase=0.0, wob=0.0):
        out = []
        for i in range(n):
            a = phase + 2 * math.pi * i / n
            rr = r + wob * math.sin(i * 2.4)
            out.append(
                f'<circle class="{cls}" cx="{180 + rr * math.cos(a):.1f}" cy="{85 + rr * 0.8 * math.sin(a):.1f}" r="{size + (i % 3) * 0.6:.1f}"/>'
            )
        return "".join(out)

    particles = "".join(
        hexagon(*p)
        for p in [
            (180, 83, 6),
            (170, 92, 3.5),
            (191, 90, 3),
            (38, 30, 4),
            (66, 136, 3),
            (300, 36, 5),
            (328, 116, 3.5),
            (262, 146, 3),
            (96, 44, 2.5),
            (232, 22, 2.5),
        ]
    )
    return svg(
        '<rect width="360" height="170" fill="url(#bg)"/>'
        '<g class="web"><path d="M0 60 Q90 40 180 85 T360 70"/><path d="M0 128 Q110 146 180 85 T360 136"/>'
        '<path d="M60 0 Q120 60 180 85 T250 170"/><path d="M300 0 Q230 50 180 85 T90 170"/></g>'
        '<ellipse cx="180" cy="85" rx="62" ry="50" fill="url(#core)"/>'
        + ring(22, 64, 4.2, "lym", 0.1, 3)
        + ring(15, 53, 4.6, "lym", 0.3, 2)
        + ring(9, 36, 10.5, "mac", 0.2, 1.5)
        + ring(5, 17, 9, "mac", 0.9)
        + particles,
        '<radialGradient id="bg" cx="50%" cy="50%" r="75%"><stop offset="0" stop-color="#2b5560"/><stop offset=".55" stop-color="#143039"/><stop offset="1" stop-color="#0a1a21"/></radialGradient>'
        '<radialGradient id="core" cx="50%" cy="50%" r="50%"><stop offset="0" stop-color="#fff3c4"/><stop offset=".5" stop-color="#f2b84b" stop-opacity=".8"/><stop offset="1" stop-color="#f2b84b" stop-opacity="0"/></radialGradient>',
    )


def art_blood():
    """Red cells in a vessel, with carbon monoxide molecules among and on them."""
    cells = [
        (60, 46, 30, -18),
        (150, 34, 24, 12),
        (252, 50, 32, -8),
        (322, 118, 28, 20),
        (198, 108, 34, 6),
        (96, 122, 28, -24),
        (20, 112, 22, 10),
        (330, 30, 20, 30),
        (150, 152, 22, -5),
    ]
    out = [
        '<rect width="360" height="170" fill="url(#bg)"/>',
        '<g class="flow"><path d="M-10 40 Q120 10 200 60 T370 50"/><path d="M-10 110 Q100 150 210 100 T370 130"/></g>',
    ]
    for x, y, r, rot in cells:
        out.append(
            f'<g transform="rotate({rot} {x} {y})"><ellipse class="rbc" cx="{x}" cy="{y}" rx="{r}" ry="{r * 0.62:.1f}"/>'
            f'<ellipse class="dimple" cx="{x}" cy="{y + 1}" rx="{r * 0.48:.1f}" ry="{r * 0.26:.1f}"/></g>'
        )
    for x, y, a in [
        (60, 40, 20),
        (252, 44, -30),
        (198, 102, 10),
        (118, 78, 60),
        (296, 84, -50),
        (172, 66, 100),
        (32, 76, -20),
        (244, 142, 35),
        (336, 152, 0),
        (108, 20, -70),
    ]:
        dx, dy = 5.5 * math.cos(math.radians(a)), 5.5 * math.sin(math.radians(a))
        out.append(
            f'<line class="bond" x1="{x - dx:.1f}" y1="{y - dy:.1f}" x2="{x + dx:.1f}" y2="{y + dy:.1f}"/>'
            f'<circle class="atomc" cx="{x - dx:.1f}" cy="{y - dy:.1f}" r="4.6"/><circle class="atomo" cx="{x + dx:.1f}" cy="{y + dy:.1f}" r="4"/>'
        )
    return svg(
        "".join(out),
        '<radialGradient id="bg" cx="50%" cy="45%" r="80%"><stop offset="0" stop-color="#5a1a1f"/><stop offset=".6" stop-color="#2c0d12"/><stop offset="1" stop-color="#12060a"/></radialGradient>',
    )


def art_aquarium():
    """A fish tank: fish, plants, gravel, bubbles, and rod-shaped bacilli in the water."""
    out = [
        '<rect width="360" height="170" fill="url(#bg)"/>',
        '<polygon class="ray" points="70,0 120,0 60,170 -20,170"/><polygon class="ray" points="210,0 240,0 230,170 170,170"/>',
    ]
    for x, h, bend in [
        (40, 70, 14),
        (56, 96, -10),
        (72, 58, 8),
        (300, 84, -14),
        (318, 60, 10),
        (334, 100, -6),
    ]:
        out.append(
            f'<path class="plant" d="M{x} 160 Q{x + bend} {160 - h / 2:.0f} {x - bend / 2:.0f} {160 - h}"/>'
        )
    out.append(
        "".join(
            f'<circle class="gravel" cx="{x}" cy="{163 + (i % 3) * 2}" r="{6 + (i % 4)}"/>'
            for i, x in enumerate(range(0, 372, 12))
        )
    )
    out.append(
        '<g class="fish"><polygon points="232,84 262,66 256,84 262,102"/><ellipse cx="196" cy="84" rx="42" ry="20"/>'
        '<polygon class="fin" points="186,65 208,52 214,68"/><circle class="eye" cx="170" cy="79" r="4"/><circle class="pupil" cx="169" cy="79" r="1.8"/></g>'
    )
    for x, y, r in [
        (132, 60, 4),
        (124, 40, 3),
        (136, 22, 5),
        (282, 120, 3),
        (276, 96, 4.5),
        (20, 30, 3),
    ]:
        out.append(f'<circle class="bubble" cx="{x}" cy="{y}" r="{r}"/>')
    for x, y, a in [
        (96, 100, 30),
        (112, 128, -40),
        (140, 112, 80),
        (232, 132, 15),
        (264, 40, -25),
        (300, 26, 60),
        (84, 62, -70),
        (196, 136, 45),
        (236, 18, 10),
        (158, 140, -15),
        (324, 140, 75),
    ]:
        dx, dy = 6 * math.cos(math.radians(a)), 6 * math.sin(math.radians(a))
        out.append(
            f'<line class="rod" x1="{x - dx:.1f}" y1="{y - dy:.1f}" x2="{x + dx:.1f}" y2="{y + dy:.1f}"/>'
        )
    return svg(
        "".join(out),
        '<linearGradient id="bg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2f7fa8"/><stop offset=".6" stop-color="#15466b"/><stop offset="1" stop-color="#0a2338"/></linearGradient>',
    )


# ------------------------------------------------------------------ cards


def card_cbd():
    en = Entry("Chronic_Beryllium_Disease")
    d = en.d
    env = en.trigger("Occupational beryllium inhalation")
    other = [r["name"] for r in en.triggers() if r is not env]
    mech = en.row("pathophysiology", "Beryllium-Specific CD4+ T Cell Sensitization")
    phen = en.row("phenotypes", "Non-caseating pulmonary granulomas")
    tx = en.row("treatments", "Systemic corticosteroid therapy")
    agent = tx["treatment_term"]["therapeutic_agent"][0]["preferred_term"]
    assert len(d["genetic"]) == 1 and len(d["prevalence"]) == 1
    p = d["prevalence"][0]
    public = frag(
        p["notes"],
        "population-level prevalence in the unexposed general public is negligible",
    )
    return {
        "en": en,
        "art": art_granuloma(),
        "theme": ("#12323b", "#0c1d25", "#132a26", "#7fd4e0"),
        "moves": [
            (
                "Trigger",
                env["name"],
                "Carried in "
                + frag(
                    env["environment_context"]["preferred_term"],
                    "beryllium-containing dust and fume",
                )
                + ".",
            ),
            (
                "Central mechanism",
                mech["name"],
                frag(
                    mech["description"],
                    "Sensitization is necessary but not sufficient for CBD.",
                ),
            ),
            (
                "Signature finding",
                phen["name"],
                cap(
                    frag(
                        phen["description"],
                        "the pathological hallmark, indistinguishable from sarcoidosis",
                    )
                )
                + ".",
            ),
            (
                "Treatment",
                tx["name"],
                agent.capitalize()
                + ": "
                + frag(
                    tx["description"],
                    "the mainstay pharmacotherapy for symptomatic or progressive CBD",
                )
                + ".",
            ),
        ],
        "flavor": frag(
            env["description"],
            "even brief or low-level exposures can sensitize a genetically susceptible person",
        ),
        "rate": p["rate_per_100000"],
        "rarity": f"Common among exposed workers ({pct(p['rate_low'])}&ndash;{pct(p['rate_high'])})",
        "corner": ("Weakness", e(d["genetic"][0]["name"])),
        "sources": [
            (
                "Trigger.",
                f"The exposure &ldquo;{e(env['name'])}&rdquo; in the entry's environmental section, which the entry marks as triggering the disease. It also lists a second trigger: {e(other[0].lower())}.",
            ),
            (
                "Central mechanism.",
                f"The step &ldquo;{e(mech['name'])}&rdquo; in the entry's pathophysiology chain. Chosen because both exposure routes lead to it.",
            ),
            (
                "Signature finding.",
                f"The phenotype &ldquo;{e(phen['name'])}&rdquo;, which the entry itself calls the hallmark.",
            ),
            (
                "Treatment.",
                f"The treatment &ldquo;{e(tx['name'])}&rdquo; and its listed drug, which the entry calls the mainstay.",
            ),
            ("Weakness.", "The one gene in the entry's genetic section."),
            (
                "Rarity.",
                f"The entry's only prevalence record: {pct(p['rate_low'])}&ndash;{pct(p['rate_high'])} of {e(p['population'].lower())}. Its note adds that &ldquo;{e(public)}&rdquo;. {STAR_RULE}; this card's one star applies to exposed workers only.",
            ),
            (
                "Numbers and flavor text.",
                "Counts of the entry's mechanism steps, phenotypes and treatments; the italic line is quoted from its exposure description.",
            ),
        ],
    }


def card_co():
    en = Entry("Carbon_Monoxide_Poisoning")
    d = en.d
    env = en.trigger("Faulty heating appliances")
    mech = en.row("pathophysiology", "Carboxyhemoglobin formation")
    n_trig = len(en.triggers())
    assert all(
        m["target"] == mech["name"]
        for r in en.triggers()
        for m in r["influences_mechanisms"]
    )
    phen = en.row("phenotypes", "Headache")
    tx = en.row("treatments", "Normobaric high-flow oxygen")
    assert len(d["prevalence"]) == 1
    p = d["prevalence"][0]
    assert p["measure_type"] == "ANNUAL_INCIDENCE"
    marker = d["biochemical"][0]["name"]
    assert marker == "Carboxyhemoglobin"
    return {
        "en": en,
        "art": art_blood(),
        "theme": ("#3a1418", "#1c0b10", "#241016", "#ffb38a"),
        "moves": [
            (
                "Trigger",
                env["name"],
                cap(
                    frag(
                        env["description"],
                        "a leading source of unintentional CO poisoning",
                    )
                )
                + ".",
            ),
            (
                "Central mechanism",
                mech["name"],
                "CO binds hemoglobin with "
                + frag(
                    mech["description"], "an affinity roughly 200 times that of oxygen"
                )
                + ".",
            ),
            (
                "Signature finding",
                phen["name"],
                cap(
                    frag(
                        phen["description"],
                        "the most common presenting symptom of carbon monoxide poisoning",
                    )
                )
                + ".",
            ),
            (
                "Treatment",
                tx["name"],
                frag(
                    tx["description"],
                    "High-concentration oxygen delivered at normal atmospheric pressure is the first-line treatment.",
                ),
            ),
        ],
        "flavor": frag(
            d["description"],
            "a colorless, odorless gas produced by incomplete combustion of carbon-containing fuels",
        ),
        "rate": p["rate_per_100000"],
        "rarity": f"{p['rate_per_100000']:g} new cases per 100,000 a year",
        "place": e(p["population"]),
        "h1": 19,
        "corner": ("Marker", e(marker)),
        "sources": [
            (
                "Trigger.",
                f"The exposure &ldquo;{e(env['name'])}&rdquo; in the entry's environmental section. It is one of {n_trig} exposures the entry marks as triggering the disease; the others are fire smoke, vehicle exhaust, indoor generators and combustion, and methylene chloride.",
            ),
            (
                "Central mechanism.",
                f"The step &ldquo;{e(mech['name'])}&rdquo; in the entry's pathophysiology chain. Chosen because all {n_trig} triggers lead to it.",
            ),
            (
                "Signature finding.",
                f"The phenotype &ldquo;{e(phen['name'])}&rdquo;, which the entry calls the most common presenting symptom.",
            ),
            (
                "Treatment.",
                f"The treatment &ldquo;{e(tx['name'])}&rdquo;, which the entry calls first-line.",
            ),
            (
                "Marker.",
                "The first laboratory marker in the entry's biochemical section.",
            ),
            (
                "Rarity.",
                f"The entry's only prevalence record: about {p['rate_per_100000']:g} new cases per 100,000 people a year in the {e(p['population'])}. {STAR_RULE}, counted here on new cases per year, not on people living with the condition.",
            ),
            (
                "Numbers and flavor text.",
                "Counts of the entry's mechanism steps, phenotypes and treatments; the italic line is quoted from its description.",
            ),
        ],
    }


def card_aquarium():
    en = Entry("Aquarium_Granuloma")
    d = en.d
    env = en.trigger("Aquarium and fish-water exposure after skin trauma")
    assert len(en.triggers()) == 1
    mech = en.row("pathophysiology", "Granulomatous Dermal Inflammation")
    phen = en.row("phenotypes", "Sporotrichoid Nodular Lymphangitis")
    first = en.row("pathophysiology", "Dermal M. marinum Inoculation and Replication")
    tx = en.row("treatments", "Multidrug antimycobacterial therapy")
    assert len(d["prevalence"]) == 1 and len(d["infectious_agent"]) == 1
    p = d["prevalence"][0]
    assert p["measure_type"] == "ANNUAL_INCIDENCE"
    place = frag(p["population"], "Netherlands, 2011-2018")
    confirmed = frag(p["population"], "culture-confirmed")
    agent = d["infectious_agent"][0]
    frag(agent["description"], "cutaneous sporotrichoid infection")
    return {
        "en": en,
        "art": art_aquarium(),
        "theme": ("#123a5c", "#0a2036", "#0d2b33", "#9be0c9"),
        "moves": [
            (
                "Trigger",
                env["name"],
                cap(
                    frag(
                        d["description"],
                        "traumatic inoculation from contaminated freshwater, saltwater, fish, or aquaria",
                    )
                )
                + ".",
            ),
            (
                "Central mechanism",
                mech["name"],
                cap(
                    frag(mech["description"], "a chronic granulomatous tissue response")
                )
                + ".",
            ),
            (
                "Signature finding",
                phen["name"],
                cap(
                    frag(
                        phen["description"],
                        "lesions extending along superficial lymphatic drainage from the inoculation site",
                    )
                )
                + ".",
            ),
            (
                "Treatment",
                tx["name"],
                cap(
                    frag(tx["description"], "a species-directed multidrug oral regimen")
                )
                + ".",
            ),
        ],
        "flavor": frag(
            first["description"],
            "its low-temperature growth preference lets bacilli persist in acral skin and soft tissue",
        ),
        "rate": p["rate_per_100000"],
        "rarity": f"{p['rate_per_100000']:g} {confirmed} cases per 100,000 a year",
        "place": e(place),
        "art_h": 142,
        "corner": (
            "Agent",
            "<i>" + e(frag(first["description"], "M. marinum")) + "</i>",
        ),
        "sources": [
            (
                "Trigger.",
                f"The exposure &ldquo;{e(env['name'])}&rdquo; in the entry's environmental section, the only one the entry marks as triggering the disease. The line beneath it is from the entry's description.",
            ),
            (
                "Central mechanism.",
                f"The step &ldquo;{e(mech['name'])}&rdquo; in the entry's pathophysiology chain. Chosen because every skin finding and both routes of spread in the entry follow from it.",
            ),
            (
                "Signature finding.",
                f"The phenotype &ldquo;{e(phen['name'])}&rdquo;. The entry does not name a hallmark; chosen because its description of the organism singles out this sporotrichoid pattern.",
            ),
            (
                "Treatment.",
                f"The treatment &ldquo;{e(tx['name'])}&rdquo;, the entry's drug treatment for localized skin disease.",
            ),
            (
                "Agent.",
                f"The one organism in the entry's infectious agent section, <i>{e(agent['name'])}</i>, abbreviated as the entry abbreviates it.",
            ),
            (
                "Rarity.",
                f"The entry's only prevalence record: {p['rate_per_100000']:g} {confirmed} infections per 100,000 people a year, {e(place)}. {STAR_RULE}, counted here on new confirmed cases per year in one country.",
            ),
            (
                "Numbers and flavor text.",
                "Counts of the entry's mechanism steps, phenotypes and treatments; the italic line is quoted from its first mechanism step.",
            ),
        ],
    }


ICONS = ["&#9889;", "&#9881;", "&#9678;", "&#10010;"]

CSS = """
  * { box-sizing:border-box; }
  body { margin:0; min-height:100vh; display:flex; flex-direction:column; align-items:center; justify-content:center; gap:14px;
         background:radial-gradient(circle at 50% 30%, #25323d, #0d1217); color:#f4efe2;
         font:13px/1.3 "Trebuchet MS", "Segoe UI", system-ui, sans-serif; padding:24px; }
  .scene { width:400px; height:560px; perspective:1400px; }
  .tilt { width:100%; height:100%; transform-style:preserve-3d; transition:transform .15s ease-out; }
  .card { width:100%; height:100%; position:relative; transform-style:preserve-3d; transition:transform .7s cubic-bezier(.3,1.3,.5,1);
          border:0; padding:0; background:none; color:inherit; font:inherit; text-align:left; cursor:pointer; display:block; }
  .card.flipped { transform:rotateY(180deg); }
  .card:focus-visible { outline:3px solid #7fd4e0; outline-offset:6px; border-radius:20px; }
  .side { position:absolute; inset:0; border-radius:18px; padding:11px; backface-visibility:hidden; -webkit-backface-visibility:hidden; overflow:hidden;
          background:linear-gradient(135deg,#f6dc8a,#b8862a 30%,#fff1b8 50%,#a87420 72%,#e9c766);
          box-shadow:0 18px 40px rgba(0,0,0,.55), inset 0 0 0 1px rgba(255,255,255,.5); }
  .back { transform:rotateY(180deg); }
  .inner { height:100%; border-radius:10px; background:linear-gradient(170deg,var(--in1),var(--in2) 60%,var(--in3)); padding:10px 11px 8px;
           display:flex; flex-direction:column; position:relative; }
  .sheen { position:absolute; inset:0; border-radius:18px; pointer-events:none; mix-blend-mode:screen; opacity:0; transition:opacity .3s;
           background:linear-gradient(115deg, transparent 30%, rgba(127,212,224,.35) 44%, rgba(255,241,184,.5) 50%, rgba(240,150,200,.3) 56%, transparent 70%);
           background-size:250% 250%; background-position:var(--sx,50%) var(--sy,50%); }
  .scene:hover .sheen { opacity:1; }
  .top { display:flex; justify-content:flex-start; align-items:center; gap:8px; }
  .logo { flex:none; width:30px; height:30px; border-radius:50%; background:#fbf6e6; display:flex; align-items:center; justify-content:center;
          box-shadow:0 0 0 1.5px #d9b85a, 0 1px 4px rgba(0,0,0,.6); }
  .logo img { height:22px; width:auto; display:block; }
  h1 { font:800 var(--h1)/1.05 Georgia, serif; white-space:nowrap; margin:0; letter-spacing:.2px; text-shadow:0 1px 0 #000; }
  .type { font-weight:700; font-size:9px; text-transform:uppercase; letter-spacing:.09em; color:#0c1d25;
          background:var(--badge); padding:4px 8px; border-radius:20px; white-space:nowrap; position:absolute; top:7px; right:7px; }
  .art { position:relative; height:var(--art-h); margin:8px 0 0; border-radius:6px; overflow:hidden; border:2px solid #d9b85a; box-shadow:inset 0 0 18px #000; flex:none; }
  .art svg { width:100%; height:100%; display:block; }
  .web path { fill:none; stroke:#7fd4e0; stroke-opacity:.13; stroke-width:7; }
  .mac { fill:#e58f6a; stroke:#7a3420; stroke-width:1.2; }
  .lym { fill:#8a7fd6; stroke:#2d2670; stroke-width:1; }
  .be { fill:#bff3ff; stroke:#fff; stroke-width:.8; filter:drop-shadow(0 0 3px #7fd4e0); }
  .flow path { fill:none; stroke:#ff8a7a; stroke-opacity:.12; stroke-width:26; }
  .rbc { fill:#d8433f; stroke:#7d1518; stroke-width:1.5; }
  .dimple { fill:#a82526; opacity:.75; }
  .bond { stroke:#f4efe2; stroke-width:2.2; }
  .atomc { fill:#33373d; stroke:#f4efe2; stroke-width:1.1; }
  .atomo { fill:#dff3ff; stroke:#5b8aa8; stroke-width:1; filter:drop-shadow(0 0 3px #bfe6ff); }
  .ray { fill:#bfe9ff; opacity:.09; }
  .plant { fill:none; stroke:#3fae7c; stroke-width:6; stroke-linecap:round; }
  .gravel { fill:#3d3527; stroke:#241f16; stroke-width:1; }
  .fish { fill:#f2a23c; stroke:#8a4a10; stroke-width:1.4; stroke-linejoin:round; }
  .fish .fin { fill:#f6c26a; }
  .fish .eye { fill:#fff; stroke:#8a4a10; } .fish .pupil { fill:#111; stroke:none; }
  .bubble { fill:rgba(255,255,255,.12); stroke:#d6f3ff; stroke-width:1; }
  .rod { stroke:#ff6f9c; stroke-width:3.4; stroke-linecap:round; filter:drop-shadow(0 0 2px #ff9fc0); }
  .strip { display:flex; justify-content:space-between; font-size:9.5px; color:#0c1d25; background:linear-gradient(90deg,#e9c766,#fff1b8,#e9c766);
           padding:3px 9px; border-radius:0 0 6px 6px; margin:0 6px 6px; font-weight:700; }
  .move { display:flex; gap:9px; padding:5px 0; border-top:1px solid rgba(233,199,102,.25); }
  .ico { flex:none; width:26px; height:26px; border-radius:50%; background:radial-gradient(circle at 35% 30%,#fff1b8,#b8862a);
         color:#0c1d25; font-size:14px; display:flex; align-items:center; justify-content:center; margin-top:2px; }
  .kind { font-size:8.5px; font-weight:700; text-transform:uppercase; letter-spacing:.1em; color:#e9c766; }
  .mname { font:700 13px/1.15 Georgia, serif; }
  .mtext { font-size:10.5px; color:#d0d6d6; }
  .flavor { margin-top:auto; font:italic 10.5px/1.3 Georgia, serif; color:#d9cfae; border-top:1px solid rgba(233,199,102,.25); padding-top:5px; }
  .foot { display:flex; justify-content:space-between; align-items:flex-end; font-size:9.5px; color:#aab8ba; margin-top:5px; gap:8px; }
  .stars { color:#f6dc8a; font-size:14px; letter-spacing:1px; text-shadow:0 0 6px rgba(246,220,138,.7); }
  .stars .off { color:rgba(255,255,255,.16); text-shadow:none; }
  .place { white-space:nowrap; margin-left:4px; vertical-align:2px; }
  .weak { text-align:right; flex:none; } .weak b { color:#f4efe2; }
  .back h2 { font:800 15px Georgia, serif; margin:2px 0 6px; color:#f6dc8a; }
  .back ul { list-style:none; margin:0; padding:0; font-size:10.5px; line-height:1.34; color:#d0d6d6; }
  .back li { padding:4px 0; border-top:1px solid rgba(233,199,102,.2); }
  .back li b { color:#f4efe2; }
  .hint { font-size:11px; color:#8fa1a5; }
  @media (prefers-reduced-motion: reduce) { .card, .tilt { transition:none; } .sheen { display:none; } }
  @media print { body { background:#fff; } .hint { display:none; } }
"""

JS = """
(function () {
  var scene = document.querySelector('.scene'), tilt = document.querySelector('.tilt'), card = document.querySelector('.card');
  card.addEventListener('click', function () { card.classList.toggle('flipped'); });
  if (window.matchMedia('(prefers-reduced-motion: reduce)').matches) return;
  scene.addEventListener('mousemove', function (ev) {
    var r = scene.getBoundingClientRect(), x = (ev.clientX - r.left) / r.width, y = (ev.clientY - r.top) / r.height;
    tilt.style.transform = 'rotateX(' + ((0.5 - y) * 10) + 'deg) rotateY(' + ((x - 0.5) * 12) + 'deg)';
    scene.style.setProperty('--sx', (100 - x * 100) + '%'); scene.style.setProperty('--sy', (100 - y * 100) + '%');
  });
  scene.addEventListener('mouseleave', function () { tilt.style.transform = ''; });
})();
"""


def render(c):
    en = c["en"]
    d = en.d
    stars = next(s for lo, s in TIERS if c["rate"] >= lo)
    star_html = (
        "&#9733;" * stars + '<span class="off">' + "&#9733;" * (5 - stars) + "</span>"
    )
    moves = "".join(
        f'<div class="move"><div class="ico">{ico}</div><div><div class="kind">{kind}</div>'
        f'<div class="mname">{e(name)}</div><div class="mtext">{e(text)}</div></div></div>'
        for ico, (kind, name, text) in zip(ICONS, c["moves"])
    )
    sources = "".join(f"<li><b>{a}</b> {b}</li>" for a, b in c["sources"])
    in1, in2, in3, badge = c["theme"]
    place = f' <span class="place">{c["place"]}</span>' if c.get("place") else ""
    mondo = d["disease_term"]["term"]["id"].split(":")[1]
    page = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>dismech card: {e(d["name"])}</title>
<style>
  :root {{ --in1:{in1}; --in2:{in2}; --in3:{in3}; --badge:{badge}; --art-h:{c.get("art_h", 150)}px; --h1:{c.get("h1", 20)}px; }}{CSS}</style>
</head>
<body>
<div class="scene"><div class="tilt">
<button class="card" type="button" aria-label="{e(d["name"])} card. Press to turn it over.">
  <div class="side front"><div class="inner">
    <div class="top"><span class="logo"><img src="{logo_data_uri()}" alt="DisMech"></span><h1>{e(d["name"])}</h1></div>
    <div class="art">{c["art"]}<span class="type">{e(d["category"])}</span></div>
    <div class="strip"><span>{len(d["pathophysiology"])} mechanism steps</span><span>{len(d["phenotypes"])} phenotypes</span><span>{len(d["treatments"])} treatments</span></div>
    {moves}
    <div class="flavor">&ldquo;&hellip;{e(c["flavor"])}&hellip;&rdquo;</div>
    <div class="foot">
      <span><span class="stars" aria-label="Rarity {stars} of 5">{star_html}</span>{place}<br>{c["rarity"]}</span>
      <span class="weak">{c["corner"][0]}: <b>{c["corner"][1]}</b><br>DisMech &middot; No. {e(mondo)}</span>
    </div>
  </div><div class="sheen"></div></div>
  <div class="side back"><div class="inner">
    <h2>Where each line comes from</h2>
    <ul>{sources}</ul>
    <div class="foot" style="margin-top:auto"><span>Source: the DisMech entry for {e(d["name"])}, as of {en.date}.</span></div>
  </div></div>
</button>
</div></div>
<div class="hint">Click the card to turn it over.</div>
<script>{JS}</script>
</body>
</html>
"""
    out = REPO / CARD_DIR / f"{en.slug}.html"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(page, encoding="utf-8")
    typer.echo(
        f"{out.relative_to(REPO)}: {len(page.encode()):,} bytes, {stars} star(s)"
    )


CARDS = (card_cbd, card_co, card_aquarium)


def main(
    root: Path = typer.Option(Path("."), help="Repository checkout to build in."),
) -> None:
    """Rebuild every disease card from its entry."""
    global REPO
    REPO = root
    for make in CARDS:
        render(make())


if __name__ == "__main__":
    typer.run(main)
