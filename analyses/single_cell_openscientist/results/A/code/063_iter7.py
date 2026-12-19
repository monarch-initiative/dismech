# iter7: Find annotated ionocytes in Mus musculus Census

import os, time
t0=time.time()
os.environ["TMPDIR"]="/agent/jobs/ee66acd2-caef-43bf-91c6-fcf8ac164fd6/provenance/tmp"
__import__("sys").path.insert(0,"/agent/jobs/ee66acd2-caef-43bf-91c6-fcf8ac164fd6/provenance/pylibs")
import pandas as pd, numpy as np
tiledbsoma=__import__("tiledbsoma"); cxg=__import__("cellxgene_census")
P="/agent/jobs/ee66acd2-caef-43bf-91c6-fcf8ac164fd6/provenance/"
ctx = tiledbsoma.SOMATileDBContext(tiledb_config={"soma.init_buffer_bytes":32*1024**2,"sm.compute_concurrency_level":2,"sm.io_concurrency_level":2,"vfs.s3.no_sign_request":"true"})
census = cxg.open_soma(census_version="stable", context=ctx)
mm = census["census_data"]["mus_musculus"]
print("open", round(time.time()-t0,1))
cols=["soma_joinid","dataset_id","donor_id","disease","assay","tissue","tissue_general","cell_type","cell_type_ontology_term_id","raw_sum","nnz","is_primary_data","sex"]
io = mm.obs.read(value_filter="cell_type_ontology_term_id in ['CL:0017000','CL:0005006'] and is_primary_data == True", column_names=cols).concat().to_pandas()
print("mouse ionocytes:", len(io), round(time.time()-t0,1))
if len(io):
    for c in ['dataset_id','tissue','assay','cell_type','donor_id','disease']: io[c]=io[c].astype(str)
    print(io.groupby(['dataset_id','tissue','cell_type','assay']).agg(n=('soma_joinid','size'), donors=('donor_id','nunique')).to_string())
    io.to_parquet(P+"mouse_ionocytes_obs.parquet")
