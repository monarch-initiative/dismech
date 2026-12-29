# iter7: Find HLCA datasets with both COPD and normal donors

import pandas as pd, numpy as np
h = pd.read_parquet('obs_hlca.parquet')
# which datasets hold BOTH COPD and normal donors, in airway/lung
cop = h[h.disease=='chronic obstructive pulmonary disease']
print('COPD cells', len(cop), 'datasets', cop.dataset_id.nunique(), 'donors', cop.donor_id.nunique())
for ds,g in cop.groupby('dataset_id',observed=True):
    tot = h[h.dataset_id==ds]
    nrm = tot[tot.disease=='normal']
    print(f"{ds} copd_cells={len(g)} copd_don={g.donor_id.nunique()} norm_cells={len(nrm)} norm_don={nrm.donor_id.nunique()} assays={sorted(set(g.assay.astype(str)))[:2]} tiss={sorted(set(g.tissue.astype(str)))[:4]} primary={sorted(set(g.is_primary_data))}")
