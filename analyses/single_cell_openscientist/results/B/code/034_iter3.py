# iter3: Tier dismech entries by how closely Census can stand in for the disease

import pandas as pd, numpy as np, os, json
os.chdir("/agent/jobs/f1aa4f7b-b25f-4685-9f40-d91b984f4976/provenance")
A = pd.read_parquet("mondo_unmatched_resolution.parquet")
names = pd.read_parquet("mondo_names.parquet")["mondo_name"].to_dict()
ds_in = pd.read_csv(data_files[1]["path"], sep="\t")
A["dismech_label"]=A.mondo_id.map(dict(zip(ds_in.mondo_id, ds_in.mondo_label)))
best = pd.read_parquet("best_assay_matched.parquet")
feas = set(best.mondo_id)
A["ancestor_has_3v3_design"]=A.nearest_census_disease.isin(feas)
d1 = A[A.distance==1]
print("distance-1 proxies: %d, of which ancestor supports a 3v3 design: %d"%(len(d1), int(d1.ancestor_has_3v3_design.sum())))
print(d1[d1.ancestor_has_3v3_design].sort_values("ancestor_cells",ascending=False)
      [["mondo_id","dismech_label","nearest_census_disease_label","ancestor_cells"]].head(20).to_string())
print("\nunmatched with ancestor that supports a 3v3 design, any distance:", int(A.ancestor_has_3v3_design.sum()))
A.to_parquet("mondo_unmatched_resolution.parquet", index=False)

# how many dismech ENTRIES does each tier cover
tot_e = ds_in.entry.nunique()
hit_ids = set(pd.read_csv("disease_coverage.csv").mondo_id)
tiers = {
 "exact Census match": ds_in[ds_in.mondo_id.isin(hit_ids)].entry.nunique(),
 "distance-1 MONDO proxy": ds_in[ds_in.mondo_id.isin(set(d1.mondo_id))].entry.nunique(),
 "distance 2-7 MONDO proxy": ds_in[ds_in.mondo_id.isin(set(A[A.distance>1].mondo_id))].entry.nunique(),
 "no Census relative at all": ds_in[ds_in.mondo_id.isin(set(A[A.distance<0].mondo_id))].entry.nunique(),
}
print("\ndismech entries by coverage tier (total %d):"%tot_e)
for k,v in tiers.items(): print("  %-28s %5d  (%.1f%%)"%(k, v, 100*v/tot_e))
json.dump(tiers, open("tiers.json","w"))
