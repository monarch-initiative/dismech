# iter2: Benchmark a 400k-joinid-range panel X read to see if cost is per-call fixed

import os, time
_sys = __import__("sys"); _sys.path.insert(0, "/agent/jobs/ee66acd2-caef-43bf-91c6-fcf8ac164fd6/provenance/pylibs")
cxg = __import__("cellxgene_census"); soma = __import__("tiledbsoma")
import pandas as pd, numpy as np
r = pd.read_parquet("work_cells.parquet")
var = pd.read_parquet("panel_var_human.parquet").sort_values("soma_joinid").reset_index(drop=True)
vids = var.soma_joinid.to_numpy(); oids = r.soma_joinid.to_numpy()
ctx = soma.SOMATileDBContext(tiledb_config={"soma.init_buffer_bytes":64*1024**2,
  "sm.compute_concurrency_level":2,"sm.io_concurrency_level":4,"vfs.s3.no_sign_request":"true"})
census = cxg.open_soma(census_version="2025-11-08", context=ctx)
X = census["census_data"]["homo_sapiens"].ms["RNA"].X["raw"]
lo = int(oids[0])
t1=time.time()
n=0; cells=set()
for tb in X.read(coords=(slice(lo,lo+399999), vids)).tables():
    n += tb.num_rows
    if time.time()-t1 > 38: print("stopping early at", round(time.time()-t1,1)); break
print("400k-range read:", round(time.time()-t1,1),"s nnz",n)
