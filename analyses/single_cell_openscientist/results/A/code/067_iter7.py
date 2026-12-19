# iter7: Pull mouse airway epithelial cells and resolve mouse gene joinids

import os, time
t0=time.time()
os.environ["TMPDIR"]="/agent/jobs/ee66acd2-caef-43bf-91c6-fcf8ac164fd6/provenance/tmp"
__import__("sys").path.insert(0,"/agent/jobs/ee66acd2-caef-43bf-91c6-fcf8ac164fd6/provenance/pylibs")
import pandas as pd, numpy as np
tiledbsoma=__import__("tiledbsoma"); cxg=__import__("cellxgene_census")
P="/agent/jobs/ee66acd2-caef-43bf-91c6-fcf8ac164fd6/provenance/"
CL=['CL:0000158','CL:0000064','CL:0002329','CL:0002633','CL:0002145','CL:0002370','CL:0000151',
    'CL:0002075','CL:4033044','CL:0002632','CL:1000271','CL:1000272','CL:0000160','CL:0005006',
    'CL:0017000','CL:0005012','CL:0019001','CL:0019003','CL:1000312','CL:0002480','CL:0000313','CL:0000319']
ctx = tiledbsoma.SOMATileDBContext(tiledb_config={"soma.init_buffer_bytes":32*1024**2,"sm.compute_concurrency_level":2,"sm.io_concurrency_level":2,"vfs.s3.no_sign_request":"true"})
census = cxg.open_soma(census_version="stable", context=ctx)
mm = census["census_data"]["mus_musculus"]
print("open", round(time.time()-t0,1))
cols=["soma_joinid","dataset_id","donor_id","assay","tissue","tissue_general","cell_type","cell_type_ontology_term_id","raw_sum","nnz","disease"]
obs = mm.obs.read(value_filter=f"cell_type_ontology_term_id in {CL} and is_primary_data == True", column_names=cols).concat().to_pandas()
print("mouse airway epi cells:", len(obs), round(time.time()-t0,1))
for c in ['dataset_id','tissue','tissue_general','assay','cell_type','cell_type_ontology_term_id','donor_id','disease']: obs[c]=obs[c].astype(str)
obs=obs[obs.tissue_general.isin(['lung','respiratory system','trachea'])]
print("after tissue filter:", len(obs))
print(obs.groupby(['dataset_id','tissue','assay']).agg(n=('soma_joinid','size'),donors=('donor_id','nunique')).to_string())
print("\ncell types:\n", obs.cell_type.value_counts().to_string())
obs.to_parquet(P+"mouse_airway_epi_obs.parquet")

genes=['Cftr','Foxi1','Ascl3','Atp6v1b1','Atp6v0d2','Atp6v1c2','Scnn1a','Scnn1b','Scnn1g','Atp12a',
       'Slc12a2','Kcnq1','Kcnn4','Ano1','Slc26a4','Slc26a9','Atp1a1','Bsnd','Clcnkb','Car2','Slc4a2','Scgb1a1','Foxj1','Krt5']
var = mm.ms["RNA"].var.read(value_filter=f"feature_name in {genes}").concat().to_pandas()
print("\ngenes found:", len(var)); print(var[['soma_joinid','feature_name']].to_string(index=False))
var.to_parquet(P+"mouse_panel_var.parquet")
