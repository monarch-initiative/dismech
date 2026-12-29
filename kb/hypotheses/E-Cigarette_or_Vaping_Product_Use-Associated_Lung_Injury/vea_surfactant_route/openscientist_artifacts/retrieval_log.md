# Retrieval log, vea_surfactant_route

Run date: 2026-12-04. Single iteration. Literature only, published aggregates only.

## What was accessed

One source was queried: the NCBI PubMed/MEDLINE E-utilities index, through the
`search_pubmed` tool of this environment. Returned fields were title, author
list, year, PMID and abstract. Nothing else was contacted. No full texts, no
publisher sites, no preprint servers, no CDC data portals, no patient records,
no clinical trial registries, no chemical databases.

## Queries issued, in order, with yield

| # | Query string | Hits returned |
|---|---|---|
| 1 | vitamin E acetate bronchoalveolar lavage EVALI | 12 |
| 2 | EVALI lung pathology biopsy autopsy histopathology vaping lung injury | 3 |
| 3 | vitamin E acetate pulmonary surfactant biophysics monolayer interfacial | 0 |
| 4 | ketene vitamin E acetate thermal degradation vaping | 1 |
| 5 | Blount vitamin E acetate bronchoalveolar lavage fluid patients lung injury outbreak comparison healthy | 0 |
| 6 | lipid-laden macrophages bronchoalveolar lavage vaping specificity oil red O | 2 |
| 7 | surfactant protein e-cigarette users airway lipidomics bronchoalveolar | 0 |
| 8 | exogenous surfactant therapy acute respiratory distress syndrome adults trial | 10 |
| 9 | Vitamin E Acetate in Bronchoalveolar-Lavage Fluid Associated with EVALI | 8 |
| 10 | pathology of vaping-associated lung injury not exogenous lipoid pneumonia | 10 |
| 11 | EVALI outbreak clinical characteristics hospitalized patients Illinois Wisconsin | 4 |
| 12 | EVALI follow-up pulmonary function diffusing capacity survivors | 10 (0 EVALI-specific) |
| 13 | vitamin E acetate 51 case patients 99 lavage samples CDC | 1 |
| 14 | vitamin E acetate surfactant model membrane phospholipid interaction lung | 1 |
| 15 | e-cigarette users alveolar macrophage bronchoalveolar lavage healthy never smokers | 1 |
| 16 | surfactant protein D SP-D biomarker acute respiratory distress syndrome plasma | 10 |
| 17 | Butt pathology of vaping-associated lung injury seventeen patients biopsy | 0 |
| 18 | vitamin E acetate ketene thermal degradation agent EVALI mechanism hypothesis | 0 |
| 19 | vitamin E acetate aerosol mouse lung compliance surfactant dysfunction model | 0 |
| 20 | EVALI corticosteroid treatment outcomes case series response | 4 |
| 21 | vaping associated lung injury pathology chemical pneumonitis | 9 |
| 22 | ketene lung injury vaping | 7 |
| 23 | EVALI surfactant | 15 (0 on topic) |
| 24 | alpha tocopherol surfactant inhibition alveolar | 2 (0 on topic) |
| 25 | EVALI decline cases 2020 vitamin E acetate removal market epidemiologic | 0 |
| 26 | lipoid pneumonia misnomer vaping lung injury Mukhopadhyay | 0 |
| 27 | EVALI chest CT imaging findings ground glass organizing pneumonia spectrum | 5 |
| 28 | vitamin E acetate instillation sheep rat lung injury tocopherol inhalation | 0 |
| 29 | bronchoalveolar lavage phospholipid phosphatidylcholine composition vaping lung injury patients | 1 |
| 30 | vitamin E acetate dose response concentration severity EVALI patients quantification | 0 |

Thirty queries, ten of which returned nothing. Query 23, the direct
"EVALI surfactant" query, returned 15 records of which none concerned
surfactant in EVALI patients; it surfaced unrelated surfactant-protein
biomarker and neonatal literature. That null is a result, recorded as
finding #2.

## Source limitations

1. Index behaviour. The tool wraps PubMed but did not behave like a plain
   boolean MEDLINE search. Long multi-term queries returned zero while short
   ones on the same topic returned hits (queries 3 vs 14, 5 vs 13, 19 vs 2).
   Recall is therefore not guaranteed and this is not a PRISMA-grade
   systematic review. Two papers expected on topic, Butt et al. NEJM 2019
   "Pathology of Vaping-Associated Lung Injury" and the CDC MMWR reports on
   the post-2019 case decline, were not retrieved by any query and are
   deliberately absent from the evidence matrix rather than cited from memory.
2. Abstracts only. Several abstracts were truncated mid-sentence by the tool
   (PMID 39970241, 40887642, 32605182, 33900686). Numbers quoted in this review
   are only those that appeared complete in the returned text. No table,
   figure, supplementary file or methods section was read, so within-study
   subgroup counts (for example the split of the 99 Blount comparators into
   nonsmokers, vapers and smokers) could not be recovered.
3. DOIs. DOIs are not returned by the tool. The few DOIs given in the findings
   and the report are stated from the agent's prior knowledge, are marked as
   such below, and should be treated as unverified. PMIDs are the stable
   identifiers here; each PMID in this review came back from a live query in
   this session.
4. One citation snippet for PMID 33740693 failed automatic validation against
   the stored abstract, most likely from a trailing-phrase mismatch. The
   finding it supported does not depend on it; the same counts appear in
   PMID 31860793.
5. Language and publication bias. English-language indexed literature only.
   EVALI was reported almost entirely from the United States, so the clinical
   evidence base reflects one regulatory and supply environment.
6. Date. The index contains records stamped into 2026. Anything published or
   indexed after 2026-12-04 is out of scope.

## What was inferred rather than accessed

- The statistics in `evidence_matrix.csv` and the figure (Wilson intervals,
  Fisher exact p, Haldane-corrected odds ratio) were computed by this agent
  from the counts 48/51 and 0/99 as printed in the PMID 31860793 abstract.
  Blount et al. did not publish these statistics; they are derived here.
- The evidence-tier assignment L1-L8 is this agent's judgement, not a
  published scheme.
- Every statement that a form of evidence is absent is an inference from
  thirty queries returning nothing, not a positive claim of non-existence.
