# iter1: Aggregate human primary obs, joinids 0-40M

sys = __import__("sys"); import os
P = os.getcwd()+"/pylibs"
if P not in sys.path: sys.path.insert(0, P)
import time, pandas as pd
pa = __import__("pyarrow")
COLS = ["cell_type_ontology_term_id","disease_ontology_term_id","dataset_id","donor_id","tissue_general"]
N_OBS = 158_982_719
def run_range(lo, hi, sub=10_000_000, tag=""):
    t0=time.time()
    cc = __import__("cellxgene_census"); soma = __import__("tiledbsoma")
    ctx = soma.SOMATileDBContext(tiledb_config={"soma.init_buffer_bytes": 64*1024**2,
        "sm.compute_concurrency_level": 2, "sm.io_concurrency_level": 2, "vfs.s3.no_sign_request": "true"})
    census = cc.open_soma(census_version="2025-11-08", context=ctx)
    obs = census["census_data"]["homo_sapiens"].obs
    outs=[]; tot=0
    a=lo
    while a < hi:
        b=min(a+sub, hi)
        parts=[tb for tb in obs.read(coords=(slice(a, b-1),), column_names=COLS,
                                     value_filter="is_primary_data == True")]
        if parts:
            df = pa.concat_tables(parts).to_pandas()
            tot += len(df)
            outs.append(df.groupby(COLS, observed=True).size().reset_index(name="n"))
            del df, parts
        a=b
        print("  ..%d t=%.1f"%(a, time.time()-t0))
    census.close()
    g = pd.concat(outs).groupby(COLS, observed=True)["n"].sum().reset_index()
    fn = "obsagg_%s.parquet"%tag
    g.to_parquet(fn, index=False)
    print("range %d-%d primary=%d aggrows=%d t=%.1f -> %s"%(lo,hi,tot,len(g),time.time()-t0,fn))

run_range(0, 40_000_000, tag="000")
