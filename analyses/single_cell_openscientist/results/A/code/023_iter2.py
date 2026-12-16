# iter2: Benchmark cellxgene_census.get_anndata panel read on a 17k-cell dataset

import os, time, json
_sys = __import__("sys"); _sys.path.insert(0, "/agent/jobs/ee66acd2-caef-43bf-91c6-fcf8ac164fd6/provenance/pylibs")
cxg = __import__("cellxgene_census"); soma = __import__("tiledbsoma")
import pandas as pd, numpy as np
t0=time.time()
PANEL = ["CFTR","SLC26A4","SLC12A2","ANO1","ATP12A","BSND","FOXI1","CLCNKB","SLC26A9",
 "SCNN1A","SCNN1B","SCNN1G","ATP1A1","ATP1B1","KCNQ1","KCNE3","KCNN4","CA2","CA12",
 "SLC4A2","SLC26A2","AQP3","AQP5","SCGB1A1","SCGB3A1","MUC5AC","MUC5B","KRT5","TP63","FOXJ1","ASCL3","CLCNKA","STAP1"]
vf = "feature_name in " + json.dumps(PANEL).replace('"',"'")
ctx = soma.SOMATileDBContext(tiledb_config={"soma.init_buffer_bytes":64*1024**2,
  "sm.compute_concurrency_level":2,"sm.io_concurrency_level":4,"vfs.s3.no_sign_request":"true"})
census = cxg.open_soma(census_version="2025-11-08", context=ctx)
print("open",round(time.time()-t0,1))
t1=time.time()
ad = cxg.get_anndata(census=census, organism="Homo sapiens",
    obs_value_filter="dataset_id == '8fcf0ccc-67b2-43a3-90be-075f85169bef' and is_primary_data == True",
    var_value_filter=vf,
    column_names={"obs":["soma_joinid","dataset_id","donor_id","disease","assay","tissue","cell_type","cell_type_ontology_term_id","raw_sum"]})
print("get_anndata 17k cells:", round(time.time()-t1,1), ad.shape)
