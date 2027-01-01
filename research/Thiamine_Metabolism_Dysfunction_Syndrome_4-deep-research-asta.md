---
provider: asta
model: Asta Scientific Corpus Retrieval
cached: false
start_time: '2027-01-01T22:57:54.458380'
end_time: '2027-01-01T22:58:02.043584'
duration_seconds: 7.59
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Thiamine Metabolism Dysfunction Syndrome 4
  mondo_id: MONDO:0013382
  category: Mendelian
  causal_genes: SLC25A19
  omim_id: OMIM:613710
  synonyms: thiamine metabolism dysfunction syndrome 4 (progressive polyneuropathy
    type)
provider_config:
  timeout: null
  max_retries: 3
  parameters:
    allowed_domains: []
    query_char_limit: 500
    paper_limit: 50
    snippet_limit: 20
    snippet_paper_limit: 50
    restrict_snippets_to_papers: false
    paper_fields: title,abstract,authors,year,url,venue,journal,tldr,publicationDate,citationCount,influentialCitationCount,externalIds
    publication_date_range: ''
    venues: ''
    inserted_before: ''
fell_back: true
requested_provider: falcon
provider_attempts:
- provider: falcon
  succeeded: false
  error_type: ProviderNotConfiguredError
  remedy: the provider is not configured
  retryable: false
- provider: asta
  succeeded: true
citation_count: 18
reference_validation:
  total_references: 33
  verified: 31
  not_found: 2
  unverifiable: 0
  confabulation_rate: 0.061
  relevance_assessed: 31
  on_topic: 16
  off_topic: 1
  off_topic_references:
  - PMID:37153911
  unresolved_references:
  - DOI:10.3389/fnut.2023.1080611
  - DOI:10.1093/genetics/iyaf215
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 3
  verified: 3
  not_found: 0
  obsolete: 0
  unverifiable: 0
  confabulation_rate: 0.0
  labels_checked: 1
  labels_matching: 1
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Thiamine Metabolism Dysfunction Syndrome 4
- **MONDO ID:** MONDO:0013382 (if available)
- **Causal gene(s):** SLC25A19
- **OMIM:** OMIM:613710
- **Synonyms:** thiamine metabolism dysfunction syndrome 4 (progressive polyneuropathy type)
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Thiamine Metabolism Dysfunction Syndrome 4** covering all of the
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

# Asta Literature Retrieval: Disease Characteristics Research Template Target Disease Disease Name: Thiamine Metabolism Dysfunction Syndrome 4 MON...

This report is retrieval-only and is generated directly from Asta results.

- Papers retrieved: 18
- Snippets retrieved: 20

## Relevant Papers

### [1] Thiamine deficiency in pregnancy and lactation: implications and present perspectives
- Authors: O. Kareem, S. Nisar, Masood Tanvir, Umar Muzaffer, G. N. Bader
- Year: 2023
- Venue: Frontiers in Nutrition
- URL: https://www.semanticscholar.org/paper/3c4ba9ed9fcd8898c80c8711336a42977fda8711
- DOI: 10.3389/fnut.2023.1080611
- PMID: 37153911
- PMCID: 10158844
- Citations: 31
- Influential citations: 4
- Summary: This paper reviews the recently published literature aboutThiamine and its physiologic roles, thiamine deficiency in pregnancy, its prevalence, its impact on infants and subsequent consequences in them, and highlights the knowledge gaps within these topics.
- Evidence snippets:
  - Snippet 1 (score: 0.979)
    > SLC25A19 encodes mitochondrial thiamine transporter and so far three distinct missense mutations have been discovered affecting this gene (215). The two mutations, G125S and S194P, collectively cause an autosomal recessive disease known as thiamine metabolism dysfunction syndrome-4 [(THMD4) (Bilateral striatal degeneration and progressive polyneuropathy type) (OMIM 613710)] and is characterized by childhood episodic encephalopathy, often associated with a febrile illness, causing transient neurologic dysfunction and a slowly progressive axonal polyneuropathy (216). A third homozygous mutation, G177A, causes a severe autosomal recessive disorder called Amish lethal microcephaly (MCPHA; OMIM 607196). This disease is characterized by microcephaly apparent at birth, markedly delayed

### [2] Clinical and Genetic Studies of Thiamine Metabolism Dysfunction Syndrome 4: Case Series and Review of the Literature
- Authors: M. Samur, G. Gümüş, M. Canpolat, H. Gumuş, H. Per et al.
- Year: 2022
- Venue: Clinical dysmorphology
- URL: https://www.semanticscholar.org/paper/8c442d06663e2c554e8bbcc32d06ae449e45e617
- DOI: 10.1097/MCD.0000000000000411
- PMID: 35102031
- PMCID: 9188987
- Citations: 3
- Summary: Three patients from two different families with normal development, episodic encephalopathy, gait disorder, progressive chronic polyneuropathy characterized by motor difficulties, distal weakness, and hoarseness are reported.
- Evidence snippets:
  - Snippet 1 (score: 0.943)
    > Thiamine metabolism dysfunction syndrome-4 (THMD-4) is an autosomal recessive inherited rare disease (OMIM #613710) characterized by febrile illness associated episodic encephalopathy, leading to transient neurological dysfunction and progressive polyneuropathy. We report three patients from two different families with normal development, episodic encephalopathy, gait disorder, progressive chronic polyneuropathy characterized by motor difficulties, distal weakness, and hoarseness (dysphonia). We identified a homozygous missense c.576G>C, p.(Gln192His) variant in the SLC25A19 gene in both families by whole-exome sequencing. Following genetic diagnosis, thiamine replacement therapy was started, and improvement was observed in all affected patients. We highlight the associated phenotypes of an SCL25A19 mutation leading to clinical features of THMD-4.
  - Snippet 2 (score: 0.932)
    > We present clinical and genetic features of three Turkish THMD-4 patients, with a confirmed pathogenic SLC25A19 variant. Thiamine (vitamin B1) is an essential nutrient that serves as a cofactor for many enzymes, mostly with mitochondrial or peroxisomal localization (Nabokina et al., 2013). SLC25A19 directly encodes a membrane protein called 'mitochondrial thiamine pyrophosphate carrier' which mediates the uptake of thiamine pyrophosphate into mitochondria (Kang and Samuels, 2008;Nabokina et al., 2013). Therefore, Table 2 Spectrum of thiamine-responsive dysfunction syndromes (Kelley et al., 2002, Siu et al., 2010, Marcé-Grau et al., 2019, Palmieri et al., 2020  thiamine metabolism plays a vital role in maintaining the body's energy balance (Dhir et al., 2019).
    > Thiamine metabolism disorders cover a broad spectrum of neurogenetic diseases, mainly divided into two major groups: thiamine-responsive dysfunction syndromes (TRDS; OMIM #PS249270) and thiamine-responsive megaloblastic anemia syndrome (TRMAS). THMD-1 (SLC19A2, OMIM # 603941) is a member of TRMAS and leads to diabetes, megaloblastic anemia, and sensorineural hearing loss (Marcé-Grau et al., 2019). THMD-4 (SLC25A19, OMIM #613710) and the more severe allelic phenotype Amish-type microcephaly THMD-3 (SLC25A19, OMIM #607196) are both members of TRDS (Kelley et al., 2002;Siu et al., 2010). THMD-2 (biotin-responsive basal ganglia disease, SLC19A3, OMIM #607483) and THMD-5 (TPK1, OMIM #606370) are further TRDS that result in episodic encephalopathy, basal ganglia necrosis, dystonia, gait

### [3] Identification and functional analysis of novel SLC25A19 variants causing thiamine metabolism dysfunction syndrome 4
- Authors: Yuanying Chen, Bo-Liang Fang, X. Hu, Ruo-Lan Guo, Jun Guo et al.
- Year: 2021
- Venue: Orphanet Journal of Rare Diseases
- URL: https://www.semanticscholar.org/paper/d68a7067391660a13c915fb9cde7088d287f2f3a
- DOI: 10.1186/s13023-021-02028-4
- PMID: 34587972
- PMCID: 8480130
- Citations: 6
- Summary: Exome sequencing analysis enables molecular diagnosis as well as provides potential etiology and key molecular evidence for the precise diagnosis of and clinical decision-making for a rare disease.
- Evidence snippets:
  - Snippet 1 (score: 0.796)
    > Thiamine metabolism dysfunction syndrome 4 (THMD4, OMIM #613710) is an autosomal recessive inherited disease characterized by bilateral striatal necrosis and progressive polyneuropathy. Patients are usually asymptomatic with normal development until having a febrile illness or viral infection, at which point, the disease rapidly develops and manifests in patients as recurrent episodes of encephalopathy and weakness. The clinical features of patients in the intensive care unit (ICU) are similar to those of acute necrotizing encephalopathy (ANE) [1,2]. However, unlike ANE, which has a high mortality and disability rate, most patients with THMD4 fully recover, although some patients have mild residual weakness. As there are only a few reported cases, the disease is difficult to clinically identify. However, genetic testing is of great significance for guiding the diagnosis of the disease, clinical treatment, and long-term prognosis.
    > The disease is caused by a deficiency of SLC25A19, which encodes the mitochondrial thiamine pyrophosphate (TPP) transporter [3]. To date, only nine cases (Table 1) have been described worldwide [4][5][6][7][8][9][10][11][12][13]. Six variants, namely, c.373G>A (p.Gly125Ser), c.530G>C (p.Gly177Ala), c.576G>C (p.Q192H), c.580T>C (p.Ser194Pro), c.869T>A (p.L290Q), and c.910G>A (p.Glu304Lys), have been reported homozygously in this gene. A variant of SLC25A19 (c.530G>C, p.Gly125Ser) accounts for Amish lethal microcephaly (MCPHA; OMIM #607196), a disorder with a more severe phenotype [8][9][10]14].
  - Snippet 2 (score: 0.720)
    > Background Thiamine metabolism dysfunction syndrome 4 (THMD4, OMIM #613710) is an autosomal recessive inherited disease caused by the deficiency of SLC25A19 that encodes the mitochondrial thiamine pyrophosphate (TPP) transporter. This disorder is characterized by bilateral striatal degradation and progressive polyneuropathy with the onset of fever of unknown origin. The limited number of reported cases and lack of functional annotation of related gene variants continue to limit diagnosis. Results We report three cases of encephalopathy from two unrelated pedigrees with basal ganglia signal changes after fever of unknown origin. To distinguish this from other types of encephalopathy, such as acute necrotizing encephalopathy, exome sequencing was performed, and four novel heterozygous variations, namely, c.169G>A (p.Ala57Thr), c.383C>T (p.Ala128Val), c.76G>A (p.Gly26Arg), and c.745T>A (p.Phe249Ile), were identified in SLC25A19 . All variants were confirmed using Sanger sequencing. To determine the pathogenicity of these variants, functional studies were performed. We found that mitochondrial TPP levels were significantly decreased in the presence of SLC25A19 variants, indicating that TPP transport activities of mutated SLC25A19 proteins were impaired. Thus, combining clinical phenotype, genetic analysis, and functional studies, these variants were deemed as likely pathogenic. Conclusions Exome sequencing analysis enables molecular diagnosis as well as provides potential etiology. Further studies will enable the elucidation of SLC25A19 protein function. Our investigation supplied key molecular evidence for the precise diagnosis of and clinical decision-making for a rare disease.

### [4] Clinical utility gene card for: Trimethylaminuria – update 2014
- Authors: E. Shephard, E. Treacy, I. Phillips
- Year: 2014
- Venue: European Journal of Human Genetics
- URL: https://www.semanticscholar.org/paper/8d624f0839d55a37bb93bdd2eb79288102b49717
- DOI: 10.1038/ejhg.2014.226
- PMID: 25335494
- PMCID: 4538216
- Citations: 28
- Influential citations: 1
- Summary: It is necessary to select patients suitable for germ cell transplants based on prior history, prior to surgery, and on the basis of prior treatment history and once they provide informed consent for surgery.
- Evidence snippets:
  - Snippet 1 (score: 0.790)
    > 1. DISEASE CHARACTERISTICS 1.1 Name of the disease (synonyms) Trimethylaminuria (fish odour syndrome, fish malodour syndrome, stale fish syndrome).
    > 1.2 OMIM# of the disease 602079.
    > 1.3 Name of the analysed genes or DNA/chromosome segments FMO3.
    > 1.4 OMIM# of the gene(s) 136132.

### [5] Utility of Whole Blood Thiamine Pyrophosphate Evaluation in TPK1-Related Diseases
- Authors: E. Bugiardini, S. Pope, R. Feichtinger, O. Poole, A. Pittman et al.
- Year: 2019
- Venue: Journal of Clinical Medicine
- URL: https://www.semanticscholar.org/paper/46bd34085e0d0e9085149c6414a22e5589af24eb
- DOI: 10.3390/jcm8070991
- PMID: 31288420
- PMCID: 6679130
- Citations: 18
- Influential citations: 2
- Summary: The clinical and bioinformatics challenges to diagnosing rare genetic disorders and the continued utility of biochemical analyses, despite major advances in DNA sequencing technology, when investigating novel, potentially disease-causing, genetic variants are highlighted.
- Evidence snippets:
  - Snippet 1 (score: 0.783)
    > We report a new case of TPK1-related disease and highlight the clinical and diagnostic challenges of these potentially treatable disorders.
    > Inherited diseases of thiamine metabolism impair the transport and activation of thiamine.
    > Thiamine exists in various phosphorylated states: unphosphorylated thiamine; thiamine monophosphate (TMP); thiamine diphosphate/pyrophosphate (TPP); and thiamine triphosphate (TTP) (Figure 3A).TPP is the active form of thiamine and acts as an important co-factor for several enzymes that play a major role in energy metabolism, including pyruvate dehydrogenase complex.Four primary genetic defects of thiamine metabolism are reported which impair different stages of thiamine transport or activation (Figure 3B).These include: (1) thiamine responsive megaloblastic anaemia (SLC19A2); (2) thiamine metabolism dysfunction syndrome 2 (biotin-or thiamine-responsive encephalopathy type 2, SLC19A3); (3) thiamine metabolism dysfunction syndrome 5 (episodic encephalopathy type, TPK1); and (4) thiamine metabolism dysfunction syndrome 4 (progressive polyneuropathy type, SLC25A19).
    > SLC19A3-, TPK1-, and SLC25A19-related disorders present primarily with nervous system phenotypes that are difficult to distinguish from isolated mitochondrial encephalopathy.However, early recognition is important so that treatment with thiamine can be initiated.To facilitate this process, diagnostic criteria have recently been established [5].Unfortunately, given their rarity, only limited data concerning TPK1-related diseases exists; only 13 patients are reported [5][6][7][8][9][10].The majority of cases exhibited early onset, recurrent encephalopathic episodes, frequently triggered by infection, followed by ataxia, epilepsy, pyramidal signs, and dystonia.One family presented with progressive dystonia without recurrent encephalopathic episodes [10].

### [6] Functional analysis of the third identified SLC25A19 mutation causative for the thiamine metabolism dysfunction syndrome 4
- Authors: R. Bottega, Maria Dolores Perrone, K. Vecchiato, A. Taddio, Subrata Sabui et al.
- Year: 2019
- Venue: Journal of human genetics
- URL: https://www.semanticscholar.org/paper/d1bf77bf9e71e7df77fee273e8dfbc574fb57da0
- DOI: 10.1038/s10038-019-0666-5
- PMID: 31506564
- PMCID: 6886476
- Citations: 21
- Influential citations: 1
- Summary: Findings support the pathogenetic role of Q192H (c.576G>C) mutation on SLC25A19 gene, and despite in other patients the thiamine supplementation leaded to a substantial improvement of peripheral neuropathy, this patient did not show a clinical improvement.
- Evidence snippets:
  - Snippet 1 (score: 0.751)
    > Thiamine metabolism dysfunction syndrome-4 (THMD4) includes episodic encephalopathy, often associated with a febrile illness, causing transient neurologic dysfunction and a slowly progressive axonal polyneuropathy. Until now only two mutations (G125S and S194P) have been reported in the SLC25A19 gene as causative for this disease and a third mutation (G177A) as related to the Amish lethal microcephaly. In this work, we describe the clinical and molecular features of a patient carrying a novel mutation (c.576G>C; Q192H) on SLC25A19 gene. Functional studies on this mutation were performed explaining the pathogenetic role of c.576G>C in affecting the translational efficiency and/or stability of hMTPPT protein instead of the mRNA expression. These findings support the pathogenetic role of Q192H (c.576G>C) mutation on SLC25A19 gene. Moreover, despite in other patients the thiamine supplementation leaded to a substantial improvement of peripheral neuropathy, our patient did not show a clinical improvement.

### [7] Thiamine pyrophosphokinase deficiency: report of two Chinese cases and a literature review
- Authors: Dan Zhao, M. Liu, Hua-Fang Jiang, Tianyu Song, Chao-Long Xu et al.
- Year: 2023
- Venue: Frontiers in Pediatrics
- URL: https://www.semanticscholar.org/paper/ad6ebc14ed886b692217ac309c0f1c6b8657103b
- DOI: 10.3389/fped.2023.1173787
- PMID: 37622082
- PMCID: 10446836
- Citations: 6
- Summary: Two cases of TPK deficiency with completely different phenotypes and different therapeutic effects are described, and 26 cases of previously reported cases were retrospectively reviewed to improve the understanding of the clinical and genetic features of the disease.
- Evidence snippets:
  - Snippet 1 (score: 0.751)
    > Thiamine (or vitamin B1) and its phosphorylate derivatives, thiamine monophosphate (TMP), thiamine pyrophosphate diphosphate (TPP), and thiamine triphosphate (TTP), are involved in energy metabolism and synthesis of nucleic acids, antioxidants, lipids, and neurotransmitters (1,2).Different derivatives and metabolic pathways of thiamine are shown in Figure 1.
    > Four genes, SLC19A3 (OMIM#606152), SLC25A19 (OMIM#606521), SLC19A2 (OMIM # 603941), and TPK1 (OMIM#614458), are associated with thiamine metabolic disorders.Three of the genes SLC19A3, TPK1, and SLC25A19, are associated with acute encephalopathy, basal ganglia disease, and lactic acid accumulation caused by brain energy failure (3).Thiamine Metabolism Syndrome 5 (OMIM#614458) caused by TPK1 gene variants is a congenital thiamine metabolic disorder with a highly variable phenotype.The human TPK1 gene (hTPK1) is located on 7q35 with a full-length cDNA of 2,439 bp and encodes a protein composed of 243 amino acids.It contains nine exons and encodes proteins starting from the second exon.Thiamine pyrophosphate kinase 1 encoded by the TPK1 gene plays an important role as a thiamine activator in cells.TPK protein functions as a dimer, containing only one domain, and further enters mitochondria to play a role in oxidative phosphorylation of pyro phosphorylating thiamine into thiamine pyrophosphate (TPP) (4).TPP is an active form of thiamine and a key cofactor of several enzymes that play major roles in energy metabolism (5,6).

### [8] Mondo: integrating disease terminology across communities
- Authors: N. Vasilevsky, S. Toro, N. Matentzoglu, J. Flack, K. Mullen et al.
- Year: 2025
- Venue: Genetics
- URL: https://www.semanticscholar.org/paper/1a94d2f7d11dc05a2339cec5ce393bc77ee1fc6a
- DOI: 10.1093/genetics/iyaf215
- PMID: 41052288
- PMCID: 13050200
- Citations: 72
- Influential citations: 5
- Summary: The Mondo disease ontology is a community-driven, open-source, unified disease classification system that harmonizes diverse terminologies into a consistent, computable framework and ensures that the ontology remains adaptable to the evolving needs of biomedical research and clinical communities, as well as the knowledge providers.
- Evidence snippets:
  - Snippet 1 (score: 0.737)
    > One challenge in integrating disease terminologies is the lack of consensus between different experts on naming, definition, and classification. For example, clinicians often focus more on phenotypic features, while geneticists prefer gene-based naming and patient groups more often use everyday language to refer to diseases. Mondo's goal is to accommodate a wide range of use cases and perspectives (Thaxton et al. 2024) with both rigor and transparency.
    > Disease names also evolve due to cultural, biological, and patient-driven factors. As understanding of a disease deepens, names may change to reflect new scientific knowledge as in cases like "Lou Gehrig disease" (now amyotrophic lateral sclerosis (MONDO:0004976)), or address cultural concerns, such as "Wegener syndrome" (now granulomatosis with polyangiitis (MONDO:0012105)).
    > Mondo aims to reflect all community preferences for disease naming without arbitrating official names. For each disease, we provide a list of synonyms and track their provenance. We also allow community-specific preferred names, such as "ERF-related craniosynostosis" (MONDO:0010929), which is the dyadic name preferred by ClinGen. Additional exact synonyms for this term include "craniosynostosis 4", "craniosynostosis caused by mutation in ERF", "craniosynostosis type 4" and "ERF craniosynostosis". This approach ensures Mondo serves a wide range of communities.

### [9] Human Metalloenzymes Are Disproportionately Linked to Disease: The HEAM Structural Annotation Resource
- Authors: Elizabeth H. Miller, Samuel Lim, Matthew M. Copeland, J. Slusky
- Year: 2026
- Venue: bioRxiv
- URL: https://www.semanticscholar.org/paper/ce9bbd98e7f1d66275190c573ffe383143b5da82
- DOI: 10.64898/2026.10.09.758104
- Summary: HEAM (the Human Enzymatic Annotation of Metalloproteins), a structurally annotated dataset of 1,933 human metalloenzymes and 1,171 non-catalytic metalloproteins, is introduced and it is shown that human metalloproteins are significantly enriched in KEGG disease pathways relative to the human proteome and in ClinVar pathogenic variants.
- Evidence snippets:
  - Snippet 1 (score: 0.735)
    > In ClinVar, a single disease can be represented by multiple names (e.g., "Lynch syndrome" is also known as "Hereditary nonpolyposis colon cancer" and "Hereditary nonpolyposis colorectal carcinoma"). Each pathogenic variant entry may be linked to one or more disease names, each carrying phenotype identifiers from one or more resources within the ClinVar dataset (e.g., MONDO 32 , Orphanet 33 ). To reduce redundancy, disease names were consolidated using MONDO disease identifiers. MONDO organizes diseases into a hierarchical ontology in which more specific disease names are the children of broader parent names, and each name is associated with recognized synonyms.
    > For each disease name with a MONDO identifier, that identifier was used, and other identifiers listed for the same disease name were not considered further. For each disease name without a MONDO identifier, the MONDO ontology file, "mondo.obo", (June 2026) was searched to determine whether the disease name was listed as a synonym or as an obsolete term mapped to a current MONDO identifier. If so, the corresponding MONDO identifier was used; otherwise, the disease name was retained under its original source identifier(s).
    > For each pathogenic variant, the set of MONDO identifiers collected across its associated disease name entries was reduced to the most specific disease names using the MONDO ontology graph: any MONDO identifier that was an ancestor of another identifier in the same set was discarded, retaining only the most specific terms. This was done using obonet v.1.3.0 34 and NetworkX v.3.2.1 35 to parse and traverse the MONDO graph.
    > Following MONDO-based disease name consolidation, each disease name and the number of associated protein-pathogenic variant pairs were recorded for further consolidation of remaining synonymous disease names. Protein-pathogenic variant pairs, rather than variants alone, were counted because a single gene can correspond to multiple distinct proteins in the dataset. This consolidation condensed 17,646 disease names to 12,905 disease names.

### [10] Mitochondrial transport and metabolism of the vitamin B‐derived cofactors thiamine pyrophosphate, coenzyme A, FAD and NAD +, and related diseases: A review
- Authors: F. Palmieri, M. Monné, G. Fiermonte, L. Palmieri
- Year: 2022
- Venue: Iubmb Life
- URL: https://www.semanticscholar.org/paper/dd4794f1c53b8fbe414c579cfd08c258499b42f7
- DOI: 10.1002/iub.2612
- PMID: 35304818
- PMCID: 9311062
- Citations: 73
- Influential citations: 1
- Summary: The mitochondrial transport, metabolism and diseases of the cofactors thiamine pyrophosphate, coenzyme A, FAD and NAD+ are the focus of this review.
- Evidence snippets:
  - Snippet 1 (score: 0.729)
    > Several diseases, both acquired and genetic, caused by alterations in genes encoding thiamine transporters, thiamine-converting and ThPP-dependent enzymes, have been described. Insufficient intake of thiamine causes beriberi and Wernicke's encephalopathy. 119 Diseasecausing mutations have been found in SLC19A2, SLC19A3, SLC44A44 and TPK1 as well as in the E1 subunits of the mitochondrial ThPP-dependent enzymes PDHc, OGDHc, OADHc and BCKDHc. 120 SLC25A19 (TPC) deficiency is caused by mutations in the gene encoding the mitochondrial ThPP importer. Until now, two autosomal recessive disorders have been disclosed: Amish microcephaly (OMIM 607196) and thiamine metabolism dysfunction syndrome 4 (progressive polyneuropathy type, OMIM 613710). Amish microcephaly is the more severe form and is caused by the mutation p. Gly177Ala, which affects a highly conserved residue of the second signature motif sequence. The recombinant protein harbouring this mutation was found to display a negligible transport activity in proteoliposomes by the EPRA method. 8,121 This mutation has been traced back several generations in Amish family in Pennsylvania. 121 mish microcephaly symptoms are severe congenital microcephaly, 2-oxoglutaric aciduria and premature death in many patients. In an attempt to create an animal model for SLC25A19 deficiency, mice with the single knockout of this gene appeared normal, whereas the double knockout displayed mitochondrial ThPP and ThMP depletion, embryonic lethality, brain malformations and anaemia. 8 The diminished mitochondrial ThPP content caused reduced OGDHc and PDHc activities resulting in 2-oxoglutaric aciduria and accumulation of lactate.

### [11] Biotin-Thiamine-Responsive Basal Ganglia Disease in Children: A Treatable Neurometabolic Disorder
- Authors: A. Saini, S. Sharma
- Year: 2021
- Venue: Annals of Indian Academy of Neurology
- URL: https://www.semanticscholar.org/paper/4a9476dcf3fe416465f21652c76b9382c775496e
- DOI: 10.4103/aian.AIAN_952_20
- PMID: 34220059
- PMCID: 8232498
- Citations: 11
- Influential citations: 1
- Summary: A brief overview of the disorder is provided and the initiation of high-dose biotin and thiamine in infants and children with unexplained encephalopathy and basal ganglia involvement is emphasized.
- Evidence snippets:
  - Snippet 1 (score: 0.726)
    > Acquired conditions associated with thiamine deficiency Infantile beriberi Wernicke's encephalopathy Inherited disorders associated with thiamine dysfunction Thiamine-responsive megaloblastic anemia syndrome (SLC19A2-associated thiamine metabolism dysfunction syndrome 1) Biotin thiamine-responsive basal ganglia disease (SLC19A3-associated thiamine metabolism dysfunction syndrome 2) SLC25A19-associated disorders Thiamine metabolism dysfunction syndrome 3 (microcephaly Amish type) Thiamine metabolism dysfunction syndrome 4 (bilateral striatal degeneration and progressive polyneuropathy type) Episodic encephalopathy phenotype (TPK1-associated thiamine metabolism dysfunction syndrome 5)
    > blood and urine. The excretion of organic acids in the urine in BTBGD is variable. It may reflect high concentrations of isobutyric, 2-hydroxy-isovaleric, 2,4-di-hydroxybutyric, 3-hydroxybutyric, α-keto glutaric, 2-hydroxyglutaric, glutaric, succinic, 2-ketoadipic and 4-hydroxy-phenyl lactic acids. [1,14] lasma elevations of alanine, leucine, and isoleucine have also been reported. [11,16] Muscle histology and electron transport chain complex activities are normal.

### [12] Inherited disorders of vitamin metabolism.
- Authors: B. Plecko
- Year: 2025
- Venue: European journal of paediatric neurology : EJPN : official journal of the European Paediatric Neurology Society
- URL: https://www.semanticscholar.org/paper/33d36edbcdfb86987e7fab9beb1b65acc5748e41
- DOI: 10.1016/j.ejpn.2025.02.008
- PMID: 40096763
- Citations: 3
- Summary: Current knowledge of the clinical presentation, biomarkers and specific treatment of inborn errors of vitamin metabolism is reviewed, why child neurologists should have vitamins in their pockets is illustrated and why child neurologists should have vitamins in their pockets.
- Evidence snippets:
  - Snippet 1 (score: 0.716)
    > Amish lethal microcephaly [19,20] (OMIM 607196) and bilateral striatal necrosis (OMIM 613710) are caused by mutations in the mitochondrial thiamine transporter SLC25A19 gene. A number of patients have been described with various SLC25A19 mutations outside the Amish community with bilateral striatal necrosis or brain malformation, peripheral polyneuropathy but a normal head circumference with variable response to thiamine supplementation [21].

### [13] Recapitulation and Retrospective Prediction of Biomedical Associations Using Temporally-enabled Word Embeddings
- Authors: Ji-Ho Park, A. Lopez-Marquez, A. Puranik, Ajit Rajasekharan, M. Aravamudan et al.
- Year: 2019
- Venue: bioRxiv
- URL: https://www.semanticscholar.org/paper/d7056dd1a2f098c6bb1f1f48a5801aba5297599a
- DOI: 10.1101/627513
- Citations: 8
- Summary: An approach for synthesizing biomedical knowledge based on a combination of word-embeddings and select cooccurrences that can provide robust biomedical hypotheses at a much faster pace than current standard practices is presented.
- Evidence snippets:
  - Snippet 1 (score: 0.714)
    > For every disease represented in the OMIM disease-gene pairs, we mapped the full disease name provided by OMIM to the relevant preferred name token for that disease. Mapping to the relevant preferred name token was necessary since tokens serve as the input to queries in our approach, and the preferred name token was required for extracting synonym tokens. When we were unable to map the full disease name, we attempted to map part of the full disease name to the relevant preferred name token (e.g. we mapped "rhabdomyosarcoma, embryonal, 1" to "embryonal rhabdomyosarcoma"). After identifying the preferred name token, we extracted all synonym tokens that were associated to that disease. We then removed any synonym tokens with a fewer than 1,000 occurrences in the core corpus, since we have observed that for tokens with fewer than 1,000 occurrences are insufficiently robust. We additionally removed synonym tokens that were shared with other diseases or genes, or were otherwise ambiguous. In total, we identified the disease preferred name token for 3,487 disease-gene pairs comprising 3,187 unique diseases and 2,618 unique genes.
    > For every gene represented in the OMIM disease-gene pairs, we similarly identified the preferred name token for that gene and all synonym tokens that were associated to that gene, including the HGNC symbol. We removed all synonym tokens with fewer than 1,000 occurrences in the core corpus, and all ambiguous synonym tokens. In total, we identified the gene preferred name token for 4,986 disease-gene pairs, comprising 4,643 unique diseases and 3,601 unique genes.

### [14] The Relevance of Thiamine Evaluation in a Practical Setting
- Authors: Federico Pacei, A. Tesone, Nazzareno Laudi, Emanuele Laudi, A. Cretti et al.
- Year: 2020
- Venue: Nutrients
- URL: https://www.semanticscholar.org/paper/21c204949575ff9c7793089bbcc86ac994df5862
- DOI: 10.3390/nu12092810
- PMID: 32933220
- PMCID: 7551939
- Citations: 39
- Influential citations: 2
- Summary: The execution of both an adequate preoperative nutritional assessment, which includes thiamine evaluation, and a close nutritional follow up to avoid a nutrient deficit in the postoperative period is strongly recommended.
- Evidence snippets:
  - Snippet 1 (score: 0.713)
    > Episodes of encephalopathy are caused by a substantially reduced capacity of mutant neuronal cells to increase SLC19A3 expression, necessary to adapt to stress conditions [21].
    > SLC25A19 defect: Thiamine metabolism dysfunction syndrome-4 (THMD4) represents an autosomal recessive ultrarare metabolic disorder characterized by childhood onset of episodic encephalopathy, often associated with a febrile illness, and causing transient neurologic dysfunction. Until now only two mutations (G125S and S194P) have been reported in the SLC25A19 gene as causative for this disease and a third mutation (G177A) as related to the Amish lethal microcephaly [22]. Brain imaging during the acute episodes shows lesions consistent with bilateral striatal degeneration or necrosis [17,23]. TPK1-related disease: TPK1 mutations are a rare, but potentially treatable, cause of thiamine deficiency. Thiamine pyrophosphokinase 1 (hTPK1, EC2.7.6.2) converts free thiamine to active thiamine pyrophosphate (TPP). Early recognition is, therefore, crucial given the potential benefits of thiamine supplementation. However, diagnosis of TPK1-related diseases is often delayed because of the clinical overlap with other metabolic diseases, including Leigh syndrome. TPK1-related disease presents recurrent episodes of postinfectious encephalopathy. Patients with this mutation could also experience epilepsy, learning difficulties, sensorineural hearing loss, spasticity and dysphagia. Consequently, patients often undergo numerous investigations, including muscle and skin biopsies, prior to receiving a molecular diagnosis [17].
    > Thiamine is found in four forms in the human body, free thiamine and three phosphorilated forms: mono-(ThMP), di-(ThDP) and triphosphate (ThTP) [5,24,25].
    > The metabolically active form, constituting 80% of total body thiamine is ThDP, which is also called thiamine pyrophosphate (TPP).

### [15] Case report of two affected siblings in a family with thiamine metabolism dysfunction syndrome 5: a rare, but treatable neurodegenerative disease
- Authors: Xiao-Yan Li, Zhi-Xin Huang, Yong Chen, Xiaolan Sun, Zhao-Shi Yi et al.
- Year: 2022
- Venue: BMC Neurology
- URL: https://www.semanticscholar.org/paper/a374e21b9e7ef0dda094a1edd7b56cf0a55fd4dd
- DOI: 10.1186/s12883-022-02887-9
- PMID: 36175994
- PMCID: 9520874
- Citations: 4
- Summary: Thiamine metabolism dysfunction syndrome 5 is a rare, but treatable neurodegenerative disease, the clinical phenotype ranges from mild to severe, and massive-dose of thiamine supplementation may ameliorate the course of TPK1 deficiency.
- Evidence snippets:
  - Snippet 1 (score: 0.709)
    > themitochondria, cytosol, and peroxisomes. Many eukaryotes included humans only taken up it from nutrition. Five disorders of thiamine transport or metabolism have been identifed. Thiamine metabolism dysfunction syndrome 1 was caused by SLC19A2 mutations (coding for thiamine transporter-1 dysfunction), thiamine metabolism dysfunction syndrome 2 was caused by SLC19A3 mutations (coding for thiamine transporter-1 dysfunction), thiamine metabolism dysfunction syndrome 3 and thiamine metabolism dysfunction syndrome 4 was caused by SLC25A19 mutations (coding for mitochondrial thiamine pyrophosphate carrier carrier) [1]. Thiamine metabolism dysfunction syndrome 5 (THMD5) is an uncommon subtype of the disorders due to mutations in TPK1 (coding for thiamine pyrophosphokinase 1, TPK1), which was first described in five patients from three families by Mayr JA et al. in 2011 [2].
    > Thiamine pyrophosphokinase 1(TPK1) is a cellular enzyme that catalyzes the conversion of thiamine to thiamine pyrophosphateen (TPP), coded by TPK1 on chromosome 7q35. The length of amino acid of TPR1 is 243. TPP is a cofactor for the pyruvate dehydrogenase complex, branched chain 2-oxo acid dehydrogenase complex, and the oxoglutarate dehydrogenase complex in the mitochondrion. TPP also is a cofactor for the cytosolic transketolase and the peroxisomal 2-hydroxyacyl-CoA lyase 1 in the cytoplasm [1,3,4]. Homozygous or compound heterozygous mutations in the TPK1 gene result in thiamine metabolism dysfunction, and final manifested THMD5 [2].

### [16] Curating genomic disease-gene relationships with Gene2Phenotype (G2P)
- Authors: T. Yates, Morad Ansari, L. Thompson, S. Hunt, E. Cibrián-Uhalte et al.
- Year: 2024
- Venue: Genome Medicine
- URL: https://www.semanticscholar.org/paper/b94151a08b8e0d934d4589649c4e344e2542fbc3
- DOI: 10.1186/s13073-024-01398-1
- PMID: 39506859
- PMCID: 11539801
- Citations: 23
- Influential citations: 2
- Summary: In-depth disease curation using this process will prove useful in applications including in diagnostics, research and development of targeted therapeutics, and for precise definition of the molecular basis of disease.
- Evidence snippets:
  - Snippet 1 (score: 0.702)
    > Genetic disease naming is a complex topic, in part reflecting the evolution in knowledge from clinical descriptions to molecular diagnosis. Conditions which have been well-defined clinically in the past may be known by an eponymous name such as Noonan syndrome [24]. However, this naming system does not reflect the molecular basis of disease. This is especially true for conditions such as Noonan, where a similar phenotype is now known to result from variants in multiple genes. The dyadic naming system suggested by Biesecker et al. [25] aims to address these issues by including a gene symbol with a phenotypic descriptor-for example, PTPN11-related Noonan syndrome. Ideally, a precise clinically relevant phenotypic descriptor is used. For example, AMOTL1-related orofacial clefting, cardiac anomalies, and tall stature.
    > G2P records disease names following this dyadic approach. However, the process of naming a condition is not straightforward. We recognise that an international collaborative approach is needed to address this topic, as other curation resources may define diseases differently, or use an alternate naming convention [7]. If a disorder has been named-in a compatible format-by another group, G2P aims to use this name, to enhance standardisation across resources. In some cases, the gene symbol may be added to an existing disease name to maintain the dyadic structure. Mapping to other resources is added, where available, for example to OMIM (Online Mendelian Inheritance in Man) Morbid IDs and Mondo IDs [26,27]. Disease synonyms from these and other sources are also included.
    > G2P is updated at least monthly with information from the latest research publications. Many newly defined conditions do not have a recognised disease name. In this case, the curation group agrees on a dyadic name reflecting the most pertinent phenotypic features and plans to submit these for Mondo accessioning to enable reuse.

### [17] Thiamine Deficiency Syndrome (Rogers Syndrome) with Recurrent Thrombosis and Pulmonary Embolism with a Novel Mutation
- Authors: J. ur Rehman, Naif I. Aljohani, Nassani Momin, S. Muddassir, Y. Hawsawi
- Year: 2021
- Venue: Oman Medical Journal
- URL: https://www.semanticscholar.org/paper/2376eb5d77b755008d7c0f2a7ec1ca60a22267f1
- DOI: 10.5001/omj.2022.39
- Citations: 1
- Summary: A case of Rogers syndrome is reported in a woman with recurrent thrombosis and pulmonary embolism, and the underlying causative mutation is examined using next-generation sequencing.
- Evidence snippets:
  - Snippet 1 (score: 0.693)
    > Thiamine responsive megaloblastic anemia is a rare disorder and the phenotype associated with this syndrome comprises sensorineural hearing loss and insulin dependent diabetes mellitus (7).
    > Other clinical associations include optic atrophy, congenital heart disease and short stature(2). TRMA syndrome was first described by Rogers et al. in 1969 and was thus named as Rogers syndrome (7). Later, Viana and Carvalho in 1978 (8), Haworth et al. in 1982 (9), and Mandel et al. in 1984 (10) also reported this syndrome. Several mutations were identified as causative driver mutations in many diseases (11,12). The genetic mutation typically described in patients with this phenotype is a homozygous mutation in SLC19A2 [2], which encodes a thiamine responder protein in chromosome 1q23.3. The inheritance is reported to follow an autosomal recessive pattern (9); the age of presentation or diagnoses could be as early as 3 months (10), but some patients are diagnosed after the age of 6 years (10). Mutations in other genes including SLC19A3 (13), SLC25A19 (14), and TPK1 have also been described to affect thiamine metabolism. These mutations usually are associated with different phenotypes, including encephalopathies and polyneuropathy syndromes.
    > Our patient showed the typical phenotype of Rogers's syndrome: thiamine responsive megaloblastic anemia, sensorineural hearing loss, and type 1 diabetes mellitus.
    > We then performed next generation sequencing, which identified a mutation in the TPK1 gene (TPK1:NC_000007.13 (TPK1_v002):c.613+39T>C). TPK1 is a protein-coding gene and mutations in this gene cause thiamine metabolism dysfunction syndrome and megaloblastic anemia. Its related pathways include metabolism of water-soluble vitamins.
    > Although the phenotype of our patient was consistent with that of Rogers syndrome, she did not harbor the typically associated mutation in SLC19A3.

### [18] Diseases Caused by Mutations in Mitochondrial Carrier Genes SLC25: A Review
- Authors: F. Palmieri, P. Scarcia, M. Monné
- Year: 2020
- Venue: Biomolecules
- URL: https://www.semanticscholar.org/paper/5593c79f00e355758d25769c3a39957c59ccdf66
- DOI: 10.3390/biom10040655
- PMID: 32340404
- PMCID: 7226361
- Citations: 117
- Influential citations: 5
- Summary: All the mitochondrial carrier-related diseases known until now are reviewed, focusing on the connections between the molecular basis, altered metabolism, and phenotypes of these inherited disorders.
- Evidence snippets:
  - Snippet 1 (score: 0.685)
    > Patients suffering from the disorder Amish microcephaly have severe congenital microcephaly, 2-oxoglutaric aciduria, and often premature death. The traits of this disease were traced back in many generations of Amish families in Lancaster County (Pennsylvania) and linked to a mutation in SLC25A19 causing the substitution p.Gly177Ala in its gene product [123]. Later, eight patients aged 3-20 years with less severe symptoms, such as increased lactate levels in cerebrospinal fluid or serum, chronic progressive polyneuropathy and fever-triggered acute episodes of flaccid paralysis and encephalopathy with bilateral striatal necrosis, were associated with five other mutations in SLC25A19 [124][125][126][127]. This form of SLC25A19 deficiency was classified as thiamine metabolism dysfunction syndrome 4 (progressive polyneuropathy type).
    > SLC25A19 encodes the thiamine pyrophosphate carrier TPC1 that transports thiamine pyrophosphate, thiamine monophosphate, and deoxynucleotides [123,128,129] as its homologue in S. cerevisiae Tpc1p [130]. The knockout of SLC25A19 in the mouse causes depletion of mitochondrial thiamine pyrophosphate, embryonic lethality, brain malformations, and anemia [129]. It is therefore likely that the major symptoms of SLC25A19 deficiency are due to lack of mitochondrial import of thiamine pyrophosphate, which is formed in the cytoplasm from thiamine absorbed in the intestine, in exchange for intramitochondrial thiamine monophosphate (Figure 3). Mitochondrial thiamine pyrophosphate is an essential cofactor of three mitochondrial enzymes: pyruvate dehydrogenase, branched chain ketoacid dehydrogenase and 2-oxoglutarate dehydrogenase.

## Notes

- This provider combines `search_papers_by_relevance` with `snippet_search`.
- No synthesis or second-stage model call is performed.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 33 |
| Resolved | 31 |
| Unresolved (possible confabulation) | 2 |
| Unverifiable | 0 |
| References weighed for topical relevance | 31 |
| On topic | 16 |
| Off topic | 1 |

### Unresolved references

These identifiers did not resolve to a record and may be fabricated. A lookup that failed for transport reasons is indistinguishable from one that failed because the record does not exist, so spot-check before acting on them:

- `DOI:10.3389/fnut.2023.1080611` (1 mention) - Identifier did not resolve to a record
- `DOI:10.1093/genetics/iyaf215` (1 mention) - Identifier did not resolve to a record

### References that may not be about this subject

These identifiers resolve, so they are not fabrications, but the records they resolve to share almost none of this report's vocabulary. That is a clue and not a verdict - a paper can be relevant in ways its title and abstract do not spell out - so read them before deciding:

- `PMID:37153911` (1 mention) - Thiamine deficiency in pregnancy and lactation: implications and present perspectives.
  - shared terms: thiamine

Weighed against this report's own most characteristic terms: `disease`, `snippet`, `syndrome`, `thiamine`, `year`, `url`, `venue`, `gene`, `metabolism`, `score`, `dysfunction`, `disorder`, `slc25a19`, `patient`, `clinical`, `mutation`, `encephalopathy`, `associated`, `phenotype`, `genetic`.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 3 |
| Resolved | 3 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 0 |
| Terms whose name was checked | 1 |
| Terms named correctly | 1 |
| Terms named as a **different** term | 0 |

Every term resolved, and every label the report gave matched.