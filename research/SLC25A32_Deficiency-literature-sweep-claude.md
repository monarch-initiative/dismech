---
provider: claude
model: claude-opus-5
harness: dismech curation-thread literature sweep (targeted PubMed E-utilities searches)
cached: false
generated: '2027-01-01T12:00:00Z'
template_variables:
  disease_name: SLC25A32 Deficiency
  mondo_id: MONDO:0014795
  category: Mendelian
verification:
  searches_run: 8
  primary_papers_found: 11
  new_references_added: 11
note: >
  Provenance record for the SLC25A32 deficiency curation. No deep-research
  provider can be run from this environment, so this is a targeted PubMed
  sweep by the curating agent. Every claim below was read in a cached
  references_cache/ file; where only the abstract was reachable, that is said
  in the entry for that paper. The authoritative, snippet-validated evidence is
  in kb/disorders/SLC25A32_Deficiency.yaml. Do not import a claim from this
  file without re-verifying the snippet against the cached source.
---

# SLC25A32 deficiency: literature sweep

**MONDO:** MONDO:0014795 (`exercise intolerance, riboflavin-responsive`) |
**OMIM:** 616839 | **Gene:** SLC25A32 (`hgnc:29683`)

## Searches run

PubMed E-utilities, 2027-01-01, all fields unless stated:

1. `SLC25A32` — 40 records
2. `SLC25A32[Title]` — 10 records
3. `SLC25A32 deficiency` — 13 records
4. `riboflavin-responsive exercise intolerance` — 13 records
5. `mitochondrial folate transporter MFT SLC25A32` — 6 records
6. `SLC25A32 FAD transport` — 10 records
7. `SLC25A32 neural tube defect` — 6 records
8. `mitochondrial FAD transporter deficiency riboflavin` — 30 records

Of the union, 11 papers bear on this disease; the rest are cancer-biology,
livestock-genomics or folate-SNP association work that names the gene without
bearing on the disorder.

## What the name should be

The MONDO label is a phenotype, and it is narrower than the disease. Three
of the five reported patients — the three homozygous for p.Gly91Val, in two
unrelated families — presented with hypoketotic hypoglycaemia and **no**
neuromuscular phenotype at all (PMID:34764427), so two of the four reported
families do not have the feature the label names. The second patient does
have exercise intolerance, but as one item in a severe neuromuscular syndrome
of early-onset ataxia, myoclonus, dysarthria and weakness (PMID:28443623), so
the label is a poor description of his illness as well. An entry named for
exercise intolerance would misdescribe three of the four families.
`SLC25A32 deficiency` is the term the literature uses for the disease as a
whole — it is the title phrase of PMID:34764427 — so the entry takes that
name and keeps the MONDO label and `mitochondrial FAD transporter deficiency`
as synonyms.

## The gene and its product

SLC25A32 was cloned as the **mitochondrial folate transporter** (MFT) and is
still named that in the folate literature. PMID:16165386 identified it, by
functional complementation of an `FLX1`-mutant *Saccharomyces cerevisiae*
strain, as the human **mitochondrial FAD transporter**, and proposed that its
mutation would produce a MADD-like phenotype — which is what was later found.
PMID:21768094 mapped the residues lining the transport cavity that coordinate
tetrahydrofolate; the tryptophan at position 142 that defines this subfamily
is one of them, and the W142D substitution was incompatible with cell
survival. That residue is the one mutated to a stop codon in the index
patient.

**Which substrate matters for the disease is a settled question in one
direction and an open one in the other.** Two independent lines say the
disease is a FAD-transport disease, not a folate-transport disease:

- In the knock-in mice (PMID:35727412), *none* of the Slc25a32 mutations
  hindered mitochondrial folate uptake, while FAD uptake was specifically
  blocked, and flavoenzyme deficiency tracked with the degree of dysfunction.
- In cancer cells (PMID:32166001), knock-down did not alter the
  mitochondrial/cytosolic folate flux measured by deuterated-serine tracing,
  and extracellular formate did not rescue proliferation; the defect was at
  complex II, with ROS induction and glutathione depletion, and riboflavin
  rescued both maximal respiration and proliferation.

The folate arm is not thereby abolished — the null mouse does disturb
one-carbon metabolism — but it does so *downstream*, through a damaged
glycine cleavage system rather than through failed folate import.

## Reported patients

| Report | Patients | Genotype | Presentation |
|---|---|---|---|
| PMID:26933868 (2016) | 1, aged 14 | c.425G>A p.Trp142* / c.440G>A p.Arg147His | Recurrent exercise intolerance; MADD-like acylcarnitines; ETFA/ETFB/ETFDH negative |
| PMID:28443623 (2017) | 1, aged 51, consanguineous | homozygous c.-264_31delinsCTCACAAATGCTCA | Early-onset ataxia, myoclonus, dysarthria, weakness, exercise intolerance |
| PMID:34764427 (2022) | 3, two unrelated families | homozygous c.272G>T p.Gly91Val | Hypoketotic hypoglycaemia, MADD-like acylcarnitines, **no** neuromuscular features |
| PMID:35727412 (2022) | 1 (the mice mimic their variants) | Y174C / K235R | Not described in the abstract; abstract only |
| PMID:29666258 (2018) | 1 | biallelic loss of function | Cranial neural tube defect, found in a parallel human NTD study |

Every patient in whom it was tried improved on oral riboflavin. That is five
patients in four families across the three clinical reports, plus the sixth
patient whose two alleles are known only from the knock-in study, so this
disease is known from single reports rather than from a series, and almost
every frequency statement in the entry has to be a count rather than a rate.

**A nuance in the index report worth carrying.** PMID:26933868 describes the
patient as having *haploinsufficiency*: at cDNA level the missense variant
appeared homozygous and the nonsense allele's transcript was not found, which
the authors attribute to nonsense-mediated decay. So the functional state is
one expressed mutant allele rather than two, and their fibroblast result is
described as a modest effect.

## Biochemistry and what is measurable

- MADD-like acylcarnitine profile with ETFA, ETFB and ETFDH negative is the
  recurring diagnostic route: it is what prompted sequencing in PMID:26933868
  and PMID:34764427 alike.
- Faint succinate dehydrogenase staining on muscle biopsy (PMID:26933868).
- Reduced complex II activity in muscle and decreased ATP production in
  fibroblasts (PMID:28443623).
- Impaired fatty-acid-oxidation flux in lymphocytes (PMID:26933868, reported
  as data not shown).

## Animal and cell models

- **Knock-in mice** (PMID:35727412): `Slc25a32K235R/K235R` and
  `Slc25a32Y174C/K235R` show mild motor impairment and reproduce the patient's
  biochemistry. `Slc25a32-/-` dies in utero with neural tube defects.
- **Gene-trap mouse** (PMID:29666258): `Slc25a32gt/gt` embryos die in utero
  with 100% penetrant cranial NTDs that 5-methyltetrahydrofolate does **not**
  prevent and formate does (78% of knockouts completed neural tube closure).
- **Yeast** (PMID:16165386, PMID:26933868): `FLX1`-mutant *S. cerevisiae* is
  complemented by human SLC25A32; introducing the patient missense into FLX1
  produced a severe growth defect rescued by wild-type FLX1 and by SLC25A32.
- **Cancer cell lines** (PMID:32166001): knock-down and CRISPR knock-out,
  with the complex II / ROS / riboflavin-rescue result above. This is a
  tumour-biology paper and its cells are not a disease model, but the
  mechanism it establishes is the same one.

## What nobody has shown

- **No human evidence links SLC25A32 to neural tube defects beyond one
  case.** PMID:29666258 reports a single cranial NTD patient with biallelic
  loss of function; PMID:28948692 sequenced 348 myelomeningocele subjects and
  found **no** new variants in SLC25A32. The entry should record both.
- No treatment other than riboflavin has been reported, and no dose-finding
  or controlled study exists — every response is a single-patient
  observation.
- Whether the three hypoglycaemia patients will later develop neuromuscular
  features is not known; PMID:34764427 reports them as the first without that
  phenotype, not as a distinct disease.
- No GeneReviews chapter covers this disease; `cache/bookshelf/` holds no
  chapter naming SLC25A32 or riboflavin-responsive exercise intolerance.
- Orphanet has no record of it in the committed Orphadata snapshot, so this
  entry has no annotation-frequency table to draw on, unlike most Mendelian
  entries here.

## Adjacent, cited for the differential only

- PMID:33279678 reviews the eight genes whose defects produce a MADD or
  MADD-like phenotype: ETFA, ETFB, ETFDH, FLAD1, SLC25A32 and SLC52A1-3.
- PMID:38941880 sequenced 28 Australian patients with a clinical and
  biochemical diagnosis of glutaric aciduria type II and found damaging
  SLC25A32 variants at a higher frequency than expected, but **monoallelic**,
  alongside a striking sertraline exposure in the adult patients. This is a
  modifier and confounder finding, not a second disease mechanism, and the
  entry should not read it as one.

## The folate arm reaches one-carbon metabolism in both mouse genotypes

The knock-in paper's result is usually summarised as "folate uptake is
intact, FAD uptake is blocked", and that is what decides the entry's
pathograph. But the same abstract reports that the patient-variant mice —
`K235R/K235R` and `Y174C/K235R` — had no glycine accumulation, accumulated
dimethylglycine instead, were formate deficient, and "suffered from the
absence of all folate intermediates in mitochondria". So one-carbon
metabolism is disturbed in those mice too, by a route that is not the null's
damaged glycine cleavage system and is not a failure of folate import either.
Both mouse genotypes therefore place the folate consequences downstream of
the FAD deficit rather than outside it, and an entry that mentions the
one-carbon disturbance only for the null understates how general it is.

## Caveats on this sweep

- PMID:35727412 was reachable only as its abstract, so the knock-in mouse
  detail in the entry is limited to what the abstract states.
- The acylcarnitine species and the riboflavin doses are in the full texts of
  the patient reports; where a figure is not in the cached text, the entry
  says so rather than naming one.
- Searches were run on 2027-01-01. A paper published after that date is not
  in this sweep.
