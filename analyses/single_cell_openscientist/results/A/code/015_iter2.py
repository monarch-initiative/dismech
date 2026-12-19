# iter2: Benchmark contiguous-range vs point-list X reads with a larger buffer

import os, time, json
_sys = __import__("sys"); _sys.path.insert(0, "/agent/jobs/ee66acd2-caef-43bf-91c6-fcf8ac164fd6/provenance/pylibs")
cxg = __import__("cellxgene_census"); soma = __import__("tiledbsoma")
import pandas as pd, numpy as np
r = pd.read_parquet("work_cells.parquet")
var = pd.read_parquet("panel_var_human.parquet").sort_values("soma_joinid").reset_index(drop=True)
vids = var.soma_joinid.to_numpy()
oids = r.soma_joinid.to_numpy()
t0=time.time()
ctx = soma.SOMATileDBContext(tiledb_config={"soma.init_buffer_bytes":256*1024**2,
  "py.init_buffer_bytes":256*1024**2,
  "sm.compute_concurrency_level":4,"sm.io_concurrency_level":8,"vfs.s3.no_sign_request":"true"})
census = cxg.open_soma(census_version="2025-11-08", context=ctx)
X = census["census_data"]["homo_sapiens"].ms["RNA"].X["raw"]
print("open", round(time.time()-t0,1))
# A: contiguous slice of 50k obs joinids
lo = int(oids[0]); hi = lo+50000
t1=time.time()
tb = X.read(coords=(slice(lo,hi-1), vids)).tables().concat()
print("A contiguous 50k-range:", round(time.time()-t1,1),"s nnz",tb.num_rows)
# B: point list of 50k scattered ids, big buffer
t1=time.time()
tb2 = X.read(coords=(oids[:50000], vids)).tables().concat()
print("B points 50k:", round(time.time()-t1,1),"s nnz",tb2.num_rows)
