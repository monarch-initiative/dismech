# iter9: Deliverable dot plot: ion transport gene panel by human airway epithelial cell type

import numpy as np, pandas as pd, matplotlib.pyplot as plt
P="/agent/jobs/ee66acd2-caef-43bf-91c6-fcf8ac164fd6/provenance/"
C=pd.read_csv(P+"dotplot_cp10k_human.csv").set_index("gene")
Pp=pd.read_csv(P+"dotplot_pctpos_human.csv").set_index("gene")
cols=["ionocyte","club","secretory","goblet","basal","ciliated"]
order=["FOXI1","ASCL3","CFTR","SLC26A4","CLCNKB","BSND","ATP12A","SLC26A9","ANO1",
       "SCNN1A","SCNN1B","SCNN1G","SLC12A2","KCNQ1","KCNN4","ATP1A1","ATP1B1","CA2","SLC4A2"]
order=[g for g in order if g in C.index]
Cm=C.loc[order,cols]; Pm=Pp.loc[order,cols]
fig,ax=plt.subplots(figsize=(7.2,8.4))
xs,ys,ss,cs=[],[],[],[]
for i,g in enumerate(order):
    for j,ct in enumerate(cols):
        xs.append(j); ys.append(len(order)-1-i)
        ss.append(8+Pm.loc[g,ct]*6.0)
        cs.append(np.log10(Cm.loc[g,ct]+0.01))
sc=ax.scatter(xs,ys,s=ss,c=cs,cmap="YlOrRd",edgecolor="#555",linewidth=.4,vmin=-2,vmax=1.2)
ax.set_xticks(range(len(cols))); ax.set_xticklabels(cols,rotation=35,ha="right")
ax.set_yticks(range(len(order))); ax.set_yticklabels(order[::-1],fontsize=9)
ax.set_xlim(-.6,len(cols)-.4); ax.set_ylim(-.8,len(order)-.2); ax.grid(alpha=.18)
cb=fig.colorbar(sc,ax=ax,fraction=.04,pad=.02); cb.set_label("log10 mean CP10k",fontsize=9)
for pc in [5,25,60]:
    ax.scatter([],[],s=8+pc*6.0,c="#bbb",edgecolor="#555",linewidth=.4,label=f"{pc}%")
ax.legend(title="cells positive",fontsize=8,title_fontsize=8,loc="upper left",
          bbox_to_anchor=(1.22,1.0),frameon=False,labelspacing=1.4)
ax.set_title("Ion transport panel by airway epithelial cell type\nhuman, Census 2025-11-08, 3 datasets (edc8d3fe, e3cc5b85, 8fcf0ccc)",fontsize=10)
plt.tight_layout(); plt.show()
