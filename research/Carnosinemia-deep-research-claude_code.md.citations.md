# Citations for the Carnosinemia literature sweep

**Disease:** Carnosinemia (MONDO:0008921), CNDP1
**Searched:** 2026-12-19, PubMed (MEDLINE) via connector
**Queries:** `carnosinase deficiency carnosinemia serum`; `carnosinuria`; plus the
reference list of PMID:43200046 read from its cached PMC full text.

Seventeen distinct records were found. Five are cited in `kb/disorders/Carnosinemia.yaml`;
each of those is cached in `references_cache/` by `just fetch-reference`, and every
snippet in the entry was checked against its cache before the entry was written.

## Cited in the entry

| PMID | Year | Source | Cache | Used for |
|---|---|---|---|---|
| 43200046 | 2026 | Orphanet J Rare Dis, systematic review of 9 case reports | full_text_xml | The clinical, biochemical and genetic spectra; the causality conclusion; ascertainment bias; the homocarnosinosis/SPG11 reinterpretation; secondary reductions |
| 29027595 | 2018 | J Inherit Metab Dis, review | abstract_only | CNDP1 as the gene; the unconfirmed genetic basis; "may be a non-disease" |
| 7375183 | 1980 | Pediatr Res, case report | abstract_only | The high-residual-activity variant; the authors' own doubt about causality; profound intellectual disability with spastic quadriparesis |
| 7266778 | 1981 | Neuropediatrics, case report | abstract_only | Carnosinuria persisting on a meat-free diet |
| 2358806 | 1990 | J Neural Transm Suppl, review | abstract_only | "Serum carnosinase deficiency alone is not the cause"; 23 children reported; the asymptomatic mother of the **homocarnosinosis** family, later attributed to SPG11 |

## Found, not cited

| PMID | Year | Why not cited |
|---|---|---|
| 4172777 | 1968 | Perry's original Lancet report of the enzyme defect. No abstract in PubMed; `just fetch-reference` returns `unavailable`, so nothing can be quoted. |
| 9590040 | 1998 | Norwegian-language review of serum carnosinase deficiency and homocarnosinosis. `unavailable`; nothing retrievable to quote. |
| 1521330 | 1992 | Immunoreactive carnosinase protein in homocarnosinosis sera. A real lead on absent versus inactive protein, but it studies homocarnosinosis, not carnosinemia. |
| 3736769 | 1986 | Histidine restriction in homocarnosinosis. Belongs to a homocarnosinosis entry. |
| 413519 | 1977 | Familial cardiomyopathy with incidental persistent carnosinuria. French-language; carnosinuria is not its subject. |
| 38151612, 16309980, 8412016, 6616870 | various | Returned by the carnosinase search; on carnosinase biology or unrelated conditions rather than on carnosinase deficiency in patients. |
| 42158251, 27905001, 20301503 | various | Cobalamin and remethylation sources from an adjacent sweep; not about carnosine. |

## Not found

No clinical trial, no natural-history cohort, no registry, and no molecularly confirmed
case series exists for this disease. The systematic review says as much and calls for
international case registries. Nothing in this sweep contradicts that.
