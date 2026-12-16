# iter5: CF2 refined: within-cell-type pseudobulk, avoiding the massive composition difference between arms

import pandas as pd, numpy as np
from scipy.stats import mannwhitneyu
import matplotlib.pyplot as plt
BASE = "/agent/jobs/a451ba9b-b601-4233-bd55-bb0664f17748/provenance"
cap = pd.read_parquet(BASE+"/cf_expr.parquet")
cap["donor_id"]=cap.donor_id.astype(str); cap["ct"]=cap.cell_type_ontology_term_id.astype(str); cap["disease"]=cap.disease.astype(str)
GEN=["SCNN1A","SCNN1B","SCNN1G","CFTR","EPCAM","SCGB1A1","MUC5AC","MUC5B","FOXI1"]
NAMES={"CL:4030034":"multiciliated","CL:0000158":"club","CL:0000646":"basal","CL:4033048":"suprabasal","CL:0000151":"secretory"}
out=[]
for ct,nm_ct in NAMES.items():
    s = cap[cap.ct==ct]
    pb = s.groupby(["donor_id","disease"]).agg(n=("lib","size"), L=("lib","sum"),
        **{g:(g,"sum") for g in GEN}).reset_index()
    pb = pb[pb.n>=20]                      # >=20 cells of the cell type per donor
    for g in GEN: pb[g]=pb[g]/pb.L*1e6
    a=pb[pb.disease=="cystic fibrosis"]; b=pb[pb.disease=="normal"]
    if len(a)<3 or len(b)<3:
        print(nm_ct,"skipped", len(a), len(b)); continue
    for g in GEN:
        out.append(dict(cell_type=nm_ct, gene=g, n_cf=len(a), n_nm=len(b),
            cf_med=a[g].median(), nm_med=b[g].median(),
            log2FC=np.log2((a[g].median()+1)/(b[g].median()+1)),
            p=mannwhitneyu(a[g],b[g],alternative="two-sided").pvalue))
    if nm_ct=="multiciliated": MC=pb.copy()
r=pd.DataFrame(out)
print(r[r.gene.isin(["SCNN1A","SCNN1B","SCNN1G","EPCAM","CFTR"])].round(3).to_string())
r.to_csv(BASE+"/cf2_withinct.csv",index=False)
