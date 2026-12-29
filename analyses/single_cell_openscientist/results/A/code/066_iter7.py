# iter7: Inspect Census summary to find mouse tissues and airway cell types

import pandas as pd
P="/agent/jobs/ee66acd2-caef-43bf-91c6-fcf8ac164fd6/provenance/"
sc=pd.read_parquet(P+"census_summary_cell_counts.parquet")
print(sc.shape, list(sc.columns))
print(sc.organism.astype(str).unique())
mm=sc[sc.organism.astype(str).str.contains('musculus')]
print("\nmouse rows", len(mm))
t=mm[mm.category.astype(str)=='tissue_general'].sort_values('unique_cell_count',ascending=False)
print(t[['label','unique_cell_count']].head(15).to_string(index=False))
ct=mm[mm.category.astype(str)=='cell_type'].copy()
ct['label']=ct.label.astype(str)
pat='ionocyte|club|tuft|brush|ciliated|basal cell|goblet|secretory|trache|bronch'
print("\nairway-ish mouse cell types:")
print(ct[ct.label.str.contains(pat,case=False)].sort_values('unique_cell_count',ascending=False)[['label','unique_cell_count']].head(30).to_string(index=False))
