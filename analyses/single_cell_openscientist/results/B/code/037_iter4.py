# iter4: Minimum detectable effect size per testable triple, robust noncentral-t solver

import pandas as pd, numpy as np, os
from scipy import stats
os.chdir("/agent/jobs/f1aa4f7b-b25f-4685-9f40-d91b984f4976/provenance")

def power_at(d, n1, n2, alpha):
    df = n1+n2-2; tc = stats.t.ppf(1-alpha/2, df); k = np.sqrt(1/n1+1/n2); nc = d/k
    p = stats.nct.sf(tc, df, nc)
    if not np.isfinite(p): p = 1.0 if nc > tc else 0.0
    return p
def mdes(n1, n2, alpha, target=0.80):
    if min(n1,n2) < 2: return np.nan
    lo, hi = 1e-3, 15.0
    if power_at(hi,n1,n2,alpha) < target: return np.nan
    for _ in range(60):
        mid=(lo+hi)/2
        if power_at(mid,n1,n2,alpha) < target: lo=mid
        else: hi=mid
    return hi

m = pd.read_parquet("obs_master.parquet")
ds_in = pd.read_csv(data_files[1]["path"], sep="\t"); dis=set(ds_in.mondo_id.dropna())
NORMAL="PATO:0000461"
mm = m.assign(c=m.disease_ontology_term_id.astype(str).str.split(" || ", regex=False)).explode("c")
dd = mm.groupby(["c","dataset_id","donor_id","cell_type_ontology_term_id"], observed=True)["n"].sum().reset_index()
dd = dd[dd.n>=10]
norm = dd[dd.c==NORMAL].groupby(["dataset_id","cell_type_ontology_term_id"], observed=True)["donor_id"].nunique()
tri = dd[dd.c.isin(dis)].groupby(["c","dataset_id","cell_type_ontology_term_id"], observed=True).agg(
    dis_donors=("donor_id","nunique"), dis_cells=("n","sum")).reset_index()
tri["norm_donors"]=pd.MultiIndex.from_frame(tri[["dataset_id","cell_type_ontology_term_id"]]).map(norm).fillna(0).astype(int)
tri = tri[(tri.dis_donors>=3)&(tri.norm_donors>=3)].copy()
AB = 0.05/20000; cache={}
def g(n1,n2,a):
    k=(n1,n2,a)
    if k not in cache: cache[k]=mdes(n1,n2,a)
    return cache[k]
tri["mdes_d_nominal"]=[round(g(a,b,0.05),2) for a,b in zip(tri.dis_donors,tri.norm_donors)]
tri["mdes_d_bonferroni20k"]=[round(g(a,b,AB),2) for a,b in zip(tri.dis_donors,tri.norm_donors)]
tri.to_parquet("testable_triples_power.parquet", index=False)
print("triples:", len(tri))
print(tri[["dis_donors","norm_donors","mdes_d_nominal","mdes_d_bonferroni20k"]].describe().round(2).to_string())
bp = tri.groupby("c", observed=True).agg(n_triples=("dataset_id","size"),
     best_mdes_bonf=("mdes_d_bonferroni20k","min"), best_mdes_nom=("mdes_d_nominal","min"),
     max_dis_donors=("dis_donors","max"), max_norm_donors=("norm_donors","max")).reset_index()
lab = pd.read_parquet("lab_dz.parquet"); bp["label"]=bp.c.map(dict(zip(lab.ontology_term_id, lab.label)))
bp = bp.sort_values("best_mdes_bonf"); bp.to_parquet("power_by_disease.parquet", index=False)
print("\ngenome-wide (alpha=2.5e-6) detectable d<=1.0:", int((bp.best_mdes_bonf<=1.0).sum()), "of", len(bp))
print("nominal (alpha=0.05) detectable d<=1.0:", int((bp.best_mdes_nom<=1.0).sum()), "of", len(bp))
print(bp.head(18)[["label","n_triples","max_dis_donors","max_norm_donors","best_mdes_nom","best_mdes_bonf"]].to_string(index=False))
print("\nweakest 8:"); print(bp.tail(8)[["label","max_dis_donors","max_norm_donors","best_mdes_nom","best_mdes_bonf"]].to_string(index=False))
