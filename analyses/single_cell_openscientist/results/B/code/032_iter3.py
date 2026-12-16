# iter3: Parse MONDO OBO into is_a graph, names, and rare-disease subset

import re, json, pandas as pd, os, time
os.chdir("/agent/jobs/f1aa4f7b-b25f-4685-9f40-d91b984f4976/provenance")
t0=time.time()
ID = re.compile(r"(MONDO:\d{7})")
name={}; edges=[]; alt={}; repl={}; obso=set(); subs={}
tid=None; cur_subs=[]
with open("mondo.obo") as fh:
    for ln in fh:
        if ln.startswith("[Term]"):
            if tid: subs[tid]=cur_subs
            tid=None; cur_subs=[]
        elif ln.startswith("id: "):
            mt=ID.search(ln); tid = mt.group(1) if mt else None
        elif tid:
            if ln.startswith("name: "): name[tid]=ln[6:].strip()
            elif ln.startswith("is_a: "):
                mt=ID.search(ln)
                if mt: edges.append((tid, mt.group(1)))
            elif ln.startswith("alt_id: "):
                mt=ID.search(ln)
                if mt: alt[mt.group(1)]=tid
            elif ln.startswith("is_obsolete: true"): obso.add(tid)
            elif ln.startswith("replaced_by: "):
                mt=ID.search(ln)
                if mt: repl[tid]=mt.group(1)
            elif ln.startswith("subset: "): cur_subs.append(ln[8:].strip())
if tid: subs[tid]=cur_subs
E = pd.DataFrame(edges, columns=["child","parent"]).drop_duplicates()
E.to_parquet("mondo_edges.parquet", index=False)
pd.Series(name).rename("mondo_name").to_frame().to_parquet("mondo_names.parquet")
json.dump({"alt":alt,"repl":repl,"obsolete":sorted(obso)}, open("mondo_aux.json","w"))
rare = {k for k,v in subs.items() if any("rare" in s for s in v)}
json.dump(sorted(rare), open("mondo_rare.json","w"))
print("terms %d edges %d alt %d obs %d rare-subset %d  t=%.1f"%(len(name), len(E), len(alt), len(obso), len(rare), time.time()-t0))
ds_in = pd.read_csv(data_files[1]["path"], sep="\t")
dis = set(ds_in.mondo_id.dropna())
print("dismech ids in MONDO:", len(dis & set(name)), "/", len(dis),
      "| flagged rare:", len(dis & rare), "(%.1f%%)"%(100*len(dis&rare)/len(dis)))
