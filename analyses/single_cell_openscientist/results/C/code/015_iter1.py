# iter1: UC dataset tissue/assay breakdown and CF biopsy cell types

import pandas as pd
BASE = "/agent/jobs/a451ba9b-b601-4233-bd55-bb0664f17748/provenance"
o = pd.read_parquet(BASE+"/obs_ds.parquet")
for c in ["tissue","cell_type","assay","disease","suspension_type"]:
    o[c] = o[c].astype(str)
uc = o[(o.dataset_id=="19053a82-9c89-4fb8-bd19-d7b1800b0b7b") & (o.disease.isin(["ulcerative colitis","normal"]))]
ct = pd.crosstab(uc.tissue, uc.disease)
print(ct[ct["ulcerative colitis"]>0].sort_values("ulcerative colitis",ascending=False).to_string())
print()
print(pd.crosstab(uc.assay, uc.disease).to_string())
print()
cfb = o[o.dataset_id=="1ab4ebbc-18d6-4838-89c2-cdc5b10accfb"]
print("CF biopsy n cell types:", cfb.cell_type.value_counts().head(20).to_string())
print("CF biopsy donors:", cfb.donor_id.unique())
