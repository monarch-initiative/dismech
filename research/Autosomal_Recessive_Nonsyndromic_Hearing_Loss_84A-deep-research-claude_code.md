---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-31T00:19:16.266221'
end_time: '2026-12-31T00:22:59.518292'
duration_seconds: 223.25
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Autosomal Recessive Nonsyndromic Hearing Loss 84A
  mondo_id: MONDO:0013249
  category: Mendelian
  causal_genes: PTPRQ
  omim_id: OMIM:613391
  synonyms: DFNB84A; deafness, autosomal recessive 84A; deafness, autosomal recessive
    84A, with vestibular dysfunction; PTPRQ autosomal recessive nonsyndromic deafness;
    PTPRQ-related autosomal recessive hearing loss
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
  total_cost_usd: 1.0827511100000002
  session_id: 188ffee1-18ec-421b-a095-7dd831b02454
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 88
  retrieval_calls: 86
  assistant_text_blocks: 1
citation_count: 13
reference_validation:
  total_references: 24
  verified: 24
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 4
  quotes_valid: 2
  quotes_unsupported: 2
  unsupported_quote_references:
  - PMC:PMC10787140
  - PMID:25919374
  relevance_assessed: 24
  on_topic: 18
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 48
  verified: 44
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 36
  labels_matching: 36
  not_configured: 3
  not_configured_terms:
  - DOID:0110529
  - ORPHA:90636
  - MGI:1096349
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Autosomal Recessive Nonsyndromic Hearing Loss 84A
- **MONDO ID:** MONDO:0013249 (if available)
- **Causal gene(s):** PTPRQ
- **OMIM:** OMIM:613391
- **Synonyms:** DFNB84A; deafness, autosomal recessive 84A; deafness, autosomal recessive 84A, with vestibular dysfunction; PTPRQ autosomal recessive nonsyndromic deafness; PTPRQ-related autosomal recessive hearing loss
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Autosomal Recessive Nonsyndromic Hearing Loss 84A** covering all of the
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

**Scope.** This report covers MONDO:0013249 (autosomal recessive nonsyndromic hearing loss 84A), OMIM 613391, DFNB84A. It is caused by **biallelic (recessive) variants in *PTPRQ*** (protein tyrosine phosphatase receptor type Q; HGNC:9679, 12q21.31). *PTPRQ* is also linked to a separate dominant form, DFNA73 (OMIM 617663), caused by heterozygous variants in its last coding exon. That form is a different disease and is mentioned here only to tell the two apart.

**How this was researched.** I could not run direct NCBI E-utilities queries or reach Orphanet, ClinVar, gnomAD or ClinGen pages. Several PubMed and PMC pages were also blocked by a cookie wall or captcha. Where a fact rests only on a search-engine snippet or a third-party mirror, I say so. I did not invent PMIDs or identifiers I could not retrieve.

---

## 1. Disease Information

**Overview.** DFNB84A is a rare, autosomal recessive, nonsyndromic sensorineural hearing loss. It usually starts at birth or in early childhood, ranges from moderate to profound, and typically gets worse over time. In the first families described it came with vestibular (balance) dysfunction.
- The founding paper is Schraders et al. 2010 (PMID 20346435; https://pmc.ncbi.nlm.nih.gov/articles/PMC2850434). Its abstract states: "The hearing loss is accompanied by vestibular dysfunction in all affected individuals" and "Progression of the hearing loss was observed in both families." The authors also note that "no symptoms other than deafness were observed in the patients."

**Identifiers**
| Resource | ID |
|---|---|
| MONDO | MONDO:0013249 (autosomal recessive nonsyndromic hearing loss 84A) |
| OMIM (phenotype) | 613391 (Deafness, autosomal recessive 84A) |
| OMIM (gene) | 603317 (*PTPRQ*) |
| DOID | DOID:0110529 (MONDO cross-reference, via OLS) |
| UMLS / MedGen / GARD | C3150654 / 462004 / 0022634 (MONDO cross-references, via OLS) |
| Orphanet | No disease-specific ORPHA code found. It falls under the umbrella entry "Autosomal recessive nonsyndromic sensorineural deafness type DFNB" (ORPHA:90636). A PhenoDis mirror of that entry lists prevalence as "No data available" (https://iegext02.helmholtz-munich.de/phenodis/disease/show/7118). |
| ICD-10 / ICD-11 / MeSH | No disease-specific code. The MONDO record lists no ICD or MeSH cross-references (OLS lookup). In practice, generic sensorineural hearing loss codes are used (not retrieved). |
| Gene | HGNC:9679 (PTPRQ); Entrez 374462; Ensembl ENSG00000139304; MANE Select NM_001145026.2 / ENST00000644991.3 (HGNC REST) |

**Synonyms:** DFNB84A; DFNB84; deafness, autosomal recessive 84A; deafness, autosomal recessive 84A, with vestibular dysfunction; PTPRQ-related autosomal recessive hearing loss. MGI also lists the human gene synonyms PTPGMC1 and R-PTP-Q (https://www.informatics.jax.org/marker/MGI:1096349).

**Parent term.** The broad parent concept is autosomal recessive nonsyndromic hearing loss. OLS has no exact match for that label: a search returned only numbered subtypes (e.g., MONDO:0009076, DFNB1A), so no parent MONDO term is given here.

**Source of evidence.** Everything here is aggregated disease-level knowledge (OMIM, MONDO) built from published case reports and small cohorts. There are no EHR-based data.

---

## 2. Etiology

**Primary cause.** The disease is purely genetic: biallelic loss-of-function (or hypomorphic missense) variants in *PTPRQ*.

**Genetic risk factors**
- **Homozygous variants in consanguineous families.** The Moroccan family's parents were first cousins (PMID 20346435).
- **Compound heterozygous variants in non-consanguineous families.** Examples:
  - Chinese family 1572 (PMID 25919374)
  - A Han Chinese family (PMID 35899188)
  - 10 of 13 Japanese patients (PMID 38674423)
- **Distant shared ancestry.** The Dutch "nonconsanguineous" family had parents sharing a distant common ancestor (inbreeding coefficient about 0.009–0.016; PMID 20346435).

**Environmental risk factors.** None are known or documented for this disease.

**Protective factors.** None are documented, genetic or environmental.

**Modifiers and gene-environment interactions.** None are known.
- Schraders et al. suggested that residual activity of the missense protein (p.Arg457Gly) explains the milder early phenotype in the Moroccan family. That is an allelic effect, not a modifier gene.
- Speculative (not shown for DFNB84A): progressive hair-cell disorders could in principle be worsened by noise or ototoxic drugs. No PTPRQ-specific data were found.

---

## 3. Phenotypes

| Phenotype | HPO term | Onset | Severity | Progression | Frequency / notes | Source |
|---|---|---|---|---|---|---|
| Sensorineural hearing loss | HP:0000407 (Sensorineural hearing impairment) | Congenital or childhood | Moderate to profound | Progressive | 100% (defining) | PMID 20346435; 38674423 |
| Bilateral involvement | HP:0008619 (Bilateral sensorineural hearing impairment) | — | — | — | All reported cases bilateral | PMID 20346435; 38674423 |
| Congenital onset | HP:0008527 (Congenital sensorineural hearing impairment) | Neonatal | — | — | Japan: 5 of 11 congenital, 2 prelingual (<6 y), 4 postlingual (6–13 y); "Nobody had adulthood onset HL." | PMID 38674423 |
| Prelingual hearing loss | HP:0000399 (Prelingual sensorineural hearing impairment) | Infancy | — | — | Failed newborn or infant screening in Chinese and Moroccan families | PMID 35899188; 25919374; 20346435 |
| Progressive hearing loss | HP:0000408 (Progressive sensorineural hearing impairment) | — | — | Slow to marked | Japan: "All 11 patients had progressive HL." One patient went from PTA ~50 dB to >120 dB over 20 years. Moroccan child: 2.4–3.4 dB/year (one ear). Chinese child: ~1–2 dB/year at low frequencies. | PMID 38674423; 20346435; 25919374 |
| Moderate hearing loss | HP:0012713 (Moderate hearing impairment) | — | — | — | Typical in early childhood or with missense alleles; 3 of 12 in the Japanese cohort | PMID 38674423; 20346435 |
| Severe hearing loss | HP:0008625 (Severe sensorineural hearing impairment) | — | — | — | 4 of 12 in the Japanese cohort | PMID 38674423 |
| Profound hearing loss | HP:0012715 (Profound hearing impairment) | — | — | — | 5 of 12 in the Japanese cohort; Dutch adults with a nonsense variant | PMID 38674423; 20346435 |
| High-frequency or downsloping audiogram | HP:0005101 (High-frequency hearing impairment) | — | — | High frequencies worsen first | Flat in 8 of 12, steeply sloping in 4 of 12; "high-frequency hearing worsened earlier than low-frequency hearing" (abstract, paraphrased) | PMID 38674423; 35899188 |
| Vestibular hypofunction | HP:0001756 (Vestibular hyporeflexia) | Childhood | Severe hyporeflexia | — | Present in both original families (caloric and rotatory testing). Absent in Chinese families (PMID 25919374; 35899188). Dizziness or vertigo in 3 of 10 Japanese patients (PMID 38674423). Variable overall. | PMID 20346435 |
| Absent vestibular responses | HP:0008568 (Vestibular areflexia) | Adult | — | — | Both Dutch patients had no response at ages 55–57 | PMID 20346435 |
| Delayed walking | HP:0002194 (Delayed gross motor development) | Infancy | Mild | — | Both Dutch patients walked unaided only at ~2 years. Normal in the Moroccan and Chinese families. | PMID 20346435; 25919374 |

**Other phenotype notes**
- No inner-ear malformation was seen on temporal-bone CT (PMID 25919374; 35899188).
- Kidney and lung function were normal despite PTPRQ expression in fetal kidney and lung (PMID 20346435).
- Sang et al. 2015 (PMID 25788564; abstract via search snippet) found that "Hearing loss levels and progression among the present cases were varied, and there seem to be no obvious correlations between genotypes and the phenotypic features of their hearing loss. The PTPRQ mutations appeared to be responsible for vestibular dysfunction."

**Quality of life.** No disease-specific measures (EQ-5D, SF-36) have been reported.
- The impact comes from communication disability and speech or language development risk. Both Dutch patients lacked spontaneous normal speech (PMID 20346435).
- Balance problems may add to this in people with vestibular involvement.

---

## 4. Genetic / Molecular Information

**Causal gene.** *PTPRQ*, HGNC:9679, OMIM 603317, chromosome 12q21.31 (GRCh38 chr12:80,444,235–80,680,273, per an OMIM mirror).
- The gene has **58 exons** with alternatively spliced 5′ exons. Its isoforms carry 15–19 FN3 domains, a transmembrane segment and one intracellular phosphatase domain (PMID 20346435).
- Note: the Japanese cohort used a 45-coding-exon numbering (PMID 38674423).

**Reported pathogenic or likely pathogenic variants (selection)**

Schraders 2010 numbering uses transcript III. Later papers use NM_001145026 or similar.

| Variant | Type | Zygosity / population | Source |
|---|---|---|---|
| c.1491T>A p.(Tyr497*) (exon 19) | Nonsense | Homozygous, Dutch (OMIM 603317.0001) | PMID 20346435 |
| c.1369A>G p.(Arg457Gly) (FN3 domain 5) | Missense | Homozygous, Moroccan (OMIM 603317.0002) | PMID 20346435 |
| c.3125A>G p.(Asp1042Gly) / c.5981A>G p.(Glu1994Gly) | Missense / missense | Compound heterozygous, Chinese | PMID 25919374 |
| c.997G>A (Trp→stop) / c.6603-3T>G | Nonsense / splice | Compound heterozygous, Han Chinese. gnomAD frequency of the splice variant 0.000078 overall; 0.002118 in East Asians (as reported by the authors) | PMID 35899188 |
| c.977G>A p.(Trp326*) / c.6742C>T p.(Gln2248*) | Nonsense / nonsense | Compound heterozygous, Chinese twins (search snippet) | PMID 39205941 |
| 17 variants in 13 Japanese patients (6 nonsense, 4 frameshift, 4 splice, 2 missense, 1 in-frame deletion) | Mostly loss of function | 3 homozygous, 10 compound heterozygous | PMID 38674423 |

The Japanese cohort variants include:
- c.745C>T p.(Arg249*), seen in 3 families including one homozygote
- c.5270G>C p.(Arg1757Thr), in 3 families
- c.3263G>A p.(Trp1088*)
- c.4093+1G>A
- c.1433_1436del p.(Ser479Lysfs*7)
- c.4815C>A p.(Tyr1605*)

**Number of variants and classification**
- About 21 variants had been reported by 2022 (PMID 35899188) and "about 30 causative PTPRQ variants" by 2024 (PMID 38674423).
- ACMG classifications appear in the source papers. For example, the Japanese paper lists c.5270G>C as a VUS in its Table 2, while its text implies pathogenicity.
- I could not retrieve ClinVar or ClinGen gene-validity entries. ClinGen's Hearing Loss Gene Curation Expert Panel curates dominant and recessive gene–disease relationships separately (https://pubmed.ncbi.nlm.nih.gov/39987489/), but PTPRQ's status was not confirmed.

**Origin and mechanism**
- All reported variants are germline. There is no known somatic relevance.
- The mechanism is **loss of function**:
  - Biallelic truncating variants upstream of the last exon are expected to trigger nonsense-mediated decay or remove the transmembrane and phosphatase domains. Schraders et al. predicted that p.Tyr497* affects shaft-connector formation and phosphoinositide phosphatase activity.
  - Missense variants may be hypomorphic.
- Contrast with DFNA73: a heterozygous last-exon nonsense variant, p.(Trp2294*) (PMID 29309402), causes dominant hearing loss. This points to a different (dominant-negative or gain-of-function) mechanism, and in that form "the PTPRQ-related ADNSHL is not associated with vestibular dysfunction" (https://pmc.ncbi.nlm.nih.gov/articles/PMC6815010).

**Modifier genes, epigenetics, chromosomal abnormalities.** None are reported. No microdeletions involving PTPRQ were retrieved.

---

## 5. Environmental Information

There are no known environmental, lifestyle or infectious causes or triggers. Environmental factors are not applicable to the etiology. Avoiding noise and ototoxic drugs is general hearing-health advice and has no PTPRQ-specific evidence.

---

## 6. Mechanism / Pathophysiology

**Causal chain**
1. Biallelic *PTPRQ* loss-of-function variants (nonsense, frameshift, splice, or hypomorphic missense) **lead to** absent or functionally deficient PTPRQ protein in inner-ear hair cells (PMID 20346435). Loss of protein in patients is inferred from variant type and was not measured.
2. PTPRQ is a transmembrane phosphatidylinositol phosphatase concentrated at the base of stereocilia.
   - Its enzymatic activity is mainly toward phosphoinositides rather than phosphotyrosine. Oganesian 2003 (PMID 12802008): "the biologically important enzymatic activity of PTPRQ is as a phosphatidylinositol phosphatase (PIPase)." Seifert 2003 (PMID 12837292): "very low activity against phosphotyrosine but is active against phosphatidylinositol phosphates."
   - Loss of PTPRQ **results in** loss of the hair-bundle shaft connectors. Goodyear 2003 found that Ptprq is "required for formation of the shaft connectors of the hair bundle" (PMID 14534255; mouse).
3. **Branch A (lipid regulation):** PTPRQ is thought to keep PIP₂ (CHEBI:18348, 1-phosphatidyl-1D-myo-inositol 4,5-bisphosphate) low at the stereocilia base.
   - Hirono 2004 (PMID 15473969; snippet) "suggests that Ptprq maintains low PIP(2) levels there."
   - Loss of PTPRQ is **inferred** to disturb phosphoinositide compartmentalization along the stereocilium, which matters for mechanotransduction and adaptation.
4. **Branch B (taper-region membrane–actin complex):**
   - PTPRQ belongs to a taper-region complex that includes myosin VI, radixin, CLIC5 and TPRN. Myosin VI-based transport keeps PTPRQ at the stereocilia base (PMID 18412156). PTPRQ is mislocalized in CLIC5-mutant stereocilia (PMID 24285636).
   - Loss of PTPRQ **leads to** stereocilia fusion and bundle disorganization. A TPRN study states "PTPRQ-deficient mice show severe fusion and degeneration of stereocilia" (https://pmc.ncbi.nlm.nih.gov/articles/PMC10787140; mouse).
5. Steps 3 and 4 **result in** failed maturation of cochlear hair bundles in the first postnatal days, with stereocilia loss in both inner and outer hair cells. MGI's summary of the mouse data also notes reduced transducer currents.
6. This **leads to** progressive degeneration and death of high-frequency (basal) cochlear hair cells (PMID 14534255; mouse). That matches the human pattern of high frequencies worsening first and steady progression (PMID 38674423).
7. **Vestibular branch:** In the utricle, bundles elongate abnormally (up to 50%), with stereocilia loss and fusion but no major hair-cell loss. This **leads to** absent vestibular evoked potentials in 12 of 15 Ptprq⁻/⁻ mice at about 3 months (Goodyear 2012, PLoS One; PMC3303191, retrieved by search snippet). This parallels human vestibular hyporeflexia (PMID 20346435).
8. The clinical result is bilateral sensorineural hearing loss that is congenital or early-onset and progressive, with or without vestibular hypofunction.

**Checklist categories**
- **Pathways:** phosphoinositide metabolism (dephosphorylation of PI(4,5)P₂ and PI(3,4,5)P₃; CHEBI:16618, 1-phosphatidyl-1D-myo-inositol 3,4,5-trisphosphate). The 1.56 Å catalytic-domain crystal structure is described in PMID 23897475.
- **Cellular processes:** stereocilia organization and maturation; hair-cell survival. Overexpression of PTPRQ in cell lines inhibited proliferation and induced apoptosis (PMID 12802008).
- **Immune, metabolic, systemic and epigenetic factors:** no involvement reported.
- **Molecular profiling, single-cell, CRISPR screens:** no DFNB84A-specific data were found.

**Suggested GO terms**
- GO:0060088 (auditory receptor cell stereocilium organization)
- GO:0007605 (sensory perception of sound)
- GO:0050957 (equilibrioception)
- GO:0046856 (phosphatidylinositol dephosphorylation)
- GO:0106019 (phosphatidylinositol-4,5-bisphosphate phosphatase activity)
- GO:0004725 (protein tyrosine phosphatase activity), which is weak for PTPRQ
- GO:0032420 (stereocilium)
- GO:0002141 (stereocilia ankle link). Note: shaft connectors are a distinct link type, and no exact GO term was retrieved for them.

**Cell types**
- CL:0000589 (cochlear inner hair cell)
- CL:0000601 (cochlear outer hair cell)
- CL:0000609 (vestibular hair cell)
- CL:0000855 (sensory hair cell)

---

## 7. Anatomical Structures Affected

- **Primary organ:** UBERON:0001846 (internal ear), specifically:
  - UBERON:0001844 (cochlea)
  - UBERON:0002227 (spiral organ of cochlea)
  - UBERON:0001862 (vestibular labyrinth)
  - UBERON:0001853 (utricle of membranous labyrinth)
  - UBERON:0004721 (crista ampullaris). Crista involvement is inferred from caloric hyporeflexia.
- **Secondary involvement:** none reported. Kidney and lung are clinically normal despite PTPRQ expression there (PMID 20346435).
- **Body systems:** sensory (auditory and vestibular) nervous system.
- **Subcellular:** GO:0032420 (stereocilium), at the base or taper region. PTPRQ shows a base-to-apex gradient in cochlear hair cells (PMID 20346435; PMID 18412156).
- **Lateralization:** bilateral and usually symmetric. Asymmetric progression was seen in one Moroccan child (PMID 20346435).

---

## 8. Temporal Development

- **Onset:** congenital or early childhood, insidious. No adult onset has been reported in the largest cohort (PMID 38674423).
- **Progression:** chronic, lifelong and progressive, at a variable rate.
  - Moroccan child: 2.4–3.4 dB/year (one ear).
  - Chinese child: about 1–2 dB/year.
  - One Japanese patient went from moderate to profound over 20 years.
  - Dutch patients went from severe to profound starting at ages 30 and 45.
- **Stages:** no formal staging exists. A practical progression runs from moderate (often flat) loss, to steeply sloping high-frequency loss, to severe or profound loss.
- **Remission:** none.
- **Critical periods:** early identification and amplification in infancy, for language development. Cochlear implant timing depends on how fast hearing declines.

---

## 9. Inheritance and Population

- **Inheritance:** autosomal recessive, HP:0000007 (Autosomal recessive inheritance).
- **Penetrance:** appears complete in biallelic carriers. Heterozygous parents are unaffected (PMID 25919374; 35899188).
- **Expressivity:** variable, both for hearing severity and for vestibular involvement. No clear genotype-phenotype correlation exists (PMID 25788564; 35899188). Truncating alleles may be more severe (PMID 20346435).
- **Anticipation and mosaicism:** none reported.
- **Prevalence:** unknown and very rare.
  - The 2015 Chinese study noted only "two reports worldwide" (PMID 25919374).
  - In the 2024 Japanese cohort, 13 of 15,684 patients with sensorineural hearing loss (about 0.08%) had biallelic PTPRQ variants (PMID 38674423).
- **Populations reported:** Dutch, Moroccan, Palestinian (DFNB84 locus first mapped in two Palestinian families, per PMID 20346435), Chinese, Japanese, US (Iowa cohort, PMID 25788564), and a Kazakh family (search snippet only).
- **Recurrent alleles and founder effects:** the Japanese recurrent alleles p.Arg249* and p.Arg1757Thr suggest possible founder alleles, but no haplotype analysis was retrieved. The splice variant c.6603-3T>G is enriched in East Asians (0.2%, per PMID 35899188).
- **Consanguinity:** contributes to cases (Moroccan family), but non-consanguineous compound heterozygotes are common.
- **Carrier frequency and sex ratio:** carrier frequency was not retrieved (gnomAD was inaccessible). No sex bias is expected or reported.

---

## 10. Diagnostics

- **Audiology:**
  - Newborn hearing screening (OAE or AABR)
  - Pure-tone audiometry, ABR and ASSR (used in PMID 35899188)
  - Serial audiograms to document progression
  - Normal OAEs at 13 months were seen in one Moroccan child (PMID 20346435), suggesting outer hair cell function can be partly preserved early on.
- **Vestibular testing:** caloric and rotatory electronystagmography (PMID 20346435); clinical tests such as Romberg and tandem gait (PMID 25919374). Modern options would include vHIT and VEMP; no PTPRQ-specific data were retrieved for these.
- **Imaging:** temporal-bone CT or MRI is normal and helps exclude malformations (PMID 25919374).
- **Laboratory tests and biomarkers:** none.
- **Genetic testing:**
  - Use a multigene hearing-loss panel or exome sequencing. For example, a 63-gene panel was used in 15,684 Japanese patients (PMID 38674423), targeted genomic enrichment in the Iowa cohort (PMID 25788564), and exome sequencing in PMID 25919374.
  - Because the gene has 58 exons and many isoforms, coverage of alternative 5′ exons should be checked.
  - Splice variants may need RNA studies; c.6603-3T>G was only predicted to affect splicing, not tested.
  - CMA, karyotype, FISH, mtDNA and repeat-expansion testing are not relevant, except when excluding differential diagnoses.
- **Differential diagnosis:**
  - Other recessive nonsyndromic hearing loss genes: GJB2 (DFNB1), SLC26A4 (the latter with an enlarged vestibular aqueduct visible on imaging)
  - Usher syndrome type 1 or 3: hearing loss with vestibular dysfunction plus retinitis pigmentosa, so an eye examination is warranted
  - Congenital CMV infection
  - DFNA73: dominant inheritance, no vestibular dysfunction
- **Screening:** universal newborn hearing screening catches congenital cases. Childhood-onset cases may pass, so later surveillance is needed. Cascade carrier testing is possible for relatives.

---

## 11. Outcome / Prognosis

- **Survival:** normal life expectancy. No disease-related mortality has been reported or would be expected.
- **Morbidity:** progressive hearing disability, possible speech or language impairment, and balance problems (delayed walking, hyporeflexia).
- **Prognostic factors:**
  - Truncating genotypes are possibly more severe (PMID 20346435), but there is no consistent correlation (PMID 35899188).
  - High-frequency hearing deteriorates first (PMID 38674423).
- **Recovery:** no spontaneous recovery. Function can be rehabilitated with hearing aids or cochlear implants.

---

## 12. Treatment

- **Drug therapy and pharmacogenomics:** none. No disease-modifying drugs exist.
- **Hearing aids:** NCIT:C183182 (Hearing Aid). Used for moderate-to-severe stages. Moroccan children were fitted at age 3.5 (PMID 20346435), and aided thresholds of about 30–45 dB were reached (PMID 35899188).
- **Cochlear implants:** NCIT:C157820 (Cochlear Implant).
  - Five Japanese recipients had favorable results, with a mean aided sound-field threshold of about 30 dB.
  - One patient reached 84% monosyllable, 100% word and 100% sentence discrimination 5 years after implantation (PMID 38674423).
  - The source paper attributes good outcomes to preserved spiral ganglion (UBERON:0000395, cochlear ganglion) neurons, because the defect lies in hair cells. This rationale is inferred.
- **Rehabilitation:** speech and language therapy; vestibular rehabilitation for patients with balance problems (general practice, not PTPRQ-specific).
- **Gene, RNA and cell therapy:**
  - No PTPRQ-specific gene therapy studies or clinical trials were found.
  - AAV rescue of the partner protein TPRN in mice (https://pmc.ncbi.nlm.nih.gov/articles/PMC10787140) is the closest precedent.
  - The ~7.5 kb PTPRQ coding sequence (PMID 20346435) exceeds the capacity of a single AAV, so dual-vector strategies would be needed. This is inferred.
  - NCIT:C15238 (Gene Therapy) is listed only as a future concept.
- **Clinical trials:** no NCT entries identified.

---

## 13. Prevention

- **Primary prevention:** genetic counseling (NCIT:C15240, Genetic Counseling) for carrier couples. Each pregnancy carries a 25% recurrence risk under autosomal recessive inheritance. Prenatal or preimplantation testing is possible once both familial variants are known.
- **Secondary prevention:** newborn hearing screening, genetic testing (NCIT:C15709, Genetic Testing), and early amplification.
- **Tertiary prevention:** serial audiometry, timely cochlear implantation, and fall prevention for patients with vestibular loss.
- **Not applicable:** vaccines, prophylactic drugs and public-health measures. CMV prevention is relevant only to the differential diagnosis.

---

## 14. Other Species / Natural Disease

- **Naturally occurring disease:** no PTPRQ-related disease in animals was found. OMIA was not searched successfully.
- **Orthologs:**
  - Mouse *Ptprq*: MGI:1096349, NCBI Gene 237523, chromosome 10 (MGI)
  - Chicken: Ptprq localizes to hair bundles, matching the 275-kDa hair-cell antigen, a shaft-connector component (PMID 14534255). NCBITaxon:9031 (Gallus gallus).
  - Zebrafish (NCBITaxon:7955, Danio rerio): only a kidney-development preprint was found (PubMed search). No otic data were retrieved.
- **Conservation:** the role in hair-bundle shaft connectors is conserved between bird and mammal (PMID 14534255).
- **Zoonotic potential:** not applicable.

---

## 15. Model Organisms

| Model | Description | How well it matches human disease | Source |
|---|---|---|---|
| Ptprq knockout mouse (NCBITaxon:10090, Mus musculus), CAT-KO line (targeted to the catalytic domain) | Shaft connectors absent; bundle defects within 2 days of birth; many stereocilia missing in inner and outer hair cells by P8; progressive loss of basal (high-frequency) hair cells; deafness; reduced transducer currents (MGI summary) | Good match for the auditory disease: progressive, high-frequency-first hair-cell loss | PMID 14534255; MGI:1096349 |
| Second targeted line (TM-KO, transmembrane domain) | Disorganized stereocilia; absent vestibular shaft connectors | Supports the loss-of-function mechanism | Summarized in PMID 20346435; OMIM 603317 |
| Ptprq⁻/⁻ vestibular studies | Utricular bundles elongate (up to 50%) with stereocilia loss and fusion from P5 to P16; persists to 12 months without significant hair-cell loss; vestibular evoked potentials absent in 12 of 15 mice | Matches human vestibular hyporeflexia. Limitation: no obvious behavioral vestibular signs in the mice. | Goodyear et al. 2012, PLoS One (PMC3303191; snippet; PMID not retrieved) |

- **Resources:** MGI lists 9 alleles (4 targeted, 3 endonuclease-mediated, 1 ENU, 1 other chemically induced, 1 genomic), with 15 annotated phenotypes (https://www.informatics.jax.org/marker/MGI:1096349).
- **Limitations:**
  - Mice do not model the human allele spectrum, such as hypomorphic missense variants.
  - Effects on human speech development cannot be studied.
  - The vestibular phenotype is subclinical in mice.
  - No iPSC-derived or organoid models were found.
- **Uses:** studying hair-bundle linkage formation, phosphoinositide compartmentalization, the myosin VI/TPRN/CLIC5/radixin taper complex, and future gene-therapy tests.

---

### Key references (retrieved this session)
- Schraders M et al. 2010, Am J Hum Genet. PMID 20346435. https://pmc.ncbi.nlm.nih.gov/articles/PMC2850434
- Gao X et al. 2015, PLoS One. PMID 25919374. https://pmc.ncbi.nlm.nih.gov/articles/PMC4412678
- Sang Q et al. 2015, Ann Otol Rhinol Laryngol. PMID 25788564. https://pubmed.ncbi.nlm.nih.gov/25788564/
- Jin Y et al. 2022, Front Genet. PMID 35899188. https://pmc.ncbi.nlm.nih.gov/articles/PMC9310072
- Sakuma N et al. 2024, Genes (Basel). PMID 38674423. https://pmc.ncbi.nlm.nih.gov/articles/PMC11050587
- Novel PTPRQ variants in a Chinese family, 2024, Front Genet. PMID 39205941. https://www.ncbi.nlm.nih.gov/pmc/articles/PMC11349657/
- Eisenberger T et al. 2017 (DFNA73). PMID 29309402. Polish and German dominant confirmatory study: https://pmc.ncbi.nlm.nih.gov/articles/PMC6815010
- Goodyear RJ et al. 2003, J Neurosci. PMID 14534255.
- Goodyear RJ et al. 2012, PLoS One. https://pmc.ncbi.nlm.nih.gov/articles/PMC3303191
- Oganesian A et al. 2003, PNAS. PMID 12802008.
- Seifert RA et al. 2003, Exp Cell Res. PMID 12837292.
- Yu KR et al. 2013, Acta Crystallogr D. PMID 23897475.
- Hirono M et al. 2004, Neuron. PMID 15473969.
- Sakaguchi H et al. 2008. PMID 18412156.
- Salles FT et al. 2014. PMID 24285636.
- Zhang W et al. 2022 (review). PMID 35546749.
- OMIM 603317 (mirror): https://git.lsit.ucsb.edu/publicdata/nih-gov/raw/branch/main/www.ncbi.nlm.nih.gov/omim/603317
- MGI: https://www.informatics.jax.org/marker/MGI:1096349
- ClinGen hearing-loss gene recuration: https://pubmed.ncbi.nlm.nih.gov/39987489/

**Gaps to fill from a networked session:**
- ClinVar variant counts and classifications
- gnomAD carrier frequencies
- ClinGen gene-validity classification for PTPRQ (recessive)
- Orphanet code and prevalence
- Full text of the Goodyear 2012 and Sang 2015 papers

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 24 |
| Resolved | 24 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 4 |
| Quoted claims found in source | 2 |
| Quoted claims **not** found in source | 2 |
| References weighed for topical relevance | 24 |
| On topic | 18 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMC:PMC10787140` *(abstract only)*: "PTPRQ-deficient mice show severe fusion and degeneration of stereocilia"
  - closest text in source: "Here, using biochemistry and dual stimulated emission depletion microscopy imaging, we show that the TPRN, together with its binding proteins CLIC5 and PTPRQ, forms concentric rings in the taper region of stereocilia"
- `PMID:25919374` *(abstract only)*: "two reports worldwide"
  - Text part not found as substring: 'two reports worldwide' (note: only abstract available for PMID:25919374, full text may contain this excerpt)

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 48 |
| Resolved | 44 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 3 |
| Terms whose name was checked | 36 |
| Terms named correctly | 36 |
| Terms named as a **different** term | 0 |

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `DOID:0110529` (1 mention), reported as "MONDO cross-reference, via OLS"
- `ORPHA:90636` (1 mention), reported as "Autosomal recessive nonsyndromic sensorineural deafness type DFNB"
- `MGI:1096349` (6 mentions)

44 of 48 terms resolved to a current term; the rest could not be looked up either way.