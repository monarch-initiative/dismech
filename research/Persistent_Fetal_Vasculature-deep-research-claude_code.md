---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-17T19:14:03.998561'
end_time: '2026-12-17T19:21:35.575124'
duration_seconds: 451.58
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Persistent Fetal Vasculature
  mondo_id: MONDO:0019631
  category: Congenital
  causal_genes: not recorded
  omim_id: not recorded
  synonyms: PFVS; PHPV; congenital retinal detachment; ncRNA disease; non-syndromic
    congenital retinal non-attachment; persistent fetal vasculature syndrome; persistent
    foetal vasculature syndrome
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
  web_search_requests: 5
  num_turns: 22
  total_cost_usd: 1.4728657500000002
  session_id: 46112de1-f29e-4e00-bf13-800bfca1c7c3
  stop_reason: end_turn
  permission_denials: 7
  denied_tools:
  - Bash
  - Write
  tool_calls: 137
  retrieval_calls: 130
  assistant_text_blocks: 2
citation_count: 9
reference_validation:
  total_references: 60
  verified: 54
  not_found: 1
  unverifiable: 5
  confabulation_rate: 0.018
  relevance_assessed: 54
  on_topic: 33
  off_topic: 2
  off_topic_references:
  - PMID:16163358
  - PMID:18039971
  unresolved_references:
  - DOI:10.1007/s40123-024-01088-6
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 77
  verified: 63
  not_found: 0
  obsolete: 0
  unverifiable: 12
  confabulation_rate: 0.0
  labels_checked: 50
  labels_matching: 49
  labels_mismatched: 1
  mislabelled_terms:
  - term_id: NCIT:C161554
    reported_labels:
    - NCIT
    ontology_label: Persistent Hyperplastic Primary Vitreous
  not_configured: 2
  not_configured_terms:
  - ORPHA:91495
  - DOID:0060282
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Persistent Fetal Vasculature
- **MONDO ID:** MONDO:0019631 (if available)
- **Causal gene(s):** not recorded
- **OMIM:** not recorded
- **Synonyms:** PFVS; PHPV; congenital retinal detachment; ncRNA disease; non-syndromic congenital retinal non-attachment; persistent fetal vasculature syndrome; persistent foetal vasculature syndrome
- **Category:** Congenital

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Persistent Fetal Vasculature** covering all of the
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

I can't use direct PubMed API calls here, so I'm switching to web search and page fetching to collect sources for PFV.

I'm writing the report now from the sources I gathered through Europe PMC, PubMed search pages, EBI OLS and web search.

# Persistent Fetal Vasculature (PFV; MONDO:0019631) — Disease Characteristics Report

**How I read the request.** The record's MONDO label is "persistent hyperplastic primary vitreous." MONDO cross-references it to **OMIM phenotypic series PS221900** (OLS4, MONDO_0019631). Its synonyms "ncRNA disease" and "non-syndromic congenital retinal non-attachment" refer to **NCRNA** (nonsyndromic congenital retinal nonattachment, MIM 221900). "ncRNA disease" is not about non-coding RNA.

**Causal gene.** The template says the causal gene is "not recorded." The best-supported monogenic cause tied to this MONDO term through PS221900 is **ATOH7** (HGNC:13907; a bHLH transcription factor, also called MATH5):
- A homozygous ATOH7 missense variant, p.N46H, causes autosomal recessive PHPV (Prasov et al. 2012, PMID 22645276).
- A 6,523-bp deletion of a remote ATOH7 "shadow" enhancer causes NCRNA (Ghiasvand et al. 2011, *Nat Neurosci* 14:578–586, PMID 21441919; [PMC3083485](https://pmc.ncbi.nlm.nih.gov/articles/PMC3083485)).

Most clinical PFV is **sporadic, unilateral and non-genetic**, so ATOH7 explains only a small, mostly bilateral, inherited subset.

**Limits on sources.** PubMed abstract pages, OMIM and Orphanet blocked automated access. Abstract content came from Europe PMC records of the same PubMed IDs, and verbatim quotes were limited to short excerpts (under about 125 characters). Orphanet prevalence and ICD-10 codes could not be retrieved, and I have not filled them in from memory.

---

## 1. Disease Information

**Overview.** PFV is a congenital malformation of the eye. The fetal intraocular blood supply (hyaloid vasculature, primary vitreous, tunica vasculosa lentis) normally nourishes the developing lens and retina and then regresses. In PFV it fails to regress.
- Zigler et al. 2016 (PMID 26022148): *"Persistent fetal vasculature (PFV) is a human disease in which the fetal vasculature of the eye fails to regress normally."*
- Prakhunhungsit & Berrocal 2020 (PMID 33335385; [PMC7737165](https://pmc.ncbi.nlm.nih.gov/articles/PMC7737165)) describe PFV as a developmental eye malformation caused by failure of the hyaloid vasculature to regress in utero.
- Goldberg's LIV Edward Jackson Memorial Lecture coined "persistent fetal vasculature" to replace PHPV: *Am J Ophthalmol* 1997, **PMID 9372715**.
- The MONDO definition (from Yanoff, *Ophthalmology*) calls it a developmental anomaly, usually unilateral, with cataract, microphthalmos and retrolenticular fibrovascular tissue.

**Identifiers** (from the MONDO cross-references in OLS4):

| Resource | ID |
|---|---|
| MONDO | MONDO:0019631 (persistent hyperplastic primary vitreous) |
| Orphanet | ORPHA:91495 |
| OMIM | PS221900 (phenotypic series; NCRNA MIM 221900) |
| MeSH | D054514 |
| DOID | DOID:0060282 |
| NCIT | NCIT:C161554 |
| UMLS | C0266568 |
| MedGen | 120583 |
| GARD | 0016803 |
| SNOMED CT | 314270008 |
| ICD-11 | foundation entity 1011137326 (code string not retrieved) |
| ICD-10 | not retrieved |

**Synonyms:** PFV, PFVS, PHPV, persistent fetal/foetal vasculature syndrome, persistent hyperplastic primary vitreous, congenital retinal detachment, non-syndromic congenital retinal non-attachment (NCRNA). Clinical subtypes are anterior, posterior and combined (Sisk 2010, PMID 20619897; Pollard 1997, PMID 9440186).

**Source type.** The entry is built from aggregated, disease-level resources (MONDO, Orphanet, OMIM) plus case series and cohorts. It does not use individual EHR data.

**Related MONDO terms:** MONDO:0010691 (Norrie disease); MONDO:0019516 (exudative vitreoretinopathy); MONDO:0008380 (retinoblastoma), which is the main differential diagnosis; MONDO:0016509 (microcornea-posterior megalolenticonus-persistent fetal vasculature-coloboma syndrome).

---

## 2. Etiology

**Causal factors**
- **Developmental failure of hyaloid regression.** This is the core mechanism (see Section 6).
- **Genetic causes (minority, usually bilateral):**
  - ATOH7: autosomal recessive PHPV and NCRNA (PMIDs 22645276, 21441919).
  - Genes of the Norrin/β-catenin pathway (NDP, FZD4, TSPAN12, CTNNB1). Gal et al. 2014 (PMID 25250762) argue that FEVR, PFV and Norrie disease are a spectrum caused by genes in this pathway.
  - Biallelic CTNNB1 p.(Ala295Gly) in syndromic microphthalmia with PFV (Taylor 2022, PMID 35246174).
  - A de novo heterozygous MIP variant in bilateral PFV with microphthalmia (Santorini 2023, PMID 36734406): *"a recurrent heterozygous de novo MIP disease-causing variant was detected"*.
- **Syndromic associations (case reports):**
  - TUBA1A tubulinopathy (PMID 38109746)
  - CHARGE syndrome / CHD7 (PMID 42266710)
  - BCOR, oculo-facio-cardio-dental syndrome (PMID 38699441)
  - CSNK2A1, Okur-Chung syndrome (PMID 35221879)
  - JAG1 (PMID 40259702)
  - terminal 10q26 deletion (PMID 34582953)
- **Infectious cause (single case):** serologically proven intrauterine herpes simplex virus infection with bilateral PFV (Corey 2000, PMID 10865323).

**Risk factors**
- No validated genetic susceptibility loci or GWAS signals were found.
- No population-level environmental risk factors were found beyond the HSV case report.
- Consanguinity is a risk factor for the recessive ATOH7/NCRNA form. Ghiasvand 2011 reports NCRNA affects under 1% of Kurdish people in a group of villages in North Khorasan, Iran ([PMC3083485](https://pmc.ncbi.nlm.nih.gov/articles/PMC3083485)).

**Protective factors and gene-environment interactions:** none reported in the sources retrieved.

---

## 3. Phenotypes

Onset is congenital (HP:0003577, congenital onset). Most cases are unilateral (HP:0012833, unilateral).

| Phenotype | HPO | Frequency / notes | Source |
|---|---|---|---|
| Persistent hyaloid / fetal vascular remnants (core sign) | HP:0007968 (Remnants of the hyaloid vascular system) | Defining | PMID 26022148 |
| Leukocoria | HP:0000555 (Leukocoria) | Among the most common presenting signs | Haddad 1978, PMID 100893: *"The most common presenting clinical signs are leukocoria, microphthalmia and cataract."* |
| Microphthalmia | HP:0000568 (Microphthalmia) | Common; in all group I and III eyes and 73% of group II eyes in unilateral-cataract PFV; predicts poor outcome | PMIDs 15121367, 20619897, 10857824 |
| Cataract | HP:0000518 (Cataract) | Very common; 100% of 31 unilateral congenital cataracts showed PFV signs | PMID 15121367 |
| Posterior lenticonus | HP:0011502 (Posterior lenticonus) | Reported | MONDO:0016509 context |
| Microcornea | HP:0000482 (Microcornea) | Common in bilateral PFV | PMID 20736126 |
| Shallow anterior chamber | HP:0000594 (Shallow anterior chamber) | Lens swelling/displacement can lead to angle closure | review PMID 33335385 |
| Glaucoma | HP:0000501 (Glaucoma) | 24% cumulative incidence of glaucoma-related adverse events in aphakic eyes at 5 years | PMID 37939986 |
| Retinal detachment (tractional) / congenital nonattachment | HP:0000541 (Retinal detachment) | Posterior/combined PFV; NCRNA gives total detachment | PMIDs 25296126, 21441919 |
| Retinal fold | HP:0008052 (Retinal fold) | Posterior PFV | review PMID 30375202 |
| Mittendorf dot | HP:0030742 (Glial remnants posterior to lens) | Minimal form | PMID 15121367 ("minimal fetal vascular remnants") |
| Bergmeister papilla | HP:0030743 (Glial remnants anterior to the optic disc) | Minimal posterior form | — |
| Persistent pupillary membrane | HP:0009917 (Persistent pupillary membrane) | Anterior remnants | PMID 23708424 (title only) |
| Vitreous hemorrhage | HP:0007902 (Vitreous hemorrhage) | Complication | — |
| Optic nerve hypoplasia | HP:0000609 (Optic nerve hypoplasia) | ATOH7-related and TUBA1A forms | PMIDs 22645276, 35389970, 38109746 |
| Strabismus | HP:0000486 (Strabismus) | Secondary | — |
| Nystagmus | HP:0000639 (Nystagmus) | Bilateral cases | — |
| Amblyopia | HP:0000646 (Amblyopia) | Major limit on outcome | PMID 20619897 |
| Visual impairment / blindness | HP:0000505 (Visual impairment) | 69% of unoperated eyes lacked form vision; 46.4% had no light perception | PMID 20619897 |

**Elongated ciliary processes** are a classic sign but have no HPO term (OLS returned no match).

**Severity and progression.** Severity ranges from mild remnants such as a Mittendorf dot to a blind microphthalmic eye. Posterior involvement predicts a poor outcome (PMID 20619897). Untreated, the disease can progress through cataract swelling, angle-closure glaucoma, hemorrhage and phthisis (review PMID 33335385).

**Quality of life.** No EQ-5D, SF-36 or other quality-of-life data specific to PFV were found. The impact is mainly lifelong monocular or bilateral visual impairment.

---

## 4. Genetic and Molecular Information

**ATOH7** (HGNC:13907), on 10q21:
- Prasov 2012 (PMID 22645276) found *"a homozygous ATOH7 mutation (N46H) in a large family with an autosomal recessive PHPV disease trait linked to 10q21"*.
  - N46H abolishes DNA binding and transcriptional activation, and fails to rescue retinal ganglion cell development in Atoh7⁻/⁻ explants. This indicates loss of function.
  - The authors conclude: *"Our results strongly suggest that autosomal recessive persistent hyperplastic primary vitreous is caused by N46H"*.
- NCRNA is caused by a homozygous 6,523-bp deletion of a remote cis-regulatory element about 20 kb upstream of ATOH7. The element acts as a shadow enhancer (PMID 21441919).
- An in-frame deletion, p.(Arg41_Arg48del), in the basic domain causes protein mislocalization, faster proteasomal degradation and reduced DNA binding (Atac 2022, PMID 35162975). Its clinical phenotype overlaps FEVR (Naruse 2023, PMID 35389970).
- A frameshift, c.91delG p.(Gly31Glyfs*55), causes optic nerve hypoplasia (PMID 40881441).

**Norrin/β-catenin pathway** (the PFV–FEVR–Norrie spectrum):
- NDP (HGNC:7678), FZD4 (HGNC:4042), LRP5 (HGNC:6697) and TSPAN12 (HGNC:21641). TSPAN12 c.542G>T p.C181F segregated with autosomal recessive disease (PMID 25250762).
- CTNNB1 (HGNC:2514) biallelic c.884C>G p.(Ala295Gly). It significantly reduced β-catenin activity in a reporter assay (PMID 35246174).

**Other genes from case reports:** MIP (HGNC:7103), TUBA1A (HGNC:20766), CHD7 (HGNC:20626), BCOR (HGNC:20893).

**Variant classification, allele frequencies, ClinVar status:** not retrieved. The ATOH7 variants are reported as pathogenic or likely pathogenic in the primary papers.

**Somatic vs germline:** human variants are germline. Mouse work shows somatic mosaic Arf loss is sufficient to cause disease (PMIDs 17251441, 24623965). This is not demonstrated in humans.

**Computational evidence:** text mining (PMID 34485332) found 50 PHPV-associated genes and 14 network hub genes: TP53, VEGFA, SMAD2, CDKN2A, FOXC, FZD4, LRP5, KDR, FZD5, PAX6, MYCN, NDP, PITX2, PAX2.

**Epigenetics:** no data. **Chromosomal abnormalities:** terminal 10q26 deletion (PMID 34582953).

---

## 5. Environmental Information

- **Infection:** one case of intrauterine HSV infection with bilateral PFV (PMID 10865323).
- **Toxins, lifestyle and the Comparative Toxicogenomics Database:** no associations found.

---

## 6. Mechanism and Pathophysiology

**Causal chain.** Steps 1–3 and 5 are demonstrated mainly in mice; step 4 is shown in human clinical series.

1. **Normal development.** Hyaloid vessels, the vasa hyaloidea propria and the tunica vasculosa lentis supply the fetal lens and retina. They then undergo programmed regression (GO:1990384, hyaloid vascular plexus regression). *Established (PMID 26022148).*
2. **Regression signals.** Regression is driven by several signals:
   - Macrophage-derived WNT7b triggers endothelial programmed cell death through canonical Wnt signaling (GO:0060070). Lobov 2005 (PMID 16163358): *"macrophage WNT7b is a short-range paracrine signal required for WNT-pathway responses"*.
   - Angiopoietin-2 shifts endothelial cells toward death and stimulates macrophage Wnt production (PMID 18039971).
   - Endothelial Notch1 drives remodelling through Lrp5/Lrp6 (PMID 42377606).
   - Tgfβ2 induces p19Arf (Cdkn2a) via Smad2 in perivascular cells (GO:0007179). Freeman-Anderson 2009 (PMID 19465598): *"Tgfbeta2 and p19(Arf) act in a linear pathway during embryonic development."*
3. **Disruption leads to persistence and hyperplasia.**
   - **Arf/PDGF branch.** Loss of Arf or Tgfβ2 releases Pdgfrβ repression, which leads to PDGF-B–driven proliferation of perivascular cells (pericyte-like, CL:0000669) (GO:0035791). Iqbal 2016 (PMID 26778750): *"p19(Arf) limits primary vitreous cell proliferation driven by PDGF-B"*.
   - **Wnt/Norrin branch.** Loss of macrophage Wnt signaling, or of Norrin/FZD4/LRP5/TSPAN12/β-catenin signaling, leads to failure of endothelial death and abnormal retinal vascularization. This is inferred for human PFV from the FEVR/Norrie overlap (PMID 25250762).
   - **Neurogenic branch (ATOH7).** Loss of retinal ganglion cells leads to absence of the retinal vasculature and persistence of hyaloid vessels, which proliferate. In humans the result is PHPV or NCRNA (PMIDs 22645276, 38823017).
   - **Astrocyte branch.** Loss of βA3/A1-crystallin (CRYBA1, HGNC:2394) in Nuc1 rats impairs endolysosomal acidification and disrupts mTOR and Notch/STAT3 signaling. Astrocytes (CL:0000127) then ensheath the hyaloid artery (PMID 26022148).
   - **Ephrin-A5 branch.** Loss of ephrin-A5 leads to a persistent mass of hyaloid vessels and neural-crest-derived pigmented cells (PMID 24550361).
4. **Fibrovascular tissue.** A retrolental fibrovascular plaque and stalk form, containing endothelium (CL:0000115), perivascular and fibroblast cells, neural-crest-derived melanocytes, astrocytes and macrophages (CL:0000235). Single-cell data from Fz5 mutant mice and two human PFV samples support this composition: *"Human PFV shares certain cell types and molecular features with the mouse"* (Chen 2023, PMID 36867129). VEGF is expressed in the retrolental tissue (PMID 15452040).
5. **Secondary damage.** Contraction of the tissue leads to:
   - posterior capsule rupture, then cataract and lens swelling, then a shallow anterior chamber, then angle-closure glaucoma;
   - traction on the ciliary processes and retina, then retinal folds or detachment;
   - small eye growth (microphthalmia), then deprivation amblyopia. *(Clinically inferred.)*
6. **Clinical outcome.** Leukocoria, visual loss, glaucoma and phthisis.

**Other mechanism categories:**
- Immune involvement: limited to macrophages acting in development.
- No metabolic, epigenetic, proteomic or metabolomic data were found.
- Single-cell RNA-seq: PMID 36867129.

**GO terms:** GO:1990384 (hyaloid vascular plexus regression); GO:0043010 (camera-type eye development); GO:0001525 (angiogenesis); GO:0006915 (apoptotic process); GO:0060070 (canonical Wnt signaling pathway); GO:0035791 (platelet-derived growth factor receptor-beta signaling pathway); GO:0007179 (transforming growth factor beta receptor signaling pathway).

**CL terms:** CL:0000115 (endothelial cell), CL:0000235 (macrophage), CL:0000669 (pericyte), CL:0000127 (astrocyte), CL:0000142 (hyalocyte), CL:0000740 (retinal ganglion cell), CL:0011004 (lens fiber cell).

---

## 7. Anatomical Structures Affected

- **Primary:** UBERON:0000019 (camera-type eye). Within it:
  - UBERON:0002270 (hyaloid artery)
  - UBERON:0006358 (vasa hyaloidea propria)
  - UBERON:0006305 (tunica vasculosa lentis)
  - UBERON:0001798 (vitreous body)
  - UBERON:0000965 (lens of camera-type eye)
  - UBERON:0000966 (retina)
  - UBERON:0001783 (optic disc)
  - UBERON:0001775 (ciliary body)
  - UBERON:0001766 (anterior chamber of eyeball)
  - UBERON:0000964 (cornea), where microcornea occurs
- **Body system:** visual system. Other systems are involved only in syndromic forms (CHARGE, TUBA1A brain malformations, Dandy-Walker malformation in PMID 39307028).
- **Laterality:**
  - Mostly unilateral: 55 of 62 cases in Haddad 1978 (PMID 100893).
  - In IoLunder2, PFV was present in 46/95 unilateral vs 12/141 bilateral cataracts (PMID 27472205).
  - Bilateral cases are more often genetic or syndromic (PMID 20736126).
- **Subcellular level:** the nucleus for the transcription-factor defects (ATOH7, β-catenin), and the endolysosome for βA3/A1-crystallin. Both rest on model data.

---

## 8. Temporal Development

- **Onset:** congenital. Diagnosis is usually in infancy: median 67.5 days in the surgical group vs 197 days in the unoperated group (PMID 20619897). Mild cases may first be found in adulthood, such as a 68-year-old man (PMID 37312173).
- **Course:** the malformation is present at birth. Secondary complications (cataract, glaucoma, retinal detachment) can progress. The condition is chronic and lifelong, and there is no spontaneous remission of significant PFV.
- **Critical period:** the visual-development window. Surgery before about 3 months improved outcomes, with axial length a key predictor ([Springer 2024 study](https://link.springer.com/article/10.1007/s40123-024-01088-6); PMID not retrieved). Early vitrectomy helped in bilateral combined PFV (PMID 20224462) and in posterior PFV with traction detachment (PMID 25296126).

---

## 9. Inheritance and Population

- **Prevalence:** not established. Orphanet could not be retrieved.
  - PFV is said to account for *"as much as 5% of blindness in the United States"* (PMID 26022148). The 2019 review (PMID 30375202) gives up to 5% of childhood blindness in Western countries.
  - Among children with cataract surgery before age 2 in the UK population-based IoLunder2 cohort, 58 of 246 (24%) had PFV: *"PFV is significantly more common than previously reported"* (PMID 27472205).
  - In the IATS trial, 18 of 83 infants (22%) with unilateral congenital cataract had PFV (PMID 22108353).
  - PFV was found in 11.2% of Korean pediatric cataract eyes (PMID 39443626).
- **Inheritance:** most cases are sporadic, non-inherited and unilateral. Subsets follow:
  - autosomal recessive inheritance (ATOH7; TSPAN12; CTNNB1);
  - X-linked inheritance (NDP, within the Norrie/FEVR spectrum);
  - de novo dominant variants (MIP).
- **Founder effect:** NCRNA in Kurdish villages of North Khorasan, Iran (PMID 21441919).
- **Penetrance, expressivity, sex ratio:** expressivity varies within families (TSPAN12, PMID 25250762). No reliable sex-ratio data were retrieved; the 8-patient series in PMID 29476279 had 6 males and 2 females.
- **Carrier frequency, anticipation, germline mosaicism:** no data.

---

## 10. Diagnostics

- **Clinical examination:** slit lamp and dilated fundus exam, looking for a retrolental plaque, elongated ciliary processes and a stalk from the optic disc.
- **Imaging:**
  - B-scan ultrasonography (NCIT:C198675, B-Scan Ocular Ultrasonography) and Doppler showing flow in the stalk. Ultrasound was used in all 53 eyes in PMID 23929081.
  - MRI (NCIT:C16809, Magnetic Resonance Imaging). Jansen 2020 (PMID 33266342) found features that were *"almost exclusively found in pseudoretinoblastoma included smaller eye size"*.
  - CT and MRI were compared for separating PFV and Coats from retinoblastoma (PMID 9884692). Absence of calcification argues against retinoblastoma (PMID 41376732).
- **Histopathology:** fibrovascular retrolental tissue and lens-capsule changes (PMID 39443626).
- **Genetic testing:** recommended mainly in bilateral, familial or syndromic PFV. Options are an ocular gene panel (the MIP diagnosis came from a 119-gene panel, PMID 36734406), exome sequencing (CTNNB1, PMID 35246174; TSPAN12, PMID 25250762), and microarray for copy-number variants (10q26). For NCRNA, testing must include the non-coding upstream ATOH7 enhancer region. No formal guideline was retrieved.
- **Differential diagnosis:** retinoblastoma (critical), Coats disease, FEVR, Norrie disease, retinopathy of prematurity, ocular toxocariasis (PMID 41929755), coloboma, and other congenital cataracts.
- **Screening:** the red-reflex test is relevant to leukocoria. No PFV-specific screening program exists.

---

## 11. Outcome and Prognosis

- **Mortality:** no disease-specific mortality. The disease is ocular and life expectancy is normal, apart from syndromic forms; no numeric data were found. PFV with coexisting retinoblastoma is reported (PMID 37009532).
- **Visual outcomes:**
  - Sisk 2010 (PMID 20619897): 49 of 70 operated eyes (70%) reached form vision; 20 of 21 eyes without form vision had posterior PFV. *"The majority of patients receiving surgical intervention for PFV achieved form vision."*
  - Alexandrakis 2000 (PMID 10857824): 47% of operated eyes reached 20/400 or better; *"approximately 50% of patients undergoing surgery for PFV will achieve useful vision."*
  - Pollard 1997 (PMID 9440186): 14.5% reached 20/70 or better, all with purely anterior PHPV.
  - Haider 2024, PEDIG (PMID 37939986): about 10% probability of age-normal visual acuity at 5 years.
  - Karacorlu 2018 (PMID 29299742): mean 20/283 in eyes where acuity could be measured.
- **Complications:**
  - glaucoma (24% at 5 years in aphakic eyes, PMID 37939986);
  - retinal detachment (77.1% attachment achieved, PMID 20619897);
  - IATS adverse events in 67% of PFV vs 46% of non-PFV eyes, not significant (PMID 22108353);
  - complications in half of operated eyes (PMID 23929081).
- **Prognostic factors:**
  - posterior involvement, bilaterality and microphthalmia (P < 0.001, 0.041 and 0.002; PMID 20619897);
  - preoperative retinal abnormalities (PMID 10857824);
  - axial length and age at surgery (2024 Springer study).
- **Quality-of-life instruments:** no data.

---

## 12. Treatment

- **Surgery (the main treatment):**
  - lensectomy, which has no NCIT term in OLS;
  - vitrectomy (NCIT:C50837, Vitrectomy), with segmentation of the stalk and membrane, through a limbal or pars plicata approach (approach made no difference, P = 0.43; PMID 20619897);
  - intraocular lens implant (NCIT:C49999, Intraocular Lens Implant Device) or aphakic contact lens (NCIT:C50031, Contact Lens) (IATS, PMID 22108353);
  - laser photocoagulation (NCIT:C217424, Laser Photocoagulation) for associated vascular abnormalities;
  - enucleation (NCIT:C48601, Enucleation) for a blind, painful or phthisical eye, or when retinoblastoma cannot be excluded.
- **Observation:** used for mild, non-progressive remnants.
- **Rehabilitation:** amblyopia occlusion (patching) and refractive correction. No NCIT term was found for occlusion therapy.
- **Drugs:** no disease-modifying drugs. Glaucoma medications are supportive. A computational study suggested 26 FDA-approved drugs could target hub genes (PMID 34485332), which is hypothesis only.
- **Gene, cell and RNA therapies; clinical trials:** none identified.

---

## 13. Prevention

- **Primary prevention:** none. Genetic counseling and prenatal or preimplantation testing apply to the families with ATOH7, NDP and similar variants (by inference from recessive and X-linked inheritance).
- **Secondary prevention:** early detection through neonatal red-reflex examination and prompt referral for leukocoria. Early surgery improves outcomes (Section 8).
- **Tertiary prevention:** lifelong intraocular pressure monitoring for glaucoma after lensectomy (PMID 37939986), plus amblyopia therapy.
- **Vaccines and prophylaxis:** not applicable.

---

## 14. Other Species and Natural Disease

- **Dog** (NCBITaxon:9615, Canis lupus familiaris):
  - Miniature Schnauzers: of 106 dogs examined, 24 had congenital retinal dysplasia and 15 of those also had PHPV, consistent with autosomal recessive inheritance (Grahn 2004, PMID 15091321): *"is inherited as an autosomal recessive condition in Miniature Schnauzers."*
  - Golden Retriever: intraocular sarcoma associated with PHPV (PMID 28008699).
  - Doberman Pinscher and Staffordshire Bull Terrier PHPV were not retrieved in this search. OMIA was not queried.
- **Pig** (NCBITaxon:9823, Sus scrofa): two Large Yorkshire piglets with PHPV (PMID 30643102).
- **Rat** (NCBITaxon:10116, Rattus norvegicus): the Nuc1 strain with βA3/A1-crystallin defects (PMID 26022148).
- **Zoonotic potential:** none.

---

## 15. Model Organisms (mouse, NCBITaxon:10090)

| Model | Phenotype | PMID |
|---|---|---|
| Arf⁻/⁻ (Cdkn2a, HGNC:1787) | *"Arf(-/-) mice have features that accurately mimic severe PHPV"*: microphthalmia, retrolental fibrovascular tissue, lens degeneration, retinal dysplasia and detachment | 15452040, 11891301 |
| Arf mosaic and chimeric | Somatic loss in a subset of cells is enough; severity varies with how many cells are affected | 17251441, 24623965 |
| Tgfb2⁻/⁻ | Vitreous hyperplasia like Arf⁻/⁻ | 19465598 |
| Arf/Pdgfrb | Pdgfrβ needed for hyperplasia | 26778750 |
| Atoh7⁻/⁻; Atoh7 enhancer deletion | PHPV-like disease, RGC deficiency, optic nerve hypoplasia, vascular abnormalities | 22645276, 38823017 |
| Wnt7b / macrophage-deficient | Persistent hyaloid vessels | 16163358 |
| Endothelial Notch1 knockout | Persistent hyaloid vessels | 42377606 |
| Fz5 (Fzd5) mutant | PFV; single-cell data compared with human | 36867129 |
| Ephrin-A5⁻/⁻ | Lifelong hyperplastic retrolental mass | 24550361 |
| Nuc1 rat (Cryba1) | Astrocyte-ensheathed persistent hyaloid artery | 26022148 |

- **Limitations:** human PFV is mostly sporadic and unilateral, while most models are bilateral germline knockouts. Mouse hyaloid regression happens after birth, whereas in humans it happens before birth.
- **Resources:** MGI and IMSR were not queried in this run.

---

## Key sources
- [Prakhunhungsit & Berrocal 2020, PMC7737165](https://pmc.ncbi.nlm.nih.gov/articles/PMC7737165)
- [Ghiasvand 2011, PMC3083485](https://pmc.ncbi.nlm.nih.gov/articles/PMC3083485)
- [Haider 2024, PMC11005992](https://pmc.ncbi.nlm.nih.gov/articles/PMC11005992)
- [Alexandrakis 2000, PubMed 10857824](https://pubmed.ncbi.nlm.nih.gov/10857824/)
- [Arf PHPV, PMC1557705](https://pmc.ncbi.nlm.nih.gov/articles/PMC1557705)
- [EyeWiki PHPV](https://eyewiki.aao.org/Persistent_Hyperplastic_Primary_Vitreous)
- [AAO EyeNet FEVR](https://www.aao.org/eyenet/article/familial-exudative-vitreoretinopathy-pearls)
- [Springer 2024 PFV outcomes](https://link.springer.com/article/10.1007/s40123-024-01088-6)
- [NDP systematic review, PMC9149367](https://pmc.ncbi.nlm.nih.gov/articles/PMC9149367)
- Europe PMC REST API and EBI OLS4 for abstracts, MONDO cross-references and ontology IDs.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 60 |
| Resolved | 54 |
| Unresolved (possible confabulation) | 1 |
| Unverifiable | 5 |
| References weighed for topical relevance | 54 |
| On topic | 33 |
| Off topic | 2 |

### Unresolved references

These identifiers did not resolve to a record and may be fabricated. A lookup that failed for transport reasons is indistinguishable from one that failed because the record does not exist, so spot-check before acting on them:

- `DOI:10.1007/s40123-024-01088-6` (3 mentions) - Identifier did not resolve to a record

### References that may not be about this subject

These identifiers resolve, so they are not fabrications, but the records they resolve to share almost none of this report's vocabulary. That is a clue and not a verdict - a paper can be relevant in ways its title and abstract do not spell out - so read them before deciding:

- `PMID:16163358` (1 mention) - WNT7b mediates macrophage-induced programmed cell death in patterning of the vasculature.
  - shared terms: hyaloid, eye
- `PMID:18039971` (1 mention) - Obligatory participation of macrophages in an angiopoietin 2-mediated cell death switch.
  - shared terms: none

Weighed against this report's own most characteristic terms: `pfv`, `found`, `retinal`, `atoh7`, `disease`, `phpv`, `ncrna`, `bilateral`, `cataract`, `congenital`, `vitreous`, `clinical`, `hyaloid`, `persistent`, `lens`, `eye`, `recessive`, `unilateral`, `detachment`, `glaucoma`.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 77 |
| Resolved | 63 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 12 |
| Not in the configured ontologies | 2 |
| Terms whose name was checked | 50 |
| Terms named correctly | 49 |
| Terms named as a **different** term | 1 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `NCIT:C161554` (1 mention) - the report calls it "NCIT"; NCIT calls it **Persistent Hyperplastic Primary Vitreous**

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `ORPHA:91495` (1 mention), reported as "Orphanet"
- `DOID:0060282` (1 mention), reported as "DOID"