# iter3: Subsample UC colon cells to at most 300 per donor x cell type (seed 0)

import pandas as pd, numpy as np
BASE = "/agent/jobs/a451ba9b-b601-4233-bd55-bb0664f17748/provenance"
uc = pd.read_parquet(BASE+"/obs_uc_colon.parquet")
for c in ["cell_type_ontology_term_id","disease","assay","donor_id","tissue"]: uc[c]=uc[c].astype(str)
rng = np.random.default_rng(0)
def cap(df, n=300):
    if len(df)<=n: return df
    return df.iloc[rng.choice(len(df), n, replace=False)]
sub = uc.groupby(["donor_id","cell_type_ontology_term_id"], group_keys=False).apply(cap)
print("capped:", len(sub), "of", len(uc))
sub = sub.sort_values("soma_joinid")
sub.to_parquet(BASE+"/obs_uc_capped.parquet")
print(sub.groupby("disease").size().to_dict())
# how many colonocytes retained per donor
col = sub[sub.cell_type_ontology_term_id=="CL:1000347"]
print(col.groupby(["disease","donor_id"]).size().to_string())
