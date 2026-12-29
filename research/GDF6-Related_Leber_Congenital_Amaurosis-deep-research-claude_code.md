---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-04T18:16:14.267577'
end_time: '2026-12-04T18:20:02.079875'
duration_seconds: 227.81
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: GDF6-Related Leber Congenital Amaurosis
  mondo_id: MONDO:0014145
  category: Mendelian
  causal_genes: GDF6
  omim_id: OMIM:615360
  synonyms: Leber congenital amaurosis type 17; GDF6 Leber congenital amaurosis; LCA17;
    Leber congenital amaurosis caused by mutation in GDF6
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
  web_search_requests: 10
  num_turns: 16
  total_cost_usd: 0.7667792350000001
  session_id: 6904f9d3-abcc-4d1c-bbdf-1c3f417ed53e
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 23
  retrieval_calls: 21
  assistant_text_blocks: 1
citation_count: 19
reference_validation:
  total_references: 12
  verified: 12
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 5
  quotes_valid: 4
  quotes_unsupported: 1
  unsupported_quote_references:
  - PMID:23307924
  relevance_assessed: 12
  on_topic: 8
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 4
  verified: 2
  not_found: 0
  obsolete: 0
  unverifiable: 2
  confabulation_rate: 0.0
  labels_checked: 2
  labels_matching: 0
  labels_mismatched: 2
  mislabelled_terms:
  - term_id: MONDO:0014145
    reported_labels:
    - MONDO
    ontology_label: Leber congenital amaurosis 17
  - term_id: DOID:0110217
    reported_labels:
    - Disease Ontology
    ontology_label: Leber congenital amaurosis 17
  unresolvable_prefixes:
  - ORPHA
  - OMIM
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** GDF6-Related Leber Congenital Amaurosis
- **MONDO ID:** MONDO:0014145 (if available)
- **Causal gene(s):** GDF6
- **OMIM:** OMIM:615360
- **Synonyms:** Leber congenital amaurosis type 17; GDF6 Leber congenital amaurosis; LCA17; Leber congenital amaurosis caused by mutation in GDF6
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **GDF6-Related Leber Congenital Amaurosis** covering all of the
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

# GDF6-Related Leber Congenital Amaurosis (LCA17): Research Report

**Interpretation and scope:** This report covers Leber congenital amaurosis 17 (LCA17; OMIM 615360; MONDO:0014145). The causal gene is **GDF6** (growth differentiation factor 6, a BMP-family TGF-β ligand; chromosome 8q22.1; NCBI Gene ID 392255). The literature on this entity is very thin. The gene–disease link rests almost entirely on one 2013 study, Asai-Coakwell et al., *Hum Mol Genet* 22(7):1432–42, PMID 23307924. That study reported a single compound-heterozygous LCA proband and supporting animal models. Many template sections therefore have **no disease-specific data**, and the report says so where that is the case.

**Methods and limits:**
- I searched PubMed through NCBI E-utilities (31 hits for GDF6 plus retina, eye or LCA terms) and read abstracts for the key PMIDs.
- I also read the NCBI MedGen record, and used web search results from OMIM-derived databases (PhenoDis, ClinVar, LOVD, PanelApp).
- The PhenoDis and PanelApp Australia pages could not be fetched (the proxy refused the connection). Statements attributed to them come from search-result snippets only.
- I could not reproduce the full abstract of PMID 23307924 verbatim. Only short quotes are given.
- **Ontology IDs:** I verified the disease identifiers and the gene ID (where marked). Terms marked "(ID to map)" are labels I could not retrieve here, so their HPO, GO, CL and UBERON IDs need to be checked before entry.

---

## 1. Disease Information

**Overview.** LCA17 is a form of Leber congenital amaurosis (LCA) attributed to variants in GDF6.
- LCA as a group is defined by severe vision loss in the first year of life. It sits alongside early-onset severe retinal dystrophy (EOSRD), where loss occurs between ages 1 and 5, and is "one of the most severe forms of inherited retinal disease" (MedGen C3715164, citing MedlinePlus Genetics; https://www.ncbi.nlm.nih.gov/medgen/C3715164).
- GDF6 is a TGF-β/BMP ligand involved in dorso-ventral retinal patterning. Asai-Coakwell et al. identified GDF6 variants in LCA patients. They showed that loss of Gdf6 in mice "results in photoreceptor degeneration" and that zebrafish and mouse mutants show retinal apoptosis (PMID 23307924; ZFIN ZDB-PUB-130124-9, https://zfin.org/ZDB-PUB-130124-9).

**Identifiers**

| Resource | ID | Source |
|---|---|---|
| OMIM (phenotype) | 615360 | MedGen |
| MONDO | MONDO:0014145 | MedGen / Monarch |
| UMLS CUI | C3715164 | MedGen |
| MedGen UID | 811616 | MedGen |
| Disease Ontology | DOID:0110217 | disease-ontology.org (search result) |
| LOVD disease | 03908 | https://databases.lovd.nl/shared/diseases/03908 |
| Orphanet | No LCA17-specific ORPHA code found. The parent group "Leber congenital amaurosis" is **ORPHA:65** | NIH GARD JSON (https://rarediseases.info.nih.gov/assets/singles/634.json) |
| ICD-10 | H35.5 (hereditary retinal dystrophy; parent-level LCA) | drugmap.idrblab.net (search result) |
| ICD-11 | 9B70 (parent-level, as listed) | drugmap.idrblab.net (search result) |
| MeSH | Leber Congenital Amaurosis (parent descriptor; ID not retrieved) | — |
| Gene | GDF6, NCBI Gene 392255, 8q22.1 | MedGen; MedlinePlus GTR link |

**Synonyms:** Leber congenital amaurosis 17; LCA17; GDF6-related LCA; Leber congenital amaurosis caused by mutation in GDF6.

**Data provenance:** Everything here comes from aggregated, disease-level resources (OMIM, MedGen, LOVD, PanelApp) and one or a few published patients. There are no EHR-derived or registry data.

---

## 2. Etiology

**Causal factors.** The disease is genetic: germline GDF6 variants that reduce function.
- In the founding study, 279 DNA samples from patients with LCA or juvenile RP who lacked mutations in known genes were screened.
- One female LCA proband was compound heterozygous for missense variants, and both parents were heterozygous carriers.
- Three more probands carried single heterozygous missense variants, but their unaffected parents carried the same variants (PMID 23307924; PhenoDis summary as returned by search).

**Reported variants in the compound-heterozygous proband** (OMIM-derived snippets via ClinVar and PhenoDis; full paper not read):
- **p.Ala249Glu (A249E; c.746C>A; OMIM allelic variant 601147.0001)**. This is a prodomain variant first described in Klippel-Feil syndrome (Tassabehji et al. 2008, PMID 18425797). Functional studies showed reduced reporter activity and reduced mature ligand, so it is a **hypomorphic** allele.
- **p.Asp57His (D57H; c.169G>C)**.

**Risk factors**
- **Genetic:** Biallelic hypomorphic GDF6 alleles (recessive). Heterozygous GDF6 variants show incomplete penetrance and variable expressivity across eye phenotypes (microphthalmia, coloboma) and skeletal phenotypes (Asai-Coakwell 2009, PMID 19129173: "Incomplete penetrance and phenotypic variability characterize Gdf6-attributable oculo-skeletal phenotypes").
- **Environmental:** None known.
- **Family history and consanguinity:** These are the expected risk factors for an autosomal recessive (AR) condition. No disease-specific data exist.

**Protective factors:** None identified, genetic or environmental.

**Gene–environment interactions:** None described. CTD and GxE resources hold no LCA17-specific data.

---

## 3. Phenotypes

The clinical description rests on one or a few probands, so frequencies cannot be estimated. The suggested HPO terms below are labels; IDs need to be mapped.

| Phenotype | Type | Onset | Severity / course | Frequency | Suggested HPO | Evidence |
|---|---|---|---|---|---|---|
| Severe congenital or infantile visual loss (LCA) | Symptom / sign | Congenital to infantile (<1 y) | Severe; progression not documented for LCA17 | 1/1 compound-het proband | Leber congenital amaurosis; Congenital blindness; Visual impairment (ID to map) | PMID 23307924 |
| Ultra-low vision with retained motion projection | Sign | Infancy | Severe | Listed in HPO annotation (MedGen C5139241) | Ultra-low vision with retained motion projection | MedGen |
| Retinal dystrophy / photoreceptor degeneration | Sign | Early | Presumed progressive (inferred from LCA class and mouse data) | Not quantified | Retinal dystrophy; Rod-cone dystrophy (ID to map) | PMID 23307924 |
| Abnormal ERG (reduced or extinguished) | Laboratory / functional | Infancy | — | Expected in LCA; not specifically reported here | Abnormal electroretinogram; Extinguished ERG (ID to map) | LCA class (MedGen) |
| Nystagmus; oculo-digital sign (eye poking) | Sign / behaviour | Infancy | — | LCA-class features; not documented for LCA17 | Nystagmus; Eye poking (ID to map) | MedGen notes Franceschetti oculo-digital sign as "a characteristic feature" of LCA |
| Subclinical ERG changes in heterozygous parents | Laboratory | Adult | Mild, asymptomatic | 2/2 parents (single family) | Abnormal electroretinogram (ID to map) | OMIM-derived snippet: mother with delayed rod b-wave implicit time, father with reduced b-wave amplitude |
| Possible GDF6 extraocular features (vertebral fusion, microphthalmia) | Sign | Congenital | Variable | Not assessed. The ClinVar summary notes the proband lacked imaging to detect milder skeletal disease | Cervical vertebral fusion (C2/C3); Microphthalmia (ID to map) | ClinVar RCV000054424 summary; PMID 19129173 |

**Quality-of-life impact:** No LCA17-specific QoL data exist. By analogy with LCA in general, expect profound lifelong visual disability affecting education, mobility and independence. This is inferred, not measured.

---

## 4. Genetic / Molecular Information

**Gene**
- GDF6 (HGNC symbol GDF6; HGNC numeric ID not retrieved here). Also called BMP13 (alias per PMID 17010201: "GDF6 (BMP13)").
- Location 8q22.1; NCBI Gene 392255.
- Gene MIM 601147, as inferred from allelic variant 601147.0001.

**Protein:** A secreted BMP-subfamily TGF-β ligand that signals through BMP receptors to phosphorylate Smad1/5/8. Knockdown in *Xenopus* reduced Smad1/5/8 phosphorylation (Hanel & Hensey 2006, PMID 17010201).

**Variant classes:** Missense variants, in the prodomain (A249E) and near the N-terminus (D57H).
- ClinVar germline classifications for these variants for LCA17 were not retrieved, so they should be checked.
- LOVD lists 68 public GDF6 variants across all phenotypes (https://databases.lovd.nl/shared/genes/GDF6).

**Population frequency:** gnomAD frequencies were not retrieved. The ClinVar snippet notes that A249E was seen in an unaffected father, consistent with carrier tolerance.

**Origin:** Germline. There is no somatic role in this disease. Somatic and ligand-driven BMP signalling via GDF6 in melanoma is a separate topic (PMID 29202482).

**Functional consequence:** Partial loss of function (hypomorphic) for A249E. The overall model is loss of function. There is no evidence of gain of function or dominant-negative action for the LCA alleles.

**Gene–disease validity and allelic spectrum**
- PanelApp Australia (snippet) lists LCA17 as "AR (also some AD reports)" with a Red (insufficient) rating.
- The same snippet calls the LCA17 and Klippel-Feil associations "tenuous". It says only multiple synostoses syndrome 4 (MIM 617898) is "convincing".
- Genomics England PanelApp lists GDF6 as monoallelic or biallelic.
- **Allelic disorders:** Klippel-Feil syndrome 1 (AD, 118100; PMID 18425797); isolated microphthalmia 4 (613094); microphthalmia/anophthalmia/coloboma (MAC) spectrum (PMIDs 17236135, 19129173, 21070663); multiple synostoses syndrome 4; tenuous renal-anomaly reports (PMID 32737436).

**Modifier genes:** None established. den Hollander et al. (PMID 21070663) found GDF6 substitutions in 4 of 200 (2%) microphthalmia patients, with "Parents carrying these variants are asymptomatic". They concluded that GDF6 variants "are likely to contribute" in a non-Mendelian, oligogenic way. This implies modifiers exist, but none is named.

**Epigenetics:** No data. **Chromosomal abnormalities:** No LCA17-specific data. An inversion breakpoint near GDF6 was reported in Klippel-Feil syndrome (PMID 18425797), not in LCA.

---

## 5. Environmental Information

No environmental, lifestyle or infectious factors are known. This does not apply to a monogenic germline disorder.

The one exogenous chemical of interest is experimental: the neuroprotective aminopropyl carbazole **P7C3** rescued retinal apoptosis in gdf6-deficient zebrafish "without apparent toxicity" (PMID 23307924). ChEBI ID was not retrieved.

---

## 6. Mechanism / Pathophysiology

### Causal chain

1. **Biallelic hypomorphic GDF6 missense variants (e.g., A249E/D57H)** lead to reduced production of mature GDF6 ligand and reduced signalling. This is shown in vitro for A249E: reduced reporter activity and mature ligand (OMIM-derived; PMID 18425797).
2. **Reduced GDF6 ligand** leads to reduced BMP receptor-mediated Smad1/5/8 phosphorylation in the developing eye. This is shown in *Xenopus* morphants (PMID 17010201) and as reduced retinal *smad1* expression in zebrafish *gdf6a*−/− (PMID 23847306).
3. **Loss of BMP–Smad survival signalling** leads to activation of stress kinase p38 MAPK and to Bax-dependent intrinsic apoptosis. This is p53-independent, with apoptosis peaking at 28 hpf in zebrafish: "mediated independently of p53 by intrinsic mechanisms involving Bax proteins" (PMID 23847306). Inhibiting p38 reduces this apoptosis.
4. **The mechanism then branches:**
   - **4a, developmental branch.** Retinal progenitor loss and abnormal ciliary-marginal-zone proliferation lead to microphthalmia and coloboma. This branch dominates in heterozygous or severe alleles and MAC phenotypes (PMIDs 23737474, 21070663). Blocking apoptosis does not restore eye size: "apoptosis inhibition does not rescue eye size" (PMID 23737474).
   - **4b, photoreceptor branch (relevant to LCA).** GDF6 deficiency leads to abnormal photoreceptor morphogenesis: cone outer segments are persistently small, rods transiently form enlarged outer segments, and inner segments are shortened. There is also progressive RPE overgrowth (zebrafish; PMID 32293666). In mice, Gdf6 deficiency "results in photoreceptor degeneration" (PMID 23307924).
5. **Photoreceptor dysfunction and loss** lead to a reduced or extinguished ERG and to severe early-onset visual loss, i.e. the LCA phenotype. The link from step 4b to human LCA is **inferred** from animal models plus one proband. No human histology exists.

### Detail by category
- **Pathways:** BMP/TGF-β–SMAD signalling (Smad1/5/8); p38 MAPK stress signalling; intrinsic (mitochondrial) apoptosis via Bax. RNA-seq of *gdf6a* mutant larval eyes identified candidate regulators of photoreceptor size and morphology (PMID 32293666); GEO accession not retrieved.
- **Cellular processes and suggested GO labels (IDs to map):** BMP signaling pathway; SMAD protein signal transduction; intrinsic apoptotic signaling pathway; regulation of neuron apoptotic process; photoreceptor cell outer segment organization; photoreceptor cell development; eye morphogenesis; dorsal/ventral pattern formation.
- **Protein dysfunction:** Hypomorphic ligand with reduced processing to the mature form (A249E). No structural (PDB or AlphaFold) analysis was retrieved.
- **Metabolic, immune and epigenetic involvement:** None reported.
- **Cell types and suggested CL labels (IDs to map):** retinal cone cell; retinal rod cell; retinal progenitor cell; retinal pigment epithelial cell.
- **Single-cell, spatial and CRISPR-screen data:** None specific to this disease.

---

## 7. Anatomical Structures Affected

- **Primary organ:** eye, specifically the retina. Body system: nervous system / visual system.
- **Tissue and cells:** neural retina, especially the photoreceptor layer (rods and cones), and the RPE (overgrowth in zebrafish; PMID 32293666).
- **Possible secondary or allelic involvement:** cervical vertebrae (Klippel-Feil syndrome), carpal/tarsal joints (synostoses), and globe size (microphthalmia). None has been documented in the LCA17 proband, who was not imaged for skeletal disease.
- **Subcellular level (GO CC labels, IDs to map):** extracellular space (secreted ligand); photoreceptor outer segment and inner segment (site of the morphological defect); mitochondrion (Bax-mediated apoptosis).
- **Suggested UBERON labels:** retina; photoreceptor layer of retina; retinal pigment epithelium; eye.
- **Lateralization:** bilateral (expected for LCA; not specifically described).

---

## 8. Temporal Development

- **Onset:** Congenital or infantile, within the first year, by definition of LCA (MedGen).
- **Pattern:** Insidious. The disease is present from birth or early infancy.
- **Progression:** No natural-history data exist for LCA17. Mouse data show degeneration, which suggests progressive loss. Zebrafish showed "partial recovery of cell morphology and maintenance of the photoreceptor layer" (PMID 32293666), so progression rate may vary by species.
- **Stages, remission, duration:** No stages are defined. The disease is lifelong, and no remission has been described.
- **Critical period:** In zebrafish, the apoptotic window is in early eye development (peak 28 hpf; PMID 23847306). This suggests any neuroprotective intervention would need to be early. That is inferred, not shown in humans.

---

## 9. Inheritance and Population

- **Inheritance:** Autosomal recessive, according to LOVD (https://databases.lovd.nl/shared/diseases/03908) and the founding proband. PanelApp Australia notes "some AD reports".
- **Penetrance:** Carriers are clinically unaffected but may show subclinical ERG changes (OMIM-derived snippet). Heterozygous GDF6 variants in other phenotypes show incomplete penetrance (PMID 19129173).
- **Expressivity:** Variable across the GDF6 allelic spectrum (eye, skeleton, possibly kidney).
- **Anticipation and germline mosaicism:** Not reported.
- **Founder effects, carrier frequency, geography, ethnicity:** No data.
- **Sex ratio:** Unknown. The single compound-heterozygous proband was female.
- **Prevalence:**
  - LCA17-specific prevalence is unknown; it is an ultra-rare subtype.
  - For context, LCA overall is estimated at 1–2 per 100,000 births (NORD, https://rarediseases.org/rare-diseases/leber-congenital-amaurosis/).
  - A broader 1–9/100,000 bracket is quoted for ORPHA:65 by a secondary site (unverified against Orphanet).

---

## 10. Diagnostics

- **Clinical and functional testing:**
  - Full-field ERG, expected to be severely reduced or extinguished in LCA.
  - Fundus examination, OCT and fundus autofluorescence.
  - Visual acuity and nystagmus assessment.
  - No LCA17-specific imaging signature has been described.
- **Extraocular evaluation (rationale from the allelic spectrum):**
  - Ocular biometry for microphthalmia or coloboma.
  - Cervical spine imaging for vertebral fusion. ClinVar notes this was not done in the index proband.
- **Laboratory tests and biomarkers:** None.
- **Genetic testing:**
  - Inherited retinal disease or LCA multigene panels, or exome/genome sequencing. GDF6 appears on Genomics England PanelApp (panel 307) and PanelApp Australia (panel 137) gene lists.
  - Single-gene testing is appropriate only for cascade testing.
  - Because the gene–disease validity is weak (Red/tenuous), biallelic GDF6 variants should be interpreted cautiously. Pathogenic variants in established LCA genes (e.g., GUCY2D, CEP290, RPE65, NMNAT1) should be excluded first.
  - CMA, karyotype, FISH, mtDNA testing and repeat-expansion testing are not applicable.
- **Differential diagnosis:**
  - Other genetic forms of LCA/EOSRD (more than 25 genes; GeneReviews overview, Kumaran et al., PMID 30285347).
  - Achromatopsia; congenital stationary night blindness; albinism.
  - Optic nerve hypoplasia; cortical visual impairment.
  - Syndromic ciliopathies (Joubert, Senior-Løken).
- **Screening:** No newborn screening exists. Carrier or cascade testing is possible within families.

---

## 11. Outcome / Prognosis

- **Survival:** LCA17 is not known to affect life expectancy. There are no mortality data.
- **Morbidity:** Profound, lifelong visual impairment (inferred from the LCA class).
- **Recovery:** Not expected.
- **Complications:** Possibly skeletal anomalies if extraocular GDF6 effects are present (unassessed).
- **Prognostic factors and biomarkers:** None defined. Genotype severity (hypomorphic versus null alleles) may matter, but this is speculative.
- **QoL instruments:** None applied in LCA17.

---

## 12. Treatment

- **Approved therapies:** None.
  - Voretigene neparvovec is specific to RPE65 and does not apply.
  - No pharmacotherapy or pharmacogenomic data exist.
- **Experimental (preclinical only):**
  - **P7C3** (aminopropyl carbazole, a neuroprotective small molecule) rescued retinal apoptosis in gdf6-deficient zebrafish embryos (PMID 23307924).
  - **p38 MAPK inhibition** reduced retinal apoptosis in *gdf6a*−/− zebrafish (PMID 23847306).
- **Gene therapy:** No GDF6 trials were identified, and no NCT records were found. Because GDF6 is a secreted ligand, protein or ligand supplementation is a conceivable strategy, but this is speculative.
- **Supportive and rehabilitative care (NCIT-style labels, IDs to map):**
  - Low-vision rehabilitation; orientation and mobility training; braille and educational support.
  - Genetic counselling.
  - Treatment of refractive error.
- **Treatment algorithms and personalized medicine:** None specific to LCA17.

---

## 13. Prevention

- **Primary prevention:** Genetic counselling for AR recurrence risk (25% per pregnancy for carrier couples). Prenatal or preimplantation testing is possible once both familial variants are known, but should be offered cautiously given the weak gene–disease validity.
- **Secondary prevention:** Early molecular diagnosis supports eligibility for future trials and early rehabilitation.
- **Tertiary prevention:** Surveillance for extraocular GDF6 features (spine).
- **Not applicable:** Vaccines, behavioural measures, public-health measures and prophylaxis.

---

## 14. Other Species / Natural Disease

- **Natural disease:** No naturally occurring GDF6-related retinal dystrophy was found in OMIA or the veterinary literature.
- **Orthologues:** mouse *Gdf6*; zebrafish *gdf6a* (the "out of sight" mutant; PMID 21070663); *Xenopus* gdf6. Their NCBI Gene IDs were not retrieved.
- **Conservation:** GDF6/BMP–Smad control of eye size, retinal patterning and survival is conserved across frog, fish and mouse (PMIDs 17010201, 21070663, 19129173).
- **Zoonotic potential:** None.

---

## 15. Model Organisms

| Model | Type | Key phenotype | Recapitulation and limits | PMID |
|---|---|---|---|---|
| *Gdf6*-deficient mouse | Knockout | Photoreceptor degeneration; retinal apoptosis. Gdf6+/− mice show ocular phenotypes comparable to patients | Closest to LCA. Full model details were not retrieved | 23307924; 19129173 |
| Zebrafish *gdf6a*−/− ("out of sight") | Mutant | Microphthalmia; p53-independent, Bax-dependent retinal apoptosis peaking at 28 hpf; increased p38 MAPK; reduced smad1 | Strong model for MAC and apoptosis mechanisms. Microphthalmia is not a feature of LCA17 | 21070663; 23847306; 23737474 |
| Zebrafish *gdf6a* (photoreceptor study) | Mutant | Small cone outer segments; transiently enlarged rod outer segments; short inner segments; RPE overgrowth; partial recovery; RNA-seq | Models a photoreceptor morphogenesis defect. Partial recovery differs from presumed human progression | 32293666 |
| Zebrafish gdf6 morphants | Morpholino knockdown | Ocular and vertebral anomalies | Transient; morpholino caveats | 19129173 |
| *Xenopus* GDF6 morphants | Morpholino knockdown | Small eye; disordered retinal lamination; reduced pSmad1/5/8; retinal cell death | Developmental only | 17010201 |

- **Applications:** Studying BMP–Smad survival signalling, photoreceptor morphogenesis and neuroprotective drugs (P7C3, p38 inhibitors).
- **Resources:** ZFIN (ZDB-PUB-130124-9, ZDB-PUB-200422-127, ZDB-PUB-130722-5) and MGI (OMIM:615360 disease page, https://www.informatics.jax.org/disease/OMIM:615360).
- **Gaps:** There are no iPSC-derived retinal organoid or large-animal models.

---

## Key Evidence Items

| PMID | Evidence type | Key claim (short quote) |
|---|---|---|
| 23307924 | Human genetics + mouse/zebrafish | GDF6 implicated in LCA; "deficiency of gdf6 results in photoreceptor degeneration"; P7C3 rescues retinal apoptosis |
| 23847306 | Zebrafish | Retinal apoptosis "mediated independently of p53 by intrinsic mechanisms involving Bax proteins" |
| 32293666 | Zebrafish | "GDF6 mutations were previously identified in patients with Leber congenital amaurosis"; abnormal cone and rod outer segment morphogenesis |
| 19129173 | Human + mouse/zebrafish | "seven heterozygous mutations in growth differentiation factor 6 (GDF6)"; incomplete penetrance |
| 21070663 | Human + zebrafish | "Parents carrying these variants are asymptomatic" |
| 23737474 | Zebrafish | "apoptosis inhibition does not rescue eye size" |
| 17010201 | *Xenopus* | "depletion of GDF6 (BMP13) resulted in a reduction in eye size" |
| 18425797 | Human (Klippel-Feil) | Original A249E report; recurrent p.Leu289Pro |

**Bottom line:** LCA17 is an AR, ultra-rare, weakly validated LCA subtype. It rests on one compound-heterozygous hypomorphic GDF6 proband plus convincing animal data, which link loss of GDF6/BMP–Smad signalling to Bax-mediated retinal apoptosis and abnormal photoreceptor morphogenesis. Natural history, prevalence, variant frequencies and treatments are all **unavailable**. Curators should flag the gene–disease validity as limited (PanelApp Australia: Red).

### Sources
- [PubMed 23307924 / ZFIN ZDB-PUB-130124-9](https://zfin.org/ZDB-PUB-130124-9)
- [NCBI MedGen C3715164](https://www.ncbi.nlm.nih.gov/medgen/C3715164)
- [MGI OMIM:615360](https://www.informatics.jax.org/disease/OMIM:615360)
- [LOVD disease 03908](https://databases.lovd.nl/shared/diseases/03908); [LOVD GDF6](https://databases.lovd.nl/shared/genes/GDF6)
- [ClinVar RCV000054424](https://www.ncbi.nlm.nih.gov/clinvar/RCV000054424.12)
- [PhenoDis 12103](https://iegext02.helmholtz-munich.de/phenodis/disease/show/12103) (search snippet only)
- [PanelApp Australia GDF6](https://panelapp-aus.org/panels/137/gene/GDF6/) (search snippet only); [Genomics England PanelApp GDF6](https://panelapp.genomicsengland.co.uk/panels/307/gene/GDF6)
- [Disease Ontology DOID:0110217](https://disease-ontology.org/term/DOID:0110217)
- [Nadolski 2020, PMC7401959](https://pmc.ncbi.nlm.nih.gov/articles/PMC7401959); [ZFIN Pant 2013](https://zfin.org/ZDB-PUB-130722-5)
- [PubMed 19129173](https://www.pubmed.gov/19129173/)
- [Tassabehji 2008, PMID 18425797](https://pesquisa.bvsalud.org/ses/resource/pt/mdl-18425797); [MedlinePlus GDF6](https://medlineplus.gov/genetics/gene/gdf6)
- [NIH GARD ORPHA:65](https://rarediseases.info.nih.gov/assets/singles/634.json); [NORD LCA](https://rarediseases.org/rare-diseases/leber-congenital-amaurosis/); [drugmap LCA ICD codes](https://drugmap.idrblab.net/data/disease/details/DISMGH8F)
- [PubMed E-utilities abstracts for PMIDs 17010201, 21070663, 23737474, 19129173, 23847306, 32293666](https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=17010201,21070663,23737474,19129173,23847306,32293666&rettype=abstract&retmode=text)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 12 |
| Resolved | 12 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 5 |
| Quoted claims found in source | 4 |
| Quoted claims **not** found in source | 1 |
| References weighed for topical relevance | 12 |
| On topic | 8 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:23307924` *(abstract only)*: "without apparent toxicity"
  - Text part not found as substring: 'without apparent toxicity' (note: only abstract available for PMID:23307924, full text may contain this excerpt)

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 4 |
| Resolved | 2 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 2 |
| Terms whose name was checked | 2 |
| Terms named correctly | 0 |
| Terms named as a **different** term | 2 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MONDO:0014145` (2 mentions) - the report calls it "MONDO"; MONDO calls it **Leber congenital amaurosis 17**
- `DOID:0110217` (4 mentions) - the report calls it "Disease Ontology"; DOID calls it **Leber congenital amaurosis 17**

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `ORPHA`, `OMIM`.