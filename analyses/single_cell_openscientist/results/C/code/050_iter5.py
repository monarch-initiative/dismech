# iter5: Recover true per-donor x cell-type counts for CF composition correction

import pandas as pd, numpy as np
BASE = "/agent/jobs/a451ba9b-b601-4233-bd55-bb0664f17748/provenance"
full = pd.read_parquet(BASE+"/obs_cf_carina.parquet")
cap  = pd.read_parquet(BASE+"/cf_expr.parquet")
print(full.shape, full.columns.tolist()[:25])
f = full[full.soma_joinid.isin(set(cap.soma_joinid))]
print("capped ids all in full:", len(f)==len(cap))
# reconstruct the universe used for capping: donors + is_primary
for c in ["is_primary_data","suspension_type","assay"]:
    if c in full.columns: print(c, full[c].astype(str).value_counts().head())
don = set(cap.donor_id.astype(str))
uni = full[full.donor_id.astype(str).isin(don)]
if "is_primary_data" in uni.columns: uni = uni[uni.is_primary_data==True]
print("universe", len(uni), "capped", len(cap))
chk = uni.groupby([uni.donor_id.astype(str), uni.cell_type_ontology_term_id.astype(str)]).size().rename("ntrue").reset_index()
chk.columns=["donor_id","ct","ntrue"]
cc = cap.groupby([cap.donor_id.astype(str), cap.cell_type_ontology_term_id.astype(str)]).size().rename("ncap").reset_index()
cc.columns=["donor_id","ct","ncap"]
m = chk.merge(cc, on=["donor_id","ct"], how="right")
print("bad rows (ncap>ntrue):", (m.ncap>m.ntrue).sum(), " cap==min(ntrue,300):", (m.ncap==np.minimum(m.ntrue,300)).all())
m.to_parquet(BASE+"/cf_truecounts.parquet")
print(m.ntrue.sum(), m.ncap.sum())
