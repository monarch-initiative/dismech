---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-02T20:33:01.902633'
end_time: '2026-12-02T20:35:40.217361'
duration_seconds: 158.31
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: HIV Wasting Syndrome
  mondo_id: MONDO:0005797
  category: ''
  causal_genes: not recorded
  omim_id: not recorded
  synonyms: AIDS wasting syndrome; HIV-associated wasting; Slim disease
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
  web_search_requests: 21
  num_turns: 25
  total_cost_usd: 0.9354253000000002
  session_id: e16e0493-01dc-4ba2-9e25-4839cc0e317b
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 24
  retrieval_calls: 22
  assistant_text_blocks: 1
citation_count: 43
reference_validation:
  total_references: 20
  verified: 20
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 8
  quotes_valid: 5
  quotes_unsupported: 3
  unsupported_quote_references:
  - PMC:PMC3014846
  - PMID:2773823
  - PMID:16123685
  relevance_assessed: 20
  on_topic: 14
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 2
  verified: 1
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 1
  labels_matching: 0
  labels_mismatched: 1
  mislabelled_terms:
  - term_id: MONDO:0005797
    reported_labels:
    - MONDO
    ontology_label: HIV wasting syndrome
  unresolvable_prefixes:
  - ORPHA
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** HIV Wasting Syndrome
- **MONDO ID:** MONDO:0005797 (if available)
- **Causal gene(s):** not recorded
- **OMIM:** not recorded
- **Synonyms:** AIDS wasting syndrome; HIV-associated wasting; Slim disease
- **Category:** 

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **HIV Wasting Syndrome** covering all of the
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

**HIV Wasting Syndrome (MONDO:0005797): research report for the disease knowledge base entry**

**How I read the request:** MONDO:0005797 is HIV wasting syndrome. It is an acquired, infection-driven syndrome, not a Mendelian disease. **It has no causal gene**, which matches "Causal gene(s): not recorded" in the template. The cause is infection with HIV-1, a lentivirus. All genetic sections are therefore marked not applicable.

**Limits on this report:**
- **No direct database access.** Direct PubMed queries were blocked in this run, so all evidence comes from web searches. Each PMID below appeared in a retrieved source.
- **Quotes are not verbatim.** Abstract text came back as search summaries, not exact abstract text. Before importing any quote as an evidence item, check it against PubMed.
- **No ontology IDs except where retrieved.** HPO, GO, CL, UBERON, CHEBI and NCIT suggestions are given as **term labels only**. I did not look up their identifiers in this session, so they need mapping before import.
- **Unverified items are flagged.** Anything I could not confirm is labelled *[not verified]*.

---

## 1. Disease Information

**Overview.** HIV wasting syndrome is defined by:
- involuntary loss of more than 10% of body weight;
- together with chronic diarrhoea, chronic weakness, or documented fever lasting more than 30 days;
- with no explanation other than HIV infection.

It is an AIDS-defining condition. The MeSH scope note describes it as "involuntary weight loss of more than 10 percent with fever or chronic diarrhea or fatigue lasting over 30 days, with no defined cause other than HIV infection" and adds that "a variety of etiologies, which vary among patients, contributes to this syndrome" ([MeSH D019247](https://meshb.nlm.nih.gov/record/ui?ui=D019247); [cdek MeSH hierarchy](https://cdek.wustl.edu/mesh/D019247/)). The US government HIV glossary describes it as involuntary loss of more than 10% of body weight, especially muscle, plus at least 30 days of diarrhoea, weakness, or fever ([clinicalinfo.hiv.gov](https://clinicalinfo.hiv.gov/node/9663)).

**History**
- **"Slim disease," Uganda.** Serwadda et al. (*Lancet* 1985;2(8460):849–852; DOI 10.1016/S0140-6736(85)90122-9) described a wasting illness in Uganda. Because its "major symptoms are weight loss and diarrhoea, it is known locally as slim disease." It was "strongly associated with HTLV-III infection (63 of 71 patients)" and "affects females nearly as frequently as males" ([record](https://nru.uncst.go.ug/items/c2a8a904-c153-47c2-a791-654894901e66); [CEPED](https://archives.ceped.org/orphelins_sida_2006/en/bibliographie/85X.html)). The PMID was not retrieved.
- **CDC case definition, 1987.** The CDC added "HIV wasting syndrome" as a new AIDS indicator condition in the August 14, 1987 MMWR supplement ([CDC Stacks cdc/12139](https://stacks.cdc.gov/view/cdc/12139); [OJP abstract](https://ojp.gov/ncjrs/virtual-library/abstracts/revision-centers-disease-control-cdc-surveillance-case-definition)).

**Identifiers**

| Resource | ID | Source |
|---|---|---|
| MONDO | MONDO:0005797 | [MedGen 87476](https://https.ncbi.nlm.nih.gov/medgen/87476) |
| Orphanet | ORPHA:90081 | MedGen cross-reference (same page) |
| MeSH | D019247 (NLM class WC 503.5; established 1997) | [MeSH](https://meshb.nlm.nih.gov/record/ui?ui=D019247) |
| MedGen | 87476 | [MedGen](https://https.ncbi.nlm.nih.gov/medgen/87476) |
| ICD-10 | B22.2 "HIV disease resulting in wasting syndrome" | *[not verified; check the WHO ICD-10 browser]* |
| ICD-11 | not retrieved | — |
| OMIM | none (non-Mendelian) | — |

**MeSH tree placement:** Infections (C01), urogenital (C12), nutritional and metabolic diseases (C18), and immune system diseases (C20). The heading sits under both "Wasting Syndrome" and "HIV Infections" ([MeSH](https://meshb.nlm.nih.gov/record/ui?ui=D019247)).

**Synonyms:** AIDS wasting syndrome; HIV wasting disease; slim disease ([MeSH](https://meshb.nlm.nih.gov/record/ui?ui=D019247)). Also HIV-associated wasting (HIVAW) and HIV-associated cachexia.

**Source of the information:** Most of it comes from aggregated disease-level resources (MeSH, Orphanet, CDC and WHO definitions) and from clinical cohorts and trials. The OPERA cohort is EHR-derived from people with HIV, i.e. individual patient records ([PMC10712360](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC10712360/)).

---

## 2. Etiology

**Primary cause:** Infection with HIV-1 (infectious). The weight loss itself has several causes, and their mix varies between patients. A 1995 review states the mechanisms are "not well defined, but it is clear that this is a multifactorial process in which the relative contribution of individual etiologic factors vary among patients" (PMID 7613731; [PubMed](https://pubmed.ncbi.nlm.nih.gov/7613731/)).

The mechanisms fall into three groups: "inadequate nutrient intake, nutrient malabsorption, and disturbances in metabolism" ([PMC3014846 case review](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC3014846/)).

**Risk factors (human clinical evidence)**
- **Advanced or uncontrolled HIV.** In the MACS cohort, a CD4 count of at least 200 at diagnosis and treatment with two or more antiretroviral drugs were linked to better survival. By implication, low CD4 count and no ART are risk factors (PMID 12794565; [PubMed](https://pubmed.ncbi.nlm.nih.gov/12794565/)).
- **Opportunistic infections:** disseminated *Mycobacterium avium* complex, cytomegalovirus, and *Pneumocystis* pneumonia ([PMC3014846](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC3014846/)).
- **Modern-ART-era predictors (OPERA cohort):**
  - advanced HIV and comorbidities;
  - Medicaid enrollment (a socioeconomic marker);
  - a dose-response relationship with rising VACS Mortality Index scores ([PMC10712360](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC10712360/)).
- **Hypogonadism.** Low free testosterone is common in men with wasting. The Grinspoon trial (below) enrolled men with free testosterone below 42 pmol/L ([QxMD 9652995](https://read.qxmd.com/read/9652995/effects-of-androgen-administration-in-men-with-the-aids-wasting-syndrome-a-randomized-double-blind-placebo-controlled-trial)).
- **Sex.** In the original Ugandan slim-disease series, females were affected nearly as often as males (Serwadda 1985, above).

**Genetic risk and protective factors:** I found no GWAS, ClinVar or ClinGen evidence for host genetic risk factors specific to wasting. Host genes that affect HIV acquisition or progression would act only indirectly; none were retrieved in this session.

**Environmental protective factors**
- **Effective ART** is the main protective factor. Wasting incidence in MACS fell "most marked[ly]... after 1995" (PMID 12794565).
- **Adequate nutrition and resistance exercise.** See Section 12 ([Cochrane CD004248](https://www.cochrane.org/evidence/CD004248_progressive-resistive-exercise-interventions-adults-living-hivaids)).

**Gene–environment interactions:** No data retrieved.

---

## 3. Phenotypes

Specific frequencies are rarely reported, because the case definition requires the core features.

| Phenotype | Type | Suggested HPO label | Characteristics and evidence |
|---|---|---|---|
| Involuntary weight loss over 10% | Sign | Weight loss | Required by definition ([MeSH](https://meshb.nlm.nih.gov/record/ui?ui=D019247)). Progressive. Even 5–10% loss over 4 months raises the relative risk of death to 2.22 (Wheeler 1998, *JAIDS* 18:80–85; [summary](https://data.zhenzhi.com/details/1/908418668)) |
| Loss of lean body / body cell mass (muscle wasting) | Sign | Generalized muscle atrophy; Cachexia | Body cell mass at death was about 54% of normal (PMID 2773823) |
| Chronic diarrhoea (over 30 days) | Symptom | Chronic diarrhea | One of the alternative required criteria. A main symptom of slim disease (Serwadda 1985) |
| Chronic weakness / fatigue | Symptom | Fatigue; Generalized weakness | Alternative criterion ([clinicalinfo.hiv.gov](https://clinicalinfo.hiv.gov/node/9663)) |
| Persistent fever (over 30 days) | Sign | Recurrent fever / Prolonged fever | Alternative criterion |
| Anorexia / reduced food intake | Symptom | Anorexia; Decreased food intake | Main driver of weight loss (Macallan 1995) |
| Malabsorption | Laboratory / physiological | Malabsorption | A mechanism ([PMC3014846](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC3014846/)) |
| Low free testosterone | Laboratory | Decreased serum testosterone; Hypogonadism | Common in men (PMID 9652995) |
| Hypertriglyceridemia | Laboratory | Hypertriglyceridemia | Correlated with IFN-α (Grunfeld 1991; [PDF](https://www.researchgate.net/profile/William-Doerrler-2/publication/21781447_Lipids_lipoproteins_triglyceride_clearance_and_cytokines_in_Human_Immunodeficiency_Virus_Infection_and_the_Acquired_Immunodeficiency_Syndrome/links/54ad83510cf24aca1c6f61f9/Lipids-lipoproteins-triglyceride-clearance-and-cytokines-in-Human-Immunodeficiency-Virus-Infection-and-the-Acquired-Immunodeficiency-Syndrome.pdf)) |
| Reduced exercise capacity | Functional | Exercise intolerance | Improved by growth hormone (treadmill work output, P = 0.039; PMID 8967667) |
| Low BMI (under 20) | Sign | Decreased body mass index | Used in the OPERA operational definition |

**Onset and age:** Adult onset in the reviewed literature, appearing in advanced HIV disease. In OPERA, incident wasting or low weight occurred a median of 64 months after HIV diagnosis ([PMC10712360](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC10712360/)). I retrieved no data on the paediatric form (growth failure).

**Severity and progression:** Progressive. The rate can be rapid or slow; Macallan studied periods of both.

**Quality of life:** Patients on megestrol reported "improvement in an overall sense of well-being" (PMID 7794302). Testosterone "improves quality of life among androgen-deficient men" (PMID 9652995). I retrieved no EQ-5D or SF-36 values specific to wasting.

---

## 4. Genetic / Molecular Information

**Not applicable (acquired infectious syndrome):**
- causal genes, pathogenic variants, ACMG classification;
- allele frequencies;
- chromosomal abnormalities.

There is no OMIM, ClinVar or GTR entry.

**Relevant molecular players (human and pathogen):**
- **Host cytokines:** TNF, IL1, IL6, IFNA (interferon-α). These are candidate mediators of weight loss (PMID 7613731).
- **Host hormones and growth factors:** GH (pharmacologic use), IGF1, and testosterone (androgen receptor).
- **HIV-1 genes:** Expression of the HIV-1 genome in Tg26 mice is enough to cause wasting (Section 15). That model does not single out a specific viral gene.

**Modifier genes and epigenetics:** No data retrieved.

---

## 7. Anatomical Structures Affected

**Primary organs and tissues**

| Structure (suggested UBERON label) | Involvement |
|---|---|
| Skeletal muscle tissue | Loss of lean / body cell mass (PMID 2773823). In models, fast-glycolytic fibres are selectively atrophied |
| Adipose tissue | Fat loss in wasting. Fat is regained preferentially with megestrol |
| Small intestine (jejunum) and gastrointestinal tract | Enteropathy and malabsorption |
| Lymphoid tissue (gut-associated lymphoid tissue) | Early site of viral replication in SIV models |
| Liver | Cytokine-stimulated triglyceride synthesis (HepG2 data) |
| Testis / hypothalamic–pituitary axis | Hypogonadism |

**Body systems:** digestive, immune, endocrine and metabolic, musculoskeletal.

**Cell types (suggested CL labels):**
- CD4-positive, alpha-beta T cells (depleted by HIV);
- macrophages (cytokine source and viral reservoir);
- skeletal muscle fibres (fast type II) and satellite cells;
- enterocytes;
- adipocytes;
- hepatocytes.

**Subcellular level (suggested GO-CC labels):** sarcomere/myofibril (protein loss); proteasome complex; extracellular space (cytokines). Mostly inferred.

**Lateralization:** Bilateral and systemic.

---

## 8. Temporal Development

- **Onset:** Insidious or subacute, usually in advanced HIV disease (adult). The definition requires symptoms for more than 30 days.
- **Stages:**
  - WHO clinical stage 2: moderate unexplained weight loss of less than 10%;
  - WHO clinical stage 3: severe unexplained weight loss of more than 10%;
  - WHO clinical stage 4: HIV wasting syndrome ([WHO adult staging card](https://globalhealth.iu.edu/research/iedea-main-page/member-portal/documents/public/dm-reference/WHO_StagingCardsAdult.pdf); [OpenLearn](https://www.open.edu/openlearncreate/mod/oucontent/view.php?id=106&section=1.6.5)).
- **Course without treatment:** Progressive to death. Kotler found that death came at a predictable degree of tissue depletion (body cell mass about 54% of normal; weight about 66% of ideal), "independent of the specific cause" (PMID 2773823).
- **Remission:** Treatment-induced, through ART, treating opportunistic infections, and anabolic or appetite therapy.
- **Critical window:** Early weight loss of 5% or more is already prognostic (Wheeler 1998). This supports early intervention.
- **Time trends:** In MACS, incidence per 1,000 person-years was:

| Period | Incidence per 1,000 person-years |
|---|---|
| 1988–1990 | 7.5 |
| 1991–1993 | 14.4 |
| 1994–1995 | 22.1 |
| 1996–1999 | 13.4 |

([MACS 1987–1999 analysis](https://bvbvf1.bib-bvb.de/vufind/PrimoRecord/cdi_proquest_miscellaneous_71950937); PMID 12794565)

---

## 9. Inheritance and Population

**Inheritance:** Not applicable (acquired). Penetrance, anticipation, founder effects and carrier frequency are not applicable.

**Epidemiology**
- **Pre-ART era (MACS):** incidence as in Section 8.
- **Early ART era (Nutrition for Healthy Living cohort, 1995–2003):** "the risk of ≥5% unintentional weight loss over 6-month intervals is on the rise... despite better control of HIV infection" (PMID 16123685; [PubMed](https://pubmed.ncbi.nlm.nih.gov/16123685/)).
- **Modern ART era (OPERA, US):**
  - Period prevalence of HIV-associated wasting or low weight was 12% in both 2012–2015 and 2016–2020.
  - Among 67,119 people with HIV and no prior wasting, 7% developed it.
  - Reference: AIDS Res Hum Retroviruses, Dec 2023, DOI 10.1089/aid.2023.0048 ([PMC10712360](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC10712360/)). PMID 37489298 is indicated by a [catalogue record](https://searchworks.jioinstitute.edu.in/articles/cmedm__37489298) *[verify]*.

**Geography:** Worldwide wherever HIV occurs. It was first characterised in East Africa (Uganda/Tanzania) as slim disease.

**Sex ratio:** Close to 1:1 in the Ugandan series (Serwadda 1985). Most US trials enrolled mainly men. No other systematic sex-ratio data were retrieved.

---

## 10. Diagnostics

**Clinical criteria**
- **CDC 1987 / MeSH:** over 10% involuntary weight loss, plus over 30 days of chronic diarrhoea, or weakness, or fever; no other cause ([MeSH](https://meshb.nlm.nih.gov/record/ui?ui=D019247)).
- **WHO:** stage 4 condition; fever or diarrhoea lasting more than one month ([WHO staging card](https://globalhealth.iu.edu/research/iedea-main-page/member-portal/documents/public/dm-reference/WHO_StagingCardsAdult.pdf)).
- **Alternative research thresholds:**
  - over 5% loss in 6 months, or over 10% in 12 months ([Mediclinic](https://www.mediclinic.co.za/en/infohub-corporate/conditions/hiv-wasting-syndrome.html));
  - BMI under 20 (OPERA);
  - weight under 90% of ideal body weight (trial entry criteria, PMID 8967667).

**Laboratory and biomarker workup**
- HIV viral load and CD4 count.
- Serum free and total testosterone (PMID 9652995).
- Triglycerides.
- Inflammatory markers: CRP and IFN-α were raised in AIDS; TNF was not consistently raised (Grunfeld 1991, above).
- Testing for opportunistic infections: MAC blood culture, CMV, and stool studies for diarrhoea ([PMC3014846](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC3014846/)).

**Body composition measurement**
- Total-body potassium counting (body cell mass; PMID 2773823).
- Dual-energy X-ray absorptiometry and bioelectrical impedance are commonly used for lean mass. *[These two were not retrieved this session.]*

**Energy balance studies:** Indirect calorimetry and doubly-labelled water (Macallan 1995).

**Pathology:** Enteropathy with villus blunting and crypt hyperplasia (documented in the SIV model; see Section 15).

**Differential diagnosis:**
- opportunistic infections such as MAC, CMV and tuberculosis;
- malignancy, e.g. lymphoma;
- depression or poor food access;
- hypogonadism;
- drug adverse effects.

The definition requires excluding a concurrent cause.

**Genetic and omics testing:** Not applicable.

**Screening:** Regular weight monitoring of people with HIV. Grinspoon advocated screening all men with wasting for hormone deficiency ([ScienceDaily 1998](https://www.sciencedaily.com/releases/1998/07/980708085254.htm)). That is an expert opinion, not a guideline.

---

## 11. Outcome / Prognosis

**Mortality**
- Death from wasting occurs at about 54% of normal body cell mass and about 66% of ideal body weight (Kotler 1989, PMID 2773823; [PubMed](https://pubmed.ncbi.nlm.nih.gov/2773823/)).
- Relative risk of death with 5–10% weight loss over 4 months, compared with no loss (n = 2,382):
  - death: 2.22;
  - opportunistic complications: 1.89;
  - for 0–5% loss, RR of death 1.26 (Wheeler 1998, *JAIDS*).
- **Modern ART era (OPERA):** incident wasting or low weight carried an adjusted hazard ratio for death of 1.96 (95% CI 1.68–2.27) ([AMiner](https://aminer.org/pub/660cf1f913fb2c6cf6144f02/incident-hiv-associated-wasting-low-weight-is-associated-with-nearly-doubled-mortality)). Published 2024; I did not confirm the PMID.
- A 2024 systematic review and meta-analysis covers weight loss and mortality on HAART ([PMC10762994](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC10762994/)); details not extracted.

**Prognostic factors:**
- CD4 count of at least 200 and ART with two or more drugs predict better survival (PMID 12794565).
- VACS Index score.
- Magnitude and rate of weight loss.

**Complications:** opportunistic infections (wasting influences OI risk; PMID 12794565), functional decline, and death.

**Recovery:** Partial, with treatment of the underlying HIV and supportive or anabolic therapy.

---

## 12. Treatment

| Intervention (suggested NCIT label) | Mechanism | Evidence |
|---|---|---|
| **Antiretroviral therapy** | Suppresses HIV replication | Associated with falling wasting incidence and better survival (PMID 12794565) |
| **Somatropin (recombinant human growth hormone; Serostim)** | GH receptor agonist; anabolic | RCT, n = 178, 0.1 mg/kg/day (about 6 mg) for 12 weeks. Weight +1.6 ± 3.7 kg, lean body mass +3.0 ± 3.0 kg, less body fat, better treadmill work output (P = 0.039). "Safe and potentially effective" (Schambelan 1996, PMID 8967667; [QxMD](https://read.qxmd.com/read/8967667/recombinant-human-growth-hormone-in-patients-with-hiv-associated-wasting-a-randomized-placebo-controlled-trial-serostim-study-group)). FDA accelerated approval 1996; full approval August 2003 ([i-Base](https://i-base.info/htb/11752)). Label dose 0.1 mg/kg daily, maximum 6 mg ([DailyMed](https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=62b01d29-90f0-45b2-a0c4-3a750ba36c8a); [Drugs.com](https://drugs.com/pro/serostim.html)) |
| **Megestrol acetate** | Progestin; appetite stimulant | RCT, n = 271, 100/400/800 mg/day for 12 weeks. At 800 mg, 64.2% gained at least 2.27 kg vs 21.4% on placebo (P < 0.001). Improved appetite, intake and well-being (Von Roenn 1994, PMID 7794302; [PubMed](https://pubmed.ncbi.nlm.nih.gov/7794302)). The gain is mainly fat (Oster 1993 abstract) |
| **Dronabinol** | Cannabinoid (CB1) agonist | RCT, n = 139, 2.5 mg twice daily. Appetite +38% vs +8% (P = 0.015). Weight change not significant (P = 0.14) (Beal 1995, PMID 7730690; [PubMed](https://pubmed.ncbi.nlm.nih.gov/7730690/)). Adverse effects: euphoria, dizziness, thinking abnormalities |
| **Testosterone (physiologic replacement)** | Androgen receptor agonist | RCT, n = 51 hypogonadal men. Increased lean body mass and quality of life (Grinspoon 1998, PMID 9652995) |
| **Anabolic steroids (class)** | Androgenic/anabolic | Cochrane review of 13 RCTs: lean body mass +1.3 kg (95% CI 0.6–2.0), weight +1.1 kg. Heterogeneous trials; "treatment recommendations cannot be made" ([Cochrane CD005483](https://www.cochrane.org/evidence/CD005483_anabolic-steroids-treatment-weight-loss-hiv-infected-individuals)) |
| **GH + IGF-1 combination** | Anabolic | Waters 1996 (n = 60): modest weight gain; not recommended (same *Annals* issue, pp. 865–872) |
| **Progressive resistance exercise** | Muscle hypertrophy | At least 3 sessions a week for at least 6 weeks is safe and improves strength, weight and body composition ([Cochrane CD004248](https://www.cochrane.org/evidence/CD004248_progressive-resistive-exercise-interventions-adults-living-hivaids); [O'Brien 2017, PMC5389006](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC5389006/)). Testosterone plus exercise trial, *Annals* 2000 ([summary](https://read.qxmd.com/read/9652995/effects-of-androgen-administration-in-men-with-the-aids-wasting-syndrome-a-randomized-double-blind-placebo-controlled-trial)) |
| **Treatment of opportunistic infections and diarrhoea; nutritional support** | Removes the cause; restores intake | Supported by mechanistic reviews (PMID 7613731) |

**Historical trials:** NCT00002300 (megestrol dose comparison) and NCT00002067 (megestrol 800 mg vs placebo) ([ClinicalTrials.gov](https://clinicaltrials.gov/study/NCT00002300)).

**Not applicable:** gene therapy, cell therapy, RNA therapy, and pharmacogenomics specific to wasting. None were retrieved.

**Treatment approach (synthesised from the sources):**
1. Confirm the weight loss.
2. Exclude and treat opportunistic infections, diarrhoea, and reduced intake.
3. Optimise ART.
4. Check testosterone and replace it if low.
5. Use an appetite stimulant for anorexia (megestrol, dronabinol).
6. Use somatropin for lean-mass loss.
7. Add resistance exercise.

---

## 13. Prevention

- **Primary:** Prevent HIV infection, using standard HIV prevention measures. These were not specifically retrieved this session. There is no vaccine.
- **Secondary:** Early ART and regular weight monitoring. Even 5% loss is prognostic (Wheeler 1998), which supports early detection.
- **Tertiary:** Treat opportunistic infections, give nutritional support, and use resistance exercise to preserve lean mass (Cochrane CD004248).
- **Genetic counselling:** Not applicable.

---

## 14. Other Species / Natural Disease

**SIV in rhesus macaques (*Macaca mulatta*)** produces wasting with enteropathy. NCBI Taxon IDs were not retrieved.
- **Early enteropathy:** infected cells appear in gut-associated lymphoid tissue within about a week ([PMC1900106](https://pmc.ncbi.nlm.nih.gov/articles/PMC1900106)).
- **Malabsorption:** present in 8 of 9 infected monkeys, including asymptomatic animals ([scilit](https://scilit.net/publications/7cb95a232b2290906833a4ce49d45dda)).
- **Histology:** villus blunting, crypt hyperplasia, and depressed jejunal digestive enzymes (Heise 1993; [record](https://acnpsearch.tweb-dev.unibo.it/singlejournalindex/43815635)).
- **Rapid progressors:** these animals develop wasting from severe SIV enteropathy without opportunistic infections ([PMC1900277](https://pmc.ncbi.nlm.nih.gov/articles/PMC1900277)).

**Other species:** I retrieved no data on naturally occurring lentiviral wasting in companion animals (for example FIV in cats) or on OMIA entries.

**Zoonotic potential:** HIV-1 originated from cross-species transmission of primate SIV. That is background knowledge, not retrieved here.

---

## 15. Model Organisms

| Model | Type | Recapitulation | Source |
|---|---|---|---|
| **Tg26 HIV-1 transgenic mouse (homozygous)** | Transgenic | "Reproduces the wasting syndrome of AIDS patients." Fast-glycolytic fibres atrophied (EDL, gastrocnemius); oxidative soleus spared. Inflammation blunts regeneration; satellite cells have no intrinsic defect | [Frontiers in Bioscience 2008, DOI 10.2741/2886](https://www.imrpress.com/journal/FBL/13/8/10.2741/2886) |
| **HIV-1 transgenic rat** | Transgenic | Muscle atrophy from increased protein breakdown (higher urinary 3-methylhistidine and atrogin-1), not reduced synthesis | [PMC2575896](https://pmc.ncbi.nlm.nih.gov/articles/PMC2575896); [Penn State](https://pure.psu.edu/en/publications/skeletal-and-cardiac-myopathy-in-hiv-1-transgenic-rats/) |
| **CD4C/HIV transgenic mouse** | Transgenic | Severe late cachexia resembling cancer-cachexia models | [Retrovirology/AIDS Res Ther 2008, DOI 10.1186/1742-6405-5-8](https://doi.org/10.1186/1742-6405-5-8) |
| **SIV-infected rhesus macaque** | Infection (nonhuman primate) | Enteropathy, malabsorption, wasting; closest to human disease | See Section 14 |

**Limitations:**
- Transgenic rodents do not have productive infection, CD4 depletion with opportunistic infections, or ART exposure.
- Macaque studies are expensive and small.

**Databases:** MGI and RGD entries were not retrieved.

---

## Evidence gaps

- I retrieved no GWAS, epigenomic, single-cell or omics studies specific to HIV wasting.
- No paediatric (growth failure) data.
- No ICD-11 code; the ICD-10 code is unverified.
- No quality-of-life instrument values.
- No current WHO or DHHS treatment guideline text.
- PMIDs were not retrieved for Serwadda 1985, Macallan 1995 (*NEJM* 333:83–88), Wheeler 1998 (*JAIDS* 18:80–85), the OPERA mortality paper, and Grunfeld 1991. Look these up before creating evidence items.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 20 |
| Resolved | 20 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 8 |
| Quoted claims found in source | 5 |
| Quoted claims **not** found in source | 3 |
| References weighed for topical relevance | 20 |
| On topic | 14 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMC:PMC3014846` *(abstract only)*: "inadequate nutrient intake, nutrient malabsorption, and disturbances in metabolism"
  - Text part not found as substring: 'inadequate nutrient intake, nutrient malabsorption, and disturbances in metabolism' (note: only abstract available for PMID:21209738, full text may contain this excerpt)
- `PMID:2773823` *(abstract only)*: "independent of the specific cause"
  - closest text in source: "We conclude that death from wasting in AIDS is related to the magnitude of tissue depletion and is independent of the underlying cause of wasting"
- `PMID:16123685` *(abstract only)*: "the risk of ≥5% unintentional weight loss over 6-month intervals is on the rise... despite better control of HIV infection"
  - closest text in source: "In summary, we have found that the risk of > or =5% unintentional weight loss over 6-month intervals is on the rise in our cohort of HIV-infected participants, despite better control of HIV infection in recent years"

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 2 |
| Resolved | 1 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Terms whose name was checked | 1 |
| Terms named correctly | 0 |
| Terms named as a **different** term | 1 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MONDO:0005797` (3 mentions) - the report calls it "MONDO"; MONDO calls it **HIV wasting syndrome**

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `ORPHA`.