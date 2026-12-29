# iter8: Check saved human expression matrices and gene order

import pandas as pd, numpy as np
P="/agent/jobs/ee66acd2-caef-43bf-91c6-fcf8ac164fd6/provenance/"
pv=pd.read_parquet(P+"panel_var_human.parquet")
print(pv.shape, list(pv.columns)); print(pv.head(30).to_string())
for t in ['edc8d3fe','e3cc5b85','8fcf0ccc']:
    X=np.load(P+f"Xd_{t}.npy")
    d=pd.read_parquet(P+f"d_{t}.parquet")
    print(t, "X", X.shape, "obs", d.shape)
