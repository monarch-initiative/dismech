# Three phenotypic-series boundary cases

Checked 2026-12-05 UTC (2026-12-04 in America/Los_Angeles). Registry date-only
fields use the local date; source-artifact dates and filenames use UTC.

These cases distinguish missing curation from missing bindings, historical
classifications and non-Mendelian antigen associations.
They produce one new disease entry, two newly grounded subtypes, four series
mapping additions to existing entries, and two unfiled MONDO proposals. No new
Mendelian grouping is warranted by this batch.

| Series | Finding | Curation outcome |
|---|---|---|
| Li-Fraumeni, OMIMPS:151623 | CHEK2 cancer predisposition is already curated, but its active MONDO concept lacks the OMIM phenotype crosswalk | Related series mappings on LFS and CHEK2; propose the missing active-concept crosswalk |
| Infantile hypercalcemia, OMIMPS:143880 | Both molecular mechanisms are already described, but neither subtype was grounded | Bind both subtypes and add an exact series mapping; no duplicate diseases |
| Fetomaternal alloimmune thrombocytopenia, OMIMPS:621264 | ITGA2B-associated disease is missing; anti-HPA-5b causality is disputed | Curate type 2 separately, relate types 1/2 to the PS, qualify the type-1 scope note, and propose removing the family's inherited characteristic |

## Li-Fraumeni and CHEK2

| Entity | Checked label | Scope |
|---|---|---|
| MONDO:0018875 / OMIM:151623 | Li-Fraumeni syndrome | TP53-associated cancer predisposition |
| MONDO:0700271 | CHEK2-related cancer predisposition | Active CHEK2 concept; no OMIM xref in the checked editorial source |
| OMIM:609265 | tumor predisposition syndrome 4 | CHEK2 phenotype identified in GeneReviews Table B |
| MONDO:0012233 | obsolete Li-Fraumeni syndrome 2 | Historical record, with an obsolete-equivalent OMIM mapping |
| OMIMPS:151623 | Li-Fraumeni syndrome | Inspected OMIM series still includes both phenotype records |

Mondo already fixed the important biological distinction: its active LFS
definition is TP53-specific, the old LFS2 term is obsolete, and the PS xref on
LFS is qualified `MONDO:relatedTo`. We do not propose those changes again.
The missing piece is an exact OMIM:609265 mapping on the active CHEK2 concept.
[GeneReviews Table B](https://www.ncbi.nlm.nih.gov/books/NBK615090/table/chek2-cpd.molgen.TB/?report=objectonly)
identifies that phenotype record, while
[Fortuno et al.](https://pubmed.ncbi.nlm.nih.gov/37536919/) provide independent
clinical evidence against labeling CHEK2 as LFS.

Both disease entries therefore receive `relatedMatch` to the historical PS.
An exact family mapping would silently reinstate the discredited grouping.
The [structured proposal](../../../ontology_changes/mondo-0700271-add-chek2-omim.yaml)
adds the missing active-concept xref; it does not delete historical annotations
from an obsolete term or move the phenotype to TP53-related LFS.

Automated active-MONDO crosswalk coverage stays **1/2** before and after this
batch, because the MONDO proposal is unfiled. Clinical review establishes that
**both diseases already have entries**. The whole-KB inventory also finds a
choroid-plexus-carcinoma subtype grounded to the LFS term; that is a candidate
hit, not another independently curated LFS disease, and is not used to inflate
the member count.

## Infantile hypercalcemia

| Entity | Checked label | Mechanism |
|---|---|---|
| MONDO:0000212 / OMIMPS:143880 | hypercalcemia, infantile / Hypercalcemia, infantile | Clinical umbrella |
| MONDO:0020739 / OMIM:143880 | hypercalcemia, infantile, 1 | CYP24A1-dependent vitamin D catabolism |
| MONDO:0014851 / OMIM:616963 | hypercalcemia, infantile, 2 | SLC34A1-dependent renal phosphate handling |

The existing entry explains the distinct mechanisms and their convergence on
PTH-independent hypercalcemia. Retain that disease with two subtypes. Grounding
them changes machine-readable member coverage from **0/2 to 2/2**, without
claiming two newly curated diseases. The exact series mapping agrees with the
qualified MONDO xref and does not equate the umbrella with its first OMIM member.
No upstream correction is justified by this comparison.

## Fetal and neonatal alloimmune thrombocytopenia

| Entity | Checked label | Scope |
|---|---|---|
| MONDO:0019415 / OMIMPS:621264 | fetal and neonatal alloimmune thrombocytopenia / Fetomaternal alloimmune thrombocytopenia | Maternal-fetal platelet alloimmunization |
| MONDO:0980723 / OMIM:621264 | fetomaternal alloimmune thrombocytopenia 1 | ITGB3 antigen locus; existing entry focuses on anti-HPA-1a |
| MONDO:0980724 / OMIM:621266 | fetomaternal alloimmune thrombocytopenia 2 | ITGA2B antigen locus; new entry covers HPA-3a, HPA-3b and HPA-9b |
| MONDO:0980725 / OMIM:621267 | fetomaternal alloimmune thrombocytopenia 3 | ITGA2-associated record; HPA-5b causal attribution requires adjudication |

The new type-2 entry is carried in [PR #20172](https://github.com/monarch-initiative/dismech/pull/20172), whose precise commit
and blob hash are recorded in `fnait/projection.json` under
`snapshots.after.supplemental_record_commits`. The proposed after-state combines
that one record with the mapping branch; it is not a claim that the entry is
already on main. Coverage becomes **2/3**, from **1/3** at the pinned base.
The missing third member is explicit. We do not manufacture a complete grouping
or an exact grouping-to-series mapping from two members.

FNAIT requires a maternal immune response to a fetal antigen absent from the
mother. Inheriting a normal antigen polymorphism is different from inheriting
a disease-causing genetic defect. Nevertheless, the MONDO family has
`has_characteristic MONDO:0021152` (inherited), sourced to the PS. The
[structured deletion proposal](../../../ontology_changes/mondo-0019415-remove-inherited-characteristic.yaml)
compares the actual definition of that characteristic with the family's own
alloimmune definition. It leaves the family, antigen-locus children and mappings
intact. The children's germline-mutation gene relations deserve a separate
relation-semantics review; this batch neither replaces them nor claims they
have been corrected.

The [2025 review](https://pubmed.ncbi.nlm.nih.gov/41089465/) disputes assigning
fetal thrombocytopenia to anti-HPA-5b. The
[2022 analysis](https://pubmed.ncbi.nlm.nih.gov/35383895/) has a
[2023 correction](https://doi.org/10.1111/bjh.18999) changing tabulated data;
the authors state that its overall message is unaffected. This batch does not
reuse the uncorrected numerical estimates. Uncertainty about one antigen
specificity is insufficient to obsolete the whole ITGA2-associated record,
which may encompass other antigen specificities. No obsoletion is proposed.

## Six resources and five variants

Each case examines **MONDO, OMIM (including OMIMPS), DOID, Orphanet, ICD-10-CM
and ICD-11 Foundation**, alongside DisMech. Baseline uses MONDO/OMIM/DOID;
the next three variants add one resource each; `all` adds all three. This is
not an assertion that every resource supplies a mapping for every case.

| Case | Baseline hypotheses | +Orphanet | +ICD-10-CM | +ICD-11F | All |
|---|---:|---:|---:|---:|---:|
| LFS/CHEK2 | 5 | 6 | 5 | 6 | 7 |
| Infantile hypercalcemia | 9 | 10 | 9 | 9 | 10 |
| FNAIT | 8 | 9 | 8 | 8 | 9 |

Only qualified equivalence or directional mapping assertions enter the
reasoning model. The bare ICD-10-CM xrefs D48.9 and E83.5 are recorded but
excluded: they do not establish exact disease equivalence. No ICD mapping
was retrieved for the selected FNAIT records. Orphanet contributes family
mappings; ICD-11F contributes a qualified LFS mapping. The supported DOID
proxy pair for LFS is retained under the existing preferred-external policy.

All 15 models have an all-true best assignment under exhaustive enumeration:
there are no forced mapping retractions. Ordinary search completed 13 cases;
the two infantile-hypercalcemia inputs containing Orphanet timed out at 60
seconds. Independent enumeration completed those models, without pruning any
hypotheses. `result.json` retains the timeouts; `enumeration.json` records the
completed independent checks. The best-versus-next-best confidence is 0.9 in
each model; it reflects the supplied 0.9 grounding priors and is not a clinical
confidence or the whole-solution posterior. Full assignments, posterior mass
and marginals are saved in the enumeration files.

Boomer cannot discover an absent CHEK2 xref or reject an inappropriate
inheritance characteristic that is outside its class-mapping model. The two
MONDO proposals follow from source and mechanism review, not from a solver
retraction. Neither is filed upstream.

## Reproduction and provenance

`sources.json` pins all six SQL builds by checksum and version. The current
MONDO editorial snapshot is separately pinned at
`9edf2d6938ebd35bf3c1d416ea597ba6ce1a956a`; complete selected stanzas are in
`current-mondo.json`. The model uses SQL hierarchy with explicitly qualified
mappings from that editorial snapshot. It does not silently treat editorial
changes as already present in the older SQL hierarchy.

`projection.json` files preserve the whole-KB coverage candidates, source
context and selected KB blobs before/after curation. `build` needs only these
committed projections. `capture` needs the recorded git objects, OBO and SQL
builds; it rejects altered OBO or SQL snapshots. The FNAIT supplement is
limited to the one disease file, not the entire other branch.

```bash
uv run python analyses/boomer/scripts/omimps_batch.py build
uv run python analyses/boomer/scripts/omimps_batch.py solve --boomer-src /path/to/clean/boomer-py/src --timeout 60
uv run python analyses/boomer/scripts/omimps_batch.py verify --boomer-src /path/to/clean/boomer-py/src --timeout 60
```

The saved solver is `744038e30741009930f57919ca2f03c6473ed198`. Every result
records its input hash and solver revision. `--case` scopes any stage to one
case. For capture, use `--commit` from the projection's after-state and
`--member-commit` from its supplemental-record map, with `--mondo-obo` pointing
to the pinned editorial source.
