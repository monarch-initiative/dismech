# iter1: Restrict UC dataset to colon tissue and enumerate CL terms per arm

import pandas as pd
BASE = "/agent/jobs/a451ba9b-b601-4233-bd55-bb0664f17748/provenance"
o = pd.read_parquet(BASE+"/obs_ds.parquet")
for c in ["cell_type","cell_type_ontology_term_id","disease","assay","tissue"]:
    o[c] = o[c].astype(str)
uc = o[(o.dataset_id=="19053a82-9c89-4fb8-bd19-d7b1800b0b7b")
       & (o.tissue.isin(["colon","colonic epithelium"]))
       & (o.disease.isin(["ulcerative colitis","normal"]))].copy()
uc.to_parquet(BASE+"/obs_uc_colon.parquet")
print("UC colon subset:", uc.shape)
print(pd.crosstab(uc.assay, uc.disease).to_string())
print()
ctab = pd.crosstab([uc.cell_type_ontology_term_id, uc.cell_type], uc.disease)
ctab["tot"]=ctab.sum(1)
print(ctab.sort_values("tot",ascending=False).head(60).to_string())
print("n cell types:", len(ctab))
