---
provider: claude_code
model: claude-haiku-5-5, claude-opus-4-8
cached: false
start_time: '2026-12-23T22:30:43.740166'
end_time: '2026-12-23T22:39:24.689519'
duration_seconds: 520.95
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Cerebellar Atrophy With Seizures and Variable Developmental Delay
  mondo_id: MONDO:0032788
  category: Mendelian
  causal_genes: CACNA2D2
  omim_id: OMIM:618501
  synonyms: CASVDD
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
  web_search_requests: 4
  num_turns: 21
  total_cost_usd: 1.7555654250000006
  session_id: 377d258e-d80d-4b40-a317-0021ba171e06
  stop_reason: end_turn
  permission_denials: 4
  denied_tools:
  - Bash
  - Read
  tool_calls: 78
  retrieval_calls: 74
  assistant_text_blocks: 9
citation_count: 13
reference_validation:
  total_references: 20
  verified: 20
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 17
  quotes_valid: 12
  quotes_unsupported: 5
  unsupported_quote_references:
  - PMID:31402629
  - PMID:23339110
  - PMID:30410802
  relevance_assessed: 20
  on_topic: 13
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 43
  verified: 39
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 29
  labels_matching: 29
  not_configured: 3
  not_configured_terms:
  - OMIM:618501
  - DOID:0070741
  - MGI:1929813
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Cerebellar Atrophy With Seizures and Variable Developmental Delay
- **MONDO ID:** MONDO:0032788 (if available)
- **Causal gene(s):** CACNA2D2
- **OMIM:** OMIM:618501
- **Synonyms:** CASVDD
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Cerebellar Atrophy With Seizures and Variable Developmental Delay** covering all of the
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

I'll research this disease systematically. Let me start by loading the search tool and running initial queries.

Let me run several initial searches in parallel.

Let me fetch the key primary papers in parallel.

PMC is blocking automated fetches. Let me check the proxy README and try Europe PMC instead.

Let me try Europe PMC via the REST API, which serves full text to automated clients.

Curl isn't permitted. Let me use the web-fetch agent on Europe PMC endpoints, which typically serve full text to automated clients.

I have strong primary-source detail. Let me fetch the two remaining key papers (Edvardson 2013 original; Valence 2019 ataxia paper) and the ducky-mouse knockout paper, plus verify gene/ontology identifiers.

Let me verify the ontology identifiers via the EBI OLS API before writing.

I now have sufficient primary-source material. Here is the report.

---

# Research Report: Cerebellar Atrophy With Seizures and Variable Developmental Delay (CASVDD)

**MONDO:0032788 (cerebellar atrophy with seizures and variable developmental delay) · OMIM:618501 · Causal gene: `HGNC:1400` CACNA2D2**

> **Interpretation note / scope:** This report concerns the autosomal-recessive neurodevelopmental/epilepsy disorder caused by **biallelic variants in CACNA2D2** (encoding the α2δ-2 auxiliary subunit of voltage-gated calcium channels). The disease name is descriptive rather than a serial number, and all retrieved identifiers (OMIM 618501, MONDO:0032788, DOID:0070741) map consistently to the CACNA2D2 gene, so there is no gene/OMIM ambiguity here. The literature base is small (≈5 families / ≤10 individuals reported through 2019), so several template sections are sparse or not applicable; these are flagged explicitly. A recurring literature caveat is that the two earliest families (Edvardson 2013; Pippucci 2013) also carried homozygous **CELSR3** variants, treated by later authors as incidental but historically a confounder.

**Evidence base retrieved this session (primary literature):**
- **Edvardson et al. 2013**, *J Med Genet* 50(2):118–123 — PMID 23339110, DOI 10.1136/jmedgenet-2012-101223 (first human report).
- **Pippucci et al. 2013**, *PLoS ONE* 8(12):e82154 — PMID 24358150, DOI 10.1371/journal.pone.0082154, PMC3864908.
- **Butler et al. 2018**, *Case Reports in Genetics* 2018:6308283 — PMID 30410802, DOI 10.1155/2018/6308283, PMC6205307.
- **Punetha et al. 2019**, *Ann Clin Transl Neurol* 6(8):1395–1406 — PMID 31402629, DOI 10.1002/acn3.50824, PMC6689679 (case series + review of all 9 individuals).
- **Valence et al. 2019**, *Genet Med* 21(3):553–563 — PMID 29997391, DOI 10.1038/s41436-018-0089-2 (congenital ataxia exome study; source of the Portuguese ataxia case, per Punetha's summary table).
- **Ivanov et al. 2004**, *Am J Pathol* 165(3):1007–1018 — PMID 15331424, DOI 10.1016/S0002-9440(10)63362-7, PMC1618598 (Cacna2d2-knockout mouse).
- **Barclay et al. 2001**, *J Neurosci* 21(16):6095 — PMID 11487633 (ducky mouse / Cacna2d2).
- **Geisler et al. 2021**, *Front Synaptic Neurosci* 13:634412 — PMID 33679366 (α2δ mouse models).
- **Gao/Barclay gene cloning 2000** — PMID 10766861 (functional properties of CACNA2D2).

Evidence types are human clinical (case series, n small), in vitro/heterologous electrophysiology (*Xenopus* oocytes), patient-tissue expression studies (muscle), and model-organism (mouse). No randomized trials, registries, or population-scale data exist for this disease.

---

## 1. Disease Information

**Overview.** CASVDD is a rare autosomal-recessive neurological disorder. The core, invariant feature across reported patients is **cerebellar atrophy** (typically of the vermis) on brain MRI, accompanied in most patients by early-onset refractory **seizures** and **variable developmental delay / intellectual disability**, i.e., a developmental and epileptic encephalopathy (DEE) phenotype. A minority present at the mild end as congenital nonprogressive cerebellar ataxia with little or no epilepsy. MedGen describes it as "an autosomal recessive neurologic disorder characterized by cerebellar ataxia associated with atrophy of the cerebellar vermis on brain imaging" (MedGen UID 1683734, via search). Punetha et al. concluded CACNA2D2 is a disease gene with a spectrum "that includes DEE, ataxia, and cerebellar atrophy" and noted that "**cerebellar atrophy is shared among all**" nine individuals reported to that point (PMID 31402629).

**Key identifiers (all retrieved/verified this session):**
- **OMIM:** 618501 (phenotype); 607082 (CACNA2D2 gene).
- **MONDO:** MONDO:0032788 (cerebellar atrophy with seizures and variable developmental delay) — verified via OLS.
- **Disease Ontology:** DOID:0070741 (via MGI/search).
- **MedGen:** UID 1683734.
- **KEGG DISEASE:** H02645.
- **ICD-10 / ICD-11 / MeSH:** No specific dedicated code retrieved; the disorder has no distinct ICD/MeSH entry and would be coded under generic categories (e.g., cerebellar ataxia / epileptic encephalopathy). *Not available as a specific code.*

**Synonyms / alternative names:** CASVDD; "cerebellar atrophy with seizures and variable developmental delay"; historically described as "early infantile epileptic encephalopathy associated with a high voltage-gated calcium channelopathy" (Edvardson 2013 title, PMID 23339110) and as CACNA2D2-related developmental and epileptic encephalopathy.

**Information source type:** Derived from **individual patient reports** (published case reports/series) aggregated by OMIM/MedGen/MONDO — not from EHR-scale or registry data.

---

## 2. Etiology

**Primary cause (genetic).** The disease is caused by **biallelic (recessive) pathogenic variants in CACNA2D2**. The gene "has a high probability of being loss-of-function intolerant, that is, pLI … score of 1" (Punetha et al., PMID 31402629), and segregation follows "autosomal recessive (AR) disease trait" expectations (same source). The mechanism is loss of α2δ-2 function (see §4, §6).

**Genetic risk factors.**
- *Causal variants:* homozygous or compound-heterozygous CACNA2D2 variants (missense, nonsense, frameshift) — enumerated in §4. `HP:0000007 (Autosomal recessive inheritance)`.
- *Susceptibility loci / modifier genes / GWAS:* none established. This is a monogenic Mendelian disorder; no GWAS loci apply.
- *Consanguinity:* a major contributor — most reported families are consanguineous (Turkish, Afghani first-cousin, Italian first-cousin, Arab/Palestinian), reflecting the recessive mechanism (PMID 31402629; PMID 24358150; PMID 23339110).

**Environmental risk factors.** None identified. There is no evidence for toxic, infectious, occupational, dietary, or lifestyle contributions; disease is determined by genotype. Sex does not appear to modify risk (both sexes affected).

**Protective factors.** None genetically or environmentally established. (No protective alleles or modifier data retrieved.)

**Gene–environment interactions.** None reported. One relevant *age* effect is proposed by Punetha et al.: "**Age at presentation may affect apparent penetrance of neurogenetic trait manifestations**" and particular endophenotypes (seizures vs ataxia) — i.e., phenotype expression is age-dependent, not environment-dependent (PMID 31402629).

---

## 3. Phenotypes

Frequencies below are approximate, derived from the ≤9–10 individuals reported through 2019 (Punetha et al. pooled analysis, PMID 31402629; individual papers). All are human clinical observations. Suggested HPO terms are verified CURIEs.

| Phenotype | Type | HPO term | Onset | Severity / course | Frequency (reported individuals) |
|---|---|---|---|---|---|
| Cerebellar atrophy (esp. vermis) | Imaging/structural | `HP:0001272 (Cerebellar atrophy)`; `HP:0006855 (Cerebellar vermis atrophy)` | Congenital–childhood (often appears/progresses over first years; normal early MRI in some) | Progressive in DEE cases | **~100% (9/9)** — "cerebellar atrophy is shared among all" (PMID 31402629) |
| Seizures (refractory) | Clinical sign | `HP:0001250 (Seizure)` | First year of life (1 month–7 months typical); range to absence of seizures | Severe, drug-resistant in most | **~8/9**; drug-resistant in "7/8 individuals" (PMID 31402629) |
| Developmental delay / intellectual disability | Behavioral/cognitive | `HP:0001263 (Global developmental delay)`; `HP:0001249 (Intellectual disability)` | Infancy | Variable (severe to absent) | Most; **variable** — the defining "variable" feature |
| Ataxia / cerebellar dysfunction | Clinical sign | `HP:0001251 (Ataxia)`; `HP:0001310 (Dysmetria)` | Congenital–childhood | Mild to moderate; nonprogressive in mild cases | Common |
| Hypotonia (axial) | Clinical sign | `HP:0001252 (Hypotonia)` | Infancy | Moderate | Multiple (e.g., Butler, Pippucci, Punetha Family 2) |
| Abnormal eye movements / nystagmus / strabismus / oculomotor apraxia | Clinical sign | `HP:0000639 (Nystagmus)`; `HP:0000486 (Strabismus)` | Infancy | — | Several (Butler jerky eye movements; Pippucci oculomotor apraxia, strabismus, nystagmus) |
| Dyskinesia / choreoathetoid movements | Clinical sign | `HP:0100660 (Dyskinesia)`; `HP:0001266 (Choreoathetosis)` | Infancy–childhood | — | Edvardson (choreiform), Pippucci (dyskinetic/myoclonic) |
| Cerebral atrophy (mild) | Imaging | `HP:0002059 (Cerebral atrophy)` | Childhood–adult | Mild | Punetha Family 1 ("marked cerebellar and mild cerebral atrophy") |

**Seizure semiology (sub-phenotypes), with HPO:** generalized tonic-clonic / bilateral tonic-clonic `HP:0002069 (Bilateral tonic-clonic seizure)`; typical absence `HP:0011147 (Typical absence seizure)`; myoclonic `HP:0032794 (Myoclonic seizure)`; atonic `HP:0010819 (Atonic seizure)`; focal-onset `HP:0007359 (Focal-onset seizure)`. Punetha: "Affected individuals in all five DEE families show different seizure types" (PMID 31402629). The overall picture is an epileptic encephalopathy `HP:0200134 (Epileptic encephalopathy)`.

**Dysmorphism:** reported in the Pippucci case (bilateral epicanthus, arched palate, pronounced Cupid's bow, narrow nares, 4th/5th-finger clinodactyly), but not a consistent disease feature (PMID 24358150).

**Quality-of-life impact (per-phenotype).** No formal QoL instrument (EQ-5D/SF-36/PROMIS) data exist for this ultra-rare disease — *not available*. Functionally, severe cases are non-ambulatory and non-verbal (Punetha Family 1 brother "cannot walk unassisted," "a limited vocabulary of a few words"; Family 2 proband "had not walked," few words; PMID 31402629), implying high care dependence and major QoL impact. The mild ataxia end (Valence case) has substantially preserved function with normal cognition.

---

## 4. Genetic / Molecular Information

**Causal gene.** **CACNA2D2** — `HGNC:1400`; NCBI Gene 9254; Ensembl ENSG00000007402; OMIM gene 607082; cytoband **3p21.31**, GRCh38 chr3:~50,362,613–50,504,244, minus strand (NCBI Gene/MGI, via search). Reference transcript **NM_006030** (NP_006021). Encodes the **α2δ-2** auxiliary subunit of high-voltage-gated calcium channels. Mouse ortholog **Cacna2d2**, MGI:1929813; "Mouse and human α2δ-2 are 95% identical" (Pippucci, PMID 24358150).

**Pathogenic / reported variants (NM_006030):**

| Variant (cDNA) | Protein | Type | Zygosity | Family / origin | Reference |
|---|---|---|---|---|---|
| c.3119A>G | p.(Leu1040Pro) | Missense | Homozygous | 3 sibs, consanguineous (Arab/Palestinian) | Edvardson 2013, PMID 23339110 |
| c.1295delA | p.(Asn432Thrfs*35) / p.Asn432fs | Frameshift (null) | Homozygous | Italian, first-cousin | Pippucci 2013, PMID 24358150 |
| c.782C>T | p.(Pro261Leu) | Missense | Comp. het (in *trans*) | Butler case | Butler 2018, PMID 30410802 |
| c.3137T>C | p.(Leu1046Pro) | Missense | Comp. het (in *trans*) | Butler case | Butler 2018, PMID 30410802 |
| c.1778G>C | p.(Arg593Pro) | Missense | Homozygous | 2 sibs, Turkish consanguineous | Punetha 2019, PMID 31402629 |
| c.485_486del(AT) | p.(Tyr162Ter) | Nonsense/null | Homozygous | Afghani, first-cousin | Punetha 2019, PMID 31402629 |
| c.2971G>A | p.(Asp991Asn) | Missense | Homozygous | Portuguese (congenital ataxia) | Valence 2019 (per Punetha table), PMID 29997391 / 31402629 |

**Variant classification (ACMG/AMP).** Butler's two variants were "variants of uncertain significance according to the ACMG-AMP classification criteria" (PMID 30410802). Punetha's Family 1 variant was deposited in ClinVar (SCV000920875) and predicted damaging (SIFT/PolyPhen-2/MutationTaster; CADD 34); Family 2's nonsense variant (SCV000551913.2) was classed as potential loss of function (PMID 31402629). `p.Leu1046Pro` lies adjacent to the earlier disease variant `p.Leu1040Pro` (Butler).

**Allele frequencies (population databases).** The variants are rare/private: Butler noted "the p.L1046P variant is absent from the gnomAD database, while p.P261L is only observed once out of 245,184 alleles" (PMID 30410802); Punetha reported both of their variants "absent from gnomAD, ExAC, ARIC, and ESP" (PMID 31402629).

**Somatic vs germline.** All **germline**, biallelic, inherited from heterozygous carrier parents. No somatic/COSMIC relevance (not a neoplastic disease).

**Functional consequence — loss of function.** The unifying mechanism is **reduced or abolished α2δ-2 function** → reduced calcium-channel current:
- Edvardson: in *Xenopus laevis* oocytes, α2δ-2-L1040P "reduced current density of both N-type (CaV2.2) and L-type (CaV1.2) channels"; mutant protein was synthesized normally but failed to increase α1B plasma-membrane expression or accelerate inactivation (PMID 23339110). Abstract: dysfunction "resulting in reduced current density and slow inactivation in neuronal calcium channels."
- Pippucci (null frameshift): the variant "essentially abolished α2δ-2 expression"; patient muscle showed protein at "3% of expression" vs controls and ~80% mRNA reduction; the truncated α2 "lacks anchoring to the membrane and therefore is unable to assemble with the pore forming subunit" (PMID 24358150).

**Modifier genes.** None validated. CELSR3 variants co-occurred in the two earliest families but are now regarded as incidental; Butler's and Punetha's families argue CACNA2D2 alone is causal (PMID 30410802; PMID 31402629).

**Epigenetic information / chromosomal abnormalities.** *Not applicable / none reported* — no methylation signature, no cytogenetic abnormality; the disorder is caused by small-scale sequence variants.

---

## 5. Environmental Information

No environmental, lifestyle, or infectious contributors are implicated. CASVDD is a monogenic recessive disorder. Environmental factors `not applicable`; lifestyle factors `not applicable`; infectious agents `not applicable`. (The only non-genetic "trigger" noted is intercurrent illness provoking seizures in an already-affected child — Butler: seizures "mainly during illness" — a seizure trigger, not a disease cause; PMID 30410802.)

---

## 6. Mechanism / Pathophysiology

### Ordered causal chain (initiating lesion → clinical manifestation)

1. **Biallelic loss-of-function/damaging variant in CACNA2D2** (germline, recessive) → **loss or marked reduction of functional α2δ-2 protein.** *Demonstrated* at protein level for the null allele (3% of control in muscle; PMID 24358150) and functionally for the missense allele (PMID 23339110).
2. α2δ-2 deficiency → **impaired assembly, trafficking, and plasma-membrane insertion of the pore-forming α1 subunit** of high-voltage-gated calcium channels (α2δ "acts mainly by enhancing the trafficking or reducing the turnover of the channel complex in the plasma membrane"; PMID 24358150). *Demonstrated* in heterologous cells (wild-type α2δ-2 raised α1B surface expression 2.5–3-fold; mutant did not; PMID 23339110). `GO:0005891 (voltage-gated calcium channel complex)`, `GO:0005886 (plasma membrane)`.
3. Reduced surface channels + altered gating (slowed inactivation) → **reduced calcium-channel current density** in neurons, with disturbed Ca²⁺ entry during depolarization (`GO:0070588 (calcium ion transmembrane transport)`; `GO:0005246 (calcium channel regulator activity)`). Edvardson: "prolonged calcium entry during depolarisation and changes in surface density of calcium channels caused by deficient α2δ2 could underlie the epileptic phenotype" (*proposed*; PMID 23339110).
4. Because α2δ-2 is "mostly abundant in the cerebellum and particularly in **Purkinje cells**" and contributes mainly to CaV2.1 (P/Q-type) current in central synapses (PMID 24358150), the defect is **cell-type-selective for cerebellar circuitry.** `CL:0000121 (Purkinje cell)`, `CL:0001031 (cerebellar granule cell)`, `UBERON:0002129 (cerebellar cortex)`.
5. **Branch A — cerebellar neurodegeneration:** impaired Ca²⁺ signaling → (in mouse) **cerebellar granule-cell apoptosis followed by Purkinje-cell depletion** → **cerebellar (vermian) atrophy** → **ataxia/dysmetria**. Granule→Purkinje sequence *demonstrated in mouse* (Ivanov 2004, PMID 15331424); atrophy *demonstrated in humans by MRI* (`GO:0051402 (neuron apoptotic process)`).
6. **Branch B — network hyperexcitability:** altered thalamocortical/cerebellar Ca²⁺-channel function → **spike-wave discharges and seizures / epileptic encephalopathy** (ducky mouse shows "behavioral arrest synchronous with spike-wave discharges"; PMID 24358150, PMID 11487633).
7. **Branch C — developmental:** disrupted calcium-dependent neuronal signaling during development → **developmental delay / intellectual disability** (*inferred* mechanistically; the "variable" severity is attributed by Punetha partly to residual α2δ-2 activity and to age at ascertainment; PMID 31402629).

**Upstream vs downstream.** Upstream = CACNA2D2 LoF and failed α1 trafficking; midstream = reduced neuronal Ca²⁺ current; downstream = cerebellar neuronal death/atrophy, network hyperexcitability, and the clinical triad.

**Molecular pathways / protein dysfunction.** α2δ-2 is a GPI-anchored/membrane-associated auxiliary subunit post-translationally cleaved into an extracellular α2 peptide and a membrane-anchored δ peptide; it modulates channel "assembly and trafficking," channel density, and kinetics (PMID 31402629; PMID 24358150). It partners chiefly with **CaV2.1 (P/Q-type)** and also CaV2.2 (N-type)/CaV1.2 (L-type) (PMID 24358150; PMID 23339110). No canonical signaling cascade (Wnt/MAPK/mTOR) is implicated; the lesion is at the ion-channel level.

**Cellular processes.** Neuronal apoptosis (cerebellar granule cells → Purkinje cells; mouse), impaired synaptic Ca²⁺ signaling, reduced cortical volume/synaptic connectivity in ducky (PMID 33679366). **Metabolic / immune / infectious / fibrotic mechanisms: not applicable.**

**A non-canonical role** (context, not established in human disease): α2δ-2 can form a complex with GluK1 kainate receptors independent of calcium-channel activity (2021 finding, via search). *Mechanistic relevance to CASVDD unproven.*

**Molecular profiling.** The only patient-tissue "omics"-adjacent data are Pippucci's muscle **RT-qPCR** (proband ~80% mRNA reduction) and **western blot** (proband ~3% protein) (PMID 24358150). No transcriptomic/proteomic/metabolomic/single-cell/spatial/CRISPR-screen datasets specific to this disease were retrieved — *not available*.

---

## 7. Anatomical Structures Affected

- **Organ level (primary):** Brain — specifically the **cerebellum** `UBERON:0002037 (cerebellum)`, with predilection for the **cerebellar vermis** `UBERON:0004720 (cerebellar vermis)` and `UBERON:0002129 (cerebellar cortex)`. Secondary/variable: cerebral cortex (mild cerebral atrophy — Punetha Family 1, PMID 31402629); corpus callosum (foreshortened CC noted in one Punetha MRI).
- **Body system:** **Nervous system** (central). Mouse data also implicate the **cardiovascular system** (Cacna2d2-KO mice show cardiac abnormalities/bradycardia; Ivanov 2004, PMID 15331424) and **auditory system** (α2δ-2 in hair cells; ducky mice have raised ABR thresholds — via search); **cardiac/auditory involvement in humans is not established**.
- **Tissue / cell level:** Nervous tissue — **cerebellar Purkinje cells** `CL:0000121 (Purkinje cell)` and **cerebellar granule cells** `CL:0001031 (cerebellar granule cell)` (Purkinje-cell enrichment of α2δ-2; mouse neurodegeneration sequence).
- **Subcellular level:** **Plasma membrane** `GO:0005886 (plasma membrane)` and the **voltage-gated calcium channel complex** `GO:0005891 (voltage-gated calcium channel complex)`; trafficking defect implicates the secretory/membrane-insertion pathway.
- **Localization / lateralization:** Cerebellar atrophy is characteristically **bilateral/midline (vermian)**; in the mild Valence case "localized to superior vermis," in DEE cases "marked diffuse" cerebellar atrophy (Punetha table, PMID 31402629).

---

## 8. Temporal Development

- **Onset.** Congenital to early infancy. Seizures typically begin in the **first year of life** (1 month–7 months in DEE cases; range includes a single febrile seizure at 1 year or near-absence of seizures at the mild end). Ataxia/cerebellar signs are congenital in mild cases. Onset pattern: early, often subacute with refractory seizure escalation.
- **Progression.** Seizures are **drug-resistant / refractory** in most (7/8; PMID 31402629). **Cerebellar atrophy is progressive** in DEE cases (notably, several patients had normal early MRI that later showed atrophy — Butler's MRI was normal through ~2 years then showed atrophy at 29 months; PMID 30410802). Developmental trajectory: static-to-slowly-progressive encephalopathy; non-ambulatory, minimally verbal in severe cases.
- **Course patterns / remission.** One notable pattern: in Punetha Family 1, the affected sister's "seizures spontaneously resolved following puberty" and she became seizure-free (PMID 31402629) — suggesting an age-dependent window. Butler's patient achieved long seizure-free intervals (up to 150 days) and 6 months' freedom on ketogenic diet, with recurrences (PMID 30410802). Pippucci's absences improved on ethosuximide (PMID 24358150).
- **Disease duration.** Chronic/lifelong. Survival into adulthood occurs (Punetha Family 1 sibs evaluated at 24 and 29 years), but early death is possible (see §11).
- **Critical period for intervention:** none established; the puberty-associated seizure remission and the progressive nature of atrophy suggest the infantile/childhood window is where seizure burden is greatest.

---

## 9. Inheritance and Population

- **Inheritance pattern:** **Autosomal recessive** `HP:0000007 (Autosomal recessive inheritance)` — segregation "in accordance with Mendelian expectations for an autosomal recessive (AR) disease trait" (PMID 31402629). Biallelic (homozygous or compound-heterozygous).
- **Penetrance / expressivity:** Appears high for the cerebellar-atrophy endophenotype (9/9), but with **highly variable expressivity** for seizures and cognition (hence "variable developmental delay" in the name). Punetha explicitly propose **age-dependent apparent penetrance** of individual manifestations (PMID 31402629). Genomics England lowered the panel rating toward amber because "developmental delay is variable amongst patients" (PanelApp, via search).
- **Genotype–phenotype:** null/severe LoF alleles tend to associate with the severe DEE end; a missense allele (p.Asp991Asn) with the mild congenital-ataxia end. Pippucci proposed phenotype "may depend on different levels of residual α2δ-2 activity" (PMID 24358150, *authors' hypothesis*).
- **Consanguinity:** strongly associated — most families consanguineous (see §2).
- **Genetic anticipation / repeat expansion:** not applicable. **Germline mosaicism / founder effects:** none reported. **Carrier frequency:** not established (variants are private; CACNA2D2 is pLI = 1, i.e., LoF-intolerant; PMID 31402629).
- **Epidemiology — prevalence/incidence:** **Unknown; ultra-rare.** Fewer than ~10 affected individuals from ~5 families were reported through 2019 (PMID 31402629). No Orphanet prevalence estimate or registry data were retrieved. *Not available as a rate.*
- **Population demographics:** Reported families are geographically diverse (Arab/Palestinian, Italian, Portuguese, Turkish, Afghani), consistent with private recessive variants rather than a founder population. **Sex ratio:** both sexes affected; no sex predilection evident. **Age distribution:** affected from infancy; reported individuals span infancy to ~29 years.

---

## 10. Diagnostics

- **Primary diagnostic modality — genetic testing.** Diagnosis rests on identifying **biallelic CACNA2D2 variants**. In practice the gene has been found via **trio/singleton whole-exome sequencing** (Edvardson homozygosity mapping + exome; Butler trio WES after a negative panel; Punetha WES via Centers for Mendelian Genomics + GeneMatcher) and via **epilepsy/ataxia gene panels** (Punetha Family 2 via Invitae epilepsy panel; Valence via congenital-ataxia panel/exome) (PMIDs 23339110, 30410802, 31402629, 29997391). WES/WGS is high-yield because the phenotype overlaps many DEE/ataxia genes. Sanger confirmation + parental segregation establishes biallelic status. **GeneMatcher** was instrumental in cohort assembly (PMID 31402629).
- **Neuroimaging — key supportive test.** **Brain MRI** showing **cerebellar (vermian) atrophy** is the most consistent finding ("prominence of cerebellar fissures with a normal brainstem, consistent with cerebellar atrophy," Butler, PMID 30410802; "marked cerebellar and mild cerebral atrophy," Punetha, PMID 31402629). Importantly, **early MRI may be normal**, so repeat imaging is warranted.
- **Electrophysiology — EEG.** Supports the epileptic encephalopathy: multifocal spikes, generalized 2.5–4 Hz spike-and-slow-wave, 3 Hz spike-wave with typical absences, photoparoxysmal responses, background slowing (Butler, Pippucci, Punetha).
- **Laboratory / biochemical tests.** Characteristically **nondiagnostic / normal** — "Previous biochemical testing was nondiagnostic" (Butler, PMID 30410802); metabolic workup, karyotype, Angelman/Dravet testing normal in Pippucci (PMID 24358150). No disease-specific biomarker exists. A **muscle biopsy** demonstrating reduced CACNA2D2 mRNA/protein was used as functional confirmation in one case but is not a routine diagnostic (PMID 24358150).
- **Diagnostic criteria:** No formal consensus criteria. Practically: early-onset refractory multi-type seizures and/or cerebellar ataxia + cerebellar atrophy on MRI + biallelic CACNA2D2 variants. Butler recommended considering CACNA2D2 "in people with cerebellar dysfunction and multiple seizure types beginning in the first year of life" (PMID 30410802).
- **Differential diagnosis:** other early-infantile developmental/epileptic encephalopathies and congenital cerebellar ataxias, especially other calcium-channelopathies — **CACNA1A** (absence epilepsy + cerebellar ataxia; overlaps clinically — PMID 24358150), **CACNA2D1** (also linked to epileptic encephalopathy/ataxia; PMID 31402629). CELSR3 historically co-segregated and must be distinguished.
- **Screening:** No newborn or population screening exists. **Carrier/cascade testing** of relatives and **prenatal/preimplantation testing** are feasible once the familial variants are known (standard for AR disorders).
- **Omics/liquid biopsy diagnostics:** `not applicable`.

---

## 11. Outcome / Prognosis

- **Survival / mortality.** No formal survival statistics. Survival into adulthood occurs (Punetha Family 1: 24 and 29 years). **Premature death can occur**: the Punetha Family 2 proband "died less than 48 hours after [vagal nerve stimulator] insertion due to broncho-aspiration" (PMID 31402629) — a procedural/aspiration death in a severely affected child rather than a direct disease mechanism. Early death is a prominent feature of the mouse model (Ivanov 2004; see §15) but human disease-specific mortality rates are *not available*.
- **Morbidity / function.** Severe end: non-ambulatory, non-verbal, refractory epilepsy, intellectual disability, high care dependence (Punetha). Mild end: nonprogressive congenital ataxia with normal cognition and essentially no epilepsy (Valence case). Thus outcome is **highly variable** and strongly genotype-dependent.
- **Disease course / complications.** Refractory seizures with status risk; feeding/aspiration risk (axial hypotonia, bulbar involvement); progressive cerebellar atrophy. QoL instruments: *not available*.
- **Prognostic factors.** Variant type/residual α2δ-2 activity (null/severe → DEE; hypomorphic missense → milder/ataxia-predominant), seizure control, and **age** (possible spontaneous seizure remission around puberty in at least one patient; PMID 31402629). No validated prognostic biomarker.
- **Recovery potential.** Cerebellar atrophy is structural and not expected to reverse; seizures may improve with treatment or age in some, but neurodevelopmental deficits are generally persistent.

---

## 12. Treatment

No disease-specific or approved therapy exists; management is **symptomatic (anti-seizure) and supportive**. All evidence is anecdotal (single cases).

- **Pharmacotherapy (anti-seizure medications) `NCIT:C264 (Anticonvulsant Agent)`.** Agents tried across cases: levetiracetam, oxcarbazepine, topiramate, clonazepam, phenobarbital, valproate/valproic acid `CHEBI:39867 (valproic acid)`, lamotrigine, clobazam, amantadine, and **ethosuximide** `CHEBI:4887 (ethosuximide)`. **Most patients are drug-resistant** (7/8; PMID 31402629). Notable partial responses: **ethosuximide improved absence seizures** (Pippucci, PMID 24358150; and in Butler's regimen); valproate + clonazepam + ketogenic diet gave long seizure-free intervals (Butler, PMID 30410802).
- **Ketogenic diet `NCIT:C173168 (Ketogenic Diet)`.** In Butler's patient it produced "six months of seizure freedom; however, seizures recurred," and overall the patient "did appear to experience improvement while on the ketogenic diet" (PMID 30410802). A reasonable adjunct in refractory cases.
- **Device / surgical.** **Vagus nerve stimulation** was attempted in one severe case (Punetha Family 2) but was followed by fatal aspiration within 48 h (PMID 31402629) — a cautionary outcome, not evidence for or against efficacy. No resective surgery role (generalized/multifocal disease).
- **Mechanistically rational but unproven:** because α2δ-2 is the receptor for **gabapentin** `CHEBI:42797 (gabapentin)` and **pregabalin** `CHEBI:64356 (pregabalin)` (PMID 31402629), these gabapentinoids are of theoretical interest, but **no efficacy in this disease has been demonstrated**; retrieved claims of benefit were unverified summary content and should not be relied upon.
- **Supportive/rehabilitative care:** physical/occupational/speech therapy, feeding and aspiration precautions, developmental support — standard for severe DEE, though not formally studied here.
- **Pharmacogenomics / gene / cell / RNA / targeted / immunotherapy:** `not applicable / none reported`. No clinical trials (no NCT identifiers retrieved) target this disease.
- **Personalized medicine:** genotype may guide expectations (ethosuximide for absence-predominant; counseling on severity by variant class), but no validated genotype-directed protocol exists.

---

## 13. Prevention

- **Primary prevention.** The only effective measure is **genetic counseling and reproductive planning** for at-risk (especially consanguineous) families once the familial CACNA2D2 variants are known: **carrier testing, cascade screening, prenatal diagnosis, and preimplantation genetic testing** (standard AR-disorder options). `HP:0000007 (Autosomal recessive inheritance)` implies ~25% recurrence risk per pregnancy for carrier couples.
- **Secondary prevention / early detection.** Early MRI + EEG + genetic testing in an infant with early seizures or congenital ataxia enables earlier diagnosis and seizure management; note MRI can be normal early.
- **Tertiary prevention.** Optimized anti-seizure therapy, aspiration precautions, and developmental/rehabilitative support to limit complications.
- **Immunization / vaccines / public-health / environmental interventions:** `not applicable` (no infectious or environmental cause).
- **No primary prevention is possible at the population level** given the rarity and germline recessive etiology.

---

## 14. Other Species / Natural Disease

- **Taxonomy / orthologs.** Mouse **Cacna2d2** (MGI:1929813) `NCBITaxon:10090 (Mus musculus)`; human `NCBITaxon:9606 (Homo sapiens)`. "Mouse and human α2δ-2 are 95% identical," underscoring strong evolutionary conservation of the mechanism (PMID 24358150).
- **Naturally occurring animal disease.** The **"ducky" (du) and "ducky-2J" (du²ᴶ) mouse mutants** are *spontaneous* natural Cacna2d2 loss-of-function models exhibiting absence epilepsy (spike-wave discharges with behavioral arrest), cerebellar ataxia, and early death — a close natural analog of the human disease (Barclay 2001, PMID 11487633; Pippucci PMID 24358150). A **CACNA2D2 missense variant in Angus cattle** was reported (Jacinto et al. 2026, *Anim Genet*, DOI 10.1002/age.70086, retrieved via search) — potential veterinary/comparative relevance; details not fetched.
- **Comparative biology.** The ducky phenotype and targeted knockout recapitulate the human cerebellar + epileptic phenotype, strongly supporting mechanistic conservation; Pippucci: "The striking similarity between the patient's and the ducky mouse model phenotypes strongly implicated CACNA2D2 in the disease pathogenesis" (PMID 24358150).
- **Zoonotic / transmission:** `not applicable` (genetic disease).

---

## 15. Model Organisms

- **Mouse — spontaneous mutants.** **ducky (du)** and **ducky-2J (du²ᴶ)**: natural Cacna2d2 LoF alleles; homozygotes show cerebellar ataxia, spike-wave/absence seizures, reduced body weight, and early death; reduced calcium-channel current in **cerebellar Purkinje cells** (Barclay 2001, PMID 11487633). ducky is widely used as an absence-epilepsy + ataxia model (Pippucci, PMID 24358150). MGI:1929813.
- **Mouse — targeted knockout.** **Cacna2d2⁻/⁻** (Ivanov et al. 2004, PMID 15331424): "Cerebellar ataxia, seizures, premature death, and cardiac abnormalities in mice with targeted disruption of the Cacna2d2 gene." Phenotype: growth retardation, reduced lifespan, ataxic gait, **cerebellar granule-cell apoptosis followed by Purkinje-cell depletion**, enhanced seizure susceptibility, and cardiac abnormalities (bradycardia tendency). The authors conclude α2δ-2 "is a component of P/Q-type calcium channels" in vivo and "is indispensable for … central nervous system function," and suggest relevance to human hereditary cerebellar ataxias and epilepsies.
- **Combined α2δ models.** Geisler et al. 2021 (PMID 33679366) studied ducky and α2δ double-knockouts: juvenile double-KOs show a ducky-like waddling gait; reduced cortical volume in ducky linked to fewer synaptic connections; α2δ subunits "differentially regulate premature survival."
- **Phenotype recapitulation.** **Strong** — mouse models reproduce the human cerebellar atrophy/ataxia + seizure core and were the basis for assigning causality (Pippucci explicitly maps the human phenotype onto ducky; PMID 24358150).
- **Model limitations.** Mouse cardiac abnormalities and hearing deficits are prominent but are not established features of the human disease; "variable developmental delay" (a human cognitive endophenotype) is not directly modeled; genotype–phenotype gradations (null vs hypomorphic) are better captured in humans.
- **Other models (cellular / in vitro).** Heterologous expression in **Xenopus laevis oocytes** was used to demonstrate the functional defect of α2δ-2-L1040P (reduced CaV2.2/CaV1.2 current, failed α1B surface trafficking) (Edvardson 2013, PMID 23339110). No zebrafish/Drosophila/C. elegans/iPSC/organoid models for this disease were retrieved.
- **Resources:** Mouse Genome Informatics (MGI:1929813); Alliance of Genome Resources for Cacna2d2 orthology.

---

## Key Uncertainties & Evidence Gaps
- **Portuguese ataxia case (c.2971G>A, p.Asp991Asn; Valence 2019):** its variant and phenotype were captured via Punetha's summary table (PMID 31402629); the Valence full text (PMID 29997391) was not directly fetched this session.
- **CELSR3 confound:** the two earliest families (Edvardson, Pippucci) co-carried homozygous CELSR3 variants; causal attribution to CACNA2D2 was solidified by later CELSR3-negative families (Butler, Punetha).
- **No epidemiology, QoL, survival, or trial data** exist for this ultra-rare disorder; those sections are necessarily qualitative.
- Some earlier subagent-retrieved detail (mouse survival ages, gabapentin efficacy, EEG "Lennox-Gastaut" descriptor for Edvardson's siblings) came from non-verbatim summary text and is **not** asserted here as fact.

## Sources
- OMIM 618501 / MedGen 1683734 / KEGG H02645 / DOID:0070741 — [KEGG H02645](https://www.kegg.jp/entry/H02645), [MGI/DOID](https://www.informatics.jax.org/disease/DOID:0070741), [LOVD disease #06592](https://databases.lovd.nl/shared/diseases/06592)
- Edvardson et al. 2013, *J Med Genet*, PMID 23339110 — [Europe PMC](https://europepmc.org/abstract/MED/23339110)
- Pippucci et al. 2013, *PLoS ONE*, PMID 24358150 / PMC3864908 — [PMC](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC3864908/)
- Butler et al. 2018, *Case Rep Genet*, PMID 30410802 / PMC6205307 — [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC6205307/)
- Punetha et al. 2019, *Ann Clin Transl Neurol*, PMID 31402629 / PMC6689679 — [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC6689679), [DOAJ](https://doaj.org/article/9d511280f1404c109361e822b7aacab6), [Mount Sinai](https://scholars.mssm.edu/en/publications/biallelic-cacna2d2-variants-in-epileptic-encephalopathy-and-cereb/)
- Valence et al. 2019, *Genet Med*, PMID 29997391 — Europe PMC record
- Ivanov et al. 2004, *Am J Pathol*, PMID 15331424 / PMC1618598 — Europe PMC
- Barclay et al. 2001, *J Neurosci*, PMID 11487633; Geisler et al. 2021, *Front Synaptic Neurosci*, PMID 33679366 — Europe PMC
- Gene/ontology: [NCBI Gene 9254](https://www.ncbi.nlm.nih.gov/gene/9254), [Atlas of Genetics](https://atlasgeneticsoncology.org/gene/43966/), [MGI:1929813](https://www.informatics.jax.org/accession/MGI:1929813), [Genomics England PanelApp](https://panelapp.genomicsengland.co.uk/panels/285/gene/CACNA2D2/); ontology CURIEs/labels verified via EBI OLS4.

*All ontology CURIEs (MONDO, HP, CL, UBERON, GO, CHEBI, NCIT, NCBITaxon) and the gene identifiers (HGNC:1400, NCBI Gene 9254, MGI:1929813) were looked up/verified during this session. Where a concept had no confidently verified term, none was assigned.*

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 20 |
| Resolved | 20 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 17 |
| Quoted claims found in source | 12 |
| Quoted claims **not** found in source | 5 |
| References weighed for topical relevance | 20 |
| On topic | 13 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

1 of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:31402629`: "has a high probability of being loss-of-function intolerant, that is, pLI … score of 1"
  - closest text in source: "CACNA2D2 has a high probability of being loss‐of function intolerant, that is, pLI (probability of being loss‐of‐function intolerant) score of 1, and analysis using the NMDEscPredictor tool indicates that it has a noninformative transcript for predicting escape of nonsense‐mediated decay (NMD).16 The principal molecular and clinical features of all individuals reported including the two families (three individuals) in our study and four families reported earlier are shown in Tables 1 and 2 and Table S2"
- `PMID:31402629`: "absent from gnomAD, ExAC, ARIC, and ESP"
  - closest text in source: "Both CACNA2D2 variants are absent from the public variant databases gnomAD, ExAC, ARIC, and ESP"
- `PMID:23339110` *(abstract only)*: "prolonged calcium entry during depolarisation and changes in surface density of calcium channels caused by deficient α2δ2 could underlie the epileptic phenotype"
  - closest text in source: "The prolonged calcium entry during depolarisation and changes in surface density of calcium channels caused by deficient α(2)δ2 could underlie the epileptic phenotype"
- `PMID:30410802`: "in people with cerebellar dysfunction and multiple seizure types beginning in the first year of life"
  - closest text in source: "The clinical description of this new case highlights the phenotypic similarities amongst individuals with CACNA2D2-related disease and suggests that CACNA2D2 should be considered as a differential diagnosis in individuals with cerebellar dysfunction and multiple seizure types that begin in the first year of life"
- `PMID:31402629`: "died less than 48 hours after [vagal nerve stimulator] insertion due to broncho-aspiration"
  - closest text in source: "He eventually underwent placement of a vagal nerve stimulator (VNS) passing away less than 48 hours after insertion due to broncho‐aspiration"

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 43 |
| Resolved | 39 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 3 |
| Terms whose name was checked | 29 |
| Terms named correctly | 29 |
| Terms named as a **different** term | 0 |

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `MGI:1929813` - called "Cacna2d2", "Resources:** Mouse Genome Informatics"

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `OMIM:618501` (1 mention)
- `DOID:0070741` (5 mentions)
- `MGI:1929813` (8 mentions), reported as "Cacna2d2", "Resources:** Mouse Genome Informatics"

39 of 43 terms resolved to a current term; the rest could not be looked up either way.