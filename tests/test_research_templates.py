"""`research-disorder` sends the full template unless the run asks for another."""

import re
from pathlib import Path

import pytest

from dismech.research_templates import (
    NAMED_TEMPLATES,
    PROVIDER_TEMPLATES,
    main,
    template_for,
)

ROOT = Path(__file__).parent.parent
TEMPLATES = ROOT / "templates"


@pytest.mark.parametrize("provider", ["unsloth", "falcon", "claude_code", "perplexity", "cborg"])
def test_other_providers_get_the_full_template_by_default(provider):
    assert template_for(provider, "", TEMPLATES) == TEMPLATES / "disease_pathophysiology_research.md"


@pytest.mark.parametrize("provider", ["asta", "elicit", "toxindex"])
def test_a_provider_with_its_own_template_gets_it_by_default(provider):
    assert template_for(provider, "", TEMPLATES) == TEMPLATES / f"disease_pathophysiology_research_{provider}.md"


@pytest.mark.parametrize("name", sorted(NAMED_TEMPLATES))
def test_a_named_template_is_used_for_any_provider(name):
    for provider in ("unsloth", "asta"):
        assert template_for(provider, name, TEMPLATES) == TEMPLATES / NAMED_TEMPLATES[name]


def test_every_template_the_module_can_return_exists():
    for filename in [*NAMED_TEMPLATES.values(), *PROVIDER_TEMPLATES.values()]:
        assert (TEMPLATES / filename).is_file(), filename


def test_a_path_to_a_template_file_is_used_as_given(tmp_path):
    custom = tmp_path / "custom.md"
    custom.write_text("# {disease_name}\n")

    assert template_for("unsloth", str(custom), TEMPLATES) == custom


def test_a_choice_that_is_neither_a_name_nor_a_file_stops_the_run(capsys):
    assert main(["unsloth", "shrot", str(TEMPLATES)]) == 2
    assert "neither a template name (full, short) nor an existing file" in capsys.readouterr().err


def test_the_command_prints_the_chosen_path(capsys):
    assert main(["unsloth", "short", str(TEMPLATES)]) == 0
    assert capsys.readouterr().out.strip() == str(TEMPLATES / "disease_pathophysiology_research_short.md")


def test_the_recipe_asks_the_module_and_defaults_to_no_choice():
    """The recipe has no template choice of its own left to drift from the module."""
    text = (ROOT / "project.justfile").read_text()
    recipe = re.search(r"^research-disorder provider .*?:\n(.*?)(?=^\S)", text, re.MULTILINE | re.DOTALL)
    assert recipe
    body = recipe.group(1)
    assert 'python -m dismech.research_templates "{{provider}}" "{{dr_template}}"' in body
    assert "disease_pathophysiology_research" not in body
    assert re.search(r'^dr_template := env_var_or_default\("DISMECH_RESEARCH_TEMPLATE", ""\)$', text, re.MULTILINE)
