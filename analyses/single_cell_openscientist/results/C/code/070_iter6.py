# iter6: Get psoriasis dataset metadata and download asset URL

import requests, pandas as pd, json
r = requests.get("https://api.cellxgene.cziscience.com/curation/v1/datasets", timeout=50)
ds = r.json()
# asthma anywhere in title?
tt = [d for d in ds if 'asthma' in (d.get('title') or '').lower()]
print("datasets with 'asthma' in title:", len(tt), [d.get('title')[:60] for d in tt][:5])
d = [x for x in ds if x.get('dataset_id')=='b796f27e-e191-4f2d-b40c-e6ac58163b4e'][0]
print({k:d.get(k) for k in ['dataset_id','collection_id','title','cell_count','is_primary_data','x_approximate_distribution']})
print('donors:', d.get('donor_id'))
print('cell types:', [c.get('label') for c in (d.get('cell_type') or [])])
print('suspension:', d.get('suspension_type'), 'organism:', [o.get('label') for o in (d.get('organism') or [])])
cid = d.get('collection_id')
a = requests.get(f"https://api.cellxgene.cziscience.com/curation/v1/collections/{cid}/datasets/b796f27e-e191-4f2d-b40c-e6ac58163b4e/assets", timeout=40).json()
print(json.dumps(a)[:1500])
# is it in census?
cens = pd.read_parquet('datasets_full.parquet')
print("in census?", (cens.dataset_id=='b796f27e-e191-4f2d-b40c-e6ac58163b4e').any())
