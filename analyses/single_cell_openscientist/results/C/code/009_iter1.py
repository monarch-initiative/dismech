# iter1: Inspect summary_cell_counts schema

import os, time
sp = __import__("subprocess")
BASE = "/agent/jobs/a451ba9b-b601-4233-bd55-bb0664f17748/provenance"
PRE = open(BASE+"/prelude.py").read()
script = PRE + '''
c = open_census()
sc = c["census_info"]["summary_cell_counts"].read().concat().to_pandas()
print(sc.columns.tolist())
print(sc.head(3).to_string())
print(sc["category"].unique() if "category" in sc else "nocat")
for col in sc.columns:
    if sc[col].dtype==object:
        print(col, sc[col].nunique())
'''
open(BASE+"/w4.py","w").write(script)
t=time.time(); r = sp.run(["python", BASE+"/w4.py"], capture_output=True, text=True, cwd=BASE, timeout=55)
print(r.returncode, r.stdout[-4000:], r.stderr[-1500:], time.time()-t)
