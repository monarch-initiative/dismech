# iter6: List working directory checkpoints

import os
cwd = os.getcwd()
print("CWD", cwd)
for root, dirs, files in os.walk(cwd):
    dirs[:] = [d for d in dirs if d not in ("pylibs",".git","__pycache__")]
    depth = root[len(cwd):].count(os.sep)
    if depth > 2:
        dirs[:]=[]
        continue
    for f in files:
        p=os.path.join(root,f)
        try: print(p, os.path.getsize(p))
        except: pass
print("pylibs exists:", os.path.isdir(os.path.join(cwd,"pylibs")))
