# iter10: Deliverable figure: ionocyte share of cells vs ionocyte share of CFTR UMIs, per donor

import numpy as np, pandas as pd, matplotlib.pyplot as plt
from scipy.stats import spearmanr
P="/agent/jobs/ee66acd2-caef-43bf-91c6-fcf8ac164fd6/provenance/"
D=pd.read_csv(P+"per_donor_ionocyte_cftr_share_4datasets.csv")
rho,p=spearmanr(D.pct_iono,D.pct_cftr_iono)
rho2,p2=spearmanr(D.pct_iono,D.pct_cftr_iono_cap4k)
print(f"share-of-cells vs share-of-CFTR: raw rho={rho:.3f} p={p:.2g} | capped rho={rho2:.3f} p={p2:.2g}")
print("median OR non-CF raw %.1f capped %.1f ; CF raw %.1f capped %.1f"%(
 D[D.grp=='non-CF'].or_cftr.median(),D[D.grp=='non-CF'].or_cftr_cap4k.median(),
 D[D.grp=='CF'].or_cftr.median(),D[D.grp=='CF'].or_cftr_cap4k.median()))
print("ionocyte pct range %.2f-%.2f ; CFTR share range %.2f-%.2f"%(
 D.pct_iono.min(),D.pct_iono.max(),D.pct_cftr_iono.min(),D.pct_cftr_iono.max()))

f=np.logspace(-3,-0.9,200)
fig,ax=plt.subplots(figsize=(7.6,5.8))
for OR,c in [(5,"#cccccc"),(20,"#9ecae1"),(75,"#3182bd"),(240,"#08306b")]:
    ax.plot(100*f,100*OR*f/(OR*f+(1-f)),color=c,lw=1.3,zorder=1)
    ax.annotate(f"OR {OR}",(100*f[-1],100*OR*f[-1]/(OR*f[-1]+1-f[-1])),fontsize=7.5,color=c,va="center")
mk={"edc8d3fe (Deprez nasal/trachea)":"o"}
for lab,s in D.groupby("label"):
    cf=s.grp=="CF"
    ax.scatter(s.pct_iono[~cf],s.pct_cftr_iono[~cf],s=70,edgecolor="k",lw=.5,label=lab,zorder=3)
    ax.scatter(s.pct_iono[cf],s.pct_cftr_iono[cf],s=110,marker="D",color="#c44e52",
               edgecolor="k",lw=.8,label=None,zorder=4)
for _,r in D[D.grp=="CF"].iterrows():
    ax.annotate(r.donor,(r.pct_iono,r.pct_cftr_iono),fontsize=7.5,color="#c44e52",
                xytext=(5,-9),textcoords="offset points")
ax.set_xscale("log"); ax.set_xlabel("ionocytes, % of airway epithelial cells (log)")
ax.set_ylabel("ionocyte share of CFTR UMIs (%)")
ax.set_ylim(-3,103); ax.grid(alpha=.25)
ax.set_title("Per donor, 19 donors, 4 Census datasets (stable 2025-11-08)\n"
             "red diamonds = cystic fibrosis; grey curves = fixed per-donor CFTR odds ratio",fontsize=10)
ax.legend(fontsize=8,frameon=False,loc="lower right")
plt.tight_layout(); plt.show()
