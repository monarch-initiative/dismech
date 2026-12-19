---
provider: claude
model: claude-opus-5-5
harness: dismech curation-thread literature sweep (targeted PubMed E-utilities searches)
cached: false
generated: '2026-12-11T07:30:00Z'
template_variables:
  disease_name: Primary Bilateral Macronodular Adrenal Hyperplasia
  mondo_id: MONDO:0009049
  category: Mendelian
verification:
  searches_run: 6
  primary_papers_found: 4
  new_references_added: 9
note: >
  Provenance record for PR #21154. The deep-research providers could not be run
  from the curation environment (the claude_code provider is not signed in and
  no other provider credentials are available), so this is a targeted PubMed
  sweep aimed at the gaps the first review named: syndromic and cAMP-pathway
  genes, somatic GNAS, receptor-directed therapy, imaging and surgical outcome,
  and the ARMC5 molecular function. Full text was reachable only through PMC;
  most sources are cached as abstracts. The authoritative, snippet-validated
  evidence is in kb/disorders/Primary_Bilateral_Macronodular_Adrenal_Hyperplasia.yaml.
  Do not import claims from this file without re-verifying the snippet against
  the cached source.
---

# Primary Bilateral Macronodular Adrenal Hyperplasia: literature sweep

**MONDO:** MONDO:0009049 | **OMIM series:** OMIMPS:219080 (AIMAH1 GNAS,
AIMAH2 ARMC5, AIMAH3 KDM1A)

## Searches

Run against PubMed E-utilities (`esearch`, default relevance sort). The count
is the number of PubMed hits on the day of the sweep.

| Query | Hits | Used for |
|---|---|---|
| primary bilateral macronodular adrenal hyperplasia genetics | 121 | Reviews of the genetic causes (PMID:35402764, PMID:30075949) |
| macronodular adrenal hyperplasia GNAS | 19 | Primary report of a nodule-restricted GNAS mutation (PMID:19509103) |
| macronodular adrenal hyperplasia propranolol | 7 | Beta-blockade case (PMID:19564707) |
| ARMC5 CUL3 | 7 | ARMC5 substrate-adaptor function (PMID:35862218) |
| macronodular adrenal hyperplasia aberrant receptors review | 36 | Aberrant receptor reviews (PMID:15380809, PMID:25971648, PMID:32053747) |
| macronodular adrenal hyperplasia series unilateral adrenalectomy | 7 | 32-case series with surgical outcomes (PMID:37116968) |

## What was added to the entry

- **Genetics.** PMID:19509103 (16 AIMAH patients) found germline MEN1, FH and
  APC mutations in one patient each, a PDE11A variant in another, and a GNAS
  mutation confined to the nodules of one patient. PMID:35402764 states that
  MEN1, APC and FH mutations are not found in PBMAH outside the corresponding
  syndromes, and lists MC2R, GNAS, PRKAR1A and PDE11A among cAMP pathway
  defects; PMID:30075949 adds PDE8B and states that somatic GNAS mutation is
  rare in PBMAH. The entry records MEN1, APC and FH as risk factors, GNAS as a
  rare somatic driver, and PDE11A, PDE8B, MC2R and PRKAR1A as unclassified.
- **ARMC5 frequency.** PMID:35402764 gives ARMC5 as the cause of more than 80%
  of familial and 30% of apparently sporadic PBMAH.
- **ARMC5 function.** PMID:35862218 shows ARMC5 acts as the substrate adaptor
  between full-length SREBF and a CUL3-based E3 ligase.
- **Treatment.** PMID:19564707 reports that a 3-day propranolol test
  normalised cortisol and that long-term propranolol kept it normal, with side
  effects. PMID:15380809 and PMID:32053747 describe receptor-directed therapy.
  PMID:37116968 reports remission in more than 90% after unilateral resection
  of the larger gland.

## Not found or not added

- No GeneReviews chapter covers PBMAH.
- No source found for a GnRH agonist (leuprolide) in LH/hCG receptor-dependent
  PBMAH that could be fetched and quoted, so that treatment was not added.
- No cited source gives frequencies for the cAMP-pathway genes in PBMAH.
