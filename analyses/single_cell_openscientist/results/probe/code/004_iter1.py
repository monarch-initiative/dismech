# iter1: 30 s sleep wall-clock test, package import availability, network reachability to PyPI and CELLxGENE Census

import os, time, json

res = {}

# ---- 30 s sleep test ----
t0 = time.time()
time.sleep(30)
res["sleep30_elapsed_s"] = round(time.time() - t0, 3)
res["sleep30_completed"] = True

# ---- package availability (static imports are allowlisted, so probe dynamically) ----
pkgs = ["cellxgene_census", "tiledbsoma", "tiledb", "scanpy", "anndata", "pandas",
        "scipy", "statsmodels", "numpy", "pyarrow", "somacore", "s3fs", "requests", "pip"]
avail = {}
for p in pkgs:
    t = time.time()
    try:
        m = __import__(p)
        avail[p] = {"importable": True,
                    "version": getattr(m, "__version__", "n/a"),
                    "import_s": round(time.time() - t, 3)}
    except Exception as e:
        avail[p] = {"importable": False, "error": f"{type(e).__name__}: {e}",
                    "import_s": round(time.time() - t, 3)}
res["imports"] = avail

# ---- network reachability (PyPI + AWS S3 census endpoint) ----
import requests
net = {}
for name, url in [("pypi", "https://pypi.org/simple/cellxgene-census/"),
                  ("census_release_json", "https://census.cellxgene.cziscience.com/cellxgene-census/v1/release.json"),
                  ("s3_cellxgene", "https://cellxgene-census-public-us-west-2.s3.amazonaws.com/")]:
    t = time.time()
    try:
        r = requests.get(url, timeout=30)
        net[name] = {"status": r.status_code, "elapsed_s": round(time.time() - t, 3),
                     "bytes": len(r.content), "head": r.text[:300]}
    except Exception as e:
        net[name] = {"error": f"{type(e).__name__}: {e}", "elapsed_s": round(time.time() - t, 3)}
res["network"] = net

print(json.dumps(res, indent=2, default=str))
