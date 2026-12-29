# iter6: Fetch psoriasis dataset asset download URLs

import requests, json
d = requests.get("https://api.cellxgene.cziscience.com/curation/v1/collections/b1fd6a09-eb76-44ca-822d-68318548094c/datasets/b796f27e-e191-4f2d-b40c-e6ac58163b4e", timeout=40).json()
print(sorted(d.keys()))
print(json.dumps(d.get('assets'), indent=0)[:1200])
