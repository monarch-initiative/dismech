---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-15T17:59:42.944148'
end_time: '2026-12-15T18:04:40.510037'
duration_seconds: 297.57
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Opisthorchiasis
  mondo_id: MONDO:0005884
  category: Infectious Disease
  causal_genes: not recorded
  omim_id: not recorded
  synonyms: infection by Opisthorchis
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
  web_search_requests: 4
  num_turns: 13
  total_cost_usd: 0.9421139500000002
  session_id: e26ab5bb-e4bc-42cc-939d-044a7b529a3a
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 141
  retrieval_calls: 139
  assistant_text_blocks: 2
citation_count: 4
reference_validation:
  total_references: 60
  verified: 60
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 32
  quotes_valid: 28
  quotes_unsupported: 4
  unsupported_quote_references:
  - PMID:25275346
  - PMID:25693006
  - PMID:28050219
  - PMID:33432926
  relevance_assessed: 60
  on_topic: 42
  off_topic: 1
  off_topic_references:
  - PMID:36572008
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 68
  verified: 64
  not_found: 0
  obsolete: 0
  unverifiable: 4
  confabulation_rate: 0.0
  labels_checked: 55
  labels_matching: 52
  labels_variant: 3
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Opisthorchiasis
- **MONDO ID:** MONDO:0005884 (if available)
- **Causal gene(s):** not recorded
- **OMIM:** not recorded
- **Synonyms:** infection by Opisthorchis
- **Category:** Infectious Disease

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Opisthorchiasis** covering all of the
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

Several PMIDs I had in mind turned out to belong to unrelated papers, so I'm verifying every PMID against PubMed before citing it. One more batch of lookups is next.

I could not find a PubMed record for the IARC Group 1 evaluation, and I could not fetch Orphanet, ICD or MeSH, so this report is incomplete in places. Every PMID below was checked against its PubMed abstract during this session. Several PMIDs I first had in mind turned out to belong to unrelated papers and were dropped. Ontology IDs come from EBI OLS4 searches.

# Opisthorchiasis (MONDO:0005884): Disease Characteristics Report

**How I read the request:** MONDO:0005884 (opisthorchiasis) is an infection by trematode liver flukes of the genus *Opisthorchis*. It is mainly caused by *Opisthorchis viverrini* (NCBITaxon:6198) in Southeast Asia and *Opisthorchis felineus* (NCBITaxon:147828) in Eurasia. **It has no causal human gene.** The cause is infectious, so the gene, variant, inheritance and genetic-testing sections are marked "not applicable", except for a few host-susceptibility polymorphism studies. Wherever the evidence is limited I say so in that section.

---

## 1. Disease Information

**Overview.** Opisthorchiasis is a food-borne trematode infection. People catch it by eating raw or undercooked freshwater cyprinid fish that carry infective metacercariae. The adult flukes live in the bile ducts. Chronic infection causes inflammation of the bile ducts, periductal fibrosis, and cholangiocarcinoma (CCA).
- *O. viverrini* "is regarded as a group 1 carcinogen leading to cholangiocarcinoma (CCA)" (Tan 2023, PMID 38222491).
- "…with over 10 million infected through consumption of fish containing infective metacercariae" (Sripa 2018, PMID 30442311).

**Identifiers**
| Resource | ID | Status |
|---|---|---|
| MONDO | MONDO:0005884 (opisthorchiasis) | Verified in OLS |
| NCIT | NCIT:C220065 (Opisthorchiasis) | Verified in OLS |
| Related MONDO | MONDO:0005705 (clonorchiasis), MONDO:0019087 (cholangiocarcinoma), MONDO:0003210 (intrahepatic cholangiocarcinoma) | Verified |
| OMIM | None (not a Mendelian disease) | Not applicable |
| ICD-10, ICD-11, MeSH, Orphanet | Not retrieved in this session | Check in the source databases |

**Synonyms:** infection by *Opisthorchis*; *O. viverrini* infection; *O. felineus* infection; "liver fluke infection"; Southeast Asian liver fluke disease.

**Source of the information:** Aggregated, disease-level evidence: field epidemiology cohorts, randomized controlled trials (RCTs), hamster models and reviews. It does not come from individual patient records.

## 2. Etiology

**Causal factors (infectious):**
- *O. viverrini* (NCBITaxon:6198) is the main cause in Thailand, Laos, Cambodia and Vietnam.
- *O. felineus* (NCBITaxon:147828) is the cause in Russia, Kazakhstan and Europe.
- The related liver fluke *Clonorchis sinensis* (NCBITaxon:79923) causes clonorchiasis.
- The first intermediate hosts are *Bithynia* snails, NCBITaxon:6477 (Bithynia), including NCBITaxon:3245987 (Bithynia goniomphalos). The second intermediate hosts are cyprinid fish, NCBITaxon:7953 (Cyprinidae).

**Environmental and behavioural risk factors:**
- **Raw or undercooked fish.** A systematic review of risk factors included 24 articles (Pengput 2020, PMID 32564936). Fish carry the parasite at a high rate: "Overall prevalence of O. viverrini infection in fresh water fish was 26.9%" (Vonghachack 2017, PMID 28866984).
- **Repeated reinfection after treatment.** People treated with praziquantel more than three times had an odds ratio of 1.86 (95% CI 1.18–2.93) for current infection (Thinkhamrop 2019, PMID 30890188).
- **Climate.** "…with a 1 °C increase raising infection odds by 5.4 %" (Sripa 2025 review, PMID 40037476).
- **Animal reservoirs.** "Cats are the most important reservoir with higher prevalence rates" than dogs (Tangkawattana 2018, PMID 29907256).

**Genetic risk and susceptibility factors (host).** The evidence is limited and comes from candidate-gene studies only:
- **Cytokine genes** (510 Thai cases): "IL-6 -174G/C polymorphisms were associated with CCA" and "IFN-γ +874T/A polymorphisms were associated with advanced periductal fibrosis" (Surapaitoon 2017, PMID 28719954). The gene is HGNC:6018 (IL6).
- **MICA alleles:** "the MICA*019 allele was suggested to be a risk allele for fibrosis (OR=1.95…)" (Myo Oo 2023, PMID 37774074).
- I found no GWAS-level loci.

**Protective factors:**
- **Genetic:** "The MICA*00201-02 allele was a protective factor for fibrosis (OR= 0.508…)" (PMID 37774074).
- **Environmental:** cooking fish thoroughly, and community-based health education (see Section 13).

**Gene–environment interaction.** Different cytokine and MICA genotypes appear to change how far fibrosis and CCA progress after the same exposure to the fluke (PMIDs 28719954, 37774074). Co-exposure to nitrosamines also increases cancer risk in animals (Section 15). Co-infection with *Helicobacter* has been proposed as a cofactor, but this is a hypothesis (Sripa, Deenonpoe & Brindley review, [PMC5457716](https://pmc.ncbi.nlm.nih.gov/articles/PMC5457716)).

## 3. Phenotypes

I did not retrieve per-symptom frequencies for uncomplicated opisthorchiasis in this session. The frequencies below come from imaging studies.

| Phenotype | HPO | Type | Onset / course | Frequency and evidence |
|---|---|---|---|---|
| Hepatic or periductal fibrosis | HP:0001395 (Hepatic fibrosis) | Imaging sign | Chronic, progressive | Southern Laos: mild 7.0%, moderate 66.5%, "markedly advanced periductal fibrosis … 17.0%" (PMID 25275346). Siberia (*O. felineus*): mOR 1.9 for periductal fibrosis of intrahepatic ducts (PMID 32598389) |
| Cholangiocarcinoma | HP:0030153 (Cholangiocarcinoma) | Neoplasm | Late, decades after infection | *O. felineus*: OR 3.9 (95% CI 1.4–10.8) (PMID 35723279). Periductal fibrosis to CCA: pooled OR 2.77 (PMID 42506349) |
| Abnormality of the gallbladder | HP:0005264 (Abnormality of the gallbladder) | Imaging sign | Chronic | Hepatobiliary morbidity reported (PMID 25275346); per-phenotype numbers not retrieved |
| Cholangitis | HP:0030151 (Cholangitis) | Sign | Recurrent | Frequency not retrieved |
| Cholelithiasis | HP:0001081 (Cholelithiasis) | Sign | Chronic | Frequency not retrieved |
| Hepatomegaly | HP:0002240 (Hepatomegaly) | Sign | Chronic or heavy infection | Frequency not retrieved |
| Abdominal pain | HP:0002027 (Abdominal pain) | Symptom | Variable | Frequency not retrieved |
| Dyspepsia | HP:0410281 (Dyspepsia) | Symptom | Variable | Frequency not retrieved |
| Flatulence | HP:0033589 (Flatulence) | Symptom | Variable | Frequency not retrieved |
| Diarrhea | HP:0002014 (Diarrhea) | Symptom | Variable | Frequency not retrieved |
| Fatigue | HP:0012378 (Fatigue) | Symptom | Variable | Frequency not retrieved |
| Jaundice | HP:0000952 (Jaundice) | Sign | Obstruction or CCA | Frequency not retrieved |
| Weight loss | HP:0001824 (Weight loss) | Sign | Usually CCA | Frequency not retrieved |
| Anorexia | HP:0002039 (Anorexia) | Symptom | Variable | Frequency not retrieved |
| Fever | HP:0001945 (Fever) | Symptom | Acute infection (mainly *O. felineus*) | Frequency not retrieved |
| Urticaria | HP:0001025 (Urticaria) | Sign | Acute infection | Frequency not retrieved |
| Increased total eosinophil count | HP:0001880 (Increased total eosinophil count) | Laboratory | Acute or early infection | Frequency not retrieved |
| Elevated circulating alkaline phosphatase concentration | HP:0003155 (Elevated circulating alkaline phosphatase concentration) | Laboratory | Cholestasis | Frequency not retrieved |
| Pancreatitis | HP:0001733 (Pancreatitis) | Sign | Rare complication | Frequency not retrieved |
| Liver abscess | HP:0100523 (Liver abscess) | Sign | Rare complication | Frequency not retrieved |

Even where fibrosis was present, some serum markers stayed normal: "Interleukin-6, plasminogen activator inhibitor and carbohydrate antigen 19-9 were within normal range" (PMID 25275346).

**Quality of life:** I retrieved no EQ-5D or SF-36 data.

## 4. Genetic/Molecular Information

**Causal genes, pathogenic variants (ClinVar or ACMG), inheritance and chromosomal abnormalities:** Not applicable. This is an infectious disease.

**Host modifier or susceptibility genes:** IL6 (HGNC:6018) -174G/C, IFNG +874T/A (PMID 28719954), and MICA alleles (PMID 37774074). These are germline candidate-gene associations and have not been replicated in a GWAS.

**Somatic genetics of fluke-associated CCA:**
- Exome sequencing of 8 *O. viverrini*-related tumours found "TP53 (mutated in 44.4% of cases), KRAS (16.7%) and SMAD4 (16.7%)" (Ong 2012, PMID 22561520; reviewed in Jusakul 2015, PMID 25693006). The genes are HGNC:11998 (TP53) and HGNC:6770 (SMAD4).
- Chromosomal instability was described by low-pass whole-genome sequencing (WGS) of 33 CCA tumours from northeastern Thailand (Deenonpoe 2025, PMID 40952339).

**Epigenetics:**
- Parasite genome: "The genome of O. viverrini has neither CpG nor A methylated" (PMID 14611874).
- I did not retrieve data on host epigenetic changes in this session.

**Parasite genetics:** A draft genome exists (Young 2018 review, PMID 29907252). The first fluke cDNA survey covered "~14% of the entire transcriptome" (Laha 2007, PMID 17587442).

## 5. Environmental Information

- **Infectious agents:** see Section 2.
- **Chemical cofactor:** dietary nitrosamines. CHEBI:35807 (N-nitrosodimethylamine) acts together with the fluke to cause CCA in hamsters (Flavell 1983, PMID 6307539; Section 15).
- **Lifestyle:** eating traditional raw or fermented fish (PMID 32564936).
- **Microbiome:** "fluke infection perturbed the gastrointestinal tract microbiome"; "More than 60 OTUs were detected in the biliary system" (Plieskatt 2013, PMID 23925654).

## 6. Mechanism / Pathophysiology

**Causal chain**
1. A person eats raw fish containing metacercariae. This **leads to** excystation and migration of the flukes into the intrahepatic bile ducts, where they mature (well-established life-cycle biology; summarized in reviews such as PMID 30442311).
2. The flukes cause mechanical injury by feeding and with their suckers, and they secrete excretory–secretory (ES) products. This **results in** chronic injury to the biliary epithelium.
3. The ES products and extracellular vesicles (EVs) are taken up by cholangiocytes. This **leads to** cholangiocyte proliferation and wound-healing signalling.
   - Ov-GRN-1 is "the major growth factor present in O. viverrini ES products" (Smout 2009, PMID 19816559). It speeds wound healing (Smout 2015, PMID 26485648).
   - EV uptake is mediated by tetraspanins, "Ov-TSP-2 and TSP-3" (PMIDs 35223551, 31136572).
   - Small EVs promote proliferation of H69 cells (bioRxiv preprint, PMID 37292777).
   - A fluke EV microRNA (ovi-miR-3479a) is mitogenic (PMID 38719083).
4. **Branch A, chronic inflammation:** The host immune response (PMID 30442311) **leads to** NF-κB-driven iNOS and nitric oxide production, CHEBI:16480 (nitric oxide). This **results in** oxidative and nitrative DNA damage, including 8-oxodG, CHEBI:233807 (8-oxo-7,8-dihydro-2-deoxyguanosine), and 8-nitroguanine.
   - Shown in hamsters (PMIDs 16570287, 19753608).
   - "8-nitroguanine was formed in Oct3/4- and CD133-positive stem cells in OV-associated cholangiocarcinoma tissues" (PMID 28050219).
5. **Branch B, fibrosis:** Repeated injury and repair **leads to** periductal fibrosis. This is seen on ultrasound in people (PMIDs 25275346, 32598389). Hepatic stellate cells are presumed to be the effector cells; that step is inferred and was not shown in the sources retrieved here.
6. Fibrosis and proliferation, together with DNA damage, **lead to** the selection of mutant clones (TP53, KRAS, SMAD4; PMID 22561520). Granulin-driven exosome crosstalk activates MAPK signalling: "Exosome-mediated crosstalk in response to liver fluke granulin promoted a CCA-specific program through MAPK pathway" (PMID 32244128, in vitro).
7. The result is **cholangiocarcinoma.**
   - Knockout of Ov-grn-1 reduced disease: "fewer hamsters developed high-grade CCA compared to controls" (PMID 36137145), and "attenuated biliary hyperplasia and fibrosis" (PMID 30644359). Together these give causal (genetic) evidence that the parasite gene drives step 3 and the steps after it.
   - Cofactors amplify step 6, including nitrosamines (PMID 6307539) and possibly *H. pylori* (PMID 34031944, hamster).

**Ontology terms for the mechanism**
- **GO processes:** GO:0006954 (inflammatory response), GO:0042060 (wound healing), GO:0008283 (cell population proliferation), GO:0001525 (angiogenesis; granulin promotes angiogenesis, [PMC5820972](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC5820972/)), GO:0006979 (response to oxidative stress), GO:0006974 (DNA damage response), GO:0030199 (collagen fibril organization).
- **GO cellular component:** GO:0070062 (extracellular exosome).
- **CL cell types:** CL:1000488 (cholangiocyte), CL:0000632 (hepatic stellate cell), CL:0000235 (macrophage), CL:0000091 (Kupffer cell), CL:0000771 (eosinophil), CL:0000775 (neutrophil), CL:0000097 (mast cell).

**Omics:**
- Parasite proteome review: PMID 30442310.
- Immunomics-based biomarker discovery: PMID 40595543.
- I retrieved no single-cell or spatial transcriptomic studies.

## 7. Anatomical Structures Affected

- **Primary sites:** UBERON:0003704 (intrahepatic bile duct), UBERON:0002394 (bile duct), UBERON:0002294 (biliary system), UBERON:0002107 (liver).
- **Secondary sites:** UBERON:0002110 (gallbladder), UBERON:0001174 (common bile duct), UBERON:0007329 (pancreatic duct).
- **Body system:** digestive and hepatobiliary.
- **Tissue:** biliary epithelium and the connective tissue around the ducts.
- **Subcellular:** parasite EVs (GO:0070062) are taken up by cholangiocytes.
- **Lateralization:** not applicable.

## 8. Temporal Development

- **Onset:** after eating fish; infection is often acquired in childhood in endemic areas. The course is chronic and insidious.
- **Progression:** infection, then hepatobiliary morbidity (periductal fibrosis), then CCA over years to decades. In hamsters given the fluke plus NDMA, "CCAs were first found at 9 weeks post-infection" (PMID 26117689).
- **Remission:** praziquantel clears the infection (Section 12), but reinfection is common. The cumulative reinfection rate was 10.9% at 12 months (PMID 26925692) and 10.8% at 5 years (PMID 39205565).
- **Critical window:** stopping infection before advanced fibrosis develops.

## 9. Inheritance and Population

**Inheritance, penetrance, founder effects and related items:** Not applicable.

**Epidemiology:**
- **Total burden:** "12.39 million (95% BCI: 10.10-15.06) people were estimated to be infected" (2018, four countries; Zhao 2021, PMID 33432926).
- **Pooled prevalence (meta-analysis):** "The GMS prevalence of O. viverrini was 21.11%". By country: Laos about 34%, Thailand about 18%, Cambodia about 10%. "O. viverrini prevalence decreased significantly over time" (Sota 2024, PMID 38720371).
- **Thailand trend by stool testing:** "reduced from over 15% in 1996 to 2.2% in 2019". Cambodia had local prevalence "up to a maximum of 47.5%" (Sripa 2021, PMID 34509453).
- **Thailand by urine antigen (21 provinces):** 50.3%, "a fourfold increase over the 12.2% prevalence detected by FECT". This suggests that stool-based surveys substantially underestimate infection (Kopolrat 2025, PMID 40668872).
- **Screening cohort:** in CASCAP, "42.2% of those who had been tested for liver fluke were found to be infected" (PMID 26054405).
- ***O. felineus*, western Siberia:** prevalence 60.2% (PMID 32598389).

**Sex ratio and age distribution:** not retrieved in this session.

## 10. Diagnostics

**Stool microscopy (FECT or Kato-Katz):** the standard test, but insensitive. Its sensitivity was 21.9% against 91.6% for urine ELISA (PMID 40668872).

**Urine antigen ELISA:**
- First reported with sensitivity/specificity of 81%/70% against FECT (PMID 26485024).
- Day-to-day variation is low (PMID 35853022). Antigen persists over the long term (PMID 36572008).

**Point-of-care serology:** "The P9-IgG4 PoC-ICT is superior amongst the single recombinant antigen tests" (PMID 40595543).

**Ultrasound** (NCIT:C17230, Ultrasound Imaging):
- Detects periductal fibrosis and dilated bile ducts. Dilated bile ducts are associated with CCA (AOR 3.46; PMID 35933509).
- MRI and MR spectroscopy were used in hamsters (PMID 26117689).

**Biomarkers:** CA19-9 and IL-6 are not informative for fibrosis (PMID 25275346).

**Genetic testing:** not applicable for diagnosing the infection. Tumour sequencing is a research tool for CCA.

**Differential diagnosis:** clonorchiasis (MONDO:0005705), fascioliasis, other causes of cholangitis or gallstones, and CCA from other causes. I did not retrieve a source for distinguishing features.

**Clinical criteria:** no formal criteria were found. Diagnosis rests on detecting eggs, antigen or DNA in a person from an endemic area with exposure.

## 11. Outcome/Prognosis

- **Uncomplicated infection:** curable with praziquantel. Mortality comes mainly from CCA.
- **After CCA surgery:** median survival rose from 14 to 40 months alongside a screening programme (single-centre retrospective study; PMID 39478620).
- **Prognostic factors:** periductal fibrosis (pooled OR 2.77 for CCA-related outcomes; the authors caution it is not a proven causal precursor; PMID 42506349); repeated infection (PMID 30890188); host genotype (PMID 28719954).
- **Quality of life (EQ-5D) and GBD disability-adjusted life years:** not retrieved.

## 12. Treatment

**Praziquantel** (CHEBI:45267, praziquantel; NCIT:C47683, Praziquantel). This is the drug of choice: "only one drug (praziquantel) is routinely employed" (PMID 29907252).
- Cure rate 97.3% in a 2018 RCT in Laos (PMID 29153938).
- In a dose trial in schoolchildren, the 40 mg/kg cure rate was 71.4% ([PMC3404075](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC3404075/)).
- Praziquantel reduces iNOS-driven DNA damage in hamsters (PMID 16570287).

**Tribendimidine** (NCIT:C218991, Tribendimidine; no CHEBI term was found):
- Phase 2: "excellent efficacy and tolerability at doses of 100 mg and above" (PMID 27472949).
- Cure rates ranged from 11% to 100% with dose (PMID 27431234). Pharmacokinetics: PMID 27431233.
- Against praziquantel: 93.6% vs 97.3%, and "non-inferiority was not shown" (PMID 29153938).

**Other drugs:** CHEBI:16664 (albendazole) is sometimes used, but I retrieved no efficacy data for opisthorchiasis.

**Surgery:** NCIT:C15249 (Hepatectomy) for resectable CCA (PMID 39478620).

**Chemoprevention (animal studies only):**
- Melatonin "has potent chemopreventive effects" in hamsters (PMID 23772655).
- Curcumin reduces 8-oxodG (PMID 19753608).

**Not applicable:** pharmacogenomics, gene therapy and cell therapy. I retrieved no NCT numbers.

## 13. Prevention

**Primary prevention:**
- Health education (NCIT:C16664, Health Education) and cooking fish thoroughly.
- **Lawa EcoHealth programme** (community education, mass treatment and environmental measures):
  - Prevalence "has declined to less than 10% from an average of 60% at the start" (PMID 27890720).
  - Schools showed "less than 1% prevalence compared to a maximum of 70% at baseline" (PMID 25102053).

**Secondary prevention:**
- Testing and treatment, plus ultrasound screening for CCA in CASCAP: 85,927 people enrolled (PMID 26054405).
- The Thai programme uses a urine assay ([Khuntikeo 2018, Front Med](https://www.frontiersin.org/journals/medicine/articles/10.3389/fmed.2018.00117/full)).

**Vaccines:** none licensed: "No vaccine is available" (PMID 29907252). Candidates:
- Vaccination with EVs and tetraspanins reduced worm burden in hamsters (PMID 31136572).
- Ov-GRN-1 has been proposed as a vaccine antigen (PMID 26485648).

**Reservoir control:** cats and dogs (PMID 29907256).

**Genetic counselling:** not applicable.

## 14. Other Species / Natural Disease

**Definitive hosts:** humans, cats and dogs. Cats are the main reservoir (PMID 29907256). The disease is zoonotic.

**Intermediate hosts:** *Bithynia* snails (NCBITaxon:6477; NCBITaxon:3245987) and cyprinid fish (NCBITaxon:7953).

**Related flukes:** *O. felineus* in Eurasia (PMIDs 26740360, 35723279) and *C. sinensis* in East Asia. All three are liver flukes that cause similar biliary disease.

**OMIA and VBO entries:** not applicable.

**Orthologues:** Ov-GRN-1 is a parasite gene and is not a human Mendelian gene. The human granulin gene is HGNC:4601 (GRN). I did not establish formal orthology.

## 15. Model Organisms

**Syrian hamster,** *Mesocricetus auratus* (NCBITaxon:10036). This is the standard model.
- The fluke plus NDMA promotes bile duct carcinogenesis: "Cholangiocarcinomas were discovered in five animals from Group I and in nine animals from Group II" (Flavell 1983, PMID 6307539).
- MRI-graded fibrosis matched histology (r=0.90). CCA appeared from 9 weeks (PMID 26117689).
- Combined with *H. pylori*: 10% CCA with NDMA alone, versus 20% and 60% in the co-exposed groups (PMID 34031944).
- Uses: chemoprevention (PMIDs 23772655, 19753608), vaccines (PMID 31136572), and studies of parasite gene function (PMID 30644359).

**Parasite genetic models:**
- CRISPR/Cas9 knockout of Ov-grn-1 (PMID 30644359): the first gene editing in a parasitic flatworm.
- Chronic-infection follow-up of the knockout showed less malignant transformation (PMID 36137145).
- Tetraspanins were silenced by RNA interference (PMID 35223551).

**In vitro models:** the human cholangiocyte line H69, used in EV and microRNA proliferation assays (PMIDs 37292777, 38719083, 32244128).

**Limitations of the models:**
- Hamsters need a nitrosamine co-carcinogen to develop CCA in a short time frame.
- Infection is acute and high-dose, unlike lifelong low-intensity reinfection in people.
- Hamster immunogenetics differ from human.
- No mouse knockout (MGI) or organoid models were found in this search.

---

## Key gaps

| Gap | Status |
|---|---|
| ICD, MeSH and Orphanet IDs | Not retrieved |
| Frequencies of individual symptoms | Not retrieved |
| IARC Group 1 classification | Only a secondary statement retrieved (PMID 38222491) |
| Quality-of-life and GBD data | Not retrieved |
| Clinical trial (NCT) numbers | Not retrieved |
| Host GWAS | None found |
| CHEBI term for tribendimidine | Not in CHEBI |

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 60 |
| Resolved | 60 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 32 |
| Quoted claims found in source | 28 |
| Quoted claims **not** found in source | 4 |
| References weighed for topical relevance | 60 |
| On topic | 42 |
| Off topic | 1 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:25275346` *(abstract only)*: "markedly advanced periductal fibrosis … 17.0%"
  - closest text in source: "Mild, moderate and markedly advanced periductal fibrosis was diagnosed in 7.0%, 66.5%, and 17.0% of patients, respectively"
- `PMID:25693006` *(abstract only)*: "TP53 (mutated in 44.4% of cases), KRAS (16.7%) and SMAD4 (16.7%)"
  - closest text in source: "RECENT FINDINGS: Recent whole-exome and targeted sequencing not only confirmed frequent mutations in known CCA-related genes including TP53 (44%), KRAS (16.7%) and SMAD4 (16.7%), but also revealed mutations in novel CCA-related genes associated with chromatin remodeling [BAP1 (2.8%), ARID1A (17.6%), MLL3 (13%) and IDH1/2 (2.8%)], WNT signaling [RNF43 (9.3%) and PEG3 (5.6%)] and KRAS/G protein signaling [GNAS (9.3%) and ROBO2 (9.3%)]"
- `PMID:28050219` *(abstract only)*: "8-nitroguanine was formed in Oct3/4- and CD133-positive stem cells in OV-associated cholangiocarcinoma tissues"
  - closest text in source: "Moreover, 8-nitroguanine was formed in Oct3/4-positive stem cells in SH-associated bladder cancer tissues, and in Oct3/4- and CD133-positive stem cells in OV-associated cholangiocarcinoma tissues"
- `PMID:33432926` *(abstract only)*: "12.39 million (95% BCI: 10.10-15.06) people were estimated to be infected"
  - closest text in source: "Even though the overall population-adjusted estimated prevalence presented a trend down, a total of 12.39 million (95% Bayesian credible intervals [BCI]: 10.10-15.06) people were estimated to be infected with O"

### References that may not be about this subject

These identifiers resolve, so they are not fabrications, but the records they resolve to share almost none of this report's vocabulary. That is a clue and not a verdict - a paper can be relevant in ways its title and abstract do not spell out - so read them before deciding:

- `PMID:36572008` (1 mention) - Long-term Persistence of Opisthorchis viverrini Antigen in Urine: A Prospective Study in Northeast Thailand.
  - shared terms: viverrini

Weighed against this report's own most characteristic terms: `cca`, `infection`, `fluke`, `fibrosis`, `hamster`, `liver`, `gene`, `found`, `fish`, `cause`, `periductal`, `duct`, `host`, `viverrini`, `genetic`, `parasite`, `felineus`, `people`, `bile`, `disease`.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 68 |
| Resolved | 64 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 4 |
| Terms whose name was checked | 55 |
| Terms named correctly | 52 |
| Terms named as a **different** term | 0 |
| Terms whose name is worth a second look | 3 |

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `NCBITaxon:6198` (2 mentions) - the report calls it "Opisthorchis viverrini", "O. viverrini"; NCBITaxon calls it **Opisthorchis viverrini**, and lists "Distomum viverrini" among its other names
- `NCBITaxon:147828` (2 mentions) - the report calls it "Opisthorchis felineus", "O. felineus"; NCBITaxon calls it **Opisthorchis felineus**, and lists "Distomum felineum" among its other names
- `GO:0070062` (2 mentions) - the report calls it "extracellular exosome", "Subcellular:** parasite EVs"; GO calls it **extracellular exosome**, and lists "extracellular vesicular exosome" among its other names

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `NCBITaxon:6198` - called "Opisthorchis viverrini", "O. viverrini"
- `NCBITaxon:147828` - called "Opisthorchis felineus", "O. felineus"
- `GO:0070062` - called "extracellular exosome", "Subcellular:** parasite EVs"

64 of 68 terms resolved to a current term; the rest could not be looked up either way.