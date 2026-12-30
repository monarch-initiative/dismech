# iter3: Assemble UC count matrix with library sizes and check colonocyte coverage

import pandas as pd, numpy as np
BASE = "/agent/jobs/a451ba9b-b601-4233-bd55-bb0664f17748/provenance"
obs = pd.read_parquet(BASE+"/obs_uc_capped.parquet").sort_values("soma_joinid").reset_index(drop=True)
ids = np.load(BASE+"/ucc_ids.npy"); M = np.load(BASE+"/ucc_mat.npy")
assert (obs.soma_joinid.to_numpy()==ids).all()
var = pd.read_parquet(BASE+"/var_genes.parquet").sort_values("soma_joinid").reset_index(drop=True)
ls = pd.read_parquet(BASE+"/uc_libsize.parquet").set_index("soma_joinid").loc[ids]
obs["lib"] = ls["raw_sum"].to_numpy()
for c in ["cell_type_ontology_term_id","cell_type","disease","assay","donor_id","tissue"]: obs[c]=obs[c].astype(str)
np.save(BASE+"/ucc_check.npy", M.sum(0))
print("total counts per gene (capped set):")
print(pd.Series(M.sum(0), index=var.feature_name).sort_values(ascending=False).to_string())
# colonocyte cells per donor
col = obs[obs.cell_type_ontology_term_id=="CL:1000347"]
print()
print(col.groupby(["tissue","disease","donor_id"]).size().to_string())
obs.to_parquet(BASE+"/obs_uc_capped2.parquet")
