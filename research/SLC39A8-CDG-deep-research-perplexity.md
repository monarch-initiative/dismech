---
provider: perplexity
model: sonar-deep-research
cached: false
start_time: '2027-01-02T05:49:25.486912'
end_time: '2027-01-02T05:55:51.038521'
duration_seconds: 385.55
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: SLC39A8-CDG
  mondo_id: MONDO:0014746
  category: Mendelian
  causal_genes: SLC39A8
  omim_id: OMIM:616721
  synonyms: CDG syndrome type IIn; CDG-IIn; CDG2N; SLC39A8 deficiency; carbohydrate
    deficient glycoprotein syndrome type IIn; congenital disorder of glycosylation
    type 2n; congenital disorder of glycosylation type IIn; congenital disorder of
    glycosylation, type IIn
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
  total_references: 6
  verified: 6
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  relevance_assessed: 6
  on_topic: 6
  validator_version: 0.8.0
term_validation:
  total_terms: 5
  verified: 2
  not_found: 0
  obsolete: 0
  unverifiable: 0
  confabulation_rate: 0.0
  labels_checked: 2
  labels_matching: 1
  labels_variant: 1
  not_configured: 3
  not_configured_terms:
  - ORPHA:468699
  - OMIM:616721
  - OMIM:608732
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** SLC39A8-CDG
- **MONDO ID:** MONDO:0014746 (if available)
- **Causal gene(s):** SLC39A8
- **OMIM:** OMIM:616721
- **Synonyms:** CDG syndrome type IIn; CDG-IIn; CDG2N; SLC39A8 deficiency; carbohydrate deficient glycoprotein syndrome type IIn; congenital disorder of glycosylation type 2n; congenital disorder of glycosylation type IIn; congenital disorder of glycosylation, type IIn
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **SLC39A8-CDG** covering all of the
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

# SLC39A8-CDG (SLC39A8-related congenital disorder of glycosylation): An In-depth Characterization

SLC39A8-CDG is a rare, autosomal recessive multisystem disorder caused by biallelic pathogenic variants in the metal cation transporter gene **SLC39A8**, which encodes the divalent metal transporter ZIP8, a principal uptake pathway for manganese in humans.[1][5][7][10] The disease, formally classified as congenital disorder of glycosylation type IIn (CDG2N), combines features of a trace-element transport defect, a secondary congenital disorder of glycosylation, and a mitochondrial/metabolic encephalopathy that can resemble Leigh syndrome.[2][8][10][13] Clinically it presents with infantile-onset global developmental delay, severe to profound intellectual disability, hypotonia, movement disorders (dystonia, spasticity, ataxia), seizures, growth failure and short stature, cranial and skeletal anomalies, ophthalmologic abnormalities including strabismus and cortical visual impairment, sensorineural hearing loss, recurrent infections, and progressive cerebellar and sometimes cerebral atrophy.[9][10][12][17][18] Biochemically, affected individuals show markedly reduced whole blood and serum manganese with low or low-normal zinc, abnormal N‑glycosylation of serum transferrin consistent with a type II CDG pattern, and often elevated urinary xanthine excretion.[2][5][8][10][13] Pathophysiologically, loss of ZIP8-mediated manganese transport leads to systemic and cellular hypomanganesemia, which in turn impairs the function of manganese-dependent enzymes, especially β‑1,4‑galactosyltransferases in the Golgi and mitochondrial manganese superoxide dismutase (MnSOD), resulting in a combined glycosylation defect and mitochondrial dysfunction.[2][8][11][16] Importantly, SLC39A8-CDG is one of the few CDGs for which a disease-modifying targeted treatment exists: oral manganese sulfate supplementation, carefully titrated and monitored, can normalize biochemical abnormalities and has produced substantial clinical improvement in many reported patients, particularly when initiated early, sometimes supplemented by galactose after adequate manganese repletion.[10][11][13][15] Because of its extreme rarity (fewer than a few dozen molecularly confirmed cases to date), the natural history, full phenotypic spectrum, and optimal treatment protocols are still being defined, but recent cohort data and mechanistic studies have substantially clarified its biology and therapeutic potential.[10][11][13][16][18]

The disease entity corresponds to MONDO:0014746 (SLC39A8 congenital disorder of glycosylation), as catalogued in MedGen and the Monarch Initiative.[17]  

---

## 1. Disease Information

### 1.1 Definition and overview

SLC39A8-CDG is a rare inherited metabolic disease characterized by combined disturbances of manganese homeostasis and protein glycosylation due to loss-of-function variants in the SLC39A8 gene, which encodes the metal cation symporter ZIP8.[1][5][10][11] GeneReviews defines it as a primarily neurologic, multisystem disorder presenting in infancy with mild-to-profound developmental delay, intellectual disability, muscular hypotonia, feeding difficulties with poor weight gain and growth deficiency, dystonia, spasticity, epilepsy, ophthalmologic manifestations such as cortical blindness and strabismus, and sensorineural hearing impairment.[1][10][17] Orphanet similarly describes a “rare congenital disorder of glycosylation characterized by infantile onset of global developmental delay, severe intellectual disability, hypotonia, and variable additional features including short stature, cranial asymmetry, seizures, strabismus, recurrent infections, and osteopenia, among others”.[9] The U.S. Genetic and Rare Diseases Information Center (GARD) emphasizes that glycosylation impairment and concomitant manganese and zinc deficiency underlie a broad spectrum of neurodevelopmental and systemic manifestations including profound intellectual disability, short stature, cranioskeletal anomalies, seizures, and low bone mineral density.[12]

The condition was independently delineated in 2015 by two groups. Boycott et al. reported an autosomal recessive syndrome of intellectual disability with cerebellar atrophy in Hutterite and Egyptian families, linking it to a recurrent homozygous SLC39A8 p.Gly38Arg variant and demonstrating low blood manganese and zinc with renal wasting.[18][5] In the same year, Hogrebe and colleagues (Park et al. 2015) described children with disproportionate short stature, severe epileptic encephalopathy, and a type II CDG transferrin pattern who had biallelic SLC39A8 variants and undetectable serum manganese, and they framed the disorder explicitly as SLC39A8 deficiency linking a trace element defect to inherited glycosylation disorders.[2][5] Subsequent reports broadened the phenotype to include Leigh-like encephalopathy with basal ganglia lesions and mitochondrial respiratory chain dysfunction, thereby expanding the conceptualization of SLC39A8-CDG beyond pure glycosylation disease to a systemic manganese deficiency syndrome.[8][13][16]

Thus, SLC39A8-CDG is best conceptualized as a monogenic disorder of manganese transport with secondary multi-enzyme deficiency affecting both glycosylation and mitochondrial function, manifesting predominantly as a developmental encephalopathy with variable systemic involvement.[7][8][10][11][13][16] The disease is exceptionally rare, but its recognition is clinically important because it is treatable by manganese supplementation and potentially preventable or modifiable if identified presymptomatically.[10][11][13][15]

### 1.2 Nomenclature and key identifiers

SLC39A8-CDG has accumulated several synonymous names as its phenotypic and mechanistic understanding has evolved. GeneReviews and MedGen list “SLC39A8-CDG” as the preferred term, with synonyms including “CDG-IIn”, “Congenital Disorder of Glycosylation Type IIn (CDG2N)”, and “SLC39A8 deficiency”.[1][10][17] Orphanet refers to the disorder as “SLC39A8-CDG” (ORPHA:468699).[9] GARD lists multiple alternative names that reflect older CDG nomenclature, such as “carbohydrate deficient glycoprotein syndrome type IIn”, “CDG syndrome type IIn”, “CDG2N”, “congenital disorder of glycosylation type 2n”, “congenital disorder of glycosylation, type IIn”, and “solute carrier family 39 member 8 congenital disorder of glycosylation”.[12] MedGen similarly lists synonyms including “CDG IIn”, “SLC39A8 deficiency”, and “SLC39A8 congenital disorder of glycosylation”.[17]

The disease is catalogued in Online Mendelian Inheritance in Man (OMIM) under the phenotype entry **OMIM:616721**, “Congenital disorder of glycosylation, type IIn; CDG2N”.[3][5] OMIM uses a number sign to indicate that the phenotype is caused by homozygous or compound heterozygous mutation in the SLC39A8 gene (gene entry OMIM:608732) on chromosome 4q24.[3][5] Orphanet assigns the identifier ORPHA:468699.[9] MedGen assigns Concept ID C4225234 for “SLC39A8 congenital disorder of glycosylation (SLC39A8-CDG)”.[17] The disease entity in disease ontologies corresponds to MONDO:0014746 (SLC39A8 congenital disorder of glycosylation).[17]

With respect to classification systems used in routine clinical coding, no specific ICD‑10 or ICD‑11 disease code is currently dedicated to SLC39A8-CDG; affected individuals are generally coded under broader categories such as “other specified disorders of glycoprotein metabolism” or unspecified CDGs, reflecting the ultra-rare nature and the evolving recognition of the condition. MeSH has not yet defined a term uniquely for SLC39A8-CDG; related indexing terms include “Congenital Disorders of Glycosylation” and “Manganese Deficiency”, which only partially capture its specificity.

The causal gene is **SLC39A8**, the official HGNC-approved symbol for “solute carrier family 39 member 8”, encoding the ZIP8 transporter.[4][5] NCBI Gene describes SLC39A8 as a member of the SLC39 family of solute-carrier genes with structural hallmarks of zinc transporters, noting that the protein is glycosylated, found in the plasma membrane and mitochondria, and functions in cellular import of zinc at the onset of inflammation, although subsequent work has clarified its high-affinity role in manganese uptake.[4][7][16]  

### 1.3 Source and level of information

The information available on SLC39A8-CDG is derived almost entirely from aggregated disease-level resources, including curated expert reviews, small clinical series, and case reports, rather than from large-scale epidemiologic or trial datasets. GeneReviews provides the most comprehensive clinical and management summary, drawing on published case reports and small case series up to around 2021.[10] OMIM, Orphanet, MedGen, and GARD synthesize these primary data alongside phenotype ontology mappings.[3][5][9][12][17]

Primary clinical evidence consists of the initial descriptions of affected individuals in several independent cohorts and single families. Boycott et al. (2015) reported eight affected individuals from Hutterite and Egyptian consanguineous families.[18][5] Park et al. (Hogrebe et al., 2015) characterized several children with severe epileptic encephalopathy, dwarfism, and transferrin CDG type II pattern with SLC39A8 variants and undetectable blood manganese, and demonstrated that oral galactose could normalize glycosylation.[2] Riley et al. (2017) described Lebanese siblings with a Leigh-like mitochondrial disease phenotype and a homozygous SLC39A8 p.Cys113Ser variant.[8] Subsequent reports, including Park et al. (2018) on manganese therapy and other follow-up case descriptions, expanded both the phenotypic spectrum and the evidence for treatment efficacy.[11][6]

The most recent and extensive aggregation of clinical data comes from a 2026 journal pre-proof by Eaton et al., who curated “the largest cohort to date to reevaluate the molecular and phenotypic spectrum and summarize treatment approaches and outcomes” for autosomal recessive SLC39A8-related manganese deficiency, encompassing at least 16 manganese-treated individuals and additional untreated cases spanning a continuum from Leigh-like presentations to isolated ataxia.[13] Although final publication details are emerging, this work consolidates individual case experiences into a broader view of the disease spectrum and therapeutic response.

Mechanistic and functional data derive from in vitro studies of ZIP8 transport activity, notably Choi et al. (2018), and from mouse models of Slc39a8 deficiency, as reviewed in recent work on manganese neurotoxicity and familial Mn transport disorders.[7][16] Additional insight regarding partial loss-of-function alleles and the broader phenotype continuum comes from human association studies of the common schizophrenia-linked SLC39A8 missense variant and its impact on brain metal transport and plasma glycosylation.[15]

Because of the rarity of SLC39A8-CDG, there are no population-based EHR-driven natural history studies, randomized trials, or large registries. The available evidence base is composed of detailed case reports, small series, expert reviews, and mechanistic experiments, which, notwithstanding their limitations, are remarkably consistent regarding the core mechanistic framework and response to manganese supplementation.[1][2][8][10][11][13][16][18]

---

## 2. Etiology

### 2.1 Genetic causal factors

The primary and necessary causal factor for SLC39A8-CDG is biallelic pathogenic variation in the **SLC39A8** gene located on chromosome 4q24.[3][5][10][17] OMIM explicitly notes that “congenital disorder of glycosylation type IIn (CDG2N) is caused by homozygous or compound heterozygous mutation in the SLC39A8 gene (608732) on chromosome 4q24”.[3][5] GeneReviews similarly emphasizes that the diagnosis is established by identifying biallelic pathogenic variants in SLC39A8 in a proband with compatible clinical and laboratory features.[1][10]

SLC39A8 encodes ZIP8, a multi-pass transmembrane divalent metal cation symporter that mediates uptake of several metal ions, most notably manganese (Mn\(^{2+}\)), but also zinc (Zn\(^{2+}\)), cadmium (Cd\(^{2+}\)), and iron (Fe\(^{2+}\)).[5][7][11][16] Functional work has demonstrated that ZIP8 is a high-affinity manganese transporter whose expression profoundly increases cellular manganese uptake, whereas disease-associated missense variants abolish this function.[16] Boycott et al. originally proposed that SLC39A8 mutations cause defective Mn and Zn transport, leading to deficiency of these elements due to impaired intestinal absorption and increased renal loss.[18][5] Subsequent biochemical profiling confirmed severely reduced serum and urine manganese concentrations in several patients with CDG2N.[2][5][8]

All clearly pathogenic SLC39A8-CDG–associated variants reported to date are germline and inherited in autosomal recessive fashion, usually as homozygous changes in consanguineous families or isolated populations, or as compound heterozygous mutations in outbred individuals.[2][5][8][10][18] The spectrum includes missense variants affecting highly conserved residues in cytoplasmic or transmembrane domains (such as p.Gly38Arg, p.Ile340Asn, p.Gly204Cys, p.Cys113Ser), with functional evidence of loss-of-function in terms of Mn transport.[2][5][8][14][16] There are as yet few, if any, reported truncating or clearly null alleles in humans, possibly reflecting embryonic lethality of complete loss of ZIP8 function, though this remains speculative.

There is no evidence that somatic SLC39A8 alterations contribute to the SLC39A8-CDG phenotype; all documented cases involve germline variants present in all tissues.[2][5][8][10][18] Nor has mosaicism been reported as a mechanism, which is unsurprising given the disorder’s severity and early-onset.

### 2.2 Genetic risk factors and variant spectrum

The principal genetic risk factor for SLC39A8-CDG is carriage of two deleterious SLC39A8 alleles. Several recurrent or founder variants have been described. Boycott et al. identified a homozygous missense variant c.112G>C (p.Gly38Arg) in six Hutterite patients and two Egyptian siblings, suggesting an ancestral mutation present in geographically disparate populations without a clear founder haplotype.[18][5] OMIM notes that “haplotype analysis did not suggest a founder effect between the Hutterite and Egyptian patients”.[5] This p.Gly38Arg substitution affects a highly conserved residue within the cytoplasmic domain and is associated with low blood Mn and Zn and increased urinary excretion, consistent with impaired transporter function.[5][18]

Park et al. (Hogrebe et al., 2015) reported compound heterozygosity for SLC39A8 variants in children with severe dwarfism, intractable seizures, and a CDG type II pattern, including c.112G>C (p.Gly38Arg), c.1019T>A (p.Ile340Asn), and c.610G>T (p.Gly204Cys).[2][5] ClinVar records the c.610G>T (p.Gly204Cys) variant as pathogenic for SLC39A8-CDG based on two submissions, one from OMIM citing Park et al. (2015).[14] Riley et al. identified a homozygous c.338G>C (p.Cys113Ser) variant in SLC39A8 in Lebanese siblings with Leigh-like encephalopathy, severe developmental delay, dystonia, and basal ganglia lesions, accompanied by undetectable blood and urine manganese and a type II CDG transferrin pattern.[8] A recent case by Sagri et al. described an infant with Leigh-like encephalopathy harboring a homozygous p.Asn369Thr variant considered a variant of uncertain significance due to limited functional or biochemical confirmation.[6]  

Choi et al. systematically introduced four disease-associated SLC39A8 mutations, from both CDG and Leigh-like cases, into expression constructs and showed that all of them abolished Mn transport in vitro, providing strong functional evidence that these missense substitutions are loss-of-function alleles.[16] NCBI Gene and OMIM list additional rare variants identified in small numbers of patients, including changes in transmembrane or extracellular domains, but detailed phenotype-genotype correlations remain limited by the small sample size.[4][5][10]

In addition to these rare, highly penetrant alleles causing SLC39A8-CDG, common SLC39A8 missense variants in the general population, particularly p.Ala391Thr (often denoted A391T), exhibit partial loss-of-function with modest reductions in serum Mn, altered plasma N‑glycan profiles, and association with complex traits such as schizophrenia, Crohn disease, and blood pressure.[15] Mealer et al. showed that carriers of the A391T variant have reduced serum manganese and decreased branching and complexity of plasma N‑glycans, paralleling the milder end of the glycosylation changes seen in SLC39A8-CDG patients but to a lesser degree.[15] Although these alleles do not cause SLC39A8-CDG, they demonstrate that SLC39A8 function lies on a continuum and that even partial reductions in ZIP8 activity can influence Mn-dependent biology in humans.

To summarize, the genetic etiologic architecture of SLC39A8-CDG comprises rare, recessive, high-impact loss-of-function SLC39A8 variants in affected individuals, with no evidence for additional gene loci, and a broader landscape of common, milder variants contributing to complex disease risk in the general population.[5][10][15][16]

### 2.3 Environmental and lifestyle risk factors

At present, there is no evidence that environmental or lifestyle factors alone can cause SLC39A8-CDG in the absence of pathogenic SLC39A8 variants. The disease is fundamentally monogenic and highly penetrant among individuals with biallelic loss-of-function alleles.[2][5][8][10][13] However, environmental factors, particularly manganese exposure and nutritional status, may modulate disease severity or interact with the underlying genetic defect.

SLC39A8 encodes a key transporter responsible for intestinal uptake of Mn from the diet, reuptake of Mn from bile into hepatocytes, and reabsorption of Mn from the renal proximal tubule.[7] A comprehensive review of manganese neurotoxicity and familial disorders of Mn transport notes that SLC39A8, SLC30A10, and SLC39A14 together orchestrate the absorption, tissue distribution, and excretion of Mn, and that SLC39A8 dysfunction specifically results in hypomanganesemia due to impaired systemic Mn loading.[7] In such a context, very low dietary Mn intake or malnutrition could conceivably exacerbate systemic Mn deficiency in SLC39A8-CDG patients, whereas higher dietary Mn availability might partially ameliorate it, although evidence is anecdotal. No systematic studies have assessed the influence of diet, breastfeeding vs formula, or Mn-containing parenteral nutrition on clinical outcomes in these patients.

Conversely, individuals with SLC39A8-CDG are at theoretical risk of Mn toxicity if they receive unmonitored high-dose Mn supplementation, because alternative transport pathways may permit some Mn uptake, and tissue-specific accumulation, particularly in the basal ganglia, can cause a parkinsonian syndrome distinct from their baseline disease.[7] This risk underlies the emphasis in GeneReviews and recent cohort reports on cautious, titrated manganese therapy with biochemical and imaging monitoring to avoid over-treatment.[10][13]

There is no evidence that other environmental factors such as smoking, alcohol, occupational metal exposure, or infections meaningfully modify disease penetrance, though they might influence general health and neurodevelopmental outcomes in a non-specific way. The major modifiable environmental determinant in current practice is the timing, dose, and monitoring of therapeutic manganese supplementation, which can substantially alter disease trajectory.[10][11][13][15]

### 2.4 Protective factors and gene–environment interactions

Protective factors in SLC39A8-CDG center on early diagnosis and timely initiation of appropriately dosed manganese therapy, which can normalize biochemical parameters and improve or, in presymptomatic cases, potentially prevent clinical manifestations.[10][11][13][15] In the Eaton et al. cohort, sixteen individuals received manganese supplementation and “most achieved biochemical normalization and many demonstrated clinical improvement (most striking in one individual treated presymptomatically)”.[13] This observation implicates presymptomatic diagnosis and immediate treatment as a powerful protective factor against severe neurological damage, at least in some genotypes and backgrounds.

No specific genetic modifier alleles have been identified that unequivocally ameliorate SLC39A8-CDG severity. It is conceivable that variation in other manganese transporters (e.g., SLC30A10, SLC39A14) or in genes encoding Mn-dependent enzymes might modulate phenotypic expression, but this remains unstudied.[7] Likewise, epigenetic or regulatory differences in SLC39A8 expression could theoretically influence residual transporter activity in missense variants; however, current data are insufficient to support specific protective alleles.

Gene–environment interaction has been better characterized in the context of common SLC39A8 variants. Mealer et al. highlight that polymorphisms in SLC39A8 influence susceptibility to environmental Mn exposure and neurodevelopmental outcomes in children, suggesting that SLC39A8 genotype modifies the neurotoxic or neurodevelopmental effects of Mn levels.[15][7] This supports a model in which ZIP8 function, determined by both genetic variation and environmental Mn availability, shapes systemic and tissue-level Mn homeostasis, but such interactions have not been specifically elucidated in the rare, severe biallelic loss-of-function setting of SLC39A8-CDG, in part because of the extremely small number of cases.

At present, therefore, the most actionable “protective factor” is not a modifying allele or environmental exposure per se, but the **medical intervention** of manganese supplementation guided by biochemical and glycomic markers, which can restore Mn-dependent enzyme activity and substantially mitigate clinical severity.[10][11][13][15] Early recognition, confirmatory testing, and initiation of therapy thus function as secondary and tertiary preventive measures that modify the phenotypic consequences of the underlying genetic defect.

---

## 3. Phenotypes

### 3.1 Overall clinical picture and variability

SLC39A8-CDG presents as a severe, predominantly neurologic disorder with infantile onset, but with marked variability in severity and associated systemic features across individuals.[1][9][10][12][13][17][18] GeneReviews, synthesizing data from 15 genetically confirmed patients, describes a core phenotype of “mild-to-profound developmental delay, intellectual disability, hypotonia, feeding difficulties with poor weight gain and growth deficiency, dystonia, spasticity, epilepsy, ophthalmologic manifestations including cortical blindness and strabismus, and sensorineural hearing impairment”.[10][17] Orphanet and GARD echo this spectrum, emphasizing global developmental delay, severe intellectual disability, hypotonia, seizures, short stature, cranial asymmetry, strabismus, recurrent infections, and osteopenia.[9][12]

The earliest reports from Boycott et al. highlighted profound intellectual disability, severe hypotonia, strabismus, progressive cerebellar atrophy, and variable short stature in eight individuals, with seizures present in some but not all.[18] Park et al. (Hogrebe et al., 2015) brought attention to cranial asymmetry, craniosynostosis, severe infantile spasms with hypsarrhythmia, and disproportionate short-limb dwarfism, alongside a striking transferrin CDG type II pattern and undetectable blood Mn.[2] Riley et al. subsequently described siblings with a Leigh-like presentation, including bilateral basal ganglia hyperintensities, dystonia, seizures, and mitochondrial respiratory chain abnormalities.[8] More recent observations, collated by Eaton et al., demonstrate that SLC39A8-related manganese deficiency spans a phenotypic continuum from “profound Leigh-like presentation to isolated ataxia”, indicating that milder phenotypes limited to movement disorders without severe intellectual disability can occur.[13]

Taken together, the disease can be framed as a multisystem developmental encephalopathy with key domains of involvement: neurodevelopmental delay and cognitive impairment; motor system dysfunction including hypotonia, dystonia, spasticity, and ataxia; epilepsy; cranioskeletal growth abnormalities; ocular and auditory deficits; immune/infectious susceptibility; and skeletal demineralization.[1][9][10][12][17][18] Severity ranges from infants with catastrophic epileptic encephalopathy and progressive neurodegeneration to older individuals with severe but non-progressive intellectual disability and cerebellar atrophy, and rare patients with predominant ataxia or movement disorder.[10][13][18]

### 3.2 Neurodevelopmental and cognitive phenotypes

Global developmental delay and intellectual disability are essentially universal in reported SLC39A8-CDG patients, albeit with a spectrum of severity from mild to profound.[1][9][10][12][17][18] In the Hutterite and Egyptian families described by Boycott et al., all eight individuals displayed severe to profound intellectual disability, with most unable to walk independently and having minimal or absent expressive language.[18] GARD enumerates “profound global developmental delay” and “IQ less than 20 (Profound intellectual disability)” among the common features, while acknowledging some variability.[12] GeneReviews notes that developmental delay is apparent from infancy, with motor and language milestones grossly delayed or not achieved, and that intellectual disability is typically severe.[10][17]

The onset pattern is usually insidious in early infancy, with poor head control, delayed social smiling, and failure to achieve gross motor milestones; in some severe cases, developmental regression accompanies or follows seizure onset or episodes of metabolic decompensation.[8][10][12] Cognitive impairment appears to be largely static or slowly progressive rather than fluctuating, though some patients experience partial improvement with manganese therapy, particularly in alertness, interaction, and possibly acquisition of new skills.[11][13][15] Quality of life is markedly affected; most individuals require lifelong assistance with activities of daily living, are nonverbal or have very limited speech, and remain dependent on caregivers for mobility and self-care.[10][12][18]

Human Phenotype Ontology (HPO) concepts that map to these features include “Global developmental delay”, “Intellectual disability”, “Profound intellectual disability”, and “Poor speech”, all of which are explicitly listed in the GARD/MedGen phenotypic compilations.[12][17] Precise HPO identifiers are not provided in the available sources, but the phenotypic labels align directly with standard HPO terms.

### 3.3 Motor system: tone, movement disorders, and ataxia

Muscular hypotonia is a prominent early feature and is consistently described as severe or profound in reported series.[10][12][17][18] In the Hutterite and Egyptian cohort, hypotonia was severe to profound in all eight individuals.[18] GeneReviews characterizes “muscular hypotonia” as a core component of the syndrome.[10] GARD lists “Severely decreased muscle tone (Severe muscular hypotonia)” and “Poor head control” as common findings, reflecting the profound axial weakness and motor delay in infancy.[12]

As children grow, additional motor abnormalities emerge, including dystonia, spasticity, hyperreflexia, and ataxia.[1][9][10][12][17] Dystonic posturing and choreoathetoid movements are noted in several case reports, particularly in those with Leigh-like basal ganglia lesions.[8][10] Spasticity and increased tendon reflexes are prominent in some patients, particularly in lower limbs, suggesting corticospinal tract involvement.[10][12][18] GARD lists “Increased reflexes (Hyperreflexia)”, “Dystonia”, and “Inability to walk” among the uncommon but reported manifestations.[12] Ataxia has gained increasing prominence with the recognition of milder phenotypes; Eaton et al. specifically note individuals with isolated or predominant ataxia at the mild end of the phenotypic spectrum of SLC39A8-related manganese deficiency.[13]

These motor features significantly impair mobility and daily functioning. Many individuals never achieve independent walking; those who can ambulate often require assistance, orthoses, or wheelchairs, and are at increased risk of falls and contractures.[10][12][18] Dystonia and spasticity contribute to pain, difficulty in caregiving, and secondary skeletal deformities. Some improvement in dystonia, ataxia, or movement disorder has been reported following manganese therapy in a subset of patients, though systematic measurement of motor outcomes remains limited.[11][13]

### 3.4 Epilepsy and paroxysmal neurologic events

Epilepsy is a frequent, though not obligatory, feature of SLC39A8-CDG. GeneReviews notes epilepsy as a variable manifestation, with seizure types including infantile spasms, generalized tonic–clonic seizures, and focal seizures.[10] The initial SLC39A8-CDG patients described by Park et al. had “severe infantile spasms with hypsarrhythmia” and “profound psychomotor retardation” associated with skull deformities and dwarfism.[2] Riley et al.’s patient 1 had seizures, dystonia, and basal ganglia lesions; patient 2 had seizures later in disease evolution.[8] GARD includes “Seizure” as a common feature.[12] In contrast, some individuals in the Boycott et al. cohort did not have seizures, illustrating phenotypic heterogeneity.[18]

Eaton et al. report that manganese supplementation led to decreased seizure frequency in six individuals and improved sleep and alertness in seven, suggesting that seizures and related symptoms are at least partly reversible manifestations of Mn-dependent enzyme deficiency rather than fixed structural damage in all cases.[13] The electroencephalographic (EEG) pattern may show hypsarrhythmia in infantile spasms or focal epileptiform discharges, but systematic EEG data in the literature are sparse.[2][10]

Epilepsy in SLC39A8-CDG can significantly worsen quality of life, contributing to developmental regression, hospitalizations, need for polytherapy, and caregiver burden. Some patients respond to standard antiseizure medications, while others have refractory disease; manganese therapy appears to add an etiologic treatment dimension by correcting the underlying trace element deficiency, which in turn may normalize glycosylation and mitochondrial function in neural circuits.[2][8][10][11][13]

### 3.5 Structural and neuroimaging abnormalities

Magnetic resonance imaging (MRI) findings provide important insights into the neuroanatomical impact of SLC39A8-CDG. Boycott et al. reported “severe atrophy of the cerebellar vermis and hemispheres” in multiple individuals, with MRI images showing small cerebella with widened interfoliate sulci and major fissures consistent with diffuse cerebellar vermian and hemispheric atrophy.[18] Cerebral atrophy, particularly involving the frontal lobes, was also noted in at least one patient.[18] GARD and MedGen list “Degeneration of cerebellum (Cerebellar atrophy)” and “Decrease in size of the outer layer of the brain due to loss of brain cells (Cerebral cortical atrophy)” as common features.[12][17]

Riley et al. described bilateral basal ganglia hyperintensities on T2-weighted imaging and cerebral atrophy in Lebanese siblings, with the phenotype interpreted as a Leigh-like mitochondrial encephalopathy.[8] Complex II+III and IV respiratory chain enzyme deficiencies were documented in liver tissue, and pyruvate dehydrogenase activity was reduced, supporting a link between SLC39A8 dysfunction, mitochondrial impairment, and Leigh-like radiologic features.[8] Sagri et al. similarly reported an infant with developmental regression, seizures, and bilateral symmetric basal ganglia lesions resembling Leigh syndrome on MRI, harboring a homozygous SLC39A8 p.Asn369Thr variant.[6] GeneReviews and the 2026 cohort review emphasize that SLC39A8-related manganese deficiency should be considered in infants with developmental regression, seizures, and “bilateral symmetric basal ganglia abnormalities on brain MRI, particularly when the imaging findings resemble Leigh syndrome”.[6][10][13]

These neuroimaging abnormalities—cerebellar atrophy and Leigh-like basal ganglia lesions—reflect the convergence of glycosylation defects (affecting neuronal and glial glycoproteins) and mitochondrial dysfunction (affecting energy metabolism) in vulnerable brain regions such as cerebellum and deep gray nuclei.[7][8][10][16] They underpin the motor, cognitive, and movement-disorder phenotypes and may serve as radiologic biomarkers to prompt targeted metabolic and genetic testing. Importantly, manganese toxicity from over-supplementation is also known to cause T1-weighted hyperintensities in the basal ganglia, though such changes were not observed in the manganese-treated SLC39A8-CDG cohort when therapy was carefully monitored.[7][13]

### 3.6 Growth, craniofacial, and skeletal manifestations

Short stature and growth deficiency are common in SLC39A8-CDG, often accompanied by disproportionate limb shortening and cranial asymmetry or craniosynostosis in severe cases.[2][9][10][12][18] Park et al. described a child with “disproportionate dwarfism” and “short limbs” in association with severe epileptic encephalopathy and glycosylation defects.[2] GARD lists “Short stature”, “Limb undergrowth”, and “Disproportionate short-limb short stature” as uncommon but documented features.[12] Orphanet similarly notes short stature among variable additional findings.[9]

Cranial asymmetry, including plagiocephaly or craniosynostosis, has been observed; Park et al. emphasized “cranial asymmetry” as a prominent clinical sign in their index patient.[2] GARD lists “Craniosynostosis” and “Asymmetrical head shape” among less frequent manifestations.[12] Facial dysmorphism can be subtle but may include a flat facial profile and low-set ears.[12][18]

Skeletal manifestations extend to osteopenia or low bone mineral density and, in some individuals, osteopenia-related fractures or deformities. GARD identifies “Osteopenia” as an uncommon feature, and recurrent fractures have been mentioned anecdotally.[12] These findings likely reflect combined effects of impaired glycosylation of extracellular matrix proteins and Mn-dependent enzymes involved in bone and cartilage metabolism, compounded by immobility and poor nutrition.[7][10]

The disease’s impact on growth and skeletal integrity contributes substantially to morbidity, with patients experiencing failure to thrive in infancy, stunting, skeletal fragility, and orthopedic complications such as contractures and scoliosis.[10][12][18] Manganese therapy may partially improve growth parameters by restoring Mn-dependent endocrine and metabolic pathways, but data are limited, and early initiation appears most promising.[11][13]

### 3.7 Ophthalmologic and auditory phenotypes

Ophthalmologic abnormalities are frequent and diverse in SLC39A8-CDG. Strabismus is particularly common; Boycott et al. reported strabismus in seven of eight affected individuals, and GARD lists “Cross-eyed (Strabismus)” as a common feature.[12][18] Additional ocular findings include nystagmus, astigmatism, and hypermetropia (farsightedness).[12][17] Cortical visual impairment or cortical blindness has been noted in some patients, reflecting central processing deficits rather than primary ocular pathology.[1][10][17] GeneReviews lists “ophthalmologic manifestations including cortical blindness and strabismus” as part of the core phenotype.[10]

Hearing impairment, specifically sensorineural hearing loss, is also recognized. GeneReviews and MedGen explicitly mention “sensorineural hearing impairment” as a characteristic feature.[10][17] GARD lists “Hearing impairment” as an uncommon but reported sign.[12] In some cases, hearing loss may progress over time and may partly respond to manganese therapy, though the evidence is limited and heterogeneous.[11][13][15] For instance, Park et al. (2018) reported improved hearing in at least one patient following manganese supplementation.[11]  

These sensory deficits significantly affect communication, development, and quality of life, often compounding the impact of cognitive impairment. Early audiologic and ophthalmologic evaluations are therefore critical to implementing supportive interventions such as hearing aids, visual rehabilitation, and augmentative communication strategies.[10][12] There is as yet no clear understanding of whether the primary mechanism behind these deficits is defective glycosylation of sensory cell proteins, Mn-deficient enzyme activity in hair cells and retinal neurons, or secondary neurodegeneration; likely all contribute.[7][8][10][16]

### 3.8 Immunologic and infectious manifestations

Several reports have documented recurrent infections in SLC39A8-CDG patients, suggesting a degree of immunologic vulnerability. GARD lists “Recurrent infections” and “Abnormality of the immune system” among the uncommon features.[12] Boycott et al. noted recurrent infections in several Hutterite individuals.[18] GeneReviews mentions recurrent infections as a variable additional manifestation.[10]  

The pathophysiologic underpinnings likely involve impaired glycosylation of immunoglobulins, complement components, and cell-surface receptors required for effective immune responses, as is common in other CDGs, as well as potential deficiencies in Mn-dependent enzymes involved in host defense and antioxidant responses.[7][10] However, detailed immunologic profiling is sparse, and no consistent pattern of immunodeficiency (e.g., quantitative antibody deficiency) has been defined for this condition.

Clinically, recurrent respiratory and systemic infections contribute to hospitalizations, growth failure, and mortality risk in severely affected children.[10][12][18] Standard immunization schedules and infection-prevention measures are recommended, and some patients may benefit from targeted immunologic evaluation and prophylactic strategies.[10]

### 3.9 Laboratory and biochemical phenotypes

The laboratory phenotype of SLC39A8-CDG is distinctive and central to diagnosis and monitoring. The hallmark is severely decreased whole blood and serum manganese concentrations, often below detection limits.[2][5][8][10][13] OMIM notes that in patients with CDG2N, serum and urinary manganese concentrations were undetectable, and serum transferrin analysis showed a pattern consistent with a type II CDG.[3][5] Riley et al. reported that “Patient 2 blood and urine manganese levels were undetectably low”, paralleling previous cases.[8] GeneReviews specifies “decreased whole blood manganese” as a key diagnostic clue, together with glycosylation abnormalities and elevated urinary xanthine.[10]

Low or low-normal zinc and increased urinary excretion of Mn and Zn are also reported, consistent with impaired reabsorption of these cations in renal tubules.[5][18] Boycott et al. found that patient cells showed normal localization of the mutant protein, but blood levels of Zn and Mn were low and urine levels of these cations were high, suggesting renal wasting and a loss of transporter function.[5][18]

A second defining biochemical abnormality is altered N-linked glycosylation of serum transferrin, yielding a **type II CDG pattern** on transferrin isoelectric focusing (IEF), HPLC, capillary electrophoresis, or mass spectrometry.[1][2][10][13] Park et al. showed that the glycosylation profile in their index patient exhibited “increased amounts of trisialo-, disialo-, monosialo-, and asialo-transferrin”, consistent with a CDG type II pattern.[2] They further demonstrated that oral galactose supplementation normalized the transferrin glycosylation profile within 14 days.[2] GeneReviews provides a detailed description of altered glycosylation, noting that SLC39A8-CDG exhibits a type II dysglycosylation pattern on serum transferrin analysis by various platforms.[1][10] Eaton et al. emphasize that plasma N-glycan analysis and transferrin isoform profiling are crucial both for diagnosis and for titrating manganese therapy.[13]

Elevated xanthine on urinary purines/pyrimidines analysis is a recurring metabolic feature. GeneReviews lists “elevated xanthine on urinary purines/pyrimidines” as one of the suggestive laboratory findings for SLC39A8-CDG.[10] The mechanism is not fully elucidated but may relate to Mn-dependent enzymes in purine catabolism or mitochondrial dysfunction; further study is needed.[8][10]

Additional laboratory features vary among individuals and may include mild liver dysfunction, abnormal liver enzymes, borderline deficiencies in specific mitochondrial respiratory chain complexes (e.g., complex IV and II+III in liver), and borderline low pyruvate dehydrogenase activity, as described in the Leigh-like cases.[8] These findings support the concept that SLC39A8 deficiency is not only a CDG but also a mitochondrial disorder affecting Mn-dependent enzymes in oxidative phosphorylation and oxidative stress defense.[8][16]

Quality of life is indirectly but profoundly influenced by these biochemical derangements. Hypomanganesemia underlies the neurologic and systemic manifestations, while abnormal glycosylation is a mechanistic linchpin for diverse organ dysfunctions. Fortunately, these biochemical abnormalities are largely reversible with adequate manganese supplementation and sometimes adjunctive galactose, offering a tangible therapeutic target.[2][8][10][11][13][15]

---

## 4. Genetic and Molecular Information

### 4.1 Causal gene and protein function

The causal gene for SLC39A8-CDG is **SLC39A8**, located at cytogenetic locus 4q24 and encoding the solute carrier family 39 member 8, also known as ZIP8.[4][5][10][17] The gene’s HGNC-approved symbol is SLC39A8, and OMIM assigns it gene entry 608732, “SOLUTE CARRIER FAMILY 39 (ZINC TRANSPORTER), MEMBER 8; SLC39A8”.[5] NCBI Gene summarizes that SLC39A8 encodes “a member of the SLC39 family of solute-carrier genes, which show structural characteristics of zinc transporters”, and that the encoded protein is glycosylated, localizes to the plasma membrane and mitochondria, and functions in cellular import of zinc at the onset of inflammation.[4]

Subsequent functional studies and clinical observations have established that ZIP8 is a high-affinity transporter for several divalent cations—most notably manganese, but also zinc, cadmium, and iron—across the plasma membrane.[5][7][11][16] A review on manganese neurotoxicity and familial Mn transport disorders notes that SLC39A8, also known as Zrt- and Irt-like protein 8 (ZIP8), is located on the apical membrane of polarized hepatocytes, intestinal epithelial cells, and renal tubule cells, where it mediates Mn influx from bile, intestinal lumen, and proximal renal tubule, respectively.[7] This anatomical distribution positions ZIP8 as a critical gatekeeper for systemic Mn homeostasis, determining how much dietary Mn is absorbed, how much is reclaimed from bile, and how much is reabsorbed from filtrate in the kidney.

At the cellular level, Choi et al. demonstrated that expression of wild-type human SLC39A8 (hSLC39A8-WT) in cultured cells substantially increased \(^{54}\)Mn uptake, while disease-associated mutant forms did not, thereby directly proving that SLC39A8 mediates cellular Mn transport.[16] They further showed that hSLC39A8-WT expression increased intracellular and mitochondrial Mn levels, increased activity of mitochondrial MnSOD, and potentiated mitochondrial function, while mutant forms failed to do so and instead increased oxidative stress, indicating that SLC39A8 is crucial for supplying mitochondria with Mn required for antioxidant defense and energy metabolism.[16]

In addition to its role in Mn and Zn uptake under basal conditions, SLC39A8 expression is upregulated in response to inflammatory stimuli and may participate in immune responses by regulating intracellular metal availability; however, this aspect remains less well studied in the context of SLC39A8-CDG.[4][7]

### 4.2 Pathogenic variants and ACMG classifications

Pathogenic variants in SLC39A8 causing SLC39A8-CDG are predominantly missense changes that alter highly conserved residues essential for transporter function. OMIM and primary reports describe several recurrent and unique variants. In the autosomal recessive intellectual disability with cerebellar atrophy syndrome, Boycott et al. found a homozygous c.112G>C (p.Gly38Arg) variant in eight individuals from Hutterite and Egyptian families.[18][5] Functional studies showed abnormal Mn and Zn levels consistent with loss of function, though direct transport assays were initially lacking.[5][18]

Park et al. (2015) identified compound heterozygous variants in SLC39A8 in two unrelated individuals with CDG2N, including c.112G>C (p.Gly38Arg), c.1019T>A (p.Ile340Asn), c.610G>T (p.Gly204Cys), and another rare missense change.[2][5] ClinVar records the c.610G>T (p.Gly204Cys) variant as pathogenic for SLC39A8-CDG, with submissions from OMIM and a clinical laboratory citing literature evidence; it is classified as a single nucleotide variant located at 4q24, and is considered germline pathogenic by two submitters as of May 2022.[14]

Riley et al. described a homozygous c.338G>C (p.Cys113Ser) variant in SLC39A8 in two Lebanese sisters with Leigh-like disease, severe developmental delay, dystonia, seizures, and failure to thrive, accompanied by basal ganglia hyperintensities and mitochondrial respiratory chain defects.[8] This variant lies within one of eight regions of homozygosity identified by mapping, and functional work by Choi et al. later confirmed that Cys113Ser is a loss-of-function mutation that abrogates Mn uptake.[8][16]

Sagri et al. reported a homozygous p.Asn369Thr variant in an infant with Leigh-like encephalopathy; however, they classified it as a variant of uncertain significance (VUS) because biochemical confirmation of Mn deficiency and glycosylation defect was unavailable, and functional assays had not been performed, underscoring the need for careful interpretation of variants in SLC39A8.[6]

Choi et al. constructed expression vectors encoding SLC39A8-WT and four disease-associated mutants spanning CDG and Leigh-like cases, and found that all mutants lacked the ability to increase Mn uptake relative to control cells, solidifying a mechanistic basis for pathogenicity.[16] They also showed that these mutants failed to increase mitochondrial Mn content and MnSOD activity and instead induced mitochondrial dysfunction and oxidative stress, thereby linking specific amino acid changes to biochemical consequences.[16]

From an ACMG/AMP perspective, SLC39A8-CDG–associated variants generally meet multiple strong criteria for pathogenicity: they are rare or absent in population databases, segregate with disease in families, occur in trans with another pathogenic variant, impact highly conserved residues in functionally important domains, and have been shown in functional assays to abolish Mn transport and associated mitochondrial functions.[2][5][8][14][16][18] ClinVar specifically classifies c.610G>T (p.Gly204Cys) as pathogenic, and additional variants would likely be similarly categorized given the accumulating evidence, though not all have formal submissions.[14]

Allele frequencies of these rare variants in gnomAD or other population databases are extremely low or absent, consistent with the condition’s rarity; precise frequencies are not provided in the available sources but can be inferred to be well below 0.01%.[5][10][14] All disease-causing variants are germline; no somatic variants have been implicated.

### 4.3 Functional consequences and loss-of-function mechanism

All characterized SLC39A8-CDG variants share a common functional consequence: they severely impair or abolish ZIP8-mediated Mn transport, resulting in systemic hypomanganesemia and intracellular Mn deficiency.[2][5][7][8][10][16][18] Biochemical measurements in patients demonstrate undetectable or extremely low serum and urine Mn levels, low blood Zn, and excessive urinary excretion of Mn and Zn, indicating that transporter dysfunction reduces both intestinal uptake and renal reabsorption of these cations.[2][5][8][18]

Choi et al. provide direct experimental evidence that disease-associated mutations in SLC39A8 interfere with Mn uptake into cells.[16] They observed that expression of hSLC39A8-WT increased \(^{54}\)Mn uptake by approximately 2.2-fold over control, whereas all four mutants tested failed to increase Mn uptake, and in fact resulted in significantly lower mitochondrial Mn levels and diminished MnSOD activity.[16] They concluded that these mutations render ZIP8 nonfunctional as a Mn transporter, thereby causing a systemic and mitochondrial Mn deficiency state.

At the biochemical level, this loss of Mn transport compromises the activity of Mn-dependent enzymes. Hogrebe et al. highlighted that β‑1,4‑galactosyltransferase, a Golgi enzyme essential for the biosynthesis of the carbohydrate portions of glycoproteins, is particularly affected, leading to impaired galactosylation and a severe disorder with deformed skull, severe seizures, short limbs, profound psychomotor retardation, and hearing loss.[2] They wrote:

> “These data demonstrate that variants in SLC39A8 impair the function of manganese-dependent enzymes, most notably β-1,4-galactosyltransferase, a Golgi enzyme essential for biosynthesis of the carbohydrate part of glycoproteins. Impaired galactosylation leads to a severe disorder with deformed skull, severe seizures, short limbs, profound psychomotor retardation, and hearing loss.”[2]

Riley et al. suggested that reduced activity of the Mn-dependent mitochondrial enzyme MnSOD contributes to Leigh-like mitochondrial disease manifestations, writing that “SLC39A8 deficiency can cause both a type II CDG and Leigh-like syndrome, possibly via reduced activity of the manganese-dependent enzymes β-galactosyltransferase and mitochondrial manganese superoxide dismutase.”[8] Choi et al. confirmed in vitro that SLC39A8 mutants decrease mitochondrial MnSOD activity and disrupt oxidative phosphorylation gene expression, leading to mitochondrial dysfunction and increased oxidative stress.[16]

Thus, SLC39A8-CDG is fundamentally a **loss-of-function** disease of a Mn transporter, with downstream multi-enzyme deficiencies arising from lack of Mn cofactor, especially in β‑1,4‑galactosyltransferases and MnSOD.[2][8][11][16] There is no evidence of gain-of-function, dominant negative, or toxic aggregation mechanisms.

### 4.4 Modifier genes, epigenetics, and structural variants

No specific modifier genes have been conclusively identified that alter the severity or expression of SLC39A8-CDG. However, the broad phenotypic spectrum—from profound Leigh-like presentations to isolated ataxia—suggests that genetic background, variant-specific residual activity, and potentially modifiers in other metal transporters or glycosylation enzymes could influence disease expression.[10][13] In particular, polymorphisms in SLC30A10 or SLC39A14, which mediate Mn efflux and uptake in other tissues, might modulate systemic Mn distribution in individuals with SLC39A8 defects, although this remains speculative.[7]

Epigenetic modifications of SLC39A8 or its regulatory elements have not been reported in association with SLC39A8-CDG, and the disease is not known to involve chromatin or DNA methylation abnormalities as primary drivers. Likewise, large chromosomal abnormalities involving 4q24 or encompassing SLC39A8 have not been described as a cause of the disease; all reported pathogenic variants are point mutations or small-scale sequence changes within the gene.[3][5][10][18]

There is, however, emerging evidence from association studies that common SLC39A8 variants can influence the epigenetic and transcriptional landscape indirectly, via altered Mn-dependent enzyme activities and glycosylation patterns, but these effects are subtle compared to the profound biochemical derangements in SLC39A8-CDG and have not been mechanistically deconvoluted at the epigenomic level.[15]  

In sum, the molecular pathogenesis of SLC39A8-CDG can be explained entirely by biallelic loss-of-function variants in SLC39A8 without invoking additional genes, epigenetic alterations, or structural genomic defects, although genetic and environmental modifiers likely influence the disease’s phenotypic continuum.[5][10][13][16][18]

---

## 5. Environmental Information

### 5.1 Environmental factors and manganese exposure

SLC39A8-CDG is not caused by environmental exposures in the absence of genetic susceptibility; however, environmental Mn availability and exposure interact with SLC39A8 function in important ways. SLC39A8 mediates intestinal uptake of Mn from the lumen, reuptake from bile into hepatocytes, and reabsorption from urine into proximal tubule cells, thereby contributing to systemic Mn levels.[7] In individuals with biallelic loss-of-function SLC39A8 variants, this pathway is severely compromised, causing hypomanganesemia even with normal dietary intake.[2][5][8][10][18]

A comprehensive review of manganese neurotoxicity and familial disorders of Mn transport delineated three inherited disorders of Mn transport: SLC39A8 deficiency causing hypomanganesemia, and SLC30A10 and SLC39A14 deficiencies causing hypermanganesemia.[7] The authors concluded that SLC39A8, by virtue of its role in increasing systemic Mn levels, when dysfunctional leads to Mn deficiency and associated neurologic impairment, whereas defects in Mn efflux or clearance pathways (SLC30A10, SLC39A14) lead to Mn accumulation and toxicity.[7] This framing underscores that environmental Mn exposures (e.g., in water, occupational settings) may have qualitatively different effects depending on which transporter is affected.

In SLC39A8-CDG, environmental Mn exposure is, if anything, insufficient to overcome the profound transport defect, and there is no evidence that environmental Mn toxicity contributes to clinical manifestations under baseline conditions. Instead, the primary environmental issue is therapeutic Mn supplementation, which deliberately increases Mn exposure to correct deficiency but carries a risk of iatrogenic hypermanganesemia and neurotoxicity if not properly titrated and monitored.[7][10][13][15] To date, in the treated cohorts with careful monitoring, no signs of Mn toxicity clinically or on brain MRI have been observed, even at doses up to 20 mg/kg/day of manganese sulfate, but long-term data are limited.[10][11][13]

### 5.2 Lifestyle factors and nutrition

No specific lifestyle factors such as smoking, alcohol consumption, or physical activity have been shown to influence SLC39A8-CDG onset or severity. However, general nutritional status, particularly micronutrient intake, may affect the clinical course in a non-specific way. Dietary Mn is an essential nutrient, and its recommended intake in healthy individuals is modest; in SLC39A8-CDG, ordinary dietary Mn is insufficient to maintain physiological levels because of defective intestinal absorption, but severe malnutrition or specialized Mn-deficient diets could further exacerbate hypomanganesemia.[7][10]

The role of breastfeeding versus formula feeding, which may have different Mn contents, has not been systematically studied in SLC39A8-CDG, but it is reasonable to infer that infants with this disorder are less able to benefit from dietary Mn than infants with intact ZIP8 function. Parenteral nutrition formulations often lack Mn unless specifically supplemented, and for hospitalized infants with unrecognized SLC39A8-CDG, this could inadvertently compound deficiency.[7]

In the context of treatment, adherence to oral Mn supplementation regimens, avoidance of additional unmonitored Mn-containing supplements, and maintaining balanced nutrition to support glycosylation and mitochondrial function (e.g., adequate protein, vitamins) are pragmatic lifestyle considerations that can influence outcomes.[10][11][13]

### 5.3 Infectious agents and other exposures

There is no evidence that infectious agents directly cause SLC39A8-CDG or that specific pathogens uniquely trigger disease onset. However, infections can precipitate clinical decompensation in affected individuals, as in many metabolic and mitochondrial disorders, leading to seizures, regression, or hospitalizations.[8][10] Immune system abnormalities related to glycosylation defects may predispose to recurrent infections, as discussed above, and thus exposure to common childhood pathogens may contribute to morbidity.[10][12][17]

Exposure to other environmental metals or toxins that compete with Mn for transport, such as cadmium, could theoretically influence Mn homeostasis in heterozygous carriers or in SLC39A8-CDG patients receiving supplementation, given that Cd\(^{2+}\) is a known substrate and inhibitor of ZIP8.[16] Choi et al. showed that Cd strongly inhibits Mn uptake via hSLC39A8 in vitro.[16] However, there are no clinical data specifically examining Cd exposure in SLC39A8-CDG, and standard environmental health guidelines for avoiding heavy metal exposure apply.

In short, while SLC39A8-CDG is fundamentally a genetic disease, environmental factors such as nutritional Mn availability, infections, and concurrent exposure to competing metals may modulate its clinical expression or the safety of therapeutic interventions, but they are not primary etiologic agents.[7][10][13][16]

---

## 6. Mechanism and Pathophysiology

### 6.1 Ordered causal chain from mutation to clinical phenotype

The sequence of mechanistic steps from SLC39A8 mutation to clinical manifestations in SLC39A8-CDG can be summarized as follows (expressed here as sequentially numbered causal steps in prose rather than as a list, to maintain narrative flow):

Step 1: Biallelic loss-of-function variants in SLC39A8 lead to expression of defective ZIP8 protein with markedly reduced or absent Mn transport activity at the plasma membrane of intestinal enterocytes, hepatocytes, and renal proximal tubule cells.[2][5][7][16][18]

Step 2: Impaired ZIP8-mediated Mn influx results in decreased intestinal absorption of dietary Mn, diminished reuptake of Mn from bile into hepatocytes, and reduced reabsorption of Mn from the renal filtrate, collectively causing systemic hypomanganesemia and increased urinary Mn loss.[5][7][8][18]

Step 3: Systemic hypomanganesemia leads to decreased intracellular Mn availability in multiple tissues, including the Golgi apparatus and mitochondria of neurons, hepatocytes, and other cells, which in turn reduces the activity of Mn-dependent enzymes such as β‑1,4‑galactosyltransferases and mitochondrial MnSOD.[2][8][11][16]

Step 4: Reduced β‑1,4‑galactosyltransferase activity in the Golgi apparatus results in impaired galactosylation of nascent N‑glycan chains on glycoproteins, producing hypogalactosylated glycans and a characteristic type II CDG pattern on serum transferrin and plasma N-glycan profiling, with increased asialo-, monosialo-, disialo-, and trisialo-transferrin species.[2][10][11][13][15]

Step 5: Abnormal N‑glycosylation of a wide range of glycoproteins, including cell-adhesion molecules, receptors, ion channels, hormone receptors, coagulation factors, and extracellular matrix proteins, leads to multisystem dysfunction, particularly affecting neurodevelopment, synaptic function, skeletal growth, immune responses, and endocrine signaling.[2][7][10][11][17]

Step 6: Concurrently, reduced mitochondrial Mn uptake and diminished MnSOD activity lead to impaired detoxification of superoxide radicals in mitochondria, causing oxidative stress, mitochondrial dysfunction, and secondary deficits in oxidative phosphorylation complexes, especially in energy-demanding tissues such as brain and liver.[8][16]

Step 7: Mitochondrial dysfunction and oxidative stress in vulnerable neural structures such as basal ganglia, brainstem, and cerebellum result in neurodegeneration or developmental failure of these regions, producing Leigh-like lesions on MRI, cerebellar atrophy, and consequent motor, cognitive, and movement-disorder phenotypes.[7][8][10][16][18]

Step 8: Combined glycosylation defects and mitochondrial dysfunction in skeletal and cartilage tissues disturb endochondral ossification and bone remodeling, contributing to disproportionate short stature, limb undergrowth, cranial malformations, and osteopenia.[2][9][10][12][18]

Step 9: Impaired glycosylation of immune proteins and possibly altered Mn-dependent immune enzymes lead to an increased susceptibility to recurrent infections and immune system abnormalities, further impacting growth and overall health.[10][12][17]

Step 10: The sum of these processes culminates in the observed clinical phenotype of infantile-onset developmental delay, intellectual disability, hypotonia, seizures, movement disorders, growth deficiency, cranioskeletal anomalies, sensory impairments, and systemic complications in SLC39A8-CDG.[1][9][10][12][17][18]

These steps are grounded in a combination of human clinical observations, laboratory data, in vitro functional studies, and animal models, with some links (such as specific glycoprotein targets and immune pathways) inferred rather than fully demonstrated experimentally.

### 6.2 Molecular pathways and glycosylation defects

At the molecular level, SLC39A8-CDG prominently involves the **N‑glycosylation pathway** in the Golgi apparatus. Glycosylation is the enzymatic process by which sugars are attached to proteins and lipids, and N‑glycosylation in particular involves the sequential addition and modification of oligosaccharides on asparagine residues as proteins transit through the endoplasmic reticulum and Golgi.[2][11] In SLC39A8-CDG, the early steps of N‑glycan assembly in the ER appear intact, but later steps of glycan processing and maturation in the Golgi are impaired due to reduced activity of β‑1,4‑galactosyltransferases, which require Mn as a cofactor.[2][11]

Park et al. (Hogrebe et al., 2015) showed that in SLC39A8 deficiency, transferrin glycosylation profiles reveal increased under-glycosylated species (asialo-, monosialo-, disialo-transferrin), indicating defective terminal glycan elongation and sialylation.[2] They concluded that decreased Mn concentrations reduce the affinity of β‑1,4‑galactosyltransferases for UDP-galactose, thereby impairing the addition of galactose residues to N‑glycans and leading to hypogalactosylation.[2] This is supported by the observation that dietary supplementation with galactose (with or without uridine) increases the intracellular UDP-galactose pool and can restore galactosylation and normalize transferrin glycosylation, even before Mn supplementation is introduced.[2][8][11] However, subsequent evidence has shown that while galactose can correct glycosylation patterns, it does not address the broader spectrum of Mn-dependent enzyme defects, including MnSOD and other metalloenzymes, underscoring that the primary lesion remains Mn deficiency rather than a direct defect in galactose metabolism.[11][13]

Park et al. (2018) and Mealer et al. further demonstrated that Mn supplementation normalizes glycosylation defects in SLC39A8-CDG patients.[11][15] Mealer et al. profiled plasma protein N‑glycans in two SLC39A8-CDG individuals before and after approximately one year of Mn sulfate therapy and observed that “the MALDI-TOF N-glycan profiles … showed reduced complexity of N-glycans, which was increased after 1 year of Mn supplementation”, indicating restoration of more highly branched, complex glycans.[15] They concluded that glycome alterations in SLC39A8-CDG are reversible and that even the common A391T variant produces similar but milder N‑glycan changes, suggesting a graded spectrum of SLC39A8 hypofunction.[15]

These findings situate SLC39A8-CDG within the broader family of **type II congenital disorders of glycosylation**, where defects occur in the processing and remodeling of N‑glycans rather than in their initial assembly.[2][11] However, as Eaton et al. argue, the CDG classification, while accurate for the glycosylation component, does not fully capture the disorder’s breadth, which also includes mitochondrial dysfunction and broader Mn-dependent enzymopathies.[13]

### 6.3 Mitochondrial dysfunction and oxidative stress

Beyond glycosylation, SLC39A8-CDG involves **mitochondrial dysfunction** driven by Mn deficiency in the mitochondrial matrix. Mn is an essential cofactor for mitochondrial superoxide dismutase (MnSOD, encoded by SOD2), which converts superoxide radicals to hydrogen peroxide, thereby protecting mitochondria from oxidative damage.[8][16] In SLC39A8 deficiency, reduced Mn uptake into cells and mitochondria leads to diminished MnSOD activity, accumulation of superoxide, oxidative damage to mitochondrial components, and impairment of oxidative phosphorylation.[8][16]

Riley et al. provided clinical and biochemical evidence for mitochondrial involvement in SLC39A8 deficiency. In one sibling, respiratory chain enzymology showed low complex IV and combined II+III activity in liver, borderline low complex IV activity in muscle, and reduced pyruvate dehydrogenase activity, consistent with mitochondrial dysfunction.[8] Brain MRI in both siblings displayed Leigh-like basal ganglia lesions, and cerebrospinal fluid lactate was elevated in one, supporting a diagnosis of a Leigh-like mitochondrial encephalopathy.[8] They hypothesized that reduced MnSOD activity due to Mn deficiency contributes to this phenotype alongside the glycosylation defect.[8]

Choi et al. confirmed this hypothesis in vitro. They found that expression of SLC39A8-WT increased mitochondrial Mn content and MnSOD activity, enhanced oxidative phosphorylation gene expression, and improved mitochondrial function, whereas expression of SLC39A8 mutants failed to do so and instead led to reduced MnSOD activity, lower mitochondrial Mn, decreased oxidative phosphorylation, and increased oxidative stress.[16] They concluded that “disease-associated hSLC39A8 mutations in both CDG type II and Leigh syndrome result in low levels of mitochondrial Mn, which are required for key mitochondrial enzymes, such as MnSOD”, and that these mutations “promote mitochondrial dysfunction and increased oxidative stress.”[16]

These mechanistic data provide a coherent explanation for the Leigh-like neuroimaging and biochemical phenotype in some SLC39A8-CDG patients, and they highlight that SLC39A8 deficiency lies at the intersection of CDGs and mitochondrial disorders.[8][13][16] They also suggest that Mn supplementation might, if given early enough, restore mitochondrial Mn levels and MnSOD activity, thereby preventing or reducing mitochondrial damage and associated neurologic manifestations.[11][13][15][16]

### 6.4 Other Mn-dependent enzymes and metabolic changes

In addition to β‑1,4‑galactosyltransferases and MnSOD, several other Mn-dependent enzymes are likely affected in SLC39A8-CDG, though direct evidence in humans is limited. The review on manganese neurotoxicity and transport disorders notes that Mn is a cofactor for enzymes such as arginase, pyruvate carboxylase, glutamine synthetase, and phosphoenolpyruvate carboxykinase, among others.[7] Animal models of Slc39a8 deficiency showed decreased activity of Mn-dependent arginase and reduced protein N‑glycosylation, accompanied by reduced Mn levels in blood and organ tissues.[7] These findings indicate that multiple Mn-dependent pathways are compromised, which could contribute to urea cycle disturbances, neurotransmitter metabolism abnormalities, and energy metabolism defects.

Elevated urinary xanthine in SLC39A8-CDG may reflect alterations in purine metabolism, potentially involving Mn-dependent enzymes in xanthine oxidation or mitochondrial purine catabolism.[10] Mitochondrial respiratory chain defects observed in some patients, particularly in complex IV and combined II+III, point toward secondary effects of Mn deficiency on the assembly or stability of respiratory complexes, possibly via oxidative damage to mitochondrial DNA, lipids, or proteins.[8][16]

Collectively, these metabolic changes underscore that SLC39A8-CDG is not solely a glycosylation defect but a broader **Mn-dependent multi-enzyme deficiency syndrome**, affecting diverse metabolic processes in a tissue-specific fashion.[7][8][10][13][16]

### 6.5 Cellular processes and tissue damage mechanisms

At the cellular level, SLC39A8-CDG affects several fundamental processes: protein glycosylation, mitochondrial energy metabolism, redox homeostasis, and possibly cell signaling pathways that depend on glycoprotein receptors.[2][7][8][11][16] Reduced glycosylation alters protein folding, trafficking, and stability in the secretory pathway, leading to mislocalization or degradation of key receptors and adhesion molecules, which in turn impairs cell–cell interactions, synaptic connectivity, and extracellular matrix organization.[2][11][18]

Mitochondrial dysfunction due to MnSOD deficiency and oxidative stress triggers a cascade of events, including mitochondrial swelling, loss of membrane potential, decreased ATP production, and activation of apoptotic pathways, particularly in neurons and glia that are highly dependent on oxidative phosphorylation.[7][8][16] In the developing brain, these processes can result in neuronal loss, impaired myelination, and atrophy of structures such as the cerebellum and basal ganglia.[7][8][18]

Tissue damage is mediated by oxidative stress, excitotoxicity (due to energetic failure), and possibly inflammation secondary to cell death. In the cerebellum, Purkinje cells and deep cerebellar nuclei may be particularly vulnerable, leading to ataxia and hypotonia, while corticospinal tract involvement yields spasticity.[7][8][18] In the basal ganglia, neuronal loss or dysfunction manifests as dystonia and other movement disorders. In skeletal tissues, defective glycosylation of matrix proteins and hormone receptors interferes with bone mineralization and growth plate function, leading to osteopenia and short stature.[2][9][12][18]

The immune system may be compromised through defective glycosylation of immunoglobulins and complement proteins, impairing pathogen recognition and clearance. However, detailed immunophenotyping in SLC39A8-CDG is lacking, and this proposed mechanism is extrapolated from other CDGs.[10][12][17]

### 6.6 Systems-level integration and multi-omics perspectives

At the systems level, SLC39A8-CDG can be viewed as a network perturbation wherein a single transporter defect propagates through metal ion homeostasis, glycosylation machinery, mitochondrial energetics, and redox signaling, ultimately manifesting as a complex neurodevelopmental and systemic phenotype.[2][7][8][10][11][13][16][18] Multi-omics data in this disease remain limited but are beginning to emerge.

Mealer et al. employed **glycomics** to profile plasma N‑glycans and showed that SLC39A8-CDG patients have increased precursor glycoforms and decreased complex, branched glycans, changes that are reversed by Mn supplementation.[15] These glycome signatures provide a molecular readout of the impact of SLC39A8 mutations on glycosylation at the organismal level and highlight the potential of glycomic biomarkers in monitoring treatment response.[11][13][15]

Transcriptomic or proteomic studies in human SLC39A8-CDG tissues have not been reported in the available sources, but Choi et al. performed expression analyses in cell lines, showing that SLC39A8-WT expression enhances the expression of oxidative phosphorylation machinery, whereas mutants do not, linking SLC39A8 function to mitochondrial gene expression patterns.[16] Metabolomic profiling beyond xanthine elevations has not been systematically undertaken in patients, though mitochondrial respiratory chain assays provide targeted metabolic insights.[8]

In animal models, global or liver-specific Slc39a8 knockout mice exhibit reduced Mn levels in blood and organs, decreased protein N‑glycosylation, and reduced activity of Mn-dependent arginase, corroborating the human pathophysiologic model.[7] These animal and cell-based studies collectively support the mechanistic steps outlined above and offer platforms for future integrative multi-omics investigations.

---

## 7. Anatomical Structures Affected

### 7.1 Organ-level involvement

SLC39A8-CDG is a multisystem disorder with predominant involvement of the central nervous system (CNS), but also affecting skeletal system, sensory organs, liver, kidney, and the immune system.[1][7][9][10][12][17][18] The CNS involvement includes cerebral cortex, cerebellum, basal ganglia, brainstem, and, likely, spinal cord and peripheral nerves to varying degrees. Neuroimaging consistently demonstrates cerebellar atrophy and, in some cases, cerebral cortical atrophy, particularly of the frontal lobes.[18][12][17] Patients with Leigh-like presentations exhibit bilateral symmetric basal ganglia lesions and sometimes brainstem involvement.[6][8]

The skeletal system is involved through short stature, limb undergrowth, cranial asymmetry or craniosynostosis, and osteopenia, indicating abnormalities in long bones, cranial bones, and vertebrae.[2][9][12][18] The liver may exhibit mild dysfunction and, in some cases, mitochondrial respiratory chain abnormalities, though overt liver failure is not a prominent feature.[8][10] The kidney participates in metal ion handling; renal proximal tubule cells express SLC39A8 and fail to reabsorb Mn and Zn in affected individuals, leading to increased urinary excretion.[5][7][18]

The visual system is affected mainly at the level of ocular motility (extraocular muscles, cranial nerve nuclei) and cortical visual pathways rather than primary retinal pathology, as evidenced by strabismus, nystagmus, and cortical blindness.[1][10][12][17] The auditory system, particularly the cochlea and auditory nerve, is implicated in sensorineural hearing impairment.[10][12][17] The immune system and hematopoietic organs may be functionally affected through glycosylation defects in immune cells and plasma proteins, contributing to recurrent infections.[10][12][17]

In an anatomical ontology framework, the primary organs involved correspond to the brain (including cerebrum, cerebellum, basal ganglia), spinal cord, bones of the skeleton (long bones, vertebrae, skull), liver, kidney, inner ear, and eyes. The MONDO:0014746 (SLC39A8 congenital disorder of glycosylation) disease entity thus maps to a wide array of UBERON anatomical structures; specific UBERON IDs are not provided in the available sources.

### 7.2 Tissue and cell types

At the tissue level, SLC39A8-CDG affects nervous tissue (neurons and glia), cartilage and bone (chondrocytes, osteoblasts, osteoclasts), epithelial tissues of intestine, liver, and kidney, and immune cells (lymphocytes, neutrophils, macrophages).[2][5][7][8][10][18] ZIP8 is expressed on the apical membrane of polarized epithelial cells in the intestine, liver, and kidney, suggesting that these tissues are primary sites of transporter activity and, thus, of Mn transport defects.[7] The consequences, however, are most pronounced in tissues that are heavily reliant on Mn-dependent enzymes, such as neurons for MnSOD and multiple glycosyltransferases.

Cell types particularly implicated in the neurologic phenotype include cortical pyramidal neurons, cerebellar Purkinje cells, deep cerebellar nuclear neurons, striatal medium spiny neurons, and oligodendrocytes responsible for myelination. Although specific cell-type vulnerabilities have not been dissected experimentally in SLC39A8-CDG, the pattern of clinical involvement and imaging findings suggests dysfunction in these populations.[7][8][18] In the skeletal system, chondrocytes at the growth plate and osteoblasts in trabecular and cortical bone are likely affected by impaired glycoprotein processing and altered signaling, leading to short stature and osteopenia.[2][9][12][18]

While the Cell Ontology (CL) provides standardized terms for these cell types, specific CL identifiers are not included in the available sources; hence, only descriptive labels are used here.

### 7.3 Subcellular localization and compartments

At the subcellular level, SLC39A8-CDG implicates several key compartments: the plasma membrane, Golgi apparatus, mitochondria, and, indirectly, the endoplasmic reticulum. SLC39A8/ZIP8 is a transmembrane protein that localizes to the plasma membrane of specific epithelial cells; NCBI Gene notes that the encoded protein is found in the plasma membrane and mitochondria.[4] Choi et al. showed that SLC39A8 expression enhances mitochondrial Mn levels, implying that Mn transported across the plasma membrane is subsequently trafficked to mitochondria, although ZIP8 itself is not necessarily localized to the mitochondrial inner membrane.[16]

The Golgi apparatus is central to the glycosylation defect; β‑1,4‑galactosyltransferases reside in Golgi cisternae and rely on Mn as a cofactor, so Mn deficiency in this compartment impairs N‑glycan processing.[2][11] Mitochondria are involved through MnSOD, which resides in the matrix and requires Mn for activity; Mn deficiency within mitochondria leads to oxidative stress and energy failure.[8][16]

The Gene Ontology cellular component terms corresponding to these subcellular structures (e.g., “plasma membrane”, “Golgi apparatus”, “mitochondrion”) are conceptually relevant but not explicitly enumerated with GO IDs in the sources at hand; thus, they are mentioned descriptively.

### 7.4 Lateralization and spatial patterns

Spatially, brain involvement in SLC39A8-CDG is typically bilateral and symmetric, especially in cerebellar atrophy and Leigh-like basal ganglia lesions.[6][8][18] Boycott et al. showed diffuse, symmetric cerebellar vermian and hemispheric atrophy on MRI.[18] Riley et al. and Sagri et al. documented bilateral basal ganglia hyperintensities on T2-weighted imaging.[6][8] These lesions are consistent with metabolic or mitochondrial encephalopathy rather than focal structural insults, supporting a systemic process affecting symmetric deep gray structures.

Cranial asymmetry and craniosynostosis represent exceptions in terms of lateralization, resulting from asymmetrical suture closure or skull growth, but these are developmental morphological features rather than lateralized organ pathology.[2][12] Limb shortness may be generalized or segmental but is not strongly lateralized. Hearing and visual impairments are usually bilateral, though asymmetry in severity may occur in individual cases.

---

## 8. Temporal Development

### 8.1 Age of onset and initial presentation

SLC39A8-CDG is predominantly a **congenital or infantile-onset** disorder. GeneReviews states that developmental delay and hypotonia become apparent in infancy, with feeding difficulties, poor weight gain, and growth deficiency presenting early in life.[10] Orphanet describes the disease as having “infantile onset of global developmental delay”.[9] GARD notes that SLC39A8-CDG is a rare genetic metabolic condition that “presents during infancy”.[12]

Initial presentations may vary. In some cases, infants present within the first months of life with hypotonia, feeding difficulties, failure to thrive, and cranial asymmetry, before seizures or other neurologic signs emerge.[2][10][18] In others, the first recognized symptom may be epileptic spasms or other seizures in early infancy, sometimes in the context of craniosynostosis and dwarfism.[2] In Leigh-like cases, developmental regression, loss of previously acquired skills, and new-onset seizures may herald disease onset in later infancy or early childhood, often coinciding with the appearance of basal ganglia lesions on MRI.[6][8]

The Eaton et al. cohort indicates that milder presentations, such as isolated ataxia, can emerge later in childhood, suggesting that the age at symptom onset may vary somewhat with disease severity and variant-specific residual function.[13] Nonetheless, even these milder forms reflect a chronic, probably congenital defect in Mn transport and glycosylation, with clinical manifestations becoming evident when developmental demands surpass impaired capacities.

### 8.2 Disease progression and natural history

The natural history of SLC39A8-CDG is still being elucidated, but available data suggest that, without targeted therapy, the disease tends to follow a **chronic, often progressive or at least non-improving course**, with accumulating neurological and systemic deficits.[2][8][10][18] In the Boycott et al. cohort, cerebellar atrophy appeared to progress over time in some individuals, with more severe atrophy in older siblings compared to younger ones, suggesting ongoing neurodegeneration.[18] Intellectual disability remained severe or profound in all cases, with limited motor and language acquisition.[18]

In the severe CDG cases described by Park et al., children experienced refractory infantile spasms and profound psychomotor retardation; one child died at a young age, illustrating high morbidity and mortality in the absence of etiologic treatment.[2] Leigh-like cases reported by Riley et al. and Sagri et al. showed progressive neurologic decline with accumulating basal ganglia lesions and, in at least one instance, elevated CSF lactate and worsening dystonia, again indicating a progressive course.[6][8]

However, the trajectory is not uniformly relentlessly progressive. Some individuals with SLC39A8-CDG appear to have a static or slowly progressive encephalopathy, with early developmental delay that plateaus into stable but severe disability without dramatic further deterioration.[10][13][18] The recent spectrum described by Eaton et al.—from profound Leigh-like presentations to isolated ataxia—suggests that progression rates vary widely depending on underlying biology and, crucially, on whether and when manganese therapy is initiated.[13]

### 8.3 Impact of treatment on temporal course

Manganese supplementation has transformed the temporal dynamics of SLC39A8-CDG in many reported cases. Park et al. (2018) reported that oral manganese therapy normalized transferrin glycosylation and improved clinical manifestations in two patients, with one experiencing major improvements in seizure control, motor skills, and hearing.[11] They wrote that “SLC39A8 deficiency is a severe inborn error of metabolism … [but] manganese supplementation is reported to lead to normalization of both transferrin glycosylation and other affected manganese-dependent enzymes and is associated with clinical improvement, especially improved seizure control in singular case reports.”[10][11]

Eaton et al. provide a broader perspective, noting that among sixteen individuals treated with manganese, “most achieved biochemical normalization and many demonstrated clinical improvement (most striking in one individual treated presymptomatically).”[13] Improvements included reduced seizure frequency, better sleep and alertness, improvement in ataxia, reduced irritability, and in some cases improved dystonia or movement disorder.[13] They report that no cases of manganese toxicity were observed clinically or on MRI, suggesting that well-monitored therapy can safely alter disease course.[13]

Notably, the one individual treated presymptomatically—identified presumably via family screening or early genetic testing—appeared to have a particularly favorable outcome, implying that early intervention during critical developmental windows may prevent or greatly attenuate structural brain damage and neurodevelopmental disability.[13] This observation introduces the concept of a **critical period** in which Mn-dependent processes in brain development are especially vulnerable, and during which Mn repletion can exert maximal protective effects.

Galactose supplementation, used in earlier protocols, can quickly normalize transferrin glycosylation but does not restore function of non-glycosylation Mn-dependent enzymes such as MnSOD.[2][8][13] Eaton et al. argue that “galactose supplementation alone is not an adequate treatment for SLC39A8-related manganese deficiency” and that it can mask the lack of terminal galactose on N-glycan analysis, preventing optimal Mn dose titration based on glycosylation patterns.[13] Consequently, current treatment paradigms view Mn supplementation as the primary etiologic therapy, with galactose reserved as an adjunct after Mn levels are normalized.

In summary, the temporal course of SLC39A8-CDG is highly dependent on treatment: untreated individuals often exhibit early-onset, severe, and sometimes progressive neurologic disease, while those receiving early and adequate Mn therapy can experience biochemical normalization and clinically meaningful stabilization or improvement, altering the natural history toward a more benign trajectory.[10][11][13][15]

---

## 9. Inheritance and Population Characteristics

### 9.1 Mode of inheritance and penetrance

SLC39A8-CDG is inherited in an **autosomal recessive** manner. OMIM, GeneReviews, Orphanet, and MedGen all explicitly state that CDG2N or SLC39A8-CDG is autosomal recessive, caused by homozygous or compound heterozygous mutations in SLC39A8.[1][3][5][9][10][17] Parents of affected individuals are obligate heterozygotes (carriers) and are typically asymptomatic, though some may carry common SLC39A8 hypomorphic variants associated with subtle Mn-related phenotypes in population studies.[15]

Penetrance for biallelic loss-of-function SLC39A8 variants appears to be high; all reported individuals with such genotypes have exhibited some degree of neurologic and systemic involvement.[2][5][8][10][13][18] There are no well-documented cases of asymptomatic individuals with clearly pathogenic biallelic SLC39A8 mutations, although phenotypic severity can vary widely. Age-dependent penetrance is less relevant given the early-onset nature of the disease; manifestations arise in infancy or early childhood in nearly all cases.[9][10][12]

### 9.2 Expressivity and genotype–phenotype correlations

Expressivity in SLC39A8-CDG is **markedly variable**, spanning a phenotypic spectrum from profound developmental encephalopathy with Leigh-like features and dwarfish skeletal dysplasia to relatively isolated ataxia.[2][8][10][13][18] Eaton et al. summarize that “SLC39A8-related manganese deficiency has a broad phenotypic spectrum, ranging from a profound Leigh-like presentation to isolated ataxia.”[13] Within families, some genotype–phenotype correlations have emerged. The p.Gly38Arg variant appears associated with severe intellectual disability, cerebellar atrophy, hypotonia, and short stature but with less prominent epilepsy in some Hutterite individuals.[18] Compound heterozygosity for p.Gly38Arg and p.Ile340Asn or p.Gly204Cys has been associated with more severe dwarfism, infantile spasms, and skull deformities.[2][5] The p.Cys113Ser variant has been linked to Leigh-like mitochondrial encephalopathy with basal ganglia lesions.[8][16]

However, the small number of cases and overlapping features across variants limit the strength of genotype–phenotype inferences. Modifier genes, environmental factors, and stochastic developmental events likely modulate expressivity. It is also notable that even within the same family, severity can vary, suggesting influences beyond the primary SLC39A8 alleles.[13][18]

### 9.3 Founder effects, consanguinity, and population distribution

Several lines of evidence indicate that founder effects and consanguinity play important roles in the occurrence of SLC39A8-CDG. Boycott et al. described multiple affected individuals in Hutterite families descended from a common ancestry, all homozygous for p.Gly38Arg.[18] Although haplotype analysis did not confirm a common founder between the Hutterite and Egyptian families carrying the same mutation, it is plausible that this variant arose independently or spread through genetic drift in more than one population.[5][18] The Hutterite community is known for founder effects in other autosomal recessive diseases, and consanguinity further amplifies the likelihood of homozygosity.

Riley et al.’s Lebanese siblings were born to consanguineous parents, and homozygosity mapping identified eight regions of homozygosity, including the SLC39A8 locus.[8] Sagri et al.’s case with p.Asn369Thr also involved consanguinity.[6] These reports underscore that SLC39A8-CDG is more likely to appear in communities with higher rates of consanguineous marriage or where a pathogenic variant has drifted to an appreciable carrier frequency.

In terms of geographic and ethnic distribution, reported cases span Hutterite individuals in North America, Egyptian families, Lebanese siblings, German and other European cases, and sporadic individuals from diverse backgrounds.[2][5][8][10][18] Orphanet and GeneReviews state that to date (up to around 2021), fifteen individuals have been described in the literature.[10] Eaton et al. expanded this number in their 2026 cohort, although the exact count is not provided in the available excerpt; they mention at least sixteen Mn-treated individuals, implying a total cohort size of two to three dozen at minimum.[13] Even with these additions, SLC39A8-CDG remains an ultra-rare disorder, likely with a prevalence far below 1 per million.

Sex distribution appears approximately equal; there is no suggestion of sex-linked factors. Age distribution reflects the early-onset nature; most reported individuals are children or adolescents, though at least one patient treated in late adolescence or adulthood has been described.[11][13][18]

Carrier frequency in the general population has not been systematically determined. Given the rarity of the disease, pathogenic alleles are expected to be exceedingly rare in outbred populations, though higher frequencies may occur in the Hutterite population and other communities with known founder variants or consanguinity.[5][18] The presence of common hypomorphic variants such as A391T in SLC39A8, which are associated with complex traits but not with classic SLC39A8-CDG, indicates that milder SLC39A8 functional variation is relatively frequent, but this does not translate into the severe recessive syndrome.[15]

---

## 10. Diagnostics

### 10.1 Clinical suspicion and diagnostic criteria

Diagnosis of SLC39A8-CDG relies on integrating clinical suspicion based on phenotype with targeted laboratory testing and molecular confirmation. GeneReviews outlines that the diagnosis should be considered in individuals with infantile-onset developmental delay or intellectual disability, hypotonia, dystonia or spasticity, seizures, growth deficiency, cranial or skeletal anomalies, ophthalmologic abnormalities (strabismus, cortical blindness), and sensorineural hearing loss, particularly if accompanied by biochemical evidence of Mn deficiency and glycosylation abnormalities.[1][10] Orphanet and GARD similarly suggest considering SLC39A8-CDG in infants with global developmental delay, severe intellectual disability, hypotonia, short stature, asymmetrical head shape, seizures, strabismus, recurrent infections, and osteopenia.[9][12]

GeneReviews specifies that “the diagnosis of SLC39A8-CDG is established in a proband with characteristic clinical features and suggestive laboratory findings (decreased whole blood manganese, elevated xanthine on urinary purines/pyrimidines, and evidence of altered glycosylation) by identification of biallelic pathogenic variants in SLC39A8 on molecular genetic testing.”[10] There are no formalized diagnostic criteria or scoring systems; rather, diagnosis is based on a combination of phenotype, key laboratory abnormalities, and genetic confirmation.

### 10.2 Laboratory tests and biomarkers

The core laboratory tests in diagnosing and monitoring SLC39A8-CDG include:

First, **measurement of blood manganese levels**. Whole blood or serum manganese is typically undetectable or profoundly decreased in affected individuals.[2][5][8][10][13] This finding is a strong clue when present in the context of neurologic disease. Zinc and sometimes iron levels may also be low, and urinary excretion of Mn and Zn may be elevated, indicating renal wasting.[5][18]

Second, **transferrin glycosylation analysis**. This can be performed by isoelectric focusing (IEF), high-performance liquid chromatography (HPLC), capillary zone electrophoresis, or mass spectrometry-based analysis. SLC39A8-CDG exhibits a type II CDG pattern with increased asialo-, monosialo-, disialo-, and trisialo-transferrin species.[1][2][10][13] Park et al. provided detailed transferrin IEF and HPLC profiles demonstrating severe dysglycosylation in their index case, and GeneReviews emphasizes this as a standard biomarker for CDGs.[2][10] N-glycan profiling of plasma proteins can further delineate the pattern, showing reduced complex, branched glycans and increased precursor structures, changes that reverse with Mn supplementation.[11][13][15]

Third, **urinary purine/pyrimidine analysis**, which often reveals elevated xanthine excretion.[10] While the mechanism for this finding is not fully resolved, it is considered a supportive biochemical marker in SLC39A8-CDG.[10]

Additional laboratory investigations may include liver function tests, which can be normal or show mild abnormalities; serum lactate; and targeted mitochondrial respiratory chain enzymology in liver or muscle biopsies, particularly in Leigh-like cases.[8][10] These latter tests are not diagnostic per se but contribute to the evaluation of mitochondrial involvement.

For monitoring therapy, Eaton et al. recommend repeated measurements of whole blood Mn and Zn, serum iron, and plasma N-glycan analysis to gauge biochemical normalization and avoid Mn toxicity.[13] They describe a protocol in which whole blood Mn is measured two weeks after each Mn dose escalation until normalized.[13]

### 10.3 Imaging and electrophysiologic studies

Neuroimaging plays an important diagnostic and monitoring role. Brain MRI in SLC39A8-CDG typically reveals cerebellar atrophy, which may be severe and diffuse, involving vermis and hemispheres.[18] Cerebral cortical atrophy, especially in the frontal lobes, may also be seen.[12][17][18] In patients with Leigh-like phenotypes, T2-weighted MRI demonstrates bilateral symmetric hyperintensities in the basal ganglia (e.g., putamen, caudate), sometimes with associated brainstem lesions, reminiscent of classical mitochondrial Leigh syndrome.[6][8] These findings should prompt a metabolic workup including Mn measurements and glycosylation studies, especially if standard mitochondrial gene panels are negative.

Spinal MRI, skeletal radiography, and bone densitometry may be employed to assess osteopenia, skeletal anomalies, and vertebral involvement, but are secondary in diagnostic priority.[10][12] Audiologic tests (e.g., brainstem auditory-evoked responses) and ophthalmologic examinations (e.g., visual-evoked potentials, funduscopy) help characterize sensory involvement but are not diagnostic for SLC39A8-CDG specifically.[10][12]

EEG may show hypsarrhythmia in infantile spasms or other epileptiform discharges; however, patterns are non-specific.[2][10] EMG and nerve conduction studies have not been systematically reported but could reveal peripheral neuropathy if present.

MRI is also used to monitor for potential manganese toxicity during therapy; basal ganglia T1 hyperintensities are a hallmark of Mn accumulation.[7] Eaton et al. report that no MRI signs of Mn toxicity were observed in their treated cohort, supporting the safety of their titrated supplementation regimen.[13]

### 10.4 Genetic testing strategies

Molecular confirmation of SLC39A8-CDG typically involves next-generation sequencing approaches. The initial identification of SLC39A8 mutations in Boycott et al. and Park et al. was via whole-exome sequencing in patients with unexplained neurodevelopmental syndromes and glycosylation defects.[2][18] Whole-exome sequencing (WES) or whole-genome sequencing (WGS) remain powerful diagnostic tools in infants and children with undiagnosed developmental and epileptic encephalopathies, cerebellar atrophy, or Leigh-like syndromes, especially when combined with metabolic testing.[8][10]

Once SLC39A8-CDG is suspected, single-gene sequencing or targeted gene panels encompassing CDG genes, Mn transporters (SLC39A8, SLC30A10, SLC39A14), and mitochondrial disease genes may be used. The U.S. Genetic Testing Registry (GTR) lists assays for SLC39A8 congenital disorder of glycosylation, although details are not fully provided in the search results.[17] ClinVar and OMIM identify specific pathogenic variants that can be used to design targeted familial testing and carrier screening.[5][14]

Chromosomal microarray, karyotyping, and FISH are not informative for SLC39A8-CDG, as structural rearrangements are not a known cause. Similarly, mitochondrial DNA sequencing would be expected to be normal, since the primary defect resides in a nuclear-encoded Mn transporter, although mtDNA damage may accrue secondarily.

Cascade testing in families of affected individuals, including parents and siblings, can identify carriers and allow for informed reproductive planning.[10] Prenatal diagnosis and preimplantation genetic testing are feasible when familial pathogenic variants are known.[10]

### 10.5 Omics-based and advanced diagnostics

Beyond standard gene sequencing and transferrin IEF/HPLC, advanced omics-based diagnostics are playing an increasing role. Plasma N‑glycan profiling by mass spectrometry provides a detailed signature of glycosylation abnormalities and has been shown to reflect SLC39A8 function on a continuum; in SLC39A8-CDG patients, complex branched N‑glycans are reduced and simpler precursor structures increased, changes that normalize with Mn supplementation.[11][13][15] This glycomic fingerprint may be more sensitive than transferrin IEF for subtle glycosylation changes and can be used to monitor treatment response.

Metabolomics approaches, including urine organic acid and purine/pyrimidine panels, detect elevated xanthine and other metabolites but have not yet been translated into disease-specific metabolomic signatures beyond existing targeted assays.[10] Transcriptomic and proteomic analyses could reveal broader changes in gene expression and protein abundance in Mn-dependent pathways but remain research tools.

Liquid biopsy concepts (e.g., cell-free DNA or RNA profiling) are not directly applicable to SLC39A8-CDG, which is not an oncologic or somatic mutation-driven disease. Epigenomic profiling has not been reported.

### 10.6 Differential diagnosis and screening considerations

Differential diagnosis for SLC39A8-CDG includes other CDGs, especially type II CDGs with abnormal transferrin glycosylation; mitochondrial disorders, particularly Leigh syndrome; other Mn transport disorders; and more common causes of developmental delay and cerebellar atrophy such as pontocerebellar hypoplasias, spinocerebellar ataxias, and perinatal hypoxic-ischemic injury.[2][7][8][10][18]

Among CDGs, SLC39A8-CDG is distinguished by undetectable blood manganese, sometimes low zinc, elevated urinary xanthine, and the combination of cerebellar atrophy and Leigh-like basal ganglia lesions.[2][8][10] Among mitochondrial disorders, SLC39A8-CDG can mimic Leigh syndrome radiologically and clinically, but Mn deficiency and CDG transferrin patterns are atypical for primary mitochondrial DNA or nDNA respiratory chain defects.[8][10] Among familial Mn transport disorders, SLC30A10 and SLC39A14 deficiencies cause hypermanganesemia with dystonia, parkinsonism, and liver disease; normal or elevated Mn in those conditions contrasts sharply with the hypomanganesemia of SLC39A8-CDG.[7]

Newborn screening for SLC39A8-CDG is not currently implemented in any jurisdiction. Potential screening modalities include dried blood spot Mn levels or glycosylation markers, but the ultra-low prevalence and lack of established cutoffs limit feasibility.[10][13] Targeted metabolic screening for transferrin glycosylation and Mn levels is recommended in any infant or child with unexplained severe developmental delay, dysmorphic features, cerebellar atrophy, or Leigh-like MRI findings.[2][8][10][13]

---

## 11. Outcome and Prognosis

### 11.1 Survival and mortality

Reliable survival statistics for SLC39A8-CDG are not available due to the small number of known cases and the relatively recent recognition of the disorder. However, early reports indicate that the disease can be life-limiting in its severe forms, especially in the absence of targeted treatment. In the severe infantile spasms and dwarfism cases described by Park et al., at least one child died early, though detailed survival data are not provided.[2] Leigh-like cases, by analogy with other mitochondrial encephalopathies, are at risk for early mortality due to respiratory failure, status epilepticus, or multi-organ involvement.[8][10]

In contrast, many individuals in the Boycott et al. cohort survived into childhood and adolescence, albeit with profound disabilities.[18] The advent of manganese supplementation has the potential to improve survival by stabilizing disease progression, reducing seizures and infections, and improving nutritional status, but long-term survival data post-treatment are still emerging.[11][13] No deaths attributable to Mn toxicity have been reported in treated SLC39A8-CDG patients.

### 11.2 Neurologic and functional outcomes

Neurologic outcomes in SLC39A8-CDG vary widely with severity and treatment timing. In untreated or late-treated severe cases, intellectual disability remains profound, with many individuals nonverbal and non-ambulatory.[2][10][18] Hypotonia, dystonia, and spasticity often result in wheelchair dependence and need for assistive devices. Cerebellar atrophy and basal ganglia damage limit motor learning and coordination.[7][8][18]

Manganese supplementation offers hope for improved functional outcomes, especially when initiated early. Eaton et al. report that in sixteen treated individuals, clinical improvements were observed in seizure frequency, alertness, motor function, and ataxia, although outcome measures were largely anecdotal and not systematically quantified.[13] Park et al. documented major clinical improvement in one patient, including improved seizure control, motor skills, and hearing, alongside normalized glycosylation.[11] Mealer et al. found that Mn therapy reversed N‑glycan abnormalities in two patients, suggesting that some aspects of the disease remain reversible even after symptom onset.[15]

Nonetheless, even with treatment, many patients retain significant developmental impairments, particularly if therapy is started after substantial neurologic damage has already occurred. The presymptomatic case in the Eaton cohort, who received Mn treatment before the onset of overt neurologic symptoms, appears to have experienced the most favorable outcome, supporting the concept that early or preemptive therapy can alter the trajectory toward better functional status.[13]

Quality of life is heavily impacted by cognitive impairment, movement disorders, epilepsy, sensory deficits, and the need for life-long support. Family burden and psychosocial stress are substantial. Formal quality-of-life assessments (e.g., EQ-5D, SF-36) have not been reported for this ultra-rare disease but would likely show severe limitations in multiple domains.

### 11.3 Prognostic factors

Several prognostic factors can be inferred from existing data:

First, **severity of the underlying genotype**, particularly degree of residual transporter activity, likely influences prognosis. Variants that completely abolish Mn transport (e.g., p.Gly38Arg, p.Cys113Ser) are associated with severe phenotypes, whereas milder missense changes with partial activity might underlie less severe presentations such as isolated ataxia.[13][16][18] However, direct genotype–phenotype correlations remain limited.

Second, **timing of diagnosis and initiation of manganese therapy** is a key modifiable prognostic factor. Early detection, especially in presymptomatic siblings or via family screening, allows intervention before irreversible neurodevelopmental damage occurs, improving the likelihood of near-normal development or mild impairment.[11][13][15] Delayed diagnosis and treatment, after years of untreated Mn deficiency, may lead to partial improvement but cannot fully reverse established structural brain abnormalities.

Third, **baseline disease severity** at the time of treatment initiation—measured by extent of cerebellar atrophy, presence of Leigh-like lesions, degree of intellectual disability, and presence of refractory epilepsy—likely predicts the degree of recoverable function. Severe, longstanding damage is less amenable to reversal even when biochemical abnormalities are corrected.

Fourth, **adherence to therapy and monitoring** affect outcomes; inadequate Mn doses may fail to normalize enzyme activities, whereas overtreatment risks Mn toxicity and new neurologic complications.[7][10][13]

Fifth, **presence of intercurrent illnesses and complications**, such as recurrent infections, malnutrition, and orthopedic problems, can influence survival and functional status.

Prognostic biomarkers under study include whole blood Mn levels, transferrin glycosylation patterns, plasma N‑glycome complexity, and perhaps MRI changes over time; normalization of these parameters under Mn therapy is correlated with clinical improvement in case reports but not yet formally validated as predictors of long-term outcomes.[11][13][15]

---

## 12. Treatment

### 12.1 Targeted pharmacologic therapy: manganese supplementation

The cornerstone of etiologic treatment in SLC39A8-CDG is **oral manganese supplementation**, typically as manganese sulfate, aimed at restoring systemic and cellular Mn levels, thereby reactivating Mn-dependent enzymes in glycosylation and mitochondrial function.[10][11][13][15] GeneReviews states that “manganese supplementation is currently the most effective treatment for SLC39A8-CDG … [and] is reported to lead to normalization of both transferrin glycosylation and other affected manganese-dependent enzymes and is associated with clinical improvement, especially improved seizure control in singular case reports.”[10]

Park et al. (2018) reported two patients treated with manganese sulfate, showing biochemical correction and major clinical improvement. They observed normalization of transferrin glycosylation and improved function of Mn-dependent enzymes, accompanied by better motor skills, reduced seizures, and improved hearing in at least one patient.[11] Mealer et al. followed two SLC39A8-CDG patients treated with Mn sulfate for about a year and showed that plasma N‑glycan profiles shifted from reduced complexity and branching to near-normal patterns, confirming that Mn supplementation reverses glycosylation defects.[15]

Eaton et al. present the most detailed description of Mn dosing and titration. They propose starting with 0.8 mg elemental manganese three times daily and increasing by increments of 0.16 mg per dose, measuring whole blood Mn levels two weeks after each increase until reaching the laboratory’s normal range.[13] They emphasize that early treatment protocols which used galactose without Mn were suboptimal, and that galactose can mask glycosylation abnormalities, making Mn dose titration more difficult.[13] They advocate for a treatment regimen of manganese sulfate supplementation and monitoring via whole blood Mn, whole blood Zn, serum iron, and plasma N‑glycan analysis, arguing that “galactose supplementation alone is not an adequate treatment for SLC39A8-related manganese deficiency.”[13]

GeneReviews suggests that manganese sulfate doses up to 20 mg/kg body weight per day have been used, noting that Mn sulfate is preferable due to its high solubility and availability at pharmaceutical grade.[10] No cases of Mn toxicity were detected clinically or on brain MRI in the Eaton et al. cohort, despite sustained supplementation and normalization of blood Mn levels.[13] Nonetheless, vigilance is warranted, as Mn overload can cause extrapyramidal symptoms and basal ganglia T1 hyperintensities in other conditions.[7]

From an NCIT clinical-intervention perspective, manganese supplementation corresponds to an elemental micronutrient replacement therapy, though a specific NCIT identifier for Mn sulfate therapy could not be confirmed in the available sources.

### 12.2 Adjunctive therapy: galactose and uridine

Before recognition of Mn supplementation as the key etiologic therapy, some SLC39A8-CDG patients received **oral galactose and uridine** to increase intracellular UDP-galactose pools and thereby enhance the activity of residual Mn-depleted β‑1,4‑galactosyltransferases.[2][8] Hogrebe et al. showed that dietary supplementation with galactose alone, or in combination with uridine, improved galactosylation and normalized transferrin glycosylation within 14 days, presumably by increasing substrate availability for galactosyltransferases despite their reduced affinity under Mn deficiency.[2] Riley et al. used oral galactose and uridine in their Leigh-like case and noted improvement in transferrin isoforms, with Mn supplementation added later.[8]

However, Eaton et al. caution that galactose supplementation alone is insufficient because it does not correct the function of other Mn-dependent enzymes such as MnSOD, and it can “mask the lack of terminal galactose on N-glycan analysis, leading to normalization of N-glycan analysis without addressing the primary enzyme defect.”[13] As a result, early protocols that relied solely on galactose have been supplanted by Mn-focused regimens. GeneReviews suggests adding galactose supplementation only after an adequate Mn dose has been identified and Mn levels have normalized, to avoid confounding N‑glycan-based titration.[10][13]

Thus, galactose and uridine are now best considered **adjunctive therapies** that can fine-tune glycosylation once Mn deficiency is corrected, rather than primary treatments. They may be particularly useful in cases where, despite normalized Mn levels, residual hypogalactosylation persists due to partial enzyme dysfunction or other factors.[2][8][10][13]

### 12.3 Symptomatic and supportive management

In addition to etiologic therapy, SLC39A8-CDG requires comprehensive symptomatic and supportive care tailored to each patient’s manifestations.[1][9][10][12][17] Standard antiepileptic drugs are used to control seizures, with choice guided by seizure type and comorbidities, though some individuals may have refractory epilepsy.[2][8][10] Movement disorders such as dystonia and spasticity may be managed with physical therapy, oral medications (e.g., baclofen, benzodiazepines), botulinum toxin injections, or, rarely, surgical interventions such as selective dorsal rhizotomy or deep brain stimulation, though such approaches have not been systematically reported in this condition.[10][12]

Nutritional support is critical, especially for infants with feeding difficulties and failure to thrive. High-calorie formulas, feeding therapy, and, if necessary, gastrostomy tube placement help maintain adequate growth and medication administration.[10][12] Orthopedic management addresses contractures, scoliosis, and fractures associated with osteopenia and immobility. Sensory impairments are addressed with hearing aids, speech and language therapy, low-vision services, and augmentative communication devices.[10][12][17]

Developmental and educational services, including physiotherapy, occupational therapy, and special education, are essential to maximize functional potential and quality of life. Psychological and social support for families is also important, given the chronic and demanding nature of caregiving.

### 12.4 Experimental and future therapies

At present, there are no gene therapy, RNA-based, or cell-based therapies in clinical trials specifically for SLC39A8-CDG. However, the clear monogenic nature of the disease and the availability of accessible diagnostic biomarkers (Mn levels, glycosylation profiles) make SLC39A8 an attractive candidate for future gene-replacement or gene-editing approaches, particularly if targeted to the liver and intestine to restore systemic Mn homeostasis.[5][7][10][16]

Pharmacologic chaperones that stabilize residual mutant ZIP8 protein or small molecules that enhance alternative Mn transport pathways could also be envisioned, though none have been developed. Lessons from SLC30A10 and SLC39A14 disorders, and from environmental Mn toxicity studies, could inform such strategies.[7]

For now, research focuses on optimizing Mn supplementation regimens, defining long-term safety and efficacy, exploring the benefits of presymptomatic treatment, and refining adjunctive therapies such as galactose. Prospective, multicenter natural history and treatment studies would greatly aid in establishing standardized care pathways.

---

## 13. Prevention

### 13.1 Primary prevention: reducing disease occurrence

Primary prevention of SLC39A8-CDG centers on **genetic counseling** and reproductive options for at-risk families, as environmental measures cannot prevent a monogenic recessive disorder. GeneReviews recommends that once pathogenic SLC39A8 variants are identified in a family, carrier testing should be offered to parents, siblings, and other at-risk relatives to inform reproductive decisions.[10] Couples in which both partners are carriers have a 25% risk of having an affected child with each pregnancy, a 50% chance of having a carrier child, and a 25% chance of having a non-carrier child.

Reproductive options include prenatal diagnosis via chorionic villus sampling or amniocentesis followed by targeted SLC39A8 mutation analysis, and preimplantation genetic testing (PGT) in the context of in vitro fertilization to select embryos free of biallelic pathogenic variants.[10] These interventions can prevent the birth of affected children in known high-risk families, effectively reducing disease incidence in that lineage.

Population-level carrier screening for SLC39A8-CDG is not currently recommended, given the disease’s extreme rarity. However, community-specific carrier screening might be considered in populations with known founder variants and high consanguinity, such as certain Hutterite communities, particularly if the local carrier frequency and disease burden justify it.[5][18]

### 13.2 Secondary prevention: early detection and intervention

Secondary prevention involves **early detection of SLC39A8-CDG before irreversible damage occurs**, followed by prompt initiation of Mn supplementation. While no newborn screening programs currently include SLC39A8-CDG, increasing awareness among neonatologists and pediatricians of its presentation and treatability can promote earlier diagnosis.

In families with known SLC39A8-CDG, testing of newborn siblings for familial mutations (via cord blood or early postnatal testing) enables presymptomatic diagnosis and immediate Mn therapy, as illustrated in the Eaton et al. cohort where one presymptomatic individual had particularly favorable outcomes.[13] More broadly, screening of infants and children with unexplained developmental delay, cerebellar atrophy, or Leigh-like MRI lesions for blood Mn levels, transferrin IEF, and SLC39A8 variants constitutes targeted secondary prevention.

Emerging technologies, such as high-throughput transferrin glycosylation assays or even N‑glycome profiling from dried blood spots, might someday facilitate broader metabolic screening for CDGs including SLC39A8-CDG, but such approaches remain in research stages.[11][13][15]

### 13.3 Tertiary prevention: preventing complications in affected individuals

Tertiary prevention in SLC39A8-CDG aims to **prevent or mitigate disease complications** and improve quality of life in diagnosed individuals. The central tertiary preventive measure is sustained, well-monitored Mn supplementation to maintain normal Mn levels and enzyme activities, thereby minimizing ongoing neurologic damage, controlling seizures, and supporting growth and motor development.[10][11][13][15]

Additional tertiary preventive strategies include vaccination and infection-control measures to reduce the burden of recurrent infections; early physical and occupational therapy to prevent contractures and maintain joint mobility; nutritional interventions to prevent malnutrition and further skeletal demineralization; and regular monitoring of bone mineral density and orthopedic health to prevent fractures and deformities.[10][12][17]

Genetic counseling also serves as a tertiary prevention measure by informing affected adults and carrier siblings about recurrence risks, allowing them to make informed reproductive choices and potentially avoid future cases.

Public health measures such as environmental control of Mn exposure are less directly relevant to SLC39A8-CDG prevention, given that the primary issue is deficiency rather than toxicity; however, avoiding additional Mn-related neurotoxic exposures is prudent, particularly in individuals receiving Mn supplementation.[7][13]

---

## 14. Other Species and Natural Disease

### 14.1 SLC39A8 and Mn transport in other species

SLC39A8 is conserved across vertebrate species, with orthologous genes identified in mice, rats, and other mammals, as well as in some non-mammalian organisms.[7][16] NCBI Gene lists SLC39A8 orthologs in multiple species, reflecting evolutionary conservation of metal transport functions.[4] In mice, Slc39a8 encodes the orthologous ZIP8 transporter, which mediates Mn uptake in liver, intestine, and kidney similarly to human SLC39A8.[7][16]

The NCBITaxon ontology classifies humans as NCBITaxon:9606 (Homo sapiens), and while SLC39A8 orthologs presumably exist in other NCBItaxon entities such as Mus musculus and Rattus norvegicus, specific cross-species disease annotations for SLC39A8 deficiency are limited to experimental models rather than naturally occurring veterinary cases.

### 14.2 Natural disease in animals

Natural, spontaneous SLC39A8 deficiency has not been reported as a recognized disease in companion animals or livestock in the available literature.[7] Online Mendelian Inheritance in Animals (OMIA) and veterinary disease databases have not, to date, catalogued an SLC39A8-related congenital disorder of glycosylation in non-human species, suggesting either that it is exceedingly rare or that it has not been recognized or genetically characterized.

Nonetheless, manganese deficiency as a nutritional problem has been observed in animals, particularly in poultry and livestock receiving Mn-deficient feed, with skeletal deformities, impaired growth, and reproductive issues, paralleling some aspects of SLC39A8-CDG but arising from environmental rather than genetic causes.[7] These conditions underscore the importance of Mn in skeletal and metabolic health across species but are mechanistically distinct from SLC39A8-CDG.

### 14.3 Comparative pathology and evolutionary conservation

Comparative studies of Slc39a8 knockout mice illuminate the pathophysiologic impact of SLC39A8 deficiency in a controlled setting. As noted in the manganese neurotoxicity review, both global and liver-specific Slc39a8 knockout mice show blood and tissue Mn reductions, decreased protein N‑glycosylation, and reduced activity of Mn-dependent arginase.[7] These findings mirror key human phenotypes (hypomanganesemia, glycosylation defects) and support the translational relevance of mouse models, though mice may not exhibit the full spectrum of neurologic manifestations seen in humans.

From an evolutionary standpoint, the conservation of SLC39A8 and its role in Mn transport across species underscores the ancient and fundamental importance of Mn as a micronutrient and cofactor. Species differences in Mn transporter expression patterns and redundancy may explain why spontaneous SLC39A8 deficiency has not been widely observed in animals; alternative transporters or compensatory pathways might mitigate the impact of Slc39a8 mutations in some species or strains.

Zoonotic transmission is not applicable to SLC39A8-CDG, as it is a non-infectious, inherited metabolic disease. Cross-species susceptibility refers only to the potential for similar genetic disorders in other species, which remains a topic for further veterinary genetic research.

---

## 15. Model Organisms

### 15.1 Mouse models of Slc39a8 deficiency

Mouse models have been instrumental in elucidating the role of SLC39A8/Slc39a8 in Mn metabolism and glycosylation. A study cited in the manganese neurotoxicity review investigated both global and liver-specific Slc39a8 knockout mice.[7] These mice exhibited reduced Mn levels in blood and organ tissues, decreased protein N‑glycosylation, and reduced activity of the Mn-dependent enzyme arginase, demonstrating that loss of Slc39a8 function leads to Mn deficiency and downstream enzymatic defects similar to those seen in human SLC39A8-CDG.[7]

Phenotypically, global Slc39a8 knockout mice displayed growth retardation, anemia, and other systemic abnormalities, though detailed neurologic phenotyping was not fully described in the review. Liver-specific knockout mice allowed investigators to dissect the role of hepatic Slc39a8 in Mn reuptake from bile and its impact on systemic Mn homeostasis and liver function.[7] These models recapitulate key biochemical aspects of the human disease (hypomanganesemia, glycosylation defects) and provide platforms for studying tissue-specific contributions and therapeutic interventions.

### 15.2 Cellular models and in vitro systems

Choi et al. developed cell-based models by expressing wild-type and mutant hSLC39A8 in cultured cells to assess Mn uptake and mitochondrial function.[16] These in vitro systems demonstrated that hSLC39A8-WT expression increased Mn uptake, enhanced mitochondrial Mn levels, and boosted MnSOD activity, while disease-associated mutants lacked these effects and instead induced oxidative stress and mitochondrial dysfunction.[16] These findings provide mechanistic proof-of-concept that SLC39A8 mutations cause Mn transport defects and mitochondrial pathology at the cellular level.

Cellular models of glycosylation defects in SLC39A8-CDG have not been extensively reported, but patient-derived fibroblasts and lymphoblasts could in principle be used to assess N‑glycan processing, response to Mn and galactose supplementation in vitro, and changes in Mn-dependent enzyme activities. Limited data suggest that patient cells show reduced Mn content and altered glycosylation patterns, although most detailed glycosylation analyses have been performed on serum proteins rather than cultured cells.[2][11][15]

### 15.3 Model limitations and applications

While mouse and cell models reproduce key aspects of Mn deficiency and glycosylation defects, they may not fully capture the complex neurodevelopmental and systemic phenotype of SLC39A8-CDG in humans. Species differences in brain development, glycosylation patterns, and transporter expression can limit translational extrapolation. For example, cerebellar atrophy and Leigh-like basal ganglia lesions have not yet been described in Slc39a8 knockout mice, though detailed neuroimaging and histologic studies might reveal subtler changes.[7] Additionally, the global knockout may cause embryonic lethality or severe non-neurologic phenotypes that complicate the study of specific neurologic outcomes.

Despite these limitations, model organisms are invaluable for testing hypotheses about Mn transport, enzymatic dependencies, and treatment strategies. Slc39a8 knockout mice and hSLC39A8-expressing cell lines can be used to:

Investigate the kinetics and tissue distribution of Mn uptake under different dietary conditions and Mn supplementation regimens; study the effects of Mn deficiency and repletion on glycosylation, mitochondrial function, and oxidative stress in various tissues; explore potential pharmacologic enhancers of Mn uptake or alternative transport pathways; and assess the safety and efficacy of long-term high-dose Mn supplementation, including brain Mn accumulation and neurotoxicity.[7][11][13][16]

Future models might include conditional knockouts restricted to neural tissues, allowing finer dissection of SLC39A8’s role in specific brain regions and developmental stages, as well as human induced pluripotent stem cell (iPSC)–derived neurons or organoids from SLC39A8-CDG patients to model human-specific aspects of neurodevelopment and glycosylation.

---

## Conclusion

SLC39A8-CDG (MONDO:0014746, OMIM:616721) is a recently recognized, ultra-rare, autosomal recessive disorder caused by biallelic loss-of-function variants in SLC39A8, encoding the divalent metal transporter ZIP8, a major route for cellular and systemic manganese uptake.[1][3][5][7][10][17][18] Its core pathophysiology consists of profound Mn deficiency due to defective ZIP8-mediated transport, leading to reduced activity of Mn-dependent enzymes, most notably β‑1,4‑galactosyltransferases in the Golgi and mitochondrial MnSOD, yielding a combined phenotype of type II congenital disorder of glycosylation and mitochondrial dysfunction.[2][8][11][16]

Clinically, SLC39A8-CDG manifests with infantile-onset global developmental delay, severe to profound intellectual disability, muscular hypotonia, variable movement disorders (dystonia, spasticity, ataxia), epilepsy, growth deficiency and short stature, cranial and skeletal anomalies, ophthalmologic manifestations including strabismus and cortical blindness, sensorineural hearing impairment, recurrent infections, and osteopenia.[1][9][10][12][17][18] Neuroimaging reveals cerebellar atrophy and, in some patients, Leigh-like bilateral basal ganglia lesions, reflecting both glycosylation and mitochondrial disturbances.[6][8][18] Biochemically, affected individuals have undetectable or very low blood Mn, low or low-normal Zn, elevated urinary excretion of Mn and Zn, elevated urinary xanthine, and a type II transferrin CDG pattern with hypogalactosylated N‑glycans.[2][5][8][10][11][13][15][18]

Crucially, SLC39A8-CDG is among the few CDGs that are **amenable to targeted, disease-modifying therapy**. Oral manganese sulfate supplementation, titrated to normalize whole blood Mn and monitored with glycosylation and N‑glycan markers, can restore Mn-dependent enzyme activities, normalize transferrin glycosylation, and improve mitochondrial function.[10][11][13][15][16] Clinical benefits include decreased seizure frequency, improved alertness and sleep, better motor function and ataxia, and, in some cases, improved hearing and movement disorders. Early and especially presymptomatic treatment appears to confer the greatest benefit, potentially preventing severe neurologic damage.[11][13][15] While galactose and uridine supplementation can correct glycosylation patterns by increasing UDP-galactose pools, they do not address non-glycosylation Mn-dependent enzymes and are now considered adjuncts rather than primary therapy.[2][8][10][13]

Epidemiologically, SLC39A8-CDG is extremely rare, with fewer than a few dozen confirmed cases worldwide, often arising in consanguineous families or founder populations such as the Hutterites.[5][10][13][18] Penetrance is high for biallelic loss-of-function variants, but expressivity ranges from profound Leigh-like encephalopathy to isolated ataxia, influenced by variant-specific residual activity, genetic background, and treatment timing.[10][13][18] The common hypomorphic SLC39A8 p.Ala391Thr variant in the general population, associated with schizophrenia and altered N‑glycans, illustrates that SLC39A8 function exists on a continuum, with SLC39A8-CDG representing the extreme severe end.[15]

From a mechanistic standpoint, SLC39A8-CDG exemplifies how a defect in a micronutrient transporter can propagate through metal homeostasis, post-translational modification pathways, mitochondrial energetics, and redox balance to produce a complex neurodevelopmental syndrome.[2][7][8][11][16][18] It bridges multiple conceptual categories—trace element deficiency, congenital disorders of glycosylation, and mitochondrial disease—challenging traditional nosologic boundaries and underscoring the need for integrative, system-level thinking in rare disease biology.[7][8][10][13][16]

Looking forward, key priorities include expanding case identification and natural history data; refining Mn supplementation protocols and long-term safety monitoring; elucidating genotype–phenotype correlations and potential modifier factors; exploring the benefits of newborn or early targeted screening in high-risk families; and developing advanced model systems (animal and cellular) to better understand cell-type-specific vulnerabilities and to test future therapies.[7][10][11][13][16][18] As our understanding of SLC39A8-CDG deepens, it may also inform broader questions about Mn biology, glycosylation in brain development, and the role of common SLC39A8 variants in complex diseases, providing a vivid example of how insights from a rare Mendelian disorder can illuminate fundamental aspects of human physiology and pathophysiology.[2][7][8][11][15][16]

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 6 |
| Resolved | 6 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| References weighed for topical relevance | 6 |
| On topic | 6 |
| Off topic | 0 |

All extracted references resolved successfully.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 5 |
| Resolved | 2 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 0 |
| Not in the configured ontologies | 3 |
| Terms whose name was checked | 2 |
| Terms named correctly | 1 |
| Terms named as a **different** term | 0 |
| Terms whose name is worth a second look | 1 |

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `MONDO:0014746` (4 mentions) - the report calls it "SLC39A8 congenital disorder of glycosylation"; MONDO calls it **SLC39A8-CDG**, and lists "congenital disorder of glycosylation type 2n" among its other names

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `ORPHA:468699` (2 mentions), reported as "SLC39A8-CDG"
- `OMIM:616721` (2 mentions)
- `OMIM:608732` (1 mention)

2 of 5 terms resolved to a current term; the rest could not be looked up either way.