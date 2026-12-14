# iter1: Restrict airway epithelial set to respiratory tissues; summarise composition

import pandas as pd, numpy as np
pd.set_option("display.max_rows",200); pd.set_option("display.width",220)
ob = pd.read_parquet("airway_epi_obs.parquet")
print(ob["tissue_general"].value_counts().to_string())
RESP = ['lung','respiratory system','nose']
r = ob[ob.tissue_general.isin(RESP)].copy()
print("\nrespiratory airway-epi cells:", len(r), "datasets:", r.dataset_id.nunique(), "donors:", r.donor_id.nunique())
print(r["tissue"].value_counts().head(25).to_string())
print("\nassay:"); print(r["assay"].value_counts().head(12).to_string())
print("\ncell types:"); print(r.groupby(["cell_type_ontology_term_id","cell_type"],observed=True).size().sort_values(ascending=False).to_string())
print("\ndisease:"); print(r["disease"].value_counts().head(15).to_string())
ION = {"CL:0017000","CL:0005006"}
print("\nionocytes in respiratory set:", r.cell_type_ontology_term_id.isin(ION).sum())
print(r[r.cell_type_ontology_term_id.isin(ION)].groupby(["dataset_id","disease"],observed=True).size().to_string())
r.to_parquet("resp_airway_epi_obs.parquet")
