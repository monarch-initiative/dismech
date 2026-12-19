# iter3: Read panel X for the Deprez airway atlas shard (10,087 cells)

import os, time
_sys = __import__("sys"); _sys.path.insert(0, "/agent/jobs/ee66acd2-caef-43bf-91c6-fcf8ac164fd6/provenance/pylibs")
cxg = __import__("cellxgene_census"); soma = __import__("tiledbsoma")
import pandas as pd, numpy as np
t0=time.time()
sh = pd.read_parquet("shards.parquet", columns=["dataset_id","soma_joinid"])
vids = np.sort(pd.read_parquet("panel_var_human.parquet").soma_joinid.to_numpy())
DS='edc8d3fe-153c-4e3d-8be0-2108d30f8d70'
sub = np.sort(sh.loc[sh.dataset_id==DS,"soma_joinid"].to_numpy())
ctx = soma.SOMATileDBContext(tiledb_config={"soma.init_buffer_bytes":64*1024**2,
  "sm.compute_concurrency_level":2,"sm.io_concurrency_level":4,"vfs.s3.no_sign_request":"true"})
census = cxg.open_soma(census_version="2025-11-08", context=ctx)
X = census["census_data"]["homo_sapiens"].ms["RNA"].X["raw"]
t1=time.time()
tb = X.read(coords=(sub, vids)).tables().concat()
print("read", round(time.time()-t1,1), "nnz", tb.num_rows)
M=np.zeros((len(sub),len(vids)),dtype=np.float32)
M[np.searchsorted(sub,tb.column("soma_dim_0").to_numpy()), np.searchsorted(vids,tb.column("soma_dim_1").to_numpy())]=tb.column("soma_data").to_numpy()
np.save("pX_edc8d3fe.npy",M); np.save("pO_edc8d3fe.npy",sub)
print("saved", M.shape, "total", round(time.time()-t0,1))
