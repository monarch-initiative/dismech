# iter6: Per-donor plots for psoriasis claims PS1-PS4 with lesional controls

import pandas as pd, numpy as np, matplotlib.pyplot as plt
pb = pd.read_parquet('psor_pb.parquet')
panels = [('SEMA4A','keratinocyte','PS1 SEMA4A, keratinocytes','cpm'),
          ('IL36G','keratinocyte','PS2 IL36G, keratinocytes','cpm'),
          ('IL36RN','keratinocyte','PS2 IL36RN, keratinocytes','cpm'),
          ('IL17F','Tcell','PS3 IL17F, T cells','cpm'),
          ('IL23A','DC','PS3 IL23A, dendritic + Langerhans','cpm'),
          ('MKI67','keratinocyte','PS4 MKI67+ fraction of keratinocytes','frac_pos'),
          ('S100A7','keratinocyte','Control S100A7, keratinocytes','cpm'),
          ('KRT16','keratinocyte','Control KRT16, keratinocytes','cpm')]
fig, axes = plt.subplots(2,4, figsize=(16,7))
for ax,(g,c,title,val) in zip(axes.ravel(), panels):
    s = pb[(pb.gene==g)&(pb.compart==c)]
    for i,(dis,col) in enumerate([('normal','#4C78A8'),('psoriasis','#E45756')]):
        y = s[s.disease==dis][val].values
        ax.scatter(np.full(len(y), i)+np.linspace(-0.06,0.06,len(y)), y, s=70, color=col, zorder=3)
        ax.hlines(np.median(y), i-0.2, i+0.2, color=col, lw=2.5)
    ax.set_xticks([0,1]); ax.set_xticklabels(['normal\nn=3','psoriasis\nn=3'])
    ax.set_title(title, fontsize=10)
    ax.set_ylabel('CPM' if val=='cpm' else 'fraction of cells positive', fontsize=9)
    ax.set_xlim(-0.5,1.5); ax.grid(axis='y', alpha=0.3)
fig.suptitle('Psoriasis claims PS1-PS4, per-donor pseudobulk, CELLxGENE Discover dataset b796f27e (not in Census)', fontsize=11)
plt.tight_layout()
plt.show()
