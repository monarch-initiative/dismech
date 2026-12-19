# iter1: Benchmark obs read throughput on 2M-row slice

sys = __import__("sys"); import os
P = os.getcwd()+"/pylibs"
if P not in sys.path: sys.path.insert(0, P)
import time, pandas as pd, numpy as np
t0=time.time()
cc = __import__("cellxgene_census"); soma = __import__("tiledbsoma")
ctx = soma.SOMATileDBContext(tiledb_config={"soma.init_buffer_bytes": 64*1024**2,
    "sm.compute_concurrency_level": 2, "sm.io_concurrency_level": 2, "vfs.s3.no_sign_request": "true"})
census = cc.open_soma(census_version="2025-11-08", context=ctx)
obs = census["census_data"]["homo_sapiens"].obs
print("n_obs total:", obs.count, "t=%.1f"%(time.time()-t0))
COLS = ["cell_type_ontology_term_id","disease_ontology_term_id","dataset_id","donor_id","tissue_general"]
t1=time.time()
it = obs.read(coords=(slice(0, 1_999_999),), column_names=["soma_joinid","is_primary_data"]+COLS)
n=0; parts=[]
for tb in it:
    n += tb.num_rows
    parts.append(tb)
print("read 2M rows in %.1fs, nrows=%d, nbatches=%d"%(time.time()-t1, n, len(parts)))
import pyarrow as pa
tb = pa.concat_tables(parts)
df = tb.to_pandas()
print("to_pandas %.1fs"%(time.time()-t1))
print(df.memory_usage(deep=True).sum()/1e6, "MB")
print(df.head(3).to_string())
census.close()
print("t=%.1f"%(time.time()-t0))
