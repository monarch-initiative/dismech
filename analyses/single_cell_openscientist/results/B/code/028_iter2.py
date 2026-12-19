# iter2: Assay and sex confound check within qualifying disease-vs-normal datasets

import pandas as pd, numpy as np, os
from scipy.stats import chi2_contingency, fisher_exact
os.chdir("/agent/jobs/f1aa4f7b-b25f-4685-9f40-d91b984f4976/provenance")
A = pd.read_parquet("donor_assay.parquet")
ds_in = pd.read_csv(data_files[1]["path"], sep="\t"); dis=set(ds_in.mondo_id.dropna())
lab_dz = pd.read_parquet("lab_dz.parquet"); labmap=dict(zip(lab_dz.ontology_term_id, lab_dz.label))
NORMAL="PATO:0000461"
A["c"]=A.disease_ontology_term_id.astype(str).str.split(" || ", regex=False)
Ax=A.explode("c")
# donor-level: one assay set per donor
don = Ax.groupby(["dataset_id","donor_id","c"], observed=True).agg(
    assay=("assay", lambda s: "|".join(sorted(set(s)))), sex=("sex","first"), n=("n","sum")).reset_index()
rows=[]
for (mid, dset), d in don[don.c.isin(dis)].groupby(["c","dataset_id"], observed=True):
    nrm = don[(don.dataset_id==dset)&(don.c==NORMAL)]
    if len(d)<3 or len(nrm)<3: continue
    sa, sn = set(d.assay), set(nrm.assay)
    shared = sa & sn
    d_sh = d.assay.isin(shared).sum(); n_sh = nrm.assay.isin(shared).sum()
    # cramer V on donor x (disease vs normal) x assay
    tab = pd.crosstab(pd.concat([pd.Series(["dis"]*len(d)), pd.Series(["norm"]*len(nrm))]),
                      pd.concat([d.assay.reset_index(drop=True), nrm.assay.reset_index(drop=True)]))
    if tab.shape[1]>1:
        chi2 = chi2_contingency(tab.values)[0]; V = np.sqrt(chi2/ (tab.values.sum()*(min(tab.shape)-1)))
    else: V = 0.0
    # sex
    sd = (d.sex=="female").mean(); sn_ = (nrm.sex=="female").mean()
    rows.append(dict(mondo_id=mid, label=labmap.get(mid,""), dataset_id=dset,
        dis_donors=len(d), norm_donors=len(nrm),
        dis_donors_shared_assay=int(d_sh), norm_donors_shared_assay=int(n_sh),
        assay_confounded=(len(shared)==0), assay_cramersV=round(float(V),3),
        n_assay_combos=tab.shape[1], frac_female_dis=round(float(sd),2), frac_female_norm=round(float(sn_),2),
        dis_cells=int(d.n.sum()), norm_cells=int(nrm.n.sum())))
C = pd.DataFrame(rows)
C.to_parquet("confound_check.parquet", index=False)
print("qualifying (disease,dataset) pairs:", len(C))
print("fully assay-confounded (disjoint assays):", int(C.assay_confounded.sum()))
print("clean (V<0.3):", int((C.assay_cramersV<0.3).sum()), "| strong assay imbalance (V>=0.5):", int((C.assay_cramersV>=0.5).sum()))
# clean 3v3 after requiring >=3 donors per arm ON THE SHARED assay
C["clean_3v3"] = (~C.assay_confounded)&(C.dis_donors_shared_assay>=3)&(C.norm_donors_shared_assay>=3)
print("pairs passing assay-matched 3v3:", int(C.clean_3v3.sum()))
best = C[C.clean_3v3].groupby(["mondo_id","label"]).agg(
    datasets=("dataset_id","nunique"), dis_donors=("dis_donors_shared_assay","sum"),
    norm_donors=("norm_donors_shared_assay","sum"), maxV=("assay_cramersV","max")).reset_index().sort_values("dis_donors",ascending=False)
best.to_parquet("best_assay_matched.parquet", index=False)
print("\ndiseases with an assay-matched 3v3 design:", len(best), "of 53")
print(best.head(25).to_string())
print("\ndropped by assay matching:", sorted(set(C.label)-set(best.label)))
