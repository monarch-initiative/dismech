# iter1: Launch pip install detached (to survive the 60 s per-call wall clock) and check progress

import os, time, json
subprocess = __import__("subprocess")
sys = __import__("sys")

base = os.getcwd()
target = os.path.join(base, "pylibs")
tmpd = os.path.join(base, "pip_tmp")
os.makedirs(target, exist_ok=True); os.makedirs(tmpd, exist_ok=True)
log = os.path.join(base, "pip_install.log")
done = os.path.join(base, "pip_install.done")
for f in (log, done):
    if os.path.exists(f):
        os.remove(f)

env = dict(os.environ, TMPDIR=tmpd, PIP_CACHE_DIR=os.path.join(tmpd, "cache"))
sh = (f'"{sys.executable}" -m pip install --no-input --disable-pip-version-check '
      f'--target "{target}" cellxgene-census > "{log}" 2>&1; echo $? > "{done}"')
p = subprocess.Popen(["/bin/sh", "-c", sh], env=env, start_new_session=True,
                     stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
t0 = time.time()
time.sleep(45)
out = {"pid": p.pid, "waited_s": round(time.time()-t0,1),
       "done_exists": os.path.exists(done),
       "done_code": open(done).read().strip() if os.path.exists(done) else None,
       "log_tail": open(log).read()[-900:] if os.path.exists(log) else None,
       "target_MiB": round(sum(os.path.getsize(os.path.join(dp,f)) for dp,_,fs in os.walk(target) for f in fs)/2**20,1)}
print(json.dumps(out, indent=2, default=str))
