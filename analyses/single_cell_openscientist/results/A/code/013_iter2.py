# iter2: Set up chunked panel X read; time and checkpoint first 50k-cell chunk

import os, time, json
_sys = __import__("sys"); _sys.path.insert(0, "/agent/jobs/ee66acd2-caef-43bf-91c6-fcf8ac164fd6/provenance/pylibs")
cxg = __import__("cellxgene_census"); soma = __import__("tiledbsoma")
import pandas as pd, numpy as np
t0=time.time()

# ---- build the work list once ----
r = pd.read_parquet("resp_airway_epi_obs.parquet")
r = r[r.assay.astype(str).str.startswith("10x")].copy()
ION = {"CL:0017000","CL:0005006"}
ds_with = set(r.loc[r.cell_type_ontology_term_id.isin(ION),"dataset_id"].unique())
r = r[r.dataset_id.isin(ds_with)].copy()
r = r.sort_values("soma_joinid").reset_index(drop=True)
r.to_parquet("work_cells.parquet")
print("work cells:", len(r), "datasets:", r.dataset_id.nunique(), "donors:", r.donor_id.nunique())

var = pd.read_parquet("panel_var_human.parquet").sort_values("soma_joinid").reset_index(drop=True)
vids = var.soma_joinid.to_numpy()
gnames = var.feature_name.tolist()
vpos = {v:i for i,v in enumerate(vids)}

ctx = soma.SOMATileDBContext(tiledb_config={"soma.init_buffer_bytes":64*1024**2,
  "sm.compute_concurrency_level":2,"sm.io_concurrency_level":2,"vfs.s3.no_sign_request":"true"})
census = cxg.open_soma(census_version="2025-11-08", context=ctx)
X = census["census_data"]["homo_sapiens"].ms["RNA"].X["raw"]

CH = 50000
oids = r.soma_joinid.to_numpy()
nch = int(np.ceil(len(oids)/CH))
print("n chunks:", nch)
t1=time.time()
sub = oids[:CH]
tbl = X.read(coords=(sub, vids)).tables().concat()
print("chunk0 read", round(time.time()-t1,1), "nnz", tbl.num_rows)
d0 = tbl.column("soma_dim_0").to_numpy(); d1 = tbl.column("soma_dim_1").to_numpy()
dv = tbl.column("soma_data").to_numpy()
opos = {o:i for i,o in enumerate(sub)}
M = np.zeros((len(sub), len(vids)), dtype=np.float32)
ri = np.fromiter((opos[x] for x in d0), dtype=np.int64, count=len(d0))
ci = np.fromiter((vpos[x] for x in d1), dtype=np.int64, count=len(d1))
M[ri,ci] = dv
print("dense built", round(time.time()-t1,1), "CFTR total", M[:, gnames.index("CFTR")].sum())
np.save("Xchunk_000.npy", M)
json.dump({"CH":CH,"nch":nch,"done":[0],"genes":gnames}, open("xstate.json","w"))
print("elapsed", round(time.time()-t0,1))
