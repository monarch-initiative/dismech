# iter6: Assess joinid contiguity of selected HLCA cells to design slice reads

import pandas as pd, numpy as np
P="/agent/jobs/ee66acd2-caef-43bf-91c6-fcf8ac164fd6/provenance/"
sel=pd.read_parquet(P+"hlca_lung_sel.parquet").sort_values("soma_joinid").reset_index(drop=True)
j=sel.soma_joinid.values
print("n",len(j),"range",j.min(),j.max())
# donor contiguity
d=sel.groupby(['donor_id','disease']).soma_joinid.agg(['min','max','count'])
d['span']=d['max']-d['min']+1
d['density']=d['count']/d['span']
print(d.sort_values('count',ascending=False).head(15).to_string())
# window density
W=30000
start=(j.min()//W)*W
bins=((j-start)//W).astype(int)
vc=pd.Series(bins).value_counts().sort_values(ascending=False)
cum=vc.cumsum()/len(j)
print("\ntop windows:", vc.head(15).to_dict())
print("n windows to cover 80%:", (cum<0.8).sum()+1, "total windows with cells:", len(vc))
