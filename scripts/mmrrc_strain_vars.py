#!/usr/bin/env python3
"""Collect the variables an MMRRC strain-phenotype research prompt needs.

templates/mmrrc_strain_research.md asks a provider to mine the literature for
one distributed mouse line: which papers are actually about that stock, what the
allele does, which phenotypes have been observed at what age and on what
background, what was looked for and not found, and which mechanism nodes a link
could target.

Ten of its eleven variables are written by hand and kept in
templates/mmrrc_strains/<slug>.yaml, for the same reason the NAM-mining specs
are (scripts/nam_mining_vars.py): nothing in the repository can derive them. A
strain's alleles, the sub-lines it is confused with, the background confounds
that matter for its readouts, and which curated nodes are worth testing against
are the curator's judgement, read off the MMRRC catalogue record and the entry.

`mmrrc_url` is derived from `stock_id`, because a catalogue URL composed by hand
is one more string that can be wrong.

The eleventh, `link_slot_definitions`, is imported from nam_mining_vars rather
than re-emitted here. Both prompts ask a run to return the same
`ModelMechanismLink` object, so both have to describe it in the schema's own
words; a second copy of that emitter would be a second definition of every
slot, free to drift from the first.

    scripts/mmrrc_strain_vars.py 034848_5xfad_b6 --format entry
    scripts/mmrrc_strain_vars.py 034848_5xfad_b6 --format null
    scripts/mmrrc_strain_vars.py 034848_5xfad_b6 --format prompt

`--format prompt` renders the committed template through the client's own
TemplateProcessor, so a preview cannot drift from what a run would send. Print
it before spending a run: the prompt is the whole experiment.
"""

from __future__ import annotations

import argparse
import pathlib
import re
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / "src"))
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))

from nam_mining_vars import link_slot_definitions

from dismech.yaml_io import safe_load_path

TEMPLATE = pathlib.Path("templates/mmrrc_strain_research.md")
USE_CASES = pathlib.Path("templates/mmrrc_strains")

HAND_WRITTEN = (
    "stock_id",
    "common_name",
    "strain_nomenclature",
    "holding_centre",
    "allele_notes",
    "anchors_to_avoid",
    "background_and_confounds",
    "dismech_target",
    "candidate_nodes",
    "does_not_model",
)
DERIVED = ("mmrrc_url",)
GENERATED = ("link_slot_definitions",)

CATALOGUE = "https://www.mmrrc.org/catalog/sds.php?mmrrc_id={}"


def mmrrc_url(stock_id: str) -> str:
    """The catalogue page for a stock id such as `MMRRC:034848-JAX`.

    The catalogue keys on the bare number without its leading zeros or its
    holding-centre suffix, so the id is reduced to that rather than pasted in
    whole.
    """
    match = re.search(r"(\d{4,6})", stock_id)
    if not match:
        raise SystemExit(f"No stock number found in stock_id {stock_id!r}")
    return CATALOGUE.format(int(match.group(1)))


def use_case(slug: str) -> dict:
    """Load one strain spec, insisting on every variable the template needs."""
    spec_path = USE_CASES / f"{slug}.yaml"
    if not spec_path.is_file():
        available = (
            ", ".join(sorted(p.stem for p in USE_CASES.glob("*.yaml"))) or "none"
        )
        raise SystemExit(f"No strain spec {slug!r}. Available: {available}")
    spec = safe_load_path(spec_path)
    missing = [k for k in ("entry", *HAND_WRITTEN) if not spec.get(k)]
    if missing:
        raise SystemExit(f"{spec_path} is missing: {', '.join(missing)}")
    return spec


def variables(spec: dict) -> dict[str, str]:
    """Return every template variable for a strain."""
    values = {k: str(spec[k]).rstrip() for k in HAND_WRITTEN}
    values["mmrrc_url"] = mmrrc_url(spec["stock_id"])
    values["link_slot_definitions"] = link_slot_definitions()
    return values


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(
        description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter
    )
    ap.add_argument(
        "slug", help="strain spec in templates/mmrrc_strains/, without .yaml"
    )
    ap.add_argument(
        "--format",
        choices=("null", "entry", "prompt"),
        default="null",
        help=(
            "NUL-separated name=value records (default), the entry name, "
            "or the rendered prompt"
        ),
    )
    args = ap.parse_args(argv)

    if not TEMPLATE.is_file():
        print(f"{TEMPLATE} not found. Run from a dismech checkout.", file=sys.stderr)
        return 1

    spec = use_case(args.slug)
    if args.format == "entry":
        print(spec["entry"])
        return 0

    values = variables(spec)
    if args.format == "prompt":
        from deep_research_client.processing.template_processor import TemplateProcessor

        print(TemplateProcessor().render_template(TEMPLATE, values))
        return 0

    for name, value in values.items():
        sys.stdout.write(f"{name}={value}\0")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
