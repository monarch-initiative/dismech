# iter8: UC1 final: goblet share unpaired and paired within subject

import pandas as pd, numpy as np, matplotlib.pyplot as plt
from scipy.stats import mannwhitneyu, wilcoxon
g = pd.read_parquet('uc1_goblet.parquet')
g['subject'] = g.donor_id.str[0]
g['state'] = np.where(g.donor_id.str.contains('inflamed') & ~g.donor_id.str.contains('non_inflamed'),'UC inflamed',
              np.where(g.donor_id.str.contains('non_inflamed'),'UC non-inflamed','healthy'))
print(g.sort_values(['state','donor_id'])[['donor_id','state','epi','gob','share']].to_string())
uc = g[g.state=='UC inflamed'].share.values
nor = g[g.state!='UC inflamed'].share.values
u,p = mannwhitneyu(uc,nor,alternative='two-sided')
print(f"\nUC1 unpaired: UC inflamed n={len(uc)} median={np.median(uc):.3f}; normal-labelled n={len(nor)} median={np.median(nor):.3f}; FC={np.median(uc)/np.median(nor):.2f}; p={p:.3f}")
pair = g[g.subject.isin(['A','B','C'])].pivot(index='subject', columns='state', values='share')[['healthy','UC non-inflamed','UC inflamed']]
print('\npaired within subject:'); print(pair.round(3).to_string())
print('inflamed < paired healthy in', int((pair['UC inflamed']<pair['healthy']).sum()), 'of 3 subjects')
w = wilcoxon(pair['UC inflamed'], pair['healthy'])
print('Wilcoxon signed-rank inflamed vs healthy p=%.3f' % w.pvalue)
fig, axes = plt.subplots(1,2, figsize=(11,4.3))
ax=axes[0]
for i,(st,col) in enumerate([('healthy','#4C78A8'),('UC non-inflamed','#72B7B2'),('UC inflamed','#E45756')]):
    y=g[g.state==st].share.values
    ax.scatter(np.full(len(y),i)+np.linspace(-0.07,0.07,len(y)), y, s=70, color=col, zorder=3)
    ax.hlines(np.median(y), i-0.2, i+0.2, color=col, lw=2.5)
ax.set_xticks(range(3)); ax.set_xticklabels(['healthy\n(n=6)','UC non-inflamed\n(n=3)','UC inflamed\n(n=3)'])
ax.set_ylabel('goblet share of colonic epithelium'); ax.set_title('UC1, all donor-samples', fontsize=11); ax.grid(axis='y',alpha=0.3)
ax=axes[1]
for s in pair.index: ax.plot(range(3), pair.loc[s].values, '-o', lw=2, ms=8, label=f'subject {s}')
ax.set_xticks(range(3)); ax.set_xticklabels(['healthy','UC non-inflamed','UC inflamed'])
ax.set_ylabel('goblet share of colonic epithelium'); ax.set_title('UC1, paired within subject', fontsize=11); ax.legend(fontsize=9); ax.grid(alpha=0.3)
fig.suptitle('UC1: goblet cell share of colonic epithelium, Census dataset with UC and normal arms', fontsize=11)
plt.tight_layout(); plt.show()
