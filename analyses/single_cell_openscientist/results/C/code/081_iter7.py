# iter7: OWN2: IL36G induction by keratinocyte differentiation stratum in psoriasis

import scanpy as sc, numpy as np, pandas as pd
from scipy.stats import mannwhitneyu
a = sc.read_h5ad('psor.h5ad')
a.var['sym']=a.var['feature_name'].astype(str)
GEN=['IL36G','IL36RN','SEMA4A','MKI67','S100A7','KRT14','KRT10','FLG','KRT1']
idx={g:int(np.where(a.var.sym==g)[0][0]) for g in GEN if (a.var.sym==g).any()}
print('missing',[g for g in GEN if g not in idx])
ob=a.obs
X=a.X.tocsr(); lib=np.asarray(X.sum(1)).ravel()
G=np.asarray(X[:,[idx[g] for g in idx]].todense()); gl=list(idx)
STRATA=['basal cell of epidermis','suprabasal keratinocyte','spinous cell of epidermis','granular cell of epidermis']
rows=[]
pos=pd.Series(np.arange(len(ob)), index=ob.index)
for (don,dis,ct),g in ob[ob.cell_type.isin(STRATA)].groupby(['donor_id','disease','cell_type'],observed=True):
    ii=pos[g.index].values
    if len(ii)<20: continue
    cpm=G[ii].sum(0)/lib[ii].sum()*1e6; det=(G[ii]>0).mean(0)
    for k,gn in enumerate(gl):
        rows.append(dict(donor=don,disease=str(dis),stratum=str(ct),gene=gn,cpm=cpm[k],frac_pos=det[k],n=len(ii)))
S=pd.DataFrame(rows); S.to_parquet('psor_strata.parquet')
out=[]
for ct in STRATA:
    for gn in ['IL36G','IL36RN','SEMA4A','KRT14','KRT10']:
        s=S[(S.stratum==ct)&(S.gene==gn)]
        d=s[s.disease=='psoriasis'].cpm.values; n=s[s.disease=='normal'].cpm.values
        if len(d)<2 or len(n)<2:
            out.append(dict(stratum=ct,gene=gn,nd=len(d),nn=len(n),med_p=np.median(d) if len(d) else np.nan,med_n=np.median(n) if len(n) else np.nan,log2FC=np.nan,p=np.nan)); continue
        out.append(dict(stratum=ct,gene=gn,nd=len(d),nn=len(n),med_p=round(np.median(d),2),med_n=round(np.median(n),2),
                        log2FC=round(np.log2((np.median(d)+0.1)/(np.median(n)+0.1)),2),
                        p=round(mannwhitneyu(d,n,alternative='two-sided').pvalue,4)))
O=pd.DataFrame(out); O.to_csv('own2_strata.csv',index=False); print(O.to_string())
print(S[S.gene=='IL36G'].pivot_table(index='stratum',columns='disease',values='frac_pos',aggfunc='median').round(3).to_string())
print(S[S.gene=='IL36G'].groupby(['stratum','disease'],observed=True).n.apply(list).to_string())
