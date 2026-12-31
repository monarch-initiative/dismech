# iter6: Downsampling test: does library depth drive the ionocyte share of CFTR UMIs?

import pandas as pd, numpy as np, matplotlib.pyplot as plt
P="/agent/jobs/ee66acd2-caef-43bf-91c6-fcf8ac164fd6/provenance/"
z=np.load(P+"cfTrachea_X.npz", allow_pickle=True)
d,g,v,gids=z['d'],z['g'],z['v'],z['gids']
var=pd.read_parquet(P+"panel_var_cf.parquet").sort_values("soma_joinid").reset_index(drop=True)
name={int(r.soma_joinid):r.feature_name for r in var.itertuples()}
genes=[name[int(x)] for x in gids]
epi=pd.read_parquet(P+"airway_epi_obs.parquet")
for c in ['dataset_id','donor_id','cell_type','cell_type_ontology_term_id']: epi[c]=epi[c].astype(str)
e=epi[epi.dataset_id=='1ab4ebbc-18d6-4838-89c2-cdc5b10accfb'].copy().reset_index(drop=True)
rowpos={j:i for i,j in enumerate(e.soma_joinid.values)}; gpos={int(x):i for i,x in enumerate(gids)}
M=np.zeros((len(e),len(gids)),np.float32)
keep=np.array([x in rowpos for x in d])
M[[rowpos[x] for x in d[keep]],[gpos[x] for x in g[keep]]]=v[keep]
cftr=M[:,genes.index('CFTR')].astype(int)
iono=e.cell_type_ontology_term_id.isin({'CL:0017000','CL:0005006'}).values
depth=e.raw_sum.values.astype(float)
print("observed median depth", np.median(depth), "ionocyte share of cells %.2f%%"%(100*iono.mean()),
      "share of CFTR UMIs %.1f%%"%(100*cftr[iono].sum()/cftr.sum()))

rng=np.random.default_rng(0)
targets=[10820,8000,6000,5000,4000,3000,2000,1500,1000,600]
res=[]
for T in targets:
    p=np.minimum(1.0, T/depth)
    sh=[]; det_iono=[]; det_club=[]
    club=(e.cell_type=='club cell').values
    for r in range(100):
        ds=rng.binomial(cftr, p)
        tot=ds.sum()
        sh.append(100*ds[iono].sum()/tot if tot>0 else np.nan)
        det_iono.append(100*(ds[iono]>0).mean()); det_club.append(100*(ds[club]>0).mean())
    res.append(dict(target_depth=T, median_eff_depth=float(np.median(np.minimum(depth,T))),
                    iono_cftr_share=float(np.mean(sh)), lo=float(np.percentile(sh,2.5)), hi=float(np.percentile(sh,97.5)),
                    pct_iono_detect=float(np.mean(det_iono)), pct_club_detect=float(np.mean(det_club)),
                    enrich=float(np.mean(sh))/ (100*iono.mean())))
R=pd.DataFrame(res); R.to_csv(P+"cf_trachea_downsample_cftr_share.csv", index=False)
print(R.round(2).to_string(index=False))

fig,ax=plt.subplots(1,2, figsize=(11,4.2))
ax[0].plot(R.target_depth, R.iono_cftr_share, 'o-', color='#2b6cb0')
ax[0].fill_between(R.target_depth, R.lo, R.hi, alpha=.2, color='#2b6cb0')
ax[0].set_xscale('log'); ax[0].invert_xaxis()
ax[0].axhline(100*iono.mean(), ls='--', color='grey')
ax[0].text(900, 100*iono.mean()+2, 'ionocyte share of cells (4.1%)', color='grey', fontsize=8)
for y,lab,c in [(76.9,'Deprez nasal/trachea, 4.3k UMI',"#c05621"),(67.9,'nasal, 5.4k UMI',"#805ad5"),(30.5,'resp. airway, 4.6k UMI',"#2f855a")]:
    ax[0].axhline(y, ls=':', color=c, lw=1); ax[0].text(900, y+1.5, lab, color=c, fontsize=8)
ax[0].set_xlabel('counts-per-cell cap (UMIs, log, decreasing)'); ax[0].set_ylabel('ionocyte share of CFTR UMIs (%)')
ax[0].set_title('CF carina of trachea, binomial downsampling of CFTR counts')
ax[1].plot(R.target_depth, R.pct_iono_detect, 'o-', label='ionocytes', color='#c05621')
ax[1].plot(R.target_depth, R.pct_club_detect, 's-', label='club cells', color='#2b6cb0')
ax[1].set_xscale('log'); ax[1].invert_xaxis(); ax[1].legend(frameon=False)
ax[1].set_xlabel('counts-per-cell cap (UMIs, log, decreasing)'); ax[1].set_ylabel('cells with >=1 CFTR UMI (%)')
ax[1].set_title('CFTR detection falls faster in club cells')
plt.tight_layout(); plt.show()
