---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-16T18:00:51.701656'
end_time: '2026-12-16T18:04:18.623303'
duration_seconds: 206.92
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Immunodeficiency 125
  mondo_id: MONDO:0975749
  category: Mendelian
  causal_genes: FLT3LG
  omim_id: OMIM:620926
  synonyms: IMD125; FLT3L deficiency; FLT3LG deficiency; FMS-related tyrosine kinase
    3 ligand deficiency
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
  web_search_requests: 6
  num_turns: 12
  total_cost_usd: 0.70514369
  session_id: 511a6938-de7e-44f8-b566-0ced33160dfe
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 15
  retrieval_calls: 13
  assistant_text_blocks: 2
citation_count: 12
reference_validation:
  total_references: 3
  verified: 3
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 2
  quotes_valid: 0
  quotes_unsupported: 2
  unsupported_quote_references:
  - PMID:38701783
  - PMC:PMC11149630
  relevance_assessed: 3
  on_topic: 2
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 6
  verified: 3
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 3
  labels_matching: 2
  labels_variant: 1
  not_configured: 2
  not_configured_terms:
  - OMIM:620926
  - DOID:0061091
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Immunodeficiency 125
- **MONDO ID:** MONDO:0975749 (if available)
- **Causal gene(s):** FLT3LG
- **OMIM:** OMIM:620926
- **Synonyms:** IMD125; FLT3L deficiency; FLT3LG deficiency; FMS-related tyrosine kinase 3 ligand deficiency
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Immunodeficiency 125** covering all of the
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

Retrieving the PubMed abstract and checking for later FLT3LG-deficiency case reports.

# Immunodeficiency 125 (IMD125; FLT3LG deficiency): Research Report

**Scope.** This report covers the disease identified by OMIM:620926 and the user-supplied MONDO:0975749. It is caused by biallelic loss-of-function variants in **FLT3LG**, the gene for FMS-related tyrosine kinase 3 ligand (HGNC:3766, NCBI Gene 2323, UniProt P49771, chromosome 19q13.33) ([NCBI Gene](https://www.ncbi.nlm.nih.gov/gene/2323); [GeneCards](https://www.genecards.org/card/FLT3LG); [Atlas Genet Oncol](https://atlasgeneticsoncology.org/gene/40611/)). No other gene is associated with this OMIM entry.

**How much evidence there is.**
- The disease is known from **one published family: three siblings in a single kindred**. The source is Momenilandi et al., *Cell* 2024;187(11):2817–2837.e31, DOI 10.1016/j.cell.2024.04.009, **PMID 38701783**, PMC11149630 ([PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC11149630/); [Institut Pasteur record listing PMID](https://research.pasteur.fr/fr/b/12qt)).
- Searches for later case reports (2024–2026) found none.
- I could not open PubMed directly because a browser check blocked it, and the full-text Results section was only partly readable. Where a statement is marked "per full-text summary", it came from a tool-generated summary of the PMC article and should be checked against the original.
- Phrases inside quotation marks are abstract sentences reproduced by several indexing sites.

---

## 1. Disease Information

**Overview.** IMD125 is an autosomal recessive inborn error of immunity with bone marrow failure features. Its main findings are:
- deficiency of B cells, monocytes and dendritic cells (DCs);
- hypoplastic bone marrow;
- recurrent bacterial, viral and fungal infections, notably severe HPV-driven cutaneous warts.

The abstract sentences:
- "We describe three humans homozygous for a loss-of-function FLT3LG variant with a history of various recurrent infections, including severe cutaneous warts."
- "The patients' bone marrow was hypoplastic, with low levels of hematopoietic progenitors, particularly myeloid and B cell precursors."
- (PMID 38701783; [PMC11149630](https://pmc.ncbi.nlm.nih.gov/articles/PMC11149630/))

The Disease Ontology definition describes a B cell deficiency that starts in infancy with recurrent diarrhea and failure to thrive, followed by recurrent bacterial, viral and fungal infections, with a basis in homozygous FLT3LG mutation at 19q13 ([DOID:0061091](https://disease-ontology.org/term/DOID:0061091/owl); [MGI](https://www.informatics.jax.org/disease/OMIM:620926)).

**Identifiers**

| Resource | ID | Notes |
|---|---|---|
| OMIM | 620926 | Phenotype entry; symbol IMD125 ([CISMeF](https://www.cismef.org/page/detail/en/MIM_PH_620926)). One source suggests OMIM brackets it as "?" (provisional); this was not verified directly. |
| MONDO | MONDO:0975749 (immunodeficiency 125) | Supplied by the user. No retrieved page confirmed it. |
| Disease Ontology | DOID:0061091 | A child of primary immunodeficiency disease ([MGI](https://www.informatics.jax.org/disease/OMIM:620926)). |
| Orphanet / ICD-10 / ICD-11 / MeSH | None specific found | Broader classes would apply, such as ICD-10 D80–D84 for immunodeficiency. No disease-specific code was retrieved. |

**Synonyms:** IMD125; FLT3L deficiency; FLT3LG deficiency; FMS-related tyrosine kinase 3 ligand deficiency.

**Data source type:** All knowledge comes from individual-patient data (one case series of three patients, PMID 38701783) plus mouse knockout data. No registry or aggregate data exist.

---

## 2. Etiology

**Cause.** The disease is monogenic. It results from homozygous loss-of-function of FLT3LG, which leaves no detectable FLT3L protein in circulation (PMID 38701783).

**Genetic risk factors**
- The only known variant is **c.343delC (p.Ser118Alafs\*23)**, a homozygous frameshift ([PMC11149630](https://pmc.ncbi.nlm.nih.gov/articles/PMC11149630/)).
- Parental consanguinity is the main risk factor. The family is described as first-degree consanguineous and Iranian (per full-text summary).

**Environmental risk factors.** None cause the disease. Infection exposures, such as HPV, herpesviruses, microsporidia and parechovirus, determine which manifestations appear (see §5).

**Protective and modifier factors.** None are known. The siblings shared the same genotype but varied in their clinical findings, which suggests unidentified modifiers or differences in exposure (inferred).

**Gene–environment interaction.** Susceptibility to HPV is thought to arise because dermal DCs are missing and so cannot handle cutaneous papillomavirus. This is the authors' interpretation, supported by the patients lacking dermal DCs while keeping Langerhans cells (PMID 38701783). No CTD or GWAS data exist.

---

## 3. Phenotypes

The cohort has n=3. Frequencies are given as x/3. Where the source is the full-text summary, that is noted.

| Phenotype | Type | Onset | Frequency | Source / suggested HPO |
|---|---|---|---|---|
| Recurrent diarrhea | Symptom | Early infancy | 3/3 ("All patients had recurrent diarrhea from early infancy"; for P1 the Methods give chronic diarrhea from age 5) | PMID 38701783, summary |
| Failure to thrive | Sign | Infancy | 3/3 | OMIM/DOID definition |
| Severe or disseminated cutaneous warts (HPV2 common warts; HPV5 epidermodysplasia verruciformis; HPV7 genital warts) | Sign | From about age 4 | 3/3 | Abstract. Suggested term: HP:0032215 (Disseminated cutaneous warts), whose ID was confirmed via MedGen search. |
| Recurrent otitis media or chronic otorrhea, with hearing impairment | Sign | Childhood | At least 2/3 (P1, P3); P2 had otosclerosis | Summary |
| Recurrent lower respiratory infections, pneumonia, small airway disease | Sign | Childhood | At least 2/3 | Summary |
| Recurrent oral HSV and herpes zoster | Sign | Childhood/adult | 2/3 | Summary |
| Microsporidiosis (*Enterocytozoon bieneusi*) and chronic cholangitis | Sign / lab | Adult | 2/3 (P2, P3) | Summary |
| Seronegative polyarthritis | Sign | From about age 10 in P1 | 2/3 | Summary |
| Raynaud phenomenon | Sign | — | 1/3 | Summary |
| Cachexia and digital clubbing | Sign | Adult | 1/3 | Summary |
| *S. aureus* cellulitis | Sign | — | 1/3 | Summary |
| B lymphocytopenia (about 90% reduction) | Lab | — | 3/3 | Abstract and summary |
| Monocytopenia ("profound", all subsets) | Lab | — | 3/3 | Abstract. Suggested term: HP:0012312 (Monocytopenia), whose ID was confirmed via search. |
| Absent or near-absent cDC1, cDC2 and pDC | Lab | — | 3/3 | Abstract |
| Leukopenia and mild normocytic anemia | Lab | Age 7 in P1 | Variable | Summary |
| Hypocellular bone marrow with few CD34+ progenitors | Lab / pathology | — | Tested in P2 | Abstract |
| High IgA, with normal IgG and IgG subclasses | Lab | — | Reported | Summary |

**Severity and course.** Severity is moderate to severe. The condition is chronic and progressive: infections accumulate, and platelets fell in P2 and P3 at last follow-up (summary).

**Quality of life.** No formal measures, such as EQ-5D or SF-36, have been published. Hearing loss, disfiguring warts, cachexia and arthritis plausibly affect daily function significantly (inferred).

I did not verify any HPO IDs other than the two given above.

---

## 4. Genetic and Molecular Information

**Causal gene.** FLT3LG (HGNC:3766). It encodes a 235-amino-acid type I transmembrane protein that also exists in soluble forms ([GeneCards](https://www.genecards.org/card/FLT3LG)).

**Variant**

| Feature | Detail |
|---|---|
| Nomenclature | NM_ (transcript not retrieved) c.343delC, p.Ser118Alafs\*23 |
| Class | Frameshift leading to a premature termination codon; null in vitro |
| Zygosity | Homozygous in 3/3 patients. Heterozygous relatives were healthy, with plasma FLT3L similar to controls (summary). |
| Population frequency | gnomAD v3.1.2 allele frequency about 1.99×10⁻⁵, heterozygotes only; about 1.5×10⁻⁴ in an in-house Iranian cohort of more than 6,000 (summary) |
| In silico | CADD 34 (summary) |
| Origin | Germline |
| ClinVar / ACMG | No ClinVar classification was retrieved. The variant would plausibly meet PVS1 plus functional evidence, but it has not been formally classified here. |

According to the authors, this was the only predicted loss-of-function FLT3LG variant ever seen in the homozygous state in public databases ([PMC11149630](https://pmc.ncbi.nlm.nih.gov/articles/PMC11149630/)).

**Functional evidence** (per summary):
- When expressed in HEK293T cells, the variant produced no detectable membrane-bound or secreted protein.
- FLT3L was undetectable in patients' plasma by ELISA.
- Wild-type FLT3LG restored expression in patients' T-cell blasts.

**Other genetic features**
- A second homozygous missense variant, p.Ser22Pro, was found but is functionally neutral.
- No modifier genes or epigenetic findings have been reported.
- There are no chromosomal abnormalities. No DECIPHER data were found.

---

## 5. Environmental Information

**Pathogens observed in patients** (summary):
- human papillomavirus types HPV2, HPV5 and HPV7;
- herpes simplex virus and varicella-zoster virus;
- parechovirus A (HPeV-1) with high replication;
- *Enterocytozoon bieneusi* (microsporidia);
- *Staphylococcus aureus*;
- bacterial otitis media and pneumonia.

**Vaccines.** BCG, oral polio and MMR were tolerated without adverse events. SARS-CoV-2 vaccination (Sinopharm) produced no detectable antibodies, but COVID-19 was mild (summary).

**Lifestyle and toxins.** Not applicable. A gluten-free diet was tried for the diarrhea without benefit (summary).

---

## 6. Mechanism and Pathophysiology

**Causal chain**
1. Homozygous FLT3LG c.343delC **leads to** a frameshift and premature stop. This **results in** no membrane-bound or soluble FLT3L protein (demonstrated in vitro and by undetectable plasma FLT3L; PMID 38701783).
2. Loss of FLT3L **leads to** failure to activate the FLT3 receptor tyrosine kinase on early hematopoietic progenitors. FLT3L normally "binds FLT3 to form signal-transducing homodimers inducing the proliferation of early hematopoietic precursors" (summary). The membrane and secreted isoforms induced FLT3 phosphorylation in a K562 reporter assay.
3. Absent FLT3 signaling **results in** hypoplastic bone marrow with about 9-fold fewer CD34+ hematopoietic stem and progenitor cells (HSPCs). Granulocyte-macrophage progenitors (GMPs) are low, and dendritic cell progenitors (DCPs) and B/NK progenitors are absent. The remaining HSPCs are skewed toward megakaryocyte-erythroid output (demonstrated; abstract and summary).
4. The pathway then branches:
   - **4a. B-cell branch:** Loss of B-cell precursors **leads to** B lymphocytopenia of about 90%, with few transitional B cells and expansion of age-associated B cells. Serum IgG is preserved and IgA is raised (demonstrated).
   - **4b. Monocyte branch:** Loss of myeloid progenitors **leads to** profound monocytopenia. This is specific to humans; Flt3lg⁻/⁻ mice keep their monocytes (demonstrated). The abstract states "unlike its murine counterpart, human FLT3L is required for the development of monocytes but not NK cells."
   - **4c. DC branch:** Absent DCPs **lead to** near-absence of cDC1, cDC2 and pDC in blood, and loss of dermal DCs. Langerhans cells and dermal macrophages are preserved because they do not depend on FLT3L (demonstrated).
   - **4d. NK cells** are mostly spared (abstract).
5. Loss of dermal DCs and monocytes **leads to** impaired skin immunity to papillomaviruses. This **results in** persistent, disseminated warts and epidermodysplasia verruciformis. This step is inferred, partly supported by Flt3lg⁻/⁻ mice developing transient MmuPV1 lesions that wild-type mice did not.
6. Combined B-cell, monocyte and DC deficiency, together with weak T-cell responses to PHA and OKT3, **leads to** broad susceptibility to infection: respiratory, otitis, herpesviruses, microsporidia and enteric infection with diarrhea and failure to thrive (inferred link).
7. Progressive marrow hypoplasia **results in** leukopenia, anemia and later thrombocytopenia (demonstrated in follow-up).
8. The polyarthritis mechanism is unknown. The authors speculate that disturbed osteoclast homeostasis, since osteoclasts derive from monocytes, could contribute; this is speculative.

**Mechanism checklist**
- **Pathway:** FLT3 receptor tyrosine kinase signaling. Downstream PI3K/AKT, RAS/MAPK and STAT5 signaling is canonical for FLT3, but these steps were not specifically retrieved for this disease.
- **Protein dysfunction:** Complete loss of function of the ligand. The receptor (FLT3 mRNA) is normal in hematopoietic stem cells.
- **Omics:** scRNA-seq of patient bone marrow and blood confirmed rare residual pDC and cDC2 cells and megakaryocyte-erythroid skewing (summary). I did not identify GEO accessions.
- **Suggested GO and CL concepts:** dendritic cell differentiation; B cell differentiation; monocyte differentiation; hematopoietic progenitor cell proliferation; and the cell types conventional dendritic cell, plasmacytoid dendritic cell, B cell, monocyte and hematopoietic stem cell. I did not look up their CURIEs, so none are given.

---

## 7. Anatomical Structures Affected

- **Primary:** Bone marrow (hematopoietic tissue) and peripheral blood leukocytes.
- **Skin:** The dermis is selectively depleted of DCs, while the epidermis keeps its Langerhans cells. Warts were widespread on the skin and genital area.
- **Secondary:**
  - middle ear (otitis, hearing loss, otosclerosis);
  - lungs (small airway disease, pneumonia);
  - gastrointestinal tract (diarrhea, microsporidiosis);
  - biliary tree (cholangitis with dilated ducts);
  - joints (polyarthritis);
  - peripheral vasculature (Raynaud phenomenon).
- **Subcellular:** FLT3L is located at the plasma membrane (transmembrane isoform) and in the extracellular space (secreted isoform).
- **Lateralization:** Systemic and bilateral (for example, bilateral otosclerosis in P2).

I did not look up UBERON, CL or GO CURIEs, so none are given.

---

## 8. Temporal Development

- **Onset:** Infancy, with diarrhea and failure to thrive. Warts and recurrent infections followed from about age 4. Cytopenias appeared from about age 7 in P1.
- **Course:** Chronic and lifelong, with progressive infections and cytopenias. No staging system exists.
- **Remission:** None reported.
- **Critical period:** Early diagnosis could allow infection prophylaxis or a definitive therapy (inferred).

---

## 9. Inheritance and Population

- **Inheritance:** Autosomal recessive (DOID; [PanelApp Australia](https://panelapp-aus.org/panels/137/gene/FLT3LG/) "BIALLELIC, autosomal or pseudoautosomal", amber, moderate evidence).
- **Penetrance:** Complete in the 3/3 homozygotes. Heterozygotes are unaffected.
- **Expressivity:** Variable between siblings.
- **Consanguinity:** Present in the only family.
- **Founder effect:** The allele is somewhat enriched in an Iranian cohort (about 1.5×10⁻⁴). This is not established as a founder effect.
- **Prevalence:** Fewer than 1 in 1,000,000; 3 patients reported worldwide.
- **Sex:** 2 female, 1 male.
- **Ages:** Patients were born in 1989, 1991 and 1995. P1 died at 29; P2 and P3 were alive in their late 20s to early 30s at publication (summary).
- **Other:** No anticipation and no known mosaicism.

---

## 10. Diagnostics

- **Laboratory tests:**
  - complete blood count with differential, looking for monocytopenia and leukopenia;
  - lymphocyte immunophenotyping by flow cytometry, showing low CD19+ B cells, near-absent cDC1, cDC2 and pDC, and NK cells largely normal;
  - immunoglobulins;
  - vaccine antibody responses;
  - lymphocyte proliferation to PHA and anti-CD3.
- **Key biomarker:** Undetectable plasma FLT3L by ELISA. The authors used the R&D DuoSet DY308 kit.
- **Bone marrow biopsy:** Hypocellular marrow with hypoplastic granulocytic lineage and low CD34+ cells; colony-forming assays (CFU-GM and BFU-E) are reduced.
- **Skin biopsy:** Dermal DCs are absent while Langerhans cells are preserved. HPV typing of lesions is also useful.
- **Genetic testing:** Exome or genome sequencing, or inborn error of immunity and bone marrow failure panels. FLT3LG is on PanelApp Australia's Bone Marrow Failure panel ([PanelApp](https://panelapp-aus.org/panels/56/gene/FLT3LG/)) and on its primary immunodeficiency panel. Single-gene testing suits family members. CMA, karyotype, FISH, mtDNA and repeat-expansion testing are not relevant.
- **Differential diagnosis:**
  - **GATA2 deficiency (MonoMAC):** monocytopenia, B/NK/DC deficiency, HPV and mycobacteria. NK cells are low in GATA2 deficiency but largely preserved in FLT3L deficiency, and GATA2 deficiency has autosomal dominant inheritance.
  - **IRF8 deficiency.**
  - **WHIM syndrome.**
  - **Epidermodysplasia verruciformis due to TMC6/TMC8/CIB1 deficiency**, which lacks the cytopenias.
  - **DOCK8 deficiency.**
  - **Agammaglobulinemias.** IgG is preserved in IMD125.
  - **Aplastic anemia.**

  These are standard differentials that I did not retrieve sources for in this session.
- **Screening:** No newborn screening exists. Cascade carrier testing in the family is feasible.

---

## 11. Outcome and Prognosis

- **Mortality:** 1 of 3 patients died at 29. The paper gives conflicting causes: a car accident in the text and an undocumented invasive infection in the Methods (summary).
- **Morbidity:** hearing loss, chronic cholangitis, cachexia, polyarthritis, disfiguring warts and progressive cytopenias.
- **Further outcome data:** No survival statistics, QoL data or prognostic biomarkers exist. HPV-associated cancer risk is plausible, given the epidermodysplasia verruciformis, but no cancers were reported.

---

## 12. Treatment

- **Reported treatments:** No disease-specific therapy has been reported. Infections were managed supportively. The gluten-free diet was ineffective. IVIG appears in the paper only as an assay control, and HSCT is not reported (summary).
- **Rational options (inferred, not evidence-based for IMD125):**
  - **Recombinant FLT3L replacement.** Recombinant FLT3L (CDX-301) exists as an investigational agent; I did not retrieve trials for this disease.
  - **Allogeneic hematopoietic stem cell transplantation.**
  - **Prophylactic antimicrobials and immunoglobulin replacement** if antibody function is shown to be deficient.
  - **HPV-directed lesion therapy.**
- **Not available:** No NCT trials, pharmacogenomic data or gene therapy were found. NCIT terms were not looked up.

---

## 13. Prevention

- **Genetic counseling:** 25% recurrence risk for carrier couples. Carrier testing, prenatal diagnosis or preimplantation genetic testing are possible once the familial variant is known.
- **Tertiary prevention (inferred):**
  - HPV vaccination;
  - surveillance of lesions for malignancy;
  - antimicrobial prophylaxis;
  - hearing monitoring.
- **Live vaccines:** BCG, OPV and MMR were tolerated in these patients.
- **Public health:** No public-health measures apply.

---

## 14. Other Species

- **Naturally occurring disease:** None found in OMIA searches.
- **Orthologs:** Mouse *Flt3lg* is the model ortholog. Its NCBI Gene ID was not retrieved.
- **Conservation:** FLT3L's role in dendritic cell and B-cell development is shared between humans and mice. Its roles in monocyte and NK development differ between the species (abstract).
- **Zoonotic relevance:** None.

---

## 15. Model Organisms

**Flt3lg⁻/⁻ knockout mouse** (used in PMID 38701783; summary):

| Feature | Mouse knockout | Human IMD125 |
|---|---|---|
| Leukocytes | About 40% fewer | Reduced |
| Splenic B cells | About 70% fewer | B cells about 90% reduced |
| cDCs and pDCs | Nearly absent | Nearly absent |
| NK cells | About 80% fewer | Largely spared |
| Monocytes | Preserved | Severely reduced |
| Papillomavirus | MmuPV1 skin lesions appeared about 3 weeks after infection and regressed by weeks 5–6; wild-type mice had none | Severe, persistent warts |
| Other infections | Susceptible to *Toxoplasma* and HSV-1 | Not seen as a feature |

- **Limitations:** The mouse does not reproduce the human monocytopenia or the NK sparing.
- **Other models:** MGI lists 0 models curated to OMIM:620926 ([MGI](https://www.informatics.jax.org/disease/OMIM:620926)). No zebrafish, iPSC or organoid models were found.

---

## Key Evidence Items

| PMID | Evidence type | Quote |
|---|---|---|
| 38701783 | Human clinical | "We describe three humans homozygous for a loss-of-function FLT3LG variant with a history of various recurrent infections, including severe cutaneous warts." |
| 38701783 | Human | "The patients' bone marrow was hypoplastic, with low levels of hematopoietic progenitors, particularly myeloid and B cell precursors." |
| 38701783 | Human | "Counts of B cells, monocytes, and DCs were low in the patients' blood, whereas the other blood subsets, including NK cells, were affected only moderately, if at all." |
| 38701783 | Human tissue | "The patients had normal counts of Langerhans cells (LCs) and dermal macrophages in the skin but lacked dermal DCs." |
| 38701783 | Human and mouse | "unlike its murine counterpart, human FLT3L is required for the development of monocytes but not NK cells." |

**Gaps:**
- The patient-level numbers marked "per summary" should be checked against the full text.
- MONDO:0975749 and most HPO, GO, CL, UBERON and NCIT CURIEs were not verified, so they are omitted.
- No ClinVar entry, Orphanet code or clinical trial was found.

## Sources
- [Momenilandi et al., Cell 2024 (PMC11149630)](https://pmc.ncbi.nlm.nih.gov/articles/PMC11149630/)
- [Institut Pasteur record (PMID 38701783)](https://research.pasteur.fr/fr/b/12qt)
- [Penn State Pure record](https://pure.psu.edu/en/publications/flt3l-governs-the-development-of-partially-overlapping-hematopoie/)
- [MGI disease page, OMIM:620926 / DOID:0061091](https://www.informatics.jax.org/disease/OMIM:620926)
- [Disease Ontology DOID:0061091](https://disease-ontology.org/term/DOID:0061091/owl)
- [CISMeF OMIM 620926](https://www.cismef.org/page/detail/en/MIM_PH_620926)
- [NCBI Gene 2323](https://www.ncbi.nlm.nih.gov/gene/2323)
- [GeneCards FLT3LG](https://www.genecards.org/card/FLT3LG)
- [Atlas Genet Oncol FLT3LG](https://atlasgeneticsoncology.org/gene/40611/)
- [PanelApp Australia (primary immunodeficiency panel)](https://panelapp-aus.org/panels/137/gene/FLT3LG/)
- [PanelApp Australia (Bone Marrow Failure panel)](https://panelapp-aus.org/panels/56/gene/FLT3LG/)
- [MedGen HPO pages (monocytopenia and wart terms)](https://https.ncbi.nlm.nih.gov/medgen/39091)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 3 |
| Resolved | 3 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 2 |
| Quoted claims found in source | 0 |
| Quoted claims **not** found in source | 2 |
| References weighed for topical relevance | 3 |
| On topic | 2 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

- `PMID:38701783`: "The patients' bone marrow was hypoplastic, with low levels of hematopoietic progenitors, particularly myeloid and B cell precursors."
  - closest text in source: "The patients' bone marrow (BM) was hypoplastic, with low levels of hematopoietic progenitors, particularly myeloid and B cell precursors"
- `PMC:PMC11149630`: "The patients' bone marrow was hypoplastic, with low levels of hematopoietic progenitors, particularly myeloid and B cell precursors."
  - closest text in source: "The patients' bone marrow (BM) was hypoplastic, with low levels of hematopoietic progenitors, particularly myeloid and B cell precursors"

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 6 |
| Resolved | 3 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 2 |
| Terms whose name was checked | 3 |
| Terms named correctly | 2 |
| Terms named as a **different** term | 0 |
| Terms whose name is worth a second look | 1 |

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `HP:0012312` (1 mention) - the report calls it "Monocytopenia"; HP calls it **Decreased total monocyte count**, and lists "Monocytopenia" among its other names

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `OMIM:620926` (8 mentions)
- `DOID:0061091` (7 mentions), reported as "Disease Ontology"

3 of 6 terms resolved to a current term; the rest could not be looked up either way.