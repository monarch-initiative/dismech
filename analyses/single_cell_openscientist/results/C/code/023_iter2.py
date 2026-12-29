# iter2: Check assay balance in CF biopsy dataset and search HLCA for neutrophils

import pandas as pd, numpy as np
BASE = "/agent/jobs/a451ba9b-b601-4233-bd55-bb0664f17748/provenance"
b = pd.read_parquet(BASE+"/obs_cfbiopsy.parquet")
for c in ["cell_type","disease","assay","donor_id","tissue"]: b[c]=b[c].astype(str)
print("CF biopsy assay x disease:"); print(pd.crosstab(b.assay,b.disease).to_string())
print("tissue x disease:"); print(pd.crosstab(b.tissue,b.disease).to_string())
print()
hl = pd.read_parquet(BASE+"/obs_hlca.parquet")
for c in ["cell_type","disease","assay","donor_id"]: hl[c]=hl[c].astype(str)
neut = hl[hl.cell_type.str.contains("neutroph|granulocyt|eosinoph", case=False)]
print("HLCA granulocyte-like cells:", neut.cell_type.value_counts().to_dict())
if len(neut): print(neut.disease.value_counts().head(10).to_dict())
print("HLCA n cell types:", hl.cell_type.nunique())
# immune compartment present in HLCA normal?
print("HLCA normal top cell types:", hl[hl.disease=='normal'].cell_type.value_counts().head(8).to_dict())
