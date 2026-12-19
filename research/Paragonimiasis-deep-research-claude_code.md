---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-15T18:42:56.858389'
end_time: '2026-12-15T18:46:03.921951'
duration_seconds: 187.06
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Paragonimiasis
  mondo_id: MONDO:0005895
  category: Infectious Disease
  causal_genes: not recorded
  omim_id: not recorded
  synonyms: Paragonimus westermani disease or disorder; Paragonimus westermani infectious
    disease; Paragonimus westermani caused disease or disorder; infection by Paragonimus;
    lung fluke disease; lung fluke infection; pulmonary paragonimiasis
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
  web_search_requests: 31
  num_turns: 40
  total_cost_usd: 1.3956791000000004
  session_id: 494ab9ad-8f1c-4b09-94ab-9469d90ce8dd
  stop_reason: end_turn
  permission_denials: 7
  denied_tools:
  - Bash
  - Write
  tool_calls: 39
  retrieval_calls: 32
  assistant_text_blocks: 4
citation_count: 36
reference_validation:
  total_references: 40
  verified: 40
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  relevance_assessed: 40
  on_topic: 13
  validator_version: 0.8.0
term_validation:
  total_terms: 8
  verified: 8
  not_found: 0
  obsolete: 0
  unverifiable: 0
  confabulation_rate: 0.0
  labels_checked: 6
  labels_matching: 6
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Paragonimiasis
- **MONDO ID:** MONDO:0005895 (if available)
- **Causal gene(s):** not recorded
- **OMIM:** not recorded
- **Synonyms:** Paragonimus westermani disease or disorder; Paragonimus westermani infectious disease; Paragonimus westermani caused disease or disorder; infection by Paragonimus; lung fluke disease; lung fluke infection; pulmonary paragonimiasis
- **Category:** Infectious Disease

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Paragonimiasis** covering all of the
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

Let me query PubMed directly for key papers.

I'm gathering sources through web search (the shell is blocked for PubMed queries). Next I'll look into pathogenesis, epidemiology, diagnostics, and ontology IDs.

I'm almost done gathering sources. A couple more searches on burden and on immunopathology in the brain and in animals, then I'll write the report.

**Scope of this report.** It covers MONDO:0005895 (paragonimiasis), a food-borne infection caused by lung flukes of the genus *Paragonimus*. The main species is *P. westermani*, NCBITaxon:34504 (Paragonimus westermani). **There is no human causal gene.** The template records none and none exists; the disease is caused by infection, not inheritance. The gene, variant, inheritance and genetic-testing sections are therefore marked not applicable. Where those sections ask about genomics, the report gives the parasite's genome instead.

**How the sources were gathered.** All sources came from web search in this session. The shell was blocked, so I could not query PubMed directly. Each PMID was confirmed through a search result except where a note says otherwise. Where an ontology ID could not be checked, the concept is left without one.

---

## 1. Disease information

- **What it is.** A parasitic infection caused by *Paragonimus* trematodes. The MONDO record ([SAIL concept library mirror](https://conceptlibrary.saildatabank.com/api/v1/ontology/node/MONDO:0005895/)) cross-references:
  - ICD-10-CM **B66.4**
  - MeSH **D010237**
  - Orphanet and UMLS
- **Synonyms** in MONDO include "lung fluke disease" and "pulmonary paragonimiasis".
- **The parasite.** *P. westermani* is MeSH D048492 ([MeSH](https://meshb.nlm.nih.gov/record/ui?ui=D048492)).
- **How infection happens.** People eat raw or undercooked freshwater crabs or crayfish that carry metacercariae. The flukes migrate to the lungs and form cysts ([CDC clinical overview](https://www.cdc.gov/paragonimus/hcp/clinical-overview/index.html)).
- **Key reviews:**
  - Procop 2009, *Clin Microbiol Rev* 22:415–446, **PMID 19597007** ([PMC2708389](https://pmc.ncbi.nlm.nih.gov/articles/PMC2708389))
  - Diaz 2013, **PMID 23824370** ([PMC3719489](https://pmc.ncbi.nlm.nih.gov/articles/PMC3719489))
  - Blair 2022, *Parasitology* 149:1286–1295, PMID 35292126. I found this PMID only in library catalog records ([PMC10090773](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC10090773/)).
  - Blair 2019 chapter, *Adv Exp Med Biol* 1154:105–138 ([JCU](https://researchonline.jcu.edu.au/61907/))
- **Data source type.** Aggregated disease-level resources (CDC, WHO, MONDO) plus case series built from hospital records.

## 2. Etiology

- **Cause.** Infection with *Paragonimus* spp.:
  - *P. westermani* in Asia
  - *P. africanus* in Africa
  - *P. mexicanus* in Central and South America
  - *P. kellicotti* in North America
  
  Sources: [CDC](https://www.cdc.gov/paragonimus/hcp/clinical-overview/index.html); Diaz 2013, PMID 23824370.
- **Environmental and behavioural risk factors:**
  - **Food preparation.** Eating crustaceans raw or only marinated "in vinegar, brine, or wine". Raw crabs or crayfish are also used in some traditional medicines in Korea, Japan and parts of Africa ([CDC](https://www.cdc.gov/parasites/paragonimus/epi.html)).
  - **Paratenic hosts.** In southern Kyushu, Japan, people eat uncooked wild boar meat that carries larvae. One report gives wild boar as the source in 43.2% of Japanese patients, against 26.4% for freshwater crab ([PMC8025406](https://pmc.ncbi.nlm.nih.gov/articles/PMC8025406)).
  - **United States (Missouri).** Cases followed eating raw crayfish on river trips, linked with "alcohol consumption, dares, and demonstration of survival skills". Eight of 9 patients were male ([MMWR 59(48)](https://www.cdc.gov/mmwr/preview/mmwrhtml/mm5948a1.htm)).
- **Genetic risk and protective factors.** I found no host susceptibility loci in GWAS or ClinVar. Not established.
- **Protective factors.** Cooking crustaceans to at least 145 °F (~63 °C) ([CDC](https://www.cdc.gov/paragonimus/about/index.html)).
- **Gene–environment interactions.** None reported.

## 3. Phenotypes

| Phenotype | HPO | Frequency / notes | Source |
|---|---|---|---|
| Hemoptysis (recurrent, rusty sputum) | HP:0002105 (Hemoptysis) | The most common symptom in a series of 39 patients from Manipur, India; 23 had been treated for TB first | PMID 3603646 |
| Eosinophilia (laboratory finding) | not verified | 82.9% in a pediatric series from SW China; mean count 1,626/mm³ in Missouri | PMID 28640131; [Lane 2012](https://pmc.ncbi.nlm.nih.gov/articles/PMC3414046) |
| Pleural effusion | HP:0002202 (Pleural effusion) | 68.9–81.8% in pediatric series | [PMC10229819](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC10229819/); PMID 40664180 |
| Pericardial effusion | not verified | Associated with longer hospital stay | PMID 28640131 |
| Fever, cough, chest pain | not verified | Common in Missouri cases (ages 10–32) | [MMWR](https://www.cdc.gov/mmwr/preview/mmwrhtml/mm5948a1.htm) |
| Seizure (Jacksonian or generalized), headache, visual disturbance | HP:0001250 (Seizure) | Cerebral disease reported in 1.6–26.6% of patients in hospital statistics | PMID 16325294 context; [Korean series](https://search.bvsalud.org/gim/resource/en/wpr-107319) |
| Weakness from spinal disease | not verified | The most common sign of pediatric intraspinal disease | PMID 40190596 |
| Asymptomatic eosinophilia | — | 7% of children | PMID 28640131 |

- **Onset.** Early abdominal symptoms come first, then lung disease. Incubation is about 65–90 days ([WHO SEARO](https://cdn.who.int/media/docs/default-source/searo/food-safety/paragonimiasis.pdf)).
- **Course.** Usually chronic, from mild to moderate. Cerebral disease can be severe and long-lasting: one case had seizures for 35 years ([KJP 2022](https://koreascience.kr/article/JAKO202231461130564.pub)).
- **Quality of life.** I found no EQ-5D or SF-36 data.

## 4. Genetic and molecular information

**Human causal genes, variants, modifier genes, epigenetics and chromosomal abnormalities:** not applicable.

**Pathogen genomics:**
- **First *P. westermani* genome** (Oey et al., GigaScience 2019, **PMID 30520948**):
  - 922.8 Mb assembly, about 84% of the estimated 1.1 Gb genome
  - 12,852 protein-coding genes
  - 45% repeat-derived DNA (LINE and LTR elements)
  - ~20.6 kb mitochondrial genome
- **Four-species follow-up:** comparative genomics of four *Paragonimus* species ([GigaScience giaa073](https://academic.oup.com/gigascience/article/9/7/giaa073/5873693)).

## 5. Environmental information

- **Infectious agents:** *Paragonimus* spp., including NCBITaxon:34504 (Paragonimus westermani).
- **First intermediate host:** freshwater snails.
- **Second intermediate hosts:** crabs, and crayfish (*Cambarus*, *Orconectes*) ([Lane 2012](https://wwwnc.cdc.gov/eid/article/18/8/12-0335)).
- **Contamination levels in crayfish.** Metacercariae were found in 69%, 67% and 37% of crayfish from three Missouri rivers (Fischer et al. 2011, PMID 21633042; [PMC3110363](https://pmc.ncbi.nlm.nih.gov/articles/PMC3110363/)).
- **Lifestyle:** raw-crustacean dishes, and alcohol use in the US cases (see section 2).

## 6. Mechanism and pathophysiology

**Ordered causal chain:**

1. A person eats metacercariae in raw crab, crayfish or boar meat. This **leads to** excystment in the gut, which is driven by the larva's own cysteine proteases (PMID 7707186).
2. Newly excysted larvae secrete excretory–secretory products (ESP), mainly 27 and 28 kDa cysteine proteases. These **result in** invasion through the gut wall, the peritoneum and the diaphragm ([PMC2532610](https://pmc.ncbi.nlm.nih.gov/articles/PMC2532610)). The migration route itself is from the review literature, not shown directly in these papers.
3. Larval migration and secreted proteases **trigger** eosinophil recruitment and activation:
   - The 27 kDa protease induces superoxide production and degranulation (**PMID 18552546**).
   - ESP induces eosinophil apoptosis in a dose-dependent way: 22.6% versus 2.8% in controls at 3 h (**PMID 10743354**).
   - The proteases blunt IgG-dependent eosinophil killing ([Infect Immun 2001;69:1599](https://journals.asm.org/doi/10.1128/iai.69.3.1599-1604.2001)).
   
   These steps **lead to** blood and pleural eosinophilia alongside immune evasion.
4. Worms reach the pleural space and lungs. This **results in** pleural effusion and pneumothorax, then worm cysts (subpleural necrotic nodules) and burrow tracks (PMID 35736870; PMID 22457403).
5. Cysts open into the bronchi. This **leads to** hemoptysis and eggs in the sputum. Swallowed eggs appear in the stool.
6. **Branch: ectopic migration.** Worms reach the brain, spinal cord or abdomen:
   - In rat brain, ESP recruits activated monocytes and microglia through heat-labile protease activity, which **results in** tissue injury (PMID 16325294; this PMID is a probable match).
   - In cultured microglia, ESP causes nitric oxide (NO) release via MAPK and NF-κB at low doses, and cell death at high doses (PMID 16272822).
   - Clinically this **leads to** seizures, intracerebral hemorrhage (PMID 30984986) and spinal weakness.

**Checklist categories:**
- **Molecular and immune:** cysteine proteases, MAPK/NF-κB in microglia, and eosinophil degranulation. Cell type: CL:0000771 (eosinophil).
- **Tissue damage:** necrosis and granuloma formation, then fibrous cyst walls.
- **Proteomics, omics, single-cell and spatial data:** I found no human data. There is a 2026 rat transcriptomic study of stage-specific lung remodelling with *P. proliferus* (PMID 42789671).
- **GO terms:** not verified in this session.

## 7. Anatomical structures affected

- **Primary:** lungs and pleura, presenting as subpleural or subfissural nodules, effusion and pneumothorax (PMID 22457403).
- **Secondary:**
  - brain, usually the occipital, posterior parietal and temporal lobes ([1977 series](https://search.bvsalud.org/gim/resource/en/wpr-107319))
  - spinal canal
  - pericardium
  - abdomen and subcutaneous tissue
- **Lymph nodes:** mediastinal lymphadenopathy is common.
- **Laterality:** variable.
- **UBERON IDs:** not verified.

## 8. Temporal development

- **Onset:** subacute, 3–8 weeks to pleural invasion; incubation about 65–90 days.
- **Stages:** acute migratory/pleural stage, then chronic pulmonary cyst stage.
- **Duration and remission:** without treatment, infection is chronic; adult flukes are reported to live for many years. Treatment usually cures it.
- **Critical period:** early diagnosis before cerebral spread. Misdiagnosis delays treatment: misdiagnosis rates of 69–89% in China between 2009 and 2019 are cited in Blair 2022.

## 9. Inheritance and population

- **Inheritance:** not applicable (not heritable).
- **Burden estimates:**
  - About 293.8 million people at risk ([EID 2005](https://wwwnc.cdc.gov/eid/article/11/10/05-0614_article)).
  - About 20 million infected, as cited in a review ([PMC10090779](https://pmc.ncbi.nlm.nih.gov/articles/PMC10090779/)).
  - Food-borne trematodiases as a whole: 56.2 million infections and 665,352 DALYs in 2005 (Fürst 2012, *Lancet Infect Dis* 12:210, DOI 10.1016/S1473-3099(11)70294-8).
  - GBD 2021 projects that the burden will stay roughly stable to 2030, higher in males, peaking at ages 50–59 (PMID 39676162, from catalog; [PMC11648293](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC11648293/)).
- **Geography:**
  - China, Korea, Japan, the Philippines, Vietnam, Thailand, Laos, NE India (PMID 40306570)
  - West Africa
  - Latin America, e.g. Ecuador
  - the US Mississippi basin
- **US numbers.** Only 7 locally acquired US cases were reported in 1968–2008 ([Lane 2012](https://pmc.ncbi.nlm.nih.gov/articles/PMC3414046)).
- **Demographics:** cases cluster in males and in children in rural endemic areas.

## 10. Diagnostics

- **Gold standard:** eggs in sputum, stool or bronchoalveolar lavage, or in tissue biopsy ([CDC DPDx](https://www.cdc.gov/dpdx/paragonimiasis/index.html)).
  - Sensitivity is low: eggs are found in only 11–15% of stool samples ([PMC13591835](https://pmc.ncbi.nlm.nih.gov/articles/PMC13591835/)).
- **Serology:**
  - CDC 8 kDa immunoblot: 96% sensitivity, 99% specificity (**PMID 3195692**).
  - ELISA: 82–93% sensitivity. A recombinant cysteine-protease ELISA gave 92.9% sensitivity and 91.9% specificity ([PMC10324007](https://pmc.ncbi.nlm.nih.gov/articles/PMC10324007/)).
  - Limits: antibodies cross-react between species and stay positive after cure.
- **Imaging (CT):**
  - necrotic subpleural nodules in about 87%
  - worm tracks in 18–48%
  - cavitation
  - effusion
  
  Sources: PMID 35736870; PMID 22457403. Brain MRI shows conglomerate ring-enhancing lesions and hemorrhage.
- **Differential diagnosis:** tuberculosis (the most common misdiagnosis), pneumonia, lung cancer, other eosinophilic lung diseases ([PMC12863842](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC12863842/)).
- **Genetic or omics tests:** none for host genetics. Parasite PCR (COI, ITS2) is used for species identification.
- **Screening:** none established beyond targeted eosinophilia work-up in exposed people.

## 11. Outcome and prognosis

- **Mortality:** low. Deaths come mainly from cerebral infection (Fürst 2012).
- **Treatment response:** good. Cure rates are high with triclabendazole (TCZ) or praziquantel (PZQ).
- **Morbidity:** chronic hemoptysis; lasting seizures or neurological deficits after cerebral disease.
- **Complications:**
  - pneumothorax and empyema
  - pericarditis
  - intracerebral hemorrhage
  - repeated failed TB treatment
- **Prognostic factors:** cerebral or spinal involvement, delayed diagnosis, and pericardial effusion (linked to longer hospital stay, PMID 28640131).
- **Prognostic biomarkers:** none validated.

## 12. Treatment

| Drug | Regimen | Notes |
|---|---|---|
| Triclabendazole | 20 mg/kg in two 10 mg/kg doses on one day | WHO first-line ([WHO fact sheet](https://www.who.int/news-room/fact-sheets/detail/foodborne-trematode-infections); [WHO Q&A](https://www.who.int/news-room/questions-and-answers/item/neglected-tropical-diseases-paragonimiasis)). Open trials: 99.6% efficacy in 226 patients ([OAE 2022 review](https://www.oaepublish.com/articles/ohir.2022.10)); review PMID 16307491 |
| Praziquantel — CHEBI:45267 (praziquantel); NCIT:C47683 (Praziquantel) | 25 mg/kg three times daily for 2 days (CDC) or 3 days (WHO) | CDC drug of choice; some patients need repeat courses |
| Bithionol | historical | Cured all 39 patients in Manipur (PMID 3603646) |

- **Surgery:** pleural drainage and decortication for empyema; resection of brain lesions or hematomas in selected cases. Spinal lesions no longer routinely need resection (PMID 40190596).
- **Supportive care:** antiepileptic drugs; corticosteroids for cerebral disease (from clinical practice, not well studied).
- **Not applicable:** gene, cell, RNA, targeted and immune therapies; pharmacogenomics.
- **Trials:** I found no NCT trials. Randomized head-to-head trials of PZQ versus TCZ are still needed.

## 13. Prevention

- **Primary prevention:**
  - Cook crustaceans and game meat thoroughly.
  - Educate the public and clinicians, as in the Missouri health advisory ([MO DHSS](https://Health.MO.Gov/emergencies/ert/alertsadvisories/pdf/HAd4-30-10.pdf)).
  - Promote food safety (WHO/FAO).
- **Vaccine:** none.
- **Secondary prevention:** test people with eosinophilia and possible exposure. In endemic areas, check sputum for eggs before treating for TB.
- **Prophylaxis:** none. WHO supports preventive chemotherapy with TCZ or PZQ for food-borne trematodes where they are endemic ([WHO](https://www.who.int/activities/supporting-countries-in-their-foodborne-trematode-infections-control-efforts)).
- **Genetic counselling:** not applicable.

## 14. Other species and natural disease

- **Reservoir hosts.** Dogs, cats, tigers, mongooses, monkeys and wild boar (paratenic) ([FAO](https://www.fao.org/3/cb1207en/cb1207en.pdf)).
- **North America.** *P. kellicotti* infects dogs, cats and wildlife (PMID 19597007; [PMC9801091](https://pmc.ncbi.nlm.nih.gov/articles/PMC9801091/)).
- **Hunting dogs in Japan** fed raw boar meat show higher seropositivity ([J Vet Med Sci](https://www.jstage.jst.go.jp/article/jvms/83/3/83_20-0576/_article/-char/en)).
- **Comparative pathology.** Dogs form subpleural worm cysts with tracks similar to those in humans (PMID 17923779).
- **Zoonotic status.** Zoonotic, food-borne; there is no person-to-person spread.
- **Not applicable:** VBO breeds and gene orthologs.

## 15. Model organisms

| Model | Use | Fidelity and limitations |
|---|---|---|
| Mongolian gerbil, *P. kellicotti* | Egg-producing flukes in pleura and lung cysts from day 39 (PMID 21633042) | High early death rate; not suitable for completing the life cycle |
| Rat, *P. proliferus* | Lung remodelling over time; triclabendazole cleared worms (PMID 42789671) | Different species from the main human pathogen |
| Cotton rat, *P. uterobilateralis* | Triclabendazole 50–75 mg/kg killed all flukes (PMID 3067323) | Old study, African species |
| Rat brain microinjection of ESP | Cerebral injury mechanism (PMID 16325294) | ESP injected, not live infection |
| Human eosinophils / microglia in vitro | Protease–immune interactions (PMIDs 10743354, 18552546, 16272822) | Cell systems only |
| Dog | CT/micro-CT of worm cysts (PMID 17923779) | Natural host |

No genetic models (knockout or transgenic) are relevant.

---

**Gaps.**
- Not verified: HPO IDs for eosinophilia, fever and cough; UBERON and GO IDs; ChEBI ID for triclabendazole; Orphanet and ICD-11 codes.
- Not retrieved: paragonimiasis-specific GBD figures.
- PMIDs 35292126, 39676162 and 16325294 are best-available matches from catalog or search records, not from PubMed pages themselves.
- Lane 2012 and the Infect Immun 2001 paper are cited by PMC link and DOI respectively; I did not confirm their PMIDs.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 40 |
| Resolved | 40 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| References weighed for topical relevance | 40 |
| On topic | 13 |
| Off topic | 0 |

All extracted references resolved successfully.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 8 |
| Resolved | 8 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 0 |
| Terms whose name was checked | 6 |
| Terms named correctly | 6 |
| Terms named as a **different** term | 0 |

Every term resolved, and every label the report gave matched.