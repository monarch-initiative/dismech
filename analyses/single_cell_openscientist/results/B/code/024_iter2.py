# iter2: Inspect Census top-level collections for a spatial experiment

sys = __import__("sys"); import os
os.chdir("/agent/jobs/f1aa4f7b-b25f-4685-9f40-d91b984f4976/provenance")
P = os.getcwd()+"/pylibs"
if P not in sys.path: sys.path.insert(0, P)
import time, pandas as pd
pa = __import__("pyarrow")
t0=time.time()
cc = __import__("cellxgene_census"); soma = __import__("tiledbsoma")
ctx = soma.SOMATileDBContext(tiledb_config={"soma.init_buffer_bytes": 64*1024**2,
    "sm.compute_concurrency_level": 2, "sm.io_concurrency_level": 2, "vfs.s3.no_sign_request": "true"})
census = cc.open_soma(census_version="2025-11-08", context=ctx)
print("top-level:", list(census.keys()))
print("census_data:", list(census["census_data"].keys()))
for k in census.keys():
    if k not in ("census_data","census_info"):
        try: print(k, "->", list(census[k].keys()))
        except Exception as e: print(k, "ERR", e)
print("census_info:", list(census["census_info"].keys()))
print("t=%.1f"%(time.time()-t0))
census.close()
