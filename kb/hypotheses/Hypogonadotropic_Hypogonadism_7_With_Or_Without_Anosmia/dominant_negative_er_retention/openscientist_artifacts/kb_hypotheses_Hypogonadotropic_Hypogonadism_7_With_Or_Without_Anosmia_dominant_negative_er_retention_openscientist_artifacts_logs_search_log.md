# Search and access log

All retrievals dated 2026-12-05 unless stated. No credentials were used; every endpoint is public.

## PubMed (`search_pubmed`, NCBI E-utils backed)

| # | Query | Hits | Usable |
|---|---|---|---|
| 1 | gonadotropin-releasing hormone receptor mutants dominant-negative endoplasmic reticulum retention | 2 | PMID:15105440, PMID:15886197 |
| 2 | GnRH receptor misfolded mutant pharmacological chaperone rescue IN3 indole | 1 | PMID:17555869 |
| 3 | GNRHR mutation hypogonadotropic hypogonadism compound heterozygous partial | 8 | PMID:33968656, 30575316, 29182666, 23155690, 20389088, 19449676, 15728205, 10999776 |
| 4 | GnRH receptor oligomerization dimerization gonadotrope native pituitary | **0** | **NEGATIVE: no paper retrieved showing GnRHR oligomerisation in native gonadotropes** |
| 5 | Gnrhr knock-in mouse E90K pharmacoperone in vivo rescue hypogonadotropic | 1 | PMID:24324164 |
| 6 | hypogonadotropic hypogonadism reversal GNRHR Q106R homozygous incomplete penetrance threshold | **0** | negative, query too specific; reformulated as #7 |
| 7 | reversal of hypogonadotropic hypogonadism GNRHR | 12 | PMID:42348776, 41206002, 40101754, 38437850, 36407308, 36371229, 31200363, 25226293, 25016926, 24732674 |
| 8 | oligogenic inheritance congenital hypogonadotropic hypogonadism digenic | 7 | PMID:28611058, 41771294, 35316923, 34539727, 37108593, 38148819, 42550786 |
| 9 | GnRH receptor number gonadotrope receptor reserve LH secretion threshold | **0** | **NEGATIVE: no paper retrieved quantifying gonadotrope GnRHR reserve** |
| 10 | Gnrhr hypomorphic mouse residual receptor expression fertility | **0** | **NEGATIVE: no allelic-series mouse quantifying the receptor threshold was retrieved** |

| 11 | dominant-negative GPCR mutant endoplasmic reticulum retention patients vasopressin V2 receptor nephrogenic diabetes insipidus | **0** | negative, query too specific; reformulated as #12 |
| 12 | dominant negative vasopressin V2 receptor mutant oligomerization retention | **0** | **NEGATIVE: no patient-level comparison case of a dominant-negative GPCR retrieved by this tool on this date** |
| 13 | gonadotrope GnRH receptor spare receptors LH secretion dose response desensitization | **0** | **NEGATIVE: third failed attempt at the gonadotrope receptor-reserve gap (see also #9, #10)** |
| 14 | GPCR dominant negative mutant trafficking | 10 | all 10 concern Rab/dynamin/arrestin dominant-negative constructs, not receptor-mutant sequestration. Only PMID:24530489 relevant (review, pharmacoperones overcome dominant negative effects). |
| 15 | GnRH receptor pharmacoperone rescue misfolded | 10 | PMID:40052453 (2026 review), 26783137, 24831790, 24530489, 24324164, 23351731, 23161143, 22595961, 21907908, 21818389 |

| 16 | heterozygous GNRHR variant hypogonadotropic hypogonadism single mutation patients | 3 | PMID:30575316, PMID:25016926, PMID:20696889 |

Searches 4, 9, 10, 11, 12 and 13 are recorded as genuine negative results of this search tool on this date. They are
the three places where the mechanistic chain needs quantitative data that the search did not surface. They
are not a claim that no such literature exists anywhere; the tool and date are stated so a curator can retry.

## Databases accessed

| Source | Endpoint / accession | Query | Result |
|---|---|---|---|
| gnomAD v4.1 | `POST https://gnomad.broadinstitute.org/api` | `gene(gene_symbol:"GNRHR", reference_genome:GRCh38){ gnomad_constraint, variants(dataset: gnomad_r4) }` | HTTP 200, 1117 variants, ENSG00000109163, ENST00000226413. Resolved, relevant. |
| gnomAD v4.1 | same endpoint | `variant(variantId:"4-67754019-T-C", dataset: gnomad_r4)` and 3 more | HTTP 200, ancestry strata returned. Resolved, relevant. |
| gnomAD v4.1 | same endpoint | one aliased query `g0..g15: gene(gene_symbol:"<RHO|CASR|MC4R|TSHR|PROKR2|FZD4|EDNRB|GPR161|GNRHR|TACR3|KISS1R|LHCGR|FSHR|MC2R|ADGRG1|GPR179>"){ gnomad_constraint }` | HTTP 200, 16 requested, 16 returned. **Rate limit encountered: 16 separate POSTs returned HTTP 429, so the queries were batched into one aliased request.** Resolved, relevant. |
| ClinVar | `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=clinvar&term=GNRHR[gene]` | 255 records, esummary for all, efetch rettype=vcv for 4 | Resolved, relevant. **Negative: 0 `<ModeOfInheritance>` and 0 `<Zygosity>` elements across 4 VCV XMLs totalling 333 kB.** |
| GenCC | `https://search.thegencc.org/download/action/submissions-export-tsv` | filter `gene_symbol == "GNRHR"` | HTTP 200, 27,536,251 bytes, 31,856 rows, 4 GNRHR submissions. Resolved, relevant. |
| MedGen | `esearch.fcgi?db=medgen&term=Hypogonadotropic hypogonadism 7 with or without anosmia` | 20 UIDs returned, none matching the HH7 concept | **PARTIAL FAILURE.** The free-text search did not return the HH7 concept; efetch on the top hit contained no `Autosomal recessive/dominant inheritance` string and no `HP:00004xx` term. MedGen was therefore NOT used as evidence for inheritance mode. |
| UniProt | `https://rest.uniprot.org/uniprotkb/P30968.json` | full entry | HTTP 200, GNRHR_HUMAN, entry version 221, sequence version 1, 328 aa, 7 TM helices. Resolved, relevant. |
| Ensembl REST | `https://rest.ensembl.org/lookup/symbol/homo_sapiens/GNRHR` | preflight only | HTTP 200, ENSG00000109163, chr4, strand -1. Preflight only, not used for a claim. |
| MyVariant.info | `https://myvariant.info/v1/query?q=GNRHR&size=1` | preflight only | HTTP 200. Preflight only, not used for a claim. |

| ClinGen | `https://search.clinicalgenome.org/kb/gene-validity/download` | full gene-disease validity export, filter `GENE SYMBOL == "GNRHR"` | HTTP 200, 1,142,450 bytes, 3747 lines, embedded header `FILE CREATED: 2026-12-05`, 3741 curations over 3088 genes. **Negative: 0 GNRHR curations.** Informative, because 7 of 20 CHH/HH panel genes are curated, 3 at Definitive (ANOS1 XL, PROK2 SD, PROKR2 AD). |

## Sources NOT accessed

- **ClinicalTrials.gov**: not queried. No claim about trials is made in the report.
- **GTEx / Human Protein Atlas / pituitary single-cell atlases**: not queried. The report makes no claim
  about GNRHR expression level or gonadotrope-specific co-expression stoichiometry.
- **OMIM**: not queried (API key required). HH7 phenotype MIM number is cited from the disease name only.

## Environment

OpenScientist `execute_code` sandbox, Python 3.12. Importable modules are restricted to an allow list:
pandas, numpy, scipy, matplotlib, seaborn, statsmodels, sklearn, math, statistics, collections, itertools,
functools, operator, datetime, time, re, json, os, requests, networkx, scanpy, anndata, h5py. Attempts to
import `urllib.request`, `io` and `hashlib` were blocked, which is why all HTTP goes through `requests` and
why checksums were computed host-side with `sha256sum` rather than in the analysis code.

The sandbox filesystem does not persist between `execute_code` calls. Every analysis therefore refetches its
inputs in the same process, and the scripts in `code/` are written to be self-contained for that reason.
