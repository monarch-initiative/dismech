# iter5: Check soma_joinid contiguity for the CF and UC cell sets

import pandas as pd, numpy as np
BASE = "/agent/jobs/a451ba9b-b601-4233-bd55-bb0664f17748/provenance"
for name,f in [("cf_carina","obs_cf_carina.parquet"),("uc_colon","obs_uc_colon.parquet")]:
    ids = np.sort(pd.read_parquet(BASE+"/"+f)["soma_joinid"].to_numpy().astype(np.int64))
    gaps = np.diff(ids)
    breaks = np.where(gaps>1)[0]
    print(name, "n=",len(ids), "range=", ids[0], ids[-1], "span=", ids[-1]-ids[0]+1,
          "n_runs=", len(breaks)+1, "density=", round(len(ids)/(ids[-1]-ids[0]+1),3))
