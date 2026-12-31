# iter1: Install cellxgene-census into job-local pylibs

import os, time
print("cwd:", os.getcwd())
print(os.listdir("."))
sp = __import__("subprocess")
t0=time.time()
env = dict(os.environ)
os.makedirs("./tmp", exist_ok=True); os.makedirs("./pipcache", exist_ok=True)
env["TMPDIR"] = os.path.abspath("./tmp")
env["PIP_CACHE_DIR"] = os.path.abspath("./pipcache")
cmd = ("pip install -q --no-input --no-deps --disable-pip-version-check --target ./pylibs "
       "cellxgene-census tiledbsoma somacore s3fs fsspec aiobotocore aioitertools botocore "
       "jmespath more-itertools pyarrow-hotfix shapely")
r = sp.run(cmd, shell=True, env=env, capture_output=True, text=True)
print("rc1", r.returncode, r.stdout[-1500:], r.stderr[-1500:])
r2 = sp.run("pip install -q --no-input --no-deps --disable-pip-version-check --upgrade --target ./pylibs somacore==1.0.29",
            shell=True, env=env, capture_output=True, text=True)
print("rc2", r2.returncode, r2.stderr[-800:])
print("elapsed", time.time()-t0)
print("PYLIBS:", os.path.abspath("./pylibs"))
