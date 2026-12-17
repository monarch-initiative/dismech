# iter1: Import cellxgene_census and tiledbsoma from the local target dir

import os, time, json
sys = __import__("sys")
base = os.getcwd(); target = os.path.join(base, "pylibs")
if target not in sys.path:
    sys.path.insert(0, target)

out = {}
for p in ["somacore", "tiledbsoma", "cellxgene_census"]:
    t = time.time()
    try:
        m = __import__(p)
        out[p] = {"ok": True, "version": getattr(m, "__version__", "n/a"), "import_s": round(time.time()-t,2)}
    except Exception as e:
        out[p] = {"ok": False, "error": f"{type(e).__name__}: {str(e)[:400]}", "import_s": round(time.time()-t,2)}
print(json.dumps(out, indent=2, default=str))
