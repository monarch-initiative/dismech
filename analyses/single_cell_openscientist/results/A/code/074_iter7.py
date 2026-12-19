# iter7: Test whether public ferret single-cell airway data are reachable from this environment

import requests, json, time
def esearch(db, term, n=10):
    r=requests.get("https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi",
                   params={"db":db,"term":term,"retmax":n,"retmode":"json"}, timeout=25)
    r.raise_for_status(); j=r.json()["esearchresult"]
    return int(j["count"]), j.get("idlist",[])
try:
    for db,term in [("gds",'"Mustela putorius furo"[Organism] AND ("single cell"[All Fields] OR scRNA[All Fields])'),
                    ("gds",'ferret[All Fields] AND airway[All Fields] AND single-cell[All Fields]'),
                    ("sra",'"Mustela putorius furo"[Organism] AND "single cell"[All Fields]'),
                    ("pubmed",'ferret AND airway AND single-cell RNA-seq')]:
        c,ids=esearch(db,term)
        print(db, "|", term[:60], "-> count", c, "ids", ids[:5])
        time.sleep(0.4)
except Exception as e:
    print("NETWORK/EUTILS ERROR:", type(e).__name__, str(e)[:200])
