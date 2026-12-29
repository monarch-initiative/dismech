# iter10: Print remaining scorecard rows PS4 through OWN2

import pandas as pd
cs=pd.read_csv('claim_scores.csv')
for _,r in cs.iloc[7:].iterrows():
    print(r.claim_id,'|',r.verdict,'|',r.donors_disease,'vs',r.donors_normal,'| p=',r.p,'q=',r.q)
    print('  effect:',r.effect); print('  note:',str(r.note)[:700]); print()
