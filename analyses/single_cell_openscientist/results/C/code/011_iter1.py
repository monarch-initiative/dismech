# iter1: List all 261 human disease labels in Census to check for psoriasis/asthma

import pandas as pd, os
BASE = "/agent/jobs/a451ba9b-b601-4233-bd55-bb0664f17748/provenance"
d = pd.read_parquet(BASE+"/disease_counts.parquet")
pd.set_option("display.max_rows",300)
print(sorted(d.label.astype(str).tolist()))
