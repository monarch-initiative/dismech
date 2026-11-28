# Iteration 4. Genome-wide age-adjusted co-expression of ABAT across BrainSpan,
# with an empirical null and rank-based panel enrichment.
import os, re, numpy as np, pandas as pd
from scipy import stats
P = os.getcwd()
M  = pd.read_csv(f"{P}/bs/expression_matrix.csv", header=None, dtype=np.float32)
rn = M.iloc[:,0].values.astype(int); X = M.iloc[:,1:].values.astype(np.float32)
rows = pd.read_csv(f"{P}/bs/rows_metadata.csv"); cols = pd.read_csv(f"{P}/bs/columns_metadata.csv")

def age_days(a):
    m = re.match(r"(\d+)\s*(pcw|mos|yrs)", str(a).strip()); v,u = int(m.group(1)), m.group(2)
    return v*7.0 if u=="pcw" else (280.0+v*30.44 if u=="mos" else 280.0+v*365.25)
x = np.log10(cols.age.map(age_days).values)          # log10 post-conceptional days

L  = np.log2(X+1.0)
xc = x-x.mean(); beta = (L*xc).sum(1)/(xc**2).sum()
R  = L-(L.mean(1)[:,None]+np.outer(beta,xc))          # residualise on age

keep = (X>1).mean(1) >= 0.10                          # expressed >1 RPKM in >=10% of samples
Rk = np.apply_along_axis(stats.rankdata,1,R[keep]).astype(np.float32)
Rk -= Rk.mean(1)[:,None]; Rk /= np.linalg.norm(Rk,axis=1)[:,None]
sym_k = rows.set_index("row_num").loc[rn,"gene_symbol"].values[keep]
a   = Rk[np.where(sym_k=="ABAT")[0][0]]
rho = Rk @ a
n = X.shape[1]
t = rho*np.sqrt((n-3)/np.maximum(1e-12,1-rho**2)); p = 2*stats.t.sf(np.abs(t), n-3)
res = (pd.DataFrame({"gene":sym_k,"rho":rho,"p":p}).drop_duplicates("gene")
         .query("gene != 'ABAT'").sort_values("rho",ascending=False).reset_index(drop=True))
res["rank"] = np.arange(1,len(res)+1)
res.to_csv(f"{P}/abat_genomewide_coexpr.csv", index=False)

PANELS = {
 "GABA shunt / clearance":["ALDH5A1","SLC6A1","SLC6A11","SLC6A13","GAD1","GAD2","SLC32A1","ALDH9A1"],
 "Astrocyte":["AQP4","SLC1A3","SLC1A2","GFAP","ALDH1L1","GJA1","GLUL"],
 "Extrasynaptic GABA-A":["GABRD","GABRA5","GABRB2","GABRG1"],
 "Chloride transport":["SLC12A5","SLC12A2","SLC12A4","CLCN2"],
 "Mito nucleoside salvage":["TK2","DGUOK","MPV17","SUCLA2","TFAM","RRM2B","POLG","TYMP"],
 "Excitatory / pan-neuronal":["SLC17A7","SLC17A6","RBFOX3","SNAP25","SYT1","GRIN1","CAMK2A"]}
rk = res.set_index("gene")["rank"]; rh = res.set_index("gene")["rho"]; N = len(res)
out=[]
for name,gs in PANELS.items():
    g=[q for q in gs if q in rk.index]
    # method="asymptotic" is required: the default "auto" attempts an exact test for small panels
    u,pu = stats.mannwhitneyu(rk[g].values, rk.drop(g).values, alternative="less", method="asymptotic")
    out.append(dict(panel=name,n=len(g),genes=";".join(g),median_rho=round(float(rh[g].median()),3),
                    median_pct=round(float(100*rk[g].median()/N),2),p=float(pu)))
E = pd.DataFrame(out).sort_values("median_pct").reset_index(drop=True)
m = len(E); E["q_BH"] = np.minimum(1,(E.p.values*m/np.arange(1,m+1)))
E.to_csv(f"{P}/abat_panel_rank_enrichment.csv", index=False)
print(E.to_string(index=False))
