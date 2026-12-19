# iter6: Confirm absence of psoriasis and asthma labels in Census and scan dataset titles

exec(open('prelude.py').read())
import pandas as pd, time
t0=time.time()
c = open_census()
h = c["census_data"]["homo_sapiens"]
# 1. fresh full disease summary (no filters) straight from census
sc = c["census_info"]["summary_cell_counts"].read().concat().to_pandas()
dis = sc[(sc.organism=="homo_sapiens")&(sc.category=="disease")]
print("n disease terms:", len(dis), "total cells:", dis.total_cell_count.sum())
print("psoriasis rows:", dis[dis.label.str.contains('soria',case=False)].shape[0],
      "asthma rows:", dis[dis.label.str.contains('sthma',case=False)].shape[0])
# 2. direct obs read, NO is_primary_data filter
for m in ['MONDO:0005083','MONDO:0004979']:
    n = h.obs.read(value_filter=f"disease_ontology_term_id == '{m}'", column_names=["soma_joinid"]).concat().to_pandas()
    print(m, "cells in census:", len(n))
# 3. dataset titles mentioning psoriasis/asthma
ds = c["census_info"]["datasets"].read().concat().to_pandas()
ds.to_parquet('datasets_full.parquet')
hit = ds[ds.apply(lambda r: ('soria' in str(r.dataset_title).lower()+str(r.collection_name).lower()) or ('sthma' in str(r.dataset_title).lower()+str(r.collection_name).lower()), axis=1)]
print("datasets whose title/collection mentions psoriasis or asthma:", len(hit))
print(hit[['dataset_id','collection_name','dataset_title','dataset_total_cell_count']].to_string()[:3000])
# 4. skin-related disease terms present at all
print(sorted([l for l in dis.label if any(k in l.lower() for k in ['skin','dermat','eczem','lichen','sclero','vitilig','acne','alopec'])]))
print(sorted([l for l in dis.label if any(k in l.lower() for k in ['rhinit','airway','bronch','lung','pulmon','respir','allerg','atop'])]))
print('elapsed', time.time()-t0)
