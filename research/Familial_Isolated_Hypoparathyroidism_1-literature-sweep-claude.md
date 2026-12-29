---
provider: claude
model: claude-opus-5-5
harness: targeted PubMed sweep (NCBI E-utilities) with abstracts cached by just fetch-reference
cached: false
generated: '2026-12-11T07:30:00Z'
template_variables:
  disease_name: Familial Isolated Hypoparathyroidism 1
  mondo_id: MONDO:0007796
  category: Mendelian
provider_attempts:
- provider: claude_code
  command: just research-disorder claude_code Familial_Isolated_Hypoparathyroidism_1
  outcome: failed before producing a report (the claude CLI is not signed in inside the curation container)
note: >
  Research provenance for the new entry in PR #21157. No deep-research
  provider could be run from the curation environment, so this records a
  targeted literature completeness check instead. Every claim in the entry is
  carried by an exact quote from a cached primary source in
  kb/disorders/Familial_Isolated_Hypoparathyroidism_1.yaml; do not take claims
  from this file without re-verifying them against the cited source.
---

# Familial Isolated Hypoparathyroidism 1 (PTH): literature sweep

**MONDO:** MONDO:0007796 | **OMIM:** 146200 | **Gene:** PTH (hgnc:9606) |
**Inheritance:** autosomal dominant and autosomal recessive |
**OMIM phenotypic series:** OMIMPS:146200

## Searches run (PubMed, 2026-12-11)

| Query | Hits | Use |
|---|---|---|
| `"PTH gene"[tiab] AND hypoparathyroidism[tiab] AND (mutation OR variant)` | 25 | Variant classes; all human PTH-variant reports checked |
| `(PTH OR "parathyroid hormone") AND (S32P OR Ser32Pro OR "p.S32P")` | 2 | Found the p.Ser32Pro family (PMID:32421798) |
| `(PTH[tiab] OR GCM2[tiab]) AND hypoparathyroidism AND (rhPTH OR "PTH(1-84)" OR "parathyroid hormone therapy" OR TransCon)` | 149 | PTH replacement therapy |
| `(palopegteriparatide OR "TransCon PTH") AND (GCM2 OR "PTH gene" OR "familial isolated hypoparathyroidism" OR "PTH mutation" OR "PTH variant")` | 3 | No report in PTH-related disease (one ADH1 case report) |
| `familial isolated hypoparathyroidism AND (nephrocalcinosis OR "renal function")` | 1 | Renal complications of conventional therapy |

## Variant classes found

The 2022 review PMID:35953118 counts nine PTH variants. The germline disease
variants fall into three mechanistic classes, each with its own pathophysiology
node in the entry:

1. **Signal-sequence variants that trap preproPTH in the ER** (dominant):
   p.Cys18Arg (PMID:2212001, PMID:18056632), p.Met14Lys (PMID:28938448),
   p.Ala16Lys (PMID:35165722).
2. **No processed hormone** (recessive): exon 2 skipping from a donor splice
   variant (PMID:1302009), p.Ser23Pro (PMID:10523031), p.Ser23Ter
   (PMID:22722080, PMID:29804071, PMID:37699739).
3. **Secreted but bioinactive hormone** (recessive): p.Arg25Cys in mature
   numbering (PMID:25891861, PMID:35120289), p.Gly12Glu (PMID:35165722),
   p.Ser32Pro (PMID:32421798). Measured PTH can be high, and the disease is
   then mistaken for pseudohypoparathyroidism.

p.Met1_Asp6del (found by chance in a case-control study) and the somatic
p.Arg83Ter in a parathyroid adenoma (both in PMID:35953118) are not disease
variants for this entry. Two 2025 rare variants of uncertain pathogenicity
(p.Val52Ile, p.Leu90Phe; PMID:40256360) are named in the entry's notes only,
and that paper's patients are not used as phenotype evidence.

## Gaps checked and outcome

- **Penetrance and carrier data:** none reported beyond segregation within
  single families.
- **PTH replacement:** palopegteriparatide is approved for chronic
  hypoparathyroidism in adults (PMID:42935168, phase 3 PaTHway at 3.5 years).
  No report in PTH-related disease was found, so the entry carries it as a
  treatment with `directness: INDIRECT`.
- **Renal complications of calcium and calcitriol:** nephrocalcinosis in 28.8%
  of a mixed-cause pediatric hypoparathyroidism cohort (PMID:42937219), added
  as INDIRECT evidence on the conventional-therapy treatment.
- **Phenotypes:** tetany at birth in the p.Ser32Pro sisters (PMID:32421798)
  added. Paresthesia and intracranial calcification were removed because the
  only reports of them were in patients with variants of uncertain
  pathogenicity.
- **GeneReviews:** no chapter (`just check-genereviews`).
