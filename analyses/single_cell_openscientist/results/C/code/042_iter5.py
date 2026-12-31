# iter5: CF count accumulation with 9k chunks

import os, time
sp = __import__("subprocess")
BASE = "/agent/jobs/a451ba9b-b601-4233-bd55-bb0664f17748/provenance"
LOG=BASE+"/pb.log"
t=time.time()
try:
    with open(LOG,"w") as f: sp.run(["python",BASE+"/pb2.py","cf",BASE+"/obs_cf_capped.parquet","9000","20"],
                                    stdout=f, stderr=sp.STDOUT, cwd=BASE, timeout=52); st="ok"
except Exception: st="TIMEOUT"
print(st, round(time.time()-t,1)); print(open(LOG).read()[-900:])
