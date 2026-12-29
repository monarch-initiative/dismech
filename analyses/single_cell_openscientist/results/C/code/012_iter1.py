# iter1: Summarise UC and CF datasets by dataset, tissue, assay

import pandas as pd, os
BASE = "/agent/jobs/a451ba9b-b601-4233-bd55-bb0664f17748/provenance"
o = pd.read_parquet(BASE+"/obs_disease.parquet")
print(o.shape)
g = o.groupby(["disease_ontology_term_id","dataset_id","tissue_general","assay","suspension_type"]).agg(
    n_cells=("soma_joinid","size"), n_donors=("donor_id","nunique")).reset_index()
pd.set_option("display.width",250); pd.set_option("display.max_colwidth",40)
print(g.sort_values("n_cells",ascending=False).to_string())
