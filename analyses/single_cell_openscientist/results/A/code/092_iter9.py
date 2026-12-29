# iter9: Specificity control: CF vs normal carina fold change for all 13 panel genes per cell class

import numpy as np, pandas as pd
from scipy.stats import mannwhitneyu
P="/agent/jobs/ee66acd2-caef-43bf-91c6-fcf8ac164fd6/provenance/"
ob=pd.read_parquet(P+"carina_all_obs.parquet").reset_index(drop=True)
X=np.load(P+"carina_all_X.npy")
gname=list(pd.read_parquet(P+"panel_var_cf.parquet").feature_name)
keep=ob.soma_joinid.values<=26055784; ob=ob[keep].reset_index(drop=True); X=X[keep]
def cls(ct):
    if ct=="ionocyte": return "ionocyte"
    if ct=="club cell": return "club"
    if "goblet" in ct or ct=="secretory cell": return "secretory/goblet"
    if "basal" in ct or "suprabasal" in ct: return "basal/suprabasal"
    return "other"
ob["cls"]=[cls(c) for c in ob.cell_type.astype(str)]
dep=ob.raw_sum.values.astype(float)

# all 13 genes: CF vs normal ratio of donor-median CP10k, per class (specificity control)
out=[]
for cl in ["basal/suprabasal","club","secretory/goblet"]:
    sub=ob.cls.values==cl
    recs={}
    for (dis,don),idx in ob[sub].groupby(["disease","donor_id"]).groups.items():
        i=np.asarray(idx)
        if len(i)<20: continue
        recs.setdefault(dis,[]).append(1e4*X[i].sum(0)/dep[i].sum())
    cf=np.array(recs["cystic fibrosis"]); nm=np.array(recs["normal"])
    for j,gn in enumerate(gname):
        u,p=mannwhitneyu(cf[:,j],nm[:,j],alternative="greater")
        out.append({"cls":cl,"gene":gn,"n_cf":len(cf),"n_norm":len(nm),
                    "cf_med":np.median(cf[:,j]),"norm_med":np.median(nm[:,j]),
                    "ratio":(np.median(cf[:,j])+1e-6)/(np.median(nm[:,j])+1e-6),
                    "p_one_sided":p,"sep":float((cf[:,j].min()>nm[:,j].max()))})
R=pd.DataFrame(out); R.to_csv(P+"carina_within_study_gene_cf_vs_normal.csv",index=False)
print(R.pivot(index="gene",columns="cls",values="ratio").round(2).to_string())
print()
print(R[R.gene=="CFTR"][["cls","cf_med","norm_med","ratio","p_one_sided","sep"]].to_string(index=False))
