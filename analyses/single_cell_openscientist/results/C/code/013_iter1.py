# iter1: Get dataset titles and all primary cells (disease + normal) in the three candidate datasets

import os, time
sp = __import__("subprocess")
BASE = "/agent/jobs/a451ba9b-b601-4233-bd55-bb0664f17748/provenance"
PRE = open(BASE+"/prelude.py").read()
script = PRE + '''
DS = ["19053a82-9c89-4fb8-bd19-d7b1800b0b7b","1ab4ebbc-18d6-4838-89c2-cdc5b10accfb","9f222629-9e39-47d0-b83f-e08d610c7479"]
c = open_census()
dt = c["census_info"]["datasets"].read().concat().to_pandas()
dt.to_parquet(BASE+"/datasets.parquet")
print(dt[dt.dataset_id.isin(DS)][["dataset_id","collection_name","dataset_title","dataset_total_cell_count"]].to_string())
t=time.time()
obs = cellxgene_census.get_obs(c,"homo_sapiens",
  value_filter="dataset_id in %r and is_primary_data == True" % DS,
  column_names=["soma_joinid","dataset_id","donor_id","disease","disease_ontology_term_id","tissue","tissue_general","cell_type","cell_type_ontology_term_id","assay","suspension_type","sex","development_stage"])
print("read",time.time()-t, obs.shape)
obs.to_parquet(BASE+"/obs_ds.parquet")
print(obs.groupby(["dataset_id","disease"]).agg(n=("soma_joinid","size"), d=("donor_id","nunique")).to_string())
'''
open(BASE+"/w6.py","w").write(script)
t=time.time(); r = sp.run(["python", BASE+"/w6.py"], capture_output=True, text=True, cwd=BASE, timeout=55)
print(r.returncode, r.stdout[-5000:], r.stderr[-1500:], time.time()-t)
