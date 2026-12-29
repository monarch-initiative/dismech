# iter1: Install cellxgene-census into job-local pylibs

import os, subprocess, time
print("cwd:", os.getcwd())
print(os.listdir("."))
t0=time.time()
env = dict(os.environ)
env["TMPDIR"] = os.path.abspath("./tmp"); os.makedirs("./tmp", exist_ok=True)
env["PIP_CACHE_DIR"] = os.path.abspath("./pipcache")
cmd = ("pip install -q --no-input --no-deps --disable-pip-version-check --target ./pylibs "
       "cellxgene-census tiledbsoma somacore s3fs fsspec aiobotocore aioitertools botocore "
       "jmespath more-itertools pyarrow-hotfix shapely")
r = subprocess.run(cmd, shell=True, env=env, capture_output=True, text=True)
print("rc1", r.returncode, r.stdout[-2000:], r.stderr[-2000:])
cmd2 = ("pip install -q --no-input --no-deps --disable-pip-version-check --upgrade --target ./pylibs somacore==1.0.29")
r2 = subprocess.run(cmd2, shell=True, env=env, capture_output=True, text=True)
print("rc2", r2.returncode, r2.stderr[-1000:])
print("elapsed", time.time()-t0)
print(os.path.abspath("./pylibs"))
