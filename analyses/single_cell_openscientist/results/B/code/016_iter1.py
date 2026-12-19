# iter1: Parse CL OBO into is_a DAG and checkpoint

import re, json, pandas as pd, networkx as nx
txt = open("cl-basic.obo").read()
terms = txt.split("\n[Term]\n")[1:]
name={}; isa={}; alt={}; obsolete=set(); repl={}
for t in terms:
    tid=None
    lines=t.split("\n")
    pa=[]
    for ln in lines:
        if ln.startswith("[") : break
        if ln.startswith("id: "): tid=ln[4:].strip()
        elif ln.startswith("name: ") and tid: name[tid]=ln[6:].strip()
        elif ln.startswith("is_a: ") and tid:
            pa.append(ln[6:].split("!")[0].strip())
        elif ln.startswith("alt_id: ") and tid: alt[ln[8:].strip()]=tid
        elif ln.startswith("is_obsolete: true") and tid: obsolete.add(tid)
        elif ln.startswith("replaced_by: ") and tid: repl[tid]=ln[13:].strip()
    if tid: isa[tid]=pa
print("terms:", len(isa), "names:", len(name), "alt_ids:", len(alt), "obsolete:", len(obsolete))
G = nx.DiGraph()   # child -> parent
for c,ps in isa.items():
    G.add_node(c)
    for p in ps:
        if p.startswith("CL:"): G.add_edge(c,p)
print("graph nodes/edges:", G.number_of_nodes(), G.number_of_edges())
json.dump({"alt":alt,"repl":repl,"obsolete":sorted(obsolete)}, open("cl_aux.json","w"))
nx.write_edgelist(G, "cl_isa_edges.txt", data=False)
pd.Series(name).rename("cl_name").to_frame().to_parquet("cl_names.parquet")
# sanity
print(name.get("CL:0000540"), list(G.successors("CL:0000540")))
