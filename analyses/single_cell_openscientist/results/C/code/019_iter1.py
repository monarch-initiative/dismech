# iter1: Enumerate every donor in the UC colon subset by assay and tissue

import pandas as pd
BASE = "/agent/jobs/a451ba9b-b601-4233-bd55-bb0664f17748/provenance"
uc = pd.read_parquet(BASE+"/obs_uc_colon.parquet")
for c in ["disease","assay","donor_id","tissue"]:
    uc[c]=uc[c].astype(str)
t = uc.groupby(["disease","assay","tissue","donor_id"]).size().rename("n").reset_index()
print(t.to_string())
