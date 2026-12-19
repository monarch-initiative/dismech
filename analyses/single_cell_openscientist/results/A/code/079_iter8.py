# iter8: Build the per-donor ionocyte and CFTR table across all four human datasets, with depth-matched shares

import pandas as pd, numpy as np
P="/agent/jobs/ee66acd2-caef-43bf-91c6-fcf8ac164fd6/provenance/"
pv=pd.read_parquet(P+"panel_var_human.parquet").sort_values("soma_joinid").reset_index(drop=True)
gn=list(pv.feature_name.astype(str))
IONO={'CL:0017000','CL:0005006'}
frames=[]
for t,lab in [('edc8d3fe','Deprez nasal/trachea'),('e3cc5b85','nasal epithelium'),('8fcf0ccc','respiratory airway')]:
    X=np.load(P+f"Xd_{t}.npy"); d=pd.read_parquet(P+f"d_{t}.parquet").reset_index(drop=True)
    df=pd.concat([d, pd.DataFrame(X, columns=gn)], axis=1)
    df['tag']=t; df['label']=lab
    frames.append(df[['tag','label','donor_id','disease','assay','tissue','cell_type','cell_type_ontology_term_id','raw_sum','CFTR']])
# CF trachea
z=np.load(P+"cfTrachea_X.npz", allow_pickle=True)
var2=pd.read_parquet(P+"panel_var_cf.parquet").sort_values("soma_joinid").reset_index(drop=True)
g2=[str(x) for x in var2.feature_name]
epi=pd.read_parquet(P+"airway_epi_obs.parquet")
for c in ['dataset_id','donor_id','cell_type','cell_type_ontology_term_id','disease','assay','tissue']: epi[c]=epi[c].astype(str)
e=epi[epi.dataset_id=='1ab4ebbc-18d6-4838-89c2-cdc5b10accfb'].copy().reset_index(drop=True)
rp={j:i for i,j in enumerate(e.soma_joinid.values)}; gp={int(x):i for i,x in enumerate(var2.soma_joinid.values)}
M=np.zeros((len(e),len(g2)),np.float32)
keep=np.array([x in rp for x in z['d']])
M[[rp[x] for x in z['d'][keep]],[gp[x] for x in z['g'][keep]]]=z['v'][keep]
e['CFTR']=M[:,g2.index('CFTR')]; e['tag']='1ab4ebbc'; e['label']='CF carina of trachea'
frames.append(e[['tag','label','donor_id','disease','assay','tissue','cell_type','cell_type_ontology_term_id','raw_sum','CFTR']])
A=pd.concat(frames, ignore_index=True)
A['is_iono']=A.cell_type_ontology_term_id.isin(IONO)
A.to_parquet(P+"human_4ds_cells.parquet")

rng=np.random.default_rng(7)
CAP=4000
rows=[]
for (tag,lab,don),s in A.groupby(['tag','label','donor_id']):
    if len(s)<100: continue
    cf=s.CFTR.values.astype(int); io=s.is_iono.values; dep=s.raw_sum.values.astype(float)
    p=np.minimum(1.0, CAP/dep)
    ds=np.array([rng.binomial(cf, p) for _ in range(50)])
    sh=np.array([100*x[io].sum()/x.sum() if x.sum()>0 else np.nan for x in ds])
    rows.append(dict(dataset=tag, label=lab, donor=don, disease=s.disease.iloc[0], assay=s.assay.iloc[0],
                     tissue=s.tissue.iloc[0], n_epi=len(s), n_iono=int(io.sum()), pct_iono=100*io.mean(),
                     median_depth=float(np.median(dep)), cftr_total=float(cf.sum()), cftr_iono=float(cf[io].sum()),
                     pct_cftr_iono=100*cf[io].sum()/cf.sum() if cf.sum()>0 else np.nan,
                     pct_cftr_iono_cap4k=float(np.nanmean(sh))))
D=pd.DataFrame(rows).sort_values(['dataset','pct_iono'])
D['enrich']=D.pct_cftr_iono/D.pct_iono
D.to_csv(P+"per_donor_ionocyte_cftr_share_4datasets.csv", index=False)
pd.set_option('display.width',250)
print(D.round(2).to_string(index=False))
