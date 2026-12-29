# iter3: Finish UC capped count accumulation

import os, time
sp = __import__("subprocess")
BASE = "/agent/jobs/a451ba9b-b601-4233-bd55-bb0664f17748/provenance"
PRE = open(BASE+"/prelude.py").read()
W = PRE + '''
import numpy as np
ids = np.sort(pd.read_parquet(sys.argv[1])["soma_joinid"].to_numpy().astype(np.int64))
c=open_census(); h=c["census_data"]["homo_sapiens"]
t=time.time()
df = h.obs.read(coords=(ids,), column_names=["soma_joinid","raw_sum","nnz","n_measured_vars"]).concat().to_pandas()
print("obs read", round(time.time()-t,1), df.shape)
df.to_parquet(sys.argv[2])
print(df.head().to_string())
sys.stdout.flush(); os._exit(0)
'''
open(BASE+"/libsize.py","w").write(W)
LOG=BASE+"/pb.log"
def run(args, tl=52):
    t=time.time()
    try:
        with open(LOG,"w") as f: sp.run(args, stdout=f, stderr=sp.STDOUT, cwd=BASE, timeout=tl); st="ok"
    except Exception: st="TIMEOUT"
    print(st, round(time.time()-t,1)); print(open(LOG).read()[-1500:])
run(["python", BASE+"/pb2.py","ucc", BASE+"/obs_uc_capped.parquet","19000","14"])
