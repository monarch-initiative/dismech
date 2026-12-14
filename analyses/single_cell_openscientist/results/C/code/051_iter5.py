# iter5: CF per-donor composition-corrected pseudobulk CPM, airway epithelial compartment

import pandas as pd, numpy as np
from scipy.stats import mannwhitneyu
BASE = "/agent/jobs/a451ba9b-b601-4233-bd55-bb0664f17748/provenance"
full = pd.read_parquet(BASE+"/obs_cf_carina.parquet")
cap  = pd.read_parquet(BASE+"/cf_expr.parquet")
full["donor_id"]=full.donor_id.astype(str); full["ct"]=full.cell_type_ontology_term_id.astype(str)
cap["donor_id"]=cap.donor_id.astype(str);   cap["ct"]=cap.cell_type_ontology_term_id.astype(str)
tru = full.groupby(["donor_id","ct"]).size().rename("ntrue").reset_index()
cc  = cap.groupby(["donor_id","ct"]).size().rename("ncap").reset_index()
m = tru.merge(cc, on=["donor_id","ct"])
print("cap==min(ntrue,300):", (m.ncap==np.minimum(m.ntrue,300)).all(), "| total true", tru.ntrue.sum())

EPI = {"CL:0000646":"basal","CL:4033048":"suprabasal","CL:4030034":"multiciliated","CL:0000158":"club",
       "CL:0000151":"secretory","CL:0005006":"ionocyte","CL:0002370":"SMG mucous","CL:1000312":"nasal goblet",
       "CL:0000082":"lung epithelial","CL:0002480":"goblet"}
present = sorted(set(cap.ct) & set(EPI))
print([(c,EPI[c]) for c in present])
GEN=["SCNN1A","SCNN1B","SCNN1G","CFTR","SCGB1A1","MUC5AC","MUC5B","FOXI1","EPCAM"]

def pseudobulk(cts, label):
    sub = cap[cap.ct.isin(cts)]
    agg = sub.groupby(["donor_id","ct"]).agg(**{g:(g,"mean") for g in GEN}, mL=("lib","mean"),
                                             mN=("nnz","mean")).reset_index()
    a = agg.merge(m[["donor_id","ct","ntrue"]], on=["donor_id","ct"])
    for g in GEN: a[g+"_tot"]=a[g]*a.ntrue
    a["L_tot"]=a.mL*a.ntrue; a["N_tot"]=a.mN*a.ntrue; a["n"]=a.ntrue
    d = a.groupby("donor_id")[[g+"_tot" for g in GEN]+["L_tot","N_tot","n"]].sum().reset_index()
    for g in GEN: d[g]=d[g+"_tot"]/d.L_tot*1e6
    d["medlib"]=d.L_tot/d.n; d["mednnz"]=d.N_tot/d.n
    d["disease"]=d.donor_id.map(cap.drop_duplicates("donor_id").set_index("donor_id").disease.astype(str))
    d["compartment"]=label
    return d[["donor_id","disease","compartment","n","medlib","mednnz"]+GEN]

epi = pseudobulk(present, "airway epithelium")
print(epi.round(2).to_string())
epi.to_parquet(BASE+"/cf_epi_pb.parquet")
