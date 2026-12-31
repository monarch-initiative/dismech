# iter3: Build per-dataset expression shards capped at 12k cells, force-keeping ionocytes and CF cells

import time, numpy as np, pandas as pd
t0=time.time()
r = pd.read_parquet("work_cells.parquet")
ION={"CL:0017000","CL:0005006"}
r["is_iono"]=r.cell_type_ontology_term_id.isin(ION)
per = r.groupby("dataset_id").agg(n=("soma_joinid","size"), iono=("is_iono","sum"),
      donors=("donor_id","nunique"), lo=("soma_joinid","min"), hi=("soma_joinid","max"))
per["span"]=per.hi-per.lo
print(per.sort_values("iono",ascending=False).to_string())
# build per-dataset shards with a hard cap, force-keeping ionocytes and CF cells
rng=np.random.default_rng(1)
u=rng.random(len(r))
grp=pd.factorize(pd.Series(list(zip(r.dataset_id,r.donor_id,r.cell_type_ontology_term_id))))[0]
ordr=np.lexsort((u,grp)); srt=grp[ordr]
new=np.r_[True, srt[1:]!=srt[:-1]]; idx=np.arange(len(r))
start=np.maximum.accumulate(np.where(new, idx,0)); rank=np.empty(len(r),dtype=np.int64); rank[ordr]=idx-start
r["rk"]=rank
r["force"]= r.is_iono | (r.disease=="cystic fibrosis")
shards={}
for ds,sub in r.groupby("dataset_id"):
    for cap in [150,100,60,40,25,15,10,6,3,2,1]:
        sel = sub[(sub.rk<cap)|sub.force]
        if len(sel)<=12000: break
    shards[ds]=sel
sh = pd.concat(shards.values()).sort_values("soma_joinid").reset_index(drop=True)
sh.to_parquet("shards.parquet")
print("\nshard sizes:"); print(sh.groupby("dataset_id").size().to_string())
print("total shard cells:", len(sh), "iono:", int(sh.is_iono.sum()), "CF:", int((sh.disease=='cystic fibrosis').sum()), round(time.time()-t0,1))
