# iter1: Pull all human pulmonary ionocyte obs and list contributing datasets

import os, time
_sys = __import__("sys"); _sys.path.insert(0, "/agent/jobs/ee66acd2-caef-43bf-91c6-fcf8ac164fd6/provenance/pylibs")
cxg = __import__("cellxgene_census"); soma = __import__("tiledbsoma")
import pandas as pd
t0=time.time()
ctx = soma.SOMATileDBContext(tiledb_config={"soma.init_buffer_bytes":64*1024**2,
  "sm.compute_concurrency_level":2,"sm.io_concurrency_level":2,"vfs.s3.no_sign_request":"true"})
census = cxg.open_soma(census_version="2025-11-08", context=ctx)
cols = ["soma_joinid","dataset_id","donor_id","disease","assay","tissue","tissue_general",
        "cell_type","cell_type_ontology_term_id","sex","raw_sum","nnz","is_primary_data"]
io = cxg.get_obs(census,"homo_sapiens",
    value_filter="cell_type_ontology_term_id == 'CL:0017000' and is_primary_data == True",
    column_names=cols)
print("ionocytes", io.shape, round(time.time()-t0,1))
io.to_parquet("ionocytes_obs.parquet")
print(io.groupby("dataset_id").agg(n=("soma_joinid","size"), donors=("donor_id","nunique"),
      tissues=("tissue", lambda s: ",".join(sorted(set(s))[:4]))))
print(io["disease"].value_counts())
print(io["assay"].value_counts())
