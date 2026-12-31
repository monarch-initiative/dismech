# iter3: Benchmark direct X read on capped UC cells with logging to disk

import os, time
sp = __import__("subprocess")
BASE = "/agent/jobs/a451ba9b-b601-4233-bd55-bb0664f17748/provenance"
LOG = BASE+"/pb.log"
def run(args, tl=50):
    t=time.time()
    try:
        with open(LOG,"w") as f:
            sp.run(args, stdout=f, stderr=sp.STDOUT, cwd=BASE, timeout=tl)
        st="ok"
    except Exception as e:
        st="TIMEOUT"
    print(st, round(time.time()-t,1)); print(open(LOG).read()[-2500:])
run(["python", BASE+"/pb2.py","ucc", BASE+"/obs_uc_capped.parquet","15000","14"])
