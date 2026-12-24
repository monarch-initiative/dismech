---
provider: claude_code
model: claude-haiku-5-5, claude-opus-4-8
cached: false
start_time: '2026-12-24T08:35:55.196556'
end_time: '2026-12-24T08:47:47.836212'
duration_seconds: 712.64
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Developmental Delay, Behavioral Abnormalities, and Neuropsychiatric
    Disorders
  mondo_id: MONDO:0859292
  category: Mendelian
  causal_genes: ADGRL1
  omim_id: OMIM:620065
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
  - claude-opus-4-8
  web_search_requests: 4
  num_turns: 23
  total_cost_usd: 1.78452405
  session_id: 566241b1-bc93-4591-b894-6cf517743985
  stop_reason: end_turn
  permission_denials: 5
  denied_tools:
  - Bash
  - Read
  tool_calls: 90
  retrieval_calls: 85
  assistant_text_blocks: 13
citation_count: 10
reference_validation:
  total_references: 3
  verified: 3
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  relevance_assessed: 3
  on_topic: 2
  validator_version: 0.8.0
term_validation:
  total_terms: 45
  verified: 44
  not_found: 0
  obsolete: 0
  unverifiable: 0
  confabulation_rate: 0.0
  not_configured: 1
  not_configured_terms:
  - NC_000019.10:14
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Developmental Delay, Behavioral Abnormalities, and Neuropsychiatric Disorders
- **MONDO ID:** MONDO:0859292 (if available)
- **Causal gene(s):** ADGRL1
- **OMIM:** OMIM:620065
- **Synonyms:** not recorded
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Developmental Delay, Behavioral Abnormalities, and Neuropsychiatric Disorders** covering all of the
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

I'll research this disease. Let me load the search tool and start retrieving sources.

The primary source is Vitobello et al. 2022 (PMID 35907405, PMC9388395). Let me retrieve the full text and the clinical characteristics database.

PMC is behind a bot-check. Let me try Europe PMC's API, which serves open-access full text directly.

Let me use the web-fetch agent for Europe PMC and other sources.

Let me check the proxy README for fetch guidance, and try the NCBI E-utilities and HGNC REST API.

I have the abstract and gene identifiers. The key gap is the phenotype frequency table and variant list. Let me try the NCBI BioC API, which serves PMC full text as JSON and isn't behind the browser-check.

The BioC endpoint rate-limited. Let me retry it after a brief pause.

The JSON endpoint now returns HTTP 200, but the body is an NCBI error page reading "No result can be found." and lists the API usage instead of article text. The coordinator's fallback was conditional on another 429, so I am trying the ASCII version as your original request allowed when a fetch fails.

I could not retrieve the article text from any of the BioC endpoints, so none of the seven items can be answered from the paper.

What happened, in order:

1. **JSON, first attempt:** HTTP 429 (Too Many Requests). No body retrieved.
2. **JSON, retry as requested:** HTTP 200 (text/html), but the body is NCBI's API error page: "\[Error\] : No result can be found." It is followed by the endpoint documentation and a table of data-type codes, and contains no article content. Since it is a 200 with no article, I treated the fetch as failed.
3. **ASCII, as requested:** https://www.ncbi.nlm.nih.gov/research/bionlp/RESTful/pmcoa.cgi/BioC_ascii/PMC9388395/unicode returned HTTP 429 again. No body retrieved.

I have stopped fetching from this host. Two more 429s in a row suggest a rate limit that will keep blocking requests until it clears, and the JSON endpoint's "No result can be found" response suggests this article ID may not be in the BioC open-access service at all. Retrying now would likely fail the same way.

Options:
- Wait and retry the JSON or ASCII URL later. A "No result" reply would not change with a retry.
- Fetch the article's PMC HTML page at https://pmc.ncbi.nlm.nih.gov/articles/PMC9388395/. This is a different host from the one returning the errors, and I can run it if you want it tried.

BioC doesn't have this article and PMC HTML is blocked. I have the abstract and gene data. Let me now get the ClinVar variant classifications (via reliable eutils) and gnomAD constraint, and try the full-text table once more.

I have strong data now. Let me make one final attempt at the full-text phenotype/variant table via Europe PMC, then write the report.

I've exhausted full-text routes. Let me look up the precise ontology-term identifiers (HP, GO, CL, UBERON, CHEBI, NCIT) via the EBI OLS API so I can cite CURIEs accurately, then I'll write the report.

I now have enough well-sourced material to write the report. The one gap I could not retrieve is the exact per-individual phenotype frequency table from the primary paper's full text (PMC, Europe PMC, BioC, and the Kent repository were all blocked or errored) — I flag this where relevant rather than inventing numbers.

---

# Research Report: Developmental Delay, Behavioral Abnormalities, and Neuropsychiatric Disorders (DEDBANP)

**Causal gene: `ADGRL1` (adhesion G protein-coupled receptor L1; formerly `LPHN1`, latrophilin-1).** This report concerns the Mendelian neurodevelopmental disorder catalogued as `MONDO:0859292`, OMIM 620065, UMLS C5774224 (MedGen UID 1823997), whose single established causal gene is *ADGRL1*. The disease and gene were linked in a single 2022 study (Vitobello et al., *Am J Hum Genet*; PMID 35907405), so much of the evidence base rests on that one report plus its mouse model.

> **Scope / interpretation note:** This is an ultra-rare, recently defined disorder (OMIM entry created 2022) with one primary cohort (n≈10). Many template fields (e.g., survival statistics, population prevalence, approved therapies, veterinary natural disease) have no disease-specific data in the literature; these are marked "not available / not applicable." Where I could not retrieve a primary number (notably the exact per-phenotype frequency table, which sits in paywalled/blocked full text), I say so rather than estimate.

**Evidence-retrieval limitations encountered:** OMIM 620065, NCBI Gene, PMC full text, Europe PMC XML, the NCBI BioC service, HGNC, and UniProt were all unreachable this session (403/429/500/reCAPTCHA/proxy refusals). Retrieved sources were: the Vitobello 2022 PubMed abstract (via NCBI E-utilities), MedGen C5774224, NCBI Gene esummary for ID 22859, ClinVar (via E-utilities), a gnomAD-derived constraint summary (genebe.net), and EBI OLS4 for ontology IDs.

---

## 1. Disease Information

**Overview.** DEDBANP (Developmental Delay, Behavioral Abnormalities, and Neuropsychiatric Disorders) is a Mendelian neurodevelopmental disorder characterized by mild global developmental delay with normal or variably impaired intellectual development, in which most affected individuals additionally have behavioral/neuropsychiatric disorders — autism spectrum disorder (ASD), attention-deficit/hyperactivity disorder (ADHD), and executive-functioning deficits. Additional features reported include speech delay, dysmorphic features, hypotonia, sleep disturbances, and seizures; most patients have a normal brain MRI (MedGen C5774224, definition citing OMIM 620065 and Vitobello et al. 2022: https://www.ncbi.nlm.nih.gov/medgen/1823997).

**Key identifiers (all retrieved this session):**
- MONDO: `MONDO:0859292` (per MedGen cross-reference)
- OMIM phenotype: 620065 (DEDBANP)
- OMIM gene: 616416 (*ADGRL1*) (NCBI Gene esummary, ID 22859)
- UMLS CUI: C5774224
- MedGen UID: 1823997
- ICD-10/ICD-11, Orphanet, MeSH: **no specific code retrieved** — this disorder is too new/rare to have a dedicated code located in this session (would map generically to neurodevelopmental-disorder categories).

**Synonyms / alternative names:** "DEDBANP" (the OMIM acronym). The template's "Synonyms: not recorded" is consistent with what I found; MedGen lists only DEDBANP as a synonym (https://www.ncbi.nlm.nih.gov/medgen/1823997). Note that the gene alias list itself includes "DEDBANP" as an *ADGRL1* alias (NCBI Gene 22859).

**Data derivation.** Information is **disease-level / aggregated** (OMIM, MedGen, ClinVar) built on **individual-patient** data from one published cohort (Vitobello et al. 2022, PMID 35907405) plus functional/animal experiments. It is not derived from large EHR cohorts.

`MONDO:0859292` (Developmental delay, behavioral abnormalities, and neuropsychiatric disorders).

---

## 2. Etiology

**Primary cause — genetic.** DEDBANP is caused by heterozygous (monoallelic) pathogenic variants in *ADGRL1*, acting through **haploinsufficiency** (loss of one functional copy). The defining study reported ten individuals, each heterozygous for an *ADGRL1* variant, with a variable combination of developmental delay, intellectual disability, ADHD/ASD features, and epilepsy (Vitobello et al. 2022, PMID 35907405; https://www.pubmed.gov/35907405/). The haploinsufficiency mechanism is supported by in vitro functional assays and an *Adgrl1*-null mouse model (see §6).

**Genetic risk factors.**
- *Causal variants:* heterozygous *ADGRL1* variants — predominantly missense, with truncating (nonsense/frameshift) variants also reported in ClinVar under related conditions (see §4).
- *Mendelian, not susceptibility-locus:* this is a single-gene disorder, not a complex-trait susceptibility association. Regional context: overlapping 19q/19p13 microdeletions encompassing *ADGRL1* have been described in affected individuals (reported in the search-level summary of the 2022 paper; primary deletion detail not independently retrieved).
- *Modifier genes:* not established in humans. Mouse data show a strong **genetic-background effect** on penetrance/viability (see §6, §9), implying modifier loci, but specific modifiers are unidentified.

**Environmental risk factors / protective factors / gene–environment interactions:** **No disease-specific environmental risk factors, protective factors, dietary/lifestyle factors, or GxE interactions have been established.** As a de novo/inherited Mendelian disorder, environmental contribution is presumed minimal; I found no CTD, GWAS, or epidemiologic data addressing this. (Not available.)

---

## 3. Phenotypes

Phenotype **types** present: neurodevelopmental/cognitive signs, behavioral/neuropsychiatric changes, neurological signs, and some physical/dysmorphic manifestations. The feature set below is drawn from the MedGen clinical-feature list (HPO-derived) for C5774224 and the Vitobello 2022 abstract (PMID 35907405). **Exact per-phenotype frequencies (n/10) could not be retrieved** (full-text table blocked); qualitative frequency language from the disease definition is given instead ("most individuals," "may also occur").

| Phenotype | Type | Frequency (qualitative) | Suggested HPO term |
|---|---|---|---|
| Global developmental delay (mild) | Cognitive/developmental | Core feature | `HP:0001263` (Global developmental delay) |
| Intellectual disability (normal→variably impaired) | Cognitive | Variable | `HP:0001249` (Intellectual disability) |
| Autistic behavior / ASD | Behavioral | "Most" have a behavioral/neuropsychiatric disorder | `HP:0000729` (Autistic behavior) |
| ADHD | Behavioral | Common | `HP:0007018` (Attention deficit hyperactivity disorder) |
| Executive-functioning deficits | Behavioral/cognitive | Common | (no distinct HP ID retrieved) |
| Delayed speech & language | Developmental | Reported | `HP:0000750` (Delayed speech and language development) |
| Delayed walking / delayed sitting (motor delay) | Developmental | Reported | (motor-milestone HP terms; walking/sitting IDs not individually retrieved) |
| Hypotonia (decreased muscle tone) | Neurological sign | Reported | `HP:0001290` (Generalized hypotonia) |
| Seizures | Neurological | May occur | `HP:0001250` (Seizure) |
| Sleep disturbance | Behavioral/physiologic | May occur | `HP:0002360` (Sleep disturbance) |
| Stereotyped routines / motor stereotypy | Behavioral | Reported | `HP:0000733` (Motor stereotypy) |
| Dysmorphic features | Physical | May occur | (nonspecific) |
| Macrocephaly | Physical | Reported | `HP:0000256` (Macrocephaly) |
| Joint hypermobility | Physical | Reported | `HP:0001382` (Joint hypermobility) |
| Hypermetropia (far-sightedness) | Ophthalmologic | Reported | `HP:0000540` (Hypermetropia) |
| Overweight/obesity | Metabolic/physical | Reported | `HP:0001513` (Obesity) |
| Periventricular nodular heterotopia | Neuroimaging/structural | Reported (minority; most MRIs normal) | `HP:0032388` (Periventricular nodular heterotopia) |
| Normal brain MRI | Imaging | "Most patients" | `HP:0012443` (Abnormal brain morphology) — i.e., usually ABSENT |

Sources: https://www.ncbi.nlm.nih.gov/medgen/1823997 ; PMID 35907405 (abstract via NCBI E-utilities). HPO IDs via EBI OLS4.

**Age of onset:** childhood/neurodevelopmental (delays evident in infancy–early childhood). **Severity:** generally mild and **variable** ("variable spectrum" per the paper title, PMID 35907405). **Progression:** developmental/static rather than neurodegenerative (not explicitly characterized as progressive). **Quality-of-life impact:** no disease-specific QoL instrument data (EQ-5D/SF-36/PROMIS) available; impact is inferred from the behavioral/cognitive domains (ASD, ADHD, ID) known to affect daily functioning, but no per-phenotype QoL metric was retrieved. (Not available at the disease-specific level.)

---

## 4. Genetic / Molecular Information

**Causal gene.** *ADGRL1* — adhesion G protein-coupled receptor L1 (NCBI Gene ID **22859**; official nomenclature "adhesion G protein-coupled receptor L1"; gene OMIM **616416**). Chromosome **19p13.12**; genomic coordinates NC_000019.10:14,147,742–14,206,168 (GRCh38), 27 exons (NCBI Gene esummary, ID 22859). Gene aliases: **LPHN1, CIRL1, CL1, LEC2, DEDBANP**; protein designations: **latrophilin-1, CIRL-1 (calcium-independent α-latrotoxin receptor 1), lectomedin-2** (NCBI Gene 22859). Canonical clinical transcript: **NM_014921.5** (used throughout ClinVar). `HGNC:ADGRL1` is the approved symbol (numeric HGNC ID not retrieved — HGNC was unreachable this session).

**Gene function (RefSeq summary, paraphrased):** encodes a latrophilin-subfamily G protein-coupled receptor implicated in **both cell adhesion and signal transduction**; in non-human species the protein is cleaved at a GPS (GPCR proteolysis site) domain into two non-covalently associated subunits; it can recruit α-latrotoxin to the synaptic plasma membrane; alternative splicing yields multiple isoforms (NCBI Gene 22859 summary). Latrophilin-1 is a synaptic adhesion GPCR whose physiological ligands include teneurins and FLRT proteins (biology described in the primary paper; the specific ligand-regulated Ca²⁺ assay is summarized below).

**Pathogenic variants.**
- *Affected gene / HGNC symbol:* `ADGRL1`.
- *Variant classes:* predominantly **missense**; **truncating** variants (nonsense, frameshift) are also present in ClinVar. From ClinVar (NCBI E-utilities), variants **explicitly annotated to the DEDBANP condition** (all NM_014921.5) are seven missense variants, all currently **VUS**:
  - c.496G>A (p.Gly166Ser)
  - c.1172T>G (p.Phe391Cys)
  - c.1423T>C (p.Cys475Arg)
  - c.1441C>G (p.Arg481Gly)
  - c.3097C>A (p.Pro1033Thr)
  - c.4372G>C (p.Asp1458His)
  - c.4405C>T (p.Leu1469Phe)
  (ClinVar via E-utilities; condition "Developmental delay, behavioral abnormalities, and neuropsychiatric disorders," MedGen C5774224.)
- *Pathogenic/likely-pathogenic truncating variants* in *ADGRL1* exist in ClinVar under the neighboring labels "Intellectual disability" / "ADGRL1-related condition," e.g., **c.1330C>T (p.Gln444Ter)** — pathogenic; **c.455_456del (p.Glu152fs)** — pathogenic; **c.224_225del (p.Pro75fs)** — likely pathogenic; **c.2110C>T (p.Gln704Ter)** — likely pathogenic. These loss-of-function alleles are consistent with the haploinsufficiency model.
- *ClinVar scope:* 505 total records match `ADGRL1[gene]`; among the first 40 summarized, classifications were ~2 pathogenic, 2 likely pathogenic, 22 VUS, 13 likely benign, 1 benign (most records single-submitter, many without assertion criteria). (ClinVar via E-utilities.)
- *ACMG/AMP classification:* the disease-labeled variants are mostly **VUS**; the original paper (per search-level summaries) classed most cohort variants as VUS with few reaching pathogenic — reflecting a young, small evidence base.
- *Allele frequency:* these are rare/absent in population databases (consistent with strong constraint, below); exact gnomAD per-variant frequencies not retrieved.
- *Origin:* **germline**; inheritance mix of **de novo** and **inherited (including paternally transmitted)** alleles was reported (see §9). No somatic/cancer (COSMIC) relevance.
- *Functional consequence:* **loss of function / haploinsufficiency** (see §6) — the variants impair ligand-induced regulation of Ca²⁺ influx; no gain-of-function or dominant-negative mechanism was demonstrated.

**gnomAD constraint.** *ADGRL1* is strongly constrained, supporting a loss-of-function/haploinsufficiency disease mechanism: a gnomAD v4.1.1-derived summary reports **pLI = 1, LOEUF = 0.28, missense Z ≈ 5.05** (genebe.net, https://genebe.net/gene/hg38/ADGRL1). ⚠️ That page was internally inconsistent (a second table showed different values); the exact figures should be confirmed on the gnomAD browser. A LOEUF <0.35 / pLI ≥0.9 and missense Z ≥3.09 both indicate strong constraint typical of dominant NDD genes.

**Modifier genes / epigenetics / chromosomal abnormalities:** No human modifier genes, and **no DNA-methylation/histone/epigenetic signature** has been defined for this disorder (not available). Large 19p13-region deletions encompassing *ADGRL1* are mentioned as a route to haploinsufficiency but were not independently characterized here. Chromosomal microarray can detect such CNVs (see §10).

HGNC symbol: `HGNC:ADGRL1`.

---

## 5. Environmental Information

**No environmental, lifestyle, or infectious factors are implicated.** DEDBANP is a monogenic disorder; I found no evidence linking toxins, pollution, occupational exposure, diet, smoking/alcohol, or infectious agents to disease causation or triggering. (Not applicable.) The one non-coding/environmental-adjacent consideration is the **genetic background effect** seen in mice (modifier genetics, not environment).

---

## 6. Mechanism / Pathophysiology

**Ordered causal chain (initiating lesion → clinical manifestation):**

1. A **heterozygous loss-of-function or deleterious missense variant in *ADGRL1*** (or a 19p13 deletion removing one copy) **leads to** reduced functional latrophilin-1 protein — i.e., **haploinsufficiency** (demonstrated: strong gnomAD constraint pLI=1; truncating pathogenic alleles; genebe.net; ClinVar).
2. Reduced/abnormal latrophilin-1 **results in** impaired **ligand-induced regulation of calcium (Ca²⁺) influx** at the receptor level — shown when human *ADGRL1* variants were expressed in **neuroblastoma cells**, where they disrupted ligand-triggered Ca²⁺ regulation (demonstrated in vitro; PMID 35907405). Latrophilin-1 is a synaptic adhesion GPCR whose signaling couples to intracellular Ca²⁺/G-protein pathways.
3. Impaired latrophilin-1 adhesion/signaling **leads to** altered **synaptic adhesion and presynaptic function** — in *Adgrl1*-null mouse synaptic preparations this manifested as **increased spontaneous exocytosis of dopamine, acetylcholine, and glutamate** (demonstrated ex vivo; PMID 35907405).
4. Dysregulated neurotransmitter release and synaptic signaling **result in** altered **neural circuit function and behavior** — in mice: **stereotypic behaviors, altered locomotion, augmented acoustic startle, reduced prepulse inhibition (PPI), and sexual dysfunction** (demonstrated; PMID 35907405). Reduced PPI is a translatable endophenotype of sensorimotor-gating deficits seen in neuropsychiatric disease.
5. In humans, this circuit-level dysfunction is **inferred to lead to** the clinical phenotype: **developmental delay, intellectual disability, ASD/ADHD features, and seizures** (the human–mouse parallel is argued by the authors; the human clinical link is observational, the mechanistic bridge inferred).
6. **Branch (pharmacological):** the mouse startle/PPI abnormalities were **responsive to risperidone** (a dopamine/serotonin-receptor antagonist), implying the downstream behavioral phenotype is at least partly mediated by **dopaminergic/serotonergic neurotransmission** and is pharmacologically modifiable (demonstrated in mouse; PMID 35907405).

**Upstream vs downstream:** *ADGRL1* haploinsufficiency (upstream) → synaptic adhesion/Ca²⁺-signaling defect → presynaptic neurotransmitter dysregulation → circuit/behavioral abnormality (downstream).

**Pathways / processes / ontology suggestions:**
- G protein-coupled receptor signaling — `GO:0007186` (G protein-coupled receptor signaling pathway)
- Cell adhesion — `GO:0007155` (cell adhesion)
- Chemical synaptic transmission — `GO:0007268` (chemical synaptic transmission)
- Regulation of synapse assembly — `GO:0051963` (regulation of synapse assembly)
- Neurotransmitter secretion — `GO:0007269` (neurotransmitter secretion)
- Calcium ion transport — `GO:0006816` (calcium ion transport)
- Cellular components: `GO:0045202` (synapse); `GO:0042734` (presynaptic membrane); `GO:0005886` (plasma membrane)
- Cell types: `CL:0000540` (neuron); `CL:0000679` (glutamatergic neuron); `CL:0000700` (dopaminergic neuron)
- Chemical entities: `CHEBI:18243` (dopamine); `CHEBI:15355` (acetylcholine); `CHEBI:16015` (L-glutamic acid); `CHEBI:29108` (calcium(2+))

**Protein dysfunction:** loss of functional latrophilin-1 (an adhesion-GPCR); the gene's GPS-domain autoproteolysis yields associated subunits that recruit α-latrotoxin to the presynaptic membrane (NCBI Gene 22859). **Metabolic/immune/fibrotic mechanisms:** not implicated (not applicable). **Molecular profiling** (transcriptomics/proteomics/metabolomics/single-cell/spatial/CRISPR screens) specific to this disorder: **not available** beyond the targeted functional assays described.

---

## 7. Anatomical Structures Affected

- **Body system:** nervous system (central) — `UBERON:0001017` (central nervous system). Primary organ: brain — `UBERON:0000955` (brain).
- **Brain regions:** no single lesion focus; most patients have normal MRI. When structural abnormality occurs, **periventricular nodular heterotopia** (`HP:0032388`) is reported. Cortical and subcortical circuits relevant to the mouse endophenotypes include cerebral cortex — `UBERON:0000956` (cerebral cortex) — and hippocampal formation — `UBERON:0002421` (hippocampal formation); dopaminergic circuitry is implicated by the risperidone response. (Specific human regional mapping not established.)
- **Tissue/cell level:** **neurons** (`CL:0000540`), with presynaptic dysfunction affecting **glutamatergic** (`CL:0000679`) and **dopaminergic** (`CL:0000700`) neurotransmission (and cholinergic release) per the mouse ex vivo data (PMID 35907405).
- **Subcellular:** synapse (`GO:0045202`), presynaptic membrane (`GO:0042734`), plasma membrane (`GO:0005886`).
- **Lateralization:** diffuse/bilateral (a developmental/behavioral disorder, not a focal/lateralized lesion). Periventricular nodular heterotopia, when present, can be uni- or bilateral; disorder-specific data not retrieved.

---

## 8. Temporal Development

- **Onset:** congenital/pediatric — developmental delays apparent in infancy–early childhood; onset pattern is **insidious/chronic** (developmental), not acute. (Vitobello 2022; MedGen C5774224.)
- **Progression:** **static/non-degenerative** developmental course; seizures and behavioral features may fluctuate. No defined disease "stages." Progression rate and natural-history/longitudinal data: **not available** (single cross-sectional cohort).
- **Disease course / duration:** chronic/lifelong (neurodevelopmental). Relapsing-remitting or spontaneous-remission patterns: not described.
- **Critical period / intervention window:** none formally defined, but — as with other NDDs — **early developmental/behavioral intervention** is the general paradigm; no disorder-specific critical-period study retrieved.

---

## 9. Inheritance and Population

- **Inheritance pattern:** **autosomal dominant** (heterozygous/monoallelic *ADGRL1* variants) via haploinsufficiency (PMID 35907405; search-level OMIM/GeneCards summaries).
- **Variant origin:** mixed — some variants arose **de novo**, others were **inherited, including paternal transmission** (per the paper's cohort table, from search-level summary of PMID 35907405). Paternal/parental transmission of variants to affected children implies **incomplete penetrance and/or variable expressivity**, consistent with the "variable spectrum" framing; precise penetrance figures were not retrieved.
- **Penetrance / expressivity:** incompletely characterized; phenotype is **variable** in severity and feature combination. The mouse model shows **genetic-background-dependent penetrance** (heterozygous abnormalities seen on one background; homozygous nulls non-viable on standard background but surviving to adulthood on a "permissive" background) — a strong signal that modifier genetics shape expression (PMID 35907405).
- **Anticipation / repeat expansion:** not applicable (not a repeat disorder). **Germline mosaicism, founder effects, consanguinity, carrier frequency:** no disorder-specific data (not available). As an autosomal dominant LoF disorder, population carrier screening is not applicable.
- **Epidemiology:** **prevalence and incidence are not established** — the disorder is known from ~10 published individuals (PMID 35907405). No Orphanet/CDC/WHO/GBD figures located.
- **Demographics:** no established ethnic predilection, geographic clustering, sex ratio, or age distribution (ultra-rare; data insufficient). (Not available.)

---

## 10. Diagnostics

**Diagnosis is genetic**, in a child presenting with developmental delay ± intellectual disability and behavioral/neuropsychiatric features (ASD/ADHD), with or without seizures.

- **Genetic testing (primary diagnostic modality):**
  - **Exome sequencing (WES)** and **genome sequencing (WGS)** are the practical route — the original cohort was ascertained through broad sequencing and data-sharing (e.g., GeneMatcher-style matchmaking) for a novel gene (PMID 35907405).
  - **Single-gene / NDD gene-panel testing** of *ADGRL1* (transcript NM_014921.5) once suspected.
  - **Chromosomal microarray (CMA)** to detect 19p13-region copy-number loss encompassing *ADGRL1*.
  - Karyotype/FISH/mtDNA/repeat-expansion testing: not specifically indicated.
- **Clinical / laboratory tests:** no specific biomarker, blood/urine chemistry, or enzyme assay exists. **Brain MRI** is typically **normal** (helping exclude other causes); occasionally shows periventricular nodular heterotopia. **EEG** where seizures are present. (MedGen C5774224; PMID 35907405.)
- **Biomarkers / omics diagnostics / liquid biopsy:** none established (not applicable).
- **Clinical criteria:** no disease-specific diagnostic criteria; behavioral comorbidities are assessed with standard tools (DSM-5 criteria for ASD/ADHD). Diagnosis of DEDBANP rests on genotype + compatible phenotype.
- **Differential diagnosis:** other monogenic NDDs presenting with DD/ID + ASD/ADHD ± epilepsy and normal MRI; distinguished by gene-level findings. (General principle; no disorder-specific DDx list retrieved.)
- **Screening:** no newborn or population screening (ultra-rare, no intervention that would justify screening). Cascade testing of relatives is reasonable once a familial variant is identified, given autosomal dominant inheritance.

---

## 11. Outcome / Prognosis

- **Survival / mortality / life expectancy:** no disease-specific mortality or survival data; the phenotype (DD, ID, behavioral features, variable seizures) is **not described as life-limiting**, and life expectancy is presumed near-normal, but this is **not formally established** (not available). (Of note, homozygous *Adgrl1* loss is embryonic/neonatal-lethal in mice on standard backgrounds — PMID 35907405 — but human disease is heterozygous.)
- **Morbidity / disability / QoL:** morbidity stems from cognitive, communication, and behavioral impairment (ID, ASD, ADHD), which can affect education, independence, and daily functioning; **no quantified disability or QoL (EQ-5D/SF-36/PROMIS) data** are available for this specific disorder.
- **Complications:** seizures (in a subset); behavioral/sleep problems. (MedGen C5774224.)
- **Recovery / prognostic factors:** given the static developmental nature, features persist but may be managed; the mouse data suggest behavioral abnormalities are **pharmacologically responsive (risperidone)**, a hopeful translational pointer but not a human prognostic marker. No validated human prognostic biomarkers (not available).

---

## 12. Treatment

**There is no disease-specific or gene-targeted therapy.** Management is **symptomatic and supportive**, directed at the component features.

- **Pharmacotherapy (symptom-directed, standard of care for the comorbidities, not DEDBANP-specific):**
  - **Risperidone** — an atypical antipsychotic; notable because it **rescued the startle/PPI abnormalities in the *Adgrl1* mouse model** (PMID 35907405), and is clinically used for irritability/aggression in ASD. `CHEBI:8871` (risperidone); `NCIT:C29416` (Risperidone).
  - **ADHD pharmacotherapy** (e.g., methylphenidate) for attention/hyperactivity as clinically indicated — `NCIT:C62045` (Methylphenidate). (General NDD practice; not disorder-specific trial evidence.)
  - **Anti-seizure medication** for the subset with epilepsy (agent choice per seizure type; no disorder-specific guideline).
- **Advanced therapeutics (gene/cell/RNA/targeted/immunotherapy):** **none** developed or in trials for *ADGRL1* (not applicable at present).
- **Surgical/interventional:** none specific.
- **Supportive & rehabilitative:** developmental and behavioral therapies — speech-language therapy, occupational therapy, physical therapy, and behavioral/educational intervention (ABA for ASD features), plus sleep-hygiene measures. `NCIT:C15302` (Physical Therapy); `NCIT:C121351` (Occupational Therapy); speech therapy (no exact NCIT therapy term retrieved — closest NCIT:C19177 is "Speech Therapist").
- **Experimental treatments / trials:** no ClinicalTrials.gov entries specific to DEDBANP/*ADGRL1* were identified in this session (not available).
- **Treatment outcomes / adverse events / algorithms / pharmacogenomics / personalized approaches:** no disorder-specific data; care follows general NDD/ASD/ADHD/epilepsy management pathways.

---

## 13. Prevention

- **Primary prevention:** not applicable (monogenic; no modifiable environmental risk). The only "prevention" lever is **reproductive genetic counseling** once a familial *ADGRL1* variant is known — given autosomal dominant inheritance with de novo and inherited cases, recurrence risk and prenatal/preimplantation testing can be discussed. (Autosomal dominant inheritance per PMID 35907405.)
- **Genetic counseling:** indicated for families with an identified variant; incomplete penetrance/variable expressivity (and the paternal-transmission observations) complicate risk estimates and should be addressed.
- **Secondary prevention / early detection:** early developmental screening and intervention for the behavioral/cognitive features (general NDD best practice).
- **Immunization / public-health / environmental / prophylaxis interventions:** not applicable.

---

## 14. Other Species / Natural Disease

- **Model-relevant ortholog species:** *Mus musculus* — `NCBITaxon:10090` — carries the ortholog **Adgrl1 (Lphn1)**, used in the defining functional study (PMID 35907405). Human: *Homo sapiens* — `NCBITaxon:9606`.
- **Orthologous gene:** mouse *Adgrl1/Lphn1* (NCBI mouse Gene ID not retrieved this session). Latrophilin/adhesion-GPCR family members are broadly conserved across vertebrates and invertebrates (e.g., *C. elegans* lat-1), reflecting conserved synaptic-adhesion function (general knowledge; not independently retrieved here).
- **Natural disease in companion animals / wildlife (OMIA):** **none identified** — no naturally occurring *ADGRL1* disease in domestic or wild animals was located (not available/not applicable).
- **Comparative biology / zoonotic potential / cross-species transmission:** not applicable (non-infectious genetic disorder). Evolutionary conservation of the receptor underpins the translational relevance of the mouse model.

---

## 15. Model Organisms

**Primary model: *Adgrl1* (Lphn1) knockout mouse** (*Mus musculus*, `NCBITaxon:10090`) — the central non-human evidence in Vitobello et al. 2022 (PMID 35907405).

- **Model type:** mammalian germline knockout (constitutive null allele). Heterozygous and homozygous animals studied.
- **Viability:** **homozygous knockouts are non-viable on the standard background**, whereas on a **permissive genetic background homozygous nulls survived to adulthood** — demonstrating a strong **genetic-background (modifier) effect**. **Heterozygous** mice showed neurological and developmental abnormalities on one background (PMID 35907405).
- **Phenotype recapitulation (face/construct validity):** surviving mice displayed **stereotypic behaviors, altered locomotion, augmented acoustic startle, reduced prepulse inhibition, and sexual dysfunction**, plus synaptic changes (**increased spontaneous exocytosis of dopamine, acetylcholine, and glutamate**). The behavioral abnormalities (startle/PPI) were **reversed by risperidone** (PMID 35907405). These recapitulate behavioral/neuropsychiatric and sensorimotor-gating aspects of the human disorder and provide construct validity for haploinsufficiency.
- **In vitro model:** human *ADGRL1* variants expressed in a **neuroblastoma cell line**, assaying **ligand-induced Ca²⁺-influx regulation**, which the variants disrupted — the key functional evidence for loss of function (PMID 35907405).
- **Model limitations:** the strong background-dependence means phenotypes are not uniformly penetrant; homozygous lethality limits some analyses; the model captures behavioral/synaptic endophenotypes but human cognitive/ID features are not directly measurable in mice. (Inferred from the reported background effects.)
- **Other model systems (zebrafish, Drosophila, iPSC/organoids, conditional/humanized lines, IMPC):** not retrieved/not reported for this disorder beyond the above.
- **Suggested applications:** mechanistic study of synaptic adhesion-GPCR signaling, presynaptic neurotransmitter release, and pharmacological rescue of sensorimotor-gating deficits.

Model resource databases to consult (not queried this session): MGI, IMPC/KOMP, IMSR.

---

## Summary of Key Evidence & Citations

- **Vitobello A, Mazel B, Lelianova VG, ... Ushkaryov Y.** "ADGRL1 haploinsufficiency causes a variable spectrum of neurodevelopmental disorders in humans and alters synaptic activity and behavior in a mouse model." *Am J Hum Genet.* 2022 Aug 4;109(8):1436–1457. Epub 2022 Jul 30. PMID **35907405**; PMCID PMC9388395; DOI 10.1016/j.ajhg.2022.06.011. Abstract retrieved via NCBI E-utilities; key points (quoted/paraphrased from abstract): ten individuals heterozygous for *ADGRL1* variants with developmental delay, intellectual disability, ADHD/ASD, and epilepsy; variants in neuroblastoma cells showed **impaired ligand-induced Ca²⁺ influx regulation consistent with haploinsufficiency**; *Adgrl1* knockout mice showed heterozygous abnormalities (homozygous non-viable on standard background, surviving on a permissive background) with **stereotypic behaviors, sexual dysfunction, altered locomotion, augmented startle, reduced prepulse inhibition responsive to risperidone**, and **increased spontaneous exocytosis of dopamine, acetylcholine, and glutamate**. https://www.pubmed.gov/35907405/
- **MedGen C5774224 (UID 1823997)** — disease definition, synonyms (DEDBANP), MONDO:0859292, OMIM 620065, associated gene *ADGRL1* (19p13.12), HPO feature list. https://www.ncbi.nlm.nih.gov/medgen/1823997
- **NCBI Gene 22859 (ADGRL1)** — nomenclature, aliases (LPHN1/CIRL1/CL1/LEC2/DEDBANP), 19p13.12, gene OMIM 616416, RefSeq summary. (via NCBI E-utilities esummary)
- **ClinVar (via NCBI E-utilities)** — 7 VUS missense variants (NM_014921.5) under the DEDBANP condition; pathogenic/likely-pathogenic truncating *ADGRL1* alleles under related labels. https://clinvarminer.genetics.utah.edu/variants-by-condition/Developmental%20delay%2C%20behavioral%20abnormalities%2C%20and%20neuropsychiatric%20disorders
- **gnomAD constraint (v4.1.1, via genebe.net)** — pLI=1, LOEUF=0.28, missense Z≈5.05 (confirm on gnomAD browser; page internally inconsistent). https://genebe.net/gene/hg38/ADGRL1
- Ontology IDs (HP/GO/CL/UBERON/CHEBI/NCIT/NCBITaxon) resolved via EBI OLS4 (https://www.ebi.ac.uk/ols4/).

**Sources:**
- https://www.pubmed.gov/35907405/
- https://pmc.ncbi.nlm.nih.gov/articles/PMC9388395
- https://www.ncbi.nlm.nih.gov/medgen/1823997
- https://www.genecards.org/card/ADGRL1
- https://clinvarminer.genetics.utah.edu/variants-by-condition/Developmental%20delay%2C%20behavioral%20abnormalities%2C%20and%20neuropsychiatric%20disorders
- https://genebe.net/gene/hg38/ADGRL1
- https://read.qxmd.com/read/35907405/adgrl1-haploinsufficiency-causes-a-variable-spectrum-of-neurodevelopmental-disorders-in-humans-and-alters-synaptic-activity-and-behavior-in-a-mouse-model

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 3 |
| Resolved | 3 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| References weighed for topical relevance | 3 |
| On topic | 2 |
| Off topic | 0 |

All extracted references resolved successfully.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 45 |
| Resolved | 44 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 0 |
| Not in the configured ontologies | 1 |

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `NC_000019.10:14` (1 mention)

44 of 45 terms resolved to a current term; the rest could not be looked up either way.