# iter4: Two-dataset gene x cell type dot plot and ionocyte CFTR share summary

import numpy as np, pandas as pd, matplotlib.pyplot as plt
a=pd.read_csv("celltype_gene_e3cc5b85.csv"); a["dataset"]="e3cc5b85 nasal (7 donors)"
b=pd.read_csv("celltype_gene_8fcf0ccc.csv"); b["dataset"]="8fcf0ccc airway (4 donors)"
t=pd.concat([a,b]); t.to_csv("celltype_gene_human_2datasets.csv",index=False)
KEY=["CFTR","SLC26A9","ANO1","SLC12A2","KCNE3","KCNQ1","KCNN4","ATP1A1","ATP1B1",
     "FOXI1","ASCL3","BSND","CLCNKB","CLCNKA","SLC26A4","ATP12A","CA2","CA12","SLC4A2",
     "SCNN1A","SCNN1B","SCNN1G"]
CTO=["ionocyte","club cell","lung secretory cell","nasal mucosa goblet cell",
     "respiratory basal cell","basal cell","lung multiciliated epithelial cell"]
p=t[t.gene.isin(KEY)&t.cell_type.isin(CTO)].copy()
p["lab"]=p.cell_type+" | "+p.dataset.str[:8]
labs=[l for c in CTO for l in sorted(p.lab.unique()) if l.startswith(c+" |")]
p["gi"]=p.gene.map({g:i for i,g in enumerate(KEY)}); p["yi"]=p.lab.map({l:i for i,l in enumerate(labs)})
fig,ax=plt.subplots(figsize=(13,5.2))
sc=ax.scatter(p.gi,p.yi,s=p.pct_pos*4.5+2,c=np.log10(p.mean_cp10k+0.01),cmap="viridis")
ax.set_xticks(range(len(KEY))); ax.set_xticklabels(KEY,rotation=90)
ax.set_yticks(range(len(labs))); ax.set_yticklabels(labs,fontsize=9)
ax.invert_yaxis(); ax.grid(alpha=.15)
plt.colorbar(sc,label="log10(mean CP10k + 0.01)")
h=[plt.scatter([],[],s=v*4.5+2,color="grey") for v in [5,25,50,80]]
ax.legend(h,["5%","25%","50%","80%"],title="% cells positive",loc="upper left",
          bbox_to_anchor=(1.13,1.0),frameon=False)
ax.set_title("Ion transport panel, human airway epithelium, two independent Census datasets",fontsize=12)
plt.tight_layout(); plt.show()

# summary of the abundance-vs-share relationship
sm=pd.DataFrame([
 dict(dataset="e3cc5b85 nasal",donors=7,cells=10158,iono=341,cell_share=3.357,cftr_share=67.93,enrich=20.24,top_other="goblet 15.7%"),
 dict(dataset="8fcf0ccc airway",donors=4,cells=16014,iono=124,cell_share=0.774,cftr_share=30.47,enrich=39.36,top_other="club 39.1%")])
sm.to_csv("ionocyte_cftr_share_by_dataset.csv",index=False)
print(sm.to_string(index=False))
