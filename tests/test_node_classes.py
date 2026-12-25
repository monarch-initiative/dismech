"""Tests for the compact pathograph node-class tree parser."""

from __future__ import annotations

from pathlib import Path

import pytest

from dismech.node_classes import (
    ENUM_NAME,
    ENUM_SCHEMA,
    NON_VALUE_ROOTS,
    STALE_EXAMPLE_HINT,
    ClassNode,
    ParseError,
    checkout_enum_schema,
    iter_classes,
    iter_examples,
    main,
    node_class_values,
    parse_file,
    parse_text,
    render_enum_module,
    render_text,
    stale_enum_problem,
    to_dict,
    tree_version,
    verify_examples,
)

ROOT = Path(__file__).parent.parent
TREE = ROOT / "kb" / "node_classes" / "pathograph_node_classes.txt"

SAMPLE = """\
# a comment, ignored
GENOMIC EFFECT -- the lesion at the level of DNA/chromatin
  dosage
    [Alagille_syndrome] JAG1 haploinsufficiency

CELLULAR EFFECT
  cell death -- the cell is lost
    = biological_processes some GO:0008219 'cell death'
    [Some_Disease] Some Node
      :note attached to the example
"""


def test_parses_classes_glosses_and_examples():
    roots = parse_text(SAMPLE)
    assert [r.name for r in roots] == ["GENOMIC EFFECT", "CELLULAR EFFECT"]
    assert roots[0].gloss == "the lesion at the level of DNA/chromatin"
    assert roots[1].gloss is None
    dosage = roots[0].children[0]
    assert dosage.name == "dosage"
    assert dosage.examples[0].node == "JAG1 haploinsufficiency"
    assert dosage.examples[0].disease == "Alagille_syndrome"


def test_class_id_is_upper_snake():
    assert parse_text(SAMPLE)[0].id == "GENOMIC_EFFECT"
    assert ClassNode(name="not a bundle, do not split", line=1).id == (
        "NOT_A_BUNDLE_DO_NOT_SPLIT"
    )


def test_attribute_attaches_to_the_example_not_the_class():
    roots = parse_text(SAMPLE)
    example = roots[1].children[0].examples[0]
    assert example.attributes == {"note": ["attached to the example"]}
    assert roots[1].children[0].attributes == {}


def test_repeated_attribute_keys_accumulate_in_order():
    roots = parse_text(
        "DEBUNDLE\n"
        "  [A_Disease] A Node\n"
        "    :split ACTIVITY = first\n"
        "    :split TISSUE = second\n"
    )
    assert roots[0].examples[0].attributes["split"] == [
        "ACTIVITY = first",
        "TISSUE = second",
    ]


def test_class_may_carry_its_own_attributes():
    roots = parse_text("TOP\n  :source issue #1234\n  child\n")
    assert roots[0].attributes == {"source": ["issue #1234"]}
    assert [c.name for c in roots[0].children] == ["child"]


def test_example_name_may_contain_single_spaces_and_brackets_elsewhere():
    roots = parse_text("TOP\n  [Meningitis] Bacterial Cross-Linking (Beta-Lactam Target)\n")
    example = roots[0].examples[0]
    assert example.node == "Bacterial Cross-Linking (Beta-Lactam Target)"
    assert example.disease == "Meningitis"


def test_class_name_may_contain_single_spaces_and_a_single_space_before_gloss():
    roots = parse_text("chemical / drug / toxin -- the insult from outside\n")
    assert roots[0].name == "chemical / drug / toxin"
    assert roots[0].gloss == "the insult from outside"


def test_definition_attaches_to_its_class_and_is_parsed():
    roots = parse_text(SAMPLE)
    death = roots[1].children[0]
    assert death.definition == "biological_processes some GO:0008219 'cell death'"
    parsed = death.parsed_definition
    assert parsed is not None
    atom = parsed.disjuncts[0][0]
    assert (atom.slot, atom.term, atom.label) == ("biological_processes", "GO:0008219", "cell death")
    assert roots[0].children[0].parsed_definition is None
    assert to_dict(roots)["classes"][1]["children"][0]["definition"] == death.definition


@pytest.mark.parametrize(
    "text, fragment",
    [
        ("TOP\n   bad indent\n", "not a multiple of 2"),
        ("TOP\n\tbad tab\n", "tab in indentation"),
        ("TOP\n      too deep\n", "indent jumps"),
        ("  [D] Orphan Node\n", "example outside any class"),
        ("TOP\n  [D]\n", "example line has no node name"),
        ("TOP\n  = nonsense here\n", "bad definition"),
        ("  = cell_types some CL\n", "definition line has no enclosing class"),
        ("TOP\n  [D] A Node\n    = cell_types some CL\n", "belongs to a class, not an example"),
        ("TOP\n  = cell_types some CL\n  = cell_types some CL\n", "already has a definition"),
        ("TOP\n  Old Style Node  [D]\n", "example lines start with"),
        ("TOP\n  a\n  a\n", "duplicate sibling class name"),
        ("  :key value\n", "attribute line has no enclosing node"),
        (
            "TOP\n  first\n    [D] A Node\n  second\n      :key value\n",
            "attribute line has no enclosing node",
        ),
    ],
)
def test_grammar_violations_raise_with_a_line_number(text, fragment):
    with pytest.raises(ParseError) as excinfo:
        parse_text(text, source="sample.txt")
    assert fragment in str(excinfo.value)
    assert excinfo.value.line >= 1


def test_an_example_opens_no_scope_for_a_following_class():
    # A class line at the example's own depth is a sibling of the example's
    # parent class, not a child of the example.
    roots = parse_text("TOP\n  first\n    [D] A Node\n  second\n")
    assert [c.name for c in roots[0].children] == ["first", "second"]


def test_an_attribute_cannot_attach_into_a_closed_subtree():
    # Regression: the owner lookup used to keep entries from subtrees the
    # current line had already closed, so this attribute -- misindented under
    # `second`, which has no example -- silently became an attribute of
    # `A Node` two branches away instead of failing.
    text = "TOP\n  first\n    [D] A Node\n  second\n      :key value\n"
    with pytest.raises(ParseError) as excinfo:
        parse_text(text, source="sample.txt")
    assert excinfo.value.line == 5

    # The same indentation IS valid while that subtree is still open.
    roots = parse_text("TOP\n  first\n    [D] A Node\n      :key value\n")
    assert roots[0].children[0].examples[0].attributes == {"key": ["value"]}


def test_round_trip_is_stable():
    roots = parse_text(SAMPLE)
    once = render_text(roots)
    assert to_dict(parse_text(once)) == to_dict(roots)
    assert render_text(parse_text(once)) == once


def test_verify_examples_reports_missing_entry_and_missing_node(tmp_path):
    kb = tmp_path / "disorders"
    kb.mkdir()
    (kb / "Real_Disease.yaml").write_text(
        "name: Real Disease\npathophysiology:\n- name: Real Node\n", encoding="utf-8"
    )
    roots = parse_text(
        "TOP\n"
        "  [Real_Disease] Real Node\n"
        "  [Real_Disease] Ghost Node\n"
        "  [No_Such_Disease] Real Node\n"
    )
    problems = verify_examples(roots, [kb])
    assert len(problems) == 2
    assert any("no such entry 'No_Such_Disease'" in p for p in problems)
    assert any("has no pathophysiology node named 'Ghost Node'" in p for p in problems)


def test_split_from_must_name_a_node_that_is_gone(tmp_path):
    """`:split_from` records that a cited bundle was split; it is only true while
    the bundled node no longer exists in the entry."""
    kb = tmp_path / "disorders"
    kb.mkdir()
    (kb / "Real_Disease.yaml").write_text(
        "name: Real Disease\npathophysiology:\n"
        "- name: Half One\n- name: Half Two\n- name: Still Bundled\n",
        encoding="utf-8",
    )
    roots = parse_text(
        "TOP\n"
        "  [Real_Disease] Half One\n"
        "    :split_from Half One and Half Two\n"
        "  [Real_Disease] Half Two\n"
        "    :split_from Still Bundled\n"
    )
    problems = verify_examples(roots, [kb])
    assert len(problems) == 1
    assert ":split_from names 'Still Bundled'" in problems[0]


def test_tree_version_reads_the_version_comment():
    assert tree_version("# title\n# VERSION 1.0 (2026-11-04)\nTOP\n") == "1.0"
    assert tree_version("# no version here\nTOP\n") is None


# --- the committed tree itself -------------------------------------------------


def test_committed_tree_parses():
    roots = parse_file(TREE)
    assert roots, "node-class tree parsed to nothing"
    names = {r.name for r in roots}
    assert "GENOMIC EFFECT" in names
    assert "MOLECULAR ACTIVITY EFFECT" in names


def test_committed_tree_renders_back_to_its_own_bytes():
    # The header claims `--format text` round-trips. Idempotence (render twice,
    # get the same thing) is weaker than that claim and was all the sample test
    # checked: the renderer emits each class's examples before its subclasses,
    # so an example stranded AFTER a subclass parses correctly, renders to a
    # different LINE ORDER, and still passes an idempotence check. One had been
    # sitting in COMPENSATION exactly that way. Comments and blank lines are not
    # preserved by design, so compare the non-comment body.
    raw = TREE.read_text(encoding="utf-8")
    body = [
        line
        for line in raw.split("\n")
        if line.strip() and not line.lstrip().startswith("#")
    ]
    rendered = [
        line for line in render_text(parse_file(TREE)).split("\n") if line.strip()
    ]
    assert rendered == body


def test_committed_tree_class_ids_are_unique_and_slug_safe():
    ids = [node.id for _, node in iter_classes(parse_file(TREE))]
    assert len(ids) == len(set(ids)), "duplicate class ids in the tree"
    assert all(id_ and id_.replace("_", "").isalnum() for id_ in ids)


@pytest.mark.ci_step_twin("dismech.node_classes --verify-kb")
def test_committed_tree_examples_resolve_in_kb():
    """Every cited leaf must be a real pathophysiology node.

    A class tree whose leaves have drifted from the KB is worse than no tree,
    because it still looks grounded.
    """
    roots = parse_file(TREE)
    kb_dirs = [ROOT / "kb" / "disorders", ROOT / "kb" / "modules"]
    problems = verify_examples(roots, kb_dirs)
    assert not problems, (
        "unresolved examples:\n" + "\n".join(problems) + f"\n{STALE_EXAMPLE_HINT}"
    )


def test_committed_tree_every_class_has_a_gloss_or_examples():
    for trail, node in iter_classes(parse_file(TREE)):
        assert node.gloss or node.examples or node.children, (
            f"class {' > '.join(trail)} is empty"
        )


def test_committed_tree_has_examples_for_every_top_level_class():
    roots = parse_file(TREE)
    for root in roots:
        cited = [ex for trail, ex in iter_examples([root])]
        assert cited, f"top-level class {root.name} cites no examples"


def test_committed_tree_definitions_parse_and_cached_labels_are_right():
    """Every `=` line parses (the parser enforces it) and no label contradicts
    the term cache. A term absent from the cache is *unresolved*, not wrong --
    `just node-classes --check-definitions --online` is the authoritative run."""
    from dismech.node_class_definitions import (
        cache_label_lookup,
        check_labels,
        curie_labels,
        triage_label_problems,
    )

    roots = parse_file(TREE)
    defined = [n.parsed_definition for _, n in iter_classes(roots) if n.definition]
    assert len(defined) >= 40
    problems = check_labels(curie_labels(defined), cache_label_lookup(ROOT / "cache"))
    wrong, _unchecked = triage_label_problems(problems, authoritative=False)
    assert not wrong, "\n".join(p.render("the term cache") for p in wrong)


def test_committed_tree_declares_a_version():
    assert tree_version(TREE.read_text(encoding="utf-8")), (
        "the tree needs a '# VERSION x.y' line; the enum generator reads it"
    )


@pytest.mark.ci_step_twin("dismech.node_classes --check-enum")
def test_committed_node_class_enum_matches_the_tree():
    """The `node_class` enum is generated from the tree; parsed YAML is
    compared, not text, so a reformatting tool cannot fail it. Both files are
    read from this test's checkout, not from where the package was installed."""
    problem = stale_enum_problem(TREE, ROOT / "src" / "dismech" / "schema" / ENUM_SCHEMA.name)
    assert problem is None, problem


def _checkout(root: Path, *, with_schema_dir: bool) -> Path:
    """A minimal dismech-shaped tree that ``repo_root()`` will resolve to."""
    (root / "kb" / "node_classes").mkdir(parents=True)
    (root / "justfile").write_text("", encoding="utf-8")
    (root / "kb" / "node_classes" / "pathograph_node_classes.txt").write_text(
        "# VERSION 1.0\nTOP -- a tier\n  leaf\n", encoding="utf-8"
    )
    if with_schema_dir:
        (root / "src" / "dismech" / "schema").mkdir(parents=True)
    return root.resolve()


def test_write_and_check_enum_act_on_the_working_checkout(tmp_path, monkeypatch):
    """With one virtualenv shared across worktrees the package's own tree is
    the primary checkout, so writing the enum there would put a worktree's
    output on main (#15051)."""
    import yaml

    from dismech import node_classes

    root = _checkout(tmp_path / "wt", with_schema_dir=True)
    # A stand-in for the installed package's copy, so that a regression
    # overwrites this file and fails rather than overwriting the real one.
    packaged = tmp_path / "site-packages" / ENUM_SCHEMA.name
    packaged.parent.mkdir()
    packaged.write_bytes(ENUM_SCHEMA.read_bytes())
    monkeypatch.setattr(node_classes, "ENUM_SCHEMA", packaged)
    monkeypatch.delenv("DISMECH_ROOT", raising=False)
    monkeypatch.chdir(root)
    written = root / "src" / "dismech" / "schema" / ENUM_SCHEMA.name

    assert checkout_enum_schema() == written
    assert main(["--check-enum"]) == 1  # this checkout has no enum yet
    assert main(["--write-enum"]) == 0
    values = yaml.safe_load(written.read_text(encoding="utf-8"))["enums"][ENUM_NAME]
    assert set(values["permissible_values"]) == {"TOP", "LEAF"}
    assert main(["--check-enum"]) == 0
    assert packaged.read_bytes() == ENUM_SCHEMA.read_bytes()


def test_checkout_enum_schema_falls_back_to_the_packaged_copy(tmp_path, monkeypatch):
    """A checkout without src/dismech/schema/ is an installed package's."""
    root = _checkout(tmp_path / "installed", with_schema_dir=False)
    monkeypatch.delenv("DISMECH_ROOT", raising=False)
    monkeypatch.chdir(root)
    assert checkout_enum_schema() == ENUM_SCHEMA


def test_stale_enum_problem_names_the_fix(tmp_path):
    tree = tmp_path / "tree.txt"
    tree.write_text("# VERSION 1.0\nTOP -- a tier\n  leaf\n", encoding="utf-8")
    enum = tmp_path / "enum.yaml"
    enum.write_text(render_enum_module(parse_file(tree), "1.0"), encoding="utf-8")
    assert stale_enum_problem(tree, enum) is None
    tree.write_text("# VERSION 1.0\nTOP -- a tier\n  leaf\n  new leaf\n", encoding="utf-8")
    assert "just gen-node-class-enum" in stale_enum_problem(tree, enum)
    tree.write_text("TOP\n", encoding="utf-8")
    assert "VERSION" in stale_enum_problem(tree, enum)


def test_node_class_values_are_the_cascade_tiers_and_disposition():
    roots = parse_file(TREE)
    values = node_class_values(roots)
    ids = {node.id for node, _ in values}
    excluded = [r for r in roots if r.name in NON_VALUE_ROOTS]
    assert len(excluded) == len(NON_VALUE_ROOTS), "a NON_VALUE_ROOTS name no longer matches a tier"
    for root in excluded:
        assert not {n.id for _, n in iter_classes([root])} & ids
    assert all(parent is None or parent.id in ids for _, parent in values)
    assert {"GENOMIC_EFFECT", "CELL_DEATH", "DISPOSITION", "OUTCOME"} <= ids


def test_schema_uses_the_generated_enum_for_node_class():
    import yaml

    schema = yaml.safe_load((ROOT / "src/dismech/schema/dismech.yaml").read_text(encoding="utf-8"))
    assert ENUM_SCHEMA.stem in schema["imports"]
    assert schema["slots"]["node_class"]["range"] == ENUM_NAME
    assert "node_class" in schema["classes"]["Pathophysiology"]["slots"]


def test_committed_tree_definitions_sit_on_cascade_tiers_not_judgement_classes():
    """DISPOSITION, INTERVENTION POINT, OUTCOME, DEBUNDLE TARGETS and STILL UNPLACED are curatorial
    judgements; a definition there would claim a term can decide them."""
    for trail, node in iter_classes(parse_file(TREE)):
        if trail[0] in {
            "DISPOSITION",
            "INTERVENTION POINT",
            "OUTCOME",
            "DEBUNDLE TARGETS",
            "STILL UNPLACED",
            "ALSO CLASSES",
        }:
            assert not node.definition, f"{' > '.join(trail)} carries a definition"


def test_verify_examples_reports_example_filed_under_another_class(tmp_path):
    kb = tmp_path / "kb"
    kb.mkdir()
    (kb / "Entry_A.yaml").write_text(
        "pathophysiology:\n"
        "- name: Node One\n  node_class: CLASS_B\n"
        "- name: Node Two\n  node_class: CLASS_A\n"
        "- name: Node Three\n",
        encoding="utf-8",
    )
    roots = parse_text(
        "TIER\n"
        "  class a\n"
        "    [Entry_A] Node One\n"
        "    [Entry_A] Node Two\n"
        "    [Entry_A] Node Three\n"
    )
    problems = verify_examples(roots, [kb])
    assert len(problems) == 1
    assert "Node One" in problems[0] and "CLASS_B" in problems[0]
