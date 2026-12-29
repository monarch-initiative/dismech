---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-26T16:24:03.622468'
end_time: '2026-12-26T16:30:19.311467'
duration_seconds: 375.69
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Neurodevelopmental Disorder with Microcephaly, Absent Speech, and
    Hypotonia
  mondo_id: MONDO:0976126
  category: Mendelian
  causal_genes: FLVCR1
  omim_id: OMIM:621060
  synonyms: NEDMISH; FLVCR1-related severe developmental disorder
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
  web_search_requests: 8
  num_turns: 17
  total_cost_usd: 1.0391108800000002
  session_id: db16c168-2855-424d-82de-da396a579ae8
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 118
  retrieval_calls: 116
  assistant_text_blocks: 2
citation_count: 13
reference_validation:
  total_references: 13
  verified: 13
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 6
  quotes_valid: 2
  quotes_unsupported: 4
  unsupported_quote_references:
  - PMC:PMC10888986
  - PMID:39306721
  - PMID:37100056
  relevance_assessed: 13
  on_topic: 7
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 80
  verified: 43
  not_found: 0
  obsolete: 0
  unverifiable: 32
  confabulation_rate: 0.0
  labels_checked: 38
  labels_matching: 37
  labels_variant: 1
  not_configured: 5
  not_configured_terms:
  - OMIM:621060
  - OMIM:609033
  - DOID:0051030
  - DOID:0060308
  - MGI:2444881
  service_unreachable: 30
  obsolescence_unchecked: 11
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Neurodevelopmental Disorder with Microcephaly, Absent Speech, and Hypotonia
- **MONDO ID:** MONDO:0976126 (if available)
- **Causal gene(s):** FLVCR1
- **OMIM:** OMIM:621060
- **Synonyms:** NEDMISH; FLVCR1-related severe developmental disorder
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Neurodevelopmental Disorder with Microcephaly, Absent Speech, and Hypotonia** covering all of the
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

Still researching: I have the main cohort paper. Next I'm looking up the published version, the mechanism papers, and the ontology IDs.

# Neurodevelopmental Disorder with Microcephaly, Absent Speech, and Hypotonia (NEDMISH; FLVCR1-related)

**Scope:** This report covers the disease with ID MONDO:0976126 (neurodevelopmental disorder with microcephaly, absent speech, and hypotonia), OMIM:621060, which is caused by **biallelic variants in *FLVCR1*** (HGNC:24682; OMIM gene 609144). *FLVCR1* encodes a plasma-membrane transporter for choline and ethanolamine. This is a different condition from the milder FLVCR1 disorders (posterior column ataxia with retinitis pigmentosa, PCARP, and the retinopathy–sensory neuropathy syndrome, OMIM:609033 / MONDO:0100449). It is also different from *FLVCR2*-related Fowler syndrome.

**Limits of the evidence:**
- Almost all disease-specific data come from one multicentre cohort. The published version is Calame et al., *Genet Med* 2025, PMID 39306721; the earlier medRxiv preprint is PMID 38405817 / PMC10888986.
- I could not get the full text of the published paper or of OMIM (403). I only read its abstract as returned by Europe PMC, and could quote at most a few words of it.
- Most per-feature frequencies below come from a summary of the **preprint** (27 individuals). I could not check them against the published table (30 patients), and they should be confirmed there.
- Wherever this report gives frequencies, it says which version they come from.

---

## 1. Disease Information

**Overview.** NEDMISH is an autosomal recessive, severe neurodevelopmental disorder. It is caused by homozygous or compound heterozygous variants in *FLVCR1* on chromosome 1q32.

The Disease Ontology (DOID:0051030) defines it as "An autosomal recessive intellectual developmental disorder that is characterized by global developmental delay, hypotonia with virtually no motor skill acquisition..." and that it "has_material_basis_in homozygous or compound heterozygous mutation in the FLVCR1 gene on chromosome 1q32." The definition cites PMID 39306721 (https://disease-ontology.org/term/DOID:0051030/owl).

The published cohort abstract reports 30 patients from 23 unrelated families. They had "severe developmental disorders with profound developmental delay, microcephaly", brain malformations ranging from mild brain-volume loss to hydranencephaly, epilepsy, spasticity and premature death. The most severely affected also had macrocytic anemia and skeletal malformations, overlapping with *Flvcr1*-knockout mice and Diamond–Blackfan anemia (DBA) (PMID 39306721; https://pubmed.ncbi.nlm.nih.gov/39306721).

**Identifiers**

| Resource | ID |
|---|---|
| MONDO | MONDO:0976126 (neurodevelopmental disorder with microcephaly, absent speech, and hypotonia), confirmed in OLS4 |
| OMIM (phenotype) | 621060 |
| OMIM (gene) | 609144 (*FLVCR1*), per Genomics England PanelApp |
| Disease Ontology | DOID:0051030; parent DOID:0060308 (autosomal recessive intellectual developmental disorder) |
| NCBI Gene | 28982; "NEDMISH" is listed as a gene alias (https://www.ncbi.nlm.nih.gov/gene/28982) |
| Orphanet / ICD-10 / ICD-11 / MeSH | No disease-specific code found; not available |

**Synonyms:** NEDMISH; FLVCR1-related severe developmental disorder. The preprint title describes it as part of a "pleiotropic disease spectrum from adult neurodegeneration to severe developmental disorders" (PMC10888986).

**Source type:** The data are aggregated case-series data from research and clinical exome sequencing. They are not derived from EHR data.

## 2. Etiology

**Causal factors.**
- The cause is genetic: biallelic germline *FLVCR1* variants, mostly missense, but also nonsense, frameshift, splice-site and start-loss variants (PanelApp; PMC10888986).
- The variants reduce FLVCR1-mediated choline and ethanolamine uptake and/or disrupt mRNA splicing (PMID 39306721).
- **Genetic risk factors:**
  - Biallelic pathogenic *FLVCR1* alleles.
  - Parental consanguinity raises the chance of homozygosity. The preprint summary reports consanguinity in about 14 of 20 families; this is unverified.
  - Severity appears to depend on residual transport activity: the preprint proposes "an allele-specific gene dosage model in which phenotypic severity reflects residual FLVCR1 activity."
- **Modifier genes:** None reported.
- **Environmental risk factors:** None reported.
- **Protective factors:** None established in humans.
  - In mice, maternal/in-utero choline supplementation partially rescues *Flvcr1*-knockout embryonic lethality. Kenny et al. (*Cell Metab* 2023, PMID 37100056) state: "Flvcr1 knockout mice are embryonic lethal, which is partially rescued by choline supplementation."
  - Choline is therefore a plausible, but unproven, nutritional modifier.
- **Gene–environment interaction:** No human data exist. The hypothesis that dietary choline/ethanolamine availability interacts with residual transporter activity is inferred from the mouse rescue data.

## 3. Phenotypes

**Onset:** congenital or neonatal. Some cases are stillbirths or prenatal.
**Severity:** severe to profound in the NEDMISH group.
**Course:** static encephalopathy with high early mortality.

The frequencies below are for the **severe group (17 individuals) in the preprint**, taken from a summary of the full text that I could not verify. Where a figure was verified on PanelApp, that is noted.

| Phenotype | Frequency (severe group, preprint) | HPO |
|---|---|---|
| Profound global developmental delay / no motor milestones | essentially all | HP:0011344 (Severe global developmental delay); HP:0001263 (Global developmental delay) |
| Intellectual disability | severe–profound | HP:0002187 (Profound intellectual disability) |
| Absent speech (non-verbal) | 17/17 | HP:0001344 (Absent speech) |
| Microcephaly | 17/17. PanelApp (verified): severe microcephaly (Z < −3) in 12/27 of the whole cohort | HP:0000252 (Microcephaly) |
| Reduced brain volume | 17/17. PanelApp: reduced brain volume in 19 of the cohort | HP:0002059 (Cerebral atrophy) |
| Hydranencephaly-like thin cortical rim / hydrocephalus ex vacuo | 2 individuals | HP:0002324 (Hydranencephaly); HP:0000238 (Hydrocephalus) |
| Hypotonia | 12/13 | HP:0001252 (Hypotonia) |
| Epilepsy | 11/12 | HP:0001250 (Seizure) |
| Spasticity | 8/13 | HP:0001257 (Spasticity) |
| Macrocytic anemia | 5/12 | HP:0001972 (Macrocytic anemia) |
| Limb/digital malformations (DBA-like) | 7/17 | HP:0001155 (Abnormality of the hand); HP:0001172 (Abnormal thumb morphology) |
| Craniofacial malformations | 4/17 | e.g., HP:0000175 (Cleft palate); exact features not verified |
| Optic atrophy | 8/12 | HP:0000648 (Optic atrophy) |
| Retinitis pigmentosa | 3/12. PanelApp: eye phenotype in 15 of the cohort | HP:0000510 (Rod-cone dystrophy) |
| Scoliosis | 5/12 | HP:0002650 (Scoliosis) |
| Stillbirth | 3. PanelApp (verified): "3 stillborn" | HP:0003826 (Stillbirth) |
| Premature death | 14/17. PanelApp: 10 died before age 5 | HP:0003819 (Death in childhood) |

**Likely features not reported:** Feeding difficulties (HP:0011968), dysphagia (HP:0002015) and cerebral visual impairment (HP:0100704) are plausible in children this severely affected, but I did not retrieve frequencies for them.

**The milder end of the spectrum** (outside NEDMISH; 10 individuals in the preprint) includes ataxia (HP:0001251), sensory neuropathy (HP:0000763), retinitis pigmentosa and hereditary spastic paraplegia.

**Quality of life:** No EQ-5D, SF-36 or other QoL data have been published. The impact is total dependence for all daily activities, inferred from absent speech, absent motor skills and refractory epilepsy.

## 4. Genetic / Molecular Information

**Gene:**
- *FLVCR1* (HGNC:24682), also known as *MFSD7B* and *SLC49A1* (NCBI Gene 28982).
- It encodes a major facilitator superfamily (MFS) transporter.
- Its paralog *FLVCR2* is HGNC:20105.

**Variant spectrum.** The preprint reports 20 variants (18 novel). Variant names below come from the unverified preprint summary.
- Missense: c.1390G>A p.(Gly464Ser) homozygous; c.1328T>G p.(Leu443Pro); c.574T>C p.(Cys192Arg); c.915T>G p.(Ser305Arg); c.1235G>C p.(Gly412Ala); c.1019C>T p.(Thr340Ile); c.1225C>T p.(Ser409Pro); c.1261G>A p.(Asp421Asn); c.382T>A p.(Tyr128Asn); c.757T>G p.(Phe253Val); c.502C>G p.(Leu168Val); c.1028T>C p.(Ile343Thr), homozygous and mild.
- Nonsense / frameshift: p.(Leu390*), p.(Gln400*), p.(Tyr363*), c.153_154insC p.(Ala52Argfs*38), c.215dupC p.(Glu74Argfs*16).
- Splice / start: c.884-3C>G; c.1593+5_1593+8del; c.1_18del (homozygous, mild).

The published version reports 30 patients and about 22 variants, 20 of them novel (Baylor College of Medicine news release: https://www.bcm.edu/news/one-gene-provides-diagnoses-for-30-patients-whose-condition-was-unexplained-for-years).

**Key genotype–phenotype points.**
- "The most severely affected individuals, including three individuals with homozygous pLoF variants" share features with knockout mice and DBA (preprint abstract).
- "Pathogenic FLVCR1 missense variants primarily lie within transmembrane domains" (preprint abstract). The summary places severe missense variants mainly in TM9–11.
- "Several variants disrupt splicing in a mini-gene assay which may contribute to genotype-phenotype correlations" (preprint abstract).

**ACMG classification / ClinVar:** I did not retrieve per-variant ClinVar classifications.

**Population frequency:** "All pathogenic FLVCR1 variants were rare and absent in the homozygous state in gnomAD" (PanelApp curator summary of PMID 39306721).

**Origin:** Germline. Somatic variants are not relevant.

**Functional consequence:**
- The variants cause hypomorphic or complete loss of function.
- Missense variants reduce choline transport to 0–55% and ethanolamine transport to 0–49% of wild type. Protein levels and plasma-membrane localization are largely normal, except p.Gly412Ala, which is retained intracellularly. These figures are from the preprint summary.
- Minigene assays show exon skipping for c.884-3C>G (exon 3), c.1593+5_1593+8del (exon 9), and c.1261G>A and c.1235G>C (exon 6).

**Modifier genes, epigenetics and chromosomal abnormalities:** None reported. The disease is not caused by structural variants or chromosomal abnormalities.

## 5. Environmental Information

No environmental, lifestyle or infectious causes are known. Dietary choline is relevant only as a hypothesised modifier (see Sections 2 and 12).

## 6. Mechanism / Pathophysiology

**Causal chain**

1. Biallelic *FLVCR1* pLoF, splice or transmembrane-domain missense variants **lead to** reduced or absent functional FLVCR1 at the plasma membrane (demonstrated in vitro; PMID 39306721).
2. Loss of FLVCR1 **results in** impaired cellular uptake of choline and ethanolamine.
   - FLVCR1 and FLVCR2 "facilitate the transport of choline and ethanolamine across the plasma membrane" as uniporters. Their binding pockets are lined by conserved Trp/Tyr residues that "confer selectivity for choline and ethanolamine through cation–π interactions" (Ri et al., *Nature* 2024, PMID 38778100).
   - "Loss of FLVCR1 in human cells strongly impairs choline metabolism due inhibition of choline import" (PMID 37100056).
3. Reduced substrate import **leads to** reduced flux into the Kennedy pathway (CDP-choline and CDP-ethanolamine branches), which lowers synthesis of phosphatidylcholine and phosphatidylethanolamine. This is demonstrated in cells; in patient tissues it is inferred.
4. **Branch A: mitochondria and stress signalling (mouse and cells).** Phospholipid deficiency **leads to** mitochondrial structural defects and **activates** the integrated stress response via HRI kinase. "Cells and mice lacking FLVCR1 exhibit structural defects in mitochondria" and "upregulate integrated stress response (ISR) through heme-regulated inhibitor (HRI) kinase" (PMID 37100056). Separately, a 2026 study links FLVCR1 deficiency to mitochondrial energetic failure in sensory neuropathy (Europe PMC record PMID 41691085, title only retrieved).
5. **Branch B: brain.** In rapidly dividing neural progenitors and in growing neurons and glia, insufficient membrane phospholipid synthesis plus mitochondrial/ISR stress **is proposed to result in** failure of brain growth. The outcomes are microcephaly, reduced brain volume and, at the extreme, a hydranencephaly-like picture. This step is **inferred**: it has not been shown directly in patient or model brain.
6. **Branch C: erythropoiesis and skeleton.** In erythroid progenitors and in the developing limbs and craniofacial structures, loss of FLVCR1 **leads to** defective erythropoiesis and malformations. *Flvcr1*-knockout mice show "embryonic lethality, absent erythropoiesis, craniofacial and limb malformations" (preprint). Patients show macrocytic anemia and DBA-like skeletal anomalies. The historical explanation was heme export; the current explanation is choline/ethanolamine transport, and the relative contribution of the two is still debated.
7. **Clinical manifestations:**
   - Steps 5 **→** profound developmental delay, absent speech, hypotonia, epilepsy and spasticity.
   - Step 6 **→** anemia and limb anomalies.
   - Photoreceptor and optic-nerve degeneration **→** retinal dystrophy and optic atrophy.
   - The sum **→** early death.
8. **Severity modulation:** Residual transport activity sets the severity. pLoF/pLoF genotypes and stillbirth sit at one end; hypomorphic alleles causing adult retinopathy or ataxia sit at the other (preprint dosage model).

**Suggested GO terms:**
- GO:0015871 (choline transport)
- GO:0034229 (ethanolamine transport)
- GO:0015220 (choline transmembrane transporter activity)
- GO:0034228 (ethanolamine transmembrane transporter activity)
- GO:0006656 (phosphatidylcholine biosynthetic process)
- GO:0006646 (phosphatidylethanolamine biosynthetic process)
- GO:0140467 (integrated stress response signaling)
- GO:0007420 (brain development)
- GO:0030218 (erythrocyte differentiation)
- GO:0097037 (heme export): historical/disputed function

**Suggested CL terms:**
- CL:0011020 (neural progenitor cell)
- CL:0000540 (neuron)
- CL:0000128 (oligodendrocyte): inferred, because myelin is phospholipid-rich
- CL:0000038 (erythroid progenitor cell)
- CL:0000765 (erythroblast)
- CL:0000210 (photoreceptor cell)

**Suggested CHEBI terms:**
- CHEBI:15354 (choline)
- CHEBI:16000 (ethanolamine)
- CHEBI:18132 (phosphocholine)
- CHEBI:16436 (CDP-choline)
- CHEBI:64482 (phosphatidylcholine)
- CHEBI:16038 (phosphatidylethanolamine)
- CHEBI:30413 (heme)

**Structural biology:**
- Ri et al. solved inward-facing cryo-EM structures of FLVCR1 at 2.9 Å (PDB 8UBW–8UC0). They report FLVCR1 Km values of about 47 µM for choline and about 8 µM for ethanolamine. Structure-guided mutants (FLVCR1 N133, E367) separate ethanolamine transport from choline transport (PMID 38778100).
- A companion paper shows that the paralog FLVCR2 is the main choline transporter at the blood–brain barrier (Cater et al., *Nature* 2024, doi:10.1038/s41586-024-07326-y).

**Not available:** omics, single-cell, metabolomics or lipidomics data from patients. The authors call for measuring choline and ethanolamine levels in patients (preprint summary).

## 7. Anatomical Structures Affected

- **Primary:**
  - UBERON:0000955 (brain), especially UBERON:0000956 (cerebral cortex), with microcephaly and volume loss.
  - UBERON:0000966 (retina) and the optic nerve.
- **Secondary:**
  - UBERON:0002371 (bone marrow), causing macrocytic anemia.
  - UBERON:0001434 (skeletal system) and UBERON:0002101 (limb), with digital/limb malformations and scoliosis.
  - Craniofacial structures.
- **Milder FLVCR1 phenotypes involve** UBERON:0002240 (spinal cord; posterior columns) and UBERON:0000044 (dorsal root ganglion).
- **Subcellular:** GO:0005886 (plasma membrane), where FLVCR1 acts. GO:0005739 (mitochondrion) is the downstream site of dysfunction.
- **Laterality:** bilateral and symmetric (CNS, retina).

## 8. Temporal Development

- **Onset:** congenital or prenatal. Stillbirths and neonatal deaths occur.
- **Course:** severe static developmental encephalopathy without milestone acquisition. Epilepsy and spasticity emerge in infancy or childhood. Retinal/optic degeneration may be progressive.
- **Duration and mortality:** lifelong. Death before adulthood occurred in 14/17 of the preprint's severe group (unverified), and PanelApp reports 10 deaths before age 5.
- **Remission:** none.
- **Critical period:** prenatal and early postnatal brain growth. The window for any choline-based intervention would theoretically be prenatal or very early, by analogy with the in-utero rescue in mice. This is inferred.

## 9. Inheritance and Population

- **Inheritance:** autosomal recessive (HP:0000007 (Autosomal recessive inheritance)). PanelApp lists "BIALLELIC, autosomal or pseudoautosomal."
- **Penetrance:** apparently complete for biallelic severe alleles. Expressivity across the FLVCR1 spectrum is highly variable and allele-dependent.
- **Not reported:** anticipation, germline mosaicism, and formal founder alleles. Recurrent homozygous p.(Gly464Ser) was seen in two families (preprint summary).
- **Prevalence:** unknown (ultra-rare; about 30 patients published).
- **Carrier frequency:** not established. Pathogenic alleles are rare in gnomAD.
- **Populations:** families of South Asian, Middle Eastern, European and North African ancestry, with frequent consanguinity (preprint summary, unverified).
- **Sex ratio:** no sex bias expected; not reported.

## 10. Diagnostics

- **Genetic testing:**
  - Exome or genome sequencing is the diagnostic route; all cases were found "from research and clinical exome sequencing" (preprint abstract).
  - *FLVCR1* is on Genomics England panels: Severe microcephaly (Green since March 2026), Intellectual disability, Hereditary ataxia, Retinal disorders and Limb disorders (https://panelapp.genomicsengland.co.uk/panels/162/gene/FLVCR1/).
  - Suggested terms: NCIT:C101295 (Whole Exome Sequencing).
- **RNA studies:** RNA studies or minigene assays are useful for intronic and exonic splice-altering variants (preprint).
- **Functional assay:** A research choline/ethanolamine uptake assay supports pathogenicity of missense variants. It is not a clinical test.
- **Imaging:** Brain MRI shows reduced brain volume, ranging up to a hydranencephaly-like thin cortical rim (HP:0002324 (Hydranencephaly)) and ventriculomegaly (HP:0002119 (Ventriculomegaly)).
- **Other tests:** EEG for epilepsy, ophthalmologic exam/ERG for retinopathy, and a complete blood count (macrocytic anemia).
- **Biomarkers:** No validated biomarker exists. Plasma choline, phosphocholine and ethanolamine are candidates. Kenny et al. identified *FLVCR1* as a GWAS determinant of plasma phosphocholine and phosphatidylcholine (PMID 37100056).
- **Differential diagnosis:**
  - Diamond–Blackfan anemia: anemia and thumb anomalies, but no severe neurodevelopmental phenotype.
  - Fowler syndrome (*FLVCR2*): proliferative vasculopathy/hydranencephaly.
  - Other primary microcephalies and developmental and epileptic encephalopathies.
  - Disorders of the Kennedy pathway (e.g., *PCYT1A*, *PCYT2*, *CHKB*).
  - PCARP (milder *FLVCR1* phenotype).
- **Formal diagnostic criteria and newborn screening:** none.

## 11. Outcome / Prognosis

- **Prognosis:** poor. There are stillbirths, and most severe patients die in childhood (Section 8). Formal survival curves have not been published.
- **Morbidity:** profound intellectual and motor disability, absence of speech, epilepsy, spasticity, visual impairment and anemia.
- **Prognostic factors:** genotype and residual transport activity. Biallelic pLoF variants give the most severe, DBA-like phenotype, while hypomorphic missense variants give milder disease (preprint).
- **Not available:** QoL measures and prognostic biomarkers.

## 12. Treatment

**No disease-specific therapy** exists, and there are no clinical trials. A ClinicalTrials.gov search was not performed here, and none are referenced in the sources I retrieved.

- **Supportive care:**
  - Antiseizure medication: NCIT:C264 (Anticonvulsant Agent).
  - Physical therapy: NCIT:C15302 (Physical Therapy).
  - Occupational therapy: NCIT:C121351 (Occupational Therapy).
  - Speech/communication support (NCIT term not found; closest is NCIT:C19177 (Speech Therapist)).
  - Feeding support and gastrostomy if needed: NCIT:C52006 (Gastrostomy).
  - Spasticity and scoliosis management.
  - Transfusion for anemia if needed: NCIT:C15192 (Blood Transfusion).
- **Experimental / hypothesis-driven: choline (± ethanolamine) supplementation**, NCIT:C1505 (Dietary Supplement).
  - The rationale is the partial rescue of *Flvcr1*-knockout embryos by choline (PMID 37100056).
  - A 2026 study title proposes "Choline as a Potential Therapy" for FLVCR1-related retinal degeneration (Europe PMC PMID 41125404; only the title was retrieved).
  - According to the preprint summary, the authors note that supplementation has not been tested in patients. They draw an analogy with riboflavin transporter deficiency and recommend measuring metabolite levels first.
- **Not available:** gene, cell, RNA, targeted or immune therapies, and pharmacogenomics.

## 13. Prevention

- **Primary prevention:** carrier testing in at-risk (including consanguineous) families once the familial variants are known; prenatal diagnosis; and preimplantation genetic testing. No NCIT terms were found for the last two.
- **Genetic counseling:** NCIT:C15240 (Genetic Counseling). Recurrence risk is 25% per pregnancy for carrier parents.
- **Secondary prevention:** early diagnosis by exome sequencing in infants with congenital microcephaly. Prenatal ultrasound may detect microcephaly or limb anomalies (inferred).
- **Tertiary prevention:** seizure control, orthopaedic surveillance for scoliosis and contractures, hematologic monitoring, and ophthalmology follow-up.
- **Not applicable:** vaccination and public-health or environmental measures.

## 14. Other Species / Natural Disease

- **Naturally occurring disease:** none reported in animals. OMIA was not searched successfully.
- **Orthologs:**
  - Mouse *Flvcr1*: MGI:2444881 (https://www.informatics.jax.org/marker/MGI:2444881); NCBITaxon:10090 (Mus musculus).
  - A zebrafish ortholog record exists in ZFIN (ZDB-GENE-041014-359, surfaced by search but not opened); NCBITaxon:7955 (Danio rerio).
- **Conservation:** The Trp/Tyr substrate-binding residues are "fully conserved" across FLVCR1 and FLVCR2 (PMID 38778100). FLVCR-family choline transport is conserved across eukaryotes (Life Sci Alliance 2026, PMID 42114998; abstract fragment only).
- **Zoonotic potential:** not applicable.

## 15. Model Organisms

- **Mouse constitutive *Flvcr1* knockout:**
  - Embryonic lethal, with "absent erythropoiesis, craniofacial and limb malformations" and hepatic iron accumulation (preprint background).
  - Kenny et al. show mitochondrial structural defects and ISR activation, and partial rescue of embryonic lifespan by in-utero choline: "choline supplementation *in utero* significantly extended developmental lifespan" (PMID 37100056).
  - It recapitulates the most severe human (pLoF/DBA-like) end of the spectrum.
  - **Limitation:** embryonic lethality prevents study of postnatal brain development. Brain-specific phenotypes were not reported in the text I could read.
- **Mouse neonatal/inducible deletion:** causes severe macrocytic anemia (preprint background).
- **MGI disease page:** lists "Models (0)" for DOID:0051030, so no mouse model is formally annotated to NEDMISH.
- **Cellular models:**
  - *FLVCR1*-knockout human cell lines, used for CRISPR screens, which found that phospholipid salvage is synthetic-lethal with FLVCR1 loss (PMID 37100056).
  - Heterologous transport assays (cells, Xenopus oocytes).
  - Patient fibroblasts, from milder sensory neuropathy cases.
- **Not available:** iPSC-derived neural or organoid models of NEDMISH, and zebrafish NEDMISH models.
- **Resources:** MGI, ZFIN, PDB 8UBW–8UC0.

---

### Key sources
- Calame DG et al. *Genet Med* 2025;27(1):101273. PMID 39306721. doi:10.1016/j.gim.2024.101273. https://pubmed.ncbi.nlm.nih.gov/39306721; open access via UCL Discovery: https://discovery.ucl.ac.uk/id/eprint/10202978/
- Preprint: medRxiv 10.1101/2024.02.09.24302464; PMID 38405817; https://www.ncbi.nlm.nih.gov/pmc/articles/PMC10888986/
- Kenny TC et al. *Cell Metab* 2023;35:1057–1071. PMID 37100056. https://pmc.ncbi.nlm.nih.gov/articles/PMC10367582
- Ri K et al. *Nature* 2024;630:501–508. PMID 38778100. https://www.ncbi.nlm.nih.gov/pmc/articles/PMC11168923/
- Cater RJ et al. *Nature* 2024 (FLVCR2 at the blood–brain barrier). https://www.nature.com/articles/s41586-024-07326-y.pdf
- Genomics England PanelApp, FLVCR1: https://panelapp.genomicsengland.co.uk/panels/162/gene/FLVCR1/
- Disease Ontology DOID:0051030: https://disease-ontology.org/term/DOID:0051030/owl
- MGI OMIM:621060 page: https://www.informatics.jax.org/disease/OMIM:621060
- NCBI Gene 28982: https://www.ncbi.nlm.nih.gov/gene/28982
- Zanin Venturini DI … Chiabrando D. "FLVCR1-related diseases: from clinical heterogeneity to mechanistic insights" (2026 review), PMID 42183043. https://iris.unito.it/handle/2318/2141094
- BCM news release: https://www.bcm.edu/news/one-gene-provides-diagnoses-for-30-patients-whose-condition-was-unexplained-for-years

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 13 |
| Resolved | 13 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 6 |
| Quoted claims found in source | 2 |
| Quoted claims **not** found in source | 4 |
| References weighed for topical relevance | 13 |
| On topic | 7 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

3 of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMC:PMC10888986`: "pleiotropic disease spectrum from adult neurodegeneration to severe developmental disorders"
  - closest text in source: "Here, we demonstrate rare genetic variation in the choline and ethanolamine transporter gene FLVCR1 causes a broad and pleiotropic recessive disease spectrum ranging from adult neurodegeneration to severe developmental disorders"
- `PMID:39306721` *(abstract only)*: "All pathogenic FLVCR1 variants were rare and absent in the homozygous state in gnomAD"
  - closest text in source: "Although Flvcr1-/- mice exhibit skeletal malformations and defective erythropoiesis reminiscent of Diamond-Blackfan anemia (DBA), biallelic FLVCR1 variants in humans have previously only been linked to childhood or adult-onset ataxia, sensory neuropathy, and retinitis pigmentosa"
- `PMID:37100056` *(abstract only)*: "Loss of FLVCR1 in human cells strongly impairs choline metabolism due inhibition of choline import"
  - closest text in source: "Loss of FLVCR1 in human cells strongly impairs choline metabolism due to the inhibition of choline import"
- `PMID:37100056` *(abstract only)*: "choline supplementation *in utero* significantly extended developmental lifespan"
  - closest text in source: "Finally, Flvcr1 knockout mice are embryonic lethal, which is partially rescued by choline supplementation"

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 80 |
| Resolved | 43 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 32 |
| Not in the configured ontologies | 5 |
| Terms whose name was checked | 38 |
| Terms named correctly | 37 |
| Terms named as a **different** term | 0 |
| Terms whose name is worth a second look | 1 |

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `UBERON:0002240` (1 mention) - the report calls it "spinal cord; posterior columns"; UBERON calls it **spinal cord**, and lists "spinal cord structure" among its other names

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `OMIM:621060` (4 mentions)
- `OMIM:609033` (1 mention)
- `DOID:0051030` (7 mentions)
- `DOID:0060308` (1 mention)
- `MGI:2444881` (3 mentions)

### Terms the ontology service could not be reached for

30 term(s) could not be checked because the ontology service was unreachable (a timeout, 5xx, 408 or 429), not because anything looks wrong with them. Re-run when the service is reachable -- the label cache resumes, so only the unresolved terms are retried:

- `MONDO:0100449` (1 mention)
- `HP:0011344` (1 mention)
- `HP:0000238` (1 mention)
- `HP:0001252` (1 mention)
- `HP:0000648` (1 mention)
- `HP:0000510` (1 mention)
- `HP:0002650` (1 mention)
- `HP:0011968` (1 mention)
- `HP:0002015` (1 mention)
- `HP:0100704` (1 mention)
- `GO:0015871` (1 mention)
- `GO:0034229` (1 mention)
- `GO:0034228` (1 mention)
- `GO:0006646` (1 mention)
- `GO:0140467` (1 mention)
- `GO:0030218` (1 mention)
- `CL:0011020` (1 mention)
- `CL:0000128` (1 mention)
- `CL:0000038` (1 mention)
- `CL:0000765` (1 mention)
- `CHEBI:15354` (1 mention)
- `CHEBI:16000` (1 mention)
- `UBERON:0001434` (1 mention)
- `GO:0005886` (1 mention)
- `GO:0005739` (1 mention)
- `HP:0002119` (1 mention)
- `NCIT:C15302` (1 mention)
- `NCIT:C15192` (1 mention)
- `NCIT:C1505` (1 mention)
- `NCBITaxon:7955` (1 mention)

### Terms whose obsolescence could not be checked

11 term(s) resolved, so they exist, but the ontology service was unreachable for the deprecation check -- treat their obsolescence as unknown rather than clean, and re-run to confirm:

- `MONDO:0976126` (2 mentions)
- `HP:0002059` (1 mention)
- `HP:0002324` (2 mentions)
- `HP:0001972` (1 mention)
- `HP:0003826` (1 mention)
- `GO:0006656` (1 mention)
- `UBERON:0000955` (1 mention)
- `UBERON:0000956` (1 mention)
- `NCIT:C101295` (1 mention)
- `NCIT:C264` (1 mention)
- `NCIT:C19177` (1 mention)

43 of 80 terms resolved to a current term; the rest could not be looked up either way.