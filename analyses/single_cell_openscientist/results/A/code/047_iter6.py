# iter6: Report the airway epithelial CL term list used

import pandas as pd, numpy as np
P="/agent/jobs/ee66acd2-caef-43bf-91c6-fcf8ac164fd6/provenance/"
epi = pd.read_parquet(P+"airway_epi_obs.parquet")
for c in ['dataset_id','donor_id','disease','assay','tissue','cell_type','cell_type_ontology_term_id']:
    epi[c]=epi[c].astype(str)
print("total epi cells", len(epi), "datasets", epi.dataset_id.nunique())
print("\nCL terms used:")
print(epi.groupby(['cell_type_ontology_term_id','cell_type']).size().sort_values(ascending=False).to_string())
