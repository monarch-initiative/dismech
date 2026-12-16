# iter1: Step 3a: open the stable CELLxGENE Census over S3 and report version/summary with timings

import os, time, json
sys = __import__("sys")
base = os.getcwd(); target = os.path.join(base, "pylibs")
if target not in sys.path: sys.path.insert(0, target)
os.environ["TMPDIR"] = os.path.join(base, "pip_tmp")

cc = __import__("cellxgene_census")
tiledbsoma = __import__("tiledbsoma")

out = {}
ctx = tiledbsoma.options.SOMATileDBContext(tiledb_config={
    "soma.init_buffer_bytes": 64 * 1024**2,
    "sm.compute_concurrency_level": 2,
    "sm.io_concurrency_level": 2,
    "vfs.s3.no_sign_request": "true",
})
t0 = time.time()
census = cc.open_soma(census_version="stable", context=ctx)
out["open_soma_seconds"] = round(time.time()-t0, 2)

t1 = time.time()
summ = census["census_info"]["summary"].read().concat().to_pandas()
out["open_summary_seconds"] = round(time.time()-t1, 2)
out["census_summary"] = {r.label: r.value for r in summ.itertuples()}
out["resolved_version"] = cc.get_census_version_description("stable")

with open(os.path.join(base, "census_open.json"), "w") as f:
    json.dump(out, f, indent=2, default=str)
print(json.dumps(out, indent=2, default=str))
