# iter3: Rare-disease enrichment test and MONDO ancestor resolution for unmatched dismech diseases

import pandas as pd, numpy as np, networkx as nx, json, os
os.chdir("/agent/jobs/f1aa4f7b-b25f-4685-9f40-d91b984f4976/provenance")
E = pd.read_parquet("mondo_edges.parquet")
G = nx.DiGraph(); G.add_edges_from(E.itertuples(index=False, name=None))   # child -> parent
names = pd.read_parquet("mondo_names.parquet")["mondo_name"].to_dict()
rare = set(json.load(open("mondo_rare.json")))
aux = json.load(open("mondo_aux.json")); alt=aux["alt"]; repl=aux["repl"]
m = pd.read_parquet("obs_master.parquet"); sp = pd.read_parquet("obs_spatial.parquet")
def comps(s): return s.astype(str).str.split(" || ", regex=False)
cens = set(m.assign(c=comps(m.disease_ontology_term_id)).explode("c").c.unique())
cens_cells = (m.assign(c=comps(m.disease_ontology_term_id)).explode("c")
                .groupby("c", observed=True)["n"].sum().to_dict())
cens_mondo = {x for x in cens if x.startswith("MONDO:")}
ds_in = pd.read_csv(data_files[1]["path"], sep="\t"); dis = sorted(set(ds_in.mondo_id.dropna()))
hit = set(dis) & cens_mondo
print("Census human single-cell MONDO terms:", len(cens_mondo), "| flagged rare:", len(cens_mondo & rare))
r = [d for d in dis if d in rare]; nr=[d for d in dis if d not in rare]
from scipy.stats import fisher_exact
tab = [[len(set(r)&hit), len(r)-len(set(r)&hit)], [len(set(nr)&hit), len(nr)-len(set(nr)&hit)]]
orr, p = fisher_exact(tab)
print("rare dismech: %d, matched %d (%.2f%%)"%(len(r), tab[0][0], 100*tab[0][0]/len(r)))
print("non-rare dismech: %d, matched %d (%.2f%%)"%(len(nr), tab[1][0], 100*tab[1][0]/len(nr)))
print("Fisher OR=%.4f (rare vs non-rare), p=%.3g"%(orr, p))

# nearest Census-annotated MONDO ancestor for unmatched dismech terms
unm = [d for d in dis if d not in hit]
res=[]
for d in unm:
    cur = alt.get(d, repl.get(d, d))
    if cur not in G: res.append((d, "", "", -1, 0)); continue
    lv = nx.single_source_shortest_path_length(G, cur)
    ca = {k:v for k,v in lv.items() if k in cens_mondo and k!=cur}
    if not ca: res.append((d, "", "", -1, 0)); continue
    dist=min(ca.values())
    best = sorted([k for k,v in ca.items() if v==dist], key=lambda k: -cens_cells.get(k,0))[0]
    res.append((d, best, names.get(best,""), dist, int(cens_cells.get(best,0))))
A = pd.DataFrame(res, columns=["mondo_id","nearest_census_disease","nearest_census_disease_label","distance","ancestor_cells"])
A.to_parquet("mondo_unmatched_resolution.parquet", index=False)
print("\nunmatched dismech diseases:", len(unm),
      "| with a Census-annotated MONDO ancestor:", int((A.distance>0).sum()),
      "(%.1f%%)"%(100*(A.distance>0).mean()))
print(A[A.distance>0].distance.value_counts().sort_index().rename("n").to_frame().to_string())
print("\nmost common ancestors used:")
print(A[A.distance>0].groupby(["nearest_census_disease","nearest_census_disease_label"]).size()
      .sort_values(ascending=False).head(15).rename("n_dismech_diseases").to_frame().to_string())
