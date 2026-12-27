---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: true
start_time: '2026-12-05T01:58:08.528795'
end_time: '2026-12-05T01:58:08.533267'
duration_seconds: 0.0
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Hypomyelinating Leukodystrophy 25
  mondo_id: MONDO:0859378
  category: Mendelian
  causal_genes: TMEM163
  omim_id: OMIM:620243
  synonyms: HLD25; TMEM163-related hypomyelinating leukodystrophy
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
  num_turns: 19
  total_cost_usd: 1.0454500450000002
  session_id: beb48e7c-d8b4-471e-b528-1a189a8ace77
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 30
  retrieval_calls: 28
  assistant_text_blocks: 2
citation_count: 10
reference_validation:
  total_references: 13
  verified: 13
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  relevance_assessed: 13
  on_topic: 8
  validator_version: 0.8.0
term_validation:
  total_terms: 5
  verified: 4
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  unresolvable_prefixes:
  - OMIM
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Hypomyelinating Leukodystrophy 25
- **MONDO ID:** MONDO:0859378 (if available)
- **Causal gene(s):** TMEM163
- **OMIM:** OMIM:620243
- **Synonyms:** HLD25; TMEM163-related hypomyelinating leukodystrophy
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Hypomyelinating Leukodystrophy 25** covering all of the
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

Still researching: I have the main Brain 2022 study, and I'm now getting the Cells 2022 functional/zebrafish paper and the identifier records.

# Hypomyelinating Leukodystrophy 25 (HLD25; TMEM163-related): research report

**How I scoped this report.** It covers the disease with MONDO:0859378 / OMIM:620243, caused by heterozygous variants in **TMEM163** (transmembrane protein 163; NCBI Gene 81615; chromosome 2q21.3). It does not cover the other numbered HLDs, which are caused by different genes.

**What I could and could not read:**
- **Full text read:** the founding *Brain* 2022 paper (PMID 35953447, PMC10200305). About 40% of the article text came through truncated, so the late Discussion and the supplements were not read.
- **Abstract level only:** the *Cells* 2022 paper (PMID 35455965). I got its abstract through ZFIN, PMC figure pages and search snippets. PMC, MDPI and PubMed all blocked automated access, so I could not read its patient clinical tables.
- **Not reachable:** ClinVar, gnomAD, Orphanet and HPO, because the shell tools were not permitted.

Ontology terms below are therefore given as **labels only, with no numeric IDs**. I did not retrieve the IDs, so they need to be checked before entry. The exceptions are MedGen CUIs and the DOID and MONDO IDs, which I did retrieve.

---

## 1. Disease information

**Overview.** HLD25 is a very rare early-onset hypomyelinating leukodystrophy caused by heterozygous variants in *TMEM163*. Most are de novo missense variants. TMEM163 is a zinc efflux transporter, and in the brain it is enriched in newly myelinating oligodendrocytes.

At first the disease looks like Pelizaeus–Merzbacher disease (PMD): congenital or early-infantile nystagmus, hypotonia, developmental delay and diffuse hypomyelination on MRI. Unlike most HLDs, several patients **improve over time**, both clinically and on MRI.

The MedGen/OMIM-derived definition reads: *"Hypomyelinating leukodystrophy-25 (HLD25) is an autosomal dominant disorder characterized by horizontal nystagmus"*. It goes on to say that hypotonia and global developmental delay appear soon after birth or in infancy. Most patients improve gradually and the nystagmus resolves in early childhood, but severity varies, and some keep ataxia or intellectual disability. Hypomyelination on imaging may also improve (MedGen 1840911, https://www.ncbi.nlm.nih.gov/medgen/1840911).

**Identifiers**

| Resource | ID | Status |
|---|---|---|
| OMIM | 620243 | retrieved |
| MONDO | MONDO:0859378, labelled "leukodystrophy, hypomyelinating, 25"; OLS returned no definition | retrieved |
| Disease Ontology | DOID:0070401, "hypomyelinating leukodystrophy 25"; is_a DOID:0060786 (hypomyelinating leukodystrophy) and DOID:0050736 (autosomal dominant disease) | retrieved |
| MedGen | UID 1840911; CUI C5830275 | retrieved |
| Orphanet | No HLD25-specific ORPHA code found. It is probably classified under a broader hypomyelinating leukodystrophy grouping, but that is not verified. | not found |
| ICD-10 / ICD-11 / MeSH | No disease-specific codes. General leukodystrophy codes would apply (ICD-10 E75.2x range), but I did not verify this. | not retrieved |

One discrepancy: MedGen's "Molecular resources" section links OMIM 618978 instead of 620243. I did not resolve which entry that is.

**Synonyms:** HLD25; leukodystrophy, hypomyelinating, 25; TMEM163-related hypomyelinating leukodystrophy.

**Data source type:** All knowledge comes from aggregated case reports, about 7 individuals in 6 families across two 2022 papers. There are no EHR or registry data.

## 2. Etiology

- **Causal factors:** The disease is genetic, caused by heterozygous missense variants in *TMEM163*.
  - do Rosario et al. (2022) describe *"three distinct heterozygous missense variants"* in four families, with two unrelated individuals sharing the same de novo variant (PMID 35953447; DOI 10.1093/brain/awac295).
  - Yan et al. (2022) report *"Two de novo heterozygous variants"* in *TMEM163*, p.(L76R) and p.(L76P), in two unrelated patients (PMID 35455965; DOI 10.3390/cells11081285).
- **Genetic risk factors:** The only known risk factor is carrying a pathogenic *TMEM163* variant. Recurrence risk depends on whether the variant is de novo or inherited (Family 4 shows that parental transmission happens).
- **Common-variant associations at the locus.** These are **not related to HLD25** and are given for context only:
  - Parkinson's disease GWAS signal rs6430538 near *ACMSD/TMEM163*. One PD GWAS table reported OR 0.88 and p = 9.1×10⁻²⁰ (search-level retrieval: https://www.frontiersin.org/journals/neuroscience/articles/10.3389/fnins.2024.1277187/full).
  - Type 2 diabetes locus rs998451 within *TMEM163* in Indians, OR 1.56, P = 6.3×10⁻¹² (PMID 23209189).
- **Environmental or protective factors:** None are known. No genetic modifiers or protective alleles have been reported.
- **Gene–environment interactions:** Not reported. A hypothesis follows from the mechanism, but nothing has been tested: zinc exposure or zinc dyshomeostasis could interact with impaired zinc efflux in oligodendrocyte-lineage cells.

## 3. Phenotypes

Frequencies below come from 5 carriers in do Rosario et al. (S1–S4 affected children, plus S5, the adult father of S4). Yan et al. state that patients presented with nystagmus, motor deficits and MRI hypomyelination; I could not obtain their detailed tables. HPO labels are given first; MedGen CUIs are those I retrieved from MedGen. Numeric HPO IDs were not retrieved.

| Phenotype (suggested HPO label) | Type | Onset | Frequency (do Rosario, n=4 affected children) | Course / notes |
|---|---|---|---|---|
| Nystagmus / horizontal nystagmus (C0028738) | Sign | Birth to 6 weeks | 4/4 | Resolved in 3/4: at 4 y (S1), 7 mo (S3), 12–18 mo (S4). Persisted in S2 at 7 y 7 m. |
| Hypotonia (C0026827) | Sign | Infancy | 3/4 | In S1, hypotonia later evolved to lower-limb hypertonia. |
| Global developmental delay (C0557874); mild GDD (C4012968) | Developmental | Infancy | 4/4 (S4 mild) | Improved in S1, S3 and S4. |
| Intellectual disability (moderate in S1; severe, C0036857, in S2) | Cognitive | Childhood | 2/4 | S3 had no ID. |
| Delayed ability to walk (C0241726) | Motor | Childhood | 3/4. S1 walked at 7 y; S4 at 1 y 6 m. | S2 non-ambulatory at 7 y. |
| Ataxic gait (C0751837) | Sign | Childhood | 2/4 | Persistent |
| Seizures (C0036572) | Sign | 4 mo to 3 y | 3/4. S4's was a single febrile seizure. | S1 and S2 were seizure-free by age 2 y. |
| Microcephaly (C4551563) | Physical | — | 2/4. S1 OFC −3.5 SD; S4 −2 SD. | — |
| Growth delay / low weight (C0456070) | Physical | — | S1: height −2 SD, weight −2.6 SD | — |
| Dystonia (C0013421) | Sign | — | 1/4 (S2) | Resolved |
| Optic atrophy / temporal optic disc pallor | Sign | — | 1/4 (S1) | — |
| Foveal hypoplasia | Sign | — | 1/4 (S2) | — |
| Delayed CNS myelination / hypomyelination (C4021758) | Imaging | Early infancy | 4/4 | Subtle myelin progression in S1 and S2 on serial MRI. |
| Thin corpus callosum | Imaging | — | 2/4 (S1, S2) | — |
| Dysarthria (C0013362), delayed language (C0454644), poor eye contact (C1445953), inattention (C0235198), blue sclerae (C0542514) | Various | — | Listed by MedGen/OMIM. Most likely from the Yan et al. cases, but I could not verify this. | — |

**Severity** varies widely. At one end is S2: non-ambulatory, severe ID, persistent nystagmus. At the other is the adult carrier S5, who has normal development, holds regular employment and shows only subtle white-matter signal changes.

**Quality of life:** No formal measures (EQ-5D, PedsQL) have been reported. The functional impact comes mainly from motor disability (non-ambulation, ataxia), intellectual disability and visual impairment.

## 4. Genetic and molecular information

- **Gene:** *TMEM163*, also known as SV31 and proposed as ZNT11/SLC30A11. NCBI Gene 81615; UniProt Q8TC26 (the AlphaFold model AF-Q8TC26-F1 was used in PMID 35953447). HGNC ID not retrieved. Reference transcript **NM_030923.5**.
- **Protein:** About 31.5 kDa, with six transmembrane domains. It belongs to the cation diffusion facilitator (CDF) family (PMID 35953447).

**Reported variants**

| Variant (NM_030923.5) | Protein | Inheritance | Source | Functional effect |
|---|---|---|---|---|
| c.227T>C | p.Leu76Pro | De novo in 3 unrelated individuals: S1 and S2 in Brain 2022, plus 1 in Cells 2022 | PMID 35953447; 35455965 | Reduced zinc efflux in HEK293 (Brain); *enhanced* efflux in HeLa (Cells) |
| c.227T>G | p.Leu76Arg | De novo | PMID 35455965 | Marked loss of zinc efflux |
| c.412C>T | p.Arg138Cys | De novo | PMID 35953447 | Reduced efflux |
| c.437A>G | p.His146Arg | Inherited from father (S5), who is mildly affected or subclinical | PMID 35953447 | Reduced efflux |

- **Location:** All variants hit highly conserved residues in cytoplasmic loops: L76 in loop 1, R138 and H146 in loop 2.
- **Population frequency:** *"These variants are absent in the gnomAD database"* (PMID 35953447). I did not query gnomAD directly.
- **In silico:** The variants were *"predicted to be damaging by multiple prediction tools"* (PMID 35953447).
- **Classification:** I did not retrieve ClinVar or ACMG classifications.
- **Origin:** All germline. No somatic involvement is known.
- **Functional class:** The variants are missense with impaired zinc efflux. do Rosario et al. propose they *"may also act in a dominant negative manner because TMEM163 was demonstrated to function as a dimer."* Haploinsufficiency has not been shown; no loss-of-function (truncating) cases have been reported. The L76P result conflicts between the two papers (reduced vs. enhanced efflux), which suggests that disturbed zinc flux in *either* direction may be pathogenic. This is unresolved.
- **Modifier genes, epigenetics, chromosomal abnormalities:** None reported.

## 5. Environmental information

No environmental, lifestyle or infectious factors are known. The disease is entirely genetic. Not applicable.

## 6. Mechanism and pathophysiology

**Causal chain**

1. A heterozygous missense variant in a cytoplasmic loop of TMEM163 (L76P/R, R138C, H146R) **leads to** a structurally altered transporter. Interactions with neighbouring residues were *predicted* in silico (HOPE/AlphaFold, PMID 35953447). Plasma-membrane localization is preserved: *"we did not observe any difference in localization between the WT and mutant constructs"* (PMID 35953447).
2. The altered transporter **results in** abnormal zinc efflux.
   - It was *demonstrated* in vitro: *"significant impairment in the ability to efflux zinc out of the cell"* (HEK293 cells, FluoZin-3 assay; PMID 35953447).
   - **Branch:** L76R reduced efflux while L76P enhanced it in HeLa cells (PMID 35455965).
   - The proposal that mutants poison wild-type subunits through dimerization (dominant negative) is *inferred* from dimer data (PMID 35953447). Escobar et al. 2022 report that TMEM163 homodimerizes and heterodimerizes with ZNT1–4 (search-level retrieval: https://doaj.org/article/4b0972654cf64204885dba8b890b9430).
3. Disturbed intracellular zinc in oligodendrocyte-lineage cells **leads to** reduced expression of myelin genes. *Plp1*, *Mbp* and *Cnp* mRNA were reduced in Oli-neu cells (in vitro, PMID 35953447).
4. It also **leads to** fewer oligodendrocyte processes and to apoptosis: more activated caspase-3 in Oli-neu cells, but not in HEK293 cells. The authors note *"OL lineage cells are uniquely susceptible"* (PMID 35953447).
   - In zebrafish, knockdown of tmem163a/b **results in** poor proliferation, elevated oligodendrocyte apoptosis, fewer oligodendrocytes and neurons, and a myelin deficit. Mutant human mRNAs *aggravated* the phenotype, while wild-type mRNA rescued it (in vivo, PMID 35455965).
5. Loss and dysfunction of oligodendrocytes during the developmental myelination window **results in** diffuse CNS hypomyelination on MRI. This is *inferred* from patient MRI together with the models.
6. Hypomyelination **leads to** nystagmus, hypotonia and evolving spasticity, ataxia and developmental delay. This is the clinical stage.
7. Partial catch-up myelination, possibly through compensatory zinc-handling mechanisms (*speculative*), **leads to** clinical improvement in many patients: nystagmus resolves and motor milestones are acquired. This is why the authors suggest a *"possibility of a non-progressive HLD."*

**A second possible pathway (hypothesis only).** TMEM163 interacts with TRPML1 (MCOLN1), and loss of TRPML1 causes mucolipidosis IV, which also features hypomyelination. do Rosario et al. propose that reduced TRPML1 activity contributes (PMID 35953447). This is untested.

**Checklist coverage**
- **Pathways:** zinc ion transmembrane transport and zinc homeostasis; myelination and oligodendrocyte differentiation.
- **Suggested GO labels:** zinc ion transmembrane transport; zinc ion export across plasma membrane; cellular zinc ion homeostasis; myelination; oligodendrocyte differentiation; apoptotic process.
- **Suggested CL labels:** oligodendrocyte; oligodendrocyte precursor cell; neuron.
- **Expression:** TMEM163 is highest in fetal astrocytes and newly myelinating oligodendrocytes (Brain RNA-seq data cited in PMID 35953447).
- **Immune involvement, metabolomics, transcriptomics, single-cell profiling, CRISPR screens:** none reported.

## 7. Anatomical structures affected

- **Organ and system level:** The brain and central nervous system are the primary targets. The visual system is also involved (nystagmus, optic pallor, foveal hypoplasia).
- **Suggested UBERON labels:** brain white matter; cerebral hemisphere white matter; cerebellar white matter; corpus callosum; middle cerebellar peduncle; optic radiation; pons; medulla oblongata; thalamus; retina (fovea).
- **Imaging pattern:** The hypomyelination is diffuse, supratentorial and infratentorial, bilateral and symmetric. On follow-up, S2 showed *"improved myelination in the thalamus, cerebral peduncles, pons and medulla"* and S1 showed *"minimal progression of myelination in the middle cerebellar peduncles, the cerebellar white matter and the optic radiation... and the corpus callosum was thin"* (PMID 35953447). No cerebellar atrophy has been described.
- **Cells:** oligodendrocytes, with possible involvement of neurons (zebrafish data).
- **Subcellular level:** In transfected cells TMEM163 localized to the plasma membrane and cytoplasm (PMID 35953447). In platelets it localizes to dense granules and late-endosome-like compartments (PMID 33513603). Suggested GO cellular component labels: plasma membrane; synaptic vesicle membrane; platelet dense granule.

## 8. Temporal development

- **Onset:** Neonatal to early infancy, from birth to 6 weeks for nystagmus. The insidious developmental presentation follows.
- **Course:** Atypical for an HLD. It is non-progressive or improving in most patients: *"S1, S3 and S4 improved clinically"*, with milestones gained and nystagmus resolving. S2 showed no improvement (PMID 35953447).
- **Duration:** Lifelong. The adult carrier at 29 years had only non-specific periventricular and peridentate T2 changes.
- **Critical period:** The developmental myelination window in infancy and early childhood. This is inferred, not shown.
- **Remission:** Spontaneous partial clinical and radiological improvement. No treatment-induced remission is known.

## 9. Inheritance and population

- **Inheritance:** Autosomal dominant. Most cases are de novo, and one family shows parent-to-child transmission (PMID 35953447; DOID:0070401; MedGen definition). One search-engine summary described MedGen as listing AR, but the live MedGen page I fetched says "autosomal dominant".
- **Penetrance and expressivity:** Expressivity is markedly variable. The H146R father (S5) is mildly affected or subclinical (nystagmus history unconfirmed, subtle white-matter changes), which suggests variable expressivity and possibly reduced penetrance.
- **Germline mosaicism:** Not assessed. The relevant passage in the Brain paper was in the portion I could not read in full.
- **Anticipation, founder effects, consanguinity, carrier frequency:** None reported. Not applicable for a mostly de novo dominant disorder.
- **Epidemiology:** No prevalence data. About 7 individuals in 6 families have been published, of Indian, US/European (Dutch, by author affiliations) and Chinese origin (PMIDs 35953447, 35455965). The two papers report 4 females and 2 males among the affected children, plus 1 male carrier. The Cells cohort's sexes were not retrieved.
- **Literature status:** Searches found no additional case series from 2023–2026.

## 10. Diagnostics

- **Imaging:** Brain MRI showing diffuse T2 hyperintense white matter with hypomyelination, with or without a thin corpus callosum. Serial MRI may show myelin progression.
- **Electrophysiology:** EEG was normal at 5 months in S1, with generalized epileptiform discharges at 5–6 years.
- **Laboratory tests or biomarkers:** None specific. No zinc biomarker has been validated.
- **Genetic testing:**
  - Trio exome sequencing was diagnostic in families 1, 2 and 4; proband-only exome in family 3. Family 2 was found through GeneMatcher (PMID 35953447). Trio WES was also used by Yan et al.
  - Leukodystrophy or hypomyelination panels should include *TMEM163*; inclusion on specific commercial panels was not verified.
  - Chromosomal microarray, karyotype, mtDNA and repeat-expansion testing have no role except to exclude other diagnoses.
- **Differential diagnosis:**
  - PMD (HLD1, *PLP1*, X-linked, usually progressive).
  - Pelizaeus–Merzbacher-like disease (*GJC2*).
  - Other transient or improving HLDs, such as HLD16 (*TMEM106B*) and HLD19 (*TMEM63A*, "infantile transient" HLD) (search-level: PMC11120763).
  - Mucolipidosis IV (*MCOLN1*).
  - Pol III-related leukodystrophy.
  - Delayed myelination from other causes.
  - Distinguishing features of HLD25: early nystagmus that resolves, clinical improvement, and a heterozygous *TMEM163* variant.
- **Screening:** No newborn or carrier screening exists. Cascade testing of parents is warranted, given the inherited H146R family.

## 11. Outcome and prognosis

- **Survival:** No deaths reported. The oldest known carrier is 29 years old. Life expectancy data are not available.
- **Morbidity:** Ranges from near-normal (S3: no ID, improving milestones; S5: employed adult) to severe (S2: non-ambulatory, severe ID).
- **Complications:** Epilepsy, which resolved by age 2 in reported cases; ataxia; visual impairment.
- **Prognostic factors:** Not established. The persistent-nystagmus, non-improving case (S2, L76P) had the worst outcome, but the same variant in S1 improved, so the genotype does not predict severity.
- **Prognostic biomarkers:** None.

## 12. Treatment

No disease-specific therapies, trials (no NCT records found), gene therapy or pharmacogenomic data exist. Management is supportive.

| Intervention | Rationale | Suggested NCIT label |
|---|---|---|
| Antiseizure medication | Infantile seizures (case-level use; specific drugs not reported) | Anticonvulsant agent |
| Physical therapy / occupational therapy | Hypotonia, ataxia, motor delay | Physical therapy; occupational therapy |
| Speech and language therapy | Language delay, dysarthria | Speech therapy |
| Ophthalmologic and low-vision care | Nystagmus, optic pallor, foveal hypoplasia | Ophthalmologic examination |
| Developmental and educational support | Intellectual disability | — |

Modulating zinc homeostasis is a theoretical target suggested by the mechanism. It has not been tested and should not be presented as a therapy.

## 13. Prevention

- **Primary prevention:** Not applicable.
- **Genetic counselling:**
  - De novo cases have a low recurrence risk. Germline mosaicism cannot be excluded, but it has not been studied.
  - Children of an affected or carrier individual have a 50% risk, with variable expressivity.
- **Reproductive options:** Prenatal or preimplantation testing is possible once the familial variant is known. Clinical guidelines are not established.
- **Tertiary prevention:** Seizure control, rehabilitation, and surveillance of vision and development.

## 14. Other species and natural disease

- **Naturally occurring disease:** None reported in OMIA searches as reflected in the literature. I did not query OMIA directly.
- **Conservation:** The mutated residues are highly conserved across 11 vertebrates (PMID 35953447).
- **Orthologues:** Zebrafish has two paralogues, *tmem163a* and *tmem163b* (PMID 35455965). Mouse has *Tmem163*. Orthologue gene IDs were not retrieved.
- **Zoonotic potential:** None.

## 15. Model organisms

| Model | Design | Phenotype | Recapitulation | Reference |
|---|---|---|---|---|
| Zebrafish (*Danio rerio*) | Translation-blocking morpholinos against tmem163a/b, rescue with human WT or L76P/L76R mRNA, and Tg(mbp:GFP) reporter | Larval dysplasia, locomotor disability, myelin deficit; poor proliferation and elevated apoptosis of oligodendrocytes; fewer oligodendrocytes and neurons. WT mRNA rescued the phenotype; mutant mRNAs aggravated it and *"disorganize the myelin in the brain."* | Good for hypomyelination. This is transient knockdown, not a stable heterozygous knock-in. | PMID 35455965 |
| Mouse *Tmem163* knockout (Cell Reports 2020) | Germline KO | Reduced ATP-evoked pain behaviour (freezing reduced about 50%); right-shifted P2X EC50 in DRG neurons (5.92 vs 31.0 µM) | Myelination **not analysed** | PMID 32492420 |
| Mouse *Tmem163* knockout, CRISPR, C57BL/6J (Blood 2021) | Germline KO | Defective platelet dense granule biogenesis; higher platelet zinc; TMEM163 trafficking depends on BLOC-1 | Myelination not analysed | PMID 33513603 |
| Mouse KO tissue metal analysis (Cuajungco lab) | KO vs WT ICP-MS and Timm staining | The authors conclude Tmem163 is *"crucial for metal homeostasis in distinct tissues and zinc transport in the brain."* I saw only a snippet, so the exact findings are unverified. | — | core.ac.uk record 575996182 |
| Cell models | HEK293 and HeLa (zinc efflux, FluoZin-3, ⁶⁵Zn); Oli-neu mouse oligodendroglial line (myelin genes, branching, apoptosis); MEG-01 (trafficking) | See Section 6 | In vitro | PMIDs 35953447, 35455965, 31697912, 33513603 |

**What the models do not capture:** No heterozygous knock-in mouse that carries patient variants has been reported. The knockout mice have not had their myelin examined, and MGI lists 0 mouse models for DOID:0070401. Morpholino off-target effects are a caveat for the zebrafish data. The two cell-line studies also disagree on the direction of the L76P effect.

**Basic function of TMEM163.** Sanchez et al. (2019) showed that human TMEM163 is a zinc efflux transporter: *"TMEM163-expressing cells exhibited significant reduction of intracellular zinc levels as evidenced by two zinc-specific fluorescent dyes and radionuclide zinc-65."* They found that the D124A/D128A and E286K changes impair efflux, and they proposed renaming the gene ZNT11/SLC30A11 (PMID 31697912).

---

## Gaps to resolve before knowledge-base entry
1. HPO, GO, CL, UBERON, NCIT and HGNC numeric IDs need to be looked up and checked; I give labels only.
2. ClinVar classifications and gnomAD frequencies or constraint metrics for *TMEM163* were not queried directly.
3. Detailed clinical data for the two Yan et al. (Cells 2022) patients could not be retrieved, and the Brain 2022 supplements were not read.
4. No Orphanet code was found, and the OMIM 618978 vs. 620243 cross-link in MedGen is unexplained.

## Key references
- do Rosario MC, Rodriguez Bey G, et al. Variants in the zinc transporter TMEM163 cause a hypomyelinating leukodystrophy. *Brain* 2022;145(12):4202–4209. PMID 35953447. https://pmc.ncbi.nlm.nih.gov/articles/PMC10200305
- Yan H, Yang S, Hou Y, …, Cuajungco MP, Wang J. Functional study of TMEM163 gene variants associated with hypomyelination leukodystrophy. *Cells* 2022;11(8):1285. PMID 35455965. https://zfin.org/ZDB-PUB-220424-9
- Sanchez VB, Ali S, Escobar A, Cuajungco MP. Transmembrane 163 (TMEM163) protein effluxes zinc. 2019. PMID 31697912. https://pmc.ncbi.nlm.nih.gov/articles/PMC6864316
- TMEM163 regulates ATP-gated P2X receptor and behavior. *Cell Reports* 2020. PMID 32492420. https://pubmed.ncbi.nlm.nih.gov/32492420/
- A zinc transporter, transmembrane protein 163, is critical for the biogenesis of platelet dense granules. *Blood* 2021;137(13):1804–1817. PMID 33513603. https://pmc.ncbi.nlm.nih.gov/articles/PMC8020268
- Escobar et al. TMEM163 interacts with SLC30 family members. *Biochem Biophys Rep* 2022. https://doaj.org/article/4b0972654cf64204885dba8b890b9430
- T2D GWAS in Indians, 2q21/*TMEM163*. PMID 23209189.
- MedGen 1840911: https://www.ncbi.nlm.nih.gov/medgen/1840911
- Disease Ontology DOID:0070401: https://disease-ontology.org/term/DOID:0070401
- MGI/Alliance OMIM:620243: https://www.informatics.jax.org/disease/OMIM:620243

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 13 |
| Resolved | 13 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| References weighed for topical relevance | 13 |
| On topic | 8 |
| Off topic | 0 |

All extracted references resolved successfully.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 5 |
| Resolved | 4 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `OMIM`.

4 of 5 terms resolved to a current term; the rest could not be looked up either way.