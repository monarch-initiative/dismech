# Extracted verbatim from executed cells [18] of the OpenScientist run.
# Executor working directory is the job 'provenance/' folder; P = os.getcwd().

# ===== cell 18 (iteration 2, python) =====
# Test the spatial prediction of the depolarizing-GABA hypothesis: do ABAT-dependent regions coincide with the most chloride-immature regions?

import os, pandas as pd, numpy as np, re
import matplotlib.pyplot as plt
from scipy import stats
P="/agent/jobs/6afb1699-70b5-4c09-8341-a01e4327a9d9/provenance"
rows=pd.read_csv(f"{P}/bs/rows_metadata.csv"); cols=pd.read_csv(f"{P}/bs/columns_metadata.csv")
GENES=["ABAT","ALDH5A1","GAD1","GAD2","SLC32A1","SLC6A1","SLC6A11","SLC12A2","SLC12A5","SLC12A4","CLCN2",
       "GABRA1","GABRA2","GABRA5","GABRB1","GABRB2","GABRB3","GABRG2","GABRD","GABBR1",
       "TK2","DGUOK","POLG","TFAM","SUCLA2","SUCLG1","MPV17"]
sub=rows[rows.gene_symbol.isin(GENES)][["row_num","gene_symbol"]].sort_values("row_num")
M=pd.read_csv(f"{P}/expr_subset.csv", header=None).set_index(0)
M.index=sub.set_index("row_num").loc[M.index,"gene_symbol"].values; M.columns=cols.column_num.values
def age_days(a):
    m=re.match(r"(\d+)\s*(pcw|mos|yrs)", str(a).strip()); v,u=int(m.group(1)),m.group(2)
    return v*7.0 if u=="pcw" else (280.0+v*30.44 if u=="mos" else 280.0+v*365.25)
cols["pcd"]=cols.age.map(age_days); cols["prenatal"]=cols.pcd<280
E=pd.concat([cols[["age","pcd","prenatal","structure_acronym","structure_name","donor_id"]], M.T.set_index(cols.index)],axis=1)
print("all structure acronyms:", sorted(E.structure_acronym.unique()))

E["ratio"]=E.SLC12A2/E.SLC12A5
E["gaba_load"]=(E.GAD1+E.GAD2)/E.ABAT     # synthesis / degradation capacity proxy
NEO=["DFC","VFC","MFC","OFC","M1C","S1C","IPC","A1C","STC","ITC","V1C","Ocx","PCx","TCx","M1C-S1C","MFC-OFC"]
rmap={}
for k,v in {"neocortex":NEO,"hippocampus":["HIP"],"amygdala":["AMY"],"striatum":["STR"],
            "thalamus":["MD","DTH"],"cerebellum":["CBC","URL","CB"]}.items():
    for s in v: rmap[s]=k
E["region"]=E.structure_acronym.map(rmap)
R=E[E.region.notna()].copy(); pre=R[R.prenatal].copy()
print("\nprenatal n per region:", pre.groupby("region").size().to_dict())

# --- H: regions most dependent on ABAT (high ABAT, high GABA load) are also the most chloride-immature
reg=pre.groupby("region").agg(ABAT=("ABAT","median"), ratio=("ratio","median"),
                              gaba_load=("gaba_load","median"), KCC2=("SLC12A5","median"),
                              GAD=("GAD1","median"), n=("ABAT","size")).round(3)
print("\n=== prenatal regional medians ===");print(reg.to_string())
rho,p=stats.spearmanr(reg.ABAT, reg.ratio); print(f"\nRegional Spearman ABAT vs NKCC1/KCC2 (n=6 regions): rho={rho:+.3f}, p={p:.3f}")
rho2,p2=stats.spearmanr(reg.gaba_load, reg.ratio); print(f"Regional Spearman GABA-load vs NKCC1/KCC2: rho={rho2:+.3f}, p={p2:.3f}")

# sample-level, age-adjusted (partial Spearman via residuals on log age)
x=np.log10(pre.pcd.values)
def partial(a,b):
    ra=stats.linregress(x,a); rb=stats.linregress(x,b)
    return stats.spearmanr(a-(ra.intercept+ra.slope*x), b-(rb.intercept+rb.slope*x))
pr=partial(pre.ABAT.values, pre.ratio.values)
print(f"\nSample-level age-adjusted ABAT vs NKCC1/KCC2 (n={len(pre)} prenatal): rho={pr.statistic:+.3f}, p={pr.pvalue:.2e}")
pr2=partial(pre.gaba_load.values, pre.ratio.values)
print(f"Sample-level age-adjusted GABA-load vs NKCC1/KCC2: rho={pr2.statistic:+.3f}, p={pr2.pvalue:.2e}")
pr3=partial(pre.ABAT.values, pre.SLC12A5.values)
print(f"Sample-level age-adjusted ABAT vs KCC2: rho={pr3.statistic:+.3f}, p={pr3.pvalue:.2e}")
reg.to_csv(f"{P}/prenatal_regional_mismatch.csv")

fig,ax=plt.subplots(1,2,figsize=(12.5,5))
cmap={"neocortex":"#2a6ebb","hippocampus":"#cc4444","amygdala":"#dd8833","striatum":"#77aa44","thalamus":"#8855aa","cerebellum":"#118877"}
for r_,row in reg.iterrows():
    ax[0].scatter(row.ABAT,row.ratio,s=150,color=cmap[r_],label=r_)
    ax[0].annotate(r_,(row.ABAT,row.ratio),textcoords="offset points",xytext=(7,5),fontsize=9)
ax[0].set_xlabel("prenatal ABAT expression (median RPKM)")
ax[0].set_ylabel("prenatal NKCC1/KCC2 mRNA ratio (median)")
ax[0].set_title(f"Spatial mismatch: rho={rho:+.2f} across 6 regions")
for r_ in reg.index:
    d=pre[pre.region==r_]
    ax[1].scatter(np.log10(d.pcd), d.ratio, s=18, color=cmap[r_], alpha=.75, label=r_)
ax[1].set_xlabel("age (log10 post-conceptional days)"); ax[1].set_ylabel("NKCC1/KCC2 mRNA ratio")
ax[1].set_title("Prenatal chloride-immaturity index by region"); ax[1].legend(fontsize=8)
fig.suptitle("Where ABAT is most expressed prenatally is not where GABA is most likely depolarizing", fontsize=11)
plt.tight_layout(); plt.show()


