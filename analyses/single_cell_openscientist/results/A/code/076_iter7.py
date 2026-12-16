# iter7: List supplementary files of the ferret ionocyte GEO series to confirm reachability and format

import requests, re
for gse,path in [("GSE233654","https://ftp.ncbi.nlm.nih.gov/geo/series/GSE233nnn/GSE233654/suppl/"),
                 ("GSE346054","https://ftp.ncbi.nlm.nih.gov/geo/series/GSE346nnn/GSE346054/suppl/")]:
    try:
        r=requests.get(path, timeout=25)
        rows=re.findall(r'<a href="([^"]+)">[^<]+</a>\s+([\d\-]+ [\d:]+)\s+([\dKMG\.]+)', r.text)
        print(gse, r.status_code)
        for n,d,s in rows[:12]: print("   ", n, s)
    except Exception as e:
        print(gse, "error", type(e).__name__, str(e)[:120])
    print()
