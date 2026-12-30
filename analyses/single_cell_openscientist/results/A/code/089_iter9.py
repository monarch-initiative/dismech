# iter9: Join normal carina and CF carina expression into one cells x 13 gene matrix

import numpy as np, pandas as pd
P="/agent/jobs/ee66acd2-caef-43bf-91c6-fcf8ac164fd6/provenance/"
ob=pd.read_parquet(P+"carina_epi_obs.parquet")
pv=pd.read_parquet(P+"panel_var_cf.parquet")[["soma_joinid","feature_name"]]
gids=list(pv.soma_joinid); gname=list(pv.feature_name)
gpos={g:i for i,g in enumerate(gids)}

def build(npz):
    z=np.load(npz); return z["d"],z["g"],z["v"]

dA,gA,vA=build(P+"carinaNormal_X.npz")
dB,gB,vB=build(P+"cfTrachea_X.npz")
d=np.concatenate([dA,dB]); g=np.concatenate([gA,gB]); v=np.concatenate([vA,vB])
print("entries",len(d),"unique cells with any panel count",len(np.unique(d)))

ob=ob.reset_index(drop=True)
rowpos=pd.Series(np.arange(len(ob)),index=ob.soma_joinid.values)
m=pd.Index(d).isin(rowpos.index)
print("entries matched to obs:",m.sum(),"of",len(d))
r=rowpos.reindex(d[m]).values.astype(int)
c=np.array([gpos[x] for x in g[m]])
X=np.zeros((len(ob),13),dtype=np.float32)
np.add.at(X,(r,c),v[m])
ob_cov=ob.soma_joinid.isin(np.unique(d)).values
print("obs cells covered by read:",ob_cov.sum(),"of",len(ob))
np.save(P+"carina_all_X.npy",X)
ob.to_parquet(P+"carina_all_obs.parquet")
print(ob.groupby(["disease","donor_id"]).size())
