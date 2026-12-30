---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-10T20:00:47.287010'
end_time: '2026-12-10T20:04:05.711745'
duration_seconds: 198.42
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Nephrolithiasis, Calcium Oxalate, 2, With or Without Nephrocalcinosis
  mondo_id: MONDO:0958191
  category: Mendelian
  causal_genes: OXGR1
  omim_id: OMIM:620374
  synonyms: CAON2; calcium oxalate nephrolithiasis 2; OXGR1-associated calcium oxalate
    nephrolithiasis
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
  web_search_requests: 12
  num_turns: 17
  total_cost_usd: 0.8480280700000001
  session_id: ce9332cf-f4c8-4381-8634-a083353d2291
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 18
  retrieval_calls: 16
  assistant_text_blocks: 2
citation_count: 11
reference_validation:
  total_references: 10
  verified: 10
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  relevance_assessed: 10
  on_topic: 3
  validator_version: 0.8.0
term_validation:
  total_terms: 6
  verified: 4
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 1
  labels_matching: 1
  not_configured: 1
  not_configured_terms:
  - MGI:2685145
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Nephrolithiasis, Calcium Oxalate, 2, With or Without Nephrocalcinosis
- **MONDO ID:** MONDO:0958191 (if available)
- **Causal gene(s):** OXGR1
- **OMIM:** OMIM:620374
- **Synonyms:** CAON2; calcium oxalate nephrolithiasis 2; OXGR1-associated calcium oxalate nephrolithiasis
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Nephrolithiasis, Calcium Oxalate, 2, With or Without Nephrocalcinosis** covering all of the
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

Still researching — verifying PMIDs and ontology IDs for the supporting OXGR1 studies.

# Research report: Nephrolithiasis, calcium oxalate, 2, with or without nephrocalcinosis (CAON2; OXGR1-related)

**How I scoped this:** The report covers the disease identified by MONDO:0958191 (nephrolithiasis, calcium oxalate, 2, with or without nephrocalcinosis), OMIM 620374. Its causal gene is **OXGR1** (2-oxoglutarate receptor 1; HGNC:4531, OMIM 606922, NCBI Gene 27199, chromosome 13q32.1). It is not CAON1 (OMIM 167030, gene *SLC26A1*), and it is not primary hyperoxaluria type 2 (gene *GRHPR*).

**Limits of the evidence:** Almost everything known about CAON2 comes from one paper: Majmundar et al., *Genet Med* 2023;25(3):100351, PMID 36571463, DOI 10.1016/j.gim.2022.11.019, PMC9992313. I read the PMC author manuscript of that paper but not its supplementary tables. I found no replication cohort from 2023–2026 that names OXGR1. The supporting physiology comes from mouse studies of Oxgr1 and of pendrin. For many template sections, nothing specific to this disease has been published, and those sections say so.

---

## 1. Disease information

**Overview.** CAON2 is an autosomal dominant tendency to form recurrent calcium oxalate (CaOx) kidney stones (nephrolithiasis, NL). Some patients also have nephrocalcinosis (NC). It is linked to rare heterozygous loss-of-function variants in *OXGR1*, which encodes a G-protein-coupled receptor for α-ketoglutarate (AKG). Majmundar et al. conclude: *"Rare, dominant loss-of-function OXGR1 variants are associated with recurrent calcium oxalate NL/NC disease"* (PMID 36571463). Even the paper's title calls OXGR1 a **candidate** disease gene. PanelApp Australia (test instance) rates the gene–disease link AMBER and lists penetrance as unknown ([PanelApp](https://panelapp-test.vcgs.org.au/panels/137/gene/OXGR1/)).

**Identifiers**

| Resource | ID |
|---|---|
| MONDO | MONDO:0958191 (nephrolithiasis, calcium oxalate, 2, with or without nephrocalcinosis). Parent: MONDO:0957318 (nephrolithiasis, calcium oxalate) ([MedGen](https://ncbi.nlm.nih.gov/medgen/1841152); [SAIL concept library](https://conceptlibrary.saildatabank.com/api/v1/ontology/node/MONDO:0958191/)) |
| OMIM (phenotype) | 620374 |
| OMIM (gene) | 606922 (*OXGR1*) |
| MedGen | [1841152](https://ncbi.nlm.nih.gov/medgen/1841152) |
| KEGG Disease | H02145, calcium oxalate nephrolithiasis ([KEGG](https://www.kegg.jp/entry/H02145)) |
| Orphanet, ICD-10/11, MeSH | No CAON2-specific code found. General codes for kidney stones would apply; I did not retrieve them. |

**Synonyms.** CAON2; calcium oxalate nephrolithiasis 2; OXGR1-associated calcium oxalate nephrolithiasis. Gene aliases are GPR80, GPR99, P2RY15, P2Y15 and aKGR ([NCBI Gene 27199](https://www.ncbi.nlm.nih.gov/gene/27199)).

**Type of evidence.** All data come from individual patients and families in a published research cohort (exome sequencing plus targeted sequencing of the locus), not from EHR or registry data.

---

## 2. Etiology

**Cause.** The disease is caused by germline heterozygous *OXGR1* variants that are predicted or shown to cause loss of function. In the index family B1467, *"A heterozygous OXGR1 missense variant (c.371T>G; p.Leu124Arg) co-segregated with calcium oxalate NL and/or NC disease in an autosomal dominant inheritance pattern within a multi-generational family with five affected individuals"* (PMID 36571463). Sequencing the OXGR1 locus in **1,107 more NL/NC families** found **5 additional deleterious dominant variants in 5 families**. In total, 6 of 1,108 families carried such a variant (0.54%).

**Genetic risk factors**
- Rare *OXGR1* variants were enriched in patients compared with ExAC controls: 0.54% of NL/NC families versus 0.16% of 60,706 ExAC controls (χ² = 7.117, P = 0.0076) (PMID 36571463).
- In the general background, monogenic causes explain about 11–28% of NL/NC (cited in PMID 36571463). OXGR1 accounts for a small share of that.
- **Modifier genes:** None are established. Family B1467 also carried *LMX1B* p.Arg217Gln and *GAS6* p.Asp154His, which the authors judged not to be pathogenic.

**Environmental risk factors.** None have been studied specifically for CAON2. The authors note that environmental factors such as diet, which change urine pH, may modify the effect of a variant (PMID 36571463). General risks for CaOx stones would presumably apply, such as low fluid intake, high sodium and high oxalate intake. That is inference, not CAON2 data. Two families had high urine sodium.

**Protective factors.** None have been shown for this disease. Citrate is metabolized to AKG, and the authors propose that *"citrate may impact stone formation in part through AKG-dependent mechanisms such as OXGR1 signaling."* This is a hypothesis; citrate was measured in only one subject.

**Gene–environment interaction.** This is hypothetical. In Oxgr1⁻/⁻ mice, the defect only shows under an alkali load (Tokonami et al., *J Clin Invest* 2013;123:3166–3171, PMID 23934124: *"mice devoid of OXGR1 exhibited a reduced capacity to maintain acid-base equilibrium under base load conditions"*). This suggests that dietary acid/base load and urine pH could shape how strongly the trait is expressed.

---

## 3. Phenotypes

Frequencies below come from the six families reported in PMID 36571463 (11 affected people). The denominators are the individuals or families with data.

| Phenotype | Type | Frequency | Onset / course | HPO |
|---|---|---|---|---|
| Recurrent calcium oxalate nephrolithiasis | Clinical sign | All 6 families had stones; recurrence in 5/6 families (6/11 individuals); stones were CaOx in 5/5 with data, and calcium oxalate monohydrate in the index case | Onset from age 6 to 65 (individual ages: 6, 14, 16, 27, 50, 65); recurrent and episodic | HP:0008672 (Calcium oxalate nephrolithiasis); parent HP:0004724 (Calcium nephrolithiasis) |
| Nephrocalcinosis (bilateral in the index case) | Imaging sign | 6/11 individuals, in 2 families (B1467, JAS-F68) | Childhood onward | Nephrocalcinosis (ID not verified) |
| Hyperoxaluria (mild; index case 50 mg/24 h/1.73 m²) | Lab abnormality | 2 families (5/6 individuals with data) | — | Hyperoxaluria (ID not verified) |
| Hypocitraturia (index case 373 mg/g creatinine) | Lab abnormality | 1 family (1/3 with data) | — | Hypocitraturia (ID not verified) |
| High urinary sodium | Lab abnormality | 2/2 families with data | — | — |
| Hypercalciuria | Lab | **Absent** (0/5 families with data) | — | — |
| CaOx crystalluria | Lab | All siblings in B1467 | — | — |
| Low serum bicarbonate / mild metabolic acidosis | Lab | Index case HCO₃ 19 mmol/L, pH 7.32; one sibling | — | — |
| Reduced kidney function or asymmetric split function | Clinical | One sibling had renal dysfunction; the index case had DMSA split 18% left / 82% right | — | — |
| Hypertension, microscopic hematuria | Clinical sign | Index case | — | — |

MedGen states that most affected individuals have nephrocalcinosis, that kidney function is generally preserved, and that age at onset varies widely ([MedGen 1841152](https://ncbi.nlm.nih.gov/medgen/1841152)). **Quality of life:** no CAON2-specific data exist. Recurrent renal colic and repeat interventions are the expected burden, but that is inference.

---

## 4. Genetic and molecular information

**Gene.** *OXGR1*, HGNC:4531, Ensembl ENSG00000165621, at 13q32.1. It encodes a Gq-coupled GPCR in the oxoglutarate receptor family ([NCBI Gene](https://www.ncbi.nlm.nih.gov/gene/27199)). Known ligands:
- **α-ketoglutarate:** He et al., *Nature* 2004;429:188–193, DOI 10.1038/nature02488 (I did not retrieve the PMID).
- **Leukotriene E4:** Kanaoka et al., *J Biol Chem* 2013;288:10967–10972, PMID 23504326, which calls GPR99 *"a potential third cysteinyl leukotriene receptor"*.
- **Itaconate:** reported in a JCI study ([JCI 160463](https://www.jci.org/articles/view/160463/files/pdf)).

A 2025 *Nature Communications* paper reports cryo-EM structures of OXGR1 bound to 2-oxoglutarate and LTE4. I did not retrieve its citation details.

**Reported variants** (transcript NM_080818.3, all heterozygous and germline; PMID 36571463, Table 1):

| Family | Variant | Class | In silico | Population frequency | Classification in paper | Function |
|---|---|---|---|---|---|---|
| Css1201 (UK, M, onset 14) | c.166delT, p.Ser56Profs*7 | Frameshift | — | Absent from ExAC and gnomAD | LP (PVS1, PM2) | Predicted LoF; not tested |
| URO 146 (Pakistan, 2 M, ages 27 and 65) | c.277T>C, p.Tyr93His | Missense | CADD 24.6; PolyPhen-2 PD; SIFT deleterious | gnomAD 2/246,250 alleles | LP | Reduced AKG-dependent Ca²⁺ uptake |
| B1467 (Egypt, 5 affected, index F onset 6) | c.371T>G, p.Leu124Arg (chr13:97639643A>C) | Missense | CADD 27.9; predicted destabilizing (ΔΔG −2.7) | ExAC 1/121,264; absent from gnomAD | LP (PS3, PM1, PP1, PP3) | LoF |
| B641_MA1009 (US, F, onset 16) | c.649T>C, p.Cys217Arg | Missense | CADD 26.6 | Absent | LP | LoF |
| JAS-F68 (UK, M, onset 50) | c.697A>C, p.Ser233Arg | Missense | CADD 21.5; PolyPhen-2 benign | gnomAD 9/277,214 | VUS (PS3, PP3) | LoF |
| B431 | p.Ser287Phe | Missense | — | — | VUS | No change in uptake |

The PMC manuscript reports *"Four of five NL/NC-associated missense variants revealed impaired AKG-dependent Ca²⁺ uptake."* The journal abstract, as indexed, says five of five. The full text treats p.Ser287Phe as functionally normal. Mutant proteins were expressed and reached the cell surface at levels similar to wild type, so the loss of function is not caused by mistrafficking.

**Not reported:** ClinVar or ClinGen curation (I did not retrieve any), somatic variants, modifier genes, epigenetic changes, and chromosomal abnormalities.

---

## 5. Environmental information

There are no disease-specific data on toxins, infections or occupational exposures, and infectious agents do not apply. The lifestyle factors to consider are dietary sodium, oxalate, alkali/acid load and fluid intake. The authors raise diet only as a possible modifier, via its effect on urine pH (PMID 36571463).

---

## 6. Mechanism and pathophysiology

**Causal chain**

1. A heterozygous germline LoF variant in *OXGR1* (missense or frameshift) **leads to** reduced OXGR1 signaling in response to AKG. This was shown in *Xenopus* oocytes with ⁴⁵Ca²⁺ uptake (PMID 36571463). The dominant mechanism is thought to be haploinsufficiency, but that is inferred.
2. In the distal nephron, OXGR1 sits on type B and non-A–non-B intercalated cells of the connecting tubule and cortical collecting duct, together with pendrin (SLC26A4). It responds to AKG in the tubular fluid, and its loss **results in** failure of AKG to stimulate apical Cl⁻/HCO₃⁻ exchange by pendrin. This was shown in Oxgr1⁻/⁻ mouse tubules: *"luminal OXGR1 activation drives HCO₃ secretion and electroneutral NaCl reabsorption"*; baseline pendrin activity and abundance were unchanged (PMID 23934124). The signal is thought to run through PKC (Lazo-Fernandez et al., [PMC6087786](https://pmc.ncbi.nlm.nih.gov/articles/PMC6087786)).
3. Weaker pendrin activity **leads to** less ability to alkalinize the urine under a base load (shown in mice, PMID 23934124) and, by inference, a more acidic urine environment.
4. **Branch A (inferred from pendrin-null mice):** Pendrin loss and acidic urine reduce TRPV5 and NCX1 in the connecting tubule, which **leads to** urinary calcium wasting. In pendrin-null mice, urine calcium rose about 100%, and bicarbonate loading corrected it (Barone et al., *Nephrol Dial Transplant* 2012;27:1368–1379, PMID 21873623). This branch **is not supported in humans**: none of the families with data had hypercalciuria. The authors suggest that loss of both copies might be needed for a calcium-transport effect.
5. **Branch B (hypothesis):** *"OXGR1 haploinsufficiency promotes calcium oxalate nephrolithiasis through direct effects on crystal formation"* (PMID 36571463). It could also act through the hyperoxaluria and hypocitraturia seen in some families; no mechanism linking OXGR1 to oxalate or citrate excretion is known.
6. A supersaturated distal tubular fluid and urine **leads to** CaOx crystalluria, then nephrocalcinosis and recurrent CaOx stones. Stones in turn cause colic, hematuria, obstruction and possibly loss of kidney function.

**Supporting detail**
- **Cell types:** In mouse single-cell data, *Oxgr1* expression is highest in intercalated cells that are Slc26a4⁺ and Foxi1⁺ (PMID 36571463, Fig 1F). I did not verify Cell Ontology IDs, so I left them out.
- **Suggested GO processes (labels only; IDs not verified):** G protein-coupled receptor signaling pathway; bicarbonate transport; chloride transport; regulation of pH; calcium ion transmembrane transport.
- **Chemical entities (CHEBI IDs not verified):** 2-oxoglutarate, calcium oxalate, bicarbonate, citrate, leukotriene E4.
- **Immune involvement:** OXGR1 also binds itaconate and LTE4, but no role in stone disease has been shown. The OGR1 (GPR68) oxalate-nephropathy studies concern a different receptor.
- **Omics, single-cell, CRISPR and other profiling:** none specific to this disease, apart from the mouse single-cell expression data above.

---

## 7. Anatomical structures affected

- **Primary organ:** the kidney, both the parenchyma (nephrocalcinosis) and the collecting system (stones). Nephrocalcinosis was bilateral in the index case. Stones may occur on one or both sides.
- **Secondary:** the urinary tract (obstruction, hematuria). Hypertension was seen in one patient.
- **Tissue and cell level:** epithelium of the distal nephron, specifically the connecting tubule and cortical collecting duct, in type B and non-A–non-B intercalated cells (PMID 23934124; PMID 36571463).
- **Subcellular level:** the apical plasma membrane, where luminal AKG reaches the receptor and pendrin sits.
- I did not verify UBERON, CL or GO cellular-component IDs, so none are given.

---

## 8. Temporal development

- **Onset:** from childhood (age 6) to late adulthood (age 65) (PMID 36571463).
- **Pattern:** insidious nephrocalcinosis with recurrent stone episodes.
- **Course:** chronic and lifelong, with episodes; 5 of 6 families had recurrences. Kidney function is generally preserved (MedGen), though one sibling had renal dysfunction.
- No staging system, remission data or defined critical periods exist.

---

## 9. Inheritance and population

- **Inheritance:** autosomal dominant (OMIM, MedGen, PMID 36571463).
- **Penetrance and expressivity:** Penetrance is unknown ([PanelApp](https://panelapp-test.vcgs.org.au/panels/137/gene/OXGR1/)). Expressivity varies even within family B1467, where some members had only nephrocalcinosis, one had renal dysfunction and one had low bicarbonate. In four of the six families only the proband was recruited.
- **Not reported:** anticipation and germline mosaicism.
- **Consanguinity:** The index case's parents were consanguineous, which is incidental to dominant inheritance.
- **Founder effects:** none known.
- **Frequency:** 0.54% of families with NL/NC. Variants are very rare in gnomAD; frequencies are in the variant table above.
- **Prevalence:** CAON2 itself has no measured prevalence. Kidney stones in general affect about 1 in 11 people (PMID 36571463).
- **Populations:** families came from Egypt, Pakistan, the UK and the US.
- **Sex:** 5 of 6 probands with listed sex include both sexes; no sex ratio can be drawn.

---

## 10. Diagnostics

- **Laboratory:** 24-hour urine for oxalate, calcium, citrate, sodium and pH; urine microscopy for CaOx crystals; serum creatinine/BUN and bicarbonate. Stones should be analyzed (calcium oxalate monohydrate in the index case).
- **Imaging:** renal ultrasound for nephrocalcinosis and stones, and a DMSA scan for split kidney function, as used in the index family.
- **Genetic testing:** exome sequencing or a nephrolithiasis/nephrocalcinosis gene panel that includes *OXGR1*. The gene appears on the PanelApp Australia (test instance) panel, rated AMBER. Single-gene testing would suit cascade testing of relatives. CMA, karyotype, FISH, mtDNA and repeat testing are not relevant.
- **Clinical criteria:** none are standardized.
- **Differential diagnosis:**
  - Primary hyperoxalurias PH1–3 (*AGXT*, *GRHPR*, *HOGA1*; autosomal recessive, often with much higher urine oxalate).
  - CAON1 (*SLC26A1*).
  - Dent disease and other hypercalciuric disorders; CAON2 has normal calcium excretion.
  - Distal renal tubular acidosis.
  - Enteric hyperoxaluria.
  - Idiopathic CaOx stones.
- **Screening:** No newborn or population screening exists. Cascade testing in families is reasonable.

---

## 11. Outcome and prognosis

No survival or mortality data exist, and life expectancy is presumed normal (not studied). The main morbidity is recurrent stones. Nephrocalcinosis is a risk factor for CKD (PMID 36571463), and one patient had reduced kidney function. No QoL instruments have been applied, and there are no prognostic biomarkers.

---

## 12. Treatment

No CAON2-specific therapy has been tested (PMID 36571463). Management follows general guidance for CaOx stones; I did not retrieve guideline citations for this section.
- **High fluid intake** (NCIT term not looked up).
- **Low-sodium diet**, given the high urine sodium in two families.
- **Moderating dietary oxalate.**
- **Potassium citrate:** an attractive option because of hypocitraturia and the citrate→AKG→OXGR1 hypothesis. It is unproven.
- **Thiazides:** less clearly indicated, because patients are normocalciuric.
- **Stone procedures:** standard urology (ureteroscopy, ESWL, PCNL) as needed.

There are no gene, RNA, cell, targeted or immune therapies, no pharmacogenomic data and no registered trials (I found no NCT entries). One theoretical idea is OXGR1 agonism, now that cryo-EM structures exist; no such drug has been studied.

---

## 13. Prevention

- **Primary prevention:** not applicable beyond general stone prevention.
- **Secondary prevention:** test relatives at risk via cascade testing, and screen carriers with ultrasound and a urine metabolic profile. This is inferred practice.
- **Tertiary prevention:** fluids, diet, possibly citrate, and periodic imaging and kidney-function checks to prevent recurrence and CKD.
- **Genetic counseling:** 50% recurrence risk per pregnancy, with uncertain penetrance.
- No vaccines or public-health measures are relevant.

---

## 14. Other species and natural disease

I found no naturally occurring OXGR1-related stone disease in animals (OMIA was not searched directly). The mouse ortholog is *Oxgr1* (NCBI Gene 239283; MGI:2685145, [MGI](https://informatics.jax.org/marker/MGI:2685145)). The gene is conserved: the variant residues are conserved down to *Danio rerio* (PMID 36571463). It is not transmissible and has no zoonotic aspect.

---

## 15. Model organisms

- **Oxgr1⁻/⁻ mouse** (knockout; Tokonami et al. 2013, PMID 23934124). Under an alkali load these mice cannot maintain acid–base balance, and their isolated collecting ducts show no AKG-stimulated Cl⁻/HCO₃⁻ exchange. They model the pendrin-regulation step.
  - **Limitations:** Stones, nephrocalcinosis and urinary calcium or oxalate have not been reported. The authors write: *"Future studies assessing calcium excretion in Oxgr1 deficient mice … will be critical"* (PMID 36571463). The knockout is homozygous, whereas patients are heterozygous.
  - **Other uses:** GPR99-deficient mice are used to study LTE4 effects (vascular permeability; PMID 23504326).
- **Slc26a4 (pendrin)⁻/⁻ mouse** (PMID 21873623): models the downstream branch — acidic urine, less TRPV5/NCX1 and calcium wasting that bicarbonate corrects.
- **In vitro:** *Xenopus laevis* oocytes expressing human OXGR1 (AKG-stimulated ⁴⁵Ca²⁺ uptake), and HEK293T cells expressing MYC-tagged OXGR1 (PMID 36571463).
- **Not found:** zebrafish, *Drosophila*, iPSC or organoid models.

---

## Main sources
- Majmundar AJ et al. OXGR1 is a candidate disease gene for human calcium oxalate nephrolithiasis. *Genet Med* 2023;25(3):100351. PMID 36571463. https://pmc.ncbi.nlm.nih.gov/articles/PMC9992313/
- Tokonami N et al. α-Ketoglutarate regulates acid-base balance through an intrarenal paracrine mechanism. *J Clin Invest* 2013;123:3166–3171. PMID 23934124. https://pmc.ncbi.nlm.nih.gov/articles/PMC3696567
- Barone S et al. Deletion of the Cl⁻/HCO₃⁻ exchanger pendrin downregulates calcium-absorbing proteins in the kidney and causes calcium wasting. *Nephrol Dial Transplant* 2012;27:1368–1379. PMID 21873623.
- Kanaoka Y et al. Identification of GPR99 protein as a potential third cysteinyl leukotriene receptor… *J Biol Chem* 2013;288:10967–10972. PMID 23504326. https://pmc.ncbi.nlm.nih.gov/articles/PMC3630866
- He W et al. Citric acid cycle intermediates as ligands for orphan G-protein-coupled receptors. *Nature* 2004;429:188–193. DOI 10.1038/nature02488.
- Lazo-Fernandez Y et al. AKG stimulates pendrin-dependent Cl⁻ absorption through PKC. https://pmc.ncbi.nlm.nih.gov/articles/PMC6087786
- NCBI MedGen CAON2: https://ncbi.nlm.nih.gov/medgen/1841152
- NCBI Gene OXGR1: https://www.ncbi.nlm.nih.gov/gene/27199
- KEGG H02145: https://www.kegg.jp/entry/H02145
- PanelApp Australia (test instance) OXGR1: https://panelapp-test.vcgs.org.au/panels/137/gene/OXGR1/
- MGI Oxgr1: https://informatics.jax.org/marker/MGI:2685145
- JCI itaconate–OXGR1 study: https://www.jci.org/articles/view/160463/files/pdf

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 10 |
| Resolved | 10 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| References weighed for topical relevance | 10 |
| On topic | 3 |
| Off topic | 0 |

All extracted references resolved successfully.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 6 |
| Resolved | 4 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 1 |
| Terms whose name was checked | 1 |
| Terms named correctly | 1 |
| Terms named as a **different** term | 0 |

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `MGI:2685145` (4 mentions)

4 of 6 terms resolved to a current term; the rest could not be looked up either way.