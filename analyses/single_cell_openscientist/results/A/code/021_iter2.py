# iter2: Read panel X for chunk 0 (50k sampled airway epithelial cells)

import os, time
_sys = __import__("sys"); _sys.path.insert(0, "/agent/jobs/ee66acd2-caef-43bf-91c6-fcf8ac164fd6/provenance/pylibs")
cxg = __import__("cellxgene_census"); soma = __import__("tiledbsoma")
import pandas as pd, numpy as np
t0=time.time()
samp = pd.read_parquet("sample_cells.parquet")
var = pd.read_parquet("panel_var_human.parquet").sort_values("soma_joinid").reset_index(drop=True)
vids = var.soma_joinid.to_numpy(); gnames = var.feature_name.tolist()
ctx = soma.SOMATileDBContext(tiledb_config={"soma.init_buffer_bytes":64*1024**2,
  "sm.compute_concurrency_level":2,"sm.io_concurrency_level":4,"vfs.s3.no_sign_request":"true"})
census = cxg.open_soma(census_version="2025-11-08", context=ctx)
X = census["census_data"]["homo_sapiens"].ms["RNA"].X["raw"]
k=0
sub = samp.loc[samp.chunk==k,"soma_joinid"].to_numpy()
t1=time.time()
tb = X.read(coords=(sub, vids)).tables().concat()
d0=tb.column("soma_dim_0").to_numpy(); d1=tb.column("soma_dim_1").to_numpy(); dv=tb.column("soma_data").to_numpy()
M=np.zeros((len(sub),len(vids)),dtype=np.float32)
M[np.searchsorted(sub,d0), np.searchsorted(vids,d1)]=dv
np.save(f"panelX_chunk{k}.npy", M); np.save(f"panelX_oid{k}.npy", sub)
print("chunk",k,"read",round(time.time()-t1,1),"nnz",tb.num_rows,"CFTRsum",float(M[:,gnames.index('CFTR')].sum()))
print("total",round(time.time()-t0,1))
