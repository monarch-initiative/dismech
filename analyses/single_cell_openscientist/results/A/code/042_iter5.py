# iter5: Dot plot of the ion transport gene panel across human airway cell types, 3 Census datasets

import numpy as np, pandas as pd, matplotlib.pyplot as plt
A=pd.read_csv("celltype_gene_human_3datasets.csv")
def coarse(c):
    c=c.lower()
    for k in ["ionocyte","club","goblet","basal"]:
        if k in c: return k
    if "ciliated" in c: return "ciliated"
    if "secretory" in c: return "secretory"
    return None
A["cls"]=A.cell_type.map(coarse); B=A.dropna(subset=["cls"])
ORDER=["ionocyte","club","secretory","goblet","basal","ciliated"]
GEN=["FOXI1","ASCL3","CFTR","BSND","CLCNKB","SLC26A4","SLC26A9","ANO1",
     "SLC12A2","ATP1A1","ATP1B1","KCNQ1","KCNE3","KCNN4",
     "SCNN1A","SCNN1B","SCNN1G","ATP12A","CA2","CA12","SLC4A2"]
P=B[B.gene.isin(GEN)].pivot_table(index="gene",columns="cls",values="pct_pos",aggfunc="mean").reindex(GEN)[[c for c in ORDER if c in B.cls.unique()]]
E=B[B.gene.isin(GEN)].pivot_table(index="gene",columns="cls",values="mean_cp10k",aggfunc="mean").reindex(P.index)[P.columns]
El=np.log1p(E)
fig,ax=plt.subplots(figsize=(6.2,8.6))
for i,g in enumerate(P.index):
    for j,c in enumerate(P.columns):
        s=P.loc[g,c]; e=El.loc[g,c]
        ax.scatter(j,len(P.index)-1-i,s=6+s*7,c=[plt.cm.viridis(min(e/El.values.max(),1))],edgecolors="k",linewidths=.3)
ax.set_xticks(range(len(P.columns))); ax.set_xticklabels(P.columns,rotation=45,ha="right")
ax.set_yticks(range(len(P.index))); ax.set_yticklabels(P.index[::-1],fontsize=9)
ax.set_xlim(-.6,len(P.columns)-.4); ax.set_ylim(-.8,len(P.index)-.2)
ax.set_title("Human airway epithelium, 3 Census datasets\ndot size = % cells expressing, colour = log1p mean CP10k",fontsize=10)
for s in ["top","right"]: ax.spines[s].set_visible(False)
h=[plt.scatter([],[],s=6+v*7,c="grey",edgecolors="k",linewidths=.3,label=f"{v}%") for v in [1,25,50,90]]
ax.legend(handles=h,loc="upper left",bbox_to_anchor=(1.02,1),frameon=False,title="% positive",fontsize=8)
plt.colorbar(plt.cm.ScalarMappable(cmap="viridis"),ax=ax,fraction=.03,pad=.22,label="log1p CP10k (scaled)")
plt.tight_layout(); plt.show()
P.round(1).to_csv("dotplot_pctpos_human.csv"); E.round(3).to_csv("dotplot_cp10k_human.csv")
print(P.round(1).to_string())
