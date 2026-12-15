# iter6: Identify the HLCA sub-studies contributing CF and normal donors to check study confounding

import pandas as pd, numpy as np, re
from scipy import stats
P="/agent/jobs/ee66acd2-caef-43bf-91c6-fcf8ac164fd6/provenance/"
epi = pd.read_parquet(P+"airway_epi_obs.parquet")
for c in ['dataset_id','donor_id','disease','assay','tissue','cell_type_ontology_term_id']:
    epi[c]=epi[c].astype(str)
IONO={'CL:0017000','CL:0005006'}
epi['is_iono']=epi.cell_type_ontology_term_id.isin(IONO)
HLCA='9f222629-9e39-47d0-b83f-e08d610c7479'
h=epi[(epi.dataset_id==HLCA)&(epi.disease.isin(['cystic fibrosis','normal']))].copy()

def study(d):
    m=re.match(r'^homosapiens_\w+?_\d+_\w+?_([a-z]+)_(\d+)_', d)
    return f"{m.group(1)}_{m.group(2)}" if m else "other"
h['study']=h.donor_id.map(study)

g=h.groupby(['donor_id','disease','assay','study']).agg(n_epi=('is_iono','size'), n_iono=('is_iono','sum')).reset_index()
g['pct_iono']=100*g.n_iono/g.n_epi
g=g[g.n_epi>=200]
print("study x disease donor counts (>=200 epi cells):")
tab=g.groupby(['study','disease']).agg(n=('donor_id','size'), med=('pct_iono','median')).unstack()
print(tab.to_string())
print("\nCF donors by study/assay:")
print(g[g.disease=='cystic fibrosis'][['donor_id','study','assay','n_epi','n_iono','pct_iono']].to_string(index=False))
# tissue of CF cells
print("\nCF tissue:", h[h.disease=='cystic fibrosis'].tissue.value_counts().to_dict())
g.to_csv(P+"hlca_donor_iono_study.csv", index=False)
