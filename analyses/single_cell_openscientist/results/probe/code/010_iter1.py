# iter1: Minimal --no-deps install of cellxgene-census + tiledbsoma stack into a target dir, within the 60 s call limit

import os, time, json
subprocess = __import__("subprocess"); sys = __import__("sys")
base = os.getcwd(); target = os.path.join(base, "pylibs"); tmpd = os.path.join(base, "pip_tmp")
os.makedirs(target, exist_ok=True); os.makedirs(tmpd, exist_ok=True)
env = dict(os.environ, TMPDIR=tmpd, PIP_CACHE_DIR=os.path.join(tmpd, "cache"))

pkgs = ["cellxgene-census", "tiledbsoma", "somacore", "s3fs", "fsspec", "aiobotocore",
        "aioitertools", "botocore", "jmespath", "more-itertools", "pyarrow-hotfix", "shapely"]
t0 = time.time()
cmd = [sys.executable, "-m", "pip", "install", "-q", "--no-input", "--no-deps",
       "--disable-pip-version-check", "--target", target] + pkgs
r = subprocess.run(cmd, capture_output=True, text=True, timeout=50, env=env)
out = {"rc": r.returncode, "seconds": round(time.time()-t0,2),
       "stdout_tail": r.stdout[-800:], "stderr_tail": r.stderr[-800:],
       "n_entries": len(os.listdir(target))}
print(json.dumps(out, indent=2, default=str))
