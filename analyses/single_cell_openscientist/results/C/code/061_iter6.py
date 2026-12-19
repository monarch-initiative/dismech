# iter6: Inspect cached census obs tables for psoriasis/asthma reuse

import pandas as pd
o = pd.read_parquet('obs_ds.parquet'); print('obs_ds', o.shape, list(o.columns))
print(o['disease_ontology_term_id'].value_counts().head(10))
d = pd.read_parquet('obs_disease.parquet'); print('obs_disease', d.shape, list(d.columns)); print(d['disease_ontology_term_id'].unique()[:10])
