# iter1: Open Census stable, pull summary_cell_counts and summary tables

sys = __import__("sys"); import os
P = os.getcwd()+"/pylibs"; sys.path.insert(0, P)
import time, pandas as pd
t0=time.time()
import cellxgene_census, tiledbsoma
desc = cellxgene_census.get_census_version_description("stable")
print("release_build:", desc["release_build"], "t=", time.time()-t0)
ctx = tiledbsoma.SOMATileDBContext(tiledb_config={"soma.init_buffer_bytes": 64*1024**2,
    "sm.compute_concurrency_level": 2, "sm.io_concurrency_level": 2, "vfs.s3.no_sign_request": "true"})
census = cellxgene_census.open_soma(census_version="stable", context=ctx)
print("opened t=", time.time()-t0)
scc = census["census_info"]["summary_cell_counts"].read().concat().to_pandas()
print(scc.shape, scc.columns.tolist(), "t=", time.time()-t0)
print(scc.head())
print(scc["category"].unique(), scc["organism"].unique())
scc.to_parquet("summary_cell_counts.parquet")
summ = census["census_info"]["summary"].read().concat().to_pandas()
print(summ)
census.close()
print("done t=", time.time()-t0)
