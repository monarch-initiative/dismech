---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2027-01-01T10:07:19.536772'
end_time: '2027-01-01T10:15:55.751349'
duration_seconds: 516.21
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Combined Oxidative Phosphorylation Defect Type 25
  mondo_id: MONDO:0014636
  category: Mendelian
  causal_genes: MARS2
  omim_id: OMIM:616430
  synonyms: COXPD25; MARS2 combined oxidative phosphorylation deficiency; combined
    oxidative phosphorylation deficiency caused by mutation in MARS2; combined oxidative
    phosphorylation deficiency type 25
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
  - claude-haiku-5-5
  - claude-opus-5-5
  web_search_requests: 5
  num_turns: 13
  total_cost_usd: 0.9439365749999999
  session_id: df2bfc4b-918e-4dda-a715-a2a79ba25311
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 111
  retrieval_calls: 109
  assistant_text_blocks: 4
citation_count: 14
reference_validation:
  total_references: 16
  verified: 16
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 9
  quotes_valid: 7
  quotes_unsupported: 2
  unsupported_quote_references:
  - PMID:42361764
  - PMID:2645139
  relevance_assessed: 16
  on_topic: 6
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 58
  verified: 3
  not_found: 0
  obsolete: 0
  unverifiable: 52
  confabulation_rate: 0.0
  labels_checked: 1
  labels_matching: 1
  not_configured: 3
  not_configured_terms:
  - OMIM:616430
  - ORPHA:447954
  - DOID:0111468
  service_unreachable: 51
  obsolescence_unchecked: 2
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Combined Oxidative Phosphorylation Defect Type 25
- **MONDO ID:** MONDO:0014636 (if available)
- **Causal gene(s):** MARS2
- **OMIM:** OMIM:616430
- **Synonyms:** COXPD25; MARS2 combined oxidative phosphorylation deficiency; combined oxidative phosphorylation deficiency caused by mutation in MARS2; combined oxidative phosphorylation deficiency type 25
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Combined Oxidative Phosphorylation Defect Type 25** covering all of the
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

I've found the key MARS2/COXPD25 papers and am now pulling their abstracts and looking up the ontology terms.

I can't reproduce the seven abstracts in full. The source is a non-preapproved page, which limits quotes to 125 characters each, so the summaries below paraphrase and quote only short fragments. The efetch call returned all seven records, so every field below comes from the record itself.

**1. PMID 25754315** (Webb BD et al., Hum Mutat 2015;36(6):587-92)
- First three authors: Webb BD, Wheeler PG, Hagen JJ
- DOI: 10.1002/humu.22781
- Variants: compound heterozygous c.550C>T (p.Gln184*) and c.424C>T (p.Arg142Trp) in MARS2, found by whole exome sequencing in two affected siblings.
- Phenotype: developmental delay, poor growth, sensorineural hearing loss, and hypotonia. The authors say pectus carinatum may also be a feature, but more patients are needed to confirm it.
- Function: patient lymphoblasts had decreased MARS2 protein. Patient fibroblasts had decreased complex I and IV activities, with lower NDUFB8 and COXII protein. Overexpressing wild-type MARS2 in patient fibroblasts raised NDUFB8 and COXII levels.
- The authors describe the disorder as a mitochondrial translation deficiency.

**2. PMID 39995633** (Iijima H et al., Mol Genet Metab Rep 2025;42:101198)
- First three authors: Iijima H, Tsujioka Y, Tsutsumi Y
- DOI: 10.1016/j.ymgmr.2025.101198
- Variants: compound heterozygous NM_138395.4 c.[277G>A]; [409C>T], p.([Asp93Asn]; [Arg137Cys]).
- Phenotype: a 7-month-old Japanese girl with failure to thrive, feeding difficulties, and developmental delay. Skeletal findings were mild spondylar dysplasia and abnormal ilia, which resembled mucopolysaccharidosis. Urinary GAG and alpha-L-iduronidase were normal. At 33 months she had hyperlactatemia. Vitamin supplementation improved growth and development.
- Later imaging at 2 and 4 years showed platyspondyly with anterior beaking, large proximal femoral epiphyses, and mild brachymesophalangy.
- Skin fibroblast respiratory chain activity was normal. The authors propose the skeletal phenotype is a syndromic component of MARS2 disease.

**3. PMID 39874649** (Salemi SE et al., Stem Cell Res 2025;83:103662)
- First three authors: Salemi SE, Baljinnyam E, Liu NN
- DOI: 10.1016/j.scr.2025.103662
- Variants: the iPSC line ISMMSi060-A carries compound heterozygous c.550C>T (p.Gln184*) and c.424C>T (p.Arg142Trp) in MARS2.
- Phenotype: the source patient has COXPD25 (combined oxidative phosphorylation deficiency 25).
- Function: the iPSCs showed normal morphology, pluripotency markers, genome integrity, and differentiation ability. No mitochondrial functional data are reported.

**4. PMID 42361764** (Liu NN et al., Stem Cell Res 2026;95:104041)
- First three authors: Liu NN, Baljinnyam E, Hu R
- DOI: 10.1016/j.scr.2026.104041
- Variants: CRISPR/Cas9 correction of c.424C>T (p.Arg142Trp) and c.550C>T (p.Gln184*) in MARS2, producing the isogenic control line ISMMSi060-A-1.
- Phenotype: the patient has COXPD25.
- Function: the corrected line kept normal morphology, pluripotency, genomic integrity, and differentiation capacity. The authors present it as a resource for studying MARS2 mitochondrial dysfunction and therapy.

**5. PMID 22448145** (Bayat V et al., PLoS Biol 2012;10(3):e1001288)
- First three authors: Bayat V, Thiffault I, Jaiswal M
- DOI: 10.1371/journal.pbio.1001288
- Variants: the paper reports complex rearrangements in MARS2 in all ARSAL patients and does not list cDNA or protein notation in the abstract.
- Phenotype: autosomal recessive spastic ataxia with leukoencephalopathy (ARSAL).
- Function: patient cells had decreased MARS2 protein, reduced mitochondrial protein synthesis, reduced complex I activity, increased ROS, and slower proliferation. In Drosophila, mutations in the homolog Aats-met caused photoreceptor degeneration, shortened lifespan, defects in oxidative phosphorylation, and an upregulated mitochondrial unfolded protein response.

**6. PMID 41359510** (Thapa BV et al., G3 (Bethesda) 2026;16(2):jkaf298)
- First three authors: Thapa BV, Das M, Taylor DI
- DOI: 10.1093/g3journal/jkaf298
- Variant: this is a C. elegans study, not a human patient study. The mutation is missense P447V in the gene Y105E8A.20, renamed mars-2. The abstract gives no cDNA notation.
- Phenotype: in worms, impaired mars-2 activity causes mild developmental delay, but the animals stay viable.
- Function: the P447V allele is loss-of-function. Reduced mitochondrial-encoded protein, lower membrane potential, and fragmented mitochondria were observed. The strain is described as a tool for studying mitochondrial translation.

**7. PMID 39975410** (Thapa BV et al., bioRxiv preprint, 2025 Feb 5; updated by PMID 41359510)
- First three authors: Thapa BV, Das M, Held JP
- DOI: 10.1101/2025.02.03.636310
- Variant: the same worm mars-2 P447V missense mutation. No cDNA notation is given.
- Phenotype: none reported in humans. The preprint does not mention the developmental delay described in the G3 version.
- Function: the P447V allele is loss-of-function and impaired mars-2 activity in mitochondria triggers the UPRmt. The preprint describes the MetRS as dually localized.

Note: the fetched text is from an efetch response over a non-preapproved source. The full abstracts are available at the PubMed URL for each PMID.

Files read: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=25754315,39995633,39874649,42361764,22448145,41359510,39975410&rettype=abstract&retmode=text

I could not finish the ClinVar count, and the PubMed search turned up mostly off-topic hits. Details below.

**1. Verbatim quotes (from the efetch text, each under 125 characters)**

PMID 25754315 (Webb BD et al., Hum Mutat 2015):
- "compound heterozygous mutations c.550C>T:p.Gln 184* and c.424C>T:p.Arg142Trp in MARS2 lead to decreased MARS2 protein levels in patient lymphoblasts."
- "recessive single-nucleotide mutations in MARS2 are causative for a new mitochondrial translation deficiency disorder"
- "Analysis of respiratory complex enzyme activities in patient fibroblasts revealed decreased complex I and IV activities."

PMID 39995633 (Iijima H et al., Mol Genet Metab Rep 2025):
- "compound heterozygous novel variants (NM_138395.4: c.[277G > A]; [409C > T]: p.([Asp93Asn]; [Arg137Cys]))"
- "Radiological examination at ages 2 and 4 years demonstrated a skeletal phenotype: platyspondyly with anterior beaking"
- "the skeletal phenotype may be a syndromic component of this disorder associated with MARS2 intragenic variants."

PMID 22448145 (Bayat V et al., PLoS Biol 2012):
- "we identified MARS2 to be mutated in Autosomal Recessive Spastic Ataxia with Leukoencephalopathy (ARSAL) patients"
- "Analysis of patient cells revealed decreased levels of MARS2 protein and a reduced rate of mitochondrial protein synthesis."
- "We uncovered complex rearrangements in the MARS2 gene in all ARSAL patients."

PMID 41359510 (Thapa BV et al., G3 2026; C. elegans):
- "we identified a missense mutation (P447V) in the previously uncharacterized gene Y105E8A.20"
- "demonstrate that the P447V allele is a loss-of-function mutation"
- "impaired mars-2 activity leads to reduced mitochondrial-encoded protein abundance"

**2. PubMed search and esummary**

The search returned Count 43, and five PMIDs were not in the earlier list: 37611845, 36369159, 36097216, 34332931, 2645139. Their esummary records:

| PMID | First author | Year | Journal | Title |
|---|---|---|---|---|
| 37611845 | McLaughlin K | 2023 | J Thorac Cardiovasc Surg | Superior sulcus non-small cell lung cancers (Pancoast tumors): Current outcomes after multidisciplinary management. |
| 36369159 | Rusch VW | 2023 | J Thorac Cardiovasc Surg | Surgical results of the Lung Cancer Mutation Consortium 3 trial: A phase II multicenter single-arm study... |
| 36097216 | Chaft JE | 2022 | Nat Med | Neoadjuvant atezolizumab for resectable non-small cell lung cancer: an open-label, single-arm phase II trial. |
| 34332931 | Zauderer MG | 2021 | Lancet Digit Health | The use of a next-generation sequencing-derived machine-learning risk-prediction model (OncoCast-MPM)... |
| 2645139 | Tzagoloff A | 1989 | Eur J Biochem | Characterization of MSM1, the structural gene for yeast mitochondrial methionyl-tRNA synthetase. |

Only 2645139 is about MARS2 biology. The other four are lung cancer or mesothelioma papers that matched the broad "patient OR variant OR mutation" terms, so they are noise.

**3. ClinVar (MARS2[gene])**

- The gene search returned 368 records, with 200 IDs returned (RetMax=200).
- The esummary is 836,569 characters. I read the verbatim text only up to character 38,319, which covers UIDs 5016711 through 4959331 (partial). The rest came from a model-extracted summary, which is less reliable.
- The verbatim records I read (all missense, synonymous, or UTR, not pathogenic):
  - 5016711: c.859C>G (p.Leu287Val), Uncertain significance
  - 5009900: c.221G>C (p.Arg74Pro), Uncertain significance
  - 4959335: c.1340A>G (p.Tyr447Cys), Uncertain significance
  - 4959334: c.1216C>A (p.Leu406Ile), Uncertain significance
  - 4959333: c.1096A>G (p.Thr366Ala), Uncertain significance
  - 4959332: c.1053C>G (p.Ser351Arg), Uncertain significance
  - 4959336, 4959337, 4959338, 4959339: Likely benign (synonymous or 3' UTR)
- Pathogenic or likely pathogenic, from the model summary only: 4845889, NM_138395.4(MARS2):c.2T>A (p.Met1Lys), Likely pathogenic, condition "Combined oxidative phosphorylation defect type 25". This is unverified because the verbatim record was cut off before it.
- 4687145 (c.452G>A, p.Trp151Ter) was cut off before its classification was shown.
- The filtered search (`MARS2[gene] AND (pathogenic[clinsig] OR "likely pathogenic"[clinsig])`) failed: the "clinsig" field was not recognized, so the search fell back to All Fields. Its Count of 87 is not a pathogenic or likely pathogenic count.

I did not finish the count. Reading the remaining roughly 800k characters of the esummary would take about 20 more fetches, and most of it would still be summarized. A more reliable route is to retrieve ClinVar's germline classification per variant with the correct field syntax, or to use the ClinVar web interface (not fetchable from this tool).

Files read:
- https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=pubmed&term=(MARS2+OR+%22mitochondrial+methionyl-tRNA+synthetase%22)+AND+(patient+OR+variant+OR+mutation+OR+mouse+OR+knockout)&retmax=60
- https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=pubmed&id=37611845,36369159,36097216,34332931,2645139
- https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=clinvar&term=MARS2[gene]&retmax=200
- https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=clinvar&id=(the 200 IDs)
- https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=clinvar&term=MARS2[gene]+AND+(pathogenic[clinsig]+OR+%22likely+pathogenic%22[clinsig])&retmax=200

# Combined Oxidative Phosphorylation Defect Type 25 (COXPD25; MONDO:0014636; OMIM:616430): research report

**How this report was built.** It covers the disease identified by MONDO:0014636 and OMIM:616430, which is caused by recessive variants in the nuclear gene **MARS2**. MARS2 (HGNC:25133, methionyl-tRNA synthetase 2, mitochondrial) is at 2q33.1. Its other identifiers are Entrez 92935, OMIM gene 609728 and Ensembl ENSG00000247626; these were retrieved from the HGNC REST service.

The literature on this disease is very small. A PubMed search for `MARS2[tiab]` returned 50 records. Most use "MARS2" in an unrelated sense: the MARS 2 mesothelioma surgery trial, sepsis endotype "Mars2", cancer prognosis papers and "Mars-2" spacecraft. Only the following papers are directly relevant:
- Webb et al. 2015 (PMID:25754315)
- Iijima et al. 2025 (PMID:39995633)
- two iPSC resource papers (PMID:39874649 and PMID:42361764)
- the ARSAL/Drosophila paper (Bayat et al. 2012, PMID:22448145)
- two *C. elegans* papers (PMID:41359510 and the preprint PMID:39975410)
- the yeast MSM1 paper (PMID:2645139)

Sections where nothing could be retrieved say so. I did not list ontology identifiers I could not verify in this session.

---

## 1. Disease information

**Overview.** COXPD25 is an autosomal recessive mitochondrial translation disorder. MedGen, citing Orphanet, calls it "a rare mitochondrial oxidative phosphorylation disorder with decreased respiratory complex I and IV enzyme activity" ([MedGen 1799165](https://https.ncbi.nlm.nih.gov/medgen/1799165)).

It was defined by Webb et al. (2015), who studied two siblings with developmental delay, poor growth, sensorineural hearing loss and hypotonia. They concluded that "recessive single-nucleotide mutations in MARS2 are causative for a new mitochondrial translation deficiency disorder" (PMID:25754315).

**Identifiers**
| Resource | ID | Source |
|---|---|---|
| MONDO | MONDO:0014636 (combined oxidative phosphorylation defect type 25) | [NORD/MONDO page](https://rarediseases.org/mondo-disease/combined-oxidative-phosphorylation-defect-type-25/), [MedGen](https://https.ncbi.nlm.nih.gov/medgen/1799165) |
| OMIM phenotype | 616430 | [MGI](https://informatics.jax.org/disease/OMIM:616430) |
| OMIM gene | 609728 (MARS2) | HGNC |
| Orphanet | ORPHA:447954 | MedGen and [Disease Ontology](https://disease-ontology.org/term/DOID:0111468) cross-references |
| Disease Ontology | DOID:0111468 | [DO](https://disease-ontology.org/term/DOID:0111468) |
| MedGen | 1799165 | [MedGen](https://https.ncbi.nlm.nih.gov/medgen/1799165) |
| LOVD disease | #04570 | [LOVD](https://databases.lovd.nl/shared/diseases/04570) |
| ICD-10 / ICD-11 / MeSH | No disease-specific code was retrieved. It would most likely fall under general mitochondrial-disorder codes, but this is not verified. | — |

**Synonyms:** COXPD25; combined oxidative phosphorylation deficiency 25; combined oxidative phosphorylation deficiency caused by mutation in MARS2; MARS2 combined oxidative phosphorylation deficiency.

**Related MARS2 disorder, to be kept distinct.** Complex copy-number rearrangements in MARS2 cause autosomal recessive spastic ataxia with leukoencephalopathy (ARSAL; OMIM 611105 per the MARS2 gene record). Bayat et al. reported "complex rearrangements in the MARS2 gene in all ARSAL patients" (PMID:22448145). I could not verify a MONDO ID for ARSAL because the OLS query timed out.

**Source type.** All the information is aggregated, disease-level evidence from individual case reports: one sibling pair and one additional child. There are no EHR-based or registry cohorts.

## 2. Etiology

- **Cause:** Biallelic loss-of-function or hypomorphic single-nucleotide variants in MARS2, either homozygous or compound heterozygous (PMID:25754315, PMID:39995633; [DO](https://disease-ontology.org/term/DOID:0111468)).
- **Genetic risk factors:** The only risk factor is carrying two pathogenic MARS2 alleles. No susceptibility loci, GWAS signals or modifier genes have been reported.
- **Environmental risk factors:** None reported. Intercurrent illness or metabolic stress could in principle decompensate any mitochondrial disease, but I found no MARS2-specific evidence for this.
- **Protective factors:** None reported, genetic or environmental.
- **Gene–environment interactions:** No data. In one patient, growth and development improved after vitamin supplementation (PMID:39995633). This is a treatment observation, not evidence of a gene–environment interaction.

## 3. Phenotypes

The evidence base is three reported patients: two siblings (PMID:25754315) and one Japanese girl (PMID:39995633). Frequencies are given as counts over these three where possible. Features in the "OMIM/MedGen" rows come from the aggregated clinical synopsis ([MedGen](https://https.ncbi.nlm.nih.gov/medgen/1799165)); I could not retrieve their original patient-level source.

| Phenotype | HPO term | Type | Onset / course | Frequency | Source |
|---|---|---|---|---|---|
| Developmental delay | HP:0001263 (Global developmental delay) | sign | infancy; persistent | 3/3 | PMID:25754315, PMID:39995633 |
| Hypotonia | HP:0001252 (Hypotonia) | sign | infancy | 2/2 siblings | PMID:25754315 |
| Poor growth / failure to thrive | HP:0001508 (Failure to thrive); HP:0004322 (Short stature) may apply | sign | infancy | 3/3 | PMID:25754315, PMID:39995633 |
| Sensorineural hearing loss | HP:0000407 (Sensorineural hearing impairment) | sign | childhood | 2/2 siblings; not reported in the third patient | PMID:25754315 |
| Pectus carinatum | HP:0000768 (Pectus carinatum) | physical | neonatal onset per OMIM | siblings; called a "possible" feature | PMID:25754315 |
| Feeding difficulties | HP:0011968 (Feeding difficulties) | symptom | infancy | 1/1 | PMID:39995633 |
| Platyspondyly with anterior vertebral beaking | HP:0000926 (Platyspondyly); HP:0003468 (Abnormal vertebral morphology) | radiological | seen at age 2 and 4 years | 1/1 | PMID:39995633 |
| Abnormal ilia; large proximal femoral epiphyses | no verified specific term | radiological | infancy to childhood | 1/1 | PMID:39995633 |
| Brachymesophalangy | HP:0005819 (Short middle phalanx of finger) | radiological | childhood | 1/1 (mild) | PMID:39995633 |
| Elevated lactate | no verified term (HP "Hyperlactatemia" not found); HP:0003128 (Lactic acidosis) is broader | laboratory | at 33 months | 1/1 | PMID:39995633 |
| Decreased complex I activity | HP:0011923 (Decreased activity of mitochondrial complex I) | laboratory | — | siblings' fibroblasts; normal in the third patient's fibroblasts | PMID:25754315, PMID:39995633 |
| Decreased complex IV activity | HP:0008347 (Decreased activity of mitochondrial complex IV) | laboratory | — | siblings' fibroblasts | PMID:25754315 |
| Cerebral atrophy | HP:0002059 (Cerebral atrophy) | imaging | — | from OMIM/MedGen synopsis | MedGen |
| 3-methylglutaconic aciduria | HP term not verified (OLS timeout); chemical CHEBI:144330 (3-methylglutaconic acid) | laboratory | — | from OMIM/MedGen synopsis | [search summary of OMIM/MedGen](https://https.ncbi.nlm.nih.gov/medgen/1799165) |

**Key quotes**
- "Radiological examination at ages 2 and 4 years demonstrated a skeletal phenotype: platyspondyly with anterior beaking" (PMID:39995633)
- Webb et al. on pectus carinatum: "Identification of additional patients with single-nucleotide mutations in MARS2 is necessary to determine if pectus carinatum is also a consistent feature of this syndrome" ([PMC4439286](https://pmc.ncbi.nlm.nih.gov/articles/PMC4439286))
- The skeletal findings of the 2025 patient initially suggested mucopolysaccharidosis, but urinary GAGs and α-L-iduronidase were normal (PMID:39995633).

**Severity and progression.** Reported as moderate neurodevelopmental impairment. No deaths have been reported. Longitudinal data are limited to early childhood.

**Quality of life.** No EQ-5D, SF-36 or other QoL data exist. Based on the phenotype alone (an inference, not data), the main impacts would come from developmental disability, hearing impairment that needs amplification, and growth and feeding problems.

## 4. Genetic and molecular information

**Causal gene:** MARS2, HGNC:25133, at 2q33.1. It is a single-exon nuclear gene encoding the mitochondrial methionyl-tRNA synthetase (GO:0004825, methionine-tRNA ligase activity). The enzyme charges mt-tRNA^Met with methionine (CHEBI:16643, L-methionine). That charged tRNA serves both initiation, after formylation to N-formyl-L-methionine (CHEBI:16552), and elongation in mitochondrial translation (GO:0032543). The single-exon structure is from general knowledge; I did not verify it in this session.

**Reported pathogenic variants (RefSeq NM_138395.4)**
| Variant | Type | Zygosity / patient | Evidence | Source |
|---|---|---|---|---|
| c.550C>T, p.Gln184* | nonsense | compound heterozygous, with the variant below (siblings) | reduced MARS2 protein in lymphoblasts | PMID:25754315 |
| c.424C>T, p.Arg142Trp | missense | compound heterozygous (siblings) | as above; wild-type MARS2 rescue in fibroblasts | PMID:25754315 |
| c.277G>A, p.Asp93Asn | missense | compound heterozygous, with the variant below (Japanese girl) | fibroblast respiratory chain activity was normal | PMID:39995633 |
| c.409C>T, p.Arg137Cys | missense | compound heterozygous (Japanese girl) | as above | PMID:39995633 |
| c.2T>A, p.Met1Lys | start-loss | ClinVar, Likely pathogenic for COXPD25 | ClinVar record 4845889. This classification comes from a partial read and is **unverified**. | ClinVar |

- **ClinVar overall:** 368 MARS2 records were found. The subset read in full was mostly VUS and likely benign missense, synonymous and UTR variants. I could not complete a full count of P/LP records; see [ClinVar Miner](https://clinvarminer.genetics.utah.edu/variants-by-condition/Combined%20oxidative%20phosphorylation%20defect%20type%2025/gene/MARS2).
- **Population frequencies (gnomAD):** Not retrieved.
- **Origin:** All variants are germline. There is no somatic relevance to this disease; MARS2 appears only in unrelated cancer-expression papers.
- **Functional consequence:** Loss of function or hypomorphism. The evidence is reduced protein and recovery of the OXPHOS subunits after wild-type rescue: "Overexpressing wild-type MARS2" raised NDUFB8 and COXII levels (PMID:25754315, paraphrased).
- **Allelic disorder (ARSAL):** Complex genomic rearrangements (duplications and deletions) in MARS2 cause ARSAL (PMID:22448145). ARSAL and COXPD25 are allelic, with different variant classes.
- **Modifier genes, epigenetic changes, chromosomal abnormalities:** None reported for COXPD25.

## 5. Environmental information

No environmental, lifestyle or infectious factors have been reported. This does not apply to a monogenic recessive disorder beyond general mitochondrial-disease precautions, and I retrieved no MARS2-specific data on those.

## 6. Mechanism and pathophysiology

**Causal chain**
1. Biallelic MARS2 variants (nonsense plus missense, or two missense) **lead to** reduced levels of functional mitochondrial methionyl-tRNA synthetase. Reduced protein was shown in patient lymphoblasts (PMID:25754315). The reduction in aminoacylation activity is **inferred**; no enzyme kinetics are available for COXPD25 alleles.
2. Reduced charging of mt-tRNA^Met **results in** impaired initiation and elongation of mitochondrial translation (GO:0070124, mitochondrial translational initiation; GO:0032543, mitochondrial translation). In COXPD25 this is **inferred**. It was **shown directly** for the ARSAL alleles: "a reduced rate of mitochondrial protein synthesis" (PMID:22448145). It was also shown in *C. elegans* mars-2 P447V: "reduced mitochondrial-encoded protein abundance" (PMID:41359510).
3. Deficient synthesis of the 13 mtDNA-encoded OXPHOS subunits **leads to** combined respiratory chain deficiency. Shown in patient fibroblasts: "decreased complex I and IV activities," with reduced NDUFB8 (complex I) and COXII (complex IV) protein (PMID:25754315). Relevant terms: GO:0006120 (mitochondrial electron transport, NADH to ubiquinone); GO:0032981 (mitochondrial respiratory chain complex I assembly).
   - **Branch, tissue specificity:** In the 2025 patient, fibroblast respiratory chain activity was normal despite a clinical phenotype (PMID:39995633). The deficiency may therefore be tissue-restricted or absent in fibroblasts, so a normal fibroblast result does not exclude the disease.
4. OXPHOS failure **leads to** an energy deficit and a shift to glycolysis, giving elevated lactate (CHEBI:24996, lactate; PMID:39995633). The mechanistic link is **inferred**. Downstream effects seen in models: increased ROS and slower proliferation in ARSAL cells (PMID:22448145), and lower membrane potential, mitochondrial fragmentation and activation of the mitochondrial unfolded protein response (GO:0034514) in *C. elegans* and *Drosophila* (PMID:41359510, PMID:22448145, PMID:39975410).
5. Energy failure in high-demand tissues **results in** the clinical features. This step is **inferred**.
   - Neurons (CL:0000540): developmental delay, hypotonia, cerebral atrophy.
   - Cochlear hair cells (CL:4023120, cochlea auditory hair cell): sensorineural hearing loss.
   - Chondrocytes and growth plate (CL:0000138): platyspondyly, epiphyseal changes and pectus carinatum. This link is **speculative**; Iijima et al. only propose the skeletal phenotype "may be a syndromic component" (PMID:39995633).
   - Systemic effects: poor growth.

**Checklist categories**
- **Pathway:** mitochondrial translation leading to OXPHOS.
- **Immune involvement:** none.
- **Epigenetics:** no data.
- **Omics profiling:** no transcriptomic, proteomic, metabolomic, single-cell or CRISPR-screen data specific to COXPD25 were retrieved.
- **Isogenic iPSC pair** now available for such studies: patient line ISMMSi060-A and corrected line ISMMSi060-A-1 (PMID:39874649, PMID:42361764).

## 7. Anatomical structures affected

- **Organs and systems**
  - Nervous system: brain. I could not verify a UBERON ID for brain.
  - Inner ear: UBERON:0001846 (internal ear); UBERON:0001844 (cochlea).
  - Skeleton: UBERON:0001130 (vertebral column), UBERON:0001273 (ilium), UBERON:0000981 (femur), and the chest wall.
  - Skeletal muscle (hypotonia): UBERON:0001134 (skeletal muscle tissue).
  - Growth and feeding: systemic.
- **Cells:** neuron (CL:0000540); cochlea auditory hair cell (CL:4023120); chondrocyte (CL:0000138), putative; cell of skeletal muscle (CL:0000188). Cells used for diagnosis and study are fibroblast (CL:0000057) and lymphoblast (CL:0017005).
- **Subcellular:** mitochondrial matrix (GO:0005759), the site of MARS2-mediated aminoacylation and mitoribosomal translation.
- **Lateralization:** the hearing loss and skeletal findings are bilateral or symmetric, as expected for a systemic disorder. Laterality was not explicitly reported.

## 8. Temporal development

- **Onset:** Infancy. Pectus carinatum is listed as neonatal in OMIM. Failure to thrive was evident by 7 months in the 2025 patient (PMID:39995633).
- **Course:** Chronic and lifelong. The neurodevelopmental course appears static to slowly evolving over the short follow-up available. ARSAL, the allelic disorder caused by rearrangements, is instead neurodegenerative (PMID:22448145).
- **Skeletal changes:** Became radiologically evident between ages 2 and 4 (PMID:39995633).
- **Remission:** No spontaneous remission has been reported. Improvement in growth and development was reported after vitamin supplementation in one case (PMID:39995633).
- **Stages and critical periods:** Not defined.

## 9. Inheritance and population

- **Inheritance:** Autosomal recessive, HP:0000007 ([MedGen](https://https.ncbi.nlm.nih.gov/medgen/1799165)). All reported patients are compound heterozygous.
- **Prevalence and incidence:** Unknown. Only three molecularly confirmed patients are published, from two families (one in the USA, one in Japan).
- **Penetrance, expressivity, anticipation, mosaicism:** No data. Variable expressivity is suggested by the different skeletal phenotype and fibroblast biochemistry across families.
- **Founder effects, carrier frequency, sex ratio:** No data. Reported patients include both sexes.
- **Consanguinity:** Not reported in the published families.

## 10. Diagnostics

- **Genetic testing:** The diagnosis rests on exome or genome sequencing, or a nuclear mitochondrial gene panel. Whole exome sequencing (NCIT:C101295) identified the variants in the index family (PMID:25754315). MARS2 is on Genomics England PanelApp panels for mitochondrial disorders and possible mitochondrial disorder (nuclear genes), where the COXPD25 link is flagged with "?" ([PanelApp](https://panelapp.genomicsengland.co.uk/panels/112/gene/MARS2)).
  - Copy-number analysis of MARS2 matters because rearrangements cause ARSAL.
  - mtDNA testing mainly serves to exclude mtDNA causes of combined OXPHOS deficiency.
- **Biochemistry:** Plasma lactate (PMID:39995633). Urinary organic acids for 3-methylglutaconic acid (from the OMIM synopsis).
- **Respiratory chain assays:** Fibroblast complex I and IV activities, and immunoblotting for NDUFB8 and COXII (PMID:25754315). A normal fibroblast result does not exclude the diagnosis (PMID:39995633). Muscle biopsy results were not reported in the retrieved abstracts.
- **Imaging:** Brain MRI (atrophy, per OMIM). A skeletal survey, given the platyspondyly and epiphyseal findings.
- **Hearing:** Audiology or ABR for sensorineural hearing loss.
- **Functional confirmation:** Rescue with wild-type MARS2 in patient cells (PMID:25754315). In research, iPSC-derived cells (PMID:39874649).
- **Differential diagnosis**
  - Other mitochondrial aminoacyl-tRNA synthetase disorders (NARS2, IARS2, LARS2 and others), which share hearing loss and developmental phenotypes ([search results](https://ojrd.biomedcentral.com/counter/pdf/10.1186/s13023-024-03310-x.pdf)).
  - Other COXPD types.
  - Mucopolysaccharidoses, because of the skeletal phenotype; excluded by normal GAGs and enzyme activity (PMID:39995633).
  - Spondyloepiphyseal dysplasias.
  - ARSAL.
- **Screening:** No newborn screening exists. Cascade and carrier testing of relatives is possible once the familial variants are known.
- **Diagnostic criteria:** No formal criteria exist. General mitochondrial disease criteria would apply.

## 11. Outcome and prognosis

No survival, mortality or life-expectancy data exist. All reported patients were alive at the time of reporting, and the oldest were children (PMID:25754315, PMID:39995633).

Expected morbidity is developmental disability, hearing impairment, and growth and skeletal problems. Prognostic factors and biomarkers have not been identified. Lactate and fibroblast complex activities have no established prognostic value.

## 12. Treatment

There is no disease-specific therapy, and no clinical trials were found for COXPD25 or MARS2.

- **Vitamin/cofactor supplementation** (NCIT:C1505, Dietary Supplement): improved growth and development in the 2025 patient (PMID:39995633). The regimen is not detailed in the retrieved abstract.
  - Commonly used mitochondrial cofactors include coenzyme Q10 (CHEBI:46245), riboflavin (CHEBI:17015), thiamine (CHEBI:18385, labeled thiamine(1+)) and carnitine (CHEBI:16347, labeled (R)-carnitine). Whether any of these were given in this case is not documented in the retrieved sources.
- **Supportive care**
  - Hearing aids (NCIT:C183182) or cochlear implants (NCIT:C157820, Cochlear Implant).
  - Nutritional support for failure to thrive and feeding difficulties.
  - Physical therapy (NCIT:C15302), plus occupational and speech therapy.
  - Orthopedic monitoring of the spine and chest wall.
  - Avoidance of mitochondrial-toxic drugs (general mitochondrial practice; not MARS2-specific).
- **Advanced therapies:** None. An isogenic CRISPR-corrected iPSC line exists "for studying MARS2 mitochondrial dysfunction and therapy" (PMID:42361764, paraphrased). This is a research tool, not a therapy.
- **Pharmacogenomics:** No data.

## 13. Prevention

- **Primary prevention:** Genetic counseling (NCIT:C15240). Each pregnancy of a carrier couple has a 25% recurrence risk.
- **Reproductive options:** Carrier testing of relatives, prenatal diagnosis, or preimplantation genetic testing using the familial variants.
- **Secondary prevention:** Early audiologic and developmental assessment after diagnosis.
- **Tertiary prevention:** Surveillance for hearing, growth, skeletal and metabolic complications.
- **Not applicable:** vaccines, public-health or environmental measures, and prophylaxis.

## 14. Other species and natural disease

No naturally occurring MARS2 disease in animals was found; OMIA was not searched.

Orthologs are conserved:
- *Drosophila melanogaster* (NCBITaxon:7227): *Aats-met* (PMID:22448145)
- *Caenorhabditis elegans* (NCBITaxon:6239): *Y105E8A.20*, renamed *mars-2* (PMID:41359510)
- *Saccharomyces cerevisiae*: *MSM1*, "the structural gene for yeast mitochondrial methionyl-tRNA synthetase" (PMID:2645139)

The mouse ortholog *Mars2* exists, but I did not retrieve its IDs or phenotypes. The disease has no zoonotic relevance.

## 15. Model organisms

| Model | Genotype | Phenotypes | Recapitulation | Source |
|---|---|---|---|---|
| *Drosophila* | *Aats-met* mutants | photoreceptor degeneration (CL:0000210, photoreceptor cell), shortened lifespan, OXPHOS defects, UPRmt activation | neurodegeneration is closer to ARSAL; supports the translation and OXPHOS mechanism | PMID:22448145 |
| *C. elegans* | *mars-2* P447V missense (loss of function) | mild developmental delay, still viable; reduced mtDNA-encoded protein, lower membrane potential, fragmented mitochondria, UPRmt | recapitulates the translation defect and developmental delay; no hearing or skeletal correlate | PMID:41359510, PMID:39975410 |
| Human iPSC | ISMMSi060-A (p.Gln184*/p.Arg142Trp) and isogenic corrected ISMMSi060-A-1 | pluripotent, normal karyotype; no disease phenotype reported yet | patient-specific platform for differentiated cell types | PMID:39874649, PMID:42361764 |
| Patient fibroblasts and lymphoblasts | compound heterozygous | reduced MARS2; complex I and IV deficiency; rescued by wild-type MARS2 | direct human evidence | PMID:25754315 |
| Mouse | — | no *Mars2* knockout phenotype retrieved (MGI/IMPC not searched successfully) | — | — |

Relevant taxa: NCBITaxon:9606 (Homo sapiens), NCBITaxon:10090 (Mus musculus). No verified CL term exists for iPSCs.

**Limitations of the models:** None reproduce the hearing loss or skeletal dysplasia. The worm and fly alleles are not the patient alleles.

---

### Evidence summary (PMIDs)
- **25754315**: Webb BD et al., *Hum Mutat* 2015. Index COXPD25 family; human clinical and in vitro evidence.
- **39995633**: Iijima H et al., *Mol Genet Metab Rep* 2025. Third patient, skeletal phenotype, response to vitamins; human clinical.
- **22448145**: Bayat V et al., *PLoS Biol* 2012. ARSAL (allelic disorder), patient cells and *Drosophila*.
- **41359510** and **39975410**: Thapa BV et al., 2026 and 2025. *C. elegans* mars-2.
- **39874649** and **42361764**: Salemi SE et al. 2025; Liu NN et al. 2026. iPSC lines.
- **2645139**: Tzagoloff A et al., 1989. Yeast *MSM1*.

**Not completed in this session:**
- a full ClinVar P/LP tally
- gnomAD allele frequencies
- mouse model data
- MONDO and UBERON "brain" ID checks (OLS timeouts)
- an HPO term for 3-methylglutaconic aciduria

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 16 |
| Resolved | 16 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 9 |
| Quoted claims found in source | 7 |
| Quoted claims **not** found in source | 2 |
| References weighed for topical relevance | 16 |
| On topic | 6 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:42361764` *(abstract only)*: "for studying MARS2 mitochondrial dysfunction and therapy"
  - closest text in source: "The corrected line retained normal morphology, pluripotency, genomic integrity, and differentiation capacity, providing a valuable resource to study MARS2-related mitochondrial dysfunction and therapeutic strategies for COXPD25."
- `PMID:2645139` *(abstract only)*: "the structural gene for yeast mitochondrial methionyl-tRNA synthetase"
  - closest text in source: "Mitochondrial extracts prepared from the mutant with the disrupted copy of MSM1 were found to be defective in acylation of the two mitochondrial methionyl-tRNAs thereby confirming the identity of MSM1 as the structural gene for the mitochondrial methionyl-tRNA synthetase"

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 58 |
| Resolved | 3 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 52 |
| Not in the configured ontologies | 3 |
| Terms whose name was checked | 1 |
| Terms named correctly | 1 |
| Terms named as a **different** term | 0 |

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `CL:0000540` - called "Neurons", "Cells:** neuron"

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `OMIM:616430` (4 mentions)
- `ORPHA:447954` (1 mention), reported as "Orphanet"
- `DOID:0111468` (5 mentions), reported as "Disease Ontology"

### Terms the ontology service could not be reached for

51 term(s) could not be checked because the ontology service was unreachable (a timeout, 5xx, 408 or 429), not because anything looks wrong with them. Re-run when the service is reachable -- the label cache resumes, so only the unresolved terms are retried:

- `MONDO:0014636` (3 mentions)
- `HP:0001263` (1 mention)
- `HP:0000407` (1 mention)
- `HP:0000768` (1 mention)
- `HP:0011968` (1 mention)
- `HP:0000926` (1 mention)
- `HP:0003468` (1 mention)
- `HP:0005819` (1 mention)
- `HP:0003128` (1 mention)
- `HP:0011923` (1 mention)
- `HP:0008347` (1 mention)
- `HP:0002059` (1 mention)
- `CHEBI:144330` (1 mention)
- `GO:0004825` (1 mention)
- `CHEBI:16643` (1 mention)
- `CHEBI:16552` (1 mention)
- `GO:0032543` (2 mentions)
- `GO:0070124` (1 mention)
- `GO:0006120` (1 mention)
- `GO:0032981` (1 mention)
- `CHEBI:24996` (1 mention)
- `GO:0034514` (1 mention)
- `CL:0000540` (2 mentions)
- `CL:4023120` (2 mentions)
- `CL:0000138` (2 mentions)
- `UBERON:0001846` (1 mention)
- `UBERON:0001844` (1 mention)
- `UBERON:0001130` (1 mention)
- `UBERON:0001273` (1 mention)
- `UBERON:0000981` (1 mention)
- `UBERON:0001134` (1 mention)
- `CL:0000188` (1 mention)
- `CL:0000057` (1 mention)
- `CL:0017005` (1 mention)
- `GO:0005759` (1 mention)
- `HP:0000007` (1 mention)
- `NCIT:C101295` (1 mention)
- `NCIT:C1505` (1 mention)
- `CHEBI:46245` (1 mention)
- `CHEBI:17015` (1 mention)
- `CHEBI:18385` (1 mention)
- `CHEBI:16347` (1 mention)
- `NCIT:C183182` (1 mention)
- `NCIT:C157820` (1 mention)
- `NCIT:C15302` (1 mention)
- `NCIT:C15240` (1 mention)
- `NCBITaxon:7227` (1 mention)
- `NCBITaxon:6239` (1 mention)
- `CL:0000210` (1 mention)
- `NCBITaxon:9606` (1 mention)
- `NCBITaxon:10090` (1 mention)

### Terms whose obsolescence could not be checked

2 term(s) resolved, so they exist, but the ontology service was unreachable for the deprecation check -- treat their obsolescence as unknown rather than clean, and re-run to confirm:

- `HP:0001508` (1 mention)
- `HP:0004322` (1 mention)

3 of 58 terms resolved to a current term; the rest could not be looked up either way.