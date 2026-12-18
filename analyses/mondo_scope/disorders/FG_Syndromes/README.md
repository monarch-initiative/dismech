# MONDO:0010589 under FG syndrome: a misplaced parent

**Finding.** MONDO classifies X-linked Aarskog-Scott syndrome (MONDO:0010589,
FGD1) as a subclass of FG syndrome (MONDO:0002010), citing OMIM:305400. OMIM
itself does not put 305400 in the FG syndrome phenotypic series
(OMIMPS:305450): the five series members are FGS1 to FGS5 (MED12, FLNA, an
Xp22.3 locus, CASK, an Xq22.3 locus). MONDO:0002010 is the class for that
series, and its own definition names MED12, FLNA, CASK, UPF3B and BRWD3, not
FGD1. Aarskog-Scott syndrome already has a gene-appropriate parent,
faciodigitogenital syndrome. The proposal is
[`ontology_changes/mondo-0010589-remove-fg-syndrome-parent.yaml`](../../../../ontology_changes/mondo-0010589-remove-fg-syndrome-parent.yaml).

## Entities

| ID | Source label | Gene context | Scope |
|---|---|---|---|
| MONDO:0002010 | FG syndrome | MED12, FLNA, CASK, UPF3B, BRWD3 (definition) | `xref: OMIMPS:305450`, the FG syndrome series |
| MONDO:0010589 | Aarskog-Scott syndrome, X-linked | FGD1 | `xref: OMIM:305400`; parents X-linked disease, FG syndrome, syndromic disease, faciodigitogenital syndrome |
| OMIM:305400 | aarskog-scott syndrome | FGD1 | Not a member of any OMIM phenotypic series in the MONDO source build |
| OMIM:300422 | fg syndrome 4 | CASK | Member of OMIMPS:305450, shown for comparison |

## Documented facts

All from the saved files in this folder (mondo-edit.obo at commit `9edf2d69`;
the OMIM semantic-sql build MONDO ingests, source `obo:mondo/sources/2026-01-09/omim.owl`).

1. MONDO:0010589 has `is_a: MONDO:0002010 {source="OMIM:305400"} ! FG syndrome`.
2. In the OMIM build, the series member OMIM:300422 has
   `rdfs:subClassOf OMIMPS:305450`. OMIM:305400 has no OMIMPS parent at all;
   its only `rdfs:subClassOf` objects are anonymous restriction nodes.
3. MONDO:0002010 carries `xref: OMIMPS:305450 {source="MONDO:equivalentTo"}`,
   and its definition lists the genes of the FG loci without FGD1.
4. MONDO:0010589 also has `is_a: MONDO:0021005 {source="DOID:6683"} ! faciodigitogenital syndrome`,
   so removing the FG syndrome edge does not orphan it.

## Regenerate

```bash
uv run python analyses/mondo_scope/scripts/extract_source_context.py \
    --out analyses/mondo_scope/disorders/FG_Syndromes \
    --mondo-commit 9edf2d6938ebd35bf3c1d416ea597ba6ce1a956a \
    --mondo-term MONDO:0002010 --mondo-term MONDO:0010589 \
    --omim OMIM:305400 --omim OMIM:300422
```
