# iter1: List disease terms relevant to UC, psoriasis, asthma, CF

import os, time
sp = __import__("subprocess")
BASE = "/agent/jobs/a451ba9b-b601-4233-bd55-bb0664f17748/provenance"
PRE = open(BASE+"/prelude.py").read()
script = PRE + '''
c = open_census()
sc = c["census_info"]["summary_cell_counts"].read().concat().to_pandas()
d = sc[(sc.organism=="homo_sapiens") & (sc.category=="disease")].copy()
d = d.sort_values("total_cell_count", ascending=False)
d.to_parquet(BASE+"/disease_counts.parquet")
key = d[d.label.astype(str).str.contains("asthma|psoriasis|colitis|fibros|Crohn|atopic|dermatitis|bowel", case=False, na=False)]
print(key[["label","ontology_term_id","total_cell_count","unique_cell_count"]].to_string())
print("n disease terms", len(d))
'''
open(BASE+"/w5.py","w").write(script)
t=time.time(); r = sp.run(["python", BASE+"/w5.py"], capture_output=True, text=True, cwd=BASE, timeout=55)
print(r.returncode, r.stdout[-5000:], r.stderr[-1500:], time.time()-t)
