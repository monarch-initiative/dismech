# iter6: CF vs normal ionocyte share, HLCA lung tissue only, stratified permutation test by assay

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
print("tissue x disease (cells):")
print(h.groupby(['tissue','disease']).size().unstack(fill_value=0).to_string())

# restrict to tissue == 'lung' and assays where CF donors exist
h2=h[(h.tissue=='lung')&(h.assay.isin(["10x 3' v2","Drop-seq"]))]
g=h2.groupby(['donor_id','disease','assay']).agg(n_epi=('is_iono','size'), n_iono=('is_iono','sum')).reset_index()
g['pct_iono']=100*g.n_iono/g.n_epi
g=g[g.n_epi>=200]
print("\ntissue=='lung' only, donors >=200 epi cells:")
print(g.groupby(['assay','disease']).agg(n=('donor_id','size'), med=('pct_iono','median'), mean=('pct_iono','mean')).to_string())

def strat_perm(g, nperm=20000, seed=0):
    rng=np.random.default_rng(seed)
    # van Elteren style: sum of within-stratum ranks of CF
    def stat(labels):
        s=0.0
        for a,sub in g.groupby('assay'):
            idx=sub.index
            r=stats.rankdata(sub.pct_iono.values)
            lab=labels.loc[idx].values=='cystic fibrosis'
            if lab.sum()==0 or lab.sum()==len(lab): continue
            n1,n2=lab.sum(),(~lab).sum()
            # normalized rank sum
            s += (r[lab].sum() - n1*(n1+n2+1)/2)/np.sqrt(n1*n2*(n1+n2+1)/12)
        return s
    obs=stat(g.disease)
    cnt=0
    for _ in range(nperm):
        perm=g.groupby('assay')['disease'].transform(lambda x: pd.Series(rng.permutation(x.values), index=x.index))
        if abs(stat(perm))>=abs(obs)-1e-12: cnt+=1
    return obs, (cnt+1)/(nperm+1)

obs,p = strat_perm(g.reset_index(drop=True), nperm=3000)
print(f"\nStratified (assay) permutation test, combined Z-like statistic = {obs:.3f}, two-sided p = {p:.4g}")
for a,sub in g.groupby('assay'):
    x=sub[sub.disease=='cystic fibrosis'].pct_iono.values; y=sub[sub.disease=='normal'].pct_iono.values
    if len(x)>=3 and len(y)>=3:
        u,pp=stats.mannwhitneyu(x,y,alternative='two-sided')
        print(f"  {a}: CF n={len(x)} med={np.median(x):.3f} | normal n={len(y)} med={np.median(y):.3f} | p={pp:.4g} rb={2*u/(len(x)*len(y))-1:.3f}")
g.to_csv(P+"hlca_lung_donor_iono_cf_vs_normal.csv", index=False)
print("saved", len(g), "donors")
