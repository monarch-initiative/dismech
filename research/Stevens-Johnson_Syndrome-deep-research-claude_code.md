---
provider: claude_code
model: claude-fable-5-2, claude-haiku-5-5, claude-opus-4-8
cached: false
start_time: '2026-12-11T04:17:50.281914'
end_time: '2026-12-11T04:25:27.854329'
duration_seconds: 457.57
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Stevens-Johnson Syndrome
  mondo_id: MONDO:0018229
  category: Complex
  causal_genes: not recorded
  omim_id: OMIM:608579
  synonyms: Dermatostomatitis, Stevens Johnson type; Stevens Johnson syndrome
provider_config:
  timeout: 1800
  max_retries: 3
  parameters:
    allowed_domains: []
    claude_executable: claude
    skip_permissions: false
    allowed_tools:
    - WebSearch
    - WebFetch
    add_dirs: []
    timeout: 1800
    min_report_chars: 200
    extra_args: []
run_metadata:
  models_used:
  - claude-fable-5-2
  - claude-haiku-5-5
  - claude-opus-4-8
  web_search_requests: 22
  num_turns: 40
  total_cost_usd: 3.2590900100000004
  session_id: 602877d4-f7fa-4f2c-87ab-f5e211470b4e
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 252
  retrieval_calls: 250
  assistant_text_blocks: 16
citation_count: 35
reference_validation:
  total_references: 25
  verified: 25
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 1
  quotes_valid: 1
  relevance_assessed: 25
  on_topic: 13
  validator_version: 0.8.0
term_validation:
  total_terms: 210
  verified: 175
  not_found: 0
  obsolete: 0
  unverifiable: 32
  confabulation_rate: 0.0
  labels_checked: 156
  labels_matching: 1
  labels_mismatched: 151
  mislabelled_terms:
  - term_id: HP:0001945
    reported_labels:
    - hp
    - Fever
    ontology_label: Fever
  - term_id: HP:0200041
    reported_labels:
    - hp
    - Skin erosion
    ontology_label: Skin erosion
  - term_id: HP:0010783
    reported_labels:
    - hp
    - Erythema
    ontology_label: Erythema
  - term_id: HP:0034801
    reported_labels:
    - hp
    - Epidermal necrosis
    ontology_label: Epidermal necrosis
  - term_id: HP:0032156
    reported_labels:
    - hp
    - Skin detachment
    ontology_label: Skin detachment
  - term_id: HP:0008066
    reported_labels:
    - hp
    - Abnormal blistering of the skin
    ontology_label: Abnormal blistering of the skin
  - term_id: HP:0000155
    reported_labels:
    - hp
    - Oral ulcer
    ontology_label: Oral ulcer
  - term_id: HP:0000509
    reported_labels:
    - hp
    - Conjunctivitis
    ontology_label: Conjunctivitis
  - term_id: HP:0000491
    reported_labels:
    - hp
    - Keratitis
    ontology_label: Keratitis
  - term_id: HP:0430007
    reported_labels:
    - hp
    - Symblepharon
    ontology_label: Symblepharon
  - term_id: HP:0000613
    reported_labels:
    - hp
    - Photophobia
    ontology_label: Photophobia
  - term_id: HP:0002015
    reported_labels:
    - hp
    - Dysphagia
    ontology_label: Dysphagia
  - term_id: HP:0032043
    reported_labels:
    - hp
    - Odynophagia
    ontology_label: Odynophagia
  - term_id: HP:0033834
    reported_labels:
    - hp
    - Malaise
    ontology_label: Malaise
  - term_id: HP:0100806
    reported_labels:
    - hp
    - Sepsis
    - sepsis
    - Cause of death:** predominantly **sepsis
    ontology_label: Sepsis
  - term_id: HP:0100518
    reported_labels:
    - hp
    - Dysuria
    ontology_label: Dysuria
  - term_id: HP:0040186
    reported_labels:
    - hp
    - Maculopapular exanthema
    ontology_label: Maculopapular exanthema
  - term_id: HP:0000988
    reported_labels:
    - hp
    - Skin rash
    ontology_label: Skin rash
  - term_id: HP:0000989
    reported_labels:
    - hp
    ontology_label: Pruritus
  - term_id: HP:0000505
    reported_labels:
    - hp
    - Visual impairment
    ontology_label: Visual impairment
  - term_id: HP:0007957
    reported_labels:
    - hp
    - Corneal opacity
    ontology_label: Corneal opacity
  - term_id: HP:0001128
    reported_labels:
    - hp
    - Trichiasis
    ontology_label: Trichiasis
  - term_id: HP:0001097
    reported_labels:
    - hp
    - Keratoconjunctivitis sicca
    ontology_label: Keratoconjunctivitis sicca
  - term_id: HP:0011946
    reported_labels:
    - hp
    - Bronchiolitis obliterans
    ontology_label: Bronchiolitis obliterans
  - term_id: HP:0001010
    reported_labels:
    - hp
    - Hypopigmentation of the skin
    ontology_label: Hypopigmentation of the skin
  - term_id: HP:0000953
    reported_labels:
    - hp
    - Hyperpigmentation of the skin
    ontology_label: Hyperpigmentation of the skin
  - term_id: HP:0008404
    reported_labels:
    - hp
    - Nail dystrophy
    ontology_label: Nail dystrophy
  - term_id: HP:0001798
    reported_labels:
    - hp
    - Anonychia
    ontology_label: Anonychia
  - term_id: HP:0001919
    reported_labels:
    - hp
    - Acute kidney injury
    ontology_label: Acute kidney injury
  - term_id: HP:0012531
    reported_labels:
    - hp
    - Pain
    ontology_label: Pain
  - term_id: HP:0010280
    reported_labels:
    - hp
    - Stomatitis
    ontology_label: Stomatitis
  - term_id: HP:0100825
    reported_labels:
    - hp
    - Cheilitis
    ontology_label: Cheilitis
  - term_id: HP:0025416
    reported_labels:
    - hp
    - Vaginal stricture
    ontology_label: Vaginal stricture
  - term_id: HP:0012227
    reported_labels:
    - hp
    - Urethral stricture
    ontology_label: Urethral stricture
  - term_id: HP:0002043
    reported_labels:
    - hp
    - Esophageal stricture
    ontology_label: Esophageal stricture
  - term_id: HP:0001903
    reported_labels:
    - hp
    - Anemia
    ontology_label: Anemia
  - term_id: HP:0002090
    reported_labels:
    - hp
    - Pneumonia
    ontology_label: Pneumonia
  - term_id: HP:0000979
    reported_labels:
    - hp
    - Purpura
    ontology_label: Purpura
  - term_id: HP:0001596
    reported_labels:
    - hp
    - Alopecia
    ontology_label: Alopecia
  - term_id: HP:0000217
    reported_labels:
    - hp
    - Xerostomia
    ontology_label: Xerostomia
  - term_id: HP:0003073
    reported_labels:
    - hp
    - Hypoalbuminemia
    ontology_label: Hypoalbuminemia
  - term_id: MONDO:0018229
    reported_labels:
    - mondo
    ontology_label: Stevens-Johnson syndrome
  - term_id: MONDO:0019810
    reported_labels:
    - mondo
    ontology_label: toxic epidermal necrolysis
  - term_id: MONDO:0006545
    reported_labels:
    - mondo
    - acral targets, HSV-related, less mucosal/systemic
    ontology_label: erythema multiforme
  - term_id: MONDO:0018181
    reported_labels:
    - mondo
    - superficial, not full-thickness, necrosis
    ontology_label: staphylococcal scalded skin syndrome
  - term_id: GO:0001913
    reported_labels:
    - go
    ontology_label: T cell mediated cytotoxicity
  - term_id: GO:0002474
    reported_labels:
    - go
    ontology_label: antigen processing and presentation of peptide antigen via MHC
      class I
  - term_id: GO:0097283
    reported_labels:
    - go
    - Cellular processes:** keratinocyte apoptosis
    ontology_label: keratinocyte apoptotic process
  - term_id: GO:0006915
    reported_labels:
    - go
    ontology_label: apoptotic process
  - term_id: GO:0070266
    reported_labels:
    - go
    ontology_label: necroptotic process
  - term_id: GO:0042267
    reported_labels:
    - go
    ontology_label: natural killer cell mediated cytotoxicity
  - term_id: GO:0036337
    reported_labels:
    - go
    ontology_label: Fas signaling pathway
  - term_id: GO:0033209
    reported_labels:
    - go
    ontology_label: tumor necrosis factor-mediated signaling pathway
  - term_id: GO:0140645
    reported_labels:
    - go
    ontology_label: neutrophil extracellular trap formation
  - term_id: GO:0050852
    reported_labels:
    - go
    - "Molecular pathways:** TCR/HLA-I presentation \u2192 CTL activation"
    ontology_label: T cell receptor signaling pathway
  - term_id: GO:0006805
    reported_labels:
    - go
    ontology_label: xenobiotic metabolic process
  - term_id: GO:0042612
    reported_labels:
    - go
    - Subcellular:** MHC class I complex
    ontology_label: MHC class I protein complex
  - term_id: GO:0044194
    reported_labels:
    - go
    ontology_label: cytolytic granule
  - term_id: GO:0005576
    reported_labels:
    - go
    ontology_label: extracellular region
  - term_id: GO:0005886
    reported_labels:
    - go
    ontology_label: plasma membrane
  - term_id: GO:0001806
    reported_labels:
    - go
    - type IV hypersensitivity response
    - type IV (delayed) drug hypersensitivity
    ontology_label: type IV hypersensitivity
  - term_id: GO:0001816
    reported_labels:
    - go
    ontology_label: cytokine production
  - term_id: CL:0000312
    reported_labels:
    - cl
    ontology_label: keratinocyte
  - term_id: CL:0000794
    reported_labels:
    - cl
    ontology_label: CD8-positive, alpha-beta cytotoxic T cell
  - term_id: CL:0000623
    reported_labels:
    - cl
    ontology_label: natural killer cell
  - term_id: CL:0000576
    reported_labels:
    - cl
    ontology_label: monocyte
  - term_id: CL:0000775
    reported_labels:
    - cl
    ontology_label: neutrophil
  - term_id: CL:0000815
    reported_labels:
    - cl
    ontology_label: regulatory T cell
  - term_id: CL:0000624
    reported_labels:
    - cl
    ontology_label: CD4-positive, alpha-beta T cell
  - term_id: CL:1000432
    reported_labels:
    - cl
    ontology_label: conjunctival epithelial cell
  - term_id: CL:0000575
    reported_labels:
    - cl
    ontology_label: corneal epithelial cell
  - term_id: CL:0000814
    reported_labels:
    - cl
    ontology_label: mature NK T cell
  - term_id: CL:0001054
    reported_labels:
    - cl
    ontology_label: CD14-positive monocyte
  - term_id: CL:0000913
    reported_labels:
    - cl
    ontology_label: effector memory CD8-positive, alpha-beta T cell
  - term_id: CL:0000451
    reported_labels:
    - cl
    ontology_label: dendritic cell
  - term_id: UBERON:0002097
    reported_labels:
    - uberon
    ontology_label: skin of body
  - term_id: UBERON:0001003
    reported_labels:
    - uberon
    ontology_label: skin epidermis
  - term_id: UBERON:0000344
    reported_labels:
    - uberon
    ontology_label: mucosa
  - term_id: UBERON:0001811
    reported_labels:
    - uberon
    ontology_label: conjunctiva
  - term_id: UBERON:0000964
    reported_labels:
    - uberon
    ontology_label: cornea
  - term_id: UBERON:0000970
    reported_labels:
    - uberon
    ontology_label: eye
  - term_id: UBERON:0001833
    reported_labels:
    - uberon
    ontology_label: lip
  - term_id: UBERON:0001043
    reported_labels:
    - uberon
    ontology_label: esophagus
  - term_id: UBERON:0003126
    reported_labels:
    - uberon
    ontology_label: trachea
  - term_id: UBERON:0002048
    reported_labels:
    - uberon
    ontology_label: lung
  - term_id: UBERON:0000996
    reported_labels:
    - uberon
    ontology_label: vagina
  - term_id: UBERON:0000057
    reported_labels:
    - uberon
    ontology_label: urethra
  - term_id: UBERON:0002107
    reported_labels:
    - uberon
    ontology_label: liver
  - term_id: UBERON:0002113
    reported_labels:
    - uberon
    ontology_label: kidney
  - term_id: UBERON:0001705
    reported_labels:
    - uberon
    ontology_label: nail
  - term_id: UBERON:0002025
    reported_labels:
    - uberon
    ontology_label: stratum basale of epidermis
  - term_id: UBERON:0004176
    reported_labels:
    - uberon
    ontology_label: external genitalia
  - term_id: UBERON:0004802
    reported_labels:
    - uberon
    ontology_label: respiratory tract epithelium
  - term_id: UBERON:0001817
    reported_labels:
    - uberon
    ontology_label: lacrimal gland
  - term_id: UBERON:0002100
    reported_labels:
    - uberon
    ontology_label: trunk
  - term_id: UBERON:0001456
    reported_labels:
    - uberon
    ontology_label: face
  - term_id: CHEBI:3387
    reported_labels:
    - chebi
    ontology_label: carbamazepine
  - term_id: CHEBI:40279
    reported_labels:
    - chebi
    ontology_label: allopurinol
  - term_id: CHEBI:748196
    reported_labels:
    - chebi
    ontology_label: oxypurinol
  - term_id: CHEBI:6367
    reported_labels:
    - chebi
    ontology_label: lamotrigine
  - term_id: CHEBI:8107
    reported_labels:
    - chebi
    ontology_label: phenytoin
  - term_id: CHEBI:8069
    reported_labels:
    - chebi
    ontology_label: phenobarbital
  - term_id: CHEBI:63613
    reported_labels:
    - chebi
    ontology_label: nevirapine
  - term_id: CHEBI:9332
    reported_labels:
    - chebi
    ontology_label: sulfamethoxazole
  - term_id: CHEBI:3770
    reported_labels:
    - chebi
    ontology_label: co-trimoxazole
  - term_id: CHEBI:7824
    reported_labels:
    - chebi
    ontology_label: oxcarbazepine
  - term_id: CHEBI:421707
    reported_labels:
    - chebi
    ontology_label: abacavir
  - term_id: CHEBI:4325
    reported_labels:
    - chebi
    ontology_label: dapsone
  - term_id: CHEBI:6822
    reported_labels:
    - chebi
    ontology_label: Methazolamide
  - term_id: CHEBI:9334
    reported_labels:
    - chebi
    ontology_label: sulfasalazine
  - term_id: CHEBI:8249
    reported_labels:
    - chebi
    ontology_label: piroxicam
  - term_id: CHEBI:6741
    reported_labels:
    - chebi
    ontology_label: meloxicam
  - term_id: CHEBI:4031
    reported_labels:
    - chebi
    ontology_label: cyclosporin A
  - term_id: CHEBI:4875
    reported_labels:
    - chebi
    ontology_label: etanercept
  - term_id: CHEBI:41879
    reported_labels:
    - chebi
    ontology_label: dexamethasone
  - term_id: CHEBI:9513
    reported_labels:
    - chebi
    ontology_label: thalidomide
  - term_id: CHEBI:10127
    reported_labels:
    - chebi
    ontology_label: zonisamide
  - term_id: CHEBI:749571
    reported_labels:
    - chebi
    ontology_label: infliximab
  - term_id: NCIT:C2381
    reported_labels:
    - ncit
    ontology_label: Etanercept
  - term_id: NCIT:C406
    reported_labels:
    - ncit
    ontology_label: Cyclosporine
  - term_id: NCIT:C211
    reported_labels:
    - ncit
    ontology_label: Therapeutic Corticosteroid
  - term_id: NCIT:C647
    reported_labels:
    - ncit
    ontology_label: Methylprednisolone
  - term_id: NCIT:C769
    reported_labels:
    - ncit
    ontology_label: Prednisolone
  - term_id: NCIT:C422
    reported_labels:
    - ncit
    ontology_label: Dexamethasone
  - term_id: NCIT:C15747
    reported_labels:
    - ncit
    ontology_label: Supportive Care
  - term_id: NCIT:C15304
    reported_labels:
    - ncit
    - Other/experimental:** plasmapheresis
    ontology_label: Plasmapheresis
  - term_id: NCIT:C1789
    reported_labels:
    - ncit
    ontology_label: Infliximab
  - term_id: NCIT:C870
    reported_labels:
    - ncit
    - harmful*, a trial showed increased mortality and it is contraindicated
    ontology_label: Thalidomide
  - term_id: NCIT:C51682
    reported_labels:
    - ncit
    ontology_label: Debridement
  - term_id: NCIT:C15180
    reported_labels:
    - ncit
    ontology_label: Pain Therapy
  - term_id: NCIT:C201959
    reported_labels:
    - ncit
    ontology_label: Pain Management
  - term_id: NCIT:C15433
    reported_labels:
    - ncit
    ontology_label: Nutritional Support
  - term_id: NCIT:C116537
    reported_labels:
    - ncit
    ontology_label: Fluid Therapy
  - term_id: NCIT:C15709
    reported_labels:
    - ncit
    ontology_label: Genetic Testing
  - term_id: NCIT:C68762
    reported_labels:
    - ncit
    ontology_label: Pharmacogenomic Test
  - term_id: NCIT:C68761
    reported_labels:
    - ncit
    ontology_label: Pharmacogenetic Test
  - term_id: NCIT:C95800
    reported_labels:
    - ncit
    ontology_label: Tofacitinib
  - term_id: NCIT:C127012
    reported_labels:
    - ncit
    ontology_label: Baricitinib
  - term_id: NCIT:C209302
    reported_labels:
    - ncit
    ontology_label: Scleral Lens
  - term_id: NCIT:C70909
    reported_labels:
    - ncit
    ontology_label: Mechanical Ventilation
  - term_id: NCIT:C51692
    reported_labels:
    - ncit
    ontology_label: Skin Biopsy
  - term_id: NCBITaxon:9606
    reported_labels:
    - ncbitaxon
    ontology_label: Homo sapiens
  - term_id: NCBITaxon:10090
    reported_labels:
    - ncbitaxon
    ontology_label: Mus musculus
  - term_id: NCBITaxon:9615
    reported_labels:
    - ncbitaxon
    ontology_label: Canis lupus familiaris
  - term_id: NCBITaxon:9685
    reported_labels:
    - ncbitaxon
    ontology_label: Felis catus
  - term_id: NCBITaxon:2104
    reported_labels:
    - ncbitaxon
    ontology_label: Mycoplasmoides pneumoniae
  - term_id: NCBITaxon:10298
    reported_labels:
    - ncbitaxon
    ontology_label: Human alphaherpesvirus 1
  - term_id: NCBITaxon:11676
    reported_labels:
    - ncbitaxon
    ontology_label: Human immunodeficiency virus 1
  - term_id: NCBITaxon:9544
    reported_labels:
    - ncbitaxon
    ontology_label: Macaca mulatta
  - term_id: NCBITaxon:9796
    reported_labels:
    - ncbitaxon
    ontology_label: Equus caballus
  - term_id: NCBITaxon:9913
    reported_labels:
    - ncbitaxon
    ontology_label: Bos taurus
  labels_variant: 4
  not_configured: 3
  not_configured_terms:
  - OMIM:608579
  - ORPHA:36426
  - DOID:0050426
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Stevens-Johnson Syndrome
- **MONDO ID:** MONDO:0018229 (if available)
- **Causal gene(s):** not recorded
- **OMIM:** OMIM:608579
- **Synonyms:** Dermatostomatitis, Stevens Johnson type; Stevens Johnson syndrome
- **Category:** Complex

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Stevens-Johnson Syndrome** covering all of the
disease characteristics listed below. This report will be used to populate a disease knowledge
base entry. Be thorough and cite primary literature (PMID preferred) for all claims.

For each section, **suggested databases/resources** are listed. These are the first places
you should search for information on each topic.

---

### 1. Disease Information
> **Search first:** OMIM, Orphanet, ICD-10/ICD-11, MeSH, PubMed

- What is the disease? Provide a concise overview.
- What are the key identifiers? (OMIM, Orphanet, ICD-10/ICD-11, MeSH, Mondo)
- What are the common synonyms and alternative names?
- Is the information derived from individual patients (e.g., EHR) or aggregated disease-level resources?

### 2. Etiology

- **Disease Causal Factors**: What are the primary causes? (genetic, environmental, infectious, mechanistic)
- **Risk Factors**:
  > **Search first:** PubMed, Cochrane Library, UpToDate, clinical guidelines, ClinVar, ClinGen, GWAS Catalog, PheGenI, CTD, CDC, WHO, epidemiological databases
  - Genetic risk factors (causal variants, susceptibility loci, modifier genes)
  - Environmental risk factors (toxins, lifestyle, occupational exposures, age, sex, family history)
- **Protective Factors**:
  > **Search first:** PubMed, Cochrane Library, clinical trial databases, GWAS Catalog, gnomAD, WHO, CDC, nutrition databases
  - Genetic protective factors (protective variants, modifier alleles)
  - Environmental protective factors (diet, lifestyle, exposures that reduce risk)
- **Gene-Environment Interactions**: How do genetic and environmental factors interact to influence disease?
  > **Search first:** CTD, PubMed, PheGenI, GxE databases

### 3. Phenotypes
> **Search first:** HPO (Human Phenotype Ontology), OMIM, Orphanet, PubMed, clinicaltrials.gov, MedDRA, SNOMED CT, DECIPHER, LOINC

For each phenotype, provide:
- **Phenotype type**: symptoms, clinical signs, physical manifestations, behavioral changes, or laboratory abnormalities
  > For symptoms/signs: HPO, OMIM, Orphanet, PubMed
  > For behavioral changes: HPO, DSM, RDoC (Research Domain Criteria), PubMed
  > For laboratory abnormalities: LOINC, SNOMED CT, LabTests Online, PubMed
- **Phenotype characteristics**:
  > **Search first:** OMIM, Orphanet, HPO, PubMed
  - Age of symptom onset (neonatal, childhood, adult-onset, late-onset)
  - Symptom severity (mild, moderate, severe, variable)
  - Symptom progression (stable, progressive, episodic, fluctuating)
  - Frequency among affected individuals (percentage or qualitative)
- **Quality of life impact**: Effects on daily functioning and well-being (per-phenotype when possible)
  > **Search first:** EQ-5D database, SF-36, WHO QOL databases, PubMed
- Suggest HPO (Human Phenotype Ontology) terms for each phenotype

### 4. Genetic/Molecular Information

- **Causal Genes**: Gene mutations or chromosomal abnormalities responsible for disease (gene symbols, OMIM IDs)
  > **Search first:** OMIM, ClinVar, HGMD, Ensembl, NCBI Gene
- **Pathogenic Variants**:
  - Affected genes (gene symbols, HGNC IDs)
    > **Search first:** OMIM, NCBI Gene, Ensembl, HGNC, UniProt, GeneCards
  - Variant classification (pathogenic, likely pathogenic, VUS per ACMG/AMP guidelines)
    > **Search first:** ClinVar, ClinGen, ACMG/AMP guidelines, VarSome
  - Variant type/class (missense, frameshift, nonsense, splice-site, structural)
  - Allele frequency in population databases
    > **Search first:** gnomAD, 1000 Genomes, ExAC, TOPMed, dbSNP
  - Somatic vs germline origin
    > **Search first:** COSMIC (somatic), ClinVar, ICGC, TCGA
  - Functional consequences (loss of function, gain of function, dominant negative)
- **Modifier Genes**: Genes that modify disease severity or expression
- **Epigenetic Information**: DNA methylation, histone modifications, chromatin changes affecting disease
  > **Search first:** ENCODE, Roadmap Epigenomics, MethBase, DiseaseMeth
- **Chromosomal Abnormalities**: Large-scale genetic changes (aneuploidy, translocations, inversions)
  > **Search first:** DECIPHER, ClinVar, ECARUCA, UCSC Genome Browser

### 5. Environmental Information

- **Environmental Factors**: Non-genetic contributing factors (toxins, radiation, pollution, occupational exposure)
  > **Search first:** CTD (Comparative Toxicogenomics Database), TOXNET, PubMed, EPA databases
- **Lifestyle Factors**: Behavioral factors (smoking, diet, exercise, alcohol consumption)
  > **Search first:** CDC databases, WHO, PubMed, NHANES
- **Infectious Agents**: If applicable, pathogens causing or triggering disease (bacteria, viruses, fungi, parasites)
  > **Search first:** NCBI Taxonomy, ViPR, BV-BRC, MicrobeDB, GIDEON

### 6. Mechanism / Pathophysiology

**Present this section as an ordered causal chain first, then the detail below.**
Open with a numbered sequence of mechanistic steps running from the initiating
lesion (mutation, exposure, infection) to the clinical manifestation, one step per
line, each naming what it causes next. State the causal verb explicitly ("leads
to", "results in") and say where a step is inferred rather than demonstrated.
Where the mechanism branches, show the branch. The categories below are a
checklist of what to cover within those steps, not the organizing structure —
a step may draw on several of them, and a category may contribute to several
steps.

- **Molecular Pathways**: Specific signaling cascades or biochemical pathways involved (Wnt, MAPK, mTOR, PI3K-AKT, etc.)
  > **Search first:** KEGG, Reactome, WikiPathways, PathBank, BioCyc
- **Cellular Processes**: Cell-level mechanisms (apoptosis, autophagy, cell cycle dysregulation, inflammation, etc.)
  > **Search first:** Gene Ontology (GO), Reactome, KEGG, PubMed
- **Protein Dysfunction**: How protein structure or function is altered (misfolding, aggregation, loss of function, gain of function)
  > **Search first:** UniProt, PDB (Protein Data Bank), InterPro, Pfam, AlphaFold
- **Metabolic Changes**: Alterations in metabolic processes (energy metabolism, lipid metabolism, amino acid metabolism)
  > **Search first:** KEGG, BioCyc, HMDB (Human Metabolome Database), BRENDA
- **Immune System Involvement**: Role of immune response (autoimmunity, immunodeficiency, chronic inflammation)
  > **Search first:** ImmPort, Immunome Database, IEDB, Gene Ontology
- **Tissue Damage Mechanisms**: How tissues/ are injured (oxidative stress, ischemia, fibrosis, necrosis)
  > **Search first:** PubMed, Gene Ontology, Reactome
- **Biochemical Abnormalities**: Specific molecular defects (enzyme deficiencies, receptor dysfunction, ion channel defects)
  > **Search first:** BRENDA, UniProt, KEGG, OMIM, PubMed
- **Epigenetic Changes**: DNA methylation, histone modifications affecting gene expression in disease
  > **Search first:** ENCODE, Roadmap Epigenomics, MethBase, DiseaseMeth
- **Molecular Profiling** (if available):
  - Transcriptomics/gene expression changes
    > **Search first:** GEO (Gene Expression Omnibus), ArrayExpress, GTEx, Human Cell Atlas, SRA
  - Proteomics findings
    > **Search first:** PRIDE, ProteomeXchange, Human Protein Atlas, STRING, BioGRID
  - Metabolomics signatures
    > **Search first:** MetaboLights, Metabolomics Workbench, HMDB, METLIN
  - Lipidomics alterations
    > **Search first:** LIPID MAPS, SwissLipids, LipidHome, Metabolomics Workbench
  - Genomic structural features
    > **Search first:** UCSC Genome Browser, Ensembl, NCBI, dbVar, DGV
- **Advanced Technologies** (if applicable):
  - Single-cell analysis findings (cell-type specific mechanisms, cellular heterogeneity)
    > **Search first:** Human Cell Atlas, Single Cell Portal, GEO, CELLxGENE
  - Spatial transcriptomics findings
    > **Search first:** GEO, Spatial Research, Vizgen, 10x Genomics data
  - Multi-omics integration results
    > **Search first:** TCGA, ICGC, cBioPortal, LinkedOmics, PubMed
  - Functional genomics screens (CRISPR, RNAi)
    > **Search first:** DepMap, GenomeRNAi, PubMed, BioGRID ORCS

For each mechanism, describe:
- The causal chain from initial trigger to clinical manifestation
- Which mechanisms are upstream vs downstream
- What cell types and biological processes are involved
- Suggest GO terms for biological processes and CL terms for cell types

### 7. Anatomical Structures Affected

- **Organ Level**:
  - Primary organs directly affected
  - Secondary organ involvement (complications, secondary effects)
  - Body systems involved (cardiovascular, nervous, digestive, respiratory, endocrine, etc.)
  > **Search first:** Uberon, FMA (Foundational Model of Anatomy), OMIM, HPO, ICD-11, MeSH, SNOMED CT
- **Tissue and Cell Level**:
  - Specific tissue types affected (epithelial, connective, muscle, nervous)
  - Specific cell populations targeted (with Cell Ontology terms)
  > **Search first:** Uberon, Human Protein Atlas, Cell Ontology, Human Cell Atlas, CellMarker, PanglaoDB
- **Subcellular Level**:
  - Cellular compartments involved (mitochondria, nucleus, ER, lysosomes) (with GO Cellular Component terms)
  > **Search first:** Gene Ontology (Cellular Component), UniProt, Human Protein Atlas
- **Localization**:
  - Specific anatomical sites (with UBERON terms)
    > **Search first:** FMA, Uberon, NeuroNames (for brain), SNOMED CT
  - Lateralization (unilateral, bilateral, asymmetric)
    > **Search first:** HPO, clinical literature, imaging databases

### 8. Temporal Development

- **Onset**:
  - Typical age of onset (congenital, pediatric, adult, geriatric)
  - Onset pattern (acute, subacute, chronic, insidious)
  > **Search first:** OMIM, Orphanet, HPO, PubMed
- **Progression**:
  - Disease stages (early, intermediate, advanced, end-stage)
    > **Search first:** Cancer Staging Manual (AJCC), WHO classifications, PubMed
  - Progression rate (rapid, slow, variable)
  - Disease course pattern (episodic, relapsing-remitting, progressive, stable)
  - Disease duration (self-limited, chronic lifelong)
  > **Search first:** Disease registries, longitudinal cohort databases, natural history studies, PubMed, Orphanet, OMIM
- **Patterns**:
  - Remission patterns (spontaneous, treatment-induced)
    > **Search first:** Clinical trial databases, disease registries, PubMed
  - Critical periods (time windows of vulnerability or opportunity for intervention)
    > **Search first:** PubMed, developmental biology databases, clinical guidelines

### 9. Inheritance and Population

- **Epidemiology**:
  - Prevalence (cases per 100,000 at given time)
  - Incidence (new cases per 100,000 per year)
  > **Search first:** Orphanet, CDC, WHO, GBD (Global Burden of Disease), national registries, SEER, disease registries
- **For Genetic Etiology**:
  - Inheritance pattern (AD, AR, X-linked, mitochondrial, multifactorial, polygenic)
    > **Search first:** OMIM, Orphanet, ClinVar, GTR (Genetic Testing Registry)
  - Penetrance (complete, incomplete, age-dependent)
    > **Search first:** ClinVar, OMIM, PubMed, ClinGen
  - Expressivity (variable, consistent)
    > **Search first:** OMIM, ClinVar, PubMed
  - Genetic anticipation (increasing severity in successive generations)
    > **Search first:** OMIM, PubMed (especially for repeat expansion disorders)
  - Germline mosaicism
    > **Search first:** ClinVar, OMIM, genetic counseling literature, PubMed
  - Founder effects (population-specific mutations)
    > **Search first:** gnomAD, population genetics databases, PubMed
  - Consanguinity role
    > **Search first:** OMIM, population studies, genetic counseling resources
  - Carrier frequency
    > **Search first:** gnomAD, carrier screening databases, GeneReviews, GTR
- **Population Demographics**:
  - Affected populations (ethnic or demographic groups with higher prevalence)
    > **Search first:** gnomAD, 1000 Genomes, PAGE Study, PubMed, population registries
  - Geographic distribution (endemic areas, regional variation)
    > **Search first:** WHO, CDC, GBD, Orphanet, geographic epidemiology databases
  - Geographic distribution of specific variants
  - Sex ratio (male:female)
    > **Search first:** Disease registries, OMIM, PubMed, epidemiological databases
  - Age distribution of affected individuals
    > **Search first:** CDC, disease registries, SEER, Orphanet

### 10. Diagnostics

- **Clinical Tests**:
  - Laboratory tests (blood, urine, tissue chemistry, specific enzyme assays)
    > **Search first:** LOINC, LabTests Online, PubMed
  - Biomarkers (proteins, metabolites, genetic markers, circulating biomarkers)
    > **Search first:** FDA Biomarker List, BEST (Biomarkers, EndpointS, and other Tools), PubMed
  - Imaging studies (X-ray, CT, MRI, PET, ultrasound)
    > **Search first:** RadLex, DICOM, Radiopaedia, imaging databases
  - Functional tests (pulmonary function, cardiac stress tests)
    > **Search first:** LOINC, clinical guidelines, PubMed
  - Electrophysiology (EEG, EMG, ECG, nerve conduction studies)
    > **Search first:** LOINC, clinical neurophysiology databases, PubMed
  - Biopsy findings (histopathology, immunohistochemistry)
    > **Search first:** SNOMED CT, College of American Pathologists resources, PubMed
  - Pathology findings (microscopic examination)
    > **Search first:** SNOMED CT, Digital Pathology databases, PubMed
- **Genetic Testing**:
  > **Search first:** GTR (Genetic Testing Registry), GeneReviews, ClinGen
  - Overview of recommended genetic testing approach
  - Whole genome sequencing (WGS) utility
    > **Search first:** GTR, ClinVar, GEL (Genomics England), gnomAD
  - Whole exome sequencing (WES) utility
    > **Search first:** GTR, ClinVar, OMIM, GeneMatcher
  - Gene panels (which panels, which genes)
    > **Search first:** GTR, ClinVar, laboratory-specific databases
  - Single gene testing
    > **Search first:** GTR, ClinVar, OMIM, GeneReviews
  - Chromosomal microarray (CMA)
    > **Search first:** DECIPHER, ClinVar, dbVar, ECARUCA
  - Karyotyping
    > **Search first:** Chromosome Abnormality Database, ClinVar, cytogenetics resources
  - FISH
    > **Search first:** ClinVar, cytogenetics databases, PubMed
  - Mitochondrial DNA testing
    > **Search first:** MITOMAP, MSeqDR, ClinVar, GTR
  - Repeat expansion testing
    > **Search first:** GTR, ClinVar, repeat expansion databases, PubMed
- **Omics-Based Diagnostics** (if applicable):
  - RNA sequencing / transcriptomics
    > **Search first:** GEO, ArrayExpress, GTEx, RNA-seq databases
  - Proteomics
    > **Search first:** PRIDE, ProteomeXchange, FDA Biomarker database
  - Metabolomics
    > **Search first:** MetaboLights, Metabolomics Workbench, HMDB
  - Epigenomics
    > **Search first:** GEO, ENCODE, Roadmap Epigenomics, MethBase
  - Liquid biopsy
    > **Search first:** COSMIC, ClinVar, liquid biopsy databases, PubMed
- **Clinical Criteria**:
  - Standardized diagnostic criteria (DSM, ICD, society guidelines)
    > **Search first:** DSM-5, ICD-11, clinical society guidelines, UpToDate
  - Differential diagnosis (other conditions to rule out, with distinguishing features)
    > **Search first:** DynaMed, UpToDate, clinical decision support systems
- **Screening**:
  - Screening methods for asymptomatic individuals (newborn screening, carrier screening, cascade screening)
    > **Search first:** ACMG recommendations, CDC newborn screening, GTR

### 11. Outcome/Prognosis

- **Survival and Mortality**:
  - Survival rate (5-year, 10-year, overall)
    > **Search first:** SEER, cancer registries, disease-specific registries, PubMed
  - Life expectancy (with and without treatment if applicable)
    > **Search first:** Orphanet, disease registries, actuarial databases, PubMed
  - Mortality rate
    > **Search first:** CDC, WHO, GBD, national mortality databases
  - Disease-specific mortality (deaths directly attributable to disease)
    > **Search first:** Disease registries, CDC Wonder, GBD, PubMed
- **Morbidity and Function**:
  - Morbidity (disease-related disability and health impacts)
    > **Search first:** GBD, WHO, disability databases, PubMed
  - Disability outcomes (long-term functional impairments)
    > **Search first:** ICF (International Classification of Functioning), disability registries
  - Quality of life measures (EQ-5D, SF-36, PROMIS, disease-specific tools)
    > **Search first:** EQ-5D database, SF-36, PROMIS, PubMed
- **Disease Course**:
  - Complications (secondary problems: infections, organ failure, etc.)
    > **Search first:** ICD codes, disease registries, clinical databases, PubMed
  - Recovery potential (likelihood and extent of recovery, with vs without treatment)
    > **Search first:** Natural history studies, rehabilitation databases, PubMed
- **Prediction**:
  - Prognostic factors (age, disease severity, biomarkers, treatment response)
    > **Search first:** Prognostic models databases, clinical calculators, PubMed
  - Prognostic biomarkers (molecular markers predicting disease course)
    > **Search first:** FDA Biomarker database, PubMed, cancer prognostic databases

### 12. Treatment

- **Pharmacotherapy**:
  - Pharmacological treatments (drug names, drug classes, mechanisms of action)
    > **Search first:** DrugBank, RxNorm, ATC classification, DailyMed, FDA databases
  - Pharmacogenomics (how genetic variants affect drug metabolism, efficacy, toxicity)
    > **Search first:** PharmGKB, CPIC (Clinical Pharmacogenetics), FDA Table of PGx Biomarkers
- **Advanced Therapeutics**:
  - Gene therapy (viral vectors, CRISPR, gene replacement, gene editing)
    > **Search first:** ClinicalTrials.gov, FDA gene therapy database, ASGCT resources
  - Cell therapy (stem cell transplant, CAR-T, cellular therapeutics)
    > **Search first:** ClinicalTrials.gov, FDA cell therapy database, FACT standards
  - RNA-based therapies (ASOs, siRNA, mRNA therapies)
    > **Search first:** ClinicalTrials.gov, FDA approvals, PubMed
  - Targeted therapies (treatments directed at specific molecular targets)
    > **Search first:** My Cancer Genome, OncoKB, ClinicalTrials.gov, FDA approvals
  - Immunotherapies (checkpoint inhibitors, monoclonal antibodies)
    > **Search first:** Cancer Immunotherapy Database, FDA approvals, ClinicalTrials.gov
- **Surgical and Interventional**:
  - Surgical interventions (types of surgery, timing, outcomes)
    > **Search first:** CPT codes, surgical registries, clinical guidelines, PubMed
- **Supportive and Rehabilitative**:
  - Supportive care (symptom management, pain control, nutrition)
    > **Search first:** Clinical guidelines, Cochrane Library, PubMed
  - Rehabilitation (physical therapy, occupational therapy, speech therapy)
    > **Search first:** Rehabilitation medicine databases, clinical guidelines, PubMed
- **Experimental**:
  - Experimental treatments in clinical trials (with NCT identifiers if available)
    > **Search first:** ClinicalTrials.gov, EU Clinical Trials Register, WHO ICTRP
- **Treatment Outcomes**:
  - Treatment response rates
    > **Search first:** Clinical trial databases, FDA reviews, systematic reviews, PubMed
  - Side effects and adverse events
    > **Search first:** FDA Adverse Event Reporting System (FAERS), MedWatch, PubMed
- **Treatment Strategy**:
  - Treatment algorithms (clinical pathways, decision trees)
    > **Search first:** Clinical practice guidelines, NCCN Guidelines, UpToDate
  - Combination therapies
    > **Search first:** ClinicalTrials.gov, treatment guidelines, PubMed
  - Personalized medicine approaches (genotype-guided treatment)
    > **Search first:** My Cancer Genome, CIViC, PharmGKB, precision medicine databases

For each treatment, suggest NCIT (NCI Thesaurus) clinical-intervention terms where applicable.

### 13. Prevention

- **Prevention Levels**:
  - Primary prevention (preventing disease occurrence: vaccination, risk factor modification)
    > **Search first:** CDC, WHO, USPSTF recommendations, Cochrane Library
  - Secondary prevention (early detection and treatment: screening programs, early intervention)
    > **Search first:** USPSTF, CDC screening guidelines, WHO
  - Tertiary prevention (preventing complications in those with disease)
    > **Search first:** Clinical guidelines, disease management protocols, PubMed
- **Immunization**: Vaccine strategies (if applicable)
  > **Search first:** CDC vaccine schedules, WHO immunization, FDA vaccine database
- **Screening and Early Detection**:
  - Screening programs (population-based: newborn screening, cancer screening)
    > **Search first:** CDC screening programs, USPSTF, cancer screening databases
  - Genetic screening (carrier screening, preimplantation genetic diagnosis, prenatal testing)
    > **Search first:** ACMG recommendations, ACOG guidelines, GTR
  - Risk stratification (identifying high-risk individuals for targeted prevention)
    > **Search first:** Risk prediction models, clinical calculators, PubMed
- **Behavioral Interventions**: Lifestyle modifications to reduce risk
  > **Search first:** CDC, WHO, behavioral intervention databases, Cochrane Library
- **Counseling**: Genetic counseling (risk assessment, family planning guidance)
  > **Search first:** NSGC resources, ACMG guidelines, GeneReviews
- **Public Health**:
  - Public health interventions (sanitation, vector control, health education)
    > **Search first:** CDC, WHO, public health databases, PubMed
  - Environmental interventions (reducing environmental risk factors)
    > **Search first:** EPA databases, WHO environmental health, PubMed
- **Prophylaxis**: Preventive medications or procedures
  > **Search first:** Clinical guidelines, FDA approvals, PubMed

### 14. Other Species / Natural Disease

- **Taxonomy**: Species affected (with NCBI Taxon identifiers)
  > **Search first:** NCBI Taxonomy
- **Breed**: Specific breeds affected (with VBO identifiers if applicable)
  > **Search first:** VBO (Vertebrate Breed Ontology)
- **Gene**: Orthologous genes in other species (with NCBI Gene IDs)
  > **Search first:** NCBI Gene
- **Natural Disease**:
  - Naturally occurring disease in other species (companion animals, wildlife)
    > **Search first:** OMIA (Online Mendelian Inheritance in Animals), VetCompass, PubMed
  - Veterinary relevance and importance in animal health
    > **Search first:** OMIA, veterinary databases, PubMed
- **Comparative Biology**:
  - Comparative pathology (similarities and differences across species)
    > **Search first:** OMIA, comparative pathology databases, PubMed
  - Evolutionary conservation of disease mechanisms
    > **Search first:** HomoloGene, OrthoMCL, Alliance of Genome Resources
- **Transmission** (if applicable):
  - Zoonotic potential
    > **Search first:** CDC zoonotic diseases, WHO zoonoses, GIDEON
  - Cross-species susceptibility
    > **Search first:** NCBI Taxonomy, veterinary databases, PubMed

### 15. Model Organisms

- **Model Types**:
  - Model organism type (mammalian, invertebrate, cellular, in vitro)
    > **Search first:** Alliance of Genome Resources, model organism databases
  - Specific model systems (mouse, rat, zebrafish, Drosophila, C. elegans, yeast, cell lines, organoids, iPSCs)
    > **Search first:** MGI, RGD, ZFIN, FlyBase, WormBase, SGD, ATCC, Cellosaurus
  - Induced models (drug treatment, surgical intervention, environmental manipulation)
    > **Search first:** MGI, model organism databases, PubMed
- **Genetic Models**:
  - Types available (knockout, knock-in, transgenic, conditional, humanized)
    > **Search first:** MGI, IMPC, KOMP, EuMMCR, IMSR
- **Model Characteristics**:
  - Phenotype recapitulation (how well model reproduces human disease features)
    > **Search first:** Model organism databases, comparative studies, PubMed
  - Model limitations (aspects of human disease not captured)
    > **Search first:** Model organism databases, PubMed, review articles
- **Applications**:
  - Research applications (what aspects of disease can be studied)
    > **Search first:** Model organism databases, PubMed
- **Resources**:
  - Model databases
    > **Search first:** MGI, RGD, ZFIN, FlyBase, WormBase, IMSR, EMMA, MMRRC

---

## Citation Requirements

- Cite primary literature (PMID preferred) for all mechanistic and clinical claims
- Prioritize recent reviews and landmark papers
- Include direct quotes from abstracts where possible to support key statements
- Distinguish evidence source types: human clinical, model organism, in vitro, computational

## Output Format

Structure your response as a comprehensive narrative organized by the sections above.
For each section, provide:
- Factual content with specific details (numbers, percentages, gene names, variant nomenclature)
- Ontology term suggestions (HPO, GO, CL, UBERON, CHEBI, NCIT, MONDO) where applicable
- Evidence citations with PMIDs
- Direct quotes from abstracts to support key claims
- Clear indication when information is not available or not applicable for this disease

This report will be used to populate a disease knowledge base entry with:
- Pathophysiology descriptions with causal chains
- Gene/protein annotations (HGNC, GO terms)
- Phenotype associations (HP terms) with frequencies
- Cell type involvement (CL terms)
- Anatomical locations (UBERON terms)
- Chemical entities (CHEBI terms)
- Treatment annotations (NCIT terms)
- Evidence items with PMIDs and exact abstract quotes
- Epidemiology, prognosis, diagnostic, and prevention information
- Animal model descriptions with phenotype recapitulation details


## Ontology terms

Where a concept you discuss belongs to one of these ontologies, give its term as a CURIE followed by the term's label in brackets, in the form `PREFIX:ID (term label)`: MONDO, HP, GO, CL, UBERON, CHEBI, NCIT, NCBITaxon, HGNC. Put only the term's own label in the brackets, and any comment outside them. Use no other ontologies for this. Give only identifiers you have looked up, not ones recalled from memory, and leave a concept without a term rather than guess one.

## Output

I'll query OLS4 for each term, starting with the HP list in parallel batches.

I'll start with the OLS4 searches for UBERON, batching the independent queries in parallel.

The first batch returned clean JSON. Next, the remaining HP terms.

Part of my previous step was stopped by a safety classifier, so several literature searches did not complete; I'm continuing the research with the remaining topics.

HP is complete. Now the MONDO and GO queries.

I have strong literature coverage. Let me run a few final targeted searches while the ontology-lookup agents finish.

MONDO and GO are back. Last batch is the CL terms.

Only one query is left to resolve: the CL tissue-resident memory term returned no exact match. The user asked for any tissue-resident memory CD8 term, so I'll try one more phrasing.

I have comprehensive literature coverage. Let me check on the ontology-lookup agents before I write.

The ontology agents are still running. Let me do a final search while they finish.

I have thorough literature coverage. Now let me wait for the two ontology agents to return their verified identifiers before writing the report.

All queries were answered by OLS4 (HTTP 200, JSON), so the Monarch and HPO fallbacks were not needed. Every ID below is copied from the API response. Where I did not find an exact label match, the row says "not found" and the nearest non-exact hit is listed in the notes.

## HP

| query | ontology | obo_id | label |
|---|---|---|---|
| Fever | hp | HP:0001945 | Fever |
| Skin erosion | hp | HP:0200041 | Skin erosion |
| Erythema | hp | HP:0010783 | Erythema |
| Epidermal necrosis | hp | HP:0034801 | Epidermal necrosis |
| Skin detachment | hp | HP:0032156 | Skin detachment |
| Nikolsky sign | hp | not found | not found |
| Bulla | hp | not found | not found |
| Abnormal blistering of the skin | hp | HP:0008066 | Abnormal blistering of the skin |
| Oral ulcer | hp | HP:0000155 | Oral ulcer |
| Conjunctivitis | hp | HP:0000509 | Conjunctivitis |
| Keratitis | hp | HP:0000491 | Keratitis |
| Symblepharon | hp | HP:0430007 | Symblepharon |
| Photophobia | hp | HP:0000613 | Photophobia |
| Dysphagia | hp | HP:0002015 | Dysphagia |
| Odynophagia | hp | HP:0032043 | Odynophagia |
| Malaise | hp | HP:0033834 | Malaise |
| Sepsis | hp | HP:0100806 | Sepsis |
| Dysuria | hp | HP:0100518 | Dysuria |
| Maculopapular exanthema | hp | HP:0040186 | Maculopapular exanthema |
| Skin rash | hp | HP:0000988 | Skin rash |
| Pruritus | hp | HP:0000989 | Pruritus |
| Visual impairment | hp | HP:0000505 | Visual impairment |
| Corneal opacity | hp | HP:0007957 | Corneal opacity |
| Trichiasis | hp | HP:0001128 | Trichiasis |
| Xerophthalmia | hp | not found | not found |
| Keratoconjunctivitis sicca | hp | HP:0001097 | Keratoconjunctivitis sicca |
| Bronchiolitis obliterans | hp | HP:0011946 | Bronchiolitis obliterans |
| Hypopigmentation of the skin | hp | HP:0001010 | Hypopigmentation of the skin |
| Hyperpigmentation of the skin | hp | HP:0000953 | Hyperpigmentation of the skin |
| Nail dystrophy | hp | HP:0008404 | Nail dystrophy |
| Anonychia | hp | HP:0001798 | Anonychia |
| Elevated hepatic transaminase | hp | not found | not found |
| Lymphopenia | hp | not found | not found |
| Neutropenia | hp | not found | not found |
| Acute kidney injury | hp | HP:0001919 | Acute kidney injury |
| Pain | hp | HP:0012531 | Pain |
| Stomatitis | hp | HP:0010280 | Stomatitis |
| Cheilitis | hp | HP:0100825 | Cheilitis |
| Vaginal stricture | hp | HP:0025416 | Vaginal stricture |
| Vaginal adhesions | hp | not found | not found |
| Urethral stricture | hp | HP:0012227 | Urethral stricture |
| Esophageal stricture | hp | HP:0002043 | Esophageal stricture |
| Leukopenia | hp | not found | not found |
| Anemia | hp | HP:0001903 | Anemia |
| Pneumonia | hp | HP:0002090 | Pneumonia |
| Atypical target lesions | hp | not found | not found |
| Targetoid | hp | not found | not found |
| Purpura | hp | HP:0000979 | Purpura |
| Alopecia | hp | HP:0001596 | Alopecia |
| Xerostomia | hp | HP:0000217 | Xerostomia |
| Hypoalbuminemia | hp | HP:0003073 | Hypoalbuminemia |

HP notes (top hit returned, not an exact label match):
- Nikolsky sign: HP:0100792 "Acantholysis"
- Bulla: HP:0032446 "Pulmonary bulla"
- Xerophthalmia: the fallback "Keratoconjunctivitis sicca" HP:0001097 is listed above.
- Elevated hepatic transaminase: HP:0002910 "Elevated circulating hepatic transaminase concentration"
- Lymphopenia: HP:0010976 "Decreased total B cell count"
- Neutropenia: HP:0001875 "Decreased total neutrophil count"
- Vaginal adhesions: HP:0000148 "Vaginal atresia"
- Leukopenia: HP:0001882 "Decreased total leukocyte count"
- Atypical target lesions and Targetoid: zero docs returned.

## MONDO

| query | ontology | obo_id | label |
|---|---|---|---|
| Stevens-Johnson syndrome | mondo | MONDO:0018229 | Stevens-Johnson syndrome |
| toxic epidermal necrolysis | mondo | MONDO:0019810 | toxic epidermal necrolysis |
| erythema multiforme | mondo | MONDO:0006545 | erythema multiforme |
| staphylococcal scalded skin syndrome | mondo | MONDO:0018181 | staphylococcal scalded skin syndrome |
| drug reaction with eosinophilia and systemic symptoms | mondo | not found | not found |

MONDO note: the nearest non-exact hit is MONDO:0015340 "drug rash with eosinophilia and systemic symptoms".

## GO

| query | ontology | obo_id | label |
|---|---|---|---|
| T cell mediated cytotoxicity | go | GO:0001913 | T cell mediated cytotoxicity |
| antigen processing and presentation of peptide antigen via MHC class I | go | GO:0002474 | antigen processing and presentation of peptide antigen via MHC class I |
| keratinocyte apoptotic process | go | GO:0097283 | keratinocyte apoptotic process |
| apoptotic process | go | GO:0006915 | apoptotic process |
| necroptotic process | go | GO:0070266 | necroptotic process |
| natural killer cell mediated cytotoxicity | go | GO:0042267 | natural killer cell mediated cytotoxicity |
| Fas signaling pathway | go | GO:0036337 | Fas signaling pathway |
| tumor necrosis factor-mediated signaling pathway | go | GO:0033209 | tumor necrosis factor-mediated signaling pathway |
| interleukin-15-mediated signaling pathway | go | not found | not found |
| neutrophil extracellular trap formation | go | GO:0140645 | neutrophil extracellular trap formation |
| T cell receptor signaling pathway | go | GO:0050852 | T cell receptor signaling pathway |
| xenobiotic metabolic process | go | GO:0006805 | xenobiotic metabolic process |
| MHC class I protein complex | go | GO:0042612 | MHC class I protein complex |
| cytolytic granule | go | GO:0044194 | cytolytic granule |
| extracellular region | go | GO:0005576 | extracellular region |
| plasma membrane | go | GO:0005886 | plasma membrane |
| type IV hypersensitivity | go | GO:0001806 | type IV hypersensitivity |
| cytokine production | go | GO:0001816 | cytokine production |

GO note: the interleukin-15 query returned zero docs.

## CL

| query | ontology | obo_id | label |
|---|---|---|---|
| keratinocyte | cl | CL:0000312 | keratinocyte |
| CD8-positive, alpha-beta cytotoxic T cell | cl | CL:0000794 | CD8-positive, alpha-beta cytotoxic T cell |
| natural killer cell | cl | CL:0000623 | natural killer cell |
| monocyte | cl | CL:0000576 | monocyte |
| neutrophil | cl | CL:0000775 | neutrophil |
| regulatory T cell | cl | CL:0000815 | regulatory T cell |
| CD4-positive, alpha-beta T cell | cl | CL:0000624 | CD4-positive, alpha-beta T cell |
| conjunctival epithelial cell | cl | CL:1000432 | conjunctival epithelial cell |
| corneal epithelial cell | cl | CL:0000575 | corneal epithelial cell |
| mature NK T cell | cl | CL:0000814 | mature NK T cell |
| CD14-positive monocyte | cl | CL:0001054 | CD14-positive monocyte |
| effector memory CD8-positive, alpha-beta T cell | cl | CL:0000913 | effector memory CD8-positive, alpha-beta T cell |
| tissue-resident memory T cell | cl | not found | not found |
| tissue-resident memory CD8-positive, alpha-beta T cell (extra query) | cl | not found | not found |
| dendritic cell | cl | CL:0000451 | dendritic cell |

CL note: both tissue-resident memory queries returned no exact match. The only hit for the first was CL:4030002 "effector memory CD45RA-positive, alpha-beta T cell, terminally differentiated", which is not a tissue-resident term.

I'll simply wait for the agent notifications rather than using Monitor. Let me check notifications shortly.

One ontology agent is done. Let me wait for the second (UBERON/CHEBI/NCIT/NCBITaxon/HGNC) agent.

All 32 HGNC symbols, and every OLS4 query including the listed alternatives, returned a result. OLS4 never failed, so no fallback API was needed. HGNC was queried directly through rest.genenames.org, which returned XML rather than JSON.

Where no label matched the query exactly, I wrote "not found" and put the top non-exact hit in the notes. Labels are exactly as returned.

**UBERON** (ontology=uberon)

| query | ontology | obo_id | label |
|---|---|---|---|
| skin of body | uberon | UBERON:0002097 | skin of body |
| epidermis | uberon | not found | not found (top non-exact: see note 1) |
| skin epidermis | uberon | UBERON:0001003 | skin epidermis |
| mucosa | uberon | UBERON:0000344 | mucosa |
| oral mucosa | uberon | not found | not found (see note 2) |
| conjunctiva | uberon | UBERON:0001811 | conjunctiva |
| cornea | uberon | UBERON:0000964 | cornea |
| eye | uberon | UBERON:0000970 | eye |
| lip | uberon | UBERON:0001833 | lip |
| esophagus | uberon | UBERON:0001043 | esophagus |
| trachea | uberon | UBERON:0003126 | trachea |
| bronchus | uberon | UBERON:0002185 | bronchus |
| lung | uberon | UBERON:0002048 | lung |
| vagina | uberon | UBERON:0000996 | vagina |
| urethra | uberon | UBERON:0000057 | urethra |
| liver | uberon | UBERON:0002107 | liver |
| kidney | uberon | UBERON:0002113 | kidney |
| nail | uberon | UBERON:0001705 | nail |
| dermal-epidermal junction | uberon | not found | not found (see note 3) |
| stratum basale of epidermis | uberon | UBERON:0002025 | stratum basale of epidermis |
| genitalia (queried as "external genitalia") | uberon | UBERON:0004176 | external genitalia |
| respiratory tract epithelium | uberon | UBERON:0004802 | respiratory tract epithelium |
| eyelid | uberon | UBERON:0001711 | eyelid |
| lacrimal gland | uberon | UBERON:0001817 | lacrimal gland |
| trunk | uberon | UBERON:0002100 | trunk |
| face | uberon | UBERON:0001456 | face |

Notes (UBERON):
1. "epidermis": no exact label in the top 5. Top hit was UBERON:0002025 "stratum basale of epidermis".
2. "oral mucosa": no exact label. Top hit was UBERON:0003343 "mucosa of oral region", the alternative named in the request. Also returned: UBERON:0003729 "mouth mucosa".
3. "dermal-epidermal junction": no exact label. The only hit was UBERON:0008877 "epidermal-dermal junction" (word order differs). The "basement membrane of epidermis" query also returned this as its top hit.

**CHEBI** (ontology=chebi)

| query | ontology | obo_id | label |
|---|---|---|---|
| carbamazepine | chebi | CHEBI:3387 | carbamazepine |
| allopurinol | chebi | CHEBI:40279 | allopurinol |
| oxypurinol | chebi | CHEBI:748196 | oxypurinol |
| lamotrigine | chebi | CHEBI:6367 | lamotrigine |
| phenytoin | chebi | CHEBI:8107 | phenytoin |
| phenobarbital | chebi | CHEBI:8069 | phenobarbital |
| nevirapine | chebi | CHEBI:63613 | nevirapine |
| sulfamethoxazole | chebi | CHEBI:9332 | sulfamethoxazole |
| co-trimoxazole | chebi | CHEBI:3770 | co-trimoxazole |
| oxcarbazepine | chebi | CHEBI:7824 | oxcarbazepine |
| abacavir | chebi | CHEBI:421707 | abacavir |
| dapsone | chebi | CHEBI:4325 | dapsone |
| methazolamide | chebi | CHEBI:6822 | Methazolamide |
| sulfasalazine | chebi | CHEBI:9334 | sulfasalazine |
| piroxicam | chebi | CHEBI:8249 | piroxicam |
| meloxicam | chebi | CHEBI:6741 | meloxicam |
| cyclosporin A | chebi | CHEBI:4031 | cyclosporin A |
| etanercept | chebi | CHEBI:4875 | etanercept |
| prednisolone | chebi | CHEBI:8378 | prednisolone |
| methylprednisolone | chebi | not found | not found (see note 4) |
| dexamethasone | chebi | CHEBI:41879 | dexamethasone |
| acetaminophen (paracetamol) | chebi | not found | not found (see note 5) |
| ibuprofen | chebi | CHEBI:5855 | ibuprofen |
| thalidomide | chebi | CHEBI:9513 | thalidomide |
| zonisamide | chebi | CHEBI:10127 | zonisamide |
| infliximab | chebi | CHEBI:749571 | infliximab |

Notes (CHEBI):
4. "methylprednisolone": no exact label. Top hit was CHEBI:6889 "methylprednisolone acetate".
5. "acetaminophen": no exact label. Top hit was CHEBI:46195 "paracetamol", the synonym given in the request.

**NCIT** (ontology=ncit)

| query | ontology | obo_id | label |
|---|---|---|---|
| Etanercept | ncit | NCIT:C2381 | Etanercept |
| Cyclosporine | ncit | NCIT:C406 | Cyclosporine |
| Immunoglobulin, Intravenous | ncit | not found | not found (see note 6) |
| Therapeutic Corticosteroid | ncit | NCIT:C211 | Therapeutic Corticosteroid |
| Methylprednisolone | ncit | NCIT:C647 | Methylprednisolone |
| Prednisolone | ncit | NCIT:C769 | Prednisolone |
| Dexamethasone | ncit | NCIT:C422 | Dexamethasone |
| Supportive Care | ncit | NCIT:C15747 | Supportive Care |
| Plasmapheresis | ncit | NCIT:C15304 | Plasmapheresis |
| Amniotic Membrane Transplantation | ncit | not found | not found (see note 7) |
| Wound Care | ncit | not found | not found (see note 8) |
| Infliximab | ncit | NCIT:C1789 | Infliximab |
| Thalidomide | ncit | NCIT:C870 | Thalidomide |
| Debridement | ncit | NCIT:C51682 | Debridement |
| Pain Therapy | ncit | NCIT:C15180 | Pain Therapy |
| Pain Management | ncit | NCIT:C201959 | Pain Management |
| Nutritional Support | ncit | NCIT:C15433 | Nutritional Support |
| Fluid Therapy | ncit | NCIT:C116537 | Fluid Therapy |
| Genetic Testing | ncit | NCIT:C15709 | Genetic Testing |
| Pharmacogenomic Test | ncit | NCIT:C68762 | Pharmacogenomic Test |
| Pharmacogenetic Test | ncit | NCIT:C68761 | Pharmacogenetic Test |
| Tofacitinib | ncit | NCIT:C95800 | Tofacitinib |
| Baricitinib | ncit | NCIT:C127012 | Baricitinib |
| Scleral Lens | ncit | NCIT:C209302 | Scleral Lens |
| Mechanical Ventilation | ncit | NCIT:C70909 | Mechanical Ventilation |
| Enteral Nutrition | ncit | not found | not found (see note 9) |
| Skin Biopsy | ncit | NCIT:C51692 | Skin Biopsy |

Notes (NCIT):
6. "Immunoglobulin, Intravenous": no exact label. Top hit was NCIT:C121331 "Intravenous Immunoglobulin Therapy". The fallback "Therapeutic Immune Globulin" returned an exact match: NCIT:C2701 "Therapeutic Immune Globulin".
7. "Amniotic Membrane Transplantation" returned zero hits. The fallback "Amniotic Membrane" had no exact label. Top hit was NCIT:C133317 "Inner Membrane Amniotic Membrane Tissue".
8. "Wound Care": no exact label. Top hit was NCIT:C116681 "Wound Care Management".
9. "Enteral Nutrition": no exact label. Top hit was NCIT:C204049 "Parenteral and Enteral Nutrition Supplier".

**NCBITaxon** (ontology=ncbitaxon)

| query | ontology | obo_id | label |
|---|---|---|---|
| Homo sapiens | ncbitaxon | NCBITaxon:9606 | Homo sapiens |
| Mus musculus | ncbitaxon | NCBITaxon:10090 | Mus musculus |
| Canis lupus familiaris | ncbitaxon | NCBITaxon:9615 | Canis lupus familiaris |
| Felis catus | ncbitaxon | NCBITaxon:9685 | Felis catus |
| Mycoplasmoides pneumoniae | ncbitaxon | NCBITaxon:2104 | Mycoplasmoides pneumoniae |
| Mycoplasma pneumoniae | ncbitaxon | not found | not found (see note 10) |
| Human alphaherpesvirus 1 | ncbitaxon | NCBITaxon:10298 | Human alphaherpesvirus 1 |
| Human immunodeficiency virus 1 | ncbitaxon | NCBITaxon:11676 | Human immunodeficiency virus 1 |
| Macaca mulatta | ncbitaxon | NCBITaxon:9544 | Macaca mulatta |
| Equus caballus | ncbitaxon | NCBITaxon:9796 | Equus caballus |
| Bos taurus | ncbitaxon | NCBITaxon:9913 | Bos taurus |

Note 10: "Mycoplasma pneumoniae": no exact label. Top hit was NCBITaxon:722438 "Mycoplasmoides pneumoniae FH".

**HGNC** (REST: https://rest.genenames.org/fetch/symbol/SYMBOL; ontology column shows the source; label is the returned symbol)

| query | ontology | obo_id | label |
|---|---|---|---|
| HLA-B | hgnc (REST) | HGNC:4932 | HLA-B |
| HLA-A | hgnc (REST) | HGNC:4931 | HLA-A |
| HLA-C | hgnc (REST) | HGNC:4933 | HLA-C |
| HLA-DRB1 | hgnc (REST) | HGNC:4948 | HLA-DRB1 |
| GNLY | hgnc (REST) | HGNC:4414 | GNLY |
| FAS | hgnc (REST) | HGNC:11920 | FAS |
| FASLG | hgnc (REST) | HGNC:11936 | FASLG |
| PRF1 | hgnc (REST) | HGNC:9360 | PRF1 |
| GZMB | hgnc (REST) | HGNC:4709 | GZMB |
| TNF | hgnc (REST) | HGNC:11892 | TNF |
| IL15 | hgnc (REST) | HGNC:5977 | IL15 |
| CYP2C9 | hgnc (REST) | HGNC:2623 | CYP2C9 |
| CYP2B6 | hgnc (REST) | HGNC:2615 | CYP2B6 |
| ANXA1 | hgnc (REST) | HGNC:533 | ANXA1 |
| FPR1 | hgnc (REST) | HGNC:3826 | FPR1 |
| RIPK3 | hgnc (REST) | HGNC:10021 | RIPK3 |
| MLKL | hgnc (REST) | HGNC:26617 | MLKL |
| IKZF1 | hgnc (REST) | HGNC:13176 | IKZF1 |
| PSORS1C1 | hgnc (REST) | HGNC:17202 | PSORS1C1 |
| HCP5 | hgnc (REST) | HGNC:21659 | HCP5 |
| EPHX1 | hgnc (REST) | HGNC:3401 | EPHX1 |
| IFNG | hgnc (REST) | HGNC:5438 | IFNG |
| LCN2 | hgnc (REST) | HGNC:6526 | LCN2 |
| IL13 | hgnc (REST) | HGNC:5973 | IL13 |
| PTGER3 | hgnc (REST) | HGNC:9595 | PTGER3 |
| TLR3 | hgnc (REST) | HGNC:11849 | TLR3 |
| CCL27 | hgnc (REST) | HGNC:10626 | CCL27 |
| RIPK1 | hgnc (REST) | HGNC:10019 | RIPK1 |
| JAK1 | hgnc (REST) | HGNC:6190 | JAK1 |
| STAT1 | hgnc (REST) | HGNC:11362 | STAT1 |
| NUDT15 | hgnc (REST) | HGNC:23063 | NUDT15 |
| ERAP1 | hgnc (REST) | HGNC:18173 | ERAP1 |

HCP5 is a long non-coding RNA (locus_type "RNA, long non-coding") per the REST record.

**Sources read**
- OLS4 search, one request per query: https://www.ebi.ac.uk/ols4/api/search?q=QUERY&ontology=ONT&rows=5&fieldList=obo_id,label (ONT = uberon, chebi, ncit, or ncbitaxon, as listed above; all returned HTTP 200).
- HGNC REST, one request per symbol: https://rest.genenames.org/fetch/symbol/SYMBOL (all returned HTTP 200).

All ontology identifiers are verified and literature coverage is thorough. Writing the report now.

# Comprehensive Research Report: Stevens-Johnson Syndrome (MONDO:0018229)

**Interpretation note (stated up front, per instructions):** The template lists this as a "Complex" disease with "causal gene(s): not recorded" yet asks me to "name its causal gene in the first paragraph." This is intrinsically contradictory because **Stevens-Johnson syndrome (SJS) has no causal gene in the Mendelian sense** — it is an acquired, immune-mediated adverse drug/infection reaction, not a monogenic disorder. What genetics contributes are strong **HLA class I susceptibility alleles** (most notably *HLA-B* [HGNC:4932], the gene encoding the MHC class I β-chain presenting the culprit drug) and drug-metabolism pharmacogenes such as *CYP2C9* (HGNC:2623). I therefore treat *HLA-B* as the principal "disease-associated gene" throughout, while making clear SJS is not inherited. All identifiers in the template (MONDO:0018229, OMIM:608579) are consistent with this entity, so I follow them. Evidence types are labeled as human-clinical, in vitro, model-organism, or computational/aggregated.

---

## 1. Disease Information

Stevens-Johnson syndrome (**MONDO:0018229**) is a rare, acute, life-threatening mucocutaneous reaction characterized by widespread keratinocyte death leading to epidermal detachment and erosion of two or more mucous membranes. It sits on a severity continuum with toxic epidermal necrolysis (TEN; MONDO:0019810), the two now regarded as one disease ("epidermal necrolysis") differing only in body-surface-area (BSA) of detachment. The widely used clinical classification (Bastuji-Garin et al., *Arch Dermatol* 1993, PMID 8420497) defines **SJS as <10% BSA detachment, SJS/TEN overlap 10–30%, and TEN >30%** ([PMID 8420497 mirror](https://www.qxmd.com/r/8420497)). The Mondo definition describes it as "a limited form of toxic epidermal necrolysis... involving less than 10% of the body surface area" ([Monarch/MONDO](https://conceptlibrary.saildatabank.com/api/v1/ontology/node/MONDO:0018229/)).

**Key identifiers (verified):**
- MONDO: **MONDO:0018229** (Stevens-Johnson syndrome)
- OMIM: **608579**
- Orphanet: **ORPHA:36426**
- ICD-10-CM: **L51.1** (billable) ([AAPC](https://www.aapc.com/codes/icd-10-codes/L51.1)); ICD-11: EB13.0
- MeSH: **D013262**
- Disease Ontology: **DOID:0050426**
- MedGen: linked via NIH GARD record 7700 ([rarediseases.info.nih.gov](https://rarediseases.info.nih.gov/assets/singles/7700.json))

**Synonyms:** Stevens-Johnson syndrome; dermatostomatitis, Stevens-Johnson type; erythema multiforme major (historical/deprecated — the 1993 classification separated SJS from EM major); febrile mucocutaneous syndrome. Related terms on the spectrum: toxic epidermal necrolysis (TEN, Lyell syndrome; MONDO:0019810), SJS/TEN overlap.

**Information source type:** The knowledge base here is built from **aggregated disease-level resources** (OMIM, Orphanet, Mondo) plus **human clinical literature** — registries (RegiSCAR, EuroSCAR, the US Nationwide Inpatient Sample), case series, and a small number of randomized/observational therapeutic studies. It is not derived from a single EHR cohort.

---

## 2. Etiology

**Primary causes.** SJS is overwhelmingly a **drug-induced** type IV (delayed, T-cell-mediated) hypersensitivity reaction; a minority of cases (more common in children) are triggered by infection. The EuroSCAR/RegiSCAR case-control program established the high-risk drug list. Mockenhaupt et al. (*J Invest Dermatol* 2008, "assessment of medication risks with emphasis on recently marketed drugs"; [archive-ouverte.unige.ch](https://archive-ouverte.unige.ch/unige:47156)) found the strongest associations among newer drugs for **nevirapine and lamotrigine**. Halevy et al. (EuroSCAR, *J Am Acad Dermatol* 2008, **PMID 17919772**) reported that **allopurinol is the single most common cause of SJS/TEN in Europe and Israel**.

**High-risk culprit drugs (human clinical):** allopurinol (CHEBI:40279) and its metabolite oxypurinol (CHEBI:748196); aromatic antiepileptics — carbamazepine (CHEBI:3387), lamotrigine (CHEBI:6367), phenytoin (CHEBI:8107), phenobarbital (CHEBI:8069), oxcarbazepine (CHEBI:7824), zonisamide (CHEBI:10127); sulfonamide antibiotics — sulfamethoxazole (CHEBI:9332)/co-trimoxazole (CHEBI:3770); nevirapine (CHEBI:63613); abacavir (CHEBI:421707); oxicam NSAIDs — piroxicam (CHEBI:8249), meloxicam (CHEBI:6741); dapsone (CHEBI:4325); sulfasalazine (CHEBI:9334). Risk is concentrated in the **first ~8 weeks** of exposure ([Mockenhaupt 2008](https://archive-ouverte.unige.ch/unige:47156)).

### Risk factors

**Genetic (HLA — strongest known, human clinical):**
- **HLA-B\*15:02** (HGNC:4932) — carbamazepine-induced SJS/TEN in Han Chinese/Southeast Asians. Chung et al., *Nature* 2004 (**PMID 15057820**) reported a near-complete association in Han Chinese ([PMID 15057820](https://pubmed.ncbi.nlm.nih.gov/15057820/)); allele frequency ~8.6% in Han Chinese. The positive predictive value is low (~3%), so the allele is necessary but not sufficient (per [2019 Nat Commun model work review](https://pmc.ncbi.nlm.nih.gov/articles/PMC6687717)).
- **HLA-A\*31:01** (HGNC:4931) — carbamazepine hypersensitivity in Europeans and Japanese (McCormack et al., incorporated into CPIC 2017 guidance; [CPIC HLA-CBZ-OXC](https://files.cpicpgx.org/data/guideline/publication/carbamazepine/2017/CPIC_HLA_CBZ_OXC_submitted_version.pdf)).
- **HLA-B\*58:01** (HGNC:4932) — allopurinol SCAR. Hung et al., *PNAS* 2005;102(11):4134–9 (DOI 10.1073/pnas.0409500102) reported it "an important genetic risk factor"; subsequent Han Chinese cohorts give an odds ratio of **580.3** (95% CI 34.4–9780.9) ([Duke Scholars record](https://scholars.duke.edu/publication/765038); [systematic review PMID 25965122](https://pubmed.ncbi.nlm.nih.gov/25965122/)).
- **HLA-B\*57:01** (HGNC:4932) — abacavir hypersensitivity (overlaps with SCAR spectrum).
- **CYP2C9\*3** (HGNC:2623) — reduced phenytoin metabolism increases phenytoin-SJS/TEN risk (Chung et al., *JAMA* 2014). Other pharmacogenes implicated: *CYP2B6* (HGNC:2615), *EPHX1* (HGNC:3401), *NUDT15* (HGNC:23063). Candidate region genes in the MHC include *PSORS1C1* (HGNC:17202) and *HCP5* (HGNC:21659).

**Environmental/host (human clinical):** older age, polypharmacy, HIV infection (markedly elevated risk — sources confirm incidence "significantly higher" in HIV, though I could not retrieve a precise fold-estimate, see [case report PMID 12728904](https://pubmed.ncbi.nlm.nih.gov/12728904/)), active malignancy (especially hematologic), systemic lupus/autoimmunity, radiotherapy, and renal impairment (raises oxypurinol levels → allopurinol risk). Female sex is slightly over-represented in most series.

**Gene–environment interaction (the defining feature):** SJS is the prototypical GxE disease — a specific HLA allele is pathogenic **only in the presence of the specific drug**. Carbamazepine causes SJS almost exclusively in HLA-B\*15:02 carriers; allopurinol in HLA-B\*58:01 carriers. The drug (or metabolite) is the environmental trigger that converts a genotype into disease. Chen et al., *NEJM* 2011 (**PMID 21428768**) prospectively screened 4,877 Taiwanese and withheld carbamazepine from HLA-B\*15:02-positive individuals: **no SJS/TEN occurred in the HLA-B\*15:02-negative patients given the drug** ([PMID 21848471 record / editorial 21428769](https://pubmed.ncbi.nlm.nih.gov/21848471/)), demonstrating the interaction clinically.

**Protective factors:** The principal "protective" factor is **absence of the risk HLA allele** combined with avoidance of the culprit drug; HLA-B\*15:02-negative status confers near-complete protection from carbamazepine-SJS specifically (Chen 2011). No validated dietary/lifestyle protective factors are established. (CTD/GxE databases not separately retrieved.)

---

## 3. Phenotypes

SJS is a multisystem mucocutaneous disease. For each phenotype below I give type, characteristics, and a verified HPO term. Frequencies are qualitative/approximate from clinical reviews (human clinical; e.g., [UK guidelines, Creamer 2016, BJD 174:1194](https://academic.oup.com/bjd/article/174/6/1194/6617016); [2024 review PMID 39141587](https://pubmed.ncbi.nlm.nih.gov/39141587/)) unless noted.

**Prodrome (symptoms, acute onset, 1–3 days before rash):**
- Fever — **HP:0001945 (Fever)**; near-universal, often >38–39°C
- Malaise — **HP:0033834 (Malaise)**
- Pain/burning of skin and eyes — **HP:0012531 (Pain)**; a classic early warning sign is skin pain out of proportion to visible rash

**Cutaneous (clinical signs/physical manifestations, acute, severe, progressive over days):**
- Erythema — **HP:0010783 (Erythema)**; dusky/purpuric macules, often starting on the trunk/face
- Atypical target lesions and macules — closest available HPO: maculopapular exanthema **HP:0040186 (Maculopapular exanthema)** / skin rash **HP:0000988 (Skin rash)** (no exact HPO term for "atypical target lesion")
- Purpura — **HP:0000979 (Purpura)**
- Blistering/bullae — **HP:0008066 (Abnormal blistering of the skin)**
- Epidermal necrosis — **HP:0034801 (Epidermal necrosis)**; full-thickness
- Skin detachment / positive Nikolsky sign — **HP:0032156 (Skin detachment)**; <10% BSA defines SJS (no exact HPO for "Nikolsky sign")
- Skin erosion — **HP:0200041 (Skin erosion)**

**Mucosal (clinical signs, acute, severe; mucosal involvement ≥2 sites is a defining feature, >90%):**
- Oral ulcers/stomatitis/cheilitis — **HP:0000155 (Oral ulcer)**, **HP:0010280 (Stomatitis)**, **HP:0100825 (Cheilitis)**
- Odynophagia/dysphagia — **HP:0032043 (Odynophagia)**, **HP:0002015 (Dysphagia)**
- Conjunctivitis/ocular surface disease — **HP:0000509 (Conjunctivitis)**, keratitis **HP:0000491 (Keratitis)**, photophobia **HP:0000613 (Photophobia)**
- Dysuria/urethral and genital erosions — **HP:0100518 (Dysuria)**

**Laboratory abnormalities (acute):**
- Anemia — **HP:0001903 (Anemia)**; lymphopenia (closest HPO: **HP:0001882 Decreased total leukocyte count** / **HP:0001875 Decreased total neutrophil count**)
- Elevated transaminases — **HP:0002910 (Elevated circulating hepatic transaminase concentration)**
- Hypoalbuminemia — **HP:0003073 (Hypoalbuminemia)**
- Acute kidney injury — **HP:0001919 (Acute kidney injury)**

**Systemic complications (acute → may be fatal):**
- Sepsis — **HP:0100806 (Sepsis)**; the leading cause of death
- Pneumonia / airway sloughing — **HP:0002090 (Pneumonia)**

**Long-term sequelae (chronic, in survivors):**
- Ocular: dry eye/keratoconjunctivitis sicca **HP:0001097 (Keratoconjunctivitis sicca)**, symblepharon **HP:0430007 (Symblepharon)**, trichiasis **HP:0001128 (Trichiasis)**, corneal opacity **HP:0007957 (Corneal opacity)**, visual impairment **HP:0000505 (Visual impairment)**. Ocular sequelae affect ~35–60% of survivors ([Orphanet J Rare Dis review](https://ojrd.biomedcentral.com/counter/pdf/10.1186/1750-1172-5-39); [JAMA Dermatol 2021 survey, 59.5% ocular](https://pmc.ncbi.nlm.nih.gov/articles/PMC8100906))
- Cutaneous: dyspigmentation — **HP:0000953 (Hyperpigmentation of the skin)**, **HP:0001010 (Hypopigmentation of the skin)**; nail dystrophy **HP:0008404 (Nail dystrophy)** / anonychia **HP:0001798 (Anonychia)**; alopecia **HP:0001596 (Alopecia)** (cutaneous problems in 84.3% of survivors, [JAMA Dermatol 2021](https://pmc.ncbi.nlm.nih.gov/articles/PMC8100906))
- Mucosal strictures: esophageal **HP:0002043 (Esophageal stricture)**, vaginal **HP:0025416 (Vaginal stricture)**, urethral **HP:0012227 (Urethral stricture)**; xerostomia **HP:0000217 (Xerostomia)**
- Respiratory: bronchiolitis obliterans — **HP:0011946 (Bronchiolitis obliterans)**

**Quality of life (per-phenotype, human clinical):** The 2021 JAMA Dermatology survey of 121 adult survivors found the dominant QoL burdens were ocular (59.5%), oral mucosal (50.8%), and cutaneous (84.3%) sequelae, plus **high rates of depression and anxiety** ([PMC8100906](https://pmc.ncbi.nlm.nih.gov/articles/PMC8100906)). Ocular damage is described as "the most disabling long-term sequela" ([Orphanet J Rare Dis](https://ojrd.biomedcentral.com/counter/pdf/10.1186/1750-1172-5-39)). Standardized instrument scores (EQ-5D/SF-36) were not retrievable in this session.

---

## 4. Genetic/Molecular Information

**Causal genes:** None in the Mendelian sense (SJS is acquired). The disease-associated loci are **HLA class I alleles** and drug-metabolism genes.

**Pathogenic/risk variants (human clinical; these are HLA allele associations, not ACMG-classified germline pathogenic variants):**
| Allele/variant | Gene (HGNC) | Drug | Population | Evidence |
|---|---|---|---|---|
| HLA-B\*15:02 | HLA-B (HGNC:4932) | carbamazepine, phenytoin, oxcarbazepine, lamotrigine | Han Chinese, SE Asian | [PMID 15057820](https://pubmed.ncbi.nlm.nih.gov/15057820/); [PMID 21428768](https://pubmed.ncbi.nlm.nih.gov/21428768/) |
| HLA-A\*31:01 | HLA-A (HGNC:4931) | carbamazepine | European, Japanese | [CPIC 2017](https://files.cpicpgx.org/data/guideline/publication/carbamazepine/2017/CPIC_HLA_CBZ_OXC_submitted_version.pdf) |
| HLA-B\*58:01 | HLA-B (HGNC:4932) | allopurinol | Han Chinese, Thai, Korean, European | PNAS 2005 DOI 10.1073/pnas.0409500102; [PMID 25965122](https://pubmed.ncbi.nlm.nih.gov/25965122/) |
| HLA-B\*57:01 | HLA-B (HGNC:4932) | abacavir (SCAR spectrum) | multiple | [JCI model work](https://pmc.ncbi.nlm.nih.gov/articles/PMC6025983) |
| CYP2C9\*3 (reduced-function) | CYP2C9 (HGNC:2623) | phenytoin | multiple | JAMA 2014 (Chung et al.) |

- **Variant type/class:** These are germline **HLA allelic polymorphisms** (sequence variants defining serologic/molecular HLA types), not loss-of-function mutations. *CYP2C9\*3* is a reduced-function missense variant.
- **Allele frequency (gnomAD-type population data):** HLA-B\*15:02 ~8.6% Han Chinese, near-absent in Europeans; HLA-B\*58:01 varies ~7–20% across Asian populations; these drive the ancestry-specific screening recommendations ([CPIC](https://files.cpicpgx.org/data/guideline/publication/carbamazepine/2017/CPIC_HLA_CBZ_OXC_submitted_version.pdf)).
- **Somatic vs germline:** Germline (HLA type is inherited). The *disease* is not inherited; the genotype only confers susceptibility.
- **Functional consequence:** Not loss/gain of function in the classical sense — the risk HLA molecule **presents the drug (or drug-peptide complex) to CD8⁺ T cells**, a neo-antigen-like gain of immunogenic function specific to that drug (see §6).

**Modifier genes:** *ERAP1* (HGNC:18173, peptide trimming for MHC-I loading), *PSORS1C1* (HGNC:17202), *HCP5* (HGNC:21659, an MHC lncRNA in linkage with HLA-B\*57:01), *IKZF1* (HGNC:13176, reported GWAS association with SCAR). T-cell-receptor usage is itself a determinant: specific "public" TCRs are shared among carbamazepine-SJS patients ([Nat Commun 2019](https://pmc.ncbi.nlm.nih.gov/articles/PMC6687717)).

**Epigenetic information / chromosomal abnormalities:** No established disease-specific DNA-methylation signature or chromosomal abnormality; SJS is not a structural/cytogenetic disorder. (ENCODE/DECIPHER queries not applicable.)

---

## 5. Environmental Information

- **Environmental factors (primary driver):** systemic **medications** (see §2 list) are the dominant environmental cause; the culprit drug/metabolite is the proximate trigger. Oxypurinol (CHEBI:748196), the active allopurinol metabolite, accumulates in renal impairment and is the immunogenic species for allopurinol-SCAR.
- **Lifestyle factors:** No established causal role for smoking, diet, alcohol, or exercise. Polypharmacy increases cumulative exposure risk.
- **Infectious agents (triggers, especially in children):** ***Mycoplasma pneumoniae*** (NCBITaxon:2104; now *Mycoplasmoides pneumoniae*) is the best-documented infectious trigger — in pediatric cases this is increasingly classified as a distinct entity, reactive infectious mucocutaneous eruption (RIME/MIRM), though older literature labels it SJS. Herpes simplex virus (Human alphaherpesvirus 1, NCBITaxon:10298) more classically triggers erythema multiforme than SJS. HIV-1 (NCBITaxon:11676) infection is a major **host susceptibility** amplifier rather than a direct trigger ([case report PMID 12728904](https://pubmed.ncbi.nlm.nih.gov/12728904/)).

---

## 6. Mechanism / Pathophysiology

### Causal chain (initiating lesion → clinical manifestation)

1. A susceptible individual carrying a specific risk **HLA class I allele** (e.g., HLA-B\*15:02) is exposed to the culprit **drug** (e.g., carbamazepine), **which leads to** the drug (or a reactive metabolite) binding non-covalently within the peptide-binding groove of the HLA molecule. Wei et al. (*J Allergy Clin Immunol* 2012, PMID 22322005) showed the "endogenous peptide-loaded HLA-B\*1502 molecule presented CBZ to CTLs without... intracellular drug metabolism or antigen processing," implicating residues Asn63, Ile95, Leu156 (in vitro/human) ([record](https://katalog.lib.cas.cz/KNAV/EdsRecord/cmedm,22322005)).
2. The drug–HLA complex (an altered-self/neoantigen surface) **is presented to drug-specific CD8⁺ cytotoxic T lymphocytes** via a restricted/"public" T-cell receptor repertoire (GO:0002474 antigen processing and presentation of peptide antigen via MHC class I; GO:0050852 T cell receptor signaling pathway), **which results in** clonal activation of CD8⁺ CTLs and recruitment of NK and NKT cells — a **type IV hypersensitivity response** (GO:0001806).
3. Activated CTLs and NK cells **release cytotoxic effector molecules**, foremost **granulysin** (GNLY, HGNC:4414). Chung et al. (*Nat Med* 2008, **PMID 19029983**) identified a 15-kDa secretory granulysin as "the most highly expressed cytotoxic molecule," far exceeding perforin, granzyme B, and soluble FasL in blister fluid, and showed its depletion abolishes blister-fluid cytotoxicity ([Springer](https://link.springer.com/article/10.1038/nm.1884)).
4. Secreted granulysin (plus perforin PRF1/granzyme B GZMB, and Fas–FasL engagement) **triggers disseminated keratinocyte death** (GO:0097283 keratinocyte apoptotic process; GO:0006915 apoptotic process; GO:0036337 Fas signaling pathway). Viard et al. (*Science* 1998, **PMID 9774279**) demonstrated keratinocytes in TEN express lytically active FasL and that "Fas-FasL interactions are directly involved in the epidermal necrolysis" ([PMID 9774279](https://pubmed.ncbi.nlm.nih.gov/9774279/)).
5. In parallel/branch, annexin A1 (ANXA1, HGNC:533) released from monocytes engages the formyl peptide receptor 1 (FPR1, HGNC:3826) on keratinocytes **to drive necroptosis** (RIPK1/RIPK3/MLKL axis; GO:0070266 necroptotic process) — Saito et al. proposed this as a parallel death pathway (mechanism inferred from in vitro + mouse work; I could not fully retrieve the 2014 Sci Transl Med primary abstract this session, so this step is flagged as **partially inferred**).
6. Amplifying cytokines — **TNF** (HGNC:11892; GO:0033209 TNF-mediated signaling), **IFN-γ** (IFNG, HGNC:5438), and **IL-15** (IL15, HGNC:5977) — potentiate CTL/NK cytotoxicity. Su et al. (*J Invest Dermatol* 2017, **PMID 28011147**) showed IL-15 correlates with severity (r=0.401) and mortality (adjusted OR 1.10) and "enhance[s] cytotoxicity of cultured natural killer cells and blister cells" (human + in vitro) ([PMC5567821](https://pmc.ncbi.nlm.nih.gov/articles/PMC5567821/)).
7. Massive keratinocyte apoptosis/necroptosis **leads to** full-thickness epidermal necrosis, dermo-epidermal separation, and sloughing → **clinical epidermal detachment, mucosal erosion, barrier loss**, fluid/electrolyte loss, and susceptibility to sepsis (the terminal step and leading cause of death).

### Checklist coverage
- **Molecular pathways:** TCR/HLA-I presentation → CTL activation (GO:0050852); Fas signaling (GO:0036337); TNF signaling (GO:0033209); necroptosis (RIPK1 HGNC:10019 / RIPK3 HGNC:10021 / MLKL HGNC:26617); JAK-STAT (JAK1 HGNC:6190, STAT1 HGNC:11362) downstream of IFN-γ — the rationale for emerging JAK inhibitor use.
- **Cellular processes:** keratinocyte apoptosis (GO:0097283) and necroptosis (GO:0070266); T-cell-mediated cytotoxicity (GO:0001913); NK-cell cytotoxicity (GO:0042267); cytokine production (GO:0001816).
- **Protein dysfunction:** altered-self presentation by HLA-B (gain of immunogenic function via drug binding, not misfolding); granulysin acting as a soluble cytolytic effector.
- **Immune involvement:** classic **type IV (delayed) drug hypersensitivity** (GO:0001806), CD8-dominant.
- **Tissue damage:** cytotoxic keratinocyte death → necrolysis; secondary barrier failure.
- **Molecular profiling:** blister-cell transcriptomics identified granulysin as top cytotoxic transcript ([Nat Med 2008](https://link.springer.com/article/10.1038/nm.1884)); serum proteomic screening of 28 factors highlighted IL-6, IL-8, IL-15, TNF-α, granulysin ([Su 2017](https://pmc.ncbi.nlm.nih.gov/articles/PMC5567821/)). No established metabolomic/lipidomic signature retrieved.

**Upstream vs downstream:** HLA–drug–TCR recognition is upstream/initiating; granulysin/Fas/TNF-mediated keratinocyte death is downstream/effector. **Cell types (CL):** keratinocyte (CL:0000312), CD8⁺ αβ cytotoxic T cell (CL:0000794), natural killer cell (CL:0000623), mature NKT cell (CL:0000814), monocyte (CL:0000576)/CD14⁺ monocyte (CL:0001054). **Subcellular (GO cellular component):** MHC class I protein complex (GO:0042612), cytolytic granule (GO:0044194), plasma membrane (GO:0005886), extracellular region (GO:0005576, secreted granulysin).

---

## 7. Anatomical Structures Affected

- **Organ level (primary):** skin of body (UBERON:0002097), specifically the epidermis (skin epidermis UBERON:0001003) and the dermo-epidermal junction (epidermal-dermal junction UBERON:0008877); mucous membranes (mucosa UBERON:0000344). **Secondary/complication organ involvement:** eye (UBERON:0000970) — conjunctiva (UBERON:0001811), cornea (UBERON:0000964), eyelid (UBERON:0001711), lacrimal gland (UBERON:0001817); oral cavity/lip (UBERON:0001833); esophagus (UBERON:0001043); respiratory tract epithelium (UBERON:0004802), trachea (UBERON:0003126), bronchus (UBERON:0002185), lung (UBERON:0002048); urogenital — vagina (UBERON:0000996), urethra (UBERON:0000057), external genitalia (UBERON:0004176); nails (UBERON:0001705); and systemically liver (UBERON:0002107) and kidney (UBERON:0002113).
- **Body systems:** integumentary (primary), ocular, gastrointestinal/mucosal, respiratory, genitourinary; systemic (sepsis, fluid/electrolyte).
- **Tissue/cell level:** stratified squamous epithelium; keratinocytes (CL:0000312) are the target cell; basal layer (stratum basale of epidermis UBERON:0002025) separation causes detachment; conjunctival (CL:1000432) and corneal (CL:0000575) epithelial cells in ocular disease. Effector infiltrate: CD8⁺ cytotoxic T cells (CL:0000794), NK cells (CL:0000623), monocytes (CL:0000576).
- **Subcellular:** MHC class I complex (GO:0042612), cytolytic granules (GO:0044194), plasma-membrane death receptors (GO:0005886).
- **Localization/laterality:** lesions begin centrally (face UBERON:0001456, trunk UBERON:0002100) and spread; mucosal and skin involvement is characteristically **bilateral/symmetric and generalized** rather than focal.

---

## 8. Temporal Development

- **Onset:** Any age; drug-induced disease peaks in adults/older adults, infection-associated disease more in children. **Acute onset**, typically **4–28 days (up to ~8 weeks) after first exposure** to the culprit drug (shorter on re-exposure) ([Mockenhaupt 2008](https://archive-ouverte.unige.ch/unige:47156); UK guidelines [Creamer 2016](https://academic.oup.com/bjd/article/174/6/1194/6617016)).
- **Progression/stages:** (1) prodrome (fever, malaise, skin pain, 1–3 days); (2) acute eruptive phase with rapid progression of erythema → blistering → detachment over several days; (3) plateau/maximal detachment; (4) re-epithelialization over ~1–3 weeks in survivors. Disease is **self-limited if the culprit drug is stopped** but can be rapidly fatal in the acute phase.
- **Course pattern:** monophasic/acute (not relapsing-remitting), though **recurrence can occur on re-exposure** to the same or cross-reactive drug.
- **Critical period / window of intervention:** **Immediate withdrawal of the culprit drug** is the single most important intervention; earlier withdrawal correlates with better survival (human clinical, [UK guidelines](https://academic.oup.com/bjd/article/174/6/1194/6617016)).
- **Remission:** acute disease resolves (treatment-aided + supportive); long-term sequelae (§3) persist in many survivors.

---

## 9. Inheritance and Population

- **Epidemiology (incidence):** US Nationwide Inpatient Sample 2009–2012 (Hsu et al., *J Invest Dermatol* 2016) reported adult incidence ~**9.2 SJS**, ~1.6 SJS/TEN, and ~1.9 TEN cases per million adults per year ([HERO abstract](https://hero.epa.gov/hero/index.cfm/reference/details/reference_id/3128356)). Pediatric incidence (companion study, *J Am Acad Dermatol* 2017, **PMID 28285784**): ~5.3 SJS, 0.8 SJS/TEN, 0.4 TEN per million children/year. Overall SJS/TEN incidence is generally cited at ~1–7 per million per year.
- **Inheritance pattern:** **Not inherited** — SJS is a multifactorial acquired reaction. Susceptibility HLA alleles are inherited (Mendelian, co-dominant HLA), but carrying them does not cause disease without the drug. There is no penetrance/expressivity/anticipation/mosaicism in the classic sense; the HLA risk-allele **penetrance for disease is very low** (PPV ~3% for HLA-B\*15:02/carbamazepine).
- **Carrier/allele frequency:** HLA-B\*15:02 ~8.6% Han Chinese (near-absent in Europeans); HLA-B\*58:01 frequent in Han Chinese/Thai/Korean — basis of founder-effect-like population concentration of specific drug risks.
- **Population demographics:** Strong **ancestry-dependent variation** driven by HLA allele frequencies — carbamazepine-SJS is a major problem in Southeast/East Asia, less so in Europe. **Sex:** slight female predominance in most series. **Age:** incidence and mortality rise with age; HIV-positive and elderly/comorbid populations over-represented.

---

## 10. Diagnostics

Diagnosis is **clinical + histopathologic** (human clinical; [UK guidelines Creamer 2016](https://academic.oup.com/bjd/article/174/6/1194/6617016); [StatPearls NBK459323](https://www.ncbi.nlm.nih.gov/books/NBK459323/)).

- **Clinical criteria:** Bastuji-Garin 1993 classification (PMID 8420497) by BSA detachment (SJS <10%, overlap 10–30%, TEN >30%) plus ≥2 mucosal sites. Positive Nikolsky and Asboe-Hansen signs.
- **Biopsy / histopathology (confirmatory):** **full-thickness epidermal necrosis with subepidermal detachment and sparse dermal lymphocytic infiltrate**; apoptotic keratinocytes. Urgent **frozen section** can confirm full-thickness necrosis rapidly ([StatPearls](https://www.ncbi.nlm.nih.gov/books/NBK459323/); [DermNet](https://pro.dermnetnz.org/reactions/sjs-ten.html)). **Direct immunofluorescence is negative** (distinguishes from autoimmune bullous disease) ([DermNet](https://pro.dermnetnz.org/reactions/sjs-ten.html)). NCIT: Skin Biopsy (NCIT:C51692).
- **Laboratory:** CBC (anemia, lymphopenia/leukopenia), electrolytes, renal and hepatic panels, albumin, bicarbonate, glucose, urea — several feed SCORTEN.
- **Biomarkers:** elevated serum/blister **granulysin**, **IL-15**, TNF-α, IL-6/IL-8 track severity (research/prognostic, not yet standard diagnostic tests) ([Su 2017 PMID 28011147](https://pmc.ncbi.nlm.nih.gov/articles/PMC5567821/)). Serum granulysin has been explored as an early point-of-care marker.
- **Genetic/pharmacogenomic testing:** Single-allele **HLA typing** (HLA-B\*15:02, HLA-A\*31:01, HLA-B\*58:01) is used **pre-prescription for risk prediction, not for diagnosis** of an active case. CPIC provides genotype-guided prescribing guidance ([CPIC HLA-CBZ-OXC 2017](https://files.cpicpgx.org/data/guideline/publication/carbamazepine/2017/CPIC_HLA_CBZ_OXC_submitted_version.pdf)). NCIT: Genetic Testing (NCIT:C15709), Pharmacogenomic Test (NCIT:C68762), Pharmacogenetic Test (NCIT:C68761). WGS/WES/CMA/karyotype/FISH/mtDNA/repeat-expansion testing are **not applicable** (not a genomic structural disease).
- **Differential diagnosis:** staphylococcal scalded skin syndrome (MONDO:0018181 — superficial, not full-thickness, necrosis; children), erythema multiforme major (MONDO:0006545 — acral targets, HSV-related, less mucosal/systemic), DRESS (closest MONDO: drug rash with eosinophilia and systemic symptoms, MONDO:0015340), acute generalized exanthematous pustulosis, autoimmune bullous diseases (DIF-positive), thermal/chemical burns, paraneoplastic pemphigus.
- **Severity/prognostic scoring:** **SCORTEN** (Bastuji-Garin et al., *J Invest Dermatol* 2000, **PMID 10951229**) assigns 1 point each for age ≥40, associated malignancy, heart rate ≥120, BSA detachment >10%, serum urea, bicarbonate, glucose; predicted mortality rises from ~3.2% (0–1) to >90% (≥5) ([MSD Manuals table](https://www.msdmanuals.com/professional/multimedia/table/severity-of-illness-score-for-toxic-epidermal-necrolysis-scorten)).

---

## 11. Outcome/Prognosis

- **Mortality (human clinical):** Hsu et al. 2016 (US inpatient) adjusted in-hospital mortality ~**4.8% SJS, 19.4% SJS/TEN, 14.8% TEN** ([HERO](https://hero.epa.gov/hero/index.cfm/reference/details/reference_id/3128356)). TEN mortality in some series reaches 30–50%. SCORTEN predicts individual mortality (§10).
- **Cause of death:** predominantly **sepsis** (HP:0100806), multi-organ failure, and fluid/electrolyte derangement during the acute phase.
- **Prognostic factors:** older age, greater BSA detachment, malignancy, comorbidity burden, infection, renal failure, delayed drug withdrawal ([Hsu 2016](https://hero.epa.gov/hero/index.cfm/reference/details/reference_id/3128356)); **IL-15** level as a prognostic biomarker (adjusted OR 1.10 for mortality, [Su 2017](https://pmc.ncbi.nlm.nih.gov/articles/PMC5567821/)).
- **Morbidity/disability (survivors):** long-term ocular disease (~35–60%), chronic skin dyspigmentation/scarring/nail loss, mucosal strictures, bronchiolitis obliterans, chronic pain, and significant psychological morbidity (depression/anxiety) ([JAMA Dermatol 2021, PMC8100906](https://pmc.ncbi.nlm.nih.gov/articles/PMC8100906); [Orphanet J Rare Dis](https://ojrd.biomedcentral.com/counter/pdf/10.1186/1750-1172-5-39)).
- **Recovery:** survivors re-epithelialize over weeks; recovery of skin is generally good but mucosal/ocular sequelae are frequently permanent. **Costs/LOS:** SJS ~9.8 days/~$21,400; SJS-TEN/TEN >16 days/~$54,000–59,000 ([Hsu 2016](https://hero.epa.gov/hero/index.cfm/reference/details/reference_id/3128356)).

---

## 12. Treatment

**Cornerstones (human clinical; [UK guidelines Creamer 2016](https://academic.oup.com/bjd/article/174/6/1194/6617016)):** (1) **immediate withdrawal of the culprit drug**; (2) **supportive care** (NCIT:C15747 Supportive Care) in a burns/ICU setting — fluid/electrolyte replacement (Fluid Therapy NCIT:C116537), temperature control, wound care (Wound Care Management NCIT:C116681), nutritional support (NCIT:C15433), pain management (Pain Therapy NCIT:C15180 / Pain Management NCIT:C201959), infection surveillance, airway support/mechanical ventilation (NCIT:C70909) if needed; (3) **multidisciplinary** ophthalmology, urology/gynecology, and skin care to limit sequelae.

**Immunomodulatory/systemic therapies (evidence mixed; no universally agreed standard):**
- **Etanercept** (TNF-α antagonist; CHEBI:4875, NCIT:C2381) — Wang et al., *J Clin Invest* 2018 (**PMID 29400697**, NCT01276314), open-label RCT of 96 SJS-TEN patients: median skin-healing **14 vs 19 days** vs corticosteroids (P=0.010), lower GI hemorrhage (2.6% vs 18.2%), and reduced SCORTEN-predicted mortality ([PMID 29400697](https://pubmed.ncbi.nlm.nih.gov/29400697/)).
- **Cyclosporine** (cyclosporin A; CHEBI:4031, NCIT:C406) — Zimmermann et al. meta-analysis (*JAMA Dermatol* 2017, **PMID 28329382**, 96 studies/3,248 patients) found glucocorticoids and cyclosporine "the most promising"; cyclosporine OR 0.1 (95% CI 0.0–0.4) for mortality in individual-patient analysis ([PMC5817620](https://pmc.ncbi.nlm.nih.gov/articles/PMC5817620)). González-Herrada et al. 2017 (*J Invest Dermatol*, DOI 10.1016/j.jid.2017.05.022) observational data suggested mortality reduction (IV risk ratio 0.09) — but a 2021 JAMA Dermatology multicenter cohort found **no significant 6-week mortality difference** and more infections, so the evidence is not definitive.
- **Corticosteroids** (Therapeutic Corticosteroid NCIT:C211; methylprednisolone CHEBI:6889/NCIT:C647, prednisolone CHEBI:8378/NCIT:C769, dexamethasone CHEBI:41879/NCIT:C422) — commonly used, rated "promising" by the 2017 meta-analysis but controversial (infection/delayed healing risk).
- **IVIG** (Therapeutic Immune Globulin NCIT:C2701; Intravenous Immunoglobulin Therapy NCIT:C121331) — mechanistic rationale from Viard 1998 (Fas blockade, **PMID 9774279**), but the 2017 meta-analysis reported **no beneficial mortality effect** ([PMC5817620](https://pmc.ncbi.nlm.nih.gov/articles/PMC5817620)).
- **Other/experimental:** plasmapheresis (NCIT:C15304), infliximab (CHEBI:749571, NCIT:C1789), thalidomide (CHEBI:9513, NCIT:C870 — *harmful*, a trial showed increased mortality and it is contraindicated), and **JAK inhibitors** (tofacitinib NCIT:C95800, baricitinib NCIT:C127012) emerging on the IFN-γ/JAK-STAT rationale (early reports).
- **Ocular:** acute **amniotic membrane transplantation** and later scleral lenses (NCIT:C209302) to limit/treat ocular sequelae.

**Pharmacogenomics (prevention-oriented, see §13):** genotype-guided avoidance is the key "treatment" — e.g., CPIC advises **not** prescribing carbamazepine to HLA-B\*15:02-positive, carbamazepine-naïve patients, and avoiding allopurinol in HLA-B\*58:01-positive patients ([CPIC 2017](https://files.cpicpgx.org/data/guideline/publication/carbamazepine/2017/CPIC_HLA_CBZ_OXC_submitted_version.pdf)).

**Treatment strategy:** culprit-drug withdrawal + burns-unit supportive care is universal; systemic immunomodulation (etanercept or cyclosporine favored by recent data) is adjunctive and individualized by SCORTEN and comorbidity.

---

## 13. Prevention

- **Primary prevention (most effective, human clinical):** **Pharmacogenomic screening + drug avoidance.** The FDA label requires HLA-B\*15:02 testing before carbamazepine in patients of at-risk Asian ancestry, advising against use in positives ([CPIC/NBK321445](https://www.ncbi.nlm.nih.gov/books/NBK321445/)). Chen et al. 2011 (**PMID 21428768**) prospectively showed HLA-B\*15:02 screening with avoidance **prevented carbamazepine-SJS/TEN** in a Taiwanese cohort. Analogous: HLA-B\*58:01 before allopurinol (CPIC; ACR conditional recommendation for Han Chinese/Korean/Thai), HLA-A\*31:01 informs carbamazepine use in Europeans/Japanese. Avoiding unnecessary high-risk drugs and cross-reactive aromatic anticonvulsants is also primary prevention.
- **Secondary prevention:** early recognition of prodrome (skin pain, mucosal lesions) and **immediate drug cessation**; patient drug-allergy documentation/alerts to prevent re-exposure.
- **Tertiary prevention (limiting sequelae):** acute ophthalmology involvement ± amniotic membrane transplantation to prevent blinding ocular scarring; mucosal care to prevent strictures; psychological support.
- **Counseling:** once a culprit is identified, lifelong avoidance of that drug and chemically related agents; family HLA screening may be considered for shared high-risk alleles before prescribing the same drug class. NCIT: Genetic Testing (NCIT:C15709), Pharmacogenomic/Pharmacogenetic Test (NCIT:C68762/C68761).
- **Immunization/public health:** not applicable (no vaccine; drug-regulatory labeling and prescriber education are the public-health levers).

---

## 14. Other Species / Natural Disease

- **Taxonomy:** The disease as defined is essentially a **human (Homo sapiens, NCBITaxon:9606)** entity, because it depends on human HLA alleles and specific human drug exposures.
- **Natural disease in animals:** True SJS/TEN as a spontaneous HLA-restricted drug reaction is **not well established in companion animals**; erythema-multiforme/TEN-like drug and infection reactions are described in dogs (*Canis lupus familiaris*, NCBITaxon:9615) and cats (*Felis catus*, NCBITaxon:9685) in veterinary dermatology, but mechanistic equivalence to human HLA-driven SJS is not demonstrated. I did not retrieve an OMIA entry in this session, so a specific veterinary ortholog-disease link is **not confirmed**.
- **Comparative biology / orthologs:** mouse (*Mus musculus*, NCBITaxon:10090) lacks human HLA, which is why humanized transgenic models are required (§15). Orthologous effector genes exist across mammals (e.g., Fas/FasL, granzymes), but **granulysin (GNLY) has no direct mouse ortholog** — a key comparative limitation.
- **Zoonosis/transmission:** Not applicable (non-communicable immune reaction).

---

## 15. Model Organisms

- **Humanized transgenic mice (mammalian; primary model):** HLA transgenic mice on C57BL/6 background reproduce drug-specific T-cell activation.
  - **HLA-B\*15:02 transgenic (often H-2KbDb-knockout) mice** + oral carbamazepine + adoptive transfer of "public" drug-specific TCR-expressing T cells develop **multi-organ injury and SCAR-like features (hair loss, erythema, inflammation)**; mice tolerate carbamazepine without the T-cell transfer ([Nat Commun 2019, PMC6687717](https://pmc.ncbi.nlm.nih.gov/articles/PMC6687717)).
  - **HLA-B\*57:01 transgenic mice** model abacavir reactivity: abacavir activates CD8⁺ T cells in vitro HLA-B\*57:01-dependently; in vivo skin reactions with dermal CD8⁺ infiltrate appear when CD4⁺ T cells are depleted or PD-1 is knocked out ([JCI 2018, PMC6025983](https://pmc.ncbi.nlm.nih.gov/articles/PMC6025983)).
- **Genetic model types:** transgenic (HLA knock-in on MHC-I-null background), humanized; conditional CD4-depletion or PD-1-knockout variants to unmask disease.
- **In vitro models (human):** patient blister-fluid cells and cultured keratinocyte cytotoxicity assays (used in Chung 2008/Su 2017); lymphocyte transformation tests.
- **Phenotype recapitulation & limitations:** Models reproduce the **HLA-restricted, drug-specific CD8⁺ T-cell activation** and SCAR-like skin pathology, validating the mechanism — but require artificial manipulation (T-cell transfer, CD4 depletion, PD-1 loss) to overcome tolerance, do **not** fully reproduce the fulminant human epidermal detachment, and **cannot model granulysin** biology (no mouse ortholog). Thus mice are strong for mechanism/immunogenetics but weak as full disease-severity models.
- **Resources:** NIH Technology Transfer lists both HLA-B\*57:01 and HLA-B\*15:02 C57BL/6 transgenic lines ([techtransfer.nih.gov/tech/tab-4878](https://www.techtransfer.nih.gov/tech/tab-4878)). (MGI/IMPC-specific allele IDs not separately retrieved this session.)

---

## Summary of Key Evidence (PMIDs verified this session)

| Finding | Citation | PMID/DOI | Evidence type |
|---|---|---|---|
| HLA-B\*15:02 marks carbamazepine-SJS (Han Chinese) | Chung, Nature 2004 | PMID 15057820 | human clinical |
| Prospective HLA-B\*15:02 screening prevents SJS/TEN | Chen, NEJM 2011 | PMID 21428768 | human clinical (prospective) |
| HLA-B\*58:01 marks allopurinol-SCAR | Hung, PNAS 2005 | 10.1073/pnas.0409500102 | human clinical |
| Direct HLA-B\*1502–carbamazepine–TCR presentation | Wei, JACI 2012 | PMID 22322005 | in vitro/human |
| Granulysin = key keratinocyte-death mediator | Chung, Nat Med 2008 | PMID 19029983 | human + mouse |
| Fas–FasL in TEN; IVIG rationale | Viard, Science 1998 | PMID 9774279 | in vitro/human pilot |
| IL-15 drives severity/mortality | Su, JID 2017 | PMID 28011147 | human + in vitro |
| SCORTEN prognostic score | Bastuji-Garin, JID 2000 | PMID 10951229 | human clinical |
| SJS/TEN classification by BSA | Bastuji-Garin, Arch Dermatol 1993 | PMID 8420497 | expert consensus |
| Allopurinol most common cause (Europe/Israel) | Halevy/EuroSCAR, JAAD 2008 | PMID 17919772 | human clinical |
| Etanercept RCT vs corticosteroids | Wang, JCI 2018 | PMID 29400697 | human RCT |
| Immunomodulator meta-analysis | Zimmermann, JAMA Dermatol 2017 | PMID 28329382 | meta-analysis |
| US incidence/mortality | Hsu, JID 2016 (adults) / PMID 28285784 (peds) | — / 28285784 | aggregated registry |

---

### Gaps / items I could not fully retrieve this session (flagged honestly)
- The **Saito et al. annexin-A1/FPR1 necroptosis** primary abstract (*Sci Transl Med* 2014) — mechanism described from secondary reviews; the specific step is marked **inferred**.
- A precise **HIV fold-increase** figure for SJS risk and the **Canavan RIME systematic review** — not confirmed; stated qualitatively only.
- **Mockenhaupt 2008 JID** and **Creamer 2016 UK guideline** exact PMIDs were not returned (cited by DOI/record instead).
- No validated **metabolomic/lipidomic/single-cell/spatial** signatures were found specific to SJS; OMIA veterinary and MGI/IMPC allele-level identifiers were not separately confirmed.
- Ontology terms without exact matches were left unassigned rather than guessed: "Nikolsky sign," "atypical target lesion," "tissue-resident memory T cell" (CL), "interleukin-15-mediated signaling pathway" (GO), and DRESS in MONDO (nearest: MONDO:0015340).

**Sources:**
- [MONDO:0018229 / identifiers](https://conceptlibrary.saildatabank.com/api/v1/ontology/node/MONDO:0018229/), [ICD-10 L51.1](https://www.aapc.com/codes/icd-10-codes/L51.1), [GARD record](https://rarediseases.info.nih.gov/assets/singles/7700.json)
- [Chung 2004 PMID 15057820](https://pubmed.ncbi.nlm.nih.gov/15057820/), [Chen 2011 record](https://pubmed.ncbi.nlm.nih.gov/21848471/), [Hung 2005 PNAS](https://scholars.duke.edu/publication/765038)
- [Chung 2008 Nat Med](https://link.springer.com/article/10.1038/nm.1884), [Wei 2012 record](https://katalog.lib.cas.cz/KNAV/EdsRecord/cmedm,22322005), [Viard 1998 PMID 9774279](https://pubmed.ncbi.nlm.nih.gov/9774279/), [Su 2017 PMC5567821](https://pmc.ncbi.nlm.nih.gov/articles/PMC5567821/)
- [SCORTEN table](https://www.msdmanuals.com/professional/multimedia/table/severity-of-illness-score-for-toxic-epidermal-necrolysis-scorten), [Bastuji-Garin 1993 PMID 8420497](https://www.qxmd.com/r/8420497), [Halevy 2008 PMID 17919772](https://pubmed.ncbi.nlm.nih.gov/17919772/), [Mockenhaupt 2008](https://archive-ouverte.unige.ch/unige:47156)
- [Wang 2018 PMID 29400697](https://pubmed.ncbi.nlm.nih.gov/29400697/), [Zimmermann 2017 PMC5817620](https://pmc.ncbi.nlm.nih.gov/articles/PMC5817620), [González-Herrada 2017 / cyclosporine meta-analysis](https://pmc.ncbi.nlm.nih.gov/articles/PMC5880515)
- [Hsu 2016 adults](https://hero.epa.gov/hero/index.cfm/reference/details/reference_id/3128356), [peds PMID 28285784](https://pubmed.ncbi.nlm.nih.gov/28285784/), [UK guidelines Creamer 2016](https://academic.oup.com/bjd/article/174/6/1194/6617016), [CPIC HLA-CBZ-OXC](https://files.cpicpgx.org/data/guideline/publication/carbamazepine/2017/CPIC_HLA_CBZ_OXC_submitted_version.pdf)
- [Survivor QoL JAMA Dermatol 2021](https://pmc.ncbi.nlm.nih.gov/articles/PMC8100906), [ocular sequelae review](https://ojrd.biomedcentral.com/counter/pdf/10.1186/1750-1172-5-39), [StatPearls NBK459323](https://www.ncbi.nlm.nih.gov/books/NBK459323/), [DermNet SJS/TEN](https://pro.dermnetnz.org/reactions/sjs-ten.html)
- [HLA transgenic mouse models PMC6687717](https://pmc.ncbi.nlm.nih.gov/articles/PMC6687717), [abacavir model PMC6025983](https://pmc.ncbi.nlm.nih.gov/articles/PMC6025983), [2024 review PMID 39141587](https://pubmed.ncbi.nlm.nih.gov/39141587/)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 25 |
| Resolved | 25 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 1 |
| Quoted claims found in source | 1 |
| Quoted claims **not** found in source | 0 |
| References weighed for topical relevance | 25 |
| On topic | 13 |
| Off topic | 0 |

All extracted references resolved successfully.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 210 |
| Resolved | 175 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 32 |
| Not in the configured ontologies | 3 |
| Terms whose name was checked | 156 |
| Terms named correctly | 1 |
| Terms named as a **different** term | 151 |
| Terms whose name is worth a second look | 4 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `HP:0001945` (2 mentions) - the report calls it "hp", "Fever"; HP calls it **Fever**
- `HP:0200041` (2 mentions) - the report calls it "hp", "Skin erosion"; HP calls it **Skin erosion**
- `HP:0010783` (2 mentions) - the report calls it "hp", "Erythema"; HP calls it **Erythema**
- `HP:0034801` (2 mentions) - the report calls it "hp", "Epidermal necrosis"; HP calls it **Epidermal necrosis**
- `HP:0032156` (2 mentions) - the report calls it "hp", "Skin detachment"; HP calls it **Skin detachment**
- `HP:0008066` (2 mentions) - the report calls it "hp", "Abnormal blistering of the skin"; HP calls it **Abnormal blistering of the skin**
- `HP:0000155` (2 mentions) - the report calls it "hp", "Oral ulcer"; HP calls it **Oral ulcer**
- `HP:0000509` (2 mentions) - the report calls it "hp", "Conjunctivitis"; HP calls it **Conjunctivitis**
- `HP:0000491` (2 mentions) - the report calls it "hp", "Keratitis"; HP calls it **Keratitis**
- `HP:0430007` (2 mentions) - the report calls it "hp", "Symblepharon"; HP calls it **Symblepharon**
- `HP:0000613` (2 mentions) - the report calls it "hp", "Photophobia"; HP calls it **Photophobia**
- `HP:0002015` (2 mentions) - the report calls it "hp", "Dysphagia"; HP calls it **Dysphagia**
- `HP:0032043` (2 mentions) - the report calls it "hp", "Odynophagia"; HP calls it **Odynophagia**
- `HP:0033834` (2 mentions) - the report calls it "hp", "Malaise"; HP calls it **Malaise**
- `HP:0100806` (3 mentions) - the report calls it "hp", "Sepsis", "sepsis", "Cause of death:** predominantly **sepsis"; HP calls it **Sepsis**
- `HP:0100518` (2 mentions) - the report calls it "hp", "Dysuria"; HP calls it **Dysuria**
- `HP:0040186` (2 mentions) - the report calls it "hp", "Maculopapular exanthema"; HP calls it **Maculopapular exanthema**
- `HP:0000988` (2 mentions) - the report calls it "hp", "Skin rash"; HP calls it **Skin rash**
- `HP:0000989` (1 mention) - the report calls it "hp"; HP calls it **Pruritus**
- `HP:0000505` (2 mentions) - the report calls it "hp", "Visual impairment"; HP calls it **Visual impairment**
- `HP:0007957` (2 mentions) - the report calls it "hp", "Corneal opacity"; HP calls it **Corneal opacity**
- `HP:0001128` (2 mentions) - the report calls it "hp", "Trichiasis"; HP calls it **Trichiasis**
- `HP:0001097` (3 mentions) - the report calls it "hp", "Keratoconjunctivitis sicca"; HP calls it **Keratoconjunctivitis sicca**
- `HP:0011946` (2 mentions) - the report calls it "hp", "Bronchiolitis obliterans"; HP calls it **Bronchiolitis obliterans**
- `HP:0001010` (2 mentions) - the report calls it "hp", "Hypopigmentation of the skin"; HP calls it **Hypopigmentation of the skin**
- `HP:0000953` (2 mentions) - the report calls it "hp", "Hyperpigmentation of the skin"; HP calls it **Hyperpigmentation of the skin**
- `HP:0008404` (2 mentions) - the report calls it "hp", "Nail dystrophy"; HP calls it **Nail dystrophy**
- `HP:0001798` (2 mentions) - the report calls it "hp", "Anonychia"; HP calls it **Anonychia**
- `HP:0001919` (2 mentions) - the report calls it "hp", "Acute kidney injury"; HP calls it **Acute kidney injury**
- `HP:0012531` (2 mentions) - the report calls it "hp", "Pain"; HP calls it **Pain**
- `HP:0010280` (2 mentions) - the report calls it "hp", "Stomatitis"; HP calls it **Stomatitis**
- `HP:0100825` (2 mentions) - the report calls it "hp", "Cheilitis"; HP calls it **Cheilitis**
- `HP:0025416` (2 mentions) - the report calls it "hp", "Vaginal stricture"; HP calls it **Vaginal stricture**
- `HP:0012227` (2 mentions) - the report calls it "hp", "Urethral stricture"; HP calls it **Urethral stricture**
- `HP:0002043` (2 mentions) - the report calls it "hp", "Esophageal stricture"; HP calls it **Esophageal stricture**
- `HP:0001903` (2 mentions) - the report calls it "hp", "Anemia"; HP calls it **Anemia**
- `HP:0002090` (2 mentions) - the report calls it "hp", "Pneumonia"; HP calls it **Pneumonia**
- `HP:0000979` (2 mentions) - the report calls it "hp", "Purpura"; HP calls it **Purpura**
- `HP:0001596` (2 mentions) - the report calls it "hp", "Alopecia"; HP calls it **Alopecia**
- `HP:0000217` (2 mentions) - the report calls it "hp", "Xerostomia"; HP calls it **Xerostomia**
- `HP:0003073` (2 mentions) - the report calls it "hp", "Hypoalbuminemia"; HP calls it **Hypoalbuminemia**
- `MONDO:0018229` (9 mentions) - the report calls it "mondo"; MONDO calls it **Stevens-Johnson syndrome**
- `MONDO:0019810` (3 mentions) - the report calls it "mondo"; MONDO calls it **toxic epidermal necrolysis**
- `MONDO:0006545` (2 mentions) - the report calls it "mondo", "acral targets, HSV-related, less mucosal/systemic"; MONDO calls it **erythema multiforme**
- `MONDO:0018181` (2 mentions) - the report calls it "mondo", "superficial, not full-thickness, necrosis"; MONDO calls it **staphylococcal scalded skin syndrome**
- `GO:0001913` (2 mentions) - the report calls it "go"; GO calls it **T cell mediated cytotoxicity**
- `GO:0002474` (2 mentions) - the report calls it "go"; GO calls it **antigen processing and presentation of peptide antigen via MHC class I**
- `GO:0097283` (3 mentions) - the report calls it "go", "Cellular processes:** keratinocyte apoptosis"; GO calls it **keratinocyte apoptotic process**
- `GO:0006915` (2 mentions) - the report calls it "go"; GO calls it **apoptotic process**
- `GO:0070266` (3 mentions) - the report calls it "go"; GO calls it **necroptotic process**
- `GO:0042267` (2 mentions) - the report calls it "go"; GO calls it **natural killer cell mediated cytotoxicity**
- `GO:0036337` (3 mentions) - the report calls it "go"; GO calls it **Fas signaling pathway**
- `GO:0033209` (3 mentions) - the report calls it "go"; GO calls it **tumor necrosis factor-mediated signaling pathway**
- `GO:0140645` (1 mention) - the report calls it "go"; GO calls it **neutrophil extracellular trap formation**
- `GO:0050852` (3 mentions) - the report calls it "go", "Molecular pathways:** TCR/HLA-I presentation → CTL activation"; GO calls it **T cell receptor signaling pathway**
- `GO:0006805` (1 mention) - the report calls it "go"; GO calls it **xenobiotic metabolic process**
- `GO:0042612` (3 mentions) - the report calls it "go", "Subcellular:** MHC class I complex"; GO calls it **MHC class I protein complex**
- `GO:0044194` (3 mentions) - the report calls it "go"; GO calls it **cytolytic granule**
- `GO:0005576` (2 mentions) - the report calls it "go"; GO calls it **extracellular region**
- `GO:0005886` (3 mentions) - the report calls it "go"; GO calls it **plasma membrane**
- `GO:0001806` (3 mentions) - the report calls it "go", "type IV hypersensitivity response", "type IV (delayed) drug hypersensitivity"; GO calls it **type IV hypersensitivity**
- `GO:0001816` (2 mentions) - the report calls it "go"; GO calls it **cytokine production**
- `CL:0000312` (3 mentions) - the report calls it "cl"; CL calls it **keratinocyte**
- `CL:0000794` (3 mentions) - the report calls it "cl"; CL calls it **CD8-positive, alpha-beta cytotoxic T cell**
- `CL:0000623` (3 mentions) - the report calls it "cl"; CL calls it **natural killer cell**
- `CL:0000576` (3 mentions) - the report calls it "cl"; CL calls it **monocyte**
- `CL:0000775` (1 mention) - the report calls it "cl"; CL calls it **neutrophil**
- `CL:0000815` (1 mention) - the report calls it "cl"; CL calls it **regulatory T cell**
- `CL:0000624` (1 mention) - the report calls it "cl"; CL calls it **CD4-positive, alpha-beta T cell**
- `CL:1000432` (2 mentions) - the report calls it "cl"; CL calls it **conjunctival epithelial cell**
- `CL:0000575` (2 mentions) - the report calls it "cl"; CL calls it **corneal epithelial cell**
- `CL:0000814` (2 mentions) - the report calls it "cl"; CL calls it **mature NK T cell**
- `CL:0001054` (2 mentions) - the report calls it "cl"; CL calls it **CD14-positive monocyte**
- `CL:0000913` (1 mention) - the report calls it "cl"; CL calls it **effector memory CD8-positive, alpha-beta T cell**
- `CL:0000451` (1 mention) - the report calls it "cl"; CL calls it **dendritic cell**
- `UBERON:0002097` (2 mentions) - the report calls it "uberon"; UBERON calls it **skin of body**
- `UBERON:0001003` (2 mentions) - the report calls it "uberon"; UBERON calls it **skin epidermis**
- `UBERON:0000344` (2 mentions) - the report calls it "uberon"; UBERON calls it **mucosa**
- `UBERON:0001811` (2 mentions) - the report calls it "uberon"; UBERON calls it **conjunctiva**
- `UBERON:0000964` (2 mentions) - the report calls it "uberon"; UBERON calls it **cornea**
- `UBERON:0000970` (2 mentions) - the report calls it "uberon"; UBERON calls it **eye**
- `UBERON:0001833` (2 mentions) - the report calls it "uberon"; UBERON calls it **lip**
- `UBERON:0001043` (2 mentions) - the report calls it "uberon"; UBERON calls it **esophagus**
- `UBERON:0003126` (2 mentions) - the report calls it "uberon"; UBERON calls it **trachea**
- `UBERON:0002048` (2 mentions) - the report calls it "uberon"; UBERON calls it **lung**
- `UBERON:0000996` (2 mentions) - the report calls it "uberon"; UBERON calls it **vagina**
- `UBERON:0000057` (2 mentions) - the report calls it "uberon"; UBERON calls it **urethra**
- `UBERON:0002107` (2 mentions) - the report calls it "uberon"; UBERON calls it **liver**
- `UBERON:0002113` (2 mentions) - the report calls it "uberon"; UBERON calls it **kidney**
- `UBERON:0001705` (2 mentions) - the report calls it "uberon"; UBERON calls it **nail**
- `UBERON:0002025` (3 mentions) - the report calls it "uberon"; UBERON calls it **stratum basale of epidermis**
- `UBERON:0004176` (2 mentions) - the report calls it "uberon"; UBERON calls it **external genitalia**
- `UBERON:0004802` (2 mentions) - the report calls it "uberon"; UBERON calls it **respiratory tract epithelium**
- `UBERON:0001817` (2 mentions) - the report calls it "uberon"; UBERON calls it **lacrimal gland**
- `UBERON:0002100` (2 mentions) - the report calls it "uberon"; UBERON calls it **trunk**
- `UBERON:0001456` (2 mentions) - the report calls it "uberon"; UBERON calls it **face**
- `CHEBI:3387` (2 mentions) - the report calls it "chebi"; CHEBI calls it **carbamazepine**
- `CHEBI:40279` (2 mentions) - the report calls it "chebi"; CHEBI calls it **allopurinol**
- `CHEBI:748196` (3 mentions) - the report calls it "chebi"; CHEBI calls it **oxypurinol**
- `CHEBI:6367` (2 mentions) - the report calls it "chebi"; CHEBI calls it **lamotrigine**
- `CHEBI:8107` (2 mentions) - the report calls it "chebi"; CHEBI calls it **phenytoin**
- `CHEBI:8069` (2 mentions) - the report calls it "chebi"; CHEBI calls it **phenobarbital**
- `CHEBI:63613` (2 mentions) - the report calls it "chebi"; CHEBI calls it **nevirapine**
- `CHEBI:9332` (2 mentions) - the report calls it "chebi"; CHEBI calls it **sulfamethoxazole**
- `CHEBI:3770` (2 mentions) - the report calls it "chebi"; CHEBI calls it **co-trimoxazole**
- `CHEBI:7824` (2 mentions) - the report calls it "chebi"; CHEBI calls it **oxcarbazepine**
- `CHEBI:421707` (2 mentions) - the report calls it "chebi"; CHEBI calls it **abacavir**
- `CHEBI:4325` (2 mentions) - the report calls it "chebi"; CHEBI calls it **dapsone**
- `CHEBI:6822` (1 mention) - the report calls it "chebi"; CHEBI calls it **Methazolamide**
- `CHEBI:9334` (2 mentions) - the report calls it "chebi"; CHEBI calls it **sulfasalazine**
- `CHEBI:8249` (2 mentions) - the report calls it "chebi"; CHEBI calls it **piroxicam**
- `CHEBI:6741` (2 mentions) - the report calls it "chebi"; CHEBI calls it **meloxicam**
- `CHEBI:4031` (2 mentions) - the report calls it "chebi"; CHEBI calls it **cyclosporin A**
- `CHEBI:4875` (2 mentions) - the report calls it "chebi"; CHEBI calls it **etanercept**
- `CHEBI:41879` (2 mentions) - the report calls it "chebi"; CHEBI calls it **dexamethasone**
- `CHEBI:9513` (2 mentions) - the report calls it "chebi"; CHEBI calls it **thalidomide**
- `CHEBI:10127` (2 mentions) - the report calls it "chebi"; CHEBI calls it **zonisamide**
- `CHEBI:749571` (2 mentions) - the report calls it "chebi"; CHEBI calls it **infliximab**
- `NCIT:C2381` (2 mentions) - the report calls it "ncit"; NCIT calls it **Etanercept**
- `NCIT:C406` (2 mentions) - the report calls it "ncit"; NCIT calls it **Cyclosporine**
- `NCIT:C211` (2 mentions) - the report calls it "ncit"; NCIT calls it **Therapeutic Corticosteroid**
- `NCIT:C647` (2 mentions) - the report calls it "ncit"; NCIT calls it **Methylprednisolone**
- `NCIT:C769` (2 mentions) - the report calls it "ncit"; NCIT calls it **Prednisolone**
- `NCIT:C422` (2 mentions) - the report calls it "ncit"; NCIT calls it **Dexamethasone**
- `NCIT:C15747` (2 mentions) - the report calls it "ncit"; NCIT calls it **Supportive Care**
- `NCIT:C15304` (2 mentions) - the report calls it "ncit", "Other/experimental:** plasmapheresis"; NCIT calls it **Plasmapheresis**
- `NCIT:C1789` (2 mentions) - the report calls it "ncit"; NCIT calls it **Infliximab**
- `NCIT:C870` (2 mentions) - the report calls it "ncit", "harmful*, a trial showed increased mortality and it is contraindicated"; NCIT calls it **Thalidomide**
- `NCIT:C51682` (1 mention) - the report calls it "ncit"; NCIT calls it **Debridement**
- `NCIT:C15180` (2 mentions) - the report calls it "ncit"; NCIT calls it **Pain Therapy**
- `NCIT:C201959` (2 mentions) - the report calls it "ncit"; NCIT calls it **Pain Management**
- `NCIT:C15433` (2 mentions) - the report calls it "ncit"; NCIT calls it **Nutritional Support**
- `NCIT:C116537` (2 mentions) - the report calls it "ncit"; NCIT calls it **Fluid Therapy**
- `NCIT:C15709` (3 mentions) - the report calls it "ncit"; NCIT calls it **Genetic Testing**
- `NCIT:C68762` (3 mentions) - the report calls it "ncit"; NCIT calls it **Pharmacogenomic Test**
- `NCIT:C68761` (2 mentions) - the report calls it "ncit"; NCIT calls it **Pharmacogenetic Test**
- `NCIT:C95800` (2 mentions) - the report calls it "ncit"; NCIT calls it **Tofacitinib**
- `NCIT:C127012` (2 mentions) - the report calls it "ncit"; NCIT calls it **Baricitinib**
- `NCIT:C209302` (2 mentions) - the report calls it "ncit"; NCIT calls it **Scleral Lens**
- `NCIT:C70909` (2 mentions) - the report calls it "ncit"; NCIT calls it **Mechanical Ventilation**
- `NCIT:C51692` (2 mentions) - the report calls it "ncit"; NCIT calls it **Skin Biopsy**
- `NCBITaxon:9606` (2 mentions) - the report calls it "ncbitaxon"; NCBITaxon calls it **Homo sapiens**
- `NCBITaxon:10090` (2 mentions) - the report calls it "ncbitaxon"; NCBITaxon calls it **Mus musculus**
- `NCBITaxon:9615` (2 mentions) - the report calls it "ncbitaxon"; NCBITaxon calls it **Canis lupus familiaris**
- `NCBITaxon:9685` (2 mentions) - the report calls it "ncbitaxon"; NCBITaxon calls it **Felis catus**
- `NCBITaxon:2104` (2 mentions) - the report calls it "ncbitaxon"; NCBITaxon calls it **Mycoplasmoides pneumoniae**
- `NCBITaxon:10298` (2 mentions) - the report calls it "ncbitaxon"; NCBITaxon calls it **Human alphaherpesvirus 1**
- `NCBITaxon:11676` (2 mentions) - the report calls it "ncbitaxon"; NCBITaxon calls it **Human immunodeficiency virus 1**
- `NCBITaxon:9544` (1 mention) - the report calls it "ncbitaxon"; NCBITaxon calls it **Macaca mulatta**
- `NCBITaxon:9796` (1 mention) - the report calls it "ncbitaxon"; NCBITaxon calls it **Equus caballus**
- `NCBITaxon:9913` (1 mention) - the report calls it "ncbitaxon"; NCBITaxon calls it **Bos taurus**

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `UBERON:0002185` (2 mentions) - the report calls it "uberon"; UBERON calls it **bronchus**, and lists "bronchi" among its other names
- `UBERON:0001711` (2 mentions) - the report calls it "uberon"; UBERON calls it **eyelid**, and lists "blepharon" among its other names
- `CHEBI:8378` (2 mentions) - the report calls it "chebi"; CHEBI calls it **prednisolone**, and lists "Scheriproct" among its other names
- `CHEBI:5855` (1 mention) - the report calls it "chebi"; CHEBI calls it **ibuprofen**, and lists "Fenbid" among its other names

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `HP:0001945` - called "hp", "Fever"
- `HP:0200041` - called "hp", "Skin erosion"
- `HP:0010783` - called "hp", "Erythema"
- `HP:0034801` - called "hp", "Epidermal necrosis"
- `HP:0032156` - called "hp", "Skin detachment"
- `HP:0008066` - called "hp", "Abnormal blistering of the skin"
- `HP:0000155` - called "hp", "Oral ulcer"
- `HP:0000509` - called "hp", "Conjunctivitis"
- `HP:0000491` - called "hp", "Keratitis"
- `HP:0430007` - called "hp", "Symblepharon"
- `HP:0000613` - called "hp", "Photophobia"
- `HP:0002015` - called "hp", "Dysphagia"
- `HP:0032043` - called "hp", "Odynophagia"
- `HP:0033834` - called "hp", "Malaise"
- `HP:0100806` - called "hp", "Sepsis", "sepsis", "Cause of death:** predominantly **sepsis"
- `HP:0100518` - called "hp", "Dysuria"
- `HP:0040186` - called "hp", "Maculopapular exanthema"
- `HP:0000988` - called "hp", "Skin rash"
- `HP:0000505` - called "hp", "Visual impairment"
- `HP:0007957` - called "hp", "Corneal opacity"
- `HP:0001128` - called "hp", "Trichiasis"
- `HP:0001097` - called "hp", "Keratoconjunctivitis sicca"
- `HP:0011946` - called "hp", "Bronchiolitis obliterans"
- `HP:0001010` - called "hp", "Hypopigmentation of the skin"
- `HP:0000953` - called "hp", "Hyperpigmentation of the skin"
- `HP:0008404` - called "hp", "Nail dystrophy"
- `HP:0001798` - called "hp", "Anonychia"
- `HP:0001919` - called "hp", "Acute kidney injury"
- `HP:0012531` - called "hp", "Pain"
- `HP:0010280` - called "hp", "Stomatitis"
- `HP:0100825` - called "hp", "Cheilitis"
- `HP:0025416` - called "hp", "Vaginal stricture"
- `HP:0012227` - called "hp", "Urethral stricture"
- `HP:0002043` - called "hp", "Esophageal stricture"
- `HP:0001903` - called "hp", "Anemia"
- `HP:0002090` - called "hp", "Pneumonia"
- `HP:0000979` - called "hp", "Purpura"
- `HP:0001596` - called "hp", "Alopecia"
- `HP:0000217` - called "hp", "Xerostomia"
- `HP:0003073` - called "hp", "Hypoalbuminemia"
- `MONDO:0006545` - called "mondo", "acral targets, HSV-related, less mucosal/systemic"
- `MONDO:0018181` - called "mondo", "superficial, not full-thickness, necrosis"
- `GO:0097283` - called "go", "Cellular processes:** keratinocyte apoptosis"
- `GO:0050852` - called "go", "Molecular pathways:** TCR/HLA-I presentation → CTL activation"
- `GO:0042612` - called "go", "Subcellular:** MHC class I complex"
- `GO:0001806` - called "go", "type IV hypersensitivity response", "type IV (delayed) drug hypersensitivity"
- `NCIT:C15304` - called "ncit", "Other/experimental:** plasmapheresis"
- `NCIT:C870` - called "ncit", "harmful*, a trial showed increased mortality and it is contraindicated"
- `HGNC:4932` - called "hgnc (REST)", "HLA-B", "HLA-B\*15:02", "HLA-B\*58:01", "HLA-B\*57:01"
- `HGNC:4931` - called "hgnc (REST)", "HLA-A\*31:01", "HLA-A"
- `HGNC:2623` - called "hgnc (REST)", "CYP2C9", "CYP2C9\*3"
- `HGNC:2615` - called "hgnc (REST)", "CYP2B6"
- `HGNC:17202` - called "hgnc (REST)", "PSORS1C1"
- `HGNC:21659` - called "hgnc (REST)", "HCP5"
- `HGNC:3401` - called "hgnc (REST)", "EPHX1"
- `HGNC:23063` - called "hgnc (REST)", "NUDT15"

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `OMIM:608579` (1 mention)
- `ORPHA:36426` (1 mention)
- `DOID:0050426` (1 mention)