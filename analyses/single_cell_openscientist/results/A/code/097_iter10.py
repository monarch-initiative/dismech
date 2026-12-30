# iter10: Reload the per-donor deliverable table for the final figure and report numbers

import numpy as np, pandas as pd
P="/agent/jobs/ee66acd2-caef-43bf-91c6-fcf8ac164fd6/provenance/"
D=pd.read_csv(P+"per_donor_ionocyte_cftr_share_4datasets.csv")
print(D.shape, list(D.columns))
print(D.to_string(index=False))
