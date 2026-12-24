# iter7: Identify the public ferret airway single-cell datasets and test download reachability

import requests, json
ids=['200346054','200264022','200233654']
r=requests.get("https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi",
               params={"db":"gds","id":",".join(ids),"retmode":"json"}, timeout=25)
j=r.json()["result"]
for i in ids:
    d=j[i]
    print("GSE"+str(d.get("gse")), "|", d.get("taxon"), "|", d.get("gdstype"), "|", d.get("n_samples"), "samples")
    print("  ", d.get("title"))
    print("  ", (d.get("summary") or "")[:300].replace("\n"," "))
    print("  suppFile:", d.get("suppfile"), "| ftp:", d.get("ftplink"))
    print()
# can we actually reach the supplementary file listing for one of them?
try:
    u="https://ftp.ncbi.nlm.nih.gov/geo/series/GSE346nnn/"
    rr=requests.get(j[ids[0]].get("ftplink","").replace("ftp://","https://"), timeout=20)
    print("ftp listing status", rr.status_code, len(rr.text))
    print(rr.text[:400])
except Exception as e:
    print("ftp fetch error", type(e).__name__, str(e)[:150])
