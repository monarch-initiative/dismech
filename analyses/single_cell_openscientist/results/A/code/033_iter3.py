# iter3: Per-donor ionocyte share of cells vs share of CFTR UMIs, dataset e3cc5b85

import numpy as np, pandas as pd, matplotlib.pyplot as plt
Xd=np.load("Xd_e3cc5b85.npy"); d=pd.read_parquet("d_e3cc5b85.parquet")
g=pd.read_parquet("panel_var_human.parquet").sort_values("soma_joinid").feature_name.tolist()
d=d.reset_index(drop=True)
d["cftr"]=Xd[:,g.index("CFTR")]
d["iono"]=(d.ct=="ionocyte")
don=d.groupby("donor_id").apply(lambda s: pd.Series({
  "n_epi":len(s),"n_iono":int(s.iono.sum()),
  "cftr_total":float(s.cftr.sum()),"cftr_iono":float(s.loc[s.iono,"cftr"].sum())}),include_groups=False)
don["cell_share"]=100*don.n_iono/don.n_epi
don["cftr_share"]=100*don.cftr_iono/don.cftr_total
don["enrich"]=don.cftr_share/don.cell_share
don.to_csv("per_donor_cftr_share_e3cc5b85.csv")
print(don.round(2).to_string())
fig,ax=plt.subplots(figsize=(5.6,5.2))
ax.scatter(don.cell_share,don.cftr_share,s=70,c="#2d6a9f",zorder=3)
mx=max(don.cell_share.max(),don.cftr_share.max())*1.1
ax.plot([0,mx],[0,mx],ls="--",c="grey",lw=1,label="equal share (no enrichment)")
for k,v in don.iterrows():
    ax.annotate(f"{v.enrich:.0f}x",(v.cell_share,v.cftr_share),xytext=(5,-9),
                textcoords="offset points",fontsize=8,color="#444")
ax.set_xlabel("ionocytes, % of airway epithelial cells")
ax.set_ylabel("ionocytes, % of airway epithelial CFTR UMIs")
ax.set_xlim(0,mx); ax.set_ylim(0,mx)
ax.set_title("Per donor, human nasal epithelium\n(dataset e3cc5b85, 7 normal donors, 10,158 cells)",fontsize=11)
ax.legend(frameon=False,fontsize=9); plt.tight_layout(); plt.show()
