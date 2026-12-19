# Coverage audit: dismech cell types and diseases in CELLxGENE Census

## Platform facts measured by a probe job on 2026-12-14 (use these; they override any other limits stated below)

- Each code execution is killed at about **60 s wall clock**. Memory is a hard
  **2 GiB** cgroup cap; CPU quota is **0.5 core**. No background process
  survives the end of a call. /tmp is a 1 GiB tmpfs; the root is read-only; the
  job working directory has ~47 GiB free. Checkpoint everything to disk (parquet/npz)
  between calls and design every unit of work to finish in < 45 s.
- `import sys` is rejected by a static check; use `__import__("sys")`.
- cellxgene_census is not preinstalled. This recipe works in ~8 s (run once, in
  the working directory, with TMPDIR and PIP_CACHE_DIR pointed at the job disk):

```
pip install -q --no-input --no-deps --disable-pip-version-check --target ./pylibs \
    cellxgene-census tiledbsoma somacore s3fs fsspec aiobotocore \
    aioitertools botocore jmespath more-itertools pyarrow-hotfix shapely
pip install -q --no-input --no-deps --disable-pip-version-check --upgrade --target ./pylibs somacore==1.0.29
```
  then `__import__("sys").path.insert(0, "<abs path>/pylibs")` at the top of each call.
- Open the Census with a bounded context: `tiledbsoma.SOMATileDBContext(tiledb_config={"soma.init_buffer_bytes": 64*1024**2, "sm.compute_concurrency_level": 2, "sm.io_concurrency_level": 2, "vfs.s3.no_sign_request": "true"})`.
  `open_soma(census_version="stable")` resolves to 2025-11-08 and takes ~6.5 s;
  an obs read for all human pulmonary ionocytes (CL:0017000, primary) took 8.4 s
  and returned 2,623 cells from 8 datasets and 104 donors.
- For X (expression) reads: query only the needed genes (var soma_joinids) and
  only the needed obs soma_joinids, in small batches (e.g. 20k-50k cells per
  call, timing the first batch and adjusting), accumulating per-donor x
  cell-type sums to disk. If a full pass cannot fit in the iteration budget,
  subsample cells per donor x cell type with a fixed seed (e.g. at most 300
  cells per donor x cell type) and say so. Ionocytes are rare: never subsample
  them.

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

Sandbox limits: see Platform facts above. Checkpoint
intermediate tables to parquet between executions.
