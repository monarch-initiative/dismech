# iter1: Disease coverage table for dismech MONDO ids present in Census

import pandas as pd, numpy as np
m = pd.read_parquet("obs_master.parquet")
ds_in = pd.read_csv(data_files[1]["path"], sep="\t")
lab_dz = pd.read_parquet("lab_dz.parquet")
m["dz"] = m.disease_ontology_term_id.astype(str)
NORMAL="PATO:0000461"
mm = m.assign(dz_comp=m.dz.str.split(" || ", regex=False)).explode("dz_comp")

norm = m[m.dz==NORMAL]
dsnorm = norm.drop_duplicates(["dataset_id","donor_id"]).groupby("dataset_id", observed=True).size()
dsnorm_cells = norm.groupby("dataset_id", observed=True)["n"].sum()

dis_ids = sorted(set(ds_in.mondo_id.dropna().unique()))
cens_comp = set(mm.dz_comp.unique()); cens_exact = set(m.dz.unique())
hits = sorted([d for d in dis_ids if d in cens_comp])
print("dismech entries:", len(ds_in), "distinct MONDO ids:", len(dis_ids))
print("matched as census disease component:", len(hits),
      "| matched as exact whole field:", len([d for d in dis_ids if d in cens_exact]))

rows=[]
sub = mm[mm.dz_comp.isin(hits)]
for mid, d in sub.groupby("dz_comp", observed=True):
    dsets = d.dataset_id.unique()
    don = len(d.drop_duplicates(["dataset_id","donor_id"]))
    nn = dsnorm.reindex(dsets).fillna(0)
    rows.append(dict(mondo_id=mid, cells=int(d.n.sum()), donors=don, datasets=len(dsets),
        n_tissue_general=d.tissue_general.nunique(),
        tissue_general="; ".join(sorted(d.tissue_general.astype(str).unique())),
        exact_field_cells=int(m.loc[m.dz==mid,"n"].sum()),
        datasets_with_normal=int((nn>0).sum()), normal_donors_same_datasets=int(nn.sum()),
        normal_cells_same_datasets=int(dsnorm_cells.reindex(dsets).fillna(0).sum())))
dcov = pd.DataFrame(rows).sort_values("cells", ascending=False)
dcov["census_label"] = dcov.mondo_id.map(dict(zip(lab_dz.ontology_term_id, lab_dz.label)))
dcov.to_parquet("dz_cov_raw.parquet", index=False)
print(dcov.head(30)[["mondo_id","census_label","cells","donors","datasets","n_tissue_general","datasets_with_normal","normal_donors_same_datasets"]].to_string())
