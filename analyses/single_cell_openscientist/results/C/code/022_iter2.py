# iter2: Full cell type inventory of the CF vs healthy tracheal biopsy dataset

import pandas as pd, numpy as np
BASE = "/agent/jobs/a451ba9b-b601-4233-bd55-bb0664f17748/provenance"
b = pd.read_parquet(BASE+"/obs_cfbiopsy.parquet")
for c in ["cell_type","cell_type_ontology_term_id","disease","assay","tissue","donor_id","suspension_type"]:
    b[c]=b[c].astype(str)
print("assays:", b.assay.unique(), "| susp:", b.suspension_type.unique(), "| tissue:", b.tissue.unique())
ct = pd.crosstab([b.cell_type_ontology_term_id,b.cell_type], b.disease)
ct["tot"]=ct.sum(1)
print(ct[ct.tot>0].sort_values("tot",ascending=False).to_string())
