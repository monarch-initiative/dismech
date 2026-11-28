# Iteration 5. Database-level check for an Abat-null mouse in IMPC and Alliance,
# with positive and negative controls so that a zero result is interpretable.
import json, time, requests
DATE="2026-11-28"; UA={"User-Agent":"openscientist/1.0"}; log=[]
def q(label, url, params, parse=None):
    rec=dict(label=label,url=url,params=params,date=DATE)
    try:
        r=requests.get(url,params=params,timeout=45,headers=UA); rec["http_status"]=r.status_code
        if r.status_code==200 and "json" in r.headers.get("content-type",""):
            rec["result"]=parse(r.json()) if parse else r.json(); rec["access_status"]="accessed"
        else:
            rec["access_status"]="failed"; rec["result"]={"body_head":r.text[:200]}
    except Exception as e:
        rec["access_status"]="failed"; rec["error"]=f"{type(e).__name__}: {e}"
    log.append(rec); time.sleep(0.4); return rec
GP="https://www.ebi.ac.uk/mi/impc/solr/genotype-phenotype/select"
SR="https://www.ebi.ac.uk/mi/impc/solr/statistical-result/select"
FL=("marker_symbol,marker_accession_id,allele_symbol,allele_accession_id,zygosity,sex,mp_term_id,"
    "mp_term_name,top_level_mp_term_name,parameter_name,procedure_name,p_value,effect_size,"
    "phenotyping_center,life_stage_name,pipeline_name")
q("IMPC genotype-phenotype Abat, full records", GP,
  {"q":'marker_symbol:"Abat"',"wt":"json","rows":50,"fl":FL},
  lambda j:{"numFound":j["response"]["numFound"],"docs":j["response"]["docs"]})
q("IMPC statistical-result Abat, procedure facet", SR,
  {"q":'marker_symbol:"Abat"',"wt":"json","rows":0,"facet":"true",
   "facet.field":"procedure_name","facet.limit":60},
  lambda j:{"numFound":j["response"]["numFound"],
            "procedure_counts":dict(zip(j["facet_counts"]["facet_fields"]["procedure_name"][0::2],
                                        j["facet_counts"]["facet_fields"]["procedure_name"][1::2]))})
# controls: Slc12a5 should be non-zero, Aldh5a1 is zero, so a zero is interpretable
q("control Slc12a5", GP, {"q":'marker_symbol:"Slc12a5"',"wt":"json","rows":5},
  lambda j:{"numFound":j["response"]["numFound"]})
q("control Aldh5a1", GP, {"q":'marker_symbol:"Aldh5a1"',"wt":"json","rows":5},
  lambda j:{"numFound":j["response"]["numFound"]})
# denominators for specificity of the preweaning-lethal call
q("denominator preweaning lethality", GP,
  {"q":'mp_term_name:"preweaning lethality, complete penetrance"',"wt":"json","rows":0},
  lambda j:{"numFound":j["response"]["numFound"]})
q("denominator all genotype-phenotype", GP, {"q":"*:*","wt":"json","rows":0},
  lambda j:{"numFound":j["response"]["numFound"]})
q("Alliance search gene Abat", "https://www.alliancegenome.org/api/search",
  {"q":"Abat","category":"gene","limit":10},
  lambda j:[{"id":r.get("id"),"symbol":r.get("symbol")} for r in j.get("results",[])])
json.dump(log, open("logs/model_organism_query_log.json","w"), indent=1, default=str)
