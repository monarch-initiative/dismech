# iter1: Open Census stable and size the human lung/airway cell pool

import os, time
_sys = __import__("sys")
_sys.path.insert(0, "/agent/jobs/ee66acd2-caef-43bf-91c6-fcf8ac164fd6/provenance/pylibs")
cxg = __import__("cellxgene_census")
soma = __import__("tiledbsoma")
t0=time.time()
print("stable ->", cxg.get_census_version_description("stable")["release_build"])
ctx = soma.SOMATileDBContext(tiledb_config={
    "soma.init_buffer_bytes": 64*1024**2,
    "sm.compute_concurrency_level": 2,
    "sm.io_concurrency_level": 2,
    "vfs.s3.no_sign_request": "true"})
census = cxg.open_soma(census_version="stable", context=ctx)
print("opened", round(time.time()-t0,1))
hs = census["census_data"]["homo_sapiens"]
for filt in ["tissue_general == 'lung' and is_primary_data == True",
             "tissue in ['trachea','bronchus','respiratory airway','nasal cavity'] and is_primary_data == True"]:
    with hs.axis_query(measurement_name="RNA", obs_query=soma.AxisQuery(value_filter=filt)) as q:
        print(filt, "->", q.n_obs, round(time.time()-t0,1))
