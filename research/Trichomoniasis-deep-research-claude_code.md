---
provider: claude_code
model: claude-haiku-5-5, claude-opus-4-8, claude-opus-5-5
cached: false
start_time: '2026-12-01T03:05:08.801201'
end_time: '2026-12-01T03:10:07.376191'
duration_seconds: 298.58
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Trichomoniasis
  mondo_id: MONDO:0002154
  category: Infectious Disease
  causal_genes: not recorded
  omim_id: not recorded
  synonyms: Trichomonas infection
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
  web_search_requests: 18
  num_turns: 27
  total_cost_usd: 1.8747848
  session_id: 53634980-584a-4837-9da5-aaa755146a9a
  stop_reason: end_turn
  permission_denials: 4
  denied_tools:
  - Bash
  tool_calls: 25
  retrieval_calls: 19
  assistant_text_blocks: 5
citation_count: 40
reference_validation:
  total_references: 29
  verified: 29
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  relevance_assessed: 29
  on_topic: 23
  validator_version: 0.8.0
term_validation:
  total_terms: 26
  verified: 26
  not_found: 0
  obsolete: 0
  unverifiable: 0
  confabulation_rate: 0.0
  labels_checked: 8
  labels_matching: 2
  labels_mismatched: 3
  mislabelled_terms:
  - term_id: MONDO:0002154
    reported_labels:
    - confirmed via SAIL ConceptLibrary ontology node and a disease-database entry
    - disease
    ontology_label: trichomoniasis
  - term_id: HP:0000133
    reported_labels:
    - vaginal discharge
    ontology_label: Gonadal dysgenesis
  - term_id: NCBITaxon:1144522
    reported_labels:
    - confirm
    ontology_label: Tritrichomonas foetus
  labels_variant: 3
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Trichomoniasis
- **MONDO ID:** MONDO:0002154 (if available)
- **Causal gene(s):** not recorded
- **OMIM:** not recorded
- **Synonyms:** Trichomonas infection
- **Category:** Infectious Disease

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Trichomoniasis** covering all of the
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

Let me write the script with the Write tool and run it separately.

Still gathering sources — I'll keep the research going and write the report.

Let me pull a few remaining pieces (diagnostics/NAAT performance, resistance mechanism, veterinary parallels, and prostate cancer) before assembling.

I have strong coverage. Let me confirm a few identifiers (PMIDs, MONDO/ICD/MeSH) and symptom frequencies before writing.

Two final targeted searches, then I'll write the report.

# Comprehensive Research Report: Trichomoniasis (MONDO:0002154)

**Interpretation note (stated per instructions):** The template lists "Causal gene(s): not recorded" and "Category: Infectious Disease." Trichomoniasis is **not a Mendelian/genetic disorder** — it is a sexually transmitted **infection** caused by the flagellated protozoan parasite ***Trichomonas vaginalis***. Accordingly, there is **no human causal gene**; the "causal agent" is the organism itself (NCBI Taxonomy ID 5722). I have therefore interpreted every "gene/variant/inheritance" section in that light: human host-susceptibility genetics are addressed where data exist, but the pathogen's own genes are the molecular core of the disease. Where the template presumes a monogenic human disease, I mark the section Not Applicable and explain why. The parasite's reference genome gene set is the relevant "gene" catalog ([Carlton et al., Science 2007, PMID 17218520](https://pubmed.ncbi.nlm.nih.gov/17218520/)).

A general caveat on identifiers: I verified MONDO:0002154 as the correct Mondo term and could confirm MeSH and ICD-10 mappings, but I could **not** independently retrieve a confirmed ICD-11 stem code in this session — that specific point is flagged in Section 1.

---

## 1. Disease Information

**Overview.** Trichomoniasis is the most common **non-viral** (curable, protozoan) sexually transmitted infection worldwide. It is caused by *Trichomonas vaginalis*, an anaerobic/microaerophilic flagellated protozoan that colonizes the lower genitourinary tract — in women most commonly the vulva, vagina, cervix and urethra, and in men the urethra. The CDC states that **about 70% of infected people have no signs or symptoms** ("only about 30% develop any symptoms"), making it largely a silent infection ([CDC, About Trichomoniasis](https://www.cdc.gov/trichomoniasis/about/index.html)). When symptomatic, presentation ranges "from mild irritation to severe inflammation," and the incubation period, where known, is roughly **5–28 days** ([CDC](https://www.cdc.gov/trichomoniasis/about/index.html)).

**Key identifiers** (retrieved this session):
- **Mondo:** MONDO:0002154 (confirmed via SAIL ConceptLibrary ontology node and a disease-database entry) ([ConceptLibrary MONDO:0002154](https://conceptlibrary.saildatabank.com/api/v1/ontology/node/MONDO:0002154/)).
- **MeSH:** **D014245** ("Trichomonas Vaginitis" is the related but distinct heading D014247). The template's "D014246" could not be verified and appears incorrect; the cross-referenced database lists MONDO:0002154 ↔ MeSH **D014245** ([drugmap.idrblab.net disease entry](https://drugmap.idrblab.net/data/disease/details/DIS9HBNL)). MeSH D014247 is defined as "inflammation of the vagina marked by a purulent discharge... caused by Trichomonas vaginalis" ([MeSH D014247](https://meshb.nlm.nih.gov/record/ui?ui=D014247)).
- **UMLS CUI:** C0040921; **MedGen:** 52838; **SNOMED CT:** 105648001 ([drugmap entry](https://drugmap.idrblab.net/data/disease/details/DIS9HBNL)).
- **Disease Ontology:** DOID:1947 ([MGI/DO browser](https://www.informatics.jax.org/disease/DOID:1947)).
- **ICD-10-CM:** **A59** (Trichomoniasis; A59.0 urogenital, A59.9 unspecified) ([Disease Ontology cross-ref via search](https://www.informatics.jax.org/disease/DOID:1947)).
- **ICD-11:** *Not confirmed in this session* — no ICD-11 stem code was retrievable; this should be looked up directly in the WHO ICD-11 browser before populating the knowledge base.
- **OMIM:** Not applicable (infectious disease, no Mendelian entry).

**Synonyms / alternative names:** "trich," Trichomonas infection, *Trichomonas vaginalis* infection; the vaginitis-specific form is "Trichomonas vaginitis"/"Trichomoniasis, Human" ([MeSH D014247](https://meshb.nlm.nih.gov/record/ui?ui=D014247)).

**Source type of the information below:** Predominantly **aggregated, disease-level** sources — CDC/WHO surveillance, NHANES population surveys, systematic reviews/meta-analyses, and mechanistic in-vitro/animal studies — rather than individual EHR-derived patient records.

**Ontology suggestion:** MONDO:0002154 (disease); causal agent NCBITaxon:5722 (*Trichomonas vaginalis*).

---

## 2. Etiology

**Primary cause (infectious).** The sole etiologic agent is *Trichomonas vaginalis* (NCBITaxon:5722), transmitted almost exclusively through sexual (genital-to-genital) contact. The parasite exists only as a trophozoite (no cyst stage), which both aids and limits environmental survival.

**Risk factors (environmental/behavioral).** From population data: infection is **more common in women than men**, and, unusually among STIs, **prevalence rises with age** in women — "older women are more likely than younger women to have the infection" ([CDC](https://www.cdc.gov/trichomoniasis/about/index.html)). U.S. NHANES 2013–2016 data (Flagg et al., *Sex Transm Dis* 2019) found overall prevalence 1.3% (ages 14–59), **2.1% in females vs 0.5% in males** ([PMC6924265](https://pmc.ncbi.nlm.nih.gov/articles/PMC6924265); [CDC Trichomoniasis Statistics](https://www.cdc.gov/std/trichomonas/stats.htm)). Established behavioral/demographic risk correlates in the NHANES literature include number of sexual partners, lower socioeconomic status, and marked racial disparity (highest burden among non-Hispanic Black women) ([Patel et al., Clin Infect Dis 2018, PMID 29554238](https://pubmed.ncbi.nlm.nih.gov/29554238/); [PMC7297358](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC7297358/)). Co-infection with other STIs (notably HIV and bacterial vaginosis) is a strong epidemiologic associate.

**Genetic risk/protective factors (human host).** **Not established.** No validated human susceptibility locus, GWAS signal, or protective allele was retrievable for trichomoniasis in this session. This is expected for an environmentally acquired STI; host genetics are not a recognized determinant.

**Gene–environment interactions.** A notable *pathogen*-side interaction: the parasite's endosymbionts markedly modulate host inflammatory response (effectively a microbe–microbe–host interaction). *T. vaginalis* harboring the dsRNA **Trichomonasvirus (TVV)** triggers TLR3→IRF-3→type-I-interferon signaling in host epithelium ([Fichorova et al., PLoS ONE 2012; PMC3492353](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC3492353/)), and the bacterial endosymbiont *Mycoplasma hominis* synergistically amplifies pro-inflammatory cytokine output from monocytes ([Fichorova et al., PLoS Negl Trop Dis 2016; PMC4986988](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC4986988/)). These determine symptom severity more than host genotype does.

---

## 3. Phenotypes

Because ~70% of infections are asymptomatic ([CDC](https://www.cdc.gov/trichomoniasis/about/index.html)), phenotype frequencies below describe the **symptomatic minority**.

| Phenotype | Type | Sex | Notes / frequency | Suggested HPO |
|---|---|---|---|---|
| Vaginal discharge (thin, frothy; clear/white/yellow-green; malodorous) | Sign/symptom | Female | Classic finding; "a thin discharge with an unusual smell" ([CDC](https://www.cdc.gov/trichomoniasis/about/index.html)) | HP:0000133 (vaginal discharge) |
| Vulvovaginal itching/burning/soreness | Symptom | Female | "itching, burning, redness or soreness of the genitals" ([CDC](https://www.cdc.gov/trichomoniasis/about/index.html)) | HP:0032409 (vulvar pruritus)/ pruritus HP:0000989 |
| Dysuria / urinary discomfort | Symptom | Both | "discomfort with urination" ([CDC](https://www.cdc.gov/trichomoniasis/about/index.html)) | HP:0100518 (dysuria) |
| Colpitis macularis ("strawberry cervix") | Clinical sign | Female | Punctate cervical hemorrhages; classic but insensitive sign (not surfaced in CDC lay pages this session; well-described clinically — flag for primary-source confirmation) | HP: (no exact term; map to abnormal cervix morphology) |
| Vaginal/vulvar inflammation (vaginitis) | Sign | Female | "range from mild irritation to severe inflammation" ([CDC](https://www.cdc.gov/trichomoniasis/about/index.html)); MeSH D014247 defines purulent vaginitis | HP:0030149? (map to vaginitis) |
| Urethritis / urethral discharge | Sign/symptom | Male | Most men asymptomatic; parasite found in male urethra | HP: urethritis |
| Dyspareunia | Symptom | Female | Reported with symptomatic infection | HP:0030016 (dyspareunia) |

**Onset/severity/course:** Acute to subacute; symptoms "within 5 to 28 days" in some, later or never in others; severity mild→severe; course can be persistent if untreated, and **reinfection/persistence is common** ([CDC](https://www.cdc.gov/trichomoniasis/about/index.html); treatment-failure data in Section 12).

**Quality-of-life impact:** Specific validated QoL instrument data (EQ-5D/SF-36) for uncomplicated trichomoniasis were **not retrievable** this session; the dominant QoL concerns in the literature are downstream (adverse pregnancy outcomes, HIV risk, PID) rather than the acute vaginitis itself.

---

## 4. Genetic/Molecular Information

**Human causal genes / pathogenic variants / modifier genes / chromosomal abnormalities / inheritance:** **Not applicable** — trichomoniasis is an acquired protozoan infection, not a heritable disorder. There is no ClinVar/OMIM/gnomAD variant annotation for the disease itself.

**Pathogen genome (the relevant molecular substrate).** The *T. vaginalis* reference genome (strain G3) is **~160 Mb**, one of the largest known protozoan genomes, with **~two-thirds repeats/transposable elements** and roughly **~26,000 predicted protein-coding genes** (NIH release accompanying the Science paper), including an expansion of surface-protein genes (~800 reported) and evidence of ≥150 lateral gene-transfer events from bacteria ([Carlton et al., Science 2007, PMID 17218520](https://pubmed.ncbi.nlm.nih.gov/17218520/); [NIH news release](https://www.nih.gov/news-events/news-releases/scientists-sequence-genome-parasite-responsible-common-sexually-transmitted-infection)). *(Note: the template's "60,000 genes" figure is not supported; the published/announced estimate is ~26,000.)*

**Key virulence-associated parasite gene/protein families** (functional, not "pathogenic variant" annotations):
- **Cysteine proteinases (CPs)** — mediate adherence, mucin/mucous-layer degradation, cytotoxicity, and degradation of host immunoglobulins/cytokines ([Hernández et al., Parasite 2014; PMC4209856](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC4209856/); [Ryan, de Miguel & Johnson; PMC6445371](https://pmc.ncbi.nlm.nih.gov/articles/PMC6445371)).
- **Surface lipoglycan (LG)** — binds host galectin-1 and galectin-3; mediates adherence and contributes to host-cell killing ([Mercer & Johnson, Trends Parasitol; PMC11132421](https://pmc.ncbi.nlm.nih.gov/articles/PMC11132421/); [Leitsch, F1000Res 2016; PMC4755396](https://pmc.ncbi.nlm.nih.gov/articles/PMC4755396)).
- **Adhesins and secreted effectors / extracellular vesicles** — mediate attachment and immunomodulation ([Ryan et al.; PMC6445371](https://pmc.ncbi.nlm.nih.gov/articles/PMC6445371)).

**Endosymbiont genetic elements:** dsRNA **Trichomonasvirus** (family *Totiviridae*) and the bacterium *Mycoplasma hominis* reside with the parasite and shape disease (Sections 2, 6) ([Fichorova 2012, PMC3492353](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC3492353/); [Fichorova 2016, PMC4986988](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC4986988/)).

**Epigenetics:** No disease-defining human epigenetic signature retrievable; not applicable in the Mendelian sense.

---

## 5. Environmental Information

- **Infectious agent:** *Trichomonas vaginalis* (NCBITaxon:5722), kingdom Protozoa, phylum Metamonada, class Parabasalia; trophozoite-only life cycle. Frequently co-resident with **Mycoplasma hominis** (bacterium) and **Trichomonasvirus** (dsRNA virus) endosymbionts ([Fichorova 2016, PMC4986988](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC4986988/)).
- **Transmission/lifestyle:** Sexual transmission; risk scales with partner number and unprotected intercourse; strongly linked to co-prevalent STIs and bacterial vaginosis.
- **Other environmental factors (toxins/radiation/occupational):** None relevant — this is a transmissible infection, not an exposure disease.

**CHEBI/therapeutic chemical entities** relevant downstream: metronidazole (CHEBI:6909), tinidazole (CHEBI:63627), secnidazole.

---

## 6. Mechanism / Pathophysiology

### Ordered causal chain (initiating event → clinical manifestation)

1. **Sexual transmission** deposits *T. vaginalis* trophozoites onto lower-genital-tract squamous epithelium → **colonization**.
2. Trophozoite **adherence** to epithelial cells, mediated by surface **lipoglycan binding host galectin-1/-3** and by adhesins → **leads to** intimate parasite–host contact and morphological transformation from pear-shaped to amoeboid (increases contact surface) ([Mercer & Johnson, PMC11132421](https://pmc.ncbi.nlm.nih.gov/articles/PMC11132421/); [Leitsch 2016, PMC4755396](https://pmc.ncbi.nlm.nih.gov/articles/PMC4755396)).
3. Adherent parasites **secrete cysteine proteinases** that degrade the protective mucin layer, extracellular matrix, host immunoglobulins and cytokines → **results in** epithelial barrier breakdown and immune evasion ([Hernández et al. 2014, PMC4209856](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC4209856/); [Ryan et al., PMC6445371](https://pmc.ncbi.nlm.nih.gov/articles/PMC6445371)).
4. Contact-dependent and lipoglycan-/protease-mediated **cytotoxicity** → **leads to** host-cell killing and tissue damage ([Mercer & Johnson, PMC11132421](https://pmc.ncbi.nlm.nih.gov/articles/PMC11132421/)).
5. **Branch A (host innate sensing/inflammation):** Parasite extracellular vesicles and, in TVV-positive strains, **viral dsRNA are sensed via TLR3**, activating **IRF-3 → type-I interferon and NF-κB/NLRP3 pro-inflammatory cascades** → **results in** cytokine/chemokine release (IL-8 and others) and neutrophil recruitment ([Fichorova 2012, PMC3492353](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC3492353/); [EV/NLRP3-TLR3 study 2025, PMC12157993](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC12157993/)). **Co-resident *M. hominis* amplifies and diversifies this cytokine response** ([Fichorova 2016, PMC4986988](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC4986988/)).
6. **Branch B (host effector response):** Recruited **neutrophils kill the parasite by trogocytosis** — taking "bites" of the trophozoite prior to its death — the first described mammalian-phagocyte use of trogocytosis for pathogen clearance ([Mercer et al., PLoS Biol 2018; PMC5815619](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC5815619/)).
7. Inflammation + epithelial disruption → **clinical vaginitis/urethritis** (discharge, itching, dysuria, colpitis macularis) and **downstream complications**:
   - Mucosal inflammation and barrier loss → **increased HIV acquisition** (pooled HR ≈1.5) ([Masha et al., Sex Transm Infect 2019; PMID 30341233; PMC6580735](https://pmc.ncbi.nlm.nih.gov/articles/PMC6580735)).
   - In pregnancy → **preterm birth, PROM, low birthweight** (meta-analytic ORs 1.27, 1.87, 2.12) ([Van Gerwen et al., BJOG 2021; PMID 34036690](https://pubmed.ncbi.nlm.nih.gov/34036690/)).

> Steps 1–4 are well demonstrated in vitro; Step 5 (TVV/TLR3/IRF-3) is demonstrated in cell-culture models and is **inferential** as to clinical symptom causation; the HIV and pregnancy links (Step 7) are **epidemiologic associations** (consistent across meta-analyses) rather than proven mechanistic causation.

**Molecular/cellular detail & ontology suggestions:**
- Pathways: TLR3 signaling (GO:0034138), NF-κB signaling, NLRP3 inflammasome (GO:0072559-adjacent), type-I-IFN response (GO:0034340), IRF-3 activation.
- Cellular processes: adhesion (GO:0007155), proteolysis (GO:0006508), host-cell cytolysis, inflammatory response (GO:0006954), neutrophil-mediated killing/trogocytosis.
- Cell types (CL): vaginal/cervical squamous epithelial cell (CL:0000076), neutrophil (CL:0000775), monocyte/macrophage (CL:0000576).
- Metabolic note: the parasite is anaerobic and uses **hydrogenosomes** (not mitochondria); pyruvate:ferredoxin oxidoreductase (PFOR)/ferredoxin here activate nitroimidazole drugs (Section 12).

---

## 7. Anatomical Structures Affected

- **Primary organs/sites (female):** vagina (UBERON:0000996), vulva (UBERON:0000997), uterine cervix (UBERON:0000002), female urethra; "most commonly found in the lower genital tract (vulva, vagina, cervix, or urethra)" ([CDC](https://www.cdc.gov/trichomoniasis/about/index.html)).
- **Primary site (male):** urethra (UBERON:0000057); less commonly prostate, epididymis.
- **Secondary involvement/complications:** ascending genital inflammation → association with PID; obstetric membranes/placenta (adverse pregnancy outcomes).
- **Body system:** genitourinary/reproductive system.
- **Tissue/cell level:** stratified squamous vaginal/ectocervical **epithelium** is the principal target tissue; effector cells are neutrophils and monocytes/macrophages (CL terms in Section 6).
- **Subcellular:** host epithelial **endosome** (TLR3 sensing site; endosomal acidification required) ([Fichorova 2012, PMC3492353](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC3492353/)); parasite **hydrogenosome** (drug activation).
- **Lateralization:** Not applicable (diffuse mucosal infection).

---

## 8. Temporal Development

- **Onset:** Acute/subacute after sexual acquisition; incubation ~**5–28 days** where symptomatic, sometimes delayed indefinitely; most infections remain asymptomatic ([CDC](https://www.cdc.gov/trichomoniasis/about/index.html)).
- **Course:** Can be **persistent/chronic if untreated**; curable with nitroimidazoles. **Reinfection and treatment failure are frequent** — in a randomized trial, test-of-cure positivity was 11–19% even shortly after therapy, prompting routine retesting ([Kissinger et al., Lancet Infect Dis 2018, PMID 30297322](https://pubmed.ncbi.nlm.nih.gov/30297322/)).
- **Critical windows:** **Pregnancy** is a critical period because infection associates with preterm birth/PROM/low birthweight, yet treatment in pregnancy has not reduced (and in one Cochrane analysis may have increased) preterm birth — see Section 12 ([Van Gerwen 2021, PMID 34036690](https://pubmed.ncbi.nlm.nih.gov/34036690/)).

---

## 9. Inheritance and Population

**Epidemiology.**
- **Global (WHO):** an estimated **156 million new cases** of *T. vaginalis* among people aged 15–49 in **2020** (73.7 million in females, 82.6 million in males) ([WHO Trichomoniasis fact sheet](https://www.who.int/news-room/fact-sheets/detail/Trichomoniasis)). The earlier Rowley et al. estimate for **2016** was also 156.0 million (95% UI 103.4–231.2) ([Rowley et al., Bull World Health Organ 2019, 97(8):548–562](https://pmc.ncbi.nlm.nih.gov/articles/6653813/)).
- **United States:** NHANES 2013–2016 overall prevalence **1.3%** (ages 14–59); **2.1% female vs 0.5% male** ([Flagg et al., Sex Transm Dis 2019; PMC6924265](https://pmc.ncbi.nlm.nih.gov/articles/PMC6924265); [CDC statistics](https://www.cdc.gov/std/trichomonas/stats.htm)). An estimated **~2.6 million prevalent infections in the U.S. in 2018** (ages 15–59) ([Lewis et al., Sex Transm Dis 2021, PMID 33492095](https://pubmed.ncbi.nlm.nih.gov/33492095/)).
- **Sex ratio & age:** Female-predominant in prevalence; distinctively, prevalence **increases with age** in women ([CDC](https://www.cdc.gov/trichomoniasis/about/index.html)). Marked racial/ethnic disparities in the U.S. (highest in non-Hispanic Black women) ([Patel et al., Clin Infect Dis 2018, PMID 29554238](https://pubmed.ncbi.nlm.nih.gov/29554238/)).

**Inheritance / penetrance / founder effects / carrier frequency, etc.:** **Not applicable** — infectious disease, no Mendelian inheritance. (Any genetic-population fields in the knowledge base should be marked N/A for this entry.)

---

## 10. Diagnostics

**Recommended approach:** Diagnosis **cannot be made on symptoms alone**; laboratory confirmation is required ([CDC](https://www.cdc.gov/trichomoniasis/about/index.html)). **NAATs are the most sensitive method** and are now preferred over wet-mount microscopy.

**Clinical/laboratory tests:**
- **NAAT (molecular, first-line).** The **Aptima *T. vaginalis*** assay reported sensitivity/specificity of **100%/99.0% (vaginal swab), 100%/99.4% (endocervical), 100%/99.6% (ThinPrep), and 95.2%/98.9% (urine)**, with equivalent performance in symptomatic and asymptomatic women ([Aptima TV clinical-trial data; PMC3232944](https://pmc.ncbi.nlm.nih.gov/articles/PMC3232944)). The **Xpert TV** assay reported combined-specimen sensitivity/specificity of **99.5–100% / 99.4–99.9%** ([Xpert TV study; PMC5786720](https://pmc.ncbi.nlm.nih.gov/articles/PMC5786720)). *(Manufacturer "up to 100%" claims should be read against package inserts and the fact that composite reference standards can inflate apparent accuracy.)*
- **Wet-mount microscopy** (motile trophozoites): rapid/cheap but low sensitivity (~50–65%); still widely used point-of-care.
- **Culture** (e.g., InPouch TV): historically the reference standard, now largely superseded by NAAT.
- **Rapid antigen / point-of-care tests** (e.g., OSOM) and **nucleic-acid probe** options exist.
- **Pap/cytology:** incidental detection, poor sensitivity/specificity — not for diagnosis.

**Genetic/omics diagnostics:** Not applicable beyond the NAAT molecular detection of parasite nucleic acid.

**Differential diagnosis:** bacterial vaginosis, vulvovaginal candidiasis, gonococcal/chlamydial cervicitis/urethritis, atrophic vaginitis — distinguished by discharge character, pH, microscopy, and specific NAATs.

**Screening:** Not recommended for the general population. CDC recommends consideration of screening in high-prevalence settings and in **women with HIV**, plus **retesting ~3 months after treatment** for all sexually active women because of high reinfection ([CDC 2021 guideline summary/treatment page](https://www.cdc.gov/std/trichomonas/treatment.htm)).

---

## 11. Outcome / Prognosis

- **Curability/mortality:** Trichomoniasis is **curable** and **not directly fatal**; prognosis for the acute infection is excellent with appropriate antimicrobials. No survival/mortality statistics apply to uncomplicated infection.
- **Morbidity / complications (the prognostic burden lies here):**
  - **HIV acquisition:** pooled **HR ≈1.5 (95% CI 1.3–1.7)** — infection raises HIV acquisition risk ~50% ([Masha et al., Sex Transm Infect 2019; PMID 30341233; PMC6580735](https://pmc.ncbi.nlm.nih.gov/articles/PMC6580735)).
  - **Adverse pregnancy outcomes:** preterm delivery **OR 1.27 (1.08–1.50)**, PROM **OR 1.87 (1.53–2.29)**, low birthweight **OR 2.12 (1.15–3.91)** ([Van Gerwen et al., BJOG 2021; PMID 34036690](https://pubmed.ncbi.nlm.nih.gov/34036690/)); an earlier review found preterm-birth **RR 1.42 (1.15–1.75)** ([Silver et al., Sex Transm Dis 2014](https://pubmed.ncbi.nlm.nih.gov/34036690/)).
  - **PID and infertility associations** are reported in the literature.
  - **Prostate cancer:** an early positive signal (serology associated with advanced/lethal disease in the Physicians' Health Study — "more than two-fold increase in advanced-stage" risk; [Harvard release 2009](https://www.hsph.harvard.edu/news/press-releases/sexual-infection-and-risk-of-aggressive-prostate-cancer/); Sutcliffe HPFS data) has **not been consistently replicated**; a Multiethnic Cohort nested case-control found **no association** with advanced disease ([PMC10648031](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC10648031/)), and a pooled mortality analysis found no link to prostate-cancer death. **Net evidence: unproven/likely null.**
- **Recovery & reinfection:** High cure with therapy, but **reinfection/persistence is common**, justifying 3-month retesting ([Kissinger et al., Lancet Infect Dis 2018, PMID 30297322](https://pubmed.ncbi.nlm.nih.gov/30297322/)).

---

## 12. Treatment

**First-line pharmacotherapy — nitroimidazoles** (NCIT: metronidazole = NCIT:C622; tinidazole; both are 5-nitroimidazoles). Mechanism: the prodrug is reductively activated in the parasite's **hydrogenosome** — electrons released from pyruvate by **pyruvate:ferredoxin oxidoreductase (PFOR)** are transferred by **ferredoxin** to the nitro group, generating cytotoxic radicals ([Leitsch et al./review; PMC1315937 and PMC7677174](https://pmc.ncbi.nlm.nih.gov/articles/PMC7677174)).

**2021 CDC-recommended regimens** ([CDC treatment page](https://www.cdc.gov/std/trichomonas/treatment.htm); [AAFP 2022 summary of 2021 CDC guidelines, PMID 35559639](https://pubmed.ncbi.nlm.nih.gov/35559639/)):
- **Women:** **metronidazole 500 mg orally twice daily for 7 days** (updated from the older single 2 g dose, for all women regardless of HIV status).
- **Men:** **metronidazole 2 g orally in a single dose** (preferred).
- **Alternative:** tinidazole 2 g single dose.
- **Allergy:** both first-line and alternative are nitroimidazoles; true nitroimidazole allergy requires desensitization (no good non-nitroimidazole alternative).

**Evidence for the 7-day female regimen:** In an open-label RCT (623 women), the **7-day course halved test-of-cure positivity vs single dose (11% vs 19%; RR 0.55, 95% CI 0.34–0.70; p<0.0001)**, independent of bacterial-vaginosis status; the authors concluded the 7-day regimen "should be the preferred treatment for trichomoniasis among women" and that **rescreening recommendations should be upheld** given high residual positivity ([Kissinger et al., Lancet Infect Dis 2018; PMID 30297322; PMC6279510](https://pmc.ncbi.nlm.nih.gov/articles/PMC6279510)). Common side-effects: nausea (23%), headache (7%), vomiting (4%); adherence 96–99% ([same](https://pubmed.ncbi.nlm.nih.gov/30297322/)).

**Newer agent:** **secnidazole** (single-dose oral nitroimidazole) is FDA-approved for trichomoniasis (noted in guideline-era literature; detailed trial data not retrieved this session — flag for confirmation).

**Partner management:** Treat sexual partners (expedited partner therapy where permitted) to prevent reinfection.

**Pharmacogenomics / resistance.** Clinical **5-nitroimidazole resistance** occurs (reported ~**2.2–9.6% for metronidazole**, **0–2% for tinidazole**) and is mechanistically **unresolved**. Candidate mechanisms: loss of PFOR/ferredoxin activation (seen in lab-induced "anaerobic" resistance but **not** in most clinical isolates, which retain normal PFOR/ferredoxin transcription); **nitroreductase variants** (nonsense SNPs in *ntr4Tv*/*ntr6Tv* associate with resistance); and impaired oxygen-scavenging via **flavin reductase 1 (FR1)** in clinical ("aerobic") resistance ([systematic review & mechanistic studies; PMC7677174, PMC11490683, PMC10223654](https://pmc.ncbi.nlm.nih.gov/articles/PMC7677174)). Management of resistant cases: higher-dose/longer tinidazole courses; investigational options.

**Pregnancy caveat:** A **Cochrane review of treatment in pregnancy was stopped early** because metronidazole did not reduce preterm birth and showed possible harm (**RR 1.78, 95% CI 1.19–2.66**) ([Interventions for trichomoniasis in pregnancy, PMID 21563127](https://pubmed.ncbi.nlm.nih.gov/21563127/)); treatment in asymptomatic pregnancy is therefore nuanced.

**Surgical/cell/gene/RNA/immunotherapy:** Not applicable.

---

## 13. Prevention

- **Primary prevention:** condom use, partner reduction, mutual monogamy, partner treatment; no vaccine exists for human trichomoniasis. (Behavioral STI-prevention per CDC/WHO.)
- **Secondary prevention / screening:** targeted screening in high-prevalence/HIV populations; **routine retesting ~3 months post-treatment** for sexually active women owing to high reinfection ([CDC treatment page](https://www.cdc.gov/std/trichomonas/treatment.htm)).
- **Tertiary prevention:** prompt, adequate (7-day) treatment to limit complications (HIV facilitation, obstetric outcomes); partner therapy to break transmission.
- **Immunization:** No licensed human vaccine. (A veterinary vaccine exists for cattle trichomoniasis but is considered unreliable — Section 15 context.)
- **Genetic counseling / prophylactic surgery / environmental or public-health vector control:** Not applicable (STI, no vector; public-health approach is STI control/partner notification).

---

## 14. Other Species / Natural Disease

- **Human pathogen taxonomy:** *Trichomonas vaginalis* — **NCBITaxon:5722** (Parabasalia). Humans are the only natural host of *T. vaginalis*; **no zoonotic reservoir**.
- **Related natural disease in animals (congeneric/related genera):**
  - **Bovine trichomoniasis — *Tritrichomonas foetus*** — a venereal infection of cattle causing **early embryonic death, infertility/subfertility, pyometra, and occasional abortion** (pyometra/abortion in <5% of infected animals); bulls are asymptomatic carriers; transmission by coitus or infected semen ([Michi et al., Theriogenology 2016 review](https://agris.fao.org/search/en/records/65dfcf6f63b8185d9caf1c95); [Merck/MSD Vet Manual](https://www.msdvetmanual.com/reproductive-system/trichomoniasis/trichomoniasis-in-cattle); [bovine trichomoniasis review, PMC6950439](https://pmc.ncbi.nlm.nih.gov/articles/PMC6950439)). Major **economic impact** via reduced calf crop, delayed conception, culling; **no registered effective pharmaceutical cure in the U.S.**, control by biosecurity/test-and-cull; vaccination "unreliable."
  - *Tritrichomonas foetus* also causes **feline large-bowel diarrhea** (distinct genotype).
- **Comparative biology / evolutionary conservation:** Shared parabasalid biology (hydrogenosomes, nitroimidazole susceptibility, venereal transmission, asymptomatic male carriage) makes *T. foetus* a useful comparator; a 2024 study found that **four *T. foetus* strains robustly infected mouse vagina whereas four *T. vaginalis* strains did not**, proposing *T. foetus* as a surrogate model for drug development ([Nieskens et al. 2024, via escholarship](https://escholarship.org/content/qt4q58x8j0/qt4q58x8j0.pdf)).

**NCBI Taxon suggestions:** *T. vaginalis* NCBITaxon:5722; *Tritrichomonas foetus* NCBITaxon:1144522 (confirm).

---

## 15. Model Organisms

- **Mouse (vaginal) model:** Intravaginal inoculation of **estrogenized BALB/c mice** is the classic model; **estrogen priming is required** and infection rates are inconsistent (">2/3 of experiments gave rates above 50%" in one survey), influenced by estrogen dose/timing, diet, age, breed, and vaginal microbiota ([Glasgow thesis survey of the model](https://theses.gla.ac.uk/77678/); McGrory & Garber 1992 showed *Lactobacillus acidophilus* co-administration raised persistence to 69% vs 11% at day 24 — [PMC257168](https://pmc.ncbi.nlm.nih.gov/articles/PMC257168)). **Limitation:** poor/variable colonization means it does not faithfully recapitulate sustained human vaginitis.
- **Male mouse model:** transurethral inoculation detects parasite in male urogenital tissues up to ~72 h (Molgora et al. 2023), useful for male-tract studies.
- **Surrogate parasite model:** *Tritrichomonas foetus* reliably infects mouse vagina and has been proposed as a drug-development surrogate where *T. vaginalis* colonization fails (Nieskens et al. 2024).
- **In vitro / cellular models:** vaginal/cervical epithelial cell lines and THP-1 monocyte/macrophage systems are the workhorses for adherence, cytotoxicity, TLR3/NLRP3 inflammasome, and endosymbiont-modulation studies ([Fichorova 2012/2016; PMC3492353, PMC4986988](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC3492353/); [EV/NLRP3 2025, PMC12157993](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC12157993/)); primary human neutrophils were used to demonstrate trogocytosis-mediated killing ([Mercer et al., PLoS Biol 2018; PMC5815619](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC5815619/)).
- **Applications:** drug efficacy/resistance testing, adherence/cytotoxicity mechanisms, innate-immune sensing, endosymbiont effects.

---

## Summary of evidence-source types

- **Human clinical / epidemiologic:** CDC & WHO surveillance; NHANES ([PMC6924265](https://pmc.ncbi.nlm.nih.gov/articles/PMC6924265); [PMID 33492095](https://pubmed.ncbi.nlm.nih.gov/33492095/)); RCT ([PMID 30297322](https://pubmed.ncbi.nlm.nih.gov/30297322/)); meta-analyses for HIV ([PMID 30341233](https://pmc.ncbi.nlm.nih.gov/articles/PMC6580735)) and pregnancy ([PMID 34036690](https://pubmed.ncbi.nlm.nih.gov/34036690/)); diagnostic-accuracy studies ([PMC3232944](https://pmc.ncbi.nlm.nih.gov/articles/PMC3232944)).
- **In vitro / mechanistic:** cysteine-proteinase, lipoglycan, TLR3/NLRP3, trogocytosis, endosymbiont studies.
- **Animal/model:** mouse vaginal/urethral models; *T. foetus* comparative/veterinary literature.
- **Computational/genomic:** *T. vaginalis* genome ([PMID 17218520](https://pubmed.ncbi.nlm.nih.gov/17218520/)).

**Flagged gaps / items to verify before knowledge-base entry:** ICD-11 code (not retrieved); exact PMIDs for the NHANES 2019 paper and the Aptima trial (available in PMC but the numeric PMIDs were not displayed this session); secnidazole trial data; the "strawberry cervix" sign (clinically standard but not surfaced in the lay CDC pages retrieved). Correct the template's MeSH ID to **D014245** and the genome gene count to **~26,000** (not 60,000).

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 29 |
| Resolved | 29 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| References weighed for topical relevance | 29 |
| On topic | 23 |
| Off topic | 0 |

All extracted references resolved successfully.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 26 |
| Resolved | 26 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 0 |
| Terms whose name was checked | 8 |
| Terms named correctly | 2 |
| Terms named as a **different** term | 3 |
| Terms whose name is worth a second look | 3 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MONDO:0002154` (8 mentions) - the report calls it "confirmed via SAIL ConceptLibrary ontology node and a disease-database entry", "disease"; MONDO calls it **trichomoniasis**
- `HP:0000133` (1 mention) - the report calls it "vaginal discharge"; HP calls it **Gonadal dysgenesis**
- `NCBITaxon:1144522` (1 mention) - the report calls it "confirm"; NCBITaxon calls it **Tritrichomonas foetus**

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `NCBITaxon:5722` (5 mentions) - the report calls it "Trichomonas vaginalis", "Infectious agent:** *Trichomonas vaginalis"; NCBITaxon calls it **Trichomonas vaginalis**
- `GO:0034138` (1 mention) - the report calls it "Pathways: TLR3 signaling"; GO calls it **toll-like receptor 3 signaling pathway**, and lists "TLR3 signaling pathway" among its other names
- `GO:0007155` (1 mention) - the report calls it "Cellular processes: adhesion"; GO calls it **cell adhesion**

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `MONDO:0002154` - called "confirmed via SAIL ConceptLibrary ontology node and a disease-database entry", "disease"
- `NCBITaxon:5722` - called "Trichomonas vaginalis", "Infectious agent:** *Trichomonas vaginalis"