# iter6: Load psoriasis dataset, check counts and composition

import scanpy as sc, numpy as np, pandas as pd, time
t0=time.time()
a = sc.read_h5ad('psor.h5ad')
print(a.shape, time.time()-t0)
ob = a.obs
print(ob.groupby(['disease','donor_id'],observed=True).size().to_string())
print('sampled_site_condition:'); print(ob.groupby(['donor_id','sampled_site_condition'],observed=True).size().to_string())
print('tissue:', ob.tissue.unique().tolist(), 'assay:', ob.assay.unique().tolist())
X = a.X
sub = X[:50].data[:200]
print('X integer?', np.allclose(sub, np.round(sub)), sub[:8], 'max', X[:200].max())
ct = pd.crosstab(ob.cell_type, ob.disease)
print(ct.to_string())
ob[['donor_id','disease','cell_type','cell_type_ontology_term_id','sampled_site_condition','sample_id','library_id']].to_parquet('psor_obs.parquet')
