# iter1: Pin somacore==1.0.29 to match tiledbsoma 2.3.0 and re-test imports

import os, time, json
subprocess = __import__("subprocess"); sys = __import__("sys")
base = os.getcwd(); target = os.path.join(base, "pylibs"); tmpd = os.path.join(base, "pip_tmp")
env = dict(os.environ, TMPDIR=tmpd, PIP_CACHE_DIR=os.path.join(tmpd, "cache"))
t0 = time.time()
r = subprocess.run([sys.executable, "-m", "pip", "install", "-q", "--no-input", "--no-deps",
                    "--disable-pip-version-check", "--upgrade", "--target", target,
                    "somacore==1.0.29"], capture_output=True, text=True, timeout=50, env=env)
out = {"rc": r.returncode, "seconds": round(time.time()-t0,2), "stderr_tail": r.stderr[-500:]}

if target not in sys.path:
    sys.path.insert(0, target)
for p in ["somacore", "tiledbsoma", "cellxgene_census"]:
    t = time.time()
    try:
        m = __import__(p)
        out[p] = {"ok": True, "version": getattr(m, "__version__", "n/a"), "import_s": round(time.time()-t,2)}
    except Exception as e:
        out[p] = {"ok": False, "error": f"{type(e).__name__}: {str(e)[:300]}", "import_s": round(time.time()-t,2)}
print(json.dumps(out, indent=2, default=str))
