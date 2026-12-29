# iter4: Check whether Census annotates eosinophils in intestinal tissue

import os, time
sp = __import__("subprocess")
BASE = "/agent/jobs/a451ba9b-b601-4233-bd55-bb0664f17748/provenance"
PRE = open(BASE+"/prelude.py").read()
W = PRE + '''
c = open_census()
for cl,name in [("CL:0000771","eosinophil")]:
    o = cellxgene_census.get_obs(c,"homo_sapiens",
        value_filter=f"cell_type_ontology_term_id == '{cl}' and is_primary_data == True",
        column_names=["soma_joinid","tissue_general","disease","dataset_id","donor_id"])
    print(name, o.shape)
    print(o.tissue_general.astype(str).value_counts().head(8).to_dict())
    gi = o[o.tissue_general.astype(str).isin(["large intestine","small intestine","intestine","digestive system"])]
    print("GI eosinophils:", len(gi), gi.disease.astype(str).value_counts().to_dict() if len(gi) else "")
sys.stdout.flush(); os._exit(0)
'''
open(BASE+"/eos.py","w").write(W)
LOG=BASE+"/pb.log"
try:
    with open(LOG,"w") as f: sp.run(["python",BASE+"/eos.py"], stdout=f, stderr=sp.STDOUT, cwd=BASE, timeout=52)
except Exception: pass
print(open(LOG).read()[-2000:])
