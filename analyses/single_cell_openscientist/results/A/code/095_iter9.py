# iter9: Inventory of CSV deliverables produced so far

import os, pandas as pd
P="/agent/jobs/ee66acd2-caef-43bf-91c6-fcf8ac164fd6/provenance/"
fs=sorted(f for f in os.listdir(P) if f.endswith(".csv"))
print(fs)
for f in ["dotplot_cp10k_human.csv","celltype_gene_human_3datasets.csv"]:
    if f in fs:
        d=pd.read_csv(P+f); print("\n",f,d.shape,list(d.columns)[:12]); print(d.head(3).to_string())
