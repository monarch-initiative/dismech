# iter2: Read assay/suspension/sex per donor for the datasets that qualify for a 3v3 comparison

sys = __import__("sys"); import os
os.chdir("/agent/jobs/f1aa4f7b-b25f-4685-9f40-d91b984f4976/provenance")
P = os.getcwd()+"/pylibs"
if P not in sys.path: sys.path.insert(0, P)
import time, pandas as pd
pa = __import__("pyarrow")
m = pd.read_parquet("obs_master.parquet")
ds_in = pd.read_csv(data_files[1]["path"], sep="\t"); dis=set(ds_in.mondo_id.dropna())
NORMAL="PATO:0000461"
mm = m.assign(c=m.disease_ontology_term_id.astype(str).str.split(" || ", regex=False)).explode("c")
dd = mm.groupby(["c","dataset_id","donor_id"], observed=True)["n"].sum().reset_index()
nd = dd[dd.c==NORMAL].groupby("dataset_id", observed=True)["donor_id"].nunique()
q = dd[dd.c.isin(dis)].groupby(["c","dataset_id"], observed=True)["donor_id"].nunique().reset_index(name="dis_donors")
q["norm_donors"]=q.dataset_id.map(nd).fillna(0).astype(int)
qd = sorted(q[(q.dis_donors>=3)&(q.norm_donors>=3)].dataset_id.unique())
print("qualifying datasets:", len(qd))
t0=time.time()
cc = __import__("cellxgene_census"); soma = __import__("tiledbsoma")
ctx = soma.SOMATileDBContext(tiledb_config={"soma.init_buffer_bytes": 64*1024**2,
    "sm.compute_concurrency_level": 2, "sm.io_concurrency_level": 2, "vfs.s3.no_sign_request": "true"})
census = cc.open_soma(census_version="2025-11-08", context=ctx)
obs = census["census_data"]["homo_sapiens"].obs
flt = "is_primary_data == True and dataset_id in %r" % (qd,)
parts=[]
for tb in obs.read(column_names=["dataset_id","donor_id","disease_ontology_term_id","assay","suspension_type","sex"],
                   value_filter=flt):
    parts.append(tb.group_by(["dataset_id","donor_id","disease_ontology_term_id","assay","suspension_type","sex"]).aggregate([([],"count_all")]))
census.close()
A = pa.concat_tables(parts).to_pandas()
A = A.groupby(["dataset_id","donor_id","disease_ontology_term_id","assay","suspension_type","sex"], observed=True)["count_all"].sum().reset_index(name="n")
A.to_parquet("donor_assay.parquet", index=False)
print("donor-assay rows:", len(A), "cells:", A.n.sum(), "t=%.1f"%(time.time()-t0))
print(A.head(3).to_string())
