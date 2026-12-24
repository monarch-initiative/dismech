# iter5: CF2 control: ENaC subunits normalized to EPCAM

import pandas as pd, numpy as np, math
from scipy.stats import mannwhitneyu
import matplotlib.pyplot as plt
BASE = "/agent/jobs/a451ba9b-b601-4233-bd55-bb0664f17748/provenance"
d = pd.read_parquet(BASE+"/cf_epi_pb.parquet")
cf=d[d.disease=="cystic fibrosis"]; nm=d[d.disease=="normal"]
print("MW floor 3v9 two-sided:", round(2/math.comb(12,3),4))
rows=[]
for g in ["SCNN1A","SCNN1B","SCNN1G","CFTR"]:
    rc=(cf[g]/cf.EPCAM).to_numpy(); rn=(nm[g]/nm.EPCAM).to_numpy()
    rows.append(dict(gene=g, ratio_cf=np.median(rc), ratio_nm=np.median(rn),
                     log2FC=np.log2(np.median(rc)/np.median(rn)),
                     p=mannwhitneyu(rc,rn,alternative="two-sided").pvalue))
rr=pd.DataFrame(rows); print(rr.round(4).to_string())
rr.to_csv(BASE+"/cf2_epcam_norm.csv",index=False)

fig,ax=plt.subplots(1,2,figsize=(10,4))
for i,(lab,sub,c) in enumerate([("normal",nm,"#4C72B0"),("CF",cf,"#C44E52")]):
    j=np.random.default_rng(2).normal(i,.06,len(sub))
    ax[0].scatter(j,sub.EPCAM,color=c,s=55,edgecolor="k",lw=.4); ax[0].hlines(sub.EPCAM.median(),i-.22,i+.22,color=c,lw=3)
    ax[1].scatter(j,sub.SCNN1A/sub.EPCAM,color=c,s=55,edgecolor="k",lw=.4); ax[1].hlines((sub.SCNN1A/sub.EPCAM).median(),i-.22,i+.22,color=c,lw=3)
for a in ax: a.set_xticks([0,1]); a.set_xticklabels(["normal\nn=9","CF\nn=3"]); a.set_ylim(bottom=0)
ax[0].set_title("EPCAM CPM, log2FC +0.84, p=0.018"); ax[0].set_ylabel("CPM")
ax[1].set_title(f"SCNN1A / EPCAM, log2FC {rr.loc[0,'log2FC']:+.2f}, p={rr.loc[0,'p']:.3f}")
fig.suptitle("CF2 control: the SCNN1A rise matches a global rise in epithelial transcript content")
plt.tight_layout(); plt.show()
