---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-04T21:07:07.196626'
end_time: '2026-12-04T21:10:35.370122'
duration_seconds: 208.17
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Hereditary Sensory and Autonomic Neuropathy Type 2
  mondo_id: MONDO:0019941
  category: Mendelian
  causal_genes: WNK1, RETREG1, KIF1A, SCN9A
  omim_id: not recorded
  synonyms: HSAN2; Hereditary Sensory and Autonomic Neuropathy Type II; autosomal
    recessive sensory radicular neuropathy; neurogenic acroosteolysis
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
  web_search_requests: 17
  num_turns: 24
  total_cost_usd: 0.97313172
  session_id: 4f85ad4b-6ed5-46db-bd5b-359413cd2780
  stop_reason: end_turn
  permission_denials: 3
  denied_tools:
  - Bash
  tool_calls: 26
  retrieval_calls: 23
  assistant_text_blocks: 2
citation_count: 22
reference_validation:
  total_references: 20
  verified: 20
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 11
  quotes_valid: 6
  quotes_unsupported: 5
  unsupported_quote_references:
  - PMID:41300170
  - PMC:PMC12650649
  - PMID:22302274
  relevance_assessed: 20
  on_topic: 10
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
  - term_id: MONDO:0019941
    reported_labels:
    - MONDO
    ontology_label: hereditary sensory and autonomic neuropathy type 2
  unresolvable_prefixes:
  - ORPHA
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Hereditary Sensory and Autonomic Neuropathy Type 2
- **MONDO ID:** MONDO:0019941 (if available)
- **Causal gene(s):** WNK1, RETREG1, KIF1A, SCN9A
- **OMIM:** not recorded
- **Synonyms:** HSAN2; Hereditary Sensory and Autonomic Neuropathy Type II; autosomal recessive sensory radicular neuropathy; neurogenic acroosteolysis
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Hereditary Sensory and Autonomic Neuropathy Type 2** covering all of the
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

Status: I've gathered the founding gene papers for all four subtypes. Next I'm looking up mechanism, mouse models, the SCN9A subtype, and the database identifiers.

# Hereditary Sensory and Autonomic Neuropathy Type 2 (HSAN2; MONDO:0019941): research report

**Scope.** This report covers HSAN2 as defined by MONDO:0019941. It is an autosomal recessive neuropathy caused by biallelic pathogenic variants in one of four genes, each defining a subtype: **WNK1** (HSAN2A, through its nervous-system-specific HSN2 exon), **RETREG1/FAM134B** (HSAN2B), **KIF1A** (HSAN2C) and **SCN9A** (HSAN2D) ([GeneReviews NBK49247](https://www.ncbi.nlm.nih.gov/books/NBK49247/); [MedlinePlus](https://medlineplus.gov/genetics/condition/hereditary-sensory-and-autonomic-neuropathy-type-ii)). WNK1/HSN2 is the gene first identified.

**Limits of what I could retrieve:**
- NCBI pages (PubMed, GeneReviews full text, OMIM) blocked automated access. Claims below come from search-result abstracts, PMC pages, MedlinePlus and mirror/secondary pages, and each is attributed to its source.
- I could not retrieve HPO, GO, CL, UBERON, NCIT or HGNC identifiers in this session. Ontology suggestions therefore give **term labels only**, and the IDs need to be mapped before ingestion.
- Where a figure was found only in a secondary summary (OMIM text quoted by search results), I say so.

---

## 1. Disease information

**Overview.** HSAN type II is "an autosomal recessive disorder characterized by impairment of pain, temperature, and touch sensation owing to reduction or absence of peripheral sensory neurons" (Lafrenière et al. 2004, PMID 15060842). MedlinePlus says HSAN2 "primarily affects the sensory nerve cells (sensory neurons)". Signs begin "in infancy or early childhood", usually as numbness of the hands and feet. Unnoticed injuries lead to ulcers, and "Without treatment, the ulcers can become infected and may require amputation." Autonomic involvement is "more variable" ([MedlinePlus](https://medlineplus.gov/genetics/condition/hereditary-sensory-and-autonomic-neuropathy-type-ii)).

**Identifiers**

| Resource | ID | Source |
|---|---|---|
| MONDO | MONDO:0019941 | [MedGen 1800880](https://ncbi.nlm.nih.gov/medgen/1800880) |
| Orphanet | ORPHA:970 | MedGen; [PhenoDis](https://iegext02.helmholtz-munich.de/phenodis/disease/show/7681) |
| ICD-10 | G60.8 | PhenoDis (Orphanet-derived) |
| OMIM, HSAN2A (WNK1) | #201300 | OMIM mirror ([link](https://git.lsit.ucsb.edu/publicdata/nih-gov/raw/branch/main/www.ncbi.nlm.nih.gov/omim/201300)) |
| OMIM, HSAN2B (RETREG1) | #613115 | OMIM mirror ([link](https://git.lsit.ucsb.edu/publicdata/nih-gov/raw/commit/16b4b23030b9c25e5a647a69ebd82dc9aecccaad/www.ncbi.nlm.nih.gov/omim/613115)) |
| OMIM, HSN2C (KIF1A) | #614213 | OMIM mirror ([link](https://git.lsit.ucsb.edu/publicdata/nih-gov/raw/commit/a3492137cada35c1427e5783c176e4344e6cbb56/www.ncbi.nlm.nih.gov/omim/614213)) |
| OMIM, HSAN2D (SCN9A) | not retrieved | — |
| GARD | 3976 | [GARD](https://rarediseases.info.nih.gov/diseases/3976/hereditary-sensory-and-autonomic-neuropathy-type-2) |
| ICD-11, MeSH | not retrieved | — |

**Synonyms.** MedlinePlus lists: Congenital sensory neuropathy; HSAN type II; HSAN2; HSAN2A; HSAN2B; HSAN2C; HSAN2D; HSANII; HSN type II; and Morvan disease. The user-supplied synonyms are autosomal recessive sensory radicular neuropathy and neurogenic acroosteolysis.

**Nature of the data.** The information comes from aggregated disease-level resources (GeneReviews, OMIM, Orphanet, MedlinePlus) and from case reports and series of families. There is no EHR-derived or registry data.

---

## 2. Etiology

**Causal factors.** The disease is purely genetic: biallelic loss-of-function variants in WNK1 (HSN2 exon), RETREG1, KIF1A or SCN9A (GeneReviews NBK49247).

**Genetic risk factors**
- **Founder alleles in French Canadians.** "Two founder mutations are responsible for the apparently higher prevalence of HSAN2 in French Canadians" (Roddier et al. 2005, *Neurology* 64:1762, PMID 15911806). The two alleles are HSN2 Q315X (c.943C>T) and 918insA.
- **Newfoundland cluster.** Two large pedigrees from an isolated Newfoundland population mapped the locus to 12p13.33 (maximum LOD 8.4), and a founder effect was suggested (PMID 15060842; [PMC1181970](https://pmc.ncbi.nlm.nih.gov/articles/PMC1181970)).
- **Consanguinity.** Consanguineous families have been reported: a Lebanese family with WNK1/HSN2 variants (Rivière 2004) and an Afghan family with KIF1A variants (PMID 21820098).
- **Modifier genes.** None reported.

**Environmental risk and protective factors.** No causal environmental factor is known. Environmental exposures (trauma, burns, infection) act only on **complications**, because injuries go unnoticed (MedlinePlus). No genetic or environmental protective factors have been reported.

**Gene–environment interaction.** Insensitivity to pain plus mechanical or thermal trauma leads to ulceration, osteomyelitis and amputation. This sequence is clinical observation rather than formal GxE study (PMC12650649; MedlinePlus).

---

## 3. Phenotypes

Large cohort data are lacking. A 2025 review notes that "systematic descriptions of large patient cohorts ... are lacking" (Ragucci et al., *Brain Sci* 2025;15:1163, PMID 41300170, [PMC12650649](https://pmc.ncbi.nlm.nih.gov/articles/PMC12650649/)). Frequencies below are therefore qualitative.

| Phenotype | Type | Onset / course | Frequency | Suggested HPO label (ID to be mapped) | Source |
|---|---|---|---|---|---|
| Loss of pain, temperature and touch sensation, distal and lower-limb predominant | Sign/symptom | Infancy or childhood; "nonprogressive" (Axelrod 2007) to "progressively reduced" (MedGen) | Core / universal | Distal sensory impairment; Impaired pain sensation; Impaired temperature sensation | PMID 15060842; GeneReviews |
| Numbness of hands and feet | Symptom | Infancy or childhood | Typical first sign | Distal limb numbness | MedlinePlus |
| Painless ulcers, burns, injuries | Sign | Childhood onward | Common | Skin ulcer; Recurrent burns | PMC12650649 |
| Osteomyelitis; digit amputation; mutilating acropathy (acro-osteolysis) | Complication | Childhood or adulthood | Common in reported cases | Osteomyelitis; Acroosteolysis; Autoamputation | PMID 15911806; PMC12650649 |
| Painless fractures; Charcot joints; "skeletal dysplasia" | Complication | Variable | Reported | Neuropathic arthropathy; Pathologic fracture | GeneReviews; PMC12650649 |
| Areflexia; loss of proprioception; sensory ataxia (positive Romberg) | Sign | Childhood onward | Frequent | Areflexia; Sensory ataxia | PMC12650649 case |
| Absent or reduced SNAPs (sensory axonal neuropathy) | Electrophysiology | — | Characteristic | Absent sensory nerve action potentials | PMC12650649 |
| Loss of lingual fungiform papillae; reduced taste | Sign | — | Some patients | Absent fungiform papillae; Hypogeusia | MedlinePlus |
| Hyperhidrosis (episodic/localized) or anhidrosis; delayed overflow tears; gastro-oesophageal reflux; GI dysmotility | Autonomic | — | Variable. Often absent in WNK1 founder cohorts; more prominent in RETREG1 | Hyperhidrosis; Anhidrosis; Gastroesophageal reflux | PMC12650649; GeneReviews; PMID 15060842 |
| Urinary incontinence; slow pupillary light response | Autonomic | — | Reported in HSAN2B | Urinary incontinence; Abnormal pupillary light reflex | OMIM 613115 summary |
| Sensorineural hearing loss | Sign | — | Occasional; also in the SCN9A family | Sensorineural hearing impairment | PMC12650649; PMID 23596073 |
| Hyposmia/anosmia | Sign | — | HSAN2D (SCN9A) | Hyposmia | PMID 23596073 |
| Intellectual disability | Behavioural | — | Usually normal intellect; may be impaired, especially in KIF1A disease | Intellectual disability | GeneReviews |
| Distal muscle weakness; upper motor neuron signs | Sign | — | KIF1A (distal weakness); RETREG1 series (UMN features) | Distal muscle weakness; Spasticity | GeneReviews; PMID 37448294 |
| Absent axon flare to intradermal histamine | Test finding | — | "universal and consistent" in HSAN II–IV | Abnormal histamine flare | Axelrod & Gold-von Simson 2007 ([OJRD](https://ojrd.biomedcentral.com/track/pdf/10.1186/1750-1172-2-39)) |
| Squamous cell carcinoma arising in a chronic ulcer | Complication | Adulthood | Single case | Cutaneous squamous cell carcinoma | PMC12650649 |

**Quality of life.** No EQ-5D, SF-36 or disease-specific QoL data were found. The impact is inferred from the clinical picture: repeated injuries, amputations, and loss of fine hand dexterity ("clumsiness in fine hand movements", PMC12650649).

---

## 4. Genetic and molecular information

| Subtype | Gene (MIM) | Key variants and type | Mechanism | Source |
|---|---|---|---|---|
| HSAN2A | **WNK1** (MIM 605232), HSN2 exon | Truncating variants. French Canadian founders Q315X (c.943C>T) and 918insA (frameshift). Lebanese 1-bp deletion. c.3526_3529del p.Thr1176CysfsTer21 (NM_213655.5) in a Sicilian patient | Loss of function of the neural WNK1/HSN2 isoform. Truncated kinase "retaining an intact catalytic domain" (Kahle 2016) | PMID 15060842, 18521183, 15911806, 41300170 |
| HSAN2B | **RETREG1/FAM134B** | Homozygous nonsense and loss-of-function variants | Loss of the ER-phagy receptor | PMID 19838196, 21115472, 26040720 |
| HSAN2C | **KIF1A** | Truncating variants, "almost exclusively restricted to an alternatively spliced exon" | Loss of function; impaired axonal transport | PMID 21820098 |
| HSAN2D | **SCN9A** (MIM 603415) | Homozygous c.3993delGinsTT (exon 22) | Truncation predicted to cause NMD and loss of Nav1.7 | PMID 23596073 |

**Gene discovery**
- **HSN2/WNK1.** HSN2 was first described as a single-exon open reading frame "located within intron 8 of the PRKWNK1 gene" (PMID 15060842). It was later shown to be "a nervous system–specific exon of the with-no-lysine(K)–1 (WNK1) gene" (Shekarabi et al., *J Clin Invest* 2008, PMID 18521183).
- **FAM134B.** "loss-of-function mutations in FAM134B, encoding a newly identified cis-Golgi protein, cause HSAN II" (Kurth et al., *Nat Genet* 2009, PMID 19838196).
- **KIF1A.** KIF1A was found by a yeast two-hybrid interaction with the HSN2 domain plus homozygosity mapping in an Afghan family. Screening 112 patients found truncating variants in further families (Rivière et al., *AJHG* 2011, PMID 21820098).
- **SCN9A.** HSAN IID was proposed as a new entity in Japanese patients (Yuan et al., *Neurology* 2013, PMID 23596073).

**Relative contributions.** GeneReviews gives approximate per-gene detection data. Too few KIF1A cases exist for a conclusive estimate. In the UK cohort (140 HSAN index patients; SPTLC1, RAB7, WNK1/HSN2, FAM134B, NTRK1 and NGFB sequenced), 20/140 (14.3%) carried likely pathogenic variants, with "mutations in every gene tested" (Davidson et al., *J Neurol* 2012, PMID 22302274). I could not retrieve per-gene counts.

**Other variant-level data**
- Origin: germline only. Inheritance is recessive (homozygous or compound heterozygous).
- Allelic disorders: other WNK1 variants cause pseudohypoaldosteronism type II (PMID 18521183). KIF1A variants also cause SPG30 (OMIM 614213).
- Not retrieved: gnomAD allele frequencies and ClinVar classifications.

**Modifiers, epigenetics, chromosomal abnormalities.** None reported.

---

## 5. Environmental information

There are no environmental, lifestyle or infectious causes. Trauma and secondary infection (osteomyelitis) are complications, not causes. One RETREG1 index case "was initially thought to have leprosy" (PMID 21115472), which places leprosy in the differential diagnosis.

---

## 6. Mechanism and pathophysiology

**Causal chain**
1. Biallelic loss-of-function variants in WNK1/HSN2, RETREG1, KIF1A or SCN9A **lead to** absence or truncation of the neural protein (PMID 18521183, 19838196, 21820098, 23596073).
2. The four branches then diverge:
   - **2a. WNK1/HSN2.** Loss of the neural isoform, which is enriched in sensory rather than motor axons, Schwann cells and satellite cells (PMID 18521183). This **is thought to lead to** a failure of sensory neuron development or maintenance. How it does so in humans is unknown (*inferred*). WNK1/HSN2 regulates KCC2 phosphorylation (Thr906 and Thr1007) and GABAergic inhibition in the spinal cord (Kahle et al., *Sci Signal* 2016, PMID 27025876). The link from this to neuronal loss has not been shown.
   - **2b. RETREG1.** Loss of the ER-phagy receptor that binds LC3/GABARAP **results in** ER expansion and impaired ER turnover. This **sensitizes neurons to** stress-induced apoptosis (Khaminets et al., *Nature* 2015, PMID 26040720, mouse and cell data). Knockdown also alters the cis-Golgi and **induces apoptosis** in DRG neurons (PMID 19838196).
   - **2c. KIF1A.** Loss of the alternatively spliced isoform of the synaptic-vesicle motor that interacts with HSN2 **is thought to impair** axonal transport in sensory neurons (PMID 21820098; the mechanism is *inferred*).
   - **2d. SCN9A.** Loss of Nav1.7 **results in** failure of action-potential generation in nociceptors and olfactory neurons. Here the deficit is largely channel dysfunction rather than neuron loss (PMID 23596073).
3. These events **lead to** reduction or absence of peripheral sensory neurons and their axons, especially small myelinated and unmyelinated fibres (PMID 15060842). Skin biopsy shows absent epidermal fibres and autonomic denervation of sweat glands (PMC12650649).
4. Neuron and axon loss **results in** absent SNAPs, loss of pain, temperature, touch and position sense, and areflexia.
5. Analgesia plus unrecognized trauma **leads to** ulcers, burns, fractures, osteomyelitis, Charcot joints and amputations.
6. Variable involvement of autonomic ganglion neurons **results in** hyper- or anhidrosis and GI dysmotility. This is more prominent in HSAN2B (PMID 19838196, "long-term survival of nociceptive and autonomic ganglion neurons").

**Checklist coverage**
- Immune, metabolic and epigenetic involvement: none reported.
- Omics: no transcriptomic, proteomic, single-cell or CRISPR-screen data specific to HSAN2 were found.

**Suggested terms (labels only, IDs not retrieved)**
- GO biological processes: reticulophagy (ER-phagy); anterograde axonal transport; sodium ion transmembrane transport; detection of stimulus involved in sensory perception of pain; neuron apoptotic process; peripheral nervous system neuron development.
- CL cell types: sensory neuron of dorsal root ganglion; nociceptor; autonomic neuron; Schwann cell; satellite glial cell.

---

## 7. Anatomical structures affected

- **Organs and systems.**
  - Primary: the peripheral nervous system (sensory and autonomic).
  - Secondary: skin, bone and joints of the distal limbs; tongue (fungiform papillae); inner ear; olfactory system (SCN9A).
  - A possible renal involvement in HSAN2B rests on one Turkish family and is preliminary ([PMC9197852](https://pmc.ncbi.nlm.nih.gov/articles/PMC9197852)).
- **Tissues and cells.**
  - Tissues: nervous tissue (DRG, dorsal roots, distal sensory nerves, intraepidermal nerve fibres), sweat glands and arrector pili innervation.
  - Cells: DRG sensory neurons, nociceptors, autonomic ganglion neurons, Schwann cells and satellite cells (PMID 18521183).
- **Subcellular.**
  - Endoplasmic reticulum and cis-Golgi (RETREG1).
  - Axonal synaptic-vesicle transport machinery (KIF1A).
  - Plasma-membrane sodium channels (SCN9A).
- **Localization.** Bilateral and symmetric, distal, lower limbs more than upper limbs (GeneReviews; PMC12650649).
- **Suggested UBERON labels:** dorsal root ganglion; sural nerve; foot; hand; skin of limb; fungiform papilla.

---

## 8. Temporal development

- **Onset.** Congenital to early childhood: "Onset usually occurs in infancy or early childhood" (PMC12650649). Reported onsets range from congenital to 19 years.
- **Pattern.** Insidious and chronic.
- **Progression.** Accounts differ:
  - Axelrod & Gold-von Simson 2007 call HSAN II "nonprogressive".
  - MedGen describes "progressively reduced" sensation.
  - Disability accumulates through complications such as amputations.
- **Duration and remission.** Lifelong, with no remission.
- **Critical period.** Early childhood. Foot-care education and injury prevention should begin then.

---

## 9. Inheritance and population

- **Inheritance and penetrance.** Autosomal recessive. Penetrance appears complete in biallelic individuals.
- **Expressivity.** Variable between subtypes. Roddier et al. found no genotype–phenotype variability within the French Canadian WNK1 cohort (PMID 15911806).
- **Carriers.** Heterozygotes are unaffected, although their parents may report different sensitivity to warmth and cold (secondary summary of Roddier 2005).
- **Anticipation and mosaicism.** Neither has been reported.
- **Founder effects.** In 16 patients from 13 southern Quebec families (OMIM summary of PMID 15911806):

  | HSN2 genotype | Share of patients |
  |---|---|
  | Homozygous Q315X | 56% |
  | Homozygous 918insA | 6% |
  | Compound heterozygous | 38% |

  The largest cluster is in Lanaudière, Quebec. Newfoundland also has a cluster.
- **Prevalence.**
  - MedlinePlus: "HSAN2 is a rare disease; however, the prevalence is unknown."
  - Ragucci 2025: "only a few hundred affected individuals reported worldwide."
  - The Orphanet-derived figure is "35 cases", which is a count of published cases, not a rate.
  - No incidence data exist.
- **Populations reported.**
  - WNK1: French Canadian, Newfoundland, Lebanese, Japanese, Polish, Italian and others.
  - RETREG1: Saudi, Turkish.
  - KIF1A: Afghan.
  - SCN9A: Japanese.
- **Sex ratio.** No sex bias is expected (autosomal); no data found.
- **Carrier frequency.** Not retrieved.

---

## 10. Diagnostics

- **Clinical criteria.**
  - No consensus clinical diagnostic criteria have been published (GeneReviews).
  - Diagnosis rests on biallelic pathogenic variants in one of the four genes.
  - Axelrod & Gold-von Simson note diagnosis "is based upon clinical features as well as the degree of both sensory and autonomic dysfunction". They treat absent histamine axon flare as a diagnostic criterion.
- **Electrophysiology.** Severe sensory axonal neuropathy with non-elicitable SNAPs. Motor conduction is relatively preserved (PMC12650649).
- **Skin biopsy.** Loss of intraepidermal fibres and autonomic denervation (PMC12650649). Sural nerve biopsy in classic reports shows loss of myelinated fibres (PMID 15060842).
- **Autonomic testing and imaging.**
  - Cardiovascular autonomic reflexes may be normal.
  - Radiographs and MRI are used to detect osteomyelitis, fractures and Charcot joints.
- **Genetic testing.**
  - A multigene HSAN/hereditary neuropathy panel or exome sequencing is recommended.
  - Ragucci 2025 recommends exome sequencing when targeted panels are negative. Their patient was negative on a CMT2 panel (MFN2, NEFL, GDAP1).
  - Targeted founder-variant testing is appropriate in French Canadians.
  - CMA, karyotype, FISH, mtDNA and repeat-expansion testing are not applicable.
- **Differential diagnosis.**
  - HSAN1 (SPTLC1, which is dominant and adult-onset).
  - HSAN3 (familial dysautonomia).
  - HSAN4/5 (NTRK1/NGF).
  - SCN9A congenital insensitivity to pain.
  - CMT2 (e.g., RAB7).
  - Leprosy (PMID 21115472).
  - Diabetic and acquired small-fibre neuropathies.
- **Screening.** No newborn screening exists. Cascade carrier testing and prenatal or preimplantation testing are possible once the familial variants are known.

---

## 11. Outcome and prognosis

- **Survival.** No survival or mortality data were found. Life expectancy is not reported to be reduced; this is inferred from the absence of reports.
- **Morbidity.**
  - Ulcers, osteomyelitis, amputations, Charcot arthropathy and fractures.
  - Squamous cell carcinoma arising in a chronic toe ulcer (PMC12650649).
  - Sensory ataxia.
- **Prognostic factors.** The quality of foot care and injury prevention is the modifiable determinant. This is an expert-opinion inference.
- **Prognostic biomarkers and QoL instruments.** None exist.

---

## 12. Treatment

- **No disease-modifying, gene, RNA or cell therapy exists.** I found no clinical trials specific to HSAN2. "The clinical management of HSAN 2 is supportive and preventative, with early instructions on foot care" (PMC12650649).
- **Supportive care.**
  - Protective footwear, daily skin inspection, and wound care.
  - Antibiotics for infected ulcers and osteomyelitis.
  - Orthopaedic management of fractures and Charcot joints.
  - Surgical debridement or amputation when needed.
  - Physical and occupational therapy for sensory ataxia and hand dysfunction.
  - Hyperhidrosis management.
  - Suggested NCIT labels: Foot care; Wound care; Antibiotic therapy; Amputation; Physical therapy; Genetic counseling.
- **Research context.** WNK antagonism reduced neuropathic pain in mice (PMID 27025876). This is a pain-therapy concept, not a treatment for HSAN2.
- **Pharmacogenomics.** Not applicable.

---

## 13. Prevention

- **Primary prevention.** Not possible apart from reproductive options: carrier testing in founder populations, and prenatal or preimplantation diagnosis.
- **Secondary prevention.** Early genetic diagnosis allows early foot-care education.
- **Tertiary prevention.** Preventing trauma and burns, regular podiatric and skin surveillance, and early treatment of ulcers. The aim is to avoid osteomyelitis and amputation (MedlinePlus; PMC12650649).
- **Genetic counseling.** Autosomal recessive: each sibling of an affected individual has a 25% risk.
- **Vaccination and public health.** Not applicable.

---

## 14. Other species and natural disease

- **Naturally occurring disease.** No naturally occurring animal disease attributed to WNK1/HSN2, RETREG1, KIF1A or SCN9A in HSAN2 form was retrieved. I did not search OMIA. Hereditary sensory neuropathies in dogs exist but were not verified in this session.
- **Orthologues.** Wnk1, Retreg1/Fam134b, Kif1a and Scn9a exist in mouse; mouse experiments are cited below. NCBI Gene IDs were not retrieved.
- **Zoonotic potential.** None.

---

## 15. Model organisms

| Model | Phenotype | Recapitulation | Source |
|---|---|---|---|
| **Hsn2-exon knockout mouse** (Wnk1) | "normal spinal neuron and peripheral sensory neuron morphology"; "no gross neurological defects"; protected from neuropathic (not inflammatory) pain hypersensitivity; less inhibitory KCC2 phosphorylation | Poor for HSAN2. The authors attribute this to human variants producing a truncated kinase that retains its catalytic domain | Kahle et al. 2016, PMID 27025876 |
| **Fam134b⁻/⁻ mouse** | ER expansion, inhibited ER turnover, stress-induced apoptosis, "degeneration of sensory neurons" | Good for sensory degeneration | Khaminets et al. 2015, PMID 26040720 |
| **Fam134b knockdown in primary mouse DRG neurons** | cis-Golgi alterations; apoptosis in some neurons | In vitro | PMID 19838196 |
| **Arl6ip1-disrupted mouse** (related ER-phagy pathway) | ER-sheet expansion in sensory neurons, which degenerate over time | Related pathway, not an HSAN2 gene | Nature 2023, PMID 37225994 |

- **KIF1A and SCN9A HSAN2-specific models.** I did not retrieve any. Scn9a-null mouse literature exists but was not verified here.
- **Uses of the models.** ER-phagy and neuronal survival (Fam134b); WNK1–KCC2 signalling in pain (Hsn2).
- **Main limitation.** The Hsn2-exon knockout does not reproduce human sensory loss.

---

## Key references (PMIDs as retrieved)
- Lafrenière RG et al. *Am J Hum Genet* 2004;74:1064–73. PMID 15060842
- Roddier K et al. *Neurology* 2005;64:1762–7. PMID 15911806
- Shekarabi M et al. *J Clin Invest* 2008;118:2496. PMID 18521183
- Kurth I et al. *Nat Genet* 2009;41:1179–81. PMID 19838196
- Murphy SM et al. 2010, FAM134B letter. PMID 21115472
- Rivière JB et al. *Am J Hum Genet* 2011;89:219–30. PMID 21820098
- Davidson GL et al. *J Neurol* 2012;259:1673–85. PMID 22302274
- Yuan J et al. *Neurology* 2013;80:1641–9. PMID 23596073
- Khaminets A et al. *Nature* 2015. PMID 26040720
- Kahle KT et al. *Sci Signal* 2016;9:ra32. PMID 27025876
- Axelrod FB, Gold-von Simson G. *Orphanet J Rare Dis* 2007;2:39. PMID 17915006 (PMID from secondary source)
- RETREG1 case series 2023. PMID 37448294
- Ragucci C et al. *Brain Sci* 2025;15:1163. PMID 41300170
- Kurth I. GeneReviews: HSAN2 (updated 2021). [NBK49247](https://www.ncbi.nlm.nih.gov/books/NBK49247/)

**Sources:**
- [GeneReviews NBK49247](https://www.ncbi.nlm.nih.gov/books/NBK49247/)
- [MedlinePlus](https://medlineplus.gov/genetics/condition/hereditary-sensory-and-autonomic-neuropathy-type-ii)
- [MedGen 1800880](https://ncbi.nlm.nih.gov/medgen/1800880)
- [PhenoDis/Orphanet 970](https://iegext02.helmholtz-munich.de/phenodis/disease/show/7681)
- [GARD 3976](https://rarediseases.info.nih.gov/diseases/3976/hereditary-sensory-and-autonomic-neuropathy-type-2)
- [PMC1181970](https://pmc.ncbi.nlm.nih.gov/articles/PMC1181970)
- [PMC2398735](https://pmc.ncbi.nlm.nih.gov/articles/PMC2398735)
- [PubMed 19838196](https://pubmed.ncbi.nlm.nih.gov/19838196/)
- [PubMed 21115472](https://pubmed.ncbi.nlm.nih.gov/21115472/)
- [PMC3155159](https://pmc.ncbi.nlm.nih.gov/articles/PMC3155159)
- [PubMed 23596073](https://pubmed.ncbi.nlm.nih.gov/23596073/)
- [PubMed 26040720](https://pubmed.ncbi.nlm.nih.gov/26040720/)
- [Kahle 2016 (Dundee)](https://discovery.dundee.ac.uk/ws/files/8813959/aad0163_ArticleContent.pdf)
- [Roddier 2005 record](https://git.lsit.ucsb.edu/publicdata/nih-gov/raw/branch/main/pubmed.ncbi.nlm.nih.gov/15911806/index.html)
- [PMC3752368](https://pmc.ncbi.nlm.nih.gov/articles/PMC3752368)
- [PMC12650649](https://pmc.ncbi.nlm.nih.gov/articles/PMC12650649/)
- [PMC9197852](https://pmc.ncbi.nlm.nih.gov/articles/PMC9197852)
- [PubMed 37448294](https://https.ncbi.nlm.nih.gov/pubmed/37448294)
- [Axelrod 2007 OJRD](https://ojrd.biomedcentral.com/track/pdf/10.1186/1750-1172-2-39)
- [OMIM 201300](https://git.lsit.ucsb.edu/publicdata/nih-gov/raw/branch/main/www.ncbi.nlm.nih.gov/omim/201300)
- [OMIM 613115](https://git.lsit.ucsb.edu/publicdata/nih-gov/raw/commit/16b4b23030b9c25e5a647a69ebd82dc9aecccaad/www.ncbi.nlm.nih.gov/omim/613115)
- [OMIM 614213](https://git.lsit.ucsb.edu/publicdata/nih-gov/raw/commit/a3492137cada35c1427e5783c176e4344e6cbb56/www.ncbi.nlm.nih.gov/omim/614213)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 20 |
| Resolved | 20 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 11 |
| Quoted claims found in source | 6 |
| Quoted claims **not** found in source | 5 |
| References weighed for topical relevance | 20 |
| On topic | 10 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

4 of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:41300170` *(abstract only)*: "systematic descriptions of large patient cohorts ... are lacking"
  - Text part not found as substring: 'systematic descriptions of large patient cohorts' (note: only abstract available for PMID:41300170, full text may contain this excerpt)
- `PMC:PMC12650649` *(abstract only)*: "systematic descriptions of large patient cohorts ... are lacking"
  - Text part not found as substring: 'systematic descriptions of large patient cohorts' (note: only abstract available for PMID:41300170, full text may contain this excerpt)
- `PMID:22302274`: "mutations in every gene tested"
  - closest text in source: "Mutations were found in all genes tested (Table 2)"
- `PMC:PMC12650649` *(abstract only)*: "Onset usually occurs in infancy or early childhood"
  - closest text in source: "We report a case of hereditary sensory and autonomic neuropathy presenting with childhood-onset symmetric distally predominant limb hypoesthesia to tactile, thermal, and painful stimuli"
- `PMC:PMC12650649` *(abstract only)*: "The clinical management of HSAN 2 is supportive and preventative, with early instructions on foot care"
  - closest text in source: "The clinical, electrophysiological, and genetic findings confirmed a diagnosis of hereditary sensory and autonomic neuropathy type 2A (HSAN 2A)"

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

- `MONDO:0019941` (3 mentions) - the report calls it "MONDO"; MONDO calls it **hereditary sensory and autonomic neuropathy type 2**

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `ORPHA`.