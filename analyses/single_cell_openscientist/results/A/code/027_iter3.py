# iter3: Map joinid spans and density of HLCA CF cells and ionocytes to design narrow-window reads

import time, numpy as np, pandas as pd
sh = pd.read_parquet("shards.parquet")
r  = pd.read_parquet("work_cells.parquet")
ION={"CL:0017000","CL:0005006"}
H='9f222629-9e39-47d0-b83f-e08d610c7479'
h = r[r.dataset_id==H].copy(); h["is_iono"]=h.cell_type_ontology_term_id.isin(ION)
print("HLCA airway-epi cells:",len(h),"span",h.soma_joinid.min(),h.soma_joinid.max())
cf = h[h.disease=="cystic fibrosis"]
print("HLCA CF cells:",len(cf),"span",cf.soma_joinid.min(),cf.soma_joinid.max(),
      "width",cf.soma_joinid.max()-cf.soma_joinid.min())
io = h[h.is_iono]
print("HLCA ionocytes:",len(io),"span",io.soma_joinid.min(),io.soma_joinid.max())
# how dense is the CF block?
cfs=np.sort(cf.soma_joinid.to_numpy())
print("CF cells: n unique joinid windows of 50k:", len(np.unique(cfs//50000)))
print("HLCA ionocytes: n 50k-windows:", len(np.unique(np.sort(io.soma_joinid.to_numpy())//50000)))
# per-dataset shard span summary
g = sh.groupby("dataset_id").agg(n=("soma_joinid","size"),lo=("soma_joinid","min"),hi=("soma_joinid","max"))
g["span"]=g.hi-g.lo; g["density"]=g.n/(g.span+1)
print(g.sort_values("span").to_string())
