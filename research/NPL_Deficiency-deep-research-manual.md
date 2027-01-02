---
provider: manual_pubmed_review
model: n/a
cached: false
start_time: '2026-12-29T18:20:00Z'
end_time: '2026-12-29T18:58:00Z'
citation_count: 6
notes: >
  No automated deep-research provider was used. This review was compiled by hand
  from PubMed E-utilities searches, one Consensus semantic search and one
  Firecrawl research-paper search. Every paper cited in the entry was fetched
  into references_cache and read. PMC full text was available for PMID:37390204,
  PMID:42149948 and PMID:41655697 and was read; PMID:30568043, PMID:35487178 and
  PMID:43242874 are abstract-only in this environment and are quoted from their
  abstracts. ClinicalTrials.gov and ClinVar could not be reached from this
  environment and were not searched. The committed
  cache/clingen/gene_validity.csv holds no record for NPL.
---

# NPL deficiency: manual literature review

## How the disorder was found

PMID:43242874 (Mol Genet Metab, 2026) came out of the daily 60-day journal sweep
on 2026-12-29. A check of `kb/disorders/` and `kb/groupings/` for NPL, for
N-acetylneuraminate and for sialic acid found `Sialuria.yaml` and
`Free_Sialic_Acid_Storage_Disease.yaml` but no entry for this disorder, and
`grep -rl "PMID:43242874" kb/` returned nothing, so it was ranked tier (a).

## Searches run

PubMed E-utilities, all with `datetype=edat` where a window applies.

| Query | Records | What was done with them |
| --- | --- | --- |
| 11 target journals, 60-day window | 741 | Too many to read, so split into the two rows below |
| 7 genetics and metabolic journals, 60-day window | 333 | Combined with the next row |
| NEJM, Nat Med, Brain, Lancet Neurol, 60-day window, rare/Mendelian tiab filter | 19 | 352 candidates in all, 151 not already in the ledger, all 151 titles read |
| 18 previously deferred PMIDs, re-checked for PMC | 18 | None has opened; all still abstract-only or closed |
| `(NPL[tiab] OR "N-acetylneuraminate pyruvate lyase"[tiab] OR "sialic acid aldolase"[tiab]) AND (deficiency OR variant* OR mutation*)` | 40 | Top 11 triaged by esummary; most are unrelated hits on the letters NPL |
| `"NPL"[tiab] AND ("sialic acid"[tiab] OR sialuria[tiab] OR ManNAc[tiab] OR Neu5Ac[tiab])` | 12 | All triaged; this is the query that found PMID:30568043 and PMID:42149948 |
| `Horowitch B[au] AND (NPL OR neuraminate)` | 0 | See *Leads not taken* |
| `Mol Genet Metab[Journal] AND (neuraminate[tiab] OR NPL[tiab]) AND 2024:2026[dp]` | 1 | Only PMID:43242874 |

Consensus, one semantic search on NPL deficiency with the clinical terms, 20
papers returned. This is what the two PubMed queries above missed: it surfaced
PMID:35487178 (the independent recombinant-enzyme study of both patient alleles)
in a position I would not have reached by title triage, and PMID:41655697 (a 2026
review of sialic acid metabolism from one of the same groups, with a dedicated
NPL myopathy section). Both were fetched and read, and both changed the entry.

Firecrawl research search, one query, 25 papers. Its top six are exactly the six
papers cited here, and the rest are the neighbouring diseases (sialuria, Salla
disease, GNE myopathy, the sialidoses). It found no further NPL patient report,
which is the main thing it establishes.

## What the literature holds

Six patients in three families, in two reports.

- **PMID:30568043** (JCI Insight, 2018) is the founding report: two siblings with
  sialuria, exercise intolerance and muscle wasting, cardiac symptoms in the
  brother, carrying c.187C>T p.(Arg63Cys) and c.133A>G p.(Asn45Asp) in trans. It
  assays both alleles in vitro, knocks npl down in zebrafish to produce skeletal
  myopathy with cardiac edema, rescues that with wild-type but not mutant human
  NPL, and rescues the myopathy with GlcNAc and ManNAc, ManNAc also rescuing the
  cardiac phenotype.
- **PMID:43242874** (Mol Genet Metab, 2026) adds four patients from two families
  with dilated cardiomyopathy and mild skeletal muscle involvement, plus an adult
  with no clinical signs, and reports consistent depletion of ManNAc-6P and
  consistent elevation of Neu5Ac and KDN in erythrocytes. Its abstract does not
  name the new variants.

Mechanism and models.

- **PMID:37390204** (Sci Adv, 2023) builds the NplR63C knock-in and Npldel116
  knockout mice. Both lose all tissue NPL activity, accumulate free sialic acid,
  lose muscle force and endurance, raise glycolysis, partly lose mitochondrial
  function, and carry increased sialylation of dystroglycan and LRP130. The
  cardiotoxin regeneration experiment, which found less advanced healing at days 14
  and 21, smaller new fibers at day 21 and fewer myogenin-positive precursors at day
  14, used the knock-in strain; the authors say they selected it, and they do not say
  whether the knockout was injured, though the abstract credits both strains.
  Myoblasts cultured from both strains fuse poorly and form thinner myotubes, which is
  the experiment run to explain the delayed healing. Oral ManNAc rescues the skeletal myopathy and
  restores strength in all four functional tests, dose-dependently, but it does not
  reverse the free sialic acid accumulation and the authors cannot explain why it
  works. The functional consequence of the sialylation change is untested for both
  proteins: for dystroglycan they say further experiments are needed, and the LRP130
  route they call speculation.
- **PMID:42149948** (Glycobiology, 2026) shows human NPL cleaves Neu5Ac, Neu5Gc,
  KDN, KDO and KDX but not KDG, re-measures a patient's red blood cells against
  five controls and finds Neu5Ac and KDN raised, and shows the p.Arg63Cys allele
  fails to clear Neu5Gc and KDN in transfected cells.
- **PMID:35487178** (Carbohydr Res, 2022) expresses both patient alleles
  recombinantly: p.Asn45Asp is active but poorly expressed and unstable, and
  p.Arg63Cys yielded no protein at all.
- **PMID:41655697** (J Biol Chem, 2026) reviews the field and contributes three
  things the primary papers do not state plainly: that only one of the founding
  siblings took part in the full clinical examination, that no patient muscle
  biopsy has been obtainable, and that transferrin and apoC-III sialylation were
  normal in the patient. It is also the only source here with onset information,
  placing the cardiac complications of one sibling prenatally and the muscular
  symptoms at sixteen years, and it names that sibling's cardiomyopathy as
  progressive and dilated. Together with PMID:42149948 it means three cited sources,
  not one, call the cardiomyopathy dilated.

## The cardiac discrepancy

This is the most interesting unresolved thing in the literature. The entry records
it as a HUMAN_MODEL_MISMATCH discussion and as a FAILS_TO_RECAPITULATE link on the
knock-in strain, because model evidence exists and what is open is its fidelity. Cardiomyopathy is one of the two major human
features, the zebrafish knockdown develops cardiac edema, and the knock-in mouse
carrying the patient's own allele has a normal heart: normal mass at seven
months, and heart rate, LVEF, LVEDD and LVESD not significantly different from
wild type, though all trending down. The knockout was not tested. The authors
propose negligible NPL expression in mouse heart as the explanation and note
mouse heart among their lowest-activity tissues; the 2026 review complicates that
by recording human heart as also comparatively low-expressing. Because the mouse
has no cardiac phenotype, it could not be used to ask whether ManNAc protects the
heart.

## Why no frequency bands

Six patients, three families, no per-feature counts in the 2026 abstract, one
patient with no signs at all, and one of the two founding siblings not fully
examined. No denominator the entry can express would make a band true, so every
phenotype carries a description of who the feature was reported in and no
frequency.

## Leads not taken

- Consensus returned a 2024 Molecular Genetics and Metabolism item titled
  "N-acetylneuraminate pyruvate lyase deficiency: An emerging metabolic disorder
  of sialic acid catabolism" (Horowitch et al.) with no abstract. An author
  search and a journal-plus-term search of PubMed both failed to find it, which
  fits a conference abstract in one of that journal's meeting supplements. It has
  no PubMed record to cache, so nothing from it could be quoted. A later run with
  publisher access should check whether it reports patients beyond the six here.
- Firecrawl surfaced a human trial of oral ManNAc in GNE myopathy (Xu et al.,
  safety, pharmacokinetics and sialic acid production). ManNAc therefore has human
  safety and pharmacokinetic data in a different sialic acid disorder. That is
  worth citing if the treatment record is developed further; it is left out here
  because it studies another disease and this entry's treatment record is scoped
  to what has been shown in NPL deficiency.
- GEO and other dataset accessions were not searched for this disorder.
- No MONDO class exists for NPL deficiency. OLS4 mondo searches for
  "N-acetylneuraminate pyruvate lyase", "N-acetylneuraminate lyase", "sialic acid
  aldolase deficiency" and "NPL-CDG" all returned nothing, in a session where
  "sialuria" resolved to MONDO:0010028. Requesting a MONDO term would be the
  cleanest follow-up.
- `just check-genereviews` reports no GeneReviews and no StatPearls chapter for
  this disorder.
