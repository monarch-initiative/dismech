# iter4: Minimum detectable effect size per testable disease x cell type x dataset triple

import pandas as pd, numpy as np, os
from scipy import stats, optimize
os.chdir("/agent/jobs/f1aa4f7b-b25f-4685-9f40-d91b984f4976/provenance")

def mdes(n1, n2, alpha, power=0.80):
    """minimum detectable Cohen's d for a two-sample t-test (noncentral t)."""
    if min(n1,n2) < 2: return np.nan
    df = n1+n2-2; tc = stats.t.ppf(1-alpha/2, df); k = np.sqrt(1/n1 + 1/n2)
    f = lambda d: stats.nct.sf(tc, df, d/k) + stats.nct.cdf(-tc, df, d/k) - power
    lo, hi = 1e-3, 20.0
    if f(lo)>0: return lo
    if f(hi)<0: return np.nan
    return float(optimize.brentq(f, lo, hi))

# per (disease, dataset, cell type) testable triple, use donor counts on the shared assay arm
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
# cache mdes by (n1,n2)
ALPHA_BONF = 0.05/20000
cache={}
def g(n1,n2,a):
    k=(n1,n2,a)
    if k not in cache: cache[k]=mdes(n1,n2,a)
    return cache[k]
tri["mdes_d_nominal"]=[round(g(a,b,0.05),2) for a,b in zip(tri.dis_donors, tri.norm_donors)]
tri["mdes_d_bonferroni20k"]=[round(g(a,b,ALPHA_BONF),2) for a,b in zip(tri.dis_donors, tri.norm_donors)]
tri.to_parquet("testable_triples_power.parquet", index=False)
print("triples:", len(tri))
print(tri[["dis_donors","norm_donors","mdes_d_nominal","mdes_d_bonferroni20k"]].describe().round(2).to_string())
# best achievable per disease
bp = tri.groupby("c", observed=True).agg(n_triples=("dataset_id","size"),
     best_mdes_bonf=("mdes_d_bonferroni20k","min"), best_mdes_nom=("mdes_d_nominal","min"),
     max_dis_donors=("dis_donors","max"), max_norm_donors=("norm_donors","max")).reset_index()
lab = pd.read_parquet("lab_dz.parquet"); bp["label"]=bp.c.map(dict(zip(lab.ontology_term_id, lab.label)))
bp = bp.sort_values("best_mdes_bonf")
bp.to_parquet("power_by_disease.parquet", index=False)
print("\ndiseases where a genome-wide (Bonferroni 20k) pseudobulk test can detect d<=1.0:",
      int((bp.best_mdes_bonf<=1.0).sum()), "of", len(bp))
print(bp.head(20)[["c","label","n_triples","max_dis_donors","max_norm_donors","best_mdes_nom","best_mdes_bonf"]].to_string())
print("\nweakest:"); print(bp.tail(8)[["label","max_dis_donors","max_norm_donors","best_mdes_bonf"]].to_string())
