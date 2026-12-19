# Test dismech cellular claims against disease-vs-normal single-cell data in CELLxGENE Census

The uploaded file `C_claims.tsv` lists 12 claims from the dismech knowledge base
(ulcerative colitis, psoriasis, asthma, cystic fibrosis) of the form "cell type X
is increased/decreased" or "gene G is up/down in cell type X". For each claim,
test it against CELLxGENE Census (Homo sapiens, stable) and score it
**supported / not supported / contradicted / not testable**, with reasons.

## Platform facts measured by a probe job on 2026-12-14 (binding)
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

## Method requirements

1. For each disease, find Census datasets with cells annotated with that
   disease (match `disease_ontology_term_id` to the MONDO id) in the relevant
   tissue AND normal donors in the same dataset. Prefer within-dataset
   comparisons; report dataset_id, title, collection, n donors per arm, n cells.
   If no dataset has both arms, say so; a cross-dataset comparison is weak
   evidence and must be labelled as such.
2. Unit of analysis is the donor. Proportions: per-donor cell-type share of
   the relevant compartment (e.g. goblet share of epithelial cells), compared
   with a Mann-Whitney or a donor-level logistic/beta model. Expression:
   per-donor pseudobulk of raw counts in that cell type (sum counts, CPM/log),
   compared disease vs normal across donors (Mann-Whitney, or a simple
   negative-binomial/limma-style model if feasible). Require >= 3 donors per
   arm and >= 20 cells of the cell type per donor-sample to include that donor.
   Never test at the cell level.
3. Use the Census author cell_type annotations; state which CL terms you
   grouped and why. Annotation granularity differs between datasets.
4. Report effect size (fold change of donor medians, or log2FC of pseudobulk),
   p-value, donors per arm, and the dataset(s). Apply BH correction across the
   claims you test and report both.
5. Caveats to address explicitly: donor confounding (disease and normal donors
   from different labs/protocols), lesional vs non-lesional vs inflamed vs
   non-inflamed sampling, annotation quality, rare cell types (eosinophils and
   neutrophils are poorly captured by 10x scRNA-seq), and that mRNA is not
   protein or channel activity.
6. Output a CSV artifact `claim_scores.csv` (claim_id, verdict, dataset_ids,
   donors_disease, donors_normal, effect, p, q, note) and, per tested claim, a
   PNG per-donor plot. Also propose up to two further claims of your own from
   these entries that the data can test, and test them if the budget allows.
