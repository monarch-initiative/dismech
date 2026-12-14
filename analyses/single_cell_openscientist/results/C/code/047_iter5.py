# iter5: Test whether a 9-gene read is faster for the CF dataset

import pandas as pd, os, time
sp = __import__("subprocess")
BASE = "/agent/jobs/a451ba9b-b601-4233-bd55-bb0664f17748/provenance"
var = pd.read_parquet(BASE+"/var_genes.parquet")
CF = ["SCNN1A","SCNN1B","SCNN1G","CFTR","FOXI1","SCGB1A1","MUC5AC","MUC5B","EPCAM"]
var[var.feature_name.isin(CF)].sort_values("soma_joinid").to_parquet(BASE+"/var_cf.parquet")
print(var[var.feature_name.isin(CF)].sort_values("soma_joinid").to_string())
# worker that takes a var file
W = open(BASE+"/pb2.py").read().replace('BASE+"/var_genes.parquet"','sys.argv[5]')
open(BASE+"/pb4.py","w").write(W)
# clear old cf progress
for f in ["cf_prog.json","cf_mat.npy"]:
    if os.path.exists(BASE+"/"+f): os.remove(BASE+"/"+f)
LOG=BASE+"/pb.log"
t=time.time()
try:
    with open(LOG,"w") as f: sp.run(["python",BASE+"/pb4.py","cf",BASE+"/obs_cf_capped.parquet","9000","30",BASE+"/var_cf.parquet"],
                                    stdout=f, stderr=sp.STDOUT, cwd=BASE, timeout=53); st="ok"
except Exception: st="TIMEOUT"
print(st, round(time.time()-t,1)); print(open(LOG).read()[-900:])
