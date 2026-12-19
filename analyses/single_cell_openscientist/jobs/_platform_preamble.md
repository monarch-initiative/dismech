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
