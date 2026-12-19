# iter2: Check the CF/healthy tracheal biopsy dataset including non-primary cells

import os, time
sp = __import__("subprocess")
BASE = "/agent/jobs/a451ba9b-b601-4233-bd55-bb0664f17748/provenance"
PRE = open(BASE+"/prelude.py").read()
script = PRE + '''
c = open_census()
t=time.time()
obs = cellxgene_census.get_obs(c,"homo_sapiens",
  value_filter="dataset_id == '1ab4ebbc-18d6-4838-89c2-cdc5b10accfb'",
  column_names=["soma_joinid","donor_id","disease","is_primary_data","cell_type","cell_type_ontology_term_id","assay","tissue","suspension_type","sex"])
print("read",time.time()-t, obs.shape)
obs.to_parquet(BASE+"/obs_cfbiopsy.parquet")
for c_ in ["cell_type","disease","assay","donor_id","tissue"]: obs[c_]=obs[c_].astype(str)
print(obs.groupby(["disease","is_primary_data"]).agg(n=("soma_joinid","size"), d=("donor_id","nunique")).to_string())
print()
print(pd.crosstab(obs.donor_id, obs.disease).to_string())
'''
open(BASE+"/w7.py","w").write(script)
t=time.time(); r = sp.run(["python", BASE+"/w7.py"], capture_output=True, text=True, cwd=BASE, timeout=55)
print(r.returncode, r.stdout[-4000:], r.stderr[-1200:], time.time()-t)
