---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-11-29T20:09:06.545631'
end_time: '2026-11-29T20:13:17.230942'
duration_seconds: 250.69
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Fasciolopsiasis
  mondo_id: MONDO:0004672
  category: Infectious Disease
  causal_genes: not recorded
  omim_id: not recorded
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
  web_search_requests: 9
  num_turns: 15
  total_cost_usd: 0.8446308049999999
  session_id: 2175f33f-ef40-42a0-8b91-04f1cdbd2e11
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 27
  retrieval_calls: 25
  assistant_text_blocks: 2
citation_count: 16
reference_validation:
  total_references: 40
  verified: 40
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 3
  quotes_valid: 3
  relevance_assessed: 40
  on_topic: 30
  validator_version: 0.8.0
term_validation:
  total_terms: 29
  verified: 25
  not_found: 0
  obsolete: 1
  unverifiable: 3
  confabulation_rate: 0.0
  labels_checked: 8
  labels_matching: 6
  labels_mismatched: 1
  mislabelled_terms:
  - term_id: MONDO:0004672
    reported_labels:
    - MONDO
    ontology_label: fasciolopsiasis
  labels_variant: 1
  obsolete_terms:
  - term_id: CHEBI:8348
    ontology_label: CHEBI_8348
    replaced_by: CHEBI:258351
  service_unreachable: 3
  obsolescence_unchecked: 1
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Fasciolopsiasis
- **MONDO ID:** MONDO:0004672 (if available)
- **Causal gene(s):** not recorded
- **OMIM:** not recorded
- **Synonyms:** not recorded
- **Category:** Infectious Disease

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Fasciolopsiasis** covering all of the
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

Still gathering sources. PubMed pages are blocked by a cookie gate, so I'm switching to Europe PMC to get PMIDs and abstract quotes.

# Fasciolopsiasis (MONDO:0004672): Disease Characteristics Report

**How this report was scoped:** Fasciolopsiasis is an infectious disease caused by the intestinal fluke *Fasciolopsis buski*. **No human gene causes it, and none is recorded for it.** I followed the MONDO ID you supplied (MONDO:0004672) but could not open the MONDO record itself during this session.

**Sources and limits:**
- PubMed pages were blocked by a cookie gate. PMIDs and abstract quotes come from the Europe PMC API and from web searches.
- Quotes are exact unless marked otherwise.
- Records marked "[record summary only]" were seen only as summarised listings. Their abstracts were not read word for word.
- No ontology ID (HPO, GO, CL, UBERON, NCIT, CHEBI, NCBITaxon) was checked against its ontology. Treat all of them as suggestions to verify.

---

## 1. Disease Information

**Overview.** Fasciolopsiasis is a neglected foodborne zoonosis. The trematode *F. buski* lives in the small intestine of people and pigs.
- Saikia et al. 2022 (EID, PMID 35608841): "The foodborne intestinal trematode Fasciolopsis buski causes the neglected zoonotic disease fasciolopsiasis."
- Wu et al. 2020 (PMID 32959769) call it the largest intestinal fluke among the zoonotic trematodes and say it is found mainly in Southeast Asia, including China ([PMC7695077](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC7695077/)).
- Zhou et al. 2025 (PMID 40550060): it "usually parasitizes the duodenum and jejunum in humans."

**Identifiers**

| Resource | Identifier | Status |
|---|---|---|
| MONDO | MONDO:0004672 | As given by you; record not opened |
| ICD-10 / ICD-10-CM | **B66.5** Fasciolopsiasis. Inclusion terms: "Infection due to Fasciolopsis buski", "Intestinal distomiasis" | Confirmed ([NHS ICD-10 browser](https://classbrowser.nhs.uk/ICD-10-5TH-Edition/vol1/block-b65-b83.htm); [AAPC](https://aapc.com/codes/icd-10-codes/B66.5)) |
| MeSH | No descriptor of its own. "Fasciolopsiasis" is an entry term under **Trematode Infections, D014201** (concept M0021866) | Per search summary ([MeSH D014201](https://meshb.nlm.nih.gov/record/ui?ui=D014201)) |
| OMIM | Not applicable (not a Mendelian disease) | — |
| Orphanet, ICD-11 | Not found | — |

**Synonyms:** intestinal distomiasis; *Fasciolopsis buski* infection; giant intestinal fluke infection.

**Source type:** Everything here is disease-level material: reviews, case series, field trials and CDC or Merck Manual summaries. None of it comes from EHR data.

## 2. Etiology

**Cause.** Infection with *F. buski* (Trematoda: Fasciolidae).
- People are infected by eating raw or undercooked aquatic plants that carry encysted larvae (metacercariae) (CDC, [About Fasciolopsis](https://www.cdc.gov/fasciolopsis/about/)).
- Ridha et al. 2021 (PMID 34903937): "Fasciolopsiasis occurs when contaminated raw or undercooked aquatic plants are consumed."
- The CDC states that Fasciolopsis is not transmitted directly from person to person ([CDC FAQ](https://www.cdc.gov/parasites/fasciolopsis/faqs.html)).

**Risk factors**
- **Genetic:** none known. No GWAS, ClinVar or susceptibility-locus data exist.
- **Environmental and behavioural:**
  - Eating raw water plants (water chestnut, water caltrop and similar).
  - Pig rearing next to ponds where plants grow, and faecal contamination of those ponds. The CDC names pigs as a major reservoir ([CDC FAQ](https://www.cdc.gov/parasites/fasciolopsis/faqs.html)).
  - Poverty and poor sanitation. Achra et al. 2015 (PMID 26068336) describe a Bihar focus "with a very high prevalence due to poverty."
  - Childhood. School-age children carry the highest burden (see §9).

**Protective factors**
- Thoroughly cooking aquatic plants, and not feeding raw plants to pigs ([CDC FAQ](https://www.cdc.gov/parasites/fasciolopsis/faqs.html)).
- Boiling water chestnut for 1–2 minutes is reported to be protective (Weng 1989, PMID 2805255 [record summary only]).
- No genetic protective factors are known.

**Gene–environment interaction:** No data.

## 3. Phenotypes

Most infections are light and cause no symptoms. In heavy infections, symptoms typically start 30–60 days after exposure ([Merck Manual](https://www.merckmanuals.com/professional/infectious-diseases/trematodes-flukes/fasciolopsiasis); [CDC DPDx](https://www.cdc.gov/dpdx/fasciolopsiasis/)).

The main quantified series is Saurabh et al. 2017 (PMID 29405148, 56 children, India): "Persistent diarrhoea (85.71%) was the most common presentation, whereas anaemia (71.42%) was the most common sign."

| Phenotype | Type | Frequency / note | Suggested HPO term |
|---|---|---|---|
| Chronic or persistent diarrhoea | Symptom | 85.7% in a paediatric series (PMID 29405148) | HP:0002028 Chronic diarrhea |
| Anaemia | Lab / sign | 71.4% (PMID 29405148). Vitamin B12 deficiency is also described (Merck) | HP:0001903 Anemia |
| Abdominal pain | Symptom | Heavy infections (CDC; PMID 19624087) | HP:0002027 Abdominal pain |
| Nausea and vomiting; adult worms in vomitus | Symptom | Heavy infections (CDC; Naher 2013, PMID 23715369) | HP:0002018 Nausea; HP:0002013 Vomiting |
| Fever | Sign | Heavy infections (CDC) | HP:0001945 Fever |
| Malnutrition / failure to thrive | Sign | 13 of 14 Bihar children moderately or severely malnourished (PMID 35608841) | HP:0004395 Malnutrition; HP:0001508 Failure to thrive |
| Oedema, ascites, anasarca (from protein loss) | Sign | Severe cases (Merck; PMID 19624087) | HP:0000969 Edema; HP:0001541 Ascites; HP:0012387 Anasarca (verify ID) |
| Hypoalbuminaemia | Lab | Inferred from the protein-loss mechanism; not directly quantified | HP:0003073 Hypoalbuminemia |
| Intestinal obstruction | Sign / complication | Heavy infections (CDC; PMID 32959769) | HP:0005214 Intestinal obstruction |
| Mucosal ulceration | Pathology | (Merck; PMID 19624087) | HP:0002583 Colitis is not appropriate; use "small intestinal ulcer" (term to verify) |
| Peripheral eosinophilia | Lab | "may be present" (MSD Manual) | HP:0001880 Eosinophilia |
| Malabsorption | Sign | Severe cases (Merck) | HP:0002024 Malabsorption |

- **Onset and course:** mostly childhood. Symptoms begin subacutely and persist chronically while the worms remain; the adults live about one year (Merck).
- **Severity:** scales with worm burden.
- **Quality of life:** no EQ-5D or SF-36 data exist. The main burden is growth faltering and malnutrition in children (PMID 35608841).

## 4. Genetic/Molecular Information

**Host genetics:** Not applicable. No human causal genes, pathogenic variants, modifier genes, epigenetic findings or chromosomal abnormalities are known. ClinVar, gnomAD and COSMIC have no relevant data.

**Pathogen genomics** (relevant to diagnostics and drug-target work):
- **Draft genome and transcriptome:** Biswal et al. 2018, *PLoS ONE* ([PMC6191129](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC6191129/); PMID not retrieved). Transcriptome reads assembled into 30,677 unigenes, and 12,380 genes were annotated.
- **Comparative genome:** Choi et al. 2020, *Mol Biol Evol* (PMID not retrieved). The *F. buski* assembly is 748 Mb, with 11,218–12,647 protein-coding genes across the compared fasciolids and 91.5–93.0% BUSCO completeness. The assembly is GCA_008360955.1 ([WormBase ParaSite](https://release-18.parasite.wormbase.org/Fasciolopsis_buski_prjna284521/Info/Index)).
- **Mitochondrial genome:** Ma et al. 2017 (PMID 28228149): "The complete mt genome sequence of F. buski from China is 14,833 bp, with 36 genes." The authors add: "F. buski from China and India may represent distinct taxa." A second mitochondrial genome of 14,118 bp is reported by Biswal 2013 (PMID 24255820) [record summary only].
- **rDNA ITS markers:**
  - Prasad 2007 (PMID 17712571): "the ITS sequences are not stage specific."
  - Prasad 2011 (PMID 21544167) designed "species-specific primers that can unequivocally discriminate one species from another."

## 5. Environmental Information

- **Infectious agent:** *Fasciolopsis buski*, phylum Platyhelminthes, class Trematoda, family Fasciolidae. I did not retrieve its NCBI Taxonomy ID; look it up in NCBI Taxonomy.
- **Snail intermediate hosts:** small planorbid snails of the genera *Hippeutis* and *Segmentina* ([CDC DPDx](https://www.cdc.gov/dpdx/fasciolopsiasis/)). *Indoplanorbis exustus* has been reported as a new intermediate host in Vietnam (Ha 2009, PMID 19827511).
- **Vehicle:** aquatic plants such as water caltrop, water chestnut and water hyacinth carry the metacercariae.
- **Lifestyle:** eating raw plants (including peeling them with the teeth) and using pig or human faeces to fertilise ponds.
- **Toxins and occupation:** none relevant.

## 6. Mechanism / Pathophysiology

**Causal chain** (from CDC DPDx, the Merck Manual and the case reports cited; much of it is inferred from clinicopathological descriptions, not experiments)

1. **Ingestion:** eating metacercariae on raw aquatic plants **leads to** excystation in the duodenum.
2. **Maturation:** juveniles attach to the wall of the duodenum and jejunum and **develop into adults in about 3 months** ([CDC](https://www.cdc.gov/dpdx/fasciolopsiasis/)).
3. **Mucosal injury:** adults attach by their ventral sucker and **result in** mechanical mucosal injury, inflammation, ulceration and sometimes abscess (Merck).
4. Mucosal injury then branches three ways:
   - **4a. Ulceration and inflammation lead to** abdominal pain, diarrhoea, eosinophilia and occasionally bleeding (eosinophilia is inferred to be a Th2-type response; no human immunology data exist).
   - **4b. Damage to the absorptive surface results in** malabsorption and protein-losing enteropathy, which **leads to** hypoalbuminaemia, oedema, ascites and anasarca, plus vitamin B12 deficiency and anaemia (Merck). The mechanism is inferred.
   - **4c. A heavy worm mass leads to** obstruction. Bhattacharjee 2009 (PMID 19624087) describes perforation in a child, and Wu 2020 (PMID 32959769) reviews intussusception and obstruction needing surgery. Biliary migration is rare (PMID 40550060).
5. **Systemic effects:** chronic protein and micronutrient loss **result in** malnutrition and growth faltering in children (PMID 35608841).
6. **Absorption of toxic worm metabolites** has historically been proposed as a cause of systemic symptoms. This is unproven.

**Pathways, profiling and advanced technologies.** No human transcriptomic, proteomic, metabolomic, single-cell or CRISPR data exist. What exists is parasite-side work:
- Tegument ultrastructure: Roy 1996 (PMID 8801558) [record summary only for the related Roy 2009 study].
- Parasite NADPH-diaphorase activity: Tandon 2001 (PMID 11595572) [record summary only].

**Suggested terms (to verify)**

| Kind | Suggested term | ID |
|---|---|---|
| GO process | inflammatory response | GO:0006954 |
| GO process | eosinophil activation | GO:0043307 |
| GO process | type 2 immune response | GO:0042092 |
| GO process | intestinal absorption | GO:0050892 |
| Cell type (CL) | enterocyte | CL:0000584 |
| Cell type (CL) | eosinophil | CL:0000771 |
| Cell type (CL) | goblet cell | CL:0000160 |

## 7. Anatomical Structures Affected

- **Primary organs:** small intestine, mainly the duodenum and jejunum.
  - UBERON:0002114 duodenum
  - UBERON:0002115 jejunum
  - UBERON:0002108 small intestine
- **Rare sites:** stomach, biliary tract (PMID 40550060), appendix (Cao 2015, PMID 25780318 [record summary only]).
- **Secondary effects:** peritoneal cavity (ascites); body-wide oedema; blood (anaemia).
- **Body system:** digestive.
- **Tissue and cell level:** intestinal mucosa and epithelium (UBERON:0001277 intestinal epithelium), with enterocytes and eosinophils involved.
- **Subcellular level:** not applicable.
- **Lateralization:** not applicable.

## 8. Temporal Development

- **Onset:** the prepatent period to adulthood is about 3 months. Symptoms in heavy infections appear 30–60 days after exposure. Onset is subacute to insidious.
- **Course:** chronic for as long as the worms survive (adults live about 1 year). Reinfection is common in endemic areas.
- **Stages:** no formal staging. Clinically, infection runs from light and asymptomatic to heavy with complications.
- **Remission:** treatment is curative. Spontaneous clearance is presumed once adults die, but this is not documented.
- **Critical period:** childhood. Malnutrition accumulates over this period, so early treatment matters most.

## 9. Inheritance and Population

**Genetic parameters:** Not applicable. Inheritance, penetrance, founder effects and carrier frequency do not apply to this infection.

**Global burden.** One review estimates about 10 million infections worldwide. I could not trace that figure to a primary source.
- Mas-Coma 2005 (PMID 16150452): "Fasciolopsiasis has become a re-emerging infection in recent years" and "still remains a public health problem in many endemic areas despite sustained WHO control programmes."
- Siles-Lucas 2021 (PMID 33278757): "The incidence of these trematodiases is underestimated due to under-reporting."

**Geographic distribution:** South and Southeast Asia ([CDC](https://www.cdc.gov/parasites/fasciolopsis/faqs.html)).

| Country | Finding | Source |
|---|---|---|
| India (Assam, Bihar, Delhi, Meghalaya, Uttar Pradesh) | Human and pig infection documented | PMID 35608841 |
| Bangladesh | "endemic focus ... to the south and the east of Dacca District" | Gilman 1982, PMID 7102914 |
| Bangladesh | Infection rate 36.2% | Rahman 1981, PMID 7194380 [record summary only] |
| Indonesia (Hulu Sungai Utara, South Kalimantan) | 148 of 548 people positive in 1985/86; up to 79.1% of elementary pupils | PMID 34903937 |
| Thailand | 10.7% of 816 schoolchildren infected | PMID 6635761 |
| Laos | 33.7% prevalence | Quang 2008, PMID 19359231 [record summary only] |
| China, Taiwan, Vietnam, Nepal | Endemic; Nepal autochthonous transmission "confirmed for the first time" | Ma 2017, PMID 28228149; Lee 1989, PMID 2778869; Le 2004, PMID 15024930; Ha 2009, PMID 19827511; Sah 2019, PMID 31284353 |
| Malaysia | First case report | PMID 15916055 [record summary only] |

- **Age:** mainly school-age children. The Bihar series covered ages 3–12 (PMID 35608841), and Graczyk 2001 describes focal disease in school-age children (PMID 11199855 [record summary only]).
- **Sex ratio:** no robust data retrieved.

## 10. Diagnostics

- **Stool microscopy (reference standard):** detects the eggs, which are ellipsoidal, operculated, 130–150 × 60–90 µm, and unembryonated ([CDC DPDx](https://www.cdc.gov/dpdx/fasciolopsiasis/)). Concentration methods help in light infections.
  - **Pitfall:** the eggs cannot be reliably told apart from *Fasciola hepatica* or *F. gigantica* eggs (DPDx).
- **Adult worms:** may be seen in stool or vomitus (PMID 23715369). Adults are large, about 2–7.5 cm (DPDx).
- **Endoscopy:** can show attached flukes in the duodenum (Jha 2020, PMID 32280779 [record summary only]) or in the biliary tree at ERCP (PMID 40550060).
- **Molecular:** ITS2 species-specific PCR primers exist (PMID 21544167), but they are a research tool, not routine diagnostics.
- **Supporting labs:** blood count (eosinophilia, anaemia), serum albumin, vitamin B12.
- **Imaging:** barium studies, ultrasound or CT for obstruction or intussusception (case reports; PMID 32959769).
- **Serology:** no validated test.
- **Genetic testing and omics diagnostics:** not applicable.

**Differential diagnosis** (distinguishing features need confirmation):
- Fascioliasis: eggs look the same, but the disease is hepatobiliary and serology is available.
- Echinostomiasis: smaller eggs; coinfection reported (PMID 35608841).
- Heterophyid infections.
- Hookworm and ascariasis (coinfection with *Ascaris* reported, PMID 35608841).
- Giardiasis.
- Other causes of protein-losing enteropathy.

**Screening:** stool surveys of schoolchildren in endemic foci. No formal programme guideline was retrieved.

## 11. Outcome/Prognosis

- **Prognosis:** good with treatment.
  - All 14 Bihar children "were cured and discharged" (PMID 35608841).
  - Cure rates were 100% in the praziquantel trials (PMIDs 6635761, 6542398).
- **Mortality:** rare. Deaths are linked to heavy infections with obstruction, perforation or severe malnutrition and anasarca (case reports, PMIDs 19624087 and 32959769). No population mortality figures or disease-specific GBD estimates were found.
- **Morbidity:** chronic diarrhoea, anaemia and childhood malnutrition.
- **Prognostic factors:** worm burden, nutritional status and complications.
- **Biomarkers and QoL data:** none.

## 12. Treatment

**Pharmacotherapy**

**Praziquantel** (anthelmintic; disrupts tegumental calcium homeostasis; CHEBI:8348; NCIT term "Praziquantel", ID to verify). It is the drug of choice.
- Bunnag 1983 (PMID 6635761) and Harinasuta 1984 (PMID 6542398): "Cure rates in all regimens were 100%" with single doses of 15, 25 or 40 mg/kg. Side effects increased with dose. The authors "recommend a single dose of 15 mg/kg of praziquantel at bed time."
- Treated worms showed "Large blisters ... on the tegument of F. buski passed in feces" (PMID 6635761).
- **Regimens differ between sources:**

| Source | Regimen |
|---|---|
| CDC | 75 mg/kg/day in 3 divided doses for 1 day; FDA-approved drug but investigational for this use ([CDC clinical care](https://cdc.gov/fasciolopsis/hcp/clinical-care/index.html)) |
| Bihar practice | 25 mg/kg three times a day (PMID 26068336) |
| Indonesia | Single 30 mg/kg dose (PMID 34903937) |

**Alternatives:**
- Nitazoxanide (used in an Indian series, PMID 29405148).
- Older drugs: tetrachloroethylene (Rabbani 1985, PMID 4082261 [record summary only]), niclosamide and dichlorophen (Idris 1980, PMID 7381983 [record summary only]).

**Pharmacogenomics:** no data.

**Advanced therapeutics** (gene, cell, RNA, targeted therapies, immunotherapy): not applicable.

**Surgery:** for obstruction, intussusception, perforation, appendicitis or biliary disease. Wu 2020 (PMID 32959769): "some infected patients need surgical intervention." ERCP extraction has been used for biliary flukes (PMID 40550060).

**Supportive care:** nutritional rehabilitation (PMID 35608841); iron and B12 replacement; correction of fluid and protein deficits.

**Experimental:**
- No registered clinical trials were found.
- In vitro, plant-derived compounds have been tested. Kar 2002 (PMID 12243779): genistein "cause[s] flaccid paralysis." Roy 2009 (PMID 23129888) tested *Alpinia nigra* extract against praziquantel.

**Suggested NCIT terms:** Praziquantel; Nitazoxanide; Anthelmintic Agent; Surgical Procedure; Endoscopic Retrograde Cholangiopancreatography; Nutritional Support. All IDs need verification.

## 13. Prevention

- **Primary prevention:**
  - Cook or boil aquatic plants before eating them.
  - Stop faecal contamination of plant-growing ponds.
  - Do not feed raw plants to pigs ([CDC FAQ](https://www.cdc.gov/parasites/fasciolopsis/faqs.html)).
- **Secondary prevention:** stool screening and treatment of schoolchildren in endemic foci. The Indonesian review criticises single-dose praziquantel "without further observation" (PMID 34903937).
- **Tertiary prevention:** nutritional rehabilitation; early treatment of heavy infections to prevent obstruction.
- **Public health:** sanitation, health education, snail control, and treating or confining pigs. A Taiwan control study exists (PMID 2778869 [record summary only]). A One Health approach is implied by the pig reservoir. Saikia 2022: "proper diagnostic methods and surveillance are urgently needed."
- **Not applicable or not available:** vaccines, chemoprophylaxis, genetic screening and genetic counselling.

## 14. Other Species / Natural Disease

- **Natural definitive hosts:** pigs (*Sus scrofa domesticus*) are the major reservoir, plus humans. Pig infection is documented in Assam (PMID 35608841), Jiangxi, China (Ma 2017, PMID 28228149) and Vietnam (Ha 2009, PMID 19827511: "the porcine parasite is encountered everywhere"). Other mammals have been reported but this is not verified here.
- **Snail intermediate hosts:**
  - *Segmentina*, *Hippeutis* (CDC) and *Indoplanorbis* (PMID 19827511).
  - Gilman 1982 (PMID 7102914): "snail strain variation is unlikely to be a barrier to F. buski transmission."
  - Graczyk 2000 (PMID 10780742) reports the snail histopathology is confined to the ovotestis [record summary only].
- **Zoonotic potential:** high. The pig–plant–human cycle sustains transmission, but transmission is indirect, via plants, not direct contact.
- **Comparative biology:** related to *Fasciola* spp. (Fasciolidae), which share snail hosts and plant-borne transmission (Mas-Coma 2005, PMID 16150452). Pathology in pigs is generally mild unless burdens are heavy (not verified in detail).
- **Not applicable:** breed predispositions, OMIA entries, orthologous genes.

## 15. Model Organisms

- **No laboratory model of human fasciolopsiasis was retrieved.**
- **Pigs:** naturally infected pigs are the main source of adult worms for research (PMIDs 17712571, 28228149).
- **Snails:** experimental snail infections are used to study larval development (PMID 10780742).
- **In vitro:** adult worm cultures are used to screen anthelmintics (PMIDs 12243779, 23129888; Probert 1981, PMID 7264272 [record summary only]).
- **Limitations:** no small-animal model reproduces human intestinal disease, malnutrition or immunology.
- **Not applicable:** genetic models (knockout or transgenic), MGI and IMPC resources.

---

### Key evidence (PMIDs)

| Topic | PMIDs |
|---|---|
| Reviews | 16150452, 33278757, 34903937, 32959769 |
| Case series and epidemiology | 35608841, 29405148, 26068336, 7102914, 31284353 |
| Treatment | 6635761, 6542398 |
| Pathogen genome | 28228149; plus PMC6191129 (Biswal 2018) |
| Complications | 19624087, 40550060 |

**Sources used:**
- [CDC About Fasciolopsis](https://www.cdc.gov/fasciolopsis/about/)
- [CDC FAQ](https://www.cdc.gov/parasites/fasciolopsis/faqs.html)
- [CDC DPDx](https://www.cdc.gov/dpdx/fasciolopsiasis/)
- [CDC Clinical Care](https://cdc.gov/fasciolopsis/hcp/clinical-care/index.html)
- [Merck Manual](https://www.merckmanuals.com/professional/infectious-diseases/trematodes-flukes/fasciolopsiasis)
- [MSD Manual](https://www.msdmanuals.com/professional/infectious-diseases/trematodes-flukes/fasciolopsiasis)
- [PMC8654757](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC8654757/) (Ridha 2021, Indonesia review)
- [PMC7695077](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC7695077/) (Wu 2020, surgical review)
- [PMC9155878](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC9155878/) (Saikia 2022, India)
- [PMC6191129](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC6191129/) (Biswal 2018, genome)
- [WormBase ParaSite](https://release-18.parasite.wormbase.org/Fasciolopsis_buski_prjna284521/Info/Index)
- [NHS ICD-10 browser](https://classbrowser.nhs.uk/ICD-10-5TH-Edition/vol1/block-b65-b83.htm)
- [AAPC ICD-10-CM B66.5](https://aapc.com/codes/icd-10-codes/B66.5)
- [MeSH D014201](https://meshb.nlm.nih.gov/record/ui?ui=D014201)
- [PubMed 16150452](https://pubmed.ncbi.nlm.nih.gov/16150452)
- [Europe PMC REST API](https://www.ebi.ac.uk/europepmc/webservices/rest/search)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 40 |
| Resolved | 40 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 3 |
| Quoted claims found in source | 3 |
| Quoted claims **not** found in source | 0 |
| References weighed for topical relevance | 40 |
| On topic | 30 |
| Off topic | 0 |

All extracted references resolved successfully.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 29 |
| Resolved | 25 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 1 |
| Unverifiable | 3 |
| Terms whose name was checked | 8 |
| Terms named correctly | 6 |
| Terms named as a **different** term | 1 |
| Terms whose name is worth a second look | 1 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MONDO:0004672` (3 mentions) - the report calls it "MONDO"; MONDO calls it **fasciolopsiasis**

### Obsolete terms

These terms are real but deprecated. Citing one is not a fabrication; it does mean the report is naming something the ontology has retired:

- `CHEBI:8348` (CHEBI_8348) (1 mention) - replaced by `CHEBI:258351`

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `CL:0000584` (1 mention) - the report calls it "enterocyte"; CL calls it **mature enterocyte**, and lists "enterocyte" among its other names

### Terms the ontology service could not be reached for

3 term(s) could not be checked because the ontology service was unreachable (a timeout, 5xx, 408 or 429), not because anything looks wrong with them. Re-run when the service is reachable -- the label cache resumes, so only the unresolved terms are retried:

- `HP:0002028` (1 mention)
- `HP:0001903` (1 mention)
- `HP:0002018` (1 mention)

### Terms whose obsolescence could not be checked

1 term(s) resolved, so they exist, but the ontology service was unreachable for the deprecation check -- treat their obsolescence as unknown rather than clean, and re-run to confirm:

- `HP:0002027` (1 mention)