# iter1: Cell type vocabulary of HLCA dataset 9f222629

import pandas as pd, numpy as np
pd.set_option("display.max_rows",300); pd.set_option("display.width",200)
o = pd.read_parquet("obs_ds_9f222629.parquet")
print(o.shape)
ct = o.groupby(["cell_type_ontology_term_id","cell_type"],observed=True).size().sort_values(ascending=False)
print(ct.head(80))
print("\n--- ionocyte-ish ---")
m = o["cell_type"].astype(str).str.contains("ionocyte|tuft|brush", case=False)
print(o[m].groupby(["cell_type_ontology_term_id","cell_type","disease"],observed=True).size())
