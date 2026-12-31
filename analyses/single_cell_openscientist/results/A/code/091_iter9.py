# iter9: Per-donor pseudobulk by cell class, CF vs normal carina of trachea, same Census dataset

import numpy as np, pandas as pd
from scipy.stats import mannwhitneyu
P="/agent/jobs/ee66acd2-caef-43bf-91c6-fcf8ac164fd6/provenance/"
ob=pd.read_parquet(P+"carina_all_obs.parquet").reset_index(drop=True)
X=np.load(P+"carina_all_X.npy")
pv=pd.read_parquet(P+"panel_var_cf.parquet")[["soma_joinid","feature_name"]]
gname=list(pv.feature_name)
keep=ob.soma_joinid.values<=26055784
ob=ob[keep].reset_index(drop=True); X=X[keep]

def cls(ct):
    if ct=="ionocyte": return "ionocyte"
    if ct=="club cell": return "club"
    if "goblet" in ct or ct=="secretory cell": return "secretory/goblet"
    if "basal" in ct or "suprabasal" in ct: return "basal/suprabasal"
    return "other"
ob["cls"]=[cls(c) for c in ob.cell_type.astype(str)]
print(pd.crosstab(ob.cls,ob.disease))
print(ob.groupby("disease").raw_sum.median())

rows=[]
for (dis,don,cl),idx in ob.groupby(["disease","donor_id","cls"]).groups.items():
    i=np.asarray(idx); n=len(i)
    if n<20 or cl=="other": continue
    dep=ob.raw_sum.values[i].sum()
    r={"disease":dis,"donor":don,"cls":cl,"n_cells":n,"median_depth":float(np.median(ob.raw_sum.values[i]))}
    for j,gn in enumerate(gname):
        r[gn+"_cp10k"]=1e4*X[i,j].sum()/dep
        r[gn+"_pct"]=100*(X[i,j]>0).mean()
    rows.append(r)
D=pd.DataFrame(rows)
D.to_csv(P+"carina_within_study_celltype_gene.csv",index=False)
print(D[["disease","donor","cls","n_cells","median_depth","CFTR_cp10k","CFTR_pct"]].sort_values(["cls","disease"]).to_string(index=False))
