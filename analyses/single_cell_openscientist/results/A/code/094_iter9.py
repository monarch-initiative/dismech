# iter9: Within-study CF vs normal carina: depth-matched CFTR and panel-normalised CFTR, per donor

import numpy as np, pandas as pd, matplotlib.pyplot as plt
from scipy.stats import mannwhitneyu
P="/agent/jobs/ee66acd2-caef-43bf-91c6-fcf8ac164fd6/provenance/"
Dd=pd.read_csv(P+"carina_within_study_downsampled.csv")
norm_genes=["SLC12A2","KCNQ1","ANO1","SCNN1A","SCNN1B","SCNN1G","KCNN4","ATP12A"]
Dd["panel_ref"]=Dd[[g+"_cp10k_ds" for g in norm_genes]].sum(1)
Dd["cftr_rel"]=Dd["CFTR_cp10k_ds"]/Dd["panel_ref"]
Dd.to_csv(P+"carina_within_study_downsampled.csv",index=False)
summ=[]
for cl in ["basal/suprabasal","club","secretory/goblet"]:
    s=Dd[Dd.cls==cl]
    cf=s[s.disease=="cystic fibrosis"]; nm=s[s.disease=="normal"]
    for col,lab in [("CFTR_cp10k_ds","CFTR CP10k (depth-matched)"),("cftr_rel","CFTR / 8-gene panel reference")]:
        u,p=mannwhitneyu(cf[col],nm[col],alternative="greater")
        rb=2*u/(len(cf)*len(nm))-1
        summ.append({"cls":cl,"metric":lab,"n_cf":len(cf),"n_norm":len(nm),
                     "cf_median":cf[col].median(),"norm_median":nm[col].median(),
                     "ratio":cf[col].median()/nm[col].median(),"p_one_sided":p,
                     "rank_biserial":rb,"perfect_sep":bool(cf[col].min()>nm[col].max())})
S=pd.DataFrame(summ); S.to_csv(P+"carina_within_study_cf_vs_normal_tests.csv",index=False)
print(S.round(4).to_string(index=False))

fig,ax=plt.subplots(1,2,figsize=(11,4.2))
for k,(col,ttl) in enumerate([("CFTR_cp10k_ds","CFTR CP10k, all cells capped at 4,000 UMI"),
                              ("cftr_rel","CFTR relative to an 8-gene panel reference")]):
    for xi,cl in enumerate(["basal/suprabasal","club","secretory/goblet"]):
        s=Dd[Dd.cls==cl]
        for dis,c,off in [("normal","#4878a8",-0.14),("cystic fibrosis","#c44e52",0.14)]:
            y=s[s.disease==dis][col].values
            ax[k].scatter(np.full(len(y),xi+off)+np.linspace(-.04,.04,len(y)),y,
                          color=c,s=42,edgecolor="k",linewidth=.4,
                          label=dis if xi==0 else None,zorder=3)
            ax[k].hlines(np.median(y),xi+off-0.09,xi+off+0.09,color=c,linewidth=2.2,zorder=4)
    ax[k].set_xticks(range(3)); ax[k].set_xticklabels(["basal/\nsuprabasal","club","secretory/\ngoblet"])
    ax[k].set_title(ttl,fontsize=10); ax[k].set_yscale("log"); ax[k].grid(alpha=.25,axis="y")
ax[0].set_ylabel("CFTR CP10k"); ax[1].set_ylabel("ratio"); ax[0].legend(fontsize=8,frameon=False)
fig.suptitle("Within one Census dataset (1ab4ebbc, carina of trachea): 3 CF donors vs 9 normal donors",fontsize=11)
plt.tight_layout(); plt.show()
