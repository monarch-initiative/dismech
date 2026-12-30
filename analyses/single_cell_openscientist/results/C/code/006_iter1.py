# iter1: Verify Census opens via subprocess worker

import os, time, json
sp = __import__("subprocess")
BASE = "/agent/jobs/a451ba9b-b601-4233-bd55-bb0664f17748/provenance"
os.environ["TMPDIR"] = BASE + "/tmp"; os.environ["PIP_CACHE_DIR"] = BASE + "/pipcache"
r = sp.run(["python","-m","pip","install","-q","--no-input","--no-deps","--disable-pip-version-check","--upgrade","--target",BASE+"/pylibs","somacore==1.0.29"],
           capture_output=True, text=True, cwd=BASE)
print("pip rc", r.returncode, r.stderr[-500:])

# common prelude for worker scripts
PRE = '''
import sys, os, time, json
BASE = "%s"
sys.path.insert(0, BASE+"/pylibs")
os.environ["TMPDIR"] = BASE+"/tmp"
import tiledbsoma, cellxgene_census
import pandas as pd, numpy as np
CTX = tiledbsoma.SOMATileDBContext(tiledb_config={"soma.init_buffer_bytes": 64*1024**2,
    "sm.compute_concurrency_level": 2, "sm.io_concurrency_level": 2, "vfs.s3.no_sign_request": "true"})
def open_census():
    return cellxgene_census.open_soma(census_version="stable", context=CTX)
''' % BASE
open(BASE+"/prelude.py","w").write(PRE)

script = PRE + '''
t=time.time()
c = open_census()
print("opened", time.time()-t, cellxgene_census.get_census_version_description("stable")["release_build"])
h = c["census_data"]["homo_sapiens"]
print(h.obs.schema.names)
'''
open(BASE+"/w1.py","w").write(script)
t=time.time()
r = sp.run(["python", BASE+"/w1.py"], capture_output=True, text=True, cwd=BASE, timeout=50)
print(r.returncode, r.stdout[-3000:], r.stderr[-2000:], time.time()-t)
