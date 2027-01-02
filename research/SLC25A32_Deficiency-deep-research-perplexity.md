---
provider: perplexity
model: sonar-deep-research
cached: false
start_time: '2027-01-02T06:24:19.513169'
end_time: '2027-01-02T06:30:30.030681'
duration_seconds: 370.52
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: SLC25A32 Deficiency
  mondo_id: MONDO:0014795
  category: Mendelian
  causal_genes: SLC25A32
  omim_id: OMIM:616839
  synonyms: mitochondrial FAD transporter deficiency; MFT deficiency
provider_config:
  timeout: null
  max_retries: 3
  parameters:
    allowed_domains: []
    reasoning_effort: medium
    search_domain_filter: []
    return_citations: true
    temperature: 0.0
citation_count: 43
reference_validation:
  total_references: 13
  verified: 13
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  relevance_assessed: 13
  on_topic: 10
  validator_version: 0.8.0
term_validation:
  total_terms: 14
  verified: 12
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 12
  labels_matching: 11
  labels_variant: 1
  not_configured: 1
  not_configured_terms:
  - ORPHA:394532
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** SLC25A32 Deficiency
- **MONDO ID:** MONDO:0014795 (if available)
- **Causal gene(s):** SLC25A32
- **OMIM:** OMIM:616839
- **Synonyms:** mitochondrial FAD transporter deficiency; MFT deficiency
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **SLC25A32 Deficiency** covering all of the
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

# SLC25A32 Deficiency (Mitochondrial FAD Transporter Deficiency)

SLC25A32 deficiency is a rare autosomal recessive mitochondrial disorder caused by biallelic pathogenic variants in the solute carrier family 25 member 32 gene SLC25A32, HGNC:29683 (solute carrier family 25 member 32).[21] The disease encompasses a spectrum of phenotypes that include riboflavin‑responsive exercise intolerance, neuromuscular disease resembling secondary multiple acyl‑CoA dehydrogenase deficiency (MADD), hypoketotic hypoglycemia without overt myopathy, and, in its most severe embryonic form, cranial neural tube defects (NTDs).[6][8][17][19][4][34] At the molecular level, SLC25A32 encodes a mitochondrial inner membrane carrier that transports flavin adenine dinucleotide (FAD, CHEBI:24040 (flavin adenine dinucleotide)) into the mitochondrial matrix and thereby supports the function of a wide range of FAD‑dependent enzymes involved in fatty‑acid β‑oxidation, the electron transport chain, amino acid and choline metabolism, and folate‑mediated one‑carbon metabolism.[5][14][34] Human and mouse data now converge on a coherent pathophysiological model in which impaired mitochondrial FAD import leads to a secondary MADD‑like biochemical profile, energy failure in skeletal muscle and liver, and disruption of mitochondrial one‑carbon metabolism during neurulation, with riboflavin (CHEBI:17015 (riboflavin)) supplementation able to rescue many postnatal clinical features but not severe embryonic defects.[6][8][17][19][4][26][34]  

## 1. Disease Information

### 1.1 Definition and nosology

SLC25A32 deficiency is a Mendelian metabolic myopathy and fatty‑acid oxidation disorder caused by germline biallelic loss‑of‑function or severely hypomorphic variants in SLC25A32 on chromosome 8q22.3, which encodes a mitochondrial carrier that functions as the mitochondrial FAD transporter and participates in folate‑related one‑carbon metabolism.[5][11][21][34] Clinically, it was first recognized as “riboflavin‑responsive exercise intolerance” (RREI) in a 14‑year‑old girl with recurrent exertional fatigue, MADD‑like acylcarnitine abnormalities, ragged‑red fibers, and dramatic improvement on oral riboflavin.[6][11] Subsequent reports broadened the phenotype to severe neuromuscular disease with ataxia and myoclonus, hypoketotic hypoglycemia without neuromuscular manifestations, and embryonic lethal cranial NTDs, all attributable to SLC25A32 dysfunction.[8][17][19][4][34][35]  

At the disease‑ontology level, the condition is captured in MONDO:0014795 (exercise intolerance, riboflavin‑responsive) with autosomal recessive inheritance and material basis in germline mutation in SLC25A32.[3] MedGen catalogs this entity under “exercise intolerance, riboflavin‑responsive” (C4225187) and explicitly links it to SLC25A32 at 8q22.3 and OMIM phenotype number 616839.[2][7][15][2] OMIM entry 616839 describes “?Exercise intolerance, riboflavin‑responsive” and assigns a number sign to indicate that biallelic SLC25A32 mutations are causative.[11] Orphanet lists SLC25A32 among the genes with disease‑causing germline mutations for “Multiple acyl‑CoA dehydrogenase deficiency, mild type” (ORPHA:394532), reflecting the fact that its biochemical signature mimics late‑onset MADD.[1][18]  

The disease is also described in biochemical and genetic reviews as “mitochondrial FAD‑transporter deficiency” or “mitochondrial FAD transporter deficiency,” and is grouped among disorders of mitochondrial fatty‑acid oxidation due to impairment of cofactor availability rather than primary defects of the dehydrogenases themselves.[22][26][37] A comprehensive review of mitochondrial carrier gene diseases lists SLC25A32 deficiency as a distinct entity characterized by riboflavin‑responsive neuromuscular disease, underlining its recognition as a specific mitochondrial carrier disorder within the SLC25 family.[28]  

### 1.2 Identifiers and classification

Multiple identifier systems partially capture SLC25A32 deficiency, usually under the label of riboflavin‑responsive exercise intolerance or MADD‑like disease. OMIM assigns phenotype number 616839 to riboflavin‑responsive exercise intolerance due to SLC25A32 mutations, and links it to SLC25A32 gene entry 138480.[11] MedGen C4225187 (exercise intolerance, riboflavin‑responsive) links to the same OMIM entry and to MONDO:0014795, with autosomal recessive inheritance specified.[2][3][15][2] Orphanet’s disease entry for Multiple acyl‑CoA dehydrogenase deficiency, mild type (ORPHA:394532) lists SLC25A32 among causative genes of this subtype, though it does not yet separate SLC25A32 deficiency as a distinct nosological unit.[1][18]  

ICD‑10 classifies MADD under E71.3 (“Disorders of fatty‑acid metabolism”), and Orphanet assigns ICD‑10 E71.3 and ICD‑11 5C52.01 to “Multiple acyl‑CoA dehydrogenase deficiency, mild type,” which includes SLC25A32‑related disease among other genetic causes.[18] There is currently no unique ICD‑10 or ICD‑11 code specific to SLC25A32 deficiency, and in clinical practice patients are likely coded under broader categories such as fatty‑acid oxidation disorders or mitochondrial disorders. No dedicated MeSH heading exists for SLC25A32 deficiency; relevant MeSH terms used in indexing the literature include “Acyl-CoA Dehydrogenase Deficiency,” “Riboflavin,” and “Mitochondrial Diseases,” reflecting its biochemical and therapeutic context.[6][8][26]  

From a chemical ontology perspective, riboflavin is classified as CHEBI:17015 (riboflavin), and its principal coenzyme derivative FAD is CHEBI:24040 (flavin adenine dinucleotide), an organic cofactor required by multiple mitochondrial enzymes affected in this disease.[38][40] The causal gene SLC25A32 is curated by HGNC as HGNC:29683 (solute carrier family 25 member 32), and is annotated in NCBI Gene as encoding a member of the mitochondrial carrier family localized to the mitochondrial inner membrane.[21][21] The principal organ system most clearly affected in postnatal disease is skeletal muscle, corresponding to UBERON:0014892 (skeletal muscle organ, vertebrate).[32]  

### 1.3 Synonyms and alternative names

Across literature and databases, SLC25A32 deficiency has been referred to by several overlapping names. Core synonyms include “exercise intolerance, riboflavin‑responsive” (RREI), “mitochondrial FAD transporter deficiency,” “mitochondrial FAD‑transporter deficiency,” “SLC25A32‑related disorder,” “SLC25A32 deficiency,” and, in biochemical classifications, “MADD‑like disease due to FAD transporter deficiency.”[6][8][17][22][26][28][37] Orphanet’s gene entry for SLC25A32 lists the protein as “mitochondrial folate carrier” and “mitochondrial folate transporter,” reflecting earlier functional assignments that emphasized folate transport, although more recent biochemical and mouse data stress its role as a mitochondrial FAD transporter.[1][5][12][14][19][21]  

The original NEJM report used “SLC25A32 mutations and riboflavin‑responsive exercise intolerance” as its title and described the condition as a riboflavin‑responsive form of secondary multiple acyl‑coenzyme A dehydrogenase deficiency.[6] A subsequent severe case was described as “novel SLC25A32 mutation in a patient with a severe neuromuscular phenotype,” while more recent cases with predominant metabolic decompensation have been described as “hypoketotic hypoglycemia without neuromuscular complications in patients with SLC25A32 deficiency.”[8][17][4] Reviews and systematic analyses often group the condition under “mitochondrial FAD transporter deficiency” among riboflavin‑responsive inherited metabolic diseases.[22][26][37]  

### 1.4 Nature of available information

Given the rarity of SLC25A32 deficiency, almost all detailed clinical information derives from individual case reports, small case series, and mechanistic animal and cellular studies rather than large aggregated epidemiologic datasets. The index case of riboflavin‑responsive exercise intolerance was a single 14‑year‑old girl, with detailed biochemical and histopathologic characterization.[6][11] A second adult patient with more severe neuromuscular features was described in a brief case report with intensive biochemical and functional studies in muscle and fibroblasts.[8][8] A group of three Omani patients from two related families were reported with recurrent hypoketotic hypoglycemia as the predominant presentation.[17][4] A further child with exercise intolerance, clubfeet, and skeletal abnormalities was described in conjunction with generation of SLC25a32 mutant mice.[34]  

On the mechanistic side, a gene‑trap knockout mouse and a cohort of human NTD cases were studied to define the role of SLC25A32 in neural tube closure and mitochondrial folate transport.[12][19][19][35] More recently, a series of SLC25a32 knock‑in and knockout mouse lines, parallel patient‑derived fibroblast studies, and metabolomics analyses have illuminated the link between mitochondrial FAD shortage and folate‑mediated one‑carbon metabolism.[14][34] Aggregated disease‑level resources such as OMIM, MedGen, Orphanet, GeneReviews (for MADD), and recent systematic reviews of riboflavin‑responsive diseases and mitochondrial fatty‑acid oxidation disorders synthesize these case‑based insights into higher‑level diagnostic and therapeutic guidance.[11][18][22][23][24][26][37]  

## 2. Etiology

### 2.1 Primary causal factor: biallelic SLC25A32 variants

The primary and necessary cause of SLC25A32 deficiency is germline biallelic pathogenic variation in SLC25A32, inherited in an autosomal recessive pattern.[3][11][21][22][34] OMIM summarizes that “riboflavin‑responsive exercise intolerance (RREI) is caused by compound heterozygous mutation in the SLC25A32 gene on chromosome 8q21,” citing the original NEJM case in which two heterozygous mutations, c.425G→A (p.Trp142*) and c.440G→A (p.Arg147His), were identified in SLC25A32.[6][11] In this index patient, biochemical features of MADD with abnormal acylcarnitine profile and muscle biopsy showing ragged‑red fibers and poor succinate dehydrogenase staining supported a mitochondrial FAD‑dependent defect, and functional studies in yeast FLX1 confirmed deleterious impact of the missense variant.[6][11]  

A second patient with early‑onset ataxia, myoclonus, dysarthria, muscle weakness, and exercise intolerance was found by exome sequencing to harbor a novel homozygous c.-264_31delinsCTCACAAATGCTCA variant that likely abolished production of functional SLC25A32 protein; functional assays showed reduced complex II activity and FAD‑dependent enzyme deficiencies in muscle and fibroblasts.[8][8] In the Omani series, whole exome sequencing in patients with hypoketotic hypoglycemia and MADD‑like biochemical profiles but negative ETF gene testing revealed a homozygous c.272G>T (p.Gly91Val) missense variant in exon 2 of SLC25A32 in three affected sibs from two consanguineous families.[17][4] In the mechanistic study by Peng et al., a child with exercise intolerance, dyspnea, clubfeet, and MADD‑like biochemical abnormalities carried two novel missense mutations, p.Tyr174Cys and p.Lys235Arg, in SLC25A32, which were modeled in mice.[34][14]  

In addition to these postnatal phenotypes, a separate line of work has identified SLC25A32 as an essential gene for neural tube closure. A gene‑trap Slc25a32 knockout mouse displayed 100% penetrant cranial NTDs (exencephaly or craniorachischisis) and embryonic lethality, and resequencing of SLC25A32 in 1009 human NTD cases uncovered a fetus with biallelic loss‑of‑function variants, c.268_269insAT (p.Trp90fs) and c.391G>T (p.Gly131Ter), who had anencephaly.[12][19][19][35] These findings demonstrate that complete loss of SLC25A32 activity is incompatible with normal embryogenesis in both mice and humans, and that partial residual function underlies the survivable neuromuscular and metabolic phenotypes.  

### 2.2 Genetic risk factors and variant spectrum

The variant spectrum in SLC25A32 deficiency includes nonsense, frameshift, promoter/5′UTR indel, and missense variants distributed across the gene, with clear loss‑of‑function effects in severe cases and presumably hypomorphic missense alleles in milder phenotypes.[6][8][17][19][8][4][34] The NEJM index patient carried one nonsense mutation, p.Trp142*, and one missense mutation, p.Arg147His, in trans; functional introduction of the missense allele into the yeast homolog FLX1 produced a severe growth defect that was rescued by wild‑type SLC25A32, confirming its pathogenicity.[6][11] The severe neuromuscular case was homozygous for a non‑coding insertion/deletion spanning the 5′ UTR and exon 1 (c.-264_31delinsCTCACAAATGCTCA), predicted to abolish translation initiation and resulting in complete absence of full‑length SLC25A32 protein.[8][8]  

In the Omani cohort, the c.272G>T (p.Gly91Val) variant was homozygous in all three patients and absent from large population databases, with in silico tools predicting pathogenicity; the shared variant and consanguinity suggest a founder effect in this population.[17][4] In the NTD fetus, two truncating alleles were identified (p.Trp90fs and p.Gly131Ter), both predicted to undergo nonsense‑mediated decay or yield truncated, non‑functional protein.[12][19] Peng et al. reported a compound heterozygote with missense variants p.Tyr174Cys and p.Lys235Arg, both affecting conserved residues and modeled in mouse knock‑in lines.[34][14]  

ClinVar aggregates over 260 variants within SLC25A32, but the majority are classified as benign or likely benign, including the relatively frequent missense variant p.Tyr300Cys (c.899A>G), which has allele frequencies up to approximately 0.003 in gnomAD and is classified as benign or likely benign for SLC25A32‑related conditions.[27] This underlines that only a small subset of SLC25A32 variation is pathogenic, and that interpretation requires careful consideration of zygosity, predicted impact, segregation, and functional data. Pathogenic variants reported to date for RREI and related phenotypes are germline and inherited, with no somatic SLC25A32 mutations implicated in this disease spectrum. Somatic overexpression or dysregulation of SLC25A32 has, however, been associated with cancer phenotypes such as glioblastoma, but this represents a distinct gain‑of‑function or proliferative context rather than the loss‑of‑function mechanism of SLC25A32 deficiency.[36]  

### 2.3 Environmental and lifestyle risk factors

Although no specific environmental toxins or exposures have been identified as primary causes of SLC25A32 deficiency, several environmental and physiologic factors modulate disease expression and trigger decompensation in genetically susceptible individuals. The first neuromuscular patient’s exercise intolerance and muscle weakness were precipitated or exacerbated by episodes of infections such as influenza, consistent with the pattern of metabolic decompensation during catabolic stress seen in other fatty‑acid oxidation disorders.[8][8] Similarly, two of the Omani patients had recurrent hypoketotic hypoglycemia triggered by febrile illnesses with vomiting, underscoring the sensitivity of mitochondrial FAD‑dependent metabolism in liver to fasting and intercurrent illness.[17][4]  

More broadly, reviews of mitochondrial fatty‑acid oxidation disorders emphasize that fasting, prolonged exercise, high‑fat intake, and infection are common triggers for metabolic crises, including hypoketotic hypoglycemia, rhabdomyolysis, and acute encephalopathy, and this paradigm appears to apply to SLC25A32 deficiency as a secondary FAO disorder.[22][23][37] In the context of adult‑onset riboflavin‑responsive diseases, pregnancy has been reported as a stressor exacerbating MADD‑like symptoms in patients with riboflavin pathway defects (though not specifically SLC25A32), suggesting that increased metabolic demands can unmask marginal mitochondrial FAD insufficiency.[24]  

Nutritional status with respect to riboflavin and folate is also likely to influence disease severity. Riboflavin is obtained from the diet and converted intracellularly to FMN and FAD; in SLC25A32 deficiency, mitochondrial FAD import is rate‑limiting, but higher cytosolic FAD pools achieved through high‑dose riboflavin therapy can partially overcome the transport defect by mass action.[6][8][17][4][26][34] Conversely, chronic dietary riboflavin insufficiency might exacerbate mitochondrial FAD shortage in heterozygous carriers or in individuals with hypomorphic variants. For NTD phenotypes, maternal folate status is a well‑established environmental modulator of risk, and defects in mitochondrial one‑carbon metabolism such as SLC25A32 loss exacerbate susceptibility; however, SLC25a32 knockout mice were not rescued by maternal 5‑methyl‑THF or other folate species, but rather by formate supplementation, indicating a more complex relationship between environmental folate and this specific gene defect.[12][19][35]  

### 2.4 Protective factors and gene–environment interactions

The most clearly established protective factor in SLC25A32 deficiency is therapeutic high‑dose riboflavin supplementation, which consistently improves neuromuscular symptoms and biochemical abnormalities in postnatal patients.[6][8][17][4][26][34] A systematic review of riboflavin therapy in inherited metabolic diseases concluded that in mitochondrial FAD transporter deficiency, riboflavin “raises the intra‑mitochondrial FAD concentration, which might compensate for the decreased FAD binding of enzymes,” resulting in clinical benefit.[26] Individual case reports support this: in the NEJM index case, oral riboflavin led to “dramatic improvement in the clinical and biologic abnormalities,” including resolution of exercise intolerance and normalization of acylcarnitine profiles.[6][11] The adult neuromuscular patient showed substantial improvement in exercise capacity and neurologic symptoms after riboflavin 10 mg three times daily.[8][8] In the Omani patients, riboflavin prevented further episodes of hypoketotic hypoglycemia when combined with carnitine and, in some cases, CoQ10.[17][4]  

For the embryonic NTD phenotype, maternal formate supplementation has emerged as a powerful protective environmental intervention in mice. In Slc25a32 gene‑trap knockout mice, maternal administration of 0.1 M calcium formate in drinking water rescued normal neural tube closure in approximately 78% of homozygous mutant embryos, whereas supplementation with 5‑methyl‑THF or other folate species did not prevent NTDs.[12][19][19][35] The authors concluded that “formate supplementation rescues normal neural tube closure in the majority of Slc25a32gt/gt embryos, whereas 5‑methyltetrahydrofolate was not effective,” implicating mitochondrial formate production as the critical downstream effector of SLC25A32 function during neurulation.[12][19] While no direct human data exist on formate supplementation, these findings suggest that targeted provision of specific one‑carbon donors may offset the embryonic consequences of SLC25A32 loss, at least in animal models.  

At the genetic modifier level, a common SNP in the 3′ UTR of SLC25A32 (rs2241777) has been associated in humans with variation in plasma folate levels and bone fracture risk in postmenopausal Japanese women, suggesting that subtle modulation of SLC25A32 expression can influence systemic folate metabolism.[12][19][35] However, there are no data linking this variant to overt SLC25A32 deficiency or clear protective effects. For NTD risk, numerous genes in the folate transport and one‑carbon metabolism network—such as MTHFD1L, MTHFR, and folate receptor genes—have been implicated as risk modifiers, and SLC25A32 acts within this network as a mitochondrial folate transporter/FAD transporter whose loss synergizes with folate deficiency to impair neurulation.[12][19][35]  

## 3. Phenotypes

### 3.1 Overview of clinical phenotypic spectrum

The phenotypic spectrum of SLC25A32 deficiency is now recognized to comprise at least three broad categories: a riboflavin‑responsive neuromuscular phenotype with exercise intolerance and MADD‑like biochemical abnormalities; a predominantly metabolic phenotype with recurrent hypoketotic hypoglycemia and minimal neuromuscular involvement; and an embryonic lethal phenotype with cranial NTDs.[6][8][12][17][19][4][34][35] Across cases, onset is typically in infancy or childhood, severity ranges from mild exertional intolerance to profound neuromuscular disability, and disease course may be episodic, progressive, or static depending on the degree of residual SLC25A32 function and timing of treatment. Quality of life can be markedly impaired in untreated neuromuscular cases but appears near‑normal in those diagnosed early and maintained on riboflavin supplementation.[6][8][17][8][4][34]  

The core neuromuscular manifestation is exercise intolerance, defined in MedGen as a “functional motor deficit where individuals whose responses to the challenges of exercise fail to achieve levels considered normal for their age and gender,” corresponding to HP:0003546 (exercise intolerance).[20][20][33] In all reported postnatal patients, exertional fatigue was a salient complaint, often accompanied by muscle weakness, myalgias, and in one case episodic rhabdomyolysis‑like symptoms.[6][8][8][34] Laboratory abnormalities consistently include elevated plasma acylcarnitines (particularly medium‑chain and long‑chain species), organic aciduria with ethylmalonic acid and dicarboxylic acids, and in some patients hypoketotic hypoglycemia and lactic acidosis.[6][8][17][8][4][34] Muscle biopsy in neuromuscular cases has shown ragged‑red fibers, lipid storage, COX‑negative fibers, and reduced complex II activity, consistent with mitochondrial myopathy and FAD‑dependent respiratory chain impairment, aligning with HP:0003200 (ragged-red muscle fibers).[6][8][8][29]  

The table below summarizes key clinical characteristics of reported human SLC25A32 deficiency cases, illustrating the variability of phenotypes.

| Case | Age at onset | Major clinical features | Biochemical profile | Genotype | Response to riboflavin |
|---|---|---|---|---|---|
| NEJM index patient (France)[6][11] | 14 years (childhood onset) | Recurrent exercise intolerance, muscle weakness; ragged‑red fibers; lipid storage myopathy | MADD‑like acylcarnitine pattern; abnormal organic acids; poor SDH staining | Compound heterozygous p.Trp142* and p.Arg147His | Dramatic improvement in exercise tolerance and biochemical abnormalities |
| Severe neuromuscular patient (Netherlands)[8][8] | 3 years onward (early childhood) | Early‑onset ataxia, myoclonus, dysarthria, muscle weakness, exercise intolerance; progressive neuromuscular disability | MADD‑like profile with abnormal acylcarnitines and organic acids; complex II deficiency in muscle | Homozygous c.-264_31delinsCTCACAAATGCTCA (null) | Clinical improvement upon riboflavin (10 mg TID) |
| Omani patients 1–3[17][4] | Infancy (6–10 months) | Recurrent hypoketotic hypoglycemia triggered by illness; no exercise intolerance or myopathy reported | Elevated C6, C8, C10 acylcarnitines; ethylmalonic and 2‑hydroxyglutaric aciduria; hypoketotic hypoglycemia | Homozygous p.Gly91Val | Prevention of further hypoglycemic episodes and biochemical improvement on riboflavin and carnitine |
| Chinese RREI patient with clubfeet[14][34] | 1.6 years onward (infancy) | Dyspnea, fatigue, exercise intolerance; growth retardation; bilateral clubfeet; hypoplasia of fibulae; mild neuropsychological abnormalities | MADD‑like acylcarnitine profile; elevated lactate; acidosis | Compound heterozygous p.Tyr174Cys and p.Lys235Arg | Improvement of dyspnea, fatigue, and muscle weakness; clubfeet and skeletal anomalies not rescued |
| Human NTD fetus[12][19][35] | Embryonic (in utero) | Anencephaly (severe cranial NTD) | Not detailed in metabolite terms; structural malformation | Compound heterozygous p.Trp90fs and p.Gly131Ter (biallelic loss of function) | Not applicable (prenatal lethal); analogous mouse phenotype partially rescued by maternal formate |

### 3.2 Neuromuscular and exercise intolerance phenotype

The neuromuscular phenotype, often referred to as RREI, is dominated by exercise intolerance, muscle weakness, and in severe cases cerebellar and extrapyramidal signs. The index French girl presented at age 14 with recurrent episodes of exercise intolerance manifested as inability to keep up with peers, exertional fatigue, and myalgias; physical examination showed mild proximal weakness, and laboratory testing revealed a MADD‑like pattern of elevated acylcarnitines without mutations in ETFA, ETFB, or ETFDH.[6][11] Muscle biopsy demonstrated ragged‑red fibers and lipid storage, particularly in type I oxidative fibers, with poor immunostaining for succinate dehydrogenase (complex II), a FAD‑dependent enzyme.[6][11] After initiation of oral riboflavin, her exercise tolerance improved dramatically, and acylcarnitine and organic acid profiles normalized.[6][11]  

The Dutch adult patient had a much more severe neuromuscular course. He presented at age 3 with muscle weakness following an influenza episode and subsequently exhibited progressive exercise intolerance in childhood, alongside neurologic manifestations including early‑onset ataxia, myoclonus, dysarthria, and dysphagia.[8][8] By age 51, he had severe neuromuscular disability, requiring assistance with activities of daily living. Muscle biopsy revealed numerous ragged‑red fibers, cytochrome c oxidase‑negative fibers, and reduced activity of complex II+III to about 44% of control values, indicating a significant FAD‑dependent respiratory chain deficiency.[8][8] Metabolic analyses of urine organic acids and plasma acylcarnitines confirmed a MADD‑like pattern.[8][8] Riboflavin supplementation at 10 mg three times daily resulted in notable clinical improvement, although decades of disease had left residual deficits.[8][8]  

The more recently described Chinese child presented with dyspnea, fatigue, and growth retardation at age 7, having been “unwilling to walk” since an influenza infection at 1.6 years of age, and developed progressive equinovarus and cavus deformities of the feet, along with hypoplasia of fibulae.[34] She had exercise intolerance, muscle weakness, lactic acidosis, and MADD‑like biochemical abnormalities, and carried compound heterozygous missense mutations in SLC25A32; riboflavin improved her dyspnea, fatigue, and muscle weakness but did not alter the clubfeet deformity.[34] These neuromuscular cases illustrate that SLC25A32 deficiency can affect both skeletal muscle and central nervous system circuits controlling movement, with motor neurons (CL:0000100 (motor neuron)) and cerebellar neurons (CL:0000540 (neuron)) likely among the affected cell types due to mitochondrial dysfunction.  

From a quality‑of‑life standpoint, exercise intolerance (HP:0003546) profoundly limits participation in physical activities, schooling, and employment, particularly in the severe neuromuscular case where progressive ataxia and dysarthria compromised mobility and communication.[8][8] Fatigue and muscle pain further impact daily functioning and psychosocial well‑being. In milder RREI cases diagnosed early and treated with riboflavin, patients appear able to return to near‑normal activity levels, although systematic quality‑of‑life assessments (e.g., SF‑36 or PROMIS) have not been formally reported.[6][26][34]  

### 3.3 Hypoketotic hypoglycemia–predominant phenotype

In contrast to the neuromuscular presentations, the Omani series highlights a metabolic phenotype of SLC25A32 deficiency characterized by recurrent hypoketotic hypoglycemia without overt exercise intolerance or neuromuscular complications.[17][4] Three patients from two consanguineous Omani families, all homozygous for p.Gly91Val, presented in infancy with episodes of vomiting and severe hypoglycemia, often triggered by febrile illnesses with reduced oral intake; ketone body production was inappropriately low (hypoketosis), fulfilling the definition of hypoketotic hypoglycemia (HP:0001985).[4][31]  

Biochemical investigations in these patients revealed elevated medium‑chain acylcarnitines (C6, C8, C10) on dried blood spot analysis and urinary excretion of ethylmalonic acid and 2‑hydroxyglutaric acid, suggestive of MADD, but sequencing of ETFA, ETFB, and ETFDH was negative.[17][4] Whole exome sequencing identified homozygous p.Gly91Val in SLC25A32. Importantly, none of the three patients had documented exercise intolerance, myalgia, rhabdomyolysis, or neuromuscular deficits at the time of reporting; one patient was noted to have “never had any exercise intolerance, myalgia, or evidence of rhabdomyolysis (change in urine color).”[17][4]  

Therapeutically, these patients were initially managed as FAO disorders with avoidance of fasting, provision of uncooked cornstarch, and in some cases medium‑chain triglycerides, but once SLC25A32 deficiency was diagnosed, they were placed on riboflavin and carnitine (and CoQ10 for one patient), with cessation of uncooked cornstarch; none experienced further hypoglycemic episodes after initiation of riboflavin.[17][4] The authors concluded that “hypoketotic hypoglycemia without neuromuscular complications” represents a new clinical presentation of SLC25A32 deficiency and recommended including SLC25A32 in the differential diagnosis of patients with hypoketotic hypoglycemia and MADD‑like biochemical profiles.[17][4]  

Hypoketotic hypoglycemia has significant quality‑of‑life implications, as recurrent acute crises can lead to seizures, developmental delay, and parental anxiety, and require frequent hospitalizations.[31] Early diagnosis and riboflavin therapy appear to prevent further episodes and allow normal development, though long‑term follow‑up data are limited.[17][4]  

### 3.4 Neural tube defects and embryonic phenotypes

The most severe end of the SLC25A32 deficiency spectrum manifests as embryonic lethality with cranial NTDs, specifically exencephaly, craniorachischisis, or anencephaly, in both mice and humans.[12][19][19][35] In Slc25a32 gene‑trap knockout mice (Slc25a32gt/gt), embryos die in utero with 100% penetrant NTDs; most exhibit exencephaly at E10.5–E12.5, with a subset showing craniorachischisis involving failure of neural tube closure along the length of the neural axis.[12][19][19] Histologic examination reveals open cranial neural folds and craniofacial defects, demonstrating that SLC25a32 is essential for proper neural tube closure.[19][35]  

A parallel genetic study in human NTD cohorts sequenced SLC25A32 in 1009 affected fetuses and identified one anencephalic fetus with biallelic loss‑of‑function variants p.Trp90fs and p.Gly131Ter, mirroring the complete loss of function in the mouse knockout.[12][19][19][35] The authors concluded: “These data demonstrate that the loss of functional Slc25a32 results in cranial NTDs in mice and has also been observed in a human NTD patient.”[19][19] In this severe embryonic context, riboflavin supplementation is not relevant, but maternal formate supplementation in mice rescued neural tube closure in the majority of Slc25a32gt/gt embryos, though not overall viability to term, implicating mitochondrial one‑carbon metabolism and formate production as critical downstream processes.[12][19][19][35]  

From a developmental and quality‑of‑life perspective, these embryonic phenotypes correspond to perinatal lethality and major congenital anomalies incompatible with postnatal life, and are therefore clinically distinct from the survivable neuromuscular and metabolic forms of SLC25A32 deficiency. The ontological representation of these defects lies within NTD categories rather than metabolic myopathies, but mechanistically they share the same initiating lesion: biallelic loss of SLC25A32 function.  

### 3.5 Laboratory and histopathologic phenotypes

In addition to clinical symptoms, SLC25A32 deficiency produces characteristic laboratory and histopathologic abnormalities that are integral components of the phenotype. Plasma acylcarnitine profiles in nearly all reported postnatal patients show elevations of multiple chain‑length acylcarnitines (short‑, medium‑, and long‑chain), closely mimicking the pattern seen in MADD due to ETFA/ETFB/ETFDH mutations.[6][8][17][8][4][22][23][37] Urinary organic acid analysis reveals increased ethylmalonic acid, dicarboxylic acids, and other metabolites suggestive of impaired FAO and FAD‑dependent dehydrogenase activity.[6][8][17][8][4][22][26]  

Muscle biopsies in neuromuscular patients consistently show ragged‑red fibers on modified Gomori trichrome staining, indicating accumulation of morphologically abnormal mitochondria beneath the sarcolemma, corresponding to HP:0003200 (ragged-red muscle fibers).[6][8][8][29] Additional findings include lipid droplets in muscle fibers, cytochrome c oxidase–negative fibers, and significantly reduced activity of respiratory chain complex II, often with moderately reduced complex I and IV activities.[6][8][8][22] These histopathologic and enzymatic features support classification of SLC25A32 deficiency as a mitochondrial myopathy with secondary respiratory chain involvement.  

In Peng et al.’s patient and corresponding mouse models, metabolomics revealed accumulation of dimethylglycine, sarcosine, and multiple acylcarnitines, as well as impaired mitochondrial acyl‑CoA dehydrogenase activity and glycine accumulation due to deficiency of dihydrolipoamide dehydrogenase (DLD) in the glycine cleavage system.[14][34] In Slc25a32−/− embryos, there was also reduction in glycine‑derived formate and perturbation of folate intermediates, including 5‑methyltetrahydrofolate shortage and accumulation of other folate species, providing biochemical evidence of disturbed mitochondrial one‑carbon metabolism.[14][34] These laboratory phenotypes illuminate the deep metabolic consequences of mitochondrial FAD shortage beyond FAO alone.  

### 3.6 Ontology term suggestions for key phenotypes

For ontology‑based representation, key phenotypes in SLC25A32 deficiency include exercise intolerance (HP:0003546 (exercise intolerance))[20][20][33], ragged‑red muscle fibers (HP:0003200 (ragged-red muscle fibers))[29], and hypoketotic hypoglycemia (HP:0001985 (hypoketotic hypoglycemia)).[31] Each of these has a demonstrable impact on quality of life and functional status, either via limitation of physical activity, risk of acute metabolic crises, or chronic neuromuscular disability. Organ involvement can be captured via UBERON:0014892 (skeletal muscle organ, vertebrate) for skeletal muscle and UBERON terms for liver and brain, while cell types such as CL:0000182 (hepatocyte) and CL:0000540 (neuron) are engaged in the liver and central nervous system manifestations, respectively.[32][41][42]  

## 4. Genetic and Molecular Information

### 4.1 Causal gene and protein

SLC25A32 encodes solute carrier family 25 member 32, a member of the mitochondrial carrier (SLC25) family of inner membrane transporters, many of which exchange metabolites, nucleotides, or cofactors across the mitochondrial inner membrane.[21][28][21] The gene is located on chromosome 8q22.3 and is curated under HGNC:29683 (solute carrier family 25 member 32).[21][21] UniProt describes the encoded protein as “Solute carrier family 25 member 32” with alternative name “mitochondrial FAD transporter,” annotating its primary function as facilitating FAD translocation across the mitochondrial inner membrane into the mitochondrial matrix, where FAD serves as a redox cofactor for multiple flavoenzymes in fatty‑acid β‑oxidation, amino acid and choline metabolism, and the mitochondrial electron transport chain.[5]  

NCBI Gene historically summarized SLC25A32 as the mitochondrial folate transporter (MFT) that transports folate across the inner mitochondrial membrane, but emerging data have refined this view, indicating that pathogenic SLC25A32 variants primarily disrupt mitochondrial FAD import while folate import per se may be less affected.[21][14][34][21] The protein localizes to the mitochondrial inner membrane, corresponding to GO:0005743 (mitochondrial inner membrane), and is a multi‑pass membrane protein forming the classical three‑repeated domain architecture of SLC25 carriers.[5][30]  

### 4.2 Pathogenic variant types and functional consequences

Reported pathogenic variants in SLC25A32 include nonsense mutations (p.Trp142*), frameshift insertions (p.Trp90fs), premature stop variants (p.Gly131Ter), promoter and 5′ UTR indels that abolish start codons, and multiple missense changes affecting conserved residues in transmembrane domains or matrix loops.[6][8][12][17][19][8][4][34] In general, nonsense, frameshift, and disruptive promoter/5′UTR variants are predicted to cause complete loss of function through nonsense‑mediated decay or absence of translation, as in the severe neuromuscular case and NTD fetus.[8][12][19][8] Missense variants such as p.Arg147His, p.Gly91Val, p.Tyr174Cys, and p.Lys235Arg have been shown or inferred to reduce transporter function without abolishing it entirely, resulting in residual mitochondrial FAD transport sufficient to support life but not high‑demand conditions like exercise or fasting.[6][17][4][34]  

Functional data support these interpretations. Introduction of the p.Arg147His missense mutation into yeast FLX1, the SLC25A32 homolog, caused severe growth defects that were rescued by wild‑type SLC25A32 expression, indicating deleterious impact on transporter function.[6][11] In the severe neuromuscular patient, absence of detectable SLC25A32 protein led to markedly reduced complex II+III activity and deficiency of multiple FAD‑dependent mitochondrial enzymes, while complex IV and citrate synthase activities were relatively preserved.[8][8] Peng et al. demonstrated that knock‑in mice carrying the missense mutations equivalent to human p.Tyr174Cys and p.Lys235Arg had impaired mitochondrial uptake of FAD but intact mitochondrial uptake of folate; homozygous or compound heterozygous animals recapitulated biochemical disturbances observed in the patient.[14][34] In Slc25a32−/− embryos, FAD‑dependent enzymes in FAO and the glycine cleavage system were profoundly impaired, leading to accumulation of glycine and perturbation of one‑carbon metabolites.[14][34]  

At the population level, many SLC25A32 variants observed in gnomAD and other population databases are benign, including p.Tyr300Cys, which ClinVar classifies as benign or likely benign for SLC25A32‑related conditions and which has minor allele frequencies around 0.001–0.003 in diverse populations.[27] This underscores that only specific, usually rare, variants—particularly truncating alleles or missense changes affecting functionally critical residues—give rise to SLC25A32 deficiency.  

### 4.3 Modifier genes and epigenetic information

To date, no specific modifier genes have been conclusively shown to modulate the severity of SLC25A32 deficiency in humans, though general experience with mitochondrial and FAO disorders suggests that variants in genes encoding other components of riboflavin metabolism (e.g., FLAD1 for FAD synthase, SLC52A2/SLC52A3 for riboflavin transporters) or one‑carbon metabolism (e.g., MTHFD1L) could plausibly influence phenotype.[23][24][26][35] The observation that complete loss of SLC25A32 causes lethal NTDs while hypomorphic missense variants yield survivable RREI or hypoglycemia implies that residual transporter activity itself is a key determinant of expressivity, with p.Gly91Val and p.Arg147His retaining more function than truncating alleles.[6][11][17][19][4]  

No specific epigenetic alterations (DNA methylation, histone modifications, chromatin remodeling) have been reported as primary causes or modifiers of SLC25A32 deficiency. However, because one‑carbon metabolism is intimately linked to methylation reactions via S‑adenosylmethionine and folate cycles, it is plausible that chronic dysfunction of mitochondrial one‑carbon metabolism in severe SLC25A32 loss could indirectly influence epigenetic regulation, particularly in rapidly dividing embryonic tissues. Kim and colleagues noted that disruption of mitochondrial one‑carbon metabolism through Slc25a32 loss in mice resulted in decreased formate production and impaired nucleotide synthesis and methylation capacity, but they did not directly assess DNA or histone methylation patterns.[12][19][19][35] Further work would be required to delineate epigenetic consequences in human tissues.  

### 4.4 Chromosomal abnormalities

No large‑scale chromosomal abnormalities (e.g., deletions, duplications, translocations) involving the SLC25A32 locus have been reported as causes of SLC25A32 deficiency in the clinical literature. The NCBI Variation Viewer lists numerous copy number variants spanning large regions of chromosome 8 that include SLC25A32 among many other genes, some classified as pathogenic for various developmental syndromes, but these have not been specifically linked to RREI or MADD‑like phenotypes.[25] The disease appears to be caused predominantly by small‑scale sequence variants in SLC25A32 rather than structural variants.  

## 5. Mechanism and Pathophysiology

### 5.1 Ordered causal chain from mutation to phenotype

The pathophysiology of SLC25A32 deficiency can be conceptually organized as an ordered cascade from genetic lesion to clinical manifestation. To reconcile the user’s request for a stepwise chain with the formatting constraints, the sequence is presented as a table with numbered steps.

| Step | Causal chain element |
|---|---|
| 1 | Biallelic pathogenic variants in SLC25A32 (HGNC:29683 (solute carrier family 25 member 32)) lead to reduced or absent SLC25A32 protein in the mitochondrial inner membrane (GO:0005743 (mitochondrial inner membrane)).[5][8][11][8][34] |
| 2 | Loss or reduction of SLC25A32 transporter function results in impaired translocation of FAD (CHEBI:24040 (flavin adenine dinucleotide)) from the cytosol into the mitochondrial matrix, causing mitochondrial FAD shortage; experimental evidence from patient cells and Slc25a32 mutant mice supports this.[5][14][34] |
| 3 | Mitochondrial FAD shortage leads to decreased activity of multiple FAD‑dependent mitochondrial enzymes, including acyl‑CoA dehydrogenases (FAO), electron transfer flavoprotein dehydrogenase (ETFDH), complex II (succinate dehydrogenase), and dihydrolipoamide dehydrogenase (DLD) of the glycine cleavage system; this is demonstrated in muscle and fibroblasts from patients and in Slc25a32−/− embryos.[6][8][14][8][34] |
| 4 | Impaired FAO and electron transfer result in accumulation of acyl‑CoAs and their carnitine esters, leading to a MADD‑like acylcarnitine and organic acid profile, and reduce mitochondrial ATP production, particularly under stress conditions such as exercise or fasting; this step is inferred from FAO biochemistry and supported by metabolite profiles.[6][8][17][4][22][26][37] |
| 5 | In skeletal muscle (UBERON:0014892 (skeletal muscle organ, vertebrate)), energy deficit and accumulation of lipid droplets, together with mitochondrial proliferation in response to respiratory chain impairment, result in exercise intolerance (HP:0003546), muscle weakness, and ragged‑red fibers (HP:0003200); these features are demonstrated in human muscle biopsies.[6][8][8][29][34] |
| 6 | In liver, impaired FAO and ketogenesis combined with increased reliance on glucose oxidation result in hypoketotic hypoglycemia (HP:0001985) during catabolic stress, as observed in the Omani patients; this mechanism is extrapolated from established FAO disorder pathophysiology.[17][4][22][31][37] |
| 7 | In embryonic neural tissue, mitochondrial FAD shortage compromises DLD within the glycine cleavage system, leading to glycine accumulation and reduced production of glycine‑derived formate, which in turn perturbs folate‑mediated one‑carbon metabolism, causing 5‑methyltetrahydrofolate shortage and accumulation of other folate intermediates; this is demonstrated in Slc25a32−/− mice and framed as a mechanistic explanation for NTDs.[14][19][34][35] |
| 8 | Disturbed mitochondrial one‑carbon metabolism reduces nucleotide synthesis and methylation capacity in rapidly proliferating neural progenitor cells, resulting in impaired neural tube closure and cranial NTDs (exencephaly, craniorachischisis, anencephaly); this is supported by mouse knockout data and one human NTD case and is mechanistically inferred based on one‑carbon biology.[12][19][19][35] |
| 9 | In neurons and motor systems (CL:0000540 (neuron), CL:0000100 (motor neuron)), chronic mitochondrial dysfunction and energy deficit contribute to neurologic features such as ataxia, myoclonus, dysarthria, and dysphagia, particularly in severe cases with complete or near‑complete loss of SLC25A32; this step is inferred from general principles of mitochondrial encephalomyopathies and supported by the severe neuromuscular case.[8][8][22][28] |
| 10 | High‑dose riboflavin (CHEBI:17015) supplementation increases intracellular riboflavin and FAD, partially restoring the mitochondrial FAD pool despite transporter deficiency, stabilizing flavoenzymes, and improving FAO and respiratory chain function; this leads to clinical and biochemical improvement in neuromuscular and hypoglycemic phenotypes.[6][8][17][4][26][34] |
| 11 | Maternal formate supplementation in Slc25a32 knockout mice bypasses the glycine‑derived formate deficiency and rescues neural tube closure in most embryos, illustrating that the critical embryonic defect lies in insufficient mitochondrial formate production rather than general folate deficiency; this provides a mechanistically targeted rescue.[12][19][19][35] |

### 5.2 Molecular pathways and cellular processes

At a molecular level, SLC25A32 deficiency intersects several key pathways: mitochondrial fatty‑acid β‑oxidation, the electron transport chain, the glycine cleavage system, and folate‑mediated one‑carbon metabolism. The FAO pathway involves sequential dehydrogenation and chain‑shortening of fatty acyl‑CoAs within the mitochondrial matrix, with multiple acyl‑CoA dehydrogenases requiring FAD as an electron acceptor and transferring electrons to ETF and ETFDH, which deliver them to ubiquinone in the respiratory chain.[22][23][37] In mitochondrial FAD transporter deficiency, reduced FAD availability diminishes acyl‑CoA dehydrogenase activity, leading to impaired FAO, accumulation of acyl‑CoAs and acylcarnitines, and reduced generation of acetyl‑CoA and NADH/FADH2, with downstream impact on ketogenesis and ATP production.[22][26][37]  

The glycine cleavage system, located in the mitochondrial matrix, is central to mitochondrial one‑carbon metabolism. It consists of four protein components (P, H, T, and L proteins), with the L protein (dihydrolipoamide dehydrogenase, DLD) being FAD‑dependent.[14][34][35] In Slc25a32−/− embryos, DLD activity was impaired due to mitochondrial FAD shortage, resulting in glycine accumulation, decreased glycine‑derived formate, and perturbation of the mitochondrial folate cycle.[14][34][35] In particular, there was a shortage of 5‑methyltetrahydrofolate and accumulation of other folate intermediates, reflecting a bottleneck in one‑carbon flow out of mitochondria to the cytosol.[14][34][35] These changes compromise nucleotide biosynthesis and methyl group supply, critical for DNA replication and methylation during neurulation.  

At the cellular process level, these molecular derangements impair oxidative phosphorylation, reduce ATP generation, and increase reliance on anaerobic glycolysis, leading to lactic acidosis in some patients.[34] They also prompt compensatory mitochondrial biogenesis in muscle, manifesting as ragged‑red fibers, and drive lipid droplet accumulation due to unprocessed fatty acids.[6][8][8][29] In neurons and myocytes, chronic energy deficit can trigger cell stress pathways, but there is no direct evidence of apoptosis or necrosis being primary drivers in SLC25A32 deficiency; the disorder is better characterized as an energetic and metabolic encephalomyopathy/myopathy. Immune activation or inflammation has not been reported as a central component of pathophysiology in this disease.[22][28][37]  

### 5.3 Protein dysfunction: loss of mitochondrial cofactor transport

Structurally, SLC25A32 is a typical SLC25 carrier with six transmembrane helices forming a central channel or cavity that translocates solutes across the mitochondrial inner membrane.[5][28] Pathogenic variants are presumed to disrupt transporter function through several mechanisms: truncation or absence of protein (nonsense, frameshift, promoter/5′ UTR variants), misfolding and degradation (severe missense variants), or alteration of substrate binding or conformational dynamics (missense variants in transmembrane helices or matrix loops).[6][8][14][8][34] In the severe neuromuscular case, the promoter/5′ UTR indel removed the canonical start codon, preventing synthesis of full‑length SLC25A32 and causing near‑complete loss of transporter activity.[8][8] In the NEJM case, p.Trp142* likely yielded a truncated nonfunctional protein, while p.Arg147His caused a more subtle but still deleterious impairment of transporter function, as demonstrated in yeast.[6][11]  

The most compelling functional demonstration of SLC25A32 as a mitochondrial FAD transporter comes from Peng et al., who showed that mitochondria from Slc25a32Y174C/K235R and Slc25a32K235R/K235R mice had significantly reduced uptake of radiolabeled FAD, whereas folate uptake was intact; Slc25a32−/− mitochondria had near‑complete loss of FAD uptake.[14][34] These findings reconcile earlier observations that SLC25A32 participates in folate metabolism—via provision of FAD to DLD and other mitochondrial enzymes in the folate cycle—while its primary transported substrate is FAD itself.[5][14][34] The obsolete Gene Ontology term GO:0015230 (FAD transmembrane transporter activity) captured this function conceptually, though current annotations may instead emphasize broader cofactor transmembrane transporter activity.[43]  

### 5.4 Metabolic changes and biochemical abnormalities

Consistent with its role in FAO and one‑carbon metabolism, SLC25A32 deficiency produces a characteristic constellation of metabolic abnormalities. In postnatal patients, plasma acylcarnitine profiles show elevations of multiple chain‑length species (C4–C18), and urine organic acid analysis reveals increased ethylmalonic acid and dicarboxylic acids, identical or very similar to the profile seen in MADD.[6][8][17][8][4][22][37] Hypoketotic hypoglycemia arises when impaired FAO leads to insufficient provision of acetyl‑CoA and NADH/FADH2 for ketogenesis in the liver, a mechanism well characterized in primary FAO disorders and applicable here as a secondary FAO defect.[17][4][22][23][31][37]  

In the severe neuromuscular case, complex II+III activity was reduced to about 44% of control levels, while complex I and IV were moderately decreased, reflecting partial deficiency of multiple FAD‑dependent components of the respiratory chain.[8][8] In Peng et al.’s patient and mouse models, mitochondrial FAO was impaired at multiple steps, glycine accumulated because of reduced glycine cleavage system activity, and dimethylglycine (DMG) and sarcosine levels were altered, indicating broader perturbation of amino acid and choline metabolism.[14][34] In Slc25a32−/− embryos, there was a specific shortage of 5‑methyltetrahydrofolate and accumulation of other folate intermediates, consistent with bottlenecks in one‑carbon flux.[14][34]  

These metabolic changes can be conceptualized as a multi‑system cofactor deficiency state restricted mainly to mitochondria: FAD‑dependent reactions in FAO, amino acid catabolism, choline metabolism, and one‑carbon metabolism are globally compromised, while flavin‑independent pathways remain intact.[5][14][22][34][37] Riboflavin therapy increases intracellular FAD, and even with impaired SLC25A32 function, enough FAD diffuses or is transported into mitochondria to restore substantial flavoenzyme activity, explaining the dramatic biochemical and clinical responses observed.[6][8][17][4][26][34]  

### 5.5 Embryonic one‑carbon metabolism and neural tube closure

The link between SLC25A32 and NTDs illuminates a specific mechanistic connection between mitochondrial FAD transport, glycine cleavage, and folate‑mediated one‑carbon metabolism during neurulation. Kim and colleagues showed that Slc25a32gt/gt embryos lacked mitochondrial import of tetrahydrofolate (THF) and had severe cranial NTDs, but subsequent work refined this view, demonstrating that the primary defect in Slc25a32−/− embryos is mitochondrial FAD shortage leading to impaired glycine cleavage system function and reduced glycine‑derived formate production, which in turn limits cytosolic one‑carbon units for nucleotide synthesis and methylation.[12][14][19][34][35]  

Importantly, maternal supplementation with formate—but not with 5‑methyltetrahydrofolate or other folate species—rescued neural tube closure in approximately 78% of Slc25a32gt/gt embryos, although it did not fully restore overall fetal survival.[12][19][19][35] This rescue demonstrates that providing downstream one‑carbon donors can bypass the mitochondrial block and underscores that the critical embryonic role of SLC25A32 lies in fueling mitochondrial one‑carbon metabolism rather than in transporting folate per se.[12][19][19][35] A human anencephalic fetus with biallelic SLC25A32 loss‑of‑function variants further confirms that complete SLC25A32 loss can cause NTDs in humans.[19][19][35]  

More broadly, reviews of folate transport and one‑carbon metabolism genes in NTDs place SLC25A32 within a network of genes whose disruption in mice often yields similar NTD phenotypes, such as Mthfd1l, and whose human variants contribute to NTD risk.[35] The SLC25A32 story thus illustrates how mitochondrial transporters can influence nuclear events like neural tube closure via metabolic intermediates such as formate and folate derivatives.  

### 5.6 Advanced technologies and molecular profiling

Peng et al. employed multiple advanced techniques, including targeted metabolomics, mitochondrial uptake assays, and mouse reverse‑genetics models, to dissect the pathophysiology of SLC25A32 deficiency.[14][34] They generated homozygous and compound heterozygous knock‑in mice harboring missense mutations equivalent to the patient’s variants, as well as a Slc25a32−/− knockout line, and used these to measure mitochondrial FAD and folate uptake, enzyme activities, and metabolite profiles.[14][34] These integrated multi‑omics and functional approaches provided robust evidence that SLC25A32 dysfunction specifically blocks mitochondrial FAD uptake and secondarily disturbs folate‑mediated one‑carbon metabolism, rather than the reverse.[14][34]  

To date, no large‑scale transcriptomic, proteomic, or lipidomic profiles of human SLC25A32‑deficient tissues have been published, and no single‑cell or spatial transcriptomics studies have focused on this disease. Nevertheless, the existing metabolomic and enzymatic data in both humans and mice offer a detailed view of the primary biochemical lesions and their downstream consequences.[14][34] Further multi‑omics analyses, particularly of patient‑derived induced pluripotent stem cell (iPSC) models differentiated into relevant lineages (hepatocytes, myocytes, neural progenitors), would be valuable for refining understanding of cell‑type–specific vulnerabilities and for identifying potential drug targets.  

## 6. Anatomical Structures Affected

### 6.1 Organ‑level involvement

SLC25A32 deficiency primarily affects metabolically active organs with high mitochondrial and FAO demands, notably skeletal muscle, liver, and, in embryonic life, the developing brain and spinal cord. Skeletal muscle (UBERON:0014892 (skeletal muscle organ, vertebrate)) involvement is prominent in neuromuscular RREI cases, where muscle weakness, exercise intolerance, and pathologic findings such as ragged‑red fibers and lipid storage are evident.[6][8][8][32] Liver involvement manifests biochemically as hypoketotic hypoglycemia during fasting or illness, reflecting impaired hepatic FAO and ketogenesis, as seen in the Omani cohort.[17][4][22][31][37]  

The central nervous system is affected in two distinct ways. During embryogenesis, the neural tube and cranial brain structures are directly impacted, leading to exencephaly, craniorachischisis, or anencephaly in severe Slc25a32 deficiency.[12][19][19][35] Postnatally, in the severe neuromuscular case, cerebellar and brainstem circuits are likely involved, given the presence of early‑onset ataxia, myoclonus, dysarthria, and dysphagia.[8][8][28] Cardiomyopathy, a frequent finding in some FAO disorders, has not been prominently reported in SLC25A32 deficiency, although systematic cardiac evaluations in larger cohorts are lacking.[22][23][37]  

Secondary organ involvement may include the respiratory system, via dyspnea and reduced exercise capacity, and the musculoskeletal system, via structural anomalies such as clubfeet and fibular hypoplasia in the Peng et al. case, though the latter may represent developmental consequences of early muscle weakness rather than primary skeletal pathology.[34]  

### 6.2 Tissue and cell types

At the tissue level, SLC25A32 deficiency affects muscle tissue, hepatic parenchyma, neural tissue, and embryonic neuroepithelium. In skeletal muscle, myofibers accumulate abnormal mitochondria and lipid droplets, and FAD‑dependent dehydrogenases in mitochondrial cristae are functionally compromised.[6][8][8][29] The primary affected cell type in muscle is the terminally differentiated myocyte, with oxidative type I fibers showing particular vulnerability due to their reliance on FAO and oxidative phosphorylation.[6][8][8] In the liver, hepatocytes (CL:0000182 (hepatocyte)) experience FAO impairment leading to hypoketotic hypoglycemia and fatty infiltration in principle, though histology has not been extensively documented in SLC25A32 deficiency.[22][31][37][41]  

In the nervous system, neurons (CL:0000540 (neuron)), particularly cerebellar Purkinje cells and brainstem motor neurons (CL:0000100 (motor neuron)), are vulnerable to mitochondrial dysfunction and may underlie ataxia and dysarthria in severe neuromuscular cases.[8][8][28][39][42] During embryogenesis, neuroepithelial cells in the neural plate and neural tube depend critically on adequate one‑carbon metabolism for rapid proliferation and differentiation; these cells are indirectly compromised by reduced mitochondrial formate production in Slc25a32 knockout embryos.[12][19][35]  

### 6.3 Subcellular localization and compartments

The primary subcellular compartment involved in SLC25A32 deficiency is the mitochondrion, specifically the inner mitochondrial membrane (GO:0005743 (mitochondrial inner membrane)), where SLC25A32 resides and where FAD‑dependent enzymes are anchored in the matrix or associated with the inner membrane.[5][30] Mitochondrial cristae house the respiratory chain complexes, including complex II (succinate dehydrogenase), which is notably impaired in SLC25A32 deficiency due to FAD shortage.[6][8][8][22][34] The mitochondrial matrix is the site of FAO, the glycine cleavage system, and folate‑mediated one‑carbon metabolism, all of which are perturbed.[14][22][34][37]  

Cytosolic and nuclear compartments are secondarily affected through altered metabolite availability: reduced export of one‑carbon units from mitochondria to the cytosol impacts nucleotide synthesis in the nucleus and methylation reactions in both nucleus and cytosol.[14][19][34][35] However, the initiating lesion remains confined to the mitochondrial inner membrane transport step.  

## 7. Temporal Development and Natural History

### 7.1 Age of onset and patterns

The age of onset of SLC25A32 deficiency varies with the degree of residual transporter function. In cases with null or near‑null alleles, such as Slc25a32−/− mice and the human NTD fetus, the phenotype manifests embryonically with lethal NTDs.[12][19][19][35] In the severe neuromuscular case with a presumed null allele, clinical symptoms began in early childhood (around age 3) with muscle weakness, and progressed over decades.[8][8] The NEJM index RREI patient developed noticeable exercise intolerance in childhood, but received a diagnosis only at age 14.[6][11] Peng et al.’s patient had symptoms from approximately 1.6 years of age after an influenza episode, but was fully evaluated at age 7.[34]  

In the Omani hypoglycemia‑predominant cohort, the first metabolic decompensation episodes occurred between 6 and 10 months of age, often triggered by febrile illnesses and fasting.[17][4] Thus, for survivable forms of SLC25A32 deficiency, onset is typically in infancy or early childhood, with manifestations either as episodic metabolic crises or as insidious neuromuscular symptoms. No definitively adult‑onset SLC25A32 deficiency has been reported, although adult‑onset riboflavin‑responsive diseases are well described for related riboflavin metabolism genes (ETFDH, FLAD1, SLC52A2/SLC52A3).[22][23][24][26][37]  

### 7.2 Progression and disease course

The natural history of SLC25A32 deficiency is incompletely characterized due to the small number of cases and relatively short follow‑up in many reports. The severe neuromuscular case illustrates a slowly progressive course over decades when untreated, with initial childhood onset of motor impairment evolving into profound neuromuscular disability by mid‑adulthood, and partial but not complete reversal upon late initiation of riboflavin.[8][8] The NEJM index case, treated within a few years of onset, experienced rapid and sustained improvement in exercise tolerance and biochemical abnormalities, suggesting that early treatment can arrest progression and restore near‑normal function.[6][11] Peng et al.’s patient also showed improvement in dyspnea, fatigue, and muscle weakness with riboflavin, though skeletal deformities established early in life were not reversible.[34]  

In the Omani hypoglycemia‑predominant patients, the course appears episodic, with discrete hypoglycemic crises separated by symptom‑free intervals; initiation of riboflavin and carnitine therapy prevented further episodes over the follow‑up period, although the long‑term risk of chronic liver or muscle involvement remains unknown.[17][4] The authors explicitly note that “whether riboflavin alone is adequate for the prevention of long-term complications is yet to be answered.”[4]  

Overall, SLC25A32 deficiency seems to have a relapsing‑remitting or episodic pattern in its metabolic manifestations and a progressive pattern in neuromuscular features when untreated. With early and continuous riboflavin therapy, the disease may become largely stable or minimally progressive, but robust long‑term data beyond mid‑adulthood are lacking.  

### 7.3 Critical periods and windows for intervention

The existence of an embryonic lethal NTD phenotype in complete SLC25A32 loss highlights a critical developmental window during neurulation, when mitochondrial one‑carbon metabolism must be adequate to support neural tube closure.[12][19][19][35] In mice, maternal periconceptional formate supplementation can rescue neural tube closure in Slc25a32gt/gt embryos, suggesting that this window is narrow and time‑sensitive; delayed intervention beyond neurulation would not prevent NTDs.[12][19][19][35] In humans, the analogous window would be weeks 3–4 post‑conception, before many pregnancies are clinically recognized.  

For postnatal metabolic and neuromuscular phenotypes, the critical periods appear to be times of increased metabolic demand or stress, such as infancy (rapid growth and frequent illnesses), childhood, and adolescence (growth spurts and increased physical activity). Early diagnosis and initiation of riboflavin therapy during or before these windows likely optimize outcomes by preventing repeated metabolic crises and chronic muscle damage.[6][8][17][4][26][34] Conversely, prolonged untreated disease, as in the severe neuromuscular adult patient, leads to progressive deficits that are only partially reversible later.[8][8]  

## 8. Inheritance, Epidemiology, and Population Genetics

### 8.1 Inheritance pattern and penetrance

All reported cases of SLC25A32 deficiency have exhibited autosomal recessive inheritance. The NEJM index patient was compound heterozygous for two SLC25A32 mutations, with each parent carrying one variant and being clinically unaffected, consistent with recessive transmission.[6][11] The severe neuromuscular case occurred in a 51‑year‑old man born to consanguineous parents and was homozygous for a null SLC25A32 variant; his parents were presumed heterozygous carriers.[8][8] The Omani patients were born to consanguineous parents and all three affected individuals were homozygous for p.Gly91Val, while their parents were unaffected carriers.[17][4] The NTD fetus with biallelic loss‑of‑function variants also fits a recessive pattern, although parental genotype details were not extensively described.[12][19][19][35]  

Within families carrying clearly pathogenic biallelic variants, penetrance appears to be complete: all homozygous or compound heterozygous individuals exhibit some form of SLC25A32‑related phenotype, whether neuromuscular, metabolic, or developmental. However, expressivity is highly variable, as discussed below. No evidence currently supports dominant inheritance, anticipation, or germline mosaicism as mechanisms in this disease.  

### 8.2 Expressivity and genotype–phenotype correlation

SLC25A32 deficiency displays marked variable expressivity, with phenotypes ranging from lethal NTDs to isolated hypoketotic hypoglycemia or mild exercise intolerance. Available data suggest a rough genotype–phenotype correlation in which alleles predicted to completely abolish SLC25A32 function (e.g., frameshifts, nonsense mutations, severe promoter/5′ UTR disruptions) are associated with more severe phenotypes (NTDs or severe neuromuscular disease), whereas missense variants that partially retain function underlie milder neuromuscular or metabolic phenotypes.[6][8][12][17][19][8][4][34]  

For example, the NTD fetus carried two truncating alleles (p.Trp90fs and p.Gly131Ter), analogous in severity to the gene‑trap knockout in mice that produced 100% penetrant exencephaly and craniorachischisis.[12][19][19][35] The severe neuromuscular adult patient had a homozygous variant that likely eliminated production of full‑length SLC25A32 protein, leading to a profound, progressive phenotype.[8][8] By contrast, the NEJM index patient and the Chinese child with clubfeet both had compound heterozygous missense/truncating or missense/missense combinations and exhibited survivable neuromuscular disease that responded well to riboflavin.[6][11][34] The Omani patients, with a homozygous p.Gly91Val missense variant, displayed primarily metabolic decompensation without neuromuscular involvement at the time of reporting.[17][4]  

Nevertheless, the small number of cases and differing environmental exposures (e.g., timing of diagnosis and therapy) preclude definitive quantitative genotype–phenotype maps. It is also possible that additional genetic modifiers in riboflavin metabolism or one‑carbon pathways influence expressivity.  

### 8.3 Epidemiology and population distribution

SLC25A32 deficiency is extremely rare, with only a handful of published cases worldwide. No reliable prevalence or incidence estimates exist, and major epidemiologic databases (e.g., CDC, WHO, GBD) do not separately track this condition. Orphanet classifies “Multiple acyl‑CoA dehydrogenase deficiency, mild type” as a rare disorder without precise prevalence estimates; SLC25A32‑related cases represent a tiny subset of this group.[18][22][23][37]  

Geographically, reported cases include patients from France (NEJM index case), the Netherlands (severe neuromuscular case), Oman (three hypoglycemia‑predominant patients from two families), China (RREI case with clubfeet), and one anencephalic fetus of unspecified but likely U.S. or Chinese origin in NTD cohorts.[6][8][11][17][19][8][4][34][35] The Omani p.Gly91Val variant appears to be a local founder mutation in consanguineous families, highlighting the role of consanguinity in unmasking rare recessive disorders.[17][4] In the general population, SLC25A32 appears to be tolerant of heterozygous loss of function, with numerous heterozygous carriers present in gnomAD and clinical cohorts without overt disease.[27]  

Sex distribution among reported cases is roughly balanced, with both males and females affected; no sex‑linked differences in phenotype have been described. Age distribution spans from infancy through mid‑adulthood, with the most severe embryonic phenotype detected in fetuses and the neuromuscular/metabolic phenotypes manifesting in childhood.[6][8][17][19][8][4][34][35]  

## 9. Diagnostics and Differential Diagnosis

### 9.1 Clinical and biochemical evaluation

Diagnosis of SLC25A32 deficiency typically begins with recognition of a clinical picture suggestive of MADD or FAO disorder in the absence of mutations in conventional MADD genes (ETFA, ETFB, ETFDH). In neuromuscular presentations, key clinical findings include childhood‑onset exercise intolerance, proximal muscle weakness, early‑onset ataxia and myoclonus in severe cases, and often normal or subtly abnormal neurological examination early on.[6][8][8][28] In metabolic presentations, recurrent episodes of vomiting, lethargy, and hypoketotic hypoglycemia in infancy, especially in the context of febrile illness or fasting, are salient.[17][4][31]  

Standard laboratory tests include plasma acylcarnitine profiling by tandem mass spectrometry and urine organic acid analysis by gas chromatography–mass spectrometry. In SLC25A32 deficiency, acylcarnitine profiles show elevations of multiple acylcarnitines across chain lengths (C4–C18), reminiscent of classical MADD, and organic acid analysis reveals increased ethylmalonic acid, dicarboxylic acids, and other metabolites indicative of generalized FAO impairment.[6][8][17][8][4][22][23][37] In hypoglycemic episodes, blood glucose is low with inappropriately low ketone bodies (hypoketosis), and lactate may be normal or elevated depending on the degree of mitochondrial dysfunction.[17][4][31][34]  

Muscle biopsy, while not always necessary in the era of exome sequencing, can provide strong supportive evidence. Typical findings in neuromuscular SLC25A32 deficiency include ragged‑red fibers, abundant subsarcolemmal mitochondria, lipid droplet accumulation, cytochrome c oxidase–negative fibers, and reduced activity of complex II and, variably, other respiratory chain complexes.[6][8][8][29][22] These histologic and biochemical findings support a diagnosis of mitochondrial myopathy with FAD‑dependent respiratory chain involvement.  

### 9.2 Genetic testing

Definitive diagnosis of SLC25A32 deficiency rests on identification of biallelic pathogenic variants in SLC25A32 through molecular genetic testing. Given the phenotypic and biochemical overlap with MADD, gene panels for FAO disorders or mitochondrial diseases that include SLC25A32 can be used, but in many reported cases, whole exome sequencing (WES) was the diagnostic tool that uncovered SLC25A32 variants after negative testing of more common genes.[6][8][17][8][4][23]  

For the NEJM index patient, targeted sequencing of ETFA, ETFB, and ETFDH was negative, prompting a search for defects in FAD biosynthesis, transport, or metabolism; whole exome sequencing and candidate gene analysis identified compound heterozygous SLC25A32 mutations.[6][11] In the severe neuromuscular case, exome sequencing similarly revealed a novel homozygous SLC25A32 variant after a long diagnostic odyssey.[8][8] In the Omani cohort, WES performed because of MADD‑like biochemical profiles found homozygous p.Gly91Val in SLC25A32.[17][4] These experiences underscore the utility of WES or comprehensive gene panels in patients with MADD‑like biochemical patterns without ETFA/ETFB/ETFDH variants, as also emphasized by GeneReviews for MADD.[23]  

Once SLC25A32 pathogenic variants are identified in a proband, targeted familial testing can confirm segregation and identify carriers. Prenatal genetic diagnosis is theoretically possible for at‑risk pregnancies if familial variants are known, although no such cases have yet been reported for the neuromuscular or metabolic phenotypes; in the NTD context, SLC25A32 resequencing in NTD fetuses identified biallelic variants post‑hoc.[19][19][35]  

Chromosomal microarray, karyotyping, and FISH are not typically informative for SLC25A32 deficiency, as the disease is caused by single‑gene sequence variants rather than large‑scale structural rearrangements.[25]  

### 9.3 Omics‑based diagnostics and biomarkers

Metabolomics‑based diagnostics are already integral to the recognition of SLC25A32 deficiency via acylcarnitine and organic acid analyses; more sophisticated metabolomic profiling, as used by Peng et al., can further reveal characteristic patterns of glycine, dimethylglycine, sarcosine, and folate intermediates that may serve as research biomarkers.[14][34] Elevated plasma acylcarnitines and urinary organic acids mimicking MADD, in the absence of ETFA/ETFB/ETFDH mutations, is a strong biochemical clue to SLC25A32 or other FAD‑related disorders.[6][8][17][8][4][22][23][26][37]  

To date, no specific circulating protein biomarkers (e.g., serum SLC25A32 levels) have been described. Transcriptomic or proteomic profiling of patient tissues has not been reported in detail, although one might expect upregulation of mitochondrial biogenesis pathways in muscle and altered expression of one‑carbon metabolism genes in embryonic brain in animal models.[14][34]  

### 9.4 Differential diagnosis

The differential diagnosis of SLC25A32 deficiency depends on the presenting phenotype. For neuromuscular RREI presentations, key differentials include classical MADD due to ETFA, ETFB, or ETFDH mutations; riboflavin transporter deficiency (Brown–Vialetto–Van Laere syndrome) due to SLC52A2 or SLC52A3 mutations; FAD synthase deficiency (FLAD1 variants); and other mitochondrial myopathies with exercise intolerance and ragged‑red fibers.[22][23][24][26][28][37] Clinical clues favoring SLC25A32 deficiency over SLC52A2/3‑related disorders include absence of cranial neuropathies and hearing loss, and presence of MADD‑like acylcarnitine abnormalities rather than predominantly neuropathic features.[22][23][24][26]  

For hypoketotic hypoglycemia–predominant presentations, the main differentials are primary FAO disorders such as medium‑chain acyl‑CoA dehydrogenase (MCAD) deficiency, very long‑chain acyl‑CoA dehydrogenase (VLCAD) deficiency, and carnitine transporter defects, as well as classical MADD.[22][23][31][37] Distinguishing features for SLC25A32 deficiency include a broader acylcarnitine elevation pattern (multi‑chain‑length), negative ETFA/ETFB/ETFDH sequencing, and normalization of profiles with riboflavin therapy.[17][4][22][23][26][37]  

In the context of NTDs, differential diagnosis encompasses the wide array of genetic and environmental causes of exencephaly and anencephaly, including variants in folate receptor genes, RFC/SLC19A1, MTHFD1L, planar cell polarity genes, and maternal folate deficiency.[19][19][35] Biallelic SLC25A32 truncating variants are one among many contributors and are distinguished by their specific link to mitochondrial one‑carbon metabolism and formate‑rescuable phenotypes in mice.[12][19][19][35]  

## 10. Outcome and Prognosis

### 10.1 Survival and mortality

For survivable neuromuscular and metabolic forms of SLC25A32 deficiency, no disease‑specific mortality data have been published, and survival appears to be largely determined by the severity and management of metabolic crises and neuromuscular impairment. The NEJM index patient and the severe neuromuscular case were alive into adolescence and mid‑adulthood, respectively, and responded to riboflavin therapy, suggesting that life expectancy can be substantial.[6][8][11][8] The Omani patients were alive and without further hypoglycemic episodes after initiation of riboflavin and carnitine therapy; their long‑term survival has not yet been reported but is expected to be near‑normal if metabolic crises are prevented.[17][4]  

By contrast, the NTD phenotype associated with complete SLC25A32 loss is embryonic or perinatal lethal, as evidenced by Slc25a32−/− mice and the anencephalic human fetus.[12][19][19][35] In these cases, death results directly from structural malformations incompatible with postnatal life.  

### 10.2 Morbidity, disability, and quality of life

Morbidity in SLC25A32 deficiency can be substantial, particularly in untreated or late‑treated neuromuscular cases. The adult patient described by Hellebrekers et al. had decades of progressive neuromuscular decline, leading to severe disability by age 51, with ataxia, dysarthria, myoclonus, and muscle weakness limiting independence.[8][8] Even after riboflavin therapy, some neurologic deficits persisted, indicating irreversible damage from long‑standing mitochondrial dysfunction.[8][8]  

In milder cases and in those treated early, quality of life appears to be much better. The NEJM index patient experienced marked improvement in exercise tolerance and was presumably able to participate in normal activities after riboflavin therapy, although formal quality‑of‑life measures were not reported.[6][11] Omani patients, once protected from hypoglycemic episodes, presumably had improved developmental and functional outcomes, though again systematic assessments are lacking.[17][4] Peng et al.’s patient had improvement in dyspnea and fatigue, but musculoskeletal deformities and mild neuropsychological abnormalities remained, indicating that some aspects of the phenotype may not be fully reversible even with metabolic correction.[34]  

Acute morbidity in the hypoglycemia‑predominant phenotype stems from recurrent hypoglycemic crises, which carry risks of seizures, encephalopathy, and developmental delay if not promptly treated. Chronic morbidity in neuromuscular phenotypes arises from persistent exercise intolerance, fatigue, and neuromotor impairment, affecting education, employment, and social participation.  

### 10.3 Prognostic factors

Key prognostic factors in SLC25A32 deficiency likely include the nature of the underlying mutations (degree of residual function), age at diagnosis, timing and adequacy of riboflavin therapy, and the presence or absence of neurologic involvement at baseline. Patients with hypomorphic missense variants diagnosed early and treated consistently with riboflavin and supportive measures are expected to have the best prognosis, with minimal long‑term disability.[6][17][4][26][34] Conversely, individuals with null or near‑null alleles, particularly if diagnosis is delayed, may experience progressive neuromuscular deterioration and incomplete recovery.[8][8]  

The embryonic NTD phenotype represents the worst‑case scenario, with essentially 100% mortality. In mice, maternal formate supplementation substantially improved neural tube closure but did not fully restore viability, suggesting that additional defects beyond NTC may limit survival.[12][19][19][35]  

Biochemical markers such as degree of acylcarnitine elevation, severity of hypoketotic hypoglycemia, and residual complex II activity in muscle may correlate with clinical severity, but systematic prognostic models have not been developed due to the small case numbers.[8][17][8][4][22][37]  

## 11. Treatment and Management

### 11.1 Riboflavin pharmacotherapy

Riboflavin (vitamin B2, CHEBI:17015 (riboflavin)) supplementation is the cornerstone of therapy for SLC25A32 deficiency and broader mitochondrial FAD‑related disorders. Once ingested, riboflavin is converted to FMN and FAD in cells, increasing intracellular FAD pools. In the context of SLC25A32 deficiency, high‑dose riboflavin appears to raise cytosolic FAD to levels that partially overcome impaired mitochondrial transport, increasing the fraction of FAD that can enter mitochondria via residual transporter activity or passive diffusion, thereby restoring FAD‑dependent enzyme function.[6][8][17][4][26][34]  

In the NEJM index case, the dose of riboflavin was not explicitly stated in the abstract, but oral therapy led to “dramatic improvement in the clinical and biologic abnormalities,” including normalization of acylcarnitine profiles and resolution of exercise intolerance.[6][11] In the severe neuromuscular adult, riboflavin at 10 mg three times daily improved exercise capacity, neurologic symptoms, and biochemical abnormalities, though formal dose–response data are lacking.[8][8] In the Omani hypoglycemia‑predominant patients, riboflavin doses ranged from 50 to 100 mg twice daily, combined with carnitine, and were associated with absence of recurrent hypoglycemic episodes.[17][4]  

A systematic review of riboflavin therapy in inherited metabolic diseases concluded that mitochondrial FAD transporter deficiencies (OMIM #616839) respond well to riboflavin supplementation, which “raises the intra-mitochondrial FAD concentration, which might compensate for the decreased FAD binding of enzymes.”[26] GeneReviews for MADD recommends high‑dose riboflavin (100–300 mg/day) for all patients with MADD, regardless of the precise genetic cause, as approximately 98% of late‑onset MADD patients respond to riboflavin.[23] By extension, similar or slightly lower doses may be beneficial in SLC25A32 deficiency, though optimal dosing has not been rigorously defined.  

### 11.2 Supportive metabolic management

In addition to riboflavin, supportive measures are important for preventing metabolic crises and optimizing energy metabolism. Avoidance of prolonged fasting is critical to reduce reliance on FAO and prevent hypoketotic hypoglycemia, particularly in infants and young children.[17][4][22][23][37] Frequent carbohydrate‑rich meals and bedtime snacks, and in some cases use of slow‑release carbohydrate such as uncooked cornstarch, can help maintain euglycemia, though in the Omani cases, uncooked cornstarch was discontinued after diagnosis and riboflavin therapy without recurrence of hypoglycemia.[17][4]  

Carnitine supplementation is often used to facilitate excretion of accumulated acyl groups as acylcarnitines and to support residual FAO; the Omani patients received carnitine at doses around 1 g three times daily or 90 mg/kg/day.[17][4] Coenzyme Q10 (ubiquinone) was also provided to at least one patient, reflecting its role in the electron transport chain and potential to support residual mitochondrial function.[17][4] During acute metabolic crises, standard management includes intravenous glucose to suppress lipolysis and FAO, correction of acidosis, and supportive care.  

Physical therapy and rehabilitation interventions can help maintain muscle strength, coordination, and mobility in neuromuscular cases, and orthopedic management may be needed for structural deformities such as clubfeet and fibular hypoplasia, although Peng et al. noted that neither riboflavin nor surgery fully prevented development of clubfeet in their patient.[34]  

### 11.3 Advanced and experimental therapeutics

No gene therapy, RNA‑based therapy, or cell‑based therapy is currently available for SLC25A32 deficiency. Conceptually, AAV‑mediated gene replacement of SLC25A32 in affected tissues could restore mitochondrial FAD transport, but challenges include targeting multiple organs (muscle, liver, brain) and addressing embryonic NTD risk, which would require very early prenatal intervention. Gene editing approaches using CRISPR/Cas9 are similarly speculative at present.  

The most promising experimental therapeutic avenue in the context of NTDs is formate supplementation. In Slc25a32gt/gt mice, maternal supplementation with 0.1 M calcium formate rescued neural tube closure in approximately 78% of homozygous embryos, demonstrating that bypassing the mitochondrial block in formate production can correct the developmental defect.[12][19][19][35] However, these embryos still had compromised overall development and did not necessarily survive to term, highlighting limits of this strategy.[19] Whether periconceptional formate supplementation could reduce NTD risk in human carriers of SLC25A32 variants is unknown and would require careful safety evaluation and clinical trials.  

### 11.4 Treatment strategies and personalized medicine

Given the rarity of SLC25A32 deficiency, no formal treatment guidelines or algorithms exist specific to this disease. Management strategies are largely extrapolated from broader MADD and FAO disorder guidelines and from general principles of riboflavin‑responsive metabolic diseases.[22][23][26][37] A reasonable approach includes early initiation of high‑dose riboflavin upon suspicion of MADD‑like disease, even before genetic confirmation, given its benign safety profile and high likely benefit; concurrent metabolic support (avoidance of fasting, carnitine supplementation) and close biochemical monitoring; and subsequent tailoring of therapy based on clinical response and genetic findings.  

Personalized medicine principles can be applied by considering genotype (e.g., null vs hypomorphic alleles), residual enzyme activities, and patterns of organ involvement. For example, patients with primarily hepatic manifestations may need stricter fasting avoidance, while those with predominant neuromuscular involvement may benefit more from targeted physiotherapy and neurologic rehabilitation. As more cases are identified, genotype–response correlations to riboflavin doses may emerge, enabling individualized dosing regimens.  

## 12. Prevention

### 12.1 Primary prevention

Primary prevention of SLC25A32 deficiency at the genetic level is theoretically possible through carrier screening and reproductive options (e.g., preimplantation genetic testing) in families known to carry pathogenic variants. However, given the extreme rarity of the disease and the current focus of carrier screening programs on more common conditions, routine population‑level screening for SLC25A32 variants is not implemented. In highly consanguineous populations or in families with a known history of SLC25A32‑related disease, targeted carrier testing may be appropriate as part of genetic counseling.  

For the NTD phenotype, primary prevention efforts generally focus on periconceptional folic acid supplementation, which has robust evidence for reducing NTD risk in the general population.[35] However, in Slc25a32 knockout mice, 5‑methyl‑THF and other folate species did not rescue NTDs, whereas formate did, suggesting that standard folic acid supplementation may not be sufficient in the context of complete SLC25A32 loss.[12][19][19][35] Nonetheless, because SLC25A32 is only one of many genes in the one‑carbon pathway, and because folate deficiency is a common and modifiable risk factor, folic acid supplementation remains a key preventive measure for NTDs at the population level.  

### 12.2 Secondary and tertiary prevention

Secondary prevention in SLC25A32 deficiency involves early detection of disease before irreversible complications develop. Newborn screening programs already detect many FAO disorders via acylcarnitine profiling; SLC25A32 deficiency could theoretically be picked up incidentally through a MADD‑like acylcarnitine pattern, although distinguishing it from classical MADD would require further genetic testing.[18][22][23][37] Inclusion of SLC25A32 in extended gene panels for infants flagged by newborn screening as having MADD‑like profiles could facilitate early diagnosis and initiation of riboflavin therapy, thereby preventing neuromuscular damage and recurrent hypoglycemia.  

Tertiary prevention focuses on minimizing complications and disability in individuals with established SLC25A32 deficiency. This includes preventing metabolic crises through dietary management and prompt treatment of intercurrent illnesses; maintaining muscle function and mobility through physical therapy; providing assistive devices or orthopedic interventions as needed; and monitoring for and managing potential long‑term complications such as cardiomyopathy or liver disease, although these have not yet been prominently reported.[17][4][22][23][37] Genetic counseling for affected families helps prevent recurrence and supports informed reproductive decisions.  

### 12.3 Counseling and public health aspects

Genetic counseling is essential for families affected by SLC25A32 deficiency. Counselors can explain the autosomal recessive inheritance pattern, recurrence risks (25% for each pregnancy of two carriers), options for carrier testing among relatives, and reproductive choices including preimplantation genetic testing and prenatal diagnosis.[11][17][4][23] In communities with high consanguinity, public health education on risks of autosomal recessive disorders and availability of genetic services may help reduce the burden of rare recessive diseases, including SLC25A32 deficiency.  

At present, no specific public health interventions target SLC25A32 deficiency due to its rarity. However, general policies that support expanded newborn screening, access to genetic testing, and coverage of essential metabolic therapies such as riboflavin and carnitine indirectly benefit individuals with this condition.  

## 13. Other Species and Natural Disease

### 13.1 Orthologous genes and conservation

SLC25A32 is highly conserved across vertebrates. In mouse, the orthologous gene is Slc25a32, located on a syntenic region of the murine genome and annotated in NCBI Gene as encoding “solute carrier family 25, member 32,” with FAD transmembrane transporter activity and involvement in mitochondrial FAD transmembrane transport.[13] This conservation underlies the successful modeling of human SLC25A32 deficiency in mice, as discussed below. Orthologs of SLC25A32 or its functional equivalents (e.g., FLX1 in yeast) are also present in lower eukaryotes, reflecting the fundamental importance of mitochondrial FAD transport across evolution.[6][11][28]  

### 13.2 Natural disease in non‑human species

To date, no naturally occurring SLC25A32 deficiency has been reported in domesticated animals such as dogs, cats, or livestock, nor in wildlife species, in the veterinary or comparative pathology literature. Online Mendelian Inheritance in Animals (OMIA) does not list SLC25A32‑related diseases, and major veterinary databases have not reported conditions analogous to human RREI or hypoketotic hypoglycemia attributable to SLC25A32 variants. This absence may reflect under‑recognition, early lethality, or fundamental differences in metabolic backup pathways across species. At present, SLC25A32 deficiency appears to be a human disease with experimental analogs in laboratory animals rather than a widely recognized natural veterinary condition.  

### 13.3 Zoonotic and cross‑species considerations

SLC25A32 deficiency is a non‑infectious, non‑communicable genetic disorder with no zoonotic potential or cross‑species transmissibility. The only cross‑species relevance lies in the use of animal models to study disease mechanisms and potential interventions.  

## 14. Model Organisms

### 14.1 Mouse models

Mouse models have been instrumental in elucidating the developmental and metabolic roles of Slc25a32. The first described model was a gene‑trap knockout (Slc25a32gt/gt), in which disruption of the Slc25a32 gene resulted in embryos that died in utero with 100% penetrant cranial NTDs, specifically exencephaly and craniorachischisis, and severe craniofacial defects.[12][19][19][35] These embryos displayed failed neural tube closure in the head region at embryonic days E10.5 and E12.5, recapitulating the human anencephaly phenotype observed in a fetus with biallelic SLC25A32 loss‑of‑function variants.[19][19][35] Maternal supplementation with 0.1 M calcium formate rescued neural tube closure in 78% of Slc25a32gt/gt embryos, establishing the critical role of mitochondrial formate production in this developmental process.[12][19][19][35]  

More recently, Peng et al. created a series of Slc25a32 knock‑in and knockout mice using CRISPR/Cas9 to model human missense mutations. Homozygous Slc25a32Y174C/Y174C and Slc25a32K235R/K235R mice, as well as compound heterozygous Slc25a32Y174C/K235R animals, were viable and exhibited mild motor impairment, reduced muscle strength, and impaired exercise tolerance on rotarod and forced swimming tests, though differences did not always reach statistical significance.[14][34] These mice had biochemical abnormalities mirroring those of the human patient, including MADD‑like acylcarnitine profiles and impaired mitochondrial FAD uptake but normal mitochondrial folate uptake.[14][34]  

A separate Slc25a32 “knockout” line was generated by an unintended splicing mutation (c.552G>A) introduced during the creation of the Y174C mutant; this mutation interfered with Slc25a32 splicing and eliminated normal transcripts, and was used as a null allele (Slc25a32−).[14][34] Homozygous Slc25a32−/− mice had embryonic lethality with NTDs similar to Slc25a32gt/gt animals, and embryos displayed profound mitochondrial FAD shortage, impaired FAD‑dependent enzymes in FAO and glycine cleavage, glycine accumulation, reduced glycine‑derived formate, and folate intermediate perturbations.[14][34]  

Collectively, these mouse models recapitulate key aspects of human SLC25A32 deficiency: embryonic NTDs with complete loss of function, mild neuromuscular phenotypes with hypomorphic missense variants, and central biochemical defects in mitochondrial FAD transport and one‑carbon metabolism.[12][14][19][19][34][35] They serve as powerful platforms for testing interventions such as riboflavin and formate supplementation and for exploring tissue‑specific roles of SLC25a32.  

### 14.2 Yeast and cellular models

At the cellular level, yeast has been used as a model for SLC25A32 function. The yeast FLX1 gene encodes a mitochondrial carrier that transports FAD into mitochondria, and human SLC25A32 can complement FLX1 deficiency.[6][11][28] Schiff et al. introduced the human p.Arg147His missense mutation into FLX1 and showed that it caused severe growth defects under conditions that required mitochondrial respiration, which were rescued by wild‑type SLC25A32 expression, confirming that this variant impairs FAD transporter function.[6][11]  

Patient‑derived fibroblast cell lines have also been studied. In the severe neuromuscular case, fibroblasts showed decreased ATP production and deficiency of FAD‑dependent mitochondrial enzymes, while lipoic acid–dependent enzymes were less affected.[8][8] In Peng et al.’s study, patient fibroblasts and Slc25a32 mutant mouse cells were used for mitochondrial uptake assays of radiolabeled FAD and folate, demonstrating selective impairment of FAD transport.[14][34] These cellular models provide controlled systems for dissecting transporter function, assessing the impact of specific mutations, and testing pharmacologic interventions.  

### 14.3 Limitations of current models

While animal and cellular models have greatly advanced understanding of SLC25A32 deficiency, they have limitations. Mouse models may not fully capture the human neuromuscular phenotype, as knock‑in mice with missense mutations showed only mild motor impairment, whereas human patients can exhibit severe ataxia and myoclonus.[8][14][8][34] Differences in metabolic rate, diet, and compensatory pathways across species may account for these discrepancies. Embryonic NTD phenotypes in mice and humans are broadly similar, but the full spectrum of organ involvement and long‑term outcomes in rescued embryos remains incompletely characterized.[12][19][19][35]  

Yeast and fibroblast models lack the complex tissue interactions present in whole organisms and may not replicate cell‑type–specific vulnerabilities, such as those in motor neurons or hepatocytes. Nevertheless, together these models provide a robust mechanistic framework for SLC25A32 deficiency and a starting point for preclinical therapeutic exploration.  

## 15. Broader Biological Roles and Cancer Associations

Although not directly related to SLC25A32 deficiency as a loss‑of‑function disease, it is noteworthy that SLC25A32 is overexpressed in certain cancers and may contribute to tumor metabolism. A recent study in glioblastoma reported that SLC25A32 is upregulated in glioma tissues, correlates with worse clinical features, and promotes malignant progression by activating the PI3K‑AKT signaling pathway.[36] The authors concluded that “SLC25A32 promotes malignant progression of glioblastoma by activating PI3K‑AKT signaling pathway,” and suggested it as a potential therapeutic target.[36]  

This oncogenic role likely reflects the broader importance of mitochondrial one‑carbon metabolism and FAD‑dependent reactions in supporting nucleotide synthesis, redox balance, and proliferative signaling in cancer cells. While distinct from the recessive deficiency state, these observations emphasize that SLC25A32 operates at the nexus of bioenergetics and biosynthesis in multiple contexts. Understanding how SLC25A32 activity is regulated in normal and malignant tissues could yield insights relevant both to cancer biology and to potential therapies for SLC25A32 deficiency, for example by identifying small molecules that modulate transporter function.  

## Conclusion and Future Directions

SLC25A32 deficiency, caused by autosomal recessive loss‑of‑function mutations in the mitochondrial FAD transporter gene SLC25A32 (HGNC:29683), exemplifies how disruption of a single mitochondrial carrier can reverberate through multiple metabolic networks to produce a diverse spectrum of human disease phenotypes. At one end of this spectrum lies riboflavin‑responsive exercise intolerance, a neuromuscular disorder marked by mitochondrial myopathy, MADD‑like biochemical abnormalities, and dramatic clinical improvement with high‑dose riboflavin therapy.[6][8][11][8][26][28] At another lies hypoketotic hypoglycemia without neuromuscular symptoms, reflecting predominant hepatic FAO impairment that is likewise preventable with riboflavin.[17][4] At the most severe extreme, complete SLC25A32 loss leads to lethal cranial NTDs in mice and humans, attributable to impaired mitochondrial FAD‑dependent glycine cleavage, reduced glycine‑derived formate, and consequent derangement of folate‑mediated one‑carbon metabolism during neurulation.[12][14][19][19][34][35]  

Mechanistically, convergent human and mouse data support a model in which SLC25A32 functions primarily as a mitochondrial FAD transporter localized to the inner mitochondrial membrane (GO:0005743), and its deficiency produces a mitochondrial FAD shortage that impairs a wide array of FAD‑dependent enzymes in FAO, the electron transport chain, amino acid catabolism, and one‑carbon metabolism.[5][14][22][34][37] The resulting energy deficit in skeletal muscle causes exercise intolerance (HP:0003546) and ragged‑red fibers (HP:0003200), while hepatic FAO failure yields hypoketotic hypoglycemia (HP:0001985) under catabolic stress.[6][8][17][8][4][22][29][31][37] In embryos, failure of mitochondrial one‑carbon metabolism disrupts neural tube closure, an effect that can be partially rescued in mice by maternal formate but not folate supplementation, illustrating the specificity of metabolic requirements during development.[12][19][19][35]  

Clinically, SLC25A32 deficiency remains under‑recognized, with only a handful of reported cases worldwide. However, its biochemical signature is indistinguishable from that of MADD, and experience from MADD and other riboflavin‑responsive disorders suggests that many individuals currently labeled as having “MADD of unknown genetic etiology” may harbor defects in SLC25A32 or related riboflavin pathway genes.[16][22][23][26][37] Routine inclusion of SLC25A32 in gene panels for FAO disorders and mitochondrial myopathies, and systematic reevaluation of MADD‑like cases with negative ETFA/ETFB/ETFDH sequencing using WES or WGS, are likely to increase case ascertainment. In metabolic clinics, a high index of suspicion should be maintained for SLC25A32 deficiency in patients with MADD‑like biochemical profiles, negative ETF gene testing, and marked responsiveness to riboflavin.[6][8][17][4][23][26]  

From a therapeutic standpoint, riboflavin supplementation is a safe and highly effective intervention for the neuromuscular and metabolic manifestations of SLC25A32 deficiency. Evidence from individual cases and systematic reviews supports early, empiric administration of high‑dose riboflavin in suspected MADD‑like disorders, ideally before genetic confirmation, to prevent irreversible neuromuscular damage and metabolic crises.[6][8][17][4][23][26][34] Future work should aim to optimize dosing strategies, clarify the role of adjunctive therapies such as carnitine and CoQ10, and define long‑term outcomes under treatment. In the NTD context, translational research bridging mouse formate supplementation data to potential human interventions could open new avenues for preventing a subset of folate‑resistant NTDs, although safety and efficacy must be rigorously evaluated.[12][19][19][35]  

Research priorities include detailed natural history studies of SLC25A32‑deficient patients, development of standardized outcome and quality‑of‑life measures, exploration of genotype–phenotype–treatment correlations, and expansion of multi‑omics profiling to capture tissue‑specific effects. At the basic science level, further characterization of SLC25A32’s substrate specificity, regulation, and interaction partners in the mitochondrial inner membrane will refine understanding of its role in metabolism and might identify druggable nodes to enhance residual function. The intersection of SLC25A32 activity with cancer metabolism, as seen in glioblastoma, underscores the broader biological importance of this transporter and may yield unexpected insights into both oncogenesis and inherited metabolic disease.[34][36]  

In summary, SLC25A32 deficiency is a paradigmatic mitochondrial cofactor transport disorder that links riboflavin metabolism, FAO, and one‑carbon metabolism to neuromuscular health and neural tube development. Its study demonstrates how careful integration of human genetics, biochemistry, animal modeling, and targeted therapy can unravel the mechanisms of an ultra‑rare disease and, in doing so, illuminate fundamental principles of mitochondrial physiology with implications far beyond this single gene.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 13 |
| Resolved | 13 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| References weighed for topical relevance | 13 |
| On topic | 10 |
| Off topic | 0 |

All extracted references resolved successfully.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 14 |
| Resolved | 12 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 1 |
| Terms whose name was checked | 12 |
| Terms named correctly | 11 |
| Terms named as a **different** term | 0 |
| Terms whose name is worth a second look | 1 |

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `CHEBI:17015` (5 mentions) - the report calls it "riboflavin", "High‑dose riboflavin"; CHEBI calls it **riboflavin**

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `CHEBI:17015` - called "riboflavin", "High‑dose riboflavin"

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `ORPHA:394532` (2 mentions), reported as "Multiple acyl‑CoA dehydrogenase deficiency, mild type"

12 of 14 terms resolved to a current term; the rest could not be looked up either way.