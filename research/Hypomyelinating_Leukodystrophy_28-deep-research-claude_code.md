---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-05T01:59:49.197874'
end_time: '2026-12-05T02:02:32.277460'
duration_seconds: 163.08
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Hypomyelinating Leukodystrophy 28
  mondo_id: MONDO:0975833
  category: Mendelian
  causal_genes: MAL
  omim_id: OMIM:620978
  synonyms: HLD28; MAL-related hypomyelinating leukodystrophy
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
  num_turns: 13
  total_cost_usd: 0.72753848
  session_id: b2590840-b6d2-4352-8bb5-6dfffd17ef3a
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 14
  retrieval_calls: 12
  assistant_text_blocks: 2
citation_count: 14
reference_validation:
  total_references: 11
  verified: 11
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 5
  quotes_valid: 5
  relevance_assessed: 11
  on_topic: 6
  validator_version: 0.8.0
term_validation:
  total_terms: 50
  verified: 47
  not_found: 0
  obsolete: 0
  unverifiable: 3
  confabulation_rate: 0.0
  labels_checked: 21
  labels_matching: 5
  labels_mismatched: 5
  mislabelled_terms:
  - term_id: MONDO:0975833
    reported_labels:
    - MONDO
    ontology_label: leukodystrophy, hypomyelinating, 28
  - term_id: GO:0030913
    reported_labels:
    - suggested
    ontology_label: paranodal junction assembly
  - term_id: GO:0006986
    reported_labels:
    - suggested
    ontology_label: response to unfolded protein
  - term_id: CL:0002573
    reported_labels:
    - PNS not shown to be involved in humans
    ontology_label: Schwann cell
  - term_id: CL:0000540
    reported_labels:
    - secondary
    ontology_label: neuron
  labels_variant: 11
  unresolvable_prefixes:
  - OMIM
  - MGI
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Hypomyelinating Leukodystrophy 28
- **MONDO ID:** MONDO:0975833 (if available)
- **Causal gene(s):** MAL
- **OMIM:** OMIM:620978
- **Synonyms:** HLD28; MAL-related hypomyelinating leukodystrophy
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Hypomyelinating Leukodystrophy 28** covering all of the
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

Still gathering sources: next I'm looking for mouse models, gene identifiers, and any additional patients.

# Hypomyelinating Leukodystrophy 28 (HLD28; MAL-related hypomyelinating leukodystrophy): research report

**Scope.** This report covers the disease defined by the identifiers in the request: MONDO:0975833, OMIM:620978, causal gene **MAL** (mal, T cell differentiation protein; HGNC:6817; NCBI Gene 4118; OMIM gene *188860; chromosome 2q11.1). It should not be confused with metachromatic leukodystrophy (MLD, caused by *ARSA*), whose abbreviation looks similar.

**Evidence base.** As of this search (December 2026), the disease is known from **one consanguineous family with two affected brothers**, reported by Elpidorou et al., *Eur J Hum Genet* 2022 (PMID 35217805; DOI 10.1038/s41431-022-01050-9; PMC9259702). Targeted searches found no second family, no other variant, and no ClinVar record for the variant. OMIM marks the gene–disease link as provisional ("?"), and Genomics England PanelApp rates MAL **Amber** (moderate evidence). Most sections below are therefore "not available" or extrapolated, and this is flagged throughout.

**Limits of this session.**
- Direct PubMed, OMIM, Orphanet and ClinVar API queries were blocked, so the sources are web search plus full-text retrieval of the index paper.
- The PMC page could only be paraphrased under copyright rules, so quotes below are short excerpts of 125 characters or fewer.
- Ontology IDs marked "(suggested)" were not checked against the live ontologies in this session and should be verified before database entry.

---

## 1. Disease information

**Overview.** HLD28 is an autosomal recessive hypomyelinating leukodystrophy resembling Pelizaeus–Merzbacher disease (PMD). It is caused by a homozygous missense variant in *MAL*, which encodes a myelin proteolipid that interacts with PLP1. The variant is MAL c.326C>A, p.(Ala109Asp).

- Index-paper abstract: "We report a missense variant p.(Ala109Asp) in MAL as causative for a rare, hypomyelinating leukodystrophy" (PMID 35217805).
- The paper's title calls it a leukodystrophy "similar to Pelizaeus-Merzbacher disease."

**Identifiers**

| Resource | ID | Status |
|---|---|---|
| OMIM (phenotype) | 620978, "?Leukodystrophy, hypomyelinating, 28"; AR; gene MAL *188860; 2q11.1 | Confirmed via OMIM phenotype table on MedGen mirror ([MedGen C5882743](https://git.lsit.ucsb.edu/publicdata/nih-gov/src/commit/16b4b23030b9c25e5a647a69ebd82dc9aecccaad/www.ncbi.nlm.nih.gov/medgen/C5882743/index.html)) |
| MONDO | MONDO:0975833 | As supplied; not independently checked |
| KEGG DISEASE | H00679, hypomyelinating leukodystrophy group; lists OMIM 620978 | [KEGG H00679](https://www.kegg.jp/entry/H00679) |
| Orphanet | No HLD28-specific ORPHAcode found | Most likely grouped under PMD-like / hypomyelinating leukodystrophy; not confirmed |
| ICD-10 / ICD-11 | No specific code found | By convention, leukodystrophies fall under ICD-10 E75.2 / ICD-11 5C56.0Y; not verified for HLD28 |
| MeSH | No specific heading | Nearest parents are "Leukoencephalopathies", "Hereditary Central Nervous System Demyelinating Diseases", "Pelizaeus-Merzbacher Disease" (not verified) |

**Synonyms:** HLD28; MAL-related hypomyelinating leukodystrophy; Pelizaeus–Merzbacher-like disease (MAL) ([GeneCards MAL](https://www.genecards.org/card/MAL)).

**Source type.** All clinical information comes from published case descriptions of individual patients (two siblings), not from registries or EHR-derived cohorts.

---

## 2. Etiology

- **Causal factor.** The cause is a germline biallelic (homozygous) missense variant in *MAL* (PMID 35217805). The authors propose the mechanism is protein misfolding and ER retention, with a secondary defect in PLP1 trafficking (see Section 6).
- **Genetic risk factors**
  - The only known factor is homozygosity for MAL c.326C>A p.(Ala109Asp).
  - Parental consanguinity was a contributing factor: "The parents of the affected siblings were first cousins of Pakistani origin" (PMID 35217805).
- **Environmental risk factors:** none reported or expected for a monogenic hypomyelination disorder.
- **Protective factors:**
  - Genetic: none known.
  - Environmental: none known.
  - The chemical chaperone 4-phenylbutyrate rescued the mutant protein in vitro, but this is an experimental observation in cells, not evidence of protection in patients.
- **Gene–environment interactions:** none described. The Comparative Toxicogenomics Database (CTD) has MAL gene–chemical expression entries, but none relate to this disease (not searched in detail).

---

## 3. Phenotypes

All data below come from **two male siblings** (IV3 and IV5) (PMID 35217805). Frequencies are given as n/2 and are not meaningful as population estimates.

| Phenotype | HPO (suggested) | Type | Onset | Course | Frequency |
|---|---|---|---|---|---|
| Global developmental delay | HP:0001263 | Sign | Infancy | — | 2/2 |
| Nystagmus | HP:0000639 | Sign | Infancy | — | 2/2 |
| Progressive motor deterioration | HP:0001268 (mental/motor deterioration); HP:0002493 (upper motor neuron dysfunction) | Sign | First decade | Progressive | Explicit for IV3; IV5 has progressive unsteadiness |
| Unsteady gait / frequent falls | HP:0002317 (unsteady gait); HP:0002359 (frequent falls) | Sign | Childhood | Progressive | 2/2 |
| Learning disability / intellectual disability | HP:0001328 / HP:0001249 | Behavioral / cognitive | Childhood | — | 1/2 (IV3) |
| Seizures / epilepsy | HP:0001250 | Sign | Childhood | — | 1/2 (IV3) |
| Lower-limb hypertonia / spasticity | HP:0002509 / HP:0002061 | Sign | By age 8 | — | 1/2 (IV5) |
| Brisk (hyperactive) deep tendon reflexes | HP:0006801 | Sign | By age 8 | — | 1/2 (IV5) |
| Ataxia (new onset) | HP:0001251 | Sign | Childhood | Progressive | 1/2 (IV5) |
| Intention tremor | HP:0002080 | Sign | Childhood | — | 1/2 (IV5) |
| Dysmetria (mild) | HP:0001310 | Sign | Childhood | — | 1/2 (IV5) |

**Imaging phenotypes** (MRI at age 14 for IV3 and age 6 for IV5):

| Phenotype | HPO (suggested) |
|---|---|
| CNS hypomyelination / lack of hemispheric myelin on T2 | HP:0003429 |
| Patchy subcortical dysmyelination | HP:0007266 |
| Cerebellar volume loss / atrophy | HP:0001272 |
| Prominent cerebellar folia | — |
| Vermian hypoplasia | HP:0001320 |
| Mild upper vermian volume loss | — |
| Thin corpus callosum | HP:0033725 / HP:0002079 |

Imaging description from the paper: "MR imaging demonstrated cerebellar volume loss with patchy dysmyelination in subcortical areas in T2 sequences" (PMID 35217805). The authors contrast this with the diffuse periventricular and centrum semiovale hypomyelination typical of PMD.

- **Mode of inheritance:** autosomal recessive (HP:0000007).
- **Severity:** moderate to severe. Both boys were ambulant but increasingly unsteady with falls.
- **Not reported:** speech status, EEG, visual or auditory evoked potentials, nerve conduction, and laboratory data.
- **Quality of life:** no EQ-5D, SF-36 or disease-specific QoL data exist. By inference, motor decline, falls, epilepsy and learning disability would affect mobility, education and independence.

---

## 4. Genetic and molecular information

- **Causal gene:** *MAL*, HGNC:6817, NCBI Gene 4118, Ensembl ENSG00000172005, UniProt P21145, cytoband 2q11.1 ([GTR gene 4118](https://www.ncbi.nlm.nih.gov/gtr/genes/4118/); [HPA](https://www.proteinatlas.org/ENSG00000172005-MAL/summary/gene); [Alliance HGNC:6817](https://alliancegenome.org/gene/HGNC:6817)).
- **Gene product:** a highly hydrophobic, four-transmembrane integral membrane proteolipid of the MAL family. It helps form, stabilise and maintain glycosphingolipid- and cholesterol-enriched membrane microdomains (lipid rafts) and apical sorting machinery. It is also the MAL blood group antigen carrier (GeneCards).

**Pathogenic variant: MAL c.326C>A, p.(Ala109Asp)** (PMID 35217805)

| Feature | Detail |
|---|---|
| Type | Missense, homozygous, germline |
| Location in protein | Third transmembrane helix. TMHMM predicts disruption of TM3; HeliQuest shows a compromised hydrophobic face (LFYAAAM) |
| Population frequency | Absent from dbSNP151 and gnomAD v2.1.1 |
| In silico | CADD 34; deleterious by Condel, PolyPhen-2 and SIFT |
| Segregation | Confirmed by Sanger sequencing. Lies in the largest shared autozygous region on chr2 (exome of two affected plus one unaffected sibling) |
| Competing candidates | One variant did not segregate; a *ZNHIT1* variant was judged unlikely |
| Exclusions | *PLP1* sequencing and MLPA (duplication) negative; white-matter gene panel negative |
| Classification | Authors: likely pathogenic. No ClinVar submission found. Transcript and genomic coordinates were not given in the read text |
| Functional consequence | Misfolding with ER retention and aggregation, plus partial loss of PLP1 binding (56% reduction). Best described as loss of function through mistrafficking. A dominant-negative effect is not supported: heterozygous parents are unaffected |

- **Modifier genes:** none known.
- **Epigenetics:** nothing disease-specific. MAL promoter hypermethylation is well described in epithelial cancers ([HPA/GeneCards summary](https://www.genecards.org/card/MAL)), but this has no known relevance to HLD28.
- **Chromosomal abnormalities:** none reported. 2q11.1 copy-number variants have not been linked to this phenotype.

---

## 5. Environmental information

- **Environmental factors:** not applicable or not reported.
- **Lifestyle factors:** not applicable or not reported.
- **Infectious agents:** not applicable or not reported.

---

## 6. Mechanism and pathophysiology

### Causal chain

Evidence labels: [human] = patient data; [in vitro] = cell experiments; [mouse] = animal models; [inferred] = not directly demonstrated.

1. **Homozygous MAL c.326C>A** substitutes Asp for Ala109 in transmembrane helix 3. This **results in** a charged residue in the hydrophobic helix face. [human genetics + computational]
2. The destabilised helix **leads to** misfolding, retention in the endoplasmic reticulum and perinuclear ER aggregates. The mutant colocalised with calreticulin significantly more than wild type (n = 120 cells, 3 replicates). [in vitro, MDCK cells]
3. **Branch A:** ER retention **leads to** an ER-stress / unfolded protein response signature. BioID2 interactors of the mutant were enriched for macroautophagy and phagosome acidification. [in vitro; UPR inferred from the interactome, not measured directly]
4. **Branch B:** ER-retained MAL fails to reach the plasma membrane and raft microdomains. This **results in** loss of MAL–PLP1 interaction (56% loss by co-IP) and mis-sorting of PLP1. PLP1 appeared at the apical surface in mutant cells instead of being redirected correctly. [in vitro]
   - Authors' conclusion: "mislocalisation of MAL affects the distribution of PLP1" (PMID 35217805).
5. Defective MAL-dependent recruitment of PLP1 into myelin membrane microdomains and impaired transcytosis in oligodendrocytes **leads to** deficient myelin formation and maintenance.
   - [inferred for patients] Supported by oligodendrocyte work showing MAL regulates PLP recruitment to microdomains (Bijlard et al. 2016, PMID 27171274) and sulfatide/MAL-dependent PLP transcytosis (Baron et al. 2015, PMID 25368380).
6. In parallel, loss of MAL in compact myelin and paranodes **leads to** destabilised axon–glia junctions.
   - [mouse] Mal-knockout mice have cytoplasmic inclusions in compact myelin, everted paranodal loops and disorganised transverse bands. Contactin-associated protein (Caspr)/paranodin, neurofascin-155 and Kv1.2 are reduced, while Na⁺ channel clusters are normal (Schaeren-Wiemers et al., *J Cell Biol* 2004, PMID 15337780).
7. CNS hypomyelination/dysmyelination together with cerebellar volume loss **results in** nystagmus, developmental delay, pyramidal signs (hypertonia, hyperreflexia), cerebellar signs (ataxia, intention tremor, dysmetria), seizures and progressive motor deterioration. [human; the link to each specific sign is inferred]

### Checklist detail

- **Pathways and processes**
  - Apical / raft-mediated membrane trafficking and transcytosis; post-Golgi vesicle transport, which was enriched among wild-type MAL BioID2 interactors.
  - MAL cycles between the plasma membrane and the Golgi (Puertollano & Alonso 1999, PMID 10512878; review Frank 2000, PMID 10739088).
  - Suggested GO terms: myelination GO:0042552; central nervous system myelination GO:0022010; paranode assembly GO:0030913 (suggested); protein localization to plasma membrane GO:0072659; post-Golgi vesicle-mediated transport GO:0006892; transcytosis GO:0045056; membrane raft organization GO:0031579; response to unfolded protein GO:0006986 (suggested).
- **Protein dysfunction:** misfolding and ER aggregation, with partial loss of PLP1 binding. 4-phenylbutyrate (CHEBI:… sodium phenylbutyrate; ID not verified) significantly reduced mutant MAL–calreticulin colocalisation, "suggesting that it corrected protein folding" (PMID 35217805).
- **Metabolic and lipid changes:** MAL partners with glycosphingolipids and sulfatide (CHEBI: sulfatide; galactosylceramide; cholesterol). No patient lipidomics are available.
- **Immune involvement:** MAL is also expressed in T cells (immunological synapse / apical-like trafficking), but no immune phenotype is reported in HLD28.
- **Tissue damage:** primary failure of myelin formation (hypomyelination) with possible paranodal instability. There is no evidence of inflammation or demyelination.
- **Omics, single-cell, spatial, CRISPR:** no disease-specific data. MAL is highly expressed in oligodendrocytes and Schwann cells in reference atlases (HPA; not detailed here).
- **Cell types (CL, suggested):** oligodendrocyte CL:0000128; myelinating Schwann cell CL:0002573 (PNS not shown to be involved in humans); neuron CL:0000540 (secondary).

---

## 7. Anatomical structures affected

- **Organ and system level**
  - Primary: brain (UBERON:0000955), specifically cerebral white matter (UBERON:0002437) and cerebellum (UBERON:0002037).
  - Body system: nervous system (UBERON:0001016), CNS only.
  - No extra-neural involvement is reported. MAL is also expressed in kidney, stomach epithelium and T cells.
- **Specific sites**
  - Subcortical white matter (patchy).
  - Cerebellar vermis (UBERON:0004720).
  - Corpus callosum (UBERON:0002336), thin.
  - Cerebral hemispheres, lacking myelin.
- **Tissue and cell level:** myelin sheath of the CNS; oligodendrocytes (CL:0000128).
- **Subcellular level (GO CC):**
  - Endoplasmic reticulum GO:0005783, where the mutant accumulates.
  - Membrane raft GO:0045121.
  - Compact myelin GO:0043218.
  - Paranode region of axon GO:0033270.
  - Plasma membrane GO:0005886.
  - Golgi apparatus GO:0005794.
  - Apical plasma membrane GO:0016324.
- **Lateralization:** bilateral and symmetric (diffuse imaging pattern; inferred from the figure description).

---

## 8. Temporal development

- **Onset:** infancy, with developmental delay and nystagmus. Onset is insidious.
- **Progression:** progressive motor deterioration within the first decade (IV3), and new-onset ataxia by age 8 (IV5). The rate is slow to moderate.
- **Stages:** no formal staging exists.
- **Duration:** chronic and lifelong.
- **Remission:** none reported.
- **Critical periods:** the period of active myelination (infancy and early childhood) is presumed to be the window for any future intervention. This is inferred, not shown.
- **Follow-up imaging:** not reported.

---

## 9. Inheritance and population

- **Inheritance:** autosomal recessive (OMIM; PanelApp: "biallelic, autosomal or pseudoautosomal") ([PanelApp](https://panelapp.genomicsengland.co.uk/panels/579/gene/MAL/)).
- **Penetrance:** apparently complete in homozygotes (2/2). Heterozygous carriers are unaffected.
- **Expressivity:** variable within the sibship. Epilepsy and learning disability were seen in the older sibling; ataxia and tremor were documented in the younger.
- **Anticipation and germline mosaicism:** not applicable / not reported.
- **Consanguinity:** present (first-cousin parents).
- **Founder effect:** unknown, with one Pakistani-origin family.
- **Carrier frequency:** the variant is absent from gnomAD v2.1.1, so effectively zero in sampled populations.
- **Prevalence and incidence:** unknown; ultra-rare, with 2 reported patients worldwide.
- **Sex ratio:** 2 males of 2, uninformative for an autosomal trait.
- **Geography:** one family of Pakistani origin. The investigating centre was Leeds, UK.

---

## 10. Diagnostics

- **Imaging (key test):** brain MRI showing a hypomyelinating pattern on T2 (lack of hemispheric myelin, patchy subcortical dysmyelination). Additional features are cerebellar and vermian volume loss and a thin corpus callosum. The pattern differs from classic PMD by being patchier and more subcortical, with prominent cerebellar involvement.
- **Laboratory, biomarkers, electrophysiology, biopsy:** none reported, and no specific biomarker exists.
- **Genetic testing**
  - Recommended route: exome or genome sequencing (with autozygosity mapping in consanguineous families), or a leukodystrophy/hypomyelination panel that includes *MAL*.
  - *MAL* is on Genomics England PanelApp leukodystrophy panels (Amber).
  - *PLP1* sequencing plus MLPA should be done first to exclude PMD, as in the index family.
  - Chromosomal microarray, karyotype, FISH, mitochondrial DNA and repeat-expansion testing are not indicated for this disorder, apart from PLP1 duplication testing.
- **Omics diagnostics:** none established.
- **Clinical criteria:** no standardised criteria exist; diagnosis rests on molecular findings.
- **Differential diagnosis**
  - PMD (*PLP1*: X-linked, diffuse hypomyelination).
  - PMLD1 (*GJC2*).
  - Other HLDs: *POLR3A/B*, *TUBB4A* (H-ABC, with basal ganglia involvement), *SLC16A2* (Allan–Herndon–Dudley), and others.
  - Distinguishing features: autosomal recessive inheritance in a male sibship with consanguinity, normal *PLP1* testing, and cerebellar atrophy.
- **Screening:** no newborn screening. Cascade carrier testing is possible within the family.

---

## 11. Outcome and prognosis

- **Survival, life expectancy and mortality:** no data. Both patients were alive in childhood (ages 6–14 at MRI).
- **Morbidity:** progressive motor disability with falls, learning disability and epilepsy.
- **Complications:** falls; seizure-related morbidity (inferred).
- **Recovery:** none expected.
- **Prognostic factors and biomarkers:** none known.

---

## 12. Treatment

- **Disease-modifying therapy:** none approved or tested in patients.
- **Experimental:** 4-phenylbutyrate (chemical chaperone; NCIT "Sodium Phenylbutyrate", ID not verified) corrected ER retention of the mutant in vitro (PMID 35217805). There are no clinical data.
- **Gene, cell or RNA therapy:** none. No ClinicalTrials.gov trials specific to HLD28 were found.
- **Supportive care (by extrapolation from HLD/PMD practice; not HLD28-specific evidence):**
  - Antiseizure medication (NCIT: anticonvulsant agent).
  - Spasticity management (physiotherapy, baclofen or botulinum toxin as indicated).
  - Physical, occupational and speech therapy (NCIT: physical therapy, occupational therapy, speech therapy).
  - Mobility aids and fall prevention.
  - Special educational support.
- **Pharmacogenomics:** not applicable.

---

## 13. Prevention

- **Primary prevention:** genetic counselling. Recurrence risk is 25% for each child of carrier parents.
- **Reproductive options:** carrier testing of relatives and partners in consanguineous families; prenatal diagnosis or PGT-M for the known familial variant.
- **Secondary prevention:** early molecular diagnosis in infants with nystagmus, developmental delay and a hypomyelinating MRI.
- **Tertiary prevention:** seizure control, fall prevention and spasticity management.
- **Not applicable:** immunisation, public-health or environmental measures, and prophylaxis.

---

## 14. Other species / natural disease

- **Naturally occurring disease:** no MAL-associated naturally occurring disease was found in animals. OMIA was not queried directly, so this is unverified.
- **Orthologs:** mouse *Mal* (MGI; Tg(Mal)1Ueli transgenic allele, [MGI:4355036](https://www.informatics.jax.org/allele/MGI:4355036)). NCBI Gene IDs for orthologs were not retrieved in this session.
- **Conservation:** MAL is conserved across vertebrates as a myelin proteolipid.
- **Zoonotic potential:** none.

---

## 15. Model organisms

| Model | Phenotype | Recapitulation | Source |
|---|---|---|---|
| **Mal knockout mouse** (exon 1 replaced by lacZ) | CNS: cytoplasmic inclusions in compact myelin; everted paranodal loops; disorganised transverse bands (already present at P20); reduced Caspr/paranodin, NF155 and Kv1.2; Na⁺ channel clusters normal. Sciatic nerve paranodes normal | Partial: shows a CNS myelin/paranode defect, but no overt hypomyelination or clinical phenotype like the human disease | Schaeren-Wiemers et al. 2004, PMID 15337780 ([JCB](https://rupress.org/jcb/article/166/5/731/51245/The-raft-associated-protein-MAL-is-required-for)) |
| **Mal knockout (PNS)** | Myelination accelerated | Not a disease model | Buser et al., *Eur J Neurosci* 2009; DOI 10.1111/j.1460-9568.2009.06785.x (PMID not retrieved) |
| **MAL-overexpressing transgenic mouse** (Tg(Mal)1Ueli) | Progressive segregation of unmyelinated PNS axons; CNS myelin alterations; kidney cysts; aberrant apical membranes in kidney and stomach. Delayed, hypomyelinated PNS myelination with reduced p75NTR and Mpz/P0 | Dosage model, not a loss-of-function model | Frank et al., *J Neurochem* 2000;75(5):1927–39 (PMID not retrieved); Buser 2009; Schmid et al. 2014, PMID 25290060 ([PMC4187015](https://pmc.ncbi.nlm.nih.gov/articles/PMC4187015)) |
| **Cell models** | MDCK cells expressing eYFP-MAL p.Ala109Asp: ER retention, aggregation, 4-PBA rescue, PLP1 mis-sorting; BioID2 interactome | Models the variant mechanism | PMID 35217805 |
| **Oligodendrocyte cultures** | MAL regulates PLP recruitment to microdomains / PLP transcytosis | Mechanistic | PMIDs 27171274, 25368380 |

- **Missing models:** there is no knock-in mouse carrying Ala109Asp, and no patient iPSC-derived oligodendrocyte, zebrafish or *Drosophila* model.
- **Main limitation:** the knockout mouse shows paranodal destabilisation rather than overt hypomyelination. This suggests the human missense phenotype may reflect proteotoxic or ER-stress effects and PLP1 mis-sorting beyond simple loss of function. That is a hypothesis.
- **Resources:** MGI, IMSR.

---

## Evidence summary

| Claim | Evidence type | Source |
|---|---|---|
| MAL p.(Ala109Asp) causes AR hypomyelinating leukodystrophy | Human (1 family, 2 patients), exome, autozygosity | PMID 35217805 |
| Mutant retained in ER, rescued by 4-PBA, loses PLP1 binding | In vitro | PMID 35217805 |
| MAL is required for CNS paranode maintenance | Mouse KO | PMID 15337780 |
| MAL dosage affects PNS myelination | Mouse transgenic / KO | Buser 2009; Frank 2000; PMID 25290060 |
| MAL governs PLP microdomain recruitment and transcytosis | In vitro (oligodendrocytes) | PMIDs 27171274, 25368380 |
| Gene–disease rated moderate (Amber) / provisional (OMIM "?") | Curation | PanelApp; OMIM 620978 |

**Sources:** [Elpidorou 2022, PMC9259702](https://pmc.ncbi.nlm.nih.gov/articles/PMC9259702/) · [Nature EJHG](https://www.nature.com/articles/s41431-022-01050-9) · [PubMed 35217805](https://www.pubmed.gov/35217805/) · [PanelApp MAL](https://panelapp.genomicsengland.co.uk/panels/579/gene/MAL/) · [KEGG H00679](https://www.kegg.jp/entry/H00679) · [MedGen/OMIM table mirror](https://git.lsit.ucsb.edu/publicdata/nih-gov/src/commit/16b4b23030b9c25e5a647a69ebd82dc9aecccaad/www.ncbi.nlm.nih.gov/medgen/C5882743/index.html) · [PubMed 15337780](https://pubmed.ncbi.nlm.nih.gov/15337780) · [Schmid 2014, PMC4187015](https://pmc.ncbi.nlm.nih.gov/articles/PMC4187015) · [GTR MAL](https://www.ncbi.nlm.nih.gov/gtr/genes/4118/) · [GeneCards MAL](https://www.genecards.org/card/MAL) · [HPA MAL](https://www.proteinatlas.org/ENSG00000172005-MAL/summary/gene) · [Alliance HGNC:6817](https://alliancegenome.org/gene/HGNC:6817) · [MGI:4355036](https://www.informatics.jax.org/allele/MGI:4355036)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 11 |
| Resolved | 11 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 5 |
| Quoted claims found in source | 5 |
| Quoted claims **not** found in source | 0 |
| References weighed for topical relevance | 11 |
| On topic | 6 |
| Off topic | 0 |

All extracted references resolved successfully.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 50 |
| Resolved | 47 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 3 |
| Terms whose name was checked | 21 |
| Terms named correctly | 5 |
| Terms named as a **different** term | 5 |
| Terms whose name is worth a second look | 11 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MONDO:0975833` (2 mentions) - the report calls it "MONDO"; MONDO calls it **leukodystrophy, hypomyelinating, 28**
- `GO:0030913` (1 mention) - the report calls it "suggested"; GO calls it **paranodal junction assembly**
- `GO:0006986` (1 mention) - the report calls it "suggested"; GO calls it **response to unfolded protein**
- `CL:0002573` (1 mention) - the report calls it "PNS not shown to be involved in humans"; CL calls it **Schwann cell**
- `CL:0000540` (1 mention) - the report calls it "secondary"; CL calls it **neuron**

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `HP:0001250` (1 mention) - the report calls it "Seizures / epilepsy"; HP calls it **Seizure**, and lists "Seizures" among its other names
- `HP:0006801` (1 mention) - the report calls it "Brisk (hyperactive) deep tendon reflexes"; HP calls it **Hyperactive deep tendon reflexes**
- `HP:0001251` (1 mention) - the report calls it "Ataxia (new onset)"; HP calls it **Ataxia**
- `HP:0001310` (1 mention) - the report calls it "Dysmetria (mild)"; HP calls it **Dysmetria**
- `HP:0003429` (1 mention) - the report calls it "CNS hypomyelination / lack of hemispheric myelin on T2"; HP calls it **CNS hypomyelination**
- `HP:0007266` (1 mention) - the report calls it "Patchy subcortical dysmyelination"; HP calls it **Cerebral dysmyelination**
- `HP:0001272` (1 mention) - the report calls it "Cerebellar volume loss / atrophy"; HP calls it **Cerebellar atrophy**
- `HP:0001320` (1 mention) - the report calls it "Vermian hypoplasia"; HP calls it **Cerebellar vermis hypoplasia**
- `HP:0000007` (1 mention) - the report calls it "Mode of inheritance:** autosomal recessive"; HP calls it **Autosomal recessive inheritance**, and lists "Autosomal recessive" among its other names
- `UBERON:0000955` (1 mention) - the report calls it "Primary: brain"; UBERON calls it **brain**
- `UBERON:0001016` (1 mention) - the report calls it "Body system: nervous system"; UBERON calls it **nervous system**

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `OMIM`, `MGI`.