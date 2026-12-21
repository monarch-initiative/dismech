# iter3: Gene x cell type dot plot for the nasal airway dataset e3cc5b85

import numpy as np, pandas as pd, matplotlib.pyplot as plt, seaborn as sns
Xd=np.load("Xd_e3cc5b85.npy"); d=pd.read_parquet("d_e3cc5b85.parquet")
g=pd.read_parquet("panel_var_human.parquet").sort_values("soma_joinid").feature_name.tolist()
lib=d.raw_sum.to_numpy().astype(float)
cp10k = Xd/lib[:,None]*1e4
rows=[]
for ct,ii in d.groupby("ct").groups.items():
    ii=np.asarray(ii)
    for j,gn in enumerate(g):
        rows.append(dict(cell_type=ct,gene=gn,n=len(ii),
            mean_cp10k=float(cp10k[ii,j].mean()), pct_pos=float(100*np.mean(Xd[ii,j]>0))))
t=pd.DataFrame(rows)
t.to_csv("celltype_gene_e3cc5b85.csv",index=False)
ORDER=["CFTR","ANO1","SLC26A9","SLC12A2","KCNQ1","KCNE3","KCNN4","ATP1A1","ATP1B1",
       "SLC26A4","ATP12A","BSND","CLCNKA","CLCNKB","FOXI1","ASCL3","CA2","CA12","SLC4A2",
       "SCNN1A","SCNN1B","SCNN1G","AQP3","AQP5","SCGB1A1","MUC5AC","KRT5","TP63","FOXJ1"]
ct_order=["ionocyte","club cell","nasal mucosa goblet cell","respiratory basal cell"]
p=t[t.gene.isin(ORDER)].copy()
p["gene"]=pd.Categorical(p.gene,ORDER,ordered=True); p["cell_type"]=pd.Categorical(p.cell_type,ct_order,ordered=True)
p=p.dropna().sort_values(["cell_type","gene"])
fig,ax=plt.subplots(figsize=(13,3.6))
sc=ax.scatter(p.gene.cat.codes, p.cell_type.cat.codes, s=p.pct_pos*4+2,
              c=np.log10(p.mean_cp10k+0.01), cmap="viridis")
ax.set_xticks(range(len(ORDER))); ax.set_xticklabels(ORDER,rotation=90)
ax.set_yticks(range(len(ct_order))); ax.set_yticklabels(ct_order)
plt.colorbar(sc,label="log10(mean CP10k + 0.01)")
h=[plt.scatter([],[],s=v*4+2,color="grey") for v in [5,25,50,80]]
ax.legend(h,["5%","25%","50%","80%"],title="% cells positive",loc="upper left",
          bbox_to_anchor=(1.12,1.0),frameon=False)
ax.set_title("Ion transport panel by cell type, human nasal epithelium (dataset e3cc5b85, 7 normal donors, 10,158 cells)")
plt.tight_layout(); plt.show()
print(t.pivot(index="gene",columns="cell_type",values="pct_pos").round(1).loc[ORDER].to_string())
