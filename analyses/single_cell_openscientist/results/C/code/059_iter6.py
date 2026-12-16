# iter6: Inspect existing UC obs checkpoints

import os, pandas as pd, numpy as np
print(os.getcwd())
print(sorted(os.listdir('.'))[:60])
for f in ['obs_uc_capped2.parquet','obs_uc_colon.parquet']:
    if os.path.exists(f):
        d = pd.read_parquet(f)
        print('===',f, d.shape, list(d.columns))
        print(d.head(3).to_string())
