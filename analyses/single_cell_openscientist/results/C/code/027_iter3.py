# iter3: Continue UC count accumulation with faster index mapping

import os, time
sp = __import__("subprocess")
BASE = "/agent/jobs/a451ba9b-b601-4233-bd55-bb0664f17748/provenance"
w = open(BASE+"/pbworker.py").read()
w = w.replace("""            ri = np.array([pos[x] for x in d]); ci = np.array([vpos[x] for x in g])""",
              """            ri = np.searchsorted(ids, d); ci = np.searchsorted(vids, g)""")
open(BASE+"/pbworker.py","w").write(w)
t=time.time()
r = sp.run(["python", BASE+"/pbworker.py", "uc", BASE+"/obs_uc_colon.parquet", "30000", "36"],
           capture_output=True, text=True, cwd=BASE, timeout=56)
print(r.returncode, r.stdout[-2500:], r.stderr[-1500:], time.time()-t)
