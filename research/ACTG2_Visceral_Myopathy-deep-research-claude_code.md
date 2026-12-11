---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-10T04:18:12.371981'
end_time: '2026-12-10T04:26:16.808687'
duration_seconds: 484.44
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: ACTG2 Visceral Myopathy
  mondo_id: MONDO:0020754
  category: Mendelian
  causal_genes: ACTG2
  omim_id: OMIM:155310
  synonyms: visceral myopathy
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
  num_turns: 23
  total_cost_usd: 1.6098293200000002
  session_id: ae8b109e-0b7c-4766-ab6c-2317d7592e4e
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 158
  retrieval_calls: 156
  assistant_text_blocks: 3
citation_count: 16
reference_validation:
  total_references: 25
  verified: 23
  not_found: 2
  unverifiable: 0
  confabulation_rate: 0.08
  quotes_checked: 5
  quotes_valid: 5
  quotes_not_checkable: 1
  relevance_assessed: 23
  on_topic: 19
  unresolved_references:
  - PMID:36264152
  - DOI:10.1007/s10620-023-08066-1
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 72
  verified: 70
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 54
  labels_matching: 54
  not_configured: 1
  not_configured_terms:
  - MGI:7593716
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** ACTG2 Visceral Myopathy
- **MONDO ID:** MONDO:0020754 (if available)
- **Causal gene(s):** ACTG2
- **OMIM:** OMIM:155310
- **Synonyms:** visceral myopathy
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **ACTG2 Visceral Myopathy** covering all of the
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

Status: I'm gathering primary sources. So far I've found the GeneReviews chapter, the key cohort papers, the functional studies and a mouse model. Next I'll pull verbatim abstracts and ontology IDs.

Quotes are copied from the `abstractText` fields as returned, with HTML tags removed. Each is under 125 characters.

**22960657**
- "A heterozygous variant, R148S in enteric smooth muscle actin γ-2 (ACTG2), segregated with disease phenotype."
- "incorporated reduced amounts of this protein into actin filaments compared with cells expressing ACTG2(wt)"

**24337657**
- "we identified a de novo mutation, p.R178L, in the gene encoding the smooth muscle gamma-2 actin, ACTG2."
- "both ACTG2 mutants interfere with proper polymerization of ACTG2 into thin filaments,"

**24676022**
- "We identified heterozygous ACTG2 missense variants in 15 unrelated subjects, ten being apparent de novo mutations."
- "six affected CpG dinucleotides and resulted in missense mutations at arginine residues"

**31769566**
- "We report a molecular diagnostic rate of 64% (34/53), of which 97% (33/34) is attributed to ACTG2."
- "Strikingly, missense mutations in five conserved arginine residues involving CpG dinucleotides"
- "a severity spectrum of p.Arg178>p.Arg257>p.Arg40"

**26647307**
- "In all sporadic cases, a heterozygous missense variant in ACTG2 was identified."
- "the identified variants not only impair ACTG2 polymerization, but also contribute to reduced cell contractility."

**36264152**
- "The Actg2R257C heterozygous variant impairs SMCs contraction by interfering with actin polymerization,"
- "Actg2R257C heterozygous mutant mice had dilated intestines and bladders."
- "The functional assay showed a prolonged total time of GI transit and decreased urine spot area."

**26813947**
- "heterozygous missense variants in 9 of 23 further patients"
- "affect highly conserved regions of the ACTG2 gene"

**28422808**
- "enabled a precise diagnosis of an ACTG2 mutation in 49 (44%)."
- "Moreover, a mutational hotspot in the ACTG2 gene was recognized."

**33883208**
- "revealed a homozygous 187 bp (c.589_613 + 163del188) deletion spanning the exon 6-intron 6 boundary within ACTG2"
- "both biallelic and monoallelic variants in ACTG2 are associated with gastrointestinal dysfunction"

**33294969**
- "Here we report about ten pediatric and one adult patients, from nine families, carrying ACTG2 variants"
- "Four of the remaining five probands carry variants affecting arginine residues"

**29781137**
- "We identified heterozygous missense variants in ACTG2 in 7 of 17 families (~41%) diagnosed with CIPO"
- "All of the substitutions identified occurred at arginine residues."

**32621347**
- "In the present report, we describe five patients carrying a recurrent heterozygous variant in ACTG2."
- "PDCL3 encodes a protein involved in the folding of actin, a key step in thin filament formation."

**33031641**
- "We identified two heterozygous loss of function variants in MYL9: an exon 4 deletion and a nine base pair deletion"
- "Parental testing confirmed these variants to be in trans in our proband."

**40617346**
- "Actg2D245G mutant mice exhibited weaker intestinal motility."
- "G-actin/F-actin ratio analysis indicated impaired actin polymerization."
- "The Actg2D245G mutation leads to milder disease phenotypes than the Actg2R257C mutation."

**32814715**
- "Actin γ 2, smooth muscle (ACTG2) R257C mutation is the most common genetic cause of visceral myopathy."
- "ACTG2R257C resulted in 41% fewer, 13% thinner, 33% shorter, and 40% less branched"
- "ACTG2R257C profoundly affects ACTG2 filament bundle structure, without altering global actin cytoskeleton in HISMCs."

**40364235**
- "We identified six publications describing 17 cases of MMIHS confirmed on genetic testing."
- "the majority (55.6%) were due to ACTG2 mutations."
- "ACTG2 mutations are described in over half of these cases."

These quotes come from the verbatim text returned by the fetch. I cannot re-check them against the live API, so if exact byte-level matching matters, verify against the `abstractText` field of the URLs listed in my earlier report.

# ACTG2 visceral myopathy (MONDO:0020754, OMIM #155310): research report

## Scope, interpretation and source caveats

- **What this report covers.** It is about the disorder caused by **heterozygous (and, rarely, biallelic) variants in *ACTG2*** (HGNC:145 (ACTG2), "actin gamma 2, smooth muscle", 2p13.1). The disease is MONDO:0020754 (visceral myopathy 1); OLS returned that label, with "visceral myopathy" as an exact synonym. The OMIM entry is #155310, "VISCERAL MYOPATHY 1; VSCM1".
- **A lump/split decision you need to make.** MONDO has a separate term, MONDO:0025986 (megacystis-microcolon-intestinal hypoperistalsis syndrome). That term covers the multigenic MMIHS group (*ACTG2*, *MYH11*, *MYLK*, *LMOD1*, *MYL9*). I treat **ACTG2-MMIHS as the severe, neonatal end of the ACTG2 visceral myopathy spectrum**:
  - GeneReviews frames it that way.
  - OMIM records that Thorson et al. (2014) "suggested that MMIH and visceral myopathy represent the spectrum of a single disease." This wording comes from a search-engine excerpt of OMIM.
  - Other authors treat VSCM and MMIHS as clinically separate disorders that overlap.
  
  You will need to decide whether MMIHS is a child of, or a sibling to, this entry.
- **How sources were retrieved.**
  - PubMed and NCBI Bookshelf pages returned bot-check pages in this session. Abstracts were therefore read through the Europe PMC REST API (`abstractText`) by a fetch subagent.
  - **The quotes below are exact strings relayed by that subagent, each ≤125 characters. I did not byte-check them myself; re-verify them before you use them as YAML `snippet`s.**
  - GeneReviews (NBK299311) and OMIM 155310 were read from an **archived mirror** (git.lsit.ucsb.edu). Only the first ~40k characters of each were read verbatim. The rest came back as a model summary, and I mark those items **[GR-summary]** or **[OMIM-summary]**. Treat them as leads.

---

## 1. Disease information

**Overview.** GeneReviews (Bhagwat & Wangler; last update 2021-05-06; chapter PMID 26072522 per page metadata; mirror) gives this summary:

> "ACTG2 visceral myopathy is a disorder of smooth muscle dysfunction of the bladder and gastrointestinal system with phenotypic spectrum that ranges from mild to severe."

- Affected infants "often present with feeding intolerance and findings of non-mechanical bowel obstruction".
- Patients with later onset end up "often becoming dependent on total parenteral nutrition (TPN)".

**Identifiers**

| System | ID | Status |
|---|---|---|
| MONDO | MONDO:0020754 (visceral myopathy 1) | Verified (OLS) |
| Related MONDO terms | MONDO:0025986 (megacystis-microcolon-intestinal hypoperistalsis syndrome); MONDO:0017574 (chronic intestinal pseudoobstruction); MONDO:0016829 (familial visceral myopathy) | Verified (OLS) |
| OMIM (phenotype) | #155310 VISCERAL MYOPATHY 1; VSCM1 | Mirror |
| OMIM (gene) | *102545 ACTG2 | Mirror/search |
| HGNC | HGNC:145 (ACTG2) | Verified (genenames REST) |
| GeneReviews | NBK299311 | Retrieved via mirror |
| Orphanet / ICD-10 / ICD-11 / MeSH | **Not retrieved** | Gap. Do not populate from memory. |

**Synonyms (OMIM alternative titles; OMIM-summary):**
- Visceral myopathy (VSCM)
- Megaduodenum and/or megacystis
- Pseudoobstruction, idiopathic intestinal

Literature names include:
- Familial visceral myopathy (Lehtonen 2012)
- ACTG2-related MMIHS (Wangler 2014)
- "ACTG2 visceral myopathy" (GeneReviews)

**Source type.** All of this is aggregated, disease-level knowledge (OMIM, GeneReviews, cohort studies, case series). No EHR-derived data were used.

---

## 2. Etiology

**Causal factor.** The disease is caused by germline pathogenic *ACTG2* variants, almost all of them dominant missense variants at arginine residues.

- **Lehtonen 2012, Gastroenterology, PMID 22960657 (first familial linkage):** "A heterozygous variant, R148S in enteric smooth muscle actin γ-2 (ACTG2), segregated with disease phenotype."
- **Thorson 2014, Hum Genet, PMID 24337657:** "we identified a de novo mutation, p.R178L, in the gene encoding the smooth muscle gamma-2 actin, ACTG2."
- **Wangler 2014, PLoS Genet, PMID 24676022:**
  - "We identified heterozygous ACTG2 missense variants in 15 unrelated subjects, ten being apparent de novo mutations."
  - Of the variants, "six affected CpG dinucleotides and resulted in missense mutations at arginine residues".

**Genetic risk factors and diagnostic yield**

| Cohort | Source | Yield |
|---|---|---|
| 53 visceral myopathy families | Assia Batzir 2020, Hum Mutat, PMID 31769566 | "a molecular diagnostic rate of 64% (34/53), of which 97% (33/34) is attributed to ACTG2." Also: "missense mutations in five conserved arginine residues involving CpG dinucleotides" (26/53 = 49% per the search excerpt) |
| 111 CIPO/megacystis families | Milunsky 2017, JPGN, PMID 28422808 | "enabled a precise diagnosis of an ACTG2 mutation in 49 (44%)" and "a mutational hotspot in the ACTG2 gene was recognized." |
| Australasian primary CIPO | Ravenscroft 2018, Neurogastroenterol Motil, PMID 29781137 | "We identified heterozygous missense variants in ACTG2 in 7 of 17 families (~41%) diagnosed with CIPO"; "All of the substitutions identified occurred at arginine residues." |
| Italian CIPO | Matera 2016, Eur J Hum Genet, PMID 26813947 | "heterozygous missense variants in 9 of 23 further patients"; the title states that variants "correlate with degree of severity and presence of megacystis" |
| Prenatal MMIHS systematic review | Ravi 2025, J Clin Med, PMID 40364235 | "the majority (55.6%) were due to ACTG2 mutations." |

**Environmental risk factors.** None are established; no source retrieved reports any. GeneReviews (mirror) says "Treatment/medications (including opioids) to be avoided or limited include those that diminish bowel and bladder motility". This is an exacerbating factor, not an etiological one.

**Protective factors and gene–environment interactions.** No data were found. Modifier genes are unknown; intrafamilial variability is documented (§9) but unexplained.

---

## 3. Phenotypes

**Suggestive findings (GeneReviews, verbatim section, mirror)**

- Bladder:
  - prenatal megacystis
  - prune-belly sequence in neonates
  - postnatal enlarged bladder
  - unexplained chronic functional voiding impairment
- Intestine:
  - neonatal bilious emesis
  - abdominal distention and feeding intolerance
  - malrotation
  - neonatal microcolon
  - CIPO

**Phenotype table**

| Phenotype | HPO | Frequency (source) | Onset / course |
|---|---|---|---|
| Megacystis | HP:0000021 (Megacystis) | 89% (GeneReviews Table 2, verbatim, citing Assia Batzir 2020) | Prenatal or congenital; lifelong |
| Chronic bladder dysfunction requiring lifelong catheterization | HP:0000016 (Urinary retention); HP:0000011 (Neurogenic bladder) is the closest functional term, though the disease mechanism is myogenic | 24/26 [92%] (GeneReviews, verbatim) | Lifelong |
| Microcolon | HP:0004388 (Microcolon) | 62% [GR-summary]. Assia Batzir: p.Arg178 is the most severe residue, "with microcolon" (search excerpt of Table 2) | Neonatal |
| Intestinal pseudo-obstruction | HP:0004389 (Intestinal pseudo-obstruction) | Core feature. Later-onset CIPO 4% [GR-summary] | Neonatal to adult; chronic and episodic |
| Hypoperistalsis | HP:0100771 (Hypoperistalsis) | Core feature | Lifelong |
| Bilious emesis / feeding intolerance | HP:0034754 (Bilious emesis) | 54% as neonates [GR-summary] | Neonatal |
| Abdominal distention | HP:0003270 (Abdominal distention) | Common; no % retrieved | |
| Intestinal malrotation | HP:0002566 (Intestinal malrotation) | Listed as suggestive; no verified % ("Ladd 58%" is unverified, GR-summary) | Congenital |
| Dependency on parenteral nutrition | HP:0033994 (Dependency on parenteral nutrition) | 89% [GR-summary, unverified] | Infancy onward |
| Prune belly | HP:0004392 (Prune belly) | 4% [GR-summary]. Wangler 2014 recruited 2 prune belly probands (full text) | Congenital |
| Hydronephrosis / hydroureter / VUR | HP:0000126, HP:0000072, HP:0000076 | OMIM synopsis lists VUR [OMIM-summary]; no % retrieved | |
| Recurrent UTIs | HP:0000010 (Recurrent urinary tract infections) | Not quantified (inference from catheterization; no source retrieved) | |
| Constipation, vomiting, abdominal pain, dilated stomach/intestine, esophageal dysmotility | HP:0002019 (Constipation), HP:0002578 (Gastroparesis) | OMIM clinical synopsis [OMIM-summary] | Adult familial cases |
| Cholestasis / sepsis (TPN/catheter complications) | HP:0001396 (Cholestasis), HP:0100806 (Sepsis) | GeneReviews monitors TPN complications; no % retrieved | |
| Polyhydramnios | HP:0001561 (Polyhydramnios) | **No support retrieved**; do not add without a source | |
| Mydriasis | HP:0011499 (Mydriasis) | **Not supported in retrieved sources for ACTG2.** It is a feature of the *MYH11*/*ACTA2* differentials | |

**Onset and inheritance terms (verified IDs)**
- HP:0003577 (Congenital onset), HP:0003623 (Neonatal onset), HP:0011463 (Childhood onset), HP:0003581 (Adult onset)
- HP:0003828 (Variable expressivity)
- HP:0000006 (Autosomal dominant inheritance), HP:0000007 (Autosomal recessive inheritance), the latter for the rare biallelic cases

**Quality of life.** No EQ-5D, SF-36 or PROMIS data for ACTG2 cohorts were retrieved. The burden is implied by lifelong catheterization (92%), TPN dependence and transplantation outcomes, but it has not been measured.

---

## 4. Genetic and molecular information

- **Gene:** *ACTG2*, HGNC:145, OMIM *102545, 2p13.1.
- **Reference sequence:**
  - NM_001615.4 / NP_001606.1 per GR-summary (unverified).
  - James 2021 used NM_001615.3 (Europe PMC full text).

**Variant spectrum (germline)**

| Variant | Notes | Source |
|---|---|---|
| p.Arg178Leu / Cys / His | Most severe residue. "all 17 missense probands had a poor outcome" [GR-summary, unverified]. Microcolon, neonatal | PMID 24337657; PMID 31769566 |
| p.Arg257Cys (c.769C>T) | "the most common genetic cause of visceral myopathy" (Hashmi 2020, PMID 32814715). Recurrent de novo (3 families in Wangler 2014, full text) and maternally inherited in Fam13 | PMIDs 32814715, 24676022 |
| p.Arg40His / Cys | Milder. "6 of 8 … favorable outcome" [GR-summary]; inherited in Fam34 | PMIDs 31769566, 24676022 |
| p.Arg63, p.Arg211 | Less frequent arginine sites | PMID 31769566 |
| p.Arg148Ser | Familial adult visceral myopathy; p.Arg148Leu in Australasia | PMIDs 22960657, 29781137 |
| p.Met45Thr | De novo, not at a CpG | Wangler 2014 full text |
| Homozygous c.589_613+163del188 (187-bp deletion across the exon 6/intron 6 boundary) | Frameshift, predicted NMD. ClinVar VCV000872896.1. Consanguineous family; heterozygous mother has no GI history | James 2021, CSH Mol Case Stud, PMID 33883208 |
| Homozygous p.(Arg336Gln) | Two siblings with severe CIPO and megacystis; heterozygous parents unaffected | Matera 2021, Clin Genet, PMID 33294969. The detail was relayed by James 2021; the title says "bi-allelic inheritance" |
| Homozygous p.(Arg168*) | Monies et al. 2017 | Relayed by James 2021 only; **PMID not retrieved** |

- Assia Batzir 2020 proposes "a severity spectrum of p.Arg178>p.Arg257>p.Arg40".
- James 2021 concludes "both biallelic and monoallelic variants in ACTG2 are associated with gastrointestinal dysfunction" of similar severity.

**Unresolved inheritance point.** A recessive loss-of-function model with healthy heterozygous carriers (James 2021, Matera 2021) argues *against* haploinsufficiency as the dominant mechanism. That is consistent with the dominant missense variants acting through interference (dominant-negative) rather than loss of function. This is an inference, but it fits Lehtonen's and Thorson's data (§6).

**Classification, ClinGen and population frequency**
- **ClinGen gene–disease validity:** not found in this session. PanelApp Australia lists ACTG2 as Green (monoallelic) for visceral myopathy (search result). That is a structured-database lead, not a ClinGen assertion.
- **ACMG classifications:** Per-variant ClinVar classifications were not retrieved.
- **Allele frequency:** Pathogenic variants were "absent from 1000 Genomes, ESP" and from ~1,900 internal samples (Wangler 2014 full text). gnomAD was not queried.

**Origin, modifiers and structural changes**
- Variants are germline. ~73% of probands have a de novo variant (GeneReviews, verbatim).
- There are no somatic or cancer-predisposition implications. A 2026 gastric-cancer paper (PMID 42071210) concerns ACTG2 *expression* in tumors and is unrelated to this germline entity.
- Modifier genes, epigenetic changes and chromosomal abnormalities: none reported in retrieved sources.

---

## 5. Environmental information

Not applicable as a cause. There are no infectious, toxic or lifestyle causes. Drugs that diminish motility (opioids) worsen symptoms (GeneReviews, mirror).

---

## 6. Mechanism and pathophysiology

**Causal chain**

1. A germline heterozygous missense variant, usually a C>T change at a CpG in an arginine codon (Arg40, Arg63, Arg148, Arg178, Arg211, Arg257), **produces** a mutant γ2-enteric actin that is still expressed in visceral smooth muscle.
   - Demonstrated: PMIDs 24676022, 31769566.
   - Actg2 transcripts are "primarily" in murine bladder and intestine (Thorson 2014, via search excerpt).
2. The mutant monomer **is incorporated poorly into, and interferes with, thin-filament polymerization**:
   - "incorporated reduced amounts of this protein into actin filaments compared with cells expressing ACTG2(wt)" (PMID 22960657)
   - "both ACTG2 mutants interfere with proper polymerization of ACTG2 into thin filaments" (PMID 24337657)
   - Evidence is in vitro (cell lines). The dominant-negative label is the authors' interpretation.
3. Abnormal actin filament architecture **results in** reduced smooth-muscle cell contractility:
   - "the identified variants not only impair ACTG2 polymerization, but also contribute to reduced cell contractility" (Halim 2016, Hum Mol Genet, PMID 26647307; in vitro)
   - In human intestinal SMCs, "ACTG2R257C resulted in 41% fewer, 13% thinner, 33% shorter, and 40% less branched" filament bundles, "without altering global actin cytoskeleton" (Hashmi 2020, JCI Insight, PMID 32814715; primary human cells)
4. In vivo, the variant **leads to** failed contraction of the gut muscularis and the bladder detrusor (mouse, demonstrated):
   - "The Actg2R257C heterozygous variant impairs SMCs contraction by interfering with actin polymerization" (Cai 2023, PMID 36264152)
5. Branch A, **bladder:** detrusor hypocontractility leads to prenatal megacystis, then to hydroureteronephrosis/VUR (inferred), retention, and lifelong catheterization.
6. Branch B, **gut:** hypoperistalsis leads to functional obstruction.
   - Prenatally this **results in** microcolon, plausibly a disuse phenomenon (inferred) and associated most strongly with Arg178.
   - Postnatally it **results in** CIPO and feeding intolerance.
7. Functional obstruction leads to TPN dependence, then to TPN- and catheter-related complications (cholestasis, line sepsis), then to transplantation or death.
   - The step "functional obstruction → TPN" is clinically documented.
   - The complication steps are per GeneReviews management (mirror).
8. **Tissue level:** Lehtonen reports reduced cytoplasmic ACTG2 and abnormal intracellular ACTG2 inclusions in the muscularis propria (search-engine summary of the PMID 22960657 abstract). OMIM records thinning and fibrosis of the small-bowel muscle layers in familial cases [OMIM-summary].

**Ontology terms (verified IDs)**
- **GO:**
  - GO:0030041 (actin filament polymerization), the disrupted process
  - GO:0006939 (smooth muscle contraction)
  - GO:0005884 (actin filament)
  - GO:0015629 (actin cytoskeleton)
  - GO:0001725 (stress fiber)
  - GO:0005200 (structural constituent of cytoskeleton)
  - GO:0005524 (ATP binding)
  - GO:0005737 (cytoplasm)
  - No GO term for "intestinal smooth muscle contraction" was found.
- **CL:**
  - CL:0002504 (enteric smooth muscle cell), the primary cell type
  - CL:0000192 (smooth muscle cell)
  - CL:1000275 (smooth muscle cell of small intestine)
  - No CL term for bladder smooth muscle cell was found.
  - CL:0002088 (interstitial cell of Cajal) and CL:0007011 (enteric neuron) are **not** implicated; they are relevant to the differential diagnosis (neuropathic CIPO).
- **CHEBI:** CHEBI:15422 (ATP), CHEBI:16761 (ADP). Actin is an ATPase; no variant-specific nucleotide-binding data were retrieved.

**Not available:** metabolic, immune, epigenetic, transcriptomic, proteomic, single-cell or spatial data specific to ACTG2 visceral myopathy. None were retrieved.

---

## 7. Anatomical structures

- **Primary organs:**
  - UBERON:0001255 (urinary bladder)
  - UBERON:0000381 (urinary bladder detrusor smooth muscle)
  - UBERON:0002108 (small intestine)
  - UBERON:0001155 (colon)
  - UBERON:0000160 (intestine)
  - UBERON:0011201 (muscle layer of small intestine)
  - UBERON:0006660 (muscular coat)
- **Secondary or additional:**
  - UBERON:0000056 (ureter)
  - UBERON:0000945 (stomach)
  - UBERON:0001043 (esophagus); esophageal dysmotility per OMIM-summary
  - UBERON:0000995 (uterus); "inert uterus (rare)" per OMIM-summary, consistent with the Viti 2023 meeting report noting that ACTG2 is the main smooth-muscle actin in "bowel, bladder, and uterus" (search excerpt)
  - The liver is affected secondarily through TPN cholestasis (management inference).
- **Body systems:** digestive and urinary.
- **Lateralization:** not applicable. Involvement is diffuse and bilateral (hydronephrosis is typically bilateral, but this is an inference; no source retrieved).

---

## 8. Temporal development

- **Onset:** usually prenatal or neonatal. Prenatal megacystis on ultrasound (NCIT:C222238, Fetal Ultrasound Imaging) is often the first sign. Some patients, especially those with inherited Arg40/Arg148 variants, present in childhood or adulthood with CIPO (PMIDs 22960657, 29781137).
- **Course:** chronic and lifelong, with episodic pseudo-obstruction.
- **Remission:** spontaneous remission is not reported.
- **Critical periods:** prenatal (vesicoamniotic shunting in ~11%, GeneReviews verbatim) and the neonatal period (decisions about surgery and nutrition).
- **Avoidable morbidity:** Unnecessary laparotomies for presumed mechanical obstruction are a recognized hazard. This is inferred from the ~58% abdominal-surgery rate [GR-summary, unverified].

---

## 9. Inheritance and population

- **Inheritance:**
  - Predominantly autosomal dominant. ~73% of probands are de novo (GeneReviews, verbatim). Assia Batzir reports 19/26 [GR-summary].
  - Rare autosomal recessive forms exist (PMIDs 33883208, 33294969).
- **Penetrance — conflicting sources:**
  - GeneReviews says it "appears to be complete" (verbatim).
  - Wangler 2014 Fam34 had an inheriting father with no megacystis but two adult obstruction surgeries (full-text summary). That is variable expressivity rather than non-penetrance.
  - OMIM cites Guze 1999 (PMID 9934973) for "variable expressivity and incomplete penetrance" in pre-molecular familial visceral myopathy [OMIM-summary].
  - **I would not encode incomplete penetrance for ACTG2 specifically without a molecularly confirmed non-penetrant carrier.**
- **Expressivity:** variable, both between and within families (GeneReviews; OMIM-summary "Marked inter- and intrafamilial variability").
- **Germline or parental mosaicism:** families where the variant was absent from parental leukocytes are reported [GR-summary, citing PMIDs 25998219 and 29072330; unverified].
- **Anticipation:** none. **Founder effects:** none reported.
- **Consanguinity:** relevant only to the recessive cases (James 2021: fourth-degree consanguinity).
- **Prevalence or incidence:** not established. About 90 molecularly confirmed individuals had been reported as of the GeneReviews update [GR-summary]. No sex-ratio or ancestry data were retrieved; the cohorts are US, Italian, Australasian and French.

---

## 10. Diagnostics

- **Diagnostic criteria:** "No consensus clinical diagnostic criteria … have been published." Diagnosis requires suggestive findings plus "a heterozygous ACTG2 pathogenic variant" (GeneReviews, verbatim).
- **Genetic testing approach (GeneReviews):**
  - Single-gene ACTG2 sequencing, then deletion/duplication analysis
  - or a multigene panel
  - or exome/genome sequencing
  - Genome sequencing detected the intragenic 187-bp homozygous deletion that the exome approach would likely miss. It was called by Manta, not by CNVnator, and confirmed by MLPA (James 2021).
  - CMA, karyotype, FISH, mtDNA and repeat-expansion testing have no specific role, except to exclude differentials (*TYMP*/MNGIE is in the differential list).
- **Imaging and other tests:**
  - Prenatal ultrasound (megacystis)
  - Contrast enema (microcolon)
  - Upper GI (malrotation)
  - Renal and bladder ultrasound and urodynamics
  - Specific protocols were not retrieved.
- **Pathology:** reduced ACTG2 with intracellular inclusions in the muscularis propria (Lehtonen 2012). Wangler 2014 histology was not verified.
- **Differential diagnosis (GeneReviews Table 3, GR-summary):**
  - *MYH11*, *MYLK*, *LMOD1*, *MYL9* (recessive MMIHS)
  - *ACTA2*, *CHRM3*, *CHRNA3*, *FLNA*, *RAD21*/*SGOL1* (neuropathic CIPO)
  - *EDNRB*/*EDN3*/*SOX10* (Hirschsprung/Waardenburg)
  - *TYMP*
  - Kandler 2020 (PMID 33031641): "Five genes are linked to MMIHS: primarily ACTG2, but also LMOD1, MYH11, MYLK, and MYL9" (search-page snippet).
  - Billon 2020 (PMID 32621347) proposes *PDCL3* as a candidate gene.
- **Screening:** No newborn or population screening exists. Cascade testing of parents is reasonable given dominant inheritance and the possibility of mosaicism. Prenatal and preimplantation testing are possible when the familial variant is known (GeneReviews).

---

## 11. Outcome and prognosis

- **Outcomes by genotype:** Assia Batzir 2020 reports that ACTG2-negative cases "had a more favorable clinical outcome". Within ACTG2-positive cases, poor outcomes ("total parenteral nutrition dependence, death, or transplantation") were "invariably due to one of the arginine missense alleles" (search-engine excerpt of the abstract; re-verify).
- **Outcomes by residue [GR-summary, unverified]:**
  - Arg178: 17/17 poor
  - Arg257: 16/26 (61.5%) poor
  - Arg40: 6/8 favorable
- **Survival:** No survival curves, life-expectancy figures or QoL instruments were retrieved. In Wangler 2014, the Fam13 proband (p.Arg257Cys) died at age 13 (full-text summary).
- **Complications:**
  - TPN-associated liver disease
  - Central line infections and loss of venous access
  - Recurrent UTIs and renal damage
  - Repeated surgery
  - The transplant criteria (liver dysfunction, loss of access, recurrent line infections) are GR-summary.
- **Prognostic factors:** the residue affected (Arg178 > Arg257 > Arg40), and the presence of microcolon or neonatal onset.

---

## 12. Treatment

"Treatment is supportive." GeneReviews notes that specialized centers offer comprehensive TPN management and multivisceral transplantation (verbatim). There is no ACTG2-specific drug, gene therapy or clinical trial; ClinicalTrials.gov was not searched successfully.

| Intervention | NCIT | Basis |
|---|---|---|
| Total parenteral nutrition | NCIT:C29484 (Total Parenteral Nutrition) | GeneReviews |
| Gastrostomy (venting/feeding) | NCIT:C52006 (Gastrostomy) | James 2021 case (full text); a general practice, no trial |
| Ileostomy | NCIT:C15257 (Ileostomy) | James 2021 case (full text) |
| Vesicostomy | NCIT:C15218 (Cystostomy) | Inference from bladder management. No ACTG2-specific source retrieved |
| Clean intermittent catheterization | No NCIT term found | GeneReviews (24/26 lifelong catheterization) |
| Intestinal or multivisceral transplantation | NCIT:C157887 (Intestinal Rehabilitation and Transplant) is the closest; no exact transplant term was found | GeneReviews |
| Prokinetics: prucalopride, erythromycin, neostigmine, pyridostigmine | NCIT:C74386 (Prucalopride), NCIT:C476 (Erythromycin), NCIT:C75024 (Neostigmine), NCIT:C76139 (Pyridostigmine) | **No ACTG2-specific efficacy evidence retrieved.** These are general CIPO practice; a myopathic process may respond less. Model inference only |
| Avoid opioids and other drugs that reduce motility | — | GeneReviews (verbatim) |

There is no pharmacogenomic data. Experimental: none identified.

---

## 13. Prevention

- **Primary:** not applicable.
- **Secondary:**
  - Prenatal recognition of megacystis, followed by maternal-fetal medicine referral (GeneReviews).
  - Molecular confirmation early, to avoid nontherapeutic laparotomy (inference).
- **Tertiary:**
  - Individualized multidisciplinary surveillance (GeneReviews): voiding, urinary tract anatomy and renal function, nutrition, TPN complications.
  - Avoidance of motility-suppressing drugs.
- **Genetic counseling:**
  - Each child of an affected person has a 50% risk.
  - Sibling risk is low but above baseline when the variant is apparently de novo, because of mosaicism.
  - Prenatal testing and PGT are available (GeneReviews).
- **Vaccines and public health:** not applicable.

---

## 14. Other species

No naturally occurring *ACTG2* visceral myopathy in animals was found (OMIA was not queried; gap). Orthologous genes are presumed in NCBITaxon:10090 (Mus musculus) and NCBITaxon:7955 (Danio rerio), but their NCBI Gene IDs were not retrieved. There is no zoonotic relevance.

---

## 15. Model organisms

**Mouse (NCBITaxon:10090)**

- **Actg2^R257C knock-in (Cai 2023, Neurogastroenterol Motil, PMID 36264152; allele Actg2^em1Yiwan, C57BL/6J, MGI listing):**
  - "Actg2R257C heterozygous mutant mice had dilated intestines and bladders."
  - "The functional assay showed a prolonged total time of GI transit and decreased urine spot area."
  - It recapitulates the dominant MMIHS phenotype.
  - IMSR lists no live stock (search result).
- **Actg2^D245G (Zhou 2025, J Pediatr Surg, PMID 40617346):**
  - "Actg2D245G mutant mice exhibited weaker intestinal motility."
  - "G-actin/F-actin ratio analysis indicated impaired actin polymerization."
  - "The Actg2D245G mutation leads to milder disease phenotypes than the Actg2R257C mutation."

**Cellular models (in vitro)**
- Primary human intestinal smooth muscle cells expressing ACTG2^R257C (PMID 32814715)
- Patient-derived and transfected cells (PMIDs 22960657, 24337657, 26647307)

**Zebrafish:** no actg2 disease model was found.

**Limitations:** Mouse lifespan and severity data, microcolon recapitulation, and the bladder histopathology of the mouse models were not retrieved. The Viti 2023 European Forum report (Dig Dis Sci, PMID 37650948, search result) describes animal models as scarce.

---

### Main gaps to close before curation

1. Byte-verify every abstract quote against PubMed.
2. Retrieve GeneReviews Table 2 directly: the TPN %, the microcolon %, and the residue-specific outcomes.
3. Obtain Orphanet, ICD and MeSH identifiers.
4. Check ClinGen gene–disease validity, and whether MONDO handles MONDO:0025986 as a child or a sibling of this entry.
5. Find a primary source for Monies 2017 p.(Arg168*).
6. Find a primary-source basis before encoding incomplete penetrance.

**Sources:**
- [Assia Batzir 2020, PMC7720429](https://pmc.ncbi.nlm.nih.gov/articles/PMC7720429) and [PubMed 31769566](https://pubmed.ncbi.nlm.nih.gov/31769566/)
- [Wangler 2014, PMC3967950](https://pmc.ncbi.nlm.nih.gov/articles/PMC3967950)
- [Thorson 2014, PubMed 24337657](https://pubmed.ncbi.nlm.nih.gov/24337657/)
- [Lehtonen 2012, PubMed 22960657 (mirror)](https://git.lsit.ucsb.edu/publicdata/nih-gov/raw/commit/bd92c530490f55ed2fd68cfd16ea8c327904c65c/pubmed.ncbi.nlm.nih.gov/22960657/index.html)
- [Hashmi 2020, JCI Insight](https://insight.jci.org/articles/view/140604)
- [Halim 2016, HMG PDF](https://academic.oup.com/hmg/article-pdf/25/3/571/18527555/ddv497.pdf)
- [MGI Actg2 R257C allele](https://www.informatics.jax.org/allele/MGI:7593716)
- [GeneReviews NBK299311](https://www.ncbi.nlm.nih.gov/books/NBK299311/) and its [mirror](https://git.lsit.ucsb.edu/publicdata/nih-gov/src/commit/a3492137cada35c1427e5783c176e4344e6cbb56/www.ncbi.nlm.nih.gov/books/NBK299311/index.html%3Freport=reader)
- [OMIM 155310 (mirror)](https://git.lsit.ucsb.edu/publicdata/nih-gov/raw/branch/main/www.ncbi.nlm.nih.gov/omim/155310)
- [MedlinePlus ACTG2](https://medlineplus.gov/genetics/gene/actg2)
- [PanelApp Australia ACTG2](https://panelapp-aus.org/panels/3087/gene/ACTG2/)
- [Viti 2023, Dig Dis Sci](https://link.springer.com/article/10.1007/s10620-023-08066-1)
- [James 2021, PMC8208046](https://pmc.ncbi.nlm.nih.gov/articles/PMC8208046)
- [Milunsky 2017, PMC5610062](https://pmc.ncbi.nlm.nih.gov/articles/PMC5610062)
- Europe PMC REST API (abstracts for PMIDs 22960657, 24337657, 24676022, 31769566, 26647307, 36264152, 26813947, 28422808, 33883208, 33294969, 29781137, 32621347, 33031641, 40617346, 32814715, 40364235)
- EBI OLS4 and HGNC REST (ontology IDs)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 25 |
| Resolved | 23 |
| Unresolved (possible confabulation) | 2 |
| Unverifiable | 0 |
| Quoted claims checked | 5 |
| Quoted claims found in source | 5 |
| Quoted claims **not** found in source | 0 |
| Quoted claims with nothing to check against | 1 |
| References weighed for topical relevance | 23 |
| On topic | 19 |
| Off topic | 0 |

### Unresolved references

These identifiers did not resolve to a record and may be fabricated. A lookup that failed for transport reasons is indistinguishable from one that failed because the record does not exist, so spot-check before acting on them:

- `PMID:36264152` (2 mentions) - Identifier did not resolve to a record
- `DOI:10.1007/s10620-023-08066-1` (2 mentions) - Identifier did not resolve to a record

### Quotes that could not be checked

There was no text to compare these against, so they are neither confirmed nor contradicted:

- `PMID:36264152`: "The Actg2R257C heterozygous variant impairs SMCs contraction by interfering with actin polymerization"
  - Reference did not resolve, so the quote could not be checked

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
| Terms whose name was checked | 54 |
| Terms named correctly | 54 |
| Terms named as a **different** term | 0 |

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `MGI:7593716` (2 mentions)

70 of 72 terms resolved to a current term; the rest could not be looked up either way.