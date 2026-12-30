# iter8: Per-donor ionocyte share of cells vs CFTR UMIs, and CF vs non-CF CFTR odds ratio

import pandas as pd, numpy as np, matplotlib.pyplot as plt
from scipy import stats
P="/agent/jobs/ee66acd2-caef-43bf-91c6-fcf8ac164fd6/provenance/"
D=pd.read_csv(P+"per_donor_ionocyte_cftr_share_4datasets.csv")
# per-donor odds ratio: CFTR UMIs in ionocytes vs rest, relative to cells in ionocytes vs rest
D['or_cftr']=((D.cftr_iono+0.5)/(D.cftr_total-D.cftr_iono+0.5))/((D.n_iono+0.5)/(D.n_epi-D.n_iono+0.5))
D['grp']=np.where(D.disease=='cystic fibrosis','CF','non-CF')
print(D.groupby('grp').or_cftr.describe()[['count','min','50%','max']].to_string())
cf=D[D.grp=='CF'].or_cftr.values; nc=D[D.grp=='non-CF'].or_cftr.values
u,p=stats.mannwhitneyu(cf,nc,alternative='less')
print(f"\nMann-Whitney one-sided (CF < non-CF): U={u:.0f} p={p:.4f}; CF median {np.median(cf):.1f} vs non-CF median {np.median(nc):.1f}")
print("rank-biserial:", round(1-2*u/(len(cf)*len(nc)),3))
# same within the 10x 3' v2/v3 only (exclude 5' v1 dataset)
sub=D[D.dataset!='edc8d3fe']
cf2=sub[sub.grp=='CF'].or_cftr.values; nc2=sub[sub.grp=='non-CF'].or_cftr.values
u2,p2=stats.mannwhitneyu(cf2,nc2,alternative='less')
print(f"3' chemistry only: CF n={len(cf2)} median {np.median(cf2):.1f} vs non-CF n={len(nc2)} median {np.median(nc2):.1f}, U={u2:.0f} p={p2:.4f}")
D.to_csv(P+"per_donor_ionocyte_cftr_share_4datasets.csv", index=False)

fig,ax=plt.subplots(1,2, figsize=(12,4.6))
mk={'edc8d3fe':'o','e3cc5b85':'s','8fcf0ccc':'^','1ab4ebbc':'D'}
col={'non-CF':'#2b6cb0','CF':'#c53030'}
for r in D.itertuples():
    ax[0].scatter(r.pct_iono, r.pct_cftr_iono, marker=mk[r.dataset], s=70, color=col[r.grp],
                  edgecolor='k', linewidth=.4, alpha=.9)
x=np.linspace(0.15,13,200)
ax[0].plot(x,x,'--',color='grey',lw=1); ax[0].text(8,9,'y = x (no enrichment)',color='grey',fontsize=8,rotation=14)
ax[0].set_xscale('log'); ax[0].set_xlabel('ionocytes, % of airway epithelial cells (log)')
ax[0].set_ylabel('ionocyte share of CFTR UMIs (%)'); ax[0].set_ylim(-3,103)
ax[0].set_title('18 donors, 4 Census datasets')
from matplotlib.lines import Line2D
h=[Line2D([],[],marker=mk[k],ls='',color='grey',label=l) for k,l in
   [('edc8d3fe','Deprez nasal/trachea'),('e3cc5b85','nasal epithelium'),('8fcf0ccc','respiratory airway'),('1ab4ebbc','CF carina of trachea')]]
h+=[Line2D([],[],marker='o',ls='',color=col['CF'],label='CF donor'),Line2D([],[],marker='o',ls='',color=col['non-CF'],label='non-CF donor')]
ax[0].legend(handles=h, fontsize=7, loc='lower right', frameon=False)

for i,(g,c) in enumerate([('non-CF',col['non-CF']),('CF',col['CF'])]):
    s=D[D.grp==g]
    rng=np.random.default_rng(3)
    ax[1].scatter(i+rng.uniform(-.12,.12,len(s)), s.or_cftr, color=c, s=60, edgecolor='k', linewidth=.4)
    ax[1].hlines(s.or_cftr.median(), i-.22, i+.22, color=c, lw=2.5)
    ax[1].text(i, 1.1, f"n={len(s)}", ha='center', fontsize=9, color=c)
ax[1].set_yscale('log'); ax[1].set_xticks([0,1]); ax[1].set_xticklabels(['non-CF','CF'])
ax[1].set_ylabel('CFTR odds ratio, ionocyte vs other epithelial cells')
ax[1].set_title(f'Per-donor CFTR concentration in ionocytes\nMann-Whitney one-sided p={p:.3f}')
plt.tight_layout(); plt.show()
