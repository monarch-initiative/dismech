# iter5: Write the markdown summary artifact with the ranked comparison table

import pandas as pd, os, json
os.chdir("/agent/jobs/f1aa4f7b-b25f-4685-9f40-d91b984f4976/provenance")
ROOT="/agent/jobs/f1aa4f7b-b25f-4685-9f40-d91b984f4976"
dz = pd.read_csv(ROOT+"/disease_coverage.csv"); ct = pd.read_csv(ROOT+"/cell_type_coverage.csv")
bp = pd.read_parquet("power_by_disease.parquet"); C = pd.read_parquet("confound_check.parquet")
tri = pd.read_parquet("testable_triples_power.parquet")
dzc = dz.set_index("mondo_id")
rank = dz[dz.comparison_feasible_3v3.fillna(False)].copy()
rank = rank.merge(bp[["c","best_mdes_nom","best_mdes_bonf"]], left_on="mondo_id", right_on="c", how="left")
nct = tri.groupby("c", observed=True)["cell_type_ontology_term_id"].nunique()
rank["n_cell_types"]=rank.mondo_id.map(nct).fillna(0).astype(int)
rank = rank.sort_values(["best_mdes_bonf","total_dis_donors_balanced"], ascending=[True,False])
L=[]
L.append("# Census coverage for dismech: ranked disease-vs-normal comparisons\n")
L.append("Census release **2025-11-08** (`census_version=\"stable\"`, schema 2.4.0, `cellxgene-census` 1.18.0), "
         "Homo sapiens, `is_primary_data == True`, `census_data` experiment only (spatial excluded).\n")
L.append("Base: **96,591,226 cells**, 872 cell-type terms, 187 disease terms, 565 datasets, "
         "14,424 (dataset, donor) pairs, 70 `tissue_general` values. "
         "Adding the 3,042,411 obs of `census_spatial_sequencing` reproduces `summary_cell_counts` "
         "unique_cell_count 99,633,637 exactly.\n")
L.append("## Headline coverage\n")
L.append("| Axis | dismech input | in Census | share |")
L.append("|---|---|---|---|")
L.append("| Cell types (CL terms) | 684 | 435 exact | 63.6% |")
L.append("| Cell-type citations | 11,565 | 10,326 | 89.3% |")
L.append("| Cell types usable in a donor-level comparison | 684 | 171 | 25.0% |")
L.append("| Diseases (MONDO ids) | 4,565 | 88 single-cell (+1 spatial-only) | 1.9% |")
L.append("| dismech entries with an exact disease match | 4,584 | 98 | 2.1% |")
L.append("| Diseases with >= 3 donors per arm in one dataset | 88 matched | 53 | 60% |")
L.append("| ... that survive assay matching | 53 | 51 | 96% |")
L.append("| ... powered for d <= 1.0 genome-wide | 53 | 5 | 9% |\n")
L.append("## Ranked comparisons (>= 3 donors per arm, within one dataset)\n")
L.append("Ranked by smallest detectable Cohen's d at 80% power, Bonferroni alpha 2.5e-6 over 20,000 genes. "
         "`V` is Cramer's V between arm and assay at donor level in the best dataset; `sex gap` is the "
         "absolute difference in female fraction. Both are confounds to model, not disqualifiers.\n")
L.append("| # | Disease | MONDO | Datasets 3v3 | Donors dis/normal | Cell types | d (0.05) | d (2.5e-6) | max V | max sex gap |")
L.append("|---|---|---|---|---|---|---|---|---|---|")
cm = C.groupby("mondo_id").agg(V=("assay_cramersV","max"), sg=("sex_gap","max"))
for i,(_,r) in enumerate(rank.iterrows(), 1):
    v = cm.V.get(r.mondo_id, float("nan")); sg = cm.sg.get(r.mondo_id, float("nan"))
    L.append("| %d | %s | %s | %d | %d / %d | %d | %.2f | %s | %.2f | %.2f |" % (
        i, r.census_label, r.mondo_id, int(r.n_datasets_ge3_both),
        int(r.total_dis_donors_balanced), int(r.total_norm_donors_balanced), r.n_cell_types,
        r["best_mdes_nom"], ("%.2f"%r["best_mdes_bonf"]) if pd.notna(r["best_mdes_bonf"]) else "n/a", v, sg))
L.append("\n## What to use\n")
L.append("- **Well powered genome-wide (5):** Alzheimer disease, schizophrenia, Lewy body dementia, "
         "systemic lupus erythematosus, COVID-19. Alzheimer and COVID-19 carry the strongest assay "
         "imbalance (V = 0.50 and 0.54), so include assay as a covariate.")
L.append("- **Usable for targeted hypotheses at alpha 0.05 (20 total):** adds Parkinson disease, colon "
         "adenocarcinoma, cystic fibrosis, COPD, myelodysplastic syndrome, frontotemporal dementia, "
         "type 1 and type 2 diabetes mellitus, chronic kidney disease, Crohn disease and others.")
L.append("- **Pilot scale only (the remaining 33):** detectable d above 2 genome-wide.")
L.append("- **Matched but not comparable (35):** no normal donors in the same datasets, including "
         "neuroblastoma (372,619 cells), clear cell renal carcinoma (187,792) and triple-negative "
         "breast carcinoma (161,048).")
L.append("- **Melanoma and uveal melanoma** pass 3v3 on donor counts but fail assay matching.")
L.append("- **Renal cell carcinoma MONDO:0005086** exists in Census only as 238,027 spatial spots across 9 datasets.\n")
L.append("## Caveats\n")
L.append("- `donor_id` is unique only within a dataset. Across the Census, 10,751 distinct `donor_id` "
         "strings cover 14,424 (dataset, donor) pairs. Cross-dataset donor totals in "
         "`disease_coverage.csv` are therefore upper bounds (COVID-19 766 pairs vs 683 strings, "
         "Crohn disease 71 vs 37). Every 3v3 criterion here is computed within a single dataset, so it "
         "is unaffected.")
L.append("- `disease_ontology_term_id` can hold several MONDO ids joined by ` || ` (82 such combinations). "
         "A dismech id counts as matched if it is any component; `exact_field_cells` gives the "
         "single-term-only count.")
L.append("- Power is computed from donor counts alone under a two-sample t-test on pseudobulk. It ignores "
         "gene-level dispersion, so it is optimistic.")
L.append("- `summary_cell_counts` pools dissociated and spatial data and should not be used for this audit.\n")
L.append("## Artifacts\n")
L.append("`cell_type_coverage.csv` (684 rows), `disease_coverage.csv` (89 rows), "
         "`disease_proxy_resolution.csv` (4,477 unmatched diseases with nearest Census MONDO ancestor), "
         "`testable_triples.csv` (1,463 testable disease x cell type x dataset triples with detectable d).")
txt="\n".join(L)
open(ROOT+"/coverage_summary.md","w").write(txt)
open("coverage_summary.md","w").write(txt)
print(txt[:3000])
print("...\n[total %d chars, %d ranked rows]"%(len(txt), len(rank)))
