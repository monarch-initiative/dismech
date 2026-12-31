# iter7: List mouse tracheal cell types in Census and check for any ionocyte annotation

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
# any ionocyte at all, incl non-primary
io = mm.obs.read(value_filter="cell_type_ontology_term_id in ['CL:0017000','CL:0005006']", column_names=["soma_joinid","dataset_id","cell_type","tissue","is_primary_data"]).concat().to_pandas()
print("mouse ionocytes any primary flag:", len(io))
# trachea cells
tr = mm.obs.read(value_filter="tissue_general == 'trachea' and is_primary_data == True",
                 column_names=["soma_joinid","dataset_id","donor_id","assay","tissue","cell_type","cell_type_ontology_term_id","raw_sum","nnz","disease"]).concat().to_pandas()
print("mouse trachea primary cells:", len(tr), round(time.time()-t0,1))
for c in ['dataset_id','tissue','assay','cell_type','cell_type_ontology_term_id','donor_id','disease']: tr[c]=tr[c].astype(str)
print(tr.groupby(['cell_type_ontology_term_id','cell_type']).size().sort_values(ascending=False).head(30).to_string())
print("\ndatasets:", tr.groupby('dataset_id').agg(n=('soma_joinid','size'), donors=('donor_id','nunique'), assays=('assay','nunique')).to_string())
tr.to_parquet(P+"mouse_trachea_obs.parquet")
print("joinid range", tr.soma_joinid.min(), tr.soma_joinid.max())
