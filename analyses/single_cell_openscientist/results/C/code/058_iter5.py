# iter5: CF2 summary figure: within-cell-type fold changes with CFTR control, plus arm composition difference

import pandas as pd, numpy as np
import matplotlib.pyplot as plt
BASE = "/agent/jobs/a451ba9b-b601-4233-bd55-bb0664f17748/provenance"
r = pd.read_csv(BASE+"/cf2_withinct.csv")
frac = pd.read_parquet(BASE+"/cf_comp.parquet")
CTS=["basal","suprabasal","multiciliated","club","secretory"]
GS=["SCNN1A","SCNN1B","SCNN1G","CFTR","EPCAM"]
piv = r.pivot_table(index="cell_type",columns="gene",values="log2FC").reindex(CTS)[GS]
pp  = r.pivot_table(index="cell_type",columns="gene",values="p").reindex(CTS)[GS]

fig,ax=plt.subplots(1,2,figsize=(14,4.6))
x=np.arange(len(CTS)); w=0.16
cols=["#C44E52","#DD8452","#937860","#4C72B0","#8C8C8C"]
for i,(g,c) in enumerate(zip(GS,cols)):
    b=ax[0].bar(x+(i-2)*w, piv[g], w, label=g, color=c, edgecolor="k", lw=.4)
    for xx,v,pv in zip(x+(i-2)*w, piv[g], pp[g]):
        if pv<0.05: ax[0].text(xx, v+0.06, "*", ha="center", fontsize=11)
ax[0].axhline(0,color="k",lw=.8); ax[0].set_xticks(x); ax[0].set_xticklabels(CTS)
ax[0].set_ylabel("log2FC, CF vs normal"); ax[0].legend(fontsize=8, ncol=5, loc="upper left")
ax[0].set_title("Within-cell-type pseudobulk, 3 CF vs 7-9 normal donors\nCFTR (internal negative control) rises more than the ENaC subunits")

cf=frac[frac.disease=="cystic fibrosis"]; nm=frac[frac.disease=="normal"]
for i,ct in enumerate(CTS):
    for j,(sub,c) in enumerate([(nm,"#4C72B0"),(cf,"#C44E52")]):
        jx=np.random.default_rng(3).normal(i+(j-0.5)*0.26,0.035,len(sub))
        ax[1].scatter(jx, sub[ct]*100, s=40, color=c, edgecolor="k", lw=.3)
        ax[1].hlines(sub[ct].median()*100, i+(j-0.5)*0.26-0.1, i+(j-0.5)*0.26+0.1, color=c, lw=2.5)
ax[1].set_xticks(np.arange(len(CTS))); ax[1].set_xticklabels(CTS)
ax[1].set_ylabel("% of epithelial cells per donor"); ax[1].set_yscale("symlog", linthresh=0.5)
ax[1].set_title("Epithelial composition differs almost completely between arms\n(blue normal n=9, red CF n=3): a dissociation and protocol artifact")
fig.suptitle("Cystic fibrosis vs normal carina of trachea, Census dataset 1ab4ebbc-18d6-4838-89c2-cdc5b10accfb", fontsize=11)
plt.tight_layout(); plt.show()
print(piv.round(2).to_string()); print(); print(pp.round(3).to_string())
