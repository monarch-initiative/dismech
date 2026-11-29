---
provider: claude
model: claude-opus-5-5
cached: false
start_time: '2026-11-29T03:30:00Z'
end_time: '2026-11-29T04:30:00Z'
duration_seconds: 3600
template_file: templates/disease_pathophysiology_research.md
template_variables:
  disease_name: Nephrolithiasis
  mondo_id: MONDO:0008171
  category: Complex
provider_config:
  timeout: null
  max_retries: 3
  parameters:
    allowed_domains:
    - pubmed.ncbi.nlm.nih.gov
    temperature: 0.1
citation_count: 33
---

## Question

# Disease Pathophysiology Research — Nephrolithiasis (MONDO:0008171)

Focus: content-completeness sweep for the dismech entry created in PR #19297.
The entry was first curated from the Petrovska et al. Exomiser preprint and the
kidney-stone genetics literature, so it covered urinary biochemistry, monogenic
forms and recurrence prevention well, but not clinical presentation, acute and
urological treatment, environmental drivers or diagnostic work-up. The PR
review blocked on those gaps and on the absence of a research report.

Method: PubMed E-utilities searches (`esearch` + `esummary`), one or two
queries per dimension, with every PMID, title, journal and year read back from
the NCBI record rather than recalled. Abstracts were then cached with
`just fetch-reference` and read. Numbers quoted below come from those
abstracts.

**Standing caveat.** Everything here is a lead. No statement below may be
copied into a YAML `snippet:`. A PMID used for curation must first be cached
and its quote verified with `just count-verified-snippets`.

---

## 1. Genetic architecture (already in the entry)

| Finding | PMID |
|---|---|
| Twin heritability 46% (women) and 57% (men), 7,053 same-sex pairs | 30993229 |
| Mendelian disease in 2.9% of 787 unselected adult stone formers; monoallelic predisposing LP/P variants in 8.1% vs 1.8% of non-formers | 38544324 |
| Swiss Kidney Stone Cohort (701 formers, 200 CT-confirmed non-formers): strong genetic risk factors in 6.8%; heterozygous SLC34A3 causes hyperphosphaturia; monoallelic SLC7A9 is an intermediate risk factor; monoallelic SLC34A1, SLC9A3R1 and CYP24A1 not supported | 41766659 |
| Monoallelic damaging SLC34A3 variants in 5% of cases vs 1.6% of controls (100,000 Genomes Project, replicated) | 37414395 |
| SLC34A1/SLC34A3 carriers: heterozygotes show an attenuated version of the biallelic biochemistry | 39461557 |
| ABCC6 heterozygotes with recurrent stones (case series) | 41908612 |
| ABCC6 nominated by Exomiser and supported by gene-level enrichment in SKSC and UK Biobank (preprint) | DOI:10.64898/2026.11.20.26368494 |

The preprint's body text (OR 8.9 for LP/P ABCC6 variants; UK Biobank variant
associations) is not quotable from the cached PDF extraction because of broken
word spacing; only its abstract verifies.

## 2. Clinical presentation and complications

- **Renal colic, loin pain, haematuria.** The Nature Reviews Disease Primer
  (PMID:27188687) lists reno-ureteral colic as the typical presentation, with
  gross haematuria, vomiting and fever as associated features. Flank pain
  (HP:0030157) and haematuria (HP:0000790) bind cleanly.
- **Obstruction.** The Cochrane ESWL-vs-ureteroscopy review (PMID:22592707)
  states in its background that ureteral stones frequently cause renal colic and
  can lead to obstructive uropathy if untreated. Ultrasound detects the
  resulting pyeloureteric dilation (PMID:27188687). Hydronephrosis (HP:0000126)
  is the phenotype.
- **CKD.** A nationwide Taiwanese cohort (PMID:32698782) found stone formers
  1.82 times more likely to develop CKD than controls. PMID:27188687 attributes
  part of this to stone complications (pyelonephritis, obstructive nephropathy)
  and urological treatment.
- **Infection (struvite) stones.** PMID:9873215: struvite is 2-3% of analysed
  stones but carries the worst complications (sepsis, renal loss), and is formed
  by urease from urea-splitting bacteria, usually Proteus. HP:0030035 Struvite
  nephrolithiasis exists.
- **Uric acid stones.** PMID:21992452: in diabetes, obesity, hypertension and
  insulin resistance, uric acid crystallizes because the urine is persistently
  acidic, not because of hyperuricosuria; insulin resistance lowers renal
  ammoniagenesis. HP:0000791 Uric acid nephrolithiasis.

## 3. Environmental and metabolic drivers

| Driver | Evidence | PMID |
|---|---|---|
| Low urine volume | Stone formers have lower baseline urine volume than controls; high water intake halves 5-year recurrence (12/99 vs 27/100), RCT | 8583588 |
| High ambient temperature | Time series in five US cities: cumulative RR 1.36-1.47 for 30 °C vs 10 °C in four of five cities | 25009122 |
| Dietary salt and animal protein | 5-year RCT, 120 hypercalciuric men: normal-calcium, low-animal-protein, low-salt diet RR 0.49 for recurrence vs low-calcium diet; urinary oxalate fell on the former and rose on the latter | 11784873 |
| Obesity and weight gain | Three cohorts, 4,827 incident stones: RR 1.44-1.92 for highest vs lowest weight category | 15671430 |
| Diabetes | RR of prevalent stones 1.31-1.67; incident stones raised in women | 16105055 |
| Metabolic syndrome | NHANES III: 4 or more traits roughly double the odds of a stone history | 18436084 |

ECTO coverage: `exposure to high temperature environment` (ECTO:1000007) and
`exposure to sodium chloride via ingestion` (ECTO:0900473) exist. Searches for
low fluid intake (`l~fluid`, `l~dehydration`, `l~water via ingestion`) return
only positive water-ingestion exposures, and `l~protein` / `l~meat` return only
meat-specific terms, so low fluid intake and animal-protein intake have no ECTO
term that matches the claim.

## 4. Treatment

**Acute / urological (absent from the first version):**

| Intervention | Evidence | PMID |
|---|---|---|
| Tamsulosin medical expulsive therapy | Meta-analysis of 56 RCTs, 9,395 patients: stone expulsion RR 1.44; benefit concentrated in stones > 5 mm. The abstract notes conflicting large RCTs. | 30694932 |
| SUSPEND (tamsulosin/nifedipine vs placebo) | Large null multicentre RCT; cited in the MA. Not cached in this sweep (fetch timed out), so not curated. | 26244520 |
| Ureteroscopy vs ESWL (ureteral stones) | Cochrane: ureteroscopy achieves a greater stone-free state, with more complications and longer stay | 22592707 |
| ESWL vs PCNL / RIRS (kidney stones) | Cochrane: ESWL less effective than PCNL, not significantly different from RIRS; small low-quality trials | 25418417 |
| AUA surgical guideline 2026 | Choice of modality by patient, anatomy and stone factors | 41263323 |

**Prevention (already partly in the entry):**

| Intervention | Evidence | PMID |
|---|---|---|
| High fluid intake | RCT, above | 8583588 |
| Normal-calcium, low-salt, low-animal-protein diet | RCT, above | 11784873 |
| Allopurinol for hyperuricosuric calcium oxalate stones | Double-blind RCT, 60 patients: longer time to recurrence, 0.12 vs 0.26 events per patient-year | 3534570 |
| Thiazides, citrate | Review and AUA guideline | 27188687, 24857648 |

## 5. Diagnosis

- **Imaging.** Non-contrast CT has replaced intravenous urography because of its
  sensitivity and specificity for ureteral stones of any composition; ultrasound
  has sensitivity 70% and specificity 94% for renal stones (PMID:27188687).
- **Stone composition.** Infrared spectroscopy or X-ray diffraction are
  preferred over chemical methods; composition is diagnostic in non-calcium
  stone formers (PMID:27188687).
- **Metabolic evaluation.** AUA guideline (PMID:24857648) recommends a screening
  evaluation for all stone formers and metabolic testing, including 24-hour
  urine, in selected high-risk patients. The 24-hour urine is how the entry's
  urinary trigger nodes (calcium, oxalate, citrate, phosphate, cystine, volume,
  pH) are measured.

## 6. Gaps left open

- Primary hyperparathyroidism and distal renal tubular acidosis are major
  secondary causes; both have their own dismech entries and could be pointer
  rows in a later pass.
- Medullary sponge kidney and enteric hyperoxaluria (bowel resection,
  bariatric surgery) are not modelled.
- No randomized evidence for any treatment aimed at the pyrophosphate branch;
  PMID:29991491 proposes PPi administration as a hypothesis only.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 8 |
| Resolved | 8 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| References weighed for topical relevance | 8 |
| On topic | 5 |
| Off topic | 0 |

All extracted references resolved successfully.
