# iter1: Enumerate disease ontology terms in Census for the four conditions

import os, time
sp = __import__("subprocess")
BASE = "/agent/jobs/a451ba9b-b601-4233-bd55-bb0664f17748/provenance"
PRE = open(BASE+"/prelude.py").read()
script = PRE + '''
c = open_census()
sc = c["census_info"]["summary_cell_counts"].read().concat().to_pandas()
d = sc[(sc.organism=="Homo sapiens") & (sc.category=="disease")]
d = d.groupby(["ontology_term_id","label"], as_index=False)[["unique_cell_count","total_cell_count"]].max()
d = d.sort_values("total_cell_count", ascending=False)
d.to_parquet(BASE+"/disease_counts.parquet")
pd.set_option("display.width",200)
import re
key = d[d.label.str.contains("asthma|psoriasis|colitis|fibrosis|Crohn|atopic|dermatitis", case=False, na=False)]
print(key.to_string())
'''
open(BASE+"/w3.py","w").write(script)
t=time.time(); r = sp.run(["python", BASE+"/w3.py"], capture_output=True, text=True, cwd=BASE, timeout=55)
print(r.returncode, r.stdout[-4000:], r.stderr[-1500:], time.time()-t)
