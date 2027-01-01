---
provider: perplexity
model: sonar-deep-research
cached: false
start_time: '2026-12-21T06:53:18.553259'
end_time: '2026-12-21T06:59:13.471427'
duration_seconds: 354.92
template_file: templates/disease_pathophysiology_research.md
template_sha: f452f0a9c7e3536175154b9683c45663f686f283
template_variables:
  disease_name: MITF-Related Melanoma and Renal Cell Carcinoma Predisposition Syndrome
  mondo_id: MONDO:0013759
  category: Mendelian
  causal_genes: MITF
  omim_id: OMIM:614456
  synonyms: melanoma, cutaneous malignant, susceptibility to, type 8
provider_config:
  timeout: null
  max_retries: 3
  parameters:
    allowed_domains: []
    reasoning_effort: medium
    search_domain_filter: []
    return_citations: true
    temperature: 0.0
citation_count: 18
reference_validation:
  total_references: 0
  verified: 0
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  validator_version: 0.8.0
term_validation:
  total_terms: 3
  verified: 1
  not_found: 0
  obsolete: 0
  unverifiable: 0
  confabulation_rate: 0.0
  labels_checked: 1
  labels_matching: 1
  not_configured: 2
  not_configured_terms:
  - OMIM:614456
  - Orphanet:293822
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** MITF-Related Melanoma and Renal Cell Carcinoma Predisposition Syndrome
- **MONDO ID:** MONDO:0013759 (if available)
- **Causal gene(s):** MITF
- **OMIM:** OMIM:614456
- **Synonyms:** melanoma, cutaneous malignant, susceptibility to, type 8
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **MITF-Related Melanoma and Renal Cell Carcinoma Predisposition Syndrome** covering all of the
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

# MITF-Related Melanoma and Renal Cell Carcinoma Predisposition Syndrome

MITF-related melanoma and renal cell carcinoma predisposition syndrome is an inherited cancer susceptibility condition caused by germline variants in the **MITF** gene, most characteristically the gain-of-function missense variant p.E318K that impairs SUMOylation of the MITF transcription factor and alters its transcriptional program.[6][10][13][14][18] This syndrome, catalogued as MONDO:0013759 (MITF-related melanoma and renal cell carcinoma predisposition syndrome) and OMIM:614456 (melanoma, cutaneous malignant, susceptibility to, 8), is characterized by a moderate but clinically meaningful increase in risk of cutaneous melanoma, a probable increase in risk of renal cell carcinoma (especially papillary renal cell carcinoma), and possibly other malignancies, including pancreatic neoplasia and pheochromocytoma/paraganglioma.[2][8][9][10][14] The syndrome exhibits autosomal dominant inheritance of susceptibility with incomplete and variable penetrance, and many carriers remain unaffected, while others develop multiple primary melanomas or co-occurring melanoma and renal cancer, sometimes at relatively young adult ages.[2][6][10][13][14] At the molecular level, the E318K variant disrupts a critical SUMO consensus site, reduces MITF SUMOylation, augments binding to targets such as HIF1A, and enhances clonogenicity, migration, and invasion of melanocytic and renal cells, supporting a gain-of-function oncogenic mechanism rather than classical tumor suppressor loss-of-function.[6][14][17][18] Clinically, MITF testing is increasingly incorporated into multigene hereditary cancer panels, yet the magnitude of renal cancer risk and the optimal surveillance strategy for carriers remain areas of active debate, as underscored by a recent systematic review and position paper arguing that current evidence is sufficient to regard p.E318K as a moderate-penetrance melanoma allele, but only a possible and as yet not definitively quantified risk factor for renal cell carcinoma.[2][7][8][15]

## 1. Disease Information

### 1.1 Definition and clinical concept

MITF-related melanoma and renal cell carcinoma predisposition syndrome is defined as an inherited cancer-predisposing syndrome due to specific gain-of-function germline mutations in the *MITF* gene, conferring increased susceptibility to cutaneous melanoma and, in a proportion of carriers, renal cell carcinoma.[9][10][12][13][14] Pharos, MedGen, Orphanet and OMIM consistently describe the condition as a cancer predisposition entity centered on melanoma, with secondary involvement of renal cell carcinoma and possibly other malignancies.[4][9][10][12] The Pharos disease description summarizes that this syndrome is “an inherited cancer-predisposing syndrome due to a gain-of-function germline mutation in the MITF gene, associated with a higher incidence of amelanotic and nodular melanoma, multiple primary melanomas and increase in nevus number and size” and notes that it “may also predispose to co-occurring melanoma and renal cell carcinoma and to pancreatic cancer.”[9] In OMIM, the disorder is recorded under “melanoma, cutaneous malignant, susceptibility to, 8” and alternatively titled “melanoma and renal cell carcinoma, susceptibility to,” emphasizing the dual tumor spectrum.[10][12][13]

The syndrome belongs to the group of monogenic, Mendelian cancer predisposition conditions, but in contrast to high-penetrance tumor suppressor syndromes such as those caused by *CDKN2A* or *BRCA1*, *MITF* p.E318K confers a moderate increase in melanoma risk with incomplete penetrance and a relatively high background population frequency.[2][10][13][15] A systematic review of 11 case–control studies including 8,606 melanoma patients and 17,953 controls found that the p.E318K variant was detected in 2.1% of melanoma cases versus 0.8% of controls, corresponding to an odds ratio of 2.55 for melanoma overall, with higher risk among individuals with multiple primary melanomas.[2] Evidence for renal cancer risk is less consistent; the original Nature report by Bertolotto et al. identified a more than fivefold increased risk of developing melanoma, renal cell carcinoma, or both cancers in genetically enriched French cohorts, but subsequent larger, less selected series have produced more heterogeneous results.[6][7][8][14][18] As a result, contemporary expert consensus tends to regard the syndrome as clearly established for melanoma predisposition, and as a likely but still incompletely quantified susceptibility factor for renal cell carcinoma.

### 1.2 Identifiers, synonyms, and classification

Multiple authoritative databases converge on a coherent set of identifiers and synonyms for this disorder. MedGen lists the condition under the concept “melanoma, cutaneous malignant, susceptibility to, 8 (CMM8)” with the synonym “MELANOMA AND RENAL CELL CARCINOMA, SUSCEPTIBILITY TO,” and directly associates it with the *MITF* gene on chromosome 3p13.[12] OMIM similarly catalogues “MELANOMA, CUTANEOUS MALIGNANT, SUSCEPTIBILITY TO, 8; CMM8” under entry 614456 and notes that “a number sign (#) is used with this entry because of evidence that susceptibility … is conferred by variation in the MITF gene” located at 3p13.[10][13] Orphanet lists “MITF-related melanoma and renal cell carcinoma predisposition syndrome” as a rare hereditary cancer syndrome with Orphanet identifier 293822, and separately classifies *MITF* as a “major susceptibility factor in MITF-related melanoma and renal cell carcinoma predisposition syndrome,” as well as a major susceptibility factor in papillary renal cell carcinoma and familial melanoma.[4] Pharos uses the MONDO identifier MONDO:0013759 for “MITF-related melanoma and renal cell carcinoma predisposition syndrome” and notes equivalence to OMIM:614456 and Orphanet:293822.[9][12][16]

Thus, the principal disease-level ontology terms that can be unambiguously linked from the available sources are MONDO:0013759 (MITF-related melanoma and renal cell carcinoma predisposition syndrome), Orphanet:293822 (MITF-related melanoma and renal cell carcinoma predisposition syndrome), and OMIM:614456 (melanoma, cutaneous malignant, susceptibility to, 8).[4][9][10][12][16] The primary synonyms used in clinical and research contexts include “cutaneous malignant melanoma 8,” “melanoma and renal cell carcinoma susceptibility,” and “MITF-related melanoma and RCC predisposition syndrome.”[9][10][11][12] Within the broader landscape of melanoma susceptibility genes, MITF-related melanoma predisposition is one of several named subtypes of familial melanoma alongside entities associated with *CDKN2A*, *CDK4*, *TERT*, *POT1*, *MC1R*, and others, as summarized in the comparative OMIM table of melanoma susceptibility genes.[10]

In terms of nosology, the syndrome is best conceptualized as a hereditary cancer predisposition condition rather than a fully penetrant genetic disease with pathognomonic non-tumoral features. It belongs to the category of autosomal dominant, moderate-penetrance cancer susceptibility alleles, comparable in some respects to alleles in *MC1R* or low-penetrance variants in *TERT* and *POT1*, but distinct from the high-penetrance familial melanoma syndromes caused by *CDKN2A*.[2][10][13] Because the current understanding arises from aggregated genetic and clinical studies rather than any single electronic health record source, the information summarized here is derived predominantly from curated disease-level resources (OMIM, Orphanet, MedGen, Pharos), systematic reviews, primary case–control studies, case series, and molecular functional investigations.[2][4][6][8][9][10][12][13][14][15]

### 1.3 Evidence sources and data provenance

The characterization of MITF-related melanoma and RCC predisposition draws on several distinct types of evidence. First, early genetic linkage and sequencing studies in families with multiple melanoma cases or co-occurring melanoma and renal cell carcinoma identified the p.E318K variant as segregating with disease in some pedigrees and enriched among affected individuals compared with controls.[6][10][13][14][18] Second, multiple independent retrospective case–control studies have evaluated the frequency of p.E318K in large melanoma cohorts from different populations, demonstrating a consistent odds ratio in the range of 2–5 for melanoma susceptibility.[2][15] For example, in the meta-analysis by Ghiorzo and colleagues summarized in a recent systematic review, the pooled odds ratio for melanoma associated with p.E318K was 2.55 (95% confidence interval 1.90–3.43), and the association was particularly strong in individuals with multiple primary melanomas or high nevus counts.[2]

Third, the proposed association with renal cell carcinoma arises from both clinic-based case series and population-level testing cohorts. Bertolotto et al. reported that carriers of p.E318K in a French series enriched for familial cancer had a more than fivefold increased risk of developing melanoma, RCC, or both, and that individuals with both tumors had especially high carrier frequency.[6][10][14][18] Shuch and colleagues subsequently found p.E318K in 0.7% of 1,235 RCC patients referred for hereditary kidney cancer panel testing, suggesting that while the allele is present among kidney cancer patients, it may act as a mild susceptibility factor rather than a strong RCC gene.[8] A recent article in the Journal of Medical Genetics explicitly reviewed the accumulating data and concluded that “MITF c.952G>A is possibly a genetic risk factor for RCC” but that further evidence meeting clinical variant curation standards is required to definitively classify the RCC association.[7]

Fourth, functional studies in vitro provide mechanistic support. The Nature paper by Bertolotto et al. demonstrated that MiT-E318K severely impairs SUMOylation of MITF, increases binding to the HIF1A promoter, enhances transcription of HIF1A and of genes associated with cell growth and inflammation, and increases clonogenicity, migration, and invasion of melanocytic and renal carcinoma cells.[6][14][17][18] Additional functional work in renal cell carcinoma cell lines and papillary RCC tumors from a proband with germline p.E318K corroborates that downstream MiT/TFE targets such as GPNMB and MLANA are dysregulated and may serve as biomarkers.[1][3][8]

Finally, curated databases such as ClinVar and OMIM synthesize these lines of evidence to classify p.E318K as a pathogenic or likely pathogenic allele for hereditary cancer-predisposing syndrome, emphasizing the robust melanoma association and a likely increased risk of renal cell carcinoma.[10][13][15] ClinVar notes that “this alteration is enriched in renal cell carcinoma cohorts and confers up to a 5-fold risk for RCC; however, sample sizes from these studies were small and accurate risks are still being refined,” and classifies the variant as pathogenic for hereditary cancer predisposition.[15]

## 2. Etiology

### 2.1 Primary causal factor: germline MITF variants

The primary causal factor in MITF-related melanoma and RCC predisposition syndrome is the presence of a germline pathogenic or likely pathogenic variant in *MITF*, most commonly the missense substitution p.E318K (c.952G>A in transcript NM_000248.3 for isoform MITF-M), which alters a conserved glutamic acid in a SUMOylation consensus motif.[6][10][13][14][15][18] OMIM notes that “Bertolotto et al. (2011) identified a c.952G-A transition … resulting in a glu-to-lys substitution at codon 318 (E318K)” and that this missense mutation “occurred at a significantly higher frequency in genetically enriched patients affected with melanoma, renal cell carcinoma, or both cancers when compared with controls.”[10][13][14][18] The variant is located within the small ubiquitin-like modifier (SUMO) consensus site \(\Psi K X E\), and biochemical analyses show that E318K “severely impaired SUMOylation of MITF.”[6][14][18]

ClinVar’s expert summary for the variant, referenced under multiple transcript-specific HGVS designations including NM_000248.3:c.952G>A (p.Glu318Lys), underscores that “multiple case-control studies have shown that this variant is associated with an increased risk of melanoma (OR = 2–5)” and that “this variant is associated with an increased risk of renal cell carcinoma (OR = 5.19, CI: 1.37–16.87),” citing the original Nature report and subsequent epidemiologic work.[14][15] On this basis, ClinVar labels p.E318K as a pathogenic mutation for hereditary cancer-predisposing syndrome.[15] Orphanet likewise lists *MITF* as a “major susceptibility factor” in “MITF-related melanoma and renal cell carcinoma predisposition syndrome” and in papillary renal cell carcinoma, reflecting that the same variant contributes to both conditions.[4]

Other *MITF* variants have been reported in association with melanoma susceptibility, including rare splice-site or missense variants, but none have reproducibly shown an effect on cancer risk comparable to p.E318K.[2][13][16] The systematic review by Dalmasso et al. identified no other *MITF* germline variant with consistent evidence of increased cancer risk across available studies, and concluded that “the contribution of other MITF variants to cancer risk remains unsubstantiated.”[2] By contrast, a distinct group of *MITF* mutations—including truncating, missense, and regulatory variants—cause congenital pigmentary and auditory disorders such as Waardenburg syndrome type 2A, Tietz albinism-deafness syndrome, and COMMAD syndrome, but these conditions are not primarily cancer predisposition syndromes and are mechanistically characterized by partial or complete loss of MITF function.[13] Thus, within the cancer predisposition context, p.E318K is the canonical etiologic allele.

### 2.2 Genetic risk: melanoma

Multiple epidemiologic studies and pooled analyses have quantified the increased melanoma risk conferred by germline *MITF* p.E318K. The systematic review and meta-analysis by Dalmasso et al. synthesized data from 11 retrospective case–control studies, totaling 8,606 melanoma patients and 17,953 controls.[2] Across these cohorts, the E318K variant was detected in 2.1% of melanoma patients and 0.8% of controls, yielding a pooled odds ratio of 2.55 (95% CI 1.90–3.43), which the authors interpreted as support for classifying E318K as a moderate-penetrance melanoma susceptibility allele.[2] The association was stronger among individuals with multiple primary melanomas, where the risk “nearly doubles” relative to single-primary melanoma patients, and among those with a high nevus burden.[2] OMIM similarly summarizes that E318K “greatly increases the risk of malignant melanoma and/or renal cell carcinoma in carriers” and that it is “significantly associated with melanoma in a large Australian case–control sample.”[10][13]

ClinVar and other curated resources report that across multiple independent case–control studies, the odds ratio for melanoma in E318K carriers ranges between 2 and 5, depending on the degree of case enrichment for familial or multiple primary melanoma.[15] For instance, in one French series enriched for familial or early-onset melanoma and/or renal cancer, Bertolotto et al. found that the carrier frequency of p.E318K was 2.8% among melanoma-only cases (17 of 603) and 0.6% among 1,659 controls, indicating an increased risk of melanoma with an odds ratio of 4.78 (95% CI 2.05–11.75).[7][14][18] In the subgroup with both melanoma and RCC, the carrier frequency rose to 8.1% (5 of 62), corresponding to an odds ratio of 14.46 (95% CI 3.74–48.04) compared to controls, although this estimate is imprecise due to small numbers.[7][10][13][14][18]

Importantly, the absolute penetrance of melanoma in E318K carriers is lower than that seen in carriers of high-penetrance melanoma genes such as *CDKN2A*, and many individuals with the variant remain melanoma-free throughout life.[2][10][13] The melanoma risk appears to be modified by common pigmentation and nevus-associated loci, ultraviolet (UV) exposure, and possibly other genetic and environmental factors, consistent with the classification of E318K as a moderate-penetrance susceptibility allele rather than a deterministic mutation.[2] The elevated risk for multiple primary melanomas and for amelanotic or nodular histologic subtypes, as noted in Pharos and other sources, suggests that the clinical expression of melanoma in E318K carriers may be skewed towards more aggressive or diagnostically challenging presentations.[9]

### 2.3 Genetic risk: renal cell carcinoma and other cancers

The evidence linking *MITF* p.E318K to renal cell carcinoma (RCC) risk is more heterogeneous and remains under active discussion. The original Nature study noted an enrichment of E318K among patients with RCC or with both melanoma and RCC, reporting that Mi-E318K carriers had a “higher than fivefold increased risk of developing melanoma, RCC or both cancers” in genetically enriched French cohorts.[6][10][14][18] In that report, 3% of patients with RCC alone (5 of 164), 2.8% of melanoma-only patients (17 of 603), and 8% of patients with both melanoma and RCC (5 of 62) carried E318K, compared with 0.6% (10 of 1,659) of controls.[7][14][18] These frequencies yielded an odds ratio of 5.19 (95% CI 1.37–16.87) for RCC alone, and 14.46 for combined melanoma and RCC, though the confidence intervals were wide.[7][10][14][18]

Subsequent studies have produced mixed findings. In a large clinical testing cohort of 1,235 RCC patients undergoing a multigene panel for hereditary kidney cancer, Shuch et al. detected germline *MITF* p.E318K in 0.7% of patients (9 of 1,235), suggesting that while the variant is present among RCC patients at slightly elevated frequency, it is not a major high-penetrance RCC gene on par with *VHL*, *FH*, or *FLCN*.[8] A review of MiT/TFE family RCCs concluded that “this evidence suggests that MITF p.E318K is not a strong oncogene, but rather a mild susceptibility allele.”[8] A systematic review by Dalmasso et al. described the non-melanoma cancer evidence as “limited and heterogeneous,” noting that “a single study reported increased renal cancer risk (OR 7.64), whereas larger cohorts failed to replicate this finding,” and that an association with pheochromocytoma/paraganglioma was observed in one report but lacked independent confirmation.[2]

Reflecting this uncertainty, an article in Journal of Medical Genetics posed the question “Is renal cell carcinoma associated with MITF c.952G>A (p.E318K)?” and after collating available case–control, panel testing, and functional data, concluded that “MITF c.952G>A is possibly a genetic risk factor for RCC” but that “further evidence that meets the standard for inclusion in clinical variant curation is required to classify this variant” definitively.[7] ClinVar’s summary acknowledges that E318K “is enriched in renal cell carcinoma cohorts and confers up to a 5-fold risk for RCC; however, sample sizes from these studies were small and accurate risks are still being refined,” indicating that while RCC risk is likely elevated, its magnitude remains imprecisely estimated.[15]

In addition to melanoma and RCC, several reports and database summaries suggest possible associations of E318K with other tumors. Pharos notes that the syndrome “may also predispose to … pancreatic cancer,” although this is based on limited case reports and has not been systematically quantified.[9] Dalmasso et al. mention an observed association with pheochromocytoma/paraganglioma (OR 3.19) in one study, but emphasize that this too lacks replication in independent cohorts.[2] A case series of 10 individuals with germline E318K reported a diverse range of malignancies among carriers and their relatives, including breast, cervical, colon, ovarian/fallopian tube cancers and one melanoma, raising the possibility of broader cancer susceptibility but also illustrating the difficulty of separating true associations from background population cancers in small series.[5] Overall, current evidence robustly supports increased melanoma risk, suggests a real but modest increase in RCC risk, and leaves associations with other cancer types as speculative pending further data.

### 2.4 Environmental and lifestyle risk factors

While the defining etiologic feature of this syndrome is a germline *MITF* variant, environmental and lifestyle factors known to influence melanoma and RCC risk in the general population almost certainly modulate risk in carriers, although direct gene–environment interaction studies are sparse. For melanoma, established environmental risk factors include intermittent high-intensity UV exposure, history of sunburns, use of tanning beds, residence in high UV index regions, and immunosuppression.[2] Many E318K carriers identified in case–control series come from fair-skinned populations with significant UV exposure, such as Australia and southern Europe, and often display high nevus counts or atypical nevi, which themselves are risk markers that reflect cumulative sun damage and inherited pigmentation traits.[2][9][10] The meta-analysis by Dalmasso et al. found that the association between E318K and melanoma risk was especially pronounced in individuals with multiple primary melanomas and high nevus burden, suggesting interaction between the MITF variant and other pigmentation/nevus loci and environmental UV exposure in shaping risk.[2]

For RCC, general population risk factors include cigarette smoking, obesity, hypertension, certain occupational exposures (such as trichloroethylene), and, in some contexts, chronic kidney disease and analgesic overuse. These factors have not been systematically studied in MITF E318K carriers specifically, but given that MiT/TFE pathway activation interacts with hypoxia and metabolic pathways in renal tubular cells, it is plausible that metabolic and vascular comorbidities associated with obesity and hypertension could intersect with MITF-driven transcriptional dysregulation in the kidney.[8] Nonetheless, existing RCC case series of E318K carriers have been too small to draw reliable conclusions about gene–environment interaction, and their clinical descriptions have not consistently reported detailed environmental exposures.[1][3][7][8]

### 2.5 Protective factors and gene–environment interactions

There are currently no known genetic variants that clearly protect against the effects of *MITF* p.E318K in terms of melanoma or RCC risk, although common polymorphisms in pigmentation genes such as *MC1R*, *TYR*, and *ASIP* likely modulate baseline melanoma susceptibility in carriers in the same way they do in the general population.[2][10] It is conceivable that variants which reduce melanin synthesis but promote DNA repair could alter melanoma risk in complex ways, but such interactions have not been systematically investigated in the E318K context. Similarly, no pharmacologic or dietary factor has been shown to specifically mitigate the cancer risk conferred by E318K, beyond general melanoma prevention measures such as consistent use of broad-spectrum sunscreen, sun-protective clothing, and avoidance of tanning beds, which are recommended for all high-risk individuals regardless of genotype.

Nevertheless, gene–environment interactions are strongly implied by the observation that the magnitude of melanoma risk associated with E318K is higher in populations or subgroups with high UV exposure and high nevus counts.[2][9] Furthermore, the incomplete penetrance of the variant, with many carriers remaining cancer-free, indicates that environmental exposures, stochastic events, and polygenic background all contribute to whether and when melanoma or RCC emerge.[2][10][13][15] In laboratory models, hypoxia and nutrient stress alter MiT/TFE activity, including MITF, suggesting that tissue microenvironment and systemic metabolic status could influence the pathogenic consequences of E318K, particularly in the kidney where HIF1A and VHL pathways play central roles in tumorigenesis.[6][8][14][18] However, detailed quantitative studies of such interactions in human carriers are lacking, and current clinical recommendations focus on mitigating general melanoma and RCC risk factors rather than on any E318K-specific environmental modifiers.

## 3. Phenotypes

### 3.1 Overview of phenotypic spectrum

The phenotypic spectrum of MITF-related melanoma and RCC predisposition syndrome is dominated by malignancies, chiefly cutaneous melanoma and renal cell carcinoma, without a characteristic non-tumoral physical, cognitive, or metabolic phenotype in unaffected carriers. Unlike other *MITF* disorders such as Waardenburg syndrome type 2A or Tietz syndrome, which feature pigmentary abnormalities and sensorineural hearing loss, E318K carriers typically have normal development, pigmentation, and hearing, and are clinically indistinguishable from the general population until or unless cancer develops.[9][10][13] Pharos notes that the syndrome is “associated with a higher incidence of amelanotic and nodular melanoma, multiple primary melanomas and increase in nevus number and size,” implying that when melanoma does occur, it may present with certain histopathologic and phenotypic features.[9] OMIM similarly highlights an increased risk of malignant melanoma and/or RCC, particularly when both tumors co-occur.[10][13]

In terms of age of onset, most reported melanomas and renal cancers in E318K carriers are adult-onset, often in midlife or later, with some cases presenting in the fourth decade but many arising in the fifth to seventh decades.[6][10][14][18] Severity and progression of the cancers appear to be similar to their sporadic counterparts, though data are limited. Case series and registry analyses suggest that melanoma in E318K carriers may be more frequently multiple, amelanotic, or nodular, but these observations may be biased by ascertainment in high-risk clinics and need confirmation.[2][5][9] Renal cell carcinomas in carriers have been reported across histologic subtypes but recently have been particularly associated with bilateral, multifocal type 1 papillary RCC in at least one well-characterized family.[1][3][8] The quality-of-life impact is therefore primarily determined by the burden and aggressiveness of these cancers and by the psychological and logistical consequences of enhanced surveillance, rather than by chronic non-malignant manifestations of the syndrome.

### 3.2 Cutaneous melanoma phenotype

Cutaneous melanoma is the hallmark tumor of this syndrome, and carriers of *MITF* p.E318K exhibit a two- to fivefold increased risk of developing melanoma compared with non-carriers.[2][10][13][15] In the meta-analysis by Dalmasso et al., E318K carriers showed an odds ratio of 2.55 for melanoma overall, with an even higher risk among individuals with multiple primary melanomas, consistent with the observation that E318K is overrepresented in patients who develop more than one melanoma over their lifetime.[2] OMIM highlights that among individuals with both melanoma and RCC, the prevalence of E318K is greatly increased, and that Yokoyama et al. independently identified E318K in familial and sporadic melanoma cases, further solidifying its role as a melanoma susceptibility allele.[10][13][14][18]

Phenotypically, melanoma in E318K carriers often displays features that can complicate clinical recognition. Pharos states that the syndrome is associated with “a higher incidence of amelanotic and nodular melanoma,” meaning that lesions may be less pigmented and more exophytic than typical superficial spreading melanomas, potentially delaying diagnosis.[9] Several case–control studies have reported that E318K carriers have a high nevus count and may have larger or atypical nevi, which are themselves phenotypic risk markers for melanoma.[2] The melanomas are usually cutaneous, although mucosal and acral lentiginous subtypes have not been systematically assessed in this context. Histopathologically, the tumors in carriers do not appear to have a consistent, distinctive pattern beyond the reported frequency of nodular growth and occasional amelanotic presentation, and standard AJCC staging criteria apply.

The age of onset of melanoma in E318K carriers overlaps with that of sporadic melanoma, most commonly in adulthood. In the familial cohorts studied by Yokoyama and colleagues and by Bertolotto et al., some carriers developed melanoma in their 30s or 40s, but many presented later, in their 50s or 60s, illustrating incomplete penetrance and age-dependent risk.[10][13][14][18] Symptom severity varies with stage at diagnosis, ranging from in situ lesions amenable to complete surgical excision and cure to advanced, metastatic disease requiring systemic therapy. Quality-of-life impact is determined by the number and severity of melanomas, the treatments employed (including surgery, immunotherapy, or targeted therapy), and the psychosocial burden of living with a hereditary cancer risk. Although no formal quality-of-life studies specific to E318K carriers have been published, general melanoma survivor data indicate that recurrence anxiety, body image concerns, and chronic immunotherapy-related adverse effects can significantly affect well-being.

From a phenotypic ontology perspective, core melanoma-related clinical features in this syndrome would map onto standard melanoma HPO terms such as “malignant melanoma,” “multiple primary melanomas,” “amelanotic melanoma,” and “nodular melanoma,” but precise Human Phenotype Ontology identifiers cannot be provided here because they are not explicitly listed in the sources at hand. Nevertheless, it is reasonable to state that the phenotype involves adult-onset, variably pigmented, sometimes multiple cutaneous melanomas with variable severity and progression, influenced by UV exposure and polygenic background.[2][9][10][13]

### 3.3 Renal cell carcinoma phenotype

Renal cell carcinoma is the second key tumor associated with *MITF* p.E318K, although its penetrance in carriers is lower and its association more contested than that of melanoma.[2][6][7][8][14][18] The original Nature report observed that E318K carriers in a French genetically enriched cohort had a 3% carrier frequency among RCC patients compared to 0.6% in controls, corresponding to a significantly increased RCC risk, and that the variant was particularly enriched among individuals with both melanoma and RCC.[6][7][10][14][18] Subsequent work, including panel testing cohorts and registry studies, detected E318K in a minority of RCC patients and suggested that it acts as a mild susceptibility allele rather than a high-penetrance RCC gene.[8][15]

Clinically, RCC in E318K carriers appears to be heterogeneous in histology but may preferentially involve papillary type 1 tumors in at least a subset of families. A detailed case report and molecular characterization by Shuch and colleagues described a proband with germline p.E318K who presented with bilateral, multifocal type 1 papillary RCC in the setting of a family history of RCC but no melanoma.[1][3] In this family, germline genomic analysis identified the MITF p.E318K variant in the proband, and all available tumors carried the variant and exhibited somatic amplification of chromosomes 7 and 17, which are hallmarks of type 1 papillary RCC.[1][3] The authors concluded that “association of the pathogenic MITF variant with bilateral and multifocal type 1 papillary RCC in this family supports its role as a risk allele for the development of RCC and emphasizes the importance of screening for MITF variants irrelevant of the RCC histologic subtype.”[3] Interestingly, the proband had no personal or family history of melanoma, illustrating that RCC can be the sole or predominant tumor manifestation in some carriers.[1][3]

Pathologically, the papillary RCCs in this proband showed increased nuclear staining for MITF protein, consistent with an activated transcription factor, and transcriptomic analyses revealed upregulation of MITF targets such as GPNMB and MLANA, which are typically melanocytic markers.[1][3][8] The tumors also displayed altered expression of genes associated with tumorigenesis and potential biomarkers, and the investigators noted that GPNMB expression may serve as a biomarker of MITF-associated RCC.[1][3][8] Age of onset in this proband was in adulthood, and the tumors were bilateral and multifocal, raising considerations about nephron-sparing surgical approaches and surveillance of residual renal tissue.

Across larger RCC cohorts, histologic data on tumors arising in E318K carriers are limited, but the MiT/TFE RCC review notes that germline MITF p.E318K-associated RCCs may include papillary and possibly other subtypes, and that they should be distinguished from translocation RCCs driven by somatic TFE3 or TFEB gene fusions.[8] Symptomatically, RCC in carriers is similar to sporadic RCC, often asymptomatic until larger masses are detected incidentally on imaging or present with hematuria, flank pain, or systemic paraneoplastic symptoms. The impact on quality of life depends on tumor stage, need for partial or radical nephrectomy, and the occurrence of metastatic disease; as with melanoma, no dedicated quality-of-life studies in E318K carriers exist, but general RCC survivorship literature applies.

### 3.4 Other tumor phenotypes

A variety of other malignancies have been reported in individual E318K carriers and their relatives, but causal associations remain uncertain and, in many cases, are probably coincidental given background cancer incidence. A case series by Scaini et al. described ten individuals harboring germline E318K and noted that six of these carriers developed at least one malignancy: four had breast cancer, one had cervical cancer, one colon cancer, one melanoma, and one ovarian/fallopian tube cancer.[5] Among the probands and their relatives across this series, breast cancer was the most frequent malignancy, accounting for 13 of 60 recorded cancers (21.7%).[5] The authors emphasized the “significant phenotypic heterogeneity” among carriers and suggested that other genetic or environmental risk factors likely modulate the expression of cancers in E318K-positive families.[5] They also highlighted that, interestingly, only one melanoma and no renal cancers were observed in their cohort, in contrast to earlier reports, underscoring variability and the possibility of ascertainment biases.[5]

The systematic review by Dalmasso et al. mentioned a reported association between E318K and pheochromocytoma/paraganglioma, with an odds ratio of 3.19 in one study, but stressed that this finding lacks independent confirmation.[2] Pharos notes that the syndrome “may also predispose to … pancreatic cancer,” although it does not provide specific quantitative data or references, suggesting that this is based on occasional case reports rather than robust epidemiologic evidence.[9] Given the broad expression of MITF in melanocytes, retinal pigment epithelium, osteoclasts, and other cell types, it is biologically plausible that gain-of-function variants might contribute to oncogenesis in multiple tissues under certain conditions, but currently only melanoma and RCC have sufficiently strong data to be regarded as core phenotype components.[2][8][9][10][13]

### 3.5 Quality-of-life impact and functional outcomes

Because MITF-related melanoma and RCC predisposition syndrome has no characteristic non-malignant physical or neurocognitive manifestations, its primary impact on quality of life stems from three domains: psychological effects of living with a hereditary cancer risk; the burden of surveillance, biopsies, and imaging; and the consequences of melanoma and RCC treatment. Carriers who are informed of their genetic status may experience anxiety about developing cancer, concern for their relatives’ risks, and the stress of regular dermatologic examinations and periodic renal imaging. These psychosocial dimensions are analogous to those in other hereditary cancer syndromes such as Lynch syndrome or BRCA-related breast and ovarian cancer susceptibility, although specific studies in MITF carriers have not been reported.

When melanoma develops, patients may undergo wide local excisions, sentinel lymph node biopsies, lymphadenectomy, and, in advanced cases, systemic therapies including immune checkpoint inhibitors (such as anti-PD-1 or anti-CTLA-4 antibodies) and targeted therapies for BRAF-mutant tumors. These treatments can cause chronic fatigue, endocrine dysfunction, dermatologic toxicities, and other immune-related adverse events, which may affect daily functioning and health-related quality of life. Similarly, RCC treatment often involves partial or radical nephrectomy with potential impacts on renal function, as well as systemic therapies such as tyrosine kinase inhibitors or immune checkpoint blockade in metastatic disease. Bilateral or multifocal renal tumors, as seen in the E318K-associated papillary RCC case, pose additional challenges for preserving renal parenchyma and can result in chronic kidney disease with attendant quality-of-life implications.[1][3][8]

Although standardized quality-of-life instruments such as EQ-5D or SF-36 have not yet been applied specifically to MITF E318K carriers in published research, extrapolation from melanoma and RCC survivorship studies suggests that many individuals will experience some degree of long-term psychosocial and physical morbidity related to cancer and its treatment. Conversely, unaffected carriers who adhere to surveillance protocols may benefit from earlier cancer detection and less aggressive therapy, potentially mitigating morbidity compared with sporadic cases detected at later stages.

## 4. Genetic and Molecular Information

### 4.1 The MITF gene: structure, location, and function

The *MITF* gene encodes the microphthalmia-associated transcription factor, a basic helix–loop–helix leucine zipper (bHLH-Zip) transcription factor that plays a central role in the development, survival, and function of melanocytes and several other cell types.[4][10][13][17] Orphanet notes that *MITF* is a “gene with protein product” located on chromosome 3p13 and has been implicated as a major susceptibility factor in multiple conditions, including MITF-related melanoma and RCC predisposition syndrome, papillary renal cell carcinoma, familial melanoma, and pigmentary disorders.[4] OMIM provides that *MITF* resides at 3p13 and that variation in this gene underlies cutaneous malignant melanoma susceptibility 8, Waardenburg syndrome type 2A, Tietz albinism-deafness syndrome, and COMMAD syndrome, reflecting its pleiotropic functions in melanocyte and neural crest biology.[10][13]

MITF exists in several isoforms produced by alternative promoters and splicing, with MITF-M being the melanocyte-specific isoform predominantly expressed in melanocytes and melanoma cells.[13][17] As a transcription factor, MITF binds E-box sequences in the promoters of target genes and regulates a wide network of genes involved in pigmentation (such as TYR, TYRP1, DCT), cell cycle regulation, survival, and differentiation.[17] In melanocytes, MITF integrates signals from pathways including MAPK (via BRAF), WNT/β-catenin, and cAMP/CREB to control proliferation and differentiation, and acts as a lineage-specific oncogene in melanoma by sustaining survival and proliferation under oncogenic stress.[17] Beyond melanocytes, MITF is also expressed in osteoclasts, mast cells, and retinal pigment epithelium, where it regulates lysosome biogenesis and other lineage-specific programs, overlapping functionally with other MiT/TFE transcription factors such as TFE3 and TFEB.[8][17]

Post-translational modifications, particularly phosphorylation and SUMOylation, fine-tune MITF activity. The E318 residue mutated in p.E318K lies within a SUMOylation consensus motif (\(\Psi K X E\)) centered on lysine 316, and SUMOylation at this site normally represses MITF’s transcriptional activity on certain target genes.[6][14][17][18] Disruption of this motif by the E318K substitution markedly reduces SUMOylation at K316 and alters the transcriptional output of MITF, with downstream consequences for cell proliferation and survival in melanocytes and renal cells.[6][14][17][18]

### 4.2 Pathogenic variants underlying this syndrome

The canonical pathogenic variant associated with MITF-related melanoma and RCC predisposition is the germline missense substitution p.E318K, corresponding to c.952G>A in the melanocyte-specific MITF-M transcript (NM_000248.3).[6][10][13][14][15][18] OMIM and ClinVar both highlight this variant as the primary etiologic allele for CMM8 and for hereditary cancer predisposition, respectively.[10][13][15] The nature article by Bertolotto et al. described E318K as a “SUMOylation-defective MITF germline mutation” that is enriched among patients with melanoma, RCC, or both and confers a more than fivefold increased risk of developing these cancers in genetically enriched cohorts.[6][14][18] ClinVar summarizes that p.E318K is “enriched in renal cell carcinoma cohorts and confers up to a 5-fold risk for RCC” and that melanoma odds ratios in carriers range from 2 to 5 across studies.[15]

Molecularly, codon 318 is located immediately adjacent to lysine 316, which is the acceptor lysine within the SUMO consensus motif. Bertolotto et al. demonstrated that E318K “severely impaired SUMOylation of MITF,” altered its interaction with co-regulators, and enhanced its binding to and activation of the HIF1A promoter, thereby linking the MITF mutation to hypoxia-inducible factor signaling that is central to kidney cancer biology.[6][14][18] Transcriptome analyses of melanoma and RCC cell lines transfected with either wild-type or E318K MITF revealed “an increase in transcripts of genes associated with cell growth, proliferation, and inflammation,” indicating a broad rewiring of the transcriptional program.[17][18] Functionally, the mutant protein “enhanced melanocytic and renal cell clonogenicity, migration and invasion,” consistent with a gain-of-function, oncogenic role.[6][14][17][18]

Other *MITF* germline variants have been recorded in ClinVar and OMIM in association with melanoma susceptibility, but their contribution to cancer risk is less certain. For example, ClinVar lists a splice donor variant NM_001354604.2:c.1031+1G>A as associated with “melanoma, cutaneous malignant, susceptibility to, 8” and hereditary cancer predisposition, but the submission notes multiple conditions and cites literature primarily focused on pigmentary or auditory phenotypes.[16] The systematic review by Dalmasso et al. concluded that “no other MITF variants demonstrated significant cancer risk” beyond E318K, emphasizing that current evidence does not support a major role for other alleles in melanoma or RCC predisposition.[2] Therefore, for the purposes of this syndrome, p.E318K is the principal pathogenic variant, and other reported *MITF* variants should be regarded as variants of uncertain significance or as causal for non-cancer phenotypes unless and until robust case–control and functional data emerge.

### 4.3 Variant classification, allele frequency, and penetrance

Based on ACMG/AMP criteria as applied by clinical laboratories and curated databases, *MITF* p.E318K is classified as a pathogenic or likely pathogenic variant with respect to hereditary cancer predisposition, specifically melanoma and probably RCC.[10][13][15] ClinVar’s expert-reviewed entry cites multiple functional studies demonstrating impact on protein function (every criterion for PS3), multiple case–control studies showing enrichment in affected individuals (PS4), its location in a critical functional domain (PM1), low general population frequency (PM2), and segregation data in families (PP1), among other lines of evidence, to support pathogenic classification.[15]

Allele frequency estimates for p.E318K in the general population derive from control cohorts in case–control studies and from population databases such as gnomAD, although the specific gnomAD frequencies are not provided in the sources at hand. In the French control group analyzed by Bertolotto et al., the carrier frequency was 0.6% (10 of 1,659 controls).[7][14][18] In the meta-analysis across diverse populations, the frequency among controls was 0.8%.[2] These values indicate that E318K is a relatively rare but not extremely rare allele in European-derived populations, consistent with its classification as a moderate-penetrance cancer susceptibility variant rather than a very rare high-penetrance mutation.

Penetrance for melanoma and RCC in E318K carriers is incomplete and age-dependent. Many carriers identified in genetic testing or case–control studies do not develop melanoma or RCC, whereas others develop one or multiple melanomas, RCC, or both.[2][6][10][13][14][15] In familial cohorts, the variant does not always co-segregate perfectly with melanoma, as noted by Bertolotto et al., who reported that E318K did not co-segregate in all affected individuals in the studied families, and linkage analysis suggested it as an “intermediate risk variant” rather than a fully penetrant mutation.[8] Dalmasso et al. interpret the data as supporting E318K as a “moderate-penetrance allele associated with an increased susceptibility to melanoma, particularly for multiple primary melanomas and a high nevus burden,” while leaving RCC risk more loosely defined.[2] Precise age-specific cumulative risk estimates (penetrance curves) for melanoma or RCC in E318K carriers have not yet been firmly established and represent an important knowledge gap for clinical counseling.

### 4.4 Somatic versus germline MITF alterations

In the context of this syndrome, *MITF* p.E318K is a germline alteration present in all cells of the body and conferring inherited cancer susceptibility. Somatic alterations of MITF have also been described in melanoma and other cancers, including amplifications and overexpression, but these are not the focus of the hereditary syndrome.[17] The MiT/TFE family of transcription factors (MITF, TFE3, TFEB, TFEC) is involved in a group of renal cell carcinomas characterized by chromosomal translocations involving TFE3 or TFEB, which lead to oncogenic fusion proteins and overactivity of MiT/TFE pathways.[8] These translocation RCCs are mechanistically and clinically distinct from the germline MITF p.E318K-associated RCCs, which lack such translocations but display elevated MITF activity due to the SUMOylation-defective variant.[1][3][8]

In the papillary type 1 RCCs from the E318K proband described by Shuch et al., the tumors carried the germline MITF variant, somatic amplification of chromosomes 7 and 17, and upregulation of MITF downstream targets such as GPNMB, but no somatic *MITF* mutations or MiT/TFE fusions were reported.[1][3][8] This underscores that the oncogenic driver in these tumors is the germline gain-of-function mutation rather than acquired somatic alterations in MITF itself. In melanoma, somatic MITF amplification and overexpression can cooperate with BRAF or NRAS mutations, and E318K may further enhance MITF’s oncogenic activity in such contexts, but the germline syndrome remains defined by the inherited mutation.[6][14][17][18]

### 4.5 Other MITF-related genetic disorders

It is important to distinguish MITF-related melanoma and RCC predisposition syndrome from other Mendelian disorders caused by *MITF* mutations. OMIM lists several distinct phenotypes associated with *MITF* variation, including Waardenburg syndrome type 2A (WS2A), Tietz albinism-deafness syndrome, and COMMAD syndrome (an acronym for coloboma, osteopetrosis, microphthalmia, macrocephaly, albinism, and deafness).[13] These disorders are characterized primarily by pigmentary abnormalities (such as hypopigmented skin and hair, iris heterochromia), sensorineural hearing loss, ocular malformations, and skeletal defects, and are caused by loss-of-function variants in *MITF* that impair its role in melanocyte and neural crest cell development.[13] They typically exhibit autosomal dominant or recessive inheritance with high penetrance for developmental phenotypes, in contrast to the moderate-penetrance cancer susceptibility of p.E318K.

The coexistence of these very different phenotypes underscores the pleiotropy of MITF and the importance of variant-specific functional consequences. Whereas loss-of-function and certain dominant-negative mutations produce developmental syndromes with pigmentary and auditory defects, the E318K variant produces a gain-of-function change in MITF’s transcriptional activity that increases cancer risk without overt developmental abnormalities.[6][10][13][14][17][18] Clinically, this means that the presence of normal pigmentation and hearing does not exclude the possibility of carrying E318K, and conversely that patients with Waardenburg or Tietz syndromes are not necessarily at increased melanoma or RCC risk unless they also harbor E318K or a similar gain-of-function variant.

## 5. Environmental Information

### 5.1 Environmental factors relevant to melanoma in MITF carriers

Although germline MITF p.E318K is the key genetic determinant in this syndrome, melanoma risk in carriers is modulated by environmental exposures, particularly ultraviolet radiation. UV exposure is the strongest environmental risk factor for cutaneous melanoma in the general population, and its influence is likely similar or even amplified in genetically susceptible individuals. Case–control studies underlying the systematic review by Dalmasso et al. included predominantly fair-skinned individuals from Australia and Europe, populations characterized by high ambient UV exposure and high melanoma incidence.[2] High nevus counts and large or atypical nevi, which are phenotypic markers of both genetic predisposition and cumulative sun damage, were more prevalent in E318K carriers, suggesting that UV exposure and constitutional pigmentation factors intersect with the MITF variant to shape melanoma risk.[2][9]

Indoor tanning, intermittent intense sun exposure (such as recreational sunbathing), childhood sunburns, and residence at lower latitudes are all well-established melanoma risk factors, and it is reasonable to assume that carriers of E318K should be particularly counseled to avoid such exposures. Although no study has stratified melanoma risk by UV exposure levels specifically within E318K carriers, the synergy observed between high nevus burden and E318K in the meta-analysis implies a gene–environment–phenotype interaction in which UV exposure, common pigmentation gene variants, and MITF p.E318K jointly influence melanocyte behavior and malignant transformation.[2] Therefore, rigorous sun protection strategies are an important component of risk management in this syndrome.

### 5.2 Environmental and lifestyle factors relevant to RCC in MITF carriers

For renal cell carcinoma, environmental and lifestyle risk factors include cigarette smoking, obesity, hypertension, occupational exposures to certain chlorinated solvents, and possibly dietary factors. These risk factors have been defined in large population-based studies but have not been rigorously evaluated in the subset of RCC patients with germline E318K.[8] In the MiT/TFE RCC review, Shuch and colleagues noted that germline MITF p.E318K was present in 0.7% of RCC patients undergoing renal cancer gene panel testing, but did not report detailed environmental exposures or lifestyle factors for these individuals.[8] The bilateral, multifocal papillary RCC proband with germline E318K reported by the same group likewise was presented without extensive environmental history.[1][3]

However, given that E318K acts by augmenting MITF’s transcriptional output and HIF1A signaling, it is conceivable that systemic metabolic or hypoxic stresses associated with obesity, smoking, or renal ischemia could influence the proliferative advantage of E318K-expressing renal tubular epithelial cells. The VHL/HIF axis is central to RCC pathogenesis, particularly in clear cell RCC, and MITF’s ability to stimulate HIF1A transcription suggests mechanistic overlap between genetic and environmental factors that promote hypoxia signaling.[6][8][14][18] Nonetheless, in the absence of direct empirical data, current clinical recommendations for E318K carriers focus on general RCC risk reduction strategies—avoidance of smoking, weight control, management of hypertension—rather than on any specific environmental cofactor unique to this genotype.

### 5.3 Infectious and toxic exposures

There is no evidence to date that infectious agents play a direct role in the pathogenesis of melanoma or RCC in MITF E318K carriers. Unlike virus-driven cancers such as HPV-associated squamous cell carcinomas or EBV-associated lymphomas, melanoma and RCC are not primarily infectious diseases, and no association between E318K and susceptibility to oncogenic viruses has been reported. Similarly, while exposure to certain environmental toxins such as arsenic or polycyclic aromatic hydrocarbons may increase the risk of skin cancers and smoking-related carcinogens contribute to RCC risk, these factors have not been specifically linked to MITF-driven tumorigenesis beyond the general population mechanisms.

### 5.4 Gene–environment interactions: synthesis

In summary, germline MITF p.E318K represents a constitutional alteration that primes melanocytes and renal epithelial cells for oncogenic transformation by altering transcriptional programs and communication with hypoxia and growth pathways.[6][14][17][18] Environmental exposures, especially UV radiation for melanoma and smoking and metabolic factors for RCC, likely further promote mutagenesis, inflammation, and tissue stress that cooperate with MITF-driven transcriptional dysregulation to produce overt malignancy. The precise quantitative contributions and any E318K-specific interactions remain incompletely defined and represent an important area for future epidemiologic and mechanistic research. For clinical purposes, this supports a risk reduction approach that combines genetic counseling with aggressive modification of known environmental and lifestyle risk factors.

## 6. Mechanism / Pathophysiology

### 6.1 Ordered causal chain from mutation to clinical phenotype

Step 1: A germline missense mutation in *MITF*, most commonly p.E318K, arises in the germline and is present in all somatic cells, altering a conserved glutamic acid residue within a SUMOylation consensus motif adjacent to lysine 316.[6][10][13][14][18]

Step 2: The E318K substitution severely impairs SUMOylation of MITF at lysine 316, which normally represses MITF transcriptional activity on certain target genes, thereby resulting in a net gain-of-function change in MITF’s activity spectrum.[6][14][17][18]

Step 3: Reduced SUMOylation and altered protein–protein interactions lead to enhanced binding of MITF E318K to specific promoters, most notably the HIF1A promoter, and increased transcription of HIF1A and a subset of MITF-responsive genes involved in cell growth, proliferation, and inflammation.[6][14][17][18]

Step 4: In melanocytes and melanocyte precursors, this altered transcriptional program results in dysregulated control of cell cycle, survival, and differentiation, leading to increased melanocyte proliferation, survival under stress, and accumulation of nevi and atypical melanocytic clones, particularly in the context of UV-induced DNA damage.[2][6][14][17][18]

Step 5: Additional somatic mutations induced by UV radiation (such as in BRAF, NRAS, or tumor suppressors) cooperate with the MITF-driven transcriptional milieu to promote malignant transformation of melanocytes, resulting in cutaneous melanoma, which may display nodular or amelanotic phenotypes due to altered pigment and growth regulation.[2][9][10][13][17]

Step 6: In renal tubular epithelial cells, particularly in progenitors susceptible to MiT/TFE pathway activation, MITF E318K-mediated upregulation of HIF1A and related hypoxia-responsive and growth-associated genes fosters a pro-proliferative, pro-survival environment that synergizes with somatic chromosomal gains (such as amplification of chromosomes 7 and 17) to drive papillary RCC formation, sometimes bilaterally and multifocally.[1][3][6][8][14][18]

Step 7: Across both cell types, MITF E318K enhances clonogenicity, migration, and invasion in vitro, and in vivo this translates into tumors with increased invasive capacity and metastatic potential when combined with appropriate somatic mutations and microenvironmental signals, culminating in clinically manifest melanoma and RCC with variable severity and progression.[6][14][17][18]

### 6.2 Molecular pathways: MiT/TFE and HIF1A signaling

At the molecular level, the key pathways implicated in MITF-related melanoma and RCC predisposition involve MiT/TFE transcription factor networks and hypoxia-inducible factor (HIF) signaling. MITF is part of the MiT/TFE family of transcription factors, including TFE3, TFEB, and TFEC, which regulate lysosomal biogenesis, autophagy, and metabolic adaptation.[8][17] In the kidney, MiT/TFE family members are central to a distinctive subset of renal cell carcinomas driven by TFE3 or TFEB translocations, and the observation that a germline MITF gain-of-function variant predisposes to RCC further underscores the oncogenic potential of this pathway.[8]

The Nature study by Bertolotto et al. specifically highlighted that MITF, in its mutant E318K form, “stimulates the transcription of hypoxia inducible factor (HIF1A), the pathway of which is targeted by kidney cancer susceptibility genes.”[14][18] They showed that Mi-E318K enhanced MITF protein binding to the HIF1A promoter and increased its transcriptional activity compared to wild-type MITF, thereby linking a lineage transcription factor to the central pathway implicated in clear cell RCC via VHL loss.[6][14][18] Global transcriptome analysis in melanoma and RCC cell lines transfected with wild-type versus E318K MITF revealed increased expression of genes associated with growth, proliferation, and inflammation in the mutant-expressing cells, indicating a broad reprogramming of transcriptional networks that intersect with oncogenic signaling pathways.[17][18]

In melanocytes, MITF integrates signals from the MAPK pathway (activated by BRAF or NRAS mutations), the cAMP/CREB pathway (mediated by MC1R and UV responses), and WNT/β-catenin signaling, orchestrating a balance between proliferation and differentiation.[17] The E318K mutation skews this balance towards proliferation and survival by reducing SUMOylation-mediated repression and enhancing expression of pro-survival targets, potentially lowering the threshold for transformation in cells exposed to UV-induced DNA damage. In renal epithelial cells, E318K-driven upregulation of HIF1A and possibly HIF2A targets supports glycolytic metabolism, angiogenesis, and survival in hypoxic microenvironments, akin to the effects of VHL loss in clear cell RCC but via a different upstream trigger.[6][8][14][18]

### 6.3 Protein dysfunction: SUMOylation defect and altered transcriptional control

The central protein-level dysfunction in this syndrome is the impairment of SUMOylation at the MITF K316 site and the consequent alteration of MITF’s transcriptional activity. SUMOylation is a reversible post-translational modification in which small ubiquitin-like modifier (SUMO) proteins are covalently attached to lysine residues within consensus motifs, often modulating protein–protein interactions, subcellular localization, and transcriptional repression or activation.[17] In the case of MITF, lysine 316 lies within a \(\Psi K X E\) SUMO consensus sequence, and SUMOylation at this site acts as a negative regulatory modification that dampens MITF’s transcriptional activation of certain targets.[6][14][17][18]

The E318K substitution disrupts the glutamic acid that is crucial for the consensus motif, drastically reducing SUMOylation efficiency at K316.[6][14][18] Bertolotto et al. demonstrated biochemically that Mi-E318K was severely defective in SUMOylation compared to wild-type MITF, which retained robust SUMO modification under the same conditions.[6][14][18] This loss of SUMOylation appears to release MITF from transcriptional repression, resulting in augmented activation of specific target genes such as HIF1A and a wide range of genes involved in proliferation and survival.[6][14][17][18] Not all MITF targets are equally affected, suggesting that SUMOylation modulates a subset of MITF’s transcriptional output and that E318K selectively enhances certain oncogenic programs while leaving others relatively unchanged.

Functionally, experiments in melanoma and RCC cell lines revealed that cells expressing Mi-E318K showed increased clonogenic growth in soft agar, greater migratory and invasive capacity in transwell assays, and enhanced tumorigenicity in xenograft models compared with cells expressing wild-type MITF, providing direct evidence that the SUMOylation-defective mutant confers a more aggressive phenotype at the cellular level.[6][14][17][18] Thus, the protein dysfunction in E318K carriers is not a loss of MITF function—indeed, pigmentary development is normal—but rather an altered regulation leading to qualitative and quantitative changes in its transcriptional activity that favor oncogenesis.

### 6.4 Cellular processes: proliferation, survival, invasion, and lineage context

At the cellular level, MITF E318K promotes several processes that underlie tumor initiation and progression. In melanocytes, MITF is sometimes described as a “lineage survival oncogene,” as it is required for melanocyte viability but can also drive proliferation when dysregulated.[17] E318K increases MITF-driven expression of genes that support cell cycle progression, resistance to apoptosis, and mesenchymal-like migration, thereby enabling melanocytes that have accumulated UV-induced DNA mutations to escape senescence, proliferate, and eventually form melanoma.[6][14][17][18] The increase in nevus number and size noted in E318K carriers by Pharos suggests that, at a tissue level, more melanocytic clones expand and persist, providing a larger pool of potential precursor lesions from which melanoma can arise.[9]

In renal tubular epithelial cells, E318K-mediated upregulation of HIF1A and other pro-survival genes likely enhances adaptation to hypoxic and metabolic stress, promoting clonal expansion of cells with somatic alterations such as trisomy 7 and 17 that characterize type 1 papillary RCC.[1][3][8][14][18] These cells may exhibit increased proliferation, reduced apoptosis, and altered metabolism, paralleling the effects seen in melanoma cells but within a different tissue context. In vitro, MITF E318K enhances migration and invasion of RCC cell lines, implying that once tumors form, they may have increased invasive potential.[6][14][18]

Autophagy and lysosomal biogenesis are additional cellular processes regulated by MiT/TFE factors, including MITF, TFEB, and TFE3.[8][17] Although these functions have not been explicitly dissected in the context of E318K in human tumors, it is plausible that altered regulation of autophagy and lysosomes contributes to tumor cell survival under nutrient-deprived or stressed conditions, particularly in RCC where MiT/TFE translocation tumors show profound lysosomal dysregulation. Overall, the cellular pathophysiology in this syndrome reflects the intersection of lineage-specific transcriptional programs with generic oncogenic processes such as proliferation, survival, invasion, and metabolic reprogramming.

### 6.5 Tumor-specific pathobiology: papillary RCC and melanocytic markers

The pathophysiology of MITF-associated papillary RCC illustrates how lineage transcription factors can drive tumors outside their canonical tissues by co-opting shared transcriptional modules. In the proband with bilateral, multifocal type 1 papillary RCC and germline E318K, Shuch et al. found that all examined tumors exhibited intense nuclear staining for MITF, confirming active MITF expression in renal tumor cells.[1][3] Genomic analyses revealed somatic copy number gains of chromosomes 7 and 17 in the tumors, a characteristic feature of type 1 papillary RCC, and RNA expression profiling showed upregulation of melanocytic markers such as GPNMB and MLANA, which are known downstream targets of MiT family members.[1][3][8]

This ectopic expression of melanocytic markers in kidney tumors suggests that the E318K mutation, by altering MITF’s transcriptional program, induces a partial melanocytic-like transcriptional state in renal epithelial cells, or at least activates overlapping target genes associated with cell migration and invasion. The authors proposed that GPNMB may serve as a biomarker for MITF-associated RCC and possibly a therapeutic target, as GPNMB is a cell surface glycoprotein amenable to antibody-drug conjugate strategies.[1][3][8] These findings underscore that MITF’s oncogenic effects in RCC mirror in part its role in melanoma, but in a different tissue context where its activation intersects with papillary RCC-specific genomic alterations.

In melanoma, E318K similarly enhances expression of MITF target genes promoting tumor cell growth, survival, and migration. Yokoyama et al. and Bertolotto et al. both showed that E318K-positive melanoma cells displayed altered gene expression profiles compared to E318K-negative cells, including upregulation of genes involved in proliferation and inflammation, although specific gene lists were not exhaustively detailed in the available summaries.[10][13][14][17][18] The sum of these effects is a more aggressive, adaptable melanoma cell phenotype, particularly when combined with canonical melanoma drivers such as BRAF V600E.

### 6.6 Immune system involvement and tumor microenvironment

Direct evidence for immune system involvement specific to MITF E318K-driven tumors is limited, but general melanoma and RCC biology suggests that tumor-immune interactions significantly influence disease course and response to therapy. High mutational burden in UV-induced melanoma creates neoantigens that can be recognized by the immune system, and immune checkpoint inhibitors have transformed the treatment of advanced melanoma and RCC by unleashing antitumor T cell responses. There is no indication that MITF E318K itself alters antigenicity or immune recognition, but by modulating tumor cell proliferation, survival, and possibly expression of immune-modulatory molecules, it may indirectly influence the tumor microenvironment.

Some MITF targets regulate melanocyte differentiation and antigen presentation pathways, and changes in their expression might affect recognition by cytotoxic T lymphocytes. Additionally, upregulation of inflammatory genes in E318K-expressing cells, as noted by Bertolotto et al., could alter cytokine milieu and immune cell recruitment in the tumor microenvironment.[17][18] However, such hypotheses remain to be tested directly in E318K-positive tumors, and at present, immunotherapy indications and responses in MITF E318K carriers appear to follow standard melanoma and RCC guidelines.

### 6.7 Epigenetic and multi-omics perspectives

Specific epigenetic changes associated with MITF E318K have not been extensively characterized, but given MITF’s role as a transcription factor that recruits chromatin remodelers, its altered activity likely leads to widespread changes in chromatin accessibility and histone modifications at target loci. Transcriptomic analyses in cell lines, as mentioned, have shown broad shifts in gene expression profiles upon expression of E318K versus wild-type MITF.[17][18] Integrative multi-omics studies combining genomics, epigenomics, and proteomics in E318K-positive tumors could yield deeper insight into the downstream networks perturbed by this variant, but such studies have not yet been reported in detail.

From a systems biology perspective, MITF E318K-driven tumors exemplify how germline variation in lineage transcription factors can create a baseline “oncogenic predisposition state” that, when combined with somatic driver mutations and environmental exposures, results in cancer. Future high-throughput assays such as single-cell RNA sequencing and spatial transcriptomics could reveal heterogeneity in MITF activity within tumors and its relationship to cell state transitions, therapy resistance, and metastatic behavior, but no such data are currently described in the sources available here.

## 7. Anatomical Structures Affected

### 7.1 Organ-level involvement

The primary organs involved in MITF-related melanoma and RCC predisposition syndrome are the skin and the kidneys. Cutaneous melanoma arises from melanocytes located in the epidermis and dermis of the skin, which are under the transcriptional control of MITF throughout development and adulthood.[10][13][17] Clinically, melanomas in E318K carriers can occur on any sun-exposed or intermittently exposed skin surface, including trunk, extremities, and head and neck, reflecting typical melanoma distribution rather than a unique pattern. The skin, conceptually corresponding to an UBERON term for integumentary system, is therefore a primary anatomical domain in this syndrome.

The kidney is the second key organ affected, with RCC typically originating from renal tubular epithelial cells, including cells lining the proximal tubules in clear cell RCC and possibly cells in other nephron segments in papillary RCC.[1][3][8] In the E318K-associated papillary RCC case, tumors were bilateral and multifocal, affecting both kidneys, highlighting the potential for bilateral organ involvement due to germline predisposition.[1][3] Such bilateral and multifocal presentations are clinically important for surgical planning and surveillance.

Beyond skin and kidney, potential but less certain organ involvements include the pancreas and adrenal medulla (pheochromocytoma/paraganglioma), as suggested by limited reports, but these are not firmly established components of the syndrome.[2][9] The eyes, inner ear, and other melanocyte-containing structures, which are heavily affected in Waardenburg and Tietz syndromes when loss-of-function MITF mutations are present, do not show overt disease manifestations in E318K carriers, emphasizing variant-specific anatomical phenotypes.[13]

### 7.2 Tissue and cell-level involvement

At the tissue level, MITF-related predisposition primarily affects melanocytic and epithelial tissues. Melanocytes, derived from neural crest cells, reside in the basal layer of the epidermis, hair follicles, and other pigmented tissues, and express MITF as a master regulator of lineage identity and function.[17] In E318K carriers, these melanocytes exhibit altered transcriptional programs that predispose them to malignant transformation under UV and other mutational pressures, giving rise to melanoma. In terms of cell ontology, these correspond to pigment-producing cells in the skin and hair follicles, though specific CL ontology identifiers are not provided in the available sources.

In the kidney, the relevant cells are renal tubular epithelial cells, particularly those giving rise to papillary RCC. Shuch et al. demonstrated that tumor cells in E318K-associated papillary RCC show strong nuclear MITF expression and upregulation of melanocytic lineage markers such as GPNMB and MLANA, implying that MITF is active in these cells and driving a hybrid transcriptional state.[1][3][8] From a histologic standpoint, these tumors exhibit papillary architecture with fibrovascular cores and cytoplasmic features typical of type 1 papillary RCC, but their expression of melanocytic markers adds a distinctive, albeit not exclusive, tissue signature.[1][3]

### 7.3 Subcellular compartments

Subcellularly, the primary compartment affected is the nucleus, where MITF functions as a DNA-binding transcription factor. The E318K mutation alters post-translational modification of MITF within the nucleus, modulating its interaction with chromatin and co-regulators and changing transcriptional outputs.[6][14][17][18] Chromatin, nucleosomes, and transcriptional complexes are therefore key structures in the pathogenesis of this syndrome. Additionally, given MITF’s role in regulating lysosomal and autophagic genes, lysosomes and autophagosomes may be functionally affected in tumor cells, although specific data on E318K’s impact on these organelles are not detailed in the available sources.[8][17]

## 8. Temporal Development

### 8.1 Age of onset and natural history

MITF-related melanoma and RCC predisposition syndrome is typically an adult-onset condition in terms of its malignant manifestations. Germline E318K is present from conception, but melanoma and RCC usually develop in adulthood, reflecting the need for accumulated somatic mutations and environmental exposures in addition to the predisposing transcriptional milieu.[2][6][10][13][14][15] In familial and case–control cohorts, melanomas in E318K carriers have been reported from the third decade onward, but many cases occur in the fifth or sixth decades, similar to sporadic melanoma.[10][13][14][18] RCC in E318K carriers has been described in mid to late adulthood, including the bilateral papillary RCC proband reported in her 40s, though the exact age was not explicitly stated in the abstract.[1][3]

The onset pattern is generally insidious rather than acute, as small primary melanomas may develop gradually over months to years before detection, especially if amelanotic or nodular, and RCC often remains asymptomatic until tumors reach significant size or are discovered incidentally on imaging. The disease course is chronic, with lifelong elevated risk for new primary melanomas and possibly RCC, necessitating ongoing surveillance.

### 8.2 Progression and staging

Once melanoma or RCC has developed in an E318K carrier, its progression follows established patterns defined by tumor stage, thickness (for melanoma), and histologic subtype. The presence of E318K does not, based on currently available evidence, mandate a distinct staging system or alter the application of conventional prognostic criteria. Early-stage melanomas (in situ or thin lesions) are typically cured with wide local excision, whereas thicker, ulcerated, or node-positive tumors carry higher recurrence and metastasis risk. In RCC, localized tumors may be cured with partial or radical nephrectomy, while advanced disease often requires systemic therapy.

The MiT/TFE RCC review and the papillary RCC case report do not indicate that E318K-associated RCCs have a systematically different clinical course than other papillary RCCs, though the bilateral and multifocal nature of tumors in germline carriers complicates management and can increase the risk of residual or recurrent disease in remaining renal parenchyma.[1][3][8] Similarly, melanoma in E318K carriers may be more often multiple, which increases cumulative risk of advanced disease over time, but individual tumors likely behave similarly to sporadic lesions of comparable stage and histology.

### 8.3 Remission, recurrence, and chronicity

Melanoma and RCC remissions in E318K carriers depend on stage at diagnosis and treatment efficacy. Early melanomas can achieve complete remission with surgery alone, but carriers remain at high risk for additional primary melanomas, making the disorder chronic at the level of cancer risk even if individual tumors are cured. RCC remission following nephrectomy or partial nephrectomy is common in localized disease, but bilateral and multifocal presentations increase the probability of residual microscopic disease and subsequent recurrence.

Because germline MITF dysregulation persists throughout life, cancer risk remains elevated indefinitely, and surveillance should be considered lifelong. There is no known temporal “window” after which risk disappears. However, the incidence of new cancers may plateau or decline in advanced age, partly due to competing mortality risks and possibly to reduced environmental exposures such as sun exposure.

## 9. Inheritance and Population

### 9.1 Inheritance pattern

MITF-related melanoma and RCC predisposition syndrome follows an autosomal dominant pattern of inheritance for susceptibility, with one mutant allele sufficient to increase cancer risk.[10][12][13][15] OMIM explicitly notes that CMM8 is conferred by variation in *MITF* on chromosome 3p13, and familial studies have shown vertical transmission of E318K in pedigrees with multiple melanoma and/or RCC cases.[6][10][13][14][18] However, penetrance is incomplete, so not all carriers develop cancer, leading to apparent “skipped” generations in some families.

In ClinVar, p.E318K is classified as a germline pathogenic variant with “hereditary cancer-predisposing syndrome” and “melanoma, cutaneous malignant, susceptibility to, 8” as associated conditions, reflecting autosomal dominant inheritance with a moderate risk effect.[15] Pharos and MedGen similarly describe the syndrome as an inherited cancer-predisposing syndrome due to gain-of-function mutation in *MITF*.[9][12] There is no evidence of autosomal recessive inheritance for the cancer predisposition phenotype; recessive *MITF* mutations produce different developmental syndromes.[13]

### 9.2 Penetrance and expressivity

Penetrance for melanoma in E318K carriers is moderate and age-dependent, and for RCC likely lower still. Dalmasso et al. conclude that E318K should be regarded as a “moderate‑penetrance melanoma susceptibility allele,” particularly associated with multiple primary melanomas and high nevus burden.[2] Bertolotto et al. reported that E318K did not co-segregate with melanoma in all affected relatives in the studied familial melanoma pedigrees, and linkage analyses supported its classification as an intermediate risk factor rather than a fully penetrant high-risk gene.[8] This implies that additional genetic and environmental factors are required for cancer expression, leading to variable expressivity and incomplete penetrance among carriers.

Expressivity is also variable with respect to tumor type and burden. Some carriers develop only melanoma, others only RCC, a smaller subset both tumors, and many none at all.[2][5][6][7][8][10][13][14][15] Within melanoma cases, carriers may present with single or multiple primaries, superficial spreading or nodular subtypes, and early or advanced stages. The case series by Scaini et al. illustrates this variability: among ten E318K carriers, only one had melanoma and none had RCC, while others had diverse cancers such as breast, colon, and gynecologic malignancies.[5] Such heterogeneity underscores that E318K sets a probabilistic risk baseline rather than dictating a uniform phenotype.

### 9.3 Population frequency and demographics

Data from case–control studies indicate that the E318K variant is more common in individuals of European ancestry, particularly in those of French, Italian, Australian, and northern European descent, reflecting its discovery in these populations and higher melanoma incidence in fair-skinned groups.[2][6][10][13][14][18] Carrier frequencies in control populations studied by Bertolotto et al. and in the meta-analysis range from 0.6% to 0.8%, indicating a relatively low but non-negligible allele frequency in Europeans.[2][7][14][18] Precise global population frequencies from large databases like gnomAD are not detailed in the sources at hand, but it is reasonable to infer that E318K is rare or absent in populations with low melanoma incidence and darker pigmentation, although sporadic occurrences are possible.

Sex-specific differences in E318K frequency or associated cancer risk have not been systematically documented. Melanoma incidence overall is similar or slightly higher in men in many populations, while RCC incidence is higher in men, but whether E318K modifies this sex disparity is unknown. Age distribution of carriers identified through melanoma and RCC cohorts skews towards adults in midlife and older, consistent with the adult-onset nature of these malignancies.[2][6][8][10][13][14][15]

### 9.4 Founder effects and population structure

No specific founder effect for E318K has been conclusively identified in the literature summarized here, although its enrichment in French and Italian high-risk melanoma families suggests possible regional clustering of the allele.[2][6][10][13][14][18] Dalmasso et al. did not report any clear founder haplotypes, and the variant’s presence across multiple European-derived populations suggests that it may have arisen earlier in European evolutionary history rather than in a single, recent founder.[2] Further haplotype and population genetics studies would be needed to delineate the evolutionary origins and geographic distribution of E318K.

## 10. Diagnostics

### 10.1 Clinical evaluation and diagnostic suspicion

Diagnostic evaluation of MITF-related melanoma and RCC predisposition syndrome begins with clinical recognition of suggestive personal and family histories, followed by genetic testing. Suspicion should arise in individuals with multiple primary melanomas, co-occurring melanoma and RCC, early-onset melanoma or RCC in the absence of other high-risk gene mutations, or family histories including both melanoma and papillary or other RCC.[2][6][7][8][10][13][14][15] The French clinic-based series analyzed by Bertolotto et al. was enriched for individuals with a significant personal or familial burden of melanoma and/or RCC, and it was in this context that E318K’s association with cancer was first identified.[6][7][14][18] Similarly, the papillary RCC proband reported by Shuch et al. came from a family with multiple RCC cases, prompting genetic testing.[1][3]

Clinically, physical examination includes thorough total-body skin examination, with particular attention to atypical nevi, amelanotic or nodular lesions, and areas with prior sun damage. For RCC, evaluation may include abdominal imaging (ultrasound, CT, or MRI) in patients with suggestive symptoms or family history. Histopathologic confirmation of melanoma or RCC is essential, and in cases of unusual histology or immunophenotype (such as RCC expressing melanocytic markers), awareness of possible MITF involvement may prompt targeted genetic and immunohistochemical investigations.[1][3][8]

### 10.2 Genetic testing strategies

Genetic testing for *MITF* p.E318K is commonly performed as part of multigene panels for hereditary melanoma, hereditary RCC, or broader hereditary cancer predisposition panels. Dalmasso et al. note that “the MITF gene has been incorporated into diagnostic multigene panels for hereditary cancer predisposition following the demonstration of an association between the E318K variant … and an increased risk of cutaneous melanoma and renal cell carcinoma.”[2] ClinVar lists E318K in the context of “hereditary cancer-predisposing syndrome” and “melanoma, cutaneous malignant, susceptibility to, 8,” reflecting its inclusion in clinical testing.[15]

Gene panels that include *MITF* typically also cover *CDKN2A, CDK4, BAP1, POT1, TERT, MC1R*, and major RCC genes such as *VHL, FH, FLCN, SDHB*, and others. For patients with multiple primary melanomas or familial melanoma without RCC, melanoma-focused panels may be ordered; for patients with RCC, particularly papillary or early-onset RCC or with a family history of melanoma, renal cancer panels that include *MITF* are appropriate.[2][8][15] Alternatively, whole exome sequencing (WES) or whole genome sequencing (WGS) can identify *MITF* variants in a broader discovery context, but targeted panels remain the mainstay for clinical diagnostics due to cost and interpretability.

Single-gene testing of *MITF* may be considered in families with co-occurring melanoma and RCC when panel testing is unavailable or when other major susceptibility genes have been ruled out. However, given the moderate penetrance and relatively modest effect size of E318K compared to high-risk genes such as *CDKN2A*, clinicians must interpret positive results in the context of overall risk profiles and counsel patients accordingly.[2][7][10][13][15] Chromosomal microarray, karyotyping, or FISH are not typically used to diagnose this syndrome, as the causal variants are point mutations rather than large chromosomal rearrangements. By contrast, somatic translocations involving TFE3 or TFEB in MiT/TFE RCCs are often detected by FISH or karyotyping, but these are distinct from germline MITF E318K alterations.[8]

### 10.3 Variant interpretation and reporting

Interpreting the p.E318K variant is relatively straightforward given the robust literature and curated database entries. ClinVar’s consensus is that p.E318K is pathogenic for hereditary cancer predisposition, and multiple clinical laboratories classify it as such based on strong functional and epidemiologic evidence.[15] However, the scope of reported phenotypes varies, with some laboratories emphasizing melanoma risk and others explicitly mentioning RCC, reflecting ongoing debate about the strength of the RCC association.[7][8][15] Clinicians should therefore provide nuanced counseling, explaining that melanoma risk is clearly increased, RCC risk is probably modestly elevated but less well quantified, and other tumor associations are uncertain.

For other *MITF* variants, interpretation is more challenging, as most lack demonstrable functional impact or consistent cancer associations. Dalmasso et al. found no robust evidence for increased cancer risk from other *MITF* variants besides E318K.[2] Therefore, unless a variant has strong functional and familial segregation data, it should generally be classified as a variant of uncertain significance (VUS) in the context of cancer predisposition. Reporting should follow ACMG/AMP guidelines, clearly distinguishing between established pathogenic alleles like E318K and VUS.

### 10.4 Pathology and biomarker testing

In melanoma, standard histopathologic criteria and immunohistochemical markers (such as S100, SOX10, Melan-A/MART-1, HMB-45) are used to diagnose and classify tumors, and MITF immunohistochemistry can be used as an additional melanocytic marker, although it is not specific for E318K status.[17] There is no routine clinical pathology assay that distinguishes E318K-positive from E318K-negative melanomas, beyond genetic sequencing.

In RCC, the possibility of MITF involvement may be raised when tumors show unusual expression of melanocytic markers (such as GPNMB or MLANA) or MITF itself in non-translocation RCC.[1][3][8] Shuch et al. demonstrated that GPNMB and MLANA were highly upregulated in E318K-associated papillary RCC, suggesting that they could serve as biomarkers of MITF-driven RCC.[1][3][8] However, further validation is needed before these markers can be used diagnostically. Distinguishing germline MITF-associated RCC from MiT/TFE translocation RCC, which typically show TFE3 or TFEB fusions, requires careful integration of immunohistochemistry, FISH, and genetic testing.[8]

### 10.5 Differential diagnosis

The differential diagnosis for melanoma and RCC in patients with possible hereditary cancer predisposition includes a range of other syndromes. For melanoma, differential genetic diagnoses include familial melanoma due to *CDKN2A* mutations, *CDK4* mutations, *BAP1* tumor predisposition syndrome (often associated with uveal melanoma and mesothelioma), POT1-associated telomere biology disorders, TERT promoter variants, and high-risk MC1R variants.[10] These conditions may present with multiple primary melanomas and strong family histories and can be evaluated via multigene panels that include *MITF*.

For RCC, differential diagnoses include von Hippel–Lindau disease (*VHL* mutations), hereditary leiomyomatosis and RCC (*FH* mutations), Birt–Hogg–Dubé syndrome (*FLCN* mutations), succinate dehydrogenase–related hereditary paraganglioma/RCC syndromes (*SDHB* and others), and MiT/TFE translocation RCC driven by TFE3 or TFEB fusions.[8] Many of these syndromes have additional characteristic features, such as hemangioblastomas in VHL, skin fibrofolliculomas in Birt–Hogg–Dubé, or cutaneous leiomyomas in FH deficiency, which are not associated with MITF E318K, aiding clinical differentiation.

### 10.6 Screening and surveillance

Given the elevated melanoma risk, most experts recommend periodic full-body skin examinations for E318K carriers, although formal guidelines specific to this variant have not yet been codified by major societies. Pharos and MedGen emphasize increased melanoma risk and multiple primary melanomas, supporting dermatologic surveillance akin to that for high-risk melanoma families.[9][12] OMIM suggests that E318K carriers should be advised of their increased melanoma and RCC risks and undergo appropriate cancer screening.[10][13] Shuch et al., in their report of MITF-associated papillary RCC, explicitly recommend that “once identified, carriers of the MITF p.E318K variant should be screened for RCC and melanoma to allow for early detection and treatment of potential malignancies.”[1][3]

In practice, dermatologic screening might involve annual or semiannual total-body skin examinations by a dermatologist, patient education on self-examination and sun protection, and low thresholds for biopsy of suspicious lesions. RCC screening could include baseline and periodic renal ultrasound or MRI, particularly in families with RCC or in carriers identified in RCC cohorts, although the optimal frequency and modality are not yet evidence-based due to uncertain penetrance. Cascade testing of at-risk relatives allows targeted surveillance of carriers while avoiding unnecessary imaging in non-carriers.

## 11. Outcome and Prognosis

### 11.1 Survival and mortality

No large, dedicated survival analyses comparing outcomes of melanoma or RCC in MITF E318K carriers versus non-carriers have been published, so prognosis must be inferred from general cancer outcomes and limited case reports. For melanoma, survival is determined primarily by tumor thickness, ulceration, nodal status, metastasis, and response to therapy, and there is no evidence that E318K modifies these factors independently of its effect on incidence. Similarly, RCC outcomes depend on stage at diagnosis, histologic subtype, and responsiveness to systemic therapies, and E318K status has not been shown to significantly alter survival in this context.[1][3][8]

However, the increased risk of multiple primary melanomas in E318K carriers may cumulatively increase morbidity and mortality over time compared with individuals with only one melanoma, as each new primary represents another chance for advanced disease. Early detection via surveillance can mitigate this risk, potentially resulting in a stage shift toward earlier, more curable melanomas. For RCC, bilateral and multifocal disease, as seen in the E318K-associated papillary RCC case, poses particular challenges, but successful nephron-sparing surgeries and careful surveillance can preserve renal function and reduce progression risk.

### 11.2 Morbidity and functional outcomes

Morbidity in MITF E318K carriers arises from the direct consequences of melanoma and RCC and from the interventions used to treat them. Surgical excisions of melanomas can result in scarring and functional limitations when lesions are located on cosmetically or functionally sensitive areas such as the face or hands. Sentinel lymph node biopsies and lymphadenectomies carry risks of lymphedema and nerve injury. Systemic therapies, especially immune checkpoint inhibitors, can cause chronic immune-related adverse events affecting endocrine glands, gastrointestinal tract, skin, and other organs, with long-term morbidity in survivors.

In RCC, partial or radical nephrectomy can reduce renal function, and bilateral or repeated surgeries increase the risk of chronic kidney disease, necessitating careful monitoring and management of cardiovascular and metabolic comorbidities. Systemic RCC therapies such as tyrosine kinase inhibitors cause fatigue, hypertension, hand–foot syndrome, and other chronic side effects. These morbidities collectively affect daily activities, employment, and quality of life, particularly in carriers who develop multiple cancers over time.

### 11.3 Quality of life and psychosocial aspects

While specific quality-of-life studies in MITF E318K carriers have not been reported, qualitative insights can be drawn from other hereditary cancer syndromes and from qualitative reports in case series. Carriers aware of their genetic risk may experience heightened cancer anxiety, feelings of vulnerability, and concerns about passing risk to their children. They may also grapple with decisions about surveillance intensity, lifestyle modifications, and inadvertently over- or underestimating their risk due to the moderate, not deterministic, penetrance of E318K.

In families with multiple affected members, there may be anticipatory grief and intergenerational stress related to cancer occurrences. Conversely, knowledge of genetic status can empower individuals to pursue surveillance and early interventions, leading to better outcomes and a sense of agency. Access to genetic counseling and psychosocial support is therefore an important component of care in this syndrome.

## 12. Treatment

### 12.1 Treatment of melanoma in MITF carriers

Treatment of melanoma in MITF E318K carriers follows standard melanoma management guidelines and is not modified solely based on genotype. Early-stage melanomas are managed with wide local excision with appropriate margins, and sentinel lymph node biopsy is considered for tumors meeting size and histologic criteria. Adjuvant immunotherapy with anti-PD-1 antibodies or, less commonly, combination anti-PD-1/CTLA-4 therapy may be offered for high-risk stage III disease, while metastatic melanoma is treated with immune checkpoint inhibitors and, in BRAF-mutant tumors, BRAF/MEK inhibitor combinations.

There are currently no approved targeted therapies specifically directed at MITF or MiT/TFE pathways in melanoma, though preclinical work on MITF modulation and MiT/TFE–lysosome–autophagy pathways may eventually inform novel treatments. E318K status does not currently dictate choice of systemic therapy, although it might in the future be explored as a biomarker of response or resistance in clinical trials. Overall, prognosis of melanoma in E318K carriers is governed by tumor stage and treatment response rather than by the inherited mutation per se.

### 12.2 Treatment of RCC in MITF carriers

RCC treatment in MITF E318K carriers is similarly based on tumor stage, histologic subtype, and location. Localized tumors are treated with partial nephrectomy when feasible to preserve renal function, especially in the context of bilateral and multifocal disease as seen in E318K-associated papillary RCC.[1][3][8] Radical nephrectomy may be necessary for large or complex tumors, but careful balancing of oncologic control and renal preservation is crucial.

Metastatic RCC is treated with systemic therapies, including immune checkpoint inhibitors (such as nivolumab and ipilimumab) and tyrosine kinase inhibitors targeting VEGFR, MET, and other kinases. Again, no therapy is currently tailored specifically to MITF status, although the upregulation of GPNMB and other potential targets in E318K-associated RCC raises the possibility of employing GPNMB-targeted antibody–drug conjugates or other novel agents in the future.[1][3][8] The MiT/TFE RCC review suggests that understanding MiT/TFE pathway activation could inform targeted therapy development in these tumors, but clinical translation remains in early stages.[8]

### 12.3 Supportive and preventive interventions

An important component of management in MITF-related melanoma and RCC predisposition syndrome is preventive and supportive care. For melanoma, primary prevention includes rigorous UV protection, avoidance of tanning beds, and education about early signs of melanoma. Secondary prevention comprises regular dermatologic examinations and prompt biopsy of suspicious lesions, aiming to detect melanoma at early, curable stages. For RCC, risk reduction through smoking cessation, weight control, blood pressure management, and avoidance of nephrotoxic exposures is advisable, although E318K-specific benefits have not been quantified.

Supportive care for patients undergoing cancer treatments includes management of immunotherapy-related adverse events, pain control, rehabilitation following surgery, and psychosocial support. Given the potential for multiple cancer episodes over a lifetime in E318K carriers, survivorship planning and coordination between oncology, dermatology, nephrology, and genetics services are important.

## 13. Prevention

### 13.1 Primary prevention

Primary prevention in MITF-related melanoma and RCC predisposition syndrome focuses on reducing exposure to environmental risk factors that can cooperate with the genetic predisposition to cause cancer. For melanoma, this primarily means minimizing UV radiation exposure: using broad-spectrum sunscreen, wearing protective clothing and hats, seeking shade, avoiding tanning beds, and limiting intentional sunbathing. These measures are recommended for the general population but take on heightened importance for E318K carriers, who have an intrinsically lower threshold for melanomagenesis.[2][9][10][13]

For RCC, primary prevention includes avoiding cigarette smoking, maintaining a healthy body weight, controlling hypertension, and reducing exposure to nephrotoxic agents and occupational carcinogens such as certain chlorinated solvents. While these measures are recommended broadly, they may be particularly critical for individuals with germline predispositions that affect renal oncogenic pathways, such as MITF E318K, even though direct evidence of gene–environment interaction is lacking.

### 13.2 Secondary prevention: screening and early detection

Secondary prevention involves early detection of cancers in asymptomatic E318K carriers. As noted, dermatologic screening is a key strategy; regular full-body skin examinations can identify suspicious lesions at in situ or early invasive stages, reducing morbidity and mortality. High-resolution dermoscopy and total-body photography may be useful adjuncts in carriers with numerous nevi or atypical moles. The utility of routine imaging for RCC in asymptomatic carriers is less well established, but given the report of bilateral, multifocal papillary RCC in a germline E318K carrier, some experts advocate periodic renal ultrasound or MRI, particularly in carriers with family histories of RCC.[1][3][8] The optimal age to start and frequency of such screening have not been defined and should be individualized based on family history, comorbidities, and patient preferences.

Cascade genetic testing of first-degree relatives of identified E318K carriers allows targeted implementation of these screening measures in those who carry the variant, while sparing non-carriers unnecessary surveillance. Genetic counseling is critical to ensure that family members understand the implications of testing and surveillance.

### 13.3 Tertiary prevention: managing complications and recurrence

Tertiary prevention aims to reduce complications and recurrence in individuals who have already developed melanoma or RCC. For melanoma, this includes regular follow-up visits to detect local recurrence, in-transit metastases, regional nodal involvement, or distant metastases at an early stage when they may be more amenable to treatment. It also involves management of chronic effects of therapy, such as endocrine insufficiencies from checkpoint inhibitors or lymphatic complications from nodal surgery.

In RCC, tertiary prevention focuses on surveillance of residual kidney tissue after partial nephrectomy or in the contralateral kidney to detect new or recurrent tumors as early as possible, as well as management of chronic kidney disease resulting from nephron loss. Lifestyle modifications to reduce cardiovascular risk and preserve renal function are especially important in bilateral or multifocal disease.

## 14. Other Species / Natural Disease

### 14.1 MITF in other species and natural disease

MITF is highly conserved across vertebrates and plays important roles in pigmentation and development in multiple species, including mice, dogs, horses, and zebrafish. In animals, naturally occurring MITF mutations have been linked to coat color variations and pigmentary disorders rather than cancer predisposition per se. For instance, certain MITF mutations in dogs cause piebald or white spotting, and in mice, Mitf mutations lead to microphthalmia and deafness, phenotypes reminiscent of human Waardenburg and Tietz syndromes. However, the sources summarized here do not explicitly discuss E318K or analogous cancer-predisposing MITF variants in non-human species, and no veterinary cancer predisposition syndromes due to MITF are described in the available literature.

Given the role of MITF and other MiT/TFE factors in melanocyte and renal development across species, it is plausible that similar mechanisms could underlie spontaneous melanomas or RCCs in animals, but this remains speculative. As such, MITF-related melanoma and RCC predisposition syndrome is currently best characterized in humans.

## 15. Model Organisms

### 15.1 Experimental models for MITF function and E318K

Experimental models have been instrumental in elucidating MITF’s role in development and cancer, although specific in vivo models of the E318K mutation are less well documented in the summarized sources. Mouse models with loss-of-function Mitf mutations recapitulate pigmentary and auditory phenotypes akin to human Waardenburg and Tietz syndromes and have been used extensively to study melanocyte biology and neural crest development.[13][17] These models demonstrate the necessity of MITF for melanocyte survival and for normal pigmentation but do not inherently model the gain-of-function, SUMOylation-defective state of E318K.

The functional studies by Bertolotto et al. employed cellular models, including melanoma and RCC cell lines transfected with either wild-type or E318K MITF.[6][14][17][18] These in vitro systems allowed direct comparison of transcriptional outputs, clonogenic growth, migration, and invasion between mutant and wild-type MITF, providing strong evidence for E318K’s gain-of-function properties. Xenograft models in immunodeficient mice injected with these engineered cell lines likely were used to assess tumorigenicity, as is common in such studies, although specific details are not fully captured in the abstract summaries.[14][18]

Future models, such as knock-in mice carrying the E318K mutation under the control of melanocyte- or kidney-specific promoters, would be valuable for studying in vivo tumor development, gene–environment interactions, and therapeutic interventions. Single-cell and organoid models derived from E318K carrier tissues could also offer insights into cell-type–specific mechanisms and drug responses.

### 15.2 Applications and limitations of current models

Current models primarily illuminate MITF’s general role as a lineage transcription factor and the mechanistic impact of E318K on transcriptional regulation and cellular behavior, but they have limitations in recapitulating the full spectrum of human disease. Mouse Mitf mutants model loss-of-function developmental phenotypes rather than gain-of-function cancer predisposition. Cell line models, while powerful for mechanistic studies, lack the complexity of human tissue microenvironments and immune systems.

Consequently, translation of mechanistic insights from these models into clinical practice must be cautious. For example, the demonstration that E318K enhances HIF1A transcription and promotes invasion in cell lines suggests that targeting HIF or downstream pathways might be therapeutically useful, but in vivo validation is needed. Similarly, the identification of GPNMB as an upregulated target in E318K-associated RCC suggests potential for targeted therapies, but this remains hypothetical. New animal and organoid models that faithfully express E318K in appropriate cell lineages under physiologic regulation will be crucial for testing such strategies.

## 16. Knowledge Gaps and Future Directions

Several key knowledge gaps remain in our understanding of MITF-related melanoma and RCC predisposition syndrome. First, the true magnitude and age-specific penetrance of RCC risk in E318K carriers are still uncertain. While initial clinic-based studies suggested a substantial increase in RCC risk, larger and more representative cohorts have produced more modest and variable estimates, and the recent JMG article underscores that current evidence is insufficient to definitively classify RCC risk using standard clinical variant curation frameworks.[2][7][8] Prospective cohort studies of E318K carriers with long-term follow-up and standardized cancer surveillance would greatly improve risk estimates and inform screening recommendations.

Second, the spectrum of other cancers potentially associated with E318K, such as pancreatic cancer or pheochromocytoma/paraganglioma, is poorly defined and rests largely on isolated case reports or small series.[2][5][9] Larger multi-tumor registries and meta-analyses are needed to determine whether these associations represent true causal links or chance findings due to background cancer incidence.

Third, the role of genetic modifiers and polygenic background in modulating E318K-associated cancer risk is incompletely understood. Given moderate penetrance and variable expressivity, common variants in pigmentation, DNA repair, immune response, and metabolic genes likely influence which carriers develop cancer and at what age. Genome-wide association studies or polygenic risk score analyses in E318K carriers could illuminate such interactions.

Fourth, although mechanistic work has elucidated the impact of E318K on SUMOylation and HIF1A transcription, the full network of altered targets and their contributions to tumorigenesis remain to be mapped systematically. Integrative multi-omics studies in E318K-positive tumors could reveal novel pathways amenable to targeted therapy and biomarkers predictive of tumor behavior or treatment response.

Finally, clinical management guidelines specific to MITF E318K carriers are still evolving. Questions remain about optimal surveillance intervals for melanoma and RCC, starting ages for screening, and whether certain carriers (for example, those with strong family histories or high nevus burden) should receive more intensive monitoring. Development of evidence-based consensus guidelines would aid clinicians and patients in balancing benefits and burdens of surveillance.

## Conclusion

MITF-related melanoma and renal cell carcinoma predisposition syndrome is an autosomal dominant hereditary cancer susceptibility condition caused predominantly by the germline gain-of-function *MITF* variant p.E318K, which impairs SUMOylation and alters the transcriptional landscape of melanocytes and renal epithelial cells.[6][10][13][14][18] Robust epidemiologic and functional evidence supports its classification as a moderate-penetrance melanoma susceptibility allele, conferring approximately a 2.5-fold increased risk of cutaneous melanoma overall and particularly predisposing to multiple primary, sometimes amelanotic or nodular melanomas in carriers with high nevus burdens.[2][9][10][13][15] The association with renal cell carcinoma, especially papillary RCC, is biologically plausible and supported by enriched carrier frequencies in some cohorts and by detailed characterization of bilateral, multifocal papillary RCC in an E318K carrier, but the magnitude and consistency of RCC risk remain less well defined and are actively debated.[1][2][3][7][8][14][18]

Mechanistically, the E318K mutation disrupts a SUMO consensus motif, reducing repressive SUMOylation of MITF and enhancing its activation of HIF1A and other growth- and inflammation-related genes, thereby promoting proliferation, survival, and invasion in melanocytes and renal cells.[6][14][17][18] This gain-of-function alteration exemplifies how germline variation in a lineage-specific transcription factor can create a systemic oncogenic predisposition that manifests in multiple organs under appropriate environmental and somatic mutational contexts. Clinically, diagnosis rests on recognition of suggestive cancer patterns and genetic testing, usually via multigene panels that include *MITF*. Management emphasizes melanoma and RCC surveillance, UV protection, and modification of general RCC risk factors, along with standard oncologic therapies for detected tumors.[2][8][9][10][13][15]

Despite significant advances since the initial 2011 Nature reports, substantial knowledge gaps persist regarding RCC penetrance, the broader tumor spectrum, genetic modifiers, and optimal screening protocols. Addressing these gaps will require coordinated efforts across genetic registries, epidemiologic studies, and mechanistic research. In the meantime, for patients and families carrying MITF p.E318K, careful genetic counseling, individualized surveillance, and adherence to general cancer prevention strategies offer the best available approach to mitigating risk and improving outcomes in this distinctive transcription factor–driven cancer predisposition syndrome.

## Reference Validation

No PMID or DOI references were found in this report.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 3 |
| Resolved | 1 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 0 |
| Not in the configured ontologies | 2 |
| Terms whose name was checked | 1 |
| Terms named correctly | 1 |
| Terms named as a **different** term | 0 |

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `OMIM:614456` (3 mentions), reported as "melanoma, cutaneous malignant, susceptibility to, 8"
- `Orphanet:293822` (2 mentions), reported as "MITF-related melanoma and renal cell carcinoma predisposition syndrome"

1 of 3 terms resolved to a current term; the rest could not be looked up either way.
