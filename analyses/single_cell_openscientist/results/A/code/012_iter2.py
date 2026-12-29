# iter2: Resolve human var soma_joinids for the ion-transport gene panel

import os, time, json
_sys = __import__("sys"); _sys.path.insert(0, "/agent/jobs/ee66acd2-caef-43bf-91c6-fcf8ac164fd6/provenance/pylibs")
cxg = __import__("cellxgene_census"); soma = __import__("tiledbsoma")
import pandas as pd, numpy as np
t0=time.time()
ctx = soma.SOMATileDBContext(tiledb_config={"soma.init_buffer_bytes":64*1024**2,
  "sm.compute_concurrency_level":2,"sm.io_concurrency_level":2,"vfs.s3.no_sign_request":"true"})
census = cxg.open_soma(census_version="2025-11-08", context=ctx)

PANEL = ["CFTR","SLC26A4","SLC12A2","ANO1","ATP12A","BSND","FOXI1","CLCNKB","SLC26A9",
         "SCNN1A","SCNN1B","SCNN1G","ATP1A1","ATP1B1","KCNQ1","KCNE3","KCNN4","CA2","CA12",
         "SLC4A2","SLC26A2","AQP3","AQP5","SCGB1A1","SCGB3A1","MUC5AC","MUC5B","KRT5","TP63",
         "FOXJ1","ASCL3","CLCNKA","STAP1","TMEM16A" ]
var = cxg.get_var(census,"homo_sapiens",
    value_filter="feature_name in " + json.dumps(PANEL).replace('"',"'"),
    column_names=["soma_joinid","feature_id","feature_name","nnz","n_measured_obs"])
print(var.sort_values("feature_name").to_string())
var.to_parquet("panel_var_human.parquet")
print(round(time.time()-t0,1))
