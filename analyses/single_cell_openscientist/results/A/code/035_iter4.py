# iter4: Replication analysis in dataset 8fcf0ccc (respiratory airway)

import numpy as np, pandas as pd
M=np.load("pX_win_1952673.npy"); oid=np.load("pO_win_1952673.npy")
g=pd.read_parquet("panel_var_human.parquet").sort_values("soma_joinid").feature_name.tolist()
r=pd.read_parquet("work_cells.parquet")
d=r[r.dataset_id=='8fcf0ccc-67b2-43a3-90be-075f85169bef'].copy()
d=d[d.soma_joinid.isin(set(oid.tolist()))].reset_index(drop=True)
Xd=M[np.searchsorted(oid,d.soma_joinid.to_numpy())]
ION={"CL:0017000","CL:0005006"}
d["ct"]=np.where(d.cell_type_ontology_term_id.isin(ION),"ionocyte",d.cell_type.astype(str))
print("cells",len(d),"donors",d.donor_id.nunique(),"disease",d.disease.unique().tolist(),
      "tissue",d.tissue.unique().tolist(),"assay",d.assay.unique().tolist())
np.save("Xd_8fcf0ccc.npy",Xd); d.to_parquet("d_8fcf0ccc.parquet")
cf=Xd[:,g.index("CFTR")]; lib=d.raw_sum.to_numpy().astype(float)
s=pd.DataFrame({"ct":d.ct,"cftr":cf,"lib":lib}).groupby("ct").agg(
  n=("cftr","size"),cftr_umi=("cftr","sum"),pct_pos=("cftr",lambda v:100*np.mean(v>0)),lib=("lib","sum"))
s["cell_share"]=100*s.n/s.n.sum(); s["cftr_share"]=100*s.cftr_umi/s.cftr_umi.sum()
s["enrich"]=s.cftr_share/s.cell_share; s["CFTR_cp10k"]=1e4*s.cftr_umi/s.lib
print(s.sort_values("cftr_share",ascending=False).round(3).to_string())
# percent positive matrix
cp=Xd/lib[:,None]*1e4
rows=[]
for ct,ii in d.groupby("ct").groups.items():
    ii=np.asarray(ii)
    for j,gn in enumerate(g):
        rows.append(dict(dataset="8fcf0ccc",cell_type=ct,gene=gn,n=len(ii),
            mean_cp10k=float(cp[ii,j].mean()),pct_pos=float(100*np.mean(Xd[ii,j]>0))))
t=pd.DataFrame(rows); t.to_csv("celltype_gene_8fcf0ccc.csv",index=False)
KEY=["CFTR","ANO1","SLC12A2","KCNE3","KCNQ1","KCNN4","ATP1A1","SLC26A4","ATP12A","BSND",
     "CLCNKB","FOXI1","ASCL3","SCNN1A","SCNN1B","SCNN1G","CA2","SLC4A2","SLC26A9"]
print(t[t.gene.isin(KEY)].pivot(index="gene",columns="cell_type",values="pct_pos").round(1).loc[KEY].to_string())
