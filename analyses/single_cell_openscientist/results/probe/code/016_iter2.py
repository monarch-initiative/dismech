# iter2: Verify probe.json and the pip --target install persist across iterations, and reproduce the ionocyte count

import os, time, json
sys = __import__("sys")
base = os.getcwd()
out = {"cwd": base}

# 1) does the probe.json artifact persist across iterations?
p = os.path.join(base, "probe.json")
out["probe_json_exists"] = os.path.exists(p)
out["probe_json_bytes"] = os.path.getsize(p) if os.path.exists(p) else None
if os.path.exists(p):
    d = json.load(open(p))
    out["probe_json_top_level_keys"] = list(d.keys())
    out["probe_json_roundtrip_ok"] = (d["step3_census"]["n_cells"] == 2623
                                      and d["step3_census"]["census_build_date"] == "2025-11-08")

# 2) does the pip --target install persist across iterations / fresh namespaces?
target = os.path.join(base, "pylibs")
out["pylibs_exists"] = os.path.isdir(target)
out["pylibs_MiB"] = round(sum(os.path.getsize(os.path.join(dp, f))
                              for dp, _, fs in os.walk(target) for f in fs) / 2**20, 1) if os.path.isdir(target) else None
if target not in sys.path:
    sys.path.insert(0, target)
os.environ["TMPDIR"] = os.path.join(base, "pip_tmp")

t = time.time()
cc = __import__("cellxgene_census"); tiledbsoma = __import__("tiledbsoma")
out["reimport_seconds_no_reinstall"] = round(time.time() - t, 2)
out["versions"] = {"cellxgene_census": cc.__version__, "tiledbsoma": tiledbsoma.__version__}

# 3) reproduce the step-3 count on a second, independent run
ctx = tiledbsoma.options.SOMATileDBContext(tiledb_config={
    "soma.init_buffer_bytes": 64 * 1024**2,
    "sm.compute_concurrency_level": 2,
    "sm.io_concurrency_level": 2,
    "vfs.s3.no_sign_request": "true"})
t0 = time.time()
census = cc.open_soma(census_version="stable", context=ctx)
t_open = round(time.time() - t0, 2)
t1 = time.time()
obs = (census["census_data"]["homo_sapiens"].obs
       .read(value_filter="cell_type_ontology_term_id == 'CL:0017000' and is_primary_data == True",
             column_names=["dataset_id", "donor_id", "disease", "tissue_general"])
       .concat().to_pandas())
out["rerun"] = {"open_soma_seconds": t_open,
                "obs_query_seconds": round(time.time() - t1, 2),
                "n_cells": int(obs.shape[0]),
                "n_datasets": int(obs.dataset_id.nunique()),
                "n_donors": int(obs.donor_id.nunique()),
                "matches_iteration1": int(obs.shape[0]) == 2623}
out["peak_rss_GiB"] = round(int([l for l in open("/proc/self/status") if l.startswith("VmHWM")][0].split()[1]) / 1048576, 2)

# append verification block to the artifact
if os.path.exists(p):
    d["step5_verification_iteration2"] = out
    json.dump(d, open(p, "w"), indent=2, default=str)
    out["probe_json_bytes_after_update"] = os.path.getsize(p)

print(json.dumps(out, indent=2, default=str))
