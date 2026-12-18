# iter9: CF2 confound figure: chemistry, depth, and the inverse baseline relation

import pandas as pd, numpy as np, matplotlib.pyplot as plt
from scipy.stats import spearmanr
w = pd.read_csv('cf2_withinct.csv'); d = pd.read_csv('cf_depth.csv')
w = w[w.nm_med>0].copy(); w['lognm'] = np.log10(w.nm_med)
rho, p = spearmanr(w.lognm, w.log2FC)
print(f'pooled across all cell types and genes: Spearman rho={rho:.2f}, p={p:.2g}, n={len(w)}')
per = w.groupby('cell_type').apply(lambda g: pd.Series(spearmanr(g.lognm, g.log2FC), index=['rho','p']) if len(g)>4 else pd.Series([np.nan]*2, index=['rho','p']))
print(per.round(3).to_string())

fig, axes = plt.subplots(1,3, figsize=(15,4.5))
ax = axes[0]
for dis,col,lab in [('normal','#4C78A8',"normal, 10x 3' v2 (n=9)"),('cystic fibrosis','#E45756',"cystic fibrosis, 10x 3' v3 (n=3)")]:
    y = d[d.disease==dis].med_genes.values
    x = 0 if dis=='normal' else 1
    ax.scatter(np.full(len(y),x)+np.linspace(-0.08,0.08,len(y)), y, s=70, color=col, zorder=3, label=lab)
    ax.hlines(np.median(y), x-0.2, x+0.2, color=col, lw=2.5)
ax.set_xticks([0,1]); ax.set_xticklabels(["normal\n10x 3' v2","CF\n10x 3' v3"]); ax.set_ylabel('median genes detected per cell')
ax.set_title('Disease is perfectly confounded with chemistry', fontsize=10.5); ax.grid(axis='y', alpha=0.3); ax.legend(fontsize=8)
ax = axes[1]
for ct,mk in zip(sorted(w.cell_type.unique()), ['o','s','^','D','v']):
    s = w[w.cell_type==ct]
    ax.scatter(s.lognm, s.log2FC, marker=mk, s=55, label=ct, alpha=0.85)
ax.axhline(0, color='black', lw=1)
ax.set_xlabel('log10 baseline CPM in normal donors'); ax.set_ylabel('log2FC, CF vs normal')
ax.set_title(f'Apparent CF effect scales inversely with baseline\nSpearman rho={rho:.2f}, p={p:.2g}', fontsize=10.5)
ax.legend(fontsize=7); ax.grid(alpha=0.3)
ax = axes[2]
sel = w[w.cell_type=='basal'] if (w.cell_type=='basal').any() else w[w.cell_type==w.cell_type.unique()[0]]
genes = ['SCNN1A','SCNN1B','SCNN1G','CFTR','EPCAM']
sub = w[w.gene.isin(genes)]
piv = sub.pivot_table(index='gene', columns='cell_type', values='log2FC').reindex(genes)
piv.plot(kind='bar', ax=ax, width=0.8)
ax.axhline(0, color='black', lw=1); ax.set_ylabel('log2FC, CF vs normal'); ax.set_xlabel('')
ax.set_title('CFTR rises more than any ENaC subunit\n(biologically backwards for CF)', fontsize=10.5)
ax.legend(fontsize=7); ax.grid(axis='y', alpha=0.3); plt.setp(ax.get_xticklabels(), rotation=0)
fig.suptitle('CF2: why the apparent ENaC increase is a technical artefact (Census dataset 1ab4ebbc)', fontsize=11)
plt.tight_layout(); plt.show()
