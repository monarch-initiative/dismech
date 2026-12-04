---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-04T19:51:39.828233'
end_time: '2026-12-04T19:54:31.060328'
duration_seconds: 171.23
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: ADGRG1-related Bilateral Perisylvian Polymicrogyria
  mondo_id: MONDO:0014333
  category: Mendelian
  causal_genes: ADGRG1
  omim_id: OMIM:615752
  synonyms: polymicrogyria, bilateral perisylvian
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
  web_search_requests: 11
  num_turns: 17
  total_cost_usd: 0.7829880700000001
  session_id: 4dbc2098-83b7-412b-8cb6-d4c8c1475ce8
  stop_reason: end_turn
  permission_denials: 3
  denied_tools:
  - Bash
  tool_calls: 17
  retrieval_calls: 14
  assistant_text_blocks: 2
citation_count: 22
reference_validation:
  total_references: 16
  verified: 13
  not_found: 3
  unverifiable: 0
  confabulation_rate: 0.188
  quotes_checked: 3
  quotes_valid: 3
  relevance_assessed: 13
  on_topic: 5
  unresolved_references:
  - DOI:10.1126/science.1244392
  - DOI:10.1186/s43042-024-00499-1
  - DOI:10.1093/brain/awq259
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 39
  verified: 34
  not_found: 0
  obsolete: 0
  unverifiable: 5
  confabulation_rate: 0.0
  labels_checked: 7
  labels_matching: 5
  labels_variant: 2
  unresolvable_prefixes:
  - OMIM
  - MIM
  - ORPHA
  - NC_000016.10
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** ADGRG1-related Bilateral Perisylvian Polymicrogyria
- **MONDO ID:** MONDO:0014333 (if available)
- **Causal gene(s):** ADGRG1
- **OMIM:** OMIM:615752
- **Synonyms:** polymicrogyria, bilateral perisylvian
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **ADGRG1-related Bilateral Perisylvian Polymicrogyria** covering all of the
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

I'm pulling key details from the Bae et al. 2014 paper, the main source for OMIM 615752, and checking a few more references.

**Scope note:** This report covers MONDO:0014333 / OMIM:615752, *polymicrogyria, bilateral perisylvian, autosomal recessive* (BPPR). Its causal gene is **ADGRG1** (formerly GPR56; HGNC:4512; NCBI Gene 9289; chromosome 16q21). It is a different entity from the better-known ADGRG1 disease, bilateral frontoparietal polymicrogyria (BFPP). BFPP is caused by mutations in the protein-coding part of ADGRG1. BPPR is caused by a homozygous 15-bp deletion in a non-coding regulatory element that sits upstream of an alternative first exon (exon 1m, "e1m"). BFPP data appear here only where they help explain gene function, and they are labelled as such.

**Tooling note:** Direct PubMed and OMIM queries were not available in this session. Facts come from web search results and one full-text retrieval (Bae et al. 2014, PMC4480613). PMIDs are given only where a retrieved source showed them; anything not verified is marked. The OMIM 615752 clinical synopsis itself could not be retrieved.

---

## 1. Disease Information

**Overview.** BPPR is a rare, autosomal recessive malformation of cortical development. It was defined by Bae et al. (Science 2014;343:764–768; PMID 24531968; doi 10.1126/science.1244392; https://pmc.ncbi.nlm.nih.gov/articles/PMC4480613).
- They describe "a 15–base pair deletion mutation in a regulatory element of GPR56 that **selectively disrupts human cortex surrounding the Sylvian fissure bilaterally** including 'Broca's area,' the primary language area" ([PMC4480613](https://pmc.ncbi.nlm.nih.gov/articles/PMC4480613); [eScholarship](https://escholarship.org/content/qt1n04w7zj/qt1n04w7zj.pdf?t=rsgdra)).
- The authors conclude that "control of GPR56 expression pattern by multiple alternative promoters can influence stem cell proliferation, gyral patterning, and, potentially, neocortex evolution."

**Identifiers**

| Resource | ID | Source |
|---|---|---|
| MONDO | MONDO:0014333 ("polymicrogyria, bilateral perisylvian, autosomal recessive") | [SAIL concept library](https://conceptlibrary.saildatabank.com/api/v1/ontology/node/MONDO:0014333/) |
| OMIM | 615752 (BPPR) | [LOVD](https://databases.lovd.nl/shared/diseases/04073); [Pharos](https://pharos.nih.gov/idg/diseases/MIM:615752) |
| UMLS / MedGen | C3810405 | [GTR](https://https.ncbi.nlm.nih.gov/gtr/conditions/C3810405) |
| GARD | 0016009 | SAIL record above |
| Orphanet | ORPHA:98889 is the general "Bilateral perisylvian polymicrogyria" grouping, not specific to ADGRG1 | [GARD JSON](https://rarediseases.info.nih.gov/assets/singles/6011.json); [Phenodis](https://iegext02.helmholtz-munich.de/phenodis/disease/show/8169) |
| ICD-10 | Q04.3 (other reduction deformities of brain; usual code for PMG). Not retrieved this session. | — |
| MeSH | Polymicrogyria (descriptor). Not retrieved this session. | — |

**Synonyms:** BPPR; PMGR; bilateral perisylvian polymicrogyria, autosomal recessive; ADGRG1 (GPR56) promoter-related perisylvian polymicrogyria. GTR also lists "cortical dysplasia, complex, with other brain malformations 14B (bilateral perisylvian)" ([GTR](https://https.ncbi.nlm.nih.gov/gtr/conditions/C3810405)).

**Data source type:** Everything known comes from one published case series of 5 patients in 3 families (Bae 2014), plus aggregated database entries (OMIM, MONDO, LOVD). There are no EHR or registry data.

---

## 2. Etiology

**Causal factor.** The cause is genetic: a homozygous deletion of one copy of a 15-bp tandem repeat.
- The repeat lies in a conserved cis-regulatory element less than 150 bp upstream of the transcription start site of non-coding exon 1m of ADGRG1.
- "The mutated element normally contains two copies of a 15–base pair (bp) tandem repeat, but all affected individuals have a homozygous deletion of one 15-bp repeat" ([PMC4480613](https://pmc.ncbi.nlm.nih.gov/articles/PMC4480613)).

**Genetic risk factors**
- The only risk factor is being homozygous for the deletion, which requires two carrier parents.
- The two Irish-American families share a haplotype, which points to a common founder.
- The Turkish family carries the same deletion on a different haplotype, so the deletion arose independently there and may be a recurrent mutation (PMC4480613).

**Environmental risk factors:** None known. Non-genetic causes of perisylvian PMG in general, such as congenital CMV and prenatal ischemia, are differential diagnoses, not risk factors for this genetic form. No data were retrieved on them this session.

**Protective factors and gene–environment interactions:** None reported. Not applicable or no data.

---

## 3. Phenotypes

The only source is 5 patients (Bae 2014), so frequencies are approximate. Clinical details were in Supplementary Table S1, which was not retrieved.

| Phenotype | HPO term | Onset | Frequency / notes |
|---|---|---|---|
| Bilateral perisylvian polymicrogyria | HP:0012650 (Perisylvian polymicrogyria); HP:0002126 (Polymicrogyria) | Congenital (prenatal) | 5/5. Inferior and middle frontal gyri of prefrontal and motor cortex affected; temporal lobes mildly affected. Broca's area (both sides) most severely affected. |
| Widened Sylvian fissure | HP:0100952 (Enlarged sylvian cistern) | Congenital | Reported on MRI |
| Irregular protrusions of white matter into the cortex | HP:0002500 (Abnormality of the cerebral white matter) | Congenital | "abnormal and highly irregular white matter protrusions" |
| Seizures, drug-resistant | HP:0001250 (Seizure); HP:0032895 (Drug-resistant epilepsy, suggested) | 7 months to 10 years | Reported as "refractory seizures"; frequency not specified in the main text |
| Intellectual disability | HP:0001249 | Childhood | Reported |
| Language impairment / delayed speech | HP:0002463 (Language impairment); HP:0000750 (Delayed speech and language development) | Childhood | Reported; consistent with Broca's area involvement |
| No motor disability | Normal motor function (no HPO "absent" term; annotate as excluded HP:0001270, Motor delay) | — | Explicitly stated. This is a key difference from BFPP. |

All features come from Bae 2014, [PMC4480613](https://pmc.ncbi.nlm.nih.gov/articles/PMC4480613).

- **Not reported:** oromotor dysfunction (pseudobulbar palsy, drooling). This is typical of perisylvian PMG in general ([GeneReviews PMG overview, NBK1329](https://ncbi.nlm.nih.gov/books/NBK1329)) but was not described for these patients.
- **Not reported:** cerebellar and brainstem features (see Diagnostics).
- **Quality of life:** No formal measures. By inference, refractory epilepsy and language and intellectual impairment are the main burdens.
- **Course:** The malformation is static. The seizures are chronic.

---

## 4. Genetic / Molecular Information

**Gene.** ADGRG1 (adhesion G protein-coupled receptor G1; HGNC:4512; NCBI Gene 9289; 16q21; NC_000016.10:57619738–57665567; 20 exons) ([NCBI Gene](https://www.ncbi.nlm.nih.gov/gene/9289)). OMIM gene entry 604110 was not retrieved this session.

**Pathogenic variant**
- **Type:** an in-frame-irrelevant non-coding deletion. It is a 15-bp deletion of one unit of a 2-copy tandem repeat in a regulatory element of the e1m promoter.
- **Nomenclature:** The paper gives no HGVS name or coordinates; it gives only the linkage interval 16q12.2–21. The element was found by sequencing 38 conserved non-exonic elements after no mutations were found in the coding exons (PMC4480613).
- **Classification:** OMIM and LOVD treat it as disease-causing. A ClinVar classification was not retrieved.
- **Population frequency:** "absent from thousands of control chromosomes in the Single-Nucleotide Polymorphism Database and 1000 Genomes database" (PMC4480613). gnomAD frequency was not retrieved.
- **Origin:** Germline. Parents are heterozygous carriers with no obvious clinical signs.
- **Functional consequence:** a regulatory, region-specific loss of expression (hypomorphic). The deletion lowers binding of the RFX transcription factors (RFX1 and RFX3) by 60–70%. It removes e1m-driven ADGRG1 expression in lateral cortex while keeping medial expression. The protein-coding sequence is unchanged.

**Gene architecture (key to the mechanism)**
- Human ADGRG1 has at least 17 alternative transcription start sites, each with its own non-coding first exon. All of them splice to the same coding sequence starting at exon 3.
- e1m is the most strongly transcribed first exon in fetal human brain.
- Mouse has 5 non-coding first exons; human has more than 17 (PMC4480613).

**Contrast with BFPP (same gene, different disease).** BFPP is caused by homozygous coding variants (missense, truncating, splice).
- Piao et al. 2004 (Science 303:2033–2036) found 8 independent mutations in 22 BFPP patients from 12 pedigrees. The PMID 15044805 was seen on only one secondary source ([UCSF listing](https://neurograd.ucsf.edu/node/72316)).
- Piao et al. 2005 found homozygous GPR56 mutations in all 29 patients with typical BFPP (PMID 16240336; https://pubmed.ncbi.nlm.nih.gov/16240336/).
- Disease mutations impair trafficking of the receptor to the cell surface (PMID 17576745; https://pubmed.ncbi.nlm.nih.gov/17576745/).

**Modifier genes, epigenetics, chromosomal abnormalities:** None reported for BPPR. Chromosomal causes of perisylvian PMG in general (22q11.2 and 1p36 deletions) belong in the differential diagnosis ([NBK1329](https://ncbi.nlm.nih.gov/books/NBK1329)).

---

## 5. Environmental Information
No environmental, lifestyle or infectious factors are known for this monogenic form. Not applicable.

---

## 6. Mechanism / Pathophysiology

**Causal chain**
1. A homozygous 15-bp deletion in the e1m regulatory element of ADGRG1 **leads to** loss of one of the two tandem RFX-binding repeats. *(Demonstrated: human genetics.)*
2. Loss of the repeat **results in** 60–70% less binding by RFX1 and RFX3. *(Demonstrated in vitro; RFX3 occupancy confirmed by ChIP-seq.)*
3. Less RFX binding **leads to** failure of e1m promoter activity in lateral cortical progenitors. In mice, the mutant reporter "drives expression in medial, but not lateral, cortex or lateral ganglionic eminence," and dominant-negative RFX blocks the normal promoter but not the mutant one. *(Demonstrated in mouse transgenic reporters and cortical cultures; Rfx4 ablation lowers Gpr56 expression.)*
4. Lateral expression is lost because the human (and gyrencephalic-mammal) e1m element directs expression to lateral cortex. Elements from marmoset, dolphin and cat drive similar patterns. RFX3 and RFX7 are most abundant in human fetal ventrolateral prefrontal cortex. This **results in** region-specific loss of ADGRG1 in progenitors around the developing Sylvian fissure. *(Partly inferred: no human fetal tissue from patients was studied.)*
5. Loss of ADGRG1 in progenitors **leads to** fewer progenitors dividing. Gpr56 knockout mice have fewer PH3+ mitotic and TBR2+ intermediate progenitors at E14.5, and mice carrying human GPR56 have more. The authors propose that ADGRG1 stabilises the basal processes of radial glia. *(Mouse data; applying this to the human perisylvian region is inferred.)*
   - **Branch 5b, inferred by analogy with BFPP and knockout mice:** ADGRG1 on migrating neurons and radial glia binds collagen III, couples to Gα12/13 and activates RhoA. This normally stops neuronal migration and keeps the pial basement membrane intact. Losing it leads to breaches in the pial basement membrane and neurons migrating past it, giving cobblestone-like ectopia. Sources: Luo et al. 2011 PNAS, PMID 21768377 ([PMC3150909](https://pmc.ncbi.nlm.nih.gov/articles/PMC3150909)); Li et al. 2008, PMID 18509043 (https://pubmed.ncbi.nlm.nih.gov/18509043/); interaction with α3β1 integrin, PMID 23874761 (https://pubmed.ncbi.nlm.nih.gov/23874761/).
   - **Branch 5c, inferred:** ADGRG1 on oligodendrocyte precursors, activated by microglial transglutaminase-2 together with laminin, drives their proliferation and myelination ([Giera 2018 eLife, PMC5980231](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC5980231/)). Whether this contributes to the white matter changes in BPPR is unknown.
6. Disturbed progenitor growth and lamination in the perisylvian cortex **results in** bilateral perisylvian polymicrogyria, worst in Broca's area, with irregular white matter protrusions. *(Seen in human MRI.)*
7. The perisylvian and Broca's area malformation **leads to** refractory epilepsy, language impairment and intellectual disability. Motor function is spared because the malformation is regional. *(Clinical association; the anatomy-to-symptom link is inferred.)*

**Detail**
- **Pathways:** Transcriptional control by the RFX family (RFX1, RFX3, RFX4, RFX7). Adhesion GPCR signalling: collagen III → ADGRG1 → Gα12/13 → RhoA. TG2/laminin → ADGRG1 in oligodendrocyte precursors.
- **Suggested GO terms:** GO:0021987 cerebral cortex development; GO:0021801 cerebral cortex radial glia-guided migration; GO:0061351 neural precursor cell proliferation; GO:0007189 / GO:0007186 G protein-coupled receptor signaling pathway; GO:0035023 regulation of Rho protein signal transduction; GO:0006357 regulation of transcription by RNA polymerase II; GO:0042552 myelination.
- **Suggested CL terms:** CL:0000681 radial glial cell; CL:0011020 neural progenitor cell; CL:0000540 neuron; CL:0002453 oligodendrocyte precursor cell; CL:0000129 microglial cell.
- **Protein:** a class II adhesion GPCR with a GAIN/GPS autoproteolysis domain and a large N-terminal fragment. The BPPR protein is normal; the defect is in **how much and where** it is expressed, not in its function.
- **Metabolic, immune, epigenetic and omics data:** none available for BPPR.

---

## 7. Anatomical Structures Affected
- **Primary organ:** brain, cerebral cortex (UBERON:0000955 brain; UBERON:0000956 cerebral cortex).
- **Sites:**
  - perisylvian cortex around the lateral sulcus (UBERON:0002721 lateral sulcus / Sylvian fissure);
  - inferior frontal gyrus including Broca's area (UBERON:0002998 inferior frontal gyrus; pars opercularis and triangularis);
  - middle frontal gyrus (UBERON:0002702);
  - motor cortex (UBERON:0001384 primary motor cortex);
  - temporal lobe, mildly (UBERON:0001871);
  - cerebral white matter (UBERON:0002437).
- **Developmental compartments (fetal):** ventricular zone and outer subventricular zone, where ADGRG1 expression is highest in human and marmoset.
- **Laterality:** bilateral and roughly symmetric, with both Broca's area and its right-hemisphere counterpart affected.
- **Subcellular (gene product):** plasma membrane (GO:0005886); the N-terminal fragment is extracellular. The pathogenic lesion acts at the chromatin and promoter level in the nucleus (GO:0005634).
- **Body system:** nervous system only.

---

## 8. Temporal Development
- **Onset:** congenital. The malformation forms during fetal corticogenesis (neurogenesis and migration). Seizures began between 7 months and 10 years.
- **Course:** a static, lifelong malformation with chronic epilepsy. No staging, no remissions reported, no natural-history data.
- **Critical period:** fetal cortical neurogenesis, roughly mid-gestation (inferred from developmental biology). No postnatal window for treatment is known.

---

## 9. Inheritance and Population
- **Inheritance:** autosomal recessive (OMIM/MONDO; homozygous patients, heterozygous parents unaffected).
- **Penetrance:** apparently complete in homozygotes (5/5). Expressivity varies somewhat, with seizure onset ranging from 7 months to 10 years.
- **Anticipation and mosaicism:** not reported.
- **Founder effect:** shared haplotype in two Irish-American families. Independent origin in a Turkish family (PMC4480613). Consanguinity was not stated in the main text.
- **Prevalence:** unknown, with only 3 families reported. Orphanet gives no prevalence for perisylvian PMG ([Phenodis](https://iegext02.helmholtz-munich.de/phenodis/disease/show/8169)). Searches found no later families with the e1m deletion; later ADGRG1 reports involved coding variants and BFPP (e.g., [JMHG 2024, Syrian family](https://jmhg.springeropen.com/articles/10.1186/s43042-024-00499-1)).
- **Carrier frequency and sex ratio:** no data.

---

## 10. Diagnostics
- **MRI (key test):** bilateral, largely symmetric PMG of the inferior and middle frontal gyri around the Sylvian fissure, with a widened Sylvian fissure and irregular white matter protrusions.
  - **Contrast with BFPP:** BFPP shows frontoparietal-predominant PMG (13/13), cerebellar dysplasia with cysts (11/13) and patchy to diffuse myelination abnormalities (13/13) (Bahi-Buisson 2010, Brain 133:3194–3209, doi 10.1093/brain/awq259; PMID not retrieved; [HAL](https://hal-amu.archives-ouvertes.fr/hal-01668022)).
  - High-resolution 3T MRI is advisable. This is general PMG practice ([NBK1329](https://ncbi.nlm.nih.gov/books/NBK1329)).
- **EEG:** for characterising seizures (general practice; no BPPR-specific data).
- **Lab tests and biomarkers:** none specific. Testing for congenital CMV is part of the PMG differential diagnosis.
- **Genetic testing:**
  - **Important pitfall:** standard exome sequencing and coding-exon gene panels **will not detect** this variant, because it lies in the 5′ regulatory region of the non-coding exon 1m.
  - Recommended approaches: genome sequencing with attention to non-coding regions, targeted Sanger sequencing of the e1m promoter element, or a PMG panel that explicitly includes ADGRG1 promoter coverage.
  - A short tandem-repeat deletion can be missed by short-read variant callers, so check the calls visually or confirm by Sanger.
  - Chromosomal microarray helps exclude 22q11.2 and 1p36 deletions.
- **Differential diagnosis:**
  - BFPP (coding ADGRG1 variants: cerebellar and white matter disease, motor impairment);
  - other genetic perisylvian PMG, which is genetically heterogeneous ([Finnish cohort, PMC11073749](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC11073749/));
  - 22q11.2 deletion syndrome;
  - X-linked perisylvian PMG;
  - congenital CMV;
  - prenatal vascular insults.
- **Screening:** no newborn screening. Once the familial variant is known, cascade carrier testing is possible.

---

## 11. Outcome / Prognosis
- No survival or life-expectancy data exist.
- The main problems are drug-resistant epilepsy, intellectual disability and language impairment. Motor function is preserved.
- Prognostic factors and biomarkers: not established.
- For PMG generally, prognosis depends on how much cortex is involved and how severe the epilepsy is ([NBK1329](https://ncbi.nlm.nih.gov/books/NBK1329)).

---

## 12. Treatment
There is no disease-specific therapy, and no clinical trials were identified. Management is supportive and follows general PMG and epilepsy care ([NBK1329](https://ncbi.nlm.nih.gov/books/NBK1329)):
- **Antiseizure medication** (NCIT: Anticonvulsant Agent, C264). Refractoriness was reported in this disorder.
- **Epilepsy surgery evaluation** for drug-resistant cases (NCIT: Surgical Procedure, C15329). There are no BPPR-specific outcome data, and bilateral involvement limits options.
- **Speech-language therapy** (NCIT C17046, unverified code), educational support, developmental and neuropsychological follow-up.
- **Gene, cell and RNA therapies:** none. In principle, a regulatory deletion could be targeted by promoter-activation approaches, but the disorder is prenatal and no such work exists.
- **Pharmacogenomics:** none specific.

---

## 13. Prevention
- **Primary prevention:** genetic counselling. Recurrence risk is 25% for carrier couples.
- Once the familial variant is known, carrier testing of relatives, prenatal diagnosis and preimplantation genetic testing are possible.
- No vaccination, lifestyle or public health measures apply.
- **Tertiary prevention:** seizure control and early language support.

---

## 14. Other Species / Natural Disease
- No naturally occurring animal disease was identified; an OMIA search was not done.
- **Orthologs:** mouse *Adgrg1* (Gpr56) and zebrafish *adgrg1*. Their NCBI Gene IDs were not retrieved.
- **Evolution, which is central to this disease:**
  - Mouse has only 5 alternative first exons versus more than 17 in human.
  - The e1m elements of gyrencephalic species (marmoset, dolphin, cat) drive human-like lateral-cortex expression in transgenic mice.
  - This suggests that changes in promoter architecture helped shape regional gyral patterning during evolution (PMC4480613).
- **Zoonotic potential:** not applicable.

---

## 15. Model Organisms
- **No direct model of BPPR exists.** No mouse, ferret or organoid carrying the 15-bp e1m deletion has been described in the retrieved sources.
- **Transgenic reporter mice (Bae 2014):**
  - A 23-kb human upstream region drives GFP throughout the neocortex.
  - The version carrying the deletion is restricted to medial cortex.
  - These mice model the regulatory mechanism but not the gyral phenotype, because mice have a smooth (lissencephalic) cortex.
- **Gpr56 knockout mice:**
  - breaches in the pial basement membrane, neuronal ectopia and cobblestone-like cortex (Li et al. 2008, PMID 18509043);
  - fewer progenitors (Bae 2014);
  - hypomyelination when deleted in the oligodendrocyte lineage (Giera 2015, cited in [Giera 2018](https://elifesciences.org/articles/33385)).
  - These mice model BFPP better than BPPR.
- **Col3a1 knockout mice:** a cobblestone-like malformation resembling Gpr56 loss (PMID 21768377).
- **Human GPR56 transgenic mice:** more progenitors (Bae 2014).
- **Zebrafish adgrg1 loss:** fewer oligodendrocyte precursors and less myelination (summarised in Giera 2018).
- **Limitations:** models with a smooth cortex cannot show perisylvian gyral patterning. Gyrencephalic models (ferret) or human cortical organoids carrying the deletion would be needed.
- **Resources:** MGI (Adgrg1) and ZFIN (adgrg1); specific allele IDs were not retrieved.

---

### Key references
- Bae BI et al. *Science* 2014;343:764–768. PMID 24531968. https://pmc.ncbi.nlm.nih.gov/articles/PMC4480613 (primary BPPR paper)
- Piao X et al. *Science* 2004;303:2033–2036 (BFPP; PMID 15044805, seen only on a secondary source). https://neurograd.ucsf.edu/node/72316
- Piao X et al. 2005, genotype–phenotype analysis of frontoparietal PMG syndromes. PMID 16240336.
- Li S et al. 2008, GPR56 regulates pial basement membrane integrity. PMID 18509043.
- Luo R et al. *PNAS* 2011;108:12925–12930 (collagen III ligand). PMID 21768377.
- Jeong SJ et al. 2013, GPR56 and α3β1 integrin. PMID 23874761.
- Jin Z et al. 2007, disease mutations affect GPR56 trafficking. PMID 17576745.
- Bahi-Buisson N et al. *Brain* 2010;133:3194–3209. doi 10.1093/brain/awq259.
- Giera S et al. *eLife* 2018 (microglial TG2–ADGRG1 myelination). PMC5980231.
- Singh AK & Lin HH. *Biomed J* 2021, GPR56/ADGRG1 review. PMID 34654683. https://pmc.ncbi.nlm.nih.gov/articles/PMC8640549
- GeneReviews Polymicrogyria Overview (retired chapter), NBK1329.
- NCBI Gene 9289: https://www.ncbi.nlm.nih.gov/gene/9289

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 16 |
| Resolved | 13 |
| Unresolved (possible confabulation) | 3 |
| Unverifiable | 0 |
| Quoted claims checked | 3 |
| Quoted claims found in source | 3 |
| Quoted claims **not** found in source | 0 |
| References weighed for topical relevance | 13 |
| On topic | 5 |
| Off topic | 0 |

### Unresolved references

These identifiers did not resolve to a record and may be fabricated. A lookup that failed for transport reasons is indistinguishable from one that failed because the record does not exist, so spot-check before acting on them:

- `DOI:10.1126/science.1244392` (1 mention) - Identifier did not resolve to a record
- `DOI:10.1186/s43042-024-00499-1` (2 mentions) - Identifier did not resolve to a record
- `DOI:10.1093/brain/awq259` (2 mentions) - Identifier did not resolve to a record

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 39 |
| Resolved | 34 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 5 |
| Terms whose name was checked | 7 |
| Terms named correctly | 5 |
| Terms named as a **different** term | 0 |
| Terms whose name is worth a second look | 2 |

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `HP:0002500` (1 mention) - the report calls it "Abnormality of the cerebral white matter"; HP calls it **Abnormal cerebral white matter morphology**, and lists "Abnormality of the cerebral white matter" among its other names
- `UBERON:0001871` (1 mention) - the report calls it "temporal lobe, mildly"; UBERON calls it **temporal lobe**

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `OMIM`, `MIM`, `ORPHA`, `NC_000016.10`.

34 of 39 terms resolved to a current term; the rest could not be looked up either way.