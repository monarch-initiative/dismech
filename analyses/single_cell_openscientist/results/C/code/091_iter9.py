# iter9: UC2 per-donor figure for the four claim genes

import pandas as pd, numpy as np, matplotlib.pyplot as plt
u = pd.read_parquet('uc2_pb.parquet')
u['arm2'] = np.where(u.disease=='ulcerative colitis','UC inflamed','normal-labelled')
genes = ['HMGCS2_cpm','ACADS_cpm','SLC16A1_cpm','CPT1A_cpm']
titles = ['HMGCS2 (claim: down)','ACADS (claim: down)','SLC16A1 (claim: down)','CPT1A (claim: down)']
fig, axes = plt.subplots(1,4, figsize=(15,4.1))
for ax,g,t in zip(axes, genes, titles):
    for i,(arm,col) in enumerate([('normal-labelled','#4C78A8'),('UC inflamed','#E45756')]):
        y = u[u.arm2==arm][g].values
        ax.scatter(np.full(len(y),i)+np.linspace(-0.07,0.07,len(y)), y, s=70, color=col, zorder=3)
        ax.hlines(np.median(y), i-0.2, i+0.2, color=col, lw=2.5)
    ax.set_xticks([0,1]); ax.set_xticklabels(['normal\n(n=6)','UC inflamed\n(n=3)'])
    ax.set_ylabel('CPM in colonocytes'); ax.set_title(t, fontsize=10.5); ax.grid(axis='y', alpha=0.3)
fig.suptitle('UC2: colonocyte butyrate oxidation and ketogenesis genes, per donor-sample (Census dataset 19053a82)', fontsize=11)
plt.tight_layout(); plt.show()
