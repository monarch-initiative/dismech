---
provider: manual_pubmed_review
model: n/a
cached: false
start_time: '2026-12-11T09:10:00Z'
end_time: '2026-12-11T09:50:00Z'
duration_seconds: 2400.0
citation_count: 13
notes: >
  Manual PubMed E-utilities review for the Dyschromatosis_Symmetrica_Hereditaria
  entry, done in place of a provider deep-research run. The automated providers
  could not be run from the curation environment (the claude_code provider needs
  a signed-in CLI, and the other providers need API keys that were not
  available). Searches were run against PubMed directly and every paper used in
  the entry was cached with `just fetch-reference`. Full text came only from PMC,
  because the OpenAlex and Unpaywall hosts were blocked, so papers with neither
  an abstract nor PMC full text (several short treatment letters) could not be
  quoted.
---

## Question

Summarize dyschromatosis symmetrica hereditaria (DSH; MONDO:0007483; OMIM
127400) for a dismech disease entry: inheritance, causal gene and allele
classes, skin and extracutaneous phenotypes, lesional histology, mechanism,
treatment, and the relationship to Aicardi-Goutieres syndrome 6 (AGS6), the
allelic ADAR interferonopathy.

## Searches run (PubMed, 2026-12-11)

| Query | Hits |
|---|---|
| `dyschromatosis symmetrica hereditaria[tiab]` | 168 |
| `dyschromatosis symmetrica hereditaria[tiab] AND (treatment[tiab] OR laser[tiab] OR therapy[tiab] OR sunscreen[tiab] OR camouflage[tiab])` | 10 |
| `dyschromatosis symmetrica hereditaria[tiab] AND (Aicardi-Goutieres[tiab] OR biallelic[tiab] OR compound heterozygous[tiab] OR homozygous[tiab])` | 19 |
| `dyschromatosis[tiab] AND ADAR[tiab] AND (dystonia[tiab] OR neurologic*[tiab])` | 5 |
| `genereviews[book] AND dyschromatosis[ti]` (via `just check-genereviews`) | no chapter |

## Output

### Inheritance and gene

DSH is autosomal dominant with high penetrance; sporadic cases occur
(PMID:12916015, PMID:37372478). Linkage to 1q21 and identification of
heterozygous ADAR (DSRAD/ADAR1) variants established the gene
(PMID:12916015), replicated in Chinese families (PMID:15099357). Most alleles
are nonsense, frameshift or splice variants expected to cause
haploinsufficiency (PMID:29915444); a 5' UTR variant (c.-60A>G) that lowers
ADAR1 translation in melanocytes also causes typical DSH (PMID:31926050).
Recent family studies keep adding new truncating alleles (PMID:39633902).
ClinGen classifies ADAR only for the broader ADAR-related type 1
interferonopathy, not for DSH itself.

### Skin phenotype and course

Mixed hyper- and hypopigmented macules in a reticulate pattern on the dorsal
hands and feet, starting in infancy or early childhood, stopping spreading
before adolescence and persisting for life; freckle-like facial macules are
common, and their presence correlates with more severe acral lesions
(PMID:29915444). Lesions darken in summer and with sun exposure
(PMID:37155515).

### Extracutaneous features and the AGS6 overlap

A few DSH patients have dystonia, mental deterioration and brain calcification;
two carried the heterozygous p.Gly1007Arg allele, proposed to act
dominant-negatively (PMID:29915444). The same allele causes neurological
disease with incomplete penetrance and an interferon signature in carriers
(PMID:34702576, PMID:40755772). Biallelic ADAR genotypes that cause AGS6 can
show DSH skin lesions, which were the overlooked diagnostic clue in a compound
heterozygous child with recurrent encephalopathy (PMID:30692772); a DSH-plus-AGS6
case with congenital heart disease is also reported (PMID:35832578).

### Histology and mechanism

Hypopigmented macules have fewer melanocytes with degenerative, apoptosis-like
changes; hyperpigmented macules have more basal melanin and enlarged
melanocytes with long dendrites, read as increased melanosome transfer
(PMID:29201043, PMID:37372478). Patient skin shows different KIT expression and
apoptosis between the two lesion types, and adar1 morpholino knockdown in
zebrafish disturbs melanocyte migration and polarity (PMID:38375898). The step
from reduced A-to-I editing to the patterned pigment change is unknown
(PMID:37372478, PMID:35832578).

### Treatment

No treatment is established, and recent reports call outcomes unsatisfactory
(PMID:37155515, PMID:39633902). Reported approaches, all from single cases or
small series: daily high-protection sunscreen and sun-protective clothing
(PMID:30378542, cited through PMID:37155515, which also used it), ultra-pulsed
fractional CO2 laser (PMID:25763870, cited through PMID:37155515), and punch or
flap grafting with 308 nm excimer light (PMID:23803141). The primary letters
for sunscreen, laser and grafting have no PubMed abstract and no PMC full text,
so the entry quotes the secondary account in PMID:37155515.

### Not used

- PMID:28139822 (bilateral striatal necrosis in ADAR compound heterozygotes)
  describes "freckles-like" skin changes, not DSH by name, so it was not used
  as evidence for DSH skin in biallelic carriers.
- PMID:37634201 and PMID:38646262 are about dyschromatosis universalis
  hereditaria and overlapping reticulate disorders; they informed the
  differential diagnosis only.
- PMID:39380326 (childhood SLE exome study) reports an ADAR variant without a
  DSH phenotype.

### Changes made to the entry from this review

- Added a Photoprotection treatment and a Fractional CO2 laser treatment.
- Added a knowledge gap on the lack of any effective treatment.
- Added a compound-heterozygous phenotype context on the defining skin
  phenotype (PMID:30692772).
