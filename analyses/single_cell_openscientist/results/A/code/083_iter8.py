# iter8: Where the CF difference sits: ionocyte CFTR unchanged, non-ionocyte CFTR raised

import pandas as pd, numpy as np, matplotlib.pyplot as plt
from scipy import stats
P="/agent/jobs/ee66acd2-caef-43bf-91c6-fcf8ac164fd6/provenance/"
B=pd.read_csv(P+"per_donor_celltype_cftr_cp10k.csv")
print("ionocyte CFTR CP10k per donor by dataset:")
print(B[B.grp=='ionocyte'][['dataset','donor','CF','n','cftr_cp10k','depth']].round(2).sort_values('cftr_cp10k').to_string(index=False))
io=B[B.grp=='ionocyte']
print("\nnon-CF ionocyte CP10k: median %.2f, IQR %.2f-%.2f, range %.2f-%.2f (n=%d)"%(
    io[~io.CF].cftr_cp10k.median(), io[~io.CF].cftr_cp10k.quantile(.25), io[~io.CF].cftr_cp10k.quantile(.75),
    io[~io.CF].cftr_cp10k.min(), io[~io.CF].cftr_cp10k.max(), (~io.CF).sum()))
print("CF ionocyte CP10k: %s"%io[io.CF].cftr_cp10k.round(2).tolist())
# ratio of non-ionocyte to ionocyte CFTR CP10k per donor: the key quantity
piv=B.pivot_table(index=['dataset','donor','CF'], columns='grp', values='cftr_cp10k')
piv['nonio']=piv[[c for c in ['club','secretory/goblet','basal','ciliated'] if c in piv]].mean(axis=1)
piv=piv.reset_index()
sub=piv.dropna(subset=['ionocyte','nonio'])
sub['ratio_nonio_io']=sub.nonio/sub.ionocyte
print("\nnon-ionocyte / ionocyte CFTR CP10k per donor:")
print(sub[['dataset','donor','CF','ionocyte','nonio','ratio_nonio_io']].round(3).to_string(index=False))

fig,ax=plt.subplots(figsize=(7.2,4.4))
order=['ionocyte','club','secretory/goblet','basal','ciliated']
rng=np.random.default_rng(11)
for i,g in enumerate(order):
    for off,cf,c in [(-0.17,False,'#2b6cb0'),(0.17,True,'#c53030')]:
        s=B[(B.grp==g)&(B.CF==cf)]
        if not len(s): continue
        ax.scatter(i+off+rng.uniform(-.06,.06,len(s)), s.cftr_cp10k, color=c, s=48, edgecolor='k', lw=.3)
        ax.hlines(s.cftr_cp10k.median(), i+off-.13, i+off+.13, color=c, lw=2.4)
        ax.text(i+off, s.cftr_cp10k.max()*1.5, f"n={len(s)}", ha='center', fontsize=7, color=c)
ax.set_yscale('log'); ax.set_xticks(range(len(order))); ax.set_xticklabels(order, fontsize=9)
ax.set_ylabel('CFTR CP10k, per-donor pseudobulk (log)')
ax.set_title('CFTR per cell class, 3 CF donors (red) vs 16 non-CF (blue)\nionocyte CFTR is unchanged; club, secretory and basal CFTR are 7-18x higher in CF')
plt.tight_layout(); plt.show()
