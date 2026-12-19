# iter5: Verify four audit rows by querying Census directly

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
obs = census["census_data"]["homo_sapiens"].obs
checks = {
 "MONDO:0007915 SLE": "disease_ontology_term_id == 'MONDO:0007915'",
 "MONDO:0005021 DCM": "disease_ontology_term_id == 'MONDO:0005021'",
 "CL:0017000 ionocyte": "cell_type_ontology_term_id == 'CL:0017000'",
 "CL:0000746 cardiac muscle cell": "cell_type_ontology_term_id == 'CL:0000746'",
}
out={}
for k,f in checks.items():
    parts=[tb for tb in obs.read(column_names=["dataset_id","donor_id","disease_ontology_term_id","cell_type_ontology_term_id"],
                                 value_filter="is_primary_data == True and "+f)]
    d = pa.concat_tables(parts).to_pandas()
    out[k]=dict(cells=len(d), datasets=d.dataset_id.nunique(),
                donors=len(d.drop_duplicates(["dataset_id","donor_id"])))
    print(k, out[k], "t=%.1f"%(time.time()-t0))
census.close()

m = pd.read_parquet("obs_master.parquet"); m["dz"]=m.disease_ontology_term_id.astype(str)
def mine_dz(x):
    d=m[m.dz==x]; return dict(cells=int(d.n.sum()), datasets=d.dataset_id.nunique(),
                              donors=len(d.drop_duplicates(["dataset_id","donor_id"])))
def mine_ct(x):
    d=m[m.cell_type_ontology_term_id==x]; return dict(cells=int(d.n.sum()), datasets=d.dataset_id.nunique(),
                              donors=len(d.drop_duplicates(["dataset_id","donor_id"])))
print("\n--- comparison (live query vs my aggregate) ---")
for k, mine in [("MONDO:0007915 SLE", mine_dz("MONDO:0007915")),
                ("MONDO:0005021 DCM", mine_dz("MONDO:0005021")),
                ("CL:0017000 ionocyte", mine_ct("CL:0017000")),
                ("CL:0000746 cardiac muscle cell", mine_ct("CL:0000746"))]:
    ok = all(out[k][f]==mine[f] for f in ("cells","datasets","donors"))
    print("%-32s live=%s mine=%s  %s"%(k, out[k], mine, "MATCH" if ok else "MISMATCH"))
