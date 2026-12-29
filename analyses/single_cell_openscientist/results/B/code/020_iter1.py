# iter1: Rank dismech diseases by within-dataset donor-level disease-vs-normal feasibility

import pandas as pd, numpy as np
m = pd.read_parquet("obs_master.parquet")
m["dz"]=m.disease_ontology_term_id.astype(str)
NORMAL="PATO:0000461"
mm = m.assign(dz_comp=m.dz.str.split(" || ", regex=False)).explode("dz_comp")
ds_in = pd.read_csv(data_files[1]["path"], sep="\t")
dis_ids = set(ds_in.mondo_id.dropna())

# donor-level table: one row per (dataset, donor, dz_comp)
dd = mm.groupby(["dz_comp","dataset_id","donor_id"], observed=True)["n"].sum().reset_index()
# normal donors per dataset
nd = dd[dd.dz_comp==NORMAL].groupby("dataset_id", observed=True)["donor_id"].nunique()
rows=[]
for mid, d in dd[dd.dz_comp.isin(dis_ids)].groupby("dz_comp", observed=True):
    per = d.groupby("dataset_id", observed=True).agg(dis_donors=("donor_id","nunique"), dis_cells=("n","sum"))
    per["norm_donors"]=nd.reindex(per.index).fillna(0).astype(int)
    ok = per[(per.dis_donors>=3)&(per.norm_donors>=3)]
    rows.append(dict(mondo_id=mid,
        n_datasets_ge3_both=len(ok),
        best_dataset=(ok.sort_values("dis_donors",ascending=False).index[0] if len(ok) else ""),
        max_dis_donors_in_balanced_ds=int(ok.dis_donors.max()) if len(ok) else 0,
        norm_donors_in_best_ds=int(ok.sort_values("dis_donors",ascending=False).norm_donors.iloc[0]) if len(ok) else 0,
        total_dis_donors_balanced=int(ok.dis_donors.sum()), total_norm_donors_balanced=int(ok.norm_donors.sum()),
        dis_cells_balanced=int(ok.dis_cells.sum())))
B = pd.DataFrame(rows)
B.to_parquet("balanced.parquet", index=False)
print("dismech diseases with >=1 dataset having >=3 donors per arm:", (B.n_datasets_ge3_both>0).sum(), "of", len(B))
lab_dz = pd.read_parquet("lab_dz.parquet")
B["label"]=B.mondo_id.map(dict(zip(lab_dz.ontology_term_id, lab_dz.label)))
print(B[B.n_datasets_ge3_both>0].sort_values(["total_dis_donors_balanced"],ascending=False).head(40).to_string())
