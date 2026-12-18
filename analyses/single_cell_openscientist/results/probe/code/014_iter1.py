# iter1: Step 3b: count primary human pulmonary ionocytes (CL:0017000) in the stable Census, obs columns only

import os, time, json
sys = __import__("sys")
base = os.getcwd(); target = os.path.join(base, "pylibs")
if target not in sys.path: sys.path.insert(0, target)
os.environ["TMPDIR"] = os.path.join(base, "pip_tmp")
cc = __import__("cellxgene_census"); tiledbsoma = __import__("tiledbsoma")

ctx = tiledbsoma.options.SOMATileDBContext(tiledb_config={
    "soma.init_buffer_bytes": 64 * 1024**2,
    "sm.compute_concurrency_level": 2,
    "sm.io_concurrency_level": 2,
    "vfs.s3.no_sign_request": "true",
})
out = {}
t0 = time.time()
census = cc.open_soma(census_version="stable", context=ctx)
out["open_soma_seconds"] = round(time.time()-t0, 2)

cols = ["dataset_id", "donor_id", "disease", "tissue_general"]
t1 = time.time()
obs = (census["census_data"]["homo_sapiens"].obs
       .read(value_filter="cell_type_ontology_term_id == 'CL:0017000' and is_primary_data == True",
             column_names=cols)
       .concat().to_pandas())
out["obs_query_seconds"] = round(time.time()-t1, 2)
out["n_cells_CL_0017000_primary"] = int(obs.shape[0])
out["n_datasets"] = int(obs.dataset_id.nunique())
out["n_donors"] = int(obs.donor_id.nunique())
out["top_tissue_general"] = obs.tissue_general.value_counts().head(10).to_dict()
out["top_disease"] = obs.disease.value_counts().head(10).to_dict()
out["cells_per_dataset_top10"] = obs.dataset_id.value_counts().head(10).to_dict()
out["peak_rss_GiB"] = round(int([l for l in open("/proc/self/status") if l.startswith("VmHWM")][0].split()[1])/1048576, 2)
out["step3_total_seconds"] = round(time.time()-t0, 2)

with open(os.path.join(base, "census_query.json"), "w") as f:
    json.dump(out, f, indent=2, default=str)
print(json.dumps(out, indent=2, default=str))
