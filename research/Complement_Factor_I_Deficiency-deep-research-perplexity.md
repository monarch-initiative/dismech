---
provider: perplexity
model: sonar-deep-research
cached: false
start_time: '2027-01-02T05:56:14.125259'
end_time: '2027-01-02T06:03:11.392977'
duration_seconds: 417.27
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Complement Factor I Deficiency
  mondo_id: MONDO:0012594
  category: Mendelian
  causal_genes: CFI
  omim_id: OMIM:610984
  synonyms: C3 inactivator deficiency; complement component 3 inactivator deficiency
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
  total_references: 2
  verified: 2
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  relevance_assessed: 2
  on_topic: 2
  validator_version: 0.8.0
term_validation:
  total_terms: 10
  verified: 3
  not_found: 0
  obsolete: 0
  unverifiable: 5
  confabulation_rate: 0.0
  labels_checked: 3
  labels_matching: 2
  labels_variant: 1
  not_configured: 2
  not_configured_terms:
  - OMIM:610984
  - ORPHA:200418
  service_unreachable: 5
  obsolescence_unchecked: 1
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Complement Factor I Deficiency
- **MONDO ID:** MONDO:0012594 (if available)
- **Causal gene(s):** CFI
- **OMIM:** OMIM:610984
- **Synonyms:** C3 inactivator deficiency; complement component 3 inactivator deficiency
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Complement Factor I Deficiency** covering all of the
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

# Complement Factor I Deficiency (CFID): An Integrated Review of Genetics, Pathophysiology, Clinical Phenotypes, and Management

Complement factor I deficiency is a rare Mendelian immunodeficiency caused by pathogenic variants in the *CFI* gene, which encodes the serine protease complement factor I, a key regulator of the complement system alternative and classical pathways.[1][2][5] Individuals with complete or near-complete loss of factor I typically present in childhood with recurrent, often severe infections by encapsulated bacteria, especially *Neisseria meningitidis*, *Streptococcus pneumoniae* and *Haemophilus influenzae*, along with characteristic complement profiles showing low or undetectable factor I and secondary consumption of C3, factor B and factor H.[3][5][12] More recently, systematic analyses and expanded case series have demonstrated a broader phenotypic spectrum that includes immune dysregulation, glomerulonephritis with isolated C3 deposits (C3 glomerulopathy), vasculitis, systemic lupus erythematosus–like disease, and sterile neuroinflammation, with distinct genotype–phenotype correlations between truncating versus missense or splicing variants in *CFI*.[7][8][10] The disorder is inherited in an autosomal recessive fashion in its complete form, is ultra-rare worldwide, and is increasingly recognized both through targeted complement workups and through genomic approaches, with prevention strategies centered on vaccination and antibiotic prophylaxis rather than factor replacement.[2][7][14] This report synthesizes current data up to late 2025 on disease definition, molecular genetics, mechanistic pathways, clinical manifestations, diagnostics, prognosis, and management, including the emerging role of novel assays such as a commercial C3c ELISA and of updated systematic reviews that now encompass several dozen molecularly confirmed cases.[7][8][10]

## 1. Disease Information and Nomenclature

### 1.1 Definition and clinical concept

Complement factor I deficiency is a primary immunodeficiency and complement regulatory protein defect characterized by quantitative or functional deficiency of complement factor I (FI), leading to uncontrolled activation of the alternative complement pathway and secondary depletion of complement components, most notably C3.[3][5][12] The genetic basis in its canonical form is biallelic loss-of-function variants in *CFI* on chromosome 4q25, resulting in absent or markedly reduced FI protein and a distinctive complement profile in serum.[1][2][5] Clinically, patients exhibit increased susceptibility to recurrent pyogenic infections, particularly of the upper and lower respiratory tract, middle ear, meninges, skin, and urinary tract, and may develop life-threatening pneumonia, meningitis, or sepsis; a subset develop immune-mediated kidney disease manifesting as C3 glomerulopathy with isolated C3 glomerular deposits.[3][5][10][12] GARD describes it succinctly as “a disorder that affects the immune system” in which “people with this condition are prone to recurrent infections, including infections of the upper respiratory tract, ears, skin, and urinary tract” and “more serious infections such as pneumonia, meningitis, and sepsis,” while noting its association with glomerulonephritis and autoimmune disorders such as rheumatoid arthritis or systemic lupus erythematosus.[12] Orphanet similarly defines “immunodeficiency with factor I anomaly” as a rare genetic primary immunodeficiency characterized by increased susceptibility to recurrent, usually severe infections, especially by *N. meningitidis*, *H. influenzae* and *S. pneumoniae*, typically manifesting as otitis, sinusitis, bronchitis, pneumonia, and meningitis, accompanied by diminished or undetectable FI and variably decreased C3, factor B and factor H.[5]

The disease concept thus sits at the intersection of complement biology, innate immunity, and immune-mediated tissue injury. On one hand, absent FI leads to a functional deficiency of opsonic complement activity due to C3 consumption, predisposing to invasive disease by encapsulated bacteria. On the other hand, chronic complement dysregulation may promote inflammatory damage in tissues such as the glomerulus or central nervous system, contributing to glomerulonephritis, vasculitis, or sterile neuroinflammation.[7][8][10] MedGen describes hereditary deficiency of complement factor I (CFID) as associated with a “propensity to pyogenic infection,” often following an autosomal recessive inheritance pattern, and notes that a subset of patients develop a renal disease termed C3 glomerulopathy, characterized by glomerular C3 deposition and progressive renal dysfunction.[10] The entity is encapsulated in the MONDO ontology as MONDO:0012594 (complement factor I deficiency), which aggregates its various clinical labels under a unified disease concept.[16]

### 1.2 Identifiers and classification

Multiple biomedical terminologies and databases provide structured identifiers for complement factor I deficiency as a distinct Mendelian disease entity. These identifiers help to harmonize research and clinical data and are summarized here conceptually, with key ones tabulated.

OMIM assigns complement factor I deficiency the phenotype entry OMIM:610984 and notes that it is caused by heterozygous, homozygous, or compound heterozygous mutations in *CFI* at 4q25.[2] The OMIM entry emphasizes that hereditary deficiency of factor I is associated with a propensity to pyogenic infections and usually follows an autosomal recessive pattern, citing Vyse et al. (1996) as a landmark clinical description.[2] Orphanet classifies “immunodeficiency with factor I anomaly” under ORPHA:200418, describing it as a primary immunodeficiency disorder with the clinical and laboratory features noted above.[5] MedGen at NCBI provides a concept entry for complement factor I deficiency (Concept Id: C3463916), explicitly linking it to OMIM:610984 and Orphanet ORPHA:200418 and listing a broad set of associated Human Phenotype Ontology (HPO) features, including decreased circulating C3, factor B, factor H and factor I, glomerulonephritis, recurrent meningitis, and recurrent infections by *N. meningitidis*, *H. influenzae* and *S. pneumoniae*.[10][16]

The MONDO disease ontology, used in many integrative genomic platforms, assigns complement factor I deficiency the identifier MONDO:0012594, as reported in the MedGen entry’s cross-references.[16] This MONDO term corresponds to the broad clinical concept of FI deficiency as a Mendelian disease. Within SNOMED CT and other clinical terminologies, synonyms such as “complement factor I deficiency”, “complement factor 3i deficiency” and “complement component 3 inactivator deficiency” are mapped to specific codes, facilitating clinical documentation and decision support.[10][16] The Human Phenotype Ontology provides a specific term HP:0005356 (Decreased circulating complement factor I concentration), which is referenced in MedGen as the formal HPO descriptor for low FI levels.[6]

A simplified table of major identifiers can be described as follows. The disease is indexed in OMIM as 610984 (complement factor I deficiency) with *CFI* (217030) as the causative gene; in Orphanet as ORPHA:200418 (immunodeficiency with factor I anomaly); in MedGen as C3463916 (complement factor I deficiency); and in MONDO as MONDO:0012594 (complement factor I deficiency).[2][5][10][16] The HPO captures its core laboratory feature under HP:0005356 (Decreased circulating complement factor I concentration).[6] These identifiers are derived from curated, aggregated disease-level resources rather than individual electronic health records, although they are ultimately built upon accumulated case reports and small case series.

### 1.3 Synonyms and terminological issues

The disease has accumulated several synonyms that reflect both biochemical understanding and historical naming conventions. Commonly used alternative names include “complement factor I deficiency,” “complete factor I deficiency,” “immunodeficiency with factor I anomaly,” “C3 inactivator deficiency,” “complement component 3 inactivator deficiency,” and “complement factor 3i deficiency.”[5][10][12][16] GARD lists other names such as “c3 inactivator deficiency; cfid; complement component 3 inactivator deficiency; complement factor 3i deficiency; complement factor i deficiency; complete factor i deficiency; immunodeficiency with factor i anomaly,” highlighting the variety of labels that clinicians and laboratories may encounter.[12] MedGen similarly documents SNOMED CT synonyms including “complement factor 3i deficiency,” “complement component 3 inactivator deficiency,” and “complement factor I deficiency.”[10][16]

A key terminological distinction is between “complete” or “total” factor I deficiency and “partial” factor I deficiency. Complete deficiency refers to biallelic *CFI* variants that result in undetectable FI protein and typically very low alternative pathway activity, with absent FI on immunochemical assays such as Ouchterlony and near-zero FI quantitation.[3][4][7][8][18] Partial deficiency, in contrast, refers to heterozygous carriers with intermediate FI levels below the normal range but not absent, who may have partial impairment of complement regulation and an increased, though more modest, susceptibility to infections or immune dysregulation.[9][7] Orphanet’s term “immunodeficiency with factor I anomaly” is mostly used to denote complete or near-complete deficiency, but the literature emphasizes a continuum from complete to partial deficiency with overlapping but distinct risk profiles for infections and immune-mediated disease.[5][7][9]

Terminology can also be confusing because *CFI* variants are implicated in other complement-mediated disorders that are not simple FI deficiency syndromes. For example, specific *CFI* variants confer risk for age-related macular degeneration type 13 (AMD13), atypical hemolytic uremic syndrome (aHUS) with I factor anomaly, and C3 glomerulopathy, often with normal or only modestly reduced FI levels but altered functional properties of the protein.[1][10][17] NCBI Gene explicitly lists “Age related macular degeneration 13,” “Atypical hemolytic-uremic syndrome with I factor anomaly,” “Complement 3 glomerulopathy,” and “Factor I deficiency” as clinical conditions associated with *CFI*.[1] OMIM and ClinVar entries for particular *CFI* variants therefore often list multiple associated phenotypes, reflecting allelic heterogeneity and phenotype diversity, and this can complicate interpretation in a diagnostic context.[2][17]

### 1.4 Data sources and evidence base

The information synthesized in this report derives primarily from aggregated disease-level resources and curated genetic databases, complemented by primary clinical and mechanistic literature. Key disease-level resources include OMIM, Orphanet, GARD, MedGen, and NCBI Gene, which summarize clinical features, inheritance, and associated genes based on systematic review of published cases.[1][2][5][10][12][16] For example, the OMIM entry 610984 integrates early reports by Vyse et al. and others; the Orphanet entry ORPHA:200418 consolidates clinical and laboratory features along with classification; and GARD provides a lay-accessible but scientifically grounded overview.[2][5][12] 

The primary literature base consists largely of individual case reports, small families, and more recently, systematic reviews and small cohorts. Early series and case reports described families with complete FI deficiency and recurrent infections, often identified because of consanguinity and severe childhood disease.[3][4][9][18] For instance, Leitão et al. reported a Brazilian family in which three of seven children had complete FI deficiency and recurrent otitis, meningitis, and respiratory infections, with abnormal complement profiles.[3] González-Rubio et al. described a 23‑year‑old Spanish woman with total FI deficiency and recurrent meningitis episodes coinciding with the perimenstrual period.[4] Grumach et al. examined three generations of a Brazilian family with both complete and partial FI deficiency, documenting infectious morbidity in carriers.[9] Baracho et al. identified a specific homozygous two‑base insertion (1205insAT, now c.1176_1177dup, p.Trp393fs) in two Brazilian sisters with CFID, which remains a paradigmatic truncating variant.[17]

More recently, Rajabi et al. conducted the first comprehensive systematic review of complete *CFI* deficiency, identifying 49 patients with homozygous or compound heterozygous variants published from 1996 to November 2024 and integrating three novel cases.[7] A complementary study in 2025 evaluated a commercial C3c ELISA assay in six patients with complete FI deficiency, placing this ultra‑rare inborn error of immunity in the context of modern neuroimmunology and complement diagnostics.[8][10] Together, these sources provide a detailed but still incomplete picture of the disease’s clinical spectrum, genetics, and outcomes.

In summary, while individual patient data are the foundation, most descriptions used here are derived from aggregated and curated resources that synthesize multiple case-level observations. The rarity of the condition and the limited size of most cohorts are important limitations that will be revisited in later sections when discussing epidemiology, genotype–phenotype correlations, and prognosis.

## 2. Etiology and Genetic Basis

### 2.1 Causal gene and normal function of complement factor I

The causal gene for classical complement factor I deficiency is *CFI*, located on chromosome 4q25.[1][2][16] NCBI Gene (Gene ID 3426) describes *CFI* as encoding a serine proteinase that is essential for regulating the complement cascade and notes that defects in this gene cause complement factor I deficiency, an autosomal recessive disease associated with susceptibility to pyogenic infections.[1] The gene product, complement factor I (FI), is a glycoprotein that circulates in plasma and functions as a key inhibitor of complement activation by proteolytically cleaving activated C3b and C4b in the presence of specific cofactors such as factor H, complement receptor 1 (CR1), membrane cofactor protein (CD46), and C4b-binding protein.[3][5][18] By inactivating C3b and C4b, FI prevents uncontrolled amplification of the alternative pathway C3 convertase and limits formation of the classical pathway C3/C5 convertases.

From a biochemical standpoint, FI is a trypsin-like serine protease produced predominantly by hepatocytes and secreted into the circulation as a single-chain precursor that is cleaved into a heavy and light chain linked by a disulfide bond.[18] Its heavy chain contains multiple domains involved in substrate and cofactor binding, while the light chain harbors the catalytic serine protease domain. Factor I acts in the fluid phase or on cell surfaces where cofactors are present, cleaving C3b into iC3b and then further to C3c and C3dg fragments; these cleavage events irreversibly inactivate C3b’s ability to form C3 convertases, thereby downregulating complement activation.[3][11][18] In the absence of FI, as demonstrated in both human patients and *Cfi*‑knockout mice, C3b is not appropriately cleaved and accumulates, driving persistent complement turnover and consumption of C3, factor B, and factor H.[3][11][18] 

The importance of FI in complement homeostasis is underscored by genetic models. In a targeted knockout study, Pickering et al. generated *Cfi*‑deficient mice and showed that homozygous *Cfi*‑/‑ animals displayed uncontrolled alternative pathway activation with reduced C3, factor B, and factor H levels in plasma, closely recapitulating the complement profile of human FI‑deficient patients.[11] Plasma C3 in these mice circulated largely as C3b rather than native C3, highlighting the central regulatory role of FI in maintaining the balance between complement activation and quiescence.[11] These observations provide a strong functional rationale for why genetic loss of *CFI* leads to immunodeficiency and, in certain contexts, immune-mediated tissue injury.

### 2.2 Nature of the genetic defect: biallelic loss-of-function and partial deficiency

The primary etiologic event in classical complement factor I deficiency is a germline, biallelic loss-of-function variant in *CFI* leading to absent or severely reduced FI protein level or activity.[2][5][7][8][18] OMIM notes that complement factor I deficiency (CFID) is caused by heterozygous, homozygous or compound heterozygous mutation in *CFI* at 4q25, but clarifies that hereditary deficiency of factor I is associated with a propensity to pyogenic infection and usually follows an autosomal recessive pattern of inheritance.[2] Orphanet’s description of “complete factor I deficiency” emphasizes that laboratory analysis reveals diminished or undetectable complement factor I and variably decreased C3, factor B and factor H.[5] In many reported patients, FI is undetectable by immunochemical methods, and alternative pathway functional assays show marked impairment.[3][4][7][8][18]

Rajabi et al. systematically reviewed 49 patients with complete *CFI* deficiency reported between 1996 and 2024, defining complete deficiency as homozygous or compound heterozygous *CFI* variants with undetectable FI protein and severely impaired alternative pathway activity.[7] They identified 45 distinct *CFI* mutations in these patients, with 15 homozygous and 25 compound heterozygous genotypes, while five variants were seen in both homozygous and heterozygous forms.[7] The majority of these variants, particularly nonsense, frameshift, and large deletions, lead to truncation or absence of the protein, consistent with a loss-of-function mechanism. Similarly, a 2025 study of six patients with complete FI deficiency, characterized as an ultra‑rare inborn error of immunity, reported biallelic loss-of-function variants in *CFI* and absent FI protein with corresponding complement abnormalities.[8][10] 

Partial factor I deficiency refers to individuals, typically heterozygous for a *CFI* variant, who have FI levels below normal but not absent and who may have subtle complement abnormalities and an intermediate risk of infections or immune dysregulation.[9][7] Grumach et al. studied a Brazilian family of three generations (39 members) with strong consanguinity and identified three members with complete FI deficiency and sixteen relatives with partial FI deficiency, defined as FI levels below a 25 µg/ml cutoff.[9] Complete FI‑deficient patients had recurrent respiratory infections, skin infections, and meningitis and showed impaired total hemolytic activity (CH50), low C3, low factor H, and undetectable C3dg/C3d, while partial FI‑deficient relatives had an increased prevalence of respiratory infections and, in some, recurrent urinary tract infections or rheumatic manifestations.[9] Rajabi et al. similarly noted that partial deficiency (heterozygous carriers) can be associated with an increased risk of infections or immune disease, although the penetrance and risk magnitude are lower than in complete deficiency.[7]

Thus, the etiologic spectrum of *CFI* deficiency includes classical autosomal recessive complete deficiency due to biallelic truncating or severe missense variants, as well as a wider pool of heterozygous carriers with partial deficiency and variable clinical penetrance. The concept of “dysfunctional factor I” can also be distinguished, referring to missense variants that produce normal or near-normal FI levels but impaired functional activity, which are often associated with complement dysregulation syndromes such as aHUS or C3 glomerulopathy rather than pure infection‑predominant CFID.[10][17][18]

### 2.3 Spectrum and classification of *CFI* variants

The *CFI* variant spectrum in complete FI deficiency has been delineated most comprehensively by Rajabi et al. and earlier molecular studies of individual families.[7][17][18] In their systematic review of 49 patients, Rajabi et al. identified 45 distinct mutations, including 28 missense, six nonsense, seven frameshift, one splice-site mutation, and three large deletions.[7] Fifteen variants were present in homozygous form, twenty‑five in compound heterozygous form, and five were reported in both contexts.[7] This distribution indicates substantial allelic heterogeneity, with both single‑nucleotide and structural variants contributing to disease across diverse populations.

ClinVar provides detailed annotations for individual *CFI* variants, including pathogenic classification and associated phenotypes. A paradigmatic example is NM_000204.5(CFI):c.1176_1177dup (p.Trp393fs), also known historically as 1205insAT, which introduces a frameshift and premature stop codon (p.Trp393Tyrfs*5) in exon 11.[17] This variant is classified as pathogenic for complement factor I deficiency by multiple submitters and has been observed in individuals with CFID.[17] The ClinVar record notes that “this sequence change creates a premature translational stop signal (p.Trp393Tyrfs*5) in the CFI gene” and that “loss-of-function variants in CFI are known to be pathogenic,” citing several PMIDs.[17] It further notes that this variant was reported in the homozygous state in two Brazilian sisters with CFID (Baracho et al. 2003), illustrating a founder effect within a consanguineous family.[17]

Additional molecular characterizations have described novel frameshift, nonsense, and splice variants resulting in type I FI deficiency, in which no production or secretion of the protein is detected.[18] For example, a short communication by Nilsson et al. reported two unrelated patients with complete FI deficiency and undetectable alternative pathway activity, each harboring distinct *CFI* variants leading to complete absence of FI protein secretion and secondary complement deficiency.[18] These molecular observations align with functional studies showing absent FI on immunoblot, impaired C3b degradation, and profoundly reduced alternative pathway hemolytic activity.

Missense and splicing variants represent a substantial fraction of the *CFI* variant spectrum in complete deficiency and in associated complement dysregulation syndromes. Rajabi et al. found that missense and splicing variants were over‑represented among patients with immune dysregulatory phenotypes (such as autoimmunity or glomerulonephritis), whereas more deleterious variants (nonsense, frameshift, large deletions) were more common in patients whose primary phenotype was infectious, often with earlier onset.[7] They report that “less deleterious mutations (e.g., missense and splicing) are more prevalent in patients with immune dysregulation, while patients with more deleterious mutations tend to present with infections at earlier ages,” with a statistically significant association (p = 0.021).[7] This suggests that some missense variants may allow residual FI function sufficient to partially support host defense but predispose to chronic complement dysregulation and immune-mediated pathology.

ClinVar annotations also reveal that certain *CFI* variants are associated with multiple phenotypes, including complement factor I deficiency, age-related macular degeneration 13, and atypical hemolytic uremic syndrome with I factor anomaly.[17] The p.Trp393fs variant, for example, has submissions listing it as pathogenic for CFID, aHUS with I factor anomaly, and AMD13, reflecting phenotypic pleiotropy and possibly variable expressivity in different genetic and environmental contexts.[17] Overall, the *CFI* variant landscape is highly heterogeneous, and precise clinical interpretation requires integration of variant type, zygosity, complement function, and clinical presentation.

### 2.4 Relationship to other *CFI*-associated diseases

Complement factor I deficiency, as defined here, represents one phenotype at the severe end of a spectrum of *CFI*-associated diseases. NCBI Gene lists *CFI* as being linked not only to “Factor I deficiency” but also to “Age related macular degeneration 13,” “Atypical hemolytic-uremic syndrome with I factor anomaly,” and “Complement 3 glomerulopathy,” among others.[1] MedGen likewise notes that a subset of patients with CFID develop a renal disease termed C3 glomerulopathy (C3G2), characterized by glomerular deposition of C3 and progressive renal dysfunction, and more generally that C3G is a complex complement-mediated renal disease caused by uncontrolled alternative pathway activation that is only occasionally inherited in a simple Mendelian fashion.[10]

In age-related macular degeneration (AMD), rare *CFI* variants that reduce FI function but do not cause complete deficiency have been implicated as risk alleles that increase susceptibility to late-onset retinal disease, interacting with other complement and environmental risk factors.[1][17] In atypical hemolytic uremic syndrome (aHUS), heterozygous *CFI* variants are among several complement gene defects (including *CFH*, *CD46*, *C3*, *CFB*) that predispose to complement-mediated thrombotic microangiopathy, often triggered by infections, pregnancy, or other environmental stressors.[1][10] In C3 glomerulopathy, *CFI* variants can contribute to impaired regulation of C3 activation in the fluid phase, leading to glomerular C3 deposition; however, pathogenic mechanisms often involve a combination of genetic and acquired factors such as C3 nephritic factors or autoantibodies to complement regulators.[10][11]

These *CFI*-associated phenotypes share a common mechanistic theme of complement dysregulation but differ in their primary clinical manifestations and genetic architectures. Complete FI deficiency due to biallelic loss-of-function variants is classically an inborn error of immunity with early-onset severe infections and occasionally immune-mediated complications, whereas heterozygous or hypomorphic variants act as susceptibility alleles for AMD, aHUS, or C3G, often with incomplete penetrance and complex gene–environment interactions.[7][10][17] For purposes of this report, the focus is on the Mendelian disease entity MONDO:0012594 (complement factor I deficiency), but it is important to recognize that some patients may fall along a continuum where FI dysfunction manifests both as immunodeficiency and as complement-mediated organ-specific disease.

### 2.5 Non-genetic and environmental contributors

While the primary etiology of complement factor I deficiency is genetic, environmental and physiological factors modulate disease expression, particularly with respect to infection triggers and immune dysregulation. The risk of invasive infections in FI-deficient individuals is greatly influenced by exposure to encapsulated bacteria, which is shaped by geographic, socioeconomic, and behavioral factors such as crowding, vaccination status, and access to antibiotics.[5][12][13][14] For instance, Orphanet and GARD both emphasize that patients are especially susceptible to *N. meningitidis*, *H. influenzae*, and *S. pneumoniae*, organisms whose transmission and disease incidence are tied to community epidemiology and public health measures.[5][12] 

A striking example of physiological modulation is provided by the case of a 23‑year‑old woman with complete FI deficiency who experienced recurrent meningitis episodes coinciding with the perimenstrual period.[4] González-Rubio et al. describe that she had monthly episodes of meningitis for approximately 18 months, mostly in the perimenstrual period, and conclude that “for the first time to our knowledge, these data present an unusual relationship between meningitis episodes and menstruation in factor I immunodeficiency.”[4] While the precise mechanism is unclear, potential contributors include cyclical hormonal effects on mucosal immunity, changes in cervical mucus facilitating ascending infection, or menstrual-associated bacteremia in the setting of impaired complement defense. This case illustrates how endogenous physiological rhythms can interact with a fixed genetic complement defect to produce distinctive clinical patterns.

Triggers for immune-mediated complications may also involve environmental or infectious factors. C3 glomerulopathy has been associated with preceding infections or immune challenges, and complement dysregulation in the context of FI deficiency may amplify glomerular injury.[10][11] Similarly, vasculitis or SLE-like illness in FI-deficient patients may be modulated by infections, ultraviolet exposure, or other environmental triggers known to influence autoimmunity, though direct data in CFID cohorts are limited.[7][10][12] Broadly, these observations emphasize that while *CFI* mutations are the necessary cause of FI deficiency, environmental exposures, hormonal states, and co-existing conditions shape the timing, severity, and specific manifestations of disease.

At present, there is no evidence for classic environmental toxins or occupational exposures as primary risk factors for CFID, nor are there known protective environmental factors beyond general measures that reduce infection risk, such as vaccination, hygienic practices, and prompt treatment of bacterial infections.[5][12][13][14] Gene–environment interactions are more clearly defined in related *CFI*-associated disorders such as AMD, where smoking and complement genetic variants synergize to determine risk, but these have not been systematically studied in classical FI deficiency.[1][7][10] The rarity of the condition and heterogeneity of reported cases pose challenges to robust epidemiologic analysis of environmental modifiers.

## 3. Clinical Phenotypes and Natural History

### 3.1 Core infectious phenotype

The hallmark clinical phenotype of complement factor I deficiency is increased susceptibility to recurrent, often severe, infections with encapsulated bacteria, especially *Neisseria meningitidis*, *Haemophilus influenzae*, and *Streptococcus pneumoniae*.[3][4][5][9][10][12] Orphanet’s disease definition emphasizes recurrent severe infections, typically manifesting as otitis, sinusitis, bronchitis, pneumonia, and meningitis, predominantly caused by these encapsulated organisms.[5] GARD similarly notes that affected individuals are prone to recurrent infections of the upper respiratory tract, ears, skin, and urinary tract, and may develop pneumonia, meningitis, and sepsis, which can be life-threatening.[12] MedGen explicitly lists increased susceptibility to meningitis, recurrent meningitis, recurrent middle ear infection, recurrent skin infections, recurrent urinary tract infections, and recurrent infections with *N. meningitidis*, *S. pneumoniae* and *H. influenzae* among the characteristic clinical features.[10][16]

Case reports illustrate the clinical spectrum and severity of infectious manifestations. In the Brazilian family reported by Leitão et al., three of seven children had complete FI deficiency and presented with chronic otitis, meningitis, and respiratory infections; one child died following sepsis.[3] The authors concluded that “factor I deficiency is clinically associated with recurrent bacterial infections already in early infancy, mainly affecting the upper and lower respiratory tract, or presenting as meningitis or septicemia,” and they noted that even heterozygous family members with partial FI deficiency sometimes suffered recurrent infections.[3] Grumach et al., in their study of three generations in the same Brazilian kindred, found that all three complete FI‑deficient patients had recurrent respiratory infections, skin infections, and meningitis, while partial FI‑deficient relatives had elevated rates of respiratory infections and some had recurrent urinary tract infections.[9] 

Central nervous system infections, particularly meningitis, are a prominent and sometimes defining feature of FI deficiency. González-Rubio et al. described a Spanish woman with total FI deficiency who had monthly episodes of meningitis, often in the perimenstrual period, over an 18‑month span, underscoring a high risk of recurrent meningeal infection.[4] MedGen includes “increased susceptibility to meningitis as manifested by a medical history of recurrent episodes of meningitis” as a characteristic finding in CFID.[10] Similarly, the 2025 C3c ELISA study of six patients with complete FI deficiency reported that three patients presented with invasive encapsulated bacterial infections, and those infections often included meningitis or sepsis.[8][10] 

In addition to meningitis and pneumonia, more unusual presentations have been described. A 2020 report by Beuker et al. (available via Clinical and Experimental Immunology) detailed an apparently immunocompetent woman who presented with primary pneumococcal peritonitis and was subsequently found to have familial FI deficiency.[14] The authors emphasized that “primary pneumococcal peritonitis can be the first presentation of a familial complement factor I deficiency” and argued that such a manifestation should prompt evaluation for primary immunodeficiencies, particularly complement defects.[14] In this case, detailed complement investigations revealed immunochemical and functional deficiency of FI and reductions in factor B and factor H, consistent with complete FI deficiency.[14] This report underscores that invasive infections at unusual sites, especially due to encapsulated organisms, can be sentinel events leading to diagnosis of CFID.

The infectious phenotype’s age of onset is typically in early childhood, though later onset has been reported, especially in partial deficiency or milder genotypes. Leitão et al. observed that FI deficiency is “clinically associated with recurrent bacterial infections already in early infancy,” and Rajabi et al. reported that in their review, many patients had their first serious infection in infancy or childhood, although some presented in adolescence or adulthood.[3][7] In the 2025 Neurol Neuroimmunol Neuroinflamm cohort of six patients with complete FI deficiency, age at symptom onset ranged from 3 months to 15 years.[8][10] These data indicate that while the condition is congenital, clinical manifestations can appear at various ages, influenced by environmental exposures, vaccination status, and underlying genotype.

In terms of impact on quality of life, recurrent severe infections, repeated hospitalizations, and the threat of life‑threatening meningitis or sepsis impose substantial physical and psychological burdens on patients and families. Although formal quality‑of‑life studies specific to CFID are lacking, extrapolation from other primary immunodeficiencies suggests that frequent infections impair school and work attendance, social participation, and psychosocial well‑being, and lead to anxiety about future infections and medical procedures. Antibiotic prophylaxis and vaccination can mitigate these burdens but do not eliminate risk,[9][13][14] and thus early diagnosis and comprehensive management are crucial.

From a phenotypic ontology perspective, core infectious features can be associated with HPO terms such as HP:0002719 (Recurrent upper respiratory tract infections), HP:0002028 (Recurrent pneumonia), HP:0002710 (Recurrent meningitis), HP:0002718 (Recurrent sinusitis), HP:0000403 (Recurrent otitis media), HP:0002719 (Recurrent skin infections), and HP:0000010 (Recurrent urinary tract infections), although their exact HPO identifiers are not explicitly given in the sources. The only HPO term explicitly referenced in the provided materials is HP:0005356 (Decreased circulating complement factor I concentration), which captures the defining laboratory abnormality.[6]

### 3.2 Immune dysregulation: renal disease, autoimmunity, and neuroinflammation

Beyond infections, complement factor I deficiency is associated with a spectrum of immune dysregulation phenotypes, including glomerulonephritis (often in the form of C3 glomerulopathy), vasculitis, and systemic lupus erythematosus (SLE)–like disease, as well as sterile neuroinflammation.[7][8][10][12][14] MedGen notes that a subset of CFID patients develop a renal disease termed C3 glomerulopathy (C3G2), characterized by glomerular deposition of C3 seen on kidney biopsy, presenting clinically with hematuria, proteinuria, nephritic or nephrotic syndrome, and progressive renal dysfunction, with about half of affected individuals progressing to end‑stage renal disease within ten years.[10] GARD similarly indicates that some people with factor I deficiency have glomerulonephritis with isolated C3 deposits and that the condition can be associated with autoimmune disorders such as rheumatoid arthritis or SLE.[12]

Rajabi et al.’s systematic review explicitly examined immune dysregulatory phenotypes in 49 patients with complete FI deficiency.[7] They observed a substantial subset of patients with manifestations such as glomerulonephritis, vasculitis, SLE‑like illness, and other autoimmune features, and they investigated genotype–phenotype correlations. Their analysis found that less deleterious mutations (missense and splicing variants) were significantly more prevalent among patients with immune dysregulation compared with those whose primary phenotype was infectious, suggesting that partial residual FI function may predispose to chronic complement-mediated inflammation rather than purely to infection susceptibility.[7] This is consistent with the broader understanding that complement deficiencies can predispose both to inadequate microbial clearance and to immune complex–mediated or complement-mediated tissue injury.

C3 glomerulopathy, as noted in the MedGen record, is a complex ultra‑rare complement-mediated renal disease caused by uncontrolled activation of the alternative pathway in the fluid phase, with glomerular C3 deposition on biopsy and a tendency toward progressive renal failure.[10] FI deficiency is one of several genetic contexts that can lead to C3G, although many C3G cases are not due to simple Mendelian inheritance but involve combinations of genetic and acquired factors.[10][11] In FI-deficient patients, chronic alternative pathway activation in the circulation may result in persistent C3 activation products that deposit in the glomerular basement membrane and mesangium, causing inflammation and remodeling.[10][11] Clinical features in such patients include hematuria, proteinuria, hypertension, and decline in glomerular filtration rate, sometimes culminating in end‑stage renal disease.[10] MedGen’s list of clinical features for CFID includes “renal insufficiency,” “glomerulonephritis,” and “pyelonephritis,” reflecting both primary complement-mediated injury and secondary infectious complications.[10][16]

Sterile neuroinflammation is an emerging phenotype in complete FI deficiency. The 2025 study evaluating a commercial C3c ELISA in six patients with complete FI deficiency reported that three patients presented with invasive encapsulated bacterial infection and four with “DEFICIT syndrome,” which the authors define as “deficiency of Factor I with cerebral inflammation,” representing recurrent sterile neuroinflammatory episodes.[8] One patient had both infections and DEFICIT.[8] The authors concluded that complete FI deficiency is “an ultra-rare inborn error of immunity characterized by invasive encapsulated bacterial infections and/or sterile neuroinflammation (DEFICIT syndrome).”[8] This observation significantly expands the recognized phenotype of FI deficiency beyond infections and renal disease and underscores the central nervous system as a target of complement dysregulation. Mechanistically, uncontrolled complement activation in the CNS may drive microglial activation, blood–brain barrier disruption, and neuronal injury, but further research is needed to clarify pathways.

Vasculitis and systemic autoimmune disease have been reported in association with FI deficiency. Orphanet notes an increased incidence of glomerulonephritis and systemic lupus erythematosus–like illness in FI‑deficient individuals.[4][5] GARD likewise lists vasculitis and renal failure among the less‑well-characterized but recognized manifestations.[12] MedGen’s clinical feature list for CFID includes “inflammation of blood vessel (vasculitis),” reflecting case reports in which FI deficiency co‑occurred with cutaneous or systemic vasculitis.[10][16] Although detailed immunologic characterization is sparse, these associations mirror those seen in other complement component deficiencies (such as C1q, C2, C4), where impaired clearance of immune complexes and apoptotic debris, coupled with complement-mediated inflammatory damage, predisposes to SLE and vasculitis.

The impact of these immune dysregulatory phenotypes on quality of life and long-term outcomes is considerable. Chronic kidney disease or end‑stage renal disease require life‑long nephrology care, dialysis, or transplantation, with attendant morbidity; autoimmune disease adds burdens of fatigue, pain, organ involvement, and immunosuppressive therapy.[10][12] Sterile neuroinflammation can lead to cognitive impairment, seizures, or focal neurologic deficits, significantly affecting functional status and independence.[8] Because CFID is so rare, formal health‑related quality of life studies do not yet exist, but extrapolation from C3G, SLE, and neuroinflammatory disorders suggests substantial, multifaceted impacts.

### 3.3 Laboratory phenotype and complement profile

A characteristic and diagnostically informative aspect of complement factor I deficiency is its laboratory phenotype, defined by quantitative and functional complement assays. Orphanet notes that in immunodeficiency with factor I anomaly, laboratory serum analysis reveals diminished or undetectable FI and variably decreased C3, factor B, and factor H.[5] GARD lists “decreased circulating complement C3 concentration,” “decreased circulating complement factor B concentration,” and “decreased circulating complement factor I concentration” among the common features, and acknowledges “decreased circulating complement factor H concentration” as a recognized but less‑well‑quantified finding.[12] MedGen similarly lists decreased circulating C3, factor B, factor H, and factor I concentrations as canonical laboratory abnormalities in CFID.[10][16]

In the Brazilian family described by Grumach et al., complete FI‑deficient patients had impaired total hemolytic complement activity (CH50), low C3, low factor H, and undetectable C3dg/C3d, consistent with uncontrolled alternative pathway activation and consumption.[9] Partial FI‑deficient relatives had intermediate FI levels and varying degrees of complement abnormalities, but many had near‑normal CH50 and only subtle changes.[9] Leitão et al. similarly reported that complete FI deficiency causes permanent uncontrolled activation of the alternative pathway, resulting in increased C3 turnover and consumption of factor B, factor H, and properdin.[3] In their Brazilian family, complete FI‑deficient children had severely reduced C3 and factor B levels, while heterozygous relatives had intermediate values.[3] 

The complement profile has been modeled in *Cfi*‑deficient mice as well. Pickering et al. showed that *Cfi*‑/‑ mice had significantly lower plasma C3 levels than wild‑type or heterozygous mice, as well as marked reductions in factor B and factor H, with a complement profile that “recapitulated that seen in homozygous factor I–deficient humans with reduced plasma C3, factor B, and factor H levels.”[11] Analysis of plasma C3 activation fragments demonstrated that in the absence of FI, C3 circulates largely as C3b rather than intact C3, confirming that FI is required to generate cleavage fragments such as C3c and C3dg.[11] Correspondingly, in human FI‑deficient serum, C3c and C3dg fragments are often undetectable, and assays targeting these fragments can serve as diagnostic tools.

The 2025 Neurol Neuroimmunol Neuroinflamm study assessed a commercial C3c ELISA as a diagnostic tool for complete FI deficiency.[8][10] The authors noted that complete FI deficiency results in an ultra‑rare inborn error of immunity characterized by invasive encapsulated bacterial infections and/or DEFICIT syndrome, and showed that a commercial C3c ELISA could detect absence of C3c fragments in FI‑deficient patients, thereby providing a simple screening tool for this condition.[8] In their cohort of six patients, all had undetectable FI, markedly low C3 levels, low factor B and factor H, and abnormal C3c ELISA profiles.[8][10] This work suggests that complement profiling, including both standard complement levels and specific C3c fragment assays, can facilitate early recognition and diagnosis.

In summary, the laboratory phenotype of CFID is defined by decreased or absent FI, decreased C3, decreased factor B, decreased factor H, impaired alternative pathway activity (low AP50), and often reduced total hemolytic activity (low CH50), with characteristic absence or reduction of C3 activation fragments such as C3c and C3dg.[3][5][8][9][10][11] The HPO term HP:0005356 (Decreased circulating complement factor I concentration) directly captures one key feature.[6] This complement profile distinguishes CFID from terminal complement component deficiencies (e.g., C5–C9), which typically show absent terminal pathway function but normal upstream complement levels, and from factor H deficiency, which has its own characteristic pattern.[10][11][16]

### 3.4 Age of onset, severity spectrum, and partial deficiency

Complement factor I deficiency is a congenital condition present from birth due to germline *CFI* variants, but the age at which clinical manifestations appear varies widely, from infancy to adulthood.[2][3][4][7][8][9][12] OMIM states that hereditary deficiency of factor I is associated with propensity to pyogenic infection and usually follows an autosomal recessive pattern, with clinical manifestations typically beginning in early childhood.[2][4] The classic description by Vyse et al. (cited by multiple reviews) emphasized severe pyogenic infections in childhood.[4] Leitão et al. reported that FI deficiency is clinically associated with recurrent bacterial infections “already in early infancy,” and in their Brazilian family, complete FI‑deficient children presented in infancy or early childhood with otitis, meningitis, and respiratory infections.[3] 

Rajabi et al., in their systematic review of 49 patients with complete FI deficiency, documented a wide range of ages at symptom onset, with many patients first presenting in infancy or early childhood but some in adolescence or adulthood.[7] They noted that patients with more deleterious variants (nonsense, frameshift, large deletions) tended to have earlier onset of infectious disease, whereas those with missense or splicing variants and predominant immune dysregulation sometimes presented later with renal or autoimmune manifestations.[7] In the 2025 C3c ELISA study, age at symptom onset ranged from 3 months to 15 years among six patients with complete FI deficiency, illustrating inter-individual variability even in a small cohort.[8][10] Adult onset is exemplified by the 23‑year‑old Spanish woman with recurrent meningitis associated with menstruation[4] and by the adult woman with primary pneumococcal peritonitis who was diagnosed with familial FI deficiency.[14]

Disease severity also varies widely. Some patients experience multiple life‑threatening infections, recurrent meningitis, or rapid progression to renal failure, while others have relatively milder courses with sporadic infections or subclinical complement abnormalities. In Grumach et al.’s family, one of three complete FI‑deficient patients died after sepsis, reflecting severe disease, while the others survived but had recurrent infections.[9] Heterozygous relatives with partial FI deficiency had increased rates of respiratory infections and, in two cases, required nephrectomy due to recurrent urinary tract infections, underscoring that even partial deficiency can confer clinically meaningful risk.[9] 

The notion of partial FI deficiency raises important issues regarding penetrance and expressivity. While complete deficiency (biallelic severe variants) appears to have high penetrance for infectious complications, though with variable severity, partial deficiency (heterozygous) exhibits incomplete penetrance and greater heterogeneity.[3][7][9] Leitão et al. reported that three obviously heterozygously deficient family members suffered recurrent bacterial infections of varying frequency and severity, while others remained relatively healthy.[3] Rajabi et al. observed that many heterozygous carriers identified in families had no major infectious history but that some developed autoimmune or renal disease, suggesting that partial FI deficiency may act as a risk factor in a multi-hit model.[7] GARD notes that disease severity can range from mild to severe and that symptom frequency and severity vary among affected individuals.[12]

With respect to quality of life and long-term functional impact, severity and age at onset are key determinants. Early-onset, severe disease with repeated hospitalizations and chronic renal or neurologic sequelae is likely to have profound effect on physical, emotional, and social well‑being, whereas milder phenotypes might allow relatively normal life with appropriate prophylaxis.[7][8][9][12][14] Systematic, prospective natural history studies are lacking, and one of the needs highlighted by Rajabi et al. is for larger cohorts and registries to better define the full range of phenotypic expression and its evolution over time.[7]

### 3.5 Summary of HPO and related ontology terms

Within the constraints of the available sources, only a subset of relevant ontology identifiers can be specified explicitly. The disease entity itself corresponds to MONDO:0012594 (complement factor I deficiency), as noted in MedGen.[16] The key laboratory abnormality of decreased circulating FI is represented by HP:0005356 (Decreased circulating complement factor I concentration).[6] MedGen and GARD reference multiple HPO-defined clinical features such as decreased circulating C3 concentration, decreased circulating factor B concentration, decreased factor H concentration, recurrent meningitis, recurrent middle ear infection, recurrent skin infection, recurrent urinary tract infection, glomerulonephritis, vasculitis, renal insufficiency, pyelonephritis, and recurrent infections with *N. meningitidis*, *H. influenzae*, and *S. pneumoniae*, although specific HPO identifiers for these terms are not listed in the provided excerpts.[10][12][16] 

From a broader ontological perspective, CFID can be placed within MONDO as a Mendelian disease affecting the immune system (abnormality of the immune system) and the kidney (glomerulonephritis, renal insufficiency), with cross‑links to HP (for phenotypic abnormalities), SNOMED CT (for clinical concepts), and Orphanet (for rare disease classification).[5][10][12][16] As additional data become available, more precise mapping of phenotypes to HPO terms and of treatments to NCIT terms will further enrich structured representations of this disease in knowledge bases.

## 4. Mechanisms and Pathophysiology

### 4.1 Causal chain from mutation to clinical phenotype

The mechanistic pathway from *CFI* mutation to clinical manifestations of complement factor I deficiency can be conceptually summarized as an ordered causal chain, noting that some steps are directly demonstrated and others are inferred from experimental models and related complement biology.

First, germline loss-of-function variants in *CFI* (typically biallelic truncating or severe missense variants) lead to markedly reduced or absent plasma FI protein or functional activity, as demonstrated in affected families and in *Cfi*‑knockout mice.[3][7][8][11][18] Second, the absence or severe reduction of FI impairs the proteolytic inactivation of C3b and C4b in the presence of cofactors, resulting in failure to terminate complement activation and uncontrolled amplification of the alternative pathway C3 convertase.[3][5][11][18] Third, this uncontrolled alternative pathway activation leads to continuous turnover and consumption of complement components, notably C3, factor B, and factor H, causing low plasma levels of these proteins and accumulation of activated fragments such as C3b, while reducing levels of cleavage products such as C3c and C3dg.[3][8][9][11] Fourth, the depletion of C3 and other components compromises opsonization and lytic killing of pathogens, particularly encapsulated bacteria that rely heavily on complement-mediated opsonophagocytosis for clearance, leading to increased susceptibility to recurrent and severe infections such as meningitis, pneumonia, and sepsis.[3][4][5][12][13] Fifth, in parallel, persistent complement dysregulation and abnormal patterns of C3 activation may drive immune complex formation, deposition of C3 fragments in tissues (such as glomerular basement membranes or the central nervous system), and chronic inflammation, resulting in C3 glomerulopathy, vasculitis, SLE-like disease, or sterile neuroinflammation.[7][8][10][11] Sixth, these processes, in turn, lead to tissue damage and clinical sequelae such as chronic kidney disease, neurologic deficits, or systemic autoimmune manifestations, which contribute to long-term morbidity and mortality.[7][8][10][12]

This causal chain integrates molecular, cellular, and tissue-level events and is supported by a combination of human clinical data, in vitro functional studies, and in vivo animal models. The following subsections elaborate on each component.

### 4.2 Complement pathways and the role of factor I in homeostasis

The complement system comprises three activation pathways—the classical, lectin, and alternative pathways—that converge on the generation of C3 convertases, leading to cleavage of C3 into C3a and C3b, further activation of C5, and formation of the terminal membrane attack complex (MAC).[3][5][11][18] The alternative pathway (AP) is unique in that it is continuously activated at low levels via spontaneous hydrolysis of C3 (“tick-over”), and it serves as an amplification loop for all pathways. Tight regulation is therefore essential to prevent unwarranted complement activation and host tissue damage. Factor I, in concert with cofactors, is a key negative regulator that cleaves and inactivates C3b and C4b, thereby dismantling C3/C5 convertases and limiting further complement progression.[3][5][11][18]

FI’s activity depends on the presence of cofactors that provide specificity and affinity for substrates. In the fluid phase, factor H acts as the principal cofactor for FI-mediated C3b cleavage, while on cell surfaces, CR1 and CD46 serve similar roles.[11][18] For C4b, C4b‑binding protein and CR1 provide cofactor activity. In the normal state, this network of regulators ensures that complement activation is focused on pathogens or immune complexes and not on host tissues. FI’s proteolytic cleavage of C3b yields iC3b, which cannot form C3 convertases but can mediate opsonophagocytosis via complement receptors such as CR3; further cleavage yields C3c and C3dg fragments.[11] Thus, FI both terminates complement amplification and generates opsonic fragments critical for immune recognition.

The centrality of FI in complement regulation is illustrated by the *Cfi*‑knockout mouse model. Pickering et al. deleted exon 4 of the mouse *Cfi* gene, creating *Cfi*‑/‑ mice that lacked detectable FI protein in plasma and had persistently low C3, factor B, and factor H levels, indicating uncontrolled alternative pathway activation and consumption.[11] Plasma from *Cfi*‑/‑ mice had C3 predominantly in the form of C3b, and C3c fragments were essentially absent, confirming that FI is required for generating these cleavage products.[11] Remarkably, while *Cfh*‑/‑ mice (factor H deficient) developed spontaneous membranoproliferative glomerulonephritis type 2 (MPGN2) with glomerular C3 deposition, *Cfi*‑/‑ mice did not develop MPGN2 but instead had milder mesangial changes, suggesting that FI-mediated cleavage of C3b in the context of other cofactors is a key requirement for certain patterns of renal C3 deposition.[11] Reconstitution of FI in *Cfh*‑/‑ *Cfi*‑/‑ double‑knockout mice precipitated glomerular C3 deposition, implicating FI-mediated processing of C3b as a step in the pathogenesis of complement-mediated glomerulopathies.[11] These animal data complement human observations by showing that FI deficiency leads to systemic complement dysregulation and specific patterns of tissue involvement.

In human FI deficiency, Leitão et al. demonstrated that complete FI deficiency causes permanent uncontrolled activation of the alternative pathway with increased C3 turnover and consumption of factor B, factor H, and properdin, mirroring the mouse findings.[3] Grumach et al. documented that complete FI‑deficient patients have impaired CH50, low C3, low factor H, and absent C3dg/C3d, confirming that FI deficiency prevents generation of these cleavage fragments.[9] The 2025 C3c ELISA study exploited this biochemical signature by using a commercial C3c ELISA to detect the absence of C3c fragments as a surrogate for FI deficiency.[8] These convergent lines of evidence establish FI as a non‑redundant component of complement regulation whose loss triggers a distinctive pathophysiologic cascade.

### 4.3 From complement dysregulation to infection susceptibility

The link between FI deficiency and susceptibility to infections, particularly by encapsulated bacteria, is mediated by the dual effects of complement dysregulation: depletion of key complement components needed for opsonization and impaired generation of opsonic fragments such as iC3b.[3][5][12][13] Encapsulated bacteria such as *N. meningitidis*, *H. influenzae*, and *S. pneumoniae* are normally cleared through complement-mediated opsonophagocytosis and, to some extent, MAC-mediated lysis. Complement C3b and iC3b deposition on bacterial surfaces allows recognition and ingestion by phagocytes via complement receptors. When FI is absent, persistent alternative pathway activation consumes C3, leading to low steady-state C3 levels and reducing the availability of C3b and iC3b for opsonization.[3][8][9][11] Additionally, the defect in FI-mediated C3b cleavage impairs the generation of iC3b and subsequent fragments, which are critical for high‑affinity binding to phagocyte complement receptors.[11][18]

This combination of low C3 levels and defective generation of iC3b and C3dg compromises opsonization and clearance of encapsulated organisms, resulting in recurrent and severe infections. Leitão et al. observed that FI deficiency is “clinically associated with recurrent bacterial infections already in early infancy, mainly affecting the upper and lower respiratory tract, or presenting as meningitis or septicemia,” and they noted low C3 and factor B levels in affected children.[3] Orphanet and GARD emphasize that FI-deficient individuals have increased susceptibility to recurrent otitis, sinusitis, bronchitis, pneumonia, and meningitis caused by *N. meningitidis*, *H. influenzae*, and *S. pneumoniae*.[5][12] MedGen lists “recurrent Neisseria meningitidis infection,” “recurrent Haemophilus influenzae infection,” “recurrent Streptococcus pneumoniae infections,” and “recurrent meningitis” as characteristic findings.[10][16]

The importance of complement in defense against meningococci is well recognized from other complement defects, such as terminal pathway (C5–C9) deficiencies, which confer 250–10,000‑fold increased risk of meningococcal disease.[13] In FI deficiency, the risk is similarly elevated, although exact fold‑increases have not been quantified due to the rarity of the disease. The central role of complement in meningococcal defense underlies recommendations that all individuals with complement deficiencies, including FI deficiency, receive vaccination against meningococcal serogroups A, C, Y, W, and B.[13][14] A 2021 study by van den Broek et al. showed that multi‑component meningococcal serogroup B (MenB)‑4C vaccination induces effective opsonophagocytic killing in children with complement deficiencies, including one child with FI deficiency, demonstrating that antibody-mediated protection can be achieved even in the context of upstream complement defects.[13]

The interplay between complement dysregulation and site-specific factors can produce distinctive infection patterns. For example, the association of recurrent meningitis with the perimenstrual period in a FI‑deficient woman suggests that local mucosal or vascular changes during menstruation, combined with impaired complement-mediated bacterial clearance, may facilitate ascending or hematogenous spread of bacteria to the meninges.[4] Similarly, primary pneumococcal peritonitis in an otherwise healthy adult woman with FI deficiency suggests that peritoneal surfaces can become vulnerable sites of infection when complement defenses are compromised, even in the absence of overt anatomical breaches.[14] These cases highlight how a systemic complement defect can intersect with anatomically and physiologically specific contexts to yield uncommon but severe infections.

### 4.4 Complement dysregulation and immune-mediated tissue injury

While infection susceptibility is the most conspicuous manifestation of FI deficiency, chronic complement dysregulation can also drive immune-mediated tissue injury in the kidney, vasculature, and central nervous system. In C3 glomerulopathy associated with FI deficiency, persistent alternative pathway activation in the fluid phase leads to continuous generation and deposition of C3 activation products in the glomerular basement membrane and mesangium.[10][11] Histologically, this manifests as C3-dominant glomerular staining on immunofluorescence, often with membranoproliferative or mesangioproliferative patterns on light microscopy.[10] Functional studies in animal models suggest that FI-mediated cleavage of C3b, in the presence of cofactors other than factor H, is an “absolute requirement for the development of GBM C3 deposition” during uncontrolled alternative pathway activation.[11] Pickering et al. showed that *Cfh*‑/‑ mice develop MPGN2 with glomerular C3 deposition, but *Cfi*‑/‑ mice do not, and that reconstitution of FI in *Cfh*‑/‑ *Cfi*‑/‑ double‑knockout mice precipitates glomerular C3 deposition, suggesting that FI-generated C3 fragments contribute to glomerular deposition under some conditions.[11] Translating these findings to humans, one can infer that the balance between complement regulators, FI activity, and sites of complement activation determines whether C3G develops in FI‑deficient patients.

Autoimmune phenomena, such as SLE-like disease and vasculitis, may arise from impaired clearance of immune complexes and apoptotic cells, chronic activation of innate immune sensors by complement fragments, and dysregulated adaptive immune responses. Orphanet and GARD both note an increased incidence of SLE-like illness and vasculitis in FI-deficient individuals.[4][5][12] In complement deficiencies more broadly (especially early classical pathway components), failure to clear immune complexes and apoptotic debris is thought to promote autoantibody formation and immune complex–mediated tissue injury. In FI deficiency, chronic complement activation and altered patterns of C3/C4 fragment deposition could similarly influence immune complex handling and inflammatory cascades, although direct mechanistic studies are lacking.

Sterile neuroinflammation in FI deficiency, as described in the DEFICIT syndrome, likely reflects complement-mediated activation of microglia, disruption of the blood–brain barrier, and neuronal injury in the absence of overt infection.[8] Complement components and receptors are expressed in the central nervous system, and complement has been implicated in synaptic pruning, microglial activation, and neurodegenerative processes. In complete FI deficiency, persistent complement dysregulation may lead to exaggerated or misdirected complement activity in the CNS, causing inflammatory episodes characterized clinically by headaches, seizures, focal deficits, or encephalopathy, and radiologically by white matter lesions or meningeal enhancement, even when CSF cultures are negative.[8] The 2025 C3c ELISA study reported that four of six FI‑deficient patients had DEFICIT syndrome manifestations, underscoring that sterile neuroinflammation is not a rare complication but a core phenotype in some genotypes.[8][10]

The shared theme across these immune-mediated manifestations is that complement dysregulation, in addition to undermining host defense, can damage host tissues through deposition of complement fragments, recruitment and activation of leukocytes, production of anaphylatoxins (C3a, C5a), and formation of MAC on host membranes. The balance between protective and pathogenic roles of complement is tipped towards pathology in FI deficiency, particularly in organs with high complement exposure or preexisting vulnerability.

### 4.5 Genotype–phenotype correlations and variant-specific mechanisms

As noted earlier, Rajabi et al. identified genotype–phenotype correlations in complete FI deficiency, particularly between variant type and predominant clinical presentation.[7] Patients with nonsense, frameshift, or large deletion variants (predicted to cause complete loss of protein) tended to present earlier in life with severe infectious phenotypes, whereas those carrying missense or splicing variants (potentially allowing residual function or altered specificity) more often had immune dysregulatory phenotypes such as glomerulonephritis, vasculitis, or SLE‑like disease.[7] The authors divided patients into two groups based on mutation type—group 1 with missense and splicing mutations and group 2 with nonsense, frameshift, and large deletions—and found that immune-dysregulatory phenotypes were significantly more prevalent in the first group (p = 0.021).[7] This suggests that variant type and residual FI function shape the clinical phenotype.

The mechanistic underpinnings of these correlations likely involve quantitative and qualitative differences in FI activity. Truncating variants that eliminate protein production create a “null” state where FI is absent and alternative pathway activation is maximal, leading primarily to infectious susceptibility. Missense variants may impair specific domain functions (e.g., substrate binding, cofactor interaction) or alter catalytic efficiency, producing partial deficiency or dysfunctional FI that can perturb complement regulation in subtler ways, predisposing to chronic tissue-specific complement activation and immune-mediated disease.[18] For example, missense variants in the heavy chain domains involved in factor H or C3b binding may selectively affect fluid phase regulation and glomerular C3 handling, whereas variants in the catalytic domain may globally reduce C3b/C4b cleavage.

ClinVar and molecular studies of *CFI* variants in aHUS and AMD illustrate how particular missense variants can alter FI function without causing complete deficiency. Some variants reduce FI secretion, others impair cofactor interactions, and still others modify proteolytic specificity; these effects can lead to either insufficient complement regulation (predisposing to tissue injury) or altered response to complement-targeting therapies.[17][18] Although detailed functional characterization is not available for most CFID-associated missense variants, the pattern observed by Rajabi et al. supports a model in which such variants allow enough FI activity to prevent catastrophic infections but create a milieu of chronic complement imbalance conducive to immune dysregulation.

### 4.6 Knowledge gaps and future mechanistic directions

Despite substantial advances, many mechanistic aspects of complement factor I deficiency remain incompletely understood. One major gap is the lack of systematic functional characterization for the majority of *CFI* variants identified in patients. Most are classified as loss-of-function based on predicted truncation or conserved residues, but experimental validation of their effects on FI expression, secretion, catalytic activity, cofactor interactions, and complement regulation is limited.[7][17][18] High‑throughput assays of FI function, or cell-based models expressing variant FI, could elucidate how specific mutations differentially affect complement dynamics and thereby shape clinical phenotypes.

Another gap involves tissue-specific mechanisms of complement-mediated injury in FI deficiency. While C3G, SLE-like disease, and DEFICIT syndrome are clinically recognized, the precise pathways from systemic complement dysregulation to local pathology in the glomerulus, vasculature, or CNS are not fully delineated. Single‑cell transcriptomic and proteomic analyses of affected tissues, coupled with complement profiling, could reveal which cell types (e.g., glomerular endothelial cells, podocytes, microglia, vascular endothelium) are most affected and which complement receptors and downstream signaling pathways are engaged. Such studies might be framed in terms of Gene Ontology biological processes (e.g., complement activation, regulation of immune response) and Cell Ontology cell types (e.g., microglial cells, glomerular endothelial cells), but explicit GO and CL identifiers were not available in the provided sources.

Epigenetic and transcriptional regulation of *CFI* expression in the liver and other tissues also remains an underexplored area, particularly in the context of heterozygous carriers and individuals with partial deficiency. It is conceivable that environmental factors, infections, or inflammatory states modulate *CFI* transcription or mRNA stability, influencing disease expression in carriers, but data are lacking. Finally, the interplay between FI deficiency and therapies that target complement (such as C5 inhibitors used in aHUS or paroxysmal nocturnal hemoglobinuria) has not been systematically studied, though guidelines caution that complement inhibitor therapy can further increase infection risk and thus requires vaccination and prophylaxis.[13] Understanding how FI deficiency affects response to complement-targeting drugs will be important as such therapies become more widely used.

## 5. Anatomical and Cellular Involvement

### 5.1 Organ systems most affected

Complement factor I deficiency primarily affects the immune system but manifests clinically across multiple organ systems, including the respiratory tract, central nervous system, kidney and urinary tract, skin, ear, and, less commonly, the peritoneum and cardiovascular system.[3][4][5][10][12][14][16] The immune system, broadly defined, is the central locus of dysfunction because FI is a systemic regulator of complement activation; its deficiency causes a generalized immunodeficiency and predisposition to infections and immune-mediated disease.[3][5][12][16]

The respiratory tract is one of the most frequently involved organ systems. Orphanet notes that infections typically manifest as otitis, sinusitis, bronchitis, and pneumonia, while GARD lists recurrent upper respiratory tract infections, recurrent sinusitis, recurrent pneumonia, and recurrent otitis media as common symptoms.[5][12] These infections involve structures from the nasopharynx and paranasal sinuses to the bronchi and lung parenchyma. The middle ear (part of the ear organ system) is specifically affected by recurrent otitis media.[3][5][9][12]

The central nervous system is another major target, particularly in the form of meningitis and, in some cases, sterile neuroinflammation (DEFICIT syndrome).[4][8][10][12] Infections involve the meninges, leading to recurrent bacterial meningitis, while neuroinflammation may affect white matter, cortex, or meninges without identifiable pathogens.[4][8] These processes can cause headaches, seizures, focal neurologic deficits, and, potentially, long-term cognitive or motor impairments.

The kidney and urinary tract are involved both through immune-mediated glomerulonephritis and through recurrent infections. MedGen and GARD list glomerulonephritis, renal insufficiency, and pyelonephritis among CFID-associated features.[10][12][16] C3 glomerulopathy, when present, primarily affects the glomeruli, leading to hematuria, proteinuria, and progressive renal dysfunction.[10][11] Recurrent urinary tract infections may affect the bladder (cystitis), ureters, and renal parenchyma (pyelonephritis), sometimes leading to scarring or even nephrectomy, as seen in two partial FI‑deficient relatives in the Brazilian family studied by Grumach et al.[9]

The skin is another site of infectious and possibly autoimmune involvement. Grumach et al. reported recurrent skin infections in complete FI‑deficient patients.[9] GARD lists recurrent skin infections and vasculitis among CFID manifestations, suggesting that both infectious and inflammatory dermatoses may occur.[12] Vasculitis can involve small or medium vessels in skin and other organs, but detailed anatomic descriptions are sparse.[10][12]

Occasionally, the peritoneal cavity is involved, as illustrated by the case of primary pneumococcal peritonitis in a woman with familial FI deficiency.[14] In this instance, bacterial infection of the peritoneum and serosal surfaces occurred in the absence of predisposing liver disease, peritoneal dialysis, or perforated viscus, highlighting the role of complement in peritoneal immunity. Cardiovascular involvement is less direct but may occur via vasculitis or renal hypertension; MedGen lists “abnormality of the cardiovascular system” among CFID features, though specifics are not detailed in the excerpt.[16]

Although explicit UBERON (anatomical ontology) identifiers are not provided in the sources, one can conceptually map CFID-related pathology to UBERON terms such as brain and meninges (central nervous system), lung and bronchial tree (respiratory system), kidney and urinary bladder (urinary system), skin of body (integumentary system), and thoracic and abdominal cavities (serosal surfaces). This multi-organ involvement underscores the systemic nature of complement dysregulation in FI deficiency.

### 5.2 Tissue and cell types involved

At the tissue level, FI deficiency affects both circulating blood components and tissue-resident cells that interact with complement. In blood, the main affected elements are complement proteins in plasma and leukocytes expressing complement receptors (e.g., neutrophils, monocytes, macrophages, B cells). Deficiency of FI alters the composition and activation state of complement proteins in plasma, which in turn affects the opsonization of pathogens and immune complexes.[3][9][11][18] Phagocytes, which depend on complement receptors recognizing C3b and iC3b for efficient uptake of encapsulated bacteria, are functionally impaired in their microbicidal activity when appropriate complement opsonization is lacking.[3][13]

In the kidney, glomerular endothelial cells, mesangial cells, and podocytes are exposed to complement activation products deposited in the glomerular basement membrane and mesangium.[10][11] Complement receptors and regulators on these cells modulate local complement activity, and chronic exposure to C3 fragments can drive mesangial proliferation, matrix expansion, and glomerular injury. In C3 glomerulopathy associated with FI deficiency, glomerular deposition of C3 and downstream inflammatory cascades lead to structural damage and functional decline.[10][11]

In the central nervous system, resident microglia, astrocytes, and neurons interact with complement components in the interstitial and CSF milieus. Complement activation products can engage receptors on microglia, promoting their activation and potentially leading to synaptic pruning and neuroinflammation. In DEFICIT syndrome, sterile neuroinflammatory episodes likely involve microglial and astrocyte activation in response to dysregulated complement, although direct experimental evidence in FI-deficient patients is currently limited to clinical and radiologic observations.[8]

The skin and mucosal surfaces, including respiratory and gastrointestinal mucosae, normally depend on complement for early detection and clearance of pathogens. Epithelial cells, dendritic cells, and tissue macrophages in these sites may be affected indirectly by altered complement activity in the local milieu, influencing susceptibility to infection and inflammatory responses. In FI deficiency, repeated infections at these barrier sites reflect the failure of complement-mediated opsonophagocytosis to protect against invading bacteria.[3][5][9][12][14]

At the cellular level, hepatocytes are the primary producers of FI, and their synthetic capacity is relevant to disease but generally not impaired in FI deficiency, which is due to the genetic defect rather than liver dysfunction. Immune cells such as B cells and T cells are not intrinsically defective in FI deficiency, but their responses are shaped by the altered complement environment, which can influence B cell activation, class switching, and tolerance induction via complement receptors.[7][10][18] Again, while explicit Cell Ontology (CL) identifiers are not provided in the sources, relevant cell types include hepatocytes, neutrophils, monocytes/macrophages, B lymphocytes, T lymphocytes, glomerular endothelial cells, mesangial cells, podocytes, microglia, and astrocytes.

### 5.3 Subcellular and molecular localization

Complement factor I is a secreted plasma protein, and its primary site of action is the extracellular fluid phase, including plasma, interstitial fluid, and surfaces of cells and pathogens where C3b and C4b are deposited.[3][11][18] It does not have a significant intracellular role. At the subcellular level, FI interacts with complement components and regulators at the cell membrane–extracellular interface. Its catalytic domain engages C3b/C4b in complex with cofactors (factor H, CR1, CD46, C4BP), which are themselves membrane or plasma proteins. Thus, the most relevant subcellular compartment is the extracellular region and cell surface (as defined by Gene Ontology cellular component terms such as “extracellular space” and “cell surface”), although specific GO identifiers are not provided in the sources.

The downstream consequences of FI deficiency involve altered distribution of complement activation products in the extracellular milieu. C3b accumulates in plasma and on surfaces, and its failure to be cleaved to iC3b and C3c/C3dg alters the repertoire of complement fragments interacting with receptors on leukocytes and tissue cells.[11][18] In the kidney, complement fragments deposit in the glomerular basement membrane; in the CNS, complement products may accumulate in perivascular and parenchymal spaces, influencing microglial activation.[10][11][8] In infections, complement deposition on bacterial surfaces is insufficient for effective opsonophagocytosis, leading to persistent bacteria in extracellular spaces and, potentially, intracellular infection following suboptimal uptake.

Overall, while FI deficiency is not associated with specific intracellular organelle defects, it profoundly alters extracellular and cell-surface complement dynamics, with cascading effects on multiple tissues and cell types.

## 6. Inheritance, Epidemiology, and Population Genetics

### 6.1 Inheritance pattern

Complement factor I deficiency in its classic form is inherited as an autosomal recessive disorder, with affected individuals carrying biallelic pathogenic variants in *CFI*.[2][5][7][9][10][12][16] OMIM explicitly states that hereditary deficiency of factor I is associated with a propensity to pyogenic infection and “usually follows an autosomal recessive pattern of inheritance.”[2] Orphanet describes immunodeficiency with factor I anomaly as a rare, genetic, primary immunodeficiency, implying Mendelian inheritance.[5] MedGen links CFID to *CFI* at 4q25 and categorizes it as a disease or syndrome with recessive inheritance, while GARD notes that the disorder is genetic and that affected individuals typically have inherited pathogenic variants from carrier parents.[10][12][16]

Consanguinity is a recurring feature in many reported families, consistent with autosomal recessive inheritance. Leitão et al. reported a Brazilian family “with known consanguinity” in which three of seven children had complete FI deficiency.[3] Grumach et al. described a Brazilian family with “strong consanguinity” over three generations, with three complete FI‑deficient patients and multiple partial FI‑deficient relatives.[9] Baracho et al. reported two Brazilian sisters born of consanguineous parents who were homozygous for the 1205insAT (p.Trp393fs) *CFI* variant.[17] Such clusters indicate that consanguinity increases the likelihood of homozygosity for rare *CFI* variants and hence of complete FI deficiency.

Penetrance for overt infectious disease appears high among individuals with complete FI deficiency, although the exact proportion is difficult to estimate given reporting bias; however, some patients present later in life or with immune dysregulatory phenotypes rather than early childhood infections, indicating variable expressivity.[3][4][7][8][9] Heterozygous carriers (partial FI deficiency) have incomplete penetrance for infections or immune disease; some remain asymptomatic, while others experience increased infections, renal disease, or rheumatic manifestations.[3][7][9] There is no evidence for X‑linked inheritance, mitochondrial inheritance, or genetic anticipation in CFID, nor for germline mosaicism beyond standard Mendelian expectations, though de novo *CFI* variants could theoretically produce isolated cases.

### 6.2 Prevalence and incidence

Complement factor I deficiency is considered ultra‑rare. Orphanet classifies immunodeficiency with factor I anomaly as a rare disease but does not provide specific prevalence or incidence estimates in the provided excerpt; similarly, GARD emphasizes its rarity.[5][12] Early reviews estimated only a few dozen reported cases worldwide, and more recent compilations have modestly expanded this number. Rajabi et al. identified 49 patients with complete *CFI* deficiency published from 1996 to November 2024, including three novel cases.[7] The 2025 Neurol Neuroimmunol Neuroinflamm article on the C3c ELISA notes that complete FI deficiency is “an ultra-rare inborn error of immunity, with approximately 80 cases reported to date,” referencing both their cohort and prior literature.[8]

Given that many cases likely remain undiagnosed, the true prevalence is undoubtedly higher than the reported case count. However, even assuming a substantial underdiagnosis factor, CFID remains orders of magnitude rarer than more common primary immunodeficiencies. Population-based estimates are not available, and no large registries specific to FI deficiency have been established. Prevalence may vary geographically, with pockets of higher incidence in populations with founder variants or higher rates of consanguinity, as suggested by the Brazilian families described by Leitão et al., Grumach et al., and Baracho et al.[3][9][17] No precise data on incidence (new cases per 100,000 per year) have been reported.

### 6.3 Population demographics and founder effects

The reported FI-deficient patients come from diverse ethnic and geographic backgrounds, including Brazil, Spain, other European countries, the Middle East, and beyond, reflecting the global distribution of *CFI* variants.[3][4][7][9][14][18] However, clustering in certain populations points to possible founder effects. The Brazilian kindred studied by Leitão et al. and Grumach et al., and the separate Brazilian family reported by Baracho et al. with a homozygous p.Trp393fs variant, suggest a recurrent pathogenic allele in this population.[3][9][17] The ClinVar entry for p.Trp393fs (c.1176_1177dup) notes its presence in two Brazilian sisters and classifies it as pathogenic, implying a founder variant in that region.[17] Unfortunately, allele frequencies for this variant in global population databases such as gnomAD are not detailed in the provided excerpt, but its presence in gnomAD and ClinVar indicates that it is rare but not unique to a single family.[7][17]

Sex distribution among reported CFID cases appears approximately balanced, with no strong male or female predominance noted in the literature.[3][4][7][9][14] Age distribution at diagnosis skews toward childhood and adolescence but includes adults as well, as discussed earlier.[3][4][7][8][9][14] Because *CFI* is on an autosome and there is no evidence of sex-linked modifiers, the sex ratio is likely close to 1:1, though small sample sizes preclude definitive conclusions.

Carrier frequency for pathogenic *CFI* variants in the general population is unknown but is likely very low, given the condition’s rarity. Heterozygous variants that confer risk for AMD or aHUS may be more common than those causing complete FI deficiency, but these typically have different functional consequences and penetrance patterns.[1][7][10][17] As population-scale sequencing becomes more widespread, estimates of pathogenic *CFI* variant frequencies and carrier burdens may become available, enabling more precise genetic counseling and risk stratification.

### 6.4 Relationship to other complement deficiencies in population terms

Complement factor I deficiency shares epidemiologic and clinical features with other primary complement deficiencies, particularly those affecting the alternative pathway (e.g., factor H, factor D, properdin) and terminal pathway (C5–C9). These conditions are also rare, often autosomal recessive (or X‑linked in the case of properdin), and associated with markedly increased risk of meningococcal and other encapsulated bacterial infections.[5][10][13] Van den Broek et al. cite that complement deficiencies in the terminal pathway or alternative pathway can confer a 250–10,000‑fold increased risk of meningococcal infection compared with the general population.[13] While quantitative risk estimates specific to FI deficiency are not available, it is reasonable to infer that risk lies within this range, justifying aggressive preventive measures such as vaccination and antibiotic prophylaxis.[13][14]

From a public health perspective, recognition of FI deficiency and other complement deficiencies as indications for specialized vaccination schedules and prophylaxis is more important than precise prevalence figures, given the extremely low absolute numbers but very high individual risk. Genetic screening for complement deficiencies is not currently part of newborn screening programs, but cascade testing in affected families is recommended.[9][12] Broader population screening might be considered in settings with high consanguinity or founder variants, though cost‑effectiveness has not been evaluated.

## 7. Diagnostics

### 7.1 Clinical suspicion and indications for testing

Timely diagnosis of complement factor I deficiency requires a high index of suspicion in patients with characteristic infections or immune-mediated complications. Clinically, CFID should be considered in individuals with recurrent or severe infections by encapsulated bacteria—especially meningococcal meningitis, pneumococcal pneumonia, or *H. influenzae* meningitis—particularly if onset is in childhood or adolescence and if standard immunologic evaluations (immunoglobulin levels, lymphocyte subsets) are normal.[3][4][5][12][14] Recurrent meningitis, unusual presentations such as primary pneumococcal peritonitis in an apparently immunocompetent adult, or recurrent severe otitis and sinusitis with invasive infections are red flags.[3][4][12][14] C3 glomerulopathy with low C3 and evidence of complement dysregulation, especially in young individuals, should also prompt complement workup, including consideration of FI deficiency.[10][11]

In the neurology context, recurrent or chronic neuroinflammation without clear infectious etiology, particularly if associated with low complement levels, may suggest DEFICIT syndrome and warrant evaluation for FI deficiency.[8][10] A family history of similar infections, consanguinity, or known complement deficiencies increases suspicion. Grumach et al. and Leitão et al. both highlight the importance of family evaluation once a proband is identified, as partial FI deficiency can be present in relatives with milder but clinically relevant phenotypes.[3][9]

### 7.2 Complement testing: screening and specific assays

The initial laboratory evaluation for suspected complement deficiency generally includes measurement of total hemolytic complement activity via CH50 (classical and terminal pathways) and AP50 (alternative pathway), along with quantitative levels of C3 and C4.[3][5][8][9][10][16] In FI deficiency, CH50 may be low, reflecting impaired formation of C3/C5 convertases and MAC, and AP50 is typically markedly reduced or undetectable due to uncontrolled alternative pathway activation and consumption of C3 and factor B.[3][8][9] Low C3 with normal or near-normal C4 is a hallmark of alternative pathway dysregulation, distinguishing it from classical pathway deficiencies where both C3 and C4 are often reduced.[3][10][11]

Once an alternative pathway defect is suspected, more specific assays are performed. These include quantitative measurement of FI, factor H, factor B, and possibly properdin levels by immunoassays, along with functional assays assessing C3b degradation and alternative pathway activity.[3][5][8][9] In complete FI deficiency, FI is undetectable or extremely low, while factor H and factor B are reduced due to consumption, and C3dg/C3d fragments are often absent.[3][9][11][18] In the Brazilian family studied by Grumach et al., complete FI‑deficient patients had low C3, low factor H, impaired CH50, and undetectable C3dg/C3d.[9] In the primary pneumococcal peritonitis case, detailed complement investigations revealed immunochemical and functional deficiency of FI and reduction of factor B and factor H.[14]

A novel diagnostic tool highlighted in recent literature is the use of a commercial C3c ELISA to detect complete FI deficiency.[8][10] The 2025 Neurol Neuroimmunol Neuroinflamm study evaluated this assay in six patients with genetically confirmed complete FI deficiency and demonstrated that all had absent or markedly reduced C3c fragments, consistent with impaired FI-mediated C3b cleavage.[8] The authors concluded that “a commercial C3c ELISA” can serve as a “diagnostic tool for complete complement factor I deficiency,” providing a relatively simple and accessible method to screen for this condition.[8] MedGen cites this study in its discussion of CFID, emphasizing its potential utility.[10] By targeting a downstream product of FI activity (C3c), this assay helps distinguish FI deficiency from other causes of low C3.

Collectively, these complement assays provide a biochemical signature highly suggestive of FI deficiency: low or absent FI, low C3, low factor B and factor H, impaired AP50 (and often CH50), and absent C3 activation fragments such as C3c and C3dg.[3][5][8][9][10][11] This signature, in the appropriate clinical context, should prompt confirmatory genetic testing.

### 7.3 Genetic testing strategies

Genetic confirmation of complement factor I deficiency involves sequencing of the *CFI* gene to identify pathogenic variants, followed by familial segregation analysis where possible.[1][2][7][17] Single‑gene sequencing of *CFI* by Sanger or targeted next‑generation sequencing (NGS) is appropriate when clinical and complement data strongly point to FI deficiency. However, many centers now employ multigene panels for complement-mediated diseases or primary immunodeficiencies, which include *CFI* along with genes such as *CFH*, *CFB*, *C3*, *CFP* (properdin), *CD46*, *C5–C9*, and others.[10][13] Whole‑exome sequencing (WES) or whole‑genome sequencing (WGS) can also identify *CFI* variants, especially in atypical presentations such as DEFICIT syndrome, where a genomic approach may be used to screen broadly for monogenic causes of neuroinflammation.[8][18]

Once *CFI* variants are identified, interpretation uses ACMG/AMP criteria, ClinVar annotations, and literature data. Variants such as c.1176_1177dup (p.Trp393fs) are well-established as pathogenic, with multiple submissions in ClinVar and published reports in CFID patients.[17] ClinVar notes that this variant creates a premature stop codon, that loss-of-function *CFI* variants are known to be pathogenic, and that it has been observed in individuals with CFID.[17] Other truncating variants (nonsense, frameshift, large deletions) are generally considered likely pathogenic in the context of a compatible phenotype and biallelic inheritance.[7][17][18] Missense and splicing variants require more nuanced interpretation, integrating conservation data, in silico predictions, co‑segregation, functional data if available, and the presence of biallelic combinations.[7][18]

Rajabi et al. provide a valuable resource by cataloguing 45 distinct *CFI* mutations in 49 patients with complete FI deficiency, including missense, nonsense, frameshift, splicing, and large deletion variants.[7] Their supplementary tables (not detailed in the excerpt) likely include specific genomic positions and predicted effects, aiding variant interpretation. As more *CFI* variants are identified through NGS and WES, variant databases and locus-specific resources will further refine pathogenicity classifications.

Chromosomal microarray, karyotyping, or FISH are not typically necessary for diagnosing CFID, as structural rearrangements involving *CFI* are rare, though large deletions encompassing *CFI* can occur and be detected by copy‑number analysis within NGS pipelines.[7][18] Mitochondrial DNA testing and repeat expansion testing are not relevant. RNA sequencing and other omics approaches are not routinely used for diagnosis but could provide research insights into *CFI* expression and splicing.

### 7.4 Differential diagnosis

The differential diagnosis for complement factor I deficiency encompasses other primary complement deficiencies, secondary complement consumption states, and immunodeficiencies that predispose to similar infections. Other alternative pathway regulator deficiencies, such as factor H deficiency, factor B deficiency, and properdin deficiency, can also present with low C3, AP50 abnormalities, and increased risk of meningococcal and other encapsulated bacterial infections.[5][10][13] Terminal pathway deficiencies (C5–C9) are particularly notable for recurrent meningococcal disease but typically have normal C3 and C4 levels and isolated low CH50 with normal AP50 patterns.[13] 

C3 deficiency, whether quantitative or functional, can also present with recurrent infections by encapsulated bacteria and low C3 levels, making it a key differential consideration. However, in C3 deficiency, FI and factor H levels are typically normal, whereas in FI deficiency, they are reduced due to consumption.[3][5][9][10][11] Autoimmune hypocomplementemic states, such as lupus, cryoglobulinemia, or proliferative glomerulonephritis, can cause secondary consumption of complement components and low C3, but these are usually accompanied by autoantibodies, hypocomplementemia involving both C3 and C4, and other systemic features that distinguish them from primary FI deficiency.[10][12]

Primary antibody deficiencies (e.g., IgG subclass deficiency, common variable immunodeficiency) and asplenia can also predispose to infections by encapsulated bacteria, but complement profiles are typically normal, and other immunologic abnormalities (low immunoglobulins, poor vaccine responses, absence of splenic function) guide diagnosis.[12][14] In patients with C3G or MPGN, a broader differential includes other complement gene variants, autoantibodies to complement regulators, and infectious or systemic causes of glomerulonephritis; complement genetics and autoantibody panels help delineate these entities.[10][11]

Ultimately, the combination of clinical features, complement profile, and genetic data distinguishes CFID from other conditions. For instance, in the primary pneumococcal peritonitis case, the identification of immunochemical and functional FI deficiency with reductions in factor B and factor H and confirmation of familial transmission conclusively established CFID as the underlying immunodeficiency.[14]

### 7.5 Screening and cascade testing

Given the severity of potential infections and the implications for family members, once a proband is diagnosed with complement factor I deficiency, cascade testing of relatives is recommended. This includes clinical evaluation, complement profiling (C3, C4, CH50, AP50, FI levels), and genetic testing for the familial *CFI* variants.[3][7][9][12] Grumach et al. demonstrated the value of family screening in identifying both complete and partial FI‑deficient relatives, some of whom had clinically relevant infections and required prophylaxis.[9] Detection of heterozygous carriers allows targeted education, vaccination, and, in some cases, prophylactic antibiotics, even if penetrance is incomplete.[3][9][14]

Population-based screening for FI deficiency is not currently practiced, and newborn screening programs do not include complement genes. However, as genomic screening becomes more accessible, incidental identification of pathogenic *CFI* variants may occur, raising questions about management of asymptomatic carriers. At present, decisions about prophylaxis in asymptomatic heterozygotes are individualized, weighing variant type, family history, and complement profile.[7][9][12]

## 8. Treatment, Management, and Prevention

### 8.1 General principles: no factor I replacement yet

There is currently no approved replacement therapy for complement factor I, and management of CFID focuses on prevention and prompt treatment of infections, surveillance and management of immune-mediated complications, and supportive care.[5][7][12][14] Because FI is synthesized in the liver and circulates in plasma, in theory, liver transplantation or cell-based gene therapies could restore FI production, but these approaches have not been reported and would carry significant risks relative to the rarity and variable severity of the condition. Beuker et al. explicitly note that “as CFI synthesis occurs in the liver, bone marrow transplantation is not a strategy to correct CFI deficiency,” indicating that hematopoietic stem cell transplantation is not an appropriate curative option.[14]

Therefore, the mainstay of management is a combination of vaccination against encapsulated bacteria, prophylactic antibiotics in high-risk individuals, rapid recognition and treatment of infections, and monitoring for and management of renal and autoimmune complications.[5][7][9][12][13][14] Personalized care plans developed with immunology, infectious disease, nephrology, and neurology specialists are essential, given the disease’s multisystem nature.

### 8.2 Vaccination strategies

Vaccination against encapsulated bacteria is a cornerstone of primary and secondary prevention in FI deficiency. Orphanet and GARD both recommend vaccination against *N. meningitidis*, *H. influenzae* type b, and *S. pneumoniae* for patients with complement deficiencies, including FI deficiency.[5][12] Beuker et al., in their report of primary pneumococcal peritonitis in a woman with familial FI deficiency, underscore that “the management of infectious complications of complete CFI deficiency relies upon the optimization of vaccination against encapsulated bacteria and appropriate use of prophylactic antibiotics.”[14] In their patient, they administered conjugate pneumococcal vaccination (Prevenar13®), meningococcal B vaccine, and ACWY conjugate vaccines, and documented a good antibody response to pneumococcal vaccination.[14]

The 2021 study by van den Broek et al. provides direct evidence for the efficacy of meningococcal serogroup B vaccine in children with complement deficiencies, including a child with FI deficiency.[13] They studied children with complement deficiency in the alternative or late terminal pathway and found that MenB‑4C vaccination induced an increase in anti-meningococcal antibodies and that these antibodies mediated effective complement-dependent opsonophagocytic killing of *N. meningitidis* serogroup B in reconstituted whole blood with autologous serum.[13] Notably, despite impaired complement function, the vaccinated children’s sera supported bacterial killing when complement function was reconstituted ex vivo, suggesting that high-titer specific antibodies can compensate to some extent for complement deficiencies.[13] The authors concluded that their findings “support the recommendation to vaccinate all complement-deficient children against MenB,” reinforcing existing guidelines.[13]

Recommended vaccines for individuals with FI deficiency typically include conjugate vaccines against *H. influenzae* type b, pneumococcal conjugate (e.g., PCV13) followed by polysaccharide (PPSV23) at appropriate ages, quadrivalent meningococcal conjugate (ACWY), and meningococcal B vaccines.[5][12][13][14] Standard childhood immunizations should be up to date, and booster doses may be needed according to national guidelines for high‑risk groups. Influenza vaccination is also advised to reduce the risk of secondary bacterial infections following viral illness. In patients receiving complement-targeting drugs (such as eculizumab) for comorbid complement dysregulation syndromes, meningococcal vaccination is mandatory prior to therapy, but this scenario is currently less common in pure FI deficiency.[13]

### 8.3 Antibiotic prophylaxis and infection management

Antibiotic prophylaxis is commonly employed in FI-deficient patients to reduce the risk of invasive infections, particularly meningitis and sepsis. Grumach et al. suggested that “vaccination against capsulated bacteria and the eventual use of prophylactic antibiotics should be considered individually in this patient group,” based on their observations that both complete and partial FI‑deficient individuals were at higher risk for recurrent infections.[9] Beuker et al. placed their FI-deficient patient on prophylactic oral penicillin V (later amoxicillin) following primary pneumococcal peritonitis and reported that she remained generally well, with only an episode of otitis media and gastroenteritis over follow‑up, while her affected brother also did well on prophylaxis.[14] They considered antibiotic prophylaxis to be an important component of CFID management, particularly in those with a history of invasive infections.[14]

There are no randomized trials to define optimal prophylactic regimens in FI deficiency, and recommendations are extrapolated from other complement deficiencies and asplenia. Typically, daily oral penicillin or amoxicillin is used, with dose adjustments for age and weight, and alternatives considered in those with allergies.[13][14] The duration of prophylaxis is individualized; many experts recommend at least through childhood and adolescence and potentially life‑long in patients with ongoing risk factors or poor vaccine responses. Prophylaxis should be accompanied by patient and family education about recognizing early signs of serious infections and seeking prompt medical care.

When acute infections occur, especially meningitis or sepsis, aggressive management with appropriate intravenous antibiotics, supportive care, and, where indicated, intensive care is essential. Empiric antibiotic choices should cover likely encapsulated organisms and be adjusted based on local resistance patterns and culture results. Immunologic consultation is advisable in severe or recurrent cases to reassess prophylactic strategies and vaccination coverage.

### 8.4 Management of renal and autoimmune complications

Patients with FI deficiency who develop C3 glomerulopathy or other renal involvement require nephrologic evaluation and tailored management. Standard measures for glomerulonephritis—control of blood pressure, reduction of proteinuria with renin–angiotensin system inhibitors, and monitoring of renal function—are applied.[10][11] Immunosuppressive therapies, such as corticosteroids, mycophenolate, or cyclophosphamide, may be considered in progressive cases, though evidence in FI-deficient C3G is limited and largely extrapolated from broader C3G cohorts.[10] Complement-targeting drugs, such as C5 inhibitors (eculizumab), have shown benefit in some C3G and aHUS patients but carry increased risk of infections, especially in those with underlying complement deficiencies, and their role in FI-deficient individuals is not well defined.[10][13] Careful risk–benefit analysis and infection prophylaxis are mandatory if such therapies are used.

Autoimmune manifestations such as SLE‑like disease or vasculitis are managed according to general rheumatology principles, using immunosuppressants to control inflammation while monitoring for infectious complications, which may be more frequent in FI-deficient patients.[4][5][7][10][12] Steroids, hydroxychloroquine, azathioprine, or other agents may be employed, with attention to the additive immunosuppressive burden in a patient already predisposed to infections. Interdisciplinary collaboration between immunologists, nephrologists, and rheumatologists is essential to balance infection risk and autoimmune disease control.

Sterile neuroinflammation in DEFICIT syndrome poses additional challenges. Management strategies might include corticosteroids or other immunomodulators to control neuroinflammatory episodes, along with supportive neurologic care. However, robust data on treatment outcomes in FI-deficient neuroinflammation are lacking, as the 2025 C3c ELISA study primarily focused on diagnostics rather than therapeutic interventions.[8][10] Future research is needed to define optimal treatment of DEFICIT syndrome in FI deficiency.

### 8.5 Experimental and emerging therapies

At present, there are no clinical trials specifically targeting complement factor I deficiency with gene therapy, protein replacement, or other advanced therapeutics. However, developments in gene therapy for liver-synthesized proteins (such as coagulation factors) and in complement therapeutics more broadly may eventually open avenues for treating CFID. Adeno-associated virus (AAV)–mediated liver-directed gene transfer of *CFI* could, in principle, restore FI production in affected individuals, though the ultra‑rare prevalence and risk–benefit considerations pose significant challenges for trial design and regulatory approval.

Recombinant FI protein therapy is theoretically possible but would require frequent infusions due to plasma half-life and could be complicated by anti-drug antibodies. No such products are currently in clinical trials. Small molecule or biologic modulators that adjust complement activation at other points (e.g., C3 inhibitors, factor B inhibitors) might be used adjunctively to rebalance complement in FI deficiency, but their impact on infection susceptibility would need to be carefully evaluated. At present, these approaches remain speculative for CFID and are used primarily in other complement-mediated diseases.

### 8.6 Personalized management and NCIT-relevant concepts

Although explicit NCIT identifiers are not provided in the sources, several NCIT clinical intervention concepts are relevant to CFID management, including “antibiotic prophylaxis,” “vaccination,” “supportive care,” “renal replacement therapy,” and “immunosuppressive therapy.” Personalized management requires integrating patient-specific factors such as age, genotype (variant type and zygosity), clinical history (number and severity of infections, presence of renal or autoimmune disease), complement profile, and family context.

For example, a child with homozygous truncating *CFI* variants, early-onset meningococcal meningitis, and absent FI would be managed aggressively with complete vaccination against encapsulated bacteria, life‑long antibiotic prophylaxis, and close monitoring, with family members screened for carrier status and partial deficiency.[3][7][9][13][14] An adult heterozygous carrier with partial FI deficiency and C3G might require more focus on renal management and immunosuppression, with individualized decisions about prophylaxis.[7][9][10] Such personalized strategies fall under precision medicine approaches, which integrate genetic, biochemical, and clinical data to guide interventions.

## 9. Prognosis and Outcomes

### 9.1 Survival and mortality

Data on survival and mortality in complement factor I deficiency are limited by small sample sizes and reporting bias, but existing reports indicate that CFID can be life‑threatening, particularly in early-onset severe infections, while many patients survive into adulthood with appropriate management.[3][7][8][9][12][14] In the Brazilian family described by Grumach et al., one of three complete FI‑deficient patients died following sepsis, illustrating the potential lethality of invasive infections in the absence of prophylaxis.[9] In the case reported by Leitão et al., severe infections such as meningitis and septicemia occurred in early childhood, though survival outcomes for all patients were not fully detailed.[3] GARD notes that pneumonia, meningitis, and sepsis “may be life-threatening,” underscoring the seriousness of infectious complications.[12]

Rajabi et al.’s systematic review provides a broader perspective on outcomes among 49 patients with complete FI deficiency, though numerical survival data are not included in the excerpt. They likely report in their full article the proportion of patients with severe infections, renal failure, neuroinflammation, and death, as well as the impact of interventions such as prophylaxis on outcomes.[7] The 2025 Neurol Neuroimmunol Neuroinflamm study reports clinical characteristics of six FI‑deficient patients but does not emphasize mortality; it is likely that with modern supportive care and prevention, many patients survive, though with variable morbidity.[8][10]

Renal outcomes in CFID-associated C3G are concerning. MedGen, citing GeneReviews on C3G, notes that about half of affected individuals with C3G develop end‑stage renal disease within ten years of diagnosis, with occasional late comorbidities such as impaired visual acuity.[10] While this statistic is not specific to FI-deficient C3G, it suggests that when C3G occurs, long-term renal prognosis is guarded, and aggressive management may be needed to slow progression. For FI-deficient patients with DEFICIT syndrome, long‑term neurologic outcomes are not yet well characterized, but chronic or recurrent neuroinflammation carries a risk of permanent neurologic deficits.

### 9.2 Morbidity and functional impact

Morbidity in complement factor I deficiency arises from both recurrent infections and immune-mediated complications. Frequent infections interrupt schooling or employment, lead to hospitalizations, and can cause chronic damage such as bronchiectasis, hearing loss from recurrent otitis, or scarring from skin infections. Meningitis, even when survived, can leave sequelae such as sensorineural hearing loss, cognitive impairment, or seizures. The primary pneumococcal peritonitis case required abdominal surgery, prolonged antibiotic therapy, and management of intra-abdominal abscesses, illustrating the intensity of care needed for some infections.[14]

Renal morbidity, in the form of C3 glomerulopathy or other glomerulonephritis, can progress to chronic kidney disease and end‑stage renal disease, necessitating dialysis or kidney transplantation. This has profound effects on life expectancy, lifestyle, fertility, and financial and psychosocial well‑being.[10][12] Neuroinflammatory episodes in DEFICIT syndrome can result in neurologic deficits and cognitive impairment, with attendant functional limitations.[8][10] Vasculitis and autoimmune disease further add to morbidity through joint pain, fatigue, organ involvement, and side‑effects of immunosuppressive therapies.

Quality of life has not been formally measured in CFID-specific cohorts using instruments such as EQ‑5D or SF‑36, but extrapolation from broader primary immunodeficiency populations suggests significant impairments in physical functioning, vitality, emotional well‑being, and social functioning, particularly in patients with severe or recurrent infections.[12] The psychological impact of living with a rare, poorly understood condition that carries a risk of life‑threatening infections and chronic organ damage is substantial for both patients and families.

### 9.3 Prognostic factors

Several factors appear to influence prognosis in complement factor I deficiency. Variant type and zygosity are central; patients with biallelic truncating variants leading to complete absence of FI tend to have earlier onset and more severe infectious phenotypes, whereas those with missense or splicing variants and residual function may have later onset and a phenotype more dominated by immune dysregulation.[7][18] However, residual FI activity may also mitigate the risk of lethal infections, potentially improving survival while increasing chronic morbidity.

Early diagnosis and implementation of preventive measures (vaccination, antibiotic prophylaxis) are likely to improve outcomes by reducing the occurrence and severity of infections.[9][13][14] Grumach et al. and Beuker et al. both report that prophylaxis was associated with fewer serious infections in their patients, though formal comparative data are lacking.[9][14] Access to specialized care, adherence to prophylaxis, and prompt recognition of infections also influence prognosis.

The presence of renal or neurologic involvement is a negative prognostic factor for long-term morbidity. Patients who develop C3G or other forms of glomerulonephritis may progress to end‑stage renal disease within a decade of diagnosis, depending on disease severity and response to therapy.[10][11] Patients with DEFICIT syndrome or other neuroinflammatory complications face risks of permanent neurologic deficits and repeated hospitalizations.[8][10] Autoimmune and vasculitic manifestations add complexity and risk, particularly when high-dose immunosuppression is needed in an infection‑prone individual.

Family history and consanguinity are important in assessing risk for siblings and offspring but do not independently alter prognosis once an individual is affected, other than through shared environmental and healthcare factors. The existence of partial FI deficiency or *CFI* variants in family members may serve as a cue for earlier diagnosis and prophylaxis, potentially improving outcomes across the family cluster.[3][7][9]

## 10. Environmental and Lifestyle Modifiers

### 10.1 Infectious exposures and microbiologic landscape

As an immunodeficiency disorder, complement factor I deficiency’s clinical expression is heavily influenced by infectious exposures. Geographic and temporal variation in the prevalence of meningococcal, pneumococcal, and *H. influenzae* infections, as well as vaccination coverage in the surrounding population, directly affects the likelihood of infections in FI-deficient individuals.[5][12][13][14] For example, widespread use of conjugate vaccines against *H. influenzae* type b and pneumococci in many countries has reduced the incidence of invasive disease in the general population, thereby secondarily reducing exposure risk for immunodeficient individuals. Conversely, in regions with low vaccination coverage, high rates of crowding, or poor access to healthcare, FI-deficient individuals may face higher infection risk.

Household and community-level factors such as tobacco smoke exposure, indoor air pollution, and daycare attendance can increase the incidence of respiratory infections, further challenging hosts with complement defects. Good hygiene practices, reduced exposure to sick contacts when possible, and prompt treatment of minor infections may help mitigate risk. However, these general measures cannot fully compensate for the profound complement defect.

### 10.2 Hormonal and physiologic factors

The case of menstruation-associated recurrent meningitis in a FI-deficient woman illustrates how hormonal cycles and reproductive physiology may modulate infection risk in the context of an underlying complement defect.[4] González-Rubio et al. reported a 23‑year‑old woman with monthly recurrent meningitis episodes, mostly in the perimenstrual period, and concluded that their data “present an unusual relationship between meningitis episodes and menstruation in factor I immunodeficiency.”[4] They speculated that local changes in the genital tract or systemic hormonal effects around menstruation might create a window of increased susceptibility.

Pregnancy is another physiologic state that may interact with complement deficiencies. Although specific data on pregnancy in FI-deficient women are sparse, pregnancy is known to affect complement activity and is a recognized trigger for aHUS and other complement-mediated conditions. It is plausible that pregnancy could alter disease expression in FI deficiency, though dedicated studies are lacking. Until better evidence emerges, cautious monitoring of pregnant women with FI deficiency is advisable.

### 10.3 Lifestyle and behavioral factors

Lifestyle factors such as smoking, diet, physical activity, and alcohol use have not been specifically studied in CFID, but general principles from infectious disease and cardiovascular health apply. Smoking impairs mucociliary clearance and lung immune defenses, increasing respiratory infection risk; thus, smoking cessation is particularly important in FI-deficient individuals. Malnutrition, especially protein-energy malnutrition, can further compromise immune function and should be corrected. Regular exercise and a balanced diet support overall health but cannot directly correct complement defects.

Alcohol misuse can increase susceptibility to certain infections and complicate management of liver and kidney disease. In FI-deficient patients with C3G or other renal involvement, dietary modifications may be necessary to manage blood pressure and proteinuria. However, explicit data linking particular lifestyle factors to disease course in CFID are not available.

### 10.4 Healthcare access and socioeconomic factors

Access to healthcare, including availability of vaccines, antibiotics, diagnostic tests, and specialist care, is a critical environmental determinant of outcomes in complement factor I deficiency. In resource-limited settings, delayed diagnosis, lack of prophylaxis, and limited intensive care capabilities may lead to higher mortality and morbidity. In contrast, in high-resource settings, early recognition, comprehensive vaccination, and ready access to antibiotics and supportive care can significantly improve prognosis.[7][12][14]

Socioeconomic factors also influence the feasibility of long-term antibiotic prophylaxis (adherence, cost), travel to immunology and nephrology centers, and implementation of family cascade testing. Public health systems that support rare disease management, such as subsidizing vaccines for high-risk groups and providing coverage for genetic testing, can mitigate disparities in care.

## 11. Other Species and Model Organisms

### 11.1 Murine models of factor I deficiency

The primary model organism used to study complement factor I deficiency is the mouse. Pickering et al. generated *Cfi*‑deficient mice by deleting exon 4 of the mouse *Cfi* gene using a standard gene-targeting strategy in embryonic stem cells.[11] Homozygous *Cfi*‑/‑ mice lacked detectable FI in plasma, confirming the knockout, and exhibited uncontrolled alternative pathway activation, as evidenced by significantly reduced plasma C3, factor B, and factor H levels compared with wild-type and heterozygous mice.[11] Plasma complement analysis demonstrated that in the absence of FI, C3 circulated primarily as C3b and was not processed into C3c or C3dg fragments, paralleling the biochemical profile seen in human FI deficiency.[11]

Interestingly, *Cfi*‑/‑ mice did not develop spontaneous membranoproliferative glomerulonephritis type 2 (MPGN2), despite severe complement dysregulation. Instead, at eight months of age, they showed increased mesangial expansion and areas of mesangial hyalinosis in some animals, indicating milder glomerular changes.[11] In contrast, *Cfh*‑/‑ (factor H–deficient) mice developed spontaneous MPGN2 with dense C3 deposition along the glomerular basement membrane.[11] To dissect the interplay between FI and factor H, the authors generated *Cfh*‑/‑ *Cfi*‑/‑ double-knockout mice and then reconstituted FI, observing that the reintroduction of FI precipitated glomerular basement membrane C3 deposition along with the appearance of C3b cleavage fragments in circulation.[11] They concluded that, during uncontrolled alternative pathway activation, FI-mediated cleavage of C3b using cofactors other than factor H is an “absolute requirement for the development of GBM C3 deposition.”[11]

These murine studies provide several insights relevant to human FI deficiency. First, they confirm that FI is essential for regulating C3 activation and maintaining normal levels of C3, factor B, and factor H; complete FI deficiency leads to a complement profile that recapitulates human CFID.[11] Second, they show that FI’s role in complement-mediated glomerular pathology is complex and depends on the presence of other regulators like factor H. Third, they suggest that the absence of FI might paradoxically protect against certain forms of glomerular C3 deposition (such as MPGN2), while still allowing other, subtler forms of glomerular injury. These nuances may help explain variability in renal manifestations among FI-deficient patients.

Murine models also provide a platform for testing experimental therapies, such as complement inhibitors, though such studies have not yet focused specifically on FI deficiency. Nevertheless, the *Cfi*‑/‑ mouse is a valuable tool for exploring basic complement biology and its role in infection and immune-mediated disease.

### 11.2 Other species and natural disease

The provided sources do not describe naturally occurring complement factor I deficiency in species other than humans. However, complement components and regulators, including FI orthologs, are conserved across vertebrates, and spontaneous or induced defects in complement genes have been studied in various animal models, including mice, rats, and fish. The absence of reported natural FI deficiency in domestic animals may reflect underdiagnosis rather than true absence, given the limited availability of complement assays in veterinary practice. Online Mendelian Inheritance in Animals (OMIA) and similar databases might contain entries for complement deficiencies in animals, but these are not referenced in the provided materials.

From a comparative biology perspective, the evolutionary conservation of FI and its domains suggests that its role in complement regulation and host defense is fundamental. Homologous genes in other species likely serve analogous functions, and experimental manipulations (e.g., gene knockdowns) could be used to study FI’s role in infection and immune regulation in non‑mammalian models such as zebrafish. However, such studies, if they exist, are beyond the scope of the present evidence base.

There is no indication that complement factor I deficiency has zoonotic implications or that it affects cross-species susceptibility in a way that would generate public health concerns. Rather, it represents a host-specific vulnerability to common human pathogens.

### 11.3 Applications of model organisms to human disease understanding

The *Cfi*‑/‑ mouse model has already informed understanding of human FI deficiency in several ways. It has clarified the relationships among FI, factor H, and other complement components in controlling C3 activation; demonstrated how complete FI deficiency affects plasma complement levels and C3 fragment distribution; and illuminated the requirements for glomerular C3 deposition in complement-mediated renal disease.[11] These insights informed the conceptualization of C3G and MPGN2 pathogenesis and may guide therapeutic strategies targeting complement in renal disease.

Murine models also offer opportunities to study infection susceptibility in FI deficiency under controlled conditions, although such experiments have not been detailed in the provided sources. Challenge studies using encapsulated bacteria in *Cfi*‑/‑ mice could quantify infection risk, characterize immune responses, and test prophylactic interventions such as vaccines or antibiotic regimens. Similarly, induced models of neuroinflammation or autoimmunity in FI-deficient mice could shed light on mechanisms underlying DEFICIT syndrome and autoimmune manifestations in humans.

Overall, animal models provide mechanistic depth that complements human clinical observations. As genomic and immunologic tools advance, multi-species studies of FI function and complement regulation will likely enhance our understanding of complement-mediated diseases and inform translational strategies.

## 12. Future Directions and Knowledge Gaps

Multiple knowledge gaps remain in our understanding of complement factor I deficiency. Epidemiologically, robust estimates of prevalence, incidence, and geographic distribution are lacking, as are comprehensive registries capturing the full clinical spectrum, including milder and atypical cases.[5][7][12] Longitudinal natural history studies, ideally multi-center and international, are needed to define the evolution of infections, renal disease, neuroinflammation, and autoimmunity over time and to assess the impact of interventions such as vaccinations and prophylactic antibiotics on outcomes.[7][8][9][14]

Genetically, while the variant spectrum in complete FI deficiency has been substantially expanded by Rajabi et al. and others, functional characterization of individual variants is sparse.[7][17][18] High-throughput functional assays or standardized in vitro tests for FI activity and cofactor interactions would enhance variant interpretation, reduce the number of variants of uncertain significance, and allow more precise genotype–phenotype correlations. The role of heterozygous *CFI* variants in partial deficiency, infectious risk, and susceptibility to C3G, AMD, aHUS, and autoimmune disease also warrants large-scale investigation, potentially leveraging population-based cohorts with genetic and clinical data.

Mechanistically, the pathways linking FI deficiency to sterile neuroinflammation (DEFICIT syndrome) need elucidation. Integrating clinical phenotyping with CSF complement profiling, neuroimaging, and possibly brain biopsy in rare cases could clarify whether particular complement fragments or receptors are central to CNS pathology, and whether targeted complement inhibitors or immunomodulators could ameliorate disease.[8][10] Similarly, detailed study of renal biopsies and complement profiles in FI-deficient C3G patients would refine understanding of glomerular complement activation and inform treatment.

Therapeutically, the absence of FI replacement or gene therapy reflects both the rarity of CFID and technical challenges, but advances in gene therapy and complement therapeutics in other diseases could eventually be leveraged. Preclinical proof-of-concept studies in *Cfi*‑/‑ mice for gene transfer or long‑acting FI formulations might open pathways toward clinical translation. For now, optimization of existing preventive strategies and standardized management protocols across centers are more immediately attainable goals.

Finally, patient-centered outcomes and quality of life in CFID remain underexplored. Inclusion of validated patient-reported outcome measures in future studies and registries would ensure that therapeutic decisions and research priorities adequately reflect the lived experiences and preferences of affected individuals and families.

## Conclusion

Complement factor I deficiency (MONDO:0012594) is a rare but clinically significant Mendelian immunodeficiency caused by biallelic loss-of-function variants in *CFI*, leading to absent or severely reduced plasma FI and consequent uncontrolled activation of the complement alternative pathway.[1][2][5][7] The resulting complement dysregulation manifests as a characteristic laboratory phenotype—low or absent FI, low C3, low factor B and factor H, impaired alternative pathway activity, and absent C3 activation fragments—and a clinical spectrum dominated by recurrent severe infections with encapsulated bacteria, particularly meningitis, pneumonia, and sepsis, alongside immune-mediated complications including C3 glomerulopathy, vasculitis, SLE-like disease, and sterile neuroinflammation (DEFICIT syndrome).[3][4][5][7][8][9][10][12][14] 

Clinical and genetic data from case reports, large kindreds, and recent systematic reviews reveal substantial heterogeneity in age of onset, severity, and specific manifestations, influenced by variant type (truncating versus missense or splicing), residual FI function, and environmental and physiological factors.[3][4][7][8][9][14] Truncating and large deletion variants tend to cause early-onset, infection-predominant phenotypes, while less severe missense and splicing variants are more often associated with immune dysregulation, including renal and autoimmune complications.[7][18] Heterozygous carriers with partial FI deficiency may also have increased infection and immune disease risk, though with incomplete penetrance.[3][7][9]

From a mechanistic standpoint, the absence of FI removes a critical brake on complement activation, allowing continuous alternative pathway amplification, consumption of C3 and other components, and accumulation or misprocessing of C3 activation products.[3][5][8][9][11][18] This undermines opsonic clearance of encapsulated bacteria, predisposing to severe infections, while at the same time promoting complement-mediated tissue injury in the kidney, CNS, and vasculature.[7][8][10][11] Murine *Cfi*‑knockout models confirm these complement abnormalities and provide insight into the interplay of FI with factor H in glomerular disease.[11]

Diagnosis rests on clinical suspicion, comprehensive complement profiling, and confirmatory genetic testing of *CFI*, with novel assays such as a commercial C3c ELISA offering promising tools for screening complete FI deficiency.[3][5][8][9][10][17][18] Differential diagnosis includes other complement deficiencies, secondary hypocomplementemic states, and primary antibody deficiencies. Once diagnosed, management focuses on aggressive infection prevention via vaccination and antibiotic prophylaxis, prompt treatment of acute infections, careful monitoring and tailored management of renal and autoimmune complications, and family cascade testing.[5][7][9][12][13][14] Although no specific FI replacement or gene therapy exists yet, advances in complement therapeutics and gene delivery may eventually yield targeted treatments.

Prognosis is variable: some patients suffer life-threatening infections in early life or progress to end‑stage renal disease, while others have milder courses with sporadic infections or slowly progressive immune-mediated disease.[3][7][8][9][10][12][14] Early diagnosis and comprehensive preventive care appear to improve outcomes, underscoring the importance of awareness among clinicians.

As the case count grows through improved recognition and genomic technologies, complement factor I deficiency will continue to illuminate the dual roles of complement in host defense and immune-mediated injury. Future research priorities include systematic natural history studies, functional characterization of *CFI* variants, deeper mechanistic exploration of DEFICIT syndrome and C3G in FI deficiency, and evaluation of emerging complement-targeted therapies in this unique and instructive inborn error of immunity.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 2 |
| Resolved | 2 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| References weighed for topical relevance | 2 |
| On topic | 2 |
| Off topic | 0 |

All extracted references resolved successfully.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 10 |
| Resolved | 3 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 5 |
| Not in the configured ontologies | 2 |
| Terms whose name was checked | 3 |
| Terms named correctly | 2 |
| Terms named as a **different** term | 0 |
| Terms whose name is worth a second look | 1 |

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `HP:0002719` (2 mentions) - the report calls it "Recurrent upper respiratory tract infections", "Recurrent skin infections"; HP calls it **Recurrent infections**

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `HP:0002719` - called "Recurrent upper respiratory tract infections", "Recurrent skin infections"

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `OMIM:610984` (2 mentions)
- `ORPHA:200418` (4 mentions), reported as "immunodeficiency with factor I anomaly"

### Terms the ontology service could not be reached for

5 term(s) could not be checked because the ontology service was unreachable (a timeout, 5xx, 408 or 429), not because anything looks wrong with them. Re-run when the service is reachable -- the label cache resumes, so only the unresolved terms are retried:

- `HP:0005356` (5 mentions)
- `HP:0002028` (1 mention)
- `HP:0002710` (1 mention)
- `HP:0002718` (1 mention)
- `HP:0000010` (1 mention)

### Terms whose obsolescence could not be checked

1 term(s) resolved, so they exist, but the ontology service was unreachable for the deprecation check -- treat their obsolescence as unknown rather than clean, and re-run to confirm:

- `HP:0000403` (1 mention)

3 of 10 terms resolved to a current term; the rest could not be looked up either way.