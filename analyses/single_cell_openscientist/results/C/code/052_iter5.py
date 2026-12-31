# iter5: CF2 donor-level test of SCNN1A/B/G with depth controls

import pandas as pd, numpy as np
from scipy.stats import mannwhitneyu, spearmanr
import matplotlib.pyplot as plt
BASE = "/agent/jobs/a451ba9b-b601-4233-bd55-bb0664f17748/provenance"
d = pd.read_parquet(BASE+"/cf_epi_pb.parquet")
GEN=["SCNN1A","SCNN1B","SCNN1G","CFTR","SCGB1A1","MUC5AC","MUC5B","FOXI1","EPCAM"]
cf = d[d.disease=="cystic fibrosis"]; nm = d[d.disease=="normal"]
rows=[]
for g in GEN:
    a,b = cf[g].to_numpy(), nm[g].to_numpy()
    p = mannwhitneyu(a,b,alternative="two-sided").pvalue
    l2 = np.log2((np.median(a)+1)/(np.median(b)+1))
    rho,pr = spearmanr(nm["mednnz"], nm[g])           # depth sensitivity within the normal arm
    rows.append(dict(gene=g, cf_med=np.median(a), nm_med=np.median(b), log2FC=l2, p=p,
                     depth_rho_in_normals=rho, depth_p=pr))
r = pd.DataFrame(rows)
print(r.round(3).to_string())
# depth control: compare CF against only the 3 deepest normal donors
deep = nm.nlargest(3,"mednnz")
print("\ndeepest 3 normals:", deep.donor_id.tolist(), deep.mednnz.round(0).tolist())
for g in ["SCNN1A","SCNN1B","SCNN1G"]:
    print(g, "CF", np.round(cf[g].median(),1), "deep-normals", np.round(deep[g].median(),1),
          "log2FC", round(np.log2((cf[g].median()+1)/(deep[g].median()+1)),2))
r.to_csv(BASE+"/cf2_res.csv", index=False)

fig,axes=plt.subplots(1,4,figsize=(15,4))
for ax,g in zip(axes,["SCNN1A","SCNN1B","SCNN1G","CFTR"]):
    for i,(lab,sub,c) in enumerate([("normal",nm,"#4C72B0"),("CF",cf,"#C44E52")]):
        x=np.random.default_rng(1).normal(i,0.06,len(sub))
        ax.scatter(x,sub[g],color=c,s=55,zorder=3,edgecolor="k",linewidth=.4)
        ax.hlines(sub[g].median(),i-.22,i+.22,color=c,lw=3)
    ax.set_xticks([0,1]); ax.set_xticklabels(["normal\nn=9","CF\nn=3"])
    pv=float(r.loc[r.gene==g,"p"].iloc[0]); fc=float(r.loc[r.gene==g,"log2FC"].iloc[0])
    ax.set_title(f"{g}\nlog2FC {fc:+.2f}, p={pv:.3f}"); ax.set_ylabel("pseudobulk CPM"); ax.set_ylim(bottom=0)
axes[0].text(0.02,0.97,"CF arm is 10x v3, normal arm 10x v2",transform=axes[0].transAxes,
             fontsize=8,va="top",style="italic")
fig.suptitle("CF2: ENaC subunits in carina-of-trachea airway epithelium, per donor (dataset 1ab4ebbc)")
plt.tight_layout(); plt.show()
