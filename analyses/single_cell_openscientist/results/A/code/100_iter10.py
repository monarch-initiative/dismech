# iter10: Census-wide ionocyte share across the 26-term airway epithelial definition

import pandas as pd, numpy as np
P="/agent/jobs/ee66acd2-caef-43bf-91c6-fcf8ac164fd6/provenance/"
A=pd.read_parquet(P+"airway_epi_obs.parquet")
iono=A.cell_type_ontology_term_id.isin(["CL:0017000","CL:0005006"])
print("total airway epi cells %d, datasets %d, donors %d"%(len(A),A.dataset_id.nunique(),A.donor_id.nunique()))
print("ionocytes %d = %.3f%%"%(iono.sum(),100*iono.mean()))
tenx=A.assay.astype(str).str.startswith("10x")
print("10x subset: %d cells, ionocytes %.3f%%"%(tenx.sum(),100*iono[tenx].mean()))
# per-dataset ionocyte share distribution among datasets with >=2000 epi cells
g=A.assign(iono=iono).groupby("dataset_id").agg(n=("iono","size"),k=("iono","sum"))
g["pct"]=100*g.k/g.n; g=g[g.n>=2000].sort_values("pct")
print("datasets >=2000 cells: n=%d, ionocyte %% median %.3f, IQR %.3f-%.3f, range %.3f-%.3f"%(
  len(g),g.pct.median(),g.pct.quantile(.25),g.pct.quantile(.75),g.pct.min(),g.pct.max()))
print("datasets with zero ionocytes: %d of %d"%((g.k==0).sum(),len(g)))
d4=["edc8d3fe-153c-4e3d-8be0-2108d30f8d70","e3cc5b85-62ec-4add-bee3-73c8fd11e59d",
    "8fcf0ccc-67b2-43a3-90be-075f85169bef","1ab4ebbc-18d6-4838-89c2-cdc5b10accfb"]
print(A[A.dataset_id.isin(d4)].assign(iono=iono).groupby("dataset_id").agg(
    epi=("iono","size"),iono=("iono","sum"),donors=("donor_id","nunique")).to_string())
