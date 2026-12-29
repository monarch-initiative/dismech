# iter2: Spatial-only coverage and testable (disease, cell type) pairs

import pandas as pd, numpy as np, os
os.chdir("/agent/jobs/f1aa4f7b-b25f-4685-9f40-d91b984f4976/provenance")
m = pd.read_parquet("obs_master.parquet"); sp = pd.read_parquet("obs_spatial.parquet")
ds_in = pd.read_csv(data_files[1]["path"], sep="\t"); ct_in = pd.read_csv(data_files[0]["path"], sep="\t")
lab_dz = pd.read_parquet("lab_dz.parquet"); labmap=dict(zip(lab_dz.ontology_term_id, lab_dz.label))
def comps(s): return s.astype(str).str.split(" || ", regex=False)
rna_dz = set(m.assign(c=comps(m.disease_ontology_term_id)).explode("c").c.unique())
spa_dz = set(sp.assign(c=comps(sp.disease_ontology_term_id)).explode("c").c.unique())
dis = set(ds_in.mondo_id.dropna())
only_sp = sorted((spa_dz - rna_dz) & dis)
print("dismech diseases in spatial only:", [(d, labmap.get(d,"?")) for d in only_sp])
spx = sp.assign(c=comps(sp.disease_ontology_term_id)).explode("c")
print(spx[spx.c.isin(only_sp)].groupby("c", observed=True).agg(cells=("n","sum"), datasets=("dataset_id","nunique")).to_string())
rna_ct = set(m.cell_type_ontology_term_id.unique()); spa_ct=set(sp.cell_type_ontology_term_id.unique())
only_ct = sorted((spa_ct-rna_ct) & set(ct_in.cl_id))
print("dismech cell types in spatial only:", only_ct)
print("total dismech MONDO ids present in RNA or spatial:", len((rna_dz|spa_dz) & dis))

# ---- testable (disease, cell type) pairs: >=3 disease donors and >=3 normal donors, each with >=10 cells of the type, in one dataset
NORMAL="PATO:0000461"
mm = m.assign(c=comps(m.disease_ontology_term_id)).explode("c")
dd = mm.groupby(["c","dataset_id","donor_id","cell_type_ontology_term_id"], observed=True)["n"].sum().reset_index()
dd = dd[dd.n>=10]
norm = dd[dd.c==NORMAL].groupby(["dataset_id","cell_type_ontology_term_id"], observed=True)["donor_id"].nunique()
disr = dd[dd.c.isin(dis)].groupby(["c","dataset_id","cell_type_ontology_term_id"], observed=True)["donor_id"].nunique().reset_index(name="dis_donors")
disr["norm_donors"] = pd.MultiIndex.from_frame(disr[["dataset_id","cell_type_ontology_term_id"]]).map(norm).fillna(0).astype(int)
ok = disr[(disr.dis_donors>=3)&(disr.norm_donors>=3)]
print("\ntestable (disease, cell type, dataset) triples:", len(ok))
pairs = ok.groupby(["c","cell_type_ontology_term_id"], observed=True).agg(
    n_datasets=("dataset_id","nunique"), max_dis_donors=("dis_donors","max"), max_norm_donors=("norm_donors","max")).reset_index()
print("distinct testable (disease, cell type) pairs:", len(pairs),
      "| distinct diseases:", pairs.c.nunique(), "| distinct cell types:", pairs.cell_type_ontology_term_id.nunique())
pairs["dismech_cited"] = pairs.cell_type_ontology_term_id.isin(set(ct_in.cl_id))
print("pairs whose cell type is cited anywhere in dismech:", int(pairs.dismech_cited.sum()))
pairs.to_parquet("testable_pairs.parquet", index=False)
print(pairs[pairs.dismech_cited].groupby("c").size().sort_values(ascending=False).head(15).rename("n_dismech_cell_types").to_frame().assign(
    label=lambda d: d.index.map(labmap)).to_string())
