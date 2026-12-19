# iter3: Download MONDO ontology OBO

import requests, os, time, re, json
os.chdir("/agent/jobs/f1aa4f7b-b25f-4685-9f40-d91b984f4976/provenance")
t0=time.time()
got=None
for u in ["https://purl.obolibrary.org/obo/mondo/mondo-base.obo",
          "https://purl.obolibrary.org/obo/mondo.obo"]:
    try:
        r = requests.get(u, timeout=50, stream=True)
        n = int(r.headers.get("Content-Length", 0))
        print(u, r.status_code, "len", n, "%.1fs"%(time.time()-t0))
        if r.status_code==200:
            open("mondo.obo","wb").write(r.content); got=u; break
    except Exception as e: print(u,"ERR",repr(e)[:200])
print("got", got, os.path.getsize("mondo.obo")/1e6 if got else None, "MB t=%.1f"%(time.time()-t0))
