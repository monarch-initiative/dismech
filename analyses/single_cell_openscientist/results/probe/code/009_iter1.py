# iter1: Poll pip install again and confirm the background process is alive

import os, time, json
base = os.getcwd()
target = os.path.join(base, "pylibs"); log = os.path.join(base, "pip_install.log"); done = os.path.join(base, "pip_install.done")
t0 = time.time()
while time.time()-t0 < 48 and not os.path.exists(done):
    time.sleep(3)
# is a pip process alive?
pids = []
for d in os.listdir("/proc"):
    if d.isdigit():
        try:
            cl = open(f"/proc/{d}/cmdline").read().replace("\x00", " ").strip()
            if "pip" in cl:
                pids.append((d, cl[:90]))
        except Exception:
            pass
ents = sorted(os.listdir(target)) if os.path.exists(target) else []
out = {"waited_s": round(time.time()-t0,1), "done_exists": os.path.exists(done),
       "exit_code": open(done).read().strip() if os.path.exists(done) else None,
       "pip_procs": pids, "n_target_entries": len(ents), "target_sample": ents[:20],
       "log_tail": open(log).read()[-300:] if os.path.exists(log) else None}
print(json.dumps(out, indent=2, default=str))
