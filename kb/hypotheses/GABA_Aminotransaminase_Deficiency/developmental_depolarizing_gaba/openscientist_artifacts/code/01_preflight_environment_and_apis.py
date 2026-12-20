# Extracted verbatim from executed cells [1, 2] of the OpenScientist run.
# Executor working directory is the job 'provenance/' folder; P = os.getcwd().

# ===== cell 1 (iteration 1, python) =====
# Preflight executor environment and external API/network reachability for ABAT databases

import sys, subprocess, json, platform
print("python", sys.version)
print("platform", platform.platform())
print("data var:", type(globals().get("data")))
print("data_files:", globals().get("data_files"))

# Preflight network access to external biomedical APIs
import urllib.request, ssl, socket
targets = {
 "eutils_clinvar": "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=clinvar&term=ABAT%5Bgene%5D&retmax=1&retmode=json",
 "mygene": "https://mygene.info/v3/query?q=ABAT&species=human",
 "ebi_gxa": "https://www.ebi.ac.uk/gxa/json/experiments",
 "search_gencc": "https://search.thegencc.org/download/action/submissions-export-csv",
 "allen_brainspan": "https://www.brainspan.org/api/v2/data/query.json?criteria=model::Donor",
 "ensembl": "https://rest.ensembl.org/lookup/symbol/homo_sapiens/ABAT?content-type=application/json",
}
results={}
for k,u in targets.items():
    try:
        req=urllib.request.Request(u, headers={"User-Agent":"openscientist/1.0"})
        with urllib.request.urlopen(req, timeout=25) as r:
            body=r.read(400)
            results[k]=(r.status, len(body), body[:200])
    except Exception as e:
        results[k]=("ERR", type(e).__name__, str(e)[:200])
for k,v in results.items():
    print(k, "->", v)


# ===== cell 2 (iteration 1, python) =====
# Preflight external biomedical API reachability using requests

import requests, json
targets = {
 "ncbi_eutils_clinvar": "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=clinvar&term=ABAT%5Bgene%5D&retmax=1&retmode=json",
 "mygene": "https://mygene.info/v3/query?q=symbol:ABAT&species=human&fields=symbol,name,entrezgene,summary",
 "ensembl_rest": "https://rest.ensembl.org/lookup/symbol/homo_sapiens/ABAT?content-type=application/json",
 "gencc_api": "https://search.thegencc.org/api/submissions?q=ABAT",
 "brainspan_api": "https://api.brain-map.org/api/v2/data/query.json?criteria=model::Donor&num_rows=1",
 "ebi_gxa": "https://www.ebi.ac.uk/gxa/json/experiments",
 "epilepsygene_hpo": "https://ontology.jax.org/api/network/annotation/HP:0001250",
}
log={}
for k,u in targets.items():
    try:
        r=requests.get(u, timeout=30, headers={"User-Agent":"openscientist/1.0"})
        log[k]={"status":r.status_code,"len":len(r.content),"head":r.text[:180]}
    except Exception as e:
        log[k]={"status":"ERR","err":type(e).__name__,"msg":str(e)[:180]}
for k,v in log.items():
    print(k,"->",json.dumps(v)[:320]); print()


