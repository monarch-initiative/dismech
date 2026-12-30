---
provider: claude_code
model: claude-haiku-5-5, claude-opus-4-8
cached: false
start_time: '2026-12-30T19:47:59.346370'
end_time: '2026-12-30T19:55:46.663561'
duration_seconds: 467.32
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Inflammatory Bowel Disease 31
  mondo_id: MONDO:0030314
  category: Mendelian
  causal_genes: IL37
  omim_id: OMIM:619398
  synonyms: inflammatory bowel disease (infantile ulcerative colitis) 31; IBD31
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
  web_search_requests: 6
  num_turns: 24
  total_cost_usd: 1.68378781
  session_id: 90fe36bb-c521-41e1-8e66-b9a5800a9bf4
  stop_reason: end_turn
  permission_denials: 3
  denied_tools:
  - Bash
  - Read
  tool_calls: 89
  retrieval_calls: 86
  assistant_text_blocks: 8
citation_count: 0
reference_validation:
  total_references: 10
  verified: 9
  not_found: 1
  unverifiable: 0
  confabulation_rate: 0.1
  quotes_checked: 3
  quotes_valid: 3
  relevance_assessed: 9
  on_topic: 5
  unresolved_references:
  - DOI:10.1073/pnas.2009217118
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 39
  verified: 37
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 32
  labels_matching: 32
  not_configured: 1
  not_configured_terms:
  - NC_000002.12:112
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Inflammatory Bowel Disease 31
- **MONDO ID:** MONDO:0030314 (if available)
- **Causal gene(s):** IL37
- **OMIM:** OMIM:619398
- **Synonyms:** inflammatory bowel disease (infantile ulcerative colitis) 31; IBD31
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Inflammatory Bowel Disease 31** covering all of the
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

I'll research this disease systematically. Let me first load the search tools and begin retrieving sources.

Let me retrieve the primary paper and key database entries in detail.

PMC is blocked by a bot-check. Let me try Europe PMC, the open-access repository copy, and the open Frontiers review instead.

Several hosts are being refused by the proxy. Let me check the proxy README for the right approach.

NCBI eutils works. Let me pull the full open-access text via eutils and get the verbatim abstract, plus more IL-37/IBD literature.

I have strong material now. Let me get the HGNC/gene identifiers, verify IL-37 mechanism details, and look up ontology terms.

Let me round out a few ontology terms and epidemiology context, then I'll write the report.

I now have enough well-sourced material to write the report. Note on retrieval: OMIM, GeneCards, HGNC web, Frontiers, and PMC HTML pages were blocked by the proxy or bot-checks, but I obtained the primary data through the NCBI E-utilities API (PubMed, PMC full-text XML, Gene), the EBI OLS4 ontology API, NCBI MedGen, and web search. All identifiers below were retrieved this session.

---

# Research Report: Inflammatory Bowel Disease 31 (IBD31) — Autosomal Recessive IL-37 Deficiency

**Interpretation note:** This report concerns `MONDO:0030314 (inflammatory bowel disease (infantile ulcerative colitis) 31, autosomal recessive)`, OMIM 619398, whose causal gene is **IL37** (interleukin 37; `HGNC:15563`, NCBI Gene 27178). The name "inflammatory bowel disease 31" is a serial designation in the IBD locus series and does not itself name the gene — the entry is specifically the IL37-related infantile ulcerative colitis phenotype. As of retrieval, the disease rests on a **single reported patient** (Zhang et al., PNAS 2021, PMID 33674380); nearly all disease-level claims derive from that one case plus the broader IL-37 biology literature. Wherever a section relies on IL-37 biology or general VEO-IBD data rather than IBD31-specific evidence, that is stated explicitly.

---

## 1. Disease Information

IBD31 is an **autosomal recessive, very-early-onset (infantile) inflammatory bowel disease** presenting as infantile ulcerative colitis, caused by biallelic loss-of-function variants in **IL37**, which encodes the anti-inflammatory cytokine interleukin-37. It was first defined by a single consanguineous case in which a homozygous IL37 missense variant produced an unstable, poorly secreted protein that could not restrain intestinal innate immune activation (PMID 33674380; PMC7958356). MedGen summarizes the phenotype as being "characterized by the presence of ulcers throughout the colon and rectum with normal-appearing ileum," with recurrent bloody diarrhea, anemia and leukocytosis (MedGen C5444224).

**Key identifiers (all retrieved this session):**
- OMIM phenotype: **619398** (INFLAMMATORY BOWEL DISEASE (INFANTILE ULCERATIVE COLITIS) 31, AUTOSOMAL RECESSIVE; IBD31)
- MONDO: **MONDO:0030314** (inflammatory bowel disease (infantile ulcerative colitis) 31, autosomal recessive); parent term `MONDO:0005265 (inflammatory bowel disease)`
- MedGen: UID 1783277 / Concept **C5444224**
- Gene MIM: **605510** (IL37); HGNC: **HGNC:15563**; NCBI Gene **27178**; Ensembl **ENSG00000125571**
- MeSH hierarchy (per MedGen): Inflammatory bowel disease (MedGen 43877) under disorder of intestine
- Orphanet / ICD-10 / ICD-11: **not found** as a specific code for IBD31 during retrieval (this ultra-rare monogenic entity is not separately coded; it falls under the broader VEO-IBD / ulcerative colitis categories)

**Synonyms / alternative names:** IBD31; inflammatory bowel disease (infantile ulcerative colitis) 31, autosomal recessive; (broader clinical bucket) very-early-onset inflammatory bowel disease (VEO-IBD); autosomal recessive IL-37 deficiency.

**Information source type:** Disease-level knowledge derives from **individual-patient data** (a single clinically and functionally characterized proband, PMID 33674380) combined with aggregated IL-37 mechanistic and population-cytokine literature — not from EHR cohorts or disease registries (none exist for this entity).

---

## 2. Etiology

**Primary cause:** Monogenic — a **homozygous loss-of-function missense variant in IL37**. IL-37 is a secreted anti-inflammatory cytokine that normally suppresses innate immune/proinflammatory responses; biallelic loss removes this brake on gut mucosal inflammation (PMID 33674380). The authors conclude this is the first demonstration of **autosomal recessive IL-37 deficiency causing infantile IBD**; before this report no monogenic link between IL37 and infantile IBD had been shown.

**Genetic risk factors:**
- Causal variant: **IL37 c.530T>C, p.Ile177Thr (I177T)**, homozygous; chr2:g.113676259T>C (GRCh38) (PMID 33674380).
- The variant is exceedingly rare: minor allele frequency **0.000007073** in the Genome Aggregation Database (gnomAD), with **no homozygotes** reported; CADD score 23, above the mutation-significance cutoff (PMID 33674380).
- **Consanguinity** is a key risk context — the proband was born to a consanguineous Turkish family, the classic setting for recessive disease (PMID 33674380). More broadly, monogenic VEO-IBD is associated with consanguinity, onset before 6 months, stunting, and extensive disease (VEO-IBD review literature, PMC9455789).
- **Susceptibility loci / modifier genes:** none established for IBD31 specifically (n=1).

**Environmental risk factors:** Not established for this Mendelian disease. The proband's microbiology was negative, arguing against an infectious trigger (PMID 33674380). In mouse models, the gut microbiome strongly modifies the inflammatory outcome of IL-37 expression (see §5, PMC9274733), suggesting a potential gene–environment axis but this is not demonstrated in the human disease.

**Protective factors:** None identified. By inference, a functional wild-type IL37 allele is protective (carriers — e.g., the heterozygous mother — were unaffected), consistent with recessive inheritance.

**Gene–environment interactions:** Mechanistically plausible but demonstrated only in mice: IL-37's net effect in colitis depends on the intestinal microbiome — IL-37 overexpression protected germ-reduced/SPF mice but aggravated DSS colitis in conventionally housed mice ("Interleukin-37 exacerbates experimental colitis in an intestinal microbiome-dependent fashion," PMC9274733). No human IBD31 gene–environment data exist.

---

## 3. Phenotypes

All phenotype data derive from the single proband (PMID 33674380) and MedGen's clinical synopsis (C5444224). Frequencies cannot be estimated meaningfully from n=1; "100%" below means "present in the one reported patient."

| Phenotype | Type | Onset / course | Suggested HPO term |
|---|---|---|---|
| Infantile ulcerative colitis (diffuse colonic/rectal ulceration, normal ileum) | Clinical/structural | Onset ~4 months; chronic | `HP:0100279 (Ulcerative colitis)`; `HP:0002583 (Colitis)` |
| Recurrent bloody diarrhea (8–9 stools/day) | Symptom | Infantile; episodic/chronic | `HP:0002573 (Hematochezia)`; `HP:0002028 (Chronic diarrhea)` |
| Anemia | Laboratory | Infantile | `HP:0001903 (Anemia)` |
| Leukocytosis | Laboratory | Infantile | `HP:0001974 (Increased total leukocyte count)` |
| Elevated C-reactive protein | Laboratory | Infantile | `HP:0011227 (Elevated circulating C-reactive protein concentration)` |
| Elevated erythrocyte sedimentation rate | Laboratory | Infantile | `HP:0003565 (Elevated erythrocyte sedimentation rate)` |
| Mild motor developmental delay | Clinical sign | Infantile | `HP:0001270 (Motor delay)` |
| Failure to thrive context (weight/length ~10th percentile) | Physical | Infantile | (growth parameters; no specific term looked up) |

**Severity/progression:** Severe at presentation (daily bloody diarrhea, systemic inflammation) but **treatment-responsive** — symptoms resolved on standard immunosuppression and the disease was "well controlled for over a year" (PMID 33674380). Underlying immune dysregulation (`HP:0012647 (Abnormal inflammatory response)`) is the mechanistic phenotype.

**Quality-of-life impact:** Not formally measured (no EQ-5D/SF-36/PROMIS data). Qualitatively, an infant with daily bloody diarrhea, anemia and systemic inflammation has substantial morbidity until treated; post-treatment the child had no other major medical problems aside from mild motor delay (PMID 33674380).

---

## 4. Genetic / Molecular Information

- **Causal gene:** **IL37** (interleukin 37), `HGNC:15563`, gene MIM 605510, NCBI Gene 27178, Ensembl ENSG00000125571, cytogenetic location **2q14.1** (NCBI Gene; GRCh38 NC_000002.12:112,911,164–112,918,881, plus strand). Aliases: IL1F7, IL-1F7, IL1H4, IL-1H4, IL1RP1, FIL1, FIL1Z, FIL1(ZETA), IL-1H, IL-23 (NCBI Gene synonym list). Five alternatively spliced transcript variants encode distinct isoforms (RefSeq); the gene has ~7 exons (NCBI Gene; PMID 35837057).

- **Pathogenic variant:**
  - Nomenclature: **c.530T>C / p.Ile177Thr (I177T)**; genomic chr2:g.113676259T>C (PMID 33674380).
  - Type: **missense**, single nucleotide substitution.
  - Zygosity/origin: **germline, homozygous** in the proband; mother heterozygous; identified by **trio whole-exome sequencing**, confirmed by Sanger (PMID 33674380).
  - Allele frequency: gnomAD MAF **0.000007073**, no homozygotes (PMID 33674380).
  - Classification: UniProt lists the corresponding variant (VAR_086000) as **likely pathogenic** and links it to IBD31; the primary paper did not state a formal ACMG code but it meets strong functional + rarity + recessive-segregation criteria.
  - **Functional consequence: loss of function.** The I177T substitution places a polar threonine in place of nonpolar isoleucine in the IL-37 **β-barrel domain**, predicted to destabilize the fold. Experimentally, mutant IL-37 was **less stable** (cycloheximide chase) and was "readily eliminated via endoplasmic reticulum–associated degradation" (ERAD; `GO:0036503 (ERAD pathway)`), was **poorly secreted** across HEK293T, Jurkat and THP-1 cells, and **could not suppress** proinflammatory cytokine (TNF) production, unlike wild-type (PMID 33674380).

- **Modifier genes:** none established (n=1).
- **Epigenetic information:** no IBD31-specific DNA-methylation/histone data retrieved; not applicable at current evidence level.
- **Chromosomal abnormalities:** none — IBD31 is a single-nucleotide point-mutation disorder, not a structural/aneuploidy syndrome.

Suggested gene/function GO terms: `GO:0005125 (cytokine activity)`, `GO:0050728 (negative regulation of inflammatory response)`, `GO:0001818 (negative regulation of cytokine production)`.

---

## 5. Environmental Information

- **Environmental/toxin/occupational factors:** None established for this monogenic disease; the proband had no identified environmental trigger (PMID 33674380).
- **Lifestyle factors:** Not applicable (infantile onset).
- **Infectious agents:** Explicitly excluded in the proband — "all microbiology tests were negative" (PMID 33674380). However, the **commensal microbiome** is mechanistically relevant: in mice, IL-37's effect on colitis is microbiome-dependent, exacerbating DSS colitis in conventionally housed animals but protective under SPF/microbiota-reduced conditions (PMC9274733). In the IL-37-transgenic DSS model, IL-37 mRNA was induced only upon epithelial barrier disruption (2011 PNAS, PMID 21873195). This positions luminal microbial exposure as a plausible modifier of the human disease, though unproven in patients.

---

## 6. Mechanism / Pathophysiology

**Ordered causal chain (initiating lesion → clinical manifestation):**

1. **Homozygous IL37 c.530T>C (p.I177T)** places a polar Thr in the β-barrel domain of IL-37, which **leads to** protein destabilization/misfolding (structural modeling + cycloheximide chase; PMID 33674380).
2. Destabilized IL-37 **results in** rapid turnover via endoplasmic reticulum–associated degradation (`GO:0036503`) and **leads to** a secretion defect — little mature IL-37 is released (PMID 33674380). *(Branch: intracellularly, caspase-1–processed mutant IL-37 also translocates poorly to the nucleus after IL-1β stimulation — a second, inferred loss-of-function arm.)*
3. Loss of secreted/functional IL-37 **removes** the normal anti-inflammatory brake. Mechanistically, wild-type IL-37 normally signals by (a) binding **IL-18Rα (IL-18R1)** and recruiting the inhibitory co-receptor **IL-1R8/SIGIRR**, and (b) intracellularly via caspase-1 cleavage and **Smad3** partnering to the nucleus — both arms suppressing NF-κB/MAPK and proinflammatory transcription (review PMID 35837057). Loss of this **results in** unopposed innate immune signaling.
4. Unrestrained signaling **leads to** hyperactivated mononuclear phagocytes: patient iPSC-derived macrophages showed increased activation markers (CD80, CD38), reduced HLA-DR, elevated IL-1R3/IL-18R1, and **significantly overproduced TNF** after LPS and IL-1β stimulation (`CL:0000235 (macrophage)`; PMID 33674380).
5. Excess TNF and other proinflammatory mediators in the colonic mucosa **result in** mucosal immune activation, cryptitis and apoptotic crypt abscesses — i.e., **tissue damage** of the colonic/rectal epithelium.
6. This **manifests clinically** as infantile ulcerative colitis: diffuse colonic/rectal ulceration, bloody diarrhea, anemia and systemic inflammation (elevated CRP/ESR, leukocytosis) (PMID 33674380).

**Upstream vs downstream:** The IL37 mutation and resulting protein instability/secretion failure are **upstream**; cytokine dysregulation (↑TNF), macrophage hyperactivation, mucosal inflammation and ulceration are **downstream**.

**Molecular pathways (from IL-37 biology, PMID 35837057):** IL-37 normally dampens **NF-κB, MAPK/ERK/JNK, PI3K and STAT3** signaling (in part via induction of protein tyrosine phosphatases) and modulates **mTOR** via IL-1R8; intracellular IL-37/phospho-Smad3 complexes act as transcriptional regulators. Loss of IL-37 therefore de-represses these proinflammatory cascades. Suggested pathway/process GO terms: `GO:0006954 (inflammatory response)`, `GO:0050728 (negative regulation of inflammatory response)`, `GO:0001818 (negative regulation of cytokine production)`, `GO:0005125 (cytokine activity)`.

**Cellular processes:** innate immune activation / chronic inflammation; macrophage and monocyte (`CL:0000576 (monocyte)`; patient CD14+ monocytes had increased intracellular IL-37) and dendritic-cell (`CL:0000451 (dendritic cell)`) activation; apoptotic crypt epithelial injury.

**Immune involvement:** This is fundamentally an **innate immune dysregulation / autoinflammatory** mechanism — loss of a cytokine "fundamental inhibitor of innate immunity" causing excessive TNF/proinflammatory output, not a classical adaptive autoimmunity or immunodeficiency (immunophenotyping was normal) (PMID 33674380).

**Protein dysfunction:** misfolding + loss of function + accelerated ERAD degradation + secretion failure (UniProt VAR_086000; PMID 33674380). Subcellular compartments implicated: **endoplasmic reticulum** (degradation site) and **nucleus** (impaired Smad3-dependent translocation).

**Molecular profiling / advanced technologies:** The study used patient **iPSC-derived macrophages**, immunoblot, flow cytometry, and transduced cell-line cytokine assays; no transcriptomic/proteomic/metabolomic/single-cell atlases of IBD31 exist (n=1).

---

## 7. Anatomical Structures Affected

- **Primary organ:** colon and rectum (`UBERON:0001155 (colon)`, `UBERON:0001052 (rectum)`, `UBERON:0000059 (large intestine)`) — diffuse ulceration throughout colon and rectum (PMID 33674380).
- **Spared/secondary:** the **ileum** (`UBERON:0002116 (ileum)`) was explicitly normal-appearing, distinguishing this from ileal Crohn disease (PMID 33674380).
- **Body system:** digestive system; with secondary **hematologic** (anemia) and **systemic inflammatory** involvement.
- **Tissue/cell level:** colonic mucosa (`UBERON:0000317 (colonic mucosa)`, `UBERON:0001242 (intestinal mucosa)`), with lymphoplasmacytic infiltration of the lamina propria (`UBERON:0007177 (lamina propria of mucosa of colon)`), cryptitis and apoptotic crypt abscesses; epithelial (crypt) cells (`CL:0002563 (intestinal epithelial cell)`) are injured, while hyperactivated macrophages/monocytes (`CL:0000235`, `CL:0000576`) drive inflammation (PMID 33674380). IL-18Rα and IL-1R8 — the IL-37 receptor components — are highly expressed in the GI tract (PMID 33674380).
- **Subcellular:** endoplasmic reticulum (mutant degradation) and nucleus (impaired IL-37 translocation).
- **Lateralization:** not applicable — diffuse, bilateral/pan-colonic involvement.

---

## 8. Temporal Development

- **Onset:** **Infantile** — presentation at ~4 months of age (PMID 33674380); falls within very-early-onset IBD (diagnosed <6 years, with this case in the infantile <6-month subset). Onset pattern: subacute/chronic with recurrent flares.
- **Progression:** Severe and active at presentation but **treatment-induced remission** was achieved; "well controlled for over a year" on mesalamine, corticosteroids and azathioprine (PMID 33674380). Natural (untreated) course is unknown beyond the acute severe presentation.
- **Course pattern:** relapsing/episodic bloody diarrhea prior to treatment; expected to be **chronic/lifelong** given the Mendelian basis, though durable control was achieved.
- **Critical window for intervention:** early recognition in infancy; the authors note that if the patient relapses, anti-TNF therapy may be specifically beneficial given the TNF-driven mechanism (PMID 33674380).

---

## 9. Inheritance and Population

- **Inheritance:** **Autosomal recessive** (OMIM 619398; PMID 33674380). Proband homozygous, unaffected mother heterozygous.
- **Penetrance / expressivity:** cannot be estimated (n=1 homozygote); presumed high penetrance for biallelic LOF.
- **Carrier frequency / founder effect:** The variant is ultra-rare (gnomAD MAF 7.07×10⁻⁶, no homozygotes) and was found in a **consanguineous Turkish family**; no founder effect established (PMID 33674380). Consanguinity is the operative population-genetic factor.
- **Anticipation / mosaicism:** not applicable / not reported.
- **Epidemiology:** IBD31 itself is **vanishingly rare — a single reported case**; no prevalence/incidence figures exist. For context, the parent category **VEO-IBD** constitutes ~3–15% of pediatric IBD, with one review citing incidence ~4.37 and prevalence ~14 per 100,000 children; monogenic causes are found in a minority of VEO-IBD (estimates range widely, e.g. ~32% in a consanguinity-enriched northern-Indian tertiary cohort of 48, versus ~70–80% of VEO-IBD having no identified single-gene cause in most series), and the overall incidence/prevalence of monogenic IBD remains unknown (VEO-IBD epidemiology literature, PMC9455789).
- **Demographics:** reported in a male infant of Turkish descent; no sex predilection can be inferred from one case. Consanguineous populations are expected to be at higher risk for recessive presentation.

---

## 10. Diagnostics

- **Laboratory:** complete blood count (anemia, leukocytosis), inflammatory markers (**elevated CRP and ESR**); stool/microbiology workup to exclude infection (negative in proband); immunophenotyping (normal for age) (PMID 33674380). Relevant lab HPO terms: `HP:0011227`, `HP:0003565`, `HP:0001974`, `HP:0001903`.
- **Endoscopy/colonoscopy:** diffuse ulcers with wide-based crater formation throughout colon and rectum, normal-appearing ileum (PMID 33674380).
- **Histopathology (biopsy):** diffuse lymphoplasmacytic infiltration, cryptitis, apoptotic crypt abscesses — supporting infantile ulcerative colitis (PMID 33674380).
- **Genetic testing (diagnostic gold standard here):** **Trio whole-exome sequencing** identified the homozygous IL37 variant after excluding known VEO-IBD genes; Sanger confirmation and segregation (PMID 33674380). WES/WGS and VEO-IBD/inborn-errors-of-immunity gene panels are the appropriate approach; single-gene IL37 testing applies for cascade testing of relatives. The disease is not a chromosomal/repeat-expansion/mitochondrial disorder, so karyotype/CMA/FISH/mtDNA/repeat testing are not indicated for diagnosis.
- **Biomarkers:** no validated IBD31-specific biomarker; mechanistically, elevated intracellular IL-37 in monocytes (immunoblot/flow) and TNF hyperproduction were diagnostic clues in the research setting (PMID 33674380).
- **Clinical criteria / differential diagnosis:** Must be distinguished from other monogenic VEO-IBD causes — notably **IL-10/IL-10R deficiency** (the paper contrasts IBD31 with IL-10/IL-10R-deficient patients, who may require hematopoietic stem cell transplant), IPEX, CGD, and other inborn errors of immunity presenting as infantile colitis (PMID 33674380). The normal ileum and pan-colonic ulceration point toward ulcerative-colitis-type disease rather than Crohn disease.
- **Screening:** cascade/carrier testing of at-risk consanguineous family members for the IL37 variant is the applicable screening approach (authors suggest genetic screening for IL37 variants in at-risk families, PMID 33674380); no newborn-screening program exists.

---

## 11. Outcome / Prognosis

- **Survival/mortality:** No mortality data (single case; patient survived and improved). No life-expectancy figures exist for IBD31.
- **Treatment response:** **Favorable** in the only case — GI symptoms resolved with marked endoscopic and histologic improvement; disease well-controlled for over a year on standard immunosuppression (PMID 33674380).
- **Morbidity/complications:** anemia and systemic inflammation during active disease; mild residual motor developmental delay; no broader immunodeficiency observed to date (PMID 33674380).
- **Prognostic factors:** early diagnosis and immunosuppressive response appear favorable; the TNF-driven mechanism predicts likely benefit from anti-TNF therapy on relapse (PMID 33674380).
- **Prognostic biomarkers:** none validated; TNF overproduction is a mechanistically rational candidate.
- **Recovery potential:** with treatment, substantial clinical/mucosal recovery was achieved; untreated prognosis presumed poor given severity at presentation.

---

## 12. Treatment

Treatment is empirical (extrapolated from standard pediatric IBD/UC management plus mechanism), based on the single case:

- **Pharmacotherapy used in the proband (PMID 33674380):**
  - **Mesalamine** (5-aminosalicylic acid; `CHEBI:6775 (mesalamine)`, `NCIT:C29249 (Mesalamine)`)
  - **Corticosteroids** (`CHEBI:24261 (glucocorticoid)`; `NCIT:C122080 (Systemic Corticosteroid Therapy)`), with a 5-month taper
  - **Azathioprine** (`CHEBI:2948 (azathioprine)`; `NCIT:C290 (Azathioprine)`) as steroid-sparing maintenance
  - Initial empiric **hypoallergenic diet** (for suspected food allergy, before diagnosis)
- **Mechanism-directed / future therapy:** The authors propose that on relapse the patient "may specifically benefit from **TNF-blockade therapy**" given TNF overproduction — e.g., anti-TNF agents such as infliximab (`NCIT:C1789 (Infliximab)`; `NCIT:C15577 (Anti-Tumor Necrosis Factor Therapy)`) (PMID 33674380). They also pose **recombinant IL-37 as a potential cytokine therapeutic** for IBD and other inflammatory conditions (hypothesis, untested) (PMID 33674380).
- **Contrast with other monogenic IBD:** Unlike IL-10/IL-10R deficiency, which "may need **hematopoietic stem cell transplants**" (`NCIT:C15431 (Hematopoietic Cell Transplantation)`), IBD31 responded to standard immunosuppression (PMID 33674380).
- **Pharmacogenomics:** For azathioprine, standard TPMT/NUDT15-guided dosing applies (general pediatric IBD practice; not IBD31-specific).
- **Experimental:** No IBD31-specific clinical trials (NCT) exist. Recombinant/therapeutic IL-37 and IL-37-pathway modulation are areas of active preclinical interest in inflammatory disease generally (PMID 35837057).

---

## 13. Prevention

- **Primary prevention:** For a recessive monogenic disease, prevention centers on **genetic counseling and carrier/cascade testing** in consanguineous families carrying the IL37 variant; the authors explicitly suggest genetic screening for IL37 variants in at-risk families (PMID 33674380). Preimplantation or prenatal genetic testing is theoretically applicable where a familial variant is known.
- **Secondary prevention:** early recognition of infantile bloody diarrhea with systemic inflammation → prompt genetic diagnosis and treatment to induce remission before complications.
- **Tertiary prevention:** immunosuppressive maintenance (azathioprine) to prevent relapse; anticipatory plan for anti-TNF therapy on relapse (PMID 33674380).
- **Immunization / public-health / environmental interventions:** not applicable (non-infectious Mendelian disease).
- **Counseling:** genetic counseling for 25% recurrence risk in future pregnancies of carrier couples (standard autosomal-recessive risk).

---

## 14. Other Species / Natural Disease

- **Taxonomy:** The causal gene is human (**IL37**, Homo sapiens). Notably, **IL37 has no mouse ortholog** — rodents lack an IL-37 gene, which is central to why humanized IL-37-transgenic mice are used to study its function (IL-37 biology; 2011 transgenic DSS study, PMID 21873195). Consequently there is no naturally occurring murine equivalent of IBD31.
- **Breed / natural disease in companion animals/wildlife (OMIA):** none identified for IL37-related IBD; not retrieved.
- **Orthologous genes / evolutionary conservation:** IL37 orthologs exist in various mammals but are **absent in the standard laboratory mouse and rat**, limiting comparative models (PMID 21873195; PMID 35837057).
- **Zoonotic potential / cross-species transmission:** not applicable (genetic, non-transmissible).

---

## 15. Model Organisms

Because mice lack an endogenous IL-37 gene, modeling relies on **human IL-37 transgenic (hIL-37tg) mice** and patient-derived cells rather than conventional knockouts:

- **Human IL-37 transgenic mice in DSS colitis (2011 PNAS, PMID 21873195):** hIL-37tg mice were **protected** from dextran sulfate sodium (DSS) colitis — clinical disease scores reduced ~50% (P<0.001) and histologic colitis indices about one-third lower than wild-type, with decreased leukocyte recruitment into the colonic lamina propria. Ex vivo colonic explants released ~5-fold less IL-1β and ~13-fold less TNF-α, with ~6-fold more IL-10. IL-37 from hematopoietic cells was sufficient (bone-marrow chimeras protected WT recipients). IL-37 transcripts appeared only upon epithelial barrier disruption. This model supports the causal direction that **loss of IL-37 function promotes colitis**.
- **Microbiome-dependent model (PMC9274733):** IL-37 overexpression **aggravated** DSS colitis in conventionally housed mice but protected SPF/microbiota-depleted mice — demonstrating that IL-37's colitis effect is context/microbiome-dependent; a caution for interpreting the human disease.
- **IL-10-deficient × IL-37-transgenic mice:** IL-37 transgene expression protected IL-10KO mice from colon carcinogenesis (chronic colitis model) (colitis literature, as surfaced in search).
- **Patient-derived cellular models (PMID 33674380):** The definitive IBD31 "model" is **patient iPSC-derived macrophages** and transduced human cell lines (HEK293T, Jurkat, THP-1), which recapitulated the disease mechanism — mutant IL-37 instability, ERAD degradation, secretion failure, failure to suppress TNF, and macrophage hyperactivation/TNF overproduction.

**Model characteristics / limitations:** Transgenic-overexpression and cell-based systems capture IL-37's anti-inflammatory function and the mutant's loss of function, but **no model exactly reproduces the homozygous human LOF state in vivo**, and the absence of a native murine IL37 gene means mouse data cannot fully mirror human physiology. The microbiome-dependence adds a major confound. No dedicated IBD31 animal-model database entry exists; resources are the hIL-37tg line (research-lab derived) and patient iPSC lines.

---

## Evidence Summary & Source Quality

- **Primary human clinical + functional evidence (single patient):** Zhang ZZ, Zhang Y, He T, Sweeney CL, Baris S, Karakoc-Aydiner E, Yao Y, Ertem D, Matthews HF, Gonzaga-Jauregui C, Malech HL, Su HC, Ozen A, Smith KGC, Lenardo MJ. "Homozygous IL37 mutation associated with infantile inflammatory bowel disease." *Proc Natl Acad Sci U S A.* 2021 Mar 9;118(10):e2009217118. **PMID 33674380**; PMC7958356; DOI 10.1073/pnas.2009217118. Abstract key point (summarized from the record): a 4-month-old male from a consanguineous family with a homozygous loss-of-function IL37 mutation, whose cells show increased intracellular IL-37 and proinflammatory cytokine production, with mutant IL-37 unstable/poorly secreted and unable to suppress proinflammatory cytokines; iPSC-derived macrophages were activated, hyper-responsive to LPS/IL-1β, and overproduced TNF — illustrating monogenic contributions to infantile IBD and the IL-18/IL-37 axis in colonic homeostasis.
- **IL-37 biology (review):** Zeng H, Zhou K, Ye Z. "Biology of interleukin-37 and its role in autoimmune diseases (Review)." *Exp Ther Med.* 2022;24(2):495. **PMID 35837057**; PMC9257848; DOI 10.3892/etm.2022.11422.
- **Model organism / colitis (mouse):** 2011 PNAS IL-37-transgenic DSS colitis study (**PMID 21873195**); microbiome-dependent colitis study (PMC9274733).
- **Human IBD cytokine levels (in vitro/clinical, small):** "The Possible Role of the Novel Cytokines IL-35 and IL-37 in Inflammatory Bowel Disease" (PMC4151582) — serum IL-37 decreased in UC/CD vs controls; mucosal IL-37b reported increased in inflamed IBD mucosa in a separate 2013 study (surfaced in search; PMID not retrieved — treat as lower-confidence).
- **VEO-IBD epidemiology (reviews/cohorts):** PMC9455789 and related VEO-IBD literature.
- **Database records:** OMIM 619398; MedGen C5444224; NCBI Gene 27178; EBI OLS4 for all ontology CURIEs; UniProt variant VAR_086000.

**Evidence caveats:** (1) The entire clinical phenotype of IBD31 rests on **one patient**, so frequencies, penetrance, prognosis and sex/population distributions are not establishable. (2) OMIM, Orphanet, GeneCards and several full-text HTML sources could not be retrieved (proxy refusals / bot-checks); gene, variant, clinical and mechanistic facts were instead obtained via NCBI E-utilities (PubMed abstract, PMC full-text XML, Gene XML), NCBI MedGen, and the EBI OLS4 API. (3) Some literature on IL-37 in colitis is contradictory (protective vs microbiome-dependent exacerbation), reflecting genuine biological context-dependence rather than a settled consensus.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 10 |
| Resolved | 9 |
| Unresolved (possible confabulation) | 1 |
| Unverifiable | 0 |
| Quoted claims checked | 3 |
| Quoted claims found in source | 3 |
| Quoted claims **not** found in source | 0 |
| References weighed for topical relevance | 9 |
| On topic | 5 |
| Off topic | 0 |

### Unresolved references

These identifiers did not resolve to a record and may be fabricated. A lookup that failed for transport reasons is indistinguishable from one that failed because the record does not exist, so spot-check before acting on them:

- `DOI:10.1073/pnas.2009217118` (1 mention) - Identifier did not resolve to a record

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 39 |
| Resolved | 37 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 1 |
| Terms whose name was checked | 32 |
| Terms named correctly | 32 |
| Terms named as a **different** term | 0 |

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `NC_000002.12:112` (1 mention)

37 of 39 terms resolved to a current term; the rest could not be looked up either way.