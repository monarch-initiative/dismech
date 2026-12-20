# iter9: Check which carina epithelial cells fall inside the two read windows

import numpy as np, pandas as pd
P="/agent/jobs/ee66acd2-caef-43bf-91c6-fcf8ac164fd6/provenance/"
ob=pd.read_parquet(P+"carina_all_obs.parquet")
dA=np.load(P+"carinaNormal_X.npz")["d"]; dB=np.load(P+"cfTrachea_X.npz")["d"]
for nm,dd in [("normalRead",dA),("cfRead",dB)]:
    print(nm, dd.min(), dd.max(), len(np.unique(dd)))
for dis,sub in ob.groupby("disease"):
    print(dis, sub.soma_joinid.min(), sub.soma_joinid.max(), len(sub))
# cells inside each window
inA=(ob.soma_joinid>=dA.min())&(ob.soma_joinid<=dA.max())
inB=(ob.soma_joinid>=dB.min())&(ob.soma_joinid<=dB.max())
print("in normal window:",inA.sum()," in cf window:",inB.sum()," either:",(inA|inB).sum())
print(ob[~(inA|inB)].groupby(["disease","donor_id"]).size())
