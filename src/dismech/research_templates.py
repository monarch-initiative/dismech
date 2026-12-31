"""Choose the prompt template a disease deep-research run uses.

Every provider gets the full template unless the run asks for another. The
exceptions are the providers in ``PROVIDER_TEMPLATES``: Asta takes a bare topic
string rather than instructions, and Elicit and ToxIndex have their own
templates. They get those unless told otherwise.

Asking for another template is for an endpoint or model that cannot take the
full prompt: a local model with a small context window, or a service that
limits prompt size. Unsloth Studio served phi-4 in 8,192 tokens on an 8 GB
GPU, and the full template is about 6,400 prompt tokens before any source is
read, so such a run plans, fetches, and then fails. The short template is
about 800 tokens.

The recipe passes the choice as the ``dr_template`` setting::

    just dr_template=short research-disorder unsloth Sarcoidosis
    DISMECH_RESEARCH_TEMPLATE=short just research-disorder unsloth Sarcoidosis
    just dr_template=templates/my_template.md research-disorder unsloth Sarcoidosis
"""

from __future__ import annotations

import sys
from pathlib import Path

#: Templates that can be asked for by name.
NAMED_TEMPLATES = {
    "full": "disease_pathophysiology_research.md",
    "short": "disease_pathophysiology_research_short.md",
}

#: Providers whose input is not the full template's instructions.
PROVIDER_TEMPLATES = {
    "asta": "disease_pathophysiology_research_asta.md",
    "elicit": "disease_pathophysiology_research_elicit.md",
    "toxindex": "disease_pathophysiology_research_toxindex.md",
}


def template_for(provider: str, choice: str = "", templates_dir: Path = Path("templates")) -> Path:
    """Return the template a run should use.

    With no choice, the full template, except for providers listed in
    ``PROVIDER_TEMPLATES``:

    >>> str(template_for("unsloth"))
    'templates/disease_pathophysiology_research.md'
    >>> str(template_for("asta"))
    'templates/disease_pathophysiology_research_asta.md'

    A name in ``NAMED_TEMPLATES`` picks that template, for any provider:

    >>> str(template_for("unsloth", "short"))
    'templates/disease_pathophysiology_research_short.md'
    >>> str(template_for("asta", "full"))
    'templates/disease_pathophysiology_research.md'

    Anything else is a path to a template file, which must exist:

    >>> template_for("unsloth", "no/such/template.md")
    Traceback (most recent call last):
    ...
    ValueError: dr_template 'no/such/template.md' is neither a template name (full, short) nor an existing file
    """
    choice = choice.strip()
    if not choice:
        return templates_dir / PROVIDER_TEMPLATES.get(provider, NAMED_TEMPLATES["full"])
    if choice in NAMED_TEMPLATES:
        return templates_dir / NAMED_TEMPLATES[choice]
    path = Path(choice)
    if path.is_file():
        return path
    names = ", ".join(NAMED_TEMPLATES)
    raise ValueError(f"dr_template {choice!r} is neither a template name ({names}) nor an existing file")


def main(argv: list[str] | None = None) -> int:
    """Print the template path for ``PROVIDER [CHOICE [TEMPLATES_DIR]]``; exit 2 if the choice is bad."""
    args = list(sys.argv[1:] if argv is None else argv)
    if not 1 <= len(args) <= 3:
        print("usage: python -m dismech.research_templates PROVIDER [CHOICE [TEMPLATES_DIR]]", file=sys.stderr)
        return 2
    provider = args[0]
    choice = args[1] if len(args) > 1 else ""
    templates_dir = Path(args[2]) if len(args) > 2 else Path("templates")
    try:
        print(template_for(provider, choice, templates_dir))
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
