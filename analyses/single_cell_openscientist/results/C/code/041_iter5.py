# iter5: Build capped CF carina cell set and start count accumulation

import pandas as pd, numpy as np, os, time
sp = __import__("subprocess")
BASE = "/agent/jobs/a451ba9b-b601-4233-bd55-bb0664f17748/provenance"
car = pd.read_parquet(BASE+"/obs_cf_carina.parquet")
for c in ["cell_type","cell_type_ontology_term_id","disease","assay","donor_id","tissue"]: car[c]=car[c].astype(str)
rng = np.random.default_rng(0)
idx = car.groupby(["donor_id","cell_type_ontology_term_id"]).indices
keep=[]
for k,v in idx.items():
    keep.extend(v if len(v)<=300 else rng.choice(v,300,replace=False))
sub = car.iloc[np.sort(np.array(keep))].sort_values("soma_joinid")
sub.to_parquet(BASE+"/obs_cf_capped.parquet")
print("capped", len(sub), "of", len(car), sub.groupby("disease").size().to_dict())
print(sub.groupby(["disease","donor_id"]).size().to_dict())
LOG=BASE+"/pb.log"
t=time.time()
try:
    with open(LOG,"w") as f: sp.run(["python",BASE+"/pb2.py","cf",BASE+"/obs_cf_capped.parquet","17000","14"],
                                    stdout=f, stderr=sp.STDOUT, cwd=BASE, timeout=50); st="ok"
except Exception: st="TIMEOUT"
print(st, round(time.time()-t,1)); print(open(LOG).read()[-900:])
