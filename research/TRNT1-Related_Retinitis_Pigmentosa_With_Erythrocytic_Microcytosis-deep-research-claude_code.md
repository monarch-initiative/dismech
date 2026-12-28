---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-23T04:42:06.190980'
end_time: '2026-12-23T04:50:24.857101'
duration_seconds: 498.67
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: TRNT1-Related Retinitis Pigmentosa With Erythrocytic Microcytosis
  mondo_id: MONDO:0014850
  category: Mendelian
  causal_genes: TRNT1
  omim_id: OMIM:616959
  synonyms: RPEM; retinitis pigmentosa and erythrocytic microcytosis; RPEM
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
  num_turns: 20
  total_cost_usd: 1.2909512849999998
  session_id: 5f170d83-74e4-4447-9f4a-ed6be7e7dcd8
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 136
  retrieval_calls: 134
  assistant_text_blocks: 2
citation_count: 6
reference_validation:
  total_references: 20
  verified: 20
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 4
  quotes_valid: 1
  quotes_unsupported: 3
  unsupported_quote_references:
  - PMID:29358286
  - PMID:25193871
  - PMID:42830586
  relevance_assessed: 20
  on_topic: 8
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 72
  verified: 70
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 58
  labels_matching: 56
  labels_mismatched: 1
  mislabelled_terms:
  - term_id: CL:0000057
    reported_labels:
    - fibroblast; used as the patient cell model
    ontology_label: fibroblast
  labels_variant: 1
  not_configured: 1
  not_configured_terms:
  - OMIM:616959
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** TRNT1-Related Retinitis Pigmentosa With Erythrocytic Microcytosis
- **MONDO ID:** MONDO:0014850 (if available)
- **Causal gene(s):** TRNT1
- **OMIM:** OMIM:616959
- **Synonyms:** RPEM; retinitis pigmentosa and erythrocytic microcytosis; RPEM
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **TRNT1-Related Retinitis Pigmentosa With Erythrocytic Microcytosis** covering all of the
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

Gathering the primary papers now (DeLuca 2016 is done). Next I'm fetching the TRNT1-spectrum papers, model-organism data, and ontology IDs.

# TRNT1-related retinitis pigmentosa with erythrocytic microcytosis (RPEM): disease characteristics report

**How I scoped this:** The report covers the disease identified by MONDO:0014850 (retinitis pigmentosa and erythrocytic microcytosis) and OMIM:616959. Its causal gene is **TRNT1** (HGNC:17341; NCBI Gene 51095; chromosome 3p26.2). TRNT1 encodes the CCA-adding tRNA nucleotidyltransferase. RPEM is the mild, mostly retina-limited end of the TRNT1-deficiency spectrum. The severe end is SIFD, MONDO:0014487 (congenital sideroblastic anemia-B-cell immunodeficiency-periodic fever-developmental delay syndrome). I bring in SIFD literature only where it explains RPEM, and label it as SIFD each time.

**Evidence base and gaps:** Only about 4 individuals with RPEM have been published: 3 in DeLuca et al. 2016 (PMID 26494905) and 1 in Suribhatla et al. 2026 (PMID 42830586). Much of this report therefore says "not available."
- I could not open OMIM directly (HTTP 403) or PubMed record pages (cookie wall).
- Data came from PMC full texts, Europe PMC abstracts, NCBI MedGen and EBI OLS.
- When an abstract could only be paraphrased, I say so.

---

## 1. Disease information

**Overview.** RPEM is an autosomal recessive retinal degeneration (rod-cone, retinitis pigmentosa type) together with red-cell microcytosis that causes little or no anemia. It results from biallelic **hypomorphic** (partial-function) TRNT1 variants.
- The original report concluded: *"Our findings indicate that hypomorphic TRNT1 mutations can cause a recessive disease that is almost entirely limited to the retina."* (DeLuca et al., Hum Mol Genet 2016;25(1):44–56, PMID 26494905, DOI 10.1093/hmg/ddv446; https://pmc.ncbi.nlm.nih.gov/articles/PMC4690490)
- MedGen, quoting MedlinePlus, describes TRNT1 deficiency as covering "what was first thought to be two separate disorders" (SIFD and RPEM). It states that RPEM "is recognized in early adulthood, and the microcytosis usually does not cause any health problems." (https://www.ncbi.nlm.nih.gov/medgen/934743; https://medlineplus.gov/genetics/condition/trnt1-deficiency)
- Wedatilake et al. concluded: *"TRNT1 mutations cause a spectrum of disease ranging from a childhood-onset complex disease … to an adult-onset isolated retinitis pigmentosa presentation."* (Orphanet J Rare Dis 2016, PMID 27370603, DOI 10.1186/s13023-016-0477-0; https://pmc.ncbi.nlm.nih.gov/articles/PMC4930608)

**Identifiers**

| Resource | ID | Source |
|---|---|---|
| MONDO | MONDO:0014850 (retinitis pigmentosa and erythrocytic microcytosis) | EBI OLS; MedGen |
| OMIM | 616959 | MedGen; CISMeF (https://www.cismef.org/page/detail/en/MIM_PH_616959) |
| MedGen | UID 934743; CUI C4310776 | https://www.ncbi.nlm.nih.gov/medgen/934743 |
| Orphanet | Not listed on MedGen; no RPEM-specific ORPHA code retrieved | — |
| ICD-10 / ICD-11 / MeSH | Not retrieved for this entity. No disease-specific codes found; generic RP codes would apply | — |
| Gene | TRNT1, HGNC:17341; OMIM gene 612907 | OLS; MedGen |
| Parent concept | MONDO:0019200 (retinitis pigmentosa) | OLS |

**Synonyms:** RPEM; retinitis pigmentosa and erythrocytic microcytosis; TRNT1-associated retinitis pigmentosa (Sharma et al. 2017, PMID 28390992); part of "TRNT1 deficiency" (MedlinePlus).

**Source type.** All data are individual-patient case reports aggregated by OMIM, MedGen and HPO. There are no EHR or registry data.

---

## 2. Etiology

- **Causal factor.** RPEM is monogenic. Biallelic TRNT1 variants are typically an *asymmetric* genotype: one truncating or null allele in trans with one hypomorphic allele. The DeLuca abstract states that *"affected individuals harbored asymmetric genotypes consisting of one truncating mutation and one hypomorphic mutation"* (PMID 26494905, abstract text as returned by search).
- **Genetic risk factors.** The only established risk is carrying biallelic TRNT1 variants (Section 4). No GWAS loci, susceptibility loci or modifier genes have been reported.
  - In SIFD, variable severity between affected siblings "suggests a role for other modifying genes" (Giannelou et al. 2018, PMID 29358286; quote from a summary of the full text, not verified verbatim).
- **Environmental risk factors.** None reported.
- **Protective factors.** None reported. The implied genetic "protection" is residual enzyme activity: hypomorphic alleles give RPEM rather than SIFD (see Section 6).
- **Gene–environment interactions.** None reported. CTD and GxE resources returned no RPEM-specific data.

---

## 3. Phenotypes

The frequencies below come from the 3 DeLuca patients (P1–P3; PMID 26494905) plus the Suribhatla case (PMID 42830586). The denominator is n = 3 where the Suribhatla abstract gives no detail. HPO IDs were confirmed in OLS.

| Phenotype | HPO | Type | Onset | Frequency / details | Source |
|---|---|---|---|---|---|
| Retinitis pigmentosa / rod-cone degeneration | HP:0000510 (Rod-cone dystrophy) | Sign | Childhood to adolescence | 4/4 | 26494905; 42830586 |
| Night blindness | HP:0000662 (Nyctalopia) | Symptom | P2 "since childhood"; P3 ~13 y; P1 16 y | 3/3 | 26494905 |
| Low MCV | HP:0025066 (Decreased mean corpuscular volume) | Lab | Found at diagnosis | 3/3: MCV 65.9, 66.7, 68 fl. Also in the Suribhatla case | 26494905; 42830586 |
| Microcytosis with only mild or no anemia | HP:0001935 (Microcytic anemia) | Lab | — | Hb 13.0, 13.4, 12.8 g/dl; abstract: "only mild anemia" | 26494905 |
| Anisocytosis (high RDW) | HP:0011273 (Anisocytosis) | Lab | — | 3/3: RDW 20.2%, 16.8%, 19.6% | 26494905 |
| Poikilocytosis, elliptocytes, hypochromia | HP:0004447 (Poikilocytosis); HP:0004445 (Elliptocytosis); HP:0032231 (Hypochromia) | Lab | — | P1 smear | 26494905 |
| Low serum iron / transferrin saturation | MedGen "Serum iron below reference range" (no HPO ID retrieved) | Lab | — | P1 only (iron 23 µg/dl, saturation 8%, ferritin normal at 113). P2 and P3 iron studies normal or high | 26494905 |
| Cystoid macular edema | HP:0011505 (Cystoid macular edema) | Sign | Adolescence | 2/3 in DeLuca (P2, P3; did not respond to dorzolamide). Also in the Suribhatla case | 26494905; 42830586 |
| Attenuated retinal vessels | HP:0007843 (Attenuation of retinal blood vessels) | Sign | — | 3/3 | 26494905 |
| Bone-spicule pigment | HP:0007737 (Spicular pigmentation of the retina) | Sign | — | 1/3 (scant, P1) | 26494905 |
| RPE / outer retinal atrophy | HP:0007722 (Retinal pigment epithelial atrophy); HP:0200070 (Peripheral retinal atrophy); HP:0030609 (Photoreceptor layer loss on macular OCT) | Sign / imaging | — | 3/3 on OCT; foveal preservation in P1 | 26494905 |
| Visual field loss | HP:0030529 (Ring scotoma); HP:0001133 (Constriction of peripheral visual field) | Sign | — | P1 partial ring scotoma; P2 and P3 mild generalized depression | 26494905 |
| Abnormal ERG | HP:0000512 (Abnormal electroretinogram) | Test | — | P3: "absent scotopic responses and severely diminished photopic responses OU" | 26494905 |
| Reduced visual acuity | HP:0007663 (Reduced visual acuity) | Sign | — | 2/3 (20/32–20/40). P1 was 20/20 | 26494905 |
| Myopia | HP:0000545 (Myopia); HP:0011003 (High myopia) | Sign | — | 3/3 (low in P1; high in P2 and P3) | 26494905 |
| Optic disc pallor | HP:0000543 (Optic disc pallor) | Sign | — | 2/3 (mild) | 26494905 |
| Epiretinal membrane | HP:0100014 (Epiretinal membrane) | Sign | — | 1/3 (P1, OD) | 26494905 |
| Optic disc drusen | HP:0012426 (Optic disc drusen) | Sign | — | Suribhatla case | 42830586 |
| Recurrent fever / arthritis | HP:0001954 (Recurrent fever); HP:0001369 (Arthritis) | Sign | Infancy | 1/3: P1 had juvenile arthritis from year 1, fevers >40 °C 2–3×/yr, and methotrexate at ages 4–7 | 26494905 |
| Seizures (significance uncertain) | — | Sign | 18 y | Suribhatla case: 2 unexplained tonic-clonic seizures | 42830586 |

**Absent features (important for the RPEM–SIFD boundary).** *"None of these three patients had any history or signs of developmental delay, deafness, ataxia, seizures or cardiac disease."* White cell counts were normal (PMID 26494905). The infantile arthritis and fevers in P1 hint at a mild autoinflammatory overlap with SIFD; this is my inference.

**Quality-of-life impact.** No EQ-5D, SF-36 or other QoL data exist for RPEM. The expected burden is that of RP (night blindness, progressive field loss, CME-related central vision loss). The microcytosis "usually does not cause any health problems" (MedlinePlus via MedGen).

**Inheritance HPO term:** HP:0000007 (Autosomal recessive inheritance).

---

## 4. Genetic / molecular information

**Gene.** TRNT1, HGNC:17341, NCBI Gene 51095, 3p26.2 (MedGen). It encodes the CCA-adding enzyme that matures both nuclear (cytosolic) and mitochondrial tRNAs. SIFD *"is caused by biallelic mutations in TRNT1"*, which encodes the enzyme required for maturation of nuclear and mitochondrial tRNAs (Chakraborty et al., Blood 2014;124:2867–71, PMID 25193871; paraphrased from the abstract).

**Reported RPEM genotypes**

| Patient(s) | Allele 1 | Allele 2 | Class | Source |
|---|---|---|---|---|
| P1 (male, 19 y; Iowa) | c.126_128delAGA, p.(Glu43del). In-frame; ExAC frequency 0.008% | c.1246A[6]. 1-bp deletion in a final-exon poly-A tract: "10 incorrect amino acids… truncated by 7 amino acids" | Hypomorphic in-frame deletion + C-terminal frameshift | 26494905 |
| P2, P3 (brothers) | c.1246A[8]. Frameshift: "6 incorrect amino acids… truncated by 9 amino acids"; "later found in a SIFD patient" | c.609-26T>C. Deep-intronic splice variant giving a +14 bp aberrant transcript and premature stop. Absent from 1000 Genomes, ExAC and 257 controls | C-terminal frameshift + leaky splice variant | 26494905 |
| Suribhatla case (female, 13 y; UK) | c.1252dup, p.(Ser418fs) | c.193G>C, p.(Ala65Pro) | C-terminal frameshift + N-terminal missense | 42830586 |

- **Transcript.** No RefSeq transcript was given in the text I retrieved.
- **Shared hotspot (inference).** The c.1246/c.1252 C-terminal frameshifts appear to recur at the same mononucleotide region in RPEM. The variant c.1246A>G, p.(Lys416Glu) has also been reported in a SIFD-spectrum patient (Su et al. 2026, PMID 41795040).
- **Where the variants sit.** Liwak-Muir et al. note that RPEM mutations are *"located to the extreme C-terminus or the N-terminal head-domain"* (PMID 27317422).

**Classification, frequency and origin**
- **ACMG classification / ClinVar.** I did not retrieve ClinVar records. PanelApp rates TRNT1 green (high evidence) for retinal disorders, with biallelic inheritance and OMIM 616959 listed (https://panelapp.genomicsengland.co.uk/panels/307/gene/TRNT1).
- **Population frequency.** Only ExAC 0.008% for c.126_128del is available. No gnomAD data were retrieved.
- **Origin.** All variants are germline. P1's parents each carried one variant.
- **Functional consequence.** Partial loss of function (hypomorph). Patient fibroblasts showed a 50 kDa band plus an aberrant 47 kDa band, and total TRNT1 was "significantly diminished", but *"less so than in the published cases of SIFD"* (PMID 26494905). The same pattern of less full-length protein plus a truncated product was seen in patient iPSCs and retinal organoids (Sharma et al. 2017, PMID 28390992).
- **Other families.** In the Iowa screen, one other RP proband was heterozygous for p.Lys417Thr but also homozygous for a BBS1 variant, so it was not counted as a solved case (PMID 26494905).

**Modifier genes, epigenetics, chromosomal abnormalities:** none reported.

---

## 5. Environmental information

No environmental, lifestyle or infectious causes are known; this is not applicable to a monogenic disease. In SIFD, infection-like febrile episodes are sterile and autoinflammatory, not caused by a pathogen. Giannelou et al. describe a *"severe and often fatal syndrome, linking protein homeostasis and autoinflammation"* (PMID 29358286).

---

## 6. Mechanism / pathophysiology

### Causal chain

1. **Biallelic TRNT1 variants**, one null or truncating and one hypomorphic, **lead to** reduced but detectable TRNT1 protein and activity (shown in patient fibroblasts, iPSCs and organoids; PMID 26494905, 28390992).
2. **Reduced TRNT1 activity leads to** incomplete 3′-CCA addition to tRNAs, the GO:0001680 (tRNA 3'-terminal CCA addition) and GO:0004810 (CCA tRNA nucleotidyltransferase activity) functions, in both cytosol and mitochondria.
   - *Evidence:* zebrafish trnt1 morphants had significantly lower CCA incorporation (P < 1×10⁻⁶), *"indicating that MO knockdown of trnt1 affects tRNA maturation"* (PMID 26494905).
   - SIFD patient cells partly lack CCA on mt-tRNACys, mt-tRNALeu(UUR) and mt-tRNAHis (Wedatilake, PMID 27370603) and on mt-tRNASer(AGY) (Sasarman et al. 2015, Hum Mol Genet, PMID 25652405; details came from a summary and should be checked).
   - Cytosolic tRNA in SIFD: *"Deep tRNA sequencing of patients' fibroblasts showed significant deficiency of mature cytosolic tRNAs."* (PMID 29358286)
   - **Direct measurement in RPEM patient tRNA has not been reported.**
3. **Loss of mature tRNA pool leads to** two consequences:
   - **3a. Mitochondrial branch.** Reduced OXPHOS subunits (NDUFB8, SDHB, COX II) and lower basal and maximal respiration in SIFD fibroblasts: *"both basal and maximal respiration rates are decreased in patient cells"* (Liwak-Muir et al. 2016, PMID 27317422). Global cytosolic translation was not impaired in those fibroblasts.
   - **3b. Proteostasis branch.** Dysregulated protein clearance: impaired autophagy and K48-ubiquitin aggregate handling in SIFD fibroblasts (PMID 29358286; details from a summary). In RPEM iPSCs and organoids there was autophagy deficiency with LC3-II accumulation and higher oxidative stress (PMID 28390992).
4. **In photoreceptors and RPE, both branches converge (inferred).** These cells have very high metabolic, protein-synthesis and turnover demands. **Inferred:** the residual enzyme level is enough for most tissues but not for the retina, leading to photoreceptor stress and loss, i.e. failure of GO:0045494 (photoreceptor cell maintenance).
   - *Supporting evidence:* graded zebrafish knockdown produced visual dysfunction without other phenotypes, and this was partly rescued by human TRNT1 RNA (PMID 26494905).
5. **Photoreceptor degeneration, rods before cones, results in** nyctalopia, ring scotoma and an extinguished scotopic ERG. Later, cone dysfunction, outer-retinal and RPE atrophy, vessel attenuation and bone-spicule pigment follow. CME is a frequent secondary feature; its mechanism in RPEM is not studied.
6. **Haematopoietic branch.** Mildly impaired erythroid tRNA and mitochondrial function **leads to** microcytosis and anisocytosis without significant anemia. This is the mild form of the sideroblastic anemia seen in SIFD; the mechanism is inferred from SIFD.
   - Zebrafish morphants showed reduced o-dianisidine (hemoglobin) staining (PMID 26494905).
   - No bone-marrow ring-sideroblast data have been reported for RPEM.
7. **Immune / autoinflammatory branch.** This is minimal in RPEM; possible only in P1 (infantile arthritis and fevers). In SIFD, raised IL-6, IFN-γ and TNF in lesional tissue respond to TNF inhibitors (PMID 29358286).

**Upstream vs downstream.** Steps 1–2 (genotype → CCA deficit) are upstream and shared across the spectrum. Steps 3–6 are downstream and tissue-specific. Phenotype severity tracks residual activity: Chakraborty et al. noted that variable residual function suggests severity "may depend upon the degree of CCA-adding enzyme loss of function" (OMIM text via search, PMID 25193871).

**GO terms**
- Processes: GO:0001680 (tRNA 3'-terminal CCA addition); GO:0008033 (tRNA processing); GO:0032543 (mitochondrial translation); GO:0045494 (photoreceptor cell maintenance); GO:0030218 (erythrocyte differentiation); GO:0007601 (visual perception)
- Function: GO:0004810 (CCA tRNA nucleotidyltransferase activity)

**Cell types:** CL:0000604 (retinal rod cell); CL:0000573 (retinal cone cell); CL:0000210 (photoreceptor cell); CL:0002586 (retinal pigment epithelial cell); CL:0000765 (erythroblast); CL:0000232 (erythrocyte); CL:0000057 (fibroblast; used as the patient cell model).

**Chemicals:** CHEBI:17843 (transfer RNA); CHEBI:17677 (CTP) and CHEBI:15422 (ATP), the nucleotide substrates for CCA addition (biochemical background, not disease-specific evidence).

**Molecular profiling**
- RPEM: no transcriptomic, proteomic, metabolomic or single-cell data.
- Zebrafish: small-RNA-seq (73–94 nt) of morphants (PMID 26494905).
- SIFD: deep tRNA sequencing of fibroblasts (PMID 29358286).
- No CRISPR screens or epigenetic data specific to RPEM.

---

## 7. Anatomical structures affected

- **Primary organ:** UBERON:0000966 (retina), within UBERON:0000970 (eye). This is bilateral and symmetric in all reported patients.
- **Retinal sub-sites:**
  - UBERON:0001787 (photoreceptor layer of retina)
  - UBERON:0001782 (pigmented layer of retina)
  - UBERON:0000053 (macula lutea), affected by CME and epiretinal membrane
  - UBERON:0001783 (optic disc), affected by pallor and drusen
- **Secondary system:** UBERON:0000178 (blood), with red-cell microcytosis. UBERON:0002371 (bone marrow) is presumed, from SIFD, as the site of erythropoiesis; it has not been examined in RPEM.
- **Body systems:** visual (major); haematological (subclinical); possibly immune/musculoskeletal (one patient).
- **Subcellular compartments:** GO:0005739 (mitochondrion), GO:0005759 (mitochondrial matrix), GO:0005829 (cytosol) and GO:0005634 (nucleus). TRNT1 processes nuclear-encoded and mitochondrial tRNAs. Disease mutations *"do not affect subcellular localization of TRNT1"* (PMID 27317422; SIFD variants).

---

## 8. Temporal development

- **Onset:** Childhood to adolescence; insidious.
  - Night blindness: P2 "since childhood"; P3 about 13 y; P1 16 y.
  - Presentation: 18–21 y in DeLuca (PMID 26494905); 13 y in the Suribhatla case (PMID 42830586).
  - Wedatilake summarizes adult cases as presenting at 18–21 y with visual impairment as the only symptomatic feature (PMID 27370603; from a summary).
- **Microcytosis:** probably lifelong; it is detected incidentally.
- **Progression:** chronic and progressive, as in RP. No longitudinal natural-history data or staging exist. All patients still had relatively preserved central acuity (20/20–20/40) in their late teens and early twenties.
- **Remission:** none. CME did not respond to dorzolamide (P2, P3).
- **Critical periods:** not defined. A window before photoreceptor loss would matter for any future therapy (inference).

---

## 9. Inheritance and population

- **Inheritance:** autosomal recessive, HP:0000007 (Autosomal recessive inheritance). Variants were compound heterozygous in all cases, and P1's parents were confirmed carriers (PMID 26494905).
- **Prevalence:** unknown and ultra-rare, with about 4 published individuals in 3 families. The Suribhatla case is described as "the fourth reported case" (PMID 42830586). In the Iowa screen of more than 3,400 RP probands, the full TRNT1 coding sequence was completely screened in 727 unrelated unsolved probands (plus SSCP screening of 1,729, and exome sequencing of 195 more). Only two families were solved (PMID 26494905). TRNT1 is therefore a very rare cause of RP.
- **Penetrance and expressivity:** Penetrance is presumed complete for biallelic hypomorphic genotypes. Expressivity varies: the brothers had CME, P1 had foveal sparing plus arthritis and fevers, and the Suribhatla case had optic disc drusen and seizures.
- **Other features:**
  - Anticipation and germline mosaicism: none reported.
  - Founder effect: not reported.
  - Consanguinity: none reported in RPEM. (A SIFD family in Wedatilake had first-cousin parents.)
- **Carrier frequency:** not available.
- **Demographics:**
  - Patients come from the USA (Iowa cohort) and the UK.
  - Sex: 3 male, 1 female.
  - No ethnic predilection data.

---

## 10. Diagnostics

- **Ophthalmic:**
  - Fundus exam: vessel attenuation, bone spicules, RPE atrophy.
  - Goldmann kinetic perimetry: ring scotoma or constriction.
  - Full-field ERG: absent scotopic, reduced photopic responses.
  - OCT, NCIT:C20828 (Optical Coherence Tomography): outer-retinal atrophy, CME, foveal preservation (PMID 26494905).
- **Haematology:**
  - CBC: MCV about 66–68 fl with normal or near-normal Hb and raised RDW. Peripheral smear shows microcytosis, hypochromia, anisocytosis, poikilocytosis and elliptocytes.
  - Iron studies help exclude iron deficiency. Ferritin was normal in all tested patients. The RPEM microcytosis is not iron-deficient, though P1 had low transferrin saturation.
  - Haemoglobinopathy screening was not reported. Thalassaemia trait is the obvious differential to exclude.
- **Biomarkers:** MCV in an RP patient is a cheap clinical clue to TRNT1. This is the practical diagnostic message of the original report (inference from the PMID 26494905 title and findings). Western blot of patient fibroblasts for reduced TRNT1 protein is a research tool only.
- **Genetic testing:**
  - Recommended approach: an IRD multigene panel including TRNT1, or exome/genome sequencing, under NCIT:C15709 (Genetic Testing) and NCIT:C101295 (Whole Exome Sequencing).
  - The index case was found by exome sequencing; the Suribhatla case by whole-genome sequencing (PMID 26494905, 42830586).
  - TRNT1 is on the Genomics England retinal disorders panel (green). GTR lists 20 tests (MedGen).
  - **Caveat:** the deep-intronic c.609-26T>C would be missed by exon-only analysis. WGS, or RNA studies from keratinocytes or fibroblasts, can resolve such cases; RT-PCR showed the +14 bp product (PMID 26494905). Many panels and exomes may also miss variants in the C-terminal poly-A tract.
  - CMA, karyotype, FISH, mtDNA and repeat-expansion testing are not indicated.
- **Diagnostic criteria:** none standardized. Diagnosis rests on RP plus biallelic TRNT1 variants, ideally with microcytosis and no full SIFD features.
- **Differential diagnosis:**
  - SIFD (MONDO:0014487): infantile onset with sideroblastic anemia, B-cell immunodeficiency, periodic fevers, developmental delay and often deafness. In a systematic review, eye disease (cataract and RP) occurred in 27/58 SIFD patients (Maccora et al. 2023, PMID 35984545).
  - Non-syndromic RP of other genetic causes, combined with coincidental thalassaemia trait or iron deficiency.
  - Mitochondrial retinopathies.
  - Bardet-Biedl syndrome; note the BBS1-positive proband in the Iowa screen.
- **Screening:** no newborn screening. Cascade carrier testing of relatives is possible once the familial variants are known.

---

## 11. Outcome / prognosis

- **Survival:** No mortality data exist for RPEM. Reported patients were alive and systemically well in adolescence and early adulthood. Normal life expectancy is presumed but unproven.
  - SIFD is very different. A systematic review found 19/58 deaths, 3 of them from HSCT complications (PMID 35984545). Another review of 75 SIFD patients reported 5-year survival of 76.67% and 10-year survival of 68.84%. Poor prognostic factors were onset at ≤3 months, seizures and low B cells (Su et al. 2026, PMID 41795040).
  - These figures **do not apply** to RPEM but define the severe pole of the spectrum.
- **Morbidity:** progressive visual impairment, with likely legal blindness over decades as in RP (inferred; no long-term data). CME threatens central vision.
- **Complications:** CME, epiretinal membrane, optic disc pallor. Possible seizures (1 case; causation uncertain).
- **Recovery potential:** none. Photoreceptor loss is irreversible.
- **Prognostic factors:** none established. **Inference:** residual TRNT1 activity, set by the hypomorphic allele, determines where a patient falls between RPEM and SIFD.

---

## 12. Treatment

- **No disease-specific therapy** and no clinical trials exist for RPEM (no NCT identifiers found).
- **CME:** Topical dorzolamide, CHEBI:4702 (dorzolamide), a carbonic anhydrase inhibitor under NCIT:C29577 (Carbonic Anhydrase Inhibitor), was tried in P2 and P3 with no significant improvement (PMID 26494905). Oral acetazolamide, CHEBI:27690 (acetazolamide), is a standard RP-CME option, but there are no RPEM data.
- **Anti-inflammatory treatment (spectrum context):**
  - P1 received methotrexate for juvenile arthritis at ages 4–7.
  - In SIFD, TNF inhibition with NCIT:C2381 (Etanercept) / CHEBI:4875 (etanercept), or with infliximab, *"suppressed inflammation"* in 4/4 patients and cut transfusion needs (PMID 29358286).
  - HSCT is used in SIFD; its role "remains controversial" (PMID 41795040).
  - None of these is indicated for isolated RPEM.
- **Microcytosis:** no treatment needed. Inappropriate iron supplementation should be avoided when iron stores are normal (clinical inference).
- **Supportive care:** low-vision rehabilitation, mobility training, refraction for myopia, and regular OCT monitoring for CME. These are general RP measures; there are no RPEM-specific data.
- **Gene / cell / RNA therapies:** none in development.
  - Patient iPSC-derived retinal organoids are proposed as a platform for testing therapies (Sharma et al. 2017, PMID 28390992).
  - Partial rescue of the zebrafish visual defect by human TRNT1 RNA gives proof of concept for gene augmentation (PMID 26494905). The hypomorphic, loss-of-function mechanism makes gene replacement rational (inference).
- **Pharmacogenomics:** not applicable.
- **NCIT terms:** NCIT:C15240 (Genetic Counseling); NCIT:C15709 (Genetic Testing); NCIT:C29577 (Carbonic Anhydrase Inhibitor); NCIT:C2381 (Etanercept; SIFD context only).

---

## 13. Prevention

- **Primary prevention:** not possible except through reproductive options. Once familial variants are known, carrier testing, prenatal diagnosis or preimplantation genetic testing are possible. For each sibling of a patient there is a 25% recurrence risk (standard AR genetics).
- **Secondary prevention:** for families with known variants, early ophthalmic and CBC evaluation of at-risk siblings.
- **Tertiary prevention:** monitor and treat CME and cataract; provide low-vision support.
- **Counseling (NCIT:C15240, Genetic Counseling):** The genotype–phenotype spectrum matters for counseling. A carrier of an RPEM hypomorphic allele who has a child with a partner carrying a severe allele could have a child with a different, possibly more severe, phenotype. The c.1246 frameshift was found in both RPEM and a SIFD patient (PMID 26494905). This is an inference that should be addressed in counseling.
- **Immunization, behavioral and public-health measures:** not applicable.

---

## 14. Other species / natural disease

- No naturally occurring TRNT1-related retinal disease has been reported in animals. No OMIA entry was retrieved.
- **Orthologs:**
  - Zebrafish trnt1, NCBITaxon:7955 (Danio rerio)
  - Mouse Trnt1, NCBITaxon:10090 (Mus musculus); no disease model found
  - Yeast CCA1, NCBITaxon:4932 (Saccharomyces cerevisiae); used to test SIFD alleles, which *"cause partial loss of function"* with mitochondrial and cytosolic metabolic defects (PMID 25193871, paraphrased)
- CCA addition is a universally conserved step in tRNA maturation, which supports evolutionary conservation of the mechanism (Slade et al. 2020 review, PMID 32471101).
- Zoonotic transmission: not applicable.

---

## 15. Model organisms

| Model | Type | Recapitulation | Limitations | Source |
|---|---|---|---|---|
| Zebrafish trnt1 morphants (1 translation-blocking + 2 splice-blocking MOs) | Transient knockdown | Dose-dependent effects. At high doses: smaller eyes, cardiovascular defects, less hemoglobin staining (anemia), reduced touch response (SIFD-like). At titrated low doses: visual startle defect alone, an RPEM-like retina-selective effect. Reduced tRNA CCA incorporation. Vision partly rescued by human TRNT1 RNA (MO vs MO+RNA P = 0.001) | Morpholinos only; no stable mutant line; transient; no photoreceptor histology reported | PMID 26494905; ZFIN ZDB-PUB-151024-2 |
| Patient iPSCs and iPSC-derived retinal organoids (RPEM patients) | Human in vitro | Less full-length TRNT1 plus a truncated isoform; autophagy defect (LC3-II accumulation); more oxidative stress | No vasculature or RPE–photoreceptor interface in vivo; no degeneration timeline | PMID 28390992 |
| Patient dermal fibroblasts and keratinocytes | Human primary cells | Reduced TRNT1 protein; aberrant splicing (keratinocytes) | Not retinal | PMID 26494905 |
| SIFD fibroblasts | Human primary cells | Reduced OXPHOS subunits and respiration; cytosolic tRNA deficiency; protein-clearance defects | Severe-allele genotypes | PMID 27317422; 29358286 |
| Yeast cca1Δ complemented with patient alleles | Heterologous | Partial loss of function | Not a tissue model | PMID 25193871 |
| Mouse | — | **No Trnt1 mouse model found** in searches (MGI/IMPC not checked directly) | — | — |

**Research uses:** retina-specific vulnerability to partial tRNA-maturation defects; screening for autophagy- or oxidative-stress-modulating drugs in organoids; testing gene augmentation.

---

## Key references

| PMID | Citation | Evidence type |
|---|---|---|
| 26494905 | DeLuca AP et al. Hypomorphic mutations in TRNT1 cause retinitis pigmentosa with erythrocytic microcytosis. *Hum Mol Genet* 2016;25(1):44–56. doi:10.1093/hmg/ddv446 | Human clinical, in vitro, zebrafish |
| 42830586 | Suribhatla R et al. Retinitis pigmentosa and erythrocytic microcytosis related to hypomorphic variants in the TRNT1 gene. *Ophthalmic Genet* 2026;47(6):606–609. doi:10.1080/13816810.2026.2670419 | Human case report |
| 28390992 | Sharma TP et al. Patient-specific iPSCs to evaluate the pathophysiology of TRNT1-associated retinitis pigmentosa. *Stem Cell Res* 2017;21:58–70. doi:10.1016/j.scr.2017.03.005 | In vitro (human iPSC) |
| 27370603 | Wedatilake Y et al. TRNT1 deficiency: clinical, biochemical and molecular genetic features. *Orphanet J Rare Dis* 2016. doi:10.1186/s13023-016-0477-0 | Human clinical / biochemical |
| 25193871 | Chakraborty PK et al. Mutations in TRNT1 cause SIFD. *Blood* 2014;124:2867–71. doi:10.1182/blood-2014-08-591370 | Human, yeast |
| 29358286 | Giannelou A et al. Aberrant tRNA processing causes an autoinflammatory syndrome responsive to TNF inhibitors. *Ann Rheum Dis* 2018;77:612–619. doi:10.1136/annrheumdis-2017-212401 | Human, in vitro |
| 27317422 | Liwak-Muir U et al. Impaired activity of TRNT1 impacts OXPHOS… in SIFD fibroblasts. *Orphanet J Rare Dis* 2016;11:79. doi:10.1186/s13023-016-0466-3 | In vitro |
| 25652405 | Sasarman F et al. CCA addition to mt-tRNASer(AGY) impaired in TRNT1 patients. *Hum Mol Genet* 2015 (details from a summary; verify) | Human / in vitro |
| 35984545 | Maccora I et al. SIFD systematic review. *J Clin Immunol* 2023;43:1–30 | Systematic review |
| 41795040 | Su TH et al. Prognostic factors for SIFD (case report and systematic review). *J Clin Immunol* 2026;46:34 | Systematic review |
| 32471101 | Slade A et al. Diseases associated with defects in tRNA CCA addition. *Int J Mol Sci* 2020;21:3780 | Review |

**Other sources:** NCBI MedGen 934743 (https://www.ncbi.nlm.nih.gov/medgen/934743); MedlinePlus Genetics, TRNT1 deficiency (https://medlineplus.gov/genetics/condition/trnt1-deficiency); Genomics England PanelApp (https://panelapp.genomicsengland.co.uk/panels/307/gene/TRNT1); EBI OLS4 for all ontology IDs.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 20 |
| Resolved | 20 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 4 |
| Quoted claims found in source | 1 |
| Quoted claims **not** found in source | 3 |
| References weighed for topical relevance | 20 |
| On topic | 8 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:29358286` *(abstract only)*: "suggests a role for other modifying genes"
  - Text part not found as substring: 'suggests a role for other modifying genes' (note: only abstract available for PMID:29358286, full text may contain this excerpt)
- `PMID:25193871` *(abstract only)*: "may depend upon the degree of CCA-adding enzyme loss of function"
  - closest text in source: "Here we demonstrate that SIFD is caused by biallelic mutations in TRNT1, the gene encoding the CCA-adding enzyme essential for maturation of both nuclear and mitochondrial transfer RNAs"
- `PMID:42830586` *(abstract only)*: "the fourth reported case"
  - Text part not found as substring: 'the fourth reported case' (note: only abstract available for PMID:42830586, full text may contain this excerpt)

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 72 |
| Resolved | 70 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 1 |
| Terms whose name was checked | 58 |
| Terms named correctly | 56 |
| Terms named as a **different** term | 1 |
| Terms whose name is worth a second look | 1 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `CL:0000057` (1 mention) - the report calls it "fibroblast; used as the patient cell model"; CL calls it **fibroblast**

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `NCIT:C2381` (2 mentions) - the report calls it "Etanercept", "Etanercept; SIFD context only"; NCIT calls it **Etanercept**

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `MONDO:0014487` - called "congenital sideroblastic anemia-B-cell immunodeficiency-periodic fever-developmental delay syndrome", "SIFD"
- `NCIT:C2381` - called "Etanercept", "Etanercept; SIFD context only"

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `OMIM:616959` (1 mention)