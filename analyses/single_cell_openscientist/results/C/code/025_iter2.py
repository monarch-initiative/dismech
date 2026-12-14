# iter2: CF1 neutrophil availability figure and carina-restricted CF biopsy donor table

import pandas as pd, numpy as np, matplotlib.pyplot as plt
BASE = "/agent/jobs/a451ba9b-b601-4233-bd55-bb0664f17748/provenance"
# Census-wide CL:0000775 (neutrophil) primary cells in lung + respiratory system, by disease
lungneut = {"COVID-19":16000,"normal":12784,"squamous cell lung carcinoma":10450,
            "lung adenocarcinoma":8656,"non-small cell lung carcinoma":808,
            "chronic obstructive pulmonary disease":200,"small cell lung carcinoma":69,
            "lung cancer":13,"cystic fibrosis":0}
s = pd.Series(lungneut).sort_values()
fig,ax=plt.subplots(figsize=(6.4,3.6))
cols=["#E45756" if k=="cystic fibrosis" else "#9ecae1" for k in s.index]
ax.barh(range(len(s)), s.values+0.5, color=cols)
ax.set_yticks(range(len(s))); ax.set_yticklabels(s.index, fontsize=8)
ax.set_xscale("symlog"); ax.set_xlabel("Annotated neutrophils (CL:0000775), primary cells")
ax.set_title("CF1 is not testable: no annotated neutrophil in any CF sample\nCensus 2025-11-08, lung + respiratory system", fontsize=9)
ax.spines[["top","right"]].set_visible(False)
for i,v in enumerate(s.values): ax.text(v+0.6, i, str(v), va="center", fontsize=7)
plt.tight_layout(); plt.show()

# CF biopsy per-donor composition, carina of trachea only
b = pd.read_parquet(BASE+"/obs_cfbiopsy.parquet")
for c in ["cell_type","cell_type_ontology_term_id","disease","assay","tissue","donor_id"]: b[c]=b[c].astype(str)
car = b[b.tissue=="carina of trachea"]
comp = car.groupby(["donor_id","disease","assay"]).agg(n=("soma_joinid","size")).reset_index()
print(comp.to_string())
car.to_parquet(BASE+"/obs_cf_carina.parquet")
