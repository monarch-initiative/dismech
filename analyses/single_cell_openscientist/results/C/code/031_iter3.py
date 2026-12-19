# iter3: Continue UC capped pseudobulk accumulation, chunk 2

import os, time
sp = __import__("subprocess")
BASE = "/agent/jobs/a451ba9b-b601-4233-bd55-bb0664f17748/provenance"
w = open(BASE+"/pb2.py").read()
if "os._exit" not in w:
    w += '\nsys.stdout.flush()\nos._exit(0)\n'
    open(BASE+"/pb2.py","w").write(w)
LOG = BASE+"/pb.log"
def run(args, tl=52):
    t=time.time()
    try:
        with open(LOG,"w") as f: sp.run(args, stdout=f, stderr=sp.STDOUT, cwd=BASE, timeout=tl); st="ok"
    except Exception: st="TIMEOUT"
    print(st, round(time.time()-t,1)); print(open(LOG).read()[-1500:])
run(["python", BASE+"/pb2.py","ucc", BASE+"/obs_uc_capped.parquet","19000","14"])
