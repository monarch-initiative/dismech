# iter7: Search for ionocyte-like cells among mouse airway epithelial cells and quantify their Cftr content

import pandas as pd, numpy as np
P="/agent/jobs/ee66acd2-caef-43bf-91c6-fcf8ac164fd6/provenance/"
out={}
for tag in ['48b37086','98e5ea9f']:
    z=np.load(P+f"mouse_X_{tag}.npz", allow_pickle=True)
    M=z['M']; genes=[str(x) for x in z['genes']]
    ob=pd.read_parquet(P+f"mouse_obs_{tag}.parquet").reset_index(drop=True)
    for c in ['cell_type','assay','tissue','donor_id']: ob[c]=ob[c].astype(str)
    D=pd.DataFrame(M, columns=genes)
    df=pd.concat([ob.reset_index(drop=True), D], axis=1)
    out[tag]=df
    print(f"=== {tag} assay={df.assay.unique()[0]} n={len(df)} median depth={df.raw_sum.median():.0f}")
    print(df.groupby(['tissue','cell_type']).size().to_string())
    # ionocyte-like cells
    iono = (df.Foxi1>0) & ((df.Ascl3>0)|(df.Atp6v1c2>0)|(df.Atp6v1b1>0))
    print(f"Foxi1+ cells: {(df.Foxi1>0).sum()}  Ascl3+: {(df.Ascl3>0).sum()}  Foxi1+ & (Ascl3|Atp6v1c2|Atp6v1b1)+: {iono.sum()}")
    print("Cftr+ cells:", int((df.Cftr>0).sum()), " total Cftr UMIs:", float(df.Cftr.sum()))
    if iono.sum()>0:
        print("  ionocyte-like: Cftr sum %.0f (%.1f%% of total), cell share %.2f%%"%(
            df.loc[iono,'Cftr'].sum(), 100*df.loc[iono,'Cftr'].sum()/max(df.Cftr.sum(),1), 100*iono.mean()))
        print(df.loc[iono,['cell_type','tissue','raw_sum','Cftr','Foxi1','Ascl3','Atp6v1b1','Atp6v1c2','Scnn1b','Atp12a','Kcnn4','Ano1','Slc12a2','Kcnq1']].to_string(index=False))
    print()
pd.concat([out['48b37086'].assign(ds='48b37086'), out['98e5ea9f'].assign(ds='98e5ea9f')]).to_parquet(P+"mouse_panel_cells.parquet")
