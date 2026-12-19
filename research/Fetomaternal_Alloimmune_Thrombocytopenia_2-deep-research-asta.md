---
provider: asta
model: Asta Scientific Corpus Retrieval
cached: false
start_time: '2026-12-04T19:49:03.183066'
end_time: '2026-12-04T19:49:11.636210'
duration_seconds: 8.45
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Fetomaternal Alloimmune Thrombocytopenia 2
  mondo_id: MONDO:0980724
  category: Complex
  causal_genes: ITGA2B
  omim_id: OMIM:621266
  synonyms: FMAIT2; ITGA2B-associated fetal and neonatal alloimmune thrombocytopenia;
    HPA-3-mediated fetal and neonatal alloimmune thrombocytopenia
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
requested_provider: claude_code
provider_attempts:
- provider: claude_code
  succeeded: false
  error_type: ProviderQuotaError
  remedy: the plan's usage limit is spent
  retryable: false
- provider: asta
  succeeded: true
citation_count: 18
reference_validation:
  total_references: 31
  verified: 31
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  relevance_assessed: 31
  on_topic: 21
  off_topic: 1
  off_topic_references:
  - DOI:10.29315/GM.V4I4.84
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 0
  verified: 0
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
- **Disease Name:** Fetomaternal Alloimmune Thrombocytopenia 2
- **MONDO ID:** MONDO:0980724 (if available)
- **Causal gene(s):** ITGA2B
- **OMIM:** OMIM:621266
- **Synonyms:** FMAIT2; ITGA2B-associated fetal and neonatal alloimmune thrombocytopenia; HPA-3-mediated fetal and neonatal alloimmune thrombocytopenia
- **Category:** Complex

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Fetomaternal Alloimmune Thrombocytopenia 2** covering all of the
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


## Output

# Asta Literature Retrieval: Disease Characteristics Research Template Target Disease Disease Name: Fetomaternal Alloimmune Thrombocytopenia 2 MON...

This report is retrieval-only and is generated directly from Asta results.

- Papers retrieved: 18
- Snippets retrieved: 20

## Relevant Papers

### [1] Successful management of neonatal alloimmune thrombocytopenia in the second pregnancy: a case report
- Authors: F. Conti, Sergio Hibner, Thiago Henrique Costa, M. Dezan, M. Aravechia et al.
- Year: 2014
- Venue: Einstein
- URL: https://www.semanticscholar.org/paper/6ced7ecf1874467f26da1165a5f09dd83ee14cc3
- DOI: 10.1590/S1679-45082014RC2729
- PMID: 24728253
- PMCID: 4898246
- Citations: 3
- Summary: A case of neonatal alloimmune thrombocytopenia in the second pregnancy affected is reported and diagnosis, management and the clinical importance of this disease are discussed.
- Evidence snippets:
  - Snippet 1 (score: 0.912)
    > ABSTRACT Neonatal alloimmune thrombocytopenia is a serious disease, in which the mother produces antibodies against fetal platelet antigens inherited from the father; it is still an underdiagnosed disease. This disease is considered the platelet counterpart of the RhD hemolytic disease of the fetus and newborn, yet in neonatal alloimmune thrombocytopenia the first child is affected with fetal and/or neonatal thrombocytopenia. There is a significant risk of intracranial hemorrhage and severe neurological impairment, with a tendency for earlier and more severe thrombocytopenia in subsequent pregnancies. This article reports a case of neonatal alloimmune thrombocytopenia in the second pregnancy affected and discusses diagnosis, management and the clinical importance of this disease.

### [2] Intracranial Hemorrhage and Autoimmune Thrombocytopenia in a Neonate
- Authors: A. Becocci, Cristina Felice-Civitillo, Méryle Laurent, F. Boehlen, R. de Luca et al.
- Year: 2018
- Venue: Child Neurology Open
- URL: https://www.semanticscholar.org/paper/c7baf2bb587569339c443a5daf611c1348da1228
- DOI: 10.1177/2329048X18768693
- PMID: 29662916
- PMCID: 5894894
- Citations: 4
- Summary: The authors report the case of a boy born to a mother affected by autoimmune thrombocytopenia, who presented with severe thROMbocy topenia at birth and developed intracranial hemorrhage despite mild maternal throm bocytopensia at delivery and a prompt preventive treatment of the newborn.
- Evidence snippets:
  - Snippet 1 (score: 0.844)
    > Fetal and neonatal immune thrombocytopenia is caused by maternal immunoglobulin G crossing the placenta and destroying fetal platelets. Two main forms are described. The autoimmune condition is related to maternal immune thrombocytopenia, while the alloimmune form, commonly named fetal and neonatal alloimmune thrombocytopenia, is due to transplacental passage of specific antibodies against fetal platelets exhibiting antigens inherited from the father. 2][3][4] The authors describe here the case of a male newborn with early onset of severe autoimmune thrombocytopenia complicated by symptomatic neonatal intracranial hemorrhage.

### [3] Fetal and neonatal alloimmune thrombocytopenia
- Authors: Unknown authors
- Year: 2020
- Venue: Definitions
- URL: https://www.semanticscholar.org/paper/d553e0ad184c4bef10cfca1852fafe10326b0b6e
- DOI: 10.32388/5m617a
- Summary: Pathogenesis is analogous to that of haemolytic disease of the newborn due to red cell antigen–antibody incompatibility, and may result in serious and potentially life‐threatening bleeding in the fetus or neonate.
- Evidence snippets:
  - Snippet 1 (score: 0.834)
    > Fetal alloimmune thrombocytopenia (FAIT) Neonatal alloimmune thrombocytopenia (NAIT)
  - Snippet 2 (score: 0.770)
    > Description and Diagnostic Criteria Fetal alloimmune thrombocytopenia (FAIT) and neonatal alloimmune thrombocytopenia (NAIT) develops because of maternal sensitisation to fetal platelets that possess a paternally inherited antigen. In Caucasians, the antigen is human platelet antigen (HPA) 1a in 80 percent of cases and HPA‐5b in 15 percent, but other antigens are also implicated. The mother’s antibodies cross the placenta and coat the baby’s platelets, with accelerated platelet clearance leading to thrombocytopenia. This may result in serious and potentially life‐threatening bleeding in the fetus or neonate. Pathogenesis is analogous to that of haemolytic disease of the newborn due to red cell antigen–antibody incompatibility.

### [4] Transfusing HPA-mismatched platelets to mimic fetomaternal hemorrhage elicits fetal/neonatal alloimmune thrombocytopenia
- Authors: Hui-Ying Zhi, D. Sheridan, P. Newman, D. Newman
- Year: 2026
- Venue: Blood
- URL: https://www.semanticscholar.org/paper/851081006f87902e62fcfa0f92d4a3b744240c24
- DOI: 10.1182/blood.2025030962
- PMID: 41812187
- PMCID: 13292503
- Citations: 2
- Summary: In utero FMH is identified as a potential trigger for maternal alloimmunization to fetal HPA-1a and proof of concept that prophylactic administration of HPA-1a-specific antibodies may safely and effectively prevent FMH-induced FNAIT in at-risk pregnancies is provided.
- Evidence snippets:
  - Snippet 1 (score: 0.827)
    > Transfusing HPA-mismatched platelets to mimic fetomaternal hemorrhage elicits fetal/neonatal alloimmune thrombocytopenia

### [5] Antenatal management of the thrombocytopenias.
- Authors: J. Menell, J. Bussel
- Year: 1994
- Venue: Clinics in perinatology
- URL: https://www.semanticscholar.org/paper/6b27fa2612f6d7f2ef9a591d58a94a1b806fde66
- DOI: 10.1016/S0095-5108(18)30333-6
- PMID: 7982336
- Citations: 17
- Summary: Thrombocytopenia, the most common hemostatic disease of the newborn, can now be safely identified and treated antenatally to prevent life-threatening fetal and neonatal hemorrhage, including alloimmune and autoimmune mechanisms.
- Evidence snippets:
  - Snippet 1 (score: 0.797)
    > Thrombocytopenia, the most common hemostatic disease of the newborn, can now be safely identified and treated antenatally to prevent life-threatening fetal and neonatal hemorrhage. This article focuses on the fetal thrombocytopenias with emphasis on the most common causes, the immune thrombocytopenias, including alloimmune and autoimmune mechanisms. The clinical presentation and differential diagnosis are discussed briefly.

### [6] Plaquetopenia neonatal aloimune: apresentação de dois casos clínicos com revisão da literatura
- Authors: D. Kalman, E. M. de Albuquerque Diniz, T. Grossman, J. Alfano, Gabriel A. Brasil Ventura et al.
- Year: 2010
- Venue: Unknown venue
- URL: https://www.semanticscholar.org/paper/102e08319334f4211f66cf6d1b87b56d052c0dc3
- DOI: 10.11606/ISSN.1679-9836.V89I2P88-92
- Citations: 1
- Summary: The authors perform a review about the subject, discussing the importance of the early diagnosis and emphasizing the need for populational parameters regarding the identification of platelet antigens in the authors' environment.
- Evidence snippets:
  - Snippet 1 (score: 0.795)
    > Neonatal Alloimmune Thrombocytopenia (NAT) is a disease characterized by the presence of maternal IgG antibodies against a fetal platelet antigen, resulting in the destruction of the fetal platelets and, consequently, thrombocytopenia. In neonatal alloimmune thrombocytopenia, the newborn carries a paternal platelet antigen that is absent in the mother. The article reports two cases of NAT from the Neonatal Unity of the Hospital Universitario da Universidade de Sao Paulo (HU-USP) in 2007. The authors perform a review about the subject, discussing the importance of the early diagnosis and emphasizing the need for populational parameters regarding the identification of platelet antigens in our environment.

### [7] Neonatal alloimmune thrombocytopenia: two different neonatal manifestations of the same disease
- Authors: M. Pereira, M. Pinto, M. Lucas, A. P. Domingues, C. Matos et al.
- Year: 2021
- Venue: International Journal of Reproduction, Contraception, Obstetrics and Gynecology
- URL: https://www.semanticscholar.org/paper/a0aeba96512cdc054f818a6626c02de07f40c610
- DOI: 10.18203/2320-1770.ijrcog20212683
- Summary: Two clinical cases of fetal and neonatal alloimmune thrombocytopenia in first-born children, after uneventful pregnancies, with different outcomes are presented and the obstetric management and follow-up in future pregnancies are discussed.
- Evidence snippets:
  - Snippet 1 (score: 0.791)
    > Neonatal alloimmune thrombocytopenia: two different neonatal manifestations of the same disease

### [8] Anti-endothelial αvβ3 antibodies are a major cause of intracranial bleeding in fetal-neonatal alloimmune thrombocytopenia
- Authors: S. Santoso, H. Wihadmadyatami, T. Bakchoul, Silke Werth, N. Al-Fakhri et al.
- Year: 2016
- Venue: Arteriosclerosis, thrombosis, and vascular biology
- URL: https://www.semanticscholar.org/paper/40fa853ac25e5510f7356a67bfcec02db678ff2a
- DOI: 10.1161/ATVBAHA.116.307281
- PMID: 27283740
- PMCID: 5140275
- Citations: 73
- Influential citations: 3
- Summary: Analysis of anti–HPA-1a antibodies of the anti–&agr;v&bgr;3 subtype in maternal serum has potential in the diagnostic prediction of ICH development and may allow for modification of prophylactic treatment in fetal/neonatal alloimmune thrombocytopenia.
- Evidence snippets:
  - Snippet 1 (score: 0.786)
    > Objective—Fetal/neonatal alloimmune thrombocytopenia is a severe bleeding disorder, which can result in intracranial hemorrhage (ICH), leading to death or neurological sequelae. In whites, maternal anti–human platelet antigen-1a (HPA-1a) antibodies are responsible for the majority of cases. No predictive factors for ICH are available to guide prophylactic treatment during pregnancy. In this study, we investigated antibodies from mothers with ICH-positive fetal/neonatal alloimmune thrombocytopenia and with ICH-negative fetal/neonatal alloimmune thrombocytopenia to identify serological and functional differences between the groups. Approach and Results—In an antigen capture assay, we observed a stronger binding of +ICH antibodies to endothelial cell (EC)–derived &agr;v&bgr;3. By absorption experiments, we subsequently identified anti–HPA-1a antibodies of anti-&agr;v&bgr;3 specificity in the +ICH but not in the −ICH cohort. Only the anti–&agr;v&bgr;3 subtype, but not the anti–&bgr;3 subtype, induced EC apoptosis of HPA-1a–positive ECs by caspase-3/7 activation, and mediated by reactive oxygen species. In addition, only the anti–&agr;v&bgr;3 subtype, but not the anti-&bgr;3 subtype, interfered with EC adhesion to vitronectin and with EC tube formation. Conclusions—We conclude that the composition of the anti–HPA-1a antibody subtype(s) of the mother may determine whether ICH occurs. Analysis of anti–HPA-1a antibodies of the anti–&agr;v&bgr;3 subtype in maternal serum has potential in the diagnostic prediction of ICH development and may allow for modification of prophylactic treatment in fetal/neonatal alloimmune thrombocytopenia.

### [9] Um Caso de Trombocitopenia Neonatal com Neutropenia
- Authors: S. Marques, Mafalda Lucas, A. Rodrigues, A. Ferreira, G. Carvalhosa et al.
- Year: 2018
- Venue: Unknown venue
- URL: https://www.semanticscholar.org/paper/bc4007c64827db06a5fb25a74c9acf0a069e3fe0
- DOI: 10.29315/GM.V4I4.84
- Citations: 1
- Summary: A case of Neonatal alloimmune thrombocytopenia associated with neutropenia alloimune is reported and it is reported that both platelets and neutrophils exhibit HLAs and combined alloimune cytopenias are rare.
- Evidence snippets:
  - Snippet 1 (score: 0.783)
    > Neonatal alloimmune thrombocytopenia (NAIT) is the most common cause of severe perinatal thrombocytopenia, results from feto-maternal platelet antigen incompatibility leading to the production of maternal antibodies and destruction of fetal platelets during pregnancy. Correlation between anti-HLA alloantibodies and neonatal neutropenia is extremely rare, in part because of reduced expression of leukocyte HLAs in neonates. Because both platelets and neutrophils exhibit HLAs, it is possible for HLA antibodies to cause both neonatal alloimune neutropenia and Neonatal alloimmune thrombocytopenia. Combined alloimune cytopenias are rare. We report a case of Neonatal alloimmune thrombocytopenia associated with neutropenia alloimune.
    > Received: 30/09/2017 - Accepted: 18/10/2017

### [10] Maternal–fetal platelet alloimmunization: Identification of risk factors for severe neonatal thrombocytopenia
- Authors: Elise Deroubaix, Marie‐Hélène Emektas, Gauthier Alluin, P. Renom, Fanny Rodermann et al.
- Year: 2026
- Venue: Transfusion
- URL: https://www.semanticscholar.org/paper/285509a206c93b82159184b8ebe902073d2da174
- DOI: 10.1111/trf.70234
- PMID: 42179240
- PMCID: 13350254
- Summary: The aim of this study was to identify risk factors for severe fetal/neonatal thrombocytopenia in cases of FNAIT.
- Evidence snippets:
  - Snippet 1 (score: 0.776)
    > anti-platelet alloantibodies, fetal and neonatal alloimmune thrombocytopenia, fetal/neonatal intracranial hemorrhage, fetal/neonatal thrombocytopenia, intravenous polyvalent immunoglobulins

### [11] Fetal and Neonatal Alloimmune Thrombocytopenia in the Middle East: A Confirmed Case Highlighting Immunogenetic Diversity and Evidence-Based Neonatal Management
- Authors: Hamza Haj Mohamad, Rand Soudan, Rosul Makkiyah, S. Abdalla, Samiullah Haroon et al.
- Year: 2026
- Venue: Cureus
- URL: https://www.semanticscholar.org/paper/0c01f634d74b25f7dd9b710f6b6fa15eb19b95d5
- DOI: 10.7759/cureus.114213
- PMID: 42713244
- PMCID: 13552636
- Summary: Treatment with two platelet transfusions followed by intravenous immunoglobulin resulted in a rapid recovery of platelet counts and an uncomplicated clinical course and adds to the limited regional literature on immunogenetically confirmed cases.
- Evidence snippets:
  - Snippet 1 (score: 0.775)
    > Fetal and neonatal alloimmune thrombocytopenia (FNAIT), also known as neonatal alloimmune thrombocytopenia (NAIT), is an immune-mediated disorder in which maternal IgG alloantibodies formed against fetal platelet antigens cross the placenta and cause fetal and neonatal platelet destruction, leading to thrombocytopenia and bleeding manifestations ranging from petechiae and ecchymoses to lifethreatening hemorrhage, including intracranial hemorrhage (ICH) in utero or shortly after birth [1,2]. In contrast to hemolytic disease of the newborn, FNAIT may occur in a first pregnancy and is often first suspected when a clinically well neonate develops early, otherwise unexplained thrombocytopenia or bleeding in the setting of a mother with a normal platelet count [1,3]. Because ICH may occur antenatally in a substantial proportion of affected infants, the "fetal" component of FNAIT is clinically central and directly informs recurrence risk and preventive management in subsequent pregnancies [1,4].
    > The disease is driven by incompatibility in human platelet antigens (HPAs), which are polymorphic, largely diallelic antigens expressed on platelet membrane glycoproteins (notably integrins such as GPIIb/IIIa). Sensitization most commonly involves HPA-1a, although more than 34 HPAs have been described, and the standard nomenclature denotes each antigen system by number and allele (e.g., HPA-1a and HPA-1b) [1,5]. Epidemiologically, prospective studies and systematic reviews estimate FNAIT incidence broadly around approximately one in 1,000-3,000 live births, with severe neonatal thrombocytopenia being uncommon in the general newborn population and FNAIT representing a clinically important fraction of severe cases; among confirmed FNAIT cases, ICH remains the most feared complication [1,4].
  - Snippet 2 (score: 0.769)
    > Fetal and Neonatal Alloimmune Thrombocytopenia in the Middle East: A Confirmed Case Highlighting Immunogenetic Diversity and Evidence-Based Neonatal Management

### [12] Patient perspectives on hemolytic disease of the fetus and newborn and fetal and neonatal alloimmune thrombocytopenia: common experiences and insights.
- Authors: C. Yeager, L. Aube
- Year: 2026
- Venue: The journal of maternal-fetal & neonatal medicine : the official journal of the European Association of Perinatal Medicine, the Federation of Asia and Oceania Perinatal Societies, the International Society of Perinatal Obstetricians
- URL: https://www.semanticscholar.org/paper/3334d5607593a69b2872475b39951624ad9db220
- DOI: 10.1080/14767058.2026.2713843
- PMID: 42580888
- Summary: Although the authors' experiences of diagnoses and treatments differed, the shared perspectives of HDFN, FNAIT, and alloimmunization collectively highlight the importance of early recognition, multidisciplinary coordination, compassionate communication, and increased provider education about these rare conditions.
- Evidence snippets:
  - Snippet 1 (score: 0.774)
    > Patient perspectives on hemolytic disease of the fetus and newborn and fetal and neonatal alloimmune thrombocytopenia: common experiences and insights.

### [13] Prenatal treatment of fetomaternal thrombocytopenia.
- Authors: T. Vatopoulou, O. Sorinola
- Year: 2009
- Venue: British journal of hospital medicine
- URL: https://www.semanticscholar.org/paper/43e10286fc7ef3c14f880164163f93be1c6ce54a
- DOI: 10.12968/HMED.2009.70.11.45062
- PMID: 20081598
- Summary: The modified direct monoclonal antibody-specific immobilization of platelet antigens (MAIPA) test showed that the mother was still positive for anti-HPA-1b antibodies, indicating a high risk of fetomaternal alloimmune thrombocytopenia in this pregnancy.
- Evidence snippets:
  - Snippet 1 (score: 0.774)
    > A 34-year old Caucasian woman (gravida 2, para 1) with a history of fetomaternal alloimmune thrombocytopenia presented for antenatal care in her second pregnancy at 12 weeks' gestation. Her first baby was severely affected by fetomaternal alloimmune thrombocytopenia (platelet count < 3×109/litre) and presented with neonatal purpura and fits caused by intracranial haemorrhage. Fetomaternal platelet incompatibility and presence of maternal anti-HPA-1b antibodies was demonstrated (Table 1) and the baby treated successfully, with platelet transfusions (HPA-1 negative). During her second pregnancy, the mother's booking platelet count was 250 × 109/litre. Fetal platelet typing via amniocentesis at 16 weeks showed fetal platelet genotype HPA 1a1b. The modified direct monoclonal antibody-specific immobilization of platelet antigens (MAIPA) test showed that the mother was still positive for anti-HPA-1b antibodies (Table 1), indicating a high risk of fetomaternal alloimmune thrombocytopenia in this pregnancy. Start...

### [14] Stillbirth Classification—Developing an International Consensus for Research: Executive Summary of a National Institute of Child Health and Human Development Workshop
- Authors: U. Reddy, R. Goldenberg, R. Silver, Gordon C. S. Smith, R. Pauli et al.
- Year: 2009
- Venue: Obstetrics and gynecology
- URL: https://www.semanticscholar.org/paper/2ddcafd65e71f17a7d2fbeeb5ddaf63c59173ccf
- DOI: 10.1097/AOG.0b013e3181b8f6e4
- PMID: 19888051
- PMCID: 2792738
- Citations: 148
- Influential citations: 2
- Summary: The Eunice Kennedy Shriver National Institute of Child Health and Human Development held a workshop from October 22–24, 2007, to review the pathophysiology of conditions underlying stillbirth to define causes of death.
- Evidence snippets:
  - Snippet 1 (score: 0.773)
    > Platelet alloimmunization may be a cause of stillbirth. Fetal/neonatal alloimmune thrombocytopenia results from maternal alloimmunization against fetal platelet antigens inherited from the father (absent on maternal platelets). When severe, fetal alloimmune thrombocytopenia results in intracranial hemorrhage and stillbirth. In Caucasians, HPA-1a is the most frequently implicated platelet antigen, followed by HPA-5a; for Asians, HPA-4 antigen is most commonly linked to fetal/neonatal alloimmune thrombocytopenia. 32 For platelet alloimmunization to be considered a cause of stillbirth, the following criteria should be present: 1) maternal antibodies against pertinent paternal and fetal platelet antigen, 2) parental platelet antigen incompatibility for the pertinent platelet antigen, 3) clear evidence of fetal thrombocytopenia (Ͻ50ϫ10 9 /L), and 4) evidence of massive intracranial hemorrhage.

### [15] Unlocking the locking secret behind FNAlT
- Authors: B. Coller
- Year: 2026
- Venue: Blood
- URL: https://www.semanticscholar.org/paper/06698c60c874e20e3f238a07b60b3cec57e8289a
- DOI: 10.1182/blood.2026033561
- PMID: 42207553
- PMCID: 13370808
- Summary: New information is provided on the structural basis of fetal and neonatal alloimmune alloimmune thrombocytopenia (FNAIT), which affects ~1 in 350 pregnancies and produces severe thrombocytopenia in ~1 in 1000 live births.
- Evidence snippets:
  - Snippet 1 (score: 0.765)
    > In this issue of Blood, Zhang et al1 provide exciting new information on the structural basis of fetal and neonatal alloimmune thrombocytopenia (FNAIT), which affects ~1 in 350 pregnancies and produces severe thrombocytopenia in ~1 in 1000 live births.2

### [16] Diagnosis and Management of Fetal and Neonatal Alloimmune Thrombocytopenia: An Update 2025
- Authors: U. Sachs, I. Bedei, S. Wienzek-Lischka, Nina Cooper, H. Ehrhardt et al.
- Year: 2025
- Venue: Transfusion Medicine and Hemotherapy
- URL: https://www.semanticscholar.org/paper/5acbbe61a642ad9c876c4ca709a6a81b6c7f5935
- DOI: 10.1159/000547985
- PMID: 41089465
- PMCID: 12517676
- Citations: 10
- Summary: With a first-born child with severe thrombocytopenia, the probability of a recurrence of severe thrombocytopenia is around 70%.
- Evidence snippets:
  - Snippet 1 (score: 0.763)
    > Diagnosis and Management of Fetal and Neonatal Alloimmune Thrombocytopenia: An Update 2025

### [17] Fetal and neonatal alloimmune thrombocytopenia: No evidence of systemic inflammation as a modulator of disease severity. Could placental inflammation be key?
- Authors: D. Böhm, S. Wienzek-Lischka, Nina Cooper, H. Berghöfer, Katja Müller et al.
- Year: 2023
- Venue: British Journal of Haematology
- URL: https://www.semanticscholar.org/paper/0b09eb843a97ffafa47a7348a1cd7546aa5f8f09
- DOI: 10.1111/bjh.19009
- PMID: 37571926
- Citations: 7
- Summary: The findings may give rise to the hypothesis that placental inflammation rather than systemic inflammation modulates disease severity in FNAIT, and the antiangiogenic enzyme sFlt‐1, released by the placenta, did correlate with the platelet count in F NAIT cases.
- Evidence snippets:
  - Snippet 1 (score: 0.760)
    > Fetal and neonatal alloimmune thrombocytopenia: No evidence of systemic inflammation as a modulator of disease severity. Could placental inflammation be key?

### [18] Neonatal Alloimmune Thrombocytopenia
- Authors: M. Mella, K. Eddleman
- Year: 2015
- Venue: Definitions
- URL: https://www.semanticscholar.org/paper/969bf06b9e1e9c7af971bbdcdab818127ebd8a15
- DOI: 10.19070/2572-7354-150002
- Citations: 19
- Influential citations: 1
- Summary: Thrombocytopenia due to neonatal alloimmune thrombocytes usually resolves spontaneously within 1-2 weeks after delivery, but a platelet transfusion may be necessary to prevent a serious hemorrhagic event.
- Evidence snippets:
  - Snippet 1 (score: 0.758)
    > Neonatal alloimmune thrombocytopenia occurs in one in 1,000-1,500 live births and is the most common cause of severe thrombocytopenia and intracranial hemorrhage in term infants. It is the equivalent of red blood cell alloimmunization and is due to transplacental passage of maternal antibodies against paternally derived fetal platelet antigens. A diagnosis of neonatal alloimmune thrombocytopenia should be considered for any neonate with unexplained thrombocytopenia. Once the diagnosis is made, it is known that all subsequent pregnancies are at risk for severe disease. In order to prevent the devastating and potentially life-threatening mani- festations of the disease, the goal is to initiate treatment early with serial percutaneous umbilical blood sampling, intravenous immunoglobulin administration, prednisone, and/or fetal platelet transfusions. Timing of delivery is variable with delivery for severe disease recommended at an earlier gestational age. Vaginal delivery can be considered if the fetal platelet count is greater than 50,000-100,000 µL. Thrombocytopenia due to neonatal alloimmune thrombocytopenia usually resolves spontaneously within 1-2 weeks after delivery, but a platelet transfusion may be necessary to prevent a serious hemorrhagic event. In all cases, a multidisciplinary approach to care should be undertaken with delivery at a tertiary care center.

## Notes

- This provider combines `search_papers_by_relevance` with `snippet_search`.
- No synthesis or second-stage model call is performed.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 31 |
| Resolved | 31 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| References weighed for topical relevance | 31 |
| On topic | 21 |
| Off topic | 1 |

### References that may not be about this subject

These identifiers resolve, so they are not fabrications, but the records they resolve to share almost none of this report's vocabulary. That is a clue and not a verdict - a paper can be relevant in ways its title and abstract do not spell out - so read them before deciding:

- `DOI:10.29315/GM.V4I4.84` (1 mention) - Um Caso de Trombocitopenia Neonatal com Neutropenia
  - shared terms: neonatal

Weighed against this report's own most characteristic terms: `thrombocytopenia`, `alloimmune`, `neonatal`, `fetal`, `snippet`, `venue`, `year`, `url`, `score`, `platelet`, `maternal`, `antigen`, `disease`, `antibodie`, `severe`, `hemorrhage`, `intracranial`, `newborn`, `mother`, `fnait`.

All extracted references resolved successfully.
Resolving is not the same as being relevant, though - see the references listed above as possibly off topic.

## Term Validation

No ontology term identifiers were found in this report.
