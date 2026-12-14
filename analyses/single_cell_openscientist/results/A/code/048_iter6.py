# iter6: Donor-level ionocyte share, CF vs normal, within the HLCA dataset stratified by assay

import pandas as pd, numpy as np
from scipy import stats
P="/agent/jobs/ee66acd2-caef-43bf-91c6-fcf8ac164fd6/provenance/"
epi = pd.read_parquet(P+"airway_epi_obs.parquet")
for c in ['dataset_id','donor_id','disease','assay','tissue','cell_type_ontology_term_id']:
    epi[c]=epi[c].astype(str)
IONO={'CL:0017000','CL:0005006'}
epi['is_iono']=epi.cell_type_ontology_term_id.isin(IONO)

HLCA='9f222629-9e39-47d0-b83f-e08d610c7479'
h=epi[(epi.dataset_id==HLCA)&(epi.disease.isin(['cystic fibrosis','normal']))].copy()
print("HLCA assays x disease:")
print(h.groupby(['assay','disease'])['donor_id'].nunique())

# per-donor within assay strata
g=h.groupby(['donor_id','disease','assay']).agg(n_epi=('is_iono','size'), n_iono=('is_iono','sum')).reset_index()
g['pct_iono']=100*g.n_iono/g.n_epi
g=g[g.n_epi>=200]
print("\ndonors with >=200 epi cells, by assay x disease:")
print(g.groupby(['assay','disease']).agg(n_donor=('donor_id','size'), med_pct=('pct_iono','median'), mean_pct=('pct_iono','mean')))

for assay,sub in g.groupby('assay'):
    a=sub[sub.disease=='cystic fibrosis'].pct_iono.values
    b=sub[sub.disease=='normal'].pct_iono.values
    if len(a)>=3 and len(b)>=3:
        u,p=stats.mannwhitneyu(a,b,alternative='two-sided')
        # rank-biserial
        rb=2*u/(len(a)*len(b))-1
        print(f"\n{assay}: CF n={len(a)} med={np.median(a):.3f}%  normal n={len(b)} med={np.median(b):.3f}%  U={u:.0f} p={p:.4g} rank-biserial={rb:.3f}")
g.to_csv(P+"hlca_donor_ionocyte_share_cf_vs_normal.csv", index=False)
print("\nsaved")
