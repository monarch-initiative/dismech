"""Every MMRRC strain spec must fill every placeholder its template has.

`just mmrrc-strain-research` renders templates/mmrrc_strain_research.md from a
hand-written spec in templates/mmrrc_strains/<slug>.yaml. Ten of its eleven
variables are the curator's judgement, read off the MMRRC catalogue record and
the destination entry: which sub-lines a strain is routinely confused with,
which background confounds bear on its readouts, and which curated nodes are
worth testing against. So the spec file is nearly the whole input, and a field
missing from it is a hole in the prompt rather than a stale value.

That hole is cheap to create and expensive to find, for the reason
tests/test_nam_mining_specs.py gives: deep-research-client substitutes the
variables it is handed and leaves any other `{placeholder}` in place, so a spec
missing `candidate_nodes` sends a provider a template with the literal text
`{candidate_nodes}` where the nodes should be. The run still costs a provider
call and real minutes, and the report it returns looks like a report.

Two checks here have no counterpart in the NAM-mining tests, because they guard
the two things specific to a distributed mouse line:

`stock_id` must be a real MMRRC stock identifier, and `mmrrc_url` must derive
from it. The catalogue keys on the bare stock number without its leading zeros
or its holding-centre suffix, so the URL is computed rather than pasted; a
malformed `stock_id` would silently produce a catalogue link to another strain,
which is the one error in this prompt that would send a run to the wrong mouse
and look right while doing it.

`candidate_nodes` must name nodes that exist. The prompt tells a run to propose
`modeled_mechanisms` links against that list, and a link's `target` resolves
against bare node names inside one file (CLAUDE.md, *Pathograph Targets Are
Bare Names*). A spec naming a node the destination file does not carry asks for
a link that cannot be curated without renaming something, and the run's whole
section 7 is then wasted. Non-resolving bullets fail here, in milliseconds,
rather than after a provider call.

One consequence for whoever writes the next spec: inside `candidate_nodes`,
list-items are node names and nothing else. Put commentary about the nodes in a
paragraph under the list, as the committed specs do.
"""

from __future__ import annotations

import importlib.util
import pathlib
import re

import pytest

from dismech.yaml_io import safe_load_path

REPO = pathlib.Path(__file__).resolve().parent.parent
TEMPLATE = REPO / "templates" / "mmrrc_strain_research.md"
USE_CASES = REPO / "templates" / "mmrrc_strains"
SCRIPT = REPO / "scripts" / "mmrrc_strain_vars.py"

# The template is plain text with {name} placeholders, not a Jinja template.
PLACEHOLDER = re.compile(r"\{([a-z_]+)\}")

# e.g. MMRRC:034848-JAX, MMRRC:015231-UNC. The holding-centre suffix is part of
# the identifier the MMRRC publishes and the form the Monarch KG carries.
STOCK_ID = re.compile(r"^MMRRC:\d{4,6}-[A-Za-z]+$")

# A `name:` line in one of the node sections a bare `target:` can resolve
# against. Read with a regex rather than by loading the document, so the test
# stays cheap over the few files a spec set names.
NODE_SECTIONS = ("pathophysiology", "phenotypes")


def template_placeholders() -> set[str]:
    return set(PLACEHOLDER.findall(TEMPLATE.read_text(encoding="utf-8")))


def spec_paths() -> list[pathlib.Path]:
    return sorted(USE_CASES.glob("*.yaml"))


def load_module(monkeypatch: pytest.MonkeyPatch):
    """Import the script with cwd at the repo root, which its paths assume."""
    monkeypatch.chdir(REPO)
    spec = importlib.util.spec_from_file_location("mmrrc_strain_vars", SCRIPT)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def entry_path(entry: str) -> pathlib.Path | None:
    """The KB file a spec's `entry` names, disorder or module."""
    for sub in ("disorders", "modules"):
        candidate = REPO / "kb" / sub / f"{entry}.yaml"
        if candidate.is_file():
            return candidate
    return None


def node_names(path: pathlib.Path) -> set[str]:
    """Every node name in the file a bare `target:` could resolve against."""
    document = safe_load_path(path) or {}
    names: set[str] = set()
    for section in NODE_SECTIONS:
        for item in document.get(section) or []:
            if isinstance(item, dict) and item.get("name"):
                names.add(str(item["name"]).strip())
    return names


def listed_nodes(candidate_nodes: str) -> list[str]:
    """The node names a spec's `candidate_nodes` block lists as list-items."""
    nodes = []
    for line in candidate_nodes.splitlines():
        stripped = line.strip()
        if stripped.startswith("- "):
            nodes.append(stripped[2:].strip())
    return nodes


def test_the_template_and_the_script_agree_on_every_variable(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """Every placeholder must be collected by one of the three tuples.

    If the template gains a placeholder the script does not collect, every run
    goes out with that placeholder unsubstituted.
    """
    module = load_module(monkeypatch)
    collected = set(module.HAND_WRITTEN) | set(module.DERIVED) | set(module.GENERATED)
    assert collected == template_placeholders()


def test_the_three_variable_kinds_do_not_overlap(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """A spec must not be able to override a derived or generated value.

    `mmrrc_url` is authoritative because it is computed from the stock number,
    and the link definitions because no spec can restate them; a name in two
    tuples would let a spec quietly override either.
    """
    module = load_module(monkeypatch)
    hand, derived, generated = (
        set(module.HAND_WRITTEN),
        set(module.DERIVED),
        set(module.GENERATED),
    )
    assert not hand & derived
    assert not hand & generated
    assert not derived & generated


def test_link_definitions_are_the_nam_mining_generator(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """Both prompts must describe the link object in the same words.

    The definitions are imported rather than re-emitted precisely so there is
    one copy; a local reimplementation here would be free to drift from the
    schema while this prompt went on claiming to quote it.
    """
    module = load_module(monkeypatch)
    nam = importlib.util.spec_from_file_location(
        "nam_mining_vars_under_test", REPO / "scripts" / "nam_mining_vars.py"
    )
    sibling = importlib.util.module_from_spec(nam)
    nam.loader.exec_module(sibling)
    assert module.link_slot_definitions() == sibling.link_slot_definitions()


def test_generated_definitions_carry_the_relationship_vocabulary(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """A run cannot pick a relationship verb it was never shown.

    Tool lines are the case this matters for: the expected answer for a Cre or
    a knockout reagent is PERTURBS, which a prompt listing only the
    recapitulation verbs would never offer.
    """
    module = load_module(monkeypatch)
    rendered = module.link_slot_definitions()
    for value in ("RECAPITULATES", "PARTIALLY_RECAPITULATES", "PERTURBS", "MEASURES"):
        assert f"`{value}`" in rendered


def test_at_least_one_spec_is_committed() -> None:
    """A passing sweep over zero specs would prove nothing."""
    assert spec_paths(), f"no specs found in {USE_CASES}"


@pytest.mark.parametrize("path", spec_paths(), ids=lambda p: p.stem)
def test_spec_supplies_every_placeholder(
    path: pathlib.Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    module = load_module(monkeypatch)
    spec = safe_load_path(path)
    skip = set(module.DERIVED) | set(module.GENERATED)
    required = (template_placeholders() - skip) | {"entry"}
    missing = sorted(k for k in required if not spec.get(k))
    assert not missing, f"{path.name} is missing: {', '.join(missing)}"


@pytest.mark.parametrize("path", spec_paths(), ids=lambda p: p.stem)
def test_spec_renders_with_no_placeholder_left(
    path: pathlib.Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """Substituting the spec's values must consume every placeholder.

    Checked without the client's TemplateProcessor so the test stays offline
    and dependency-free; the contract under test is the template's, not the
    renderer's.
    """
    module = load_module(monkeypatch)
    values = module.variables(safe_load_path(path))
    rendered = TEMPLATE.read_text(encoding="utf-8")
    for name, value in values.items():
        rendered = rendered.replace("{" + name + "}", value)
    leftover = sorted(set(PLACEHOLDER.findall(rendered)))
    assert not leftover, f"{path.name} leaves unsubstituted: {', '.join(leftover)}"


@pytest.mark.parametrize("path", spec_paths(), ids=lambda p: p.stem)
def test_stock_id_is_a_real_mmrrc_identifier(path: pathlib.Path) -> None:
    stock_id = str(safe_load_path(path).get("stock_id", ""))
    assert STOCK_ID.match(stock_id), (
        f"{path.name}: stock_id {stock_id!r} is not of the form MMRRC:034848-JAX"
    )


@pytest.mark.parametrize("path", spec_paths(), ids=lambda p: p.stem)
def test_catalogue_url_derives_from_the_stock_number(
    path: pathlib.Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """The URL must carry this strain's own number, with leading zeros dropped."""
    module = load_module(monkeypatch)
    spec = safe_load_path(path)
    number = int(re.search(r"(\d{4,6})", str(spec["stock_id"])).group(1))
    assert module.mmrrc_url(spec["stock_id"]).endswith(f"mmrrc_id={number}")


@pytest.mark.parametrize("path", spec_paths(), ids=lambda p: p.stem)
def test_entry_names_a_committed_kb_file(path: pathlib.Path) -> None:
    """`entry` is both the output filename and where the links would be curated."""
    entry = str(safe_load_path(path).get("entry", ""))
    assert entry_path(entry) is not None, (
        f"{path.name}: entry {entry!r} is neither a disorder nor a module in kb/"
    )


@pytest.mark.parametrize("path", spec_paths(), ids=lambda p: p.stem)
def test_every_candidate_node_resolves_in_the_entry(path: pathlib.Path) -> None:
    """A proposed link's target has to exist in the file it would be written to."""
    spec = safe_load_path(path)
    target = entry_path(str(spec.get("entry", "")))
    assert target is not None, f"{path.name}: entry does not resolve"
    available = node_names(target)
    listed = listed_nodes(str(spec.get("candidate_nodes", "")))
    assert listed, f"{path.name}: candidate_nodes lists no nodes"
    unresolved = [node for node in listed if node not in available]
    assert not unresolved, (
        f"{path.name}: not a node in {target.name}: {'; '.join(unresolved)}"
    )


def test_unknown_slug_is_refused_and_names_the_available_ones(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    module = load_module(monkeypatch)
    with pytest.raises(SystemExit) as excinfo:
        module.use_case("no_such_slug")
    message = str(excinfo.value)
    assert "no_such_slug" in message
    for path in spec_paths():
        assert path.stem in message


def test_spec_missing_a_field_is_refused(
    monkeypatch: pytest.MonkeyPatch, tmp_path: pathlib.Path
) -> None:
    """A partially filled spec must fail rather than render a holed prompt."""
    module = load_module(monkeypatch)
    incomplete = {
        "entry": "Some_Disease",
        "stock_id": "MMRRC:000001-JAX",
        "common_name": "x",
        "strain_nomenclature": "x",
        "holding_centre": "x",
    }
    path = tmp_path / "incomplete.yaml"
    path.write_text(
        "\n".join(f"{k}: {v}" for k, v in incomplete.items()) + "\n", encoding="utf-8"
    )
    monkeypatch.setattr(module, "USE_CASES", tmp_path)
    with pytest.raises(SystemExit) as excinfo:
        module.use_case("incomplete")
    assert "candidate_nodes" in str(excinfo.value)


def test_a_stock_id_with_no_number_is_refused(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """Rather than composing a catalogue URL with nothing in it."""
    module = load_module(monkeypatch)
    with pytest.raises(SystemExit):
        module.mmrrc_url("MMRRC:not-a-number")
