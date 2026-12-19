# iter6: Query CELLxGENE Discover API with requests for psoriasis/asthma datasets

import requests, pandas as pd
try:
    r = requests.get("https://api.cellxgene.cziscience.com/curation/v1/datasets", timeout=50)
    ds = r.json()
    print("Discover datasets fetched:", len(ds))
    rows=[]
    for d in ds:
        dis = [x.get("label","") for x in (d.get("disease") or [])]
        if any(('psoria' in s.lower()) or ('asthma' in s.lower()) for s in dis):
            rows.append({"dataset_id": d.get("dataset_id"), "title": (d.get("title") or "")[:60],
                         "disease": ";".join(sorted(set(dis)))[:70],
                         "tissue": ";".join(sorted({t.get("label","") for t in (d.get("tissue") or [])}))[:40],
                         "assay": ";".join(sorted({a.get("label","") for a in (d.get("assay") or [])}))[:45],
                         "cells": d.get("cell_count")})
    df = pd.DataFrame(rows)
    print("Discover datasets with psoriasis or asthma labels:", len(df))
    if len(df):
        df.to_csv("discover_ps_as_datasets.csv", index=False)
        print(df.to_string()[:4000])
except Exception as e:
    print("API FAILED:", type(e).__name__, str(e)[:300])
