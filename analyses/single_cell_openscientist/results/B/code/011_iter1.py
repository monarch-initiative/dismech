# iter1: Merge obs aggregates into master table and extract label maps

import pandas as pd, os
COLS = ["cell_type_ontology_term_id","disease_ontology_term_id","dataset_id","donor_id","tissue_general"]
parts=[pd.read_parquet(f) for f in ["obsagg_000.parquet","obsagg_040.parquet","obsagg_100.parquet"]]
m = pd.concat(parts)
m = m.groupby(COLS, observed=True)["n"].sum().reset_index()
print("master rows:", len(m), "total cells:", m["n"].sum())
m.to_parquet("obs_master.parquet", index=False)
print("distinct CL:", m.cell_type_ontology_term_id.nunique(),
      "distinct disease:", m.disease_ontology_term_id.nunique(),
      "datasets:", m.dataset_id.nunique(),
      "donors(ds,donor):", m.groupby(["dataset_id","donor_id"], observed=True).ngroups,
      "tissue_general:", m.tissue_general.nunique())
scc = pd.read_parquet("summary_cell_counts.parquet")
h = scc[scc.organism=="homo_sapiens"]
lab_ct = h[h.category=="cell_type"][["ontology_term_id","label"]].drop_duplicates()
lab_dz = h[h.category=="disease"][["ontology_term_id","label"]].drop_duplicates()
lab_ct.to_parquet("lab_ct.parquet", index=False); lab_dz.to_parquet("lab_dz.parquet", index=False)
print("census CL labels:", len(lab_ct), "census disease labels:", len(lab_dz))
print(h[h.category=="disease"].sort_values("unique_cell_count", ascending=False)[["label","ontology_term_id","unique_cell_count"]].head(15).to_string())
