# iter1: Check for cystic fibrosis cells in human Census; size ionocyte-bearing datasets

import os, time
_sys = __import__("sys"); _sys.path.insert(0, "/agent/jobs/ee66acd2-caef-43bf-91c6-fcf8ac164fd6/provenance/pylibs")
cxg = __import__("cellxgene_census"); soma = __import__("tiledbsoma")
import pandas as pd
t0=time.time()
ctx = soma.SOMATileDBContext(tiledb_config={"soma.init_buffer_bytes":64*1024**2,
  "sm.compute_concurrency_level":2,"sm.io_concurrency_level":2,"vfs.s3.no_sign_request":"true"})
census = cxg.open_soma(census_version="2025-11-08", context=ctx)
hs = census["census_data"]["homo_sapiens"]

# 1) Any cystic fibrosis cells in human Census?
cf = cxg.get_obs(census,"homo_sapiens",
    value_filter="disease == 'cystic fibrosis' and is_primary_data == True",
    column_names=["soma_joinid","dataset_id","donor_id","tissue","tissue_general","cell_type","assay"])
print("CF cells total:", len(cf), round(time.time()-t0,1))
if len(cf):
    print(cf.groupby(["dataset_id","tissue_general"]).agg(n=("soma_joinid","size"),donors=("donor_id","nunique")))
    print(cf["cell_type"].value_counts().head(25))
    cf.to_parquet("cf_obs.parquet")

# 2) size of the 8 ionocyte-bearing datasets
ds = ['53d208b0-2cfd-4366-9866-c3c6114081bc','61d327d1-2227-4c5f-9367-e3559dc79b07',
 '8c42cfd0-0b0a-46d5-910c-fc833d83c45e','8fcf0ccc-67b2-43a3-90be-075f85169bef',
 'b61a921b-7fa3-4b42-b455-aaaf32447920','d2bc2703-a9b5-4949-b85d-61da7b9961b1',
 'e04daea4-4412-45b5-989e-76a9be070a89','edc8d3fe-153c-4e3d-8be0-2108d30f8d70']
for d in ds:
    with hs.axis_query(measurement_name="RNA", obs_query=soma.AxisQuery(
        value_filter=f"dataset_id == '{d}' and is_primary_data == True")) as q:
        print(d, q.n_obs, round(time.time()-t0,1))
