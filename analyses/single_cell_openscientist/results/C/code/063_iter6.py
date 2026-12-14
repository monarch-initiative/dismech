# iter6: Pull Census obs for all psoriasis and asthma cells

code = open('prelude.py').read()
exec(code)
import time
t0=time.time()
c = open_census()
h = c["census_data"]["homo_sapiens"]
cols = ["soma_joinid","dataset_id","donor_id","disease_ontology_term_id","tissue","tissue_general",
        "cell_type","cell_type_ontology_term_id","assay","suspension_type","is_primary_data"]
f = "disease_ontology_term_id in ['MONDO:0005083','MONDO:0004979'] and is_primary_data == True"
df = h.obs.read(value_filter=f, column_names=cols).concat().to_pandas()
print(time.time()-t0, df.shape)
df.to_parquet('ps_as_disease_obs.parquet')
for m,name in [('MONDO:0005083','psoriasis'),('MONDO:0004979','asthma')]:
    s = df[df.disease_ontology_term_id==m]
    print('==',name,len(s),'datasets',s.dataset_id.nunique())
    print(s.groupby('dataset_id',observed=True).agg(cells=('soma_joinid','size'),donors=('donor_id','nunique'),
         tiss=('tissue',lambda x: sorted(set(x.astype(str)))[:3]), assay=('assay',lambda x: sorted(set(x.astype(str)))[:2])).to_string())
