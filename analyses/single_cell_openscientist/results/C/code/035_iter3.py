# iter3: UC2: per-donor colonocyte pseudobulk CPM for butyrate oxidation and ketogenesis genes

import pandas as pd, numpy as np, matplotlib.pyplot as plt
from scipy.stats import mannwhitneyu
BASE = "/agent/jobs/a451ba9b-b601-4233-bd55-bb0664f17748/provenance"
obs = pd.read_parquet(BASE+"/obs_uc_capped2.parquet")
M = np.load(BASE+"/ucc_mat.npy")
var = pd.read_parquet(BASE+"/var_genes.parquet").sort_values("soma_joinid").reset_index(drop=True)
G = {g:i for i,g in enumerate(var.feature_name)}

sel = (obs.cell_type_ontology_term_id=="CL:1000347") & (obs.tissue=="colonic epithelium")
o = obs[sel]; Ms = M[sel.to_numpy()]
rows=[]
for don, idx in o.groupby("donor_id").indices.items():
    sub=o.iloc[idx]
    rows.append(dict(donor=don, disease=sub.disease.iloc[0], ncell=len(sub), lib=sub.lib.sum(),
                     **{g: Ms[idx, G[g]].sum() for g in G}))
pb = pd.DataFrame(rows)
GENES = ["HMGCS2","ACADS","SLC16A1","CPT1A","ACADM","ACAT1","OXCT1","SLC16A3"]
for g in GENES: pb[g+"_cpm"] = pb[g]/pb["lib"]*1e6
pb["arm"] = np.where(pb.disease=="ulcerative colitis","UC inflamed",
             np.where(pb.donor.str.contains("non_inflamed"),"UC non-inflamed","healthy"))
print(pb[["donor","arm","ncell","lib"]+[g+"_cpm" for g in GENES]].round(1).to_string())

res=[]
for g in GENES:
    a = pb.loc[pb.disease=="ulcerative colitis", g+"_cpm"].values
    b = pb.loc[pb.disease=="normal", g+"_cpm"].values
    U,p = mannwhitneyu(a,b,alternative="two-sided")
    l2 = np.log2((np.median(a)+1e-3)/(np.median(b)+1e-3))
    # strict: UC inflamed vs healthy only
    bh = pb.loc[pb.arm=="healthy", g+"_cpm"].values
    U2,p2 = mannwhitneyu(a,bh,alternative="two-sided")
    l2h = np.log2((np.median(a)+1e-3)/(np.median(bh)+1e-3))
    res.append(dict(gene=g, med_UC=np.median(a), med_norm=np.median(b), log2FC=l2, p=p,
                    med_healthy=np.median(bh), log2FC_vs_healthy=l2h, p_vs_healthy=p2))
res = pd.DataFrame(res)
print(); print(res.round(4).to_string())
pb.to_parquet(BASE+"/uc2_pb.parquet"); res.to_csv(BASE+"/uc2_res.csv", index=False)
