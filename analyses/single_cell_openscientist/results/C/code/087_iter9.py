# iter9: Inspect CF library size and obs checkpoints for the depth confound test

import pandas as pd, numpy as np
ls = pd.read_parquet('cf_libsize.parquet'); print('cf_libsize', ls.shape, list(ls.columns)); print(ls.head(3).to_string())
ob = pd.read_parquet('obs_cf_carina.parquet'); print('obs', ob.shape, list(ob.columns)[:16])
print(ob.groupby(['disease','donor_id'],observed=True).size().to_string())
print(ob.assay.value_counts().to_string())
