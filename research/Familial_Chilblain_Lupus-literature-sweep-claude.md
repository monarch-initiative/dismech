---
provider: claude
model: claude-opus-5-5
harness: targeted PubMed sweep (NCBI E-utilities) with abstracts cached by just fetch-reference
cached: false
generated: '2026-12-11T07:55:00Z'
template_variables:
  disease_name: Familial Chilblain Lupus
  mondo_id: MONDO:0018827
  category: Mendelian
provider_attempts:
- provider: claude_code
  command: just research-disorder claude_code Familial_Chilblain_Lupus
  outcome: failed before producing a report (the claude CLI is not signed in inside the curation container)
note: >
  Research provenance for the new entry in PR #21148. No deep-research
  provider could be run from the curation environment, so this records a
  targeted literature completeness check instead. Every claim in the entry is
  carried by an exact quote from a cached primary source in
  kb/disorders/Familial_Chilblain_Lupus.yaml; do not take claims from this
  file without re-verifying them against the cited source.
---

# Familial Chilblain Lupus: literature sweep

**MONDO:** MONDO:0018827 | **OMIM:** 610448 (CHBL1, TREX1), 614415 (CHBL2,
SAMHD1, disputed) | **OMIM phenotypic series:** OMIMPS:610448 |
**Inheritance:** autosomal dominant (homozygous TREX1 sibships also reported)

## Searches run (PubMed, 2026-12-11)

| Query | Hits | Use |
|---|---|---|
| `"familial chilblain lupus"[tiab]` | 62 | Family reports, gene discovery, reviews screened |
| `"chilblain lupus"[tiab] AND TREX1` | 50 | TREX1 variants, phenotype spectrum, systemic involvement |
| `"chilblain lupus"[tiab] AND (SAMHD1 OR STING OR TMEM173)` | 19 | SAMHD1 (CHBL2) and STING1 forms |
| `"chilblain lupus"[tiab] AND (baricitinib OR tofacitinib OR ruxolitinib OR "JAK inhibitor" OR "Janus kinase")` | 12 | JAK-inhibitor treatment reports |
| `"chilblain lupus"[tiab] AND (hydroxychloroquine OR anifrolumab)` | 23 | Conventional and anti-interferon-receptor therapy |
| `"chilblain lupus"[tiab] AND (interferon signature OR "interferon-stimulated")` | 14 | Diagnostic interferon signature |

## Genetic architecture found

1. **TREX1, heterozygous** (the usual cause): gene discovery D18N
   (PMID:17357087, PMID:17440703), H195Q in the Exo III domain
   (PMID:25517357), D18H in a four-generation family (PMID:32293470), and
   D18N with cryofibrinogenemia and acrocyanosis (PMID:30685859).
2. **TREX1, homozygous**: R114C in a sibship with chilblains and cerebral
   vasculitis (PMID:28919362).
3. **STING1 gain of function**: one family (PMID:27566796); also listed in
   the IUIS STING row (PMID:41608114).
4. **SAMHD1, dominant** (CHBL2): one family; disputed by a 2026 population
   reanalysis (PMID:42657394). Modelled as a DISPUTED genetic row.
5. **ADAR**: a 2026 case report of chilblain lupus with an ADAR1 variant
   treated with tofacitinib (PMID:42125077). Not OMIM series membership; not
   added.

## Gaps checked and outcome

- **JAK inhibition:** baricitinib (PMID:30673078) and tofacitinib
  (PMID:27566796, indirectly PMID:33407657) are in the entry, with a review
  statement (PMID:28844088). Ruxolitinib in TREX1 chilblain lupus
  (PMID:30282666) and JAK inhibition with cerebral aneurysms (PMID:39892888)
  are letters with no PubMed abstract and no PMC full text reachable from this
  environment, so they could not be quoted and were not added.
- **Systemic involvement:** PMID:24034389 (systemic involvement in
  TREX1-associated FCL) has no abstract; systemic features in the entry rest on
  PMID:25517357 and PMID:28844088.
- **Hydroxychloroquine and anifrolumab:** hits concern sporadic chilblain
  lupus; none reports a genetically confirmed family with quotable outcome.
  Not added.
- **Diagnosis:** skin MxA and blood interferon-stimulated genes
  (PMID:25517357); exome sequencing with Sanger confirmation (PMID:32293470).
  Both in the entry.
- **Phenotype frequencies:** no cohort large enough to give frequencies was
  found; frequencies are set only where a single family limits the feature
  (VERY_RARE).
- **GeneReviews:** no chapter (`just check-genereviews`: NO_CHAPTER).
