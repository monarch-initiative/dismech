# iter6: Check available metadata columns for the HLCA dataset

import pandas as pd, numpy as np
from scipy import stats
P="/agent/jobs/ee66acd2-caef-43bf-91c6-fcf8ac164fd6/provenance/"
o=pd.read_parquet(P+"obs_ds_9f222629.parquet")
print(o.shape, list(o.columns))
print(o.head(2).to_string())
