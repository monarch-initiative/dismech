# iter6: Tier figure: Census support for dismech cell types and the largest citation-weighted gaps

import pandas as pd, numpy as np, json
import matplotlib.pyplot as plt

ct = pd.read_csv("cell_type_coverage.csv")
dz = pd.read_csv("disease_coverage.csv")
mn = pd.read_parquet("mondo_names.parquet")
gap = pd.read_csv("cell_type_gaps.csv")

for c in ["n_testable_triples","disease_cells","census_descendant_cells","nearest_census_ancestor_cells"]:
    ct[c] = ct[c].fillna(0)
def tier(r):
    if r["n_testable_triples"] > 0: return "A testable donor-level"
    if r["in_census_exact"] and r["disease_cells"] >= 1000: return "B present, disease cells, no 3v3"
    if r["in_census_exact"]: return "C present, <1000 disease cells"
    if r["census_descendant_cells"] > 0: return "D absent, descendants only"
    if r["nearest_census_ancestor_cells"] > 0: return "E absent, ancestor only"
    return "F unresolvable"
ct["coverage_tier"] = ct.apply(tier, axis=1)
ct.to_csv("cell_type_coverage.csv", index=False)

# repair missing MONDO labels in the disease artifact
dz["census_label"] = dz.apply(lambda r: mn.loc[r["mondo_id"],"mondo_name"]
                              if pd.isna(r["census_label"]) and r["mondo_id"] in mn.index
                              else r["census_label"], axis=1)
dz["dismech_label"] = dz["dismech_label"].fillna(dz["census_label"])
dz.to_csv("disease_coverage.csv", index=False)
print(dz.loc[dz["mondo_id"].isin(["MONDO:0008114","MONDO:0004981","MONDO:0005452","MONDO:0005351"]),
             ["mondo_id","census_label","best_detectable_d_bonferroni20k"]].to_string(index=False))

order = ["A testable donor-level","B present, disease cells, no 3v3","C present, <1000 disease cells",
         "D absent, descendants only","E absent, ancestor only"]
cols = ["#1f6f8b","#4fa3a5","#c2a83e","#d98032","#b2473e"]
tab = ct.groupby("coverage_tier").agg(terms=("cl_id","size"), cites=("n_entries","sum")).reindex(order)

fig, axes = plt.subplots(1, 2, figsize=(14, 5.6), gridspec_kw={"width_ratios":[1, 1.5]})
ax = axes[0]
left_t = left_c = 0
for t, col in zip(order, cols):
    pt = 100*tab.loc[t,"terms"]/tab["terms"].sum()
    pc = 100*tab.loc[t,"cites"]/tab["cites"].sum()
    ax.barh(1, pt, left=left_t, color=col, edgecolor="white")
    ax.barh(0, pc, left=left_c, color=col, edgecolor="white", label=t)
    if pt > 4: ax.text(left_t+pt/2, 1, f"{pt:.0f}%", ha="center", va="center", color="white", fontsize=10)
    if pc > 4: ax.text(left_c+pc/2, 0, f"{pc:.0f}%", ha="center", va="center", color="white", fontsize=10)
    left_t += pt; left_c += pc
ax.set_yticks([0,1]); ax.set_yticklabels(["Citations\n(11,378)","CL terms\n(684)"])
ax.set_xlabel("Percent"); ax.set_xlim(0,100)
ax.set_title("Census support for dismech cell types")
ax.legend(fontsize=8, loc="upper center", bbox_to_anchor=(0.5,-0.18), ncol=2, frameon=False)

ax = axes[1]
g = gap.head(18).iloc[::-1]
cmap = dict(zip(order, cols))
ax.barh(range(len(g)), g["n_entries"], color=[cmap[t] for t in g["coverage_tier"] if False] or [cmap[t] for t in g["tier"]])
ax.set_yticks(range(len(g))); ax.set_yticklabels(g["dismech_label"], fontsize=9)
ax.set_xlabel("dismech disorder entries citing this cell type")
ax.set_title("Largest coverage gaps: cell types with no testable\ndisease-vs-normal comparison in Census")
for i, (n, tc) in enumerate(zip(g["n_entries"], g["total_cells"])):
    ax.text(n+3, i, f"{int(tc):,} cells", va="center", fontsize=8, color="#444")
ax.set_xlim(0, gap["n_entries"].max()*1.35)
plt.tight_layout()
plt.show()
