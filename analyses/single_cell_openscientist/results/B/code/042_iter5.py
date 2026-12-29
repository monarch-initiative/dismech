# iter5: Check donor-count inflation from donor_id reuse across datasets

import pandas as pd, os
os.chdir("/agent/jobs/f1aa4f7b-b25f-4685-9f40-d91b984f4976/provenance")
ROOT="/agent/jobs/f1aa4f7b-b25f-4685-9f40-d91b984f4976"
m = pd.read_parquet("obs_master.parquet")
mm = m.assign(c=m.disease_ontology_term_id.astype(str).str.split(" || ", regex=False)).explode("c")
dz = pd.read_csv("disease_coverage.csv")
rows=[]
for mid in dz.mondo_id.head(25):
    d = mm[mm.c==mid]
    if not len(d): continue
    a = len(d.drop_duplicates(["dataset_id","donor_id"])); b = d.donor_id.nunique()
    rows.append((mid, a, b, a-b))
R = pd.DataFrame(rows, columns=["mondo_id","donors_dataset_donor_pairs","distinct_donor_id_strings","inflation"])
R["label"]=R.mondo_id.map(dict(zip(dz.mondo_id, dz.census_label)))
print(R[R.inflation>0].to_string(index=False))
print("\ndiseases among top 25 with donor_id reuse across datasets:", int((R.inflation>0).sum()))
dz["donors_distinct_donor_id"]=dz.mondo_id.map(dict(zip(R.mondo_id, R.distinct_donor_id_strings)))
dz.to_csv("disease_coverage.csv", index=False); dz.to_csv(ROOT+"/disease_coverage.csv", index=False)
print("updated disease_coverage.csv")
