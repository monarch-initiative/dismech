---
provider: perplexity
model: sonar-deep-research
cached: false
start_time: '2027-01-02T10:31:45.882094'
end_time: '2027-01-02T10:39:44.206216'
duration_seconds: 478.32
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Syphilis
  mondo_id: MONDO:0005976
  category: Infectious Disease
  causal_genes: not recorded
  omim_id: not recorded
  synonyms: Treponema pallidum disease or disorder; Treponema pallidum infectious
    disease; Treponema pallidum caused disease or disorder
provider_config:
  timeout: null
  max_retries: 3
  parameters:
    allowed_domains: []
    reasoning_effort: medium
    search_domain_filter: []
    return_citations: true
    temperature: 0.0
citation_count: 20
reference_validation:
  total_references: 11
  verified: 9
  not_found: 2
  unverifiable: 0
  confabulation_rate: 0.182
  relevance_assessed: 9
  on_topic: 4
  unresolved_references:
  - PMID:37018493
  - DOI:10.1056/NEJMoa2401802
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 1
  verified: 1
  not_found: 0
  obsolete: 0
  unverifiable: 0
  confabulation_rate: 0.0
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Syphilis
- **MONDO ID:** MONDO:0005976 (if available)
- **Causal gene(s):** not recorded
- **OMIM:** not recorded
- **Synonyms:** Treponema pallidum disease or disorder; Treponema pallidum infectious disease; Treponema pallidum caused disease or disorder
- **Category:** Infectious Disease

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Syphilis** covering all of the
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

# Syphilis (MONDO:0005976): Comprehensive Disease Characteristics and Current Understanding

Syphilis is a chronic, multisystem infectious disease caused not by a human gene defect but by the spirochetal bacterium *Treponema pallidum* subspecies *pallidum*, an obligate human pathogen characterized by early dissemination and remarkable immune evasion.[2][6][10][13] It is therefore critical to emphasize at the outset that there is no single causal human gene; instead, the etiologic agent is the bacterium *T. pallidum*, whose own genome encodes outer membrane proteins, repeat proteins such as TprK, and other virulence determinants that underpin the disease.[1][13][16] Syphilis is transmitted primarily through sexual contact and vertically from mother to fetus, leading to venereal syphilis in adults and congenital syphilis in infants, and it presents in a sequence of clinical stages separated by often-prolonged periods of latency.[2][6][7][10] Despite being curable with appropriate antibiotic therapy, most commonly parenteral benzathine penicillin G, syphilis remains a major global public health problem, with an estimated 8 million new adult infections in 2022 and 49.7 million prevalent cases worldwide in 2019, and with an unprecedented modern resurgence among key populations such as men who have sex with men (MSM) and pregnant individuals.[4][9][10] The capacity of *T. pallidum* to persist for decades, to reinfect previously treated hosts, and to invade virtually every organ system has driven a renewed research focus on its immune evasion, pathophysiology, diagnostics, treatment optimization, and vaccine development, all of which are reviewed in detail in this report.[1][2][13][19]  

## 1. Disease Information

Syphilis is classically defined as a sexually and vertically transmitted systemic infection caused by *T. pallidum* subsp. *pallidum*, characterized by three symptomatic stages—primary, secondary, and tertiary—interrupted by periods of asymptomatic latent infection.[2][6][10][15] The International Classification of Diseases, 10th Revision (ICD-10) groups syphilis under “Infections with a predominantly sexual mode of transmission” (A50–A64), with specific codes for congenital syphilis (A50), early syphilis (A51), and “other and unspecified syphilis” (A53).[17] Within this structure, A50 covers early and late congenital forms, A51 covers primary, secondary, and early latent acquired syphilis, and A53 includes latent syphilis of unspecified timing and unspecified syphilis, reflecting the disease’s diverse clinical phenotypes and diagnostic uncertainties.[17] In MeSH, syphilis is defined as “a contagious venereal disease caused by the spirochete *Treponema pallidum*” with tree positions under bacterial infections, treponemal infections, and sexually transmitted diseases, and with synonyms such as “Great Pox” reflecting its historical nomenclature.[15] In the MONDO ontology, syphilis is represented as MONDO:0005976, categorized as an infectious disease rather than a Mendelian genetic disorder, and thus has no associated OMIM entry for a causal human gene.

Because *T. pallidum* cannot be cultured in routine clinical laboratories and because experimental human infections are obviously not feasible, much of our knowledge derives from aggregated disease-level resources, including national surveillance systems, guideline-based reviews, and experimental animal models, rather than from large-scale individual-patient genomic studies.[2][3][6][9][13] The New England Journal of Medicine state-of-the-art review “The Modern Epidemic of Syphilis” synthesizes contemporary clinical, diagnostic, and treatment insights, highlighting the unpredictable course of both untreated and treated infection.[2] Similarly, the Centers for Disease Control and Prevention (CDC) 2021 Sexually Transmitted Infections Treatment Guidelines provide authoritative, evidence-based diagnostic algorithms and stage-specific treatment regimens that are widely used to guide care in clinical practice.[3] Global estimates of prevalence and disability-adjusted life-years (DALYs) come from the Global Burden of Disease (GBD) 2019 study, which integrates data across countries, age groups, and time to provide standardized measures of burden.[9] Thus, the information summarized here is overwhelmingly drawn from aggregated epidemiologic, clinical, and experimental sources, rather than from individual electronic health records (EHRs), although EHR-based cohort analyses are increasingly contributing to understanding of disease patterns in specific populations.

Syphilis has multiple closely related diagnostic and nosologic entities that are distinguished within controlled vocabularies. In the MeSH hierarchy, separate concepts include neurosyphilis, cardiovascular syphilis, congenital syphilis, cutaneous syphilis, and latent syphilis, each reflecting a different clinical focus.[15] ICD-10 likewise assigns separate codes for early congenital syphilis, late congenital neurosyphilis, latent congenital disease, and ocular manifestations, highlighting syphilis’s potential to present across the lifespan and in almost every organ system.[17] From an ontology perspective, syphilis is also classified as a treponemal infection closely related to yaws and endemic syphilis, which are caused by closely related *Treponema* subspecies and share many pathogenic mechanisms but differ in transmission and clinical context.[13][15] These distinctions are important for differential diagnosis, surveillance, and public health coding, but at the mechanistic and microbiologic level, the paradigms reviewed here largely apply to *T. pallidum* subsp. *pallidum*–mediated venereal and congenital syphilis.

The disease’s historical synonym “Great Pox” underscores its long-recognized severity, particularly in the pre-antibiotic era when tertiary cardiovascular and neurologic complications were common and often fatal.[14][15] Contemporary literature increasingly emphasizes the stealthy, multisystem nature of the infection, with Radolf and colleagues describing *T. pallidum* as “the stealth pathogen” due to its paucity of surface-exposed antigens and its ability to disseminate widely while evading early immune detection.[13] Modern reviews also stress that clinical manifestations are highly variable and that many infections remain asymptomatic or unrecognized, both in adults and in congenital cases.[2][7][10] The World Health Organization (WHO) fact sheet notes that “most infections are asymptomatic or unrecognized,” a key reality that drives the reliance on serologic screening rather than symptom-based detection in both general and high-risk populations.[10]

## 2. Etiology

### 2.1 Causal factors: Treponema pallidum and routes of transmission

The primary causal factor in syphilis is infection with *Treponema pallidum* subsp. *pallidum*, a thin, highly motile, Gram-negative-like spirochete that lacks many classical outer membrane components and biosynthetic pathways, making it an obligate human pathogen reliant on the host for nutrients.[6][10][13] Radolf et al. describe its morphology and envelope architecture, emphasizing the “paucity of surface-exposed pathogen-associated molecular patterns (PAMPs)” and the predominance of lipoproteins in the periplasmic space, which together help to explain its stealthy behavior in vivo.[13] Transmission occurs primarily via direct contact with infectious lesions—typically genital, anal, or oral chancres or mucocutaneous lesions of secondary syphilis—during sexual activity; spirochetes penetrate intact mucous membranes or microscopic abrasions in the skin.[2][6][13] Vertical transmission occurs transplacentally from an infected pregnant individual to the fetus at virtually any stage of pregnancy, particularly in the setting of untreated or inadequately treated maternal infection, leading to congenital syphilis and severe adverse pregnancy outcomes.[7][10] Less commonly, infection can occur via contaminated blood products or needlestick injury, but routine blood screening has made such cases rare in high-resource settings.[2][6]

The infectious dose and the precise determinants of transmission efficiency are not fully defined in humans, but experimental models show that remarkably few organisms are required to establish infection, and that *T. pallidum* disseminates systemically within hours to days of inoculation.[13][20] Lu and colleagues demonstrated in C57BL/6 mice that after intradermal and mucosal inoculation with *T. pallidum*, bacterial DNA could be detected in blood within 24 hours and in multiple organs including heart, liver, spleen, kidneys, testis, and brain, underscoring the pathogen’s rapid and widespread dissemination.[20] Because *T. pallidum* cannot be cultured in artificial media, its persistence depends on its ability to occupy specific tissue niches and evade immune clearance over long periods, leading to chronic infection and potential late manifestations decades after the initial exposure.[1][13][20] Xiao and colleagues emphasize that “*T. pallidum* can persist for decades in hosts with an intact adaptive immune response, and it can infect the same person again after cure,” highlighting that resolution of infection does not confer sterilizing immunity.[1]

### 2.2 Risk factors: behavioral, demographic, and clinical determinants

Risk factors for acquiring syphilis are dominated by sexual behaviors and network characteristics rather than by host genetics, although coexisting conditions such as HIV infection modify both risk and disease course.[2][4][9][10] A large global systematic review and meta-analysis of syphilis in men who have sex with men (MSM), including 409 records from 62 countries, found a pooled prevalence of 10.4% with substantial regional variation, and a pooled incidence of 76.4 per 1000 person-years, indicating a very high ongoing transmission intensity in this population.[4] The authors reported that “older age, lower education, nitrite or recreational drug use, group sex, and multiple sexual partners were identified as risk factors for syphilis infection,” and that prevalence was substantially higher in HIV-positive MSM than in HIV-negative MSM.[4] These findings underscore how individual behavioral factors intersect with community-level prevalence and sexual network structure to drive risk.

Among the general adult population, the WHO estimates that in 2022, about 8 million adults aged 15–49 years acquired syphilis, with key populations such as gay men and other MSM disproportionately affected.[10] Additional risk factors include inconsistent condom use, transactional sex, co-infection with other sexually transmitted infections (STIs), and limited access to testing and treatment services, particularly in low-resource settings or marginalized communities.[2][9][10][11] For congenital syphilis, the principal risk factor is untreated or inadequately treated maternal infection during pregnancy, particularly when infection occurs late in pregnancy or treatment is administered too close to delivery to prevent fetal infection.[7][10] Flores et al. describe “an unprecedented surge in cases of congenital syphilis, with over a 10-fold increase over the last 10 years,” and attribute this rise to a combination of rising adult syphilis incidence, gaps in prenatal screening and treatment, and social determinants such as poverty and substance use.[7]

Clinical factors such as HIV co-infection play a dual role, potentially increasing susceptibility to infection and altering disease manifestations and response to therapy.[2][4][8] Ghanem et al. note that neurosyphilis can occur at any time after infection in persons with or without HIV, but HIV infection may be associated with earlier or more frequent neurologic involvement, although data are mixed and confounded by differential screening.[2][8] The MSM meta-analysis similarly found that syphilis prevalence was significantly higher among HIV-positive MSM, which likely reflects both behavioral risk clustering and immunologic susceptibility.[4] However, no single host genetic variant or monogenic immunodeficiency has been definitively linked to increased risk of syphilis, in contrast to some other infections where specific polymorphisms in immune genes play a major role.

### 2.3 Protective factors: behavioral and biomedical

Protective factors against syphilis are likewise predominantly behavioral and biomedical rather than genetic. Consistent and correct condom use reduces but does not eliminate transmission, as lesions may occur on areas not covered by condoms; this partially protective effect is reflected in population-level declines in syphilis incidence in settings where condom promotion has been sustained.[2][10][11] Regular serologic screening of high-risk populations—such as MSM, persons with multiple partners, sex workers, and pregnant individuals—facilitates early detection and treatment before onward transmission or progression to late stages.[3][10][11] Public health interventions including partner notification, community education, and integration of syphilis testing into HIV preexposure prophylaxis (PrEP) programs are key secondary prevention measures.[3][11]

A major recent development in primary biomedical prevention has been the demonstration that short-course doxycycline post-exposure prophylaxis (doxy-PEP) can substantially reduce the incidence of syphilis and other bacterial STIs among high-risk MSM and transgender women. In an open-label randomized trial reported in 2023, Luetkemeyer et al. assigned MSM and transgender women with recent STIs to take 200 mg doxycycline within 72 hours after condomless sex or to receive standard care, and found that “the combined incidence of gonorrhea, chlamydia, and syphilis was lower by two thirds with doxycycline postexposure prophylaxis than with standard care.”[18] In the PrEP cohort, the relative risk for syphilis was 0.13 (95% CI, 0.03–0.59), and in persons living with HIV, 0.23 (95% CI, 0.04–1.29), suggesting substantial, though not absolute, protection against syphilis acquisition.[18] While questions remain regarding antimicrobial resistance and optimal targeting, doxy-PEP represents a promising individual-level protective factor in selected populations.

At present, there is no licensed vaccine for syphilis, and thus no immunization-based protective factor in routine use. However, recent advances in syphilis vaccine development have identified several outer membrane proteins (OMPs), such as Tp0751 and members of the Tpr family, as promising antigens, raising the prospect of a future vaccine that could provide primary prevention.[19] Liu and colleagues emphasize that “substantial progress has been made towards development of a syphilis vaccine,” including the engineering of chimeric antigens incorporating epitopes from multiple OMPs, but human data are not yet available.[19] Until such a vaccine exists, protective factors will remain dominated by behavioral modification, consistent screening and treatment, and targeted use of biomedical prophylaxis such as doxy-PEP in high-risk groups.

### 2.4 Gene–environment interactions

Compared with many chronic non-communicable diseases, gene–environment interactions in syphilis are poorly characterized, reflecting the fact that its etiology is overwhelmingly infectious and behaviorally mediated. Unlike diseases such as hemochromatosis or BRCA-related cancers, there are no recognized Mendelian syndromes in which specific host genotypes confer dramatically increased or decreased susceptibility to *T. pallidum* infection. Innate immune pathways involving Toll-like receptors (TLRs) and other pattern-recognition receptors undoubtedly contribute to host response, as *T. pallidum* lipoproteins can activate macrophages and dendritic cells via TLR2-dependent signaling, but no common human polymorphisms in these pathways have yet been clearly linked to differential syphilis risk in population studies.[13] Xiao et al. explicitly note that “complement evasion and active suppression of adaptive priming, often treated as established, have no direct evidence in *T. pallidum*; the available data come from related spirochetes or from genetic association, and they neither support nor exclude a role,” underscoring the uncertainty around host genetic modifiers.[1]

Where gene–environment interplay is likely most relevant is in the interaction between HIV infection and syphilis. HIV infection alters CD4 T-cell–mediated immunity and modulates B-cell responses, both of which are important for the clearance of *T. pallidum* during infection, and high-risk sexual behaviors frequently cluster in individuals with or at risk for HIV.[2][4][8] Nonetheless, even here most evidence is epidemiologic rather than molecular, and it remains challenging to disentangle behavioral from immunologic contributions to increased risk and altered manifestations. Overall, while host genetic background and immune status undoubtedly shape individual experiences of syphilis, no specific host genetic variants have yet reached the level of robust, reproducible association required to designate them as genetic risk or protective factors in a mechanistic sense.

## 3. Phenotypes

### 3.1 Overview of clinical staging and phenotypic spectrum

Syphilis has a rich and complex clinical phenotypic spectrum that is traditionally organized into sequential stages—primary, secondary, latent (early and late), and tertiary—with neurosyphilis and ocular syphilis recognized as manifestations that can occur at almost any stage.[2][6][8] The MSD Manual summarizes that “syphilis is characterized by 3 sequential symptomatic stages separated by periods of asymptomatic latent infection,” and notes that infected persons are contagious during the first two stages but not in tertiary disease.[6] Primary syphilis typically presents with a painless genital or extragenital ulcer (chancre) and regional lymphadenopathy; secondary syphilis follows weeks to months later with systemic manifestations including rash, mucous membrane lesions, fever, and generalized lymphadenopathy; latent syphilis is defined by positive serology without clinical signs; and tertiary syphilis, which develops in about one-third of untreated individuals years to decades after infection, manifests as gummatous lesions, cardiovascular disease, or neurosyphilis.[2][6][14]

Neurosyphilis is somewhat distinct in that it is defined by involvement of the central nervous system (CNS) and can occur at any time after acquisition of infection, from early asymptomatic CSF abnormalities to late parenchymal syndromes such as general paresis or tabes dorsalis.[8] Ha and colleagues emphasize that “the term neurosyphilis refers to an infection involving the central nervous system. Unlike primary, secondary, and tertiary syphilis, neurosyphilis can occur at any time after infection,” and classify five types: asymptomatic, meningeal, meningovascular, general paresis, and tabes dorsalis.[8] Congenital syphilis, similarly, is phenotypically complex, ranging from asymptomatic newborns with only serologic evidence of infection to neonates with hydrops fetalis, hepatosplenomegaly, skeletal abnormalities, or neurosyphilis, and to older children with late stigmata including Hutchinson teeth, interstitial keratitis, and sensorineural hearing loss.[7][17]

A useful way to appreciate the phenotypic diversity is to consider the main acquired stages in parallel with congenital disease. The table below summarizes key clinical features of acquired syphilis stages, drawing on clinical reviews and guidelines.[2][3][6][14]

| Stage | Typical timing after infection | Key manifestations | Contagiousness |
|-------|-------------------------------|--------------------|----------------|
| Primary syphilis | ~10–90 days (average ~3 weeks) | Single, painless chancre at inoculation site; clean base; firm, indurated edges; regional lymphadenopathy | Highly contagious (lesion teems with spirochetes) |
| Secondary syphilis | Weeks to months after primary chancre | Diffuse rash (often involving palms and soles), mucous patches, condylomata lata, fever, malaise, sore throat, lymphadenopathy, patchy alopecia | Highly contagious (skin/mucosal lesions) |
| Latent syphilis (early and late) | Early <1 year; late ≥1 year | Asymptomatic; seroreactive | Generally not contagious (occasional mucocutaneous recurrences in early latent) |
| Tertiary syphilis | Years to decades | Gummatous lesions, cardiovascular syphilis (aortitis, aneurysm), neurosyphilis (general paresis, tabes dorsalis) | Not contagious |

[2][3][6][14]  

This staging system remains central both for clinical diagnosis and for guiding therapy, but it does not entirely capture the dynamic and overlapping nature of pathophysiology, especially for neurosyphilis, ocular syphilis, and congenital disease.[2][3][7][8]

### 3.2 Primary syphilis

Primary syphilis typically presents with a chancre at the site of inoculation, most often genital but sometimes anal, oral, or extragenital, appearing after an incubation period of about 10–90 days, with an average of around 3 weeks.[2][6] The chancre is classically described as a solitary, painless ulcer with a clean base and firm, indurated borders, although multiple lesions or atypical appearances are increasingly recognized, particularly in persons with HIV co-infection or in MSM with anorectal exposure.[2][6] Regional, usually unilateral, non-tender lymphadenopathy is common, reflecting local extension of infection and immune response.[2][6] Without treatment, the chancre heals spontaneously over several weeks, often leading patients to believe that the problem has resolved; however, systemic dissemination has already occurred by this time, and secondary syphilis may follow within weeks to months.[2][6][13]

From a symptomatic standpoint, primary lesions are often minimally bothersome—painless and without systemic signs—so many patients do not seek care, especially when lesions are in less visible or accessible locations such as the rectum or oral cavity.[2][6] The overall severity is usually mild to moderate in terms of immediate discomfort but is highly significant in terms of infectiousness and public health impact because the chancre is teeming with spirochetes and is the main vehicle for transmission.[2][6][10] Quality of life impact at this stage is generally limited to local discomfort or cosmetic concerns, but the subtlety and self-limited nature of lesions contribute to under-diagnosis, allowing progression to later stages with greater morbidity.

### 3.3 Secondary syphilis

Secondary syphilis develops weeks to months after initial infection, often following but sometimes overlapping with healing of the primary chancre, and represents the systemic dissemination of *T. pallidum* with widespread immune response.[2][6][13] The hallmark is a diffuse mucocutaneous eruption that can take many forms, but often includes a symmetrical, non-pruritic maculopapular rash involving the trunk and extremities and frequently the palms and soles, a distribution that should always prompt consideration of syphilis.[2][6] Other common manifestations include mucous patches in the oral cavity, throat, or genital region; condylomata lata (broad, moist, highly infectious wart-like lesions in intertriginous areas); generalized lymphadenopathy; low-grade fever; malaise; sore throat; weight loss; and patchy “moth-eaten” alopecia.[2][6] Virtually any organ system can be involved, and secondary syphilis may present with hepatitis, nephrotic syndrome, ocular disease, meningitis, or other systemic features, making it a notorious “great imitator.”[2][6][8]

Secondary syphilis is highly contagious because skin and mucous membrane lesions contain abundant spirochetes, and patients at this stage may unknowingly transmit infection to multiple partners.[2][6][10] Symptom severity is variable; some individuals experience only mild rash or systemic symptoms, whereas others have marked malaise, extensive mucosal involvement, or organ-specific disease such as hepatitis or meningitis.[2][6][8] Secondary manifestations may wax and wane over weeks to months before resolving spontaneously, after which the infection enters the latent stage.[2][6] Quality of life impact can be substantial during symptomatic episodes, particularly when mucous patches cause odynophagia or when visible rash and alopecia cause psychosocial distress, but again, the greatest public health concern lies in transmission risk and in the missed opportunity for curative treatment.

### 3.4 Latent syphilis

Latent syphilis is defined by seroreactivity without clinical signs or symptoms, and is divided operationally into early latent (<1 year since infection) and late latent (≥1 year or unknown duration).[3][6][17] During latent infection, no overt clinical manifestations are present, although subclinical organ involvement, including asymptomatic neurosyphilis, may occur.[6][8] Early latent syphilis is still considered potentially contagious, given the possibility of intermittent mucocutaneous recurrences, whereas late latent syphilis is generally regarded as non-infectious, except for vertical transmission from mother to fetus, which can occur at any time in untreated pregnant individuals.[3][6][10] Latent syphilis can persist for years to decades, and in many individuals remains the only manifestation if they never progress to tertiary disease.[2][6][9]

From a symptom perspective, latent syphilis is by definition asymptomatic, so severity is “silent,” and quality-of-life impacts are indirect, related to anxiety about infection status, stigma, and the burden of follow-up and treatment.[2][3] Nonetheless, at the population level, latent infection represents a large reservoir of potential late complications and, in pregnant individuals, a source of congenital infections with severe consequences.[7][9][10] The GBD study estimated 49.71 million prevalent syphilis cases worldwide in 2019 and reported that “the ASR of prevalence was stable from 1990 to 2019,” indicating that despite reductions in DALYs, a large pool of individuals remains infected, many likely in latent stages.[9] Effective identification and treatment of latent infection, especially in pregnancy and high-risk groups, is therefore a major public health priority.

### 3.5 Tertiary syphilis: gummatous, cardiovascular, and neurologic phenotypes

Tertiary syphilis develops in approximately one-third of untreated individuals, typically years to decades after initial infection, and encompasses three major clinical entities: benign gummatous syphilis, cardiovascular syphilis, and late symptomatic neurosyphilis.[2][6][14] Gummatous syphilis is characterized by granulomatous-like lesions called gummata, which can involve skin, subcutaneous tissue, bones, or internal organs; cutaneous gummata appear as rubbery nodules or plaques that may ulcerate, whereas visceral gummata can cause organ dysfunction depending on their location.[6][14] Histologically, gummata exhibit a central region of coagulative necrosis surrounded by macrophages and multinucleated giant cells, with eventual fibrosis and scarring; in contrast to tuberculous caseous necrosis, some normal tissue architecture is retained.[14] Clinically, healed gummata often leave depressed, irregular scars or firm fibrous nodules, which may be disfiguring or functionally limiting depending on location.[14]

Cardiovascular syphilis typically presents as syphilitic aortitis, most often involving the ascending aorta, leading to dilation, aneurysm formation, aortic regurgitation, and in some cases coronary ostial stenosis with ischemic heart disease.[2][6] These lesions are thought to result from chronic endarteritis of the vasa vasorum, leading to ischemic injury of the aortic media and progressive structural weakening.[6][8] Symptoms may include exertional dyspnea, angina, heart failure, or catastrophic rupture, and diagnosis often relies on imaging and a high index of suspicion in individuals with a history of untreated syphilis.[6] Although rare in the antibiotic era in high-income countries, cardiovascular syphilis remains a serious and potentially fatal late complication where access to treatment is limited.

Neurosyphilis phenotypes are discussed in more detail below, but in the context of tertiary disease, two classic entities are general paresis of the insane (a progressive dementing illness with psychiatric and cognitive decline) and tabes dorsalis (a sensory ataxic myelopathy due to dorsal column degeneration).[6][8] Both syndromes typically manifest decades after infection and represent the culmination of chronic meningeal and parenchymal inflammation and neurodegeneration.[8] Late neurosyphilis is associated with substantial disability, including gait disturbance, incontinence, severe neuropsychiatric impairment, and risk of falls and fractures, with profound impacts on quality of life and functional independence.

### 3.6 Neurosyphilis

Neurosyphilis refers to CNS infection by *T. pallidum* and may occur at any time after the initial infection, from early asymptomatic forms detectable only on CSF examination to late manifest disease years or decades later.[8] Ha et al. summarize that “five types of neurosyphilis exist, which range from the early forms—consisting of asymptomatic, meningeal, and meningovascular—to the late or tertiary forms—general syphilitic paresis and tabes dorsalis.”[8] Asymptomatic neurosyphilis is defined by CSF abnormalities such as pleocytosis, elevated protein, or reactive CSF VDRL in the absence of neurologic symptoms; it may progress to symptomatic forms if untreated.[8] Meningeal neurosyphilis typically presents within the first few years after infection with headache, nausea, vomiting, cranial nerve palsies, or meningitic signs, whereas meningovascular neurosyphilis manifests with focal neurologic deficits or stroke due to syphilitic endarteritis and occlusion of medium and large intracranial arteries.[8]

General paresis, a late parenchymal form, presents insidiously with personality changes, irritability, memory loss, depression, psychosis, and progressive dementia, often accompanied by seizures and motor deficits.[8] Pathologically, it is characterized by chronic meningoencephalitis with widespread cortical atrophy, particularly in frontal and temporal lobes, and perivascular plasma cell and lymphocyte infiltrates.[8] Tabes dorsalis, in contrast, arises from degeneration of the dorsal roots and posterior columns of the spinal cord, leading to lightning-like lancinating pains, sensory ataxia, positive Romberg sign, loss of deep tendon reflexes, and neurogenic bladder; in advanced cases, Charcot joints and trophic ulcers may develop.[8] Both general paresis and tabes dorsalis impose severe morbidity and often irreversible disability if not treated early in their course.

The frequency of neurosyphilis among all persons with syphilis is difficult to estimate but is likely under-recognized. CNS invasion occurs early and may be nearly universal, but immune clearance frequently prevents persistent infection or overt symptoms.[8] Ha et al. note that “CNS infection with *T. pallidum* occurs in the majority, if not all, of the patients with syphilis; however, spontaneous resolution often occurs without an inflammatory response or clinical symptoms. Alternatively, transient or persistent meningitis can occur; in the latter case, they are deemed to have developed neurosyphilis.”[8] Among symptomatic neonates with congenital syphilis, neurosyphilis is estimated to affect 5–60%, with about 40% of affected infants having asymptomatic CNS infection, further emphasizing the importance of CSF evaluation in this group.[7]

### 3.7 Ocular, otic, and other organ-specific phenotypes

Ocular syphilis can involve nearly any structure of the eye and may occur in early or late infection, sometimes as the first or only presentation of disease.[2][3][8] Manifestations include uveitis (anterior, intermediate, posterior, or panuveitis), retinitis, optic neuritis, retinal vasculitis, and neuro-ophthalmic syndromes such as Argyll Robertson pupil (a small, irregular pupil that accommodates but does not react to light), the latter classically associated with neurosyphilis.[6][8] Ocular syphilis can lead to visual impairment or blindness if not recognized and treated promptly; it may coexist with neurosyphilis, and CSF evaluation is usually recommended.[3][8] Otosyphilis presents with sensorineural hearing loss, tinnitus, or vestibular dysfunction and similarly may be associated with neurosyphilis; early treatment can reverse or stabilize symptoms, but late presentation may leave permanent deficits.[3][6][8]

Syphilis can also involve other organs in less common but clinically important ways. Hepatic involvement (syphilitic hepatitis) may present with elevated alkaline phosphatase and mild transaminitis, sometimes with jaundice, and typically occurs in secondary syphilis.[2][6] Renal involvement, often in the form of membranous or membranoproliferative glomerulonephritis with nephrotic syndrome, is also described and may respond to penicillin therapy.[2][6] Pulmonary involvement, gastrointestinal gummas, and bone lesions can occur in late syphilis and may mimic malignancy or other granulomatous diseases.[2][6][14] These organ-specific phenotypes, though less frequent, contribute to the disease’s reputation as a “great imitator” and necessitate consideration of syphilis in diverse clinical presentations.

### 3.8 Congenital syphilis phenotypes

Congenital syphilis (CS) arises from transplacental transmission of *T. pallidum* from an infected pregnant individual to the fetus and can have devastating consequences for pregnancy and child health. Flores et al. emphasize that CS can “lead to severe intrapartum complications, including hydrops fetalis, intrauterine growth restriction, and stillbirth, as well as long-term multisystem morbidity in affected children,” and that most infants are asymptomatic at birth but may later manifest delayed morbid effects.[7] Early congenital syphilis (manifest before age 2) includes symptomatic and latent categories in ICD-10: A50.0 (early symptomatic), A50.1 (early latent), and A50.2 (unspecified), covering cutaneous, mucocutaneous, visceral, and asymptomatic forms.[17] Clinical manifestations in symptomatic early CS can include hepatosplenomegaly, jaundice, anemia, thrombocytopenia, rhinitis (“snuffles”), rash, lymphadenopathy, skeletal abnormalities (e.g., periostitis, osteochondritis), and failure to thrive.[7][17] In severe cases, hydrops fetalis, prematurity, low birth weight, and neonatal death can occur.[7][10]

Late congenital syphilis (manifest after age 2) encompasses ocular (A50.3), neurosyphilis (A50.4), and other forms, and is characterized by stigmata such as interstitial keratitis, Hutchinson teeth (notched, peg-shaped incisors), mulberry molars, saddle nose deformity, frontal bossing, saber shins, Clutton joints (painless knee effusions), and sensorineural hearing loss.[7][17] Neurologic involvement can manifest as seizures, developmental delay, intellectual disability, or psychiatric symptoms, and may reflect both direct infection and the sequelae of earlier inflammatory damage.[7] Flores et al. note that neurosyphilis is estimated to affect 5–60% of symptomatic neonates, with 40% presenting with asymptomatic CNS infection, and that “without timely intervention, these processes can lead to spontaneous abortion, stillbirth, preterm birth, and severe neonatal complications.”[7]

Quality-of-life impact for children with congenital syphilis is profound and can include chronic disability, learning difficulties, vision or hearing impairment, and psychosocial burden associated with visible stigmata and neurodevelopmental limitations. While early and adequate treatment of maternal and neonatal infection can prevent most severe outcomes, Flores et al. highlight that “there is limited contemporary data on long-term neurodevelopmental outcomes in treated infants” and that it remains unclear whether mild residual effects persist in some children despite timely therapy.[7] This underscores an urgent need for longitudinal studies of treated congenital syphilis cohorts.

## 4. Genetic and Molecular Information

### 4.1 Absence of a causal human gene and limited host genetic data

Unlike classic Mendelian disorders, syphilis does not have a causal human gene or set of pathogenic variants responsible for disease onset; rather, it is an infectious disease caused by the bacterium *T. pallidum*.[2][6][10][13] Consequently, there is no OMIM entry linking syphilis to specific human gene mutations, and genetic testing of the host genome is not part of diagnostic or management pathways for this condition.[3][5] While host genetic factors such as polymorphisms in immune response genes may modulate susceptibility or disease course, no robust, reproducible associations have yet been established in large-scale genome-wide association studies (GWAS) or candidate gene analyses specific to syphilis. Most clinical and mechanistic literature focuses instead on microbial genetics and immune interactions.

Epigenetic modifications of host or pathogen genomes in syphilis have not been systematically characterized in humans. Unlike certain viral infections where integration or host epigenetic reprogramming is central to pathogenesis, *T. pallidum* is an extracellular or pericellular pathogen that does not integrate into the host genome, and there is no evidence for consistent, disease-defining epigenetic lesions in host cells associated with syphilis. Consequently, major epigenomic resources such as ENCODE or Roadmap Epigenomics do not list syphilis as a canonical epigenetic disease, and clinical epigenetic testing has no role in its diagnosis or management.

### 4.2 Microbial genetics: Treponema pallidum genome and antigenic variation

In contrast, the *T. pallidum* genome and its encoded proteins play a central role in syphilis pathogenesis. The bacterium has a small, approximately 1.14 Mb linear chromosome with limited metabolic capabilities, lacking many biosynthetic pathways and relying heavily on host-derived nutrients.[13] Radolf et al. describe the organism’s “genomic reduction” and adaptations that “enable it to acquire all of its required nutrients from its obligate human host and optimize their usage within various niches, while coping with exogenous and endogenous stress.”[13] Outer membrane proteins (OMPs), particularly rare β-barrel-forming proteins, and periplasmic lipoproteins are critical components of its interaction with the host immune system.[1][13][19]

A key microbial gene in syphilis pathogenesis is *tprK*, which encodes the TprK protein, a putative outer membrane protein with seven variable regions (V1–V7) that undergo antigenic variation via nonreciprocal segmental gene conversion from a repertoire of silent donor cassettes.[1][13][16] Giacani et al. demonstrated in a rabbit model that TprK variable region diversity accumulates more rapidly in immunocompetent than in immunosuppressed animals and that pre-immunization with V6 peptides accelerates the selection of V6 variants, indicating immune pressure-driven antigenic variation.[16] They concluded that “these studies demonstrate that the host immune response selects against specific TprK epitopes expressed on *T. pallidum*, resulting in immune selection of new TprK variants during infection, confirming a role for antigenic variation in syphilis.”[16] Xiao et al. further note that among proposed immune evasion mechanisms, “only antigenic variation of the *T. pallidum* repeat protein K (TprK) has been tested in vivo with a treponemal mutant; the result shows a contribution to virulence.”[1]

The *tprK* system provides a canonical example of how microbial genetic variation, rather than host genetics, drives persistence and clinical variability in syphilis. As infection progresses, segmental gene conversion introduces sequence diversity into the expressed *tprK* locus, altering surface-exposed epitopes and enabling escape from opsonic antibody responses that initially targeted earlier variants.[1][13][16] Deep sequencing of *tprK* from human lesions has demonstrated high levels of within-host diversity, consistent with ongoing antigenic variation under immune pressure.[1] However, this variation occurs in the pathogen genome, and there is no evidence that human germline variants in genes interacting with TprK materially alter the risk of variation or clinical outcome.

### 4.3 Candidate microbial vaccine targets and structural vaccinology

Outer membrane proteins of *T. pallidum* have become important foci of molecular research because they represent both key virulence factors and promising vaccine targets.[13][19] Liu et al. describe how advances in genomic and structural bioinformatics have enabled “reverse and structural vaccinology approaches,” in which predicted OMPs are analyzed for surface exposure, epitope content, and structural stability to identify candidate antigens.[19] Current vaccine candidates include members of the Tpr family (e.g., TprB, TprC, TprK), Tp0751 (a putative adhesin), Tp0326 (Tp92, a BamA homolog), and other predicted β-barrel proteins involved in outer membrane assembly, lipopolysaccharide transport, fatty acid uptake, and efflux pump function.[19] For example, Tp0751 has been used as a scaffold to engineer chimeric proteins incorporating protective epitopes from TprC and TprK identified by work from Giacani and colleagues, generating a first iteration of a chimeric syphilis vaccine construct.[19]

These microbial proteins are not part of the human genome and thus are not represented in human genetic databases such as HGNC or OMIM. Nonetheless, from a disease-knowledge perspective, they are the functional genomic determinants of syphilis pathogenesis and are central to mechanistic and vaccine-focused research. Their variation and expression patterns directly influence tissue tropism, immune evasion, and disease severity in infected individuals, making them critical targets for ongoing translational work.

### 4.4 Chromosomal abnormalities, somatic variants, and modifier genes

There is no recognized role for human chromosomal abnormalities, somatic variants, or modifier genes in the etiology of syphilis as an infectious disease. Large-scale chromosomal aberrations such as trisomies, translocations, or microdeletions have not been implicated as syphilis risk factors, nor is there evidence that somatic mutations acquired during life alter susceptibility in a way specific to *T. pallidum* infection. Although immunodeficiency conditions, including those resulting from genetic defects (e.g., severe combined immunodeficiency) or somatic processes (e.g., hematologic malignancies), might conceptually increase vulnerability to infections in general, there are no consistent data linking any particular genetic immunodeficiency to a distinctive syphilis phenotype.

In summary, the genetic and molecular information relevant to syphilis is heavily weighted toward microbial genomics and protein function rather than human host genetics. For the purposes of a human disease knowledge base, this means that syphilis should be conceptualized as an infectious disease whose causal “genome” lies in the pathogen, and for which human genomic testing has essentially no diagnostic or prognostic role at present.

## 5. Environmental Information

Syphilis is quintessentially a disease shaped by environmental, social, and behavioral factors rather than by classic toxic exposures or physical environmental agents. Key drivers of incidence and prevalence include sexual behavior patterns, substance use, access to healthcare, and broader social determinants such as poverty, marginalization, and discrimination.[2][4][9][10][11] The global systematic review of syphilis in MSM found that behavioral factors such as nitrite or recreational drug use, frequent group sex, and multiple sexual partners were associated with significantly higher prevalence, underscoring how sexual network complexity and disinhibition contribute to risk.[4] Similarly, lower educational attainment was associated with increased syphilis prevalence in MSM, suggesting that social determinants influence both behavior and access to preventive services.[4]

From a structural perspective, limited availability of STI testing and treatment services, stigma surrounding same-sex behavior or sex work, and under-resourced public health systems contribute to high background prevalence in certain populations and regions.[9][10][11] The WHO notes that key populations such as gay men and other MSM, sex workers, and persons who inject drugs bear a disproportionate burden of syphilis, reflecting a combination of behavioral and structural vulnerabilities.[10] In many countries, syphilis incidence has rebounded over the past two decades in parallel with changes in sexual behavior patterns, decreased condom use in the era of effective HIV antiretroviral therapy, and the expansion of online dating and sexual networking apps, which facilitate rapid formation of high-density sexual networks.[2][4][9]

In the context of congenital syphilis, environmental determinants include inadequate or delayed prenatal care, lack of routine syphilis screening during pregnancy, and barriers to receiving timely penicillin treatment when infection is detected.[7][10] Flores et al. highlight that the dramatic rise in congenital syphilis cases is driven not only by increased maternal syphilis incidence but also by “barriers to care driving the resurgence of CS,” including unstable housing, substance use, and fragmented healthcare systems.[7] Environmental factors such as food insecurity, intimate partner violence, and immigration-related barriers may further compromise pregnant individuals’ ability to access and adhere to care.

Classical environmental toxins, pollutants, or occupational exposures have not been implicated as direct causal factors in syphilis risk. However, co-exposures such as alcohol or drug use can indirectly increase risk by impairing judgment or promoting high-risk sexual behaviors.[4][11] There is no evidence that radiation, air pollution, or specific industrial chemicals directly alter susceptibility to *T. pallidum* infection or progression of disease. In addition, climate or seasonality appears to have minimal direct impact beyond their effects on sexual behavior patterns.

In summary, the environmental context of syphilis is best conceptualized as a complex social and behavioral ecosystem rather than as a set of discrete physical or chemical exposures. Effective disease control therefore depends heavily on public health, behavioral, and structural interventions rather than on environmental remediation in the narrow sense.

## 6. Mechanism and Pathophysiology

### 6.1 Ordered causal chain from infection to clinical manifestations

The pathophysiology of syphilis can be conceptualized as a multi-step causal chain, beginning with exposure to *T. pallidum* and culminating in diverse clinical phenotypes that arise from both direct infection and host immune responses. Step 1: Exposure to *T. pallidum* via sexual contact or vertical transmission leads to penetration of mucous membranes or microabrasions in the skin and immediate local colonization at the inoculation site.[2][6][13] Step 2: Local replication and perivascular spread of spirochetes result in formation of the primary chancre and regional lymphadenopathy, accompanied by early but often muted innate immune activation.[2][6][13] Step 3: Within hours to days, hematogenous dissemination leads to systemic seeding of multiple organs, including skin, mucosa, lymph nodes, liver, kidney, testis, and CNS, establishing a widespread but initially low-visiblity infection.[13][20] Step 4: *T. pallidum* employs multiple immune evasion strategies—sparse outer membrane proteins, periplasmic lipoproteins, antigenic variation of TprK, and putative modulation of innate and autophagic pathways—to limit effective opsonization and clearance, enabling persistent infection despite an intact adaptive immune response.[1][13][16]

Step 5: As the adaptive immune response mounts, particularly humoral responses targeting treponemal antigens, immune complexes and cellular inflammation drive the systemic manifestations of secondary syphilis, with vasculitis, endothelial activation, and tissue infiltrates producing rash, mucosal lesions, and organ-specific disease.[2][6][13] Step 6: In many individuals, a partial equilibrium is reached in which most organisms are cleared from accessible sites but a subset persists in protected niches (e.g., immune-privileged tissues or low-oxygen environments), leading to latent infection characterized by seroreactivity without overt symptoms.[1][13][20] Step 7: In some hosts, perhaps influenced by immune, microbial, or stochastic factors, chronic low-grade infection and endarteritis of small and medium vessels eventually lead to destructive lesions—gummata, aortic aneurysms, and CNS degeneration—that characterize tertiary syphilis.[6][8][14] Step 8: In pregnant individuals, placental infection and transplacental spread to the fetus result in fetal infection, with ensuing inflammation and tissue injury causing growth restriction, organ damage, and adverse pregnancy outcomes, including stillbirth and congenital disease.[7][10] At each step, the balance between microbial persistence and host immune control determines whether infection resolves (with antibiotic therapy), remains latent, or progresses to clinically significant organ damage.

Many details within this chain, particularly around immune modulation and persistence niches, remain inferred rather than fully demonstrated, but the broad outline is well supported by experimental and clinical data.[1][2][8][13][20] The subsections below consider key mechanistic themes in more detail.

### 6.2 Entry, dissemination, and tissue tropism

After inoculation, *T. pallidum* attaches to host cells and extracellular matrix components at the mucosal or cutaneous entry site, a process mediated by surface and periplasmic adhesins such as Tp0751 and other OMPs.[13][19] Microscopic abrasions produced by sexual activity facilitate penetration of the epithelium, but treponemes can also cross intact mucous membranes via their own motility and enzymatic activities.[2][13] Once in the subepithelial space, spirochetes multiply and spread perivascularly and via lymphatics to regional lymph nodes, establishing the focus that will become the primary chancre.[2][6][13] The chancre’s histopathology reflects a dense inflammatory infiltrate with plasma cells, lymphocytes, and endarteritis of small vessels, indicating robust but ultimately insufficient local immune response.

Dissemination beyond the primary site occurs rapidly. In rabbit models, *T. pallidum* can be detected in blood and multiple tissues within days, and human data from early neurosyphilis and secondary syphilis similarly suggest early hematogenous spread.[13][20] Lu et al. showed in C57BL/6 mice that after intradermal, intrarectal, and intracavernosal inoculation, *T. pallidum* DNA was detectable in blood at 24 hours and in heart, liver, spleen, kidneys, testis, and brain, implying efficient crossing of tissue barriers and vascular endothelium.[20] Notably, despite this widespread dissemination, mice showed no obvious clinical signs or macroscopic lesions, paralleling the often-silent systemic spread in humans during incubation and early latent phases.[20] Tissue tropism is broad: *T. pallidum* can persist in skin, mucous membranes, lymph nodes, CNS, cardiovascular tissue (especially aorta), bone, and visceral organs, accounting for the diverse clinical manifestations of later stages.[2][6][8][14]

The mechanisms of blood–brain barrier penetration are not fully elucidated but likely involve both paracellular and transcellular routes, facilitated by endarteritis, endothelial activation, and perhaps direct interactions between treponemal adhesins and endothelial receptors.[8][13][20] Once in the CNS, some organisms may be cleared by local immune responses, whereas others persist in perivascular or parenchymal niches, setting the stage for possible neurosyphilis.[8] Similarly, in pregnancy, treponemes infect the placenta and cross the placental barrier via mechanisms that remain incompletely defined, resulting in fetal infection and the multisystem inflammation characteristic of congenital syphilis.[7][10]

### 6.3 Immune evasion: low surface visibility, antigenic variation, and innate modulation

A defining feature of *T. pallidum* is its ability to evade host immune detection and clearance, allowing it to persist for prolonged periods despite an intact adaptive immune system. Xiao et al. organize reported immune-evasion mechanisms into four tiers based on the host defense step they neutralize: limited surface exposure to antibody (tier 1), altered effector function of innate immune cells (tier 2), proposed blockade of intracellular degradation (tier 3), and tissue compartmentalization (tier 4).[1] At the surface level, the outer membrane of *T. pallidum* is atypically sparse in integral OMPs, and most immunostimulatory lipoproteins are located on the inner leaflet or in the periplasmic space.[1][13] Freeze-fracture electron microscopy and cryo-electron tomography reveal a low density of integral membrane proteins, and proteomic analyses of clinical isolates confirm that many predicted OMPs are present at low copy numbers on the surface, implying that classic opsonic antibody targets are infrequent.[1][13] Xiao et al. conclude that the accurate formulation is that the *T. pallidum* surface has “low visibility to antibody, not that it is invisible to the immune system as a whole.”[1]

Antigenic variation of TprK adds a dynamic component to this static low visibility. As described above, TprK’s seven variable regions undergo segmental gene conversion from a pool of donor cassettes, generating new epitopes that escape existing humoral responses.[1][13][16] In rabbit models, specific anti-V6 antibodies correlate with selection of V6 variants, and immunosuppression reduces the rate of *tprK* diversification, highlighting the role of immune pressure as a driver of variation.[16] Xiao et al. note that a *T. pallidum* strain with most *tprK* donor cassettes removed is attenuated in rabbits, indicating that antigenic variation contributes to virulence, though TprK likely also has non-immune functions.[1] This antigenic variation explains in part how *T. pallidum* can persist for months to years despite ongoing treponemal-specific antibody responses and why reinfection can occur after treatment, as new infections may express divergent TprK repertoires.

Innate immune modulation constitutes a second tier of evasion. Although *T. pallidum* expresses lipoproteins capable of robustly activating macrophages and dendritic cells via TLR2 in vitro, their predominantly subsurface localization reduces their immediate visibility to extracellular TLRs.[13] Xiao et al. review data suggesting that certain treponemal components may alter effector function of innate cells, including macrophages and microglia, perhaps by modulating cytokine production, phagocytic capacity, or autophagic degradation pathways, though much of this evidence comes from recombinant proteins and cell lines rather than in vivo infection.[1] Microglia, in particular, are highlighted as targets in the CNS compartment; reported pathways include migration inhibition, autophagy blockade, and impaired clearance of amyloid-β (Aβ), raising intriguing but still speculative links between persistent infection and neurodegeneration.[1] Complement evasion has also been proposed, with evidence from related spirochetes suggesting binding of complement regulators, but direct evidence in *T. pallidum* is limited and largely inferential.[1]

A third tier involves proposed blockade of intracellular degradation. Once opsonized, *T. pallidum* can be internalized by macrophages and other phagocytes, where it is trafficked to phagolysosomes.[13] Some data suggest that treponemes may interfere with autophagic pathways or lysosomal function, allowing partial survival or delaying degradation, but again these mechanisms remain incompletely demonstrated in vivo.[1] Importantly, killing of treponemes within phagolysosomes is a double-edged sword: it not only eliminates pathogens but also releases lipopeptides and antigenic peptides, amplifying TLR activation and providing antigens for presentation to T cells, which may drive both protective immunity and immunopathology.[13]

Finally, tissue compartmentalization acts as a fourth tier of evasion. *T. pallidum* has been hypothesized to use hair follicles, nerves, and other relatively immune-privileged sites as protected niches, as suggested by experiments in rabbits and the difficulty in eradicating infection from certain tissues despite systemic immune responses.[13] Xiao et al. emphasize that the antigenic repertoires recognized by B cells and T cells are spatially segregated: antibodies are largely restricted to targeting the sparse surface-exposed antigens, whereas T cells respond to a broader array of internal proteins processed by antigen-presenting cells.[1] This compartmentalization may allow persistence in sites where antibody access is limited or where local immune responses are modulated.

### 6.4 Inflammation, vasculitis, and tissue damage

Many clinical manifestations of syphilis, particularly in secondary and tertiary stages, are driven less by direct cytotoxic effects of *T. pallidum* and more by host inflammatory responses, especially endarteritis and perivascular inflammation. In skin and mucosa, secondary rash and mucous patches reflect a combination of treponemal presence and immune-mediated vasculitis, leading to endothelial activation, increased permeability, and dermal infiltrates composed of plasma cells, lymphocytes, and histiocytes.[2][6][13] In more severe organ involvement, such as syphilitic hepatitis or glomerulonephritis, immune complex deposition and inflammation contribute to tissue dysfunction, which generally resolves with eradication of infection.[2][6]

In tertiary syphilis, chronic endarteritis obliterans is a hallmark lesion, particularly in the vasa vasorum of the aorta and in small vessels supplying the CNS.[6][8][14] Histopathologically, neurosyphilis features perivascular infiltration of plasma cells and lymphocytes, endothelial swelling, intimal thickening with increased fibroblast activity, and adventitial fibrosis, ultimately leading to vessel narrowing or occlusion.[8] Ha et al. note that in meningovascular neurosyphilis, “the pathophysiology is perivascular inflammation resulting in intimal thickening from increased fibroblast activity, adventitial fibrosis, inflammatory changes, and infiltration of the affected vasculature with plasma cells and lymphocytes,” which can culminate in strokes affecting any vessel in the subarachnoid space.[8] Similarly, in cardiovascular syphilis, chronic inflammation of the vasa vasorum leads to ischemic injury of the aortic media, fragmentation of elastic fibers, and aneurysm formation, especially in the ascending aorta.[6]

Gummata, the prototypical lesions of benign tertiary syphilis, represent another form of immune-mediated tissue destruction. They are composed of central coagulative necrosis surrounded by a palisading rim of macrophages, epithelioid cells, and multinucleated giant cells, with a surrounding cuff of lymphocytes and plasma cells.[14] Over time, fibrosis replaces necrotic material, producing hyalinized or sclerotic central zones and ultimately depressed scars or fibrous nodules.[14] Although gummata can contain few or no detectable treponemes in late stages, they are thought to arise from a delayed-type hypersensitivity response to persistent treponemal antigens or dead organisms, rather than from ongoing high-level replication, and thus represent a form of immunopathology.

In tabes dorsalis, chronic inflammation and demyelination of dorsal roots and posterior columns cause profound sensory deficits and neuropathic pain.[8] The combination of inflammatory infiltrates and ischemia due to small-vessel endarteritis likely contributes to axonal and myelin damage, resulting in the characteristic loss of proprioception and vibration sense and the development of sensory ataxia.[8] Similarly, in general paresis, chronic meningoencephalitis with cortical atrophy and neuronal loss reflects both direct treponemal presence and immune-mediated injury, as spirochetes can be found in grey matter, endothelial cells, and microglia in biopsy or autopsy specimens.[8]

### 6.5 CNS involvement and potential links to neurodegeneration

CNS involvement in syphilis is both multifaceted and incompletely understood. As noted, CNS invasion occurs early, and whether asymptomatic CNS infection progresses to clinically apparent neurosyphilis depends on a balance between host clearance and pathogen persistence.[8][20] Microglia and astrocytes are central players in CNS immune responses; they respond to treponemal components via pattern recognition receptors and produce cytokines and chemokines that recruit peripheral immune cells.[1][8] Xiao et al. highlight that microglia are the principal phagocytes of the CNS compartment and are reportedly targeted by three pathways: migration inhibition, autophagy blockade, and impaired Aβ clearance, based on in vitro and ex vivo studies.[1] Although direct in vivo demonstration in human neurosyphilis is lacking, these findings raise the intriguing possibility that chronic *T. pallidum* infection or its molecular components could modulate neuroinflammatory pathways and interact with neurodegenerative processes.

Histologically, general paresis is characterized by cortical atrophy, particularly in frontal and temporal lobes, with chronic meningitis most pronounced over atrophic areas and perivascular plasma-cell–rich infiltrates.[8] White matter is typically free of spirochetes, which are instead found in grey matter, endothelial cells, and microglial cells.[8] Demyelination may occur secondarily to inflammatory and vascular processes, particularly in tabes dorsalis, where dorsal roots and posterior spinal columns are involved.[8] Chronic inflammation and cumulative small strokes from meningovascular neurosyphilis can also contribute to dementia and other cognitive deficits, illustrating the complex interplay between vascular and neurodegenerative injury.[8]

### 6.6 Congenital syphilis pathophysiology

In congenital syphilis, *T. pallidum* crosses the placenta and infects fetal tissues, often by mid-gestation, although the timing and risk of transmission depend on maternal stage and treatment status.[7][10] The placenta itself shows marked pathology, including villitis, necrotizing funisitis, and enlargement due to infiltration by plasma cells and other inflammatory cells, which can compromise placental function and contribute to fetal growth restriction, hydrops, and stillbirth.[7] In the fetus, widespread dissemination leads to inflammation in multiple organs, including liver, spleen, bone, and CNS, with resulting hepatosplenomegaly, anemia, thrombocytopenia, skeletal changes, and neurologic involvement.[7] Ongoing inflammation after birth, if untreated, perpetuates tissue injury and can result in late manifestations such as interstitial keratitis, sensorineural hearing loss, and dental and skeletal deformities.[7][17]

Flores et al. note that “given the continued lack of a definitive diagnostic test for CS, pregnancies affected by syphilis should be considered at high risk for adverse outcomes, including fetal growth abnormalities and stillbirth,” and emphasize the importance of serial anatomic surveys to identify structural anomalies.[7] The pathophysiology of congenital neurologic involvement is particularly concerning, as even treated infants may have subtle residual deficits that are not fully characterized in current cohorts.[7] The interplay between direct infection, inflammatory injury, and developmental processes in the developing brain and other organs remains an important area for future research.

### 6.7 Molecular profiling and advanced technologies

Compared with some other infectious diseases, omics-based molecular profiling of syphilis has been relatively limited, largely because *T. pallidum* cannot be readily cultured and because obtaining infected human tissue is challenging. Whole-genome sequencing of *T. pallidum* strains from different geographic regions has advanced our understanding of pathogen diversity and informed vaccine antigen selection, as Liu et al. describe in the context of assessing the diversity of OMPs and their extracellular loops.[19] Transcriptomic and proteomic profiling of treponemes during infection has been performed primarily in animal models or in vitro, revealing differential expression of stress-response and nutrient acquisition genes in different niches, but human tissue data remain sparse.[13][19][20]

Single-cell analyses, spatial transcriptomics, and integrative multi-omics have not yet played a major role in syphilis research, though they hold promise for characterizing host immune responses at high resolution, especially in neurosyphilis and congenital syphilis where tissue samples may be available from biopsies or autopsies. Functional genomics screens such as CRISPR or RNAi have not been applied to *T. pallidum* itself, as it cannot be genetically manipulated easily, but could be applied to host cells to identify critical host factors required for treponemal entry or survival. For now, mechanistic understanding remains grounded in classical pathology, immunology, and microbial genetics, with newer technologies contributing incrementally rather than revolutionizing the field.

## 7. Anatomical Structures Affected

Syphilis is a truly multisystem disease, capable of affecting almost every organ system at some point in its course. At the organ level, primary infection typically involves genital (penis, vulva, cervix), anal, or oral mucosa, and adjacent lymph nodes.[2][6] The skin is prominently involved in secondary syphilis, with widespread rash and condylomata lata affecting trunk, extremities, palms, soles, and intertriginous regions.[2][6] Mucous membranes of the mouth, pharynx, and genital tract commonly bear mucous patches or erosions, which are highly infectious.[2][6] The lymphoreticular system is involved early, with generalized lymphadenopathy and splenomegaly in some cases.[2][6] The cardiovascular system is affected in tertiary syphilis, particularly the ascending aorta and aortic root, leading to syphilitic aortitis, aneurysm, and aortic regurgitation.[6] The nervous system—brain, meninges, and spinal cord—is involved in neurosyphilis, with diverse manifestations as described above.[8] In congenital syphilis, the placenta, fetal liver, spleen, bone, and CNS are prominently involved, reflecting widespread fetal dissemination.[7][10][17]

At the tissue level, syphilis affects epithelial tissues (skin and mucosa), connective tissues (dermis, adventitia, bone), vascular endothelium, nervous tissue (neurons and myelin), and specialized tissues such as cardiac valves and trabeculae.[6][8][14] Gummatous lesions represent a localized destructive process in connective tissue, with central necrosis surrounded by granulomatous-like inflammation and subsequent fibrosis.[14] In the aorta, inflammation of vasa vasorum and subsequent ischemic injury affect the media, leading to loss of elastic fibers and structural weakening.[6] In the spinal cord, dorsal root and posterior column demyelination in tabes dorsalis reflect combined vascular and inflammatory damage.[8] In the eye, syphilis can affect uveal tissue, retina, optic nerve, and ocular motor pathways, with corresponding clinical syndromes.[2][3][8]

At the cellular level, key host cells involved in syphilis pathophysiology include macrophages, dendritic cells, T and B lymphocytes, endothelial cells, fibroblasts, plasma cells, microglia, and neurons.[1][8][13] Macrophages and dendritic cells act as initial responders, recognizing treponemal lipoproteins via TLR2 and other receptors, phagocytosing opsonized organisms, and presenting antigens to T cells.[13] Plasma cells are particularly prominent in syphilitic lesions, reflecting robust humoral responses; indeed, the “plasma cell–rich infiltrate” is a classic histologic feature in syphilitic endarteritis and gummata.[8][14] Endothelial cells are both targets and mediators of disease, as they are infected or activated by *T. pallidum* and orchestrate vascular inflammation.[8][13] In the CNS, microglia and astrocytes respond to treponemal components and mediate neuroinflammation, while neurons and oligodendrocytes suffer secondary damage from inflammatory and ischemic insults.[1][8]

At the subcellular level, relevant compartments include the outer membrane and periplasmic space of *T. pallidum*, where key antigens and immune-modulatory molecules reside; host cell plasma membrane receptors such as TLR2; phagosomes and lysosomes within phagocytes, where internalized treponemes are degraded and antigens processed; and the nucleus, where immune cell activation leads to transcriptional responses that drive cytokine and chemokine production.[1][13] Proposed autophagy blockade suggests involvement of autophagosomes and related machinery in microglia and macrophages, though this remains to be conclusively demonstrated in vivo.[1] In neurosyphilis, mitochondrial dysfunction in neurons and glial cells may contribute to neurodegeneration, but specific mitochondrial pathways have not been systematically studied in this context.

Laterality and localization can be variable. Primary chancres are typically unilateral, but multiple or bilateral lesions can occur. Rash in secondary syphilis is diffuse and symmetric. Neurosyphilitic strokes can involve any cerebral hemisphere or brainstem territory, leading to unilateral or bilateral deficits depending on vascular involvement.[8] Cardiac complications generally involve midline structures (aorta, aortic valve) rather than lateralized organs.

## 8. Temporal Development

The temporal development of syphilis reflects both the natural history of untreated infection and the modifying effects of antibiotic therapy and public health interventions. The typical age of onset for acquired syphilis corresponds to sexually active years, most commonly young adulthood, although infection can occur at any age where sexual contact or other exposure occurs.[2][6][9] Primary syphilis usually manifests 10–90 days after exposure, with an average incubation of approximately 21 days.[2][6] If untreated, secondary syphilis appears weeks to a few months after primary infection, often after the chancre has healed, and may last several weeks to months, sometimes with relapsing episodes.[2][6] Latent syphilis then ensues, with early latent defined as infection of less than one year’s duration (sometimes with recurrent secondary episodes) and late latent as infection of one year or more (or unknown duration).[3][6][17]

Tertiary manifestations may arise years to decades after initial infection, typically 3–10 years for gummatous disease and 10–30 years for cardiovascular and late neurosyphilis, although significant variability exists.[6][8][14] Ha et al. note that asymptomatic neurosyphilis can develop early and may evolve into symptomatic meningeal, meningovascular, or parenchymal forms over time if untreated.[8] General paresis and tabes dorsalis, for example, often present in middle age in individuals infected in early adulthood or earlier.[6][8] Thus, syphilis has a protracted natural history, with critical windows for intervention in early stages that can prevent later complications.

The disease course is best characterized as chronic with potential episodic flares (secondary relapse) and late progressive complications in a subset of untreated individuals. Spontaneous “remission” of primary and secondary lesions occurs due to partial immune control, but without antibiotic eradication, the underlying infection persists and may later manifest as tertiary disease or remain latent.[2][6][13] Antibiotic treatment during primary or secondary stages halts progression, resolves symptoms, and dramatically reduces the likelihood of late complications, though neurosyphilis can occasionally develop even after apparently adequate early therapy, particularly in individuals with HIV or in rare cases of treatment failure.[2][3][8]

Congenital syphilis follows a different temporal pattern. Fetal infection likely occurs in mid-gestation or later as treponemes cross the placenta, but clinical manifestations may not appear until birth or the first months of life.[7][10] Early congenital manifestations occur before age 2, often in the neonatal period, while late congenital manifestations appear after age 2, sometimes not until school age or adolescence.[7][17] Early treatment of infected neonates can prevent many late manifestations, but subtle neurodevelopmental or sensory deficits may emerge later, a pattern that requires long-term follow-up for proper characterization.[7]

Critical periods of vulnerability and opportunity can be identified along this timeline. The window between acquisition and secondary dissemination represents an opportunity for early diagnosis via lesion-based testing or high-risk screening.[2][3][5] The early latent period is a critical interval for screening in high-risk populations and in pregnancy, as timely detection and treatment can prevent both progression to tertiary disease and congenital transmission.[3][7][10] Pregnancy itself is a crucial period: syphilis acquired before or during pregnancy must be detected and treated with appropriate timing (ideally before the third trimester) to prevent fetal infection and adverse outcomes.[7][10] For neurosyphilis, early recognition of neurologic or ocular symptoms and prompt CSF evaluation and treatment are essential to prevent irreversible deficits.[3][8]

In the modern era, antibiotic treatment dramatically alters natural history. With appropriate therapy, primary and secondary lesions resolve quickly, serologic titers decline over months, and progression to tertiary disease is rare.[2][3][6] However, treatment does not confer immunity; reinfection can occur, sometimes repeatedly, especially in high-risk networks, and each new infection restarts the temporal cascade, albeit with more complex serologic interpretation due to prior antibody responses.[1][2][5] Thus, temporal development must be understood not only at the level of individual infections but also at the population level, where overlapping waves of incident infection, latent carriage, and reinfection create a dynamic epidemic pattern.

## 9. Inheritance and Population

Syphilis is not inherited in a genetic sense; there is no Mendelian inheritance pattern, no carrier state in the classical genetic sense, and no role for consanguinity or founder mutations as in monogenic diseases. However, vertical transmission from mother to fetus constitutes a form of “inheritance” in the clinical sense, namely congenital syphilis, which is an infectious, not genetic, condition.[7][10][17] The risk of vertical transmission depends on maternal stage (highest in early syphilis, lower in late latent), duration and adequacy of treatment, and timing of therapy relative to delivery.[7][10] There is no evidence for genetic anticipation or germline mosaicism because host genetic alterations do not drive syphilis pathogenesis.

From an epidemiologic perspective, syphilis remains a major global health concern. The GBD 2019 analysis estimated that in 2019 there were 49.71 million prevalent cases of syphilis worldwide, an increase of 60.8% from 30.91 million cases in 1990, although the age-standardized prevalence rate (ASR) remained stable, with an estimated annual percentage change (EAPC) of 0.00 (95% CI −0.10 to 0.11).[9] The number of DALYs due to syphilis decreased from 8.80 million in 1990 to 7.36 million in 2019, with an EAPC of −1.01 (95% CI −1.19 to −0.84), reflecting some reduction in disease severity or improved management despite persistent or increased prevalence.[9] Notably, the highest DALY rates were observed in younger age groups (<14 years), underscoring the heavy burden of congenital and early childhood disease.[9]

The WHO estimates that in 2022, approximately 8 million adults aged 15–49 acquired syphilis, indicating substantial ongoing transmission.[10] Prevalence and incidence are higher in men than in women; the GBD study reported an ASR of prevalence in 2019 of 766.41 per 100,000 for men and 473.81 per 100,000 for women (male/female ratio 1.62).[9] Among men, MSM bear a disproportionate burden: the global MSM meta-analysis found a pooled syphilis prevalence of 10.4% and incidence of 76.4 per 1000 person-years, with particularly high rates in MSM living with HIV.[4] Syphilis prevalence also varies geographically, with higher rates in some low- and middle-income countries and in specific regions within high-income countries, often correlating with social determinants such as poverty, access to healthcare, and criminalization of key populations.[9][10][11]

Congenital syphilis has surged in many settings, particularly in the Americas. Flores et al. describe “over a 10-fold increase over the last 10 years” in congenital syphilis cases, and CDC surveillance data from 2023 report that only 4% of cases occurred in infants born to individuals with adequate treatment, indicating that most cases are preventable with proper prenatal care.[7] The WHO notes that in pregnancies affected by syphilis that are not treated, treated late, or treated with incorrect antibiotics, “50–80% of cases” result in adverse birth outcomes such as stillbirth, neonatal death, preterm birth, or congenital infection.[10] These data highlight a major gap between the availability of effective interventions and their implementation in real-world settings.

Age distribution of acquired syphilis reflects sexual activity patterns, with highest incidence typically in young and middle-aged adults, though older adults are increasingly affected in some regions.[2][9][10] There is also evidence that syphilis is more common in persons with other STIs, particularly HIV, reflecting both behavioral and biological clustering.[2][4][9] There is no concept of “carrier frequency” in the genetic sense, but latent syphilis represents a reservoir of infection that is often asymptomatic and detected only via screening or investigation of partners or pregnant individuals.[3][6][10]

## 10. Diagnostics

### 10.1 General diagnostic approach

Diagnosis of syphilis relies on a combination of clinical assessment and laboratory testing, with serology as the mainstay for most stages and contexts.[2][3][5][6] Direct detection methods such as darkfield microscopy or nucleic acid amplification tests (NAATs) can provide definitive evidence of *T. pallidum* in lesions or CSF but are not widely available in routine practice and have limitations in sensitivity and specimen requirements.[3][5] Because *T. pallidum* cannot be cultured using standard clinical microbiology techniques, culture-based diagnostics are not an option.[5][13] The diagnostic strategy typically involves an algorithmic application of treponemal and non-treponemal tests, sometimes supplemented by NAAT or histopathology in specific situations.[3][5][6]

Ghanem et al. note that “the courses of both untreated and treated disease can be unpredictable,” and that clinical manifestations may be atypical, underscoring the need for laboratory confirmation.[2] The CDC STI guidelines emphasize that “darkfield examinations and molecular tests for detecting *T. pallidum* directly from lesion exudate or tissue are the definitive methods for diagnosing early syphilis and congenital syphilis,” but that in practice, “serologic testing remains the mainstay of syphilis diagnosis for all stages.”[3][5] Treger’s 2024 review similarly states that “serologic testing, with low cost and high sensitivity, is likely to remain the primary method for the screening and diagnosis of syphilis,” despite limitations in early and latent stages and the absence of a single gold-standard test.[5]

### 10.2 Serologic tests: treponemal and non-treponemal

Serologic testing for syphilis is divided into treponemal and non-treponemal tests, each targeting different aspects of the host antibody response. Treponemal tests detect antibodies directed against specific *T. pallidum* antigens, such as TpN15, TpN17, and TpN47, using enzyme immunoassays (EIAs), chemiluminescent immunoassays (CIAs), particle agglutination assays (e.g., TP-PA), or fluorescent treponemal antibody-absorption (FTA-ABS) tests.[3][5] Treponemal IgM antibodies can be detected as early as 2 weeks after infection, with IgG titers rising shortly thereafter, and test sensitivity exceeds 85% in primary disease and approaches 100% in secondary syphilis.[5] However, treponemal antibodies usually persist for life, even after adequate treatment, and thus cannot distinguish between active and past infection.[3][5][6]

Non-treponemal tests, such as the rapid plasma reagin (RPR) and Venereal Disease Research Laboratory (VDRL) test, detect antibodies against lipoidal antigens (cardiolipin-lecithin-cholesterol complexes) that are present in both treponemal and host cell membranes and are generated in response to tissue damage and infection.[3][5][6] Non-treponemal titers correlate roughly with disease activity and decline after effective therapy, making them useful for both diagnosing active infection and monitoring treatment response.[3][5] Treger explains that “unlike treponemal antibodies, nontreponemal antibodies decrease in response to treatment as the infection resolves,” and that these tests rely on flocculation of antigen–antibody complexes, with the RPR incorporating activated charcoal as a visual marker.[5] However, non-treponemal tests can yield false-positive results in conditions such as autoimmune diseases, pregnancy, and certain infections, and may exhibit “prozone” phenomena (falsely low titers at very high antibody levels) or remain “serofast” (low-level reactivity that persists despite adequate treatment).[2][3][5][6]

Two main serologic testing algorithms are in use: the traditional (forward) algorithm and the reverse sequence algorithm.[3][5] In the traditional algorithm, screening begins with a non-treponemal test (usually RPR or VDRL); reactive samples are then tested with a treponemal test (e.g., TP-PA) to confirm specificity.[3][5] This approach was developed when treponemal tests were labor-intensive and costly and remains widely used in many settings.[5] In the reverse sequence algorithm, which has gained popularity with the advent of automated treponemal EIAs and CIAs, screening starts with a treponemal immunoassay; reactive samples are then tested with a non-treponemal test to assess activity, and discordant results are resolved with a second treponemal test (e.g., TP-PA).[3][5] Each algorithm has advantages and pitfalls; for example, the reverse algorithm may detect more early infections but also yields more false-positive treponemal results and requires careful interpretation of isolated treponemal reactivity with non-reactive non-treponemal tests.[5]

### 10.3 Direct detection: darkfield microscopy, NAAT, and histopathology

Direct visualization or detection of *T. pallidum* from lesions or tissues provides definitive evidence of infection but is technically demanding. Darkfield microscopy of exudate from moist lesions such as chancres or condylomata lata can reveal motile spirochetes with characteristic morphology and motility.[2][3][5][6] However, this method requires immediate examination of fresh specimens, experienced microscopists, and specialized equipment, and is not applicable to oral lesions due to the presence of non-pathogenic oral spirochetes.[2][3][5] As a result, darkfield is increasingly unavailable in many clinical settings.

Molecular methods, particularly NAATs such as conventional or real-time PCR, transcription-mediated amplification, loop-mediated isothermal amplification, and CRISPR-based assays, have been developed to detect *T. pallidum* DNA in lesion swabs, blood, or CSF.[5] Treger notes that, despite decades of development, “molecular methods remain an adjunct to serologic diagnosis for syphilis,” in contrast to other STIs such as chlamydia and gonorrhea, where NAATs are the standard of care.[5] Challenges include the low organism burden in many specimens, difficulty in standardizing assays across laboratories, and limited regulatory approval. Nonetheless, NAATs can be particularly useful in diagnosing early primary syphilis before seroconversion, in congenital syphilis where maternal antibodies complicate serologic interpretation, and in neurosyphilis diagnosis from CSF.[3][5][7][8]

Histopathologic examination of biopsied lesions can support a diagnosis of syphilis when special stains or immunohistochemistry identify spirochetes in tissue. In cutaneous lesions, the presence of a plasma cell–rich infiltrate with endarteritis and positive immunostaining for *T. pallidum* antigens is highly suggestive.[14] In gummata, as previously noted, characteristic granulomatous-necrotizing lesions with a plasma cell rim are typical, although treponemes may be few or absent on standard stains.[14] In neurosyphilis, brain or meningeal biopsies (rarely performed) may show chronic meningitis, vascular changes, and detectable spirochetes by silver or immunostaining.[8]

### 10.4 CSF testing and neurosyphilis diagnosis

Diagnosis of neurosyphilis relies on a combination of clinical findings, CSF analysis, and serology.[3][8] There is no single pathognomonic test, and criteria are necessarily syndromic. CSF VDRL is highly specific but relatively insensitive; a reactive CSF VDRL in the appropriate clinical context is diagnostic of neurosyphilis, but a negative result does not exclude it.[8] CSF abnormalities such as elevated protein, lymphocytic pleocytosis, and reactive treponemal tests (e.g., CSF FTA-ABS or TP-PA) support the diagnosis, particularly when accompanied by neurologic or ocular signs.[3][8] Ha et al. describe that in meningovascular neurosyphilis, “CSF abnormalities are intermediate… at 10 to 100 WBCs/µL and protein levels of 100 to 200 mg/dL. The CSF VDRL is usually positive,” whereas in asymptomatic neurosyphilis, abnormalities may be milder.[8]

Clinical suspicion is critical because many neurosyphilis manifestations are nonspecific and overlap with other neurologic diseases. The MSD Manual notes that “in neurosyphilis, most symptoms and signs except for Argyll Robertson pupil are nonspecific, so that diagnosis relies heavily on a high index of clinical suspicion.”[6][8] Guidelines recommend CSF evaluation for patients with syphilis who have neurologic or ocular symptoms, evidence of treatment failure, or, in some contexts, HIV co-infection with high RPR titers or low CD4 counts, though recommendations vary.[3][8] Treatment decisions may need to be made in the face of equivocal CSF findings, and close follow-up is essential.

### 10.5 Diagnostics in pregnancy and congenital syphilis

Diagnosis of syphilis in pregnancy follows the same serologic principles as in non-pregnant adults but is embedded within prenatal screening programs. Most guidelines recommend universal serologic screening for syphilis at the first prenatal visit, with repeat screening in the third trimester and at delivery for high-risk patients or in high-prevalence settings.[3][7][10] Treponemal and non-treponemal tests are interpreted in light of maternal history, treatment status, and risk factors. Because maternal IgG antibodies cross the placenta, serologic diagnosis of congenital syphilis in newborns is challenging, and comparison of maternal and infant titers, as well as serial testing, is often required.[3][7]

Flores et al. emphasize that “given the continued lack of a definitive diagnostic test for CS,” pregnancies affected by syphilis should be considered high-risk, and exposed fetuses should undergo detailed anatomic surveys to detect structural anomalies.[7] For suspected congenital infection in infants, diagnostic evaluation includes a thorough physical examination, non-treponemal and treponemal serology, long-bone radiographs (to detect periostitis and other bony changes), CSF analysis (for neurosyphilis), and other investigations as indicated (e.g., liver function tests, chest radiograph).[3][7][17] Direct detection methods such as PCR from blood or CSF and immunohistochemical staining of placental or fetal tissues can provide microbiologic confirmation but are not always available.[7] Because diagnostic tools are imperfect, many infants are treated presumptively based on maternal infection history and serologic patterns, reflecting a bias toward overtreatment to avoid missed cases with potentially severe consequences.

### 10.6 Genetic and omics-based diagnostics

As noted earlier, there is no role for human genetic testing (e.g., whole-genome sequencing, exome sequencing, or gene panels) in the diagnosis of syphilis, as the disease is not caused by host genetic variants. Similarly, chromosomal microarray, karyotyping, FISH, mitochondrial DNA testing, and repeat expansion assays are irrelevant to syphilis diagnosis. Omics-based host biomarkers (e.g., transcriptomic signatures in blood) for syphilis have not been developed or validated for clinical use, and liquid biopsy approaches are unnecessary given the accessibility of serologic and, in some cases, direct pathogen detection.

Pathogen genomic sequencing of *T. pallidum* is increasingly feasible and has been used in research settings to track transmission networks, characterize strain diversity, and study antimicrobial resistance markers, but it is not yet a routine clinical diagnostic tool.[13][19] In the future, sequencing could perhaps assist in outbreak investigations, treatment failure assessment, or vaccine design, but currently, standard serology and, where needed, targeted NAATs provide adequate diagnostic information for most clinical purposes.

## 11. Outcome and Prognosis

The prognosis of syphilis varies widely depending on stage at diagnosis, immune status, adequacy and timing of treatment, and presence of complications. In the pre-antibiotic era, syphilis was a major cause of cardiovascular and neurologic morbidity and mortality, with tertiary disease contributing significantly to adult disability and premature death.[2][6][14] In the modern era, prompt diagnosis and penicillin therapy have dramatically improved outcomes, especially when infection is treated in primary, secondary, or early latent stages.[2][3][6] The GBD 2019 analysis documents a 16.4% reduction in DALYs from syphilis between 1990 and 2019, from 8.80 million to 7.36 million, and a decreasing trend in age-standardized DALY rates (EAPC −1.01), reflecting improved control despite stable prevalence.[9] Nonetheless, syphilis remains responsible for substantial global morbidity, particularly in children under 14, where DALY rates are highest due to congenital infection and its sequelae.[9]

For individuals diagnosed and treated in early stages, survival is essentially normal, and the risk of late complications is very low if therapy is adequate.[2][3][6] Non-treponemal titers typically decline fourfold or more within 6–12 months after treatment of early syphilis, and many patients achieve seroreversion over time, though some remain serofast at low titers without evidence of active disease.[3][5] Treatment failure is rare with recommended penicillin regimens but can occur, particularly in individuals with HIV co-infection or in cases of inadequate dosing or adherence; such patients may be at increased risk for neurosyphilis or relapse and warrant careful follow-up.[2][3][8]

In contrast, untreated or inadequately treated syphilis can have serious long-term consequences. Approximately one-third of untreated infections progress to tertiary disease, with associated mortality and disability.[6][14] Cardiovascular syphilis can lead to heart failure, aortic dissection, or sudden death, while late neurosyphilis can cause irreversible cognitive decline, paralysis, and sensory deficits.[6][8] Gummatous disease may be disfiguring or functionally disabling depending on lesion location, though it is often amenable to treatment if recognized.[6][14] Even in treated neurosyphilis, outcomes vary: early forms (asymptomatic, meningeal) generally respond well to appropriate therapy with improvement or stabilization of symptoms and CSF parameters, whereas late parenchymal forms (general paresis, tabes dorsalis) may show limited reversal of established deficits.[8] Ha et al. note that “chronic inflammation results in meningeal fibrosis, small cerebral parenchymal plaques, and cortical atrophy with loss of cerebral function,” and that the cumulative effect of strokes and neurodegeneration contributes to dementia; these changes may not fully revert even after pathogen eradication.[8]

Congenital syphilis outcomes span a wide range, from asymptomatic infants who remain healthy after treatment to those who suffer stillbirth, neonatal death, or chronic disability. The WHO estimates that in pregnancies affected by syphilis that are not treated, treated late, or treated incorrectly, 50–80% result in adverse birth outcomes, including stillbirth, neonatal death, preterm birth, or congenital infection.[10] Flores et al. highlight that infants may be asymptomatic at birth but later develop a “myriad of delayed morbid effects that take years to manifest,” including neurodevelopmental impairment, hearing loss, and vision problems, and that strong observational evidence demonstrates severe long-term effects of untreated CS, but contemporary data comparing long-term outcomes in treated versus untreated infants remain limited.[7] With early identification and adequate penicillin therapy, most obvious complications can be averted, but subtle residual deficits may persist in some children, necessitating ongoing follow-up.[7]

Quality-of-life impacts in syphilis are stage- and manifestation-dependent. Early stages may cause transient discomfort and psychosocial stress but generally have minimal long-term impact if treated. Tertiary syphilis and neurosyphilis can cause profound reductions in health-related quality of life, affecting physical, cognitive, and emotional domains, and often requiring long-term care or rehabilitation.[6][8] Stigma associated with STI diagnosis can also affect mental health and social functioning, even in otherwise asymptomatic latent infections. Prognostic factors for poor outcome include delayed or absent treatment, high organism burden, HIV co-infection, advanced age at infection, and presence of neurologic, cardiovascular, or congenital complications at diagnosis.[2][3][7][8]

## 12. Treatment

### 12.1 Penicillin-based therapy by disease stage

Penicillin G, administered parenterally, is the cornerstone of syphilis treatment and remains the only antibiotic with proven efficacy in all stages, including pregnancy and congenital infection.[2][3][6][7] The CDC STI guidelines state unequivocally that “penicillin G, administered parenterally, is the preferred drug for treating patients in all stages of syphilis,” and specify stage-dependent regimens using different penicillin formulations: benzathine penicillin G for early and late latent syphilis and tertiary disease (without neurosyphilis), and aqueous crystalline penicillin G or procaine penicillin plus probenecid for neurosyphilis, ocular syphilis, and otosyphilis.[3] For primary, secondary, and early latent syphilis, the traditional regimen is a single intramuscular dose of 2.4 million units of benzathine penicillin G.[3][6] For late latent syphilis or latent syphilis of unknown duration, and for tertiary syphilis (without neurosyphilis), three weekly doses of 2.4 million units (total 7.2 million units) are recommended to ensure adequate exposure, based on the theoretical rationale that organisms may be dividing more slowly in late infection.[3][6]

A longstanding question has been whether multiple-dose regimens for early syphilis offer any benefit over the single-dose standard. A 2025 multicenter randomized controlled trial published in the New England Journal of Medicine addressed this by comparing one versus three weekly doses of benzathine penicillin G (2.4 million units) in persons with early syphilis, with or without HIV infection.[12] The primary outcome was serologic response at 6 months, defined as nontreponemal titer seroreversion or a ≥2-dilution decline. The study found that 76% of participants in the single-dose group and 70% in the three-dose group achieved serologic response (difference −6 percentage points; 90% CI −15 to 3), meeting the predefined noninferiority margin.[12] No clinical relapses or treatment failures occurred in either group, and response rates were similar in persons with and without HIV.[12] These findings support the continued use of single-dose therapy for early syphilis and suggest that extending therapy to three doses does not improve short-term serologic outcomes but does increase injection-related adverse effects.[12]

### 12.2 Neurosyphilis, ocular syphilis, and otosyphilis

Treatment of neurosyphilis, ocular syphilis, and otosyphilis requires regimens that achieve high treponemicidal concentrations in the CSF. Recommended therapy consists of aqueous crystalline penicillin G 18–24 million units per day, administered as 3–4 million units IV every 4 hours or by continuous infusion, for 10–14 days.[3][6][8] An alternative regimen is procaine penicillin G 2.4 million units IM once daily plus probenecid 500 mg orally four times daily, both for 10–14 days, though this may be less reliable and is used primarily when IV therapy is not feasible.[3][8] After completion of neurosyphilis therapy, some experts recommend additional doses of benzathine penicillin G (e.g., 2.4 million units weekly for 1–3 weeks) to provide comparable total duration of therapy as used for late latent syphilis, though data are limited.[3][8]

Clinical response in neurosyphilis is variable. Early forms such as asymptomatic, meningeal, or meningovascular neurosyphilis often show substantial improvement with therapy, including resolution of CSF abnormalities and stabilization or reversal of symptoms.[8] In contrast, late parenchymal forms (general paresis, tabes dorsalis) may have limited reversibility, and therapy primarily aims to prevent further progression.[8] Ophthalmologic and otologic evaluations are essential in ocular and otosyphilis, and adjunctive corticosteroids are sometimes used, though evidence for their benefit is limited and based on expert opinion rather than randomized trials.[3][8] Because ocular syphilis can threaten vision and may indicate CNS involvement, many guidelines recommend treating ocular syphilis with neurosyphilis regimens regardless of CSF findings.[3][8]

### 12.3 Treatment in pregnancy and congenital syphilis

Pregnancy presents a unique therapeutic context because only penicillin regimens have proven efficacy in preventing congenital syphilis and treating maternal infection; alternative antibiotics are either less effective or contraindicated.[3][7][10] Benzathine penicillin G remains the standard of care, with early syphilis treated as in non-pregnant adults and late latent or unknown-duration infection receiving three weekly doses.[3][7] For pregnant individuals with penicillin allergy, desensitization followed by penicillin therapy is recommended, as other agents such as doxycycline are contraindicated, and macrolides have unreliable placental transfer and risk of resistance.[3][7][10] Flores et al. reaffirm that benzathine penicillin G “remains the only antibiotic proven safe and effective for syphilis treatment in pregnancy and for neonates.”[7]

For infants with proven or high-risk congenital syphilis, recommended therapy consists of aqueous crystalline penicillin G 50,000 units/kg/dose IV every 12 hours during the first 7 days of life and every 8 hours thereafter, for a total of 10 days, or procaine penicillin G 50,000 units/kg IM once daily for 10 days.[3][7][17] Infants with less certain infection status (e.g., normal physical exam, non-treponemal titer less than fourfold maternal titer, and reliable follow-up) may receive a single IM dose of benzathine penicillin G 50,000 units/kg or be followed serologically without treatment, depending on risk assessment.[3][7][17] Close follow-up with serial non-treponemal titers is crucial to ensure appropriate decline and to detect possible treatment failure or reinfection.[3][7]

### 12.4 Alternative regimens and penicillin allergy (non-pregnant adults)

For non-pregnant adults with penicillin allergy, alternative regimens include doxycycline 100 mg orally twice daily for 14 days for early syphilis and for 28 days for late latent syphilis, or tetracycline 500 mg orally four times daily for similar durations, though data are limited and adherence may be challenging due to gastrointestinal side effects.[3][6] Ceftriaxone, a third-generation cephalosporin, has also been used as an alternative, typically 1–2 g daily IV or IM for 10–14 days for early syphilis, with observational data suggesting efficacy but no definitive randomized trials.[2][3][6] Macrolides such as azithromycin are no longer recommended due to widespread *T. pallidum* macrolide resistance in many regions, driven by 23S rRNA mutations, and treatment failures have been documented.[2][3][6]

For neurosyphilis in penicillin-allergic, non-pregnant patients, ceftriaxone 2 g daily IV or IM for 10–14 days is sometimes used as an alternative, though data are limited and cross-reactivity with penicillin allergy is a concern. Most experts recommend penicillin desensitization followed by standard IV penicillin G therapy when feasible, especially in pregnant individuals and in severe neurosyphilis manifestations.[3][8] Because of these complexities, management of penicillin-allergic patients often requires specialist consultation.

### 12.5 Treatment monitoring and outcomes

Treatment response is monitored primarily through serial non-treponemal titers, which should decline fourfold (i.e., two dilution steps) within defined timeframes: typically 6–12 months for early syphilis and up to 24 months for late syphilis.[3][5][6] Treger highlights that non-treponemal tests allow “both detection of active infection and monitoring of treatment response” because titers decrease as infection resolves.[5] Persistent high titers, rising titers after an initial decline, or recurrence of symptoms may indicate treatment failure or reinfection and warrant re-evaluation, including possible CSF examination.[3][6][8] In neurosyphilis, follow-up CSF analysis at 6–12 months is recommended to ensure normalization or improvement in cell count, protein, and VDRL, though clinical response often lags behind laboratory changes.[3][8]

The Jarisch–Herxheimer reaction—a transient acute febrile reaction with headache, myalgias, and exacerbation of lesions—can occur within 24 hours of initiating therapy, particularly in early syphilis with high organism burden.[2][3][6] It is thought to result from rapid spirochetal lysis and release of pro-inflammatory components and is self-limited, but can be clinically significant in pregnant individuals (due to risk of uterine contractions and fetal distress) and in neurosyphilis or cardiovascular syphilis (due to risk of transient worsening symptoms).[2][3][7] Symptomatic management with antipyretics and monitoring is generally sufficient, though in pregnancy, obstetric support is essential.[7][10]

## 13. Prevention

### 13.1 Primary prevention: sexual health promotion and biomedical strategies

Primary prevention of syphilis focuses on reducing the risk of exposure and infection through sexual health promotion, behavioral interventions, and biomedical strategies. Consistent and correct condom use reduces the risk of transmission by limiting direct contact with infectious lesions, though it does not provide complete protection because lesions may occur in uncovered areas.[2][10][11] Sexual health education that promotes condom use, reduction in the number of partners, and awareness of STI symptoms, along with ready access to condoms, is a cornerstone of primary prevention.[10][11] Targeted interventions for key populations, such as MSM, sex workers, and persons who inject drugs, including community-based outreach, peer education, and STI clinics, are particularly important given their disproportionate burden of disease.[4][10][11]

Biomedical primary prevention has recently been augmented by post-exposure doxycycline prophylaxis (doxy-PEP) in high-risk MSM and transgender women. As described earlier, a randomized trial found that taking 200 mg doxycycline within 72 hours after condomless sex reduced the combined incidence of gonorrhea, chlamydia, and syphilis by about two-thirds compared with standard care, with relative risks for syphilis of 0.13 in the PrEP cohort and 0.23 in the HIV cohort, though confidence intervals were wide in the latter.[18] These findings support doxy-PEP as an effective strategy to reduce bacterial STI incidence, including syphilis, in selected high-risk populations, though concerns about antibiotic resistance and microbiome impacts necessitate careful public health evaluation.[18] Pre-exposure prophylaxis (PrEP) for HIV, while not directly preventing syphilis, influences sexual behavior patterns and STI epidemiology; integration of regular syphilis screening and treatment into PrEP programs is thus a critical prevention opportunity.[2][4][11]

A major gap in primary prevention remains the absence of a syphilis vaccine. However, as Liu et al. report, substantial progress has been made in vaccine development, focusing on OMPs and chimeric antigens that elicit protective opsonic antibodies and T-cell responses.[19] By identifying conserved, surface-exposed epitopes associated with protective immunity in animal models and incorporating them into structurally stable vaccine constructs, researchers hope to develop a subunit vaccine capable of near-complete protection.[19] “Given that *T. pallidum* clearance during infection is mediated by phagocytosis of opsonized pathogen cells by activated macrophages, the outer membrane proteins of the syphilis spirochete are regarded as primary targets for vaccine development efforts,” Liu et al. note, and highlight ongoing work on chimeric constructs combining Tp0751, TprC, and TprK epitopes.[19] If successful, such a vaccine could eventually transform syphilis prevention, particularly in key populations and in pregnancy.

### 13.2 Secondary prevention: screening and early detection

Secondary prevention aims to detect infection early, before symptoms or complications develop, and to treat promptly to prevent further transmission and progression. Routine serologic screening is recommended for pregnant individuals, persons with HIV, MSM, and others at increased risk, as well as in blood donors and other specific groups.[3][7][10][11] Universal prenatal screening at the first antenatal visit, with repeat testing in the third trimester and at delivery in high-risk settings, is a central strategy to prevent congenital syphilis.[7][10] The WHO and national guidelines emphasize that timely screening and adequate treatment in pregnancy can prevent the vast majority of adverse birth outcomes, but gaps in implementation remain a major challenge.[7][10]

Partner notification and contact tracing are key components of secondary prevention. The CDC guidelines recommend that sex partners of persons diagnosed with primary, secondary, or early latent syphilis be evaluated and treated presumptively if exposure occurred within defined time windows (e.g., 90 days before diagnosis), especially if follow-up is uncertain.[3] In some high-prevalence settings, health departments may recommend notification and presumptive treatment of sex partners of individuals with syphilis of unknown duration and high non-treponemal titers (>1:32), as such titers may indicate early infection; these partners are managed as if the index case had early syphilis.[3] Public health interventions that facilitate confidential partner services and linkage to testing and treatment are thus critical for interrupting transmission chains.

Screening programs extending beyond traditional STI clinics, such as in emergency departments, primary care, correctional facilities, and community-based organizations, can enhance early detection, particularly in underserved populations.[11] Integrating syphilis screening into HIV care and PrEP services is particularly important given the overlap in risk factors and the high prevalence of syphilis in persons with HIV and MSM.[2][4][11] Rapid point-of-care treponemal tests can facilitate screening in resource-limited settings or outreach contexts, although they must be linked to confirmatory algorithms and treatment capacity.[5][10]

### 13.3 Tertiary prevention: managing complications and disability

Tertiary prevention focuses on minimizing the impact of established disease, preventing further deterioration, and optimizing function in individuals with late complications such as neurosyphilis, cardiovascular syphilis, or congenital disability. In neurosyphilis, this includes not only antibiotic therapy but also neurologic rehabilitation, physical and occupational therapy to address gait disturbances, sensory deficits, and functional impairments, and psychosocial support for cognitive or psychiatric sequelae.[6][8] In cardiovascular syphilis, management of aortic aneurysms or valvular disease may require surgical or endovascular interventions in addition to medical therapy, and long-term cardiology follow-up is essential.[6] For individuals with congenital syphilis sequelae, multidisciplinary care including audiology, ophthalmology, developmental pediatrics, and educational support is crucial to maximize developmental potential and quality of life.[7][17]

### 13.4 Public health interventions and outbreak control

Syphilis control at the population level requires coordinated public health interventions combining case finding, treatment, and education. An evidence review of syphilis control interventions concluded that “syphilis can often be controlled by a combination of case finding, treatment, and education,” though few studies used high-quality methodologies or measured impact on incidence.[11] Case finding involves screening (widespread or targeted), partner tracing, and sometimes tracing social contacts, while education targets clinicians, at-risk populations, and the general public to promote testing, treatment, and support for control measures.[11] Treatment includes care for symptomatic individuals, those diagnosed via screening, sex partners, and sometimes all persons considered at risk in a particular area (e.g., mass treatment in outbreak settings).[11]

Programs must be adapted to local epidemiology and resources, and ongoing evaluation is essential to ensure that interventions are producing intended outcomes at reasonable cost.[9][10][11] Increases in syphilis incidence in many high-income countries over the past two decades indicate that traditional control strategies need to be reinvigorated and adapted to modern sexual networks, including online-based partner seeking and changing risk perceptions in the era of effective HIV therapy and PrEP.[2][4][11] Integration of syphilis control into broader sexual health and HIV prevention programs, harm-reduction services, and maternal and child health initiatives is likely to be the most efficient and effective approach.

## 14. Other Species and Natural Disease

Syphilis as defined here is strictly a human disease caused by *T. pallidum* subsp. *pallidum*, and there is no recognized natural animal reservoir or zoonotic transmission in the classical sense.[13] However, other treponemal infections occur in animals and humans, and experimental infections of laboratory animals have long been central to syphilis research. Nonvenereal treponematoses such as yaws (*T. pallidum* subsp. *pertenue*), endemic syphilis (bejel, *T. pallidum* subsp. *endemicum*), and pinta (*T. carateum*) share many pathogenic features with venereal syphilis, including chronic, multi-stage infection and immune evasion, but differ in modes of transmission and geographic distribution.[13][15] In animals, species-specific treponemes such as *Treponema paraluiscuniculi* cause rabbit syphilis (vent disease), a sexually transmitted infection of rabbits that is related but distinct from human syphilis and is not known to infect humans.

Experimental infections with *T. pallidum* in rabbits have historically been the primary model for studying syphilis pathogenesis and immune responses, as rabbits develop lesions resembling human primary chancres, followed by dissemination and systemic manifestations.[13][16] Such models have been instrumental in elucidating antigenic variation, immune evasion, and the effects of antibiotics and candidate vaccines.[13][16][19] More recently, murine models have been further characterized. Lu et al. infected C57BL/6 mice with *T. pallidum* and demonstrated systemic dissemination and tissue colonization without obvious macroscopic lesions, suggesting that mice can serve as models for asymptomatic or latent infection and for studying dissemination and host responses in a genetically tractable species.[20] They reported that “in all challenged animals, no mice showed macroscopic lesions at the inoculation site or any other site, although *T. pallidum* DNA was detected in different tissues by qPCR,” paralleling the stealthy clinical course seen in many human infections.[20]

Cross-species susceptibility is thus largely limited to experimental contexts, and syphilis is not considered zoonotic. Nonetheless, the comparative biology of treponemes across human and animal infections offers insights into conserved and divergent pathogenic mechanisms. For example, similarities in antigenic variation systems, OMP repertoires, and host immune responses across venereal and nonvenereal treponematoses inform vaccine design and may reveal common targets of protective immunity.[13][19] In addition, animal treponemal diseases have veterinary importance, though they are beyond the scope of this primarily human-focused review.

## 15. Model Organisms

Model organisms have been indispensable in syphilis research because of the constraints on human experimentation and the inability to culture *T. pallidum* in vitro using standard techniques. Rabbits have long been the primary mammalian model: intratesticular inoculation of rabbits with *T. pallidum* results in orchitis with high organism loads, which has been used both for propagation of the organism and for pathogenesis studies.[13][16] Intradermal inoculation produces chancre-like lesions that allow study of primary infection, immune responses, and antigenic variation in vivo.[13][16] Giacani et al. used rabbit models to demonstrate immune selection for TprK variants and to assess the contribution of *tprK* antigenic variation to virulence, by comparing infections with wild-type strains and strains with reduced donor cassette repertoires.[16] Rabbits have also been used extensively to evaluate candidate vaccines, including OMPs and chimeric antigens, in terms of protection against challenge, reduction in lesion development, and changes in bacterial burden.[19]

Murine models offer complementary advantages due to the availability of inbred strains and genetic manipulation tools (e.g., knockouts, transgenics), which permit detailed dissection of host immune pathways. Lu et al. characterized *T. pallidum* infection in C57BL/6 mice and showed that the organism disseminates widely to blood and multiple organs, including brain, within 24 hours of inoculation, yet mice show no overt clinical signs or macroscopic lesions.[20] This model mimics aspects of human asymptomatic and latent infection and provides a platform for studying host responses using murine immunologic reagents and genetic tools.[20] For example, models with specific immune deficiencies (e.g., TLR2 knockout, B-cell–deficient, or interferon-pathway–deficient mice) could be used to explore the roles of innate and adaptive pathways in controlling or failing to control treponemal infection, though specific studies are not detailed in the provided sources.

Other animals, such as nonhuman primates, have been used less extensively due to ethical and cost considerations, but may offer valuable insights into neurosyphilis and congenital infection in anatomically and immunologically closer systems to humans. In vitro models, including co-culture of *T. pallidum* with mammalian cells, have historically been limited by the organism’s fastidiousness, though recent work has shown that continuous in vitro propagation is possible under specialized conditions, opening new avenues for functional studies and high-throughput screening.[13] Cellular models using human endothelial cells, macrophages, dendritic cells, and microglia have been used to investigate interactions with treponemal components and to explore mechanisms such as autophagy blockade and complement interactions, although much of this work remains in early stages and often extrapolates from related spirochetes.[1][13]

The limitations of current models are important to acknowledge. No animal model fully recapitulates the entire spectrum of human syphilis, particularly late cardiovascular and parenchymal neurosyphilis, and differences in immune systems, lifespan, and infection routes complicate extrapolation.[13][20] Moreover, the inability to genetically manipulate *T. pallidum* has historically constrained mechanistic studies of specific virulence factors, although recent advances in treponemal genetic tools are beginning to open this area.[1][13][19] Nonetheless, rabbit and murine models remain indispensable for studying dissemination, immune responses, antigenic variation, and vaccine candidates, and will likely continue to inform clinical and translational advances.

## Conclusion

Syphilis, encoded in MONDO as MONDO:0005976, is a paradigmatic infectious disease in which the causal agent is a highly adapted bacterium, *Treponema pallidum* subsp. *pallidum*, rather than a human gene defect. It exemplifies the complex interplay between pathogen strategies—such as low surface antigen visibility, antigenic variation of TprK, and potential modulation of innate and autophagic pathways—and host immune responses that both contain infection and, when dysregulated or prolonged, mediate much of the tissue damage seen in late disease.[1][13][16] The disease’s clinical spectrum, spanning primary chancres, protean secondary eruptions, latent infection, and potentially devastating tertiary manifestations including neurosyphilis, cardiovascular syphilis, and gummatous disease, underscores its capacity to involve virtually every organ system and to masquerade as many other conditions.[2][6][8][14] Congenital syphilis, with its rising incidence and severe consequences for fetal and child health, adds a further dimension of urgency to control efforts.[7][10]

From an epidemiologic perspective, syphilis remains a major global burden, with nearly 50 million prevalent cases and millions of new infections annually, disproportionately affecting key populations such as MSM and pregnant individuals with inadequate access to care.[4][9][10] While DALY rates have declined somewhat, reflecting improved treatment and perhaps reduced severity, the stable prevalence over three decades and the resurgence in many regions highlight persistent gaps in prevention and control.[9][10][11] These gaps are not due to a lack of effective therapy—penicillin remains highly efficacious across stages—but rather to failures in timely diagnosis, treatment access, partner services, and structural determinants of sexual health.[2][3][7][11]

Diagnostic advances have refined, but not fundamentally altered, the central role of serology in syphilis detection. Treponemal and non-treponemal tests, applied via traditional or reverse sequence algorithms, remain the primary tools, supplemented by direct detection methods and CSF analysis in selected contexts.[3][5][8] Treatment paradigms centered on parenteral penicillin G have been reaffirmed, with recent randomized evidence showing that a single dose of benzathine penicillin G is noninferior to three doses in early syphilis, simplifying therapy and reducing patient burden.[12] However, challenges remain in managing penicillin-allergic patients, neurosyphilis, and congenital syphilis, and in interpreting complex serologic patterns such as serofast states and potential reinfections.[3][5][8]

Prevention strategies increasingly recognize the need to integrate behavioral, biomedical, and structural interventions. Sexual health promotion, condom distribution, and regular screening of high-risk populations remain foundational, while doxycycline post-exposure prophylaxis has emerged as a promising biomedical tool for reducing syphilis incidence among high-risk MSM and transgender women.[4][10][18] Perhaps the most exciting frontier is vaccine development, where structural vaccinology and comparative genomics have identified a suite of outer membrane protein candidates and chimeric constructs that show protective promise in animal models.[13][19] As Liu et al. conclude, “substantial progress has been made towards development of a syphilis vaccine,” though significant work remains to translate these advances into safe, effective human vaccines.[19]

In terms of pathophysiologic understanding, recent work has refined our view of *T. pallidum* as a “stealth pathogen” that persists not by complete immune invisibility but by minimizing antibody-accessible surface antigens, continually remodeling its antigenic profile, and exploiting tissue compartments and nuanced interactions with innate and adaptive immunity.[1][13] Animal models, particularly rabbits and C57BL/6 mice, continue to be invaluable in dissecting these mechanisms and in testing therapeutic and preventive interventions.[16][19][20] Advanced omics and single-cell technologies hold promise for future elucidation of host–pathogen interactions in neurosyphilis, congenital infection, and other complex manifestations.

For a disease as old and as thoroughly studied as syphilis, it is striking how much remains to be learned and how pressing the need is for improved control. Key research priorities include: defining correlates of protective immunity to inform vaccine design; elucidating the mechanisms and clinical relevance of proposed innate and autophagic evasion pathways; characterizing long-term neurodevelopmental outcomes in treated congenital syphilis; optimizing the use of doxy-PEP and other biomedical preventives while mitigating resistance risks; and improving implementation of existing screening and treatment guidelines, especially in low-resource and high-burden settings.[1][5][7][18][19] Addressing these priorities will require interdisciplinary efforts spanning microbiology, immunology, clinical medicine, epidemiology, behavioral science, and public health policy.

Ultimately, syphilis represents both a success story and an ongoing challenge. The availability of a simple, inexpensive, and highly effective cure in the form of penicillin should have relegated it to medical history, yet social, structural, and behavioral factors have allowed it to persist and even resurge. Understanding its disease characteristics in depth—from molecular mechanisms to clinical phenotypes and population dynamics—remains essential not only for individual patient care but also for designing and implementing the comprehensive strategies needed to finally bring this “great imitator” under sustained control.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 11 |
| Resolved | 9 |
| Unresolved (possible confabulation) | 2 |
| Unverifiable | 0 |
| References weighed for topical relevance | 9 |
| On topic | 4 |
| Off topic | 0 |

### Unresolved references

These identifiers did not resolve to a record and may be fabricated. A lookup that failed for transport reasons is indistinguishable from one that failed because the record does not exist, so spot-check before acting on them:

- `PMID:37018493` (1 mention) - Identifier did not resolve to a record
- `DOI:10.1056/NEJMoa2401802` (1 mention) - Identifier did not resolve to a record

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 1 |
| Resolved | 1 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 0 |

Every term resolved, and every label the report gave matched.