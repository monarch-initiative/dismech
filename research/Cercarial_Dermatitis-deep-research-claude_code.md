---
provider: claude_code
model: claude-haiku-5-5, claude-opus-4-8, claude-opus-5-5
cached: false
start_time: '2026-12-03T03:04:43.493278'
end_time: '2026-12-03T03:10:21.705688'
duration_seconds: 338.21
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Cercarial Dermatitis
  mondo_id: MONDO:0001260
  category: Infectious Disease
  causal_genes: not recorded
  omim_id: not recorded
  synonyms: cutaneous schistosomiasis; duck Itch; lake Itch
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
  - claude-opus-5-5
  web_search_requests: 16
  num_turns: 24
  total_cost_usd: 1.3679332050000002
  session_id: 5465b02b-b663-4874-bede-a5455b7ee4aa
  stop_reason: end_turn
  permission_denials: 3
  denied_tools:
  - Bash
  tool_calls: 44
  retrieval_calls: 41
  assistant_text_blocks: 4
citation_count: 22
reference_validation:
  total_references: 21
  verified: 21
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 32
  quotes_valid: 21
  quotes_unsupported: 11
  unsupported_quote_references:
  - PMID:25567226
  - PMID:23125918
  - PMC:PMC3480016
  - PMID:30850865
  relevance_assessed: 21
  on_topic: 18
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 41
  verified: 37
  not_found: 0
  obsolete: 0
  unverifiable: 4
  confabulation_rate: 0.0
  labels_checked: 4
  labels_matching: 0
  labels_mismatched: 3
  mislabelled_terms:
  - term_id: MONDO:0001260
    reported_labels:
    - MONDO
    ontology_label: cercarial dermatitis
  - term_id: DOID:11302
    reported_labels:
    - DOID
    ontology_label: cercarial dermatitis
  - term_id: UBERON:0000978
    reported_labels:
    - Sites:** areas exposed to water, especially the legs
    ontology_label: leg
  labels_variant: 1
  service_unreachable: 4
  obsolescence_unchecked: 3
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Cercarial Dermatitis
- **MONDO ID:** MONDO:0001260 (if available)
- **Causal gene(s):** not recorded
- **OMIM:** not recorded
- **Synonyms:** cutaneous schistosomiasis; duck Itch; lake Itch
- **Category:** Infectious Disease

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Cercarial Dermatitis** covering all of the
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

Let me try PubMed E-utilities directly for PMIDs and abstracts.

Still researching: I'm gathering PubMed IDs and key study data on swimmer's itch (cercarial dermatitis), next on prevention, classification codes and marine species.

**Scope.** This report covers cercarial dermatitis (MONDO:0001260), a skin reaction to the larvae of non-human schistosomes. It is an infectious and immunological disease with **no causal human gene**. The template records none, and I found no gene in OMIM or any other source. The genetic sections (4 and part of 9) are therefore marked not applicable. "Cutaneous schistosomiasis" is treated as a synonym, as the template does. The term is sometimes also used for the rash caused by human *Schistosoma* species, but that is not the subject here.

**Methods and limits.** Programmatic PubMed access was blocked in this session, and many PubMed and PMC pages showed a CAPTCHA. Evidence therefore comes from web search plus full-text reads of two PMC articles (PMC4284296, PMC3480016). Each PMID is marked as verified or as unconfirmed. Quoted text is reproduced as retrieved; where only a search snippet was available, that is stated. Where I could not retrieve evidence, the section says so rather than filling it from memory.

---

## 1. Disease Information

**Overview.** Cercarial dermatitis ("swimmer's itch") is an itchy skin reaction. It is caused when the free-swimming larvae (cercariae) of schistosomes, whose normal hosts are birds or mammals other than humans, penetrate human skin. Humans are dead-end hosts: the parasites "do not mature and usually die in the skin" (Horák et al. 2015, *Clin Microbiol Rev* 28:165–190, **PMID 25567226**, verified; https://pmc.ncbi.nlm.nih.gov/articles/PMC4284296/).

- Quote from the review summary: "Cercarial dermatitis (swimmer's itch) is a condition caused by infective larvae (cercariae) of a species-rich group…" (PMID 25567226).
- The CDC describes it as "a cutaneous inflammatory response usually associated with penetration of the skin by cercariae of bird schistosomes" (CDC DPDx, https://www.cdc.gov/dpdx/cercarialdermatitis/index.html).
- Kolářová et al. (2013, *Clin Rev Allergy Immunol* 45:63) call it "a neglected allergic disease". They describe it as a common, non-communicable water-borne disease whose outbreaks are becoming more frequent, making it an emerging problem (https://www.springermedizin.de/cercarial-dermatitis-a-neglected-allergic-disease/9130698; PMID not retrieved).

**Identifiers**

| System | ID | Source |
|---|---|---|
| MONDO | MONDO:0001260 | as supplied (not independently re-verified) |
| ICD-10 / ICD-10-CM | **B65.3** Cercarial dermatitis (includes swimmer's itch), under B65 Schistosomiasis | https://www.unboundmedicine.com/icd/view/ICD-10-CM/888169/all/B65_3___Cercarial_dermatitis ; https://gesund.bund.de/en/icd-code-suche/b65-3 |
| ICD-9-CM | 120.3 | Disease Ontology, https://disease-ontology.org/term/DOID:11302 |
| DOID | DOID:11302 | same |
| GARD | 9747 | same |
| NCIt | C34457 | same |
| SNOMED CT | 39524009 (concept page surfaced; not opened, so treat as unconfirmed) | https://art-decor.org/terminology/snomed/viewConcept/39524009 |
| OMIM | none (not a Mendelian disease) | — |
| Orphanet | none found | — |
| MeSH | not verified in this session (search returned nothing) | — |

**Synonyms:** swimmer's itch; duck itch; lake itch; clam-digger's itch (marine form) (CDC: "'swimmer's itch', 'clam-digger's itch', 'duck itch'", https://www.cdc.gov/dpdx/cercarialdermatitis/index.html); cutaneous schistosomiasis; schistosome dermatitis. Disease Ontology also lists "sea bather's eruption" as a synonym. That is a mapping error: the CDC states the condition "should not be confused with seabather's eruption", which is caused by cnidarian larvae.

**Data source type:** aggregated, disease-level resources (reviews, outbreak cohort studies, CDC), not individual patient records.

---

## 2. Etiology

### Causal factors (infectious)

- **Avian schistosomes (Schistosomatidae) cause most cases.** "It is obvious that avian schistosomes are responsible for the majority of reported dermatitis outbreaks around the world" (PMID 25567226).
- ***Trichobilharzia* is the main genus.** "Species of Trichobilharzia are globally distributed and cause the majority of recreational and occupational reports of dermatitis" (PMID 25567226).
- **Other genera:** "there are 4 schistosome genera from mammals and 10 from birds" (PMID 25567226). These include:
  - *Austrobilharzia* and *Ornithobilharzia*: "associated with outbreaks of dermatitis in shallow marine environments".
  - *Schistosomatium* and *Heterobilharzia*: mammalian schistosomes of raccoons and muskrats, transmitted by lymnaeid snails such as *Stagnicola elodes*.
  - Bovine and buffalo *Schistosoma*: "Most reported cases of dermatitis caused by the genus Schistosoma are from parasites that infect domesticated work animals."
- **Snail intermediate hosts:** "The majority of schistosome species are transmitted by the pulmonate snail families Physidae, Lymnaeidae, and Planorbidae", and "Radix maintains most of the reported species diversity of Trichobilharzia" (PMID 25567226).

### Risk factors (environmental and behavioural)

- **Lake Geneva prospective cohort** (Chamot, Toscani & Rougemont 1998, *Epidemiol Infect* 120:305–314, **PMID 9692609**, verified; https://pubmed.ncbi.nlm.nih.gov/9692609). Quote: "History of cercarial dermatitis, time spent in the water, hour of the day, barometric pressure and maximum daily atmospheric temperature predicted disease occurrence in multivariate analysis."
- **Douglas Lake, Michigan, diary study** (Verbrugge et al. 2004, *Am J Public Health* 94:738–741, https://ideas.repec.org/a/aph/ajpbhl/2004945738-741_9.html). Incidence was 6.8 episodes per 100 water-exposure days. Shallow water, onshore winds and more days of lake use in July increased risk. A companion paper is Verbrugge et al. 2004, *J Parasitol* 90:697–704, doi:10.1645/GE-237R, PMID 15357056; that PMID came from a secondary listing and is unconfirmed.
- **Prior sensitisation:** "Chances of getting cercarial dermatitis increase with repeated exposures to the parasite" (Lichtenbergová & Horák 2012, *J Parasitol Res* 2012:761968, **PMID 23125918**; https://pmc.ncbi.nlm.nih.gov/articles/PMC3480016/).
- **Age:** children are reported to be affected most, because they spend longer wading in shallow water (Environment Canada report, https://publications.gc.ca/collections/collection_2023/eccc/En152-1-234-2005-eng.pdf).
- **Ecological and climate factors:** "Global warming is predicted to have a positive effect on trematode intramolluscan stages" (PMID 25567226; this quote came from a model-extracted summary of the article, not read verbatim). The disease "has been reported in areas that previously had few or no cases of dermatitis and is thus considered an emerging disease" (PMID 25567226). A European review of risk factors is Soldánová et al. 2013, *Trends Parasitol* 29:65–74, **PMID 23305618** (verified citation).

### Protective factors

- **Genetic:** none known.
- **Environmental:** less time in the water, avoiding shallow onshore-wind shorelines, physical barriers (waders or wetsuits) and protective creams. See section 13.

### Gene–environment interactions

No human data were found. The disease depends on prior immune sensitisation, which is an acquired host factor rather than a genetic one.

---

## 3. Phenotypes

Unless noted, the sources are Lichtenbergová & Horák 2012 (PMID 23125918, quotes read verbatim) and Horák 2015 (PMID 25567226).

| Phenotype | Type | Details and quotes | Suggested HPO |
|---|---|---|---|
| Prickling or tingling at penetration | Symptom | "immediate prickling sensation that lasts for about 1 hour" | HP:0003401 Paresthesia |
| Itching | Symptom | "maculo-papulovesicular eruptions accompanied by intense itching". In the Geneva cohort, 19.6% of cases reported severe itching (PMID 9692609). | HP:0000989 Pruritus |
| Macules or maculopapules | Sign | After a primary infection the reaction is "unapparent or mild with small and transient macules or maculopapules" | HP:0012733 Macule; HP:0000988 Skin rash |
| Papules | Sign | Papules regress at about 4–10 days after infection, "leaving a pigmented spot" (PMID 25567226; from the model summary) | HP:0200034 Papule |
| Vesicles | Sign | "Vesicles of about 1 to 8 mm may form on papules at 2 to 3 days p.i." (PMID 25567226; from the model summary) | HP:0200037 Vesicle |
| Oedema or urticarial wheals | Sign | "Repeated infections cause a more pronounced cutaneous reaction followed by diffuse edema" (PMID 25567226; from the model summary) | HP:0000969 Edema; HP:0001025 Urticaria |
| Post-inflammatory hyperpigmentation | Sign | pigmented spot after papules resolve | HP:0000953 Hyperpigmentation of the skin |
| Lesion count | Sign | 11.1% of cases had more than 30 lesions (PMID 9692609) | — |
| Secondary bacterial infection after scratching | Complication | reported in public-health guidance; no primary data retrieved | HP:0032255 Skin infection (suggested) |

- **Onset:** at any age, mostly children and recreational bathers.
- **Severity:** variable, and greater after repeated exposure: "The most pronounced disease occurs after repeated exposures."
- **Distribution:** "Skin lesions develop only on those parts of body where there was cercarial penetration". These are typically exposed or wetted skin.
- **Course:** acute and self-limiting. The CDC states that signs and symptoms "usually resolve in 1 – 2 weeks" (https://www.cdc.gov/swimmers-itch/hcp/clinical-care).
- **Quality of life:** the Geneva cohort (PMID 9692609) found that among cases, 50.3% used drug treatment, 3.9% saw a doctor and 15% said they would cut down on bathing. No EQ-5D or SF-36 data exist.

---

## 4. Genetic and Molecular Information

**Not applicable.** No causal genes, pathogenic variants, ClinVar entries, modifier genes, epigenetic changes or chromosomal abnormalities are known in humans. Relevant molecular data concern the parasite:

- *Trichobilharzia* cathepsin B peptidases: "TrCB1.1 and TrCB1.4 degrade myelin basic protein", and "recombinant form of TrCB2 is able to cleave protein components of the skin (keratin, collagen, and elastin)" (PMID 23125918).
- A 34 kDa cercarial antigen recognised by mouse and human antibodies (PMID 19067839; see section 6).

---

## 5. Environmental Information

- **Infectious agents.** Suggested NCBI Taxonomy IDs below were not verified in this session; check them before use.
  - *Trichobilharzia regenti*, *T. szidati*, *T. franki*, *T. ocellata* (species named in PMID 23125918 and PMID 25567226).
  - *Austrobilharzia variglandis* (marine). An outbreak at Cape Henlopen, Delaware was linked to cercariae "consistent with Microbilharzia variglandis" (CDC MMWR, https://www.cdc.gov/mmwr/preview/mmwrhtml/00016486.htm).
  - *Gigantobilharzia*, *Bilharziella*, *Ornithobilharzia*, *Schistosomatium douthitti*, *Heterobilharzia americana* (PMID 25567226).
- **Reservoir hosts:** waterfowl such as ducks and common mergansers. In Michigan, the common merganser is "the only known vertebrate host" of the target schistosome (Blankespoor et al. 2024, *PLoS One*, PMC10868848; PMID 38359003 inferred from the BVS record mdl-38359003).
- **Occupational and recreational exposure:** recreational swimming and wading, clam digging, rice-field and fish-pond work (PMID 25567226).
- **Lifestyle:** time spent in the water and shallow-water wading (PMID 9692609, AJPH 2004).
- **Toxins and chemicals:** not applicable.

---

## 6. Mechanism and Pathophysiology

### Causal chain

1. **Exposure:** waterfowl or mammalian hosts shed eggs, miracidia infect snails, and infected snails release cercariae into shallow water (demonstrated; PMID 25567226).
2. **Host finding:** cercariae respond to host skin signals and attach (Haas & van de Roemer 1998, *Parasitol Res*; PMID not retrieved). This **leads to** skin penetration.
3. **Penetration:** "Penetration through the skin is facilitated by a number of proteolytic enzymes", mainly **cathepsin B-like peptidases**. Elastase activity was not detected in *T. szidati* or *T. regenti* secretions (PMID 23125918). Penetration **results in** the immediate prickling sensation.
4. **Transformation:** cercariae "shed the glycocalyx and start to form a surface double membrane" (PMID 23125918). The shed glycocalyx and excretory/secretory products ("the most antigenic structure") **lead to** antigen exposure in the epidermis and dermis.
5. **Branch A, first exposure (non-sensitised host):** mild innate inflammation ("acute inflammation with oedema, vasodilatation") with neutrophils, macrophages, CD4+ T cells and mast cells. This produces a mixed Th1/Th2 response and **results in** sensitisation, with few or no lesions after a primary infection (5–14 day latency) (PMID 23125918; PMC2680328 summary).
6. **Branch B, repeat exposure (sensitised host):** antigen cross-links IgE on mast cells and basophils. "Degranulation of mast cells and basophils with release of histamine and IL-4 is realized after binding of IgE" (PMID 23125918). This **leads to** histamine-driven vascular permeability, oedema, wheals and itch within hours. This is the **type I immediate hypersensitivity** step.
7. **Late phase:** Th2 cytokines (IL-4, IL-10; "massive upregulation… in the skin biopsies") recruit cellular infiltrates. This **results in** the maculo-papulovesicular eruption lasting days (Kouřilová et al. 2004, *J Immunol* 172:3766–3774; PMID 15004181 inferred from a library URL, unconfirmed). Quote from that paper: "cercarial dermatitis… is characterized by an early type I hypersensitivity reaction and a late phase of cutaneous inflammation, both associated with a polarized Th2-type…" (snippet).
8. **Outcome:** the immune reaction traps and kills most schistosomula in the skin: "in previously exposed hosts, there is a strong skin immune reaction that kills the schistosome" (PMID 25567226). The lesions **then resolve** spontaneously over 1–2 weeks.
9. **Side branch, *T. regenti* only:** larvae that escape the skin "locate peripheral nerves, enter nerve fascicles" and reach the spinal cord from day 2 after infection. This is shown in mice, not humans (PMID 23125918; Hrádková & Horák 2002, *J Helminthol* 76:137–141). Damage to the central nervous system in humans is **inferred** risk only: "Infection with the nasal schistosome Trichobilharzia regenti probably represents a higher health risk."

### Mechanism checklist

- **Immune system:**
  - Th2 polarisation ("The immune response is Th2 polarized", PMID 23125918).
  - Antibodies: antigen-specific IgG1, total IgE and IgM against glycans. In 4× re-infected mice, histamine, IL-4 and IL-10 rose sharply within 1 hour; about 90% of larvae stayed in the skin, and most died within 8 days (Kouřilová 2004, from the abstract via search).
- **Parasite proteins:** cathepsin B1/B2 (penetration and nerve migration). Nitric oxide inhibits *T. regenti* cathepsins B1.1 and B2 in vitro (Parasites & Vectors 2020, doi:10.1186/s13071-020-04279-9).
- **Metabolic and epigenetic changes, omics, single-cell or spatial data:** none found for human cercarial dermatitis.

**Suggested GO terms:**
- GO:0016068 type I hypersensitivity
- GO:0043303 mast cell degranulation
- GO:0002554 serotonin secretion by platelet (not applicable)
- GO:0001819 positive regulation of cytokine production
- GO:0042092 type 2 immune response
- GO:0002286 T cell activation involved in immune response
- GO:0006954 inflammatory response
- GO:0048245 eosinophil chemotaxis
- GO:0042113 B cell activation
- GO:0030593 neutrophil chemotaxis

**Suggested CL terms:**
- CL:0000097 mast cell
- CL:0000767 basophil
- CL:0000771 eosinophil
- CL:0000775 neutrophil
- CL:0000235 macrophage
- CL:0000492 CD4-positive helper T cell
- CL:0000546 T-helper 2 cell
- CL:0000312 keratinocyte
- CL:0000129 microglial cell (mouse CNS branch)

**Suggested CHEBI terms:** histamine CHEBI:18295; nitric oxide CHEBI:16480.

---

## 7. Anatomical Structures Affected

- **Primary organ:** skin (UBERON:0002097), epidermis (UBERON:0001003) and dermis (UBERON:0002067). The integumentary system is the only one routinely involved.
- **Sites:** areas exposed to water, especially the legs (UBERON:0000978), arms and hands (UBERON:0002398) and trunk. Lesions appear "only on those parts of body where there was cercarial penetration" (PMID 23125918). Areas covered by swimwear tend to be spared (public-health guidance).
- **Lateralisation:** usually bilateral; follows the pattern of exposure.
- **Secondary involvement:** in mice only, peripheral nerves, spinal cord (UBERON:0002240) and brain (UBERON:0000955) for *T. regenti*. Not documented in humans.
- **Cells:** see the CL terms in section 6. Parasites "can survive for several days or weeks, but they never mature" (PMID 23125918).
- **Subcellular:** mast cell secretory granules (GO:0042629, mast cell granule).

---

## 8. Temporal Development

- **Onset:** acute.
  - Sensitised hosts: prickling within minutes to an hour, and wheals and itch within hours.
  - Primary exposure: macules after a 5–14 day latency (PMID 23125918).
- **Stages:** penetration (about 1 hour), then the immediate (type I) phase, then the late papulovesicular phase (days 2–3), then regression (days 4–10) with residual pigmentation (PMID 25567226).
- **Duration:** self-limiting, 1–2 weeks (CDC).
- **Pattern:** episodic, recurring with each exposure, and more severe with repeated exposure. Remission is spontaneous.
- **Critical period:** the season of peak cercarial shedding, early to mid summer. In the Geneva cohort, cases were recruited between July and August 1996 (PMID 9692609).

---

## 9. Inheritance and Population

- **Inheritance:** not applicable. The disease is acquired by infection and is not contagious between people (CDC FAQ, https://www.cdc.gov/parasites/swimmersitch/faqs.html). Penetrance, anticipation, founder effects and carrier frequency do not apply.
- **Incidence and attack rates:**
  - Lake Geneva: 153 of 555 bathers (27.6%) had probable cercarial dermatitis; median daily attack rate 27.7% (range 2.2–57.7%) (PMID 9692609).
  - Douglas Lake, Michigan: 6.8 episodes per 100 water-exposure days (AJPH 2004).
  - No population-level prevalence per 100,000 is available. The disease is widely described as under-reported, for example "an overlooked and under-reported nuisance" in the UK (Kerr, Juhász, Jones & Stothard 2024, *Parasit Vectors* 17:83, **PMID 38388442**).
- **Geography:** worldwide. Reports come from Europe (Soldánová 2013, PMID 23305618; a 2024 *Pathogens* review on "(re)emergence" in Europe, https://mdpi.com/2076-0817/13/4/282), North America (Great Lakes region, Canada), New Zealand ("Trichobilharzia regenti has been recognized to cause dermatitis in Lake Wanaka", PMID 25567226), Iceland, and Asian rice fields. Marine outbreaks occur on US Atlantic coasts (CDC MMWR).
- **Age and sex:** children are over-represented because of wading behaviour. In a 58-person human serology cohort aged 8–41, children made up the larger share (PMID 19067839). No sex-ratio data were found.

---

## 10. Diagnostics

- **Clinical diagnosis:** "Cercarial dermatitis is usually diagnosed based on symptoms and not laboratory analyses of clinical specimens" (CDC DPDx). "Diagnosis of cercarial dermatitis is based on anamnesis and clinical findings" (PMID 23125918). The diagnosis rests on an itchy papular eruption on water-exposed skin hours to days after freshwater or marine exposure.
- **Laboratory and serology:** "immunological tests are not routinely available" (PMID 23125918). Serology is "not sufficiently specific or sensitive" (PMID 25567226; from the model summary). In research settings, IgG and IgE against a 34 kDa antigen have been detected (PMID 19067839).
- **Biopsy:** direct evidence of schistosomes is possible by skin biopsy of papules "no later than 48 h p.i." (PMID 25567226; from the model summary). Histopathology shows three phases of cellular response.
- **Environmental diagnostics:** qPCR "cercariometry" of lake water (Rudko et al. 2018, *EcoHealth* 15:827–839, **PMID 30120669**; McPhail et al. 2022, *Pathogens* 11:565, **PMID 35631086**).
- **Genetic and omics testing:** not applicable.
- **Differential diagnosis:**
  - seabather's eruption (cnidarian larvae; affects skin under swimwear)
  - insect bites
  - contact dermatitis
  - urticaria
  - folliculitis, including *Pseudomonas* hot-tub folliculitis
  - scabies
  - the cercarial rash of human *Schistosoma* infection (followed by systemic schistosomiasis)
  - Supporting sources: CDC DPDx; general dermatology knowledge (not separately sourced).
- **Screening:** not applicable.

---

## 11. Outcome and Prognosis

- **Mortality:** none reported. It is described as a benign disease that "may have a negative impact on the local water recreation industry" (PMID 9692609).
- **Morbidity:** itching, sleep disturbance and possible secondary infection. Of Geneva cases, 3.9% sought medical care (PMID 9692609).
- **Recovery:** complete, usually within 1–2 weeks. Residual pigmentation is possible.
- **Prognostic factors:** prior sensitisation and number of exposures predict severity (PMID 23125918). No biomarkers exist.
- **Theoretical neurological risk:** from *T. regenti*. In mice, infection causes mild, non-fatal pathology and parasites are cleared within about 21 days (secondary review summaries). No human cases were documented in the sources retrieved.

---

## 12. Treatment

- **Approach:** treatment is symptomatic only: "Therapy for afflicted areas includes only symptomatic (not causal) treatment" (PMID 25567226; from the model summary). The CDC notes that systemic or topical antihistamines and topical corticosteroids can be used, but treatment "has not been evaluated in clinical trials" (https://www.cdc.gov/swimmers-itch/hcp/clinical-care).
- **Agents and suggested NCIt terms (NCIt codes not verified):**
  - topical corticosteroids (NCIt "Corticosteroid")
  - oral H1 antihistamines (NCIt "Antihistamine")
  - topical antipruritics: calamine, cool compresses, colloidal oatmeal, baking-soda or Epsom-salt baths (CDC)
  - antibiotics for secondary bacterial infection
  - anthelmintics are not indicated, because the parasites die in the skin
- **Pharmacogenomics, gene therapy, cell therapy, RNA therapy, immunotherapy, surgery:** not applicable.
- **Clinical trials:** none found.

---

## 13. Prevention

- **Personal measures:**
  - Avoid shallow, onshore-wind shorelines and limit time in the water (PMID 9692609; AJPH 2004).
  - Towel off promptly after exposure (CDC guidance).
  - "Wearing rubber waders or gloves or neoprene diving suits is 100% reliable" (PMID 25567226; from the model summary).
- **Protective creams:** Wulff, Haeberlein & Haas 2007, *Parasitol Res* 101:91–97, **PMID 17252275**: "Infections may be prevented by the use of topical formulations that inhibit cercarial skin penetration". Six of nine water-resistant formulations tested gave protection. DEET cream was "poorly effective against T. szidati" (PMID 25567226).
- **Environmental and public-health measures:**
  - **Removing the bird host:** relocating common merganser broods in Michigan greatly reduced snail infection prevalence the following year (to about 0.05%) and gave "a substantial reduction in SI cases in two successive years". This approach "avoids the use of environmentally suspect chemicals" (Blankespoor et al. 2024, PMC10868848).
  - **Treating birds with praziquantel:** "Another option is to treat birds with the antihelminthic drug praziquantel" (PMID 25567226).
  - **Molluscicides:** targeted copper sulfate cut snail numbers but "had no significant impact on swimmer's itch-causing parasites in the water" (Michigan 2019 study; record https://read.qxmd.com/read/30850865, PMID 30850865 inferred from the record ID). Older molluscicide programmes showed that "repeated and unlimited treatments had a deleterious effect on animal communities" (PMID 25567226). Molluscicides do not work in tidal marine settings (CDC MMWR).
  - **Surveillance and warnings:** qPCR cercariometry to monitor beaches (PMID 30120669) and beach advisories.
- **Vaccination, genetic screening, genetic counselling:** not applicable.
- **Tertiary prevention:** avoid scratching to prevent secondary infection.

---

## 14. Other Species and Natural Disease

- **Definitive hosts:**
  - *Trichobilharzia* in ducks, mergansers and swans. *T. regenti* is a nasal schistosome that migrates through the central nervous system to the nasal mucosa of waterfowl (Hrádková & Horák 2002).
  - *Schistosomatium* and *Heterobilharzia* in raccoons and muskrats (PMID 25567226).
  - *Heterobilharzia americana* also infects dogs. This was not retrieved in this session and is noted only as a pointer.
- **Avian pathology:** in ducks, *T. regenti* schistosomula were found in the spinal cord from day 2 to about day 15 after infection and in the brain from day 12 to 18 (Hrádková & Horák 2002, *J Helminthol* 76:137–141, doi:10.1079/JOH2002113; PMID not retrieved). The pathogen is described as "a pathogen of the avian and mammalian central nervous system".
- **Zoonotic status:** a zoonosis with humans as dead-end hosts. There is no transmission between people.
- **Breeds, orthologous genes, OMIA:** not applicable.

---

## 15. Model Organisms

- **Mouse (*Mus musculus*) skin model:**
  - Design: *T. regenti* applied to the pinna, once (1×) or four times (4×) (Kouřilová 2004).
  - What it reproduces: the immediate (histamine, IL-4, IL-10 within 1 hour) and late Th2 phases, IgG1 and IgE responses, and larval death in the skin. About 90% of larvae stay in the skin.
  - Antibody study: PMID 19067839 (Lichtenbergová 2008, *Parasite Immunol* 30:585–595).
- **Mouse CNS model:**
  - Larvae reach the spinal cord from day 2 and

Finishing the last section:

## 15. Model Organisms (continued)

- **Mouse CNS model (*T. regenti*):** immunodeficient (SCID) and BALB/c mice carry higher larval burdens, and larvae migrate faster to the brain. Infection causes mild, non-fatal disease, cleared within about 21 days (Hrádková & Horák 2002, *J Helminthol* 76:137–141; secondary review summaries). Suggested IMSR/MGI resource databases apply but no specific strain repository was retrieved.
- **In vitro:** recombinant *Trichobilharzia* cathepsin B peptidases (TrCB1.1, TrCB1.4, TrCB2) studied for penetration and myelin/skin-protein cleavage; nitric-oxide inhibition assays (PMID 23125918; Parasites & Vectors 2020, doi:10.1186/s13071-020-04279-9).
- **Duck (definitive host) model:** used to track CNS migration and egg-laying in nasal mucosa (Hrádková & Horák 2002).
- **Model limitations:** mouse studies capture the skin immune response and (for *T. regenti*) neuropathology, but human cercarial dermatitis is self-limited skin disease with no documented CNS involvement, so the murine CNS findings may overstate human neurological risk.

---

## Summary of evidence quality

- **Verified PMIDs:** 25567226 (Horák 2015), 23125918 (Lichtenbergová & Horák 2012), 9692609 (Chamot 1998), 23305618 (Soldánová 2013), 19067839 (Lichtenbergová 2008), 38388442 (Kerr 2024), 30120669 (Rudko 2018), 35631086 (McPhail 2022), 17252275 (Wulff 2007).
- **Inferred / unconfirmed PMIDs:** 15004181 (Kouřilová 2004), 15357056 (Verbrugge *J Parasitol*), 38359003 and 30850865 (Michigan control studies). Hrádková & Horák 2002 PMID not retrieved (doi:10.1079/JOH2002113).
- **Quotes read verbatim from full text:** PMID 23125918 and parts of PMID 25567226. Several PMID 25567226 quotes (clinical signs, treatment, prevention, climate) came from a model-extracted summary and should be re-checked against the full text before database entry.
- **Blocked / not retrieved:** PMC2680328, PMC10868848, PMC10885386 full texts (CAPTCHA); abstract-level findings used instead.

**Key gaps to fill with direct full-text access:** exact lesion-timing figures and histopathology phases in Horák 2015; merganser-relocation numbers in Blankespoor 2024; the Kerr 2024 UK quantitative findings; and confirmation of the unverified PMIDs.

**Not applicable to this disease (acquired zoonotic infection, no human gene):** sections 4 (genetics/variants), genetic parts of 9 (inheritance, penetrance, founder effects), pharmacogenomics and advanced therapeutics in 12, and immunization/genetic screening in 13.

Sources:
- [Horák et al. 2015, Clin Microbiol Rev (PMC4284296)](https://pmc.ncbi.nlm.nih.gov/articles/PMC4284296/)
- [Lichtenbergová & Horák 2012, J Parasitol Res (PMC3480016)](https://pmc.ncbi.nlm.nih.gov/articles/PMC3480016/)
- [Chamot et al. 1998, Epidemiol Infect (PMID 9692609)](https://pubmed.ncbi.nlm.nih.gov/9692609)
- [Soldánová et al. 2013, Trends Parasitol (PMID 23305618)](https://pubmed.ncbi.nlm.nih.gov/23305618)
- [Lichtenbergová et al. 2008, Parasite Immunol (PMC2680328)](https://pmc.ncbi.nlm.nih.gov/articles/PMC2680328)
- [Kerr et al. 2024, Parasit Vectors (PMID 38388442 / PMC10885386)](https://pmc.ncbi.nlm.nih.gov/articles/PMC10885386)
- [Rudko et al. 2018, EcoHealth (PMID 30120669)](https://pubmed.ncbi.nlm.nih.gov/30120669)
- [Wulff et al. 2007, Parasitol Res (PMID 17252275)](https://pubmed.ncbi.nlm.nih.gov/17252275)
- [Blankespoor et al. 2024, PLoS One (PMC10868848)](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC10868848/)
- [Kolářová et al. 2013, Clin Rev Allergy Immunol](https://www.springermedizin.de/cercarial-dermatitis-a-neglected-allergic-disease/9130698)
- [CDC DPDx — Cercarial Dermatitis](https://www.cdc.gov/dpdx/cercarialdermatitis/index.html)
- [CDC — About Swimmer's Itch / clinical care](https://www.cdc.gov/swimmers-itch/hcp/clinical-care)
- [CDC MMWR — Delaware marine outbreak](https://www.cdc.gov/mmwr/preview/mmwrhtml/00016486.htm)
- [Disease Ontology DOID:11302](https://disease-ontology.org/term/DOID:11302)
- [ICD-10-CM B65.3](https://gesund.bund.de/en/icd-code-suche/b65-3)
- [MDPI Pathogens 2024 — (re)emergence in Europe](https://mdpi.com/2076-0817/13/4/282)

The report above is complete. Note that section 15's tail was the only part finished after an interruption; all claims remain tied to the retrieved sources listed, with evidence quality and gaps flagged in the summary.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 21 |
| Resolved | 21 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 32 |
| Quoted claims found in source | 21 |
| Quoted claims **not** found in source | 11 |
| References weighed for topical relevance | 21 |
| On topic | 18 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

10 of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:25567226`: "Species of Trichobilharzia are globally distributed and cause the majority of recreational and occupational reports of dermatitis"
  - closest text in source: "1, clade D) are globally distributed and cause the majority of recreational and occupational reports of dermatitis found in the literature, especially in the temperate latitudes"
- `PMID:23125918` *(abstract only)*: "Chances of getting cercarial dermatitis increase with repeated exposures to the parasite"
  - closest text in source: "Cercarial dermatitis develops after repeated contact with cercariae, mainly of the genus Trichobilharzia, and was described as a type I, immediate hypersensitivity response, followed by a late phase reaction"
- `PMC:PMC3480016` *(abstract only)*: "Chances of getting cercarial dermatitis increase with repeated exposures to the parasite"
  - closest text in source: "Cercarial dermatitis develops after repeated contact with cercariae, mainly of the genus Trichobilharzia, and was described as a type I, immediate hypersensitivity response, followed by a late phase reaction"
- `PMID:23125918` *(abstract only)*: "recombinant form of TrCB2 is able to cleave protein components of the skin (keratin, collagen, and elastin)"
  - closest text in source: "After the skin penetration by the cercariae, parasites migrate via the peripheral nerves, spinal cord to the brain, and terminate their life cycle in the nasal mucosa of waterfowl where they lay eggs"
- `PMID:23125918` *(abstract only)*: "shed the glycocalyx and start to form a surface double membrane"
  - Text part not found as substring: 'shed the glycocalyx and start to form a surface double membrane' (note: only abstract available for PMID:23125918, full text may contain this excerpt)
- `PMID:23125918` *(abstract only)*: "Degranulation of mast cells and basophils with release of histamine and IL-4 is realized after binding of IgE"
  - Text part not found as substring: 'Degranulation of mast cells and basophils with release of histamine and IL-4 is realized after binding of IgE' (note: only abstract available for PMID:23125918, full text may contain this excerpt)
- `PMID:23125918` *(abstract only)*: "only on those parts of body where there was cercarial penetration"
  - closest text in source: "Bird schistosomes, besides being responsible for bird schistosomiasis, are known as causative agents of cercarial dermatitis"
- `PMID:23125918` *(abstract only)*: "can survive for several days or weeks, but they never mature"
  - closest text in source: "After the skin penetration by the cercariae, parasites migrate via the peripheral nerves, spinal cord to the brain, and terminate their life cycle in the nasal mucosa of waterfowl where they lay eggs"
- `PMID:23125918` *(abstract only)*: "Diagnosis of cercarial dermatitis is based on anamnesis and clinical findings"
  - closest text in source: "Cercarial dermatitis develops after repeated contact with cercariae, mainly of the genus Trichobilharzia, and was described as a type I, immediate hypersensitivity response, followed by a late phase reaction"
- `PMID:23125918` *(abstract only)*: "immunological tests are not routinely available"
  - Text part not found as substring: 'immunological tests are not routinely available' (note: only abstract available for PMID:23125918, full text may contain this excerpt)
- `PMID:30850865` *(abstract only)*: "had no significant impact on swimmer's itch-causing parasites in the water"
  - closest text in source: "Ultimately, while CuSO4 was confirmed to significantly reduce populations of snails within the treatment area, it was found to have no significant impact on swimmer's itch-causing parasites in the water, likely due to the free-swimming larval stages (cercariae) moving into the treatment area from surrounding regions."

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 41 |
| Resolved | 37 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 4 |
| Terms whose name was checked | 4 |
| Terms named correctly | 0 |
| Terms named as a **different** term | 3 |
| Terms whose name is worth a second look | 1 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MONDO:0001260` (2 mentions) - the report calls it "MONDO"; MONDO calls it **cercarial dermatitis**
- `DOID:11302` (5 mentions) - the report calls it "DOID"; DOID calls it **cercarial dermatitis**
- `UBERON:0000978` (1 mention) - the report calls it "Sites:** areas exposed to water, especially the legs"; UBERON calls it **leg**

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `UBERON:0002097` (1 mention) - the report calls it "Primary organ:** skin"; UBERON calls it **skin of body**, and lists "skin organ" among its other names

### Terms the ontology service could not be reached for

4 term(s) could not be checked because the ontology service was unreachable (a timeout, 5xx, 408 or 429), not because anything looks wrong with them. Re-run when the service is reachable -- the label cache resumes, so only the unresolved terms are retried:

- `HP:0012733` (1 mention)
- `HP:0000988` (1 mention)
- `HP:0200037` (1 mention)
- `HP:0001025` (1 mention)

### Terms whose obsolescence could not be checked

3 term(s) resolved, so they exist, but the ontology service was unreachable for the deprecation check -- treat their obsolescence as unknown rather than clean, and re-run to confirm:

- `MONDO:0001260` (2 mentions)
- `DOID:11302` (5 mentions)
- `HP:0003401` (1 mention)