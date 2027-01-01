# iter4: UC3 part 1: which colonic cell types express P2RY14

import pandas as pd, numpy as np
BASE = "/agent/jobs/a451ba9b-b601-4233-bd55-bb0664f17748/provenance"
obs = pd.read_parquet(BASE+"/obs_uc_capped2.parquet")
M = np.load(BASE+"/ucc_mat.npy")
var = pd.read_parquet(BASE+"/var_genes.parquet").sort_values("soma_joinid").reset_index(drop=True)
G = {g:i for i,g in enumerate(var.feature_name)}
p = M[:, G["P2RY14"]]
obs["P2RY14"] = p
rows=[]
for ct, idx in obs.groupby("cell_type").indices.items():
    s = obs.iloc[idx]
    rows.append(dict(cell_type=ct, n=len(s), pct_pos=100*(s.P2RY14>0).mean(),
                     cpm=s.P2RY14.sum()/s.lib.sum()*1e6, counts=s.P2RY14.sum()))
t = pd.DataFrame(rows).sort_values("cpm", ascending=False)
print(t[t.n>=100].head(20).round(2).to_string())
print()
print("total P2RY14 counts by cell type (top):")
print(t.sort_values("counts",ascending=False).head(10)[["cell_type","n","counts","cpm","pct_pos"]].round(2).to_string())
