# iter6: Check UC1/UC2 saved results

import pandas as pd
print(pd.read_csv('uc2_res.csv').to_string())
g = pd.read_parquet('uc1_goblet.parquet'); print(g.shape, list(g.columns)); print(g.head(20).to_string())
