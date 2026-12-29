# Extracted verbatim from executed cells [12] of the OpenScientist run.
# Executor working directory is the job 'provenance/' folder; P = os.getcwd().

# ===== cell 12 (iteration 1, python) =====
# Extract target gene rows from the 183MB BrainSpan expression matrix

import os, pandas as pd, numpy as np, re
P="/agent/jobs/6afb1699-70b5-4c09-8341-a01e4327a9d9/provenance"
rows=pd.read_csv(f"{P}/bs/rows_metadata.csv")
GENES=["ABAT","ALDH5A1","GAD1","GAD2","SLC32A1","SLC6A1","SLC6A11",
       "SLC12A2","SLC12A5","SLC12A4","CLCN2",
       "GABRA1","GABRA2","GABRA5","GABRB1","GABRB2","GABRB3","GABRG2","GABRD","GABBR1",
       "TK2","DGUOK","POLG","TFAM","SUCLA2","SUCLG1","MPV17"]
sub=rows[rows.gene_symbol.isin(GENES)][["row_num","gene_symbol"]]
print("found", sub.shape[0], sorted(set(GENES)-set(sub.gene_symbol)))
nums=",".join(str(n) for n in sub.row_num)
open(f"{P}/_rownums.txt","w").write("\n".join(str(n) for n in sub.row_num))
cmd=f"""awk -F, 'NR==FNR{{want[$1]=1;next}} (FNR in want){{print}}' /dev/null {P}/bs/expression_matrix.csv > /dev/null; """
# simpler: use awk with line numbers
awk = f"""awk 'NR==FNR{{w[$1];next}} (FNR in w)' {P}/_rownums.txt {P}/bs/expression_matrix.csv > {P}/expr_subset.csv; wc -l {P}/expr_subset.csv"""
print(os.popen(awk).read())


