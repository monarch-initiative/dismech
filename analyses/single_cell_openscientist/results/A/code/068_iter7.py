# iter7: Check joinid contiguity of mouse airway epithelial cells

import pandas as pd, numpy as np
P="/agent/jobs/ee66acd2-caef-43bf-91c6-fcf8ac164fd6/provenance/"
o=pd.read_parquet(P+"mouse_airway_epi_obs.parquet")
for ds,s in o.groupby('dataset_id'):
    j=np.sort(s.soma_joinid.values)
    print(ds[:8], "n",len(j), "span", j.max()-j.min()+1, "density", round(len(j)/(j.max()-j.min()+1),3), s.assay.unique())
# windows of 20000 joinid range
j=np.sort(o.soma_joinid.values)
W=20000
b=pd.Series((j//W)).value_counts().sort_values(ascending=False)
print("\nwindows:", len(b), "top:", b.head(10).to_dict())
print("cells in top 8 windows:", b.head(8).sum(), "of", len(j))
