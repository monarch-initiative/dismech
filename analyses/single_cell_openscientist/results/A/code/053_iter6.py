# iter6: Open Census and resolve gene joinids for the CF vs normal expression read

import os, time
os.environ["TMPDIR"]="/agent/jobs/ee66acd2-caef-43bf-91c6-fcf8ac164fd6/provenance/tmp"
os.makedirs(os.environ["TMPDIR"], exist_ok=True)
__import__("sys").path.insert(0,"/agent/jobs/ee66acd2-caef-43bf-91c6-fcf8ac164fd6/provenance/pylibs")
import pandas as pd, numpy as np
tiledbsoma=__import__("tiledbsoma"); cxg=__import__("cellxgene_census")
P="/agent/jobs/ee66acd2-caef-43bf-91c6-fcf8ac164fd6/provenance/"

epi = pd.read_parquet(P+"airway_epi_obs.parquet")
for c in ['dataset_id','donor_id','disease','assay','tissue','cell_type_ontology_term_id']:
    epi[c]=epi[c].astype(str)
HLCA='9f222629-9e39-47d0-b83f-e08d610c7479'
sel = epi[(epi.dataset_id==HLCA)&(epi.disease.isin(['cystic fibrosis','normal']))&(epi.tissue=='lung')&(epi.assay.isin(["10x 3' v2","Drop-seq"]))].copy()
print("cells to read:", len(sel), "donors:", sel.donor_id.nunique(),
      "joinid range", sel.soma_joinid.min(), sel.soma_joinid.max())
sel.to_parquet(P+"hlca_lung_sel.parquet")

ctx = tiledbsoma.SOMATileDBContext(tiledb_config={"soma.init_buffer_bytes":64*1024**2,"sm.compute_concurrency_level":2,"sm.io_concurrency_level":2,"vfs.s3.no_sign_request":"true"})
t0=time.time()
census = cxg.open_soma(census_version="stable", context=ctx)
exp = census["census_data"]["homo_sapiens"]
genes=['CFTR','FOXI1','ASCL3','SCNN1A','SCNN1B','SCNN1G','ATP12A','SLC26A4','SLC26A9','KCNQ1','KCNN4','ANO1','SLC12A2']
var = exp.ms["RNA"].var.read(value_filter=f"feature_name in {genes}").concat().to_pandas()
print(var[['soma_joinid','feature_name']].to_string(index=False), round(time.time()-t0,1))
var.to_parquet(P+"panel_var_cf.parquet")
