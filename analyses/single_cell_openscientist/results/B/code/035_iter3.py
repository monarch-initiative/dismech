# iter3: Rare-disease gap, entry coverage tiers, and MONDO distance distribution

import pandas as pd, numpy as np, matplotlib.pyplot as plt, json, os
os.chdir("/agent/jobs/f1aa4f7b-b25f-4685-9f40-d91b984f4976/provenance")
A = pd.read_parquet("mondo_unmatched_resolution.parquet")
ds_in = pd.read_csv(data_files[1]["path"], sep="\t"); tiers=json.load(open("tiers.json"))
rare=set(json.load(open("mondo_rare.json")))
fig, ax = plt.subplots(1,3, figsize=(16.5,5.5))

a=ax[0]
cats=["rare (MONDO rare subset)\nn=3,946","not flagged rare\nn=619"]
vals=[1.32, 5.82]
a.bar(cats, vals, color=["#d8873b","#3b7dd8"])
for i,v in enumerate(vals): a.text(i, v+0.15, "%.2f%%"%v, ha="center", fontsize=11)
a.set_ylabel("% present in Census single-cell data"); a.set_ylim(0,7)
a.set_title("Rare dismech diseases are 4.4x less likely\nto appear in Census (Fisher OR 0.22, p = 1.4e-10)")
a.tick_params(labelsize=9)

a=ax[1]
ks=list(tiers.keys()); vs=[tiers[k] for k in ks]
cols=["#1f4e96","#3b7dd8","#9db8dd","#d9d9d9"]
left=0
for k,v,c in zip(ks,vs,cols):
    a.barh([0], [v], left=left, color=c, label="%s: %d (%.1f%%)"%(k,v,100*v/4584))
    left+=v
a.set_yticks([]); a.set_xlabel("dismech entries (total 4,584)")
a.set_title("How close a Census disease term gets to each dismech entry")
a.legend(fontsize=8, loc="lower center", bbox_to_anchor=(0.5,-0.45), ncol=2)

a=ax[2]
d = A[A.distance>0].distance.value_counts().sort_index()
a.bar(d.index.astype(int), d.values, color="#3b7dd8")
a.set_xlabel("is_a steps from dismech term to nearest Census disease")
a.set_ylabel("dismech diseases"); a.set_title("Ontological distance to the nearest\nCensus-annotated disease (n = 1,145)")
for x,y in zip(d.index.astype(int), d.values): a.text(x, y+6, str(y), ha="center", fontsize=8)
plt.tight_layout(); plt.show()
