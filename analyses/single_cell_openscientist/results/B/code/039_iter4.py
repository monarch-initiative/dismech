# iter4: Detectable effect sizes per disease and per testable triple

import pandas as pd, numpy as np, matplotlib.pyplot as plt, os
os.chdir("/agent/jobs/f1aa4f7b-b25f-4685-9f40-d91b984f4976/provenance")
bp = pd.read_parquet("power_by_disease.parquet"); tri = pd.read_parquet("testable_triples_power.parquet")
fig, ax = plt.subplots(1,2, figsize=(15,6.5))
a=ax[0]
b = bp.dropna(subset=["label"]).head(22).iloc[::-1]
y=np.arange(len(b))
a.barh(y-0.2, b.best_mdes_nom, 0.38, color="#3b7dd8", label="alpha = 0.05")
a.barh(y+0.2, b.best_mdes_bonf, 0.38, color="#1f4e96", label="alpha = 2.5e-6 (20k genes)")
a.set_yticks(y); a.set_yticklabels(b.label, fontsize=8)
a.axvline(0.8, ls="--", c="grey", lw=.9); a.text(0.82, 0.3, "large effect (d = 0.8)", fontsize=8, color="grey", rotation=90)
a.set_xlabel("smallest detectable Cohen's d at 80% power (donor-level pseudobulk)")
a.set_title("Only 5 of 53 diseases reach d <= 1.0 genome-wide")
a.legend(fontsize=8, loc="lower right")

a=ax[1]
a.scatter(tri.dis_donors, tri.mdes_d_bonferroni20k, s=10, alpha=.35, color="#3b7dd8")
a.set_xscale("log"); a.set_xlabel("disease donors in the triple (log)")
a.set_ylabel("detectable d, Bonferroni 20k")
a.axhline(1.0, ls="--", c="grey", lw=.9)
a.set_title("1,463 testable (disease, cell type, dataset) triples\nmedian detectable d = 2.99 genome-wide")
a.set_ylim(0,10)
plt.tight_layout(); plt.show()
