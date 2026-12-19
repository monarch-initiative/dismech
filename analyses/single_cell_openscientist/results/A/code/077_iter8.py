# iter8: Inspect saved per-cell panel matrices for the three normal human datasets

import pandas as pd, numpy as np
P="/agent/jobs/ee66acd2-caef-43bf-91c6-fcf8ac164fd6/provenance/"
for f in ["d_edc8d3fe.parquet","d_e3cc5b85.parquet","d_8fcf0ccc.parquet"]:
    d=pd.read_parquet(P+f)
    print(f, d.shape, list(d.columns)[:30])
    print(d.head(2).to_string()[:600]); print()
