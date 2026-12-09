"""A1, the graph-only arm (a1_config.yaml), on a synthetic pathograph with a known ranking. No model calls."""
import copy
import sqlite3
import sys
from pathlib import Path

import jsonschema
import yaml

HERE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(HERE))
import run_all  # noqa: E402


class ExactTerms:
    """A neighbourhood that is the term alone (no ontology needed)."""
    missing: set = set()

    def of(self, curie):
        return frozenset({curie})


def chem(cid):
    return [{"preferred_term": cid, "term": {"id": cid, "label": cid}}]


def entry(with_differential=True):
    e = {"name": "Own Disease", "pathophysiology": [
        {"name": "Root lesion", "downstream": [{"target": "Serum alpha metabolite rise"}]},
        {"name": "Serum alpha metabolite rise", "chemical_entities": chem("CHEBI:1"),
         "downstream": [{"target": "Serum beta metabolite rise"}]},
        {"name": "Serum beta metabolite rise", "chemical_entities": chem("CHEBI:2"),
         "downstream": [{"target": "Serum gamma metabolite rise"}]},
        {"name": "Serum gamma metabolite rise", "chemical_entities": chem("CHEBI:3")}],
        "biochemical": [{"name": "Serum delta metabolite", "biomarker_term": {"preferred_term": "d",
                                                                              "term": {"id": "CHEBI:4", "label": "d"}}}]}
    if with_differential:
        e["differential_diagnoses"] = [{"name": "Disease A"}]
    return e


def comparator(stem, ids):
    return {"name": f"Disease {stem}", "biochemical": [
        {"name": f"Serum marker {i}", "biomarker_term": {"preferred_term": i, "term": {"id": i, "label": i}}}
        for i in ids]}


def pathographs():
    # CHEBI:1 in A and B (spec_all 0.5); CHEBI:2 nowhere (1.0); CHEBI:3 in A (0.75); CHEBI:4 nowhere (1.0)
    docs = {"A": comparator("A", ["CHEBI:1", "CHEBI:3"]), "B": comparator("B", ["CHEBI:1"]),
            "C": comparator("C", ["CHEBI:9"]), "D": comparator("D", ["CHEBI:8"]),
            "Own": comparator("Own", ["CHEBI:1", "CHEBI:2", "CHEBI:3", "CHEBI:4"])}
    return run_all.A1Pathographs.from_docs(docs)


def rank(e, pg=None):
    return run_all.a1_rank(e, "Own", pg or pathographs(), run_all.a1_config(), ExactTerms())


def test_known_ranking_with_differential():
    cands, meta = rank(entry())
    names = [c["analyte"] for c in cands]
    # beta: (0.5*1 + 0.5*1)/3 = 0.3333; alpha: (0.5*0 + 0.5*0.5)/2 = 0.125; gamma: (0 + 0.5*0.75)/4 = 0.09375
    assert names == ["Serum beta metabolite rise", "Serum alpha metabolite rise", "Serum gamma metabolite rise",
                     "Serum delta metabolite"]
    conf = {c["analyte"]: c["confidence"] for c in cands}
    assert conf["Serum beta metabolite rise"] == round(1 / 3, 6)
    assert conf["Serum alpha metabolite rise"] == 0.125 and conf["Serum gamma metabolite rise"] == 0.09375
    assert meta["resolved_differentials"] == ["A"] and meta["roots"] == ["Root lesion"]
    assert meta["comparison_pathographs"] == 4  # own entry excluded
    assert [c["rank"] for c in cands] == [1, 2, 3, 4]


def test_node_off_every_causal_path_ranks_last_even_with_a_higher_score():
    cands, meta = rank(entry())
    last = cands[-1]
    assert last["analyte"] == "Serum delta metabolite" and "off every causal path" in last["mechanism"]
    # its score, 1.0 x 1/(1+4) = 0.2 (unreachable distance = longest reachable 3 + 1), beats alpha and gamma
    assert last["confidence"] == 0.2 and meta["unreachable_distance"] == 4


def test_no_differential_uses_all_pathograph_specificity_only():
    cands, meta = rank(entry(with_differential=False))
    conf = {c["analyte"]: c["confidence"] for c in cands}
    assert meta["resolved_differentials"] == []
    assert conf["Serum alpha metabolite rise"] == 0.25          # 0.5 / 2
    assert conf["Serum beta metabolite rise"] == round(1 / 3, 6)  # 1.0 / 3
    assert conf["Serum gamma metabolite rise"] == 0.1875        # 0.75 / 4
    assert all("vs differentials n/a" in c["rationale"] for c in cands)


def test_unresolvable_differential_counts_as_none():
    e = entry()
    e["differential_diagnoses"] = [{"name": "Not In The KB"}]
    _c, meta = rank(e)
    assert meta["resolved_differentials"] == [] and meta["unresolved_differentials"] == ["Not In The KB"]


def test_deterministic_and_order_independent():
    a = rank(entry())
    b = rank(entry())
    assert a == b
    e = entry()
    e["pathophysiology"] = list(reversed(e["pathophysiology"]))
    assert [c["analyte"] for c in rank(e)[0]] == [c["analyte"] for c in a[0]]


def test_ties_break_by_node_name():
    e = entry(with_differential=False)
    e["pathophysiology"][0]["downstream"] = [{"target": "Serum zeta metabolite rise"},
                                             {"target": "Serum eta metabolite rise"}]
    e["pathophysiology"] = e["pathophysiology"][:1] + [
        {"name": "Serum zeta metabolite rise", "chemical_entities": chem("CHEBI:5")},
        {"name": "Serum eta metabolite rise", "chemical_entities": chem("CHEBI:6")}]
    names = [c["analyte"] for c in rank(e)[0]]
    assert names[:2] == ["Serum eta metabolite rise", "Serum zeta metabolite rise"]


def test_output_is_schema_valid_and_fills_accessibility_fields():
    cands, _ = rank(entry())
    schema = yaml.safe_load((HERE / "schemas" / "candidate.yaml").read_text())
    jsonschema.validate({"candidates": cands}, schema)
    c = cands[0]
    assert c["analyte_type"] == "METABOLITE" and c["specimen"] == "plasma"  # stated BLOOD -> default specimen
    assert c["assay_format"] == "LC_MS_MS" and c["collection_route"] == "VENIPUNCTURE"


def test_top_k_cut():
    e = entry(with_differential=False)
    e["pathophysiology"][0]["downstream"] = [{"target": f"Serum m{i} metabolite rise"} for i in range(15)]
    e["pathophysiology"] = e["pathophysiology"][:1] + [
        {"name": f"Serum m{i} metabolite rise", "chemical_entities": chem(f"CHEBI:{100 + i}")} for i in range(15)]
    cands, meta = rank(e)
    assert len(cands) == run_all.a1_config()["weights"]["k"] == 10 and meta["candidates_before_cut"] == 16


def test_term_neighbourhood_reads_direct_parents_and_children(tmp_path):
    db = sqlite3.connect(tmp_path / "go.db")
    db.execute("create table edge (subject text, predicate text, object text)")
    db.executemany("insert into edge values (?, 'rdfs:subClassOf', ?)",
                   [("GO:2", "GO:1"), ("GO:3", "GO:2"), ("GO:4", "GO:3"), ("GO:2", "_:b0")])
    db.commit()
    nb = run_all.TermNeighbourhood(1, tmp_path)
    assert nb.of("GO:2") == {"GO:1", "GO:2", "GO:3"}           # radius 1: parent and child, not grandchild
    assert nb.of("HP:1") == {"HP:1"} and nb.missing == {"HP"}  # no local build: term alone, reported


def test_neighbourhood_widens_containment():
    class Hood(ExactTerms):
        def of(self, curie):
            return frozenset({curie, "CHEBI:9"}) if curie == "CHEBI:2" else frozenset({curie})
    cands, _ = run_all.a1_rank(entry(with_differential=False), "Own", pathographs(), run_all.a1_config(), Hood())
    conf = {c["analyte"]: c["confidence"] for c in cands}
    assert conf["Serum beta metabolite rise"] == round(0.75 / 3, 6)  # CHEBI:9's entry C now counts


def test_a1_meta_is_not_a_model_output(tmp_path):
    import provenance
    base = tmp_path / "dev" / "arms" / "u" / "r1"
    base.mkdir(parents=True)
    (base / "A1.json").write_text('{"candidates": []}')
    (base / "A1_meta.yaml").write_text("roots: []\n")
    assert provenance.model_outputs("dev", tmp_path) == []


def test_config_copy_is_not_mutated():
    cfg = run_all.a1_config()
    before = copy.deepcopy(cfg)
    run_all.a1_rank(entry(), "Own", pathographs(), cfg, ExactTerms())
    assert cfg == before
