# iter6: Summarize CF datasets and whether matched normal donors exist in the same datasets

import pandas as pd
P="/agent/jobs/ee66acd2-caef-43bf-91c6-fcf8ac164fd6/provenance/"
cf = pd.read_parquet(P+"cf_obs.parquet")
for c in ['dataset_id','donor_id','tissue','assay','cell_type']:
    cf[c]=cf[c].astype(str)
print("CF cells", len(cf))
print(cf.groupby(['dataset_id'])['donor_id'].agg(['nunique','count']))
print(cf.groupby(['dataset_id','tissue','assay']).size())
print("\nCF cell types:")
print(cf.cell_type.value_counts().head(25))

epi = pd.read_parquet(P+"airway_epi_obs.parquet")
print("\nairway_epi_obs", epi.shape, list(epi.columns))
epi['dataset_id']=epi['dataset_id'].astype(str); epi['disease']=epi['disease'].astype(str)
# datasets containing CF
cfds = set(cf.dataset_id.unique())
sub = epi[epi.dataset_id.isin(cfds)]
print("\nepi rows in CF datasets:", len(sub))
print(sub.groupby(['dataset_id','disease'])['donor_id'].nunique())
