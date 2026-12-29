---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-05T05:55:46.001678'
end_time: '2026-12-05T05:59:32.944009'
duration_seconds: 226.94
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Premature Ovarian Failure 16
  mondo_id: MONDO:0032881
  category: Mendelian
  causal_genes: BNC1
  omim_id: OMIM:618723
  synonyms: POF16; BNC1-related primary ovarian insufficiency; BNC1-related premature
    ovarian insufficiency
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
  web_search_requests: 11
  num_turns: 18
  total_cost_usd: 0.9474260600000001
  session_id: aea986e1-6915-43db-bf2a-bc14dec8cafd
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 29
  retrieval_calls: 27
  assistant_text_blocks: 2
citation_count: 10
reference_validation:
  total_references: 31
  verified: 31
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 1
  quotes_valid: 0
  quotes_unsupported: 1
  unsupported_quote_references:
  - DOI:10.3389/fendo.2023.1174817
  relevance_assessed: 31
  on_topic: 16
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 2
  verified: 0
  not_found: 0
  obsolete: 0
  unverifiable: 2
  confabulation_rate: 0.0
  unresolvable_prefixes:
  - OMIM
  service_unreachable: 1
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Premature Ovarian Failure 16
- **MONDO ID:** MONDO:0032881 (if available)
- **Causal gene(s):** BNC1
- **OMIM:** OMIM:618723
- **Synonyms:** POF16; BNC1-related primary ovarian insufficiency; BNC1-related premature ovarian insufficiency
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Premature Ovarian Failure 16** covering all of the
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

Quick update: I've confirmed the core papers (PMID 30010909, 36198708, 39462784) and am now pulling full-text details from PMC.

# Premature Ovarian Failure 16 (POF16; BNC1‑related primary ovarian insufficiency): research report

**Scope and limits.** This report covers the disease defined by **MONDO:0032881 / OMIM:618723**. The causal gene is **BNC1** (basonuclin zinc finger protein 1; gene OMIM 601930; chromosome 15q25.2). Some limits apply to everything below:
- **Retrieval.** Direct PubMed and PMC full-text pages were blocked by bot-check pages. Abstract content was retrieved through the Europe PMC REST API and web search, but only short quotes could be reproduced. Quotes marked "abstract" are short excerpts relayed by search tools, not full abstracts I read myself.
- **Ontology IDs.** I could not retrieve HPO, GO, CL, UBERON, NCIT, HGNC or Orphanet identifiers in this session. Ontology suggestions are therefore given as **term labels only**, to be mapped to IDs during curation.
- **Inference.** Statements not tied to a citation are flagged as inference or general POI knowledge.

---

## 1. Disease information

**Overview.** POF16 is an autosomal dominant, non‑syndromic form of premature ovarian failure, also called primary/premature ovarian insufficiency (POI). It is caused by heterozygous loss‑of‑function (haploinsufficient) variants in **BNC1**. It is defined by loss of ovarian function before age 40, with oligo‑ or amenorrhea, raised gonadotropins and low estradiol ([LOVD disease #06284](https://databases.lovd.nl/shared/diseases/06284); [GTR C5231474](https://https.ncbi.nlm.nih.gov/gtr/conditions/C5231474)). The Disease Ontology definition, as relayed by search, describes amenorrhea starting in the early fourth decade, high FSH and low estradiol.

The founding report is Zhang et al. 2018 (**PMID 30010909**). Its abstract states: *"We report haploinsufficiency of BNC1 as an etiology of human autosomal dominant POI."*

**Identifiers**

| Resource | ID / status |
|---|---|
| OMIM (phenotype) | 618723, listed as "?Premature ovarian failure 16". The "?" marks the gene–disease link as provisional ([MGI OMIM:618723](https://www.informatics.jax.org/disease/OMIM:618723)) |
| OMIM (gene) | 601930 (BNC1) |
| MONDO | MONDO:0032881 (used by [ClinVar Miner](https://clinvarminer.genetics.utah.edu/variants-by-mondo-condition/32881/gene/BNC1/pathogenic)) |
| MedGen/GTR | C5231474 |
| LOVD | Disease #06284 |
| Orphanet / ICD‑10 / ICD‑11 / MeSH | No POF16‑specific code was retrieved. In practice it falls under the parent POI terms (ICD‑10 E28.3 "primary ovarian failure"; MeSH "Primary Ovarian Insufficiency"). These parent codes come from general knowledge and were not retrieved. |

**Synonyms.** POF16; primary ovarian insufficiency 16; BNC1‑related primary/premature ovarian insufficiency.

**Evidence source type.** Aggregated disease‑level resources (OMIM, ClinVar, PanelApp) plus case and family reports. There are no EHR or registry‑based data.

**Curation status.** Genomics England and PanelApp Australia rate BNC1 **Green (high evidence)** for POI, with monoallelic autosomal inheritance ([PanelApp Aus](https://panelapp-aus.org/panels/3166/gene/BNC1/)).

## 2. Etiology

**Causal factors**
- Germline heterozygous loss‑of‑function variants in BNC1, which cause haploinsufficiency (PMID 30010909).
- Heterozygous 15q25.2 microdeletions that include BNC1 (PMID 32894148; PMID 27301361; PMID 41393291).

**Genetic risk factors**
- **Founding family.** A large Chinese pedigree carries a heterozygous 5‑bp deletion that causes a frameshift. It segregates with POF in 6 affected females ([PanelApp](https://panelapp-aus.org/panels/3166/gene/BNC1/); PMID 30010909). ClinVar lists **NM_001717.4:c.1065_1069del (p.Arg356fs)** as pathogenic for POF16. This is very likely the pedigree variant, but I could not confirm the match directly.
- **Sporadic cases (same study).** A BNC1 missense variant was found in **4 of 82 idiopathic POI patients** and was absent from 332 controls (PMID 30010909). The c./p. nomenclature was not retrievable.
- **Missense variants in other cohorts.** These come from functional assays and case reports and are mostly VUS or likely pathogenic:
  - c.1724A>T (p.Asp575V), heterozygous, and a biallelic pair c.1703A>T (p.Asp568Val) + c.1574T>C (p.Leu525Pro) (Liu et al., J Ovarian Res 2020, **PMID 32962729**). The authors report that the heterozygous variants were inherited from the fathers.
  - c.1000A>G (p.Arg334Gly) and c.1535C>T (p.Pro512Leu) in Han Chinese patients (**PMID 39462784**).
  - p.(Leu532Pro), p.(Ser938Asn) and truncating p.(Arg15Profs\*19) among 121 POI women (**PMID 41833801**, Gene 2026).
  - ClinVar also lists c.2273C>T (p.Thr758Ile) and nonsense c.2917C>T (p.Arg973Ter).
- **Modifier genes.** None identified.

**Environmental and other risk factors.** None specific to POF16 have been reported. Female sex is a prerequisite for the ovarian phenotype. Males carrying the mouse truncation develop testicular premature aging (PMID 31065688), but no human male phenotype has been established. Family history is the main practical risk indicator.

**Protective factors and gene–environment interactions.** None reported in humans. The mouse data are mechanistic, not epidemiological: ferroptosis and YAP inhibitors rescue the phenotype (PMID 36198708). This suggests oxidative and lipid‑peroxidation stress could plausibly modify severity, but that is **inference**.

## 3. Phenotypes

The phenotype data come from a handful of families. Frequencies are qualitative.

| Phenotype | Type | Suggested HPO label | Onset / course | Frequency | Source |
|---|---|---|---|---|---|
| Premature ovarian insufficiency | Clinical sign | Premature ovarian insufficiency | Adult, typically 20s–30s (amenorrhea in the early 4th decade); progressive | Defining (all affected) | OMIM/DO; PMID 30010909 |
| Secondary amenorrhea / oligomenorrhea | Symptom | Secondary amenorrhea; Oligomenorrhea | Adult; progressive | Very frequent | LOVD/GTR |
| Elevated FSH (and LH) | Lab | Increased circulating FSH level; Increased circulating LH level | Adult | Defining | OMIM/DO; PMID 32894148 |
| Low estradiol | Lab | Decreased circulating estradiol level (hypoestrogenism) | Adult | Frequent | OMIM/DO |
| Female infertility | Clinical | Female infertility | Adult | Frequent (inferred from the POI definition) | PMID 30010909 (mouse); general POI |
| Diminished ovarian reserve / small ovaries | Imaging/lab | Decreased ovarian reserve; Small ovaries / Streak ovary | Adult (pediatric in deletion cases) | Variable | PMID 30010909 (mouse); PMID 32894148 |
| Primary amenorrhea or delayed puberty (15q25.2 deletion case) | Clinical | Primary amenorrhea | Adolescent (age 14.75 y) | Single case | PMID 32894148 |
| Short stature (deletion case; possibly contiguous‑gene) | Clinical | Short stature | Childhood | Single case | PMID 32894148 |

**Quality of life.** No POF16‑specific QoL data exist. General POI morbidity includes:
- infertility and its psychological burden;
- vasomotor symptoms;
- bone loss and cardiovascular risk from estrogen deficiency.

These are addressed in the ESHRE/ASRM/CREW‑IMS 2024 guideline (**PMID 39660328**; **PMID 39647506**).

## 4. Genetic and molecular information

- **Gene.** BNC1, at 15q25.2, encodes basonuclin‑1, a zinc‑finger transcription factor expressed in basal keratinocytes and germ cells.
  - It binds rRNA gene (Pol I) promoters (PMID 10449744) and associates with rDNA on mitotic chromosomes (PMID 10462520).
  - It regulates a subset of rRNA genes (PMID 17878937).
  - In male germ cells it moves from the nucleus to the sperm midpiece during spermiogenesis (PMID 9687312).
  - HGNC ID: not retrieved. RefSeq transcript: NM_001717.4.
- **Variant classes.** Frameshift (c.1065_1069del, p.Arg356fs, pathogenic in ClinVar), nonsense, missense (mostly VUS or likely pathogenic) and multigene microdeletions.
- **Allele frequency.** Not retrieved from gnomAD. The pedigree and missense variants were absent from 332 controls (PMID 30010909).
- **Origin.** Germline. One 15q25.2 deletion was de novo (PMID 32894148). There is no somatic role.
- **Functional consequences: loss of function and haploinsufficiency.**
  - Mutant BNC1 shows abnormal nuclear localization in HEK293T cells (PMID 30010909).
  - BNC1 knockdown lowers BMP15 and p‑AKT and inhibits oocyte meiosis (PMID 30010909).
  - The truncation blocks nuclear translocation of the BNC1/TAF7L complex (PMID 31065688).
  - In plasmid RNA‑seq, different missense and truncating variants change different gene sets (PMID 41833801).
- **Epigenetics.** No data.
- **Chromosomal abnormalities.** Heterozygous 15q25.2 microdeletions:
  - 0.447 Mb, covering HOMER2, FAM103A1, C15orf40, BTBD1, TM6SF1, HDGFRP3 and BNC1 (PMID 32894148). The authors note that among these genes only BNC1 has a known role in reproduction.
  - Larger 15q25.2 deletions (1.6–2.5 Mb) include CPEB1, which earlier authors proposed as the causal gene.
  - CNVs involving BNC1 were found in an Estonian cohort of 301 POF patients versus 3,188 controls (PMID 27301361).
  - 15q25.2 deletions involving BNC1 and CPEB1 were found in 2 Russian adolescents (PMID 41393291).

## 5. Environmental information

No environmental, lifestyle or infectious triggers are documented for POF16. General POI causes, such as chemotherapy, radiotherapy and autoimmunity, are part of the differential diagnosis, not modifiers of POF16.

## 6. Mechanism and pathophysiology

**Causal chain** (mainly from mouse and in vitro work; human steps are inferred from genetics)
1. A heterozygous truncating BNC1 variant or a 15q25.2 deletion **results in** BNC1 haploinsufficiency. *Human genetic evidence:* PMID 30010909, 32894148.
2. Reduced or mislocalized nuclear BNC1 **leads to** impaired BNC1‑dependent transcription in oocytes, affecting Pol I (rRNA) and Pol II genes. *Mouse and in vitro:* PMID 16624857, 30010909.
   - **Branch A.** Loss of BMP15 and p‑AKT signalling **impairs** oocyte meiotic maturation. *In vitro:* PMID 30010909.
   - **Branch B.** Disrupted oocyte lipid metabolism and redox homeostasis **lead to** dysregulation of the NF2–YAP pathway. *Mouse:* PMID 36198708.
3. Under Branch B, the NF2–YAP axis **triggers** oocyte ferroptosis, an iron‑dependent cell death driven by lipid peroxidation (PMID 36198708). The ferroptosis effector link (ACSL4, TFRC) is established in cancer cells and has not been shown in BNC1 oocytes.
4. Ferroptosis and YAP dysregulation **result in** premature primordial follicle activation and excessive follicular atresia. *Mouse:* PMID 36198708.
5. The follicle pool is exhausted early, which **leads to** reduced ovarian reserve, small ovaries and low estradiol, and loss of negative feedback **raises** FSH. *Mouse and human:* PMID 30010909.
6. The clinical result is POI: amenorrhea and infertility in women. *Human.*
   - **Parallel branch in males.** The same truncation causes progressive subfertility and testicular premature aging in mice. *Mouse:* PMID 31065688. Human relevance is unknown.
   - **Possible additional branch.** Basonuclin is a maternal‑effect gene: embryos from basonuclin‑deficient oocytes arrest at the 2‑cell stage. *Mouse RNAi:* PMID 16624857.

**Key quotes** (abstract of PMID 36198708): *"Deficiency of BNC1 results in premature follicular activation and excessive follicular atresia. Mechanistically, BNC1 deficiency triggers oocyte ferroptosis via the NF2‑YAP pathway"* and *"pharmacologic inhibition of YAP signaling or ferroptosis significantly rescues Bnc1 mutation‑induced POI."*

**Other mechanism categories**
- **Molecular pathways.** Hippo/NF2–YAP; ferroptosis; BMP15 and PI3K–AKT; rRNA transcription.
- **Cellular processes.** Ferroptosis; follicle activation; follicular atresia; oocyte meiosis.
- **Metabolic changes.** Lipid metabolism and mitochondrial function: a review summarizes BNC1 as "essential for maintaining mitochondrial function and oocyte lipid metabolism" ([Front Endocrinol 2023](https://doi.org/10.3389/fendo.2023.1174817)).
- **Immune involvement.** None established. Some missense variants dysregulated immune‑related genes in vitro (PMID 41833801).
- **Omics.** RNA‑seq and ChIP‑seq in mouse testis identified BNC1 targets Klhl10, Tex14 and Spatc1 (PMID 31065688). Plasmid RNA‑seq compared variants (PMID 41833801). Microarray data from the basonuclin oocyte‑knockdown study are in GEO GSE4029 ([OmicsDI](https://www.omicsdi.org/dataset/geo/GSE4029)). No single‑cell, spatial or CRISPR‑screen data were found.

**Suggested GO process labels:** ferroptosis; ovarian follicle development; primordial follicle activation (regulation of); ovarian follicle atresia; oocyte maturation / female meiotic division; hippo signaling; rRNA transcription by RNA polymerase I; lipid metabolic process; spermatogenesis.

**Suggested CL labels:** oocyte; primary oocyte; granulosa cell; spermatocyte/spermatid (mouse male).

## 7. Anatomical structures affected

- **Organ and system.** Ovary (primary) and the female reproductive/endocrine system. Secondary effects of estrogen deficiency on bone and the cardiovascular system are general POI consequences. Testis is affected in mice only.
- **Tissue and cell.** Ovarian follicles: oocytes, with granulosa cells inferred.
- **Subcellular.** Nucleus and nucleolus/rDNA (BNC1 localization; PMID 10462520, 30010909); mitochondria; membrane lipid peroxidation.
- **Suggested GO‑CC labels:** nucleus; nucleolus; mitochondrion.
- **Suggested UBERON labels:** ovary; ovarian follicle; testis (model only).
- **Laterality.** Bilateral (systemic germ‑cell defect; inferred).

## 8. Temporal development

- **Onset.** Usually adult; the OMIM/DO definition gives amenorrhea in the early fourth decade. With 15q25.2 deletions it can present in adolescence as primary amenorrhea (PMID 32894148). Onset is insidious.
- **Progression.** Progressive depletion of the follicle pool, usually leading to permanent ovarian failure. No staging system or natural history study exists.
- **Remission.** Not described. Spontaneous intermittent ovarian activity is known in POI generally but has not been documented for POF16.
- **Critical window.** Reproductive years before the reserve is exhausted. Early diagnosis allows fertility preservation (inference, consistent with PMID 32962729, which argues for "early detection and early intervention").

## 9. Inheritance and population

- **Inheritance.** Autosomal dominant via haploinsufficiency (OMIM; PMID 30010909). One case had biallelic missense variants (PMID 32962729).
- **Penetrance and expressivity.** Female‑limited expression. Heterozygous missense variants were inherited from unaffected fathers (PMID 32962729), and the deletion case had a milder phenotype than other 15q25.2 cases (PMID 32894148). Penetrance in female carriers has not been quantified.
- **Anticipation, mosaicism, founder effects.** None reported. One deletion was de novo.
- **Epidemiology.** No prevalence data exist for POF16; it is ultra‑rare, with a few families and tens of variant carriers. POI overall affects about 1–3.7% of women; this range comes from general literature and was not retrieved.
- **Populations reported.** Chinese (PMID 30010909, 39462784, 32962729, 32894148), Estonian (PMID 27301361) and Russian (PMID 41393291).
- **Sex ratio.** The ovarian phenotype affects females only.

## 10. Diagnostics

- **Clinical and laboratory tests.**
  - Serum FSH: the 2024 guideline allows a **single FSH >25 IU/L** with oligo‑ or amenorrhea for diagnosis.
  - Estradiol.
  - AMH, which may be used where the diagnosis is uncertain (PMID 39660328).
  - Pelvic ultrasound for antral follicle count and ovarian size.
- **Genetic testing approach.**
  - First‑line POI work‑up: karyotype and FMR1 premutation testing (ESHRE guideline; [ESHRE 2016, Hum Reprod 31:926](https://academic.oup.com/humrep/article/31/5/926/1752516)).
  - Then a multigene POI panel or WES that includes **BNC1**. BNC1 is on PanelApp's POI panel (Green).
  - Chromosomal microarray or CNV calling to detect 15q25.2 deletions. CNV analysis raised the diagnostic yield in the Russian cohort (PMID 41393291).
  - WES diagnostic studies: PMID 32962729, 42465592.
  - Mitochondrial DNA, repeat‑expansion (other than FMR1) and FISH testing are not relevant.
- **Differential diagnosis.**
  - Turner syndrome and X‑chromosome abnormalities.
  - FMR1 premutation (FXPOI).
  - Autoimmune POI (adrenal and thyroid antibodies).
  - Iatrogenic POI.
  - Other monogenic POI genes (e.g., NOBOX, FIGLA, BMP15, NR5A1, meiosis and DNA‑repair genes).
  - Syndromic POI (e.g., BPES/FOXL2, galactosemia).
- **Screening.** No population screening. Cascade testing of female relatives is reasonable once a familial variant is known (inference).

## 11. Outcome and prognosis

- **Survival.** POF16 is not known to affect survival. There are no mortality data.
- **Morbidity.** Infertility. Long‑term estrogen deficiency raises the risk of osteoporosis, cardiovascular disease and possibly cognitive and psychological effects, as recognized for POI in general (PMID 39660328).
- **Recovery potential.** Ovarian failure is generally irreversible.
- **Prognostic factors.** Age at diagnosis and remaining ovarian reserve (AMH, antral follicle count) are general POI prognostic factors. No POF16‑specific biomarkers exist.

## 12. Treatment

No BNC1‑specific therapy is approved. Management follows general POI guidance (PMID 39660328; [Fertil Steril DOI 10.1016/j.fertnstert.2024.11.007](https://asrm.org/globalassets/_asrm/practice-guidance/practice-guidelines/pdf/evidence-based-guideline-premature-ovarian-insufficiency.pdf)).

| Approach | Details | Suggested NCIT label |
|---|---|---|
| Hormone replacement | Estrogen (with progestogen if a uterus is present) until the average age of menopause; combined oral contraceptive is an alternative. The 2024 guideline updated estrogen dosing and regimens. | Hormone replacement therapy; Estradiol |
| Testosterone | Considered for low libido (limited evidence) | Testosterone |
| Bone health | Calcium, vitamin D, weight‑bearing exercise, DXA monitoring | Calcium supplement; Vitamin D |
| Fertility | Oocyte donation IVF; fertility preservation (oocyte or embryo cryopreservation) if diagnosed early | Oocyte donation; Oocyte cryopreservation |
| Psychological support | Counselling | Counseling |

**Experimental (preclinical only).**
- In Bnc1‑mutant mice, pharmacological YAP inhibition and ferroptosis inhibition rescued the POI phenotype (PMID 36198708). The specific compounds were not retrievable from the abstract.
- No clinical trials, NCT numbers, gene therapy or cell therapy specific to BNC1 were found.
- Pharmacogenomics: not applicable.

## 13. Prevention

- **Primary prevention.** Not possible apart from reproductive genetic options.
- **Genetic counselling.** 50% transmission risk per pregnancy for heterozygotes. Daughters are at risk of POI; sons may carry the variant unaffected or show undetermined effects. Preimplantation or prenatal testing is possible once the variant is known.
- **Secondary prevention.** Testing at‑risk female relatives allows early fertility planning or oocyte cryopreservation (inference consistent with PMID 32962729).
- **Tertiary prevention.** Hormone therapy to prevent bone and cardiovascular complications (PMID 39660328).
- **Not applicable.** Vaccination, public health and environmental interventions.

## 14. Other species and natural disease

- **Naturally occurring disease.** No BNC1‑related disease in animals was found (OMIA not queried successfully).
- **Orthologs.** Mouse *Bnc1*; rat *Bnc1* ([RGD](https://rgd.mcw.edu/rgdweb/report/gene/main.html?id=1319162)).
- **Paralog.** Zebrafish *bnc2* mutants show a female fertility defect (PMID 19956727), which suggests a conserved role of basonuclins in oogenesis (inference).
- **Zoonotic potential.** None.

## 15. Model organisms

| Model | Type | Phenotype | Recapitulation | PMID |
|---|---|---|---|---|
| Bnc1 truncation knock‑in mouse (human frameshift) | Knock‑in | Female infertility, raised FSH, smaller ovaries, fewer follicles | Good: reproduces the hormonal and ovarian‑reserve phenotype | 30010909 |
| Same Bnc1 mutant mouse | Knock‑in | Premature follicle activation, atresia, oocyte ferroptosis via NF2–YAP; rescued by YAP and ferroptosis inhibitors | Mechanistic | 36198708 |
| Same, males | Knock‑in | Progressive subfertility, testicular premature aging; BNC1–TAF7L complex | Male phenotype not established in humans | 31065688 |
| Oocyte‑specific transgenic RNAi knockdown | Transgenic | Female subfertility; oocyte Pol I and Pol II transcription defects; embryos arrest at the 2‑cell stage | Partial; shows a maternal‑effect role | 16624857 |
| Basonuclin‑null mouse | Knockout | Corneal epithelial homeostasis and wound‑repair defects | Shows non‑reproductive functions | 17971852 |
| Human oocyte and HEK293T systems | In vitro | Mislocalization of mutant protein; BMP15 and p‑AKT reduction; impaired meiosis | Cellular | 30010909 |

**Limitations of the models.**
- Most of the data come from a single group (Zhejiang University).
- The NF2–YAP–ferroptosis axis has not been validated in human ovaries.
- The male phenotype has no human correlate yet.

**Resources.** MGI (OMIM:618723 disease page), RGD and GEO GSE4029.

---

## Key references
- PMID 30010909: Zhang D et al. *Hum Mol Genet* 2018;27:3787–3800. doi:10.1093/hmg/ddy261
- PMID 36198708: Wang F et al. *Nat Commun* 2022;13:5871. doi:10.1038/s41467-022-33323-8 (PMC9534854)
- PMID 31065688: *J Mol Cell Biol* 2020;12:71–83. doi:10.1093/jmcb/mjz035
- PMID 39462784: *Clin Genet* 2025;107:117–119. doi:10.1111/cge.14639
- PMID 41833801: *Gene* 2026;992:150104. doi:10.1016/j.gene.2026.150104
- PMID 32962729: Liu H et al. *J Ovarian Res* 2020 (PMC7510158)
- PMID 32894148: Chen Z et al. *BMC Med Genomics* 2020;13:126 (PMC7487592)
- PMID 27301361: Tšuiko O et al. *Hum Reprod* 2016;31:1913–1925 (PMC4974666)
- PMID 41393291: Tsabai et al. *Front Endocrinol* 2025 (doi:10.3389/fendo.2025.1687148)
- PMID 16624857: Ma J et al. *Development* 2006;133:2053–2062 (doi:10.1242/dev.02371)
- PMID 39660328 / 39647506: ESHRE/ASRM/CREW‑IMS POI guideline, 2024
- Databases: [OMIM via MGI](https://www.informatics.jax.org/disease/OMIM:618723); [ClinVar Miner](https://clinvarminer.genetics.utah.edu/variants-by-mondo-condition/32881/gene/BNC1/pathogenic); [PanelApp Australia](https://panelapp-aus.org/panels/3166/gene/BNC1/); [LOVD](https://databases.lovd.nl/shared/diseases/06284); [GTR](https://https.ncbi.nlm.nih.gov/gtr/conditions/C5231474)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 31 |
| Resolved | 31 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 1 |
| Quoted claims found in source | 0 |
| Quoted claims **not** found in source | 1 |
| References weighed for topical relevance | 31 |
| On topic | 16 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `DOI:10.3389/fendo.2023.1174817` *(abstract only)*: "essential for maintaining mitochondrial function and oocyte lipid metabolism"
  - closest text in source: "Hence, therapeutic interventions targeting iron metabolism disorders, and Hippo/YAP signal may alter the consequences of the impaired developmental process based on our hypothesis, which provides potential targets and inspiration for further drug discovery and development applied to clinical treatment."

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 2 |
| Resolved | 0 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 2 |

### Terms the ontology service could not be reached for

1 term(s) could not be checked because the ontology service was unreachable (a timeout, 5xx, 408 or 429), not because anything looks wrong with them. Re-run when the service is reachable -- the label cache resumes, so only the unresolved terms are retried:

- `MONDO:0032881` (2 mentions)

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `OMIM`.

No term could be looked up either way, so nothing here was confirmed or contradicted.