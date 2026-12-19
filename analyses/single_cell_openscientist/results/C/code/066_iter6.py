# iter6: Check HLCA cache diseases and summary table tail

import pandas as pd
h = pd.read_parquet('obs_hlca.parquet')
print(h.shape, list(h.columns))
print(h['disease'].value_counts().head(20) if 'disease' in h.columns else h['disease_ontology_term_id'].value_counts().head(20))
dc = pd.read_parquet('disease_counts.parquet')
print('min total count in summary:', dc.total_cell_count.min(), 'n rows', len(dc))
print(dc.sort_values('total_cell_count').head(10)[['label','ontology_term_id','total_cell_count']].to_string())
