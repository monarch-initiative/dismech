# iter6: Per-donor pseudobulk and composition for psoriasis claims PS1-PS4

import scanpy as sc, numpy as np, pandas as pd, scipy.sparse as sp, time
from scipy.stats import mannwhitneyu
a = sc.read_h5ad('psor.h5ad')
a.var['sym'] = a.var['feature_name'].astype(str)
GENES = ['SEMA4A','IL36G','IL36A','IL36B','IL36RN','IL17A','IL17F','IL23A','IL23R','MKI67','TOP2A',
         'S100A7','DEFB4A','KRT6A','KRT16','KRT17','KRT14','KRT10','IL1B','TNF','ACTB','GAPDH','CD3E','IL22','IFNG']
idx = {g: int(np.where(a.var.sym==g)[0][0]) for g in GENES if (a.var.sym==g).any()}
print('missing:', [g for g in GENES if g not in idx])
ob = a.obs.copy()
KER = ['basal cell of epidermis','suprabasal keratinocyte','spinous cell of epidermis',
       'granular cell of epidermis','hair follicular keratinocyte']
TC  = ['helper T cell','cytotoxic T cell','regulatory T cell']
DC  = ['dendritic cell, human','Langerhans cell']
ob['compart'] = np.where(ob.cell_type.isin(KER),'keratinocyte',
                 np.where(ob.cell_type.isin(TC),'Tcell',
                  np.where(ob.cell_type.isin(DC),'DC','other')))
X = a.X.tocsr()
lib = np.asarray(X.sum(1)).ravel()
G = np.asarray(X[:, [idx[g] for g in idx]].todense())
gl = list(idx)
rows=[]
for (don, dis, comp), g in ob.groupby(['donor_id','disease','compart'], observed=True):
    if comp=='other': continue
    ii = np.where(ob.index.isin(g.index))[0]
    ii = np.flatnonzero(ob['compart'].values==comp) if False else g.index.map(lambda x: ob.index.get_loc(x)).values
    tot = lib[ii].sum()
    cpm = G[ii].sum(0)/tot*1e6
    det = (G[ii]>0).mean(0)
    for k,gn in enumerate(gl):
        rows.append(dict(donor=don, disease=str(dis), compart=comp, gene=gn, cpm=cpm[k], frac_pos=det[k], ncells=len(ii), libsum=tot))
pb = pd.DataFrame(rows); pb.to_parquet('psor_pb.parquet')
# composition
comp = ob.groupby(['donor_id','disease'],observed=True).apply(lambda d: pd.Series({
    'n':len(d),'ker':(d.compart=='keratinocyte').sum(),'T':(d.compart=='Tcell').sum(),'DC':(d.compart=='DC').sum()}))
comp = comp.reset_index(); comp['T_share_all']=comp['T']/comp['n']; comp['ker_share_all']=comp['ker']/comp['n']
comp.to_parquet('psor_comp.parquet'); print(comp.to_string())
print(pb[pb.compart=='keratinocyte'].pivot_table(index='gene',columns='disease',values='cpm',aggfunc='median').round(2).to_string())
