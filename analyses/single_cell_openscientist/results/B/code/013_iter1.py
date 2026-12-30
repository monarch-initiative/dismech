# iter1: Build disease coverage table: dismech MONDO ids matched to Census

import pandas as pd, numpy as np
m = pd.read_parquet("obs_master.parquet")
ds_in = pd.read_csv(data_files[1]["path"], sep="\t")
lab_dz = pd.read_parquet("lab_dz.parquet")
m["dz"] = m.disease_ontology_term_id.astype(str)
NORMAL="PATO:0000461"
print("multi-valued disease fields in census:", sorted([x for x in m.dz.unique() if "||" in x])[:10])
print("n multi:", sum("||" in x for x in m.dz.unique()))

# exploded component view
mm = m.copy()
mm["dz_comp"] = mm.dz.str.split(" || ", regex=False)
mm = mm.explode("dz_comp")
print("exploded rows", len(mm), "distinct components", mm.dz_comp.nunique())

# dataset -> normal donor count
dsnorm = m[m.dz==NORMAL].groupby("dataset_id", observed=True).apply(
    lambda d: d.set_index(["dataset_id","donor_id"]).index.nunique(), include_groups=False)
dsnorm_cells = m[m.dz==NORMAL].groupby("dataset_id", observed=True)["n"].sum()

dis_ids = sorted(set(ds_in.mondo_id.dropna().unique()))
print("dismech distinct MONDO ids:", len(dis_ids))
cens_comp = set(mm.dz_comp.unique())
cens_exact = set(m.dz.unique())
hits = [d for d in dis_ids if d in cens_comp]
print("dismech MONDO ids present as a Census disease component:", len(hits))
print("present as exact whole field:", len([d for d in dis_ids if d in cens_exact]))

rows=[]
sub = mm[mm.dz_comp.isin(hits)]
for mid, d in sub.groupby("dz_comp", observed=True):
    dsets = d.dataset_id.unique()
    don = d.set_index(["dataset_id","donor_id"]).index.nunique()
    nd = int(dsnorm.reindex(dsets).fillna(0).sum())
    nds_with_norm = int((dsnorm.reindex(dsets).fillna(0)>0).sum())
    rows.append(dict(mondo_id=mid, cells=int(d.n.sum()), donors=don, datasets=len(dsets),
        tissue_general="; ".join(sorted(d.tissue_general.astype(str).unique())),
        n_tissue_general=d.tissue_general.nunique(),
        exact_field_cells=int(m[m.dz==mid].n.sum()),
        datasets_with_normal=nds_with_norm, normal_donors_same_datasets=nd,
        normal_cells_same_datasets=int(dsnorm_cells.reindex(dsets).fillna(0).sum())))
dcov = pd.DataFrame(rows)
dcov["census_label"] = dcov.mondo_id.map(dict(zip(lab_dz.ontology_term_id, lab_dz.label)))
dcov = dcov.sort_values("cells", ascending=False)
dcov.to_parquet("dz_cov_raw.parquet", index=False)
print(dcov.head(25).to_string())
