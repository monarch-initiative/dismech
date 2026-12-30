# iter9: Inspect the normal carina control expression checkpoint and its obs

import os, numpy as np, pandas as pd
P="/agent/jobs/ee66acd2-caef-43bf-91c6-fcf8ac164fd6/provenance/"
z=np.load(P+"carinaNormal_X.npz")
print({k:(z[k].shape,z[k].dtype) for k in z.files})
ob=pd.read_parquet(P+"carina_epi_obs.parquet")
print(ob.shape, list(ob.columns))
print(ob.cell_type.value_counts().head(12))
print(ob.donor_id.nunique(), ob.assay.unique(), ob.disease.unique(), ob.tissue.unique())
pv=pd.read_parquet(P+"panel_var_cf.parquet")
print(pv)
