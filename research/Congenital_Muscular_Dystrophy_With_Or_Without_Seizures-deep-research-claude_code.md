---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-26T16:11:34.116901'
end_time: '2026-12-26T16:16:44.784733'
duration_seconds: 310.67
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Congenital Muscular Dystrophy With or Without Seizures
  mondo_id: MONDO:0859336
  category: Genetic
  causal_genes: GOSR2
  omim_id: OMIM:620166
  synonyms: MYOS; GOSR2-related congenital muscular dystrophy; GOSR2-related CMD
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
  web_search_requests: 7
  num_turns: 15
  total_cost_usd: 0.966174645
  session_id: 5a59c876-5134-419f-b61a-eb8ff55aa9c4
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 87
  retrieval_calls: 85
  assistant_text_blocks: 1
citation_count: 10
reference_validation:
  total_references: 25
  verified: 25
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 8
  quotes_valid: 8
  relevance_assessed: 25
  on_topic: 16
  validator_version: 0.8.0
term_validation:
  total_terms: 50
  verified: 39
  not_found: 0
  obsolete: 0
  unverifiable: 11
  confabulation_rate: 0.0
  labels_checked: 39
  labels_matching: 39
  service_unreachable: 10
  obsolescence_unchecked: 15
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Congenital Muscular Dystrophy With or Without Seizures
- **MONDO ID:** MONDO:0859336 (if available)
- **Causal gene(s):** GOSR2
- **OMIM:** OMIM:620166
- **Synonyms:** MYOS; GOSR2-related congenital muscular dystrophy; GOSR2-related CMD
- **Category:** Genetic

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Congenital Muscular Dystrophy With or Without Seizures** covering all of the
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

# GOSR2-Related Congenital Muscular Dystrophy With or Without Seizures (MONDO:0859336; OMIM 620166): Research Report

**How I scoped this:** The report covers the disease identified by MONDO:0859336 (muscular dystrophy, congenital, with or without seizures) and OMIM 620166. Its causal gene is **GOSR2** (HGNC:4431), which encodes membrin, a SNARE protein of the cis-Golgi. Variants in the same gene also cause progressive myoclonic epilepsy 6 ("North Sea PME", OMIM 614018). I discuss that disorder only where it explains this one, because the two form a continuum.

**Source limits:**
- PubMed, OMIM, GTR and Orphanet pages could not be opened (cookie walls or CAPTCHAs). Bibliographic data and abstract content come from the Europe PMC REST API and from open-access full texts on PMC.
- Text in quotation marks was taken verbatim from retrieved abstracts or full texts. Everything else is paraphrase.
- I could not retrieve primary GOSR2 records from ClinVar, gnomAD, Orphanet, ICD or MeSH. Sections that depend on them say so.
- Every ontology identifier below was checked through the EBI OLS4 API in this session. The exception is HGNC:4431, which came from a GenCC gene URL ([GenCC](https://search.thegencc.org/genes/HGNC:4431)).

---

## 1. Disease Information

**Overview.** This disease is a rare autosomal recessive congenital muscular dystrophy caused by biallelic GOSR2 variants. It belongs to the dystroglycanopathies.
- **Onset and muscle findings:** Hypotonia and weakness start in infancy, with markedly raised creatine kinase (CK) and a dystrophic muscle biopsy. The biopsy shows reduced glycosylation of α-dystroglycan.
- **Seizures:** Many patients develop epilepsy in early childhood. It is often refractory and sometimes evolves into progressive myoclonus epilepsy (PME).
- **Key sources:**
  - Larson et al. 2018 concluded: "Recessive mutations in *TRAPPC11* and *GOSR2* are associated with congenital muscular dystrophy and hypoglycosylation of α-dystroglycan." (PMID 29855340; [PMC5984345](https://pmc.ncbi.nlm.nih.gov/articles/PMC5984345))
  - Henige et al. 2021 described the disorder as the severe end of a GOSR2 spectrum whose milder end is PME (paraphrase; PMID 33639315).

**Identifiers**

| Resource | Identifier | Source |
|---|---|---|
| MONDO | MONDO:0859336 (muscular dystrophy, congenital, with or without seizures) | OLS4 |
| OMIM | 620166 | [Genomics England PanelApp](https://panelapp.genomicsengland.co.uk/panels/207/gene/GOSR2) |
| MedGen/GTR concept | C5774274 | [GTR URL](https://ncbi.nlm.nih.gov/gtr/conditions/C5774274); the page itself could not be read |
| Parent MONDO class | MONDO:0019950 (congenital muscular dystrophy) | OLS4 |
| Orphanet, ICD-10/ICD-11, MeSH | Not retrieved | Not stated here |

**Synonyms:** GOSR2-related congenital muscular dystrophy; GOSR2-related CMD; MYOS (as supplied). I found no source using "MYOS".

**Evidence base.** All information comes from individual-patient case reports (fewer than 10 CMD-range patients) plus aggregated curation resources such as PanelApp and GenCC. There are no EHR cohorts or registries.

**How established the gene–disease link is:**
- Genomics England PanelApp lists GOSR2 as green (high evidence) for OMIM 620166, with biallelic inheritance ([PanelApp](https://panelapp.genomicsengland.co.uk/panels/207/gene/GOSR2)).
- GenCC classifies the CMD association as **limited**. By contrast, the association with PME6 is classified as strong ([GenCC](https://search.thegencc.org/genes/HGNC:4431)).

## 2. Etiology

**Causal factor.** The cause is biallelic germline GOSR2 variants that reduce function.
- **The recurrent founder allele:** Every CMD-range patient reported so far is compound heterozygous for c.430G>T (p.Gly144Trp). This is the founder allele that, when homozygous, causes the milder North Sea PME.
- **The second allele:** It is a more severe allele, usually near the N-terminus:
  - c.2T>G (p.Met1?, start loss), in Larson 2018 (PMID 29855340)
  - c.82C>T (p.Gln28Ter), in Henige 2021 (PMID 33639315)
  - c.336+1G>A (splice donor), in Tsai et al. 2013, a Neuromuscular Disorders abstract with no PMID, cited in [PMC11259530](https://pmc.ncbi.nlm.nih.gov/articles/PMC11259530)
  - c.22dup (p.Thr8fs), in Arroyo 2024 (PMID 39035823)
- **Supporting observation:** Hentrich et al. 2023 note that the three α-dystroglycanopathy patients known to them carried the founder variant together with a second N-terminal variant (PMID 37895210; [PMC10606070](https://pmc.ncbi.nlm.nih.gov/articles/PMC10606070)).

**Inferred model (not demonstrated experimentally).** Pairing a partly functional allele (G144W) with a probable null allele leaves less residual membrin than G144W homozygosity does. That lower level would expose muscle as well as nervous system to the defect.

**Risk factors:**
- **Genetic:** Carrier parents (25% recurrence risk) and ancestry carrying the North Sea founder haplotype (PMID 21549339; PMID 23449775).
- **Environmental:** None are known to cause the disease. In the related North Sea PME, myoclonus worsens with fever, illness, heat, emotion, stress, noise and flashing light (PMID 32105965, paraphrase). Glial membrin knockdown in *Drosophila* causes heat-sensitive seizures (Lambrechts et al. 2019, PMID 31682953, as cited in PMC11259530). These are triggers of symptoms, not causes of the disease.

**Protective factors and gene–environment interactions:** None documented. CTD and GWAS sources hold nothing relevant to this ultra-rare disorder.

## 3. Phenotypes

Frequencies use the core reported CMD cohort, which I estimate at about 5 patients:
- 2 sisters in Larson 2018 (PMID 29855340)
- 1 patient in Henige 2021 (PMID 33639315)
- 1 patient in Tsai 2013 (abstract only)
- 1 patient in Arroyo 2024 (PMID 39035823)
- One milder, later-onset myopathy case is described separately (Stemmerik et al. 2021, PMID 34167170).

These are case-level counts, not population frequencies.

| Phenotype | HPO term | Onset / course | Frequency (case-based) | Evidence |
|---|---|---|---|---|
| Congenital/infantile hypotonia | HP:0001290 (Generalized hypotonia) | Birth to 6 months; persistent | 4/4 with detailed reports | PMID 29855340; PMID 33639315; PMID 39035823 |
| Raised serum CK (1,760 to about 5,000 U/L; 3,428 U/L) | No exact HPO match found in OLS (searched "Elevated circulating creatine kinase concentration") | Infancy; persistent | 4/4 | PMID 29855340; PMID 39035823; PMID 33639315 |
| Progressive generalized weakness, no antigravity strength | HP:0003324 (Generalized muscle weakness) | Infancy; progressive | 3/3 described | PMID 29855340; PMID 39035823 |
| Low muscle bulk | HP:0003199 (Decreased muscle mass) | Childhood | 2/2 (Larson sisters) | PMID 29855340 |
| Myopathic face | HP:0002058 (Myopathic facies) | Childhood | 1 | PMID 29855340 |
| Areflexia | HP:0001284 (Areflexia) | Infancy | 2 (Larson subject 2; Arroyo) | PMID 29855340; PMID 39035823 |
| Seizures (any type) | HP:0001250 (Seizure) | 20 months to 2.5 years | 4/5 (Larson ×2, Tsai, Arroyo); Henige's patient had none reported at 22 months | PMC5984345; PMC11259530 |
| Absence seizures | HP:0002121 (Generalized non-motor (absence) seizure) | 2 years | 1 | PMID 29855340 |
| Focal seizures, later generalized and refractory | HP:0007359 (Focal-onset seizure) | 2.5 years | 1 | PMID 29855340 |
| Myoclonus / progressive myoclonus epilepsy phenotype | HP:0001336 (Myoclonus) | About 2 years | 1 (Arroyo) | PMID 39035823 |
| Cognitive decline | HP:0034332 (Cognitive regression) | Early childhood | 1 | PMID 39035823 |
| Nystagmus (fine) | HP:0000639 (Nystagmus) | Childhood | 1 | PMID 29855340 |
| Club foot at birth | HP:0001762 (Talipes equinovarus) | Congenital | 1 | PMID 39035823 |
| Adducted thumbs | HP:0001181 (Adducted thumb) | 6 months | 1 | PMID 39035823 |
| Feeding difficulties | HP:0011968 (Feeding difficulties) | Neonatal | 1 | PMID 39035823 |
| Scoliosis | HP:0002650 (Scoliosis) | Childhood | 1 CMD case; also a core feature of North Sea PME | PMID 39035823; PMID 23449775 |
| Diffuse brain volume loss | HP:0002059 (Cerebral atrophy) | Childhood | 1 | PMID 29855340 |
| Ventricular enlargement | HP:0002119 (Ventriculomegaly) | Infancy/childhood | 2 | PMID 29855340; PMID 39035823 |
| Mildly delayed myelination | HP:0002188 (Delayed CNS myelination) | Infancy | 1 | PMID 39035823 |
| Respiratory failure (cause of death) | HP:0002093 (Respiratory insufficiency) | 5 years | 1 | PMID 29855340 |
| Dystrophic biopsy with necrosis and regeneration | HP:0003713 (Muscle fiber necrosis) | Infancy | All patients biopsied | PMID 29855340; PMID 39035823 |
| Global developmental delay / never sat independently | HP:0001263 (Global developmental delay) | Infancy | Several | PMID 39035823 |

**Abstract quotes:**
- Larson 2018: "Both siblings displayed hypotonia, muscle weakness, low muscle bulk, and elevated creatine kinase levels." (PMC5984345)
- Arroyo 2024: "To our knowledge, this is a novel case of compound heterozygous variants in *GOSR2* associated with both CMD and PME phenotypes." (PMC11259530)

**Milder myopathy variant.** Stemmerik et al. 2021 used muscle MRI in a compound heterozygous patient with later onset. Most shoulder-girdle, abdominal, paraspinal, gluteal and thigh muscles were almost entirely replaced by fat, while lower-leg muscles were nearly spared (PMID 34167170, paraphrase).

**Quality of life.** No formal QoL instruments (EQ-5D, SF-36, PedsQL) have been reported. Qualitatively, the burden is high:
- non-ambulant or never sitting independently
- drug-resistant epilepsy
- cognitive decline
- respiratory failure

## 4. Genetic/Molecular Information

**Gene.** GOSR2 (golgi SNAP receptor complex member 2), HGNC:4431, encodes membrin, a Qb-SNARE.
- Corbett 2011 title: "A mutation in the Golgi Qb-SNARE gene GOSR2 causes progressive myoclonus epilepsy with early ataxia" (PMID 21549339; [PMC3146720](https://pmc.ncbi.nlm.nih.gov/articles/PMC3146720)).
- The OMIM gene MIM number was not retrieved.

**Reported variants in the CMD phenotype**

| Variant | Type | Classification / notes | Source |
|---|---|---|---|
| c.430G>T p.(Gly144Trp) | Missense in the SNARE domain | Pathogenic founder allele; ExAC frequency 5/121,408 alleles | PMID 29855340; PMID 21549339 |
| c.2T>G (start loss; Larson predicted that an alternative start would remove 18 N-terminal amino acids) | Initiation codon | Presumed pathogenic; ExAC 1/18,808 | PMID 29855340 |
| c.82C>T p.(Gln28Ter) | Nonsense | Reported as pathogenic | PMID 33639315 |
| c.336+1G>A | Canonical splice donor (SpliceAI 0.99) | Pathogenic; seen with CMD (Tsai 2013) and with PME (Hentrich 2023) | PMC11259530; PMID 37895210 |
| c.22dup p.(Thr8fs) (NM_001321133.1) | Frameshift | Pathogenic by ACMG criteria per the authors | PMID 39035823 |

**Alleles reported only in the PME range, for context:**
- c.491_493delAGA (Praschberger 2015)
- p.Lys164del (2018)
- c.364G>A p.(Glu122Lys), reclassified as likely pathogenic (Hentrich 2023, PMID 37895210)

**Variant characteristics:**
- **Origin:** All variants are germline and inherited in trans from carrier parents. No somatic or de novo cases are reported.
- **Functional consequence:** Loss of function. Corbett 2011 showed that G144W is a loss-of-function allele: the mutant protein fails to reach the cis-Golgi (PMID 21549339, paraphrase).
- **Graded loss:** Praschberger 2017 found that PME mutations "cause partial reductions in SNARE-mediated membrane fusion" (PMID 28978487; [PMC5640804](https://pmc.ncbi.nlm.nih.gov/articles/PMC5640804)).
- **Supporting genotype–phenotype logic:** The CMD alleles (start loss, nonsense, frameshift, canonical splice) point to a null second allele.

**Not available:**
- ClinVar and ClinGen classifications for each variant (not retrieved)
- gnomAD frequencies beyond the ExAC figures above (not retrieved)

**Modifier genes, epigenetics, chromosomal abnormalities:** None reported. Arroyo's patient had a normal karyotype (PMID 39035823).

## 5. Environmental Information

There are no known environmental, lifestyle or infectious causes. Fever, illness and heat worsen myoclonus in the allelic PME (PMID 32105965). One North Sea PME patient (Hentrich 2023) had her first generalized tonic-clonic seizure during an infection (PMID 37895210). Infection is therefore a reasonable seizure trigger to manage, by inference.

## 6. Mechanism / Pathophysiology

**Causal chain**

1. **Biallelic GOSR2 variants** (G144W in trans with a probable null N-terminal allele) **lead to** reduced amount and function of membrin. *Demonstrated for G144W (PMID 21549339; PMID 28978487). Reduced dosage from the null allele is inferred from variant type.*
2. **Reduced membrin leads to** failure of membrin to localize to the cis-Golgi and to drive SNARE-mediated fusion of ER-derived vesicles. *Demonstrated in cells, yeast (Bos1 orthologue) and in vitro fusion assays (PMID 21549339; PMID 28978487).*
3. **Impaired ER-to-Golgi trafficking results in** abnormal Golgi processing of secretory and membrane glycoproteins. *Inferred for patient muscle.* Larson's fibroblast assays with two model cargo proteins showed no transport defect (PMID 29855340). The trafficking defect may therefore be tissue-specific or below the assays' sensitivity.
4. **The mechanism then branches:**
   - **4a. Muscle branch:** Abnormal Golgi processing **leads to** hypoglycosylation of α-dystroglycan, shown by immunofluorescence and western blot in patient muscle (PMID 29855340). The steps linking the Golgi defect to failed O-mannosyl glycan (matriglycan) synthesis are *inferred*.
     - Hypoglycosylated α-dystroglycan **results in** a weaker link between the sarcolemma and the extracellular matrix (laminin-binding loss; *inferred from dystroglycanopathy biology, not tested in GOSR2 tissue*).
     - This **leads to** muscle-fiber necrosis, regeneration and fibrofatty replacement, seen on biopsy (PMID 39035823; PMID 29855340) and on MRI (PMID 34167170).
     - The clinical result is hypotonia, progressive weakness, high CK, scoliosis and respiratory failure.
     - A secondary finding is mitochondrial proliferation with enlarged mitochondria (PMID 39035823). Whether it is secondary or contributes to disease is unknown.
   - **4b. Neural branch:** Partial loss of Golgi SNARE fusion **leads to** impaired dendritic growth, fragmentation of the presynaptic cytoskeleton, transsynaptic instability and hyperactive neurotransmission. *Demonstrated in Drosophila (PMID 28978487).* Glial dysfunction contributes heat-sensitive seizures in flies (PMID 31682953).
     - These changes **result in** cortical hyperexcitability: occipital spike-and-wave discharges, photosensitivity and myoclonus. In humans this is correlative (PMID 29855340; PMID 39035823).
     - The clinical result is seizures and PME. Progressive neuronal dysfunction results in cognitive decline and cerebral volume loss (PMID 29855340).

**Why the brain is vulnerable.** Praschberger 2017 notes that it was unclear how mutations in the ubiquitous membrin cause a disorder confined to the nervous system. They proposed that developing neurons place "stringent secretory pathway demands" on the Golgi (PMID 28978487). The CMD phenotype suggests that muscle glycosylation becomes rate-limiting once residual membrin falls further (inference).

**Checklist summary:**
- **Upstream:** Membrin dosage and fusion activity.
- **Midstream:** Golgi trafficking and glycosylation.
- **Downstream:**
  - in muscle: membrane fragility and degeneration
  - in brain: synaptic dysfunction
- **Not involved / not studied:**
  - no immune or autoimmune role
  - no metabolomic, transcriptomic, proteomic, single-cell or CRISPR-screen data specific to this disorder were found

**GO terms:**
- GO:0006888 (endoplasmic reticulum to Golgi vesicle-mediated transport)
- GO:0048280 (vesicle fusion with Golgi apparatus)
- GO:0031201 (SNARE complex)
- GO:0006493 (protein O-linked glycosylation); its relevance to α-dystroglycan is inferred
- GO:0048813 (dendrite morphogenesis); from the fly model

**CL terms:**
- CL:0008002 (skeletal muscle fiber)
- CL:0000540 (neuron)
- CL:0000057 (fibroblast); patient cell studies

## 7. Anatomical Structures Affected

**Organs and body systems:**
- **Primary organs:**
  - skeletal muscle: UBERON:0001134 (skeletal muscle tissue)
  - brain: UBERON:0000955 (brain)
  - cortex: UBERON:0000956 (cerebral cortex); occipital EEG focus, cortical myoclonus
- **Body systems:** Neuromuscular, central nervous and respiratory (secondary respiratory failure; diaphragm involvement is inferred: UBERON:0001103 (diaphragm)), and skeletal (scoliosis, club foot).
- **Muscle distribution in the milder case:** Severe involvement of axial, shoulder-girdle, gluteal and thigh muscles, with the lower legs spared (PMID 34167170).
- **Heart:** Arroyo's patient had a normal echocardiogram and ECG (PMID 39035823). Cardiac involvement has not been reported.

**Subcellular level:**
- GO:0005801 (cis-Golgi network)
- GO:0000139 (Golgi membrane)
- GO:0031201 (SNARE complex)
- Sarcolemma and extracellular matrix, through α-dystroglycan (no OLS lookup done)

**Laterality:** Bilateral and symmetric. Arroyo's EEG showed right-sided predominance (PMID 39035823).

## 8. Temporal Development

- **Onset:** Congenital to infantile (birth to 6 months), insidious. Signs at onset include club foot and feeding difficulty at birth, then hypotonia (PMID 39035823; PMID 29855340).
- **Seizure onset:** 20 months to 2.5 years. Tsai 2013 reported 28 months (PMC11259530).
- **Course:** Chronic and progressive, lifelong:
  - Larson subject 2 progressed steadily and had no antigravity strength by 4 years 9 months (PMID 29855340).
  - Epilepsy became refractory, and the PME phenotype added cognitive decline (PMID 39035823).
- **Remission:** No spontaneous remission is reported. Seizures partly improved on treatment, including the ketogenic diet (PMID 39035823).
- **Critical period:** Infancy and early childhood, when motor milestones and seizure onset occur.
- **Disease staging:** No formal staging exists.

## 9. Inheritance and Population

- **Inheritance:** Autosomal recessive, HP:0000007 (Autosomal recessive inheritance) ([PanelApp](https://panelapp.genomicsengland.co.uk/panels/207/gene/GOSR2)). All CMD cases are compound heterozygous.
- **Prevalence and incidence:** Unknown. Five or fewer CMD-range cases have been published worldwide. The broader GOSR2 literature reviewed by Hentrich 2023 tabulates 44 cases, mostly PME (PMID 37895210).
- **Founder effect:** c.430G>T sits on a shared founder haplotype, "most likely of European ancestry", around the North Sea (PMID 21549339; PMID 23449775).
- **Patient origins:** The reported CMD patients are from the USA (Larson, Henige, Arroyo).
- **Penetrance and expressivity:**
  - Penetrance of biallelic genotypes appears complete.
  - Expressivity is highly variable across the allelic spectrum: PME (G144W homozygous), then late-onset myopathy (PMID 34167170), then severe CMD with refractory epilepsy.
  - Variability also appears within one sibship: one Larson sister had absence seizures and a normal MRI, while the other had refractory focal seizures and cerebral atrophy (PMID 29855340).
- **Not observed or not reported:**
  - anticipation (not expected)
  - germline mosaicism
  - consanguinity
- **Carrier frequency:** Not established. ExAC frequency of c.430G>T was 5/121,408 alleles (PMID 29855340).
- **Sex ratio:** The reported CMD patients are female (Larson sisters, Henige, Arroyo). The numbers are far too small to infer any sex bias.

## 10. Diagnostics

- **Laboratory:** Serum CK is raised, often thousands of U/L: 1,760 to about 5,000 (PMID 29855340) and 3,428 (PMID 39035823).
- **Muscle biopsy:**
  - dystrophic pattern: fiber-size variation, necrosis and regeneration, fibrofatty replacement
  - reduced glycosylated α-dystroglycan on immunofluorescence or western blot, which is the key pointer to a dystroglycanopathy (PMID 29855340)
  - possible secondary mitochondrial proliferation on trichrome and EM (PMID 39035823)
- **Imaging:**
  - Brain MRI may be normal (PMID 29855340) or show ventriculomegaly, delayed myelination or diffuse atrophy (PMID 29855340; PMID 39035823).
  - Muscle MRI shows a pattern of fatty replacement (PMID 34167170).
  - The structural brain malformations typical of severe dystroglycanopathies have **not** been reported. This is a useful distinguishing point, observed rather than formally evaluated.
- **EEG:**
  - Larson: occipital spike-and-wave runs worsened by photic stimulation (PMID 29855340).
  - Arroyo: occipital intermittent rhythmic delta activity, right-predominant (PMID 39035823).
- **Other tests:** Echocardiogram and ECG were normal in one patient (PMID 39035823).
- **Genetic testing:**
  - Whole exome sequencing, NCIT:C101295 (Whole Exome Sequencing), made the diagnosis in published cases (PMID 33639315; PMID 39035823).
  - GOSR2 is on CMD and paediatric myopathy panels: Genomics England PanelApp panel 207, and PanelApp Australia's paediatric muscular dystrophy and myopathy panel ([PanelApp AUS](https://panelapp-aus.org/panels/141/gene/GOSR2/)). It is also on the Prepair 1000+ reproductive carrier panel ([PanelApp AUS](https://panelapp-aus.org/panels/3861/gene/GOSR2/)).
  - Karyotype, mitochondrial genome and TK2 testing were negative but were used to exclude other diagnoses (PMID 39035823).
  - CMA, FISH and repeat-expansion testing are not relevant to diagnosis.
  - Larson et al. recommend that these genes be considered in the evaluation of CMD and dystroglycanopathy (PMID 29855340).
- **Omics diagnostics:** None reported.
- **Differential diagnosis** (my clinical reasoning, not drawn from a retrieved guideline):
  - other dystroglycanopathies (for example FKRP, POMT1/2, FKTN), which often have brain or eye malformations
  - TRAPPC11-related muscular dystrophy, which has liver and eye involvement and CK up to 19,000 (PMID 29855340)
  - mitochondrial myopathy and TK2 deficiency (excluded in PMID 39035823)
  - other progressive myoclonus epilepsies
- **Standardized criteria and screening:** None. There is no newborn screening. Carrier screening is available through expanded panels.

## 11. Outcome/Prognosis

- **Mortality:** One of the roughly 5 CMD patients died of respiratory failure at 5 years (PMID 29855340). The others were alive at last report, all of them young children.
- **Comparison with the allelic PME:** North Sea PME ends in wheelchair dependence, and 4 of 12 patients had died by their early thirties (PMID 23449775, paraphrase). The CMD form is more severe.
- **Morbidity:**
  - Patients do not achieve independent sitting or ambulation (PMID 39035823).
  - Epilepsy is refractory (PMID 29855340).
  - Patients develop scoliosis and cognitive decline.
- **Prognostic factors (inferred):**
  - a null second allele carries a worse prognosis than G144W homozygosity
  - early seizure onset
  - respiratory involvement
- **Not established:** Survival statistics, QoL measures and prognostic biomarkers.

## 12. Treatment

No disease-modifying therapy exists, and management is supportive.
- **Antiseizure medication:**
  - Levetiracetam, NCIT:C47581 (Levetiracetam) / CHEBI:6437 (levetiracetam), gave good initial control.
  - Topiramate, NCIT:C47764 (Topiramate) / CHEBI:63631 (topiramate), was added when seizures continued.
  - Source: PMID 39035823.
- **Diet:** The ketogenic diet, NCIT:C173168 (Ketogenic Diet), started at age 3, improved seizure control (PMID 39035823). In North Sea PME, a modified Atkins diet has been reported (van Egmond 2017, PMID 28719, cited in PMC11259530).
- **Supportive and rehabilitative care** (standard CMD practice; no GOSR2-specific guideline):
  - Physical therapy, NCIT:C15302 (Physical Therapy)
  - scoliosis surveillance and orthopaedic care
  - respiratory monitoring and support
  - nutritional and feeding support
- **Gene, RNA, cell and targeted therapies:** None reported.
- **Clinical trials:** I identified none. ClinicalTrials.gov was not searched directly.
- **Pharmacogenomics:** None reported.

## 13. Prevention

- **Primary prevention:** No primary prevention exists. Genetic counseling, NCIT:C15240 (Genetic Counseling), is the main tool:
  - 25% recurrence risk for carrier parents
  - carrier testing of relatives
  - prenatal or preimplantation testing once both familial variants are known
  - GOSR2 is included on an expanded reproductive carrier panel ([PanelApp AUS Prepair](https://panelapp-aus.org/panels/3861/gene/GOSR2/))
- **Tertiary prevention** (inferred from general CMD and PME care):
  - respiratory and scoliosis surveillance
  - avoiding seizure triggers such as fever, infection and heat (PMID 32105965)
- **Vaccination:** None specific to this disease.

## 14. Other Species / Natural Disease

- **Naturally occurring disease:** No GOSR2 disease in animals was identified. OMIA was not queried successfully.
- **Orthologues:** Membrin is conserved down to yeast, where the orthologue is Bos1 in *Saccharomyces cerevisiae*, NCBITaxon:4932 (Saccharomyces cerevisiae). The PME-linked mutations were introduced at the equivalent Bos1 residues (G176W/D196del) (PMID 28978487).
- **Fly orthologue:** *Drosophila melanogaster*, NCBITaxon:7227 (Drosophila melanogaster), has a membrin orthologue (PMID 28978487).
- **Not retrieved:** NCBI Gene IDs for the orthologues.
- **Zoonotic potential:** Not applicable.

## 15. Model Organisms

| Model | Type | Findings | Relevance to the human disease |
|---|---|---|---|
| *S. cerevisiae* Bos1 with patient-equivalent mutations | Knock-in / complementation | Partial loss of function; reduced SNARE fusion | Establishes graded loss of function (PMID 28978487; Corbett 2011, PMID 21549339) |
| In vitro reconstituted SNARE fusion | Biochemical | "partial reductions in SNARE-mediated membrane fusion" | Mechanistic (PMID 28978487) |
| *Drosophila* membrin mutants and knock-in of patient alleles | Genetic | "profoundly impair dendritic growth"; fragmented presynaptic cytoskeleton; hyperactive neurotransmission | Recapitulates the neural/PME branch (PMID 28978487) |
| *Drosophila* glial membrin knockdown | Tissue-specific RNAi | Heat-sensitive seizures | Seizure and trigger biology (PMID 31682953, as cited) |
| Patient fibroblasts | Primary cells | No cargo transport defect detected | A limitation: fibroblasts may not reveal the defect (PMID 29855340) |

**Model limitations:**
- No muscle phenotype or α-dystroglycan glycosylation readout has been reported in any model.
- I found no mouse model. MGI and IMPC were not queried successfully. *Mus musculus*, NCBITaxon:10090 (Mus musculus), has not been reported as a model in the retrieved literature.
- No zebrafish or iPSC-derived muscle model was found.

---

### Key References (as retrieved)
- Larson AA et al. *Skelet Muscle* 2018;8:17. PMID 29855340. doi:10.1186/s13395-018-0163-0
- Henige H, Kaur S, Pappas K. *Eur J Med Genet* 2021;64:104184. PMID 33639315. doi:10.1016/j.ejmg.2021.104184
- Stemmerik MG et al. *Hum Mutat* 2021;42:1101–1106. PMID 34167170. doi:10.1002/humu.24247
- Arroyo MS et al. *Neurol Genet* 2024;10:e200177. PMID 39035823. doi:10.1212/NXG.0000000000200177
- Hentrich L et al. *Genes* 2023;14:1860. PMID 37895210. doi:10.3390/genes14101860
- Corbett MA et al. *Am J Hum Genet* 2011;88:657–663. PMID 21549339. doi:10.1016/j.ajhg.2011.04.011
- Boissé Lomax L et al. *Brain* 2013;136:1146–1154. PMID 23449775. doi:10.1093/brain/awt021
- Polet SS et al. *Parkinsonism Relat Disord* 2020;72:44–48. PMID 32105965. doi:10.1016/j.parkreldis.2020.02.005
- Praschberger R et al. *Cell Rep* 2017;21:97–109. PMID 28978487. doi:10.1016/j.celrep.2017.09.004
- Curation resources: [Genomics England PanelApp](https://panelapp.genomicsengland.co.uk/panels/207/gene/GOSR2), [PanelApp Australia](https://panelapp-aus.org/panels/141/gene/GOSR2/), [GenCC](https://search.thegencc.org/genes/HGNC:4431)

**Correction to Section 12:** The van Egmond 2017 citation should read **PMID 28264719** (*Orphanet J Rare Dis*), as given in the reference list of PMC11259530. The "28719" printed in Section 12 is a typo.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 25 |
| Resolved | 25 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 8 |
| Quoted claims found in source | 8 |
| Quoted claims **not** found in source | 0 |
| References weighed for topical relevance | 25 |
| On topic | 16 |
| Off topic | 0 |

All extracted references resolved successfully.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 50 |
| Resolved | 39 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 11 |
| Terms whose name was checked | 39 |
| Terms named correctly | 39 |
| Terms named as a **different** term | 0 |

### Terms the ontology service could not be reached for

10 term(s) could not be checked because the ontology service was unreachable (a timeout, 5xx, 408 or 429), not because anything looks wrong with them. Re-run when the service is reachable -- the label cache resumes, so only the unresolved terms are retried:

- `MONDO:0019950` (1 mention)
- `HP:0002121` (1 mention)
- `HP:0001762` (1 mention)
- `HP:0002650` (1 mention)
- `HP:0002059` (1 mention)
- `HP:0003713` (1 mention)
- `GO:0006888` (1 mention)
- `GO:0048813` (1 mention)
- `CL:0000057` (1 mention)
- `NCIT:C173168` (1 mention)

### Terms whose obsolescence could not be checked

15 term(s) resolved, so they exist, but the ontology service was unreachable for the deprecation check -- treat their obsolescence as unknown rather than clean, and re-run to confirm:

- `HP:0003324` (1 mention)
- `HP:0003199` (1 mention)
- `HP:0002058` (1 mention)
- `HP:0000639` (1 mention)
- `HP:0011968` (1 mention)
- `HP:0002119` (1 mention)
- `GO:0048280` (1 mention)
- `GO:0006493` (1 mention)
- `UBERON:0000955` (1 mention)
- `GO:0000139` (1 mention)
- `HP:0000007` (1 mention)
- `NCIT:C15302` (1 mention)
- `NCIT:C15240` (1 mention)
- `NCBITaxon:7227` (1 mention)
- `NCBITaxon:10090` (1 mention)

39 of 50 terms resolved to a current term; the rest could not be looked up either way.