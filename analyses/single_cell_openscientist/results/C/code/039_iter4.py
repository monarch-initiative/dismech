# iter4: UC3: per-cell-type P2RY14 test and combined figure

import pandas as pd, numpy as np, matplotlib.pyplot as plt
from scipy.stats import mannwhitneyu
BASE = "/agent/jobs/a451ba9b-b601-4233-bd55-bb0664f17748/provenance"
obs = pd.read_parquet(BASE+"/obs_uc_capped2.parquet")
M = np.load(BASE+"/ucc_mat.npy")
var = pd.read_parquet(BASE+"/var_genes.parquet").sort_values("soma_joinid").reset_index(drop=True)
obs["P2RY14"] = M[:, {g:i for i,g in enumerate(var.feature_name)}["P2RY14"]]
wm = obs[(obs.tissue=="colon") & (obs.assay=="10x 3' v2")]
out=[]
for ct in ["CL:0000669","CL:0000865","CL:0000057","CL:0000186","CL:0000097"]:
    s = wm[wm.cell_type_ontology_term_id==ct]
    g = s.groupby(["donor_id","disease"]).agg(n=("P2RY14","size"), P=("P2RY14","sum"), L=("lib","sum")).reset_index()
    g = g[g.n>=20]; g["cpm"]=g.P/g.L*1e6
    x=g.loc[g.disease=="ulcerative colitis","cpm"].values; y=g.loc[g.disease=="normal","cpm"].values
    if len(x)>=3 and len(y)>=3:
        U,p=mannwhitneyu(x,y,alternative="two-sided")
        out.append(dict(ct=s.cell_type.iloc[0], nUC=len(x), nN=len(y), medUC=np.median(x), medN=np.median(y),
                        log2FC=np.log2((np.median(x)+.1)/(np.median(y)+.1)), p=p))
    else:
        out.append(dict(ct=s.cell_type.iloc[0], nUC=len(x), nN=len(y), medUC=np.nan, medN=np.nan, log2FC=np.nan, p=np.nan))
print(pd.DataFrame(out).round(3).to_string())

don = pd.read_parquet(BASE+"/uc3_don.parquet")
d = don[(don.scheme=="whole mucosa")&(don.assay=="10x 3' v2")]
# figure: left = cell type of origin, right = per donor UC vs normal
ct = (obs.groupby("cell_type").apply(lambda s: pd.Series({"n":len(s),
        "cpm": s.P2RY14.sum()/s.lib.sum()*1e6, "pct": 100*(s.P2RY14>0).mean()}))
      .query("n>=150").sort_values("cpm", ascending=False).head(12))
fig,axes = plt.subplots(1,2, figsize=(11.5,4.2), gridspec_kw={"width_ratios":[1.5,1]})
ax=axes[0]
ax.barh(range(len(ct))[::-1], ct.cpm.values, color="#4C78A8")
ax.set_yticks(range(len(ct))[::-1]); ax.set_yticklabels([t[:42] for t in ct.index], fontsize=7.5)
ax.set_xlabel("P2RY14 pseudobulk CPM"); ax.set_title("Cell of origin in colon (all donors)", fontsize=10)
for i,(v,pc) in enumerate(zip(ct.cpm.values, ct.pct.values)): ax.text(v+2, len(ct)-1-i, f"{pc:.0f}% pos", va="center", fontsize=7)
ax.spines[["top","right"]].set_visible(False)
ax=axes[1]
for i,(grp,lab) in enumerate([("normal","Normal"),("ulcerative colitis","UC")]):
    y=d.loc[d.disease==grp,"P2RY14_cpm"].values
    ax.scatter(np.random.default_rng(1).normal(i,0.06,len(y)), y, s=46,
               color=["#4C78A8","#E45756"][i], edgecolor="white", linewidth=.7)
    ax.hlines(np.median(y), i-.22, i+.22, color="black", lw=2)
ax.set_xticks([0,1]); ax.set_xticklabels([f"Normal\n(n=6)","UC\n(n=5)"])
ax.set_ylabel("whole-mucosa P2RY14 CPM\n(composition-corrected)")
ax.set_title("UC3: no increase in UC\nlog2FC = 0.05, p = 0.79", fontsize=10)
ax.spines[["top","right"]].set_visible(False)
fig.suptitle("UC3: P2RY14 in colonic mucosa, dataset 19053a82, 10x 3' v2 whole-mucosa arm. No eosinophil is annotated in this dataset.", fontsize=9)
plt.tight_layout(rect=[0,0,1,0.93]); plt.show()
