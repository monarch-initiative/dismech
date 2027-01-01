---
provider: claude
model: claude-opus-5-5
harness: dismech literature sweep (targeted PubMed E-utilities searches)
cached: false
generated: '2026-12-11T00:00:00Z'
template_variables:
  disease_name: DPYSL5-Related Complex Neurodevelopmental Disorder
  mondo_id: MONDO:0030331
  category: Mendelian
verification:
  searches_run: 6
  sources_fetched: 3
  primary_papers_found: 2
  primary_papers_cited_before: 2
  new_primary_papers_added: 0
note: >
  Targeted literature completeness check for a disorder first described in
  2021. No deep-research provider was available in the curating environment,
  so this records the PubMed searches run instead and what they returned. It
  documents research provenance only; the snippet-validated evidence lives in
  kb/disorders/DPYSL5-Related_Complex_Neurodevelopmental_Disorder.yaml.
---

# DPYSL5-Related Complex Neurodevelopmental Disorder — Literature Sweep

**Disease:** DPYSL5-related complex neurodevelopmental disorder (Ritscher-Schinzel
syndrome 4, RTSC4)
**MONDO:** MONDO:0030331 | **OMIM:** 619435 | **Gene:** DPYSL5 (hgnc:20637) |
**Inheritance:** autosomal dominant, usually de novo

## Summary

The human literature on this disorder consists of two cohort papers from the same
consortium, both cited in the entry:

1. **PMID:33894126** (Am J Hum Genet 2021). Nine individuals with heterozygous
   DPYSL5 missense variants: a recurrent de novo p.Glu41Lys in eight unrelated
   patients and p.Gly47Arg in one individual from the first family reported with
   Ritscher-Schinzel syndrome. Corpus callosum agenesis and/or posterior fossa
   abnormalities with intellectual disability. In vitro, both variants impair
   dendritic outgrowth and reduce binding to MAP2 and beta-III tubulin.
2. **PMID:41286434** (2025/2026, PMC full text). Nine further individuals,
   including three fetuses, with six missense variants: two more p.Glu41Lys
   carriers and a second recurrent variant, p.Glu25Lys. Table 1 gives
   per-individual features. Functional work in mouse primary neurons and in
   heterozygous p.Glu41Lys hiPSC-derived neural stem cells. The discussion states
   that heart defects and the Ritscher-Schinzel facial features are absent.

A 2023 review of the DPYSL family in neurodevelopmental disorders (PMID:37144098)
summarises the 2021 cohort and reports no additional patients. No animal model
carrying a patient variant, and no case report outside these two cohorts, was
found.

## Searches run (PubMed E-utilities, 2026-12-11)

| Query | Hits | Relevant to the human disorder |
|---|---|---|
| `DPYSL5[tiab] AND (variant*[tiab] OR mutation*[tiab] OR de novo[tiab])` | 8 | 33894126, 41286434; 37144098 (review, no new patients). The rest are cancer, GWAS, a 2p duplication case and RSS1/RSS2 papers that mention DPYSL5 only in passing. |
| `(CRMP5[tiab] OR CRMP-5[tiab] OR "collapsin response mediator protein 5"[tiab]) AND ("corpus callosum"[tiab] OR "intellectual disability"[tiab] OR neurodevelopmental[tiab])` | 6 | 33894126 only. Others are rodent expression studies and a CRMP5 onconeuronal-antibody case, unrelated to germline variants. |
| `"Ritscher-Schinzel syndrome 4"[tiab] OR RTSC4[tiab]` | 0 | none |
| `"Ritscher-Schinzel"[tiab] AND (DPYSL5[tiab] OR CRMP5[tiab])` | 2 | 33894126; 36130690 (WASHC5/CCDC22 cohort, mentions DPYSL5 in background) |
| `DPYSL5[tiab] AND (mouse[tiab] OR mice[tiab] OR knockout[tiab])` | 6 | 41286434 (primary neurons); the rest are expression atlases and a turnover study, none modelling the disease |
| `"Ritscher-Schinzel"[tiab] AND 1987:1990[dp]` | 1 | 2650935, a 1989 report of a third 3C family, not the DPYSL5-positive original family |

## Gaps

- No knock-in animal model, so the step from the cellular outgrowth defect to
  callosal and cerebellar malformation is untested.
- Whether the variants act through loss of function or altered function is
  unsettled: p.Glu25Lys loses the synapse-promoting effect, while p.Glu41Lys
  increases neurite length.
- No mechanism is proposed for autism, ataxia, epilepsy or muscle weakness.
- No GeneReviews chapter covers DPYSL5; the Ritscher-Schinzel chapter
  (PMID:31971710) covers only the WASHC5 and CCDC22 forms.
