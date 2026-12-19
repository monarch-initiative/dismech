---
provider: claude_code
model: claude-haiku-4-5-20251001, claude-opus-5[1m]
cached: false
start_time: '2026-12-07T20:41:58.214585'
end_time: '2026-12-07T20:56:11.497665'
duration_seconds: 853.28
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: TFCP2-Rearranged Rhabdomyosarcoma
  mondo_id: ''
  category: Cancer
  causal_genes: not recorded
  omim_id: not recorded
  synonyms: Rhabdomyosarcoma with TFCP2 rearrangement; FUS::TFCP2 or EWSR1::TFCP2
    rhabdomyosarcoma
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
  web_search_requests: 11
  num_turns: 78
  total_cost_usd: 4.741118
  session_id: 8edf6124-a65b-4aab-854c-c6899ef77ea2
  stop_reason: end_turn
  tool_calls: 77
  retrieval_calls: 77
  assistant_text_blocks: 6
citation_count: 22
reference_validation:
  total_references: 44
  verified: 44
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 3
  quotes_valid: 3
  relevance_assessed: 44
  on_topic: 25
  validator_version: 0.8.0
term_validation:
  total_terms: 54
  verified: 43
  not_found: 0
  obsolete: 0
  unverifiable: 11
  confabulation_rate: 0.0
  labels_checked: 4
  labels_matching: 2
  labels_variant: 2
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** TFCP2-Rearranged Rhabdomyosarcoma
- **MONDO ID:**  (if available)
- **Causal gene(s):** not recorded
- **OMIM:** not recorded
- **Synonyms:** Rhabdomyosarcoma with TFCP2 rearrangement; FUS::TFCP2 or EWSR1::TFCP2 rhabdomyosarcoma
- **Category:** Cancer

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **TFCP2-Rearranged Rhabdomyosarcoma** covering all of the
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

I'll research this systematically. Let me start by loading the search tools.

I'll research this entity thoroughly, starting with parallel searches across the key domains.

Now let me get the foundational papers and the ontology identifiers.

PubMed's web interface is blocking; I'll use the NCBI E-utilities API instead.

Now let me look up the ontology identifiers systematically.

**Interpretation note (read first):** The template left the MONDO ID and causal gene blank. The disease described — rhabdomyosarcoma driven by a **TFCP2** (HGNC:11748) gene rearrangement, in which TFCP2 is fused to a FET-family partner, either **FUS** (HGNC:4010) or **EWSR1** (HGNC:3508) — maps to **MONDO:0100055 (Intraosseous spindle cell rhabdomyosarcoma with TFCP2/NCOA2 rearrangements)** and **NCIT:C178236 (Intraosseous Spindle Cell Rhabdomyosarcoma with TFCP2/NCOA2 Rearrangements)**, both verified in this session via the EBI OLS4 API. Be aware that **both ontology terms are broader than the requested disease**: they lump TFCP2-rearranged RMS together with MEIS1::NCOA2-rearranged intraosseous RMS, which is a biologically and morphologically distinct tumour (Agaram et al., PMID 30720533). Both terms also say "intraosseous," which is now known to be too restrictive — roughly 10–30% of cases arise in soft tissue or skin. **This report covers only the FET::TFCP2-fused subset**, and I flag the ontology mismatch as something the knowledge base should record.

---

# TFCP2-Rearranged Rhabdomyosarcoma: Comprehensive Disease Report

---

## 1. Disease Information

### Overview

TFCP2-rearranged rhabdomyosarcoma is an ultra-rare, highly aggressive soft tissue and bone sarcoma defined by a balanced translocation fusing the N-terminal transactivation domain of a FET-family RNA-binding protein (FUS or EWSR1) to the transcription factor **TFCP2**. It was first recognised as a distinct molecular group in 2018 (Watson et al., *J Pathol* 2018;245(1):29-40, PMID 29431183), in an unbiased fusion/expression survey of 184 small round cell sarcomas, and confirmed the same year in bone by Dashti et al. (*Histopathology* 2018;73(3):514-520, PMID 29758589), who noted that "Rhabdomyosarcomas of bone are extremely rare, with fewer than 10 reported cases."

The tumour has a highly characteristic clinicopathologic signature: it arises predominantly in the **craniofacial bones of adolescents and young adults**, shows a **hybrid spindle-and-epithelioid morphology**, and co-expresses **myogenic markers, cytokeratins, and ALK** — an immunophenotype that is nearly unique among sarcomas and a frequent source of diagnostic error. Its clinical behaviour is exceptionally poor, with median overall survival in the range of **8–24 months** across published series.

A key recent re-framing comes from the largest multi-omic study, Schöpf et al. (*Nat Commun* 2024;15:51, PMID 38168093, DOI 10.1038/s41467-023-44360-2), whose DNA methylation profiling found that "TFCP2 cases were more closely related to undifferentiated sarcomas than other RMS subgroups," leading them to conclude that "FUS/EWSR1-TFCP2 sarcoma is a distinct disease that may originate from a different cell of origin than other RMS subtypes." The classification of this tumour as a true rhabdomyosarcoma is therefore under active debate.

### Key Identifiers

| Resource | Identifier | Notes |
|---|---|---|
| MONDO | **MONDO:0100055** — "Intraosseous spindle cell rhabdomyosarcoma with TFCP2/NCOA2 rearrangements" | Verified via OLS4. Definition: *"Intraosseous spindle cell rhabdomyosarcoma characterized by the fusion of the EWSR1 or FUS gene with the TFCP2 gene, or the MEIS1 gene with the NCOA2 gene."* Broader than this disease (see note above). |
| NCIT | **NCIT:C178236** — "Intraosseous Spindle Cell Rhabdomyosarcoma with TFCP2/NCOA2 Rearrangements" | Verified via OLS4; 1:1 with the MONDO term. |
| NCIT (parent) | **NCIT:C121654** (Spindle Cell/Sclerosing Rhabdomyosarcoma); **NCIT:C6519** (Spindle Cell Rhabdomyosarcoma) | Verified via OLS4. |
| MONDO (parent) | **MONDO:0005212** (rhabdomyosarcoma) | Verified via OLS4. |
| HPO | **HP:0002859** (Rhabdomyosarcoma); **HP:0030448** (Soft tissue sarcoma); **HP:0030792** (Jaw neoplasm) | Verified via OLS4. **No HPO term exists for this specific molecular subtype.** |
| ICD-O-3 | **8912/3** (spindle cell rhabdomyosarcoma) | Per a Pathology Outlines summary retrieved via search; I could not fetch the source page directly (HTTP 429), so treat as moderate-confidence. No dedicated ICD-O code exists for the TFCP2 subtype. |
| ICD-11 | **2B55.Z** (rhabdomyosarcoma, unspecified primary site) + **XH7NM2** (spindle cell rhabdomyosarcoma) | Same provenance caveat as above. |
| OMIM | **No OMIM phenotype entry.** TFCP2 gene entry exists but the OMIM server returned HTTP 403 in this session, so I did not verify the MIM number. | Not retrievable this session. |
| Orphanet | **Not retrieved** — orpha.net returned a bot-protection interstitial. | Gap. |
| MeSH | **Not retrieved** — no dedicated MeSH descriptor identified. | Gap. |

### Synonyms and Alternative Names

Terms in active use in the literature retrieved this session:
- Rhabdomyosarcoma with TFCP2 rearrangement
- FUS::TFCP2 / EWSR1::TFCP2 rhabdomyosarcoma; FET::TFCP2-rearranged sarcoma
- Epithelioid and spindle cell rhabdomyosarcoma with TFCP2 fusion (Chrisinger et al., *Virchows Arch* 2020;477(5):725-732, PMID 32556562; Li et al., PMID 36998041)
- Intraosseous spindle cell rhabdomyosarcoma with TFCP2 rearrangement
- TFCP2 fusion-positive rhabdomyosarcoma (Ginn et al., *Cancers* 2025;17(9):1441, PMID 40361368)
- FUS/EWSR1-TFCP2 sarcoma (Schöpf et al. 2024's preferred term, deliberately dropping "rhabdomyosarcoma")

### Information Provenance

All information in this report derives from **aggregated disease-level resources**: peer-reviewed case series, case reports, and literature meta-analyses. There is **no registry, no EHR-derived cohort, and no prospective clinical trial dataset** for this entity. The evidence base is dominated by retrospective pathology case series from tertiary referral centres, which carries substantial ascertainment bias toward diagnostically difficult and aggressive cases. The largest aggregations are Ginn et al. 2025 (53 pooled literature cases, PMID 40361368), Schöpf et al. 2024 (12 deeply profiled patients, PMID 38168093), and Mao et al. (*Virchows Arch* 2026, PMID 42678417; 25 single-centre cases).

---

## 2. Etiology

### Disease Causal Factors

The disease is caused by a **somatic chromosomal translocation** generating an in-frame fusion oncogene. This is the sole known initiating event; it is **neither inherited nor environmentally triggered** on current evidence.

Two reciprocal fusions account for essentially all cases:

| Fusion | Frequency (53 pooled cases, Ginn et al. 2025, PMID 40361368) | Partner loci |
|---|---|---|
| **FUS::TFCP2** | 63.0% | FUS 16p11.2 → TFCP2 12q13.12-q13.13 |
| **EWSR1::TFCP2** | 37.0% | EWSR1 22q12.2 → TFCP2 12q13.12-q13.13 |

Chromosomal locations verified via NCBI Gene (TFCP2 = Gene ID 7024, 12q13.12-q13.13; FUS = 2521, 16p11.2; EWSR1 = 2130, 22q12.2).

Typical breakpoints are **FUS exon 6 → TFCP2 exon 2** and **EWSR1 exon 5 → TFCP2 exon 2** (Bradová et al., *Histopathology* 2024;84(5):776-793, PMID 38114270, which reports "Two FUSex6::TFCP2ex2 fusions"). At the protein level, Schöpf et al. 2024 define the products precisely: FUS-TFCP2 joins "the first 254 N-terminal amino acids of FUS" to "all 460 amino acids of TFCP2," and EWSR1-TFCP2 joins "the first 138 N-terminal amino acids of EWSR1" to the full TFCP2 protein. Critically, **the entire TFCP2 coding sequence — including its complete DNA-binding domain — is retained**, while the partner contributes a strong, constitutively active transactivation domain.

### Risk Factors

**Genetic risk factors.** None identified. There are **no known germline susceptibility variants, susceptibility loci, or modifier genes** for this entity. A targeted search found no reported association between TFCP2-rearranged RMS and Li-Fraumeni syndrome, neurofibromatosis type 1, or any other cancer predisposition syndrome. For context, germline cancer predisposition variants occur in roughly 7.3% of unselected paediatric RMS (Children's Oncology Group data, retrieved via search summary only), but no case of TFCP2-rearranged RMS in this session's literature was linked to a germline predisposition. **This is an evidence gap rather than a demonstrated negative** — systematic germline sequencing of a TFCP2-rearranged cohort has not been published.

**Environmental risk factors.** None identified. No toxin, radiation, occupational, or lifestyle exposure has been associated with this entity in any retrieved source.

**Demographic risk factors (descriptive, not causal):**
- **Age:** strongly enriched in adolescents and young adults. Median age 30 years across 53 pooled cases (range includes a 7-year-old and an 86-year-old) (Ginn et al. 2025; Bradová et al. 2024 reports mean 34, median 29.5, range 7–86).
- **Sex:** a slight female excess — 56.6% female in the 53-case pooled literature series (Ginn et al. 2025). This is **not consistent across series**: Dehner et al. (*Mod Pathol* 2023;36(10):100271, PMID 37422156) found 13 women vs 6 men among bone tumours but 4 men vs 2 women among soft tissue tumours; Xu et al. (*Histopathology* 2021;79(3):347-357, PMID 33382123) found equal distribution; Agarwal et al. (*Cureus* 2025, PMID 41497928) reported 4/4 male. The sex skew should be treated as weak and possibly artefactual.
- **Family history:** no reported familial clustering.

### Protective Factors

**None known.** No genetic or environmental protective factor has been described. This is expected for a disease driven by a single sporadic somatic translocation.

### Gene-Environment Interactions

**None described.** No data exist in CTD, PheGenI, or the primary literature retrieved.

### A Note on Stepwise Sarcomagenesis

One etiologically significant observation deserves emphasis. Schöpf et al. 2024 documented **two patients in whom the FUS-TFCP2 fusion was present in a histologically benign precursor lesion that later transformed**. In patient TFCP2-HD-5, the initial lesion showed "bland, isomorphic spindle cells...no mitotic figures detected in 10 high power fields," but the recurrence 32 months later showed "markedly increased cellularity...23 mitoses detected in 10 high power fields." In TFCP2-HD-4, a lesion with "low cellularity...minimal to low nuclear atypia, no mitotic figures" progressed to one with "markedly increased cellularity...and 72 mitotic figures in 10 high power fields." The authors conclude this indicates **"stepwise sarcomagenesis"** — i.e., the fusion alone is insufficient for full malignancy, and secondary events (most plausibly CDKN2A/MTAP co-deletion and ALK/TERT activation) are required. This also explains the striking clinical observation that **three of four Indian patients were initially misdiagnosed as benign lesions** (fibrous dysplasia, ossifying fibroma, fibroblastic neoplasm) (Agarwal et al. 2025, PMID 41497928).

---

## 3. Phenotypes

Because this is a localised solid tumour rather than a systemic genetic syndrome, "phenotypes" are tumour-site symptoms, imaging/pathology signs, and metastatic manifestations. HPO coverage is poor for this entity; I have suggested the closest verified terms and flagged where no suitable term exists.

### Primary tumour manifestations

| Phenotype | Type | HPO term | Frequency | Onset / severity / course | Evidence |
|---|---|---|---|---|---|
| **Jaw / craniofacial bone mass** | Clinical sign | **HP:0030792** (Jaw neoplasm) | 69.8% of 53 pooled cases arise in craniofacial bones; mandible and maxilla are the commonest single sites | Adolescent/young-adult onset; subacute, progressive over 2–8 months | Ginn et al. 2025 (PMID 40361368); Mao et al. 2026 (PMID 42678417); Agarwal et al. 2025 (PMID 41497928) |
| **Bone pain** | Symptom | **HP:0002653** (Bone pain) | Common; the presenting complaint in several reported cases ("thigh pain," "pain in right lower extremity with inability to stand or walk") | Progressive; moderate to severe | Agarwal et al. 2025 (PMID 41497928); Xu W et al., *Front Oncol* 2026 (PMID 43115161) |
| **Localised swelling / palatal or facial swelling** | Clinical sign | *No precise HPO term verified* | Common presenting sign ("jaw sensitivity, palatal swelling") | Progressive | Agarwal et al. 2025 (PMID 41497928) |
| **Soft tissue sarcoma (extraosseous presentation)** | Clinical sign | **HP:0030448** (Soft tissue sarcoma) | 11.3% of 53 pooled cases; sites include trapezius, paraspinal soft tissue, abdominal wall, bladder, epididymis, cheek, neck | Same age distribution as osseous cases | Ginn et al. 2025 (PMID 40361368); Mao et al. 2026 (PMID 42678417) |
| **Cutaneous nodule / plaque** | Clinical sign | **HP:0008069** (Neoplasm of the skin) | An increasingly recognised minority presentation; a dedicated four-case series exists | Variable grade; two of four Machado cases were indolent and disease-free, two aggressive | Machado et al., *Virchows Arch* 2025 (PMID 39692858); Tsuji et al. (PMID 40568835); Shiraishi et al. (PMID 40898013) |
| **Pathologic fracture / bone destruction** | Clinical sign, imaging | **HP:0002756** (Pathologic fracture) | Osteolytic destruction is near-universal on imaging; frank fracture frequency not quantified in retrieved sources | Progressive, severe | Xu W et al. 2026 (PMID 43115161) |

### Metastatic and regional manifestations

| Phenotype | Type | HPO term | Frequency | Evidence |
|---|---|---|---|---|
| **Lymph node metastasis** | Clinical sign | **HP:0002716** (Lymphadenopathy); **HP:0025289** (Cervical lymphadenopathy) | **50%** of the MD Anderson cohort (5/10) — described by the authors as "unusually common for sarcoma." 3/11 in Xu et al. 2021 had regional spread | Ginn et al. 2025 (PMID 40361368); Xu et al. 2021 (PMID 33382123) |
| **Pulmonary metastasis** | Clinical sign | *No precise HPO term verified* | The commonest distant site; bilateral lung involvement typical | Ginn et al. 2025; Bradová et al. 2024 ("rapid clinical course with frequent bone and lung metastases") |
| **Distant metastasis overall** | Clinical course | *N/A* | **40%** (4/10) metastatic at diagnosis in the MD Anderson cohort; **8/17 (47%)** developed distant metastases in Dehner et al., at a median of **1 month** from diagnosis; 6/11 initially localised patients in Schöpf et al. developed distant metastases | Ginn et al. 2025; Dehner et al. 2023 (PMID 37422156); Schöpf et al. 2024 (PMID 38168093) |
| **Brain / CNS invasion** | Clinical sign | *N/A* | Reported; one patient had local recurrence with brain invasion | Ginn et al. 2025 (Patient 1) |
| **Liver and bone metastasis** | Clinical sign | *N/A* | Reported in de novo metastatic cases | Ginn et al. 2025 (Patient 3) |

### Laboratory and pathology abnormalities

There are **no characteristic serum laboratory abnormalities**. The "laboratory" phenotype is entirely histopathologic and molecular:

- **Hybrid spindle-and-epithelioid morphology** with vesicular nuclei — Le Loarer et al. (*Mod Pathol* 2020;33(3):404-419, PMID 31383960) describe a "mixed spindle cell and epithelioid pattern with frequent vesicular nuclei"; Agaram et al. 2019 (PMID 30720533) describe "a hybrid spindle and epithelioid phenotype, with more abundant eosinophilic cytoplasm and mild nuclear pleomorphism."
- **High mitotic rate** — 5/10 cases with ≥10 mitoses per 10 HPF; one case with Ki-67 >80% (Ginn et al. 2025).
- **Triple-positive immunophenotype** (myogenic + keratin + ALK) — see Section 10.

### Quality of Life Impact

**No formal QoL data exist for this entity.** No EQ-5D, SF-36, PROMIS, or disease-specific instrument has been applied in any retrieved publication. Inferentially, the burden is severe: craniofacial location means that curative surgery requires maxillectomy or mandibulectomy with major functional and cosmetic consequences (maxillectomy was performed in Ginn Patient 5; mandibulectomy in Agarwal Case 1), and the short median survival of 8–24 months means most patients spend a substantial fraction of remaining life on ineffective therapy. Ginn et al. note two patients with "poor tolerance" of VAC and actinomycin D. **This section is a genuine evidence gap and should be flagged as such in the knowledge base.**

---

## 4. Genetic / Molecular Information

### Causal Gene and Fusion Partners

| Gene | HGNC | NCBI Gene | Locus | Role |
|---|---|---|---|---|
| **TFCP2** | **HGNC:11748** | 7024 | 12q13.12-q13.13 | 3′ fusion partner; contributes the complete DNA-binding domain |
| **FUS** | **HGNC:4010** | 2521 | 16p11.2 | 5′ partner (63% of cases); contributes transactivation domain + part of RGG1 |
| **EWSR1** | **HGNC:3508** | 2130 | 22q12.2 | 5′ partner (37% of cases); contributes part of transactivation domain |

All HGNC IDs verified via the HGNC REST API; loci verified via NCBI Gene eSummary.

**Normal TFCP2 biology** (UniProt Q12800, retrieved this session): TFCP2 encodes "Alpha-globin transcription factor CP2," also known as **transcription factor LSF** (Late SV40 Factor) and **LBP-1c**. Its annotated function is to bind "a variety of cellular and viral promoters including fibrinogen, alpha-globin, SV40 and HIV-1 promoters." It is a nuclear protein with a **Grh/CP2 DNA-binding domain spanning residues 61–300** and a DNA-binding region at residues 133–395, and it is ubiquitously expressed across brain, ovary, kidney, thymus, spleen, liver, adrenal, heart, and lung. UniProt lists **no disease annotation** for TFCP2. Separately, TFCP2/LSF is an established oncogene in hepatocellular carcinoma, overexpressed in ~90% of HCC and druggable with Factor Quinolinone Inhibitors (FQI1) — relevant as a potential therapeutic avenue (retrieved via search; primary sources include PMC3365805, PMC9200292).

### Secondary Pathogenic Alterations

These are the alterations that cooperate with the fusion; all are **somatic**.

| Alteration | Gene / HGNC | Frequency | Type | Functional consequence | Evidence |
|---|---|---|---|---|---|
| **ALK overexpression** | ALK / **HGNC:427** | ~100% ("outlier ALK expression" in **all** tumours) | Transcriptional upregulation | Gain of function | Schöpf et al. 2024 (PMID 38168093) |
| **ALK intragenic deletion** | ALK | 5/12 (42%) in Schöpf; "an intragenic ALK deletion was seen in 43% of cases" in Xu et al. | Structural (intragenic deletion) | GOF — produces short transcripts ALK-ST1/-ST2/-ST3/-ST4; three retain transmembrane + kinase domains | Schöpf et al. 2024; Xu et al. 2021 (PMID 33382123) |
| **Alternative ALK promoter usage** | ALK | 8/12 tumours | Aberrant splicing / novel upstream exons (-3, -2, -1) | GOF | Schöpf et al. 2024 |
| **ALK cluster amplification** | ALK | Reported in 2 of 4 aggressive cutaneous cases; "a previously unreported finding" | Amplification | GOF | Machado et al. 2025 (PMID 39692858) |
| **CDKN2A deletion** | CDKN2A / **HGNC:1787** | **75% (9/12)** in Schöpf; "recurrent CDKN2A deletions" on array-CGH in Le Loarer | Homozygous deletion | Loss of function → loss of p16INK4a/p14ARF checkpoint control | Schöpf et al. 2024; Le Loarer et al. 2020 (PMID 31383960) |
| **MTAP co-deletion** | MTAP / **HGNC:7413** | Always co-deleted with CDKN2A (adjacent at 9p21.3) | Homozygous deletion | LOF → MTA accumulation → PRMT5 hypomorphism (druggable) | Schöpf et al. 2024; Bergsma et al., *Mol Cancer Ther* 2025 (PMID 40621788) |
| **TERT Δex1-2 expression** | TERT / **HGNC:11730** | Extreme expression in **all** TFCP2-rearranged cases | Alternative transcript | Encodes a 584-aa protein with RT domain but lacking "main part of the RNA-binding domain" | Schöpf et al. 2024 |
| **MDM2 amplification** | MDM2 / **HGNC:6973** | Rare; one reported case (FISH mean ratio 3.44) | Amplification | GOF → p53 degradation | Xu W et al., *Front Oncol* 2026 (PMID 43115161) |
| **CCND2 upregulation** | *Not verified* | "Five tumors among top 10% expressers" | Overexpression | GOF | Schöpf et al. 2024 |
| **RTK / cell-cycle pathway amplifications** | Various | ~40% of 25 cases | Amplification | GOF | Mao et al. 2026 (PMID 42678417) |
| **PI3K/AKT pathway alterations** | *Not individually specified* | Identified by WGS of matched tumour + PDX | Various | GOF; druggable with dactolisib | Bergsma et al. 2025 (PMID 40621788) |

**TP53** was not highlighted as a recurrent alteration in Schöpf et al. 2024 — a notable distinction from pleomorphic RMS.

### Variant Classification and Allele Frequency

ACMG/AMP variant classification is **not applicable** here. The driving lesion is a somatic structural rearrangement, not a sequence variant; ACMG/AMP criteria apply to germline variants. The correct framework is the **AMP/ASCO/CAP somatic variant tier system**, under which FET::TFCP2 fusions are diagnostic (Tier I) biomarkers and ALK alterations are potential Tier II therapeutic biomarkers. Population allele frequency (gnomAD, 1000 Genomes) is **not applicable** — these are somatic events absent from the germline. COSMIC/ICGC/TCGA do not contain a meaningful TFCP2-RMS cohort because the entity postdates and is far rarer than those projects' sarcoma collections.

### Modifier Genes

No formal modifier genes are established. Bradová et al. 2024 (PMID 38114270) identified as negative prognostic factors "CDKN2A or ALK alterations, the use of standard chemotherapy and age at presentation in the range of 18-24 years" — CDKN2A and ALK status therefore behave as **prognostic modifiers**, though this comes from a small series pooled with a literature review and is not independently validated.

### Epigenetic Information

DNA methylation profiling is the most informative epigenetic dataset. Schöpf et al. 2024 showed that FUS/EWSR1-TFCP2 tumours form **two distinct methylation clusters (TFCP2_1 and TFCP2_2)**, and crucially that "TFCP2 cases were more closely related to undifferentiated sarcomas than other RMS subgroups." The specific molecular features distinguishing TFCP2_1 from TFCP2_2 were not elaborated in the paper. Mao et al. 2026 similarly report that their findings "expand the morphologic, immunophenotypic and epigenetic spectrum" of these tumours. No histone-modification or chromatin-accessibility dataset specific to this entity was retrieved; ENCODE and Roadmap Epigenomics contain no TFCP2-RMS samples.

### Chromosomal Abnormalities

Beyond the defining t(12;16) or t(12;22) translocation, these tumours are **genomically unstable — which is highly unusual for a fusion-driven sarcoma**. Schöpf et al. 2024 state: "Unusual for fusion-driven sarcomas, whole-exome sequencing revealed highly rearranged genomes," including **chromothripsis in two of twelve tumours**. Homologous recombination deficiency scores (HRD-LOH, HRD-LST, HRD-TAI) exceeded threshold in **6 of 12 tumours** — "At least one of these values was exceeded in six of the 12 FUS/EWSR1-TFCP2 tumors."

FISH with a TFCP2 break-apart probe was positive in all tested cases (n=8) in Le Loarer et al. 2020, establishing FISH as a valid diagnostic method.

---

## 5. Environmental Information

**Environmental factors:** None identified. No toxin, radiation, pollution, or occupational exposure has been linked to this entity in any retrieved source. No entries were found in CTD or TOXNET for this disease.

**Lifestyle factors:** None identified. No association with smoking, diet, exercise, or alcohol has been reported.

**Infectious agents:** Not applicable. No infectious etiology has been proposed or investigated. (Of tangential interest only: normal TFCP2/LSF binds the HIV-1 LTR promoter per UniProt Q12800, but this has no established relationship to sarcomagenesis.)

This section is essentially **negative by absence of investigation** rather than by demonstrated absence of effect. Given the extreme rarity (<1% of RMS), no epidemiologic study with power to detect environmental risk factors has been or realistically could be conducted.

---

## 6. Mechanism / Pathophysiology

### Causal chain: initiating lesion → clinical manifestation

The following sequence is assembled primarily from Schöpf et al. 2024 (PMID 38168093), the only study with substantial functional data. Steps are labelled **[demonstrated]** or **[inferred]**.

1. **A somatic translocation — t(16;12) or t(22;12) — fuses FUS exon 6 or EWSR1 exon 5 to TFCP2 exon 2 in a mesenchymal progenitor cell, which *results in* an in-frame chimeric transcription factor combining a FET transactivation domain with the complete TFCP2 DNA-binding domain.** [demonstrated — fusion architecture mapped at protein level]

2. **The chimeric protein localises to the nucleus and binds TFCP2 consensus motifs genome-wide, which *leads to* constitutive, high-amplitude transactivation of TFCP2 target loci** — the FET moiety supplies a transactivation strength that wild-type TFCP2 does not have. [demonstrated by ACT-seq; the predicted binding motif was "nearly identical to that of the mouse ortholog Tcfcp2l1"]

   The pathway then **branches into four arms**:

3. **Branch A — Differentiation block.** FUS-TFCP2 binding *results in* failure to downregulate MYOD1 and insufficient induction of MYOG, which *leads to* arrest at the late myogenic differentiation checkpoint. Schöpf et al. showed a "delayed increase in MYOD that then persisted" and that the normal late-phase MYOG increase was "delayed and insufficient in FUS-TFCP2-expressing cells"; functionally, the cells "did not form myotubes even after prolonged time in differentiation medium." This *produces* a proliferating cell locked in a myoblast-like, incompletely differentiated state — explaining the partial rhabdomyoblastic immunophenotype (MyoD1-positive, myogenin often weak/focal). [demonstrated in LHCN-M2 immortalised human skeletal muscle cells]
   - GO: **GO:2001015** (negative regulation of skeletal muscle cell differentiation); **GO:0035914** (skeletal muscle cell differentiation)

4. **Branch B — ALK activation.** FUS-TFCP2 binds a TFCP2 motif ("CAGCCCTGTCCAGTCCAGTCC") located "45 kilobases upstream of the ALK transcriptional start site," which *causes* outlier ALK transcription from an alternative promoter. In ~40% of tumours, superimposed intragenic ALK deletions *produce* truncated kinase variants (ALK-ST1/-ST2/-ST3) that retain the transmembrane and kinase domains and demonstrated greater "transforming potential than known oncogenic ALK alterations." Constitutive ALK kinase signalling *drives* downstream proliferative and survival cascades. [demonstrated — binding by ACT-seq, transforming potential in MCF10A, ALK-inhibitor sensitivity in vitro]
   - The specific downstream ALK effector cascade (RAS-MAPK vs PI3K-AKT vs JAK-STAT) **was not dissected in this entity**. Bergsma et al. 2025 independently identified "alterations in gene networks associated with the oncogenic, potentially targetable PI3K/AKT pathway," which makes PI3K-AKT a plausible but **inferred** principal effector.

5. **Branch C — Telomere maintenance.** FUS-TFCP2 binds "a cluster of TFCP2 binding motifs in the intron before the third coding exon of TERT," which *induces* extreme expression of a truncated TERT Δex1-2 transcript, *conferring* replicative immortality. [demonstrated — binding and expression; the functional telomerase activity of the truncated protein, which lacks "the main part of the RNA-binding domain," is **inferred rather than directly assayed**]
   - GO: **GO:0007004** (telomere maintenance via telomerase); **GO:0032212** (positive regulation of telomere maintenance via telomerase)

6. **Branch D — DNA repair inhibition.** FUS-TFCP2 expression *results in* impaired double-strand break repair — "FUS-TFCP2-positive cells had further increasing γH2AX levels, indicating impaired DNA repair" — and an HRD-associated gene signature. This *leads to* progressive genomic instability. [demonstrated in vitro; the precise repair factor targeted is not identified]
   - GO: **GO:2000042** (negative regulation of double-strand break repair via homologous recombination); **GO:0000724** (double-strand break repair via homologous recombination)

7. **Branch D converges on the clinical genome:** defective HR *produces* the chromothripsis (2/12) and elevated HRD scores (6/12) observed in patient tumours, which in turn *permit* acquisition of secondary driver lesions. [demonstrated by WES of patient tumours]

8. **Chief among those secondary lesions, homozygous 9p21.3 deletion removes CDKN2A together with the adjacent MTAP (75% of cases), which *abolishes* p16INK4a/p14ARF checkpoint control and *releases* the cell cycle.** [demonstrated]

9. **MTAP loss *causes* accumulation of methylthioadenosine (MTA), which *partially inhibits* PRMT5 catalytic function — creating a collateral-lethality vulnerability** rather than contributing to malignancy per se. Schöpf et al.: MTAP loss causes "accumulation of methylthioadenosine, which inhibits the catalytic function of protein methyltransferase 5 (PRMT5)." [demonstrated as a general cancer principle; **inferred** for this entity, where it is a therapeutic hypothesis]

10. **The combination of differentiation block + ALK-driven proliferation + telomerase immortalisation + checkpoint loss *converts* the initially indolent fusion-positive lesion into a frankly malignant, rapidly proliferating tumour.** The two documented benign precursors that transformed over 12–32 months are the direct clinical evidence for this multi-step model. [demonstrated clinically in 2 patients]

11. **The malignant clone *causes* local osteolytic destruction of craniofacial or other bone with soft tissue extension, *producing* pain, swelling, and mass effect; and *disseminates* to regional lymph nodes (~50%) and lungs, *producing* the metastatic phenotype and death at a median of 8–24 months.** [demonstrated clinically]

### Mechanism detail by category

**Molecular pathways.** The directly implicated pathways are (i) the **MYOD1–MYOG myogenic transcriptional programme** (blocked), (ii) **ALK receptor tyrosine kinase signalling** (activated), (iii) **telomerase/TERT** (activated), (iv) **homologous recombination DNA repair** (suppressed), (v) the **CDKN2A–CDK4/6–RB cell cycle checkpoint** (lost), and (vi) **PI3K-AKT-mTOR** (implicated by WGS and by dactolisib sensitivity in the PDX model, Bergsma et al. 2025). Notably, **Wnt and Hedgehog — pathways central to other RMS subtypes — have not been implicated here**, consistent with this tumour's distinct methylation class. No KEGG or Reactome pathway map specific to FET::TFCP2 signalling exists.

**Cellular processes.** Arrested terminal myogenic differentiation; unrestrained cell cycle progression; replicative immortalisation; defective DNA damage response with genomic instability. **No role for apoptosis dysregulation, autophagy, or inflammation has been established.**

**Protein dysfunction.** This is a **gain-of-function / neomorphic** mechanism. Neither FUS nor TFCP2 is lost — the fusion creates a transcription factor with wild-type TFCP2 DNA-binding specificity but pathologically amplified transactivation. There is no misfolding or aggregation component (distinguishing this from FUS's role in ALS, where FUS mislocalisation and aggregation drive disease — a useful contrast, since FUS defects cause ALS type 6 per NCBI Gene). The partner-swap tolerance (FUS and EWSR1 produce phenotypically indistinguishable tumours; Ginn et al. found "no significant survival difference between FUS-TFCP2 vs. EWSR1-TFCP2") confirms that the partner's role is generic transactivation-domain donation.

**Metabolic changes.** The single documented metabolic alteration is **MTA accumulation secondary to MTAP deletion**, disrupting the methionine salvage/polyamine pathway (MTAP is "an enzyme involved in polyamine metabolism and salvage pathways," NCBI Gene 4507). No broader metabolomic or lipidomic characterisation of this tumour exists.

**Immune system involvement.** **No established role.** There is no autoimmune, immunodeficiency, or chronic inflammatory component. The one relevant clinical datum is negative: a patient treated with ipilimumab + nivolumab had progressive disease after 2 cycles (Ginn et al. 2025, Patient 8). Tumour mutational burden, PD-L1 status, and immune infiltrate have not been characterised. Of diagnostic note, some cutaneous cases express **CD30**, complicating differential diagnosis with ALK-positive anaplastic large cell lymphoma (Machado et al. 2025).

**Tissue damage mechanisms.** Damage is **direct mechanical/destructive** — osteolysis and soft tissue infiltration by expanding tumour. There is no oxidative stress, ischaemia, or fibrosis mechanism described. Imaging shows "an expansile osteolytic lesion with heterogeneous density and osteolytic bone destruction" (Xu W et al. 2026).

**Biochemical abnormalities.** No enzyme deficiency, receptor defect, or ion channel abnormality beyond the MTAP enzymatic loss described above.

### Molecular Profiling

- **Transcriptomics:** Targeted and whole-transcriptome RNA sequencing is the primary discovery and diagnostic modality. The founding dataset is Watson et al. 2018 (PMID 29431183) — "the first unbiased and systematic search for gene fusions combined with unsupervised expression analysis of a series of 184 small round cell sarcomas." The defining expression signature is outlier ALK and TERT expression (Schöpf et al. 2024). **Specific GEO/ArrayExpress accession numbers were not retrieved in this session.**
- **Epigenomics:** EPIC array methylation profiling defines two TFCP2 clusters and places the entity adjacent to undifferentiated sarcoma (Schöpf et al. 2024).
- **Proteomics:** **No proteomic dataset exists** for this entity. No PRIDE/ProteomeXchange submission was identified.
- **Metabolomics / Lipidomics:** **None.** No MetaboLights or Metabolomics Workbench study.
- **Single-cell and spatial transcriptomics:** **None identified.** This is a notable gap given the open question of cell of origin.
- **Functional genomics screens:** No DepMap entry exists, since no TFCP2-RMS line was in DepMap's panel at the time of the retrieved literature. The functional work to date is targeted (fusion overexpression in MCF10A, SCP-1, LHCN-M2), not screen-based.

### Cell types and anatomical context

The cell of origin is **unresolved**. The methylation data argue against a committed myogenic precursor and for an undifferentiated mesenchymal cell. Candidate CL terms, offered as hypotheses rather than established facts: **CL:0000594** (skeletal muscle satellite cell), **CL:0008017** (adult skeletal muscle myoblast), **CL:0008011** (skeletal muscle satellite stem cell). The experimental systems that recapitulated the differentiation block used **LHCN-M2** immortalised human skeletal muscle cells and **SCP-1** immortalised mesenchymal stem cells, implying that both lineages are permissive to the fusion's effects.

---

## 7. Anatomical Structures Affected

### Organ Level

**Primary sites** — the craniofacial skeleton dominates. Across 53 pooled cases (Ginn et al. 2025, PMID 40361368):

| Site category | Frequency |
|---|---|
| **Craniofacial bones** | **69.8%** |
| Other bony sites | 18.9% |
| Soft tissues | 11.3% |

Specific bones reported, with UBERON terms verified this session:
- **Mandible** — **UBERON:0001684** (mandible); also **UBERON:0003278** (skeleton of lower jaw). The commonest single site; 4/11 in Xu et al. 2021.
- **Maxilla** — **UBERON:0002397** (maxilla). 3/11 in Xu et al. 2021; 4/19 bone cases in Dehner et al. 2023.
- **Skull / frontal bone / occipital skull base** — 3/11 in Xu et al. 2021; frontal bone and occipital skull base in Ginn et al.
- **Hard palate**
- **Vertebrae** — C1, C7, lumbar; spine was the second commonest site (4/19) in Dehner et al. 2023.
- **Pelvis / acetabulum / superior pubic ramus** — pelvis was the commonest bone site (5/19) in Dehner et al. 2023.
- **Femur, sacrum, rib**

**Extraosseous and cutaneous sites:** trapezius, paraspinal soft tissue, abdominal wall, oral mucosa, scalp, cheek, neck, temporal region, bladder, epididymis, retroperitoneum (Mao et al. 2026, PMID 42678417; Ginn et al. 2025; Ma et al., PMID 36031724).

**Secondary organ involvement:** lungs (bilateral, commonest metastatic site), regional and distant lymph nodes (~50%), liver, bone (multifocal), brain.

**Body systems involved:** musculoskeletal (primary), lymphatic (nodal metastasis), respiratory (pulmonary metastasis), integumentary (cutaneous variants), occasionally nervous (direct CNS invasion) and genitourinary (bladder/epididymis cases).

### Tissue and Cell Level

**Tissues affected:** **UBERON:0002481** (bone tissue) — the primary target tissue; **UBERON:0001134** (skeletal muscle tissue) — the lineage the tumour phenotypically mimics but, notably, **not usually the tissue of origin**, since most tumours are intraosseous rather than intramuscular. This apparent paradox — a "muscle" tumour arising inside bone — is one of the entity's defining oddities and a central argument in the cell-of-origin debate.

**Cell populations:** The neoplastic cell has an incompletely differentiated myogenic phenotype (MyoD1-positive, variably myogenin-positive) with aberrant epithelial (keratin) and ALK expression. Candidate CL terms as above (**CL:0000594**, **CL:0008017**, **CL:0008011**), all hypothetical.

### Subcellular Level

GO cellular component involvement follows from the fusion's biology: the FET::TFCP2 chimera is a **nuclear** protein (UniProt Q12800 annotates TFCP2 as nuclear), acting on chromatin. The ALK variants retain transmembrane domains and therefore localise to the plasma membrane. **No GO Cellular Component terms were looked up for this report**, so I have not assigned CURIEs here rather than guess.

### Localization and Lateralization

Tumours are **solitary and unilateral** at presentation. Pulmonary metastases are characteristically **bilateral**. No systematic left/right predilection has been reported. Locally destructive behaviour with soft tissue extension is the rule — Le Loarer et al. 2020 note "Most bone tumors invaded surrounding soft tissue."

---

## 8. Temporal Development

### Onset

**Typical age of onset: adolescence to young adulthood.** This is one of the most consistent features of the entity and a key point of distinction from embryonal RMS (which peaks under age 4).

| Series | n | Median age | Range |
|---|---|---|---|
| Ginn et al. 2025 — pooled literature (PMID 40361368) | 53 | **30 years** (mean 31.5) | includes a 72-year-old outlier |
| Ginn et al. 2025 — MD Anderson cohort | 10 | 33.0 years (mean 30.5) | 11.8–48.1 |
| Bradová et al. 2024 (PMID 38114270) | 5 + review | 29.5 years (mean 34) | 7–86 |
| Xu et al. 2021 (PMID 33382123) | 11 | 29 years | 16–74 |
| Agaram et al. 2019 (PMID 30720533) | 7 (4 TFCP2) | 27 years | 20–39 |
| Schöpf et al. 2024 (PMID 38168093) | 12 | 36.5 years | 9–60 |
| Dehner et al. 2023 — bone (PMID 37422156) | 19 | 41 years | — |
| Dehner et al. 2023 — soft tissue | 6 | 50 years | — |
| Le Loarer et al. 2020 (PMID 31383960) | 14 | — | 11–86 (incl. 5 paediatric) |
| Agarwal et al. 2025 (PMID 41497928) | 4 | 26.5 years | 22–37 |

Pooling these, the **central tendency is roughly 29–36 years**, with a reported range of **7 to 86 years**. The entity is therefore best characterised as an **adolescent-and-young-adult tumour that extends well into middle and older age** — it is *not* a paediatric cancer in the way embryonal RMS is.

**Onset pattern: subacute to insidious.** Symptom duration before diagnosis was 2–8 months in the Indian series (Agarwal et al. 2025). The two Schöpf precursor-lesion patients illustrate a genuinely **insidious** phase: bland, mitotically inactive lesions that only declared themselves 12–32 months later.

### Progression

**Staging:** No TFCP2-specific staging system exists. Cases are staged by general soft tissue/bone sarcoma criteria (AJCC) and reported simply as localised versus metastatic. In the MD Anderson cohort, **40% (4/10) were metastatic de novo**.

**Progression rate: rapid.** This is the entity's defining clinical characteristic.

| Metric | Value | Source |
|---|---|---|
| Median time to recurrence after upfront surgery | **2.1 months** (range 0.73–6.9) | Ginn et al. 2025 (abstract) |
| Median recurrence-free survival, localised disease (17 literature cases) | **4 months** (range 0.73–28) | Ginn et al. 2025 |
| Median time to distant metastasis | **1 month** | Dehner et al. 2023 (PMID 37422156) |
| Median time to relapse | **6.5 months** | Schöpf et al. 2024 |
| Median PFS on systemic therapy, metastatic (25 cases) | **2 months** (range 0.96–8) | Ginn et al. 2025 |
| Median PFS across 34 treatment regimens | **2 months** (range 1–8) | Schöpf et al. 2024 |

**Disease course: relentlessly progressive.** All 12 patients in Schöpf et al. relapsed or progressed. All 4–6 patients undergoing upfront surgery in Ginn et al. recurred. There is no reported episodic, relapsing-remitting, or stable course.

**Disease duration:** Effectively determined by survival — a median of 8–24 months from diagnosis (see Section 11).

### Patterns

**Remission:** **No spontaneous remission has ever been reported.** Treatment-induced remissions occur but are brief and partial. The most durable responses retrieved were: one patient "near complete response" to lorlatinib lasting ~6 months (Ginn et al. 2025, Patient 5); one Le Loarer patient with 21 months without evidence of disease; and the longest Schöpf survivor at 48 months. Two of four Indian patients were NED at 8 and 10 months with multimodal therapy (Agarwal et al. 2025) — short follow-up.

**Critical periods / windows of intervention.** The clinically actionable observation is that **the window between the benign-appearing precursor and overt malignancy (12–32 months) is the only plausible period for curative intervention**, and that **upfront surgery alone is insufficient** — every patient so treated in the MD Anderson cohort recurred within a median of 2.8 months. Ginn et al. explicitly frame this as raising "questions about surgical timing and necessity." The corollary is that the real critical period is **at initial biopsy**: because three of four Indian patients were initially called benign (fibrous dysplasia, ossifying fibroma, fibroblastic neoplasm), the dominant opportunity cost in this disease is diagnostic delay.

---

## 9. Inheritance and Population

### Epidemiology

**No incidence or prevalence figure specific to TFCP2-rearranged RMS has ever been published.** What can be stated is a bounded estimate assembled from two retrieved facts:

- TFCP2-rearranged RMS accounts for **less than 1% of all rhabdomyosarcomas** (Schöpf et al. 2024 cohort description, retrieved via search summary of the paper's framing).
- Spindle cell/sclerosing RMS as a whole represents **3–10% of rhabdomyosarcomas** (Pathology Outlines summary, retrieved via search — moderate confidence).
- Paediatric RMS overall has an age-adjusted US incidence of approximately **4.58 per million** with roughly 350–400 new paediatric cases annually; adult RMS incidence is approximately **0.9 per million per year** (retrieved as a search summary of McEvoy et al., *Cancer Med* 2023, PMC9939205 — **I did not fetch this source directly**, so treat these figures as indicative).

Combining these: if TFCP2-RMS is <1% of all RMS, and given its young-adult age distribution, the incidence is plausibly on the order of **a few cases per 100 million population per year** — i.e., single-digit annual case numbers in a country the size of the United States. **I emphasise this is my arithmetic, not a published figure.** The entire world literature comprised **53 cases as of 2025** (Ginn et al.), rising with subsequent series (Mao et al. 2026 added 25 single-centre cases).

### Inheritance

**Not applicable — this is a sporadic somatic disease.**

| Parameter | Status |
|---|---|
| Inheritance pattern | None. Somatic, non-heritable. |
| Penetrance | Not applicable. |
| Expressivity | Not applicable (though tumour grade varies — see the indolent cutaneous cases in Machado et al. 2025 versus the aggressive ones). |
| Genetic anticipation | Not applicable. |
| Germline mosaicism | Not applicable; no evidence. |
| Founder effects | Not applicable. |
| Consanguinity | No role. |
| Carrier frequency | Not applicable. |

Genetic counselling for recurrence risk in relatives is **not indicated** on current evidence.

### Population Demographics

**Affected populations / ethnicity:** Cases have been reported from North America, Europe (France, Germany, Czech Republic, Spain, Turkey), East Asia (China, Japan, Korea), South Asia (India), Russia, Brazil, and Australia — spanning the geographic range of molecular sarcoma diagnostics. **No ethnic predilection has been demonstrated**, and the apparent geographic distribution almost certainly reflects access to RNA sequencing and fusion testing rather than true biological variation. The Indian series (Agarwal et al. 2025) was explicitly "the first Indian case series," underscoring that case reporting tracks diagnostic capability.

**Geographic distribution of variants:** None — FUS::TFCP2 and EWSR1::TFCP2 occur in roughly the same 63:37 proportion wherever reported.

**Sex ratio:** Approximately **1:1.3 male:female** (56.6% female across 53 pooled cases, Ginn et al. 2025), but, as discussed in Section 2, this skew is not reproduced across series and should be regarded as weak.

**Age distribution:** Unimodal, centred on the third to fourth decade; see the table in Section 8.

---

## 10. Diagnostics

### The Diagnostic Signature

The single most useful diagnostic concept is the **triple-positive immunophenotype**: a spindle-and-epithelioid tumour co-expressing **myogenic markers + cytokeratin + ALK**. No other sarcoma routinely does all three.

### Biopsy Findings — Histopathology

- Hybrid spindle and epithelioid cells; "mixed spindle cell and epithelioid pattern with frequent vesicular nuclei" (Le Loarer et al. 2020); "more abundant eosinophilic cytoplasm and mild nuclear pleomorphism" (Agaram et al. 2019).
- Rhabdomyoblasts are **rare** — Dehner et al. 2023 note "most TFCP2-rearranged SRMS showed spindled/epithelioid morphology, rarely with rhabdomyoblasts."
- High mitotic rate; frequent necrosis; infiltrative growth with soft tissue extension.
- Morphologic range is wider than once thought: Mao et al. 2026 describe two cases with "round blue cell morphology and dense myxoid stroma," and Bradová et al. 2024 and Ishiyama et al. (PMID 36437645) report round-cell patterns. Osteogenic differentiation has been reported (Chen et al., PMID 38637236), and one case showed "scattered immature bone trabeculae and osteoclastic giant cells" (Xu W et al. 2026).

Histologic subtype distribution in the MD Anderson cohort: epithelioid and spindle cell RMS 50%, spindle cell/sclerosing RMS 30%, high-grade rhabdoid malignant tumour 10%, small-cell sarcoma with rhabdomyogenic differentiation 10% (Ginn et al. 2025).

### Immunohistochemistry

| Marker | Ginn et al. 2025 (n=10) | Dehner et al. 2023, bone | Xu et al. 2021 (n=11) | Agarwal et al. 2025 (n=4) |
|---|---|---|---|---|
| **Desmin** (DES, HGNC:2770) | 10/10 (100%) | Diffusely positive | Positive | Variable (50% neg/focal) |
| **MyoD1** (HGNC:7611) | 9/10 (90%) | Diffusely positive | Positive | 4/4 (100%) |
| **Myogenin** (MYOG, HGNC:7612) | 8/10 (80%) | **Limited expression** | Positive | Variable (50% neg/focal) |
| **Cytokeratin (AE1/AE3)** | 10/10 (100%) | 6/15 (40%) | Positive | 4/4 (100%) |
| **ALK** (HGNC:427) | 8/10 (80%) | 10/13 (77%) | Positive | 4/4 (100%) |

Le Loarer et al. 2020 found ALK overexpressed in 11/14 cases and reported that "All tumors expressed keratins" and "All tumors...showed a rhabdomyogenic phenotype (defined as expression of MYF4 and/or MYOD1)."

**Two practical caveats for the knowledge base.** First, **myogenin is frequently weak, focal, or absent** — relying on it will cause missed diagnoses. MyoD1 is the more reliable myogenic marker. Second, **desmin can be negative**, and when it is, the ALK positivity plus spindle/epithelioid morphology leads directly to a misdiagnosis of ALK-rearranged mesenchymal neoplasm (Shiraishi et al., PMID 40898013, a case "initially misdiagnosed as ALK-rearranged mesenchymal neoplasm").

### Imaging

- **CT:** expansile, hypodense, osteolytic intraosseous lesion with heterogeneous density and cortical destruction, typically with soft tissue extension at presentation (Xu W et al. 2026, PMID 43115161).
- **MRI:** T1 hypointense, T2 and T2-FS hyperintense, with surrounding soft tissue oedema; ADC maps show restricted diffusion in parts of the lesion.
- **PET:** FDG-PET is used for staging in practice but no entity-specific SUV data were retrieved.

No RadLex-coded imaging criteria or validated radiologic diagnostic criteria exist for this entity.

### Molecular Diagnostics — the Definitive Test

Diagnosis **requires molecular confirmation**. Immunohistochemistry alone is insufficient, and Dehner et al. (*Hum Pathol* 2024, PMID 38135061) titled their review on precisely this point: "the necessity of molecular testing beyond immunohistochemistry."

| Method | Utility | Notes |
|---|---|---|
| **Targeted RNA sequencing / fusion panel** | **First-line and preferred.** Detects the fusion, identifies the partner, and detects ALK variants in one assay. | Archer FusionPlex and TruSight panels used by Bradová et al. 2024; MedGenome NGS Sarcoma Panel by Agarwal et al. 2025; Zhu et al. (PMID 30459475) validated targeted RNA-seq for sarcoma fusions. |
| **FISH, TFCP2 break-apart probe** | Reliable confirmatory test. | "FISH with TFCP2 break-apart probe was positive in all tested cases (n = 8)" (Le Loarer et al. 2020). Used at a 15% threshold in Xu W et al. 2026 (36% positive cells). |
| **Whole-genome sequencing** | Research/precision-oncology context; detects CDKN2A/MTAP co-deletion, HRD, chromothripsis, PI3K/AKT alterations. | Bergsma et al. 2025 (PMID 40621788); Schöpf et al. 2024. |
| **Whole-exome sequencing** | Reveals the rearranged genome, HRD scores, chromothripsis. | Schöpf et al. 2024. |
| **DNA methylation array** | Emerging classification tool; places tumour near undifferentiated sarcoma. | Schöpf et al. 2024; Mao et al. 2026. Not yet a routine clinical test for this entity. |
| **Chromosomal microarray / karyotype** | Low yield for the fusion itself; CMA can detect 9p21.3 (CDKN2A/MTAP) deletion. | Inferred from the copy-number data reported, not separately validated. |
| **ALK FISH** | **Unreliable as a surrogate.** | A case with clear ALK protein overexpression was ALK-FISH-negative (12%, below a 15% threshold) (Xu W et al. 2026) — because ALK activation here is via promoter hijacking and intragenic deletion, not a conventional translocation. |

**Not applicable:** mitochondrial DNA testing, repeat expansion testing, single-gene germline testing, carrier screening.

**Omics-based diagnostics:** RNA-seq is the clinical mainstay (above). Proteomics, metabolomics, and liquid biopsy have **not been developed or validated** for this entity. No circulating biomarker exists.

### Clinical Criteria and Differential Diagnosis

There are **no formal society diagnostic criteria** (no NCCN-, WHO-, or ICCR-specified criteria beyond the WHO definition itself). Diagnosis is made by integrating morphology + immunophenotype + fusion detection.

**Differential diagnosis** — this entity is a notorious mimic, and misdiagnosis is the rule rather than the exception:

| Mimic | Distinguishing features |
|---|---|
| **Sarcomatoid carcinoma / metastatic carcinoma** | The strong diffuse cytokeratin positivity drives this error. Agarwal et al. 2025: TFCP2 tumours "express an epithelioid component and show strong and diffuse CK positivity, which may prompt an erroneous diagnosis of sarcomatoid carcinoma." Resolved by MyoD1 positivity and fusion testing. Carrillo-Ng et al. titled their report "Complete mimicry: Rhabdomyosarcoma with FUS::TFCP2 fusion masquerading as carcinoma" (PMID 37057803); Haug et al. reported a case "mimicking metastatic lung cancer" (PMID 37633005). |
| **ALK-rearranged mesenchymal neoplasm / inflammatory myofibroblastic tumour** | ALK positivity is shared. Resolved by myogenic markers and TFCP2 fusion. Particularly treacherous when desmin is negative (Shiraishi et al., PMID 40898013). |
| **ALK-positive anaplastic large cell lymphoma** | Relevant for cutaneous cases with CD30 co-expression (Machado et al. 2025). Resolved by lineage markers. |
| **Melanoma** | Epithelioid morphology; cutaneous cases. Ulici et al. published on cutaneous epithelioid/pleomorphic RMS as "Melanoma in Disguise?" (PMID 41780801). |
| **Benign fibro-osseous lesions** (fibrous dysplasia, ossifying fibroma) | The most consequential error, because it delays treatment. 3/4 Indian cases initially so misdiagnosed (Agarwal et al. 2025). The bland precursor lesions in Schöpf et al. show this is sometimes a genuine biological, not merely interpretive, trap. |
| **MYOD1-mutant spindle cell/sclerosing RMS** (NCIT:C178235) | Shares spindle morphology and MyoD1 positivity; distinguished by the MYOD1 p.L122R mutation and absence of ALK/keratin. The dominant S-RMS genotype (56% of the PUSH cohort, Chen et al., PMID 43053543). |
| **Infantile spindle cell RMS with VGLL2/NCOA2/CITED2 rearrangement** (NCIT:C178232) | Infants; excellent prognosis — the opposite end of the S-RMS spectrum. |
| **MEIS1::NCOA2 intraosseous RMS** | Shares the intraosseous niche and is lumped with TFCP2 in MONDO:0100055, but has "a more primitive and fascicular spindle cell appearance" and lacks ALK/keratin co-expression (Agaram et al. 2019). |
| **Other novel-fusion S-RMS** | EWSR1::ZBTB41, PLOD2::RBM6 (Bradová et al. 2024), EWSR1::UBP1 (PMID 34877752), ZFP64::NCOA2/3 (Dehner et al., PMID 41075874), PAX8::PPARG (PMID 35466752), SRF-FOXO1/SRF-NCOA1 (PMID 32187044). |

### Screening

**No screening is possible or indicated.** There is no asymptomatic at-risk population to screen, no newborn screening, no carrier screening, and no cascade screening — because the disease is somatic and sporadic. The only clinically meaningful early-detection principle is **opportunistic**: a low threshold for molecular testing of spindle-cell or fibro-osseous jaw lesions in adolescents and young adults, particularly those with any epithelioid component or ALK/keratin positivity.

---

## 11. Outcome / Prognosis

### Survival and Mortality

**The prognosis is uniformly poor.** Ginn et al. 2025 conclude flatly: *"TFCP2 fusion sarcomas are proven to be aggressive and have poor prognosis."*

| Series | n | Median overall survival |
|---|---|---|
| **Le Loarer et al. 2020** (PMID 31383960) | 14 | **8 months** (5 patients alive at median 20-month follow-up) |
| **Ginn et al. 2025, pooled literature** (PMID 40361368) | 43 with OS data | **17 months** |
| **Ginn et al. 2025, MD Anderson cohort** | 9–10 | **24.7 months** per the abstract (range 5.9–29.7); the paper's own results table gives **16.7 months** (range 5.9–24.7). *These two figures are inconsistent within the publication; I report both rather than pick one.* |
| **Schöpf et al. 2024** (PMID 38168093) | 12 | **29 months** (range 9–48) |
| **Bradová et al. 2024** (PMID 38114270) | 5 + review | **3-year OS 28%** |

A reasonable synthesis for a knowledge base entry: **median overall survival of roughly 8–29 months across series, with a pooled-literature value of ~17 months and 3-year survival around 28%.** The variation across series is largely explained by referral patterns and era (earlier series, diagnosed late, did worse).

**Mortality:** Disease-specific mortality approaches 100% in reported series with adequate follow-up. In Dehner et al. 2023, among bone tumours, 8 patients died of disease and 9 were alive with disease at a median follow-up of only 5 months — i.e., **no patient was disease-free**. Schöpf et al.: all 12 relapsed or progressed. **No population-level mortality statistic exists** (not in CDC WONDER, GBD, or SEER as a distinct entity).

**Life expectancy without treatment:** Not characterised; no untreated natural-history cohort exists.

### Morbidity and Function

No ICF-coded disability outcomes, no GBD burden estimate, and **no quality-of-life instrument has been applied** to this entity. Morbidity drivers that can be inferred from the case literature: disfiguring craniofacial surgery, radiation toxicity to head and neck structures, chemotherapy toxicity (two patients with "poor tolerance" of VAC/actinomycin D), pain from bone destruction, and loss of ambulation in pelvic/femoral cases.

### Disease Course and Complications

- **Local recurrence after surgery: near-universal.** All patients undergoing upfront surgery in the MD Anderson cohort recurred, at a median of 2.1–2.8 months.
- **Distant metastasis:** ~47% of Dehner's bone cases, at a median of 1 month; 6/11 initially localised Schöpf patients.
- **Lymph node metastasis: ~50%** — Ginn et al. flag this as "unusually common for sarcoma" and note it "may influence staging and prognosis."
- **Recovery potential:** Low but not zero. A minority achieve prolonged NED — one Le Loarer patient at 21 months, two Agarwal patients NED at 8 and 10 months, two Machado cutaneous patients disease-free. **Low-grade cutaneous presentations appear to be the best-prognosis subgroup**, though follow-up is short.

### Prognostic Factors

| Factor | Direction | Evidence |
|---|---|---|
| **CDKN2A alteration** | Adverse | Bradová et al. 2024 (PMID 38114270) |
| **ALK alteration** | Adverse | Bradová et al. 2024 |
| **Use of standard chemotherapy** (vs. targeted) | Adverse | Bradová et al. 2024 — likely a marker of era/access rather than a causal effect |
| **Age 18–24 at presentation** | Adverse | Bradová et al. 2024 |
| **Lung metastasis** | Adverse — **HR 4.07, P=0.004** | Chen et al., PUSH Consortium, *Am J Surg Pathol* 2026 (PMID 43053543), for S-RMS broadly |
| **Tumour size** | Adverse (predicts DFS and distant metastasis) | Chen et al. 2026 (S-RMS broadly) |
| **Fusion partner (FUS vs EWSR1)** | **No significant difference** | Ginn et al. 2025 |
| **Cutaneous/superficial location** | Possibly favourable | Machado et al. 2025 (PMID 39692858) — 2/4 disease-free; short follow-up |

The PUSH Consortium study (Chen et al. 2026, 64 molecularly confirmed S-RMS patients across 25 institutions, 2013–2023) provides the best comparative outcome framework: 3-year OS 61.2% and 3-year DFS 34.2% for localised S-RMS overall, and median OS 14.8 months (95% CI 10.1–28.0) with 2-year survival 26.2% for advanced disease. Their overall conclusion — *"Advanced S-RMS has a poor prognosis, and conventional systemic therapies provide limited benefit"* — applies with full force to the TFCP2 subset.

**Prognostic biomarkers:** None validated. CDKN2A and ALK status are candidates from a single small series.

---

## 12. Treatment

### The Central Problem

There is **no standard of care and no effective therapy**. Schöpf et al. 2024 describe the disease as "an orphan malignancy without effective therapies," and found that conventional chemotherapy had **"no significant activity"** across 34 regimens in 12 patients (best responses: 1 mixed response, 9 stable disease, 16 progressive disease). No prospective clinical trial has ever been conducted in this entity.

### Pharmacotherapy — Conventional Chemotherapy

Standard RMS regimens are used by default and perform poorly:

| Regimen | NCIT (where verified) | Observed activity |
|---|---|---|
| **VAC** (vincristine, actinomycin D, cyclophosphamide) | Vincristine = **NCIT:C933**; **NCIT:C67298** (Vincristine-Dactinomycin Rhabdomyosarcoma Regimen) | Mostly PD; occasional SD |
| **VDC** (vincristine, doxorubicin, cyclophosphamide) | — | Mixed responses, PD |
| **VDC/IE** alternating | — | One PR (Ginn Patient 5) |
| **Gemcitabine + docetaxel** | — | Mixed response, PD |
| **Irinotecan + temozolomide** | — | One mixed response |
| **Vincristine + irinotecan (VIT)** | — | Initial response then PD |
| **Ifosfamide-based (VAI, VIE)** | — | PD |

Across lines, the **evaluable ORR in TFCP2-altered patients was 22%** in the PUSH Consortium study (Chen et al. 2026) — compared with 27% in MYOD1-altered patients — with a median PFS of 5.4 months for the overall advanced S-RMS cohort. Median PFS attributable to systemic therapy in TFCP2-specific cohorts is far shorter: **1.6–2 months** (Ginn et al. 2025; Schöpf et al. 2024).

**Pharmacogenomics:** No PharmGKB or CPIC guidance exists for this entity.

### Targeted Therapy — ALK Inhibition

ALK is the obvious target, and the preclinical rationale is strong. **The clinical results have been disappointing and inconsistent**, which is one of the most important and under-appreciated facts about this disease.

| Drug | NCIT | CHEBI | Preclinical | Clinical experience |
|---|---|---|---|---|
| **Ceritinib** | **NCIT:C115112**; regimen **NCIT:C160008** | — | **Most potent** in Schöpf's MCF10A assay and in patient-derived TFCP2-HD-4 cells (**IC₅₀ 0.43 µM**); also active in the Chauhan PDX | Little clinical data |
| **Crizotinib** | **NCIT:C74061**; regimen **NCIT:C160013** | **CHEBI:64310** | Second most potent (IC₅₀ 1.62 µM); **active** in the Chauhan PDX | Mixed response in one patient; PD in others. Lewin et al. (*Pathology* 2019, PMID 31470995) reported "Lack of clinical activity with crizotinib in a patient with FUS rearranged rhabdomyosarcoma" |
| **Alectinib** | **NCIT:C101790**; regimen **NCIT:C159985** | — | **Weakest** (IC₅₀ 26.64 µM); **resistant** in the Chauhan PDX | PD |
| **Lorlatinib** | **NCIT:C113655**; regimen **NCIT:C160082** | — | **Resistant** in the Chauhan PDX | **The best single response reported**: "near complete response" lasting ~6 months (Ginn Patient 5), but rapid PD in another patient within 1 month (Patient 6) |
| **Entrectinib / repotrectinib / taletrectinib** (ROS1/pan-TRK multi-kinase) | — | — | **Superior to the 4th-gen ALK inhibitor NVL-655** in the PDX | Entrectinib gave PD in Ginn Patient 5 |

A striking and clinically actionable discordance: the **Chauhan et al. PDX preprint** (bioRxiv, posted 6 August 2026, DOI 10.64898/2026.08.05.743043) found the PDX **susceptible to crizotinib, brigatinib, and ceritinib but resistant to alectinib and lorlatinib** — i.e., the *older, less selective, multi-targeted* inhibitors worked and the newer selective ones did not. Their conclusion is that **multi-targeted tyrosine kinase inhibition is more promising than selective ALK targeting**. This is consistent with the Indian series, where **two patients on cabozantinib (NCIT:C52200)** — a multi-kinase inhibitor — "showed sustained benefit despite prior chemotherapy progression" (one partial response, one stable disease) (Agarwal et al. 2025).

Caveat: this preprint is **not peer-reviewed**, and it rests on a single model.

Separately, Brunac et al. (*Pediatr Blood Cancer* 2020, PMID 31965718) reported that "the combination of radiotherapy and ALK inhibitors is effective in the treatment of intraosseous rhabdomyosarcoma" — I could not retrieve the case-level details, so this is cited by title only.

### Targeted Therapy — Other Rational Strategies

| Strategy | Rationale | Evidence status |
|---|---|---|
| **PRMT5 inhibition** (**NCIT:C163968**) | MTAP co-deletion in ~75% of cases → MTA accumulation → PRMT5 hypomorphism → collateral lethality | Schöpf et al.: "Patients with FUS/EWSR1-TFCP2 sarcoma and CDKN2A/MTAP co-deletion may benefit from PRMT5 inhibitors." **No clinical data in this entity.** |
| **PI3K/mTOR inhibition (dactolisib)** | WGS-identified PI3K/AKT alterations | Bergsma et al. 2025: dactolisib "decreas[ed] cancer cell viability in vitro and significantly reduc[ed] tumor growth in vivo" |
| **PRMT5 + PI3K/mTOR combination** | Dual targeting | **The strongest preclinical result to date.** Bergsma et al.: "Combined inhibition of protein arginine methyltransferase 5 and PI3K/mTOR signaling synergistically enhanced antitumor response and significantly improved survival in vivo" |
| **CDK4/6 inhibition** | CDKN2A loss | Proposed by Ginn et al.; no data |
| **PARP inhibitors / platinum** | HRD signature in 6/12 tumours | Proposed by Ginn et al.; no data |
| **Pemetrexed / antifolates** (**NCIT:C61614**) | MTAP deletion | Proposed by Ginn et al.; no data |
| **Direct TFCP2/LSF inhibition (FQI1-class)** | TFCP2 DNA-binding domain is retained intact in the fusion; FQIs inhibit LSF DNA binding and are active in HCC models | Proposed by Ginn et al. ("small molecules targeting TFCP2 DNA-binding domain warrant investigation"). **Conceptually the most direct approach, entirely untested in this disease.** |

### Immunotherapy

**No evidence of benefit.** The only reported attempt — ipilimumab + nivolumab — gave progressive disease after 2 cycles (Ginn et al. 2025, Patient 8). An oncolytic herpes virus clinical trial also yielded PD (Patient 9).

### Surgery

Wide local excision, mandibulectomy, maxillectomy, and resection are performed, but **upfront surgery alone fails**: 4/4 (abstract) to 6/6 (results) patients treated with upfront surgery in the MD Anderson cohort recurred, at a median of 2.1–2.8 months. Eguchi et al. (PMID 41797566) reported "Successful Surgical Treatment of Pediatric FUS::TFCP2-Positive Rhabdomyosarcoma of the Mandible" — a notable outlier retrieved by title only.

### Radiotherapy

Radiotherapy appears to be one of the more reliably active modalities, though this rests on limited data. 8/10 MD Anderson patients received RT (36–64.2 Gy in 12–30 fractions). Agarwal et al. 2025 observed that three of four patients "received radiation with good responses, including palliative doses" (20–45 Gy), and explicitly highlighted "potential radiosensitivity of this rare subtype." Ginn Patient 6 had tumour shrinkage with RT after chemotherapy failure. Given the HRD signature, radiosensitivity is mechanistically plausible — **this is a hypothesis worth flagging, not an established fact.**

### Supportive Care and Rehabilitation

No entity-specific guidance exists. Needs follow from site and treatment: pain management for bone destruction, nutritional support after maxillectomy/mandibulectomy, speech and swallowing rehabilitation for craniofacial resections, and prosthetic/reconstructive dental rehabilitation. **No retrieved source addresses these systematically.**

### Experimental Treatments and Clinical Trials

**A direct ClinicalTrials.gov API query for rhabdomyosarcoma + TFCP2 returned zero studies.** There is no trial specific to this entity.

The most relevant open basket trials, identified by querying ClinicalTrials.gov for MTAP-deleted solid tumours (relevant to the ~75% of patients with CDKN2A/MTAP co-deletion):

| NCT | Title | Status | Phase | Intervention |
|---|---|---|---|---|
| **NCT05245500** | Phase 1 Study of MRTX1719 in Solid Tumors With MTAP Deletion | Recruiting | 1 | MRTX1719 (PRMT5/MTA-cooperative inhibitor) |
| **NCT05732831** | Safety and Tolerability of TNG462 in Patients With MTAP-deleted Solid Tumors | Recruiting | 1/2 | TNG462 ± pembrolizumab |
| **NCT05275478** | Safety and Tolerability of TNG908 in Patients With MTAP-deleted Solid Tumors | **Terminated** | 1/2 | TNG908 |

These enroll "advanced solid tumors" and would in principle accept a TFCP2-RMS patient with documented MTAP deletion. **Eligibility must be verified directly** — I retrieved these from a condition/intervention query, not from reading the protocols.

### Treatment Strategy and Algorithm

There is **no published algorithm.** A defensible synthesis of the retrieved evidence, offered as my reading rather than as guideline-backed practice:

1. **Establish the molecular diagnosis** by RNA fusion panel on any young-adult spindle/epithelioid craniofacial bone tumour, especially with keratin or ALK positivity.
2. **Profile comprehensively at diagnosis** — ALK variants, CDKN2A/MTAP, HRD, PI3K/AKT — because the therapeutic options are all biomarker-dependent and the disease moves too fast to profile at progression.
3. **Treat multimodally and do not rely on surgery alone** — the recurrence data are unambiguous.
4. **Use radiotherapy liberally**, including for palliation, given the response signal.
5. **Expect conventional chemotherapy to fail** (ORR ~22%, PFS ~2 months) and plan the next line concurrently.
6. **If using an ALK inhibitor, the preclinical data favour multi-targeted agents** (crizotinib, ceritinib, brigatinib, cabozantinib) over the newer highly selective ones (alectinib, lorlatinib) — though the single best *clinical* response reported was to lorlatinib, so this remains genuinely unsettled.
7. **Enrol in an MTAP-deletion basket trial** where available.

---

## 13. Prevention

**No preventive measures exist or are plausible for this disease.** This section is largely a series of justified negatives, which I state explicitly rather than omit.

- **Primary prevention:** Not possible. The cause is a sporadic somatic translocation with no known environmental or behavioural contributor. There is nothing to modify.
- **Secondary prevention (early detection):** No population screening programme is possible or justified for a disease of this rarity. The only meaningful intervention is **diagnostic vigilance**: given that 3/4 patients in one series were initially misdiagnosed as benign fibro-osseous lesions, and that Schöpf et al. documented genuinely bland fusion-positive precursors, a case can be made for **molecular testing of equivocal jaw lesions in adolescents and young adults** — particularly recurrent ones, or any with an epithelioid component or keratin/ALK positivity. This is a reasonable inference from the retrieved data, not a published recommendation.
- **Tertiary prevention:** Reduces to close surveillance imaging after treatment, given the median 1–3 month time to recurrence or metastasis. No surveillance protocol has been published.
- **Immunization:** Not applicable — no infectious etiology.
- **Genetic screening, carrier screening, PGD, prenatal testing:** **Not applicable.** The disease is somatic and non-heritable.
- **Risk stratification:** No validated risk model exists.
- **Behavioural interventions:** None applicable.
- **Genetic counselling:** **Not indicated for recurrence risk.** Counselling may be appropriate for explaining the somatic nature of the finding to families who are told their relative has a "genetic" tumour — a communication need, not a risk-assessment one.
- **Public health / environmental interventions:** Not applicable.
- **Prophylaxis:** None.

---

## 14. Other Species / Natural Disease

**I found no reported case of TFCP2-rearranged rhabdomyosarcoma in any non-human species.** Targeted searching returned no OMIA entry, no veterinary case report, and no comparative pathology study for this entity. The sections below therefore report what can be established about gene conservation, and flag the rest as absent.

**Taxonomy:** The disease is documented only in **Homo sapiens**. I did not look up the NCBITaxon CURIE in this session and so do not assign one.

**Breed:** Not applicable; no VBO term.

**Orthologous genes:** TFCP2 orthologs exist across vertebrates — the strongest evidence retrieved is functional rather than from an ortholog database: Schöpf et al. 2024 found that the FUS-TFCP2 binding motif was **"nearly identical to that of the mouse ortholog Tcfcp2l1,"** establishing deep conservation of TFCP2-family DNA-binding specificity between human and mouse. **I was unable to retrieve specific NCBI Gene IDs for the mouse, rat, or zebrafish orthologs in this session** (the HomoloGene query failed), so I do not list them rather than supply remembered values.

**Natural disease in other species:** None reported. Rhabdomyosarcoma occurs naturally in dogs, cats, and other domestic animals, but **no FET::TFCP2 fusion has been described in any veterinary tumour**, and no retrieved source addresses this question. Given that the entity was only recognised in humans in 2018 and requires RNA fusion sequencing to detect, its absence from the veterinary literature may reflect **lack of looking rather than true absence** — a distinction worth recording in the knowledge base.

**Veterinary relevance:** None established.

**Comparative pathology:** No cross-species comparison exists.

**Evolutionary conservation of mechanism:** The TFCP2 DNA-binding motif is conserved between human and mouse (above). Whether the oncogenic mechanism is reproducible in a non-human context is addressed only indirectly, by the mouse xenotransplantation experiments in Section 15.

**Transmission / zoonotic potential:** Not applicable — this is a sporadic somatic neoplasm, not transmissible.

---

## 15. Model Organisms

Model availability for this entity was essentially nil until 2024 and remains limited, but has improved rapidly.

### Cell-based and in vitro models

| Model | Type | Use | Source |
|---|---|---|---|
| **MCF10A** | Human mammary epithelial line (p53-deficient) | Fusion overexpression; ALK variant transforming-potential assays; ALK inhibitor dose-response | Schöpf et al. 2024 (PMID 38168093) |
| **SCP-1** | Immortalised human mesenchymal stem cells | Fusion overexpression — tests the mesenchymal cell-of-origin hypothesis | Schöpf et al. 2024 |
| **LHCN-M2** | Immortalised human skeletal muscle cells (ectopic hTERT + CDK4) | **The key differentiation model** — demonstrated the myogenic differentiation block and the MYOD/MYOG dysregulation | Schöpf et al. 2024 |
| **TFCP2-HD-4 patient-derived cells** | Freshly isolated primary tumour cells | ALK inhibitor IC₅₀ determination (ceritinib 0.43 µM, crizotinib 1.62 µM, alectinib 26.64 µM) | Schöpf et al. 2024 |
| **Matched PDX + cell line** | **The first matched pair for this entity** | WGS, drug screening; identified PI3K/mTOR and PRMT5 vulnerabilities | Bergsma et al., *Mol Cancer Ther* 2025 (PMID 40621788) — "the first matched patient-derived xenograft and cell line model for TFCP2-rearranged intraosseous RMS" |

### In vivo models

| Model | Type | Characteristics |
|---|---|---|
| **NOD-SCID xenotransplantation of fusion-expressing MCF10A** | Engineered xenograft | Tested tumorigenicity of the fusion and ALK variants | Schöpf et al. 2024 |
| **PDX, intraosseous RMS** | Patient-derived xenograft | Bergsma et al. 2025; used for dactolisib and PRMT5 + PI3K/mTOR combination efficacy and survival studies |
| **PDX from a 29-year-old male with metastatic pelvic intraosseous RMS** | Patient-derived xenograft | Chauhan et al., bioRxiv 2026 (DOI 10.64898/2026.08.05.743043). **"Faithfully recapitulated the histologic, immunohistochemical, and molecular hallmarks of the primary tumor."** Demonstrated "notable resistance to standard cytotoxic chemotherapies" and the differential ALK-inhibitor sensitivity described in Section 12. **Preprint — not peer-reviewed.** |

### Genetic models

**No genetically engineered mouse model (GEMM) of FET::TFCP2 rhabdomyosarcoma has been published.** No knockout, knock-in, conditional, or humanised allele exists for this fusion. I found no MGI, IMPC, KOMP, or IMSR entry. Zebrafish fusion-oncogene injection models exist for rhabdomyosarcoma generally, and an embryonic zebrafish xenograft RMS model has been developed for multi-RTK-inhibitor assessment (bioRxiv 2024) — but **neither has been applied to FET::TFCP2 specifically** in anything I retrieved.

### Phenotype Recapitulation and Limitations

**What the models capture well:**
- The Chauhan PDX recapitulates histology, immunophenotype, and molecular hallmarks, and reproduces the clinically observed chemoresistance — a genuine validation, since the model independently predicts a known clinical fact.
- LHCN-M2 captures the differentiation block at the correct molecular level (MYOD/MYOG).
- The Bergsma matched PDX/line pair captures the CDKN2A/MTAP co-deletion and PI3K/AKT lesions.

**What the models do not capture — and these limitations matter:**
- **No model reproduces sarcomagenesis from a normal cell in vivo.** Without a GEMM, the stepwise progression from benign fusion-positive precursor to malignancy — arguably the most interesting biology in this disease — cannot be studied.
- **The cell of origin is unmodelled.** MCF10A is mammary epithelium; SCP-1 is MSC; LHCN-M2 is muscle. None is the craniofacial-bone-resident cell that the clinical site distribution implicates, and none reproduces the intraosseous niche.
- **MCF10A is p53-deficient**, so results from it conflate fusion effects with checkpoint loss.
- **PDX models lack an immune system**, making them useless for the immunotherapy question (which the clinical data suggest is a dead end anyway).
- **Model numbers are tiny** — the ALK-inhibitor sensitivity ranking rests on one PDX and one patient-derived primary culture, and those two sources already **disagree** (Schöpf: ceritinib > crizotinib > alectinib; Chauhan: crizotinib/brigatinib/ceritinib sensitive, alectinib/lorlatinib resistant). The agreement that alectinib is weak is the most robust signal; the rest should be treated as provisional.

### Research Applications

Current models support: fusion-driven transcriptional target identification (ACT-seq/ChIP), myogenic differentiation assays, drug sensitivity screening, and in vivo efficacy testing of targeted agents. They do not yet support: tumour initiation studies, cell-of-origin determination, metastasis modelling, or tumour-immune interaction studies.

### Resources

No model for this entity was found catalogued in MGI, RGD, ZFIN, FlyBase, WormBase, IMSR, EMMA, MMRRC, ATCC, or Cellosaurus in this session. The models described above exist only in their originating laboratories and must be obtained by direct contact with the authors.

---

## Summary of Evidence Gaps

For knowledge-base curation, the following were **sought and not found** in this session, and should be recorded as gaps rather than as negatives:

1. Orphanet entry (site returned bot protection); OMIM gene entry (HTTP 403); Pathology Outlines topic page (HTTP 429) — ICD-O/ICD-11 codes are therefore medium-confidence, from a search summary.
2. Incidence and prevalence figures — **none have ever been published** for this entity.
3. Any quality-of-life, disability, or patient-reported-outcome data — **none exist**.
4. Systematic germline sequencing of a TFCP2-RMS cohort — not performed; predisposition is unknown rather than excluded.
5. Proteomic, metabolomic, lipidomic, single-cell, and spatial transcriptomic characterisation — **none exist**.
6. GEO/ArrayExpress accessions for the transcriptomic and methylation datasets — not retrieved.
7. A genetically engineered animal model — **does not exist**.
8. Any case in a non-human species — **none reported**.
9. Any prospective clinical trial in this entity — **none exists**.
10. NCBITaxon, GO Cellular Component, and several UBERON/NCIT drug CURIEs were not looked up; I left those concepts without terms rather than guess, per the instruction to supply only verified identifiers.

---

## Sources

- [Multi-omic and functional analysis for classification and treatment of sarcomas with FUS-TFCP2 or EWSR1-TFCP2 fusions (Schöpf et al., Nat Commun 2024, PMID 38168093)](https://pmc.ncbi.nlm.nih.gov/articles/PMC10761971/)
- [TFCP2 Fusion-Positive Rhabdomyosarcomas: A Report of 10 Cases and a Review of the Literature (Ginn et al., Cancers 2025, PMID 40361368)](https://pmc.ncbi.nlm.nih.gov/articles/PMC12070825/)
- [A subset of epithelioid and spindle cell rhabdomyosarcomas is associated with TFCP2 fusions and common ALK upregulation (Le Loarer et al., Mod Pathol 2020, PMID 31383960)](https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=31383960&rettype=abstract&retmode=text)
- [Expanding the Spectrum of Intraosseous Rhabdomyosarcoma (Agaram et al., Am J Surg Pathol 2019, PMID 30720533)](https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=30720533&rettype=abstract&retmode=text)
- [Head and neck rhabdomyosarcoma with TFCP2 fusions and ALK overexpression (Xu et al., Histopathology 2021, PMID 33382123)](https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=33382123&rettype=abstract&retmode=text)
- [Fusion-driven Spindle Cell Rhabdomyosarcomas of Bone and Soft Tissue (Dehner et al., Mod Pathol 2023, PMID 37422156)](https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=37422156&rettype=abstract&retmode=text)
- [Spindle cell rhabdomyosarcomas with TFCP2 rearrangements and novel fusions (Bradová et al., Histopathology 2024, PMID 38114270)](https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=38114270&rettype=abstract&retmode=text)
- [FUS/EWSR1::TFCP2-rearranged bone and soft tissue tumors: evidence of gene promiscuity (Mao et al., Virchows Arch 2026, PMID 42678417)](https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=42678417&rettype=abstract&retmode=text)
- [International Multicenter Retrospective Study of Spindle Cell/Sclerosing Rhabdomyosarcoma: PUSH Consortium (Chen et al., Am J Surg Pathol 2026, PMID 43053543)](https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=43053543&rettype=abstract&retmode=text)
- [Integration of Whole-Genome Sequencing with Patient-Derived Models in TFCP2 Fusion-Defined RMS (Bergsma et al., Mol Cancer Ther 2025, PMID 40621788)](https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=40621788&rettype=abstract&retmode=text)
- [Primary cutaneous rhabdomyosarcoma with EWSR1/FUS::TFCP2 fusion (Machado et al., Virchows Arch 2025, PMID 39692858)](https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=39692858&rettype=abstract&retmode=text)
- [Clinico-Pathological and Clinical Outcomes of Soft Tissue Sarcoma With FUS-TFCP2 or EWSR1-TFCP2 Fusions: North India Series (Agarwal et al., Cureus 2025, PMID 41497928)](https://pmc.ncbi.nlm.nih.gov/articles/PMC12765957/)
- [TFCP2-rearranged rhabdomyosarcoma with MDM2 amplification (Xu W et al., Front Oncol 2026, PMID 43115161)](https://pmc.ncbi.nlm.nih.gov/articles/PMC13816736)
- [A patient-derived xenograft model of FUS::TFCP2 intraosseous rhabdomyosarcoma (Chauhan et al., bioRxiv 2026 — preprint)](https://www.biorxiv.org/content/10.64898/2026.08.05.743043v1)
- [PubMed search: TFCP2 rhabdomyosarcoma (76 results, full bibliography)](https://pubmed.ncbi.nlm.nih.gov/?term=TFCP2+rhabdomyosarcoma&sort=date&size=100)
- [UniProt Q12800 — TFCP2 / transcription factor LSF](https://rest.uniprot.org/uniprotkb/Q12800.txt)
- [NCBI Gene — TFCP2, FUS, EWSR1, ALK, TERT, CDKN2A, MTAP](https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=gene&id=7024,2521,2130,238,7015,1029,4507&retmode=json)
- [HGNC REST — gene symbol to HGNC ID mapping](https://rest.genenames.org/search/symbol/TFCP2)
- [EBI OLS4 — MONDO:0100055](https://www.ebi.ac.uk/ols4/api/search?q=MONDO:0100055&ontology=mondo)
- [ClinicalTrials.gov API — MTAP-deleted solid tumour trials](https://clinicaltrials.gov/api/v2/studies?query.cond=sarcoma&query.intr=PRMT5+inhibitor&format=json)
- [Cutaneous FUS::TFCP2-Rearranged RMS Misdiagnosed as ALK-Rearranged Mesenchymal Neoplasm (Shiraishi et al., PMID 40898013)](https://onlinelibrary.wiley.com/doi/10.1111/cup.14869)
- [Pediatric rhabdomyosarcoma incidence and survival in the United States (McEvoy et al., Cancer Med 2023) — cited via search summary only](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC9939205/)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 44 |
| Resolved | 44 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 3 |
| Quoted claims found in source | 3 |
| Quoted claims **not** found in source | 0 |
| References weighed for topical relevance | 44 |
| On topic | 25 |
| Off topic | 0 |

All extracted references resolved successfully.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 54 |
| Resolved | 43 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 11 |
| Terms whose name was checked | 4 |
| Terms named correctly | 2 |
| Terms named as a **different** term | 0 |
| Terms whose name is worth a second look | 2 |

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `NCIT:C178235` (1 mention) - the report calls it "MYOD1-mutant spindle cell/sclerosing RMS"; NCIT calls it **MYOD1-Mutant Spindle Cell/Sclerosing Rhabdomyosarcoma**
- `NCIT:C178232` (1 mention) - the report calls it "Infantile spindle cell RMS with VGLL2/NCOA2/CITED2 rearrangement"; NCIT calls it **Congenital/Infantile Spindle Cell Rhabdomyosarcoma with VGLL2/NCOA2/CITED2 Rearrangements**

43 of 54 terms resolved to a current term; the rest could not be looked up either way.