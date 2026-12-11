---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-10T15:21:24.503123'
end_time: '2026-12-10T15:27:18.665869'
duration_seconds: 354.16
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Oesophagostomiasis
  mondo_id: MONDO:0005880
  category: Infectious Disease
  causal_genes: not recorded
  omim_id: not recorded
  synonyms: Oesophagostomum disease or disorder; Oesophagostomum infectious disease;
    Oesophagostomum caused disease or disorder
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
  web_search_requests: 3
  num_turns: 12
  total_cost_usd: 0.88982154
  session_id: 4f92b120-5023-441f-a7b0-e82e33313f4b
  stop_reason: end_turn
  permission_denials: 3
  denied_tools:
  - Bash
  tool_calls: 79
  retrieval_calls: 76
  assistant_text_blocks: 5
citation_count: 6
reference_validation:
  total_references: 44
  verified: 43
  not_found: 1
  unverifiable: 0
  confabulation_rate: 0.023
  quotes_checked: 35
  quotes_valid: 33
  quotes_unsupported: 2
  unsupported_quote_references:
  - PMID:4258523
  - PMID:16332292
  quotes_not_checkable: 1
  relevance_assessed: 43
  on_topic: 34
  unresolved_references:
  - PMID:26451592
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 48
  verified: 48
  not_found: 0
  obsolete: 0
  unverifiable: 0
  confabulation_rate: 0.0
  labels_checked: 44
  labels_matching: 41
  labels_variant: 3
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Oesophagostomiasis
- **MONDO ID:** MONDO:0005880 (if available)
- **Causal gene(s):** not recorded
- **OMIM:** not recorded
- **Synonyms:** Oesophagostomum disease or disorder; Oesophagostomum infectious disease; Oesophagostomum caused disease or disorder
- **Category:** Infectious Disease

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Oesophagostomiasis** covering all of the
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

Still gathering sources. The older papers on human cases from Togo and Ghana (1991–2005) are not in the first batch of PubMed results, so I'm getting the rest.

The re-run returned 76 more PMIDs. I'll fetch them in batches of 10 or fewer, plus one batch to verbatim-confirm the four PMIDs you named.

The coordinator's re-run is complete. All 76 new PMIDs were fetched verbatim in batches of 10 or fewer, and the four named PMIDs were confirmed verbatim. Quotes are kept under 125 characters because the source is non-preapproved.

**Search and fetch**
- esearch with `retstart=80&retmax=80` (HTTP 200): Count 156, RetMax 76, so the full remainder came back.
- New PMIDs, in order: 16979192, 16903105, 16730763, 16534810, 16518612, 16488032, 16388688, 16359413, 16332292, 16174419, 15837353, 15727072, 15706587, 15550259, 15306716, 15228719, 15099809, 14677258, 12967050, 12518861, 12474047, 12144769, 11578097, 11570557, 11555440, 11499836, 11491001, 11418875, 11316472, 11247903, 11235558, 10955699, 10936571, 10897362, 10827871, 10817053, 10704596, 10674676, 10628701, 10501618, 10424472, 10322330, 10205804, 9846616, 9760061, 9379311, 9232615, 15275382, 8560587, 8560586, 7943579, 8249074, 8509618, 8465409, 1469913, 1449277, 1575294, 2035755, 2092354, 2794459, 15463216, 2617588, 3214503, 7283017, 483367, 303170, 913312, 558103, 1189798, 4274598, 4681757, 4258523, 5282968, 13671313, 13585051, 18145506.
- Non-human or unrelated records were skipped.

**Verbatim confirmations of your four PMIDs**
- **17054758**: Ziem JB, Magnussen P, Olsen A, Horton J, Asigri VL, Polderman AM. Trop Med Int Health 2006 Nov;11(11):1764-72. "Impact of repeated mass treatment on human Oesophagostomum and hookworm infections in northern Ghana." Quotes: "At baseline, O. bifurcum and hookworm prevalences were 53.0% and 86.9%, respectively (n=1011)." / "prevalences decreased significantly to 5.4% for O. bifurcum and 36.8% for hookworm".
- **17054757**: Ziem JB, Olsen A, Magnussen P, Horton J, Spannbrucker N, Yelifari L, Nana Biritwum K, Polderman AM. Trop Med Int Health 2006 Nov;11(11):1759-63. "Annual mass treatment with albendazole might eliminate human oesophagostomiasis from the endemic focus in northern Ghana." Quotes: "reduction of Oesophagostomum prevalence from about 20% pre-intervention to less than 1%" / "hookworm prevalence went down from 70% to approximately 15%". The intervention was albendazole-ivermectin, per the abstract.
- **17978072**: Verweij JJ, Brienen EA, Ziem J, Yelifari L, Polderman AM, Van Lieshout L. Am J Trop Med Hyg 2007 Oct;77(4):685-90. "Simultaneous detection and quantification of Ancylostoma duodenale, Necator americanus, and Oesophagostomum bifurcum in fecal samples using multiplex real-time PCR." Quote: "fecal samples from an area in Ghana where human infections with all 3 nematode species are endemic (N = 339)". It is a diagnostic study with no treatment figures.
- **37624869**: Ilík V et al. PLoS Negl Trop Dis 2023 Aug 25;17(8):e0011499. "High diversity and sharing of strongylid nematodes in humans and great apes co-habiting an unprotected area in Cameroon." Quote: "Necator and Oesophagostomum were the most prevalent genera". The abstract gives no human Oesophagostomum prevalence figure.

**Your named list, verbatim**
- **Polderman 1991**: PMID 2035755. Polderman AM, Krepel HP, Baeta S, Blotkamp J, Gigase P. Am J Trop Med Hyg 1991 Mar;44(3):336-44. "Oesophagostomiasis, a common infection of man in northern Togo and Ghana." Quotes: "It was over 30% in seven villages out of the 15 villages surveyed." / "Anthelmintic treatment resulted in the evacuation of adult males and females of O. bifurcum."
- **Gigase 1987**: not found in any fetched record. Gigase appears only as a co-author of PMID 2035755.
- **Storey 2001, ultrasound**: PMID 11418875. Storey PA, Spannbrucker N, Yelifari L, Dery G, Magnussen P, Doehring E, Polderman AM. Clin Infect Dis 2001 Jul 15;33(2):166-70. "Ultrasonographic detection and assessment of preclinical oesophagostomum bifurcum-induced colonic pathology." Quote: "Anechogenic colonic lesions with posterior wall enhancement were observed in 71 (54.2%) of 131" (the abstract continues "and 57 (24.5%) of 233 persons from the villages of endemicity").
- **Storey 2001, progression**: PMID 11491001. Storey PA, Steenhard NR, Van Lieshout L, Anemana S, Magnussen P, Polderman AM. Trans R Soc Trop Med Hyg 2001 May-Jun;95(3):295-9. "Natural progression of Oesophagostomum bifurcum pathology and infection in a rural community of northern Ghana." Quotes: "Of the 299 individuals in the study group, 28% had colonic pathology at recruitment" / "Almost half (49%) of the study group had colonic nodules at least once during the year".
- **Storey 2001, albendazole in children**: PMID 11235558. Storey PA, Bugri S, Magnussen P, Polderman AM. Ann Trop Med Parasitol 2001 Jan;95(1):87-95. "The effect of albendazole on Oesophagostomum bifurcum infection and pathology in children from rural northern Ghana." Quotes: "Treatment reduced the prevalence, number, size and half-life of the ultrasound-visible nodules" / "Approximately 2% of those affected progress to clinical oesophagostomiasis if left untreated."
- **Storey 2000, clinical**: PMID 10897362. Storey PA, Faile G, Hewitt E, Yelifari L, Polderman AM, Magnussen P. Trans R Soc Trop Med Hyg 2000 Mar-Apr;94(2):177-82. "Clinical epidemiology and classification of human oesophagostomiasis." Quotes: "We report on 156 cases of oesophagostomiasis presenting in 1996-98 to Nalerigu hospital" / "Multinodular disease (13% of the cases) results from hundreds of pea-sized nodules".
- **Storey 2000, ultrasound diagnosis**: PMID 10817053. Storey PA, Anemana S, van Oostayen JA, Polderman AM, Magnussen P. Br J Radiol 2000 Mar;73(867):328-32. "Ultrasound diagnosis of oesophagostomiasis." No numbers in the abstract.
- **Storey 2001, Gut letter**: PMID 11247903. Gut 2001 Apr;48(4):565-6. "Ultrasound appearance of preclinical Oesophagostomum bifurcum induced colonic pathology." The record has no abstract, only a DOI.
- **Storey 2002, ultrasound reliability**: PMID 12518861. Storey PA, Spannbrucker N, Agongo EA, van Lieshout L, Zeim JP, Magnussen P, Polderman AM, Doehring E. Am J Trop Med Hyg 2002 Dec;67(6):680-3. "Intraobserver and interobserver variation of ultrasound diagnosis of Oesophagostomum bifurcum colon lesions." Quote: "The kappa statistics for the prevalence observations in the three studies were 0.82, 0.87, and 0.81".
- **Krepel 1992, epidemiology**: PMID 1449277. Krepel HP, Baeta S, Polderman AM. Ann Trop Med Parasitol 1992 Jun;86(3):289-300. "Human Oesophagostomum infection in northern Togo and Ghana: epidemiological aspects." Quotes: "In a regional survey, O. bifurcum infection appeared to occur in 38 of 43 villages." / "The highest prevalences (up to 59%) occurred mostly in small isolated villages".
- **Krepel 1992, egg production**: PMID 1575294. Krepel HP, Polderman AM. Am J Trop Med Hyg 1992 Apr;46(4):469-72. "Egg production of Oesophagostomum bifurcum, a locally common parasite of humans in Togo." Quotes: "The median worm burden was 81 (range 12-300) per person." / "The calculated median egg production was 33.7 egg/gram of feces per female worm."
- **Krepel 1993, treatment**: PMID 8465409. Krepel HP, Haring T, Baeta S, Polderman AM. Trans R Soc Trop Med Hyg 1993 Jan-Feb;87(1):87-9. "Treatment of mixed Oesophagostomum and hookworm infection: effect of albendazole, pyrantel pamoate, levamisole and thiabendazole." Quote: "Of the anthelmintics tested, albendazole was most effective against both parasites." No numbers.
- **Krepel 1995, reinfection**: PMID 8560587. Krepel HP, Baeta S, Kootstra C, Polderman AM. Trop Geogr Med 1995;47(4):160-3. "Reinfection patterns of Oesophagostomum bifurcum after anthelmintic treatment." Quote: "Transmission of Oesophagostomum infection appeared to be limited to the rainy season". No numbers.
- **Krepel 1995, coprocultures**: PMID 8560586. Krepel HP, van der Velde EA, Baeta S, Polderman AM. Trop Geogr Med 1995;47(4):157-9. Quote: "Spearman rank correlation test, r = 0.74, p < 0.01". This is an egg count vs larval count correlation.
- **Pit 1999, distribution in Togo**: PMID 10674676. Pit DS, Rijcken FE, Raspoort EC, Baeta SM, Polderman AM. Am J Trop Med Hyg 1999 Dec;61(6):951-5. "Geographic distribution and epidemiology of Oesophagostomum bifurcum and hookworm infections in humans in Togo." Quotes: "We estimate that more than a 100,000 people in Togo are infected with O. bifurcum" / "Women were infected with O. bifurcum more often than men".
- **Pit 1999, diagnosis**: PMID 10205804. Pit DS, De Graaf W, Snoek H, De Vlas SJ, Baeta SM, Polderman AM. Parasitology 1999 Mar;118(Pt 3):283-8. Quote: "The sensitivity of duplicate coprocultures from a single stool sample was found to be above 90%".
- **Pit 2000, larval survival**: PMID 10827871. Pit DS, Blotkamp J, Polderman AM, Baeta S, Eberhard ML. Ann Trop Med Parasitol 2000 Mar;94(2):165-71. Quote: "93% of the O. bifurcum L3 frozen for 24 h at -15 degrees C regained motility".
- **Pit 2000 (immunology, borderline)**: PMID 10955699, Allergy 2000. About maternal helminth priming in neonates, not infection prevalence. PMID 11570557 (Parasitol Res 2001) is a co-infection serology study with no numbers.
- **Blotkamp 1993**: PMID 8509618. Blotkamp J, Krepel HP, Kumar V, Baeta S, Van't Noordende JM, Polderman AM. J Helminthol 1993 Mar;67(1):49-61. "Observations on the morphology of adults and larval stages of Oesophagostomum sp. isolated from man in northern Togo and Ghana." Quote: "Infection with Oesophagostomum sp. appears to be extremely common in man in northern Togo and Ghana."
- **Anthony**: only PMID 4258523 matched. Anthony PP, McAdam IW. Gut 1972 Jan;13(1):8-16. "Helminthic pseudotumours of the bowel: thirty-four cases of helminthoma." Quote: "34 cases from Uganda are reviewed". This is a clinical series of 34 Ugandan cases. Please confirm this is the Anthony paper you meant.
- **Gasser**: Gasser RB, de Gruijter JM, Polderman AM. Parasitology 2006 Apr;132(Pt 4):453-60 (PMID 16332292). Review on human and primate O. bifurcum. Quote: "Currently, it is estimated that 0.25 million people are infected with this nematode". Also PMID 10424472 (Gasser RB et al., Electrophoresis 1999): human and Mona monkey O. bifurcum, no numbers.
- **Polderman "review" (mismatch)**: the Parasitol Today review titled "Oesophagostomum infections in humans" is PMID 15275382, by Polderman AM and Blotkamp J, Parasitol Today 1995 Dec;11(12):451-6, not 1999. Quote: "In those areas, prevalences of infection are high and morbidity is significant." PMID 10322330 is a different 1999 Parasitol Today piece: Polderman AM, Anemana SD, Asigri V, "Human oesophagostomiasis: a regional public health problem in Africa." No abstract.
- **de Gruijter 2005**: PMID 15727072. de Gruijter JM, Gasser RB, Polderman AM, Asigri V, Dijkshoorn L. Parasitology 2005 Feb;130(Pt 2):229-37. "High resolution DNA fingerprinting by AFLP to study the genetic variation among Oesophagostomum bifurcum" from human and non-human primates. Quote: "Cluster analysis revealed 4 genetically distinct groups". Also PMID 15306716 (2004, RAPD): "O. bifurcum from humans was genetically distinct from O. bifurcum from the Mona and Patas monkeys".
- **Ziem 2005, nodular pathology**: PMID 15837353. Ziem JB, Spannbrucker N, Magnussen P, Olsen A, Amon-Kotey DN, Frenzel K, Nang-Beifubah A, Westendorp RG, Polderman AM. Trans R Soc Trop Med Hyg 2005 Jun;99(6):417-22. Quotes: "In stool cultures, 44% had detectable third-stage O. bifurcum larvae present." / "In 34% of the samples, nodules were detected along the colon wall".
- **Ziem 2004, albendazole**: PMID 15228719. Ziem JB, Kettenis IM, Bayita A, Brienen EA, Dittoh S, Horton J, Olsen A, Magnussen P, Polderman AM. Ann Trop Med Parasitol 2004 Jun;98(4):385-90. "The short-term impact of albendazole treatment on Oesophagostomum bifurcum and hookworm infections in northern Ghana." Quotes: "albendazole treatment led to a cure 'rate' of 79.0%" / "coprocultures indicated cure 'rates' of 98.0% for O. bifurcum".
- **Ziem 2006, mass treatment with ultrasound**: PMID 16730763. Ziem JB, Spannbrucker N, Olsen A, Magnussen P, Diederen BM, Horton J, Polderman AM. Trans R Soc Trop Med Hyg 2006 Aug;100(8):760-6. "Mass treatment with albendazole reduces the prevalence and severity of Oesophagostomum-induced nodular pathology in northern Ghana." Quotes: "from 52.6% (361/686) pre treatment to 5.2% (22/421) 1 year later" / "the morbidity marker of ultrasound-detectable nodules declined from 38.2% to 6.2%".
- **Ziem 2006, distribution**: PMID 16388688. Ziem JB, Olsen A, Magnussen P, Horton J, Agongo E, Geskus RB, Polderman AM. Parasitology 2006 Apr;132(Pt 4):525-34. "Distribution and clustering of Oesophagostomum bifurcum and hookworm infections in northern Ghana." Quotes: "Human Oesophagostomum infections are locally common in northern Ghana." / "Subjects infected with hookworm had a 5-fold higher risk of being infected with O. bifurcum."
- **Yelifari 2005 (related distribution study)**: PMID 15550259. Yelifari L, Bloch P, Magnussen P, van Lieshout L, Dery G, Anemana S, Agongo E, Polderman AM. Trans R Soc Trop Med Hyg 2005 Jan;99(1):32-8. Quote: "The overall prevalence was 10.2, 50.6 and 11.6% for the three nematodes, respectively."
- **Verweij 2000 and 2001 (PCR)**: PMID 10704596 (Int J Parasitol 2000): "a sensitivity of 94.6% and a specificity of 100%". PMID 11555440 (TMIH 2001): "Oesophagostomum bifurcum-PCR was positive in 57 of 61 faecal samples".
- **Bogers 2001 (clinical histology)**: PMID 11499836. Virchows Arch 2001 Jul;439(1):21-6. Quote: "we present 13 new cases of human oesophagostomiasis".
- **Other human case reports**: PMID 3214503 (Pagès 1988): "28 cases of pseudotumors of the bowel, ileum and appendix". PMID 1469913 (Karim 1992): "This paper describes the first Malaysian case of oesophagostomiasis."

**Not located**: Cibot 2015 was not in this batch; its PMID 26451592 is from the earlier fetch. Ghai 2014 (PMID 24421915) is also from the earlier fetch.

All 10 records were fetched verbatim in two batches (5 and 5). Quotes are kept under 125 characters because the source is non-preapproved. Several requested categories (eosinophils, cell types, some host-range and immunology details) do not appear in these abstracts, and I say so for each record. No abstract mentions eosinophils.

**1. PMID 10897362**: Storey PA, Faile G, Hewitt E, Yelifari L, Polderman AM, Magnussen P. Trans R Soc Trop Med Hyg 2000 Mar-Apr;94(2):177-82. "Clinical epidemiology and classification of human oesophagostomiasis."
- Clinical: "We report on 156 cases of oesophagostomiasis presenting in 1996-98 to Nalerigu hospital in northern Ghana."
- Clinical: "Children aged 5-9 years were most commonly affected."
- Dapaong tumour vs multinodular: "Multinodular disease (13% of the cases) results from hundreds of pea-sized nodules within the colon wall"
- Dapaong tumour vs multinodular: "Dapaong tumour (87%) presents as an abdominal inflammatory mass often associated with fever."
- Not in abstract: sex, histopathology, life cycle, immunology.

**2. PMID 16332292**: Gasser RB, de Gruijter JM, Polderman AM. Parasitology 2006 Apr;132(Pt 4):453-60. "Insights into the epidemiology and genetic make-up of Oesophagostomum bifurcum from human and non-human primates using molecular tools."
- Prevalence: "Currently, it is estimated that 0.25 million people are infected with this nematode"
- Clinical: "Infection with this parasite causes significant disease as a consequence of encysted larvae"
- Host range: "Recent research findings are discussed mainly in relation to non-human primates being reservoirs of infection"
- Not in abstract: clinical proportions, histopathology, sex, immunology.

**3. PMID 11499836**: Bogers JJ, Storey PA, Faile G, Hewitt E, Yelifari L, Polderman A, Van Marck EA. Virchows Arch 2001 Jul;439(1):21-6. "Human oesophagostomiasis: a histomorphometric study of 13 new cases in northern Ghana."
- Sex/age: "(7 female and 6 male patients, aged between 2 and 60 years)"
- Histopathology: "In the first group, abscesses were seen throughout the colonic wall." / "The mean size of the cavities was 4.3+/-0.7 mm."
- Histopathology: "Abscesses were significantly larger in male patients than in female patients."
- Life cycle: "Infection probably occurs by way of the ingestion of L3 larvae."
- Not in abstract: eosinophils or other cell types, Dapaong vs multinodular proportions.

**4. PMID 15275382**: Polderman AM, Blotkamp J. Parasitol Today 1995 Dec;11(12):451-6. "Oesophagostomum infections in humans." (This is the 1995 review you referred to as 1999.) The record has no abstract numbers.
- Host range: "Oesophagostomum spp are normally found as nematode parasites of ruminants, pig and monkeys."
- Prevalence/morbidity: "In those areas, prevalences of infection are high and morbidity is significant."
- Histopathology: "The presence of immature worms, encapsulated in nodules and responsible for pathology"
- Transmission: "it remains a mystery how humans get infected so effectively by ingesting L3 larvae."

**5. PMID 24421915**: Ghai RR, Chapman CA, Omeja PA, Davies TJ, Goldberg TL. PLoS Negl Trop Dis 2014 Jan 9;8(1):e2641. "Nodule worm infection in humans and wild primates in Uganda: cryptic species in a newly identified region of human transmission."
- Prevalence: "humans and red colobus (Procolobus rufomitratus) infected at lowest prevalence (25% and 41% by PCR, respectively)"
- Prevalence method: "Prevalence estimates based on microscopy were lower than those based on polymerase chain reaction (PCR)"
- Genetic distinctness/host range: "Of these, the clade with the greatest host range had not previously been described genetically."
- Host range: "This novel clade infects humans, as well as five other species of primates."
- Not in abstract: histopathology, clinical features, immunology. The abstract is complete.

**6. PMID 26451592**: Cibot M, Guillot J, Lafosse S, Bon C, Seguya A, Krief S. PLoS Negl Trop Dis 2015 Oct 9;9(10):e0004133. "Nodular Worm Infections in Wild Non-human Primates and Humans Living in the Sebitoli Area (Kibale National Park, Uganda): Do High Spatial Proximity Favor Zoonotic Transmission?"
- Genetic distinctness: "humans living in the Sebitoli area harbored O. stephanostomum, a common species in free-ranging chimpanzees."
- Host range: "Chimpanzees were also infected by O. bifurcum, a common species described in human populations throughout Africa."
- Host range: "Three different Oesophagostomum species circulate in humans and non-human primates in the Sebitoli area"
- Transmission: "represent factors that could increase the risk of transmission for O. stephanostomum between the two primate species."
- Not in abstract: human prevalence numbers, clinical features, histopathology.

**7. PMID 4258523**: Anthony PP, McAdam IW. Gut 1972 Jan;13(1):8-16. "Helminthic pseudotumours of the bowel: thirty-four cases of helminthoma." This is the only Anthony record found.
- Clinical: "The commonest manifestation is a solitary tumour-like inflammatory mass or abscess ('helminthoma') in the ileocaecal region."
- Clinical: "The ileum, transverse and sigmoid colons are affected less commonly and the lesions are occasionally multiple."
- Host/life cycle: "Man is an accidental host and it seems an abnormal one."
- Series: "In this communication 34 cases from Uganda are reviewed with emphasis on histopathology"
- Not in abstract: sex, age, proportions, eosinophils, prevalence.

**8. PMID 11235558**: Storey PA, Bugri S, Magnussen P, Polderman AM. Ann Trop Med Parasitol 2001 Jan;95(1):87-95. "The effect of albendazole on Oesophagostomum bifurcum infection and pathology in children from rural northern Ghana."
- Prevalence: "Ultrasonography has already revealed that up to 50% of individuals in some villages in northern Ghana have colonic pathology"
- Clinical: "Approximately 2% of those affected progress to clinical oesophagostomiasis if left untreated."
- Treatment efficacy: "Treatment reduced the prevalence, number, size and half-life of the ultrasound-visible nodules"
- Treatment efficacy: "the treatment had no impact on the new infections that occurred during the following rainy season"
- Not in abstract: histopathology, eosinophils.

**9. PMID 10955699**: Pit DS, Polderman AM, Schulz-Key H, Soboslay PT. Allergy 2000 Aug;55(8):732-9. "Prenatal immune priming with helminth infections: parasite-specific cellular reactivity and Th1 and Th2 cytokine responses in neonates." This is an immunology study of maternal helminth infection in neonates, not human O. bifurcum infection data.
- Immunology: "Cellular responses to Echinococcus multilocularis (Em) and Oesophagostomum bifurcum (Oes), helminth parasites not endemic in the study area, were absent (for Em) or very low (for Oes due to antigenic cross-reactivity)" — this exceeds 125 characters, so only the fragment is quoted here: "very low (for Oes due to antigenic cross-reactivity)"
- Immunology: "maternal helminth infection does sensitize in utero for parasite-specific cellular responsiveness"
- Not in abstract: clinical features, prevalence, sex, histopathology.

**10. PMID 11570557**: Pit DS, Polderman AM, Baeta S, Schulz-Key H, Soboslay PT. Parasitol Res 2001 Sep;87(9):722-9. "Parasite-specific antibody and cellular immune responses in human infected with Necator americanus and Oesophagostomum bifurcum."
- Immunology/serology: "IgE specifically distinguished between hookworm and O. bifurcum"
- Immunology/serology: "IgG4 showed low specificity for O. bifurcum due to antigen cross-reactivity with N. americanus"
- Immunology: "in doubly infected patients, levels of O. bifurcum-specific as well as N. americanus-specific IgE were significantly elevated"
- Immunology: "In co-infected patients cellular unresponsiveness to parasite antigens was observed"
- Not in abstract: prevalence, clinical features, eosinophils, histopathology.

**Summary of gaps**
- Eosinophils and specific cell types: not in any of the 10 abstracts.
- Life cycle/transmission: only 2 records (PMIDs 11499836 and 15275382) give any statement.
- Dapaong tumour vs multinodular proportions: only PMID 10897362 gives them.
- Sex and age: only PMIDs 11499836 and 10897362.
- Prevalence numbers: PMIDs 16332292, 24421915, 11235558 and 26451592 (26451592 gives none).
- Immunology: PMIDs 10955699 and 11570557 only. Neither is about O. bifurcum prevalence or disease.

# Oesophagostomiasis (MONDO:0005880): disease characteristics research report

**How I read the request.** Oesophagostomiasis (MONDO:0005880 (oesophagostomiasis); I confirmed the ID and label through the EBI OLS API) is a **parasitic nematode infection**. It has **no causal human gene**, which matches "Causal gene(s): not recorded". It is caused by *Oesophagostomum* nodule worms, which belong to the strongylid group. The main human pathogen is *Oesophagostomum bifurcum*, NCBITaxon:61179 (Oesophagostomum bifurcum). The genetic sections (4, and the genetic parts of 2 and 9) are therefore marked not applicable.

**Sources and methods.** Evidence comes from PubMed records fetched through NCBI E-utilities in this session, plus web searches. All quotes are exact abstract text. Nearly all human data are **human clinical or field-epidemiological studies** from northern Ghana and Togo, and from western Uganda. Ontology IDs were looked up through OLS4.

---

## 1. Disease information

**Overview**
- Oesophagostomiasis is infection of the large-bowel wall by larvae and adults of *Oesophagostomum* spp.
- These worms "are normally found as nematode parasites of ruminants, pig and monkeys" (Polderman & Blotkamp 1995, PMID 15275382).
- In humans, "infection with this parasite causes significant disease as a consequence of encysted larvae" (Gasser et al. 2006, PMID 16332292).
- The disease is focally endemic in northern Togo and Ghana: "Oesophagostomiasis, a common infection of man in northern Togo and Ghana" (Polderman et al. 1991, PMID 2035755).
- Human transmission has since been documented in Uganda (Ghai et al. 2014, PMID 24421915).

**Identifiers**

| Resource | Identifier |
|---|---|
| MONDO | MONDO:0005880 (oesophagostomiasis), verified |
| OMIM | Not applicable (infectious disease) |
| Orphanet, ICD-10, ICD-11, MeSH | **Not retrieved in this session**, so not reported. Verify in the source databases. |
| Pathogen taxa | NCBITaxon:52564 (Oesophagostomum); NCBITaxon:61179 (Oesophagostomum bifurcum); NCBITaxon:92252 (Oesophagostomum stephanostomum); NCBITaxon:883170 (Oesophagostomum aculeatum) |

**Synonyms**
- From the template: Oesophagostomum disease or disorder; Oesophagostomum infectious disease.
- From the clinical literature: "nodule worm infection" (PMID 24421915).
- "Helminthoma" / "helminthic pseudotumour of the bowel" (Anthony & McAdam 1972, PMID 4258523).
- "Dapaong tumour", the uninodular clinical form (PMID 10897362).

**Evidence source.** The evidence is aggregated, disease-level data from field surveys, hospital case series and intervention studies. There are no EHR-derived data.

## 2. Etiology

**Causal factors**
- The cause is infectious: *O. bifurcum* in West Africa.
- In Uganda, *O. stephanostomum* has also been found in humans, together with genetically cryptic clades (PMIDs 24421915, 26451592).
- Route: "Infection probably occurs by way of the ingestion of L3 larvae" (Bogers et al. 2001, PMID 11499836).
- The route is still uncertain: "it remains a mystery how humans get infected so effectively by ingesting L3 larvae" (PMID 15275382).

**Environmental and host risk factors**
- **Geography and village type.** "The highest prevalences (up to 59%) occurred mostly in small isolated villages" (Krepel et al. 1992, PMID 1449277).
- **Season.** "Transmission of Oesophagostomum infection appeared to be limited to the rainy season" (PMID 8560587).
- **Sex.** "Women were infected with O. bifurcum more often than men" (Pit et al. 1999, PMID 10674676).
- **Age.** In a hospital series, "Children aged 5-9 years were most commonly affected" (PMID 10897362).
- **Hookworm co-infection** is a marker of shared exposure: "Subjects infected with hookworm had a 5-fold higher risk of being infected with O. bifurcum" (Ziem et al. 2006, PMID 16388688).
- **Proximity to primates** (Uganda). Spatial overlap between humans and chimpanzees "could increase the risk of transmission for O. stephanostomum between the two primate species" (Cibot et al. 2015, PMID 26451592).
- **Larval hardiness.** "93% of the O. bifurcum L3 frozen for 24 h at -15 degrees C regained motility" (PMID 10827871). This suggests infective larvae survive well in the environment. The epidemiological relevance is my inference.

**Genetic risk factors, protective factors and gene–environment interactions.** No human susceptibility loci, protective variants or GxE studies were found; none are reported in GWAS or ClinVar contexts.

**Environmental protective factors.** Albendazole mass treatment protects at population level (Sections 12–13). No other protective exposures are documented in the retrieved literature.

## 3. Phenotypes

**Two clinical forms**
- In 156 hospital cases from Nalerigu, Ghana (PMID 10897362): "Dapaong tumour (87%) presents as an abdominal inflammatory mass often associated with fever."
- In the same series: "Multinodular disease (13% of the cases) results from hundreds of pea-sized nodules within the colon wall".
- Most infections are preclinical. "Approximately 2% of those affected progress to clinical oesophagostomiasis if left untreated" (PMID 11235558).

| Phenotype | HPO term | Type | Frequency / characteristics | Evidence |
|---|---|---|---|---|
| Abdominal inflammatory mass (Dapaong tumour, helminthoma) | HP:0031500 (Abdominal mass) | Clinical sign | 87% of clinical cases; mostly children aged 5–9 | PMID 10897362; PMID 4258523 ("solitary tumour-like inflammatory mass or abscess ('helminthoma') in the ileocaecal region") |
| Fever | HP:0001945 (Fever) | Sign | "often associated" with Dapaong tumour | PMID 10897362 |
| Abscess (colon wall or abdominal wall) | HP:0025615 (Abscess) | Pathology / sign | "abscesses were seen throughout the colonic wall" (histology group); mean cavity 4.3 ± 0.7 mm | PMID 11499836; PMID 4258523 |
| Abdominal pain | HP:0002027 (Abdominal pain) | Symptom | Painful mass, 2–11 cm, described in web-retrieved secondary sources; **no PMID-verified frequency** | Leiden thesis material ([Leiden repository](https://scholarlypublications.universiteitleiden.nl/access/item%3A2932256/view)) |
| Multiple colonic nodules (multinodular disease) | No HPO term looked up | Imaging / pathology | 13% of clinical cases. Preclinical nodules on ultrasound in 24.5–54% of villagers. | PMIDs 10897362, 11418875 |
| Intestinal obstruction, peritonitis, intestinal perforation | HP:0005214 (Intestinal obstruction); HP:0002586 (Peritonitis); HP:0031368 (Intestinal perforation) | Complications | Plausible acute-abdomen complications that historically led to laparotomy. **Frequencies not retrieved.** | Secondary web sources only |

- **Severity:** variable, from asymptomatic nodules to an acute surgical abdomen.
- **Course:** nodules can resolve or progress (see Section 8).
- **Quality of life:** no EQ-5D, SF-36 or other quality-of-life data exist in the retrieved literature.
- **Laboratory abnormalities:** in co-infected patients, "levels of O. bifurcum-specific as well as N. americanus-specific IgE were significantly elevated" (PMID 11570557).
- **Eosinophilia** (HP:0001880 (Increased total eosinophil count)) and **leukocytosis** (HP:0001974 (Increased total leukocyte count)) are plausible. However, no retrieved abstract documents them, so they are listed as unverified.

## 4. Genetic and molecular information (host)

**Not applicable.** There are no causal genes, pathogenic variants, modifier genes, epigenetic findings or chromosomal abnormalities. No ClinVar, OMIM or GWAS entries exist for this disease.

**Pathogen genetics, for context**
- *O. bifurcum* from humans and from Mona and Patas monkeys are genetically distinct. "O. bifurcum from humans was genetically distinct from O. bifurcum from the Mona and Patas monkeys" (RAPD study, PMID 15306716).
- AFLP fingerprinting found that "Cluster analysis revealed 4 genetically distinct groups" (PMID 15727072).

## 5. Environmental information

**Infectious agents**
- *O. bifurcum* (NCBITaxon:61179) is the main agent in Ghana and Togo.
- *O. stephanostomum* (NCBITaxon:92252) was found in humans at Sebitoli, Uganda (PMID 26451592).
- A novel Ugandan clade "infects humans, as well as five other species of primates" (PMID 24421915).
- *O. aculeatum* (NCBITaxon:883170) is reported as a human-infective species in Asia. The first Malaysian human case is reported in PMID 1469913; the species is not named in the quote I retrieved.

**Environmental and lifestyle factors**
- Rainy-season transmission (PMID 8560587).
- Rural, isolated villages (PMID 1449277).
- Close contact between humans and primates (PMID 26451592).
- No toxin, occupational or diet data were found.

## 6. Mechanism and pathophysiology

**Causal chain** (based on human clinical, histological and ultrasound studies; the mechanistic detail is partly inferred):
1. Ingestion of infective third-stage larvae (L3) from a contaminated environment, seasonally in the rainy season, **leads to** larval arrival in the large intestine (PMIDs 11499836, 8560587). *The exact route is unresolved* (PMID 15275382).
2. Larvae penetrate the colonic wall and encyst, which **results in** host encapsulation: "immature worms, encapsulated in nodules and responsible for pathology" (PMID 15275382; PMID 16332292).
3. A host inflammatory response around each larva **leads to** pea-sized, fluid-filled nodules or abscesses in the colonic wall. On ultrasound these appear as "Anechogenic colonic lesions with posterior wall enhancement" (PMID 11418875); histologically they are "abscesses ... throughout the colonic wall" (PMID 11499836).
4. The pathway then branches:
   - **4a.** Most larvae exit the nodules and mature into adults in the lumen, which **results in** patent infection with egg shedding. Treatment "resulted in the evacuation of adult males and females" (PMID 2035755); the median worm burden is 81 (PMID 1575294). Nodules then regress, and many are clinically silent (PMID 11491001).
   - **4b.** A single, large inflammatory focus, probably the result of an exaggerated inflammatory or suppurative reaction (inferred), **results in** a Dapaong tumour: an inflammatory mass with fever in the abdominal wall or cavity, in 87% of clinical cases (PMID 10897362).
   - **4c.** A high larval load **results in** hundreds of colonic nodules (multinodular disease, 13%), with risk of acute abdomen (PMID 10897362).
5. About 2% of people with nodules progress to clinical disease without treatment (PMID 11235558).

**Immune involvement**
- The response is helminth-type, with raised parasite-specific IgE (PMID 11570557).
- "In co-infected patients cellular unresponsiveness to parasite antigens was observed" (PMID 11570557).
- Maternal helminth infection can prime neonatal responses, with low *Oesophagostomum* reactivity "due to antigenic cross-reactivity" (PMID 10955699).
- Suggested GO terms:
  - GO:0006954 (inflammatory response)
  - GO:0002432 (granuloma formation)
  - GO:0042092 (type 2 immune response)
  - GO:0043307 (eosinophil activation), inferred
  - GO:0030593 (neutrophil chemotaxis), inferred for abscess formation
  - GO:0048144 (fibroblast proliferation), inferred for encapsulation
- Suggested CL terms, mostly inferred from abscess and encapsulation histology:
  - CL:0000775 (neutrophil)
  - CL:0000235 (macrophage)
  - CL:0000771 (eosinophil)
  - CL:0000057 (fibroblast)
  - CL:0000647 (multinucleated giant cell)
  - CL:0011108 (colon epithelial cell)
- Retrieved abstracts do not name specific cell types, so cell-type annotations are **inferred**.

**Not available:** molecular pathway, omics (transcriptomic, proteomic, metabolomic), single-cell, spatial and CRISPR data in human disease. Abscess size differed by sex: "Abscesses were significantly larger in male patients than in female patients" (PMID 11499836).

## 7. Anatomical structures affected

**Primary sites**
- UBERON:0001155 (colon)
- UBERON:0000059 (large intestine)
- UBERON:0003331 (submucosa of colon)
- UBERON:0001153 (caecum) and UBERON:0001156 (ascending colon): the ileocaecal region is the commonest site (PMID 4258523).

**Less common sites**
- "The ileum, transverse and sigmoid colons are affected less commonly and the lesions are occasionally multiple" (PMID 4258523).

**Secondary sites**
- UBERON:0003697 (abdominal wall): Dapaong masses lie in the abdominal wall or cavity.
- UBERON:0001179 (peritoneal cavity)
- UBERON:0002095 (mesentery), inferred.

**Other levels**
- System: digestive.
- Lateralization: right-sided, ileocaecal predominance (PMID 4258523).
- Subcellular level: not applicable.

## 8. Temporal development

**Onset**
- Disease peaks in childhood (ages 5–9) in hospital series (PMID 10897362), though cases occur from age 2 to 60 (PMID 11499836).
- Dapaong tumour presents subacutely to acutely.

**Natural history**
- "Of the 299 individuals in the study group, 28% had colonic pathology at recruitment", and "Almost half (49%) of the study group had colonic nodules at least once during the year" (PMID 11491001).
- Nodules appear and regress, with seasonal reinfection.

**Remission and timing**
- Albendazole "reduced the prevalence, number, size and half-life of the ultrasound-visible nodules", but "had no impact on the new infections that occurred during the following rainy season" (PMID 11235558).
- The key window for intervention is treatment around the transmission season (inferred from PMIDs 8560587 and 11235558).

## 9. Inheritance and population

**Inheritance:** not applicable (no penetrance, anticipation, founder or carrier data).

**Epidemiology**
- An estimated 0.25 million people are infected worldwide (PMID 16332292).
- In Togo, "more than a 100,000 people in Togo are infected with O. bifurcum" (PMID 10674676).
- Village prevalence in Togo and Ghana was "over 30% in seven villages out of the 15" (PMID 2035755).
- Infection was found in 38 of 43 villages, with prevalence up to 59% (PMID 1449277).
- Northern Ghana baseline prevalence was 52.6–53.0% (PMIDs 16730763, 17054758).
- In another Ghanaian district, "The overall prevalence was 10.2, 50.6 and 11.6% for the three nematodes", with O. bifurcum first in that list (PMID 15550259).
- **Uganda (Kibale):** 25% of humans PCR-positive (PMID 24421915).
- **Ultrasound-detected pathology:** 54.2% of 131 and 24.5% of 233 persons in endemic villages (PMID 11418875); 34% (PMID 15837353).

**Demographics**
- Women are infected more often than men (PMID 10674676).
- Clinical disease peaks in children aged 5–9 (PMID 10897362).
- Geography:
  - Ghana–Togo border focus (PMIDs 2035755, 16388688)
  - Uganda (PMIDs 24421915, 26451592; historical series PMID 4258523)
  - Cameroon, where Oesophagostomum is shared between humans and great apes (PMID 37624869)
  - Sporadic cases in Asia, e.g. Malaysia (PMID 1469913)

## 10. Diagnostics

**Stool-based tests**
- Eggs cannot be distinguished from hookworm eggs. Diagnosis uses **coproculture** to identify L3 larvae: "The sensitivity of duplicate coprocultures from a single stool sample was found to be above 90%" (PMID 10205804).
- Egg counts correlate with larval counts (r = 0.74; PMID 8560586).
- **PCR** (NCIT:C17003 (Polymerase Chain Reaction)):
  - Sensitivity of 94.6% and specificity of 100% (PMID 10704596).
  - Multiplex real-time PCR detects *A. duodenale*, *N. americanus* and *O. bifurcum* together (PMID 17978072).

**Imaging**
- **Ultrasound** (NCIT:C17230 (Ultrasound Imaging)) is the key tool for morbidity assessment and clinical diagnosis (PMIDs 10817053, 11418875).
- It is reproducible: "kappa statistics ... 0.82, 0.87, and 0.81" (PMID 12518861).

**Serology**
- IgE distinguishes hookworm from *O. bifurcum*; IgG4 cross-reacts (PMID 11570557).

**Histopathology**
- Colonic-wall abscesses and nodules containing larvae (PMIDs 11499836, 4258523).

**Not applicable:** genetic testing (WGS, WES, panels, CMA, karyotype and similar tests).

**Differential diagnosis**
- Because the lesion is an ileocaecal "pseudotumour" (PMID 4258523), it can mimic other inflammatory or neoplastic ileocaecal masses and abscesses: appendiceal mass, amoeboma, intestinal tuberculosis and colon carcinoma. This list is **inferred**; I did not retrieve a source for it.

**Screening:** ultrasound and coproculture surveys in endemic villages (PMID 15837353).

## 11. Outcome and prognosis

- **Progression:** about 2% of infected people with nodules progress to clinical disease (PMID 11235558).
- **Treatment:** usually curable with albendazole. Ultrasound plus conservative albendazole reportedly reduced colectomy and drainage procedures; this comes from a web-retrieved 2001 Storey thesis summary ([Leiden repository](https://scholarlypublications.universiteitleiden.nl/access/item%3A2932256/view)), not a PMID-verified abstract.
- **Mortality, survival and quality of life:** no data retrieved.
- **Complications:** abscesses, acute abdomen, and surgery-related morbidity (historically laparotomy with partial colectomy).

## 12. Treatment

**Albendazole** (CHEBI:16664 (albendazole); NCIT:C47384 (Albendazole)) is the drug of choice.
- "Of the anthelmintics tested, albendazole was most effective against both parasites" (PMID 8465409, which compared it with pyrantel pamoate, levamisole and thiabendazole).
- Cure rates: "cure 'rate' of 79.0%" overall, with coproculture cure rates of 98.0% for O. bifurcum (PMID 15228719).

**Comparators**
- Pyrantel pamoate: CHEBI:8654 (pyrantel); NCIT:C75232 (Pyrantel Pamoate).
- Levamisole: CHEBI:6432 (levamisole).
- Thiabendazole: CHEBI:45979 (thiabendazole).

**Mass drug administration**
- Albendazole–ivermectin: CHEBI:6078 (ivermectin); NCIT:C61796 (Ivermectin). See Section 13.

**Surgery**
- Laparotomy (NCIT:C15266 (Laparotomy)) and colectomy (NCIT:C15209 (Colectomy)) are for acute abdomen or complicated masses.
- Ultrasound-guided conservative management has reduced the need for surgery (thesis summary, cited above).

**Not applicable or not available:** pharmacogenomics, gene, cell, RNA and immune therapies, and registered trials with NCT numbers. Standardized treatment algorithms were not found.

## 13. Prevention

**Primary and secondary prevention: mass albendazole treatment**
- Prevalence fell "from 52.6% (361/686) pre treatment to 5.2% (22/421) 1 year later", and "ultrasound-detectable nodules declined from 38.2% to 6.2%" (PMID 16730763).
- Repeated mass treatment lowered prevalence from 53.0% to 5.4% (PMID 17054758).
- Annual albendazole–ivermectin achieved "reduction of Oesophagostomum prevalence from about 20% pre-intervention to less than 1%". The authors suggest this could eliminate the Ghana focus (PMID 17054757).

**Other measures**
- **Timing:** schedule treatment around the rainy season (PMIDs 8560587, 11235558).
- **Sanitation and hygiene:** plausible given oral larval transmission, but untested in the literature retrieved.
- **Zoonotic interface:** reduce human–primate habitat overlap (PMID 26451592).
- **Not available:** vaccines; genetic counselling is not applicable.

## 14. Other species and natural disease

**Hosts**
- Ruminants, pigs and monkeys are the usual hosts (PMID 15275382).
- Other host taxa named in this report: NCBITaxon:9598 (Pan troglodytes) and NCBITaxon:9823 (Sus scrofa).
- Non-human primates are discussed as possible reservoirs (PMID 16332292). Chimpanzees carry *O. bifurcum*, and humans carry the chimpanzee-common *O. stephanostomum* (PMID 26451592).
- Strongylid sharing between humans and great apes has been shown in Cameroon (PMID 37624869).

**Zoonotic potential**
- **West Africa:** human *O. bifurcum* is genetically distinct from monkey isolates (PMID 15306716). This argues for mainly human-to-human transmission there; that conclusion is my inference.
- **Uganda:** cross-species clades suggest zoonotic transmission (PMID 24421915).

**Veterinary importance**
- Nodular worm disease of pigs and ruminants is economically significant. Specific veterinary PMIDs were not retrieved here.
- OMIA, breed (VBO) and ortholog annotations are not applicable.

## 15. Model organisms

- No established laboratory model of human oesophagostomiasis was found in the retrieved literature, and no genetic models (MGI, IMPC) are relevant.
- Natural infections in pigs, ruminants and non-human primates are the closest comparators (PMIDs 15275382, 16332292).
- **Limitation:** host-adapted *Oesophagostomum* species differ genetically from human-derived *O. bifurcum* (PMIDs 15306716, 15727072).

---

### Key references

| Topic | PMIDs |
|---|---|
| Epidemiology, Togo and Ghana | 2035755; 1449277; 10674676; 16388688; 15550259 |
| Reviews | 15275382; 16332292 |
| Clinical forms and histology | 10897362; 11499836; 4258523 |
| Ultrasound | 10817053; 11418875; 11491001; 12518861; 15837353 |
| Treatment and mass drug administration | 8465409; 15228719; 11235558; 16730763; 17054758; 17054757 |
| Diagnostics | 10205804; 8560586; 10704596; 17978072 |
| Immunology | 11570557; 10955699 |
| Uganda, Cameroon, Malaysia | 24421915; 26451592; 37624869; 1469913 |
| Parasite genetics | 15306716; 15727072; 1575294; 8560587; 10827871 |

### Web sources
- [Leiden thesis repository, human oesophagostomiasis](https://scholarlypublications.universiteitleiden.nl/access/item%3A2932256/view)
- [Controlling human oesophagostomiasis in northern Ghana (Leiden)](https://scholarlypublications.universiteitleiden.nl/handle/1887/4917)
- [Ziem 2006, Parasitology (Cambridge)](https://www.cambridge.org/core/journals/parasitology/article/distribution-and-clustering-of-oesophagostomum-bifurcum-and-hookworm-infections-in-northern-ghana/6EAE200AAE62970AE9EED9106E99AC14)
- [Ghai et al. 2014, PMC3888470](https://pmc.ncbi.nlm.nih.gov/articles/PMC3888470)
- [Cibot et al. 2015, PMC4599739](https://pmc.ncbi.nlm.nih.gov/articles/PMC4599739)
- [EBI OLS4](https://www.ebi.ac.uk/ols4/), used for ontology IDs

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 44 |
| Resolved | 43 |
| Unresolved (possible confabulation) | 1 |
| Unverifiable | 0 |
| Quoted claims checked | 35 |
| Quoted claims found in source | 33 |
| Quoted claims **not** found in source | 2 |
| Quoted claims with nothing to check against | 1 |
| References weighed for topical relevance | 43 |
| On topic | 34 |
| Off topic | 0 |

### Unresolved references

These identifiers did not resolve to a record and may be fabricated. A lookup that failed for transport reasons is indistinguishable from one that failed because the record does not exist, so spot-check before acting on them:

- `PMID:26451592` (7 mentions) - Identifier did not resolve to a record

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:4258523` *(abstract only)*: "helminthic pseudotumour of the bowel"
  - closest text in source: "The worm fails to return to the bowel lumen, migrates further and persists in the tissues"
- `PMID:16332292` *(abstract only)*: "immature worms, encapsulated in nodules and responsible for pathology"
  - Text part not found as substring: 'immature worms, encapsulated in nodules and responsible for pathology' (note: only abstract available for PMID:16332292, full text may contain this excerpt)

### Quotes that could not be checked

There was no text to compare these against, so they are neither confirmed nor contradicted:

- `PMID:26451592`: "could increase the risk of transmission for O. stephanostomum between the two primate species"
  - Reference did not resolve, so the quote could not be checked

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 48 |
| Resolved | 48 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 0 |
| Terms whose name was checked | 44 |
| Terms named correctly | 41 |
| Terms named as a **different** term | 0 |
| Terms whose name is worth a second look | 3 |

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `NCBITaxon:61179` (3 mentions) - the report calls it "Oesophagostomum bifurcum", "O. bifurcum"; NCBITaxon calls it **Oesophagostomum bifurcum**, and lists "Strongylus bifurcus" among its other names
- `NCBITaxon:92252` (2 mentions) - the report calls it "O. stephanostomum"; NCBITaxon calls it **Oesophagostomum stephanostomum**
- `NCBITaxon:883170` (2 mentions) - the report calls it "O. aculeatum"; NCBITaxon calls it **Oesophagostomum aculeatum**

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `NCBITaxon:61179` - called "Oesophagostomum bifurcum", "O. bifurcum"

Every term resolved, and every label the report gave matched.