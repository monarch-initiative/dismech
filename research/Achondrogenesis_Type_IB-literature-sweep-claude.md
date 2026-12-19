---
provider: claude
model: claude-opus-5-5
harness: dismech curation-thread literature sweep (targeted PubMed E-utilities searches)
cached: false
generated: '2026-12-11T08:00:00Z'
template_variables:
  disease_name: Achondrogenesis Type IB
  mondo_id: MONDO:0010966
  category: Mendelian
verification:
  searches_run: 8
  primary_papers_found: 2
  new_references_added: 1
note: >
  Provenance record for PR #21156. The deep-research providers could not be run
  from the curation environment (the claude_code provider is not signed in and
  no other provider credentials are available), so this is a targeted PubMed
  sweep. Full text was reachable only through PMC; sources are cached as
  abstracts, and www.ncbi.nlm.nih.gov (Bookshelf) is blocked, so the GeneReviews
  chapter is available only as its PubMed abstract. The authoritative,
  snippet-validated evidence is in kb/disorders/Achondrogenesis_Type_IB.yaml.
  Do not import claims from this file without re-verifying the snippet against
  the cached source.
---

# Achondrogenesis Type IB: literature sweep

**MONDO:** MONDO:0010966 | **OMIM:** 600972 | **OMIM series:** OMIMPS:200600

## Searches

Run against PubMed E-utilities (`esearch`, default relevance sort). The count
is the number of PubMed hits on the day of the sweep.

| Query | Hits | Used for |
|---|---|---|
| achondrogenesis type 1B | 21 | Japanese G663R pedigrees (PMID:31880411); GeneReviews (PMID:20301689, already cited); mouse model (PMID:30685387, already cited) |
| achondrogenesis 1B SLC26A2 | 30 | Nothing new beyond the above and the 2023 genotype review (PMID:36660027, already cited) |
| achondrogenesis 1B prenatal diagnosis | 6 | First-trimester cystic hygroma letter (PMID:39004496): no PubMed abstract, not citable |
| DTDST achondrogenesis | 20 | Transport-activity study (PMID:11448940, already cited) |
| SLC26A2 genotype phenotype lethal | 12 | Genotype-phenotype correlation (PMID:8723100) |
| Slc26a2 mouse chondrocyte | 17 | Confirms PMID:30685387 as the model paper; the others study milder alleles |
| achondrogenesis 1B cleft palate | 2 | Neither paper is about ACG1B (recessive MED) |
| SLC26A2 sulfate transporter dysplasia prevalence | 11 | No ACG1B-specific prevalence figure |

## What was added to the entry

- **Variant.** PMID:31880411 reports homozygous c.1987G>A (p.G663R) in two
  unrelated Japanese ACG1B pedigrees and finds the variant only in Japanese
  databases. Added as a second variant.
- **Genotype-phenotype.** PMID:8723100 states that stop codons and
  transmembrane-domain substitutions mostly give ACG1B, while other mutations
  give the milder phenotypes. Added to the SLC26A2 record.
- **Hydrops.** PMID:31880411 describes the pedigrees as having prenatally
  lethal fetal hydrops and severe micromelia. Added to the hydrops phenotype.

## Not found or not added

- No source explains the nuchal thickening, hernias or cleft palate
  mechanistically; the knowledge-gap discussion stays open.
- PMID:39004496 (first-trimester cystic hygroma with micromelia) and the
  discovery paper PMID:8528239 have no PubMed abstract, so nothing quotable.
- No population prevalence for ACG1B was found.
- The 115-patient SLC26A2 cohort (PMID:42831386) contains no ACG1B patients
  (it spans recessive MED to diastrophic dysplasia).
