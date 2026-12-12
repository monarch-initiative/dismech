---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-12T03:52:54.230345'
end_time: '2026-12-12T04:01:50.206689'
duration_seconds: 535.98
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Dominant-Negative OTULIN-Related Autoinflammatory Syndrome
  mondo_id: MONDO:0700338
  category: Mendelian
  causal_genes: OTULIN
  omim_id: OMIM:621030
  synonyms: autosomal dominant autoinflammation, panniculitis, and dermatosis syndrome;
    AIPDSA; dominant negative OTULIN-related autoinflammatory syndrome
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
  web_search_requests: 6
  num_turns: 15
  total_cost_usd: 1.252695445
  session_id: d5f4d494-c08d-45fd-90b8-08f72b737239
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 130
  retrieval_calls: 128
  assistant_text_blocks: 2
citation_count: 10
reference_validation:
  total_references: 18
  verified: 18
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 10
  quotes_valid: 5
  quotes_unsupported: 5
  unsupported_quote_references:
  - PMID:38652463
  quotes_not_checkable: 1
  relevance_assessed: 18
  on_topic: 11
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 77
  verified: 72
  not_found: 0
  obsolete: 0
  unverifiable: 4
  confabulation_rate: 0.0
  labels_checked: 51
  labels_matching: 50
  labels_mismatched: 1
  mislabelled_terms:
  - term_id: HP:0000006
    reported_labels:
    - Autosomal dominant inheritance
    - Inheritance:** autosomal dominant through a dominant-negative mechanism
    ontology_label: Autosomal dominant inheritance
  not_configured: 1
  not_configured_terms:
  - OMIM:621030
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Dominant-Negative OTULIN-Related Autoinflammatory Syndrome
- **MONDO ID:** MONDO:0700338 (if available)
- **Causal gene(s):** OTULIN
- **OMIM:** OMIM:621030
- **Synonyms:** autosomal dominant autoinflammation, panniculitis, and dermatosis syndrome; AIPDSA; dominant negative OTULIN-related autoinflammatory syndrome
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Dominant-Negative OTULIN-Related Autoinflammatory Syndrome** covering all of the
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

Still researching: I've read both 2024 J Exp Med papers that define this disease. Next I'm collecting background on OTULIN biology and checking the ontology identifiers.

# Dominant-Negative OTULIN-Related Autoinflammatory Syndrome (AIPDSA; MONDO:0700338; OMIM #621030): research report

**How I scoped this:** The report covers the disease defined by **MONDO:0700338** and **OMIM #621030**. Its causal gene is **OTULIN** (HGNC:25118; chromosome 5p15). It is caused by one **heterozygous, dominant-negative** OTULIN variant. Two related conditions involve the same gene but are covered here only for comparison:
- the autosomal recessive form, caused by biallelic variants (ORAS/otulipenia, OMIM 617099);
- OTULIN haploinsufficiency (OHI), caused by monoallelic loss-of-function variants and marked by necrosis susceptibility.

**Sources and their limits:**
- **Pages I could not open.** OMIM, PubMed web pages, medRxiv and Orphanet blocked automated access. I took bibliographic data and abstracts from Europe PMC, PMC and the publishers' sites.
- **Partly read full texts.** Several full texts were only partly read word for word. I mark details that came from automated summaries of unread portions as *(summary-derived, unverified)*.
- **Short quotes.** Quotes are short excerpts.
- **Size of the evidence base.** The disease rests on **three published patients** described in two companion papers in J Exp Med (2024). Every frequency below is a count out of 3.

---

## 1. Disease information

**What the disease is.** AIPDSA is a neonatal- or infantile-onset systemic autoinflammatory disease. It is clinically very similar to recessive ORAS: sterile systemic inflammation, panniculitis, neutrophilic pustulosis or necrotic skin lesions, and poor wound healing. Unlike ORAS, it is caused by **one heterozygous, catalytically impaired OTULIN variant**. That variant suppresses the wild-type protein, which is the dominant-negative effect.
- Davidson et al.: "we identify two patients with the heterozygous mutation p.Cys129Ser in OTULIN" and report "the first dominant negative mutation driving ORAS" (Davidson S et al., *J Exp Med* 2024;221(6):e20222171, **PMID 38630025**, https://rupress.org/jem/article/221/6/e20222171/276701).
- Takeda et al.: "ORAS can be caused by a dominant-negative p.R306Q variant of OTULIN" (Takeda Y et al., *J Exp Med* 2024;221(6):e20231941, **PMID 38652464**, PMC11040501).
- The accompanying commentary describes these as three unrelated patients with dominant-negative OTULIN deficiency (Spaan AN, "OTULIN and Muller's morphs," *J Exp Med* 2024;221(6):e20240418, **PMID 38652463**).

**Identifiers**

| Resource | ID | Status |
|---|---|---|
| MONDO | MONDO:0700338 (autoinflammation, panniculitis, and dermatosis syndrome, autosomal dominant) | Verified via OLS. Parent term: MONDO:0975955 (autoinflammation, panniculitis, and dermatosis syndrome) |
| OMIM | #621030 (AIPDSA) | Title confirmed in search results. Recessive form is 617099; gene entry is *615712 (https://omim.org/entry/621030) |
| KEGG Disease | H02414 | Lists OMIM 621030 and 617099 (https://www.kegg.jp/entry/ds_ja:H02414) |
| Disease Ontology / MGI | MGI lists OMIM:621030 | Describes infancy-onset fever, aseptic skin lesions and poor wound healing (https://www.informatics.jax.org/disease/OMIM:621030) |
| Orphanet, ICD-10, ICD-11, MeSH | Not retrieved | I found no specific code for the dominant form. It is presumably classified with ORAS or otulipenia |

**Synonyms:** autosomal dominant autoinflammation, panniculitis, and dermatosis syndrome; AIPDSA; dominant-negative OTULIN-related autoinflammatory syndrome; DN-ORAS. The 2024 GenIA review uses "DN-ORAS" (Caballero-Oteyza A et al., *Clin Immunol* 2024;265:110292, **PMID 38914362**).

**Where the evidence comes from:** individual patient case reports with detailed functional studies, not registries or electronic health records. The GenIA review pooled the published OTULIN literature. It counted 116 individuals in 16 families: 9 with ORAS, 16 with OHI, **2 with DN-ORAS (2 families)** and 29 unaffected carriers (PMID 38914362; preprint PMC11071612). Its cutoff came before the R306Q report was available to it.

---

## 2. Etiology

**Cause.** The disease is caused by one germline heterozygous OTULIN missense variant. The variant inactivates or strongly weakens the enzyme but leaves the protein stable and able to bind LUBAC and linear ubiquitin. Two variants are known:
- **p.Cys129Ser (C129S).** It alters the catalytic cysteine. It was found in 2 unrelated patients and arose de novo in both. Patient 1 had c.386G>C and patient 2 had c.385T>A *(summary-derived)* (PMID 38630025).
- **p.Arg306Gln (R306Q)**, NM_138348.6:c.917G>A. It arose de novo in 1 patient (PMID 38652464).

**Genetic risk factors.** No susceptibility loci or modifier genes are known. In the R306Q patient, a second variant on the other allele, maternally inherited **p.Pro152Leu** (c.455C>T), showed wild-type activity. Correcting it in patient cells did not remove the phenotype, so it is considered not to contribute (PMID 38652464).

**Environmental and other risk factors.** None are established.
- Both neonatal patients were born preterm, at 31 and 33 weeks. Whether prematurity matters is unknown.
- Onset in Davidson patient 2 followed routine vaccination by about 2 weeks *(summary-derived)*. One exacerbation in the Takeda patient happened during an HHV-6 infection *(summary-derived)*.
- These are anecdotal possible triggers, not demonstrated risk factors.

**Protective factors.** None are known. For comparison, in OHI, naturally acquired anti-α-toxin antibodies contribute to incomplete penetrance (Spaan AN et al., *Science* 2022;376:eabm6380, **PMID 35587511**). Nobody has tested whether anything similar applies to the dominant-negative form.

**Gene–environment interaction.** There are no data for AIPDSA. In the related OHI, disease is triggered by *S. aureus* α-toxin, trauma (including surgery) and other infections (van der Linden TJ et al., *J Hum Immun* 2025, **PMID 41293556**). Periumbilical and surgical wound breakdown, and pathergy-like pustules at injury sites, were seen in AIPDSA too (PMID 38630025). That suggests local tissue injury may trigger lesions, but this is an inference.

---

## 3. Phenotypes

Frequencies are counts among the 3 published patients: Davidson patients 1 and 2 (PMID 38630025) and the Takeda patient (PMID 38652464). Details for Davidson patients 1 and 2 are *summary-derived* from the full text. The Takeda details come from the part of the paper I read word for word unless marked otherwise.

| Phenotype | HPO term | Type | Onset | Frequency | Notes |
|---|---|---|---|---|---|
| Fever / recurrent fever | HP:0001945 (Fever); HP:0001954 (Recurrent fever) | Sign | Neonatal–infantile | 3/3 | Recurred when steroids were tapered (Takeda) |
| Panniculitis | HP:0012490 (Panniculitis) | Sign | Infancy | ≥2/3 | Biopsy-proven in Davidson patient 2. Commentary: "panniculitis" was a shared feature (PMID 38652463) |
| Sterile pustules / pustulosis | HP:0200039 (Pustule) | Sign | Neonatal | ≥2/3 | Aseptic pustulosis (Takeda). Pathergy-like pustules at trauma sites (Davidson patient 1) |
| Erythema nodosum / skin nodules | HP:0012219 (Erythema nodosum); HP:0200036 (Skin nodule) | Sign | ~1 yr | 1/3 | Dermal neutrophilic and mononuclear infiltrate |
| Omphalitis / periumbilical inflammation | HP:0032435 (Neonatal omphalitis) | Sign | Days to 1 month | 2/3 | Necrotizing omphalitis in both neonates (PMID 38652463). Required debridement |
| Poor wound healing / wound dehiscence | HP:0001058 (Poor wound healing) | Sign | Neonatal | 2/3 | Non-healing abdominal wound, closed with a Gore-Tex patch (Davidson patient 1) |
| Pathergy-like response | HP:0025532 (Positive pathergy test) | Sign | Neonatal | 1/3 | Closest available HPO term |
| Necrotizing fasciitis-like soft-tissue necrosis / ulceration | HP:0200042 (Skin ulcer) | Sign | 7 months | 1/3 | Culture-negative, required fasciotomy (Davidson patient 2). No exact HPO term for necrotizing fasciitis |
| Acute respiratory distress syndrome / respiratory deterioration | HP:0033677 (Acute respiratory distress syndrome) | Sign | ≥2–3 months | 2/3 | 3 ARDS episodes (Takeda). Acute respiratory deterioration at 8 weeks (Davidson patient 1) |
| Recurrent chest infections | HP:0002205 (Recurrent respiratory infections) | Sign | Infancy | 1/3 | Davidson patient 2. Prophylactic antibiotics given |
| Generalized edema | HP:0000969 (Edema) | Sign | 7 months | 1/3 | |
| Developmental or physical delay | HP:0001263 (Global developmental delay); HP:0001270 (Motor delay) | Sign | Infancy | 1/3 | "Severe physical developmental delay," with catch-up on etanercept (Takeda) |
| Preterm birth | HP:0001622 (Premature birth) | Perinatal | Birth | 2/3 | |
| Elevated CRP | HP:0011227 (Elevated circulating C-reactive protein concentration) | Lab | Neonatal | 3/3 | 100–200 mg/L (Davidson patient 1); 264–393 mg/L (Davidson patient 2) |
| Leukocytosis / neutrophilia | HP:0001974 (Increased total leukocyte count); HP:0011897 (Increased total neutrophil count) | Lab | Neonatal | 3/3 | Neutrophils 30–50 ×10⁹/L (Davidson patient 1); WBC 45.5 ×10⁹/L (Davidson patient 2) |
| Monocytosis | HP:0012311 (Increased total monocyte count) | Lab | | 1/3 | |
| Eosinophilia | HP:0001880 (Increased total eosinophil count) | Lab | | 1/3 | |
| Thrombocytopenia | HP:0001873 (Thrombocytopenia) | Lab | | 1/3 | <100 ×10⁹/L |
| Hypogammaglobulinemia (transient) | HP:0004313 (Decreased circulating immunoglobulin concentration) | Lab | | 1/3 | Present initially |
| Elevated IL-6 / IL-1β, interferon signature | No exact HPO term found | Lab | | 3/3 (cytokine raise) | IL-1β and IL-6 high during ARDS (Takeda). Raised IFNB1, IRF7, IL6 and TNF transcripts (Davidson patient 1) |
| Diarrhea; arthritis | HP:0002014 (Diarrhea); HP:0001369 (Arthritis) | Sign | | Not reported in AIPDSA | Typical of recessive ORAS (search summary of OMIM/PanelApp). Not described in the 3 dominant-negative patients |
| Failure to thrive | HP:0001508 (Failure to thrive) | Sign | | Unclear | Growth failure is a long-term outcome in ORAS (Unal D et al., *Rheumatology* 2025, **PMID 40795218**) |

**Inheritance and onset terms:** HP:0000006 (Autosomal dominant inheritance); HP:0003623 (Neonatal onset); HP:0003593 (Infantile onset).

**Severity and course.** The disease is severe and life-threatening in infancy. It runs a relapsing course while on steroids alone and goes into sustained remission on TNF blockade (see §8 and §12).

**Quality of life.** No formal instruments (EQ-5D, SF-36, PROMIS) have been reported. Patients needed long hospital stays, surgery including debridement, fasciotomy and a duodenal cutaneous stoma *(summary-derived)*, and long-term immunosuppression. Developmental delay improved after disease control (PMID 38652464).

---

## 4. Genetic and molecular information

**Causal gene.** **OTULIN** (OTU deubiquitinase with linear linkage specificity; HGNC:25118; OMIM *615712; 5p15). OTULIN is "the only DUB known to specifically cleave M1 linkages" and "binds directly to the LUBAC subunit HOIP" (Damgaard RB et al., *EMBO Mol Med* 2019;11:e9324, **PMID 30804083**). Related LUBAC genes: RNF31 (HOIP; HGNC:16031), RBCK1 (HOIL-1; HGNC:15864), SHARPIN (HGNC:25321).

**Pathogenic variants**

| Variant | Type | Origin | Population frequency | In silico | Function |
|---|---|---|---|---|---|
| p.Cys129Ser (c.386G>C in patient 1; c.385T>A in patient 2, *summary-derived*) | Missense at the catalytic Cys | De novo, germline, 2 unrelated patients (Caucasian; Saudi) | Not retrieved | — | Stable protein that binds LUBAC and linear ubiquitin with no DUB activity. "Although this variant had very high affinity for linear ubiquitin, it failed to hydrolyze it" (PMID 38652463) |
| p.Arg306Gln, NM_138348.6:c.917G>A | Missense near the active site and distal-Ub binding site | De novo, germline, 1 Japanese patient | gnomAD 1/1,611,754. Absent from ToMMo, Bravo and TogoVar | SIFT 0; PolyPhen-2 0.999; CADD 32 | Catalytic efficiency (kcat/KM) for linear di-ubiquitin ≈8.9 vs ≈300.8 ×10³ M⁻¹s⁻¹ for wild type (about 3% of wild type). Protein level normal (PMID 38652464) |
| p.Pro152Leu, c.455C>T (in trans with R306Q) | Missense | Maternal; also carried by the healthy sister | gnomAD 51/1,611,754, no homozygotes | SIFT 0.21; PolyPhen-2 0.002; CADD 21 | Activity like wild type (kcat/KM ≈294.8). ClinVar: uncertain significance. Not causal (PMID 38652464) |

**ACMG/ClinVar classification.** I did not retrieve ClinVar or ClinGen classifications for C129S or R306Q.

**Somatic vs germline.** All causal variants are germline and de novo. A note that R306Q has been seen somatically in a colorectal cancer sample is *summary-derived and unverified*.

**Functional class: dominant-negative.** "both mutant alleles were shown to suppress the wild type protein in a dosage-dependent manner," and "negative dominance was reversed in cells from one patient by gene editing" (PMID 38652463). In the Takeda study, base-editing P152L back to wild type in patient iPSC-derived MSCs did not remove the increased TNF-induced death or linear-chain accumulation, which pins the effect on R306Q (PMID 38652464).

**How this differs from the other OTULIN disorders:**
- **Recessive ORAS** comes from biallelic hypomorphic or null variants (Zhou Q et al., *PNAS* 2016;113:10127-32, **PMID 27559085**; Damgaard RB et al., *Cell* 2016;166:1215-1230, **PMID 27523608**).
- **OHI** comes from monoallelic loss of function, with intact TNFR–NF-κB signaling and unaffected leukocytes. It is phenocopied by 5p− (Cri-du-Chat) deletions (PMID 35587511).
- **Homozygous p.R57C** gives a catalytically active protein that cannot bind LUBAC. It causes isolated pediatric pyoderma gangrenosum (Swaminathan B et al., *Nat Immunol* 2026;27:1619-1632, **PMID 42297973**).

**Modifier genes, epigenetics, chromosomal abnormalities.** None are reported for AIPDSA. Deletions spanning 5p15 cause haploinsufficiency (the OHI phenotype), not the dominant-negative disease (PMID 35587511).

---

## 5. Environmental information

There are no known environmental, lifestyle or infectious causes. Infections such as MSSA in omphalitis, HHV-6 *(summary-derived)* and chest infections occurred, but cultures from inflammatory lesions were mostly sterile. Lesions were "culture-negative" or showed no pathogen (PMIDs 38630025, 38652464). In contrast, *S. aureus* α-toxin is a central trigger in OHI (PMID 35587511). The disease is not zoonotic or transmissible.

---

## 6. Mechanism and pathophysiology

### Ordered causal chain
1. **A heterozygous germline OTULIN missense variant (C129S or R306Q) arises de novo.** It results in a stable mutant protein with absent (C129S) or about 3% of wild-type (R306Q) M1-linkage deubiquitinase activity. This is demonstrated with recombinant enzyme kinetics and patient cells (PMIDs 38630025, 38652464).
2. **The mutant OTULIN keeps normal or increased binding to LUBAC (via HOIP) and to linear ubiquitin.** It leads to occupation of LUBAC by inactive OTULIN: "LUBAC was 'quenched' by the high-affinity but catalytically inactive p.Cys129Ser protein" (PMID 38652463). This is the **dominant-negative step**, shown by co-expression with wild type in HEK293T cells and in OTULIN-null HEK293 cells (PMIDs 38630025, 38652464).
3. **Without OTULIN activity on LUBAC, LUBAC auto-ubiquitinates.** This results in **accumulation of Met1-linked (linear) chains on HOIP, SHARPIN and HOIL-1** and in total cellular M1-Ub. It was seen in patient fibroblasts, PBMCs and EBV-B cells (PMIDs 38630025, 38652464).
   - This matches the mouse finding that OTULIN catalytic activity prevents LUBAC auto-ubiquitination (Heger K et al., *Nature* 2018;559:120-124, doi:10.1038/s41586-018-0256-2).
   - It also matches the finding that the OTULIN–LUBAC interaction prevents Met1 autoubiquitination (Lyu W et al., *Mol Cell* 2026, **PMID 42880249**).
4. **Auto-ubiquitinated LUBAC is recruited less to the TNFR1 signaling complex (complex I).** This leads to reduced linear ubiquitination of complex I and a shift toward the cell-death complex II, with more RIPK1 S166 phosphorylation and caspase-8 activation. The reduced recruitment was demonstrated in fibroblasts (PMID 38630025). The RIPK1 and caspase-8 data in HeLa cells are *summary-derived* (PMID 38652464).
5. **Branch A, cell death.** Step 4 results in **increased TNF-induced apoptosis**, plus a smaller necroptotic part, in fibroblasts and in iPSC-derived MSCs. In fibroblasts, death was mostly blocked by the caspase inhibitor QVD and partly by necrostatin-1 *(summary-derived)* (PMIDs 38630025, 38652464).
   - Biopsies showed TUNEL-positive and cleaved-caspase-3-positive cells in lesions (PMID 38652464).
   - Inferred link: cell death in skin, subcutaneous fat and wounds leads to necrotic lesions, panniculitis and failed wound healing.
6. **Branch B, inflammatory signaling.** Excess free linear ubiquitin and dysregulated LUBAC lead to **more inflammatory gene expression**. Findings include higher NF-κB reporter activity in HEK293T cells, higher basal IL-6 in fibroblasts, more IL-6 after IL-1β in whole blood and CD14⁺ macrophages, and a **type I interferon signature** (higher IFNB1, IRF7 and ISG score) in PBMCs and fibroblasts (PMIDs 38630025, 38652464).
   - Early IκBα and MAPK signaling was largely normal *(summary-derived)*.
   - The commentary summarizes ORAS as "largely driven by a defective down-regulation of NF-κB" (PMID 38652463).
7. **Branches A and B together drive myeloid-driven sterile inflammation.** This shows up as fever, neutrophilia, high CRP, IL-1β and IL-6, and neutrophilic infiltration of skin, fat and lungs (ARDS) (PMIDs 38630025, 38652464). That this is **TNF-driven** is supported, not proven, by the complete response to etanercept, adalimumab or infliximab. TNF-driven disease is established in recessive ORAS and Otulin-deficient mice (PMIDs 27523608, 30804083).

Branch A is hard to separate cleanly from OHI: in both, fibroblasts are hypersensitive to TNF. The free-OTULIN-pool concept is from the commentary (PMID 38652463), which suggested that the dominant-negative form mainly affects "the free OTULIN pool." Unlike OHI, though, the dominant-negative form shows systemic leukocyte-driven inflammation. Which cell types drive disease in vivo has not been tested; there is no mouse model of AIPDSA.

### Mechanism checklist
- **Pathways:** linear (M1) ubiquitination by LUBAC; TNFR1 complex I/II; canonical NF-κB; extrinsic apoptosis; necroptosis; type I IFN.
- **GO terms:** GO:1990108 (protein linear deubiquitination); GO:0071797 (LUBAC complex); GO:0033209 (tumor necrosis factor-mediated signaling pathway); GO:0007249 (canonical NF-kappaB signal transduction); GO:0097191 (extrinsic apoptotic signaling pathway); GO:0070266 (necroptotic process); GO:0006954 (inflammatory response); GO:0060337 (type I interferon-mediated signaling pathway); GO:0032755 (positive regulation of interleukin-6 production).
- **Protein dysfunction:** active-site inactivation with binding preserved. R306 "near the active site and the distal ubiquitin binding site." Its guanidinium group interacts with E314, T317 and D337 (PMID 38652464).
- **Cell types:** CL:0000057 (fibroblast); CL:0000134 (mesenchymal stem cell); CL:2000001 (peripheral blood mononuclear cell); CL:0000236 (B cell) (EBV-B); CL:0000576 (monocyte); CL:0000235 (macrophage); CL:0000775 (neutrophil) (tissue infiltrate); CL:0000136 (adipocyte) (inferred target in panniculitis); CL:0000312 (keratinocyte) (inferred; see Wnt work, PMID 42853945, 2026, not reviewed in detail).
- **Metabolic, epigenetic, single-cell, spatial, proteomic data:** none reported for AIPDSA.
- **Functional models used:** patient fibroblasts; PBMCs; EBV-B cells; iPSC-derived MSCs with base-editing correction; THP-1, HEK293T, OTULIN-null HEK293 and HeLa cells (PMIDs 38630025, 38652464).

---

## 7. Anatomical structures affected

- **Primary:** skin and subcutis, i.e. UBERON:0002097 (skin of body), UBERON:0002067 (dermis), UBERON:0002072 (hypodermis), UBERON:0002190 (subcutaneous adipose tissue). Lesions include panniculitis, pustules, erythema nodosum and necrotic ulcers.
- **Specific sites:** UBERON:0007118 (umbilicus), with omphalitis and dehiscence in both neonates. Surgical wound sites; trunk and legs (plaques).
- **Secondary:** UBERON:0002048 (lung), with ARDS and recurrent chest infections. Blood and bone marrow show myeloid expansion, thrombocytopenia and transient hypogammaglobulinemia.
- **Body systems:** integumentary, immune and hematopoietic, respiratory.
- **Subcellular:** GO:0005829 (cytosol) and GO:0071797 (LUBAC complex), where OTULIN–LUBAC and TNFR1 complexes form.
- **Laterality:** multifocal, without lateralization.

---

## 8. Temporal development

- **Onset:** neonatal (day 4; shortly after birth) or infantile (7 months).
- **Course:** acute, severe neonatal or infantile inflammation, then a **relapsing, steroid-dependent course** (Takeda patient: relapse with new nodules when prednisolone was reduced).
- **Remission:** only with treatment. Patients achieved durable remission on TNF inhibitors: steroid-free on etanercept from age 2 (Takeda); about 2 years on infliximab plus methotrexate (Davidson patient 2). The commentary: "Steroids… resulted in clinical improvement in all three patients," and TNF inhibition is the "therapeutic backbone" (PMID 38652463).
- **Duration:** presumed lifelong. The oldest reported patient was around 9 years old *(summary-derived)*.
- **Critical period:** the neonatal and infant period, when wound and lung complications are life-threatening. Early recognition helps avoid repeated empirical antibiotics and surgery.
- **Staging:** no staging system exists.

---

## 9. Inheritance and population

- **Inheritance:** autosomal dominant through a dominant-negative mechanism (HP:0000006). All 3 cases were **de novo**, so there is no familial transmission yet.
- **Penetrance and expressivity:** unknown, given 3 cases. The GenIA review reported incomplete penetrance and variable expressivity for heterozygous OTULIN variants overall, mostly OHI. A figure of about 38% of heterozygotes being affected appeared in a search summary but is *unverified* (PMID 38914362). It should not be applied to dominant-negative alleles.
- **Anticipation, germline mosaicism, founder effects, consanguinity:** none reported. All families were non-consanguineous; C129S recurred independently in two populations through two different nucleotide changes.
- **Carrier frequency:** not applicable. R306Q appears once in gnomAD (PMID 38652464).
- **Epidemiology:** prevalence and incidence are unknown; this is ultra-rare. There is no Orphanet prevalence estimate for the dominant form. MedlinePlus states that the prevalence of recessive otulipenia "is not known" (https://medlineplus.gov/genetics/condition/otulipenia).
- **Demographics:** 2 female and 1 male; Australian (Caucasian), Saudi and Japanese patients.

---

## 10. Diagnostics

- **Laboratory tests:** CRP, full blood count (neutrophilia, monocytosis, thrombocytopenia), immunoglobulins, serum IL-6 and IL-1β, and blood and wound cultures to exclude infection (typically sterile).
- **Research biomarkers** (not clinically validated):
  - immunoblot for accumulated M1-linked ubiquitin in PBMCs, EBV-B cells or fibroblasts, with normal OTULIN protein level;
  - LUBAC auto-ubiquitination;
  - TNF-induced death assays in fibroblasts;
  - interferon-stimulated gene score;
  - recombinant DUB activity assays to classify variants (PMIDs 38630025, 38652464).
- **Normal OTULIN protein with high linear ubiquitin** distinguishes this from destabilizing recessive variants such as G281R, which cause LUBAC loss (PMID 30804083).
- **Histopathology:** neutrophil-rich panniculitis; massive neutrophil infiltration and granulomas in omphalitis or debridement tissue; TUNEL-positive and cleaved-caspase-3-positive cells; dermal neutrophilic and mononuclear infiltrate in erythema nodosum (PMID 38652464).
- **Genetic testing:**
  - Trio exome sequencing identified the variants (PMID 38652464).
  - OTULIN is on autoinflammatory gene panels, for example PanelApp Australia "Autoinflammatory Disorders," which lists MIM 621030 and 617099 (https://panelapp-aus.org/panels/238/gene/OTULIN/).
  - A heterozygous OTULIN missense variant in a patient with an ORAS-like illness should not be dismissed as a "carrier" finding. Phasing (as done for P152L/R306Q) and functional testing are needed.
  - van der Linden et al. give guidance on judging heterozygous OTULIN variants with in silico scores (PMID 41293556).
  - CMA, karyotype, FISH, repeat-expansion and mtDNA testing have no role, apart from recognizing 5p deletions in the OHI differential.
- **Diagnostic criteria:** none have been standardized.
- **Differential diagnosis:**
  - recessive ORAS (biallelic OTULIN);
  - OHI, with necrosis but without systemic autoinflammation (PMID 35587511);
  - homozygous R57C OTULIN-related pyoderma gangrenosum (PMID 42297973);
  - LUBAC deficiencies (HOIP, HOIL-1, SHARPIN);
  - A20 haploinsufficiency; RELA-related disease;
  - neonatal sepsis and necrotizing soft-tissue infection;
  - other neonatal autoinflammatory diseases, such as CAPS/NOMID and DIRA.
- **Screening:** no newborn or population screening. Cascade testing of parents confirms de novo status.

---

## 11. Outcome and prognosis

- **Survival:** all 3 reported patients were alive at publication. There is no mortality data. In recessive ORAS, HSCT "leads to complete resolution of inflammatory symptoms" (PMID 30804083), and untreated disease can be fatal (search summary).
- **Morbidity:** severe neonatal and infant morbidity, with surgeries, ARDS, long hospitalizations and developmental delay (catch-up reported on etanercept).
- **Long-term:** in recessive ORAS followed for about 10 years, "TNF inhibitors… have emerged as the most consistently effective therapeutic approach" and "Growth failure may represent a significant long-term outcome" (PMID 40795218). Long-term data for AIPDSA do not exist.
- **Prognostic factors:** early TNF blockade appears linked to remission, based on case-level evidence only.
- **Complications:** wound dehiscence, sterile necrosis, ARDS, secondary infections, and steroid toxicity.

---

## 12. Treatment

| Intervention | NCIT / CHEBI | Evidence (AIPDSA) | Response |
|---|---|---|---|
| Systemic corticosteroids (high-dose prednisolone; dexamethasone during one episode *summary-derived*) | NCIT:C2322 (Corticosteroid); NCIT:C769 (Prednisolone); CHEBI:8378 (prednisolone); CHEBI:41879 (dexamethasone) | 3/3 patients | Improvement in all, but relapse on taper (PMID 38652463) |
| Etanercept (TNF receptor-Fc fusion) | NCIT:C2381 (Etanercept); CHEBI:4875 (etanercept) | Takeda patient, from age 2 | Complete resolution; steroid-free remission; physical catch-up (PMID 38652464) |
| Adalimumab (anti-TNF mAb) | NCIT:C65216 (Adalimumab) | Davidson patient 1 | Lower CRP and myeloid counts; better wound healing *(summary-derived)* |
| Infliximab + methotrexate | NCIT:C1789 (Infliximab); NCIT:C642 (Methotrexate); CHEBI:44185 (methotrexate) | Davidson patient 2 | Steroids weaned; remission for about 2 years *(summary-derived)* |
| Ruxolitinib (JAK1/2 inhibitor) | NCIT:C77888 (Ruxolitinib); CHEBI:66919 (ruxolitinib) | Davidson patient 1 | Benefit unclear *(summary-derived)* |
| Surgical debridement / fasciotomy / wound closure | NCIT:C51682 (Debridement) | 2/3 | Often done before diagnosis, for presumed infection |
| Antibiotic prophylaxis | — | 2/3 | Supportive |

**Points from related OTULIN disease:**
- In recessive ORAS, IL-1 blockade with anakinra (NCIT:C38717 (Anakinra)) and tocilizumab failed or caused flares, and tofacitinib worsened disease (PMID 40795218).
- HSCT (NCIT:C15431 (Hematopoietic Cell Transplantation)) cured recessive ORAS (PMID 30804083). It has not been reported in AIPDSA.
- No NCIT term for "TNF inhibitor" was confirmed.

**Treatment algorithm** (expert-inferred; no guidelines exist): stabilize with corticosteroids, start a TNF inhibitor early, avoid unnecessary surgery on sterile lesions, use antimicrobial prophylaxis as needed, and consider HSCT for refractory disease, by extrapolation from ORAS.

**Not available or none reported:** pharmacogenomics, gene therapy, ASO or siRNA approaches, and clinical trials specific to AIPDSA. The possibility of gene-editing correction is suggested by base-editing rescue in patient MSCs, in vitro only (PMID 38652464).

---

## 13. Prevention

- **Primary:** none, because cases arise de novo.
- **Genetic counseling:** each child of an affected person has a 50% risk of inheriting the variant (autosomal dominant). Recurrence risk for parents of a de novo case is low, but germline mosaicism cannot be excluded. Prenatal or preimplantation testing is possible once the variant is known.
- **Secondary:** recognize the disease early in neonates with sterile omphalitis, non-healing wounds or culture-negative "sepsis," and do genetic testing promptly.
- **Tertiary:** maintain TNF blockade; antibiotic prophylaxis; careful surgical planning, given pathergy and poor healing; monitor growth and development.
- **Immunization:** there is no specific guidance. Onset after vaccination in one patient is anecdotal, and live vaccines need caution under biologic immunosuppression (general principle, not disease-specific evidence).

---

## 14. Other species and natural disease

No naturally occurring OTULIN disease in animals was found; I did not query OMIA directly. OTULIN is conserved in mammals, including NCBITaxon:10090 (Mus musculus); I did not retrieve ortholog Gene IDs. The disease is not zoonotic.

---

## 15. Model organisms

There is **no model that carries the patients' heterozygous dominant-negative variants** (C129S or R306Q). These related models exist:
- **Otulin-deficient mice (NCBITaxon:10090 (Mus musculus)).** Key ORAS features are recapitulated in OTULIN-deficient mice, as a TNF-driven inflammatory disease (Damgaard 2016, **PMID 27523608**).
- **Catalytically inactive Otulin C129A knock-in mice (germline or endothelial).** They "died midgestation from TNFR1- and RIPK1-kinase-dependent cell death," resembling LUBAC-deficient mice. Lethality was prevented by loss of caspase-8 or RIPK3. Mice lacking both died perinatally with RIPK1-dependent type I IFN production. Combined loss of cell-death mediators prevented embryonic lethality and adult autoinflammation (Heger et al., *Nature* 2018, doi:10.1038/s41586-018-0256-2).
  - This is the closest mechanistic model of the C129S allele in its homozygous, complete-loss state. How a heterozygous C129A mouse behaves was not established in what I retrieved.
- **Otulin Y56A knock-in mice (LUBAC-binding-deficient).** They are viable without spontaneous disease but hypersensitive to TNF toxicity and to *Listeria* infection. Unlike loss of OTULIN catalytic activity, disrupting the interaction protects cells from TNF-induced apoptosis (Lyu W et al., *Mol Cell* 2026, **PMID 42880249**). This model helps separate binding effects from catalytic effects, which is central to the dominant-negative mechanism.
- **Cellular models:**
  - patient iPSC-derived MSCs, with base-edited isogenic controls (PMID 38652464);
  - patient fibroblasts;
  - THP-1 cells stably expressing C129S (PMID 38630025);
  - OTULIN-null HEK293 cells used for dominant-negative reconstitution (PMID 38652464).
- **Limitations:**
  - Mice with catalytically dead Otulin die as embryos, unlike patients.
  - No heterozygous dominant-negative knock-in has been analyzed in what I retrieved.
  - Cell-line overexpression may exaggerate dosage effects.
- **Resources:** MGI disease page for OMIM:621030 (https://www.informatics.jax.org/disease/OMIM:621030).

---

## Key references
- Davidson S, Shibata Y, … Gray PE, Komander D, Masters SL. Dominant negative OTULIN-related autoinflammatory syndrome. *J Exp Med* 2024;221(6):e20222171. **PMID 38630025**. https://rupress.org/jem/article/221/6/e20222171/276701
- Takeda Y, Ueki M, … Iwai K. A de novo dominant-negative variant is associated with OTULIN-related autoinflammatory syndrome. *J Exp Med* 2024;221(6):e20231941. **PMID 38652464**. https://pmc.ncbi.nlm.nih.gov/articles/PMC11040501/
- Spaan AN. OTULIN and Muller's morphs. *J Exp Med* 2024;221(6):e20240418. **PMID 38652463**. https://rupress.org/jem/article/221/6/e20240418/276706
- Caballero-Oteyza A, et al. OTULIN-related conditions (GenIA review). *Clin Immunol* 2024;265:110292. **PMID 38914362**. Preprint PMC11071612.
- Damgaard RB, et al. *Cell* 2016;166:1215-1230. **PMID 27523608**.
- Zhou Q, et al. *PNAS* 2016;113:10127-32. **PMID 27559085**.
- Damgaard RB, et al. *EMBO Mol Med* 2019;11:e9324. **PMID 30804083**. https://pmc.ncbi.nlm.nih.gov/articles/PMC6404114/
- Spaan AN, et al. *Science* 2022;376:eabm6380. **PMID 35587511**.
- van der Linden TJ, et al. *J Hum Immun* 2025. **PMID 41293556**.
- Heger K, et al. OTULIN limits cell death and inflammation by deubiquitinating LUBAC. *Nature* 2018;559:120-124. doi:10.1038/s41586-018-0256-2. https://www.nature.com/articles/s41586-018-0256-2
- Lyu W, et al. *Mol Cell* 2026. **PMID 42880249**.
- Swaminathan B, et al. *Nat Immunol* 2026;27:1619-1632. **PMID 42297973**.
- Unal D, et al. *Rheumatology* 2025;64:5995-5997. **PMID 40795218**.
- Schulert GS, et al. *Pediatr Rheumatol* 2025;23:107. **PMID 41152899**. Notes "dominant-negative mutations in OTULIN as causes of disorders of ubiquitination."
- OMIM #621030: https://omim.org/entry/621030
- MedlinePlus, Otulipenia: https://medlineplus.gov/genetics/condition/otulipenia
- PanelApp Australia, OTULIN: https://panelapp-aus.org/panels/238/gene/OTULIN/

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 18 |
| Resolved | 18 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 10 |
| Quoted claims found in source | 5 |
| Quoted claims **not** found in source | 5 |
| Quoted claims with nothing to check against | 1 |
| References weighed for topical relevance | 18 |
| On topic | 11 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:38652463` *(abstract only)*: "Although this variant had very high affinity for linear ubiquitin, it failed to hydrolyze it"
  - Text part not found as substring: 'Although this variant had very high affinity for linear ubiquitin, it failed to hydrolyze it' (note: only abstract available for PMID:38652463, full text may contain this excerpt)
- `PMID:38652463` *(abstract only)*: "negative dominance was reversed in cells from one patient by gene editing"
  - closest text in source: "(https://doi.org/10.1084/jem.20231941) independently report on a dominant negative form of OTULIN deficiency in three unrelated patients."
- `PMID:38652463` *(abstract only)*: "LUBAC was 'quenched' by the high-affinity but catalytically inactive p.Cys129Ser protein"
  - Text part not found as substring: 'LUBAC was 'quenched' by the high-affinity but catalytically inactive p.Cys129Ser protein' (note: only abstract available for PMID:38652463, full text may contain this excerpt)
- `PMID:38652463` *(abstract only)*: "largely driven by a defective down-regulation of NF-κB"
  - Text part not found as substring: 'largely driven by a defective down-regulation of NF-κB' (note: only abstract available for PMID:38652463, full text may contain this excerpt)
- `PMID:38652463` *(abstract only)*: "therapeutic backbone"
  - Text part not found as substring: 'therapeutic backbone' (note: only abstract available for PMID:38652463, full text may contain this excerpt)

### Quotes that could not be checked

There was no text to compare these against, so they are neither confirmed nor contradicted:

- `PMID:40795218`: "Growth failure may represent a significant long-term outcome"
  - Reference resolved but exposes no abstract or full text to search

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 77 |
| Resolved | 72 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 4 |
| Not in the configured ontologies | 1 |
| Terms whose name was checked | 51 |
| Terms named correctly | 50 |
| Terms named as a **different** term | 1 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `HP:0000006` (2 mentions) - the report calls it "Autosomal dominant inheritance", "Inheritance:** autosomal dominant through a dominant-negative mechanism"; HP calls it **Autosomal dominant inheritance**

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `HP:0000006` - called "Autosomal dominant inheritance", "Inheritance:** autosomal dominant through a dominant-negative mechanism"

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `OMIM:621030` (5 mentions)