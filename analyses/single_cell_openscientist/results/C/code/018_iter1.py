# iter1: UC1: per-donor goblet cell share of colonic epithelium, UC vs normal (10x 3' v2 arm)

import pandas as pd, numpy as np
from scipy.stats import mannwhitneyu
import matplotlib.pyplot as plt
BASE = "/agent/jobs/a451ba9b-b601-4233-bd55-bb0664f17748/provenance"
uc = pd.read_parquet(BASE+"/obs_uc_colon.parquet")
for c in ["cell_type_ontology_term_id","disease","assay","donor_id"]:
    uc[c]=uc[c].astype(str)
EPI = ["CL:1000347","CL:0009010","CL:0019031","CL:4030026","CL:0002250","CL:0009080","CL:0000164","CL:0000510","CL:0000584"]
GOB = ["CL:0019031"]
d = uc[(uc.assay=="10x 3' v2") & (uc.cell_type_ontology_term_id.isin(EPI))]
tab = d.groupby(["donor_id","disease"]).agg(epi=("soma_joinid","size"),
      gob=("cell_type_ontology_term_id", lambda s: s.isin(GOB).sum())).reset_index()
tab["share"]=tab.gob/tab.epi
tab = tab[tab.epi>=50]
print(tab.sort_values(["disease","share"]).to_string())
a = tab[tab.disease=="ulcerative colitis"]["share"].values
b = tab[tab.disease=="normal"]["share"].values
U,p = mannwhitneyu(a,b,alternative="two-sided")
print(f"\nUC n={len(a)} median={np.median(a):.4f} | normal n={len(b)} median={np.median(b):.4f}")
print(f"fold change of medians = {np.median(a)/np.median(b):.3f}  U={U} p={p:.4g}")
tab.to_parquet(BASE+"/uc1_goblet.parquet")

fig,ax=plt.subplots(figsize=(4.2,4))
for i,(g,lab) in enumerate([("normal","Normal"),("ulcerative colitis","UC")]):
    y=tab[tab.disease==g]["share"].values
    x=np.random.default_rng(0).normal(i,0.07,len(y))
    ax.scatter(x,y,s=28,alpha=.8,color=["#4C78A8","#E45756"][i],edgecolor="white",linewidth=.6)
    ax.hlines(np.median(y),i-0.22,i+0.22,color="black",lw=2)
ax.set_xticks([0,1]); ax.set_xticklabels([f"Normal\n(n={len(b)})",f"UC\n(n={len(a)})"])
ax.set_ylabel("Goblet cell share of colonic epithelium")
ax.set_title(f"UC1: goblet share per donor\nMann-Whitney p = {p:.3g}", fontsize=10)
ax.spines[["top","right"]].set_visible(False)
plt.tight_layout(); plt.show()
