# iter4: UC3 part 2: composition-corrected whole-mucosa P2RY14 per donor, UC vs normal

import pandas as pd, numpy as np
from scipy.stats import mannwhitneyu
BASE = "/agent/jobs/a451ba9b-b601-4233-bd55-bb0664f17748/provenance"
obs = pd.read_parquet(BASE+"/obs_uc_capped2.parquet")
full = pd.read_parquet(BASE+"/obs_uc_colon.parquet")
for c in ["cell_type","cell_type_ontology_term_id","disease","assay","donor_id","tissue"]: full[c]=full[c].astype(str)
M = np.load(BASE+"/ucc_mat.npy")
var = pd.read_parquet(BASE+"/var_genes.parquet").sort_values("soma_joinid").reset_index(drop=True)
G = {g:i for i,g in enumerate(var.feature_name)}
obs["P2RY14"] = M[:, G["P2RY14"]]

# per donor x cell type: mean counts and mean lib from capped sample
agg = obs.groupby(["donor_id","cell_type_ontology_term_id"]).agg(
        mP=("P2RY14","mean"), mL=("lib","mean"), ncap=("P2RY14","size")).reset_index()
# true cell numbers from full obs
tru = full.groupby(["donor_id","cell_type_ontology_term_id"]).size().rename("ntrue").reset_index()
a = agg.merge(tru, on=["donor_id","cell_type_ontology_term_id"])
a["P_tot"] = a.mP*a.ntrue; a["L_tot"] = a.mL*a.ntrue
meta = full.groupby("donor_id").agg(disease=("disease","first"), tissue=("tissue","first"),
                                    assay=("assay","first"), ncells=("soma_joinid","size")).reset_index()
don = a.groupby("donor_id")[["P_tot","L_tot"]].sum().reset_index().merge(meta, on="donor_id")
don["P2RY14_cpm"] = don.P_tot/don.L_tot*1e6
don["scheme"] = np.where(don.tissue=="colonic epithelium","epithelium-enriched","whole mucosa")
print(don[["donor_id","disease","scheme","assay","ncells","P2RY14_cpm"]].sort_values(["scheme","disease"]).round(2).to_string())
for sch in don.scheme.unique():
    d = don[(don.scheme==sch)&(don.assay=="10x 3' v2")]
    x = d.loc[d.disease=="ulcerative colitis","P2RY14_cpm"].values
    y = d.loc[d.disease=="normal","P2RY14_cpm"].values
    if len(x)>=3 and len(y)>=3:
        U,p = mannwhitneyu(x,y,alternative="two-sided")
        print(f"\n{sch} (10x 3' v2): UC n={len(x)} med={np.median(x):.2f} | normal n={len(y)} med={np.median(y):.2f} "
              f"log2FC={np.log2(np.median(x)/np.median(y)):.2f} p={p:.4f}")
don.to_parquet(BASE+"/uc3_don.parquet")
