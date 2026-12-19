---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-15T17:48:18.209993'
end_time: '2026-12-15T17:53:35.008655'
duration_seconds: 316.8
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Clonorchiasis
  mondo_id: MONDO:0005705
  category: Infectious Disease
  causal_genes: not recorded
  omim_id: not recorded
  synonyms: Oriental liver fluke disease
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
  num_turns: 18
  total_cost_usd: 1.31397386
  session_id: 8c65c43a-c0b4-4fff-ae1c-c1e1c907ddc0
  stop_reason: end_turn
  permission_denials: 3
  denied_tools:
  - Bash
  tool_calls: 131
  retrieval_calls: 128
  assistant_text_blocks: 2
citation_count: 21
reference_validation:
  total_references: 36
  verified: 35
  not_found: 1
  unverifiable: 0
  confabulation_rate: 0.028
  quotes_checked: 17
  quotes_valid: 16
  quotes_unsupported: 1
  unsupported_quote_references:
  - PMID:15620559
  relevance_assessed: 35
  on_topic: 16
  off_topic: 1
  off_topic_references:
  - DOI:10.3389/fphar.2026.1878617
  unresolved_references:
  - PMC:PMC12801685
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 67
  verified: 64
  not_found: 0
  obsolete: 0
  unverifiable: 2
  confabulation_rate: 0.0
  labels_checked: 60
  labels_matching: 60
  not_configured: 1
  not_configured_terms:
  - DOID:13767
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Clonorchiasis
- **MONDO ID:** MONDO:0005705 (if available)
- **Causal gene(s):** not recorded
- **OMIM:** not recorded
- **Synonyms:** Oriental liver fluke disease
- **Category:** Infectious Disease

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Clonorchiasis** covering all of the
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

Searching the literature now; next I'll pull PMIDs and abstract quotes, then check ontology IDs.

# Clonorchiasis (MONDO:0005705): research report for a disease knowledge base entry

**Scope:** This report covers MONDO:0005705 (clonorchiasis), the infection of the human bile ducts by the liver fluke *Clonorchis sinensis*, NCBITaxon:79923 (Clonorchis sinensis). **There is no human causal gene.** The disease is caused by an infection, so gene and variant fields do not apply. Where host genes come up, they are pathway mediators found in experiments, not causes of the disease.

**Method and limits:**
- Sources were found through web search, PMC and Europe PMC records, and the EBI OLS4 ontology API.
- I could not open PubMed abstract pages directly; they returned a browser-check page. PMIDs were confirmed through Europe PMC or PMC instead.
- Statements marked *[background, not quote-verified]* are standard parasitology that I did not confirm against a retrieved source in this session.

---

## 1. Disease information

- **Overview:** Clonorchiasis is a foodborne trematode infection of the human bile ducts. It is caught by eating raw or undercooked freshwater fish.
  - "Chronic infections are associated with liver and biliary complications, most importantly cholangiocarcinoma" (Qian et al., 2024, *Clin Microbiol Rev*, PMID 38169283).
  - It is also a zoonosis: "Clonorchiasis: a key foodborne zoonosis in China" (Lun et al., 2005, *Lancet Infect Dis*, PMID 15620559).
- **Identifiers:**

| Identifier | Value | Source |
|---|---|---|
| MONDO | MONDO:0005705 (clonorchiasis) | OLS4 |
| MeSH | D003003 "Clonorchiasis" | https://meshb.nlm.nih.gov/record/ui?ui=D003003 |
| ICD-10 | B66.1 | https://gesund.bund.de/en/icd-code-suche/b66-1 |
| ICD-11 | 1F80, the trematode infection category | KEGG H01610, https://www.kegg.jp/entry/H01610; I could not confirm a clonorchiasis-specific code in the WHO browser |
| DOID | DOID:13767 | https://disease-ontology.org/term/DOID:13767/owl |
| KEGG | H01610 | as above |
| OMIM / Orphanet | Not applicable, since this is a non-genetic infection | — |

- **Synonyms:** Oriental liver fluke disease; Chinese liver fluke infection; *Clonorchis sinensis* infection.
- **Data type:** The information here comes from disease-level sources: reviews, population surveys, and trials. It is not drawn from individual patient records.

## 2. Etiology

- **Cause:** Infection with *C. sinensis*.
  - The fish-borne life cycle is: eggs → snail first intermediate host (e.g., NCBITaxon:947993 (Parafossarulus), NCBITaxon:6477 (Bithynia)) → cercariae encyst as metacercariae in freshwater fish (NCBITaxon:7953 (Cyprinidae)) → people or other mammals eat raw fish → juvenile flukes migrate into the bile ducts. *[background, not quote-verified]*
- **Environmental and behavioural risk factors:**
  - **Eating raw fish** is the main risk factor. In a 2025 study, the adjusted OR for "consuming raw fish" was "61.145; 22.263–167.93" (Long et al., 2025, *Sci Rep*, PMID 41203779).
  - **Sex and age:** prevalence shows "variability among sexes and age" (Qian et al., 2012, PMID 23849183).
  - **Place:** risk is concentrated in endemic regions, especially southern China (Guangxi and Guangdong; PMID 41437397).
- **Genetic risk and protective factors:** No GWAS, ClinVar, or ClinGen host-susceptibility loci were found. **Not available.**
- **Protective factors:**
  - Cooking fish thoroughly. *[background]*
  - Treatment with praziquantel, which is used for both cure and preventive chemotherapy: "The mainstay of control is preventive chemotherapy with praziquantel" (PMID 38169283).
- **Gene–environment interaction:** No human data. In animals, the parasite works together with a chemical carcinogen (N-nitrosamines; see §6 and §15).

## 3. Phenotypes

Many infections cause no symptoms. Disease severity tracks worm burden and how long the infection has lasted.

I could not retrieve per-symptom frequencies, so frequency is marked qualitatively. Two quantitative points were retrieved:
- A clinical case series cited in my search results reported that the symptoms are non-specific and that ultrasound showed "dilated and thickened walls of intrahepatic bile ducts" in 61 cases.
- Liver-fluke infection is associated with "cholangitis, cholecystitis, cholelithiasis, hepatocellular carcinoma and cholangiocarcinoma", with a dose–response by intensity. This comes from a meta-analysis of 36 studies surfaced in search; I did not obtain its PMID.

| Phenotype | HPO term | Type | Onset / course | Frequency |
|---|---|---|---|---|
| Right upper quadrant / abdominal pain | HP:0002027 (Abdominal pain) | symptom | adult; chronic | common in symptomatic cases |
| Fatigue | HP:0012378 (Fatigue) | symptom | chronic | occasional |
| Loss of appetite | HP:0002039 (Anorexia) | symptom | chronic | occasional |
| Diarrhea | HP:0002014 (Diarrhea) | symptom | variable | occasional |
| Nausea | HP:0002018 (Nausea) | symptom | variable | occasional |
| Fever (acute infection, cholangitis) | HP:0001945 (Fever) | sign | acute or episodic | uncommon |
| Hepatomegaly | HP:0002240 (Hepatomegaly) | sign | chronic, heavy burden | occasional |
| Jaundice | HP:0000952 (Jaundice) | sign | obstruction or complication | uncommon |
| Weight loss | HP:0001824 (Weight loss) | sign | advanced disease or malignancy | uncommon |
| Intrahepatic bile duct dilatation | HP:0033149 (Intrahepatic bile duct dilatation) | imaging | chronic, progressive | frequent on ultrasound in symptomatic series |
| Cholangitis | HP:0030151 (Cholangitis) | complication | episodic | associated (meta-analysis) |
| Cholecystitis | HP:0001082 (Cholecystitis) | complication | — | associated |
| Gallstones | HP:0001081 (Cholelithiasis) | complication | — | associated |
| Pancreatitis | HP:0001733 (Pancreatitis) | complication | — | rare *[background]* |
| Liver fibrosis | HP:0001395 (Hepatic fibrosis) | pathology | progressive | heavy, long infection |
| Raised alkaline phosphatase | HP:0003155 (Elevated circulating alkaline phosphatase concentration) | laboratory | — | *[background]* |
| Peripheral eosinophilia | no exact HPO match found | laboratory | acute phase | *[background]* |
| Cholangiocarcinoma | HP:0030153 (Cholangiocarcinoma) | late complication | decades | OR ≈4.47–4.7 |
| Hepatocellular carcinoma | HP:0001402 (Hepatocellular carcinoma) | complication | — | associated (meta-analysis) |

- **Quality of life:** The burden is measured in DALYs (see §11). I found no EQ-5D or SF-36 studies.

## 4. Genetic and molecular information

- **Causal genes, pathogenic variants, ACMG classification, allele frequency, chromosomal abnormalities, and human epigenetic causes:** **Not applicable.** This is an infectious disease.
- **Host pathway genes implicated in experiments** (mediators, not causes):
  - HGNC:11850 (TLR4)
  - HGNC:11766 (TGFB1)
  - In the hamster tumour model: PSMD10, CDK4, and tumour suppressors.
- **Parasite genome:** "The assembled genome has a total size of 516 Mb with a scaffold N50 length of 42 kb… Approximately 16,000 reliable protein-coding gene models were predicted" (Wang et al., 2011, *Genome Biol*, PMID 22023798).
  - The fluke lacks key genes for making fatty acids, which fits its dependence on host bile lipids.
  - Secreted proteases and tegument proteins were flagged as possible drug and vaccine targets.

## 5. Environmental information

- **Infectious agent:** NCBITaxon:79923 (Clonorchis sinensis), a trematode in the family Opisthorchiidae. A close relative is NCBITaxon:6198 (Opisthorchis viverrini), which causes MONDO:0005884 (opisthorchiasis).
- **Lifestyle:** Eating raw fish (PMID 41203779) and alcohol co-exposure *[background]*.
- **Chemical co-factor:** Dietary N-nitroso compounds, such as CHEBI:35807 (N-nitrosodimethylamine).
  - This is shown in animal and cell models only. NDMA together with fluke excretory–secretory products (ESPs) "increased reactive oxidative species" in H69 cholangiocytes (Jeong et al., 2021, *Antioxidants*, PMID 34071467).

## 6. Mechanism and pathophysiology

**Causal chain:**
1. Ingested metacercariae excyst in the duodenum and migrate into the bile ducts. The adults then live in UBERON:0003704 (intrahepatic bile duct) for years. *[background]*
2. Physical irritation from the flukes' suckers and their ESPs directly injure the biliary epithelium, CL:1000488 (cholangiocyte).
3. Injury and parasite molecules activate innate sensing, which leads to inflammation.
   - ESPs signal through GO:0034142 (toll-like receptor 4 signaling pathway).
   - "TLR4 contributes to PABF [pathogen-associated biliary fibrosis] caused by C. sinensis" (Yan et al., 2017, *Sci Rep*, PMID 28634394; mouse).
4. ESPs, especially with NDMA, overactivate NADPH oxidase (NOX), which produces reactive oxygen species (GO:0006979 (response to oxidative stress)).
   - "excessive ROS formation via NOX overactivation is a detrimental factor for fibrogenesis" (PMID 34071467; mouse and H69 cells).
5. Inflammation and ROS lead to GO:0035733 (hepatic stellate cell activation) in CL:0000632 (hepatic stellate cell).
   - In LX-2 cells, this involves TLR4 crosstalk with GO:0007179 (transforming growth factor beta receptor signaling pathway) and TGF-β/Smad.
   - The secreted phospholipase A2 of *C. sinensis* activates hepatic stellate cells through NF-κB (PMC7945307; in vitro and mouse).
6. Activated stellate cells and myofibroblasts (CL:0000186 (myofibroblast cell)) lay down collagen (GO:0030198 (extracellular matrix organization)). This produces periductal fibrosis, which grows with how long the infection lasts (PMID 34071467), and HP:0001395 (Hepatic fibrosis).
7. **Branch A, obstruction:** Worms, eggs, fibrosis, and epithelial hyperplasia narrow the ducts. This causes bile stasis, then duct dilatation, stones, cholangitis, and cholecystitis. *[human imaging and epidemiology; the mechanistic steps are inferred]*
8. **Branch B, cancer:** Chronic cell proliferation (GO:0008283 (cell population proliferation)), GO:0001837 (epithelial to mesenchymal transition), ROS-driven DNA damage, and dietary nitrosamines together lead to MONDO:0019087 (cholangiocarcinoma).
   - In hamsters, "CCA was observed in all hamsters of Cs+NDMA group", with PSMD10 and CDK4 involved (Uddin et al., 2015, PMID 26313366).
   - In people: "C. sinensis is a biological carcinogen of human CCA" (Kim, 2025, PMID 40296827). IARC classified it as Group 1 in 2009.

**Additional mechanisms:**
- **Immune response:** The response is mixed Th1 and Th2 (GO:0042092 (type 2 immune response); CL:0000546 (T-helper 2 cell); CL:0000771 (eosinophil); CL:0000235 (macrophage); CL:0000091 (Kupffer cell)). Mouse multi-omics at 5 weeks after infection showed "dysregulation of immune- and metabolism-related genes" and enrichment of "Th1/Th2 cell differentiation" pathways (Deng et al., 2025, PMID 41299217).
- **Omics:** Data available are the parasite genome and transcriptomes (PMID 22023798) and mouse gut microbiome, metabolome, and transcriptome (PMID 41299217).
- **Not found:** human single-cell, spatial, or CRISPR-screen data.

## 7. Anatomical structures affected

- **Primary sites:**
  - UBERON:0003704 (intrahepatic bile duct)
  - UBERON:0001173 (biliary tree)
  - UBERON:0002107 (liver)
- **Secondary sites:**
  - UBERON:0002110 (gallbladder)
  - UBERON:0001174 (common bile duct)
  - UBERON:0007329 (pancreatic duct) *[background]*
- **Body system:** digestive (hepatobiliary).
- **Cells:**
  - Cholangiocytes, CL:1000488
  - Hepatic stellate cells, CL:0000632
  - Hepatocytes, CL:0000182 (hepatocyte)
  - Immune cells as listed in §6
- **Subcellular:** The NADPH oxidase complex at the plasma membrane is the main compartment implicated (PMID 34071467). I did not look up GO cellular component terms.
- **Laterality:** No retrieved data. *[background]* The left lobe is often described as more affected.

## 8. Temporal development

- **Onset:** Mostly adults, with insidious, chronic onset. A heavy first infection can cause an acute illness. *[background]*
- **Progression:** Slow and dependent on burden: periductal fibrosis increases with how long the infection lasts (PMID 34071467, mouse). Cancer develops over years to decades.
- **Duration:** Adult flukes are long-lived, so untreated infection is chronic. *[background]*
- **Remission:** Comes mainly from treatment (see §12). Reinfection is common where raw fish eating continues.
- **Critical window:** Treating early, before fibrosis and malignant change, is when intervention helps most. This is inferred.

## 9. Inheritance and population

- **Inheritance, penetrance, founder effects, carrier frequency:** **Not applicable.**
- **Global burden:**
  - About 35 million people infected (Lun et al., 2005, PMID 15620559).
  - "15 million people were infected in the world in 2004" (PMID 23849183).
  - "more than 200 million people are at risk" (Tang et al., 2016, PMID 27384714).
  - About 27.21 million people are infected with either *C. sinensis* or *Opisthorchis* species combined (PMID 38169283).
- **China:**
  - About 14.8 million infected in 2010 (95% BCI 13.8–15.8 million) (Lai et al., 2017, *PLoS NTD*, PMID 28253272).
  - The third national survey (2016–2021) estimated a population-weighted prevalence of 0.67%, or about 9.46 million people in 2020 (search-surfaced; I did not confirm its PMID).
  - National burden: "431,009 [95% BCI: 370,427 to 500,553] DALYs", concentrated in Guangxi and Guangdong (Qian et al., 2025, PMID 41437397).
  - Guangdong 2021 prevalence was 4.25% (search-surfaced 2024 study).
- **Korea:** Incidence "showed a continuous decreasing trend over 20 years" (Lee et al., 2025, PMID 40841887).
- **Geography:** China, Korea, northern Vietnam, and the Russian Far East *[background for the last two]*.
- **Sex and age:** Varies by sex and age (PMID 23849183). Adult men are typically most affected *[background]*.

## 10. Diagnostics

- **Stool microscopy (reference standard):**
  - "Two FECT had a significantly lower sensitivity than six Kato-Katz thick smears (44.7% versus 92.1%)". Examining a single sample overestimates cure rates (Qian et al., 2013, PMID 24499644).
- **Serology (IgG-ELISA):**
  - In a Bayesian analysis, sensitivity was 98.7%, specificity 76.5%, and positive predictive value 54.7%.
  - Combining ELISA with Kato-Katz improves diagnosis; agreement between the two was "moderate (kappa value = 0.564)" (Han et al., 2012, PMID 23056547).
- **Molecular tests:** PCR and LAMP. In one study, LAMP had 97.1% sensitivity and 100% specificity (search-surfaced).
- **Imaging:** Ultrasound shows intrahepatic duct dilatation and wall thickening. CT, MRI, and MRCP are supportive but cannot confirm infection on their own.
- **Pathology:** Flukes or eggs in bile or tissue; periductal fibrosis; epithelial hyperplasia *[background for human histology]*.
- **Genetic testing, genomic or omics diagnostics, and newborn screening:** **Not applicable.**
- **Differential diagnosis:**
  - Opisthorchiasis: eggs look nearly the same, so travel or exposure history and PCR are needed to tell them apart.
  - Fascioliasis
  - Primary sclerosing cholangitis
  - Choledocholithiasis
  - Biliary cancer

## 11. Outcome and prognosis

- **Uncomplicated infection:** Prognosis is good after praziquantel. Mortality comes mainly from cholangiocarcinoma.
- **Cholangiocarcinoma risk:**
  - Overall OR 4.47 (PMID 23849183).
  - "OR of 4.7"; "Approximately 10% of CCA in Korea are believed to be solely caused by clonorchiasis" (PMID 40296827).
- **Morbidity:** About 431,000 DALYs in China (PMID 41437397).
- **Prognostic factors:** Infection intensity and duration (dose–response in the meta-analysis).
- **Not found:** Disease-specific survival figures, and validated prognostic biomarkers.

## 12. Treatment

| Treatment | Terms | Evidence |
|---|---|---|
| Praziquantel, first-line | NCIT:C47683 (Praziquantel); CHEBI:45267 (praziquantel) | "Praziquantel is the treatment of choice" (Qian et al., 2016, *Lancet*, PMID 26299184). Network meta-analysis: "Praziquantel shows high efficacy" (Qian et al., 2022, *Lancet Microbe*, PMID 35697047). The WHO regimen of 25 mg/kg three times daily for 2 days has a predicted cure rate of about 98.5%. |
| Tribendimidine, investigational | NCIT:C218991 (Tribendimidine); no CHEBI term found | Single dose: "cure rate of 44%". Egg reduction was 97.6–98.8% in all arms, with fewer adverse events than praziquantel (Qian et al., 2013, *Clin Infect Dis*, PMID 23223597). |
| Albendazole, alternative | NCIT:C47384 (Albendazole); CHEBI:16664 (albendazole) | Phase 2 trial, n=102, 400 mg twice daily for 4 days versus praziquantel: praziquantel had the higher cure rate (Qian et al., 2026, *BMC Med*, PMID 42477738; ISRCTN46268871; exact figures not retrieved). |
| ERCP for biliary obstruction | NCIT:C16430 (Endoscopic Retrograde Cholangiopancreatography) | supportive; *[background]* |
| Biliary drainage | NCIT:C93008 (Percutaneous Transhepatic Biliary Drainage) | for cholangitis |
| Hepatectomy | NCIT:C15249 (Hepatectomy) | for cholangiocarcinoma or recurrent pyogenic cholangitis |

- **Praziquantel side effects:** fatigue, vertigo, and nausea, with no major adverse events in the trial summary.
- **Ongoing trial:** NCT07074444 compares albendazole, tribendimidine, and praziquantel in Guangxi.
- **Not applicable:** gene, cell, and RNA therapies; pharmacogenomics (no CPIC guidance was found).

## 13. Prevention

- **Primary prevention:** Do not eat raw or undercooked freshwater fish, and run health education. Environmental measures include sanitation, keeping faeces out of fish ponds, and treating reservoir animals *[background]*.
- **Preventive chemotherapy:** Mass or targeted praziquantel in endemic communities (PMIDs 38169283, 26299184).
- **Secondary prevention:** Screen people in endemic areas with Kato-Katz and/or ELISA (PMID 23056547).
- **Tertiary prevention:** Treat infection to reduce cholangiocarcinoma risk; ultrasound follow-up for heavily exposed people (inferred).
- **Vaccine:** None is licensed. Parasite secreted proteases and tegument proteins are candidate targets (PMID 22023798).
- **Genetic counselling:** Not applicable.

## 14. Other species and natural disease

- **Definitive and reservoir hosts:**
  - NCBITaxon:9606 (Homo sapiens)
  - NCBITaxon:9685 (Felis catus)
  - NCBITaxon:9615 (Canis lupus familiaris)
  - NCBITaxon:9823 (Sus scrofa)
- **Intermediate hosts:** Parafossarulus and Bithynia snails; Cyprinidae fish.
- **Zoonotic potential:** High. It is "a key foodborne zoonosis" (PMID 15620559), and the 2025 veterinary literature covers animal reservoirs.
- **Not applicable:** Breed (VBO), orthologous causal genes, and OMIA entries.
- **Comparative biology:** *O. viverrini* and *O. felineus* cause similar disease. Fluke-plus-nitrosamine cholangiocarcinoma has been reproduced in hamsters with *O. felineus* (PMID 26453019).

## 15. Model organisms

- **Syrian golden hamster** (NCBITaxon:10036 (Mesocricetus auratus)), infected and given NDMA: this is the best-established cholangiocarcinoma model.
  - "In six of 8 hamsters (75%)" treated with DMN and *C. sinensis*, cholangiocarcinoma developed (Lee et al., 1993, PMID 8390293).
  - A 100% incidence was reported in a later study (PMID 26313366).
- **Mouse** (NCBITaxon:10090 (Mus musculus)):
  - Fibrosis models: TLR4-knockout mice (PMID 28634394) and NOX/ROS studies (PMID 34071467).
  - C3H/He mice are an "incompatible" cholangiocarcinoma model (Uddin et al., 2016, PMID 27417082).
  - Mice are generally less susceptible to infection than rats or rabbits.
- **Rat** (NCBITaxon:10116 (Rattus norvegicus)): Sprague–Dawley rats infected and given NDMA, an exploratory cholangiocarcinoma model from 2025 (PMC12801685).
- **In vitro:**
  - H69 human cholangiocytes (PMID 34071467)
  - LX-2 human hepatic stellate cells (TLR4 and TGF-β/Smad studies)
- **What the models capture:** Periductal fibrosis, inflammation, ROS production, and cholangiocarcinoma when a co-carcinogen is given.
- **Limitations:**
  - Tumours need a chemical co-carcinogen.
  - Mice are hard to infect.
  - Long-term human co-factors such as alcohol, HBV, and diet are not modelled.
- **Genetic models:** TLR4 knockout mice are used for mechanism studies. No parasite-specific genetic resources were found in MGI or IMPC.

---

### Sources (in addition to the PMIDs cited inline)
- PMC review articles: [PMC4933995](https://pmc.ncbi.nlm.nih.gov/articles/PMC4933995), [PMC3710150](https://pmc.ncbi.nlm.nih.gov/articles/PMC3710150)
- Mechanism: [PMC7945307](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC7945307/), [PMC5478609](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC5478609/), [PMC8227395](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC8227395/)
- Rat model: [PMC12801685](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC12801685/)
- Diagnostics: [PMC3466177](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC3466177/), [PMC3816101](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC3816101/)
- Genome and treatment: [PMC3333777](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC3333777/), [PMC3588115](https://pmc.ncbi.nlm.nih.gov/articles/PMC3588115)
- Burden: [PMC12729697](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC12729697/), [PMC11340111](https://pmc.ncbi.nlm.nih.gov/articles/PMC11340111)
- Trials and treatment comparisons: [NCT07074444](https://clinicaltrials.gov/study/NCT07074444), [ISRCTN46268871](https://www.isrctn.com/ISRCTN46268871), [2 Minute Medicine summary](https://www.2minutemedicine.com/praziquantel-biltricide-is-associated-with-higher-cure-rate-than-albendazole-zentel-in-the-treatment-of-clonorchiasis/), [Frontiers in Pharmacology 2026](https://www.frontiersin.org/journals/pharmacology/articles/10.3389/fphar.2026.1878617/full)
- Identifiers: [MeSH D003003](https://meshb.nlm.nih.gov/record/ui?ui=D003003), [ICD-10 B66.1](https://gesund.bund.de/en/icd-code-suche/b66-1), [KEGG H01610](https://www.kegg.jp/entry/H01610), [DOID:13767](https://disease-ontology.org/term/DOID:13767/owl)
- Ontology IDs: EBI OLS4 API (https://www.ebi.ac.uk/ols4)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 36 |
| Resolved | 35 |
| Unresolved (possible confabulation) | 1 |
| Unverifiable | 0 |
| Quoted claims checked | 17 |
| Quoted claims found in source | 16 |
| Quoted claims **not** found in source | 1 |
| References weighed for topical relevance | 35 |
| On topic | 16 |
| Off topic | 1 |

### Unresolved references

These identifiers did not resolve to a record and may be fabricated. A lookup that failed for transport reasons is indistinguishable from one that failed because the record does not exist, so spot-check before acting on them:

- `PMC:PMC12801685` (4 mentions) - Identifier did not resolve to a record

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:15620559` *(abstract only)*: "a key foodborne zoonosis"
  - Text part not found as substring: 'a key foodborne zoonosis' (note: only abstract available for PMID:15620559, full text may contain this excerpt)

### References that may not be about this subject

These identifiers resolve, so they are not fabrications, but the records they resolve to share almost none of this report's vocabulary. That is a clue and not a verdict - a paper can be relevant in ways its title and abstract do not spell out - so read them before deciding:

- `DOI:10.3389/fphar.2026.1878617` (2 mentions) - Empirical therapy for hepatic lesions in suspected clonorchiasis: a comparative efficacy analysis of Albendazole and Praziquantel
  - shared terms: praziquantel

Weighed against this report's own most characteristic terms: `infection`, `cholangiocarcinoma`, `bile`, `cause`, `fluke`, `duct`, `human`, `found`, `sinensis`, `fish`, `gene`, `cell`, `ncbitaxon`, `fibrosis`, `disease`, `biliary`, `qian`, `raw`, `genetic`, `praziquantel`.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 67 |
| Resolved | 64 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 2 |
| Not in the configured ontologies | 1 |
| Terms whose name was checked | 60 |
| Terms named correctly | 60 |
| Terms named as a **different** term | 0 |

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `DOID:13767` (5 mentions), reported as "DOID"

64 of 67 terms resolved to a current term; the rest could not be looked up either way.