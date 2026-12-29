# iter6: Read panel gene counts for the CF carina-of-trachea dataset (contiguous slice)

import os, time
t0=time.time()
os.environ["TMPDIR"]="/agent/jobs/ee66acd2-caef-43bf-91c6-fcf8ac164fd6/provenance/tmp"
__import__("sys").path.insert(0,"/agent/jobs/ee66acd2-caef-43bf-91c6-fcf8ac164fd6/provenance/pylibs")
import pandas as pd, numpy as np
tiledbsoma=__import__("tiledbsoma"); cxg=__import__("cellxgene_census")
P="/agent/jobs/ee66acd2-caef-43bf-91c6-fcf8ac164fd6/provenance/"
var=pd.read_parquet(P+"panel_var_cf.parquet").sort_values("soma_joinid").reset_index(drop=True)
gids=var.soma_joinid.values.tolist()
ctx = tiledbsoma.SOMATileDBContext(tiledb_config={"soma.init_buffer_bytes":32*1024**2,"sm.compute_concurrency_level":2,"sm.io_concurrency_level":2,"vfs.s3.no_sign_request":"true"})
census = cxg.open_soma(census_version="stable", context=ctx)
X = census["census_data"]["homo_sapiens"].ms["RNA"].X["raw"]
print("open", round(time.time()-t0,1))
lo,hi=25959307,25975161
t1=time.time()
tbl=X.read(coords=(slice(lo,hi), gids)).tables().concat()
print("rows",tbl.num_rows, round(time.time()-t1,1),"s")
d=tbl.column("soma_dim_0").to_numpy(); g=tbl.column("soma_dim_1").to_numpy(); v=tbl.column("soma_data").to_numpy()
np.savez_compressed(P+"cfTrachea_X.npz", d=d, g=g, v=v, gids=np.array(gids), lo=lo, hi=hi)
print("saved", round(time.time()-t0,1))
