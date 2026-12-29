# iter5: Read panel genes for the ionocyte-rich window of the Deprez nasal/tracheal atlas

import numpy as np, pandas as pd, time
_sys=__import__("sys"); _sys.path.insert(0,"/agent/jobs/ee66acd2-caef-43bf-91c6-fcf8ac164fd6/provenance/pylibs")
cxg=__import__("cellxgene_census"); soma=__import__("tiledbsoma")
ctx=soma.SOMATileDBContext(tiledb_config={"soma.init_buffer_bytes":64*1024**2,
  "sm.compute_concurrency_level":2,"sm.io_concurrency_level":4,"vfs.s3.no_sign_request":"true"})
t0=time.time(); census=cxg.open_soma(census_version="2025-11-08",context=ctx); print("open",round(time.time()-t0,1))
vids=np.sort(pd.read_parquet("panel_var_human.parquet").soma_joinid.to_numpy())
LO=56675168; HI=56705168
X=census["census_data"]["homo_sapiens"].ms["RNA"].X["raw"]
tb=X.read(coords=(slice(LO,HI),vids)).tables().concat()
d0=tb.column("soma_dim_0").to_numpy(); d1=tb.column("soma_dim_1").to_numpy(); dv=tb.column("soma_data").to_numpy()
cells=np.unique(d0)
M=np.zeros((len(cells),len(vids)),dtype=np.float32)
M[np.searchsorted(cells,d0),np.searchsorted(vids,d1)]=dv
np.save(f"pX_win_{LO}.npy",M); np.save(f"pO_win_{LO}.npy",cells)
print("cells",M.shape,"t",round(time.time()-t0,1))
