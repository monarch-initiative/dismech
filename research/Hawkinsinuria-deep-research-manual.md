---
provider: manual_pubmed_review
model: n/a
cached: false
start_time: '2026-12-17T11:04:56Z'
end_time: '2026-12-17T11:15:32Z'
duration_seconds: 636.0
citation_count: 20
notes: >
  No automated deep-research provider was available in this environment (no
  provider API keys were configured and the claude CLI was not signed in, so
  the claude_code provider could not run). This review was compiled by direct
  PubMed literature search: an E-utilities search for "hawkinsinuria OR
  hawkinsin" (25 records, all titles reviewed; the in-scope ones read in full
  abstract, and in open-access PMC full text for PMID:30984715,
  PMID:31342835 and PMID:42140431), a GeneReviews search (no chapter for
  hawkinsinuria or HPD), and the cached ClinGen gene-disease validity record.
  Abstracts were fetched into the reference cache earlier on the same day by
  an interrupted attempt and were re-read and re-checked against a fresh
  PubMed search in this session. Two historical reports (PMID:719903,
  PMID:7278885) have no abstract in PubMed and are cited by title only.
  ClinicalTrials.gov was not searched; no trial for hawkinsinuria is mentioned
  in any retrieved paper.
---

## Question

Provide a disease-level review of hawkinsinuria (MONDO:0007700; OMIM 140350;
Orphanet 2118) suitable for dismech curation: disease framing and lump/split
against tyrosinemia type III, genetics (alleles, inheritance, penetrance,
gene-disease validity), mechanism, phenotypes with frequencies, subtypes,
diagnosis and biomarkers, epidemiology, treatment, and natural history.

## Output

# Hawkinsinuria

## 1. Disease framing, nomenclature and lump/split

Hawkinsinuria is a rare inborn error of tyrosine catabolism named after the
unusual sulfur amino acid hawkinsin,
(2-L-cystein-S-yl-1,4-dihydroxycyclohex-5-en-1-yl)acetic acid, which affected
people excrete in urine. The compound was isolated in 1977 from a girl with
"prolonged transient tyrosinemia" and from her mother, and the authors
postulated that both were heterozygous for a defect of the
4-hydroxyphenylpyruvate hydroxylase system that could not rearrange the
reaction intermediate to homogentisate [PMID:858207]. The index child had been
described in 1975 as a new form of transient tyrosinemia presenting with
severe metabolic acidosis on weaning [PMID:1130176].

HPD, encoding 4-hydroxyphenylpyruvate dioxygenase (HPPD), causes two
different diseases. Biallelic loss-of-function alleles cause autosomal
recessive tyrosinemia type III; particular heterozygous missense alleles cause
autosomal dominant hawkinsinuria [PMID:11073718; PMID:17560158;
PMID:32109208]. The two are distinct MONDO, OMIM and Orphanet entities, with
different inheritance and a different mechanism (loss of enzyme output versus
an enzyme that still turns over substrate but releases a reactive
intermediate). Hawkinsinuria is therefore curated as its own disease and is
not a subtype of tyrosinemia type III. The enzyme-deficiency synonyms that
MONDO carries for this term ("4-HPPD deficiency", "4-hydroxyphenylpyruvic acid
dioxygenase deficiency", "4-alpha-hydroxyphenylpyruvate hydroxylase
deficiency") describe tyrosinemia type III at least as well and are ambiguous.

A compound heterozygote with one hawkinsinuria allele (N241S) and one
tyrosinemia type III allele (I335M) in trans had hawkinsinuria biochemically,
not tyrosinemia type III [PMID:17560158].

## 2. Etiology and genetics

- **Gene.** HPD (HGNC:5147), 12q24 [PMID:30984715].
- **Inheritance.** Autosomal dominant. The original family was mother and
  daughter [PMID:858207]; a dominantly inherited defect was reported in an
  Australian family in 1981 [PMID:7278885]; one of two US families showed
  clear autosomal dominant inheritance [PMID:1519651]; an asymptomatic mother
  of an adult proband was diagnosed on family screening [PMID:40789710].
- **Alleles.**
  - p.Ala33Thr (A33T, c.97G>A): heterozygous in the two unrelated patients in
    whom HPD was first sequenced [PMID:11073718]; also found in two Greek
    newborns from screening (one carrying V212M as well) [PMID:26226126], in
    an Egyptian-Lebanese preterm infant [PMID:30984715], and in a Mexican
    newborn on a cis A33T-V212M allele inherited from a mother who was
    homozygous for A33T and clinically unremarkable [PMID:31342835]. The
    Mexican review notes that A33T "has been described as benign" while
    proposing it yields a partially effective enzyme [PMID:31342835]. That the
    mother was A33T-homozygous and asymptomatic is a signal that A33T alone
    may not be sufficient; the review does not resolve this.
  - p.Asn241Ser (N241S): novel hawkinsinuria allele in an Indian infant, in
    trans with I335M [PMID:17560158].
  - p.Val212Met (V212M): reported with A33T in Greek and Mexican cases
    [PMID:26226126; PMID:31342835].
  - Heterozygous c.460G>A and c.248delG were reported in two screen-positive
    newborns with elevated tyrosine; the authors concluded HPD "may not be a
    strictly autosomal recessive pathogenic gene" [PMID:32109208]. These are
    not clearly hawkinsinuria (no hawkinsin reported in the abstract).
- **Gene-disease validity.** The ClinGen Aminoacidopathy GCEP classifies HPD
  and autosomal dominant hawkinsinuria as **Limited** (2023-11-17, SOP9)
  [CGGV:assertion_6819b0ea-9f21-4f91-ae92-133d97fcf87b-2023-11-17T170000.000Z].
  The relationship should not be recorded as Definitive/Strong causation.

## 3. Mechanism

- HPPD is an Fe(II)/O2-dependent enzyme that converts 4-hydroxyphenylpyruvate
  to homogentisate in a multistep reaction (decarboxylation, oxidation,
  aromatic ring hydroxylation with side-chain migration); an arene-oxide
  (benzene oxide) intermediate has long been proposed and was supported by an
  oxepinone product from an engineered bacterial HPD [PMID:14730970].
- **Hypothesis for hawkinsin.** The mutant enzyme performs decarboxylation
  and oxidation but not the final rearrangement; the reactive epoxide is
  released and reacts with glutathione (giving hawkinsin) or with water
  (giving cis- and trans-4-hydroxycyclohexylacetic acid, 4-HCAA)
  [PMID:30984715; PMID:858207; PMID:701419]. Older patients excrete more
  4-HCAA, interpreted as maturing detoxification [PMID:1519651;
  PMID:10412819; PMID:30984715].
- **N241S is an uncoupled, highly active enzyme.** The equivalent mutation in
  Streptomyces avermitilis (N245S) and rat (N241S) HPPD forms quinolacetic
  acid instead of homogentisate; the variant is highly active, which explains
  dominance; quinolacetic acid reacts with cellular thiols by Michael
  addition to form an oxidized hawkinsin [PMID:20677779]. The 2026 human
  enzyme study confirmed that N241S undergoes an uncoupled reaction, releasing
  an oxepinone that adds cysteine, with catalytic efficiency higher than wild
  type [PMID:42140431].
- **A33T** reduces soluble expression (about 80% in E. coli; no detectable
  soluble protein in HEK293T), thermal stability and catalytic efficiency
  about 2-fold, but the purified enzyme still couples to homogentisate
  [PMID:42140431]. So the mechanism of A33T-associated disease is less clear
  than for N241S.
- **Glutathione depletion.** Pyroglutamic acid (5-oxoproline) in an acidotic
  infant was interpreted as lowered glutathione [PMID:6619234]; massive
  pyroglutamic aciduria and a dramatic response to N-acetyl-L-cysteine
  support glutathione depletion as a key pathogenic step [PMID:27488560].
  Quinolacetic acid was found in the acidotic infant as a by-product of the
  partially defective enzyme [PMID:6619234].
- The link from glutathione depletion to metabolic acidosis is via
  5-oxoprolinuria (a known cause of high anion gap acidosis in glutathione
  cycle disorders); the hawkinsinuria papers state the association but not
  the full biochemistry.

## 4. Phenotypes (case-report level; no cohort denominators)

About ten patients had been reported by 2020 (table of nine prior patients
plus the index case) [PMID:31342835]. Frequencies below are counts from that
table, not population frequencies.

- Hawkinsin in urine: in every reported patient, lifelong
  [PMID:11073718; PMID:31342835].
- Metabolic acidosis: 6/10 (all clinically ascertained cases; none of the four
  screen-detected or neonatal cases) [PMID:31342835]; "chronic metabolic
  acidosis" [PMID:10412819]; renal tubular acidosis in one patient
  [PMID:10412819].
- Failure to thrive: chief complaint in 5/10, typically at weaning, onset
  around 18 weeks [PMID:31342835; PMID:1130176; PMID:1519651;
  PMID:27488560]; severe growth retardation [PMID:10412819].
- Hypertyrosinemia, tyrosyluria and 4-hydroxyphenylpyruvic aciduria: mild to
  high plasma tyrosine; newborn-screening elevated tyrosine
  [PMID:1130176; PMID:26226126; PMID:30984715; PMID:31342835].
- Pyroglutamic (5-oxoprolin-)uria and quinolacetic aciduria in infancy
  [PMID:6619234; PMID:1519651; PMID:27488560].
- 4-HCAA in urine, increasing with age [PMID:1519651; PMID:701419].
- Vomiting and diarrhea [PMID:31342835; PMID:20677779].
- Fine and sparse hair, pallor, swimming-pool odour, pretibial/pedal edema,
  anemia, hepatomegaly, mild developmental delay (less reported)
  [PMID:31342835].
- Hypoglycemia, hypophosphatemia, combined hyperlipidemia, anemia in twins
  [PMID:27488560].
- Hepatopathy (unclear) [PMID:10412819]; conjugated (direct)
  hyperbilirubinemia in a preterm A33T infant, which the authors contrasted
  with the usual unaffected liver [PMID:30984715].
- Childhood developmental delay and dyspraxia in an adult-diagnosed proband
  [PMID:40789710].
- Normal liver function tests and brain MRI to 1 year in two screen-detected
  Greek infants on diet [PMID:26226126].

## 5. Subtypes

No subtypes are defined. Allelic heterogeneity (A33T, N241S, V212M) exists
but no allele-specific clinical subtype is named.

## 6. Diagnosis and biomarkers

- Urine organic acid or amino acid analysis for hawkinsin; electropherogram
  staining for sulfur compounds [PMID:1519651]; GC-MS of hawkinsin and 4-HCAA
  [PMID:701419]. External quality assurance detection of hawkinsinuria in
  urine samples improved from 62% (2010) to 88% (2014) [PMID:27146437].
- Newborn screening by tandem mass spectrometry detects elevated tyrosine
  without succinylacetone [PMID:26226126; PMID:31342835; PMID:32109208].
- HPD sequencing confirms the etiology [PMID:31342835].
- Differential: tyrosinemia types I-III, transient tyrosinemia, galactosemia,
  fructose intolerance [PMID:10412819; PMID:31342835].

## 7. Epidemiology

Ultra-rare: about ten reported patients worldwide by 2020 [PMID:31342835];
two among 92,519 newborns screened in Greece [PMID:26226126]. The dominant
pattern sits oddly with the paucity of reports and suggests under-diagnosis
[PMID:20677779].

## 8. Treatment and management

- Low-protein / low-tyrosine and low-phenylalanine diet in infancy; growth
  required normal protein with reduced phenylalanine and tyrosine
  [PMID:1130176]; diet in screen-detected newborns [PMID:26226126]; proposed
  guideline: breast milk plus ascorbic acid, then low-tyrosine diet if
  tyrosinemia persists, targets tyrosine 200-400 and phenylalanine 35-120
  umol/L [PMID:31342835].
- Ascorbic acid supplementation (0.5-2 g/day proposed) [PMID:31342835].
- N-acetyl-L-cysteine restored normal growth and normalized or improved most
  biochemical parameters in twins [PMID:27488560].
- Nitisinone (NTBC) inhibits the N241S variant in vitro and is proposed as a
  potential therapy; there is no human report [PMID:20677779; PMID:42140431].
- Conservative monitoring in adults [PMID:40789710].
- No clinical trials.

## 9. Natural history

Symptoms (acidosis, failure to thrive) are confined to infancy and resolve
around the first year, while hawkinsin excretion persists for life
[PMID:11073718; PMID:1519651; PMID:27488560; PMID:1130176]. Adults are usually
asymptomatic; one adult presented with childhood developmental delay and
dyspraxia [PMID:40789710]. Mental development was normal in the index child
[PMID:1130176].

## 10. Open questions

- Is heterozygous A33T sufficient to cause disease (benign classification,
  asymptomatic A33T homozygous mother) or is it a marker of a second allele?
- How does the A33T enzyme, which still couples in vitro, generate hawkinsin?
- Does NTBC or NAC treatment change outcomes beyond case reports?

## References

- PMID:858207 Niederwieser 1977, hawkinsin identification.
- PMID:1130176 Danks 1975, prolonged transient tyrosinemia with acidosis.
- PMID:701419 Niederwieser 1978, hawkinsin and 4-HCAA.
- PMID:719903 Niederwieser 1978, 4-HCAA excretion in a family (title only).
- PMID:7278885 Wilcken 1981, dominantly inherited defect (title only).
- PMID:6619234 Hocart 1983, quinolacetic and pyroglutamic acids.
- PMID:1519651 Borden 1992, two US families.
- PMID:10412819 Lehnert 1999, long-term follow-up.
- PMID:11073718 Tomoeda 2000, HPD A33T in hawkinsinuria.
- PMID:14730970 Gunsior 2004, benzene-oxide intermediate in HPD.
- PMID:17560158 Item 2007, N241S/I335M compound heterozygote.
- PMID:20677779 Brownlee 2010, N241S product analysis and NTBC inhibition.
- PMID:26226126 Thodi 2016, Greek newborns.
- PMID:27146437 Peters 2016, organic acid quality assurance.
- PMID:27488560 Gomez-Ospina 2016, NAC response.
- PMID:30984715 Hawkinsinuria with direct hyperbilirubinemia 2019.
- PMID:31342835 Cruz-Camino 2020, Mexican case and guidelines.
- PMID:32109208 Zhao 2020, heterozygous HPD variants on newborn screening.
- PMID:40789710 Bassett 2025, adult diagnosis.
- PMID:42140431 HPPD missense variants structural study 2026.
- CGGV:assertion_6819b0ea-9f21-4f91-ae92-133d97fcf87b-2023-11-17T170000.000Z
  ClinGen HPD / hawkinsinuria, Limited.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 20 |
| Resolved | 20 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| References weighed for topical relevance | 20 |
| On topic | 12 |
| Off topic | 0 |

All extracted references resolved successfully.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 2 |
| Resolved | 1 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |

1 of 2 terms resolved to a current term; the rest could not be looked up either way.
