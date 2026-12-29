---
provider: claude_code
model: claude-haiku-5-5, claude-opus-4-8
cached: false
start_time: '2026-12-24T00:03:59.998575'
end_time: '2026-12-24T00:11:54.711238'
duration_seconds: 474.71
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: PPFIA3-Related Neurodevelopmental Disorder
  mondo_id: MONDO:1040014
  category: Mendelian
  causal_genes: PPFIA3
  omim_id: OMIM:621122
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
  web_search_requests: 19
  num_turns: 33
  total_cost_usd: 2.17259283
  session_id: 60b5f860-18a1-4548-a9b6-c3b5881b98c2
  stop_reason: end_turn
  permission_denials: 4
  denied_tools:
  - Bash
  - Read
  tool_calls: 44
  retrieval_calls: 40
  assistant_text_blocks: 9
citation_count: 28
reference_validation:
  total_references: 11
  verified: 11
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 2
  quotes_valid: 2
  relevance_assessed: 11
  on_topic: 5
  validator_version: 0.8.0
term_validation:
  total_terms: 18
  verified: 15
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 11
  labels_matching: 9
  labels_mismatched: 1
  mislabelled_terms:
  - term_id: HP:0002167
    reported_labels:
    - Neurodevelopmental delay with speech involvement
    ontology_label: Abnormal speech pattern
  labels_variant: 1
  not_configured: 2
  not_configured_terms:
  - DOID:0070823
  - MGI:1924037
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** PPFIA3-Related Neurodevelopmental Disorder
- **MONDO ID:** MONDO:1040014 (if available)
- **Causal gene(s):** PPFIA3
- **OMIM:** OMIM:621122
- **Synonyms:** not recorded
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **PPFIA3-Related Neurodevelopmental Disorder** covering all of the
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

Let me fetch the primary paper and key database entries in detail.

PMC is bot-blocked. Let me retrieve the full text via Europe PMC and the UCL open PDF.

Europe PMC endpoint returned a transient 500. Let me try the UCL open-access PDF and the Europe PMC article page.

The proxy is refusing full-text fetches. WebSearch is working reliably, so let me gather specific data through targeted searches, and try a couple of fetchable database pages.

The medRxiv preprint and Cell.com may be fetchable. Let me try those and OMIM in parallel.

WebFetch is broadly refused by the proxy. WebSearch is the reliable path. Let me run targeted searches to fill the remaining sections.

Let me try a few more fetchable hosts for the primary data (Cell.com, a Helmholtz repository PDF, FlyBase).

WebFetch is proxy-blocked across hosts; WebSearch is my working retrieval path. Let me run a final batch to fill remaining gaps (exact abstract, ontology IDs, models, epidemiology).

I have enough retrieved material to write the report. Full-text fetches were blocked by the environment's proxy, so I relied on retrieved search results, abstracts, and database summaries; I flag where exact figures could not be confirmed. Here is the report.

---

# Disease Characteristics Research Report: PPFIA3-Related Neurodevelopmental Disorder

**Scope note / interpretation:** This report concerns the neurodevelopmental disorder caused by variants in **PPFIA3** (PTPRF-interacting protein alpha-3; protein **liprin-α3**), corresponding to **OMIM #621122, Paul-Chao neurodevelopmental syndrome (NEDPACH)**. The template-supplied MONDO ID (MONDO:1040014) and OMIM ID (621122) were used as the anchor; all retrieved sources are consistent with a single PPFIA3-related entity, so there is no apparent gene/name mismatch. The causal gene is **PPFIA3** (named explicitly here as required).

**Retrieval limitation (important for evidence grading):** In this session the environment's outbound proxy refused or blocked full-text fetches of the primary paper (PMC, Cell Press/AJHG, Europe PMC, medRxiv), OMIM, FlyBase, and KEGG. I therefore could **not** read the primary article's tables directly and could not extract the exact per-phenotype percentages for the final 20-individual cohort. Claims below are supported by retrieved search-engine syntheses of those sources, by the earlier preprint (which gave explicit counts for its 14-individual cohort), and by retrieved database records. Where a specific number could not be confirmed from retrieved text, I say so rather than inventing it.

**Primary source throughout:** Paul et al., "A syndromic neurodevelopmental disorder caused by rare variants in *PPFIA3*," *American Journal of Human Genetics* 111(1):96–118, 2024 Jan 4; **PMID 38181735**; DOI 10.1016/j.ajhg.2023.12.004 ([PubMed](https://pubmed.ncbi.nlm.nih.gov/38181735/); [PMC10806447](https://pmc.ncbi.nlm.nih.gov/articles/PMC10806447)). Its earlier preprint: medRxiv 2023.03.27.23287689, "Rare variants in *PPFIA3* cause delayed development, intellectual disability, autism, and epilepsy" ([medRxiv/DOI](https://dx.doi.org/10.1101/2023.03.27.23287689); PMC10081396).

---

## 1. Disease Information

**Overview.** PPFIA3-related neurodevelopmental disorder (NEDPACH; Paul-Chao neurodevelopmental syndrome) is a rare, recently delineated **syndromic neurodevelopmental disorder** caused by rare variants in *PPFIA3*. It is characterized by global developmental delay, variably impaired intellectual development, delayed or absent speech, hypotonia, dysmorphic features, head-size abnormalities (microcephaly or macrocephaly), autistic features, and epilepsy with reduced penetrance. It was first defined as a disease entity in 2024 (Paul et al., PMID 38181735) ([PubMed](https://pubmed.ncbi.nlm.nih.gov/38181735/)). KEGG summarizes it as "a rare syndrome characterized by developmental delay, intellectual disability, hypotonia, autism, and epilepsy" ([KEGG H02911](https://www.kegg.jp/entry/H02911)).

**Key identifiers (retrieved):**
- **OMIM:** #621122, PAUL-CHAO NEURODEVELOPMENTAL SYNDROME (NEDPACH) ([OMIM entry listed in search](https://www.omim.org/entry/621122))
- **Disease Ontology:** DOID:0070823 ([Disease Ontology](https://disease-ontology.org/term/DOID:0070823/owl))
- **MONDO:** MONDO:1040014 (supplied in the template; I was **not** able to independently confirm this exact ID from a retrieved MONDO record — treat as provisional)
- **KEGG DISEASE:** H02911 ([KEGG](https://www.kegg.jp/entry/H02911))
- **FlyBase human-disease model report:** FBhh0001555 ([FlyBase](https://flybase.org/reports/FBhh0001555))
- **Causal gene:** PPFIA3 — HGNC:9247; NCBI Gene 8541; Ensembl ENSG00000177380; UniProt O75145; RefSeq NM_003660.4; locus 19q13.33 ([NCBI Gene 8541](https://ncbi.nlm.nih.gov/gene/?term=8541); [UniProt O75145](https://www.uniprot.org/uniprotkb/O75145/entry))

**Synonyms / alternative names.** Paul-Chao neurodevelopmental syndrome; NEDPACH; "Intellectual developmental disorder with impaired speech, dysmorphic facies, and behavioral abnormalities" (OMIM alternative title, per retrieved summary); GeneCards also lists "Complex Neurodevelopmental Disorder" as an associated term ([GeneCards PPFIA3](https://www.genecards.org/card/PPFIA3)). The template records "not recorded," which reflects how new the entity is.

**Information source type.** Disease-level knowledge here derives from **aggregated primary literature** (a multi-center case series assembled via GeneMatcher-style collaboration) plus curated databases (OMIM, DOID, KEGG, FlyBase), not from a single EHR system. The underlying evidence is individual-patient genotype–phenotype data aggregated across 18 families (PMID 38181735) ([PubMed](https://pubmed.ncbi.nlm.nih.gov/38181735/)).

---

## 2. Etiology

**Primary cause — genetic.** The disorder is caused by rare, predominantly **heterozygous** variants in *PPFIA3* (liprin-α3). Of the reported cohort, 19 individuals carried heterozygous variants and 1 carried compound heterozygous (biallelic) variants; 17 unique variants were found across 18 families (PMID 38181735) ([PubMed](https://pubmed.ncbi.nlm.nih.gov/38181735/)). Most heterozygous variants arose **de novo**.

**Genetic risk factors.**
- The causal variants are themselves the determinant; no separate susceptibility loci or modifier genes have been established for this ultra-rare condition in retrieved sources.
- *PPFIA3* is a highly constrained gene: predicted loss-of-function variation is **strongly depleted** in the general population (GeneCards; gnomAD-derived constraint — missense Z ≈ 5.49, LoF observed/expected ≈ 0.05 with ~3 observed vs ~64 expected per the GeneBe constraint table) ([GeneCards](https://www.genecards.org/card/PPFIA3); [GeneBe PPFIA3](https://genebe.net/gene/hg38/PPFIA3)). This indicates strong purifying selection and intolerance to haploinsufficiency/LoF.

**Environmental risk factors.** None identified. This is a monogenic Mendelian disorder; no toxin, infectious, lifestyle, or occupational exposure has been reported as contributory (no such association appears in retrieved sources).

**Protective factors (genetic or environmental).** None reported in retrieved literature. Not applicable to a dominant monogenic developmental disorder.

**Gene–environment interactions.** FlyBase notes the phenotype is "highly variable and is likely influenced by genetic background and complicating medical morbidities," implying genetic-background modifiers and comorbidity effects rather than defined environmental interactions ([FlyBase FBhh0001555](https://flybase.org/reports/FBhh0001555)). No specific GxE mechanism has been characterized.

---

## 3. Phenotypes

**Caveat on frequencies.** I could not retrieve the exact per-phenotype counts for the final 20-individual (2024) cohort. The **explicit counts below are from the earlier 14-individual preprint cohort** (medRxiv 2023.03.27.23287689), which I retrieved, and are labeled accordingly; the 2024 paper describes the same phenotype spectrum qualitatively. Treat percentages as approximate and verify against the published Table.

Preprint cohort (n=14) retrieved counts ([medRxiv](https://www.medrxiv.org/content/10.1101/2023.03.27.23287689.full.pdf)):
- **Developmental delay — 11/14 (~79%)** — HP:0001263 (Global developmental delay) ([confirmed HPO ID](https://pmc.ncbi.nlm.nih.gov/articles/PMC7304353/table/MCS005231MILTB1))
- **Intellectual disability — 9/14 (~64%)** — HP:0001249 (Intellectual disability) ([confirmed HPO ID](https://pmc.ncbi.nlm.nih.gov/articles/PMC7304353/table/MCS005231MILTB1))
- **Dysmorphic features — 8/14 (~57%)** — suggested HP:0001999 (Abnormal facial shape) *(ID not confirmed via retrieval)*
- **Hypotonia — 6/14 (~43%)** — HP:0001252 (Hypotonia / Muscular hypotonia) ([confirmed HPO ID](https://iegext02.helmholtz-munich.de/phenodis/disease/sortByFrequency/5660))
- **Autism / autistic features — 6/14 (~43%)** — HP:0000729 (Autistic behavior) ([confirmed HPO ID](https://www.ncbi.nlm.nih.gov/medgen/C1837397))
- **Abnormal EEG or epilepsy — 5/14 (~36%)** — HP:0001250 (Seizure) ([HPO ID in retrieved annotation dataset](https://huggingface.co/datasets/yourui/hpo_anno/blob/main/data/ID-68.json)); suggested HP:0002353 (Abnormal EEG) *(ID not confirmed)*

Additional phenotypes reported qualitatively for the overall cohort (2024), from retrieved summaries ([PubMed](https://pubmed.ncbi.nlm.nih.gov/38181735/); [OMIM](https://www.omim.org/entry/621122); [KEGG](https://www.kegg.jp/entry/H02911)):
- **Delayed / poor / absent speech** — suggested HP:0002167 (Neurodevelopmental delay with speech involvement) / HP:0000750 (Delayed speech and language development) ([HP:0002167 in retrieved dataset](https://huggingface.co/datasets/yourui/hpo_anno/blob/main/data/ID-68.json))
- **Delayed walking / gross motor delay**
- **Head-size abnormalities: both microcephaly and macrocephaly reported** — HP:0000256 (Macrocephaly) ([confirmed HPO ID](https://iegext02.helmholtz-munich.de/phenodis/disease/sortByFrequency/5660)); microcephaly (suggested HP:0000252, ID not confirmed via retrieval)
- **Autism spectrum disorder and ADHD / behavioral abnormalities** (OMIM lists autism and ADHD) ([OMIM](https://www.omim.org/entry/621122))
- **Seizures/epilepsy — described as present with reduced penetrance** (PMID 38181735) ([PubMed](https://pubmed.ncbi.nlm.nih.gov/38181735/))

**Phenotype type classification:** cognitive/behavioral (DD, ID, ASD, ADHD), neuromuscular signs (hypotonia), physical/morphological (dysmorphism, head size), and neurophysiological laboratory abnormality (abnormal EEG).

**Phenotype characteristics (retrieved):**
- **Age of onset:** congenital / early childhood (developmental delay evident in infancy; delayed walking).
- **Severity:** variable — OMIM/FlyBase emphasize "variably impaired intellectual development" and a "highly variable" phenotype ([OMIM](https://www.omim.org/entry/621122); [FlyBase](https://flybase.org/reports/FBhh0001555)).
- **Progression:** developmental/static encephalopathy pattern (non-degenerative); epilepsy where present may be an ongoing feature. Retrieved sources do not describe neurodegeneration.
- **Frequency:** see counts above; epilepsy explicitly **reduced penetrance**.

**Quality-of-life impact.** Not quantified in retrieved sources (no EQ-5D/SF-36/PROMIS data for this disorder). Expected impact is substantial given intellectual disability, speech impairment, autism, and in some cases epilepsy — but no disease-specific QoL instrument data were retrieved; marked **not available**.

---

## 4. Genetic / Molecular Information

**Causal gene.** *PPFIA3* ("PTPRF interacting protein alpha 3"), HGNC:9247, NCBI Gene 8541, chromosome **19q13.33** (GRCh38 chr19:~49,119,544–49,151,026), RefSeq transcript NM_003660.4 ([NCBI Gene](https://ncbi.nlm.nih.gov/gene/?term=8541); [NCBI GTR 8541](https://ncbi.nlm.nih.gov/gtr/genes/8541); [MedChemExpress](https://www.medchemexpress.com/gene/8541.html)). Protein: liprin-α3, UniProt **O75145**, canonical length **1,194 aa**, ~133.5 kDa; a shorter isoform O75145-2 (1,185 aa) is annotated ([UniProt O75145 via retrieval](https://www.uniprot.org/uniprotkb/O75145/entry)).

**Protein domain architecture (retrieved):** N-terminal coiled-coil region(s) (liprin family hallmark; referenced by the primary study as the "N-terminal coiled-coil domain") and C-terminal **SAM (sterile alpha motif) domains** — three SAM domains annotated at approximately residues 838–1015, 952–1017, and 1037–1108, plus a disordered region ~525–583 ([UniProt via retrieval](https://www.uniprot.org/uniprotkb/O75145/entry); [SFARI/preprint domain localization](https://gene.sfari.org/database/human-gene/PPFIA3)).

**Pathogenic variants.**
- **Gene / HGNC:** PPFIA3, HGNC:9247.
- **Variant types:** predominantly **missense** (five missense variants were functionally tested in flies); the spectrum also includes additional rare variants across the gene (PMID 38181735) ([PubMed](https://pubmed.ncbi.nlm.nih.gov/38181735/)).
- **Specific variants retrieved:** **p.(Arg39Cys)** and **p.(Arg415Trp)** are located in the N-terminal coiled-coil region and arose **de novo** in simplex families; both were functionally damaging in fly assays ([SFARI PPFIA3](https://gene.sfari.org/database/human-gene/PPFIA3); [medRxiv](https://www.medrxiv.org/content/10.1101/2023.03.27.23287689v1.full)). A pair of monozygotic twins carried variants studied functionally; SAM-domain variants were also reported ([retrieved summaries](https://www.cell.com/ajhg/fulltext/S0002-9297(23)00436-6)). **I could not retrieve the complete c./p. variant table** — this remains incomplete; consult the primary paper's variant table and ClinVar. Note: ClinVar classifies at least one PPFIA3 missense (p.Arg415Trp context) as uncertain significance in some submissions — verify current ClinVar classifications directly.
- **Inheritance of alleles:** mostly de novo heterozygous; one compound heterozygous (biallelic) individual (PMID 38181735) ([PubMed](https://pubmed.ncbi.nlm.nih.gov/38181735/)).
- **Allele frequencies:** causal variants are rare/absent in population databases; *PPFIA3* LoF variation is strongly depleted in gnomAD (missense Z ≈ 5.49; LoF o/e ≈ 0.05) ([GeneBe](https://genebe.net/gene/hg38/PPFIA3); [GeneCards](https://www.genecards.org/card/PPFIA3)).
- **Somatic vs germline:** germline.
- **Functional consequence:** fly data support **loss-of-function acting in a dominant-negative manner** (see §6) (PMID 38181735) ([PubMed](https://pubmed.ncbi.nlm.nih.gov/38181735/)).

**Modifier genes.** None defined; genetic background is proposed to modulate expressivity (FlyBase) ([FlyBase](https://flybase.org/reports/FBhh0001555)).

**Epigenetic information.** No PPFIA3-specific DNA-methylation/histone data retrieved. Not available.

**Chromosomal abnormalities.** This is a single-gene disorder from SNVs/indels; no recurrent large CNV/translocation reported in retrieved sources. Not applicable.

---

## 5. Environmental Information

No environmental, lifestyle, or infectious contributors have been identified; this is a monogenic genetic disorder. **Environmental factors:** none reported. **Lifestyle factors:** none reported. **Infectious agents:** not applicable. (No such associations appear in retrieved sources; PMID 38181735.) ([PubMed](https://pubmed.ncbi.nlm.nih.gov/38181735/))

---

## 6. Mechanism / Pathophysiology

### Ordered causal chain (initiating lesion → clinical manifestation)

1. A rare germline **variant in *PPFIA3*** (usually de novo heterozygous missense; e.g., p.Arg39Cys, p.Arg415Trp in the N-terminal coiled-coil) **leads to** a structurally/functionally altered liprin-α3 protein (PMID 38181735) ([PubMed](https://pubmed.ncbi.nlm.nih.gov/38181735/)).
2. The altered liprin-α3 **results in** loss of normal liprin-α3 function that, in fly assays, behaves in a **dominant-negative** fashion — i.e., the variant protein interferes beyond simple haploinsufficiency (PMID 38181735) ([PubMed](https://pubmed.ncbi.nlm.nih.gov/38181735/)).
3. Reduced/aberrant liprin-α function **leads to** impaired assembly/organization of the **presynaptic active zone** scaffold. *(Mechanistic inference supported by orthologous mouse/fly biology.)* Liprin-α3 is a core active-zone scaffolding protein that co-organizes RIM, ELKS, and Munc13 ([NCBI GTR](https://ncbi.nlm.nih.gov/gtr/genes/8541); [Emperador-Melero et al. 2021, PMID 34031393](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC8144191/)).
4. Disrupted active-zone organization **results in** reduced **synaptic-vesicle tethering and docking** and impaired vesicle exocytosis — demonstrated in liprin-α3 knockout mouse hippocampal neurons (Wong et al. 2018, PMID 29439199) ([PNAS/PMC5834710](https://pmc.ncbi.nlm.nih.gov/articles/PMC5834710)).
5. Impaired docking/exocytosis **leads to** reduced levels of RIM and Munc13-1 at synapses and a **decreased readily-releasable vesicle pool** (shown in liprin-α2/α3 double-knockout neurons) → **impaired neurotransmitter release** (PMID 34031393) ([Nat Commun/PMC8144191](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC8144191/)).
6. In the *Drosophila* model, variant expression **results in** developmental and neuronal defects: pupal lethality/eclosion failure and leg-segment defects (ubiquitous expression), and climbing deficits, bang sensitivity, and **loss of neuromuscular-junction boutons** (neuronal expression) — and failure of some variants to rescue Liprin-α-null lethality (PMID 38181735) ([PMC10806447 fig.4 via retrieval](https://pmc.ncbi.nlm.nih.gov/articles/PMC10806447/figure/fig4)).
7. Defective synapse formation and neurotransmission across the developing nervous system **leads to** the clinical manifestations: developmental delay, intellectual disability, speech impairment, hypotonia, autistic behavior, and (with reduced penetrance) epilepsy (PMID 38181735) ([PubMed](https://pubmed.ncbi.nlm.nih.gov/38181735/)).

**Branch point:** The mechanism branches at step 2 — most alleles act via dominant-negative LoF (heterozygous, de novo), while at least one individual had **biallelic (compound heterozygous)** variants, consistent with a recessive LoF contribution in that family (PMID 38181735) ([PubMed](https://pubmed.ncbi.nlm.nih.gov/38181735/)).

### Detail by category

- **Molecular pathways:** presynaptic active-zone assembly; the **liprin-α/RIM/ELKS/Munc13** scaffolding network. Liprin-α3 undergoes **PKC-phosphorylation at Ser760 → liquid–liquid phase separation**, co-recruiting RIM and Munc13-1 into membrane-attached condensates that organize the active zone (PMID 34031393) ([Nat Commun/PMC8144191](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC8144191/)). Liprin-α also links to LAR-family receptor protein tyrosine phosphatases (PTPRF/LAR) — the family's defining interaction ([NCBI GTR](https://ncbi.nlm.nih.gov/gtr/genes/8541)).
- **Cellular processes:** synaptic vesicle docking/tethering and regulated exocytosis; presynaptic neurotransmitter release; synapse formation/organization (neurodevelopmental). Suggested GO: GO:0098978 (glutamatergic synapse) ([retrieved GO annotation](https://www.uniprot.org/uniprotkb/O75145/entry)); additionally "synaptic vesicle docking involved in exocytosis" and "neurotransmitter secretion" are annotated for the gene ([Qiagen GeneGlobe ENSG00000177380](https://geneglobe.qiagen.com/br/knowledge/gene/ENSG00000177380)) *(GO IDs for the latter two not individually confirmed via retrieval).*
- **Protein dysfunction:** missense substitutions (notably in the N-terminal coiled-coil) impair liprin-α3 scaffolding function; behaves as dominant-negative LoF in vivo (PMID 38181735) ([PubMed](https://pubmed.ncbi.nlm.nih.gov/38181735/)).
- **Metabolic changes / immune involvement / tissue-damage mechanisms:** none characterized; not a metabolic, autoimmune, or degenerative mechanism. Not applicable.
- **Biochemical abnormalities:** loss of active-zone scaffold function and reduced releasable vesicle pool (PMID 34031393) ([Nat Commun](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC8144191/)).
- **Molecular profiling (transcriptomics/proteomics/metabolomics/lipidomics):** no disease-specific omics datasets retrieved. Not available.
- **Advanced technologies:** the disease model work is primarily *Drosophila* transgenic rescue plus mouse knockout electron microscopy/electrophysiology; no single-cell/spatial/CRISPR-screen disease data retrieved beyond these.

**Cell types / anatomy for ontology:** neurons, specifically presynaptic terminals of CNS neurons (suggested CL: neuron; UBERON: brain / central nervous system) — *CL/UBERON CURIEs not confirmed via retrieval, so omitted.*

---

## 7. Anatomical Structures Affected

- **Organ level:** **Brain / central nervous system** is the primary affected organ (neurodevelopmental disorder). Body system: **nervous system** (and neuromuscular manifestation as hypotonia) (PMID 38181735) ([PubMed](https://pubmed.ncbi.nlm.nih.gov/38181735/)).
- **Secondary involvement:** craniofacial morphology (dysmorphism), head growth (micro-/macrocephaly). No primary non-neural organ disease reported.
- **Tissue/cell level:** **neurons**; functional lesion localized to the **presynaptic terminal / active zone**; demonstrated in hippocampal and NMJ (model) synapses (PMID 29439199; PMID 38181735) ([PNAS](https://pmc.ncbi.nlm.nih.gov/articles/PMC5834710)). Protein Atlas/GO place liprin-α3 at glutamatergic synapses ([UniProt/GO via retrieval](https://www.uniprot.org/uniprotkb/O75145/entry)).
- **Subcellular level:** **presynaptic active zone**; also annotated at acrosomal vesicles (non-neural) (GeneCards) ([GeneCards](https://www.genecards.org/card/PPFIA3)). Suggested GO cellular component: presynaptic active zone *(specific GO ID not confirmed via retrieval).*
- **Localization / lateralization:** CNS involvement is bilateral/diffuse (developmental); no consistent focal lateralization reported.

*(UBERON/FMA CURIEs omitted — not confirmed via retrieval.)*

---

## 8. Temporal Development

- **Onset:** congenital / early childhood; developmental delay and delayed walking are early features (OMIM/PMID 38181735) ([OMIM](https://www.omim.org/entry/621122); [PubMed](https://pubmed.ncbi.nlm.nih.gov/38181735/)).
- **Onset pattern:** chronic/insidious developmental (static encephalopathy).
- **Progression / course:** non-progressive developmental disorder in retrieved descriptions (no neurodegeneration reported); epilepsy, where present, is an episodic feature with reduced penetrance. Disease course is **chronic/lifelong**.
- **Disease stages:** not formally staged.
- **Remission:** not applicable (developmental disorder); no spontaneous remission of the core phenotype reported.
- **Critical period:** early neurodevelopment (synaptogenesis) is the mechanistically relevant window (inferred from synapse-formation mechanism; PMID 38181735) ([PubMed](https://pubmed.ncbi.nlm.nih.gov/38181735/)).

---

## 9. Inheritance and Population

**Epidemiology.** Ultra-rare; **no prevalence or incidence figures** are available (the entity was defined in 2024 from 18 families; no Orphanet prevalence record was retrieved). Marked **not available**. The defining cohort comprised **20 individuals from 18 families** (PMID 38181735) ([PubMed](https://pubmed.ncbi.nlm.nih.gov/38181735/)).

**Inheritance pattern.** Predominantly **autosomal dominant** (mostly de novo heterozygous variants); Disease Ontology classifies NEDPACH as a subtype of autosomal dominant intellectual developmental disorder ([DOID:0070823](https://disease-ontology.org/term/DOID:0070823/owl)). One individual had **autosomal recessive / biallelic (compound heterozygous)** variants (PMID 38181735) ([PubMed](https://pubmed.ncbi.nlm.nih.gov/38181735/)).

**Penetrance / expressivity.** **Epilepsy shows reduced penetrance** (PMID 38181735) ([PubMed](https://pubmed.ncbi.nlm.nih.gov/38181735/)). Expressivity is **variable** — "highly variable…likely influenced by genetic background and complicating medical morbidities" (FlyBase) ([FlyBase](https://flybase.org/reports/FBhh0001555)).

**Genetic anticipation / germline mosaicism / founder effects / consanguinity / carrier frequency.** Not reported / not applicable in retrieved sources (de novo dominant mechanism; LoF depletion in gnomAD means essentially no population carriers for pathogenic LoF alleles) ([GeneCards](https://www.genecards.org/card/PPFIA3)). Marked **not available** where specifically asked.

**Population demographics.** No ethnic predilection, geographic clustering, sex ratio, or age-distribution data retrieved — the cohort was an international collaborative series. **Not available.**

---

## 10. Diagnostics

- **Genetic testing (primary diagnostic modality):** diagnosis is molecular, via **exome sequencing (WES) or genome sequencing (WGS)** identifying a rare PPFIA3 variant — this is how the cohort was ascertained (trio/exome with de novo detection) (PMID 38181735) ([PubMed](https://pubmed.ncbi.nlm.nih.gov/38181735/)). *PPFIA3* would be included on broad **neurodevelopmental / intellectual-disability / epilepsy gene panels**; single-gene testing is appropriate once a candidate variant is known. Variant interpretation per **ACMG/AMP**; check **ClinVar** for current classifications (some PPFIA3 missense variants are currently VUS).
- **Chromosomal microarray / karyotype / FISH:** not specifically diagnostic (this is an SNV/indel disorder); CMA may be used in the general NDD workup to exclude CNVs.
- **Mitochondrial DNA / repeat-expansion testing:** not applicable.
- **Clinical / laboratory tests:** no specific biochemical biomarker exists; routine NDD workup applies.
- **Imaging:** **brain MRI** is part of the workup; specific PPFIA3 MRI findings were **not retrievable** in detail from this session (full text blocked) — the primary paper reports MRI abnormalities in a subset, but I could not extract the exact findings; marked **incompletely retrieved**.
- **Electrophysiology:** **EEG** where seizures are suspected (abnormal EEG reported in a subset) (medRxiv counts) ([medRxiv](https://www.medrxiv.org/content/10.1101/2023.03.27.23287689.full.pdf)).
- **Omics-based diagnostics / liquid biopsy:** not applicable / not available.
- **Diagnostic criteria:** no formal consensus criteria yet (newly described); diagnosis rests on compatible phenotype + pathogenic/likely-pathogenic PPFIA3 variant.
- **Differential diagnosis:** other monogenic syndromic NDDs with DD/ID, hypotonia, dysmorphism, autism, and epilepsy — including disorders of other liprin/active-zone genes (e.g., PPFIA2) and the broad ID/ASD/epilepsy gene set; distinction is by molecular genotype. *(General DDx; PPFIA2-related NDD retrieved as a related entity — [Brunet et al. 2026, AJMG-A](https://onlinelibrary.wiley.com/doi/10.1002/ajmg.a.64255).)*
- **Screening:** no newborn/population screening; **cascade testing** of parents (to establish de novo status and recurrence risk) and genetic counseling apply.

---

## 11. Outcome / Prognosis

- **Survival / mortality:** No reduced survival or disease-specific mortality is reported in retrieved sources; this is a chronic developmental disorder, not a lethal or degenerative one. No life-expectancy data available.
- **Morbidity / function:** Chronic disability from intellectual disability, speech impairment, autism, hypotonia, and (subset) epilepsy; degree is **variable** (FlyBase; OMIM) ([FlyBase](https://flybase.org/reports/FBhh0001555); [OMIM](https://www.omim.org/entry/621122)).
- **Quality-of-life measures:** none available for this disorder.
- **Complications:** seizures (reduced penetrance), feeding/behavioral issues as part of the syndromic spectrum (per retrieved summaries); no organ-failure complications reported.
- **Recovery potential:** developmental gains with supportive therapy expected, but the disorder is lifelong; no curative treatment.
- **Prognostic factors:** variable and not formally modeled; the primary study suggests genotype-related differences (N-terminal coiled-coil variants produced stronger fly phenotypes than C-terminal variants in the preprint), hinting at a possible genotype–severity relationship, though this is model-based, not clinically validated (medRxiv) ([medRxiv](https://www.medrxiv.org/content/10.1101/2023.03.27.23287689v1.full)).
- **Prognostic biomarkers:** none.

---

## 12. Treatment

**No disease-specific or disease-modifying therapy exists.** Management is **supportive and symptomatic**, following standard neurodevelopmental-disorder care (no PPFIA3-specific guideline or GeneReviews chapter was retrieved).

- **Pharmacotherapy:** **anti-seizure medications** for those with epilepsy (drug choice per seizure type; no PPFIA3-specific regimen reported); symptomatic treatment of ADHD/behavioral features as clinically indicated. *(No specific agents validated for this disorder in retrieved sources.)*
- **Advanced therapeutics (gene/cell/RNA/targeted/immuno):** none; no approved or trial therapies retrieved.
- **Surgical/interventional:** none specific.
- **Supportive / rehabilitative (mainstay):** **early intervention, physical therapy, occupational therapy, and speech therapy**; developmental and educational support; nutritional/feeding support where needed. (Standard of care for syndromic NDD; inferred — no PPFIA3-specific protocol retrieved.)
- **Experimental treatments / clinical trials:** none identified (no NCT entries retrieved).
- **Treatment outcomes / adverse events / algorithms / pharmacogenomics / combination / precision approaches:** not available for this disorder.

Suggested NCIT intervention concepts (physical therapy, occupational therapy, speech therapy, anticonvulsant therapy) apply generically — *specific NCIT CURIEs omitted as not confirmed via retrieval.*

---

## 13. Prevention

- **Primary prevention:** none possible (de novo genetic etiology). No vaccination or risk-factor modification applies.
- **Secondary prevention / early detection:** early developmental surveillance and prompt molecular diagnosis enable early intervention; EEG/MRI as clinically indicated.
- **Genetic screening / counseling:** **genetic counseling** is central — most cases are de novo (low recurrence risk, but germline mosaicism cannot be excluded, so counseling should note a small empiric recurrence risk); the one biallelic family implies a 25% recurrence risk for recessive inheritance. Carrier/cascade testing of parents clarifies inheritance. Prenatal/preimplantation testing is technically possible once a familial pathogenic variant is known. (Based on inheritance data; PMID 38181735) ([PubMed](https://pubmed.ncbi.nlm.nih.gov/38181735/))
- **Tertiary prevention:** management of complications (seizure control, developmental support) to limit disability.
- **Immunization / public-health / environmental interventions / prophylaxis:** not applicable.

---

## 14. Other Species / Natural Disease

- **Taxonomy / orthologs:**
  - Human *PPFIA3* — NCBI Gene 8541 (NCBITaxon:9606, *Homo sapiens*).
  - Mouse *Ppfia3* — NCBI Gene **76787**, MGI:1924037 (NCBITaxon:10090, *Mus musculus*) ([NCBI Gene 76787](https://www.ncbi.nlm.nih.gov/gene/76787); [MGI:1924037](https://www.informatics.jax.org/marker/MGI:1924037)).
  - *Drosophila melanogaster* ortholog: **Liprin-α** (the fly has a single liprin-α; loss is embryonic-lethal) (PMID 38181735; [FlyBase](https://flybase.org/reports/FBhh0001555)).
- **Breed (VBO):** not applicable.
- **Natural disease in other species:** no naturally occurring animal disease retrieved (no OMIA entry found). The animal relevance is experimental, not a spontaneous veterinary disease.
- **Comparative biology / evolutionary conservation:** liprin-α and the active-zone scaffold (liprin/RIM/ELKS) are **evolutionarily conserved** from invertebrates to mammals, which is why fly and mouse models recapitulate core synaptic phenotypes (PMID 29439199; PMID 38181735) ([PNAS](https://pmc.ncbi.nlm.nih.gov/articles/PMC5834710); [PubMed](https://pubmed.ncbi.nlm.nih.gov/38181735/)).
- **Transmission / zoonosis:** not applicable.

---

## 15. Model Organisms

- **Drosophila melanogaster (primary disease model in the defining study):** Transgenic flies expressed human wild-type *PPFIA3* or variant alleles. Homozygous loss of fly **Liprin-α is embryonic/larval lethal**; human WT PPFIA3 **partially rescued** viability (~75% survival 48 h post-eclosion in one rescue condition), whereas certain variants (notably **p.Arg39Cys** and **p.Arg415Trp**) **failed to rescue** larval/adult viability. Ubiquitous variant expression caused pupal lethality, eclosion defects, and leg-segment defects; neuronal expression caused **climbing deficits, bang sensitivity, and reduced NMJ bouton numbers** — supporting pathogenicity via dominant-negative loss of function (PMID 38181735) ([PubMed](https://pubmed.ncbi.nlm.nih.gov/38181735/); [PMC10806447 fig.4 via retrieval](https://pmc.ncbi.nlm.nih.gov/articles/PMC10806447/figure/fig4); [medRxiv](https://www.medrxiv.org/content/10.1101/2023.03.27.23287689v1.full)). FlyBase models this as human-disease report FBhh0001555 ([FlyBase](https://flybase.org/reports/FBhh0001555)).
  - **Phenotype recapitulation:** strong for **neuronal/synaptic and developmental** readouts (NMJ, locomotion, lethality); the fly's single liprin-α also allowed clean rescue/complementation testing.
  - **Model type:** invertebrate; transgenic overexpression + null-rescue (humanized complementation).
- **Mouse (mechanistic models, not from the clinical study):**
  - **Liprin-α3 (Ppfia3) knockout** (CRISPR/Cas9): reduced synaptic-vesicle tethering and docking and impaired exocytosis in hippocampal neurons, with mild active-zone structural changes (Wong et al. 2018, PMID 29439199) ([PNAS/PMC5834710](https://pmc.ncbi.nlm.nih.gov/articles/PMC5834710)).
  - **Liprin-α2/α3 double knockout:** reduced synaptic RIM and Munc13-1, impaired vesicle docking, decreased readily-releasable pool (Emperador-Melero et al. 2021, PMID 34031393) ([Nat Commun/PMC8144191](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC8144191/)).
  - **Model type:** mammalian knockout / phosphomutant knock-in (Ser760); IMPC/MGI resources: MGI:1924037 ([MGI](https://www.informatics.jax.org/marker/MGI:1924037)).
- **Model limitations:** mouse single-KO phenotype is relatively mild (partial redundancy among liprin-α paralogs), so it under-models the human syndromic breadth; the fly model uses overexpression/humanized rescue rather than endogenous human variants. No published iPSC/organoid model of PPFIA3 disease was retrieved.
- **Resources:** MGI (mouse), FlyBase (fly) ([MGI](https://www.informatics.jax.org/marker/MGI:1924037); [FlyBase](https://flybase.org/reports/FBhh0001555)).

---

## Key references (retrieved this session)

1. Paul et al. "A syndromic neurodevelopmental disorder caused by rare variants in *PPFIA3*." *Am J Hum Genet* 111(1):96–118, 2024. **PMID 38181735** ([PubMed](https://pubmed.ncbi.nlm.nih.gov/38181735/); [PMC10806447](https://pmc.ncbi.nlm.nih.gov/articles/PMC10806447)).
2. Preprint: "Rare variants in *PPFIA3* cause delayed development, intellectual disability, autism, and epilepsy." medRxiv 2023.03.27.23287689 ([DOI](https://dx.doi.org/10.1101/2023.03.27.23287689)).
3. Wong et al. "Liprin-α3 controls vesicle docking and exocytosis at the active zone of hippocampal synapses." *PNAS* 115(9):2234–2239, 2018. **PMID 29439199** ([PMC5834710](https://pmc.ncbi.nlm.nih.gov/articles/PMC5834710)).
4. Emperador-Melero et al. "PKC-phosphorylation of Liprin-α3 triggers phase separation and controls presynaptic active zone structure." *Nat Commun* 12:3057, 2021. **PMID 34031393** ([PMC8144191](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC8144191/)).
5. OMIM #621122 (NEDPACH) ([OMIM](https://www.omim.org/entry/621122)); KEGG H02911 ([KEGG](https://www.kegg.jp/entry/H02911)); Disease Ontology DOID:0070823 ([DOID](https://disease-ontology.org/term/DOID:0070823/owl)); FlyBase FBhh0001555 ([FlyBase](https://flybase.org/reports/FBhh0001555)).
6. Gene/protein records: NCBI Gene 8541 ([NCBI](https://ncbi.nlm.nih.gov/gene/?term=8541)); UniProt O75145 ([UniProt](https://www.uniprot.org/uniprotkb/O75145/entry)); GeneCards PPFIA3 ([GeneCards](https://www.genecards.org/card/PPFIA3)); GeneBe constraint ([GeneBe](https://genebe.net/gene/hg38/PPFIA3)); SFARI Gene PPFIA3 ([SFARI](https://gene.sfari.org/database/human-gene/PPFIA3)); MGI:1924037 ([MGI](https://www.informatics.jax.org/marker/MGI:1924037)).

---

### Confirmed ontology CURIEs (looked up this session)
- **HGNC:9247** — PPFIA3 (gene) ([NCBI GTR](https://ncbi.nlm.nih.gov/gtr/genes/8541))
- **HP:0001263** (Global developmental delay); **HP:0001249** (Intellectual disability); **HP:0001252** (Hypotonia); **HP:0000729** (Autistic behavior); **HP:0000256** (Macrocephaly); **HP:0001250** (Seizure); **HP:0002167** (speech-delay annotation) — IDs confirmed via retrieved HPO-annotated sources above.
- **GO:0098978** (glutamatergic synapse) ([UniProt/GO](https://www.uniprot.org/uniprotkb/O75145/entry))
- **DOID:0070823** (Paul-Chao neurodevelopmental syndrome) ([DOID](https://disease-ontology.org/term/DOID:0070823/owl))
- **NCBITaxon:9606** (human), **NCBITaxon:10090** (mouse), *Drosophila melanogaster* (model).

**Other CURIEs intentionally omitted** (UBERON, CL, CHEBI, NCIT, several additional HP/GO IDs, and the MONDO ID) because I could not confirm the exact identifier from a retrieved source in this session; suggested labels are given in-text so they can be mapped against the current ontology release.

**Principal gaps to close with direct full-text access** (proxy-blocked here): the complete c./p. variant table with ACMG classifications; exact per-phenotype frequencies in the final 20-individual cohort; detailed brain-MRI findings; the full dysmorphology list; and the precise gnomAD constraint values from the paper.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 11 |
| Resolved | 11 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 2 |
| Quoted claims found in source | 2 |
| Quoted claims **not** found in source | 0 |
| References weighed for topical relevance | 11 |
| On topic | 5 |
| Off topic | 0 |

All extracted references resolved successfully.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 18 |
| Resolved | 15 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 2 |
| Terms whose name was checked | 11 |
| Terms named correctly | 9 |
| Terms named as a **different** term | 1 |
| Terms whose name is worth a second look | 1 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `HP:0002167` (3 mentions) - the report calls it "Neurodevelopmental delay with speech involvement"; HP calls it **Abnormal speech pattern**

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `HP:0001252` (2 mentions) - the report calls it "Hypotonia / Muscular hypotonia"; HP calls it **Hypotonia**, and lists "Muscular hypotonia" among its other names

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `DOID:0070823` (9 mentions)
- `MGI:1924037` (9 mentions)