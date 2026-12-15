# iter1: Poll background pip install for completion

import os, time, json
base = os.getcwd()
target = os.path.join(base, "pylibs"); log = os.path.join(base, "pip_install.log"); done = os.path.join(base, "pip_install.done")
t0 = time.time()
while time.time()-t0 < 45 and not os.path.exists(done):
    time.sleep(3)
out = {"waited_s": round(time.time()-t0,1), "done_exists": os.path.exists(done),
       "exit_code": open(done).read().strip() if os.path.exists(done) else None,
       "log_tail": open(log).read()[-600:] if os.path.exists(log) else None,
       "target_entries": sorted(os.listdir(target))[:25] if os.path.exists(target) else None}
print(json.dumps(out, indent=2, default=str))
