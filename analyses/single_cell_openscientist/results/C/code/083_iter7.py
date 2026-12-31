# iter7: OWN2 figure: IL36G and SEMA4A by keratinocyte stratum

import pandas as pd, numpy as np, matplotlib.pyplot as plt
S = pd.read_parquet('psor_strata.parquet')
order = ['basal cell of epidermis','suprabasal keratinocyte','spinous cell of epidermis','granular cell of epidermis']
short = ['basal','suprabasal','spinous','granular']
fig, axes = plt.subplots(1,3, figsize=(14,4.3))
for ax, (gene, val, lab) in zip(axes, [('IL36G','cpm','IL36G, CPM'),('IL36G','frac_pos','IL36G, fraction of cells positive'),('SEMA4A','cpm','SEMA4A, CPM')]):
    s = S[S.gene==gene]
    for i,ct in enumerate(order):
        for j,(dis,col) in enumerate([('normal','#4C78A8'),('psoriasis','#E45756')]):
            y = s[(s.stratum==ct)&(s.disease==dis)][val].values
            x = i + (j-0.5)*0.32
            ax.scatter(np.full(len(y), x)+np.linspace(-0.04,0.04,max(len(y),1))[:len(y)], y, s=60, color=col, zorder=3,
                       label=dis if i==0 else None)
            if len(y): ax.hlines(np.median(y), x-0.11, x+0.11, color=col, lw=2.5)
    ax.set_xticks(range(4)); ax.set_xticklabels(short, fontsize=9)
    ax.set_xlabel('keratinocyte stratum (basal to granular)'); ax.set_title(lab, fontsize=11); ax.grid(axis='y', alpha=0.3)
axes[0].legend(fontsize=9)
fig.suptitle('OWN2: IL36G induction and SEMA4A loss across keratinocyte differentiation strata, per donor (3 psoriasis, 3 normal)', fontsize=11)
plt.tight_layout(); plt.show()
