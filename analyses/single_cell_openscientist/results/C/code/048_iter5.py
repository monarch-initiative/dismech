# iter5: Finish CF count read and fetch library sizes

import os, time
sp = __import__("subprocess")
BASE = "/agent/jobs/a451ba9b-b601-4233-bd55-bb0664f17748/provenance"
LOG=BASE+"/pb.log"
def run(args, tl=52):
    t=time.time()
    try:
        with open(LOG,"w") as f: sp.run(args, stdout=f, stderr=sp.STDOUT, cwd=BASE, timeout=tl); st="ok"
    except Exception: st="TIMEOUT"
    print(st, round(time.time()-t,1)); print(open(LOG).read()[-700:])
run(["python",BASE+"/pb4.py","cf",BASE+"/obs_cf_capped.parquet","9000","20",BASE+"/var_cf.parquet"])
run(["python",BASE+"/libsize.py",BASE+"/obs_cf_capped.parquet",BASE+"/cf_libsize.parquet"])
