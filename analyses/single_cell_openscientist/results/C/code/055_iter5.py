# iter5: Self-proposed claim: CF airway epithelial composition, per-donor shares (uncapped, all 40,675 carina cells)

import pandas as pd, numpy as np
from scipy.stats import mannwhitneyu
import matplotlib.pyplot as plt
BASE = "/agent/jobs/a451ba9b-b601-4233-bd55-bb0664f17748/provenance"
f = pd.read_parquet(BASE+"/obs_cf_carina.parquet")
f["donor_id"]=f.donor_id.astype(str); f["ct"]=f.cell_type_ontology_term_id.astype(str)
f["disease"]=f.disease.astype(str)
EPI={"CL:0000646":"basal","CL:4033048":"suprabasal","CL:4030034":"multiciliated","CL:0000158":"club",
     "CL:0000151":"secretory","CL:0005006":"ionocyte","CL:0002370":"SMG mucous","CL:0002480":"goblet",
     "CL:1000312":"nasal goblet","CL:0000082":"lung epithelial"}
e = f[f.ct.isin(EPI)].copy(); e["lbl"]=e.ct.map(EPI)
tab = e.pivot_table(index=["donor_id","disease"], columns="lbl", aggfunc="size", fill_value=0)
tab["total"]=tab.sum(1)
frac = tab.drop(columns="total").div(tab.total,axis=0)
frac["total"]=tab.total; frac=frac.reset_index()
print(frac.round(4).to_string())
cf=frac[frac.disease=="cystic fibrosis"]; nm=frac[frac.disease=="normal"]
rows=[]
for c in EPI.values():
    a,b=cf[c].to_numpy(),nm[c].to_numpy()
    rows.append(dict(cell_type=c, cf_med=np.median(a), nm_med=np.median(b),
                     FC=(np.median(a)+1e-4)/(np.median(b)+1e-4),
                     p=mannwhitneyu(a,b,alternative="two-sided").pvalue))
r=pd.DataFrame(rows).sort_values("p"); print("\n", r.round(4).to_string())
frac.to_parquet(BASE+"/cf_comp.parquet"); r.to_csv(BASE+"/cf_comp_res.csv",index=False)
