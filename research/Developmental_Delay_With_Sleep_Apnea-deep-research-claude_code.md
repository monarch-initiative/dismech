---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-12T15:03:14.968883'
end_time: '2026-12-12T15:10:33.812971'
duration_seconds: 438.84
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Developmental Delay With Sleep Apnea
  mondo_id: MONDO:0980728
  category: ''
  causal_genes: KCNK3
  omim_id: OMIM:621402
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
  - claude-haiku-5-5
  - claude-opus-5-5
  web_search_requests: 10
  num_turns: 20
  total_cost_usd: 1.111305925
  session_id: 8a934816-dcc0-495e-b839-e6d820c643af
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 113
  retrieval_calls: 111
  assistant_text_blocks: 2
citation_count: 14
reference_validation:
  total_references: 14
  verified: 13
  not_found: 1
  unverifiable: 0
  confabulation_rate: 0.071
  relevance_assessed: 13
  on_topic: 6
  unresolved_references:
  - DOI:10.1085/jgp.202613989/282889/Equivalent-gain-of-function-variants-in-KCNK3-and
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 68
  verified: 63
  not_found: 0
  obsolete: 0
  unverifiable: 2
  confabulation_rate: 0.0
  labels_checked: 54
  labels_matching: 53
  labels_variant: 1
  not_configured: 3
  not_configured_terms:
  - OMIM:621402
  - DOID:0070717
  - Chr2:26950615
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Developmental Delay With Sleep Apnea
- **MONDO ID:** MONDO:0980728 (if available)
- **Causal gene(s):** KCNK3
- **OMIM:** OMIM:621402
- **Synonyms:** not recorded
- **Category:** 

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Developmental Delay With Sleep Apnea** covering all of the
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

Still collecting sources: the PMC copy was blocked, so I'm now trying the Nature, OMIM and medRxiv versions.

# Developmental Delay With Sleep Apnea (DDSA; KCNK3-related): Research Report

**Scope and how the sources were obtained.** This report covers the disease with MONDO:0980728 (developmental delay with sleep apnea), OMIM:621402. It is caused by heterozygous, mostly de novo, **gain-of-function (GoF) missense variants in *KCNK3*** (HGNC:6278 (KCNK3)). The gene encodes the two-pore-domain K⁺ channel TASK-1 (K2P3.1).

DDSA is a recently described disorder (2022). Almost all disease-level evidence comes from two reports from one consortium:
- **Sörmann et al., *Nat Genet* 2022** (PMID 36195757)
- **Crowther et al., *J Gen Physiol* 2026** (DOI 10.1085/jgp.202613989; first posted as a medRxiv preprint in December 2025)

**Retrieval limits:**
- PMC, Nature, OMIM and medRxiv blocked direct fetching.
- The Sörmann full text was read through the Europe PMC XML. Only about the first 40,000 characters came through verbatim: the abstract, introduction, Table 1 and the reference tail. Functional-pharmacology details beyond that came from a machine summary and are marked **[unverified detail]**.
- The Crowther 2026 paper was read the same way, so its patient-level and functional details are also only partly verified.
- OMIM entries 603220 and 621402 could not be opened. OMIM content is cited through MGI/DO and KEGG.
- Every claim not marked otherwise was retrieved in this session.

---

## 1. Disease Information

**Overview.** DDSA is a rare monogenic channelopathy (a disease caused by a faulty ion channel).
- Disease Ontology (DOID:0070717) defines it as: *"An autosomal dominant intellectual developmental disorder characterized by hypotonia, global developmental delay, central and/or obstructive sleep apnea, and feeding difficulties that has_material_basis_in heterozygous mutation in the KCNK3 gene on chromosome 2p23"* (MGI disease page, https://www.informatics.jax.org/disease/OMIM:621402).
- KEGG H03110 describes it as *"a rare monogenic channelopathy caused by gain-of-function mutations in KCNK3… KCNK3 encodes TASK-1, a K+ channel involved in breathing control"* (https://www.kegg.jp/entry/H03110).

**Abstract of the founding paper (Sörmann et al. 2022, PMID 36195757), short verbatim fragments:**
- The disorder is *"caused by rare de novo gain-of-function mutations in KCNK3"*.
- The mutant channels *"no longer respond to inhibition by G-protein-coupled receptor pathways"* but *"can still be inhibited by a range of known TASK channel inhibitors."*

**Identifiers**

| Resource | ID | Source |
|---|---|---|
| MONDO | MONDO:0980728 (developmental delay with sleep apnea). No definition or synonyms in MONDO; xrefs OMIM:621402, MedGen 1896155, UMLS C6065926 | OLS4 |
| OMIM | 621402 (phenotype); gene 603220 (*KCNK3*) | KEGG, MGI |
| Disease Ontology | DOID:0070717 | MGI |
| ICD-11 | 8E7Y (residual "other specified" code, not specific to DDSA) | KEGG H03110 |
| KEGG Disease | H03110 | KEGG |
| Orphanet, ICD-10, MeSH | No DDSA-specific entry retrieved | — |

**Synonyms:** DDSA (MGI/DO). Sörmann et al. also call it "developmental disorder with sleep apnea."

**Source of the data:** Aggregated case-series data from individual patients collected through research cohorts (Deciphering Developmental Disorders, GeneMatcher). No EHR or registry data exist.

## 2. Etiology

**Cause:** Heterozygous GoF missense variants in *KCNK3*. In the 2022 cohort all were de novo: *"a total of nine probands, each heterozygous for one of six de novo missense variants"* (PMID 36195757).

**Genetic risk factors**
- The causal variants are listed in §4. No susceptibility loci or GWAS signals are known.
- Genotype–phenotype correlation: variants in the M2 helix (L122V/P, G129D, N133S) caused more severe disease. M4 variants (L239P, L241F) were *"only mildly affected"* (AHI 2–6) (PMID 36195757).
- An inherited *KCNK3* T121M variant, with near-wild-type function, was found in a child with autism-like features and no sleep apnea (Crowther 2026) **[unverified detail]**. This suggests that weak or near-neutral variants do not cause DDSA.

**Environmental risk, protective factors and gene–environment interactions:** None reported. Not applicable to a de novo monogenic disorder.

**Physiological modifiers (inferred, not shown in DDSA patients):**
- TASK-1 is normally inhibited by Gq-coupled receptor signalling, diacylglycerol and anandamide, and is sensitive to extracellular pH.
- DDSA variants blunt GPCR, diacylglycerol and anandamide inhibition (UniProt/Expasy VAR_089854).
- It is therefore plausible that neuromodulatory and chemosensory "drive" signals, which normally close TASK-1, fail to depolarize the relevant neurons. This is inferred.

## 3. Phenotypes

All 2022 data come from Table 1 and the text of PMID 36195757: n = 9 probands, 8 living (aged 3–25 years) plus one pregnancy terminated at 21 weeks. Quote: *"All living probands (8/9, aged 3–25 years) had hypotonia, global developmental delay, central and/or obstructive sleep apnea, and feeding difficulties."* The authors highlight *"the universality of sleep apnea in 100% of probands."*

| Phenotype | HPO | Frequency (2022 cohort) | Onset / severity / course |
|---|---|---|---|
| Global developmental delay | HP:0001263 (Global developmental delay) | 8/8 living | Infancy. Mild in 4, moderate in 2, severe in 2 |
| Intellectual disability | HP:0001249 (Intellectual disability) | Implied by the DO definition; no per-patient count retrieved | — |
| Hypotonia | HP:0001252 (Hypotonia) / HP:0001290 (Generalized hypotonia) | 8/8 living | Congenital or infantile |
| Sleep apnea (any) | HP:0010535 (Sleep apnea) | 8/8 living (100%) | Childhood. Pre-treatment AHI 2–54 |
| Central sleep apnea | HP:0010536 (Central sleep apnea) | 7/8 (central only in 5; central plus obstructive in 2) | Predominant type in M2 variants |
| Obstructive sleep apnea | HP:0002870 (Obstructive sleep apnea) | 3/8 (mixed in 2; obstructive only in 1, L241F) | — |
| Nocturnal hypoxemia | HP:0034312 (Nocturnal hypoxemia) | Nadir SpO₂ 67–92% in the 7 with measurements | — |
| Feeding difficulties | HP:0011968 (Feeding difficulties) | 8/8 living; PEG gastrostomy needed in all living probands | Infancy; major quality-of-life burden |
| Dysphagia | HP:0002015 (Dysphagia) | Several (table) | — |
| Constipation | HP:0002019 (Constipation) | Several (table) | — |
| Major structural malformations (any) | — | 7/9 | Congenital |
| Cleft palate | HP:0000175 (Cleft palate) | 2/9 (P3; P4 bilateral) | Congenital |
| Microcephaly | HP:0000252 (Microcephaly) | Reported (subset) | — |
| Arthrogryposis / flexion contractures | HP:0002804 (Arthrogryposis multiplex congenita) / HP:0001371 (Flexion contracture) | Reported (subset) | Congenital |
| Scoliosis | HP:0002650 (Scoliosis) | 2/9 (mild P1; severe P4) | Childhood; may progress |
| Bilateral talipes | HP:0001762 (Talipes equinovarus) | Reported (subset) | Congenital |
| Cryptorchidism | HP:0000028 (Cryptorchidism) | 4 males (P2, P4, P5, P6) | Congenital |
| Ambiguous genitalia | HP:0000062 (Ambiguous genitalia) | 1 (P3) | Congenital |
| Dysmorphic features | HP:0000316 (Hypertelorism), HP:0000347 (Micrognathia), HP:0000218 (High palate), HP:0002058 (Myopathic facies) | Variable, per proband | — |

The text says 5/6 males had ambiguous genitalia or undescended testes.

Not reported in the material retrieved: seizures, brain MRI findings, cardiac defects and pulmonary hypertension.

**Quality of life:** No EQ-5D, SF-36 or other formal instrument data exist. Burden can be inferred from the need for lifelong nocturnal respiratory support (oxygen, CPAP, BiPAP, PEEP, and pressure-controlled ventilation *"in the most severe case"*), gastrostomy feeding, and developmental disability.

## 4. Genetic / Molecular Information

**Gene:** *KCNK3* (HGNC:6278 (KCNK3)), chromosome 2p23, OMIM 603220. Transcript NM_002246 / ENST00000302909; protein NP_002237, UniProt O14649.

**Variants in the 2022 cohort** (PMID 36195757, Table 1; GRCh37 Chr2:26950615–26950972; all de novo, heterozygous, missense, germline):

| Variant (protein / cDNA) | Probands | Region | UniProt classification |
|---|---|---|---|
| p.Leu122Val (c.364C>G) | 1 (M, 18 y; central SA; mild DD) | M2 | LP/P, GoF (VAR_089852) |
| p.Leu122Pro (c.365T>C) | 1 (M, 3 y; central; severe) | M2 | LP/P, GoF; rs1553387422 (VAR_089851) |
| p.Gly129Asp (c.386G>A) | 2 (terminated fetus at 21 wk; M, 9 y, severe) | M2 | — |
| p.Asn133Ser (c.398A>G) | 3 (recurrent) | M2 | LP/P, GoF; rs1663450536; *"impairs the inhibitory effects of diacylglycerol and anandamide"* (VAR_089854) |
| p.Leu239Pro (c.716T>C) | 1 (F, 5 y; mixed SA; mild) | M4 / X-gate | — |
| p.Leu241Phe (c.721C>T) | 1 (F, 25 y; obstructive; mild) | M4 / X-gate | — |

UniProt describes these variants as "gain of function; increases channel open probability… impairs G protein-coupled receptor-mediated inhibition; does not affect pH dependence" (Expasy variant pages).

**Additional variants (Crowther et al., *J Gen Physiol* 2026; DOI 10.1085/jgp.202613989):**
- New M2 variants p.Phe125Ser, p.Gln126Glu and p.Arg131His. The preprint describes them as de novo; the de novo status of Q126E is uncertain.
- Further patients with recurrent N133S and L241F.
- **Discrepancy:** the preprint reports 8 new probands, but the summary of the published version reports about 7 families. This is unresolved here.

**Control variant:** p.His141Gln is benign (UniProt VAR_089855: *"Does not affect channel potassium conductance"*).

**ACMG classification in ClinVar:** Not retrieved. ClinVar for NM_002246.3:c.398A>G should be checked directly.

**Population frequency:** gnomAD frequencies for the pathogenic variants were not retrieved. The H141Q control was reported in 194 gnomAD individuals **[unverified detail]**.

**Functional consequence:** Gain of function: increased open probability and loss of receptor-mediated inhibition (§6).

**Allelic contrast:** Heterozygous **loss-of-function** *KCNK3* variants cause pulmonary arterial hypertension (PAH). Sörmann et al.: *"heterozygous loss-of-function variants in KCNK3 are associated with a different disorder, pulmonary arterial hypertension (PAH), an adult-onset, progressive and often fatal disease."* Ma et al. (*NEJM* 2013, PMID 23883380) found 5 new heterozygous missense variants among 92 familial and 230 idiopathic PAH cases. All of them reduced current, and the reduction was reversible with ONO-RS-082.

**Modifier genes:** None known. *KCNK9* (HGNC:6283 (KCNK9)) forms TASK-1/TASK-3 heteromers. DDSA variants still raise heteromeric currents by about 50% (Crowther 2026) **[unverified detail]**.

**Epigenetics and chromosomal abnormalities:** None reported. Note that *KCNK9*, unlike *KCNK3*, is imprinted (KCNK9 imprinting syndrome).

## 5. Environmental Information

There are no known environmental, lifestyle or infectious causes. One practical point is inferred, not studied: sedatives, opioids and volatile anaesthetics depress breathing. Sevoflurane also *activates* TASK-1 through the X-gate (Rödström et al., *Nature* 2020, PMID 32499642). Caution with these agents is therefore biologically reasonable.

## 6. Mechanism / Pathophysiology

**Causal chain**

1. A de novo heterozygous missense variant in *KCNK3* changes residues in the M2 helix or the M4 "X-gate" region of TASK-1 (demonstrated, human genetics; PMID 36195757).
2. This **destabilizes the lower X-gate**. Normally the two crossed C-terminal M4 helices form a gate at the vestibule entrance, closing it (structure: PMID 32499642; Hall et al., *Structure* 2024, PMID 39637865, *"a hotspot for missense gain-of-function (GoF) mutations associated with DDSA"*). Molecular dynamics showed the X-gate opening spontaneously in N133S and L239P but not in wild type **[unverified detail]**.
3. Destabilization **leads to increased open probability and larger K⁺ leak currents**. This was shown in *Xenopus* oocytes by two-electrode voltage clamp: all mutants except L239P differed from wild type, P < 0.01. Effects persisted in TASK-1/TASK-3 heteromers. Reported magnitudes were about 3–6-fold for homomers and an open probability rise of about 10–50-fold **[unverified detail]**. In the 2026 variants, open probability rose about 10-fold and heterozygous currents about 50%.
4. In parallel, mutant channels **no longer close in response to Gq-coupled receptor, diacylglycerol or anandamide signalling** (demonstrated in vitro). In the 2026 data, P2Y2 receptor (ATP) inhibition fell from about 50% to 15–20%.
5. Together, steps 3–4 **result in hyperpolarized, less excitable neurons** in TASK-1-expressing cells. Per Sörmann et al., these include *"many chemosensitive regions involved in the regulation of ventilation, as well as… hypoglossal and spinal cord motor neurons"* and, peripherally, *"the carotid bodies, lung, heart and pulmonary arterial smooth muscle."* This step is inferred and has not been measured in patient neurons.
6. The mechanism then branches (both branches inferred from physiology and model data):
   - **6a. Respiratory drive:** less excitable chemosensory neurons in the carotid body and brainstem lead to blunted ventilatory drive, which leads to **central sleep apnea**. Supporting evidence: *Kcnk3*-knockout mice had reduced hypoxic and hypercapnic ventilatory responses and less carotid sinus nerve output (hypoxia by 49%, CO₂ by 68%) (Trapp et al. 2008, PMID 18753386). Glomus-cell studies dispute part of this.
   - **6b. Airway patency:** quieter hypoglossal and other motoneurons lead to reduced upper-airway muscle tone, which leads to **obstructive sleep apnea** and possibly dysphagia and feeding difficulty. Supporting evidence: Gurges et al. 2021, PMID 32745213, on TASK-1/3 at the hypoglossal motor pool.
   - **6c. Development:** altered neuronal excitability during development leads to **developmental delay, hypotonia, and malformations** such as arthrogryposis, cleft palate, cryptorchidism and talipes. The mechanism is unknown. Sörmann et al. compare DDSA with NALCN channelopathies (PMID 29610177).

**Checklist items**
- **Protein dysfunction:** GoF of a K⁺ leak channel. GO terms: GO:0022841 (potassium ion leak channel activity), GO:0015271 (outward rectifier potassium channel activity), GO:0071805 (potassium ion transmembrane transport), GO:0060075 (regulation of resting membrane potential).
- **Pathways:** GO:0007186 (G protein-coupled receptor signaling pathway), which normally inhibits TASK-1 and is impaired here. GO:0071467 (cellular response to pH). GO:0003032 (detection of oxygen). GO:0002087 (regulation of respiratory gaseous exchange by nervous system process).
- **Cell types:** CL:0000100 (motor neuron); CL:0000540 (neuron); CL:0002292 (type I cell of carotid body, the glomus cell); CL:0002591 (smooth muscle cell of the pulmonary artery), relevant to the PAH allelic disorder.
- **Not applicable or no data:** metabolic, immune, tissue-damage and epigenetic changes; transcriptomic, proteomic and single-cell profiling. No patient-derived omics data were found.

## 7. Anatomical Structures Affected

- **Primary (inferred from expression and phenotype):**
  - Nervous system, UBERON:0001016 (nervous system): UBERON:0002298 (brainstem), UBERON:0009918 (retrotrapezoid nucleus), UBERON:0002871 (hypoglossal nucleus), UBERON:0002240 (spinal cord)
  - Peripheral chemoreceptor: UBERON:0001629 (carotid body)
- **Respiratory system** (functional effects): UBERON:0001004 (respiratory system), UBERON:0002048 (lung).
- **Musculoskeletal, craniofacial and genital** (malformations): palate (no exact UBERON label found), spine, limbs, testes.
- **TASK-1 is also expressed in** UBERON:0000948 (heart) and UBERON:0002012 (pulmonary artery). No cardiac or PAH phenotype was reported in DDSA in the material retrieved.
- **Subcellular:** GO:0005886 (plasma membrane).
- **Lateralization:** not applicable. Malformations such as talipes and cleft palate were bilateral in some cases.

## 8. Temporal Development

- **Onset:** Congenital or infantile. Malformations are detectable prenatally: one pregnancy was terminated at 21 weeks after abnormal ultrasound. Hypotonia, feeding difficulty and apnea appear in infancy.
- **Course:** Chronic and lifelong. The oldest reported patient was 25 years, still needing BiPAP. No natural-history study exists, and progression is not characterized.
- **Remission:** none reported.
- **Critical periods:** Not defined. Early diagnosis plausibly allows timely polysomnography and respiratory support (inferred).

## 9. Inheritance and Population

- **Inheritance:** HP:0000006 (Autosomal dominant inheritance). In practice all reported pathogenic cases are **de novo**.
- **Penetrance and expressivity:** Penetrance looks complete for sleep apnea among confirmed GoF carriers (100%). Expressivity is variable: M2 variants are more severe than M4 variants.
- **Not reported:** anticipation, germline mosaicism, founder effects, consanguinity effects and carrier frequency. Germline mosaicism is a theoretical recurrence risk, as for any de novo disorder.
- **Epidemiology:** Ultra-rare, with roughly 17 probands across the two reports and no prevalence estimate. Sörmann et al. note that sleep apnea was recorded in only 0.6% of probands in the DDD study, which sets DDSA apart.
- **Sex:** 6 males and 3 females in 2022. Too few to infer a sex ratio.
- **Geography and ancestry:** The patients came from multinational cohorts (UK DDD study, GeneMatcher). No population predilection is known.

## 10. Diagnostics

- **Genetic testing:** Diagnosis is molecular. In the cohorts, variants were found by **exome or genome sequencing** (NCIT:C101295 (Whole Exome Sequencing)) through DDD and GeneMatcher.
  - *KCNK3* is often on PAH panels. The interpretation must take into account that **GoF variants cause DDSA and LoF variants cause PAH**.
  - Parental testing to confirm de novo status supports pathogenicity.
  - CMA, karyotype, FISH, mitochondrial and repeat-expansion testing are not relevant except to exclude other diagnoses.
- **Functional testing:** In research settings, electrophysiology (TEVC in oocytes) separated GoF from benign or LoF variants.
- **Sleep studies:** NCIT:C114185 (Polysomnography) measures AHI, central versus obstructive events, and nadir SpO₂ (ICSD-3 criteria cited, PMID 25367475).
- **Other work-up:** imaging for malformations, swallow and feeding assessment, and developmental assessment.
- **Biomarkers:** none.
- **Clinical criteria:** none published.
- **Differential diagnosis:**
  - NALCN- and UNC80-related disorders, which also combine hypotonia, developmental delay and breathing abnormalities, as noted by Sörmann et al.
  - Congenital central hypoventilation syndrome (*PHOX2B*)
  - Prader–Willi syndrome
  - KCNK9 imprinting syndrome, which also involves TASK channel GoF but has a different phenotype (Crowther 2026)
  - Congenital myopathies and arthrogryposis syndromes
- **Screening:** No newborn or carrier screening.

## 11. Outcome / Prognosis

- **Survival:** No data. All 8 liveborn probands were alive at report (3–25 years). No postnatal deaths were described in the text retrieved.
- **Morbidity:** Lifelong dependence on nocturnal respiratory support and gastrostomy feeding. Developmental disability ranges from mild to severe. Orthopaedic problems include scoliosis and contractures.
- **Prognostic factors:** Variant location. M4 or X-gate variants L239P and L241F gave milder disease (AHI 2–6, mild delay, no structural malformations) than M2 variants.
- **Not studied:** quality-of-life measures and long-term complications. Untreated hypoxemia plausibly carries cardiovascular and neurocognitive risk, but this is not studied in DDSA.

## 12. Treatment

**Current care is supportive** (management of the 2022 cohort):
- NCIT:C94624 (Oxygen Therapy): P1, P2, P5, P8
- NCIT:C124040 (Continuous Positive Airway Pressure): P6
- Bilevel PAP: P7, P9 (closest NCIT term NCIT:C124039, "Biphasic Positive Airway Pressure"; no exact match)
- PEEP or pressure-controlled ventilation in severe cases
- NCIT:C52006 (Gastrostomy): all living probands
- NCIT:C15302 (Physical Therapy), plus speech and feeding therapy (no exact NCIT label found) and orthopaedic management (inferred standard care)

**Targeted pharmacology (preclinical only):**
- DDSA mutants stay sensitive to TASK inhibitors (abstract, PMID 36195757). The most potent, Bayer's BAY 1000493, had wild-type IC₅₀ ~1 nM versus about 5–23 nM for mutants.
- A1899, PK-THPP, A293, bupivacaine (CHEBI:3215 (bupivacaine)), carvedilol (CHEBI:3441 (carvedilol)) and doxapram (CHEBI:681848 (doxapram); NCIT:C61736 (Doxapram)) reportedly kept wild-type-like potency on N133S **[unverified detail]**.
- Sörmann et al.: *"These results have important implications for the treatment of these probands and other individuals with sleep apnea."*
- Supporting precedent: the TASK inhibitor AVE0118 was studied in pigs as a sleep-apnea approach (Wirth et al. 2013, PMID 23633752, cited by Sörmann et al.).
- Crowther 2026 says in its introduction that a nasal-spray TASK-1 inhibitor improved sleep apnea in a subset of (non-DDSA) patients. It also discloses that Bayer's TASK inhibitor trials were stopped **[unverified detail]**.

**Not yet available:**
- No DDSA-specific clinical trial (no NCT identifier found).
- No gene, cell or RNA therapy.
- Allele-specific knockdown is a conceptual option for GoF disease, but nothing has been reported.

**Pharmacogenomics:** None. Caution with respiratory depressants and volatile anaesthetics is inferred (§5).

## 13. Prevention

- **Primary prevention:** Not possible, because variants arise de novo.
- **Genetic counselling** (NCIT:C15240 (Genetic Counseling)): recurrence risk for parents is low but above background because of possible germline mosaicism. Affected individuals have a 50% transmission risk. Prenatal or preimplantation testing is possible once the variant is known.
- **Secondary and tertiary prevention:** Early polysomnography in infants with hypotonia, feeding difficulty and malformations; prompt respiratory support to prevent hypoxemic complications; feeding support to prevent aspiration and malnutrition (inferred standard care).
- Vaccines and public-health measures: not applicable.

## 14. Other Species / Natural Disease

- No naturally occurring KCNK3 GoF disease is reported in animals (OMIA not searched successfully).
- Orthologs exist in mouse (*Kcnk3*, NCBITaxon:10090 (Mus musculus)), *Xenopus laevis* (NCBITaxon:8355 (Xenopus laevis)) and zebrafish (NCBITaxon:7955 (Danio rerio)). The orthologs' NCBI Gene IDs were not retrieved.
- Zoonotic potential: not applicable.

## 15. Model Organisms

- **No DDSA (GoF) animal model exists.** MGI lists 0 mouse models for OMIM:621402.
- ***Kcnk3* knockout mice (loss of function):**
  - Reduced hypoxic and hypercapnic ventilatory responses and less carotid body chemoafferent output, supporting TASK-1's role in breathing control (PMID 18753386).
  - Conflicting evidence: TASK-1/3 double knockouts were reported to breathe normally, and isolated TASK-1-null glomus cells behaved essentially normally (Ortega-Sáenz et al., *J Gen Physiol* 2010).
  - The main carotid-body background channel is a TASK-1/TASK-3 heterodimer (Turner & Buckler 2013).
  - These are LoF models. They test the role of the pathway but do not reproduce DDSA.
- **Cellular and in vitro systems:**
  - *Xenopus* oocytes and mammalian cells for electrophysiology (PMID 36195757; Crowther 2026)
  - Molecular dynamics simulations
  - X-ray and cryo-EM structures of TASK-1 and TASK-3, including the TASK-3 L122V mutant (PDB 6RV3; Hall 2024 structures 9G9V/9G9W/9G9X; PMID 32499642, 39637865)
- **Limitations:** No model captures developmental delay, malformations or sleep apnea caused by GoF. Patient iPSC-derived neurons and knock-in mice are clear gaps.

---

## Key References

| PMID / DOI | Citation | Evidence type |
|---|---|---|
| **36195757** | Sörmann J … Wright CF, Tucker SJ. Gain-of-function mutations in KCNK3 cause a developmental disorder with sleep apnea. *Nat Genet* 2022;54:1534–1543 (PMC9534757) | Human clinical; in vitro; computational |
| DOI 10.1085/jgp.202613989 | Crowther KM … Maroofian R, Tucker SJ. Equivalent gain-of-function variants in KCNK3 and KCNK9… *J Gen Physiol* 2026;158(5):e202613989 (PMID not retrieved) | Human clinical; in vitro; structural |
| 32499642 | Rödström KEJ et al. A lower X-gate in TASK channels traps inhibitors within the vestibule. *Nature* 2020;582:443–447 | Structural; in vitro |
| 39637865 | Hall PR et al. Structures of TASK-1 and TASK-3 K2P channels… *Structure* 2025;33:115–122 | Structural |
| 18753386 | Trapp S et al. A role for TASK-1 (KCNK3) channels in the chemosensory control of breathing. *J Neurosci* 2008;28:8844–8850 | Mouse model |
| 23883380 | Ma L et al. A novel channelopathy in pulmonary arterial hypertension. *NEJM* 2013;369:351 | Human (allelic LoF disorder) |
| 32745213 | Gurges P et al. TASK-1/3 at the hypoglossal motoneuron pool. *Sleep* 2021 | Animal physiology |
| 23633752 | Wirth KJ et al. AVE0118 (TASK inhibitor) in pigs. *Sleep* 2013 | Animal pharmacology |
| 29610177 | Campbell J et al. NALCN dysfunction… *Pediatrics* 2018 | Human (differential diagnosis) |

**Web sources:**
- [Nature Genetics](https://www.nature.com/articles/s41588-022-01185-x)
- [PMC9534757](https://pmc.ncbi.nlm.nih.gov/articles/PMC9534757)
- [KEGG H03110](https://www.kegg.jp/entry/H03110)
- [MGI OMIM:621402](https://www.informatics.jax.org/disease/OMIM:621402)
- [J Gen Physiol 2026](https://rupress.org/jgp/article/doi/10.1085/jgp.202613989/282889/Equivalent-gain-of-function-variants-in-KCNK3-and)
- [medRxiv preprint (Dec 2025)](https://www.medrxiv.org/content/10.64898/2025.12.15.25342159v1.full.pdf)
- [Expasy VAR_089854](https://web.expasy.org/variant_pages/VAR_089854.html)
- [Expasy VAR_089851](https://web.expasy.org/variant_pages/VAR_089851.html)
- [Rödström 2020](https://www.nature.com/articles/s41586-020-2250-8.pdf)
- [Hall 2024, PMC7617898](https://pmc.ncbi.nlm.nih.gov/articles/PMC7617898)
- [Trapp 2008, PMC2737175](https://pmc.ncbi.nlm.nih.gov/articles/PMC2737175)
- [Ortega-Sáenz 2010, JGP](https://rupress.org/jgp/article/135/4/379/42813/Carotid-body-chemosensory-responses-in-mice)
- [Ma 2013 NEJM (QxMD)](https://read.qxmd.com/read/23883380/a-novel-channelopathy-in-pulmonary-arterial-hypertension)
- [OMIM 603220](https://omim.org/entry/603220) (not accessible this session)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 14 |
| Resolved | 13 |
| Unresolved (possible confabulation) | 1 |
| Unverifiable | 0 |
| References weighed for topical relevance | 13 |
| On topic | 6 |
| Off topic | 0 |

### Unresolved references

These identifiers did not resolve to a record and may be fabricated. A lookup that failed for transport reasons is indistinguishable from one that failed because the record does not exist, so spot-check before acting on them:

- `DOI:10.1085/jgp.202613989/282889/Equivalent-gain-of-function-variants-in-KCNK3-and` (2 mentions) - Identifier did not resolve to a record

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 68 |
| Resolved | 63 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 2 |
| Not in the configured ontologies | 3 |
| Terms whose name was checked | 54 |
| Terms named correctly | 53 |
| Terms named as a **different** term | 0 |
| Terms whose name is worth a second look | 1 |

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `CL:0002292` (1 mention) - the report calls it "type I cell of carotid body, the glomus cell"; CL calls it **type I cell of carotid body**

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `OMIM:621402` (7 mentions)
- `DOID:0070717` (2 mentions), reported as "Disease Ontology"
- `Chr2:26950615` (1 mention)

63 of 68 terms resolved to a current term; the rest could not be looked up either way.