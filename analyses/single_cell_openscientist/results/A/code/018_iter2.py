# iter2: Size subsampling options for the per-donor x cell-type X read

import pandas as pd, numpy as np
r = pd.read_parquet("work_cells.parquet")
ION = {"CL:0017000","CL:0005006"}
r["is_iono"]=r.cell_type_ontology_term_id.isin(ION)
print("total",len(r),"ionocytes",r.is_iono.sum(),"CF cells",(r.disease=="cystic fibrosis").sum())
g = r.groupby(["dataset_id","donor_id","cell_type_ontology_term_id"],observed=True).size()
print("groups:",len(g))
for cap in [40,60,80,100,150]:
    keep = np.minimum(g.values,cap).sum()
    print("cap",cap,"-> subsampled cells",keep)
