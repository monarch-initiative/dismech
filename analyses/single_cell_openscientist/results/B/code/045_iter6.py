# iter6: Inspect artifact schemas for final gap ranking

import pandas as pd, numpy as np, json
pd.set_option("display.width", 200)
ct = pd.read_csv("cell_type_coverage.csv")
dz = pd.read_csv("disease_coverage.csv")
tt = pd.read_parquet("testable_triples_power.parquet")
mn = pd.read_parquet("mondo_names.parquet")
print(list(ct.columns)); print(list(dz.columns)); print(list(tt.columns)); print(list(mn.columns))
print(ct.head(3).to_string())
print(dz.head(3).to_string())
