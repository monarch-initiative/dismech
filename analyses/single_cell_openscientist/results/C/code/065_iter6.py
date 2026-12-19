# iter6: List disease categories in census summary

import pandas as pd
pd.set_option('display.max_rows',300)
dc = pd.read_parquet('disease_counts.parquet')
print(dc.category.value_counts())
d = dc[dc.category=='disease'] if 'disease' in set(dc.category) else dc
print(len(d))
print(d[['label','ontology_term_id','total_cell_count','unique_cell_count']].head(60).to_string())
hit = d[d.label.astype(str).str.contains('soria|sthma', case=False, na=False)]
print('HITS'); print(hit.to_string())
