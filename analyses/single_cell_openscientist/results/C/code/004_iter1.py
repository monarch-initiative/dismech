# iter1: Install cellxgene-census into local pylibs

import os, time
sp = __import__("subprocess")
BASE = "/agent/jobs/a451ba9b-b601-4233-bd55-bb0664f17748/provenance"
os.environ["TMPDIR"] = BASE + "/tmp"; os.makedirs(os.environ["TMPDIR"], exist_ok=True)
os.environ["PIP_CACHE_DIR"] = BASE + "/pipcache"
t=time.time()
cmd = ["python","-m","pip","install","-q","--no-input","--no-deps","--disable-pip-version-check","--target",BASE+"/pylibs",
       "cellxgene-census","tiledbsoma","somacore","s3fs","fsspec","aiobotocore","aioitertools","botocore","jmespath","more-itertools","pyarrow-hotfix","shapely"]
r = sp.run(cmd, capture_output=True, text=True, cwd=BASE)
print(r.returncode, r.stdout[-2000:], r.stderr[-3000:], time.time()-t)
