# iter2: Validate my full obs aggregation against Census summary_cell_counts

import pandas as pd, numpy as np, os
os.chdir("/agent/jobs/f1aa4f7b-b25f-4685-9f40-d91b984f4976/provenance")
scc = pd.read_parquet("summary_cell_counts.parquet")
h = scc[scc.organism=="homo_sapiens"]
print(h[h.category=="all"][["label","total_cell_count","unique_cell_count"]].to_string())
m = pd.read_parquet("obs_master.parquet")
print("my aggregated primary cells:", m.n.sum())

# cell_type check
sct = h[h.category=="cell_type"].set_index("ontology_term_id")["unique_cell_count"]
mine = m.groupby("cell_type_ontology_term_id", observed=True)["n"].sum()
cmp = pd.DataFrame({"scc":sct, "mine":mine}).fillna(0)
cmp["diff"]=cmp.mine-cmp.scc
print("cell_type terms: scc=%d mine=%d  exact-match rows=%d  max|diff|=%d  sum diff=%d"%(
    sct.notna().sum(), mine.shape[0], (cmp["diff"]==0).sum(), cmp["diff"].abs().max(), cmp["diff"].sum()))
print(cmp[cmp["diff"]!=0].sort_values("diff").head(8).to_string())

# disease check (scc uses whole-field strings)
sdz = h[h.category=="disease"].set_index("ontology_term_id")["unique_cell_count"]
mdz = m.groupby(m.disease_ontology_term_id.astype(str), observed=True)["n"].sum()
c2 = pd.DataFrame({"scc":sdz,"mine":mdz}).fillna(0); c2["diff"]=c2.mine-c2.scc
print("disease fields: scc=%d mine=%d exact=%d max|diff|=%d"%(len(sdz), len(mdz), (c2["diff"]==0).sum(), c2["diff"].abs().max()))
print(c2[c2["diff"]!=0].head(8).to_string())
