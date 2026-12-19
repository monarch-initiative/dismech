# Coverage audit: dismech cell types and diseases in CELLxGENE Census

Two input files are uploaded:

- `dismech_cell_types.tsv`: every Cell Ontology (CL) term that the dismech
  knowledge base cites under `cell_types` in its disorder entries, with the
  number of entries citing it.
- `dismech_diseases.tsv`: every dismech disorder entry with its MONDO
  disease term.

Using CELLxGENE Census (latest stable; Homo sapiens, `is_primary_data == True`):

1. Read only obs columns needed: cell_type_ontology_term_id,
   disease_ontology_term_id, disease, dataset_id, donor_id, tissue_general.
   Do NOT read all obs at once if it does not fit: iterate by tissue_general
   or use `census["census_info"]["summary_cell_counts"]` and the obs
   aggregation in chunks. The Census `summary_cell_counts` table already
   gives counts per (organism, category, ontology_term_id) and may be enough
   for cell-type and disease totals; use it first.
2. Cell types: for each CL term in the input, report (a) total cells in
   Census with exactly that term, (b) cells with that term from donors with
   disease != normal, (c) number of distinct diseases with >= 100 cells of
   that type, (d) whether the term is absent from Census as an exact label
   (dismech terms can be more specific or more general than Census
   annotations; for absent terms, report the nearest Census-annotated CL
   ancestor or descendant if you can resolve CL hierarchy, e.g. via the
   Census `cell_type_ontology_term_id` set plus an ontology lookup; say if you
   cannot).
3. Diseases: match dismech MONDO ids to Census `disease_ontology_term_id`
   exactly. For each match report cells, donors, datasets, tissue_general
   values, and whether those same datasets also contain `normal` donors
   (a within-dataset disease-vs-normal comparison is possible) and how many
   normal donors.
4. Output two CSV artifacts (cell_type_coverage.csv,
   disease_coverage.csv) plus a short markdown summary ranking the dismech
   diseases where Census supports a within-dataset, donor-level
   disease-vs-normal comparison with >= 3 donors per arm. Report the Census
   version.

Sandbox limits: ~2 CPU, 8 GiB RAM, ~10 minutes per code execution. Checkpoint
intermediate tables to parquet between executions.
