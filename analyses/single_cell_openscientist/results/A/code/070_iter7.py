# iter7: Read mouse 10x trachea/lung dataset 48b37086 for the ionocyte panel

import os, time
t0=time.time()
os.environ["TMPDIR"]="/agent/jobs/ee66acd2-caef-43bf-91c6-fcf8ac164fd6/provenance/tmp"
__import__("sys").path.insert(0,"/agent/jobs/ee66acd2-caef-43bf-91c6-fcf8ac164fd6/provenance/pylibs")
import pandas as pd, numpy as np
tiledbsoma=__import__("tiledbsoma"); cxg=__import__("cellxgene_census")
P="/agent/jobs/ee66acd2-caef-43bf-91c6-fcf8ac164fd6/provenance/"
o=pd.read_parquet(P+"mouse_airway_epi_obs.parquet").sort_values("soma_joinid").reset_index(drop=True)
sub=o[o.dataset_id=='48b37086-25f7-4ecd-be66-f5bb378e3aea']
print("cells", len(sub))
genes=['Cftr','Foxi1','Ascl3','Atp6v1b1','Atp6v0d2','Atp6v1c2','Scnn1a','Scnn1b','Scnn1g','Atp12a',
       'Slc12a2','Kcnq1','Kcnn4','Ano1','Slc26a4','Slc26a9','Atp1a1','Bsnd','Clcnkb','Car2','Slc4a2','Scgb1a1','Foxj1','Krt5']
ctx = tiledbsoma.SOMATileDBContext(tiledb_config={"soma.init_buffer_bytes":16*1024**2,"sm.compute_concurrency_level":1,"sm.io_concurrency_level":1,"vfs.s3.no_sign_request":"true"})
census = cxg.open_soma(census_version="stable", context=ctx)
print("open", round(time.time()-t0,1))
ad = cxg.get_anndata(census, "Mus musculus", measurement_name="RNA", X_name="raw",
                     obs_coords=sub.soma_joinid.values.tolist(),
                     var_value_filter=f"feature_name in {genes}",
                     column_names={"obs":["soma_joinid","cell_type","dataset_id","donor_id","assay","tissue","raw_sum"],
                                   "var":["soma_joinid","feature_name"]})
print("got", ad.shape, round(time.time()-t0,1))
M=np.asarray(ad.X.todense()).astype(np.float32)
np.savez_compressed(P+"mouse_X_48b37086.npz", M=M, cells=ad.obs.soma_joinid.values, genes=np.array(ad.var.feature_name.astype(str)))
ad.obs.to_parquet(P+"mouse_obs_48b37086.parquet")
print("saved", round(time.time()-t0,1))
