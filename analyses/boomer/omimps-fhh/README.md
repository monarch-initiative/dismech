# Familial hypocalciuric hypercalcemia: completing a three-gene series

Familial hypocalciuric hypercalcemia (FHH) is a useful grouping pilot: its three
members impair the same calcium-sensing pathway at different steps. The KB
already contained FHH1 and FHH2; this pilot adds AP2S1-related FHH3 and an explicit
three-member grouping. Coverage of the pinned OMIM series rises from **2/3 to 3/3**.

The source review found a concrete MONDO hierarchy error: the FHH family is
asserted under **interstitial lung disease specific to childhood**. The
[structured deletion proposal](../../../ontology_changes/mondo-0018458-remove-childhood-ild-parent.yaml)
records the exact edge, source excerpts and rationale. It is **NOT_FILED**, and
nothing has been applied to MONDO. The qualified cross-resource mappings are
retained; the proposal does not move or merge them.

## Entities and boundaries

| Entity | MONDO | OMIM | Gene / mechanism | DO / Orphanet |
|---|---|---|---|---|
| familial hypocalciuric hypercalcemia | MONDO:0018458 | **OMIMPS:145980**, Hypocalciuric hypercalcemia | Family of reduced calcium-sensing pathway activity | DOID:0060699; ORDO:405 |
| familial hypocalciuric hypercalcemia 1 | MONDO:0007791 | OMIM:145980 | CASR; receptor function | DOID:0060700; ORDO:93372 |
| familial hypocalciuric hypercalcemia 2 | MONDO:0007792 | OMIM:145981 | GNA11; receptor signal transduction | DOID:0060701; ORDO:101049 |
| familial hypocalciuric hypercalcemia 3 | MONDO:0010926 | OMIM:600740 | AP2S1; receptor trafficking and endosomal signaling | DOID:0060702; ORDO:101050 |
| neonatal severe primary hyperparathyroidism | MONDO:0009397 | OMIM:239200 | Distinct severe CASR allelic condition; **outside this PS** | Context only |
| interstitial lung disease specific to childhood | MONDO:0017014 | — | Childhood interstitial lung disease; inappropriate asserted FHH parent | Context only |

MONDO labels are preserved above. Gene context is supported by the gene-defined
MONDO stanzas and primary literature; the family lists its children's genes,
not a single causal-gene annotation. See the full labels, definitions, mappings
and parents in [projection.json](projection.json).

The shared numerical suffix does **not** equate OMIMPS:145980 with OMIM:145980.
The first names the family; the second names CASR-related FHH1. The
[grouping](../../../kb/groupings/Familial_Hypocalciuric_Hypercalcemias.yaml)
uses the PS and MONDO family as exact mappings while listing all three distinct
diseases. Its necessary gene/phenotype annotation criterion is an audit of
entries, not a sufficient patient classifier. Hypercalcemia or hypocalciuria
need not occur in every carrier at every age.

FHH1 still had an ungrounded internal NSHPT subsection saying no separate entry
existed. The dedicated [neonatal entry](../../../kb/disorders/Neonatal_Severe_Primary_Hyperparathyroidism.yaml)
now exists. This pilot removes that stale subsection and neonatal-specific
management exception, retaining the CASR allelic relationship. The old subsection
had no ontology grounding, so its removal does **not** alter a Boomer subtype
hypothesis: this is a curation boundary finding outside the compiler's coverage.
FHH2 content is left to its existing enrichment PR.

## Resources and qualification

Six ontology resources are inspected: **MONDO, OMIM, DO, ORDO, ICD-10-CM and
ICD-11 Foundation**, plus DisMech as the local seventh vocabulary. OMIM and its
phenotypic series come from one source, not two independent resources.

| Variant | Qualified mapping hypotheses added to MONDO/OMIM/DisMech + DO |
|---|---|
| baseline | DO family and three subtype equivalences |
| ordo | Four Orphanet family/subtype equivalences |
| icd10cm | None: all four E83.5 xrefs lack a MONDO precision qualifier |
| icd11f | One family equivalence to icd11f:81374726 |
| all | ORDO and ICD-11 Foundation together; ICD-10-CM exclusions retained in audit |

ICD10CM:E83.5 is **Disorders of calcium metabolism**, a coding category broader
than FHH. Its unqualified xrefs are recorded as `EXCLUDE_UNQUALIFIED`, never
silently promoted to equivalence. No ICD-10-CM mapping is proposed or invented
for this experiment. ICD-11 Foundation's FHH definition explicitly names CASR,
GNA11 and AP2S1, supporting its family-level scope. Inspect each variant's
`audit.json` for every included and excluded assertion.

The local graphs are dated snapshots: MONDO 2026-09-01, DO 2026-02-02, and
OMIM/ORDO/ICD-10-CM/ICD-11 Foundation 2026-01-09 source builds. The independently
captured MONDO editorial source is commit
`cf21893aca83d2494d261f4434e7e4d621596062`, checked 2026-12-02. Its qualified
xrefs drive mappings; the older graph supplies hierarchy. The childhood lung
parent is present in both. Versions, URLs and file hashes are in
[sources.json](sources.json); no claim is made that the external snapshots
contain every subsequent source update.

## Solver interpretation

Inputs model the complete three-member source family even before FHH3 is
curated. Before/after DisMech coverage changes independently of the source
inventory. Namespace non-equivalence prevents merging distinct terms in the
same vocabulary; it is not biological disjointness. Curated primary groundings
have prior 0.90, explicit mappings 0.95. Those are model assumptions, not measured
clinical reliability. Proxy permissions follow the existing annotation policy.

All ten normal searches timed out at 60 seconds; their saved candidates are
provisional. **Independent exhaustive enumeration completed for all ten inputs**
and found a unique best assignment retaining every hypothesis. There are no
recommended mapping retractions. Complete enumeration, not the timed-out
search confidence, supports the following table.

| Variant | Hypotheses before → after | Consistent complete assignments before → after | Best whole-assignment posterior after | Best-vs-next confidence after |
|---|---:|---:|---:|---:|
| baseline | 10 → 13 | 1,024 → 5,120 | 0.504819 | 0.90 |
| ordo | 14 → 17 | 16,384 → 81,920 | 0.411178 | 0.90 |
| icd10cm | 10 → 13 | 1,024 → 5,120 | 0.504819 | 0.90 |
| icd11f | 11 → 14 | 2,048 → 10,240 | 0.479578 | 0.90 |
| all | 15 → 18 | 32,768 → 163,840 | 0.390619 | 0.90 |

The family/grouping equivalences introduce redundant paths, so not every Boolean
assignment remains consistent after curation. This is expected: rejecting one
identity while accepting the other two links of an equivalence triangle is
inconsistent. It is not evidence of a clinical mapping disagreement.

For the all-resources **after** model, the leading distinct alternatives are:

| Assignment | Difference from best | Unnormalized prior weight | Whole-assignment posterior |
|---|---|---:|---:|
| Best | Accept all mappings | 0.337739307 | 0.390619409 |
| Next-best tie 1 | Reject Familial Hypocalciuric Hypercalcemia 3 → familial hypocalciuric hypercalcemia 3 | 0.037526590 | 0.043402157 |
| Next-best tie 2 | Reject Familial Hypocalciuric Hypercalcemia 2 → familial hypocalciuric hypercalcemia 2 | 0.037526590 | 0.043402157 |
| Next-best tie 3 | Reject Familial Hypocalciuric Hypercalcemia 1 → familial hypocalciuric hypercalcemia 1 | 0.037526590 | 0.043402157 |

The three next-best alternatives each reject one 0.90 DisMech primary grounding.
Their equal weights follow from the supplied priors, not from three competing
clinical diagnoses. Confidence 0.90 compares the best with one next-best
assignment; it is neither a mapping marginal nor the probability of the whole
best assignment. All assignments and individual mapping marginals are saved in
`enumeration.json`. The normal `solution.md` files remain marked TIMED_OUT.


The wrong lung parent is a hard source assertion, with no competing disjointness
constraint. Accepting all mapping hypotheses therefore does not validate it.
The deletion proposal comes from comparing the meanings of the two classes,
not from interpreting a solver score as biological proof. Conversely, a search
timeout is not evidence that an accepted mapping should be removed.

## Reproduction and validation

`projection.json` pins whole-KB membership coverage and the relevant KB blobs
before and after curation. Building and solving need only these projections;
source recapture additionally requires the exact pinned local databases and
MONDO OBO file. Historical analyses elsewhere are unchanged.

```bash
# From the repository root, with the project environment active:
python analyses/boomer/scripts/omimps_fhh.py build
python analyses/boomer/scripts/omimps_fhh.py solve --boomer-src "$BOOMER_SRC" --timeout 60
python analyses/boomer/scripts/omimps_fhh.py verify --boomer-src "$BOOMER_SRC" --timeout 120
BOOMER_SRC="$BOOMER_SRC" pytest tests/test_boomer_fhh.py
just validate-grouping-batch kb/groupings/Familial_Hypocalciuric_Hypercalcemias.yaml
just validate-ontology-changes
```

The solver checkout is clean and pinned to
`744038e30741009930f57919ca2f03c6473ed198`. Each normal run has a 60-second
solver limit and the reproducible driver adds an outer deadline. Exhaustive
Boolean enumeration is independently bounded at 120 seconds per input, without
reducing clique limits or dropping hypotheses. Input hashes accompany both
results. `--phase before` or `--phase after` scopes reruns.

The grouping passes schema, term, reference and strict offline membership
validation, with all three members satisfying its necessary criterion. Its
rendered page has all three disease links. FHH1's scope correction passes
full validation (43 snippets, 52 titles); FHH3's separate curation passes with
42 snippets/titles and an independent scientific review. During an OLS outage,
term validation and the HP closure generator used local OAK snapshots; the
maintained tools generated the committed caches, with no manually inserted rows.
