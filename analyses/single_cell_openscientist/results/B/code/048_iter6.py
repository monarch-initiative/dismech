# iter6: Figure: tier breakdown of dismech cell-type coverage and top citation-weighted gaps

import pandas as pd, numpy as np
import matplotlib.pyplot as plt
ct = pd.read_csv("cell_type_coverage.csv"); gap = pd.read_csv("cell_type_gaps.csv")
order = ["A testable donor-level","B present, disease cells, no 3v3","C present, <1000 disease cells",
         "D absent, descendants only","E absent, ancestor only"]
cols = ["#1f6f8b","#4fa3a5","#c2a83e","#d98032","#b2473e"]
cmap = dict(zip(order, cols))
tab = ct.groupby("coverage_tier").agg(terms=("cl_id","size"), cites=("n_entries","sum")).reindex(order)

fig, axes = plt.subplots(1, 2, figsize=(14.5, 5.8), gridspec_kw={"width_ratios":[1, 1.45]})
ax = axes[0]; left_t = left_c = 0
for t in order:
    pt = 100*tab.loc[t,"terms"]/tab["terms"].sum(); pc = 100*tab.loc[t,"cites"]/tab["cites"].sum()
    ax.barh(1, pt, left=left_t, color=cmap[t], edgecolor="white")
    ax.barh(0, pc, left=left_c, color=cmap[t], edgecolor="white", label=t)
    if pt > 4.5: ax.text(left_t+pt/2, 1, f"{pt:.0f}%", ha="center", va="center", color="white", fontsize=10)
    if pc > 4.5: ax.text(left_c+pc/2, 0, f"{pc:.0f}%", ha="center", va="center", color="white", fontsize=10)
    left_t += pt; left_c += pc
ax.set_yticks([0,1]); ax.set_yticklabels(["Citations\n(11,378)","CL terms\n(684)"])
ax.set_xlabel("Percent"); ax.set_xlim(0,100); ax.set_title("Census support for dismech cell types")
ax.legend(fontsize=8, loc="upper center", bbox_to_anchor=(0.5,-0.16), ncol=2, frameon=False)

ax = axes[1]; g = gap.head(18).iloc[::-1]
ax.barh(range(len(g)), g["n_entries"], color=[cmap[t] for t in g["tier"]])
ax.set_yticks(range(len(g))); ax.set_yticklabels(g["dismech_label"], fontsize=9)
ax.set_xlabel("dismech disorder entries citing this cell type")
ax.set_title("Largest gaps: cell types with no testable\ndisease-vs-normal comparison in Census")
for i,(n,tc) in enumerate(zip(g["n_entries"], g["total_cells"])):
    ax.text(n+3, i, f"{int(tc):,} cells", va="center", fontsize=8, color="#444")
ax.set_xlim(0, gap["n_entries"].max()*1.38)
plt.tight_layout(); plt.show()
