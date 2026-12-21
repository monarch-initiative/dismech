# iter6: Download psoriasis h5ad from CELLxGENE Discover (resumable)

import requests, os, time
URL = "https://datasets.cellxgene.cziscience.com/75eae05f-4f07-4518-a434-ea0a0d7ac616.h5ad"
OUT = "psor.h5ad"
TOTAL = 174727403
t0 = time.time()
have = os.path.getsize(OUT) if os.path.exists(OUT) else 0
with open(OUT, "ab") as fh:
    while have < TOTAL and time.time()-t0 < 42:
        end = min(have + 40*1024**2, TOTAL) - 1
        r = requests.get(URL, headers={"Range": f"bytes={have}-{end}"}, timeout=40)
        fh.write(r.content); fh.flush()
        have += len(r.content)
print(f"downloaded {have}/{TOTAL} ({100*have/TOTAL:.1f}%) in {time.time()-t0:.1f}s")
