# MMRRC Strain Phenotype Research Template

## The strain

- **MMRRC stock:** {stock_id}
- **Common name:** {common_name}
- **Full strain nomenclature:** `{strain_nomenclature}`
- **Holding centre:** {holding_centre}
- **MMRRC catalogue record:** {mmrrc_url}
- **Alleles and how they were made:** {allele_notes}

## Target question

A disease knowledge base records animal models and links each one to the
mechanism nodes it informs. This strain is a distributed, orderable mouse line,
so a curator can state exactly which animals a claim is about — but only if the
literature can be tied to *this* line rather than to a family of lines sharing
its name.

Report **what has been observed in this strain, at what age, in which sex, on
which background, and with what reproducibility** — and separately, **what has
been looked for in it and not found.**

A negative or failed result is as useful as a positive one. Report it with the
same care and the same citation.

### Citation discipline

Every claim MUST cite a primary-literature source by PMID (or DOI) and include a
short verbatim quote from the cited paper that contains the claim. Do not
paraphrase a quote. Do not invent an identifier. If a claim rests on full text
rather than the abstract, say so. If a claim rests on a database record (MGI, the
MMRRC catalogue, a vendor datasheet) rather than on a paper, say which record and
do not present it as literature.

Where the literature is empty, write that it is empty. Do not fill a gap with a
plausible finding from a related line.

---

### 1. Is the published work actually about this stock?

This is the first question and it governs every answer after it. The same common
name is routinely applied to lines that differ in background, in transgene copy
number, in which alleles are present, or in whether a floxed allele has been
crossed to a driver.

- Which publications name this stock number, this MMRRC identifier, or this exact
  nomenclature? Quote the sentence in which they do.
- Which publications study the same allele(s) but **cannot** be shown to use this
  stock? List them separately, and say what distinguishes them — a different
  background, a different sub-line, a different donating investigator, a
  different copy number, a different driver.
- Name the originating publication for the allele, and the publication that
  describes the line as deposited, if they differ.
- Report the MGI allele identifier for each allele, and the MGI genotype or
  strain identifier for the line if one exists. Give the identifier only if you
  read it from MGI; otherwise say it was not found.

{anchors_to_avoid}

### 2. What the allele does

- For each allele: the construction (targeted deletion, knock-in, transgene,
  conditional, reporter, driver), what it removes, replaces or adds, and whether
  any selection cassette or tag remains.
- Is the allele reported to be null, hypomorphic, gain-of-function, dominant
  negative, or a reporter with no functional consequence? Quote the evidence.
- For a transgene: insertion site if known, copy number, and the promoter driving
  it. For a conditional allele: which driver lines it has been used with, and the
  reported recombination efficiency and off-target recombination in each.
- For a driver or reporter line: what it is *for*. A Cre or DTR line is a tool,
  and the phenotypes reported in it are often driver artefacts rather than models
  of anything.
- Does the allele itself carry a phenotype in the absence of any cross — Cre
  toxicity, transgene insertional disruption, reporter overexpression?

### 3. Zygosity, background and the other factors that move the result

{background_and_confounds}

Cover each of the following and say where the literature is silent:

- **Zygosity.** Which findings are homozygous, which heterozygous, which
  hemizygous for a transgene? Where the line is maintained hemizygous, what is
  the reported phenotype of homozygotes?
- **Background.** Which findings are on which background? Where a congenic and a
  mixed-background version of the same line both exist, report any published
  comparison between them, and any phenotype reported to be background-dependent.
  Name any passenger mutation or segregating variant the background carries that
  bears on the readouts (retinal degeneration alleles confounding visual and
  behavioural tasks, strain differences in seizure threshold, complement or
  immune-locus variants).
- **Sex.** Was the phenotype measured in both sexes? Report any sex difference in
  onset, magnitude or penetrance, and say when only one sex was studied.
- **Age.** Give an age or age range for every phenotype. Where a phenotype is
  progressive, give the earliest age at which it is detectable and the age at
  which it is reported as established.
- **Drift and copy-number loss.** Is there published or vendor-documented genetic
  drift, transgene silencing, or copy-number loss in this line over passages or
  between colonies? Does the literature report a change in phenotype severity
  attributed to it?
- **Husbandry and environment.** Diet, housing, handling, pathogen status,
  microbiome, breeding scheme, or anaesthesia reported to change a readout in
  this line.
- **Penetrance and variability.** Where reported, give penetrance and
  between-animal variability, and the cohort sizes behind the main findings.

### 4. The phenotype catalogue

This is the body of the report. For each distinct phenotype, give:

| field | content |
|---|---|
| phenotype | what was observed, in the paper's own words |
| readout / assay | the measurement, named specifically (not "behaviour") |
| direction | increased, decreased, unchanged, abolished, restored, or altered |
| value | the quantitative result where one is reported, with units |
| age | age or age range at measurement |
| sex | sexes studied |
| zygosity and background | as above |
| reference | PMID or DOI |
| quote | the verbatim sentence carrying the result |

Group the phenotypes by organ system or domain. Include biochemical,
histological, electrophysiological, imaging and molecular readouts, not only
organ-level or behavioural ones. Include survival and body weight where
reported.

Mark separately any phenotype that is reported **only** in a review, a
conference abstract, a vendor datasheet, or a database annotation with no
primary citation behind it.

### 5. What was looked for and not found

- Phenotypes explicitly reported as absent, unchanged, or not detected in this
  line, with the assay used and its sensitivity where stated.
- Phenotypes of the human disease that this line is reported **not** to
  reproduce.
- Published failures to replicate a phenotype previously reported in this line,
  and any stated explanation.

### 6. Interventions and rescue

- Treatments, genetic crosses, dietary or environmental manipulations tested in
  this line, and what each changed. Give the direction and the timing of
  initiation.
- Where a treatment effective in humans was tested, say whether it worked here.
  Where a treatment that worked here failed in humans, say that too.
- A rescue is a mechanistic claim about which step is load-bearing; report what
  was rescued and what was not.

### 7. Mechanism links

The knowledge base entry this strain would be curated into:

{dismech_target}

The mechanism nodes a link may target:

{candidate_nodes}

For each node, report what this strain shows that bears on it, and then propose
the link field by field using the definitions below. Where this strain bears on
no node in that list, say so rather than stretching one to fit. Where it bears
on a mechanism the list does not contain, describe the mechanism in words — do
not invent a node name.

{link_slot_definitions}

### 8. What this strain does not model

{does_not_model}

Beyond those, name what the strain structurally cannot show: compartments the
mouse lacks, human-specific biology absent from it, quantities the readouts
stand in for rather than measure, and features the organism could express that
this line simply does not. Keep those two apart — an organism that cannot have
the feature and a line that merely does not show it are different claims and are
recorded differently.

### 9. Assessment

- In one paragraph: what this strain is good evidence for, what it is weak
  evidence for, and what it is no evidence for.
- The caveats a curator must attach to any link between this strain and a
  mechanism of the disease.
- The single most important thing a curator would get wrong by reading the
  strain's common name and assuming the rest.
