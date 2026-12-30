# iter2: Assay and sex confound check within qualifying disease-vs-normal datasets

import pandas as pd, numpy as np, os
from scipy.stats import chi2_contingency
os.chdir("/agent/jobs/f1aa4f7b-b25f-4685-9f40-d91b984f4976/provenance")
A = pd.read_parquet("donor_assay.parquet")
ds_in = pd.read_csv(data_files[1]["path"], sep="\t"); dis=set(ds_in.mondo_id.dropna())
lab_dz = pd.read_parquet("lab_dz.parquet"); labmap=dict(zip(lab_dz.ontology_term_id, lab_dz.label))
NORMAL="PATO:0000461"
A["c"]=A.disease_ontology_term_id.astype(str).str.split(" || ", regex=False)
Ax=A.explode("c")
don = Ax.groupby(["dataset_id","donor_id","c"], observed=True).agg(
    assay=("assay", lambda s: "|".join(sorted(set(s)))), sex=("sex","first"), n=("n","sum")).reset_index()
rows=[]
for (mid, dset), d in don[don.c.isin(dis)].groupby(["c","dataset_id"], observed=True):
    nrm = don[(don.dataset_id==dset)&(don.c==NORMAL)]
    if len(d)<3 or len(nrm)<3: continue
    shared = set(d.assay) & set(nrm.assay)
    arm = np.r_[np.repeat("dis",len(d)), np.repeat("norm",len(nrm))]
    asy = np.r_[d.assay.to_numpy(), nrm.assay.to_numpy()]
    tab = pd.crosstab(pd.Series(arm), pd.Series(asy))
    V = 0.0
    if tab.shape[1]>1:
        chi2 = chi2_contingency(tab.values)[0]
        V = float(np.sqrt(chi2/(tab.values.sum()*(min(tab.shape)-1))))
    rows.append(dict(mondo_id=mid, label=labmap.get(mid,""), dataset_id=dset,
        dis_donors=len(d), norm_donors=len(nrm),
        dis_donors_shared_assay=int(d.assay.isin(shared).sum()),
        norm_donors_shared_assay=int(nrm.assay.isin(shared).sum()),
        assay_confounded=(len(shared)==0), assay_cramersV=round(V,3), n_assays=int(tab.shape[1]),
        frac_female_dis=round(float((d.sex=="female").mean()),2),
        frac_female_norm=round(float((nrm.sex=="female").mean()),2),
        dis_cells=int(d.n.sum()), norm_cells=int(nrm.n.sum())))
C = pd.DataFrame(rows)
C["clean_3v3"]=(~C.assay_confounded)&(C.dis_donors_shared_assay>=3)&(C.norm_donors_shared_assay>=3)
C["sex_gap"]=(C.frac_female_dis-C.frac_female_norm).abs()
C.to_parquet("confound_check.parquet", index=False)
print("qualifying (disease,dataset) pairs:", len(C),
      "| fully assay-confounded:", int(C.assay_confounded.sum()),
      "| V<0.3:", int((C.assay_cramersV<0.3).sum()), "| V>=0.5:", int((C.assay_cramersV>=0.5).sum()))
print("pairs passing assay-matched 3v3:", int(C.clean_3v3.sum()))
print("pairs with |sex gap| > 0.3:", int((C.sex_gap>0.3).sum()))
best = C[C.clean_3v3].groupby(["mondo_id","label"], observed=True).agg(
    datasets=("dataset_id","nunique"), dis_donors=("dis_donors_shared_assay","sum"),
    norm_donors=("norm_donors_shared_assay","sum"), maxV=("assay_cramersV","max"),
    max_sex_gap=("sex_gap","max")).reset_index().sort_values("dis_donors",ascending=False)
best.to_parquet("best_assay_matched.parquet", index=False)
print("\ndiseases keeping an assay-matched 3v3 design:", len(best), "of 53")
print(best.head(30).to_string())
lost = sorted(set(C[~C.mondo_id.isin(best.mondo_id)].label))
print("\nlost to assay confounding/thin shared arm (%d):"%len(lost), lost)
