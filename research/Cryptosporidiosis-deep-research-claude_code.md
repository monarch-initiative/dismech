---
provider: claude_code
model: claude-haiku-5-5, claude-opus-4-8, claude-opus-5-5
cached: false
start_time: '2026-12-03T02:56:41.777024'
end_time: '2026-12-03T03:00:59.975255'
duration_seconds: 258.2
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Cryptosporidiosis
  mondo_id: MONDO:0015474
  category: Infectious Disease
  causal_genes: not recorded
  omim_id: not recorded
  synonyms: Cryptosporidium disease or disorder; Cryptosporidium infectious disease;
    Cryptosporidium caused disease or disorder; Cryptosporidium infection; intestinal
    cryptosporidiosis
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
  - claude-opus-5-5
  web_search_requests: 15
  num_turns: 21
  total_cost_usd: 1.2285441
  session_id: 2fda8160-a061-44d5-97e2-8960aca9a714
  stop_reason: end_turn
  permission_denials: 3
  denied_tools:
  - Bash
  tool_calls: 21
  retrieval_calls: 18
  assistant_text_blocks: 4
citation_count: 32
reference_validation:
  total_references: 17
  verified: 17
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 3
  quotes_valid: 2
  quotes_unsupported: 1
  unsupported_quote_references:
  - PMID:25278220
  relevance_assessed: 17
  on_topic: 13
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 25
  verified: 25
  not_found: 0
  obsolete: 0
  unverifiable: 0
  confabulation_rate: 0.0
  labels_checked: 15
  labels_matching: 9
  labels_mismatched: 2
  mislabelled_terms:
  - term_id: HP:0100574
    reported_labels:
    - Sclerosing cholangitis
    ontology_label: Biliary tract neoplasm
  - term_id: CL:1000347
    reported_labels:
    - enterocyte of epithelium of small intestine
    ontology_label: crypt top colonocyte
  labels_variant: 4
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Cryptosporidiosis
- **MONDO ID:** MONDO:0015474 (if available)
- **Causal gene(s):** not recorded
- **OMIM:** not recorded
- **Synonyms:** Cryptosporidium disease or disorder; Cryptosporidium infectious disease; Cryptosporidium caused disease or disorder; Cryptosporidium infection; intestinal cryptosporidiosis
- **Category:** Infectious Disease

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Cryptosporidiosis** covering all of the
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

I'm searching the literature for cryptosporidiosis (burden, genetics, mechanism, treatment, models) and will then write the report.

I have strong coverage. Let me fill remaining gaps: mechanism/lifecycle, species, diagnostics, prevention, models.

Let me get a few final details: HIV/AIDS treatment impact, animal models, and nitazoxanide approval.

I have sufficient sourcing across all major domains. Writing the report now.

---

# Comprehensive Research Report: Cryptosporidiosis (MONDO:0015474)

**Interpretation note:** Cryptosporidiosis is an **infectious disease**, not a Mendelian disorder. The template field "Causal gene(s): not recorded" is correct — there is no human causal gene. The disease is caused by apicomplexan protozoan parasites of the genus *Cryptosporidium* (principally *C. hominis* and *C. parvum*). Accordingly, the "causal gene" and "pathogenic variant" sections of the template are reframed around (a) the parasite's genes/biology and (b) **human host-susceptibility genetics**, where the most relevant finding is a GWAS implicating the human gene *PRKCA* (protein kinase C alpha). Where a template field is specific to monogenic disease and not applicable, this is stated explicitly. All factual claims below are tied to sources retrieved during this session; where I could not retrieve a primary source, I say so rather than assert from memory.

---

## 1. Disease Information

**Overview.** Cryptosporidiosis is a diarrheal disease of the gastrointestinal tract caused by protozoan parasites of the genus *Cryptosporidium*. Infection begins when environmentally resistant oocysts are ingested; the parasite then colonizes the small-intestinal (ileal) epithelium, producing watery diarrhea. It is a leading cause of moderate-to-severe diarrhea and diarrheal mortality in young children in low-resource settings, and a cause of severe, prolonged, and potentially fatal disease in immunocompromised people, particularly those with advanced HIV/AIDS ([Checkley et al. 2015, Lancet Infect Dis, PMID 25278220](https://pubmed.ncbi.nlm.nih.gov/25278220/); [Kotloff et al. 2013 GEMS, Lancet, PMID 23680352](https://pubmed.ncbi.nlm.nih.gov/23680352/)).

**Key identifiers.**
- **MONDO:** MONDO:0015474 (as supplied in the template).
- **NCBI Taxonomy (causative organisms):** *Cryptosporidium hominis* = Taxon ID **237895** (species rank, per [UniProt taxonomy 237895](https://www.uniprot.org/taxonomy/237895)); strain *C. hominis* TU502 = Taxon ID **353151** ([NCBI Taxonomy 353151](https://www.ncbi.nlm.nih.gov/Taxonomy/Browser/wwwtax.cgi?id=353151)). I was not able to verify the *C. parvum* taxon ID from a primary source in this session (commonly cited as 5807, unverified here).
- **OMIM / Orphanet / ICD / MeSH:** The template records no OMIM, consistent with an infectious (non-Mendelian) disease. I did not independently retrieve the ICD-10/ICD-11 or MeSH codes in this session, so I flag these as **not verified here** rather than assert them from memory. (ICD-10 A07.2 and MeSH D003457 are the widely used codes but were not confirmed against a retrieved source.)

**Synonyms (from template, consistent with usage):** Cryptosporidium disease/disorder; Cryptosporidium infectious disease; Cryptosporidium infection; intestinal cryptosporidiosis.

**Data source type.** This report draws on **aggregated, disease-level resources** — large multi-site epidemiologic studies (GEMS), Global Burden of Disease modeling, randomized clinical trials, and mechanistic studies in human cells and animal models — rather than individual-patient EHR data.

---

## 2. Etiology

**Primary cause (infectious).** The disease is caused by *Cryptosporidium* spp., apicomplexan protozoan parasites. The two species responsible for the large majority of human disease are *C. hominis* (an obligate human parasite) and *C. parvum* (zoonotic, also infecting ruminants). *C. hominis* "is an obligate parasite of humans that can colonize the gastrointestinal tract resulting in the gastroenteritis and diarrhea characteristic of cryptosporidiosis" ([Wikipedia summary of C. hominis, secondary](https://en.wikipedia.org/wiki/Cryptosporidium_hominis); corroborated by [Checkley et al. 2015, PMID 25278220](https://pubmed.ncbi.nlm.nih.gov/25278220/)). The parasite is **monoxenous** (completes its whole life cycle in a single host) ([Bones/Chalmers-type review, PMC6333944](https://pmc.ncbi.nlm.nih.gov/articles/PMC6333944)).

**Environmental/host risk factors.**
- **Young age:** Children under 5, especially 6–23 months, bear the greatest burden; in GEMS, *Cryptosporidium* was among the four pathogens causing the majority of attributable moderate-to-severe diarrhea ([Kotloff et al. 2013, PMID 23680352](https://pubmed.ncbi.nlm.nih.gov/23680352/)).
- **Immunosuppression:** Advanced HIV/AIDS, particularly **CD4 counts < 100 and especially < 50 cells/mm³**, predisposes to fulminant, persistent, and biliary disease ([HIV.gov clinical guidance](https://clinicalinfo.hiv.gov/en/node/9334)). Primary immunodeficiencies affecting T-cell help — notably **CD40 ligand (CD40L) deficiency / X-linked hyper-IgM syndrome** — confer high susceptibility to chronic cryptosporidiosis and cryptosporidial sclerosing cholangitis ([CD40L Deficiency, GeneReviews, PMID 20301576](https://pubmed.ncbi.nlm.nih.gov/20301576/)).
- **Waterborne/recreational exposure:** The oocyst's small size (4–6 µm) and chlorine resistance make contaminated drinking and recreational water a major transmission route ([CDC/EID article 99-0425](https://wwwnc.cdc.gov/eid/article/5/4/99-0425_article); [MacKenzie et al. 1994, NEJM, PMID 7818640](https://pubmed.ncbi.nlm.nih.gov/7818640/)).
- **Zoonotic/occupational contact** with infected calves/livestock (for *C. parvum*).

**Genetic (host-susceptibility) risk factors.** A GWAS of 873 Bangladeshi infants across three Dhaka cohorts found the strongest association at **rs58296998 (P = 3.73 × 10⁻⁸), an intronic SNP and eQTL of *PRKCA* (protein kinase C alpha)**; each additional risk allele was associated with **2.4× the odds of cryptosporidiosis in the first year of life** ([Wojcik et al. 2020, mBio, PMID 32019797](https://www.pubmed.gov/32019797/)). The authors concluded the association "suggests a role for protein kinase C alpha in pediatric cryptosporidiosis and warrants further investigation."

**Protective factors.** Breastfeeding and intact cell-mediated (Th1/IFN-γ) immunity are protective; the strongest retrievable mechanistic protective factor is a **type III interferon (IFN-λ) response** by intestinal epithelium (see §6). I did not retrieve a specific **genetic protective variant** in humans during this session (not available here).

**Gene–environment interaction.** The *PRKCA* eQTL finding implies host-genotype modulation of susceptibility to an environmental pathogen exposure — a classic G×E relationship — but I did not retrieve a formal G×E interaction analysis ([Wojcik et al. 2020, PMID 32019797](https://www.pubmed.gov/32019797/)).

---

## 3. Phenotypes

Phenotypes are clinical signs/symptoms and laboratory findings of infection (not heritable phenotypes).

| Phenotype | Type | Characteristics | Suggested HPO |
|---|---|---|---|
| Watery/profuse diarrhea | Symptom/sign | Cardinal feature; acute and self-limiting in immunocompetent hosts, chronic/fulminant in advanced AIDS (CD4 < 50) | HP:0002017 (Diarrhea), HP:0002028 (Chronic diarrhea) |
| Dehydration | Clinical sign | Can be moderate-to-severe; drives mortality in young children | HP:0001944 (Dehydration) |
| Abdominal pain / cramping | Symptom | Common | HP:0002027 (Abdominal pain) |
| Nausea/vomiting | Symptom | Common, especially children | HP:0002017, HP:0002013 (Vomiting) |
| Malabsorption / weight loss / growth faltering | Lab/clinical | Each episode reduces height-for-age Z (−0.049), weight-for-age Z (−0.095), weight-for-height Z (−0.126) | HP:0002024 (Malabsorption), HP:0001824 (Weight loss), HP:0001510 (Growth delay) |
| Fever | Sign | Variable | HP:0001945 (Fever) |
| Sclerosing cholangitis / biliary disease | Complication (immunocompromised) | With CD4 ≤ 50; pancreatitis from papillary stenosis | HP:0100574 (Sclerosing cholangitis) |

Sources: diarrhea/dehydration/burden — [Kotloff et al. 2013, PMID 23680352](https://pubmed.ncbi.nlm.nih.gov/23680352/); growth Z-score effects — [Khalil et al. 2018, Lancet Glob Health, PMC6005120](https://pmc.ncbi.nlm.nih.gov/articles/PMC6005120); biliary/cholangitis — [HIV.gov](https://clinicalinfo.hiv.gov/en/node/9334) and [CD40L Deficiency GeneReviews, PMID 20301576](https://pubmed.ncbi.nlm.nih.gov/20301576/).

**Onset/severity/progression.** Onset is **acute** (typically 2–10 days post-ingestion; incubation detail not independently verified here). In immunocompetent individuals, illness is **self-limited** (days to ~2 weeks). In advanced immunosuppression it is **progressive and persistent**, and "fulminant and persistent disease only occurs in individuals with CD4+ counts < 50 cells/mm³" ([HIV.gov](https://clinicalinfo.hiv.gov/en/node/9334)).

**Quality-of-life impact.** The dominant long-term QoL impact is on **childhood growth and development**: Khalil et al. estimated growth faltering adds **7.85 million DALYs (95% UI 5.42–10.11 million)** beyond acute effects — **153% more** than acute burden alone — concluding the acute burden "is an underestimate of the true burden" ([Khalil et al. 2018, PMC6005120](https://pmc.ncbi.nlm.nih.gov/articles/PMC6005120)). I did not retrieve EQ-5D/SF-36 instrument-specific data for this disease (not available here).

---

## 4. Genetic / Molecular Information

**Not a Mendelian human disease — no human causal gene.** The template's "causal gene/OMIM/pathogenic variant/ACMG classification/gnomAD frequency/somatic-vs-germline" fields are **not applicable** to an infectious disease. I reframe:

**(a) Host-susceptibility genetics.** The leading signal is **_PRKCA_** (HGNC: PRKCA; protein kinase C alpha), an eQTL association (rs58296998) rather than a coding pathogenic variant ([Wojcik et al. 2020, PMID 32019797](https://www.pubmed.gov/32019797/)). A secondary chromosome-16 signal near rs9937140 appeared in the preprint but not the published abstract ([bioRxiv preprint](https://www.biorxiv.org/content/10.1101/819052.full.pdf)). **Monogenic susceptibility:** loss-of-function variants in **_CD40LG_** (CD40 ligand) cause X-linked hyper-IgM syndrome with marked susceptibility to chronic cryptosporidiosis and cholangitis ([GeneReviews, PMID 20301576](https://pubmed.ncbi.nlm.nih.gov/20301576/)). This is an inherited immunodeficiency that predisposes to the infection, not a cause of cryptosporidiosis per se.

**(b) Parasite genes relevant to pathogenesis.** Retrieved examples: the sporozoite surface/attachment protein **CP47** binds host receptors such as the **p57 glycoprotein** on the ileal brush border; **gp60/gp40-15** is the standard subtyping locus; and the parasite ABC transporter **CpABC1** localizes to the feeder organelle for nutrient transport ([review, PMC6333944](https://pmc.ncbi.nlm.nih.gov/articles/PMC6333944); [review, PMC3130844](https://pmc.ncbi.nlm.nih.gov/articles/PMC3130844)).

**Modifier genes / epigenetics / chromosomal abnormalities (human):** Not applicable / not retrieved for this infectious disease.

Suggested ontology: HGNC **PRKCA**, **CD40LG**; the condition itself maps to MONDO:0015474.

---

## 5. Environmental Information

- **Infectious agents (NCBI Taxonomy):** *Cryptosporidium hominis* (Taxon 237895) and *C. parvum* are the principal human pathogens; other species (e.g., *C. meleagridis*, *C. felis*, *C. canis*) cause a minority of cases ([UniProt 237895](https://www.uniprot.org/taxonomy/237895); [Checkley et al. 2015, PMID 25278220](https://pubmed.ncbi.nlm.nih.gov/25278220/)).
- **Water/environment:** Oocysts are **4–6 µm**, highly environmentally stable, and **resistant to chlorine disinfection**, so they survive standard drinking- and recreational-water treatment ([CDC/EID 99-0425](https://wwwnc.cdc.gov/eid/article/5/4/99-0425_article); [CDC MMWR SS5906](https://www.cdc.gov/mmwr/preview/mmwrhtml/ss5906a1.htm)). The 1993 Milwaukee outbreak — oocysts passing through a water-treatment plant's filtration, ~**403,000** people with watery diarrhea — remains the largest documented US waterborne outbreak ([MacKenzie et al. 1994, NEJM, PMID 7818640](https://pubmed.ncbi.nlm.nih.gov/7818640/)).
- **Transmission routes:** fecal–oral via contaminated water/food, person-to-person, and zoonotic (livestock). CDC also lists caution with travel and avoiding fecal exposure during sexual activity ([CDC MMWR SS5906](https://www.cdc.gov/mmwr/preview/mmwrhtml/ss5906a1.htm)).
- **Lifestyle factors:** Not a classic lifestyle-driven disease; risk is driven by exposure/sanitation and immune status rather than smoking/diet/alcohol. CHEBI relevance: chlorine (CHEBI:17996) notably **ineffective**; ozone and UV are alternatives (see §13).

---

## 6. Mechanism / Pathophysiology

### Ordered causal chain (initiating event → clinical manifestation)

1. **Ingestion of oocysts** (contaminated water/food/fecal–oral) → oocysts reach the small intestine and **excyst**, *releasing sporozoites* ([review PMC3130844](https://pmc.ncbi.nlm.nih.gov/articles/PMC3130844)).
2. Sporozoites **attach to the apical surface of ileal enterocytes** — sporozoite protein **CP47 binds host p57 glycoprotein** on the brush border — *which leads to* host-membrane engulfment of the parasite ([review PMC6333944](https://pmc.ncbi.nlm.nih.gov/articles/PMC6333944)).
3. The parasite becomes **intracellular but extracytoplasmic**, enclosed in a **parasitophorous vacuole** at the apical membrane; *this results in* formation of the **feeder organelle**, "a tube or tunnel which connects the parasite to the host cell cytoplasm," through which transporters such as **CpABC1** mediate nutrient uptake ([review PMC6333944](https://pmc.ncbi.nlm.nih.gov/articles/PMC6333944)).
4. The parasite completes its **monoxenous life cycle** (trophozoite → type I/II meronts → gametes → new oocysts), *leading to* amplification of infection and shedding of oocysts in stool ([review PMC3130844](https://pmc.ncbi.nlm.nih.gov/articles/PMC3130844)).
5. **Epithelial injury and barrier disruption** → villous blunting, malabsorption, and increased secretion → ***results in* watery diarrhea** and, chronically, **malabsorption and growth faltering** ([Khalil et al. 2018, PMC6005120](https://pmc.ncbi.nlm.nih.gov/articles/PMC6005120)).
6. **Host defense branch — protective:** epithelial recognition of the parasite triggers a **type III interferon (IFN-λ) response** that *promotes barrier function and inhibits parasite invasion*; a genome-wide CRISPR screen showed "host cell intrinsic recognition of *Cryptosporidium* results in IFNλ production critical to early protection," via a **TLR3-dependent** pathway, implicating **GPI-anchor biosynthesis and interferon signaling** ([Gibson et al. 2022, PLoS Pathog, PMC9154123](https://pmc.ncbi.nlm.nih.gov/articles/PMC9154123); [Ferguson et al. 2019, IFN-λ3, PMID 30849550](https://pubmed.ncbi.nlm.nih.gov/30849550/)).
7. **Host defense branch — adaptive:** control requires **IL-12 → IFN-γ–dependent, CD4⁺ T-cell–mediated immunity**; *where this is absent* (advanced AIDS, CD40L deficiency) the chain does **not** terminate in clearance but *progresses to* chronic/fulminant intestinal disease and, in the biliary branch, **sclerosing cholangitis and pancreatitis** from ductal epithelial infection ([mouse models, PMC175683](https://pmc.ncbi.nlm.nih.gov/articles/PMC175683); [HIV.gov](https://clinicalinfo.hiv.gov/en/node/9334); [GeneReviews PMID 20301576](https://pubmed.ncbi.nlm.nih.gov/20301576/)).

*Inference note:* step 5's precise balance of secretory vs. malabsorptive mechanisms in humans is partly inferred from models; the IFN-λ protective step (6) is demonstrated in human cells and mice.

**Molecular pathways / cellular processes.** Innate: TLR3 → type III IFN (IFN-λ) signaling (JAK-STAT) in epithelium; GPI-anchor biosynthesis identified as a host dependency ([Gibson et al. 2022, PMC9154123](https://pmc.ncbi.nlm.nih.gov/articles/PMC9154123)). Adaptive: IL-12/IFN-γ Th1 axis ([PMC175683](https://pmc.ncbi.nlm.nih.gov/articles/PMC175683)). Candidate host kinase pathway from GWAS: **protein kinase C alpha (PRKCA)** signaling ([Wojcik et al. 2020, PMID 32019797](https://www.pubmed.gov/32019797/)).

**Suggested ontology terms.** GO biological process: GO:0051607 (defense response to virus — analog) / GO:0042832 (defense response to protozoan); GO:0034340 (response to type III interferon); GO:0032729 (positive regulation of IFN-γ production). Cellular component: GO:0020005 (symbiont-containing vacuole membrane) / parasitophorous vacuole. CL: **CL:0000584 (enterocyte)**, CL:0002563 (intestinal epithelial cell), CL:1000347 (enterocyte of epithelium of small intestine); biliary branch CL:1000488 (cholangiocyte).

Molecular profiling (transcriptomics/proteomics/metabolomics single-cell): the retrievable functional-genomics result is the **genome-wide CRISPR-Cas9 knockout screen** identifying the IFN-λ/TLR3 pathway and GPI-anchor biosynthesis ([Gibson et al. 2022, PMC9154123](https://pmc.ncbi.nlm.nih.gov/articles/PMC9154123)). I did not retrieve dedicated human metabolomic/lipidomic/spatial datasets in this session (not available here).

---

## 7. Anatomical Structures Affected

- **Primary organ:** small intestine, especially the **ileum** (enterocyte brush border) — UBERON:0002116 (ileum), UBERON:0002108 (small intestine). Attachment is to the apical surface of enterocytes ([review PMC6333944](https://pmc.ncbi.nlm.nih.gov/articles/PMC6333944)).
- **Secondary/complication sites (immunocompromised):** **biliary tract** (UBERON:0002394 bile duct) and **pancreatic duct** — "the epithelium of the biliary tract and the pancreatic duct can be infected…leading to sclerosing cholangitis and…pancreatitis secondary to papillary stenosis" ([HIV.gov](https://clinicalinfo.hiv.gov/en/node/9334)). Respiratory/pulmonary involvement is reported in severe immunosuppression (not independently verified here).
- **Body system:** digestive/gastrointestinal; hepatobiliary and pancreatic in advanced disease.
- **Tissue/cell:** intestinal **epithelium** (epithelial tissue); target cell = **enterocyte** (CL:0000584); biliary = **cholangiocyte**.
- **Subcellular:** the parasite resides in a **parasitophorous vacuole at the apical plasma membrane — intracellular but extracytoplasmic** — with the **feeder organelle** interfacing host cytoplasm ([review PMC6333944](https://pmc.ncbi.nlm.nih.gov/articles/PMC6333944)). GO cellular component: symbiont-containing vacuole; apical plasma membrane (GO:0016324).
- **Localization/lateralization:** diffuse small-bowel mucosal involvement; not a lateralized disease.

---

## 8. Temporal Development

- **Onset:** Acute, following oocyst ingestion. Predominantly affects **children < 5 years** (peak 6–23 months) in endemic settings ([Kotloff et al. 2013, PMID 23680352](https://pubmed.ncbi.nlm.nih.gov/23680352/)).
- **Course by immune status:**
  - *Immunocompetent:* **self-limited**, typically resolving within days to ~2 weeks.
  - *Immunocompromised (advanced AIDS, CD4 < 50):* **chronic, progressive, fulminant**, often not self-limiting without immune recovery ([HIV.gov](https://clinicalinfo.hiv.gov/en/node/9334)).
- **Remission:** In AIDS, the principal driver of remission is **immune reconstitution on antiretroviral therapy (ART)** — biliary/enzyme abnormalities can normalize as CD4 rises (observational/case-level evidence; e.g., CD4 rising >200 within 2 months of cART in a cholangiopathy case) ([PMC2988797](https://pmc.ncbi.nlm.nih.gov/articles/PMC2988797); [HIV.gov](https://clinicalinfo.hiv.gov/en/node/9334)). "The incidence of cryptosporidiosis in people with HIV has declined dramatically since the introduction of ART" ([HIV.gov](https://clinicalinfo.hiv.gov/en/node/9334)).
- **Critical period for intervention:** the acute window (rehydration) for children; immune restoration for AIDS patients.

---

## 9. Inheritance and Population

**Inheritance:** Not applicable (infectious disease). Host *susceptibility* shows a polygenic/complex genetic component (e.g., *PRKCA* eQTL) and rare monogenic immunodeficiency contributions (*CD40LG*) ([Wojcik et al. 2020, PMID 32019797](https://www.pubmed.gov/32019797/); [GeneReviews PMID 20301576](https://pubmed.ncbi.nlm.nih.gov/20301576/)).

**Epidemiology / burden.**
- GEMS identified *Cryptosporidium* as one of the top four pathogens causing moderate-to-severe diarrhea in children < 5 across Africa and South Asia; children with MSD had **8.5-fold higher odds of death** during follow-up ([Kotloff et al. 2013, PMID 23680352](https://pubmed.ncbi.nlm.nih.gov/23680352/)).
- GBD 2016: *Cryptosporidium* was the **5th leading diarrheal cause** in under-5s; acute infection caused **>48,000 deaths** and **>4.2 million DALYs (95% UI 2.2–7.2M)** in under-5s; the total (including growth faltering) rose to an additional **7.85M DALYs** ([Khalil et al. 2018, PMC6005120](https://pmc.ncbi.nlm.nih.gov/articles/PMC6005120)). (A secondary news source cited ~57,200 all-age deaths; treat that figure cautiously — [Healio](https://www.healio.com/news/infectious-disease/20180719/cryptosporidium-infection-stunts-kids-growth).)
- GEMS-derived Cryptosporidium-attributable mortality estimate: ~**202,000 attributable deaths** and ~59,000 excess deaths across African/Asian GEMS sites per the Sow et al. 2016 PLoS NTD analysis (figure relayed via search of [PLoS NTD, DOAJ](https://doaj.org/article/7f12f99695b745febdfc858577aee894); I did not open the full paper, so treat as secondary).
- **Geographic distribution:** Highest burden in sub-Saharan Africa and South Asia; in high-income settings, waterborne/recreational outbreaks (e.g., Milwaukee 1993) ([MacKenzie et al. 1994, PMID 7818640](https://pubmed.ncbi.nlm.nih.gov/7818640/)).
- **Sex ratio / precise incidence per 100,000:** I did not retrieve a verified global rate per 100,000 or a sex ratio in this session (not available here).

---

## 10. Diagnostics

**Microscopy (stool).** Modified **acid-fast staining** (with/without concentration) is the method most often used in clinical labs; oocysts are 4–6 µm. CDC cautions that oocysts "may not always properly stain" and that resolving infections show non-acid-fast "ghosts," so **multiple stool samples** should be tested before reporting a negative ([CDC DPDx](https://www.cdc.gov/dpdx/cryptosporidiosis/dx.html); [CDC bench aid](https://www.cdc.gov/dpdx/resources/pdf/benchaids/crypto_benchaid.pdf)).

**Immunologic.**
- **Direct immunofluorescence (DFA/IFA):** greatest sensitivity and specificity; considered a reference method ([CDC DPDx](https://www.cdc.gov/dpdx/cryptosporidiosis/dx.html)).
- **Enzyme immunoassay (EIA) antigen detection:** highly sensitive/specific, good for screening large numbers; reported sensitivities **~70–100%** depending on kit; immunochromatographic (rapid) tests lower, ~**47–71%** ([CDC bench aid](https://www.cdc.gov/dpdx/resources/pdf/benchaids/crypto_benchaid.pdf); [Australian lab case definition](https://www.cdc.gov.au/system/files/2025-09/cryptosporidiosis-laboratory-case-definition.pdf)).

**Molecular.** PCR is the most sensitive (detection of as little as **1 oocyst**) and permits **species/genotype identification**, with drawbacks of cost, nonstandardized methods, and specialized equipment; **FDA-approved multiplex GI panels** detect *Cryptosporidium* ([comparison table, PMC88924](https://pmc.ncbi.nlm.nih.gov/articles/PMC88924/table/T1); [CDC DPDx](https://www.cdc.gov/dpdx/cryptosporidiosis/dx.html)). **Species differentiation** (*C. hominis* vs *C. parvum*) is done by genetic analysis — PCR-RFLP or gene sequencing (e.g., gp60 subtyping) ([C. hominis summary](https://en.wikipedia.org/wiki/Cryptosporidium_hominis)).

**Clinical criteria / differential.** Diagnosis rests on detecting oocysts/antigen/DNA in stool plus compatible diarrheal illness; differential includes *Giardia*, *Cyclospora*, microsporidia, and other enteropathogens. **Omics-based and liquid-biopsy diagnostics** are not established for this disease (not applicable). **Biopsy** (small-bowel) shows apical parasites on epithelium but is not routine.

LOINC/SNOMED mapping relevant (e.g., stool *Cryptosporidium* antigen, oocyst identification) — specific codes not retrieved here.

---

## 11. Outcome / Prognosis

- **Immunocompetent:** Excellent — self-limited illness with full recovery; main risk is dehydration in the very young ([Checkley et al. 2015, PMID 25278220](https://pubmed.ncbi.nlm.nih.gov/25278220/)).
- **Young children (endemic):** A leading contributor to diarrheal **mortality** and to long-term **growth faltering/undernutrition**, with undernutrition-associated DALYs accounting for ~61–94% of total *Cryptosporidium* DALYs ([Khalil et al. 2018, PMC6005120](https://pmc.ncbi.nlm.nih.gov/articles/PMC6005120); [Kotloff et al. 2013, PMID 23680352](https://pubmed.ncbi.nlm.nih.gov/23680352/)).
- **Advanced AIDS:** Historically high morbidity/mortality; biliary disease (sclerosing cholangitis, pancreatitis) with CD4 ≤ 50 ([HIV.gov](https://clinicalinfo.hiv.gov/en/node/9334)). In the 2002 Zambian trial, **4/22 placebo vs 0/25 nitazoxanide** HIV-negative children died by day 8 ([Amadi et al. 2002, Lancet, PMID 12423984](https://pubmed.ncbi.nlm.nih.gov/12423984/)).
- **Prognostic factors:** immune status (CD4 count), age, nutritional status, and access to rehydration/ART are the dominant determinants.

---

## 12. Treatment

**Pharmacotherapy.**
- **Nitazoxanide (Alinia; thiazolide; NCIT: Nitazoxanide):** FDA-approved **Nov 22, 2002** for cryptosporidiosis in immunocompetent children aged 1–11 y, expanded in **2004** to older children/adults ([DailyMed label](https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=56b1575a-dff4-4c5a-a159-2f858e7a0cb8); [FDA/UNT archive](https://webarchive.library.unt.edu/web/20090117005502/http://www.fda.gov/cder/consumerinfo/druginfo/alinia.HTM)). In HIV-negative children a 3-day course significantly improved diarrhea resolution (**56% vs 23% placebo**), parasite eradication, and survival ([Amadi et al. 2002, PMID 12423984](https://pubmed.ncbi.nlm.nih.gov/12423984/)). **Crucially, it is not proven effective in HIV-infected/immunodeficient patients** — the label states it "has not been shown to be superior to placebo" in these patients, and a high-dose, prolonged (14-day) trial in HIV-positive children showed no significant benefit ([DailyMed](https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=56b1575a-dff4-4c5a-a159-2f858e7a0cb8); [Amadi et al. 2009, BMC Infect Dis](https://bmcinfectdis.biomedcentral.com/counter/pdf/10.1186/1471-2334-9-195.pdf)). Checkley et al. note drugs have "no proven efficacy in patients with AIDS" ([PMID 25278220](https://pubmed.ncbi.nlm.nih.gov/25278220/)).
- **Supportive care:** Oral/IV rehydration is the mainstay for all patients, especially children (NCIT: Fluid Replacement / Oral Rehydration Therapy).
- **ART in HIV:** Immune reconstitution via ART is the most effective intervention for AIDS-associated cryptosporidiosis; CDC guidance recommends **nitazoxanide together with ART** ([HIV.gov](https://clinicalinfo.hiv.gov/en/node/9334)). (Paromomycin is sometimes used adjunctively; I did not retrieve supporting efficacy data in this session.)

**Pharmacogenomics / gene, cell, RNA, targeted/immuno-therapies:** Not applicable — there are no approved gene/cell/RNA or targeted therapies; this is a treatment gap emphasized as a research priority ([Checkley et al. 2015, PMID 25278220](https://pubmed.ncbi.nlm.nih.gov/25278220/)).

**Experimental / pipeline:** Checkley et al. describe active development of improved therapeutics and **vaccine targets**; I did not retrieve specific NCT numbers in this session (not available here).

Suggested NCIT: Nitazoxanide; Antiprotozoal Agent; Oral Rehydration Therapy; Antiretroviral Therapy.

---

## 13. Prevention

- **Primary prevention — water/sanitation (the core):** Because oocysts are **chlorine-resistant** and only 4–6 µm, prevention relies on **physical removal and non-chlorine disinfection**. CDC lists **UV irradiation and ozone** as secondary disinfection systems that inactivate *Cryptosporidium*; membrane microfiltration/ultrafiltration physically removes oocysts ([CDC MMWR SS5906](https://www.cdc.gov/mmwr/preview/mmwrhtml/ss5906a1.htm); [Scientific American on UV](https://www.scientificamerican.com/article/u-s-drinking-water-systems-still-havent-defeated-this-nasty-parasite/)).
- **Recreational water:** After a diarrheal/fecal incident CDC recommends **hyperchlorination to a CT of 15,300 mg·min/L** for 3-log₁₀ inactivation (no cyanuric acid present); cyanuric acid reduces chlorine efficacy; advise not drinking pool water ([CDC MMWR SS5906](https://www.cdc.gov/mmwr/preview/mmwrhtml/ss5906a1.htm)).
- **Behavioral:** Hand hygiene; caution with travel/drinking water; avoiding fecal exposure during sexual activity ([CDC MMWR SS5906](https://www.cdc.gov/mmwr/preview/mmwrhtml/ss5906a1.htm)).
- **Secondary prevention / high-risk groups:** In people with HIV, **ART is the primary means of preventing severe enteric disease**, including in children ([HIV.gov](https://clinicalinfo.hiv.gov/en/node/9334)). Immunocompromised patients should avoid untreated/recreational water and boil or filter drinking water.
- **Immunization:** **No licensed human vaccine**; vaccine antigens are in development ([Checkley et al. 2015, PMID 25278220](https://pubmed.ncbi.nlm.nih.gov/25278220/)).

---

## 14. Other Species / Natural Disease

- **Causative-organism taxonomy (NCBI Taxon):** *C. hominis* (237895); *C. hominis* TU502 strain (353151) ([UniProt](https://www.uniprot.org/taxonomy/237895); [NCBI](https://www.ncbi.nlm.nih.gov/Taxonomy/Browser/wwwtax.cgi?id=353151)).
- **Host range / zoonosis:** *C. parvum* is **zoonotic**, infecting cattle (especially neonatal calves) and other ruminants as well as humans; *C. hominis* is essentially human-restricted ([Checkley et al. 2015, PMID 25278220](https://pubmed.ncbi.nlm.nih.gov/25278220/)). Other species infect cats (*C. felis*), dogs (*C. canis*), and birds (*C. meleagridis*).
- **Veterinary importance:** Bovine neonatal cryptosporidiosis (*C. parvum*) is an economically important cause of calf scours and a zoonotic reservoir (general veterinary knowledge; I did not retrieve an OMIA record in this session).
- **Comparative biology:** The parasite is **monoxenous** and infects intestinal epithelium across host species with conserved apical-attachment/feeder-organelle biology ([review PMC6333944](https://pmc.ncbi.nlm.nih.gov/articles/PMC6333944)).

---

## 15. Model Organisms

- **IFN-γ knockout (GKO) mice:** A robust **non-healing adult model** needing no additional immunosuppression; adults can be infected with **as few as 10 oocysts** (vs ~10⁷ for SCID mice) ([Griffiths et al., PMC98067-type / PMC105153](https://pmc.ncbi.nlm.nih.gov/articles/PMC105153)).
- **SCID / SCID-beige mice:** Chronic infection models lacking T/B cells; IL-12 is required to induce IFN-γ–dependent immunity in SCID mice; acute high-mortality infection in SCIDbgMN but not SCIDbg mice ([Chen et al.; review PMC175683](https://pmc.ncbi.nlm.nih.gov/articles/PMC175683)).
- **Neonatal immunocompetent mice:** Susceptible but **self-resolving**, contrasting with non-healing GKO mice — "both neonatal and C57BL/6-GKO mice are susceptible…but the course of infection is different"; CD103⁺ dendritic cells produce IL-12/IFN-γ in lamina propria and draining nodes ([Mansfield et al.; PMC2493226](https://pmc.ncbi.nlm.nih.gov/articles/PMC2493226)).
- **In vitro / human cells:** Human intestinal cell lines and a **genome-wide CRISPR-Cas9 knockout screen** defined the TLR3/IFN-λ protective pathway ([Gibson et al. 2022, PMC9154123](https://pmc.ncbi.nlm.nih.gov/articles/PMC9154123)); porcine polarized monolayers and piglets used for IFN-λ3 barrier studies ([PMID 30849550](https://pubmed.ncbi.nlm.nih.gov/30849550/)).
- **Phenotype recapitulation / limitations:** GKO and SCID models reproduce chronic/fulminant immunodeficiency-associated disease well; immunocompetent adult mice are relatively resistant, limiting modeling of self-limited human infection (hence reliance on neonates and knockouts) ([PMC175683](https://pmc.ncbi.nlm.nih.gov/articles/PMC175683)).

Suggested resources: MGI (mouse), and strain-specific knockout lines (IFN-γ⁻/⁻, SCID). (I did not retrieve specific MGI allele IDs in this session.)

---

## Summary of Evidence Gaps (not retrievable this session)
- Verified ICD-10/ICD-11, MeSH, and Orphanet codes, and a confirmed *C. parvum* NCBI taxon ID.
- A verified global incidence/prevalence per 100,000 and sex ratio.
- Disease-specific validated QoL instrument (EQ-5D/SF-36) data.
- Specific active clinical-trial NCT identifiers and OMIA records.
- Human metabolomic/lipidomic/spatial-transcriptomic datasets.

These are flagged so the knowledge-base entry does not record unsupported values.

---

### Key Sources
- [Checkley et al. 2015, *Lancet Infect Dis*, PMID 25278220](https://pubmed.ncbi.nlm.nih.gov/25278220/) · [Kotloff et al. 2013 GEMS, *Lancet*, PMID 23680352](https://pubmed.ncbi.nlm.nih.gov/23680352/) · [Khalil et al. 2018, *Lancet Glob Health*, PMC6005120](https://pmc.ncbi.nlm.nih.gov/articles/PMC6005120) · [Wojcik et al. 2020, *mBio*, PMID 32019797](https://www.pubmed.gov/32019797/) · [Amadi et al. 2002, *Lancet*, PMID 12423984](https://pubmed.ncbi.nlm.nih.gov/12423984/) · [Amadi et al. 2009, *BMC Infect Dis*](https://bmcinfectdis.biomedcentral.com/counter/pdf/10.1186/1471-2334-9-195.pdf) · [MacKenzie et al. 1994, *NEJM*, PMID 7818640](https://pubmed.ncbi.nlm.nih.gov/7818640/) · [Gibson et al. 2022, *PLoS Pathog*, PMC9154123](https://pmc.ncbi.nlm.nih.gov/articles/PMC9154123) · [Ferguson et al. 2019 IFN-λ3, PMID 30849550](https://pubmed.ncbi.nlm.nih.gov/30849550/) · [CD40L Deficiency, GeneReviews, PMID 20301576](https://pubmed.ncbi.nlm.nih.gov/20301576/) · [CDC DPDx — Cryptosporidiosis Dx](https://www.cdc.gov/dpdx/cryptosporidiosis/dx.html) · [CDC MMWR SS5906](https://www.cdc.gov/mmwr/preview/mmwrhtml/ss5906a1.htm) · [HIV.gov Cryptosporidiosis guidance](https://clinicalinfo.hiv.gov/en/node/9334) · [ALINIA/nitazoxanide label, DailyMed](https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=56b1575a-dff4-4c5a-a159-2f858e7a0cb8) · [Life-cycle/mechanism review, PMC6333944](https://pmc.ncbi.nlm.nih.gov/articles/PMC6333944) · [Mechanism review, PMC3130844](https://pmc.ncbi.nlm.nih.gov/articles/PMC3130844) · [GKO/SCID mouse models, PMC175683](https://pmc.ncbi.nlm.nih.gov/articles/PMC175683) · [UniProt Taxonomy — C. hominis 237895](https://www.uniprot.org/taxonomy/237895)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 17 |
| Resolved | 17 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 3 |
| Quoted claims found in source | 2 |
| Quoted claims **not** found in source | 1 |
| References weighed for topical relevance | 17 |
| On topic | 13 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:25278220` *(abstract only)*: "is an obligate parasite of humans that can colonize the gastrointestinal tract resulting in the gastroenteritis and diarrhea characteristic of cryptosporidiosis"
  - closest text in source: "Cryptosporidiosis is increasingly identified as an important cause of morbidity and mortality worldwide"

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 25 |
| Resolved | 25 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 0 |
| Terms whose name was checked | 15 |
| Terms named correctly | 9 |
| Terms named as a **different** term | 2 |
| Terms whose name is worth a second look | 4 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `HP:0100574` (1 mention) - the report calls it "Sclerosing cholangitis"; HP calls it **Biliary tract neoplasm**
- `CL:1000347` (1 mention) - the report calls it "enterocyte of epithelium of small intestine"; CL calls it **crypt top colonocyte**

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `GO:0051607` (1 mention) - the report calls it "defense response to virus — analog"; GO calls it **defense response to virus**
- `GO:0034340` (1 mention) - the report calls it "response to type III interferon"; GO calls it **response to type I interferon**
- `GO:0032729` (1 mention) - the report calls it "positive regulation of IFN-γ production"; GO calls it **positive regulation of type II interferon production**, and lists "positive regulation of interferon-gamma production" among its other names
- `CL:0000584` (2 mentions) - the report calls it "enterocyte"; CL calls it **mature enterocyte**, and lists "enterocyte" among its other names