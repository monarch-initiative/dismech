# iter9: Inspect within-cell-type CF results for the confound figure

import pandas as pd, numpy as np
w = pd.read_csv('cf2_withinct.csv'); print(w.shape, list(w.columns)); print(w.head(12).to_string())
