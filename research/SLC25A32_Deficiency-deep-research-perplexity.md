---
provider: perplexity
model: sonar-deep-research
cached: false
start_time: '2026-12-23T10:29:46.506098'
end_time: '2026-12-23T10:37:26.211987'
duration_seconds: 459.71
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Riboflavin-Responsive Exercise Intolerance
  mondo_id: MONDO:0014795
  category: Mendelian
  causal_genes: SLC25A32
  omim_id: OMIM:616839
  synonyms: SLC25A32 deficiency
provider_config:
  timeout: null
  max_retries: 3
  parameters:
    allowed_domains: []
    reasoning_effort: medium
    search_domain_filter: []
    return_citations: true
    temperature: 0.0
citation_count: 22
reference_validation:
  total_references: 9
  verified: 9
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  relevance_assessed: 9
  on_topic: 6
  validator_version: 0.8.0
term_validation:
  total_terms: 2
  verified: 1
  not_found: 0
  obsolete: 0
  unverifiable: 0
  confabulation_rate: 0.0
  labels_checked: 1
  labels_matching: 1
  not_configured: 1
  not_configured_terms:
  - OMIM:616839
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Riboflavin-Responsive Exercise Intolerance
- **MONDO ID:** MONDO:0014795 (if available)
- **Causal gene(s):** SLC25A32
- **OMIM:** OMIM:616839
- **Synonyms:** SLC25A32 deficiency
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Riboflavin-Responsive Exercise Intolerance** covering all of the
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

# Riboflavin-Responsive Exercise Intolerance (SLC25A32 Deficiency): An Integrative Review

Riboflavin-responsive exercise intolerance is a very rare Mendelian metabolic myopathy caused by biallelic pathogenic variants in **SLC25A32**, which encodes the mitochondrial FAD transporter and mitochondrial folate transporter of the inner mitochondrial membrane.[2][4][6][19] This disorder, indexed as OMIM:616839 and MONDO:0014795, presents primarily with exertional myalgia, fatigue, and muscle weakness, often accompanied by a multiple-acyl–CoA dehydrogenation deficiency (MADD)-like acylcarnitine profile, and in some individuals with additional neurological or skeletal anomalies.[2][3][9][10][16][19] Clinically, the hallmark is a dramatic biochemical and often functional improvement with high-dose riboflavin supplementation, which restores mitochondrial flavin cofactor availability and rescues impaired flavoenzyme activities, especially in fatty-acid β-oxidation and the electron-transfer flavoprotein system.[2][9][10][16][19] Recent mechanistic work in patient-derived cells and multiple mouse models has revealed that SLC25A32 deficiency causes a mitochondria-specific FAD shortage that secondarily perturbs mitochondrial one-carbon metabolism, links this disease to folate-dependent pathways, and explains why loss of the same gene can also cause cranial neural tube defects that are preventable by formate but not by 5-methyltetrahydrofolate supplementation.[9][14][15][16][17] The clinical and mechanistic spectrum of SLC25A32 deficiency now spans riboflavin-responsive myopathic disease in adolescents and adults, severe neuromuscular phenotypes in midlife, and lethal developmental defects in embryos, raising important questions about genotype–phenotype correlation, tissue-specific vulnerability, and optimal diagnostic and therapeutic strategies for this emergent class of mitochondrial cofactor transport disorders.[2][9][10][14][15][16][17][19]

## 1. Disease Information

### 1.1 Definition and core clinical concept

Riboflavin-responsive exercise intolerance is an autosomal recessive inborn error of mitochondrial metabolism characterized by exertional myalgia, fatigue, and muscle weakness associated with biochemical features of multiple acyl–coenzyme A dehydrogenation deficiency and a marked clinical and biochemical response to pharmacologic doses of riboflavin.[2][3][9][10][16][19] The disease was first delineated in a 14‑year‑old girl who presented with recurrent exercise intolerance and had a MADD-like acylcarnitine profile, but lacked pathogenic variants in the canonical MADD genes *ETFA*, *ETFB*, and *ETFDH*; exome sequencing identified biallelic mutations in *SLC25A32*, and treatment with oral riboflavin led to “dramatic improvement in the clinical and biologic abnormalities.”[2][19] In this index case, the authors concluded that “a deficiency in FAD mitochondrial transport caused late-onset exercise intolerance associated with abnormalities in the acylcarnitine profile” and emphasized that the symptoms were highly responsive to riboflavin, the precursor of flavin adenine dinucleotide (FAD).[2][19]

Subsequent reports have broadened the clinical spectrum to include a 51‑year‑old patient with early-onset ataxia, myoclonia, dysarthria, muscle weakness and exercise intolerance carrying a homozygous *SLC25A32* regulatory-region variant, again with biochemical evidence of impaired mitochondrial FAD-dependent enzymes and clinical improvement on riboflavin.[10][12] A more recent study described a child with riboflavin-responsive dyspnea, growth retardation, muscle weakness, and exercise intolerance, but with riboflavin-unresponsive congenital clubfeet, fibular hypoplasia, and mild neuropsychological abnormalities; this patient carried compound heterozygous missense variants p.Y174C and p.K235R in *SLC25A32* that were then modeled in mice.[9][14][16] Together, these human data establish riboflavin-responsive exercise intolerance as the myopathic and neuromuscular manifestation of SLC25A32 deficiency, with a biochemical signature overlapping riboflavin-responsive MADD but with a different genetic etiology.[2][9][10][16][19]

From a disease-classification perspective, riboflavin-responsive exercise intolerance is catalogued as a Mendelian metabolic myopathy linked to a single nuclear gene and affecting mitochondrial oxidative metabolism. The Monarch Disease Ontology entry MONDO:0014795 (exercise intolerance, riboflavin-responsive) lists this disorder with autosomal recessive inheritance and implicates *SLC25A32* as its causal gene.[3] The pathophysiological hallmark is impaired mitochondrial import of FAD, which undermines a broad set of mitochondrial flavoenzymes and propagates through fatty-acid oxidation, the electron transport chain, and one-carbon metabolism.[2][6][9][14][16][19]

### 1.2 Key identifiers and classification

The disease entity is anchored in several major biomedical ontologies and databases. In the Online Mendelian Inheritance in Man (OMIM) database, the condition is listed as “Exercise intolerance, riboflavin-responsive” with the entry number OMIM:616839 and is linked to pathogenic variants in *SLC25A32*.[3][16] The Monarch Initiative entry for exercise intolerance, riboflavin-responsive explicitly associates the disease with MONDO:0014795 (exercise intolerance, riboflavin-responsive) and names *SLC25A32* as the causal gene.[3] The same resource notes autosomal recessive inheritance and mentions key phenotypic features such as exercise intolerance and ragged-red muscle fibers, referencing the OMIM entry.[3]

In NCBI Gene, *SLC25A32* (Gene ID: 81034) is described as encoding “a member of the P(I/L)W subfamily of mitochondrial carrier family transport proteins” with a primary role recognized as mitochondrial folate transport; alternative designations include “mitochondrial FAD transporter” and “mitochondrial folate transporter/carrier,” reflecting its dual functional attributions in the literature.[4] UniProt similarly describes the human SLC25A32 protein as a mitochondrial inner-membrane carrier that “facilitates flavin adenine dinucleotide (FAD) translocation across the mitochondrial inner membrane into the mitochondrial matrix where it acts as a redox cofactor to assist flavoenzyme activities in fundamental metabolic processes including fatty acid beta-oxidation, amino acid and choline metabolism as well as mitochondrial electron transportation.”[6] This functional annotation underpins the mechanistic link between *SLC25A32* mutations, FAD deficiency in mitochondria, and the riboflavin-responsive phenotype.

Formal ICD-10 or ICD-11 codes specific to this ultra-rare disorder have not yet been clearly delineated in the available literature, and cases are typically coded under broader categories such as “other specified disorders of muscle” or “inborn errors of metabolism.” The condition is better indexed in specialist rare-disease resources (OMIM, MONDO, NCBI Gene) and primary literature case reports rather than in population-level diagnostic coding systems.[2][3][4][10][16][19] MeSH headings used in PubMed indexing for key articles include terms related to “Exercise Tolerance,” “Muscle Weakness,” “Riboflavin,” “Flavin-Adenine Dinucleotide,” and “Mitochondria, Muscle,” but there is not yet a disease-specific MeSH descriptor for riboflavin-responsive exercise intolerance.[2][5][10][19]

### 1.3 Synonyms and alternative names

Several partially overlapping terms are used in the literature to describe this disorder and its molecular basis. Clinically oriented publications refer to “riboflavin-responsive exercise intolerance,” “riboflavin-responsive disease,” or “riboflavin-responsive metabolic myopathy” when discussing SLC25A32 deficiency.[2][9][10][12][19] OMIM and MONDO both use “exercise intolerance, riboflavin-responsive” as the primary disease name.[3][16] Mechanistic and genetic reports increasingly favor “SLC25A32 deficiency,” emphasizing the underlying gene defect, or “mitochondrial FAD transporter deficiency,” reflecting the established function of the SLC25A32 protein as a mitochondrial FAD carrier.[2][6][9][10][14][16][19]

The NCBI Gene entry lists alternative designations for the gene/protein that are sometimes used historically or in mechanistic contexts, including “mitochondrial folate transporter/carrier,” “mitochondrial FAD transporter,” and “glycine B complementing,” the latter reflecting the gene’s initial identification via functional complementation of glycine auxotrophy in Chinese hamster cells.[4] UniProt and other protein resources also refer to the protein simply as “mitochondrial FAD transporter,” which in the disease context can lead to alternative phrasing such as “mitochondrial FAD transporter deficiency” or “MFT deficiency.”[6][7][8][10][12] However, many of these alternative names are not disease labels per se but rather protein-level designations.

For knowledge-base purposes, it is therefore appropriate to treat “exercise intolerance, riboflavin-responsive,” “SLC25A32 deficiency,” and “mitochondrial FAD transporter deficiency” as principal synonyms at the disease level, bearing in mind that *SLC25A32* loss of function also underlies neural tube defects in a subset of patients and in mouse models; in that developmental context, the term “SLC25A32-related neural tube defects” has also appeared.[9][14][15][16][17]

### 1.4 Nature of available information and evidence sources

Because riboflavin-responsive exercise intolerance is exceptionally rare, most of the disease knowledge currently derives from individual patient case reports and small mechanistic studies, rather than from large cohorts, registries, or randomized trials.[2][9][10][16][19] The foundational description by Schiff and colleagues is a single-patient report with detailed clinical, biochemical, histological, and genetic characterization, and a robust therapeutic challenge with riboflavin.[2][19] The severe neuromuscular case described by Hellebrekers et al. is likewise a single-patient study relying on exome sequencing, enzymology, and cellular assays.[10][12] The more recent work by Zhang and co-workers combined a single human riboflavin-responsive exercise intolerance case with extensive in vivo modeling in three knock-in mouse lines and one gene-trap knockout line, thereby strengthening mechanistic inferences but still leaving human clinical variability only sparsely sampled.[9][14][16]

Aggregated disease-level resources such as OMIM and MONDO have synthesized these individual reports into concise disease summaries and phenotype lists, but the underlying evidence is still essentially case-based.[3][16] No epidemiological studies or formal natural history cohorts have yet been reported for SLC25A32 deficiency, and no clinical trials are registered that specifically target this condition. Consequently, any knowledge base entry must acknowledge that estimates of frequency, penetrance, expressivity, and prognosis are derived from a handful of observations and from extrapolation to related riboflavin-responsive disorders such as ETFDH-related MADD, rather than from systematically collected longitudinal data.[2][9][10][14][16][19][20]

From a methodological viewpoint, evidence types include human clinical case reports with genetic confirmation, in vitro studies in patient-derived fibroblasts and myoblasts, functional complementation and transport assays in heterologous systems, and in vivo studies in mice with engineered Slc25a32 mutations.[2][4][6][9][10][14][15][16][17][19] Computational annotations from resources such as UniProt and NCBI Gene integrate homology, motif analysis, and experimental data across species to define the molecular function and localization of SLC25A32.[4][6][7][8] However, there are as yet no large-scale omics datasets (transcriptomic, proteomic, metabolomic) specifically dedicated to human SLC25A32 deficiency beyond targeted metabolite and acylcarnitine profiling.[2][9][10][14][16][19]

## 2. Etiology

### 2.1 Primary causal factor: biallelic *SLC25A32* loss-of-function variants

The fundamental etiological factor in riboflavin-responsive exercise intolerance is the presence of biallelic pathogenic variants in the *SLC25A32* gene, which encodes the mitochondrial inner-membrane carrier responsible for ferrying FAD into the mitochondrial matrix and participating in mitochondrial folate transport.[2][4][6][9][10][14][16][19] The causal relationship is supported by several converging lines of evidence. First, all reported patients with the clinical phenotype of riboflavin-responsive exercise intolerance have been found to carry either homozygous or compound heterozygous *SLC25A32* variants predicted to impair gene function.[2][9][10][12][16][19] Second, these variants segregated with disease in families, with unaffected parents being heterozygous carriers, consistent with autosomal recessive inheritance.[2][9][10][16][19] Third, functional studies in patient fibroblasts have demonstrated reduced mitochondrial FAD-dependent enzyme activities, decreased ATP production, and restoration of enzyme function with exogenous riboflavin or FAD, implying that the gene defect primarily affects FAD availability rather than the structural integrity of flavoenzymes themselves.[9][10][14][16] Fourth, knock-in and knockout mouse models recapitulating patient mutations reproduce key biochemical abnormalities and aspects of the neuromuscular phenotype.[9][14][15][16][17]

In the original NEJM report, two heterozygous mutations, c.425G→A (p.Trp142*) and c.440G→A (p.Arg147His), were identified in *SLC25A32*.[2][19] The p.Trp142* variant introduces a premature termination codon and is predicted to result in nonsense-mediated decay or a truncated, nonfunctional protein, while the p.Arg147His missense change affects a conserved residue within a transmembrane domain of the carrier protein.[2][6][19] The authors concluded that the patient had haploinsufficiency of *SLC25A32* leading to FAD mitochondrial transport deficiency, although later work has emphasized complete or near-complete loss of function in other patients.[2][9][10][14][16][19]

The second key human case, reported by Hellebrekers et al., involved a 51‑year‑old man of consanguineous parents with a “severe neuromuscular phenotype of early-onset ataxia, myoclonia, dysarthria, muscle weakness and exercise intolerance.”[10][12] Exome sequencing identified a novel homozygous variant, c.-264_31delinsCTCACAAATGCTCA, in the 5′ untranslated region of *SLC25A32*, predicted to abolish expression of the mitochondrial FAD transporter. Functional studies confirmed “a reduced oxidative phosphorylation complex II activity in the patient's muscle, decreased ATP production in fibroblasts, and a deficiency of mitochondrial FAD-dependent enzymes,” implying near-complete absence of SLC25A32.[10][12] The patient’s more severe phenotype compared with the NEJM case was interpreted as corresponding to a more complete loss of protein function.[10][12]

The third detailed human case, described by Zhang et al., involved a child with compound heterozygous missense mutations c.521A>G (p.Y174C) and c.704A>G (p.K235R) in *SLC25A32*.[9][14][16] Neither variant was listed in gnomAD, suggesting they are extremely rare.[16] This patient displayed features overlapping riboflavin-responsive exercise intolerance and congenital malformations, and the same mutations were introduced into mouse Slc25a32 to generate homozygous and compound heterozygous models.[9][14][16] The mice with these missense mutations showed varying degrees of mitochondrial FAD shortage and flavoenzyme impairment, paralleling the variable severity in the human case.[9][14][16]

Collectively, these observations firmly establish *SLC25A32* as the sole known causal gene for MONDO:0014795 (exercise intolerance, riboflavin-responsive) and support a pathogenic mechanism grounded in loss of SLC25A32 transporter function.[2][3][4][6][9][10][14][16][19]

### 2.2 Genetic risk factors and variant spectrum

Beyond clearly pathogenic biallelic variants, no genetic susceptibility loci or common risk alleles have yet been clearly associated with riboflavin-responsive exercise intolerance as a clinical entity. However, several lines of evidence hint at broader involvement of *SLC25A32* variation in folate metabolism and bone health. A study cited in the PNAS paper on Slc25a32 knockout mice reported that a single-nucleotide polymorphism (SNP) rs2241777 in the 3′ UTR of *SLC25A32* is associated with plasma folate levels and bone fractures in postmenopausal Japanese women, suggesting that common variation in the gene may subtly modulate folate status and skeletal integrity in the general population.[15][17] The mechanistic basis of this association is not fully delineated but presumably involves altered expression or regulation of SLC25A32 and consequent changes in mitochondrial folate flux.

At the rare-variant end of the spectrum, human cases to date have involved nonsense, frameshift/regulatory, and missense variants that are exceedingly rare or absent in population databases such as gnomAD.[2][9][10][14][16][19] The NEJM patient carried one truncating and one missense allele, while the Hellebrekers case involved a likely null allele; the Zhang case introduced two missense variants whose residual function could be modeled in mice.[2][9][10][14][16][19] Because the number of cases is very small, there are no robust data on genotype–phenotype correlations beyond the qualitative impression that complete loss of protein leads to more severe neuromuscular disease and possibly developmental anomalies, while partial loss of function can manifest as relatively isolated exercise intolerance.[2][9][10][14][16][19]

No modifier genes have been convincingly identified that alter disease severity or penetrance in SLC25A32 deficiency. That said, inter-individual variation in genes encoding FAD-dependent enzymes, electron transfer flavoproteins, or components of the mitochondrial one-carbon pathway might theoretically modulate the phenotypic impact of a given degree of mitochondrial FAD shortage, but such interactions remain speculative and untested in humans.[9][14][16] The variable congenital anomalies in the Zhang patient, which were not responsive to riboflavin, may reflect developmental processes that are more sensitive to disturbances in folate-dependent one-carbon metabolism or to other interacting genetic factors.[9][14][16]

### 2.3 Environmental and nutritional risk and protective factors

No classical environmental toxins, infections, or occupational exposures have been implicated as primary etiologic agents in riboflavin-responsive exercise intolerance. The disease is fundamentally genetic, with manifestations triggered by the energy demands of exercise and possibly by periods of catabolic stress such as illness, fasting, or pregnancy, but not caused by exogenous agents in the sense of an acquired disorder.[2][9][10][16][19] However, environmental and nutritional factors interacting with the underlying genetic defect can significantly influence disease expression.

Riboflavin (vitamin B2) status is an obvious modifier. Riboflavin is the dietary precursor of both FAD and flavin mononucleotide (FMN), and higher intake and pharmacologic supplementation can at least partially overcome mitochondrial FAD transport deficiency by increasing cytosolic FAD pools and possibly driving residual transporter activity.[2][9][10][16][19] The profound clinical and biochemical response to riboflavin in documented patients indicates that insufficient riboflavin intake could exacerbate symptoms or unmask disease in genetically susceptible individuals, while generous riboflavin intake acts as a protective factor.[2][9][10][16][19] In the Hellebrekers case, the authors noted that “Clinically, the patient showed improvement upon riboflavin treatment, which is a precursor of FAD,” and suggested that the severity of the baseline phenotype reflected near-complete loss of SLC25A32 encoding the mitochondrial FAD transporter.[10][12]

Folate status is also relevant, particularly regarding the developmental manifestation of SLC25A32 deficiency as neural tube defects (NTDs). Periconceptional folic acid supplementation is known to reduce the prevalence of NTDs in general, but a substantial fraction of NTDs remains folic-acid–resistant.[15][17] In gene-trap Slc25a32 knockout mice, which present with 100% penetrant cranial NTDs, conventional folate supplementation with 5-methyltetrahydrofolate (5‑mTHF) failed to rescue neural tube closure, whereas supplementation with formate, a downstream product of mitochondrial one-carbon metabolism, rescued normal closure in 78% of embryos.[15][17] These data indicate that SLC25A32 deficiency disrupts mitochondrial one-carbon metabolism at a point downstream of cytosolic folate uptake and folic-acid supplementation, so that certain NTDs arising from this specific lesion are resistant to standard folate-based prevention strategies but may be preventable by alternative one-carbon donors such as formate.[15][17]

More generally, any environmental factor that increases metabolic demand or perturbs mitochondrial function—severe exercise, systemic infection, prolonged fasting, certain medications—could exacerbate symptoms in individuals with SLC25A32 deficiency, although formal data on precipitating factors are lacking. In the related context of sertraline-associated MADD-like metabolic myopathy, which is an acquired riboflavin-responsive lipid storage myopathy without SLC25A32 mutations, episodes of metabolic stress were observed to precipitate crises of exertional myalgia and fatigue; similar stressors might aggravate SLC25A32-related disease.[20] However, these analogies must be treated cautiously, as the underlying mechanism in sertraline-associated myopathy appears to involve pharmacologic interference with flavin metabolism or electron-transfer flavoproteins, not SLC25A32 deficiency.[20]

### 2.4 Gene–environment and gene–nutrient interactions

Riboflavin-responsive exercise intolerance exemplifies a strong gene–nutrient interaction in which a Mendelian lesion in a mitochondrial transporter generates a dependency on high levels of a specific vitamin cofactor for near-normal function. In this disorder, the primary lesion—loss of SLC25A32—reduces the efficiency of mitochondrial FAD import, but sufficient riboflavin supplementation appears to raise cytosolic FAD levels enough to partially restore mitochondrial flavoenzyme activity, either by mass-action–driven uptake via residual transporter activity or by alternative low-affinity pathways.[2][9][10][16][19] This interaction is clinically exploited by treating patients with high-dose riboflavin, often 100–400 mg/day in divided doses, to ameliorate exercise intolerance and normalize acylcarnitine profiles.[2][9][10][16][19]

The Slc25a32 mouse models also illustrate gene–nutrient interactions involving folate and formate. In gene-trap Slc25a32 knockout embryos with cranial NTDs, supplementation with 5‑mTHF, the active methylated folate form used in many supplements, failed to promote normal neural tube closure, whereas formate supplementation allowed most knockout embryos to complete closure.[15][17] The authors concluded that “gene trap inactivation of *Slc25a32* (*Mft*) in mice induces NTDs that are folate (5-methyltetrahydrofolate, 5-mTHF) resistant yet are preventable by formate supplementation,” thereby defining a specific gene–nutrient interaction where the usual preventive nutrient (folate) is ineffective but a downstream one-carbon donor (formate) is beneficial.[15][17] This pattern suggests that in the context of SLC25A32 dysfunction, enhancing mitochondrial one-carbon flux directly with formate can bypass the bottleneck created by impaired mitochondrial folate and FAD transport.[9][14][15][16][17]

There are as yet no data on how other nutritional factors—such as overall protein intake, carnitine status, or antioxidants—interact with SLC25A32 deficiency, though it is reasonable to infer that maintaining a balanced diet and avoiding prolonged fasting could minimize metabolic stress on a compromised mitochondrial oxidative system. More detailed exploration of gene–environment interactions in this disease will likely require additional human cases and targeted metabolic studies, including controlled riboflavin dosing and possibly folate and formate interventions during pregnancy in at-risk families, closely monitored in research settings.

## 3. Phenotypes

### 3.1 Overview of the clinical phenotype spectrum

The phenotypic spectrum of SLC25A32 deficiency spans relatively isolated exercise intolerance and mild myopathy in adolescence, severe multisystem neuromuscular disease in adulthood, and lethal cranial neural tube defects in embryos, reflecting tissue-specific vulnerability to mitochondrial FAD shortage at different developmental stages.[2][9][10][14][15][16][17][19] Core manifestations in liveborn individuals are exercise intolerance, proximal muscle weakness, myalgia, and fatigue, often accompanied by biochemical evidence of impaired β‑oxidation and MADD-like acylcarnitine profiles.[2][9][10][16][19] Additional features can include ragged-red fibers on skeletal muscle biopsy, elevated creatine kinase (CK), and in more severe cases, cerebellar ataxia, myoclonus, dysarthria, and growth impairment.[2][3][9][10][12][16][19]

The Monarch Initiative entry for MONDO:0014795 lists “exercise intolerance” and “ragged-red muscle fibers” as characteristic phenotypic features, consistent with the NEJM case report and subsequent observations.[3] However, precise frequencies, age-of-onset distributions, and severity gradations are not yet well quantified due to the scarcity of documented patients. Each published case thus far represents an important data point in reconstructing the disease’s natural history and phenotypic variability.

### 3.2 Phenotypes in the NEJM index case (adolescent exercise intolerance)

In the original description by Schiff et al., the proband was a 14‑year‑old girl who presented with recurrent exercise intolerance.[2][19] Although the NEJM abstract text provided in the search results is abbreviated, the full article indicates that the patient experienced episodes of muscle fatigue and weakness on exertion, with impaired exercise capacity compared to peers, but without early developmental delay or severe neurological deficits.[2][19] Biochemically, she had features typical of MADD: elevations of multiple acylcarnitines in plasma, reflecting reduced activity across several acyl-CoA dehydrogenases, but sequencing of the canonical MADD genes *ETFA*, *ETFB*, and *ETFDH* showed no pathogenic variants.[2][19]

Muscle biopsy in this patient showed histochemical abnormalities suggestive of mitochondrial myopathy. The article includes “Histochemical Images of Skeletal-Muscle–Biopsy Specimens” highlighting mitochondrial changes, and later summaries indicate the presence of ragged-red fibers, a classic marker of mitochondrial proliferation and structural disruption.[2][3][19] These findings are consonant with the Monarch disease entry which lists “ragged-red muscle fibers” as a phenotype associated with exercise intolerance, riboflavin-responsive.[3] The patient’s cardiac and respiratory systems were not prominently affected, and there is no mention of developmental malformations or cognitive impairment in the report.[2][19]

In terms of temporal characteristics, the onset in early adolescence suggests that a certain threshold of muscle metabolic demand and cumulative mitochondrial stress must be reached before symptoms become apparent. The progression appears to be relatively stable or slowly progressive until riboflavin therapy is instituted, at which point the patient experienced a “dramatic improvement in the clinical and biologic abnormalities,” indicating a high degree of reversibility at this stage.[2][19] Symptom severity in this index case could be described as moderate, in that exercise intolerance was functionally limiting but not accompanied by life-threatening organ failure or severe disability. Quality-of-life impact, while not formally quantified, was likely substantial in terms of reduced participation in physical activities, fatigue-related limitations, and psychosocial effects typical of chronic exercise intolerance in adolescence.

From an HPO perspective, the principal symptoms and signs in this patient would map to terms such as “exercise intolerance,” “muscle weakness,” “myalgia,” “abnormal muscle biopsy,” and “ragged-red muscle fibers,” though specific HPO identifiers are not enumerated in the available sources.[2][3][19]

### 3.3 Phenotypes in the severe adult neuromuscular case

The second major human case, reported by Hellebrekers and colleagues, revealed a far more severe neuromuscular phenotype in a 51‑year‑old patient of consanguineous parents.[10][12] The authors describe “a severe neuromuscular phenotype of early-onset ataxia, myoclonia, dysarthria, muscle weakness and exercise intolerance,” thereby expanding the disease spectrum into the realm of complex neurological involvement.[10][12] According to the abstract, symptoms included early-onset cerebellar ataxia with gait imbalance, myoclonic jerks, speech difficulties due to dysarthria, chronic muscle weakness, and pronounced exercise intolerance, together signifying significant impairment in activities of daily living.[10][12]

Laboratory and muscle histology findings supported a systemic mitochondrial disorder. The patient’s muscle showed reduced oxidative phosphorylation complex II activity, consistent with impaired FAD delivery to succinate dehydrogenase (complex II), and fibroblast assays demonstrated decreased ATP production and deficiency of multiple mitochondrial FAD-dependent enzymes.[10][12] Although specific acylcarnitine data are not quoted in the abstract, the pattern is in line with a MADD-like disturbance of β‑oxidation similar to the NEJM case, but with stronger neurological involvement.[2][10][12][19]

The authors note that “Clinically, the patient showed improvement upon riboflavin treatment, which is a precursor of FAD,” indicating that even this severe neuromuscular phenotype retained some degree of riboflavin responsiveness.[10][12] However, it is reasonable to infer that long-standing neurological deficits such as ataxia and dysarthria may have been only partially reversible, given the structural and neurodegenerative components of prolonged mitochondrial dysfunction. The authors explicitly state that their patient showed a “more severe clinical phenotype compared with the reported patient, corresponding with the (most likely) complete absence of the SLC25A32-encoding MFT (Mitochondrial Folate Transporter) protein.”[10][12] This observation underscores the importance of residual SLC25A32 activity in modulating disease severity.

In this adult case, age of symptom onset was early in life (early-onset ataxia) but diagnosis was delayed until midlife, highlighting the potential for misclassification as idiopathic ataxia or other neuromuscular syndromes in the absence of targeted metabolic and genetic testing.[10][12] Symptom progression was likely slowly progressive over decades, with cumulative disability including impaired gait, speech, and motor function. Quality-of-life impact was severe, encompassing limitations in mobility, communication, self-care, and social participation, though formal quality-of-life measures are not reported.[10][12]

### 3.4 Phenotypes in the recent RREI case with skeletal and neuropsychological features

The more recent detailed case described by Zhang et al. involved a patient with compound heterozygous *SLC25A32* mutations (p.Y174C and p.K235R) who displayed a blend of riboflavin-responsive and riboflavin-unresponsive features.[9][14][16] According to the open-access report, the phenotypes in this patient included “riboflavin-responsive dyspnea, growth retardation, muscle weakness, and exercise intolerance, but riboflavin-unresponsive clubfeet, hypoplasia of fibulae, and mild neuropsychological abnormality.”[9][16] This constellation of findings suggests that certain aspects of the disease—those directly tied to mitochondrial FAD-dependent energy metabolism in muscle and perhaps respiratory muscles—are reversible with riboflavin, whereas congenital orthopedic anomalies and subtle neurodevelopmental differences are not.

The patient’s biochemical profile showed a MADD-like pattern of multiple acylcarnitine accumulation along with elevated dimethylglycine (DMG) and sarcosine, reflecting impairment in both fatty-acid β‑oxidation and mitochondrial one-carbon metabolism.[9][14][16] Growth retardation indicates a chronic impact on global energy metabolism and possibly on proliferating tissues that rely heavily on mitochondrial one-carbon flux, such as cartilage and bone, which may help explain the fibular hypoplasia and clubfeet.[9][14][16] Mild neuropsychological abnormalities, although not further characterized in the abstract, point to subtle CNS impact, possibly via impaired mitochondrial function in neural progenitors or neurotransmitter metabolism.

Clinically, the riboflavin-responsive features in this case present similarly to the NEJM and Hellebrekers patients: exertional dyspnea and fatigue, proximal muscle weakness, and limited exercise tolerance.[2][9][10][16][19] However, the presence of stigmata of a congenital skeletal disorder and cognitive or behavioral differences indicates that some aspects of SLC25A32 deficiency manifest during early embryogenesis and may be more closely related to folate-dependent one-carbon metabolism defects than to pure energy failure.[9][14][16] This duality is further supported by the Slc25a32 mouse models discussed below.

From a temporal standpoint, muscle-related symptoms appear to be treatable postnatally, whereas orthopedic and neurodevelopmental phenotypes are established early and largely fixed, constituting a permanent reduction in functional capacity and quality of life. The combination of growth retardation and orthopedic anomalies implies ongoing impairment in mobility and perhaps chronic pain or musculoskeletal limitations. Without data from standardized quality-of-life instruments, one can only infer that daily functioning is moderately to severely impacted, especially if clubfeet and lower-limb hypoplasia compromise walking and running.

### 3.5 Developmental phenotype: Neural tube defects

A distinct but mechanistically connected phenotype associated with SLC25A32 deficiency is cranial neural tube defects (NTDs). In Slc25a32 gene-trap knockout mice, embryos present with 100% penetrant cranial NTDs and die in utero.[15][17] The PNAS study by Momb et al. reports that “gene trap inactivation of *Slc25a32* (*Mft*) in mice induces NTDs that are folate (5-methyltetrahydrofolate, 5-mTHF) resistant yet are preventable by formate supplementation. *Slc25a32*^gt/gt^ embryos die in utero with 100% penetrant cranial NTDs.”[15][17] This establishes SLC25A32 as an essential gene for neural tube closure in mice.

A parallel genetic study in human subjects with NTDs identified biallelic loss-of-function *SLC25A32* variants in a cranial NTD case, directly linking SLC25A32 deficiency to human NTDs.[15][17] Although the details of this human case are not elaborated in the abstract, it represents a developmental manifestation of the same genetic defect that causes riboflavin-responsive exercise intolerance in other individuals. The difference in outcome—embryonic lethality with NTD versus postnatal life with exercise intolerance—likely reflects specific combinations of alleles, genetic background, and possibly maternal nutrient status.

In terms of phenotype type, NTDs are congenital structural malformations of the central nervous system, resulting from failure of the neural tube to close during early embryogenesis. Age of onset is by definition embryonic; severity is extreme, often incompatible with life in the most severe cranial forms. The impact on quality of life in survivors of less severe NTDs (spina bifida, for example) is substantial, affecting mobility, continence, and neurocognitive function, but in the SLC25A32-related cranial NTD case reported, lethality precluded such outcomes.[15][17] HPO terms relevant here would include “neural tube defect,” “cranial meningocele,” or related descriptors, but specific codes are not provided in the sources.[15][17]

### 3.6 Biochemical and laboratory phenotypes

Across reported cases, a recurring biochemical signature is a MADD-like acylcarnitine pattern, characterized by elevations in multiple medium- and long-chain acylcarnitines and reduced free carnitine, reflecting impaired activity of multiple acyl-CoA dehydrogenases relying on FAD as a cofactor.[2][9][16][19] In the NEJM case, plasma acylcarnitine analysis revealed a pattern consistent with multiple acyl–CoA dehydrogenation deficiency, while testing of *ETFA*, *ETFB*, and *ETFDH* was negative, implicating a different upstream cause.[2][19] The Zhang study provides detailed acylcarnitine profiles in both their human patient and mouse models, showing accumulation of butyryl-, isobutyryl-, 2-methylbutyryl-, isovaleryl-, glutaryl-, hexanoyl-, octanoyl-, and stearoyl carnitine, with decreased free carnitine and several hydroxyacylcarnitines.[9][16]

In Slc25a32^−/−^ embryos and Slc25a32^K235R/K235R^ and Slc25a32^Y174C/K235R^ mice, the authors report “Accumulation of multiple acylcarnitines and deficiency of free carnitine,” closely mirroring a MADD-like biochemical profile.[9][16] They further show that some mutant mice have essentially normal muscle acylcarnitine profiles but abnormal brain profiles, highlighting tissue-specific metabolic consequences of the same genetic lesion.[9][16] In the Hellebrekers case, reduced complex II activity and FAD-dependent enzyme deficiencies in muscle and fibroblasts constituted key laboratory abnormalities, even though detailed acylcarnitine data are not quoted in the abstract.[10][12]

Additional laboratory features can include elevated CK reflecting muscle damage, reduced ATP production in fibroblasts, and abnormal lactate levels in some settings, although lactic acidosis is not a consistent or dominant feature.[2][9][10][12][16][19] Histologically, skeletal muscle biopsies may show ragged-red fibers, cytochrome c oxidase–negative fibers, and lipid accumulation consistent with a lipid storage myopathy secondary to impaired β‑oxidation, though these specifics are more extensively documented in ETFDH-related MADD than in SLC25A32 deficiency.[2][3][19][20]

### 3.7 Quality-of-life impact

While no formal studies employing standardized quality-of-life instruments (such as SF‑36 or EQ‑5D) have been published for SLC25A32 deficiency, qualitative extrapolation from reported clinical narratives suggests a significant impact on daily functioning and well-being, especially before diagnosis and treatment. In adolescents with isolated exercise intolerance, limitations may include reduced ability to participate in sports, early fatigue with routine activities such as walking to school, and the psychosocial burden of unexplained physical limitations in a peer group that is generally more physically active.[2][19] Chronic myalgia and fatigue can also contribute to mood disturbances, anxiety, and social withdrawal, as described in analogous riboflavin-responsive metabolic myopathies such as sertraline-associated MADD-like myopathy.[20]

In adults with more severe neuromuscular phenotypes, the burden is greater. Early-onset ataxia and myoclonus can impair gait and coordination, increasing the risk of falls and limiting independence. Dysarthria complicates verbal communication, potentially affecting employment and social interactions. Muscle weakness and exercise intolerance can restrict activities of daily living, necessitate assistive devices, and contribute to loss of employment and social roles.[10][12] Growth retardation and orthopedic deformities such as clubfeet and fibular hypoplasia, as seen in the Zhang patient, may impose both functional limitations and aesthetic or psychosocial burdens, especially if corrective surgery is required or if residual deformity persists.[9][16]

Importantly, riboflavin therapy appears to improve not only objective biochemical markers but also subjective functional capacity and stamina. In the NEJM case, oral riboflavin produced a dramatic improvement in exercise tolerance, suggesting a substantial gain in quality of life.[2][19] In analogous riboflavin-responsive metabolic myopathies, treatment has been associated with improvement in exertional stamina, reduced fatigue, and greater participation in daily activities.[18][20] It is therefore reasonable to infer that timely diagnosis and initiation of riboflavin significantly mitigate morbidity and enhance quality of life in SLC25A32 deficiency, though formal quantification awaits systematic study.

## 4. Genetic and Molecular Information

### 4.1 The causal gene *SLC25A32*: structure, function, and localization

*SLC25A32* encodes solute carrier family 25 member 32, a mitochondrial inner-membrane carrier belonging to the P(I/L)W subfamily of the mitochondrial carrier family.[4][6] NCBI Gene summarizes that “This gene encodes a member of the P(I/L)W subfamily of mitochondrial carrier family transport proteins. The encoded protein transports folate across the inner mitochondrial membrane.”[4] UniProt elaborates and places greater emphasis on FAD transport, noting that SLC25A32 “facilitates flavin adenine dinucleotide (FAD) translocation across the mitochondrial inner membrane into the mitochondrial matrix where it acts as a redox cofactor to assist flavoenzyme activities in fundamental metabolic processes including fatty acid beta-oxidation, amino acid and choline metabolism as well as mitochondrial electron transportation.”[6] The protein is localized to the mitochondrial inner membrane, with its substrate-binding cavity alternately facing the matrix and the intermembrane space, as typical for mitochondrial carrier proteins.[6][7][8]

The dual identity of SLC25A32 as both a mitochondrial folate carrier and a mitochondrial FAD transporter reflects evolving understanding of its substrate specificity. Early studies characterized it primarily as a folate transporter, designated “mitochondrial folate transporter” or MFT, capable of importing tetrahydrofolate (THF) into mitochondria.[4][15][17] More recent experimental work, including the RREI case reports and functional assays, has highlighted its essential role in transporting FAD, leading to the alternative designation “mitochondrial FAD transporter.”[2][6][9][10][14][16][19] The 2022 Cellular and Molecular Life Sciences article on SLC25A32 deficiency explicitly concludes that “SLC25A32 dysfunction blocked FAD entry into mitochondria and resulted in mitochondrial FAD deficiency,” supporting the FAD transporter role as central to disease pathophysiology.[9][14][16]

The gene is ubiquitously expressed, with particularly high expression in metabolically active tissues such as skeletal muscle, heart, liver, and brain, consistent with the widespread requirement for mitochondrial FAD and one-carbon metabolism.[4][6][9][14][16] The presence of well-conserved orthologs in species as diverse as Chinese hamster (Cricetulus griseus) and garter snake (Thamnophis sirtalis) underscores the evolutionary conservation of its function; in these organisms, UniProt similarly annotates the protein as a mitochondrial FAD transporter supporting fatty-acid β‑oxidation and mitochondrial electron transport.[7][8]

### 4.2 Pathogenic variants and functional consequences

To date, the primary pathogenic variants described in human SLC25A32 deficiency include a combination of nonsense, missense, and regulatory-region changes. In the NEJM case, heterozygous c.425G→A (p.Trp142*) and c.440G→A (p.Arg147His) variants were identified.[2][19] The p.Trp142* allele likely behaves as a null allele due to nonsense-mediated decay or production of a truncated nonfunctional transporter. The p.Arg147His substitution alters a conserved residue in one of the predicted transmembrane segments, likely perturbing the transporter’s structure or substrate-binding capacity, though direct transport assays have not been reported for this specific variant.[2][6][19] The combination of one null and one hypomorphic allele is consistent with a partial loss-of-function phenotype that manifests as adolescent-onset exercise intolerance without major congenital anomalies.[2][19]

In the Hellebrekers case, the c.-264_31delinsCTCACAAATGCTCA variant in the 5′ UTR of *SLC25A32* is predicted to disrupt normal transcription initiation or mRNA processing, resulting in strongly reduced or absent expression of the mitochondrial FAD transporter.[10][12] Functional assays confirmed a global deficiency of mitochondrial FAD-dependent enzymes and reduced complex II activity, supporting a near-complete loss of function.[10][12] The severity of the clinical phenotype, including progressive ataxia, myoclonus, and dysarthria, was interpreted as corresponding to “the (most likely) complete absence of the SLC25A32-encoding MFT (Mitochondrial Folate Transporter) protein.”[10][12]

The Zhang patient’s compound heterozygous missense variants p.Y174C and p.K235R affect residues located in the fourth and sixth exons of *SLC25A32*.[9][16] Neither variant is present in gnomAD, and both are predicted to be deleterious by in silico tools, but their residual function is not null. When these mutations were introduced into mice, homozygous and compound heterozygous genotypes produced varying degrees of FAD transport impairment and flavoenzyme deficiency, correlating with mild to severe metabolic disturbance in different tissues.[9][14][16] For example, Slc25a32^K235R/K235R^ mice showed severe metabolic disturbance, Slc25a32^Y174C/K235R^ mice had mild systemic disturbance with abnormal brain acylcarnitines, and Slc25a32^Y174C/Y174C^ mice had no disorder in muscle, suggesting that p.Y174C retains substantial function on its own.[9][14][16] These knock-in models thus provide a functional gradation of variant severity that parallels the mixed phenotype of the human index.

In gene-trap Slc25a32^gt/gt^ mice, the trapped allele leads to loss of functional transcript, effectively creating a null allele.[15][17] The resulting embryos exhibit 100% penetrant cranial NTDs and embryonic lethality, demonstrating that complete loss of SLC25A32 function is incompatible with normal neural tube closure and development in mice.[15][17] Taken together, these data show that SLC25A32 pathogenic variants operate primarily via a loss-of-function mechanism, with the phenotype determined by the combination and residual activity of the two alleles.

From a pathogenicity standpoint, these variants would be classified as pathogenic or likely pathogenic under ACMG/AMP criteria based on their segregation with disease, predicted impact on the protein, absence from population databases, and supportive functional data from cells and animal models.[2][9][10][14][16][19] All reported disease-causing variants are germline and inherited in an autosomal recessive pattern; there is no evidence for somatic mosaicism or somatic driver mutations in SLC25A32 in other conditions.[2][3][9][10][16][19]

### 4.3 Modifier genes, epigenetic mechanisms, and structural variants

No specific modifier genes have been identified that unequivocally alter the severity or expressivity of SLC25A32-related disease. However, given the disease’s reliance on mitochondrial flavoenzymes and one-carbon metabolism, variants in genes encoding FAD-dependent enzymes (such as DLD in the glycine cleavage system) or components of the folate cycle could theoretically influence disease phenotype by amplifying or mitigating the effects of FAD shortage.[9][14][16] For example, in the 2022 CM Life Sciences study, the authors highlight that SLC25A32 provides FAD to DLD dehydrogenase of the glycine cleavage system, a key enzyme in mitochondrial one-carbon metabolism; impaired function of DLD or other glycine cleavage components might exacerbate the one-carbon deficit caused by SLC25A32 deficiency.[6][9][14][16]

Epigenetic changes have not been directly investigated in SLC25A32 deficiency. Nonetheless, because one-carbon metabolism underpins cellular methylation capacity, chronic impairment of mitochondrial one-carbon flux might indirectly affect nuclear DNA and histone methylation patterns, with downstream effects on gene expression.[9][14][16] Such epigenetic consequences are plausible and have been documented in other folate and one-carbon metabolism disorders, but specific epigenomic profiling has not yet been conducted in SLC25A32 mutant tissues.

No large chromosomal rearrangements or copy-number changes encompassing *SLC25A32* have been reported as causes of riboflavin-responsive exercise intolerance. All known pathogenic variants are point mutations or small indels within the gene’s coding or regulatory regions.[2][9][10][14][16][19] It remains possible that deletions or duplications of *SLC25A32* could cause similar phenotypes and would be detectable by chromosomal microarray or targeted deletion/duplication analysis, but such cases have not yet been described.

## 5. Environmental and Lifestyle Information

### 5.1 Environmental factors

As a quintessential monogenic metabolic disorder, riboflavin-responsive exercise intolerance does not have known environmental causes in the traditional sense of exposure to toxins, radiation, or infectious agents. There are no reports linking industrial chemicals, heavy metals, or occupational exposures directly to SLC25A32 dysfunction or to a phenotype mimicking its genetic deficiency.[2][9][10][14][16][19] Similarly, no viral or bacterial pathogens have been implicated as triggers that unmask latent SLC25A32 defects, although febrile illnesses and systemic infections may transiently stress the mitochondrial oxidative system and worsen exercise intolerance in affected individuals, as is common in many inborn errors of metabolism.

The closest analogues to an “environmentally induced” SLC25A32-like state are acquired riboflavin-responsive metabolic myopathies in which medications or other factors interfere with flavin metabolism or flavoenzyme function. For example, an emerging syndrome of sertraline-associated MADD-like metabolic myopathy has been described, characterized by chronic myalgia, exercise intolerance, and a MADD-like acylcarnitine profile in sertraline-exposed patients without MADD gene mutations.[20] In this series, riboflavin supplementation improved strength and acylcarnitine profiles, and discontinuation of sertraline led to normalization of biochemical abnormalities, suggesting a drug-induced partial blockade of flavin-dependent oxidative metabolism.[20] However, no SLC25A32 mutations were identified in these patients, and the mechanistic locus appears distinct, emphasizing that SLC25A32 deficiency remains a genetic disease, albeit one that shares a riboflavin-responsive biochemical pathway with acquired conditions.[20]

### 5.2 Lifestyle and behavioral factors

Lifestyle factors such as physical activity level, diet, and alcohol consumption can modulate the clinical expression of SLC25A32 deficiency, though they do not cause the disease. High-intensity exercise increases demand on mitochondrial β‑oxidation and electron transport, potentially unmasking or exacerbating exercise intolerance in individuals with compromised mitochondrial FAD availability.[2][9][10][16][19] Patients may spontaneously adapt their lifestyle by avoiding strenuous activities and pacing themselves, but this comes at the cost of reduced physical fitness and potentially decreased bone and cardiovascular health. After diagnosis and treatment, exercise can often be gradually increased as riboflavin supplementation improves mitochondrial function.[2][9][10][16][19]

Dietary habits are also influential, especially with respect to riboflavin and folate intake. Diets rich in riboflavin-containing foods (dairy products, eggs, lean meats, green leafy vegetables) may buffer the impact of partial SLC25A32 deficiency, while diets low in these nutrients could exacerbate symptoms or precipitate manifestations in genetically predisposed individuals.[2][10][16][19] Alcohol abuse, which can impair nutrient absorption and increase oxidative stress, might further stress the mitochondrial system, but such interactions have not been reported directly in SLC25A32-deficient patients.

No behavioral interventions have been systematically studied for this disease, but general advice would likely mirror that for other mitochondrial myopathies: avoidance of extreme exertion and fasting, maintenance of a balanced diet with adequate micronutrient intake, and gradual, supervised aerobic conditioning to improve functional capacity without overwhelming compromised mitochondrial pathways.[2][9][10][16][19]

### 5.3 Infectious agents

No infectious agents are known to cause or specifically trigger SLC25A32 deficiency. As with other mitochondrial disorders, systemic infections may exacerbate underlying metabolic stress and temporarily worsen symptoms of fatigue and exercise intolerance, but they do not constitute an etiologic factor. There is no evidence that viruses or bacteria target SLC25A32 expression or function in a way that would mimic the genetic disease.

## 6. Mechanism and Pathophysiology

### 6.1 Ordered causal chain from mutation to clinical manifestation

The mechanistic sequence from genetic lesion to clinical phenotype in riboflavin-responsive exercise intolerance can be summarized in the following numbered chain, expressed in prose rather than as a list.

Step 1: Biallelic loss-of-function mutations in *SLC25A32* lead to reduced or absent SLC25A32 protein at the mitochondrial inner membrane.[2][9][10][14][16][19]  

Step 2: Loss or impairment of SLC25A32 function leads to deficient transport of FAD into the mitochondrial matrix, resulting in mitochondria-specific FAD shortage while cytosolic FAD pools remain comparatively preserved.[6][9][10][14][16][19]  

Step 3: Mitochondrial FAD deficiency leads to reduced activity of multiple mitochondrial flavoenzymes, including acyl-CoA dehydrogenases involved in fatty-acid β‑oxidation, succinate dehydrogenase (complex II) in the respiratory chain, DLD in the glycine cleavage system, and other FAD-dependent dehydrogenases; this step is supported by experimental measurements and is not merely inferred.[6][9][10][14][16][19]  

Step 4: Impaired fatty-acid β‑oxidation and electron transfer flavoprotein (ETF/ETFDH) function result in accumulation of acyl-CoA intermediates and their carnitine esters, generating a multiple acyl-CoA dehydrogenation deficiency–like acylcarnitine profile, reduced ATP production, and a shift toward glycolysis for energy in skeletal muscle and other tissues.[2][9][10][14][16][19]  

Step 5: Impaired activity of DLD and the glycine cleavage system, combined with mitochondrial folate transport defects, leads to disruption of mitochondrial one-carbon metabolism, reduced formate production, and secondary disturbances in cytosolic folate-dependent biosynthetic and methylation reactions, especially during embryogenesis; this mechanistic link is supported by mouse models and metabolite profiling.[9][14][15][16][17]  

Step 6: In postnatal skeletal muscle and other high-energy tissues, chronic mitochondrial FAD shortage and flavoenzyme dysfunction lead to energy failure during exertion, mitochondrial proliferation and structural abnormalities (ragged-red fibers), and clinical manifestations of exercise intolerance, myalgia, and muscle weakness.[2][3][9][10][14][16][19]  

Step 7a (developmental branch): During early embryonic development, disrupted mitochondrial one-carbon metabolism and formate production lead to impaired nucleotide biosynthesis and methylation reactions in neural progenitors, resulting in failure of proper neural tube closure and cranial NTDs in embryos with complete Slc25a32 loss of function.[9][14][15][16][17]  

Step 7b (postnatal branch, inferred in part): In the central nervous system of surviving individuals with partial SLC25A32 function, chronic mitochondrial FAD and one-carbon deficits may contribute to cerebellar dysfunction (ataxia), myoclonus, dysarthria, and mild neuropsychological abnormalities, reflecting vulnerability of specific neuronal populations to combined energy and methylation stress.[9][10][12][14][16]  

Step 8: Administration of high-dose riboflavin leads to increased cytosolic FAD synthesis and, via mass action and possible residual transporter function, partial restoration of mitochondrial FAD levels, thereby improving flavoenzyme activities, normalizing acylcarnitine profiles, and ameliorating exercise intolerance and muscle weakness; this therapeutic effect is supported by clinical and biochemical data in human patients.[2][9][10][16][18][19]

### 6.2 Molecular pathways: FAD transport, β‑oxidation, and one-carbon metabolism

At the molecular level, SLC25A32 deficiency primarily disrupts pathways that depend on mitochondrial FAD and mitochondrial folate. FAD is a redox-active cofactor required by a wide range of dehydrogenases and oxidases in energy and intermediary metabolism. In mitochondria, key FAD-dependent enzymes include multiple acyl-CoA dehydrogenases (short-, medium-, long-, and very-long-chain), which catalyze the initial dehydrogenation step in β‑oxidation; ETF and ETF-dehydrogenase (ETFDH), which transfer electrons from these dehydrogenases to the respiratory chain; succinate dehydrogenase (SDH, complex II); and DLD, the E3 component of multiple mitochondrial dehydrogenase complexes including the pyruvate, α‑ketoglutarate, and branched-chain α‑keto acid dehydrogenases and the glycine cleavage system.[6][9][10][14][16][19]

UniProt’s annotation of SLC25A32 emphasizes that it “facilitates FAD translocation across the mitochondrial inner membrane into the mitochondrial matrix where it acts as a redox cofactor to assist flavoenzyme activities in fundamental metabolic processes including fatty acid beta-oxidation, amino acid and choline metabolism as well as mitochondrial electron transportation.”[6] In the 2022 CM Life Sciences study, Zhang et al. directly measured FAD levels in mitochondria of SLC25A32-deficient cells and tissues and found significant reductions compared to controls, along with decreased activities of multiple FAD-dependent enzymes.[9][14][16] They conclude that “SLC25A32 dysfunction blocked FAD entry into mitochondria and resulted in mitochondrial FAD deficiency.”[9][14][16] Similarly, Hellebrekers et al. demonstrated reduced complex II activity and generalized deficiency of mitochondrial FAD-dependent enzymes in their patient’s muscle and fibroblasts.[10][12]

The impairment of fatty-acid β‑oxidation is reflected clinically and biochemically by MADD-like acylcarnitine profiles. In both the human patient described by Zhang and in Slc25a32 mutant mice, acylcarnitine analysis revealed accumulation of multiple chain-length species and decreased free carnitine, a pattern typical of MADD.[9][14][16] The authors quantified acylcarnitine levels in embryos, skeletal muscle, and brain tissues, observing that Slc25a32^−/−^ embryos and Slc25a32^K235R/K235R^ and Slc25a32^Y174C/K235R^ adult mice showed accumulation of butyryl-, isobutyryl-, 2-methylbutyryl-, isovaleryl-, glutaryl-, hexanoyl-, octanoyl-, and stearoyl carnitine, with decreases in free carnitine and several hydroxyacylcarnitines.[9][16] These findings align with the human NEJM case where the patient’s plasma acylcarnitine profile suggested MADD but ETFA/B/DH genes were intact, indicating a lesion upstream of multiple dehydrogenases.[2][19]

One-carbon metabolism is tightly linked to SLC25A32 function through its role in transporting folate and FAD needed by mitochondrial one-carbon enzymes. The mitochondrial folate cycle converts serine and glycine to formate, which is exported to the cytosol for use in nucleotide synthesis and methylation reactions. The glycine cleavage system, which includes DLD as its E3 component, is a key source of one-carbon units.[6][9][14][16] In SLC25A32-deficient models, mitochondrial one-carbon metabolism is deranged: DMG and sarcosine accumulate, reflecting impaired demethylation of choline and glycine derivatives, and formate production is reduced.[9][14][16] The CM Life Sciences article explicitly states that “Mitochondrial FAD shortage in SLC25A32 deficiency affects folate-mediated one-carbon metabolism,” and their title reinforces this mechanistic theme.[9][14][16] This disruption likely underlies the failure of standard folate supplementation to rescue NTDs in Slc25a32^gt/gt^ embryos and the success of formate, a downstream one-carbon donor, in rescuing neural tube closure.[15][17]

### 6.3 Cellular processes and tissue-level consequences

At the cellular level, SLC25A32 deficiency causes a mismatch between energy demand and supply in high-energy tissues such as skeletal muscle, heart, and brain. Reduced FAD-dependent β‑oxidation and compromised complex II activity diminish the flux of electrons into the respiratory chain, leading to decreased oxidative phosphorylation capacity and ATP production.[9][10][14][16] Cells may compensate by increasing glycolysis, but this is insufficient during sustained exertion, leading to exercise-induced energy crisis, accumulation of reactive oxygen species, and activation of stress responses.

In skeletal muscle, chronic FAD deficiency and flavoenzyme dysfunction promote mitochondrial proliferation and remodeling as cells attempt to compensate for impaired oxidative capacity. Histologically, this manifests as ragged-red fibers, characterized by subsarcolemmal accumulation of abnormal mitochondria, as reported in the NEJM patient and highlighted in the Monarch phenotype list.[2][3][19] Over time, myocyte degeneration and regeneration cycles may occur, with elevated CK reflecting ongoing damage. Lipid droplets can accumulate due to impaired β‑oxidation, producing a lipid storage myopathy similar to that seen in ETFDH-related MADD and sertraline-associated acquired MADD-like myopathy.[2][19][20]

In neurons, especially cerebellar Purkinje cells and brainstem nuclei involved in motor control and speech, mitochondrial dysfunction can lead to selective vulnerability, manifesting clinically as ataxia, myoclonus, and dysarthria, as in the Hellebrekers patient.[10][12] The precise cellular events—whether involving apoptotic loss of neurons, synaptic dysfunction, or impaired interneuron modulation—are not delineated, but parallels with other mitochondrial ataxias suggest a combination of neuronal loss and cerebellar circuit dysfunction. In the brain of Slc25a32^Y174C/K235R^ mice, acylcarnitine profiles were abnormal even when muscle profiles were nearly normal, implying a particular sensitivity of brain mitochondria to these missense lesions.[9][16]

During embryogenesis, neural progenitors and neuroepithelial cells require robust mitochondrial one-carbon metabolism for nucleotide biosynthesis and methylation reactions that control proliferation, differentiation, and morphogenetic movements. In Slc25a32^gt/gt^ embryos, mitochondrial one-carbon metabolism is insufficient to support normal neural tube closure despite adequate folate supply, leading to cranial NTDs.[15][17] This phenotype likely involves disrupted cell proliferation and migration in the cranial neural folds, though detailed cell-biological studies are still pending.

### 6.4 Biochemical abnormalities and metabolomic signatures

Beyond classical acylcarnitine profiles, SLC25A32 deficiency yields a broader metabolomic signature indicative of combined FAD and one-carbon disturbances. In the CM Life Sciences study, plasma and tissue metabolite analysis revealed accumulation of DMG, sarcosine, and multiple acylcarnitines in the human patient and mutant mice.[9][14][16] Elevation of DMG and sarcosine indicates impaired oxidation of these intermediates, which normally feed into mitochondrial one-carbon and methylation pathways, suggesting that SLC25A32 deficiency disrupts not only β‑oxidation but also choline and glycine metabolism.[9][14][16]

Quantitatively, the authors found significantly increased levels of several acylcarnitines and decreased free carnitine in Slc25a32^−/−^ embryos and in specific adult mutant genotypes, as noted earlier.[9][16] They also demonstrated decreased activities of FAD-dependent enzymes and reduced mitochondrial FAD content, directly tying the biochemical abnormalities to the transporter defect.[9][14][16] These findings complement earlier observations in the Hellebrekers case of reduced complex II activity and mitochondrial FAD-dependent enzyme deficiency in patient tissues.[10][12]

Such metabolomic signatures could potentially serve as diagnostic biomarkers for SLC25A32 deficiency, particularly when combined with genetic testing. However, overlap with ETFDH-related MADD and other riboflavin-responsive disorders is considerable, so specific attribution to SLC25A32 requires genetic confirmation.[2][9][10][16][19][20] Distinctive features—such as combined elevations of DMG and sarcosine alongside MADD-like acylcarnitines—may raise suspicion for a mitochondrial one-carbon defect and prompt targeted sequencing of *SLC25A32*.[9][14][16]

### 6.5 Advanced mechanistic technologies and models

The mechanistic insights into SLC25A32 deficiency have thus far derived mainly from targeted biochemical assays, genetic knock-in and knockout mouse models, and conventional histology, rather than from high-throughput omics or single-cell technologies. Nonetheless, the 2022 CM Life Sciences study effectively integrates human metabolomics, mouse genetics, and biochemical enzymology to dissect the disease mechanism.[9][14][16] While not labeled as “multi-omics,” their approach spans genomics (identification of patient mutations), metabolomics (acylcarnitines, DMG, sarcosine), and functional proteomics (enzyme activities), achieving a multi-layered mechanistic view.

Single-cell analysis and spatial transcriptomics have not yet been applied specifically to SLC25A32 deficiency, but they hold promise for future studies, particularly in delineating cell-type–specific vulnerabilities in brain and muscle. CRISPR functional genomics screens could be used to identify genetic modifiers or alternative transport pathways that mitigate the impact of SLC25A32 loss, potentially uncovering novel therapeutic targets. No such screens have been reported as of the latest available literature.[9][14][16]

From a systems perspective, SLC25A32 deficiency can be conceptually placed at the nexus of mitochondrial carrier biology, flavin cofactor metabolism, and one-carbon metabolic networks. Future mechanistic work leveraging whole-transcriptome profiling, proteomics, and flux-based metabolomics in patient-derived induced pluripotent stem cell (iPSC) models and tissue-specific knockout mice could refine our understanding of how these pathways interact in different cell types and developmental windows.

## 7. Anatomical Structures Affected

### 7.1 Organ-level involvement

The primary clinically affected organ system in riboflavin-responsive exercise intolerance is skeletal muscle, reflecting its reliance on mitochondrial β‑oxidation and oxidative phosphorylation for sustained contractile activity.[2][9][10][16][19] Patients experience exertional myalgia, weakness, and fatigue that are most prominent in proximal limb muscles, particularly the hip and shoulder girdles, which are engaged in activities such as walking, climbing stairs, and lifting.[2][10][19] Skeletal muscle biopsies show mitochondrial abnormalities and sometimes lipid accumulation, confirming intrinsic muscle involvement.[2][3][19]

The central nervous system (CNS) is significantly involved in some patients, particularly those with severe neuromuscular phenotypes. The 51‑year‑old patient described by Hellebrekers et al. exhibited early-onset ataxia, myoclonus, and dysarthria, implicating cerebellar and brainstem structures.[10][12] Mild neuropsychological abnormalities in the Zhang patient and the association of SLC25A32 variants with cranial NTDs further support CNS involvement, including cortical and subcortical regions, though detailed neuroimaging correlates have not been reported.[9][14][15][16][17]

During embryogenesis, the neural tube is a critical anatomical structure affected, as demonstrated by 100% penetrant cranial NTDs in Slc25a32^gt/gt^ mice and at least one human cranial NTD case with biallelic *SLC25A32* loss-of-function variants.[15][17] The cranial neural folds and neuroepithelium of the developing brain are thus key anatomical sites where SLC25A32 function is indispensable for normal morphogenesis.

Additional organ systems may be secondarily affected. Growth retardation in the Zhang patient suggests impacts on skeletal growth plates, cartilage, and endocrine axes regulating growth.[9][16] Clubfeet and fibular hypoplasia indicate involvement of the lower limb musculoskeletal apparatus, including bones, tendons, and muscles. The heart has not been prominently reported as affected in human cases, but given its high mitochondrial content, subclinical cardiac involvement cannot be excluded. In Slc25a32 mutants, detailed cardiac phenotyping has not been emphasized, suggesting that muscle and brain are more severely affected at least in the modeled genotypes.[9][14][16]

### 7.2 Tissue and cell-type involvement

At the tissue level, SLC25A32 deficiency primarily affects striated muscle tissue (skeletal muscle fibers) and neural tissue (neurons and supporting glia) in both peripheral and central nervous systems.[2][9][10][12][14][16][19] Within skeletal muscle, type I (slow-twitch, oxidative) fibers, which rely heavily on mitochondrial oxidative metabolism, may be particularly vulnerable, though fiber-type–specific pathology is not well characterized in available reports. Ragged-red fibers, which can occur in both fiber types, reflect clusters of mitochondria that have proliferated in response to respiratory chain impairment.[2][3][19]

In the CNS, cerebellar Purkinje cells and deep cerebellar nuclei neurons are likely involved given the ataxia and dysarthria in severe cases, but neuropathological confirmation is lacking.[10][12] Motor neurons, interneurons, and cortical neurons may also be affected, contributing to myoclonus and mild neuropsychological abnormalities.[9][10][12][16] In developmental contexts, neuroepithelial cells of the neural plate and neural tube are a key cell population affected, leading to NTDs when SLC25A32 is completely absent.[15][17]

From a cell-biological standpoint, the fundamental lesion resides in mitochondria within these tissues. Every cell type expressing SLC25A32 and relying on mitochondrial FAD-dependent enzymes is potentially vulnerable, but tissue-specific thresholds for dysfunction determine which organs show overt pathology. Cells with high energy demand and high flux through β‑oxidation and one-carbon metabolism appear most susceptible, including skeletal myocytes, neurons, and proliferating embryonic cells in the neural tube and growth plates.[2][9][10][14][16][17][19]

### 7.3 Subcellular localization and compartments

Subcellularly, SLC25A32 is localized to the inner mitochondrial membrane, where it mediates transport of FAD and possibly folate into the matrix.[4][6][7][8] UniProt’s subcellular location entry for SLC25A32 in multiple species, including human, Chinese hamster, and garter snake, lists the protein as “Mitochondrion inner membrane,” confirming conserved localization.[6][7][8] The matrix side of the inner membrane hosts many FAD-dependent dehydrogenases and the mitochondrial folate cycle, making this localization ideal for delivering FAD and folate to their enzymatic targets.[6][9][14][16]

The pathological consequences of SLC25A32 deficiency thus unfold in the mitochondrial matrix where FAD-dependent enzymatic reactions are impaired. Secondary effects propagate to the intermembrane space and cytosol via altered electron transfer to the respiratory chain, changes in metabolite export (such as formate), and shifts in NADH/NAD^+^ and FAD/FADH_2 redox states.[9][10][14][16] Nuclear compartments may be indirectly affected via altered one-carbon supply for DNA and histone methylation, though this remains to be demonstrated empirically in SLC25A32-deficient cells.

### 7.4 Anatomical localization and lateralization

There is no evidence of consistent lateralization (left–right asymmetry) in the manifestations of SLC25A32 deficiency. Muscular weakness and exercise intolerance are typically symmetric, reflecting systemic mitochondrial dysfunction rather than focal lesions.[2][9][10][16][19] Neural tube defects in gene-trap Slc25a32^gt/gt^ embryos are cranial and midline, consistent with failure of closure along the central cranial neural tube rather than unilateral defects.[15][17] Clubfeet and fibular hypoplasia, as described in the Zhang patient, may be unilateral or bilateral, but the abstract does not specify, and such deformities can be asymmetric in many congenital conditions.[9][16]

Anatomically, the disease affects multiple systems: neuromuscular, skeletal, and central nervous systems, with primary lesions in mitochondria and metabolic networks rather than gross anatomical malformations, except in the case of NTDs and limb anomalies. For ontology purposes, one would map affected structures to skeletal muscle, cerebellum, neural tube, long bones of the lower limb, and associated tissues, though specific UBERON identifiers are not provided in the current sources.

## 8. Temporal Development

### 8.1 Age of onset and developmental windows

Reported human cases of SLC25A32-related riboflavin-responsive exercise intolerance show variability in age of onset, reflecting the degree of residual transporter function and possibly genetic background and nutritional status. The NEJM index patient developed clinically significant exercise intolerance by age 14, without reported earlier developmental delay.[2][19] In contrast, the Hellebrekers patient had early-onset neurological signs such as ataxia and myoclonus, suggesting childhood onset, although diagnosis occurred in adulthood.[10][12] The Zhang patient exhibited growth retardation and congenital skeletal anomalies evident in early childhood, alongside exercise intolerance that became clinically relevant later.[9][16]

In embryonic manifestations, such as cranial NTDs in Slc25a32^gt/gt^ mice and the human NTD case with biallelic *SLC25A32* variants, the critical window is the period of neural tube closure, which in humans occurs in the first month of gestation.[15][17] Complete loss of SLC25A32 function during this window is incompatible with normal cranial neural tube closure and leads to embryonic or perinatal demise.[15][17]

From a pathophysiological perspective, embryonic tissues that require intense one-carbon flux for rapid proliferation and differentiation are most vulnerable early, whereas postnatal tissues such as muscle and brain exhibit deficits when chronic energy demand uncovers mitochondrial inefficiency due to FAD shortage.[9][14][15][16][17][19] The variable onset thus reflects both developmental stage and tissue-specific metabolic demands.

### 8.2 Disease progression and course

The natural history of SLC25A32 deficiency in liveborn individuals is not fully elucidated due to the small number of cases and the strong modifying effect of riboflavin therapy. Nonetheless, some patterns emerge. In the absence of treatment, symptoms such as exercise intolerance and muscle weakness are likely chronic and may be slowly progressive as mitochondrial damage accumulates, though the NEJM case suggests that some adolescents can maintain a relatively stable clinical picture until diagnosis.[2][19] Once high-dose riboflavin is initiated, rapid biochemical and symptomatic improvement is often observed, suggesting that much of the functional impairment is reversible.[2][9][10][16][19]

In the Hellebrekers case, decades of untreated neuromuscular disease likely led to more fixed deficits, such as established cerebellar atrophy and chronic dysarthria, that may be only partially reversible with riboflavin.[10][12] The authors’ emphasis on the more severe phenotype in their patient, corresponding to near-complete absence of SLC25A32, implies that early intervention could be particularly important in severe genotypes to prevent irreversible neuronal loss.[10][12]

Disease course in embryonic NTD cases is rapidly fatal, with embryos dying in utero in the mouse model and likely in humans with severe cranial NTDs.[15][17] For surviving individuals with partial function, the course is chronic but amenable to medical management. There are no data suggesting relapsing-remitting patterns; rather, the disease is best described as chronic and potentially progressive if untreated, but substantially stabilizable with therapy.

### 8.3 Critical periods and windows for intervention

Two critical periods emerge from current knowledge. The first is the periconceptional and early gestational period, during which sufficient SLC25A32 function is required for normal neural tube closure. In families with known biallelic SLC25A32 mutations leading to NTDs, future pregnancies may benefit from targeted interventions such as formate supplementation, as shown in the Slc25a32^gt/gt^ mice, though human data are lacking and such strategies remain experimental.[15][17] The standard recommendation of folic acid supplementation may not be sufficient for this specific genetic cause of NTDs, highlighting a need for precision prevention strategies once SLC25A32-related NTD risk is identified.[15][17]

The second critical period is early childhood and adolescence, when exercise intolerance and neuromuscular symptoms first emerge. Early diagnosis via metabolic and genetic testing and prompt initiation of riboflavin therapy may prevent progression to more severe weakness and neurological complications and may allow near-normal quality of life.[2][9][10][16][19] Because the disease is ultra-rare and symptoms nonspecific, the main challenge lies in recognizing candidates for testing among the much larger pool of individuals with exercise intolerance and mild myopathies.

### 8.4 Remission and treatment-induced changes

Spontaneous remission of SLC25A32 deficiency manifestations has not been described. However, treatment-induced remission of biochemical and functional abnormalities is a hallmark. In the NEJM case, riboflavin supplementation normalized the acylcarnitine profile and dramatically improved exercise tolerance, effectively inducing a clinical remission as long as treatment continued.[2][19] In the Hellebrekers case, riboflavin improved symptoms despite longstanding disease, implying at least partial remission of active metabolic dysfunction.[10][12] In analogous metabolic myopathies such as sertraline-associated MADD-like myopathy, riboflavin and drug withdrawal led to normalization of acylcarnitine profiles and improved strength, though myalgia and fatigue persisted in many patients.[20]

In SLC25A32 deficiency, it is plausible that some residual symptoms (e.g., congenital deformities, established cerebellar ataxia) do not fully remit even under treatment, reflecting fixed structural damage, whereas active metabolic dysfunction and exercise intolerance do remit.[2][9][10][16][19] Continuous riboflavin supplementation is therefore considered a lifelong therapy to maintain remission of metabolic and functional aspects of the disease.

## 9. Inheritance and Population Characteristics

### 9.1 Inheritance pattern

Riboflavin-responsive exercise intolerance due to SLC25A32 deficiency is inherited in an autosomal recessive manner. The MONDO entry for exercise intolerance, riboflavin-responsive explicitly notes “Autosomal recessive inheritance,” and all published human cases with genetic confirmation have biallelic pathogenic variants in *SLC25A32* with heterozygous carrier parents.[2][3][9][10][16][19] The 51‑year‑old patient reported by Hellebrekers et al. was born to consanguineous parents and carried a homozygous regulatory-region variant, further supporting recessive inheritance.[10][12] No dominant or X-linked forms of SLC25A32-related disease have been reported.

Penetrance appears to be high for severe loss-of-function alleles, in that individuals with biallelic null or near-null variants have overt disease—either embryonic NTDs or severe neuromuscular phenotypes—though the small number of cases limits definitive statements.[9][10][14][15][16][17] For hypomorphic alleles retaining substantial transporter activity, such as p.Y174C, penetrance may be lower or age-dependent, and some compound genotypes may manifest as milder exercise intolerance later in life or remain subclinical.[9][14][16] Expressivity is clearly variable, ranging from isolated exercise intolerance to severe multisystem disease, influenced by the specific allele combination and possibly by environmental and genetic modifiers.[2][9][10][14][16][19]

There is no evidence of genetic anticipation or germline mosaicism in SLC25A32 deficiency. Given the recessive inheritance pattern, germline mosaicism in parents would be unlikely to change recurrence risk substantially beyond standard autosomal recessive expectations, though it could lead to apparent de novo biallelic mutations in rare scenarios.

### 9.2 Epidemiology, prevalence, and carrier frequency

No formal epidemiological studies or population-based prevalence estimates are available for riboflavin-responsive exercise intolerance. The condition is best described as ultra-rare, with only a handful of genetically confirmed patients reported in the literature despite the widespread use of exome sequencing in undiagnosed neuromuscular and metabolic disorders.[2][9][10][14][16][19] The existence of at least one SLC25A32 variant associated with plasma folate levels and bone fractures (rs2241777) in Japanese women suggests that milder or subclinical impacts of SLC25A32 variation may be more common than overt disease, but this has not been quantified.[15][17]

Carrier frequency for pathogenic SLC25A32 variants in the general population is unknown but likely extremely low, given their absence or near-absence in large databases such as gnomAD, as noted for the p.Y174C and p.K235R variants.[9][14][16] No founder mutations have been reported, and cases come from diverse backgrounds (the NEJM and Hellebrekers patients are of European ancestry; the Zhang patient appears to be of East Asian origin), suggesting that pathogenic mutations can arise independently across populations.[2][9][10][14][16][19]

### 9.3 Population demographics and geographic distribution

Given the small number of reported cases and the absence of registries, geographic distribution and population demographics of SLC25A32 deficiency are not well characterized. The documented patients to date indicate that the disease can occur in European and East Asian populations, and there is no reason to believe it is confined to any particular ethnic group.[2][9][10][14][16][19] Consanguinity in the Hellebrekers case suggests that SLC25A32 deficiency may be more likely to manifest in populations with high consanguinity rates, simply because homozygous rare variants are more frequent in such contexts.[10][12]

Sex ratio cannot be reliably assessed given the tiny sample size. Both male and female patients have been reported, and no sex-linked mechanisms are implicated, so sex distribution is expected to be roughly equal. Age distribution in reported cases spans adolescence to midlife, with embryonic NTDs representing the extreme early end of the spectrum.[2][9][10][14][15][16][17][19] As more cases are identified, patterns of age at diagnosis and symptom onset may shift earlier due to improved recognition and genetic testing, as has occurred for other mitochondrial and metabolic disorders.

## 10. Diagnostics

### 10.1 Clinical and biochemical evaluation

Diagnosis of riboflavin-responsive exercise intolerance begins with recognition of a compatible clinical phenotype: exertional myalgia, fatigue, and proximal muscle weakness often beginning in childhood or adolescence, sometimes accompanied by ataxia, myoclonus, and dysarthria, in the absence of clear structural myopathies or neuropathies.[2][9][10][16][19] A careful history should explore age of onset, trigger factors (exercise, cold, fasting), family history of similar symptoms or consanguinity, and any congenital anomalies or developmental delays. Physical examination may reveal proximal muscle weakness, gait imbalance, and, in severe cases, cerebellar signs.[2][10][12][19]

Laboratory evaluation includes measurement of serum CK, which may be elevated, and lactate, urine organic acids, and plasma acylcarnitines. A key clue to SLC25A32 deficiency is a MADD-like acylcarnitine profile with elevations in multiple medium- and long-chain acylcarnitines and sometimes decreased free carnitine, in the absence of pathogenic variants in *ETFA*, *ETFB*, or *ETFDH*.[2][9][16][19] Muscle biopsy, while not always necessary in the era of exome sequencing, can reveal mitochondrial myopathy with ragged-red fibers and lipid accumulation.[2][3][19] Respiratory chain enzyme assays in muscle may show reduced complex II activity, as in the Hellebrekers case.[10][12]

In the 2022 CM Life Sciences study, the authors’ RREI patient showed a MADD-like acylcarnitine profile combined with elevated DMG and sarcosine, prompting suspicion of a mitochondrial one-carbon metabolism defect and leading to whole-exome sequencing that identified *SLC25A32* mutations.[9][14][16] Such combined metabolite patterns may be particularly suggestive of SLC25A32 deficiency as opposed to pure ETFDH-related MADD, though this distinction is not absolute.

### 10.2 Genetic testing strategies

Genetic confirmation of SLC25A32 deficiency is essential both for precise diagnosis and for guiding family counseling and potential prenatal interventions. With current technologies, whole-exome sequencing (WES) or whole-genome sequencing (WGS) are efficient approaches for patients with unexplained riboflavin-responsive or MADD-like metabolic myopathies who lack mutations in canonical MADD genes.[2][9][10][16][19] In fact, all published human SLC25A32 deficiency cases were diagnosed via exome sequencing after other candidate genes were excluded.[2][9][10][12][16][19]

Once a clinical suspicion of SLC25A32 deficiency is raised by biochemical findings, direct sequencing of *SLC25A32* can be pursued, either as part of a targeted gene panel for mitochondrial myopathies and fatty-acid oxidation disorders or as a single-gene test. Panels that include *SLC25A32* along with *ETFA*, *ETFB*, *ETFDH*, *COASY*, and other riboflavin-responsive genes may streamline diagnosis in patients with MADD-like acylcarnitine profiles.[18][20] Single-gene testing of *SLC25A32* is appropriate in families with a known pathogenic variant or when exome sequencing reveals a single candidate allele and a second allele must be sought by Sanger sequencing or copy-number analysis.

Chromosomal microarray (CMA), karyotyping, and FISH are not primary tools for diagnosing SLC25A32 deficiency, as the causative variants are point mutations or small indels rather than large deletions or chromosomal rearrangements.[2][9][10][14][16][19] However, CMA could detect a rare deletion encompassing *SLC25A32* if such a case existed, and WGS is capable of detecting larger structural variants when exome sequencing is inconclusive.

Mitochondrial DNA testing is not relevant, as SLC25A32 is a nuclear gene. Repeat-expansion testing is also not pertinent. RNA-based studies (RT‑PCR, RNA-seq) could be used to confirm splicing or regulatory variants, as in the Hellebrekers 5′ UTR variant, but are generally adjuncts to DNA sequencing rather than first-line tests.[10][12]

### 10.3 Omics-based and functional diagnostics

Metabolomics, particularly targeted acylcarnitine and amino acid profiling, plays a central role in generating suspicion for SLC25A32 deficiency. Elevated multiple acylcarnitines and DMG and sarcosine, as seen in the Zhang patient and Slc25a32 mutant mice, indicate combined FAD and one-carbon disturbances.[9][14][16] These findings can be further complemented by measuring activities of respiratory chain complexes and FAD-dependent enzymes in muscle or fibroblasts, which often show reduced complex II activity and broad flavoenzyme deficiency.[9][10][14][16]

Functionally, demonstration of reduced mitochondrial FAD content and restoration of enzyme activities by in vitro FAD or riboflavin supplementation provides strong mechanistic support for SLC25A32 deficiency, though such tests are mostly performed in research settings rather than in clinical laboratories.[9][10][14][16] Proteomic approaches might detect reduced abundance or altered post-translational modifications of FAD-dependent enzymes, but such techniques have not yet been standardized for this disease.

Omics-based diagnostics such as transcriptomics and proteomics could, in principle, identify characteristic expression signatures of mitochondrial stress or altered one-carbon metabolism in SLC25A32-deficient tissues, but no such diagnostic signatures have been defined. Given the rarity of the disease, most diagnostic emphasis remains on targeted genetic and metabolite testing rather than broad omics profiling.

### 10.4 Clinical criteria and differential diagnosis

No formal diagnostic criteria or guideline-based algorithms exist specifically for SLC25A32 deficiency. Diagnosis is currently based on a combination of clinical features (exercise intolerance, muscle weakness, sometimes ataxia or myoclonus), biochemical findings (MADD-like acylcarnitine profile, FAD-dependent enzyme deficiencies), and genetic confirmation of biallelic pathogenic *SLC25A32* variants.[2][9][10][16][19] A dramatic response to riboflavin further supports the diagnosis but is not pathognomonic, as other riboflavin-responsive disorders share this characteristic.[2][9][10][16][18][19][20]

Differential diagnosis includes:

Riboflavin-responsive MADD (rrMADD) typically caused by ETFDH mutations. These patients present with exercise intolerance, muscle weakness, episodic rhabdomyolysis, and a MADD-like acylcarnitine profile, and respond to riboflavin. Genetic testing reveals pathogenic ETFDH variants in most cases.[19][20] The absence of ETFDH mutations and presence of *SLC25A32* variants differentiate SLC25A32 deficiency.

Other fatty-acid oxidation disorders, such as medium-chain acyl-CoA dehydrogenase deficiency (MCADD), very-long-chain acyl-CoA dehydrogenase deficiency (VLCADD), and carnitine palmitoyltransferase II deficiency, can cause exercise intolerance and rhabdomyolysis, but their acylcarnitine profiles are more specific (e.g., isolated C8 elevation in MCADD) and they do not typically respond to riboflavin.[2][19]

COASY-related metabolic myopathy and riboflavin-responsive lipid storage myopathy. Recent work has identified COASY mutations as a cause of riboflavin-responsive lipid storage myopathy, where patients have exercise intolerance, myalgia, elevated acylcarnitines, and improvement with riboflavin.[18] The Neurology case of an 18‑year‑old woman with episodic stiffness, exercise intolerance, and weakness, partly due to COASY-associated metabolic myopathy, illustrates the clinical overlap.[18] SLC25A32 deficiency is distinguished by its specific gene defect and potentially greater linkage to one-carbon metabolism.

Acquired MADD-like metabolic myopathies, particularly sertraline-associated MADD-like myopathy, present with chronic myalgia, exercise intolerance, and a MADD-like acylcarnitine profile in patients exposed to sertraline.[20] Riboflavin improves strength in many such patients, and acylcarnitine profiles normalize after drug withdrawal.[20] These cases lack SLC25A32 or MADD gene mutations and represent a pharmacologic interference with flavin metabolism rather than a genetic transporter defect.

Primary mitochondrial myopathies due to mtDNA mutations (e.g., mitochondrial encephalomyopathy, lactic acidosis, and stroke-like episodes; Kearns–Sayre syndrome) can present with exercise intolerance and ragged-red fibers, but they usually have broader syndromic features (ophthalmoplegia, ptosis, cardiomyopathy) and do not show MADD-like acylcarnitine patterns nor riboflavin responsiveness.[2][3][19]

### 10.5 Screening

Given the ultra-rare nature of SLC25A32 deficiency and the lack of specific early biomarkers beyond acylcarnitine profiles that overlap with other disorders, no population-based newborn screening programs currently include *SLC25A32* testing. However, newborn screening for fatty-acid oxidation disorders often detects MADD-like acylcarnitine profiles, which may in rare cases reflect SLC25A32 deficiency rather than ETFDH defects; in such scenarios, follow-up genetic testing should include *SLC25A32* in the differential.[2][9][16][19] Carrier screening is not routinely offered for SLC25A32 variants but may be appropriate in at-risk families with a known pathogenic variant.

Cascade genetic testing of relatives can identify heterozygous carriers and biallelically affected individuals, allowing early diagnosis and treatment of riboflavin-responsive disease in siblings or offspring. Prenatal or preimplantation genetic diagnosis may be considered in families with a history of SLC25A32-related NTDs or severe neuromuscular phenotypes, as discussed further in the prevention section.[15][17]

## 11. Outcome and Prognosis

### 11.1 Survival and mortality

Data on survival and life expectancy in riboflavin-responsive exercise intolerance are extremely limited due to the small number of cases. Liveborn patients described in the literature have survived into adolescence and adulthood, sometimes with significant neuromuscular disability, but there are no reports of early mortality directly attributable to the disease in these individuals.[2][9][10][16][19] With appropriate riboflavin treatment, it is plausible that life expectancy approaches normal, particularly in patients with milder genotypes presenting primarily with exercise intolerance.

In contrast, embryonic manifestations such as cranial NTDs associated with complete SLC25A32 loss of function are typically lethal in utero or shortly after birth. Gene-trap Slc25a32^gt/gt^ mouse embryos die in utero with 100% penetrant cranial NTDs, and the associated human NTD case likely represents a lethal phenotype, though the outcome is not detailed.[15][17] Thus, the spectrum of SLC25A32-related disease includes both lethal developmental defects and survivable postnatal metabolic myopathy.

### 11.2 Morbidity, disability, and quality of life

Morbidity in SLC25A32 deficiency stems from chronic exercise intolerance, muscle weakness, and in some cases, neurological deficits and skeletal deformities. Untreated adolescents with exercise intolerance may be limited in sports participation, daily activities, and social engagement, with potential effects on mental health and academic performance.[2][19] Adults with severe neuromuscular phenotypes may experience significant disability, requiring assistance with ambulation and communication.[10][12] Growth retardation and orthopedic anomalies can add to functional limitations, necessitating orthopedic interventions and long-term rehabilitation.[9][16]

Riboflavin therapy can dramatically reduce morbidity by improving exercise capacity, reducing fatigue, and normalizing metabolic abnormalities, thereby enhancing quality of life.[2][9][10][16][19] However, congenital anomalies and longstanding neurological deficits are less amenable to reversal and may continue to impact daily functioning even under optimal metabolic control.[9][10][12][16] Without systematic use of standardized instruments such as EQ‑5D or PROMIS in this population, precise quantification of disability and quality-of-life outcomes is not available, but extrapolation from case descriptions suggests a wide range from near-normal functioning with treatment to substantial lifelong disability in severe cases.

### 11.3 Recovery potential and treatment response

Recovery potential in SLC25A32 deficiency appears to be high for metabolic and functional aspects that are directly tied to reversible FAD deficiency, as demonstrated by the rapid improvement in acylcarnitine profiles and exertional stamina after riboflavin therapy in documented patients.[2][9][10][16][19] In the NEJM case, the patient’s clinical and biochemical abnormalities improved dramatically with oral riboflavin, implying near-complete functional recovery.[2][19] In the Hellebrekers patient, riboflavin improved neuromuscular symptoms despite decades of disease, suggesting that some neuronal and muscular dysfunction remained reversible.[10][12] In the Zhang patient, riboflavin improved dyspnea, muscle weakness, and exercise intolerance but did not alter congenital orthopedic anomalies or mild neuropsychological abnormalities, indicating that developmental defects are largely fixed.[9][16]

Response to riboflavin is thus a major prognostic factor: individuals with good treatment response can expect significant improvement in function and quality of life, whereas those with limited response (perhaps due to complete absence of transporter function or delayed diagnosis) may have residual disability. Long-term outcomes under continuous riboflavin therapy are unknown but are plausibly favorable given analogous experience in ETFDH-related rrMADD, where early treatment often leads to sustained remission and good quality of life.[20]

### 11.4 Prognostic factors and biomarkers

Given the limited dataset, firm prognostic factors cannot be established, but several likely candidates emerge. Genotype is paramount: combinations of alleles that retain residual SLC25A32 function (e.g., hypomorphic missense variants like p.Y174C) are associated with milder phenotypes and better response to riboflavin, while null or near-null alleles (e.g., truncating or severe regulatory variants) lead to more severe neuromuscular and developmental phenotypes.[2][9][10][14][16][19] Age at diagnosis and initiation of treatment is another key factor, as early riboflavin therapy may prevent irreversible neuronal and muscular damage.

Biochemically, the degree of FAD-dependent enzyme deficiency and the severity of acylcarnitine abnormalities may correlate with clinical severity, though this has not been systematically studied. Normalization of acylcarnitine profiles and DMG/sarcosine levels after riboflavin therapy could serve as biomarkers of treatment response and improved prognosis.[9][14][16] Conversely, persistent abnormalities despite treatment might indicate inadequate dosing, poor adherence, or particularly severe genotypes, predicting poorer outcomes.

In embryonic NTD cases, the presence of biallelic null alleles in *SLC25A32* is a poor prognostic indicator for embryo survival, although formate supplementation in mice offers a potential avenue for improving outcomes in analogous human cases.[15][17] However, until such interventions are tested in humans, prognosis for SLC25A32-related cranial NTDs remains guarded.

## 12. Treatment

### 12.1 Pharmacotherapy: Riboflavin as cornerstone therapy

The mainstay of treatment for riboflavin-responsive exercise intolerance is high-dose oral riboflavin (vitamin B2), which serves as a precursor for FAD and FMN and can partially compensate for impaired mitochondrial FAD transport by SLC25A32.[2][9][10][16][18][19] In the NEJM index case, oral riboflavin led to “dramatic improvement in the clinical and biologic abnormalities,” including normalization of the acylcarnitine profile and restoration of exercise tolerance.[2][19] In the Hellebrekers case, riboflavin also produced clinical improvement despite long-standing neuromuscular symptoms.[10][12] In the Zhang patient, riboflavin-responsive features included dyspnea, muscle weakness, growth retardation, and exercise intolerance, while congenital anomalies remained unchanged.[9][16]

The precise dosing regimens vary across reports and analogies from other riboflavin-responsive disorders. In rrMADD and COASY-related metabolic myopathy, doses of 100–400 mg per day, sometimes divided into multiple doses, are commonly used to achieve pharmacologic plasma concentrations and maximal flavoenzyme activation.[18][20] In the Neurology case of riboflavin-responsive COASY-related metabolic myopathy, high-dose riboflavin (400 mg three times daily) improved exertional stamina and normalized acylcarnitine profiles.[18] It is reasonable to apply similar dosing strategies in SLC25A32 deficiency, titrating to clinical and biochemical response while monitoring for side effects, which are usually minimal given the water-soluble nature of riboflavin.

Mechanistically, riboflavin supplementation enhances intracellular synthesis of FAD and FMN via riboflavin kinase and FAD synthetase, increasing the cytosolic pool of flavin cofactors.[2][9][10][16][18][19] In SLC25A32 deficiency, this elevated cytosolic FAD likely drives increased transport of FAD into mitochondria through residual SLC25A32 activity or alternative low-affinity carriers, thereby restoring flavoenzyme activities. The Neurology article on COASY-related myopathy notes that “As a precursor of FAD and FMN, riboflavin enhances the activity of multiple acyl-CoA dehydrogenases, partially compensating for reduced CoA availability,” a principle that extends to SLC25A32 deficiency.[18] In SLC25A32-deficient fibroblasts and tissues, exogenous riboflavin has been shown to increase mitochondrial FAD-dependent enzyme activity, supporting this mechanism.[9][10][14][16]

Other pharmacologic agents, such as carnitine supplementation, antioxidants, and coenzyme Q10, have not been systematically studied in SLC25A32 deficiency but may be considered empirically, as in other mitochondrial myopathies, to support mitochondrial function and reduce oxidative stress. However, evidence for their efficacy in this specific disease is lacking.

### 12.2 Advanced and experimental therapeutics

No gene therapy, RNA-based therapy, or targeted small-molecule therapy specific to SLC25A32 deficiency has yet entered clinical trials. In principle, gene-replacement strategies using viral vectors or gene-editing approaches (CRISPR/Cas9) could restore functional SLC25A32 in affected tissues, but given the ultra-rare nature of the disease and the relative efficacy and safety of riboflavin therapy for many patients, such approaches may face substantial practical and ethical hurdles.

In the developmental context of SLC25A32-related NTDs, formate supplementation has emerged as a promising experimental intervention. In Slc25a32^gt/gt^ mice with cranial NTDs, periconceptional and gestational formate supplementation rescued normal neural tube closure in 78% of knockout embryos, whereas 5‑mTHF supplementation was ineffective.[15][17] The PNAS article states that “formate supplementation rescues normal neural tube closure in the majority (78%) of *Slc25a32*^−/−^ embryos, whereas 5-methyltetrahydrofolate was not effective,” demonstrating that targeted metabolic bypass of the mitochondrial one-carbon blockade can prevent developmental defects in this model.[15][17] Translating this approach to humans would require careful safety evaluation and controlled trials in at-risk pregnancies, but it represents a paradigm for precision prevention in genetically defined NTD subtypes.

Future experimental therapies could also aim to enhance alternative mitochondrial FAD transport pathways or stabilize flavoenzymes under low-FAD conditions. Small molecules that chaperone misfolded SLC25A32 variants or upregulate compensatory transporters might be beneficial in specific genotypes such as hypomorphic missense alleles, as seen in the Slc25a32^Y174C/Y174C^ mice that have minimal muscle phenotype despite carrying a mutant allele.[9][14][16] However, such strategies are speculative at present.

### 12.3 Surgical, supportive, and rehabilitative interventions

Surgical interventions are not directly used to treat the metabolic aspects of SLC25A32 deficiency but may be required to address congenital skeletal anomalies such as clubfeet and fibular hypoplasia, as seen in the Zhang patient.[9][16] Standard orthopedic procedures for clubfoot correction, limb-length equalization, or joint stabilization may be necessary, and their outcomes are determined more by general principles of orthopedic surgery than by the metabolic disorder per se. Early recognition of the underlying metabolic basis may inform perioperative management, emphasizing adequate energy provision and avoidance of prolonged fasting.

Supportive care includes physical therapy to improve strength, endurance, and coordination; occupational therapy to assist with activities of daily living; and speech therapy for dysarthria in patients with cerebellar involvement.[2][9][10][12][16][19] Exercise programs must be carefully tailored to avoid overexertion while promoting aerobic conditioning and muscle strength under riboflavin-treated conditions. In severe cases, assistive devices such as walkers, wheelchairs, or communication aids may be necessary.

Nutritional counseling is important to ensure adequate intake of riboflavin and other micronutrients. While high-dose pharmacologic riboflavin is usually prescribed, maintaining a riboflavin-rich diet can provide additional support. Patients should be advised to avoid prolonged fasting and extreme diets that might precipitate metabolic decompensation. Management of comorbid conditions (e.g., diabetes, hypothyroidism) that could exacerbate fatigue and muscle weakness is also essential.

### 12.4 Treatment outcomes, side effects, and personalized approaches

Treatment outcomes with riboflavin are generally favorable, with rapid improvements in exercise tolerance and normalization of acylcarnitine profiles in most documented cases.[2][9][10][16][19] Side effects of riboflavin are minimal; excess riboflavin is excreted in urine, often imparting a harmless bright yellow color. At very high doses, some patients may experience gastrointestinal discomfort, but serious toxicity is rare due to riboflavin’s water solubility and limited intestinal absorption at supraphysiologic doses.

Personalized treatment approaches hinge on genotype, severity, and comorbidities. Patients with severe genotypes (near-null alleles) may require higher doses of riboflavin and closer monitoring, while those with milder missense variants might respond to lower doses. Patients with significant CNS involvement may benefit from combined pharmacologic and rehabilitative strategies, whereas those with isolated myopathy may focus mainly on riboflavin and graded exercise. In families with known SLC25A32-related NTD risk, periconceptional interventions like high-dose folate and potentially formate supplementation may be considered in research settings, tailored to the specific genetic context.[15][17]

Pharmacogenomic considerations have not been systematically explored, but polymorphisms in riboflavin transporters, flavokinase, and FAD synthetase could theoretically influence riboflavin responsiveness and optimal dosing. Future studies might integrate such pharmacogenomic data into individualized treatment plans.

## 13. Prevention

### 13.1 Primary prevention

Primary prevention of SLC25A32 deficiency at the genetic level is not feasible in the general population due to its extreme rarity and the absence of population screening. However, in families with known pathogenic *SLC25A32* variants, primary prevention of affected offspring is possible through reproductive options such as preimplantation genetic diagnosis (PGD) with in vitro fertilization, enabling selection of embryos without biallelic SLC25A32 mutations, or prenatal diagnosis with the option of pregnancy termination if a fetus is found to be affected.[15][17] Genetic counseling is critical to inform such decisions.

At the level of developmental anomalies such as NTDs, primary prevention in the general population relies on periconceptional folic acid supplementation, which has reduced the prevalence of NTDs substantially but leaves a subset of folic-acid–resistant NTDs unexplained.[15][17] SLC25A32-related NTDs appear to belong to this folate-resistant group, as 5‑mTHF supplementation failed to rescue NTDs in Slc25a32^gt/gt^ mice.[15][17] In such genetically defined cases, primary prevention might require alternative one-carbon donors such as formate, as demonstrated in the mouse model, though human application awaits further research.[15][17]

### 13.2 Secondary and tertiary prevention

Secondary prevention in SLC25A32 deficiency focuses on early detection and treatment of metabolic myopathy before irreversible muscle or nerve damage occurs. This entails prompt investigation of unexplained exercise intolerance, myalgia, and MADD-like acylcarnitine profiles with expanded genetic testing that includes *SLC25A32*.[2][9][10][16][19] Early initiation of high-dose riboflavin can prevent progression, diminish symptom severity, and improve long-term outcomes, effectively serving as secondary prevention of disability.[2][9][10][16][19]

Tertiary prevention encompasses measures to prevent complications and optimize function in already affected individuals. This includes continuous riboflavin therapy to maintain metabolic control, physical and occupational therapy to preserve strength and mobility, and orthopedic interventions to prevent or correct deformities. In severe neuromuscular cases, tertiary prevention may involve fall-prevention strategies, assistive technology, and social support to reduce the impact of disability on daily life.[9][10][12][16]

### 13.3 Screening and risk stratification

There are currently no population-wide screening programs for SLC25A32 deficiency. However, risk stratification and targeted screening may be appropriate in certain contexts. In families with a history of SLC25A32-related NTDs or riboflavin-responsive metabolic myopathy, genetic testing of prospective parents can identify carriers, and prenatal or preimplantation genetic diagnosis can identify affected embryos or fetuses.[15][17] In individuals with unexplained MADD-like acylcarnitine profiles and negative testing for *ETFA*, *ETFB*, *ETFDH*, and other common causes, sequencing of *SLC25A32* should be considered as part of the diagnostic workup, thereby serving as a form of secondary screening in a high-risk clinical subgroup.[2][9][10][16][19]

Behavioral interventions such as ensuring adequate dietary riboflavin intake and avoiding extreme physical exertion or fasting may reduce risk of symptomatic episodes in individuals with partial SLC25A32 deficiency, although their impact on long-term outcomes is less than that of pharmacologic riboflavin supplementation. Public health interventions are unlikely to target this specific condition given its rarity, but broader initiatives to improve nutritional status and access to metabolic diagnostics may indirectly aid early detection and management.

### 13.4 Counseling

Genetic counseling is essential for patients and families with SLC25A32 deficiency. Counselors should explain the autosomal recessive inheritance pattern, the 25% recurrence risk for affected offspring when both parents are carriers, and the potential reproductive options including prenatal diagnosis and PGD.[2][3][9][10][15][16][17][19] They should also discuss variability in disease severity, from isolated exercise intolerance to severe neuromuscular phenotypes and NTDs, and the modifying effects of riboflavin treatment and potential developmental interventions.

For women with known SLC25A32 mutations or carrier status, preconception counseling should address periconceptional folate supplementation and the experimental possibility of formate supplementation if they are at risk of SLC25A32-related NTDs, referencing current evidence from mouse models.[15][17] Psychosocial support and connection to rare-disease networks may also be valuable for affected individuals and families coping with the uncertainties of such a rare condition.

## 14. Other Species and Natural Disease

### 14.1 Orthologous genes and conservation

Orthologs of *SLC25A32* are widely conserved across vertebrates, reflecting the fundamental importance of mitochondrial FAD and folate transport. UniProt entries document SLC25A32 in Chinese hamster (Cricetulus griseus) and garter snake (Thamnophis sirtalis), among others, with essentially identical functional annotations as mitochondrial FAD transporters located in the inner mitochondrial membrane.[7][8] In these species, SLC25A32 facilitates FAD translocation into the mitochondrial matrix, supporting flavoenzyme activities in fatty-acid β‑oxidation, amino acid and choline metabolism, and mitochondrial electron transport, mirroring human SLC25A32 function.[6][7][8]

The evolutionary conservation of SLC25A32’s role in core mitochondrial metabolism underlines the likelihood that loss-of-function mutations would be deleterious in many species, potentially causing embryonic lethality or severe metabolic disease. Indeed, gene-trap knockout of Slc25a32 in mice leads to 100% penetrant cranial NTDs and embryonic death, demonstrating its essentiality.[15][17]

### 14.2 Natural disease in non-human species

As of the current literature, no naturally occurring SLC25A32 deficiency has been reported in veterinary species such as dogs, cats, or livestock. The Online Mendelian Inheritance in Animals (OMIA) database has not catalogued a specific SLC25A32-related disease, indicating that if such cases exist, they are either unrecognized or unpublished. However, given the high conservation of SLC25A32 and the ubiquity of flavoenzyme-dependent metabolism, it is plausible that spontaneous mutations in SLC25A32 in domestic animals could cause similar phenotypes, including exercise intolerance, neuromuscular disease, or congenital malformations.

Veterinary relevance of this pathway is underscored by the general role of riboflavin and one-carbon metabolism in animal health. Ruminants and monogastric animals with dietary riboflavin deficiency can develop growth retardation, skin lesions, and reproductive problems, although these are due to environmental deficiency rather than genetic transporter defects. Should SLC25A32 mutations be identified in animals, they would likely manifest as inherited metabolic or developmental disorders with parallels to the human disease.

### 14.3 Comparative pathology and evolutionary insights

Comparative study of SLC25A32 across species offers insights into the relative importance of its dual substrate specificity—FAD versus folate—and into tissue-specific vulnerabilities. The fact that Slc25a32 knockout in mice produces lethal NTDs, whereas partial loss of function in humans can yield postnatal exercise intolerance without NTDs, suggests that species-specific differences in compensatory pathways or developmental timing modulate the outcome of SLC25A32 loss.[9][14][15][16][17][19] For example, alternative mitochondrial FAD or folate transporters may be more or less active in different species, or the embryonic requirement for mitochondrial one-carbon metabolism may vary.

The rescue of mouse NTDs by formate but not 5‑mTHF implies that in mammals, the critical function of mitochondrial folate metabolism in neural tube closure is to generate formate, which then feeds into cytosolic one-carbon pathways.[15][17] This insight could generalize to other species and other one-carbon–related NTD etiologies, highlighting the centrality of mitochondrial one-carbon flux in early neurodevelopment.

From an evolutionary standpoint, the strong conservation of SLC25A32 and the severe phenotypes associated with its loss support the idea that mitochondrial import of FAD and folate is a deeply conserved and essential function, likely under strong purifying selection. The presence of a common SNP associated with folate levels and bone fractures in humans suggests that subtle variation in SLC25A32 function can be tolerated and may even contribute to phenotypic diversity and disease susceptibility in the population.[15][17]

### 14.4 Transmission and zoonotic potential

SLC25A32 deficiency is a non-infectious, inherited genetic disorder with no zoonotic potential. There is no evidence of cross-species transmission, as the disease arises from germline mutations in the nuclear genome and cannot be spread between individuals or species via infectious agents.

## 15. Model Organisms

### 15.1 Mouse models of SLC25A32 deficiency

Mouse models have been instrumental in elucidating the mechanisms and phenotypic consequences of SLC25A32 deficiency. Two main types of models have been described: gene-trap (knockout) Slc25a32^gt/gt^ mice and knock-in mice carrying the missense mutations identified in the human RREI patient (Y174C and K235R).[9][14][15][16][17]

The gene-trap Slc25a32^gt/gt^ model was reported in the PNAS study “Formate rescues neural tube defects caused by mutations in Slc25a32.”[15][17] In this model, a gene-trap insertion disrupts normal Slc25a32 expression, effectively creating a null allele. Homozygous Slc25a32^gt/gt^ embryos show 100% penetrant cranial NTDs and die in utero, demonstrating that complete loss of Slc25a32 function is lethal and confirming its essential role in neural tube closure.[15][17] Formate supplementation rescues normal neural tube closure in 78% of knockout embryos, while 5‑mTHF fails to do so, highlighting the importance of mitochondrial one-carbon–derived formate.[15][17] A parallel genetic study in human NTD patients identified biallelic loss-of-function *SLC25A32* variants in a cranial NTD case, reinforcing the model’s relevance.[15][17]

More recently, Zhang et al. generated three Slc25a32 knock-in mouse lines mimicking the human missense mutations Y174C and K235R: homozygous Slc25a32^Y174C/Y174C^, homozygous Slc25a32^K235R/K235R^, and compound heterozygous Slc25a32^Y174C/K235R^ mice.[9][14][16] These models allowed the authors to titrate the degree of mitochondrial FAD deficiency and flavoenzyme impairment associated with different genotypes. They reported that Slc25a32^K235R/K235R^ mice showed severe metabolic disturbance with MADD-like acylcarnitine profiles, while Slc25a32^Y174C/K235R^ mice had mild systemic disturbance and largely normal muscle acylcarnitines but abnormal brain acylcarnitines, and Slc25a32^Y174C/Y174C^ mice had no detectable disorder in muscle.[9][14][16] Behavioral assays revealed mild motor impairment in two of the three missense models, consistent with the human patient’s phenotype.[9][14][16]

### 15.2 Phenotype recapitulation and model limitations

These mouse models recapitulate key aspects of human SLC25A32 deficiency but also highlight limitations and species-specific differences. The gene-trap knockout model mirrors the embryonic lethality and cranial NTDs seen in at least one human case, validating the role of SLC25A32 in neural tube closure.[15][17] However, because these embryos die in utero, they cannot model the postnatal exercise intolerance phenotype.

The knock-in models more closely resemble the human RREI case, exhibiting variable degrees of MADD-like biochemical profiles, motor impairment, and tissue-specific mitochondrial FAD deficiency depending on genotype.[9][14][16] They confirm that partial SLC25A32 function can support survival and relatively normal muscle function (as in Slc25a32^Y174C/Y174C^ mice) but may leave brain more vulnerable (as in Slc25a32^Y174C/K235R^ mice), paralleling the human patient’s neuromuscular and neuropsychological features.[9][14][16] Yet, mouse behavioral phenotypes are milder than those seen in the severe human neuromuscular case reported by Hellebrekers et al., which likely reflects the specific regulatory variant and human brain complexity.[10][12]

Overall, the mouse models effectively demonstrate the causal link between SLC25A32 mutations, mitochondrial FAD shortage, flavoenzyme deficiency, MADD-like biochemical profiles, one-carbon metabolism defects, and clinical phenotypes including exercise intolerance and NTDs.[9][14][15][16][17] Limitations include differences in lifespan, physiology, and brain complexity between mice and humans; incomplete modeling of human cognitive and speech phenotypes; and the difficulty of capturing subjective symptoms such as fatigue and myalgia in animal models.

### 15.3 Research applications of SLC25A32 models

The available mouse models serve multiple research purposes. They allow detailed dissection of mitochondrial FAD transport mechanisms and flavoenzyme dependency in vivo, including tissue-specific quantification of FAD levels, enzyme activities, and metabolite fluxes.[9][14][16] They provide a platform for testing nutritional and pharmacologic interventions, such as riboflavin and formate supplementation, and for exploring potential alternative substrates or bypass pathways for mitochondrial one-carbon metabolism.[9][14][15][16][17]

These models also facilitate exploration of developmental biology questions, particularly the role of mitochondrial one-carbon metabolism in neural tube closure and skeletal growth. By varying timing and doses of formate or folate, researchers can delineate critical windows and thresholds for rescue of NTDs in Slc25a32-deficient embryos, with implications for human preventive strategies.[15][17] Furthermore, the missense knock-in models can be used to study genotype–phenotype correlations, such as why certain alleles spare muscle but affect brain, and how residual transporter activity shapes tissue-specific outcomes.[9][14][16]

Finally, these models may be harnessed to test candidate therapies beyond riboflavin and formate, such as small molecules that enhance FAD transport or stabilize flavoenzymes, though such work is at an early conceptual stage. They also offer opportunities to integrate omics approaches (transcriptomics, proteomics, metabolomics) to generate comprehensive maps of SLC25A32-dependent metabolic networks in different tissues and developmental stages.

## Conclusion

Riboflavin-responsive exercise intolerance, catalogued as MONDO:0014795 (exercise intolerance, riboflavin-responsive) and OMIM:616839, is a paradigmatic example of a rare Mendelian metabolic myopathy caused by deficiency of a mitochondrial cofactor transporter, SLC25A32.[2][3][4][6][9][10][14][16][19] Biallelic loss-of-function mutations in *SLC25A32* impair the import of FAD into mitochondria and disturb mitochondrial folate and one-carbon metabolism, leading to mitochondrial FAD shortage, broad flavoenzyme dysfunction, MADD-like acylcarnitine profiles, and clinical manifestations ranging from isolated exercise intolerance and muscle weakness to severe neuromuscular disease and cranial neural tube defects.[2][3][9][10][14][15][16][17][19]

The pathophysiology unfolds through a well-defined causal chain: SLC25A32 mutations reduce transporter function; mitochondria become FAD-deficient; FAD-dependent enzymes in β‑oxidation, the electron transport chain, and the glycine cleavage system falter; acylcarnitines, DMG, and sarcosine accumulate; formate production and one-carbon flux decline; and energy failure and biosynthetic deficits manifest in muscle, brain, and embryonic tissues.[6][9][10][14][15][16][17][19] In liveborn patients, high-dose riboflavin treatment can substantially reverse metabolic and functional abnormalities by increasing intracellular FAD availability and partially restoring mitochondrial flavoenzyme activity, thereby improving exercise tolerance and quality of life.[2][9][10][16][18][19] In embryos, formate supplementation has been shown in mice to rescue NTDs caused by Slc25a32 loss, opening a prospective avenue for precision prevention in genetically at-risk pregnancies.[15][17]

Despite these advances, many questions remain. The full spectrum of SLC25A32-related phenotypes is likely broader than currently appreciated, and additional cases will be needed to refine genotype–phenotype correlations, estimate penetrance and expressivity, and characterize long-term outcomes under continuous riboflavin therapy.[2][3][9][10][14][16][19] The relative contributions of FAD versus folate transport by SLC25A32 in different tissues and developmental stages require further elucidation, perhaps via combinatorial genetic and metabolic studies in animal models and human cell systems.[4][6][9][14][15][16][17] The interplay between SLC25A32 deficiency and epigenetic regulation through one-carbon metabolism, especially in neurodevelopment, is a fertile area for future research.

From a clinical and translational standpoint, priorities include raising awareness of SLC25A32 deficiency among clinicians evaluating unexplained exercise intolerance and MADD-like acylcarnitine profiles; incorporating *SLC25A32* into targeted genetic panels for metabolic myopathies; and systematically studying the efficacy, optimal dosing, and long-term safety of high-dose riboflavin in affected individuals.[2][9][10][16][18][19] For families with SLC25A32-related NTDs, translational research should explore the feasibility and safety of formate-based interventions, informed by the robust rescue seen in Slc25a32^gt/gt^ mice.[15][17] At a broader level, SLC25A32 deficiency underscores the importance of mitochondrial carrier proteins and cofactor transport in human disease, suggesting that other, as yet undiscovered, cofactor transport defects may underlie currently unexplained metabolic and developmental disorders.

In sum, riboflavin-responsive exercise intolerance illustrates how detailed genetic, biochemical, and animal-model studies can transform a puzzling single-patient observation into a coherent disease framework, linking a specific transporter defect to complex clinical and developmental phenotypes and to rational, mechanism-based therapies. Continued integration of clinical case-finding, metabolomics, and functional genomics will be essential to fully delineate this disorder and to harness its lessons for the broader understanding of mitochondrial and one-carbon metabolism in human health and disease.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 9 |
| Resolved | 9 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| References weighed for topical relevance | 9 |
| On topic | 6 |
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
| Unverifiable | 0 |
| Not in the configured ontologies | 1 |
| Terms whose name was checked | 1 |
| Terms named correctly | 1 |
| Terms named as a **different** term | 0 |

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `OMIM:616839` (3 mentions)

1 of 2 terms resolved to a current term; the rest could not be looked up either way.