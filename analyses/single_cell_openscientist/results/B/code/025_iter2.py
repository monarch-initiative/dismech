# iter2: Aggregate census_spatial_sequencing human obs and reconcile totals

sys = __import__("sys"); import os
os.chdir("/agent/jobs/f1aa4f7b-b25f-4685-9f40-d91b984f4976/provenance")
P = os.getcwd()+"/pylibs"
if P not in sys.path: sys.path.insert(0, P)
import time, pandas as pd
pa = __import__("pyarrow")
COLS = ["cell_type_ontology_term_id","disease_ontology_term_id","dataset_id","donor_id","tissue_general"]
t0=time.time()
cc = __import__("cellxgene_census"); soma = __import__("tiledbsoma")
ctx = soma.SOMATileDBContext(tiledb_config={"soma.init_buffer_bytes": 64*1024**2,
    "sm.compute_concurrency_level": 2, "sm.io_concurrency_level": 2, "vfs.s3.no_sign_request": "true"})
census = cc.open_soma(census_version="2025-11-08", context=ctx)
sp = census["census_spatial_sequencing"]["homo_sapiens"].obs
print("spatial n_obs:", sp.count, "t=%.1f"%(time.time()-t0))
parts=[tb for tb in sp.read(column_names=COLS+["assay"], value_filter="is_primary_data == True")]
df = pa.concat_tables(parts).to_pandas()
print("spatial primary rows:", len(df), "t=%.1f"%(time.time()-t0))
print(df.assay.value_counts().to_string())
g = df.groupby(COLS, observed=True).size().reset_index(name="n")
g.to_parquet("obs_spatial.parquet", index=False)
census.close()
m = pd.read_parquet("obs_master.parquet")
print("RNA primary %d + spatial primary %d = %d  (summary_cell_counts unique=99,633,637)"%(
    m.n.sum(), g.n.sum(), m.n.sum()+g.n.sum()))
