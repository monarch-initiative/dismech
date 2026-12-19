# iter1: Cell type vocabulary in the UC vs normal assay-matched arm

import pandas as pd
BASE = "/agent/jobs/a451ba9b-b601-4233-bd55-bb0664f17748/provenance"
o = pd.read_parquet(BASE+"/obs_ds.parquet")
for c in ["cell_type","disease","assay","tissue"]:
    o[c] = o[c].astype(str)
uc = o[(o.dataset_id=="19053a82-9c89-4fb8-bd19-d7b1800b0b7b") & (o.disease.isin(["ulcerative colitis","normal"]))
       & (o.assay=="10x 3' v2")]
ctab = pd.crosstab(uc.cell_type, uc.disease)
ctab["tot"]=ctab.sum(1)
print("UC 10x3'v2 cell types (top 45):")
print(ctab.sort_values("tot",ascending=False).head(45).to_string())
