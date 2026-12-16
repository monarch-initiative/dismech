# iter4: Finalize both CSV artifacts with confound, power, rarity and spatial columns

import pandas as pd, numpy as np, json, os
os.chdir("/agent/jobs/f1aa4f7b-b25f-4685-9f40-d91b984f4976/provenance")
ROOT="/agent/jobs/f1aa4f7b-b25f-4685-9f40-d91b984f4976"
m=pd.read_parquet("obs_master.parquet"); sp=pd.read_parquet("obs_spatial.parquet")
ct_in=pd.read_csv(data_files[0]["path"], sep="\t"); ds_in=pd.read_csv(data_files[1]["path"], sep="\t")
rare=set(json.load(open("mondo_rare.json")))
tri=pd.read_parquet("testable_triples_power.parquet")
C=pd.read_parquet("confound_check.parquet"); bp=pd.read_parquet("power_by_disease.parquet")
A=pd.read_parquet("mondo_unmatched_resolution.parquet")

# ---------- cell_type_coverage.csv ----------
ctc = pd.read_csv("cell_type_coverage.csv")
spct = sp.groupby("cell_type_ontology_term_id", observed=True)["n"].sum()
ctc["spatial_spots"]=ctc.cl_id.map(spct).fillna(0).astype(int)
ctc["in_census_spatial"]=ctc.spatial_spots>0
tp = tri.groupby("cell_type_ontology_term_id", observed=True).agg(
    n_testable_diseases=("c","nunique"), n_testable_triples=("dataset_id","size"),
    best_mdes_bonferroni20k=("mdes_d_bonferroni20k","min")).reset_index()
ctc = ctc.merge(tp, left_on="cl_id", right_on="cell_type_ontology_term_id", how="left").drop(columns=["cell_type_ontology_term_id"])
ctc["n_testable_diseases"]=ctc.n_testable_diseases.fillna(0).astype(int)
ctc["n_testable_triples"]=ctc.n_testable_triples.fillna(0).astype(int)
ctc["census_version"]="2025-11-08"
ctc.to_csv("cell_type_coverage.csv", index=False); ctc.to_csv(ROOT+"/cell_type_coverage.csv", index=False)
print("cell_type_coverage.csv", ctc.shape, list(ctc.columns))
print("dismech cell types usable in >=1 disease comparison:", int((ctc.n_testable_diseases>0).sum()))

# ---------- disease_coverage.csv ----------
dzc = pd.read_csv("disease_coverage.csv")
cc = C.groupby("mondo_id", observed=True).agg(
    qualifying_dataset_pairs=("dataset_id","nunique"),
    assay_matched_datasets=("clean_3v3","sum"),
    max_assay_cramersV=("assay_cramersV","max"), max_sex_gap=("sex_gap","max")).reset_index()
dzc = dzc.merge(cc, on="mondo_id", how="left").merge(
    bp[["c","n_triples","best_mdes_nom","best_mdes_bonf"]].rename(
        columns={"c":"mondo_id","n_triples":"n_testable_cell_type_dataset_triples",
                 "best_mdes_nom":"best_detectable_d_alpha0.05","best_mdes_bonf":"best_detectable_d_bonferroni20k"}),
    on="mondo_id", how="left")
dzc["mondo_rare_subset"]=dzc.mondo_id.isin(rare)
dzc["assay_matched_3v3"]=dzc.assay_matched_datasets.fillna(0)>0
spdz = (sp.assign(c=sp.disease_ontology_term_id.astype(str).str.split(" || ", regex=False)).explode("c")
          .groupby("c", observed=True)["n"].sum())
dzc["spatial_spots"]=dzc.mondo_id.map(spdz).fillna(0).astype(int)
dzc["census_version"]="2025-11-08"
# append the spatial-only disease as a row flagged as single-cell absent
extra = pd.DataFrame([dict(mondo_id="MONDO:0005086", dismech_label="renal cell carcinoma",
    census_label="renal cell carcinoma", n_dismech_entries=int(ds_in[ds_in.mondo_id=="MONDO:0005086"].entry.nunique()),
    cells=0, exact_field_cells=0, donors=0, datasets=0, n_tissue_general=0, tissue_general="",
    datasets_with_normal=0, normal_donors_same_datasets=0, normal_cells_same_datasets=0,
    comparison_feasible_3v3=False, n_datasets_ge3_both=0, best_dataset="", max_dis_donors_in_balanced_ds=0,
    norm_donors_in_best_ds=0, total_dis_donors_balanced=0, total_norm_donors_balanced=0, dis_cells_balanced=0,
    mondo_rare_subset=("MONDO:0005086" in rare), assay_matched_3v3=False,
    spatial_spots=int(spdz.get("MONDO:0005086",0)), census_version="2025-11-08")])
dzc = pd.concat([dzc, extra], ignore_index=True).sort_values("cells", ascending=False)
dzc.to_csv("disease_coverage.csv", index=False); dzc.to_csv(ROOT+"/disease_coverage.csv", index=False)
print("disease_coverage.csv", dzc.shape)
A.rename(columns={"nearest_census_disease":"nearest_census_mondo"}).to_csv(ROOT+"/disease_proxy_resolution.csv", index=False)
tri.to_csv(ROOT+"/testable_triples.csv", index=False)
print("wrote disease_proxy_resolution.csv (%d rows) and testable_triples.csv (%d rows)"%(len(A), len(tri)))
