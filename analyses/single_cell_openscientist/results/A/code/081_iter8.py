# iter8: Depth-matched test of the CF deficit in ionocyte CFTR concentration

import pandas as pd, numpy as np, matplotlib.pyplot as plt
from scipy import stats
P="/agent/jobs/ee66acd2-caef-43bf-91c6-fcf8ac164fd6/provenance/"
D=pd.read_csv(P+"per_donor_ionocyte_cftr_share_4datasets.csv")
s=np.clip(D.pct_cftr_iono_cap4k/100, 1e-4, 1-1e-4); i=D.pct_iono/100
D['or_cftr_cap4k']=(s/(1-s))/(i/(1-i))
D.to_csv(P+"per_donor_ionocyte_cftr_share_4datasets.csv", index=False)
print(D[['dataset','donor','grp','median_depth','pct_iono','pct_cftr_iono','pct_cftr_iono_cap4k','or_cftr','or_cftr_cap4k']].round(2).to_string(index=False))
cf=D[D.grp=='CF'].or_cftr_cap4k.values; nc=D[D.grp=='non-CF'].or_cftr_cap4k.values
u,p=stats.mannwhitneyu(cf,nc,alternative='less')
print(f"\nDepth-capped at 4,000 UMIs: CF n={len(cf)} median {np.median(cf):.1f} (range {cf.min():.1f}-{cf.max():.1f}) vs non-CF n={len(nc)} median {np.median(nc):.1f} (range {nc.min():.1f}-{nc.max():.1f}); U={u:.0f} p={p:.4f}")
# how much of the raw gap does depth explain?
print("raw CF median OR %.1f -> capped %.1f (x%.2f); non-CF raw %.1f -> capped %.1f (x%.2f)"%(
    np.median(D[D.grp=='CF'].or_cftr), np.median(cf), np.median(cf)/np.median(D[D.grp=='CF'].or_cftr),
    np.median(D[D.grp=='non-CF'].or_cftr), np.median(nc), np.median(nc)/np.median(D[D.grp=='non-CF'].or_cftr)))
# depth vs OR across all non-CF donors: is OR depth-driven?
r,pr=stats.spearmanr(D[D.grp=='non-CF'].median_depth, D[D.grp=='non-CF'].or_cftr)
r2,pr2=stats.spearmanr(D[D.grp=='non-CF'].median_depth, D[D.grp=='non-CF'].or_cftr_cap4k)
print(f"\nnon-CF donors, Spearman depth vs raw OR: rho={r:.3f} p={pr:.3f}; vs capped OR: rho={r2:.3f} p={pr2:.3f}")

fig,ax=plt.subplots(figsize=(6.4,4.4))
col={'non-CF':'#2b6cb0','CF':'#c53030'}
rng=np.random.default_rng(5)
for j,(g,lbl) in enumerate([('non-CF','non-CF'),('CF','CF')]):
    for k,(colname,alpha,lab) in enumerate([('or_cftr',.35,'as sequenced'),('or_cftr_cap4k',1.0,'capped at 4,000 UMIs')]):
        sub=D[D.grp==g]
        x=j*2+k+rng.uniform(-.12,.12,len(sub))
        ax.scatter(x, sub[colname], color=col[g], alpha=alpha, s=55, edgecolor='k', linewidth=.3)
        ax.hlines(sub[colname].median(), j*2+k-.22, j*2+k+.22, color=col[g], lw=2.5, alpha=max(alpha,.6))
ax.set_yscale('log'); ax.set_xticks([0,1,2,3])
ax.set_xticklabels(['non-CF\nas sequenced','non-CF\ncap 4k','CF\nas sequenced','CF\ncap 4k'], fontsize=8)
ax.set_ylabel('CFTR odds ratio, ionocytes vs other epithelial cells')
ax.set_title('Depth capping shrinks the CF deficit but does not remove it\n(16 non-CF and 3 CF donors, one-sided p=%.3f after capping)'%p)
plt.tight_layout(); plt.show()
