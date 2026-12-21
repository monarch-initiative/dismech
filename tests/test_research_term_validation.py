"""Deep-research reports are term-validated wherever they are generated.

Reports suggest ontology terms because the templates ask them to, and until
`deep-research-client` 0.2.11 nothing checked those suggestions — citation
validation does not reach them (dismech#9729: a report with 26/26 verified
citations offered MONDO:0010674, Hunter syndrome, as the Charcot-Marie-Tooth
X-linked term). These tests keep the flags wired to every path that writes a
report, so a recipe added later does not silently skip the check.
"""

from __future__ import annotations

import importlib.util
import re
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).parent.parent

# Loaded the way tests/test_hypothesis_deep_research.py loads it: the script is
# run directly rather than installed, so it is imported from its path rather
# than through sys.path, which keeps every import at the top of this file.
SCRIPT_PATH = ROOT / "scripts" / "hypothesis_deep_research.py"
SPEC = importlib.util.spec_from_file_location("hypothesis_deep_research", SCRIPT_PATH)
assert SPEC and SPEC.loader
hypothesis_deep_research = importlib.util.module_from_spec(SPEC)
sys.modules[SPEC.name] = hypothesis_deep_research
SPEC.loader.exec_module(hypothesis_deep_research)

JUSTFILE = (ROOT / "project.justfile").read_text()


def test_every_research_recipe_validates_terms_and_references() -> None:
    """No recipe checks a report's citations while skipping its ontology terms."""
    reference_lines = JUSTFILE.count("{{dr_validation}}")
    term_lines = JUSTFILE.count("{{dr_term_validation}}")

    assert reference_lines >= 6, "expected the research recipes to validate references"
    assert term_lines == reference_lines, (
        "every recipe carrying {{dr_validation}} must also carry "
        "{{dr_term_validation}}; a research recipe is validating citations "
        "but not ontology terms"
    )


def test_reference_validation_never_rewrites_the_committed_cache() -> None:
    """Research runs read references_cache/ as committed (dismech#9963).

    Without the trust flags, deep-research-client re-fetches a cached entry
    whose extractor stamp is missing and rewrites its frontmatter, so a research
    run modified reviewed files it only meant to read.
    """
    match = re.search(r'(?m)^dr_validation := "(.*)"$', JUSTFILE)
    assert match is not None, "dr_validation variable not found"
    assert "--validation-cache-dir references_cache" in match.group(1)
    assert "--validation-trust-cache" in match.group(1)

    recipe = re.search(
        r"(?ms)^validate-research-reference \+args:\n(.*?)\n\n", JUSTFILE
    )
    assert recipe is not None, "validate-research-reference recipe not found"
    assert "--cache-dir references_cache" in recipe.group(1)
    assert "--trust-cache" in recipe.group(1)


def test_term_validation_defaults_skip_hgnc() -> None:
    """Gene CURIEs are reported as unverifiable rather than as confabulations.

    `sqlite:obo:hgnc` holds gene terms under the lowercase `hgnc:` this repo
    uses, so the uppercase `HGNC:4283` a report writes resolves to nothing and
    is reported as invented; through the `ols:` adapter the same CURIE comes
    back as "mitochondrial chromosome". Both are false alarms on a real gene.
    """
    match = re.search(r'(?m)^dr_term_validation := "(.*)"$', JUSTFILE)
    assert match is not None, "dr_term_validation variable not found"
    flags = match.group(1)

    assert "--ontology-config conf/dr_ontologies.yaml" in flags
    assert "--term-cache-dir terms_cache" in flags
    assert "--term-oak-config" not in flags, (
        "conf/oak_config.yaml routes HGNC/GENO/ECTO to sqlite:obo:, which makes "
        "a research run download hundreds of MB mid-validation"
    )


def test_retrofit_recipe_matches_the_generation_time_defaults() -> None:
    """A report checked after the fact is checked the same way as a fresh one."""
    match = re.search(
        r"(?m)^validate-research-terms \+args:\n((?:    .*\n)+)", JUSTFILE
    )
    assert match is not None, "validate-research-terms recipe not found"
    body = match.group(1)

    assert "validate-terms" in body
    assert "--cache-dir terms_cache" in body
    assert "--ontology-config conf/dr_ontologies.yaml" in body
    assert "--in-place" in body
    assert "{{dr_client}}" in body, (
        "go through the wrapper, as every other deep-research-client call does"
    )


def test_hypothesis_research_validates_terms_by_default() -> None:
    """The hypothesis path builds its own command and needs the flags too."""
    assert hypothesis_deep_research.term_validation_args([]) == [
        "--ontology-config",
        "conf/dr_ontologies.yaml",
        "--term-cache-dir",
        "terms_cache",
    ]


def test_dr_ontology_config_names_hgnc_without_checking_it() -> None:
    """HGNC is named in the prompt but never looked up.

    An empty string is deep-research-client's "name it, don't check it" value;
    a blank (None) value would route HGNC through the default `ols:` adapter,
    which returns "mitochondrial chromosome" for `HGNC:4283`.
    """
    config = yaml.safe_load(
        (ROOT / "conf" / "dr_ontologies.yaml").read_text(encoding="utf-8")
    )
    adapters = config["ontology_adapters"]
    assert adapters["HGNC"] == ""
    for prefix in ("MONDO", "HP", "GO", "CL", "UBERON", "CHEBI", "NCIT"):
        assert prefix in adapters
        assert adapters[prefix] is None, f"{prefix} should use the default adapter"


def test_hypothesis_config_path_exists() -> None:
    """The hypothesis runner points at the same config file the justfile does."""
    args = hypothesis_deep_research.term_validation_args([])
    path = args[args.index("--ontology-config") + 1]
    assert (ROOT / path).is_file()


def test_caller_supplied_term_flags_win() -> None:
    """A curator steering term validation does not get the defaults as well."""
    assert hypothesis_deep_research.term_validation_args(["--term-offline"]) == []
    assert hypothesis_deep_research.term_validation_args(["--validate-terms"]) == []
    assert (
        hypothesis_deep_research.term_validation_args(
            ["--ontology-config", "my_ontologies.yaml"]
        )
        == []
    )
    assert hypothesis_deep_research.term_validation_args(["--param", "x=1"]) != []


def test_no_term_labels_keeps_the_defaults() -> None:
    """Turning label comparison off is not taking over the rest of the config.

    ``--no-term-labels`` begins ``--no-term-``, so it deliberately does not match
    the ``--term-`` prefix that stands the defaults down: the caller still wants
    the cache directory and the skipped prefixes.
    """
    assert hypothesis_deep_research.term_validation_args(["--no-term-labels"]) != []


def test_term_validation_can_be_switched_off(tmp_path) -> None:
    """`--no-term-validation` is the script's counterpart of `dr_term_validation=''`."""
    record = hypothesis_deep_research.HypothesisRecord(
        disease_slug="Long_COVID",
        disease_name="Long COVID",
        category="Complex",
        hypothesis_group_id="canonical_persistence_immune_model",
        hypothesis_label="Persistence",
        status="EMERGING",
        data={},
    )
    kwargs = {
        "provider": "falcon",
        "output_root": tmp_path,
        "template": tmp_path / "t.md",
        "extra_args": [],
    }

    assert "--ontology-config" in hypothesis_deep_research.build_command(
        record, **kwargs
    )
    assert "--ontology-config" not in hypothesis_deep_research.build_command(
        record, validate_terms=False, **kwargs
    )


def test_hypothesis_research_keeps_reference_validation_off_by_default(
    tmp_path,
) -> None:
    """deep-research-client 0.2.15 validates references unless told not to.

    The hypothesis runner never reference-validated, so after the upgrade it has
    to say so explicitly, or every run would start resolving citations into the
    client's own cache in the user's home directory.
    """
    record = hypothesis_deep_research.HypothesisRecord(
        disease_slug="Long_COVID",
        disease_name="Long COVID",
        category="Complex",
        hypothesis_group_id="canonical_persistence_immune_model",
        hypothesis_label="Persistence",
        status="EMERGING",
        data={},
    )
    command = hypothesis_deep_research.build_command(
        record,
        provider="falcon",
        output_root=tmp_path,
        template=tmp_path / "t.md",
        extra_args=[],
    )

    assert "--no-validate-references" in command
    assert "--validate-references" not in command


def test_caller_supplied_reference_flags_win() -> None:
    args = hypothesis_deep_research.reference_validation_args
    assert args([]) == ["--no-validate-references"]
    assert args(["--validate-references"]) == []
    assert args(["--no-validate-references"]) == []
    assert args(["--validation-cache-dir", "references_cache"]) == []
    assert args(["--validate-terms"]) == ["--no-validate-references"]


def test_toxindex_runs_its_own_short_template_without_term_validation() -> None:
    """ToxIndex is a search, so a long prompt or an ontology section spoils its query.

    The search needs every word of its query to match and condenses a longer
    prompt to 160 characters. With --ontology-config the client adds an
    "Ontology terms" section to the prompt, and the search folded that text
    into its query, returning one off-topic document where the bare query
    returned twelve on-topic ones. A search result also carries no ontology
    terms to check.
    """
    template = (
        ROOT / "templates" / "disease_pathophysiology_research_toxindex.md"
    ).read_text()
    assert template.strip() == "{disease_name} pathophysiology"
    assert "\n" not in template.strip() and not template.lstrip().startswith(("#", "-"))

    recipe = re.search(
        r"(?ms)^research-disorder provider disorder.*?^    exit \$\{dr_status:-0\}$",
        JUSTFILE,
    )
    assert recipe is not None, "research-disorder recipe not found"
    body = recipe.group(0)
    assert "asta|toxindex|elicit) template_file=" in body
    skipped = (
        '$([[ "{{provider}}" == "toxindex" || "{{provider}}" == "elicit" ]] '
        '|| echo "{{dr_term_validation}}")'
    )
    assert body.count("{{dr_term_validation}}") == body.count(skipped) == 2


def test_elicit_runs_a_one_paragraph_research_question() -> None:
    """Elicit's report API takes a research question, not a long prompt.

    The general template is ~26 KB of instructions; Elicit uses it verbatim as
    its research question. Its reports carry no ontology terms, so it skips
    the ontology section too (see the toxindex test above).
    """
    template = (
        ROOT / "templates" / "disease_pathophysiology_research_elicit.md"
    ).read_text()
    assert "\n" not in template.strip()
    assert "{disease_name}" in template and "{mondo_id}" in template
