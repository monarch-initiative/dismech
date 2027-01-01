---
provider: claude_code
model: claude-haiku-5-5, claude-opus-4-8
cached: false
start_time: '2026-12-23T19:49:46.874020'
end_time: '2026-12-23T19:55:46.725207'
duration_seconds: 359.85
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Autosomal Recessive Nonsyndromic Hearing Loss 67
  mondo_id: MONDO:0012460
  category: Mendelian
  causal_genes: LHFPL5
  omim_id: OMIM:610265
  synonyms: DFNB67; autosomal recessive nonsyndromic deafness 67; autosomal recessive
    nonsyndromic deafness type 67; LHFPL5 autosomal recessive nonsyndromic deafness;
    autosomal recessive deafness 67; deafness, autosomal recessive 67; autosomal recessive
    nonsyndromic deafness caused by mutation in LHFPL5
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
  - claude-opus-4-8
  web_search_requests: 13
  num_turns: 25
  total_cost_usd: 1.5340435450000003
  session_id: 7a225273-83b7-47d5-8db3-6533d8651220
  stop_reason: end_turn
  permission_denials: 1
  denied_tools:
  - Read
  tool_calls: 41
  retrieval_calls: 40
  assistant_text_blocks: 9
citation_count: 27
reference_validation:
  total_references: 11
  verified: 11
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  relevance_assessed: 11
  on_topic: 6
  validator_version: 0.8.0
term_validation:
  total_terms: 13
  verified: 8
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  not_configured: 4
  not_configured_terms:
  - OMIM:610265
  - OMIM:609427
  - DOID:0110518
  - MGI:3055797
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Autosomal Recessive Nonsyndromic Hearing Loss 67
- **MONDO ID:** MONDO:0012460 (if available)
- **Causal gene(s):** LHFPL5
- **OMIM:** OMIM:610265
- **Synonyms:** DFNB67; autosomal recessive nonsyndromic deafness 67; autosomal recessive nonsyndromic deafness type 67; LHFPL5 autosomal recessive nonsyndromic deafness; autosomal recessive deafness 67; deafness, autosomal recessive 67; autosomal recessive nonsyndromic deafness caused by mutation in LHFPL5
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Autosomal Recessive Nonsyndromic Hearing Loss 67** covering all of the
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

I'll research this disease systematically. Let me start with the core database and literature sources.

I'll research this disease systematically, starting with the core identifiers and gene biology.

I have a good foundation. Let me retrieve more detail from primary sources and databases on specific aspects.

Let me fetch key primary sources and database entries for precise details.

The OMIM mirror and Nature proxy-refused. Let me check the proxy README and try the accessible PMC sources.

PMC is behind a CAPTCHA via fetch; one PNAS article came through. Let me try PubMed abstract pages and Europe PMC, and fill remaining topics via search.

Let me retrieve the original abstracts via the Europe PMC REST API and the Wikipedia gene summary.

I have the core evidence. Let me verify a few ontology identifiers before writing, since I should only cite IDs I've looked up.

I have retrieved sufficient evidence across the key databases and primary literature. Note that OMIM mirrors, Nature, Wikipedia, and direct PMC full texts were proxy-blocked or CAPTCHA-gated during this session; where that limited a section, I say so rather than filling from memory. The report follows.

---

# Research Report: Autosomal Recessive Nonsyndromic Hearing Loss 67 (DFNB67)

**Interpretation note:** This report concerns the LHFPL5-related disease, `MONDO:0012460`, `OMIM:610265` (DFNB67). The causal gene is **LHFPL5** (lipoma HMGIC fusion partner-like 5; also historically named **TMHS**, tetraspan membrane protein of hair-cell stereocilia), `HGNC:21253`. Several identifiers and primary sources below were confirmed by retrieval; where a source could not be retrieved in this session (OMIM mirror, Nature full text, Wikipedia, several PMC full texts behind a CAPTCHA), I flag the gap instead of asserting unverified detail.

---

## 1. Disease Information

**Overview.** Autosomal recessive nonsyndromic hearing loss 67 (DFNB67) is a Mendelian, non-syndromic sensorineural deafness caused by biallelic loss-of-function/pathogenic variants in **LHFPL5**. It is characterized by **congenital, bilateral, severe-to-profound sensorineural hearing loss, with or without vestibular dysfunction** ([MedGen C1853223 / 343997](https://https.ncbi.nlm.nih.gov/medgen/343997); [MONDO:0012460 summary via search](https://www.kegg.jp/entry/H00605)). MONDO defines it as "any autosomal recessive nonsyndromic deafness in which the cause of the disease is a mutation in the LHFPL5 gene" (MONDO entry, retrieved via search).

**Key identifiers (retrieved/confirmed):**
- MONDO: `MONDO:0012460`
- OMIM (phenotype): `OMIM:610265` (DFNB67); OMIM (gene): `OMIM:609427` (LHFPL5) — gene entry confirmed to list HGNC symbol LHFPL5, cytogenetic location 6p21.31, and the DFNB67 phenotype link ([OMIM 609427 via search](https://www.ncbi.nlm.nih.gov/gene/222662))
- MedGen: `C1853223` (concept ID 343997) ([MedGen](https://https.ncbi.nlm.nih.gov/medgen/343997))
- Disease Ontology: `DOID:0110518` ([Disease Ontology](https://disease-ontology.org/term/DOID:0110518))
- GTR condition: `C1853223` ([GTR](https://https.ncbi.nlm.nih.gov/gtr/conditions/C1853223))
- KEGG: part of KEGG DISEASE H00605 (Deafness, autosomal recessive) ([KEGG H00605](https://www.kegg.jp/entry/H00605))
- ICD-10/ICD-11 and MeSH: No DFNB67-specific code exists; it maps to generic sensorineural/congenital hearing loss categories. A DFNB67-specific ICD/MeSH identifier could not be retrieved and is likely not assigned.

**Synonyms (as given / confirmed):** DFNB67; autosomal recessive nonsyndromic deafness 67; deafness, autosomal recessive 67; "DFNB67 Nonsyndromic Hearing Loss and Deafness"; LHFPL5 autosomal recessive nonsyndromic deafness (MedGen/MONDO synonym lists).

**Information source type.** Content derives from **aggregated disease-level resources** (OMIM, MedGen, MONDO, ClinVar) and from **individual-patient case series** reported in primary genetics literature (consanguineous families in Pakistan, Turkey, Palestine, Réunion/France), not from large EHR cohorts.

---

## 2. Etiology

**Primary cause — genetic.** DFNB67 is caused by **biallelic (homozygous or compound heterozygous) pathogenic variants in LHFPL5**. It was established by two independent 2006 studies:
- **Shabbir et al., 2006** (J Med Genet 43(8):634–640, **PMID 16459341**, PMC2564584): mapped a new DFNB locus (DFNB67) to chromosome **6p21.1–p22.3** (interval ~28.51 cM) in Pakistani consanguineous families, and identified a homozygous frameshift (**246delC**) in one family and a missense (**Y127C**) in a second. Concluding sentence (verbatim): *"These findings establish the importance of TMHS for normal sound transduction in humans."*
- **Kalay et al., 2006** (Hum Mutat 27(7):633–639, **PMID 16752389**): in Turkish consanguineous families linked to 6p21.3, identified homozygous **c.649delG (p.Glu216ArgfsX26)** in one family and **c.494C>T (p.Thr165Met)** in another; a third family also carried c.649delG on a shared haplotype. Concluding sentence (verbatim): *"Our findings indicate that LHFPL5 is essential for normal function of the human cochlea."*

**Genetic risk factors.** The disease is monogenic/recessive; the "risk factor" is carrier status for a pathogenic LHFPL5 allele in both parents. **Consanguinity** is a major contributor — essentially all reported families are consanguineous ([Shabbir 2006, PMID 16459341](https://pubmed.ncbi.nlm.nih.gov/16459341/); [Kalay 2006, PMID 16752389](https://pubmed.ncbi.nlm.nih.gov/16752389/); [2018 Pakistani families, J Hum Genet](https://www.nature.com/articles/s10038-018-0502-3)). No modifier genes specific to DFNB67 were identified in retrieved sources.

**Environmental / lifestyle / infectious factors.** None are causal for this Mendelian disorder. (General non-genetic causes of congenital deafness such as congenital CMV are distinct etiologies, not DFNB67 — [congenital hearing loss review](https://link.springer.com/content/pdf/10.1007/s40746-016-0056-6.pdf).) No protective factors or gene–environment interactions have been reported for DFNB67 (not available in retrieved sources).

Relevant CHEBI terms: none applicable (no causal chemical/toxin).

---

## 3. Phenotypes

The core, highly consistent phenotype is **congenital bilateral severe-to-profound sensorineural hearing loss** ([MedGen C1853223](https://https.ncbi.nlm.nih.gov/medgen/343997)).

| Phenotype | Type | Onset | Severity | Progression | Frequency among affected | Suggested HPO term (verified) |
|---|---|---|---|---|---|---|
| Sensorineural hearing impairment | Clinical sign / lab (audiometry) | Congenital | Severe–profound | Predominantly stable/non-progressive (congenital, developmental mechanism) | ~100% (defining feature) | `HP:0000407` (Sensorineural hearing impairment) |
| Bilateral involvement | Clinical sign | Congenital | — | — | ~100% | `HP:0008619` (Bilateral sensorineural hearing impairment) |
| Profound loss | Clinical sign | Congenital | Profound | — | Common; 2018 series found all frequencies in profound range | `HP:0011476` (Profound sensorineural hearing impairment) |
| Congenital onset | Temporal | Neonatal/congenital | — | — | ~100% | `HP:0008527` (Congenital sensorineural hearing impairment) |
| Vestibular dysfunction | Clinical sign | Congenital | Variable | — | Variable ("with or without") | (HPO term for vestibular areflexia not verified this session) |

**Audiometric detail.** The 2018 study of seven Pakistani families reported **bilateral hearing thresholds in the profound impairment range at all frequencies**, with **no gross vestibular dysfunction** on tandem-gait and Romberg testing; the authors note that at that time **nine LHFPL5 variants had been reported in families without vestibular dysfunction** ([J Hum Genet 2018, s10038-018-0502-3](https://www.nature.com/articles/s10038-018-0502-3)).

**Vestibular variability.** DFNB67 is defined as "with or without vestibular dysfunction" ([MedGen](https://https.ncbi.nlm.nih.gov/medgen/343997)). Some individual cases do show vestibular involvement — a French/Réunion case in a variant database is described with "bilateral profound deafness, walking delay, bilateral vestibular areflexia," cochlear-implanted (variant database entry retrieved via search; [LOVD disease 02924](https://databases.lovd.nl/shared/diseases/02924)). This contrasts with the uniform severe vestibular dysfunction of the mouse models (Section 15), suggesting human vestibular involvement is milder/variable.

**Progression.** Evidence for progression is weak and limited to isolated reports; the biology (transient developmental expression; see Section 6) favors a congenital, largely **stable** deficit rather than progressive degeneration in humans. A longitudinal natural-history audiometry study of DFNB67 was not found.

**Quality-of-life impact.** No DFNB67-specific EQ-5D/SF-36/PROMIS data were retrieved. Impact is that of congenital bilateral severe-to-profound deafness generally: profound effect on spoken-language acquisition, communication, and education absent early intervention ([NICE TA566](https://www.nice.org.uk/guidance/TA566/chapter/2-clinical-need-and-practice)).

---

## 4. Genetic / Molecular Information

**Causal gene.** `HGNC:21253` **LHFPL5** (LHFPL tetraspan subfamily member 5; lipoma HMGIC fusion partner-like 5; alias **TMHS**). NCBI Gene ID **222662**; OMIM gene `609427`; Ensembl **ENSG00000197753**. Location **6p21.31**; **4 exons**; GRCh38.p14 coordinates **NC_000006.12 (35,805,352–35,824,070)** ([NCBI Gene 222662](https://www.ncbi.nlm.nih.gov/gene/222662)). Mouse ortholog UniProt **Q4KL25** (LHPL5_MOUSE) ([UniProt](https://uniprot.org/uniprotkb/Q4KL25/entry)).

**Pathogenic variants (reported, with exact nomenclature):**

| Variant (legacy / HGVS) | Type | Population | Source |
|---|---|---|---|
| 246delC (frameshift) | Frameshift | Pakistani | Shabbir 2006, PMID 16459341 |
| Y127C (Tyr127Cys) | Missense | Pakistani | Shabbir 2006, PMID 16459341 |
| c.649delG (p.Glu216ArgfsX26) | Frameshift | Turkish (shared ancestral haplotype) | Kalay 2006, PMID 16752389 |
| c.494C>T (p.Thr165Met) | Missense | Turkish | Kalay 2006, PMID 16752389 |
| c.250delC (= "250delC") | Frameshift | Pakistani (2 families) | [J Hum Genet 2018](https://www.nature.com/articles/s10038-018-0502-3) |
| c.380A>G | Missense | Pakistani (1 family) | [J Hum Genet 2018](https://www.nature.com/articles/s10038-018-0502-3) |
| Novel 3′-UTR splice-site variant | Splice (predicted) | Pakistani | [J Hum Genet 2018](https://www.nature.com/articles/s10038-018-0502-3) |
| c.395G>A (p.Trp132Ter) | Nonsense | — | [ClinVar Miner](https://clinvarminer.genetics.utah.edu/submissions-by-variant/NM_182548.4%28LHFPL5%29%3Ac.395G%3EA%20%28p.Trp132Ter%29) |

Note: the 246delC/250delC nomenclature discrepancy across papers reflects reference-sequence/numbering differences and should be reconciled against current HGVS (NM_182548) before database entry.

**Variant classification (ACMG/ClinVar).** ClinVar classifies DFNB67 LHFPL5 alleles including **c.649+1del/649delG as pathogenic** ([ClinVar RCV000001764](https://ncbi.nlm.nih.gov/clinvar/RCV000001764)). ClinVar Miner lists on the order of **10 variants reported pathogenic** for "Autosomal recessive nonsyndromic hearing loss 67" ([ClinVar Miner condition page](https://clinvarminer.genetics.utah.edu/variants-by-condition/Autosomal%20recessive%20nonsyndromic%20hearing%20loss%2067/significance/pathogenic)). p.Trp132Ter is classified pathogenic/likely pathogenic; p.His15Tyr is a VUS ([ClinVar RCV000218391](https://ncbi.nlm.nih.gov/clinvar/RCV000218391)). The gene–disease relationship is curated as **"definitive"** for ARNSHL ([GeneBe LHFPL5](https://genebe.net/gene/hg38/LHFPL5)).

**Variant class distribution.** Predominantly **loss-of-function** (frameshift, nonsense, splice) plus **missense** alleles affecting conserved residues. Functional consequence = **loss of function** of the LHFPL5 protein (see Section 6).

**Allele frequency / population databases.** gnomAD-derived metrics (via mirror) show **LoF observed/expected ≈ 0.73** (i.e., LHFPL5 is **not strongly LoF-constrained**, consistent with a recessive gene); population LoF allele frequencies are low (~0.02% in Admixed American, ~0.005% in Finnish) ([GeneBe LHFPL5, gnomAD section](https://genebe.net/gene/hg38/LHFPL5)). c.395G>A (p.Trp132Ter) ≈ 0.0031% in non-Finnish European gnomAD ([ClinVar Miner](https://clinvarminer.genetics.utah.edu/submissions-by-variant/NM_182548.4%28LHFPL5%29%3Ac.395G%3EA%20%28p.Trp132Ter%29)). (Direct gnomAD pLI/LOEUF values could not be retrieved from the gnomAD browser itself this session.)

**Somatic vs germline.** Germline only.

**Modifier genes / epigenetics / chromosomal abnormalities.** No DFNB67-specific modifier genes, epigenetic signatures, or chromosomal abnormalities were retrieved; the 6p21.31 LHFPL5 locus is near other DFNB loci but no large structural rearrangement is implicated.

---

## 5. Environmental Information

Not applicable. DFNB67 is a monogenic recessive disorder; no environmental toxins, radiation, lifestyle factors, or infectious agents are implicated in its causation (no such associations found in retrieved sources). This distinguishes it from acquired congenital SNHL (e.g., congenital CMV, ototoxic exposure).

---

## 6. Mechanism / Pathophysiology

### Causal chain (initiating lesion → clinical manifestation)

1. **Biallelic LHFPL5 pathogenic variant** (frameshift/nonsense/splice/missense) → **loss of functional LHFPL5 (TMHS) protein** in cochlear and vestibular hair cells ([Shabbir 2006, PMID 16459341](https://pubmed.ncbi.nlm.nih.gov/16459341/); [Kalay 2006, PMID 16752389](https://pubmed.ncbi.nlm.nih.gov/16752389/)).
2. LHFPL5 is a **four-transmembrane tetraspan protein localized to the stereocilia, in a punctate pattern at the tip-link region** of the hair bundle ([UniProt Q4KL25](https://uniprot.org/uniprotkb/Q4KL25/entry); [Beurg 2024, PMID 38194445](https://pmc.ncbi.nlm.nih.gov/articles/PMC10801851/)). Loss of LHFPL5 → **impaired assembly and stabilization of the tip link**: TMHS binds the tip-link component **PCDH15** and regulates tip-link assembly ([Xiong 2012, "TMHS is an integral component of the mechanotransduction machinery of cochlear hair cells," Cell](https://pmc.ncbi.nlm.nih.gov/articles/PMC3522178/)). In Lhfpl5 knockouts there is a **reduction in the number of tip links** and reduced stereocilia levels of PCDH15 and TMC1 ([Beurg 2024, PMID 38194445](https://pmc.ncbi.nlm.nih.gov/articles/PMC10801851/); Qiu et al. 2023 Cell Reports, retrieved via search).
3. Loss of LHFPL5 → **failure to transmit tip-link tension to the mechanoelectrical transduction (MET) channel**. Beurg et al. (2024) conclude (verbatim excerpts): *"tip-link tension is transmitted to the channel primarily via LHFPL5"* and *"The gating stiffness was ~40 percent of the total bundle stiffness in wild type"* but *"was virtually abolished in Lhfpl5−/−, implicating LHFPL5 as a principal component of the gating spring"* ([PMID 38194445](https://pmc.ncbi.nlm.nih.gov/articles/PMC10801851/)).
4. → **Severe reduction (but not complete loss) of mechanotransduction current**. Residual activation persists: *"residual activation without LHFPL5 may occur by direct interaction between PCDH15 and TMC1"* ([Beurg 2024, PMID 38194445](https://pmc.ncbi.nlm.nih.gov/articles/PMC10801851/)). (This branch — direct PCDH15–TMC1 coupling — is the inferred route for residual current.)
5. → **Hair-bundle morphogenesis defects** (disorganized/mildly abnormal bundles), reflecting LHFPL5's developmental role; LHFPL5/Tmhs is **transiently expressed in hair-cell stereocilia from ~E16.5 to P3** in mouse, supporting a developmental rather than purely degenerative mechanism ([Shabbir 2006, PMID 16459341](https://pubmed.ncbi.nlm.nih.gov/16459341/)).
6. → **Failure of sensory transduction in cochlear hair cells → congenital sensorineural deafness**; parallel involvement of vestibular hair cells → variable vestibular dysfunction (prominent in mouse; variable in humans).

### Molecular / cellular detail
- **Protein role:** LHFPL5 functionally couples **PCDH15 (lower tip-link) to the TMC1-containing MET channel**; it also **regulates transducer-channel conductance and is required for fast channel adaptation** ([Xiong 2012, Cell](https://pmc.ncbi.nlm.nih.gov/articles/PMC3522178/)). Structural work describes a **2:2 LHFPL5–PCDH15 heterotetramer** with LHFPL5 clamping PCDH15 transmembrane helices (retrieved via search; 2023 structural study).
- **Protein dysfunction type:** loss of function; truncating variants presumably yield absent/non-functional protein; missense variants (Y127C, T165M) disrupt folding/localization (the hscy Cys→Phe mouse missense is deleterious — Section 15).
- **Biochemical defect:** defective **ion-channel (MET) gating/mechanosensitivity** — an ion-channel/mechanotransduction defect, not an enzyme deficiency.
- **Metabolic / immune / metabolomic / proteomic / single-cell data:** no DFNB67-specific omics datasets retrieved; mechanism is structural/biophysical, not metabolic or immune.

### Suggested ontology terms (verified this session)
- `CL:0000589` (cochlear inner hair cell); `CL:0000202` (auditory hair cell / inner-ear mechanoreceptor) ([ZFIN CL records](https://www.zfin.org/action/ontology/term/CL:0000589))
- `GO:0002139` (stereocilia coupling link) — cellular component covering tip links ([GO:0002139](https://zfin.org/GO:0002139))
- (GO "mechanotransduction"/"sensory perception of sound" and UBERON cochlea terms were not verified by direct lookup this session and are therefore not asserted as CURIEs.)

---

## 7. Anatomical Structures Affected

- **Organ level:** **Inner ear** — primarily the **cochlea** (organ of Corti); secondarily the **vestibular organs** in cases with vestibular dysfunction. Body system: **auditory/special-sense (nervous/sensory)**.
- **Tissue/cell level:** **Sensory hair cells** of the cochlea (and vestibular hair cells). LHFPL5 localizes to the **stereocilia (hair bundle)**, specifically at the **tip-link region** ([UniProt Q4KL25](https://uniprot.org/uniprotkb/Q4KL25/entry); [Beurg 2024](https://pmc.ncbi.nlm.nih.gov/articles/PMC10801851/)). Cell Ontology: `CL:0000589` (cochlear inner hair cell), `CL:0000202` (auditory hair cell).
- **Subcellular level:** **Stereocilia / apical hair bundle**; the tip-link–MET channel complex at stereocilia tips (`GO:0002139`, stereocilia coupling link). Plasma-membrane-localized tetraspan protein.
- **Localization / lateralization:** **Bilateral** (both inner ears), symmetric ([2018 J Hum Genet](https://www.nature.com/articles/s10038-018-0502-3); [MedGen](https://https.ncbi.nlm.nih.gov/medgen/343997)).

(UBERON CURIEs for cochlea/organ of Corti were not verified by direct lookup this session and are therefore not asserted.)

---

## 8. Temporal Development

- **Onset:** **Congenital** (present at birth / prelingual) ([MedGen](https://https.ncbi.nlm.nih.gov/medgen/343997)).
- **Onset pattern:** **Developmental/chronic from birth** — not acute; reflects a failure of hair-cell mechanotransduction apparatus formed during late embryonic/early postnatal development (mouse Tmhs expression E16.5–P3) ([Shabbir 2006, PMID 16459341](https://pubmed.ncbi.nlm.nih.gov/16459341/)).
- **Progression:** Predominantly **stable/non-progressive** severe-to-profound loss; isolated reports mention progression but no systematic natural-history study was found. Lifelong, chronic condition.
- **Disease course / remission:** No spontaneous remission; the deficit is fixed. Critical period for intervention = early childhood (language-acquisition window), driving early amplification/cochlear implantation (Section 12).

---

## 9. Inheritance and Population

- **Inheritance:** **Autosomal recessive** (`biallelic LHFPL5`) ([OMIM 610265 / MedGen](https://https.ncbi.nlm.nih.gov/medgen/343997)).
- **Penetrance:** Appears **complete** for the hearing phenotype in reported biallelic individuals; vestibular feature shows **variable expressivity** ("with or without").
- **Anticipation / mosaicism:** Not applicable / not reported (no repeat expansion).
- **Founder effects:** A shared ancestral **haplotype for c.649delG** across Turkish families suggests a founder allele ([Kalay 2006, PMID 16752389](https://pubmed.ncbi.nlm.nih.gov/16752389/)).
- **Consanguinity:** Central — virtually all reported families are consanguineous (Pakistani, Turkish) ([Shabbir 2006](https://pubmed.ncbi.nlm.nih.gov/16459341/); [2018 J Hum Genet](https://www.nature.com/articles/s10038-018-0502-3)).
- **Carrier frequency:** Low; population LoF allele frequencies are ~≤0.02% in gnomAD subpopulations ([GeneBe](https://genebe.net/gene/hg38/LHFPL5)). A precise carrier-frequency figure was not retrieved.
- **Epidemiology:** DFNB67 is **rare**. A DFNB-gene review cited ~4 mutations in ~5 families (Pakistan, Turkey, Palestine); later reports add Pakistani families (2018) and Réunion/French cases (Lerat et al., 2019) (retrieved via search). No prevalence/incidence per 100,000 is established for DFNB67 specifically. Context: congenital permanent hearing loss overall ~**1–3 per 1,000 newborns** (US CDC 2022: 1.7/1,000 screened); ~**70% of hearing loss is nonsyndromic**, and **AR nonsyndromic forms account for ~80% of genetic cases**, with DFNB1/GJB2 alone ~50% — LHFPL5/DFNB67 is a **minor contributor** ([PMC5675031](https://pmc.ncbi.nlm.nih.gov/articles/PMC5675031/); [CDC hearing-loss data](https://www.cdc.gov/ncbddd/hearingloss/data.html)).
- **Geographic distribution:** Reported in **South Asia (Pakistan), Turkey, Palestine, and Réunion/France** — populations with high consanguinity or founder structure.
- **Sex ratio / age distribution:** No sex predilection expected (autosomal); affects individuals from birth.

---

## 10. Diagnostics

- **Clinical/functional audiology:** Diagnosis of congenital SNHL rests on **newborn hearing screening → diagnostic auditory brainstem response (ABR)** (preferred, avoids missing auditory neuropathy) and **otoacoustic emissions (OAE)**; pure-tone/behavioral audiometry in older children ([congenital hearing-loss review](https://link.springer.com/content/pdf/10.1007/s40746-016-0056-6.pdf)). DFNB67 shows **bilateral severe-to-profound thresholds across all frequencies** ([2018 J Hum Genet](https://www.nature.com/articles/s10038-018-0502-3)).
- **Vestibular testing:** Tandem-gait/Romberg and, where indicated, caloric/VEMP testing — may reveal vestibular areflexia in some cases ([2018 J Hum Genet](https://www.nature.com/articles/s10038-018-0502-3); case with bilateral vestibular areflexia, [LOVD 02924](https://databases.lovd.nl/shared/diseases/02924)).
- **Imaging:** No DFNB67-specific imaging signature; temporal-bone CT/MRI is used in the general SNHL workup to exclude structural causes (higher diagnostic yield in severe-to-profound loss) ([search summary](https://link.springer.com/content/pdf/10.1007/s40746-016-0056-6.pdf)).
- **Genetic testing (definitive):**
  - Approach: **comprehensive hearing-loss gene panels (NGS)** including LHFPL5, or **whole-exome sequencing**, are the practical route; **single-gene LHFPL5 testing** is appropriate in consanguineous families or where a founder allele (e.g., c.649delG) is suspected ([GeneBe gene–disease "definitive"](https://genebe.net/gene/hg38/LHFPL5); [GTR condition C1853223](https://https.ncbi.nlm.nih.gov/gtr/conditions/C1853223)).
  - GJB2/GJB6 (DFNB1) testing is typically done first given its ~50% share ([PMC5675031](https://pmc.ncbi.nlm.nih.gov/articles/PMC5675031/)).
  - Chromosomal microarray/karyotype/FISH/mtDNA/repeat-expansion testing: **not indicated** for this single-gene SNV/indel disorder.
- **Omics-based diagnostics:** Not routinely applicable.
- **Differential diagnosis:** Other nonsyndromic AR deafness loci (notably DFNB1/GJB2, GJB6) and other MET-complex genes (**PCDH15, CDH23, TMC1, TMIE**) — distinguished by molecular testing; syndromic deafness (e.g., Usher syndrome — PCDH15/CDH23 also cause Usher, so retinal evaluation helps exclude syndromic forms).
- **Screening:** Universal **newborn hearing screening**; **carrier/cascade screening** in affected consanguineous families; prenatal/preimplantation testing possible once the familial variant is known.

---

## 11. Outcome / Prognosis

- **Survival/mortality:** **Normal life expectancy; no excess mortality.** DFNB67 is non-syndromic and non-lethal (no systemic organ involvement in retrieved sources).
- **Morbidity/disability:** Principal morbidity is **congenital bilateral severe-to-profound deafness**, with major impact on language, communication, and education if untreated; vestibular dysfunction, when present, may delay motor milestones (e.g., walking delay in a reported case, [LOVD 02924](https://databases.lovd.nl/shared/diseases/02924)).
- **Recovery potential:** The hearing deficit is **not reversible** biologically, but **functional outcomes are good with early cochlear implantation** in prelingual severe-to-profound SNHL ([NICE TA566](https://www.nice.org.uk/guidance/TA566/chapter/2-clinical-need-and-practice)).
- **Prognostic factors:** Age at amplification/implantation (earlier = better language outcomes); degree of residual hearing; presence of auditory neuropathy or additional disability ([congenital hearing-loss review](https://link.springer.com/content/pdf/10.1007/s40746-016-0056-6.pdf)).
- **QoL measures:** No DFNB67-specific instruments retrieved.

---

## 12. Treatment

There is **no disease-specific pharmacologic or gene therapy approved** for DFNB67; management follows standard congenital severe-to-profound SNHL pathways.

- **Amplification:** **Early fitting of hearing aids** after diagnosis (UK pathway: hearing aid within ~2 months of confirmed diagnosis) ([NICE TA566](https://www.nice.org.uk/guidance/TA566/chapter/2-clinical-need-and-practice)). Benefit is limited at profound levels.
- **Cochlear implantation:** **Early bilateral cochlear implantation, preferably before age 2**, is strongly considered for bilateral severe-to-profound loss ([congenital hearing-loss review](https://link.springer.com/content/pdf/10.1007/s40746-016-0056-6.pdf); [NICE TA566](https://www.nice.org.uk/guidance/TA566/chapter/2-clinical-need-and-practice)). Reported DFNB67 patients have been cochlear-implanted ([LOVD 02924](https://databases.lovd.nl/shared/diseases/02924)). Because the lesion is at the hair-cell/MET-channel level with an intact auditory nerve expected, cochlear implants (which bypass hair cells) are mechanistically well-suited.
- **Supportive/rehabilitative:** **Speech-and-language therapy, auditory-verbal therapy, sign language, educational support**; vestibular/physical therapy if vestibular dysfunction causes balance/motor delay ([congenital hearing-loss review](https://link.springer.com/content/pdf/10.1007/s40746-016-0056-6.pdf)).
- **Pharmacogenomics / targeted / immunotherapy / cell therapy:** None applicable/approved. No DFNB67-specific clinical trials (NCT) were retrieved; gene/RNA therapies for genetic hearing loss are an active research area but none targeting LHFPL5 were found in retrieved sources.

Suggested NCIT intervention concepts (for KB mapping; CURIEs not verified this session): "Cochlear Implant," "Hearing Aid," "Speech Therapy."

---

## 13. Prevention

- **Primary prevention:** **Genetic counseling** for consanguineous couples and families with a known pathogenic LHFPL5 variant; **carrier/cascade screening**; prenatal and preimplantation genetic testing once the familial variant is identified. No vaccine/behavioral prevention applies (non-infectious, non-environmental).
- **Secondary prevention (early detection):** **Universal newborn hearing screening** enabling timely amplification/implantation during the critical language-acquisition window ([CDC hearing-loss data](https://www.cdc.gov/ncbddd/hearingloss/data.html); [congenital hearing-loss review](https://link.springer.com/content/pdf/10.1007/s40746-016-0056-6.pdf)).
- **Tertiary prevention:** Rehabilitation and educational intervention to prevent language/developmental sequelae.
- **Public health / environmental interventions:** Reducing consanguinity-related recessive-disease burden via community genetic education in high-prevalence populations.

---

## 14. Other Species / Natural Disease

- **Model/natural species:** The mouse (*Mus musculus*) ortholog **Lhfpl5/Tmhs** causes a naturally occurring deaf-circling phenotype (**hurry-scurry, hscy**) ([Longo-Guess et al., 2007, Mamm Genome](https://link.springer.com/doi/10.1007/s00335-007-9049-x)). Zebrafish (*Danio rerio*) orthologs **lhfpl5a/lhfpl5b** are studied in hair-cell models (lhfpl5a localization at stereocilia tips depends on Pcdh15a, Cdh23, Myo7aa) (retrieved via search, [PMC10337519](https://pmc.ncbi.nlm.nih.gov/articles/PMC10337519)).
- **Orthologous genes:** mouse *Lhfpl5* (UniProt Q4KL25), zebrafish *lhfpl5a/b*.
- **Natural disease / veterinary relevance:** The hscy mouse is a spontaneous mutant; no companion-animal/wildlife LHFPL5 disease was retrieved (OMIA not directly queried this session).
- **Evolutionary conservation:** The LHFPL5–PCDH15–TMC1 mechanotransduction machinery is conserved across vertebrates (mouse, zebrafish), underpinning cross-species modeling ([Beurg 2024, PMID 38194445](https://pmc.ncbi.nlm.nih.gov/articles/PMC10801851/)).
- **Zoonotic potential:** None (genetic, non-transmissible).

(NCBITaxon CURIEs for mouse/zebrafish/human were not verified by direct lookup this session and are therefore not asserted.)

---

## 15. Model Organisms

- **Primary model — mouse:**
  - **hurry-scurry (hscy):** spontaneous **missense (cysteine→phenylalanine)** allele of Tmhs/Lhfpl5; homozygotes show **rapid circling behavior and congenital deafness** ([Longo-Guess 2007](https://link.springer.com/doi/10.1007/s00335-007-9049-x); original hscy report 2005, [PMC1142366](https://pmc.ncbi.nlm.nih.gov/articles/PMC1142366)). MGI allele record: `MGI:3055797` ([MGI](https://www.informatics.jax.org/allele/MGI:3055797)).
  - **Targeted null (knockout):** **Tmhs tm1Kjn** (LacZ knock-in/null); Longo-Guess et al. report the knockout phenotype is **identical to the hscy missense mutant, confirming the deleterious nature of the hscy cysteine-to-phenylalanine change** ([Longo-Guess 2007](https://link.springer.com/doi/10.1007/s00335-007-9049-x)).
  - **Phenotype recapitulation:** Congenital deafness + vestibular/circling dysfunction; **mildly abnormal/disorganized hair bundles**; reduced tip-link number; reduced stereocilia PCDH15/TMC1; **severely (not completely) impaired mechanotransduction** ([Xiong 2012, Cell](https://pmc.ncbi.nlm.nih.gov/articles/PMC3522178/); [Beurg 2024, PMID 38194445](https://pmc.ncbi.nlm.nih.gov/articles/PMC10801851/)). Mouse shows **more prominent vestibular dysfunction and organ-of-Corti degeneration** than typical human DFNB67 — a notable **model limitation** (human vestibular involvement is variable/milder; human loss is largely congenital-stable).
  - **Research applications:** Dissecting the MET-channel complex (LHFPL5–PCDH15–TMC1–TMIE), tip-link assembly, gating-spring biophysics, and force transmission ([Xiong 2012](https://pmc.ncbi.nlm.nih.gov/articles/PMC3522178/); [Beurg 2024](https://pmc.ncbi.nlm.nih.gov/articles/PMC10801851/)).
- **Zebrafish:** *lhfpl5a/lhfpl5b* models used for hair-bundle/stereocilia localization and mechanotransduction studies (retrieved via search, [PMC10337519](https://pmc.ncbi.nlm.nih.gov/articles/PMC10337519)).
- **Resources:** MGI (mouse), ZFIN (zebrafish); IMPC/KOMP conditional and knockout lines were not individually verified this session.

---

## Key References (retrieved this session)

1. Shabbir MI, et al. *Mutations of human TMHS cause recessively inherited non-syndromic hearing loss.* J Med Genet. 2006;43(8):634–640. **PMID 16459341**. https://pubmed.ncbi.nlm.nih.gov/16459341/
2. Kalay E, et al. *Mutations in the lipoma HMGIC fusion partner-like 5 (LHFPL5) gene cause autosomal recessive nonsyndromic hearing loss.* Hum Mutat. 2006;27(7):633–639. **PMID 16752389**. https://pubmed.ncbi.nlm.nih.gov/16752389/
3. Xiong W, et al. *TMHS is an integral component of the mechanotransduction machinery of cochlear hair cells.* Cell. 2012. https://pmc.ncbi.nlm.nih.gov/articles/PMC3522178/
4. Beurg M, Schwalbach ET, Fettiplace R. *LHFPL5 is a key element in force transmission from the tip link to the hair cell mechanotransducer channel.* PNAS. 2024;121(3):e2318270121. **PMID 38194445**. https://pmc.ncbi.nlm.nih.gov/articles/PMC10801851/
5. Longo-Guess CM, et al. (hurry-scurry / Tmhs mouse). Mamm Genome. 2007. https://link.springer.com/doi/10.1007/s00335-007-9049-x | PMC2613174
6. (2018) *Novel LHFPL5 variants in Pakistani families with DFNB67.* J Hum Genet. https://www.nature.com/articles/s10038-018-0502-3
7. NCBI Gene 222662 (LHFPL5): https://www.ncbi.nlm.nih.gov/gene/222662 ; UniProt Q4KL25: https://uniprot.org/uniprotkb/Q4KL25/entry
8. MedGen C1853223 / OMIM 610265 (DFNB67): https://https.ncbi.nlm.nih.gov/medgen/343997 ; ClinVar RCV000001764: https://ncbi.nlm.nih.gov/clinvar/RCV000001764

**Principal gaps (sources blocked this session):** OMIM full clinical synopsis and allelic-variant table (mirror proxy-refused), Nature 2018 full text (proxy-refused), Wikipedia LHFPL5 (proxy-refused), and direct PMC full texts (CAPTCHA). Precise gnomAD pLI/LOEUF, a DFNB67 prevalence figure, verified UBERON/NCIT/NCBITaxon CURIEs, and a longitudinal natural-history/progression study were not obtained and should be completed before final KB ingestion.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 11 |
| Resolved | 11 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| References weighed for topical relevance | 11 |
| On topic | 6 |
| Off topic | 0 |

All extracted references resolved successfully.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 13 |
| Resolved | 8 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 4 |

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `OMIM:610265` (2 mentions)
- `OMIM:609427` (1 mention)
- `DOID:0110518` (3 mentions)
- `MGI:3055797` (3 mentions)

8 of 13 terms resolved to a current term; the rest could not be looked up either way.