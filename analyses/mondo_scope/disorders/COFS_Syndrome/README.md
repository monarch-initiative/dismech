# MONDO:0010216 under COFS syndrome: a parent from a series OMIM no longer lists

**Finding.** MONDO classifies xeroderma pigmentosum group G (MONDO:0010216,
ERCC5) as a subclass of COFS syndrome (MONDO:0008926). The edge cites OMIM:278780,
and the stanza's own comment says the placement is "based on OMIM phenotypic
series 214150". In the OMIM build MONDO ingests, OMIM:278780 is not a member of
that series. It is a member of the xeroderma pigmentosum series
(OMIMPS:278700). The ERCC5 form of COFS has its own OMIM record (OMIM:616570,
cerebrooculofacioskeletal syndrome 3), which is in OMIMPS:214150, and its own
MONDO class (MONDO:0014696), which already sits under COFS syndrome. The edge
makes every XP-G case a COFS case, although most ERCC5 patients do not have
COFS: a 2024 review of 59 published ERCC5 cases (PMID:40626125) grouped 16 as
COFS, 19 as XP and 24 as XP/CS. The proposal is
[`ontology_changes/mondo-0010216-remove-cofs-parent.yaml`](../../../../ontology_changes/mondo-0010216-remove-cofs-parent.yaml).

## Entities

| ID | Source label | Gene context | Scope |
|---|---|---|---|
| MONDO:0008926 | COFS syndrome | ERCC6, ERCC2, ERCC5, ERCC1 (dismech entry) | `xref: OMIMPS:214150`, the COFS series |
| MONDO:0010216 | xeroderma pigmentosum group G | ERCC5 | `xref: OMIM:278780`; parents COFS syndrome, XP-Cockayne syndrome complex, xeroderma pigmentosum |
| MONDO:0014696 | cerebrooculofacioskeletal syndrome 3 | ERCC5 | `xref: OMIM:616570`; parent COFS syndrome |
| OMIM:278780 | xeroderma pigmentosum, complementation group g | ERCC5 | Member of OMIMPS:278700 (xeroderma pigmentosum) in the MONDO source build |
| OMIM:616570 | cerebrooculofacioskeletal syndrome 3 | ERCC5 | Member of OMIMPS:214150 in the MONDO source build |

## Documented facts

All from the saved files in this folder (mondo-edit.obo at commit `73df3748`;
the OMIM semantic-sql build MONDO ingests).

1. MONDO:0010216 has `is_a: MONDO:0008926 {source="DC-OMIM:278780"} ! COFS syndrome`
   and the comment `placement based on OMIM phenotypic series 214150.`
2. In the OMIM build, OMIM:278780 has `rdfs:subClassOf OMIMPS:278700`. It has no
   `rdfs:subClassOf OMIMPS:214150` statement.
3. OMIM:616570 (COFS3, ERCC5) has `rdfs:subClassOf OMIMPS:214150`, and
   MONDO:0014696, its MONDO class, has `is_a: MONDO:0008926`.
4. MONDO:0010216 also has `is_a` edges to MONDO:0016354
   (xeroderma pigmentosum-Cockayne syndrome complex) and MONDO:0019600
   (xeroderma pigmentosum), so removing the COFS edge does not orphan it.

## What is not settled here

OMIM:278780 carries `skos:exactMatch ORDO:1466` (Orphanet COFS syndrome) in
the OMIM build, and Orphanet's COFS record lists OMIM:278780 among its
cross-references. Some of the ERCC5 COFS cases were reported under XP group G
before OMIM gave COFS3 its own record, which may be where both links come
from. The proposal removes the subclass edge only. It does not touch any
cross-reference, and it does not say whether a severe ERCC5 case should be
called XP-G or COFS3.

## Regenerate

```bash
uv run python analyses/mondo_scope/scripts/extract_source_context.py \
    --out analyses/mondo_scope/disorders/COFS_Syndrome \
    --mondo-commit 73df3748bb7f0234628ce17a6c8b6203497a2585 \
    --mondo-term MONDO:0008926 --mondo-term MONDO:0010216 --mondo-term MONDO:0014696 \
    --omim OMIM:278780 --omim OMIM:616570
```
