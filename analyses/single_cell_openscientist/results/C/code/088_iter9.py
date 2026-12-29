# iter9: Test whether CF and normal arms of the CF dataset differ in sequencing depth and chemistry

import pandas as pd, numpy as np, matplotlib.pyplot as plt
from scipy.stats import mannwhitneyu
ob = pd.read_parquet('obs_cf_carina.parquet'); ls = pd.read_parquet('cf_libsize.parquet')
print(pd.crosstab([ob.disease, ob.donor_id], ob.assay).to_string())
m = ob.merge(ls, on='soma_joinid')
print('\ncells with depth measured:', len(m))
# per donor, within basal cells only (matched cell type), median counts and genes detected
for ct,lab in [('basal cell','basal'), ('multiciliated columnar cell of tracheobronchial tree','multiciliated')]:
    sub = m[m.cell_type.astype(str).str.contains(ct, case=False)]
    if not len(sub): continue
    g = sub.groupby(['disease','donor_id'],observed=True).agg(n=('raw_sum','size'), med_counts=('raw_sum','median'), med_genes=('nnz','median'))
    print(f"\n--- {lab} ({sub.cell_type.astype(str).unique()[:2]})"); print(g.round(0).to_string())
d = m.groupby(['disease','donor_id'],observed=True).agg(n=('raw_sum','size'), med_counts=('raw_sum','median'), med_genes=('nnz','median')).reset_index()
print('\nall cells per donor:'); print(d.round(0).to_string())
cf = d[d.disease=='cystic fibrosis']; nm = d[d.disease=='normal']
for col in ['med_counts','med_genes']:
    p = mannwhitneyu(cf[col], nm[col], alternative='two-sided').pvalue
    print(f"{col}: CF median {cf[col].median():.0f} vs normal {nm[col].median():.0f}, ratio {cf[col].median()/nm[col].median():.2f}, log2 {np.log2(cf[col].median()/nm[col].median()):+.2f}, p={p:.4f}")
d.to_csv('cf_depth.csv', index=False)
