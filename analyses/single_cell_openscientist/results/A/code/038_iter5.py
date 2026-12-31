# iter5: Pick the most informative 30k joinid window in the Deprez and bronchus datasets

import numpy as np, pandas as pd
r=pd.read_parquet("work_cells.parquet")
ION={"CL:0017000","CL:0005006"}
for DS in ['edc8d3fe-153c-4e3d-8be0-2108d30f8d70','b61a921b-7fa3-4b42-b455-aaaf32447920']:
    d=r[r.dataset_id==DS]
    lo=d.soma_joinid.min(); w=30000
    b=d.assign(win=(d.soma_joinid-lo)//w)
    a=b.groupby("win").agg(n=("soma_joinid","size"),
        io=("cell_type_ontology_term_id",lambda s:s.isin(ION).sum()),
        donors=("donor_id","nunique"), cts=("cell_type","nunique"),
        tis=("tissue",lambda s:"/".join(sorted(set(s.astype(str)))[:3])))
    print(DS[:8],"lo",lo,"windows",len(a))
    print(a.sort_values("io",ascending=False).head(5).to_string()); print()
