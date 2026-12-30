# iter6: Figure: donor-level ionocyte share CF vs normal in HLCA lung

import pandas as pd, numpy as np, matplotlib.pyplot as plt
from scipy import stats
P="/agent/jobs/ee66acd2-caef-43bf-91c6-fcf8ac164fd6/provenance/"
g=pd.read_csv(P+"hlca_lung_donor_iono_cf_vs_normal.csv")
fig,ax=plt.subplots(figsize=(6.2,4.2))
rng=np.random.default_rng(1)
xpos={("10x 3' v2",'normal'):0,("10x 3' v2",'cystic fibrosis'):1,('Drop-seq','normal'):2.6,('Drop-seq','cystic fibrosis'):3.6}
cols={'normal':'#4a5568','cystic fibrosis':'#c53030'}
for (a,dis),sub in g.groupby(['assay','disease']):
    x=xpos[(a,dis)]
    ax.scatter(x+rng.uniform(-.13,.13,len(sub)), sub.pct_iono, color=cols[dis], s=28, alpha=.85)
    ax.hlines(sub.pct_iono.median(), x-.25, x+.25, color=cols[dis], lw=2.5)
    ax.text(x, -0.35, f"n={len(sub)}", ha='center', fontsize=8, color=cols[dis])
ax.set_xticks([0,1,2.6,3.6]); ax.set_xticklabels(['normal','CF','normal','CF'])
ax.text(0.5, 3.4, "10x 3' v2\np=0.45", ha='center', fontsize=9)
ax.text(3.1, 3.4, "Drop-seq\np=0.042", ha='center', fontsize=9)
ax.set_ylabel('ionocytes, % of airway epithelial cells'); ax.set_ylim(-0.6,3.9)
ax.set_title('HLCA lung donors: ionocyte share, CF vs normal\n(donors with >=200 airway epithelial cells)')
plt.tight_layout(); plt.show()

# donor-level CFTR share figure for the CF trachea dataset vs normal datasets computed earlier
prev=pd.read_csv(P+"ionocyte_cftr_share_by_dataset.csv")
print(prev.to_string(index=False))
