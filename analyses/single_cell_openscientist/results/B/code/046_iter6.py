# iter6: Tier dismech cell types by what Census supports and rank citation-weighted coverage gaps

import pandas as pd, numpy as np, json
import matplotlib.pyplot as plt

ct = pd.read_csv("cell_type_coverage.csv")
dz = pd.read_csv("disease_coverage.csv")
mn = pd.read_parquet("mondo_names.parquet")

# ---- 1. repair the missing dismech/census labels for 4 MONDO ids ----
missing = dz[dz["census_label"].isna() | dz["dismech_label"].isna()]
fix = {}
for m in missing["mondo_id"]:
    nm = mn.loc[m, "mondo_name"] if m in mn.index else None
    fix[m] = nm
print("label repair:", fix)

# ---- 2. tier every dismech cell type by what Census can actually support ----
def tier(r):
    if r["n_testable_triples"] > 0: return "A testable donor-level"
    if r["in_census_exact"] and r["disease_cells"] >= 1000: return "B present, disease cells, no 3v3"
    if r["in_census_exact"]: return "C present, <1000 disease cells"
    if r["census_descendant_cells"] > 0: return "D absent, descendants only"
    if r["nearest_census_ancestor_cells"] > 0: return "E absent, ancestor only"
    return "F unresolvable"

ct["n_testable_triples"] = ct["n_testable_triples"].fillna(0)
ct["disease_cells"] = ct["disease_cells"].fillna(0)
ct["census_descendant_cells"] = ct["census_descendant_cells"].fillna(0)
ct["nearest_census_ancestor_cells"] = ct["nearest_census_ancestor_cells"].fillna(0)
ct["tier"] = ct.apply(tier, axis=1)

tab = ct.groupby("tier").agg(n_terms=("cl_id", "size"), citations=("n_entries", "sum")).reset_index()
tab["pct_terms"] = (100*tab["n_terms"]/len(ct)).round(1)
tab["pct_citations"] = (100*tab["citations"]/ct["n_entries"].sum()).round(1)
print(tab.to_string(index=False))
print("total terms", len(ct), "total citations", ct["n_entries"].sum())

# ---- 3. the biggest coverage gaps, weighted by how often dismech cites them ----
gap = ct[ct["tier"] != "A testable donor-level"].sort_values("n_entries", ascending=False)
cols = ["cl_id","dismech_label","n_entries","tier","total_cells","disease_cells",
        "nearest_census_ancestor_label","census_descendant_cells"]
print("\nTop 25 citation-weighted gaps:")
print(gap[cols].head(25).to_string(index=False))
gap.to_csv("cell_type_gaps.csv", index=False)

# citations recoverable if you accept a descendant roll-up or an ancestor fallback
dd = ct[ct["tier"]=="D absent, descendants only"]["n_entries"].sum()
ee = ct[ct["tier"]=="E absent, ancestor only"]["n_entries"].sum()
print(f"\ncitations recoverable via descendants: {dd}; via ancestor fallback only: {ee}")
json.dump({"tier_table": tab.to_dict("records"), "label_fix": fix}, open("tier_table.json","w"))
