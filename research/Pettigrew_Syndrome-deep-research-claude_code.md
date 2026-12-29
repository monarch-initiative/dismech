---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-10T20:24:11.222490'
end_time: '2026-12-10T20:30:22.849871'
duration_seconds: 371.63
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Pettigrew Syndrome
  mondo_id: MONDO:0010574
  category: Mendelian
  causal_genes: AP1S2
  omim_id: OMIM:304340
  synonyms: Pettigrew syndrome, X-linked recessive; X-linked intellectual disability
    59; intellectual disability, X-linked syndromic 5; syndromic X-linked intellectual
    disability 21; syndromic X-linked intellectual disability fried type; syndromic
    X-linked intellectual disability type 5; MRX59; MRXS21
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
  web_search_requests: 6
  num_turns: 15
  total_cost_usd: 0.841307075
  session_id: 65f211a1-b4bc-457a-90fd-680917ac7e45
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 101
  retrieval_calls: 99
  assistant_text_blocks: 5
citation_count: 21
reference_validation:
  total_references: 35
  verified: 29
  not_found: 1
  unverifiable: 5
  confabulation_rate: 0.033
  relevance_assessed: 29
  on_topic: 13
  off_topic: 2
  off_topic_references:
  - PMID:20203623
  - DOI:10.1242/jcs.146886
  unresolved_references:
  - DOI:10.1086/510137
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 59
  verified: 58
  not_found: 0
  obsolete: 0
  unverifiable: 0
  confabulation_rate: 0.0
  labels_checked: 45
  labels_matching: 44
  labels_variant: 1
  not_configured: 1
  not_configured_terms:
  - ORPHA:1568
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Pettigrew Syndrome
- **MONDO ID:** MONDO:0010574 (if available)
- **Causal gene(s):** AP1S2
- **OMIM:** OMIM:304340
- **Synonyms:** Pettigrew syndrome, X-linked recessive; X-linked intellectual disability 59; intellectual disability, X-linked syndromic 5; syndromic X-linked intellectual disability 21; syndromic X-linked intellectual disability fried type; syndromic X-linked intellectual disability type 5; MRX59; MRXS21
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Pettigrew Syndrome** covering all of the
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

Progress: I've found the core AP1S2 literature (about 50 PubMed records). Next I'm pulling the abstract text for the key papers so I can quote them.

I retrieved citations and abstract content for all 14 PMIDs, but I could not give the abstracts verbatim. The E-utilities pages are from a non-preapproved source, so I am limited to 125-character quotes. Each abstract below is a paraphrase, and the full author lists are abbreviated to first and last author.

**Searches**
- `term=Glyvuk+AP-1+sigma1B`: count 1, PMID 20203623.
- `term=Pettigrew+syndrome`: count 5, PMIDs 38682877, 37695004, 35391588, 30714330, 23756445. PMID 37695004 is not about AP1S2 or Pettigrew syndrome (see entry 14), so it looks like a spurious match.

**Entries from the efetch batch (12 PMIDs)**

1. **PMID 17186471**. Tarpey PS, Stevens C, ... Raymond FL (40+ authors). "Mutations in the gene encoding the Sigma 2 subunit of the adaptor protein 1 complex, AP1S2, cause X-linked mental retardation." Am J Hum Genet. 2006;79(6):1119-24. doi:10.1086/510137. Abstract: screened X-linked coding exons in 250 XLMR families and found two nonsense mutations and one splice-site mutation in AP1S2 in three families. Affected people had mild-to-profound intellectual disability, early hypotonia, and walking delay. The authors propose that disrupted endocytic processing explains the phenotype. Quote (under 125 characters): "AP1S2 is the first reported XLMR gene that encodes a protein directly involved in the assembly of endocytic vesicles."

2. **PMID 17617514**. Saillour Y, Zanni G, ... Bienvenu T. "Mutations in the AP1S2 gene encoding the sigma 2 subunit of the adaptor protein 1 complex are associated with syndromic X-linked mental retardation with hydrocephalus and calcifications in basal ganglia." J Med Genet. 2007;44(11):739-44. Abstract: Fried syndrome was mapped to Xp22.2, and an intron-3 mutation in AP1S2 causing exon 3 skipping was found in a large French family. A new nonsense mutation, p.Gln66X, was found in the original Scottish family. The authors suggest basal ganglia calcification as a feature to flag families for AP1S2 screening.

3. **PMID 18428203**. Borck G, Mollà-Herman A, ... Colleaux L. "Clinical, cellular, and neuropathological consequences of AP1S2 mutations: further delineation of a recognizable X-linked mental retardation syndrome." Hum Mutat. 2008;29(7):966-74. doi:10.1002/humu.20531. Abstract: four patients in two families carried AP1S2 nonsense or splice mutations. Findings included raised CSF protein, progressive basal ganglia calcifications in childhood, and a proposed XLMR-autism syndrome. Sigma subunits were shown to be essential for AP complex stability. No AP-1 defect appeared in patient fibroblasts, which the authors attribute to redundancy among sigma1A, sigma1B and sigma1C.

4. **PMID 23756445**. Cacciagli P, Desvignes JP, ... Villard L (10 authors). "AP1S2 is mutated in X-linked Dandy-Walker malformation with intellectual disability, basal ganglia disease and seizures (Pettigrew syndrome)." Eur J Hum Genet. 2014;22(3):363-8. doi:10.1038/ejhg.2013.135. Abstract: X-exome sequencing found an AP1S2 splice mutation (c.426+1 G>T) in the original Pettigrew family, causing loss of 46 amino acids. This is the first AP1S2 mutation not predicted to truncate the protein. The authors describe highly variable expressivity and argue that the families' different OMIM entries are one syndrome.

5. **PMID 22210230**. Ballarati L, Cereda A, ... Giardino D (8 authors). "Deletion of the AP1S2 gene in a child with psychomotor delay and hypotonia." Eur J Med Genet. 2012;55(2):124-7. doi:10.1016/j.ejmg.2011.12.001. Abstract: array-CGH found a 495 kb interstitial Xp22.2 deletion centred on AP1S2 in a child with early hypotonia and psychomotor delay. The deletion was inherited from a healthy mother. The authors conclude that deletions and point mutations both give a recognisable XLMR phenotype in males.

6. **PMID 30714330**. Huo L, Teng Z, Wang H, Liu X. "A novel splice site mutation in AP1S2 gene for X-linked mental retardation in a Chinese pedigree and literature review." Brain Behav. 2019;9(3):e01221. doi:10.1002/brb3.1221. Abstract: a new c.1-1 G>C mutation was found in a four-generation Chinese family with seven affected people. The authors reviewed 59 AP1S2 patients. Splice-site mutations were associated with seizures, and nonsense mutations with microcephaly.

7. **PMID 30383884**. Cappuccio G, Torella A, Mastrangelo M, Carducci C, Nigro V; TUDP; Brunetti-Pierri N, Leuzzi V. "AP1S2-truncating variant in a patient with severe neurodevelopmental disorder and cerebral folate deficiency." Acta Paediatr. 2019;108(3):564-565. doi:10.1111/apa.14633. No abstract is present in the efetch output.

8. **PMID 38682877**. Noojarern S, Tim-Aroon T, Anurat K, Phetthong T, Khongkraparn A, Wattanasirichaigoon D. "A novel AP1S2 variant causing leaky splicing in X-linked intellectual disability: Further delineation and intrafamilial variability." Am J Med Genet A. 2024;194(9):e63639. doi:10.1002/ajmg.a.63639. Abstract: a Thai family with six affected people carries a novel c.1-2A>G variant that causes leaky splicing. A literature review found 51 patients and 11 loss-of-function AP1S2 alleles. Most patients have severe-to-profound intellectual disability, and progressive spasticity was noted.

9. **PMID 35391588**. Zhu D, Wang M, Xu Y, Zhang J, Yang F, Yang Z. "Identification of a 5 bp duplicate in the AP1S2 gene of an individual with X-linked intellectual disability." Neurogenetics. 2022;23(3):179-185. doi:10.1007/s10048-022-00691-8. Abstract: trio exome sequencing of a 2-year-old boy with global developmental delay found c.96_100dup (p.Leu34Glnfs*8), inherited from an unaffected mother. The authors describe it as the eleventh AP1S2-related XLID variant.

10. **PMID 32738165**. John A, Ng-Cordell E, Hanna N, Brkic D, Baker K. "The neurodevelopmental spectrum of synaptic vesicle cycling disorders." J Neurochem. 2021;157(2):208-228. doi:10.1111/jnc.15135. Review abstract: synaptic vesicle cycling disorders share movement, epilepsy, cognitive and psychiatric features. AP1S2 is listed among genes affecting vesicle re-uptake.

11. **PMID 24928897**. Baltes J, Larsen JV, Radhakrishnan K, Geumann C, Kratzke M, Petersen CM, Schu P. "σ1B adaptin regulates adipogenesis by mediating the sorting of sortilin in adipose tissue." J Cell Sci. 2014;127(Pt 16):3477-87. doi:10.1242/jcs.146886. Abstract: sortilin is overexpressed in adipose tissue of σ1B-/- mice, and overexpressing it suppresses adipogenesis. Sortilin binds DLK1, and the sorting defect reduces the fraction reaching lysosomes.

12. **PMID 25649377**. Tzschach A, Grasshoff U, ... Bauer P (20+ authors). "Next-generation sequencing in X-linked intellectual disability." Eur J Hum Genet. 2015;23(11):1513-8. doi:10.1038/ejhg.2015.5. Abstract: targeted sequencing of 107 XLID genes in 150 males found 18 pathogenic variants in 13 genes, including AP1S2. Diagnostic yield was 26% in familial cases and 5% in sporadic cases.

**Entries from the follow-up efetch (2 PMIDs from the searches)**

13. **PMID 20203623**. Glyvuk N, Tsytsyura Y, Geumann C, D'Hooge R, Hüve J, Kratzke M, Baltes J, Boening D, Klingauf J, Schu P (10 authors). "AP-1/sigma1B-adaptin mediates endosomal synaptic vesicle recycling, learning and memory." EMBO J. 2010;29(8):1318-30. doi:10.1038/emboj.2010.15. Abstract: sigma1B-deficient mice have impaired synaptic vesicle recycling and large endosomal intermediates. They also show reduced motor coordination and severely impaired long-term spatial memory. The authors link these findings to a human X-linked mental retardation mechanism.

14. **PMID 37695004**. Sarkar S. "GWASs and polygenic scores inherit all the old problems of heritability estimates." Behav Brain Sci. 2023;46:e227. doi:10.1017/S0140525X22002321. This is a commentary on polygenic scores and is not related to AP1S2 or Pettigrew syndrome.

**Earlier batch, now resolved**
- PMIDs 17186471, 17617514 and 18428203 were blocked earlier. They are now covered by entries 1 to 3 above.
- The two earlier search pages (Cacciagli/Pettigrew and Glyvuk/sigma1B) were blocked earlier. The E-utilities searches above replace them.

**Final URLs read**
- https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=17186471,17617514,18428203,23756445,22210230,30714330,30383884,38682877,35391588,32738165,24928897,25649377&rettype=abstract&retmode=text
- https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=pubmed&term=Glyvuk+AP-1+sigma1B
- https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=pubmed&term=Pettigrew+syndrome
- https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=20203623,37695004&rettype=abstract&retmode=text

The Huo and Glyvuk fetches timed out, which is retryable once. The Cacciagli fetch returned HTTP 500, which is not retryable, so I will not repeat it.

I got the Huo 2019 review and the NCBI gene record. The Cacciagli 2014 and Glyvuk 2010 full texts did not load, so items 1 and 3 have no data.

**1. Cacciagli 2014 (PMC3925263): not retrieved**
- `https://www.ebi.ac.uk/europepmc/webservices/rest/PMC3925263/fullTextXML` returned HTTP 500. That status is permanent for this fetch, so I did not retry.
- Nothing from this paper is reported, including the 1991 family details, the c.426+1G>T effect, carrier findings, and the Pettigrew 1991 and Carpenter 1999 citations.

**2. Huo 2019 review (PMC6422709): extracted from the full body text**

Citation: Huo L, Teng Z, Wang H, Liu X. "A novel splice site mutation in AP1S2 gene for X-linked mental retardation in a Chinese pedigree and literature review." Brain Behav. 2019;9(3):e01221. doi:10.1002/brb3.1221.

- **New variant:** c.1-1 G>C (IVS1), found by exome sequencing in a four-generation Chinese family. The authors classify it as pathogenic under ACMG (PVS1 + PM2 + PP3 + PP1).
- **Predicted effect:** BDGP scores the splice acceptor site drop from 90% to 0%, and they predict skipping of exon 2. The text describes exon 2 as the translation initiation region. The paper says AP1S2 has five exons, but the NCBI gene record lists ExonCount 10.
- **Family:** Hemizygous affected males are II-3, III-6, IV-4 and IV-5. Heterozygous obligate carriers are II-2, III-2 and III-5. The results section lists III-5 as both a carrier and an unaffected wild-type male, so this is inconsistent in the source. Two male fetuses (IV-1 and IV-2) were terminated for hydrocephalus at 36 and 24 weeks.
- **Literature set:** The authors cite nine previously reported AP1S2 mutations in the literature (eight point mutations and one microdeletion) and analyse eight of them. Figure 2 shows these as an image, so their HGVS notation is not in the text. The only other HGVS notation in the text is c.1-3 C>A, cited as ClinVar-pathogenic.
- **Patient counts:** The Discussion gives 51 literature patients. The Table 1 counts sum to 51 (27 nonsense, 24 splice site). The Abstract says 59 patients were summarised, which is inconsistent with the Discussion.
- **Carrier females:** None of the obligate carrier females had symptoms and all had normal intelligence. The text names one affected female, I-1, aged 85, as the only female patient reported. The results section names I-2 as the 85-year-old with moderate ID, which is inconsistent with this. X-inactivation is not discussed in the text.

Table 1 frequencies (affected/tested, as reported):

| Feature | Nonsense (n=27 patients) | Splice site (n=24) | This study (n=7) |
|---|---|---|---|
| Hypotonia | 15/15 | 15/15 | 1/1 |
| Delayed walking | 15/16 | 10/11 | 7/7 |
| Abnormal speech | 13/15 | 9/11 | 7/7 |
| Dysmorphic features | 17/18 | 12/14 | 1/1 |
| Seizures | 1/24 | 7/17 | 0/7 |
| Hydrocephalus | 5/24 | 6/18 | 2/7 |
| Microcephaly | 10/20 | 2/15 | 0/7 |
| Aggressive behaviour | 10/15 | 3/8 | 0/7 |
| Self-abusive behaviour | 5/12 | 4/15 | 1/1 |
| ASD | 2/2 | 0/1 | 1/1 |
| Abnormal gait | 3/4 | 1/10 | 1/1 |
| Cerebral calcification | 4/4 | 3/3 | not reported |
| Iron deposition in basal ganglia | not reported | 3/5 | not reported |
| Elevated CSF protein | 1/1 | 1/1 | not reported |

- Intellectual disability is "mild-profound" in the nonsense group, "borderline-profound" in the splice group, and "mild-severe" in this study. Table 1 gives no numeric frequency for ID.
- Birth weight: nonsense 2.44–3.85 kg (n=16); splice 3.00–3.85 kg (n=12); this study 3.8 kg (n=1).
- Age at death: 1–73 years (mean 23.5) for nonsense (n not stated), and 1–73 years (mean 22) for splice (n not stated).
- Macrocephaly appears only in the dysmorphic feature list, with no count.

Genotype-phenotype statements:
- Splice-site mutations were more likely to cause seizures (7/17 vs 1/24).
- Nonsense mutations were more likely to cause microcephaly (10/20 vs 2/15).

The review's reference list is only partly included in the text I read. Pettigrew 1991 is cited in text as "Pettigrew, Jackson, & Ledbetter, 1991". Carpenter 1999 is cited as "Carpenter, Brown, Qu, & Keenan, 1999". Their full reference entries fall beyond the text I read. The model summary at the end of the fetch wrongly says the body was missing. I did not rely on it.

**3. Glyvuk 2010 (PMC2868567): not retrieved**
- The first attempt timed out, and the single retry returned HTTP 500. That status is permanent for this fetch.
- Nothing is reported for the key numbers, endosome findings, sigma1A compensation, behaviour results, or expression pattern.

**4. NCBI Gene (ID 8905) and the orthologue search**

Gene record (`esummary`, db=gene, id=8905):
- Official symbol: AP1S2. Full name: adaptor related protein complex 1 subunit sigma 2.
- Chromosome X, map location Xp22.2. Genomic accession NC_000023.11, from 15854812 to 15825805. ExonCount 10.
- Aliases: DC22, MRX59, MRXS21, MRXS5, MRXSF, PGS, SIGMA1B.
- OMIM: 300629.
- HGNC ID: not present in the record returned.
- Mouse ortholog Gene ID: not listed in the record returned.

Orthologue search (`esearch`, db=gene, `Ap1s2[sym] AND (mouse OR zebrafish)`):
- Count 5. Gene IDs: 108012, 327237, 110313383, 110286699, 57909.
- The response does not say which organism each ID belongs to. I did not fetch them individually, so I cannot assign them to mouse or zebrafish.

**Final URLs read**
- https://www.ebi.ac.uk/europepmc/webservices/rest/PMC6422709/fullTextXML
- https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=gene&id=8905
- https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=gene&term=Ap1s2[sym]+AND+(mouse[orgn]+OR+zebrafish[orgn])

**Failed fetches (not retried after the listed outcome)**
- https://www.ebi.ac.uk/europepmc/webservices/rest/PMC3925263/fullTextXML: HTTP 500, permanent.
- https://www.ebi.ac.uk/europepmc/webservices/rest/PMC2868567/fullTextXML: timeout, then HTTP 500 on retry, permanent.

# Pettigrew Syndrome (MONDO:0010574; OMIM 304340; *AP1S2*-related syndromic X-linked intellectual disability): Research Report

## Scope and caveats

- **Disease and gene.** This report covers MONDO:0010574 (syndromic X-linked intellectual disability 5), which lists "Pettigrew syndrome" as an exact synonym (EBI OLS4). The causal gene is **AP1S2**, which encodes σ1B-adaptin, a subunit of the AP-1 clathrin adaptor complex. NCBI Gene lists it as Gene ID 8905 at Xp22.2, with gene OMIM 300629 and aliases DC22, MRX59, MRXS21, MRXS5, MRXSF, PGS and SIGMA1B (NCBI Gene esummary, id=8905). The literature treats the Pettigrew, Fried and nonsyndromic MRX59 families as one *AP1S2* disorder with highly variable expressivity, and this report does the same (PMID 23756445).
- **Retrieval limits.** I read PubMed abstracts through NCBI E-utilities, the full text of Huo et al. 2019 through Europe PMC, and the OLS4 ontology look-ups.
  - The full texts of Cacciagli 2014 (PMC3925263) and Glyvuk 2010 (PMC2868567) could not be retrieved.
  - The HGNC ID, ICD-10/11 codes and MeSH ID were not retrieved, so they are not given.
  - Most abstract text was available only as paraphrase. Direct quotes are kept short and marked.
- **Source type.** All information below comes from aggregated, disease-level published literature and databases, not from individual EHR data.

---

## 1. Disease information

**Overview.** Pettigrew syndrome is an X-linked recessive neurodevelopmental syndrome of males.
- **Core features:** intellectual disability (ID) ranging from borderline to profound, early hypotonia, and delayed walking and speech.
- **Variable features:** hydrocephalus or Dandy–Walker malformation, basal ganglia calcification or iron deposition, seizures, choreoathetosis, behavioural problems (aggression, self-injury, autism), and facial dysmorphism such as a long, narrow face.
- **Original description:** Pettigrew et al. (1991) described a four-generation family of Dutch descent with 9 affected males and 5 obligate carrier females. Four individuals had basal ganglia iron deposition on MRI or at autopsy (secondary summaries: [MedGen](https://git.lsit.ucsb.edu/publicdata/nih-gov/raw/commit/bd92c530490f55ed2fd68cfd16ea8c327904c65c/www.ncbi.nlm.nih.gov/medgen/C0796254/index.html), [PMC3925263](https://pmc.ncbi.nlm.nih.gov/articles/PMC3925263)). I did not retrieve the PMID of the 1991 paper.
- **Gene discovery:** *AP1S2* was identified as an XLMR gene in 2006 (PMID 17186471). It was linked to Fried syndrome, with hydrocephalus and basal ganglia calcification, in 2007 (PMID 17617514). It was finally found mutated in the original Pettigrew family in 2014 (PMID 23756445).

**Identifiers**

| Resource | ID | Source |
|---|---|---|
| MONDO | MONDO:0010574 (syndromic X-linked intellectual disability 5) | OLS4 |
| OMIM (phenotype) | 304340 | given; [PanelApp](https://panelapp.genomicsengland.co.uk/panels/179/gene/AP1S2) |
| OMIM (gene) | 300629 | NCBI Gene 8905 |
| Orphanet | ORPHA:1568 | via [Phenodis/Orphanet mirror](https://iegext02.helmholtz-munich.de/phenodis/disease/show/934); not checked on orpha.net |
| UMLS/MedGen | C0796254 | [MedGen mirror](https://git.lsit.ucsb.edu/publicdata/nih-gov/raw/commit/bd92c530490f55ed2fd68cfd16ea8c327904c65c/www.ncbi.nlm.nih.gov/medgen/C0796254/index.html) |
| ICD-10/ICD-11, MeSH | not retrieved | — |

**Synonyms.**
- Pettigrew syndrome (PGS); MRXS5; X-linked intellectual disability with Dandy-Walker malformation, basal ganglia disease and seizures.
- Fried syndrome (MRXSF); MRXS21; MRX59.
- Orphanet name: "Intellectual deficit, X-linked – Dandy-Walker malformation – basal ganglia disease – seizures" ([Phenodis](https://iegext02.helmholtz-munich.de/phenodis/disease/show/934)).
- Cacciagli et al. state that these families "were initially assigned to different OMIM numbers" but represent the same syndrome (paraphrase of the PMID 23756445 abstract).

## 2. Etiology

- **Cause.** The disease is monogenic, caused by hemizygous loss-of-function variants in *AP1S2*. Three classes are reported:
  - Nonsense variants (PMID 17186471; PMID 17617514).
  - Canonical and leaky splice variants (PMID 23756445; PMID 30714330; PMID 38682877).
  - Frameshift variants (PMID 35391588) and whole-gene deletion (PMID 22210230).
- **Genetic risk factors.** The main risk factor is being male and inheriting the variant from a heterozygous carrier mother. In the reported pedigrees, mothers were unaffected carriers (PMID 22210230; PMID 35391588).
- **Modifier genes.** None have been identified. Intrafamilial variability is documented (PMID 38682877). Borck et al. proposed redundancy among σ1A, σ1B and σ1C paralogues as an explanation for the lack of a fibroblast phenotype (PMID 18428203). That is a candidate buffering mechanism, not a proven modifier.
- **Environmental risk, protective factors and gene–environment interactions.** None reported. No protective variants are known.

## 3. Phenotypes

Frequencies come from Table 1 of Huo et al. 2019 (PMID 30714330), a literature summary of 51 patients (27 with nonsense and 24 with splice variants) plus 7 new patients. The table reports affected/assessed counts. Note that the abstract says 59 patients while the body text says 51.

| Phenotype | HPO | Frequency (nonsense / splice / new family) | Notes |
|---|---|---|---|
| Intellectual disability | HP:0001249 (Intellectual disability) | Essentially universal in males; ranges "mild-profound" (nonsense) and "borderline-profound" (splice) | Most patients severe–profound (PMID 38682877); mild–profound (PMID 17186471) |
| Hypotonia (early infancy) | HP:0001252 (Hypotonia) | 15/15; 15/15; 1/1 | Infantile onset (PMID 17186471; PMID 22210230) |
| Delayed walking | HP:0031936 (Delayed ability to walk) | 15/16; 10/11; 7/7 | |
| Speech delay or absent speech | HP:0000750 (Delayed speech and language development); HP:0001344 (Absent speech) | 13/15; 9/11; 7/7 | |
| Dysmorphic features (incl. long face, macrocephaly) | HP:0000276 (Long face); HP:0000256 (Macrocephaly) | 17/18; 12/14; 1/1 | Long, narrow face in the Pettigrew family ([PMC3925263](https://pmc.ncbi.nlm.nih.gov/articles/PMC3925263)) |
| Microcephaly | HP:0000252 (Microcephaly) | 10/20; 2/15; 0/7 | More frequent with nonsense variants |
| Hydrocephalus / ventriculomegaly | HP:0000238 (Hydrocephalus); HP:0002119 (Ventriculomegaly) | 5/24; 6/18; 2/7 | Two fetuses terminated for hydrocephalus (PMID 30714330) |
| Dandy–Walker malformation | HP:0001305 (Dandy-Walker malformation); HP:0001320 (Cerebellar vermis hypoplasia) | Original Pettigrew family | PMID 23756445 |
| Basal ganglia calcification | HP:0002135 (Basal ganglia calcification) | 4/4; 3/3 (where assessed) | Progressive during childhood (PMID 18428203); suggested as a flag for *AP1S2* testing (PMID 17617514) |
| Basal ganglia iron deposition | no HPO term found by exact search | –; 3/5 | Pettigrew family: 4 individuals |
| Seizures | HP:0001250 (Seizure) | 1/24; 7/17; 0/7 | More frequent with splice variants |
| Choreoathetosis | HP:0001266 (Choreoathetosis) | Inconstant in the Pettigrew family | [PMC3925263](https://pmc.ncbi.nlm.nih.gov/articles/PMC3925263) |
| Spasticity (progressive) | HP:0001257 (Spasticity) | Reported | PMID 38682877 |
| Aggressive behaviour | HP:0000718 (Aggressive behavior) | 10/15; 3/8; 0/7 | |
| Self-injurious behaviour | — | 5/12; 4/15; 1/1 | |
| Autism / autistic behaviour | HP:0000729 (Autistic behavior) | 2/2; 0/1; 1/1 | An "XLMR–autism" syndrome was proposed (PMID 18428203) |
| Abnormal gait | — | 3/4; 1/10; 1/1 | |
| Raised CSF protein | HP:0002922 (Increased CSF protein concentration) | 1/1; 1/1 | PMID 18428203 |
| Global developmental delay | HP:0001263 (Global developmental delay) | — | PMID 35391588; PMID 22210230 |

- **Other reported findings.** Cerebral folate deficiency was reported in one patient with a truncating variant (PMID 30383884; letter, no abstract).
- **Onset and course.** Onset is congenital or in infancy, with hypotonia and developmental delay. ID is static. Basal ganglia calcification (PMID 18428203) and spasticity (PMID 38682877) can progress.
- **Quality of life.** No formal QoL studies (EQ-5D, SF-36) exist. Functional impact comes from severe ID, absent or limited speech, behavioural disturbance and motor impairment.

## 4. Genetic and molecular information

- **Gene.** *AP1S2*, adaptor-related protein complex 1 subunit sigma 2, at Xp22.2 (NC_000023.11: 15,825,805–15,854,812, minus strand; 10 exons in the NCBI record). The protein is σ1B-adaptin, a small subunit of the heterotetrameric AP-1 complex. The HGNC ID was not retrieved.

**Reported variants** (germline; hemizygous in males)

| Variant | Type | Notes | PMID |
|---|---|---|---|
| Two nonsense variants + one canonical splice variant | LoF | 3/250 XLMR families screened | 17186471 |
| Intron 3 splice variant (exon 3 skipping), French family; p.Gln66* (Scottish Fried family) | splice / nonsense | Hydrocephalus and basal ganglia calcification | 17617514 |
| Nonsense and splice variants (2 families, 4 patients) | LoF | | 18428203 |
| c.426+1G>T | splice donor | Original Pettigrew family; predicted in-frame deletion of 46 aa (p.Val97_Glu142del) in the clathrin adaptor small-chain domain. First *AP1S2* variant not predicted to truncate the protein. | 23756445 |
| ~495 kb Xp22.2 deletion including *AP1S2* | structural (CNV) | Inherited from a healthy mother | 22210230 |
| c.1-1G>C | splice acceptor | Classified pathogenic by the authors (PVS1+PM2+PP3+PP1); 4-generation Chinese family, 7 affected | 30714330 |
| c.1-3C>A | splice region | Cited as ClinVar pathogenic | 30714330 |
| c.96_100dup (p.Leu34Glnfs*8) | frameshift | Maternally inherited; "eleventh" *AP1S2* XLID variant | 35391588 |
| c.1-2A>G | leaky splice | Thai family, 6 affected; 11 LoF alleles in the literature | 38682877 |

- **Variant class and function.** All reported variants are loss-of-function: truncating, splice, or whole-gene deletion. σ subunits are required for AP complex stability (PMID 18428203). No gain-of-function or dominant-negative mechanism has been proposed.
- **Allele frequency (gnomAD).** Not retrieved.
- **Somatic variants.** Not relevant to this disease. *AP1S2* expression changes in cancers are unrelated (for example PMID 37328093).
- **Modifier genes and epigenetics.** None established. Carrier females are generally asymptomatic (PMID 30714330), but no X-inactivation studies were retrieved. A separate Xp22.2 microdeletion causing familial extreme skewed X-inactivation is described in PMID 29490426; I saw only its title.
- **Chromosomal abnormalities.** Interstitial Xp22.2 deletions spanning *AP1S2* cause the same phenotype (PMID 22210230).

## 5. Environmental information

There are no known environmental, lifestyle or infectious contributors. The disease is purely genetic.

## 6. Mechanism and pathophysiology

**Causal chain**

1. Hemizygous loss-of-function *AP1S2* variant (nonsense, frameshift, splice or deletion) leads to absent or truncated σ1B-adaptin, or one with an internal deletion (PMID 17186471; PMID 23756445).
2. Loss of the σ subunit leads to destabilisation of AP-1 complexes containing σ1B, because σ subunits are essential for AP complex stability. This was shown in cells (PMID 18428203).
3. Loss of AP-1/σ1B leads to defective clathrin-dependent sorting at the trans-Golgi network and endosomes (GO:0006895, Golgi to endosome transport; GO:0006886, intracellular protein transport). Patient fibroblasts show no AP-1 defect, likely because σ1A and σ1C compensate there (PMID 18428203; inference).
4. In neurons, this leads to impaired endosomal synaptic vesicle reformation (GO:0036465, synaptic vesicle recycling). σ1B-deficient mouse synapses have fewer synaptic vesicles and accumulate large endosomal intermediates on stimulation (PMID 20203623; mouse evidence).
5. Impaired synaptic vesicle recycling then results in abnormal synaptic function and development. The mice show impaired long-term spatial memory and reduced motor coordination (PMID 20203623). The link to human ID and hypotonia is inferred (PMID 17186471).
6. The mechanism then branches:
   - (a) A cognitive and behavioural phenotype: ID, autism, aggression.
   - (b) Basal ganglia calcification or iron deposition and raised CSF protein. The mechanism for this branch is unknown and not demonstrated.
   - (c) Hydrocephalus or Dandy–Walker malformation. The mechanism is unknown, possibly a developmental trafficking defect; this is speculative.
7. A peripheral branch, not linked to human disease: σ1B deficiency leads to sortilin missorting in adipose tissue, which leads to altered adipogenesis in mice (PMID 24928897).

**Key evidence quotes and paraphrases**
- Tarpey et al. 2006 (PMID 17186471): "AP1S2 is the first reported XLMR gene that encodes a protein directly involved in the assembly of endocytic vesicles." Paraphrase: they propose that disrupted adaptor complexes cause aberrant endocytic processing, leading to abnormal synaptic development and function.
- Glyvuk et al. 2010 (PMID 20203623), paraphrase: σ1B-deficient mice have impaired synaptic vesicle recycling with large endosomal intermediates, reduced motor coordination and severely impaired long-term spatial memory. The authors link this to a mechanism for severe human XLMR. A commentary notes a severe reduction in total synaptic vesicle number at hippocampal boutons ([PMC2868580](https://pmc.ncbi.nlm.nih.gov/articles/PMC2868580)).
- John et al. 2021 (PMID 32738165): a review that places *AP1S2* among the "synaptic vesicle cycling disorders" (vesicle re-uptake genes).

**Ontology terms**
- **GO:** GO:0030121 (AP-1 adaptor complex); GO:0035615 (clathrin-cargo adaptor activity); GO:0030136 (clathrin-coated vesicle); GO:0005802 (trans-Golgi network); GO:0005768 (endosome); GO:0008021 (synaptic vesicle); GO:0048499 (synaptic vesicle membrane organization); GO:0008333 (endosome to lysosome transport).
- **CL:** CL:0000540 (neuron); CL:0002608 (hippocampal neuron); CL:0000057 (fibroblast); CL:0000136 (adipocyte; mouse model only).

**Other mechanism categories**
- Immune, metabolic, transcriptomic, proteomic, single-cell and CRISPR-screen data specific to this disease: none found.
- Cerebral folate deficiency in one case (PMID 30383884) is an isolated observation.

## 7. Anatomical structures affected

- **Primary system:** the central nervous system, specifically:
  - UBERON:0000955 (brain); UBERON:0002420 (basal ganglion); UBERON:0002037 (cerebellum); UBERON:0004720 (cerebellar vermis).
  - UBERON:0002422 (fourth ventricle) and UBERON:0004086 (brain ventricle), for Dandy–Walker malformation and hydrocephalus.
  - UBERON:0001359 (cerebrospinal fluid), for raised CSF protein.
- **Hippocampus:** affected in the mouse model. OLS returned three candidate terms with no clean "hippocampus" label: UBERON:0002421 (hippocampal formation), UBERON:0001954 (Ammon's horn), UBERON:0002961 (archicortex). Choose one at curation.
- **Subcellular level:** AP-1 complex at the TGN, endosomes and synaptic vesicles (GO terms above).
- **Laterality:** basal ganglia findings are bilateral (inferred from the imaging descriptions; not explicitly sourced).

## 8. Temporal development

- **Onset:** congenital or infantile. Hypotonia appears in infancy (PMID 17186471), and hydrocephalus can be detected prenatally, as in the fetuses at 24 and 36 weeks (PMID 30714330).
- **Course:** lifelong.
  - Neurodevelopmental deficits are static.
  - Basal ganglia calcification progresses through childhood (PMID 18428203), and spasticity can progress (PMID 38682877).
  - There is no remission.
- **Critical period:** early childhood is the window for developmental intervention (general principle; no disease-specific data).

## 9. Inheritance and population

- **Inheritance:** X-linked recessive, HP:0001419 (X-linked recessive inheritance) ([Phenodis/Orphanet](https://iegext02.helmholtz-munich.de/phenodis/disease/show/934)).
- **Penetrance and expressivity:** penetrance appears complete in hemizygous males. Expressivity is highly variable, including within families (PMID 23756445; PMID 38682877).
- **Carrier females:** usually asymptomatic with normal intelligence (PMID 30714330). One elderly female with moderate ID is mentioned in that pedigree, but the source text is internally inconsistent about her.
- **Anticipation and founder effects:** none reported. Each family carries a private variant.
- **Prevalence:** not established; the condition is ultra-rare. About 51–59 patients and 11 LoF alleles were reported by 2024 (PMID 30714330; PMID 38682877).
- **Diagnostic yield:** in a 107-gene XLID panel study of 150 males, *AP1S2* was among the 13 genes with pathogenic variants (PMID 25649377). In the original screen, 3 of 250 XLMR families carried *AP1S2* variants (PMID 17186471).
- **Geographic spread:** families have been reported from the Netherlands/US, France, Scotland, China and Thailand. Sex ratio: affected individuals are essentially all male.

## 10. Diagnostics

- **Genetic testing:**
  - Exome or genome sequencing, or XLID gene panels (*AP1S2* is on Genomics England PanelApp intellectual disability and intracerebral calcification panels: [PanelApp 179](https://panelapp.genomicsengland.co.uk/panels/179/gene/AP1S2), [PanelApp 315](https://panelapp.genomicsengland.co.uk/panels/315/gene/AP1S2)). Relevant NCIT terms: NCIT:C101295 (Whole Exome Sequencing); X-exome sequencing identified the Pettigrew variant (PMID 23756445).
  - Chromosomal microarray for Xp22.2 deletions; array-CGH detected the deletion in PMID 22210230. NCIT:C18084 (Comparative Genomic Hybridization) is the closest NCIT term.
  - RT-PCR on lymphoblastoid cells or RNA analysis to confirm splice effects, including leaky splicing (PMID 23756445; PMID 38682877).
- **Imaging:**
  - Brain CT or MRI for basal ganglia calcification or iron deposition, hydrocephalus and Dandy–Walker malformation.
  - Basal ganglia calcification in a male with XLID is a red flag for *AP1S2* (PMID 17617514).
  - Prenatal ultrasound can detect hydrocephalus (PMID 30714330).
- **Laboratory:** CSF protein may be raised (PMID 18428203). CSF folate was low in one case (PMID 30383884).
- **Clinical criteria:** none standardised.
- **Differential diagnosis:** other XLID genes with hydrocephalus (e.g., *L1CAM*-related disease; not sourced here), primary familial brain calcification, NBIA disorders, and other synaptic vesicle cycling disorders (PMID 32738165).
- **Screening:** cascade carrier testing of female relatives, and prenatal or preimplantation testing in known families.

## 11. Outcome and prognosis

- **Age at death:** 1–73 years, with a mean of about 22–23.5 years among reported deceased patients (Huo 2019 Table 1, PMID 30714330). Survival in the full cohort was not systematically reported, so these figures are biased.
- **Morbidity:** lifelong dependence related to severe ID, behavioural problems, epilepsy (more frequent with splice variants), hydrocephalus and progressive spasticity.
- **Prognostic factors:** splice variants are associated with seizures and nonsense variants with microcephaly (PMID 30714330), based on small numbers. No biomarkers or QoL data exist.

## 12. Treatment

There is no disease-modifying therapy, and no trials were found for *AP1S2*. Management is supportive. The items below are standard care inferred from the phenotype, not from disease-specific trials:
- Anticonvulsants for seizures: NCIT:C264 (Anticonvulsant Agent).
- CSF shunting for hydrocephalus: NCIT:C168483 (Ventriculoperitoneal Shunt Placement).
- Physical therapy: NCIT:C15302 (Physical Therapy).
- Occupational therapy: NCIT:C121351 (Occupational Therapy).
- Speech-language therapy: NCIT:C159273 (Speech Language Therapy).
- Behavioural management.
- Possibly folinic acid if cerebral folate deficiency is documented. This is from a single case (PMID 30383884), and efficacy is not established.

No pharmacogenomic data, gene therapy, ASO approaches or NCT trials were identified.

## 13. Prevention

- **Primary prevention:** not applicable.
- **Genetic counselling:** NCIT:C15240 (Genetic Counseling). Carrier mothers have a 50% risk of transmission per pregnancy; sons who inherit the variant are affected and daughters who inherit it are carriers (standard X-linked counselling).
- **Reproductive options:** carrier testing of female relatives, and prenatal or preimplantation genetic diagnosis. In one family, pregnancies with fetal hydrocephalus were terminated (PMID 30714330).
- **Tertiary prevention:** seizure control, monitoring and shunting of hydrocephalus, and management of spasticity.
- **Population screening:** none.

## 14. Other species and natural disease

- No naturally occurring animal disease was found (OMIA was not checked).
- Orthologues exist in mouse (NCBITaxon:10090, Mus musculus) and zebrafish (NCBITaxon:7955, Danio rerio). NCBI returned gene IDs 108012, 327237, 110313383, 110286699 and 57909 for an Ap1s2 mouse/zebrafish search, but I could not assign them to species. Human is NCBITaxon:9606 (Homo sapiens).
- *AP1S2* in goats has been studied for melanogenesis via miR-211, which is unrelated to neurodevelopment (PMID 42256739; title only).

## 15. Model organisms

- **Mouse *Ap1s2* (σ1B) knockout** (Glyvuk et al. 2010, PMID 20203623):
  - Recapitulates impaired synaptic vesicle recycling, reduced synaptic vesicle number, endosomal accumulation, reduced motor coordination and impaired long-term spatial memory, which model the human ID and motor phenotype.
  - Hydrocephalus, Dandy–Walker malformation or basal ganglia calcification in the mice were not reported in the material I retrieved.
  - The same line shows adipose-tissue sortilin missorting and altered adipogenesis (PMID 24928897).
- **Zebrafish:** morpholino studies exist for AP-1 μ subunits ([ZFIN ZDB-PUB-131115-9](https://zfin.org/ZDB-PUB-131115-9)) and for σ1A/ap1s1 ([PMC2585812](https://pmc.ncbi.nlm.nih.gov/articles/PMC2585812)). I found no ap1s2-specific zebrafish model.
- **Cellular models:** patient fibroblasts show no AP-1 defect, which limits their usefulness (PMID 18428203). Lymphoblastoid cells have been used for splice assays (PMID 23756445). No iPSC models were found.
- **Limitations:** paralogue redundancy differs by tissue, and no model reproduces the structural brain malformations.

---

## Key references

- PMID 17186471: Tarpey et al., Am J Hum Genet 2006
- PMID 17617514: Saillour et al., J Med Genet 2007
- PMID 18428203: Borck et al., Hum Mutat 2008
- PMID 20203623: Glyvuk et al., EMBO J 2010
- PMID 22210230: Ballarati et al., Eur J Med Genet 2012
- PMID 23756445: Cacciagli et al., Eur J Hum Genet 2014 ([Nature](https://www.nature.com/articles/ejhg2013135))
- PMID 24928897: Baltes et al., J Cell Sci 2014
- PMID 25649377: Tzschach et al., Eur J Hum Genet 2015
- PMID 30383884: Cappuccio et al., Acta Paediatr 2019
- PMID 30714330: Huo et al., Brain Behav 2019 ([PMC6422709](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC6422709/))
- PMID 32738165: John et al., J Neurochem 2021
- PMID 35391588: Zhu et al., Neurogenetics 2022
- PMID 38682877: Noojarern et al., Am J Med Genet A 2024

Secondary pages used: [PanelApp](https://panelapp.genomicsengland.co.uk/panels/179/gene/AP1S2), [PanelApp-Aus](https://panelapp-aus.org/panels/58/gene/AP1S2/), [Phenodis/Orphanet](https://iegext02.helmholtz-munich.de/phenodis/disease/show/934), [MedGen mirror](https://git.lsit.ucsb.edu/publicdata/nih-gov/raw/commit/bd92c530490f55ed2fd68cfd16ea8c327904c65c/www.ncbi.nlm.nih.gov/medgen/C0796254/index.html), [PMC3925263](https://pmc.ncbi.nlm.nih.gov/articles/PMC3925263), [PMC2868580](https://pmc.ncbi.nlm.nih.gov/articles/PMC2868580).

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 35 |
| Resolved | 29 |
| Unresolved (possible confabulation) | 1 |
| Unverifiable | 5 |
| References weighed for topical relevance | 29 |
| On topic | 13 |
| Off topic | 2 |

### Unresolved references

These identifiers did not resolve to a record and may be fabricated. A lookup that failed for transport reasons is indistinguishable from one that failed because the record does not exist, so spot-check before acting on them:

- `DOI:10.1086/510137` (1 mention) - Identifier did not resolve to a record

### References that may not be about this subject

These identifiers resolve, so they are not fabrications, but the records they resolve to share almost none of this report's vocabulary. That is a clue and not a verdict - a paper can be relevant in ways its title and abstract do not spell out - so read them before deciding:

- `PMID:20203623` (7 mentions) - AP-1/sigma1B-adaptin mediates endosomal synaptic vesicle recycling, learning and memory.
  - shared terms: gene
- `DOI:10.1242/jcs.146886` (1 mention) - σ1B-adaptin sorts sortilin in adipose tissue regulating adipogenesis
  - shared terms: none

Weighed against this report's own most characteristic terms: `ap1s2`, `hydrocephalus`, `gene`, `variant`, `basal`, `ganglia`, `splice`, `disease`, `calcification`, `patient`, `pettigrew`, `phenotype`, `found`, `affected`, `carrier`, `male`, `malformation`, `family`, `nonsense`, `x-linked`.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 59 |
| Resolved | 58 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 0 |
| Not in the configured ontologies | 1 |
| Terms whose name was checked | 45 |
| Terms named correctly | 44 |
| Terms named as a **different** term | 0 |
| Terms whose name is worth a second look | 1 |

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `CL:0000136` (1 mention) - the report calls it "adipocyte; mouse model only"; CL calls it **adipocyte**, and lists "adipose cell" among its other names

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `ORPHA:1568` (1 mention), reported as "Orphanet"

58 of 59 terms resolved to a current term; the rest could not be looked up either way.