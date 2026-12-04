---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-04T06:32:03.632934'
end_time: '2026-12-04T06:36:46.595331'
duration_seconds: 282.96
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Congenital Myopathy 25
  mondo_id: MONDO:0975808
  category: Mendelian
  causal_genes: JPH1
  omim_id: OMIM:620964
  synonyms: CMYO25; JPH1-related myopathy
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
  web_search_requests: 8
  num_turns: 14
  total_cost_usd: 0.933678115
  session_id: 643a24f8-16a5-487a-9ca5-63775390f52a
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 18
  retrieval_calls: 16
  assistant_text_blocks: 3
citation_count: 31
reference_validation:
  total_references: 26
  verified: 26
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 8
  quotes_valid: 6
  quotes_unsupported: 2
  unsupported_quote_references:
  - PMID:16565048
  - PMC:PMC1471867
  relevance_assessed: 26
  on_topic: 9
  off_topic: 1
  off_topic_references:
  - PMID:35454077
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 4
  verified: 2
  not_found: 0
  obsolete: 0
  unverifiable: 2
  confabulation_rate: 0.0
  labels_checked: 2
  labels_matching: 0
  labels_mismatched: 2
  mislabelled_terms:
  - term_id: MONDO:0975808
    reported_labels:
    - MONDO
    ontology_label: congenital myopathy 25
  - term_id: DOID:0061256
    reported_labels:
    - Disease Ontology
    ontology_label: congenital myopathy 25
  unresolvable_prefixes:
  - OMIM
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Congenital Myopathy 25
- **MONDO ID:** MONDO:0975808 (if available)
- **Causal gene(s):** JPH1
- **OMIM:** OMIM:620964
- **Synonyms:** CMYO25; JPH1-related myopathy
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Congenital Myopathy 25** covering all of the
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

I'm pulling the full text of the key JPH1 paper from Europe PMC in the background. Meanwhile, I'm searching for background on junctophilin biology and the mouse model.

## Johari et al., J Med Genet 2024: JPH1 congenital myopathy

**Source:** https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11503096/fullTextXML (HTTP 200, read in full over two calls). The fallback URLs were not needed.

**Quoting limit:** This is a non-preapproved source, so I can't give the abstract or the paper verbatim. Quotes below are at most 125 characters, and everything else is paraphrased.

### Citation
- **Title:** Loss-of-function variants in JPH1 cause congenital myopathy with prominent facial and ocular involvement
- **Journal:** Journal of Medical Genetics, 2024;61(10):e109970 (epub 28 Aug 2024)
- **PMID:** 39209426
- **DOI:** 10.1136/jmg-2024-109970
- **Authors (17):** Mridul Johari, Ana Topf, Chiara Folland, Jennifer Duff, Lein Dofash, Pilar Marti, Thomas Robertson, Juan Vilchez, Anita Cairns, Elizabeth Harris, Chiara Marini-Bettolo, Khalid Hundallah, Amal M Alhashem, Mohammed Al-Owain, Reza Maroofian, Gianina Ravenscroft (corresponding), Volker Straub
- **Related preprint:** medRxiv 10.1101/2024.02.10.24302480 (PMID 38370827, PMCID PMC10871378)
- **Funding:** Fred Liuzzi Foundation, NHMRC, AFM Telethon, Horizon 2020 (Solve-RD), among others

### Abstract (paraphrased)
- **Background:** Facial, ocular and axial weakness is common in congenital myopathies caused by triad proteins.
- **Methods:** Exome or genome sequencing of four unrelated probands with facial, ocular and bulbar weakness. Deep phenotyping. RNA-seq on F3 and outlier analysis across 129 muscle samples.
- **Results:** The four probands looked very similar. Onset was neonatal. All had myopathic facies, bilateral ptosis, ophthalmoplegia and fatigability. Weakness was generalised, prominent in the legs, with facial weakness too. Biopsy showed type 1 predominance and slightly reduced triads with abnormal SR. The probands carried four unique homozygous LoF JPH1 variants (one stop-gain, three frameshift). Muscle RNA-seq showed strong JPH1 downregulation in F3.
- **Conclusions:** Junctophilin-1 is needed for skeletal muscle triad formation, and JPH1 loss causes a congenital myopathy with facial, bulbar and ocular involvement.

Quotes:
- "Disease onset was in the neonatal period with hypotonia, poor feeding, cleft palate and talipes."
- "Junctophilin-1 is critical for the formation of skeletal muscle triad junctions"

### Families and variants
All four families are consanguineous (Figure 1 legend; Methods say consanguinity was known or suspected). Origin is per Figure 1 legend. Transcript is NM_020647.2 / NP_065698.1 (Methods). All variants are homozygous.

| Family / proband | Variant (cDNA; protein) | Exon | Origin |
|---|---|---|---|
| F1-II.1 | c.373delG; p.(Asp125Thrfs*30) | 1 | European |
| F2-II.1 | c.354C>A; p.(Tyr118*) | 1 | European |
| F3-II.1 | c.1738delC; p.(Leu580Trpfs*16) | 4 | Khmer |
| F4-III.1 | c.1510delG; p.(Glu504Serfs*3) | 4 | Middle Eastern |

- **Sequencing:** Exome for F1, F2, F4. Short-read genome for F3. Initial analysis was negative for about 600 known neuromuscular genes.
- **Classification:** PVS1 and PM2 (ACMG), so likely pathogenic or pathogenic.
- **gnomAD:** No per-variant frequencies are reported. The filter was MAF ≤0.0001 in gnomAD v2.1.1 and v3.1.2, and the variants are described as absent from reference databases.
- **ClinVar:** SCV004228294–SCV004228296 and SCV004697810.

### Per-patient clinical features (Table 1)

| Feature | F1-II.1 | F2-II.1 | F3-II.1 | F4-III.1 |
|---|---|---|---|---|
| Age / last exam | 4th decade / 4th decade | Deceased / 5th decade | 2nd / 2nd decade | 1st / 1st decade |
| Onset | Congenital | Congenital | Congenital | Congenital |
| Motor development | Not sitting at 11 mo | Walked at 3 y | Assisted standing at 20 mo, walked 2.5 y | Assisted standing at 20 mo, walked 4 y |
| Progression | Slowly progressive | Stable in childhood, slow decline from 4th/5th decade | Relatively stable | Relatively stable |
| Ambulation | Mainly manual wheelchair; stands with help, cannot walk | Walks 10 m with support | Walks, runs slowly, climbs stairs with rail; NSAA 31/34 | Walks, climbs stairs with rail |
| Distribution | Generalised, facial weakness, ptosis | Generalised, ptosis, facial and neck flexor weakness | Generalised, ptosis, facial diplegia, no neck flexor weakness | Generalised, ptosis, no neck flexor weakness |
| Reflexes | Absent | Absent | Absent in legs, reduced in arms | Absent |
| Hypotonia | "Severe peripheral hypotonia and distal weakness" (strength row) | Not stated | Not stated | Not stated |
| Feeding / bulbar | Dysphagia | Nasal voice, no dysphagia | Mild dysarthria; NG feeds at birth | Mild dysarthria; NG then G-tube |
| Cleft palate | Yes | Yes | Not listed | Not listed (high arched palate) |
| Talipes / contractures | Talipes at birth | Talipes at birth, ankle contractures | No; ankles hypermobile | N/A |
| Ptosis / ophthalmoplegia | Bilateral ptosis and ophthalmoplegia | Ptosis and ophthalmoparesis; childhood ptosis and squint surgery | Ptosis, ophthalmoplegia, mild upgaze limitation | Same as F3 |
| Facial weakness | Yes | Yes | Facial diplegia | Not stated as such |
| Respiratory | Insufficiency at birth; FVC 0.5 L (19%); BiPAP | No support; FVC 1.76 L (63%); PImax 43%, PEmax 72% | No support; FVC 1.22 L (57%); FEV1 1.20 L (62%); normal sleep study | No support |
| Spine | Kyphoscoliosis; surgery at 12 y; rigid thoracolumbar spine | Dorsal scoliosis, lumbar lordosis, winged scapulae | Mild lumbar lordosis, no scoliosis | Mild scoliosis |
| Wasting | Generalised | Generalised | Generalised, thin bulk | Generalised |
| Other | Migraine | Myalgia, exercise intolerance, neural deafness (4th decade), alcoholic cirrhosis (died of hepatic failure, transplant excluded) | Exercise intolerance, fatigue | Left vocal cord palsy, coxa valga, osteopenia, undescended testes (orchidopexy), dysmorphism, microcephaly, developmental delay, GERD, constipation |
| EMG | Mild myopathic changes in childhood | Myopathic; normal RNS and jitter | N/A | N/A |

- **Cardiac:** The text says "None of the patients showed any cardiac involvement or intellectual impairment." This conflicts with F4's listed developmental delay and microcephaly.
- **CK:** Serum CK was measured in all patients per Methods, but I did not find values in the text.
- **Myalgia, exercise intolerance, fatigability:** Reported in all four probands per Discussion.
- **Treatment:** None described. Surgeries are listed for F1 (spine) and F2 (ptosis and squint).

### Muscle biopsy
- **Biopsies:** F1 quadriceps at 11 y; F2 deltoid at 38 y; F3 upper arm.
- **Light microscopy (Table 1):**
  - F1: type 1 predominance (type 2 under 2%), some hypertrophic and atrophic fibres of both types.
  - F2: type 1 predominance, few centralised nuclei, scattered hypotrophic type 2 fibres, mild focal fibrosis, no degeneration or regeneration, normal NADH-SDH.
  - F3: type 1 predominance, mostly type 2 atrophy, no fibre-type grouping.
- **Histology stains:** H&E, Gomori trichrome, NADH; myotilin and desmin immunostaining (Methods).
- **Results text:** No cores, nemaline bodies, or increase in central nuclei for F2 and F3.
- **EM (F3 only):** Slightly reduced triads, dilated SR, and some focal Z-band streaming that the authors say may be non-specific. Table 1 also mentions "occasional small minicore-like foci," which conflicts with the Figure 2 legend ("No cores, or minicores are present").

### RNA-seq and expression (F3 only)
- JPH1 was an OUTRIDER outlier: Z = −8.48, p-adj 1.15×10⁻⁸.
- Normalised count 1167.87, the lowest in the cohort. log2 fold change −2.84.
- IGV and sashimi plots confirmed low expression. Sashimi comparators were 39 NMD patients and 6 controls.
- Cohort: 129 rare muscle disease and control RNA-seq samples.
- Other triad and T-tubule genes (RYR1, CACNA1S, JPH2, MTM1, DNM2, BIN1, STAC3, ORAI1, STIM1, CAV3, TTN) showed no differences. Quote: "There were no differences in expression levels for any of these genes of interest"
- Western blot: not reported.

### MRI
I found no MRI data in the text read, although the Table 1 title mentions MRI. Table 1 has a "muscle strength (MRI scale)" row, which is a strength rating and not imaging.

### Mouse model
- Jph1 knockout mice die shortly after birth, attributed to failed suckling from weak jaw, pharyngeal, oesophageal and diaphragm muscles (Ito 2001, PMID 11535622).
- Knockout myofibres look histologically normal, but EM shows swollen SR and reduced triads.
- Quote from Discussion: "none of our patients had severe muscle weakness or a dystrophic phenotype as seen in neonatal mice."

### Mechanism discussion
- The authors place junctophilins in triad assembly and organisation of store-operated Ca²⁺ entry with RYR1, DHPR and CAV3.
- They argue that SR Ca²⁺ overload from reduced triads may explain SR swelling, citing ryr1/ryr3 double-knockout mice (PMID 9192302).
- They note that DHPR-mediated RYR activation may be hindered when triads are reduced.
- Normal expression of other triad genes is "perhaps not surprising" given the mild phenotype. The pathomechanism is unresolved.
- The Discussion says F2 and F3 showed type 1 predominance, while Table 1 also lists it for F1.
- CMT2K: not mentioned in the text.

### Differential diagnosis
No formal section. The paper notes:
- First clinical assessments considered a novel congenital myopathy or a congenital myasthenic-like phenotype.
- Overlap with RYR1 and STAC3 congenital myopathies (hypotonia, ptosis, ophthalmoplegia, respiratory insufficiency, contractures).
- Myalgia and exercise intolerance resemble STIM1 tubular aggregate myopathy.
- Type 1 predominance also occurs in RYR1, DNM2, BIN1 and MTM1 myopathies.

### Junctophilin-related reference list (as numbered in the paper)
- R1: Flucher 1992, Dev Biol, PMID 1426638 (triad structure)
- R2: Rossi 2022, Biomolecules, PMID 35454077 (SR membrane contact sites)
- R3: Dowling 2014, Neurotherapeutics, PMID 25168790 (triadopathies)
- R4: Ito 2001, J Cell Biol, PMID 11535622 (Jph1 KO mice)
- R5: Nishi 2000, Biochem Biophys Res Commun, PMID 10891348 (human junctophilin genes)
- R6: Takeshima 2000, Mol Cell, PMID 10949023 (junctophilin family)
- R7: Hirata 2006, Biophys J, PMID 16565048 (junctophilin silencing, SOCE)
- R8: Golini 2011, J Biol Chem, PMID 22020936 (junctophilin–DHPR interaction)
- R28: van Oort 2011, Circulation, PMID 21339484 (junctophilin knockdown in mice)
- R25: Ikemoto 1997, J Physiol, PMID 9192302 (ryr1/ryr3 double KO)

Other cited items relevant to comparisons: Lawal 2018 (RYR1 myopathies, PMID 30406384), Zaharieva 2018 (STAC3, PMID 30168660), Bevilacqua 2009 (MTM1 necklace fibres, PMID 19084976), Böhm 2014 (BIN1, PMID 25260562), Peddareddygari 2019 (RYR1 type 1 predominance, PMID 31135626), Romero 2010 (centronuclear myopathies, PMID 20181480).

### Discrepancies to check against the full article
1. Table 1 "no intellectual impairment" versus F4 developmental delay and microcephaly.
2. Table 1 "minicore-like foci" in F3 versus the Figure 2 legend "No cores, or minicores."
3. F2 "few centralised nuclei" in Table 1 versus "no increase in... centrally located nuclei" in the Results.
4. Type 1 predominance listed for F1 in Table 1 but not in the Results or Discussion.
5. Abstract says leg weakness was most prominent, while the title and conclusions stress facial and ocular involvement.

# Congenital Myopathy 25 (CMYO25; JPH1-related congenital myopathy): research report

**Scope:** This report covers the disease with MONDO:0975808 and OMIM #620964. It is caused by **biallelic loss-of-function variants in *JPH1***, the gene for junctophilin-1 (OMIM gene 605266; HGNC:14201; UniProt Q9HDC5). The disease was first described in 2024 in four families. It is not the same as the *JPH1* association with Charcot-Marie-Tooth disease type 2K (CMT2K), where *JPH1* acts as a modifier of *GDAP1* disease.

**Limits of the evidence:**
- Almost all disease-level evidence comes from one primary paper (Johari et al., *J Med Genet* 2024, PMID 39209426) and its medRxiv preprint (PMID 38370827). I found no other case reports up to this search.
- PubMed E-utilities calls were blocked in this run. The full text was read through Europe PMC, but only short verbatim quotes could be extracted, so most abstract content below is paraphrased.
- Ontology IDs (HPO, GO, CL, UBERON, NCIT) were **not looked up in this session**. Only term labels are given and the IDs need to be mapped before use. HGNC, UniProt, OMIM and MONDO IDs were retrieved or supplied.

---

## 1. Disease information

**Overview.** CMYO25 is an autosomal recessive congenital myopathy that starts at birth. Its main features are:
- myopathic facies and bilateral ptosis;
- ophthalmoplegia;
- bulbar weakness;
- fatigability;
- generalised weakness that is most marked in the legs.

The Disease Ontology describes it as "a congenital myopathy characterized by prominent facial, ocular, and bulbar features" caused by homozygous *JPH1* mutation on chromosome 8q21 ([DO DOID:0061256](https://disease-ontology.org/term/DOID:0061256/owl)).

According to [OMIM #620964](https://www.omim.org/entry/620964), all four reported patients were delayed in motor milestones but eventually walked.

**Identifiers**

| Resource | ID | Status |
|---|---|---|
| OMIM | #620964 (phenotype); 605266 (*JPH1*) | Retrieved ([OMIM](https://www.omim.org/entry/620964); [MGI](https://www.informatics.jax.org/disease/OMIM:620964)) |
| MONDO | MONDO:0975808 | As supplied |
| Disease Ontology | DOID:0061256 | Retrieved |
| LOVD disease | #07250 | Retrieved ([LOVD](https://databases.lovd.nl/shared/diseases/07250)) |
| KEGG | H01810 (congenital myopathy group) | Retrieved ([KEGG](https://www.kegg.jp/entry/H01810)) |
| Orphanet, ICD-10, ICD-11, MeSH | No CMYO25-specific code found | The likely umbrella is "congenital myopathy" or "congenital structural myopathy" (not verified here) |

**Synonyms:** CMYO25; myopathy, congenital, type 25; JPH1-related congenital myopathy; junctophilin-1 deficiency myopathy.

**Source of data:** Aggregated case-level data from four published probands (research exome or genome sequencing). There are no EHR or registry data.

## 2. Etiology

**Causal factor.** The cause is genetic: homozygous loss-of-function (LoF) variants in *JPH1*.

The abstract states: "DNA sequencing identified four unique homozygous loss-of-function variants in JPH1, encoding junctophilin-1" (PMID 39209426; [PMC11503096](https://pmc.ncbi.nlm.nih.gov/articles/PMC11503096/)). There is one stop-gain variant and three frameshift variants.

**Genetic risk factors**
- **Biallelic LoF in *JPH1*.** All four families were consanguineous (PMID 39209426).
- **Population-level susceptibility.** None known. No GWAS or susceptibility loci were found.

**Environmental risk factors:** None known or applicable.

**Protective factors:** None reported, genetic or environmental.

**Modifier genes:** None reported for CMYO25.
- In a separate condition, the *JPH1* p.R213P variant was proposed as a **modifier of *GDAP1* p.R120W CMT2K** (Pla-Martín et al., *Hum Mol Genet* 2015, PMID 25168384; [PubMed](https://ncbi.nlm.nih.gov/pubmed/25168384/)).
- In that study the combined variants "dramatically reduce[d] SOCE activity" in cells ([Institut de Myologie summary](https://www.institut-myologie.org/en/?p=682)).
- This bears on JPH1 biology but is not CMYO25.

**Gene-environment interactions:** None described.

## 3. Phenotypes

The cohort is four probands (PMID 39209426, Table 1). Frequencies are given as n/4 and come from Table 1 as read via Europe PMC.

| Phenotype | HPO label (ID to be mapped) | Frequency | Onset | Severity / course |
|---|---|---|---|---|
| Neonatal hypotonia | Neonatal hypotonia | Abstract says onset was "with hypotonia"; reported for the cohort | Neonatal | Variable |
| Poor feeding / NG or G-tube feeding | Feeding difficulties; Gastrostomy tube feeding in infancy | 3–4/4 (F1 dysphagia; F3 NG feeds at birth; F4 NG then G-tube) | Neonatal | Moderate |
| Cleft palate | Cleft palate | 2/4 (F1, F2); F4 had a high-arched palate | Congenital | — |
| Talipes | Talipes | 2/4 (F1, F2) | Congenital | — |
| Myopathic facies / facial weakness | Myopathic facies; Facial palsy (facial diplegia) | 4/4 | Congenital | Prominent; stable |
| Bilateral ptosis | Bilateral ptosis | 4/4 | Congenital | F2 had ptosis surgery |
| Ophthalmoplegia / ophthalmoparesis | Ophthalmoplegia | 4/4 | Congenital | F3 and F4 had mild upgaze limitation |
| Fatigability | Fatigable weakness | 4/4 | Childhood | — |
| Myalgia / exercise intolerance | Myalgia; Exercise intolerance | Reported for all probands in the Discussion | Childhood/adult | — |
| Generalised weakness, legs > arms | Generalized muscle weakness; Lower limb muscle weakness | 4/4 | Congenital | Mild (F3 NSAA 31/34) to severe (F1 wheelchair-dependent) |
| Delayed motor milestones | Delayed gross motor development | 4/4 (walked at 2.5–4 y; F1 never walked independently) | Infancy | — |
| Generalised muscle wasting | Generalized amyotrophy | 4/4 | Childhood | — |
| Areflexia / hyporeflexia | Areflexia | 4/4 (F3 had reduced arm reflexes) | — | — |
| Bulbar: dysarthria, nasal voice, dysphagia | Dysarthria; Nasal speech; Dysphagia | 4/4 (some form) | — | Mild–moderate |
| Neck flexor weakness | Neck flexor weakness | 2/4 | — | — |
| Scoliosis / kyphoscoliosis | Scoliosis; Kyphoscoliosis | 3/4 (F1 had spinal surgery at 12 y; F2; F4 mild) | Childhood | Progressive in F1 |
| Rigid spine | Rigid spine | 1/4 | — | — |
| Lumbar hyperlordosis | Lumbar hyperlordosis | 2/4 | — | — |
| Restrictive respiratory insufficiency | Restrictive ventilatory defect; Neonatal respiratory distress | Reduced FVC in 3/3 tested (19–63%); 1/4 on BiPAP | Neonatal (F1) | F1 severe; others mild |
| Ankle contractures | Ankle contracture | 1/4 | — | — |
| Winged scapulae | Winged scapula | 1/4 | — | — |
| Myopathic EMG | EMG: myopathic abnormalities | 2/2 tested; repetitive nerve stimulation and jitter normal in F2 | — | — |
| Type 1 fibre predominance | Type 1 muscle fiber predominance | 3/3 biopsied | — | — |
| Isolated, uncertain relationship: sensorineural deafness, vocal cord palsy, microcephaly, developmental delay, cryptorchidism, osteopenia, coxa valga | — | 1/4 each | — | Unclear whether part of the disease |

**Negative findings.** "None of the patients showed any cardiac involvement or intellectual impairment" (PMID 39209426). Patient F4 is still listed with developmental delay and microcephaly in Table 1, which is an internal inconsistency in the paper.

**Quality of life.** No formal measures (EQ-5D, SF-36) have been published. The functional impact is clear from the table:
- wheelchair dependence and BiPAP in the most severe patient;
- walking only with support or a stair rail in others;
- tube feeding;
- fatigue and exercise intolerance limiting activity.

## 4. Genetic and molecular information

**Gene**
- *JPH1*, junctophilin 1; HGNC:14201; NCBI Gene 56704.
- Location: 8q21.11, GRCh38 chr8:74,234,700–74,321,540 (minus strand).
- Protein: UniProt Q9HDC5, 661 amino acids, about 71.7 kDa. A crystal structure exists (PDB 7RW4).
- Sources: [NCBI Gene](https://www.ncbi.nlm.nih.gov/gene/56704); [HPA](https://www.proteinatlas.org/Q9HDC5); [SWISS-MODEL](https://swissmodel.expasy.org/repository/uniprot/Q9HDC5).

**Pathogenic variants** (transcript NM_020647.2; PMID 39209426)

| Family | cDNA | Protein | Exon | Ancestry | Zygosity |
|---|---|---|---|---|---|
| F1 | c.373delG | p.(Asp125Thrfs*30) | 1 | European | Homozygous |
| F2 | c.354C>A | p.(Tyr118*) | 1 | European | Homozygous |
| F3 | c.1738delC | p.(Leu580Trpfs*16) | 4 | Khmer | Homozygous |
| F4 | c.1510delG | p.(Glu504Serfs*3) | 4 | Middle Eastern | Homozygous |

- **Classification:** ACMG PVS1 + PM2, giving likely pathogenic or pathogenic. Submitted to ClinVar as SCV004228294–SCV004228296 and SCV004697810.
- The F1 variant is also in LOVD as NM_020647.2:c.373del ([LOVD](https://databases.lovd.nl/shared/variants/0001010038)).
- **Population frequency:** The variants were described as absent from reference databases. The filter was MAF ≤0.0001 in gnomAD v2.1.1 and v3.1.2.
- **Origin:** Germline. No somatic involvement.
- **Functional consequence:** Loss of function. Muscle RNA-seq in F3 showed JPH1 as a significant expression outlier (OUTRIDER Z = −8.48; adjusted p = 1.15×10⁻⁸; log2FC −2.84), consistent with nonsense-mediated decay. No western blot was reported.

**Panels:** *JPH1* is on the Genomics England PanelApp "Congenital myopathy" panel ([PanelApp](https://panelapp.genomicsengland.co.uk/panels/225/gene/JPH1/)) and the PanelApp Australia paediatric muscular dystrophy and myopathy panel ([PanelApp AUS](https://panelapp-aus.org/panels/141/gene/JPH1/)).

**Not reported:** modifier genes, epigenetic changes, chromosomal abnormalities, and pathogenic copy-number variants.

## 5. Environmental information

Not applicable. No environmental, lifestyle or infectious contributors have been described. Patient F2's alcoholic cirrhosis and death from liver failure were incidental (PMID 39209426).

## 6. Mechanism and pathophysiology

**Causal chain**
1. Homozygous *JPH1* frameshift or stop-gain variants **lead to** loss of *JPH1* mRNA (shown by RNA-seq in F3) and, by inference, loss of junctophilin-1 protein (protein level not measured).
2. Loss of junctophilin-1, which normally tethers the SR/ER membrane to the plasma or T-tubule membrane, **results in** fewer triad junctions and abnormal sarcoplasmic reticulum.
   - Shown in human muscle by EM: "slightly reduced triads, and structurally abnormal sarcoplasmic reticulum" (PMID 39209426).
   - Shown in *Jph1*⁻/⁻ mice (PMID 11535622).
3. Fewer or disorganised triads **lead to** weaker excitation-contraction coupling, because DHPR (Cav1.1) to RYR1 signalling is less efficient. This step is **inferred** in humans. In mice it is supported by reduced force at low-frequency stimulation (PMID 11535622) and by the junctophilin–DHPR interaction (PMC3243543).
4. In parallel, loss of junctophilins **leads to** impaired store-operated Ca²⁺ entry (STIM1/ORAI1) and altered SR Ca²⁺ release and storage. This is shown in mouse fibres with junctophilin knockdown (Hirata 2006, PMID 16565048) and is **inferred** for CMYO25.
   - This branch is proposed to explain the myalgia and exercise intolerance, by analogy with STIM1 tubular aggregate myopathy.
   - The authors also propose that SR Ca²⁺ overload causes the swollen SR (hypothesis).
5. Impaired Ca²⁺ handling during development **results in** a non-dystrophic myopathy with type 1 fibre predominance, as in other triadopathies (*RYR1*, *STAC3*, *DNM2*, *BIN1*, *MTM1*).
6. Affected muscles include those of the face, eyes, palate, pharynx, axial skeleton, limbs and respiratory system. This **leads to** ptosis, ophthalmoplegia, facial and bulbar weakness, feeding problems, generalised weakness, fatigability and restrictive respiratory insufficiency.
   - Cleft palate and talipes probably reflect reduced movement in the womb (**inferred**).
7. **Unexplained:** The human disease is milder than the mouse disease, which is lethal at birth. This difference is unexplained; compensation by JPH2 is hypothesised.

**Detail**
- **Molecular pathways:** Skeletal muscle excitation-contraction coupling; store-operated calcium entry; SR Ca²⁺ homeostasis.
  - Junctophilins (JPH1–4) were defined as a family of junctional membrane complex proteins by Takeshima et al. 2000 (PMID 10949023; [PubMed](https://pubmed.ncbi.nlm.nih.gov/10949023/)).
  - JPH1 "contributes to the construction of the skeletal muscle triad by linking the t-tubule… and SR" ([GeneCards](https://genecards.org/card/JPH1)).
  - JP1 and JP2 interact with DHPRs, and JP1-deficient myotubes have reduced STIM1 and ORAI1 ([PMC3243543](https://pmc.ncbi.nlm.nih.gov/articles/PMC3243543)).
  - Junctophilin silencing "uncoupl[es] store-operated Ca²⁺ entry" (PMID 16565048; [PMC1471867](https://pmc.ncbi.nlm.nih.gov/articles/PMC1471867)).
- **Other genes and expression profiling:** In the RNA-seq cohort (n = 129), the authors reported no differences in expression of other triad and T-tubule genes (*RYR1*, *CACNA1S*, *JPH2*, *STAC3*, *STIM1*, *ORAI1*, *CAV3*, *BIN1*, *DNM2*, *MTM1*).
- **Protein dysfunction:** Loss of function through truncation and nonsense-mediated decay. There is no evidence of a dominant-negative effect or gain of function.
- **Immune, metabolic and epigenetic involvement:** None reported.
- **Not available:** Proteomics, metabolomics, lipidomics, single-cell, spatial and CRISPR-screen data.
- **Suggested GO terms (labels):**
  - Biological process: junctional membrane complex assembly; regulation of ryanodine-sensitive calcium-release channel activity; store-operated calcium entry; skeletal muscle contraction / excitation-contraction coupling.
  - Cellular component: junctional membrane complex; triad junction (sarcoplasmic reticulum membrane / T-tubule).
- **Suggested CL terms (labels):** skeletal muscle fiber (slow, type 1, and fast, type 2), skeletal muscle myoblast.

## 7. Anatomical structures affected

- **Primary organ:** Skeletal muscle. This includes the extraocular muscles, levator palpebrae superioris, facial muscles, palatal, pharyngeal and laryngeal muscles, neck flexors, axial and paraspinal muscles, limb muscles (legs more than arms; F1 had distal weakness) and respiratory muscles including the diaphragm (FVC 19–63%).
- **Secondary involvement:**
  - Skeletal: scoliosis or kyphoscoliosis, rigid spine, talipes, cleft palate.
  - Respiratory system.
  - Feeding.
  - Heart: not involved.
  - Central nervous system: no intellectual impairment overall.
- **Tissue and cell:** Skeletal muscle tissue and skeletal muscle fibres, with type 1 predominance and type 2 atrophy or hypotrophy.
- **Subcellular:** Triad junction, sarcoplasmic reticulum (dilated), transverse tubule. F3 showed some focal Z-band streaming, possibly non-specific.
- **Laterality:** Bilateral and symmetric (bilateral ptosis, facial diplegia).
- **Suggested UBERON labels (IDs to be mapped):** skeletal muscle tissue; extraocular muscle; levator palpebrae superioris; muscle of facial expression; pharyngeal muscle; diaphragm; quadriceps femoris; deltoid; vertebral column; palate.

## 8. Temporal development

- **Onset:** Congenital or neonatal in 4/4: "Disease onset was in the neonatal period with hypotonia, poor feeding, cleft palate and talipes" (PMID 39209426).
- **Progression:** Mostly static or slowly progressive.
  - F3 and F4 were relatively stable (2nd and 1st decade).
  - F2 was stable through childhood, then declined slowly from the 4th–5th decade.
  - F1 was slowly progressive (kyphoscoliosis, BiPAP).
- **Course:** Lifelong and chronic, with no remission.
- **Critical periods:**
  - Neonatal: respiratory and feeding support.
  - Childhood: scoliosis surveillance.
  - Adulthood: respiratory decline.
- Formal disease stages have not been defined.

## 9. Inheritance and population

- **Inheritance:** Autosomal recessive ([OMIM](https://www.omim.org/entry/620964); [LOVD](https://databases.lovd.nl/shared/diseases/07250)).
- **Consanguinity:** All four families were consanguineous.
- **Prevalence:** Unknown and extremely rare. Only 4 probands are published.
- **Penetrance and expressivity:** Penetrance appears complete in homozygotes (small n). Expressivity varies: F1 was wheelchair-dependent on BiPAP, while F3 was ambulant with NSAA 31/34.
- **Not reported:** anticipation, germline mosaicism, founder effects, carrier frequency.
- **Heterozygous carriers:** Asymptomatic as far as reported.
- **Ancestry:** European (2 families), Khmer (1), Middle Eastern (1).
- **Sex ratio:** Cannot be determined. F4 is male (cryptorchidism); the other sexes were not extracted.
- **Ages:** Patients were in their 1st to 5th decades.

## 10. Diagnostics

- **Laboratory:** Serum CK was measured, but values were not found in the text; the disease is described as non-dystrophic. No specific biomarkers exist.
- **Electrophysiology:**
  - EMG is myopathic.
  - Repetitive nerve stimulation and single-fibre jitter were normal in F2. This matters because the clinical picture mimics congenital myasthenic syndrome.
- **Pulmonary function:** Spirometry (FVC, PImax/PEmax) and sleep study for restrictive involvement.
- **Imaging:** No muscle MRI data were found in the text that was read.
- **Biopsy:**
  - Type 1 fibre predominance with type 2 atrophy.
  - No cores, nemaline bodies or necrosis or regeneration. Table 1 mentions "occasional small minicore-like foci" in F3, which the figure legend contradicts.
  - EM: slightly reduced triads, dilated or abnormal SR.
- **Genetic testing:**
  - Exome or genome sequencing, or a congenital myopathy panel that includes *JPH1*.
  - All four probands were negative on earlier analysis of about 600 neuromuscular genes, so reanalysis with *JPH1* added is important.
  - Muscle RNA-seq outlier analysis (OUTRIDER) supported pathogenicity in F3.
  - Not relevant: CMA, karyotype, FISH, mitochondrial DNA testing, repeat-expansion testing.
- **Diagnostic criteria:** No formal criteria. Diagnosis rests on molecular confirmation of biallelic *JPH1* LoF.
- **Differential diagnosis** (PMID 39209426):
  - *RYR1* recessive myopathy: ophthalmoplegia, ptosis, type 1 predominance, often cores.
  - *STAC3* Native American / congenital myopathy: cleft palate, ptosis, contractures.
  - Congenital myasthenic syndromes: fatigable ptosis and ophthalmoparesis; ruled out by normal RNS and jitter.
  - Centronuclear myopathies (*MTM1*, *DNM2*, *BIN1*).
  - *STIM1*/*ORAI1* tubular aggregate myopathy: myalgia, exercise intolerance.
  - Mitochondrial disease with chronic progressive external ophthalmoplegia (CPEO) (not discussed in the paper; standard clinical differential).
- **Screening:** No newborn screening. Cascade carrier testing and prenatal or preimplantation testing are possible once the familial variants are known.

## 11. Outcome and prognosis

- **Survival:** All patients survived the neonatal period. The oldest reached the 5th decade; F2 died of hepatic failure from alcoholic cirrhosis, which was unrelated. There are no survival statistics.
- **Morbidity:**
  - Loss of ambulation, or walking only with aids (F1 used a manual wheelchair).
  - Nocturnal ventilation (F1).
  - Feeding tube (F4).
  - Spinal surgery (F1).
  - Ptosis and squint surgery (F2).
- **Prognostic factors:** Severe neonatal respiratory insufficiency and early severe weakness (F1) seemed to go with the worst outcome. This rests on n = 1 and is not validated. There are no prognostic biomarkers.
- **QoL instruments:** None reported.

## 12. Treatment

**No disease-specific or disease-modifying therapy has been reported, and I found no clinical trials.** No pharmacological treatment was described in PMID 39209426. Pyridostigmine and salbutamol are tried in other triadopathies, but this was **not reported** for CMYO25. Pharmacogenomics, gene, cell, RNA, targeted therapies and immunotherapies: none.

Care is supportive, following general congenital myopathy practice. Suggested NCIT labels (IDs to be mapped):

| Intervention | Suggested NCIT label |
|---|---|
| Non-invasive ventilation (BiPAP) | Noninvasive Ventilation |
| Gastrostomy or nasogastric feeding | Enteral Nutrition; Gastrostomy |
| Spinal fusion for kyphoscoliosis | Spinal Fusion |
| Ptosis and strabismus surgery | Blepharoptosis Repair; Strabismus Surgery |
| Cleft palate repair | Palatoplasty |
| Physiotherapy, occupational therapy, speech and swallowing therapy, orthoses and wheelchair | Physical Therapy; Occupational Therapy; Speech Therapy |
| Respiratory surveillance (FVC, sleep studies) | Pulmonary Function Test |

Treatment response rates and adverse events: no data.

## 13. Prevention

- **Primary prevention:** Genetic counselling for consanguineous families. Each sibling of an affected person has a 25% recurrence risk, as with any autosomal recessive disease. Carrier testing of relatives, and prenatal or preimplantation genetic testing for known variants, are available.
- **Secondary prevention:** Early molecular diagnosis in hypotonic infants with ptosis, ophthalmoplegia or cleft palate.
- **Tertiary prevention:**
  - Respiratory surveillance and timely non-invasive ventilation.
  - Scoliosis monitoring.
  - Nutritional support.
  - Anaesthesia planning: the risk of malignant hyperthermia susceptibility is **not established** for *JPH1*, unlike *RYR1* and *STAC3*. This is an inferred precaution, not published guidance.
- **Not applicable:** vaccination, behavioural or public-health interventions, prophylaxis.

## 14. Other species and natural disease

- **Naturally occurring disease:** None found. OMIA was not specifically queried in this run.
- **Orthologues:** Mouse *Jph1*. The NCBI Gene ID was not retrieved in this session.
- **Conservation:** The junctophilin family is conserved in vertebrates (PMID 10949023).
- **Zoonotic potential:** Not applicable.

## 15. Model organisms

- **Mouse *Jph1* knockout** (Ito et al., *J Cell Biol* 2001;154:1059; PMID 11535622; [JCB](https://rupress.org/jcb/article/154/5/1059/53474/Deficiency-of-triad-junction-and-contraction-in)):
  - "JP-1 knockout mice showed no milk suckling and died shortly after birth."
  - Skeletal muscle had fewer triad junctions and structurally abnormal SR, and produced less contractile force at low-frequency stimulation.
  - Feeding failure is attributed to weakness of the jaw, pharyngeal, oesophageal and diaphragm muscles.
- **Komazaki et al. 2002 (*FEBS Lett*):** Triads did not increase after birth in knockout neonates, which died within one day. The PMID was not retrieved.
- ***Jph2* knockout:** Embryonic lethal from cardiac failure. This shows the isoforms are not interchangeable.
- **Junctophilin knockdown (shRNA) in adult mouse fibres:** Triads disrupted, SOCE reduced, SR Ca²⁺ stores and release altered (PMID 16565048). An inducible transgenic follow-up is at [PMC3136336](https://pmc.ncbi.nlm.nih.gov/articles/PMC3136336).
- **How well the mouse matches the human disease:**
  - Reproduced: reduced triads, abnormal SR, feeding and bulbar weakness, perinatal onset.
  - Not reproduced: human survival and mild-to-moderate severity. The authors write that "none of our patients had severe muscle weakness or a dystrophic phenotype as seen in neonatal mice" (PMID 39209426).
- **Gaps:** No knock-in of patient variants, conditional or adult-onset models, zebrafish or iPSC myotube models specific to CMYO25 were found.
- **Resources:** MGI lists the disease ([MGI OMIM:620964](https://www.informatics.jax.org/disease/OMIM:620964)).

---

## Key evidence items

| PMID | Type | Short quote or claim |
|---|---|---|
| 39209426 | Human clinical/genetic | "Four unrelated individuals with congenital myopathy characterised by facial, ocular and bulbar involvement were analysed"; "All patients had myopathic facies, bilateral ptosis, ophthalmoplegia and fatigability"; "Muscle biopsy on light microscopy showed type 1 myofiber predominance and ultrastructural analysis revealed slightly reduced triads, and structurally abnormal sarcoplasmic reticulum"; "Junctophilin-1 is critical for the formation of skeletal muscle triad junctions" |
| 38370827 | Preprint (medRxiv) | Earlier version describing three probands |
| 11535622 | Mouse model | "JP-1 knockout mice showed no milk suckling and died shortly after birth" |
| 10949023 | In vitro / mouse | Junctophilins defined as junctional membrane complex proteins |
| 16565048 | Mouse fibres | Junctophilin silencing uncouples store-operated Ca²⁺ entry |
| 25168384 | Human/cellular (CMT2K, a different disease) | *JPH1* p.R213P modifies *GDAP1* CMT2K |

## Sources
- [Johari et al. 2024, PMC11503096](https://pmc.ncbi.nlm.nih.gov/articles/PMC11503096/), read in full via Europe PMC: [fullTextXML](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11503096/fullTextXML)
- [medRxiv preprint](https://www.medrxiv.org/content/10.1101/2024.02.10.24302480v1); [PubMed 38370827](https://pubmed.ncbi.nlm.nih.gov/38370827/)
- [Newcastle eprint record](https://eprints.ncl.ac.uk/301273); [UWA repository](https://research-repository.uwa.edu.au/en/publications/loss-of-function-variants-in-jph1-cause-congenital-myopathy-with--2/); [Institut de Myologie](https://www.institut-myologie.org/en/?p=45794); [Perkins](https://perkins.org.au/gene-mutation-discovery-sheds-light-on-rare-muscle-disorder/)
- [OMIM #620964](https://www.omim.org/entry/620964); [MGI](https://www.informatics.jax.org/disease/OMIM:620964); [LOVD disease](https://databases.lovd.nl/shared/diseases/07250); [LOVD variant](https://databases.lovd.nl/shared/variants/0001010038); [Disease Ontology](https://disease-ontology.org/term/DOID:0061256/owl); [KEGG H01810](https://www.kegg.jp/entry/H01810)
- [PanelApp England](https://panelapp.genomicsengland.co.uk/panels/225/gene/JPH1/); [PanelApp Australia](https://panelapp-aus.org/panels/141/gene/JPH1/)
- [NCBI Gene 56704](https://www.ncbi.nlm.nih.gov/gene/56704); [GeneCards](https://genecards.org/card/JPH1); [HPA](https://www.proteinatlas.org/Q9HDC5); [SWISS-MODEL](https://swissmodel.expasy.org/repository/uniprot/Q9HDC5); [Wikipedia JPH1](https://en.wikipedia.org/wiki/JPH1)
- [Ito et al. 2001, JCB](https://rupress.org/jcb/article/154/5/1059/53474/Deficiency-of-triad-junction-and-contraction-in); [PMC2196186](https://pmc.ncbi.nlm.nih.gov/articles/PMC2196186); [Takeshima 2000](https://pubmed.ncbi.nlm.nih.gov/10949023/); [Hirata 2006](https://pubmed.ncbi.nlm.nih.gov/16565048/); [PMC3136336](https://pmc.ncbi.nlm.nih.gov/articles/PMC3136336); [PMC3243543](https://pmc.ncbi.nlm.nih.gov/articles/PMC3243543); [PMC10922073](https://pmc.ncbi.nlm.nih.gov/articles/PMC10922073)
- [Pla-Martín et al. 2015, PubMed 25168384](https://ncbi.nlm.nih.gov/pubmed/25168384/); [Institut de Myologie summary](https://www.institut-myologie.org/en/?p=682)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 26 |
| Resolved | 26 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 8 |
| Quoted claims found in source | 6 |
| Quoted claims **not** found in source | 2 |
| References weighed for topical relevance | 26 |
| On topic | 9 |
| Off topic | 1 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:16565048` *(abstract only)*: "uncoupl[es] store-operated Ca²⁺ entry"
  - Text part not found as substring: 'uncoupl store-operated Ca²⁺ entry' (note: only abstract available for PMID:16565048, full text may contain this excerpt)
- `PMC:PMC1471867` *(abstract only)*: "uncoupl[es] store-operated Ca²⁺ entry"
  - Text part not found as substring: 'uncoupl store-operated Ca²⁺ entry' (note: only abstract available for PMID:16565048, full text may contain this excerpt)

### References that may not be about this subject

These identifiers resolve, so they are not fabrications, but the records they resolve to share almost none of this report's vocabulary. That is a clue and not a verdict - a paper can be relevant in ways its title and abstract do not spell out - so read them before deciding:

- `PMID:35454077` (1 mention) - The Sarcoplasmic Reticulum of Skeletal Muscle Cells: A Labyrinth of Membrane Contact Sites.
  - shared terms: muscle

Weighed against this report's own most characteristic terms: `jph1`, `congenital`, `type`, `muscle`, `disease`, `ptosis`, `gene`, `triad`, `myopathy`, `variant`, `weakness`, `predominance`, `reduced`, `patient`, `facial`, `involvement`, `feeding`, `palate`, `ophthalmoplegia`, `respiratory`.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 4 |
| Resolved | 2 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 2 |
| Terms whose name was checked | 2 |
| Terms named correctly | 0 |
| Terms named as a **different** term | 2 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MONDO:0975808` (2 mentions) - the report calls it "MONDO"; MONDO calls it **congenital myopathy 25**
- `DOID:0061256` (5 mentions) - the report calls it "Disease Ontology"; DOID calls it **congenital myopathy 25**

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `OMIM`.