---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-05T08:34:04.617827'
end_time: '2026-12-05T08:37:23.226479'
duration_seconds: 198.61
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Anterior Segment Dysgenesis 5
  mondo_id: MONDO:0011414
  category: Mendelian
  causal_genes: PAX6
  omim_id: OMIM:604229
  synonyms: anterior segment dysgenesis 5, multiple subtypes; Peters anomaly (disease);
    Peters congenital glaucoma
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
  web_search_requests: 19
  num_turns: 24
  total_cost_usd: 1.0504529849999997
  session_id: 9622b617-3fa4-4724-923a-41a901243840
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 25
  retrieval_calls: 23
  assistant_text_blocks: 2
citation_count: 42
reference_validation:
  total_references: 24
  verified: 23
  not_found: 1
  unverifiable: 0
  confabulation_rate: 0.042
  quotes_checked: 7
  quotes_valid: 5
  quotes_unsupported: 2
  unsupported_quote_references:
  - PMC:PMC55513
  - PMC:PMC8219306
  relevance_assessed: 23
  on_topic: 14
  off_topic: 1
  off_topic_references:
  - PMC:PMC1920761
  unresolved_references:
  - PMID:14711722
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 7
  verified: 2
  not_found: 0
  obsolete: 0
  unverifiable: 5
  confabulation_rate: 0.0
  labels_checked: 1
  labels_matching: 0
  labels_mismatched: 1
  mislabelled_terms:
  - term_id: MONDO:0011414
    reported_labels:
    - MONDO
    ontology_label: Peters anomaly
  unresolvable_prefixes:
  - OMIM
  - ORPHA
  - MGI
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Anterior Segment Dysgenesis 5
- **MONDO ID:** MONDO:0011414 (if available)
- **Causal gene(s):** PAX6
- **OMIM:** OMIM:604229
- **Synonyms:** anterior segment dysgenesis 5, multiple subtypes; Peters anomaly (disease); Peters congenital glaucoma
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Anterior Segment Dysgenesis 5** covering all of the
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

I'm collecting sources with web search. Direct page fetches through the proxy are being refused.

**Scope note:** This report covers MONDO:0011414 / OMIM #604229, anterior segment dysgenesis 5 (ASGD5), caused by heterozygous variants in **PAX6** (OMIM 607108) on chromosome 11p13. It is not about the other numbered ASGD entries, which are caused by different genes. Direct access to PubMed, OMIM and MedGen was refused by the network proxy during this run. All content below comes from web-search retrieval of abstracts, PubMed/PMC listings and secondary sources. Three consequences follow:
- **Ontology terms (HPO, GO, CL, UBERON, NCIT) are given as labels only.** I could not retrieve and check their numeric IDs, so they need to be mapped against the ontologies before going into the knowledge base.
- **Quotes are short abstract phrases as returned by search,** not full abstract sentences.
- **Several template sections have little or no disease-specific literature.** They say so where that is the case.

---

## 1. Disease Information

**Overview.** OMIM #604229 says ASGD5 is caused by a heterozygous PAX6 mutation, with autosomal dominant inheritance. The phenotype is listed as "Anterior segment dysgenesis 5, multiple subtypes." OMIM notes that anterior segment dysgenesis is sometimes divided into subtypes: aniridia, Axenfeld and Rieger anomalies, iridogoniodysgenesis, Peters anomaly, and posterior embryotoxon ([OMIM 604229 mirror](https://git.lsit.ucsb.edu/publicdata/nih-gov/raw/branch/main/www.ncbi.nlm.nih.gov/omim/604229); [MGI disease page OMIM:604229](https://www.informatics.jax.org/disease/OMIM:604229)).

Peters anomaly is the defining subtype. It is a congenital central corneal opacity caused by failed separation of the cornea from the iris and/or lens during development. MedlinePlus states the condition is usually bilateral ([MedlinePlus](https://medlineplus.gov/genetics/condition/peters-anomaly)).

**Identifiers**

| System | ID | Source / note |
|---|---|---|
| OMIM | #604229 (phenotype); 607108 (PAX6 gene) | [OMIM mirror](https://git.lsit.ucsb.edu/publicdata/nih-gov/raw/branch/main/www.ncbi.nlm.nih.gov/omim/604229) |
| MONDO | MONDO:0011414 | given in the request; not independently retrieved |
| MedGen | 91031 (CUI C0344559) | Title "Irido-corneo-trabecular dysgenesis (ASGD5)", with Peters anomaly as a synonym ([MedGen](https://ncbi.nlm.nih.gov/medgen/91031)) |
| Orphanet | ORPHA:708 (Peters anomaly); ORPHA:709 is Peters-plus syndrome, a separate entity | [PhenoDis](https://iegext02.helmholtz-munich.de/phenodis/disease/show/6181); [NIH GARD JSON](https://rarediseases.info.nih.gov/assets/singles/7377.json) |
| ICD-10 | Q13.4 (other congenital corneal malformations) | From aggregators PhenoDis and Disease Ontology ([MGI DOID:0060673](https://informatics.jax.org/disease/DOID:0060673)); the GARD record leaves ICD-10 blank, so verify |
| MeSH | Supplementary concept C537884 (Peters anomaly) | [MeSH](https://meshb.nlm.nih.gov/record/ui?ui=C537884) |
| ICD-11 | Not retrieved | — |

**Synonyms:** anterior segment dysgenesis 5, multiple subtypes; ASGD5; Peters anomaly; Peters' anomaly; Peters congenital glaucoma; irido-corneo-trabecular dysgenesis (the MedGen title).

**Data provenance:** All of this information comes from aggregated, disease-level resources (OMIM, Orphanet, MedGen) and published case series and cohorts. None of it comes from individual-patient EHR data.

**Inheritance discrepancy to note:** MedGen lists autosomal recessive inheritance, while OMIM gives autosomal dominant. The MedGen concept merges PAX6-related ASGD5 with Peters anomaly in general, which includes recessive forms such as CYP1B1. For the PAX6-defined entity, autosomal dominant inheritance is correct (Hanson 1994, PMID 8162071).

---

## 2. Etiology

**Causal factors.** The cause is germline heterozygous loss of function of PAX6. This can be an intragenic variant or a deletion of one PAX6 copy. The founding paper, Hanson et al. 1994 (*Nat Genet* 6:168–173, **PMID 8162071**), described "three lines of evidence":
- a child with Peters anomaly with "a deletion of one copy of PAX6";
- a family with "dominantly inherited anterior segment malformations, including Peters' anomaly", whose affected members "are heterozygous for an R26G mutation in the PAX6 paired box";
- Sey/+ mice, where "a proportion of Sey/+ Smalleye mice, heterozygous for a nonsense mutation in murine Pax-6, have an ocular phenotype resembling Peters' anomaly".

The authors concluded that "a variety of anterior segment anomalies may be associated with PAX6 mutations" ([PubMed](https://pubmed.ncbi.nlm.nih.gov/8162071/); [Nature](https://www.nature.com/articles/ng0294-168)).

**PAX6 is a minor cause of Peters anomaly overall.**
- Churchill et al. screened 15 patients and concluded "for the majority of cases PAX 6 is not the 'Peters' anomaly gene'" (**PMID 9683959**, [PubMed](https://pubmed.ncbi.nlm.nih.gov/9683959/)).
- A whole-exome study of 27 patients with Peters anomaly found 6 causative variants (22%). Only one was in PAX6: a de novo missense c.155G>A, p.(Cys52Tyr). The authors note that "the majority of cases of Peters anomaly lack a genetic diagnosis" ([Weh et al., PMC4395516](https://pmc.ncbi.nlm.nih.gov/articles/PMC4395516)).
- Other genes for Peters anomaly include PITX2, PITX3, FOXC1, FOXE3, CYP1B1, B3GLCT (Peters-plus syndrome) and COL4A1 ([PMC4395516](https://pmc.ncbi.nlm.nih.gov/articles/PMC4395516); [MedlinePlus](https://medlineplus.gov/genetics/condition/peters-anomaly)).

**Genetic risk factors**
- Heterozygous PAX6 variants are the risk factor. Missense variants are over-represented in the non-aniridia (ASGD5-type) phenotypes. Tzoulaki et al. 2005 (PAX6 Allelic Variant Database, **PMID 15918896**) report that "most non-aniridia phenotypes are associated with missense mutations", whereas aniridia mostly results from premature termination codons ([PubMed](https://pubmed.ncbi.nlm.nih.gov/15918896/); [BMC Genet PDF](https://link.springer.com/content/pdf/10.1186/1471-2156-6-27.pdf)).
- No modifier genes have been established in humans. In mice, genetic background changes the severity of the Sey phenotype (Section 15).

**Environmental risk factors:** None established for PAX6-related ASGD5. Searches found no evidence of environmental causes for this genetically defined entity.

**Protective factors (genetic or environmental):** None reported.

**Gene–environment interactions:** None reported. CTD and GxE resources could not be queried in this run.

---

## 3. Phenotypes

Most frequency data come from Peters anomaly cohorts of **all genetic causes**. PAX6-specific frequencies are not available.

| Phenotype | HPO label (map ID) | Onset | Frequency / severity | Source |
|---|---|---|---|---|
| Central corneal opacity / leukoma (Peters anomaly) | Peters anomaly; Corneal opacity | Congenital | Defining feature. Type I: iridocorneal adhesions, mild–moderate opacity. Type II: keratolenticular adhesion/cataract, severe opacity | [MedlinePlus](https://medlineplus.gov/genetics/condition/peters-anomaly); [Frontiers 2025](https://www.frontiersin.org/journals/medicine/articles/10.3389/fmed.2025.1520706/full) |
| Bilateral involvement | — | Congenital | "In most cases" bilateral | [MedlinePlus](https://medlineplus.gov/genetics/condition/peters-anomaly) |
| Glaucoma (congenital or secondary) | Glaucoma; Congenital glaucoma | Infancy, rising with age | Reported "up to 90%". By stage: 0% (stage 1), 52% (stage 2), 75% (stage 3). In one cohort, 26.7% at 0–6 months vs 53.6% after 6 months | [AAO](https://www.aao.org/pediatric-center-detail/secondary-glaucoma-glaucoma-associated-with-non-ac); [Frontiers 2025](https://www.frontiersin.org/journals/medicine/articles/10.3389/fmed.2025.1520706/full) |
| Cataract / keratolenticular adhesion | Cataract; Anterior polar cataract | Congenital | Type II | [Hanson 1994](https://pubmed.ncbi.nlm.nih.gov/8162071/); [Azuma 1999](https://pubmed.ncbi.nlm.nih.gov/10441571/) |
| Axenfeld anomaly / iridogoniodysgenesis | Axenfeld anomaly | Congenital | Variable within PAX6 families | Azuma 1999, PMID 10441571 |
| Foveal hypoplasia | Foveal hypoplasia | Congenital | Seen with PAX6 missense variants (e.g., V54D) | [PMID 10441571](https://pubmed.ncbi.nlm.nih.gov/10441571/) |
| Iris hypoplasia / partial aniridia | Iris hypoplasia; Aniridia | Congenital | Part of the PAX6 spectrum | [Williamson 2019, PMID 31700164](https://eprints.soton.ac.uk/436322/1/s41436_019_0685_9.pdf) |
| Corneal vascularization/opacification (keratitis-like) | Corneal neovascularization | Childhood, progressive | Allelic autosomal dominant keratitis | [Mirzayans 1995](https://pmc.ncbi.nlm.nih.gov/articles/PMC1801269) |
| Microphthalmia (rare, severe missense) | Microphthalmia | Congenital | 4% (15/372 families) of a microphthalmia/anophthalmia/coloboma (MAC) cohort carried PAX6 missense variants | [PMID 31700164](https://eprints.soton.ac.uk/436322/1/s41436_019_0685_9.pdf) |
| Reduced visual acuity / amblyopia / nystagmus | Visual impairment; Amblyopia | Infancy | 10–54% reach acuity better than 20/200 across studies; "severe visual impairment develops in the majority" | [Fouzdar-Jain 2021 (PMC8219306)](https://pmc.ncbi.nlm.nih.gov/articles/PMC8219306) |

**Systemic features:** Bilateral Peters anomaly is more strongly associated with systemic malformations than unilateral disease ([AAO](https://www.aao.org/pediatric-center-detail/secondary-glaucoma-glaucoma-associated-with-non-ac)). For PAX6 itself, Williamson et al. found "no strong evidence for novel PAX6-associated extraocular disease".

**Quality-of-life impact:** No EQ-5D, SF-36 or disease-specific QoL data were found. The main impact is lifelong visual disability from corneal opacity, glaucoma and amblyopia.

---

## 4. Genetic / Molecular Information

**Causal gene:** PAX6 (paired box 6), chromosome 11p13, OMIM 607108. The HGNC ID was not retrieved. PAX6 is a transcription factor with:
- a bipartite paired DNA-binding domain whose subdomains are regulated by the alternatively spliced exon 5a ([PMID 7958875](https://pubmed.ncbi.nlm.nih.gov/7958875/));
- a homeodomain;
- a C-terminal proline-serine-threonine (PST)-rich transactivation domain ([Mirzayans 1995](https://pmc.ncbi.nlm.nih.gov/articles/PMC1801269)).

**Reported variants in the Peters anomaly / ASGD5 spectrum**

| Variant | Domain | Phenotype | Reference |
|---|---|---|---|
| p.R26G (missense) | Paired domain | Dominant family with Peters anomaly and other anterior segment malformations | Hanson 1994, PMID 8162071 |
| Heterozygous PAX6 deletion | Whole gene | Peters anomaly | PMID 8162071 |
| p.V54D (missense) | Paired domain; the "alternative splice region" (exon 5a) | Four pedigrees with Peters anomaly, congenital cataract, Axenfeld anomaly and/or foveal hypoplasia | Azuma 1999, PMID 10441571 ([PubMed](https://pubmed.ncbi.nlm.nih.gov/10441571/)) |
| c.155G>A, p.(Cys52Tyr), de novo | Paired domain | Peters anomaly | [Weh, PMC4395516](https://pmc.ncbi.nlm.nih.gov/articles/PMC4395516) |
| c.643T>C, p.S216P | Homeodomain | Peters anomaly with variable expressivity (Chinese family A6) | *Eye* 2011;25:1581 ([doi:10.1038/eye.2011.215](https://www.nature.com/articles/eye2011215.pdf)) |
| Novel missense at a conserved Asn, severe Peters anomaly | — | Peters anomaly | Jia 2010, *Mol Vis* 16:676 ([PMC2855731](https://pmc.ncbi.nlm.nih.gov/articles/PMC2855731)) |
| Exon 11 splice-acceptor variant | Truncates PST domain | Autosomal dominant keratitis (allelic) | Mirzayans 1995 ([PMC1801269](https://pmc.ncbi.nlm.nih.gov/articles/PMC1801269)) |

**Variant classes and functional consequences:**
- Most of the >500 PAX6 mutations cause haploinsufficiency ([Genes 2019 review](https://discovery.ucl.ac.uk/10088652/1/genes-10-01050.pdf)).
- Truncating variants in the 3′ part of the coding region are significantly absent from the database, "consistent with the idea that nonsense-mediated decay acts on PAX6 mutant alleles". Transitions at four CpG sites account for over half of all nonsense mutations (PMID 15918896).
- Missense variants "may mimic haploinsufficiency but are more commonly associated with milder phenotypes, such as partial aniridia, foveal hypoplasia and Peters anomaly". Some recurrent missense variants act "worse-than-null" by "altering the affinity and specificity of PAX6-binding genome-wide" (Williamson 2019, PMID 31700164).
- An earlier review of PAX6 mutations: Prosser & van Heyningen 1998, PMID 9482572.

**Not retrieved in this run:**
- ACMG classifications in ClinVar: per-variant classifications were not obtained.
- Allele frequencies: gnomAD could not be queried. Pathogenic PAX6 variants are expected to be absent or ultra-rare (inference).

**Germline vs somatic:** Germline. De novo occurrence is documented (p.C52Y).

**Modifier genes:** None established in humans.

**Epigenetics:** No disease-specific data. PAX6 is regulated by distant enhancers, and disrupting these causes aniridia ([Genes 2019](https://discovery.ucl.ac.uk/10088652/1/genes-10-01050.pdf)).

**Chromosomal abnormalities:** 11p13 deletions that include PAX6 can cause Peters anomaly (PMID 8162071). Larger deletions that also include WT1 cause WAGR syndrome, which is a differential diagnosis (not retrieved here).

**Dosage sensitivity in both directions:** Schedl et al. 1996 (*Cell* 86:71–82) showed that PAX6 YAC overexpression in mice causes severe eye abnormalities: "not only reduced, but also increased levels of transcriptional regulators can cause developmental defects" ([JCI reference listing](https://www.jci.org/references/scholar/32007/B17); [MDC](https://edoc.mdc-berlin.de/2338)). Separately, a family with compound PAX6 dosage effects is reported in PMID 7951315.

---

## 5. Environmental Information

No environmental, lifestyle or infectious causes are documented for PAX6-related ASGD5. Peters anomaly arising without a genetic cause has a broader differential, but no environmental factor was retrieved in this run.

---

## 6. Mechanism / Pathophysiology

**Causal chain**
1. A heterozygous PAX6 loss-of-function variant (nonsense/frameshift subject to NMD, or a whole-gene deletion) **leads to** about 50% PAX6 dosage (haploinsufficiency). Hypomorphic or altered-specificity missense variants instead **lead to** partially or abnormally active PAX6 (PMIDs 15918896, 31700164). *Demonstrated in human genetics; the branch by variant class is correlative.*
2. Reduced PAX6 in surface ectoderm **results in** lens placode deficiency. In Pax6+/− ↔ wild-type mouse chimeras, heterozygous cells are "less readily taken into the lens placode and are poorly retained in the proliferating lens epithelium" ([Collinson et al. 2001 PNAS, PMC55513](https://pmc.ncbi.nlm.nih.gov/articles/PMC55513/)). *Mouse evidence.*
3. The defective lens vesicle **leads to** incomplete separation of the lens from the surface ectoderm (a persistent lens stalk, or keratolenticular adhesion). MGI Pax6 alleles show a "persisting lens stalk connecting lens and cornea" and a very small anterior chamber ([MGI](https://www.informatics.jax.org/allele/allgenoviews/MGI:1859364)). *Mouse; equated with human type II Peters anomaly by inference.*
4. A primary lens defect **leads to** secondary defects in the periocular neural crest-derived mesenchyme that forms the corneal endothelium, stroma and iris/angle structures. In chimeras, "defects of the iris and cornea are corrected… with up to 80% mutant cells", which shows that anterior segment problems are secondary to the lens defect (PMC55513). *Mouse.*
5. **Branch A:** Posterior corneal stroma, Descemet membrane and endothelium fail to form centrally **→** central corneal leukoma and iridocorneal adhesions (Peters type I).
   **Branch B:** The trabecular meshwork and Schlemm canal develop abnormally (iridogoniodysgenesis) **→** reduced aqueous outflow **→** raised intraocular pressure **→** glaucoma and optic nerve damage.
   **Branch C:** Limbal/corneal epithelial stem cells maintained by PAX6 become deficient **→** progressive corneal vascularization (the keratitis/aniridia-related keratopathy phenotype; inferred from the allelic autosomal dominant keratitis, PMC1801269).
   **Branch D:** Foveal hypoplasia **→** nystagmus and reduced acuity.
6. Opacity in the visual axis during the critical period **leads to** deprivation amblyopia, and together with glaucoma **results in** permanent visual impairment ([Yang 2004, PMID 14711722](https://www.qxmd.com/r/14711722)).

**Detail by checklist category**
- **Pathways:** PAX6 is the master regulator of eye development and acts at the top of the lens/corneal gene regulatory network. Its specific downstream signalling pathways were not retrieved.
- **Protein dysfunction:** Loss of function (haploinsufficiency). Some missense variants change DNA-binding specificity (a possible neomorphic or dominant-negative-like mechanism; PMID 31700164). Gene dosage is critical in both directions (Schedl 1996).
- **Metabolic, immune, epigenetic:** No disease-specific data. Allograft rejection drives keratoplasty failure (PMID 10201611), which is an immune complication of treatment, not of the disease.
- **Omics:** No single-cell, spatial, CRISPR-screen or proteomic data specific to ASGD5 were retrieved.

**Suggested GO process labels:** lens development in camera-type eye; lens placode formation; cornea development in camera-type eye; camera-type eye development; regulation of transcription by RNA polymerase II.

**Suggested CL labels:** lens epithelial cell; corneal endothelial cell; corneal keratocyte; neural crest-derived (periocular) mesenchymal cell; limbal stem cell; trabecular meshwork cell.

All IDs need mapping.

---

## 7. Anatomical Structures Affected

- **Primary organ:** The eye, specifically the anterior segment: cornea (central posterior stroma, Descemet membrane, endothelium), lens, iris, and iridocorneal angle/trabecular meshwork.
- **Secondary:** Optic nerve (glaucomatous damage) and the fovea.
- **Body system:** Visual system. Systemic involvement is not a feature of PAX6 ASGD5 (PMID 31700164). It is a feature of Peters-plus syndrome (B3GLCT).
- **Tissue and cell level:** Surface ectoderm-derived lens epithelium and neural crest-derived corneal stroma and endothelium (cell types under Section 6).
- **Subcellular (GO cellular component):** nucleus. PAX6 is a nuclear transcription factor.
- **Suggested UBERON labels:** cornea; corneal endothelium; Descemet's membrane; substantia propria of cornea; lens of camera-type eye; iris; trabecular meshwork; fovea centralis; optic disc.
- **Lateralization:** Usually bilateral, and it can be asymmetric. In Sey mice, opacity ranges from "an asymmetric single spot of corneal opacity" to the whole cornea ([MGI](https://informatics.jax.org/allele/allgenoviews/MGI:3045749)).

---

## 8. Temporal Development

- **Onset:** Congenital. The opacity is present at birth.
- **Progression:** The structural malformation itself is static. Complications are progressive: glaucoma prevalence rises with age (26.7% at 0–6 months vs 53.6% after 6 months; [Frontiers 2025](https://www.frontiersin.org/journals/medicine/articles/10.3389/fmed.2025.1520706/full)), and grafts fail over time.
- **Stages:** A three-stage severity grading correlates with glaucoma (0%, 52%, 75%; [AAO](https://www.aao.org/pediatric-center-detail/secondary-glaucoma-glaucoma-associated-with-non-ac)).
- **Course and duration:** Lifelong. There is no spontaneous remission, although minor peripheral opacities may clear partially. Disease-specific remission data were not retrieved.
- **Critical period:** The visual-development window in infancy. Clearing the visual axis early and treating amblyopia are central to management ([*Eye* 2012](https://www.nature.com/articles/eye2012128)). However, grafts done before 6 months of age had poorer survival (Rao 2008, *Cornea*, cited in [PMC1920761 / search summary](https://pmc.ncbi.nlm.nih.gov/articles/PMC1920761)), which creates a trade-off over timing.

---

## 9. Inheritance and Population

- **Incidence:** Peters anomaly of all causes is about 1.5 per 100,000 births in the US, within a congenital corneal opacity rate of 2.2 per 100,000. Kurilec & Zaidman 2014, *Cornea*, **PMID 24977984**, estimated roughly one infant keratoplasty per 24,000 live births ([QxMD](https://www.qxmd.com/r/24977984)).
- **Prevalence:** MedlinePlus calls the exact prevalence "unknown" and puts congenital corneal opacities at 3–6 per 100,000.
- **PAX6-attributable fraction:** No reliable figure exists, but it is small. The data points are 1 of 27 exomes (PMC4395516) and "PAX6 normal in most" of 15 cases (PMID 9683959). In a 2024 cohort of 162 PAX6 patients, only four had Peters anomaly ([*J Hum Genet* 2024](https://www.nature.com/articles/s10038-024-01237-6)).
- **Inheritance:** Autosomal dominant (OMIM; PMID 8162071). De novo variants occur.
- **Penetrance and expressivity:**
  - Expressivity is highly variable within families: Peters anomaly, Axenfeld anomaly, cataract and foveal hypoplasia were all seen in V54D pedigrees (PMID 10441571), and S216P showed "variable expression".
  - Penetrance in reported pedigrees appears high, but it has not been quantified.
- **Anticipation:** None (not a repeat disorder).
- **Germline mosaicism:** Not specifically reported for ASGD5 in the retrieved literature.
- **Founder effects:** None reported.
- **Consanguinity:** Not relevant to the dominant PAX6 form. It does matter for recessive Peters anomaly (CYP1B1).
- **Carrier frequency:** Not applicable.
- **Demographics:** Reported families span European (Hanson 1994), Japanese (Azuma 1999) and Chinese (2010, 2011) populations. No sex bias or geographic data were found.

---

## 10. Diagnostics

**Clinical examination:**
- slit-lamp or examination-under-anesthesia evaluation of the central posterior corneal defect and adhesions;
- intraocular pressure measurement;
- gonioscopy;
- fundus and optic nerve assessment.

**Imaging:** Ultrasound biomicroscopy and anterior-segment OCT are used to define iridocorneal and keratolenticular adhesions when the cornea is opaque. Imaging modalities are mentioned generally in [EyeWiki](https://eyewiki.aao.org/Peters_Anomaly); no specific comparative studies were retrieved.

**Histopathology (keratoplasty specimen):** Absent or attenuated central Descemet membrane and endothelium, with posterior stromal defect. This is a classical description and was not retrieved here.

**Laboratory biomarkers:** None.

**Genetic testing:**
- First line is a multigene anterior segment dysgenesis or congenital corneal opacity panel. It should include PAX6, FOXC1, PITX2, PITX3, FOXE3, CYP1B1, B3GLCT, COL4A1, TFAP2A, FLNA, HCCS, NDP and SLC4A11 (PMC4395516).
- PAX6 analysis must include copy-number assessment, because whole-gene and 11p13 deletions occur. This means MLPA or chromosomal microarray. If a deletion is found, check whether WT1 is involved, because of Wilms tumour risk.
- Diagnostic yield of exome or genome sequencing:
  - 22% in a Peters-only cohort (PMC4395516);
  - 36% in a mixed cataract/Peters/coloboma cohort;
  - 54% (22/41) in a 2020 anterior segment cohort.

  These last two figures come from search summaries of the PMC7521990 and EJHG 2013 listings and should be verified.
- Karyotyping, FISH, mitochondrial DNA testing and repeat-expansion testing are not indicated, except for cytogenetic confirmation of 11p13 rearrangements.

**Differential diagnosis:**
- Peters-plus syndrome (B3GLCT, autosomal recessive; short stature, cleft lip/palate, developmental delay)
- Axenfeld–Rieger syndrome (PITX2, FOXC1)
- Aniridia (PAX6 truncating variants)
- CYP1B1 congenital glaucoma with Peters anomaly
- Sclerocornea
- Congenital hereditary endothelial dystrophy (SLC4A11)
- Birth trauma (forceps) and congenital infection
- Mucopolysaccharidoses
- Corneal dermoid

The congenital corneal opacity differential is often summarized as the "STUMPED" mnemonic; this is classical knowledge and was not retrieved in this run.

**Screening:** No newborn screening exists. Red-reflex and neonatal eye examination detects the opacity. Cascade testing of relatives is appropriate once the familial PAX6 variant is known.

---

## 11. Outcome / Prognosis

- **Survival:** Normal life expectancy is expected for isolated PAX6 ASGD5. No mortality data are available.
- **Visual outcome:**
  - 10–54% of patients reach acuity better than 20/200, and "severe visual impairment develops in the majority" ([PMC8219306](https://pmc.ncbi.nlm.nih.gov/articles/PMC8219306)).
  - Yang 2004 (*Ophthalmology*, PMID 14711722) reported that glaucoma surgery plus medication achieved long-term IOP control in only 32% of eyes. Visual results are poor "due to uncontrolled glaucoma, amblyopia, neurologic impairment, and other anterior and posterior segment anomalies".
- **Keratoplasty survival:**
  - Yang 1999 (*Ophthalmology* 106:833–48, **PMID 10201611**): long-term probability of a clear first graft was 35%, and subsequent grafts rarely survived. Allograft rejection was the leading cause of failure.
  - Rao 2008: 52% clear at 6 months and 22% at 2 years; age under 6 months predicted failure.
  - Dolezal 2019 (*Am J Ophthalmol*; PMID not retrieved): 60% graft survival at 1 year and 34% at 10 years in 58 eyes ([Review of Optometry](https://www.reviewofoptometry.com/news/article/peters-anomaly-eyes-steadily-decline-over-time)).
- **Prognostic factors:** Poorer outcomes are associated with severe disease (type II), larger donor grafts, CNS abnormalities, anterior synechiae and glaucoma (PMID 10201611).
- **Prognostic biomarkers:** None. The data are too sparse to establish a PAX6 genotype–outcome relationship, although missense variants are associated with milder phenotypes overall.
- **Quality of life:** No validated quality-of-life instrument data were found.

---

## 12. Treatment

There is no disease-modifying therapy. Management is surgical and supportive. NCIT labels are suggested in each bullet.

- **Penetrating keratoplasty** (NCIT label: "Penetrating Keratoplasty") for dense central bilateral opacity. Outcomes are in Section 11.
- **Optical (sector) iridectomy** for small central opacities with a clear periphery. Spierer et al. 2018 (*Graefe's Arch*, [doi:10.1007/s00417-018-4000-2](https://dx.doi.org/10.1007/s00417-018-4000-2)) concluded it is "a safe procedure" with "improvement in visual acuity… particularly in bilateral cases". Glaucoma developed in 17.2% of eyes after the procedure.
- **Pupillary dilation (mydriatics) to clear the visual axis.** This is a classical option that was not specifically retrieved.
- **Keratoprosthesis** after repeated graft failure is reported anecdotally (Spierer 2018 follow-up).
- **Glaucoma management:**
  - topical IOP-lowering drugs (beta-blockers, carbonic anhydrase inhibitors, prostaglandin analogues);
  - angle surgery, trabeculectomy or glaucoma drainage devices (NCIT labels: "Trabeculectomy", "Glaucoma Drainage Device Implantation");
  - IOP control rate is 32% (PMID 14711722).
- **Cataract surgery / lensectomy** for type II disease.
- **Amblyopia therapy (occlusion), refractive correction and low-vision rehabilitation.** Amblyopia treatment is indicated in unilateral or asymmetric disease ([*Eye* 2012](https://www.nature.com/articles/eye2012128)).
- **Pharmacogenomics:** None relevant.
- **Experimental:** No trials specific to ASGD5 or Peters anomaly were found.
  - The STAR trial (NCT02647359) tested ataluren nonsense-suppression therapy for nonsense-mutation PAX6 aniridia. It was a phase 2, randomized, placebo-controlled trial requiring "a nonsense mutation in 1 allele of the PAX6 gene", and it completed in 2021 ([ClinicalTrials.gov](https://clinicaltrials.gov/study/NCT02647359); [EU CTR 2022-001013-39](https://www.clinicaltrialsregister.eu/ctr-search/trial/2022-001013-39/results)). The efficacy outcomes were not retrieved in this run.
  - Ataluren and G418 induced roughly 30–40% readthrough in patient-derived cells ([PMC7216799](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC7216799/)).
  - Whether this applies to ASGD5 is doubtful, because most ASGD5 variants are missense.
- **Gene, cell and RNA therapy:** Preclinical only, aimed at aniridia (see the Sey strain-background study below).

---

## 13. Prevention

- **Primary:** None available beyond reproductive options.
- **Genetic counseling:** Each child of an affected parent has a 50% risk (autosomal dominant). Expressivity is variable, so an affected child may have a different subtype from the parent. Prenatal or preimplantation testing is possible once the familial variant is known.
- **Secondary:** Neonatal red-reflex and eye examination allows early referral. Lifelong IOP surveillance is needed, because glaucoma "develops in a high percentage", making "close monitoring of IOP crucial" (PMC8219306).
- **Tertiary:**
  - early amblyopia treatment;
  - glaucoma control;
  - minimizing graft rejection with topical steroids and close follow-up (graft care was not retrieved specifically).
- **Immunization, public health and behavioral measures:** Not applicable.

---

## 14. Other Species / Natural Disease

- **Natural disease:** No naturally occurring PAX6-related Peters-like disease in domestic animals was found. OMIA could not be queried.
- **Orthologs:** PAX6 is deeply conserved. Mouse Pax6 (Small eye, *Sey*) reproduces the human dosage sensitivity (PMIDs 8162071, PMC55513). NCBI Gene IDs and Taxon IDs were not retrieved.
- **Zoonotic or transmission aspects:** Not applicable.

---

## 15. Model Organisms

| Model | Type | Recapitulation | Source |
|---|---|---|---|
| Sey/+ (Small eye) mouse | Spontaneous nonsense allele, heterozygous | A proportion show a Peters-like phenotype: lens–cornea adhesion and persistent lens stalk, a very small anterior chamber, variable asymmetric corneal opacity, and microphthalmia | PMID 8162071; [MGI](https://www.informatics.jax.org/allele/allgenoviews/MGI:1859364) |
| Pax6+/− ↔ wild-type chimeras | Experimental chimera | Show the lens defect is primary and the corneal and iris defects are secondary | [PMC55513](https://pmc.ncbi.nlm.nih.gov/articles/PMC55513/) |
| Sey on varied backgrounds (B6129F1) | Background study | The Sey allele reduces eye weight, corneal thickness and PAX6 mRNA/protein. The B6129F1 hybrid background is recommended for therapeutic development | [PMC6335240 (search summary)](https://pmc.ncbi.nlm.nih.gov/articles/PMC6335240) |
| PAX77 YAC transgenic | Overexpression (5–7 copies of human PAX6) | Severe eye abnormalities from excess dosage. The transgene rescues Pax6 loss-of-function mice | Schedl 1996, *Cell* 86:71; [BMC Dev Biol](https://bmcdevbiol.biomedcentral.com/track/pdf/10.1186/1471-213X-8-59) |
| Sey^Neu mouse | Splice mutation truncating the PST domain | Model for autosomal dominant keratitis | [PMC1801269](https://pmc.ncbi.nlm.nih.gov/articles/PMC1801269) |
| Foxe3+/− mouse (non-PAX6 comparator) | Knockout | Central corneal opacity, keratolenticular adhesion, anterior polar cataract | PMID 11980846 |

**Limitations:**
- Penetrance of the Peters phenotype in Sey/+ mice is partial and depends on genetic background.
- Mice lack the human trabecular outflow anatomy in some respects (general knowledge, not retrieved).
- No zebrafish, iPSC or organoid model specific to ASGD5 was found in this search. Model databases: MGI, IMSR.

---

### Main evidence gaps
- PAX6-specific phenotype frequencies and penetrance for Peters anomaly
- ClinVar/ACMG classifications and gnomAD frequencies
- STAR trial efficacy results
- PMIDs for Weh 2014, Collinson 2001, Mirzayans 1995, Jia 2010, Rao 2008 and Dolezal 2019 (these are cited here by PMC ID or DOI because their PMIDs were not retrieved)
- Numeric ontology IDs for all suggested terms

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 24 |
| Resolved | 23 |
| Unresolved (possible confabulation) | 1 |
| Unverifiable | 0 |
| Quoted claims checked | 7 |
| Quoted claims found in source | 5 |
| Quoted claims **not** found in source | 2 |
| References weighed for topical relevance | 23 |
| On topic | 14 |
| Off topic | 1 |

### Unresolved references

These identifiers did not resolve to a record and may be fabricated. A lookup that failed for transport reasons is indistinguishable from one that failed because the record does not exist, so spot-check before acting on them:

- `PMID:14711722` (3 mentions) - Identifier did not resolve to a record

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMC:PMC55513` *(abstract only)*: "less readily taken into the lens placode and are poorly retained in the proliferating lens epithelium"
  - closest text in source: "Two separate defects of the lens were identified by analyzing the distribution of heterozygous cells in chimeras: Pax6(+/-) cells are less readily incorporated into the lens placode than wild type, and those that are incorporated into the lens are not maintained efficiently in the proliferating lens epithelium"
- `PMC:PMC8219306` *(abstract only)*: "close monitoring of IOP crucial"
  - closest text in source: "Glaucoma develops in a high percentage of this patient population, and thus close monitoring of IOP in this patient population is crucial."

### References that may not be about this subject

These identifiers resolve, so they are not fabrications, but the records they resolve to share almost none of this report's vocabulary. That is a clue and not a verdict - a paper can be relevant in ways its title and abstract do not spell out - so read them before deciding:

- `PMC:PMC1920761` (3 mentions) - Penetrating keratoplasty in children: visual and graft outcome.
  - shared terms: corneal, congenital

Weighed against this report's own most characteristic terms: `pax6`, `peter`, `anomaly`, `asgd5`, `variant`, `anterior`, `eye`, `opacity`, `glaucoma`, `phenotype`, `corneal`, `segment`, `autosomal`, `genetic`, `central`, `found`, `gene`, `cornea`, `dominant`, `congenital`.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 7 |
| Resolved | 2 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 5 |
| Terms whose name was checked | 1 |
| Terms named correctly | 0 |
| Terms named as a **different** term | 1 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MONDO:0011414` (2 mentions) - the report calls it "MONDO"; MONDO calls it **Peters anomaly**

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `OMIM`, `ORPHA`, `MGI`.