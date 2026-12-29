---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-6
cached: false
start_time: '2026-12-25T00:33:35.818721'
end_time: '2026-12-25T00:40:57.334157'
duration_seconds: 441.52
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Occult Macular Dystrophy
  mondo_id: MONDO:0013316
  category: Mendelian
  causal_genes: RP1L1
  omim_id: OMIM:613587
  synonyms: OCMD; OMD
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
  - claude-opus-5-6
  web_search_requests: 8
  num_turns: 29
  total_cost_usd: 1.6082915199999999
  session_id: ec5c7055-4af7-4b95-86d4-9f50836a14e1
  stop_reason: end_turn
  permission_denials: 3
  denied_tools:
  - Bash
  tool_calls: 142
  retrieval_calls: 139
  assistant_text_blocks: 2
citation_count: 34
reference_validation:
  total_references: 47
  verified: 47
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 15
  quotes_valid: 15
  relevance_assessed: 47
  on_topic: 37
  validator_version: 0.8.0
term_validation:
  total_terms: 59
  verified: 51
  not_found: 0
  obsolete: 0
  unverifiable: 6
  confabulation_rate: 0.0
  labels_checked: 49
  labels_matching: 49
  not_configured: 2
  not_configured_terms:
  - OMIM:613587
  - MGI:4354082
  service_unreachable: 5
  obsolescence_unchecked: 4
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Occult Macular Dystrophy
- **MONDO ID:** MONDO:0013316 (if available)
- **Causal gene(s):** RP1L1
- **OMIM:** OMIM:613587
- **Synonyms:** OCMD; OMD
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Occult Macular Dystrophy** covering all of the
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

Sources are mostly gathered. I'm making one last check on the mouse knockout and the penetrance data, then I'll write the report.

# Occult Macular Dystrophy (MONDO:0013316): Disease Characteristics Report

**Scope and evidence notes**
- This report covers MONDO:0013316 (occult macular dystrophy), OMIM 613587. Its causal gene is **RP1L1**, HGNC:15946 (RP1L1), OMIM gene 608581, at 8p23.1.
- "Occult macular dystrophy" (OMD) is also used clinically for patients without RP1L1 variants. I keep the two apart. RP1L1-associated OMD is often called Miyake disease.
- Most evidence comes from PubMed abstracts. Items marked † come from open full text read partly through automated extraction. Check those against the article before curating them.
- Quotes marked with quotation marks are from abstracts unless stated otherwise, and some are sentence fragments.
- Orphanet's disease page and OMIM's clinical synopsis could not be retrieved.

---

## 1. Disease Information

**Overview.** OMD is a rare inherited retinal dystrophy caused by heterozygous variants in RP1L1. It causes progressive, usually bilateral loss of central vision. The fundus and fluorescein angiogram look normal, and full-field electroretinography (ERG) is normal. Focal or multifocal ERG shows the macular dysfunction ([MONDO via OLS](https://www.ebi.ac.uk/ols4/api/ontologies/mondo/terms?obo_id=MONDO:0013316); [MedGen C3150833](https://www.ncbi.nlm.nih.gov/medgen/C3150833); PMID:20826268; PMID:40736821).

Miyake and colleagues used the term in 1996 for 13 patients from 8 families. In the 12 patients analysed, "All 12 patients showed cone sensitivity loss only in the macular area" (PMID:8909203). RP1L1 was identified as the cause in 2010 (PMID:20826268).

**Identifiers**

| Resource | Identifier | Source |
|---|---|---|
| Mondo | MONDO:0013316 (occult macular dystrophy) | OLS |
| OMIM (disease) | 613587 | MONDO xref |
| Orphanet | 247834 | MONDO xref |
| MedGen / UMLS | 462183 / C3150833 | MedGen |
| SNOMED CT | 770667002 | MedGen |
| GARD | 0017200 | MONDO xref |
| ICD-11 foundation entity | 863463706 | MONDO xref |
| HPO (as a phenotype) | HP:0030636 (Occult macular dystrophy) | OLS |
| ICD-10, MeSH | Not found in the sources retrieved | – |

**Parent terms:** MONDO:0020242 (hereditary macular dystrophy) and MONDO:0003004 (macular degeneration).

**Synonyms:** OCMD; OMD; Miyake disease (or Miyake's disease); RP1L1 maculopathy. EyeWiki reports that patients with visible fundus change may be reclassified as having RP1L1 maculopathy ([EyeWiki](https://eyewiki.org/Occult_Macular_Dystrophy)).

**A broader label.** "Occult macular dysfunction syndrome" covers macular dysfunction with a normal fundus from any cause (PMID:37895218).

**Data source type.** The information is aggregated from published family studies, retrospective cohorts, case reports and curated databases. It is not derived from electronic health records.

---

## 2. Etiology

**Primary cause.** The cause is genetic: germline heterozygous missense variants in RP1L1. In the discovery study, p.Arg45Trp and p.Trp960Arg "were detected in all affected individuals but in none of the 876 controls" (PMID:20826268; human genetic).

**RP1L1 does not explain every clinical case.** Detection rates vary by cohort:

| Cohort | RP1L1-positive | PMID |
|---|---|---|
| East Asian, normal-fundus macular dysfunction | 30/50 families (60.0%) | 37895218 |
| Chinese occult maculopathy, 2026 | 17/24 families (70.83%) | 41891770 |
| Korean | 10/19 patients (52.6%) | 23745001 |
| Japanese, 2016 | 12/21 families (57%) | 27623337 |
| Japanese exome cohort, 2025 | 33.33% of 78 pedigrees | 40450528 |

**Genetic risk factors**
- Carrying p.R45W, or a missense variant in residues 1196–1201, is the main risk factor (PMID:31028767).
- A dominant family history is typical, but penetrance is reduced (PMID:30025130).
- Other genes found in patients with the same clinical picture are CRX (1/50 families) and GUCY2D (2/50 families) (PMID:37895218).

**Age.** Expression depends on age, with onset reported from 2 to 73 years (PMID:31028767).

**Sex.** A study of non-ABCA4 macular dystrophies that included 14 RP1L1 patients found no significant sex imbalance for RP1L1 (PMID:38700873).

**Environmental risk factors.** None were found.

**Protective factors.** No genetic or environmental protective factors were found.

**Gene–environment interaction.** None is established for OMD. One study of 29 patients with CHEBI:5801 (hydroxychloroquine) retinopathy listed RP1L1 among several candidate susceptibility genes, without RP1L1-specific odds ratios in the abstract (PMID:38548946). This is hypothesis-generating and is not evidence about OMD.

---

## 3. Phenotypes

| Phenotype | HPO term | Type | Frequency and characteristics |
|---|---|---|---|
| Reduced central acuity | HP:0007663 (Reduced visual acuity) | Symptom | Main complaint in 44/51 (86.3%)†; 3/51 (5.9%) asymptomatic† (PMID:38265784) |
| Slow progression of acuity loss | HP:0007924 (Slow decrease in visual acuity) | Symptom | Declines for about 10 years, then stabilises (PMID:31725168) |
| Central scotoma | HP:0000603 (Central scotoma) | Sign | 54/76 eyes (71.1%); 96.3% bilateral; 90.7% within the central 10° (PMID:34994768) |
| Photophobia | HP:0000613 (Photophobia) | Symptom | 20/51 (39.2%)† (PMID:38265784); 5/9 (55.6%)† (PMID:32176261) |
| Colour vision defect | HP:0000551 (Color vision defect) | Sign | Red-green deficiency in 5/9 probands (55.6%)† (PMID:32176261) |
| Abnormal multifocal ERG | HP:0030468 (Abnormal multifocal electroretinogram) | Test | Defining feature; amplitudes "markedly reduced in the central 7 degrees of the fovea" (PMID:10670483) |
| Abnormal foveal OCT | HP:0030613 (Abnormal foveal morphology on macular OCT) | Imaging | Classical pattern in 30/36 (83.3%), subtle in 6/36 (PMID:31028767) |
| Retinal thinning | HP:0030329 (Retinal thinning on OCT) | Imaging | Foveal thickness 96.5 vs 133.3 µm in controls; 18/22 eyes below normal (PMID:12719092) |
| Autofluorescence change | HP:0030602 (Abnormal fundus autofluorescence imaging) | Imaging | Variable: 2 of 7 patients (PMID:21555613); 6/12 (50%)† (PMID:40172514) |
| Macular dystrophy | HP:0007754 (Macular dystrophy) | Diagnosis | "Very frequent" in HPO annotations ([HPO](https://ontology.jax.org/api/network/annotation/OMIM:613587)) |

**Features that are characteristically absent.** HPO annotates HP:0030466 (Abnormal full-field electroretinogram) and HP:0030604 (Abnormal fundus fluorescein angiography) at 0/16, both based on PMID:20826268.

**Rare or atypical findings**
- HP:0011504 (Bull's eye maculopathy): 1 of the 13 original patients (PMID:8909203).
- HP:0012231 (Serous retinal detachment): one p.S1199P case with chronic bilateral subfoveal detachment (PMID:24838559).
- HP:0007677 (Vitelliform macular lesion): one child with a homozygous variant (PMID:40236509) and one Chinese patient (PMID:39107704).

**Onset**
- The median was 25.5 years (range 2–73) in 36 East Asian participants (PMID:31028767).
- The median was 30 years (range 3–60) in 61 Japanese patients (PMID:31725168).
- HPO onset annotations are HP:0011462 (Young adult onset) 8/16, HP:0003621 (Juvenile onset) 5/16 and HP:0003596 (Middle age onset) 3/16.

**Severity**
- Median acuity was 0.65 logMAR in each eye in the first East Asian report (PMID:31028767).
- A 2025 book chapter gives a mean acuity of 20/80, with a range from 20/30 to 20/200 or worse (PMID:40736821).

**Quality of life.** I found no EQ-5D, SF-36 or vision-specific quality-of-life study in OMD. Difficulty with reading, faces and driving would be expected from central vision loss, but this is an inference.

---

## 4. Genetic and Molecular Information

**Gene and protein**
- HGNC:15946 (RP1L1); NCBI Gene 94137; UniProt Q8IWN7; MANE transcript NM_178857.6 ([HGNC](https://rest.genenames.org/fetch/symbol/RP1L1)).
- The protein is 2,400 amino acids long. It has two doublecortin domains (residues 34–118 and 152–231) and a large C-terminal repeat region ([UniProt Q8IWN7](https://rest.uniprot.org/uniprotkb/Q8IWN7.txt)).
- The gene is highly polymorphic. An early screen of 60 dominant RP probands found 38 substitutions, none judged pathogenic (PMID:12724644). Interpret rare missense variants outside the two hotspots with caution.

**Two mutational hotspots**

"Two hot spots including amino acid numbers 45 and 1196-1201 in the RP1L1 gene were confirmed in the East Asian population" (PMID:31028767).

| Feature | p.R45W | Residues 1196–1201 |
|---|---|---|
| Patients | 29 | 22 |
| Median onset | 14.0 years | 40.0 years |
| Median acuity (logMAR) | 0.70 | 0.51 |
| Severity | More severe | Milder |

Source: PMID:38265784. Survival analysis showed "a 15-year difference in vision loss (logMAR 0.22)". A separate Japanese study also linked R45W to earlier onset and more severe disease (PMID:40450528).

**Key variants**

| Variant (NM_178857.6) | ClinVar classification | Notes |
|---|---|---|
| c.133C>T, p.Arg45Trp (rs267607017) | Pathogenic/Likely pathogenic, no conflicts ([VCV000002193](https://www.ncbi.nlm.nih.gov/clinvar/variation/2193/)) | 52.4% of East Asian families (PMID:31028767) |
| c.3596C>G, p.Ser1199Cys (rs863225442) | **Conflicting** ([VCV000218161](https://www.ncbi.nlm.nih.gov/clinvar/variation/218161/)) | 23.8% of East Asian families (PMID:31028767) |
| c.3599G>T, p.Gly1200Val | Pathogenic/Likely pathogenic ([VCV004849529](https://www.ncbi.nlm.nih.gov/clinvar/variation/4849529/)) | 2/24 Chinese families (PMID:41891770) |
| c.3599G>A, p.Gly1200Asp (rs964723839) | **Conflicting** ([VCV000810254](https://www.ncbi.nlm.nih.gov/clinvar/variation/810254/)) | Reported in the German cohort (PMID:30025130) |
| p.Trp960Arg (rs267607018) | Not checked | One family in the discovery study (PMID:20826268) |

Other reported OMD variants include:
- p.G221R, p.T1194M, p.T1196I, p.G1200A and p.V1201G (PMID:27623337)
- p.S1199P (PMID:24838559)
- p.R958P (PMID:35509282)
- p.W960C (PMID:39107704)

**Population frequency of p.R45W** ([Ensembl/gnomAD](https://rest.ensembl.org/variation/human/rs267607017?pops=1;content-type=application/json))
- gnomAD exomes: 39 alleles, frequency 2.7×10⁻⁵ overall, 7.6×10⁻⁵ in East Asians and 2.7×10⁻⁵ in non-Finnish Europeans.
- gnomAD genomes: 1 allele.

**Origin.** Variants are germline. One of nine Chinese probands had a de novo RP1L1 variant. The abstract and extracted full text disagree on whether it was S1199C or R45W, so check the article (PMID:32176261).

**Functional class**
- *Dominant OMD:* the evidence favours a toxic gain of function for R45W (PMID:41555797; in vitro and computational).
- *Against simple haploinsufficiency:* heterozygous carriers of a truncating RP1L1 variant in a recessive RP family were asymptomatic: "Heterozygous individuals are asymptomatic carriers" (PMID:31833436).
- *Hotspot 1196–1201:* the mechanism is unresolved.

**Allelic disorders and recessive phenotypes**
- MONDO:0032940 (retinitis pigmentosa 88) is the recessive RP1L1 disease (OMIM 618826), often with truncating variants (PMID:23281133; PMID:30025130).
- Cone dystrophy was reported with homozygous p.S1210P (PMID:25692141).
- Biallelic OMD was reported with homozygous p.Glu1191* (PMID:38831741) and with compound heterozygous variants (PMID:38239955).

**Modifier genes**
- None is confirmed for OMD.
- RP1L1 "may modify disease phenotype" through its relationship with other photoreceptor proteins (review, PMID:32360662).
- A single patient with syndromic retinal dystrophy had heterozygous null variants in RP1L1 and C2orf71, interpreted as putative digenic inheritance (PMID:27029556).
- One patient with OMD carried both RP1L1 and KCNV2 mutations (PMID:27579568).

**Epigenetics and chromosomal abnormalities.** I found no DNA methylation, histone or large chromosomal abnormality linked to OMD. The only related signal is lower expression of the long non-coding RNA MEG3 in patient-derived cells (PMID:40450528).

---

## 5. Environmental Information

- **Environmental, occupational and lifestyle factors:** no evidence found.
- **Infectious agents:** not applicable; this is a Mendelian disorder.

---

## 6. Mechanism and Pathophysiology

### Ordered causal chain (best supported for p.R45W)

1. A heterozygous RP1L1 missense variant (p.R45W, in the first doublecortin domain) **leads to** altered contact between RP1L1 and tubulin. *Supported by molecular dynamics simulation* (PMID:41555797).
2. The altered contact **results in** abnormally strong microtubule binding, about twice wild type. *Demonstrated in live cells* (PMID:41555797).
3. R45W also **causes** mislocalisation of RP1L1 and its partner RP1. *Demonstrated in cultured cells* (PMID:40450528). That excess microtubule binding causes the mislocalisation is *inferred*.
4. These defects **lead to** instability of the photoreceptor axoneme and outer segment. *Inferred* from RP1L1 localisation and from knockout animals (PMID:19657028; PMID:33007938).
   - **Branch A:** patient-derived photoreceptor-like cells show reduced MEG3 and PI3K/Akt pathway expression and increased extracellular matrix organisation. *Demonstrated in vitro; its place in the chain is uncertain* (PMID:40450528).
   - **Branch B:** cell viability falls. *Demonstrated in vitro* (PMID:40450528).
5. Outer segment disturbance **results in** loss of the interdigitation zone and blurring of the ellipsoid zone on OCT, and lower cone density. *Observed in patients; the causal link is inferred* (PMID:26544792; PMID:31028767).
6. Cone damage in the macula **leads to** reduced focal and multifocal ERG responses. Full-field ERG stays normal because the lesion is small. *ERG findings observed; the explanation is inferred.*
7. Macular cone dysfunction **results in** reduced acuity, central scotoma, photophobia and colour deficiency.
8. Over decades, outer retinal thinning **follows**, but photoreceptors "do not become completely atrophic even at the late stage" (PMID:31725168).

**Unresolved branch.** Variants at residues 1196–1201 lie outside the doublecortin domains, in "a unique motif including six amino acids (1196-1201) downstream of the doublecortin domain" (PMID:27623337). They produce a similar OCT pattern but milder disease. How they act is unknown.

**Main open question.** Why a protein also studied in rods should cause disease limited mainly to macular cones is not explained by current evidence.

### Mechanistic detail

- **Molecular function and process:** GO:0008017 (microtubule binding); GO:0035082 (axoneme assembly); GO:0035845 (photoreceptor cell outer segment organization); GO:0045494 (photoreceptor cell maintenance); GO:0007601 (visual perception).
- **Protein dysfunction:** the variant "confers a toxic gain-of-function phenotype" (PMID:41555797). R45W changed localisation, not expression level (PMID:40450528).
- **Pathways:** GO:0043491 (phosphatidylinositol 3-kinase/protein kinase B signal transduction) was reduced in patient-derived cells (PMID:40450528).
- **Transcriptomics:** 1,242 differentially expressed genes were reported in R45W cells, 1,044 up and 198 down†. MEG3 was the most strongly reduced† (PMID:40450528).
- **Cone versus rod effects:** temporal contrast testing in a small genetically confirmed cohort found that "OMD was characterized predominantly by deterioration of L- and M-cone-cone driven function in the perifovea" and "Rod-driven functions were normal" (PMID:37342031). Some older patients in the 1996 series had borderline or abnormal macular rod sensitivity (PMID:8909203).
- **Cone loss in vivo:** adaptive optics showed cone density of 1,970 ± 884 cells/mm² at 2° from the fovea, significantly below normal, and ellipsoid zone intensity was 16% lower (PMID:26544792).
- **Immune, metabolic, proteomic, lipidomic, single-cell and spatial data:** none found for OMD.

**Cell types:** CL:0000573 (retinal cone cell) is primary; CL:0000604 (retinal rod cell) is involved later or variably.

---

## 7. Anatomical Structures Affected

- **Organ:** UBERON:0000970 (eye), specifically UBERON:0000966 (retina). No systemic involvement is described.
- **Site:** UBERON:0000053 (macula lutea) and UBERON:0001786 (fovea centralis).
- **Tissue layer:** UBERON:0001787 (photoreceptor layer of retina). One Chinese cohort noted no retinal pigment epithelium abnormality† (PMID:32176261).
- **Subcellular:** GO:0005930 (axoneme); GO:0032391 (photoreceptor connecting cilium); GO:0001750 (photoreceptor outer segment) ([UniProt](https://rest.uniprot.org/uniprotkb/Q8IWN7.txt)).
- **Parafoveal onset:** four asymptomatic carriers had parafoveal photoreceptor abnormalities. "The sparing of the central foveal photoreceptor layer accounts for the well-preserved visual acuity" (PMID:29196766).
- **Laterality:** HP:0012832 (Bilateral). Disease can look unilateral at first. One patient had a unilateral change for about 9 years (PMID:23619761), and three of five presumed unilateral cases proved bilateral (PMID:20164460).

---

## 8. Temporal Development

- **Onset:** insidious. The typical median is 25–30 years, with a range from early childhood to the eighth decade (PMID:31028767; PMID:31725168).
- **Course:** chronic and slowly progressive, then stable. "The BCVA gradually decreased for 10 years after symptom onset and was stable thereafter" (PMID:31725168).
- **Rate:** about 0.5 lines per year over a median of 3.2 years in a 2025 cohort (PMID:40172514). This may not apply to patients in the plateau phase.
- **Staging:** an OCT-based system was proposed from 61 patients in 33 families (PMID:31725168). In a later cohort, 24 OMD eyes were 4% stage I, 79% stage II and 17% stage III† (PMID:40172514).
- **Duration and severity:** among R45W patients, earlier onset tracked with worse OCT stage, but duration did not† (PMID:40450528).
- **Early detection:** multifocal ERG abnormalities preceded the typical central scotoma in 8 of 76 eyes (PMID:34994768).
- **Remission:** none described.
- **Critical window:** no trial defines one. The years before the acuity plateau are a plausible target (inference).

---

## 9. Inheritance and Population

**Epidemiology**
- No population prevalence figure was found. EyeWiki describes the epidemiology as unknown ([EyeWiki](https://eyewiki.org/Occult_Macular_Dystrophy)).
- A Japanese survey sent to 965 facilities estimated **35.8 new OMD diagnoses per year** for 2015–2019. Stargardt disease was 36.7 and Best disease 55.3 (PMID:38568448). This counts clinical diagnoses at major institutions, not population incidence or RP1L1-confirmed cases.
- RP1L1 accounted for 3.1% in a sequencing study of 1,352 maculopathy patients, where it was among the top five genes (PMID:38540785).

**Inheritance:** HP:0000006 (Autosomal dominant inheritance). Rare biallelic cases exist (Section 4).

**Penetrance:** reduced, HP:0003829 (Typified by incomplete penetrance).
- One cohort estimated 85%† (PMID:40172514).
- A Chinese study cites earlier p.R45W estimates of 38% to 85%† (PMID:32176261).
- Estimates depend on age at examination and on whether subclinical OCT or ERG changes count as affected.
- In one family, all but one of 14 p.R45W carriers had symptoms and signs (PMID:22466457).

**Expressivity:** variable in onset, acuity and laterality.

**Anticipation, mosaicism, carrier frequency:** no evidence of anticipation or germline mosaicism was found. Carrier frequency is not a useful concept for a dominant disorder; see the p.R45W allele frequency in Section 4.

**Consanguinity:** relevant to recessive RP1L1 disease, not to typical OMD.

**Founder effect:** not established. A de novo case and the variant's presence in Europeans and East Asians are compatible with recurrent mutation (inference).

**Geography**
- Most published cohorts are from Japan, China and South Korea.
- A mainly German cohort had 42 patients from 27 families, and most index patients carried p.R45W (PMID:30025130).
- Italian families are also reported (PMID:26782618; PMID:35509282).
- The concentration in East Asia may partly reflect where the disease has been studied.

**Sex ratio:** the first East Asian report included 24 males and 12 females (PMID:31028767). Another analysis found no significant imbalance (PMID:38700873).

---

## 10. Diagnostics

**No consensus diagnostic criteria were found.** In practice the diagnosis rests on five elements:

1. Progressive central vision loss.
2. A normal or near-normal fundus and fluorescein angiogram.
3. A normal full-field ERG.
4. Reduced focal or multifocal macular ERG.
5. Characteristic OCT changes, supported by RP1L1 testing.

**Electrophysiology**
- Multifocal ERG is the key test and "remains the most sensitive detection modality for occult maculopathy" (PMID:41891770).
- It was also "more reliable in detecting minimal macular dysfunction at an early stage of OMD" (PMID:22466457).
- The dysfunction lies "distal to the ganglion cells in the central retina", which helps separate OMD from optic neuropathy (PMID:10670483).

**Imaging**
- NCIT:C20828 (Optical Coherence Tomography) typically shows an absent interdigitation zone and a blurred ellipsoid zone.
- Autofluorescence is often normal (5 of 7 patients) and cannot exclude disease (PMID:21555613).
- Near-infrared reflectance showed central low-reflectance lesions in 12 of 18 eyes (PMID:32176261).
- Machine learning on OCT images classified genotype group with 75.4% accuracy (PMID:38265784). This is a research finding, not a diagnostic tool.

**Laboratory tests and biopsy:** no blood, urine or tissue biomarker was found. Biopsy is not used.

**Genetic testing**
- NCIT:C15709 (Genetic Testing). A reasonable approach, inferred from published yields, is a macular or retinal dystrophy panel or exome covering RP1L1, CRX, GUCY2D and ABCA4.
- Targeted p.R45W and exon 4 hotspot testing suits familial cases.
- About a third of families remain unsolved (17/50, 34.0%) (PMID:37895218).
- No evidence supports microarray, karyotype or FISH as first-line tests.
- Repeat expansion or mitochondrial testing is worth considering if there is ataxia or an optic neuropathy pattern (see the table below).

**Differential diagnosis**

| Condition | Distinguishing point |
|---|---|
| MONDO:0000455 (cone dystrophy) | Full-field cone ERG is abnormal |
| MONDO:0019353 (Stargardt disease), early | ABCA4 variants; flecks and autofluorescence change develop |
| MONDO:0010788 (Leber hereditary optic neuropathy) | One patient diagnosed with OMD carried m.14502T>C (PMID:38130805) |
| MONDO:0016163 (spinocerebellar ataxia 7) | Ataxia; retinal changes can mimic RP1L1-negative OMD (PMID:31269856) |
| Optic neuropathy, amblyopia, cortical or functional visual loss | Normal multifocal ERG and outer retinal OCT; listed by [EyeWiki](https://eyewiki.org/Occult_Macular_Dystrophy) |

The distinguishing features in the first, second and last rows are general clinical reasoning, not findings from an OMD comparison study.

**Diagnostic delay.** One reported patient was first referred for optic atrophy. The report states that "confirmation with genetic testing helps avoid an unnecessary and burdensome diagnostic workup" ([Retina Today, October 2025](https://retinatoday.com/articles/2025-oct/an-omd-retina-case)). I found no study measuring time to diagnosis.

**Screening.** Cascade testing of relatives is supported: "It is necessary to examine asymptomatic subjects in families with OMD" (PMID:29196766). There is no newborn or population screening.

---

## 11. Outcome and Prognosis

- **Survival:** no mortality data were found. No life-shortening effect is described, and disease is confined to the eye.
- **Visual outcome:** in 61 Japanese patients, "all of the patients had retained a vision of 1.0 logMAR", equivalent to about 20/200 (PMID:31725168). A 2026 Chinese cohort found acuity "stabilizing between 0.70 and 1.0" logMAR in most patients (PMID:41891770).
- **Structural outcome:** over 80% of patients kept at least 50% of normal retinal thickness measures for 60 years after onset (PMID:31725168).
- **Recovery:** spontaneous recovery is not described.
- **Complications:** serous retinal detachment has been reported rarely (PMID:24838559).

**Prognostic factors**

| Factor | Effect | PMID |
|---|---|---|
| p.R45W genotype | Earlier onset, worse acuity | 38265784; 40450528 |
| Residues 1196–1201 | Later onset, milder disease | 38265784 |
| Paracentral dysfunction pattern | "Mildest phenotype" | 32707201 |
| RP1L1-negative status | Photoreceptor disruption progresses little | 23745001 |

**Disability and quality of life.** No validated measures were found.

---

## 12. Treatment

**There is no proven disease-modifying treatment.** EyeWiki states: "Currently no treatment is available for patients with OMD" ([EyeWiki](https://eyewiki.org/Occult_Macular_Dystrophy)).

**Clinical trials.** A ClinicalTrials.gov search for RP1L1 returned **zero** registered studies. The first ten results for "occult macular dystrophy" were all for other macular diseases ([search](https://clinicaltrials.gov/api/v2/studies?query.term=RP1L1)).

| Approach | NCIT term | Status |
|---|---|---|
| Low vision support and rehabilitation | NCIT:C15315 (Rehabilitation); NCIT:C15747 (Supportive Care) | Reasonable standard care; no OMD-specific trial found |
| Genetic counselling | NCIT:C15240 (Genetic Counseling) | Appropriate for all families |
| Gene therapy | NCIT:C15238 (Gene Therapy) | Conceptual only |
| Small-molecule modulation of microtubule binding | – | Preclinical, in vitro |
| Intravitreal bevacizumab | – | One atypical case only |

**Notes on experimental approaches**
- *Small molecules:* low concentrations of CHEBI:17754 (glycerol) restored R45W microtubule binding to wild-type levels in vitro. The authors suggest this route "might provide a variant-specific therapeutic strategy" (PMID:41555797). It is a proof of concept, not a treatment, and I found no in vivo test.
- *Gene therapy:* rarity and uncertain gene function are cited as obstacles ([EyeWiki](https://eyewiki.org/Occult_Macular_Dystrophy)). If R45W is a toxic gain of function, adding a normal copy may not be enough, and allele-specific silencing or editing would be more logical (inference).
- *Gene size:* the roughly 7 kb mRNA (PMID:12724644) would challenge single-vector AAV delivery (inference).
- *Pathway targets:* MEG3 and PI3K/Akt have been proposed as targets† from cell data alone (PMID:40450528).
- *Bevacizumab:* the p.S1199P patient with serous detachment received intravitreal injections, with mixed acuity between eyes (PMID:24838559). This does not support use in typical OMD.

**Pharmacogenomics, cell therapy, RNA therapy, immunotherapy, surgery:** no OMD evidence was found.

---

## 13. Prevention

- **Primary prevention:** none exists for a monogenic disorder. Reproductive options depend on a confirmed familial variant.
- **Secondary prevention:** examine at-risk relatives with OCT and multifocal ERG, plus targeted genetic testing. This finds early disease but has no proven effect on outcome.
- **Tertiary prevention:** low vision support and correct labelling, which can avoid needless investigation for optic nerve or neurological disease.
- **Counselling:** each child of a heterozygous patient has a 50% chance of inheriting the variant. Reduced penetrance and variable severity mean the variant does not predict exact visual outcome. De novo cases occur, so a negative family history does not exclude OMD.
- **Prenatal or preimplantation testing:** technically possible in principle; no OMD-specific guideline was found.
- **Immunisation, prophylaxis, behavioural or public health measures:** not applicable, or no evidence found.

---

## 14. Other Species and Natural Disease

- **Naturally occurring disease:** none was found in the literature retrieved. OMIA was not searched directly, so this is not a confirmed absence.
- **Orthologues:**
  - NCBITaxon:10090 (Mus musculus): *Rp1l1*, NCBI Gene 271209. The mouse protein "lacks the C-terminal repetitive regions including the 16aa repeat found in human RP1L1" ([NCBI Gene](https://www.ncbi.nlm.nih.gov/gene/271209)).
  - NCBITaxon:7955 (Danio rerio): two one-to-many orthologues, ENSDARG00000089458 and ENSDARG00000088377 (Ensembl).
- **Conservation:** loss of the gene disrupts photoreceptor outer segments in both mouse and zebrafish (Section 15).
- **Transmission:** not applicable.

---

## 15. Model Organisms

| Model | Design | Main findings | Source |
|---|---|---|---|
| Mouse *Rp1l1* knockout (Rp1l1<tm1Jnz>) | Targeted null | Disorganised outer segments, reduced ERG, progressive photoreceptor degeneration | PMID:19657028; [MGI:4354082](https://www.informatics.jax.org/allele/MGI:4354082) |
| Zebrafish *rp1l1* mutant | CRISPR/Cas9, 16 bp deletion† | Progressive functional defects, disorganised outer segments, drusenoid deposits | PMID:33007938 |
| Patient-derived photoreceptor-like cells | R45W iPSC-derived | Lower MEG3 and PI3K/Akt, higher matrix organisation | PMID:40450528 |
| iPSC line IPSCi001-A | Heterozygous c.133C>T, 40-year-old woman | Available resource | PMID:41534124 |
| Cell lines (HEK293T, COS-7, 661W)† | R45W overexpression | Mislocalisation, reduced viability | PMID:40450528 |

**Mouse detail**
- Photoreceptor number was 60% of control at 12 months. The outer nuclear layer was about 30% thinner at 6 months and 40% thinner at 12 months. Both rod and cone electrophysiology were abnormal ([MGI](https://www.informatics.jax.org/allele/MGI:4354082)).
- Degeneration was "less severe and slower than in Rp1-/- mice". Rp1 and Rp1l1 act together in outer segment formation (PMID:19657028).
- MGI lists no strains available through IMSR.

**Zebrafish detail**
- At 6 months, the rod-dominated b-wave was 57.9% lower. By 12 months, responses were lower at all intensities† (PMID:33007938).

**How well the models match OMD**
- They support a role for RP1L1 in photoreceptor structure and survival.
- The animal models are loss-of-function, whereas OMD is dominant and R45W appears to be gain-of-function. They may fit recessive RP1L1 disease better than OMD.
- Mice lack a macula, and neither model shows the cone-selective, macula-limited pattern.
- Overexpression in non-photoreceptor cells can create artefacts, a limitation the authors acknowledge† (PMID:40450528).
- I found no published R45W knock-in animal. This is probably the most important missing model.

---

## Key Gaps for Curators

1. Population prevalence is unknown.
2. The mechanism of the 1196–1201 hotspot is unknown.
3. No in vivo model of dominant OMD was found.
4. S1199C and G1200D have conflicting ClinVar classifications despite repeated reports in patients.
5. No quality-of-life data or registered RP1L1 trials were found.
6. "OMD" cohorts in the literature mix RP1L1-positive and RP1L1-negative patients. Annotate frequencies from genetically confirmed cohorts where possible, such as PMID:31028767, PMID:34994768 and PMID:38265784.

---

## Principal References

| PMID | First author, year | Contribution |
|---|---|---|
| [8909203](https://pubmed.ncbi.nlm.nih.gov/8909203/) | Miyake, 1996 | Clinical definition |
| [10670483](https://pubmed.ncbi.nlm.nih.gov/10670483/) | Piao, 2000 | Multifocal ERG |
| [19657028](https://pubmed.ncbi.nlm.nih.gov/19657028/) | Yamashita, 2009 | Knockout mouse |
| [20826268](https://pubmed.ncbi.nlm.nih.gov/20826268/) | Akahori, 2010 | Gene discovery |
| [23281133](https://pubmed.ncbi.nlm.nih.gov/23281133/) | 2013 | RP1L1 disease spectrum |
| [27623337](https://pubmed.ncbi.nlm.nih.gov/27623337/) | Fujinami, 2016 | Second hotspot |
| [30025130](https://pubmed.ncbi.nlm.nih.gov/30025130/) | Zobor, 2018 | German cohort |
| [31028767](https://pubmed.ncbi.nlm.nih.gov/31028767/) | Fujinami, 2019 | East Asian report 1 |
| [31725168](https://pubmed.ncbi.nlm.nih.gov/31725168/) | Nakamura, 2019 | OCT staging and course |
| [32176261](https://pubmed.ncbi.nlm.nih.gov/32176261/) | Wang, 2020 | Chinese cohort |
| [33007938](https://pubmed.ncbi.nlm.nih.gov/33007938/) | Noel, 2020 | Zebrafish model |
| [34994768](https://pubmed.ncbi.nlm.nih.gov/34994768/) | Ahn, 2022 | Visual fields |
| [37895218](https://pubmed.ncbi.nlm.nih.gov/37895218/) | Fujinami-Yokokawa, 2023 | Genetic heterogeneity |
| [38265784](https://pubmed.ncbi.nlm.nih.gov/38265784/) | Fujinami-Yokokawa, 2024 | Genotype–phenotype |
| [38568448](https://pubmed.ncbi.nlm.nih.gov/38568448/) | Ueno, 2024 | Japanese survey |
| [40172514](https://pubmed.ncbi.nlm.nih.gov/40172514/) | Antropoli, 2025 | RP1L1 retinopathy cohort |
| [40450528](https://pubmed.ncbi.nlm.nih.gov/40450528/) | Pan, 2025 | R45W cell mechanisms |
| [41555797](https://pubmed.ncbi.nlm.nih.gov/41555797/) | Ye, 2026 | Microtubule gain of function |
| [41891770](https://pubmed.ncbi.nlm.nih.gov/41891770/) | Jiang, 2026 | Chinese occult maculopathy |

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 47 |
| Resolved | 47 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 15 |
| Quoted claims found in source | 15 |
| Quoted claims **not** found in source | 0 |
| References weighed for topical relevance | 47 |
| On topic | 37 |
| Off topic | 0 |

All extracted references resolved successfully.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 59 |
| Resolved | 51 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 6 |
| Not in the configured ontologies | 2 |
| Terms whose name was checked | 49 |
| Terms named correctly | 49 |
| Terms named as a **different** term | 0 |

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `OMIM:613587` (2 mentions)
- `MGI:4354082` (4 mentions)

### Terms the ontology service could not be reached for

5 term(s) could not be checked because the ontology service was unreachable (a timeout, 5xx, 408 or 429), not because anything looks wrong with them. Re-run when the service is reachable -- the label cache resumes, so only the unresolved terms are retried:

- `HP:0000613` (1 mention)
- `HP:0000551` (1 mention)
- `HP:0030604` (1 mention)
- `HP:0003621` (1 mention)
- `GO:0045494` (1 mention)

### Terms whose obsolescence could not be checked

4 term(s) resolved, so they exist, but the ontology service was unreachable for the deprecation check -- treat their obsolescence as unknown rather than clean, and re-run to confirm:

- `HP:0011504` (1 mention)
- `HP:0012231` (1 mention)
- `NCIT:C15238` (1 mention)
- `NCBITaxon:10090` (1 mention)

51 of 59 terms resolved to a current term; the rest could not be looked up either way.