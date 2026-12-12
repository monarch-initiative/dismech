---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-11-30T01:57:14.634123'
end_time: '2026-11-30T02:04:24.805775'
duration_seconds: 430.17
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Paracoccidioidomycosis
  mondo_id: MONDO:0005894
  category: Infectious Disease
  causal_genes: not recorded
  omim_id: not recorded
  synonyms: South American blastomycosis; PCM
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
  web_search_requests: 6
  num_turns: 16
  total_cost_usd: 1.3035976099999997
  session_id: c28a118d-690e-47af-a924-e4d5be4bc914
  stop_reason: end_turn
  permission_denials: 4
  denied_tools:
  - Bash
  tool_calls: 66
  retrieval_calls: 61
  assistant_text_blocks: 4
citation_count: 19
reference_validation:
  total_references: 104
  verified: 104
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 48
  quotes_valid: 44
  quotes_unsupported: 4
  unsupported_quote_references:
  - DOI:10.3389/fcimb.2020.595301
  - PMID:10892991
  - PMID:18281437
  - PMID:8589154
  relevance_assessed: 104
  on_topic: 42
  off_topic: 4
  off_topic_references:
  - PMID:28602831
  - PMID:32849380
  - PMID:37052751
  - PMC:PMC8335726
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 42
  verified: 41
  not_found: 0
  obsolete: 1
  unverifiable: 0
  confabulation_rate: 0.0
  labels_checked: 10
  labels_matching: 5
  labels_mismatched: 1
  mislabelled_terms:
  - term_id: MONDO:0005894
    reported_labels:
    - given in the request
    ontology_label: paracoccidioidomycosis
  labels_variant: 4
  obsolete_terms:
  - term_id: CL:0000616
    ontology_label: obsolete sporangiospore
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Paracoccidioidomycosis
- **MONDO ID:** MONDO:0005894 (if available)
- **Causal gene(s):** not recorded
- **OMIM:** not recorded
- **Synonyms:** South American blastomycosis; PCM
- **Category:** Infectious Disease

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Paracoccidioidomycosis** covering all of the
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

I'm switching to web search to gather sources, since direct PubMed queries from the shell need approval.

All 14 esearches and the 9 extra PMIDs were fetched. For each search I list the top 3 PCM-relevant hits in rank order. Where a search returned fewer than 3 hits, or the top 5 were mostly off-topic, I say so. Quotes are verbatim and under 125 characters, because the source was flagged as non-preapproved.

**a) Th17 Treg immune response patients** (Count 1)
- **38500881**: Preite NW; 2024; Front Immunol 15:1347318; "Blocking the CTLA-4 and PD-1 pathways during pulmonary paracoccidioidomycosis improves immunity, reduces disease severity, and increases the survival of infected mice." Mouse study. Quotes: "sustained numbers of Th1, Th2, and Th17 T cells were detected"; "This is the first study demonstrating the efficacy of CPI blockade in the treatment of pulmonary PCM". No numeric sentence in the abstract.

**b) adrenal insufficiency** (Count 25; top 5 fetched, all PCM-related; top 3 shown)
- **32463603**: Román-González A; 2020; Biomedica 40(Supl. 1):20-22; "Adrenal paracoccidioidomycosis." Case report with adrenal CT and biopsy. Quote: "The final diagnosis was paracoccidioidomycosis." No numbers.
- **26465367**: Shikanai-Yasuda MA; 2015; Rev Inst Med Trop Sao Paulo 57 Suppl 19:31-7; "PARACOCCIDIOIDOMYCOSIS TREATMENT." Review. Quote: "Infection sequelae are mainly related to pulmonary and adrenal insufficiency." No numbers.
- **31967043**: de Oliveira FM; 2019; AACE Clin Case Rep 5(4):e238-e243; "ADRENAL INSUFFICIENCY CAUSED BY PARACOCCIDIOIDOMYCOSIS: THREE CASE REPORTS AND REVIEW." Quote: "definitive diagnosis of PCM may require direct visualization of the pathogen." No numbers.
- Also fetched and relevant, not in the top 3: **12404928** (Oñate JM; 2002; Biomedica; "Adrenal gland insufficiency secondary to paracoccidioidomycosis"). Quote: "Six cases (2.9%) were found to have adrenal insufficiency." Also **20595488** (Tobón AM; 2010; Am J Trop Med Hyg 83(1):111-4; "Adrenal function status in patients with paracoccidioidomycosis after prolonged post-therapy follow-up."). Quote: "2 (7.1%) of whom were shown to have adrenal insufficiency".

**c) pulmonary sequelae fibrosis emphysema** (Count 6; top 3 all relevant)
- **28811998**: de Pina DR; 2017; Quant Imaging Med Surg 7(3):318-325; "Paracoccidioidomycosis: level of pulmonary sequelae in high resolution computed tomography images from patients of two endemic regions of Brazil." Quotes: "The mean percentages of emphysema were 40.2% and 13.6% in the Campo Grande and Botucatu groups, respectively."; "The percentage of fibrosis was significantly higher in the Botucatu group (11.3%) than in the Campo Grande group (2.3%)." (32 HRCT exams)
- **4088291**: Tuder RM; 1985; Mycopathologia 92(3):179-88; "Pathology of the human pulmonary paracoccidioidomycosis." Quotes: "Lungs of twelve patients with chronic paracoccidioidomycosis (Pb) were studied"; "Three cases developed pulmonary hypertension."
- **34424905**: Santos ARD; 2021; PLoS Negl Trop Dis 15(8):e0009714; "Proteomic analysis of serum samples of paracoccidioidomycosis patients with severe pulmonary sequel." Quotes: "17 patients evolved to mild/ moderate PS and 12 evolved severe PS"; "Seventy-two differentially expressed serum proteins were identified" (in severe vs mild/moderate PS).
- Not in top 3: 25437031 (Alvarez M; 2014; Medicine (Baltimore) 93(25):e167; CT quantification of emphysema and fibrosis in treated PCM) and 28606816 (Venturini J; 2017; Acta Trop; dendritic cells in pulmonary PCM, mostly immunology).

**d) juvenile acute form chronic form clinical** (Count 9; top 3 selected, see note)
- **29346653**: Giusiano G; 2019; Med Mycol 57(1):30-37; "Emergence of acute/subacute infant-juvenile paracoccidioidomycosis in Northeast Argentina: Effect of climatic and anthropogenic changes?" Quotes: "several cases of acute/subacute clinical forms in children aged 10 to 16 (median 12) were detected"; "This acute/subacute PCM cluster was characterized by severe disseminated and aggressive presentations".
- **37108936**: Giusiano G; 2023; J Fungi 9(4):482; "Clinical and Demographic Features of Paracoccidioidomycosis in Argentina: A Multicenter Study Analysis of 466 Cases." Quotes: "The chronic clinical form occurred in 85.6% of cases and the acute/subacute form occurred in 14.4% of cases"; "in NWA, the acute/subacute form exceeded 37%".
- **12058728**: Mamoni RL; 2002; Med Mycol 40(2):153-9; "Enhanced production of specific IgG4, IgE, IgA and TGF-beta in sera from patients with the juvenile form of paracoccidioidomycosis." Quotes: "JF patients have significantly higher titers of IgE antibodies against gp43"; "Patients with JF showed eosinophilia and increased levels of TGF-beta". No numbers in the abstract.
- Note: I skipped rank 3 (11032058, Dias MF, 2000), an HLA association study that touches the clinical forms only in passing. The other relevant fetched hit is 7650582 (Benard G; 1995; J Med Vet Mycol; "Severe juvenile type paracoccidioidomycosis in an adult.").

**e) Paracoccidioides lutzii serology diagnosis** (Count 10; top 3 shown)
- **25032829**: Gegembauer G; 2014; PLoS Negl Trop Dis 8(7):e2986; "Serology of paracoccidioidomycosis due to Paracoccidioides lutzii." Quotes: "using a total of 89 patient sera from the Central-West region of Brazil"; "P. lutzii CFA showed 100% reactivity".
- **37289316**: Kruschewsky WLL; 2023; Braz J Microbiol 54(3):1761-1767; "Paracoccidioidomycosis cases by Paracoccidioides lutzii in southeastern Brazil." Quote: "Out of the 35 retested patients, 10 (28.6%) were positive for P. lutzii CFA."
- **33322269**: Rodrigues AM; 2020; J Fungi 6(4):357; "Immunoproteomic Analysis Reveals Novel Candidate Antigens for the Diagnosis of Paracoccidioidomycosis Due to Paracoccidioides lutzii." Quote: "A total of 16 and 25 highly immunoreactive proteins were identified in P. lutzii and P. brasiliensis". Not in top 3: 26494541 (da Silva JF; 2016; Diagn Microbiol Infect Dis; serology review) and 32841237 (Pereira EF; 2020; PLoS Negl Trop Dis; serologic classification, 81 patients).

**f) Dectin-1 OR TLR2 OR TLR4 innate** (Count 22008; only 1 PCM-relevant hit)
- The query is not grouped, so it matched general innate-immunity papers. Of the top 5, only 30067137 is about PCM.
- **30067137**: Calich VLG; 2019 (Epub 2018); Virulence 10(1):810-821; "Regulatory T cells in paracoccidioidomycosis." Review of Tregs in murine PCM, including the influence of TLRs and Dectin-1. Quote: "It is demonstrated that some of these components are involved in the negative control of Treg cell expansion". No numbers.
- Off-topic and skipped: 14751757 (Takeda; TLR signaling review), 37304288 (T. cruzi MIP paper), 18549457 (Ferwerda; dectin-1 in human cells), 16754684 (Warger; Gp96 and TLR ligands).

**g) HIV OR immunosuppression** (Count 685,245; no PCM-relevant hits in top 5)
- The query is not grouped, so it returned general immunosuppression papers: 38358771 (US adult prevalence), 23095440, 36333609, 1343833, and 19415191. None is about PCM.
- A PCM-restricted query, such as paracoccidioidomycosis AND (HIV OR immunosuppression), would likely return more relevant papers. I did not run it, since you asked for these exact queries.

**h) outbreak highway Rio de Janeiro** (Count 0; no hits)
- "Rio de Janeiro" was translated to an investigator-name search, so the query returned nothing. The highway-outbreak paper 32696916 (de Macedo PM; 2020) was already retrieved in the first batch.

**i) granuloma histopathology multiple budding** (Count 2; both relevant)
- **10691092**: Xidieh CF; 1999; Med Microbiol Immunol 188(1):41-9; "Influence of the genetic background on the pattern of lesions developed by resistant and susceptible mice infected with Paracoccidioides brasiliensis." Quotes: "In B10.A mice, on the contrary, only one type of lesion was observed"; "large numbers of budding yeasts, with no evidence of fungal destruction". Mouse study.
- **12838416**: Scavone R; 2004; Med Microbiol Immunol 193(1):53-9; "Paracoccidioidomycosis: reduction in fungal load and abrogation of delayed-type hypersensitivity anergy in susceptible inbred mice submitted to therapy with trimethoprim-sulfamethoxazole." Quotes: "Therapy with either 30 or 150 mg SXT day(-1 )kg(-1), instituted 24 h after infection"; "SXT-treated mice, independently of the dosage used, had no granulomas within the parenchyma".

**j) HLA association** (Count 8; top 3 relevant)
- **1875988**: Goldani LZ; 1991; Mycopathologia 114(2):89-91; "HLA antigens in Brazilian patients with paracoccidioidomycosis." Quotes: "Eighty patients with paracoccidioidomycosis were typed for 43 HLA specificities"; "HLA-B40 (relative risk 29.2) and HLA-Cw1 (relative risk 8.8)".
- **33039601**: Cezar-Dos-Santos F; 2020; Infect Genet Evol 86:104586; "Unraveling the susceptibility of paracoccidioidomycosis: Insights towards the pathogen-immune interplay and immunogenetics." Review. Quote: "Immunogenetic features such as HLA system". No numbers.
- **11032058**: Dias MF; 2000; J Eur Acad Dermatol Venereol 14(3):166-71; "The role of HLA antigens in the development of paracoccidioidomycosis." Quote: "There is no evidence of association between a specific HLA antigen and paracoccidioidomycosis in the subjects studied." Also fetched: **43032997** (Sadahiro A; 2026; Med Mycol; HLA-DRB1*13 haplotype transmission in 30 trios, "RR = 5.0 [95% CI: 1.9 - 22.6]").

**k) gp43 vaccine P10 peptide** (Count 18; all top 5 relevant)
- **28584987**: Taborda CP; 2017; Methods Mol Biol 1625:113-128; "Peptide Vaccine Against Paracoccidioidomycosis." Quote: "Peptide P10 carries a T-CD4+ epitope". No numbers.
- **22894948**: Travassos LR; 2012; Hum Vaccin Immunother 8(10):1450-3; "Paracoccidioidomycosis vaccine." Quote: "elicits an IFN-γ rich Th-1 immune response that protects against experimental intratracheal infection". No numbers.
- **22389734**: Rittner GM; 2012; PLoS Negl Trop Dis 6(2):e1519; "Therapeutic DNA vaccine encoding peptide P10 against experimental paracoccidioidomycosis." Quotes: "PCM is responsible for more than 50% of deaths due to fungal infections"; "Systemic mycoses are the 10th most common cause of death among infectious diseases in Brazil".
- Also relevant, not in top 3: 18777638 (Travassos LR; 2008; Mycopathologia; peptide vaccine) and 19204092 (Braga CJ; 2009; Infect Immun; P10 with FliC flagellin; not fetched in the first batch, abstract seen in the fetch, not top 3).

**l) amphotericin B severe** (Count 37; top 3 shown)
- **19879504**: Ferreira MS; 2009; Paediatr Respir Rev 10(4):161-5; "Paracoccidioidomycosis." Quote: "Itraconazole is the treatment of choice, being effective in more than 95% of cases."
- **23068148**: Marques SA; 2012; Clin Dermatol 30(6):610-5; "Paracoccidioidomycosis." Quote: "amphotericin B is indicated for severe disease". No numbers.
- **26465367**: Shikanai-Yasuda MA; 2015 (see search b). Quote: "For moderate/severe cases, more prolonged treatments or even parenteral routes are required". No numbers.
- The most numeric relevant hit fetched but not in the top 3 is **27612594** (Peçanha PM; 2016; Int J Antimicrob Agents 48(4):428-30; amphotericin B lipid complex, 28 patients). Quotes: "Among 28 patients, cure was achieved in all patients (100%) using ABLC."; "Mean and median daily doses of ABLC were 3.39 mg/kg/day and 3.35 mg/kg/day". Also 20126928 (Wanke B; 2009; J Bras Pneumol) covers AmB in severe cases.

**m) quality of life** (Count 17; top 3 relevant)
- **40927623**: Cavanaugh AM; 2025; Curr Fungal Infect Rep 19(1):4; "Quality of Life, Disability, and Fungal Neglected Tropical Diseases." Review covering PCM among fungal NTDs. Quote: "Chronic paracoccidioidomycosis can have systemic involvement and commonly results in impaired pulmonary function". No numbers.
- **29940544**: Canteros CE; 2018; Medicina (B Aires) 78(3):180-184; "[Paracoccidioidomycosis: chronicle of a neglected disease]." Quote: "the poor adherence to long antifungal treatments allows the advance of the disease". No numbers.
- **23778339**: Costa AN; 2013; Clinics (Sao Paulo) 68(4):441-8; "The lung in paracoccidioidomycosis: new insights into old problems." Quotes: "Radiological abnormalities were present in 98% of cases"; "centrilobular and paraseptal emphysema (84%)" (n = 50 inactive chronic patients).
- Also relevant, not in top 3: 32863829 (Pissurno NSCA; 2020; J Venom Anim Toxins Incl Trop Dis; laryngeal sequelae and quality of life, 32 patients). Quote: "Dysphonia was present in 50% of the cases."

**n) Paracoccidioides genome sequencing Desjardins** (Count 3; all relevant)
- **22046142**: Desjardins CA; 2011; PLoS Genet 7(10):e1002345; "Comparative genomic analysis of human fungal pathogens causing paracoccidioidomycosis." Quotes: "These genomes range in size from 29.1 Mb to 32.9 Mb and encode 7,610 to 8,130 genes."; "we mapped 94% of the P. brasiliensis Pb18 assembly onto five chromosomes".
- **27704050**: Muñoz JF; 2016; mSphere 1(5):e00213-16; "Genome Diversity, Recombination, and Virulence across the Major Lineages of Paracoccidioides." Desjardins is a co-author. Quote: "we conducted whole-genome sequencing of 31 isolates representing the phylogenetic, geographic, and ecological breadth of the genus".
- **32849380**: Misas E; 2020; Front Microbiol 11:1751; "Updates and Comparative Analysis of the Mitochondrial Genomes of Paracoccidioides spp. Using Oxford Nanopore MinION Sequencing." Quote: "A comparative analysis of the mtDNA from 32 isolates of Paracoccidioides spp."

**Additional PMIDs requested**
- **33217898**: Pinheiro BG; 2020; J Fungi 6(4):293; "Molecular Tools for Detection and Identification of Paracoccidioides Species: Current Status and Future Perspectives." Quote: "The clinical diagnosis of PCM needs to be confirmed through laboratory tests." No numbers.
- **12146752**: San-Blas G; 2002; Med Mycol 40(3):225-42; "Paracoccidioides brasiliensis and paracoccidioidomycosis: molecular approaches to morphogenesis, diagnosis, epidemiology, taxonomy and genetics." Review. Quote: "Molecular diagnosis and epidemiology of paracoccidioidomycosis are also the focus of intensive research". No numbers.
- **32964690**: Kluyber D; 2021; Transbound Emerg Dis 68(3):1639-1651; "Zoonotic parasites infecting free-living armadillos from Brazil." Quote: "All seven armadillos from Cerrado tested positive for P. brasiliensis DNA".
- **26543326**: de Souza Silva C; 2015; Mediators Inflamm 2015:605450; "The Effects of Paracoccidioides brasiliensis Infection on GM-CSF- and M-CSF-Induced Mouse Bone Marrow-Derived Macrophage from Resistant and Susceptible Mice Strains." Quote: "susceptibility and resistance are strongly correlated with M1 and M2 polarization, respectively". Mouse study.
- **36633737**: Rodrigues AM; 2023; Mycopathologia 188(1-2):129-133; "Paracoccidioides and Paracoccidioidomycosis in the 21st Century." Quote: "a genus that harbors seven species, including P. brasiliensis sensu stricto". Review.
- **36806021**: de Oliveira LLC; 2023; Med Oral Patol Oral Cir Bucal 28(2):e131-e139; "Oral paracoccidioidomycosis: a retrospective study of 95 cases from a single center and literature review." Quotes: "Ninety-five cases of oral PCM were surveyed."; "Data from 21 studies (1,333 cases)".
- **36836333**: Peçanha-Pietrobom PM; 2023; J Fungi 9(2):218; "Diagnosis and Treatment of Pulmonary Coccidioidomycosis and Paracoccidioidomycosis." Quote: "they are frequently misdiagnosed as tuberculosis". Review, no numbers.
- **39914446**: Spinelli I; 2025; Med Mycol 63(2):myaf014; "Paracoccidioidomycosis-related hospitalization and mortality rates in the state of São Paulo, Brazil..." Quote: "Data on 645 municipalities were collected from government databases between 2006 and 2020."
- **41873225**: Ferreira AF; 2026; Trop Med Int Health 31(7):875-894 (Epub Mar 2026); "Paracoccidioidomycosis in Brazil: 25-Year Nationwide Trends in Mortality, Hospitalisations and In-Hospital Deaths of a Neglected Systemic Mycosis." Quotes: "We identified 4904 deaths mentioning PCM over the 25-year period"; "corresponding to a standardised mortality rate of 1.00/1,000,000 inhabitants".

**Notes**
- Searches f, g and h need re-querying with the terms grouped and PCM required. The OR operators in f and g were not bracketed, and "Rio de Janeiro" in h was mistranslated.
- Searches a and i returned fewer than 3 hits, so all their hits are reported.

**URLs read**
- The 14 esearch URLs for a through n, and the efetch batches:
  - https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&rettype=abstract&retmode=text&id=38500881,32463603,26465367,31967043,12404928,20595488,28811998,4088291,34424905,28606816,25437031
  - https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&rettype=abstract&retmode=text&id=29346653,37108936,11032058,12058728,7650582,25032829,37289316,33322269,26494541,32841237,14751757,30067137,37304288,18549457,16754684
  - https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&rettype=abstract&retmode=text&id=38358771,23095440,36333609,1343833,19415191,10691092,12838416,1875988,33039601,43032997,18777638,28584987,22894948,22389734,19204092
  - https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&rettype=abstract&retmode=text&id=19879504,23068148,27612594,20126928,40927623,29940544,23778339,23068149,32863829,27704050,32849380,22046142
  - https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&rettype=abstract&retmode=text&id=33217898,12146752,32964690,26543326,36633737,36806021,36836333,39914446,41873225

All 12 esearches returned hits, and I fetched every hit from the first 5 of each. Where a search has fewer than 3 PCM-relevant hits, or the top hits are off-topic, I say so. Quotes are verbatim and under 125 characters. Some records have no abstract, which I note.

**1) paracoccidioidomycosis[ti] AND (HIV OR AIDS)** (Count 84)
- **8589154**: Goldani LZ, Sugar AM; 1995; Clin Infect Dis 21(5):1275-81; "Paracoccidioidomycosis and AIDS: an overview." Quote: "the overall mortality of paracoccidioidomycosis among patients with AIDS is high (30%)". Review of 27 reported cases.
- **35704666**: Falcão EM; 2022; PLoS Negl Trop Dis 16(6):e0010529; "Paracoccidioidomycosis in people living with HIV/AIDS: A historical retrospective cohort study in a national reference center for infectious diseases, Rio de Janeiro, Brazil." Quotes: "We found 20 PLWHA among 684 PCM patients (2.92%)"; "Two (10.0%) patients had an evolution compatible with immune reconstitution inflammatory syndrome (IRIS)".
- **33031605**: Costa MC; 2021; Mycoses 64(2):108-122; "Oral Paracoccidioidomycosis affecting women: A systematic review." Quote: "Fifteen women (33.3% of the informed cases) presented any systemic change at the time of PCM diagnosis". HIV is one of the systemic changes listed.
- Not selected: 1882205 (Goldani LZ; 1991; Scand J Infect Dis; no abstract) and 8783743 (Nishioka SA; 1996; Clin Infect Dis; comment, no abstract).

**2) paracoccidioidomycosis[ti] AND (Th17 OR IL-17) AND patients** (Count 10)
- **31901599**: Genaro LM; 2020; Cytokine 127:154962; "Association between IL-27 and Tr1 cells in severe form of paracoccidioidomycosis." Quote: "presented higher serum concentrations of IL-27 and higher percentage of Tr1 cells". Human patients; no numbers in that sentence.
- **38500881** (already reported in the previous batch): Preite NW; 2024; Front Immunol 15:1347318. Mouse study. Quote: "sustained numbers of Th1, Th2, and Th17 T cells were detected".
- **31578565**: Finato AC; 2020; Med Mycol 58(5):667-678; "Evaluation of antifibrotic and antifungal combined therapies in experimental pulmonary paracoccidioidomycosis." Mouse study. Quote: "lower concentrations of interleukin (IL)-6, IL-17, and transforming growth factor (TGF)-β1".
- Also fetched: 28992214 (Alves ABRM; 2018; Med Mycol 56(3):332-343; IL-1 family cytokines in PCM patients; quote: "AF patients presented high serum levels of IL-1β, IL-18, IL-33, sST2, and IL-37").

**3) paracoccidioidomycosis[ti] AND (Dectin-1 OR TLR2 OR TLR4)** (Count 9)
- **30067137** (already reported in the previous batch): Calich VLG; 2019; Virulence 10(1):810-821; "Regulatory T cells in paracoccidioidomycosis." Review that covers TLRs and Dectin-1 in murine PCM.
- **24604821**: Loures FV; 2014; J Infect Dis 210(5):762-73; "Dectin-1 induces M1 macrophages and prominent expansion of CD8+IL-17+ cells in pulmonary Paracoccidioidomycosis." Quote: "dectin-1 exerts an important protective role in pulmonary paracoccidioidomycosis". Mouse study.
- **37524886**: Kaminski VL; 2023; Sci Rep 13:12391; "The immunosuppressive activity of myeloid-derived suppressor cells in murine Paracoccidioidomycosis relies on Indoleamine 2,3-dioxygenase activity and Dectin-1 and TLRs signaling." Quote: "the production of this enzyme is partially dependent on Dectin-1, TLR2, and TLR4 signaling during murine PCM". Mouse study.
- Not selected (rank 4-5): 26388856 (Feriotti C; 2015; Front Microbiol 6:913; dectin-1 and NALP3 in A/J vs B10.A mice) and 18384366 (Calich VL; 2008; FEMS Immunol Med Microbiol 53(1):1-7; TLR2/TLR4/MyD88 minireview).

**4) paracoccidioidomycosis[ti] AND outbreak AND highway** (Count 1)
- **29048286**: do Valle ACF; 2017; Emerg Infect Dis 23(11):1917-1919; "Paracoccidioidomycosis after Highway Construction, Rio de Janeiro, Brazil." Quote: "We report an outbreak of paracoccidioidomycosis after deforestation and massive earth removal". Case series; no numbers.

**5) paracoccidioidomycosis[ti] AND (dogs OR canine) AND serological** (Count 3; only one is serological)
- **28295653**: Mendes JF; 2017; Mycoses 60(6):402-406; "Paracoccidioidomycosis infection in domestic and wild mammals by Paracoccidioides lutzii." Quotes: "From the 481 animals tested, 105 (21.8%) were seropositive for IgG anti-P. lutzii"; "30 dogs (28.8%) and 10 wild mammals (9.5%) were positive only for P. lutzii". This is the only serology study.
- **15473365** (already reported in the first batch): Ricci G; 2004; Med Mycol 42(4):379-83; "Canine paracoccidioidomycosis." A single canine case, diagnosed by immunohistochemistry and PCR, not serology.
- **4424907**: Mós Edo N; 1974; Rev Inst Med Trop Sao Paulo 16(3):154-9; "[Contribution to the study of paracoccidioidomycosis. I. Possible epidemiological role of dogs. Serological and anatomo-pathological study]." Portuguese article; no abstract in the record.

**6) paracoccidioidomycosis[ti] AND (Calich) AND (genetic resistance OR model)** (Count 27)
- **30067137** (previously reported): see search 3.
- **24604821** (Loures FV; 2014): see search 3. Calich is a co-author.
- **8298272**: Singer-Vermes LM; 1993; Arch Med Res 24(3):239-45; "Advances in experimental paracoccidioidomycosis using an isogenic murine model." Quote: "A genetically controlled murine model of paracoccidioidomycosis". Review of resistant vs susceptible mice.
- Alternative: **32647342** (de Araújo EF; 2020; Sci Rep 10:11312; "Pulmonary paracoccidioidomycosis in AhR deficient hosts is severe and associated with defective Treg and Th22 responses."). Quote: "AhR controls fungal burden and excessive tissue inflammation". Mouse study.

**7) paracoccidioidomycosis[ti] AND (tuberculosis) AND (association OR coinfection)** (Count 19)
- **17906791**: Quagliato Júnior R; 2007; J Bras Pneumol 33(3):295-300; "Association between paracoccidioidomycosis and tuberculosis: reality and misdiagnosis." Quotes: "Of the 227 patients studied, 36 (15.8%) had been previously treated for TB."; "only 18 (7.9%) presented positive sputum smear microscopy results".
- **35663608**: Montalvo R; 2022; IDCases 29:e01507; "Disseminated paracoccidioidomycosis associated with lymph node tuberculosis in a non immunocompromised child." Quote: "The association of paracoccidioidomycosis (PCM) and tuberculosis (TB) produces an uncommon hyperinflammatory syndrome". Case report.
- **31148472**: Rozada AM; 2019; Future Microbiol 14:587-598; "Novel 4-methoxynaphthalene-N-acylhydrazones as potential for paracoccidioidomycosis and tuberculosis co-infection." Quote: "Compound 4k showed good synergistic antimycobacterium activity with ethambutol". In vitro study.
- Not selected: 26212497 (Guery R; 2015; Int J Dermatol 54(10):e436-9; "Coinfection with tuberculosis and paracoccidioidomycosis in French Guiana: a common misdiagnosis."; no abstract in the record) and 10624334 (de Castro CC; 1999; Br J Radiol; MRI of head and neck PCM; TB only in the differential).

**8) paracoccidioidomycosis[ti] AND (cancer OR malignancy)** (Count 85)
- **20625674**: Rodrigues Gda S; 2010; J Bras Pneumol 36(3):356-62; "Association between paracoccidioidomycosis and cancer." Quotes: "Of the 25 patients, 12 were cured of Pcm, and 4 died."; "A diagnosis of Pcm appears to increase the risk of lung cancer."
- **18780466**: Shikanai-Yasuda MA; 2008; Mycopathologia 165(4-5):303-12; "Neoplasia and paracoccidioidomycosis." Quote: "ranges from 0.16 to 14.1%, mean of 3.96%". Review.
- **35429963**: Peruzzo J; 2022; Arch Iran Med 25(3):194-195; "Paracoccidioidomycosis Simulating Eyelid Carcinoma." No abstract in the record; a case where PCM mimicked a tumor.
- Not selected: 21085834 (Wiwanitkit V; 2010; comment, no abstract). 27410917 (Fernandes FF; 2016; chylothorax with a breast mass, which was not a cancer) was also fetched.

**9) paracoccidioidomycosis[ti] AND PCR AND diagnosis AND sensitivity** (Count 11)
- **23209853**: Dias L; 2012; PLoS Negl Trop Dis 6(11):e1909; "Application of PCR in serum samples for diagnosis of paracoccidioidomycosis in the southern Bahia-Brazil." Quotes: "none of the 76 serum samples were found positive by PCR"; "Detection limit was 1.1 pg/µL of DNA."
- **21962643**: Teles FR; 2011; Talanta; "Laboratorial diagnosis of paracoccidioidomycosis and new insights for the future of fungal diagnosis." Quote: "Routine laboratorial diagnosis of PCM disease relies mainly on direct observation of the fungus". Review, no numbers.
- **39779281**: Marques de Macedo P; 2024 (Med Mycol 63(1):myae125); "A new quantitative reverse transcription PCR assay to improve the routine diagnosis of paracoccidioidomycosis." Quotes: "The RT-qPCR efficiency was 1.95 (95%) with 100% analytical specificity for both targets."; "All included PCM clinical samples were positive (100% sensitivity) for P. brasiliensis".
- Not selected (ranks 4-5): 21199139 (Buitrago MJ; 2011; J Travel Med 18(1):26-33; "The PCR method for PCM detected 100% of the cases.") and 26100437 (Gaviria M; 2015; Braz J Infect Dis 19(4):376-83; "this nested PCR assay for gp43 protein showed specificity and sensitivity rates of 100%"). Both are relevant and have numbers.

**10) paracoccidioidomycosis[ti] AND (IFN-gamma OR interferon) AND (deficiency OR IL12RB1)** (Count 13)
- **29029192**: Schimke LF; 2017; J Infect Dis 216(12):1623-1634; "Paracoccidioidomycosis Associated With a Heterozygous STAT4 Mutation and Impaired IFN-γ Immunity." Quotes: "A heterozygous missense mutation, c.1952 A>T (p.E651V) in STAT4 was identified in the index patient and her father"; "autosomal dominant STAT4 deficiency as a novel inborn error of IL-12-dependent IFN-γ immunity". Family study.
- **10892991**: Karhawi AS; 2000; Med Mycol 38(3):225-9; "Production of IFN-gamma is impaired in patients with paracoccidioidomycosis during active disease and is restored after clinical remission." Quote: "Eight male patients with active PCM, nine male patients with clinical remission". Human patients.
- **27223631**: Carvalho FM; 2016; Infect Genet Evol 43:245-51; "Polymorphisms on IFNG, IL12B and IL12RB1 genes and paracoccidioidomycosis in the Brazilian population." Quote: "the IL12RB1 641 AA genotype was more frequent in the chronic multifocal form". 156 patients.
- Not selected (ranks 4-5): 24205424 (Costa TA; 2013; PLoS Negl Trop Dis; IL-10 deficiency in mice) and 18608917 (Livonesi MC; 2008; Med Mycol 46(7):637-46; "IL-12p40-/- mice did not release detectable levels of IFN-gamma"). The latter is a mouse study.

**11) paracoccidioidomycosis[ti] AND relapse AND treatment** (Count 59)
- **36074014**: Hahn RC; 2022; Clin Microbiol Rev 35(4):e0023321; "Paracoccidioidomycosis: Current Status and Future Trends." Quote: "there may be relapses, which generally occur 5 years after the apparent cure following treatment". Review.
- **29204222**: Mendes RP; 2017; Open Microbiol J 11:224-282; "Paracoccidioidomycosis: Current Perspectives from Brazil." Quote: "azole should be the first choice in the treatment of paracoccidioidomycosis". Review.
- **24787147**: Sylvestre TF; 2014; PLoS Negl Trop Dis 8(5):e2834; "Prevalence and serological diagnosis of relapse in paracoccidioidomycosis patients." Quotes: "Out of 400 patients, 21 (5.2%) went through relapse"; "DID presented higher sensitivity in pre-treatment (80%) than at relapse (45%; p = 0.017)".
- Also relevant: 38399756 (Pereira BAS; 2024; Microorganisms 12(2):351; dot blot assay for relapse; quote: "In the relapse diagnoses, DB exhibited much higher sensitivity (90%) than DID (30%)."); 18380607 (Travassos LR; 2008; Expert Rev Anti Infect Ther; quote: "relapses remain a significant unresolved problem").

**12) paracoccidioidomycosis[ti] AND (zebrafish OR Galleria)** (Count 1)
- **29883792**: Singulani JL; 2018; Int J Pharm 547(1-2):630-636; "Potential of the association of dodecyl gallate with nanostructured lipid system as a treatment for paracoccidioidomycosis: In vitro and in vivo efficacy and toxicity." Quotes: "low toxicity in lung fibroblasts and zebrafish embryos"; "NLS + DOD promoted a significant reduction in the fungal burden of mice lungs". Zebrafish was used only for toxicity, not as an infection model. Galleria is not mentioned in the abstract.

**Notes**
- Search 4 (outbreak AND highway) returned one hit. Search 7 has 17906791 at the top, but its query terms were not grouped, so 26212497 and 10624334 were not selected.
- Search 5 was the only one where a relevant hit was serological in a dog study; 15473365 is a canine case report and 4424907 has no abstract.
- Several records have no abstract, so the quotes come only from the title or an abstract-free record where noted.

**URLs read**
- The 12 esearch URLs for 1) through 12).
- Efetch batches:
  - https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&rettype=abstract&retmode=text&id=8589154,1882205,8783743,35704666,33031605,31901599,31578565,28992214,27223631,29048286
  - https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&rettype=abstract&retmode=text&id=24604821,37524886,26388856,18384366,28295653,4424907,8298272,32647342,29883792
  - https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&rettype=abstract&retmode=text&id=17906791,31148472,10624334,26212497,35663608,20625674,21085834,18780466,35429963,27410917
  - https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&rettype=abstract&retmode=text&id=23209853,21962643,39779281,21199139,26100437,29029192,10892991,24205424,18608917
  - https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&rettype=abstract&retmode=text&id=36074014,29204222,24787147,18380607,38399756

**Interpretation note.** The MONDO ID given (MONDO:0005894) is paracoccidioidomycosis (PCM), a systemic fungal infection, so it has no causal human gene. It is caused by thermally dimorphic fungi of the genus *Paracoccidioides*. The genetic sections below therefore cover host susceptibility and modifier genes and the pathogen's genome, not Mendelian disease genes.

**Method and limits.** Sources were taken from PubMed (NCBI E-utilities searches and abstract fetches) and web searches during this session. Quotes are verbatim from abstracts, and most are 125 characters or shorter. I did not retrieve ICD-10/ICD-11, MeSH, Orphanet or NCBI Taxonomy identifiers in this session, so those fields are marked as needing checks. Ontology term suggestions (HPO, GO, CL, UBERON, CHEBI, NCIT) are my own mappings, not database lookups, so their IDs should be checked before ingestion.

---

# Paracoccidioidomycosis (MONDO:0005894): Disease Characteristics Report

## 1. Disease Information

**Overview.** PCM is a systemic endemic mycosis of Latin America caused by *Paracoccidioides* spp. These fungi live in soil as mycelium and become yeast at body temperature in the host.
- The Brazilian clinical-management guidelines update the first Brazilian consensus. They cover "etiological, ecoepidemiological, molecular epidemiological, and immunopathological data," with emphasis on diagnosis and on managing the clinical forms and sequelae (Shikanai-Yasuda et al., 2017, *Rev Soc Bras Med Trop* 50:715–740, PMID 28746570; erratum PMID 29044299; Portuguese version PMID 30133688).
- A 2022 review covers the current status of the disease (Hahn et al., *Clin Microbiol Rev*, PMID 36074014).
- A global guideline for the endemic mycoses covers PCM, with "Experts from 23 countries" contributing (Thompson et al., 2021, *Lancet Infect Dis*, PMID 34364529).

**Identifiers**
- MONDO:0005894 (given in the request).
- OMIM: not applicable, since this is not a Mendelian disease.
- ICD-10, ICD-11, MeSH and Orphanet codes were **not retrieved in this session** and need checking.

**Synonyms.** South American blastomycosis; PCM; paracoccidioidal granuloma.

**Evidence source.** The information comes from aggregated, disease-level sources: guidelines, cohorts, case series and national mortality databases. It does not come from individual EHR records.

## 2. Etiology

### Causal factors
- **Infectious cause.** The disease is caused by inhaling conidia of *Paracoccidioides*.
- **Species.** Turissini et al. (2017) proposed that the genus is "composed of five phylogenetic species" and moved to "elevate four of these phylogenetic species to formally described taxonomic species" (PMID 28602831). Those four are *P. brasiliensis* sensu stricto, *P. americana*, *P. restrepiensis* and *P. venezuelensis*; *P. lutzii* had been described separately.
- **Species count is still debated.** A 2023 review describes "a genus that harbors seven species, including P. brasiliensis sensu stricto" (PMID 36633737).

### Risk factors (environmental and demographic)
- **Rural and agricultural exposure.** The fungus's "major hosts are humans and armadillos," with "a higher risk in coffee and tobacco plantations" (Martinez, 2017, PMID 29371520).
- **Smoking.** In a case-control study in Espírito Santo, Brazil, "The risk of becoming ill was 14 times greater among smokers," and smoking "for more than 20 years" gave OR = 10.1 (dos Santos et al., 2003, PMID 12700804).
- **Combined risk profile.** A case report summarises: "Rural environment, male gender, cigarette smoking, and alcohol abuse were risk factors" (PMID 32280651).
- **Soil disturbance and outbreaks**
  - An outbreak followed "deforestation and massive earth removal" during highway construction in Rio de Janeiro (do Valle et al., 2017, *Emerg Infect Dis*, PMID 29048286).
  - *P. brasiliensis* DNA was detected "in shallow soil samples around the highway" (de Macedo et al., 2020, PMID 32696916).
- **Climate and land-use change.** These were proposed to explain an emerging cluster of acute/subacute cases in children in Northeast Argentina (Giusiano et al., 2019, PMID 29346653).
- **Male sex.** Infection is equally common in both sexes but disease is not. One study found "females and males are infected with similar magnitudes (21.9% vs. 25.2%)" (Brito et al., 2021, PMID 34436194), yet clinical disease is strongly male-predominant (see Section 9).
- **Immunosuppression**
  - **HIV:** "We found 20 PLWHA among 684 PCM patients (2.92%)" (Falcão et al., 2022, PMID 35704666).
  - **Cancer:** In patients with PCM, associated cancer "ranges from 0.16 to 14.1%, mean of 3.96%" (PMID 18780466).

### Genetic risk factors (host)
| Gene / locus | Finding | Evidence |
|---|---|---|
| *STAT4* | A heterozygous variant, "c.1952 A>T (p.E651V) in STAT4," was found in the index patient and her father. The authors propose "autosomal dominant STAT4 deficiency as a novel inborn error of IL-12-dependent IFN-γ immunity." | PMID 29029192 (human family) |
| *IL18* | "IL18-607 A-allele … OR = 3.10 (95% CI: 1.24-7.77)" for the acute form; 149 patients and 110 controls. | PMID 33117339 |
| *IL12RB1* | "the IL12RB1 641 AA genotype was more frequent in the chronic multifocal form"; 156 patients. | PMID 27223631 |
| HLA | HLA-B40 (RR 29.2) and HLA-Cw1 (RR 8.8) were associated with PCM in 80 patients. | PMID 1875988 |
| HLA (negative result) | "There is no evidence of association between a specific HLA antigen and paracoccidioidomycosis." | PMID 11032058 |
| HLA-DRB1*13 | Transmission of an HLA-DRB1*13 haplotype in 30 trios: "RR = 5.0." | PMID 43032997 (2026) |
| *IL10*, *TNF* | SNP frequencies were studied. "91% of PCM patients and 84% of noninfected individuals carried the G allele." | PMID 17145373 |
| *CTLA4* | "no association between the CTLA-4 SNPs -318 and +49." | PMID 21537684 |

A review of host immunogenetics is available (PMID 33039601).

### Protective factors
- **Female sex hormones.** Estradiol blocks the fungus's switch to the invasive yeast form in vitro. Mycelium-to-yeast "Transformation of three isolates was inhibited to 71, 33, and 19% of the control values" (Restrepo et al., 1984, PMID 6500694).
  - Conidium-to-yeast conversion was "reduced to 10.7 and 34.4% of the control values by 17-beta-estradiol at 10(-6) and 10(-8) M" (PMID 3343055).
  - The protection may not be explained by this mechanism alone. A 2021 study says inhibiting conversion "alone, fails to explain the female-associated protection" and suggests hormones also modulate host immunity (PMID 34436194).
- **Genetic protective factors.** Epistatic interactions among inflammasome gene variants were associated with reduced risk (OR = 0.34; 95% CI 0.17–0.69). The study included 154 patients and 192 gp43-reactive healthy controls (da Silva Coelho et al., 2026, PMID 42715385).

### Gene–environment interaction
- Most people exposed are infected without disease (shown by skin-test or gp43 reactivity). Disease seems to need exposure plus host factors such as male sex/hormones, smoking, and inherited weakness in IFN-γ immunity (STAT4, IL12RB1).
- This combined model is **inferred** by joining the studies above. No formal GxE study was retrieved, and CTD has no relevant entries.

## 3. Phenotypes

The two main forms are:
- **Acute/subacute (juvenile) form:** reticuloendothelial disease in children and young adults.
- **Chronic (adult) form:** lung and mucosal disease in adult men.

In Argentina, "The chronic clinical form occurred in 85.6% of cases and the acute/subacute form occurred in 14.4%," and in Northwest Argentina "the acute/subacute form exceeded 37%" (466 cases; PMID 37108936). A neuroimaging review puts the chronic form at "74% to 95% of symptomatic cases" (PMID 37554584).

| Phenotype | Suggested HPO | Type | Frequency / features | Source |
|---|---|---|---|---|
| Pulmonary involvement / radiological abnormalities | HP:0002088 Abnormal lung morphology | Sign/imaging | In inactive chronic PCM, "Radiological abnormalities were present in 98% of cases" | PMID 23778339 |
| Emphysema (sequela) | HP:0002097 Emphysema | Sign | "centrilobular and paraseptal emphysema (84%)" (n=50). Mean emphysema 40.2% vs 13.6% in two regions | PMID 23778339; 28811998 |
| Pulmonary fibrosis (sequela) | HP:0002206 Pulmonary fibrosis | Sign | Fibrosis 11.3% vs 2.3% in two regions | PMID 28811998 |
| Pulmonary hypertension | HP:0002092 | Sign | "Three cases developed pulmonary hypertension" (n=12, autopsy series) | PMID 4088291 |
| Oral mucosal ulcers ("moriform stomatitis") | HP:0000155 Oral ulcer | Sign | 95 single-centre cases; 1,333 cases pooled from 21 studies | PMID 36806021 |
| Laryngeal involvement / dysphonia | HP:0001609 Hoarse voice | Symptom | "Dysphonia was present in 50% of the cases" (laryngeal sequelae, n=32) | PMID 32863829 |
| Lymphadenopathy (acute form) | HP:0002716 | Sign | Typical of the acute/subacute form; "severe disseminated and aggressive presentations" in children | PMID 29346653 |
| Eosinophilia (juvenile form) | HP:0001880 | Lab | "Patients with JF showed eosinophilia and increased levels of TGF-beta" | PMID 12058728 |
| Elevated IgE/IgG4 against gp43 | HP:0003212 Increased IgE | Lab | Juvenile form | PMID 12058728 |
| Adrenal insufficiency | HP:0000846 | Sign/lab | 2.9% (6 cases); 7.1% after long post-treatment follow-up | PMID 12404928; 20595488 |
| CNS involvement (neuro-PCM) | HP:0002011 Abnormal CNS morphology | Sign | 104 patients across 34 studies; 16% mortality | PMID 36062632 |
| Skin lesions | HP:0000951 Abnormality of the skin | Sign | Described in dermatology reviews (PMID 38852743); no pooled frequency was retrieved | — |

**Quality of life.** Chronic PCM "commonly results in impaired pulmonary function" (PMID 40927623). Dysphonia from laryngeal sequelae lowers voice-related quality of life (PMID 32863829). No validated PCM-specific QoL instrument or EQ-5D data were retrieved.

## 4. Genetic / Molecular Information

- **Causal human genes:** none, since this is an infectious disease.
- **Host susceptibility variants:** see the table in Section 2.
  - *STAT4* p.E651V (c.1952A>T) is a germline heterozygous missense variant. The authors describe it as an autosomal-dominant inborn error with impaired IFN-γ immunity (PMID 29029192).
  - Its ClinVar/ACMG classification and gnomAD allele frequency were **not retrieved**.
- **Pathogen genome**
  - "These genomes range in size from 29.1 Mb to 32.9 Mb and encode 7,610 to 8,130 genes"; and "we mapped 94% of the P. brasiliensis Pb18 assembly onto five chromosomes" (Desjardins et al., 2011, PMID 22046142).
  - Whole-genome sequencing of "31 isolates representing the phylogenetic, geographic, and ecological breadth of the genus" was used to study diversity, recombination and virulence (PMID 27704050).
  - Mitochondrial genomes of 32 isolates were compared (PMID 32849380).
- **Epigenetics and chromosomal abnormalities (host):** no data retrieved; not applicable as causes.

## 5. Environmental Information

- **Infectious agent:** *Paracoccidioides brasiliensis* complex (*P. brasiliensis* s.s., *P. americana*, *P. restrepiensis*, *P. venezuelensis*) and *P. lutzii* (PMID 28602831). NCBI Taxonomy IDs were not retrieved.
- **Exposures:** agricultural soil, coffee and tobacco plantations (PMID 29371520), and large-scale earth moving or deforestation (PMID 29048286, 32696916).
- **Lifestyle:** tobacco smoking (PMID 12700804) and alcohol abuse (PMID 32280651).

## 6. Mechanism / Pathophysiology

### Causal chain
1. Soil disturbance aerosolises *Paracoccidioides* conidia or mycelial fragments, which **leads to** inhalation into the distal airways and alveoli (epidemiological evidence: PMID 29048286, 32696916).
2. At 37 °C the conidia convert to multibudding yeast, **resulting in** the invasive parasitic form. 17β-estradiol inhibits this conversion, which **leads to** lower disease risk in women (in vitro: PMID 6500694, 3343055; the in vivo link is only partly shown, PMID 34436194).
3. The yeast is recognised by alveolar macrophages and neutrophils through pattern-recognition receptors (Dectin-1, TLR2/TLR4, mannose receptors). This **leads to** cytokine production and macrophage polarisation.
   - "dectin-1 exerts an important protective role" (mouse study, PMID 24604821).
   - Neutrophil depletion "resulted in decreased survival times of susceptible but not resistant mice" (PMID 16603588).
4. Antigen presentation **leads to** T-cell differentiation, and the outcome branches:
   - **4a. Resistance branch (Th1/Th17, IL-12→STAT4→IFN-γ):** this **results in** compact epithelioid granulomas, fungal containment, and either asymptomatic infection or limited chronic disease. "Th1 and Th2 patterns … associated with PCM resistance and susceptibility, respectively" (review: frontiersin.org/articles/10.3389/fcimb.2020.595301). Weaker IFN-γ signalling (STAT4 p.E651V) **leads to** disease (PMID 29029192).
   - **4b. Susceptibility branch (Th2/Th9, Tregs, Tr1, IgE/IgG4, TGF-β, eosinophilia):** this **results in** loose granulomas, fungal spread through the reticuloendothelial system, and the acute/juvenile form (human: PMID 12058728; Tr1/IL-27 in severe PCM, PMID 31901599; Treg review, PMID 30067137).
5. Active disease causes antigen-specific immunosuppression: "Production of IFN-gamma is impaired in patients … during active disease and is restored after clinical remission" (PMID 10892991). This **leads to** further spread. Myeloid-derived suppressor cells acting through IDO (mouse, PMID 37524886) and the checkpoint pathways CTLA-4 and PD-1 (mouse, PMID 38500881) contribute.
6. Chronic granulomatous inflammation in the lung (TGF-β, IL-6, IL-17) **leads to** fibrosis and emphysema. This **results in** lasting pulmonary sequelae, sometimes with pulmonary hypertension (human: PMID 28811998, 4088291; serum proteomics of severe sequelae, PMID 34424905; antifibrotic mouse study, PMID 31578565).
7. Granulomatous lesions in other sites **result in** mucosal ulcers, laryngeal scarring (dysphonia), adrenal destruction (adrenal insufficiency) and CNS lesions.

### Mechanism details
- **Mouse genetic resistance model.** A/J mice are resistant and B10.A mice susceptible.
  - In B10.A mice, lesions contained "large numbers of budding yeasts, with no evidence of fungal destruction" (PMID 10691092).
  - Paradoxically, susceptible mice have more efficient early innate immunity: their alveolar macrophages are "more competent … to control initial … infection" (PMID 18281437).
  - Macrophage polarisation differs: M1 in susceptible and M2 in resistant mice (PMID 23382985, 26543326).
- **Other pathways:** IL-1 family cytokines and the inflammasome are raised in the acute form (human: "AF patients presented high serum levels of IL-1β, IL-18, IL-33, sST2, and IL-37," PMID 28992214). The aryl hydrocarbon receptor (AhR) is needed for Treg and Th22 responses (mouse, PMID 32647342).
- **Proteomics:** "Seventy-two differentially expressed serum proteins" distinguished severe from mild/moderate pulmonary sequelae (PMID 34424905).
- **Single-cell, spatial and CRISPR data:** none retrieved.

**Suggested GO terms:** GO:0002227 innate immune response in mucosa; GO:0032729 positive regulation of type II interferon (IFN-γ) production; GO:0042093 T-helper cell differentiation; GO:0072538 T-helper 17 type immune response; GO:0002291 T cell activation via T cell receptor contact with antigen bound to MHC molecule on antigen presenting cell; GO:0002432 granuloma formation; GO:0030225 macrophage differentiation; GO:0042742 defense response to bacterium is **not** appropriate, so use GO:0050832 defense response to fungus; GO:0061844 antimicrobial humoral immune response; GO:0030198 extracellular matrix organization (fibrosis).

**Suggested CL terms:** CL:0000583 alveolar macrophage; CL:0000775 neutrophil; CL:0000545 T-helper 1 cell; CL:0000899 T-helper 17 cell; CL:0000546 T-helper 2 cell; CL:0000815 regulatory T cell; CL:0000771 eosinophil; CL:0000451 dendritic cell; CL:0000616 epithelioid cell (verify).

## 7. Anatomical Structures Affected

- **Primary organ: lung.** Suggested UBERON:0002048 lung and UBERON:0002299 alveolus.
- **Mucosae and other sites**
  - Oral mucosa (UBERON:0003729 mouth mucosa) (PMID 36806021).
  - Larynx (UBERON:0001737) (PMID 32863829).
  - Skin (UBERON:0002097).
  - Lymph nodes (UBERON:0000029), especially in the acute form.
  - Adrenal gland (UBERON:0002369) (PMID 12404928).
  - Brain (UBERON:0000955) (PMID 36062632).
- **Body systems:** respiratory, digestive (oral and pharyngeal), integumentary, lymphoreticular, endocrine and nervous.
- **Tissue level:** granulomatous inflammation in connective and epithelial tissue; pulmonary interstitium (fibrosis); alveolar walls (emphysema).
- **Subcellular level:** the fungus survives in macrophage phagosomes (suggested GO:0045335 phagocytic vesicle). No specific retrieved source covers this.
- **Laterality:** lung lesions are typically bilateral on imaging (PMID 23778339 reports widespread abnormalities). No explicit laterality statistic was retrieved.

## 8. Temporal Development

- **Onset**
  - Acute/subacute form: children, adolescents and young adults, developing over weeks to months. In the Argentine childhood cluster, patients were aged "10 to 16 (median 12)" (PMID 29346653). A review of 163 paediatric reports from 1970–2023 is available (PMID 41298938).
  - Chronic form: adults, usually men, with an insidious onset that follows reactivation of a latent infection.
- **Progression:** untreated disease progresses and spreads. Treatment is long, and "poor adherence to long antifungal treatments allows the advance of the disease" (PMID 29940544).
- **Remission and relapse**
  - Remission is treatment-induced.
  - "Out of 400 patients, 21 (5.2%) went through relapse" (PMID 24787147).
  - Relapses "generally occur 5 years after the apparent cure" (PMID 36074014).
- **Critical period:** early diagnosis, before fibrosis develops, is the window to prevent sequelae (inferred from the sequelae literature).

## 9. Inheritance and Population

- **Inheritance:** not applicable (infectious). Host susceptibility is multifactorial. A rare autosomal-dominant STAT4 deficiency has been described in one family (PMID 29029192).
- **Incidence**
  - Brazil, highly endemic areas: about 1 to 3 per 100,000 per year (scielo.br summaries; PMID 32280651 gives "1 to 3.7 cases per 100.000 annually in Brazil").
  - Rondônia (hyperendemic): mean 9.4 per 100,000 per year (SciELO source found through web search).
- **Mortality**
  - Brazil 1980–1995: 3,181 deaths; mean annual rate "1.45 per million inhabitants" (Coutinho et al., 2002, PMID 12244377).
  - Brazil over 25 years: "4904 deaths mentioning PCM," with a "standardised mortality rate of 1.00/1,000,000" (Ferreira et al., 2026, PMID 41873225).
  - São Paulo state 2006–2020: hospitalisation and mortality data for 645 municipalities (PMID 39914446).
- **Geography:** endemic from Mexico to Argentina, with Brazil carrying most of the burden.
  - *P. restrepiensis* predominates in Colombia, and *P. venezuelensis* in Venezuela.
  - *P. lutzii* occurs in Central-West Brazil and the Amazon (PMID 25032829) and also in southeastern Brazil (PMID 37289316).
- **Sex ratio:** strongly male-predominant; about 13:1 in some endemic areas (cited in the hormone literature, PMC8398402 / PMID 34436194). This contrasts with similar infection rates in both sexes.
- **Age:** mostly adults aged 30–60 with the chronic form (no exact retrieved figure); children and young adults with the acute form.

## 10. Diagnostics

- **Direct mycology and histopathology (gold standard)**
  - Multiple-budding yeast ("pilot's wheel") seen on direct exam, culture or biopsy, in granulomatous lesions.
  - "Routine laboratorial diagnosis of PCM disease relies mainly on direct observation of the fungus" (PMID 21962643).
  - Confirming the disease "needs to be confirmed through laboratory tests" (PMID 33217898).
- **Serology**
  - Double immunodiffusion (DID) against gp43 or crude antigen is standard. Review of gp43: PMID 37052751.
  - DID sensitivity was 80% before treatment but 45% at relapse (PMID 24787147).
  - A dot blot reached 90% sensitivity for relapse, compared with 30% for DID (PMID 38399756).
  - ***P. lutzii* caveat:** standard *P. brasiliensis* antigens perform poorly, so species-specific antigen is needed. "P. lutzii CFA showed 100% reactivity" (89 sera, PMID 25032829); see also PMID 37289316 and 33322269.
- **Molecular tests**
  - A nested PCR for the gp43 gene gave "specificity and sensitivity rates of 100%" (PMID 26100437).
  - A new RT-qPCR showed "100% sensitivity" on clinical samples (PMID 39779281).
  - PCR on serum was insensitive: "none of the 76 serum samples were found positive by PCR" (PMID 23209853).
- **Imaging**
  - Chest HRCT shows emphysema, fibrosis and nodules (PMID 28811998, 23778339).
  - MRI is used for CNS disease (PMID 37554584, 36062632).
- **Functional testing:** lung function tests for sequelae (PMID 40927623). Adrenal function testing is advised (PMID 20595488).
- **Differential diagnosis**
  - **Tuberculosis** is the main one, and the two can coexist. "Of the 227 patients studied, 36 (15.8%) had been previously treated for TB" (PMID 17906791). PCM is "frequently misdiagnosed as tuberculosis" (PMID 36836333).
  - **Cancer**, especially lung and oral carcinoma. "A diagnosis of Pcm appears to increase the risk of lung cancer" (PMID 20625674).
  - Histoplasmosis, leishmaniasis, lymphoma and sarcoidosis are other differentials based on clinical knowledge; no specific retrieved source covers them.
- **Genetic testing:** not used for diagnosis. Consider an inborn-error-of-immunity work-up (IL-12/IFN-γ axis, STAT4) for unusual or severe cases (PMID 29029192).
- **Screening:** there is no population screening.

## 11. Outcome / Prognosis

- **Mortality**
  - See the national rates in Section 9.
  - With AIDS, "the overall mortality of paracoccidioidomycosis … is high (30%)" (PMID 8589154).
  - In neuro-PCM, "We found a 16% mortality, lower than in the previous review (44%)" (PMID 36062632).
  - In paediatric reports, "Seven fatalities (5%)" (PMID 41298938).
  - In PCM with cancer, "Of the 25 patients, 12 were cured of Pcm, and 4 died" (PMID 20625674).
  - **IRIS:** in people with HIV, "Two (10.0%) patients had an evolution compatible with immune reconstitution inflammatory syndrome (IRIS)" (PMID 35704666).
- **Morbidity and sequelae:** "Infection sequelae are mainly related to pulmonary and adrenal insufficiency" (PMID 26465367). Other sequelae are emphysema and fibrosis (PMID 23778339, 28811998), laryngeal stenosis and dysphonia (PMID 32863829), and pulmonary hypertension (PMID 4088291).
- **Prognostic factors:** acute or disseminated form, immunosuppression, CNS involvement, treatment adherence, and smoking (inferred for sequelae). For a biomarker, serum proteins distinguish severe pulmonary sequelae (PMID 34424905).

## 12. Treatment

| Drug | Class / mechanism | Evidence | Suggested NCIT |
|---|---|---|---|
| Itraconazole | Triazole; inhibits ergosterol synthesis via CYP51 | Quasi-experimental study, n=177. "time to clinical cure was shorter … (105 vs. 159 days; p = 0.001)" than with cotrimoxazole; adverse events 6.4% vs 20.0% (PMID 24743230). "Itraconazole is the treatment of choice, being effective in more than 95% of cases" (PMID 19879504). | Itraconazole (C1140) |
| Trimethoprim-sulfamethoxazole (cotrimoxazole) | Inhibits folate synthesis | An alternative, including in pregnancy and in co-endemic settings. Mouse study: lower fungal load and no parenchymal granulomas (PMID 12838416). | Trimethoprim/Sulfamethoxazole (verify code) |
| Amphotericin B (deoxycholate or lipid complex) | Polyene; binds ergosterol | For severe disease, "amphotericin B is indicated for severe disease" (PMID 23068148). With the lipid complex, "cure was achieved in all patients (100%)" (n=28) at a mean dose of 3.39 mg/kg/day (PMID 27612594). | Amphotericin B (C223) |
| Other azoles (voriconazole etc.) | Azoles | "azole should be the first choice in the treatment" (PMID 29204222) | — |

- **Treatment plan:** induction and consolidation over months to years. Moderate or severe cases need "more prolonged treatments or even parenteral routes" (PMID 26465367). Brazilian guideline algorithms: PMID 28746570.
- **Cure criteria:** clinical, radiological and serological (falling DID titres).
- **Supportive care:** stopping smoking, nutritional support, adrenal hormone replacement when needed, speech therapy for laryngeal sequelae, and lung rehabilitation. These are standard clinical practice; no trial data were retrieved.
- **Pharmacogenomics:** no PCM-specific data were retrieved. Itraconazole is a CYP3A4 substrate and inhibitor; that is general pharmacology, not retrieved here.
- **Experimental approaches**
  - Therapeutic vaccines based on the P10 peptide (a gp43 CD4+ T-cell epitope): P10 "elicits an IFN-γ rich Th-1 immune response that protects" in mice (PMID 22894948); a DNA vaccine is also being studied (PMID 22389734, 28584987).
  - Immune-checkpoint blockade of CTLA-4/PD-1 in mice: "the first study demonstrating the efficacy of CPI blockade in the treatment of pulmonary PCM" (PMID 38500881).
  - Antifibrotic combination therapy (mouse, PMID 31578565).
  - Nanostructured dodecyl gallate (mouse and zebrafish-embryo toxicity, PMID 29883792).
  - No NCT-registered trials were retrieved in this session.
- **Gene, cell and RNA therapies:** not applicable or none.

## 13. Prevention

- **Primary prevention:** there is no licensed vaccine; P10-based vaccines are preclinical (PMID 22894948, 28584987).
  - Lowering exposure during earth-moving and deforestation (PMID 29048286) and stopping smoking (PMID 12700804) are reasonable measures, inferred from the risk data.
- **Secondary prevention:** early diagnosis, especially telling PCM apart from TB in endemic areas (PMID 17906791). In people with HIV, check for PCM when they come from endemic areas (PMID 35704666).
- **Tertiary prevention:** complete the long treatment course; monitor serology after treatment to catch relapse (PMID 24787147, 38399756); check adrenal function over the long term (PMID 20595488).
- **Public health:** PCM is a neglected disease (PMID 29940544). Compulsory notification exists only in some Brazilian states; that point comes from general knowledge and was not retrieved here.
- **Genetic counselling:** not applicable, except in rare inborn-error families.
- **Prophylaxis:** no established chemoprophylaxis.

## 14. Other Species / Natural Disease

- **Armadillos (*Dasypus novemcinctus*)** are the main wild host and proposed reservoir.
  - "Out of 21 armadillos captured in the area, one had a lung granuloma containing fungal cells" (PMID 10531678).
  - "All seven armadillos from Cerrado tested positive for P. brasiliensis DNA" (PMID 32964690).
  - Reviews cover their role as a reservoir (PMID 28553014).
- **Dogs and other mammals**
  - "From the 481 animals tested, 105 (21.8%) were seropositive for IgG anti-P. lutzii," including "30 dogs (28.8%)" (PMID 28295653).
  - Clinical canine PCM is rare: one canine case was confirmed by IHC and PCR (PMID 15473365).
- **Zoonotic potential:** none. Infection comes from the environment (soil), and there is no animal-to-human transmission. Animals serve as sentinels.
- **Orthologous genes, breed predispositions (VBO) and OMIA entries:** not applicable or not retrieved.

## 15. Model Organisms

- **Main model: isogenic mice, A/J (resistant) vs B10.A (susceptible)**, infected intratracheally or intraperitoneally (Singer-Vermes et al., 1993, PMID 8298272; PMID 10691092, 16603588, 18281437, 23382985).
- **Knockout mice** are used to study mechanisms:
  - IL-12p40−/−: these mice "did not release detectable levels of IFN-gamma" (PMID 18608917).
  - IL-10 deficiency (PMID 24205424).
  - AhR deficiency (PMID 32647342).
  - Dectin-1 pathways (PMID 24604821).
- **What the mice reproduce:** the granulomatous lung disease, the split between resistance and susceptibility, the role of the Th1/Th17 vs Treg balance, and fibrotic sequelae (PMID 31578565).
- **Limitations:** mice are infected with high-dose yeast or conidia, so they do not reproduce decades-long latency or the human chronic adult-male phenotype. Hormone effects in mice have given conflicting results (PMID 34436194).
- **Other models:** zebrafish embryos have been used only for drug toxicity (PMID 29883792). An overview of animal models and antifungal agents: Goldani 2017 (PMID 28324244). In vitro models use mouse bone-marrow-derived macrophages (PMID 26543326).
- **Resources:** MGI (A/J and B10.A strains). No dedicated PCM model database was found.

---

## Key gaps
- ICD, MeSH, Orphanet and NCBI Taxon IDs were not retrieved in this session.
- There are no randomized controlled trials; the best comparison is the quasi-experimental PMID 24743230.
- No validated QoL instrument exists for PCM.
- There are no GWAS, epigenetic, single-cell or spatial studies.
- No ClinVar classification was found for the STAT4 variant.

**Web sources used:** [SciELO – Brazilian guidelines](https://www.scielo.br/j/rsbmt/a/Ynd6SxcPqLjtqkFyVp678zj/?lang=en); [Martinez 2017 (PMC5715958)](https://pmc.ncbi.nlm.nih.gov/articles/PMC5715958); [Coutinho 2002, Cad Saúde Pública](https://www.scielo.br/j/csp/a/fWGRqNgLsdrQzjcDMWtnRJC/?lang=en); [Brito 2021 (PMC8398402)](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC8398402/); [Cavalcante 2014 (PMC3990481)](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC3990481/); [Frontiers Cell Infect Microbiol 2020 review](https://www.frontiersin.org/articles/10.3389/fcimb.2020.595301/pdf); [Treg review (PMC6779406)](https://pmc.ncbi.nlm.nih.gov/articles/PMC6779406); [Turissini 2017 (PMC8335726)](https://pmc.ncbi.nlm.nih.gov/articles/PMC8335726); [Restrepo 1984 (PMC261537)](https://pmc.ncbi.nlm.nih.gov/articles/PMC261537). The PMIDs above were taken from NCBI E-utilities (eutils.ncbi.nlm.nih.gov).

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 104 |
| Resolved | 104 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 48 |
| Quoted claims found in source | 44 |
| Quoted claims **not** found in source | 4 |
| References weighed for topical relevance | 104 |
| On topic | 42 |
| Off topic | 4 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `DOI:10.3389/fcimb.2020.595301` *(abstract only)*: "Th1 and Th2 patterns … associated with PCM resistance and susceptibility, respectively"
  - closest text in source: "T-cell mediated immunity, mainly T helper (Th)1 and Th17 responses, are essential for protection against these dimorphic fungi; thus, IL-17 production is associated with neutrophil and macrophage recruitment at the site of infection accompanied by chemokines and proinflammatory cytokines production, a mechanism that is mediated by some pattern recognition receptors (PRRs), including Dectin-1, Dectine-2, TLRs, Mannose receptor (MR), Galectin-3 and NLPR3, and the adaptor molecules caspase adaptor recruitment domain family member 9 (Card9), and myeloid differentiation factor 88 (MyD88)"
- `PMID:10892991` *(abstract only)*: "Production of IFN-gamma is impaired in patients … during active disease and is restored after clinical remission"
  - closest text in source: "The suppressed production of IFN-gamma in patients with active disease may underscore the cellular immune deficiency seen in these patients."
- `PMID:18281437` *(abstract only)*: "more competent … to control initial … infection"
  - closest text in source: "Unexpectedly, our results demonstrated that susceptibility to a fungal pathogen can be associated with an efficient innate immunity, while a deficient innate response can ultimately favor the development of a resistant pattern to infection"
- `PMID:8589154` *(abstract only)*: "the overall mortality of paracoccidioidomycosis … is high (30%)"
  - closest text in source: "Despite specific therapy with different regimens, the overall mortality of paracoccidioidomycosis among patients with AIDS is high (30%)"

### References that may not be about this subject

These identifiers resolve, so they are not fabrications, but the records they resolve to share almost none of this report's vocabulary. That is a clue and not a verdict - a paper can be relevant in ways its title and abstract do not spell out - so read them before deciding:

- `PMID:28602831` (2 mentions) - Species boundaries in the human pathogen Paracoccidioides.
  - shared terms: gene, brasiliensis
- `PMID:32849380` (1 mention) - Updates and Comparative Analysis of the Mitochondrial Genomes of Paracoccidioides spp. Using Oxford Nanopore MinION Sequencing.
  - shared terms: gene, brasiliensis
- `PMID:37052751` (1 mention) - The story of Paracoccidiodes gp43.
  - shared terms: none
- `PMC:PMC8335726` (3 mentions) - Species boundaries in the human pathogen Paracoccidioides.
  - shared terms: gene, brasiliensis

Weighed against this report's own most characteristic terms: `disease`, `pcm`, `patient`, `form`, `sequelae`, `acute`, `host`, `clinical`, `adrenal`, `lung`, `infection`, `pulmonary`, `gene`, `stat4`, `fibrosis`, `found`, `ifn`, `severe`, `chronic`, `brasiliensis`.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 42 |
| Resolved | 41 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 1 |
| Unverifiable | 0 |
| Terms whose name was checked | 10 |
| Terms named correctly | 5 |
| Terms named as a **different** term | 1 |
| Terms whose name is worth a second look | 4 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MONDO:0005894` (3 mentions) - the report calls it "given in the request"; MONDO calls it **paracoccidioidomycosis**

### Obsolete terms

These terms are real but deprecated. Citing one is not a fabrication; it does mean the report is naming something the ontology has retired:

- `CL:0000616` (obsolete sporangiospore) (1 mention)

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `HP:0002092` (1 mention) - the report calls it "Pulmonary hypertension"; HP calls it **Pulmonary arterial hypertension**, and lists "Pulmonary artery hypertension" among its other names
- `HP:0002716` (1 mention) - the report calls it "Lymphadenopathy (acute form)"; HP calls it **Lymphadenopathy**
- `HP:0001880` (1 mention) - the report calls it "Eosinophilia (juvenile form)"; HP calls it **Increased total eosinophil count**, and lists "Eosinophilia" among its other names
- `UBERON:0002097` (1 mention) - the report calls it "Skin"; UBERON calls it **skin of body**, and lists "skin" among its other names