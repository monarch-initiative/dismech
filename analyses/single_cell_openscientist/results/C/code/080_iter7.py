# iter7: Inspect UC pseudobulk checkpoint structure

import pandas as pd
u = pd.read_parquet('uc2_pb.parquet')
print(u.shape, list(u.columns))
print(u.head(12).to_string())
for c in ['cell_type','compart','donor_id','donor','disease']:
    if c in u.columns: print(c, u[c].unique()[:12])
