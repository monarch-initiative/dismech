# iter3: Read panel X per dataset shard with a time guard, resumable across calls

import os, time
_sys = __import__("sys"); _sys.path.insert(0, "/agent/jobs/ee66acd2-caef-43bf-91c6-fcf8ac164fd6/provenance/pylibs")
cxg = __import__("cellxgene_census"); soma = __import__("tiledbsoma")
import pandas as pd, numpy as np
t0=time.time()
sh = pd.read_parquet("shards.parquet")
var = pd.read_parquet("panel_var_human.parquet").sort_values("soma_joinid").reset_index(drop=True)
vids=var.soma_joinid.to_numpy(); gnames=var.feature_name.tolist()
PRIORITY = ['9f222629-9e39-47d0-b83f-e08d610c7479','edc8d3fe-153c-4e3d-8be0-2108d30f8d70',
 'e3cc5b85-62ec-4add-bee3-73c8fd11e59d','8fcf0ccc-67b2-43a3-90be-075f85169bef',
 'b61a921b-7fa3-4b42-b455-aaaf32447920','53d208b0-2cfd-4366-9866-c3c6114081bc',
 '8c42cfd0-0b0a-46d5-910c-fc833d83c45e','eb499fd8-7000-419f-8854-926b9b61b11f',
 '492d9f77-c4c8-485d-92d7-7686fe6c8482','2f7230e7-4706-4924-b571-473fc1e52c30',
 'f156606a-dd9a-49fd-bc40-0e069b6cf07c','7d98cc44-b090-4dc8-804f-2750c84fe9d7',
 'ce009dc1-ac57-4386-b72f-5c575701c253','51f476f7-b24d-42f3-8871-7dab3fa35e96',
 'a65bcc2d-4243-44c1-a262-ab7dcddfcf86','e5f5d954-cf0e-4bd8-9346-8d1ddf15a08b']
todo=[d for d in PRIORITY if not os.path.exists(f"pX_{d[:8]}.npy")]
print("todo:",len(todo))
if todo:
    ctx = soma.SOMATileDBContext(tiledb_config={"soma.init_buffer_bytes":64*1024**2,
      "sm.compute_concurrency_level":2,"sm.io_concurrency_level":4,"vfs.s3.no_sign_request":"true"})
    census = cxg.open_soma(census_version="2025-11-08", context=ctx)
    X = census["census_data"]["homo_sapiens"].ms["RNA"].X["raw"]
    print("open",round(time.time()-t0,1))
    for ds in todo:
        if time.time()-t0 > 24:
            print("time guard, stopping before", ds[:8]); break
        sub = np.sort(sh.loc[sh.dataset_id==ds,"soma_joinid"].to_numpy())
        t1=time.time()
        tb = X.read(coords=(sub, vids)).tables().concat()
        d0=tb.column("soma_dim_0").to_numpy(); d1=tb.column("soma_dim_1").to_numpy(); dv=tb.column("soma_data").to_numpy()
        M=np.zeros((len(sub),len(vids)),dtype=np.float32)
        M[np.searchsorted(sub,d0), np.searchsorted(vids,d1)]=dv
        np.save(f"pX_{ds[:8]}.npy",M); np.save(f"pO_{ds[:8]}.npy",sub)
        print(ds[:8], len(sub),"cells", round(time.time()-t1,1),"s CFTRsum",float(M[:,gnames.index('CFTR')].sum()), "| tot",round(time.time()-t0,1))
print("done", round(time.time()-t0,1))
