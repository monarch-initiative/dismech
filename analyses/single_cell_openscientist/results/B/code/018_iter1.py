# iter1: Re-parse CL OBO with regex ID extraction

import re, json, pandas as pd
txt = open("cl-basic.obo").read()
terms = txt.split("\n[Term]\n")[1:]
ID = re.compile(r"(CL:\d{7})")
name={}; edges=[]; alt={}; obsolete=set(); repl={}
for t in terms:
    tid=None
    for ln in t.split("\n"):
        if ln.startswith("["): break
        if ln.startswith("id: "):
            mt=ID.search(ln); tid = mt.group(1) if mt else ln[4:].strip()
        elif ln.startswith("name: ") and tid: name[tid]=ln[6:].strip()
        elif ln.startswith("is_a: ") and tid:
            mt=ID.search(ln)
            if mt: edges.append((tid, mt.group(1)))
        elif ln.startswith("alt_id: ") and tid:
            mt=ID.search(ln)
            if mt: alt[mt.group(1)]=tid
        elif ln.startswith("is_obsolete: true") and tid: obsolete.add(tid)
        elif ln.startswith("replaced_by: ") and tid:
            mt=ID.search(ln)
            if mt: repl[tid]=mt.group(1)
E = pd.DataFrame(edges, columns=["child","parent"]).drop_duplicates()
E.to_parquet("cl_edges.parquet", index=False)
json.dump({"alt":alt,"repl":repl,"obsolete":sorted(obsolete)}, open("cl_aux.json","w"))
pd.Series(name).rename("cl_name").to_frame().to_parquet("cl_names.parquet")
print("terms", len(name), "edges", len(E), "alt", len(alt), "obs", len(obsolete), "repl", len(repl))
print(E[E.child=="CL:0000540"])
