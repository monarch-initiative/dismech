# iter1: Check tissues and assays in UC dataset and CF biopsy dataset

import pandas as pd
BASE = "/agent/jobs/a451ba9b-b601-4233-bd55-bb0664f17748/provenance"
o = pd.read_parquet(BASE+"/obs_ds.parquet")
# CF biopsy dataset
cfb = o[o.dataset_id=="1ab4ebbc-18d6-4838-89c2-cdc5b10accfb"]
print("CF biopsy dataset tissues:", cfb.tissue.value_counts().to_dict())
print("cell types:", cfb.cell_type.value_counts().head(15).to_dict())
print()
# UC dataset: tissue distribution for UC vs normal
uc = o[(o.dataset_id=="19053a82-9c89-4fb8-bd19-d7b1800b0b7b") & (o.disease.isin(["ulcerative colitis","normal"]))]
print(pd.crosstab(uc.tissue, uc.disease).sort_values("ulcerative colitis",ascending=False).head(20).to_string())
print()
print("UC assays:", pd.crosstab(uc.assay, uc.disease).to_string())
