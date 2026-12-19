# iter5: Assemble CF expression matrix with library sizes, check depth confound

import pandas as pd, numpy as np
from scipy.stats import mannwhitneyu
BASE = "/agent/jobs/a451ba9b-b601-4233-bd55-bb0664f17748/provenance"
obs = pd.read_parquet(BASE+"/obs_cf_capped.parquet")
var = pd.read_parquet(BASE+"/var_cf.parquet").sort_values("soma_joinid")
M   = np.load(BASE+"/cf_mat.npy")
ids = np.load(BASE+"/cf_ids.npy")
lib = pd.read_parquet(BASE+"/cf_libsize.parquet")

obs = obs.sort_values("soma_joinid").reset_index(drop=True)
assert (obs.soma_joinid.to_numpy()==ids).all(), "id mismatch"
for i,g in enumerate(var.feature_name.tolist()):
    obs[g] = M[:,i]
obs = obs.merge(lib[["soma_joinid","raw_sum","nnz"]], on="soma_joinid", how="left")
obs["lib"]=obs["raw_sum"]
genes = var.feature_name.tolist()
print(genes)
print(obs.groupby("disease").agg(n=("soma_joinid","size"), medlib=("lib","median"), mednnz=("nnz","median")))
# cell type composition of capped set
ct = obs.groupby(["cell_type","disease"]).size().unstack(fill_value=0)
print(ct.sort_values(ct.columns[0], ascending=False).head(25))
obs.to_parquet(BASE+"/cf_expr.parquet")
