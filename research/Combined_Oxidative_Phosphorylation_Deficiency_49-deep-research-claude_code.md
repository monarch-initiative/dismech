---
provider: claude_code
run_kind: manual_literature_sweep
cached: false
date: '2026-12-23'
disease_name: Combined oxidative phosphorylation deficiency 49
mondo_id: MONDO:0033569
category: Mendelian
causal_genes: MIEF2
omim_id: OMIM:619024
synonyms: COXPD49; MIEF2-related mitochondrial myopathy; MID49 deficiency
records_hits: 131
records_screened: 45
records_found: 2
records_cited: 2
---

# Combined oxidative phosphorylation deficiency 49: manual literature sweep

A manual sweep run for a new knowledge base entry, through PubMed E-utilities
and the repository's own caches. No automated research provider was used.

## Why this disease

The paper that prompted the entry, PMID:43218505, came out of the daily
high-impact journal sweep and had been deferred once for want of PMC full text.
It opened as green open access on 23 December 2026 and was taken up then. The
disease had no entry here, which puts it in the top tier of the ranking, and the
combined-OXPHOS series already carries types 1 to 48 and 51 to 60, so 49 was a
hole in a well-populated neighbourhood.

## Searches

1. **Journal window.** The eleven target journals by entry date, 21 to 23
   December 2026: 18 records, of which 8 were new to the ledger. All 8 titles
   read; all 8 logged. None displaced this paper.
2. **Deferred re-check.** Seven previously deferred candidates re-checked for
   PMC availability by `esummary`. Two had opened: PMID:43218505 (this disease)
   and PMID:43218546 (PASS syndrome, curated in the same batch). Five had not.
3. **`Bartsakoulia M[au] AND (MIEF2 OR MID49 OR mitochondrial myopathy)`** — 2
   hits, both titles read. This found the founding case report, PMID:29361167,
   which the 2026 paper cites as reference 6 and compares itself with
   throughout. The author search was used because the 2026 paper names the
   author in prose.
4. **`MIEF2[tiab] OR MID49[tiab]`** — 94 hits. Narrowed in search 5 rather than
   screened whole; the count alone is recorded, and nothing was concluded from
   it.
5. **`(MIEF2[tiab] OR MID49[tiab]) AND (patient* OR case* OR variant* OR
   mutation* OR myopathy OR deficiency)`** — 37 hits, every title read. Exactly
   two are reports of germline MIEF2 variants in humans: PMID:43218505 and
   PMID:29361167. The remaining 35 are cancer biology (MIEF2 over-expression in
   ovarian, breast and renal tumours), cardiology, mitochondrial cell biology
   and structural work on the DRP1 adaptors. This is the search behind the
   entry's statement that the literature on the disease is three patients in two
   papers.
6. **Repository grep.** `grep -rl "MIEF2\|MID49" kb/ stubs/` returned only gene
   ingest tables and unrelated hypothesis artefacts, no disorder entry and no
   curation stub.
7. **Ontology lookups.** MONDO:0033569, hgnc:17920, and the HP, GO and UBERON
   terms used in the entry, checked against OLS or the repository's term caches.

## What was found and cited

- **PMID:43218505** (Orphanet J Rare Dis 2026, PMC13891178, full text). The
  second and third patients: two Romanian siblings homozygous for c.540dupG
  p.Pro181Alafs*51. Source for the clinical picture, the biochemistry, the
  allele, the proposed mechanism and the treatment position.
- **PMID:29361167** (Hum Mol Genet 2018, PMC6159537, full text). The founding
  patient, homozygous for c.274C>T p.Gln92*. Source for every functional
  measurement the entry carries, and the first version of the entry used only
  part of it. In **skeletal muscle**: MFN2 and OPA1 significantly raised, DRP1
  significantly reduced, MID51 significantly raised, combined complex I and IV
  deficiency, ragged-red and COX-negative fibres, raised mtDNA copy number, and
  the residual MID49 band the authors themselves say may be MID51. In
  **fibroblasts**: MID49 significantly depleted, elongated mitochondria, higher
  fusion frequency, aberrant cristae, **oxidative performance not compromised**,
  and a rescue experiment in which restoring MID49 recovered morphology and
  dynamics. Also the measured treatment response, walking range about 200 metres
  rising to 800, with weekly physiotherapy throughout and CK varying between 377
  and 1996 U/l.

  Also the severe reduction of MIEF2 mRNA in those fibroblasts, which the
  authors attribute to nonsense-mediated decay and which argues that p.Gln92* is
  a near-complete loss whatever the residual immunoblot band is.

## Leads not taken

- **The MiD49 crystal structure**, PMID:25581164, analyses the protein as a DRP1
  receptor and would be the primary source for which C-terminal surfaces the
  frameshift removes. It would also bear on whether the antibodies used in 2018
  can distinguish MID49 from MID51. The entry instead attributes that reading to the 2026
  report, which is where it was read, and grades it indirect and computational.
  Going to the structure paper is a follow-up.
- **The DRP1 adaptor literature** (PMID:27076521 on the cooperative and
  independent roles of MFF, MiD49 and MiD51; PMID:29899447 on receptor binding
  and constriction) would deepen the molecular node. It is background rather
  than disease evidence, and the entry says only what its two cited papers say.
- **Animal models.** No `animal_models` section. The MIEF2 searches surfaced no
  Mief2 knockout mouse or other whole-organism model of the gene, and neither
  cited paper names one. This is recorded as an absence that was searched for,
  not assumed.
- **ClinGen.** `cache/clingen/gene_validity.csv` holds no MIEF2 row and no
  MONDO:0033569 row, so there is no `gene_disease_validity` record to cite.
- **The paralogue MIEF1/MID51** has its own disease in this knowledge base,
  `Optic_Atrophy_14`: heterozygous missense variants causing a late-onset optic
  neuropathy, which is dominant and confined to the optic nerve where this
  disease is recessive, and no optic neuropathy has been reported in it: the
  founding patient's eye examination was normal and the proband's fundus
  examination was too. The eye itself is not spared, since both siblings have
  nystagmus. The entry's notes now carry that contrast. Reading
  across to that entry's own sources was not attempted.

## Honest limits

- Three patients from two families is the whole clinical literature. Every
  frequency in the entry is a count out of three expressed in the schema's
  bands, and the entry's own notes say so.
- The founding paper supplies all the functional work and the later paper none,
  so the mechanism rests on one patient's cells and the clinical breadth on the
  other two patients. Where the later report infers rather than measures, the
  entry grades the evidence indirect.
- The two tissues disagree, and the entry says so rather than averaging them.
  The enzyme defect was found in muscle; the patient's fibroblasts were
  hyperfused with aberrant cristae and respired normally. So hyperfusion is not
  by itself sufficient for the combined deficiency, at least not in fibroblasts.
- The residual MID49 band in p.Gln92* muscle may be MID51. Everything the
  literature offers about one allele being a more complete loss than the other
  rests on that band, and its own authors will not vouch for it.
- Term validation could not be run locally: MIEF2 is absent from this
  repository's HGNC cache and the ontology database host is blocked from this
  environment. hgnc:17920 was checked against OLS by hand.
