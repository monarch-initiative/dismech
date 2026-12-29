# iter5: Combine the three human datasets into one cell type by gene table and check K+ channel replication

import numpy as np, pandas as pd, matplotlib.pyplot as plt
files={"edc8d3fe (nasal+trachea, Deprez)":"celltype_gene_edc8d3fe.csv",
       "e3cc5b85 (nasal)":"celltype_gene_e3cc5b85.csv",
       "8fcf0ccc (airway)":"celltype_gene_8fcf0ccc.csv"}
alls=[]
for k,f in files.items():
    t=pd.read_csv(f); t["dataset"]=k; alls.append(t)
A=pd.concat(alls); A.to_csv("celltype_gene_human_3datasets.csv",index=False)
# collapse cell types into coarse classes
def coarse(c):
    c=c.lower()
    if "ionocyte" in c: return "ionocyte"
    if "club" in c: return "club"
    if "goblet" in c: return "goblet"
    if "ciliated" in c: return "ciliated"
    if "basal" in c: return "basal"
    if "secretory" in c: return "secretory"
    return None
A["cls"]=A.cell_type.map(coarse)
B=A.dropna(subset=["cls"])
KEY=["CFTR","FOXI1","ASCL3","BSND","CLCNKB","ATP1A1","ATP1B1","SLC12A2","KCNQ1","KCNE3","KCNN4","ANO1",
     "SCNN1A","SCNN1B","SCNN1G","ATP12A","SLC26A4","SLC26A9","CA2","CA12","SLC4A2"]
P=B[B.gene.isin(KEY)].pivot_table(index="gene",columns="cls",values="pct_pos",aggfunc="mean").reindex(KEY)
print("mean pct_pos across the 3 human datasets")
print(P.round(1).to_string())
# K+ channel check per dataset
print()
for k in files:
    s=B[(B.dataset==k)&(B.gene.isin(["KCNQ1","KCNE3","KCNN4","ANO1","SLC12A2","ATP1A1"]))]
    print(k); print(s.pivot_table(index="gene",columns="cls",values="pct_pos",aggfunc="mean").round(1).to_string()); print()
