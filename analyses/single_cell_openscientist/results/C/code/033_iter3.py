# iter3: Fetch per-cell library sizes (raw_sum) for the capped UC cells

import os, time
sp = __import__("subprocess")
BASE = "/agent/jobs/a451ba9b-b601-4233-bd55-bb0664f17748/provenance"
LOG=BASE+"/pb.log"
t=time.time()
try:
    with open(LOG,"w") as f: sp.run(["python",BASE+"/libsize.py",BASE+"/obs_uc_capped.parquet",BASE+"/uc_libsize.parquet"],
                                     stdout=f, stderr=sp.STDOUT, cwd=BASE, timeout=52); st="ok"
except Exception: st="TIMEOUT"
print(st, round(time.time()-t,1)); print(open(LOG).read()[-1500:])
