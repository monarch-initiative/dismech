# iter6: Ionocyte share of cells and CFTR UMIs in CF carina of trachea, plus per cell type panel

import pandas as pd, numpy as np
import matplotlib.pyplot as plt
P="/agent/jobs/ee66acd2-caef-43bf-91c6-fcf8ac164fd6/provenance/"
z=np.load(P+"cfTrachea_X.npz", allow_pickle=True)
d,g,v,gids=z['d'],z['g'],z['v'],z['gids']
var=pd.read_parquet(P+"panel_var_cf.parquet").sort_values("soma_joinid").reset_index(drop=True)
name={int(r.soma_joinid):r.feature_name for r in var.itertuples()}
genes=[name[int(x)] for x in gids]
epi=pd.read_parquet(P+"airway_epi_obs.parquet")
for c in ['dataset_id','donor_id','cell_type','cell_type_ontology_term_id','disease','tissue']: epi[c]=epi[c].astype(str)
e=epi[epi.dataset_id=='1ab4ebbc-18d6-4838-89c2-cdc5b10accfb'].copy().reset_index(drop=True)
rowpos={j:i for i,j in enumerate(e.soma_joinid.values)}
gpos={int(x):i for i,x in enumerate(gids)}
M=np.zeros((len(e), len(gids)), np.float32)
keep=np.array([x in rowpos for x in d])
ri=np.array([rowpos[x] for x in d[keep]]); ci=np.array([gpos[x] for x in g[keep]])
M[ri,ci]=v[keep]
Md=pd.DataFrame(M, columns=genes)
e=pd.concat([e, Md], axis=1)
e['is_iono']=e.cell_type_ontology_term_id.isin({'CL:0017000','CL:0005006'})

print("=== CF carina of trachea (dataset 1ab4ebbc), 3 CF donors ===")
tot=e.CFTR.sum(); ion=e.loc[e.is_iono,'CFTR'].sum()
print(f"epithelial cells {len(e)}, ionocytes {e.is_iono.sum()} ({100*e.is_iono.mean():.2f}%)")
print(f"CFTR UMIs total {tot:.0f}, in ionocytes {ion:.0f} = {100*ion/tot:.1f}%, enrichment {(ion/tot)/e.is_iono.mean():.1f}x")
rows=[]
for don,s in e.groupby('donor_id'):
    t=s.CFTR.sum(); i=s.loc[s.is_iono,'CFTR'].sum()
    rows.append(dict(donor=don,n_epi=len(s),n_iono=int(s.is_iono.sum()),pct_iono=100*s.is_iono.mean(),
                     cftr_total=float(t), cftr_iono=float(i), pct_cftr_iono=100*i/t if t>0 else np.nan))
dd=pd.DataFrame(rows); print("\n", dd.to_string(index=False))
dd.to_csv(P+"cf_trachea_per_donor.csv", index=False)

# per cell type: pct positive and CP10k
e['grp']=np.where(e.is_iono,'ionocyte', e.cell_type)
summ=[]
for ct,s in e.groupby('grp'):
    if len(s)<20: continue
    for gn in genes:
        summ.append(dict(cell_type=ct, n=len(s), gene=gn, pct_pos=100*(s[gn]>0).mean(),
                         cp10k=float(1e4*s[gn].sum()/s.raw_sum.sum())))
S=pd.DataFrame(summ); S.to_csv(P+"cf_trachea_celltype_gene.csv", index=False)
piv=S.pivot(index='cell_type', columns='gene', values='pct_pos').round(1)
print("\npct cells positive, CF trachea:\n", piv[['CFTR','FOXI1','ASCL3','SLC26A4','SLC26A9','ATP12A','SCNN1A','SCNN1B','SCNN1G','KCNQ1','KCNN4','ANO1','SLC12A2']].to_string())
