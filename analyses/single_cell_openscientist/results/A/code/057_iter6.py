# iter6: Check contiguity and composition of the CF carina-of-trachea dataset

import pandas as pd, numpy as np
P="/agent/jobs/ee66acd2-caef-43bf-91c6-fcf8ac164fd6/provenance/"
cf=pd.read_parquet(P+"cf_obs.parquet")
cf['dataset_id']=cf.dataset_id.astype(str)
a=cf[cf.dataset_id=='1ab4ebbc-18d6-4838-89c2-cdc5b10accfb']
print("n",len(a),"min",a.soma_joinid.min(),"max",a.soma_joinid.max(),"span",a.soma_joinid.max()-a.soma_joinid.min()+1)
print(a.groupby(['donor_id','tissue']).size())
epi=pd.read_parquet(P+"airway_epi_obs.parquet"); epi['dataset_id']=epi.dataset_id.astype(str)
e=epi[epi.dataset_id=='1ab4ebbc-18d6-4838-89c2-cdc5b10accfb']
print("\nairway epi cells in this dataset:", len(e), e.soma_joinid.min(), e.soma_joinid.max())
print(e.cell_type.astype(str).value_counts().to_string())
