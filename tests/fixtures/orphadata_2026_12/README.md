# Orphadata fixtures, release of 2026-12-14

Five small product files in the XML layout Orphadata has served since its
release dated 2026-12-14 (root element `NJDBOR model="legacy"`). Each holds the
file header and a handful of `Disorder` elements copied unchanged from the
complete product file of that release; only the `count` of `DisorderList` was
rewritten. `tests/test_orphanet_xml_layouts.py` reads them.

| ORPHA code | Name | Why it is here |
|---|---|---|
| 558 | Marfan syndrome | Definition, inheritance, onset, epidemiology, phenotypes, cross-references |
| 284963 | Marfan syndrome type 1 | A "Subtype of disorder"; carries the FBN1 gene row |
| 2108 | Hallermann-Streiff syndrome | Gene row (CHD6) and the target of a "Moved to" relation |
| 2109 | Severe Hallermann-Streiff syndrome | Inactive and deprecated; no phenotypes, genes or prevalence |
| 511 | Maple syrup urine disease | Prevalence rows with a country, a continent, neither, an "Other" reference and expert validation |
| 391330 | X-linked osteoporosis with fractures | A "Family(ies)" prevalence row, several references on one row, a "not yet decided" mapping |
| 2266 | Hypotrichosis-intellectual disability, Lopes type | Obsolete and historical; a "Referred to" relation |
| 1793332 | Hypokalemic tubulopathy-metabolic acidosis-sensorineural hearing loss syndrome | A gene association with no gene in it |
| 707786 | Thalassemia | A "Group of disorders", which gets no record |

Not every code is in every product, as in the complete files.

## Source and licence

Orphadata: Free access data from Orphanet. © INSERM 1999. Available on
<https://www.orphadata.com>. Data version: XML products `en_product1`,
`en_product4`, `en_product6`, `en_product9_prev` and `en_product9_ages`,
release dated 2026-12-14.

Licensed under [Creative Commons Attribution 4.0 International](https://creativecommons.org/licenses/by/4.0/)
(CC BY 4.0). The files here are excerpts; nothing inside a `Disorder` element
was changed.
