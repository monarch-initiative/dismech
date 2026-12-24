# iter7: Mouse airway gene x cell type dot plot and inspection of Cftr-positive cells

import pandas as pd, numpy as np, matplotlib.pyplot as plt
P="/agent/jobs/ee66acd2-caef-43bf-91c6-fcf8ac164fd6/provenance/"
df=pd.read_parquet(P+"mouse_panel_cells.parquet")
ss=df[df.ds=='98e5ea9f']
print("Smart-seq2 Cftr-positive cells:")
print(ss.loc[ss.Cftr>0,['cell_type','tissue','raw_sum','Cftr','Foxi1','Ascl3','Atp6v1b1','Atp6v1c2','Scgb1a1','Foxj1','Krt5','Atp12a','Scnn1b','Kcnn4','Ano1','Slc12a2']].to_string(index=False))
print("\nAscl3+ cells (Smart-seq2):")
print(ss.loc[ss.Ascl3>0,['cell_type','tissue','raw_sum','Cftr','Foxi1','Ascl3','Atp6v1c2']].to_string(index=False))

genes=['Cftr','Foxi1','Ascl3','Atp6v1b1','Atp6v1c2','Scnn1a','Scnn1b','Scnn1g','Atp12a','Slc12a2','Kcnq1','Kcnn4','Ano1','Slc26a4','Slc26a9','Atp1a1','Car2','Scgb1a1','Foxj1','Krt5']
rows=[]
for (ds,ct),s in df.groupby(['ds','cell_type']):
    if len(s)<15: continue
    for g in genes:
        rows.append(dict(dataset=ds, assay=s.assay.iloc[0], cell_type=ct, n=len(s), gene=g,
                         pct_pos=100*(s[g]>0).mean(), cp10k=float(1e4*s[g].sum()/s.raw_sum.sum())))
R=pd.DataFrame(rows); R.to_csv(P+"mouse_celltype_gene.csv", index=False)
piv=R[R.dataset=='48b37086'].pivot(index='cell_type',columns='gene',values='pct_pos')[genes].round(1)
print("\n10x trachea/lung (48b37086), pct cells positive:\n", piv.to_string())
piv2=R[R.dataset=='98e5ea9f'].pivot(index='cell_type',columns='gene',values='pct_pos')[genes].round(1)
print("\nSmart-seq2 (98e5ea9f), pct cells positive:\n", piv2.to_string())

fig,axes=plt.subplots(1,2, figsize=(13,3.6), sharex=True)
for ax,(dsname,pv,title) in zip(axes,[('48b37086',piv,"10x 3' v2, trachea+lung, n=593"),('98e5ea9f',piv2,"Smart-seq2, trachea+lung, n=603")]):
    sub=R[R.dataset==dsname]
    ys={ct:i for i,ct in enumerate(pv.index)}
    xs={g:i for i,g in enumerate(genes)}
    ax.scatter([xs[r.gene] for r in sub.itertuples()], [ys[r.cell_type] for r in sub.itertuples()],
               s=[max(r.pct_pos*3,4) for r in sub.itertuples()],
               c=[np.log10(r.cp10k+1) for r in sub.itertuples()], cmap='viridis')
    ax.set_yticks(range(len(ys))); ax.set_yticklabels([c[:34] for c in pv.index], fontsize=8)
    ax.set_xticks(range(len(genes))); ax.set_xticklabels(genes, rotation=90, fontsize=8)
    ax.set_title("Mouse airway, Census: "+title, fontsize=9)
    ax.grid(alpha=.2)
plt.suptitle("No ionocytes are annotated in mouse Census; dot size = % cells positive, colour = log10(CP10k+1)", fontsize=9)
plt.tight_layout(); plt.show()
