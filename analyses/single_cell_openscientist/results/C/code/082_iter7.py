# iter7: OWN1: within-subject gradient of colonocyte metabolic genes across healthy, non-inflamed and inflamed UC mucosa

import pandas as pd, numpy as np, matplotlib.pyplot as plt
from scipy.stats import friedmanchisquare, wilcoxon
u = pd.read_parquet('uc2_pb.parquet')
u['subject'] = u.donor.str[0]
u['state'] = u.donor.str.split('_',n=1).str[1].replace({'healthy':'healthy','non_inflamed':'UC non-inflamed','inflamed':'UC inflamed'})
order = ['healthy','UC non-inflamed','UC inflamed']
genes = ['HMGCS2_cpm','ACADS_cpm','SLC16A1_cpm','OXCT1_cpm','SLC16A3_cpm','CPT1A_cpm']
res=[]
for g in genes:
    w = u.pivot(index='subject', columns='state', values=g)[order]
    st,p = friedmanchisquare(*[w[c].values for c in order])
    # monotone decreasing count
    mono_dec = int(((w['healthy']>w['UC non-inflamed']) & (w['UC non-inflamed']>w['UC inflamed'])).sum())
    infl_lowest = int((w['UC inflamed'] < w[['healthy','UC non-inflamed']].min(axis=1)).sum())
    res.append(dict(gene=g.replace('_cpm',''), healthy=round(w['healthy'].median(),1), noninfl=round(w['UC non-inflamed'].median(),1),
                    infl=round(w['UC inflamed'].median(),1),
                    log2FC_infl_vs_noninfl=round(np.log2((w['UC inflamed'].median()+.1)/(w['UC non-inflamed'].median()+.1)),2),
                    log2FC_noninfl_vs_healthy=round(np.log2((w['UC non-inflamed'].median()+.1)/(w['healthy'].median()+.1)),2),
                    friedman_p=round(p,4), subj_monotone_dec=mono_dec, subj_infl_lowest=infl_lowest))
R=pd.DataFrame(res); R.to_csv('own1_uc_gradient.csv',index=False); print(R.to_string())

fig, axes = plt.subplots(1,3, figsize=(13,4.2))
for ax,g,t in zip(axes, ['HMGCS2_cpm','ACADS_cpm','SLC16A3_cpm'], ['HMGCS2 (ketogenesis)','ACADS (beta-oxidation)','SLC16A3 (lactate export)']):
    w = u.pivot(index='subject', columns='state', values=g)[order]
    for s in w.index:
        ax.plot(range(3), w.loc[s].values, '-o', label=f'subject {s}', lw=2, ms=7)
    ax.set_xticks(range(3)); ax.set_xticklabels(['healthy\ncontrol','UC\nnon-inflamed','UC\ninflamed'], fontsize=9)
    ax.set_ylabel('CPM in colonocytes'); ax.set_title(t, fontsize=11); ax.grid(alpha=0.3)
axes[0].legend(fontsize=8)
fig.suptitle('OWN1: colonocyte energy metabolism across the UC inflammation gradient, paired within subject (n=3)', fontsize=11)
plt.tight_layout(); plt.show()
