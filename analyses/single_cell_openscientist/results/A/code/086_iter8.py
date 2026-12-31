# iter8: Scope the matched normal carina-of-trachea controls in the CF biopsy dataset

import pandas as pd, numpy as np
P="/agent/jobs/ee66acd2-caef-43bf-91c6-fcf8ac164fd6/provenance/"
o=pd.read_parquet(P+"ds1ab4ebbc_full_obs.parquet")
for c in ['donor_id','disease','assay','tissue','cell_type','cell_type_ontology_term_id']: o[c]=o[c].astype(str)
car=o[(o.tissue=='carina of trachea')]
print("carina cells:", len(car), "disease:", car.disease.value_counts().to_dict())
print("assay:", car.assay.value_counts().to_dict())
print("joinid span of carina normals:", car[car.disease=='normal'].soma_joinid.min(), car[car.disease=='normal'].soma_joinid.max(),
      "n", (car.disease=='normal').sum())
CL=set(pd.read_parquet(P+"airway_epi_obs.parquet").cell_type_ontology_term_id.astype(str).unique())
car_epi=car[car.cell_type_ontology_term_id.isin(CL)]
print("\ncarina airway epithelial cells:", len(car_epi))
print(car_epi.groupby(['disease']).agg(n=('soma_joinid','size'), donors=('donor_id','nunique'),
      med_depth=('raw_sum','median')).to_string())
print("\nnormal carina epithelial by cell type:")
print(car_epi[car_epi.disease=='normal'].cell_type.value_counts().to_string())
print("\nionocytes among normal carina:", (car_epi[car_epi.disease=='normal'].cell_type_ontology_term_id.isin({'CL:0017000','CL:0005006'})).sum())
j=np.sort(car_epi[car_epi.disease=='normal'].soma_joinid.values)
print("normal epi joinid min/max/span/n:", j.min(), j.max(), j.max()-j.min()+1, len(j))
car_epi.to_parquet(P+"carina_epi_obs.parquet")
