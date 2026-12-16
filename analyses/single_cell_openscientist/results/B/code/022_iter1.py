# iter1: Coverage summary figure: cell types, disease cells, donor balance, disease funnel

import pandas as pd, numpy as np, matplotlib.pyplot as plt
ct = pd.read_csv("cell_type_coverage.csv"); dz = pd.read_csv("disease_coverage.csv")
ds_in = pd.read_csv(data_files[1]["path"], sep="\t")
fig, ax = plt.subplots(2,2, figsize=(14,9))

a=ax[0,0]
cov = [ct.in_census_exact.sum(), (~ct.in_census_exact).sum()]
ent = [ct.loc[ct.in_census_exact,"n_entries"].sum(), ct.loc[~ct.in_census_exact,"n_entries"].sum()]
x=np.arange(2); w=0.35
a.bar(x-w/2, [cov[0]/sum(cov)*100, ent[0]/sum(ent)*100], w, label="present in Census", color="#3b7dd8")
a.bar(x+w/2, [cov[1]/sum(cov)*100, ent[1]/sum(ent)*100], w, label="absent as exact CL term", color="#d8873b")
a.set_xticks(x); a.set_xticklabels(["CL terms (n=684)","dismech citations (n=%d)"%sum(ent)])
a.set_ylabel("percent"); a.set_title("Cell-type coverage in Census 2025-11-08"); a.legend(fontsize=8)
for i,(p,q) in enumerate(zip([cov[0]/sum(cov)*100, ent[0]/sum(ent)*100],[cov[1]/sum(cov)*100, ent[1]/sum(ent)*100])):
    a.text(i-w/2,p+1,"%.0f%%"%p,ha="center",fontsize=9); a.text(i+w/2,q+1,"%.0f%%"%q,ha="center",fontsize=9)

a=ax[0,1]
present = ct[ct.in_census_exact]
a.scatter(present.total_cells.clip(lower=1), present.disease_cells.clip(lower=1)+1,
          s=6+present.n_entries/3, alpha=.5, color="#3b7dd8")
a.set_xscale("log"); a.set_yscale("log")
a.set_xlabel("total primary cells in Census"); a.set_ylabel("cells from non-normal donors + 1")
a.set_title("Disease-state cells per dismech cell type (435 present terms)")
a.axhline(1000, ls="--", c="grey", lw=.8); a.text(2, 1300, "1,000 disease cells", fontsize=8, color="grey")

a=ax[1,0]
top = dz.sort_values("total_dis_donors_balanced", ascending=False).head(18)[::-1]
a.barh(top.census_label, top.total_dis_donors_balanced, color="#3b7dd8", label="disease donors")
a.barh(top.census_label, -top.total_norm_donors_balanced, color="#8fa3bf", label="normal donors")
a.axvline(0, c="k", lw=.8); a.set_xlabel("donors in datasets with >= 3 per arm")
a.set_title("Within-dataset disease vs normal donor balance"); a.tick_params(labelsize=8); a.legend(fontsize=8)

a=ax[1,1]
labels=["dismech MONDO ids\n(n=%d)"%ds_in.mondo_id.nunique(), "matched in Census\n(n=88)", "3 vs 3 donors\nfeasible (n=53)"]
vals=[ds_in.mondo_id.nunique(), 88, 53]
a.bar(labels, vals, color=["#c9c9c9","#3b7dd8","#1f4e96"])
a.set_yscale("log"); a.set_ylabel("count (log)")
for i,v in enumerate(vals): a.text(i, v*1.15, str(v), ha="center", fontsize=10)
a.set_title("Disease coverage funnel")
plt.suptitle("dismech coverage in CELLxGENE Census 2025-11-08 (Homo sapiens, is_primary_data, 96.6M cells)")
plt.tight_layout(); plt.show()
