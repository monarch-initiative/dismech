# iter10: Inventory saved figures and map them to claims

import os, json, pandas as pd
rows=[]
for i in range(1,16):
    j=f'plot_{i}.json'
    if os.path.exists(j):
        meta=json.load(open(j))
        desc = meta.get('description') or meta.get('title') or ''
        rows.append(dict(png=f'plot_{i}.png', desc=str(desc)[:120]))
idx=pd.DataFrame(rows); print(idx.to_string())
print('\nclaim_scores.csv rows:', len(pd.read_csv('claim_scores.csv')))
print('files:', sorted([f for f in os.listdir('.') if f.endswith(('.csv','.png'))]))
