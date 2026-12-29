# Extracted verbatim from executed cells [19] of the OpenScientist run.
# Executor working directory is the job 'provenance/' folder; P = os.getcwd().

# ===== cell 19 (iteration 3, python) =====
# Which cell class does ABAT track in human brain development: astrocyte, GABAergic neuron, or other?

import os, pandas as pd, numpy as np, re, json
import matplotlib.pyplot as plt
from scipy import stats
P="/agent/jobs/6afb1699-70b5-4c09-8341-a01e4327a9d9/provenance"
print(os.popen(f"ls {P} {P}/bs").read())

rows=pd.read_csv(f"{P}/bs/rows_metadata.csv"); cols=pd.read_csv(f"{P}/bs/columns_metadata.csv")
GENES=["ABAT","ALDH5A1","GAD1","GAD2","SLC32A1","SLC6A1","SLC6A11","SLC12A2","SLC12A5",
       "GABRA1","GABRA2","GABRA5","GABRD","GABRB3","GABRG2","GABBR1","GABBR2",
       # astrocyte
       "AQP4","SLC1A2","SLC1A3","GFAP","ALDH1L1","GJA1","GLUL",
       # pan-neuronal / excitatory
       "RBFOX3","SNAP25","SYT1","SLC17A7","GRIN1",
       # interneuron subclasses
       "PVALB","SST","VIP","RELN",
       # oligodendrocyte / myelin (hypomyelination phenotype)
       "MBP","PLP1","MOG","OLIG2",
       # mito salvage comparators
       "TK2","DGUOK","SUCLA2","MPV17","TFAM"]
sub=rows[rows.gene_symbol.isin(GENES)][["row_num","gene_symbol"]].drop_duplicates("gene_symbol").sort_values("row_num")
print("genes resolved:", len(sub), "missing:", sorted(set(GENES)-set(sub.gene_symbol)))
open(f"{P}/_rownums2.txt","w").write("\n".join(str(n) for n in sub.row_num))
print(os.popen(f"awk 'NR==FNR{{w[$1];next}} (FNR in w)' {P}/_rownums2.txt {P}/bs/expression_matrix.csv > {P}/expr_subset2.csv; wc -l {P}/expr_subset2.csv").read())

M=pd.read_csv(f"{P}/expr_subset2.csv", header=None).set_index(0)
M.index=sub.set_index("row_num").loc[M.index,"gene_symbol"].values; M.columns=cols.column_num.values
def age_days(a):
    m=re.match(r"(\d+)\s*(pcw|mos|yrs)", str(a).strip()); v,u=int(m.group(1)),m.group(2)
    return v*7.0 if u=="pcw" else (280.0+v*30.44 if u=="mos" else 280.0+v*365.25)
cols["pcd"]=cols.age.map(age_days); cols["prenatal"]=cols.pcd<280
E=pd.concat([cols[["age","pcd","prenatal","structure_acronym","donor_id"]], M.T.set_index(cols.index)],axis=1)
L=np.log2(E[sub.gene_symbol.tolist()]+1.0)
x=np.log10(E.pcd.values)

def partial_rho(a,b,x):
    ra=stats.linregress(x,a); rb=stats.linregress(x,b)
    return stats.spearmanr(a-(ra.intercept+ra.slope*x), b-(rb.intercept+rb.slope*x))

panels={"astrocyte":["AQP4","SLC1A2","SLC1A3","GFAP","ALDH1L1","GJA1","GLUL"],
        "GABAergic neuron":["GAD1","GAD2","SLC32A1","PVALB","SST","VIP"],
        "excitatory/pan-neuronal":["SLC17A7","RBFOX3","SNAP25","SYT1","GRIN1"],
        "oligodendrocyte/myelin":["MBP","PLP1","MOG","OLIG2"],
        "GABA transporters":["SLC6A1","SLC6A11"],
        "extrasynaptic GABA-A":["GABRA5","GABRD"],
        "mito nucleoside salvage":["TK2","DGUOK","SUCLA2","MPV17","TFAM"]}
res=[]
for panel,gs in panels.items():
    for g in gs:
        if g not in L.columns: continue
        r=partial_rho(L["ABAT"].values, L[g].values, x)
        res.append({"panel":panel,"gene":g,"rho":r.statistic,"p":r.pvalue})
df=pd.DataFrame(res).sort_values("rho",ascending=False)
from statsmodels.stats.multitest import multipletests
df["q"]=multipletests(df.p, method="fdr_bh")[1]
pd.set_option("display.width",200)
print("\n=== Age-adjusted partial Spearman of ABAT with cell-type markers (all 524 BrainSpan samples, log2 RPKM) ===")
print(df.round(4).to_string(index=False))
print("\nPanel means:"); print(df.groupby("panel").rho.agg(["mean","median","size"]).round(3).sort_values("mean",ascending=False).to_string())
df.to_csv(f"{P}/abat_celltype_coexpression.csv", index=False)

fig,ax=plt.subplots(figsize=(9,6.5))
order=df.sort_values("rho")
colors={"astrocyte":"#2a6ebb","GABAergic neuron":"#cc4444","excitatory/pan-neuronal":"#dd8833",
        "oligodendrocyte/myelin":"#77aa44","GABA transporters":"#8855aa","extrasynaptic GABA-A":"#118877",
        "mito nucleoside salvage":"#996633"}
ax.barh(range(len(order)), order.rho, color=[colors[p] for p in order.panel])
ax.set_yticks(range(len(order))); ax.set_yticklabels(order.gene, fontsize=8)
ax.axvline(0,color="k",lw=0.8); ax.set_xlabel("age-adjusted partial Spearman rho with ABAT")
ax.set_title("ABAT co-expression across human brain development (BrainSpan, 524 samples)")
h=[plt.Rectangle((0,0),1,1,color=c) for c in colors.values()]
ax.legend(h, colors.keys(), fontsize=8, loc="lower right")
plt.tight_layout(); plt.show()


