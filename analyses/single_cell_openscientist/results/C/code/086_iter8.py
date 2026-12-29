# iter8: Scorecard figure of all 12 claims with effect sizes and verdicts

import pandas as pd, numpy as np, matplotlib.pyplot as plt
df = pd.read_csv('claim_scores.csv')
cl = df[df.claim_id.str.startswith(('UC','CF','PS','AS'))].copy()
eff = {'UC1':0.68,'UC2':-4.44,'UC3':0.05,'CF1':np.nan,'CF2':0.83,'PS1':-0.72,'PS2':4.18,'PS3':np.nan,'PS4':2.43,'AS1':np.nan,'AS2':np.nan,'AS3':np.nan}
lab = {'UC1':'goblet share (claim: down)','UC2':'HMGCS2 (claim: down)','UC3':'P2RY14 (claim: up)','CF1':'neutrophil share (claim: up)',
       'CF2':'SCNN1A (claim: up)','PS1':'SEMA4A (claim: down)','PS2':'IL36G (claim: up)','PS3':'IL17F / IL23A (claim: up)',
       'PS4':'MKI67+ share (claim: up)','AS1':'SCGB1A1 (claim: down)','AS2':'MUC5AC (claim: up)','AS3':'mast / type 2 (claim: up)'}
col = {'not supported':'#E45756','partially supported':'#F58518','not testable':'#BAB0AC'}
def vcol(v):
    if v.startswith('not testable in Census'): return '#54A24B' if 'partially' not in v else '#F58518'
    return col.get(v,'#4C78A8')
fig, ax = plt.subplots(figsize=(11,5.4))
y = np.arange(len(cl))[::-1]
for yi, (_, r) in zip(y, cl.iterrows()):
    e = eff[r.claim_id]
    c = vcol(r.verdict)
    if np.isnan(e):
        ax.text(0.05, yi, 'no measurable quantity', va='center', fontsize=9, color='#555555', style='italic')
    else:
        ax.barh(yi, e, color=c, height=0.6)
        ax.text(e + (0.15 if e>=0 else -0.15), yi, f'{e:+.2f}', va='center', ha='left' if e>=0 else 'right', fontsize=9)
    ax.text(-6.4, yi, f"{r.claim_id}  {lab[r.claim_id]}", va='center', fontsize=9.5)
ax.axvline(0, color='black', lw=1)
ax.set_yticks([]); ax.set_xlim(-6.5, 6.0); ax.set_xlabel('log2 fold change, disease vs normal (per-donor pseudobulk or share)')
ax.set_title('Scorecard for 12 dismech claims against CELLxGENE Census (PS tests are out of Census)', fontsize=11)
from matplotlib.patches import Patch
ax.legend(handles=[Patch(color='#54A24B',label='supported'),Patch(color='#F58518',label='partially supported'),
                   Patch(color='#E45756',label='not supported'),Patch(color='#BAB0AC',label='not testable')],
          loc='lower right', fontsize=9)
ax.grid(axis='x', alpha=0.3)
plt.tight_layout(); plt.show()
