# iter1: Diagnose ENOSPC and retry pip install cellxgene-census into a target dir on the large filesystem

import os, time, json
subprocess = __import__("subprocess")
sys = __import__("sys")

out = {}
# where is site-packages, and how much space does each mount have?
sp = "/usr/local/lib/python3.12/site-packages"
def free(p):
    try:
        s = os.statvfs(p)
        return {"total_GiB": round(s.f_blocks*s.f_frsize/2**30,2), "free_GiB": round(s.f_bavail*s.f_frsize/2**30,2)}
    except Exception as e:
        return str(e)
out["free_site_packages"] = free(sp)
out["free_tmp"] = free("/tmp")
out["free_cwd"] = free(os.getcwd())
out["TMPDIR_env"] = os.environ.get("TMPDIR")
try:
    with open("/proc/mounts") as f:
        out["mounts"] = [l.strip() for l in f if any(k in l for k in ["/tmp", " / ", "/usr/local", "/agent"])]
except Exception as e:
    out["mounts"] = str(e)

# retry install into a target dir on the large filesystem, with TMPDIR there too
target = os.path.join(os.getcwd(), "pylibs")
tmpd = os.path.join(os.getcwd(), "pip_tmp")
os.makedirs(target, exist_ok=True); os.makedirs(tmpd, exist_ok=True)
env = dict(os.environ, TMPDIR=tmpd, PIP_CACHE_DIR=os.path.join(tmpd, "cache"))
t0 = time.time()
cmd = [sys.executable, "-m", "pip", "install", "--no-input", "--disable-pip-version-check",
       "--target", target, "cellxgene-census"]
try:
    p = subprocess.run(cmd, capture_output=True, text=True, timeout=1800, env=env)
    out["returncode"] = p.returncode
    out["stdout_tail"] = p.stdout[-1500:]
    out["stderr_tail"] = p.stderr[-1500:]
except Exception as e:
    out["error"] = f"{type(e).__name__}: {e}"
out["pip_install_target_seconds"] = round(time.time()-t0, 2)
out["target_dir_size_MiB"] = round(sum(os.path.getsize(os.path.join(dp,f)) for dp,_,fs in os.walk(target) for f in fs)/2**20, 1)

print(json.dumps(out, indent=2, default=str))
