# iter6: Read panel gene counts for HLCA lung airway epithelial cells (CF and normal donors), chunked with checkpointing

import os, time
t_start=time.time()
os.environ["TMPDIR"]="/agent/jobs/ee66acd2-caef-43bf-91c6-fcf8ac164fd6/provenance/tmp"
__import__("sys").path.insert(0,"/agent/jobs/ee66acd2-caef-43bf-91c6-fcf8ac164fd6/provenance/pylibs")
import pandas as pd, numpy as np
tiledbsoma=__import__("tiledbsoma"); cxg=__import__("cellxgene_census")
P="/agent/jobs/ee66acd2-caef-43bf-91c6-fcf8ac164fd6/provenance/"
sel=pd.read_parquet(P+"hlca_lung_sel.parquet").sort_values("soma_joinid").reset_index(drop=True)
var=pd.read_parquet(P+"panel_var_cf.parquet").sort_values("soma_joinid").reset_index(drop=True)
gids=var.soma_joinid.values.tolist()
gcol={g:i for i,g in enumerate(gids)}

outp=P+"cfX.npz"
done=set()
rows=[]
if os.path.exists(outp):
    z=np.load(outp, allow_pickle=True)
    rows=[z['M']]; done=set(z['done'].tolist())
    print("resuming, chunks done:", len(done))

ctx = tiledbsoma.SOMATileDBContext(tiledb_config={"soma.init_buffer_bytes":64*1024**2,"sm.compute_concurrency_level":2,"sm.io_concurrency_level":2,"vfs.s3.no_sign_request":"true"})
census = cxg.open_soma(census_version="stable", context=ctx)
X = census["census_data"]["homo_sapiens"].ms["RNA"].X["raw"]
print("open", round(time.time()-t_start,1))

CH=4000
chunks=[(i, sel.soma_joinid.values[i:i+CH]) for i in range(0,len(sel),CH)]
M = np.zeros((len(sel), len(gids)), dtype=np.float32)
if rows: M = rows[0]
pos={j:i for i,j in enumerate(sel.soma_joinid.values)}
for ci,(i0,ids) in enumerate(chunks):
    if ci in done: continue
    if time.time()-t_start > 42:
        print("time budget, stopping at chunk", ci); break
    t1=time.time()
    tbl = X.read(coords=(ids.tolist(), gids)).tables().concat()
    d=tbl.column("soma_dim_0").to_numpy(); g=tbl.column("soma_dim_1").to_numpy(); v=tbl.column("soma_data").to_numpy()
    ri=np.array([pos[x] for x in d]); cidx=np.array([gcol[x] for x in g])
    M[ri,cidx]=v
    done.add(ci)
    print("chunk",ci,"n",len(ids),"nnz",len(v),round(time.time()-t1,1),"s")
np.savez_compressed(outp, M=M, done=np.array(sorted(done)))
print("saved; chunks done", len(done), "of", len(chunks), "elapsed", round(time.time()-t_start,1))
