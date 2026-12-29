# iter1: Resolve absent dismech CL terms to nearest Census ancestor/descendants

import pandas as pd, numpy as np, networkx as nx, json
G = nx.read_edgelist("cl_isa_edges.txt", create_using=nx.DiGraph)  # child->parent
names = pd.read_parquet("cl_names.parquet")["cl_name"].to_dict()
aux = json.load(open("cl_aux.json")); alt=aux["alt"]; repl=aux["repl"]
m = pd.read_parquet("obs_master.parquet")
ct = pd.read_parquet("ct_cov_raw.parquet")
cens_ct = set(m.cell_type_ontology_term_id.unique())
tot = m.groupby("cell_type_ontology_term_id", observed=True)["n"].sum().to_dict()
print("census CL terms in CL graph:", len(cens_ct & set(G.nodes)), "of", len(cens_ct))
print("dismech CL terms in CL graph:", ct.cl_id.isin(G.nodes).sum(), "of", len(ct))
absent = ct[~ct.in_census_exact].copy()
print("absent:", len(absent), "| of which in graph:", absent.cl_id.isin(G.nodes).sum(),
      "| obsolete:", absent.cl_id.isin(aux["obsolete"]).sum(),
      "| alt_id of current:", absent.cl_id.isin(alt).sum())

Gd = G.reverse()  # parent->child
res=[]
for cid in absent.cl_id:
    cur = alt.get(cid, repl.get(cid, cid))
    if cur not in G:
        res.append((cid, cur, "", "", 0, 0, 0, "not_in_CL_graph")); continue
    # nearest census ancestor
    anc=None; dist=None
    lv = nx.single_source_shortest_path_length(G, cur)
    canc = {k:v for k,v in lv.items() if k in cens_ct and k!=cur}
    if canc:
        dist = min(canc.values())
        anc = sorted([k for k,v in canc.items() if v==dist], key=lambda k: -tot.get(k,0))[0]
    # census descendants
    dv = nx.single_source_shortest_path_length(Gd, cur)
    cdes = {k:v for k,v in dv.items() if k in cens_ct and k!=cur}
    ndes = len(cdes); dcells = int(sum(tot.get(k,0) for k in cdes))
    best_des = sorted(cdes, key=lambda k: -tot.get(k,0))[0] if cdes else None
    res.append((cid, cur, anc or "", names.get(anc,"") if anc else "",
                dist if dist is not None else -1, ndes, dcells,
                (best_des or "")))
R = pd.DataFrame(res, columns=["cl_id","cl_id_current","nearest_census_ancestor","nearest_census_ancestor_label",
                               "ancestor_distance","n_census_descendants","census_descendant_cells","top_census_descendant"])
R["nearest_census_ancestor_cells"] = R.nearest_census_ancestor.map(lambda k: int(tot.get(k,0)))
R["top_census_descendant_label"] = R.top_census_descendant.map(lambda k: names.get(k,""))
R.to_parquet("absent_resolution.parquet", index=False)
print(R.head(20).to_string())
print("\nresolved to an ancestor:", (R.nearest_census_ancestor!="").sum(),
      "| has census descendants:", (R.n_census_descendants>0).sum(),
      "| unresolvable:", ((R.nearest_census_ancestor=="")&(R.n_census_descendants==0)).sum())
