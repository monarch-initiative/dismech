---
provider: claude_code
model: claude-haiku-4-5-20251001, claude-opus-5[1m]
cached: false
start_time: '2026-12-05T19:38:08.036821'
end_time: '2026-12-05T19:53:00.896643'
duration_seconds: 892.86
template_file: templates/disease_pathophysiology_research.md
template_sha: f452f0a9c7e3536175154b9683c45663f686f283
template_variables:
  disease_name: Plexiform Fibrohistiocytic Tumor
  mondo_id: ''
  category: Cancer
  causal_genes: not recorded
  omim_id: not recorded
  synonyms: PFHT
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
  - claude-haiku-4-5-20251001
  - claude-opus-5[1m]
  web_search_requests: 17
  num_turns: 67
  total_cost_usd: 4.388244
  session_id: 23d17e94-cc3e-41f1-952c-75ac182dc46e
  stop_reason: end_turn
  tool_calls: 66
  retrieval_calls: 66
  assistant_text_blocks: 2
citation_count: 56
reference_validation:
  total_references: 50
  verified: 50
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 69
  quotes_valid: 38
  quotes_unsupported: 31
  unsupported_quote_references:
  - DOI:10.1097/PAS.0000000000002624
  - PMID:9042292
  - PMID:36071257
  - PMID:42665406
  - PMC:PMC13531122
  - PMID:10366148
  - PMID:28255491
  - PMC:PMC5306968
  - PMID:24274718
  - PMID:9973942
  - PMC:PMC13818869
  - PMID:17870015
  - PMID:2847569
  - PMC:PMC11189233
  relevance_assessed: 50
  on_topic: 28
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 51
  verified: 39
  not_found: 0
  obsolete: 0
  unverifiable: 12
  confabulation_rate: 0.0
  unresolvable_prefixes:
  - OMIA
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Plexiform Fibrohistiocytic Tumor
- **MONDO ID:**  (if available)
- **Causal gene(s):** not recorded
- **OMIM:** not recorded
- **Synonyms:** PFHT
- **Category:** Cancer

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Plexiform Fibrohistiocytic Tumor** covering all of the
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

I'll research this now. Starting with identifiers and core clinical literature.

# Plexiform Fibrohistiocytic Tumor (PFHT) — Comprehensive Disease Characteristics Report

**Prepared:** 5 December 2026 | **Category:** Cancer (soft tissue / cutaneous mesenchymal neoplasm) | **Report scope:** Sections 1–15 of the disease-characteristics template

---

## Interpretation note and critical disambiguation (read first)

**There is no causal gene for plexiform fibrohistiocytic tumor.** The template records "Causal gene(s): not recorded," and that is correct in substance, not merely an omission: PFHT is a sporadic somatic mesenchymal neoplasm with **no recurrent cytogenetic or molecular genetic abnormality identified to date**. The largest modern molecular series (39 tumors) states that "all tested cases were negative for significant mutations or fusion events" ([Thangaiah et al., *Virchows Arch* 2022; PMID 36071257](https://pubmed.ncbi.nlm.nih.gov/36071257/)). The most recent review likewise concludes that "molecular genetic analyses failed to detect significant mutations or fusion events" ([Nishio, Koga & Aoki, *In Vivo* 2026; PMID 42665406](https://pmc.ncbi.nlm.nih.gov/articles/PMC13531122/)). Any gene-level annotation in a knowledge base entry should therefore be modelled as *candidate/single-case* or *reactive-marker*, never as causal.

**Four look-alike entities are easy to conflate with PFHT, and the published molecular alterations frequently attributed to PFHT in secondary sources actually belong to its mimics.** I verified each attribution against the primary record:

| Entity | Molecular finding | Correct attribution (verified this session) |
|---|---|---|
| **Plexiform fibrohistiocytic tumor (PFHT)** | *None recurrent* | PMID 36071257; PMID 42665406 |
| **Plexiform myofibroblastoma / plexiform myofibroblastic tumor** | `SH3PXD2B::FER` fusion (single case) | PMID 39660974 — "a novel in-frame SH3PXD2B::FER fusion gene"; the paper is about *plexiform myofibroblastic tumor*, **not** PFHT |
| **Cellular neurothekeoma (CNTK)** | 9p21.3 deletions encompassing *CDKN2A*(p16), ± *MTAP* | PMID 42988455 — "recurrent deletions on chromosome 9p21.3, encompassing CDKN2A (p16)" in *cellular neurothekeoma* |
| **Plexiform neurofibroma** | Biallelic *NF1* loss | Distinct nerve-sheath tumour of NF1; unrelated entity despite the shared word "plexiform" |

A fifth confusable name, **plexiform fibromyxoma**, is a gastric tumour and is unrelated. This report is about the entity defined by [Enzinger & Zhang 1988 (PMID 2847569)](https://pubmed.ncbi.nlm.nih.gov/2847569/), ICD-O **8835/1**.

---

## 1. Disease Information

### Overview

Plexiform fibrohistiocytic tumor is a rare, locally aggressive, rarely metastasizing mesenchymal neoplasm of the dermis and subcutis, defined by a **biphasic cellular composition arranged in a plexiform (multinodular, net-like) architecture**: nodules of mononuclear histiocytoid cells with osteoclast-like multinucleated giant cells, intermingled with fascicles of spindled fibroblastic/myofibroblastic cells. It was delineated as an entity in 1988 from 65 cases: "a neoplasm occurring primarily in children and young adults, displaying features resembling both fibrous histiocytoma and fibromatosis," showing a "multinodular or plexiform proliferation of histiocyte- and fibroblast-like cells associated with multinuclear giant cells" ([PMID 2847569](https://pubmed.ncbi.nlm.nih.gov/2847569/)).

The current review characterises it as "a rare locally aggressive and rarely metastasizing mesenchymal neoplasm" belonging to the fibrohistiocytic tumour group of the WHO classification ([PMID 42665406](https://pmc.ncbi.nlm.nih.gov/articles/PMC13531122/)). In WHO terms it sits in the **intermediate (rarely metastasizing)** biological-potential category — described in the radiology literature as "a classic example in this group" ([*Eur J Radiol* 2021 WHO 2020 update](https://www.ejradiology.com/article/S0720-048X(21)00418-6/fulltext)). It is retained in the **2026 WHO Classification of Tumours of Soft Tissue and Bone, 6th edition (STB6)**; the chapter was renamed from "fibrohistiocytic tumors" to "**Fibrohistiocytic and synovial tumors**" ([Hornick, Bovée, Antonescu et al., *Am J Surg Pathol* 2026; PMID 42839882; DOI 10.1097/PAS.0000000000002624](https://pubmed.ncbi.nlm.nih.gov/42839882/)).

### Key identifiers (all verified this session)

| System | Identifier | Notes |
|---|---|---|
| **MONDO** | **None** | No MONDO class exists. Nearest broader class recorded as `skos:broadMatch` → **MONDO:0006424** (soft tissue neoplasm). Curation request open: [monarch-initiative/dismech issue #19546](https://github.com/monarch-initiative/dismech/issues/19546) — "MONDO has no class of its own for this tumour, so the title carries no MONDO ID" |
| **ICD-O-3** | **8835/1** | /1 = uncertain/borderline behaviour |
| **ICD-11 (MMS)** | **XH4GL1** | Morphology code; grouped under 2F7C, neoplasms of uncertain behaviour of connective or other soft tissue |
| **ICD-10** | C96 (per [Wikipedia infobox](https://en.wikipedia.org/wiki/Plexiform_fibrohistiocytic_tumor)) | ⚠ Low confidence — C96 is "other and unspecified malignant neoplasms of lymphoid/haematopoietic/related tissue" and is a poor fit. ICD-10 has no dedicated rubric; D48.1/D48.5 would be the usual coding route. Flag as unverified. |
| **NCIt** | **C6493** Plexiform Fibrohistiocytic Tumor; **C188975** Childhood Plexiform Fibrohistiocytic Tumor; **C6721** Chest Wall Plexiform Fibrohistiocytic Tumor | NCIt v26.11e via EVS Explore. C6493 definition: "An intermediate fibrohistiocytic neoplasm of the skin that usually affects children and young adults. It is a multinodular, poorly circumscribed tumor…" |
| **SNOMED CT** | **1293019004** (disorder); **128743009** (morphologic abnormality); **404011000** (plexiform fibrohistiocytic tumor of skin, disorder) | Retrieved via EBI OLS4 |
| **MeSH** | **None** | NCBI MeSH E-utilities search for "plexiform AND fibrohistiocytic" returned `<Count>0</Count>` |
| **OMIM** | **Not applicable** | Not a Mendelian disorder; no OMIM entry retrieved |
| **Orphanet** | **None found** | No ORPHA entry retrieved; OLS4 query across ORDO returned `numFound: 0` |
| **Wikidata** | Q16885443 | |
| **UMLS/other** | Not retrieved this session | |

### Synonyms and alternative names

- **PFHT**, **PFT** (used in [PMID 11493305](https://pubmed.ncbi.nlm.nih.gov/11493305/)), **PFH** (used in [PMID 39091548](https://pubmed.ncbi.nlm.nih.gov/39091548/))
- Plexiform fibrohistiocytic tumour (British spelling)
- Plexiform fibrohistiocytic tumor of skin
- *Historical/overlapping, now discouraged:* "plexiform xanthomatous tumor" ([Michal, *Am J Dermatopathol* 1994; PMID 7802167](https://pubmed.ncbi.nlm.nih.gov/7802167/))
- *Not synonyms (see disambiguation above):* plexiform neurofibroma, plexiform myofibroblastoma, cellular neurothekeoma, plexiform fibromyxoma

### Provenance of the evidence base

All knowledge of PFHT derives from **aggregated disease-level resources built from pathology-referral case series and individual case reports** — principally the AFIP consultation archive, Mayo Clinic, Brigham/Mayo–Erlangen consultation files, and single-institution series. **There are no EHR-derived cohorts, no population registry data (no SEER/GBD-level incidence), and no natural-history or prospective registry studies.** The total published experience is approximately **82 PubMed-indexed records** for the exact phrase "plexiform fibrohistiocytic tumor," of which perhaps 6 are series of ≥10 patients. This is a substantial limitation that should be recorded explicitly in any knowledge-base entry.

---

## 2. Etiology

### Disease causal factors

**Unknown.** The etiology and pathogenesis of PFHT are explicitly undetermined across all retrieved sources. [Wikipedia's summary of the literature](https://en.wikipedia.org/wiki/Plexiform_fibrohistiocytic_tumor) states: "Plexiform fibrohistiocytic tumor's pathogenesis is unclear."

- **Not infectious.** No pathogen association reported.
- **Not inherited.** No Mendelian inheritance, no germline predisposition gene identified.
- **Somatic/clonal.** Clonality is supported by the demonstration of clonal karyotypic abnormalities in a small number of cases (Section 4), but no driver has been found.
- **Cell of origin disputed.** The two competing hypotheses are (a) a true fibrohistiocytic lineage and (b) a **myofibroblastic** lineage. The myofibroblastic argument comes from ultrastructure and SMA reactivity: Hollowood, Holley & Fletcher titled their study "Plexiform fibrohistiocytic tumour: clinicopathological, immunohistochemical and ultrastructural analysis **in favour of a myofibroblastic lesion**" ([*Histopathology* 1991; PMID 1723956](https://pubmed.ncbi.nlm.nih.gov/1723956/)); Zelger et al. described lesions "comprised mainly of myofibroblasts" ([PMID 9042292](https://pubmed.ncbi.nlm.nih.gov/9042292/)); Redlich et al. open with "Plexiform fibrohistiocytic tumors are rare lesions of **proposed myofibroblastic origin**" ([PMID 9973942](https://pubmed.ncbi.nlm.nih.gov/9973942/)). The 2022 "null cell" data (Section 6) propose a third possibility: that neither the histiocytes nor most spindle cells are neoplastic.

### Risk factors

**Genetic risk factors**
- No susceptibility locus, GWAS signal, modifier gene, or carrier state has been reported. No ClinVar/ClinGen/GWAS Catalog entries were retrievable for this entity.
- **One reported co-occurrence with a cancer-predisposition syndrome:** among 39 tumours, "one patient with neurofibromatosis type 1 presented with metachronous finger and back tumors" ([PMID 36071257](https://pubmed.ncbi.nlm.nih.gov/36071257/)). This is a single observation in a referral series and **does not establish NF1 as a predisposition factor**; it is also exactly the kind of observation that creates PFHT/plexiform-neurofibroma confusion. Record as anecdotal co-occurrence only.

**Environmental / demographic risk factors**
- **Age** — the dominant risk determinant. Median age 14.5 y ([PMID 2847569](https://pubmed.ncbi.nlm.nih.gov/2847569/)); mean 14.6 y ([PMID 10366148](https://pubmed.ncbi.nlm.nih.gov/10366148/)); median 20 y ([PMID 17870015](https://pubmed.ncbi.nlm.nih.gov/17870015/)); median 21 y ([PMID 36071257](https://pubmed.ncbi.nlm.nih.gov/36071257/)); median 17 y ([PMID 38884116](https://pubmed.ncbi.nlm.nih.gov/38884116/)). "87% of patients under the age of 37 years."
- **Sex** — a female excess in most, but not all, series (see Section 9 for the discordance).
- **Preceding trauma** — reported in a minority of cases but unquantified and of unproven causal relevance: "preceding trauma has been reported in a few cases."
- **No** established link to radiation, chemical/occupational exposure, smoking, alcohol, diet, obesity, or immunosuppression. No CTD/TOXNET/EPA exposure associations retrievable.
- **Family history** — no familial clustering reported.

### Protective factors

**None identified, genetic or environmental.** No protective allele, dietary factor, or lifestyle exposure has been studied. This is a true evidence gap, not a negative finding.

### Gene–environment interactions

**No data.** No GxE study exists for PFHT; no PheGenI or CTD entries. Not assessable given the absence of any identified genetic factor.

---

## 3. Phenotypes

PFHT is phenotypically narrow: it is a **localised, solitary soft-tissue lesion**, and essentially all "phenotypes" are local tumour manifestations plus the rare consequences of metastasis. There is **no HPO annotation set for this disease**, and no OMIM/Orphanet clinical-synopsis entry exists.

### Core phenotypes

| Phenotype | Type | Frequency | Onset | Severity | Progression | Suggested HPO term |
|---|---|---|---|---|---|---|
| **Painless dermal/subcutaneous nodule or mass** | Physical manifestation / clinical sign | ~100% (defining feature) | Childhood–young adult; congenital cases exist | Mild locally | Slowly progressive | **HP:0001482** subcutaneous nodule; **HP:0008069** neoplasm of the skin |
| **Slow growth over months–years** | Clinical course | ~100% | — | Mild | Progressive | (no specific HPO; consider HP:0012835 *left*-type modifiers not applicable) |
| **Small lesion size (<3 cm typical)** | Physical | Majority | — | Mild | — | — |
| **Poorly demarcated / ill-defined margins** | Clinical sign | ~100% | — | — | — | — |
| **Elevation of overlying skin ± central dimpling** | Physical | Frequent | — | Mild | Stable | — |
| **Upper-extremity location** | Localisation | 41–64% | — | — | — | — |
| **Pain / tenderness** | Symptom | Uncommon (tumour is characteristically painless) | — | Mild–moderate when present | Variable | **HP:0012531** pain |
| **Skin ulceration** | Physical | Rare | Congenital cases reported | Moderate | — | **HP:0200041** skin ulcer |
| **Regional lymphadenopathy (nodal metastasis)** | Clinical sign | ~6% (2 series); 2/65 in the original series | Usually *after* local recurrence; mean interval 22 months | Moderate–severe | Progressive | **HP:0002716** lymphadenopathy |
| **Pulmonary metastasis** | Imaging/clinical | 0% in several series; 3/16 (19%) in one | Late | Severe | Progressive | **HP:0100526** neoplasm of the lung |
| **Soft-tissue sarcoma behaviour (intermediate malignancy)** | Disease-level | — | — | — | — | **HP:0030448** soft tissue sarcoma (approximate; PFHT is intermediate-grade, not a sarcoma *sensu stricto*) |

Supporting quotes: "typically presents as a small, slow-growing, painless, dermal or subcutaneous mass," "poorly demarcated," "usually <3 cm diameter," "may elevate overlying skin," "occasional central dimpling," "median preoperative duration: 6–12 months," "no evidence of spontaneous healing" ([PMID 42665406](https://pmc.ncbi.nlm.nih.gov/articles/PMC13531122/)). "Patients typically presented with small, painless masses averaging 2.5 cm that enlarged slowly over months to years" ([PMID 10366148](https://pubmed.ncbi.nlm.nih.gov/10366148/)). Size range across the literature: 0.3–8.5 cm ([PMID 28255491](https://pmc.ncbi.nlm.nih.gov/articles/PMC5306968/)); 0.4–6.1 cm, median 1.5 cm in the Thangaiah series ([PMID 36071257](https://pubmed.ncbi.nlm.nih.gov/36071257/)).

### Unusual presentations (documented, rare)

- **Congenital PFHT** — present at birth; documented in two series and in individual reports. An ulcerated congenital form presented as "a progressively infiltrating and painful congenital ulcerated plaque on the back of his left foot" ([Nieto et al., *Pediatr Dermatol* 2018; PMID 30168190](https://pubmed.ncbi.nlm.nih.gov/30168190/)); a congenital foot tumour in a 4-year-old boy ([Demiri et al. 2021; PMID 34621916](https://pubmed.ncbi.nlm.nih.gov/34621916/)); three infancy cases ([Leclerc et al., *J Cutan Pathol* 2005; PMID 16115057](https://pubmed.ncbi.nlm.nih.gov/16115057/)).
- **Clinical mimicry of a cyst** — "masquerading as ganglion cyst" ([PMID 28255491](https://pmc.ncbi.nlm.nih.gov/articles/PMC5306968/)); mimicking a thyroglossal duct cyst in the central neck of a 40-year-old woman ([Goh & Petersson, *Head Neck Pathol* 2020; PMID 30758757](https://pubmed.ncbi.nlm.nih.gov/30758757/)).
- **Intraosseous PFHT** — a single reported case in the distal left fibula of a 21-year-old man, radiologically "a lytic lesion… consistent with a non-aggressive lesion with low biological activity" ([Yalcinkaya et al., *Pathol Int* 2013; PMID 24274718](https://pubmed.ncbi.nlm.nih.gov/24274718/)).
- **Giant PFHT** of skin ([PMID 9088477](https://pubmed.ncbi.nlm.nih.gov/9088477/)).

### Laboratory abnormalities

**None.** No blood, urine, enzyme, or circulating-biomarker abnormality is associated with PFHT. There is no LOINC-codable disease-specific analyte. Diagnosis is entirely morphological.

### Behavioural changes

**None.** No neuropsychiatric or behavioural phenotype; no DSM/RDoC relevance.

### Quality-of-life impact

**No published QoL data.** No EQ-5D, SF-36, PROMIS, or disease-specific PRO study of PFHT was retrievable. Inference (to be labelled as such in a knowledge base): QoL impact derives mainly from (a) repeated surgery for ill-defined, recurrence-prone lesions in functionally and cosmetically sensitive sites — fingers, hand, wrist, face, ear — and (b) long-term surveillance anxiety. The use of **Mohs micrographic surgery** specifically "because of the ill-defined borders and the need for tissue conservation" in an 11-year-old girl's axilla ([PMID 11493305](https://pubmed.ncbi.nlm.nih.gov/11493305/)), and the recommendation of Mohs "for cosmetically sensitive areas" ([PMID 42665406](https://pmc.ncbi.nlm.nih.gov/articles/PMC13531122/)), are the closest proxies in the literature for a recognised functional/cosmetic burden.

---

## 4. Genetic / Molecular Information

### Causal genes

**None.** No gene is established as causal for PFHT. There is no OMIM entry, no ClinVar variant set, no HGMD entry, and no gene panel that targets PFHT.

### Pathogenic variants

**No pathogenic or likely-pathogenic variant class is defined for this disease.** ACMG/AMP germline classification is not applicable (this is a somatic neoplasm with no known driver). Allele-frequency and gnomAD analysis are not applicable. The following are the *only* molecular observations in the primary literature:

**Negative/exclusionary molecular evidence (the dominant finding)**
- 39 tumours: "All tested cases were negative for significant mutations or fusion events" ([PMID 36071257](https://pubmed.ncbi.nlm.nih.gov/36071257/)).
- Paediatric case with FISH and array-CGH: these "failed to detect any numerical or quantitative genomic anomaly," and the authors conclude that "**a molecular diagnosis of plexiform fibrohistiocytic tumor with the currently available tools is not reliable**" ([Leclerc-Mercier et al., *Pediatr Dermatol* 2011; PMID 21261704](https://pubmed.ncbi.nlm.nih.gov/21261704/)).
- Cellular neurothekeoma and PFHT "cannot be distinguished by immunohistochemical or molecular diagnostic means" ([Wartchow et al., *Ultrastruct Pathol* 2009; PMID 19929176](https://pubmed.ncbi.nlm.nih.gov/19929176/)).
- Summary position of the current review: "no specific molecular aberrations have been identified, and further studies are required to elucidate the characteristic cytogenetic/molecular alterations associated with PFHT" ([PMID 42665406](https://pmc.ncbi.nlm.nih.gov/articles/PMC13531122/)).

**Gene-level observations to record as non-causal**

| Gene | HGNC | Observation | Status |
|---|---|---|---|
| **CSF1** | HGNC:2432 | CSF1 mRNA detected by RNAscope CISH in "null cells" in **7 of 10** cases; proposed as the driver of a landscape effect | Expression finding only; no *CSF1* rearrangement, mutation, or amplification tested/reported ([PMID 36071257](https://pubmed.ncbi.nlm.nih.gov/36071257/)) |
| **CCND1** (cyclin D1) | HGNC:1582 | Protein overexpressed in **8/8** cases; FISH in 6 cases showed "**no amplification or break of the *CCND1* gene**" | Protein overexpression without genomic alteration; mechanism unexplained ([PMID 38884116](https://pubmed.ncbi.nlm.nih.gov/38884116/)) |
| **CSF1R** | HGNC:2433 | Not directly assayed in PFHT; relevant as the receptor in the inferred landscape-effect model | Inferred only |
| **CD68 / CD163 / CD11c** | HGNC:1693 / HGNC:1631 / — | Markers of the *recruited, probably reactive* histiocyte population | Diagnostic markers, not genetic |
| *NF1* (HGNC:7765), *CDKN2A* (HGNC:1787), *MTAP* (HGNC:7413), *FER* (HGNC:3655), *SH3PXD2B* (HGNC:29242) | — | **Do not annotate to PFHT.** These belong to mimic entities (see disambiguation table). | Mis-attribution risk |

**Somatic vs germline:** all documented abnormalities are **somatic**; no germline component. **Functional consequence:** unknown — no LoF/GoF/dominant-negative mechanism has been demonstrated for any gene in PFHT.

### Chromosomal abnormalities

Clonal karyotypic change has been demonstrated in **only three reported cases**, each different, confirming clonality but revealing no recurrent pattern ([PMID 42665406](https://pmc.ncbi.nlm.nih.gov/articles/PMC13531122/): "Clonal chromosomal aberrations detected in only three cases… Simple karyotypes with one or few rearrangements").

1. `46,XY,−6,−8,del(4)(q25q31),del(20)(q11.2),+der(8)t(8;?)(p22;?),+mar` — "the first report of chromosome findings in this recently described histological entity" ([Smith, Fletcher, Smith & Gusterson, *Cancer Genet Cytogenet* 1990; PMID 2164878](https://pubmed.ncbi.nlm.nih.gov/2164878/))
2. `46,XY,t(4;15)(q21;q15)` as the sole anomaly — a "simpler karyotype… compared with previous findings, illustrating cytogenetic heterogeneity" ([Redlich et al., *Cancer Genet Cytogenet* 1999; PMID 9973942](https://pubmed.ncbi.nlm.nih.gov/9973942/))
3. `46,X,del(X)(q13)[3]/46,XX[23]` — minority clone; FISH/array-CGH negative ([PMID 21261704](https://pubmed.ncbi.nlm.nih.gov/21261704/))

One secondary source also reports "numerous telomeric associations involving multiple chromosomes" in cytogenetic preparations; this is a non-specific culture/karyotype observation and should be recorded at low confidence.

### Modifier genes

**None identified.**

### Epigenetic information

**No data.** No DNA-methylation profile, methylation-classifier assignment, histone-modification study, or chromatin analysis of PFHT was retrievable. No ENCODE/Roadmap/DiseaseMeth entry. Notably, PFHT has **not** been included in the sarcoma methylation-classifier literature retrieved here — a clear, tractable research gap given that methylation classification has resolved other "no-recurrent-driver" mesenchymal entities.

---

## 5. Environmental Information

- **Environmental factors:** None established. No toxin, radiation, pollutant, or occupational exposure has been linked to PFHT. No CTD or EPA association retrievable.
- **Trauma:** Antecedent trauma is reported in a small number of cases, but with no controlled data and no plausible mechanism established; given the hand/wrist/forearm predilection in children, recall bias and incidental injury to a pre-existing lesion are at least as likely as causation. Record as **weak/anecdotal**.
- **Lifestyle factors:** None studied. The paediatric age distribution makes smoking, alcohol, and diet implausible as primary determinants.
- **Infectious agents:** None. No bacterial, viral, fungal, or parasitic association reported. Not applicable.

---

## 6. Mechanism / Pathophysiology

### Ordered causal chain

The honest state of the field is that **the initiating lesion is unknown**, so the chain below starts at the first *demonstrated* step and labels every inferential link. The strongest mechanistic hypothesis is the **CSF1-driven "landscape effect"** proposed in 2022.

1. **An unidentified somatic genetic or epigenetic event** occurs in a resident dermal/subcutaneous mesenchymal progenitor — *inferred*. Supporting evidence is indirect: clonal karyotypic abnormalities in three cases ([PMIDs 2164878, 9973942, 21261704](https://pubmed.ncbi.nlm.nih.gov/2164878/)) establish clonality without identifying the event. **This step leads to** →
2. **Emergence of a small clonal population of marker-negative mononuclear cells** ("null cells": CD163-negative, CD11c-negative) within the histiocytoid nodules — *demonstrated by immunophenotype*. "Immunohistochemistry identified CD163/CD11c-positive histiocytes and cells negative for both markers ('null cells') within histiocytoid nodules"; the Ki-67 labelling index was "very low (<5%), with positive cells representing 'null cells'" — i.e., **the proliferating compartment is the null-cell compartment**, not the histiocytes ([PMID 36071257](https://pubmed.ncbi.nlm.nih.gov/36071257/)). **This leads to** →
3. **Dysregulated CSF1 (macrophage colony-stimulating factor) production by the null cells** — *demonstrated by RNAscope chromogenic in situ hybridisation in 7/10 cases*: "CSF1 expression appeared in 'null cells' in 7 of 10 cases." The 2026 review restates this as "CSF1 mRNA expression in a subset of the mononuclear cells" ([PMIDs 36071257, 42665406](https://pubmed.ncbi.nlm.nih.gov/36071257/)). **This results in** →
4. **Paracrine recruitment and expansion of non-neoplastic CSF1R-expressing monocytes/macrophages into the lesion** — *inferred from the CSF1 data plus the well-characterised precedent in tenosynovial giant cell tumour (TGCT)*. The review states explicitly that "CSF1 production by these cells might result in recruitment of non-neoplastic histiocytes" ([PMID 42665406](https://pmc.ncbi.nlm.nih.gov/articles/PMC13531122/)). The mechanistic template comes from TGCT, where "CSF1 overexpression by a small percentage of neoplastic synovial-lining cells leads to the recruitment of non-neoplastic chronic inflammatory cells, including CSF1R-expressing macrophages, creating a tumor 'landscape'" ([review of CSF1/CSF1R in TGCT](https://pmc.ncbi.nlm.nih.gov/articles/PMC13818869)). **This leads to** →
5. **Branch 5a — Macrophage fusion into osteoclast-like multinucleated giant cells.** Sustained CSF1/CSF1R signalling, with RANKL co-stimulation, is the canonical route to osteoclastic differentiation of monocytes. In PFHT this yields the diagnostic osteoclast-like giant cells, present in 41/66 AFIP cases, "particularly in histiocytic variants" ([PMID 17870015](https://pubmed.ncbi.nlm.nih.gov/17870015/)). *Inferred* — the RANKL axis has not been directly assayed in PFHT. **Produces** → the histiocytoid nodule with giant cells.
6. **Branch 5b — Recruitment/activation of a myofibroblastic spindle-cell compartment.** These cells express SMA and vimentin, show rough ER and collagen bundles ultrastructurally, and were argued to be the lesional cell in the pre-2022 literature ([PMIDs 1723956, 9042292, 24274718](https://pubmed.ncbi.nlm.nih.gov/1723956/)). Whether they are neoplastic or reactive is **unresolved**; the null-cell model implies "the bulk of the tumor masses comprising recruited and reactive cell populations" ([PMID 36071257](https://pubmed.ncbi.nlm.nih.gov/36071257/)). **Produces** → the fascicular spindle-cell component and its collagenous matrix.
7. **Assembly of the two compartments into the plexiform architecture.** Nodules of 5a embedded in fascicles of 5b, following the planes of the deep dermis, subcutaneous septa and superficial fascia, generate the "plexiform growth pattern of small- to medium-sized nodules" ([PMID 17870015](https://pubmed.ncbi.nlm.nih.gov/17870015/)). **This results in** →
8. **Infiltrative, margin-crossing local growth.** The infiltrative front extends along fat lobules and fascial planes, with perineural growth in 5/66 and peri-Pacinian growth in 2/66 ([PMID 17870015](https://pubmed.ncbi.nlm.nih.gov/17870015/)) and far-reaching "tongue-like extensions composed of variably cellular, fibroblastic/fibromatosis-like areas [that] reached far from the epicenter of the tumor" and "multifocally involved the surgical margins" ([PMID 30758757](https://pubmed.ncbi.nlm.nih.gov/30758757/)). **This directly causes** →
9. **Clinical manifestation 1: a painless, poorly demarcated, slowly enlarging dermal/subcutaneous mass**, and **Clinical manifestation 2: local recurrence after excision** (10.3–40% across series), because the radiologically and macroscopically invisible tongues of tumour are left behind. **Low proliferative index + infiltrative architecture = slow growth with high recurrence**, which is precisely the observed phenotype.
10. **Rare branch: lymphatic then haematogenous dissemination.** Regional lymph-node metastasis occurs in ~6%, characteristically *after* local recurrence, at a mean interval of ~22 months; pulmonary metastasis is rarer still. The mechanism is undefined — no epithelial–mesenchymal-transition, angiogenic, or immune-escape correlate has been studied in PFHT, and lymphovascular invasion is rare to absent histologically (none in 66 AFIP cases; 1/22 in the Mayo series) — so metastasis is a **mechanistically unexplained** behaviour in this tumour. **In one reported patient this led to death** ([PMID 9130995](https://pubmed.ncbi.nlm.nih.gov/9130995/)).

### Checklist coverage

- **Molecular pathways:** The only pathway with direct evidence is **CSF1→CSF1R signalling** (step 3–4), a receptor-tyrosine-kinase pathway feeding PI3K-AKT and RAS-MAPK in recipient macrophages — *the downstream arms are inferred from CSF1R biology generally, not demonstrated in PFHT*. **Cyclin D1/CDK4-6–RB cell-cycle control** is implicated by uniform cyclin D1 protein overexpression without *CCND1* genomic alteration ([PMID 38884116](https://pubmed.ncbi.nlm.nih.gov/38884116/)) — the upstream cause of that overexpression is unknown. No Wnt, mTOR, Hedgehog, or Notch involvement has been demonstrated. Suggested pathway anchors: KEGG hsa04380 (osteoclast differentiation), hsa04060 (cytokine–cytokine receptor interaction), hsa04110 (cell cycle).
- **Cellular processes:** monocyte recruitment and chemotaxis; macrophage differentiation; cell–cell fusion/multinucleation; myofibroblastic differentiation and collagen deposition; low-rate cell-cycle progression. Apoptosis, autophagy, and senescence have not been studied. Necrosis is **characteristically absent** ([PMIDs 17870015, 42665406](https://pubmed.ncbi.nlm.nih.gov/17870015/)).
- **Protein dysfunction:** No misfolding, aggregation, LoF, or GoF protein lesion identified. Ultrastructure shows normal organelles — "rough endoplasmic reticulum and collagen bundles in the spindle cells suggested fibroblastic differentiation… multiple large electron-dense lysosomal granules in histiocytoid cells" ([PMID 24274718](https://pubmed.ncbi.nlm.nih.gov/24274718/)); zebra-body-like inclusions and fibripositors have also been described ([PMID 21070169](https://pubmed.ncbi.nlm.nih.gov/21070169/)).
- **Metabolic changes:** **No data.** No metabolomic, lipidomic, or energy-metabolism study of PFHT exists.
- **Immune system involvement:** Prominent but almost certainly *reactive rather than causal*. A chronic inflammatory infiltrate is "often present" ([PMID 42665406](https://pmc.ncbi.nlm.nih.gov/articles/PMC13531122/)), and the bulk of the lesion may be recruited immune cells (step 4). No autoimmunity, no immunodeficiency association.
- **Tissue damage mechanisms:** Mechanical displacement and infiltration of dermis, subcutaneous fat, fascia and occasionally skeletal muscle; stromal remodelling with myxoid or hyalinised change; rare ulceration. **No** oxidative-stress, ischaemic, or necrotic mechanism demonstrated.
- **Biochemical abnormalities:** None. No enzyme deficiency, receptor defect, or channelopathy.
- **Epigenetic changes:** None studied (see Section 4).
- **Molecular profiling:** **Transcriptomics** — none published beyond targeted *CSF1* ISH; no GEO/ArrayExpress dataset retrievable. **Proteomics** — none; no PRIDE dataset. **Metabolomics/lipidomics** — none. **Genomic structural features** — only the three karyotypes above; one array-CGH, negative.
- **Advanced technologies:** **No single-cell, spatial-transcriptomic, multi-omic, or CRISPR/RNAi functional-genomic study of PFHT exists.** This is arguably the single highest-yield gap: the null-cell hypothesis is explicitly a cell-population hypothesis and is directly testable by scRNA-seq or spatial profiling of the histiocytoid nodule.

### Suggested ontology terms for mechanism

**GO biological process:** GO:0030316 osteoclast differentiation; GO:0072674 multinuclear osteoclast differentiation; GO:0045672 positive regulation of osteoclast differentiation; GO:1902228 positive regulation of macrophage colony-stimulating factor signaling pathway; GO:1903974 positive regulation of cellular response to macrophage colony-stimulating factor stimulus; GO:0002158 osteoclast proliferation; GO:0036179 osteoclast maturation (all verified in OLS4).

**Cell Ontology (CL):** CL:0000235 macrophage; CL:0000861 elicited macrophage; CL:0000864 tissue-resident macrophage; CL:0000092 osteoclast; CL:0000779 multinuclear osteoclast; CL:0000778 mononuclear osteoclast; CL:0000186 myofibroblast cell; CL:0000057 fibroblast (all verified except CL:0000057, which was not individually queried this session).

**GO cellular component:** not specifically implicated; lysosome (GO:0005764) is the only compartment with ultrastructural support ("large electron-dense lysosomal granules," PMID 24274718).

---

## 7. Anatomical Structures Affected

### Organ level

- **Primary organ: skin and subcutaneous soft tissue.** "Dermal or subcutaneous soft tissue neoplasms." In the Mayo series, "all tumors involved subcutaneous adipose tissue, with extension into dermis (19%), skeletal muscle (14%), or both (14%)" ([PMID 10366148](https://pubmed.ncbi.nlm.nih.gov/10366148/)). In the AFIP series, "most occurred at the dermal/subcutaneous interface" but **22 of 66 were predominantly dermal** ([PMID 17870015](https://pubmed.ncbi.nlm.nih.gov/17870015/)) — Zelger et al. formalised this as **dermal and subcutaneous variants** ([PMID 9042292](https://pubmed.ncbi.nlm.nih.gov/9042292/)).
- **Secondary involvement:** skeletal muscle (direct extension, ~14–28%); peripheral nerve twigs (perineural growth 5/66) and Pacinian corpuscles (2/66); **regional lymph nodes** (~6%, metastatic); **lung** (rare, metastatic); **bone** (one primary intraosseous case, fibula).
- **Body systems:** integumentary (primary); musculoskeletal (secondary); lymphatic (metastatic); respiratory (metastatic).

### Tissue and cell level

- **Tissue types:** connective/fibrous tissue, adipose tissue (subcutaneous), dense irregular connective tissue of reticular dermis, superficial fascia; secondarily skeletal muscle. Epithelial and nervous tissue are **not** primarily involved (S100 and keratin consistently negative).
- **Cell populations:** histiocytoid mononuclear cells (CD68+/CD163+/CD11c+) → **CL:0000235 macrophage**; osteoclast-like multinucleated giant cells (CD68+) → **CL:0000779 multinuclear osteoclast**; spindled fibroblastic/myofibroblastic cells (SMA+, vimentin+) → **CL:0000186 myofibroblast cell** / CL:0000057 fibroblast; **"null cells"** (CD163−, CD11c−, Ki-67+, CSF1 mRNA+) — the putative neoplastic population; **no CL term exists for this population**, which is itself a useful curation observation.

### Subcellular level

No disease-defining compartment. Ultrastructural findings: lysosomes (GO:0005764) in histiocytoid cells; rough endoplasmic reticulum (GO:0005791) and extracellular collagen (GO:0005581 collagen trimer) in spindle cells ([PMID 24274718](https://pubmed.ncbi.nlm.nih.gov/24274718/)). Electron microscopy retains niche diagnostic value: "Electron microscopy may enable the accurate identification of problematic examples" distinguishing PFHT from cellular neurothekeoma ([PMID 19929176](https://pubmed.ncbi.nlm.nih.gov/19929176/)).

### Localisation and laterality

**Anatomical site distribution** (two independent datasets):

| Site | Enzinger 1988 (n=65) | Remstein 1999 (n=22) | Moosavi 2007 (n=66) | Thangaiah 2022 (n=39) | Nishio 2026 (pooled) |
|---|---|---|---|---|---|
| Upper extremity | 63.1% | 64% (fingers/hand/wrist 45%) | 28/66 (42%, mostly forearm) | 16/39 (41%) | 50% |
| Lower extremity | — | — | 16/66 (24%) | — | 20% |
| Trunk | — | — | 11/66 (17%) | — | 16% |
| Head & neck | — | — | 9/66 (14%) | — | 14% |

Classic sites within the upper limb: **shoulder, forearm, fingers, hand, wrist**. Unusual documented sites: ear, finger, foot, chest wall, submandibular region, anterior central neck, nasal wing, occipital scalp, back, fibula (intraosseous).

**Suggested UBERON terms** (verified in OLS4): UBERON:0002097 skin of body; **UBERON:0002067 dermis**; **UBERON:0002072 hypodermis**; **UBERON:0002190 subcutaneous adipose tissue**; UBERON:0002199 integument; **UBERON:0003531 forelimb skin**; **UBERON:0003533 manual digit skin**; UBERON:0001460 arm; UBERON:0002398 manus; UBERON:0001434 skeletal system (for the single osseous case); UBERON:0000029 lymph node; UBERON:0002048 lung.

**Lateralisation:** PFHT is essentially always **solitary and unilateral**. No left/right predilection has been reported. The one documented exception to solitariness is the NF1 patient with "metachronous finger and back tumors" ([PMID 36071257](https://pubmed.ncbi.nlm.nih.gov/36071257/)) — i.e., multifocality is exceptional and should prompt reconsideration of the diagnosis (plexiform neurofibromatosis, myofibromatosis).

---

## 8. Temporal Development

### Onset

- **Typical age:** childhood to young adulthood. Median 14.5 y (n=65), 14.6 y mean (n=22), 20 y (n=66), 21 y (n=39), 17 y (n=10); pooled median range 14.5–21 y. Two-thirds <20 y in the original series; 53% <20 y in the AFIP series; "87% of patients under the age of 37 years."
- **Full reported range:** congenital (birth) to **77 years** ([PMID 17870015](https://pubmed.ncbi.nlm.nih.gov/17870015/)). PDQ notes description "in patients as young as 3 months."
- **Onset pattern:** **insidious and chronic.** Median preoperative symptom duration 6–12 months ([PMID 42665406](https://pmc.ncbi.nlm.nih.gov/articles/PMC13531122/)); some lesions present for years ("long-standing subcutaneous nodule," [PMID 7857122](https://pubmed.ncbi.nlm.nih.gov/7857122/)); a "late form" in the hand has been reported ([PMID 7511911](https://pubmed.ncbi.nlm.nih.gov/7511911/)).

### Progression

- **Staging:** **No disease-specific staging system exists.** AJCC soft-tissue sarcoma staging is not applied to an ICD-O /1 intermediate-category tumour. The only meaningful clinical strata are: (i) localised primary, (ii) locally recurrent, (iii) regional nodal metastasis, (iv) distant (pulmonary/systemic) metastasis.
- **Progression rate:** **slow.** Consistent with the low proliferative compartment (Ki-67 <5% in the 39-tumour series; 5–40%, mean 20%, in the 10-case series — see conflict note in Section 10).
- **Course pattern:** **indolent, locally progressive, with a relapsing pattern after incomplete excision.** The characteristic sequence is: primary lesion → excision → local recurrence (months–years) → *then*, in a minority, nodal metastasis. "All lymph node metastases developed following local recurrence."
- **Duration:** chronic until definitively excised; **no spontaneous regression** — "no evidence of spontaneous healing" ([PMID 42665406](https://pmc.ncbi.nlm.nih.gov/articles/PMC13531122/)).

### Patterns

- **Remission:** **treatment-induced only**, by complete surgical excision. No spontaneous remission reported; no medical therapy induces remission.
- **Critical windows:** The decisive window is the **first definitive operation.** Because the tumour's infiltrative tongues extend beyond the clinically and radiologically apparent lesion, the initial excision determines the recurrence trajectory — "local recurrence is common because of the infiltrative growth pattern"; "prognosis dependent on completeness of resection" ([PMID 9973942](https://pubmed.ncbi.nlm.nih.gov/9973942/)). Residual tumour after initial surgery was present in 5 of 13 imaged patients ([PMID 30145610](https://pubmed.ncbi.nlm.nih.gov/30145610/)). The second critical window is **surveillance**: metastases occur at a mean of ~22 months after recurrence, and follow-up of **at least five years** is recommended ([PMID 42665406](https://pmc.ncbi.nlm.nih.gov/articles/PMC13531122/)).

---

## 9. Inheritance and Population

### Epidemiology

- **Prevalence: unknown and unestimated.** No Orphanet prevalence class, no GBD estimate, no national registry figure. **Incidence: unknown.** No SEER or cancer-registry incidence rate is published for ICD-O 8835/1. Sources uniformly use qualitative descriptors — "a very rare tumor of soft tissue," "rare mesenchymal neoplasm."
- **Scale of the literature as a proxy:** ~82 PubMed records for the exact term since 1988, with the largest single accruals being 66 AFIP consultation cases over ~20 years ([PMID 17870015](https://pubmed.ncbi.nlm.nih.gov/17870015/)) and 65 cases in the founding series. Institutional context: at St Jude Children's Research Hospital, **1 PFHT among 28 paediatric fibrohistiocytic tumours over 30 years (1971–2000)** ([PMID 12767098](https://pubmed.ncbi.nlm.nih.gov/12767098/)) — the most concrete denominator-anchored rarity datum retrieved.
- **Recommended knowledge-base encoding:** prevalence "<1/1,000,000" (unverified; qualitative only), with an explicit no-registry-data flag.

### Genetic etiology parameters

All of the following are **not applicable**: inheritance pattern (none — sporadic somatic), penetrance, expressivity, genetic anticipation, germline mosaicism, founder effects, consanguinity, carrier frequency. No familial PFHT has been reported, and no cancer-predisposition syndrome includes PFHT as a feature (the single NF1 co-occurrence noted in Section 2 notwithstanding).

### Population demographics

**Sex ratio — genuinely discordant across series, and this should be recorded as such:**

| Series | Female : Male |
|---|---|
| Enzinger & Zhang 1988 (n=65) | 46 : 19 = **2.4 : 1** |
| Remstein 1999 (n=22) | **6 : 1** ("strong female predominance") |
| **Moosavi/AFIP 2007 (n=66)** | 29 : 37 = **0.78 : 1 (male excess)** |
| Thangaiah 2022 (n=39) | 25 (66%) : 13 (34%) = **1.9 : 1** |
| Wang 2024 (n=10) | 7 : 3 = 2.3 : 1 |
| Ghuman 2019 (n=13) | 8 : 5 = 1.6 : 1 |

The AFIP update explicitly reported "**roughly equal sex distribution**" as a departure from the original observations ([PMID 17870015](https://pubmed.ncbi.nlm.nih.gov/17870015/)). Best synthesis: **a modest female predominance of roughly 1.5–2.5 : 1 overall**, with the frequently quoted "6:1" figure derived from a single 22-case series and not generalisable. The referral-consultation nature of every series makes all of these susceptible to ascertainment bias.

- **Age distribution:** strongly skewed young — see Section 8. Bimodality has not been demonstrated; the apparent adult tail (to 77 y) reflects a long thin tail rather than a second peak.
- **Ethnicity / ancestry:** **no reported predilection.** Cases are published from North America, Europe (France, Germany, Austria, Spain, Belgium, Czechia), Asia (China, Japan, Korea, India, Singapore), Turkey, Tunisia, and Australia — consistent with worldwide occurrence without geographic clustering. No gnomAD/1000 Genomes/PAGE relevance (no variant to stratify).
- **Geographic distribution:** cosmopolitan; no endemic area; no regional variant.

---

## 10. Diagnostics

### Diagnosis is histopathological

There is **no laboratory test, no serum/urine biomarker, no circulating biomarker, no functional test, and no electrophysiological test** for PFHT. Imaging is supportive but non-specific. **Diagnosis requires tissue.**

### Imaging

- **Radiographs:** "typically normal or show soft-tissue swelling without calcification" ([PMID 42665406](https://pmc.ncbi.nlm.nih.gov/articles/PMC13531122/)). Absence of calcification is a useful negative.
- **Ultrasound:** "small, hypoechoic mass with some vascular flow" (ibid.); a dedicated sonographic description exists ([PMID 33905717](https://pubmed.ncbi.nlm.nih.gov/33905717/)).
- **MRI — the key modality.** "Usually manifests as a plaque-like or infiltrative lesion"; **T1-weighted: intermediate signal; T2-weighted: high signal; contrast-enhanced: moderate or avid enhancement** (ibid.). The dedicated imaging series of 13 patients found that "most tumors had a purely plaque-like or infiltrative morphology at MRI; some demonstrated no round or oval mass" — i.e., **the absence of a discrete mass does not exclude PFHT**, and this morphology directly explains the margin-positivity problem ([Ghuman et al., *Skeletal Radiol* 2019; PMID 30145610](https://pubmed.ncbi.nlm.nih.gov/30145610/)).
- **Chest imaging:** recommended for staging/surveillance, particularly in younger female patients, to assess pulmonary metastasis risk ([PMID 42665406](https://pmc.ncbi.nlm.nih.gov/articles/PMC13531122/)).
- RadLex/DICOM anchors: no PFHT-specific RadLex term.

### Biopsy, histopathology and immunohistochemistry

**Gross:** "multinodular, poorly circumscribed mass with a gray-white to tan cut surface"; firm; typically <3 cm (range 0.3–8.5 cm).

**Microscopic (diagnostic criteria):**
- "Infiltrative architecture with overall plexiform outlines"
- "Small nodules of mononuclear histiocyte-like cells and osteoclast-like giant cells, surrounded by fascicles of elongated spindle cells"
- **Three growth subtypes**, consistently recognised: **histiocytic/fibrohistiocytic**, **fibroblastic**, and **mixed**. Distribution: 43%/17%/40% (Enzinger 1988); 36%/32%/32% (Remstein 1999); 34/16/16 of 66 (Moosavi 2007).
- Low mitotic activity: 78% show mitoses, usually **<3/10 HPF**; atypical mitoses in 14% (Remstein) and 1/66 (Moosavi). A "mitotically active" case with 6/10 HPF is reported as exceptional ([PMID 23607025](https://pubmed.ncbi.nlm.nih.gov/23607025/)).
- **Necrosis typically absent**; lymphovascular invasion rare (0/66 AFIP; 1/22 Mayo).
- Chronic inflammatory infiltrate common; myxoid or hyalinised stromal change possible.
- Perineural growth (5/66) and peri-Pacinian growth (2/66).
- **Punch-biopsy caveat:** diagnostic features "may be subtle or absent" in small superficial samples; the fibrous/fibroblastic variant is the hardest. Most helpful features are "biphasic appearance with small, cellular, histiocytoid aggregates and accompanying plump spindled cells in the deep dermis and subcutis" ([Jacobson-Dunlop et al., *Am J Dermatopathol* 2011; PMID 21697703](https://pubmed.ncbi.nlm.nih.gov/21697703/)). A superficial biopsy has been "misdiagnosed as an inflammatory granuloma" ([PMID 21261704](https://pubmed.ncbi.nlm.nih.gov/21261704/)).

**Immunohistochemistry:**

| Marker | Result | Source |
|---|---|---|
| **CD68** | Positive (histiocytoid + giant cells) — 10/10, and all evaluable cases in every series | PMIDs 38884116, 10366148, 17870015 |
| **CD163, CD11c** | Positive in the histiocyte population | PMID 36071257 |
| **SMA** | Focally positive in spindle cells (series-dependent) | PMIDs 17870015, 42665406, 30758757 |
| **CD10** | Positive 8/8 | PMID 38884116 |
| **Cyclin D1 (CCND1)** | Positive 8/8 | PMID 38884116 |
| **Vimentin** | Strongly positive 9/9 | PMID 38884116 |
| **NKI-C3** | Positive (shared with CNTK — not discriminatory) | PMID 22441367 |
| **Ki-67** | **Conflicting:** "<5%" (n=39) vs "5–40%, average 20%" (n=10) | PMIDs 36071257 vs 38884116 |
| **S100, cytokeratin, desmin, CD34, factor XIIIa, HMB45, EMA, β-catenin** | **Negative** (S100: 0/18 PFHT) | PMIDs 19342943, 17870015, 21697703 |
| **MiTF** | **Negative in PFHT; strongly/diffusely positive in cellular neurothekeoma** — the single most useful discriminator | PMID 22441367 |

⚠ **Two conflicts to record:** (1) the Ki-67 discrepancy above — potentially explained by which cell population is counted (the null-cell model implies most Ki-67+ cells are a minority subpopulation); (2) the Wang series reported **α-SMA negative in all 10 cases**, contradicting the SMA positivity reported by the AFIP, Zelger, Hollowood, Goh and Yalcinkaya reports. Both discrepancies should be flagged rather than averaged away.

**Cytology (FNA):** features are poorly documented and potentially misleading. "Sheets of bland spindle cells and nests of plump histiocytoid cells in vaguely whorled arrangements… occasional multinucleated giant cells" ([PMID 30758757](https://pubmed.ncbi.nlm.nih.gov/30758757/)); in a recurrent tumour the cytology "mimic[ked] that of a high-grade sarcoma" ([PMID 21064216](https://pubmed.ncbi.nlm.nih.gov/21064216/)). **FNA is not an adequate basis for definitive diagnosis.**

**Electron microscopy:** retains a niche role where PFHT cannot be separated from cellular neurothekeoma by light microscopy and IHC ([PMID 19929176](https://pubmed.ncbi.nlm.nih.gov/19929176/)).

### Genetic testing

**There is no genetic test for PFHT, and none is recommended.** No GTR-registered test, no gene panel, no single-gene test, no FISH probe, no karyotype indication, no CMA indication, no repeat-expansion or mtDNA relevance. WGS/WES have no established diagnostic yield: array-CGH and FISH were negative in the case where they were applied ([PMID 21261704](https://pubmed.ncbi.nlm.nih.gov/21261704/)), and the 39-tumour series found no mutations or fusions ([PMID 36071257](https://pubmed.ncbi.nlm.nih.gov/36071257/)).

**The appropriate use of molecular testing in practice is *exclusionary*** — RNA fusion panels to rule out the molecularly defined mimics (ALK-, NTRK-, PLAG1-, YAP1::MAML2-rearranged superficial tumours), which is the explicit recommendation of the current dermatopathology literature: these entities "necessitate integrated histologic, immunohistochemical, and, sometimes, molecular evaluation to ensure accurate diagnosis **and to avoid overtreatment**" ([Draper & Papke, *Int J Surg Pathol* 2026; PMID 43037434](https://pubmed.ncbi.nlm.nih.gov/43037434/)).

### Omics-based diagnostics

**None available or validated** — no RNA-seq signature, proteomic classifier, metabolomic panel, methylation classifier, or liquid-biopsy assay for PFHT.

### Clinical criteria and differential diagnosis

**No consensus diagnostic criteria document (no society guideline, no NCCN-specific pathway).** Diagnosis follows the WHO morphological definition.

**Differential diagnosis** — the three principal mimics with their decisive discriminators ([PMID 42665406](https://pmc.ncbi.nlm.nih.gov/articles/PMC13531122/)):

| Mimic | Key distinguishing features | Behaviour |
|---|---|---|
| **Cellular neurothekeoma (CNTK)** | **MiTF strongly positive** (PFHT negative); lacks osteoclast-like giant cells; recurrent 9p21.3/*CDKN2A* deletion with low/absent p16 (17/21, 81%); mean age 25 y | Benign; local recurrence ~14.5%; rare nodal metastasis |
| **Giant cell tumour of soft tissue (GCTST)** | Metaplastic bone formation in ~40–50%; peak in fifth decade; lacks the plexiform fascicular spindle component | Locally aggressive, intermediate; recurrence 6.2–21% |
| **Plexiform myofibroblastoma / plexiform myofibroblastic tumour** | "Lacks histiocytoid cells and does not contain admixed osteoclast-like giant cells"; median age 9.5 y; mostly truncal; SMA+, desmin−, CD34−, S100−, EMA− | **Benign** — 1 recurrence in 36 cases, **no metastases**; supports watchful waiting |

Additional entities to exclude: plexiform neurofibroma (**S100 positive**; PFHT 0/18 S100+), plexiform schwannoma, nerve-sheath myxoma, fibrous hamartoma of infancy, infantile myofibromatosis, dermatofibroma/benign fibrous histiocytoma, dermatofibrosarcoma protuberans (CD34+), fibroblastic connective tissue nevus, low-grade fibromyxoid sarcoma, and ganglion cyst (clinically, for the myxoid variant).

**Getting this differential right has direct therapeutic consequences:** plexiform myofibroblastoma is benign and over-treating it is a recognised harm, while under-treating PFHT produces recurrence.

### Screening

**Not applicable.** No newborn screening, no carrier screening, no cascade screening, no population screening. The disease is sporadic, has no germline component, and has no detectable preclinical phase.

---

## 11. Outcome / Prognosis

### Survival and mortality

- **Disease-specific mortality is very low.** Across the entire published literature, exactly **one death** attributable to PFHT has been reported: the 4-year-old girl with wrist PFHT who developed axillary nodal and pulmonary metastases after local recurrence ([PMID 9130995](https://pubmed.ncbi.nlm.nih.gov/9130995/)), later counted among the 22-case Mayo series in which "1 died of metastatic disease."
- "No patients died from the condition" in the 13-patient imaging cohort ([PMID 30145610](https://pubmed.ncbi.nlm.nih.gov/30145610/)); no deaths in the 39-tumour series ([PMID 36071257](https://pubmed.ncbi.nlm.nih.gov/36071257/)); no deaths in the 10-case series ([PMID 38884116](https://pubmed.ncbi.nlm.nih.gov/38884116/)).
- **The only formal survival estimate retrievable:** at St Jude, "the 5-year survival and EFS estimates were **100% ± 0%** for patients with angiomatoid FH or plexiform fibrohistiocytic tumor" ([PMID 12767098](https://pubmed.ncbi.nlm.nih.gov/12767098/)). ⚠ Note this pools PFHT (n=1) with angiomatoid fibrous histiocytoma — it is supportive, not a PFHT-specific survival figure.
- **No 10-year or overall survival data, no life-expectancy estimate, and no mortality rate** exist for PFHT. Life expectancy is presumed normal with adequate local control.

### Morbidity and function

- Principal morbidity is **local**: repeated excisions, tissue loss and reconstruction in functionally and cosmetically critical sites. One congenital foot case required "wide excision and skin grafting" ([PMID 34621916](https://pubmed.ncbi.nlm.nih.gov/34621916/)).
- **No disability-outcome, ICF, or QoL data exist** (see Section 3). No GBD disability weight is assigned.

### Disease course — recurrence and metastasis (the core prognostic numbers)

| Outcome | Rate | Source |
|---|---|---|
| **Local recurrence** | 12/32 with follow-up = **37.5%** | Enzinger 1988 (PMID 2847569) |
| | **12.5%** | Remstein 1999 (PMID 10366148) |
| | **3/29 (10.3%)** over median 60-month follow-up | Thangaiah 2022 (PMID 36071257) |
| | **2/10 (20%)**, follow-up 9–155 months | Wang 2024 (PMID 38884116) |
| | **Pooled range 10.3–40%**; "12% to 50%" per PDQ | PMID 42665406; [NCI PDQ](https://www.cancer.gov/types/soft-tissue-sarcoma/hp/child-soft-tissue-treatment-pdq) |
| **Regional lymph-node metastasis** | 2/65 (**~3%**) at 9 and 36 months (mean interval ~22 months) | Enzinger 1988 |
| | **~6%** across two series | PMID 28255491 |
| | **0/29** | Thangaiah 2022 |
| **Pulmonary / distant metastasis** | 3/16 (**19%**) | Remstein 1999 |
| | 1/13 (nodal + lung) | Ghuman 2019 |
| | **0/29** | Thangaiah 2022 |
| | pooled **2–19%** | PMID 28255491 |
| **Death from disease** | 1 reported case, worldwide | PMID 9130995 |

**Interpretation — an important trend.** The older, AFIP/Mayo-era consultation series report markedly higher recurrence and metastasis rates than the modern series. The 2022 series with the longest median follow-up (60 months, range 5–168) found 3 recurrences and **zero metastases** in 29 patients and concluded that **"PFHT may be even more indolent than appreciated"** ([PMID 36071257](https://pubmed.ncbi.nlm.nih.gov/36071257/)). Two plausible explanations: (a) referral/selection bias enriched the historical consultation archives for aggressive cases, and (b) entities now split off from PFHT — notably **plexiform myofibroblastoma**, formalised in 2020 ([PMID 32618598](https://pubmed.ncbi.nlm.nih.gov/32618598/)) — and conversely, aggressive mimics misclassified as PFHT, have reshaped the cohort. A knowledge-base entry should carry **both** the historical range and the modern, lower estimates, with this caveat attached.

### Recovery potential

**Excellent with complete excision.** "Overall prognosis generally favorable after complete excision"; Mohs-treated case with "no evidence of recurrence in 4 years" ([PMID 11493305](https://pubmed.ncbi.nlm.nih.gov/11493305/)); congenital foot case with "no recurrence, regional or distant metastases" at 52 months ([PMID 34621916](https://pubmed.ncbi.nlm.nih.gov/34621916/)); intraosseous case disease-free at 27 months ([PMID 24274718](https://pubmed.ncbi.nlm.nih.gov/24274718/)).

### Prediction — prognostic factors and biomarkers

**This is the most clinically consequential gap in the disease.** Every major series has looked for histological predictors and failed:

- "No clear correlation between behavior and clinical or morphologic parameters was identified" ([PMID 2847569](https://pubmed.ncbi.nlm.nih.gov/2847569/)).
- "No reliable histological parameters could predict the risk of local recurrence, regional lymph node, or systemic metastases" ([PMID 28255491](https://pmc.ncbi.nlm.nih.gov/articles/PMC5306968/)).
- "**At present, clinical or histological features are not predictive of outcome**" ([PMID 42665406](https://pmc.ncbi.nlm.nih.gov/articles/PMC13531122/)).
- Specifically **not** prognostic: tumour size, subtype (histiocytic/fibroblastic/mixed), mitotic count, atypia. Even the "mitotically active" variant with 6 mitoses/10 HPF behaved conventionally ([PMID 23607025](https://pubmed.ncbi.nlm.nih.gov/23607025/)).

**The only factor with consistent support is completeness of resection** — "prognosis dependent on completeness of resection" ([PMID 9973942](https://pubmed.ncbi.nlm.nih.gov/9973942/)); margin positivity drove the 5/13 residual-disease rate in the imaging series. **No prognostic molecular biomarker exists.**

---

## 12. Treatment

### Surgical and interventional (the only established modality)

- **Wide local excision — first-line and definitive.** "Wide local excision is the mainstay of treatment for PFHT" ([PMID 42665406](https://pmc.ncbi.nlm.nih.gov/articles/PMC13531122/)); "Complete surgical excision"; "Surgery is the treatment of choice" ([NCI PDQ](https://www.cancer.gov/types/soft-tissue-sarcoma/hp/child-soft-tissue-treatment-pdq)). "Complete surgical resection of the tumor, preferably with wider margins, is required to prevent local recurrence." Supported by paediatric outcome data: "wide local excision or amputation was found to have a positive impact on the probability of EFS in patients with localized disease (P = 0.008)" ([PMID 12767098](https://pubmed.ncbi.nlm.nih.gov/12767098/)). → **NCIt C94441 Wide Local Excision**; C48608 Wide Skin Excision.
- **Mohs micrographic surgery — for anatomically constrained or cosmetically sensitive sites.** "Mohs micrographic surgery may be considered for cosmetically sensitive areas" ([PMID 42665406](https://pmc.ncbi.nlm.nih.gov/articles/PMC13531122/)). First reported use: an 11-year-old with an incompletely excised axillary PFHT; MMS was chosen "because of the ill-defined borders and the need for tissue conservation," with no recurrence at 4 years. **Important technical caveat from that report:** residual tumour was found at a margin on permanent sections, and the authors "recommend the harvest of an additional stage for hematoxylin and eosin staining, as is done in some aggressive squamous cell carcinomas" ([PMID 11493305](https://pubmed.ncbi.nlm.nih.gov/11493305/)). → **NCIt C28208 Mohs Surgery**.
- **Re-excision** for positive margins. → NCIt C94449 Radical Local Excision (approximate).
- **Regional lymph node dissection** — only in documented nodal metastasis.
- **Reconstruction** (skin grafting, local flaps) as required ([PMID 34621916](https://pubmed.ncbi.nlm.nih.gov/34621916/)).
- **Amputation** — not indicated for PFHT.

### Pharmacotherapy

**There is no established systemic therapy for PFHT, and none is indicated for localised disease.** "The role of systemic treatment is limited for PFHT. Chemotherapy is not indicated for the treatment of plexiform fibrohistiocytic tumor in most cases."

In the rare metastatic setting, management is **extrapolated from soft-tissue sarcoma practice**, not evidence-based for this entity: regimens mentioned in the retrieved literature include **doxorubicin–ifosfamide**, **gemcitabine**, and **sorafenib**; in one report of regional nodal metastasis, "wide excision of the primary tumor and lymph node dissection, followed by concurrent chemo-radiotherapy" was used. These should be recorded as **anecdotal, single-case practice, not standard of care**. → NCIt concepts: Doxorubicin, Ifosfamide, Gemcitabine, Sorafenib (codes not individually verified this session).

**Pharmacogenomics:** no PharmGKB/CPIC guidance applicable to PFHT.

### Radiotherapy

No established role. Not used for localised disease; reported only within multimodal management of metastatic cases. PFHT's paediatric age distribution makes radiation-avoidance a strong default.

### Advanced therapeutics

- **Gene therapy, cell therapy, RNA-based therapy, immunotherapy:** **none developed, none trialled, none proposed** for PFHT.
- **Targeted therapy — one biologically grounded, entirely untested hypothesis.** If the CSF1-producing "null cell" model is correct, PFHT would be mechanistically analogous to tenosynovial giant cell tumour, where the identical landscape effect is therapeutically exploitable: "Pexidartinib (PLX3397), a CSF1/CSF1R signaling inhibitor, reprograms tumor-associated macrophages," and in a treated cohort "94% of evaluable patients showed a reduction in tumor size, with median reductions of 60% by RECIST" ([CSF1/CSF1R in TGCT review](https://pmc.ncbi.nlm.nih.gov/articles/PMC13818869)). **To be explicit: no CSF1R inhibitor has been tested in PFHT, no such trial exists, and this is my inference from the shared CSF1 biology, not a published recommendation.** It is nonetheless the most rational candidate for the unresectable or metastatic patient, and the clearest translational implication of [PMID 36071257](https://pubmed.ncbi.nlm.nih.gov/36071257/). → NCIt: Pexidartinib; CSF1R Inhibitor (codes not verified).

### Experimental treatments / clinical trials

**No trial has ever been conducted in PFHT.** A ClinicalTrials.gov API query returned a single tangentially related study: **NCT02180867**, "Radiation Therapy With or Without Combination Chemotherapy or Pazopanib Before Surgery in Treating Patients With Newly Diagnosed Non-rhabdomyosarcoma Soft Tissue Sarcomas That Can Be Removed by Surgery" (Phase 2/3, **Completed**) — a broad NRSTS trial covering 35 sarcoma types; PFHT is not among its named conditions, and as an intermediate-category tumour it would not meet eligibility. PDQ lists "a clinical trial of targeted therapy, radiation therapy, and surgery with or without chemotherapy" as a generic option for newly diagnosed PFHT, reflecting the general paediatric-NRSTS framework rather than PFHT-specific evidence.

### Supportive, rehabilitative care and treatment strategy

- **Supportive care:** minimal needs; wound care and analgesia post-operatively. No chronic symptom burden requiring management.
- **Rehabilitation:** hand therapy / occupational therapy where excision involves the fingers, hand or wrist — the commonest sites. No published PFHT rehabilitation literature; this is extrapolated from hand-surgery practice.
- **Treatment algorithm (synthesised from the above):** (1) excisional biopsy or representative incisional biopsy → (2) histological diagnosis with MiTF, CD68, SMA, S100, CD34 panel and, where a molecularly defined mimic is plausible, a fusion panel → (3) MRI to map the infiltrative extent before definitive surgery → (4) wide local excision with negative margins, or Mohs with an additional H&E-verified stage in cosmetically/functionally constrained sites → (5) re-excise positive margins → (6) baseline chest imaging, particularly in younger female patients → (7) clinical surveillance for **≥5 years**, with imaging for suspected recurrence → (8) nodal dissection for proven nodal disease; multidisciplinary sarcoma-centre management with individualised systemic therapy for the exceptional metastatic patient.
- **Combination therapy / personalised medicine:** no genotype-guided approach exists; nothing in OncoKB, CIViC or My Cancer Genome applies.

---

## 13. Prevention

**No prevention is possible for PFHT at any level.** This section is comprehensively negative, and that is the accurate entry.

- **Primary prevention:** none. The cause is unknown; no modifiable risk factor has been identified; no vaccination or chemoprophylaxis is applicable.
- **Secondary prevention (early detection):** no population or targeted screening programme exists or is justified. The tumour has no detectable preclinical phase, no biomarker, and an incidence far too low for screening. The practical analogue is **clinical vigilance** — prompt biopsy of a persistent, slowly enlarging subcutaneous nodule in a child or young adult, particularly on the forearm, hand or wrist.
- **Tertiary prevention (preventing complications) — the only level with real content.** Two actionable measures: (i) **achieving negative surgical margins at the first operation**, which is the single modifiable determinant of recurrence; and (ii) **structured surveillance for at least five years** — "Long-term follow-up is necessary to detect any local recurrence or nodal and pulmonary metastases"; "Regular follow-up for at least five years after surgery is recommended to assess local control and development of metastatic disease" ([PMID 42665406](https://pmc.ncbi.nlm.nih.gov/articles/PMC13531122/)). A third, under-appreciated measure is **diagnostic accuracy**, since avoiding over-treatment of benign mimics (plexiform myofibroblastoma) and under-treatment of true PFHT is itself preventive.
- **Immunisation:** not applicable.
- **Genetic screening / counselling:** **not indicated.** No carrier screening, no prenatal testing, no PGD, no cascade testing. Appropriate genetic counselling content is **reassurance**: PFHT is sporadic, not heritable, and confers no risk to relatives or future offspring. This should be stated proactively, because the word "plexiform" leads families to NF1 material online.
- **Risk stratification:** no validated model; no clinical calculator.
- **Behavioural, public-health and environmental interventions:** none applicable.

---

## 14. Other Species / Natural Disease

**No counterpart of PFHT has been reported in any non-human species.**

- **Taxonomy:** affected species — *Homo sapiens* only (**NCBI:txid9606**). No other NCBI Taxon applies.
- **Breed:** not applicable; no VBO identifier.
- **Orthologous genes:** not applicable — there is no causal gene to orthologise. If the CSF1 hypothesis is pursued, the relevant orthologue set would be *CSF1* (human NCBI Gene ID 1435; HGNC:2432) and *CSF1R* (NCBI Gene ID 1436; HGNC:2433) — both deeply conserved across mammals — but no cross-species disease claim can be made. *(Gene IDs stated here are from general knowledge of the HGNC/NCBI records retrieved by symbol; the numeric NCBI Gene IDs were not individually re-fetched this session.)*
- **Natural disease in other species:** **none.** A targeted search for PFHT in OMIA and the veterinary literature returned **no OMIA entry for plexiform fibrohistiocytic tumor in any species**. The nearest veterinary entities are unrelated: canine malignant fibrous histiocytoma ([PMID 2847699](https://pubmed.ncbi.nlm.nih.gov/2847699/)), malignant histiocytosis in dogs (OMIA:000620-9615), MFH in flat-coated retrievers, and plexiform neurofibroma variants in dogs, horses and a chicken. None reproduces PFHT's biphasic plexiform architecture in the defined sense.
- **Comparative pathology / evolutionary conservation:** not assessable. The CSF1→CSF1R→macrophage-recruitment→osteoclast-differentiation axis invoked in Section 6 is itself highly conserved across mammals, so the *mechanism* is conserved even though the *disease* has not been observed outside humans.
- **Transmission:** not applicable — non-infectious, non-zoonotic, no cross-species susceptibility.

---

## 15. Model Organisms

**There is no model organism, cell line, xenograft, organoid, or iPSC model of plexiform fibrohistiocytic tumor.** A targeted search returned no mouse, rat, zebrafish, *Drosophila*, *C. elegans*, or yeast model, and no entry in MGI, RGD, ZFIN, IMPC/KOMP, IMSR, EMMA, MMRRC, ATCC or Cellosaurus for this entity.

- **Why no model exists:** modelling requires a driver to engineer. With no recurrent mutation, fusion, or copy-number change identified (Section 4), there is nothing to knock in, knock out, or express. The field is blocked at the discovery step, not the engineering step.
- **Mis-attribution warning for curation:** the search surfaced the **NPcis mouse** as "a new tool to model **plexiform neurofibroma**" ([PMC11189233](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC11189233/)). This is an *Nf1/Trp53* cis-linked model of a **different disease** and must **not** be annotated to PFHT.
- **Genetic model types available:** none (knockout, knock-in, transgenic, conditional, humanised — all absent).
- **Phenotype recapitulation / limitations:** not assessable; no model to evaluate.
- **Nearest usable surrogate system:** the TGCT model systems built around the CSF1/CSF1R axis — e.g. "Novel CSF1R-positive tenosynovial giant cell tumor cell lines and their pexidartinib (PLX3397) and sotuletinib (BLZ945)-induced apoptosis" ([PMC9813176](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC9813176/)). These model the *landscape-effect mechanism* hypothesised for PFHT, not PFHT itself, and should be labelled as mechanistic surrogates only.
- **Research applications and route forward:** the enabling step is not a model but a **molecular discovery programme** — laser-capture or spatial isolation of the CD163−/CD11c−/CSF1+ "null cell" population followed by single-cell RNA-seq and whole-genome/methylation profiling, as directly implied by [PMID 36071257](https://pubmed.ncbi.nlm.nih.gov/36071257/). Only once a driver is found does a tractable model become feasible.

---

## Consolidated ontology annotation summary

| Domain | Suggested terms |
|---|---|
| **Disease** | No MONDO term (request pending, [dismech #19546](https://github.com/monarch-initiative/dismech/issues/19546)); broadMatch **MONDO:0006424**; **NCIt C6493** (+C188975 childhood, C6721 chest wall); **ICD-O 8835/1**; **ICD-11 XH4GL1**; **SNOMED CT 1293019004 / 128743009 / 404011000**; no MeSH, no OMIM, no ORPHA |
| **HPO** | HP:0001482 subcutaneous nodule; HP:0008069 neoplasm of the skin; HP:0002716 lymphadenopathy; HP:0100526 neoplasm of the lung; HP:0200041 skin ulcer; HP:0012531 pain; HP:0030448 soft tissue sarcoma *(approximate — PFHT is intermediate-grade)* |
| **UBERON** | UBERON:0002067 dermis; UBERON:0002072 hypodermis; UBERON:0002190 subcutaneous adipose tissue; UBERON:0002097 skin of body; UBERON:0002199 integument; UBERON:0003531 forelimb skin; UBERON:0003533 manual digit skin; UBERON:0000029 lymph node; UBERON:0002048 lung |
| **CL** | CL:0000235 macrophage; CL:0000861 elicited macrophage; CL:0000779 multinuclear osteoclast; CL:0000092 osteoclast; CL:0000186 myofibroblast cell; CL:0000057 fibroblast. *No CL term exists for the "null cell" population* |
| **GO (BP)** | GO:0030316 osteoclast differentiation; GO:0072674 multinuclear osteoclast differentiation; GO:0045672 positive regulation of osteoclast differentiation; GO:1902228 positive regulation of macrophage colony-stimulating factor signaling pathway; GO:1903974 positive regulation of cellular response to M-CSF stimulus |
| **Genes (HGNC)** | CSF1 HGNC:2432 *(expression, non-causal)*; CSF1R HGNC:2433 *(inferred)*; CCND1 HGNC:1582 *(protein overexpression, no genomic lesion)*; CD68 HGNC:1693; CD163 HGNC:1631; MKI67 HGNC:7107. **Do not annotate:** NF1 HGNC:7765, CDKN2A HGNC:1787, MTAP HGNC:7413, FER HGNC:3655, SH3PXD2B HGNC:29242 |
| **NCIt (intervention)** | C94441 Wide Local Excision; C48608 Wide Skin Excision; C28208 Mohs Surgery; C94449 Radical Local Excision |
| **CHEBI** | None applicable — no disease-defining chemical entity, metabolite, or established drug |

---

## Evidence quality and curation guidance

**Evidence-type distribution for this disease:** essentially **100% human clinical/pathological observation** (retrospective case series and case reports from pathology referral archives), with a thin layer of **in vitro/ex vivo tissue analysis** (IHC, ISH, EM, karyotyping, FISH, array-CGH, limited NGS). There is **no model-organism evidence, no cell-line evidence, no computational/predictive evidence, and no prospective or randomised evidence** of any kind.

**Five things a knowledge-base entry should carry as explicit flags:**
1. **No causal gene; no recurrent molecular alteration.** Treat *CSF1* and *CCND1* as expression findings, not drivers.
2. **Four named mimics generate systematic mis-attribution** of molecular findings — the `SH3PXD2B::FER` fusion and the 9p21.3/*CDKN2A*/*MTAP* deletion in particular are repeatedly mis-assigned to PFHT in secondary sources, including by AI-assisted summarisation. I verified both to their primary records and they belong to plexiform myofibroblastic tumour and cellular neurothekeoma respectively.
3. **Behaviour estimates are era-dependent.** Historical series report recurrence to 40% and pulmonary metastasis to 19%; the largest modern series with 60-month median follow-up found 10.3% recurrence and zero metastases, concluding PFHT "may be even more indolent than appreciated." Record the range with the caveat.
4. **Three internal conflicts in the literature** should be preserved rather than reconciled: sex ratio (female-predominant in most series, male-predominant in the 66-case AFIP series), Ki-67 index (<5% vs 5–40%), and SMA reactivity (positive in most series, negative in all 10 cases of the Wang series).
5. **Large sections are genuinely empty, not merely unsearched:** no epidemiological rate, no QoL data, no prognostic biomarker, no genetic test, no systemic therapy, no clinical trial, no prevention, no animal disease, no model organism. These are accurate negative findings, each verified by targeted search this session.

---

## Sources

- [Nishio J, Koga K, Aoki M. Plexiform Fibrohistiocytic Tumor: An Updated Review. In Vivo. 2026;40(5):2596–2603. PMID 42665406; DOI 10.21873/invivo.14415](https://pmc.ncbi.nlm.nih.gov/articles/PMC13531122/)
- [Enzinger FM, Zhang RY. Plexiform fibrohistiocytic tumor presenting in children and young adults. An analysis of 65 cases. Am J Surg Pathol. 1988;12(11):818–26. PMID 2847569](https://pubmed.ncbi.nlm.nih.gov/2847569/)
- [Remstein ED, Arndt CA, Nascimento AG. Plexiform fibrohistiocytic tumor: clinicopathologic analysis of 22 cases. Am J Surg Pathol. 1999. PMID 10366148](https://pubmed.ncbi.nlm.nih.gov/10366148/)
- [Moosavi C, Jha P, Fanburg-Smith JC. An update on plexiform fibrohistiocytic tumor and addition of 66 new cases from the AFIP. Ann Diagn Pathol. 2007. PMID 17870015](https://pubmed.ncbi.nlm.nih.gov/17870015/)
- [Thangaiah JJ, Dashti NK, Agaimy A, Fritchie K, Folpe AL. Plexiform fibrohistiocytic tumor: … with evidence for a CSF1-producing "null cell" population. Virchows Arch. 2022. PMID 36071257](https://pubmed.ncbi.nlm.nih.gov/36071257/)
- [Wang YX, Ma LL, Xu WN, Hu PZ, Yang SJ. Plexiform fibrohistiocytic tumor: A series of 10 case studies. Am J Clin Pathol. 2024;162(6):549–58. PMID 38884116](https://academic.oup.com/ajcp/article/162/6/549/7694256)
- [Salomao DR, Nascimento AG. Plexiform fibrohistiocytic tumor with systemic metastases. Am J Surg Pathol. 1997. PMID 9130995](https://pubmed.ncbi.nlm.nih.gov/9130995/)
- [Ghuman M, Hwang S, Antonescu CR, Panicek DM. Plexiform fibrohistiocytic tumor: imaging features and clinical findings. Skeletal Radiol. 2019. PMID 30145610](https://pubmed.ncbi.nlm.nih.gov/30145610/)
- [Leclerc-Mercier S, et al. Plexiform fibrohistiocytic tumor with molecular and cytogenetic analysis. Pediatr Dermatol. 2011. PMID 21261704](https://pubmed.ncbi.nlm.nih.gov/21261704/)
- [Smith S, Fletcher CD, Smith MA, Gusterson BA. Cytogenetic analysis of a plexiform fibrohistiocytic tumor. Cancer Genet Cytogenet. 1990. PMID 2164878](https://pubmed.ncbi.nlm.nih.gov/2164878/)
- [Redlich GC, et al. Plexiform fibrohistiocytic tumor with a clonal cytogenetic anomaly. Cancer Genet Cytogenet. 1999. PMID 9973942](https://pubmed.ncbi.nlm.nih.gov/9973942/)
- [Hollowood K, Holley MP, Fletcher CD. Plexiform fibrohistiocytic tumour: … in favour of a myofibroblastic lesion. Histopathology. 1991. PMID 1723956](https://pubmed.ncbi.nlm.nih.gov/1723956/)
- [Zelger B, et al. Dermal and subcutaneous variants of plexiform fibrohistiocytic tumor. Am J Surg Pathol. 1997. PMID 9042292](https://pubmed.ncbi.nlm.nih.gov/9042292/)
- [Jacobson-Dunlop E, White CR Jr, Mansoor A. Features of plexiform fibrohistiocytic tumor in skin punch biopsies. Am J Dermatopathol. 2011. PMID 21697703](https://pubmed.ncbi.nlm.nih.gov/21697703/)
- [Fox MD, et al. Expression of MiTF may be helpful in differentiating cellular neurothekeoma from plexiform fibrohistiocytic tumor. Am J Dermatopathol. 2012. PMID 22441367](https://pubmed.ncbi.nlm.nih.gov/22441367/)
- [Jaffer S, et al. Neurothekeoma and plexiform fibrohistiocytic tumor: mere histologic resemblance or histogenetic relationship? Am J Surg Pathol. 2009. PMID 19342943](https://pubmed.ncbi.nlm.nih.gov/19342943/)
- [Hornick JL, Fletcher CD. Cellular neurothekeoma: detailed characterization in a series of 133 cases. Am J Surg Pathol. 2007. PMID 17325474](https://pubmed.ncbi.nlm.nih.gov/17325474/)
- [Durgin JS, et al. Diagnostic Utility of p16 and MTAP Immunohistochemistry for Cellular Neurothekeomas. J Cutan Pathol. 2026. PMID 42988455](https://pubmed.ncbi.nlm.nih.gov/42988455/)
- [Papke DJ Jr, Al-Ibraheemi A, Fletcher CDM. Plexiform Myofibroblastoma… Am J Surg Pathol. 2020. PMID 32618598](https://pubmed.ncbi.nlm.nih.gov/32618598/)
- [Vallese S, et al. Identification of a novel SH3PXD2B::FER fusion in a case of plexiform myofibroblastic tumor. Genes Chromosomes Cancer. 2024. PMID 39660974](https://pubmed.ncbi.nlm.nih.gov/39660974/)
- [Draper EC, Papke DJ Jr. Emerging and Under-Recognized Fibroblastic Tumors of the Skin and Subcutis. Int J Surg Pathol. 2026. PMID 43037434](https://pubmed.ncbi.nlm.nih.gov/43037434/)
- [Drabent P, Fraitag S. Update on Superficial Spindle Cell Mesenchymal Tumors in Children. Dermatopathology. 2021. PMID 34449590](https://pubmed.ncbi.nlm.nih.gov/34449590/)
- [Hornick JL, Bovée JVMG, Antonescu CR, et al. The 2026 WHO Classification of Tumors of Soft Tissue and Bone: 6th Edition. Am J Surg Pathol. 2026. PMID 42839882](https://pubmed.ncbi.nlm.nih.gov/42839882/)
- [Rahimi AD, et al. Mohs micrographic surgery of a plexiform fibrohistiocytic tumor. Dermatol Surg. 2001. PMID 11493305](https://pubmed.ncbi.nlm.nih.gov/11493305/)
- [Daw NC, et al. Malignant fibrous histiocytoma and other fibrohistiocytic tumors in pediatric patients: the St. Jude experience. Cancer. 2003. PMID 12767098](https://pubmed.ncbi.nlm.nih.gov/12767098/)
- [Liu CY, Lan J, Huang HY. Myxoid Plexiform Fibrohistiocytic Tumor Masquerading as Ganglion Cyst. Case Rep Pathol. 2017. PMID 28255491](https://pmc.ncbi.nlm.nih.gov/articles/PMC5306968/)
- [Goh GH, Petersson F. Plexiform Fibrohistiocytic Tumor Presenting as a Central Neck Mass… Head Neck Pathol. 2020. PMID 30758757](https://pubmed.ncbi.nlm.nih.gov/30758757/)
- [Yalcinkaya U, et al. Plexiform fibrohistiocytic tumor of bone. Pathol Int. 2013. PMID 24274718](https://pubmed.ncbi.nlm.nih.gov/24274718/)
- [Wartchow EP, et al. Plexiform fibrohistiocytic tumor: ultrastructural studies… Ultrastruct Pathol. 2009. PMID 19929176](https://pubmed.ncbi.nlm.nih.gov/19929176/)
- [Chou S, et al. Fine-needle aspiration cytology features of a recurring plexiform fibrohistiocytic tumor. Diagn Cytopathol. 2011. PMID 21064216](https://pubmed.ncbi.nlm.nih.gov/21064216/)
- [Zemheri E, et al. Mitotically active plexiform fibrohistiocytic tumor. Case Rep Pathol. 2013. PMID 23607025](https://pubmed.ncbi.nlm.nih.gov/23607025/)
- [Nieto D, et al. Ulcerated congenital plexiform fibrohistiocytic tumor. Pediatr Dermatol. 2018. PMID 30168190](https://pubmed.ncbi.nlm.nih.gov/30168190/)
- [Demiri E, et al. A rare case of congenital plexiform fibrohistiocytic tumor of the foot. Case Reports Plast Surg Hand Surg. 2021. PMID 34621916](https://pubmed.ncbi.nlm.nih.gov/34621916/)
- [Naous R. Myxoid variant of plexiform fibrohistiocytic tumor. AME Case Rep. 2024. PMID 39091548](https://pubmed.ncbi.nlm.nih.gov/39091548/)
- [NCI PDQ. Childhood Soft Tissue Sarcoma Treatment (PDQ) – Health Professional Version. 2025. PMID 26389361](https://www.cancer.gov/types/soft-tissue-sarcoma/hp/child-soft-tissue-treatment-pdq)
- [Targeting the CSF1/CSF1R axis in tenosynovial giant cell tumor (review)](https://pmc.ncbi.nlm.nih.gov/articles/PMC13818869)
- [Novel CSF1R-positive TGCT cell lines and pexidartinib/sotuletinib-induced apoptosis](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC9813176/)
- [WHO classification of soft tissue tumours 2020: update for radiologists. Eur J Radiol](https://www.ejradiology.com/article/S0720-048X(21)00418-6/fulltext)
- [Monarch Initiative dismech issue #19546 — Curate plexiform fibrohistiocytic tumor (no MONDO term)](https://github.com/monarch-initiative/dismech/issues/19546)
- [Pathology Outlines — Plexiform fibrohistiocytic tumor](https://www.pathologyoutlines.com/topic/softtissueplexiformfh.html) *(retrieved via search-result summary only; direct fetch returned HTTP 429)*
- [Wikipedia — Plexiform fibrohistiocytic tumor](https://en.wikipedia.org/wiki/Plexiform_fibrohistiocytic_tumor) *(used only for the ICD-11/ICD-10/SNOMED infobox values, with the ICD-10 value flagged as low-confidence)*
- [EBI Ontology Lookup Service (OLS4)](https://www.ebi.ac.uk/ols4/) — HPO, UBERON, CL, GO, NCIt, SNOMED term verification
- [NCI EVS Explore](https://evsexplore.semantics.cancer.gov/) — NCIt v26.11e concept codes
- [HGNC REST (genenames.org)](https://rest.genenames.org/) — HGNC identifiers
- [ClinicalTrials.gov API v2](https://clinicaltrials.gov/) — trial search (NCT02180867)
- [Sarcoma Foundation of America — Plexiform Fibrohistiocytic Tumour](https://curesarcoma.org/sarcoma-subtypes/plexiform-fibrohistiocytic-tumour/)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 50 |
| Resolved | 50 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 69 |
| Quoted claims found in source | 38 |
| Quoted claims **not** found in source | 31 |
| References weighed for topical relevance | 50 |
| On topic | 28 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

19 of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `DOI:10.1097/PAS.0000000000002624` *(abstract only)*: "**Fibrohistiocytic and synovial tumors**"
  - Text part not found as substring: '**Fibrohistiocytic and synovial tumors**' (note: only abstract available for DOI:10.1097/PAS.0000000000002624, full text may contain this excerpt)
- `PMID:9042292` *(abstract only)*: "comprised mainly of myofibroblasts"
  - Text part not found as substring: 'comprised mainly of myofibroblasts' (note: only abstract available for PMID:9042292, full text may contain this excerpt)
- `PMID:36071257` *(abstract only)*: "one patient with neurofibromatosis type 1 presented with metachronous finger and back tumors"
  - closest text in source: "One patient with known neurofibromatosis type 1 presented with metachronous tumors of the finger and back"
- `PMID:42665406`: "no evidence of spontaneous healing"
  - closest text in source: "The natural history of PFHT is not entirely understood ( 4 ); to date, there has been no evidence of potential spontaneous healing"
- `PMC:PMC13531122`: "no evidence of spontaneous healing"
  - closest text in source: "The natural history of PFHT is not entirely understood ( 4 ); to date, there has been no evidence of potential spontaneous healing"
- `PMID:10366148` *(abstract only)*: "Patients typically presented with small, painless masses averaging 2.5 cm that enlarged slowly over months to years"
  - closest text in source: "Most patients present with a small (average size, 2.5 cm; range, 0.5-8 cm) painless mass that slowly enlarges for months to years"
- `PMID:28255491` *(abstract only)*: "masquerading as ganglion cyst"
  - Text part not found as substring: 'masquerading as ganglion cyst' (note: only abstract available for PMID:28255491, full text may contain this excerpt)
- `PMC:PMC5306968` *(abstract only)*: "masquerading as ganglion cyst"
  - Text part not found as substring: 'masquerading as ganglion cyst' (note: only abstract available for PMID:28255491, full text may contain this excerpt)
- `PMID:24274718` *(abstract only)*: "a lytic lesion… consistent with a non-aggressive lesion with low biological activity"
  - closest text in source: "Radiologically a lytic lesion in the distal end of left fibula consistent with a non-aggressive lesion with low biological activity was found"
- `PMID:42665406`: "for cosmetically sensitive areas"
  - Text part not found as substring: 'for cosmetically sensitive areas'
- `PMC:PMC13531122`: "for cosmetically sensitive areas"
  - Text part not found as substring: 'for cosmetically sensitive areas'
- `PMID:42665406`: "no specific molecular aberrations have been identified, and further studies are required to elucidate the characteristic cytogenetic/molecular alterations associated with PFHT"
  - closest text in source: "Further studies are required to elucidate the characteristic cytogenetic/molecular alterations associated with PFHT"
- `PMC:PMC13531122`: "no specific molecular aberrations have been identified, and further studies are required to elucidate the characteristic cytogenetic/molecular alterations associated with PFHT"
  - closest text in source: "Further studies are required to elucidate the characteristic cytogenetic/molecular alterations associated with PFHT"
- `PMID:9973942` *(abstract only)*: "simpler karyotype… compared with previous findings, illustrating cytogenetic heterogeneity"
  - closest text in source: "A previous cytogenetic case report of this tumor described a stemline clone with a karyotype of 46,XY,-6,-8, del(4)(q25q31),del(20)(q11.2),+der(8)t(8;?) (p22;?),+mar"
- `PMID:36071257` *(abstract only)*: "CSF1 mRNA expression in a subset of the mononuclear cells"
  - closest text in source: "CSF1 expression was present in "null cells" in 7/10 cases (RNAscope chromogenic in situ hybridization)"
- `PMC:PMC13818869` *(abstract only)*: "CSF1 overexpression by a small percentage of neoplastic synovial-lining cells leads to the recruitment of non-neoplastic chronic inflammatory cells, including CSF1R-expressing macrophages, creating a tumor 'landscape'"
  - closest text in source: "Dysregulated CSF1 expression by neoplastic cells promotes the recruitment and expansion of CSF1R-expressing macrophages, creating a tumor ecosystem dependent on CSF1/CSF1R signaling"
- `PMID:17870015` *(abstract only)*: "particularly in histiocytic variants"
  - Text part not found as substring: 'particularly in histiocytic variants' (note: only abstract available for PMID:17870015, full text may contain this excerpt)
- `PMID:24274718` *(abstract only)*: "rough endoplasmic reticulum and collagen bundles in the spindle cells suggested fibroblastic differentiation… multiple large electron-dense lysosomal granules in histiocytoid cells"
  - closest text in source: "Under electron microscopy, rough endoplasmic reticulum and collagen bundles in the spindle cells suggested fibroblastic differentiation"
- `PMID:10366148` *(abstract only)*: "all tumors involved subcutaneous adipose tissue, with extension into dermis (19%), skeletal muscle (14%), or both (14%)"
  - closest text in source: "All tumors involve subcutaneous adipose tissue, with extension into the dermis (19%), skeletal muscle (14%), or both (14%)"
- `PMID:36071257` *(abstract only)*: "metachronous finger and back tumors"
  - closest text in source: "One patient with known neurofibromatosis type 1 presented with metachronous tumors of the finger and back"
- `PMID:42665406`: "no evidence of spontaneous healing"
  - closest text in source: "The natural history of PFHT is not entirely understood ( 4 ); to date, there has been no evidence of potential spontaneous healing"
- `PMC:PMC13531122`: "no evidence of spontaneous healing"
  - closest text in source: "The natural history of PFHT is not entirely understood ( 4 ); to date, there has been no evidence of potential spontaneous healing"
- `PMID:42665406`: "typically normal or show soft-tissue swelling without calcification"
  - closest text in source: "Radiographs are typically normal or may reveal soft-tissue swelling without calcification ( 15 )"
- `PMC:PMC13531122`: "typically normal or show soft-tissue swelling without calcification"
  - closest text in source: "Radiographs are typically normal or may reveal soft-tissue swelling without calcification ( 15 )"
- `PMID:2847569` *(abstract only)*: "No clear correlation between behavior and clinical or morphologic parameters was identified"
  - closest text in source: "We were unable to demonstrate a close correlation between biologic behavior and any specific clinical or morphologic parameter."
- `PMID:28255491` *(abstract only)*: "No reliable histological parameters could predict the risk of local recurrence, regional lymph node, or systemic metastases"
  - closest text in source: "The soft tissue tumor has been treated by local excision"
- `PMC:PMC5306968` *(abstract only)*: "No reliable histological parameters could predict the risk of local recurrence, regional lymph node, or systemic metastases"
  - closest text in source: "The soft tissue tumor has been treated by local excision"
- `PMID:42665406`: "Mohs micrographic surgery may be considered for cosmetically sensitive areas"
  - closest text in source: "When logistically feasible, Mohs micrographic surgery may be considered for the treatment of PFHT ( 26 ), especially in cosmetically sensitive or functionally critical areas"
- `PMC:PMC13531122`: "Mohs micrographic surgery may be considered for cosmetically sensitive areas"
  - closest text in source: "When logistically feasible, Mohs micrographic surgery may be considered for the treatment of PFHT ( 26 ), especially in cosmetically sensitive or functionally critical areas"
- `PMC:PMC13818869` *(abstract only)*: "94% of evaluable patients showed a reduction in tumor size, with median reductions of 60% by RECIST"
  - closest text in source: "This biological vulnerability has been translated into targeted therapies, with pexidartinib and vimseltinib demonstrating clinically meaningful tumor responses in patients with unresectable or symptomatic TGCT"
- `PMC:PMC11189233` *(abstract only)*: "a new tool to model **plexiform neurofibroma**"
  - closest text in source: "Thus, we provided a procedure to turn the widely used NPcis sarcoma model into a model recapitulating plexiform neurofibroma."

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 51 |
| Resolved | 39 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 12 |

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `OMIA`.

39 of 51 terms resolved to a current term; the rest could not be looked up either way.
