# iter5: Cell type by gene panel in the Deprez nasal/tracheal window, third human replication

import numpy as np, pandas as pd
LO=56675168; DS='edc8d3fe-153c-4e3d-8be0-2108d30f8d70'
M=np.load(f"pX_win_{LO}.npy"); oid=np.load(f"pO_win_{LO}.npy")
v=pd.read_parquet("panel_var_human.parquet").sort_values("soma_joinid")
genes=v.feature_name.tolist()
r=pd.read_parquet("work_cells.parquet")
d=r[(r.dataset_id==DS)&(r.soma_joinid.isin(set(oid.tolist())))].reset_index(drop=True)
Xd=M[np.searchsorted(oid,d.soma_joinid.to_numpy())]
ION={"CL:0017000","CL:0005006"}
d["ct"]=np.where(d.cell_type_ontology_term_id.isin(ION),"ionocyte",d.cell_type.astype(str))
print("matched",len(d),"donors",d.donor_id.nunique(),"tissues",d.tissue.unique().tolist())
print(d.ct.value_counts().to_string())
np.save(f"Xd_{DS[:8]}.npy",Xd); d.to_parquet(f"d_{DS[:8]}.parquet")
cf=genes.index("CFTR"); raw=d.raw_sum.to_numpy()
tot=Xd[:,cf].sum()
g=pd.DataFrame({"ct":d.ct,"cftr":Xd[:,cf]}).groupby("ct").agg(n=("cftr","size"),cftr=("cftr","sum"))
g["cell_share"]=100*g.n/len(d); g["cftr_share"]=100*g.cftr/tot; g["enrich"]=g.cftr_share/g.cell_share
print(g.sort_values("cftr_share",ascending=False).round(3).to_string())
rows=[]
for ct,ix in d.groupby("ct").indices.items():
    sub=Xd[ix]; rs=raw[ix]
    cp=(sub/rs[:,None]*1e4).mean(0); pp=100*(sub>0).mean(0)
    for j,gn in enumerate(genes):
        rows.append({"cell_type":ct,"gene":gn,"n":len(ix),"mean_cp10k":cp[j],"pct_pos":pp[j]})
t=pd.DataFrame(rows); t.to_csv(f"celltype_gene_{DS[:8]}.csv",index=False)
KEY=["CFTR","FOXI1","ASCL3","ATP1A1","SLC12A2","ANO1","KCNQ1","KCNE3","KCNN4","SCNN1A","SCNN1B","SCNN1G","ATP12A","SLC26A4","SLC26A9","CA2","CA12","BSND","CLCNKB"]
print(t[t.gene.isin(KEY)].pivot(index="gene",columns="cell_type",values="pct_pos").round(1).to_string())
