# iter2: Build capped subsample of airway epithelial cells for panel X read

import time, numpy as np, pandas as pd
t0=time.time()
r = pd.read_parquet("work_cells.parquet")
ION = {"CL:0017000","CL:0005006"}
r["is_iono"]=r.cell_type_ontology_term_id.isin(ION)
CAP=150
rng = np.random.default_rng(0)
key = pd.factorize(pd.Series(list(zip(r.dataset_id, r.donor_r if False else r.donor_id, r.cell_type_ontology_term_id))))[0]
r["grp"]=key
u = rng.random(len(r))
r["rk"] = r.assign(u=u).groupby("grp")["grp"].cumcount()  # placeholder
ordr = np.lexsort((u, r["grp"].to_numpy()))
rank = np.empty(len(r),dtype=np.int64)
srt_grp = r["grp"].to_numpy()[ordr]
# rank within group
newgrp = np.r_[True, srt_grp[1:]!=srt_grp[:-1]]
idx = np.arange(len(r))
start = np.maximum.accumulate(np.where(newgrp, idx, 0))
rank[ordr] = idx - start
r["rk"]=rank
keep = (r.rk < CAP) | r.is_iono | (r.disease=="cystic fibrosis")
samp = r[keep].sort_values("soma_joinid").reset_index(drop=True)
CH=50000
samp["chunk"]=np.arange(len(samp))//CH
samp.drop(columns=["grp"]).to_parquet("sample_cells.parquet")
print("sampled:",len(samp),"chunks:",samp.chunk.nunique(),"iono:",int(samp.is_iono.sum()),
      "CF:",int((samp.disease=='cystic fibrosis').sum()),"donors:",samp.donor_id.nunique(), round(time.time()-t0,1))
print(samp.groupby("chunk").size())
