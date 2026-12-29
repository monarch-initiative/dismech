# iter1: Per-donor ionocyte share of airway epithelial cells by disease

import pandas as pd, numpy as np, matplotlib.pyplot as plt, seaborn as sns
r = pd.read_parquet("resp_airway_epi_obs.parquet")
UMI10x = [a for a in r.assay.unique() if str(a).startswith("10x")]
r = r[r.assay.isin(UMI10x)].copy()
ION = {"CL:0017000","CL:0005006"}
r["is_iono"] = r.cell_type_ontology_term_id.isin(ION)

# keep only datasets that actually annotate ionocytes (otherwise share is structurally 0)
ds_with = set(r.loc[r.is_iono,"dataset_id"].unique())
print("10x UMI airway-epi cells:", len(r), "| datasets:", r.dataset_id.nunique(),
      "| datasets annotating ionocytes:", len(ds_with))
rr = r[r.dataset_id.isin(ds_with)].copy()
print("cells in ionocyte-annotating datasets:", len(rr), "donors:", rr.donor_id.nunique())

don = rr.groupby(["dataset_id","donor_id","disease"],observed=True).agg(
        n_epi=("soma_joinid","size"), n_iono=("is_iono","sum")).reset_index()
don["iono_share"] = don.n_iono/don.n_epi
don = don[don.n_epi>=200]
don.to_csv("per_donor_ionocyte_share.csv", index=False)
print("\ndonors with >=200 epi cells:", len(don))
print(don.groupby("disease",observed=True).agg(
      donors=("donor_id","size"), median_share=("iono_share","median"),
      mean_share=("iono_share","mean"), total_epi=("n_epi","sum"), total_iono=("n_iono","sum")
      ).sort_values("donors",ascending=False).head(12).to_string())

grp = don[don.disease.isin(["normal","cystic fibrosis","COVID-19",
        "chronic obstructive pulmonary disease","interstitial lung disease","pulmonary fibrosis"])]
fig,ax=plt.subplots(figsize=(9,4.5))
order = grp.groupby("disease",observed=True).size().sort_values(ascending=False).index.tolist()
sns.boxplot(data=grp,x="disease",y="iono_share",order=order,color="#cfd8e3",fliersize=0,ax=ax)
sns.stripplot(data=grp,x="disease",y="iono_share",order=order,hue="dataset_id",
              size=4,alpha=.8,ax=ax,legend=False)
ax.set_yscale("symlog",linthresh=1e-4)
ax.set_ylabel("ionocyte fraction of airway epithelial cells")
ax.set_xlabel("")
ax.set_title("Per-donor ionocyte share, 10x UMI assays, datasets that annotate ionocytes")
plt.xticks(rotation=20,ha="right"); plt.tight_layout(); plt.show()
