# iter6: Inspect CF obs checkpoint

import pandas as pd, os
P="/agent/jobs/ee66acd2-caef-43bf-91c6-fcf8ac164fd6/provenance/"
cf = pd.read_parquet(P+"cf_obs.parquet")
print(cf.shape, list(cf.columns))
print(cf.head(3).to_string())
print("\ndisease:", cf.disease.value_counts().to_dict() if 'disease' in cf else None)
print("\ndatasets:", cf.dataset_id.value_counts().to_dict() if 'dataset_id' in cf else None)
import json
print(open(P+"xstate.json").read())
