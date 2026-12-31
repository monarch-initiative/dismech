# iter5: Slice-based read of the CF biopsy dataset block

import os, time
sp = __import__("subprocess")
BASE = "/agent/jobs/a451ba9b-b601-4233-bd55-bb0664f17748/provenance"
PRE = open(BASE+"/prelude.py").read()
W = PRE + '''
import numpy as np, json
TAG=sys.argv[1]; LO=int(sys.argv[2]); HI=int(sys.argv[3]); STEP=int(sys.argv[4]); TLIM=float(sys.argv[5])
t0=time.time()
var = pd.read_parquet(BASE+"/var_genes.parquet").sort_values("soma_joinid")
vids = var["soma_joinid"].to_numpy().astype(np.int64)
N = HI-LO+1
prog_f=BASE+f"/{TAG}_prog.json"; mat_f=BASE+f"/{TAG}_mat.npy"
done = json.load(open(prog_f))["done"] if os.path.exists(prog_f) else LO
M = np.load(mat_f) if os.path.exists(mat_f) else np.zeros((N,len(vids)),dtype=np.float32)
c=open_census(); X=c["census_data"]["homo_sapiens"].ms["RNA"].X["raw"]
print("open", round(time.time()-t0,1), flush=True)
while done <= HI and time.time()-t0 < TLIM:
    hi = min(done+STEP-1, HI); ts=time.time()
    for tb in X.read(coords=(slice(done,hi), vids)).tables():
        d=tb.column("soma_dim_0").to_numpy(); g=tb.column("soma_dim_1").to_numpy(); v=tb.column("soma_data").to_numpy()
        np.add.at(M, (d-LO, np.searchsorted(vids,g)), v.astype(np.float32))
    done = hi+1
    print("to", done, f"{time.time()-ts:.1f}s", flush=True)
    np.save(mat_f,M); json.dump({"done":int(done),"hi":HI,"lo":LO},open(prog_f,"w"))
np.save(mat_f,M); json.dump({"done":int(done),"hi":HI,"lo":LO},open(prog_f,"w"))
print("STATE", done, HI, f"{time.time()-t0:.1f}s")
sys.stdout.flush(); os._exit(0)
'''
open(BASE+"/pb3.py","w").write(W)
LOG=BASE+"/pb.log"
t=time.time()
try:
    with open(LOG,"w") as f: sp.run(["python",BASE+"/pb3.py","cfs","25959307","26055785","30000","25"],
                                    stdout=f, stderr=sp.STDOUT, cwd=BASE, timeout=52); st="ok"
except Exception: st="TIMEOUT"
print(st, round(time.time()-t,1)); print(open(LOG).read()[-900:])
