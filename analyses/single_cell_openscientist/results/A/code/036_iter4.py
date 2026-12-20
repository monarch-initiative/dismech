# iter4: Check whether HLCA cystic fibrosis cells and ionocytes cluster into readable joinid runs

import numpy as np, pandas as pd
r=pd.read_parquet("work_cells.parquet")
H='9f222629-9e39-47d0-b83f-e08d610c7479'
h=r[r.dataset_id==H]
ION={"CL:0017000","CL:0005006"}
cf=np.sort(h.loc[h.disease=="cystic fibrosis","soma_joinid"].to_numpy())
io=np.sort(h.loc[h.cell_type_ontology_term_id.isin(ION),"soma_joinid"].to_numpy())
def runs(a, gap=35000):
    br=np.where(np.diff(a)>gap)[0]
    st=np.r_[0,br+1]; en=np.r_[br,len(a)-1]
    return pd.DataFrame({"lo":a[st],"hi":a[en],"n":en-st+1,"span":a[en]-a[st]})
for nm,a in [("CF",cf),("ionocyte",io)]:
    R=runs(a); print(nm,"cells",len(a),"runs(gap>35k):",len(R),"total span to cover:",int(R.span.sum()))
# how much CF/ionocyte yield per 35k window across HLCA?
w=35000
hb=h.assign(win=(h.soma_joinid-h.soma_joinid.min())//w)
agg=hb.groupby("win").agg(n_epi=("soma_joinid","size"),
    n_cf=("disease",lambda s:(s=="cystic fibrosis").sum()),
    n_io=("cell_type_ontology_term_id",lambda s:s.isin(ION).sum()))
agg=agg.sort_values(["n_io","n_cf"],ascending=False)
print("\nHLCA 35k-windows:",len(agg),"| best windows by ionocyte yield:")
print(agg.head(8).to_string())
print("\ntop-4 windows cumulative: epi",int(agg.head(4).n_epi.sum()),"CF",int(agg.head(4).n_cf.sum()),"iono",int(agg.head(4).n_io.sum()))
print("median per window: epi",agg.n_epi.median(),"CF",agg.n_cf.median(),"iono",agg.n_io.median())
