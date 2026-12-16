---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-04T14:02:00.088976'
end_time: '2026-12-04T14:08:14.777292'
duration_seconds: 374.69
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Familial Pseudohyperkalemia 2
  mondo_id: MONDO:0012204
  category: Mendelian
  causal_genes: ABCB6
  omim_id: OMIM:609153
  synonyms: PSHK2; pseudohyperkalemia, familial, 2, due to red cell leak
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
  web_search_requests: 7
  num_turns: 15
  total_cost_usd: 1.083855655
  session_id: ec2f6cff-e73d-4ee5-8c00-b48c8d350241
  stop_reason: end_turn
  permission_denials: 3
  denied_tools:
  - Bash
  tool_calls: 33
  retrieval_calls: 30
  assistant_text_blocks: 3
citation_count: 9
reference_validation:
  total_references: 50
  verified: 49
  not_found: 1
  unverifiable: 0
  confabulation_rate: 0.02
  quotes_checked: 8
  quotes_valid: 8
  relevance_assessed: 49
  on_topic: 21
  off_topic: 1
  off_topic_references:
  - PMID:37113641
  unresolved_references:
  - DOI:10.1038/ng.1069
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 15
  verified: 12
  not_found: 0
  obsolete: 0
  unverifiable: 3
  confabulation_rate: 0.0
  labels_checked: 2
  labels_matching: 0
  labels_mismatched: 2
  mislabelled_terms:
  - term_id: MONDO:0012204
    reported_labels:
    - MONDO
    ontology_label: familial pseudohyperkalemia
  - term_id: HP:0005518
    reported_labels:
    - not verified
    ontology_label: Increased mean corpuscular volume
  unresolvable_prefixes:
  - ORPHA
  - MGI
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Familial Pseudohyperkalemia 2
- **MONDO ID:** MONDO:0012204 (if available)
- **Causal gene(s):** ABCB6
- **OMIM:** OMIM:609153
- **Synonyms:** PSHK2; pseudohyperkalemia, familial, 2, due to red cell leak
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Familial Pseudohyperkalemia 2** covering all of the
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

Still researching: I have the key papers on ABCB6 and familial pseudohyperkalemia, and I'm now pulling PubMed IDs and abstract quotes.

## Report

**Fetch status:** The 14-PMID batch and the Helias query both timed out ("No data for 30s") on the first try. I retried each once and both succeeded. The Abcb6 knockout and microphthalmia searches were fetched once each. All Europe PMC content is from a non-preapproved source, so quotes are kept under 125 characters and most facts are paraphrased. Where a record came from the model-extracted summary rather than verbatim page text, it is marked "(summary)" and is unverified.

### 1. The 14 requested PMIDs (hitCount 14)

Verbatim records:

- **42528144** (Meli 2026, Transfusion 66(10):1974-1982; DOI 10.1111/trf.70357). Ten FP and 20 non-FP donors. Units were washed on day 2 or day 14. Non-washed FP units had higher supernatant K than non-FP through day 28 (p < .001). Early washing left FP units higher on days 3 and 16. Late washing matched controls by day 28. No other parameters differed, and no hematological indices are reported.
- **41665094** (Rodney 2026, Ann Clin Biochem 63(5):448-453; DOI 10.1177/00045632261417119). A 47-year-old woman with highest K 8.9 mmol/L (reference 3.5-5.2). Whole-blood K rose with time and temperature. Heterozygous c.1123 C>T, p.(Arg375Trp) in ABCB6. No ECG changes. Quote: "This is an autosomal dominant condition" (inheritance).
- **39557842** (Baril 2024, Nat Commun 15:9885; DOI 10.1038/s41467-024-53663-x). Cryo-EM at 2.93 Å. The L356P mutant abolishes function. Zebrafish Abcb6 knockdown reduces hair-cell numbers. Quote: "Abcb6 knockout mice exhibit an increased auditory brainstem response threshold". This is inner-ear work, not erythrocyte work.
- **38896354** (Takaki 2025, CEN Case Rep 14(1):34-38; DOI 10.1007/s13730-024-00902-1). A seasonal pattern of serum K at a clinic. Hyperkalemia reproduced only when samples were stored at 4 °C or 20 °C for 4-8 h, not at 37 °C. No variant is named in the abstract.
- **36907981** (Kuwano 2023, CEN Case Rep 12(4):397-401; DOI 10.1007/s13730-023-00781-y). Two suspected cases with severe hyperkalemia at primary clinics that was normal on tertiary retesting. Reproducing the clinic's storage conditions reproduced the hyperkalemia. The keywords mention an ABCB6 mutation, but no genotype is given in the abstract.

Summary-based records (unverified):

- **36285891** (Meli 2022, Transfusion 62(12):2587-2595; DOI 10.1111/trf.17159). Eight FP and 16 non-FP donors. Early irradiation brought FP potassium leak to control levels.
- **35443567** (Rosato 2022, Haematologica 107(9):2280-2284; DOI 10.3324/haematol.2022.280799). No abstract text was returned, so only the title is known.
- **34312373** (Song 2021, Cell Discov 7:55; DOI 10.1038/s41421-021-00284-z). Cryo-EM structures of apo (3.6 Å) and ATP-bound (3.5 Å) ABCB6 with an proposed "ATP-switch" model. No mutations or patient data.
- **30271928** (Egan 2018, Commun Biol 1:45; DOI 10.1038/s42003-018-0046-2). Lan-null red cells were resistant to *P. falciparum* invasion. *P. knowlesi* invasion was unaffected.
- **29713289** (Flatt & Bruce 2018, Front Physiol 9:367; DOI 10.3389/fphys.2018.00367). Review of temperature-dependent cation leak in stomatocytosis. It places ABCB6 mutations under FP and other genes under other stomatocytic phenotypes.
- **29192381** (Boswell-Casteel 2017, AAPS J 20:8; DOI 10.1208/s12248-017-0165-6). Review of ABCB6 as a porphyrin transporter.
- **27507172** (Nat Commun 2016; DOI 10.1038/ncomms12353). "The severity of hereditary porphyria is modulated by the porphyrin exporter and Lan antigen ABCB6." Severely affected porphyria patients carried ABCB6 variants, most poorly expressed or impaired. Homozygous Abcb6 disruption in Fech(m1Pas) mice increased porphyrin and caused liver injury.
- **25360778** (Koszarska 2014, PLoS One 9(10):e111590; DOI 10.1371/journal.pone.0111590). Flow cytometry in 47 healthy people. New variants IVS9+1G>A, R192Q and G588S. Genotyping of 235 and 1,039 volunteers showed a high frequency of Lan-associated mutations.
- **24224009** (Cui 2013, PLoS One 8(11):e79808; DOI 10.1371/journal.pone.0079808). Dyschromatosis universalis hereditaria, not red-cell disease. The family carried c.1663C>A (p.Gln555Lys), and the HLOD was 4.68 on 2q35-q37.2. Not found in 455 controls.

Not covered by the fetched text: stomatocytes, hemolysis indices, MCV, and temperature dependence beyond what the records above state.

### 2. (a) "ABCB6" AND "Lan" AND "Nature Genetics" AND Helias (hitCount 2)

- **PMID 22246506**, Helias V et al., Nat Genet 44(2):170-173, 2012. DOI 10.1038/ng.1069. Title: "ABCB6 is dispensable for erythropoiesis and specifies the new blood group system Langereis."
  - Verbatim fragments: "identified 10 different ABCB6 null mutations" and "do not suffer any clinical consequences."
  - Facts: ABCB6 is the genetic basis of the Lan antigen. Targeted sequencing of 12 unrelated Lan-negative people found 10 null mutations, the first deficient alleles described for this transporter. Lan-negative people had no clinical consequences, though the authors note a possible drug-dosing concern.
- Also returned: **PMID 22246505** (Saison 2012, Nat Genet 44:174-177), which covers ABCG2 (Junior blood group), not ABCB6.

### 3. (b) Abcb6 knockout mice, erythrocyte

Ulrich 2012 and Chavan were not found in any text I could read. The broad queries (hitCount 55, 191, 296) returned mostly unrelated work. The model summaries of the cut-off portions listed PMIDs I could not confirm in verbatim text, so I have not used them.

- **PMID 34724702**, Farrell et al., Blood Adv 6(3):760-766, 2022. DOI 10.1182/bloodadvances.2021005484. Title: "ABCB6 polymorphisms are not overly represented in patients with porphyria." Verbatim fragment: "homozygous knockout animals do not have a discrete phenotype." Also notes that ABCB6 genotype did not correlate with porphyria severity.
- **PMID 39557842** (see item 1): knockout mice show a hearing phenotype, not an erythrocyte one.

### 4. (c) ABCB6 AND (microphthalmia OR coloboma) (hitCount 101)

- **PMID 42667103**, Nishina et al., Ophthalmol Sci 6(10):101339, 2026. DOI 10.1016/j.xops.2026.101339. Title: "Molecular and Clinical Analyses of 111 Patients with Bilateral Anterior-Segment Dysgenesis/Aniridia and Microphthalmia/Anophthalmia."
  - Facts: Japanese cohort of 111 patients. Diagnostic yield was 50.0% for ASD/aniridia and 37.5% for MA/AN. ABCB6, BMP4 and OTX2 variants in MA/AN were mostly inherited from parents with no or different ocular phenotypes. This is the only verified ABCB6 microphthalmia link in the text I read.
- The other ABCB6-related hit in the verbatim text was the 2024 Nat Commun paper (PMID 39557842), which is not an eye-phenotype paper.

### Gaps

- The cut-off portions of the knockout and microphthalmia searches were not read. Further verbatim records may exist there.
- Items 1 (summary-based) and the knockout-search summary table should be treated as unverified until checked against the DOIs.

# Familial Pseudohyperkalemia 2 (PSHK2; MONDO:0012204; OMIM 609153): research report

**How I read the request.** This report covers the disease defined by MONDO:0012204 and OMIM 609153. Its causal gene is **ABCB6** (ATP-binding cassette subfamily B member 6, on 2q35; NCBI Gene 10058). It is not about FP Edinburgh (PSHK1, mapped to 16q23-qter), which has a similar name but a different locus.

**Sources and their limits.**
- PubMed, PMC, KEGG and journal PDFs refused automated access from this environment.
- The evidence therefore comes from three places: Europe PMC abstracts (retrieved by PMID), the NCBI MedGen record C1836705, and web-search summaries of the primary papers.
- Quotes are short verbatim fragments from abstracts. Statements labelled "(summary)" come from tool-generated abstract summaries that I could not check against the full text.
- I could not query ClinVar, gnomAD, HPO, Orphanet, or MGI directly. Ontology IDs that I did not retrieve are marked "(suggested, not verified)".

---

## 1. Disease information

**Overview.** PSHK2 is a dominantly inherited red blood cell (RBC) trait caused by heterozygous missense variants in ABCB6.
- Red cells leak potassium (K⁺) into the plasma when blood is stored below 37 °C after it is drawn. This produces a falsely high potassium result (pseudohyperkalemia).
- The patient's own plasma potassium is normal, and hematology is essentially normal.
- MedGen, using OMIM text, describes the condition as "a temperature-based abnormality in the transport of potassium (K) and sodium (Na) across the red cell membrane" with "essentially normal hematology".
- MedGen also calls it "the clinically benign, nonhemolytic cousin of hereditary stomatocytic leaky-cell, congenital hemolytic anemias" (MedGen C1836705, https://www.ncbi.nlm.nih.gov/medgen/C1836705).

**Identifiers** (from MedGen C1836705):

| Resource | ID |
|---|---|
| OMIM | 609153 |
| MONDO | MONDO:0012204 |
| Orphanet | ORPHA:90044 |
| MedGen / UMLS | C1836705 |
| Gene | ABCB6, NCBI Gene 10058 |
| ICD-10 / ICD-11 / MeSH | Not retrieved. Likely coded under hyperkalemia (E87.5) or other RBC disorders, but not verified. |

**Synonyms** (MedGen): PSHK2; Pseudohyperkalemia, familial, 2, due to red cell leak; Pseudohyperkalemia Lille; Pseudohyperkalemia Chiswick; Pseudohyperkalemia East London; Pseudohyperkalemia Falkirk; Cryohydrocytosis, mild.

**Type of evidence.** Almost all knowledge comes from family and pedigree studies, a few case reports, and blood-donor and RBC-storage studies. There are no registries or EHR-based cohorts.

## 2. Etiology

**Primary cause.** Germline heterozygous missense variants in ABCB6.
- The locus was mapped by Carella et al. (2004) in the large Flemish "FP Lille" kindred (originally reported by Dagher et al., 1989; PMID 2766660). The LOD score was 8.46 at marker D2S1338 on 2q35-36, and the authors concluded that FP Edinburgh and FP Lille arise from "two distinct loci, FP1 (16q23-qter) and FP2 (2q35–36)" (PMID 15470366; https://www.nature.com/articles/5201280).
- Andolfo et al. (2013) found two heterozygous missense variants at codon 375 of ABCB6. They cosegregated with disease in 20 affected people from three multigenerational families (PMID 23180570).

**Genetic risk factors.** The known variants are p.Arg375Gln, p.Arg375Trp, p.Arg276Trp, p.Arg723Gln and p.Val454Ala (see Section 4).

**Environmental and pre-analytical triggers.** The phenotype only appears outside the body. It depends on what happens to the blood sample or blood unit after collection:
- **Low temperature.** In the Lille family, cooling to 20 °C and 9 °C "markedly increased" passive K⁺ permeability, whereas cooling reduced it in controls (PMID 2766660).
- **Storage time and temperature.** Hyperkalemia was reproduced only when samples were stored at 4 °C or 20 °C for 4–8 h, not at 37 °C (PMID 38896354).
- **Cold season.** Presentations cluster in winter (PMID 38896354).
- **Delayed transport from primary-care clinics** (PMID 36907981).
- **RBC unit storage.** See Section 11.

**Protective factors.** None are known at the population level. In the laboratory, keeping samples at about 37 °C and separating plasma quickly prevent the artefact (PMIDs 38896354, 41665094). For blood units, early irradiation (summary; PMID 36285891) and washing (PMID 42528144) change how much potassium accumulates.

**Gene–environment interaction.** This is the core of the disease. The variant alone causes no symptoms. It causes a false lab result only when cells are cooled or stored for a long time (PMIDs 15470366, 2766660).

## 3. Phenotypes

The disorder is essentially asymptomatic. The only reliable finding is a laboratory artefact.

**Spurious hyperkalemia in stored or cooled whole blood** (suggested HPO: Hyperkalemia, HP:0002153, though the true abnormality is in vitro)
- Type: laboratory abnormality.
- Onset: present from birth, but usually found by chance in adulthood (cases aged 47 and 56: PMIDs 41665094, 35372423).
- Frequency: in carriers, essentially complete for samples left at room temperature or colder.
- Example values: "5.62–8.55 mmol/L" in one case (PMID 35372423) and up to 8.9 mmol/L in another, with no ECG changes (PMID 41665094).
- Variability: fluctuates with season and sample handling (PMID 38896354).
- Quality-of-life impact comes from repeated investigations and the risk of unnecessary potassium-lowering treatment (PMID 39371771, title-level evidence only).

**Normal hematology**
- The 2013 families showed FP "without additional hematological abnormalities" (PMID 23180570).
- The 2004 mapping study reported "no haematological abnormalities" (PMID 15470366).

**Possible mild macrocytosis**
- Stored FP units had a higher MCV than control units (p = .032; PMID 33960432).
- Suggested HPO: Increased mean corpuscular volume, HP:0005518 (not verified).
- Clinical frequency is unknown.

**Altered red cell cation transport** (Na⁺-K⁺ cotransport and pump)
- Na⁺-K⁺ cotransport was reduced in all family members studied, and the Na⁺-K⁺ pump in two (PMID 2766660).
- This is a research-level finding only.

**HPO terms listed by MedGen that do not fit the phenotype.** MedGen's HPO annotation includes Hemolytic anemia, Periodic paralysis, Hand tremor, Spasm and Generalized muscle weakness (C1836705). None of these is supported by the ABCB6 primary literature, which stresses non-hemolytic, symptom-free disease. They probably come from older or overlapping stomatocytosis descriptions and should be treated with caution or curated out.

## 4. Genetic and molecular information

**Gene.** ABCB6 at 2q35 (NCBI Gene 10058; HGNC ID not retrieved, suggested HGNC:47, not verified).
- ABCB6 is a porphyrin transporter of the ABC family (reviewed in PMID 29192381).
- It carries the **Langereis (Lan) blood group** antigen (PMID 22246506).
- Cryo-EM structures exist for the apo form (3.6 Å) and the ATP-bound form (3.5 Å) (summary; PMID 34312373).

**Pathogenic and associated variants**

| Variant | Zygosity / context | Evidence | Population data |
|---|---|---|---|
| p.Arg375Gln (R375Q) | Heterozygous, cosegregating | PMID 23180570: "did not alter the levels of mRNA or protein" or localization | Not retrieved |
| p.Arg375Trp, c.1123C>T | Heterozygous | Chinese case, confirmed by WGS (PMID 35372423); UK case (PMID 41665094) | Not retrieved |
| p.Arg276Trp (R276W) | Heterozygous; also in trans with R723Q | PMID 27151991: "variant R276W in one of 327 random blood donors (0.3%)" | MAF about 1.3% (ASH 2015 abstract, search summary) |
| p.Arg723Gln (R723Q), rs148211042 | Heterozygous | FP-Cardiff family and two blood donors (PMID 24947683): "may affect 1:500 European blood donors" | About 1:1000 allele frequency in Europeans; "1 in 394 British citizens of European ancestry" (PMID 33960432) |
| p.Val454Ala (V454A) | Homozygous | PMID 27151991 | Not retrieved |

- **ACMG classification and ClinVar status:** not retrieved.
- **Variant class:** all are missense. All are germline.
- **Functional effect:** the cell leaks potassium (in HEK-293 cells and patient RBCs). The R276W/R723Q compound genotype "elicited greater cellular potassium ion efflux than did the other mutants tested" (PMID 27151991). This fits a change or gain of function rather than simple loss: complete ABCB6 loss (Lan-null) does not cause FP (see Section 6).

**Modifier and oligogenic inheritance.**
- One report describes hereditary anemia from multilocus inheritance of PIEZO1, SLC4A1 and ABCB6 variants (PMID 35443567, title only).
- A case series of 155 patients describes complex inheritance in hereditary RBC disorders (PMID 34201899, title only).

**Other ABCB6 disorders (allelic, different phenotypes).**
- Lan-null blood group from biallelic null variants, with no clinical consequences (PMID 22246506).
- Dyschromatosis universalis hereditaria, e.g. p.Gln555Lys (PMID 24224009).
- Modification of porphyria severity (PMID 27507172; disputed by PMID 34724702).
- Microphthalmia/anophthalmia candidate (PMID 42667103).

**Epigenetic changes and chromosomal abnormalities:** none reported.

## 5. Environmental information

- The relevant "environment" is sample handling: ambient or cold temperature, transport delays, and storage time (PMIDs 38896354, 36907981).
- For transfusion products: storage at 4 °C, irradiation and washing (PMIDs 33960432, 36285891, 42528144).
- No toxin, lifestyle or infectious factors are known.
- Lan-null RBCs resist *Plasmodium falciparum* invasion (summary; PMID 30271928). This concerns the null state, not FP variants.

## 6. Mechanism and pathophysiology

**Causal chain**
1. A heterozygous germline missense variant in ABCB6 (e.g. R375Q/W, R723Q, R276W) is present (demonstrated: PMIDs 23180570, 27151991, 24947683).
2. The variant protein is still expressed and correctly located in the erythroid membrane. For R375Q, mRNA, protein and localization are unchanged (demonstrated: PMID 23180570).
3. **Leads to** a structural or functional change in ABCB6 that creates or allows a passive cation (K⁺) leak pathway. This was demonstrated as increased K⁺/Rb⁺ efflux in HEK-293 cells (PMID 27151991). How the leak arises at the molecular level (a channel-like pathway in the transporter, or regulation of another pathway) is **inferred, not established**.
4. **Results in** abnormal temperature dependence of red cell K⁺ leak. Below 37 °C, passive K⁺ permeability rises instead of falling, while Na⁺ permeability is unchanged (demonstrated: PMIDs 2766660, 15470366). FP is described as "a change in the temperature dependence of the leak" (PMID 15470366).
5. **Leads to** potassium moving from RBCs into the surrounding plasma or serum when whole blood is stored at room temperature or in the cold (demonstrated: PMIDs 38896354, 35372423, 41665094).
6. The pathway then branches:
   - **6a. Diagnostic branch.** A falsely high potassium result can trigger unnecessary investigation or treatment (clinical consequence; PMIDs 39371771, 36907981).
   - **6b. Transfusion branch.** RBC units from carrier donors build up a high supernatant potassium during storage. Supernatant K⁺ was 46.0 mmol/L by day 5 and 68.9 mmol/L by day 35 (PMID 33960432). This is a theoretical risk of hyperkalemia for neonates and infants receiving large-volume transfusions (PMIDs 24947683, 27151991); no adverse event was described in the retrieved abstracts.
7. In the body at 37 °C, the leak is small and offset by the Na⁺/K⁺ pump. Plasma potassium stays normal, and there is no hemolysis or clinically significant anemia (PMIDs 23180570, 15470366). This compensation is **inferred** from the absence of symptoms.

**Supporting detail**
- **Erythroid expression.** ABCB6 mRNA and protein rise during in vitro erythroid differentiation of CD34⁺ cells (PMID 23180570).
- **Loss of function versus FP.** Lan-null people (10 different null mutations) "do not suffer any clinical consequences" (PMID 22246506). Knockout mice "do not have a discrete phenotype" (PMID 34724702). Together these suggest the FP missense variants alter function rather than remove it (inference).
- **Pathways and metabolism.** ABCB6 also transports porphyrins (heme biosynthesis; PMIDs 29192381, 27507172). No link between porphyrin transport and the K⁺ leak has been shown.
- **Immune involvement, tissue damage, omics, single-cell or CRISPR data:** none reported.

**Suggested GO terms** (not verified): potassium ion transmembrane transport (GO:0071805); cellular potassium ion homeostasis (GO:0030007); response to cold (GO:0009409); porphyrin-containing compound transport (GO:0015718, ABCB6 normal function); plasma membrane (GO:0005886).

**Suggested CL terms:** erythrocyte (CL:0000232); erythroid progenitor cell (CL:0000038).

## 7. Anatomical structures

- **Organ and system:** blood and the hematopoietic system (UBERON:0000178 blood; UBERON:0002390 hematopoietic system; suggested). No organ damage.
- **Cells:** mature erythrocytes and erythroid precursors (PMID 23180570).
- **Subcellular:** ABCB6 is found in the RBC plasma membrane; it has also been described in mitochondria and other membranes in other cells (PMIDs 29192381, 34724702).
- **Lateralization:** not applicable.

## 8. Temporal development

- Congenital and lifelong. The artefact is found incidentally at any age, typically on routine adult tests (PMIDs 35372423, 41665094).
- The course is stable and non-progressive, with apparent seasonal fluctuation in winter (PMID 38896354).
- There are no disease stages, and no remission is expected or needed.

## 9. Inheritance and population

- **Inheritance:** autosomal dominant (PMIDs 23180570, 15470366, 41665094).
  - Andolfo et al. (2016) also described families with a non-dominant pattern: a homozygous V454A variant and a compound heterozygous R276W/R723Q genotype (PMID 27151991).
- **Penetrance:** apparently high for the laboratory phenotype (20 of 20 affected carriers cosegregated; PMID 23180570). Formal estimates are not available.
- **Expressivity:** variable. The degree of leak depends on genotype; the compound heterozygote showed the largest efflux (PMID 27151991).
- **Not reported:** anticipation, germline mosaicism, or a role for consanguinity.
- **Carrier frequency in donors:**
  - R723Q: about 1 in 394 to 1 in 500 Europeans (PMIDs 33960432, 24947683).
  - R276W: 0.3% of Italian donors (PMID 27151991).
  - The authors conclude FP is probably under-diagnosed.
- **Populations studied:** Flemish/French (Lille), Italian, British (Cardiff and others), Chinese (PMID 35372423) and Japanese (PMIDs 36907981, 38896354, genotype not given).
- **Sex ratio:** no bias is expected for an autosomal trait. No data exist.
- **Prevalence:** not established. No Orphanet prevalence figure was retrieved.

## 10. Diagnostics

**Clinical and laboratory tests**
- Paired potassium measurement:
  - immediately or at 37 °C, compared with after storage at room temperature or 4 °C for 4–8 h (PMIDs 38896354, 35372423);
  - point-of-care or whole-blood measurement compared with stored serum.
- Exclude hemolysis by checking the hemolysis index.
- A normal ECG despite a "high" potassium is a clue (PMID 41665094).
- Full blood count and MCV; blood film to exclude stomatocytosis.
- Ektacytometry (osmotic gradient) can help separate FP from dehydrated hereditary stomatocytosis (PMID 29755372, title only).
- A family history of unexplained hyperkalemia supports the diagnosis.
- Imaging, electrophysiology and biopsy have no diagnostic role.

**Genetic testing**
- Targeted ABCB6 sequencing (PMID 35372423 confirmed the variant by WGS).
- Hereditary RBC membrane or anemia gene panels that include ABCB6, PIEZO1, KCNN4 and SLC4A1 (PMID 33414725, title only).
- WES or WGS capture the gene.
- Not relevant: CMA, karyotyping, FISH, mtDNA testing and repeat-expansion testing.

**Differential diagnosis**
- FP Edinburgh (PSHK1, 16q23).
- Dehydrated hereditary stomatocytosis or xerocytosis (PIEZO1, KCNN4). These show hemolysis and dehydrated cells (PMIDs 23695678, 29051181).
- Overhydrated stomatocytosis and cryohydrocytosis (SLC4A1; PMID 19644137).
- Hereditary spherocytosis with pseudohyperkalemia (PMID 7831176).
- Thrombocytosis or leukocytosis (PMID 37113641).
- Pre-analytical causes: hemolysis, fist clenching during venipuncture (PMID 32550820), K₂EDTA contamination.
- True hyperkalemia (renal disease, hypoaldosteronism, drugs).

**Screening.** Genotyping blood donors for FP variants has been proposed (PMIDs 27151991, 24947683). No newborn or population screening is in place.

## 11. Outcome and prognosis

- **Mortality and life expectancy:** normal. The condition is described as benign (PMIDs 35372423, 15470366).
- **Main harms are iatrogenic:**
  - unnecessary potassium-lowering treatment or investigation (PMID 39371771);
  - masking or delaying recognition of true potassium disorders (inferred).
- **Transfusion risk:** units from FP donors carry a higher potassium load from storage day 3 (p < .001), while other quality measures, including hemolysis, are similar to controls (PMID 33960432). This is a concern for neonatal and infant massive transfusion (PMID 24947683).
- **Prognostic factors:** genotype affects the degree of leak (PMID 27151991).
- **Quality-of-life data:** none.

## 12. Treatment

- No disease-directed treatment is needed.
- **Management:**
  - Recognize the artefact and avoid treating pseudohyperkalemia.
  - Handle samples appropriately: process promptly, keep at 37 °C or room temperature without cooling, and use point-of-care or whole-blood potassium testing (PMIDs 38896354, 41665094).
  - Document the diagnosis in the patient's record and tell the family.
- **Transfusion medicine:**
  - Irradiate early in storage (PMID 36285891) and/or wash units before transfusion (PMID 42528144) when FP-donor units go to vulnerable recipients.
  - Alternatively, defer FP donors from neonatal or large-volume supply (proposed in PMIDs 24947683, 27151991).
- **Not applicable:** pharmacogenomics, gene or cell therapy, RNA therapies and surgery. No clinical trials were found.
- **Suggested NCIT terms** (not verified): Specimen handling procedure; Red Blood Cell Washing; Blood Irradiation; Genetic Counseling.

## 13. Prevention

- Primary prevention is not applicable.
- **Secondary prevention:**
  - Laboratory awareness: consider FP when potassium is high without hemolysis, especially in winter or after delayed transport (PMIDs 38896354, 36907981).
  - Cascade testing of relatives.
- **Donor genotyping** has been proposed (PMIDs 24947683, 27151991).
- **Genetic counseling:** 50% risk to offspring under the dominant model. Counseling should emphasize that the condition is benign. Prenatal testing is not indicated.
- No vaccines, prophylaxis or public-health measures apply.

## 14. Other species

- No naturally occurring ABCB6-related pseudohyperkalemia was found in animals. I could not query OMIA.
- Seasonal or breed-specific pseudohyperkalemia in some dog breeds (e.g. Akita) is a separate RBC potassium-content phenomenon. It was not retrieved in this session and should be verified.
- Orthologs: mouse *Abcb6* (MGI:1921354, seen in search results) and zebrafish *abcb6* (PMID 39557842).
- Zoonotic potential: not applicable.

## 15. Model organisms

- **Abcb6 knockout mice** (genetic model):
  - no discrete baseline phenotype (PMID 34724702);
  - more porphyrin accumulation and liver injury on a Fech^m1Pas porphyria background (PMID 27507172);
  - higher auditory brainstem response thresholds (PMID 39557842).
  - **A knockout does not reproduce FP**, which fits a change-of-function mechanism. No knock-in mouse for an FP missense variant was found.
- **Zebrafish abcb6 knockdown:** fewer hair cells (PMID 39557842). Not relevant to FP.
- **Cellular models:**
  - HEK-293 cells expressing mutant ABCB6, with K⁺/Rb⁺ flux assays (PMID 27151991).
  - Erythroid differentiation of CD34⁺ cells, and HEL and K562 cell lines, for expression studies (PMID 23180570).
- **Ex vivo model:** stored donor RBC units from FP carriers (PMIDs 33960432, 36285891, 42528144).
- **Gaps:** no iPSC or organoid models were found.

---

**Gaps and caveats**
- I did not retrieve ClinVar classifications, gnomAD frequencies for R375Q/W and V454A, ICD/MeSH codes, Orphanet prevalence, or verified HGNC, HPO, GO and UBERON IDs.
- MedGen's HPO annotations (hemolytic anemia, periodic paralysis, tremor, weakness, spasm) are not supported by the ABCB6-specific literature.

**Key sources:** [MedGen C1836705](https://www.ncbi.nlm.nih.gov/medgen/C1836705) · [Carella 2004, Eur J Hum Genet (PMID 15470366)](https://www.nature.com/articles/5201280) · [Andolfo 2016 Haematologica (PMID 27151991)](https://pmc.ncbi.nlm.nih.gov/articles/PMC4967569) · [Andolfo 2013 Am J Hematol (PMID 23180570)](https://iris.univr.it/bitstream/11562/494754/1/Andolfo_et_al-2013-American_Journal_of_Hematology.pdf) · [Bawazir 2014 Transfusion (PMID 24947683)](https://eld.bl.uk/catalog/100025005209_0x000001) · [Xiong 2022 Front Med (PMID 35372423)](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC8969824/) · [Helias 2012 Nat Genet (PMID 22246506)](https://www.nature.com/articles/ng.1069) · [Fukuda 2016 Nat Commun (PMID 27507172)](https://pubmed.ncbi.nlm.nih.gov/27507172/) · [ASH 2015 abstract](https://ash.confex.com/ash/2015/webprogramscheduler/Paper81008.html) · Europe PMC records for PMIDs 2766660, 33960432, 36285891, 42528144, 38896354, 36907981, 41665094, 34724702, 39557842, 24224009, 30271928, 42667103.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 50 |
| Resolved | 49 |
| Unresolved (possible confabulation) | 1 |
| Unverifiable | 0 |
| Quoted claims checked | 8 |
| Quoted claims found in source | 8 |
| Quoted claims **not** found in source | 0 |
| References weighed for topical relevance | 49 |
| On topic | 21 |
| Off topic | 1 |

### Unresolved references

These identifiers did not resolve to a record and may be fabricated. A lookup that failed for transport reasons is indistinguishable from one that failed because the record does not exist, so spot-check before acting on them:

- `DOI:10.1038/ng.1069` (1 mention) - Identifier did not resolve to a record

### References that may not be about this subject

These identifiers resolve, so they are not fabrications, but the records they resolve to share almost none of this report's vocabulary. That is a clue and not a verdict - a paper can be relevant in ways its title and abstract do not spell out - so read them before deciding:

- `PMID:37113641` (1 mention) - Pseudohyperkalemia associated with essential thrombocytosis; a hint for better clinical practice.
  - shared terms: clinical

Weighed against this report's own most characteristic terms: `abcb6`, `cell`, `variant`, `blood`, `potassium`, `found`, `donor`, `phenotype`, `verified`, `rbc`, `unit`, `gene`, `temperature`, `clinical`, `storage`, `stored`, `disease`, `family`, `genetic`, `verbatim`.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 15 |
| Resolved | 12 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 3 |
| Terms whose name was checked | 2 |
| Terms named correctly | 0 |
| Terms named as a **different** term | 2 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MONDO:0012204` (3 mentions) - the report calls it "MONDO"; MONDO calls it **familial pseudohyperkalemia**
- `HP:0005518` (1 mention) - the report calls it "not verified"; HP calls it **Increased mean corpuscular volume**

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `ORPHA`, `MGI`.