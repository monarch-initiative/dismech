---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-28T22:04:34.849472'
end_time: '2026-12-28T22:12:50.819035'
duration_seconds: 495.97
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Polymicrogyria With or Without Vascular-Type Ehlers-Danlos Syndrome
  mondo_id: MONDO:0032688
  category: Mendelian
  causal_genes: COL3A1
  omim_id: OMIM:618343
  synonyms: polymicrogyria with or without vascular-type EDS; vascular Ehlers-Danlos-polymicrogyria
    syndrome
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
  web_search_requests: 6
  num_turns: 15
  total_cost_usd: 0.9557705899999999
  session_id: 0378caf6-df42-4800-9146-2df0c1836583
  stop_reason: end_turn
  permission_denials: 4
  denied_tools:
  - Bash
  - Write
  tool_calls: 114
  retrieval_calls: 110
  assistant_text_blocks: 2
citation_count: 18
reference_validation:
  total_references: 14
  verified: 14
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  relevance_assessed: 14
  on_topic: 12
  validator_version: 0.8.0
term_validation:
  total_terms: 70
  verified: 37
  not_found: 0
  obsolete: 0
  unverifiable: 32
  confabulation_rate: 0.0
  labels_checked: 8
  labels_matching: 8
  not_configured: 1
  not_configured_terms:
  - ORPHA:636941
  service_unreachable: 30
  obsolescence_unchecked: 15
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Polymicrogyria With or Without Vascular-Type Ehlers-Danlos Syndrome
- **MONDO ID:** MONDO:0032688 (if available)
- **Causal gene(s):** COL3A1
- **OMIM:** OMIM:618343
- **Synonyms:** polymicrogyria with or without vascular-type EDS; vascular Ehlers-Danlos-polymicrogyria syndrome
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Polymicrogyria With or Without Vascular-Type Ehlers-Danlos Syndrome** covering all of the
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

I'm collecting primary sources (OMIM, PubMed abstracts, ontology IDs) before I write the report.

# Polymicrogyria With or Without Vascular-Type Ehlers-Danlos Syndrome (PMGEDSV; COL3A1; MONDO:0032688; OMIM #618343)

**Scope.** This report covers the autosomal recessive disorder caused by **biallelic variants in *COL3A1***, HGNC:2201 (collagen type III alpha 1 chain), on 2q32.2. This is the gene that also causes autosomal dominant vascular EDS. MONDO:0032688 has the label (polymicrogyria with or without vascular-type Ehlers-Danlos syndrome). Heterozygous *COL3A1* vascular EDS is a separate entity: MONDO:0017314 (Ehlers-Danlos syndrome, vascular type), OMIM #130050. Here it is used only for context and for management evidence borrowed from it.

**How the evidence was gathered.**
- Bash access to NCBI E-utilities was blocked in this run. I used web search, a third-party mirror of OMIM #618343, PubMed and Europe PMC search pages, and EBI OLS4 for ontology IDs.
- PubMed abstract pages returned errors, and Europe PMC text came back only in paraphrase. The direct quotes below are therefore the short abstract excerpts that appeared in search snippets. They are marked "(abstract excerpt)".
- The whole literature is about 8 patients in 5 families. All frequencies below are counts, not population estimates.

---

## 1. Disease Information

**Overview.** OMIM describes PMGEDSV as an autosomal recessive disorder with a highly variable phenotype ([OMIM 618343 mirror](https://git.lsit.ucsb.edu/publicdata/nih-gov/raw/branch/main/www.ncbi.nlm.nih.gov/omim/618343)):
- All patients have polymicrogyria and other variable structural brain anomalies on imaging.
- Only some have developmental delay or seizures.
- Only some have connective tissue defects. These mainly affect the vascular system and can cause early death.

The brain malformation is a frontoparietal "cobblestone-like" polymicrogyria. It resembles the malformation caused by biallelic *ADGRG1* (*GPR56*) variants.

**Identifiers**

| Resource | ID |
|---|---|
| MONDO | MONDO:0032688 (polymicrogyria with or without vascular-type Ehlers-Danlos syndrome) |
| OMIM | #618343 (phenotype); *120180 (COL3A1 gene) |
| Orphanet | ORPHA:636941, as listed on the OMIM page |
| UMLS / MedGen | C5193040 / 1675672 ([MedGen](https://ncbi.nlm.nih.gov/medgen/1675672)) |
| KEGG | Listed under polymicrogyria, H00271 ([KEGG](https://www.kegg.jp/entry/H00271)) |
| ICD-10 / ICD-11 / MeSH | No disease-specific code was retrieved. The broader polymicrogyria and EDS codes would apply. |

**Synonyms:** PMGEDSV; polymicrogyria with or without vascular-type EDS; COL3A1-related cobblestone-like cortical malformation; autosomal recessive vascular EDS (Plancke et al. 2009, PMID 19455184).

**Data source.** All knowledge comes from published case reports of individual patients and families, aggregated by OMIM, MedGen and Orphanet. There are no registries or EHR cohorts.

## 2. Etiology

**Causal factors.** The disorder is purely genetic: homozygous or compound heterozygous *COL3A1* variants (OMIM 618343). Reported genotypes:

| Report | Patients | Genotype |
|---|---|---|
| Plancke et al. 2009, PMID 19455184 | 1 girl, consanguineous parents | Homozygous null allele, c.479dup (OMIM 120180.0034). [ClinVar RCV000022485](https://www.ncbi.nlm.nih.gov/clinvar/RCV000022485/) records it as NM_000090.4:c.479dup (p.Lys161fs). Europe PMC paraphrase: no type III collagen was made, and the heterozygous parents were unaffected. |
| Jørgensen et al. 2015, PMID 25205403 | 2 siblings | Compound heterozygous c.1786C>T p.(Arg596*) and c.3851G>A p.(Gly1284Glu) (PubMed snippet) |
| Horn et al. 2017, PMID 28742248, patient 1 | 1 girl, consanguineous Turkish parents | Compound heterozygous loss-of-function variants. OMIM numbers them 120180.0037 and 0038; one is a nonsense variant at c.1282C>… (snippet truncated). |
| Horn et al. 2017, patients 2–3 | 2 siblings from Chechnya/Ingushetia | Homozygous c.145C>G p.(Pro49Ala) |
| Vandervore et al. 2017, PMID 28258187 | 2 siblings from a Chechen mountain village | Homozygous p.Pro49Ala (OMIM 120180.0039) |

**Genetic risk factors**
- Consanguinity: two families were consanguineous.
- Shared ancestry: the recurrent p.Pro49Ala allele was found in two families of Chechen/Ingush origin. This suggests a possible regional founder allele, which I infer and which has not been formally haplotype-tested in the sources retrieved.
- Carrier parents are usually unaffected. However, a carrier of a null or glycine-substitution allele is at risk of heterozygous vascular EDS (VEDS)-type features:
  - In the Jørgensen family, the mother had subtle connective tissue signs and there was "marked clinical variability in the extended family" (paper title).
  - Horn patient 1's maternal grandfather died of an aortic aneurysm (OMIM).

**Environmental risk factors, protective factors and gene–environment interactions:** none described. None of the retrieved data report modifier alleles or GxE effects.

## 3. Phenotypes

Counts are from about 8 published individuals (OMIM 618343; PMIDs 19455184, 25205403, 28742248, 28258187). Brain imaging is reported for 7 of them; the Jørgensen brother has no brain imaging reported.

| Phenotype | HPO | Count / frequency | Onset, course, notes |
|---|---|---|---|
| Polymicrogyria / cortical dysplasia (frontoparietal, bilateral, cobblestone-like) | HP:0002126 (Polymicrogyria); related HP:0007260 (Type II lissencephaly), whose synonym is "cobblestone lissencephaly" | 7/7 imaged (100%) | Congenital and static |
| Cerebellar (micro)cysts | HP:0002350 (Cerebellar cyst) | 5/8: Horn ×3, Vandervore ×2 | Congenital |
| White matter abnormality | HP:0002500 (Abnormal cerebral white matter morphology) | 5/8 | Congenital |
| Vermis / pontine hypoplasia | HP:0001320 (Cerebellar vermis hypoplasia); HP:0012110 (Hypoplasia of the pons) | Horn patient 1, Vandervore sibs | Congenital |
| Thin corpus callosum | HP:0002079 (Hypoplasia of the corpus callosum) | Horn patient 1 | Congenital |
| Ventricular dilatation | HP:0002119 (Ventriculomegaly) | Plancke patient | Congenital |
| Global developmental delay / ID | HP:0001263 (Global developmental delay); HP:0001249 (Intellectual disability) | About 6/8; absent in the Jørgensen sister, who had normal cognition | Infancy. Severity ranges from mild to severe: walking at 4.5 years and inability to walk or speak at 3 years in the Chechen sibs (Vandervore). |
| Delayed walking | HP:0031936 (Delayed ability to walk) | Several patients, e.g. Plancke (walked at 30 months) | Infancy |
| Seizures | HP:0001250 (Seizure); HP:0002121 (Generalized non-motor (absence) seizure) | About 5/8 | Onset from 26 months to 5 years. The Plancke patient had absence seizures. |
| Intracranial hemorrhage (aneurysmal) | HP:0002170 (Intracranial hemorrhage); HP:0004944 (Dilatation of the cerebral artery) | 1/8: Horn patient 1, at 22 months | Acute and life-threatening |
| Arterial / aortic dissection | HP:0005294 (Arterial dissection); HP:0002647 (Aortic dissection) | 1/8: Jørgensen brother, fatal at 15 years | Adolescence; catastrophic |
| Easy bruising, thin skin, atrophic scars, varicose veins | HP:0000978 (Bruising susceptibility); HP:0000963 (Thin skin); HP:0001075 (Atrophic scars); HP:0002619 (Varicose veins) | Plancke patient, by age 10 | Childhood; progressive |
| Joint hypermobility | HP:0001382 (Joint hypermobility) | 2–3/8, mild in the Vandervore boy | — |
| Clubfoot | HP:0001762 (Talipes equinovarus) | 1/8: Horn patient 1 | Congenital |
| Bowel complication (fatal) | HP:0031368 (Intestinal perforation) | 1/8: Plancke patient died of small-bowel complications. The exact lesion was not retrieved, so this HPO term is an approximation. | — |
| Strabismus, hypermetropia, cerebral visual impairment | HP:0000486 (Strabismus); HP:0000540 (Hypermetropia); HP:0100704 (Cerebral visual impairment) | 1/8: Vandervore boy | Infancy |
| Inheritance | HP:0000007 (Autosomal recessive inheritance) | — | — |

**Key quotes**
- Horn et al. (abstract excerpt): the siblings "showed cobblestone-like cortical malformation, cerebellar cysts, and white matter abnormalities".
- Horn et al. (abstract excerpt): "Bilateral frontoparietal polymicrogyria of the cobblestone variant, cerebellar microcysts, and abnormalities of the white matter characterize this brain phenotype".

**Quality of life.** No QoL instruments have been applied. The dominant impacts are inferred from the case descriptions:
- severe motor and speech disability and epilepsy in the brain-predominant cases;
- risk of sudden vascular death in cases with connective tissue involvement.

## 4. Genetic / Molecular Information

**Gene.** *COL3A1* (HGNC:2201; Entrez 1281; 2q32.2; OMIM *120180). It encodes the pro-α1(III) chain of homotrimeric type III collagen, GO:0005586 (collagen type III trimer).

**Variant classes**
- Truncating / null: c.479dup p.(Lys161fs); p.(Arg596*); a second nonsense allele in Horn patient 1. Null alleles are degraded by nonsense-mediated decay; Schwarze et al. 2001 (PMID 11577371) showed that COL3A1 premature-termination alleles give degraded mRNA, per the Europe PMC paraphrase.
- Glycine substitution in the triple helix: p.(Gly1284Glu).
- N-terminal missense: p.(Pro49Ala), c.145C>G. It lies in the von Willebrand factor C (VWC) domain of the N-propeptide, which "may mediate binding to GPR56" (OMIM).
  - Patient fibroblasts showed increased *COL3A1* mRNA but normal protein levels. The authors raised the possibility of tissue-specific effects (Vandervore 2017, per OMIM).
  - Horn et al. classified p.Pro49Ala as pathogenic or likely pathogenic under ACMG criteria, without functional studies.
  - A 2023 report notes that homozygous c.145C>G has been found in at least four patients and that evidence for its pathogenicity is still being evaluated ([Frontiers Genet 2023](https://www.frontiersin.org/journals/genetics/articles/10.3389/fgene.2023.1246712/full)).

**ClinVar.** c.479dup is recorded against this condition (RCV000022485). Allele frequencies in gnomAD were not retrieved.

**Origin and mechanism**
- All variants are germline.
- The mechanism is loss of function in the biallelic state: absent collagen III with null/null genotypes, or presumed loss of GPR56-binding function with p.Pro49Ala.

**Genotype–phenotype pattern (inferred from ~8 cases, not proven).**
- Null or glycine alleles → connective tissue and vascular disease (VEDS) features, with or without polymicrogyria.
- Homozygous p.Pro49Ala → brain-predominant disease without significant connective tissue findings.

**Modifier genes, epigenetics, chromosomal abnormalities:** none reported. *ADGRG1* (HGNC:4512; 16q21) is the receptor partner, not a modifier.

## 5. Environmental Information

There are no known environmental, lifestyle or infectious contributors. This is not applicable, beyond general avoidance of vascular stressors extrapolated from VEDS (see §12).

## 6. Mechanism / Pathophysiology

**Causal chain**
1. Biallelic *COL3A1* loss-of-function variants **lead to** absent or functionally deficient type III collagen in the extracellular matrix (shown for the null allele, PMID 19455184).
2. **Branch A (brain).**
   - 2A. Loss of collagen III, the ligand of the adhesion GPCR GPR56/ADGRG1 (Luo et al. 2011 PNAS, PMID 21768377), **results in** failure of GPR56 signalling in migrating neurons at the pial surface. Collagen III normally inhibits neural migration via GPR56 (in vitro, PMID 21768377).
   - 3A. This **leads to** breakdown of the pial basement membrane, radial glial endfoot detachment and neuronal overmigration from embryonic day 11.5 (mouse, PMID 22235340).
   - 4A. That **results in** marginal-zone heterotopia and a cobblestone-like / polymicrogyric cortex, with white matter and cerebellar cyst abnormalities. The cerebellar and white-matter links are inferred by analogy with GPR56 disease.
   - 5A. The clinical result is developmental delay, ID and seizures.
   - Quote, Jeong et al. 2012 (abstract excerpt): "We observed a cobblestone-like cortical malformation, with BM breakdown and marginal zone heterotopias in Col3a1⁻/⁻ mouse brains."
   - Quote, Vandervore et al. 2017 (abstract excerpt): "Type III procollagen, the chains of which are encoded by COL3A1, is the ligand of the G protein-coupled receptor 56 (GPR56)".
3. **Branch B (connective tissue).**
   - 2B. Loss of collagen III **impairs** collagen I fibrillogenesis (Liu et al. 1997, PMID 9050868, per paraphrase: "Type III collagen is crucial for collagen I fibrillogenesis and for normal cardiovascular development" [title]).
   - 3B. This **leads to** mechanically weak walls of arteries, hollow viscera and skin.
   - 4B. That **results in** arterial dissection or aneurysmal rupture, bowel complications, easy bruising and thin skin. Col3a1-null mice die mostly from major vessel rupture (PMID 9050868).
   - Branch B appears only with null/glycine genotypes (inferred).

**Checklist terms**

| Category | Terms |
|---|---|
| Processes | GO:0030199 (collagen fibril organization); GO:0071711 (basement membrane organization); GO:0021987 (cerebral cortex development); GO:0001764 (neuron migration); GO:0021799 (cerebral cortex radially oriented cell migration); GO:0001664 (G protein-coupled receptor binding); GO:0005201 (extracellular matrix structural constituent) |
| Cell types | CL:0000681 (radial glial cell); CL:0010012 (cerebral cortex neuron); CL:0000708 (leptomeningeal cell), the meningeal source of the pial ECM (meningeal source inferred); CL:0000057 (fibroblast); CL:0000359 (vascular associated smooth muscle cell) |

Metabolic, immune, epigenetic, omics, single-cell and CRISPR data have not been reported for this disorder.

## 7. Anatomical Structures Affected

| Level | Structures |
|---|---|
| Primary, brain | UBERON:0000956 (cerebral cortex), predominantly UBERON:0016525 (frontal lobe) and UBERON:0001872 (parietal lobe), bilateral; UBERON:0002361 (pia mater); UBERON:0002437 (cerebral hemisphere white matter); UBERON:0002037 (cerebellum); UBERON:0000988 (pons); UBERON:0002336 (corpus callosum) |
| Connective tissue / vascular | UBERON:0001637 (artery); UBERON:0000947 (aorta); UBERON:0002097 (skin of body); UBERON:0002108 (small intestine); UBERON:0000982 (skeletal joint) |
| Subcellular | GO:0031012 (extracellular matrix); GO:0005604 (basement membrane); GO:0005788 (endoplasmic reticulum lumen), the site of procollagen assembly |
| Lateralization | Bilateral, generally symmetric frontoparietal involvement |

## 8. Temporal Development

- **Brain malformation:** congenital, prenatal in origin, and non-progressive.
- **Neurodevelopmental signs:** appear in infancy.
- **Seizures:** start between 2 and 5 years.
- **Vascular and connective tissue events:** episodic and catastrophic. Reported examples are intracranial hemorrhage at 22 months, EDS skin features by age 10, aortic and arterial dissection causing death at 15, and death from bowel complications in childhood or adolescence.
- **Remission:** none.
- **Critical window:** cortical development, from embryonic day 11.5 onward in mouse (PMID 22235340).

## 9. Inheritance and Population

- **Inheritance:** autosomal recessive (HP:0000007). Heterozygous parents are usually unaffected, but some carry a VEDS risk (§2).
- **Penetrance:** the brain phenotype appears complete in imaged biallelic individuals. Vandervore: "associated with cobblestone-like malformation in all three families reported to date" (abstract excerpt).
- **Expressivity:** highly variable, even within a sibship. In the Jørgensen family, one sibling had fatal dissection and the other had polymicrogyria with normal cognition.
- **Founder effect:** possible for p.Pro49Ala in Chechnya/Ingushetia (two families; inferred).
- **Prevalence:** unknown and ultra-rare, with about 8 published patients. No sex bias is evident (5 female, 3 male, approximately).
- **Carrier frequency, anticipation, mosaicism:** not reported.

## 10. Diagnostics

- **Imaging:** brain MRI, NCIT:C16809 (Magnetic Resonance Imaging). Findings are bilateral frontoparietal cobblestone-like polymicrogyria, white-matter signal change, cerebellar microcysts, and vermian or pontine hypoplasia.
  - Vascular imaging is warranted in patients with null or glycine genotypes. This recommendation is extrapolated from VEDS, not from a guideline specific to this disorder.
- **Genetic testing:** exome or genome sequencing, or panels for malformations of cortical development. *COL3A1* is on the Genomics England PanelApp "Malformations of cortical development" panel as AR ([PanelApp](https://panelapp.genomicsengland.co.uk/panels/96/gene/COL3A1)). Single-gene *COL3A1* testing applies when VEDS is suspected.
- **Functional testing:** collagen III protein and mRNA studies in fibroblast culture. These showed absent collagen III with the null allele and normal protein with p.Pro49Ala, so normal protein does not exclude the diagnosis.
- **Other modalities:** CMA, karyotype, FISH, mtDNA, repeat testing and omics are not relevant.
- **Differential diagnosis:**
  - *ADGRG1*-related bilateral frontoparietal polymicrogyria: nearly identical imaging (e.g. [PMC8430206](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC8430206/); PMID 37259271).
  - α-dystroglycanopathies (cobblestone lissencephaly), which usually have muscle and eye involvement.
  - *COL4A1* and *COL4A2* disorders ([PMC12779229](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC12779229/)).
  - Heterozygous VEDS.
- **Screening:** no newborn screening. Cascade carrier testing is possible.
- **Diagnostic criteria:** no formal criteria exist.

## 11. Outcome / Prognosis

- Of about 8 patients, 2 died: one at 15 years from arterial dissection, and one in childhood or adolescence from small-bowel complications after presenting at 11 years. One survived an intracranial hemorrhage at 22 months.
- Horn et al. conclude that biallelic variants have "a significantly worse outcome than heterozygous variants" (abstract excerpt, as reported in search).
- In brain-predominant cases, the prognosis is driven by severe neurodevelopmental disability and epilepsy.
- **Prognostic factor (inferred):** a null or glycine genotype predicts vascular risk.
- Survival statistics, QoL data and prognostic biomarkers are not available.

## 12. Treatment

No therapy specific to this disorder exists, and no trials have been run in biallelic patients. Management is supportive.

| Area | Approach |
|---|---|
| Seizures | NCIT:C264 (Anticonvulsant Agent). Regimens are not reported. |
| Developmental disability | NCIT:C15302 (Physical Therapy); occupational and speech therapy |
| Vascular protection (extrapolated from heterozygous VEDS) | NCIT:C79558 (Celiprolol), CHEBI:748072 (celiprolol), a β1-antagonist with partial β2-agonist activity. In the BBEST randomized open blinded-endpoint trial (Ong et al., Lancet 2010;376:1476-84, doi:10.1016/S0140-6736(10)60960-9; NCT00190411): "The primary endpoints were reached by five (20%) in the celiprolol group and by 14 (50%) controls (HR 0.36; 95% CI 0.15-0.88)". The trial stopped early for benefit; the main adverse effect was fatigue. The PMID was not retrieved. This is unproven in PMGEDSV. |
| Surgery | Vascular or bowel surgery as needed, with VEDS-type precautions for tissue fragility (extrapolated) |
| Advanced therapies | No gene, RNA or cell therapies exist |
| Counseling | NCIT:C15240 (Genetic Counseling) |

## 13. Prevention

- **Primary prevention:** genetic counseling for carrier couples, with a 25% recurrence risk. Prenatal diagnosis or preimplantation testing is available once the familial variants are known (no NCIT term was found).
- **Secondary and tertiary prevention:** vascular surveillance and avoidance of trauma and contact sports in genotypes at risk, extrapolated from VEDS. Carrier relatives with null or glycine alleles should be evaluated for VEDS.
- **Not applicable:** vaccines and public-health measures.

## 14. Other Species / Natural Disease

- No naturally occurring animal equivalent was found (OMIA was not queried successfully).
- The orthologue is mouse *Col3a1* in NCBITaxon:10090; the human gene is Entrez 1281 in NCBITaxon:9606. The mouse gene ID was not retrieved.
- The collagen III–GPR56 axis in cortical lamination is conserved between mouse and human (PMIDs 21768377, 28258187).
- Zoonotic potential: none.

## 15. Model Organisms

- ***Col3a1*⁻/⁻ knockout mouse.** Liu et al. 1997, PMID 9050868; brain phenotype in Jeong et al. 2012, PMID 22235340, and Luo et al. 2011, PMID 21768377.
  - It recapitulates the cortical phenotype: cobblestone-like malformation, pial basement-membrane breakdown, neuronal overmigration, radial glial detachment and marginal-zone heterotopia from embryonic day 11.5.
  - It also recapitulates the vascular phenotype: most mice die early from rupture of major vessels.
- **Limitations.** The model is null only, so it does not model the p.Pro49Ala brain-restricted genotype. Early lethality limits study of the postnatal epilepsy and cognition phenotype. No cerebellar-cyst data were retrieved.
- **Complementary model:** *Gpr56*/*Adgrg1* knockout mice, which phenocopy the cortical defect (PMID 21768377).
- **Other systems:** zebrafish, iPSC or organoid models specific to this disorder were not found.
- **Resource:** MGI/IMSR for *Col3a1* alleles; accession IDs were not retrieved.

---

### Sources
- [OMIM #618343 (mirror)](https://git.lsit.ucsb.edu/publicdata/nih-gov/raw/branch/main/www.ncbi.nlm.nih.gov/omim/618343)
- [OMIM *120180](https://omim.org/entry/120180)
- [MedGen 1675672](https://ncbi.nlm.nih.gov/medgen/1675672)
- [GTR C5193040](https://https.ncbi.nlm.nih.gov/gtr/conditions/C5193040)
- [KEGG H00271](https://www.kegg.jp/entry/H00271)
- [LOVD disease 05953](https://databases.lovd.nl/shared/diseases/05953)
- [PanelApp COL3A1](https://panelapp.genomicsengland.co.uk/panels/96/gene/COL3A1)
- [ClinVar RCV000022485](https://www.ncbi.nlm.nih.gov/clinvar/RCV000022485/)
- [PubMed 28742248 (Horn 2017)](https://www.pubmed.gov/28742248/); [Wiley](https://onlinelibrary.wiley.com/doi/abs/10.1002/ajmg.a.38345)
- [JMG 54:432 (Vandervore 2017, PMID 28258187)](https://jmg.bmj.com/content/54/6/432.info); [Semantic Scholar](https://www.semanticscholar.org/paper/Bi-allelic-variants-in-COL3A1-encoding-the-ligand-Vandervore-Stouffs/0722a88ad3975ae6b900ddc868d2163847303f7a)
- [PubMed 22235340 (Jeong 2012)](https://pubmed.ncbi.nlm.nih.gov/22235340/)
- [Frontiers Genet 2023](https://www.frontiersin.org/journals/genetics/articles/10.3389/fgene.2023.1246712/full)
- [PMC8430206 (ADGRG1 PMG)](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC8430206/)
- [PMC12779229 (COL4A2)](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC12779229/)
- [ClinicalTrials.gov NCT00190411](https://clinicaltrials.gov/study/NCT00190411)
- [NEJM CardioExchange on celiprolol](https://blogs.nejm.org/cardioexchange/2010/09/08/new-therapy-for-a-rare-syndrome)
- Europe PMC REST records for PMIDs 19455184, 25205403, 21768377, 9050868, 11577371 and 37259271
- EBI OLS4 and HGNC REST for ontology identifiers

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 14 |
| Resolved | 14 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| References weighed for topical relevance | 14 |
| On topic | 12 |
| Off topic | 0 |

All extracted references resolved successfully.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 70 |
| Resolved | 37 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 32 |
| Not in the configured ontologies | 1 |
| Terms whose name was checked | 8 |
| Terms named correctly | 8 |
| Terms named as a **different** term | 0 |

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `HP:0000007` - called "Autosomal recessive inheritance", "Inheritance:** autosomal recessive"

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `ORPHA:636941` (1 mention)

### Terms the ontology service could not be reached for

30 term(s) could not be checked because the ontology service was unreachable (a timeout, 5xx, 408 or 429), not because anything looks wrong with them. Re-run when the service is reachable -- the label cache resumes, so only the unresolved terms are retried:

- `MONDO:0017314` (1 mention)
- `HP:0007260` (1 mention)
- `HP:0002350` (1 mention)
- `HP:0002500` (1 mention)
- `HP:0012110` (1 mention)
- `HP:0001249` (1 mention)
- `HP:0031936` (1 mention)
- `HP:0002170` (1 mention)
- `HP:0002647` (1 mention)
- `HP:0001075` (1 mention)
- `HP:0001382` (1 mention)
- `HP:0000007` (2 mentions)
- `GO:0005586` (1 mention)
- `GO:0071711` (1 mention)
- `GO:0021987` (1 mention)
- `GO:0001664` (1 mention)
- `CL:0000681` (1 mention)
- `CL:0010012` (1 mention)
- `CL:0000708` (1 mention)
- `CL:0000359` (1 mention)
- `UBERON:0000956` (1 mention)
- `UBERON:0001637` (1 mention)
- `UBERON:0000947` (1 mention)
- `UBERON:0000982` (1 mention)
- `GO:0031012` (1 mention)
- `GO:0005604` (1 mention)
- `GO:0005788` (1 mention)
- `NCIT:C15240` (1 mention)
- `NCBITaxon:10090` (1 mention)
- `NCBITaxon:9606` (1 mention)

### Terms whose obsolescence could not be checked

15 term(s) resolved, so they exist, but the ontology service was unreachable for the deprecation check -- treat their obsolescence as unknown rather than clean, and re-run to confirm:

- `HP:0002126` (1 mention)
- `HP:0001263` (1 mention)
- `HP:0001250` (1 mention)
- `HP:0000963` (1 mention)
- `HP:0000540` (1 mention)
- `HP:0100704` (1 mention)
- `GO:0030199` (1 mention)
- `GO:0005201` (1 mention)
- `UBERON:0001872` (1 mention)
- `UBERON:0002361` (1 mention)
- `UBERON:0002437` (1 mention)
- `UBERON:0002336` (1 mention)
- `UBERON:0002097` (1 mention)
- `UBERON:0002108` (1 mention)
- `NCIT:C16809` (1 mention)

37 of 70 terms resolved to a current term; the rest could not be looked up either way.