---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-26T10:23:35.398650'
end_time: '2026-12-26T10:26:33.582257'
duration_seconds: 178.18
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Streptococcus pneumoniae-Associated Hemolytic Uremic Syndrome
  mondo_id: MONDO:0035293
  category: Infectious Disease
  causal_genes: not recorded
  omim_id: not recorded
  synonyms: S. pneumoniae-associated HUS; SP-HUS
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
  web_search_requests: 25
  num_turns: 28
  total_cost_usd: 1.1721279999999998
  session_id: 2378c8c5-08c5-41f3-af5e-5b5cfb106570
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 27
  retrieval_calls: 25
  assistant_text_blocks: 2
citation_count: 17
reference_validation:
  total_references: 21
  verified: 21
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 8
  quotes_valid: 5
  quotes_unsupported: 3
  unsupported_quote_references:
  - PMID:17564729
  - PMID:34207609
  relevance_assessed: 21
  on_topic: 13
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 4
  verified: 3
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 3
  labels_matching: 3
  service_unreachable: 1
  obsolescence_unchecked: 2
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Streptococcus pneumoniae-Associated Hemolytic Uremic Syndrome
- **MONDO ID:** MONDO:0035293 (if available)
- **Causal gene(s):** not recorded
- **OMIM:** not recorded
- **Synonyms:** S. pneumoniae-associated HUS; SP-HUS
- **Category:** Infectious Disease

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Streptococcus pneumoniae-Associated Hemolytic Uremic Syndrome** covering all of the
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

I'm searching for more primary sources, then I'll look up the ontology terms and write the report.

# Streptococcus pneumoniae-Associated Hemolytic Uremic Syndrome (SP-HUS): Research Report

**Scope and caveats.** This report covers MONDO:0035293 (streptococcus pneumoniae-associated hemolytic uremic syndrome). It is an infection-triggered thrombotic microangiopathy, not a Mendelian disease. **No causal human gene is recorded**, which matches the template ("Causal gene(s): not recorded"). The cause is the pathogen *Streptococcus pneumoniae*, and the main bacterial factor is pneumococcal neuraminidase A (NanA). Possible host genetic modifiers in the complement system are discussed in §2 and §4.

Some limitations on the evidence:
- I could not reach the PubMed or ontology APIs directly; those calls needed approval and were not run. Everything below comes from web searches of PubMed, PMC and publisher pages.
- PMIDs marked "(unverified)" appeared only as MEDLINE record IDs in a search index. Check them before use.
- Quotes are abstract or snippet text as the search results returned it.
- Ontology CURIEs are given only where a retrieved page confirmed them. All other concepts have no term rather than a guessed one.

---

## 1. Disease Information

**Overview.** SP-HUS is HUS that complicates invasive pneumococcal disease (IPD), mostly in children under 2. It is defined by three findings: microangiopathic hemolytic anemia, thrombocytopenia and acute kidney injury (Agarwal & Latifi 2021, PMID 34207609, https://pmc.ncbi.nlm.nih.gov/articles/PMC8227211).
- Copelovitch & Kaplan (2008, *Pediatr Nephrol* 23:1951–1956, PMID 17564729, https://pmc.ncbi.nlm.nih.gov/articles/PMC6904394): pneumococcal HUS "is an uncommon condition and involves 5% of all cases of HUS in children but 38–43% of HUS cases not caused by STEC."

**Identifiers.**
- MONDO:0035293 (streptococcus pneumoniae-associated hemolytic uremic syndrome).
- The MONDO record lists cross-references to Orphanet, GARD and ICD-10-CM **D58.8**. It sits under infection-related HUS (https://conceptlibrary.saildatabank.com/api/v1/ontology/node/MONDO:0035293/; NORD Mondo page https://rarediseases.org/mondo-disease/streptococcus-pneumoniae-associated-hemolytic-uremic-syndrome/).
- I did not retrieve the Orphanet ORPHA number, an ICD-11 code, a MeSH descriptor or an OMIM entry. No OMIM entry exists for a non-genetic condition like this.

**Synonyms.** S. pneumoniae-associated HUS; SP-HUS; Sp-HUS; pneumococcal HUS (P-HUS, pHUS); pneumococcal-associated HUS.

**Source of data.** Almost all of the evidence is aggregated:
- retrospective case series (UK, North America, Germany, Sweden, Colombia);
- administrative databases (PHIS);
- one systematic review;
- individual case reports.

There are no prospective registries.

## 2. Etiology

**Causal factors (infectious).**
- IPD caused by *S. pneumoniae*. The organism's NCBITaxon CURIE was not confirmed by retrieval, so none is given.
- Pneumonia is the usual focus: "approximately 65%–92% of cases," often with empyema or pleural effusion (Young et al. 2023, *Front Pediatr* 11:1268971, https://doi.org/10.3389/fped.2023.1268971).
- Meningitis and bacteremia are the other main settings (Nathanson & Deschênes 2001, *Pediatr Nephrol* 16:362–365, DOI 10.1007/s004670100564; PMID not retrieved).

**Serotype as a risk factor.**
- North American series (Banerjee et al. 2011, *Pediatr Infect Dis J* 30:736–739, PMID 21772230): "Serotype 19A was most common (51%) followed by serotypes 7F (17%), 3 (12%), 1 (8%), 22 (8%), and 14 (4%)."
- 2023 systematic review: 19A (44.4%), then 3 (17.8%) and 7F (6.7%) (Epidemiol Mikrobiol Imunol 72:213–220; PMID 38242706, unverified).
- Sweden: serotype 3 now dominates (Hildenwall et al. 2025, *JAMA Netw Open* 8:e255721, https://www.ncbi.nlm.nih.gov/pmc/articles/PMC12006866/).

**Host risk factors.**
- *Age:* SP-HUS "commonly presents in children younger than 2 years old" (systematic review, above). Median age was 13 months (range 5–39) in the UK series (Waters et al. 2007, *J Pediatr* 151:140–144, DOI 10.1016/j.jpeds.2007.03.055) and 2 years in the North American series (PMID 21772230).
- *Complement genetics* (proposed, not established): Gómez Delgado et al. (2021, *Front Immunol*, PMID 33777036) studied 13 Spanish and 11 Hungarian patients.
  - The frequency of CFH–CFHR3–CFHR1 risk haplotypes "was similar to the observed in aHUS."
  - Rare complement variants of uncertain significance were found in 5 of 13 Spanish patients.
  - The authors propose that "aHUS-risk variants in the CFH-CFHR3-CFHR1 region could also contribute to disease-predisposition to SP-HUS."
  - Holle et al. (2021, *Pediatr Nephrol*, PMID 33538911) found "no definite pathogenic variants in complement-regulating genes." Two tested patients showed alternative-pathway activation and the MCP (CD46) risk haplotype MCP-H2.
- Copelovitch & Kaplan argue that neuraminidase activity "is required but not sufficient to initiate HUS, and other, as yet unknown, host or environmental factors must be present" (PMID 17564729).

**Iatrogenic or treatment factors (animal data).** In a mouse pneumonia model, "significantly more T-antigen was exposed on RBC in mice treated with penicillin than in those receiving mock treatment" (Coats et al. 2011, *Microb Pathog* 50:343–349, PMID 21377521). This is model-organism evidence only.

**Protective factors.** Pneumococcal conjugate vaccination with serotype-matched PCVs is protective at the population level.
- Agarwal & Latifi report that incidence "seems to be decreasing after the introduction of 7-serotype valence and 13-serotype valence pneumococcal vaccines" (PMID 34207609).
- No protective genetic variants are known.

**Gene–environment interaction.** The only proposed interaction is between host complement-regulator haplotypes and pneumococcal neuraminidase. Neuraminidase desialylates factor H, which reduces its regulatory capacity, and this may matter more in carriers of risk haplotypes. This is a hypothesis (PMID 33777036).

## 3. Phenotypes

| Phenotype | Type | HPO | Frequency / characteristics | Source |
|---|---|---|---|---|
| Microangiopathic hemolytic anemia | Lab/sign | HP:0001937 (Microangiopathic hemolytic anemia) | Defining feature (~100%); acute | PMID 34207609 |
| Thrombocytopenia | Lab | HP:0001873 (Thrombocytopenia) | Defining feature (~100%) | PMID 34207609 |
| Acute kidney injury | Sign/lab | HP:0001919 (Acute kidney injury); label not confirmed from the HPO page | Defining; dialysis needed in 73% (N. America) and 84% (UK) | PMID 21772230; Waters 2007 |
| Pneumonia / empyema / pleural effusion | Sign | – | 65–92% | Young 2023 |
| Meningitis | Sign | – | Minority; associated with death | Nathanson 2001 |
| Positive direct antiglobulin (Coombs) test; T-antigen activation (peanut lectin agglutination) | Lab | – | Common; distinguishes SP-HUS from STEC-HUS and DIC | PMID 34207609; Transfusion 2015 |
| Critical illness needing ICU | – | – | 95% ICU admission | PMID 21772230 |
| Mechanical ventilation | – | – | OR 3.08 vs other HUS | Young 2023 |
| Neurologic sequelae | Sign | – | 13% at 6 months | PMID 21772230 |
| Chronic kidney disease / ESRD | Sign | – | 23% dialysis-dependent at 6 months; 5 of 7 survivors developed ESRD 4–17 years later in a 2001 series | PMID 21772230; Nathanson 2001 |

**Onset, course and quality of life.**
- Onset is acute, in infancy or early childhood, during IPD.
- Severity is high.
- No EQ-5D, SF-36 or other quality-of-life data specific to SP-HUS were found.

## 4. Genetic / Molecular Information

- **Causal genes:** none. The disease is not Mendelian and has no OMIM entry, no ClinVar pathogenic variants and no ACMG-classified variants.
- **Candidate host modifier genes** (germline, susceptibility only):
  - CFH–CFHR3–CFHR1 risk haplotypes (PMID 33777036);
  - MCP/CD46 haplotype MCP-H2 (PMID 33538911);
  - rare VUS in complement genes (PMID 33777036).
  - A case report screened CFH, CFI, C3, factor B, CD46 and THBD and found no variants (cited via PMC5437990).
  - HGNC CURIEs were not confirmed by retrieval, so none are given.
- **Pathogen genes:** neuraminidase A (*nanA*) is "necessary for exposure of T-antigen on RBC in vivo"; neuraminidase B is not (PMID 21377521).
  - Plasminogen-binding surface proteins PspC and Tuf are found in HUS isolates (Meinel et al., *J Infect Dis* 2018, PMID 28968817 per search link).
- **Epigenetics and chromosomal abnormalities:** none reported or applicable.

## 5. Environmental Information

- **Infectious agent:** *Streptococcus pneumoniae*. HUS-associated serotypes are 19A, 3, 7F, 1, 22 and 14 (§2).
- **Toxins, lifestyle and occupational factors:** none applicable. The patients are infants.
- **Vaccine policy as an environmental determinant:** Sweden switched from PCV13 to PCV10, which does not cover serotypes 3 and 19A. Afterwards, pHUS cases rose from 8 in 2009–2021 to 17 in 2022–2024, with serotype 3 predominant (PMC12006866).

## 6. Mechanism / Pathophysiology

**Ordered causal chain** (it remains debated: "no single hypothesis elucidates the molecular basis for Sp-HUS occurrence," PMID 34207609):

1. Invasive *S. pneumoniae* infection (pneumonia with empyema, bacteremia or meningitis) **leads to** high bacterial burden and release of neuraminidase A (NanA). In mice, bacteremia above 1000 CFU/mL by day 3 was "significantly more likely to result in exposed T-antigen" (PMID 21377521; model organism).
2. NanA cleaves terminal sialic acid from glycoconjugates on erythrocytes, platelets, glomerular endothelium and plasma glycoproteins. This **results in** exposure of the cryptic Thomsen-Friedenreich (T) antigen (PMID 17564729; 21377521).
3. **Branch A (classic hypothesis):** exposed T-antigen is thought to bind naturally occurring anti-T IgM. This **leads to** red-cell agglutination or hemolysis and endothelial and platelet injury.
   - This is *inferred*. Copelovitch & Kaplan note it "has not been shown in vivo" (PMID 17564729).
   - The positive DAT and peanut-lectin reactivity seen in patients are consistent with it. Red cells "strongly reacted with PNA and SBA lectins in all P-HUS and P-HA patients" (Transfusion 2015;55:1563–71; PMID 25556575, unverified).
4. **Branch B (complement dysregulation):** NanA desialylates factor H and FH-related proteins. Desialylated FH "had reduced capacity to control complement activation" in vitro. This **leads to** uncontrolled alternative-pathway activation on host surfaces (PMID 33777036; human plasma ex vivo plus in vitro).
   - Patients show alternative-pathway activation (PMID 33538911).
   - Desialylation of platelets also activates platelets and increases complement activation (in vitro evidence; per search summary of clinical-isolate work).
5. **Branch C (lectin):** galectin-3, the main endogenous T-antigen-binding protein, is high in P-HUS plasma. This "may contribute" to pathogenesis (PMID 25556575, unverified; associative).
6. **Branch D (direct bacterial endothelial injury):** HUS isolates bind human plasminogen through PspC and Tuf. Surface plasmin **leads to** endothelial retraction and damage (PMID 28968817; in vitro).
   - Pneumococcal extracellular vesicles from HUS strains are internalized by endothelial cells and trigger cytokine release from monocytes (PMID 37358300; in vitro).
7. Endothelial injury, complement activation and platelet activation **result in** microvascular thrombosis in glomerular capillaries (thrombotic microangiopathy).
8. TMA **leads to** mechanical red-cell fragmentation (MAHA), platelet consumption (thrombocytopenia) and glomerular ischemia, which produces AKI.
   - Severe cases progress to renal cortical necrosis: "Cortical necrosis was documented in five of six kidney specimens" (Nathanson 2001). This **leads to** CKD or ESRD.
9. Systemic sepsis and meningitis drive acute mortality, more than the renal disease itself (Waters 2007).

**Checklist summary.**
- *Upstream:* bacterial NanA activity.
- *Downstream:* complement, platelet and endothelial activation, then TMA.
- *Cells involved:* erythrocytes, platelets, glomerular endothelial cells, monocytes.
- *Processes:* desialylation of glycoproteins; alternative-pathway complement activation; platelet activation; hemolysis; fibrinolysis or plasminogen activation.
- I did not verify GO or CL identifiers during this session, so none are given.
- No transcriptomic, proteomic, metabolomic, single-cell or CRISPR studies were found. The exception is a 2025 *Front Immunol* study of factor H glycoproteomics in SP-HUS (fimmu.2025.1645196), whose results I did not retrieve.

## 7. Anatomical Structures Affected

- **Primary:** kidney (glomerular capillaries, renal cortex) and blood (erythrocytes, platelets).
- **Associated infection sites:** lung and pleura; meninges.
- **Secondary:** central nervous system (neurologic sequelae).
- **Laterality:** kidney involvement is bilateral (systemic disease).
- **Ontology terms:** UBERON, CL and GO-CC terms were not verified, so none are given.

## 8. Temporal Development

- **Onset:** acute, during IPD. Typical age is 6 months to 4 years (PMC12006866) and median 13 months (Waters 2007).
- **Course:** monophasic. Dialysis lasted a median of 10 days (range 2–240) in the UK series (Waters 2007) and a mean of 32 days in the 2001 French series.
- **Relapse:** none described as typical.
- **Long-term outcome:** late progression to ESRD is possible years later (Nathanson 2001).
- **Critical window:** blood-product and transfusion choices in the acute phase (§12).

## 9. Inheritance and Population

- **Inheritance:** not applicable. Penetrance, anticipation and similar concepts do not apply.
- **Share of HUS:** about 5% of pediatric HUS (PMID 17564729). The proportion was 5.8% (231 of 3,952) in US PHIS 2004–2018 (Young 2023) and 13.6% in UK 1998–2005 (Waters 2007).
- **Rate after IPD:** HUS follows 0.4–0.6% of invasive pneumococcal infections (review cited in search results).
- **Systematic review:** 336 SP-HUS cases among 7,177 children with HUS across 13 studies from industrialized countries.
- **Trends:**
  - The UK proportion rose over time, from 0/288 in 1985–88 to 43/315 in 1998–2005 (Waters 2007).
  - Incidence fell after PCV7 and PCV13 (PMID 34207609).
  - Sweden saw a resurgence in 2022–2024 (PMC12006866).
- **Sex ratio:** not retrieved.
- **Adults:** rare. No adult surveillance data were retrieved.

## 10. Diagnostics

**Laboratory tests.**
- Complete blood count with schistocytes; LDH; haptoglobin; creatinine.
- Blood, pleural-fluid and CSF cultures; pneumococcal PCR or antigen testing; serotyping.
- Direct Coombs test. "A positive peanut lectin agglutination test or direct Coombs test in an IPD patients suggests T-antigen activation and Sp-HUS … the direct Coombs test is negative in other categories of HUS or in patients with DIC" (PMID 34207609).
- T-antigen exposure can be tested with *Arachis hypogaea* (peanut) lectin agglutination (PMID 17564729).
- **Caveat:** earlier studies "erroneously concluded that detection of neuraminidase activity was a highly specific diagnostic tool" (PMID 17564729).

**Case definitions.** Cases are graded as definite, probable or possible.
- *Probable* = HUS + invasive *S. pneumoniae* infection + T-antigen activation, in the absence of DIC (PMID 34207609; table partly garbled in the retrieved text).
- Some authors accept a positive Coombs test as definitive evidence when there is no tissue diagnosis.

**Complement testing.** Functional complement studies and aHUS gene panels are optional. They are used in atypical courses (PMID 33538911; 33777036).

**Biopsy.** Findings are TMA with cortical necrosis (Nathanson 2001).

**Differential diagnosis.** STEC-HUS; complement-mediated aHUS; DIC with sepsis; TTP.

**Genetic testing, omics-based diagnostics and screening.** Germline genetic testing is not diagnostic. No omics-based diagnostics or screening programs exist.

## 11. Outcome / Prognosis

**Mortality.**
- 3% in the North American series (PMID 21772230).
- 9.8% pooled (12/122) in the systematic review.
- Historically about one-third (Nathanson 2001).
- UK early mortality was "8-fold that of VTEC-induced HUS" (Waters 2007).
- In PHIS, adjusted in-hospital mortality was not significantly higher than for other HUS (p = 0.39) (Young 2023).

**Morbidity.**
- At 6 months: 23% dialysis-dependent, 10% transplanted, 13% with neurologic sequelae (PMID 21772230).
- UK: 10 children had significant renal dysfunction (Waters 2007).
- Hospital stay was 3.47 days longer and ICU stay 4.21 days longer than for other HUS (Young 2023).

**Prognostic factors.** Meningitis and severity of the invasive infection (Waters 2007; Nathanson 2001); renal cortical necrosis. No validated biomarkers exist.

## 12. Treatment

**Management.** Treatment is supportive, with no randomized trials.
- Antibiotics for IPD.
- Kidney replacement therapy (dialysis).
- Ventilation and ICU care.
- Surgical drainage of empyema where needed.

**Transfusion strategy.** Use washed red cells and platelets, and avoid fresh frozen plasma unless there is active bleeding. The aim is to avoid donor anti-T IgM (PMID 34207609). Reviews also urge "a conservative approach to the use of blood and plasma products."

**Eculizumab (anti-C5).** Three of seven patients received it in one series, with one stopped because of severe infection (PMID 33538911). Evidence is anecdotal.

**Other categories.** No gene therapy, cell therapy, RNA therapy, pharmacogenomic or trial (NCT) data were found.

**NCIT terms.** Not verified, so none are given.

## 13. Prevention

- **Primary prevention:** pneumococcal conjugate vaccines that include serotypes 19A, 3 and 7F (PCV13, PCV15, PCV20).
  - Serotype 3 vaccine failures have been reported (Swedish case report, Lund Univ. record).
  - Sweden's experience shows that dropping 19A and 3 coverage can lead to resurgence (PMC12006866).
- **Tertiary prevention:** washed blood products; long-term renal follow-up given the risk of late ESRD.
- **Genetic counseling:** not applicable.

## 14. Other Species

No naturally occurring SP-HUS in animals was found. It is not zoonotic.

## 15. Model Organisms

- **Mouse:** intravenous-infection and pneumonia models using wild-type and NanA- or NanB-deficient pneumococci. These reproduce T-antigen exposure on red cells, and penicillin increased exposure (PMID 21377521). The retrieved abstract did not report full HUS (renal TMA).
- **In vitro:** human endothelial cells exposed to patient isolates (plasmin-mediated damage, PMID 28968817); extracellular-vesicle studies (PMID 37358300); a sheep-erythrocyte hemolysis assay for desialylated FH (PMID 33777036).
- **Limitations:** no model recapitulates the full triad with renal failure.

---

### Key sources
- Copelovitch & Kaplan 2008, PMID 17564729 — https://pmc.ncbi.nlm.nih.gov/articles/PMC6904394
- Agarwal & Latifi 2021, PMID 34207609 — https://pmc.ncbi.nlm.nih.gov/articles/PMC8227211
- Banerjee et al. 2011, PMID 21772230 — https://ein.cs.uiowa.edu/media/resources/publications/papers/2012/BanerjeeR_SPN_HUS_PIDJ_2011.pdf
- Waters et al. 2007, *J Pediatr* — https://clinician.nejm.org/ID200708290000001
- Holle et al. 2021, PMID 33538911 — https://pmc.ncbi.nlm.nih.gov/articles/PMC8009778
- Gómez Delgado et al. 2021, PMID 33777036 — https://doi.org/10.3389/fimmu.2021.641656
- Coats et al. 2011, PMID 21377521 — https://pmc.ncbi.nlm.nih.gov/articles/PMC3088309
- Young et al. 2023 — https://www.ncbi.nlm.nih.gov/pmc/articles/PMC10665843/
- Hildenwall et al. 2025 — https://www.ncbi.nlm.nih.gov/pmc/articles/PMC12006866/
- Systematic review 2023 — https://www.prolekare.cz/casopisy/epidemiologie/2023-4-20/risk-of-streptococcus-pneumoniae-associated-haemolytic-uraemic-syndrome-in-industrialised-nations-a-systematic-review-of-the-literature-136196
- Transfusion 2015 (galectin-3) — https://pesquisa.bvsalud.org/bvsintegralidade/resource/pt/mdl-25556575
- Nathanson & Deschênes 2001 — https://link.springer.com/article/10.1007/s004670100564
- Meinel et al. 2018 — https://pubmed.ncbi.nlm.nih.gov/28968817/
- Pneumococcal EVs 2023 — https://pubmed.ncbi.nlm.nih.gov/37358300/
- MONDO node — https://conceptlibrary.saildatabank.com/api/v1/ontology/node/MONDO:0035293/

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 21 |
| Resolved | 21 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 8 |
| Quoted claims found in source | 5 |
| Quoted claims **not** found in source | 3 |
| References weighed for topical relevance | 21 |
| On topic | 13 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

- `PMID:17564729`: "is required but not sufficient to initiate HUS, and other, as yet unknown, host or environmental factors must be present"
  - closest text in source: "This implies that neuraminidase activity is required but not sufficient to initiate HUS and that other, as yet unknown, host or environmental factors must be present"
- `PMID:17564729`: "has not been shown in vivo"
  - Text part not found as substring: 'has not been shown in vivo'
- `PMID:34207609`: "A positive peanut lectin agglutination test or direct Coombs test in an IPD patients suggests T-antigen activation and Sp-HUS … the direct Coombs test is negative in other categories of HUS or in patients with DIC"
  - closest text in source: "A positive peanut lectin agglutination test or direct Coombs test in an IPD patients suggests T-antigen activation and Sp-HUS [ 25 , 34 , 35 , 36 ]"

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 4 |
| Resolved | 3 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Terms whose name was checked | 3 |
| Terms named correctly | 3 |
| Terms named as a **different** term | 0 |

### Terms the ontology service could not be reached for

1 term(s) could not be checked because the ontology service was unreachable (a timeout, 5xx, 408 or 429), not because anything looks wrong with them. Re-run when the service is reachable -- the label cache resumes, so only the unresolved terms are retried:

- `HP:0001919` (1 mention)

### Terms whose obsolescence could not be checked

2 term(s) resolved, so they exist, but the ontology service was unreachable for the deprecation check -- treat their obsolescence as unknown rather than clean, and re-run to confirm:

- `MONDO:0035293` (5 mentions)
- `HP:0001873` (1 mention)

3 of 4 terms resolved to a current term; the rest could not be looked up either way.