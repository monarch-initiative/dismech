# iter7: Inventory mouse tissues and airway-related cell types in Census

import os, time
t0=time.time()
os.environ["TMPDIR"]="/agent/jobs/ee66acd2-caef-43bf-91c6-fcf8ac164fd6/provenance/tmp"
__import__("sys").path.insert(0,"/agent/jobs/ee66acd2-caef-43bf-91c6-fcf8ac164fd6/provenance/pylibs")
import pandas as pd, numpy as np
tiledbsoma=__import__("tiledbsoma"); cxg=__import__("cellxgene_census")
P="/agent/jobs/ee66acd2-caef-43bf-91c6-fcf8ac164fd6/provenance/"
ctx = tiledbsoma.SOMATileDBContext(tiledb_config={"soma.init_buffer_bytes":32*1024**2,"sm.compute_concurrency_level":2,"sm.io_concurrency_level":2,"vfs.s3.no_sign_request":"true"})
census = cxg.open_soma(census_version="stable", context=ctx)
sc = census["census_info"]["summary_cell_counts"].read().concat().to_pandas()
print("open+summary", round(time.time()-t0,1))
mmv = sc[(sc.organism=='Mus musculus')]
print(mmv.category.unique())
t = mmv[mmv.category=='tissue_general'].sort_values('unique_cell_count',ascending=False)
print(t[['label','unique_cell_count']].head(20).to_string(index=False))
ct = mmv[mmv.category=='cell_type']
print("\nmouse cell types matching airway terms:")
pat='ionocyte|club|tuft|brush|ciliated|basal cell|goblet|secretory|tracheal|bronch'
print(ct[ct.label.str.contains(pat, case=False, na=False)].sort_values('unique_cell_count',ascending=False)[['label','unique_cell_count']].head(30).to_string(index=False))
sc.to_parquet(P+"census_summary_cell_counts.parquet")
