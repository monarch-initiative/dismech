# iter3: Contiguous-range panel X read over dataset e3cc5b85 (341 ionocytes)

import os, time
_sys = __import__("sys"); _sys.path.insert(0, "/agent/jobs/ee66acd2-caef-43bf-91c6-fcf8ac164fd6/provenance/pylibs")
cxg = __import__("cellxgene_census"); soma = __import__("tiledbsoma")
import pandas as pd, numpy as np
t0=time.time()
vids = np.sort(pd.read_parquet("panel_var_human.parquet").soma_joinid.to_numpy())
LO,HI = 7961203, 7996026   # e3cc5b85 full span (34,823 joinids)
ctx = soma.SOMATileDBContext(tiledb_config={"soma.init_buffer_bytes":64*1024**2,
  "sm.compute_concurrency_level":2,"sm.io_concurrency_level":4,"vfs.s3.no_sign_request":"true"})
census = cxg.open_soma(census_version="2025-11-08", context=ctx)
X = census["census_data"]["homo_sapiens"].ms["RNA"].X["raw"]
t1=time.time()
tb = X.read(coords=(slice(LO,HI), vids)).tables().concat()
print("range read", round(time.time()-t1,1),"s nnz",tb.num_rows)
d0=tb.column("soma_dim_0").to_numpy(); d1=tb.column("soma_dim_1").to_numpy(); dv=tb.column("soma_data").to_numpy()
cells=np.unique(d0)
M=np.zeros((len(cells),len(vids)),dtype=np.float32)
M[np.searchsorted(cells,d0), np.searchsorted(vids,d1)]=dv
np.save("pX_win_7961203.npy",M); np.save("pO_win_7961203.npy",cells)
print("cells with any panel count:",len(cells),"total",round(time.time()-t0,1))
