---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-6
cached: false
start_time: '2026-12-22T19:56:17.777304'
end_time: '2026-12-22T20:04:15.263278'
duration_seconds: 477.49
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Sudden Infant Death With Dysgenesis of the Testes Syndrome
  mondo_id: MONDO:0012124
  category: Mendelian
  causal_genes: TSPYL1
  omim_id: OMIM:608800
  synonyms: SIDDT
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
  web_search_requests: 7
  num_turns: 23
  total_cost_usd: 1.772007685
  session_id: 213be711-64b9-4fe0-bf12-fca270588c47
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 218
  retrieval_calls: 216
  assistant_text_blocks: 2
citation_count: 30
reference_validation:
  total_references: 13
  verified: 13
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 8
  quotes_valid: 8
  relevance_assessed: 13
  on_topic: 8
  validator_version: 0.8.0
term_validation:
  total_terms: 84
  verified: 80
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 77
  labels_matching: 73
  labels_mismatched: 1
  mislabelled_terms:
  - term_id: MONDO:0012124
    reported_labels:
    - sudden infant death-dysgenesis of the testes syndrome
    - Mondo
    ontology_label: sudden infant death-dysgenesis of the testes syndrome
  labels_variant: 3
  not_configured: 3
  not_configured_terms:
  - OMIM:608800
  - MGI:1298395
  - RGD:1307726
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Sudden Infant Death With Dysgenesis of the Testes Syndrome
- **MONDO ID:** MONDO:0012124 (if available)
- **Causal gene(s):** TSPYL1
- **OMIM:** OMIM:608800
- **Synonyms:** SIDDT
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Sudden Infant Death With Dysgenesis of the Testes Syndrome** covering all of the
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

The shell's network commands weren't approved, so I'll use web search and the page-fetch tool instead.

# Sudden Infant Death With Dysgenesis of the Testes Syndrome (SIDDT): Research Report

**Scope and interpretation.** This report covers MONDO:0012124 (sudden infant death-dysgenesis of the testes syndrome), OMIM 608800. The causal gene is **TSPYL1**, HGNC:12382 (TSPYL1), formerly *TSPYL*, at 6q22.1. SIDDT is a specific Mendelian disorder and is distinct from sudden infant death syndrome (SIDS).

**Evidence limits**
- **Founding paper (Puffenberger 2004).** I could read only the abstract. PMC, PNAS and Europe PMC blocked full-text access. Clinical detail from the Amish cohort comes from the authors' patent (US7632640B2), which I read in part, and from HPO, UniProt, MedlinePlus and later papers. Hormone values, testis histology and sleep-study data from that paper are therefore missing here.
- **Slater 2020 and Mazel 2022.** I read the abstracts only.
- **Buyse 2020.** I read the full text, without the supplement.
- **Tan 2024.** I read most of the full text, but not the Methods or Conclusion.
- **OMIM and Orphanet.** These pages could not be opened directly. OMIM and Orphanet content comes from search extracts or other databases.
- **Page access.** Pages were read through a fetch tool that returns excerpts and summaries. Quotes are short excerpts and should be spot-checked before curation.

---

## 1. Disease Information

**Overview.** SIDDT is an autosomal recessive, uniformly lethal infantile disorder caused by biallelic *TSPYL1* loss of function.
- Infants appear normal at birth, develop visceroautonomic dysfunction early, and die before 12 months of abrupt cardiorespiratory arrest. Genotypic males have gonadal dysgenesis and ambiguous genitalia ([UniProt Q9H0U9](https://rest.uniprot.org/uniprotkb/Q9H0U9.txt), citing PMID:15273283).
- The original report described "Twenty-one affected individuals with this autosomal recessive syndrome" from "nine separate sibships among the Old Order Amish" ([PMID:15273283](https://pubmed.ncbi.nlm.nih.gov/15273283/), PNAS, Aug 2004).
- A later family was described as having a "lethal combined nervous and reproductive systems disease in three affected siblings" ([PMID:33075815](https://academic.oup.com/hmg/article/29/20/3431/5929709), 2020).

**Identifiers**

| Resource | ID | Source |
|---|---|---|
| Mondo | MONDO:0012124 | [OLS4](https://www.ebi.ac.uk/ols4/api/ontologies/mondo/terms?obo_id=MONDO:0012124) |
| OMIM phenotype / gene | 608800 / 604714 | OLS4; [HGNC](https://rest.genenames.org/fetch/symbol/TSPYL1) |
| Orphanet | 168593 | OLS4 |
| MeSH | C563856 | OLS4 |
| GARD | 0012382 | OLS4 |
| UMLS / MedGen | C1837371 / 332428 | OLS4 |
| SNOMED CT | 711157000 | [MedGen](https://www.ncbi.nlm.nih.gov/medgen/C1837371) |
| ICD-10 | G90.8, seen only in a search extract of [PhenoDis](https://iegext02.helmholtz-munich.de/phenodis/disease/show/1213); not confirmed | – |
| ICD-11 | No code found | – |

**Synonyms.** SIDDT; sudden infant death-dysgenesis of the testes (Mondo). The patent also records the local Amish name "Swarey syndrome" ([US7632640B2](https://patents.google.com/patent/US7632640B2/en)).

**Source type.** The evidence consists of small pedigrees and single case reports, plus aggregated resources derived from them. I found no EHR or registry cohort.

---

## 2. Etiology

**Causal factor.** The cause is genetic and monogenic: biallelic *TSPYL1* variants. The abstract of PMID:32885560 describes SIDDT as "a very rare condition associated with biallelic pathogenic variants in the TSPYL1 gene" ([PMID:32885560](https://pubmed.ncbi.nlm.nih.gov/32885560/), 2020).

**Genetic risk factors**
- Having two carrier parents.
- Membership of the Belleville Old Order Amish community in Pennsylvania. The condition was not seen in the Lancaster County Amish ([OMIM 608800](https://omim.org/entry/608800), search extract).
- Consanguinity (see section 9).
- XY sex chromosomes determine whether the genital phenotype appears. They do not affect survival: males and females "have the same severity of neurological dysfunction and die at the same age" ([patent](https://patents.google.com/patent/US7632640B2/en)).

**Relationship to common SIDS.** Three sources argue against *TSPYL1* as a general SIDS gene.
- German cohort of 126 SIDS cases and 261 controls: "No association of sequence variations in the TSPYL1 gene and SIDS has been found" ([PMID:16418600](https://pubmed.ncbi.nlm.nih.gov/16418600/), 2006).
- Swiss cohort of 165 cases and 163 German controls: "Mutations and polymorphisms in the TSPYL1 gene were not associated with SIDS" ([PMID:25449952](https://pubmed.ncbi.nlm.nih.gov/25449952/), 2015).
- MedlinePlus reaches the same conclusion ([MedlinePlus](https://medlineplus.gov/genetics/condition/sudden-infant-death-with-dysgenesis-of-the-testes-syndrome/)).

**Environmental risk factors, protective factors and gene–environment interactions.** I found no published evidence for any of these. Noise, light, movement and touch can provoke startle with obstructive apnea in affected infants ([patent](https://patents.google.com/patent/US7632640B2/en)). These are triggers of episodes, not causes of the disease.

---

## 3. Phenotypes

Only two features have a recorded frequency in HPO: exaggerated startle and infantile feeding difficulty, both 21/21 in the Amish cohort ([HPO annotations, OMIM:608800](https://ontology.jax.org/api/network/annotation/OMIM:608800), citing PMID:15273283). All other frequencies are unquantified.

In the table, "HPO" means that annotation set, "patent" means US7632640B2, "Buyse" means PMID:33075815, "Slater" means PMID:32885560 and "Mazel" means PMID:36082874.

| Phenotype | HPO term | Type | Onset / course | Frequency | Evidence |
|---|---|---|---|---|---|
| Feeding difficulty, often needing a nasogastric tube | HP:0008872 (Feeding difficulties in infancy) | Symptom | Neonatal | 21/21 Amish | HPO; patent |
| Pathological startle with obstructive apnea | HP:0002267 (Exaggerated startle response) | Sign | Early infancy | 21/21 Amish | HPO; patent |
| Goat-like cry | HP:0025431 (Staccato cry) | Sign | From birth | Not quantified | HPO; patent |
| Bradycardia | HP:0001662 (Bradycardia) | Sign | Neonatal; fetal in one Turkish girl | Not quantified | HPO; Buyse |
| Hypothermia | HP:0002045 (Hypothermia) | Sign | Early months | Not quantified | HPO; patent |
| Severe reflux | HP:0002020 (Gastroesophageal reflux) | Symptom | Early months | Not quantified | HPO; patent |
| Laryngospasm | HP:0025425 (Laryngospasm) | Sign | Episodic | Not quantified | HPO; patent |
| Bronchospasm | HP:4000007 (Bronchoconstriction) | Sign | Episodic | Not quantified | HPO; patent |
| Stridor | HP:0010307 (Stridor) | Sign | Not stated | Not quantified | HPO |
| Apnea | HP:0002104 (Apnea) | Sign | Neonatal onward | Both Turkish boys (obstructive and central) | HPO; Buyse |
| Hypoventilation | HP:0002791 (Hypoventilation) | Sign | Neonatal | Both Turkish boys | Buyse |
| Abnormal breathing in sleep | HP:0002793 (Abnormal pattern of respiration) | Sign | Early months | Not quantified | HPO; patent |
| Tongue fasciculation | HP:0001308 (Tongue fasciculations) | Sign | Progressive | Not quantified | HPO; patent |
| Facial weakness | HP:0010628 (Facial palsy) | Sign | Progressive | Not quantified | Patent |
| Ocular palsy | HP:0000602 (Ophthalmoplegia); closest term | Sign | Progressive | Not quantified | Patent |
| Reduced arm reflexes | HP:0012391 (Hyporeflexia of upper limbs) | Sign | Progressive | Not quantified | Patent |
| Poor growth | HP:0001510 (Growth delay) | Sign | Infancy | Not quantified | HPO |
| Hypotonia | HP:0001252 (Hypotonia) | Sign | Neonatal | Both Turkish boys | Buyse |
| Seizures | HP:0001250 (Seizure) | Symptom | Infancy | See below | Buyse; Slater; Mazel |
| Epileptic encephalopathy | HP:0200134 (Epileptic encephalopathy) | Sign | Rapidly progressive | One patient | Mazel |
| Axonal polyneuropathy | HP:0003477 (Peripheral axonal neuropathy) | Investigation | Infancy | One Turkish boy | Buyse |
| Cerebral gray matter degeneration | HP:0002059 (Cerebral atrophy) | Imaging | Seen at 6 months | One Turkish boy | Buyse |
| Delayed visual development | HP:0000505 (Visual impairment) | Sign | Infancy | Both Turkish boys | Buyse |
| Mild T-cell lymphopenia | HP:0005403 (Decreased total T cell count) | Laboratory | Infancy | One patient | Slater |
| Cardiorespiratory arrest and death | HP:0006543 (Cardiorespiratory arrest); HP:0001699 (Sudden death); HP:0001522 (Death in infancy) | Outcome | Before 12 months | Uniformly fatal | HPO; Slater |

**Genital and gonadal features (XY individuals only)**
- HP:0008733 (Dysplastic testis), HP:0000033 (Ambiguous genitalia, male), HP:0000028 (Cryptorchidism), HP:0008708 (Partial development of the penile shaft) and HP:6001316 (Sertoli cell hypoplasia) are annotated by [HPO](https://ontology.jax.org/api/network/annotation/OMIM:608800).
- HP:0000133 (Gonadal dysgenesis) fits the Mazel patient.
- Both Turkish boys had hypogonadism and microgenitalia. In one, the finding was described as "vanishing testes" (Buyse). HP:0000054 (Micropenis) is a reasonable suggested mapping.
- XX infants have normal internal and external reproductive organs ([MedlinePlus](https://medlineplus.gov/genetics/condition/sudden-infant-death-with-dysgenesis-of-the-testes-syndrome/)).

**Epilepsy as phenotypic expansion**
- In the Amish cohort, parents described seizure-like movements, but "EEGs were normal for several cases" ([patent](https://patents.google.com/patent/US7632640B2/en)).
- Epilepsy was later reported in the Slater and Turkish families, then as intractable epileptic encephalopathy in the Mazel patient.
- Mazel et al. concluded that "the recurrent variant p.Val242Glufs*52 appears to be more frequently associated with seizures" ([PMID:36082874](https://pubmed.ncbi.nlm.nih.gov/36082874/), 2022). This rests on very few families.

**Quality of life.** No EQ-5D, SF-36 or similar data were found, and these tools do not suit a disease that is lethal in infancy. The practical burden is tube feeding, stimulus-provoked apnea and continuous risk of arrest.

---

## 4. Genetic and Molecular Information

**Gene.** *TSPYL1*: HGNC:12382 (TSPYL1), NCBI Gene 7259, OMIM 604714, Ensembl ENSG00000189241, UniProt Q9H0U9 ([HGNC](https://rest.genenames.org/fetch/symbol/TSPYL1)). It is a single-exon gene encoding a 437-amino-acid protein (PMID:33075815).

**Reported variants** (NM_003309.4; classifications from [ClinVar](https://www.ncbi.nlm.nih.gov/clinvar/?term=TSPYL1%5Bgene%5D))

| Variant | Class | ClinVar status | Notes |
|---|---|---|---|
| 457_458insG; ClinVar c.460dup (p.Glu154fs), VCV000005385 | Frameshift | Pathogenic; no assertion criteria provided | Amish founder allele; stop at codon 169. Also written c.457dupG |
| c.725_726del (p.Val242GlufsTer52), VCV000805870 | Frameshift | Pathogenic/Likely pathogenic; multiple submitters, no conflicts | Slater infant and Turkish family; linked to seizures |
| c.376C>T (p.Gln126Ter), VCV004884863 | Nonsense | Likely pathogenic; single submitter | SIDDT listed as condition |
| c.214C>T (p.Gln72Ter), VCV004893811 | Nonsense | Likely pathogenic; single submitter | "TSPYL1-related disorder" |
| c.236del (p.Gly79fs), VCV000988762 | Frameshift | Conflicting classifications | – |
| c.920T>C (p.Leu307Ser), VCV001339090 | Missense | Uncertain significance | – |

The two variants in the compound heterozygous Mazel patient were not named in the abstract. This patient was "the first case with compound heterozygous TSPYL1 variants."

**Population frequency**
- c.725_726del (rs775957625) has a frequency of about 2.6 × 10⁻⁵ in gnomAD genomes and 3.4 × 10⁻⁵ in exomes ([Ensembl VEP](https://rest.ensembl.org/vep/human/hgvs/ENST00000368608:c.725_726del?content-type=application/json)).
- Buyse et al. found no homozygotes for this variant in gnomAD, and no other homozygous loss-of-function *TSPYL1* variants there.
- I did not find a gnomAD frequency for the Amish allele.

**Gene constraint and curation**
- pLI is 0 and LOEUF is 1.06, so heterozygous loss appears tolerated, which fits recessive inheritance. ClinGen has not published a curation for the gene. GenCC lists 1 moderate, 2 strong and 1 supportive classification ([ClinGen](https://search.clinicalgenome.org/kb/genes/HGNC:12382)).

**Origin and functional consequence.** Reported variants are germline. The consequence is loss of function through truncation:
- The Amish allele removes the nucleosome assembly protein (NAP) domain, and the protein loses its nuclear localization (PMID:15273283).
- The p.Val242GlufsTer52 allele yields a 292-residue protein. Buyse et al. state that a truncated protein is made "rather than leading to nonsense-mediated decay" and that it is mislocalized to the Golgi.

**Heterozygous missense variants are a separate, unsettled question**
- Vinci et al. screened 100 people with testicular anomalies. They found p.K320R in a 46,XY female with complete gonadal dysgenesis and p.R89H in an azoospermic man ([PMID:19463995](https://pubmed.ncbi.nlm.nih.gov/19463995/), 2009).
- Javaher et al. compared 104 infertile men with 106 controls and concluded that such variants "do not seem to play a major role" in idiopathic male infertility ([PMID:22137496](https://pubmed.ncbi.nlm.nih.gov/22137496/), 2012).
- These findings should not be curated as SIDDT.

**Modifier genes.** None are established. *TSPYL2* is a theoretical candidate from cell studies (section 6).

**Epigenetic information.** No patient methylation or chromatin data were found. The normal protein acts with the histone methyltransferase EZH2 (section 6).

**Chromosomal abnormalities.** No recurrent rearrangement causes SIDDT. ClinVar lists multi-gene 6q deletions and duplications that include *TSPYL1*, reported under other conditions.

---

## 5. Environmental Information

No environmental, lifestyle or infectious cause was found, and no such factor is described in the sources I read. This category is best recorded as not applicable to primary causation.

---

## 6. Mechanism and Pathophysiology

### Ordered causal chain

1. **Biallelic truncating *TSPYL1* variants** lead to a shortened protein lacking the NAP domain. *(Demonstrated: PMID:15273283, PMID:33075815)*
2. **Truncation** results in loss of nuclear localization. The Amish mutant is diffusely cytoplasmic in transfected HeLa cells, and p.Val242GlufsTer52 "was retained in the Golgi of fibroblasts from the three patients." *(Demonstrated in vitro and in patient cells)*
3. **Absence from the nucleus** leads to loss of chromatin and transcriptional regulation. *(Partly demonstrated)* The SIDDT truncation did not bind the transcription factor FOXA1 in HEK293FT cells ([PMID:38588050](https://pmc.ncbi.nlm.nih.gov/articles/PMC11151076/), 2024).
4. **Loss of regulation** then branches:
   - **4a. Cell cycle.** Patient fibroblasts show "prolonged S and G2 phases with reduced cellular proliferation rates." *(Demonstrated)*
   - **4b. TGFβ signaling.** TSPYL1 depletion "increases TGFBR1 expression, upregulates TGFβ signaling, and elevates the protein stability of TSPYL2." *(Demonstrated in A549 cells; relevance to SIDDT inferred)*
   - **4c. Steroidogenesis.** Knockout mouse testis has reduced *Star*, *Cyp11a1*, *Cyp17a1*, *Hsd3b6* and *Hsd17b3* ([PMID:35559922](https://pubmed.ncbi.nlm.nih.gov/35559922/), 2020). *(Demonstrated in mouse; human relevance inferred)*
5. **These cellular defects** lead to organ-level disease along two routes:
   - **5a. Testis (XY only).** Failed testis development, possibly with impaired steroidogenesis, results in inadequate fetal androgen and so to undervirilization. *(Clinical outcome observed; link from step 4 inferred)*
   - **5b. Brainstem and autonomic system.** Abnormal development or function of brainstem circuits leads to dysregulated heart rate, breathing, temperature and airway reflexes. *(Inferred)*
6. **Autonomic instability** results in apnea, laryngobronchospasm and bradycardia. *(Clinically observed)*
7. **A terminal event** causes cardiorespiratory arrest and death before 12 months. *(Outcome observed; exact event inferred)* The patent authors suggest it "may be profound vagally mediated laryngobronchospasm or asystole."

### Supporting detail

**Testis pathway.** According to the patent, Sertoli cells secrete Müllerian inhibiting hormone, but "the Leydig cells do not sustain production of testosterone and dihydrotestosterone throughout fetal life." This would explain normal Müllerian regression alongside incomplete virilization. I found no numeric hormone values to support it.

**Brainstem pathway**
- Buyse et al. propose that TSPYL1 "seems crucial for the development or function of the brainstem as this regulates basic body functions including heart rate and breathing."
- This is not backed by structural pathology. Neuropathology in two Amish infants found normal brain and peripheral nerves, with no brainstem dysplasia or inflammation (patent). MedlinePlus refers to "brainstem abnormalities", which is best read as functional.

**Transcriptional regulation**
- "TSPYL1 partners with the transcription factor FOXA1 and histone methyltransferase EZH2" to repress *TGFBR1* (PMID:38588050).
- The authors suggest "perturbed TGFβ signaling and TSPYL2 stabilization may be the underlying disease mechanism in SIDDT." This is a hypothesis. In the text I could read, the SIDDT mutant was tested for FOXA1 binding only, not for *TGFBR1* repression or EZH2 binding.
- TSPYL1 also regulates *CYP17A1* and *CYP3A4* ([PMID:29027195](https://pubmed.ncbi.nlm.nih.gov/29027195/), 2018), and *CYP1B1* through Wnt/β-catenin signaling ([PMID:36518674](https://pubmed.ncbi.nlm.nih.gov/36518674/), 2022).

**Proteomics.** 2D-DIGE of nuclear extracts from three patients and five controls found 24 upregulated and 20 downregulated proteins, with cell-cycle regulation as the top pathway. KI-67, cyclin B3 and nucleophosmin were raised. Vimentin, NUMA1 and tropomyosins were reduced (PMID:33075815).

**Cardiac involvement.** No heart defect was noticed in the Turkish boy P2. The proteomic network included "cardiomyopathy" pathways and zebrafish had cardiac defects, so a primary cardiac contribution remains open.

**Immune involvement.** The only evidence is mild T-cell lymphopenia in one infant. The authors said it "may represent phenotypic expansion" (PMID:32885560).

**Not available.** I found no disease-specific metabolomics, lipidomics, single-cell, spatial, multi-omics or CRISPR-screen data.

### Suggested ontology terms

- **Biological process:** GO:0008584 (male gonad development); GO:0006334 (nucleosome assembly); GO:0006338 (chromatin remodeling); GO:0000278 (mitotic cell cycle); GO:0007179 (transforming growth factor beta receptor signaling pathway); GO:0061370 (testosterone biosynthetic process); GO:0002027 (regulation of heart rate); GO:0007585 (respiratory gaseous exchange by respiratory system); GO:0022008 (neurogenesis)
- **Molecular function:** GO:0042393 (histone binding)
- **Cell types:** CL:0000178 (Leydig cell); CL:0000216 (Sertoli cell); CL:2000047 (brainstem motor neuron, inferred); CL:0000107 (autonomic neuron, inferred); CL:0000057 (fibroblast, experimental system)
- **Chemical:** CHEBI:17347 (testosterone)

---

## 7. Anatomical Structures Affected

| Level | Structure | Basis |
|---|---|---|
| Primary organ | UBERON:0000473 (testis) | Dysgenesis in XY infants |
| Primary organ (functional) | UBERON:0002298 (brainstem) | Inferred from clinical signs |
| Body system | UBERON:0002410 (autonomic nervous system) | Visceroautonomic dysfunction |
| Body system | UBERON:0000079 (male reproductive system) | Ambiguous genitalia |
| Secondary | UBERON:0001737 (larynx) | Laryngospasm, stridor, abnormal cry |
| Secondary | UBERON:0002048 (lung) | Bronchospasm; alveolar defect shown only in mice |
| Secondary | UBERON:0000948 (heart) | Bradycardia; structural defect shown only in zebrafish |
| Secondary | UBERON:0000956 (cerebral cortex) | Gray matter degeneration in one patient |
| External genitalia | UBERON:0000989 (penis) | Partial shaft development |

**Subcellular.** Normal TSPYL1 is found in the nucleoplasm and GO:0005730 (nucleolus) ([Human Protein Atlas](https://www.proteinatlas.org/ENSG00000189241.json)). One mutant protein accumulates in GO:0005794 (Golgi apparatus).

**Expression.** RNA is "Detected in all" tissues with "Low tissue specificity" (Human Protein Atlas). The patent also reports high expression in fetal brain. Broad expression means tissue pattern alone does not explain the selective phenotype.

**Lateralization.** No source I read specifies laterality.

---

## 8. Temporal Development

- **Onset:** congenital for genital findings, and neonatal for cry, feeding problems and bradycardia. HPO lists HP:0003623 (Neonatal onset) and HP:0003593 (Infantile onset). Fetal bradycardia was recorded at 38 weeks in one girl (PMID:33075815).
- **Course:** a typical sequence is near-normal appearance at birth, autonomic signs within the first months, progressive cranial and upper-body motor weakness, then sudden arrest. No formal staging exists.
- **Pattern:** progressive, with superimposed episodes of apnea and spasm.
- **Epilepsy:** in the Mazel patient, seizures evolved to severe intractable encephalopathy within about one month.
- **Remission:** none reported.
- **Critical periods:** fetal life for virilization, and the first year for lethal events.

---

## 9. Inheritance and Population

**Inheritance.** HP:0000007 (Autosomal recessive inheritance).
- PanelApp records biallelic inheritance with complete penetrance ([PanelApp](https://panelapp.genomicsengland.co.uk/api/v1/genes/TSPYL1/?format=json)).
- The genital phenotype is limited to XY individuals. Neurological and lethal features affect both sexes.
- I found no evidence of anticipation and no reported germline mosaicism.

**Case counts**

| Report | Patients | Ancestry | Genotype |
|---|---|---|---|
| Puffenberger 2004, PMID:15273283 | 21 in 9 sibships | Old Order Amish | Homozygous 457_458insG |
| Slater 2020, PMID:32885560 | 1 | Non-Amish; about 600 Mb absence of heterozygosity | Homozygous c.725_726delTG |
| Buyse 2020, PMID:33075815 | 3 siblings | Turkish; parents second-degree relatives | Homozygous c.725_726delTG |
| Mazel 2022, PMID:36082874 | 1 | Non-consanguineous parents (search extract) | Compound heterozygous |

- Mazel et al. reviewed "26 previously described patients". The three earlier reports above total 25, so one patient is not accounted for in the sources I retrieved. Published cases therefore number about 27.
- I found no new case reports from 2023–2026.

**Prevalence and incidence.** No population-based rate was found. The GARD record appears to carry a US estimate field of "1,000" (search extract). This is inconsistent with about 27 published cases and should not be used.

**Outdated statements to avoid.** MedlinePlus (last updated December 2014) says the disorder has not been reported outside the Amish community and that one mutation explains all cases. Later reports have superseded both claims.

**Founder effect**
- 457_458insG is an Amish founder allele (PanelApp tag "founder-effect"). Mapping placed the locus in "a 3.6-Mb interval on chromosome 6q22.1-q22.31."
- c.725_726delTG has recurred in separate families. Whether this reflects a shared ancestor or repeat mutation is not established.

**Carrier frequency.** A machine-generated summary of part of the patent reported four heterozygotes among Mifflin and Juniata County Amish, and none in Lancaster County, among 58 controls. I could not verify this in the source text, so do not curate it without checking.

**Sex ratio.** I found no male and female counts for the Amish cohort. Autosomal inheritance predicts equal numbers.

---

## 10. Diagnostics

No formal diagnostic criteria were found. Diagnosis rests on recognizing the clinical pattern and confirming biallelic *TSPYL1* variants.

**Clinical clues.** Consider SIDDT in an infant with a staccato, goat-like cry, poor feeding, startle-provoked apnea and autonomic instability, particularly with 46,XY ambiguous or female-appearing genitalia. In XX infants the genital clue is absent, so diagnosis is easily missed.

| Test | Reported finding | Source |
|---|---|---|
| Karyotype | 46,XY in a phenotypically female infant | PMID:32885560 |
| Brain MRI | No structural defect at 3 weeks (P2); "poliodystrophy" at 6 months (P1) | PMID:33075815 |
| EEG | Normal in several Amish infants; multifocal epilepsy in one Turkish boy | Patent; PMID:33075815 |
| Nerve studies | Axonal polyneuropathy in one patient; methods not detailed | PMID:33075815 |
| Lymphocyte count | Mild T-cell lymphopenia in one infant | PMID:32885560 |
| Neuropathology | Normal brain and peripheral nerves in two infants | Patent |
| Autopsy | Reports described as "uninformative" | Patent |

Normal imaging, EEG or autopsy therefore does not exclude SIDDT. No validated circulating biomarker was found.

**Genetic testing**
- **Targeted testing** for 457_458insG suits infants of the at-risk Amish community. The founder-variant assay is described in the patent.
- **Exome sequencing**, NCIT:C101295 (Whole Exome Sequencing), identified the variant in both the Slater and Turkish families.
- **Chromosomal microarray** does not detect these small variants. It showed the large regions of homozygosity that pointed to recessive disease in the Slater infant.
- **Gene panels:** *TSPYL1* carries PanelApp's highest review rating (green) on the sudden death in young people, differences in sex development, and additional paediatric disorders panels. It is amber on the fetal anomalies panel.
- **Test availability:** MedGen lists nine tests in the Genetic Testing Registry.
- **Not indicated for this diagnosis:** mitochondrial DNA and repeat-expansion testing, since no such mechanism is reported.

**Differential diagnosis.** I found no published differential specific to SIDDT. The following is my inference from the phenotype and is not sourced:
- SIDS, MONDO:1010116 (sudden unexpected infant death)
- other causes of MONDO:0020040 (46 XY differences of sex development)
- congenital central hypoventilation
- hereditary hyperekplexia
- inherited arrhythmia
- early infantile epileptic encephalopathy
- salt-wasting adrenal disorders

**Screening.** I found no newborn screening program. Cascade carrier testing in affected families is the logical approach.

---

## 11. Outcome and Prognosis

- **Mortality:** SIDDT is described as "uniformly fatal before the age of 12 months" (PMID:32885560). I found no survivor beyond the first year.
- **Ages at death:**
  - Turkish siblings: 9, 6 and 5 months in the individual descriptions. A summary sentence in the same paper gives 5, 9 and 5 months; the individual descriptions are more specific.
  - Mazel patient: "He died at age 10 months of cardiorespiratory arrest."
  - Amish cohort: the patent gives both "by six months of age" and "before 12 months of age."
- **Morbidity:** tube feeding, recurrent apnea, progressive motor weakness and, in some infants, refractory epilepsy and regression.
- **Recovery:** none reported.
- **Prognostic factors:** none validated. Sex does not change survival. Seizures may be more common with p.Val242Glufs*52.

---

## 12. Treatment

**No disease-modifying treatment was found, and no treatment has been shown to prevent death.** Care is supportive, and no guideline or trial was found. ClinicalTrials.gov returned no studies for *TSPYL1* or this condition ([ClinicalTrials.gov search](https://clinicaltrials.gov/api/v2/studies?query.term=TSPYL1&countTotal=true), checked December 2026).

| Intervention | Evidence in SIDDT | NCIT term |
|---|---|---|
| Tube feeding | Used often in Amish infants and in one Turkish boy | No matching term found |
| Antiseizure medication | One Turkish boy became seizure-free but still died; epilepsy was intractable in the Slater and Mazel patients | NCIT:C264 (Anticonvulsant Agent) |
| Clonazepam for startle | Startle was "unresponsive to clonazepam" | – |
| Drugs for bradycardia | Mentioned in the patent as an option; no outcomes reported | – |
| General supportive care | Standard by default | NCIT:C15747 (Supportive Care) |
| Palliative care | Inferred from the prognosis; not studied | NCIT:C15292 (Palliative Therapy) |

**Interventions without outcome data in the sources I read.** These are mechanically plausible but unsupported by evidence in SIDDT:
- NCIT:C70909 (Mechanical Ventilation)
- NCIT:C15341 (Tracheotomy)
- NCIT:C94198 (Cardiac Pacemaker)
- NCIT:C52006 (Gastrostomy)
- NCIT:C91834 (Fundoplication)

**Advanced therapies.** No gene, cell or RNA-based therapy program was found. Tan et al. raise drug testing in the knockout mouse only as future work.

**Pharmacogenomics.** The common *TSPYL1* variant rs3828743 (p.Pro62Ser) abolishes suppression of *CYP3A4*. It was associated with worse response to CHEBI:68642 (abiraterone) in 87 men with metastatic prostate cancer (PMID:29027195). This is unrelated to SIDDT management.

---

## 13. Prevention

- **Primary prevention** depends on reproductive options for carrier couples. NCIT:C15240 (Genetic Counseling) should convey a 25% recurrence risk per pregnancy when both parents are carriers, following from autosomal recessive inheritance.
- **Carrier testing** is most useful in the Belleville Amish community, in relatives of affected infants, and in consanguineous families with a known variant.
- **Prenatal and embryo testing** are technically feasible once the family variants are known. The patent describes amniocentesis, chorionic villus and embryo testing.
- **Secondary prevention:** early genetic diagnosis can avoid other investigations and inform family planning. It has not been shown to improve survival.
- **Tertiary prevention:** limiting startle triggers and reducing aspiration risk are reasonable inferences from the phenotype, but untested.
- **SIDS risk reduction:** I found no evidence that standard safe-sleep measures alter SIDDT outcome. They remain appropriate general infant care.
- **Not applicable:** immunization, vector control and environmental interventions.

---

## 14. Other Species and Natural Disease

- **Natural disease:** OMIA returned "No phene records found" for *TSPYL1* ([OMIA](https://omia.org/results/?search_type=advanced&gene_symbol=TSPYL1)). No affected breed or veterinary disease was identified.
- **Transmission:** not applicable to a non-infectious genetic disorder.

**Orthologs** ([Alliance of Genome Resources](https://www.alliancegenome.org/api/gene/HGNC:12382/orthologs))

| Species | Gene | Confidence |
|---|---|---|
| NCBITaxon:10090 (Mus musculus) | *Tspyl1*, MGI:1298395, NCBI Gene 22110 | High |
| Rat | *Tspyl1*, RGD:1307726 | Moderate |
| NCBITaxon:7955 (Danio rerio) | *tspy*, ZDB-GENE-030131-9158 | High |
| *Xenopus tropicalis* | *tspyl2* | High |
| *Drosophila* | *Set* | Moderate |
| *C. elegans* | *spr-2* | Moderate |
| *S. cerevisiae* | *VPS75* | High |

The match to NAP/SET-family genes in invertebrates and yeast suggests an ancient chromatin function. The disease phenotype itself is not conserved in full, as the mouse shows.

---

## 15. Model Organisms

| Model | Findings | Matches human disease | Does not match |
|---|---|---|---|
| **Knockout mouse** (CRISPR), PMID:35559922 | Variable survival past weaning depending on genetic background; growth retardation; reduced steroidogenic gene expression | Early lethality, poor growth | Normal testis weight and complete spermatogenesis; serum testosterone in normal range |
| **Knockout mouse**, PMID:38588050 | Most die at about 15 days; "a reduced number of alveoli"; altered TGFβ target genes | Early lethality | "there is no testis dysgenesis"; lung defect not described in patients |
| **IMPC mouse allele**, [Alliance](https://www.alliancegenome.org/api/gene/MGI:1298395/phenotypes?limit=50) | Preweaning lethality, complete penetrance; abnormal vocalization (partly read from a tool summary) | Lethality; vocal change is notable | Autonomic features not described |
| **Zebrafish morpholino**, PMID:33075815 | 52% dead at 5 days vs 11% of controls; smaller heads and eyes; cardiac dilation, bradycardia | Early lethality, bradycardia, neural involvement | No gonadal data found |
| **Patient fibroblasts**, PMID:33075815 | Golgi retention; slowed S/G2; reduced proliferation | Carry the actual human genotype | Not a disease-relevant tissue |
| **Human cell lines**, PMID:38588050 | FOXA1/EZH2 partnership; TGFβ activation on knockdown | Molecular mechanism | Cancer-derived or transformed cells |

**Mouse fertility.** Eleven knockout males paired with 88 females produced one litter, against 53 litters from 11 wild-type males. Progressive sperm motility was 22.3% versus 58.9%, and all 11 knockout males had defective mounting behavior (PMID:35559922).

**Key limitations**
- No model reproduces the combination of testicular dysgenesis and autonomic sudden death.
- The zebrafish work used one splice-blocking morpholino. I found no rescue experiment or stable mutant line, so off-target effects cannot be excluded.
- I found no iPSC-derived neuron, brainstem or gonadal organoid model.

**Applications.** The mouse is suited to studying survival, steroidogenesis, sperm function and lung TGFβ signaling. It is poorly suited to studying testis dysgenesis.

---

## Points Needing Care in Curation

1. **Get the PNAS 2004 full text** before adding phenotype frequencies, hormone values, testis histology or carrier rates.
2. **Mark the brainstem mechanism as inferred.** Neuropathology was normal in the two infants examined.
3. **Mark the TGFβ mechanism as a hypothesis for SIDDT.** It comes from cell lines and mice.
4. **Record epilepsy as a later phenotypic expansion**, mainly reported outside the Amish cohort.
5. **Do not merge heterozygous missense associations** with infertility or isolated 46,XY gonadal dysgenesis into the SIDDT entry.
6. **Harmonize the founder variant.** 457_458insG, c.457dupG and ClinVar c.460dup (p.Glu154fs) appear to describe the same insertion.

## Principal References

| PMID | Citation | Evidence type | Access |
|---|---|---|---|
| [15273283](https://pubmed.ncbi.nlm.nih.gov/15273283/) | Puffenberger et al., PNAS 2004;101:11689–94 | Human genetic, in vitro | Abstract |
| [32885560](https://pubmed.ncbi.nlm.nih.gov/32885560/) | Slater et al., Am J Med Genet A 2020;182:2751–4 | Human case report | Abstract |
| [33075815](https://academic.oup.com/hmg/article/29/20/3431/5929709) | Buyse et al., Hum Mol Genet 2020;29:3431–42 | Human, patient cells, zebrafish | Full text |
| [36082874](https://pubmed.ncbi.nlm.nih.gov/36082874/) | Mazel et al., Am J Med Genet A 2022;188:3540–5 | Human case report and review | Abstract |
| [38588050](https://pmc.ncbi.nlm.nih.gov/articles/PMC11151076/) | Tan et al., Adv Sci 2024;11:e2306486 | In vitro, mouse | Most of full text |
| [35559922](https://pubmed.ncbi.nlm.nih.gov/35559922/) | Peng et al., F S Sci 2020;1:115–23 | Mouse | Abstract |
| [29027195](https://pubmed.ncbi.nlm.nih.gov/29027195/) | Qin et al., Clin Pharmacol Ther 2018;104:201–10 | In vitro, human trial | Abstract |
| [36518674](https://pubmed.ncbi.nlm.nih.gov/36518674/) | Zhu et al., Front Pharmacol 2022;13:1047318 | In vitro | Abstract |
| [16418600](https://pubmed.ncbi.nlm.nih.gov/16418600/) | Hering et al., Genet Med 2006 | Human case-control | Abstract |
| [25449952](https://pubmed.ncbi.nlm.nih.gov/25449952/) | Schubert et al., Mol Cell Probes 2015 | Human case-control | Abstract |
| [19463995](https://pubmed.ncbi.nlm.nih.gov/19463995/) | Vinci et al., Fertil Steril 2009 | Human screening | Abstract |
| [22137496](https://pubmed.ncbi.nlm.nih.gov/22137496/) | Javaher et al., Fertil Steril 2012 | Human case-control | Abstract |
| – | [US7632640B2](https://patents.google.com/patent/US7632640B2/en), Puffenberger and Stephan, granted Dec 2009 | Patent; not peer reviewed | Partial text |

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 13 |
| Resolved | 13 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 8 |
| Quoted claims found in source | 8 |
| Quoted claims **not** found in source | 0 |
| References weighed for topical relevance | 13 |
| On topic | 8 |
| Off topic | 0 |

All extracted references resolved successfully.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 84 |
| Resolved | 80 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 3 |
| Terms whose name was checked | 77 |
| Terms named correctly | 73 |
| Terms named as a **different** term | 1 |
| Terms whose name is worth a second look | 3 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MONDO:0012124` (4 mentions) - the report calls it "sudden infant death-dysgenesis of the testes syndrome", "Mondo"; MONDO calls it **sudden infant death-dysgenesis of the testes syndrome**

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `CL:2000047` (1 mention) - the report calls it "brainstem motor neuron, inferred"; CL calls it **brainstem motor neuron**
- `CL:0000107` (1 mention) - the report calls it "autonomic neuron, inferred"; CL calls it **autonomic neuron**
- `CL:0000057` (1 mention) - the report calls it "fibroblast, experimental system"; CL calls it **fibroblast**

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `MONDO:0012124` - called "sudden infant death-dysgenesis of the testes syndrome", "Mondo"

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `OMIM:608800` (4 mentions)
- `MGI:1298395` (3 mentions)
- `RGD:1307726` (1 mention)