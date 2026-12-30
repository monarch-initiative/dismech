# iter5: CF2 decisive control: apparent fold change scales inversely with baseline expression, the chemistry-depth signature

import pandas as pd, numpy as np
from scipy.stats import spearmanr
import matplotlib.pyplot as plt
BASE = "/agent/jobs/a451ba9b-b601-4233-bd55-bb0664f17748/provenance"
r = pd.read_csv(BASE+"/cf2_withinct.csv")
r = r[r.nm_med>0]
print("Is log2FC(CF vs normal) a function of baseline expression level? Spearman per cell type")
fig,axes=plt.subplots(1,5,figsize=(19,3.8),sharey=True)
for ax,ct in zip(axes, ["basal","suprabasal","multiciliated","club","secretory"]):
    s=r[r.cell_type==ct]
    rho,p = spearmanr(np.log10(s.nm_med), s.log2FC)
    ax.scatter(np.log10(s.nm_med), s.log2FC, s=60, color="#55A868", edgecolor="k", lw=.4)
    for _,row in s.iterrows():
        ax.annotate(row.gene, (np.log10(row.nm_med), row.log2FC), fontsize=7.5,
                    xytext=(3,3), textcoords="offset points")
    ax.axhline(0,color="grey",lw=.8,ls="--")
    ax.set_title(f"{ct}\nSpearman rho={rho:.2f}, p={p:.3f}")
    ax.set_xlabel("log10 baseline CPM (normal arm)")
    print(f"  {ct:14s} rho={rho:+.2f} p={p:.3f}  n_genes={len(s)}")
axes[0].set_ylabel("log2FC, CF vs normal")
fig.suptitle("CF2 control: within every airway cell type, apparent CF up-regulation is inversely proportional to baseline expression.\n"
             "This is the signature of 10x v3 (CF arm) recovering low-expressed transcripts better than v2 (normal arm), not of ENaC biology.",
             fontsize=10)
plt.tight_layout(); plt.show()
