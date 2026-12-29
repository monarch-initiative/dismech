# iter1: Download CL basic OBO ontology

import requests, os, time
t0=time.time()
urls = ["https://purl.obolibrary.org/obo/cl/cl-basic.obo",
        "http://purl.obolibrary.org/obo/cl/cl-basic.obo"]
ok=False
for u in urls:
    try:
        r = requests.get(u, timeout=45)
        print(u, r.status_code, len(r.content))
        if r.status_code==200 and len(r.content)>1_000_000:
            open("cl-basic.obo","wb").write(r.content); ok=True; break
    except Exception as e:
        print(u, "ERR", e)
print("ok", ok, "t=%.1f"%(time.time()-t0), os.path.getsize("cl-basic.obo") if ok else None)
