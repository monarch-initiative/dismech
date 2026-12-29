# iter7: Read two more mouse airway datasets for the ionocyte panel

import os, time
t0=time.time()
os.environ["TMPDIR"]="/agent/jobs/ee66acd2-caef-43bf-91c6-fcf8ac164fd6/provenance/tmp"
__import__("sys").path.insert(0,"/agent/jobs/ee66acd2-caef-43bf-91c6-fcf8ac164fd6/provenance/pylibs")
import pandas as pd, numpy as np
tiledbsoma=__import__("tiledbsoma"); cxg=__import__("cellxgene_census")
P="/agent/jobs/ee66acd2-caef-43bf-91c6-fcf8ac164fd6/provenance/"
o=pd.read_parquet(P+"mouse_airway_epi_obs.parquet").sort_values("soma_joinid").reset_index(drop=True)
genes=['Cftr','Foxi1','Ascl3','Atp6v1b1','Atp6v0d2','Atp6v1c2','Scnn1a','Scnn1b','Scnn1g','Atp12a',
       'Slc12a2','Kcnq1','Kcnn4','Ano1','Slc26a4','Slc26a9','Atp1a1','Bsnd','Clcnkb','Car2','Slc4a2','Scgb1a1','Foxj1','Krt5']
ctx = tiledbsoma.SOMATileDBContext(tiledb_config={"soma.init_buffer_bytes":16*1024**2,"sm.compute_concurrency_level":1,"sm.io_concurrency_level":1,"vfs.s3.no_sign_request":"true"})
census = cxg.open_soma(census_version="stable", context=ctx)
for dsid,tag in [('98e5ea9f-16d6-47ec-a529-686e76515e39','98e5ea9f'),('047d57f2-4d14-45de-aa98-336c6f583750','047d57f2')]:
    if os.path.exists(P+f"mouse_X_{tag}.npz"): print("skip",tag); continue
    if time.time()-t0>32: print("time, stop before",tag); break
    sub=o[o.dataset_id==dsid]
    ad = cxg.get_anndata(census, "Mus musculus", measurement_name="RNA", X_name="raw",
                         obs_coords=sub.soma_joinid.values.tolist(),
                         var_value_filter=f"feature_name in {genes}",
                         column_names={"obs":["soma_joinid","cell_type","dataset_id","donor_id","assay","tissue","raw_sum"],
                                       "var":["soma_joinid","feature_name"]})
    M=np.asarray(ad.X.todense()).astype(np.float32)
    np.savez_compressed(P+f"mouse_X_{tag}.npz", M=M, cells=ad.obs.soma_joinid.values, genes=np.array(ad.var.feature_name.astype(str)))
    ad.obs.to_parquet(P+f"mouse_obs_{tag}.parquet")
    print(tag, ad.shape, round(time.time()-t0,1))
print("done", round(time.time()-t0,1))
