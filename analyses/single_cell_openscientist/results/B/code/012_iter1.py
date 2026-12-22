# iter1: Build cell-type coverage table from master obs aggregate

import pandas as pd, numpy as np
m = pd.read_parquet("obs_master.parquet")
ct_in = pd.read_csv(data_files[0]["path"], sep="\t")
lab_ct = pd.read_parquet("lab_ct.parquet"); lab_dz = pd.read_parquet("lab_dz.parquet")

# disease field can be multi-valued "A || B"; define normal flag
m["is_normal"] = m.disease_ontology_term_id.astype(str).eq("PATO:0000461")
print("normal cells:", m.loc[m.is_normal,"n"].sum(), "disease cells:", m.loc[~m.is_normal,"n"].sum())

# --- cell type coverage ---
cens_ct = set(m.cell_type_ontology_term_id.unique())
g_tot = m.groupby("cell_type_ontology_term_id", observed=True)["n"].sum()
g_dis = m[~m.is_normal].groupby("cell_type_ontology_term_id", observed=True)["n"].sum()
# distinct diseases (non-normal disease term strings) with >=100 cells of that type
dz = m[~m.is_normal].groupby(["cell_type_ontology_term_id","disease_ontology_term_id"], observed=True)["n"].sum().reset_index()
dz100 = dz[dz.n>=100].groupby("cell_type_ontology_term_id").size()
g_ds = m.groupby("cell_type_ontology_term_id", observed=True)["dataset_id"].nunique()
g_dn = m.groupby("cell_type_ontology_term_id", observed=True).apply(lambda d: d.set_index(["dataset_id","donor_id"]).index.nunique(), include_groups=False)
# donors with disease != normal
g_dn_dis = m[~m.is_normal].groupby("cell_type_ontology_term_id", observed=True).apply(lambda d: d.set_index(["dataset_id","donor_id"]).index.nunique(), include_groups=False)
g_ti = m.groupby("cell_type_ontology_term_id", observed=True)["tissue_general"].nunique()

out = ct_in.copy()
out["in_census_exact"] = out.cl_id.isin(cens_ct)
out["census_label"] = out.cl_id.map(dict(zip(lab_ct.ontology_term_id, lab_ct.label)))
for name, s in [("total_cells",g_tot),("disease_cells",g_dis),("n_datasets",g_ds),
                ("n_donors",g_dn),("n_disease_donors",g_dn_dis),("n_tissue_general",g_ti),
                ("n_diseases_ge100",dz100)]:
    out[name] = out.cl_id.map(s).fillna(0).astype("int64")
out["normal_cells"] = out.total_cells - out.disease_cells
print(out.in_census_exact.value_counts())
print(out.head(20).to_string())
out.to_parquet("ct_cov_raw.parquet", index=False)
print("dismech terms absent from Census:", (~out.in_census_exact).sum(), "of", len(out))
print("coverage of dismech entry-weighted citations:",
      out.loc[out.in_census_exact,"n_entries"].sum()/out.n_entries.sum())
