# PubMed search log

Tool: OpenScientist `search_pubmed` (NCBI E-utilities backend, PubMed).
Search dates: all 2026-12-05. 77 records reviewed in total.

This log records every `search_pubmed` call issued during the run, including
the ones that returned nothing. Queries that returned zero records because of
query length are labelled **unresolved**, not as verified absences: the tool
returns no results for long multi-term strings regardless of what PubMed
contains, so these do not establish that no such literature exists.

Quantified absence claims in the report come from `eutils_search_log.json`
(direct `esearch.fcgi` counts with explicit field tags), not from this log.

| # | Query | Records | Outcome |
|---|-------|---------|---------|
Record counts for queries 1-14 (iterations 1 and 2) were not retained in a
machine-readable log at the time; only the PMIDs they surfaced were carried
forward into findings. They are listed here as succeeded with count not
retained. This is a provenance limitation of the run, stated rather than
back-filled from memory. Counts for queries 15-21 are as returned by the tool
in this session.

| 1 | fragile X premutation primary ovarian insufficiency mechanism | not retained | succeeded |
| 2 | FMR1 premutation CGG repeat ovarian insufficiency risk | not retained | succeeded |
| 3 | FMRpolyG RAN translation ovary granulosa | not retained | succeeded |
| 4 | CGG repeat RNA toxicity granulosa cell | not retained | succeeded |
| 5 | FMR1 premutation mouse model ovarian phenotype | not retained | succeeded |
| 6 | premutation CGG knock-in mouse follicle atresia | not retained | succeeded |
| 7 | FMR1 mRNA level premutation repeat length correlation | not retained | succeeded |
| 8 | FMR1 premutation granulosa cell Sam68 sequestration | not retained | succeeded |
| 9 | FXPOI age at menopause CGG repeat curvilinear | not retained | succeeded |
| 10 | AGG interruptions FMR1 ovarian insufficiency risk | not retained | succeeded |
| 11 | FMR1 premutation AMH antral follicle count carriers | not retained | succeeded |
| 12 | FMR1 normal range CGG repeat ovarian reserve replication | not retained | succeeded |
| 13 | polygenic age at menopause modifier FMR1 premutation | not retained | succeeded |
| 14 | FMR1 premutation methylation mosaicism repeat size | not retained | succeeded |
| 15 | full mutation fragile X women premature ovarian failure not increased | 12 | succeeded |
| 16 | FMRP expression oocyte granulosa folliculogenesis Fmr1 | 3 | succeeded |
| 17 | accelerated primordial follicle activation AMH atresia fragile X premutation theory | 1 | succeeded |
| 18 | Mailick curvilinear CGG age at menopause premutation carriers | 1 | succeeded |
| 19 | ovarian response full mutation versus premutation preimplantation genetic testing | 2 | succeeded |
| 20 | Sonigo ovarian reserve fragile X premutation full mutation controlled stimulation | 1 | succeeded |
| 21 | FMRpolyG inclusions pituitary ovary premutation mice Buijsen | 1 | succeeded |
| U1 | FMR1 premutation mouse knock-in CGG ovarian follicle depletion granulosa | 0 | **unresolved** (query length) |
| U2 | FMRP oocyte folliculogenesis function Fmr1 knockout ovary | 0 | **unresolved** (query length) |
| U3 | CGG repeat RNA foci sequestration SAM68 DGCR8 hnRNP premutation | 0 | **unresolved** (query length) |
| U4 | FMR1 premutation DNA damage response oocyte ovarian aging | 0 | **unresolved** (query length) |
| U5 | FMR1 premutation oxidative stress DNA damage granulosa | 0 | **unresolved** (query length) |
| U6 | fragile X full mutation women ovarian reserve AMH normal premutation comparison | 0 | **unresolved** (query length) |

U4 and U5 matter for the report: the DNA-damage-response and oxidative-stress
alternatives to RNA toxicity in the ovary were **not** successfully searched,
so the report must not claim an absence of evidence for them. U6 was
subsequently resolved by query 19, which returned PMID 32483686.
