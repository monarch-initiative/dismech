---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-06T02:40:32.084951'
end_time: '2026-12-06T02:45:37.839050'
duration_seconds: 305.75
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: ROBO3-Related Horizontal Gaze Palsy With Progressive Scoliosis
  mondo_id: MONDO:0020790
  category: Mendelian
  causal_genes: ROBO3
  omim_id: OMIM:607313
  synonyms: gaze palsy, familial horizontal, with progressive scoliosis, 1; HGPPS;
    HGPPS1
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
  web_search_requests: 10
  num_turns: 1
  total_cost_usd: 0.9403917099999999
  session_id: a295adaf-129a-4e2a-970e-1e930874ab10
  stop_reason: end_turn
  tool_calls: 36
  retrieval_calls: 36
  assistant_text_blocks: 6
citation_count: 10
reference_validation:
  total_references: 42
  verified: 38
  not_found: 0
  unverifiable: 4
  confabulation_rate: 0.0
  quotes_checked: 11
  quotes_valid: 10
  quotes_unsupported: 1
  unsupported_quote_references:
  - PMID:15205146
  quotes_not_checkable: 1
  relevance_assessed: 38
  on_topic: 32
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 2
  verified: 1
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 1
  labels_matching: 0
  labels_mismatched: 1
  mislabelled_terms:
  - term_id: MONDO:0020790
    reported_labels:
    - MONDO
    ontology_label: gaze palsy, familial horizontal, with progressive scoliosis 1
  unresolvable_prefixes:
  - OMIM
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** ROBO3-Related Horizontal Gaze Palsy With Progressive Scoliosis
- **MONDO ID:** MONDO:0020790 (if available)
- **Causal gene(s):** ROBO3
- **OMIM:** OMIM:607313
- **Synonyms:** gaze palsy, familial horizontal, with progressive scoliosis, 1; HGPPS; HGPPS1
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **ROBO3-Related Horizontal Gaze Palsy With Progressive Scoliosis** covering all of the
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

I'm pulling PubMed records now so I can get exact PMIDs and abstract quotes for the key ROBO3/HGPPS papers.

I sent a helper to pull the abstracts from Europe PMC, because PubMed was blocking automated access. While it runs, I'm checking a few other sources.

I'm still waiting on the helper that's pulling abstracts and PMIDs from Europe PMC. The report needs those exact identifiers and quotes.

The helper is still pulling the Europe PMC abstracts and PMIDs. I'll write the report once they come back.

Two notes before the results. Every quote below is verbatim from the raw JSON unless marked [summary], meaning it comes from a model-written summary of truncated text that I could not check against the source. All three responses came from a non-preapproved source, so quotes are kept under 125 characters and titles are quoted.

## URL 1: EXT_ID lookup (hitCount 5, all read verbatim)

**25433640**. Zelina P. 2014. *Neuron*.
- Title: "Signaling switch of the axon guidance receptor Robo3 during vertebrate evolution."
- "Netrin-1 selectively triggers phosphorylation of mammalian Robo3 via Src kinases."
- "attraction can be restored in Robo3(-/-) mice by expression of mammalian, but not nonmammalian, Robo3"

**20231872**. Renier N. 2010. *PLoS Biol*.
- Title: "Genetic dissection of the function of hindbrain axonal commissures."
- "we have induced site-specific deletions of the Robo3 receptor"
- "mice with severely reduced commissures in rhombomeres 5 and 3 have abnormal lateral eye movements"
- "some Cre;Robo3 lines represent potential models that can be used to study human syndromes"

**15084255**. Sabatier C. 2004. *Cell*.
- Title: "The divergent Robo family protein rig-1/Robo3 is a negative regulator of slit responsiveness..."
- "Removal of Rig-1 results in a total failure of commissural axons to cross."
- "Rig-1 functions to repress Slit responsiveness similarly to Commissureless (Comm) in Drosophila"

**15105459**. Jen JC. 2004. *Science*. Human HGPPS.
- Title: "Mutations in a human ROBO gene disrupt hindbrain axon pathway crossing and morphogenesis."
- "In patients affected with HGPPS, we identified mutations in the ROBO3 gene"
- "The motor and sensory projections appeared uncrossed in patients with horizontal gaze palsy"
- "unlike other Robo proteins, ROBO3 is required for hindbrain axon midline crossing"

**17296977**. MacDonald J. 2007. *AJNR*. Letter/comment; the record has no abstractText.
- Title: "Mutation in ROBO3 gene recently demonstrated in patients with horizontal gaze palsy with progressive scoliosis."

## URL 2: "horizontal gaze palsy" AND (ROBO3 OR scoliosis)

hitCount is 81. This page returned 40 records (pageSize 40). I could read all 40 (about 13 verbatim, 27 via summary), but not the remaining 41 hits. The response includes a nextPageUrl, which I did not follow. Ask if you want pages 2 and 3.

**Verbatim-read records, with abstract quotes:**

1. **15824346**. Bosley TM. 2005. *Neurology*. Title: "Neurologic features of horizontal gaze palsy and progressive scoliosis with mutations in ROBO3."
   - "The authors examined 11 individuals with HGPPS from five genotyped families with HGPPS."
   - "All patients developed progressive scoliosis during early childhood."
   - "All appropriately studied patients had hypoplasia of the pons and cerebellar peduncles"
   - "Heterozygotes were unaffected."

2. **16525029**. Chan WM. 2006. *J Med Genet*. Title: "Horizontal gaze palsy with progressive scoliosis can result from compound heterozygous mutations in ROBO3."
   - "two sporadic HGPPS children of non-consanguineous parents who harbour compound heterozygous mutations in ROBO3"
   - "Each patient harboured two unique heterozygous mutations in ROBO3, having inherited one mutation from each parent."

3. **18214457**. Haller S. 2008. *Neuroradiology*. Title: "Functional MRI, DTI and neurophysiology in horizontal gaze palsy with progressive scoliosis."
   - "DTI tractography revealed ipsilateral ascending and descending connectivity in the brainstem"
   - "Motor fMRI confirmed the established findings of DTI and neurophysiology in the same patient."

4. **12177379**. Jen J. 2002. *Neurology*. Title: "Familial horizontal gaze palsy with progressive scoliosis maps to chromosome 11q23-25."
   - "The authors identified two unrelated consanguineous families with HGPS."
   - "mapped the disease locus to a 30-cM interval on chromosome 11q23-25"

5. **15205146**. Rossi A. 2004. *AJNR*. Title: "MR imaging of brain-stem hypoplasia in horizontal gaze palsy with progressive scoliosis."
   - "MR imaging depicted brain-stem hypoplasia with absence of the facial colliculi"
   - "a butterfly configuration of the medulla"
   - "maldevelopment of dorsomedial brain-stem structures plays a crucial role in the pathogenesis of HGPPS"

6. **16772357**. Amoiridis G. 2006. *J Neurol Neurosurg Psychiatry*. Title: "Patients with horizontal gaze palsy and progressive scoliosis due to ROBO3 E319K mutation have both uncrossed and crossed..."
   - "To study two patients with HGPPS homozygotic for the ROBO3 E319K mutation"
   - "Motor evoked potentials in both patients showed uncrossed corticospinal tracts for the extremities"
   - "Both patients performed normally on manual dexterity, complex sensory and visuospatial functions"

7. **12177390**. Pieh C. 2002. *Neurology* 59:462-3. Title: "Brainstem hypoplasia in familial horizontal gaze palsy and scoliosis." No abstract in the record.

8. **21510772**. Abu-Amero KK. 2011. *Ophthalmic Genet*. Title: "Horizontal gaze palsy and progressive scoliosis without ROBO3 mutations."
   - "complete sequencing of ROBO3 twice in both forward and reverse directions did not reveal any mutations"
   - "clinical and neuroimaging characteristics considered pathognomonic of HGPPS and yet did not have ROBO3 mutations"

9. **32373565**. Bouchoucha S. 2020. *Front Pediatr*. Title: "Clinical and Genetic Heterogeneity in Six Tunisian Families With Horizontal Gaze Palsy With Progressive Scoliosis..."
   - "Thirteen Tunisian patients from six unrelated consanguineous families all manifesting HGPPS"
   - "Four distinct homozygous mutations were identified in ROBO3 gene." (HTML tags removed)
   - "this is the largest ever reported cohort on families with HGPPS in whom ROBO3 mutations were identified"

10. **30985235**. Rousan LA. 2019. *Ophthalmic Genet*. Title: "Horizontal gaze palsy and progressive scoliosis with two novel ROBO3 gene mutations in two Jordanian families."
    - "Two novel mutations in the ROBO3 gene were identified in two Jordanian families with six affected individuals."
    - "All six patients had the characteristic clinical and radiological findings of HGPPS."

11. **39030736**. Günbey C. 2024. *Ann Clin Transl Neurol*. Title: "Horizontal gaze palsy with progressive scoliosis: Further expanding the ROBO3 spectrum."
    - "The course of scoliosis was progressive and accompanied by kyphosis"
    - "Of the four novel variants, two of them were located in the acceptor site of the noncoding region of the gene"
    - "Structural magnetic resonance imaging (MRI) and diffusion tensor imaging (DTI) showed the absence of decussation of superior cerebellar peduncle"
    - "Intellectual disability (n = 4), hypergonadotropic hypogonadism (n = 2), hearing loss (n = 2)"

12. **28024310**. Hackenberg A. 2017. *Neuropediatrics*. Title: "Horizontal Gaze Palsy in Two Brothers with Compound Heterozygous ROBO3 Gene Mutations." No abstract in the record.

13. **27749773**. Mendes Marques NBPS. 2017. *J Neuroophthalmol*. Title: "Horizontal Gaze Palsy and Progressive Scoliosis With ROBO 3 Mutations in Patients From Cape Verde."
    - "They demonstrated typical findings on neuro-ophthalmic examination and brain magnetic resonance imaging."
    - "One patient had novel heterozymous mutations of the ROB0 3 gene." (source typos reproduced)

**Summary-derived records (not verbatim; titles and metadata come from the summary and should be checked against PubMed):**

Between offsets 39,792 and 139,792 [summary]:
- 18829051, Abu-Amero KK, 2009, *J Neurol Sci*: "Five new consanguineous families with horizontal gaze palsy and progressive scoliosis and novel ROBO3 mutations."
- 15036053, MacDonald DB, 2004, *Clin Neurophysiol*: intraoperative neurophysiology in one patient, with a reevaluated MRI showing a ventral midline medullary cleft.
- 21850172, Volk AE, 2011, *Mol Vision*: "Horizontal gaze palsy with progressive scoliosis: three novel ROBO3 mutations and descriptions of the phenotypes of four patients."
- 21088243, Ng AS, 2011, *Stroke*: "Ipsilateral stroke in a patient with horizontal gaze palsy with progressive scoliosis and a subcortical infarct."
- 19633821, Amouri R, 2009, *J Mol Neurosci*: "Allelic ROBO3 heterogeneity in Tunisian patients with horizontal gaze palsy with progressive scoliosis."
- 20071118, Avadhani A, 2010, *MRI*: "Diffusion tensor imaging in horizontal gaze palsy with progressive scoliosis." (DTI in a 14-year-old boy)
- 32580277, Pinero-Pinto E, 2020, *Int J Environ Res Public Health*: "Mutation in ROBO3 Gene in Patients with Horizontal Gaze Palsy with Progressive Scoliosis Syndrome: A Systematic Review."
- 16775302, dos Santos AV, 2006, *AJNR*: "MR imaging features of brain stem hypoplasia in familial horizontal gaze palsy and scoliosis."
- 19020872, Bomfim RC, 2009, *Pediatr Radiol*: "Horizontal gaze palsy with progressive scoliosis: CT and MR findings."
- 29843650, Lin CW, 2018, *BMC Neurol*: "Horizontal gaze palsy with progressive scoliosis: a case report with magnetic resonance tractography and electrophysiological study."
- 32705527, Xiu Y, 2021, *J Mol Neurosci*: "Introducing and Reviewing a Novel Mutation of ROBO3 in Horizontal Gaze Palsy with Progressive Scoliosis from a Chinese Family."
- 25885466, Yamada S, 2015, *BMC Neurol*: "Ipsilateral hemiparesis caused by putaminal hemorrhage in a patient with horizontal gaze palsy with progressive scoliosis: a case report."
- 21350292, Jain NR, 2011, *Indian J Ophthalmol*: "Synergistic convergence and split pons in horizontal gaze palsy and progressive scoliosis in two sisters."
- 490585, Riley E, 1979, *J Med Genet*: "Congenital horizontal gaze palsy and kyphoscoliosis in two brothers."
- 21592015, Abu-Amero KK, 2011, *Ophthalmic Genet*: "Horizontal gaze palsy and progressive scoliosis due to a deleterious mutation in ROBO3."
- 15728016, Mori H, 2005, *AJR*: "Partially uncrossed pyramidal tracts shown by tractography in horizontal gaze palsy and scoliosis."

Between offsets 179,584 and 240,340 [summary]:
- 24969490, Khan AO, 2014, *J AAPOS*: infantile esotropia with cross-fixation in a 10-month-old girl with ROBO3 mutations.
- 29089675, Shalini P, 2017, *Indian J Radiol Imaging*: a 60-year-old woman with brainstem hypoplasia on MRI.
- 8866284, Thomsen M, 1996, *J Pediatr Orthop B*: 39 patients with progressive scoliosis and familial congenital gaze palsy.
- 7205910, Dretakis EK, 1980, *J Med Genet*: no abstract listed.
- 30218396, Ungaro C, 2019, *Neurol Sci*: letter; no abstract listed.
- 29215389, Ungaro C, 2018, *J Neuro-Ophthalmol*: two novel compound heterozygous ROBO3 mutations in a sporadic case (comment).
- 24559884, Handor H, 2014, *Orthop Traumatol Surg Res*: first cases documented in Morocco.
- 20069218, Otaduy MC, 2009, *Arq Neuropsiquiatr*: DTI in two siblings, with absent decussation of the superior cerebellar peduncle.
- 36186627, Huang L, 2022, *Front Pediatr*: six patients from four families, with two novel compound heterozygous variants including c.1447C>T (p.R483X).
- 14984473, Lo B, 2004, *Clin Genet*: locus refined to a 9-cM region on chromosome 11q23; brainstem hypoplasia on MRI in affected sibs.
- 37330975, Yi S, 2023, *Mol Genet Genomic Med*: noncanonical splice-site and missense variants; the summary reports almost 100 HGPPS patients and 55 ROBO3 mutations reported to date.

**Unidentified:** a partial record at the start of the offset-139,792 window (citedByCount 11, 2005) has no visible PMID or title.

## URL 3: TITLE:Robo3 AND (mouse OR zebrafish OR knockout) (hitCount 39, 15 records)

**Verbatim-read records (the 8 most relevant, plus two extra):**

1. **15084255**. Sabatier C. 2004. *Cell*. Quotes as in URL 1 above: "Removal of Rig-1 results in a total failure of commissural axons to cross."
2. **18466743**. Chen Z. 2008. *Neuron*. Title: "Alternative splicing of the Robo3 axon guidance receptor governs the midline switch from attraction to repulsion."
   - "two functionally antagonistic isoforms of Robo3 with distinct carboxy termini arising from alternative splicing"
   - "Robo3.2 becomes expressed on the postcrossing portion and blocks midline recrossing, favoring Slit repulsion."
3. **15233918**. Marillat V. 2004. *Neuron*. Title: "The slit receptor Rig-1/Robo3 controls midline crossing by hindbrain precerebellar neurons and axons."
   - "most precerebellar nuclei do not develop normally in Rig-1-deficient mice, as they fail to cross the midline"
   - "project ipsilaterally in Rig-1 mutant mice"
4. **25433640**. Zelina P. 2014. *Neuron*. Quotes as in URL 1 above.
5. **26586761**. Jaworski A. 2015. *Science*. Title: "Operational redundancy in axon guidance through the multifunctional receptor Robo3 and its ligand NELL2."
   - "a secreted Robo3 ligand, neural epidermal growth factor-like-like 2 (NELL2)"
   - "establish Robo3 as a multifunctional regulator of pathfinding"

**Summary-derived records (not verbatim; I could not check the excerpts against the source):**
- 19496826, Burgess HA, 2009, *Genes Brain Behav*: "Unidirectional startle responses and disrupted left-right co-ordination of motor behaviors in robo3 mutant zebrafish." Summary says Mauthner axons fail to cross the midline in robo3 mutant zebrafish.
- 11943815, Godenschwege TA, 2002, *J Neurosci*: Drosophila giant fiber system, Robo/Robo2/Robo3 roles in dendritic guidance.
- 20696379, Kuwako K, 2010, *Neuron*: Musashi1 controls Robo3 protein (not mRNA) in precerebellar neurons.
- 16226035, Camurri L, 2005, *Mol Cell Neurosci*: two Robo3 isoforms differing by 26 amino acids at the N-terminus.
- 28033646, Friocourt F, 2017, *Dev Neurobiol*: review of Robo3 in commissural systems.
- 16525029, Chan WM, 2006: already listed in URL 2 above.
- 32198364, Pak JS, 2020, *Nat Commun*: NELL2-Robo3 complex structure.
- 26070964, Han S, 2015, *Cancer Lett*: ROBO3 promotes pancreatic carcinoma growth and metastasis (not mouse/zebrafish phenotype).
- 19366869, Barber M, 2009, *Cereb Cortex*: Robo3 in cortical interneuron development; summary reports a marked reduction in cortical interneuron numbers.
- 22219284, Wong GK, 2012, *J Neurosci*: Slit1b-Robo3 and N-cadherin regulate apical retraction of zebrafish retinal ganglion cells.

The summary has no PMID or title for the record that begins at the end of the verbatim text. It matches 26586761, which I already read verbatim.

No file paths or other artifacts were created.

# ROBO3-Related Horizontal Gaze Palsy with Progressive Scoliosis (HGPPS1): Research Report

**Scope.** This report covers the disease identified by MONDO:0020790 and OMIM:607313. The causal gene is **ROBO3** (roundabout guidance receptor 3), which is required for axons to cross the midline of the hindbrain. The report does not cover similar phenotypes without a ROBO3 variant (see §10).

**Limitations of this run.**
- PubMed itself blocked automated access. Abstracts and PMIDs were taken from the Europe PMC REST API instead.
- Quotes marked "(verbatim)" were checked against the API text. Items marked "(title/summary only)" were not checked against the full abstract.
- I could not query OMIM, Orphanet, ClinVar, gnomAD, HPO, MGI or ClinicalTrials.gov directly.
- Ontology terms below are given as **labels only**. I did not retrieve their numeric IDs, so they must be mapped before going into the knowledge base.

---

## 1. Disease Information

**Overview.** HGPPS is a rare autosomal recessive brainstem malformation caused by biallelic ROBO3 variants. It combines:
- congenital absence of horizontal conjugate eye movements, with vertical gaze preserved;
- progressive scoliosis starting in childhood;
- hindbrain hypoplasia with a characteristic MRI appearance;
- motor and sensory long tracts that do not cross the midline (uncrossed).

The landmark paper is Jen et al., *Science* 2004 (PMID 15105459): "In patients affected with HGPPS, we identified mutations in the ROBO3 gene… The motor and sensory projections appeared uncrossed in patients with horizontal gaze palsy… unlike other Robo proteins, ROBO3 is required for hindbrain axon midline crossing" (verbatim).

**Identifiers**

| Resource | ID | Status |
|---|---|---|
| MONDO | MONDO:0020790 | given |
| OMIM (phenotype) | 607313 | given; MedlinePlus links to it ([MedlinePlus](https://medlineplus.gov/genetics/condition/horizontal-gaze-palsy-with-progressive-scoliosis)) |
| Orphanet, ICD-10/ICD-11, MeSH | not retrieved | a search for ORPHA/ICD codes returned no confirming page |

**Synonyms**
- HGPPS; HGPPS1; "gaze palsy, familial horizontal, with progressive scoliosis, 1" (given).
- "Familial infantile scoliosis associated with bilateral paralysis of conjugate gaze" ([MedlinePlus](https://medlineplus.gov/genetics/condition/horizontal-gaze-palsy-with-progressive-scoliosis)).
- "HGPS" is used in Jen 2002 (PMID 12177379).

**Source of the data.** Everything below comes from published case reports and small family series. There are no EHR cohorts or registries.

## 2. Etiology

**Cause.**
- The cause is entirely genetic: biallelic germline ROBO3 loss-of-function, either homozygous or compound heterozygous.
- The locus was first mapped to "a 30-cM interval on chromosome 11q23-25" in "two unrelated consanguineous families" (Jen 2002, PMID 12177379, verbatim).
- Lo et al. narrowed it to a 9-cM region on 11q23 (PMID 14984473, title/summary only).

**Genetic risk factors**
- Parental consanguinity is the main risk factor. Most families reported are consanguineous: Saudi families (Abu-Amero 2009, PMID 18829051), Tunisian families (PMID 19633821, PMID 32373565) and Jordanian families (PMID 30985235).
- The disease also occurs in children of unrelated parents through compound heterozygosity: "two sporadic HGPPS children of non-consanguineous parents who harbour compound heterozygous mutations in ROBO3" (Chan 2006, PMID 16525029, verbatim).

**Environmental risk factors.** None are known. None would be expected for a Mendelian neurodevelopmental malformation.

**Protective factors.** None are reported. Heterozygous carriers are unaffected: "Heterozygotes were unaffected" (Bosley 2005, PMID 15824346, verbatim).

**Gene–environment interactions.** None are described.

## 3. Phenotypes

| Phenotype (suggested HPO label) | Type | Onset | Severity / progression | Frequency | Evidence |
|---|---|---|---|---|---|
| Horizontal supranuclear gaze palsy / absent horizontal conjugate gaze; vertical gaze preserved | Clinical sign | Congenital | Usually severe and stationary | Defining feature (~100%) | PMID 15105459, 15824346 |
| Progressive scoliosis (often thoracolumbar), sometimes with kyphosis ("Kyphoscoliosis") | Physical | Early childhood; may be visible by age 2 ([Arizona ocular genetics](https://disorders.eyes.arizona.edu/category/genes/robo3)) | Progressive, often needs surgery | ~100%: "All patients developed progressive scoliosis during early childhood" (PMID 15824346, verbatim) | PMID 15824346, 39030736 |
| Pontine hypoplasia; hypoplasia of the cerebellar peduncles | Imaging | Congenital | Stable | "All appropriately studied patients had hypoplasia of the pons and cerebellar peduncles" (PMID 15824346, verbatim) | PMID 15824346, 15205146 |
| Absent facial colliculi; butterfly-shaped medulla; dorsal pontine midline cleft ("split pons") | Imaging | Congenital | Stable | Very frequent | PMID 15205146, 21350292 |
| Uncrossed corticospinal tracts (ipsilateral motor control) | Electrophysiology / DTI | Congenital | Stable; usually no clinical symptom | Frequent where tested | PMID 16772357, 18214457, 15728016 |
| Absent decussation of the superior cerebellar peduncle | Imaging (DTI) | Congenital | Stable | Reported in several series | PMID 20069218, 39030736 |
| Convergence on attempted lateral gaze (synergistic convergence); esotropia/exotropia; cross-fixation; nystagmus | Clinical sign | Infancy | Variable | Common | PMID 21350292, 24969490 |
| Compensatory head turning | Behavioral | Infancy | Masks the palsy | Common | [Arizona](https://disorders.eyes.arizona.edu/category/genes/robo3) |
| Intellectual disability | Neurodevelopmental | Childhood | Variable; usually **absent** | Uncommon; 4 patients in the Günbey 2024 series, against "normal" cognition in Amoiridis 2006 | PMID 39030736, 16772357 |
| Hypergonadotropic hypogonadism; hearing loss | Endocrine; sensory | — | — | Each 2 patients in one series. Whether these are disease features or co-occurring conditions is uncertain. | PMID 39030736 |
| Stroke or hemorrhage causing **ipsilateral** hemiparesis | Complication | Adulthood | — | Rare case reports | PMID 21088243, 25885466 |

Key quotes:
- Günbey 2024 (PMID 39030736, verbatim): "The course of scoliosis was progressive and accompanied by kyphosis"; "Intellectual disability (n = 4), hypergonadotropic hypogonadism (n = 2), hearing loss (n = 2)".
- Amoiridis 2006 (PMID 16772357, verbatim): "Both patients performed normally on manual dexterity, complex sensory and visuospatial functions."

**Quality of life.** No EQ-5D, SF-36 or disease-specific quality-of-life data were found. The main burdens are spinal deformity and surgery, and head-turning in place of eye movements.

## 4. Genetic / Molecular Information

**Gene.**
- ROBO3 lies at 11q23–q25 (PMID 12177379).
- It is a divergent member of the Robo family of immunoglobulin-superfamily axon guidance receptors.
- The HGNC ID, NCBI Gene ID and UniProt accession were not retrieved here and should be looked up.

**Variant spectrum.**
- Reported variants include missense, nonsense, frameshift and splice-site changes, plus noncanonical splice variants.
- Examples:
  - E319K, homozygous (PMID 16772357).
  - c.1447C>T (p.R483X), compound heterozygous (Huang 2022, PMID 36186627; title/summary only).
  - Noncanonical splice-site and missense variants (Yi 2023, PMID 37330975; summary only).
  - Günbey 2024 (PMID 39030736, verbatim): "Of the four novel variants, two of them were located in the acceptor site of the noncoding region of the gene".
- Running counts of reported variants differ by source:
  - 39 variants (Bouchoucha 2020, PMID 32373565, per [Frontiers](https://www.frontiersin.org/article/10.3389/fped.2020.00172/full)).
  - About 55 mutations in roughly 100 patients (Yi 2023, summary only).
  - 61 mutations (a later paper found by search, [PMC11076070](https://pmc.ncbi.nlm.nih.gov/articles/PMC11076070)).
- A systematic review is Pinero-Pinto 2020 (PMID 32580277).

**Other variant details**
- **ACMG classification and gnomAD frequencies:** not retrieved. ClinVar and gnomAD were not accessible.
- **Origin:** germline in every case.
- **Functional consequence:** loss of function. MedlinePlus describes the result as a nonfunctional protein ([MedlinePlus ROBO3](https://medlineplus.gov/genetics/gene/robo3)). Supporting evidence:
  - The *Robo3*-null mouse has the same phenotype: commissural axons fail to cross (PMID 15084255).
  - Heterozygous carriers are unaffected (PMID 15824346).

**Genetic heterogeneity.** Some patients with the typical clinical and MRI picture have no ROBO3 variant: "complete sequencing of ROBO3… did not reveal any mutations" in patients with "clinical and neuroimaging characteristics considered pathognomonic of HGPPS" (Abu-Amero 2011, PMID 21510772, verbatim). This points to other loci or variants that sequencing missed, such as deep intronic or structural variants.

**Modifier genes, epigenetics, chromosomal abnormalities.** None reported.

## 5. Environmental Information

Not applicable. No environmental, lifestyle or infectious factors are known.

## 6. Mechanism / Pathophysiology

**Causal chain**

1. Biallelic loss-of-function ROBO3 variants lead to an absent or nonfunctional ROBO3 receptor in commissural neurons of the embryonic hindbrain and spinal cord. *(Human genetics, PMID 15105459.)*
2. Loss of ROBO3.1 removes the brake on Slit–Robo1/2 repulsion. Before crossing, commissural growth cones therefore become prematurely sensitive to midline Slit. *(Mouse: "Rig-1 functions to repress Slit responsiveness similarly to Commissureless (Comm) in Drosophila," PMID 15084255, verbatim.)*
3. In parallel, loss of ROBO3 removes Netrin-1/DCC-dependent attraction toward the floor plate. *(Mouse: "Netrin-1 selectively triggers phosphorylation of mammalian Robo3 via Src kinases," PMID 25433640, verbatim.)* Loss of ROBO3 also removes its role as a receptor for the repellent NELL2 *(PMID 26586761)*.
4. Steps 2 and 3 together cause commissural axons to fail to cross the midline. *(Mouse: "Removal of Rig-1 results in a total failure of commissural axons to cross," PMID 15084255, verbatim.)* Neurons whose cell bodies normally migrate across the midline, such as precerebellar neurons, also fail to cross *(PMID 15233918)*.
5. The failure of crossing and migration results in a hypoplastic, malformed dorsomedial hindbrain: small pons, absent facial colliculi, butterfly medulla and a midline cleft. *(Human imaging, PMID 15205146: "maldevelopment of dorsomedial brain-stem structures plays a crucial role in the pathogenesis of HGPPS," verbatim.)* That this hypoplasia comes from the missing crossing axons and neurons is inferred.

From step 5 the mechanism branches into three manifestations:

- **5a. Gaze palsy.** Failure of crossing in the horizontal gaze circuit, between the abducens nucleus and the contralateral medial longitudinal fasciculus and oculomotor nucleus, leads to loss of horizontal conjugate gaze.
  - Mouse evidence: deleting Robo3 in rhombomeres 3 and 5 produces "abnormal lateral eye movements" (PMID 20231872, verbatim).
  - Which exact circuit element is responsible in humans is inferred.
- **5b. Uncrossed tracts.** Failure of corticospinal, medial lemniscal and superior cerebellar peduncle decussation leads to ipsilateral motor and sensory control. This is demonstrated in humans by motor evoked potentials, fMRI and DTI (PMID 16772357, 18214457). It is usually silent, but becomes visible as ipsilateral hemiparesis after stroke (PMID 21088243).
- **5c. Scoliosis.** The scoliosis presumably results from abnormal crossed brainstem or spinal sensorimotor (for example, vestibulospinal or reticulospinal) control of the axial muscles. **This step is unproven:** MedlinePlus states the cause of the scoliosis is unclear ([MedlinePlus](https://medlineplus.gov/download/genetics/condition/horizontal-gaze-palsy-with-progressive-scoliosis.pdf)).

**Molecular pathways**
- Slit–Robo signaling.
- Netrin-1/DCC signaling through Src-family kinases.
- NELL2–Robo3 signaling.
- Robo3 alternative splicing: "Robo3.2 becomes expressed on the postcrossing portion and blocks midline recrossing" (Chen 2008, PMID 18466743, verbatim).
- Musashi1 regulates Robo3 protein levels (PMID 20696379, summary only).

**Suggested GO process labels:** axon midline choice point recognition; commissural neuron axon guidance; negative regulation of Slit-Robo signaling (inferred); netrin-activated signaling pathway; neuron migration; hindbrain development.

**Suggested CL labels:** commissural neuron; precerebellar neuron (inferior olivary neuron); motor neuron (abducens); upper motor neuron (corticospinal neuron).

**Not applicable or no data:** metabolic changes, immune involvement, tissue-damage mechanisms, epigenetics and omics profiling (no human omics datasets were found).

## 7. Anatomical Structures Affected

**Primary.**
- Hindbrain: pons, medulla oblongata, superior and middle cerebellar peduncles.
- Facial colliculus and the region of the abducens nucleus.
- Medial longitudinal fasciculus.
- Corticospinal tract decussation (pyramidal decussation).

**Secondary.**
- Vertebral column: thoracolumbar scoliosis and kyphosis.
- Extraocular muscles: functional involvement only.

**Body systems.** Nervous, musculoskeletal and visual.

**Suggested UBERON labels:** pons; medulla oblongata; facial colliculus; abducens nucleus; medial longitudinal fasciculus; pyramidal decussation; superior cerebellar peduncle; vertebral column.

**Subcellular (suggested GO cellular component labels):** growth cone; axon; plasma membrane (ROBO3 is a transmembrane receptor).

**Laterality.** Bilateral and symmetric. The tracts that are normally crossed project ipsilaterally on both sides.

## 8. Temporal Development

- **Onset.**
  - Gaze palsy is congenital.
  - Scoliosis starts in early childhood and is progressive (PMID 15824346).
  - "In most cases, horizontal gaze palsy precedes scoliosis" (review, [PMC6844527](https://pmc.ncbi.nlm.nih.gov/articles/PMC6844527)).
  - Some patients are recognized only in adulthood; one woman was diagnosed at age 60 (PMID 29089675, summary only).
- **Course.**
  - The brainstem malformation is static and lifelong.
  - The scoliosis progresses through growth, often needing fusion (6 of 11 patients in one series; [search summary](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC5875171/)).
- **Remission.** None.
- **Critical period.** Embryonic axon guidance in the first trimester. For treatment, the critical window is the period of spinal growth, when scoliosis surveillance and intervention matter.

## 9. Inheritance and Population

- **Inheritance:** autosomal recessive (PMID 15824346, 16525029).
- **Penetrance:** appears complete for biallelic variants. Heterozygotes are unaffected.
- **Expressivity:** the core features are consistent. Cognition and additional features vary (PMID 39030736).
- **Anticipation and mosaicism:** none reported.
- **Prevalence:** unknown. "Data on incidence and prevalence … are limited" (review summary). Roughly 100 published patients (PMID 37330975, summary only).
- **Populations reported:**
  - Saudi Arabia (PMID 18829051, 21592015)
  - Tunisia: 13 patients from 6 families, "the largest ever reported cohort" (PMID 32373565, verbatim)
  - Jordan (PMID 30985235)
  - Turkey (PMID 39030736)
  - Morocco (PMID 24559884)
  - Cape Verde (PMID 27749773)
  - China (PMID 32705527, 36186627)
  - Europe (PMID 21850172, 28024310)
  - India (PMID 21350292)
- **Founder effects:** recurrent alleles within the Tunisian population are suggested by Amouri 2009 (PMID 19633821), whose title reports "allelic heterogeneity". No confirmed founder allele was retrieved.
- **Consanguinity:** most families are consanguineous.
- **Carrier frequency and sex ratio:** no data. Both sexes are affected, as expected for autosomal recessive inheritance.

## 10. Diagnostics

**MRI (diagnostic hallmark).** "MR imaging depicted brain-stem hypoplasia with absence of the facial colliculi… a butterfly configuration of the medulla" (Rossi 2004, PMID 15205146, verbatim). Other findings are a split pons (dorsal pontine cleft) and a ventral medullary cleft (PMID 15036053).

**DTI tractography.** Shows absent decussation of the corticospinal tracts and superior cerebellar peduncles (PMID 18214457, 20069218, 36186627, 39030736). Haller 2008 (PMID 18214457, verbatim): "DTI tractography revealed ipsilateral ascending and descending connectivity in the brainstem".

**Electrophysiology.**
- Transcranial magnetic stimulation motor evoked potentials show ipsilateral corticospinal responses (PMID 16772357).
- Somatosensory evoked potentials show ipsilateral projections (PMID 15105459).
- Intraoperative neuromonitoring during scoliosis surgery has to be interpreted with these ipsilateral pathways in mind (PMID 15036053).

**Other tests.** Spine radiographs to monitor the scoliosis. Eye movement examination with an orthoptic assessment.

**Genetic testing.**
- First line is ROBO3 sequencing, or exome/genome sequencing, which can also detect noncanonical splice variants (PMID 37330975, 39030736).
- RNA studies can be used to confirm splice variants.
- If only one variant is found, test for deletions or duplications (CNV analysis).
- Karyotype, FISH, mitochondrial DNA and repeat-expansion testing are not indicated.

**Diagnostic criteria.** No formal criteria exist. In practice the diagnosis rests on congenital horizontal gaze palsy, progressive scoliosis, the typical MRI and DTI picture, and biallelic ROBO3 variants.

**Differential diagnosis**
- **Möbius syndrome:** adds facial palsy.
- **Duane syndrome / CCDDs:** retraction on attempted gaze; normal brainstem crossing.
- **Congenital ocular motor apraxia / Joubert syndrome:** molar tooth sign on MRI.
- **Isolated horizontal gaze palsy, or HGPPS-like disease without ROBO3 variants** (PMID 21510772).
- **Idiopathic infantile esotropia with cross-fixation:** an early presentation can mimic it (PMID 24969490).

**Screening.** Not applicable to the general population. Carrier testing and cascade testing are possible in known families.

## 11. Outcome / Prognosis

- **Survival:** life expectancy is presumed normal, with adults described into their 60s (PMID 29089675). No mortality data exist.
- **Main morbidity:** progressive scoliosis, which can cause pain and restrictive lung disease if untreated (an inference), and needs surgery.
- **Vision:** vision is generally functional because of head turning. Strabismus is common.
- **Cognition:** usually normal (PMID 16772357). Intellectual disability occurs in a subset (PMID 39030736).
- **Complication:** stroke or hemorrhage produces hemiparesis on the **same** side as the lesion, which matters for clinical localization (PMID 21088243, 25885466).
- **Prognostic biomarkers and quality-of-life data:** none.

## 12. Treatment

There is no disease-modifying treatment, and no relevant trials were found.

| Intervention | Suggested NCIT label | Notes / evidence |
|---|---|---|
| Scoliosis surveillance and bracing | Orthotic device; brace | For early, moderate curves; little data |
| Posterior spinal fusion with instrumentation | Spinal fusion | Often needed; small series (e.g., 6/11 operated; [PMC5875171](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC5875171/)). Neuromonitoring must account for **ipsilateral** motor evoked potentials (PMID 15036053). |
| Strabismus surgery and orthoptic management | Strabismus surgery | For esotropia or exotropia and cross-fixation (PMID 24969490) |
| Physical therapy | Physical therapy | Supportive ([Arizona](https://disorders.eyes.arizona.edu/category/genes/robo3)) |

**Not applicable or no data:** pharmacotherapy, pharmacogenomics, gene therapy, cell therapy and RNA-based therapies. Postnatal axon guidance cannot be corrected.

## 13. Prevention

- **Primary prevention:** genetic counseling, with a 25% recurrence risk for carrier parents. Carrier testing for relatives, particularly in consanguineous families. Prenatal or preimplantation testing once the familial variants are known.
- **Secondary prevention:** early recognition from infantile gaze palsy or head turning, then MRI and genetic testing.
- **Tertiary prevention:** serial spine monitoring to time surgery; awareness of ipsilateral motor pathways during surgery and stroke work-up.
- **Not applicable:** vaccines, prophylaxis and environmental measures.

## 14. Other Species / Natural Disease

- No naturally occurring animal disease was found. OMIA was not checked.
- Robo3 orthologs:
  - Mouse *Robo3* (Rig-1).
  - Zebrafish *robo3*, whose mutant is *twitch twice*.
  - In *Drosophila*, robo3 is a paralog with a different, lateral-positioning role (PMID 11943815, summary only).
- The function of Robo3 has changed during vertebrate evolution. Mammalian, but not non-mammalian, Robo3 mediates Netrin-1 attraction: "attraction can be restored in Robo3(-/-) mice by expression of mammalian, but not nonmammalian, Robo3" (PMID 25433640, verbatim).
- NCBI Taxon and Gene IDs were not retrieved.

## 15. Model Organisms

| Model | Type | Phenotype vs. human | Evidence |
|---|---|---|---|
| *Robo3*/Rig-1 null mouse | Knockout | All commissural axons fail to cross in the hindbrain and spinal cord. Precerebellar neurons fail to cross, and inferior olive axons project ipsilaterally. Neonates die, so adult behavior and scoliosis cannot be assessed. | PMID 15084255, 15233918 |
| Conditional *Robo3* mice (e.g., Krox20::cre, Ptf1a::cre) | Conditional knockout | "mice with severely reduced commissures in rhombomeres 5 and 3 have abnormal lateral eye movements" (verbatim). Proposed as HGPPS models. Scoliosis not reported. | PMID 20231872 |
| Robo3.1/3.2 isoform analyses | Mouse genetics / in vitro | Establish the switch from attraction to repulsion at the midline | PMID 18466743 |
| Zebrafish *twitch twice* (robo3) | Forward-genetic mutant | Mauthner axons do not cross, giving a one-directional startle response. Horizontal eye movement defects with normal visual acuity. | PMID 19496826 ([PMC2752477](https://pmc.ncbi.nlm.nih.gov/articles/PMC2752477)) |

**Limitations of the models.**
- No model has been shown to reproduce the progressive scoliosis.
- The null mouse dies at birth.
- Zebrafish Robo3 differs in its Netrin signaling (PMID 25433640).

**Resources:** MGI, ZFIN and IMSR (not queried here).

---

### Key references (PMIDs)

- **Gene and mechanism:** 15105459 (Jen 2004, *Science*); 12177379 (Jen 2002); 15084255 (Sabatier 2004, *Cell*); 15233918 (Marillat 2004); 18466743 (Chen 2008); 25433640 (Zelina 2014); 26586761 (Jaworski 2015); 20231872 (Renier 2010).
- **Clinical, imaging and electrophysiology:** 15824346 (Bosley 2005); 16525029 (Chan 2006); 16772357 (Amoiridis 2006); 18214457 (Haller 2008); 15205146 (Rossi 2004).
- **Heterogeneity and cohorts:** 21510772 (Abu-Amero 2011); 32373565 (Bouchoucha 2020); 30985235 (Rousan 2019); 39030736 (Günbey 2024); 32580277 (systematic review 2020).
- **Zebrafish model:** 19496826 (Burgess 2009).

Web sources: [MedlinePlus condition page](https://medlineplus.gov/genetics/condition/horizontal-gaze-palsy-with-progressive-scoliosis) · [MedlinePlus ROBO3](https://medlineplus.gov/genetics/gene/robo3) · [Univ. Arizona ocular genetics](https://disorders.eyes.arizona.edu/category/genes/robo3) · [Frontiers Pediatr 2020](https://www.frontiersin.org/article/10.3389/fped.2020.00172/full) · [Frontiers Pediatr 2022](https://www.frontiersin.org/articles/10.3389/fped.2022.949565) · [PMC5875171](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC5875171/) · [PMC6844527](https://pmc.ncbi.nlm.nih.gov/articles/PMC6844527) · [PMC11076070](https://pmc.ncbi.nlm.nih.gov/articles/PMC11076070) · [PMC2752477](https://pmc.ncbi.nlm.nih.gov/articles/PMC2752477)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 42 |
| Resolved | 38 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 4 |
| Quoted claims checked | 11 |
| Quoted claims found in source | 10 |
| Quoted claims **not** found in source | 1 |
| Quoted claims with nothing to check against | 1 |
| References weighed for topical relevance | 38 |
| On topic | 32 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:15205146` *(abstract only)*: "MR imaging depicted brain-stem hypoplasia with absence of the facial colliculi… a butterfly configuration of the medulla"
  - closest text in source: "MR imaging depicted brain-stem hypoplasia with absence of the facial colliculi, presence of a deep midline pontine cleft (split pons sign), and a butterfly configuration of the medulla"

### Quotes that could not be checked

There was no text to compare these against, so they are neither confirmed nor contradicted:

- `PMC:PMC6844527`: "In most cases, horizontal gaze palsy precedes scoliosis"
  - The PMC ID service was unreachable, so the quote was not checked

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 2 |
| Resolved | 1 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Terms whose name was checked | 1 |
| Terms named correctly | 0 |
| Terms named as a **different** term | 1 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MONDO:0020790` (2 mentions) - the report calls it "MONDO"; MONDO calls it **gaze palsy, familial horizontal, with progressive scoliosis 1**

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `OMIM`.