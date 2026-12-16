# iter2: Benchmark contiguous 50k-range X read

import os, time, json
_sys = __import__("sys"); _sys.path.insert(0, "/agent/jobs/ee66acd2-caef-43bf-91c6-fcf8ac164fd6/provenance/pylibs")
cxg = __import__("cellxgene_census"); soma = __import__("tiledbsoma")
import pandas as pd, numpy as np
r = pd.read_parquet("work_cells.parquet")
var = pd.read_parquet("panel_var_human.parquet").sort_values("soma_joinid").reset_index(drop=True)
vids = var.soma_joinid.to_numpy(); oids = r.soma_joinid.to_numpy()
t0=time.time()
ctx = soma.SOMATileDBContext(tiledb_config={"soma.init_buffer_bytes":64*1024**2,
  "sm.compute_concurrency_level":2,"sm.io_concurrency_level":4,"vfs.s3.no_sign_request":"true"})
census = cxg.open_soma(census_version="2025-11-08", context=ctx)
X = census["census_data"]["homo_sapiens"].ms["RNA"].X["raw"]
lo = int(oids[0])
t1=time.time()
tb = X.read(coords=(slice(lo,lo+49999), vids)).tables().concat()
print("contiguous 50k-range:", round(time.time()-t1,1),"s nnz",tb.num_rows,
      "distinct cells", len(np.unique(tb.column('soma_dim_0').to_numpy())))
print("total", round(time.time()-t0,1))
