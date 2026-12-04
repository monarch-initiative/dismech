# MONDO:0009549 scope: Stargardt disease 1 or SECORD?

**Finding.** MONDO:0009549 joins two disease concepts that their own sources
keep apart. Its parents, OMIM xref, DOID xref and MedGen/UMLS xref all describe
Stargardt disease 1, the ABCA4 macular dystrophy (OMIM 248200). Its label,
definition and Orphanet xref describe severe early-childhood-onset retinal
dystrophy (SECORD, Orphanet 364055): a panretinal dystrophy with congenital
night blindness and nystagmus. Orphanet lists nine genes for SECORD, none of
them ABCA4. Orphanet maps OMIM 248200 to Stargardt disease (ORPHA:827), not to
SECORD. The proposal is
[`ontology_changes/mondo-0009549-secord-related-match.yaml`](../../../../ontology_changes/mondo-0009549-secord-related-match.yaml).

## Entities

| ID | Source label | Gene context | Scope |
|---|---|---|---|
| MONDO:0019353 | Stargardt disease | Series: ABCA4, ELOVL4, PROM1, RDH8 (OMIM PS248200) | Parent of MONDO:0009549; xref `OMIMPS:248200` and Orphanet:827 |
| MONDO:0009549 | severe early-childhood-onset retinal dystrophy | No gene axiom in MONDO; parent `ABCA4-related retinopathy` | Xrefs OMIM:248200 and Orphanet:364055, both `MONDO:equivalentTo` |
| OMIM:248200 | Stargardt disease 1 | ABCA4 | Member of PS248200. Includes "retinal dystrophy, early-onset severe" and fundus flavimaculatus |
| Orphanet:827 | Stargardt disease | Not retrieved here | Orphanet maps OMIM:248200 as Exact |
| Orphanet:364055 | Severe early-childhood-onset retinal dystrophy | ALMS1, CABP4, KCNJ13, LCA5, LRAT, OTX2, PRPH2, RPE65, SPATA7 | Orphanet maps OMIM 608133, 610125, 614186 as Narrower; not OMIM:248200 |
| DOID:0061241 | Stargardt disease 1 | ABCA4 (definition) | Xref MIM:248200 |
| MedGen 383691 (UMLS C1855465) | Severe early-childhood-onset retinal dystrophy | ABCA4 (definition) | Definition is the OMIM 248200 Stargardt disease 1 text |

## Documented facts

All from the saved files in this folder or the committed Orphanet caches.

1. In `mondo-stanzas.obo` (mondo-edit.obo at commit `47e9d7c8`), MONDO:0009549
   has the name and definition of Orphanet:364055. It has `xref: OMIM:248200`
   and `xref: Orphanet:364055`, both `{source="MONDO:equivalentTo"}`. It has
   `is_a: MONDO:0019353 {source="DC-OMIM:248200"} ! Stargardt disease`. The
   synonym "Stargardt disease type 1" is EXACT; "Stargardt disease 1" and
   "STGD1" are RELATED.
2. MONDO:0019353 carries `xref: OMIMPS:248200`, the series, not the individual
   record `OMIM:248200`. Only MONDO:0009549 carries `OMIM:248200`.
3. The three OMIM records Orphanet files under SECORD each have their own MONDO
   class: retinitis pigmentosa 7 (PRPH2), syndromic microphthalmia type 5
   (OTX2) and Leber congenital amaurosis 16 (KCNJ13). None is a child of
   MONDO:0009549.
4. `references_cache/ORPHA_364055.md` lists SECORD's genes and OMIM
   cross-references; ABCA4 and OMIM:248200 are absent from both lists.
   `references_cache/ORPHA_827.md` maps OMIM:248200 to Stargardt disease as
   Exact.
5. `omim-records.tsv` (MONDO's OMIM source build, version 2026-01-07) gives
   OMIM:248200 the label "stargardt disease 1" and the included entry
   "retinal dystrophy, early-onset severe". Its `skos:exactMatch` rows come from
   MONDO's processing, so they are not an independent OMIM claim.
6. `medgen-summaries.json`: MedGen concept C1855465 is titled "Severe
   early-childhood-onset retinal dystrophy", but its definition is the OMIM
   Stargardt disease 1 text.

## Interpretation

These points are the curator's reading, not source statements.

- The equivalence to Orphanet:364055 is the assertion that does not fit. Every
  other xref and both parents place MONDO:0009549 at Stargardt disease 1.
  SECORD's own record does not list ABCA4, and its OMIM subtypes sit elsewhere in
  MONDO.
- OMIM's included entry "retinal dystrophy, early-onset severe" is a plausible
  route by which the SECORD name was attached. That entry names a severe ABCA4
  form inside 248200, which is narrower than SECORD, not the same concept. The
  sources checked do not record why the merge was made. MONDO issue #5693,
  linked from MONDO:0009549, is the 2022 ClinGen retinopathy term request; it
  does not discuss SECORD.
- MedGen's SECORD title on the STGD1 concept probably reflects MONDO's label
  rather than an independent source. This was not verified.

## What an upstream curator has to decide

The mapping edit alone leaves a class whose label and definition describe
SECORD. MONDO must choose one of:

1. keep MONDO:0009549 as Stargardt disease 1, relabel it and replace its
   definition, and qualify the Orphanet:364055 xref as related; or
2. move SECORD (Orphanet:364055) to its own class, with its OMIM subtypes
   beneath it.

Neither route needs a change to dismech's modelling.

## Regenerate

```bash
uv run python analyses/mondo_scope/scripts/extract_source_context.py \
  --out analyses/mondo_scope/disorders/Stargardt_Disease \
  --mondo-commit 47e9d7c8a297b9752a28022f7e8e6d99f9fa8905 \
  --mondo-term MONDO:0009549 --mondo-term MONDO:0019353 \
  --mondo-term MONDO:0011974 --mondo-term MONDO:0012413 --mondo-term MONDO:0013613 \
  --omim OMIM:248200 --medgen 383691
just fetch-reference ORPHA:364055   # Orphanet caches, from the pinned Orphadata files
```

Every output is byte-stable for a fixed MONDO commit and OMIM build, except
`medgen-summaries.json`, which reads MedGen live.
