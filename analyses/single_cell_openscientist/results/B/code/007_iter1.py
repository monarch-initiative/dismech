# iter1: Benchmark obs read + groupby on 2M-row slice

sys = __import__("sys"); import os
P = os.getcwd()+"/pylibs"
if P not in sys.path: sys.path.insert(0, P)
import time, pandas as pd, numpy as np
pa = __import__("pyarrow")
t0=time.time()
cc = __import__("cellxgene_census"); soma = __import__("tiledbsoma")
ctx = soma.SOMATileDBContext(tiledb_config={"soma.init_buffer_bytes": 64*1024**2,
    "sm.compute_concurrency_level": 2, "sm.io_concurrency_level": 2, "vfs.s3.no_sign_request": "true"})
census = cc.open_soma(census_version="2025-11-08", context=ctx)
obs = census["census_data"]["homo_sapiens"].obs
print("n_obs total:", obs.count, "t=%.1f"%(time.time()-t0))
COLS = ["cell_type_ontology_term_id","disease_ontology_term_id","dataset_id","donor_id","tissue_general"]
t1=time.time()
it = obs.read(coords=(slice(0, 1_999_999),), column_names=COLS, value_filter="is_primary_data == True")
n=0; parts=[]
for tb in it:
    n += tb.num_rows; parts.append(tb)
print("read in %.1fs, nrows=%d, nbatches=%d"%(time.time()-t1, n, len(parts)))
tb = pa.concat_tables(parts)
df = tb.to_pandas()
print("to_pandas %.1fs  mem=%.0fMB"%(time.time()-t1, df.memory_usage(deep=True).sum()/1e6))
g = df.groupby(COLS, observed=True).size().reset_index(name="n")
print("groupby rows:", len(g), "%.1fs"%(time.time()-t1))
print(g.head(3).to_string())
census.close()
print("t=%.1f"%(time.time()-t0))
