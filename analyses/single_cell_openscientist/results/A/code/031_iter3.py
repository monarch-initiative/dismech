# iter3: Ionocyte share of cells vs CFTR UMIs, dataset e3cc5b85

import numpy as np, pandas as pd
M = np.load("pX_win_7961203.npy"); oid = np.load("pO_win_7961203.npy")
var = pd.read_parquet("panel_var_human.parquet").sort_values("soma_joinid").reset_index(drop=True)
g = var.feature_name.tolist()
r = pd.read_parquet("work_cells.parquet")
d = r[r.dataset_id=='e3cc5b85-62ec-4add-bee3-73c8fd11e59d'].copy()
d = d[d.soma_joinid.isin(set(oid.tolist()))].reset_index(drop=True)
idx = np.searchsorted(oid, d.soma_joinid.to_numpy())
Xd = M[idx]
ION={"CL:0017000","CL:0005006"}
d["ct"]=np.where(d.cell_type_ontology_term_id.isin(ION),"ionocyte", d.cell_type.astype(str))
print("cells",len(d),"donors",d.donor_id.nunique(),"disease",d.disease.unique().tolist(),
      "tissue",d.tissue.unique().tolist(),"assay",d.assay.unique().tolist())
df=pd.DataFrame({"ct":d.ct.to_numpy(),"cftr":Xd[:,g.index("CFTR")],"lib":d.raw_sum.to_numpy().astype(float)})
s=df.groupby("ct").agg(n=("cftr","size"),cftr_umi=("cftr","sum"),
    pct_pos=("cftr",lambda v:100*np.mean(v>0)), lib=("lib","sum"))
s["cell_share"]=100*s.n/s.n.sum(); s["cftr_share"]=100*s.cftr_umi/s.cftr_umi.sum()
s["enrich"]=s.cftr_share/s.cell_share; s["CFTR_cp10k"]=1e4*s.cftr_umi/s.lib
print(s.sort_values("cftr_share",ascending=False).round(3).to_string())
np.save("Xd_e3cc5b85.npy", Xd); d.to_parquet("d_e3cc5b85.parquet")
