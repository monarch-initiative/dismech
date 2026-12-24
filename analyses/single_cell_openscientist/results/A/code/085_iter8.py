# iter8: Check whether the CF biopsy dataset also contains healthy control donors

import os, time
t0=time.time()
os.environ["TMPDIR"]="/agent/jobs/ee66acd2-caef-43bf-91c6-fcf8ac164fd6/provenance/tmp"
__import__("sys").path.insert(0,"/agent/jobs/ee66acd2-caef-43bf-91c6-fcf8ac164fd6/provenance/pylibs")
import pandas as pd, numpy as np
tiledbsoma=__import__("tiledbsoma"); cxg=__import__("cellxgene_census")
P="/agent/jobs/ee66acd2-caef-43bf-91c6-fcf8ac164fd6/provenance/"
ctx = tiledbsoma.SOMATileDBContext(tiledb_config={"soma.init_buffer_bytes":32*1024**2,"sm.compute_concurrency_level":2,"sm.io_concurrency_level":2,"vfs.s3.no_sign_request":"true"})
census = cxg.open_soma(census_version="stable", context=ctx)
hs = census["census_data"]["homo_sapiens"]
cols=["soma_joinid","dataset_id","donor_id","disease","assay","tissue","tissue_general","cell_type","cell_type_ontology_term_id","raw_sum","nnz","is_primary_data","sex"]
o = hs.obs.read(value_filter="dataset_id == '1ab4ebbc-18d6-4838-89c2-cdc5b10accfb'", column_names=cols).concat().to_pandas()
print("total cells in dataset:", len(o), round(time.time()-t0,1))
for c in ['donor_id','disease','assay','tissue','cell_type','cell_type_ontology_term_id']: o[c]=o[c].astype(str)
print(o.groupby(['disease','is_primary_data']).agg(n=('soma_joinid','size'), donors=('donor_id','nunique')).to_string())
print("\nby donor x disease x tissue:")
print(o.groupby(['disease','tissue','donor_id','is_primary_data']).size().to_string())
print("\njoinid range", o.soma_joinid.min(), o.soma_joinid.max())
o.to_parquet(P+"ds1ab4ebbc_full_obs.parquet")
