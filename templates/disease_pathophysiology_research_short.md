# Disease Characteristics Research Template (short)

## Target Disease
- **Disease Name:** {disease_name}
- **MONDO ID:** {mondo_id} (if available)
- **Causal gene(s):** {causal_genes}
- **OMIM:** {omim_id}
- **Synonyms:** {synonyms}
- **Category:** {category}

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Task

Write a research report on **{disease_name}** for curation into a disease
knowledge base. Search the primary literature (PubMed, OMIM, Orphanet,
GeneReviews, ClinGen) and cite it. Cover each heading below in one or a few
paragraphs. Say explicitly when something is unknown or does not apply to this
disease rather than omitting the heading.

1. **Disease information** — definition, classification, synonyms.
2. **Etiology** — causes: genetic, infectious, environmental, idiopathic.
3. **Phenotypes** — major clinical features, with frequencies and HPO terms where known.
4. **Genetics and molecular basis** — causal genes (HGNC symbols), variant types,
   functional consequence, affected proteins and pathways (GO terms).
5. **Environmental factors** — exposures that trigger, exacerbate, or predispose.
6. **Mechanism and pathophysiology** — the causal chain from initiating lesion or
   exposure to clinical features, step by step, naming cell types (CL) and
   processes (GO). This is the most important section.
7. **Anatomical structures affected** — organs and tissues (UBERON terms).
8. **Temporal development** — onset, course, recognized stages or phases.
9. **Inheritance and epidemiology** — mode of inheritance, prevalence or incidence
   with the population it was measured in.
10. **Diagnostics** — tests, biomarkers, and diagnostic criteria.
11. **Outcome and prognosis** — natural history, survival, major complications.
12. **Treatment** — therapies with their mechanisms and target molecules (drugs as
    CHEBI, procedures as NCIT).
13. **Prevention** — prophylaxis, screening, risk reduction.
14. **Other species** — natural disease in non-human animals, if reported.
15. **Model organisms** — animal and in vitro models, and which features of the
    human disease each does and does not reproduce.

## Citation Requirements

- Cite primary literature with a **PMID** for every mechanistic and clinical claim.
  A claim with no identifier cannot be curated.
- Include a **direct quote from the abstract** supporting each key statement, copied
  exactly.
- Say which kind of evidence each citation reports: human clinical, model organism,
  in vitro, or computational.
- Prefer recent reviews and landmark papers. Do not invent identifiers: if you are
  unsure a PMID is real, leave it out and say so.

## Output Format

A narrative organized under the numbered headings above. For each, give specific
facts (numbers, percentages, gene symbols, variant nomenclature), ontology term
suggestions (HP, GO, CL, UBERON, CHEBI, NCIT, MONDO) where they apply, and the
PMID plus abstract quote behind each claim.
