# iter2: Characterise the cystic fibrosis arm of the Human Lung Cell Atlas

import pandas as pd, numpy as np
BASE = "/agent/jobs/a451ba9b-b601-4233-bd55-bb0664f17748/provenance"
o = pd.read_parquet(BASE+"/obs_ds.parquet")
hl = o[o.dataset_id=="9f222629-9e39-47d0-b83f-e08d610c7479"].copy()
for c in ["cell_type","cell_type_ontology_term_id","disease","assay","tissue","donor_id","suspension_type"]:
    hl[c]=hl[c].astype(str)
cf = hl[hl.disease=="cystic fibrosis"]
print("CF cells", len(cf), "donors", cf.donor_id.nunique())
print(cf.groupby(["tissue","assay","suspension_type"]).agg(n=("soma_joinid","size"), d=("donor_id","nunique")).to_string())
print()
print("CF cell types:")
print(cf.cell_type.value_counts().head(30).to_string())
hl.to_parquet(BASE+"/obs_hlca.parquet")
