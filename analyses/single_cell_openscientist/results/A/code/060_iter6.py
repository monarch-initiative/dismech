# iter6: Compare library depth across the four human airway datasets

import pandas as pd, numpy as np
P="/agent/jobs/ee66acd2-caef-43bf-91c6-fcf8ac164fd6/provenance/"
epi=pd.read_parquet(P+"airway_epi_obs.parquet")
for c in ['dataset_id','cell_type_ontology_term_id','cell_type','disease','assay','tissue']: epi[c]=epi[c].astype(str)
ds=['1ab4ebbc-18d6-4838-89c2-cdc5b10accfb','edc8d3fe-153c-4e3d-8be0-2108d30f8d70',
    'e3cc5b85-4b8c-4e5a-9b0a-0000000000'][:2]
for dsid in ['1ab4ebbc-18d6-4838-89c2-cdc5b10accfb','edc8d3fe-153c-4e3d-8be0-2108d30f8d70']:
    s=epi[epi.dataset_id==dsid]
    print(dsid[:8], "n",len(s), "median raw_sum", s.raw_sum.median(), "median nnz", s.nnz.median(), s.disease.unique()[:3], s.assay.unique()[:3])
# all datasets used so far
print()
for dsid,lab in [('e3cc5b85','nasal'),('8fcf0ccc','resp airway')]:
    s=epi[epi.dataset_id.str.startswith(dsid)]
    print(dsid, lab, "n",len(s), "median raw_sum", s.raw_sum.median(), "median nnz", s.nnz.median(), s.disease.unique()[:2], s.assay.unique()[:2])
