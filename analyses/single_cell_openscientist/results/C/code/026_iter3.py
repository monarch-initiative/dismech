# iter3: Read raw counts for 37 genes across UC colon cells, accumulating to disk

import os, time
sp = __import__("subprocess")
BASE = "/agent/jobs/a451ba9b-b601-4233-bd55-bb0664f17748/provenance"
PRE = open(BASE+"/prelude.py").read()

WORKER = PRE + '''
import numpy as np, json
TAG = sys.argv[1]; OBSF = sys.argv[2]; CHUNK = int(sys.argv[3]); TLIM = float(sys.argv[4])
t0=time.time()
obs = pd.read_parquet(OBSF)
ids = np.sort(obs["soma_joinid"].to_numpy().astype(np.int64))
var = pd.read_parquet(BASE+"/var_genes.parquet").sort_values("soma_joinid")
vids = var["soma_joinid"].to_numpy().astype(np.int64)
vpos = {v:i for i,v in enumerate(vids)}
prog_f = BASE+f"/{TAG}_prog.json"
mat_f  = BASE+f"/{TAG}_mat.npy"
done = json.load(open(prog_f))["done"] if os.path.exists(prog_f) else 0
M = np.load(mat_f) if os.path.exists(mat_f) else np.zeros((len(ids), len(vids)), dtype=np.float32)
pos = {c:i for i,c in enumerate(ids)}
c = open_census(); h = c["census_data"]["homo_sapiens"]
import tiledbsoma as soma
while done < len(ids) and time.time()-t0 < TLIM:
    sl = ids[done:done+CHUNK]
    ts=time.time()
    with h.axis_query(measurement_name="RNA",
            obs_query=soma.AxisQuery(coords=(sl,)),
            var_query=soma.AxisQuery(coords=(vids,))) as q:
        for tb in q.X("raw").tables():
            d = tb.column("soma_dim_0").to_numpy(); g = tb.column("soma_dim_1").to_numpy(); v = tb.column("soma_data").to_numpy()
            ri = np.array([pos[x] for x in d]); ci = np.array([vpos[x] for x in g])
            np.add.at(M, (ri, ci), v.astype(np.float32))
    done += len(sl)
    print("chunk", done, "/", len(ids), f"{time.time()-ts:.1f}s", flush=True)
    np.save(mat_f, M); json.dump({"done":int(done),"n":int(len(ids))}, open(prog_f,"w"))
np.save(mat_f, M); json.dump({"done":int(done),"n":int(len(ids))}, open(prog_f,"w"))
np.save(BASE+f"/{TAG}_ids.npy", ids)
print("DONE", done, "/", len(ids), f"{time.time()-t0:.1f}s")
'''
open(BASE+"/pbworker.py","w").write(WORKER)
t=time.time()
r = sp.run(["python", BASE+"/pbworker.py", "uc", BASE+"/obs_uc_colon.parquet", "20000", "33"],
           capture_output=True, text=True, cwd=BASE, timeout=56)
print(r.returncode, r.stdout[-2500:], r.stderr[-2000:], time.time()-t)
