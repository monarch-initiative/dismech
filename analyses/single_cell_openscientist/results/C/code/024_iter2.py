# iter2: Resolve gene soma_joinids and check global neutrophil annotation in Census

import os, time
sp = __import__("subprocess")
BASE = "/agent/jobs/a451ba9b-b601-4233-bd55-bb0664f17748/provenance"
PRE = open(BASE+"/prelude.py").read()
script = PRE + '''
GENES = ["HMGCS2","ACADS","SLC16A1","CPT1A","ACADM","ACAT1","OXCT1","SLC16A3",
         "P2RY14","P2RY12","P2RY2","MUC2","TFF3","EPCAM","PTPRC","CFTR","FOXI1",
         "SCNN1A","SCNN1B","SCNN1G","SCGB1A1","MKI67","CEACAM8","FCGR3B","CSF3R","S100A8","S100A9",
         "SLC26A9","ATP12A","MUC5AC","MUC5B","CA2","AQP8","SLC26A3","KRT20","GUCA2A","GUCA2B"]
c = open_census()
var = cellxgene_census.get_var(c,"homo_sapiens", value_filter="feature_name in %r" % GENES,
        column_names=["soma_joinid","feature_id","feature_name"])
var.to_parquet(BASE+"/var_genes.parquet")
print(var.to_string())
missing = set(GENES)-set(var.feature_name)
print("MISSING:", missing)
t=time.time()
n = cellxgene_census.get_obs(c,"homo_sapiens",
  value_filter="cell_type_ontology_term_id == 'CL:0000775' and is_primary_data == True",
  column_names=["soma_joinid","dataset_id","tissue_general","disease","donor_id"])
print("neutrophils in census:", n.shape, time.time()-t)
print(n.tissue_general.astype(str).value_counts().head(10).to_dict())
print(n[n.tissue_general.astype(str).isin(["lung","respiratory system"])].disease.astype(str).value_counts().head(10).to_dict())
'''
open(BASE+"/w8.py","w").write(script)
t=time.time(); r = sp.run(["python", BASE+"/w8.py"], capture_output=True, text=True, cwd=BASE, timeout=55)
print(r.returncode, r.stdout[-5000:], r.stderr[-1200:], time.time()-t)
