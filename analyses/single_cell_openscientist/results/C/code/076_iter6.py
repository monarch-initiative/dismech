# iter6: Donor-level tests for psoriasis claims PS1-PS4

import pandas as pd, numpy as np
from scipy.stats import mannwhitneyu
pb = pd.read_parquet('psor_pb.parquet'); comp = pd.read_parquet('psor_comp.parquet')
def test(sub, val='cpm'):
    d = sub[sub.disease=='psoriasis'][val].values; n = sub[sub.disease=='normal'][val].values
    md, mn = np.median(d), np.median(n)
    lfc = np.log2((md+0.1)/(mn+0.1))
    p = mannwhitneyu(d,n,alternative='two-sided').pvalue if len(d)>1 and len(n)>1 else np.nan
    return md, mn, lfc, p
res=[]
spec = [('PS1','SEMA4A','keratinocyte'),('PS2','IL36G','keratinocyte'),('PS2','IL36RN','keratinocyte'),
        ('PS2','IL36B','keratinocyte'),('PS3','IL17F','Tcell'),('PS3','IFNG','Tcell'),('PS3','IL23A','DC'),
        ('PS3','IL23A','keratinocyte'),('PS3','IL23R','Tcell'),('PS4','MKI67','keratinocyte'),('PS4','TOP2A','keratinocyte'),
        ('ctrl','S100A7','keratinocyte'),('ctrl','DEFB4A','keratinocyte'),('ctrl','KRT6A','keratinocyte'),
        ('ctrl','KRT16','keratinocyte'),('ctrl','ACTB','keratinocyte'),('ctrl','GAPDH','keratinocyte'),
        ('ctrl','KRT14','keratinocyte'),('ctrl','KRT10','keratinocyte')]
for cid,g,c in spec:
    sub = pb[(pb.gene==g)&(pb.compart==c)]
    md,mn,lfc,p = test(sub)
    res.append(dict(claim=cid, gene=g, compart=c, med_psor=round(md,3), med_norm=round(mn,3), log2FC=round(lfc,2), p=round(p,4),
                    fracpos_psor=round(sub[sub.disease=='psoriasis'].frac_pos.median(),4),
                    fracpos_norm=round(sub[sub.disease=='normal'].frac_pos.median(),4)))
# PS4 proportion: MKI67+ keratinocyte share
mk = pb[(pb.gene=='MKI67')&(pb.compart=='keratinocyte')][['donor','disease','frac_pos','ncells']]
md,mn,lfc,p = test(mk.rename(columns={'frac_pos':'cpm'}))
res.append(dict(claim='PS4prop', gene='MKI67+ share of keratinocytes', compart='keratinocyte', med_psor=round(md,4), med_norm=round(mn,4), log2FC=round(lfc,2), p=round(p,4), fracpos_psor=np.nan, fracpos_norm=np.nan))
# PS3 proportion: T cell share of all cells
dd = comp[comp.disease=='psoriasis'].T_share_all.values; nn = comp[comp.disease=='normal'].T_share_all.values
res.append(dict(claim='PS3prop', gene='T cell share of all cells', compart='all', med_psor=round(np.median(dd),4), med_norm=round(np.median(nn),4),
                log2FC=round(np.log2(np.median(dd)/np.median(nn)),2), p=round(mannwhitneyu(dd,nn,alternative='two-sided').pvalue,4), fracpos_psor=np.nan, fracpos_norm=np.nan))
R = pd.DataFrame(res); R.to_csv('ps_results.csv', index=False)
print(R.to_string())
print('\nMKI67+ per donor:'); print(mk.to_string())
