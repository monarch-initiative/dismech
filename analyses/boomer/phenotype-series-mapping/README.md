# Mapping follow-up to three merged phenotype-series PRs

SCID needs a less precise series mapping: its clinical scope and the enumerated
OMIM series overlap, with members outside the other in both directions. Alport
retains its narrower-series mapping, and D-2-hydroxyglutaric aciduria retains its
exact series mapping. The main source surprises are an IL7R definition that still
includes CD45 deficiency, and Alport terms that mix inheritance-class definitions
with gene-specific axioms. Neither problem is resolved simply by rejecting the
mapping that Boomer assigns the lower prior.

| Series | Merged phenotype curation | Enumerated members | DisMech judgment |
|---|---|---:|---|
| SCID, OMIMPS:601457 | [#19856](https://github.com/monarch-initiative/dismech/pull/19856) | 14 | Change `exactMatch` to `relatedMatch`; 12 members belong within this entry, two are curated elsewhere |
| Alport, OMIMPS:301050 | [#20186](https://github.com/monarch-initiative/dismech/pull/20186) | 4 | Retain `narrowMatch`; the entry also represents additional genetic architectures |
| D-2-HGA, OMIMPS:600721 | [#20322](https://github.com/monarch-initiative/dismech/pull/20322) | 2 | Retain `exactMatch`; family and numbered members remain distinct |

This is a mapping pass over the merged phenotype work. No phenotype assertions,
subtype definitions, evidence snippets, or new disease entries are changed.
All 20 enumerated members have a grounded entry/subtype or an explicit scoped
mapping somewhere in the pinned KB; there is no demonstrated missing disease
requiring a new entry in this selection. Coverage does not establish equivalence.

## SCID: overlapping classifications and an IL7R source inconsistency

| ID | Canonical MONDO label | Relevant scope |
|---|---|---|
| MONDO:0015974 | severe combined immunodeficiency | Clinical family used by DisMech |
| MONDO:0031520 | familial severe combined immunodeficiency | Carries the exact OMIMPS mapping; marked for a future merge with the clinical family |
| MONDO:0015701 | T-B+ severe combined immunodeficiency due to IL-7Ralpha deficiency | IL7R-specific definition; exact Orphanet:169154 |
| MONDO:0012163 | immunodeficiency 104 | IL7R gene axiom and OMIM:608971, but text definition also includes CD45 |
| MONDO:0800104 | immunodeficiency 105 | Separate PTPRC/CD45 entity with OMIM:619924 |

The [frozen projection](scid/projection.json) preserves the complete current
stanzas, source mapping qualifiers, curated records, and whole-KB member coverage.
The existing SCID entry follows the classification used in
[IUIS 2022](https://doi.org/10.1007/s10875-022-01289-3), with MHC class II deficiency
and BCL11B deficiency intentionally outside its clinical scope. Table 1 places
MHC class II deficiency under CID generally less profound than SCID; Table 2
places BCL11B deficiency among syndromic combined immunodeficiencies. This is the
entry's chosen classification boundary, not a claim that these diseases can never
present with profound immunodeficiency. The source text is already cached as
[PMID:35748970](../../../references_cache/PMID_35748970.md).

| OMIM member | Current exact MONDO target | Representation in the pinned KB |
|---|---|---|
| 102700 | 0007064 | ADA deficiency, SCID subtype |
| 209920 | 0971005 | MHC class II deficiency 1, outside SCID in its own family entry |
| 267500 | 0009973 | Reticular dysgenesis, SCID subtype and standalone entry |
| 300400 | 0010315 | X-linked SCID subtype |
| 600802 | 0010938 | JAK3 deficiency subtype |
| 601457 | 0011086 | RAG1/RAG2 deficiency subtype |
| 602450 | 0011225 | Artemis deficiency subtype |
| 603554 | 0011338 | Omenn syndrome subtype and standalone entry |
| 608971 | 0012163 | IL7R subtype explicitly maps here; primary grounding is 0015701 |
| 611291 | 0012650 | Cernunnos-XLF subtype and standalone entry |
| 615615 | 0014278 | CD3 epsilon subtype and immunodeficiency 18 entry |
| 615617 | 0014280 | CD3 delta subtype and immunodeficiency 19 entry |
| 617237 | 0014981 | BCL11B/immunodeficiency 49 entry, outside clinical SCID entry |
| 619924 | 0800104 | CD45 subtype and immunodeficiency 105 entry |

Conversely, the SCID entry includes PRKDC, LIG4 and CORO1A disease outside the
enumerated series. Consequently neither `exactMatch` nor simple containment
describes this comparison. The applied `relatedMatch` correction also fixes the
old rationale's assertion that RAG1/RAG2 was outside the series: OMIM:601457
already covers it. OMIM membership here is the pinned SQL build's enumeration;
it is not a claim of a live, exhaustive December 2026 OMIM inventory.

### What Boomer exposed

The IL7R subtype has two clinically intended equivalences, to IL7Ralpha deficiency
and immunodeficiency 104. The model assumes that distinct MONDO IDs are not
equivalent. Those three assertions cannot all hold. The separately labelled
[IL7R diagnostic model](scid/il7r-witness/kb.yaml) preserves the two input priors
from the full SCID model and isolates that constraint. Exhaustive enumeration
finds three satisfiable assignments:

| IL7Ralpha grounding (prior 0.90) | IMD104 mapping (prior 0.95) | Prior weight | Whole-assignment posterior |
|---|---|---:|---:|
| Reject | Accept | 0.095 | 0.655172 |
| Accept | Reject | 0.045 | 0.310345 |
| Reject | Reject | 0.005 | 0.034483 |

Best-versus-next confidence is 0.678571. These are results for the **two-hypothesis
diagnostic subproblem**, not for the full series. The preferred rejection follows
from the supplied priors; it does not show that IL7Ralpha deficiency is the wrong
clinical binding. Removing just the distinct-ID assumption makes both mappings
jointly satisfiable. The existing source-qualified DO proxy permissions for CD3E
and CD3D remain pair-specific; no blanket MONDO merge permission was introduced.

### Concrete proposal and unresolved work

The [structured definition proposal](../../../ontology_changes/mondo-0012163-il7r-definition.yaml)
removes CD45 from the definition of immunodeficiency 104. It is **not filed
upstream**. MONDO's own gene axiom and OMIM mapping identify IL7R, whereas the
separate immunodeficiency 105 term identifies PTPRC. IUIS lists the two defects
separately. [MONDO issue 5160](https://github.com/monarch-initiative/mondo/issues/5160)
already recorded the IMD104 rename and creation of IMD105; the checked current
stanza demonstrates that the combined definition survived that change.

The definition edit is only a prerequisite for further adjudication. The
IMD104 exact DOID:0090014 mapping, definition provenance and contradictory
B-cell-negative synonym need review, and the two IL7R MONDO terms remain a
duplicate-concept candidate. No concept merge or mapping removal is asserted by
this proposal. The registry currently does not model concept merges.

Similarly, the planned familial-SCID merge in
[MONDO issue 7461](https://github.com/monarch-initiative/mondo/issues/7461) is not
an applied edit. This pass does not automatically transfer the local
`relatedMatch` judgment to MONDO's series-derived familial-SCID term. Its
intended scope and the treatment of CIITA/BCL11B need resolution alongside the
merge. The upstream exact OMIMPS qualifier remains unchanged in the saved models.

## Alport: a consistent graph can still conceal mixed concept scope

| ID | Canonical MONDO label | Definition and gene context |
|---|---|---|
| MONDO:0018965 | Alport syndrome | Family; exact OMIMPS:301050 in MONDO |
| MONDO:0010520 | X-linked Alport syndrome | COL4A5; OMIM:301050 |
| MONDO:0007086 | autosomal dominant Alport syndrome | Definition includes COL4A3 or COL4A4; gene axiom only COL4A3; OMIM:104200 |
| MONDO:0008762 | autosomal recessive Alport syndrome | Definition includes COL4A3 or COL4A4; gene axiom only COL4A4; OMIM:203780 |
| MONDO:0957811 | Alport syndrome 3b, autosomal recessive | Separate COL4A3 recessive term; OMIM:620536 |

All four OMIM members are represented by gene-specific subtype rows. The
phenotype PR also retained broader autosomal-dominant/recessive subtype rows with
gene-specific children, and additional digenic and diffuse-leiomyomatosis scope.
The entry's `narrowMatch` says that the **enumerated series is narrower than the
entry**. It does not mean that the entry is narrower than the series.

The [current stanzas](alport/projection.json) reveal a genuine modeling ambiguity:
the dominant and recessive MONDO terms have inheritance-class definitions and
logical intersections, but each has only one gene axiom and one numbered OMIM
equivalence. Their exact Orphanet mappings (88918 and 88919) also represent the
inheritance classes. A gene-specific interpretation and an inheritance-class
interpretation therefore yield different mapping judgments.

No pairwise retarget is justified until MONDO adjudicates those concept scopes.
A coordinated separation of inheritance classes from gene-specific subtypes is
a candidate for review; this pass neither invents replacement IDs nor claims
that removing one xref implements a concept split. All existing DisMech bindings
are retained with this unresolved ambiguity documented. The absence of an
Alport ancestor for MONDO:0010641 (Alport syndrome with diffuse leiomyomatosis)
also does not by itself invalidate that subtype: its definition explicitly
describes the association.

The all-true assignment is satisfiable and independently certified optimal for
the **mapping graph**. That graph does not encode the gene restrictions or the
natural-language definitions above. Also, `narrowMatch` compiles to non-strict
subsumption: accepting both it and MONDO's exact family mapping cannot prove
that the enumerated series exhausts the clinical family.

## D-2-HGA: retained mappings and a family/member boundary control

| ID | Canonical MONDO label | Scope |
|---|---|---|
| MONDO:0010924 | D-2-hydroxyglutaric aciduria | Family; OMIMPS:600721, DOID:0050575, Orphanet:79315 |
| MONDO:0024554 | D-2-hydroxyglutaric aciduria 1 | D2HGDH-related; OMIM:600721, DOID:0111351 |
| MONDO:0013345 | d-2-hydroxyglutaric aciduria 2 | IDH2-related; OMIM:613657, DOID:0111352 |

Both enumerated members are represented. The [projection](d2hga/projection.json)
supports retaining the exact series mapping, including the distinction between
loss of D-2-hydroxyglutarate degradation and its increased production. The family
and type I share the numeric OMIM suffix but are different entities. An actual
reasoner test rejects a forced equivalence between OMIMPS:600721 and OMIM:600721.
No mapping change is proposed for this control. The family stanza's exact
"D-2-hydroxyglutaric aciduria type 1" synonym is a residual source scope concern;
the consistency result does not validate that synonym.

## Resources, provenance and reproducibility

Six source resources are inspected: MONDO, OMIM (including phenotypic series),
Disease Ontology, Orphanet, ICD-10-CM and ICD-11 Foundation. DisMech supplies the
curated hierarchy and mapping assertions. OMIM and OMIMPS are distinct identifier
namespaces but use one source database. This is not a WHO ICD-10 comparison.

MONDO labels, definitions, hierarchy, disjointness and mapping qualifiers come
from editorial commit `370ecab30b18153b52dbb359f50a209f2e3fea55`, checked December 7,
2026. External labels/hierarchy and OMIM series membership come from the SQL
builds recorded, with SHA-256 and version IRIs, in [sources.json](sources.json).
Their embedded releases are January 2026 for OMIM/ORDO/ICD and February 2026 for
DO. File download dates do not make these source releases newer. The old MONDO
SQL build is recorded for capture provenance; its hierarchy is replaced by the
pinned editorial hierarchy in the projections. No external-source freshness
beyond these snapshots is claimed.

Only qualified live source mappings become logical hypotheses. In particular,
the repeated SCID D81 codes, broad Alport Q87.8 xrefs and D-2-HGA E72.8 xref are
audited without being promoted to equivalence. Alport Q87.81 does have an explicit
equivalence qualifier and is included. Qualified ICD-11 family mappings are
included for all three cases. Every inclusion/exclusion and pair-specific proxy
permission is retained in each `audit.json`.

| Model | Hypotheses | Normal search, 60 s | Independent check |
|---|---:|---|---|
| SCID before | 56 | Timed out | All-true inconsistent; full enumeration not attempted |
| SCID after | 55 | Timed out | All-true inconsistent; IL7R conflict persists |
| IL7R diagnostic slice | 2 | Completed, one retraction | Exhaustively verified, 3 satisfiable assignments |
| Alport | 26 | Timed out | All-true optimum and a runner-up certified; confidence 0.9 |
| D-2-HGA | 12 | Timed out | All 4,096 assignments examined; 2,560 satisfiable; unique all-true optimum, confidence 0.9 |

D-2-HGA's fully enumerated best-assignment posterior is 0.557418. Alport's
certificate proves optimality and the best/next ratio without computing a
partition sum, mapping marginals or whole-assignment posterior. SCID's saved
timeout candidates and their probability estimates are provisional. Full inputs
are retained without clique pruning, iteration caps or dropped hypotheses.
The local series correction is supported by the scope comparison, not by an
assertion that it makes all SCID mappings consistent.

The baseline is main `01fe6da53ffedcc23c96b36571c3dc3ef5a33e76`; the changed KB
snapshot is `bda8921fd93` (full commit in each projection). Only SCID changes
between those snapshots. Boomer is pinned to
`744038e30741009930f57919ca2f03c6473ed198`. Every result, independent enumeration
and certificate carries its input checksum and solver revision.

From the repository root, with the project environment and a clean checkout of
that Boomer revision:

```bash
python analyses/boomer/scripts/phenotype_series_mapping.py build
python analyses/boomer/scripts/phenotype_series_mapping.py solve --boomer-src "$BOOMER_SRC" --timeout 60
python analyses/boomer/scripts/phenotype_series_mapping.py verify --boomer-src "$BOOMER_SRC" --timeout 60
python analyses/boomer/scripts/phenotype_series_mapping.py certify --boomer-src "$BOOMER_SRC" --timeout 30
pytest tests/test_boomer_phenotype_series_mapping.py tests/test_boomer_fhh.py
just validate-ontology-changes
```

`build` needs only the frozen projections. Recapture requires the exact OBO
checksum and SQL builds in the source manifest, the baseline commit and the
changed commit; pass `capture --mondo-obo <file> --commit bda8921fd93` with
`--oak <database-directory>`. Later source refreshes should create a new output
directory rather than overwrite this historical experiment.
