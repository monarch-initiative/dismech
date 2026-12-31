# iter1: Write cell_type_coverage.csv and disease_coverage.csv

import pandas as pd, numpy as np, os
ROOT="/agent/jobs/f1aa4f7b-b25f-4685-9f40-d91b984f4976"
m = pd.read_parquet("obs_master.parquet"); m["dz"]=m.disease_ontology_term_id.astype(str)
NORMAL="PATO:0000461"
mm = m.assign(dz_comp=m.dz.str.split(" || ", regex=False)).explode("dz_comp")
ct_in = pd.read_csv(data_files[0]["path"], sep="\t")
lab_ct = pd.read_parquet("lab_ct.parquet"); names = pd.read_parquet("cl_names.parquet")["cl_name"].to_dict()
R = pd.read_parquet("absent_resolution.parquet"); base = pd.read_parquet("ct_cov_raw.parquet")

# corrected: distinct MONDO disease components with >=100 cells of that cell type
dzc = mm[mm.dz_comp!=NORMAL].groupby(["cell_type_ontology_term_id","dz_comp"], observed=True)["n"].sum().reset_index()
n100 = dzc[dzc.n>=100].groupby("cell_type_ontology_term_id").size()
base["n_diseases_ge100"] = base.cl_id.map(n100).fillna(0).astype(int)
base["census_label"] = base.cl_id.map(dict(zip(lab_ct.ontology_term_id, lab_ct.label)))
ctcov = base.merge(R.drop(columns=["note"]).rename(columns={"cl_id_current":"cl_id_current_CL"}), on="cl_id", how="left")
ctcov["dismech_label"]=ctcov["label"]; ctcov["cl_label_in_CL"]=ctcov.cl_id.map(names)
ctcov = ctcov[["cl_id","dismech_label","cl_label_in_CL","n_entries","in_census_exact","census_label",
   "total_cells","normal_cells","disease_cells","n_diseases_ge100","n_datasets","n_donors","n_disease_donors",
   "n_tissue_general","nearest_census_ancestor","nearest_census_ancestor_label","nearest_census_ancestor_cells",
   "ancestor_distance","n_census_descendants","census_descendant_cells","top_census_descendant",
   "top_census_descendant_label"]].sort_values("n_entries", ascending=False)
ctcov.to_csv("cell_type_coverage.csv", index=False)
ctcov.to_csv(ROOT+"/cell_type_coverage.csv", index=False)

D = pd.read_parquet("dz_cov_raw.parquet"); B = pd.read_parquet("balanced.parquet")
ds_in = pd.read_csv(data_files[1]["path"], sep="\t")
ne = ds_in.groupby("mondo_id").agg(n_dismech_entries=("entry","nunique"),
                                   dismech_label=("mondo_label","first"))
dzcov = D.merge(B, on="mondo_id", how="left").merge(ne, left_on="mondo_id", right_index=True, how="left")
dzcov["comparison_feasible_3v3"] = dzcov.n_datasets_ge3_both.fillna(0).astype(int)>0
dzcov = dzcov[["mondo_id","dismech_label","census_label","n_dismech_entries","cells","exact_field_cells",
  "donors","datasets","n_tissue_general","tissue_general","datasets_with_normal","normal_donors_same_datasets",
  "normal_cells_same_datasets","comparison_feasible_3v3","n_datasets_ge3_both","best_dataset",
  "max_dis_donors_in_balanced_ds","norm_donors_in_best_ds","total_dis_donors_balanced",
  "total_norm_donors_balanced","dis_cells_balanced"]].sort_values("cells", ascending=False)
dzcov.to_csv("disease_coverage.csv", index=False)
dzcov.to_csv(ROOT+"/disease_coverage.csv", index=False)
print(ctcov.shape, dzcov.shape)
print("--- headline numbers ---")
print("census primary human cells aggregated:", m.n.sum())
print("dismech CL terms:", len(ctcov), "exact in census:", int(ctcov.in_census_exact.sum()))
print("dismech CL terms with >=1000 disease cells:", int((ctcov.disease_cells>=1000).sum()))
print("dismech CL terms with 0 cells:", int((ctcov.total_cells==0).sum()))
print("dismech MONDO ids:", ds_in.mondo_id.nunique(), "matched:", len(dzcov),
      "feasible 3v3:", int(dzcov.comparison_feasible_3v3.sum()))
print("dismech entries covered by a matched disease:", int(dzcov.n_dismech_entries.sum()))
print(dzcov.head(8).to_string())
