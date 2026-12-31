---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-02T23:14:04.760644'
end_time: '2026-12-02T23:17:47.481545'
duration_seconds: 222.72
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Combined Oxidative Phosphorylation Deficiency 53
  mondo_id: MONDO:0030378
  category: Mendelian
  causal_genes: C2orf69
  omim_id: OMIM:619423
  synonyms: COXPD53; combined oxidative phosphorylation deficiency due to C2orf69
    deficiency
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
  num_turns: 18
  total_cost_usd: 1.0375063250000003
  session_id: 70d839ca-dce3-4229-99e5-b43af6780972
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 25
  retrieval_calls: 23
  assistant_text_blocks: 2
citation_count: 10
reference_validation:
  total_references: 7
  verified: 7
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  relevance_assessed: 7
  on_topic: 5
  validator_version: 0.8.0
term_validation:
  total_terms: 67
  verified: 56
  not_found: 0
  obsolete: 0
  unverifiable: 11
  confabulation_rate: 0.0
  labels_checked: 30
  labels_matching: 14
  labels_mismatched: 2
  mislabelled_terms:
  - term_id: MONDO:0030378
    reported_labels:
    - MONDO
    ontology_label: combined oxidative phosphorylation deficiency 53
  - term_id: CHEBI:28087
    reported_labels:
    - Chemical entities:** glycogen
    ontology_label: glycogen
  labels_variant: 14
  unresolvable_prefixes:
  - OMIM
  service_unreachable: 10
  obsolescence_unchecked: 7
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Combined Oxidative Phosphorylation Deficiency 53
- **MONDO ID:** MONDO:0030378 (if available)
- **Causal gene(s):** C2orf69
- **OMIM:** OMIM:619423
- **Synonyms:** COXPD53; combined oxidative phosphorylation deficiency due to C2orf69 deficiency
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Combined Oxidative Phosphorylation Deficiency 53** covering all of the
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

Still collecting sources: the main 2021 JCI paper is in, and next I'm pulling the 2021 AJHG paper, the 2023 and 2024 case reports, and the gene and database records.

# Combined Oxidative Phosphorylation Deficiency 53 (COXPD53; MONDO:0030378; OMIM:619423), caused by biallelic C2orf69 variants: research report

**Scope and caveats.** This report covers the disease defined by MONDO:0030378 and OMIM:619423. Its causal gene is ***C2orf69*** (chromosome 2 open reading frame 69, chromosome 2q33.1; gene MIM 619219; NCBI Gene 205327; UniProt Q8N8R5). The phenotype was published independently by two groups in 2021:
- **Lausberg et al.**, *J Clin Invest*, PMID 33945503
- **Wong et al.**, *Am J Hum Genet*, PMID 34038740. This paper named the disorder **Elbracht–Işıkay syndrome**.

**How sources were retrieved:**
- **Wong et al. 2021:** I read the author manuscript in full, including Table 1, from the UCL repository: https://discovery.ucl.ac.uk/id/eprint/10135462/3/Efthymiou_HH.%20Wong%20et%20al_final.pdf
- **Lausberg et al. 2021:** I read it only partly, through https://pmc.ncbi.nlm.nih.gov/articles/PMC8203463. Its clinical tables could not be read.
- **Not retrieved:** OMIM, Orphanet, HPO, ClinVar, gnomAD, MGI and ICD pages. Direct database queries were blocked in this session. Where a section depends on those sources, it says so.
- **Unverified identifiers:** The HGNC ID, Orphanet code, ICD codes and MeSH terms below are not verified. Treat any term suggestion as needing checking.

---

## 1. Disease information

**Overview.**
- The MedGen and OMIM summary (https://www.ncbi.nlm.nih.gov/medgen/1779083) describes COXPD53 as an autosomal recessive disorder with hypomyelination, microcephaly, liver dysfunction and recurrent autoinflammation, starting in the newborn period or infancy.
- Wong et al. (PMID 34038740) summarize it this way: *"we report eight unrelated families from which 20 children presented with a fatal syndrome consisting of severe autoinflammation and progredient leukoencephalopathy with recurrent seizures; 12 of these subjects, whose DNA was available, segregated homozygous loss-of-function C2orf69 variants."*
- Lausberg et al. (PMID 33945503) report: *"We identified loss-of-function mutations in the uncharacterized C2orf69 gene in 8 individuals with brain abnormalities involving hypomyelination and microcephaly, liver dysfunction, and recurrent autoinflammation."*

**Identifiers.**

| Resource | Identifier | Status |
|---|---|---|
| OMIM (disease) | 619423 | Provided; consistent with MGI (https://informatics.jax.org/disease/OMIM:619423) |
| OMIM (gene) | 619219 | Retrieved (Wong et al.) |
| MONDO | MONDO:0030378 | Provided; also used by ClinVar Miner (https://clinvarminer.genetics.utah.edu/variants-by-mondo-condition/30378) |
| MedGen | 1779083 | Retrieved |
| Orphanet, ICD-10/11, MeSH | — | Not retrieved; no Orphanet entry found in searches |

**Synonyms.**
- COXPD53
- Combined oxidative phosphorylation deficiency due to C2orf69 deficiency
- Elbracht–Işıkay syndrome (Wong et al. Table 1; ESTHER database)
- "Global developmental delay, progressive microcephaly, structural brain abnormalities, and autoinflammation" (ESTHER disease page)

**Type of evidence.** Everything is aggregated from published case series of individual patients: about 16–17 genotyped patients across 2021–2023, plus 8 untested affected siblings. There is no EHR-based or registry data.

## 2. Etiology

**Cause.** The disease is monogenic and autosomal recessive. It results from biallelic, predicted or shown loss-of-function variants in *C2orf69*.

**Genetic risk factors.**
- The main risk factor is consanguinity. All 8 families in Wong et al. were consanguineous (Fig. 1A, "Pedigrees of eight consanguineous families"). The Lausberg index patient was "born to consanguineous parents."
- Heterozygous carriers were unaffected in both studies.

**Common variants (not COXPD53).** Wong et al. note that non-coding intronic *C2orf69* variants are associated by GWAS with:
- chickenpox susceptibility (rs191220855)
- schizophrenia (rs1658810, p ≈ 2×10⁻¹³)

These associations are not established risk factors for COXPD53.

**Environmental risk, protective factors and gene–environment interaction.** None documented. Infection, mainly pneumonia, was the main terminal event (see §11). Whether infection triggers inflammatory flares is plausible but has not been studied.

## 3. Phenotypes

The frequencies below come from Wong et al. 2021 Table 1 (n = 12 genotyped patients). They are counted as affected / assessed, excluding entries marked not available or not tested. Lausberg et al. features are given qualitatively, because their tables could not be read.

| Phenotype | HPO term | Frequency (Wong) | Notes |
|---|---|---|---|
| Global developmental delay | HP:0001263 | 12/12 | Severe (Lausberg patient I: "severe developmental delay") |
| Seizures | HP:0001250 | 11/11 | Focal, myoclonic, tonic; often intractable or drug-resistant; one death from status epilepticus |
| Secondary (postnatal) microcephaly | HP:0005484 | 9/10 | Progressive. F1 II:2: head circumference 39 cm at 6 months (–3.1 SD); F2: 39.5 cm (–6 SD) |
| Cerebral atrophy | HP:0002059 | 7/7 | |
| CNS hypomyelination / leukoencephalopathy | HP:0003429 | 6/7 | Diffuse hypomyelination (both cohorts) |
| Dysgenesis of corpus callosum | HP:0006989 | 7/9 | Lausberg: thin corpus callosum, frontotemporal atrophy, Dandy–Walker variant |
| Cerebellar atrophy / Dandy–Walker variant | HP:0001272 / HP:0001305 | Index family (Wong); Lausberg cohort | |
| Failure to thrive | HP:0001508 | 9/9 | Weight down to –5.3 SD |
| Postnatal short stature | HP:0004322 / HP:0008897 | 6/6 (where measured) | |
| Generalized muscle wasting | HP:0009055 | 8/8 | |
| Muscular hypotonia | HP:0001252 | 9/11 | |
| Spasticity | HP:0001257 | 4/7 | Hypertonia (HP:0001276) in Werren 2023 |
| Recurrent fever | HP:0001954 | 8/9 | Autoinflammatory |
| Elevated C-reactive protein | HP:0011227 | 5/8 | |
| Hypochromic microcytic anemia | HP:0004840 | 4/4 tested | Plus 1 patient with congenital dyserythropoietic anemia |
| Inflammatory arthritis | HP:0001369 | 3/9 | |
| Septic arthritis | HP:0003095 | 2/9 | |
| Aseptic osteomyelitis | HP:0002754 | 2/8 | |
| Abdominal distension | HP:0003270 | 4/8 | |
| Hepatomegaly | HP:0002240 | 2/8 | Lausberg: "hepatopathy" / liver dysfunction (HP:0001410) |
| Aseptic pericarditis | HP:0001701 | Lausberg patient I (about 9 months) | |
| Cardiac (biventricular) hypertrophy | HP:0001639 | Lausberg patient I | |
| Increased serum lactate | HP:0002151 | Lausberg patients I, III, VII (transient) | Partly from a summary; see caveats |
| Thyroid dysfunction, osteopenia, monocytosis | HP:0000820, HP:0000938, HP:0012311 | Lausberg patients I and III | Partly from a summary |
| Developmental regression | HP:0002376 | Werren 2023 (1 patient) | First report |
| Autistic behavior | HP:0000729 | Werren 2023 (1 patient) | First report |
| Recurrent pneumonia / death from pneumonia | HP:0006532 | Cause of death in 6/8 with known cause | |

**Course.**
- **Onset:** neonatal or congenital to 4 months. Wong et al. report a "triad of symptoms consisting of brain atrophy with progressive leukoencephalopathy and recurrent seizures, septic inflammation, and failure to thrive." The index siblings had "multisystem involvement in the first 3 months of the postnatal period."
- **Severity:** severe. Severity is broadly consistent within the truncating-variant group.
- **Progression:** neurodegenerative and progressive, with episodic inflammatory flares.

**Quality of life.** No formal QoL data exist. Affected children have profound neurodisability, need gastrostomy feeding (Lausberg patient I) and have frequent hospital admissions.

## 4. Genetic and molecular information

**Gene.**
- *C2orf69*, chromosome 2q33.1, 2 exons. It encodes a 385-amino-acid protein (Q8N8R5).
- The protein has an N-terminal mitochondrial targeting signal or signal peptide (about 24 amino acids), an arginine-rich segment and a UPF0565 domain. Structural modelling places it in the hydrolase fold, with an esterase/lipase-like GXSXG motif around the predicted catalytic Ser264 (Wong et al., Fig. 2).
- Transcripts used: NM_153689.5 (Wong) and NM_153689.6 (Lausberg).
- HGNC ID: not retrieved.

**Reported pathogenic variants (all homozygous, germline).**

| Variant (NM_153689) | Protein | Type | Families / origin | Source |
|---|---|---|---|---|
| c.298del (c.298delC) | p.(Gln100Serfs*18) | Frameshift | Wong F1 Turkey, F4 Iran, F7 Iraq; Lausberg index plus 3 more families (6 patients) | PMID 34038740; 33945503 |
| c.280delG | p.(Glu94Serfs*24) | Frameshift | Wong F2 Tunisia | 34038740 |
| c.588_592delTTTAA | p.(Asn196Lysfs*4) | Frameshift | Wong F3 Saudi Arabia. rs775817125; seen 7 times as heterozygous; MAF ≈ 2×10⁻⁵ | 34038740 |
| c.311_313del | p.(Leu104_Tyr105delinsHis) | In-frame deletion-insertion | Wong F5 Egypt (CADD 22.4) | 34038740 |
| c.909_925del | p.(Ser304Leufs*29) | Frameshift | Wong F6 Syria | 34038740 |
| c.929G>A | p.(Trp310*) | Nonsense | Wong F8 Turkey | 34038740 |
| c.843_847del | p.(Lys282Glnfs*55) | Frameshift | Lausberg (1 family, 2 patients) | 33945503 |
| c.187_191dupGCCGA | p.(Asp64Glufs*56) | Frameshift | Werren 2023, India (1 patient) | PMID 37337918 |
| "Biallelic missense variants" (not specified) | — | Missense | Oh, Yoon, Maier, Reversade et al., *Genet Med Open* 2024, poster P272 (abstract only) | https://doaj.org/article/0c3457b103b34492827f462dbb0b1338 |

**Classification and frequency.**
- ClinVar Miner lists 7 pathogenic *C2orf69* variants for this condition (https://clinvarminer.genetics.utah.edu/variants-by-condition/Combined%20oxidative%20phosphorylation%20deficiency%2053/gene/C2orf69/pathogenic). The individual ACMG classifications were not retrieved.
- According to Wong et al., "no homozygous damaging variants have been reported for C2orf69" in gnomAD v2.1.1 or v3.1. Most of the patient variants are absent from gnomAD, BRAVO/TOPMed and more than 50,000 in-house exomes.
- The gene's constraint values are RVIS 0.39 and gnomAD pLOF observed/expected 0.38.

**Functional consequence: loss of function.**
- Wong et al. found that *"the p.Gln100Serfs\*18 variant results in a protein null allele"* in patient fibroblasts.
- The in-frame p.Leu104_Tyr105delinsHis variant lost mitochondrial targeting and was degraded by the proteasome; MG132 rescued its levels.
- Lausberg et al. found that truncated forms localized to mitochondria when overexpressed, but patient cells had no detectable C2orf69 protein.

**Not reported:** modifier genes, epigenetic changes, chromosomal abnormalities, and somatic variants.

## 5. Environmental information

No environmental, lifestyle or infectious causes are known. Recurrent septic infections (septic arthritis, pneumonia) are complications, not causes.

## 6. Mechanism and pathophysiology

**Causal chain** (the mechanism is incompletely understood; the evidence type is marked for each step):

1. **Biallelic loss-of-function variants in *C2orf69* lead to absent C2ORF69 protein.** Shown in human patient fibroblasts and patient cells (Wong; Lausberg).
2. **Loss of C2ORF69 removes a mitochondrion-associated, hydrolase-fold protein.** The protein's natural substrate is unknown, and its enzyme activity has not been shown; esterase/lipase activity is only inferred computationally.
   - Wong et al. (HEK293T and fibroblasts) found it is mostly cytosolic and loosely bound to the cytosolic face of the outer mitochondrial membrane, with a minor fraction imported into the intermembrane space and matrix.
   - Lausberg et al. (EGFP fusions) found that the signal peptide is *"required and sufficient for mitochondrial localization"*, with a matrix-like pattern.
3. **This lowers OXPHOS capacity and raises reactive oxygen species (ROS).**
   - In HAP1 knockout cells (in vitro), Lausberg et al. found complex I activity reduced by more than 20%, complex II reduced, complex V (ATP synthase) impaired, complexes III and IV normal, and more ROS at rest.
   - In Wong et al., *C2orf69* knockdown in iPSC-derived... (specifically ReNcell VM neurons) lowered mitochondrial membrane potential and reduced basal and maximal respiration, ATP production and spare capacity. Fibroblasts showed only a mild effect with more mitoSOX signal, which the authors describe as *"a mitochondrial defect that is cell type specific and more pronounced in neuronal lineages."*
   - In patient muscle, Lausberg patient III had *"a strong reduction in complex I activity"*. Wong F8 had subsarcolemmal mitochondrial accumulation and mild COX deficiency.
4. **In a parallel branch, loss of C2ORF69 lowers GBE1 protein and activity, causing polyglucosan (glycogen) accumulation.**
   - Two *C2orf69*-knockout HAP1 lines had about 50% less GBE1 protein (Wong, in vitro).
   - GBE1 activity was absent or reduced in tissues from Lausberg patients III–VI.
   - Patient muscle, liver and heart contained PAS-positive, diastase-resistant deposits, and electron microscopy of patient muscle showed polyglucosan bodies (human).
   - Knockout zebrafish muscle had PAS-positive aggregates (animal model).
   - How C2ORF69 controls GBE1 is not known.
5. **Energy failure in neurons and glia, and possibly polyglucosan accumulation, are thought to cause hypomyelination, progressive cerebral and cerebellar atrophy, microcephaly and epileptic encephalopathy.** This link is inferred.
   - Knockout zebrafish develop spontaneous fatal seizures and lower seizure thresholds when given pentylenetetrazole (PTZ). Nav1.1-family channel expression is normal, which argues against a Dravet-like mechanism.
6. **In a further branch, loss of C2ORF69 produces sterile inflammation, but the mechanism is unknown.**
   - Knockout fish brains show **constitutive CNS inflammation**, with *tnfa* about 9-fold higher and *il1b* and *tgfb* also raised, before seizures start (animal model).
   - Patient lymphocyte RNA-seq showed upregulated TNF-α and Fc-receptor signalling and OXPHOS genes (Lausberg; from a summary, partly unverified).
   - The authors propose that metabolic disturbance in immune cells, such as altered glycogen metabolism in macrophages, drives the inflammation. This is a hypothesis.
7. **Systemic inflammation, energy failure and polyglucosan accumulation are thought to cause the remaining clinical picture.** This is inferred. It includes recurrent fevers, raised CRP, arthritis or osteomyelitis, serositis, anemia, liver dysfunction, cardiac hypertrophy and failure to thrive, which in turn predispose to infection (pneumonia) and early death.

**Ontology suggestions.**
- **GO biological processes:** mitochondrial electron transport, NADH to ubiquinone (GO:0006120); mitochondrial respiratory chain complex I assembly (GO:0032981); glycogen biosynthetic process (GO:0005978); regulation of mitochondrial membrane potential (GO:0051881); inflammatory response (GO:0006954); central nervous system myelination (GO:0022010).
- **GO cellular components:** mitochondrial outer membrane (GO:0005741), mitochondrial matrix (GO:0005759), cytosol (GO:0005829).
- **Cell types:** neuron (CL:0000540), oligodendrocyte (CL:0000128), skeletal muscle fiber (CL:0008002), hepatocyte (CL:0000182), cardiac muscle cell (CL:0000746), monocyte/macrophage (CL:0000576 / CL:0000235), microglial cell (CL:0000129, inferred from the zebrafish neuroinflammation).
- **Chemical entities:** glycogen (CHEBI:28087), reactive oxygen species (CHEBI:26523), ATP (CHEBI:15422).

**Molecular profiling.**
- Lausberg et al. ran yeast two-hybrid screening and found 35 interactors, including BOLA3, SDHB, ETFA and CMPK2 (from a summary). They also did patient-cell transcriptomics.
- Lausberg et al. report APEX-MS data placing the protein in the matrix.
- No single-cell, spatial, proteomic or metabolomic datasets were found.

## 7. Anatomical structures affected

**Primary organs.**
- **Brain:** white matter, cerebral cortex, cerebellum and corpus callosum. UBERON:0000955, UBERON:0002316, UBERON:0002037, UBERON:0002336.
- **Immune system:** joints, bone and pericardium. UBERON:0000982, UBERON:0001474, UBERON:0002407.
- **Skeletal muscle:** UBERON:0001134.
- **Liver:** UBERON:0002107.

**Secondary organs.**
- **Heart:** UBERON:0000948. Hypertrophy, PAS-positive deposits.
- **Hematopoietic system:** anemia.
- **Lung:** UBERON:0002048. Pneumonia.
- **Thyroid and bone:** thyroid dysfunction, osteopenia.

**Distribution.** Findings are generalized and bilateral (diffuse hypomyelination, atrophy).

**Subcellular level.** Mitochondria (outer membrane, intermembrane space, matrix) and the cytosol, where glycogen and polyglucosan accumulate.

## 8. Temporal development

- **Onset:** congenital or neonatal to 4 months; median about 2–3 months in Wong Table 1. The Lausberg index patient had inflammation from about 2 months.
- **Course:** relentless neurodegeneration (secondary microcephaly, progressive leukoencephalopathy, worsening seizures) with episodic inflammatory flares.
- **Remission:** none spontaneous. Lausberg et al. report partial, treatment-dependent control of inflammation (see §12).
- **Window for intervention:** presumably early infancy, but this is undefined.
- **Staging:** no staging system exists.

## 9. Inheritance and population

- **Inheritance:** autosomal recessive (HP:0000007). Parents and siblings were heterozygous carriers.
- **Penetrance:** apparently complete for biallelic truncating variants.
- **Expressivity:** largely consistent and severe.
  - Werren et al. describe a phenotype that is mainly neurodevelopmental (regression, autism, hypertonia) and does not mention autoinflammation.
  - The 2024 abstract reports missense variants with "early-onset neurodegeneration and autoinflammation."
- **Anticipation:** none.
- **Germline mosaicism:** not reported.
- **Prevalence:** unknown, ultra-rare. Fewer than 20 genotyped patients have been published (about 12 + 8 + 1, plus the patients in the 2024 abstract).
- **Populations:** almost all reported families are of Middle Eastern, North African or South Asian origin and consanguineous: Turkey, Tunisia, Saudi Arabia, Iran, Egypt, Syria, Iraq (Wong), India (Werren).
- **Recurrent variant:** c.298del recurs in Turkish, Iranian and Iraqi families and in 4 Lausberg families. Haplotype analysis to test for a founder effect was not retrieved.
- **Sex ratio:** about 1:1. Wong et al. report 9 girls and 9 boys among the 18 additional children.
- **Carrier frequency:** not established. Truncating alleles are very rare in gnomAD.

## 10. Diagnostics

**Genetic testing.**
- Exome or genome sequencing was the diagnostic route in every published case. *C2orf69* is on the Genomics England PanelApp panel 539 (https://panelapp.genomicsengland.co.uk/panels/539/gene/C2orf69), with mode listed as biallelic.
- Single-gene or targeted testing is appropriate for familial variants and cascade testing.
- Mitochondrial DNA testing, chromosomal microarray and repeat-expansion testing are not informative for this gene.

**Supportive laboratory findings.**
- Raised CRP during flares
- Hypochromic microcytic anemia
- Transiently raised lactate
- Abnormal liver tests

**Tissue findings.**
- **Muscle biopsy:** PAS-positive, diastase-resistant polyglucosan; subsarcolemmal mitochondrial accumulation; COX-deficient fibres; mitochondrial disintegration on electron microscopy.
- **Enzyme assays:** reduced complex I (or complex I and IV) activity on respiratory chain testing; absent or reduced GBE1 activity in tissue.

**Imaging.** Brain MRI shows diffuse hypomyelination, cerebral and cerebellar atrophy, a thin or dysgenetic corpus callosum, and a Dandy–Walker variant. Lausberg et al. describe the findings as "remarkably consistent."

**Differential diagnosis.**
- **Glycogen storage disease type IV / *GBE1* deficiency (MIM 232500).** Four Lausberg patients were first suspected of GSD IV because of absent GBE1 activity; *GBE1* sequencing distinguishes the two.
- **Other COXPD types and Leigh syndrome.**
- **Hypomyelinating leukodystrophies.**
- **Monogenic autoinflammatory diseases:** for example CNO/CRMO-like disease and interferonopathies such as Aicardi–Goutières syndrome.
- **Developmental and epileptic encephalopathies**, including Dravet syndrome.

**Screening.** No newborn screening exists. Carrier and cascade testing is possible in families with a known variant.

## 11. Outcome and prognosis

- **Survival:** very poor. In Wong et al., 10 of 12 genotyped children had died at ages 9–32 months, and the other 2 were alive "in critical condition." All 8 untested siblings had died.
- **Causes of death:**
  - Wong cohort: pneumonia in 6, status epilepticus in 1, cardiac arrest in 1.
  - Lausberg index patient: *"died at the age of 2 years and 10 months from multiorgan failure."* Lausberg patients III, V and VI also died young.
- **Morbidity:** profound developmental disability, intractable epilepsy, cachexia or failure to thrive needing gastrostomy, recurrent infections and inflammation.
- **Prognostic factors:** no biomarkers have been validated. The milder or later-presenting phenotypes seen with the in-frame and missense variants have not been characterized.
- **Quality of life:** no QoL instrument data exist.

## 12. Treatment

There is no disease-specific or approved therapy, and no clinical trials were found.

**Reported or proposed measures (all from Lausberg et al., PMID 33945503; several points come from a summary of the full text):**
- **Glucocorticoids:** patient I was "partially responsive," with relapse when the dose was tapered. NCIT: Glucocorticoid.
- **ACTH:** used for epilepsy and *"also reduced the autoinflammation"* in patient I. NCIT: Corticotropin.
- **IL-1 receptor antagonist anakinra:** reportedly gave marked improvement in one patient (patient II), with less serositis and arthritis and normalized laboratory values. **I could not verify this verbatim; confirm it from the full text.** NCIT: Anakinra.
- **Proposed only:** GYS1 (glycogen synthase) inhibition, by analogy with polyglucosan disorders. Not tested.

**Supportive care.**
- Antiseizure medications
- Gastrostomy feeding (NCIT: Gastrostomy)
- Treatment of infections
- Physiotherapy and rehabilitation
- Palliative care

**Other approaches.** No pharmacogenomic data, and no gene, RNA or cell therapy programs were identified.

## 13. Prevention

- **Primary:** genetic counselling for consanguineous families. The recurrence risk is 25% per pregnancy for carrier couples. Carrier testing, prenatal diagnosis and preimplantation genetic testing are possible once the familial variants are known.
- **Secondary:** early molecular diagnosis in infants with encephalopathy, hypomyelination and recurrent sterile inflammation, especially with PAS-positive or GBE1-deficient biopsies.
- **Tertiary:** aggressive management of infection and pneumonia (the leading cause of death), seizure control, nutritional support, and anti-inflammatory therapy.
- **Not applicable:** vaccines or public-health measures specific to this disease.

## 14. Other species and natural disease

- **Animal disease:** no naturally occurring disease is reported. No OMIA search was retrieved.
- **Conservation:** Wong et al. found orthologs *"in most eukaryotic genomes, including that of unicellular phytoplankton"* (in metazoans, plants and *Emiliania huxleyi*), but none in fungi. The LY motif near residues 104–105 and the GXSXG motif are conserved in mouse, *Xenopus*, zebrafish and *Drosophila*.
- **Zebrafish ortholog:** *c2orf69*, chromosome 9 (NM_001077728.1; zgc:153521).
- **Mouse ortholog:** identifier not retrieved.
- **Zoonotic potential:** not applicable.

## 15. Model organisms

**Zebrafish (*Danio rerio*, NCBI Taxon 7955)** — Wong et al., PMID 34038740; ZFIN ZDB-PUB-210527-9.
- **Alleles:** CRISPR–Cas9 frameshift alleles c.112del (p.Thr38Glyfs\*38) and c.207del (p.Asn70Metfs\*6). Maternal-zygotic null fish were bred.
- **What the model reproduces:**
  - Growth retardation at 8 months.
  - Spontaneous epileptic seizures causing death at 8–10 months, with a fully penetrant lethal phenotype.
  - PTZ hypersensitivity in larvae and adults.
  - Constitutive brain inflammation (*tnfa*, *il1b*, *tgfb* up).
  - PAS-positive muscle aggregates and sarcomere disorganization.
  - Mildly weakened respiratory supercomplexes, with normal ETC assembly and enzyme activities.
- **Limitations:**
  - Lethality comes much later than in humans; the authors suggest warm-blooded tissues may be more sensitive.
  - Larval respiration is normal.
  - No systemic autoinflammatory syndrome was described.
  - Liver involvement was not reported.

**Cell models.**
- HAP1 *C2orf69*-knockout lines (Horizon HZGHC005743c010 and HZGHC005744c004). Both studies used HAP1 knockout cells.
- siRNA knockdown in BJ-TERT fibroblasts and differentiated ReNcell VM neurons.
- Patient fibroblasts and lymphocytes.

**Mouse.** No published *C2orf69* knockout mouse phenotype was found. IMPC and MGI were not checked.

---

### Key references
1. Lausberg E, Giesselmann S, Dewulf JP, et al. C2orf69 mutations disrupt mitochondrial function and cause a multisystem human disorder with recurring autoinflammation. *J Clin Invest.* 2021;131(12):e143078. PMID 33945503. doi:10.1172/JCI143078. https://pmc.ncbi.nlm.nih.gov/articles/PMC8203463
2. Wong HH, Seet SH, Maier M, et al. Loss of C2orf69 defines a fatal autoinflammatory syndrome in humans and zebrafish that evokes a glycogen storage-associated mitochondriopathy. *Am J Hum Genet.* 2021;108:1301. PMID 34038740. doi:10.1016/j.ajhg.2021.05.003. https://pmc.ncbi.nlm.nih.gov/articles/PMC8322802
3. Werren EA, Srinivasan VM, Gowda VK, et al. A novel biallelic frameshift variant in C2orf69 causing developmental regression, seizures, microcephaly, autistic features, and hypertonia. *Am J Med Genet A.* 2023;191:2446. PMID 37337918.
4. Oh Y, Yoon G, Maier M, Reversade B, et al. Novel biallelic missense variants in C2orf69 (COXPD53) with early-onset neurodegeneration and autoinflammation. *Genet Med Open* 2024;2 (poster P272; abstract only, not read). https://doaj.org/article/0c3457b103b34492827f462dbb0b1338
5. MedGen 1779083; MGI OMIM:619423; ClinVar Miner (MONDO 30378); Genomics England PanelApp panel 539; ESTHER COXPD53 page (https://bioweb.supagro.inrae.fr/ESTHER/disease/Combined%20oxidative%20phosphorylation%20deficiency-53%20%28COXPD53%29).

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 7 |
| Resolved | 7 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| References weighed for topical relevance | 7 |
| On topic | 5 |
| Off topic | 0 |

All extracted references resolved successfully.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 67 |
| Resolved | 56 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 11 |
| Terms whose name was checked | 30 |
| Terms named correctly | 14 |
| Terms named as a **different** term | 2 |
| Terms whose name is worth a second look | 14 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MONDO:0030378` (3 mentions) - the report calls it "MONDO"; MONDO calls it **combined oxidative phosphorylation deficiency 53**
- `CHEBI:28087` (1 mention) - the report calls it "Chemical entities:** glycogen"; CHEBI calls it **glycogen**

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `HP:0005484` (1 mention) - the report calls it "Secondary (postnatal) microcephaly"; HP calls it **Secondary microcephaly**
- `HP:0003429` (1 mention) - the report calls it "CNS hypomyelination / leukoencephalopathy"; HP calls it **CNS hypomyelination**
- `HP:0006989` (1 mention) - the report calls it "Dysgenesis of corpus callosum"; HP calls it **Dysplastic corpus callosum**, and lists "Dysgenesis of corpus callosum" among its other names
- `HP:0001252` (1 mention) - the report calls it "Muscular hypotonia"; HP calls it **Hypotonia**, and lists "Muscular hypotonia" among its other names
- `HP:0011227` (1 mention) - the report calls it "Elevated C-reactive protein"; HP calls it **Elevated circulating C-reactive protein concentration**, and lists "Elevated C-reactive protein level" among its other names
- `HP:0001369` (1 mention) - the report calls it "Inflammatory arthritis"; HP calls it **Arthritis**
- `HP:0002754` (1 mention) - the report calls it "Aseptic osteomyelitis"; HP calls it **Osteomyelitis**
- `HP:0003270` (1 mention) - the report calls it "Abdominal distension"; HP calls it **Abdominal distention**, and lists "Abdominal distension" among its other names
- `HP:0001410` (1 mention) - the report calls it "Lausberg: "hepatopathy" / liver dysfunction"; HP calls it **Decreased liver function**, and lists "Liver dysfunction" among its other names
- `HP:0001639` (1 mention) - the report calls it "Cardiac (biventricular) hypertrophy"; HP calls it **Hypertrophic cardiomyopathy**, and lists "Cardiomyopathy, hypertrophic" among its other names
- `HP:0002151` (1 mention) - the report calls it "Increased serum lactate"; HP calls it **Increased circulating lactate concentration**, and lists "Increased serum lactate" among its other names
- `HP:0006532` (1 mention) - the report calls it "Recurrent pneumonia / death from pneumonia"; HP calls it **Recurrent pneumonia**
- `GO:0005741` (1 mention) - the report calls it "GO cellular components:** mitochondrial outer membrane"; GO calls it **mitochondrial outer membrane**
- `CL:0000540` (1 mention) - the report calls it "Cell types:** neuron"; CL calls it **neuron**

### Terms the ontology service could not be reached for

10 term(s) could not be checked because the ontology service was unreachable (a timeout, 5xx, 408 or 429), not because anything looks wrong with them. Re-run when the service is reachable -- the label cache resumes, so only the unresolved terms are retried:

- `HP:0001701` (1 mention)
- `HP:0012311` (1 mention)
- `GO:0022010` (1 mention)
- `GO:0005759` (1 mention)
- `CL:0000128` (1 mention)
- `CL:0008002` (1 mention)
- `CL:0000746` (1 mention)
- `CL:0000235` (1 mention)
- `UBERON:0002316` (1 mention)
- `UBERON:0002037` (1 mention)

### Terms whose obsolescence could not be checked

7 term(s) resolved, so they exist, but the ontology service was unreachable for the deprecation check -- treat their obsolescence as unknown rather than clean, and re-run to confirm:

- `MONDO:0030378` (3 mentions)
- `CL:0000576` (1 mention)
- `CHEBI:15422` (1 mention)
- `UBERON:0000955` (1 mention)
- `UBERON:0001134` (1 mention)
- `UBERON:0002048` (1 mention)
- `HP:0000007` (1 mention)

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `OMIM`.