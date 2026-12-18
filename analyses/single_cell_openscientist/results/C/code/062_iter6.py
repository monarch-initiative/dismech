# iter6: Find psoriasis and asthma datasets with paired normal donors

import pandas as pd
o = pd.read_parquet('obs_ds.parquet')
for m,name in [('MONDO:0005083','psoriasis'),('MONDO:0004979','asthma')]:
    sub = o[o.disease_ontology_term_id==m]
    print('==',name,m,'cells',len(sub),'datasets',sub.dataset_id.nunique())
    if len(sub):
        for ds,g in sub.groupby('dataset_id',observed=True):
            tot = o[o.dataset_id==ds]
            nnorm = (tot.disease_ontology_term_id=='PATO:0000461').sum()
            print(f"  {ds} dis_cells={len(g)} dis_donors={g.donor_id.nunique()} norm_cells={nnorm} norm_donors={tot[tot.disease_ontology_term_id=='PATO:0000461'].donor_id.nunique()} tissues={sorted(set(g.tissue.astype(str)))[:4]} assay={sorted(set(g.assay.astype(str)))[:3]}")
