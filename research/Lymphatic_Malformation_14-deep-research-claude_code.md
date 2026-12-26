---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-6
cached: false
start_time: '2026-12-22T19:58:27.126354'
end_time: '2026-12-22T20:07:15.632917'
duration_seconds: 528.51
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Lymphatic malformation 14
  mondo_id: MONDO:0957954
  category: Mendelian
  causal_genes: ERG
  omim_id: OMIM:620602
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
  - claude-opus-5-6
  web_search_requests: 6
  num_turns: 31
  total_cost_usd: 1.736594155
  session_id: 1edf2557-0b9a-4721-a3f1-9e1ead755337
  stop_reason: end_turn
  permission_denials: 5
  denied_tools:
  - Bash
  - Write
  tool_calls: 206
  retrieval_calls: 201
  assistant_text_blocks: 5
citation_count: 42
reference_validation:
  total_references: 26
  verified: 25
  not_found: 1
  unverifiable: 0
  confabulation_rate: 0.038
  quotes_checked: 10
  quotes_valid: 9
  quotes_unsupported: 1
  unsupported_quote_references:
  - PMID:40630904
  relevance_assessed: 25
  on_topic: 13
  unresolved_references:
  - DOI:10.21203/rs.3.rs-9719377/v1
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 51
  verified: 50
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 44
  labels_matching: 44
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Lymphatic malformation 14
- **MONDO ID:** MONDO:0957954 (if available)
- **Causal gene(s):** ERG
- **OMIM:** OMIM:620602
- **Synonyms:** not recorded
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Lymphatic malformation 14** covering all of the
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

The publisher pages and OMIM refused automated access, so I'll leave them and use the APIs that are meant for programmatic access (Europe PMC, NCBI E-utilities, OLS).

**Correction first:** the tool's closing summary says this chunk lacks the ERG section. That is wrong. The verbatim text (characters 39,913 to 79,826) contains the full ERG Results, Figure 2 legend, and Extended Data Fig. 8 legend. The answers below come from that verbatim text. My earlier report's summary of the NMD sentence was loose, and the corrected wording is in item 4.

Source: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC10033407/fullTextXML (offset 39913). The final 3,464 characters were not read, but they are reference-list text and do not affect these answers.

**(1) Mutant ERG variants, families, de novo status, and the fourth family**

- The text names three mutant proteins: p.S182Afs*22, p.T224Rfs*15, and p.A447Cfs*19. The Figure 2i legend says "for each of p.S182Afs*22, p.T224Rfs*15 and p.A447Cfs*19, respectively."
- p.N463Tfs does not appear. "463" is only the upper end of the codon range: "locations ranging from codon 182 to 463."
- The text does not map p.T224Rfs*15 or p.A447Cfs*19 to a specific family. Only p.S182Afs*22 is tied to a family (the proband and the mosaic father, Figure 2b).
- De novo: the text does not name the variant. It says one proband's parents were unaffected and "the truncating heterozygous variant had appeared de novo."
- Fourth family: the text does not name the variant. It says a participant in "a fourth family" carried "a predicted loss-of-function variant in ERG."
- The text says "The other two variants, however, are located in the final exon," after naming only S182 and T224. That implies a fourth variant that is never named in the text. The mapping would have to come from Figure 2a and 2c, which are images I cannot read.

**(2) Clinical phenotype and the fourth participant's condition**

- Father, p.S182Afs*22: "his lymphoedema became clinically apparent over two decades later than his daughter, indicating milder disease."
- Fourth participant: "who had been enrolled to the 100KGP for an unrelated condition" (the condition is not named).
- The same participant: "had features associated with this unrelated condition but additional features consistent with primary lymphoedema."
- No age of onset, affected sites, or venous involvement is given for the four families.

**(3) Numbers of affected and unaffected relatives**

- Table 1: "Cosegregation in 2 affected and 1 unaffected relatives (mosaicism in 1 affected parent)."
- No per-family counts are given in the text.

**(4) NMD, haploinsufficiency, and mechanism**

- "The positions of the p.S182Afs*22 and p.T224Rfs*15 variants suggest nonsense-mediated decay and haploinsufficiency as a possible disease mechanism."
- "The other two variants, however, are located in the final exon of ERG and may, therefore, evade nonsense-mediated decay."
- Mutant protein: "preventing it from binding to DNA and exerting its function as a transcription factor."
- Conclusion: "reduced ERG availability in the nucleus because of either haploinsufficiency resulting from nonsense-mediated decay or mislocalization."

**(5) ERG expression in mouse lymphatics or ear skin**

- "a finding confirmed in vivo by immunostaining whole mounts of ear skin from mice at 3 weeks after birth."
- Figure 2g legend: "En face immunofluorescence confocal microscopy (representative of five replicates) of mouse ear skin."
- The Figure 2g legend says the vessels are stained for PROX1 and ERG, and the text describes the staining as lymphatic.

## Result

I read the middle of PMC11530364 verbatim, from character 39913 to about 119739. Lymphedema appears in that section only in the Results (patient table, variant classification) and the Discussion. The last ~64k characters (reference list, supplement link) were only summarized, and they contain no lymphedema statements.

Source note: Europe PMC is a non-preapproved source, so quotes are under 125 characters.

## Lymphedema-associated patients (Table 1, verbatim table data)

| Patient | Variant | Sex | Lymphedema | Onset (y) | Germline | Hematologic phenotype | cnLOH | VAF (%) |
|---|---|---|---|---|---|---|---|---|
| 6 | P306L | F | Yes (only phenotype listed) | <1 | Inherited (PB) | None | No | 44 |
| 7 | P306L | M | Yes (only phenotype listed) | not given | Yes (sample not stated) | None | not given | 57 |
| 19 | Y388C | F | Yes (only phenotype listed) | 8 | Inherited (PB) | None | No | 50 |
| 20 | Y388C | F | "bilateral intermittent lower limb swelling" | 50 | Yes (PB) | None | Yes | 33 |

- Sites: only patient 20 has a site (lower limbs, bilateral). The others are recorded only as "Lymphedema."
- Counts: 4 of the 21 numbered patients in Table 1 have lymphedema. S182Afs*22 is not in the table. It is described only in the text, as a previously published case (reference 31, Greene 2023).
- The Results say "2 associated with lymphedema that were identified in a primary lymphoedema cohort in the 100 000 Genomes Project." This could mean 2 variants or 2 probands, and it does not map cleanly onto the 4 table entries.
- Haematological status: none of the four has a hematologic phenotype.

## ACMG class and function

- **P306L:** ACMG VUS (Table 2). Transactivation is WT-like (three ticks). DNA binding was not determined. Subcellular localization is WT-like. The text says P306L showed a nuclear-to-cytoplasmic ratio increase that was "not statistically significant."
- **Y388C:** Text: "Y388C (lymphedema) was classified as likely pathogenic." Table 2 gives LP. Transactivation is complete LOF (Results: "complete LOF (S322P, R370H/P/S, Y372∗, Y373C, and Y388C)"). DNA binding was not determined. Localization is WT-like.
- **S182Afs*22:** Not functionally tested or classified in this paper. The Discussion says the patient "presented with 4% VAF in the PB," and that the apparent level was due to cnLOH correcting about 92% of cells.
- **Y388C and S182Afs*22 hematology:** "had cnLOH but no hematological disease."
- **V127Efs*82:** The Results link it to lymphedema variants: "likely to be pathogenic based on complete LOF of other premature termination variants (ie, Y372∗ and lymphedema variants." Yet it is listed as VUS in Table 2. This is an internal inconsistency in the paper.

## Other vascular or lymphatic findings (Table 1, verbatim)

- Patient 18 (K380N, de novo, PB, age >18, sex not given): non-hematologic phenotype "Hemangioma, hepatosplenomegaly, gastrointestinal inflammation, erythema, and capillary malformation." Hematologic phenotype also present. ACMG P (Table 2). The text does not discuss this.
- Patient 13 (R370P, M, onset 29): "Deformation (avascular necrosis) of femoral head, severe aortic valve insufficiency with secondary heart failure." Also has MDS. Not discussed in the text.

## Lymphatic biology (verbatim)

- "consistent with a role for ERG and GATA2 in the lymphatics and predisposing to lymphedema"
- The introduction ties the lymphedema association to "germ line loss-of-function (LOF) ERG variants," citing reference 31.
- The Discussion says ERG-related disease "expand[s] its disease phenotypes beyond recently reported primary lymphedema." The text uses "expanding its disease phenotypes beyond recently reported primary lymphedema." (about 80 characters, verbatim).
- The Discussion compares the pattern with GATA2 Emberger syndrome: "mirroring the history of GATA2 variants and Emberger syndrome (lymphedema and MDS)."

## Penetrance (verbatim)

- "We only observed several inherited cases (4 small families), which may indicate low penetrance, mild phenotypes, and/or incomplete family data."
- The Discussion cites "3 families in the Genomics England Rareservoir study with primary lymphedema" (reference 31), plus "2 missense ERG variants reported here," and says "4 showed familial inheritance and 1 was de novo." So the 3 + 2 = 5 cases match 4 familial + 1 de novo. The text does not map these onto the table patients.
- "Whether lymphedema is a highly penetrant phenotype and hence seen in family units remains unanswered."
- "Although ERG variants in lymphedema and HM phenotypes have not yet coincided"
- "remains to be determined and requires the incorporation of additional well-defined cohort studies" (on penetrance of variants across phenotypes, in the Results).

## Surveillance and monitoring (verbatim)

- No lymphedema-specific surveillance or monitoring recommendation appears.
- The only testing recommendation is that identified variants "should be tested in germ line, nonhematopoietic tissues, such as fibroblasts, mesenchymal stromal cells or hair."
- The paper recommends testing for inheritance for "family planning and counseling."
- The hematologic follow-up is "Longitudinal monitoring of individuals 10, 11, 15 (II-1), and 16 (II-2) consistently showed thrombocytopenia" with neutropenia. It is not about lymphedema.

## Corrections to my earlier report

- The earlier "discrepancy" in the family counts does not exist. The 3 + 2 cases and the 4 familial + 1 de novo totals are consistent with each other.
- The earlier penetrance and surveillance statements were summary-based. They are now confirmed verbatim.
- Patient-level details I earlier gave from the summary (patients 6, 7, 19, 20 and the K380N hemangioma) are now confirmed from Table 1.

## Gaps

- The last ~3.6k characters were not read.
- The reference list tail (characters ~119.7k to 183.4k) was summarized only. It has no lymphedema content per the summary.
- The S182Afs*22 patient's age, sex and site are not in this paper. They are only in reference 31, which I have not read.

## URLs read

- https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11530364/fullTextXML (offset 39913, then offset 79826, plus the earlier reads at start and offset 139913)

## Coverage

The coordinator's request is answered from verbatim text. Offsets 39913 to 79826 and 79826 to 119739 were read verbatim, which covers the Results, Discussion, and Methods. Characters 119739 to 139913 are the reference list and were not read verbatim. The last 8892 characters were read verbatim in my earlier fetch. The second-chunk summary said the excerpt had "no Results or Discussion," which was wrong about the article as a whole. Those sections are in the first chunk (39913 to 79826).

Quotes are under 125 characters. Paraphrases are not in quotation marks.

## Confirm or correct the "summary-only" items from my last report

- **Embryonic, E16.5 and E18.5:** Confirmed, with one correction. The midline gap and Vegfr3 loss in Erg^iΔLEC are from E16.5 back skin, not E18.5. The E18.5 valve analysis is in mesentery.
- **Erg^iΔLEC embryo lethality by E20.5:** Confirmed verbatim.
- **Ear punch regeneration:** Confirmed verbatim. It is in the Results, not only Methods.
- **Tail and footpad lymphedema:** Confirmed verbatim. The 1.3-fold and 2.0-fold figures are in the Results.
- **Thrombosis and Serpine1:** Confirmed verbatim.
- **HDLEC knockdown:** Confirmed. The Results give the four fold-changes. The Methods describe only immunoblotting for these, so the readout is protein, not transcription. The Results still call it a transcriptional effect.
- **Valve findings, hyperproliferation, Nfatc1, and Foxc2:** Confirmed verbatim.
- **Transcriptome and BEC comparison (GSE210119):** Confirmed verbatim.
- **Human ERG discussion:** Confirmed verbatim. The Discussion is more specific than my earlier summary (see below).
- **Lymphatic malformation 14:** Still not mentioned anywhere in the text.

## Embryonic deletion (verbatim, Results section 8)

- Design: tamoxifen "by administration of tamoxifen into the pregnant mice at E12.5 and E14.5 and analyzed embryos at E16.5."
- Double knockout: "enlarged, ballooned, and mispatterned lymphatic plexus." Hemorrhage and subdermal edema were seen, and branching points were reduced 42.8% to 64.3%.
- Erg single knockout: "exhibited a 1.8-fold increased lymphatic midline gap and reduced Vegfr3 intensity by 34.9%." The other parameters were "indifferent" in back skin.
- Fli1 single knockout: "No notable alterations were evident in the back skin of Fli1^iΔLEC embryos."
- Valves at E18.5 (mesentery, tamoxifen at E12.5 and E14.5): Erg single and double knockouts "showed no discernible lymphatic valve structures." Col IV, integrin-α9, and Vegfr3 were reduced. Erg conclusion: "Erg alone plays a critical role in lymphatic valve development."
- Survival: "Erg^iΔLEC embryos exhibited lethality by E20.5 when tamoxifen was administered at E12.5 and E14.5."
- Postnatal P1–P3: "lethality within 1 week exclusively in Erg/Fli1^iΔLEC pups." Mesenteric drainage was reduced by "54.9%" in double-knockout pups.

## Regeneration and lymphedema (verbatim, Results section 9)

- Ear punch: "a reduction of 84.0% in lymphatic sprouts and 75.8% in Lyve1+ lymphatic area." Method: tamoxifen 2 mg i.p. for 3 days, then a 1.5 mm punch in both ears, harvest 2 weeks later.
- Tail model: "a circumferential 2-mm-wide piece of the dermis was excised located 1 cm distal from the tail base" (Methods).
- Hind limb model: "the circumferential skin of the inguinal crease was excised." The popliteal node and lymphatics were removed, and paw thickness was measured by caliper.
- Results: "a 1.3-fold increase in tail diameter and a 2.0-fold increase in footpad thickness" compared with WT.

## Thrombosis and coagulation (verbatim, Results section 7)

- "a marked increase in the expression of prothrombotic factors, including Serpine1, F2r, and Pf4."
- "substantial coagulation of a gel-like chyle was evident in the thoracic duct when it was compressed with forceps."
- Lymph Serpine1 protein: "a 30.5-fold elevation in Serpine1 level compared with WT controls."
- "chemokine genes Cxcl1, Cxcl2, and Ccl7 were upregulated." Ccl2 is in the Figure 7C legend.

## Human ERG haploinsufficiency (verbatim, Discussion)

- "a recent human genome-wide association study for rare disease revealed genetic variants in ERG that strongly correlate with primary lymphedema" (ref. 45, Greene 2023). The text adds that these variants prevent ERG's transcriptional function by mislocalizing it to the cytosol.
- "This evidence suggests that ERG/FLI1 dysfunction contributes to human lymphatic disorders."
- The Discussion compares the phenotype to FOXC2 disease: "phenocopies aspects of lymphedema-distichiasis syndrome caused by FOXC2 mutations."
- No patient skin or single-cell data are presented.

## Compensation (verbatim, Discussion)

- "Fli1 may compensate for Erg deficiency during embryonic development."

## Other verbatim checks

- Adult single-knockout tolerance and the Evans blue mesenteric leakage result (no significant difference) are confirmed from the Results.
- Samples and methods: Erg^fl/fl and Fli1^fl/fl mice came from Knockout Mouse Project ES cells. Prox1-CreERT2 mice came from T. Mäkinen.
- Data availability: GEO GSE296184.

## URLs read

- https://www.ebi.ac.uk/europepmc/webservices/rest/PMC13067931/fullTextXML at offsets 0, 39913, 79826, and 139913 (HTTP 200 each)

# Lymphatic malformation 14 (MONDO:0957954; OMIM 620602): research report

**Scope.** Lymphatic malformation 14 (LMPHM14) is an autosomal dominant primary lymphoedema caused by heterozygous germline variants in **ERG**, the ETS transcription factor gene at 21q22.2 (HGNC:3446; OMIM 165080). It should not be confused with the "ERG" potassium channel, KCNH2.

**How sources were accessed**
- The OMIM pages and the main medRxiv preprint refused automated access. OMIM content comes from search-result extracts. Preprint content comes from its Europe PMC abstract record and search extracts. Both are flagged where used.
- PubMed abstracts and Europe PMC full texts were read through a page-reading tool. Quotes are therefore short; check them against the source before storing them as exact-match evidence.

**Main points**
- The evidence base is very small. OMIM counts 5 affected people in 4 families from one report. Later work adds a few missense carriers.
- Onset runs from infancy to about 50 years. Affected body sites are almost undocumented.
- The best-supported mechanism is reduced nuclear or transcriptional ERG activity in lymphatic endothelium.
- Gene–disease validity ratings conflict: PanelApp rates ERG Green, while one GenCC submitter rates it Limited.
- Germline ERG loss of function is also linked to cytopenia and blood cancers, and tentatively to arterial and valve disease.
- No ERG-specific treatment exists. Management is that of primary lymphoedema generally.

---

## 1. Disease information

**Overview.** MedGen defines LMPHM14, citing Greene et al. 2023, as an "autosomal dominant disorder characterized by primary lymphedema" ([MedGen C5882718](https://www.ncbi.nlm.nih.gov/medgen/C5882718)). Primary lymphoedema is chronic swelling caused by a developmental or functional lymphatic defect. The founding report showed that "loss-of-function variants in the Erythroblast Transformation Specific (ETS)-family transcription factor encoding gene ERG lead to primary lymphoedema" (abstract, [PMID 36928819](https://pubmed.ncbi.nlm.nih.gov/36928819/), Nat Med, 2023).

| Resource | Identifier | Source |
|---|---|---|
| Mondo | MONDO:0957954 (lymphatic malformation 14) | [OLS4](https://www.ebi.ac.uk/ols4/api/ontologies/mondo/terms?obo_id=MONDO:0957954) |
| OMIM phenotype | 620602 | OLS4, MedGen |
| UMLS / MedGen | C5882718 / UID 1851480 | MedGen |
| GARD | 0026897 | OLS4 |
| UniProt disease | DI-06793 | [UniProt P11308](https://rest.uniprot.org/uniprotkb/P11308.json) |
| Orphanet, ICD-10/11, MeSH, DOID | No disease-specific code found in the Mondo or MedGen records | – |

- **Broader term:** MONDO:0019175 (primary lymphedema).
- **Synonyms:** LMPHM14 (MedGen). ERG-related primary lymphoedema is a descriptive name, not a registered synonym.
- **Data source type:** The information comes from individual research participants, mainly in the 100,000 Genomes Project, later summarised by aggregate resources. OMIM notes that its entry rests on one report with limited clinical information ([OMIM 620602](https://omim.org/entry/620602), search extract).

**Gene–disease validity**

| Source | Rating | Date |
|---|---|---|
| [Genomics England PanelApp](https://panelapp.genomicsengland.co.uk/panels/65/gene/ERG) | Green (high evidence), monoallelic | Updated to Green Dec 2024; re-reviewed Oct 2025 |
| [GenCC](https://thegencc.org/genes/HGNC:3446), Ambry Genetics | Limited for LMPHM14 | Evaluated 15 Mar 2024 |
| GenCC, PanelApp Australia | Strong, but for myelodysplastic syndrome | Evaluated 17 Jan 2025 |

The Limited rating predates the 2024–2026 functional and mouse studies, so it may be out of date.

## 2. Etiology

**Primary cause.** Genetic: a heterozygous germline ERG variant ([PMID 36928819](https://pubmed.ncbi.nlm.nih.gov/36928819/)).

**Genetic risk factors**
- The association came from 94 primary lymphoedema cases compared with 55,400 controls, under a dominant model for high-impact variants (Table 1, PMID 36928819).
- An affected parent is a risk factor, although one proband's variant arose de novo.

**Environmental risk factors, protective factors and gene–environment interactions.** None has been reported for LMPHM14. In mice, Erg/Fli1 loss worsened swelling after surgical lymphatic injury (Section 15). It is a reasonable inference, not a demonstrated fact, that skin infection, surgery or injury could unmask disease in carriers.

## 3. Phenotypes

Patient-level data are sparse. The full text of the founding paper gives no affected sites, venous findings or precise onset ages.

| Phenotype | HPO term | Evidence | Onset and course | Frequency |
|---|---|---|---|---|
| Lymphoedema | HP:0001004 (Lymphedema) | MedGen; PMID 36928819; PMID 38991192 | Infancy to about 50 years | Defining feature; penetrance in carriers unknown |
| Bilateral lower-limb swelling | HP:0003550 (Predominantly lower limb lymphedema) | One Y388C carrier, "bilateral intermittent lower limb swelling" (Table 1, [PMID 38991192](https://pubmed.ncbi.nlm.nih.gov/38991192/)) | Reported at 50 years; intermittent | One individual; site not stated for others |

**Reported individuals with lymphoedema**

| Variant | Sex | Onset | Notes | Source |
|---|---|---|---|---|
| p.Ser182Alafs*22 | F (proband) | More than 20 years before her father | Heterozygous | PMID 36928819; sex from [OMIM 165080](https://omim.org/entry/165080) extract |
| p.Ser182Alafs*22 | M (her father) | "over two decades later than his daughter, indicating milder disease" | Variant in 2 of 48 blood reads | PMID 36928819 |
| p.Thr224Argfs*15 | M | Not given | – | OMIM extract |
| p.Asn463Thrfs*42 | Sister and brother | Not given | Predicted protein extension | OMIM extract |
| p.Ala447Cysfs*19 | Not given | Not given | Variant tested in the founding paper; family not mapped in the text | PMID 36928819 |
| p.Pro306Leu | F | Under 1 year | Variant of uncertain significance (VUS) | PMID 38991192 |
| p.Pro306Leu | M | Not given | VUS | PMID 38991192 |
| p.Tyr388Cys | F | 8 years | Likely pathogenic | PMID 38991192 |
| p.Tyr388Cys | F | 50 years | Copy-neutral loss of heterozygosity in blood | PMID 38991192 |

One of the four original families was found only on chart review. That participant had been enrolled for an unrelated condition but showed "additional features consistent with primary lymphoedema" (PMID 36928819).

**Other phenotypes linked to germline ERG variants.** These are not established features of LMPHM14.
- **Blood:** thrombocytopenia (HP:0001873 (Thrombocytopenia)), neutropenia (HP:0001875 (Decreased total neutrophil count)), pancytopenia (HP:0001876 (Pancytopenia)), myelodysplasia (HP:0002863 (Myelodysplasia)) and acute myeloid leukaemia (HP:0004808 (Acute myeloid leukemia)), generally before age 40 (PMID 38991192). None of the four lymphoedema carriers in that paper had a blood phenotype. The authors state that "ERG variants in lymphedema and HM phenotypes have not yet coincided" (HM, haematological malignancy).
- **Arterial:** one Leu212* family had multiple aneurysms (HP:0005112 (Abdominal aortic aneurysm)) in a 52-year-old man and a stroke (HP:0001297 (Stroke)) in his 18-year-old son. "Neither lymphedema, nor hematological disorders, were reported in our pedigree" ([PMID 40630904](https://pubmed.ncbi.nlm.nih.gov/40630904/), 2025).
- **Valve and aorta:** a 2026 preprint describes 10 ERG variants in 11 patients with aortic or mitral valve abnormalities and aortic aneurysm before age 50. Six variants co-segregated with bone marrow failure or lymphoedema ([10.21203/rs.3.rs-9719377/v1](https://doi.org/10.21203/rs.3.rs-9719377/v1); not peer reviewed). Relevant terms are HP:0001659 (Aortic regurgitation) and HP:0004942 (Aortic aneurysm).

**General features of primary lymphoedema (not ERG-specific).** These include chronic limb swelling, dysplastic nails and skin papillomatosis ([NHS GeNotes](https://www.genomicseducation.hee.nhs.uk/genotes/knowledge-hub/primary-lymphoedema/), reviewed March 2024). Cellulitis (HP:0100658 (Cellulitis)) is a recognised complication.

**Quality of life.** No LMPHM14 data exist. For primary lymphoedema overall, patients "often have a reduced quality of life owing to the psychosocial and lifelong management burden" (abstract, [PMID 34675250](https://pubmed.ncbi.nlm.nih.gov/34675250/), 2021).

## 4. Genetic and molecular information

**Causal gene.** ERG, HGNC:3446 (ERG), NCBI Gene 2078, 21q22.2. UniProt lists a 479-residue canonical protein with a PNT domain (residues 113–199) and an ETS DNA-binding domain (residues 311–391) ([P11308](https://rest.uniprot.org/uniprotkb/P11308.json)). Numbering differs between isoforms. The clinical variants below use NM_182918.4.

| Variant (NM_182918.4) | Type | Classification | Predicted or observed effect |
|---|---|---|---|
| c.543del, p.Ser182fs | Frameshift | Pathogenic, no assertion criteria ([VCV002637921](https://www.ncbi.nlm.nih.gov/clinvar/variation/2637921/)) | Nonsense-mediated decay (NMD) predicted; mislocalised when overexpressed |
| c.671_672del, p.Thr224fs | Frameshift | Pathogenic, no assertion criteria ([VCV002637894](https://www.ncbi.nlm.nih.gov/clinvar/variation/2637894/)) | NMD predicted; mislocalised when overexpressed |
| c.1388del, p.Asn463fs | Final-exon frameshift | Pathogenic, no assertion criteria ([VCV002637893](https://www.ncbi.nlm.nih.gov/clinvar/variation/2637893/)) | May escape NMD |
| p.Ala447Cysfs*19 | Final-exon frameshift | No ClinVar LMPHM14 record found | May escape NMD; mislocalised when overexpressed |
| p.Tyr388Cys | Missense | Likely pathogenic (PMID 38991192) | Complete loss of transactivation; localisation like wild type |
| p.Pro306Leu | Missense | VUS (PMID 38991192) | Transactivation like wild type |

The "pathogenic" ClinVar labels carry no review criteria, so they should not be treated as independent ACMG classifications.

- **Preprint missense variants:** Pirri et al. report two novel missense variants near the ETS domain in 100,000 Genomes Project lymphoedema participants and analyse Y388C structurally ([medRxiv 2025.03.10.25323421](https://www.medrxiv.org/content/10.1101/2025.03.10.25323421v1), March 2025, search extract). A search extract also cites seven affected people in four families. These cases may overlap with the P306L and Y388C carriers in PMID 38991192, so the counts should not be added together.
- **Population constraint:** ERG is intolerant to loss of function. The gnomAD LOEUF (upper bound of the observed/expected loss-of-function ratio) is 0.234, with 5 variants observed against 44.8 expected (as cited in PMID 40630904). Allele frequencies for the LMPHM14 variants themselves were not retrieved.
- **Origin:** Germline, both inherited and de novo. Low-level mosaicism is discussed in Section 9.
- **Functional class:** Loss of function through haploinsufficiency, mislocalisation or loss of transactivation. No dominant-negative effect was found in the sources read.
- **Modifier genes:** None proven in humans. FLI1 is a candidate, because Fli1 partly compensates for Erg loss in mice ([PMID 41460562](https://pubmed.ncbi.nlm.nih.gov/41460562/), 2026).
- **Epigenetics:** No patient data. In endothelial cells, ERG "binds 93% of super-enhancers ranked according to H3K27ac" (abstract, [PMID 30892142](https://pubmed.ncbi.nlm.nih.gov/30892142/), 2019).
- **Chromosomal abnormalities:** None linked to LMPHM14. Somatic ERG fusions such as TMPRSS2-ERG and FUS-ERG are cancer events and are unrelated ([NCBI Gene 2078](https://www.ncbi.nlm.nih.gov/gene/2078)).

## 5. Environmental information

No toxic, occupational, lifestyle or infectious cause has been reported. Bacterial cellulitis is a complication of lymphoedema, not a cause of LMPHM14.

## 6. Mechanism and pathophysiology

### Causal chain

1. **A heterozygous germline ERG variant** (demonstrated in patients) alters one ERG allele. The mechanism then branches:
   - **1a. Early frameshift** (S182, T224) leads to a premature stop, which is predicted to trigger NMD and cause haploinsufficiency. *Inferred from variant position.*
   - **1b. Mutant protein is mislocalised.** S182, T224 and A447 frameshift proteins showed more cytosolic signal in HEK293 cells. *Demonstrated by overexpression only.*
   - **1c. ETS-domain missense** (Y388C) results in complete loss of transactivation despite normal localisation. *Demonstrated in vitro.*
2. **All branches lead to reduced ERG transcriptional activity in lymphatic endothelial cells (LECs).** The founding authors propose "reduced ERG availability in the nucleus". *Inferred; not measured in patient LECs.*
3. **Reduced ERG activity causes lower expression of lymphatic identity genes**, including FLT4 (VEGFR3), LYVE1, SOX18 and PROX1. *Demonstrated by knockdown in human dermal LECs* ([PMID 38965683](https://pubmed.ncbi.nlm.nih.gov/38965683/), 2024).
4. **Loss of this programme impairs lymphatic development and repair.** *Demonstrated in mice; inferred in humans.* It branches into:
   - **4a.** abnormal embryonic patterning;
   - **4b.** failure to form lymphatic valves;
   - **4c.** poor regenerative lymphangiogenesis.
5. **Defective vessels and valves result in impaired lymph drainage.** *Demonstrated in mice lacking both Erg and Fli1; inferred for human haploinsufficiency.*
6. **Impaired drainage leads to interstitial fluid accumulation, seen clinically as lymphoedema.**
7. **Chronic stasis leads to skin change and cellulitis.** *General lymphoedema knowledge, not shown for LMPHM14.*

### Supporting detail

- **ERG in lymphatic endothelium.** ERG is present at similar levels in human dermal LECs and umbilical vein endothelial cells. It co-localises with PROX1 in LEC nuclei and in mouse ear lymphatics (PMID 36928819).
- **Mislocalisation.** P values against wild type were 1.52 × 10⁻¹¹ (S182Afs*22), 4.10 × 10⁻¹³ (T224Rfs*15) and 3.03 × 10⁻⁵ (A447Cfs*19) (PMID 36928819).
- **Transcriptional network.** The preprint links ERG with PROX1 and GATA2 in dermal LEC gene programmes ([PPR989733](https://europepmc.org/article/PPR/PPR989733)). This fits the clinical overlap with GATA2 disease.
- **Valves.** In mice, "Erg alone plays a critical role in lymphatic valve development" (full text, PMID 41460562).
- **Wnt and junctions.** In endothelium generally, "ERG controls the Wnt/β-catenin pathway by promoting β-catenin stability" (abstract, [PMID 25584796](https://pubmed.ncbi.nlm.nih.gov/25584796/), 2015). ERG also enhances VE-cadherin promoter activity ([PMID 18195090](https://pubmed.ncbi.nlm.nih.gov/18195090/), 2008). Their contribution to human lymphoedema is untested.
- **Immune and clotting changes.** Loss of both Erg and Fli1 in mouse LECs nearly abolished Ccl21 and reduced dendritic cell migration to a lymph node by 20.6%. Serpine1 protein in lymph rose 30.5-fold (PMID 41460562). Relevance to patients is unknown.
- **Metabolic changes.** None reported.

**Why lymphatics are the main site.** A 2026 commentary attributes human disease to "an essential, largely Fli1-independent role for Erg during embryonic lymphatic development". It also suggests ETS redundancy in blood vessels, a lower ERG threshold in lymphatics, or survivorship bias ([PMID 41766660](https://pubmed.ncbi.nlm.nih.gov/41766660/)). These are hypotheses.

**Molecular profiling.** Single-cell data from mouse mesenteric LECs (GEO GSE296184) show loss of capillary, collecting and valve signatures after combined Erg/Fli1 deletion (PMID 41460562). No patient transcriptomic, proteomic, metabolomic or spatial data were found.

**Suggested terms**
- *Biological process:* GO:0001946 (lymphangiogenesis); GO:0001945 (lymph vessel development); GO:0036303 (lymph vessel morphogenesis); GO:0060836 (lymphatic endothelial cell differentiation); GO:0060070 (canonical Wnt signaling pathway); GO:0006357 (regulation of transcription by RNA polymerase II)
- *Molecular function:* GO:0000981 (DNA-binding transcription factor activity, RNA polymerase II-specific)
- *Cell type:* CL:0002138 (endothelial cell of lymphatic vessel)

## 7. Anatomical structures affected

| Level | Structure | Evidence |
|---|---|---|
| Organ system | Lymphatic vessels, UBERON:0001473 (lymphatic vessel) | Human phenotype; mouse models |
| Substructure | UBERON:0034949 (lymphatic valve) | Mouse only |
| Region | UBERON:0008784 (lower limb segment) | One patient with a documented site |
| Tissue | UBERON:0002097 (skin of body); UBERON:0002067 (dermis) | Dermal LEC and mouse skin studies |
| Cell | CL:0002138 (endothelial cell of lymphatic vessel) | In vitro and mouse |
| Subcellular | GO:0005634 (nucleus), reduced ERG; GO:0005829 (cytosol), mislocalised ERG | HEK293 overexpression |

- **Secondary sites:** The aorta (UBERON:0000947 (aorta)) and haematopoietic stem cells (CL:0000037 (hematopoietic stem cell)) are implicated in other ERG phenotypes, not established in LMPHM14.
- **Laterality:** Bilateral in the one patient described; otherwise unreported.

## 8. Temporal development

- **Onset:** Variable. Documented ages are under 1 year, 8 years and 50 years (PMID 38991192). Onset differed by more than 20 years within one family (PMID 36928819), although the father's low variant level may explain that.
- **Pattern:** Presumed insidious and chronic. One patient had intermittent swelling.
- **Stages, progression and remission:** Not described for LMPHM14.
- **Critical period:** Mouse data point to embryogenesis. Deleting Erg alone in LECs harmed embryos but caused no overt lymphatic abnormality in adults (PMID 41460562).

## 9. Inheritance and population

- **Inheritance:** HP:0000006 (Autosomal dominant inheritance). At least one case was de novo.
- **Penetrance:** Unresolved. Genomics England lists it as complete. However, the haematology study says "Whether lymphedema is a highly penetrant phenotype and hence seen in family units remains unanswered" (PMID 38991192). Two Leu212* carriers, aged 52 and 18, had no lymphoedema (PMID 40630904). Together these make incomplete penetrance likely (HP:0003829 (Typified by incomplete penetrance)).
- **Expressivity:** Variable in age at onset and, apparently, in organ involvement.
- **Mosaicism, with two interpretations.** The affected father carried S182Afs*22 in 2 of 48 blood reads. Greene et al. conclude he was mosaic. Zerella et al. instead attribute the low level (about 4%) to copy-neutral loss of heterozygosity that corrected about 92% of blood cells. Either way, blood testing can miss the variant.
- **Anticipation:** No evidence. The earlier onset in the daughter is better explained by the father's low variant level.
- **Founder effects, consanguinity, carrier frequency, sex ratio and ethnic distribution:** Not reported. Both sexes are affected.
- **Disease-specific prevalence and incidence:** Unknown; fewer than about 15 individuals were identifiable here.
- **Prevalence of all primary lymphoedema:** Loosely sourced figures include about 1 in 100,000 ([StatPearls](https://www.ncbi.nlm.nih.gov/books/NBK537239/)). A 2022 paper cites 1:100,000 to 1:500,000 and considers the true figure likely higher ([10.1038/s41598-022-17958-7](https://doi.org/10.1038/s41598-022-17958-7)). Both are from search extracts.

## 10. Diagnostics

No ERG-specific diagnostic criteria exist. The approach is to diagnose primary lymphoedema clinically, then confirm the cause genetically.

**Genetic testing**
- **Gene panel:** ERG is Green on the NHS primary lymphoedema panel, test R136 ([NHS PanelApp](https://nhsgms-panelapp.genomicsengland.co.uk/entities/ERG)). MedGen lists one clinical sequencing test.
- **Exome or genome sequencing:** Genome sequencing discovered the disease (PMID 36928819), and exome sequencing found Leu212* (PMID 40630904). It is useful when a panel predates 2023 or lacks ERG. Term: NCIT:C101295 (Whole Exome Sequencing).
- **Tissue choice:** Variants "should be tested in germ line, nonhematopoietic tissues, such as fibroblasts, mesenchymal stromal cells or hair" (PMID 38991192). This matters because blood can lose the variant.
- **Expected yield:** A molecular diagnosis was reached in "26% of all patients overall and 41% of those tested" with primary lymphatic anomalies (abstract, [PMID 32409509](https://pubmed.ncbi.nlm.nih.gov/32409509/), 2020). This predates the discovery of ERG.
- **Microarray, karyotype, FISH, mitochondrial and repeat testing:** No established role for ERG disease.
- **General term:** NCIT:C15709 (Genetic Testing).

**Imaging and laboratory tests**
- **Lymphoscintigraphy** (NCIT:C67262 (Lymphoscintigraphy)) can assess lymphatic function. ERG-specific patterns were not retrievable.
- **Full blood count** is a reasonable precaution given the ERG cytopenia syndrome. This is my suggestion, not a published LMPHM14 recommendation.
- **Echocardiography or aortic imaging** rests only on a case report and a preprint, so it should be decided case by case.
- **Biomarkers and biopsy:** None validated.

**Differential diagnosis**

| Condition | Term | Distinguishing point |
|---|---|---|
| Milroy disease | MONDO:0007919 (lymphatic malformation 1) | Separate OMIM entry (153100); separated from LMPHM14 by genetic testing |
| Lymphoedema-distichiasis | MONDO:0007922 (lymphedema-distichiasis syndrome) | FOXC2; extra eyelashes. Mouse Erg loss "phenocopies aspects" of it (PMID 41460562) |
| Emberger syndrome | MONDO:0013540 (deafness-lymphedema-leukemia syndrome) | GATA2; lymphoedema with myelodysplasia. The closest clinical comparison (PMID 38991192) |
| Secondary lymphoedema | – | History of cancer treatment, infection or trauma |

**Screening.** No newborn or population screening. Targeted testing of relatives is reasonable once a familial variant is confirmed.

## 11. Outcome and prognosis

- **Survival, life expectancy and mortality:** No data. No death attributed to LMPHM14 was found.
- **Morbidity:** Expected to follow primary lymphoedema generally: lifelong swelling, recurrent cellulitis and reduced quality of life.
- **Complications that remain uncertain:** blood disease, aneurysm and valve disease (Section 3).
- **Prognostic factors:** None established. The affected father with a low variant level had milder disease, which is a single observation.
- **Recovery:** No evidence of spontaneous remission. The condition is managed, not cured.

## 12. Treatment

**No treatment has been tested in LMPHM14.** Everything below is extrapolated from lymphoedema in general.

| Treatment | NCIT term | Evidence |
|---|---|---|
| Compression bandaging or hosiery | NCIT:C157735 (Compression Therapy) | Recommended by NHS GeNotes. In a trial of chronic leg oedema with recurrent cellulitis, cellulitis recurred in 15% with compression and 40% of controls; hazard ratio 0.23 (95% CI 0.09–0.59) ([PMID 32786188](https://pubmed.ncbi.nlm.nih.gov/32786188/), NEJM, 2020) |
| Prompt antibiotics for cellulitis | NCIT:C15620 (Antibiotic Therapy) | NHS GeNotes: "low threshold for antibiotic treatment of suspected cellulitis" |
| Prophylactic antibiotics | NCIT:C51993 (Antibiotic Prophylaxis) | NHS GeNotes, for recurrent cellulitis |
| Physiotherapy and exercise | NCIT:C15302 (Physical Therapy); NCIT:C62739 (Exercise Intervention) | General supportive care; no LMPHM14-specific evidence retrieved |
| Lymphaticovenous anastomosis | NCIT:C159300 (Lymphovenous Bypass) | Review of leg lymphoedema of mixed cause: best reported reduction 63.8% ([PMID 32367914](https://pubmed.ncbi.nlm.nih.gov/32367914/), 2020) |
| Liposuction | NCIT:C157908 (Liposuction) | 67 leg cases, 36 of them primary: median excess volume down 115% at 5 years ([PMID 38074499](https://pubmed.ncbi.nlm.nih.gov/38074499/), 2023) |
| Genetic counselling | NCIT:C15240 (Genetic Counseling) | NHS GeNotes |

- **Surgical caution:** ERG loss impairs lymphatic regeneration in mice, so results from other causes of lymphoedema may not transfer. This is an inference.
- **Drugs:** No approved ERG-directed drug was found. A 2026 review lists ketoprofen (CHEBI:6128 (ketoprofen)) among "promising therapeutic targets" for lymphoedema ([PMID 43003070](https://pubmed.ncbi.nlm.nih.gov/43003070/)). It has not been studied in LMPHM14.
- **Gene, cell, RNA and immune therapies; pharmacogenomics:** None found.
- **Clinical trials:** No ERG-specific trial was found. [NCT05629026](https://clinicaltrials.gov/study/NCT05629026) is recruiting for a micro-biopsy study of lymphatic dysfunction in primary and secondary lymphoedema.
- **Care pathways:** The International Society of Lymphology consensus ([PMID 32521126](https://pubmed.ncbi.nlm.nih.gov/32521126/), 2020) and the VASCERN patient pathway for primary and paediatric lymphoedema ([PMID 38143023](https://pubmed.ncbi.nlm.nih.gov/38143023/), 2024). Neither was shown to address ERG.

## 13. Prevention

- **Primary prevention:** Not possible through lifestyle or vaccination.
- **Reproductive options:** Each child of a heterozygous carrier has a 50% chance of inheriting the variant. Prenatal or preimplantation testing is technically possible when the variant is known, but uncertain penetrance makes counselling difficult. No LMPHM14-specific guidance was found.
- **Secondary prevention:** Cascade testing of relatives, using non-blood tissue if blood is negative but suspicion remains.
- **Tertiary prevention:** Compression and early treatment of cellulitis.
- **Public health, immunisation and environmental measures:** Not applicable.

## 14. Other species and natural disease

- **Natural disease:** No naturally occurring ERG lymphoedema in animals was found. OMIA was not searched directly.
- **Orthologues:** Mouse *Erg* (NCBI Gene 13876; NCBITaxon:10090 (Mus musculus)). Zebrafish *erg* (NCBI Gene 494073; NCBITaxon:7955 (Danio rerio)), expressed in the cardiovascular system ([ZFIN](https://zfin.org/ZDB-GENE-041212-40)). Zebrafish gene 405763 also carries the alias "erg" but is the potassium channel *kcnh6a*.
- **Conservation:** The lymphatic role is shared between human LECs and mouse models.
- **Transmission:** Not applicable; the disease is not infectious.

## 15. Model organisms

| Model | Main findings | Relevance | Source |
|---|---|---|---|
| Mouse, LEC-specific *Erg* deletion in embryos (Prox1-CreERT2) | 1.8-fold wider lymphatic midline gap; Vegfr3 down 34.9%; no discernible mesenteric valves; death by E20.5 | Best published match for a developmental ERG defect | PMID 41460562 |
| Mouse, LEC-specific *Erg* deletion in adults | No noticeable lymphatic abnormality or lymphoedema | Suggests compensation by Fli1 | PMID 41460562 |
| Mouse, LEC-specific *Erg* and *Fli1* deletion in adults | Chylothorax and chylous ascites; most died within a month; thoracic duct 2.8-fold wider | More severe than human disease | PMID 41460562 |
| Same double mutant after injury | Lymphatic sprouts down 84.0%; tail diameter 1.3-fold and footpad thickness 2.0-fold versus wild type | Models injury-provoked swelling | PMID 41460562 |
| Mouse, lymphatic-specific *ERG* deletion with wounding | "only ERG deficiency affected the regeneration of lymphatic vessels during wound healing" (abstract) | Supports an ERG-specific role in repair | PMID 38965683 |
| Mouse, lymphatic endothelium-specific *Erg* deletion | Supports a role in lymphangiogenesis | Preprint; details not retrieved | PPR989733 |
| Mouse, Tie2-Cre *Erg* deletion | Embryos "died by mid-gestation"; angiogenesis compromised | Shows wider vascular need | [PMID 26061019](https://pubmed.ncbi.nlm.nih.gov/26061019/) |
| Mouse, homozygous *Erg* ΔEx4 | Embryonic lethal; cardiac valve defects | Relevant to human valve findings | [PMID 22932696](https://pubmed.ncbi.nlm.nih.gov/22932696/) |
| Human dermal LECs, ERG silencing | Reduced lymphatic genes; impaired tube formation | Human cell relevance | PMID 38965683 |
| HEK293, mutant ERG overexpression | Cytosolic mislocalisation | Not endothelial; not at natural expression levels | PMID 36928819 |

**Limitations**
- Patients carry one altered copy in every cell. Most mouse models delete both copies in selected cells at a chosen time.
- No heterozygous mouse with a patient variant, no patient iPSC-derived LEC model and no zebrafish lymphoedema model was found.

**Applications.** These models suit study of valve formation, lymphatic regeneration, Fli1 compensation and testing of missense variants.

---

## Evidence gaps to flag in the knowledge base

1. **Clinical detail:** affected sites, venous disease and lymphoscintigraphy are largely unreported. The Pirri preprint may contain them, and its full text should be checked manually.
2. **Penetrance:** the database label "complete" conflicts with unaffected loss-of-function carriers.
3. **P306L:** this is a VUS that behaves like wild type in transactivation testing. It should not be entered as causal.
4. **Phenotype boundary:** whether lymphoedema, cytopenia and arterial or valve disease form one ERG syndrome is unresolved.
5. **Mechanism:** haploinsufficiency has not been demonstrated in patient lymphatic endothelium.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 26 |
| Resolved | 25 |
| Unresolved (possible confabulation) | 1 |
| Unverifiable | 0 |
| Quoted claims checked | 10 |
| Quoted claims found in source | 9 |
| Quoted claims **not** found in source | 1 |
| References weighed for topical relevance | 25 |
| On topic | 13 |
| Off topic | 0 |

### Unresolved references

These identifiers did not resolve to a record and may be fabricated. A lookup that failed for transport reasons is indistinguishable from one that failed because the record does not exist, so spot-check before acting on them:

- `DOI:10.21203/rs.3.rs-9719377/v1` (2 mentions) - Identifier did not resolve to a record

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:40630904` *(abstract only)*: "Neither lymphedema, nor hematological disorders, were reported in our pedigree"
  - closest text in source: "CONCLUSION: Our report discusses the possibility that loss-of-function variants in ERG may act as a risk factor for arterial disease."

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 51 |
| Resolved | 50 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Terms whose name was checked | 44 |
| Terms named correctly | 44 |
| Terms named as a **different** term | 0 |

50 of 51 terms resolved to a current term; the rest could not be looked up either way.