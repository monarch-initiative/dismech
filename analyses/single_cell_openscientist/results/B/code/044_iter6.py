# iter6: Reload final artifacts and inspect columns

import pandas as pd, numpy as np, os, json
print(sorted(os.listdir("."))[:50])
ct = pd.read_csv("cell_type_coverage.csv")
dz = pd.read_csv("disease_coverage.csv")
tt = pd.read_csv("testable_triples.csv")
print(ct.shape, dz.shape, tt.shape)
print(list(ct.columns))
print(list(dz.columns))
print(list(tt.columns))
