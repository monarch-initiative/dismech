# iter1: Inspect input TSVs and executor filesystem

import os, pandas as pd
print("cwd:", os.getcwd())
print("files:", data_files)
print(os.listdir("."))
print("free GB:", os.statvfs(".").f_bavail*os.statvfs(".").f_frsize/1e9)

ct = pd.read_csv(data_files[0]["path"], sep="\t")
ds = pd.read_csv(data_files[1]["path"], sep="\t")
print("--- cell types", ct.shape); print(ct.head(10)); print(ct.dtypes)
print("--- diseases", ds.shape); print(ds.head(10)); print(ds.dtypes)
