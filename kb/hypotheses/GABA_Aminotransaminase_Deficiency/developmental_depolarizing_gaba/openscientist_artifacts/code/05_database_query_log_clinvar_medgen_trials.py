# Extracted verbatim from executed cells [16, 17] of the OpenScientist run.
# Executor working directory is the job 'provenance/' folder; P = os.getcwd().

# ===== cell 16 (iteration 2, python) =====
# ClinVar variant spectrum, HPO annotations, MedGen and ClinicalTrials.gov searches for ABAT/GABA-transaminase deficiency

import requests, json, os, time, pandas as pd
P="/agent/jobs/6afb1699-70b5-4c09-8341-a01e4327a9d9/provenance"
os.makedirs(f"{P}/logs", exist_ok=True)
E="https://eutils.ncbi.nlm.nih.gov/entrez/eutils"
log={}

def get(url, **kw):
    r=requests.get(url, timeout=60, headers={"User-Agent":"openscientist/1.0"}, **kw); return r

# --- ClinVar: ABAT variant spectrum
q='ABAT[gene]'
r=get(f"{E}/esearch.fcgi", params={"db":"clinvar","term":q,"retmax":0,"retmode":"json"})
tot=r.json()["esearchresult"]["count"]; print("ClinVar ABAT[gene] total records:", tot)
log["clinvar_all"]={"query":q,"count":tot}

for lab,term in [("P/LP",'ABAT[gene] AND ("pathogenic"[Clinical significance] OR "likely pathogenic"[Clinical significance])'),
                 ("VUS",'ABAT[gene] AND "uncertain significance"[Clinical significance]'),
                 ("B/LB",'ABAT[gene] AND ("benign"[Clinical significance] OR "likely benign"[Clinical significance])'),
                 ("missense_PLP",'ABAT[gene] AND ("pathogenic"[Clinical significance] OR "likely pathogenic"[Clinical significance]) AND "missense variant"[Molecular consequence]'),
                 ("nonsense_PLP",'ABAT[gene] AND ("pathogenic"[Clinical significance] OR "likely pathogenic"[Clinical significance]) AND "nonsense"[Molecular consequence]'),
                 ("frameshift_PLP",'ABAT[gene] AND ("pathogenic"[Clinical significance] OR "likely pathogenic"[Clinical significance]) AND "frameshift variant"[Molecular consequence]')]:
    rr=get(f"{E}/esearch.fcgi", params={"db":"clinvar","term":term,"retmax":0,"retmode":"json"})
    c=rr.json()["esearchresult"]["count"]; print(f"  {lab}: {c}")
    log[f"clinvar_{lab}"]={"query":term,"count":c}
    time.sleep(0.4)

# --- MedGen / OMIM link
rr=get(f"{E}/esearch.fcgi", params={"db":"medgen","term":"GABA transaminase deficiency","retmode":"json","retmax":5})
print("\nMedGen hits:", rr.json()["esearchresult"]["count"], rr.json()["esearchresult"]["idlist"])
log["medgen"]=rr.json()["esearchresult"]

# --- HPO annotations for the disease (JAX ontology API)
for did in ["OMIM:613163"]:
    try:
        h=get(f"https://ontology.jax.org/api/network/annotation/{did}")
        print("\nHPO", did, h.status_code)
        if h.status_code==200:
            j=h.json()
            terms=[(c["id"],c["name"]) for c in j.get("categories",{}).get("Nervous system",[])] if isinstance(j.get("categories"),dict) else None
            print(json.dumps(j)[:400])
            log["hpo_"+did]={"status":h.status_code,"keys":list(j.keys())}
            open(f"{P}/logs/hpo_OMIM_613163.json","w").write(json.dumps(j)[:200000])
    except Exception as e:
        print("HPO ERR", e)

# --- ClinicalTrials.gov: any trial for GABA transaminase / ABAT deficiency?
for term in ["GABA transaminase deficiency","ABAT deficiency","succinic semialdehyde dehydrogenase deficiency"]:
    try:
        ct=get("https://clinicaltrials.gov/api/v2/studies", params={"query.term":term,"pageSize":20,"countTotal":"true"})
        j=ct.json(); n=j.get("totalCount")
        titles=[s["protocolSection"]["identificationModule"].get("briefTitle") for s in j.get("studies",[])][:8]
        print(f"\nCTgov '{term}': total={n}"); [print("   -",t) for t in titles]
        log[f"ctgov_{term}"]={"total":n,"titles":titles}
    except Exception as e:
        print("CT ERR", term, e)
open(f"{P}/logs/db_query_log.json","w").write(json.dumps(log, indent=1))
print("\nlog written")


# ===== cell 17 (iteration 2, python) =====
# Robust ClinVar / MedGen / ClinicalTrials.gov query log for ABAT and comparator genes

import requests, json, os, time
P="/agent/jobs/6afb1699-70b5-4c09-8341-a01e4327a9d9/provenance"
os.makedirs(f"{P}/logs", exist_ok=True)
E="https://eutils.ncbi.nlm.nih.gov/entrez/eutils"
log={"retrieved":"2026-11-28","source":"NCBI E-utilities","db_versions":"ClinVar/MedGen live web service"}

def esearch(db, term, retmax=0, tries=4):
    for i in range(tries):
        try:
            r=requests.get(f"{E}/esearch.fcgi", params={"db":db,"term":term,"retmax":retmax,"retmode":"json"},
                           timeout=60, headers={"User-Agent":"openscientist/1.0"})
            j=r.json()
            if "esearchresult" in j: return j["esearchresult"]
        except Exception as e:
            pass
        time.sleep(1.5)
    return {"count":"QUERY_FAILED","idlist":[]}

queries={
 "clinvar_ABAT_all":("clinvar",'ABAT[gene]'),
 "clinvar_ABAT_PLP":("clinvar",'ABAT[gene] AND ("pathogenic"[Clinical significance] OR "likely pathogenic"[Clinical significance])'),
 "clinvar_ABAT_VUS":("clinvar",'ABAT[gene] AND "uncertain significance"[Clinical significance]'),
 "clinvar_ABAT_BLB":("clinvar",'ABAT[gene] AND ("benign"[Clinical significance] OR "likely benign"[Clinical significance])'),
 "clinvar_ABAT_PLP_missense":("clinvar",'ABAT[gene] AND ("pathogenic"[Clinical significance] OR "likely pathogenic"[Clinical significance]) AND "missense variant"[Molecular consequence]'),
 "clinvar_ABAT_PLP_nonsense":("clinvar",'ABAT[gene] AND ("pathogenic"[Clinical significance] OR "likely pathogenic"[Clinical significance]) AND "nonsense"[Molecular consequence]'),
 "clinvar_ABAT_PLP_frameshift":("clinvar",'ABAT[gene] AND ("pathogenic"[Clinical significance] OR "likely pathogenic"[Clinical significance]) AND "frameshift variant"[Molecular consequence]'),
 "clinvar_SLC12A5_PLP":("clinvar",'SLC12A5[gene] AND ("pathogenic"[Clinical significance] OR "likely pathogenic"[Clinical significance])'),
 "medgen_GABA_T_def":("medgen",'"GABA transaminase deficiency"'),
}
for k,(db,term) in queries.items():
    res=esearch(db,term,retmax=5)
    log[k]={"db":db,"query":term,"count":res.get("count"),"ids":res.get("idlist",[])[:5]}
    print(f"{k:34s} {res.get('count'):>6}  | {term[:70]}")
    time.sleep(0.5)

# ClinicalTrials.gov v2
for term in ["GABA transaminase deficiency","ABAT deficiency","ABAT","succinic semialdehyde dehydrogenase deficiency","bumetanide neonatal seizures"]:
    try:
        ct=requests.get("https://clinicaltrials.gov/api/v2/studies",
                        params={"query.term":term,"pageSize":15,"countTotal":"true"}, timeout=60)
        j=ct.json(); n=j.get("totalCount")
        ts=[(s["protocolSection"]["identificationModule"].get("nctId"),
             s["protocolSection"]["identificationModule"].get("briefTitle","")[:95]) for s in j.get("studies",[])]
        log[f"ctgov::{term}"]={"api":"clinicaltrials.gov v2","query.term":term,"totalCount":n,"first_studies":ts[:6]}
        print(f"\nCTgov '{term}': total={n}")
        for a,b in ts[:6]: print("   ",a,b)
    except Exception as e:
        log[f"ctgov::{term}"]={"error":str(e)[:150]}
        print("CT ERR",term,e)
    time.sleep(0.4)

open(f"{P}/logs/db_query_log.json","w").write(json.dumps(log, indent=1))
print("\nsaved", f"{P}/logs/db_query_log.json")


