# iter2: Confounding scatter, cell-type x disease testability heatmap, and the analysability funnel

import pandas as pd, numpy as np, matplotlib.pyplot as plt, os
os.chdir("/agent/jobs/f1aa4f7b-b25f-4685-9f40-d91b984f4976/provenance")
C = pd.read_parquet("confound_check.parquet"); best = pd.read_parquet("best_assay_matched.parquet")
pairs = pd.read_parquet("testable_pairs.parquet")
ct_in = pd.read_csv(data_files[0]["path"], sep="\t"); lab_dz = pd.read_parquet("lab_dz.parquet")
labmap=dict(zip(lab_dz.ontology_term_id, lab_dz.label)); ctlab=dict(zip(ct_in.cl_id, ct_in.label))

fig, ax = plt.subplots(1,3, figsize=(17,6.5))
a=ax[0]
a.scatter(C.assay_cramersV, C.sex_gap, s=18+np.log1p(C.dis_cells), alpha=.6,
          c=np.where(C.clean_3v3, "#3b7dd8", "#d8873b"))
a.axvline(0.3, ls="--", c="grey", lw=.8); a.axhline(0.3, ls="--", c="grey", lw=.8)
a.set_xlabel("assay imbalance between arms (Cramer's V)"); a.set_ylabel("|female fraction difference|")
a.set_title("Confounding in 106 qualifying\n(disease, dataset) pairs")
a.text(0.32, 0.92, "assay imbalanced", fontsize=8, color="grey")

a=ax[1]
P = pairs[pairs.dismech_cited].copy()
P["dz"]=P.c.map(labmap); P["ct"]=P.cell_type_ontology_term_id.map(ctlab)
topdz = P.dz.value_counts().head(12).index
topct = P[P.dz.isin(topdz)].ct.value_counts().head(20).index
M = pd.crosstab(P[P.dz.isin(topdz)&P.ct.isin(topct)].ct, P[P.dz.isin(topdz)&P.ct.isin(topct)].dz)
M = M.reindex(index=topct, columns=topdz).fillna(0)
im = a.imshow(M.values, cmap="Blues", aspect="auto", vmin=0, vmax=M.values.max())
a.set_xticks(range(len(topdz))); a.set_xticklabels(topdz, rotation=60, ha="right", fontsize=7)
a.set_yticks(range(len(topct))); a.set_yticklabels(topct, fontsize=7)
a.set_title("Datasets supporting a 3v3 comparison\nper dismech cell type x disease")
plt.colorbar(im, ax=a, fraction=.04, label="n datasets")

a=ax[2]
funnel = ["dismech MONDO\nids (4,565)","in Census\nsingle cell (88)",">=3 donors/arm\nin a dataset (53)","assay-matched\n3v3 (51)"]
vals=[4565, 88, 53, 51]
a.bar(funnel, vals, color=["#c9c9c9","#9db8dd","#3b7dd8","#1f4e96"])
a.set_yscale("log"); a.set_ylabel("count (log scale)")
for i,v in enumerate(vals): a.text(i, v*1.2, str(v), ha="center", fontsize=10)
a.tick_params(labelsize=8); a.set_title("From dismech disorders to analysable\ndesigns in Census 2025-11-08")
plt.tight_layout(); plt.show()
