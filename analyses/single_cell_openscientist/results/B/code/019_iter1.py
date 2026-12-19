# iter1: Resolve absent dismech CL terms via CL is_a hierarchy

import pandas as pd, numpy as np, networkx as nx, json
E = pd.read_parquet("cl_edges.parquet")
G = nx.DiGraph(); G.add_edges_from(E.itertuples(index=False, name=None))  # child->parent
names = pd.read_parquet("cl_names.parquet")["cl_name"].to_dict()
aux = json.load(open("cl_aux.json")); alt=aux["alt"]; repl=aux["repl"]; obso=set(aux["obsolete"])
m = pd.read_parquet("obs_master.parquet"); ct = pd.read_parquet("ct_cov_raw.parquet")
cens_ct = set(m.cell_type_ontology_term_id.unique())
tot = m.groupby("cell_type_ontology_term_id", observed=True)["n"].sum().to_dict()
print("census CL in graph:", len(cens_ct & set(G.nodes)), "/", len(cens_ct))
print("dismech CL in graph:", ct.cl_id.isin(G.nodes).sum(), "/", len(ct))
absent = ct[~ct.in_census_exact].copy()
print("absent:", len(absent), "in graph:", absent.cl_id.isin(G.nodes).sum(),
      "obsolete:", absent.cl_id.isin(obso).sum(), "alt_id:", absent.cl_id.isin(alt).sum())
Gd = G.reverse()
res=[]
for cid in absent.cl_id:
    cur = alt.get(cid, repl.get(cid, cid))
    if cur not in G:
        res.append(dict(cl_id=cid, cl_id_current=cur, note="not_in_CL_basic_graph",
                        nearest_census_ancestor="", ancestor_distance=-1,
                        n_census_descendants=0, census_descendant_cells=0, top_census_descendant="")); continue
    lv = nx.single_source_shortest_path_length(G, cur)
    canc = {k:v for k,v in lv.items() if k in cens_ct and k!=cur}
    anc=""; dist=-1
    if canc:
        dist = min(canc.values())
        anc = sorted([k for k,v in canc.items() if v==dist], key=lambda k: -tot.get(k,0))[0]
    dv = nx.single_source_shortest_path_length(Gd, cur)
    cdes = {k:v for k,v in dv.items() if k in cens_ct and k!=cur}
    best = sorted(cdes, key=lambda k: -tot.get(k,0))[0] if cdes else ""
    res.append(dict(cl_id=cid, cl_id_current=cur,
                    note=("obsolete_remapped" if cid in alt or cid in repl else ""),
                    nearest_census_ancestor=anc, ancestor_distance=dist,
                    n_census_descendants=len(cdes),
                    census_descendant_cells=int(sum(tot.get(k,0) for k in cdes)),
                    top_census_descendant=best))
R = pd.DataFrame(res)
R["nearest_census_ancestor_label"]=R.nearest_census_ancestor.map(lambda k: names.get(k,""))
R["nearest_census_ancestor_cells"]=R.nearest_census_ancestor.map(lambda k: int(tot.get(k,0)))
R["top_census_descendant_label"]=R.top_census_descendant.map(lambda k: names.get(k,""))
R.to_parquet("absent_resolution.parquet", index=False)
print(R.merge(absent[["cl_id","label","n_entries"]],on="cl_id").sort_values("n_entries",ascending=False)
      [["cl_id","label","n_entries","nearest_census_ancestor_label","ancestor_distance","n_census_descendants","census_descendant_cells"]].head(20).to_string())
print("\nancestor resolved:", (R.nearest_census_ancestor!="").sum(),
      "| has census descendants:", (R.n_census_descendants>0).sum(),
      "| neither:", ((R.nearest_census_ancestor=="")&(R.n_census_descendants==0)).sum())
