# iter1: Pull all primary human cells for the four diseases

import os, time
sp = __import__("subprocess")
BASE = "/agent/jobs/a451ba9b-b601-4233-bd55-bb0664f17748/provenance"
PRE = open(BASE+"/prelude.py").read()
script = PRE + '''
MOND = ["MONDO:0005101","MONDO:0005083","MONDO:0004979","MONDO:0009061"]
c = open_census()
t=time.time()
obs = cellxgene_census.get_obs(c, "homo_sapiens",
    value_filter="disease_ontology_term_id in %r and is_primary_data == True" % MOND,
    column_names=["soma_joinid","dataset_id","donor_id","disease_ontology_term_id","tissue_general","tissue","cell_type","cell_type_ontology_term_id","assay","suspension_type"])
print("read", time.time()-t, obs.shape)
obs.to_parquet(BASE+"/obs_disease.parquet")
print(obs.groupby(["disease_ontology_term_id","tissue_general"]).size().sort_values(ascending=False).head(25))
'''
open(BASE+"/w2.py","w").write(script)
t=time.time(); r = sp.run(["python", BASE+"/w2.py"], capture_output=True, text=True, cwd=BASE, timeout=55)
print(r.returncode, r.stdout[-4000:], r.stderr[-1500:], time.time()-t)
