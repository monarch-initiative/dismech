---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2027-01-01T14:47:09.867686'
end_time: '2027-01-01T14:52:07.118260'
duration_seconds: 297.25
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Pseudofolliculitis Barbae
  mondo_id: MONDO:0012865
  category: Dermatologic
  causal_genes: KRT75
  omim_id: OMIM:612318
  synonyms: not recorded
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
  num_turns: 16
  total_cost_usd: 0.9553127450000003
  session_id: eb8eaa02-31d9-4572-8a17-4aebe4e08a2c
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 93
  retrieval_calls: 91
  assistant_text_blocks: 2
citation_count: 5
reference_validation:
  total_references: 16
  verified: 16
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 29
  quotes_valid: 27
  quotes_unsupported: 2
  unsupported_quote_references:
  - PMID:15086549
  - PMID:22226431
  relevance_assessed: 16
  on_topic: 6
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 50
  verified: 34
  not_found: 0
  obsolete: 0
  unverifiable: 13
  confabulation_rate: 0.0
  labels_checked: 25
  labels_matching: 25
  not_configured: 3
  not_configured_terms:
  - OMIM:612318
  - MGI:1923500
  - MGI:3762626
  service_unreachable: 12
  obsolescence_unchecked: 16
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Pseudofolliculitis Barbae
- **MONDO ID:** MONDO:0012865 (if available)
- **Causal gene(s):** KRT75
- **OMIM:** OMIM:612318
- **Synonyms:** not recorded
- **Category:** Dermatologic

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Pseudofolliculitis Barbae** covering all of the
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

I'm looking up the remaining primary citations: the mouse model, laser trials and military data.

# Pseudofolliculitis Barbae (MONDO:0012865; susceptibility gene KRT75; OMIM:612318): disease characteristics report

**How I read the request and what limited it:** Pseudofolliculitis barbae (PFB) is a common, acquired inflammatory skin disease. The only Mendelian-style link is a **susceptibility** (risk) allele in **KRT75**, the gene for keratin 75 (also called K6hf, HGNC:24431). PFB is not a monogenic disease. I therefore treat KRT75 as a risk factor throughout, not as a cause. I could not open the PubMed article pages directly because they were behind a cookie gate. I got the abstracts through NCBI E-utilities, the ontology IDs through EBI OLS4, and the gene and protein data from UniProt O95678 and HGNC. A claim without a citation means I could not retrieve support for it, and I say so where that happens.

---

## 1. Disease information

- **Overview:** The UniProt record for KRT75 (O95678) describes PFB as "a pustular foreign-body inflammatory reaction to ingrown facial and submental hairs after shaving, seen mostly in black males" ([UniProt O95678](https://rest.uniprot.org/uniprotkb/O95678.txt)). Winter et al. 2004 report that "It occurs predominantly in black males, while it is rather rare and usually far less severe in Caucasian males" (PMID 15086549).
- **Identifiers** (from the MONDO cross-references, via OLS4):
  - MONDO:0012865 (Pseudofolliculitis barbae)
  - OMIM:612318 (Pseudofolliculitis barbae, susceptibility to)
  - ICD-10-CM L73.1
  - ICD-11 foundation 336055701
  - MeSH C563016
  - UMLS C0549150
  - MedGen 107807
  - MONDO lists no Orphanet or DOID cross-reference.
- **Synonyms:** PFB. Other names in the literature are "pseudofolliculitis cutis", the broader term used by Jasterzbski & Schwartz 2015 (PMID 25255890), and informal names such as "razor bumps" and "shaving bumps". I did not find a source for the informal names.
- **Data source:** All of this comes from aggregated, disease-level resources and published clinical studies, not from individual patient records.

## 2. Etiology

- **Causal factors:**
  - Shaving, and other close hair removal, of tightly curled hair. The cut hair then re-enters the skin.
  - Ogunbiyi 2019: "Cessation of shaving or removal of the involved hair follicles usually terminates the development of PFB" ([PMC6585396](https://pmc.ncbi.nlm.nih.gov/articles/PMC6585396/), PMID 31354326).
- **Genetic risk factor:**
  - KRT75 p.Ala161Thr, rs2232387. In the helix numbering used by Winter et al. this is "Ala12Thr" of the 1A α-helical segment of K6hf.
  - UniProt: "may increase risk to develop PFB; the variant is disruptive at late stages of filament assembly compromising the aggregation of keratin molecules into intermediate filaments" (VAR_038101, citing PMID 15086549).
  - Winter 2004 concludes that it "represents an additional genetic risk factor for PFB."
  - Effect size, as summarized by Ogunbiyi 2019: "Carriers of the A12T polymorphism… have a six fold increased chance of developing PFB" and "76% of regularly shaving men who carry the A12T polymorphism develop PFB" (PMC6585396).
  - Tightly curled hair is an inherited trait and the main host risk factor. I found no GWAS data for PFB.
- **Environmental and demographic risk factors:**
  - **Shaving frequency and closeness.** Military clean-shaven policies are a major driver. Garcia-Zuazaga 2003: "In the armed forces, PFB represents a real challenge for both the physician and the patient" (PMID 12901468).
  - **Male sex and African ancestry.**
  - **In women:** hirsutism or hyperandrogenism, including polycystic ovary syndrome (PCOS). Ogunbiyi 2019: "Although facial PFB is uncommon in women, its prevalence is increased in those with hirsutism due to PCOS" (PMC6585396).
- **Protective factors:**
  - Not shaving (growing a beard), or permanently removing the follicle with laser (PMC6585396).
  - I found no data on protective genetic variants.
- **Gene–environment interaction:**
  - The KRT75 risk allele shows its effect mainly in men who shave regularly (the 76% figure above applies to "regularly shaving men").
  - This is a textbook gene × behaviour interaction. No formal interaction statistics were retrieved, and CTD has no entry I could verify.

## 3. Phenotypes

| Phenotype | HPO term | Type | Notes and evidence |
|---|---|---|---|
| Inflammatory papules in the beard and neck | HP:0200034 (Papule) | Sign | Core lesion. Papule counts are the primary trial endpoint (PMID 12140474, 15228130) |
| Pustules | HP:0200039 (Pustule) | Sign | Described as "pustular foreign-body inflammatory reaction" (UniProt) |
| Folliculitis-like inflammation | HP:0025084 (Folliculitis) | Sign | The lesions are pseudo-follicular (a foreign-body reaction, not infection) |
| Post-inflammatory hyperpigmentation | HP:0000953 (Hyperpigmentation of the skin) | Sign | "Post-inflammatory hyperpigmentation is a common complication in darker skin" (PMC6585396). Dyspigmentation fell 59.5% after laser treatment (PMID 19076188) |
| Keloids | HP:0010562 (Keloids) | Complication | "Keloids have also been known to develop after the onset of PFB, giving rise to extensive unsightly scars" (PMID 31354326) |
| Scarring | HP:0100699 (Scarring) | Complication | Same source |
| Pruritus | HP:0000989 (Pruritus) | Symptom | Itching was also a laser side effect (PMID 14725660). Frequency in PFB itself was not retrieved |
| Pain or tenderness | HP:0012531 (Pain) | Symptom | Not quantified in the retrieved sources |
| Erythema | HP:0010783 (Erythema) | Sign | Not quantified |
| Curly hair (predisposing trait) | HP:0002212 (Curly hair) | Trait | Host predisposition |
| Hirsutism (in affected women) | HP:0001007 (Hirsutism) | Associated | PMC6585396 |
| Ingrown hair | No HPO term found | Sign | Pathognomonic lesion |

- **Onset:** After shaving begins, which means post-pubertal adolescence or adulthood.
- **Severity:** Varies from mild to severe. "~5 million blacks have severe PFB in the USA" (PMC6585396).
- **Course:** Chronic and recurring while shaving continues.
- **Quality of life:** No EQ-5D, SF-36 or DLQI studies were retrieved. The documented occupational impact comes from the US Air Force: "Shaving waivers were associated with a longer time to promotion (P = .0003)" (PMID 34226933).

## 4. Genetic and molecular information

- **Gene:** KRT75, HGNC:24431. Approved name "keratin 75"; also called K6HF or KB18. It is a type II hair follicle keratin located at 12q13.13.
  - UniProt tissue expression: specifically in the hair follicle companion layer and in medullated hairs, and in the nail bed (O95678).
- **Variant:** rs2232387, c.? (p.Ala161Thr). It is a missense variant, inherited through the germline, and acts as a susceptibility (risk) allele rather than a pathogenic one. I did not retrieve a ClinVar classification or a gnomAD allele frequency. Winter 2004 describes the single-nucleotide polymorphism as "unusual".
- **Functional consequence:** Disrupted assembly of keratin intermediate filaments at late stages (UniProt, PMID 15086549). This fits a dominant-interfering (dominant-negative-like) effect. That label is my inference; the paper does not formally classify it.
- **Other KRT75 phenotypes:** A different variant, p.Glu337Lys, causes loose anagen hair syndrome (MIM 600628; UniProt). In mice, a dominant Krt75 mutation gives pachyonychia congenita-like defects (PMID 17851587).
- **Modifier genes, epigenetics, chromosomal abnormalities:** None reported or retrieved.

## 5. Environmental information

- **Main exposure:** Mechanical hair removal. This means close shaving, especially against the grain, and plucking. Military grooming standards make the exposure more intense (PMID 12901468, 34226933).
- **Infectious agents:** Not causal. The inflammation is a foreign-body reaction. Antibiotics such as benzoyl peroxide/clindamycin are used as adjuncts (PMID 15228130).
- **Lifestyle:** No data were retrieved on smoking, diet or similar factors.

## 6. Mechanism and pathophysiology

**Ordered causal chain:**

1. An inherited, tightly curled hair shaft, with or without the KRT75 p.Ala161Thr allele, **leads to** a weaker or abnormally shaped hair. *This step is inferred:* UniProt and Winter 2004 show the variant disrupts filament assembly in the companion layer, which anchors the inner root sheath. The link to altered shaft shape or curvature has not been demonstrated.
2. Close shaving **results in** a short hair with a sharp, bevelled tip.
3. The sharp tip re-enters the skin by one of two routes:
   - **3a. Extrafollicular penetration:** the curling hair grows back into the skin "a few millimeters away from the follicle" (PMC6585396).
   - **3b. Transfollicular penetration:** the hair pierces "the follicular wall below the skin" (PMC6585396).
4. The hair in the dermis **triggers** a foreign-body inflammatory reaction. Histology shows "polymorphonuclear cellular aggregation around the penetrating shaft", and "Dermal penetration leads to a more severe inflammatory reaction" (PMC6585396).
5. This inflammation **results in** papules and pustules.
6. Repeated inflammation in pigmented skin **leads to** two downstream effects:
   - **6a.** Post-inflammatory hyperpigmentation, through melanocyte activation (the cellular step is inferred).
   - **6b.** Fibroblast-driven scarring and keloids in predisposed people (PMC6585396; the cellular step is inferred).
7. Stopping shaving, or removing the follicle, **breaks the chain** (PMC6585396).

**Supporting detail:**

- **Pathways and GO terms:** GO:0045095 (keratin filament); GO:0045104 (intermediate filament cytoskeleton organization); GO:0031424 (keratinization); GO:0001942 (hair follicle development); GO:0042633 (hair cycle); GO:0006954 (inflammatory response); GO:0030593 (neutrophil chemotaxis). The neutrophil chemotaxis term is inferred from the polymorphonuclear infiltrate.
- **Cell types:**
  - CL:0000312 (keratinocyte) and CL:0002559 (hair follicle cell), for the companion layer. CL has no companion-layer-specific term.
  - CL:0000775 (neutrophil), CL:0000235 (macrophage), CL:0000647 (multinucleated giant cell). These are inferred from the foreign-body reaction and were not specifically reported in the retrieved abstracts.
  - CL:0000148 (melanocyte), CL:0000057 (fibroblast).
- **Omics, single-cell and spatial data:** None were found for PFB.

## 7. Anatomical structures

- **Primary sites:**
  - UBERON:0002073 (hair follicle), UBERON:0002074 (hair shaft)
  - UBERON:0005941 (hair inner root sheath). The companion layer is described within its definition.
  - UBERON:0002067 (dermis)
- **Body sites:** UBERON:0010167 (beard), UBERON:1000021 (skin of face), UBERON:0001417 (skin of neck). The submental and mandibular regions are typical (PMID 14725660). Other shaved areas can be affected ("pseudofolliculitis cutis", PMID 25255890).
- **Subcellular:** The keratin intermediate filament cytoskeleton, GO:0045095 (keratin filament).
- **Lateralization:** Bilateral, following the distribution of shaved areas. This is inferred.

## 8. Temporal development

- **Onset:** Adolescence or adulthood, after regular shaving starts. Onset is gradual as shaving continues.
- **Course:** Chronic and relapsing while shaving continues. It goes away when shaving stops (PMC6585396).
- **Remission with treatment:**
  - Laser gives lasting improvement, often after "3–7 sessions" (PMC6585396).
  - Low-fluence laser gives only "significant temporary reduction" (PMID 19076188).
- **No formal staging system** was found.

## 9. Inheritance and population

- **Prevalence:**
  - "The current incidence of PFB is unknown" (PMC6585396).
  - 45–83% in Black men who shave regularly: "It is estimated that PFB affects 45% to 83% of black men who shave regularly" (PMID 15228130). This figure comes from US Army recruits and soldiers (PMC6585396).
  - Perricone 1993 reports an "incidence of over 50 percent in black men" (PMID 8261811).
- **Inheritance:** Multifactorial. OMIM lists it as a susceptibility phenotype. The KRT75 allele has incomplete penetrance, about 76% in men who shave regularly (PMC6585396).
- **Features not applicable to this disease:** Anticipation, mosaicism, founder effects and consanguinity were not applicable or not reported. Carrier frequency of rs2232387 was not retrieved.
- **Populations:**
  - Men of sub-Saharan African descent: "most common in men of sub-Saharan African lineage, but can occur in men and women of many different ethnicities" (PMID 25255890).
  - Men of Asian descent are also at higher risk (PMC6585396).
- **Sex:** Mostly male. Affected women have "a higher prevalence of hyperandrogenism" (PMC6585396).

## 10. Diagnostics

- **Diagnosis is clinical:** papules and pustules with ingrown hairs in shaved areas. No standardized criteria were found.
- **Biopsy:** Rarely needed. It shows a polymorphonuclear foreign-body reaction around the penetrating shaft. "This transfollicular penetration can be verified by histology" (PMC6585396).
- **Genetic testing:** No clinical role. KRT75 genotyping has been used for research only.
- **No biomarkers, imaging or omics-based diagnostics** are in use.
- **Differential diagnosis:** Bacterial folliculitis (sycosis barbae), tinea barbae, acne vulgaris and acne keloidalis nuchae. These come from general dermatology knowledge; I did not retrieve a source for them.
- **Screening:** Not applicable.

## 11. Outcome and prognosis

- **Mortality:** None; the disease does not affect life expectancy.
- **Morbidity:**
  - Hyperpigmentation, keloids and scarring (PMID 31354326).
  - Occupational and career effects: "64.18% of those in the waiver group were Black/African-American despite only being 12.85% of the study cohort" (PMID 34226933).
- **Recovery:** Good if shaving stops or the follicles are destroyed.
- **No validated prognostic biomarkers** were found.

## 12. Treatment

- **Overall:** "Topical therapies are currently the mainstay treatment". Laser hair removal is a possible long-term option, but more data on long-term efficacy are needed (Dalia 2023, PMID 36840647).

- **Behavioural (first line):**
  - Stop shaving, or change shaving technique (PMC6585396).
  - NCIT has no suitable term for shaving as a procedure.

- **Topical drugs:**
  - **Glycolic acid** (CHEBI:17497, glycolic acid): "over a 60 percent reduction in lesions on the treated side" in "two placebo-controlled trials in thirty-five adult men" (PMID 8261811).
  - **Benzoyl peroxide 5% / clindamycin 1% gel** (CHEBI:82405, Benzoyl peroxide; CHEBI:3745, clindamycin): multicentre, double-blind pilot trial. Papule and pustule counts fell "38.2% at week 2 to 63.9% at week 10" (PMID 15228130).
  - **Other adjuncts:** Tretinoin (CHEBI:15367, all-trans-retinoic acid), topical corticosteroids such as hydrocortisone (CHEBI:17650, cortisol; NCIT:C29505, Topical Corticosteroid), keratolytics such as salicylic acid (CHEBI:16914, salicylic acid) and chemical peels (NCIT:C93203, Chemical Peel), and antibiotics (CHEBI:50845, doxycycline; CHEBI:50694, minocycline). PMC6585396 supports these only as a class: "Topical steroids, retinoic acid, keratolytics, and antibiotics are useful adjuncts." I did not retrieve drug-specific trials.
  - **Eflornithine** (CHEBI:41948, eflornithine), combined with laser. In a randomized, double-blind trial of 27 men, at 16 weeks the "eflornithine side had a median hair reduction of 99.5%… whereas the placebo side had an 85.0%… P less than .001" (PMID 22226431).

- **Laser** (NCIT:C15466, Laser Therapy):
  - "Definitive therapy involves the removal of the hair follicle using lasers" (PMC6585396). Bridgeman-Shah 2004 says laser "has enabled cure for the first time" (PMID 15113283).
  - **Long-pulsed Nd:YAG, skin types IV–VI:** "Mean papule counts after 90 days were 6.95 and 1.0 for the control and treatment sites" (Ross 2002, PMID 12140474).
  - **Nd:YAG, skin types V–VI (20 subjects):** Side effects were "transient hyperpigmentation, transient hypopigmentation, mild erythema, and itching" (PMID 14725660).
  - **Low-fluence 1,064 nm:** papule count fell 91.2% (PMID 19076188).
  - **Access:** Laser can be expensive and is coded as a cosmetic procedure, which limits access (reported in review-level search results).

- **Clinical trials:**
  - NCT04403282, topical eflornithine versus placebo: terminated after 9 participants ([ClinicalTrials.gov](https://clinicaltrials.gov/study/NCT04403282)).
  - No gene, cell, RNA or immunotherapy exists for PFB, and none is relevant.
- **Pharmacogenomics:** None.

## 13. Prevention

- **Primary prevention:** Avoid close shaving. Other options are beard growth, clippers that leave stubble, and shaving with the grain (PMC6585396; the technique specifics were not individually sourced).
- **Secondary and tertiary prevention:** Treat early to prevent hyperpigmentation and keloids. Laser removes follicles permanently.
- **Public health and policy:** Shaving waivers and grooming policy in the military (PMID 34226933).
- **Not applicable:** vaccines, population screening and genetic counselling.

## 14. Other species

- No naturally occurring PFB in animals was found.
- KRT75 has an ortholog in mouse, NCBITaxon:10090 (Mus musculus), gene Krt75 (MGI:1923500). Its NCBI Gene ID was not retrieved.

## 15. Model organisms

- **Krt75 knock-in mouse:**
  - Allele Krt75^tm1Der, a deletion of the conserved asparagine at N159 in the helix initiation peptide (Chen et al. 2008, PMID 17851587; [MGI](https://www.informatics.jax.org/allele/MGI:3762626)).
  - "Mice expressing this mutant form of Krt75 developed hair and nail defects resembling PC [pachyonychia congenita]."
  - The authors say the model "provides in vivo evidence for the critical roles played by Krt75" in hair and nail.
- **Limitations:** The model does not reproduce PFB. It has no shaving-induced pseudofolliculitis, and it carries a severe structural mutation rather than the subtle A161T polymorphism.
- **No PFB-specific animal or in vitro model** was found.

---

### Key sources
- Winter et al. 2004, J Invest Dermatol, PMID 15086549
- Ogunbiyi 2019, Clin Cosmet Investig Dermatol, PMID 31354326, https://pmc.ncbi.nlm.nih.gov/articles/PMC6585396/
- Dalia et al. 2023, Clin Exp Dermatol, PMID 36840647
- Jasterzbski & Schwartz 2015, Br J Dermatol, PMID 25255890
- Perricone 1993, Cutis, PMID 8261811
- Cook-Bolden et al. 2004, Cutis, PMID 15228130
- Xia et al. 2012, J Am Acad Dermatol, PMID 22226431
- Ross et al. 2002, J Am Acad Dermatol, PMID 12140474
- Weaver & Sagaral 2003, Dermatol Surg, PMID 14725660
- Schulze et al. 2009, Dermatol Surg, PMID 19076188
- Ritchie et al. 2023, Mil Med, PMID 34226933
- Garcia-Zuazaga 2003, Mil Med, PMID 12901468
- Bridgeman-Shah 2004, Dermatol Ther, PMID 15113283
- Crutchfield 1998, Cutis, PMID 9640558
- Chen et al. 2008, J Invest Dermatol, PMID 17851587
- UniProt O95678: https://rest.uniprot.org/uniprotkb/O95678.txt
- HGNC:24431
- EBI OLS4 (ontology IDs)
- MSD Manual: https://www.msdmanuals.com/professional/dermatologic-disorders/hair-disorders/pseudofolliculitis-barbae

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 16 |
| Resolved | 16 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 29 |
| Quoted claims found in source | 27 |
| Quoted claims **not** found in source | 2 |
| References weighed for topical relevance | 16 |
| On topic | 6 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:15086549` *(abstract only)*: "may increase risk to develop PFB; the variant is disruptive at late stages of filament assembly compromising the aggregation of keratin molecules into intermediate filaments"
  - closest text in source: "Through a family study and a large-scale investigation of randomly sampled PFB-affected and -unaffected individuals, this study demonstrates that an unusual single-nucleotide polymorphism, which gives rise to a disruptive Ala12Thr substitution in the 1A alpha-helical segment of the companion layer-specific keratin K6hf of the hair follicle, is partially responsible for the phenotypic expression and represents an additional genetic risk factor for PFB."
- `PMID:22226431` *(abstract only)*: "eflornithine side had a median hair reduction of 99.5%… whereas the placebo side had an 85.0%… P less than .001"
  - closest text in source: "At 16 weeks, the eflornithine side had a median hair reduction of 99.5% from baseline (range 48.5%-100.0%), whereas the placebo side had an 85.0% median hair reduction from baseline (range 50.5%-94.5%), P less than .001"

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 50 |
| Resolved | 34 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 13 |
| Not in the configured ontologies | 3 |
| Terms whose name was checked | 25 |
| Terms named correctly | 25 |
| Terms named as a **different** term | 0 |

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `OMIM:612318` (2 mentions), reported as "Pseudofolliculitis barbae, susceptibility to"
- `MGI:1923500` (1 mention)
- `MGI:3762626` (2 mentions)

### Terms the ontology service could not be reached for

12 term(s) could not be checked because the ontology service was unreachable (a timeout, 5xx, 408 or 429), not because anything looks wrong with them. Re-run when the service is reachable -- the label cache resumes, so only the unresolved terms are retried:

- `HP:0200034` (1 mention)
- `HP:0000953` (1 mention)
- `HP:0002212` (1 mention)
- `GO:0045095` (2 mentions)
- `GO:0031424` (1 mention)
- `CL:0000312` (1 mention)
- `CL:0000235` (1 mention)
- `CL:0000647` (1 mention)
- `UBERON:0002067` (1 mention)
- `CHEBI:3745` (1 mention)
- `CHEBI:50694` (1 mention)
- `NCIT:C15466` (1 mention)

### Terms whose obsolescence could not be checked

16 term(s) resolved, so they exist, but the ontology service was unreachable for the deprecation check -- treat their obsolescence as unknown rather than clean, and re-run to confirm:

- `MONDO:0012865` (2 mentions)
- `HP:0200039` (1 mention)
- `HP:0100699` (1 mention)
- `HP:0012531` (1 mention)
- `HP:0010783` (1 mention)
- `HP:0001007` (1 mention)
- `CL:0002559` (1 mention)
- `CL:0000148` (1 mention)
- `UBERON:0002073` (1 mention)
- `UBERON:0005941` (1 mention)
- `UBERON:1000021` (1 mention)
- `CHEBI:82405` (1 mention)
- `CHEBI:15367` (1 mention)
- `CHEBI:17650` (1 mention)
- `CHEBI:16914` (1 mention)
- `CHEBI:50845` (1 mention)

34 of 50 terms resolved to a current term; the rest could not be looked up either way.