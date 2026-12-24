---
provider: claude_code
model: claude-haiku-5-5, claude-opus-4-8
cached: false
start_time: '2026-12-23T22:27:51.808715'
end_time: '2026-12-23T22:34:35.420969'
duration_seconds: 403.61
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Familial Isolated Congenital Asplenia
  mondo_id: MONDO:0010066
  category: Mendelian
  causal_genes: RPSA
  omim_id: OMIM:271400
  synonyms: isolated congenital asplenia; congenital asplenia; ICA; ICAS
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
  web_search_requests: 15
  num_turns: 32
  total_cost_usd: 1.7833086599999999
  session_id: ff93d816-6a69-489b-967c-d8b667713629
  stop_reason: end_turn
  permission_denials: 1
  denied_tools:
  - Read
  tool_calls: 50
  retrieval_calls: 49
  assistant_text_blocks: 10
citation_count: 5
reference_validation:
  total_references: 12
  verified: 12
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 6
  quotes_valid: 3
  quotes_unsupported: 3
  unsupported_quote_references:
  - DOI:10.1126/science.1234864
  - PMC:PMC6112730
  - PMC:PMC5735542
  relevance_assessed: 12
  on_topic: 11
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 18
  verified: 14
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 14
  labels_matching: 13
  labels_variant: 1
  not_configured: 3
  not_configured_terms:
  - OMIM:271400
  - EXT_ID:23579497
  - ORPHA:101351
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Familial Isolated Congenital Asplenia
- **MONDO ID:** MONDO:0010066 (if available)
- **Causal gene(s):** RPSA
- **OMIM:** OMIM:271400
- **Synonyms:** isolated congenital asplenia; congenital asplenia; ICA; ICAS
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Familial Isolated Congenital Asplenia** covering all of the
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

I'll research Familial Isolated Congenital Asplenia (ISA, RPSA gene). Let me begin by retrieving sources.

Let me retrieve the primary sources in detail and gather more specific data.

The fetches hit blocks. Let me check the proxy README and try alternative sources (Europe PMC).

Good — I have the two primary papers. Let me gather variant details, the French survey, mechanism studies, and recent reviews.

Let me retrieve variant details, RPSA protein function, and a recent GeneReviews/review source.

I have strong coverage. Let me make a final attempt at specific variant nomenclature and confirm gene/ontology identifiers.

Let me retrieve the OMIM entry and the microdeletion paper for completeness.

One more attempt for the specific variant list via the open bioRxiv preprint and a PNAS retry.

Let me verify key ontology identifiers before writing.

I now have enough well-sourced material to write the report. A few full-text sources (OMIM entry, the two primary papers' full texts) were blocked by bot-verification or server errors, so per-variant nomenclature is reported only where I could confirm it; I flag those gaps inline.

---

# Familial Isolated Congenital Asplenia (ICA/ICAS) — Disease Characteristics Research Report

**Interpretation note:** This report covers the Mendelian disorder **Familial Isolated Congenital Asplenia** (MONDO:0010066; OMIM:271400), whose principal causal gene is **RPSA** (ribosomal protein SA; HGNC:6502). This is distinct from asplenia occurring as part of heterotaxy/Ivemark syndrome; by definition ICA affects only the spleen with no other developmental defect. Several authoritative full texts (OMIM 271400, the PMC/PubMed copies of the two primary RPSA papers, Orphanet, MedlinePlus) were unreachable this session due to bot-verification interstitials or server errors; I relied on the Europe PMC bibliographic/abstract API, one open-access case report retrieved in full, and curated-resource search snippets, and I note where variant-level detail could not be confirmed.

---

## 1. Disease Information

**Overview.** Isolated congenital asplenia (ICA) is the congenital absence of the spleen in individuals with no other developmental defect. Per the Bolze et al. 2013 abstract, ICA is "characterized by the absence of a spleen at birth in individuals with no other developmental defects," and affected individuals are "prone to life-threatening bacterial infections" (Europe PMC core record for PMID 23579497; https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:23579497). The 2018 follow-up frames it still more sharply: "Isolated congenital asplenia (ICA) is the only known human developmental defect exclusively affecting a lymphoid organ" (Europe PMC core record for PMID 30072435; Bolze et al., PNAS 2018). The causal gene for the best-characterized form is **RPSA**, encoding ribosomal protein SA.

**Key identifiers (looked up this session):**
- MONDO:0010066 (familial isolated congenital asplenia) — given in the task and corroborated by the NORD/rarediseases.org MONDO page (https://rarediseases.org/mondo-disease/familial-isolated-congenital-asplenia/) and search aggregation.
- OMIM:271400 (ASPLENIA, ISOLATED CONGENITAL; ICAS) — cross-referenced in multiple records (e.g., Oszer 2021, which cites "OMIM #271400").
- Orphanet ORPHA:101351 (familial isolated congenital asplenia) — from search aggregation of Orphanet/Phenodis records.
- MedGen CUI C0685889; KEGG DISEASE H01435 ("Congenital asplenia").
- ICD-10: Q89.01 ("Asplenia (congenital)"); maps to the same concept per DisGeNET cross-reference.
- Causal gene RPSA: HGNC:6502, NCBI Gene 3921, Ensembl ENSG00000168028, UniProt P08865, gene OMIM 150370, cytoband 3p22.1 (NCBI Gene / Human Protein Atlas).

**Synonyms:** isolated congenital asplenia; congenital asplenia; ICA; ICAS; familial asplenia; congenital hypoplasia of spleen (MedlinePlus Genetics snippet).

**Source type.** Evidence is a mix of aggregated disease-level resources (OMIM, Orphanet, MedlinePlus, KEGG) and individual-patient data aggregated into case series and kindred studies (Mahlaoui 2011; Bolze 2013, 2018; Iijima 2017; Oszer 2021). There is no large EHR-derived cohort; the disease is ultra-rare and the literature is built from kindreds and case reports.

---

## 2. Etiology

**Primary cause — genetic.** The dominant known cause is heterozygous loss-of-function/haploinsufficiency variants in **RPSA**. Bolze et al. 2013 identified "heterozygous mutations in RPSA in 18 patients from eight kindreds" and concluded the mutations "cause autosomal dominant ICA by haploinsufficiency" (Europe PMC core, PMID 23579497; *Science* 340(6135):976–978; DOI 10.1126/science.1234864). The 2018 expansion found that "40 of 73 ICA patients (55%) and 23 of 56 kindreds (41%)" carried RPSA mutations in translated or untranslated exons (Europe PMC core, PMID 30072435; *PNAS* 115(34):E8007–E8016; DOI 10.1073/pnas.1805437115). MedlinePlus summarizes that "about 40 percent of cases … are caused by mutations in a gene called RPSA," and KEGG states more than half (H01435).

**Genetic risk factors / loci:**
- **Causal variants in RPSA**: nonsense, frameshift, missense, whole-gene deletion, and 5′-UTR splice-disrupting variants (see §4).
- A **recurrent mutational hotspot at codon 180 (p.Arg180Gly / "R180G")** — the 2018 study attributes its recurrence "to a mutational hotspot rather than a founder effect" (search aggregation of PNAS 2018 / PMC6112730).
- A single **candidate NKX2-5 heterozygous variant** was noted in one kindred in the 2013 study, but exome analysis favored RPSA; NKX2-5/TLX1 have not been established as human ICA genes (search aggregation; mouse-focused literature).

**Environmental risk factors.** None established. ICA is a congenital, genetically determined developmental defect; no toxin, infection, or maternal exposure has been shown to cause it. Sex and family history matter only insofar as inheritance (autosomal dominant). *Not applicable / none identified.*

**Protective factors (genetic or environmental).** None identified for disease occurrence. (Prophylactic vaccination/antibiotics protect against the *consequence* — invasive infection — not against asplenia itself; see §12–13.)

**Gene–environment interactions.** The clinically decisive interaction is between the genetic absence of splenic function and exposure to **encapsulated bacteria** (chiefly *Streptococcus pneumoniae*): the host cannot clear these opsonization-dependent organisms, so environmental encounter with the pathogen determines whether and when life-threatening infection occurs (Mahlaoui 2011; Iijima 2017). No classical GxE modifier data (CTD/PheGenI) exist for ICA.

---

## 3. Phenotypes

ICA has a deliberately narrow phenotype — by definition the spleen is the only affected organ — so the "phenotypes" are the absent spleen plus the secondary consequences of hyposplenism.

| Phenotype | Type | Onset | Severity/course | Frequency | Suggested HPO term |
|---|---|---|---|---|---|
| Absence of spleen / asplenia | Physical/structural (imaging) | Congenital | Fixed, lifelong | ~100% (defining) | HP:0001746 (Asplenia); parent HP:0010451 (Aplasia/Hypoplasia of the spleen); HP:0001743 (Abnormality of the spleen) |
| Invasive bacterial infection / sepsis | Clinical (infectious) | Infancy–childhood, often first presentation | Severe, often fulminant; episodic | Very high — first sign of disease in 25/32 (78%) of a review cohort (Iijima 2017); 15/20 had invasive infection (Mahlaoui 2011) | HP:0100806 (Sepsis); HP:0002719 (Recurrent infections) |
| Howell-Jolly bodies on blood smear | Laboratory abnormality | Congenital/lifelong | Marker, not harmful | Present but not universal: 56% of sporadic, 41% of familial cases (Iijima 2017, P=0.21) | HP:0032550 (Howell-Jolly bodies) |
| Thrombocytosis / other hyposplenic blood film changes | Laboratory abnormality | Variable | Mild | Variable (e.g., leukocytosis/high Hb in Oszer 2021 case) | — (not independently looked up) |

**Onset/severity/progression.** The structural defect is congenital and stable; the clinical danger is **episodic** invasive infection. In many patients the disorder is clinically silent until the first overwhelming infection — "most sporadic ICA cases were detected only after the onset of overwhelming infection" (Iijima 2017, PMC5735542).

**Quality-of-life impact.** No ICA-specific EQ-5D/SF-36/PROMIS data were retrievable. Qualitatively, QoL burden derives from lifelong infection risk, mandatory antibiotic prophylaxis and vaccination, and caregiver vigilance about fever (counseling parents "about prompt medical attention after the onset of fever" — Iijima 2017). *Formal QoL instruments: not available for this disease.*

---

## 4. Genetic / Molecular Information

**Causal gene.** RPSA — ribosomal protein SA (HGNC:6502; NCBI Gene 3921; Ensembl ENSG00000168028; UniProt P08865; gene OMIM 150370; chromosome 3p22.1, GRCh37 ~chr3:39,406,716–39,426,255 per Human Protein Atlas/NCBI).

**Pathogenic variants.**
- **Variant types.** Bolze 2013 reported "a nonsense mutation, a frameshift duplication, and five different missense mutations" across the first 8 kindreds (Europe PMC core, PMID 23579497). Bolze 2018 added 11 further protein-coding mutations plus "the first two 5′-UTR mutations in RPSA, which disrupt mRNA splicing," and a whole literature now spanning missense, nonsense, frameshift, splice/UTR, and whole-gene deletion.
- **Recurrent allele.** p.Arg180Gly (R180G) is recurrent, arising at a mutational hotspot (search aggregation of PNAS 2018). *I could not retrieve the full per-variant cDNA/protein list (e.g., exact c. coordinates for each of the 7–8 original alleles) because the Science/PNAS full texts and OMIM were blocked this session; this list should be completed from OMIM 271400 allelic variants and PNAS Table S-data.*
- **Whole-gene deletion.** Oszer et al. 2021 (*Molecular Cytogenetics* 14:51; PMID 34781974; DOI 10.1186/s13039-021-00571-0) reported "a heterozygous 337.2 kb deletion encompassing the RPSA gene" (coordinates arr[GRCh37] 3p22.2p22.1(39357060–39694267)x1), de novo, and called it "the first report showing a deletion of the whole of RPSA as a cause of isolated asplenia" — strong support for haploinsufficiency as the mechanism.
- **Classification (ACMG/AMP).** Truncating and whole-gene-deletion alleles are loss-of-function and generally pathogenic; the literature notes "a high proportion of truncating mutations and strong purifying selection operating on the RPSA locus point to haploinsufficiency rather than negative dominance" (search aggregation, review). *Per-variant ClinVar classifications were not individually retrieved.*
- **Allele frequency.** These are rare/private disease alleles; a CNV-database (DECIPHER v9.32) search in Oszer 2021 found RPSA copy-number events in only 9/40,448 records (8 duplications, no deletion), frequency <0.02%.
- **Origin.** Germline. De novo events are common: "RPSA ICA-causing mutations were demonstrated to be de novo in 7 of the 23 probands" (Bolze 2018). No somatic role.
- **Functional consequence.** Loss of function → **haploinsufficiency** (reduced quantity of functional ribosomal protein SA).

**Modifier genes.** Not established. Incomplete penetrance (see §9) implies the existence of genetic or stochastic modifiers, and the authors suggest some alleles may be **hypomorphic**, reducing RPSA less than null alleles (search aggregation of PNAS 2018), but no specific modifier locus is defined.

**Epigenetic information.** No disease-specific methylation/histone data retrieved. *Not available.*

**Chromosomal abnormalities.** The 337.2 kb 3p22.1 germline microdeletion (Oszer 2021) is the only reported large-scale lesion; it co-deletes SLC25A38, SNORA6, SNORA62, and MOBP, yet produced the isolated-asplenia phenotype, consistent with RPSA being the driver.

**Suggested ontology terms:** HGNC:6502 (RPSA); GO:0030490 (maturation of SSU-rRNA); GO:0048536 (spleen development).

---

## 5. Environmental Information

- **Environmental/toxic/occupational factors:** none implicated — ICA is genetic/developmental. *Not applicable.*
- **Lifestyle factors:** none causal. *Not applicable.*
- **Infectious agents:** infections do not *cause* ICA; rather, ICA predisposes to invasive infection by **encapsulated bacteria**, predominantly *Streptococcus pneumoniae* (NCBITaxon:1313), which caused 61% of invasive bacterial infections in the French series (Mahlaoui 2011). Other encapsulated organisms relevant in asplenia generally include *Neisseria meningitidis* and *Haemophilus influenzae* type b (asplenia-management literature).

---

## 6. Mechanism / Pathophysiology

**Ordered causal chain (initiating lesion → clinical manifestation):**

1. A heterozygous loss-of-function lesion in **RPSA** (nonsense, frameshift, missense, 5′-UTR splice-disrupting, or whole-gene deletion) **leads to** reduced output of functional ribosomal protein SA from the mutant allele (Bolze 2013 — "haploinsufficiency"; Oszer 2021 — whole-gene deletion).
2. Reduced ribosomal protein SA **results in** haploinsufficiency — roughly half-normal functional protein in affected cells (demonstrated: expression studies in Bolze 2013; reinforced by the whole-gene-deletion case).
3. Ribosomal protein SA is required for processing of the 20S pre-rRNA to mature 18S rRNA in a late step of **40S (small) ribosomal subunit maturation** (UniProt P08865 annotation; GO:0030490). Its haploinsufficiency is therefore **inferred to** impair small-subunit ribosome biogenesis in a dose-sensitive manner.
4. This impairment **leads to** a selective developmental failure of the spleen. *Why a ubiquitously expressed ribosomal protein produces an organ-restricted phenotype is unresolved;* the authors hypothesize **"specialized ribosomes"** with cell-type-specific translational roles (search aggregation of PNAS 2018). **This step is the key inferential gap** — the link from ribosomopathy to spleen-specific agenesis is proposed, not mechanistically demonstrated.
5. Branch point — spleen developmental program: in mouse models the spleen arises from splenic mesenchyme under a transcription-factor network (Tlx1/Hox11, Nkx2-5, Bapx1/Nkx3-2, Pbx1, Wt1, Pod1/Capsulin). *Tlx1*-null mice are "asplenic with no other abnormalities," resembling human ICA, and a **Pbx1/Nkx2-5/p15 regulatory module** is essential for spleen ontogeny (Koss et al. 2012; Brendolan/Kanzler developmental studies — search aggregation). How RPSA haploinsufficiency intersects this network in humans is **not established** (no human TLX1/NKX2-5/WT1 ICA mutations proven).
6. Absence of a functional spleen **results in** loss of splenic filtration (pitting) and of the splenic marginal-zone B-cell/macrophage compartment, **leading to** impaired clearance and opsonization of encapsulated bacteria.
7. On environmental exposure to encapsulated bacteria, this **results in** fulminant invasive bacterial infection / overwhelming sepsis — the principal cause of morbidity and death (Mahlaoui 2011; Iijima 2017). The blood-film hallmark **Howell-Jolly bodies** reflect the lost pitting function (HP:0032550).

**Upstream vs downstream.** Upstream: RPSA haploinsufficiency → ribosome-biogenesis defect. Midstream (inferred): disrupted spleen developmental program → agenesis. Downstream: functional immunodeficiency → invasive infection.

**Cell types / processes.** Ribosome biogenesis/cytoplasmic translation in developing splenic mesenchyme (upstream); splenic marginal-zone macrophages and B cells and innate opsonophagocytosis (downstream). **Molecular pathway:** ribosome assembly / translation (RPSA/40S), not a classical signaling cascade. **Protein dysfunction:** quantitative loss (haploinsufficiency), not aggregation or dominant-negative. **Immune involvement:** functional immunodeficiency to encapsulated bacteria.

**Molecular profiling / advanced technologies (transcriptomics, proteomics, metabolomics, single-cell, CRISPR screens):** *no ICA-specific datasets retrieved — not available.*

**Suggested ontology terms:** GO:0030490 (maturation of SSU-rRNA); GO:0048536 (spleen development); GO:0048534 (hematopoietic or lymphoid organ development); UBERON:0002106 (spleen); UBERON:0006293 (spleen primordium).

---

## 7. Anatomical Structures Affected

- **Organ level — primary:** spleen — complete absence (UBERON:0002106; developmental precursor UBERON:0006293, "spleen primordium"). **Body system:** immune/lymphoid (hematopoietic or lymphoid organ development, GO:0048534).
- **Secondary involvement:** none structurally; the "secondary" burden is functional immunodeficiency and its consequences (bloodstream, meninges, lungs as sites of invasive infection). By definition there is **no cardiovascular malformation** (a diagnostic exclusion criterion — Mahlaoui 2011).
- **Tissue/cell level:** splenic mesenchyme/anlage fails to develop; the functional deficit is in splenic marginal-zone macrophages and marginal-zone B lymphocytes (clearance of encapsulated bacteria). *Specific CL terms not independently looked up — left unassigned rather than guessed.*
- **Subcellular level:** the molecular defect localizes to **cytoplasmic ribosome/40S small subunit** biogenesis (ribosomal protein SA is a 40S component; the alias 37/67 kDa laminin receptor also places a pool at the cell surface/plasma membrane). *Specific GO cellular-component IDs not independently verified here.*
- **Localization / laterality:** single midline/left-upper-quadrant organ; the defect is complete agenesis (not lateralized).

---

## 8. Temporal Development

- **Onset:** congenital (the spleen never forms). Clinical onset of disease consequences is typically **infancy to early childhood**, frequently as the first invasive infection; Oszer 2021's patient presented at ~6 months.
- **Onset pattern:** the anatomic defect is fixed from birth; clinical presentation is often **acute/fulminant** (overwhelming sepsis) against an otherwise silent background.
- **Progression/course:** the structural defect is **stable and lifelong**; the clinical course is **episodic**, punctuated by discrete, potentially fatal invasive infections. Risk is lifelong (asplenia-management literature notes serious infection risk persisting for decades).
- **Disease duration:** lifelong (chronic, non-remitting predisposition).
- **Remission:** not applicable to the anatomic defect; infection risk is **mitigated but not abolished** by vaccination and antibiotic prophylaxis.
- **Critical period / window of opportunity:** early diagnosis is decisive — Oszer 2021: "Diagnosis should be completed in early childhood," enabling antibiotic prophylaxis and extra vaccination before the first overwhelming infection. Iijima 2017 stresses that early detection via Howell-Jolly bodies and imaging is life-saving, even absent family history.

---

## 9. Inheritance and Population

**Epidemiology.**
- Prevalence is uncertain and figures diverge: MedlinePlus states worldwide prevalence is unknown; one French population estimate is ~1 per 2 million newborns; Mahlaoui 2011 is cited as an **incidence of 0.51 per 1,000,000 births** in France (birth records 1957–2006). Orphanet/Phenodis list "no data available." **The disease is ultra-rare.**
- There is no reliable global incidence; the literature is built from <100 genetically characterized patients (73 ICA patients / 56 kindreds analyzed in Bolze 2018).

**Genetic parameters (RPSA form):**
- **Inheritance:** autosomal dominant (Bolze 2013; Orphanet lists autosomal dominant).
- **Penetrance:** initially reported complete ("The clinical penetrance in these kindreds is complete," Bolze 2013), later revised to **incomplete**: "6 of 18 (33%) protein-coding mutations and the two (100%) 5′-UTR mutations display incomplete penetrance" (Bolze 2018). MedlinePlus: "not everyone with an RPSA gene mutation develops the condition."
- **Expressivity:** essentially binary (spleen present vs absent); incomplete penetrance rather than graded expressivity dominates.
- **De novo rate:** high — 7/23 probands de novo (Bolze 2018).
- **Sporadic vs familial:** RPSA mutations in 11/43 sporadic kindreds (26%) vs 12/13 multiplex kindreds (92%) (Bolze 2018). Mahlaoui 2011 cohort: 5 sporadic / 15 familial.
- **Founder effect:** the recurrent R180G is attributed to a **mutational hotspot, not a founder effect** (Bolze 2018).
- **Genetic anticipation / germline mosaicism / consanguinity:** no evidence of anticipation (not a repeat-expansion disorder); Mahlaoui 2011 kindreds were "neither related nor consanguineous." Germline mosaicism not specifically reported.
- **Carrier frequency:** not applicable in the recessive sense (dominant disorder); population CNV frequency at the locus <0.02% (Oszer 2021).

**Population demographics.**
- **Sex ratio:** no strong skew; Mahlaoui 2011 cohort was 12 male / 8 female (autosomal, not sex-linked).
- **Ethnic/geographic distribution:** cases reported across Europe and worldwide (the Bolze 2018 author/kindred list spans many countries); no endemic concentration. No variant-specific geographic clustering established (hotspot, not founder).
- **Age distribution:** congenital onset; clinical detection skews to infancy/childhood.

---

## 10. Diagnostics

**Clinical/laboratory tests.**
- **Peripheral blood smear for Howell-Jolly bodies (HP:0032550):** the first-line clue. Mahlaoui 2011 defined ICA by "the presence of Howell-Jolly bodies, a lack of detectable spleen, and no detectable cardiovascular malformation." Caveat: present in only ~41–56% of cases (Iijima 2017), so a normal smear does not exclude ICA.
- **Other film findings:** thrombocytosis/leukocytosis, target cells (hyposplenism pattern); Oszer 2021 noted leukocytosis and raised Hb.

**Imaging.**
- **Abdominal ultrasound** as first-line to document absent spleen; recommended in any child with *S. pneumoniae* sepsis (2012/2017 reviews). 
- **CT/angio-CT or scintigraphy** for confirmation and to assess splenic vasculature; Oszer 2021 used angio-CT showing "a narrow splenic artery and no normal splenic vein." Exclusion of cardiovascular malformation (echocardiography) is required to distinguish ICA from heterotaxy.

**Genetic testing.**
- **Single-gene / targeted NGS of RPSA** is the primary molecular test; **exome sequencing** discovered the gene and is used when panels are negative. Note that coding-region panels miss the **5′-UTR** and large deletions.
- **Chromosomal microarray / SNP array** is needed to detect the ultra-rare whole-gene deletion (Oszer 2021 found the 337.2 kb deletion by SNP microarray only after targeted NGS was negative).
- Mitochondrial, repeat-expansion, and karyotype testing are not informative (karyotype was normal 46,XX in Oszer 2021).

**Omics-based diagnostics:** not established for ICA. *Not applicable.*

**Clinical criteria & differential diagnosis.** Working criteria = Howell-Jolly bodies + undetectable spleen + no cardiovascular malformation (Mahlaoui 2011). **Differential:** heterotaxy/Ivemark syndrome with asplenia (distinguished by associated cardiac/situs anomalies), functional asplenia (e.g., sickle cell autosplenectomy), surgical/traumatic splenectomy, and splenic hypoplasia in other syndromes.

**Screening.** No population newborn screening exists. **Cascade testing** of relatives in RPSA-positive kindreds is warranted (autosomal dominant, incomplete penetrance). A blood smear + ultrasound should be considered in any infant/child with pneumococcal sepsis and in first-degree relatives of probands.

---

## 11. Outcome / Prognosis

- **Mortality:** historically high and driven by invasive infection. Mahlaoui 2011: "9 patients (45%) died from fulminant infection." Iijima 2017 literature review: severe invasive bacterial infection was the first sign in 25/32 (78%), and 12 patients died. General asplenia literature cites overwhelming post-splenectomy/asplenic infection mortality "as high as 50% without vaccines or antibiotic prophylaxis."
- **Prognostic drivers:** early diagnosis before first infection, adherence to vaccination and antibiotic prophylaxis, and prompt treatment of febrile episodes. With these measures, outcomes improve substantially, though risk is never eliminated.
- **Morbidity/disability:** between infections, affected individuals are generally well with no intrinsic organ disability; the burden is the lifelong infection risk and its management. The anatomic defect itself is non-progressive.
- **Complications:** overwhelming sepsis, pneumococcal meningitis (fulminant pneumococcal meningitis is a reported presentation — PMC5735542), and other encapsulated-organism invasive disease.
- **Recovery potential:** the spleen cannot regenerate; "recovery" means prevention of infection, not cure.
- **QoL measures / prognostic biomarkers:** no validated ICA-specific instruments or molecular prognostic biomarkers retrieved. *Not available.*

---

## 12. Treatment

There is **no treatment for the anatomic defect**; management is entirely preventive/supportive, directed at the functional asplenia.

- **Antibiotic prophylaxis (NCIT concept: antibiotic prophylaxis):** long-term oral prophylaxis, classically **penicillin V** (amoxicillin used in Oszer 2021; historical alternatives amoxicillin-clavulanate, TMP-SMX, cefuroxime). Prophylaxis is emphasized for young children and the highest-risk early years; pediatric asplenia sources note immunizations alone are insufficient, "making antibiotic prophylaxis a second, vital aspect of care." *Dosing/duration should follow current national guidance.*
- **Immunization (see §13):** pneumococcal, meningococcal (including infant Men primary series), and Hib vaccines — the cornerstone of risk reduction.
- **Emergency/"standby" antibiotics and febrile-illness protocol:** patients/families are counseled to seek immediate care and begin empiric antibiotics for any fever (Iijima 2017).
- **Supportive care:** aggressive early treatment of suspected invasive infection (prompt parenteral broad-spectrum antibiotics).

**Advanced/experimental therapeutics** (gene therapy, cell therapy, RNA therapies, targeted/immunotherapies): **none** developed or in trials for ICA — the organ cannot be restored and the disorder is ultra-rare. *Not applicable / none identified (no ClinicalTrials.gov ICA interventional trials retrieved).*

**Pharmacogenomics, surgical/interventional, rehabilitative therapies:** not applicable.

**Treatment outcomes.** Vaccination + prophylaxis + education markedly reduce invasive-infection mortality versus the untreated ~45–50% figures, but residual lifelong risk persists; adverse events are those of the vaccines/antibiotics used.

*Suggested NCIT intervention concepts (labels; exact NCIT IDs not independently looked up this session): antibiotic prophylaxis; pneumococcal vaccination; meningococcal vaccination; Haemophilus influenzae type b vaccination.*

---

## 13. Prevention

**Primary prevention (of infection, not of asplenia):**
- **Vaccination** against encapsulated bacteria — pneumococcal (conjugate + polysaccharide), meningococcal (e.g., infant MenACWY four-dose primary series at 2, 4, 6, 12–15 months noted in pediatric asplenia literature; MenB as indicated), and **Hib** (given even after prior Hib infection, since natural infection "does not confer lasting protection"). Pre-elective-splenectomy timing (≥14 days before) does not apply to congenital asplenia, where vaccination should begin as soon as diagnosis is made.
- **Antibiotic prophylaxis** (penicillin/amoxicillin) as above.

**Secondary prevention / early detection:** systematic blood-smear search for Howell-Jolly bodies and abdominal imaging in any child with pneumococcal sepsis or a relevant family history (Iijima 2017); cascade genetic/clinical screening in RPSA kindreds.

**Tertiary prevention:** patient/family education with a written febrile-illness action plan, emergency antibiotics, medical-alert identification, and maintenance of an asplenia registry (asplenia-management literature).

**Genetic counseling:** autosomal dominant inheritance with **incomplete penetrance** and a significant **de novo** rate (Bolze 2018) must be conveyed; prenatal/preimplantation testing is theoretically possible in known-variant families but not routinely described in the literature retrieved.

**Public-health/environmental interventions:** none specific beyond vaccination programs.

---

## 14. Other Species / Natural Disease

- **Model-organism orthologs:** RPSA is highly conserved; a mouse ortholog (*Rpsa*) exists (MGI gene), and the ribosomal/laminin-receptor protein is conserved broadly across eukaryotes (UniProt P08865 orthology). *Exact NCBI Gene IDs for orthologs not individually looked up this session.*
- **Naturally occurring ICA in other species:** no OMIA entry or veterinary natural-disease report for RPSA-related isolated asplenia was retrieved. *Not available.*
- **Comparative biology:** the spleen developmental program is conserved; mouse *Tlx1*-null animals are "asplenic with no other abnormalities," a recognized phenocopy of human isolated congenital asplenia (developmental-biology literature). Evolutionary conservation of RPSA's ribosome-biogenesis role is strong (its 18S/40S-maturation function is conserved to yeast).
- **Transmission / zoonotic potential:** none — this is a non-transmissible germline developmental disorder. *Not applicable.*

**Suggested taxon term:** NCBITaxon:9606 (*Homo sapiens*) for the human disease; *S. pneumoniae* NCBITaxon:1313 as the chief infecting organism.

---

## 15. Model Organisms

- **Mouse (the principal informative system).** No published *Rpsa*-haploinsufficient mouse recapitulating ICA was retrieved; homozygous ribosomal-protein knockouts are typically embryonic-lethal, which likely complicates modeling. Instead, the **transcription-factor knockouts** of the spleen developmental network serve as asplenia models:
  - ***Tlx1 (Hox11)*-null mice** are asplenic with no other abnormalities — the closest phenocopy of human ICA (developmental-biology literature; search aggregation).
  - ***Bapx1 (Nkx3-2)*-null embryos** exhibit asplenia and lack Hox11 expression at ~E12.
  - **Conditional *Pbx1* deletion in spleen mesenchyme (Nkx2-5-Cre)** disrupts a **Pbx/Nkx2-5/p15 module** essential for spleen development (Koss et al. 2012), explicitly linked to human ICA.
  - *Pbx1/Hox11* genetically interact; loss of either reduces splenic progenitor proliferation and anlage expansion (2005 developmental study).
- **Zebrafish/invertebrate/cellular models:** no RPSA–spleen zebrafish study was found. In vitro, RPSA function has been studied in ribosome-biogenesis/laminin-receptor contexts, not as a dedicated ICA disease model. *Largely not available for RPSA-specific ICA.*
- **Phenotype recapitulation & limitations.** The TF-knockout mice reproduce the *isolated asplenia* phenotype well, but they model the **downstream developmental program**, not the **RPSA ribosomopathy** itself; the mechanistic bridge from RPSA haploinsufficiency to this program in humans remains unmodeled and unproven (the central open question of the field).
- **Resources:** MGI (mouse *Rpsa*, *Tlx1*, *Nkx2-5*, *Pbx1*, *Nkx3-2*); no ICA-specific repository.

---

## Key References (retrieved this session)

1. Bolze A, Mahlaoui N, Byun M, … Casanova JL. **Ribosomal protein SA haploinsufficiency in humans with isolated congenital asplenia.** *Science* 2013;340(6135):976–978. PMID 23579497; PMCID PMC3677541; DOI 10.1126/science.1234864. (Europe PMC core record.)
2. Bolze A, Boisson B, Bosch B, … Casanova JL. **Incomplete penetrance for isolated congenital asplenia in humans with mutations in translated and untranslated RPSA exons.** *PNAS* 2018;115(34):E8007–E8016. PMID 30072435; PMCID PMC6112730; DOI 10.1073/pnas.1805437115. (Europe PMC core record.)
3. Mahlaoui N, et al. **Isolated congenital asplenia: a French nationwide retrospective survey of 20 cases.** *J Pediatr* 2011;158(1):142–148.e1. PMID 20846672.
4. Iijima S. (2017) Sporadic isolated congenital asplenia with fulminant pneumococcal meningitis: case report and updated literature review. *BMC Infect Dis* 2017;17:777. PMCID PMC5735542; DOI 10.1186/s12879-017-2896-5.
5. Oszer A, Bąbol-Pokora K, Kołtan S, Pastorczak A, Młynarski W. **Germline 3p22.1 microdeletion encompassing RPSA gene is an ultra-rare cause of isolated asplenia.** *Mol Cytogenet* 2021;14:51. PMID 34781974; PMCID PMC8591925; DOI 10.1186/s13039-021-00571-0.
6. MedlinePlus Genetics — Isolated congenital asplenia; RPSA gene (https://medlineplus.gov/genetics/condition/isolated-congenital-asplenia; https://medlineplus.gov/genetics/gene/rpsa).
7. KEGG DISEASE H01435 (Congenital asplenia) (https://www.kegg.jp/entry/H01435).
8. NCBI Gene 3921 / HGNC:6502 / Ensembl ENSG00000168028 / UniProt P08865 (RPSA identifiers and 18S-rRNA/laminin-receptor function).
9. Koss M, et al. **A Pbx/Nkx2-5/p15 module controls spleen development** (2012); and Brendolan/Kanzler spleen-ontogeny studies (Tlx1, Bapx1, Pbx1) — mouse developmental models.

**Ontology terms used (all looked up this session):** MONDO:0010066; HGNC:6502; HP:0001746 (Asplenia), HP:0010451 (Aplasia/Hypoplasia of the spleen), HP:0001743 (Abnormality of the spleen), HP:0032550 (Howell-Jolly bodies), HP:0100806 (Sepsis), HP:0002719 (Recurrent infections); UBERON:0002106 (spleen), UBERON:0006293 (spleen primordium); GO:0030490 (maturation of SSU-rRNA), GO:0048536 (spleen development), GO:0048534 (hematopoietic or lymphoid organ development); NCBITaxon:9606 (*Homo sapiens*), NCBITaxon:1313 (*Streptococcus pneumoniae*).

**Gaps flagged:** complete per-variant cDNA/protein nomenclature from OMIM 271400 and the two primary-paper full texts could not be retrieved (bot-verification/500 errors); CL cell-type IDs, CHEBI drug IDs, and NCIT intervention IDs were not independently verified and are given as labels only; no ICA-specific omics, QoL-instrument, or animal natural-disease (OMIA) data were found.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 12 |
| Resolved | 12 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 6 |
| Quoted claims found in source | 3 |
| Quoted claims **not** found in source | 3 |
| References weighed for topical relevance | 12 |
| On topic | 11 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

2 of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `DOI:10.1126/science.1234864` *(abstract only)*: "cause autosomal dominant ICA by haploinsufficiency"
  - closest text in source: "976 , published online 11 April) found that ICA patients carry mutations in the gene encoding ribosomal protein SA and as a result express about half the normal amount of this protein"
- `PMC:PMC6112730` *(abstract only)*: "to a mutational hotspot rather than a founder effect"
  - closest text in source: "Three mutations were identified in two independent kindreds, due to a hotspot or a founder effect"
- `PMC:PMC5735542`: "most sporadic ICA cases were detected only after the onset of overwhelming infection"
  - closest text in source: "CONCLUSIONS: Majority of sporadic ICA cases were detected only after the onset of overwhelming infection and had a high mortality"

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 18 |
| Resolved | 14 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 3 |
| Terms whose name was checked | 14 |
| Terms named correctly | 13 |
| Terms named as a **different** term | 0 |
| Terms whose name is worth a second look | 1 |

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `HP:0032550` (4 mentions) - the report calls it "Howell-Jolly bodies", "Peripheral blood smear for Howell-Jolly bodies"; HP calls it **Howell-Jolly bodies**

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `HP:0032550` - called "Howell-Jolly bodies", "Peripheral blood smear for Howell-Jolly bodies"

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `OMIM:271400` (2 mentions), reported as "ASPLENIA, ISOLATED CONGENITAL; ICAS"
- `EXT_ID:23579497` (2 mentions)
- `ORPHA:101351` (1 mention), reported as "familial isolated congenital asplenia"

14 of 18 terms resolved to a current term; the rest could not be looked up either way.