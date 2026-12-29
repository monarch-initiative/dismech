# iter3: UC2 per-donor figure: colonocyte pseudobulk CPM across healthy, non-inflamed and inflamed

import pandas as pd, numpy as np, matplotlib.pyplot as plt
BASE = "/agent/jobs/a451ba9b-b601-4233-bd55-bb0664f17748/provenance"
pb = pd.read_parquet(BASE+"/uc2_pb.parquet")
GENES = ["HMGCS2","ACADS","SLC16A1","CPT1A","SLC16A3"]
order = ["healthy","UC non-inflamed","UC inflamed"]
cols = {"healthy":"#4C78A8","UC non-inflamed":"#F2A93B","UC inflamed":"#E45756"}
pb["batch"] = pb.donor.str[0]
fig, axes = plt.subplots(1,5, figsize=(13,3.4), sharex=True)
for ax,g in zip(axes,GENES):
    for bt in ["A","B","C"]:
        s = pb[pb.batch==bt].set_index("arm").reindex(order)
        ax.plot(range(3), s[g+"_cpm"].values, color="0.75", lw=1, zorder=1)
    for i,arm in enumerate(order):
        y = pb.loc[pb.arm==arm, g+"_cpm"].values
        ax.scatter([i]*len(y), y, s=46, color=cols[arm], edgecolor="white", linewidth=.7, zorder=3)
    ax.set_xticks(range(3)); ax.set_xticklabels(["healthy\n(n=3)","UC non-\ninflamed (n=3)","UC\ninflamed (n=3)"], fontsize=7.5)
    ax.set_title(g, fontsize=10); ax.set_yscale("log")
    ax.spines[["top","right"]].set_visible(False)
axes[0].set_ylabel("colonocyte pseudobulk CPM")
fig.suptitle("UC2: butyrate oxidation and ketogenesis in colonocytes, dataset 19053a82 (colonic epithelium arm)\n"
             "grey lines join samples from the same processing batch; HMGCS2 log2FC = -4.44, Mann-Whitney p = 0.024", fontsize=9.5)
plt.tight_layout(rect=[0,0,1,0.86]); plt.show()
