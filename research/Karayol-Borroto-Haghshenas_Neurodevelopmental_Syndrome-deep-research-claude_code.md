---
provider: claude_code
model: claude-haiku-5-5, claude-opus-4-8
cached: false
start_time: '2026-12-24T08:33:26.862876'
end_time: '2026-12-24T08:46:45.838592'
duration_seconds: 798.98
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Karayol-Borroto-Haghshenas Neurodevelopmental Syndrome
  mondo_id: MONDO:0975836
  category: Mendelian
  causal_genes: MSL2
  omim_id: OMIM:620985
  synonyms: KBHS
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
  web_search_requests: 2
  num_turns: 21
  total_cost_usd: 2.11327701
  session_id: 666a9393-bd93-4c5e-8432-c2ac5a5c2784
  stop_reason: end_turn
  permission_denials: 4
  denied_tools:
  - Bash
  - Read
  tool_calls: 79
  retrieval_calls: 75
  assistant_text_blocks: 18
citation_count: 18
reference_validation:
  total_references: 9
  verified: 8
  not_found: 1
  unverifiable: 0
  confabulation_rate: 0.111
  quotes_checked: 22
  quotes_valid: 22
  relevance_assessed: 8
  on_topic: 7
  unresolved_references:
  - DOI:10.1038/s41431-024-01576-0
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 32
  verified: 32
  not_found: 0
  obsolete: 0
  unverifiable: 0
  confabulation_rate: 0.0
  labels_checked: 32
  labels_matching: 30
  labels_variant: 2
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Karayol-Borroto-Haghshenas Neurodevelopmental Syndrome
- **MONDO ID:** MONDO:0975836 (if available)
- **Causal gene(s):** MSL2
- **OMIM:** OMIM:620985
- **Synonyms:** KBHS
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Karayol-Borroto-Haghshenas Neurodevelopmental Syndrome** covering all of the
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

I'll research this disease. Let me start by loading the search tools and running initial queries.

Let me retrieve the primary literature. The main defining paper is Karayol et al. 2024 in AJHG. Let me fetch it and the OMIM entry.

Both fetches failed (OMIM 403, escholarship proxy refusal). Let me check the proxy README and try alternate open-access sources.

Many hosts are blocked via the fetch proxy. Let me try the open REST APIs (Europe PMC, NCBI E-utilities) directly with curl, which often work when the browser-style fetch doesn't.

Curl needs approval. Let me use the web-fetch agent on the Europe PMC REST API (open JSON endpoints), which usually passes the proxy.

Good — I have the bibliographic data and abstract key points. Now let me get the full text via alternate routes.

Route 1 returned HTTP 429 with no Retry-After header, so I am not retrying it. Moving to route 2.

Route 2 timed out. A timeout is eligible for one retry, so I am retrying once.

The retry also timed out, so route 2 is out. Moving to route 3.

Route 3 was refused by the proxy. That is a policy rejection, so I am not retrying it. Moving to route 4.

I could not retrieve the full text of PMC11267526. None of the four routes returned article body text, so I have no cohort, clinical, variant, episignature, or functional data to report.

| Route | URL | Result |
|---|---|---|
| 1 | https://www.ncbi.nlm.nih.gov/research/bionlp/RESTful/pmcoa.cgi/BioC_json/PMC11267526/unicode | HTTP 429 Too Many Requests, no Retry-After given. Permanent under the retry rules, so not retried. |
| 2 | https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11267526/fullTextXML | Timed out ("No data for 30s") on two attempts. Retry limit reached. |
| 3 | https://europepmc.org/article/MED/38815585 | "proxy refused the connection." Not retried. |
| 4 | https://europepmc.org/articles/PMC11267526 | "proxy refused the connection." Not retried. |

Earlier, I tried a different Europe PMC XML path (https://www.ebi.ac.uk/europepmc/webservices/rest/PMC/PMC11267526/fullTextXML) and got HTTP 404. Route 2 above is a different path that the coordinator gave me, and it also failed.

The proxy refusals on routes 3 and 4 suggest the network may be blocking those hosts. Route 2 may succeed if the timeouts were transient, but I was not allowed to retry it again.

Other sources are listed in the Europe PMC metadata but I did not fetch them, since they were not in the coordinator's list. The eScholarship copy is https://escholarship.org/uc/item/4qw4q94w (open access). The DOI is https://doi.org/10.1016/j.ajhg.2024.05.001.

The bibliographic data from step 1 stands as reported earlier.

The full text is proving hard to retrieve. Let me retry the NCBI BioC endpoint (the 429 was likely transient) and try the eScholarship HTML version.

Excellent — the BioC endpoint works. Let me get the remaining sections (clinical frequencies for seizures/autism/dysmorphism, MRI, mechanism, episignature performance, MSL complex biology).

Re-reads at offsets 39901, 90000, and 139901 of https://www.ncbi.nlm.nih.gov/research/bionlp/RESTful/pmcoa.cgi/BioC_xml/PMC11267526/unicode returned verbatim text for most of the Results, Table 1 in full, the Discussion through about BioC offset 69,713, and the reference list. Unread verbatim: the rest of Table 2 (after "Autistic"), the Discussion tail (from about offset 69,713), and the acknowledgments, data availability, and declarations. Each read's trailing summary contradicted its own verbatim text on section coverage, so I used only the verbatim passages. Quotes are under 125 characters because the source is non-preapproved. Counts are from the paper's text unless marked as my tally.

**1. Clinical frequencies (text, X/25 or X/n)**
- **Seizures/epilepsy:** 9/25 (36%), "Over a third of the individuals had seizures (9/25, 36%)." No seizure types are classified. The text names "complex epilepsy" (individual 3), "early-onset epilepsy" (individuals 9 and 10), and "epilepsy onset from the first 24 hr after birth" (individual 6). Table 1 positives, by my tally, match 9 individuals.
- **EEG:** 5/22 (23%). Patterns: "hypsarrhythmia, slowing of background rhythms with spike and polyspike wave complexes, and burst suppression patterns."
- **Autism/ASD:** "autistic features (11/21, 52%)."
- **ADHD:** "Attention deficit (9/20, 45%)."
- **Other behavioral/psychiatric:** behavioral abnormality 16/22 (73%). Psychiatric disorders 6/21 (29%). Behavioral list includes "anxiety, depression, echolalia, repetitive movements, OCD, aggressivity, hyperactivity, self-injurious behavior."
- **Sleep:** 7/25 (28%). Three individuals (1, 3, 7) had sleep apnea.
- **Hypotonia:** 18/24 (75%), "either neonatal or permanent."
- **Coordination/gait:** coordination issues 11/19 (58%). Also "dyspraxia, ataxic gait, heel-toe gait, and excessive drooling." Motor delay 21/24 (88%). Individual 13 had spastic diplegic cerebral palsy.
- **Vision:** 9/25 (36%), "strabismus, high myopia, and congenital cataracts."
- **Hearing:** not reported for this cohort. The Discussion says of MRXSBA, "as is hearing loss. These were not seen in our cohort."
- **Connective tissue:** CTD signs 13/25 (52%): "joint subluxations, mild pectus excavatum, translucent skin, epistaxis, and inguinal hernias."
- **Growth:** OFC anomalies 5/18 (28%). "one individual had absolute macrocephaly (OFC > 2 SD), three had absolute microcephaly (<−2 SD)." Short stature is not discussed.
- **Brain MRI:** 9/21 (43%). Findings listed: "delayed myelination, white matter loss, small corpus callosum, enlarged extracerebral spaces, dilated ventricles," plus hydrocephalus, periventricular nodular heterotopia, cavum septum pellucidum, polymicrogyria, and schizencephaly. No per-finding counts are given.
- **Other systems:** GI 6/24 (25%), genitourinary 3/24 (13%), renal 2/24 (8%), cardiac 2/24 (8%). Perinatal complications 11/25 (44%). Breathing assistance 1/25 (individual 6).

**2. Dysmorphic facial features**
- Overall: 19/25 (76%) "had dysmorphic features (see Table S3)."
- Listed features: "deep-set eyes, abnormal calvaria, toe anomalies, strabismus, downslanted palpebral fissures, large ear/earlobe, low-set/posteriorly rotated ears, short/upturned/flat nose, retrognathia, dermal translucency, narrow/tall forehead, abnormal philtrum, and thin vermillion."
- Only one feature has a frequency: deep-set eyes 11/24 (46%).
- Figure legends and text add: prognathism, high forehead, mild telecanthus, micrognathia (text says individual 20; the photo legend says 21), mild malar hypoplasia, and mild metopic ridge.

**3. OFC**
- Table 1 footnote: "OFC, occipital frontal circumference." The text uses the same expansion.

**4. Mechanism and genotype-phenotype**
- Key Discussion sentence: "De novo truncating variants of MSL2 lead to lower levels of intact MSL2 in the nucleus; thus, loss of functional MSL2 levels may be linked to haploinsufficiency."
- Supporting: "The manifestation of pathological nonsense variants in the MSL1 interaction domain also supports MSL2 haploinsufficiency."
- Dominant-negative: not claimed. The closest statement is "truncated MSL2 retaining the MSL1 interaction domain may lead to malfunctional MSL complex."
- Gain of function: not discussed.
- Missense: "missense MSL2 variant p.Met317Val is expected to be dysfunctional." The authors also flag a possible alternative cause, "a de novo COL4A1 variant in this individual."
- gnomAD: "suggests that human neurodevelopment is likely intolerant to losing one allele of MSL2." pLI 1, LOEUF 0.17.
- Genotype-phenotype: "Both missense variants were associated with MRI abnormalities and multi-systemic involvement." The start-loss variant "restricted to neurodevelopmental and behavioral problems, dysmorphisms including CTD signs, sleep issues, and visual anomalies." The NMD-predicted variants "led to a more severe phenotype as the individuals presented with early-onset epilepsy."
- Domains: "a RING domain which is both responsible for ubiquitin ligase activity" and "a CXC domain capable of DNA targeting." The RING zinc-binding site sits within the MSL1-interacting region. Missense variants do not cluster in CXC or RING, but p.Arg15Leu lies in the MSL1-interacting region.
- Discrepancy: the Results list the MSL1-interacting group as individuals 1, 2, 9, 10. The Discussion says "individuals 1, 2, 8, 9." The Table 2 vision row also reads "(25% vs. 40%)" as "more common in this subgroup," which contradicts those numbers.

**5. MSL complex biology**
- Composition: "The mammalian MSL complex is formed by the homodimerization of the heterotetramer sub-complex consisting of MSL1, MSL2, MSL3, and MOF."
- Roles: "MSL2 confers DNA binding, whereas MSL1 provides the dimerization interface required for complex integrity." "MOF is the acetyltransferase and MSL3 is required to stimulate MOF's catalytic activity."
- H4K16ac: "MOF predominantly acetylates histone H4 lysine 16 (H4K16)."
- NSL: "as a member of the NSL complex, MOF has the capacity to acetylate multiple H4 tail residues." The text does not discuss NSL further.
- Dosage compensation: "our recent work showed that MSL2 ensures bi-allelic expression of dosage-sensitive developmental genes."
- H2BK34ub: not discussed in the body. Only a reference title is in the text: "is an E3 ubiquitin ligase for H2B K34."

**6. Episignature**
- Six blood samples. 239 probes. SVM classifier with MVP score.
- Specificity: "With the exception of 2 samples, all testing samples received MVP scores close to 0." Sensitivity is not given as a number.
- Validation: "No additional samples with MSL2 variants were available for DNA methylation analysis at the time of the study."
- VUS: "this test may be useful in resolving ambiguous cases, including those with VUSs." Not tested.
- Heterogeneity: "a more robust methylation pattern was observed in case 18 relative to the rest of the cohort."
- DMRs: 8 DMRs, and no enriched GO terms at adjusted p < 0.01.

**7. Functional and differentiation results**
- iPSCs from individual 16 (p.Ser232Thrfs*10), individual 6 (p.Ile260*), and individual 3 (p.Met317Val).
- MSL2: "Full-length MSL2 was detectable in all iPSC lines, including those with truncating variants." "there is an appreciable decrease in the overall levels of MSL2 in ST and IX iPSCs relative to controls."
- H4K16ac: "global levels of H4K16ac ... were not altered in any of the patient-derived iPSCs compared to the control." MOF levels were unchanged.
- Discussion: "a distinct epigenetic mechanism underlying the MSL2-related disorder compared to the MRXSBA."
- Germ layers: "All clones from patient-derived iPSCs successfully differentiated into the three germ layers." Markers: PAX6/NES (ectoderm), TBXT/CXCR4 (mesoderm), SOX17/FOXA2 (endoderm).
- Target genes (ZNF185, BEX2, TSIX, BSCL2, GNG3): "We observed significant downregulation in the expression of these target genes." "suggesting that both copies of intact MSL2 are necessary for the expression of these genes in humans."
- Truncating variants showed "more significant downregulation" after differentiation. Discussion: "These target genes were affected more in the truncating variants lacking the CXC domain."
- MOF/MSL3: "variants in MSL2 do not have a bulk effect on the enzymatic activity of MOF, whereas MSL3 variants strongly attenuate its ability to catalyze global H4K16ac."
- HDACi in MSL3 fibroblasts: "led to a remarkable reversal of gene expression defects." "It is unclear whether a similar approach would be suitable for the MSL2-related disorder."

**8. Inheritance, penetrance, expressivity, sex**
- "All variants in our cohort were de novo, with the exception of p.Glu229Glyfs∗4 (individual 14), inherited from the mother, who had ID, as did her other two children, and p.Met1? (individual 1), whose inheritance was unknown."
- Table 1 lists individual 8 as "het," which the text does not reconcile.
- Penetrance: not addressed. Expressivity: "these individuals did not have identical phenotypes."
- Sex differences, hedged as "tendencies": "The vast majority of males presented with dysmorphisms, while only around half of the females did (88% vs. 56%)." "CTD signs were twice as common in males (63% vs. 33%)." Females had more "motor delay (100% vs. 81%)" and "coordination issues (100% vs. 38%)." Authors warn the sex comparison may not generalize.

**9. Chromosomal location and HGNC ID**
- Neither is stated. MIM 614802 appears in the introduction.
- The complex variant is written against "GenBank: NC_000003.12." That accession is a chromosome 3 reference, which I am inferring from the accession. The text does not say so.

**10. Management, treatment, counseling, prognosis**
- The only management statement: "individuals with pathogenic or potentially pathogenic variants in MSL2 may require thorough medical monitoring in regard to autistic features and psychiatric conditions."
- Treatment is discussed only for MSL3 (HDACi), and the authors note it may not transfer to MSL2.
- No counseling or prognosis statements in the text I read.

**Gaps and caveats**
- Table 2 rows after "Autistic features" are unread verbatim. The Discussion tail from about offset 69,713 is unread. Acknowledgments, data availability, and declarations are unread.
- The summaries claimed items the verbatim text does not support, including a Discussion excerpt and percentages I could not match to verbatim text. I excluded them.
- The Results list 21 different MSL2 variants: "A total of 21 different MSL2 variants were identified among our 25 individuals." The text also gives "12 different frameshift variants and 5 nonsense variants in 17 individuals."

Final URL read: https://www.ncbi.nlm.nih.gov/research/bionlp/RESTful/pmcoa.cgi/BioC_xml/PMC11267526/unicode (offsets 39901, 90000, 139901).

I now have rich primary-source data. Let me gather supporting papers and look up the ontology identifiers (which I must retrieve, not recall).

Let me retrieve the remaining gene identifiers (HGNC ID, chromosomal location) via open gene APIs.

One more quick lookup for the Ensembl/HGNC IDs via Ensembl REST (usually proxy-friendly).

I have enough well-sourced material to write the report. A few resources were inaccessible (OMIM full text returned 403; genenames.org/Ensembl/mygene refused via proxy), which I note where relevant. Writing the report now.

---

# Research Report: Karayol-Borroto-Haghshenas Neurodevelopmental Syndrome (KBHS / MANDS)

**Interpretation note:** This report covers the neurodevelopmental syndrome caused by heterozygous variants in **MSL2** (*MSL complex subunit 2*), catalogued as **MONDO:0975836** (Karayol-Borroto-Haghshenas neurodevelopmental syndrome) and **OMIM 620985**. The causal gene is **MSL2** (NCBI Gene 55167; gene MIM 614802; cytogenetic location **3q22.3**), confirmed via the NCBI Gene record (esummary, NCBI Gene ID 55167), which also lists "KBHS" among the gene's aliases. The disorder was delineated and named in the defining 2024 study by Karayol, Borroto, Haghshenas et al. (PMID 38815585), who proposed the alternative name **MSL2-associated neurodevelopmental syndrome (MANDS)**. The identifiers above, not the name, anchor this report.

**Evidence base and retrieval caveats.** The findings rest primarily on three retrievable human-genetics papers: the defining cohort of 25 individuals (Karayol et al. 2024, *Am J Hum Genet* 111:1330–1351, PMID 38815585, PMC11267526, full text retrieved via NCBI BioC); a three-patient series of protein-truncating variants (Lu et al. 2024, *Eur J Hum Genet* 32:879–883, PMID 38702431 — abstract/metadata only retrieved, BioC full text blocked by HTTP 429); and the first prenatal case (Zgheib et al. 2026, *Clin Genet* 109:581–585, PMID 40954079, PMC12881215, full text retrieved). OMIM 620985 and 614802 could not be read directly (HTTP 403); their gene/phenotype relationship and the syndrome name are nonetheless corroborated by the papers and the MONDO/NCBI records. This is an **aggregated, published-cohort** knowledge base, not individual EHR data. The disorder is **ultra-rare** and newly described (2024), so many template fields (incidence/prevalence numbers, survival statistics, formal QoL instruments, animal models, clinical trials) have **no published data**; these are flagged throughout.

---

## 1. Disease Information

**Overview.** KBHS/MANDS is an autosomal dominant Mendelian neurodevelopmental syndrome caused by heterozygous (predominantly *de novo*) variants in *MSL2*, which encodes a subunit of the chromatin-modifying MSL (male-specific lethal) complex. It is characterized by global developmental delay and intellectual disability in essentially all patients, with motor/coordination problems, hypotonia, speech delay, a substantial burden of behavioral and psychiatric features (including autism spectrum disorder), seizures in about a third, variable dysmorphism and connective-tissue signs, and a distinct, reproducible blood DNA-methylation "episignature" (Karayol et al. 2024, PMID 38815585). The abstract states the authors "identify a cohort of 25 individuals with heterozygous de novo variants in MSL complex member MSL2" (PMID 38815585).

**Key identifiers.**
- **MONDO:** MONDO:0975836 (Karayol-Borroto-Haghshenas neurodevelopmental syndrome) — verified via EBI OLS4.
- **OMIM (phenotype):** 620985 (KARAYOL-BORROTO-HAGHSHENAS NEURODEVELOPMENTAL SYNDROME; KBHS) — title confirmed via OMIM listing metadata; full entry not directly readable (403).
- **OMIM (gene):** 614802 (MSL COMPLEX SUBUNIT 2; MSL2) — cited in Karayol et al. 2024 and NCBI Gene record.
- **NCBI Gene:** 55167.
- **ICD-10 / ICD-11 / MeSH:** No specific code for this syndrome was retrieved; as an ultra-rare 2024 entity it is not expected to have a dedicated ICD/MeSH term (closest generic groupings would be ICD-10 Q87/F79/F84 families — not verified for this entity).
- **Orphanet:** No specific Orphanet number was retrieved.
- **HGNC ID:** Not retrieved (genenames.org, Ensembl REST, and mygene.info all refused via the proxy); the HGNC-approved symbol is MSL2 and name "MSL complex subunit 2" (NCBI Gene record).

**Synonyms / alternative names.**
- KBHS (OMIM symbol).
- MSL2-associated neurodevelopmental syndrome (**MANDS**) — proposed by the authors: "We tentatively suggest a name for this phenotype: the MSL2-associated neurodevelopmental syndrome (MANDS)" (PMID 38815585).
- Gene-level aliases (not disease synonyms): MSL2L1, RNF184, MSL-2 (NCBI Gene 55167).

**Data provenance:** Aggregated disease-level/published-cohort resources (exome cohorts, GeneMatcher-style collaboration, ClinVar, episignature reference databases), not primary EHR.

---

## 2. Etiology

**Primary cause (genetic).** The disorder is caused by heterozygous, mostly *de novo*, variants in *MSL2* (PMID 38815585). In the defining cohort, "All variants in our cohort were de novo, with the exception of p.Glu229Glyfs∗4 (individual 14), inherited from the [affected] mother... and p.Met1? (individual 1), whose inheritance was unknown" (PMID 38815585). No environmental, infectious, or multifactorial cause is implicated — this is a monogenic dominant disorder.

**Genetic risk factors.**
- The pathogenic/likely-pathogenic *MSL2* variant itself is the causal factor (see §4).
- *MSL2* is highly intolerant to loss of function: the paper reports gnomAD constraint consistent with haploinsufficiency — "pLI 1, LOEUF 0.17" — and concludes "human neurodevelopment is likely intolerant to losing one allele of MSL2" (PMID 38815585).
- **Modifier / confounding loci:** In one individual a co-occurring *de novo COL4A1* variant was flagged as a possible alternative/additional contributor to MRI findings (PMID 38815585). In the prenatal case, the *MSL2* variant co-occurred with a paternally inherited **15q13.2–q13.3 microduplication (~1.97 Mb, including CHRNA7 and OTUD7A)**, "associated with neurodevelopmental disorders of incomplete penetrance and variable expressivity" (Zgheib et al. 2026, PMID 40954079) — a possible modifier of expressivity.

**Environmental risk factors / protective factors / gene–environment interactions.** None reported. As a *de novo* dominant disorder, advanced parental age is a general (non-specific) correlate of *de novo* mutation rate but was not specifically analyzed here. No protective alleles, dietary, lifestyle, or occupational factors have been described (no data).

---

## 3. Phenotypes

All frequencies below are from the Karayol et al. 2024 cohort of 25 individuals (16 male, 9 female; age range 4 months–37 years) unless noted (PMID 38815585). Denominators vary because not every feature was assessed in every individual. Phenotype type and suggested HPO terms are given per feature. Age of onset is congenital/early-childhood (neonatal hypotonia, infantile developmental delay); severity and progression are discussed in §8.

**Core neurodevelopmental (near-universal):**
- **Intellectual disability / developmental delay — 25/25 (100%).** Clinical sign/cognitive. HP:0001249 (Intellectual disability); HP:0001263 (Global developmental delay).
- **Motor delay — 21/24 (88%).** HP:0001263 / motor domain.
- **Speech / language delay — 18/23 (78%).** HP:0000750 (Delayed speech and language development).
- **Hypotonia — 18/24 (75%)**, "either neonatal or permanent" (PMID 38815585). HP:0001252 (Hypotonia); generalized form HP:0001290 (Generalized hypotonia).
- **Coordination issues — 11/19 (58%)**; also described: "dyspraxia, ataxic gait, heel-toe gait, and excessive drooling"; one individual had spastic diplegic cerebral palsy (PMID 38815585). HP:0002311 (Incoordination).

**Behavioral / psychiatric (high burden):**
- **Behavioral abnormality — 16/22 (73%)**: list includes "anxiety, depression, echolalia, repetitive movements, OCD, aggressivity, hyperactivity, self-injurious behavior" (PMID 38815585).
- **Autistic features / ASD — 11/21 (52%).** HP:0000729 (Autistic behavior).
- **Attention deficit — 9/20 (45%).** HP:0007018 (Attention deficit hyperactivity disorder).
- **Psychiatric disorders — 6/21 (29%).**
- **Sleep disturbance — 7/25 (28%)** (three with sleep apnea). HP:0002360 (Sleep disturbance).

**Seizures / EEG:**
- **Seizures/epilepsy — 9/25 (36%)**: "Over a third of the individuals had seizures (9/25, 36%)" (PMID 38815585). Descriptions include "complex epilepsy," "early-onset epilepsy," and onset "from the first 24 hr after birth." HP:0001250 (Seizure).
- **Abnormal EEG — 5/22 (23%)**: "hypsarrhythmia, slowing of background rhythms with spike and polyspike wave complexes, and burst suppression patterns" (PMID 38815585).

**Dysmorphism (physical manifestations):**
- **Dysmorphic features overall — 19/25 (76%).**
- **Deep-set eyes — 11/24 (46%)** (HP:0000490, Deeply set eye) — the only facial feature with a stated frequency.
- Other listed features (frequencies not individually given): "abnormal calvaria, toe anomalies, strabismus, downslanted palpebral fissures, large ear/earlobe, low-set/posteriorly rotated ears, short/upturned/flat nose, retrognathia, dermal translucency, narrow/tall forehead, abnormal philtrum, and thin vermillion"; figures add prognathism, high forehead, mild telecanthus, micrognathia, malar hypoplasia, metopic ridge (PMID 38815585). Relevant HPO: HP:0000486 (Strabismus).

**Growth / head size:**
- **OFC (occipital-frontal circumference) anomalies — 5/18 (28%)**: "one individual had absolute macrocephaly (OFC > 2 SD), three had absolute microcephaly (<−2 SD)" (PMID 38815585). HP:0000252 (Microcephaly).

**Eyes / vision:**
- **Vision problems — 9/25 (36%)**: "strabismus, high myopia, and congenital cataracts" (PMID 38815585).

**Connective tissue:**
- **Connective-tissue signs — 13/25 (52%)**: "joint subluxations, mild pectus excavatum, translucent skin, epistaxis, and inguinal hernias" (PMID 38815585). Relevant HPO: HP:0001382 (Joint hypermobility).

**Brain MRI (see §7):**
- **Abnormal — 9/21 (43%)**: "delayed myelination, white matter loss, small corpus callosum, enlarged extracerebral spaces, dilated ventricles," plus hydrocephalus, periventricular nodular heterotopia, cavum septum pellucidum, polymicrogyria, schizencephaly (PMID 38815585). Relevant HPO: HP:0001273 (Abnormal corpus callosum morphology); HP:0002119 (Ventriculomegaly). **Ventriculomegaly** was the presenting prenatal feature in Zgheib et al. 2026 (PMID 40954079), who note "ventriculomegaly has so far only been associated with MSL2 variants."

**Other systems / perinatal:**
- Perinatal complications 11/25 (44%); gastrointestinal 6/24 (25%); feeding difficulties 8/22 (~36%, HP:0011968 Feeding difficulties); genitourinary 3/24 (13%); renal 2/24 (8%); cardiac 2/24 (8%); one neonate required breathing assistance (PMID 38815585).
- **Hearing loss was explicitly NOT seen** in this cohort (contrasted with the related MSL3/MRXSBA disorder): "as is hearing loss. These were not seen in our cohort" (PMID 38815585).

**Quality-of-life impact.** No formal QoL instrument (EQ-5D, SF-36, PROMIS) data exist for this syndrome. Functional impact is inferred from universal intellectual disability, motor/coordination impairment, communication deficits, behavioral/psychiatric burden, and (in a subset) epilepsy — collectively implying substantial lifelong dependency and support needs. Data not available at the per-phenotype QoL level.

---

## 4. Genetic / Molecular Information

**Causal gene.** *MSL2* (MSL complex subunit 2), NCBI Gene 55167, gene MIM 614802, cytogenetic location **3q22.3** (NCBI Gene esummary), 4 exons, reverse strand on NC_000003.12. Protein: E3 ubiquitin-protein ligase MSL2 (aliases MSL2L1, RNF184). HGNC numeric ID not retrievable via the available APIs.

**Variant spectrum (Karayol et al. 2024, PMID 38815585).** "A total of 21 different MSL2 variants were identified among our 25 individuals," comprising "12 different frameshift variants and 5 nonsense variants in 17 individuals," plus 2 missense, 1 start-loss, and 1 complex variant. By variant class across the 25 individuals: predominantly **truncating (frameshift + nonsense)**, i.e. protein-truncating variants (PTVs) dominate.

Representative verified HGVS variants (cDNA / protein) from the cohort (PMID 38815585):
- Start-loss: c.1A>G p.Met1? (individual 1).
- Missense: c.44G>T p.Arg15Leu (ind. 2); c.949A>G p.Met317Val (ind. 3).
- Nonsense: c.511C>T p.Gln171*; c.534dupT p.Glu179*; c.778delA p.Ile260*; c.1057C>T p.Gln353*; c.1231_1232del p.His412*.
- Frameshift (selected): c.105dup p.Pro36Alafs*36; c.112_115dup p.Arg39Leufs*34; c.396_399delGCTT p.Leu133Metfs*22; c.521dupT p.Leu174Phefs*6; c.659dup p.Cys221Metfs*2; c.684_685del p.Glu229Glyfs*4 (maternally inherited, ind. 14); **c.694_697delTCTG p.Ser232Thrfs*10 (recurrent — 4 individuals, ind. 15–18)**; c.707_708insTGCC p.Pro237Alafs*5; c.767delT p.Phe256Serfs*5; **c.796_797delCT p.Leu266Valfs*5 (recurrent — 2 individuals)**; c.823del p.Arg275Alafs*3; c.1102delG p.Ala368Hisfs*5.

**Recurrent/hotspot variants:** c.694_697delTCTG (p.Ser232Thrfs*10) in 4 unrelated individuals and c.796_797delCT (p.Leu266Valfs*5) in 2 — the principal recurrent alleles.

**Additional PTVs (Lu et al. 2024, PMID 38702431).** This brief communication reported **three novel protein-truncating variants** and noted that, at the time, "There are 15 PTVs (13 de novo) reported" in MSL2 from large genomic studies (12 cases) and ClinVar (3 cases), supporting *MSL2* as a syndromic NDD gene. Specific HGVS and per-patient frequencies from its full text were not retrievable (BioC 429); the metadata and abstract are the source.

**Prenatal splice variant (Zgheib et al. 2026, PMID 40954079).** A *de novo* canonical splice-donor variant **c.142+1G>T (NM_018133)**; RNA analysis of amniotic-fluid cells showed intron-1 retention — "r.142_143ins[u;142+2_142+88], p.(Gly48Valfs*53)" — producing a frameshift/premature stop. Classified **likely pathogenic (ACMG class 4; PVS1_strong, PS2_moderate, PM2)**; absent from gnomAD v4.1, HGMD, LOVD, ClinVar.

**Variant classification.** Across sources, variants are classified pathogenic/likely pathogenic by ACMG/AMP criteria (truncating variants in a LoF-constrained gene; *de novo* occurrence). Missense variants required additional support (e.g., p.Met317Val "is expected to be dysfunctional," PMID 38815585).

**Allele frequency.** Causal variants are private/absent from population databases; gene-level constraint is extreme (**pLI 1, LOEUF 0.17**), indicating strong selection against LoF (PMID 38815585).

**Somatic vs germline.** All germline; mostly *de novo*, with one confirmed maternal transmission from an affected mother (PMID 38815585). No somatic/cancer role described.

**Functional consequence / mechanism.** **Loss of function / haploinsufficiency.** "De novo truncating variants of MSL2 lead to lower levels of intact MSL2 in the nucleus; thus, loss of functional MSL2 levels may be linked to haploinsufficiency" (PMID 38815585). A partial dominant-negative contribution is raised but not asserted: "truncated MSL2 retaining the MSL1 interaction domain may lead to malfunctional MSL complex." No gain of function. Protein domains: MSL2 has "a RING domain which is both responsible for ubiquitin ligase activity" and "a CXC domain capable of DNA targeting"; missense variants did not cluster in CXC/RING, though p.Arg15Leu lies in the MSL1-interacting region (PMID 38815585).

**Modifier genes.** No established modifier genes; see §2 for a co-occurring *COL4A1* variant and a 15q13 microduplication as potential case-specific modifiers.

**Epigenetic information.** This disorder is itself defined by an **episignature** — a disease-specific genome-wide blood DNA-methylation pattern (see §6/§10). Based on 6 affected individuals vs 54 controls, "resulting in 239 probes forming the MSL2-related disorder episignature," plus 8 differentially methylated regions (DMRs) with no GO enrichment at adjusted p<0.01 (PMID 38815585).

**Chromosomal abnormalities.** The syndrome is caused by intragenic *MSL2* variants, not large rearrangements. The single reported large CNV co-occurring with an *MSL2* variant is the paternally inherited 15q13.2–q13.3 microduplication in the prenatal case (PMID 40954079).

Suggested gene/function ontology anchors: HGNC symbol MSL2 (numeric ID not retrieved); GO:0061630 (ubiquitin protein ligase activity); GO:0016567 (protein ubiquitination).

---

## 5. Environmental Information

No environmental, lifestyle, or infectious factors are implicated. KBHS/MANDS is a monogenic dominant disorder driven by *de novo*/inherited *MSL2* variants (PMID 38815585). Environmental factors: not applicable / no data. Infectious agents: not applicable.

---

## 6. Mechanism / Pathophysiology

**Ordered causal chain (initiating lesion → clinical manifestation):**

1. A heterozygous *MSL2* variant arises (usually *de novo*; truncating in most cases, or dysfunctional missense/start-loss) → **leads to** reduced levels of intact/functional nuclear MSL2 protein. *Demonstrated* in patient iPSCs: "there is an appreciable decrease in the overall levels of MSL2" in truncating-variant lines (PMID 38815585).
2. Reduced functional MSL2 → **results in** impaired MSL2-dependent functions within the MSL complex (MSL1–MSL2–MSL3–MOF/KAT8), where "MSL2 confers DNA binding" and the complex targets chromatin (PMID 38815585). MSL2 also has intrinsic RING-domain E3 ubiquitin-ligase activity (associated with H2B ubiquitination per the NCBI Gene record and MSL2 literature).
3. Critically, this does **not** proceed through a global loss of histone H4K16 acetylation: "global levels of H4K16ac... were not altered in any of the patient-derived iPSCs compared to the control," and MOF levels were unchanged (PMID 38815585). This distinguishes the MSL2 disorder mechanistically from MOF- and MSL3-related disorders, where H4K16ac is globally reduced — "variants in MSL2 do not have a bulk effect on the enzymatic activity of MOF, whereas MSL3 variants strongly attenuate its ability to catalyze global H4K16ac" (PMID 38815585).
4. Instead, reduced MSL2 → **leads to** loss of biallelic expression of dosage-sensitive developmental genes. The authors' prior work "showed that MSL2 ensures bi-allelic expression of dosage-sensitive developmental genes" (PMID 38815585).
5. → **results in** dysregulation (chiefly downregulation) of specific MSL2 target genes. In patient iPSCs and upon trilineage differentiation, target genes **ZNF185, BEX2, TSIX, BSCL2, GNG3** showed "significant downregulation," "suggesting that both copies of intact MSL2 are necessary for the expression of these genes in humans"; the effect was stronger for truncating variants lacking the CXC domain (PMID 38815585).
6. → **leads to** a reproducible, locus-specific blood DNA-methylation **episignature** (239 probes) — a downstream molecular readout of the altered chromatin state (PMID 38815585).
7. Altered developmental gene-expression programs during neurodevelopment → (*inferred* causal link) **result in** the clinical phenotype: impaired brain development/structure (MRI anomalies, ventriculomegaly), intellectual disability, motor/coordination deficits, epilepsy, behavioral/autistic features, dysmorphism, and connective-tissue signs (PMID 38815585). The step from gene dysregulation to each specific clinical feature is inferred, not individually demonstrated.

**Branch point:** Genotype influences severity — NMD-predicted truncating variants were associated with a "more severe phenotype... early-onset epilepsy"; missense variants were "associated with MRI abnormalities and multi-systemic involvement"; the start-loss allele produced a phenotype "restricted to neurodevelopmental and behavioral problems, dysmorphisms including CTD signs, sleep issues, and visual anomalies" (PMID 38815585).

**Molecular pathways / cellular processes.** Chromatin modification and transcriptional regulation (histone acetylation complex activity, histone ubiquitination), epigenetic maintenance of biallelic developmental-gene expression. No canonical signaling cascade (Wnt/MAPK/mTOR) implicated. GO anchors: GO:0000123 (histone acetyltransferase complex); GO:0016567 (protein ubiquitination); GO:0061630 (ubiquitin protein ligase activity); GO:0006357 (regulation of transcription by RNA polymerase II); GO:0046972 (histone H4K16 acetyltransferase activity — relevant to the complex though MSL2 itself does not globally alter H4K16ac).

**Protein dysfunction.** Truncation → reduced intact MSL2 / loss of C-terminal domains (including CXC DNA-targeting domain) → impaired complex DNA targeting; haploinsufficiency is the primary mechanism (PMID 38815585).

**Metabolic / immune / tissue-damage mechanisms; metabolomics/proteomics/lipidomics.** Not applicable / no data — this is a chromatin/transcriptional disorder, not a metabolic or immune one. No proteomic, metabolomic, or lipidomic profiling reported.

**Molecular profiling.** Transcriptomics: targeted/RNA-expression analysis of MSL2 target genes in iPSCs and germ-layer derivatives (above). Epigenomics: EPIC-array methylation episignature (239 probes; 8 DMRs). **Functional genomics / advanced tech:** patient-derived iPSCs from 3 cohort members (ind. 16 p.Ser232Thrfs*10; ind. 6 p.Ile260*; ind. 3 p.Met317Val), with trilineage differentiation (ectoderm PAX6/NES, mesoderm TBXT/CXCR4, endoderm SOX17/FOXA2) (PMID 38815585). No single-cell or spatial transcriptomics, no CRISPR/RNAi screens reported for this disorder.

**Cell types involved (suggested):** CL:0002248 (pluripotent stem cell) — the experimental model; CL:0000540 (neuron) — inferred target cell type for the neurodevelopmental phenotype (not directly profiled).

---

## 7. Anatomical Structures Affected

**Organ level.** Primary organ: **brain / central nervous system** (UBERON:0000955, brain) — the dominant site, given universal developmental delay/ID, epilepsy, and structural MRI anomalies. Body system: **nervous system** (central). Secondary/associated involvement (minority): eyes (vision anomalies), connective tissue/skin and musculoskeletal (joint subluxations, pectus, translucent skin, hernias), gastrointestinal, genitourinary/renal, and cardiac (each in small subsets) (PMID 38815585).

**Specific CNS structures (from MRI, PMID 38815585; PMID 40954079):**
- Corpus callosum — small/thin corpus callosum (UBERON:0002336, corpus callosum; HP:0001273).
- Ventricular system — dilated ventricles / ventriculomegaly / hydrocephalus (HP:0002119); ventriculomegaly is the reported prenatal presenting sign (PMID 40954079).
- White matter — delayed myelination, white matter loss.
- Cerebral cortex / neuronal migration — polymicrogyria, periventricular nodular heterotopia, schizencephaly (UBERON:0000956, cerebral cortex).
- Extracerebral spaces — enlarged; cavum septum pellucidum.

**Tissue / cell level.** Affected tissue: nervous tissue (neurons, developing neuroepithelium — inferred). The disorder acts at the level of chromatin in developing cells; patient iPSCs and all three germ-layer lineages show MSL2 target-gene dysregulation, indicating a broadly acting developmental-gene regulator rather than a single terminal cell type (PMID 38815585). CL:0000540 (neuron); CL:0002248 (pluripotent stem cell, experimental).

**Subcellular level.** **Nucleus / chromatin** — MSL2 localizes to the nucleus and chromatin and acts within the nuclear MSL complex; the NCBI Gene record places the protein "in the chromosome and nucleus... part of the MSL complex... active in chromatin" (NCBI Gene 55167). GO cellular-component anchor: GO:0000123 (histone acetyltransferase complex).

**Lateralization.** CNS involvement is generally bilateral (e.g., bilateral ventriculomegaly, PMID 40954079; bilateral/generalized developmental features). Some structural anomalies (e.g., schizencephaly) may be focal/asymmetric in individuals, but the disorder is not characterized by consistent lateralization.

---

## 8. Temporal Development

**Onset.** Congenital/early — neonatal hypotonia and perinatal complications (11/25, 44%), with developmental delay evident in infancy/early childhood; epilepsy can begin in the neonatal period ("epilepsy onset from the first 24 hr after birth," PMID 38815585). Prenatal onset of structural CNS change is documented (ventriculomegaly detected at 26 weeks' gestation, PMID 40954079). Onset pattern: chronic/insidious developmental.

**Progression.** The phenotype is a **static/non-degenerative neurodevelopmental disorder** rather than a progressive neurodegeneration (no evidence of regression reported). Cohort ages span 4 months to 37 years, indicating survival into adulthood (PMID 38815585). Individual features may be stable (e.g., prenatal ventriculomegaly "stable over time," PMID 40954079) or evolving in childhood (acquisition of behavioral/psychiatric features). Disease duration: lifelong/chronic.

**Severity / expressivity.** **Variable** — "these individuals did not have identical phenotypes" (PMID 38815585). Genotype correlates with severity: NMD-predicted truncating variants → more severe (early-onset epilepsy); missense → MRI abnormalities + multisystem involvement; start-loss → milder, restricted phenotype (PMID 38815585).

**Patterns / critical periods.** No remission patterns described (not an episodic disease, apart from the epilepsy subset). The mechanistically implied critical window is **embryonic/fetal neurodevelopment**, when biallelic expression of dosage-sensitive developmental genes is required — consistent with prenatal structural findings (PMID 38815585; PMID 40954079). No intervention-window data.

---

## 9. Inheritance and Population

**Epidemiology.** No prevalence or incidence estimates have been published. The entity is **ultra-rare**: fewer than ~30 patients described in the two 2024 reports combined — Zgheib et al. note "Two reports published in 2024 described a total of 28 patients" (PMID 40954079) — plus the single prenatal case. Prevalence/incidence per 100,000: **no data**.

**Inheritance.** **Autosomal dominant**, overwhelmingly *de novo*. One instance of maternal transmission from an affected mother (with two further affected children) demonstrates dominant inheritance with transmission (PMID 38815585). 3q22.3 is autosomal.

**Penetrance / expressivity.** Penetrance appears high (the transmitting mother and her children were all affected), but formal penetrance estimates are not reported. Expressivity is **variable** (PMID 38815585).

**Genetic anticipation / mosaicism / founder effects / consanguinity / carrier frequency.** Not a repeat-expansion disorder — no anticipation. No germline mosaicism, founder effect, consanguinity role, or carrier-frequency data reported (carrier concept largely inapplicable for a dominant, mostly *de novo* disorder). Causal alleles are absent from gnomAD (private variants).

**Population demographics.** No ethnic/geographic predilection established (patients ascertained across multiple countries via international collaboration). Sex ratio in the cohort was 16M:9F (PMID 38815585); the authors reported tentative, non-generalizable sex "tendencies" — e.g., dysmorphism "88% vs. 56%" (M vs F) and connective-tissue signs "twice as common in males (63% vs. 33%)," while females had more motor delay/coordination issues — explicitly cautioning the comparison "may not generalize" (PMID 38815585). Age distribution of described patients: 4 months–37 years.

---

## 10. Diagnostics

**Genetic testing is the diagnostic cornerstone.** Diagnosis is established by identifying a pathogenic/likely-pathogenic heterozygous *MSL2* variant.
- **Exome sequencing (WES)** was the discovery and diagnostic modality in essentially all reported cases (trio ES to establish *de novo* status) (PMID 38815585; PMID 38702431).
- **Genome sequencing (WGS)** is suitable, especially for splice/non-coding or structural variants.
- **Prenatal trio clinical exome** diagnosed the fetal case, with **RNA studies on amniotic-fluid cells** confirming the splice effect (PMID 40954079).
- **RNA/transcript analysis** is useful to resolve splice variants (as in c.142+1G>T → intron-1 retention, PMID 40954079).
- Single-gene testing / NDD gene panels including *MSL2*, and chromosomal microarray (to detect/contextualize CNVs such as the co-occurring 15q13 duplication) are applicable.
- Mitochondrial/karyotype/FISH/repeat-expansion testing: not relevant to this gene.

**Episignature (a distinctive, retrievable diagnostic tool).** A **blood DNA-methylation episignature** (EPIC array; 239 probes; SVM classifier producing a "methylation variant pathogenicity (MVP) score" from 0 to 1) discriminates affected individuals from controls and "may be useful in resolving ambiguous cases, including those with VUSs" (PMID 38815585). Validation is early-stage: it was derived from 6 cases vs 54 EpiSign-database controls, with controls scoring near 0 ("With the exception of 2 samples, all testing samples received MVP scores close to 0"), and "No additional samples with MSL2 variants were available for DNA methylation analysis at the time of the study" (PMID 38815585). Episignature strength varied between patients.

**Biomarkers / labs / other clinical tests.** No specific blood/urine biochemical biomarker exists; the methylation episignature is the only molecular biomarker. **EEG** is indicated in patients with seizures (abnormal in 5/22; patterns include hypsarrhythmia and burst-suppression). **Brain MRI** detects structural anomalies in ~43% (see §7). No characteristic biopsy/histopathology (not a tissue-pathology disorder).

**Clinical criteria / differential diagnosis.** No consensus clinical diagnostic criteria (too new). Key differentials are other chromatin/MSL-complex disorders and overlapping NDDs: **MOF/KAT8-related and MSL3-related (MRXSBA, Basilicata-Akhtar) syndromes** — distinguished because MSL2 patients lack the global H4K16ac reduction seen in MOF/MSL3 disorders, and MSL2 patients lacked the hearing loss typical of MRXSBA (PMID 38815585). Other broad ID/ASD syndromes and (given overlapping features) connective-tissue and brain-malformation disorders would be considered.

**Screening.** No newborn or population screening exists. Cascade testing of relatives is relevant only in the rare inherited cases; most are *de novo*.

---

## 11. Outcome / Prognosis

**Survival / mortality.** No survival or mortality statistics are available. The disorder is not described as life-limiting per se; patients are reported up to age 37 (PMID 38815585). Disease-specific mortality: no data (one severely affected neonate required breathing assistance).

**Morbidity / function.** Morbidity is substantial and lifelong, dominated by intellectual disability (100%), motor/coordination impairment, communication deficits, behavioral/psychiatric disorders, and epilepsy in ~36% — implying significant disability and care dependence. No ICF-coded disability outcomes or validated QoL (EQ-5D/SF-36/PROMIS) data are published.

**Disease course / complications.** Complications include epilepsy (and status-associated risks), feeding difficulties, vision problems, sleep apnea, connective-tissue complications (hernias, joint subluxations), and, in a minority, GI/renal/cardiac anomalies (PMID 38815585). Recovery: as a static developmental disorder, no recovery is expected; management is supportive.

**Prognostic factors.** Genotype is the main reported prognostic modifier: NMD-predicted truncating variants trend toward greater severity and early-onset epilepsy; start-loss toward milder disease (PMID 38815585). Co-occurring CNVs (e.g., 15q13 duplication) may modify expressivity (PMID 40954079). No validated prognostic biomarker beyond genotype.

---

## 12. Treatment

**No disease-specific or targeted therapy exists.** Management is supportive and symptomatic. The only management guidance in the primary literature is surveillance-oriented: individuals "may require thorough medical monitoring in regard to autistic features and psychiatric conditions" (PMID 38815585).

**Supportive / symptomatic care (standard of care for the phenotype; no syndrome-specific trials):**
- **Antiseizure medication** for the epilepsy subset — NCIT:C264 (Anticonvulsant Agent). (Specific agents not specified in the literature.)
- Developmental, physical, occupational, and speech/language therapy and special education for developmental delay, hypotonia, and coordination/communication deficits — NCIT:C15302 (Physical Therapy).
- Behavioral/psychiatric management for ASD, ADHD, anxiety/depression, OCD, aggression, self-injury, and sleep disturbance.
- Ophthalmologic management (strabismus, myopia, cataract), feeding support, and monitoring/management of connective-tissue, GI, GU/renal, and cardiac issues as they arise.

**Pharmacogenomics / advanced therapeutics (gene, cell, RNA, targeted, immuno).** None reported for this disorder. 

**Investigational direction (not established for MSL2).** The authors note that in *MSL3*-related disorder, HDAC inhibitors reversed gene-expression defects in patient fibroblasts — "led to a remarkable reversal of gene expression defects" — but explicitly caution: "It is unclear whether a similar approach would be suitable for the MSL2-related disorder," since MSL2 variants do not alter global H4K16ac (PMID 38815585). HDAC-inhibitor class anchor: NCIT:C1946 (Histone Deacetylase Inhibitor). No clinical trials (no NCT identifiers) exist for KBHS/MANDS.

**Treatment outcomes / algorithms / combination / personalized medicine.** No response-rate, adverse-event, or treatment-algorithm data specific to this syndrome.

---

## 13. Prevention

- **Primary prevention:** None available — most cases are *de novo*; not preventable by lifestyle/environmental means.
- **Secondary prevention / early detection:** Early developmental surveillance and intervention once diagnosed; surveillance for epilepsy and for autistic/psychiatric features as recommended (PMID 38815585).
- **Genetic counseling / reproductive options:** Relevant for families — recurrence risk is low for *de novo* cases (with a residual gonadal-mosaicism risk) but up to 50% when a parent carries the variant (as in the one maternally transmitted family, PMID 38815585). **Prenatal diagnosis is feasible**: a fetus was diagnosed via trio clinical exome with amniotic-fluid RNA confirmation after ventriculomegaly was detected on ultrasound/MRI (PMID 40954079); preimplantation genetic testing is theoretically applicable for known familial variants.
- **Immunization / public-health / environmental / prophylaxis interventions:** Not applicable.

---

## 14. Other Species / Natural Disease

- **Taxonomy:** The human disorder is described in *Homo sapiens* (NCBITaxon:9606).
- **Orthologous gene / comparative biology:** *MSL2* is an evolutionarily conserved component of the MSL complex, historically studied as "male-specific lethal 2 homolog" (the Drosophila MSL dosage-compensation system is the origin of the gene name; NCBI Gene aliases include "male-specific lethal 2 homolog"). However, I did **not retrieve** species-specific ortholog records (MGI/ZFIN/FlyBase/NCBI ortholog IDs could not be fetched due to proxy refusals), so specific ortholog identifiers and cross-species gene IDs are not reported here.
- **Naturally occurring disease in other species (OMIA), breed (VBO) data, zoonotic potential, cross-species susceptibility:** None applicable / no data. This is a human *de novo* dominant disorder; no veterinary counterpart is described.

---

## 15. Model Organisms

- **Experimental models actually used for this disorder:** Patient-derived **induced pluripotent stem cells (iPSCs)** from three cohort members, with **trilineage (three-germ-layer) differentiation** to study MSL2 target-gene regulation during early development (PMID 38815585). Model cell type: CL:0002248 (pluripotent stem cell).
  - **Phenotype recapitulation (molecular):** iPSCs reproduced reduced intact MSL2 protein and MSL2 target-gene downregulation (ZNF185, BEX2, TSIX, BSCL2, GNG3), and confirmed that global H4K16ac is unchanged — recapitulating the proposed haploinsufficiency mechanism at the molecular level (PMID 38815585).
  - **Limitations:** iPSC/germ-layer models capture early developmental gene-regulation defects but not the organismal neurodevelopmental, behavioral, or structural brain phenotype.
- **Whole-animal models (mouse, rat, zebrafish, Drosophila, C. elegans) specific to KBHS/MANDS:** **None reported** in the retrieved literature for the disease. (The MSL complex has an extensive Drosophila/mammalian dosage-compensation research background, but no disease-model organism for KBHS was described in these sources, and I did not retrieve model-organism-database records.) Genetic model types (knockout/knock-in/conditional/humanized), IMPC/MGI phenotype data, and model repository identifiers: **not retrieved / no disease-specific data.**

---

## Summary of Key Ontology Term Suggestions (all looked up this session)

- Disease: **MONDO:0975836** (Karayol-Borroto-Haghshenas neurodevelopmental syndrome); OMIM 620985.
- Gene: **MSL2**, NCBI Gene 55167, gene MIM 614802, 3q22.3 (HGNC numeric ID not retrievable via available APIs).
- Phenotypes (HP): HP:0001249 (Intellectual disability); HP:0001263 (Global developmental delay); HP:0000750 (Delayed speech and language development); HP:0001252 (Hypotonia) / HP:0001290 (Generalized hypotonia); HP:0002311 (Incoordination); HP:0001250 (Seizure); HP:0000729 (Autistic behavior); HP:0007018 (Attention deficit hyperactivity disorder); HP:0002360 (Sleep disturbance); HP:0011968 (Feeding difficulties); HP:0000486 (Strabismus); HP:0000490 (Deeply set eye); HP:0000252 (Microcephaly); HP:0001382 (Joint hypermobility); HP:0001273 (Abnormal corpus callosum morphology); HP:0002119 (Ventriculomegaly).
- Processes/components (GO): GO:0000123 (histone acetyltransferase complex); GO:0016567 (protein ubiquitination); GO:0061630 (ubiquitin protein ligase activity); GO:0006357 (regulation of transcription by RNA polymerase II); GO:0046972 (histone H4K16 acetyltransferase activity).
- Anatomy (UBERON): UBERON:0000955 (brain); UBERON:0002336 (corpus callosum); UBERON:0000956 (cerebral cortex).
- Cells (CL): CL:0000540 (neuron); CL:0002248 (pluripotent stem cell).
- Interventions (NCIT): NCIT:C264 (Anticonvulsant Agent); NCIT:C15302 (Physical Therapy); NCIT:C1946 (Histone Deacetylase Inhibitor).
- Taxon: NCBITaxon:9606 (*Homo sapiens*).

## Primary References (retrieved this session)

1. **Karayol R, Borroto MC, Haghshenas S, et al.** "MSL2 variants lead to a neurodevelopmental syndrome with lack of coordination, epilepsy, specific dysmorphisms, and a distinct episignature." *Am J Hum Genet.* 2024;111(7):1330–1351. **PMID 38815585**; PMCID PMC11267526; DOI 10.1016/j.ajhg.2024.05.001. — Defining cohort (n=25), clinical frequencies, variant spectrum, episignature, iPSC functional studies, haploinsufficiency mechanism, name "MANDS."
2. **Lu X, Ng K, Pinto E Vairo F, et al.** "Novel protein-truncating variants of a chromatin-modifying gene MSL2 in syndromic neurodevelopmental disorders." *Eur J Hum Genet.* 2024;32(7):879–883. **PMID 38702431**; PMCID PMC11219747; DOI 10.1038/s41431-024-01576-0. — 3 new PTVs; 15 prior PTVs (13 *de novo*); supports syndromic NDD. (Abstract/metadata retrieved; full text blocked.)
3. **Zgheib O, Rio Frio T, Pellegrinelli JM, et al.** "Prenatal Diagnosis of MSL2-Related Ventriculomegaly in Association With an Inherited 15q13 Microduplication." *Clin Genet.* 2026;109(3):581–585. **PMID 40954079**; PMCID PMC12881215; DOI 10.1111/cge.70071. — First prenatal case; *de novo* splice variant c.142+1G>T; bilateral ventriculomegaly; co-occurring paternal 15q13.2q13.3 duplication; loss-of-function intolerance.
4. **NCBI Gene record, MSL2 (Gene ID 55167)** — esummary: location 3q22.3, aliases (incl. KBHS), gene MIM 614802, H2B ubiquitin-ligase function.

**Sources (URLs):**
- OMIM listing (title/ID, not full text): https://www.omim.org/entry/620985 ; gene https://omim.org/entry/614802
- Karayol et al. 2024: https://pubmed.ncbi.nlm.nih.gov/38815585/ (full text via https://pmc.ncbi.nlm.nih.gov/articles/PMC11267526/ ; DOI https://doi.org/10.1016/j.ajhg.2024.05.001)
- Lu et al. 2024: https://pubmed.ncbi.nlm.nih.gov/38702431/ ; https://doi.org/10.1038/s41431-024-01576-0
- Zgheib et al. 2026: https://pubmed.ncbi.nlm.nih.gov/40954079/ ; https://doi.org/10.1111/cge.70071
- MONDO term: https://www.ebi.ac.uk/ols4/ontologies/mondo/classes?iri=http://purl.obolibrary.org/obo/MONDO_0975836
- NCBI Gene MSL2: https://www.ncbi.nlm.nih.gov/gene/55167

**Flagged data gaps (no published data found):** incidence/prevalence; survival/mortality statistics; validated QoL measures; whole-animal disease models; disease-specific clinical trials or approved/targeted therapies; formal penetrance estimates; ICD/MeSH/Orphanet codes; HGNC numeric ID (API access blocked this session).

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 9 |
| Resolved | 8 |
| Unresolved (possible confabulation) | 1 |
| Unverifiable | 0 |
| Quoted claims checked | 22 |
| Quoted claims found in source | 22 |
| Quoted claims **not** found in source | 0 |
| References weighed for topical relevance | 8 |
| On topic | 7 |
| Off topic | 0 |

### Unresolved references

These identifiers did not resolve to a record and may be fabricated. A lookup that failed for transport reasons is indistinguishable from one that failed because the record does not exist, so spot-check before acting on them:

- `DOI:10.1038/s41431-024-01576-0` (3 mentions) - Identifier did not resolve to a record

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 32 |
| Resolved | 32 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 0 |
| Terms whose name was checked | 32 |
| Terms named correctly | 30 |
| Terms named as a **different** term | 0 |
| Terms whose name is worth a second look | 2 |

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `GO:0046972` (2 mentions) - the report calls it "histone H4K16 acetyltransferase activity — relevant to the complex though MSL2 itself does not globally alter H4K16ac", "histone H4K16 acetyltransferase activity"; GO calls it **histone H4K16 acetyltransferase activity**
- `CL:0002248` (4 mentions) - the report calls it "pluripotent stem cell", "pluripotent stem cell, experimental"; CL calls it **pluripotent stem cell**

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `GO:0046972` - called "histone H4K16 acetyltransferase activity — relevant to the complex though MSL2 itself does not globally alter H4K16ac", "histone H4K16 acetyltransferase activity"
- `CL:0002248` - called "pluripotent stem cell", "pluripotent stem cell, experimental"

Every term resolved, and every label the report gave matched.