# Registry and literature search log

All searches run 2026-12-05. Commands are in `code/04_registry_queries.sh`.
Every negative search below is paired with a positive control that passed through the same
endpoint, the same parsing code and the same filters, so a zero count is evidence of absence
in that source rather than a broken query.

## ClinicalTrials.gov, API v2, snapshot 2026-12-05

| Query | Filters | totalCount | Response saved |
|---|---|---|---|
| `query.cond=Turner Syndrome`, `query.term=apelin` | none | **0** | `ct_turner_apelin.json` |
| `query.cond=ovarian insufficiency OR Turner Syndrome`, `query.term=APLNR OR apelin receptor` | none | **0** | `ct_aplnr_poi.json` |
| `query.cond=Turner Syndrome`, `query.term=fertility preservation` (positive control) | none | 4 | `ct_turner_fertpres.json` |

Positive control returned NCT05078892, NCT06518746, NCT03381300 (ovarian cortex
cryopreservation and fertility attitudes in Turner syndrome). No registered trial targets,
measures or stratifies on the apelin axis in Turner syndrome or in primary ovarian
insufficiency.

## ClinGen gene-disease validity, full export, file header "FILE CREATED: 2026-12-05"

3,747 lines, 1,142,450 bytes, sha256 recorded in MANIFEST.yaml. Dump not bundled (recoverable).

- `APLN`: **0 curation rows**
- `APLNR`: **0 curation rows**
- positive controls present: `FMR1` / fragile X syndrome / MONDO:0010383 / Definitive;
  `NR5A1` / NR5A1-related sex development disorder / MONDO:1060211 / Definitive
- 21 lines in the export mention "ovarian"

## GenCC submissions export, retrieved 2026-12-05

48,560 lines, 27,536,251 bytes, sha256 recorded in MANIFEST.yaml. Dump not bundled (recoverable).

- `APLN`: **0 submission rows**
- `APLNR`: **0 submission rows**
- positive control `BMP15`: 4 rows (ovarian dysgenesis 2, Moderate x2 Ambry Genetics,
  Strong Labcorp Genetics; 46 XX gonadal dysgenesis, Supportive, Orphanet)

Interpretation: neither gene-disease curation resource holds any assertion linking APLN or
APLNR to ovarian failure, Turner syndrome or any other phenotype, while genes in the same
phenotypic space (BMP15, NR5A1, FMR1) are curated. The apelin axis has no human genetic
validity evidence as of 2026-12-05.

## PubMed searches returning zero results

Searched through the `search_pubmed` tool (NCBI E-utilities esearch over PubMed), 2026-12-05.
Long multi-concept queries return nothing in this tool, so a zero result here is weak evidence
of absence and these are recorded as **tool-level nulls, not verified literature absences**:

- `Turner syndrome 45,X oocyte loss mechanism meiosis X chromosome pairing fetal ovary`: 0
- `apelin receptor knockout mouse female fertility ovary`: 0
- `Turner syndrome fetal ovary germ cell depletion histology`: 0

Shorter keyword forms did return records, for example
`apelin receptor deficient mice reproduction`: 7 records, including PMID 29117554.

## Searches not run

- Monarch Initiative, DisGeNET and Open Targets were not queried. Any statement about absence
  of APLN/APLNR disease associations in those resources would be **unverified**.
- No controlled-access or patient-level data source was queried at any point in this run.
