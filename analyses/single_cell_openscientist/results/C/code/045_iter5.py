# iter5: Measure per-chunk read time with an 8k-row slice

import os, time
sp = __import__("subprocess")
BASE = "/agent/jobs/a451ba9b-b601-4233-bd55-bb0664f17748/provenance"
LOG=BASE+"/pb.log"
t=time.time()
try:
    with open(LOG,"w") as f: sp.run(["python",BASE+"/pb3.py","cfs","25959307","26055785","8000","1"],
                                    stdout=f, stderr=sp.STDOUT, cwd=BASE, timeout=52); st="ok"
except Exception: st="TIMEOUT"
print(st, round(time.time()-t,1)); print(open(LOG).read()[-900:])
