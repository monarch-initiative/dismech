# iter1: Pull full obs for the CF airway dataset 9f222629

import os, time
_sys = __import__("sys"); _sys.path.insert(0, "/agent/jobs/ee66acd2-caef-43bf-91c6-fcf8ac164fd6/provenance/pylibs")
cxg = __import__("cellxgene_census"); soma = __import__("tiledbsoma")
import pandas as pd
pd.set_option("display.max_rows",200)
t0=time.time()
ctx = soma.SOMATileDBContext(tiledb_config={"soma.init_buffer_bytes":64*1024**2,
  "sm.compute_concurrency_level":2,"sm.io_concurrency_level":2,"vfs.s3.no_sign_request":"true"})
census = cxg.open_soma(census_version="2025-11-08", context=ctx)
cols = ["soma_joinid","dataset_id","donor_id","disease","assay","tissue","tissue_general",
        "cell_type","cell_type_ontology_term_id","sex","raw_sum","nnz"]
# full obs for the CF dataset (all diseases present in it)
o = cxg.get_obs(census,"homo_sapiens",
    value_filter="dataset_id == '9f222629-9e39-47d0-b83f-e08d610c7479' and is_primary_data == True",
    column_names=cols)
print(o.shape, round(time.time()-t0,1))
o.to_parquet("obs_ds_9f222629.parquet")
print(o["disease"].value_counts().head())
print(o.groupby(["donor_id"]).agg(n=("soma_joinid","size"), dis=("disease","first"),
                                  tis=("tissue","first"), assay=("assay","first")))
