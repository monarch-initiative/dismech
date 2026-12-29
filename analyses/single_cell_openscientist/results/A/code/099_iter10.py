# iter10: Final Q2 numbers: panel CP10k and percent positive by human cell type, and mouse coverage

import pandas as pd
P="/agent/jobs/ee66acd2-caef-43bf-91c6-fcf8ac164fd6/provenance/"
C=pd.read_csv(P+"dotplot_cp10k_human.csv").set_index("gene")
Pp=pd.read_csv(P+"dotplot_pctpos_human.csv").set_index("gene")
cols=["ionocyte","club","secretory","goblet","basal","ciliated"]
order=["FOXI1","ASCL3","CFTR","SLC26A4","CLCNKB","BSND","ATP12A","SLC26A9","ANO1",
       "SCNN1A","SCNN1B","SCNN1G","SLC12A2","KCNQ1","KCNN4","ATP1A1","ATP1B1","CA2","SLC4A2"]
order=[g for g in order if g in C.index]
M=pd.concat({"cp10k":C.loc[order,cols].round(3),"pct":Pp.loc[order,cols].round(1)},axis=1)
print(M.to_string())
print("\nmouse:")
mo=pd.read_csv(P+"mouse_celltype_gene.csv"); print(mo.cell_type.value_counts().to_string())
