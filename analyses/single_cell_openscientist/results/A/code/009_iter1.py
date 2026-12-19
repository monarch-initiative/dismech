# iter1: Define airway epithelial CL list and pull obs for all such human cells

import os, time
_sys = __import__("sys"); _sys.path.insert(0, "/agent/jobs/ee66acd2-caef-43bf-91c6-fcf8ac164fd6/provenance/pylibs")
cxg = __import__("cellxgene_census"); soma = __import__("tiledbsoma")
import pandas as pd, json
t0=time.time()
ctx = soma.SOMATileDBContext(tiledb_config={"soma.init_buffer_bytes":64*1024**2,
  "sm.compute_concurrency_level":2,"sm.io_concurrency_level":2,"vfs.s3.no_sign_request":"true"})
census = cxg.open_soma(census_version="2025-11-08", context=ctx)
hs = census["census_data"]["homo_sapiens"]

AIRWAY_CL = {
 "CL:0017000":"pulmonary ionocyte","CL:0005006":"ionocyte",
 "CL:0000158":"club cell","CL:1000272":"lung secretory cell","CL:0000151":"secretory cell",
 "CL:0002633":"respiratory basal cell","CL:0000646":"basal cell","CL:4033048":"respiratory suprabasal cell",
 "CL:0002145":"multiciliated columnar cell of tracheobronchial tree","CL:0005012":"multiciliated epithelial cell",
 "CL:4030046":"respiratory tract multiciliated cell","CL:0000064":"ciliated cell","CL:1000271":"lung ciliated cell",
 "CL:0002480":"nasal mucosa goblet cell","CL:1000312":"bronchial goblet cell","CL:0019003":"tracheobronchial goblet cell",
 "CL:0000160":"goblet cell","CL:0000319":"mucus secreting cell","CL:0019001":"tracheobronchial serous cell",
 "CL:0000313":"serous secreting cell","CL:4030023":"respiratory tract hillock cell",
 "CL:0002075":"brush cell of tracheobronchial tree","CL:1000223":"pulmonary neuroendocrine cell",
 "CL:0002632":"epithelial cell of lower respiratory tract","CL:0002328":"bronchial epithelial cell",
 "CL:0002370":"respiratory goblet cell","CL:4033044":"tracheobronchial serous cell(alt)",
}
ids = [k for k in AIRWAY_CL if k.startswith("CL:")]
flt = "cell_type_ontology_term_id in " + json.dumps(ids).replace('"',"'") + " and is_primary_data == True"
with hs.axis_query(measurement_name="RNA", obs_query=soma.AxisQuery(value_filter=flt)) as q:
    print("airway epi cells (all tissues):", q.n_obs, round(time.time()-t0,1))

cols = ["soma_joinid","dataset_id","donor_id","disease","assay","tissue","tissue_general",
        "cell_type","cell_type_ontology_term_id","sex","raw_sum","nnz"]
ob = cxg.get_obs(census,"homo_sapiens", value_filter=flt, column_names=cols)
print(ob.shape, round(time.time()-t0,1))
ob.to_parquet("airway_epi_obs.parquet")
print(ob["tissue_general"].value_counts().head(10))
print(ob["disease"].value_counts().head(12))
