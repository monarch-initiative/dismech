# iter3: Ionocyte share of cells vs share of CFTR UMIs in dataset e3cc5b85

import numpy as np, pandas as pd, matplotlib.pyplot as plt, seaborn as sns
M = np.load("pX_win_7961203.npy"); oid = np.load("pO_win_7961203.npy")
var = pd.read_parquet("panel_var_human.parquet").sort_values("soma_joinid").reset_index(drop=True)
g = var.feature_name.tolist()
r = pd.read_parquet("work_cells.parquet")
d = r[r.dataset_id=='e3cc5b85-62ec-4add-bee3-73c8fd11e59d'].copy()
pos = pd.Series(np.arange(len(oid)), index=oid)
d = d[d.soma_joinid.isin(pos.index)]
idx = pos.loc[d.soma_joinid].to_numpy()
Xd = M[idx]
print("cells matched:", len(d), "| donors", d.donor_id.nunique(), "| disease", d.disease.unique().tolist())
ION={"CL:0017000","CL:0005006"}
d["ct"] = np.where(d.cell_type_ontology_term_id.isin(ION),"ionocyte", d.cell_type.astype(str))
lib = d.raw_sum.to_numpy().astype(np.float64)
cftr = Xd[:, g.index("CFTR")]
tab = d.groupby("ct").apply(lambda s: pd.Series({
    "n_cells": len(s),
    "CFTR_umi": float(cftr[pos.loc[s.soma_joinid].map(lambda x: x).pipe(lambda z: np.searchsorted(oid, s.soma_joinid.to_numpy()))].sum())}))
# simpler: recompute via index
ct = d["ct"].to_numpy()
df = pd.DataFrame({"ct":ct,"cftr":cftr,"lib":lib})
s = df.groupby("ct").agg(n_cells=("cftr","size"), cftr_umi=("cftr","sum"),
                         pct_pos=("cftr", lambda v: 100*np.mean(v>0)), lib=("lib","sum"))
s["cell_share_%"]=100*s.n_cells/s.n_cells.sum()
s["cftr_share_%"]=100*s.cftr_umi/s.cftr_umi.sum()
s["enrichment"]=s["cftr_share_%"]/s["cell_share_%"]
s["CFTR_cp10k"]=1e4*s.cftr_umi/s.lib
print(s.sort_values("cftr_share_%",ascending=False).round(3).to_string())
