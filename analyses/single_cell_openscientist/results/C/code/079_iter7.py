# iter7: HLCA cell types and donor naming for COPD surrogate

import pandas as pd, numpy as np
h = pd.read_parquet('obs_hlca.parquet')
d = h[h.dataset_id=='9f222629-9e39-47d0-b83f-e08d610c7479']
print(d.disease.value_counts().head(8))
cts = d.cell_type.value_counts()
print(cts.head(40).to_string())
print('COPD donors:', sorted(d[d.disease=='chronic obstructive pulmonary disease'].donor_id.unique().tolist())[:25])
print('normal donor sample:', sorted(d[d.disease=='normal'].donor_id.unique().tolist())[:25])
