# iter5: Quantify donor_id collisions across datasets

import pandas as pd, os
os.chdir("/agent/jobs/f1aa4f7b-b25f-4685-9f40-d91b984f4976/provenance")
m = pd.read_parquet("obs_master.parquet")
d = m[m.cell_type_ontology_term_id=="CL:0017000"]
print("ionocyte: distinct donor_id strings =", d.donor_id.nunique(),
      "| distinct (dataset_id, donor_id) =", len(d.drop_duplicates(["dataset_id","donor_id"])))
dup = d.groupby("donor_id", observed=True)["dataset_id"].nunique()
print("donor_id strings appearing in >1 dataset:", (dup>1).sum(), dup[dup>1].to_dict())
# global scale of the problem
g = m.groupby("donor_id", observed=True)["dataset_id"].nunique()
print("\nglobal: distinct donor_id strings =", len(g), "| distinct (dataset,donor) pairs =",
      len(m.drop_duplicates(["dataset_id","donor_id"])))
print("donor_id strings reused across datasets:", int((g>1).sum()),
      "| top reuse:", g.sort_values(ascending=False).head(5).to_dict())
