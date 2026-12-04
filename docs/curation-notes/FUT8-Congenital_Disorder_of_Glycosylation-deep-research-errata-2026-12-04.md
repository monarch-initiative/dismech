# Errata for the FUT8-CDG OpenScientist report — 2026-12-04

Scope: `research/FUT8-Congenital_Disorder_of_Glycosylation-deep-research-openscientist.md`,
the OpenScientist run used for `kb/disorders/FUT8-Congenital_Disorder_of_Glycosylation.yaml`.

**Two statements in that report are wrong, and neither should be reused.** The
report is left exactly as the provider returned it; research reports under
`research/` are raw provider output, so the correction is recorded here and in
the disease entry's `notes`.

## 1. "CDG-IIj" and "congenital disorder of glycosylation type IIj" are not FUT8-CDG

The report gives FUT8-CDG a legacy CDG type in two places:

- the header line: "**CDG classification:** Type II (CDG-IIj)";
- the clinical-overview paragraph: "FUT8-CDG (CDG type IIj) …", whose synonym
  list includes both **"CDG-IIj"** and **"congenital disorder of glycosylation
  type IIj"**.

Both aliases name a different disease. CDG-IIj is **COG4-CDG** (OMIM:613489,
MONDO:0013281), the Golgi trafficking defect first described in PMID:19494034.
FUT8-CDG (OMIM:618005, MONDO:0020775) was described in 2018, after the
roman-numeral CDG nomenclature had been replaced by gene-based names, and it has
no legacy type. Neither alias appears in the FUT8 entry's `synonyms`.

## 2. Not all reported patients are homozygous

The report says every reported FUT8-CDG patient is homozygous. The patients of
PMID:29304374 and PMID:33312876 include compound heterozygotes, which the FUT8
entry's `inheritance` block records.
