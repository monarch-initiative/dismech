# iter6: Time point-coordinate X reads to size the chunk safely

import os, time
t0=time.time()
os.environ["TMPDIR"]="/agent/jobs/ee66acd2-caef-43bf-91c6-fcf8ac164fd6/provenance/tmp"
__import__("sys").path.insert(0,"/agent/jobs/ee66acd2-caef-43bf-91c6-fcf8ac164fd6/provenance/pylibs")
import pandas as pd, numpy as np
tiledbsoma=__import__("tiledbsoma"); cxg=__import__("cellxgene_census")
P="/agent/jobs/ee66acd2-caef-43bf-91c6-fcf8ac164fd6/provenance/"
sel=pd.read_parquet(P+"hlca_lung_sel.parquet").sort_values("soma_joinid").reset_index(drop=True)
var=pd.read_parquet(P+"panel_var_cf.parquet").sort_values("soma_joinid").reset_index(drop=True)
gids=var.soma_joinid.values.tolist()
ctx = tiledbsoma.SOMATileDBContext(tiledb_config={"soma.init_buffer_bytes":16*1024**2,"sm.compute_concurrency_level":1,"sm.io_concurrency_level":1,"vfs.s3.no_sign_request":"true"})
census = cxg.open_soma(census_version="stable", context=ctx)
X = census["census_data"]["homo_sapiens"].ms["RNA"].X["raw"]
print("open", round(time.time()-t0,1))
ids=sel.soma_joinid.values[:500].tolist()
t1=time.time()
tbl=X.read(coords=(ids,gids)).tables().concat()
print("500 cells:", tbl.num_rows, "rows", round(time.time()-t1,1),"s")
t1=time.time()
ids2=sel.soma_joinid.values[500:2500].tolist()
tbl=X.read(coords=(ids2,gids)).tables().concat()
print("2000 cells:", tbl.num_rows, "rows", round(time.time()-t1,1),"s")
