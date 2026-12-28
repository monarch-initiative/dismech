---
provider: claude_code
model: claude-haiku-5-5, claude-opus-4-8
cached: false
start_time: '2026-12-23T22:29:28.338696'
end_time: '2026-12-23T22:37:57.235858'
duration_seconds: 508.9
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: TAOK1-Related Neurodevelopmental Disorder
  mondo_id: MONDO:0859199
  category: Mendelian
  causal_genes: TAOK1
  omim_id: OMIM:619575
  synonyms: TAOK1-associated neurodevelopmental disorder; TAOK1 neurodevelopmental
    disorder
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
  web_search_requests: 5
  num_turns: 22
  total_cost_usd: 1.7101021450000002
  session_id: 5b43aa7a-8958-4197-ad6e-629e44cf8c26
  stop_reason: end_turn
  permission_denials: 5
  denied_tools:
  - Bash
  - Read
  tool_calls: 77
  retrieval_calls: 72
  assistant_text_blocks: 11
citation_count: 8
reference_validation:
  total_references: 15
  verified: 15
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  relevance_assessed: 15
  on_topic: 12
  validator_version: 0.8.0
term_validation:
  total_terms: 34
  verified: 32
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 31
  labels_matching: 31
  not_configured: 1
  not_configured_terms:
  - OMIM:619575
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** TAOK1-Related Neurodevelopmental Disorder
- **MONDO ID:** MONDO:0859199 (if available)
- **Causal gene(s):** TAOK1
- **OMIM:** OMIM:619575
- **Synonyms:** TAOK1-associated neurodevelopmental disorder; TAOK1 neurodevelopmental disorder
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **TAOK1-Related Neurodevelopmental Disorder** covering all of the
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

I'll research TAOK1-Related Neurodevelopmental Disorder thoroughly, retrieving sources before writing. Let me begin with targeted searches.

Let me fetch the key primary sources in parallel.

The fetches hit bot-check pages. Let me check the proxy README for the recommended fix.

Let me use the Europe PMC API via curl, which returns structured data and isn't bot-gated.

Single curl command:

Let me use the web-fetch agent against Europe PMC endpoints (plain JSON/XML, not bot-gated).

Strong metadata. Now let me get full text of the open-access articles for phenotype frequencies and variant lists, plus ontology/constraint data.

I have substantial clinical data. Let me retry the 2019 paper (transient 500), get the review full text, and look up ontology term IDs via EBI OLS.

The full-text servers are returning persistent 500s, but the 2024 review table already aggregates the 2019 and other cohorts. Let me get the van Woerden 2021 cohort (key mouse-migration mechanism paper) and confirm the MedGen/MONDO/OMIM identifiers.

I have comprehensive coverage. Let me get the Hunter 2022 cohort abstract (= the PMC8958914 series, which reported behavioral/GI features) and confirm a few taxonomy IDs for the model-organism section.

I now have enough well-sourced material to write the report. Note: the NCBI/PMC HTML pages were bot-gated and Europe PMC full-text XML returned persistent 500s, so I worked from structured Europe PMC metadata/abstracts, the EBI OLS ontology API, and the open-access 2024 review whose Table 1 aggregates all prior cohorts. Where a detail could not be retrieved, I say so in that section.

---

# Research Report: TAOK1-Related Neurodevelopmental Disorder

**Interpretation note:** This report covers the autosomal-dominant neurodevelopmental disorder caused by heterozygous variants in **TAOK1** (TAO kinase 1), indexed as `MONDO:0859199`, `OMIM:619575`, and NCBI MedGen C5562004. In OMIM/MedGen this phenotype carries the formal label **"Developmental delay with or without intellectual impairment or behavioral abnormalities" (DDIB)**. The causal gene is **TAOK1** (`HGNC:29259`), gene MIM 610266 — note that the gene MIM (610266) and the phenotype MIM (619575) are distinct, and at least one publication cited the gene number when referring to the disorder (Cavalli et al. 2024, PMID 38443934). All findings below pertain to the TAOK1 gene specifically, not the related TAOK2 or TAOK3 disorders.

---

## 1. Disease Information

**Overview.** TAOK1-related neurodevelopmental disorder is a rare, autosomal-dominant Mendelian condition caused by heterozygous (mostly de novo) loss-of-function or missense variants in *TAOK1*, which encodes the serine/threonine protein kinase TAO1 (thousand-and-one amino-acid kinase 1). The phenotype is dominated by a largely non-specific neurodevelopmental picture — global developmental delay, variable intellectual disability, and behavioral abnormalities — frequently accompanied by hypotonia, macrocephaly, feeding difficulties, joint laxity, and mild facial dysmorphism (PMID 31230721; PMID 33565190; PMID 35091509; PMID 39737487).

The disorder was first delineated as a gene–disease relationship in 2019, when Dulovic-Mahlow et al. reported de novo *TAOK1* variants in individuals with neurodevelopmental disorders and none in controls (PMID 31230721, *Am J Hum Genet* 2019;105(1):213–220, DOI 10.1016/j.ajhg.2019.05.005).

**Key identifiers.**
- MONDO: `MONDO:0859199`
- OMIM phenotype: 619575 (DDIB); gene MIM 610266
- NCBI MedGen: C5562004
- HGNC gene: `HGNC:29259` (TAOK1)
- ICD-10/ICD-11, Orphanet: No dedicated code was retrievable in this session; the condition is generally captured under broad categories such as ICD-10 F88/F89 or Q04-type codes clinically, but I could not confirm a disease-specific code — **treat as not available/unconfirmed.**

**Synonyms / alternative names.** TAOK1-associated neurodevelopmental disorder; TAOK1-associated syndrome; TAOK1-NDD; Developmental delay with or without intellectual impairment or behavioral abnormalities (DDIB) (PMID 35091509).

**Nature of the information.** The knowledge base is derived almost entirely from aggregated case series and cohort reports of individual patients ascertained through exome/genome sequencing and matchmaking platforms (e.g., GeneMatcher), supplemented by cellular and animal-model functional studies — not from EHR-scale population datasets (PMID 31230721; PMID 33565190; PMID 35091509; PMID 39737487).

Suggested ontology terms: `MONDO:0859199`, `MONDO:0700092 (neurodevelopmental disorder)`, `HGNC:29259`.

---

## 2. Etiology

**Primary cause — genetic.** The disorder is caused by heterozygous pathogenic variants in *TAOK1*. The large majority arise **de novo**; in the 2024 literature review, 28/33 informative cases (≈84%) were de novo and 5/33 were inherited (PMID 38443934). The founding study found *TAOK1* de novo variants in 8 individuals with NDD and none in controls, with all variants absent from gnomAD (PMID 31230721).

**Genetic risk factors.**
- *Causal variants:* truncating (nonsense, frameshift, splice, whole/partial-gene deletion) and missense variants, the latter clustering in the protein kinase domain (PMID 39737487; PMID 38443934).
- *Susceptibility loci / modifier genes:* None established. No modifier genes have been reported for this disorder in the retrieved literature — **not available.**

**Environmental risk factors.** None identified. As a monogenic dominant disorder driven overwhelmingly by de novo germline mutation, no toxic, infectious, lifestyle, or occupational exposure has been implicated. Advanced parental age is a general correlate of de novo mutation but was not specifically studied here — **treat as not established for this disease.**

**Protective factors (genetic or environmental).** None reported — **not available.**

**Gene–environment interactions.** None reported — **not applicable/not available** for this Mendelian de novo–dominant disorder.

---

## 3. Phenotypes

The phenotype is variable and largely non-specific. Frequencies below are drawn primarily from the aggregated literature review of 38 patients in Cavalli et al. 2024 (PMID 38443934) and the 50-patient cohort in Elkhateeb et al. 2025 (PMID 39737487); where these differ, both are given (cohort composition and denominators differ).

| Phenotype | Frequency (2024 review, n≈38) | Frequency (2025 cohort, n=50) | HPO term |
|---|---|---|---|
| Neurodevelopmental abnormality (any) | — | ~100% | `MONDO:0700092` |
| Global developmental delay | 29/34 (85%) | — | `HP:0001263 (Global developmental delay)` |
| Intellectual disability | 21/34 (69%) | — | `HP:0001249 (Intellectual disability)` |
| Hypotonia | 22/35 (63%) | 58% | `HP:0001252 (Hypotonia)` |
| Macrocephaly (OFC ≥2 SD) | 16/35 (46%) | 83% | `HP:0000256 (Macrocephaly)` |
| Dysmorphic facial features | 20/23 (87%) | common | — |
| Autism / autistic features | 11/31 (35%) | present | `HP:0000729 (Autistic behavior)` |
| ADHD / attention problems | 7/33 (21%) | — | `HP:0007018 (Attention deficit hyperactivity disorder)` |
| Joint hypermobility / laxity | 12/33 (36%) | — | `HP:0001382 (Joint hypermobility)` |
| Seizures | 4/15 (27%) | — | `HP:0001250 (Seizure)` |
| Eye/visual problems (strabismus, refractive error, ptosis, cataract) | 11/32 (34%) | — | `HP:0000486 (Strabismus)` |
| Feeding difficulties | 15/26 (58%) | — | `HP:0011968 (Feeding difficulties)` |
| Delayed speech/language | nearly universal in GDD | — | `HP:0000750 (Delayed speech and language development)` |

**Facial dysmorphism** reported features: high/prominent forehead, downslanting palpebral fissures, bulbous nose, long philtrum, micrognathia, low-set/uplifted ears (PMID 38443934).

**Brain MRI.** Normal in roughly half (≈11/22–23, ~48–50%); non-specific findings in a similar fraction (arachnoid cyst, incomplete hippocampal inversion, thin corpus callosum, ventriculomegaly, delayed myelination, Chiari I, subcortical gliosis). **Periventricular nodular heterotopia** (`HP:0032388 (Periventricular nodular heterotopia)`) was reported in 1/23 as the first neuronal migration malformation documented in the disorder (PMID 38443934).

**Novel / rarer phenotypes** (2025 cohort): male genital anomalies and hypoglycemia were newly reported; behavioral abnormalities and gastrointestinal issues were noted as more common than previously appreciated in the Hunter 2022 series (PMID 39737487; PMID 35091509). Anxiety (`HP:0000739 (Anxiety)`) and autistic behavior featured among behavioral manifestations.

**Phenotype characteristics.**
- *Age of onset:* neonatal–early childhood (hypotonia and feeding difficulties in infancy; developmental delay recognized in infancy/toddlerhood). Onset is congenital/developmental.
- *Severity:* mild to moderate and **highly variable**, including mildly affected transmitting parents (PMID 35091509).
- *Progression:* non-progressive/static developmental disorder; delays are developmental rather than neurodegenerative. Macrocephaly can be acquired/progressive postnatally (an index case went from +1 SD at birth to +4.2 SD at 5 years) (PMID 38443934).
- *Frequency among affected:* see table.

**Quality-of-life impact.** No formal QoL instrument data (EQ-5D, SF-36, PROMIS) were retrievable — **not available.** Impact is inferred from functional domains affected: speech/language, cognition, motor function, feeding, and behavior.

---

## 4. Genetic / Molecular Information

**Causal gene.** *TAOK1* (`HGNC:29259`), gene MIM 610266, located on chromosome 17q11.2; encodes TAO1 kinase (UniProt Q7L7X3). Reference transcript used clinically: NM_020791 (NM_020791.4 in Cavalli et al.) (PMID 38443934).

**Pathogenic variants.**
- *Variant classes and spectrum* (aggregated, n=38, PMID 38443934): missense 10, nonsense 10, frameshift 9, splicing 5, large deletion 3, single-exon deletion 1 — i.e., roughly 23 truncating/loss-of-function vs 10 missense vs 5 splice. The 2025 cohort reported 37 unique variants (30 novel), described as mostly missense and clustering in the **protein kinase domain** (PMID 39737487).
- *Representative variant:* NM_020791.4:c.1414C>T, p.(Arg472*) — a novel heterozygous nonsense variant, classified **likely pathogenic** (ACMG criteria PVS1, PM2), predicted to trigger nonsense-mediated decay (PMID 38443934).
- *ACMG/AMP classification:* reported variants span pathogenic / likely pathogenic; missense VUS also occur. (VarSome/ClinVar record-level detail not individually retrieved this session.)
- *Allele frequency:* causal variants are essentially absent from population databases — the original 8 variants were all absent from gnomAD (PMID 31230721); the index nonsense variant was absent from gnomAD v2.1.1/v3.1.2, 1000 Genomes, ClinVar, and LOVD (PMID 38443934).
- *Somatic vs germline:* **germline** (constitutional), de novo or inherited.
- *Functional consequence:* predominantly **loss of function / haploinsufficiency**; truncating variants undergo NMD (patient fibroblasts showed reduced *TAOK1* mRNA consistent with NMD, PMID 31230721). Missense variants were shown to act via loss-of-function **or dominant-negative** mechanisms (PMID 33565190).

**Gene constraint (gnomAD).** *TAOK1* is strongly constrained against loss of function: pLI ≈ 0.998–1.0, with an observed/expected LoF ratio of ~0.165–0.17 (≈11 observed vs ~66.5 expected LoF variants). This supports a haploinsufficiency mechanism. (One aggregator reported a conflicting pLI of 0, likely a version/transcript artifact — the live gnomAD browser should be checked for the current value.) Sources: GeneBe/gnomAD mirror; NDD constraint literature.

**Modifier genes.** None identified — **not available.**

**Epigenetic information.** No disease-specific DNA-methylation signature or episignature has been reported for TAOK1-NDD in the retrieved literature — **not available.**

**Chromosomal abnormalities.** Large deletions/single-exon deletions involving *TAOK1* detectable by CMA account for a minority of cases (3 large + 1 exon deletion in the n=38 review) (PMID 38443934).

Suggested terms: `HGNC:29259`, `GO:0004674 (protein serine/threonine kinase activity)`.

---

## 5. Environmental Information

No environmental, lifestyle, or infectious contributors have been identified. This is a monogenic dominant disorder; the dominant mutational mechanism is de novo germline mutation. **Not applicable / not available** for environmental factors, lifestyle factors, and infectious agents.

---

## 6. Mechanism / Pathophysiology

### Causal chain (initiating lesion → clinical manifestation)

1. A heterozygous *TAOK1* variant arises (usually de novo). **Loss-of-function/truncating alleles** → nonsense-mediated decay of mutant mRNA → reduced TAO1 kinase dosage (**haploinsufficiency**); **missense alleles** in the kinase domain → loss of catalytic function **or dominant-negative** interference with residual wild-type kinase (PMID 31230721; PMID 33565190).
2. Reduced/abnormal TAO1 serine/threonine kinase activity → **dysregulated phosphorylation of downstream substrates**, chiefly the MARK/PAR-1 family (TAO1/MARKK phosphorylates the MARK activation loop) and components of the stress-activated MAPK cascade (PMID 33565190; family biochemistry reviewed in the TAO-kinase literature).
3. Altered MARK signaling → **dysregulated phosphorylation of microtubule-associated proteins and loss of normal microtubule-stability control** → perturbed microtubule cytoskeleton dynamics (inferred from TAO1's established role in microtubule regulation; PMID 38443934).
4. Disrupted cytoskeletal regulation during corticogenesis → **impaired neuronal (radial) migration and impaired neuronal maturation** — demonstrated in vivo: shRNA knockdown of *Taok1* in embryonic mouse cortex (E14.5) reduced neuronal migration at birth and P7; *Taok1*⁺/⁻ mice showed reduced neuron density in upper cortical layers (van Woerden et al., PMID 33565190, as summarized in PMID 38443934).
5. Abnormal cortical development and neuronal maturation → **structural/functional brain abnormalities** (occasionally overt neuronal migration malformation such as periventricular nodular heterotopia; often macrocephaly; frequently normal/non-specific MRI) (PMID 38443934).
6. These developmental disruptions → **clinical neurodevelopmental phenotype**: developmental delay, intellectual disability, hypotonia, behavioral/autistic features (PMID 31230721; PMID 33565190; PMID 39737487).

A parallel/supporting branch: in *Drosophila*, *Tao1* knockdown produced developmental delay, abnormal ventral nerve cord and neuromuscular junctions, and **altered mitochondria**; patient fibroblasts likewise showed altered mitochondria — suggesting a possible mitochondrial/metabolic contribution, though this link is less firmly established (PMID 31230721).

### Detail by category
- **Molecular pathways:** stress-activated MAPK cascade (`GO:0051403 (stress-activated MAPK cascade)`); TAO1 acts as an upstream MAP3K/MAP4K-type regulator (related activity `GO:0004709 (MAP kinase kinase kinase activity)`); MARK/PAR-1 microtubule-affinity-regulating kinase pathway. TAO kinases also participate in the DNA-damage response and Hippo pathway (family-level; PMID 38443934).
- **Cellular processes:** `GO:0000226 (microtubule cytoskeleton organization)`, `GO:0007019 (microtubule depolymerization)` regulation, `GO:0001764 (neuron migration)`, `GO:0021987 (cerebral cortex development)`, mitotic progression/`GO:0007094 (mitotic spindle assembly checkpoint signaling)` (TAO1/MARKK role in mitosis, spindle positioning — mostly family-level siRNA evidence).
- **Protein dysfunction:** loss of kinase catalytic function (truncation/NMD → haploinsufficiency; kinase-domain missense → LoF or dominant-negative) (PMID 31230721; PMID 33565190).
- **Metabolic changes:** possible mitochondrial alterations (fibroblasts; fly model) — tentative (PMID 31230721).
- **Immune involvement:** none reported — **not applicable.**
- **Tissue damage mechanisms:** developmental (dysmaturation/dysmigration) rather than destructive; no fibrosis/ischemia/necrosis mechanism.
- **Molecular profiling (transcriptomics/proteomics/metabolomics/lipidomics):** no disease-specific omics signatures retrieved — **not available** beyond the targeted fibroblast mRNA and mitochondrial findings.
- **Advanced technologies (single-cell, spatial, CRISPR screens):** TAO1/MARKK was originally implicated in mitotic/spindle-checkpoint control through functional genomic (siRNA) screens at the family level; no disease-specific single-cell/spatial datasets retrieved — **not available.**

Suggested terms — biological processes: `GO:0001764 (neuron migration)`, `GO:0021987 (cerebral cortex development)`, `GO:0000226 (microtubule cytoskeleton organization)`; cell types: `CL:0000540 (neuron)`, `CL:0000598 (pyramidal neuron)`; cellular component: `GO:0005737 (cytoplasm)`, `GO:0000922 (spindle pole)`.

---

## 7. Anatomical Structures Affected

- **Organ level — primary:** brain, specifically the cerebral cortex (`UBERON:0000956 (cerebral cortex)`); body system: nervous system. Developmental delay, intellectual disability, and cortical migration anomalies localize here (PMID 33565190; PMID 38443934).
- **Secondary / other systems involved:** musculoskeletal (hypotonia, joint hypermobility), gastrointestinal (feeding difficulties, GI issues), ophthalmologic/visual (strabismus, refractive error, ptosis, cataract), craniofacial (dysmorphism, macrocephaly), and — newly reported — male genitourinary (genital anomalies) and endocrine/metabolic (hypoglycemia) (PMID 38443934; PMID 39737487).
- **Tissue and cell level:** nervous tissue; affected cell populations are cortical neurons, including migrating projection/pyramidal neurons during corticogenesis (`CL:0000540 (neuron)`, `CL:0000598 (pyramidal neuron)`, `CL:0000679 (glutamatergic neuron)`) (PMID 33565190).
- **Subcellular level:** cytoplasm and microtubule cytoskeleton; spindle pole during mitosis; possible mitochondrial involvement (`GO:0005737 (cytoplasm)`, `GO:0000922 (spindle pole)`) (PMID 31230721).
- **Localization / lateralization:** CNS involvement is bilateral/diffuse; the reported periventricular nodular heterotopia in one case was in the left lateral ventricle (unilateral in that case) (PMID 38443934).

---

## 8. Temporal Development

- **Onset:** congenital/developmental; hypotonia and feeding difficulties present in infancy, developmental delay recognized in infancy–toddlerhood. Pattern is insidious/developmental rather than acute (PMID 33565190; PMID 35091509).
- **Progression:** static (non-progressive) neurodevelopmental disorder; cognitive and motor delays are developmental. Head circumference may increase postnatally (acquired macrocephaly) (PMID 38443934).
- **Course pattern:** stable/lifelong; not relapsing-remitting or episodic.
- **Disease duration:** chronic, lifelong.
- **Remission:** none described; developmental progress occurs with intervention but the underlying condition persists.
- **Critical periods:** the vulnerable window is embryonic/fetal corticogenesis (neuronal migration ~E14.5 equivalent in the mouse model), implying early neural development as the key mechanistic period (PMID 33565190).

---

## 9. Inheritance and Population

**Epidemiology.** Prevalence and incidence are not established; the disorder is **rare**, with published cases numbering roughly 32 before 2022 (PMID 35091509), ~38 by 2024 (PMID 38443934), and the largest single cohort being 50 individuals in 2025 (PMID 39737487). No population-based prevalence/incidence figures were retrievable — **not available.**

**Genetic etiology.**
- *Inheritance pattern:* **autosomal dominant** (PMID 35091509; OMIM 619575).
- *De novo vs inherited:* predominantly de novo (~84%, 28/33 informative); inherited in a minority (5/33) from mildly affected parents (PMID 38443934).
- *Penetrance:* **incomplete** — mildly affected or clinically unaffected transmitting parents are reported; Hunter et al. concluded "incomplete penetrance and variable expressivity are relatively common" in TAOK1-associated syndrome, with implications for genetic testing (PMID 35091509).
- *Expressivity:* **variable**, including marked intrafamilial variability (PMID 35091509; PMID 38443934).
- *Genetic anticipation:* not applicable (not a repeat-expansion disorder).
- *Germline mosaicism:* not specifically documented — **not available**, though plausible given recurrence considerations.
- *Founder effects / consanguinity / carrier frequency:* not applicable for a dominant de novo disorder; no founder variants reported. gnomAD lists only ~9–11 heterozygous LoF carriers among ~125,700 individuals, consistent with strong constraint.

**Population demographics.**
- *Ethnic/geographic distribution:* reported worldwide (European, North American, and other ancestries); no population clustering — **not available/none established.**
- *Sex ratio:* in the 2024 aggregated review, 23/38 (≈58%) were male; the disorder affects both sexes (autosomal), with no strong sex bias established (male genital anomalies are, by definition, male-limited) (PMID 38443934).
- *Age distribution:* described mainly in children; adult transmitting parents exist. Lifelong condition.

---

## 10. Diagnostics

**Genetic testing (the diagnostic cornerstone).**
- Diagnosis is molecular, via identification of a heterozygous pathogenic/likely-pathogenic *TAOK1* variant. Most cases were ascertained by **whole-exome or whole-genome sequencing** and matchmaking (GeneMatcher), reflecting the non-specific phenotype (PMID 31230721; PMID 33565190; PMID 35091509; PMID 39737487).
- **WES/WGS:** high utility as first-tier tests for unexplained developmental delay/ID; WGS can additionally detect splice and structural variants.
- **Gene panels:** *TAOK1* is included on developmental delay/intellectual disability/autism NGS panels.
- **Chromosomal microarray (CMA):** useful to detect the minority of cases caused by large/exon-level deletions of *TAOK1* (PMID 38443934).
- Single-gene testing/targeted variant testing applies for cascade testing of relatives once a familial variant is known.
- Karyotype, FISH, mitochondrial DNA testing, and repeat-expansion testing are **not relevant** to this disorder.

**Variant interpretation** follows ACMG/AMP criteria (e.g., PVS1 for the null p.Arg472* variant plus PM2 for absence from population databases → likely pathogenic) (PMID 38443934).

**Clinical / supportive tests (non-diagnostic, for characterization):**
- Brain MRI — often normal or non-specific; may reveal migration anomalies (PVNH), thin corpus callosum, ventriculomegaly, delayed myelination (PMID 38443934).
- Developmental/cognitive assessment (e.g., Leiter-3 nonverbal IQ in the index case) (PMID 38443934).
- EEG if seizures are suspected (abnormal in the minority with epilepsy).
- Ophthalmologic evaluation; feeding/growth assessment.

**Biomarkers / omics diagnostics / liquid biopsy:** no validated biochemical biomarker, metabolomic/proteomic signature, or methylation episignature exists — **not available.**

**Clinical diagnostic criteria:** no formal consensus criteria; diagnosis rests on genotype plus compatible phenotype.

**Differential diagnosis:** other overgrowth/macrocephaly–autism/ID syndromes (e.g., PTEN-related macrocephaly, TAOK2-related NDD which also features macrocephaly, autism, obesity), and other migration-disorder/PVNH genes (FLNA, ARFGEF2, DCHS1, MCPH1, NEDD4L, MAP1B, etc.) (PMID 39737487; PMID 38443934).

**Screening:** no newborn or population carrier screening exists; cascade genetic testing of at-risk relatives is appropriate once a familial variant is identified, informed by incomplete penetrance (PMID 35091509).

---

## 11. Outcome / Prognosis

- **Survival / mortality:** no evidence of reduced life expectancy or disease-specific mortality; this is a developmental, non-degenerative disorder. No survival statistics reported — **not available / not applicable.**
- **Morbidity and function:** lifelong neurodevelopmental disability of variable degree — developmental delay (≈85%), intellectual disability (≈69%), and behavioral/autistic features affect daily functioning, education, and independence; motor function is affected via hypotonia, feeding, and sometimes vision (PMID 38443934).
- **Disease course:** static but lifelong; complications relate to feeding, behavior/mental health (anxiety, ADHD, autism), seizures in a minority, and ophthalmologic issues.
- **Recovery potential:** developmental gains occur with early intervention/therapy; the genetic condition itself is not reversible.
- **Prognostic factors:** no validated prognostic model or biomarker. Phenotype is variable and may be milder in some inherited cases; genotype–phenotype correlations are still being delineated (missense clustering in the kinase domain; LoF vs missense effects) — not yet translated into robust prognostic rules (PMID 39737487; PMID 33565190).
- **Quality-of-life measures:** no formal QoL/PROMIS/EQ-5D data retrieved — **not available.**

---

## 12. Treatment

No disease-specific or disease-modifying therapy exists; management is **supportive, symptomatic, and multidisciplinary** (inferred from the standard of care for this class of NDD; no treatment trial for TAOK1-NDD was retrievable).

- **Pharmacotherapy:** no targeted drug. Symptomatic agents may be used per standard practice for comorbidities (e.g., antiseizure medications for epilepsy, ADHD and behavioral/anxiety treatments) — none validated specifically in TAOK1-NDD. **Not available** as disease-specific.
- **Pharmacogenomics:** none specific — **not available.**
- **Advanced therapeutics (gene/cell/RNA/targeted/immuno):** none; no gene therapy, ASO, or targeted therapy in development that was retrievable — **not available.**
- **Surgical/interventional:** only as indicated for complications (e.g., feeding support/gastrostomy for severe feeding difficulty, strabismus/cataract surgery) — general, not disease-specific.
- **Supportive and rehabilitative:** early intervention; physical, occupational, and speech-language therapy; developmental/behavioral support; feeding and nutrition support; special education (standard of care, `NCIT`-type "supportive care"/"rehabilitation therapy" interventions).
- **Experimental treatments / clinical trials:** none identified for TAOK1-NDD (no NCT identifiers retrieved) — **not available.**
- **Treatment outcomes / adverse events / algorithms / personalized medicine:** no disease-specific data — **not available.**

(Because management is generic supportive care, specific NCIT clinical-intervention CURIEs were not individually looked up this session; I avoid guessing identifiers.)

---

## 13. Prevention

- **Primary prevention:** not possible for de novo mutations. For families with a known variant, genetic counseling and reproductive options (prenatal diagnosis, preimplantation genetic testing) can prevent recurrence (general principle for autosomal-dominant disorders; counseling must incorporate the observed **incomplete penetrance and variable expressivity**, PMID 35091509).
- **Secondary prevention:** early developmental screening and intervention; surveillance for seizures, feeding/growth, vision, and behavior.
- **Tertiary prevention:** therapy and supportive care to minimize disability and complications.
- **Immunization / infectious prophylaxis / public-health or environmental interventions:** not applicable (non-infectious, non-environmental disorder).
- **Genetic counseling:** central — covers de novo origin in most, dominant inheritance with ~50% transmission risk from an affected individual, reduced penetrance/variable expressivity, and the possibility of mildly affected carrier parents (PMID 35091509; PMID 38443934).
- **Screening programs / newborn screening:** none exist — **not available.**

---

## 14. Other Species / Natural Disease

- **Taxonomy / orthologs:** *TAOK1* is evolutionarily conserved. Functional orthologs studied include *Drosophila melanogaster* (`NCBITaxon:7227 (Drosophila melanogaster)`) gene *Tao1/Tao* and mouse (`NCBITaxon:10090 (Mus musculus)`) *Taok1*; human is `NCBITaxon:9606 (Homo sapiens)`.
- **Natural disease in other species / veterinary relevance:** no naturally occurring TAOK1-associated disease in companion animals or wildlife (e.g., OMIA) was retrievable — **not available.** The non-human information is from engineered research models (Section 15), not natural disease.
- **Comparative biology / evolutionary conservation:** the microtubule-regulatory and neuronal-development functions of TAO1 are conserved from flies to mammals, which is why *Drosophila* and mouse models recapitulate relevant phenotypes (PMID 31230721; PMID 33565190).
- **Transmission / zoonotic potential:** not applicable (genetic disorder).

---

## 15. Model Organisms

- **Model types:** invertebrate (fly), mammalian (mouse), and in vitro cellular models.
- ***Drosophila melanogaster*** (`NCBITaxon:7227`): RNAi/knockdown of *Tao1* produced developmental delay, abnormal ventral nerve cord morphology, altered neuromuscular junctions, and altered mitochondria — supporting a conserved neuronal role and loss-of-function pathogenicity (PMID 31230721).
- ***Mus musculus*** (`NCBITaxon:10090`): in utero electroporation/shRNA knockdown of *Taok1* in embryonic (E14.5) cortex impaired radial neuronal migration (assessed at birth and P7); *Taok1*⁺/⁻ heterozygous mice showed reduced neuron density in upper cortical layers — directly modeling the cortical-development/migration mechanism (van Woerden et al. 2021, PMID 33565190, as cited in PMID 38443934).
- **Cellular / in vitro models:** patient-derived fibroblasts demonstrated reduced *TAOK1* mRNA (NMD) and altered mitochondria; in vitro neuronal cultures showed impaired neuronal maturation with altered TAOK1 expression (PMID 31230721; PMID 33565190).
- **Genetic model types available:** knockdown (shRNA/RNAi), heterozygous knockout (*Taok1*⁺/⁻). Humanized/knock-in/conditional alleles were not specifically described in the retrieved sources — **not available/unconfirmed.**
- **Phenotype recapitulation:** models reproduce core mechanistic features — impaired neuronal migration and maturation and abnormal cortical layering (mouse), and neuronal/NMJ/mitochondrial abnormalities with developmental delay (fly) — supporting haploinsufficiency/LoF as disease mechanisms.
- **Model limitations:** the full human clinical spectrum (macrocephaly, facial dysmorphism, behavioral/autistic features, variable penetrance) is not fully captured; mouse/fly studies focused on cortical development and neuronal phenotypes rather than the complete syndromic picture.
- **Resources:** mouse (MGI), fly (FlyBase) are the relevant databases for *Taok1/Tao1* alleles (specific accession lookups not performed this session).

---

## Evidence Summary (key primary sources)

| PMID | Citation | Evidence type | Key contribution |
|---|---|---|---|
| 31230721 | Dulovic-Mahlow M, et al. *Am J Hum Genet.* 2019;105(1):213–220. DOI 10.1016/j.ajhg.2019.05.005 (PMC6612514) | Human + fly + fibroblast | First delineation; 8 de novo cases; NMD/LoF; *Drosophila* model |
| 33565190 | van Woerden GM, et al. *Hum Mutat.* 2021;42(4):445–459. DOI 10.1002/humu.24176 (PMC8248425) | Human cohort (n=23) + mouse | Core phenotype; mouse neuronal migration/maturation; LoF & dominant-negative missense |
| 35091509 | Hunter JM, et al. *Cold Spring Harb Mol Case Stud.* 2022;8(2):a006180. DOI 10.1101/mcs.a006180 | Human cohort (n=4) | DDIB/OMIM 619575; inherited cases; incomplete penetrance & variable expressivity; behavioral/GI features |
| 38443934 | Cavalli A, et al. *BMC Med Genomics.* 2024;17(1):68. DOI 10.1186/s12920-024-01840-8 (PMC10916022) | Human case + review (n=38) | Aggregated phenotype frequencies & variant spectrum; first PVNH; haploinsufficiency |
| 39737487 | Elkhateeb N, et al. *Genet Med.* 2025;27(3):101348. DOI 10.1016/j.gim.2024.101348 (PMC13479925) | Human cohort (n=50 TAOK1; n=10 TAOK2) | Largest cohort; NDD 100%, macrocephaly 83%, hypotonia 58%; novel phenotypes; kinase-domain missense clustering; delineates TAOK2-NDD |

**Sources (URLs):**
- https://pubmed.ncbi.nlm.nih.gov/31230721/ (and PMC6612514)
- https://pubmed.ncbi.nlm.nih.gov/33565190/ (PMC8248425)
- https://pubmed.ncbi.nlm.nih.gov/35091509/
- https://pubmed.ncbi.nlm.nih.gov/38443934/ (https://pmc.ncbi.nlm.nih.gov/articles/PMC10916022)
- https://pubmed.ncbi.nlm.nih.gov/39737487/
- Ontology terms via EBI OLS4 (https://www.ebi.ac.uk/ols4/) and gnomAD constraint via https://genebe.net/gene/hg38/TAOK1

**Data-retrieval caveats:** Direct PMC/PubMed HTML and Europe PMC full-text XML endpoints were either bot-gated or returned persistent HTTP 500 errors during this session, so per-patient variant tables from the 2019 and Hunter/van Woerden primary PDFs could not be transcribed line-by-line; the variant-spectrum and phenotype-frequency figures above come from Europe PMC structured abstracts plus the open-access 2024 review (PMID 38443934), which aggregates those cohorts. Figures should be reconfirmed against the primary tables and the live gnomAD/OMIM/ClinVar records before final knowledge-base entry (the gnomAD LoF-constraint value in particular showed version-dependent discrepancies).

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 15 |
| Resolved | 15 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| References weighed for topical relevance | 15 |
| On topic | 12 |
| Off topic | 0 |

All extracted references resolved successfully.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 34 |
| Resolved | 32 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 1 |
| Terms whose name was checked | 31 |
| Terms named correctly | 31 |
| Terms named as a **different** term | 0 |

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `OMIM:619575` (1 mention)

32 of 34 terms resolved to a current term; the rest could not be looked up either way.