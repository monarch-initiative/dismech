# Gene-family gap review: family genes the knowledge base did not name

Written 2026-12-03. The curated gene summaries in `kb/genes/curated/` are written
family by family. This review covered 30 gene families, 393 genes in all:
mitochondrial complexes I, IV and V, mitochondrial tRNAs and translation,
peroxisomal and sterol biosynthesis, CoQ10, lipoprotein, insulin secretion,
lysosomal, glycosylation, selenoprotein, polyamine, cobalamin and other
metabolic families, and the RAS/RAF/MYC/PTEN cancer genes. When it began, 61 of
the 393 genes were named by no knowledge-base entry. This report records what
was done for each of them.

**Who judged what.** The dispositions, new entries and literature searches are
the work of AI agents (Claude Code) following the repository's curation rules;
they have not yet been reviewed by a human curator. Every new or changed entry
passed schema validation, ontology-term validation and exact-quote reference
validation before it was committed.

**How a gene's relationship is typed.** A record is `CAUSATIVE` when the gene
has a ClinGen Definitive or Strong classification for that disease, or, where
ClinGen has none, several unrelated families with segregation and functional
support. One or two families, or a ClinGen Moderate or Limited tier, give
`UNKNOWN`, with the reason in the record's notes. A ClinGen tier is copied into
`gene_disease_validity` only when its MONDO term is the entry's own disease;
tiers filed under the lumped terms "mitochondrial disease" (MONDO:0044970) or
"Leigh syndrome" (MONDO:0009723) are mentioned in notes instead.

**What the entries were built from.** The entries were written from ClinGen,
GeneReviews and primary case reports found by PubMed searches, not from
deep-research reports. During review, deep research was run for the eight new
entries with the largest literature: constitutional delay of growth and
puberty, autosomal dominant hypophosphatemic rickets, genetic LCAT deficiency,
CETP-related hyperalphalipoproteinemia, desmosterolosis, CK syndrome,
progressive external ophthalmoplegia due to mitochondrial DNA point variants
and AARS2-related disorder. Seven of these are new; AARS2-related disorder is
main's entry, into which this review's own version was folded. The reports are
in `research/` as `*-deep-research-claude_code.md`. They were produced with the
research client's `claude_code` provider (Claude Code with web search and page
fetching only), because the Falcon API key was rejected and the OpenScientist
queue was not starting jobs at the time. Each report was checked with the
disease-identity preflight (`just preflight-dr`). The AARS2, CK syndrome and
desmosterolosis reports passed. The ADHR, CDGP and CETP reports were flagged
only because a table in each pairs a gene with another gene's HGNC identifier;
the genes themselves are the right ones. The LCAT and PEO reports could not be
checked automatically, because MONDO records no causal gene for those terms, so
their disease identity was checked by hand. The reports' own gene identifiers
were not used, and every claim taken from a report was checked against the
cited abstract before it went into an entry.

**What the reports changed.** Besides added phenotypes, differential diagnoses,
treatments and evidence, reconciling each report with its entry corrected these
claims (each entry's history record lists every change):

- Genetic LCAT deficiency: lipoprotein X is the best-supported cause of the
  kidney disease but not the only candidate, and the knockout mouse's reduced
  atherosclerosis conflicts with other mouse models and with premature coronary
  disease in fish-eye disease.
- CETP-related hyperalphalipoproteinemia: the lower coronary risk does not
  simply follow LDL lowering; a Mendelian randomization study found it in East
  Asians in whom lower CETP had little effect on LDL.
- ADHR: an in-frame deletion causes it as well as missense variants at the
  cleavage site, and de novo cases occur.
- CDGP: the overlap with congenital hypogonadotropic hypogonadism, in shared
  variants and in patients later reclassified, is recorded rather than denied.
- Desmosterolosis: a raised 7-dehydrocholesterol does not exclude it, and
  DHCR24 is needed on both routes of cholesterol synthesis, not only the Bloch
  pathway.
- AARS2-related leukoencephalopathy: onset ranges from infancy to 57 years,
  not childhood to adulthood.
- PEO due to mitochondrial DNA point variants: the variant load at which
  cytochrome c oxidase deficiency appears was above 80% in one report but about
  74% in another, so the entry gives both rather than a single threshold, and
  dysphagia is reported in a few patients rather than commonly.
- CK syndrome: the case count is now GeneReviews' 25 affected males from three
  families.

**Causal edges cite their own evidence.** Main now requires every causal edge
(`downstream`) to carry an evidence item of its own (dismech#21833). The 556
edges this review had added without one, across 43 entries, were each given one,
all but one from references the entry already cited: 83 are graded
`directness: DIRECT`, where the quote states the step itself, and 473
`INDIRECT`, mostly findings reported in patients who carry the upstream defect.

## Summary

- **49 of the 61 genes are now named by an entry.** For most, the review
  created an entry for the disease the gene causes; 34 new entries name one or
  more of the 61 genes. The others were added as records to existing entries
  such as Leigh syndrome, MERRF, LHON, hypertrophic cardiomyopathy, focal
  segmental glomerulosclerosis and the obesity entries.
- **14 further new entries cover diseases of family genes the knowledge base
  already named** but whose own disease had no entry: complex I deficiency
  nuclear types 4, 5, 7, 10, 30 and 37, linear skin defects with multiple
  congenital anomalies 2 and 3, LBSL (DARS2), COXPD14 (FARS2), COXPD54
  (PRORP), autosomal dominant hypophosphatemic rickets (FGF23), CK syndrome
  (NSDHL) and the HPDL infantile neurodevelopmental disorder. With them the
  review adds 48 disease entries.
- **Nine of the 48 were also written on main while this review was open**:
  COXPD1 (GFM1), COXPD14 (FARS2), COXPD20 (VARS2), linear skin defects with multiple
  congenital anomalies 2 (COX7B) and 3 (NDUFB11), STT3B-CDG,
  SUCLG1-related mitochondrial DNA depletion syndrome, AARS2-related disorder
  and DNM1L-related encephalopathy due to mitochondrial and peroxisomal fission
  defect, so 39 of the 48 are new. For the first seven, main's versions were
  kept and this review's own versions dropped. This review's findings were
  then applied to main's versions: COX7B, NDUFB11 and STT3B are typed
  `UNKNOWN` (main had `CAUSATIVE`), the COX7B, NDUFB11 and VARS2 records give
  a germline origin, and the two linear skin defects entries conform to the
  complex IV and complex I mechanism modules, which their groupings require.
  Main had already typed GFM1, FARS2, VARS2 and SUCLG1 `CAUSATIVE`, as this
  review did. Main's COXPD1 entry has a different file name from this
  review's, so the merge kept both until the duplicate was removed. This
  review's AARS2-related disorder entry was folded into main's: main's names,
  nodes and evidence were kept, and this review's phenotypes, variants,
  alanine supplementation treatment, differential diagnosis and evidence were
  added. Main's DNM1L entry already carried everything this review's version
  recorded, so this review's version was dropped.
- **11 genes have no established human disease.** The searches and what they
  returned are in [the table below](#genes-with-no-established-human-disease).
  Nothing was added for them.
- **1 mitochondrial tRNA gene (MT-TR) has reported variants but no entry it
  fits**: it is known from scattered single-family reports of different
  multisystem presentations and from association studies of common variants.
  See [Reported variants without a fitting entry](#reported-variants-without-a-fitting-entry).
- **None of the 12 genes left without an entry is the causal gene of any MONDO
  disease.** The local MONDO build has no disease whose causal-gene axiom
  (RO:0004003) names any of them, so no MONDO term exists to build an entry
  around.
- **Every nuclear complex I deficiency type now has an entry.** No
  `Mitochondrial_Complex_I_Deficiency_Nuclear_Type_*` stub remains, and the
  [Mitochondrial Complex I Deficiency grouping](../../kb/groupings/Mitochondrial_Complex_I_Deficiency.yaml)
  lists all 36 numbered entries. Nuclear type 27 (MTFMT) is curated within the
  COXPD15 entry, which maps its MONDO term as a narrower match.
- **The complex V nuclear types 1 to 7 all have entries**, as do the ATP5MC3
  movement disorder and the mitochondrial aminoacyl-tRNA synthetase disorders
  of AARS2, CARS2, DARS2, FARS2, MARS2, SARS2, VARS2 and WARS2.

## Per-gene outcomes

Each row is one of the 61 genes. "New entry" means the gene is named by an
entry created in this review; "Added to existing entry" means it was added as a
record to an entry that already existed. Relationship types are those of the
gene's own record in each entry.

| Gene | Family | Outcome | Entries naming the gene (relationship type) |
|---|---|---|---|
| COQ3 | CoQ10 biosynthesis | No established human disease | - |
| ACOX2 | Peroxisomal lipid metabolism | Added to existing entry | [Inborn Disorder of Bile Acid Synthesis](../../kb/disorders/Inborn_Disorder_of_Bile_Acid_Synthesis.yaml) (causative) |
| MT-TA | Mitochondrial tRNA | New entry | [Progressive External Ophthalmoplegia Due to Mitochondrial DNA Point Variants](../../kb/disorders/Progressive_External_Ophthalmoplegia_Due_To_Mitochondrial_DNA_Point_Variants.yaml) (unknown) |
| MT-TD | Mitochondrial tRNA | Added to existing entry | [Focal Segmental Glomerulosclerosis](../../kb/disorders/Focal_Segmental_Glomerulosclerosis.yaml) (unknown) |
| MT-TG | Mitochondrial tRNA | Added to existing entry | [Hypertrophic Cardiomyopathy](../../kb/disorders/Hypertrophic_Cardiomyopathy.yaml) (unknown) |
| MT-TL2 | Mitochondrial tRNA | New entry and existing entry | [MELAS Syndrome](../../kb/disorders/MELAS_Syndrome.yaml) (unknown); [Progressive External Ophthalmoplegia Due to Mitochondrial DNA Point Variants](../../kb/disorders/Progressive_External_Ophthalmoplegia_Due_To_Mitochondrial_DNA_Point_Variants.yaml) (unknown) |
| MT-TN | Mitochondrial tRNA | New entry | [Progressive External Ophthalmoplegia Due to Mitochondrial DNA Point Variants](../../kb/disorders/Progressive_External_Ophthalmoplegia_Due_To_Mitochondrial_DNA_Point_Variants.yaml) (causative) |
| MT-TP | Mitochondrial tRNA | New entry and existing entry | [MERRF Syndrome](../../kb/disorders/MERRF_Syndrome.yaml) (unknown); [Progressive External Ophthalmoplegia Due to Mitochondrial DNA Point Variants](../../kb/disorders/Progressive_External_Ophthalmoplegia_Due_To_Mitochondrial_DNA_Point_Variants.yaml) (unknown) |
| MT-TR | Mitochondrial tRNA | Reported variants, no fitting entry | - |
| MT-TT | Mitochondrial tRNA | New entry and existing entry | [Lethal Infantile Mitochondrial Myopathy](../../kb/disorders/Lethal_Infantile_Mitochondrial_Myopathy.yaml) (unknown); [MERRF Syndrome](../../kb/disorders/MERRF_Syndrome.yaml) (unknown) |
| MT-TY | Mitochondrial tRNA | New entry | [Progressive External Ophthalmoplegia Due to Mitochondrial DNA Point Variants](../../kb/disorders/Progressive_External_Ophthalmoplegia_Due_To_Mitochondrial_DNA_Point_Variants.yaml) (unknown) |
| MT-ND2 | Complex I | Added to existing entry | [Leigh Syndrome](../../kb/disorders/Leigh_Syndrome.yaml) (unknown) |
| MT-ND4L | Complex I | Added to existing entry | [Leber Hereditary Optic Neuropathy](../../kb/disorders/Leber_Hereditary_Optic_Neuropathy.yaml) (unknown) |
| NDUFS3 | Complex I | New entry | [Mitochondrial Complex I Deficiency, Nuclear Type 8](../../kb/disorders/Mitochondrial_Complex_I_Deficiency_Nuclear_Type_8.yaml) (unknown) |
| NDUFS6 | Complex I | New entry | [Mitochondrial Complex I Deficiency, Nuclear Type 9](../../kb/disorders/Mitochondrial_Complex_I_Deficiency_Nuclear_Type_9.yaml) (causative) |
| NDUFA13 | Complex I | New entry | [Mitochondrial Complex I Deficiency, Nuclear Type 28](../../kb/disorders/Mitochondrial_Complex_I_Deficiency_Nuclear_Type_28.yaml) (unknown) |
| NDUFB3 | Complex I | New entry | [Mitochondrial Complex I Deficiency, Nuclear Type 25](../../kb/disorders/Mitochondrial_Complex_I_Deficiency_Nuclear_Type_25.yaml) (causative) |
| NDUFB10 | Complex I | New entry | [Mitochondrial Complex I Deficiency, Nuclear Type 35](../../kb/disorders/Mitochondrial_Complex_I_Deficiency_Nuclear_Type_35.yaml) (unknown) |
| NDUFAF5 | Complex I | New entry and existing entry | [Leigh Syndrome](../../kb/disorders/Leigh_Syndrome.yaml) (causative); [Mitochondrial Complex I Deficiency, Nuclear Type 16](../../kb/disorders/Mitochondrial_Complex_I_Deficiency_Nuclear_Type_16.yaml) (causative) |
| NDUFAF7 | Complex I | No established human disease | - |
| TMEM126B | Complex I | New entry | [Mitochondrial Complex I Deficiency, Nuclear Type 29](../../kb/disorders/Mitochondrial_Complex_I_Deficiency_Nuclear_Type_29.yaml) (causative) |
| MT-CO1 | Complex IV | New entry | [Recurrent Myoglobinuria Due to Mitochondrial DNA Cytochrome c Oxidase Variants](../../kb/disorders/Recurrent_Myoglobinuria_Due_To_Mitochondrial_DNA_Cytochrome_c_Oxidase_Variants.yaml) (unknown) |
| MT-CO2 | Complex IV | New entry | [Recurrent Myoglobinuria Due to Mitochondrial DNA Cytochrome c Oxidase Variants](../../kb/disorders/Recurrent_Myoglobinuria_Due_To_Mitochondrial_DNA_Cytochrome_c_Oxidase_Variants.yaml) (unknown) |
| MT-CO3 | Complex IV | New entry | [Recurrent Myoglobinuria Due to Mitochondrial DNA Cytochrome c Oxidase Variants](../../kb/disorders/Recurrent_Myoglobinuria_Due_To_Mitochondrial_DNA_Cytochrome_c_Oxidase_Variants.yaml) (unknown) |
| ATP5F1A | Complex V | New entry | [Mitochondrial Complex V (ATP Synthase) Deficiency, Nuclear Type 4A](../../kb/disorders/Mitochondrial_Complex_V_ATP_Synthase_Deficiency_Nuclear_Type_4A.yaml) (causative); [Mitochondrial Complex V (ATP Synthase) Deficiency, Nuclear Type 4B](../../kb/disorders/Mitochondrial_Complex_V_ATP_Synthase_Deficiency_Nuclear_Type_4B.yaml) (unknown) |
| ATP5F1D | Complex V | New entry | [Mitochondrial Complex V (ATP Synthase) Deficiency, Nuclear Type 5](../../kb/disorders/Mitochondrial_Complex_V_ATP_Synthase_Deficiency_Nuclear_Type_5.yaml) (unknown) |
| ATP5MC3 | Complex V | New entry | [Dystonia, Early-Onset, and/or Spastic Paraplegia](../../kb/disorders/Dystonia_Early-onset_And_Or_Spastic_Paraplegia.yaml) (unknown) |
| ATP5MK | Complex V | New entry and existing entry | [Leigh Syndrome](../../kb/disorders/Leigh_Syndrome.yaml) (unknown); [Mitochondrial Complex V (ATP Synthase) Deficiency, Nuclear Type 6](../../kb/disorders/Mitochondrial_Complex_V_ATP_Synthase_Deficiency_Nuclear_Type_6.yaml) (unknown) |
| ATP5PB | Complex V | No established human disease | - |
| ATP5PO | Complex V | New entry | [Mitochondrial Complex V (ATP Synthase) Deficiency, Nuclear Type 7](../../kb/disorders/Mitochondrial_Complex_V_ATP_Synthase_Deficiency_Nuclear_Type_7.yaml) (causative) |
| GFM1 | Mitochondrial translation | New entry | [Combined Oxidative Phosphorylation Defect Type 1](../../kb/disorders/Combined_Oxidative_Phosphorylation_Defect_Type_1.yaml) (causative) |
| GFM2 | Mitochondrial translation | New entry | [Combined Oxidative Phosphorylation Deficiency 39](../../kb/disorders/Combined_Oxidative_Phosphorylation_Deficiency_39.yaml) (unknown) |
| AARS2 | Mitochondrial translation | New entry | [AARS2-Related Disorder](../../kb/disorders/AARS2-Related_Disorder.yaml) (causative) |
| CARS2 | Mitochondrial translation | New entry | [Combined Oxidative Phosphorylation Defect Type 27](../../kb/disorders/Combined_Oxidative_Phosphorylation_Defect_Type_27.yaml) (unknown) |
| MARS2 | Mitochondrial translation | New entry | [Combined Oxidative Phosphorylation Defect Type 25](../../kb/disorders/Combined_Oxidative_Phosphorylation_Defect_Type_25.yaml) (unknown) |
| SARS2 | Mitochondrial translation | New entry | [HUPRA Syndrome](../../kb/disorders/HUPRA_Syndrome.yaml) (unknown) |
| VARS2 | Mitochondrial translation | New entry | [Combined Oxidative Phosphorylation Defect Type 20](../../kb/disorders/Combined_Oxidative_Phosphorylation_Defect_Type_20.yaml) (causative) |
| WARS2 | Mitochondrial translation | New entry | [Neurodevelopmental Disorder, Mitochondrial, With Abnormal Movements and Lactic Acidosis, With or Without Seizures](../../kb/disorders/Neurodevelopmental_Disorder_Mitochondrial_With_Abnormal_Movements_And_Lactic_Acidosis_With_Or_Without_Seizures.yaml) (causative) |
| CYP51A1 | Sterol biosynthesis | New entry | [Congenital Cataract-Severe Neonatal Hepatopathy-Global Developmental Delay Syndrome](../../kb/disorders/Congenital_Cataract-Severe_Neonatal_Hepatopathy-Global_Developmental_Delay_Syndrome.yaml) (unknown) |
| TM7SF2 | Sterol biosynthesis | No established human disease | - |
| HSD17B7 | Sterol biosynthesis | No established human disease | - |
| DHCR24 | Sterol biosynthesis | New entry | [Desmosterolosis](../../kb/disorders/Desmosterolosis.yaml) (causative) |
| MC3R | Leptin-melanocortin | New entry | [Constitutional Delay of Growth and Puberty](../../kb/disorders/Constitutional_Delay_Of_Growth_And_Puberty.yaml) (risk factor) |
| MRAP2 | Leptin-melanocortin | Added to existing entry | [Obesity Due to MC4R Pathway Disruption](../../kb/disorders/Obesity_Due_to_MC4R_Pathway_Disruption.yaml) (susceptibility) |
| KSR2 | Leptin-melanocortin | Added to existing entry | [Obesity](../../kb/disorders/Obesity.yaml) (susceptibility) |
| LCAT | Lipoprotein metabolism | New entry | [Genetic LCAT Deficiency](../../kb/disorders/Genetic_LCAT_Deficiency.yaml) (causative) |
| CETP | Lipoprotein metabolism | New entry | [CETP-Related Hyperalphalipoproteinemia](../../kb/disorders/CETP-Related_Hyperalphalipoproteinemia.yaml) (causative) |
| FOXA2 | Insulin secretion | Added to existing entry | [Combined Pituitary Hormone Deficiencies, Genetic Form](../../kb/disorders/Combined_Pituitary_Hormone_Deficiencies_Genetic_Form.yaml) (unknown); [Hyperinsulinemic Hypoglycemia](../../kb/disorders/Hyperinsulinemic_Hypoglycemia.yaml) (unknown) |
| PCK2 | Glycogen and gluconeogenesis | New entry | [Phosphoenolpyruvate Carboxykinase Deficiency, Mitochondrial](../../kb/disorders/Phosphoenolpyruvate_Carboxykinase_Deficiency_Mitochondrial.yaml) (unknown) |
| STT3B | N-glycosylation | New entry | [STT3B-Congenital Disorder of Glycosylation](../../kb/disorders/STT3B-Congenital_Disorder_of_Glycosylation.yaml) (unknown) |
| OSTC | N-glycosylation | No established human disease | - |
| TRU-TCA1-1 | Selenoprotein synthesis | New entry | [Thyroid Hormone Metabolism, Abnormal, 3](../../kb/disorders/Thyroid_Hormone_Metabolism_Abnormal_3.yaml) (unknown) |
| PSTK | Selenoprotein synthesis | No established human disease | - |
| SEPHS2 | Selenoprotein synthesis | No established human disease | - |
| SRM | Polyamines | No established human disease | - |
| AMD1 | Polyamines | No established human disease | - |
| AZIN1 | Polyamines | No established human disease | - |
| PLPBP | Vitamin B6, proline and lysine | Added to existing entry | [PLPBP Deficiency](../../kb/disorders/PLPBP_Deficiency.yaml) (causative) |
| DNM1L | Mitochondrial dynamics | New entry | [DNM1L-Related Encephalopathy Due To Mitochondrial And Peroxisomal Fission Defect](../../kb/disorders/DNM1L-Related_Encephalopathy_Due_To_Mitochondrial_And_Peroxisomal_Fission_Defect.yaml) (causative) |
| SUCLG1 | Succinyl-CoA ligase | New entry | [SUCLG1-Related Mitochondrial DNA Depletion Syndrome](../../kb/disorders/SUCLG1-Related_Mitochondrial_DNA_Depletion_Syndrome.yaml) (causative) |
| MYCL | RAS-MAPK cancer genes | Added to existing entry | [Large Cell Neuroendocrine Carcinoma](../../kb/disorders/Large_Cell_Neuroendocrine_Carcinoma.yaml) (somatic driver); [Small Cell Lung Cancer](../../kb/disorders/Small_Cell_Lung_Cancer.yaml) (somatic driver) |

## Genes with no established human disease

For these genes the literature search found no gene-disease relationship strong
enough to curate, so nothing was added to the knowledge base. Each row gives
what the search returned.

| Gene | Family | What the search found | Key references |
|---|---|---|---|
| NDUFAF7 | complex I | ClinGen classifies the gene as Disputed (autosomal dominant); the only disease report is a 2022 letter on dilated cardiomyopathy. | PMID:35414514 |
| ATP5PB | complex V | Europe PMC and PubMed searches returned cancer and expression studies only; no ClinGen record. | none |
| COQ3 | CoQ10 biosynthesis | An incidental variant of uncertain significance in a multiple sclerosis exome study, an in-silico study, and 6q16 contiguous-gene deletions that include the gene. | PMID:30963028, PMID:36552517, PMID:27980676, PMID:35581197 |
| TM7SF2 | sterol biosynthesis | Mouse knockout, cancer and expression studies only. | PMID:27341299 |
| HSD17B7 | sterol biosynthesis | One heterozygous nonsense variant in one patient with hearing loss, with zebrafish and mouse work; a candidate gene, not an established cause. | PMID:42233258 |
| OSTC | N-glycosylation | One case report of a homozygous variant; no MONDO term. | PMID:32267060 |
| PSTK | selenoprotein synthesis | Cancer, ferroptosis and cisplatin studies only (Europe PMC: PSTK AND (patient* OR variant* OR disease OR deficiency)). | PMID:39912669, PMID:34983546 |
| SEPHS2 | selenoprotein synthesis | Cancer and ferroptosis studies only (same query form). | PMID:42577482, PMID:40750759 |
| SRM | polyamines | Not among the five recognised polyaminopathies; PubMed queries for the symbol return unrelated "selected reaction monitoring" hits. | PMID:41410504 |
| AMD1 | polyamines | One de novo 3' UTR variant in one patient with intellectual disability, who also carried a FAIM variant; not among the five polyaminopathies. | PMID:30097719, PMID:41410504 |
| AZIN1 | polyamines | No Mendelian disease reports; known from RNA editing in cancer; not a polyaminopathy. | PMID:41410504 |

## Reported variants without a fitting entry

MT-TR has pathogenic or likely pathogenic variants in the literature, but each
is reported in one or two families with a presentation that matches none of
the existing entries, and MONDO has no disease for the gene, so no record was
added. ClinGen classifies it as Moderate only for the lumped term mitochondrial
disease. The search covered PubMed and Europe PMC with the gene's tRNA
synonyms, one query per mitochondrial syndrome group (MELAS, LHON,
ophthalmoplegia and Kearns-Sayre, Leigh, hearing loss, cardiomyopathy), the
ClinGen narrative, and gnomAD v3.1 mtDNA frequencies for the reported
variants.

- **Single-family reports** with generic mitochondrial myopathy,
  encephalomyopathy or multisystem disease: m.10406G>A (PMID:17588757),
  m.10437G>A, an anticodon-swap variant (PMID:22781096), m.10438A>G
  (PMID:15286228), m.10450A>G (PMID:19809478) and m.10412A>C (PMID:15696472).
  The knowledge base has no entry for these presentations.
- **Association studies** of hypertension, polycystic ovary syndrome, coronary
  disease, deafness modification and Leigh syndrome rest on m.10410T>C,
  m.10454T>C and m.10463T>C, which define haplogroups and are common in
  gnomAD (PMID:33625761, PMID:16955413 disputed by PMID:24983150,
  PMID:23953430, PMID:37368381). Non-dystrophic myotonia (PMID:30430429) has
  no entry, and the obesity report (PMID:31953779) is a letter without an
  abstract.

MT-TD, the other mitochondrial tRNA gene with only scattered reports, is
recorded in the focal segmental glomerulosclerosis entry as `UNKNOWN`: one boy with a de novo m.7560T>C variant
had steroid-resistant nephrotic syndrome with biopsy-proven FSGS and abnormal
podocyte mitochondria (PMID:39056263). Its other reports were rejected for the
same reasons as MT-TR's: m.7543A>G is common in gnomAD and ClinGen excluded it
as benign, and m.7561T>C and m.7521G>A association claims rest on
haplogroup-defining variants.

## Decisions a curator should check

- **Typing against ClinGen tiers.** Records typed `UNKNOWN` because ClinGen
    rates the pair Moderate include ATP5MK in Leigh syndrome, NSDHL in CK
    syndrome and LBR in Greenberg dysplasia. Elsewhere in the knowledge base,
    outside these families, about 20 records typed `CAUSATIVE` carry a Moderate
    tier; they were left as their curators recorded them. Whether `CAUSATIVE`
    should require Definitive or Strong everywhere is a convention question.
- **Lumping and splitting.** MTFMT's two MONDO diseases (MC1DN27 and COXPD15)
    are lumped into one entry. FARS2's COXPD14 and SPG77 are split, against
    GeneReviews' single "FARS2 deficiency" chapter. HPDL's severe infantile form
    (MONDO:0033613) has its own entry beside the SPG83 subtype. WARS2's
    parkinsonism-dystonia 3 and the recessive ATP5F1A disorder COXPD22 are left
    as stubs whose notes record the open lump/split question. The
    NDUFB11-related disorders term is recorded as a grouping decision on its
    stub, and complex I deficiency mitochondrial type 1 (MT-ND3) is deferred to
    the per-number question in dismech#9864.
- **Scope of new entries.** Constitutional delay of growth and puberty was
    curated as a disease, although MONDO has scheduled the related OMIM term
    "delayed puberty, self-limited" for obsoletion as not a disease. The
    recurrent myoglobinuria and progressive external ophthalmoplegia entries are
    scoped to mtDNA point variants and named descriptively because their MONDO
    labels are broader.
- **Groupings.** The complex I and complex IV groupings now list the X-linked
    linear skin defects forms (LSDMCA3 and LSDMCA2) because their lesions
    conform to the groupings' mechanism modules, although MONDO files them under
    the MLS spectrum. LHON and the mtDNA COX myoglobinuria entry conform to the
    same modules and are recorded as exceptions in the grouping notes. No complex
    V grouping exists; the seven nuclear types and the ATP5MC3 disorder would
    need gene-based criteria, because no complex V mechanism module exists.
    The Somatic_Mosaic_Disorders grouping now lists two entries from this
    review. The mtDNA COX myoglobinuria entry is in its first tier, because
    every reported case is sporadic and confined to muscle. The mtDNA
    point-variant PEO entry is in its second tier, as a mosaic arm beside
    maternal inheritance.
- **Final ClinGen-gap pass.** A second pass checked all 393 family genes in
    the 30 families against ClinGen, in both directions.

    - *Classifications entries did not record.*
      `python -m dismech.genes clingen-gaps` found 63 ClinGen classifications of
      a family gene for an entry's own disease that the entry's records did not
      type. Twelve are now recorded: FBXL4 and SUCLA2 (Definitive) and MT-TL2
      (Disputed) in Leigh syndrome; BRAF, KRAS and RAF1 as `DISPUTED` in
      Costello syndrome, RAF1 in cardiofaciocutaneous syndrome, and HRAS in
      Noonan-like disorder with loose anagen hair; NRAS (Limited) in Noonan
      syndrome with multiple lentigines; and HMGCR, GLUL and ABCC8 (Moderate) in
      the entries for recessive limb-girdle muscular dystrophy, genetic
      developmental and epileptic encephalopathy, and pulmonary hypertension.
      ABCC8 was also added, untiered and `UNKNOWN`, to the heritable PAH entry,
      the specific entry for the disease ClinGen scores. JAG2 in the
      limb-girdle entry was retyped `UNKNOWN` against its Moderate tier. The other 51 are Moderate (29) and Limited (22) classifications of
      Leigh syndrome genes. That entry deliberately does not list every gene.

    - *Records typed above their ClinGen tier.* `just list-gene-validity`
      reports one family gene, HARS2 in Perrault syndrome, typed `CAUSATIVE`
      against a 2018 Limited tier. The record now cites what has appeared since:
      eight further unrelated families in four reports (PMID:31827252,
      PMID:31449985, PMID:33228777, PMID:34406847) and a hair-cell Hars2
      knockout mouse with progressive hearing loss (PMID:34975414). It stays
      `CAUSATIVE`, with the Limited tier recorded beside it.

    - *Classifications under a different disease term.* The same audit's other
      60 family rows are ClinGen tiers filed under a broader or different MONDO
      term, such as mitochondrial disease, Leigh syndrome, peroxisome biogenesis
      disorder or Noonan syndrome. By the convention above, these are not
      copied onto narrower entries.

- **Typing fixes from the same pass.** Histiocytoid cardiomyopathy's NDUFB11
    record is now `UNKNOWN` (three de novo probands, morpholino-only functional
    data, no ClinGen record), and an evidence item about the hypertrophic
    cardiomyopathy of complex I nuclear type 30 was removed from it. The same
    entry's MT-CYB record is `UNKNOWN` too: it rests on one patient, and a screen
    of 27 further registry cases failed to confirm the gene. MERRF's MT-TP
    record lost an inheritance block that rested on a general GeneReviews
    sentence, as its MT-TT record did, because most MT-TP variants whose
    transmission was studied arose de novo. Limb-girdle muscular dystrophy
    R28's HMGCR record is now `UNKNOWN`, matching the recessive limb-girdle
    entry's HMGCR record on the same Moderate tier. ClinGen files that tier
    under the recessive limb-girdle term rather than the numbered subtype.
- **MT-TP** is now also recorded in the PEO entry, as `UNKNOWN` with a somatic
    origin. One sporadic patient had a de novo m.15990C>T variant confined to
    muscle (PMID:32305257). A series of five adults with different MT-TP
    variants (PMID:27536729) names ptosis, with or without PEO, as a salient
    feature, and every variant segregated with COX deficiency in single
    fibres. The series' supplementary patient table, which is not in the
    reference cache, lists PEO in three of the five: two sporadic and confined
    to muscle, one maternally transmitted. Those would meet the
    several-unrelated-families standard for `CAUSATIVE`. The record stays
    `UNKNOWN` because the per-patient phenotypes cannot be quoted, and whether
    to accept the supplement is left to a curator. ClinGen's lumped curation of
    MT-TP lists CPEO among the gene's reported features. The MT-TP patient in
    PMID:23696415 had retinopathy and deafness, not PEO, so that report is not
    cited.
- **MT-TG** is recorded in the hypertrophic cardiomyopathy entry as `UNKNOWN`
    on one multiplex family with m.9997T>C (PMID:8079988) and a cell
    repopulation study (PMID:10090480). Its other reports (two multisystem
    cases, PMID:35432167 and PMID:32337339; hearing-loss families,
    PMID:42489722; and a disputed diabetes association for m.10003T>C,
    PMID:25615420 and PMID:30425911) fit no existing entry.
- **Upstream ontology leads.** MONDO:0033560's label reads "complex 1" and its
    parent is not MONDO:0100223. MONDO:0859215's label is broader than its
    single-gene class. MONDO:0009864 is an enzyme-defined term now used for PCK2
    neuropathy. MONDO:0033853 lacks a definition and a sterol-biosynthesis
    parent. MONDO:0018999 "LCAT deficiency" does not exclude the acquired
    autoimmune form. MONDO's definition of LSDMCA2 names microphthalmia, which
    none of the five COX7B patients has. GO has no SAM-dependent
    protein-arginine hydroxylase term for NDUFAF5.
- **Leads in existing entries, not changed here.**
    - Histiocytoid cardiomyopathy curates hypertrophic cardiomyopathy and lactic
        acidosis from the two reports now curated as complex I deficiency nuclear
        type 30. Its own descriptions call both features part of the allelic
        disorder rather than histiocytoid findings, and a Europe PMC search of
        the histiocytoid literature for either feature found only NDUFB11
        complex I reports.
    - Subunit lesion nodes bind molecular functions inconsistently. Some bind the
        whole complex's activity (NDUFV2, COX7B, ATP5F1A, ATP5F1D, ATP5PO), others
        structural molecule activity (NDUFA8, ATP5MK). NDUFB11 is bound both
        ways: to structural molecule activity in complex I deficiency nuclear
        type 30 and histiocytoid cardiomyopathy, and to complex I's NADH
        dehydrogenase (ubiquinone) activity in linear skin defects with
        multiple congenital anomalies 3.
    - GFM2, SUCLG1, NDUFS3 and NDUFA13 have ClinGen Moderate tiers for Leigh
        syndrome but no record in the Leigh syndrome entry, which is deliberately
        not a complete gene list.
    - Costello and cardiofaciocutaneous syndrome have further ClinGen Disputed
        genes outside these families (MAP2K1, PTPN11, SHOC2, SOS1), and the
        loose-anagen-hair entry's SHOC2 and PPP1CB records lack their Definitive
        tiers.
    - Recorded `DISPUTED` rows cite the reason for the dispute with `supports:
        SUPPORT` here, following the ZFYVE27 example in CLAUDE.md; some older
        `DISPUTED` rows use `REFUTE`.
    - The tier recorded for SUCLA2 in the Leigh syndrome entry is ClinGen's
        2019 Leigh-specific Definitive record. ClinGen re-curated SUCLA2 in
        2024 under the lumped mitochondrial disease term, also Definitive, and
        still lists both. If it retires the 2019 record, the recorded tier will
        need repointing.
    - The pulmonary hypertension entry's `name` is its file stem,
        `Pulmonary_hypertension`, not a display name, and the gene summaries
        refer to it by that string. Renaming it would mean updating those
        summaries.
    - Decitabine is bound to two ChEBI identifiers in different entries
        (CHEBI:749378 and CHEBI:50131).
    - Eight complex I deficiency nuclear types (11, 13, 15, 17, 18, 22, 24 and
        34) conform their complex I deficiency node only to
        `primary_oxphos_deficiency#OXPHOS Complex Deficiency`. The other 28,
        including the 12 created in this review, conform it to
        `complex_i_deficiency#Impaired NADH:Ubiquinone Oxidoreduction and ATP
        Synthesis`.
    - Some genetic records for family genes leave `variant_origin` unset, so
        their gene pages report the origin as unrecorded. They are ADA in Omenn
        syndrome and in hemolytic anemia due to erythrocyte adenosine deaminase
        overproduction, and HK1 in hexokinase-deficiency hemolytic anemia. Also
        affected are PEX12, PEX3, PEX14 and PEX11B in peroxisome biogenesis
        disorders 3B, 10A, 10B, 13A and 14B, MARS2 and COQ4 in spastic ataxia,
        SLC16A1 in ketoacidosis due to monocarboxylate transporter-1
        deficiency, and HNF1A in HNF1A-related hepatic adenomatosis, whose
        lesion node records a somatic origin.
    - ClinGen's current export files PEX1's Definitive assertion under
        MONDO:0100259, peroxisome biogenesis disorder due to PEX1 defect, which
        the KB binds as a subtype of Zellweger spectrum disorders. The cached
        copy of the same assertion, from an older export, files it under
        MONDO:0019234, and the peroxisome biogenesis disorder entry records the
        tier on that basis. If the assertion has moved, the tier belongs with
        the PEX1 subtype.
    - The BRAF-mutant papillary thyroid cancer entry's driver node, "BRAF V600E
        Constitutive Activation", binds no gene, so the gene layer finds no node
        naming BRAF there.
    - The entry for Leber-like hereditary optic neuropathy, autosomal recessive
        2 types NDUFS2 `CAUSATIVE`, although its own notes say the relationship
        rests on one family. The LHON entry's arLHON subtype types the same gene
        `UNKNOWN`, following the rule above.
- **LHON's nuclear arLHON genes reach no mechanism node.** This review added
    seven nuclear genes to the LHON entry's arLHON subtype (NDUFS2, NDUFA12,
    NDUFS7, NDUFV1, NDUFAF2, NDUFAF4 and NDUFAF8), all typed `UNKNOWN`. No
    pathophysiology node carries any of them; DNAJC30 is the only nuclear gene
    wired. The entry's lesion node, "Complex I Subunit Missense Mutation",
    carries the four mtDNA genes and binds complex I's NADH dehydrogenase
    (ubiquinone) activity, which the three assembly factors do not have. Wiring
    them needs a separate node for nuclear subunit and assembly-factor loss, of
    the kind the complex I deficiency module calls "Complex I Biogenesis or
    Repair Failure".
- **ClinGen export newer than its pin.** The 103 ClinGen gene-validity records
    cached in this review were built from ClinGen's 2026-11-25 export, which is
    newer than the 2026-10-04 export pinned in `data/clingen/MANIFEST.yaml`.
    Each file's `source_snapshot` records the export it came from. The pin was
    not changed. The two Orphanet records fetched in this review come from the
    2026-06-23 Orphadata release, which is the release now pinned.
