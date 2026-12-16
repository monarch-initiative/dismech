# iter8: Per-donor pseudobulk CFTR CP10k by cell class, CF vs non-CF

import pandas as pd, numpy as np, matplotlib.pyplot as plt
from scipy import stats
P="/agent/jobs/ee66acd2-caef-43bf-91c6-fcf8ac164fd6/provenance/"
A=pd.read_parquet(P+"human_4ds_cells.parquet")
def grp(ct, io):
    if io: return 'ionocyte'
    c=str(ct).lower()
    if 'club' in c: return 'club'
    if 'goblet' in c or 'mucus' in c or 'secretory' in c or 'serous' in c: return 'secretory/goblet'
    if 'basal' in c or 'suprabasal' in c: return 'basal'
    if 'ciliat' in c: return 'ciliated'
    return 'other'
A['grp']=[grp(c,i) for c,i in zip(A.cell_type, A.is_iono)]
A['isCF']=A.disease=='cystic fibrosis'
rows=[]
for (tag,don,g),s in A.groupby(['tag','donor_id','grp']):
    if g=='other' or len(s)<20: continue
    rows.append(dict(dataset=tag, donor=don, CF=bool(s.isCF.iloc[0]), grp=g, n=len(s),
                     cftr_cp10k=float(1e4*s.CFTR.sum()/s.raw_sum.sum()), pct_pos=100*(s.CFTR>0).mean(),
                     depth=float(s.raw_sum.median())))
B=pd.DataFrame(rows); B.to_csv(P+"per_donor_celltype_cftr_cp10k.csv", index=False)
piv=B.pivot_table(index='grp', columns='CF', values='cftr_cp10k', aggfunc='median')
piv.columns=['non-CF','CF']; piv['ratio_CF_over_nonCF']=piv['CF']/piv['non-CF']
nd=B.pivot_table(index='grp', columns='CF', values='donor', aggfunc='count'); nd.columns=['n_nonCF','n_CF']
print("Median per-donor CFTR CP10k by cell class:\n", piv.join(nd).round(3).to_string())
print()
for g in ['ionocyte','club','secretory/goblet','basal','ciliated']:
    s=B[B.grp==g]
    a=s[s.CF].cftr_cp10k.values; b=s[~s.CF].cftr_cp10k.values
    if len(a)>=2 and len(b)>=3:
        u,p=stats.mannwhitneyu(a,b,alternative='two-sided')
        print(f"{g:17s} CF n={len(a)} med={np.median(a):.3f} | non-CF n={len(b)} med={np.median(b):.3f} | ratio {np.median(a)/np.median(b):.2f} | p={p:.3f}")

fig,ax=plt.subplots(figsize=(7,4.3))
order=['ionocyte','club','secretory/goblet','basal','ciliated']
rng=np.random.default_rng(11)
for i,g in enumerate(order):
    for off,cf,c in [(-0.17,False,'#2b6cb0'),(0.17,True,'#c53030')]:
        s=B[(B.grp==g)&(B.CF==cf)]
        if not len(s): continue
        ax.scatter(i+off+rng.uniform(-.06,.06,len(s)), s.cftr_cp10k, color=c, s=48, edgecolor='k', lw=.3)
        ax.hlines(s.cftr_cp10k.median(), i+off-.13, i+off+.13, color=c, lw=2.4)
ax.set_yscale('log'); ax.set_xticks(range(len(order))); ax.set_xticklabels(order, fontsize=9)
ax.set_ylabel('CFTR CP10k, per-donor pseudobulk (log)')
ax.set_title('CFTR per cell class: CF donors (red, n=3) vs non-CF (blue, n=16)\nionocyte CFTR falls in CF while secretory CFTR rises')
plt.tight_layout(); plt.show()
