---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2027-01-01T04:23:33.808727'
end_time: '2027-01-01T04:28:20.161461'
duration_seconds: 286.35
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Autosomal Recessive Nonsyndromic Hearing Loss 23
  mondo_id: MONDO:0012293
  category: Mendelian
  causal_genes: PCDH15
  omim_id: OMIM:609533
  synonyms: DFNB23; deafness, autosomal recessive 23; autosomal recessive nonsyndromic
    deafness 23; PCDH15 autosomal recessive nonsyndromic deafness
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
  web_search_requests: 13
  num_turns: 22
  total_cost_usd: 1.2619642300000002
  session_id: 900a0a8c-8e49-4c14-82eb-28891065dc08
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 91
  retrieval_calls: 89
  assistant_text_blocks: 11
citation_count: 11
reference_validation:
  total_references: 26
  verified: 26
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 14
  quotes_valid: 14
  relevance_assessed: 26
  on_topic: 21
  validator_version: 0.8.0
term_validation:
  total_terms: 44
  verified: 42
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 42
  labels_matching: 36
  labels_variant: 6
  not_configured: 1
  not_configured_terms:
  - ORPHA:90636
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Autosomal Recessive Nonsyndromic Hearing Loss 23
- **MONDO ID:** MONDO:0012293 (if available)
- **Causal gene(s):** PCDH15
- **OMIM:** OMIM:609533
- **Synonyms:** DFNB23; deafness, autosomal recessive 23; autosomal recessive nonsyndromic deafness 23; PCDH15 autosomal recessive nonsyndromic deafness
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Autosomal Recessive Nonsyndromic Hearing Loss 23** covering all of the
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

Still researching: PubMed pages are behind a cookie wall, so I'm getting abstracts and PMIDs from the Europe PMC API instead.

I'll run the OLS4 searches in parallel, starting with the MONDO and HP queries.

I've started two lookups in the background, one for more literature and one for ontology term IDs. While they run, I'm searching for epidemiology and clinical-trial information.

The MONDO and HP results are in. Next are the GO, CL, UBERON, NCIT, NCBITaxon and HGNC searches.

## Results for the 8 Europe PMC queries

All 8 URLs returned HTTP 200 JSON with no redirects. Quotes are kept under 125 characters because the source is non-preapproved.

**1. TMHS AND PCDH15:** hitCount 0, no records.

**2. "protocadherin 15" AND "isoforms":** hitCount 2.
- **PMID 35962067.** "Selective binding and transport of protocadherin 15 isoforms by stereocilia unconventional myosins in a heterologous expression system." First author Ballesteros A. Sci Rep, 2022.
  - "the protein that mechanically gates the MET apparatus"
  - "MYO7A selectively transports the CD3 isoform while MYO3A and MYO3B transports the CD2 isoform"
  - "none of the myosins tested transport PCDH15-CD1"
- The second record is a bioRxiv preprint of the same work (PPR461943, 2022), not a separate study.

**3. PCDH15 AND "dual AAV":** hitCount 3.
- **PMID 39441757.** "PCDH15 dual-AAV gene therapy for deafness and blindness in Usher syndrome type 1F models." First author Ivanchenko MV. J Clin Invest, 2024.
  - "is characterized by congenital lack of hearing and balance"
  - "effectively restoring hearing and balance in these mice"
  - "expressing PCDH15 protein in clinically relevant retinal models"
- **PMID 37864333.** "Dual AAV-based PCDH15 gene therapy achieves sustained rescue of visual function in a mouse model of Usher syndrome 1F." First author Riaz S. Mol Ther, 2023.
  - "robust expression of exogenous PCDH15 in the retinae"
  - "sustained recovery of electroretinogram amplitudes"
  - "cochlear implants can restore hearing perception in USH1 patients"
- The third record is a bioRxiv preprint of the PMID 39441757 work (PPR758761, 2023).

**4. pcdh15a AND zebrafish:** hitCount 1.
- **PMID 28219986.** "Functional Analysis of the Transmembrane and Cytoplasmic Domains of Pcdh15a in Zebrafish Hair Cells." First author Maeda R. J Neurosci, 2017.
  - "is required for mechanotransduction in sensory hair cells as a component of the tip link"
  - "either isoform alone was able to rescue the Pcdh15a-null phenotype"
  - "Our findings demonstrate that the TMD and cytoplasmic CR domains are required"

**5. PCDH15 AND (nonsyndromic OR non-syndromic):** hitCount 7. The raw response was truncated, so only 4 of the 7 records are verifiable from the raw text.

Records verified from the raw text:

| PMID | Year | First author | Title (short) | Journal |
|---|---|---|---|---|
| 35830793 | 2022 | Liu L | Template-independent genome editing in the Pcdh15av-3j mouse, a model of human DFNB23 nonsyndromic deafness | Cell Rep |
| 30029624 | 2018 | Schrauwen I | Novel digenic inheritance of PCDH15 and USH1G underlies profound non-syndromic hearing impairment | BMC Med Genet |
| 26279247 | 2015 | Chen DY | Mutation in PCDH15 may modify the phenotypic expression of the 7511T>C mutation in MT-TS1 in a Chinese Han family with maternally inherited nonsyndromic hearing loss | Int J Pediatr Otorhinolaryngol |
| 18719945 | 2008 | Ahmed ZM | Gene structure and mutant alleles of PCDH15: nonsyndromic deafness DFNB23 and type 1 Usher syndrome | Hum Genet |

Quotes for the four most informative records:
- **35830793:** "restore the lost mechanotransduction function in postmitotic hair cells"; "an animal model of human nonsyndromic deafness DFNB23"
- **30029624:** "We found that this family displays digenic inheritance for two trans heterozygous missense mutations"; "Both of these genes are known to cause autosomal recessive non-syndromic hearing impairment and Usher syndrome"
- **26279247:** "the PCDH15 p.Asp1010Gly variant probably modified the phenotypic expression of the 7511T>C mutation in MT-TS1"
- **18719945:** "One family was segregating nonsyndromic deafness DFNB23 due to a homozygous missense mutation"; "can cause either combined hearing and vision impairment"

The remaining three hits are unverified. A model-extracted summary of the truncated part lists PMIDs 19107147 (2009, Eur J Hum Genet, "Profound, prelingual nonsyndromic deafness maps to chromosome 10q21...") and 15028842 (2004, Pediatr Res, R245X in Ashkenazi children). It also lists a 2009 correction record. I could not confirm these from the verbatim text, so treat them as unconfirmed. The summary's quotes from those records are likewise unverified.

**6. PCDH15 AND TMC1:** hitCount 0, no records.

**7. "protocadherin 15" AND (cryo-EM OR structure), 2016–2026:** hitCount 1.
- **PMID 30070639.** "Structure of mouse protocadherin 15 of the stereocilia tip link in complex with LHFPL5." First author Ge J. eLife, 2018.
  - "PCDH15 transduces tip link tension into opening of a mechano-electrical transduction (MET) ion channel"
  - "localize mutations associated with deafness"

**8. PCDH15 AND "cochlear implant":** hitCount 0, no records.

Final URLs read: the eight URLs exactly as given in the request. Item 5 used its `pageSize=15` parameter.

I've started a third lookup to read two full-text PCDH15 variant papers. I'm waiting on all three before writing the report.

The literature batch is in, with useful hits on gene therapy, zebrafish, and genome editing. I'm still waiting on the ontology and full-text lookups.

All 40 searches returned HTTP 200 from `https://www.ebi.ac.uk/ols4/api/search?q=<QUERY>&ontology=<ONT>&exact=false&rows=3` (spaces URL-encoded). The HGNC lookup worked in OLS4, so the rest.genenames.org fallback was not needed. "Exact" below means the top hit's label equals the query text, ignoring case.

| Ont | Query | Top hit obo_id | Top hit label | Exact label? | Notes |
|---|---|---|---|---|---|
| mondo | autosomal recessive nonsyndromic hearing loss 23 | MONDO:0012293 | autosomal recessive nonsyndromic hearing loss 23 | Yes | |
| mondo | Usher syndrome type 1F | MONDO:0011186 | Usher syndrome type 1F | Yes | |
| mondo | nonsyndromic genetic hearing loss | MONDO:0019497 | nonsyndromic genetic hearing loss | Yes | |
| hp | Sensorineural hearing impairment | HP:0000407 | Sensorineural hearing impairment | Yes | |
| hp | Profound sensorineural hearing impairment | HP:0011476 | Profound sensorineural hearing impairment | Yes | |
| hp | Congenital sensorineural hearing impairment | HP:0008527 | Congenital sensorineural hearing impairment | Yes | |
| hp | Prelingual sensorineural hearing impairment | HP:0000399 | Prelingual sensorineural hearing impairment | Yes | |
| hp | Autosomal recessive inheritance | HP:0000007 | Autosomal recessive inheritance | Yes | |
| hp | Bilateral sensorineural hearing impairment | HP:0008619 | Bilateral sensorineural hearing impairment | Yes | |
| hp | Rod-cone dystrophy | HP:0000510 | Rod-cone dystrophy | Yes | |
| hp | Vestibular dysfunction | HP:0001751 | Abnormal vestibular function | No | "Vestibular dysfunction" is an exact synonym of HP:0001756 (Vestibular hyporeflexia) |
| hp | Severe sensorineural hearing impairment | HP:0008625 | Severe sensorineural hearing impairment | Yes | |
| hp | Delayed speech and language development | HP:0000750 | Delayed speech and language development | Yes | |
| go | inner ear receptor cell stereocilium organization | GO:0060122 | inner ear receptor cell stereocilium organization | Yes | |
| go | sensory perception of sound | GO:0007605 | sensory perception of sound | Yes | |
| go | detection of mechanical stimulus involved in sensory perception of sound | GO:0050910 | detection of mechanical stimulus involved in sensory perception of sound | Yes | |
| go | stereocilium tip | GO:0032426 | stereocilium tip | Yes | |
| go | homophilic cell adhesion via plasma membrane adhesion molecules | none | none (numFound 0) | No | No match returned |
| go | calcium ion binding | GO:0005509 | calcium ion binding | Yes | |
| go | equilibrioception | GO:0050957 | equilibrioception | Yes | |
| go | photoreceptor outer segment | GO:0001750 | photoreceptor outer segment | Yes | |
| go | stereocilium | GO:0032420 | stereocilium | Yes | |
| go | auditory receptor cell stereocilium organization | GO:0060088 | auditory receptor cell stereocilium organization | Yes | |
| go | cell-cell adhesion | GO:0098609 | cell-cell adhesion | Yes | |
| cl | inner hair cell | CL:0000589 | cochlear inner hair cell | No | "inner hair cell" is a broad synonym of this term |
| cl | outer hair cell | CL:0000601 | cochlear outer hair cell | No | Close but not exact |
| cl | auditory hair cell | CL:0000202 | auditory hair cell | Yes | |
| cl | vestibular hair cell | CL:0000609 | vestibular hair cell | Yes | |
| cl | photoreceptor cell | CL:0000210 | photoreceptor cell | Yes | |
| uberon | cochlea | UBERON:0001844 | cochlea | Yes | |
| uberon | inner ear | UBERON:0005973 | blood-inner ear barrier | No | No close match in top 3 |
| uberon | organ of Corti | UBERON:0002227 | spiral organ of cochlea | No | "organ of Corti" is a related synonym only |
| uberon | vestibular system | UBERON:0004681 | vestibular system | Yes | |
| uberon | retina | UBERON:0000966 | retina | Yes | |
| uberon | spiral ganglion | UBERON:0000395 | cochlear ganglion | No | "spiral ganglion" is an exact synonym |
| ncit | Cochlear Implantation | NCIT:C157820 | Cochlear Implant | No | Close but not exact |
| ncit | Hearing Aid | NCIT:C183182 | Hearing Aid | Yes | |
| ncit | Gene Therapy | NCIT:C15238 | Gene Therapy | Yes | |
| ncit | Genetic Counseling | NCIT:C15240 | Genetic Counseling | Yes | |
| hgnc | PCDH15 | hgnc:14674 | PCDH15 | Yes | Returned as lowercase "hgnc:14674" (short_form hgnc_14674) |
| ncbitaxon | Homo sapiens | NCBITaxon:9606 | Homo sapiens | Yes | |
| ncbitaxon | Mus musculus | NCBITaxon:10090 | Mus musculus | Yes | |
| ncbitaxon | Danio rerio | NCBITaxon:7955 | Danio rerio | Yes | |

The ontology IDs are back. I'm waiting on the full-text variant read, then I'll write the report.

## Article 1: PMC2716558

**(a) Citation**
- Ahmed ZM, Riazuddin S, Aye S, Ali RA, Venselaar H, Anwar S, Belyantseva PP, Qasim M, Riazuddin S, Friedman TB. "Gene structure and mutant alleles of PCDH15: nonsyndromic deafness DFNB23 and type 1 Usher syndrome." *Hum Genet*. 2008 Aug 22;124(3):215–223. PMID 18719945. DOI 10.1007/s00439-008-0543-3. (PMC issue date 2008 Oct.)

**(b) Variants** (Table 1; eight families with homozygous PCDH15 mutations; ERG, fundus, and vestibular data are from the table. Walking ages are in months.)

| Family (ethnicity) | Nucleotide / protein | Exon, domain | Phenotype | Hearing | Visual (ERG / fundus) | Walking age | Vestibular (TG/RM) |
|---|---|---|---|---|---|---|---|
| PKDF756 (Punjabi) | c.400C→G / p.R134G | 5, EC1 | **DFNB23** (per text) | severe to profound | ERG normal at 12 y and 16 y; fundus normal (+/+) | 12–13 | normal |
| PKDF875 (Punjabi) | c.533A→G / p.D178G | 6, EC2 | USH1F | profound | fundus typical RP at 24 y and 27 y (ERG not listed) | 12–15 | abnormal |
| PKDF248 (Sindhi) | c.3717+1G→T / splice (intron 27) | between EC11 and TM | USH1F | profound | fundus subnormal RP-like at 15 y and 16 y | 12–15 | abnormal |
| PKDF338 (Punjabi) | c.7C→T / p.R3X | signal peptide | USH1F | profound | fundus subnormal at 14 y and 16 y | 24–28 | abnormal |
| PKDF809 (Punjabi) | c.1940C→G / p.S647X | 16, EC6 | USH1F | profound | fundus subnormal at 17 y; typical RP at 27 y | 12–15 | abnormal |
| PKDF801 (Punjabi) | c.2052C→A / p.Y684X | 17, EC6 | USH1F | profound | fundus subnormal at 12 y; typical RP at 21 y | 12–15 | abnormal |
| PKDF891 (Punjabi) | c.2483delT / p.E829KfsX12 | 19, between EC7 and EC8 | USH1F | profound | fundus subnormal at 8 y; typical RP at 10 y and 12 y | 12–15 | abnormal |
| PKDF770 (Saraiki) | c.4257delA / p.L1419FfsX99 | 32, CD1 | USH1F | profound | typical RP at 19 y and 23 y | 12–15 | abnormal |

Only PKDF756 (p.R134G) is labelled DFNB23 in the text. The other seven families are described as USH1 (USH1F).

**(c) Families**
- Linkage to USH1F/DFNB23 markers was screened in 557 Pakistani families with autosomal recessive hearing loss.
- Sequencing was done in 13 unreported linked families, and mutations were found in 8 of them (Results).
- The abstract says 12 USH1 families and 1 DFNB23 family, with mutations in 7 of 12 USH1 families and 1 DFNB23 family. The Discussion says 18 linked families in total, with mutations in 13.
- The paper gives 2.3% of the 557 families with PCDH15 mutations, 11 different mutations, and 13 families overall. These counts are inconsistent across sections, so report them with that caveat.

**(d) Genotype–phenotype statements**
- "These data indicate that p.R134G is associated with nonsyndromic hearing loss DFNB23"
- "By comparison, all truncating mutant alleles of PCDH15 are associated with type 1 USH."
- The paper also says the three missense variants are in the extracellular domain, and that R134G and G262D are associated with DFNB23 while D178G is the only missense allele associated with USH1F.

**(e) Retinal/ERG and vestibular evaluation of DFNB23 patients**
- Methods: "Vestibular function was assessed by tandem gait, Romberg testing and electronystagmography (ENG) with caloric stimulation."
- Results: "Fundus examinations of two older individuals (12 and 16 years) show no evidence of RP, which was further confirmed by normal ERG waves amplitudes."
- Results: "these affected individuals are not old enough to make a conclusive diagnosis of nonsyndromic hearing loss DFNB23."
- Family PKDF756 had normal vestibular function (Table 1). The paper cites "family PKDF70" (probably a typo for PKDF756) and states that its oldest affected member, at 44 years, had normal ERG amplitudes (citing Ahmed et al. 2003).

Note: the model-extracted summary at the end of this fetch says the body text was missing. That is wrong, because the verbatim text I received already includes Results, Table 1, and the Discussion.

## Article 2: PMC2986256

**(a) Citation**
- Doucette L, Merner ND, Cooke S, Ives E, Galutira D, Walsh V, Walsh T, MacLaren L, Cater T, Fernandez B, Green JS, Wilcox ER, Shotland L, Li XC, Lee M, King MC, Young TL. "Profound, prelingual nonsyndromic deafness maps to chromosome 10q21 and is caused by a novel missense mutation in the Usher syndrome type IF gene PCDH15." *Eur J Hum Genet*. 2008 Dec 24;17(5):554–564 (issue date 2009 May). PMID 19107147. DOI 10.1038/ejhg.2008.231. The page notes a correction (PMC2986633).

**(b) Variants**
- **c.1583T>A, p.V528D** (genomic g.55613217T>A), missense in EC5, homozygous in the deaf members of Family A, a consanguineous Newfoundland family. Classed as nonsyndromic (DFNB23-type). Prelingual, severe to profound SNHL in 17 relatives. Vestibular and visual function were normal in the two deaf adults tested (III-8 and III-12). Absent in 152 controls.
- c.55T>G, p.S19A: homozygous in deaf relatives but also in 8% of controls and heterozygous in 37%. The authors treat it as not causal.
- c.3502-19C>A: intronic, homozygous in deaf relatives, in 6% of controls (heterozygous), and not predicted to alter splicing. Not causal.
- The paper compares V528D with the DFNB23 missense variants R134G (EC1) and G262D (EC2), and does not report any USH1F variant of its own.

**(c) Families**
- Three extended multiplex families were identified (A, B, C). PCDH15 sequencing was done in Family A (the proband, PID IV-4). The paper does not say whether Family B was tested for PCDH15 variants.
- 134 relatives consented, 37 were genotyped, and 17 had prelingual severe to profound SNHL.
- One PCDH15 mutation was found in one family.

**(d) Genotype–phenotype statements**
- "This emerging genotype–phenotype correlation in USH1F is similar to that in several other USH1 genes"
- "missense mutations in conserved motifs of PCDH15 cause nonsyndromic hearing loss."
- "DFNB23 alleles predict an isolated deafness, an important distinction from USH1F" (from the verbatim text, which is cut off before the sentence ends).

**(e) Retinal/ERG and vestibular evaluation**
- Methods: "Complete physical, visual and vestibular exams were carried out on two deaf adults homozygous for the V528D mutation in PCDH15."
- Results, PID III-12: "electroretinogram including scotopic blue and white, and photopic white and flicker stimuli were normal."
- Results, PID III-8: "Ocular examination revealed no evidence of retinitis pigmentosa."
- Results: "Bithermal caloric tests were performed bilaterally and caloric responses were normal and approximately equal bilaterally." Both sisters had normal caloric, saccade, and Dix-Hallpike findings, with no nystagmus.
- Figure 3 legend: ERGs from PID III-8 are shown, but the text reports the ERG result only for III-12.

Note: the verbatim text stops at roughly half of the page (about 40,000 of 79,000 characters). The model-extracted summary of the rest is unreliable for this purpose. It reports no variants or data, and its claim that the body text was missing is wrong for the part I received. The remaining Discussion and the references were not read verbatim.

# Autosomal recessive nonsyndromic hearing loss 23 (DFNB23), caused by *PCDH15*: research report

**Scope and interpretation.** This report covers MONDO:0012293 (autosomal recessive nonsyndromic hearing loss 23), OMIM 609533. The causal gene is ***PCDH15*** (protocadherin 15; HGNC:14674 (PCDH15); OMIM 605514), on chromosome 10q21.1. Biallelic *PCDH15* variants cause two disorders:
- **DFNB23**, which is hearing loss alone and is usually due to missense alleles;
- **Usher syndrome type 1F**, MONDO:0011186 (Usher syndrome type 1F), which is deafness plus loss of balance plus retinitis pigmentosa and is usually due to truncating alleles.

Much of the mechanism and model-organism work was done in Usher 1F or in general *Pcdh15*-null settings. This report applies it to DFNB23 and flags each place where it does so.

**How the sources were gathered.** The PubMed web pages could not be fetched because of a cookie wall. PMIDs and abstract quotes were taken from the Europe PMC API instead. Some quotes are short fragments because the fetch tool shortened long sentences. Ontology IDs were checked in EBI OLS4. Where a fact could not be retrieved, the section says so.

---

## 1. Disease information

**Overview.** DFNB23 is sensorineural hearing loss inherited in an autosomal recessive way. It is prelingual and severe to profound, with no retinal or vestibular disease. It is caused by biallelic *PCDH15* variants, mainly missense changes in the extracellular cadherin (EC) repeats.

> "Here we report that non-syndromic recessive hearing loss (DFNB23) is caused by missense mutations of PCDH15." — Ahmed et al. 2003, *Hum Mol Genet*, PMID 14570705

**Identifiers**

| Resource | Identifier | Source |
|---|---|---|
| MONDO | MONDO:0012293 (autosomal recessive nonsyndromic hearing loss 23) | OLS4 |
| OMIM (phenotype) | 609533 | [MedGen 332110](https://www.ncbi.nlm.nih.gov/medgen/332110) |
| OMIM (gene) | 605514 (*PCDH15*) | OMIM mirror |
| NCBI Gene | 65217 | [NCBI Gene](https://www.ncbi.nlm.nih.gov/gene/65217) |
| Orphanet | Grouping only: ORPHA:90636, "Autosomal recessive nonsyndromic sensorineural deafness type DFNB". A DFNB23-specific ORPHA code was not retrieved. | [PhenoDis mirror](https://iegext02.helmholtz-munich.de/phenodis/disease/show/7118) |
| ICD-10 | H90.3 (bilateral sensorineural hearing loss), the code listed on the Orphanet grouping record | same |
| ICD-11 / MeSH | Not retrieved. This is likely the generic hearing-loss descriptors only. | — |
| Parent class | MONDO:0019497 (nonsyndromic genetic hearing loss) | OLS4 |

**Synonyms.** DFNB23; deafness, autosomal recessive 23; autosomal recessive nonsyndromic deafness 23; DFNB23 nonsyndromic hearing loss and deafness ([MedGen](https://www.ncbi.nlm.nih.gov/medgen/332110)). The gene aliases USH1F and DFNB23 appear in [NCBI Gene](https://www.ncbi.nlm.nih.gov/gene/65217).

**Type of evidence.** Nearly all of it comes from linkage and sequencing studies of individual families, mostly consanguineous families from Pakistan and Newfoundland. There is no registry or EHR-scale data.

---

## 2. Etiology

**Cause.** The disease is genetic and monogenic: biallelic (homozygous or compound heterozygous) germline *PCDH15* variants.

**Genotype–phenotype rule (hypomorphic vs. null).** The 2003 paper proposed that hypomorphic missense alleles cause DFNB23 and null alleles cause USH1F (PMID 14570705). Ahmed et al. 2008 (PMID 18719945; [PMC2716558](https://pmc.ncbi.nlm.nih.gov/articles/PMC2716558/)) reported:
- "These data indicate that p.R134G is associated with nonsyndromic hearing loss DFNB23"
- "By comparison, all truncating mutant alleles of PCDH15 are associated with type 1 USH."

The rule has an exception: the missense variant p.D178G (EC2) caused USH1F.

**Genetic risk factors and modifiers**
- **Digenic inheritance.** A consanguineous Pakistani family carried *PCDH15* c.3101G>A p.(Arg1034His) in trans with *USH1G* c.1093G>A p.(Asp365Asn) and had profound nonsyndromic hearing loss. The authors wrote: "We found that this family displays digenic inheritance for two trans heterozygous missense mutations." (Schrauwen et al. 2018, PMID 30029624; [PMC6053831](https://pmc.ncbi.nlm.nih.gov/articles/PMC6053831))
- **Possible mitochondrial modifier.** In a Chinese Han family with maternally inherited hearing loss, "the PCDH15 p.Asp1010Gly variant probably modified the phenotypic expression of the 7511T>C mutation in MT-TS1" (Chen et al. 2015, PMID 26279247).

**Environmental risk, protective factors, gene–environment interaction.** None are reported. As with other hair-cell disorders, noise and ototoxic drugs could in theory add damage to residual hearing, but no study has tested this in DFNB23. No protective genetic variants are known.

---

## 3. Phenotypes

| Phenotype | HPO term | Onset | Severity / course | Frequency | Evidence |
|---|---|---|---|---|---|
| Sensorineural hearing loss | HP:0000407 (Sensorineural hearing impairment) | Congenital or prelingual | Severe to profound; described as non-progressive in families, but not formally measured over time | 100% (defining) | PMID 14570705, 18719945, 19107147 |
| Prelingual onset | HP:0000399 (Prelingual sensorineural hearing impairment); HP:0008527 (Congenital sensorineural hearing impairment) | Birth or infancy | — | Reported in all families | Doucette 2009: "an autosomal recessive form of prelingual, profound, nonsyndromic sensorineural hearing loss" (PMID 19107147) |
| Degree of loss | HP:0011476 (Profound sensorineural hearing impairment) / HP:0008625 (Severe sensorineural hearing impairment) | — | "severe to profound" in family PKDF756 (p.R134G) | ~100% | PMC2716558 Table 1 |
| Both ears affected | HP:0008619 (Bilateral sensorineural hearing impairment) | — | Symmetric | Typical | PMID 19107147 |
| Delayed speech (secondary) | HP:0000750 (Delayed speech and language development) | Early childhood | Depends on when hearing is restored | Expected in untreated profound cases; not formally quantified | Inferred |
| **Absent: balance disorder** | HP:0001751 (Abnormal vestibular function), marked as excluded | — | Normal walking age (12–13 months) and normal tandem gait and Romberg in PKDF756; normal caloric tests in the V528D family | 0% in tested DFNB23 patients | PMC2716558; [PMC2986256](https://pmc.ncbi.nlm.nih.gov/articles/PMC2986256/) |
| **Absent: retinal dystrophy** | HP:0000510 (Rod-cone dystrophy), marked as excluded | — | Normal ERG at ages 12 and 16 (PKDF756); normal ERG in the V528D adult III-12; reported normal ERG at age 44 in a 2003 family | 0% | PMC2716558; PMC2986256 |

Quotes:
- "Fundus examinations of two older individuals (12 and 16 years) show no evidence of RP, which was further confirmed by normal ERG waves amplitudes." (PMC2716558)
- The same paper adds a caution: "these affected individuals are not old enough to make a conclusive diagnosis of nonsyndromic hearing loss DFNB23."

**Quality of life.** No DFNB23-specific EQ-5D, SF-36 or other QoL data were found. The impact is that of congenital profound deafness: effects on language, schooling and work, which are largely reduced by early cochlear implantation.

---

## 4. Genetic and molecular information

**Gene.** *PCDH15*, HGNC:14674 (PCDH15), 10q21.1. It encodes a non-classical cadherin with 11 extracellular EC repeats, a transmembrane segment, and alternative cytoplasmic domains. The main isoform classes are CD1, CD2 and CD3. Myosins transport the isoforms selectively: "MYO7A selectively transports the CD3 isoform while MYO3A and MYO3B transports the CD2 isoform"; "none of the myosins tested transport PCDH15-CD1" (Ballesteros et al. 2022, PMID 35962067).

**Reported DFNB23 variants** (reference sequence NM_033056 where stated)

| Variant | Domain | Population | Classification / evidence | Source |
|---|---|---|---|---|
| c.400C>G p.R134G (p.R113G in numbering without the signal peptide) | EC1, at the CDH23-binding tip | Punjabi, Pakistan (PKDF756 and 2003 families) | Segregates in families. SIFT predicts tolerated, PolyPhen probably damaging. Functionally shown to weaken CDH23 binding. | PMID 14570705, 18719945, 17805295, 23135401 |
| c.785G>A p.G262D | EC2 | Pakistan | Reported as DFNB23; PolyPhen possibly damaging | PMID 14570705, 18719945 |
| c.1583T>A p.V528D | EC5 | Newfoundland (consanguineous Family A) | Homozygous in 17 affected relatives; absent in 152 controls; LOD 4.0 at 10q21-22 | PMID 19107147 |
| c.3101G>A p.R1034H (digenic with *USH1G* p.D365N) | Extracellular, near the membrane | Pakistan | Digenic | PMID 30029624 |

Doucette et al. concluded: "missense mutations in conserved motifs of PCDH15 cause nonsyndromic hearing loss" (PMC2986256).

**Alleles seen in USH1F, for contrast.** p.R3X, p.S647X, p.Y684X, c.2483delT, c.4257delA, c.3717+1G>T and p.D178G (PMC2716558). The Ashkenazi founder nonsense variant **p.R245X** is discussed in §9 and §10.

**ACMG/ClinGen status.**
- ClinGen rated the *PCDH15*–Usher syndrome type 1 link **Definitive**.
- The *PCDH15*–autosomal recessive nonsyndromic hearing loss link was rated **Moderate** at primary curation ([ClinGen page](https://dosage.clinicalgenome.org/clingen_gene.cgi?sym=PCDH15)).
- The Hearing Loss Expert Panel noted that missing eye examinations can confound the Usher-versus-nonsyndromic call (PMC6188673). Recuration is ongoing (PMID 39987489).
- The current ClinVar classifications of R134G, G262D and V528D were not retrieved.

**Allele frequency.** Only one figure was retrieved: R245X has a gnomAD frequency of 0.00012 and a TOPMed frequency of 0.00011 ([ClinVar 4933](https://www.ncbi.nlm.nih.gov/clinvar/variation/4933/)). gnomAD data for the DFNB23 missense alleles were not retrieved.

**Functional consequence.** The DFNB23 alleles are hypomorphic loss-of-function. No dominant-negative or gain-of-function effect has been described.

**Other categories.** All variants are germline; no somatic role is known. No epigenetic findings are reported. No recurrent chromosomal abnormalities were found; whether deletions of *PCDH15* occur (reported in Usher cohorts) was not verified here.

---

## 5. Environmental information

No environmental, lifestyle or infectious factors cause or trigger DFNB23. This is not applicable.

---

## 6. Mechanism and pathophysiology

### Causal chain

1. **Biallelic hypomorphic *PCDH15* missense variants**, usually in conserved EC repeats (EC1, EC2, EC5), lead to a PCDH15 ectodomain whose structure or binding is weakened but which is still made (PMID 14570705, 19107147).
2. The faulty PCDH15 **weakens the *trans* "handshake" bond between the PCDH15 EC1–2 tip and the CDH23 EC1–2 tip**. This was shown for R113G (= p.R134G) in vitro and by crystallography (PMID 17805295, 23135401). For EC2 and EC5 variants it is inferred from modelling (PMID 18719945).
3. **The tip link becomes unstable or mechanically altered.** The tip link is the filament joining neighbouring stereocilia, with PCDH15 forming its lower part. Kazmierczak et al. 2007 wrote: "two cadherins that are linked to inherited forms of deafness in humans interact to form tip links" (PMID 17805295).
4. **Less force reaches the mechano-electrical transduction (MET) channel complex** (LHFPL5/TMHS, TMC1/2, TMIE). Ge et al. 2018 described how "PCDH15 transduces tip link tension into opening of a mechano-electrical transduction (MET) ion channel" (PMID 30070639). The result is reduced or absent MET currents, shown in *Pcdh15* mouse and zebrafish mutants (PMID 35830793, 28219986).
5. **Cochlear hair cells cannot turn sound-induced bundle movement into receptor potentials** → no synaptic drive to spiral ganglion neurons → **profound sensorineural deafness** from birth.
6. **Downstream in null or severe models only:** the stereocilia bundle becomes disorganised and hair cells degenerate (PMID 11138007; Ames waltzer studies). Whether this happens with human hypomorphic alleles is unknown.
7. **Where the pathway branches:**
   - **Cochlea:** affected in both DFNB23 and USH1F.
   - **Vestibular hair cells:** spared in DFNB23, affected in USH1F. The inferred reason is that remaining PCDH15 function is enough for vestibular transduction.
   - **Photoreceptors:** spared in DFNB23, with rod-cone dystrophy in USH1F. The inferred reason is that the retinal role of PCDH15 at the connecting cilium or calyceal processes tolerates hypomorphic alleles. The sparing itself is shown clinically (normal ERG); the explanation for it has not been proven.

### Checklist categories
- **Protein dysfunction.** Impaired Ca²⁺-dependent heterophilic adhesion. Sotomayor et al. 2012: "Simulations predict that this tip-link bond is mechanically strong enough to resist forces in hair cells" (PMID 23135401). Ge et al. 2018 placed deafness mutations on the cryo-EM structure of the PCDH15–LHFPL5 complex (PMID 30070639).
- **Pathways.** There is no classical signalling pathway. The core process is hair-cell mechanotransduction.
- **Metabolic, immune, epigenetic, omics, single-cell and CRISPR-screen data.** None are specific to DFNB23.
- **GO terms:**
  - GO:0050910 (detection of mechanical stimulus involved in sensory perception of sound)
  - GO:0007605 (sensory perception of sound)
  - GO:0060088 (auditory receptor cell stereocilium organization)
  - GO:0060122 (inner ear receptor cell stereocilium organization)
  - GO:0098609 (cell-cell adhesion)
  - GO:0005509 (calcium ion binding)
  - GO:0050957 (equilibrioception), which applies to USH1F and is spared in DFNB23
- **CL terms:**
  - CL:0000202 (auditory hair cell)
  - CL:0000589 (cochlear inner hair cell)
  - CL:0000601 (cochlear outer hair cell)
  - CL:0000609 (vestibular hair cell), spared in DFNB23
  - CL:0000210 (photoreceptor cell), spared in DFNB23

---

## 7. Anatomical structures affected

- **Organ.** Cochlea, UBERON:0001844 (cochlea), specifically UBERON:0002227 (spiral organ of cochlea). The body system is auditory and sensory.
- **Not affected in DFNB23:** UBERON:0004681 (vestibular system) and UBERON:0000966 (retina). Both are involved in USH1F.
- **Secondary.** UBERON:0000395 (cochlear ganglion) neurons are not primarily affected, which matters for cochlear implant success.
- **Cells.** Cochlear inner and outer hair cells (CL terms in §6).
- **Subcellular:**
  - GO:0032426 (stereocilium tip), the lower end of the tip link
  - GO:0032420 (stereocilium)
  - GO:0001750 (photoreceptor outer segment), relevant to USH1F only. PCDH15 was localised "to inner ear hair cell stereocilia, and to retinal photoreceptors" (PMID 14570705).
- **Laterality.** Both ears, symmetric.

---

## 8. Temporal development

- **Onset:** congenital or prelingual (PMID 19107147).
- **Progression:** reported as stable and severe to profound from infancy. No formal natural-history study exists.
- **Duration:** lifelong.
- **Remission:** none.
- **Critical period.** The window for auditory cortex plasticity in early childhood is when cochlear implantation gives the best language outcomes. This is general hearing-loss knowledge; no DFNB23-specific data exist.
- **Time-dependent caution.** Early "nonsyndromic" deafness caused by *PCDH15* can turn out to be USH1F once retinitis pigmentosa appears, often in the first or second decade. Ahmed 2008 noted the PKDF756 patients were "not old enough to make a conclusive diagnosis."

---

## 9. Inheritance and population

- **Inheritance:** HP:0000007 (Autosomal recessive inheritance). Digenic inheritance with *USH1G* has been reported (PMID 30029624).
- **Penetrance:** complete for deafness in reported homozygotes.
- **Expressivity:** fairly uniform (severe to profound).
- **Anticipation and germline mosaicism:** none reported.
- **Prevalence:** not known. The Orphanet grouping lists "no data available."
  - Among 557 Pakistani families with autosomal recessive hearing loss, about 2.3% had *PCDH15* mutations, most of them Usher 1F. Only one new DFNB23 family was found. The family counts differ between sections of that paper (PMC2716558).
  - About 80% of nonsyndromic genetic hearing loss is autosomal recessive ([GeneReviews NBK1434](https://www.ncbi.nlm.nih.gov/books/NBK1434/)).
- **Consanguinity and founder effects:**
  - Most DFNB23 families are consanguineous: Punjabi families from Pakistan and a Newfoundland isolate (LOD 4.0; PMID 19107147).
  - The Ashkenazi founder allele R245X causes USH1F, not DFNB23. It has a carrier rate of about 1% in Israeli Ashkenazi people, and 2 of 20 young children with non-GJB2 "nonsyndromic" hearing loss were R245X homozygotes (Ben-Yosef/Brownstein et al. 2004, PMID 15028842).
- **Sex ratio:** expected to be 1:1. It has not been reported.

---

## 10. Diagnostics

- **Audiology.** Newborn hearing screening (OAE/AABR), diagnostic auditory brainstem response (ABR), and pure-tone audiometry, which shows bilateral severe-to-profound sensorineural loss.
- **Tests required to call the disease nonsyndromic** (PMC2716558, PMC2986256):
  - Electroretinography and fundoscopy. The ERG is abnormal in USH1 before symptoms appear.
  - Vestibular testing: calorics or ENG, tandem gait, Romberg, and walking age (late walking points to USH1).
- **Genetic testing.** Use a comprehensive hearing-loss gene panel or exome sequencing that includes *PCDH15*. Because *PCDH15* is large and structural variants have been reported, copy-number analysis should be included (this is a general point). WGS or long-read sequencing may help when only one variant is found. Chromosomal microarray, karyotype, FISH, mitochondrial DNA testing and repeat-expansion testing are not indicated, except mtDNA testing if there is maternal inheritance (compare PMID 26279247).
- **Differential diagnosis:**
  - USH1F (same gene; retinitis pigmentosa plus vestibular areflexia)
  - Other USH1 genes that also cause nonsyndromic deafness: *CDH23* (DFNB12), *MYO7A* (DFNB2), *USH1C* (DFNB18), *USH1G*
  - *GJB2* (DFNB1), the most common cause
  - Congenital CMV infection
- **Biomarkers, imaging and omics.** There are no specific biomarkers. Temporal-bone CT or MRI is expected to be normal, but DFNB23-specific imaging data were not retrieved.
- **Screening.** Newborn hearing screening applies. Carrier screening for R245X is available in Ashkenazi populations (PMID 15028842).

---

## 11. Outcome and prognosis

- **Survival:** normal life expectancy. There is no disease-specific mortality.
- **Morbidity:** lifelong profound deafness. Untreated, it delays language and causes educational and social disadvantage.
- **Prognostic factors:**
  - Allele type: missense points to DFNB23, truncating to USH1F.
  - Long-term monitoring of retina and balance is needed.
  - Age at implantation is the main modifiable factor.
- **Cochlear implant outcomes.** No DFNB23-specific series was found. Riaz et al. 2023 noted that "cochlear implants can restore hearing perception in USH1 patients" (PMID 37864333).

---

## 12. Treatment

**Current standard care is supportive.** No drug, pharmacogenomic or curative therapy is approved.

| Intervention | NCIT term | Notes |
|---|---|---|
| Cochlear implantation (bilateral, early) | NCIT:C157820 (Cochlear Implant) | Main treatment for profound loss; spiral ganglion neurons are expected to be preserved |
| Hearing aids | NCIT:C183182 (Hearing Aid) | Trial before implantation; little benefit in profound loss |
| Speech and language therapy, sign language, educational support | — | Rehabilitation |
| Genetic counselling | NCIT:C15240 (Genetic Counseling) | Explains recurrence risk and the Usher-versus-nonsyndromic question |

**Experimental and preclinical (model organisms only)**

- **Mini-PCDH15 AAV gene therapy** (Ivanchenko et al. 2023, PMID 37100771). Shortened PCDH15 constructs small enough for a single AAV ("Some mini-PCDH15s can fit in an AAV"). Given at postnatal day 1 in three *Pcdh15*-deficient mouse lines, they restored tip links and ABR thresholds. "Mini-PCDH15s may be a useful therapy for the deafness of USH1F."
- **Dual-AAV full-length PCDH15** (Ivanchenko et al. 2024, *J Clin Invest*, PMID 39441757). "effectively restoring hearing and balance in these mice"; "expressing PCDH15 protein in clinically relevant retinal models."
- **Dual-AAV retinal rescue** (Riaz et al. 2023, PMID 37864333). "sustained recovery of electroretinogram amplitudes."
- **Reading-frame restoration by genome editing** in *Pcdh15*^av-3j^ mice, described as "an animal model of human nonsyndromic deafness DFNB23" (Liu et al. 2022, *Cell Rep*, PMID 35830793). Editing that uses the cell's end-joining repair, with no template, restored the reading frame and partly restored MET, hearing and balance. The authors described the aim as to "restore the lost mechanotransduction function in postmitotic hair cells."
- **Clinical trials.** There are no interventional trials. NCT04765345 (RUSH1F, [ClinicalTrials.gov](https://clinicaltrials.gov/study/NCT04765345)) is an observational natural-history study of *PCDH15*-related retinal degeneration in USH1F.
- NCIT term for the experimental approaches: NCIT:C15238 (Gene Therapy).

**Approach tailored to genotype.** A confirmed DFNB23 genotype (missense alleles) supports early implantation with periodic retinal surveillance. A truncating genotype should trigger management as Usher 1F.

---

## 13. Prevention

- **Primary prevention:** genetic counselling, carrier testing of relatives, and prenatal or preimplantation genetic diagnosis once the familial variants are known. Recurrence risk for carrier couples is 25%. Counselling about consanguinity is relevant in high-risk communities.
- **Secondary prevention:** universal newborn hearing screening followed by early genetic diagnosis and early implantation.
- **Tertiary prevention:** periodic ERG and vestibular review to catch an Usher phenotype, and avoiding ototoxic and noise exposure that could harm residual hearing (general advice).
- **Vaccination and preventive medication:** not applicable.

---

## 14. Other species and natural disease

- No naturally occurring *PCDH15* disease in domestic or companion animals was found. OMIA was not queried successfully, so this is not confirmed.
- **Orthologues:**
  - Mouse *Pcdh15* (NCBITaxon:10090 (Mus musculus)): spontaneous Ames waltzer (*av*) alleles.
  - Zebrafish *pcdh15a* (NCBITaxon:7955 (Danio rerio)).
  - Orthologue Gene IDs were not retrieved.
- The function of the tip link is conserved across vertebrates: *pcdh15a* "is required for mechanotransduction in sensory hair cells as a component of the tip link" (Maeda et al. 2017, PMID 28219986).
- Zoonotic potential: not applicable.

---

## 15. Model organisms

| Model | Type | How well it matches the human disease | Source |
|---|---|---|---|
| Ames waltzer (*Pcdh15*^av^, several spontaneous and ENU alleles) | Mouse, spontaneous loss of function | Deaf and circling (vestibular), with degeneration of the inner-ear sensory epithelium. **No retinitis pigmentosa**, only a ~40% reduction in scotopic ERG in some alleles. As a result, it fits DFNB23 better than it fits the retinal part of USH1F. "the first evidence for the requirement of a protocadherin for normal function of the mammalian inner ear" | PMID 11138007; PMC2593751; PMC2855306 |
| *Pcdh15*^av-3j^ | Mouse, frameshift | Described as a DFNB23 model; used for genome editing | PMID 35830793 |
| Mouse *Pcdh15* conditional and knockout lines used for mini-PCDH15 and dual-AAV rescue | Mouse | Congenital deafness and vestibular loss; rescued by AAV delivery | PMID 37100771, 39441757 |
| *pcdh15a* mutant zebrafish | Fish | Loss of hair-cell mechanotransduction; used to map which domains are needed | PMID 28219986 |
| Human retinal organoids, nonhuman primate retina | In vitro and primate | Show that PCDH15 is expressed in the retina after vector delivery | PMID 39441757 |

- **Limitation.** Most mouse alleles are null and cause vestibular defects, whereas human DFNB23 spares balance. No knock-in mouse carrying a human DFNB23 missense allele (for example R134G) was found.
- **Resources:** MGI, IMPC and MMRRC (not queried here), and ZFIN for zebrafish.

---

## Key references (PMID)

| PMID | Study |
|---|---|
| 11398101 | Ahmed 2001 *AJHG*: *PCDH15* mutations cause USH1F |
| 11487575 | Alagramam 2001 *Hum Mol Genet*: *PCDH15* mutations cause USH1F |
| 11138007 | Alagramam 2001 *Nat Genet*: Ames waltzer mouse |
| 14570705 | Ahmed 2003 *Hum Mol Genet*: DFNB23 defined |
| 15028842 | 2004 *Pediatr Res*: R245X in Ashkenazi children |
| 17805295 | Kazmierczak 2007 *Nature*: CDH23–PCDH15 tip link |
| 18719945 | Ahmed 2008 *Hum Genet*: 557 Pakistani families |
| 19107147 | Doucette 2009 *EJHG*: V528D in Newfoundland |
| 23135401 | Sotomayor 2012 *Nature*: CDH23–PCDH15 bond structure |
| 26279247 | Chen 2015: *MT-TS1* modifier |
| 28219986 | Maeda 2017 *J Neurosci*: zebrafish *pcdh15a* |
| 30029624 | Schrauwen 2018: digenic *PCDH15*/*USH1G* |
| 30070639 | Ge 2018 *eLife*: PCDH15–LHFPL5 structure |
| 35830793 | Liu 2022 *Cell Rep*: genome editing in a DFNB23 model |
| 35962067 | Ballesteros 2022: isoform transport by myosins |
| 37100771 | Ivanchenko 2023 *Nat Commun*: mini-PCDH15 |
| 37864333 | Riaz 2023 *Mol Ther*: dual-AAV retinal rescue |
| 39441757 | Ivanchenko 2024 *J Clin Invest*: dual-AAV PCDH15 |
| 39987489 | ClinGen hearing-loss gene recuration |

**Gaps to fill from other sources:**
- A DFNB23-specific Orphanet code, ICD-11 and MeSH identifiers
- Current ClinVar and ClinGen classifications of the DFNB23 missense alleles
- gnomAD frequencies
- The full allele list in OMIM 609533
- Quality-of-life data and natural-history data on whether hearing loss progresses

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 26 |
| Resolved | 26 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 14 |
| Quoted claims found in source | 14 |
| Quoted claims **not** found in source | 0 |
| References weighed for topical relevance | 26 |
| On topic | 21 |
| Off topic | 0 |

All extracted references resolved successfully.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 44 |
| Resolved | 42 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 1 |
| Terms whose name was checked | 42 |
| Terms named correctly | 36 |
| Terms named as a **different** term | 0 |
| Terms whose name is worth a second look | 6 |

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `HP:0001751` (2 mentions) - the report calls it "Vestibular dysfunction", "Abnormal vestibular function"; HP calls it **Abnormal vestibular function**, and lists "Interictal vestibular dysfunction" among its other names
- `CL:0000589` (2 mentions) - the report calls it "inner hair cell", "cochlear inner hair cell"; CL calls it **cochlear inner hair cell**, and lists "inner hair cell" among its other names
- `CL:0000601` (2 mentions) - the report calls it "outer hair cell", "cochlear outer hair cell"; CL calls it **cochlear outer hair cell**
- `UBERON:0005973` (1 mention) - the report calls it "inner ear"; UBERON calls it **blood-inner ear barrier**
- `UBERON:0002227` (2 mentions) - the report calls it "organ of Corti", "spiral organ of cochlea"; UBERON calls it **spiral organ of cochlea**, and lists "organ of Corti" among its other names
- `NCIT:C157820` (2 mentions) - the report calls it "Cochlear Implantation", "Cochlear Implant"; NCIT calls it **Cochlear Implant**

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `HP:0001751` - called "Vestibular dysfunction", "Abnormal vestibular function"
- `CL:0000589` - called "inner hair cell", "cochlear inner hair cell"
- `CL:0000601` - called "outer hair cell", "cochlear outer hair cell"
- `UBERON:0002227` - called "organ of Corti", "spiral organ of cochlea"
- `UBERON:0000395` - called "spiral ganglion", "cochlear ganglion"
- `NCIT:C157820` - called "Cochlear Implantation", "Cochlear Implant"

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `ORPHA:90636` (1 mention)

42 of 44 terms resolved to a current term; the rest could not be looked up either way.