---
provider: claude_code
cached: false
run_kind: manual_literature_sweep
disease: SUPT16H-Related Neurodevelopmental Disorder
gene: SUPT16H
mondo_id: MONDO:0859179
synonyms:
- neurodevelopmental disorder with dysmorphic facies and thin corpus callosum
- NEDDFAC
- SUPT16H-associated neurodevelopmental disorder
searched_on: '2026-12-23'
databases:
- PubMed
- Europe PMC
records_hits: 100
records_screened: 90
records_found: 90
records_cited: 6
citation_count: 6
---

# SUPT16H-related neurodevelopmental disorder: literature sweep

This is a manual PubMed sweep, not a deep-research provider run. It supports the new
`SUPT16H-Related_Neurodevelopmental_Disorder` entry (MONDO:0859179, OMIM 619480) and
records what the literature holds, what was cited, and what was left out.

## Searches

| # | Query | Records |
|---|---|---|
| 1 | `SUPT16H` | 86 |
| 2 | `Supt16[tiab]` | 3 |
| 3 | `"FACT complex"[tiab] AND (neurodevelopmental[tiab] OR "intellectual disability"[tiab])` | 4 |
| 4 | `dre4[tiab] AND (neuron*[tiab] OR brain[tiab])` | 1 |
| 5 | `14q11.2[tiab] AND (deletion[tiab] OR microdeletion[tiab]) AND (CHD8[tiab] OR SUPT16H[tiab])` | 6 |

The five searches returned 100 hits, 90 of them distinct. Query 1 searched the gene
symbol alone before pairing it with anything. Most of its 86 hits are FACT biochemistry,
structural biology, or cancer and virology papers that use SUPT16H as a marker or target,
with no disease content. All 90 titles were screened, and every record about human
disease, a SUPT16H animal model, or the 14q11.2 region was read at abstract level.

## What the sweep found

The clinical literature is two cohorts and a few case reports.

- **2020 founding cohort** (PMID:31924697): five individuals with de novo variants and
  corpus callosum anomalies in all three who were imaged.
- **2023 Drosophila study** (PMID:36255738): two more probands with de novo missense
  variants.
- **2026 cohort** (PMID:41556401): 24 individuals. 18 carried pathogenic or likely
  pathogenic variants, and 17 of them were analysed (one also carried a mosaic FGFR1
  variant). It is the source of most frequencies in the entry, and it found
  callosal hypoplasia in only 2 of 11 imaged.
- **Three later case reports** (PMID:40317652, PMID:38818817, PMID:42430062): no
  abstract in PubMed or Europe PMC and no PMC full text, so nothing in them could be
  read or quoted. Their titles say they describe a Japanese boy with congenital heart
  defects, a further syndromic case, and a child with co-occurring Pan-Chung-Bellen
  syndrome. They are named in the entry's notes and are leads for a later pass.

A 2022 analysis of de novo variants in 41,165 people with neurodevelopmental disorders
(PMID:35468861) listed SUPT16H among 11 high-confidence candidate genes. It came two years after the
founding cohort and adds statistical support but no clinical data, so it is not cited.

The 14q11.2 deletion literature matters for one patient. The founding cohort's
deletion carrier has a 2.05 Mb deletion (chr14:20511672-22562282; the paper gives no
genome build) whose coordinates span CHD8 in either build. This is read from the
coordinates, not stated by the paper. Older reports
proposed SUPT16H and CHD8 together as candidates for 14q11.2 deletion phenotypes
(PMID:17545556). A 2019 follow-up of those patients (PMID:30670789) concluded that the
syndrome is caused by loss of CHD8. The entry therefore treats the deletion carrier as
not attributable to SUPT16H alone. It quotes the founding paper and the Drosophila paper
for this, because both name the two-gene region.

The experimental literature is small and recent:

- zebrafish null mutants (in the 2026 cohort paper);
- the Drosophila orthologue dre4 (PMID:36255738, and the FACT neuroblast study
  PMID:38719542);
- a heterozygous mouse (PMID:36226587);
- heterozygous human iPSC-derived neural stem cells (PMID:36769360).

The earlier zebrafish supt16h haematopoiesis paper (PMID:33230303) is the origin of the
p53 link the 2026 authors build on. It concerns blood stem cells, not the nervous
system, so it is not cited.

## Cited

| PMID | Why |
|---|---|
| 31924697 | Founding cohort; inheritance, the deletion carrier, callosal and white matter findings, facial features. |
| 41556401 | Largest cohort and zebrafish work; most phenotype frequencies, variant spectrum, the neural crest, p53 and oligodendrocyte mechanism nodes. |
| 36255738 | Two probands, fly rescue assays showing partial loss of function, the CHD8 caveat. |
| 36226587 | Heterozygous mouse; neural stem cell proliferation and behaviour. Abstract only. |
| 36769360 | Human iPSC-derived neural stem cells; proliferation, apoptosis, PI3K/AKT/mTOR. |
| 38719542 | Drosophila FACT and neuroblast proliferation via glycolysis. |

## Found, not cited

| PMID | Why not cited |
|---|---|
| 40317652, 38818817, 42430062 | Case reports with no abstract or full text available. Named in the entry's notes. |
| 35468861 | Gene-discovery statistics only; no clinical data. |
| 33230303 | Zebrafish supt16h in haematopoietic stem cells; not neurodevelopmental. |
| 30670789, 17545556, 25735987, 25257502, 24243641 | 14q11.2 deletion and CHD8 literature; it bears on the deletion carrier, which is handled with quotes from the cited papers. |
| 31823155, 26834018, 40984926 | 14q11.2 duplications including CHD8 and SUPT16H; a different copy-number disorder. |
| 41126291 | Ssrp in Drosophila spermatogenesis; not SUPT16H and not neural. |
| remaining ~65 | FACT biochemistry, structure, cancer, virology or unrelated proteomics. |

## Leads not taken

- **The 2026 cohort's Supplementary Table 1**, with individual-level data, is not in the
  cached text. Every 2026 count in the entry comes from the main text and Tables 1 and 2.
  Where the text and table disagree (intellectual disability, epilepsy, head shape,
  GI/GU), the entry says so.
- **The three unreadable case reports.** If their full text becomes available, they may
  add heart defects and further callosal findings.
