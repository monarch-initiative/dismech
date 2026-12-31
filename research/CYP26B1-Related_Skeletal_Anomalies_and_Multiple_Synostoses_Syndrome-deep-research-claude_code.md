---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-26T17:29:48.280857'
end_time: '2026-12-26T17:36:58.627465'
duration_seconds: 430.35
template_file: templates/disease_pathophysiology_research.md
template_sha: f452f0a9c7e3536175154b9683c45663f686f283
template_variables:
  disease_name: CYP26B1-Related Skeletal Anomalies and Multiple Synostoses Syndrome
  mondo_id: MONDO:0013740
  category: Mendelian
  causal_genes: CYP26B1
  omim_id: OMIM:614416
  synonyms: craniosynostosis with radiohumeral fusions and other skeletal and craniofacial
    anomalies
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
  web_search_requests: 5
  num_turns: 14
  total_cost_usd: 1.080136285
  session_id: 36f16c54-bd84-4255-ac6c-61302fdee589
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 147
  retrieval_calls: 145
  assistant_text_blocks: 2
citation_count: 8
reference_validation:
  total_references: 19
  verified: 19
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 6
  quotes_valid: 6
  relevance_assessed: 19
  on_topic: 12
  validator_version: 0.8.0
term_validation:
  total_terms: 74
  verified: 34
  not_found: 0
  obsolete: 0
  unverifiable: 37
  confabulation_rate: 0.0
  labels_checked: 30
  labels_matching: 30
  not_configured: 3
  not_configured_terms:
  - OMIM:614416
  - ORPHA:293925
  - MGI:2176159
  service_unreachable: 36
  obsolescence_unchecked: 12
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** CYP26B1-Related Skeletal Anomalies and Multiple Synostoses Syndrome
- **MONDO ID:** MONDO:0013740 (if available)
- **Causal gene(s):** CYP26B1
- **OMIM:** OMIM:614416
- **Synonyms:** craniosynostosis with radiohumeral fusions and other skeletal and craniofacial anomalies
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **CYP26B1-Related Skeletal Anomalies and Multiple Synostoses Syndrome** covering all of the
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

Still gathering sources. PubMed pages are blocked by a cookie wall, so I'm trying Europe PMC for the abstracts instead.

# CYP26B1-Related Skeletal Anomalies and Multiple Synostoses Syndrome: Research Report

**Scope and interpretation.** This report covers the disorder with these identifiers: MONDO:0013740, OMIM:614416, causal gene **CYP26B1** (HGNC:20581). The gene encodes cytochrome P450 26B1, an enzyme that breaks down retinoic acid (RA). In the Mondo ontology (EBI OLS), the label for MONDO:0013740 is "lethal occipital encephalocele-skeletal dysplasia syndrome". That name matches the original lethal Orphanet description. The later literature calls the disorder "CYP26B1-related skeletal anomalies and multiple synostoses syndrome" or "CYP26B1-related disorder", and it now spans a range from lethal to mild.

**Method limitations.** PubMed web pages returned a cookie wall. Abstracts were therefore taken from the Europe PMC REST API, and full texts from PMC. Exact quotes are kept under about 125 characters. I could not retrieve ClinVar, gnomAD, the Orphanet page, ICD codes or MeSH entries directly. Those gaps are flagged in the relevant sections.

---

## 1. Disease Information

**Overview.** This is a rare autosomal recessive skeletal and craniofacial disorder caused by biallelic loss-of-function or hypomorphic variants in *CYP26B1*. Not enough RA is broken down in developing skeletal tissue, and the excess RA causes:
- craniosynostosis, often involving several sutures
- calvarial hypoplasia or skull defects
- fusion of long bones, especially at the elbow (humeroradial/radiohumeral synostosis)
- other synostoses, such as radioulnar and carpal/tarsal fusions
- oligodactyly, arachnodactyly and craniofacial dysmorphism

Laue et al. (2011) defined the disorder. They reported "human null and hypomorphic mutations in the gene encoding the RA-degrading enzyme CYP26B1 that lead to skeletal and craniofacial anomalies, including fusions of long bones, calvarial bone hypoplasia, and craniosynostosis" (PMID 22019272; https://pmc.ncbi.nlm.nih.gov/articles/PMC3213388/).

**Spectrum.** Later reports widened the picture from perinatal lethality to survival into adulthood:
- Morton et al. 2016, PMID 27410456
- Grand et al. 2021, PMID 34160123: "mortality can range from perinatal lethality to survival into adulthood"
- Silveira et al. 2023, PMID 37755482
- Caliskan et al. 2026, PMID 40999913

**Identifiers**

| Resource | Identifier | Source / note |
|---|---|---|
| MONDO | MONDO:0013740 (lethal occipital encephalocele-skeletal dysplasia syndrome) | EBI OLS4 |
| OMIM (phenotype) | 614416, "Craniosynostosis with radiohumeral fusions and other skeletal and craniofacial anomalies" (earlier title: "Radiohumeral fusions with other skeletal and craniofacial anomalies") | NCBI MedGen C3280729 (https://ncbi.nlm.nih.gov/medgen/C3280729) |
| OMIM (gene) | 605207 (CYP26B1) | HGNC REST |
| Orphanet | ORPHA:293925 (lethal occipital encephalocele-skeletal dysplasia syndrome) | Seen in MedGen via search results; Orphanet page not retrieved directly |
| MedGen | C3280729 | NCBI MedGen |
| KEGG Disease | H02766 | https://www.kegg.jp/entry/H02766+-ja |
| ICD-10 / ICD-11 / MeSH | Not retrieved. There is probably no specific code; a general code for congenital malformation syndromes or craniosynostosis would apply | — |

**Synonyms:**
- Craniosynostosis with radiohumeral fusions and other skeletal and craniofacial anomalies
- Radiohumeral fusions with other skeletal and craniofacial anomalies (RHFCA)
- Lethal occipital encephalocele-skeletal dysplasia syndrome
- CYP26B1-related disorder
- CYP26B1-related skeletal anomalies and multiple synostoses syndrome

**Source of evidence.** All information comes from individual case reports and small family series (human clinical evidence) plus aggregated disease-level resources (OMIM, Orphanet, MedGen). There are no EHR-based or registry cohorts.

---

## 2. Etiology

**Causal factors.** The disease is caused by biallelic germline pathogenic variants in *CYP26B1* (2p13.2). These variants lower the enzyme's ability to catabolize all-trans RA, which leads to too much local RA signalling in skeletal progenitors (PMID 22019272; PMID 37755482).

There is one possible exception. A heterozygous truncating variant, c.86C>A p.(Ser29Ter) (NM_019885.4), was reported in two related individuals of Asian-Indian origin with syndromic craniosynostosis and dysplastic radial heads. The authors raised haploinsufficiency as a possible dominant mechanism, posed as a question in their title (Sarma et al. 2023, Eur J Med Genet, PMID 37100236). This remains unconfirmed.

**Genetic risk factors:**
- Biallelic *CYP26B1* variants: missense, synonymous variants that disrupt splicing, and possibly truncating variants.
- Consanguinity is a strong risk factor. Parents were first cousins in Laue family 1, consanguineous in Laue family 2, consanguineous in the Turkish family of Caliskan 2026, and consanguineous Brazilian (F = 1/32) in Silveira family 2 (PMID 22019272; PMID 37755482).
- No susceptibility loci from GWAS or modifier genes have been reported.

**Environmental risk factors.** None are established for the Mendelian disease. Biologically, though, the phenotype is a model of RA excess:
- Excess vitamin A or retinoids, or pharmacological CYP26 inhibition (R115866), reproduce the phenotype in animals:
  - zebrafish: PMID 18927155, PMID 18927157
  - mouse fetuses given R115866 in utero at E13–16 develop cartilaginous fusion of interphalangeal joints (PMID 22019272)
  - rats with hypervitaminosis A show bone changes that resemble those in a CYP26B1-deficient human fetus (PMID 30003121)
- This suggests, but has **not been shown in humans**, that maternal exposure to retinoids or vitamin A could worsen the phenotype in an affected fetus.

**Protective factors.** None are reported, genetic or environmental.

**Gene–environment interaction.** Not studied in humans. In models, RA dose and CYP26B1 activity act along the same axis: genetic loss and exogenous RA give the same phenotypes (PMID 18927155; PMID 15030763).

---

## 3. Phenotypes

No frequency tables exist. Caliskan et al. (2026) count nine biallelic cases published before theirs (PMID 40999913). The approximate counts below are drawn from about 14 published individuals (Laue 3, Morton 1, Grand 4, Silveira 3, Caliskan 1, Sarma 2 heterozygous) and should be read as rough estimates.

| Phenotype | HPO term | Type | Onset | Frequency / notes | Sources |
|---|---|---|---|---|---|
| Craniosynostosis | HP:0001363 (Craniosynostosis) | Clinical sign | Congenital/infancy | Common but not universal. Present in Ser146Pro, Gly435Ser, both Grand families, Caliskan and Sarma; absent in Arg363Leu fetuses and Silveira family 1 | 22019272, 27410456, 34160123, 37755482, 40999913 |
| Multisuture synostosis | HP:0011324 (Multiple suture craniosynostosis) | Clinical sign | Infancy | Morton; Grand | 27410456, 34160123 |
| Coronal / lambdoid synostosis | HP:0004440 (Coronal craniosynostosis); HP:0004443 (Lambdoidal craniosynostosis) | Sign | Infancy | Ser146Pro patient | 22019272 |
| Large midline/sagittal skull defect, calvarial hypoplasia | HP:0001362 (Calvarial skull defect); HP:0004331 (Decreased skull ossification) | Sign / imaging | Prenatal | Both Laue families | 22019272 |
| Occipital encephalocele | HP:0002085 (Occipital encephalocele) | Malformation | Prenatal | Arg363Leu (null-like) family only | 22019272 |
| Brachycephaly / turribrachycephaly | HP:0000248 (Brachycephaly); HP:0000244 (Brachyturricephaly) | Sign | Infancy | Ser146Pro; Silveira family 1 (turribrachycephaly without synostosis) | 22019272, 37755482 |
| Proptosis / exorbitism | HP:0000520 (Proptosis) | Sign | Infancy | Ser146Pro | 22019272 |
| Midface (maxillary) retrusion | HP:0011800 (Midface retrusion) | Sign | Infancy | Ser146Pro; maxillary hypoplasia in Silveira family 1 | 22019272, 37755482 |
| Humeroradial (radiohumeral) synostosis / elbow fusion | HP:0003041 (Humeroradial synostosis) | Sign / radiograph | Congenital | Laue family 1 (radio-ulnar-humeral fusion); Morton. Caliskan stresses that limb-joint fusions are "not a universal finding" | 22019272, 27410456, 40999913 |
| Limited elbow extension / reduced forearm rotation | HP:0001377 (Limited elbow extension) | Sign | Congenital | Ser146Pro; Silveira family 1 | 22019272, 37755482 |
| Radioulnar, carpal and tarsal synostoses | HP:0100240 (Synostosis of joints) | Radiograph | Congenital | Grand 2021 | 34160123 |
| Arachnodactyly / long slender fingers | HP:0001166 (Arachnodactyly) | Sign | Congenital | Frequent: Laue families 1 and 2, Grand, Silveira family 1 (with Marfanoid habitus) | 22019272, 34160123, 37755482 |
| Camptodactyly | HP:0012385 (Camptodactyly) | Sign | Congenital | Grand | 34160123 |
| Joint contractures | HP:0034392 (Joint contracture) | Sign | Congenital | Grand | 34160123 |
| Oligodactyly (absent thumb terminal phalanx, absent great toes) | HP:0012165 (Oligodactyly) | Sign | Congenital | Severe or lethal alleles; first-digit oligodactyly in Grand cases | 22019272, 37755482 |
| Angulated or bowed femora, gracile long bones | HP:0002980 (Femoral bowing); HP:0006487 (Bowing of the long bones) | Radiograph | Prenatal | Laue family 1; Grand ("gracile long bones and ribs"); Lind 2018 fetal femur | 22019272, 34160123, 30003121 |
| Conductive hearing loss | HP:0000365 (Hearing impairment) | Symptom | Childhood | Morton (bilateral); Grand; Silveira family 1 (hearing aids) | 27410456, 34160123, 37755482 |
| Developmental delay / intellectual disability or learning disability | HP:0001249 (Intellectual disability) | Neurodevelopmental | Childhood | Morton ("apparent intellectual disability"); Grand; Silveira family 1 (learning disability) | 27410456, 34160123, 37755482 |
| Hydrocephalus, absent posterior fossa structures, corpus callosum agenesis, spina bifida occulta | HP:0000238 (Hydrocephalus) | Prenatal imaging | Prenatal | Silveira family 2 (c.1083C>A) | 37755482 |
| Stillbirth / fetal death | HP:0003826 (Stillbirth) | Outcome | Prenatal | Laue family 1 (35 weeks); Silveira family 2 | 22019272, 37755482 |
| Narrow thorax, hypoplastic scapulae and pelvis, advanced bone age | — (no HPO term looked up) | Radiograph | Prenatal | Laue family 1 | 22019272 |

**Phenotype characteristics:**
- **Onset:** congenital or prenatal.
- **Severity:** variable, and correlates with residual enzyme activity (see §4).
- **Course:** structural and largely static. Synostosis-related complications develop over childhood.

**Quality of life.** No formal measurements have been published. The likely main burdens are:
- craniofacial surgery
- restricted elbow and forearm movement, which limits activities of daily living
- conductive hearing loss
- learning difficulties

These are inferred from the case descriptions, not measured.

---

## 4. Genetic / Molecular Information

**Gene.** *CYP26B1*: HGNC:20581, 2p13.2, Entrez Gene 56603, OMIM 605207 (HGNC REST). It encodes cytochrome P450 26B1, an RA hydroxylase located in the ER membrane. Suggested GO terms (all verified in OLS):
- GO:0008401 (retinoic acid 4-hydroxylase activity)
- GO:0034653 (retinoic acid catabolic process)
- GO:0042573 (retinoic acid metabolic process)
- GO:0005789 (endoplasmic reticulum membrane)

**Reported pathogenic variants**

| Variant (NM_019885) | Zygosity | Family / origin | Phenotype | Function | Source |
|---|---|---|---|---|---|
| c.1088G>T p.(Arg363Leu) | Homozygous | Laue family 1; parents first cousins | Lethal: occipital encephalocele, calvarial defect, radio-ulnar-humeral fusion, oligodactyly; **no** craniosynostosis | RARE-luciferase assay: 86% reduction in RA metabolism; called "null" by Laue, though Silveira 2023 suggests this "might need re-evaluation" | 22019272, 37755482 |
| c.436T>C p.(Ser146Pro) | Homozygous | Laue family 2; consanguineous | Coronal and lambdoid craniosynostosis, sagittal skull defect, exorbitism, limited elbow extension; died at 5 months | 31% reduction, i.e. hypomorphic | 22019272 |
| c.1303G>A p.(Gly435Ser) | Homozygous | Morton 2016; adult woman | "multisutural synostosis, radiohumeral synostosis, normal bone mineral density, and apparent intellectual disability" | Not stated in abstract | 27410456 |
| p.(Arg363His) / p.(Arg397Gln) | Compound heterozygous | Grand 2021 | Nonlethal: multisuture synostosis, hearing loss, contractures, radioulnar synostosis | — | 34160123 (variants as cited in 37755482) |
| p.(Arg234Gln) / p.(Gly126Cys) | Compound heterozygous | Grand 2021 | Nonlethal; as above | — | 34160123 (via 37755482) |
| c.353C>T p.(Pro118Leu) / c.701G>A p.(Arg234Gln) | Compound heterozygous | Silveira family 1; non-consanguineous | Mild: turribrachycephaly without synostosis, arachnodactyly, conductive hearing loss, learning disability | Partial loss of activity ("1.7× and 2.3× reduction") | 37755482 |
| c.1083C>A (synonymous) creating a new splice site, giving p.(Val361_Asp382del) | Homozygous | Silveira family 2; consanguineous Brazilian | Stillbirth: hydrocephalus, poor mineralization, synostosis, limb defects | Minigene splicing confirmed; luciferase about 3.5× lower than wild type | 37755482 |
| c.1190G>A p.(Arg397Gln) | Homozygous | Caliskan 2026; Turkish | Craniosynostosis and dysmorphism **without** limb synostosis; classified likely pathogenic | — | 40999913 |
| c.86C>A p.(Ser29Ter) | **Heterozygous** | Sarma 2023; Asian-Indian, familial | Syndromic craniosynostosis, dysplastic radial heads; dominant haploinsufficiency proposed | Not tested | 37100236 |

**Variant classes and origin:**
- Mainly missense, plus one splice-altering synonymous variant and one nonsense variant.
- All are germline.
- Mechanism: loss of function, ranging from hypomorphic to near-null.
- No somatic, gain-of-function or dominant-negative mechanisms have been reported.

**Genotype–phenotype correlation** (Silveira 2023, PMID 37755482):
- More residual activity goes with survival, craniosynostosis, hearing loss and intellectual disability.
- Lower activity goes with neural tube or encephalocele defects, poor mineralization, oligodactyly and lethality.

**ACMG classification and allele frequencies.** Caliskan reports p.(Arg397Gln) as likely pathogenic (PMID 40999913). I could not retrieve ClinVar or gnomAD records, so ACMG classifications and population allele frequencies for the other variants are **not available in this report**.

**Clinical gene curation.** Genomics England PanelApp lists CYP26B1 as Green (high evidence) on the Craniosynostosis panel and Amber on the Limb disorders panel, with biallelic inheritance (https://panelapp.genomicsengland.co.uk/panels/384/gene/CYP26B1; https://nhsgms-panelapp.genomicsengland.co.uk/entities/CYP26B1).

**Modifier genes, epigenetics and chromosomal abnormalities:**
- No human modifiers are reported.
- In mice, losing *Rarg* partly rescues the Cyp26b1-null limb skeleton, which makes RARγ a genetic modifier in the mouse (PMID 20043900).
- No epigenetic data exist.
- No chromosomal or CNV causes are reported (not searched in DECIPHER).

---

## 5. Environmental Information

- **Environmental factors.** None are established in humans. Experimentally, exogenous RA and CYP26 inhibitors (R115866, talarozole-class azoles) reproduce the phenotype in animals (PMID 18927155; PMID 22019272). Rats given excess vitamin A reproduce the bone-marrow and vascular changes seen in a CYP26B1-deficient fetal femur (PMID 30003121, quote: "the skeletal phenotype in CYP26B1 deficient human bone is caused by excess RA"). Relevant chemicals:
  - CHEBI:15367 (all-trans-retinoic acid)
  - CHEBI:26536 (retinoic acid)
  - CHEBI:12777 (vitamin A)
  - CHEBI:50211 (retinol)
  - CHEBI:101854 (talarozole)
- **Lifestyle factors.** Not applicable or not reported.
- **Infectious agents.** Not applicable.

---

## 6. Mechanism / Pathophysiology

### Causal chain

1. Biallelic *CYP26B1* loss-of-function or hypomorphic variants (missense, splice) **result in** reduced RA 4-hydroxylase activity. This is shown in cell-based RARE-luciferase and minigene assays (PMID 22019272; PMID 37755482).
2. Reduced CYP26B1 activity **leads to** failure to clear all-trans RA locally, so RA levels rise and RA spreads into tissues that normally have little of it. This is shown in Cyp26b1-null mouse limb buds, where RA signalling extends distally (PMID 15030763). In human tissue it is inferred.
3. Excess RA **leads to** over-activation of RA receptor (RAR) signalling, GO:0048384 (retinoic acid receptor signaling pathway), in skeletal progenitors. In mice, RARγ mediates part of this effect (PMID 20043900).
4. The pathway then branches by tissue and skeletal process:
   - **4a. Endochondral skeleton (limbs, joints).** Excess RA disturbs chondrogenic differentiation and joint partitioning, which **results in** "unrestricted chondrogenesis" in which skeletal elements are not separated. This produces long-bone and joint fusions such as humeroradial, radioulnar, carpal/tarsal and interphalangeal fusions (Laue 2011 abstract, PMID 22019272; in utero R115866 gives interphalangeal cartilaginous fusion). In the mouse, Cyp26b1-null limb mesenchyme stays "maintained in a pre-chondrogenic state" (PMID 21807937). Proximodistal mis-patterning, more apoptosis (PMID 15030763; PMID 20043900) and delayed chondrocyte maturation **lead to** shortened limb segments and oligodactyly.
   - **4b. Osteoblasts in the axial skeleton and cranial sutures.** Excess RA increases osteoblast activity without changing osteoblast number (zebrafish: "RA causes increased activity of axial osteoblasts", PMID 18927155). This **leads to** hyperossification and fusion of vertebral primordia (PMID 18927157) and, in humans, early suture fusion. Laue 2011 attributes craniosynostosis to "a defect in osteoblastic differentiation" (PMID 22019272). Supporting evidence: *Erf* insufficiency raises *Cyp26b1* and lowers RA, which reduces suture osteoprogenitor differentiation, so RA levels at the suture control patency in both directions (PMID 33972395, mouse and in vitro).
   - **4c. Calvarial plates.** In severe (near-null) states, RA disturbs calvarial ossification, which **results in** calvarial hypoplasia, large midline defects and occipital encephalocele. Cyp26b1-null mice show "reduced calvarial ossification" and no craniosynostosis (PMID 22019272; PMID 19235731). The reason null and hypomorphic alleles give opposite calvarial outcomes (hypoplasia versus synostosis) is not resolved. A dose-dependent effect is the proposed explanation and remains inferred.
   - **4d. Cranial neural crest derivatives.** Excess RA disturbs development of neural crest-derived head structures, including the mandible, maxilla, nasal processes, middle-ear and hyoid elements (mouse, PMID 19235731). Middle-ear involvement **plausibly leads to** conductive hearing loss in humans; this link is inferred.
   - **4e. Long-bone marrow and vasculature.** Excess RA increases *Vegfa*, which **leads to** too much marrow bone and too many vessels, and so to angulated femora (human fetal femur plus rat hypervitaminosis A, PMID 30003121).
5. Together, these structural defects **result in** the clinical syndrome: craniosynostosis and its consequences, restricted elbows, digital anomalies and, at the severe end, fetal or perinatal death.

### Checklist detail

- **Pathway:** retinoid metabolism and RA/RAR signalling. VEGF signalling and FGFR2–RA crosstalk have also been suggested for suture biology (PMID 42604930 is listed by title only; not reviewed).
- **Protein dysfunction:** reduced catalytic activity of a membrane-bound P450. Arg363 and Arg397 are recurrent sites. Structural (PDB or AlphaFold) analyses were not retrieved.
- **Cell types:**
  - CL:0000062 (osteoblast)
  - CL:0007010 (preosteoblast)
  - CL:0000138 (chondrocyte)
  - CL:0008019 (mesenchymal cell)
- **GO biological processes:**
  - GO:0034653 (retinoic acid catabolic process)
  - GO:0048384 (retinoic acid receptor signaling pathway)
  - GO:0001649 (osteoblast differentiation)
  - GO:0002062 (chondrocyte differentiation)
  - GO:0001503 (ossification)
  - GO:0060363 (cranial suture morphogenesis)
  - GO:0030326 (embryonic limb morphogenesis)
  - GO:0001501 (skeletal system development)
- **Not involved or not studied:** immune involvement, metabolic profiling (no plasma RA measurements in patients were found), epigenetic, transcriptomic, proteomic, single-cell and CRISPR-screen data.

---

## 7. Anatomical Structures Affected

**Primary system.** The skeletal system, both craniofacial and appendicular. Affected structures:
- skull: UBERON:0003129 (skull), UBERON:0004339 (vault of skull)
- sutures: UBERON:0003685 (cranial suture), UBERON:0002489 (coronal suture), UBERON:0002491 (lambdoid suture), UBERON:0002492 (sagittal suture)
- elbow: UBERON:0001490 (elbow joint), UBERON:0000976 (humerus), UBERON:0001423 (radius bone)
- lower limb: UBERON:0000981 (femur)
- hands and digits: UBERON:0002398 (manus), UBERON:0002544 (digit)
- axial skeleton in models: UBERON:0001130 (vertebral column)

**Secondary involvement:**
- Central nervous system in severe cases: encephalocele, hydrocephalus, corpus callosum agenesis (PMID 22019272; PMID 37755482).
- Middle ear and auditory function: conductive hearing loss.
- Neurodevelopment.

**Tissues and cells:** cartilage and bone (connective tissue), osteoblasts and chondrocytes, suture mesenchyme.

**Subcellular:** GO:0005789 (endoplasmic reticulum membrane), where the enzyme is located.

**Laterality:** limb fusions and digit anomalies are usually bilateral, for example absent great toes on both sides (PMID 22019272).

---

## 8. Temporal Development

- **Onset:** congenital. Severe forms can be detected by prenatal ultrasound from 12–15 weeks; two sibling pregnancies in Laue family 1 were terminated after ultrasound findings (PMID 22019272).
- **Progression:** the malformations are static. Craniosynostosis can cause secondary effects on skull growth and intracranial pressure during infancy and childhood. This is the general course of craniosynostosis and has not been documented in this disorder specifically.
- **Course:** lifelong. There is no remission.
- **Critical periods:**
  - Embryonic limb and skull development, when RA gradients set skeletal patterning (models: PMID 15030763).
  - Infancy, when craniosynostosis surgery is timed (general practice, not disease-specific evidence).

---

## 9. Inheritance and Population

- **Inheritance:** autosomal recessive, HP:0000007 (Autosomal recessive inheritance). Inheritance is biallelic in all cases except the single proposed dominant family (PMID 37100236).
- **Prevalence and incidence:** unknown. Fewer than 15 individuals have been published. Orphanet prevalence data were not retrieved.
- **Penetrance:** apparently complete for biallelic genotypes, with very variable expressivity (from lethal to mild, with or without synostosis).
- **Heterozygous carriers:** parents in the recessive families were reported as unaffected (PMID 22019272). This conflicts with the dominant hypothesis in Sarma 2023.
- **Anticipation and mosaicism:** none reported.
- **Consanguinity:** frequent in families with homozygous variants.
- **Founder effects:** none established.
- **Populations reported:**
  - Turkish (Laue control cohort; Caliskan)
  - Brazilian
  - Caucasian, North American and European (Grand; Silveira family 1)
  - Asian-Indian (Sarma)
- **Sex ratio:** both sexes are affected.
- **Carrier frequency:** gnomAD not retrieved, so unknown.

---

## 10. Diagnostics

- **Imaging:**
  - Prenatal ultrasound, NCIT:C222238 (Fetal Ultrasound Imaging): skull defects, encephalocele, hydrocephalus, short or poorly mineralized long bones (PMID 37755482).
  - Skull CT, NCIT:C17204 (Computed Tomography), with 3D reconstruction to identify which sutures are fused.
  - Skeletal survey: elbow, radioulnar, carpal and tarsal fusions; gracile long bones.
- **Laboratory and biomarkers:** no validated biochemical biomarker exists. Serum RA is not established as a diagnostic test.
- **Functional tests:** audiology, given the frequent conductive hearing loss (PMID 27410456; PMID 34160123).
- **Genetic testing:**
  - Exome sequencing, NCIT:C101295 (Whole Exome Sequencing), identified the Caliskan case ("clinical exome", PMID 40999913).
  - Multigene craniosynostosis or skeletal dysplasia panels: CYP26B1 is Green on the PanelApp Craniosynostosis panel.
  - Genome or RNA analysis helps with deep-intronic or synonymous splice variants. RNA or minigene testing confirmed the c.1083C>A effect (PMID 37755482).
  - CMA, karyotype, FISH, mtDNA and repeat-expansion testing are not relevant.
- **Clinical criteria:** no formal diagnostic criteria exist.
- **Differential diagnosis:**
  - Antley-Bixler syndrome (*POR*, *FGFR2*). Morton's title frames *CYP26B1* as "A differential diagnosis for Pfeiffer and Antley-Bixler syndromes" (PMID 27410456). POR deficiency adds disordered steroidogenesis and genital anomalies.
  - Pfeiffer syndrome (*FGFR1*/*FGFR2*).
  - Other causes of humeroradial synostosis; a 2025 classification notes "a dozen known conditions may comprise an HRS" (PMID 40673520).
  - Other RA-pathway embryopathies, such as DHRS3 deficiency (PMID 40519748; title only, not reviewed).
  - Isolated or other syndromic craniosynostoses (*ERF*, *TWIST1*, etc.).
- **Screening:** no newborn screening. Cascade carrier testing and prenatal or preimplantation testing are possible once the familial variants are known.

---

## 11. Outcome / Prognosis

- **Survival:** bimodal.
  - Null-like or severely reduced alleles: fetal death or termination (Arg363Leu; c.1083C>A) or death in infancy (Ser146Pro, died at 5 months of unknown cause) (PMID 22019272; PMID 37755482).
  - Hypomorphic alleles: survival into adulthood (Morton; Grand) (PMID 27410456; PMID 34160123).
  - No survival statistics exist.
- **Morbidity:**
  - craniofacial deformity and surgery
  - restricted elbow and forearm function
  - conductive hearing loss
  - intellectual or learning disability
  - possible shoulder instability (recurrent dislocation in a Silveira sibling)
- **Prognostic factor:** residual enzyme activity and genotype (PMID 37755482).
- **QoL instruments, prognostic biomarkers:** none.

---

## 12. Treatment

No disease-specific or disease-modifying therapy exists, and there are no clinical trials. A ClinicalTrials.gov search for CYP26B1 was not performed. Management is supportive and multidisciplinary, based on general craniosynostosis and skeletal-dysplasia care. No CYP26B1-specific outcome data are available.

**Surgical:**
- Cranial vault surgery for craniosynostosis, NCIT:C51791 (Craniectomy). NCIT has no "cranial vault remodeling" term.
- Possible orthopaedic procedures for limb anomalies. Humeroradial synostosis is generally not corrected.

**Supportive and rehabilitative:**
- NCIT:C183182 (Hearing Aid), used in Silveira family 1 (PMID 37755482)
- NCIT:C15302 (Physical Therapy)
- NCIT:C121351 (Occupational Therapy), for elbow and hand function
- Developmental and educational support

**Pharmacotherapy and pharmacogenomics:**
- None.
- One theoretical caution, which is an inference and not evidence-based: avoid exogenous retinoids or high-dose vitamin A, and CYP26-inhibiting azoles, because the disease mechanism is RA excess.

**Advanced therapies:** no gene, cell or RNA therapies.

---

## 13. Prevention

- **Primary prevention:** not applicable beyond reproductive options.
- **Genetic counselling,** NCIT:C15240 (Genetic Counseling):
  - 25% recurrence risk for carrier couples.
  - Carrier testing of relatives, particularly in consanguineous families.
  - Prenatal diagnosis by molecular testing or detailed ultrasound, and preimplantation genetic testing.
  - Laue family 1 shows that recurrent pregnancies can be identified by ultrasound (PMID 22019272).
- **Secondary prevention:** early diagnosis lets craniosynostosis surgery and hearing assessment be timed well.
- **Tertiary prevention:** monitoring for raised intracranial pressure, hearing loss, developmental needs and joint function.
- **Vaccines, public health, prophylaxis:** not applicable.

---

## 14. Other Species / Natural Disease

- **Naturally occurring animal disease:** none found. OMIA was not searched in depth, and no CYP26B1 entry was found in the searches run.
- **Orthologues:** mouse *Cyp26b1* (MGI:2176159, NCBITaxon:10090 (Mus musculus)) and zebrafish *cyp26b1* (NCBITaxon:7955 (Danio rerio)). Rat, NCBITaxon:10116 (Rattus norvegicus), has been used as a vitamin A model.
- **Conservation:** the role of CYP26B1 in restricting RA to control ossification, chondrogenesis and skeletal partitioning is conserved from zebrafish to mammals (PMID 18927155; PMID 18927157; PMID 22019272).
- **Zoonotic potential:** none.

---

## 15. Model Organisms

| Model | Type | Key phenotype | Recapitulation | PMID |
|---|---|---|---|---|
| Cyp26b1⁻/⁻ mouse (global knockout) | Knockout | Meromelia/phocomelia with proximodistal mis-patterning, more apoptosis and delayed chondrocyte maturation; "foreshortened proximal limb segments, radiohumeral synostosis, oligodactyly, craniofacial defects, and reduced calvarial ossification"; dies after birth from respiratory distress (MGI) | Good model of the null/lethal end, including radiohumeral fusion, oligodactyly and calvarial hypoplasia. **Does not develop craniosynostosis** | 15030763, 22019272 |
| Cyp26b1⁻/⁻ mouse, craniofacial analysis | Knockout | Truncated mandible, abnormal tooth buds, reduced calvarial ossification, defects in neural crest derivatives; hindbrain patterning normal | Craniofacial and middle-ear-relevant defects | 19235731 |
| Prrx1-Cre; Cyp26b1 fl/fl | Conditional knockout (limb mesenchyme) | Milder limb defects; mesenchyme "maintained in a pre-chondrogenic state" | Limb-autonomous mechanism | 21807937 |
| Cyp26b1/Rarg compound null | Double knockout | Partial rescue of limb skeleton; two separable RA effects | Mechanistic (RARγ dependence) | 20043900 |
| Zebrafish *dolphin* (cyp26b1) | ENU mutant | Hyperossification of facial and axial bones, fusion of vertebral primordia, less midline cartilage; suggested as a model of Klippel-Feil anomaly | Synostosis and hyperossification biology | 18927157 |
| Zebrafish *stocksteif* (cyp26b1, hypomorph) | ENU mutant | Over-ossification of the vertebral column; coronal synostosis (per Laue 2011) | Craniosynostosis biology at the hypomorphic end | 18927155, 22019272 |
| Induced: RA treatment or CYP26 inhibitor R115866 | Pharmacological (fish, mouse) | Phenocopies the mutants; interphalangeal joint fusion in mouse fetuses | Shows the phenotype is driven by RA excess | 18927155, 22019272 |
| Rat hypervitaminosis A | Dietary | Higher *Vegfa*, marrow and bone changes like the human CYP26B1-deficient femur | Long-bone histopathology | 30003121 |

**Limitations of the models:**
- Mouse nulls do not develop craniosynostosis and die after birth, so they cannot model the surviving hypomorphic phenotypes (hearing loss, intellectual disability).
- Zebrafish lack limbs and elbow joints.
- No hypomorphic knock-in mouse carrying a patient variant, and no iPSC or organoid models, were found.

**Resources:** MGI (https://www.informatics.jax.org/marker/MGI:2176159) and ZFIN (ZDB-PUB-111111-5 for Laue 2011).

---

## Key References

All PMIDs below were retrieved in this session via Europe PMC or PMC.
- Laue K et al. *Am J Hum Genet* 2011;89:595–606. PMID 22019272. https://pmc.ncbi.nlm.nih.gov/articles/PMC3213388/
- Morton JE et al. *Am J Med Genet A* 2016;170:2706–2710. PMID 27410456
- Grand K et al. *Am J Med Genet A* 2021;185:2766–2775. PMID 34160123
- Silveira KC et al. *Hum Genet* 2023;142:1571–1586. PMID 37755482. https://pmc.ncbi.nlm.nih.gov/articles/PMC10602971/
- Caliskan BO et al. *Am J Med Genet A* 2026;200:490–495. PMID 40999913
- Sarma AS et al. *Eur J Med Genet* 2023;66:104772. PMID 37100236
- Lind T et al. *Bone Rep* 2018;9:27–36. PMID 30003121
- Leduc F et al. *Clin Genet* 2025;108:379–392. PMID 40673520
- Yashiro K et al. *Dev Cell* 2004;6:411–422. PMID 15030763
- Pennimpede T et al. *Dev Biol* 2010;339:179–186. PMID 20043900
- Dranse HJ et al. *J Cell Sci* 2011;124:2723–2734. PMID 21807937
- Maclean G et al. *Dev Dyn* 2009;238:732–745. PMID 19235731
- Laue K et al. *Development* 2008;135:3775–3787. PMID 18927157
- Spoorendonk KM et al. *Development* 2008;135:3765–3774. PMID 18927155
- Vogiatzi A et al. *Mol Cell Biol* 2021;41:e00149-21. PMID 33972395
- Databases: NCBI MedGen C3280729 (https://ncbi.nlm.nih.gov/medgen/C3280729); KEGG H02766 (https://www.kegg.jp/entry/H02766+-ja); Genomics England PanelApp (https://panelapp.genomicsengland.co.uk/panels/384/gene/CYP26B1); HGNC (https://rest.genenames.org/fetch/symbol/CYP26B1); EBI OLS4 for ontology terms.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 19 |
| Resolved | 19 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 6 |
| Quoted claims found in source | 6 |
| Quoted claims **not** found in source | 0 |
| References weighed for topical relevance | 19 |
| On topic | 12 |
| Off topic | 0 |

All extracted references resolved successfully.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 74 |
| Resolved | 34 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 37 |
| Not in the configured ontologies | 3 |
| Terms whose name was checked | 30 |
| Terms named correctly | 30 |
| Terms named as a **different** term | 0 |

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `OMIM:614416` (1 mention)
- `ORPHA:293925` (1 mention), reported as "lethal occipital encephalocele-skeletal dysplasia syndrome"
- `MGI:2176159` (3 mentions)

### Terms the ontology service could not be reached for

36 term(s) could not be checked because the ontology service was unreachable (a timeout, 5xx, 408 or 429), not because anything looks wrong with them. Re-run when the service is reachable -- the label cache resumes, so only the unresolved terms are retried:

- `MONDO:0013740` (3 mentions)
- `HP:0011324` (1 mention)
- `HP:0004440` (1 mention)
- `HP:0001362` (1 mention)
- `HP:0000248` (1 mention)
- `HP:0011800` (1 mention)
- `HP:0003041` (1 mention)
- `HP:0001377` (1 mention)
- `HP:0100240` (1 mention)
- `HP:0012385` (1 mention)
- `HP:0034392` (1 mention)
- `HP:0012165` (1 mention)
- `HP:0006487` (1 mention)
- `HP:0001249` (1 mention)
- `HP:0003826` (1 mention)
- `GO:0042573` (1 mention)
- `CHEBI:15367` (1 mention)
- `CHEBI:12777` (1 mention)
- `CHEBI:50211` (1 mention)
- `CL:0000062` (1 mention)
- `CL:0007010` (1 mention)
- `CL:0000138` (1 mention)
- `GO:0060363` (1 mention)
- `GO:0030326` (1 mention)
- `GO:0001501` (1 mention)
- `UBERON:0003129` (1 mention)
- `UBERON:0003685` (1 mention)
- `UBERON:0002489` (1 mention)
- `UBERON:0002491` (1 mention)
- `UBERON:0001490` (1 mention)
- `UBERON:0000976` (1 mention)
- `UBERON:0000981` (1 mention)
- `HP:0000007` (1 mention)
- `NCIT:C183182` (1 mention)
- `NCIT:C121351` (1 mention)
- `NCBITaxon:10090` (1 mention)

### Terms whose obsolescence could not be checked

12 term(s) resolved, so they exist, but the ontology service was unreachable for the deprecation check -- treat their obsolescence as unknown rather than clean, and re-run to confirm:

- `HP:0001363` (1 mention)
- `HP:0004331` (1 mention)
- `HP:0000244` (1 mention)
- `GO:0008401` (1 mention)
- `GO:0005789` (2 mentions)
- `GO:0048384` (2 mentions)
- `CL:0008019` (1 mention)
- `UBERON:0004339` (1 mention)
- `UBERON:0002398` (1 mention)
- `NCIT:C17204` (1 mention)
- `NCIT:C51791` (1 mention)
- `NCIT:C15240` (1 mention)

34 of 74 terms resolved to a current term; the rest could not be looked up either way.
