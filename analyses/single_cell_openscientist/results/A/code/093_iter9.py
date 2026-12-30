# iter9: Depth-matched (4000 UMI cap) CFTR CP10k, CF vs normal carina, same dataset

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
CAP=4000.0
pr=np.minimum(1.0,CAP/np.maximum(dep,1))
rng=np.random.default_rng(7)
# only cells with depth >= CAP are informative for matching; keep all, downsample those above
groups=[(cl,dis,don,np.asarray(ix)) for (cl,dis,don),ix in ob.groupby(["cls","disease","donor_id"]).groups.items()
        if cl!="other" and len(ix)>=20]
gi=gname.index("CFTR")
REP=60
res={}
for cl,dis,don,i in groups:
    newdep=np.minimum(dep[i],CAP)
    vals=[]
    for _ in range(REP):
        ds=rng.binomial(X[i,:].astype(int),pr[i][:,None])
        vals.append(1e4*ds.sum(0)/newdep.sum())
    res[(cl,dis,don)]=np.mean(vals,axis=0)
rows=[{"cls":k[0],"disease":k[1],"donor":k[2],**{g+"_cp10k_ds":v[j] for j,g in enumerate(gname)}} for k,v in res.items()]
Dd=pd.DataFrame(rows); Dd.to_csv(P+"carina_within_study_downsampled.csv",index=False)
for cl in ["basal/suprabasal","club","secretory/goblet"]:
    s=Dd[Dd.cls==cl]
    cf=s[s.disease=="cystic fibrosis"]["CFTR_cp10k_ds"].values
    nm=s[s.disease=="normal"]["CFTR_cp10k_ds"].values
    u,p=mannwhitneyu(cf,nm,alternative="greater")
    print(f"{cl:18s} CF n={len(cf)} med={np.median(cf):.3f} rng={cf.min():.3f}-{cf.max():.3f} | "
          f"norm n={len(nm)} med={np.median(nm):.3f} rng={nm.min():.3f}-{nm.max():.3f} | "
          f"ratio={np.median(cf)/np.median(nm):.2f} p={p:.4f} sep={cf.min()>nm.max()}")
