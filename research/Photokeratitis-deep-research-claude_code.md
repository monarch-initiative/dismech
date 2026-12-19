---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-06T12:45:01.204043'
end_time: '2026-12-06T12:47:30.234878'
duration_seconds: 149.03
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Photokeratitis
  mondo_id: MONDO:0001760
  category: Complex
  causal_genes: not recorded
  omim_id: not recorded
  synonyms: ultraviolet keratitis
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
  web_search_requests: 14
  num_turns: 19
  total_cost_usd: 0.8678939999999999
  session_id: 0241b66b-a061-4fcb-ad86-e23b4dcb7ca0
  stop_reason: end_turn
  permission_denials: 3
  denied_tools:
  - Bash
  tool_calls: 18
  retrieval_calls: 15
  assistant_text_blocks: 2
citation_count: 37
reference_validation:
  total_references: 22
  verified: 21
  not_found: 1
  unverifiable: 0
  confabulation_rate: 0.045
  quotes_checked: 8
  quotes_valid: 6
  quotes_unsupported: 2
  unsupported_quote_references:
  - PMC:PMC3565371
  - PMID:35101659
  quotes_not_checkable: 2
  relevance_assessed: 21
  on_topic: 10
  unresolved_references:
  - PMC:PMC3081794
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 35
  verified: 35
  not_found: 0
  obsolete: 0
  unverifiable: 0
  confabulation_rate: 0.0
  labels_checked: 1
  labels_matching: 0
  labels_mismatched: 1
  mislabelled_terms:
  - term_id: MONDO:0001760
    reported_labels:
    - research report
    - MONDO
    ontology_label: photokeratitis
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Photokeratitis
- **MONDO ID:** MONDO:0001760 (if available)
- **Causal gene(s):** not recorded
- **OMIM:** not recorded
- **Synonyms:** ultraviolet keratitis
- **Category:** Complex

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Photokeratitis** covering all of the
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

Gathering sources on photokeratitis now (clinical reviews, mouse models, outbreaks). A few more searches on epidemiology, codes and treatment, then I'll write the report.

# Photokeratitis (ultraviolet keratitis), MONDO:0001760: research report

**How I read the request.** Photokeratitis is an acquired injury caused by the environment. It has **no causal gene**, which matches the template ("Causal gene(s): not recorded"), and it is not a Mendelian disease. I wrote every section as asked. Where a section is meant for genetic diseases, such as variants, inheritance or genetic testing, I say it does not apply rather than leaving it out.

**Limits on the evidence.** The PubMed E-utilities API was blocked in this session, so I could not pull abstracts in bulk. All evidence comes from web search results. I give PMIDs only where a PubMed URL was retrieved. Otherwise I give the PMC ID, DOI or URL. Quoted text is the wording shown in the search results or abstracts. I could not open the MONDO, MeSH or HPO records themselves, so ontology term IDs marked "suggested" need checking.

---

## 1. Disease information

**Overview.** Photokeratitis is a painful, sudden injury to the cornea and the exposed conjunctiva. It follows unprotected exposure to ultraviolet radiation (UVR), mostly UV‑B and UV‑C. Common sources are sunlight reflected off snow, water or sand, welding arcs, tanning beds and germicidal lamps.
- EyeWiki (AAO) describes it as a painful condition after unprotected UV exposure. Arc welding and light reflected from snow, especially at high altitude, are the classic causes ([EyeWiki](https://eyewiki.aao.org/Photokeratitis)).
- Damaged corneal epithelial cells slough off several hours after exposure ([Cleveland Clinic](https://my.clevelandclinic.org/health/diseases/15763-photokeratitis)).
- The Willmann (2015) review describes acute, high‑dose UV injuring the ocular surface. Symptoms start several hours after exposure and can last up to 3 days ([Willmann G, *High Alt Med Biol* 2015;16(4):277–282, doi:10.1089/ham.2015.0109, PMID 26680683](https://www.qxmd.com/r/26680683)).

**Identifiers**

| System | Identifier | Source / status |
|---|---|---|
| MONDO | MONDO:0001760 | Given in the template; I could not open the record |
| ICD‑10‑CM | **H16.13** Photokeratitis (header code, not billable). Child codes: H16.131 right eye, H16.132 left eye, H16.133 bilateral, H16.139 unspecified eye. Inclusion terms: "snow blindness", "welders keratitis" | [AAPC](https://aapc.com/codes/icd-10-codes/H16.13); [CMS tabular](https://www.cms.gov/icd10m/version34-fullcode-cms/fullcode_cms/P0425.html) |
| ICD‑11 | Not retrieved | — |
| MeSH | Not retrieved. Likely indexed under "Keratitis" and "Ultraviolet Rays/adverse effects" (unverified) | — |
| OMIM / Orphanet | None. Not a rare or Mendelian disease | — |

**Synonyms:** ultraviolet keratitis, UV keratitis, snow blindness, arc eye, welder's flash, flash burn, welders keratitis, photokeratoconjunctivitis (PKC), actinic keratitis ([Wikipedia: Arc eye](https://Www.wikipedia.org/wiki/Arc_eye); [WestJEM PMC11112667](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC11112667/)). Sources disagree on scope: some treat "snow blindness" as a synonym, others as one form of photokeratitis.

**Where the knowledge comes from.** Aggregated disease-level resources: reviews, emergency department case series, outbreak investigations and animal studies. None of it comes from EHR-based patient registries.

---

## 2. Etiology

**Causal factor.** The direct cause is absorption of UVR by the corneal epithelium.
- The cornea absorbs middle UV (about 200–315 nm), which can cause photokeratitis ([Taylor & Francis topic page](https://taylorandfrancis.com/knowledge/Medicine_and_healthcare/Ophthalmology/Photokeratitis)).
- The action spectrum peaks near **270 nm**. ICNIRP states that "peak sensitivity is around 270 nm", citing Pitts (1973) ([CDC stacks](https://stacks.cdc.gov/view/cdc/209312/cdc_209312_DS1.pdf)).
- Pitts and Tredici (1971) showed that "the minimum of the UVR threshold curve is at 270 nm for both the rabbit and primate corneas" ([Moore et al., *African Vision and Eye Health* 2010](https://doaj.org/article/92cf1e8e89e84a47a9633dbcb1db6644); [AVEH PDF](https://avehjournal.org/index.php/aveh/article/download/137/106)).
- Threshold figures from secondary sources: about 50 J/m² at 270 nm, rising to about 550 J/m² at 310 nm. The older ACGIH limit was 3 mJ/cm² at 270 nm ([CDC stacks](https://stacks.cdc.gov/view/cdc/209312/cdc_209312_DS1.pdf)).

**Environmental risk factors**
- **Welding.** In US NEISS data for 2010–2019, welding caused an estimated more than 100,000 ED visits for eye injuries. Nearly 40% happened during welding at home, almost half were bilateral, and 3% were in spectators ([PMID 35101659](https://pubmed.ncbi.nlm.nih.gov/35101659/)).
- In a Taiwanese ED series of 106 cases, 85.8% followed welding exposure, but only 3.8% of patients were professional welders ([WestJEM/eScholarship](https://escholarship.org/uc/item/0570r4tx)).
- **Snow, altitude and reflection.** UV rises about 4% per 300 m of altitude, and snow reflects about 80% of UV. "It can take just a few minutes of unprotected exposure to cause debilitating snow blindness on a glacier at altitude" ([UIAA MedCom Rec. No. 20](https://www.theuiaa.org/documents/mountainmedicine/Engl_UIAA_MedCom_Rec_No_20_Eye_problems_2010_V1-5(1).pdf)). High-altitude reviews list photokeratitis among short-term eye effects ([PMID 26107334](https://pubmed.ncbi.nlm.nih.gov/26107334/)).
- **Germicidal UV‑C lamps** (see Section 5). The share of photokeratoconjunctivitis caused by germicidal lamps rose from 3.1% to 10.2% during COVID-19 ([PMC11112667](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC11112667/)).
- **Damaged metal halide lamps** (gymnasiums, event venues) and **tanning lamps** ([Cleveland Clinic](https://my.clevelandclinic.org/health/articles/ultraviolet-keratitis)).
- **Travel and outdoor recreation.** A travel-medicine review covered 43 studies. It reports that "UVR at 300 nm causes apoptosis in all three layers of the cornea and induces keratitis" ([PMC5820813](https://pmc.ncbi.nlm.nih.gov/articles/PMC5820813)).

**Genetic risk and protective factors.** I found no GWAS, ClinVar or candidate-gene evidence; none is known. One in vitro finding is relevant to tissue susceptibility: human corneal epithelial cells repair UV-induced cyclobutane pyrimidine dimers (CPDs) about four times faster than epidermal keratinocytes and undergo less apoptosis ([PMC5017652](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC5017652/)). Whether DNA-repair disorders such as xeroderma pigmentosum make photokeratitis worse was not established by the sources I retrieved.

**Environmental protective factors.** UV-blocking eyewear: sunglasses and goggles that block or absorb at least 99% of UV ([AAO](https://WWW.AAO.ORG/eye-health/diseases/photokeratitis-list)). Also welding helmets, side shields, and engineering controls such as interlocks on UV lamps (Section 13).

**Gene–environment interaction.** No data.

---

## 3. Phenotypes

Onset is usually **6–12 hours after exposure** (range about 30 minutes to 12 hours). Symptoms usually resolve within 24–72 hours. Severity runs from mild superficial punctate keratitis to total loss of the epithelium ([Willmann 2015](https://www.qxmd.com/r/26680683); [Cleveland Clinic](https://my.clevelandclinic.org/health/diseases/15763-photokeratitis); [EyeWiki](https://eyewiki.aao.org/Photokeratitis)).

| Phenotype | Type | Suggested HPO | Frequency / notes |
|---|---|---|---|
| Eye pain, foreign-body sensation | Symptom | HP:0200026 Ocular pain | Close to universal. All 7 patients in the germicidal-lamp series had "acute ocular surface pain" ([PMID 33215961](https://pubmed.ncbi.nlm.nih.gov/33215961/)) |
| Photophobia | Symptom | HP:0000613 Photophobia | Common ([EyeWiki](https://eyewiki.aao.org/Photokeratitis)) |
| Tearing | Sign | HP:0009926 Increased lacrimation | Common |
| Conjunctival injection | Sign | HP:0000509 Conjunctivitis / HP:0032015 Conjunctival hyperemia (verify) | "Varying degrees" in all 7 lamp cases ([PMID 33215961](https://pubmed.ncbi.nlm.nih.gov/33215961/)) |
| Punctate epithelial erosions / superficial punctate keratitis | Sign | HP:0007856 Punctate keratitis (verify); HP:0000491 Keratitis | Present in every patient in the lamp series ([PMID 33215961](https://pubmed.ncbi.nlm.nih.gov/33215961/)) |
| Corneal epithelial defect / desquamation | Sign (severe) | HP:0200020 Corneal erosion | Severe cases |
| Blepharospasm, eyelid edema | Sign | HP:0100033 Blepharospasm (verify); HP:0100540 Palpebral edema | Common in moderate cases |
| Blurred or reduced vision | Symptom | HP:0000505 Visual impairment (blurred vision) | Usually mild. Most lamp patients had near-normal acuity ([PMID 33215961](https://pubmed.ncbi.nlm.nih.gov/33215961/)) |
| Bilateral involvement | Pattern | — | Typical. Almost half of welding ED injuries were bilateral ([PMID 35101659](https://pubmed.ncbi.nlm.nih.gov/35101659/)) |

**Quality of life.** The condition is short but severely disabling while it lasts: patients cannot open their eyes or work. In the field, "debilitating snow blindness" can make mountaineers unable to move safely ([UIAA](https://www.theuiaa.org/documents/mountainmedicine/Engl_UIAA_MedCom_Rec_No_20_Eye_problems_2010_V1-5(1).pdf)). I found no EQ-5D or SF-36 data.

---

## 4. Genetic and molecular information

- **Causal genes, pathogenic variants, ACMG classification, allele frequencies, somatic or germline origin:** not applicable. The disease is not genetic.
- **Molecules involved in the injury response** (not causal genes): NF‑κB (RELA), TNF, NOS2 (iNOS), PTGS2/PGE₂, IL6, CXCL8 (IL‑8), NLRP3 inflammasome with IL1B and IL18, CASP3, HSPA1A (HSP70), and JNK/p38 MAPK. Evidence is in Section 6.
- **Modifier genes:** none identified in humans.
- **Epigenetics and chromosomal abnormalities:** none reported.

---

## 5. Environmental information

- **Radiation.** UV‑B (280–315 nm) and UV‑C (200–280 nm). The action spectrum peaks near 270 nm ([CDC stacks](https://stacks.cdc.gov/view/cdc/209312/cdc_209312_DS1.pdf)).
- **Far-UVC (222 nm) is much less hazardous.**
  - Rat thresholds were about 3,500–5,000 mJ/cm² ([PMID 33749837](https://pubmed.ncbi.nlm.nih.gov/33749837/)).
  - A 66-week chronic study in hairless mice found no eye pathology ([PMID 40754947](https://pubmed.ncbi.nlm.nih.gov/40754947/)).
  - Five human volunteers exposed to 22–75 mJ/cm² showed no clinically significant photokeratitis ([PMC11913762](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC11913762/)).
  - In a 36-month observation of physicians working under 222 nm lamps, a "12-month observation showed no signs of acute or chronic ocular damage" ([PMID 39659140](https://pubmed.ncbi.nlm.nih.gov/39659140/)).
  - The reason is shallow penetration: 222 nm reaches only the outermost epithelial cells, which shed within about a day. The ACGIH limit at 222 nm has been revised from 22 to 160 mJ/cm² per day.
- **Occupational and accidental outbreaks**
  - Korean poultry abattoir: 26 of 41 workers (63.4%) had keratoepitheliopathy because an apron-disinfection UV lamp failed to switch off ([PMC4714468](https://pmc.ncbi.nlm.nih.gov/articles/PMC4714468)).
  - Tamil Nadu, India, 2018 event: 12% of attendees (35/284) were affected, linked to metal halide lamps with broken outer envelopes ([PMC7941794](https://pmc.ncbi.nlm.nih.gov/articles/PMC7941794)).
  - Philadelphia gymnasiums: "Type R metal halide bulbs with broken outer envelopes" were the probable cause (same search set).
- **Lifestyle.** Skiing, snowboarding, mountaineering, beach and water sports, tanning-bed use without goggles, and home welding.
- **Infectious agents:** none. Secondary bacterial infection of an epithelial defect is a theoretical complication.

---

## 6. Mechanism and pathophysiology

**Causal chain**

1. **Exposure.** UV‑B/UV‑C photons (peak effect about 270 nm) are absorbed by the corneal epithelium and the exposed conjunctiva. Stroma and lens receive less of the shorter wavelengths ([CDC stacks](https://stacks.cdc.gov/view/cdc/209312/cdc_209312_DS1.pdf)).
2. **Direct DNA damage.** Absorption **leads to** cyclobutane pyrimidine dimers (CPDs) in epithelial DNA. Corneal cells form CPDs at levels similar to skin but repair them about four times faster ([PMC5017652](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC5017652/), in vitro).
   **2b. Oxidative stress, in parallel.** UV also **results in** local reactive oxygen species (ROS) generation. "UVB-induced corneal injury is thought to be initiated by oxidative stress due to the localized generation of reactive oxygen species (ROS) by corneal epithelial cells" ([PMC3565371](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC3565371/)). Lipid peroxidation (malondialdehyde, MDA) accumulates ([PMC3081794](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC3081794/), mouse).
3. **Stress signalling.** ROS and DNA damage **lead to** activation of JNK and p38 MAPK and of NF‑κB. "UVB was found to activate JNK and p38 MAP kinases in corneal epithelial cells". The search results do not establish whether CPDs themselves directly trigger this signalling; that link is inferred.
4. **Inflammatory mediators.** NF‑κB and MAPK signalling **results in** iNOS, TNF‑α, PGE₂, IL‑6 and IL‑8 expression. "UVB exposure causes photokeratitis, which is associated with expression of nuclear factor (NF)-κB, prostaglandin E2 (PGE2), and many other inflammatory agents" ([PMC3081794](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC3081794/)).
   **4b. Inflammasome branch.** "UV-B activates inflammasomes in HCE cells", via NLRP3, leading to IL‑1β and IL‑18 ([PMC7401861](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC7401861/), in vitro). Results conflict: another study could not detect IL‑1β.
5. **Epithelial cell death.** Steps 2–4 **lead to** apoptosis through extrinsic and intrinsic pathways converging on caspase‑3. "UVB exposure induced cell death and thinning of the corneal epithelium" ([PMC3291518](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC3291518/), mouse). At 300 nm, apoptosis occurs "in all three layers of the cornea" ([PMC5820813](https://pmc.ncbi.nlm.nih.gov/articles/PMC5820813)).
6. **Desquamation and nerve exposure.** Cell death **results in** shedding of the epithelium, seen as punctate erosions or total loss. This exposes subbasal corneal nerve endings and causes severe pain, photophobia and reflex tearing and blepharospasm. The nociceptor step is inferred; I retrieved no source showing it directly for photokeratitis.
7. **Leukocyte influx.** Cytokines **lead to** infiltration by polymorphonuclear leukocytes and conjunctival hyperemia (mouse studies, same search set).
8. **Resolution.** Limbal stem cells and neighbouring epithelium migrate and proliferate, re-covering the surface in about 24–72 hours. Heat-shock responses (HSP70) are protective: "Induction of Heat Shock Protein 70 Ameliorates Ultraviolet-Induced Photokeratitis in Mice" ([PMC3565371](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC3565371/)).

Steps 1–2 are the upstream initiators. Steps 3–5 are the core injury. Steps 6–8 are downstream clinical expression and repair.

**Suggested ontology terms** (IDs to verify)
- **GO:** GO:0010224 response to UV‑B; GO:0010225 response to UV‑C; GO:0006979 response to oxidative stress; GO:0007249 canonical NF‑κB signal transduction; GO:0006954 inflammatory response; GO:0006915 apoptotic process; GO:0006289 nucleotide‑excision repair; GO:0044546 NLRP3 inflammasome complex assembly; GO:0042060 wound healing.
- **CL:** CL:0000575 corneal epithelial cell; CL:0002363 keratocyte; CL:0000775 neutrophil; CL:0000101 sensory neuron (corneal nociceptor).

**Molecular profiling.** I retrieved no transcriptomic, proteomic, single-cell or CRISPR-screen data specific to photokeratitis.

---

## 7. Anatomical structures affected

- **Primary:** cornea, especially the corneal epithelium (UBERON:0001772 corneal epithelium; UBERON:0000964 cornea).
- **Also affected:** bulbar conjunctiva in the exposed lid opening (UBERON:0001811 conjunctiva). Deeper corneal layers are affected at higher doses or around 300 nm ([PMC5820813](https://pmc.ncbi.nlm.nih.gov/articles/PMC5820813)).
- **Secondary:** eyelid swelling (UBERON:0001711 eyelid).
- **Body system:** visual system only.
- **Subcellular compartments:** nucleus (DNA lesions; GO:0005634), plasma and membrane lipids (peroxidation), mitochondria (intrinsic apoptosis; GO:0005739), cytosolic inflammasome (GO:0061702).
- **Laterality:** usually **bilateral**. Unilateral injury can occur with asymmetric exposure, which is why ICD-10-CM has eye-specific codes.

---

## 8. Temporal development

- **Onset:** sudden, after a delay of about 6–12 hours. Welders often wake at night with pain.
- **Age:** any age. Most cases are working-age adults.
- **Course:** a single, self-limited episode lasting 24–72 hours ([Willmann 2015](https://www.qxmd.com/r/26680683); [Cleveland Clinic](https://my.clevelandclinic.org/health/articles/ultraviolet-keratitis)). It can recur with repeated exposure.
- **Remission:** spontaneous, by re-epithelialisation.
- **Critical window:** the first 24 hours, for pain control and protection from further exposure.
- **No formal staging system.** Severity is graded clinically by the extent of punctate keratitis, from superficial punctate keratitis to confluent erosions to total desquamation.

---

## 9. Inheritance and population

- **Inheritance, penetrance, anticipation, founder effects, carrier frequency:** not applicable (acquired condition).
- **Incidence:** no population-based rate was found.
  - More than 100,000 US ED visits for welding eye injuries over 2010–2019. The authors note this "may underestimate the total number" ([PMID 35101659](https://pubmed.ncbi.nlm.nih.gov/35101659/)).
  - Outbreak attack rates: 63.4% in the Korean abattoir and 12% at the Tamil Nadu event (Section 5).
  - A figure of about 20% in polar explorers (lens.com) is unsourced and should not be used.
- **Sex and age.** The cases are mostly men of working age, which reflects who welds (inferred from the occupational data; I retrieved no explicit sex ratio).
- **Geography.** Concentrated at high altitude, at high latitude over snow, and in industrial settings. Cases rose during COVID-19 with home germicidal-lamp use ([PMC11112667](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC11112667/)).

---

## 10. Diagnostics

- **Clinical diagnosis.** Based on history of UV exposure, the typical delay before onset, and the slit-lamp findings.
- **Slit-lamp exam with fluorescein:** diffuse punctate epithelial erosions in the exposed lid opening, plus conjunctival injection ([PMID 33215961](https://pubmed.ncbi.nlm.nih.gov/33215961/)).
- **Visual acuity:** usually near normal.
- **Topical anesthetic test:** pain relief after an anesthetic drop supports a surface cause.
- **Labs, imaging, biomarkers, genetic and omics testing:** not indicated, none available. WGS, WES, panels, chromosomal microarray, karyotype, mtDNA and repeat-expansion tests do not apply.
- **Differential diagnosis**
  - Corneal abrasion or foreign body: history and the pattern of staining distinguish it.
  - Chemical injury: check pH.
  - Infectious keratitis (HSV, bacterial, *Acanthamoeba*): an infiltrate or dendrite would be present.
  - Contact-lens overwear and dry eye.
  - Infrared or thermal injury.
  - Solar retinopathy from eclipse viewing: the retina is involved and the cornea is spared.
- **Screening:** not applicable. Workplace exposure surveillance is the closest equivalent.

---

## 11. Outcome and prognosis

- **Mortality:** none attributable.
- **Recovery:** usually full within 24–72 hours. In the NEISS data, 99.9% of welding eye-injury patients were treated and discharged from the ED ([PMID 35101659](https://pubmed.ncbi.nlm.nih.gov/35101659/)).
- **Complications:** rare. They include secondary infection, corneal ulceration in severe or repeated cases (seen in repeated-exposure mouse models), and keratitis from misuse of topical anesthetics.
- **Chronic UV exposure** is linked to other diseases rather than to photokeratitis itself: climatic droplet keratopathy and pterygium ([Cullen 2002, *Int J Toxicol* 21:455–464, doi:10.1080/10915810290169882](https://bvbvf1.bib-bvb.de/vufind/PrimoRecord/cdi_proquest_miscellaneous_18820902)).
- **Prognostic factors:** dose, wavelength, and the depth of epithelial loss.

---

## 12. Treatment

Treatment is supportive, "similar to that of treatment of a corneal abrasion". EyeWiki adds that "routine use of topical NSAIDs isn't recommended in most cases" ([EyeWiki](https://eyewiki.aao.org/Photokeratitis)).

| Intervention | Suggested NCIT | Evidence |
|---|---|---|
| Stop exposure; cold compresses; preservative-free artificial tears | Supportive care C15292 | Expert guidance (EyeWiki) |
| Oral analgesics (NSAIDs, short-course opioids) | Analgesic agent C241 | Expert guidance |
| Cycloplegic drops for ciliary spasm (e.g., cyclopentolate) | — | Expert guidance |
| Topical antibiotic ointment (e.g., erythromycin) | Antibacterial agent | Expert guidance; prophylactic |
| **Short-course dilute topical tetracaine** | Tetracaine C29489 | The Ting 2009 RCT enrolled abrasions *or welding-flash keratitis* (47 patients). For abrasions generally, the 2020 RCT (n=111) found median pain 1/10 vs 8/10 with placebo. A 2014 trial (n=122) found "no evidence of delayed corneal healing" ([NCT02771392](https://clinicaltrials.gov/study/NCT02771392), [NCT04187417](https://clinicaltrials.gov/study/NCT04187417), [Cochrane corner PMC10920656](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC10920656/)) |
| Safety caveat on anesthetics | — | A review says short-course use is effective but outpatient safety is "inconclusive" ([PMID 26281814](https://pubmed.ncbi.nlm.nih.gov/26281814/)) |
| Bandage contact lens or patching in severe cases | — | Expert practice |

- **Experimental (animal studies only):** astaxanthin eye drops ([PMC3291518](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC3291518/)); dietary zerumbone ([PMC3081794](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC3081794/)); geranylgeranylacetone, an HSP70 inducer ([PMC3565371](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC3565371/)); cis-urocanic acid in vitro ([PMC7401861](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC7401861/)).
- **Not applicable:** gene, cell, RNA, targeted or immunotherapy; pharmacogenomics.
- **No trials specific to photokeratitis** were identified.

---

## 13. Prevention

- **Primary prevention**
  - UV-blocking eyewear (at least 99% UV blocking) and wrap-around snow goggles ([AAO](https://aao.org/eye-health/tips-prevention/snow-blindness)).
  - Welding helmets with the correct shade, and screens to protect bystanders (3% of welding eye injuries are in spectators; [PMID 35101659](https://pubmed.ncbi.nlm.nih.gov/35101659/)).
  - Timers and interlocks on germicidal lamps. The abattoir outbreak stopped after the lamp was repaired ([PMC4714468](https://pmc.ncbi.nlm.nih.gov/articles/PMC4714468)).
  - Use of self-extinguishing (Type T) metal halide lamps.
  - Where room disinfection is needed, 222 nm far-UVC is safer than 254 nm (Section 5).
  - Following occupational exposure limits (ICNIRP and ACGIH).
- **Public health:** consumer warnings about germicidal lamps. The Bascom Palmer series ([PMID 33215961](https://pubmed.ncbi.nlm.nih.gov/33215961/)) prompted press warnings.
- **Secondary prevention:** prompt diagnosis and avoiding further exposure.
- **Tertiary prevention:** preventing infection and anesthetic misuse.
- **Not applicable:** vaccines, genetic screening, genetic counselling.

---

## 14. Other species and natural disease

- **Experimental:** rabbit (*Oryctolagus cuniculus*, NCBITaxon:9986) and primate (*Macaca*) corneas define the 270 nm threshold curve ([Moore 2010](https://doaj.org/article/92cf1e8e89e84a47a9633dbcb1db6644)). Also used: rat (NCBITaxon:10116; [PMID 33749837](https://pubmed.ncbi.nlm.nih.gov/33749837/)) and mouse (NCBITaxon:10090).
- **Natural disease in animals:** I found no OMIA entry and no retrieved veterinary data, although UV keratitis is plausible in animals living on snow.
- **Zoonotic potential:** none.
- **Orthologues:** not applicable (no causal gene).

---

## 15. Model organisms

| Model | Method | What it reproduces | Source |
|---|---|---|---|
| Mouse (e.g., ICR, C57BL/6), single UVB dose | 400 mJ/cm² UVB; eyes collected after 24 h; H&E and TUNEL staining | Epithelial apoptosis, thinning, NF‑κB/TNF‑α/iNOS, MDA, neutrophil influx | [PMC3291518](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC3291518/); [PMC3565371](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC3565371/); [PMC3081794](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC3081794/) |
| Mouse, repeated daily UVB | Daily doses | "Corneal ulcer and epithelial exfoliation" (severe phenotype) | Same search set ([PMC3345282](https://pmc.ncbi.nlm.nih.gov/articles/PMC3345282)) |
| SKH‑1 hairless mouse, chronic 222 nm | 66 weeks | Safety model, no pathology | [PMID 40754947](https://pubmed.ncbi.nlm.nih.gov/40754947/) |
| Rat, multiple wavelengths | Threshold mapping | Wavelength dependence | [PMID 33749837](https://pubmed.ncbi.nlm.nih.gov/33749837/) |
| Rabbit / primate | Pitts–Tredici threshold studies | Action spectrum | [Moore 2010](https://avehjournal.org/index.php/aveh/article/download/137/106) |
| Human corneal epithelial cell lines (HCE, HCE‑2), stratified cultures, ex vivo human corneas | UVB in vitro | CPD repair, IL‑6/IL‑8, NLRP3, apoptosis | [PMC5017652](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC5017652/); [PMC7401861](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC7401861/) |

**Limitations of the models.** Rodent corneas are thinner and repair faster than human corneas, and pain, the main human symptom, is rarely measured. Genetic models (knockouts) are not used to cause the disease, but they could be used to probe the pathways involved.

---

### Key retrieved sources
- Willmann 2015, *High Alt Med Biol*, PMID 26680683 (https://www.qxmd.com/r/26680683)
- Sengillo et al. 2021, germicidal lamps, PMID 33215961 (https://pubmed.ncbi.nlm.nih.gov/33215961/)
- Welding NEISS epidemiology, PMID 35101659 (https://pubmed.ncbi.nlm.nih.gov/35101659/)
- High altitude and the eye, PMID 26107334 (https://pubmed.ncbi.nlm.nih.gov/26107334/)
- Topical anesthetic safety review, PMID 26281814 (https://pubmed.ncbi.nlm.nih.gov/26281814/)
- Far-UVC studies: PMID 33749837, PMID 40754947, PMID 39659140, PMC11913762
- Mouse UVB models: PMC3291518, PMC3565371, PMC3081794, PMC3345282
- In vitro mechanism: PMC5017652, PMC7401861
- Outbreaks: PMC4714468, PMC7941794; Taiwan photokeratoconjunctivitis study PMC11112667
- Moore et al. 2010 review (https://doaj.org/article/92cf1e8e89e84a47a9633dbcb1db6644); Cullen 2002 (doi:10.1080/10915810290169882)
- EyeWiki (https://eyewiki.aao.org/Photokeratitis); AAO (https://aao.org/eye-health/tips-prevention/snow-blindness); UIAA guidance (https://www.theuiaa.org/documents/mountainmedicine/Engl_UIAA_MedCom_Rec_No_20_Eye_problems_2010_V1-5(1).pdf); CDC/ICNIRP (https://stacks.cdc.gov/view/cdc/209312/cdc_209312_DS1.pdf); ICD‑10‑CM (https://aapc.com/codes/icd-10-codes/H16.13)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 22 |
| Resolved | 21 |
| Unresolved (possible confabulation) | 1 |
| Unverifiable | 0 |
| Quoted claims checked | 8 |
| Quoted claims found in source | 6 |
| Quoted claims **not** found in source | 2 |
| Quoted claims with nothing to check against | 2 |
| References weighed for topical relevance | 21 |
| On topic | 10 |
| Off topic | 0 |

### Unresolved references

These identifiers did not resolve to a record and may be fabricated. A lookup that failed for transport reasons is indistinguishable from one that failed because the record does not exist, so spot-check before acting on them:

- `PMC:PMC3081794` (10 mentions) - Identifier did not resolve to a record

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMC:PMC3565371` *(abstract only)*: "UVB-induced corneal injury is thought to be initiated by oxidative stress due to the localized generation of reactive oxygen species (ROS) by corneal epithelial cells"
  - closest text in source: "HSP70, reactive oxygen species (ROS) production, nuclear factor kappa-light-chain-enhancer of activated B cells (NF-κB) and protein kinase B (Akt) expression were also evaluated"
- `PMID:35101659` *(abstract only)*: "may underestimate the total number"
  - closest text in source: "CONCLUSIONS: The data suggests that number of ocular injuries related to welding has decreased significantly over the past 10 years"

### Quotes that could not be checked

There was no text to compare these against, so they are neither confirmed nor contradicted:

- `PMC:PMC3081794`: "UVB exposure causes photokeratitis, which is associated with expression of nuclear factor (NF)-κB, prostaglandin E2 (PGE2), and many other inflammatory agents"
  - Reference did not resolve, so the quote could not be checked
- `PMC:PMC10920656`: "no evidence of delayed corneal healing"
  - Reference resolved but exposes no abstract or full text to search

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 35 |
| Resolved | 35 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 0 |
| Terms whose name was checked | 1 |
| Terms named correctly | 0 |
| Terms named as a **different** term | 1 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MONDO:0001760` (2 mentions) - the report calls it "research report", "MONDO"; MONDO calls it **photokeratitis**

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `MONDO:0001760` - called "research report", "MONDO"