---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-31T05:30:50.009749'
end_time: '2026-12-31T05:34:38.735998'
duration_seconds: 228.73
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Uncombable Hair Syndrome 1
  mondo_id: MONDO:0020736
  category: Mendelian
  causal_genes: PADI3
  omim_id: OMIM:191480
  synonyms: UHS1; PADI3 uncombable hair syndrome; uncombable hair syndrome type 1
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
  - claude-opus-5-5
  web_search_requests: 13
  num_turns: 19
  total_cost_usd: 1.03459608
  session_id: a1b78ec2-31a4-42f1-884a-b71d88d6cadd
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 92
  retrieval_calls: 90
  assistant_text_blocks: 6
citation_count: 16
reference_validation:
  total_references: 14
  verified: 14
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 8
  quotes_valid: 6
  quotes_unsupported: 2
  unsupported_quote_references:
  - PMC:PMC7014782
  - PMID:36044230
  relevance_assessed: 14
  on_topic: 6
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 50
  verified: 45
  not_found: 0
  obsolete: 0
  unverifiable: 3
  confabulation_rate: 0.0
  labels_checked: 44
  labels_matching: 42
  labels_mismatched: 1
  mislabelled_terms:
  - term_id: MONDO:0008621
    reported_labels:
    - Group-level synonyms
    ontology_label: uncombable hair syndrome
  labels_variant: 1
  not_configured: 2
  not_configured_terms:
  - ORPHA:1410
  - MGI:1338891
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Uncombable Hair Syndrome 1
- **MONDO ID:** MONDO:0020736 (if available)
- **Causal gene(s):** PADI3
- **OMIM:** OMIM:191480
- **Synonyms:** UHS1; PADI3 uncombable hair syndrome; uncombable hair syndrome type 1
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Uncombable Hair Syndrome 1** covering all of the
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

I'm pulling the key primary papers now (the 2016 AJHG discovery study, the 2022 JAMA Dermatology cohort, and the mouse knockout) so I can get PMIDs and exact quotes.

I'll run the OLS4 searches in parallel, starting with the HP, GO and CL terms.

I've started a background lookup to check the ontology IDs (HPO, GO, CL, UBERON, CHEBI, NCIT, HGNC). While it runs, I'm checking treatment, differential diagnosis and the mechanism literature.

Round 1 is done. Eight terms returned zero exact matches, so I'm retrying those without `exact=true`. Alongside the retries I'm starting the UBERON, NCBITaxon, CHEBI, NCIT, MONDO and HGNC lookups.

All requested terms were looked up. Fifteen did not resolve to a matching label, and those are flagged in the table as unverified or best-match only.

**Unverified (no matching label found)**
- HP "Hair shaft with longitudinal grooves" (zero results with and without `exact=true`).
- HP "Triangular hair cross-section" (zero results with and without `exact=true`).
- HP "Frizzy hair" (zero results with and without `exact=true`).
- GO "peptidyl-arginine deimination" (not a label; the best match is GO:0004668, listed below).
- CL "cuticle of the inner root sheath cell" (zero results with and without `exact=true`).
- CL "Huxley's layer cell" (zero results with and without `exact=true`).
- CL "Henle's layer cell" (only unrelated hits, e.g. CL:1001285 "vasa recta descending limb cell").
- UBERON "hair" (not a label; best match is UBERON:0001037 "strand of hair", which has "hair" as an exact synonym).

**Term table (label as returned by OLS4)**

| CURIE | Label | Note |
|---|---|---|
| HP:0030056 | Uncombable hair | |
| HP:0002235 | Pili canaliculi | |
| HP:0001595 | Abnormal hair morphology | |
| HP:0002208 | Coarse hair | |
| HP:0011359 | Dry hair | |
| HP:0002286 | Fair hair | input "Blond hair" matched exact synonym |
| HP:0002286 | Fair hair | |
| HP:0001595 | Abnormal hair morphology | input "Abnormality of the hair" matched exact synonym |
| HP:0000007 | Autosomal recessive inheritance | |
| HP:0011463 | Childhood onset | |
| HP:0003593 | Infantile onset | |
| UNVERIFIED | Hair shaft with longitudinal grooves | no hits |
| UNVERIFIED | Triangular hair cross-section | no hits |
| UNVERIFIED | Frizzy hair | no hits |
| HP:0002224 | Woolly hair | |
| HP:0002299 | Brittle hair | |
| HP:0002217 | Slow-growing hair | |
| HP:0002209 | Sparse scalp hair | |
| GO:0004668 | protein-arginine deiminase activity | best match for "peptidyl-arginine deimination" |
| GO:0004668 | protein-arginine deiminase activity | |
| GO:0001942 | hair follicle development | |
| GO:0031424 | keratinization | |
| GO:0005829 | cytosol | |
| GO:0005509 | calcium ion binding | |
| GO:0003810 | protein-glutamine gamma-glutamyltransferase activity | |
| GO:0045109 | intermediate filament organization | |
| GO:0042633 | hair cycle | |
| CL:0002560 | inner root sheath cell | |
| CL:0000312 | keratinocyte | |
| CL:0002559 | hair follicle cell | |
| UNVERIFIED | cuticle of the inner root sheath cell | no hits |
| UNVERIFIED | Huxley's layer cell | no hits |
| UNVERIFIED | Henle's layer cell | no matching label |
| CL:0010000 | keratinized cell of hair follicle | loose best match for "medulla hair cell"; not a label match |
| UBERON:0001037 | strand of hair | best match for "hair" (exact synonym) |
| UBERON:0002074 | hair shaft | |
| UBERON:0002073 | hair follicle | |
| UBERON:0005941 | hair inner root sheath | input "inner root sheath of hair follicle" matched exact synonym |
| UBERON:0000403 | scalp | |
| UBERON:0002097 | skin of body | |
| UBERON:0005184 | hair medulla | |
| UBERON:0006378 | strand of vibrissa hair | best match for "vibrissa" (exact synonym "vibrissa hair") |
| NCBITaxon:9606 | Homo sapiens | |
| NCBITaxon:10090 | Mus musculus | |
| CHEBI:16349 | L-citrulline | |
| CHEBI:16467 | L-arginine | |
| CHEBI:15956 | biotin | |
| CHEBI:29108 | calcium(2+) | |
| NCIT:C309 | Biotin | |
| NCIT:C15240 | Genetic Counseling | |
| NCIT:C15709 | Genetic Testing | |

**MONDO terms**
- MONDO:0020736 | uncombable hair syndrome 1. Exact synonym: "uncombable hair syndrome 1". Related synonym: "UHS1".
- MONDO:0008621 | uncombable hair syndrome. Exact synonyms: "pili trianguli et canaliculi", "uncombable hair syndrome". Related synonyms: "cheveux incoiffables", "spun glass hair", "unmanageable hair syndrome".

**HGNC**
Fetched from `https://rest.genenames.org/fetch/symbol/<SYMBOL>`. The Accept header could not be set, but the server returned readable XML.
- PADI3: HGNC:18337. Location 1p36.13. Entrez ID 51702. Ensembl ID ENSG00000142619. Aliases: PDI3. Previous name: "peptidyl arginine deiminase, type III".
- TCHH: HGNC:11791 (IDs only, as requested).
- TGM3: HGNC:11779 (IDs only, as requested).

URLs read: the OLS4 search URLs with `ontology=` set to hp, go, cl, uberon, ncbitaxon, chebi, ncit and mondo, plus the three HGNC REST URLs. The fallback queries were run without `exact=true`.

**Scope:** This report covers MONDO:0020736 (uncombable hair syndrome 1), OMIM 191480. It is caused by biallelic variants in **PADI3** (HGNC:18337 (PADI3); OMIM gene entry 606755; chromosome 1p36.13), the gene for peptidylarginine deiminase type III. Two related subtypes have different genes and are not covered except for comparison: UHS2 (OMIM 617251, *TGM3*, HGNC:11779 (TGM3)) and UHS3 (OMIM 617252, *TCHH*, HGNC:11791 (TCHH)) ([MedGen](https://https.ncbi.nlm.nih.gov/medgen/1640179)). One secondary search summary called PADI3 the cause of "UHS3"; that is wrong, and this report follows the OMIM/MedGen numbering.

**Retrieval limits:** PubMed abstract pages and DOAJ could not be fetched; they returned a cookie wall and HTTP 403. Full text was read only for PMC articles. PMIDs taken from search-result URLs, not from a fetched abstract, are marked "(PMID from search index)". OMIM, Orphanet, ClinVar and gnomAD pages were not read directly.

---

## 1. Disease Information

**Overview.** UHS1 is a rare autosomal recessive hair shaft disorder. It starts in infancy or early childhood. Scalp hair is dry, frizzy, light-coloured and shiny, stands away from the scalp and cannot be combed flat. It often gets better with age.
- The 2022 cohort paper describes UHS as "a rare, autosomal recessive disorder" that "usually manifests in infancy or early childhood, frequently improves with age", and by adulthood it can become "barely recognizable" (Basmanav et al. 2022, JAMA Dermatol, PMID 36044230; [PMC9434486](https://pmc.ncbi.nlm.nih.gov/articles/PMC9434486/)).
- The 2016 paper says: "This hair shaft disorder occurs in children and improves with age" (Basmanav et al. 2016, Am J Hum Genet, PMID 27866708; [PMC5142115](https://pmc.ncbi.nlm.nih.gov/articles/PMC5142115/)).

**Identifiers**

| Resource | ID |
|---|---|
| MONDO | MONDO:0020736 (uncombable hair syndrome 1); parent group MONDO:0008621 (uncombable hair syndrome) |
| OMIM | 191480 (UHS1); gene 606755 (PADI3) |
| Orphanet | ORPHA:1410, uncombable hair syndrome, all genes ([GARD/NIH record](https://rarediseases.info.nih.gov/assets/singles/5404.json)) |
| GARD | 5404 |
| MedGen | 1640179 ([link](https://https.ncbi.nlm.nih.gov/medgen/1640179)) |
| ICD-10/ICD-11, MeSH | Not retrieved; no code specific to UHS was found |

**Synonyms**
- MONDO:0020736: "uncombable hair syndrome 1", "UHS1".
- Group-level synonyms (MONDO:0008621): pili trianguli et canaliculi, cheveux incoiffables, spun glass hair, unmanageable hair syndrome (from the OLS4 lookup).

**Data source type.** All knowledge comes from aggregated case reports and case series. The largest is a worldwide cohort of 107 index patients (PMID 36044230). No EHR-based data exist.

## 2. Etiology

**Cause.** Biallelic (homozygous or compound heterozygous) germline loss-of-function variants in *PADI3*.
- "All of these individuals carry homozygous or compound heterozygous mutations in one of these three genes, indicating an autosomal-recessive inheritance pattern in the majority of UHS case subjects" (PMID 27866708).
- In the 2022 cohort, 80 of 107 index patients (74.8%) had biallelic pathogenic variants in *PADI3*, *TGM3* or *TCHH*. Of these, 76 (71.0%) had *PADI3* variants, which makes *PADI3* by far the main gene (PMID 36044230).

**Genetic risk factors**
- Carrying one of the common founder alleles, p.Ala294Val or p.Leu112His, raises the chance of biallelic inheritance in European-ancestry families (PMID 36044230).
- No modifier genes have been reported.
- About 25% of clinically suspected UHS cases remain genetically unexplained (PMID 36044230).

**Environmental risk factors.** None are known for UHS1.

**Related phenotype.** Heterozygous *PADI3* variants are linked to central centrifugal cicatricial alopecia (CCCA) in women of African ancestry. That is a separate condition (Malki et al. 2019, NEJM, PMID 30763140, PMID from search index).
- The CCCA variants reduced PADI3 expression, changed its location in the cell and lowered enzyme activity ([search summary of PMID 30763140](https://www.pubmed.gov/30763140/)).
- This allelic link shows that *PADI3* dosage matters for hair. It is not a risk factor for UHS1.

**Protective factors and gene–environment interactions.** None have been reported.

## 3. Phenotypes

Phenotype descriptions come from PMID 27866708, PMID 36044230 and Méchin et al. 2020 (Int J Mol Sci, PMID 31952341; [PMC7014782](https://pmc.ncbi.nlm.nih.gov/articles/PMC7014782/)).

| Phenotype | HPO | Type | Onset | Frequency | Course |
|---|---|---|---|---|---|
| Uncombable hair: stands away from the scalp, cannot be combed flat | HP:0030056 (Uncombable hair) | Clinical sign | Infancy or early childhood | Defining feature, ~100% | Improves with age |
| Longitudinal grooves on the hair shaft, seen on SEM | HP:0002235 (Pili canaliculi) | Microscopy finding | Childhood | Defining; ≥50% of hairs grooved (PMID 27866708) | Persists microscopically |
| Triangular, heart- or kidney-shaped cross-section (pili trianguli) | No HPO term verified; use HP:0001595 (Abnormal hair morphology) | Microscopy finding | Childhood | Defining | — |
| Light-coloured hair: silvery, blond or straw-coloured | HP:0002286 (Fair hair) | Physical feature | Infancy | Frequent ("often light-colored, shiny hair", PMID 36044230) | — |
| Dry hair | HP:0011359 (Dry hair) | Physical feature | Childhood | Frequent | — |
| Frizzy, wiry, coarse hair | HP:0002208 (Coarse hair); HP:0002224 (Woolly hair) as the nearest term for frizzy texture | Physical feature | Childhood | Frequent; e.g. "straw-colored, frizzy, and wiry hair" in siblings (PMID 38456245, from search index) | Improves |
| Slow-growing hair (reported in some UHS cases) | HP:0002217 (Slow-growing hair) | Clinical sign | Childhood | Occasional; frequency not quantified | — |

**Severity.** Variable but cosmetic. No effects outside the hair are part of the PADI3 phenotype.

**Quality of life.** The burden is cosmetic and psychosocial. No validated QoL studies (EQ-5D, SF-36) were found.

**Mode of onset and inheritance.** HP:0003593 (Infantile onset) or HP:0011463 (Childhood onset); HP:0000007 (Autosomal recessive inheritance).

## 4. Genetic/Molecular Information

**Gene.** *PADI3*, HGNC:18337 (PADI3)
- Location 1p36.13, inside the PADI gene cluster.
- Entrez Gene 51702; Ensembl ENSG00000142619; alias PDI3.
- Encodes PAD3, a calcium-dependent enzyme that converts peptidyl-arginine to citrulline (deimination). GO:0004668 (protein-arginine deiminase activity); GO:0005509 (calcium ion binding).

**Pathogenic variants (PMID 27866708; PMID 36044230)**

| Variant (cDNA / protein) | Type | Notes |
|---|---|---|
| c.881C>T / p.Ala294Val | Missense | Most common: 73 of 152 alleles (48.0%); 18 homozygotes; founder haplotype |
| c.335T>A / p.Leu112His | Missense | 57 of 152 alleles (37.5%); 8 homozygotes; founder haplotype |
| c.1813C>A / p.Pro605Thr | Missense | 9 alleles (5.9%), all heterozygous; founder haplotype |
| c.505C>T / p.Gln169* | Nonsense | 4 alleles; 1 homozygote; founder haplotype |
| c.652G>A / p.Gly218Ser | Missense | 2 individuals |
| p.Lys578* | Nonsense | Compound heterozygous with p.Ala294Val (Switzerland) |
| c.60_66delinsTGCTTGG / p.Gly22Trp; c.556C>T / p.Arg186Trp; c.1114A>G / p.Arg372Gly; c.1115G>T / p.Arg372Met; c.1183del / p.Glu395Asnfs*7; c.1868C>T / p.Pro623Leu | Missense or frameshift | Each seen once |
| c.1374dup / p.Val459ArgfsTer15 | Frameshift | New variant in Spanish siblings (PMID 38456245, from search index) |

- In total the 2022 cohort found 12 pathogenic *PADI3* variants: 9 missense, 2 nonsense and 1 frameshift.
- p.Ala294Val and/or p.Leu112His were present in 75 of 76 *PADI3*-positive individuals, and 29 (38.2%) carried both.
- **ClinVar/ACMG classifications:** Not retrieved. The cohort authors called these variants "pathogenic".
- **Population frequency:** The authors note that some *PADI3* variants are "not very low" in population frequency; per-variant values are in eTable 1, which was not retrieved. The haplotype carrying p.Gly22Trp was seen in a single gnomAD individual (MAF 6.5 × 10⁻⁶) (PMID 36044230).
- **Origin:** All variants are germline. No somatic involvement has been reported.
- **Functional effect:** Loss of function.
  - In transfected cells, "the three mutant proteins are observed in the form of large aggregates", compared with "the homogeneous cytosolic localization of WT PADI3" (PMID 27866708, Fig. 4 legend).
  - Mutant extracts showed little or no deiminating activity in vitro. The substituted residues are not in the catalytic site or the calcium-binding site (PMID 27866708; full-text summary).
- **Modifier genes, epigenetic changes, chromosomal abnormalities:** None reported.

## 5. Environmental Information

No environmental, lifestyle or infectious factors are known. UHS1 is a purely genetic disorder.

## 6. Mechanism / Pathophysiology

**Causal chain**
1. Biallelic *PADI3* loss-of-function variants (germline) **lead to** a misfolded or unstable PAD3 protein. Missense mutants form cytoplasmic aggregates in vitro; nonsense and frameshift variants are predicted to produce no protein (PMID 27866708; the null effect is inferred).
2. Loss of PAD3 **results in** absent or strongly reduced Ca²⁺-dependent deimination, which converts L-arginine residues to L-citrulline (CHEBI:16467 (L-arginine) → CHEBI:16349 (L-citrulline); CHEBI:29108 (calcium(2+)) is required). This happens in the inner root sheath (IRS) and the medulla of the hair follicle. PAD3 is the only PAD isotype in the medulla and Henle's layer, where it sits alongside trichohyalin (PMID 31952341).
3. Missing deimination **leads to** undeiminated trichohyalin (TCHH). Deimination is thought to neutralise TCHH's charge and open it up so it can bind other proteins (MedlinePlus [PADI3](https://medlineplus.gov/genetics/gene/padi3); this step is inferred from biochemistry).
4. Undeiminated TCHH **results in** faulty transglutaminase-3 (TGM3) cross-linking of TCHH to itself, to keratin intermediate filaments and to cornified envelope proteins. This weakens the IRS and medulla scaffold.
   - Trichohyalin is known to cross-bridge IRS keratin intermediate filaments (PMID 12853460, from search index).
   - The genetic convergence of *PADI3*, *TGM3* and *TCHH* on the same phenotype supports a single linear pathway (PMID 27866708). The exact order of steps in vivo has not been shown directly.
5. A weakened IRS **leads to** abnormal moulding of the keratinising hair shaft. The IRS normally shapes the shaft into a cylinder, so the shaft becomes triangular, heart-shaped or flat in cross-section with a longitudinal groove. "Without deimination of trichohyalin, the cross-section of the hair shaft becomes triangular, heart-like, or flat" (PMC7014782 figure text).
6. The angular, grooved, stiff shafts **result in** hair that is rigid, catches light (glossy, looks pale) and cannot be combed flat. This is the clinical UHS phenotype.
7. **Branch:** with age, the hair becomes more normal. The mechanism is unknown; it may involve changing follicle biology or compensation by other PADs, but this has not been shown.

**Ontology terms**
- GO processes and functions: GO:0004668 (protein-arginine deiminase activity); GO:0003810 (protein-glutamine gamma-glutamyltransferase activity), which is the downstream TGM3 step; GO:0031424 (keratinization); GO:0045109 (intermediate filament organization); GO:0001942 (hair follicle development); GO:0042633 (hair cycle).
- GO cellular component: GO:0005829 (cytosol), where wild-type PAD3 is found.
- Cell types: CL:0002560 (inner root sheath cell); CL:0002559 (hair follicle cell); CL:0000312 (keratinocyte); CL:0010000 (keratinized cell of hair follicle).

**Molecular profiling, omics, single-cell, CRISPR screens.** None are specific to UHS1.

**Structural data.** Crystal structures of PAD3 exist: PDB 6CE1 (apo form, 2.8 Å) and 7D5R/7D8N (Ca²⁺-bound forms). PAD3 is a dimer, with a conserved C-terminal catalytic domain ([RCSB 6CE1](https://rcsb.org/experimental/6CE1); [NCBI 7D5R](https://www.ncbi.nlm.nih.gov/Structure/pdb/7D5R)).

**Metabolic, immune and tissue-damage mechanisms.** None. There is no inflammation and no scarring, unlike PADI3-associated CCCA.

## 7. Anatomical Structures Affected

- **Organ and system:** Skin appendages (integument) only; scalp hair specifically.
  - UBERON:0000403 (scalp); UBERON:0001037 (strand of hair); UBERON:0002074 (hair shaft); UBERON:0002073 (hair follicle); UBERON:0002097 (skin of body).
- **Tissue:** UBERON:0005941 (hair inner root sheath), covering the Henle, Huxley and cuticle layers; UBERON:0005184 (hair medulla). No verified CL terms exist for the individual IRS layers.
- **Subcellular:** Cytosol, where wild-type PAD3 is diffuse and mutant PAD3 forms aggregates; PAD3 is also found in keratohyalin-type granules.
- **Secondary organs:** None.
- **Distribution:** Bilateral, diffuse scalp involvement.

## 8. Temporal Development

- **Onset:** Usually noticed in infancy or early childhood, often between about 3 months and 12 years (PMID 36044230). Onset is insidious and depends on hair growth.
- **Course:**
  - Stable or improving; no disease stages.
  - Hair often improves in later childhood or adolescence. In the UK siblings it had improved by age 15 (PMID 27866708).
  - By adulthood it may be "barely recognizable" (PMID 36044230).
- **Remission:** Spontaneous and partial, linked to age.
- **Critical periods:** None defined.

## 9. Inheritance and Population

- **Inheritance:** Autosomal recessive.
  - Apparent dominant transmission in three parent–child families was pseudodominance: the affected parents who were tested were themselves biallelic (PMID 36044230).
  - Heterozygous carriers are unaffected; for example, a heterozygous p.Leu112His father had normal hair (PMID 36044230).
- **Penetrance and expressivity:** Penetrance appears high in biallelic individuals. Expressivity varies with age.
- **Founder effects:** All four of the most common variants (p.Ala294Val, p.Leu112His, p.Pro605Thr, p.Gln169*) sit on shared ancestral haplotypes, which "points to a founder effect" (PMID 36044230).
  - p.Ala294Val: a 99,064 bp block shared by 31 of 34 haplotypes analysed.
  - p.Leu112His: minimal shared block of 47,744 bp.
- **Prevalence:** Unknown. "Only about 100 known cases have been reported so far" (PMID 36044230). MedlinePlus also gives prevalence as unknown ([MedlinePlus](https://medlineplus.gov/genetics/condition/uncombable-hair-syndrome)).
- **Geography:** *PADI3* variants were found in people from 20 countries, mainly of European origin: Germany, UK, Denmark, Spain, Switzerland and others (PMID 36044230).
- **Sex ratio:** There is a female excess among ascertained patients: 69 female versus 20 male newly recruited index patients (PMID 36044230). This is probably ascertainment bias, since the inheritance is autosomal recessive.
- **Consanguinity:** It can contribute, but most cases are compound heterozygous for the common founder alleles.
- **Carrier frequency:** Not retrieved; the gnomAD per-variant data are in eTable 1, which was not fetched.

## 10. Diagnostics

- **Clinical examination:** Typical hair that stands away from the scalp and cannot be combed flat.
- **Microscopy:**
  - Light microscopy and trichoscopy can suggest the diagnosis.
  - **Scanning electron microscopy (SEM)** is the reference method: it shows longitudinal grooves and triangular, heart- or kidney-shaped cross-sections in ≥50% of hairs (PMID 27866708; PMID 31952341).
- **Genetic testing:**
  - Sequence *PADI3*, *TGM3* and *TCHH* as single genes or as a hair or ectodermal panel, or use exome sequencing.
  - Testing *PADI3* first for p.Ala294Val and p.Leu112His solves most cases (PMID 36044230).
  - CMA, karyotype, FISH, mtDNA and repeat-expansion testing have no role. NCIT:C15709 (Genetic Testing).
- **Laboratory and biomarkers:** None specific. Biotin levels are normal in reported UHS cases ([Yelich et al. 2024, PMC11324195](https://pmc.ncbi.nlm.nih.gov/articles/PMC11324195/)).
- **Differential diagnosis** ([StatPearls loose anagen](https://www.statpearls.com/point-of-care/24417) and related sources):
  - UHS2 and UHS3 (*TGM3*, *TCHH*): need genotyping to separate.
  - Loose anagen syndrome: positive pull test and abnormal trichogram.
  - Woolly hair and autosomal recessive woolly hair/hypotrichosis (*LIPH*, *LPAR6*): tightly curled hair, often with hypotrichosis.
  - Pili torti, pili annulati, trichorrhexis nodosa and trichorrhexis invaginata.
  - Syndromic forms: UHS-like hair has been reported with ectodermal dysplasias (PMID 4031156, from search index).
- **Screening:** No newborn or population screening. Carrier and cascade testing is possible once familial variants are known.

## 11. Outcome/Prognosis

- **Survival and mortality:** Life expectancy is normal; there is no disease-related mortality.
- **Morbidity:** Cosmetic only, possibly with psychosocial effects; no formal QoL data.
- **Recovery:** Partial to near-complete improvement with age is common (PMID 36044230; PMID 27866708).
- **Complications:** None systemic.
- **Prognostic factors and biomarkers:** None established. No genotype–phenotype correlation has been reported.

## 12. Treatment

- **No proven therapy.**
- **Biotin** (CHEBI:15956 (biotin); NCIT:C309 (Biotin)):
  - Case reports describe better combability and hair thickness after 3–4 months at 300 µg three times daily to 5,000 µg daily, even when biotin levels were normal (review: Yelich et al. 2024, J Clin Aesthet Dermatol, PMID 39148962; earliest report Shelley & Shelley 1985, PMID 4031156, from search index).
  - The same review concludes: "The utility of biotin as a hair supplement is not supported by high-quality studies" (PMID 39148962).
  - Biotin can interfere with laboratory immunoassays.
  - Whether hair improves because of biotin or because of age has not been separated.
- **Supportive care:** Gentle hair care, conditioners, avoiding harsh grooming, and reassurance about the natural course.
- **Gene, RNA, cell or targeted therapy:** None.
- **Clinical trials:** No registered trials found.
- **Pharmacogenomics:** Not applicable.
- **Other NCIT term:** NCIT:C15240 (Genetic Counseling).

## 13. Prevention

- **Primary prevention:** Not applicable beyond genetic counseling (NCIT:C15240 (Genetic Counseling)). Siblings of an affected child have a 25% recurrence risk.
- **Reproductive options:** Carrier testing of partners and prenatal or preimplantation testing are technically possible but rarely indicated, given the benign phenotype.
- **Secondary and tertiary prevention:** Not applicable.
- **Vaccines, prophylaxis, public health measures:** Not applicable.

## 14. Other Species / Natural Disease

- No naturally occurring *PADI3*-related hair disease in animals was found; OMIA was not searched successfully.
- **Ortholog:** mouse *Padi3* (MGI:1338891; [Alliance](https://alliancegenome.org/gene/MGI:1338891)) in NCBITaxon:10090 (Mus musculus).
- **Conservation:** The PAD3 C-terminal catalytic domain is highly conserved (PDB 6CE1 annotation).
- **Zoonotic potential:** Not applicable.

## 15. Model Organisms

- **Padi3 knockout mouse (Padi3^tm1a/tm1a, NCBITaxon:10090 (Mus musculus)):**
  - Construct: a LacZ/neo cassette between exons 4 and 5 produces a truncated protein (amino acids 1–136) fused to β-galactosidase.
  - The mice are viable and born at Mendelian ratios.
  - Phenotype: "Scanning electron microscopy observations revealed morphological alterations in hair coat of Padi3 knockout mice"; by SEM, hairs were rough with irregular surfaces and some were twisted, with milder whisker changes (PMID 27866708).
  - MGI records: "Mice homozygous for a knock-out allele exhibit alterations in coat/hair and vibrissa morphology" ([MGI](https://www.informatics.jax.org/marker/MGI:1338891)). Affected structures: UBERON:0006378 (strand of vibrissa hair); UBERON:0002074 (hair shaft).
  - **How well it matches the human disease:** Partly. The mouse shows abnormal shaft surface morphology, but the clear triangular, grooved "uncombable" phenotype has not been described.
  - **Limitations:** Mouse and human hair architecture differ, and no age-related improvement has been studied.
- **Related model:** Trpv3 gain-of-function mice show reduced *Padi3*/*Tgm3* expression and loss of trichohyalin. This supports the pathway's role in hair follicle differentiation but is not a UHS model (Song et al. 2021, J Invest Dermatol, PMID 33675791).
- **In vitro models:** Transfected cells expressing mutant PAD3 (showing aggregation) and 3D models were used in PMID 27866708.
- **Resources:** MGI, IMPC. No zebrafish, fly or iPSC models were found.

---

### Key references
- Basmanav FB et al. 2016. Am J Hum Genet 99:1292–1304. PMID 27866708. https://pmc.ncbi.nlm.nih.gov/articles/PMC5142115/
- Basmanav FB et al. 2022. JAMA Dermatol 158:1245–1253. PMID 36044230. https://pmc.ncbi.nlm.nih.gov/articles/PMC9434486/
- Méchin MC et al. 2020. Int J Mol Sci 21:566. PMID 31952341. https://pmc.ncbi.nlm.nih.gov/articles/PMC7014782/
- Malki L et al. 2019. N Engl J Med (PADI3 in CCCA). PMID 30763140 (from search index).
- Two siblings with UHS, new *PADI3* variant. 2024. Pediatr Dermatol. PMID 38456245 (from search index).
- Shelley WB, Shelley ED. 1985. J Am Acad Dermatol (biotin). PMID 4031156 (from search index).
- Trichohyalin cross-bridging roles in the IRS. PMID 12853460 (from search index).
- Yelich A et al. 2024. J Clin Aesthet Dermatol. PMID 39148962. https://pmc.ncbi.nlm.nih.gov/articles/PMC11324195/
- Song Z et al. 2021. J Invest Dermatol. PMID 33675791. https://pmc.ncbi.nlm.nih.gov/articles/PMC8694045/
- MedlinePlus Genetics: PADI3 gene and uncombable hair syndrome condition pages; MGI:1338891; MedGen 1640179.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 14 |
| Resolved | 14 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 8 |
| Quoted claims found in source | 6 |
| Quoted claims **not** found in source | 2 |
| References weighed for topical relevance | 14 |
| On topic | 6 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

1 of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMC:PMC7014782` *(abstract only)*: "Without deimination of trichohyalin, the cross-section of the hair shaft becomes triangular, heart-like, or flat"
  - closest text in source: "Indeed, alteration of PAD activity in the hair shaft is responsible for two hair disorders, the uncombable hair syndrome and a particular form of inflammatory scarring alopecia, mainly affecting women of African ancestry."
- `PMID:36044230`: "points to a founder effect"
  - closest text in source: "Haplotype analyses suggested a founder effect for the 4 most commonly observed pathogenic variants in the PADI3 gene"

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 50 |
| Resolved | 45 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 3 |
| Not in the configured ontologies | 2 |
| Terms whose name was checked | 44 |
| Terms named correctly | 42 |
| Terms named as a **different** term | 1 |
| Terms whose name is worth a second look | 1 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MONDO:0008621` (3 mentions) - the report calls it "Group-level synonyms"; MONDO calls it **uncombable hair syndrome**

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `MONDO:0020736` (4 mentions) - the report calls it "uncombable hair syndrome 1", "uncombable hair syndrome 1", "UHS1"; MONDO calls it **uncombable hair syndrome 1**

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `MONDO:0020736` - called "uncombable hair syndrome 1", "uncombable hair syndrome 1", "UHS1"
- `HGNC:11791` - called "IDs only, as requested", "TCHH"
- `HGNC:11779` - called "IDs only, as requested", "TGM3"

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `ORPHA:1410` (1 mention)
- `MGI:1338891` (6 mentions)