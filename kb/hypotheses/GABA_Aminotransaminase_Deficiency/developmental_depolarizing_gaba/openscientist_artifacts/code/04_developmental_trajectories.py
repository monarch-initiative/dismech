# Extracted verbatim from executed cells [13, 14, 15] of the OpenScientist run.
# Executor working directory is the job 'provenance/' folder; P = os.getcwd().

# ===== cell 13 (iteration 1, python) =====
# Developmental trajectories of ABAT, NKCC1/KCC2 and GABA-A subunits in human neocortex (BrainSpan)

import os, pandas as pd, numpy as np, re, json
P="/agent/jobs/6afb1699-70b5-4c09-8341-a01e4327a9d9/provenance"
rows=pd.read_csv(f"{P}/bs/rows_metadata.csv"); cols=pd.read_csv(f"{P}/bs/columns_metadata.csv")
GENES=["ABAT","ALDH5A1","GAD1","GAD2","SLC32A1","SLC6A1","SLC6A11","SLC12A2","SLC12A5","SLC12A4","CLCN2",
       "GABRA1","GABRA2","GABRA5","GABRB1","GABRB2","GABRB3","GABRG2","GABRD","GABBR1",
       "TK2","DGUOK","POLG","TFAM","SUCLA2","SUCLG1","MPV17"]
sub=rows[rows.gene_symbol.isin(GENES)][["row_num","gene_symbol"]].sort_values("row_num")
M=pd.read_csv(f"{P}/expr_subset.csv", header=None).set_index(0)
M.index=sub.set_index("row_num").loc[M.index,"gene_symbol"].values
M.columns=cols.column_num.values
print("matrix", M.shape)

def age_days(a):
    m=re.match(r"(\d+)\s*(pcw|mos|yrs)", str(a).strip())
    if not m: return np.nan
    v,u=int(m.group(1)),m.group(2)
    return v*7.0 if u=="pcw" else (280.0+v*30.44 if u=="mos" else 280.0+v*365.25)
cols["pcd"]=cols.age.map(age_days); cols["prenatal"]=cols.pcd<280
NEO=["DFC","VFC","MFC","OFC","M1C","S1C","IPC","A1C","STC","ITC","V1C","Ocx","PCx","TCx","M1C-S1C","MFC-OFC"]
cols["neo"]=cols.structure_acronym.isin(NEO)

E=M.T.copy(); E.index=cols.index
E=pd.concat([cols[["age","pcd","prenatal","structure_acronym","neo","donor_id","gender"]],E],axis=1)
neo=E[E.neo & E.pcd.notna()].copy()
print("neocortical samples:",len(neo),"donors:",neo.donor_id.nunique(),
      "| prenatal:",int(neo.prenatal.sum()),"postnatal:",int((~neo.prenatal).sum()))

agg=neo.groupby("age").agg({g:"mean" for g in GENES}|{"pcd":"first","donor_id":"nunique"}).sort_values("pcd")
agg["NKCC1_KCC2"]=agg.SLC12A2/agg.SLC12A5
agg["GABRA2_GABRA1"]=agg.GABRA2/agg.GABRA1
out=agg[["pcd","donor_id","ABAT","ALDH5A1","GAD1","SLC12A2","SLC12A5","NKCC1_KCC2","GABRA1","GABRA2","GABRA2_GABRA1","GABRB3","GABRG2"]].round(3)
out=out.rename(columns={"donor_id":"n_donors"})
pd.set_option("display.width",250)
print(out.to_string())
out.to_csv(f"{P}/brainspan_neocortex_by_age.csv")

# crossover: first age where NKCC1/KCC2 < 1
cross=agg[agg.NKCC1_KCC2<1].pcd.min()
print("\nFirst age-bin with NKCC1/KCC2 < 1 (pcd):", cross, "=", agg[agg.pcd==cross].index[0])
pre=neo[neo.prenatal]; post=neo[~neo.prenatal]
from scipy import stats
for g in ["ABAT","SLC12A2","SLC12A5","GABRA1","GABRA2"]:
    u=stats.mannwhitneyu(pre[g],post[g])
    d=(post[g].mean()-pre[g].mean())/np.sqrt((pre[g].var()+post[g].var())/2)
    print(f"{g:8s} pre={pre[g].mean():7.2f} post={post[g].mean():7.2f} FC={post[g].mean()/max(pre[g].mean(),1e-9):6.2f} U-p={u.pvalue:.2e} d={d:+.2f}")
r=neo[["SLC12A2","SLC12A5"]].assign(ratio=lambda x:x.SLC12A2/x.SLC12A5)
print("\nratio prenatal mean %.2f vs postnatal %.2f"%(r.loc[neo.prenatal,"ratio"].mean(), r.loc[~neo.prenatal,"ratio"].mean()))
print("Mann-Whitney ratio p = %.2e"%stats.mannwhitneyu(r.loc[neo.prenatal,"ratio"], r.loc[~neo.prenatal,"ratio"]).pvalue)


# ===== cell 14 (iteration 1, python) =====
# Regional and developmental BrainSpan analysis of ABAT, chloride transporters and GABA-A subunits

import os, pandas as pd, numpy as np, re, json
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
E=pd.concat([cols[["age","pcd","prenatal","structure_acronym","donor_id"]], M.T.set_index(cols.index)],axis=1)
E["ratio"]=E.SLC12A2/E.SLC12A5; E["a2a1"]=E.GABRA2/E.GABRA1

NEO=["DFC","VFC","MFC","OFC","M1C","S1C","IPC","A1C","STC","ITC","V1C","Ocx","PCx","TCx","M1C-S1C","MFC-OFC"]
reg={"neocortex":NEO,"hippocampus":["HIP"],"amygdala":["AMY"],"striatum":["STR"],
     "thalamus":["MD","DTH"],"cerebellum":["CBC","URL","CB"]}
E["region"]=np.nan
for k,v in reg.items(): E.loc[E.structure_acronym.isin(v),"region"]=k
R=E[E.region.notna()].copy()

print("=== Regional NKCC1/KCC2 (median) and ABAT (median RPKM) ===")
tab=R.groupby(["region","prenatal"]).agg(n=("ratio","size"), ratio_med=("ratio","median"),
      ABAT_med=("ABAT","median"), KCC2_med=("SLC12A5","median"), NKCC1_med=("SLC12A2","median"),
      GABRA1_med=("GABRA1","median")).round(3)
print(tab.to_string())
tab.to_csv(f"{P}/brainspan_regional_summary.csv")

print("\n=== ABAT prenatal expression vs other genes (all regions, prenatal only) ===")
pre=R[R.prenatal]
print(pre[["ABAT","ALDH5A1","GAD1","SLC12A5","SLC12A2","GABRA1","GABRA2"]].median().round(2).to_string())

# Is ABAT expressed above a meaningful floor prenatally in every region?
print("\nABAT prenatal median by region:", R[R.prenatal].groupby("region").ABAT.median().round(1).to_dict())
print("fraction of prenatal samples with ABAT>10 RPKM:", float((pre.ABAT>10).mean()).__round__(3))

# correlation of ABAT with age (neocortex)
neo=R[R.region=="neocortex"]
rho,p=stats.spearmanr(neo.pcd, neo.ABAT); print(f"\nNeocortex ABAT vs age: Spearman rho={rho:.3f}, p={p:.2e}, n={len(neo)}")
rho2,p2=stats.spearmanr(neo.pcd, neo.ratio); print(f"Neocortex NKCC1/KCC2 vs age: rho={rho2:.3f}, p={p2:.2e}")
rho3,p3=stats.spearmanr(neo.pcd, neo.a2a1); print(f"Neocortex GABRA2/GABRA1 vs age: rho={rho3:.3f}, p={p3:.2e}")

# ---------------- FIGURE ----------------
fig,ax=plt.subplots(1,3,figsize=(16.5,4.8))
birth=280.0
def xf(d): return np.log10(d)
for a in ax:
    a.axvline(xf(birth), color="0.35", ls="--", lw=1.2)
    a.set_xlabel("age (log10 post-conceptional days)")
g=neo.groupby("age").agg(pcd=("pcd","first"),ABAT=("ABAT","median"),KCC2=("SLC12A5","median"),
                         NKCC1=("SLC12A2","median"),ratio=("ratio","median"),a2a1=("a2a1","median"),
                         GABRA1=("GABRA1","median")).sort_values("pcd")
ax[0].scatter(xf(neo.pcd), neo.ABAT, s=14, c=np.where(neo.prenatal,"#c44","#2a6ebb"), alpha=.6)
ax[0].plot(xf(g.pcd), g.ABAT, color="k", lw=1.6)
ax[0].set_ylabel("ABAT (RPKM)"); ax[0].set_title("ABAT is expressed throughout prenatal neocortex")
ax[0].text(xf(birth)*1.002, ax[0].get_ylim()[1]*0.95, "birth", fontsize=9)

ax[1].plot(xf(g.pcd), g.NKCC1, "o-", color="#c44", label="SLC12A2 (NKCC1)")
ax[1].plot(xf(g.pcd), g.KCC2, "o-", color="#2a6ebb", label="SLC12A5 (KCC2)")
ax[1].set_yscale("log"); ax[1].set_ylabel("RPKM (log)"); ax[1].legend(fontsize=9)
ax[1].set_title("KCC2 rises 9.4-fold after birth, NKCC1 3.0-fold")

ax[2].plot(xf(g.pcd), g.ratio, "o-", color="#7a4", label="NKCC1/KCC2 mRNA")
ax[2].plot(xf(g.pcd), g.a2a1, "s-", color="#a35", label="GABRA2/GABRA1 mRNA")
ax[2].axhline(1.0, color="0.6", lw=0.8)
ax[2].set_yscale("log"); ax[2].set_ylabel("ratio (log)"); ax[2].legend(fontsize=9)
ax[2].set_title("Immature chloride and receptor indices fall with age")
fig.suptitle("BrainSpan human neocortex (n=362 samples, 42 donors): the developmental window the depolarizing-GABA hypothesis requires", fontsize=11)
plt.tight_layout()
plt.show()


# ===== cell 15 (iteration 1, python) =====
# Regional BrainSpan analysis and developmental figure for ABAT, NKCC1/KCC2, GABA-A subunit switch

import os, pandas as pd, numpy as np, re, json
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
E=pd.concat([cols[["age","pcd","prenatal","structure_acronym","donor_id"]], M.T.set_index(cols.index)],axis=1)
E["ratio"]=E.SLC12A2/E.SLC12A5; E["a2a1"]=E.GABRA2/E.GABRA1

NEO=["DFC","VFC","MFC","OFC","M1C","S1C","IPC","A1C","STC","ITC","V1C","Ocx","PCx","TCx","M1C-S1C","MFC-OFC"]
reg={"neocortex":NEO,"hippocampus":["HIP"],"amygdala":["AMY"],"striatum":["STR"],
     "thalamus":["MD","DTH"],"cerebellum":["CBC","URL","CB"]}
rmap={}
for k,v in reg.items():
    for s in v: rmap[s]=k
E["region"]=E.structure_acronym.map(rmap)
R=E[E.region.notna()].copy()
print("regional samples:", R.groupby("region").size().to_dict())

tab=R.groupby(["region","prenatal"]).agg(n=("ratio","size"), ratio_med=("ratio","median"),
      ABAT_med=("ABAT","median"), KCC2_med=("SLC12A5","median"), NKCC1_med=("SLC12A2","median"),
      GABRA1_med=("GABRA1","median"), GABRA2_med=("GABRA2","median")).round(3)
print("\n=== Regional summary (prenatal=False means postnatal) ===")
print(tab.to_string()); tab.to_csv(f"{P}/brainspan_regional_summary.csv")

pre=R[R.prenatal]
print("\nPrenatal medians (all regions):")
print(pre[["ABAT","ALDH5A1","GAD1","SLC12A5","SLC12A2","GABRA1","GABRA2"]].median().round(2).to_string())
print("\nABAT prenatal median by region:", pre.groupby("region").ABAT.median().round(1).to_dict())
print("fraction prenatal samples ABAT>10 RPKM:", round(float((pre.ABAT>10).mean()),3))

neo=R[R.region=="neocortex"]
for lab,col in [("ABAT","ABAT"),("NKCC1/KCC2","ratio"),("GABRA2/GABRA1","a2a1"),("KCC2","SLC12A5")]:
    rho,p=stats.spearmanr(neo.pcd, neo[col]); print(f"Neocortex {lab} vs age: rho={rho:+.3f} p={p:.2e} n={len(neo)}")

g=neo.groupby("age").agg(pcd=("pcd","first"),ABAT=("ABAT","median"),KCC2=("SLC12A5","median"),
                         NKCC1=("SLC12A2","median"),ratio=("ratio","median"),a2a1=("a2a1","median")).sort_values("pcd")
g.to_csv(f"{P}/brainspan_neocortex_by_age.csv")

fig,ax=plt.subplots(1,3,figsize=(16.5,4.9))
xf=lambda d: np.log10(d); birth=280.0
for a in ax:
    a.axvline(xf(birth), color="0.35", ls="--", lw=1.2); a.set_xlabel("age (log10 post-conceptional days)")
ax[0].scatter(xf(neo.pcd), neo.ABAT, s=14, c=np.where(neo.prenatal,"#cc4444","#2a6ebb"), alpha=.6)
ax[0].plot(xf(g.pcd), g.ABAT, color="k", lw=1.6)
ax[0].set_ylabel("ABAT (RPKM)"); ax[0].set_title("ABAT expressed throughout prenatal neocortex")
ax[0].annotate("birth", (xf(birth), ax[0].get_ylim()[1]*0.93), fontsize=9, ha="left")
ax[1].plot(xf(g.pcd), g.NKCC1, "o-", color="#cc4444", label="SLC12A2 (NKCC1)")
ax[1].plot(xf(g.pcd), g.KCC2, "o-", color="#2a6ebb", label="SLC12A5 (KCC2)")
ax[1].set_yscale("log"); ax[1].set_ylabel("RPKM (log scale)"); ax[1].legend(fontsize=9)
ax[1].set_title("KCC2 rises 9.4-fold after birth, NKCC1 3.0-fold")
ax[2].plot(xf(g.pcd), g.ratio, "o-", color="#77aa44", label="NKCC1/KCC2 mRNA")
ax[2].plot(xf(g.pcd), g.a2a1, "s-", color="#aa3355", label="GABRA2/GABRA1 mRNA")
ax[2].axhline(1.0, color="0.6", lw=0.8); ax[2].set_yscale("log")
ax[2].set_ylabel("ratio (log scale)"); ax[2].legend(fontsize=9)
ax[2].set_title("Immature chloride and receptor indices fall with age")
fig.suptitle("BrainSpan human neocortex (362 samples, 42 donors): the developmental window required by the depolarizing-GABA hypothesis", fontsize=11)
plt.tight_layout(); plt.show()


