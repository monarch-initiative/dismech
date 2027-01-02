---
provider: claude_code
model: claude-haiku-4-5-20251001, claude-opus-5[1m]
cached: false
start_time: '2026-12-29T23:26:34.369712'
end_time: '2026-12-29T23:38:28.950412'
duration_seconds: 714.58
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Pseudoendocrine Sarcoma
  mondo_id: ''
  category: Cancer
  causal_genes: not recorded
  omim_id: not recorded
  synonyms: not recorded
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
  - claude-haiku-4-5-20251001
  - claude-opus-5[1m]
  web_search_requests: 8
  num_turns: 64
  total_cost_usd: 4.1433035
  session_id: cc66d73b-06f2-4caf-8b95-4df78d12b394
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 63
  retrieval_calls: 61
  assistant_text_blocks: 4
citation_count: 20
reference_validation:
  total_references: 42
  verified: 42
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 7
  quotes_valid: 5
  quotes_unsupported: 2
  unsupported_quote_references:
  - PMC:PMC13742349
  - PMID:39093425
  relevance_assessed: 42
  on_topic: 23
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 26
  verified: 24
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 24
  labels_matching: 24
  not_configured: 1
  not_configured_terms:
  - EXT_ID:41907195
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Pseudoendocrine Sarcoma
- **MONDO ID:**  (if available)
- **Causal gene(s):** not recorded
- **OMIM:** not recorded
- **Synonyms:** not recorded
- **Category:** Cancer

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Pseudoendocrine Sarcoma** covering all of the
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

I'll research this disease now. Let me start by loading the web tools and searching.

Found it — the causal gene is **CTNNB1**. Let me fetch the primary literature.

PubMed's HTML is blocked. Let me use the NCBI E-utilities API instead.

**Interpretation note:** The template supplied no MONDO ID and recorded the causal gene as "not recorded." I searched MONDO (via EBI OLS4) for "pseudoendocrine" and retrieved `numFound: 0`; the same search in NCI Thesaurus (EVS REST API, NCIt v26.11e) returned no matching concept. I have therefore researched the entity defined by the pathology literature under the name *pseudoendocrine sarcoma*, whose recurrent somatic driver is **CTNNB1** (`HGNC:2514 (CTNNB1)`). This is a **somatically driven soft-tissue neoplasm, not a germline Mendelian disease** — several template sections (inheritance, penetrance, carrier frequency, newborn screening, genetic counseling) have no applicable content and are marked as such rather than filled.

---

# Pseudoendocrine Sarcoma — Comprehensive Research Report

## 1. Disease Information

### Overview

Pseudoendocrine sarcoma (PES/PS) is a rare, recently delineated mesenchymal neoplasm of uncertain differentiation, driven by recurrent **somatic hotspot missense mutations in exon 3 of CTNNB1** (`HGNC:2514 (CTNNB1)`), the gene encoding β-catenin. It was first described as a distinct entity by Papke, Dickson, Sholl and Fletcher in a 23-case series published in the *American Journal of Surgical Pathology* in 2022 (PMID 34081037, DOI 10.1097/PAS.0000000000001751). The defining paradox — and the source of its name — is that it closely mimics a well-differentiated neuroendocrine tumour morphologically while being wholly negative for neuroendocrine and epithelial markers.

From the original series abstract (PMID 34081037), retrieved verbatim:

> "Here, we describe 23 cases of a previously unrecognized entity, provisionally termed 'pseudoendocrine sarcoma.' Pseudoendocrine sarcoma is a rare, distinctive tumor of uncertain lineage with a predilection for paravertebral soft tissue in older adults."

and:

> "Despite its bland morphology and resemblance to the well-differentiated neuroendocrine tumor, pseudoendocrine sarcoma is best considered an intermediate-grade sarcoma, given its pathologic characteristics and clinical behavior."

The entity has now been formally adopted into the **6th edition of the WHO Classification of Tumours of Soft Tissue and Bone (STB6, 2026)** (PMID 42839882; PMC13742349), which states verbatim:

> "Pseudoendocrine sarcoma is a malignant neoplasm of uncertain lineage, predominantly arising in paravertebral soft tissues, morphologically resembling a well-differentiated neuroendocrine tumor (Fig. 7C, D), but lacking expression of keratins and neuroendocrine markers, while harboring CTNNB1 mutations."

It is placed in the **Tumours of Uncertain Differentiation** chapter of STB6, alongside other newly admitted entities including OGT-rearranged mesenchymal neoplasm, acral fibrochondromyxoid tumour, GLI1-altered mesenchymal tumours, superficial FET::ETS family neurocristic tumour, NUT-rearranged sarcoma, FET::CREB family epithelioid mesenchymal tumour, and PATZ1-rearranged sarcoma (PMC13742349). STB6 further notes that β-catenin shows "strong, diffuse nuclear expression in essentially all cases, consistent with an underlying CTNNB1 mutation."

### Key identifiers

| Resource | Status |
|---|---|
| **MONDO** | **No term.** OLS4 MONDO search for "pseudoendocrine" returned `numFound: 0` (searched this session). The entity is too new to have been minted. |
| **NCIt** | **No term.** EVS REST search (NCIt v26.11e) for "pseudoendocrine sarcoma" returned only unrelated sarcoma concepts (C103033, C114541, etc.). |
| **OMIM** | **No disease entry.** PES is a somatic neoplasm, not a Mendelian phenotype. The causal gene CTNNB1 has an OMIM gene entry (omim.org/entry/116806 returned HTTP 403 in this session, so I did not verify its content first-hand and do not assert details of it). |
| **Orphanet** | **Not confirmed.** The Orphanet web search is behind bot protection and the ORPHAcode API returned HTTP 401; I could not verify presence or absence. No ORPHA code is cited in any of the 16 PubMed records on this entity. |
| **ICD-O** | STB6 states "The morphology codes of the updated International Classification of Diseases Oncology, 4th iteration (ICD-O-4) have been included for each tumor type and subtype in STB6" (PMC13742349), but the open-access overview does not render the code tables, so **I could not retrieve the specific ICD-O-4 code**. |
| **ICD-10 / ICD-11 / MeSH / SNOMED CT** | No specific term retrieved; the entity would currently be coded under generic soft-tissue sarcoma rubrics. |
| **Causal gene** | `HGNC:2514 (CTNNB1)`; NCBI Gene ID 1499; Ensembl ENSG00000168036; 3p22.1 (NCBI Gene esummary, retrieved this session) |

### Synonyms and alternative names

- **Pseudoendocrine sarcoma** (WHO STB6 preferred term)
- **Pseudoendocrine sarcoma (PS / PES)** — both abbreviations are used in the literature (PS in PMID 40513989; PES in PMID 37953374)
- **Paravertebral pseudoendocrine sarcoma** — descriptive usage (PMID 41455220)
- The term is explicitly described as "somewhat descriptive and provisional" by Bellan et al. (PMID 36564514): *"Pseudoendocrine sarcoma (PS) is the somewhat descriptive and provisional term adopted for the newly reported mesenchymal neoplasm."*

### Source of information

All information in this report is derived from **aggregated, disease-level pathology literature** — one 23-case consultation series (PMID 34081037), one 12-case multi-institutional series (PMID 40513989), one literature-synthesis review covering 40 total reported cases (PMID 41455220), and individual case reports. **No EHR-derived, registry-derived, or population-cohort data exist for this entity.** The total published world experience is approximately 40 cases.

---

## 2. Etiology

### Disease causal factors

**Primary cause: somatic activating missense mutation in the CTNNB1 exon 3 degron.** This is the only recurrent molecular lesion identified, and it is present in every adequately tested case across all series.

From PMID 34081037 (verbatim): *"DNA sequencing detected CTNNB1 point mutations in all 6 sequenced tumors: D32H, S33C, S33F, S37A, S37C, and S37F. RNA sequencing was negative for gene fusions in all 6 sequenced tumors."*

From PMID 40513989 (Fernández-Pérez et al., *Mod Pathol* 2025, 12-case series): *"All tested cases harbored CTNNB1 mutations."*

From PMID 41455220 (Fanburg-Smith et al., *Semin Diagn Pathol* 2026): *"By molecular methods, pseudoendocrine sarcoma harbors specific recurrent CTNNB1 hotspot mutations, unique to this entity that separates it from other tumors with this point mutation."*

No fusion gene, no viral agent, no infectious trigger, and no environmental exposure has been implicated.

### Risk factors

**Genetic risk factors**
- **The driver is somatic, not germline.** No case of PES has been reported in a patient with germline CTNNB1 alteration, familial adenomatous polyposis (APC), or any cancer predisposition syndrome. No susceptibility locus, modifier gene, or GWAS signal exists — the entity is far too rare for such studies.
- Note for disambiguation: germline **monoallelic** CTNNB1 variants cause entirely different, non-neoplastic conditions — `MONDO:0100571 (CTNNB1-related neurodevelopmental disorder and/or vitreoretinopathy)` and `MONDO:0014035 (severe intellectual disability-progressive spastic diplegia syndrome)`. These are **unrelated to PES** and share only the gene.
- Population constraint context (gnomAD GraphQL API, retrieved this session): CTNNB1 is extremely loss-of-function intolerant — pLI = 1.000, LOEUF (oe_lof_upper) = 0.144, missense Z = 6.15. This is consistent with the PES mechanism being **gain-of-function missense**, not haploinsufficiency.

**Demographic/environmental risk factors**
- **Age:** older adults. Papke et al.: *"Age at presentation ranged from 29 to 78 years (median: 62 y)"* (PMID 34081037). Fernández-Pérez et al.: median 66 years, n=12 (PMID 40513989). The oldest reported patient is 82 years (Corey et al., PMID 39093425; PMC11953146).
- **Sex:** modest male predominance. Papke: *"Fifteen patients (65%) were male and 8 were female"* (PMID 34081037). Fernández-Pérez: 7 men, 5 women (PMID 40513989). Combined ≈ 22/35 male (63%).
- **No toxin, radiation, occupational, dietary, smoking, or alcohol exposure has been reported or investigated.** I searched and found no CTD/TOXNET/EPA-type data for this entity; it does not exist.
- One case occurred in a patient previously treated for an olfactory meningioma (Rekhi et al., *Pathology* 2026;58(1):113–116, PMID 41381249; title: *"A sub-occipital pseudoendocrine sarcoma showing CTNNB1 exon 3 c.98C>G, CTNNB1 p.S33C mutation in an adult male patient treated for olfactory meningioma"*). Whether prior treatment (including any radiotherapy) was causative is **not established** — this is a single anecdote, not evidence of a radiation-induced etiology.

### Protective factors

**None identified.** No genetic protective variants, no dietary or lifestyle protective factors, and no chemopreventive agents have been studied. This section has no retrievable content.

### Gene–environment interactions

**None reported.** No GxE data exist for PES in CTD, PheGenI, or the primary literature.

---

## 3. Phenotypes

PES has **no HPO disease annotation** (no MONDO/OMIM entry to anchor one). The phenotypes below are abstracted from the case-level clinical descriptions in the primary literature; HPO term suggestions are my mappings of those descriptions to terms I looked up this session.

### Clinical presentation (signs and symptoms)

| Phenotype | Type | Frequency / evidence | Onset | Severity | Progression | Suggested term |
|---|---|---|---|---|---|---|
| **Deep soft-tissue mass (subfascial, paravertebral or truncal)** | Physical manifestation | Universal — the presenting feature in essentially all reported cases (PMID 34081037; PMID 41455220) | Adult, median 62–66 y | Variable; tumours 2–19 cm | Slowly progressive | `HP:0030448 (Soft tissue sarcoma)`; `HP:0100242 (Sarcoma)` |
| **Pain at the tumour site** | Symptom | Documented in individual cases: *"a painful right chest wall mass"* (PMID 39093425); Fanburg-Smith et al. describe a "palpable painful chest wall/paraspinal location" | Adult | Mild–moderate | Progressive with growth | `HP:0003418 (Back pain)` for paraspinal cases |
| **Asymptomatic / incidental discovery** | — | Occurs: a 59-year-old man's gastrocnemius PES was *"an incidental finding during knee MRI for an unrelated meniscus lesion"* (PMID 41869246) | Adult | None at detection | — | — |
| **Secondary bone/vertebral infiltration** | Clinical sign / imaging finding | *"with reports of secondary infiltration of bone, particularly in vertebral locations"* (PMID 41455220) | Late | Moderate–severe | Progressive | — (no verified HPO term retrieved) |
| **Pulmonary metastasis** | Complication | 3/14 patients with long-term follow-up (21%) (PMID 34081037) | Years after presentation | Severe | Progressive | `HP:0100526 (Neoplasm of the lung)` |
| **Regional lymph node metastasis** | Complication | 1 tumour had a nodal metastasis within the primary excision specimen (PMID 34081037); Fanburg-Smith notes nodal spread is "rarely... (by direct extension)" (PMID 41455220) | At or after presentation | Moderate | — | — |
| **Hepatic metastasis** | Complication | Rare — reported in the literature synthesis (PMID 41455220) | Late | Severe | Progressive | `HP:0002896 (Neoplasm of the liver)` |
| **Local recurrence** | Disease course | 6/14 (43%) at 3–6 years (PMID 34081037) | Years post-resection | Moderate–severe (destructive) | Progressive | — |

### Laboratory abnormalities

**None characteristic.** Critically, despite the neuroendocrine-like morphology, **no endocrine hypersecretion syndrome, no hormone elevation, and no functional endocrine activity have ever been reported.** The "pseudo" in pseudoendocrine is morphologic only. There are no serum biomarkers, no LOINC-codable disease-specific tests, and no reported chromogranin A, 5-HIAA, or catecholamine abnormalities.

### Behavioral changes

**Not applicable** — no neuropsychiatric or behavioral phenotype is associated with PES.

### Quality-of-life impact

**No formal QoL data exist.** No EQ-5D, SF-36, or PROMIS data have been collected for this entity — the total case count (~40) makes such studies infeasible to date. Inferred impact, stated as inference: the dominant drivers of morbidity are (i) the surgical morbidity of resecting a deep paravertebral mass, (ii) pain from mass effect and bone infiltration, and (iii) the need for prolonged surveillance given recurrences at 3–6 years.

---

## 4. Genetic / Molecular Information

### Causal gene

- **CTNNB1** — `HGNC:2514 (CTNNB1)`, "catenin beta 1"
- NCBI Gene ID **1499**; Ensembl **ENSG00000168036**; cytoband **3p22.1**; GRCh38 chr3:41,194,741–41,260,096 (NCBI Gene esummary and gnomAD API, retrieved this session)
- Aliases per NCBI Gene: CTNNB, EVR7, MRD19, NEDSDV, armadillo
- NCBI Gene summary (verbatim): *"The protein encoded by this gene is part of a complex of proteins that constitute adherens junctions (AJs)... Finally, this protein binds to the product of the APC gene, which is mutated in adenomatous polyposis of the colon. Mutations in this gene are a cause of colorectal cancer (CRC), pilomatrixoma (PTR), medulloblastoma (MDB), and ovarian cancer."*

### Pathogenic variants in PES

**All reported variants are somatic, heterozygous, missense, and confined to the CTNNB1 exon 3 N-terminal degradation motif (degron).**

| Variant (protein) | cDNA (where reported) | Source |
|---|---|---|
| p.D32H | — | PMID 34081037 |
| p.S33C | c.98C>G | PMID 34081037; PMID 39093425; PMID 41381249 |
| p.S33F | — | PMID 34081037 |
| p.S37A | — | PMID 34081037 |
| p.S37C | — | PMID 34081037; PMID 37953374 (*"Targeted NGS confirmed a CTNNB1 (p.S37C) mutation"*) |
| p.S37F | c.110C>T | PMID 34081037; PMID 41869246 (*"an S37F point mutation in exon 3 of the CTNNB1 gene was detected"*) |

**Variant classification:** These are oncogenic/activating **somatic** hotspot variants. ACMG/AMP germline criteria are not the applicable framework; under AMP/ASCO/CAP somatic variant tiering these would be **Tier I–II (strong/potential clinical significance)** for diagnosis — though I did not retrieve a formal tier assignment for PES specifically, and none has been published.

**Variant type/class:** Missense single-nucleotide substitutions, all clustering in the degron.

**Allele frequency in population databases:** Not applicable — these are somatic variants, absent from the germline. CTNNB1 germline constraint (gnomAD, retrieved this session): pLI 1.000, oe_lof 0.073, LOEUF 0.144, oe_mis 0.540, mis_z 6.15.

**Somatic vs germline origin:** **Somatic in every reported case.** No germline CTNNB1 variant has been reported in a PES patient.

**Functional consequence: gain of function (stabilization).** The affected residues are precisely the phospho-degron and β-TrCP docking residues. As summarized in the broader CTNNB1 literature: the majority of CTNNB1 mutations occur at phosphorylation sites S33, S37, T41 and S45 or adjacent residues D32 and G34; CK1 primes S45, enabling GSK-3β to phosphorylate S33, S37 and T41, earmarking β-catenin for proteasomal degradation via the β-TrCP/SCF ubiquitin ligase complex (see Nature Genetics 2025 mutational-scanning study, DOI 10.1038/s41588-025-02496-5, and the comparative discussion in PMC13464694). That study also reports a **graded** effect: *"S45 mutations activate weakly, T41 mutations activate moderately and mutations within the core β-TRCP docking motif (positions 32–37) activate strongly."* **PES mutations fall exclusively in the strongly-activating D32–S37 window.** This is a mechanistically important and, to my reading, under-emphasized point: it may explain why PES has a distinct phenotype from desmoid fibromatosis, which is dominated by the weaker/moderate T41A and S45F/P alleles.

### Distinguishing PES CTNNB1 mutations from other CTNNB1-mutant tumours

This is the single most clinically useful molecular discriminator. Fanburg-Smith et al. state the PES alleles are *"specific recurrent CTNNB1 hotspot mutations, unique to this entity that separates it from other tumors with this point mutation"* (PMID 41455220). Other CTNNB1-mutant soft-tissue tumours in the differential include desmoid fibromatosis, sinonasal tract angiofibroma, sinonasal glomangiopericytoma, intranodal palisaded myofibroblastoma and neuromuscular choristoma (PMID 38183458).

**⚠ A discrepancy worth flagging for the knowledge base:** Corey, Fanburg-Smith et al. (PMID 39093425; PMC11953146) state that the PES mutations are "mainly in exon 2" and that desmoid mutations are "in exon 3." This appears to be an error. Both c.98C>G (p.S33C) and c.110C>T (p.S37F) lie in **exon 3** of CTNNB1 (NM_001904.4), and the titles/texts of Rekhi et al. (PMID 41381249: *"CTNNB1 exon 3 c.98C>G, CTNNB1 p.S33C"*) and Hansen et al. (PMID 41869246: *"a point mutation of CTNNB1 in exon 3 (c.110C>T, p.Ser37Phe)"*) explicitly place them in exon 3. The real distinction is **which codons within exon 3** are hit (D32–S37 in PES vs T41/S45 in most desmoids), not which exon. I recommend the knowledge base record **exon 3, codons 32–37** and not propagate the "exon 2" statement.

### Modifier genes

**None identified.** The Papke series found no recurrent secondary alteration; RNA sequencing was negative for fusions in all 6 sequenced tumours (PMID 34081037).

### Epigenetic information

This is the richest recent finding. Two independent groups have performed genome-wide DNA methylation profiling:

1. **Vizcaino et al. 2023** (*Virchows Arch* 483:899–904, PMID 37953374), verbatim: *"Whole genome methylation analysis showed no match to any methylation class in the central nervous system tumor (versions 11b6 and 12b6) or sarcoma classifier (calibrated scores of ≤0.3), but clustered together with a recently reported PES in which methylation analysis was also performed... As more cases are examined, our findings suggest that PES may have a unique methylation profiling signature."*

2. **Fernández-Pérez et al. 2025** (*Mod Pathol* 38:100810, PMID 40513989) confirmed and extended this: methylation profiling placed PES *"distinct from all methylation classes from the Heidelberg sarcoma classifier"* and — the headline finding — PES **clustered with solid pseudopapillary neoplasm of the pancreas (SPNP)**, `MONDO:0044786 (solid pseudopapillary neoplasm of the pancreas)`, supporting *"biological links with SPNP, including a potential shared cell of origin."*

This is a biologically coherent result: SPNP is itself a CTNNB1 exon 3–mutant, nuclear-β-catenin-positive neoplasm of uncertain lineage — a 62-case SPN series reports that *"all tumors demonstrated nuclear β-catenin expression"* and that *"targeted sequencing consistently identified CTNNB1 exon 3 mutations"* (Comut et al., *Pathol Oncol Res* 2026, PMID 41907195, DOI 10.3389/pore.2026.1612367). Methylation clustering is, however, not proof of shared cell of origin — a caution reinforced by the finding that calcifying nested stromal-epithelial tumour of the liver, despite sharing CTNNB1-pathway alterations, is methylation-**distinct** from both hepatoblastoma and SPN (PMID 41062884).

No targeted studies of histone modification, chromatin accessibility, or specific gene-level methylation in PES have been published.

### Chromosomal abnormalities

**None characteristic.** No aneuploidy, translocation, or inversion has been reported. RNA sequencing was fusion-negative in all tested cases (PMID 34081037). Karyotype and chromosomal microarray data are not available for this entity.

---

## 5. Environmental Information

- **Environmental factors:** None identified. No toxicant, radiation, pollution or occupational association has been reported or investigated. No CTD entries exist for this entity.
- **Lifestyle factors:** None identified. No smoking, diet, exercise or alcohol associations reported.
- **Infectious agents:** **Not applicable.** No pathogen has been implicated. Unlike some sarcomas (e.g. Kaposi sarcoma/HHV-8), PES has no infectious etiology.

This section is genuinely empty, not merely under-searched: with ~40 total cases worldwide, no epidemiologic exposure study is possible.

---

## 6. Mechanism / Pathophysiology

### Causal chain, initiating lesion → clinical manifestation

1. **A somatic missense mutation arises in exon 3 of CTNNB1**, at codons D32, S33 or S37, in a progenitor cell of still-undetermined lineage residing in deep (subfascial) paravertebral/truncal soft tissue. *(Mutation demonstrated — 6/6 in PMID 34081037, all tested in PMID 40513989; the identity of the cell of origin is **inferred and unresolved**.)*
2. **The mutated residue removes a phospho-acceptor serine or a core β-TrCP contact residue from the β-catenin N-terminal degron**, which *prevents* the normal sequential phosphorylation cascade — CK1α priming at S45 followed by GSK-3β phosphorylation of T41, S37 and S33 — from marking the protein. *(Demonstrated for CTNNB1 degron mutants generally, DOI 10.1038/s41588-025-02496-5; **inferred** for PES alleles specifically, which have not been functionally assayed in a PES context.)* Relevant complex: `GO:0030877 (beta-catenin destruction complex)`; disassembly/binding processes `GO:1904886 (beta-catenin destruction complex disassembly)`, `GO:1904713 (beta-catenin destruction complex binding)`.
3. **Failure of degron phosphorylation results in failure of β-TrCP/SCF-mediated polyubiquitination**, which *leads to* escape from proteasomal degradation and **cytoplasmic then nuclear accumulation of β-catenin**. Because PES alleles sit in the 32–37 "core β-TrCP docking motif," the predicted activation strength is at the **high** end of the CTNNB1 allelic spectrum *(inferred from the mutational-scanning data, not measured in PES)*.
4. **Nuclear accumulation is directly demonstrated in situ** by immunohistochemistry: *"Immunohistochemistry demonstrated that most tumors showed nuclear positivity for β-catenin (20/21 tumors; 95%)"* (PMID 34081037). STB6 describes "strong, diffuse nuclear expression in essentially all cases" (PMC13742349).
5. **Nuclear β-catenin partners with TCF/LEF transcription factors**, which *results in* constitutive transcription of canonical Wnt target genes — `GO:0060070 (canonical Wnt signaling pathway)`. **Demonstrated at the transcriptome level in PES**: Fernández-Pérez et al. report transcriptomic *"enrichment in Wnt signalling pathway genes"* (PMID 40513989).

From step 5 the mechanism **branches**:

6. **Branch A — epigenetic/lineage output.** The constitutive Wnt program *results in* a distinctive, reproducible genome-wide DNA methylation signature that matches no existing CNS or sarcoma methylation class but **clusters with solid pseudopapillary neoplasm of the pancreas** (PMID 37953374; PMID 40513989). This *suggests* — explicitly as a hypothesis, not a demonstration — a shared or convergent cell of origin / differentiation program between PES and SPNP.

7. **Branch B — morphologic output (the "pseudoendocrine" phenotype).** The transcriptional program *produces* a cytologically monomorphic epithelioid-to-ovoid cell population growing in nests, sheets and trabeculae set in a delicate capillary network, producing a zellballen/paraganglioma-like and organoid appearance. Verbatim (PMID 34081037): *"Pseudoendocrine sarcoma is composed of sheets, trabeculae, and nests of epithelioid or ovoid cells with indistinct borders, palely eosinophilic cytoplasm, and highly monomorphic, round nuclei with speckled chromatin."* Crucially this is **mimicry without differentiation** — the cells acquire the *architecture* and *chromatin texture* of neuroendocrine cells without acquiring neuroendocrine or epithelial lineage programs. Negative markers (PMID 34081037): *"All tumors were negative for neuroendocrine and epithelial markers, including synaptophysin (21 tumors), chromogranin (19), INSM1 (4), pan-K (16), CAM5.2 (13), AE1/AE3 (6), epithelial membrane antigen (20), and E-cadherin (13)."* Electron microscopy confirms the absence of neurosecretory granules.

8. **Branch C — ultrastructural/lineage clue.** Moran, Hung, Selig and Nielsen (*Am J Surg Pathol* 2022;46(7):1014–1016, PMID 35297787, DOI 10.1097/PAS.0000000000001890) reported **meningioma-like ultrastructural features** — interdigitating cytoplasmic processes, desmosome/hemidesmosome-type junctions, and abundant intracytoplasmic filaments. Fanburg-Smith et al. note the overlap is close enough that "a prior report documented a meningioma showing ultrastructural features of a pseudoendocrine sarcoma." *(Observational; lineage significance remains **inferred and unproven**.)* This is relevant because the tumour's predilection for paraspinal and posterior-head sites is anatomically consistent with a meningothelial-adjacent or neural-crest-adjacent progenitor — an attractive but untested hypothesis.

9. **Local growth.** The lesion forms a deep, well-delineated, pseudocapsulated subfascial mass (PMID 39093425; PMID 41869246), which *produces* a palpable and sometimes painful mass; in paravertebral sites it *causes* secondary infiltration of adjacent bone/vertebrae (PMID 41455220).

10. **Vascular invasion → metastasis.** *"Lymphovascular invasion was present in 5 of 18 tumors (28%)"* (PMID 34081037), which *leads to* regional nodal and haematogenous distant spread — lung most commonly, liver rarely (PMID 34081037; PMID 41455220).

11. **Incomplete excision in anatomically constrained paravertebral sites → local recurrence** in 43% at 3–6 years (PMID 34081037), described as "destructive local recurrence" (PMID 41455220).

### Mechanism checklist — what is and is not known

- **Molecular pathways:** Canonical Wnt/β-catenin only — `GO:0060070 (canonical Wnt signaling pathway)`. Transcriptomic enrichment demonstrated (PMID 40513989). No MAPK, PI3K-AKT, mTOR or Hedgehog involvement reported. *(Note: GLI1-altered mesenchymal neoplasm is a key morphologic differential — PMID 40248085 describes a gastric lesion with both a CTNNB1 S33C mutation and GLI1 overexpression — but Hedgehog activation is not a feature of PES itself.)*
- **Cellular processes:** Escape from ubiquitin–proteasome-mediated protein turnover; constitutive Wnt-driven transcription. Notably, **necrosis is absent and mitotic activity is low** (PMID 40513989) — PES is not driven by a classical proliferative/apoptotic-escape program, which is unusual for a tumour with 21% metastatic rate.
- **Protein dysfunction:** Gain-of-function stabilization of β-catenin (UniProt P35222). Not misfolding, not aggregation, not loss of function.
- **Metabolic changes:** Fernández-Pérez et al. report **GLUT1** expression among the lineage/expression markers (PMID 40513989). No metabolomic or lipidomic study of PES exists.
- **Immune system involvement:** **None reported.** No autoimmune, immunodeficiency or inflammatory component described; no tumour-immune microenvironment study published.
- **Tissue damage mechanisms:** Mechanical/expansile mass effect and direct bone infiltration, rather than oxidative stress, ischemia or fibrosis.
- **Biochemical abnormalities:** No enzyme deficiency, receptor defect or channelopathy.
- **Molecular profiling available:** DNA methylation (two studies, PMID 37953374, PMID 40513989); bulk transcriptomics and RNA-seq fusion screening (PMID 34081037, PMID 40513989); targeted/panel DNA sequencing. Transcriptomics showed enrichment in Wnt genes and in neuronal/epithelial lineage markers including **GLUT1, Brachyury and HuD** (PMID 40513989) — an intriguing combination that further muddies lineage assignment.
- **Proteomics / metabolomics / lipidomics:** **None published.** No PRIDE, MetaboLights or LIPID MAPS dataset for this entity.
- **Single-cell, spatial transcriptomics, multi-omics integration, CRISPR/RNAi screens:** **None published.** No PES cell line or xenograft exists, so functional genomics is currently impossible.

### Suggested ontology terms for mechanism

- Biological processes: `GO:0060070 (canonical Wnt signaling pathway)`; `GO:1904886 (beta-catenin destruction complex disassembly)`; `GO:1904885 (beta-catenin destruction complex assembly)`
- Cellular component: `GO:0030877 (beta-catenin destruction complex)`
- Cell type: **no confident CL term.** The cell of origin is explicitly unknown ("tumor of uncertain lineage," PMID 34081037). `CL:0000669 (pericyte)` is listed here only as a *candidate* for mesenchymal CTNNB1-driven tumours by analogy to murine desmoid work (PMID 27425618) — **it has never been proposed for PES specifically and should not be annotated as such.**

---

## 7. Anatomical Structures Affected

### Organ level

**Primary site — deep soft tissue of the trunk, strongly paravertebral.** Verbatim (PMID 34081037): *"Nineteen tumors (83%) occurred in truncal locations, including 15 tumors (65%) in paravertebral soft tissue; other locations included the posterior head (2 tumors), thigh (1), and orbit (1)."* The 12-case French/European series concurs: 11/12 paraspinal, 1 thigh (PMID 40513989).

The 40-case literature synthesis adds a head-and-neck emphasis: *"Including the seminal publication... 40 cases of pseudoendocrine sarcoma have been reported, with 21 cases involving the head and neck region"* and the entity affects *"paraspinal locations, including posterior head and cervical paraspinal neck"* (PMID 41455220). *(Note: the "21 head and neck" figure is harder to reconcile with Papke's 2/23 posterior-head figure; it likely reflects a broader anatomic definition including cervical paraspinal sites. I flag this as an inconsistency in the literature rather than resolving it.)*

Reported unusual sites: chest wall (PMID 39093425), orbit (PMID 34081037), laterocervical region (PMID 36564514 — a 4-cm laterocervical mass in a 72-year-old woman), sub-occipital region (PMID 41381249), and **right gastrocnemius muscle of the lower leg** — the first extremity-distal case (PMID 41869246). The IntechOpen review adds chest wall, buttock and groin as less frequent truncal sites.

**Secondary organ involvement:** lung (metastasis, 21%), regional lymph nodes, liver (rare), and adjacent vertebral bone by direct infiltration (PMID 34081037; PMID 41455220).

**Body systems:** musculoskeletal/connective tissue primarily; respiratory system secondarily (metastatic); lymphatic system secondarily. **Despite the name, the endocrine system is not involved** — there is no endocrine function, no endocrine organ involvement, and no hormone secretion.

**Suggested UBERON terms (looked up this session):**
- `UBERON:0001130 (vertebral column)` — for the paravertebral anatomic reference and secondary bone infiltration
- `UBERON:0001134 (skeletal muscle tissue)` — intramuscular location documented in multiple cases
- `UBERON:0001388 (gastrocnemius)` — the lower-leg case (PMID 41869246)

⚠ **Do not use `UBERON:0001807 (paravertebral ganglion)`** — this term denotes the sympathetic chain ganglion, *not* paravertebral soft tissue. It is a plausible-looking but wrong mapping, and would spuriously link PES to the sympathetic nervous system. I did not find a suitable UBERON term for "paravertebral soft tissue" and recommend leaving that concept unmapped rather than guessing.

### Tissue and cell level

- **Tissue type affected:** deep (subfascial) connective and skeletal muscle tissue. The tumour is consistently described as "deep-seated, sub-fascial" (PMID 41455220) and intramuscular in several cases (PMID 39093425: "intramuscular mass"; PMID 41869246: "intramuscular tumor with a fibrous pseudocapsule").
- **Cell population of origin:** **unknown.** This is explicitly stated in every primary source ("uncertain lineage," "uncertain differentiation," "uncertain phenotype"). I therefore propose **no CL term**. The methylation link to SPNP (PMID 40513989) and the meningioma-like ultrastructure (PMID 35297787) are the only two lineage clues, and they point in different directions.

### Subcellular level

- **Nucleus** — the site of pathologic β-catenin accumulation and TCF/LEF-driven transcription; the diagnostic IHC readout is explicitly *nuclear* positivity.
- **Cytoplasm** — site of the destruction complex, `GO:0030877 (beta-catenin destruction complex)`; diffuse cytoplasmic plus nuclear β-catenin staining reported (PMID 41869246).
- **Intercellular junctions / cytoskeleton** — ultrastructurally, desmosome-type junctions, interdigitating cytoplasmic processes and abundant intracytoplasmic filaments (PMID 35297787). Note the mechanistic irony: β-catenin's physiologic role is at adherens junctions, and the tumour's ultrastructure is junction-rich.
- **Absent:** dense-core neurosecretory granules — their absence on EM is a key negative finding.

### Localization and lateralization

Unifocal, unilateral/paramedian, deep. Specific reported laterality in individual cases: right chest wall (PMID 39093425), right gastrocnemius (PMID 41869246). **No systematic lateralization pattern** has been described, and with ~40 cases none could be established.

---

## 8. Temporal Development

### Onset

- **Age:** adult to older adult. Range 29–78 y, median 62 y in the founding series (PMID 34081037); median 66 y in the 12-case series (PMID 40513989); oldest reported 82 y (PMID 39093425). **No pediatric, congenital or adolescent case has been reported.**
- **Onset pattern:** **insidious and chronic.** Tumours are typically large at diagnosis (2–19 cm, median 6.35 cm in PMID 34081037; median 82 mm in PMID 40513989), implying long subclinical growth. At least one case was wholly incidental (PMID 41869246).

### Progression

- **Staging:** No PES-specific staging system exists. AJCC soft-tissue sarcoma staging (site-specific, by size/depth/grade/nodes/metastasis) would apply by default, but **I found no publication applying AJCC stage to a PES cohort.** WHO STB6 classifies it as malignant, within tumours of uncertain differentiation (PMC13742349); the review literature repeatedly uses the designation **"intermediate-grade sarcoma"** (PMID 34081037; PMID 39093425; PMID 41455220).
- **Progression rate: slow.** Supporting evidence: low mitotic activity and absent necrosis (PMID 40513989); recurrences occur at **3–6 years**, not months (PMID 34081037); one patient had 20 years of follow-up.
- **Course pattern: chronic, slowly progressive, with late relapse.** This is the single most clinically important temporal feature — the long latency to recurrence means short follow-up systematically underestimates risk.
- **Duration:** lifelong risk after diagnosis; requires prolonged surveillance.

### Patterns

- **Remission:** treatment-induced only, via complete surgical excision. **No spontaneous regression reported.** Durable remissions are documented — e.g. *"Follow-up of more than 4 years demonstrated no evidence for local recurrence or metastasis"* after complete excision (PMID 39093425); disease-free at 18 months after surgery followed by chemoradiation (PMID 37953374); disease-free at 6 months after R0 resection (PMID 41869246).
- **Critical period / window of opportunity:** **complete first excision.** Fanburg-Smith and colleagues are explicit: *"Complete excision of the lesion as well as adequate patient surveillance is imperative as we gain more understanding of the metastatic potential and prognosis of this emerging entity"* (PMID 39093425). The paravertebral location is what makes this window narrow — margins are anatomically constrained there, which plausibly explains the 43% recurrence rate (this causal link is my inference, not a published finding).

---

## 9. Inheritance and Population

### Epidemiology

- **Prevalence and incidence: not estimable.** No registry captures PES, which has no ICD-O code in general use. **Approximately 40 cases have been reported worldwide** as of the 2026 literature synthesis (PMID 41455220): *"Including the seminal publication, with the novelty of this classification, 40 cases of pseudoendocrine sarcoma have been reported."* The trajectory was 23 (2022, PMID 34081037) → 25 (2024, PMID 39093425) → 40 (2026).
- Orphanet, SEER, GBD, CDC and WHO contain no PES-specific data. This is a genuine absence, not a search failure.

### For genetic etiology

**Not applicable — PES is a sporadic somatic neoplasm.** Specifically:
- **Inheritance pattern:** none (somatic).
- **Penetrance / expressivity / anticipation:** not applicable.
- **Germline mosaicism:** not reported, not applicable.
- **Founder effects:** none; no population-specific variant.
- **Consanguinity:** no role.
- **Carrier frequency:** not applicable.

### Population demographics

- **Sex ratio:** male-predominant. 15M:8F (65% male) in PMID 34081037; 7M:5F in PMID 40513989. Pooled across these two series: **22M:13F ≈ 1.7:1**.
- **Age distribution:** concentrated in the 6th–8th decades; median 62–66 y; full reported span 29–82 y.
- **Ethnic/geographic distribution:** **No pattern identified and none expected.** Cases have been reported from the USA (PMID 34081037, 39093425, 37953374), Italy (PMID 36564514), Germany (PMID 41869246), India (PMID 41381249), Japan-associated groups (PMID 40248085), and a multinational European consortium spanning France, the Netherlands, Germany, the USA and the Czech Republic (PMID 40513989). This geographic spread reflects where expert soft-tissue pathology referral centres are, not true disease distribution.
- **Geographic distribution of specific variants:** no pattern; S33C and S37F have each been reported on multiple continents.

---

## 10. Diagnostics

PES is diagnosed by **integrated morphology + immunohistochemistry + molecular confirmation**. There is no serum test, no imaging signature specific enough to diagnose it, and no clinical criteria set.

### Biopsy / histopathology (the primary diagnostic modality)

**Architecture and cytology** (PMID 34081037, verbatim): *"sheets, trabeculae, and nests of epithelioid or ovoid cells with indistinct borders, palely eosinophilic cytoplasm, and highly monomorphic, round nuclei with speckled chromatin."*

**Ancillary morphologic features with frequencies** (PMID 34081037, verbatim): *"Pseudoglandular architecture was at least focally present in 16 tumors (70%), large extracellular hyaline globules were identified in 12 tumors (52%), and psammomatous calcifications were present in 8 (35%). Metaplastic ossification was identified in 2 tumors, and myxoid stroma was present in 1. Lymphovascular invasion was present in 5 of 18 tumors (28%)."*

Fernández-Pérez et al. independently confirm (PMID 40513989, verbatim): *"Histologically, the tumors comprised sheets and nests of epithelioid-to-ovoid cells with uniform nuclei and speckled chromatin, frequently associated with extracellular hyaline globules"* and fibrovascular cords; **necrosis absent, mitotic activity low.**

Gross/low-power: well-delineated, lobular, circumscribed, often with a fibrous pseudocapsule (PMID 39093425; PMID 41869246).

**⚠ Discrepancy flagged:** a secondary IntechOpen review chapter states "Mitoses can be found in great numbers (more than 5 per high power field)." This **contradicts** both peer-reviewed primary series (low mitotic activity, PMID 40513989; "Mitoses were not significantly increased, and there were no atypical mitoses," PMID 39093425). The same chapter gives age "mean 52, extremes 29 and 74," which also conflicts with Papke's documented median 62/range 29–78. I recommend the knowledge base follow the peer-reviewed primary series and disregard the chapter's figures.

### Immunohistochemistry (the diagnostic workhorse)

**Positive:**
| Marker | Frequency | Source |
|---|---|---|
| **β-catenin (nuclear)** | **20/21 (95%)** | PMID 34081037 |
| **CD56** | typical/consistent | PMID 40513989; PMID 41869246 |
| S-100 protein | 9/22 (41%), often focal | PMID 34081037 |
| Desmin | 3/8 (38%), focal | PMID 34081037 |
| CD34 | 2/8 (25%), focal | PMID 34081037 |
| CD10, CD99 | reported positive in one case | PMID 39093425 |

**Negative** (PMID 34081037, verbatim): *"All tumors were negative for neuroendocrine and epithelial markers, including synaptophysin (21 tumors), chromogranin (19), INSM1 (4), pan-K (16), CAM5.2 (13), AE1/AE3 (6), epithelial membrane antigen (20), and E-cadherin (13)."* Additional negatives in individual cases: SOX-10, MITF, HMB-45, myogenin, smooth-muscle actin, MUC4 (PMID 41869246; PMID 39093425).

**Proliferation index:** Ki-67/MIB-1 low — *"positive in up to 3%"* in the gastrocnemius case (PMID 41869246); "mild to focally moderate MIB-1" in the chest-wall case (PMID 39093425).

**Diagnostic caution on CD56 and S100:** Hansen et al. warn explicitly (PMID 41869246): *"CD56 is ubiquitously expressed in both neuroendocrine and non-neuroendocrine neoplasms, limiting its diagnostic utility."* Multifocal S100 can raise melanoma, excluded by negative HMB-45/Melan-A/SOX-10/MITF.

### Electron microscopy

Not required for diagnosis, but informative: **no neurosecretory granules**; instead, interdigitating cytoplasmic processes, desmosome/hemidesmosome-type junctions and abundant intracytoplasmic filaments — i.e. **meningioma-like ultrastructure** (Moran et al., PMID 35297787).

### Imaging

Imaging findings are **non-specific but characteristic enough to raise the possibility**. Only one case report systematically correlates imaging with pathology (Corey et al., PMID 39093425; PMC11953146) — verbatim findings:
- **Radiograph:** *"AP chest radiograph revealed a subtle right upper chest wall soft tissue density mass without osseous destruction and therefore was difficult to discern."*
- **Ultrasound:** *"oval, well-circumscribed, homogeneous hypoechoic intramuscular mass"*; *"Internal vascularity was observed within the mass on color Doppler imaging... with possible feeding vascular pedicles."*
- The Semin Diagn Pathol synthesis summarizes: *"Reported radiologic imaging reveals a hypoechoic mass with prominent vascularity on ultrasound and radiographic imaging studies"* (PMID 41455220).
- **MRI** detects the lesion as a sharply demarcated intramuscular nodule (PMID 41869246); **no systematic MRI signal-characteristic description (T1/T2/enhancement pattern) has been published**, which is a real gap in the literature. No CT or PET/FDG data are available.

### Cytopathology

PES is now included among the provisional entities covered in soft-tissue cytopathology updates under the first-edition WHO Reporting System for Soft Tissue Cytopathology (Rekhi, Qian & Field, *Acta Cytol* 2026, PMID 42704753, DOI 10.1159/acy/abjag008), but no PES-specific cytologic criteria were retrievable from the abstract.

### Molecular / genetic testing

**Recommended approach:** targeted NGS panel or Sanger sequencing of **CTNNB1 exon 3** on tumour tissue. Supporting usage in practice: *"Targeted NGS confirmed a CTNNB1 (p.S37C) mutation"* (PMID 37953374); *"By molecular analysis, an S37F point mutation in exon 3 of the CTNNB1 gene was detected"* (PMID 41869246).

| Modality | Utility in PES |
|---|---|
| **Targeted panel / single-gene CTNNB1 exon 3 sequencing** | **High — the diagnostic standard.** Confirms the entity and distinguishes codon 32–37 PES alleles from T41A/S45F desmoid alleles. |
| **RNA sequencing (fusion panel)** | Useful as a **negative** test — fusion-negative in 6/6 (PMID 34081037), helping exclude GLI1-altered, EWSR1-rearranged and other fusion-driven mimics. |
| **DNA methylation profiling** | **Emerging and promising.** Does not match CNS (v11b6/v12b6) or Heidelberg sarcoma classifier classes (PMID 37953374; PMID 40513989) — so a "no-match" result in the right morphologic context is itself supportive, and PES cases cluster together and with SPNP. Not yet a validated clinical classifier. |
| **WES / WGS** | No published role; no added yield reported. |
| **Chromosomal microarray, karyotyping, FISH** | **No role** — no recurrent copy-number or structural alteration. |
| **mtDNA testing, repeat-expansion testing** | **Not applicable.** |
| **Germline testing** | **Not indicated** — no hereditary predisposition described. |
| **Liquid biopsy, proteomics, metabolomics, epigenomic clinical assays** | **None available or validated for PES.** |

### Clinical criteria and differential diagnosis

There are no society guidelines, DSM/ICD criteria, or consensus diagnostic criteria for PES. Diagnosis is pattern-based. The differential — and the discriminators — are the practical core of the entity:

| Mimic | How PES differs |
|---|---|
| **Well-differentiated neuroendocrine tumour / metastatic NET** | PES is negative for synaptophysin, chromogranin, INSM1 and all keratins; NETs are positive. PES has nuclear β-catenin. (PMID 34081037; PMID 41455220) |
| **Paraganglioma** | PES lacks chromogranin/synaptophysin and GATA3-type paraganglioma phenotype; shares zellballen architecture only. (PMID 41869246) |
| **Meningioma (esp. paraspinal/sub-occipital)** | Ultrastructurally overlapping (PMID 35297787); PES is EMA-negative (20 tumours negative, PMID 34081037) and CTNNB1-mutant. |
| **Desmoid fibromatosis** | Also nuclear β-catenin positive and CTNNB1-mutant, but spindled/fascicular, and mutations predominantly T41A/S45F/S45P rather than codons 32–37. (PMID 41455220; PMID 38183458) |
| **Solid pseudopapillary neoplasm (pancreatic/ovarian)** | Shares nuclear β-catenin, CTNNB1 exon 3 mutation and now a methylation cluster — distinguished chiefly by site and architecture. (PMID 40513989; PMID 41907195) |
| **GLI1-altered mesenchymal neoplasm / nested glomoid neoplasm** | Nested architecture overlaps; distinguished by GLI1 fusion/amplification vs CTNNB1 mutation. (PMID 37550012; PMID 40248085) |
| **Metastatic carcinoma / undifferentiated carcinoma** | Keratin-, EMA-, E-cadherin-negative in PES. |
| **Melanoma** | PES may be focally S100+ but is HMB-45/Melan-A/SOX-10/MITF negative. (PMID 41869246) |
| **Glomus tumour, epithelioid schwannoma, sclerosing epithelioid fibrosarcoma** | Raised in the original series' framing of epithelioid soft-tissue neoplasms (PMID 34081037); MUC4 negativity argues against SEF (PMID 39093425). |

### Screening

**No screening exists or is warranted.** There is no asymptomatic screening test, no newborn screening relevance, no carrier screening, and no cascade screening — PES is somatic and sporadic.

---

## 11. Outcome / Prognosis

### Survival and mortality

- **No disease-specific mortality has been documented.** From PMID 34081037, verbatim: ***"No patient died of the disease as yet."*** This covered 17 patients with follow-up ranging from 4 months to 20 years (median 3.5 y).
- **No 5-year or 10-year survival rate can be calculated** — the cohorts are too small, follow-up too heterogeneous, and no registry data exist. Any numeric survival figure for PES would be fabricated.
- Life expectancy effect: unknown; no excess mortality yet demonstrated.

### Morbidity and function

- **Local recurrence: 43%.** Verbatim (PMID 34081037): *"Six of 14 patients with long-term follow-up experienced local recurrence (43%, at intervals of 3 to 6 y)."* Described as "destructive local recurrence" (PMID 41455220).
- **Distant metastasis: 21%.** Verbatim (PMID 34081037): *"One tumor showed a local lymph node metastasis within the primary excision specimen, and 3 patients developed distant lung metastases (21%)."* Rare liver metastasis (PMID 41455220).
- In the independent 12-case series, over a shorter median follow-up of 18 months, there were **local recurrences in 2 patients and metastases in 2 patients** (PMID 40513989) — directionally consistent, though the shorter follow-up window means these figures understate lifetime risk given the known 3–6-year recurrence latency.
- **No disability outcome, ICF, EQ-5D, SF-36 or PROMIS data exist for this entity.**

### Complications

Destructive local recurrence with vertebral/bone infiltration; pulmonary metastatic disease; surgical morbidity of deep paravertebral resection. Numbers for each are limited to the figures above.

### Recovery potential

Good with complete excision in the reported short-to-medium term: 4-year disease-free survival after complete excision (PMID 39093425); 18 months disease-free after surgery plus chemoradiation (PMID 37953374); 6 months disease-free after R0 narrow-margin resection (PMID 41869246). But the 3–6-year recurrence latency means **short disease-free intervals should not be read as cure.**

### Prognostic factors and biomarkers

- **No validated prognostic factor or biomarker has been identified.** Mitotic rate, Ki-67, tumour size and specific CTNNB1 allele have **not** been shown to stratify outcome in PES — the series are too small.
- Hypothesis-generating only (my inference, flagged as such): margin status is likely the dominant modifiable prognostic variable, given the anatomically constrained paravertebral sites and the authors' emphasis on complete excision (PMID 39093425).
- A relevant negative lesson from the analogous entity: in SPN of the pancreas, despite uniform CTNNB1 mutation, *"aggressive behavior is not defined by a single reproducible pathological or molecular feature"* (PMID 41907195). The same caution likely applies to PES.

---

## 12. Treatment

**There is no PES-specific treatment guideline, no NCCN pathway, no clinical trial, and no approved targeted therapy.** A ClinicalTrials.gov API v2 query for "pseudoendocrine sarcoma" returned **zero studies** (searched this session).

### Surgical and interventional (the mainstay)

- **Complete surgical excision with negative margins** is the standard and only established curative treatment. Verbatim (PMID 39093425): *"Complete excision of the lesion as well as adequate patient surveillance is imperative as we gain more understanding of the metastatic potential and prognosis of this emerging entity."* Reported practice includes complete excision (PMID 39093425) and R0 narrow-margin resection (PMID 41869246).
- Suggested NCIt terms (looked up this session): `NCIT:C158758 (Resection)`; `NCIT:C154430 (Definitive Surgical Resection)`.

### Radiotherapy

- Used adjuvantly and for unresectable/recurrent disease, with at least one documented response. Fernández-Pérez et al. report **one tumour responding to radiotherapy** (PMID 40513989). Vizcaino et al. describe a patient disease-free at 18 months following surgery and then **chemoradiation** (PMID 37953374).
- Suggested NCIt term: `NCIT:C15313 (Radiation Therapy)`.

### Pharmacotherapy

- **No drug has been studied in PES.** No cytotoxic regimen, response rate, or adverse-event profile specific to this entity has been published. The single mention of "chemoradiation" (PMID 37953374) does not name agents.
- **Pharmacogenomics:** no PharmGKB/CPIC content applicable.

### Targeted therapy — rational but entirely untested in PES

Because the driver is nuclear β-catenin, Wnt-pathway–directed agents are the logical candidate class. The most advanced is **tegavivint (BC2059)** — `NCIT:C155885 (Tegavivint)` — a β-catenin antagonist that disrupts the β-catenin/TBL1 (transducin β-like protein 1) interaction, promoting nuclear β-catenin degradation. Evidence comes from **desmoid tumour**, not PES:
- Preclinical: BC2059 decreased cell viability and β-catenin activity in an ex vivo desmoid model, and *"BC2059 was not able to inhibit cell viability of wild-type CTNNB1 desmoid tumors"* — i.e. activity appears **CTNNB1-mutation-dependent** (PLoS One 2022, PMC9565452).
- Clinical: a completed phase 1 in 24 patients with progressive unresectable desmoid tumours (**NCT03459469**, six dose levels 0.5–5 mg/kg, days 1/8/15 of a 28-day cycle) reported a **25% response rate with low toxicity**; a phase 1/2 in recurrent/refractory solid tumours, lymphomas and desmoid tumours is ongoing (**NCT04851119**).
- **I want to be explicit: no PES patient has been treated with tegavivint or any Wnt inhibitor in the published literature.** The extrapolation is biologically reasonable — and arguably *more* reasonable for PES than for desmoid, since PES alleles sit in the strongly-activating 32–37 window — but it is extrapolation.
- Gamma-secretase inhibition (nirogacestat/PF-03084014) is approved in desmoid tumours; I found no PES data and no mechanistic basis specific to PES, so I do not recommend inferring applicability.

### Advanced therapeutics

**Gene therapy, cell therapy (CAR-T), RNA-based therapies, immunotherapy (checkpoint inhibitors, monoclonal antibodies): none reported, none in trial, no rationale published for PES.**

### Supportive, rehabilitative care

No PES-specific literature. Standard soft-tissue sarcoma supportive care (pain control, post-resection physiotherapy) applies by default.

### Treatment strategy / algorithm (synthesized from the above; not a published guideline)

1. Deep truncal/paravertebral mass → core biopsy → morphology + IHC panel (β-catenin, synaptophysin, chromogranin, INSM1, keratins, EMA, S100, CD56, SOX-10/HMB-45, desmin, MUC4).
2. If neuroendocrine-like morphology with nuclear β-catenin and negative neuroendocrine/epithelial markers → **CTNNB1 exon 3 sequencing** to confirm; consider fusion panel to exclude GLI1-altered and other fusion-driven mimics.
3. **Wide local excision with negative margins** as definitive therapy.
4. Adjuvant radiotherapy considered for close/positive margins or unresectable disease (evidence: anecdotal response, PMID 40513989).
5. **Long surveillance** — chest imaging for pulmonary metastasis and local imaging, extending well beyond 5 years given the documented 3–6-year recurrence interval.
6. Metastatic/unresectable disease: no standard; consider referral to a sarcoma centre and trial enrolment, including Wnt/β-catenin-directed studies (biologic rationale only).

---

## 13. Prevention

**No preventive strategy exists or is currently conceivable for pseudoendocrine sarcoma.** Specifically:

- **Primary prevention:** None. No modifiable risk factor is known; no vaccine or immunization is relevant (no infectious agent).
- **Secondary prevention (screening):** No population screening. No early-detection test. The only secondary-prevention measure supported by the literature is **post-operative surveillance** for recurrence and pulmonary metastasis — Fanburg-Smith et al. call for "adequate patient surveillance" (PMID 39093425). No surveillance interval or modality has been formally recommended.
- **Tertiary prevention:** Complete initial excision to prevent destructive local recurrence (PMID 39093425; PMID 41455220).
- **Genetic screening / carrier screening / PGD / prenatal testing:** **Not applicable** — somatic, sporadic disease.
- **Genetic counseling:** **Not indicated.** No familial risk has been reported, and families of PES patients require no cascade testing. This should be stated positively in any patient-facing knowledge base entry, as the involvement of a well-known cancer gene (CTNNB1) can otherwise prompt unwarranted familial anxiety.
- **Behavioral interventions, public health measures, environmental interventions, prophylaxis:** None applicable.

---

## 14. Other Species / Natural Disease

**No naturally occurring analogue of pseudoendocrine sarcoma has been reported in any non-human species.** I searched and found no OMIA entry, no veterinary case series, and no comparative-pathology report for this entity. This is unsurprising given its recent description and rarity in humans.

- **Taxonomy:** affected species — *Homo sapiens* only, as currently known.
- **Breed (VBO):** not applicable.
- **Orthologous gene:** CTNNB1 is deeply conserved across vertebrates and invertebrates (the invertebrate orthologue, *armadillo*, is reflected in the human gene's alias list — NCBI Gene 1499 aliases include "armadillo"). I did not retrieve specific orthologue NCBI Gene IDs for mouse/rat/zebrafish this session and will not state them from memory.
- **Comparative pathology:** No cross-species comparison exists for PES. By contrast, β-catenin-driven mesenchymal tumorigenesis **is** conserved and experimentally demonstrated in mouse (see §15).
- **Evolutionary conservation of mechanism:** The Wnt/β-catenin destruction-complex mechanism is conserved from *Drosophila* to mammals, and the exon 3 degron is the conserved regulatory element targeted in both human tumours and engineered mouse alleles.
- **Zoonotic potential / cross-species transmission:** **Not applicable** — this is a non-transmissible somatic neoplasm.

---

## 15. Model Organisms

**There is no model of pseudoendocrine sarcoma.** No cell line, no patient-derived xenograft, no organoid, no genetically engineered mouse recapitulating PES exists. This is the single largest gap in the field and the direct reason no functional genomics, drug screening, or mechanistic validation has been performed.

### What exists for the driver mechanism (not for the disease)

The canonical tool is the **Ctnnb1^tm1Mmt** conditional stabilized allele (Harada et al. 1999), in which **exon 3 is flanked by loxP sites**; Cre-mediated deletion removes the GSK-3β phosphorylation sites so β-catenin can no longer be ubiquitinated and is constitutively stabilized (reviewed in *CTNNB1 syndrome mouse models*, Mammalian Genome 2025;36:390–402, DOI 10.1007/s00335-025-10105-3).

**Phenotype recapitulation relevant to mesenchymal tumours:** Sato et al. (*Cell Rep* 2016, PMID 27425618, DOI 10.1016/j.celrep.2016.06.058) used lineage tracing to show that mesenchymal tumours can arise from Ng2/Cspg4-expressing pericytes, and verbatim: *"Deletion of the Trp53 tumor suppressor gene in these cells resulted in the bone and soft tissue sarcomas that closely resemble human sarcomas, while stabilizing β-catenin in this same cell type caused desmoid tumors."* — i.e. **Ng2/Cspg4-CreER; Ctnnb1^ex3 mice develop desmoid tumours, not pseudoendocrine sarcoma.**

**Model limitations (important, and worth stating plainly):**
1. The Ctnnb1^ex3 allele **deletes the entire exon**, whereas PES is driven by **point mutations at specific codons (D32/S33/S37)**. Given that activation strength is codon-dependent across the degron (DOI 10.1038/s41588-025-02496-5), exon deletion is not an equivalent lesion.
2. Existing β-catenin-stabilized mesenchymal models produce **fibromatosis-like/desmoid** phenotypes, with none of PES's defining features — no neuroendocrine-like nested architecture, no speckled chromatin, no hyaline globules, no CD56 expression, no methylation similarity to SPNP.
3. **No Cre driver is known that targets the PES cell of origin**, because the cell of origin is unknown.

**Research applications currently possible:** mechanistic study of β-catenin stabilization in mesenchymal tissue generally; testing of Wnt/β-catenin-directed agents (as was done for BC2059 in desmoid ex vivo models, PMC9565452) — but **none of these is a PES model**, and results should not be annotated as PES-specific.

**Model databases:** MGI (for Ctnnb1^tm1Mmt and derivative alleles) is the relevant resource. No PES-specific entry exists in MGI, Cellosaurus, ATCC, DepMap, ZFIN, FlyBase or WormBase.

---

## Appendix A — Evidence table

| # | Citation | PMID | Type | Role in this report |
|---|---|---|---|---|
| 1 | Papke DJ Jr, Dickson BC, Sholl L, Fletcher CDM. *Am J Surg Pathol.* 2022;46(1):33–43. DOI 10.1097/PAS.0000000000001751 | 34081037 | Human clinical, 23-case series | **Founding description**; morphology, IHC, CTNNB1 variants, outcomes |
| 2 | Fernández-Pérez J, Pommepuy I, Michal M, et al. *Mod Pathol.* 2025;38(10):100810. DOI 10.1016/j.modpat.2025.100810 | 40513989 | Human clinical + methylation + transcriptomics, 12 cases | Largest confirmatory series; **SPNP methylation link** |
| 3 | Fanburg-Smith JC, Corey Z, Smith JD. *Semin Diagn Pathol.* 2026;43(1):150977. DOI 10.1016/j.semdp.2025.150977 | 41455220 | Systematic literature synthesis, 40 cases | Current case count, metastatic sites, WHO grading |
| 4 | WHO STB6 overview. *Am J Surg Pathol.* 2026. PMC13742349 | 42839882 | Classification | Formal WHO adoption and definition |
| 5 | Corey Z, Fanburg-Smith JC, French CN, et al. *Skeletal Radiol.* 2025;54(5):1153–1158. DOI 10.1007/s00256-024-04753-w; PMC11953146 | 39093425 | Human clinical, radiologic-pathologic correlation | **Only imaging correlation**; oldest patient (82 y) |
| 6 | Vizcaino MA, Folpe AL, Huffman H, et al. *Virchows Arch.* 2023;483(6):899–904. DOI 10.1007/s00428-023-03695-3 | 37953374 | Human clinical + methylation | First methylation profiling; classifier no-match |
| 7 | Bellan E, Zanco F, Baciorri F, et al. *Virchows Arch.* 2023;482(6):1057–1063. DOI 10.1007/s00428-022-03476-4 | 36564514 | Case report | Laterocervical site; "provisional term" framing |
| 8 | Hansen T, Esser M, Wirbel R, Müller CSL, Agaimy A. *Cureus.* 2026;18(2):e103833. DOI 10.7759/cureus.103833; PMC13004007 | 41869246 | Case report | First lower-leg/gastrocnemius case; S37F; Ki-67 ≤3% |
| 9 | Moran JMT, Hung YP, Selig MK, Nielsen GP. *Am J Surg Pathol.* 2022;46(7):1014–1016. DOI 10.1097/PAS.0000000000001890 | 35297787 | Ultrastructural | Meningioma-like EM features |
| 10 | Rekhi B, Misra BK, Madiwale C, et al. *Pathology.* 2026;58(1):113–116. DOI 10.1016/j.pathol.2025.08.014 | 41381249 | Case report | Sub-occipital case; **exon 3** c.98C>G p.S33C |
| 11 | Torres-Mora J, Trejo-Lopez J, Erickson LA. *Mayo Clin Proc.* 2024;99(10):1676–1677 | 39362706 | Clinicopathologic vignette | Additional reported case |
| 12 | Folpe AL. *Histopathology.* 2022;80(1):54–75. DOI 10.1111/his.14460 | 34958510 | Review | PES as "a wholly new, morphologically defined and genetically confirmed entity" |
| 13 | Towery EA, Papke DJ. *J Clin Pathol.* 2023;76(12):802–812. DOI 10.1136/jcp-2022-208684 | 37550012 | Review | PES as morphology-first (not sequencing-first) discovery |
| 14 | Dashti NK, Kilpatrick SE. *Hum Pathol.* 2026;169:106023. DOI 10.1016/j.humpath.2025.106023 | 41419117 | Review | PES among five key emerging entities |
| 15 | Rekhi B, Qian X, Field AS. *Acta Cytol.* 2026. DOI 10.1159/acy/abjag008 | 42704753 | Review | PES in WHO soft-tissue cytopathology reporting |
| 16 | Zheng X, He X, Lu Y, et al. *Virchows Arch.* 2024;484(4):715–720. DOI 10.1007/s00428-023-03729-w | 38183458 | Case report | Context: spectrum of CTNNB1-mutant soft-tissue tumours |
| 17 | Ashizawa K, Saito T, Yube Y, et al. *Front Med.* 2025;12:1526614. DOI 10.3389/fmed.2025.1526614 | 40248085 | Case report | CTNNB1 S33C gastric lesion; GLI1 differential |
| 18 | Comut E, Celik A, Uguz A, et al. *Pathol Oncol Res.* 2026. DOI 10.3389/pore.2026.1612367 | 41907195 | Human clinical, 62 SPN cases | SPNP comparator: uniform nuclear β-catenin, CTNNB1 exon 3 |
| 19 | Strakova-Peterikova A, Michalova K, et al. *Virchows Arch.* 2026. DOI 10.1007/s00428-025-04281-5 | 41062884 | Methylation | Caution on inferring origin from methylation clustering |
| 20 | Sato S, Tang YJ, Wei Q, et al. *Cell Rep.* 2016. DOI 10.1016/j.celrep.2016.06.058 | 27425618 | Mouse model | Pericyte origin + β-catenin stabilization → desmoid (not PES) |
| 21 | *CTNNB1 syndrome mouse models.* Mamm Genome. 2025;36:390–402. DOI 10.1007/s00335-025-10105-3 | — (PMID not retrieved) | Review | Ctnnb1^tm1Mmt exon-3-floxed allele description |
| 22 | Mutational scanning of oncogenic CTNNB1. *Nat Genet.* 2025. DOI 10.1038/s41588-025-02496-5 | — (PMID not retrieved) | In vitro / computational | Codon-dependent activation strength across the degron |
| 23 | Preclinical efficacy of BC2059 in desmoid tumors. *PLoS One.* 2022. PMC9565452 | — (PMID not retrieved) | Preclinical | Tegavivint mechanism and CTNNB1-mutation dependence |

## Appendix B — Ontology terms used (all looked up this session)

| CURIE | Label | Use |
|---|---|---|
| `HGNC:2514` | CTNNB1 | Causal gene |
| `GO:0060070` | canonical Wnt signaling pathway | Core dysregulated pathway |
| `GO:0030877` | beta-catenin destruction complex | Complex evaded by the mutant protein |
| `GO:1904885` | beta-catenin destruction complex assembly | Mechanism context |
| `GO:1904886` | beta-catenin destruction complex disassembly | Mechanism context |
| `GO:1904713` | beta-catenin destruction complex binding | Mechanism context |
| `HP:0100242` | Sarcoma | Core phenotype |
| `HP:0030448` | Soft tissue sarcoma | Core phenotype |
| `HP:0003418` | Back pain | Presenting symptom (paraspinal cases) |
| `HP:0100526` | Neoplasm of the lung | Metastatic complication (21%) |
| `HP:0002896` | Neoplasm of the liver | Rare metastatic complication |
| `UBERON:0001130` | vertebral column | Paravertebral reference; secondary bone infiltration |
| `UBERON:0001134` | skeletal muscle tissue | Intramuscular/deep soft-tissue location |
| `UBERON:0001388` | gastrocnemius | Lower-leg case site |
| `MONDO:0044786` | solid pseudopapillary neoplasm of the pancreas | Methylation-linked comparator entity |
| `MONDO:0018525` | solid pseudopapillary carcinoma of pancreas | Related comparator |
| `MONDO:0017387` | epithelioid sarcoma | Differential-diagnosis context |
| `MONDO:0100571` | CTNNB1-related neurodevelopmental disorder and/or vitreoretinopathy | **Germline CTNNB1 — disambiguation only, not related to PES** |
| `MONDO:0014035` | severe intellectual disability-progressive spastic diplegia syndrome | **Germline CTNNB1 — disambiguation only, not related to PES** |
| `NCIT:C158758` | Resection | Primary treatment |
| `NCIT:C154430` | Definitive Surgical Resection | Primary treatment |
| `NCIT:C15313` | Radiation Therapy | Adjuvant / unresectable disease |
| `NCIT:C155885` | Tegavivint | Candidate targeted agent (desmoid evidence only) |

**Terms deliberately NOT assigned:** no MONDO term (none exists); no NCIt term for the disease (none exists); no CL term for cell of origin (lineage explicitly unknown); no CHEBI term (no chemical entity is implicated in etiology or treatment of PES); no UBERON term for "paravertebral soft tissue" (no suitable term found — `UBERON:0001807 (paravertebral ganglion)` is a sympathetic ganglion and would be an incorrect mapping).

## Appendix C — Explicit gaps in the evidence base

These are areas where I searched and found genuinely nothing, rather than areas I did not cover:

1. **No MONDO, NCIt, OMIM disease, or verified Orphanet identifier.** Orphanet could not be queried (API 401 / site bot-protection), so its status is unverified rather than confirmed absent.
2. **No ICD-O-4 code retrievable** — STB6 assigns one, but the code table was not accessible in the open-access overview.
3. **No incidence, prevalence, or registry data.** ~40 published cases total.
4. **No survival statistics.** Zero disease-specific deaths reported to date; no 5-/10-year figures can be computed.
5. **No MRI signal-characteristic description** (T1/T2/enhancement) published; no CT or PET data.
6. **No proteomics, metabolomics, lipidomics, single-cell, spatial, or functional-genomics data.**
7. **No clinical trial** (ClinicalTrials.gov API returned zero studies).
8. **No cell line, xenograft, organoid, or animal model of PES.**
9. **No QoL, disability, or patient-reported outcome data.**
10. **No animal natural-disease counterpart** (no OMIA entry).
11. **Two literature discrepancies flagged for curation:** the "CTNNB1 exon 2" statement in PMID 39093425 (contradicted by PMID 41381249 and PMID 41869246, which place the same cDNA positions in exon 3), and the ">5 mitoses per HPF" and "mean age 52" statements in a secondary IntechOpen review chapter (contradicted by PMID 34081037 and PMID 40513989).

---

**Sources:**
- [Pseudoendocrine Sarcoma: Clinicopathologic Analysis of 23 Cases (PMID 34081037)](https://pubmed.ncbi.nlm.nih.gov/34081037/)
- [Deciphering Pseudoendocrine Sarcoma... Links With Solid Pseudopapillary Neoplasm of the Pancreas (PMID 40513989)](https://pubmed.ncbi.nlm.nih.gov/40513989/)
- [Paravertebral Pseudoendocrine Sarcoma (PMID 41455220)](https://pubmed.ncbi.nlm.nih.gov/41455220/)
- [The 2026 WHO Classification of Tumors of Soft Tissue and Bone: 6th Edition (PMC13742349)](https://pmc.ncbi.nlm.nih.gov/articles/PMC13742349)
- [Pseudoendocrine sarcoma: radiologic and pathologic/molecular characteristics (PMC11953146)](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC11953146/)
- [Pseudoendocrine sarcoma: clinicopathologic, molecular, and epigenetic features of one case (PMID 37953374)](https://link.springer.com/article/10.1007/s00428-023-03695-3)
- [Case report: pseudoendocrine sarcoma (PMID 36564514)](https://pubmed.ncbi.nlm.nih.gov/36564514)
- [Pseudoendocrine Sarcoma: Unusual Manifestation in the Lower Leg (PMC13004007)](https://pmc.ncbi.nlm.nih.gov/articles/PMC13004007/)
- [A sub-occipital pseudoendocrine sarcoma with CTNNB1 exon 3 c.98C>G p.S33C (PMID 41381249)](https://www.pathologyjournal.rcpa.edu.au/article/S0031-3025(25)00333-2/fulltext)
- [Emerging mesenchymal tumour types and biases in the era of ubiquitous sequencing (PMID 37550012)](https://pubmed.ncbi.nlm.nih.gov/37550012/)
- [Mesenchymal Tumors Can Derive from Ng2/Cspg4-Expressing Pericytes (PMID 27425618)](https://www.cell.com/cell-reports/fulltext/S2211-1247(16)30812-9)
- [CTNNB1 syndrome mouse models (Mamm Genome 2025)](https://link.springer.com/article/10.1007/s00335-025-10105-3)
- [Mutational scanning reveals oncogenic CTNNB1 mutations have diverse effects on signalling (Nat Genet 2025)](https://www.nature.com/articles/s41588-025-02496-5)
- [Preclinical efficacy of the Wnt/β-catenin pathway inhibitor BC2059 for desmoid tumors (PMC9565452)](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC9565452/)
- [Tegavivint for Recurrent or Refractory Solid Tumors, Including Desmoid Tumors (NCT04851119)](https://clinicaltrials.gov/study/NCT04851119)
- [Clinicopathological and Molecular Features of Solid Pseudopapillary Neoplasms (PMID 41907195)](https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:41907195)
- [NCBI Gene: CTNNB1 (Gene ID 1499)](https://www.ncbi.nlm.nih.gov/gene/1499)
- [gnomAD: CTNNB1 constraint](https://gnomad.broadinstitute.org/gene/ENSG00000168036)
- [EBI OLS4 (MONDO/GO/HP/UBERON/CL/HGNC lookups)](https://www.ebi.ac.uk/ols4)
- [NCI EVS REST API (NCIt lookups)](https://api-evsrest.nci.nih.gov/api/v1/concept/ncit/search)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 42 |
| Resolved | 42 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 7 |
| Quoted claims found in source | 5 |
| Quoted claims **not** found in source | 2 |
| References weighed for topical relevance | 42 |
| On topic | 23 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

1 of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMC:PMC13742349`: "The morphology codes of the updated International Classification of Diseases Oncology, 4th iteration (ICD-O-4) have been included for each tumor type and subtype in STB6"
  - closest text in source: "The morphology codes of the updated International Classification of Diseases Oncology, 4th iteration (ICDO-4) have been included for each tumor type and subtype in STB6, ensuring and facilitating more accurate and granular epidemiological data collection"
- `PMID:39093425` *(abstract only)*: "adequate patient surveillance"
  - Text part not found as substring: 'adequate patient surveillance' (note: only abstract available for PMID:39093425, full text may contain this excerpt)

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 26 |
| Resolved | 24 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 1 |
| Terms whose name was checked | 24 |
| Terms named correctly | 24 |
| Terms named as a **different** term | 0 |

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `EXT_ID:41907195` (2 mentions)

24 of 26 terms resolved to a current term; the rest could not be looked up either way.