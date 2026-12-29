# iter5: CF slice read, 8k rows per chunk

import os, time
sp = __import__("subprocess")
BASE = "/agent/jobs/a451ba9b-b601-4233-bd55-bb0664f17748/provenance"
LOG=BASE+"/pb.log"
t=time.time()
try:
    with open(LOG,"w") as f: sp.run(["python",BASE+"/pb3.py","cfs","25959307","26055785","8000","30"],
                                    stdout=f, stderr=sp.STDOUT, cwd=BASE, timeout=53); st="ok"
except Exception: st="TIMEOUT"
print(st, round(time.time()-t,1)); print(open(LOG).read()[-900:])
