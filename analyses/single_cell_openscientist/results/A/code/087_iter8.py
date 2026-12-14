# iter8: Read the panel genes for the matched normal carina-of-trachea controls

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
lo,hi=26030966,26055785
tbl=X.read(coords=(slice(lo,hi), gids)).tables().concat()
print("rows",tbl.num_rows, round(time.time()-t0,1))
np.savez_compressed(P+"carinaNormal_X.npz", d=tbl.column("soma_dim_0").to_numpy(),
                    g=tbl.column("soma_dim_1").to_numpy(), v=tbl.column("soma_data").to_numpy(),
                    gids=np.array(gids))
print("saved", round(time.time()-t0,1))
