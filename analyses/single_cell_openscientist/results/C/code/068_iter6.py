# iter6: Query CELLxGENE Discover API for psoriasis/asthma datasets outside Census

import json, urllib.request, pandas as pd
out = {}
try:
    req = urllib.request.Request("https://api.cellxgene.cziscience.com/curation/v1/datasets",
                                 headers={"User-Agent":"python"})
    raw = urllib.request.urlopen(req, timeout=40).read()
    ds = json.loads(raw)
    print("Discover datasets fetched:", len(ds))
    rows=[]
    for d in ds:
        dis = [x.get("label","") for x in (d.get("disease") or [])]
        if any(('psoria' in s.lower()) or ('asthma' in s.lower()) for s in dis):
            rows.append({"dataset_id": d.get("dataset_id"), "title": (d.get("title") or "")[:70],
                         "collection_id": d.get("collection_id"),
                         "disease": ";".join(sorted(set(dis)))[:90],
                         "tissue": ";".join(sorted({t.get("label","") for t in (d.get("tissue") or [])}))[:50],
                         "assay": ";".join(sorted({a.get("label","") for a in (d.get("assay") or [])}))[:50],
                         "cells": d.get("cell_count"),
                         "primary": d.get("is_primary_data")})
    df = pd.DataFrame(rows)
    print("Discover datasets with psoriasis or asthma labels:", len(df))
    if len(df):
        df.to_csv("discover_ps_as_datasets.csv", index=False)
        print(df.to_string()[:4000])
except Exception as e:
    print("API FAILED:", type(e).__name__, e)
