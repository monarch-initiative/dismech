# iter3: Rebuild capped UC cell set and benchmark direct X read

import os, time
sp = __import__("subprocess")
BASE = "/agent/jobs/a451ba9b-b601-4233-bd55-bb0664f17748/provenance"
PRE = open(BASE+"/prelude.py").read()
W = PRE + '''
import numpy as np, json
TAG=sys.argv[1]; OBSF=sys.argv[2]; CHUNK=int(sys.argv[3]); TLIM=float(sys.argv[4])
t0=time.time()
obs = pd.read_parquet(OBSF)
ids = np.sort(obs["soma_joinid"].to_numpy().astype(np.int64))
var = pd.read_parquet(BASE+"/var_genes.parquet").sort_values("soma_joinid")
vids = var["soma_joinid"].to_numpy().astype(np.int64)
prog_f=BASE+f"/{TAG}_prog.json"; mat_f=BASE+f"/{TAG}_mat.npy"
done = json.load(open(prog_f))["done"] if os.path.exists(prog_f) else 0
M = np.load(mat_f) if os.path.exists(mat_f) else np.zeros((len(ids),len(vids)),dtype=np.float32)
c=open_census(); X = c["census_data"]["homo_sapiens"].ms["RNA"].X["raw"]
print("open", round(time.time()-t0,1), flush=True)
while done < len(ids) and time.time()-t0 < TLIM:
    sl = ids[done:done+CHUNK]; ts=time.time()
    for tb in X.read(coords=(sl, vids)).tables():
        d=tb.column("soma_dim_0").to_numpy(); g=tb.column("soma_dim_1").to_numpy(); v=tb.column("soma_data").to_numpy()
        np.add.at(M, (np.searchsorted(ids,d), np.searchsorted(vids,g)), v.astype(np.float32))
    done += len(sl)
    print("chunk", done, "/", len(ids), f"{time.time()-ts:.1f}s", flush=True)
    np.save(mat_f,M); json.dump({"done":int(done),"n":int(len(ids))},open(prog_f,"w"))
np.save(mat_f,M); json.dump({"done":int(done),"n":int(len(ids))},open(prog_f,"w"))
np.save(BASE+f"/{TAG}_ids.npy", ids)
print("STATE", done, "/", len(ids), f"{time.time()-t0:.1f}s")
'''
open(BASE+"/pb2.py","w").write(W)
# rebuild capped obs properly
import pandas as pd, numpy as np
uc = pd.read_parquet(BASE+"/obs_uc_colon.parquet")
for c in ["cell_type_ontology_term_id","disease","assay","donor_id","tissue"]: uc[c]=uc[c].astype(str)
rng = np.random.default_rng(0)
idx = uc.groupby(["donor_id","cell_type_ontology_term_id"]).indices
keep=[]
for k,v in idx.items():
    keep.extend(v if len(v)<=300 else rng.choice(v,300,replace=False))
sub = uc.iloc[np.sort(np.array(keep))].sort_values("soma_joinid")
sub.to_parquet(BASE+"/obs_uc_capped.parquet")
print("capped", len(sub), sub.groupby("disease").size().to_dict())
t=time.time()
r = sp.run(["python", BASE+"/pb2.py","ucc", BASE+"/obs_uc_capped.parquet","20000","16"], capture_output=True,text=True,cwd=BASE,timeout=56)
print(r.returncode, r.stdout[-2000:], r.stderr[-1200:], time.time()-t)
