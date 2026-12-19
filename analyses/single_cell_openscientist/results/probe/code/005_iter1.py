# iter1: Step 2: pip install cellxgene-census from PyPI, timed, then verify imports

import os, time, json
subprocess = __import__("subprocess")
sys = __import__("sys")

t0 = time.time()
cmd = [sys.executable, "-m", "pip", "install", "--no-input", "--disable-pip-version-check", "cellxgene-census"]
out = {"cmd": " ".join(cmd)}
try:
    p = subprocess.run(cmd, capture_output=True, text=True, timeout=900)
    out["returncode"] = p.returncode
    out["stdout_tail"] = p.stdout[-4000:]
    out["stderr_tail"] = p.stderr[-3000:]
except Exception as e:
    out["error"] = f"{type(e).__name__}: {e}"
out["pip_install_seconds"] = round(time.time() - t0, 2)

# verify imports after install
for p_ in ["cellxgene_census", "tiledbsoma", "somacore"]:
    t = time.time()
    try:
        m = __import__(p_)
        out[f"post_install::{p_}"] = {"importable": True, "version": getattr(m, "__version__", "n/a"),
                                      "import_s": round(time.time() - t, 2)}
    except Exception as e:
        out[f"post_install::{p_}"] = {"importable": False, "error": f"{type(e).__name__}: {e}",
                                      "import_s": round(time.time() - t, 2)}

print(json.dumps(out, indent=2, default=str))
