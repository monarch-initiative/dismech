---
provider: claude
model: claude-opus-5-5
harness: targeted PubMed sweep (NCBI E-utilities) with abstracts cached by just fetch-reference
cached: false
generated: '2026-12-11T07:30:00Z'
template_variables:
  disease_name: Familial Isolated Hypoparathyroidism 2
  mondo_id: MONDO:0020798
  category: Mendelian
provider_attempts:
- provider: claude_code
  command: just research-disorder claude_code Familial_Isolated_Hypoparathyroidism_2
  outcome: failed before producing a report (the claude CLI is not signed in inside the curation container)
note: >
  Research provenance for the new entry in PR #21157. No deep-research
  provider could be run from the curation environment, so this records a
  targeted literature completeness check instead. Every claim in the entry is
  carried by an exact quote from a cached primary source in
  kb/disorders/Familial_Isolated_Hypoparathyroidism_2.yaml; do not take claims
  from this file without re-verifying them against the cited source.
---

# Familial Isolated Hypoparathyroidism 2 (GCM2): literature sweep

**MONDO:** MONDO:0020798 | **OMIM:** 618883 | **Gene:** GCM2 (hgnc:4198) |
**Inheritance:** autosomal recessive and autosomal dominant |
**OMIM phenotypic series:** OMIMPS:146200

## Searches run (PubMed, 2026-12-11)

| Query | Hits | Use |
|---|---|---|
| `GCM2[tiab] AND hypoparathyroidism[tiab]` | 50 | All human GCM2 hypoparathyroidism reports and mouse models checked |
| `GCM2[tiab] AND (penetrance OR carrier OR "allele frequency") AND hypoparathyroidism` | 8 | Penetrance and carrier data |
| `GCM2 AND hypoparathyroidism AND (calcitriol OR "vitamin D") AND (hypercalciuria OR nephrocalcinosis)` | 3 | Renal complications |
| `(GCM2 OR "PTH gene") AND (teriparatide OR "rhPTH" OR palopegteriparatide OR "parathyroid hormone replacement")` | 37 | PTH replacement in GCM2 patients |
| `(palopegteriparatide OR "TransCon PTH") AND (genetic OR congenital OR familial)` | 16 | No report in GCM2-related disease |

## Variant classes found

1. **Recessive loss of function** (the common form): homozygous or compound
   heterozygous variants that abolish DNA binding or transactivation, e.g.
   p.Arg47Leu (PMID:11602629), p.Gly63Ser and p.Arg67Cys (in the entry, with
   their sources), and the 2026 compound heterozygous family
   (PMID:42441246).
2. **Dominant negative** (heterozygous, rare): p.Asn502His (PMID:20463099,
   PMID:18712808) and other C-terminal variants (PMID:18583467), plus a
   heterozygous frameshift case (PMID:40655406).
3. **Low-penetrance association:** p.Arg110Trp, enriched in Indian patients
   but carried by 4 of 13 unaffected relatives (PMID:19940031). Added to the
   entry as a variant of uncertain significance.

Out of scope: heterozygous **activating** GCM2 variants (e.g. p.Tyr394Ser)
cause familial primary hyperparathyroidism, a different disease. A knock-in
mouse of that variant has normal parathyroid glands (PMID:37885910).

## Gaps checked and outcome

- **Penetrance:** only the p.Arg110Trp family data above; recessive families
  show full penetrance in the reports reviewed.
- **PTH replacement:** teriparatide in GCM2 patients (PMID:39439810,
  PMID:36405867) was already in the entry. Palopegteriparatide was added as an
  INDIRECT treatment from the phase 3 trial (PMID:42935168).
- **Renal complications of calcium and calcitriol:** hypercalciuria was
  already a phenotype; nephrocalcinosis in 28.8% of a mixed-cause pediatric
  cohort in which GCM2 was among the earliest-presenting genotypes
  (PMID:42937219) was added as INDIRECT evidence on conventional therapy.
- **GeneReviews:** no chapter (`just check-genereviews`).
