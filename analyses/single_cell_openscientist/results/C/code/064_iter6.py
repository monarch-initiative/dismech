# iter6: Search cached disease counts for psoriasis and asthma terms

import pandas as pd
dc = pd.read_parquet('disease_counts.parquet')
print(dc.shape, list(dc.columns))
print(dc.head())
m = dc.astype(str).apply(lambda r: ' '.join(r), axis=1)
print(dc[m.str.contains('soria|sthma|MONDO:0005083|MONDO:0004979', case=False)].to_string())
