# iter8: Fetch dataset titles and collection names for the report

import os, time
t0=time.time()
os.environ["TMPDIR"]="/agent/jobs/ee66acd2-caef-43bf-91c6-fcf8ac164fd6/provenance/tmp"
__import__("sys").path.insert(0,"/agent/jobs/ee66acd2-caef-43bf-91c6-fcf8ac164fd6/provenance/pylibs")
import pandas as pd
tiledbsoma=__import__("tiledbsoma"); cxg=__import__("cellxgene_census")
P="/agent/jobs/ee66acd2-caef-43bf-91c6-fcf8ac164fd6/provenance/"
ctx = tiledbsoma.SOMATileDBContext(tiledb_config={"soma.init_buffer_bytes":16*1024**2,"sm.compute_concurrency_level":1,"sm.io_concurrency_level":1,"vfs.s3.no_sign_request":"true"})
census = cxg.open_soma(census_version="stable", context=ctx)
ds = census["census_info"]["datasets"].read().concat().to_pandas()
ds.to_parquet(P+"census_datasets.parquet")
ids=['edc8d3fe-153c-4e3d-8be0-2108d30f8d70','e3cc5b85-62ec-4add-bee3-73c8fd11e59d','8fcf0ccc-67b2-43a3-90be-075f85169bef',
     '1ab4ebbc-18d6-4838-89c2-cdc5b10accfb','9f222629-9e39-47d0-b83f-e08d610c7479',
     '48b37086-25f7-4ecd-be66-f5bb378e3aea','98e5ea9f-16d6-47ec-a529-686e76515e39']
cols=[c for c in ['dataset_id','dataset_title','collection_name','collection_doi','dataset_total_cell_count'] if c in ds.columns]
sel=ds[ds.dataset_id.isin(ids)][cols]
for r in sel.itertuples():
    print(r.dataset_id)
    print("   title:", getattr(r,'dataset_title',''))
    print("   collection:", getattr(r,'collection_name',''))
    print("   doi:", getattr(r,'collection_doi',''), "| cells:", getattr(r,'dataset_total_cell_count',''))
print("elapsed", round(time.time()-t0,1))
