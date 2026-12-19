---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-11T03:25:16.620361'
end_time: '2026-12-11T03:29:47.012715'
duration_seconds: 270.39
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Visceral Heterotaxy 5
  mondo_id: MONDO:0700112
  category: Mendelian
  causal_genes: NODAL
  omim_id: OMIM:270100
  synonyms: HTX5; NODAL visceral heterotaxy; SIV; situs inversus viscerum; visceral
    heterotaxy caused by mutation in NODAL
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
  web_search_requests: 9
  num_turns: 17
  total_cost_usd: 0.8998972849999999
  session_id: c53c1836-91d7-4166-90b9-5e3bec74b229
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 101
  retrieval_calls: 99
  assistant_text_blocks: 4
citation_count: 28
reference_validation:
  total_references: 16
  verified: 6
  not_found: 0
  unverifiable: 10
  confabulation_rate: 0.0
  quotes_checked: 6
  quotes_valid: 4
  quotes_unsupported: 2
  unsupported_quote_references:
  - PMID:19064609
  quotes_not_checkable: 2
  relevance_assessed: 6
  on_topic: 4
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 56
  verified: 55
  not_found: 0
  obsolete: 0
  unverifiable: 0
  confabulation_rate: 0.0
  labels_checked: 49
  labels_matching: 44
  labels_variant: 5
  not_configured: 1
  not_configured_terms:
  - OMIM:270100
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Visceral Heterotaxy 5
- **MONDO ID:** MONDO:0700112 (if available)
- **Causal gene(s):** NODAL
- **OMIM:** OMIM:270100
- **Synonyms:** HTX5; NODAL visceral heterotaxy; SIV; situs inversus viscerum; visceral heterotaxy caused by mutation in NODAL
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Visceral Heterotaxy 5** covering all of the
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

Two of the Europe PMC calls returned HTTP 503, which is retryable once, so I am retrying them now.

Only one of the four alternative URLs returned content. Here is where each one stands.

**A. Europe PMC, five-PMID lookup:** HTTP 503 from the server on the first try and again on the single retry. No records were retrieved, so I have no PMID, title, journal, year, or abstract for 19064609, 38570875, 9354794, 18538293, or 20833027. The original PubMed pages for 19064609 and 38570875 also returned a browser-check interstitial rather than article content.

**B. Europe PMC, NODAL keyword search:** HTTP 503 on the first try and again on the retry. No hits were listed.

**C. EBI OLS4, MONDO search (https://www.ebi.ac.uk/ols4/api/search?q=visceral%20heterotaxy%205&ontology=mondo):** HTTP 200, JSON, one hit (numFound 1):
- MONDO ID: MONDO:0700112 (IRI http://purl.obolibrary.org/obo/MONDO_0700112)
- Label: "heterotaxy, visceral, 5, autosomal"
- Description: "Any visceral hetetotaxy in which the cause of the disease is a mutation in the NODAL gene." (verbatim, including the source's spelling "hetetotaxy")
- Exact synonyms: "HTX5", "NODAL visceral heterotaxy", "SIV", "situs inversus viscerum", "visceral heterotaxy caused by mutation in NODAL"
- The facet counts show the same term is also indexed in MedGen, among other ontologies.

**D. HGNC REST, NODAL (https://rest.genenames.org/fetch/symbol/NODAL):** failed with "proxy refused the connection." This is a proxy rejection, so I did not retry. HGNC ID, location, Entrez ID, and OMIM ID are not retrieved.

**Still not retrieved from earlier tasks:** MedGen 501198, OMIM 270100, OMIM 601265, and the PubMed abstracts for 19064609 and 38570875 (the last two are only accessible through the Europe PMC route in A, which is currently returning 503). I did not fill these from memory.

Final URLs read: https://www.ebi.ac.uk/ols4/api/search?q=visceral%20heterotaxy%205&ontology=mondo

Status: the MONDO term is confirmed. Next I'm getting the main papers through PMC and looking up the ontology terms.

**Research report: Visceral Heterotaxy 5 (HTX5; MONDO:0700112; OMIM:270100; causal gene *NODAL*)**

**How I scoped this and what I could not reach.** This report covers the disease identified by MONDO:0700112 and OMIM:270100. Its causal gene is ***NODAL*** (hgnc:7865 (NODAL)), on chromosome 10q22. It does not cover the other numbered heterotaxy entries, such as HTX1/*ZIC3*. During this run the proxy refused or blocked OMIM, MedGen, PubMed article pages, PMC full text, Europe PMC and NCBI Gene. As a result:
- Claims below come from web-search abstracts and snippets, EBI OLS4 ontology lookups, and database landing pages.
- Exact abstract quotes are limited to the text those searches returned.
- PMIDs are given only where a retrieved URL showed them. Other references are cited by URL or DOI.
- Sections with no retrievable evidence say so.

---

## 1. Disease information

**Overview.** HTX5 is a form of visceral heterotaxy, a disorder of left–right body patterning. In heterotaxy, "visceral organs, including the heart, lungs, liver, spleen, and stomach" are placed in a randomized arrangement ([MedlinePlus](https://medlineplus.gov/genetics/condition/heterotaxy-syndrome)).
- MONDO defines MONDO:0700112 (heterotaxy, visceral, 5, autosomal) as: "Any visceral hetetotaxy [sic] in which the cause of the disease is a mutation in the NODAL gene" ([EBI OLS4](https://www.ebi.ac.uk/ols4/api/search?q=visceral%20heterotaxy%205&ontology=mondo)).
- One aggregated resource describes HTX5 as visceral heterotaxy "with complete right-to-left reversal of the position of the major thoracic and abdominal organs, caused by a heterozygous NODAL mutation" ([DrugMAP disease page](https://drugmap.idrblab.net/data/disease/details/DIS3D4CH)). The human mutation studies (Section 4) show a broader range: situs inversus, situs ambiguus, and isolated looping heart defects.

**Identifiers**

| Resource | Identifier / status |
|---|---|
| MONDO | MONDO:0700112 (heterotaxy, visceral, 5, autosomal) |
| OMIM | 270100 (HTX5), confirmed via [MGI disease page](https://informatics.jax.org/disease/270100) and [LOVD disease #02072](https://databases.lovd.nl/shared/diseases/02072) |
| MedGen | 501198 ([MedGen](https://https.ncbi.nlm.nih.gov/medgen/501198)); page content not retrievable |
| KEGG Disease | H00632 Heterotaxy, which lists NODAL for HTX5 ([KEGG](https://www.kegg.jp/entry/H00632)) |
| Orphanet / ICD-10 / ICD-11 / MeSH | Not retrieved this session. Heterotaxy in general is indexed in these resources, but I could not confirm the codes. |

**Synonyms** (exact MONDO synonyms, from OLS4): HTX5; NODAL visceral heterotaxy; SIV; situs inversus viscerum; visceral heterotaxy caused by mutation in NODAL. LOVD's label is "heterotaxy, visceral, autosomal, type 5 (HTX-5, situs inversus/situs ambiguus)".

**Source of the information.** Everything here comes from aggregated disease-level resources (OMIM, MONDO, KEGG, PanelApp) and from case series and cohort studies of patients. None comes from EHR-derived data.

---

## 2. Etiology

**Causal factors**
- The cause is germline heterozygous rare variants in *NODAL*: missense, in-frame indel, splice-site, nonsense and structural variants.
- These variants reduce NODAL–SMAD signalling during embryonic left–right patterning.
- Mohapatra et al. (2009) studied a cohort with "either classic heterotaxy or looping CVM [cardiovascular malformation]" (n = 269). They found "four different missense variants, one in-frame insertion/deletion and two conserved splice site variants in 14 unrelated subjects" (Hum Mol Genet 2009;18:861–871; PMID 19064609; [PMC2722226](https://pmc.ncbi.nlm.nih.gov/articles/PMC2722226)).
- Dardas et al. (2024) re-analysed 321 proband-only exomes. They report: "missense, nonsense, splice site, indels, and/or structural variants of NODAL were identified as potential causes of heterotaxy and other laterality defects in 33 CHD cases" (Genome Med 2024; PMID 38570875; [PMC10988827](https://pmc.ncbi.nlm.nih.gov/articles/PMC10988827/); DOI 10.1186/s13073-024-01312-9).

**Genetic risk factors**
- *NODAL* c.778G>A (p.Gly260Arg) is a recurrent, low-penetrance risk allele. It was found in 17 people with congenital heart disease (CHD), 16 of the 17 with known Hispanic ancestry. Dardas et al. propose reclassifying it from a variant of uncertain significance (VUS) to likely pathogenic (PMID 38570875).
- Hypomorphic NODAL alleles have a cumulative effect. Roessler et al. reported "significant reductions in the biological activity of NODAL alleles … among patients with congenital heart defects (CHD), laterality anomalies, and only rarely holoprosencephaly". They also found reduced-activity alleles among common population variants ([PMC2774839](https://pmc.ncbi.nlm.nih.gov/articles/PMC2774839); likely PMID 19553149 ([index](https://pubmed.ncbi.nlm.nih.gov/19553149/)), which I could not verify directly).
- Heterotaxy overall involves "reduced penetrance, variable expression, and gene–environment interactions" and is linked to at least 20 genes ([PMC7859150](https://pmc.ncbi.nlm.nih.gov/articles/PMC7859150); [Nature review](https://www.nature.com/articles/5201506)). Variants in other Nodal-pathway genes (e.g., CFC1, LEFTY, ACVR2B) may modify NODAL alleles. This is biologically plausible, but I retrieved no NODAL-specific digenic data this session.

**Environmental risk factors (heterotaxy in general, not NODAL-specific)**
- Pregestational maternal diabetes, from the US National Birth Defects Prevention Study (NBDPS) 1997–2011 ([PMC10582790, Table 3](https://pmc.ncbi.nlm.nih.gov/articles/PMC10582790/table/T3)):

| Maternal exposure | Odds ratio for heterotaxy (95% CI) | Exposed cases |
|---|---|---|
| Type 1 diabetes | 13.5 (5.7–29.3) | 9 |
| Type 2 diabetes | 11.8 (5.4–24.1) | 11 |

**Protective factors.** No protective genetic or environmental factors have been reported for HTX5.

**Gene–environment interaction.** No data specific to NODAL. The diabetes association and the dosage model (Section 6) suggest, as a hypothesis only, that environmental insults could push a borderline NODAL dosage below threshold. This is unproven.

---

## 3. Phenotypes

HTX5 is congenital (HP:0003577 (Congenital onset)), and its severity varies widely (HP:0003828 (Variable expressivity)).

| Phenotype | HPO term | Notes / frequency |
|---|---|---|
| Heterotaxy (situs ambiguus) | HP:0030853 (Heterotaxy) | Core feature. Mohapatra 2009 found it in severe laterality cases. |
| Situs inversus totalis | HP:0001696 (Situs inversus totalis) | Named in the synonym "situs inversus viscerum" and in the LOVD label. |
| Dextrocardia | HP:0001651 (Dextrocardia) | Common in heterotaxy. Frequency in HTX5 not retrieved. |
| Transposition of the great arteries | HP:0001669 (Transposition of the great arteries) | Dardas 2024 describes "a continuum of laterality defects from simple D-transposition of the great arteries to heterotaxy". |
| Pulmonary atresia | HP:0004935 (Pulmonary artery atresia) | NODAL carriers had "a significantly higher occurrence of pulmonary valve atresia (P = 0.001)" than non-carriers (PMID 19064609). |
| Double outlet right ventricle | HP:0001719 (Double outlet right ventricle) | Typical heterotaxy CHD. HTX5-specific counts not retrieved. |
| Atrioventricular canal defect | HP:0006695 (Atrioventricular canal defect) | Same as above. |
| Anomalous pulmonary venous return | HP:0010772 (Anomalous pulmonary venous return) | Same as above. |
| Atrial / ventricular septal defects | HP:0001631 (Atrial septal defect), HP:0001629 (Ventricular septal defect) | Same as above. |
| Right / left isomerism | HP:0011536 (Right atrial isomerism), HP:0031854 (Left Isomerism) | Right isomerism is seen in the mouse *Nodal* hypomorph (Section 15). |
| Asplenia / polysplenia | HP:0001746 (Asplenia), HP:0001748 (Polysplenia) | Splenic anomalies of heterotaxy. |
| Interrupted IVC with azygos continuation | HP:0011671 (Interrupted inferior vena cava with azygous continuation) | Typical of left isomerism. |
| Persistent left superior vena cava | HP:0005301 (Persistent left superior vena cava) | Typical heterotaxy feature. |
| Intestinal malrotation | HP:0002566 (Intestinal malrotation) | Abdominal heterotaxy feature. |
| Biliary atresia | HP:0005912 (Biliary atresia) | Rarely seen with polysplenia/heterotaxy. Not documented for NODAL in this session. |
| Holoprosencephaly | HP:0001360 (Holoprosencephaly) | Rare in NODAL-variant carriers ("only rarely holoprosencephaly", PMC2774839). |

- **Frequencies.** CHD is present in about 95% of heterotaxy cases overall ([PMC10698510](https://pmc.ncbi.nlm.nih.gov/articles/PMC10698510/)). I could not retrieve per-feature frequencies for NODAL-positive patients.
- **Course.** These features are structural and present from birth. Severity depends on the cardiac lesion.
- **Quality of life.** Effects come through cyanotic CHD, repeated surgery, and the infection risk of asplenia. No HTX5-specific EQ-5D or SF-36 data exist.

---

## 4. Genetic / molecular information

**Causal gene.** *NODAL* (hgnc:7865 (NODAL); OMIM gene 601265, whose content was not retrievable). NODAL is a secreted TGF-β superfamily ligand.

**Reported variants**

| Variant | Type | Evidence | Classification |
|---|---|---|---|
| c.778G>A (p.Gly260Arg) | Missense | 17 CHD individuals, 16/17 Hispanic. Reported in both Mohapatra 2009 and Dardas 2024. | VUS, proposed likely pathogenic (Dardas 2024) |
| Four missense variants | Missense | Reduced Cripto-dependent reporter activation (Mohapatra 2009) | Functionally hypomorphic |
| One in-frame insertion/deletion | Indel | Mohapatra 2009 | — |
| Two conserved splice-site variants | Splice | Mohapatra 2009 | — |
| Nonsense and structural variants | LoF / SV | Dardas 2024, 33 cases total | — |

- Individual HGVS names other than p.G260R could not be retrieved because the full text was inaccessible.
- **Functional consequence.** The variants cause loss of function or hypomorphism. "The missense variant forms of NODAL showed significant impairment of signaling, measured by decreased Cripto (TDGF-1) co-receptor-mediated activation of artificial reporters" (PMID 19064609).
- **Model.** Dardas et al. propose an "allele-specific gene dosage model" (PMID 38570875).
- **Origin.** Germline.
- **Allele frequency.** The gnomAD frequency of p.G260R was not retrieved. Its enrichment in Hispanic individuals suggests a population-specific allele.
- **Gene–disease validity.** Curation is mixed:
  - Genomics England PanelApp (Laterality disorders and isomerism): MODERATE ([link](https://panelapp.genomicsengland.co.uk/panels/549/gene/NODAL)).
  - PanelApp Australia: initially red, later amber ([link](https://panelapp-aus.org/panels/108/gene/NODAL/)).
  - ClinGen curation status: not retrieved.

**Modifier genes, epigenetics, chromosomal abnormalities**
- Modifiers: see Section 2. Nothing specific was retrieved.
- Epigenetics: no data.
- Structural variants of NODAL are included in Dardas 2024. No recurrent CNV has been described.

---

## 5. Environmental information

- No specific toxin or lifestyle cause is established for HTX5.
- Pregestational maternal diabetes is associated with heterotaxy in general (Section 2).
- Not applicable: infectious agents.

---

## 6. Mechanism and pathophysiology

**Causal chain**
1. A germline heterozygous hypomorphic or loss-of-function variant in *NODAL* reduces the amount or activity of NODAL ligand. This is shown in vitro (PMID 19064609; PMC2774839).
2. Reduced NODAL activity leads to weaker activation of the ACVR/ALK4/7 receptors with the Cripto (TDGF1) co-receptor, and so to less phosphorylation of SMAD2/3. The reduced Cripto-dependent reporter activation is demonstrated; the SMAD step is inferred from the pathway.
3. At the node, cilia-driven leftward flow normally starts left-sided Nodal, which then spreads to the left lateral plate mesoderm. Insufficient NODAL leads to failure to start or sustain this left-sided expression. Mice lacking Nodal in the node "fail to initiate molecular asymmetry in the left lateral plate mesoderm" (Brennan et al. 2002, [Genes Dev 16:2339](https://genesdev.cshlp.org/content/16/18/2339)).
4. Without left-sided Nodal, the left-side programme fails: loss of the Nodal autoregulatory loop and its downstream LEFTY/PITX2 targets. This step is inferred from model organisms. Collignon et al. 1996 links asymmetric nodal expression to the direction of turning (Nature, [DOI 10.1038/381155a0](https://dx.doi.org/10.1038/381155a0)).
5. Organ asymmetry is then randomized or lost, and the result branches:
   - **(a) Heart.** Abnormal jogging and looping leads to transposition, double outlet right ventricle, atrioventricular canal defects and pulmonary atresia. In zebrafish, knocking down the Nodal homologue *southpaw* causes "a severe disruption of early (cardiac jogging) and late (cardiac looping) aspects of cardiac left-right asymmetry" (Long et al. 2003, Development 130:2303; [ZFIN](https://crick.zfin.org/ZDB-PUB-030425-22)).
   - **(b) Thoracic and abdominal organs.** The result is situs inversus or situs ambiguus with isomerism, asplenia or polysplenia, and malrotation.
   - **(c) Rarely, forebrain.** Reduced NODAL also impairs anterior midline (prechordal) patterning, which leads to holoprosencephaly (PMC2774839).
6. Clinical disease then follows: cyanosis, heart failure and surgical morbidity from CHD, and infection risk from asplenia. This step is clinical inference.

**Dosage.** The authors conclude: "imbalance in dosage-sensitive NODAL signaling is a final common pathway for heterotaxy and related CVM" (PMID 19064609). The allele-specific dosage model (Dardas 2024) explains incomplete penetrance and the range from isolated d-TGA to full heterotaxy.

**Ontology terms**
- GO: GO:0038092 (nodal signaling pathway); GO:0032924 (activin receptor signaling pathway); GO:0007179 (transforming growth factor beta receptor signaling pathway); GO:0007368 (determination of left/right symmetry); GO:0070986 (left/right axis specification); GO:0001947 (heart looping); GO:0003341 (cilium movement, upstream nodal-flow step); GO:0005125 (cytokine activity, molecular function of NODAL).
- CL: CL:0011010 (lateral mesodermal cell); CL:0000222 (mesodermal cell); CL:0000064 (ciliated cell, node pit cells); CL:0000746 (cardiac muscle cell, downstream morphogenesis).
- Not applicable or no data: metabolic, immune and tissue-damage mechanisms in the primary lesion, and omics, single-cell or CRISPR-screen data in patients.

---

## 7. Anatomical structures affected

- **Primary structures**
  - UBERON:0000948 (heart)
  - UBERON:0013768 (great vessel of heart)
  - UBERON:0002048 (lung)
  - UBERON:0002107 (liver)
  - UBERON:0002106 (spleen)
  - UBERON:0000945 (stomach)
  - UBERON:0000160 (intestine)
- **Embryonic structures**
  - UBERON:0003062 (primitive knot), which is the node
  - UBERON:0003081 (lateral plate mesoderm); no UBERON term exists for the left side specifically
- **Body systems:** cardiovascular, respiratory (lung isomerism), digestive and hepatobiliary, immune (spleen), and rarely the central nervous system (holoprosencephaly).
- **Subcellular:** NODAL is a secreted ligand acting in the extracellular region. A GO:CC term was not confirmed in my lookups.
- **Lateralization:** the defining feature is abnormal left–right asymmetry, either mirror-image reversal or isomerism.

---

## 8. Temporal development

- **Onset:** congenital. The defect arises at the left–right patterning stage of early somitogenesis (embryonic).
- **Detection:** usually by prenatal ultrasound or fetal echocardiography, or at birth because of cyanosis or a murmur.
- **Course:** the anatomy is static. Morbidity accumulates through cardiac physiology, operations and infections.
- **Critical period:** embryonic left–right axis specification, which in mouse coincides with Nodal expression in the left lateral plate mesoderm at early-somite stages ([PMC2678897](https://pmc.ncbi.nlm.nih.gov/articles/PMC2678897)). No intervention exists in that window.
- **Remission:** not applicable.

---

## 9. Inheritance and population

- **Inheritance:** autosomal dominant (HP:0000006 (Autosomal dominant inheritance)) with incomplete penetrance (HP:0003829 (Typified by incomplete penetrance)) and variable expressivity (HP:0003828 (Variable expressivity)).
  - The aggregated resource above describes HTX5 as caused by a heterozygous *NODAL* mutation, with NODAL as the only associated gene.
  - The synonym "situs inversus viscerum" goes back to older OMIM history. I could not access the original OMIM text on autosomal recessive families.
- **Familial cases:** Dardas 2024 frames the variants as a cause of *sporadic* laterality defects ("further support a role for rare deleterious variants in NODAL as a cause for sporadic human laterality defects").
- **Founder effect:** p.G260R is enriched in Hispanic individuals (16/17 carriers).
- **Not reported:** anticipation, germline mosaicism and carrier frequency.
- **Epidemiology (heterotaxy overall)**

| Measure | Value | Source |
|---|---|---|
| Prevalence | About 1 in 10,000 people | [MedlinePlus](https://medlineplus.gov/genetics/condition/heterotaxy-syndrome) |
| Share of congenital cardiac anomalies | About 3% | [Nature review](https://www.nature.com/articles/5201506) |
| NBDPS 1998–2007 | 517 nonsyndromic laterality cases (378 heterotaxy); birth prevalence 1.1 per 10,000 live births | [CDC Stacks 31586](https://stacks.cdc.gov/view/cdc/31586) |
| NODAL-attributable share | 14/269 (≈5%) of heterotaxy/looping-CVM probands in Mohapatra 2009; 33/321 (≈10%) of laterality-CHD exomes in Dardas 2024 | Discovery cohorts, not population estimates |

- **Sex ratio:** not retrieved for HTX5.

---

## 10. Diagnostics

- **Imaging**
  - Fetal and postnatal echocardiography: NCIT:C16525 (Echocardiography Test).
  - Abdominal ultrasound, CT or MRI to assess situs, spleen, IVC and bowel rotation.
- **Laboratory:** a peripheral smear (Howell–Jolly bodies) for functional asplenia. This is standard practice and was not sourced this session.
- **Genetic testing**
  - Multigene laterality/heterotaxy panels that include NODAL (e.g., the Genomics England "Laterality disorders and isomerism" panel), or exome or genome sequencing. Exome reanalysis yielded NODAL diagnoses in about 10% of a laterality-CHD cohort (PMID 38570875).
  - Chromosomal microarray or exome CNV calling can detect structural variants.
  - Interpreting a NODAL variant needs care because of incomplete penetrance and low-penetrance alleles such as p.G260R.
- **Differential diagnosis**
  - Other genetic heterotaxies: HTX1/*ZIC3*, *CFC1*, *ACVR2B*, *LEFTY2*, *PKD1L1* and others.
  - Primary ciliary dyskinesia: situs inversus plus bronchiectasis (HP:0002110 (Bronchiectasis)) and abnormal ciliary function.
  - Diabetic embryopathy.
  - Chromosomal syndromes.
- **Screening:** there is no newborn or carrier screening.

---

## 11. Outcome and prognosis

- There are no outcome data specific to HTX5.
- In heterotaxy overall, "severe morbidity and mortality" are mainly due to CHD, which is present in about 95% of cases ([PMC10698510](https://pmc.ncbi.nlm.nih.gov/articles/PMC10698510/)).
- **Western Australian cohort, 2003–2022:**
  - Right atrial isomerism was linked to higher mortality and earlier surgery.
  - Left isomerism was linked to less morbidity and mortality ([PMC11658138](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC11658138/)).
  - Postoperative in-hospital mortality was 13% ([PMC7859150](https://pmc.ncbi.nlm.nih.gov/articles/PMC7859150)).
- **Prognostic factors:** type of isomerism, single-ventricle physiology and pulmonary atresia. Pulmonary atresia is enriched in NODAL carriers.
- **Complications:** sepsis with asplenia, arrhythmias, and midgut volvulus with malrotation. These are general heterotaxy knowledge; I did not retrieve specific citations this session.

---

## 12. Treatment

There is no disease-specific or gene-directed therapy. Management targets the anatomy.

- **Surgery and interventions**
  - Biventricular repair or staged single-ventricle palliation. The Fontan procedure has no NCIT term in my lookup. General cardiac surgery is NCIT:C157806 (Cardiac Surgery), seen in the lookup list but not as an exact match.
  - Heart transplantation (NCIT:C15246 (Heart Transplantation)) for failed palliation.
  - Ladd procedure for malrotation (NCIT:C168307 (Ladd Procedure)).
- **Supportive care**
  - Antibiotic prophylaxis for asplenia (NCIT:C51993 (Antibiotic Prophylaxis)).
  - Pneumococcal vaccination (e.g., NCIT:C97121 (Pneumococcal 13-valent Conjugate Vaccine)).
- **Other:** no pharmacogenomic issues, gene, cell or RNA therapies, or clinical trials specific to NODAL were found. Treatment response data specific to HTX5 were not found.

---

## 13. Prevention

- **Primary prevention:** no established measure. Good glycaemic control before pregnancy in diabetic mothers is reasonable given the NBDPS odds ratios of 11.8–13.5, but there is no NODAL-specific evidence.
- **Secondary prevention:** prenatal ultrasound and fetal echocardiography. Prenatal or preimplantation testing is possible once a familial NODAL variant is known, but incomplete penetrance makes counselling difficult.
- **Tertiary prevention:** management of asplenia (vaccines, prophylaxis), arrhythmia surveillance, and assessment for malrotation.
- **Genetic counselling:**
  - Recurrence risk is up to 50% for a heterozygous parent.
  - The phenotype may range from none to isolated d-TGA to full heterotaxy.

---

## 14. Other species and natural disease

- There is no OMIA entry for naturally occurring NODAL-related disease in animals that I could retrieve.
- Nodal-dependent left-sided signalling in the lateral plate mesoderm is conserved across vertebrates: NCBITaxon:10090 (Mus musculus), NCBITaxon:7955 (Danio rerio; *southpaw*, *ndr1*, *ndr2*) and NCBITaxon:8355 (Xenopus laevis).
- Ortholog Gene IDs could not be retrieved because NCBI was blocked.
- Zoonotic potential: not applicable.

---

## 15. Model organisms

| Model | Phenotype | Source |
|---|---|---|
| Mouse *Nodal* null | Gastrulation failure, so not usable for left–right study | [PMC2678897](https://pmc.ncbi.nlm.nih.gov/articles/PMC2678897) |
| Mouse hypomorph *Nodal^fl1*/null | Survives past gastrulation. "Analysis of the least severe class of mutants verified the critical role Nodal signaling plays in patterning the LR body axis." | [PMC2678897](https://pmc.ncbi.nlm.nih.gov/articles/PMC2678897) |
| Mouse *Nodal^neo* hypomorph | Left–right defects including right isomerism | Search-retrieved summary ([PMC187443](https://pmc.ncbi.nlm.nih.gov/articles/PMC187443)) |
| Mouse node-specific *Nodal* deletion | Fails to start asymmetry in the left lateral plate mesoderm; multiple left–right defects | Brennan 2002 ([Genes Dev](https://genesdev.cshlp.org/content/16/18/2339)) |
| Zebrafish *southpaw* morphants and mutants | Disrupted heart jogging and looping. Mutants show no asymmetric looping, "similar to mouse Nodal mutants". | Long 2003; [PMC6307886](https://pmc.ncbi.nlm.nih.gov/articles/PMC6307886) |
| Cell-based assays | Cripto-dependent luciferase reporters measure the activity of patient alleles | PMID 19064609; PMC2774839 |

- **How well they match the human disease:** the hypomorphs reproduce isomerism and CHD well.
- **Limitations:** complete loss is embryonic-lethal, unlike heterozygous human carriers. Zebrafish have three Nodal paralogs. No heterozygous knock-in of a human variant such as p.G260R was found.
- **Resources:** MGI and ZFIN (MGI lists OMIM:270100 on [its disease page](https://informatics.jax.org/disease/270100)).

---

### Key references
- Mohapatra B et al. Hum Mol Genet 2009;18:861–871. PMID 19064609. https://pmc.ncbi.nlm.nih.gov/articles/PMC2722226
- Dardas Z et al. Genome Med 2024. PMID 38570875. https://pmc.ncbi.nlm.nih.gov/articles/PMC10988827/
- Commentary on the 2024 study, Genome Med 2024. https://pmc.ncbi.nlm.nih.gov/articles/11323548 (DOI 10.1186/s13073-024-01375-8)
- Roessler E et al. NODAL cumulative ligand activity, probably PMID 19553149 (could not verify). https://pmc.ncbi.nlm.nih.gov/articles/PMC2774839
- Brennan J et al. Genes Dev 2002;16:2339. https://genesdev.cshlp.org/content/16/18/2339
- Collignon J et al. Nature 1996. https://dx.doi.org/10.1038/381155a0
- Long S et al. Development 2003;130:2303–2316. https://crick.zfin.org/ZDB-PUB-030425-22
- Mouse *Nodal* hypomorph study. https://pmc.ncbi.nlm.nih.gov/articles/PMC2678897
- Zebrafish *southpaw* mutant analysis, Development 2018. https://pmc.ncbi.nlm.nih.gov/articles/PMC6307886
- Heterotaxy genetics review. https://pmc.ncbi.nlm.nih.gov/articles/PMC10698510/
- Heterotaxy review (Nature). https://www.nature.com/articles/5201506
- Heterotaxy cohort and genetics. https://pmc.ncbi.nlm.nih.gov/articles/PMC7859150
- Western Australia heterotaxy cohort. https://www.ncbi.nlm.nih.gov/pmc/articles/PMC11658138/
- NBDPS laterality defects. https://stacks.cdc.gov/view/cdc/31586
- NBDPS pregestational diabetes. https://pmc.ncbi.nlm.nih.gov/articles/PMC10582790/table/T3
- MedlinePlus, heterotaxy syndrome. https://medlineplus.gov/genetics/condition/heterotaxy-syndrome
- KEGG H00632. https://www.kegg.jp/entry/H00632
- PanelApp (Genomics England). https://panelapp.genomicsengland.co.uk/panels/549/gene/NODAL
- PanelApp Australia. https://panelapp-aus.org/panels/108/gene/NODAL/
- LOVD disease #02072. https://databases.lovd.nl/shared/diseases/02072
- MGI disease page. https://informatics.jax.org/disease/270100
- DrugMAP disease page. https://drugmap.idrblab.net/data/disease/details/DIS3D4CH

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 16 |
| Resolved | 6 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 10 |
| Quoted claims checked | 6 |
| Quoted claims found in source | 4 |
| Quoted claims **not** found in source | 2 |
| Quoted claims with nothing to check against | 2 |
| References weighed for topical relevance | 6 |
| On topic | 4 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:19064609` *(abstract only)*: "The missense variant forms of NODAL showed significant impairment of signaling, measured by decreased Cripto (TDGF-1) co-receptor-mediated activation of artificial reporters"
  - closest text in source: "Functional analyses demonstrate that the missense variant forms of NODAL exhibit significant impairment of signaling as measured by decreased Cripto (TDGF-1) co-receptor-mediated activation of artificial reporters"
- `PMID:19064609` *(abstract only)*: "imbalance in dosage-sensitive NODAL signaling is a final common pathway for heterotaxy and related CVM"
  - closest text in source: "Mutations in several genes encoding components of the NODAL signaling pathway have previously been implicated in the pathogenesis of human left-right (LR) patterning defects"

### Quotes that could not be checked

There was no text to compare these against, so they are neither confirmed nor contradicted:

- `PMC:PMC2722226`: "four different missense variants, one in-frame insertion/deletion and two conserved splice site variants in 14 unrelated subjects"
  - The PMC ID service was unreachable, so the quote was not checked
- `PMC:PMC10988827`: "missense, nonsense, splice site, indels, and/or structural variants of NODAL were identified as potential causes of heterotaxy and other laterality defects in 33 CHD cases"
  - The PMC ID service was unreachable, so the quote was not checked

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 56 |
| Resolved | 55 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 0 |
| Not in the configured ontologies | 1 |
| Terms whose name was checked | 49 |
| Terms named correctly | 44 |
| Terms named as a **different** term | 0 |
| Terms whose name is worth a second look | 5 |

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `GO:0003341` (1 mention) - the report calls it "cilium movement, upstream nodal-flow step"; GO calls it **cilium movement**
- `GO:0005125` (1 mention) - the report calls it "cytokine activity, molecular function of NODAL"; GO calls it **cytokine activity**
- `CL:0000064` (1 mention) - the report calls it "ciliated cell, node pit cells"; CL calls it **ciliated cell**
- `CL:0000746` (1 mention) - the report calls it "cardiac muscle cell, downstream morphogenesis"; CL calls it **cardiac muscle cell**
- `NCBITaxon:7955` (1 mention) - the report calls it "Danio rerio; *southpaw*, *ndr1*, *ndr2"; NCBITaxon calls it **Danio rerio**, and lists "Danio rerio frankei" among its other names

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `OMIM:270100` (3 mentions)

55 of 56 terms resolved to a current term; the rest could not be looked up either way.