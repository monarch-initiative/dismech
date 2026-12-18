---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-05T05:46:18.347449'
end_time: '2026-12-05T05:50:31.499566'
duration_seconds: 253.15
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Premature Ovarian Failure 6
  mondo_id: MONDO:0012861
  category: Mendelian
  causal_genes: FIGLA
  omim_id: OMIM:612310
  synonyms: premature ovarian failure type 6; FIGLA primary ovarian failure; primary
    ovarian failure caused by mutation in FIGLA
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
  num_turns: 16
  total_cost_usd: 0.9223412749999997
  session_id: 25dc6817-d63f-4afb-8107-e10ac6e476a0
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 37
  retrieval_calls: 35
  assistant_text_blocks: 3
citation_count: 18
reference_validation:
  total_references: 24
  verified: 24
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  relevance_assessed: 24
  on_topic: 20
  validator_version: 0.8.0
term_validation:
  total_terms: 28
  verified: 13
  not_found: 0
  obsolete: 0
  unverifiable: 15
  confabulation_rate: 0.0
  labels_checked: 5
  labels_matching: 4
  labels_variant: 1
  unresolvable_prefixes:
  - MGI
  service_unreachable: 13
  obsolescence_unchecked: 2
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Premature Ovarian Failure 6
- **MONDO ID:** MONDO:0012861 (if available)
- **Causal gene(s):** FIGLA
- **OMIM:** OMIM:612310
- **Synonyms:** premature ovarian failure type 6; FIGLA primary ovarian failure; primary ovarian failure caused by mutation in FIGLA
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Premature Ovarian Failure 6** covering all of the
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


## Output

Still gathering sources. PubMed's web pages are blocked, so I'm pulling the abstracts from NCBI E-utilities instead.

## Part 1: efetch abstracts for 4 PMIDs

Line breaks from the source are joined. Quotes are kept under 125 characters.

**20479125**: "FIGLA, a basic helix-loop-helix transcription factor, balances sexually dimorphic gene expression in postnatal oocytes."
- First author: Hu W. Journal: Mol Cell Biol. Year: 2010.
- "18 testis-specific or -enhanced proteins were identified that were more abundant in Figla null ovaries"
- "Transgenic mice, ectopically expressing Figla in male germ cells, downregulated a subset of these genes"
- "physiological expression of Figla plays a critical dual role in activation of oocyte-associated genes"

**42339879**: "FIGLA Novel Variant c.385-9G>A Affects RNA Splicing in a Minigene Assay."
- First author: Zhang Y. Journal: Ann Hum Genet. Year: 2026 (print Sep; epub Jun 24).
- "A novel heterozygous intronic and POI-associated variant in the FIGLA gene (c.385-9G>A) was identified."
- "retention of a 7-bp intronic sequence from intron 2 was found in the mature mRNA."
- "The FIGLA variant (c.385-9G>A) disrupts mRNA splicing in cells and may contribute to POI in this pedigree."

**42837047**: "Identification of Ywhab as a Candidate Downstream Target of Figla During Ovarian Reserve Establishment."
- First author: Yang L. Journal: Reprod Sci. Year: 2026 (online ahead of print, Oct 6).
- "its deletion primarily disrupted perinatal primordial follicle assembly, accompanied by progressive oocyte loss."
- "In KGN cells, Figla overexpression increased Ywhab expression"
- This is a mouse and KGN cell study.

**26243799**: "Genetics of primary ovarian insufficiency: new developments and opportunities."
- First author: Qin Y. Journal: Hum Reprod Update. Year: 2015.
- This is a review, not an original study.
- "Chromosomal abnormalities have long been recognized as a frequent cause of POI"
- "mostly being found in no more than 1-2% of a single population studied" (the sentence covers FIGLA and other candidate genes)
- "revealed a genetic causation in ∼20-25% of POI cases"

## Part 2: esearch results and top-5 summaries

**(a)** `Liang+FIGalpha+zona+pellucida`: count 1. PMID **9362457**.
- esummary: "FIGalpha, a germ cell specific transcription factor involved in the coordinate expression of the zona pellucida genes." First author Liang L. Journal: Development. Year: 1997.
- efetch, most relevant hit (9362457), verbatim:
  - "An E-box (CANNTG), located approximately 200 bp upstream of the transcription start sites of Zp1, Zp2 and Zp3"
  - "FIGalpha (Factor In the Germline alpha) whose expression was limited to oocytes within the ovary."
  - "The ability of FIGalpha to transactivate reporter genes coupled to each of the three mouse zona promoters"

**(b)** `ESHRE+guideline+premature+ovarian+insufficiency+2024`: count 6 (PMIDs 40377060, 39989447, 39660328, 39652037, 39647506, 38688464). Top 5 summarized below. 38688464 was not summarized because it falls outside the top 5.
1. 40377060: "Premature ovarian insufficiency: addressing the most controversial issues." Panay N. Climacteric. 2025. Commentary.
2. 39989447: "Lifestyle Management in Menopause: A Systematic Review of Women With Premature Ovarian Insufficiency." Yeganeh L. Clin Endocrinol (Oxf). 2025.
3. 39660328: "Evidence-based guideline: premature ovarian insufficiency()." Panay N (ESHRE/ASRM/CREWHIRL/IMS group). Hum Reprod Open. 2024.
4. 39652037: "Evidence-based guideline: Premature Ovarian Insufficiency." ESHRE, ASRM, CREWHIRL and IMS Guideline Group on POI, with Panay N listed first among individual authors. Fertil Steril. 2025.
5. 39647506: "Evidence-based guideline: premature ovarian insufficiency(†)(‡)." Same group. Climacteric. 2024.

Most relevant hit (39652037), efetch, verbatim:
- "The current guideline provides 145 recommendations on symptoms, diagnosis, causation, sequelae and treatment of POI."
- "New data indicate a higher prevalence of POI, 3.5%, than was previously thought."
- "only one elevated FSH >25 IU is required for diagnosis of POI"

**(c)** `FIGLA+46,XX+gonadal+dysgenesis`: count 1. PMID **33101191**.
- esummary: "The Potential Synergic Effect of a Complex Pattern of Multiple Inherited Genetic Variants as a Pathogenic Factor for Ovarian Dysgenesis: A Case Report." First author Cattoni A. Journal: Front Endocrinol (Lausanne). Year: 2020.
- efetch, verbatim:
  - "Non-syndromic primary ovarian insufficiency due to ovarian dysgenesis in 46,XX patients is an uncommon finding in the general population"
  - "we describe a 15-year-old patient diagnosed with gonadal dysgenesis possibly due to the interaction of three potentially pathogenic variants"
  - "Our results support the hypothesis that the severity of the clinical picture of the proband, resulting in complete ovarian dysgenesis, may be due to a synergic detrimental effect of inherited genetic variants."

**(d)** `Figla+TCF3+heterodimer+E-box`: count 0 ("No items found"). No PMIDs, so no summaries or abstracts.

## Pages read
- https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=20479125,42339879,42837047,26243799&rettype=abstract&retmode=text
- https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=pubmed&term=Liang+FIGalpha+zona+pellucida
- https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=pubmed&term=ESHRE+guideline+premature+ovarian+insufficiency+2024
- https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=pubmed&term=FIGLA+46,XX+gonadal+dysgenesis
- https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=pubmed&term=Figla+TCF3+heterodimer+E-box
- https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=pubmed&id=9362457,40377060,39989447,39660328,39652037,39647506,33101191
- https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=9362457,40377060,33101191&rettype=abstract&retmode=text
- https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=39652037&rettype=abstract&retmode=text

# Premature Ovarian Failure 6 (POF6; OMIM 612310; MONDO:0012861): the FIGLA-related disease

**How this report was scoped.** I researched the disease defined by OMIM 612310 and MONDO:0012861, whose causal gene is **FIGLA** (the folliculogenesis-specific bHLH transcription factor, also called FIGα; gene OMIM 608697). I did not research the other numbered POF entries, which have different genes.

**Limits on the sources.** The PubMed web pages blocked automated access. I took abstracts and PMIDs from NCBI E-utilities and from web search instead. I could not retrieve OMIM, Orphanet, HPO, ClinVar, gnomAD, MGI and UniProt pages directly. Any identifier or number I did not retrieve is marked "not verified."

---

## 1. Disease Information

**What it is.** POF6 is a form of premature ovarian failure, also called primary or premature ovarian insufficiency (POI). It was first defined by heterozygous FIGLA variants found in Chinese women with sporadic POF.
- The first study screened 100 women: *"We screened 100 Chinese women with POF for mutations in the oocyte-specific gene FIGLA… identified three variants in four women… Our findings show that a subset of Chinese women with sporadic, premature ovarian failure harbor mutations in FIGLA."* (Zhao et al., Am J Hum Genet 2008; PMID 18499083)
- A secondary record (CISMeF) says the disease is caused by mutation in FIGLA (608697.0001) (https://www.cismef.org/page/detail/en/MIM_PH_612310).

**Identifiers**

| System | ID |
|---|---|
| OMIM (phenotype) | 612310; gene FIGLA 608697 (LOVD disease #03119, https://databases.lovd.nl/shared/diseases/03119) |
| MONDO | MONDO:0012861 (from the request; not independently retrieved) |
| MGI disease page | OMIM:612310 (https://www.informatics.jax.org/disease/OMIM:612310) |
| Orphanet | Probably falls under the umbrella entity "premature ovarian failure / POI"; a specific ORPHA code was not verified |
| ICD-10 | E28.3 (primary ovarian failure), umbrella code; not verified for POF6 specifically |
| ICD-11 | Not verified |
| MeSH | "Primary Ovarian Insufficiency" (umbrella term); descriptor ID not verified |

**Synonyms.** POF6; ovarian failure, premature, type 6 (POF-6) (LOVD); FIGLA-related primary ovarian insufficiency; primary ovarian failure caused by mutation in FIGLA.

**Where the information comes from.** The knowledge comes from individual case and cohort reports and from aggregated disease-level resources (OMIM, LOVD, PanelApp). There are no EHR-based data.

**Evidence status is contested.**
- Genomics England PanelApp says the "evidence that this is a gene causing POI is limited" (https://panelapp.genomicsengland.co.uk/panels/155/gene/FIGLA).
- PanelApp Australia rates FIGLA green (high evidence). It lists inheritance as both monoallelic and biallelic (https://panelapp-aus.org/panels/3166/gene/FIGLA/).

---

## 2. Etiology

**Causal factors**

The cause is genetic: germline FIGLA variants.
- **Heterozygous variants.** These were the original basis of the OMIM entry. PMID 18499083 reported p.A4E in two women, p.G6fsX66 and p.140delN. Mei 2021 (PMID 34778283) reported p.A4E, p.D28E and p.V209I. Zhang 2026 (PMID 42339879) reported the intronic variant c.385-9G>A.
- **Biallelic loss-of-function variants.** A homozygous start-codon variant, c.2T>C (p.Met1Thr), was found in a consanguineous family. Two papers describe it: Chen 2018 (PMID 29914564) and Yuan 2019 (PMID 30474133). They appear to describe the same family. The Yuan title states: *"Bi-allelic recessive loss-of-function mutations in FIGLA cause premature ovarian insufficiency with short stature."*

**Genetic risk factors**
- **Variant association in Indian women** (Tosh 2015; PMID 25314148).
  - *"Two hundred nineteen women with idiopathic POF and 230 healthy controls were recruited… Seven different FIGLA variants were detected among women with POF."*
  - *"A nonsynonymous variant, p.(Arg83Cys), was found only in POF cases."*
  - Two exon-3 variants, c.427G>C and c.557C>T, showed association. Haplotype analysis found no significant difference between cases and controls (abstract summary).
- **Oligogenic or modifier contribution.** Cattoni 2020 (PMID 33101191) describes 46,XX ovarian dysgenesis *"possibly due to the interaction of three potentially pathogenic variants."* The search linked this case to FIGLA, but the abstract does not name the three genes, so I could not confirm that FIGLA is one of them.
- **Low yield.** A review notes that candidate genes such as FIGLA are each *"mostly being found in no more than 1-2% of a single population studied"* (Qin 2015; PMID 26243799).

**Environmental risk factors.** None are specific to POF6. General POI causes such as chemotherapy, radiation, autoimmunity and surgery appear in the ESHRE guideline (PMID 39652037), but no FIGLA-specific interaction has been reported.

**Protective factors.** None are reported.

**Gene–environment interactions.** None are reported (CTD not queried successfully).

---

## 3. Phenotypes

Phenotype data come from fewer than 15 reported probands, so frequencies are qualitative.

| Phenotype | HPO (suggested) | Type | Onset / course | Evidence |
|---|---|---|---|---|
| Premature ovarian insufficiency | HP:0008209 | Clinical sign | Adolescence to adulthood; permanent | All reported cases (PMIDs 18499083, 34778283) |
| Secondary amenorrhea | HP:0000869 | Symptom | Adult; reported in the heterozygous cases | Heterozygous p.G6fs*66 and p.140delN carriers had secondary amenorrhea (as described in PMC6006558) |
| Primary amenorrhea | HP:0000786 | Symptom | Adolescence; biallelic cases | *"An 18-year-old girl and her sister presented with primary amenorrhea"* (PMID 30474133) |
| Elevated FSH and LH (hypergonadotropic hypogonadism) | HP:0000815; HP:0011969 (FSH) | Laboratory | At diagnosis | *"increased FSH and luteinizing hormone levels"* (PMID 30474133) |
| Female infertility | HP:0008222 | Clinical | Reproductive age | Inferred from POI |
| Short stature | HP:0004322 | Physical | Childhood | One biallelic sibling (PMID 30474133) |
| Delayed bone age | HP:0002750 | Radiological | Childhood | Same sibling; search-result summary of PMID 30474133 |
| Ovarian dysgenesis or streak ovary | HP:0008193 or similar | Imaging | Adolescence | Possible, from the Cattoni case (PMID 33101191) |

**Expected sequelae of estrogen deficiency.** These follow from POI in general, not from FIGLA-specific data (ESHRE guideline, PMID 39652037): low bone mineral density (HP:0004349), vasomotor symptoms (hot flashes, HP:0031217), and cardiovascular risk.

**Quality of life.** No FIGLA-specific data exist. In POI generally, infertility and estrogen deficiency affect psychological well-being, sexual health and bone health, which the ESHRE guideline addresses (PMID 39652037).

---

## 4. Genetic / Molecular Information

**Gene.** FIGLA (folliculogenesis specific bHLH transcription factor), OMIM 608697.
- The HGNC ID is commonly given as HGNC:24669 (not verified this session).
- The protein is a basic helix-loop-helix transcription factor expressed in oocytes. Liang 1997 (PMID 9362457) states: *"FIGalpha (Factor In the Germline alpha) whose expression was limited to oocytes within the ovary."*

**Reported variants**

| Variant (protein) | Class | Zygosity | Population | Function | Source |
|---|---|---|---|---|---|
| c.11C>A (p.A4E) | Missense | Heterozygous | Chinese (2 in Zhao; also in Mei) | Lower ZP1/2/3 transactivation (Mei) | PMIDs 18499083, 34778283 |
| c.15_36del (p.G6fsX66) | Frameshift | Heterozygous | Chinese | Proposed haploinsufficiency | PMID 18499083 |
| c.419_421delACA (p.140delN) | In-frame deletion | Heterozygous | Chinese | Disrupts binding to the TCF3 HLH domain in yeast two-hybrid assays (secondary summary) | PMID 18499083 |
| c.84C>A (p.D28E) | Missense | Heterozygous | Chinese | Lower ZP promoter binding (ChIP) and lower luciferase activity | PMID 34778283 |
| c.625G>A (p.V209I) | Missense | Heterozygous | Chinese | Same as above | PMID 34778283 |
| c.2T>C (p.Met1Thr) | Start-loss | Homozygous | Chinese, consanguineous | *"does not affect FIGLA transcription, but blocks the synthesis of the full-length FIGLA protein"* (summary) | PMIDs 29914564, 30474133 |
| p.(Arg83Cys) | Missense | — | Indian | Found in cases only | PMID 25314148 |
| c.427G>C, c.557C>T | Exon-3 variants | — | Indian | Association only | PMID 25314148 |
| c.385-9G>A | Intronic splice | Heterozygous | Pedigree (2026) | *"retention of a 7-bp intronic sequence from intron 2"* in a minigene assay | PMID 42339879 |

**Classification and allele frequency.**
- Formal ACMG and ClinVar classifications were not retrieved.
- Chen 2018 reported c.2T>C as absent from ExAC, gnomAD, 1000G and dbSNP (PMC6006558).
- Yuan 2019 reported it as *"absent in 382 control subjects."*
- Chen 2018 noted that the earlier heterozygous study *"did not prove the cause and effect of the variants."*

**Origin.** All reported variants are germline. No somatic role is known.

**Functional consequence.**
- For the biallelic variant: loss of function.
- For the heterozygous variants: haploinsufficiency or partial loss of transactivation is proposed but not proven.
- Dominant-negative action has been hypothesized for some missense variants but not demonstrated.

**Modifiers, epigenetics, chromosomal abnormalities.** None are known for POF6. Chromosomal abnormalities are a frequent cause of POI in general (PMID 26243799) and should be excluded before attributing POI to FIGLA.

---

## 5. Environmental Information

No environmental, lifestyle or infectious factors are known to cause or modify POF6. General POI exposures (chemotherapy, pelvic radiation, smoking) may add to risk, but this has not been studied in FIGLA carriers.

---

## 6. Mechanism / Pathophysiology

### Causal chain

1. **Initiating lesion.** A germline FIGLA variant leads to absent or reduced functional FIGLA protein in oocytes.
   - Biallelic start-loss blocks full-length protein synthesis (demonstrated in vitro; PMID 30474133).
   - Heterozygous missense variants reduce DNA binding and transactivation (demonstrated in vitro; PMID 34778283).
2. **Partner binding.** Loss of FIGLA–partner heterodimerization leads to failed binding to E-box sites (CANNTG).
   - FIGLA binds E-boxes as a bHLH factor: *"An E-box (CANNTG), located approximately 200 bp upstream of the transcription start sites of Zp1, Zp2 and Zp3"* (mouse; PMID 9362457).
   - p.140delN disrupts TCF3 binding (yeast two-hybrid; PMID 18499083, secondary summary).
3. **Oocyte gene program.** Failed E-box binding leads to reduced expression of oocyte-specific genes.
   - These include ZP1, ZP2 and ZP3, which encode the zona pellucida, and the NLRP (NALP) family.
   - Joshi 2007 (mouse): *"FIGLA functions as a key regulatory molecule in coordinating expression of the NALP family of genes"* (PMID 17567914).
   - Branch: FIGLA loss also leads to de-repression of male germ-cell genes. Hu 2010: *"18 testis-specific or -enhanced proteins were identified that were more abundant in Figla null ovaries"*; FIGLA has *"a critical dual role in activation of oocyte-associated genes"* (PMID 20479125). Joshi 2007: *"FIGLA also inhibits expression of male germ cell specific genes that might otherwise disrupt normal oogenesis."*
4. **Follicle assembly.** The disrupted oocyte program leads to failed breakdown of germ-cell cysts and failed primordial follicle assembly around the time of birth.
   - Mouse: *"primordial follicles were not formed at birth"* (PMID 11023867).
   - Zebrafish: *"Figla is essential for ovarian differentiation and follicle formation"* (PMID 37990081).
   - Ywhab has been proposed as a downstream target (PMID 42837047).
5. **Oocyte loss.** Unassembled oocytes are lost to apoptosis, leaving a depleted ovarian reserve.
   - Mouse: *"massive depletion of oocytes resulted in shrunken ovaries"* (PMID 11023867).
6. **Clinical branch.**
   - **6a. Complete loss (biallelic).** No reserve is established, leading to primary amenorrhea in adolescence (human: PMID 30474133).
   - **6b. Partial loss (heterozygous).** A reduced or accelerated-loss reserve is inferred, leading to secondary amenorrhea in adulthood (PMID 18499083). This step is inferred: no human ovarian histology is available.
7. **Endocrine consequence.** Follicle depletion causes loss of estradiol and inhibin. This in turn causes high FSH and LH (hypergonadotropic hypogonadism), infertility and the long-term effects of estrogen deficiency (general POI physiology; PMID 39652037).

### Checklist detail

- **Pathways.** bHLH E-box transcriptional regulation in oocytes; the oocyte transcriptional network with SOHLH1, LHX8 and NOBOX (Sohlh1 disruption down-regulates Figla, per a secondary summary).
- **GO biological process.**
  - Primordial follicle formation and assembly: GO:0001541 (ovarian follicle development) and GO:0001544 (initiation of primordial ovarian follicle growth). An exact "primordial follicle assembly" term was not verified.
  - Oogenesis: GO:0048477.
  - Regulation of transcription by RNA polymerase II: GO:0006357.
  - Negative regulation of male germ-cell gene expression is not a single GO term.
- **Cell types (CL).** Oocyte (CL:0000023), primary oocyte (CL:0000654), granulosa cell (CL:0000501; secondary, through failed follicle assembly).
- **Protein dysfunction.** Loss of function. Possibly impaired TCF3 (E12/E47) partnering.
- **Immune, metabolic, epigenetic changes.** None are reported.
- **Omics.**
  - Mouse Figla-null ovary microarrays (PMID 17567914) and proteomics (PMID 20479125).
  - Single-cell work shows FIGLA as an oocyte marker, but no POF6 patient omics data exist.
  - POI patient iPSC-derived primordial germ cells have been studied (PMID 31151408); I did not confirm whether these were FIGLA patients.

---

## 7. Anatomical Structures Affected

- **Primary organ.** Ovary (UBERON:0000992). The endocrine and reproductive systems are involved.
- **Secondary effects** (through estrogen deficiency): bone (UBERON:0002481), cardiovascular system, uterus and endometrium. In one biallelic case, short stature and delayed bone age suggest skeletal involvement.
- **Tissue and cell.**
  - Ovarian follicle (UBERON:0001305), primordial follicle (UBERON:0000035, not verified), ovarian cortex.
  - Oocytes (CL:0000023) are the cells where FIGLA acts directly.
- **Subcellular.** Nucleus (GO:0005634); transcription regulator complex. The zona pellucida (GO:0035805) is a downstream product.
- **Laterality.** Bilateral; systemic germline disease.

---

## 8. Temporal Development

- **Onset.**
  - Biallelic cases present in adolescence with primary amenorrhea (an 18-year-old proband; PMID 30474133).
  - Heterozygous cases present in adulthood before age 40 with secondary amenorrhea (PMID 18499083).
  - The underlying defect is probably developmental: perinatal follicle assembly in mice (PMID 11023867).
- **Course.** Chronic and lifelong. The ovarian reserve declines progressively. Natural-history data are not available.
- **Remission.** No spontaneous remission is documented for FIGLA cases. Intermittent ovarian function occurs in POI generally (ESHRE).
- **Critical periods.**
  - Fertility preservation before reserve depletion. This is theoretical for heterozygous carriers.
  - Starting hormone replacement during puberty and adolescence for bone and uterine development.

---

## 9. Inheritance and Population

- **Inheritance.**
  - OMIM and LOVD list autosomal dominant inheritance (LOVD #03119).
  - Biallelic autosomal recessive cases have been shown (PMIDs 29914564, 30474133).
  - PanelApp Australia lists both monoallelic and biallelic inheritance.
- **Penetrance.** Incomplete or unknown for heterozygous variants.
  - Male carriers are unaffected. Figla-null male mice are fertile (PMID 11023867).
  - The two homozygous sisters were both affected.
- **Expressivity.** Variable: from primary amenorrhea, with or without short stature, to secondary amenorrhea.
- **Anticipation and mosaicism.** Not reported.
- **Consanguinity.** Relevant for the recessive form.
- **Founder effects.** Not established. p.A4E recurred in Chinese cohorts (PMIDs 18499083, 34778283).
- **Prevalence.**
  - POF6 itself is extremely rare, with fewer than 20 reported carriers in the literature.
  - The ESHRE 2024 guideline states for POI overall: *"New data indicate a higher prevalence of POI, 3.5%, than was previously thought"* (PMID 39652037).
  - FIGLA variants account for at most about 1–4% of POI in the cohorts studied: 4/100 (PMID 18499083) and 4/113 (PMID 34778283).
- **Populations.** Reports come mainly from Chinese and Indian populations.
- **Sex.** Female only, as an expressed phenotype.

---

## 10. Diagnostics

**Clinical criteria (ESHRE/ASRM/CREWHIRL/IMS 2024).**
- The guideline *"provides 145 recommendations on symptoms, diagnosis, causation, sequelae and treatment of POI,"* and *"only one elevated FSH >25 IU is required for diagnosis of POI"* (PMID 39652037).
- Diagnosis also requires oligo- or amenorrhea of at least 4 months in a woman under 40 (ESHRE general criteria; this detail was not quoted in what I retrieved).

**Laboratory tests.** FSH, LH, estradiol and AMH. AMH (anti-Müllerian hormone) is typically low in POI; this is a general POI finding.

**Imaging.** Pelvic ultrasound for ovarian size and antral follicle count (small or streak ovaries). DXA for bone density.

**Genetic testing.**
- Karyotype and FMR1 premutation testing come first, as standard POI work-up. Chromosomal causes are frequent (PMID 26243799).
- Next: a POI gene panel (FIGLA is on the Genomics England and PanelApp Australia POI panels) or exome or genome sequencing. Exome sequencing found the c.2T>C variant (PMID 29914564); genome sequencing was used by Yuan (PMID 30474133).
- Splice analysis, such as a minigene assay, can help classify intronic variants (PMID 42339879).
- Genetic testing in general explains about 20–25% of POI (PMID 26243799).

**Differential diagnosis.**
- Turner syndrome and other X-chromosome abnormalities.
- FMR1 premutation (fragile X-associated POI).
- Autoimmune oophoritis (adrenal and thyroid antibodies).
- Iatrogenic POI.
- Other monogenic POI: NOBOX, BMP15, GDF9, FSHR, NR5A1, among others.
- Hypogonadotropic hypogonadism (low FSH).

**Screening.** No population screening exists. Cascade testing of female relatives is possible once a variant is identified.

---

## 11. Outcome / Prognosis

- **Survival.** Not reduced by FIGLA itself. Untreated POI in general is linked to higher cardiovascular and osteoporosis risk and lower life expectancy (ESHRE; no FIGLA-specific data).
- **Morbidity.** Infertility (usually permanent), osteopenia or osteoporosis, vasomotor symptoms and psychosexual effects.
- **Recovery.** Spontaneous ovarian recovery is unlikely. Fertility is typically achieved only with donor oocytes.
- **Prognostic factors.**
  - Biallelic genotype suggests earlier and more severe disease (primary amenorrhea).
  - AMH and FSH levels may help predict how much ovarian reserve remains.
- **Prognostic biomarkers.** None are validated.

---

## 12. Treatment

There is no disease-specific therapy. Management follows POI guidelines (PMID 39652037).

| Intervention | Purpose | NCIT (suggested; IDs not verified) |
|---|---|---|
| Hormone replacement therapy (estradiol plus a progestogen) or combined hormonal contraceptives | Induce puberty or replace hormones until the average age of menopause; protect bone and heart | "Hormone Replacement Therapy"; "Estradiol" |
| Puberty induction with incremental estradiol | Primary amenorrhea cases | "Estrogen Therapy" |
| Oocyte donation with IVF | Fertility | "In Vitro Fertilization"; "Oocyte Donation" |
| Fertility preservation (oocyte or ovarian-tissue cryopreservation) for at-risk relatives while reserve remains | Prevention of infertility | "Cryopreservation" |
| Calcium, vitamin D, weight-bearing exercise, DXA monitoring | Bone health | — |
| Psychological support and counseling | Quality of life | "Counseling" |

- **Pharmacogenomics.** None.
- **Gene or cell therapy.** None in trials. Stem-cell-derived extracellular vesicles (PMID 42034223) and herbal formulas (PMID 42854644) are preclinical, are not FIGLA-specific, and their effects on FIGLA expression were not verified.
- **Experimental options.** In vitro activation or platelet-rich plasma for POI in general. These are not specific to POF6, and I did not retrieve NCT numbers.

---

## 13. Prevention

- **Primary prevention.** None. Genetic counseling is available. Preimplantation genetic testing can be offered to couples where both carry a recessive variant, as in consanguineous families.
- **Secondary prevention.** Cascade testing of female relatives of probands, with counseling about early childbearing or oocyte cryopreservation. This is extrapolated; there is no outcome data.
- **Tertiary prevention.** HRT to prevent osteoporosis and cardiovascular disease (ESHRE 2024, PMID 39652037).
- **Immunization and public health.** Not applicable.

---

## 14. Other Species / Natural Disease

- **Orthologs.** Mouse *Figla* (MGI allele MGI:2158347, https://www.informatics.jax.org/allele/MGI:2158347) and zebrafish *figla* (PMID 37990081). NCBI Gene IDs were not verified.
- **Naturally occurring disease.** None found; OMIA was not checked.
- **Conservation.** FIGLA's role in follicle formation is conserved from fish to mammals. In zebrafish, *"Germ cells in figla-/-;dmrt1-/- double mutant remained in cysts without forming follicles"* (PMID 37990081).
- **Zoonotic potential.** None.

---

## 15. Model Organisms

| Model | Type | Phenotype | Recapitulation | Source |
|---|---|---|---|---|
| *Figla*-null mouse (ES-cell targeted knockout) | Knockout | No primordial follicles form at birth; massive oocyte loss; shrunken ovaries; female sterility; Zp1/2/3 not expressed; males fertile | Models the biallelic form (absent follicle reserve, primary amenorrhea) well; models heterozygous POF poorly, since heterozygous mice are not reported as affected | PMIDs 11023867, 17567914 |
| *Figla*-null ovary proteome and transcriptome | Omics | Male germ-cell genes de-repressed; NLRP genes reduced | Mechanistic | PMIDs 17567914, 20479125 |
| Transgenic mice with ectopic *Figla* in male germ cells | Gain of function | *"downregulated a subset of these genes"*; defects in spermatogenesis | Mechanistic only | PMID 20479125 |
| Zebrafish *figla*-/- (including with *dmrt1*-/-) | Knockout | No ovarian differentiation or follicle formation; *nobox* acts later in follicle development | Conserved mechanism; zebrafish sex determination differs from mammals | PMID 37990081 |
| Mouse *Figla* deletion and Ywhab target analysis; KGN granulosa-like human cell line | Mouse / in vitro | Disrupted perinatal follicle assembly; Figla overexpression raises Ywhab | Mechanistic | PMID 42837047 |
| Minigene splice assay | In vitro | c.385-9G>A causes intron retention | Variant interpretation | PMID 42339879 |

- **Model limitations.**
  - No knock-in mouse carries a human patient variant such as p.A4E or c.2T>C.
  - Heterozygous models do not reproduce the proposed haploinsufficiency.
  - Neither mice nor fish model the short-stature phenotype.
- **Resources.** MGI (OMIM:612310 disease page), IMSR and ZFIN.

---

## Key references (PMIDs retrieved this session)

| PMID | Reference | Notes |
|---|---|---|
| 9362457 | Liang L, Development 1997 | FIGα coordinates expression of the ZP genes |
| 11023867 | Soyal SM, Development 2000 | Figla-null mouse |
| 17567914 | Joshi S, BMC Dev Biol 2007 | Ovarian gene expression without FIGLA |
| 18499083 | Zhao H, Am J Hum Genet 2008 | First POF6 report |
| 20479125 | Hu W, Mol Cell Biol 2010 | FIGLA balances sexually dimorphic gene expression |
| 25314148 | Tosh D, Menopause 2015 | Indian cohort |
| 26243799 | Qin Y, Hum Reprod Update 2015 | POI genetics review |
| 29914564 | Chen B, J Ovarian Res 2018 | Biallelic c.2T>C |
| 30474133 | Yuan P, Clin Genet 2019 | Biallelic loss of function with short stature |
| 33101191 | Cattoni A, Front Endocrinol 2020 | Oligogenic ovarian dysgenesis |
| 34778283 | Mei L, Front Med 2021 | Chinese cohort; corrigendum PMID 36148460 |
| 37990081 | Wu K, Commun Biol 2023 | Zebrafish figla/nobox |
| 39652037 | ESHRE/ASRM/CREWHIRL/IMS POI guideline, Fertil Steril 2025 | Also published in Hum Reprod Open 2024 (PMID 39660328) |
| 42339879 | Zhang Y, Ann Hum Genet 2026 | c.385-9G>A splicing |
| 42837047 | Yang L, Reprod Sci 2026 | Ywhab as a Figla target |

**Other web sources:** [LOVD POF6](https://databases.lovd.nl/shared/diseases/03119) · [Genomics England PanelApp FIGLA](https://panelapp.genomicsengland.co.uk/panels/155/gene/FIGLA) · [PanelApp Australia FIGLA](https://panelapp-aus.org/panels/3166/gene/FIGLA/) · [MGI OMIM:612310](https://www.informatics.jax.org/disease/OMIM:612310) · [MGI Figla allele](https://www.informatics.jax.org/allele/MGI:2158347) · [CISMeF MIM 612310](https://www.cismef.org/page/detail/en/MIM_PH_612310) · [Chen 2018, PMC6006558](https://pmc.ncbi.nlm.nih.gov/articles/PMC6006558) · [Mei 2021, PMC8585841](https://pmc.ncbi.nlm.nih.gov/articles/PMC8585841) · [Zhao 2008, PMC2427265](https://pmc.ncbi.nlm.nih.gov/articles/PMC2427265) · [Hu 2010, PMC2897557](https://pmc.ncbi.nlm.nih.gov/articles/PMC2897557)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 24 |
| Resolved | 24 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| References weighed for topical relevance | 24 |
| On topic | 20 |
| Off topic | 0 |

All extracted references resolved successfully.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 28 |
| Resolved | 13 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 15 |
| Terms whose name was checked | 5 |
| Terms named correctly | 4 |
| Terms named as a **different** term | 0 |
| Terms whose name is worth a second look | 1 |

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `HP:0002750` (1 mention) - the report calls it "Delayed bone age"; HP calls it **Delayed skeletal maturation**, and lists "Delayed bone age" among its other names

### Terms the ontology service could not be reached for

13 term(s) could not be checked because the ontology service was unreachable (a timeout, 5xx, 408 or 429), not because anything looks wrong with them. Re-run when the service is reachable -- the label cache resumes, so only the unresolved terms are retried:

- `MONDO:0012861` (3 mentions)
- `OMIM:612310` (6 mentions)
- `HP:0011969` (1 mention)
- `HP:0008222` (1 mention)
- `HP:0004322` (1 mention)
- `HP:0008193` (1 mention)
- `HP:0004349` (1 mention)
- `GO:0001541` (1 mention)
- `CL:0000023` (2 mentions)
- `UBERON:0000992` (1 mention)
- `UBERON:0001305` (1 mention)
- `UBERON:0000035` (1 mention)
- `GO:0005634` (1 mention)

### Terms whose obsolescence could not be checked

2 term(s) resolved, so they exist, but the ontology service was unreachable for the deprecation check -- treat their obsolescence as unknown rather than clean, and re-run to confirm:

- `HP:0000869` (1 mention)
- `GO:0006357` (1 mention)

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `MGI`.

13 of 28 terms resolved to a current term; the rest could not be looked up either way.