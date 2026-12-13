---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-03T15:18:28.981710'
end_time: '2026-12-03T15:23:15.813539'
duration_seconds: 286.83
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: RCC1 Neuropathy
  mondo_id: MONDO:0979881
  category: Mendelian
  causal_genes: RCC1
  omim_id: OMIM:621333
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
  web_search_requests: 2
  num_turns: 10
  total_cost_usd: 0.611566075
  session_id: 3ac89161-9dcf-4893-9f11-2d92ab920728
  stop_reason: end_turn
  permission_denials: 1
  denied_tools:
  - Bash
  tool_calls: 26
  retrieval_calls: 25
  assistant_text_blocks: 2
citation_count: 11
reference_validation:
  total_references: 10
  verified: 10
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  relevance_assessed: 10
  on_topic: 4
  validator_version: 0.8.0
term_validation:
  total_terms: 51
  verified: 48
  not_found: 0
  obsolete: 0
  unverifiable: 3
  confabulation_rate: 0.0
  unresolvable_prefixes:
  - OMIM
  - NC_000001.11
  - MGI
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** RCC1 Neuropathy
- **MONDO ID:** MONDO:0979881 (if available)
- **Causal gene(s):** RCC1
- **OMIM:** OMIM:621333
- **Synonyms:** not recorded
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **RCC1 Neuropathy** covering all of the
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

Still working: I've found the 2025 Lancet Neurology series and a 2026 follow-up paper; now pulling details from those and the preprint.

# RCC1 Neuropathy (infection-induced acute-onset axonal neuropathy, IIAAN): research report

**Scope and limits.** This report covers the disease tied to MONDO:0979881 and OMIM:621333. Its causal gene is **RCC1** (regulator of chromosome condensation 1), with gene MIM 179710, NCBI Gene 1104, on chromosome 1p35.3, and protein UniProt P18754. I could not open the MONDO record, so that ID is unconfirmed. OMIM's own page blocked automated access, so the OMIM ID is confirmed only through UniProt's disease note.

The full texts of the two main clinical papers were paywalled or blocked. Everything below comes from records I did retrieve:
- the PubMed/Europe PMC records and abstracts
- the medRxiv preprint abstract
- UniProt P18754
- ClinVar
- Genomics England PanelApp
- NCBI Gene and MGI

Where a section needs details found only in the full text, I say so. Quotes are kept short because of the source licences.

**Key sources**
- **[L1]** Harkness JR, McDermott JH, … Reilly MM, Bennett D, O'Keefe RT, Newman WG. *Acute-onset axonal neuropathy following infection in children with biallelic RCC1 variants: a case series.* Lancet Neurol 2025;24(8):667–680. **PMID 40683276**; doi:10.1016/S1474-4422(25)00198-X. https://pubmed.ncbi.nlm.nih.gov/40683276/
- **[P1]** Harkness R, McDermott JH, et al. *Genetic Risk of Axonal Neuropathy Following Infection.* medRxiv, 6 Oct 2024; doi:10.1101/2024.10.04.24314535 (Europe PMC PPR920567). This is the preprint of L1.
- **[Z1]** Zhang H, Din B, McDermott JH, RCC1 Neuropathy Study Group, O'Keefe RT, Newman WG, Harkness JR. *RCC1 neuropathy mimics childhood axonal Guillain–Barré syndrome with variable clinical severity and survival.* Dev Med Child Neurol 2026. **PMID 42781744**; doi:10.1111/dmcn.70550. A second record, PMID 42875923 (doi:10.1111/dmcn.70585, 68(12):e242), has the same title; which is the final version is unclear. https://pubmed.ncbi.nlm.nih.gov/42781744/
- **[U]** UniProt P18754, https://rest.uniprot.org/uniprotkb/P18754.txt
- **[CV]** ClinVar, 15 records returned by the query RCC1[gene] AND neuropathy
- **[GE]** Genomics England PanelApp, Hereditary neuropathy panel, RCC1: https://panelapp.genomicsengland.co.uk/panels/85/gene/RCC1/

---

## 1. Disease information

**Overview.** This is an autosomal recessive neuropathy of infancy and early childhood. An acute axonal (mainly motor) neuropathy follows an infection or a fever, often looks like Guillain–Barré syndrome (GBS), can come back, and is often fatal.

UniProt summarises it as follows [U]:
- acute axonal neuropathy after infection or febrile illness in infancy or early childhood
- weakness and reduced reflexes, mainly in the legs, that can spread and sometimes reach the breathing muscles
- brain imaging that can show progressive atrophy of the cerebrum and cerebellum
- an often progressive course, with loss of walking, need for breathing support, and possible early death

The founding paper calls it an "infection-associated acute-onset paediatric axonal neuropathy" that can mimic GBS [L1].

**Identifiers**

| System | Identifier |
|---|---|
| OMIM | 621333, "Infection-induced acute-onset axonal neuropathy" (IIAAN), via UniProt [U] |
| MONDO | 0979881, as given in the request (not verified) |
| Gene | HGNC symbol RCC1; aliases CHC1, IIAAN, RCC1-I (NCBI Gene 1104) |
| Orphanet, ICD-10, ICD-11, MeSH | No disease-specific codes found |

The nearest umbrella terms are ICD-10 G62.9 or G60.x (hereditary neuropathy) and MeSH "Hereditary Sensory and Motor Neuropathy". These are my suggestions and are not mapped in any source I retrieved.

**Synonyms.** RCC1 neuropathy [Z1]; infection-induced acute-onset axonal neuropathy (IIAAN) [U, CV]; "severe, acute-onset axonal neuropathy following infection" (the PanelApp phenotype label) [GE].

**Evidence base.** All evidence is aggregated from case series of individual patients: 24 patients in 12 families [L1], plus 10 patients in 6 families [Z1]. No registry or EHR-derived data were found.

## 2. Etiology

- **Cause.** Biallelic (homozygous or compound heterozygous) missense variants in RCC1. In L1's words: "Eight biallelic missense variants in RCC1 were identified in affected individuals with autosomal recessive inheritance."
- **Trigger.** Infection or fever. Neuropathy followed infection in **22 of 24** patients [P1]. The specific pathogens are not reported in the abstracts.
  - The proposed mechanism is cellular stress (heat or oxidative) unmasking a partial defect in RCC1 and Ran (see Section 6) [L1, P1].
- **Risk factors**
  - Genetic: carrying two pathogenic RCC1 alleles.
  - Parental consanguinity is likely relevant, given recruitment in Iran, Saudi Arabia and Türkiye, but the per-family data are in the full text, which I could not retrieve.
  - Age: onset at or before 2 years was linked to poorer survival (p = 0.047) [Z1].
- **Protective factors.** None identified, genetic or environmental.
  - Avoiding infection and controlling fever are logical inferences from the mechanism, not proven.
- **Gene–environment interaction.** This is the defining feature of the disease. A partial loss of RCC1 function is tolerated at baseline but fails under heat or oxidative stress.
  - In patient fibroblasts, Ran mislocalised under stress [L1].
  - Rcc1-variant Drosophila showed "fatal intolerance to oxidative stress" [L1].

## 3. Phenotypes

Counts come from L1/P1 abstracts (n = 24) unless marked [Z1] or [U]. Per-feature frequencies beyond these are in the full texts, which I could not retrieve.

| Phenotype | Suggested HPO | Data |
|---|---|---|
| Acute-onset axonal (motor) neuropathy | HP:0007078 Decreased amplitude of sensory/motor action potentials; HP:0003477 Peripheral axonal neuropathy; HP:0011462 Young adult onset is *not* applicable → use HP:0003593 Infantile onset / HP:0011463 Childhood onset | 24/24 (defining feature); range from rapidly progressive fatal neuropathy to mild motor neuropathy with impaired walking [L1] |
| Episodic/triggered onset after infection or fever | HP:0025303 Episodic; HP:0001954 Recurrent fever (trigger context) | 22/24 [P1] |
| Recurrent episodes | HP:0031796 Recurrent | 15 children had recurrence [L1] |
| Limb weakness, mainly in the legs, can spread | HP:0007340 Lower limb muscle weakness; HP:0003690 Limb muscle weakness | [U] |
| Reduced or absent reflexes | HP:0001265 Hyporeflexia; HP:0001284 Areflexia | [U] |
| Respiratory muscle weakness / need for ventilation | HP:0002747 Respiratory insufficiency due to muscle weakness; HP:0004887 Respiratory failure requiring assisted ventilation | "sometimes" [U]; frequency not available |
| Loss of walking / impaired gait | HP:0002505 Progressive inability to walk; HP:0001288 Gait disturbance | [L1, U] |
| Encephalopathy (in the severe, fatal form) | HP:0001298 Encephalopathy | Reported with the fatal form [P1]; frequency not available |
| Progressive cerebral and cerebellar atrophy | HP:0002059 Cerebral atrophy; HP:0001272 Cerebellar atrophy | [U] |
| Early-onset neurodevelopmental disease (subset) | HP:0001263 Global developmental delay | Some patients [Z1] |
| Mild chronic neuropathy (subset) | HP:0009830 Peripheral neuropathy | Some patients [Z1] |
| Initial misdiagnosis as GBS | (clinical history) | 13/24 [P1] |
| Death | HP:0003826 Stillbirth N/A → HP:0003819 Death in childhood | 15/24 [L1] |

**Onset, severity and course**
- Mean age at diagnosis was 1 year 10 months [L1]. In Z1, mean age was 20.2 months (SD 21.0).
- Severity is variable, from mild to lethal.
- The course is episodic or relapsing on top of a progressive trend.
- **Quality of life:** No formal QoL data exist. The impact comes from loss of walking, dependence on a ventilator, and early death [L1, U].

## 4. Genetic and molecular information

**Gene.** RCC1, HGNC symbol RCC1, gene MIM 179710.
- Location: 1p35.3, GRCh38 NC_000001.11:28,506,042–28,538,988, 15 exons (NCBI Gene).
- Protein: 421 amino acids. It is the guanine-nucleotide exchange factor (GEF) for Ran, swapping Ran-bound GDP for GTP. It acts in Ran-mediated nuclear import and in mitosis, and binds nucleosomes and DNA [U].
- The GEF activity was first shown by Bischoff & Ponstingl, Nature 1991 (PMID 1944575). The cDNA was cloned by Ohtsubo et al., Genes Dev 1987 (PMID 3678831).

**Reported disease variants.** All are missense, germline, and biallelic. Reference transcript NM_001381865.2 [CV]; UniProt [U]; Z1.

| Variant | ClinVar germline classification | Notes |
|---|---|---|
| c.127G>A p.Gly43Ser | Pathogenic | Reduced thermal stability [U] |
| p.Val70Ala | not retrieved in ClinVar query | Likely pathogenic, reduced thermal stability [U] |
| c.238G>A p.Val80Met | VUS | [U] VUS |
| c.280A>G p.Asn94Asp | Likely pathogenic | [U] VUS |
| c.330G>C p.Met110Ile | Pathogenic/Likely pathogenic | |
| c.604G>A p.Gly202Ser | Likely pathogenic | |
| c.781G>A p.Val261Met | Pathogenic | Reduced thermal stability [U] |
| c.1195C>T p.Arg399Cys | Conflicting | [U] VUS |
| c.112C>G p.Leu38Val | Likely pathogenic | Z1: lower thermal stability, GEF activity and Ran localisation |
| c.293C>T p.Ala98Val | Likely pathogenic | Z1 (same assays) |
| c.416G>A p.Arg139His | Conflicting | Z1 (same assays) |
| c.649C>T p.Arg217Trp | VUS | Z1 (same assays) |
| c.1138G>C p.Gly380Arg | Likely pathogenic | Z1 (same assays) |
| c.1066G>T p.Val356Leu; c.1196G>A p.Arg399His | VUS | No published functional data found |

The first eight rows are the L1/UniProt set; p.Leu38Val through p.Gly380Arg are the five new variants from Z1.

- **Variant class and effect.** Every variant is missense; no truncating variants are reported. The functional effect is hypomorphic, i.e. partial loss of function: lower thermal stability, and for some variants lower GDP→GTP exchange [L1, GE].
  - That only missense variants appear fits the idea that complete loss of RCC1 is not viable. RCC1 is essential for the cell cycle (see Section 15). This is an inference.
- **Gene curation.** PanelApp rates RCC1 Green on the Hereditary neuropathy panel, with mode of inheritance "BIALLELIC, autosomal or pseudoautosomal" and penetrance recorded as "Complete" [GE]. RCC1 is also on PanelApp's DDG2P panel.
- **Allele frequencies (gnomAD).** Not retrieved.
- **Modifier genes, epigenetics, chromosomal abnormalities.** None reported.
  - N-terminal methylation of RCC1 by NTMT1 is needed for stable binding to chromatin [U]. Its relevance to the disease is unknown.

## 5. Environmental information

- The only established environmental factor is **infection or febrile illness** as the trigger [L1, P1]. The pathogens are not given in the abstracts.
- Experimentally, heat shock and oxidative stress reproduce the cellular defect [L1].
- There are no lifestyle or toxic exposures, no causal infectious agent beyond a non-specific trigger, and no CTD entries.

## 6. Mechanism and pathophysiology

**Causal chain**
1. Biallelic hypomorphic missense RCC1 variants **lead to** an RCC1 protein with lower thermal stability, and in some cases lower Ran GEF activity [L1; in vitro with recombinant proteins].
2. At baseline, there is still enough RCC1 to maintain a nuclear RanGTP gradient. Patients are asymptomatic before the trigger. This step is inferred from the clinical course.
3. Infection or fever, through heat or oxidative stress, **results in** further loss of RCC1 function, so Ran mislocalises from the nucleus [L1; patient fibroblasts]. That **leads to** impaired nucleocytoplasmic transport (NCT) [L1, P1].
4. Impaired NCT **leads to** cytoplasmic mislocalisation of TDP-43 [P1; fibroblasts]. This is an ALS-like pathology, which the authors call a mechanistic overlap with ALS.
5. NCT failure in long, highly demanding motor axons **results in** acute axonal degeneration, presenting as acute motor axonal neuropathy that mimics GBS.
   - This neuron-level step is inferred. The human evidence is from fibroblasts and the organism evidence is from Drosophila.
   - **Branch A:** recovery between episodes, then recurrence with later infections (15/24), with cumulative loss of motor function.
   - **Branch B:** CNS involvement, with encephalopathy and progressive cerebral and cerebellar atrophy [P1, U].
6. Respiratory muscle weakness and, in the severe branch, encephalopathy **lead to** death in childhood (15/24) [L1].

In flies, this sequence matches the "fatal intolerance to oxidative stress" of the humanised Rcc1 knock-in [L1].

**Checklist coverage**
- **Pathways.** Ran GTPase cycle and nuclear import/export.
  - Reactome: "Transport of Mature Transcript to Cytoplasm" and "Ran cycle" (suggested; not retrieved).
- **Protein dysfunction.** Thermal instability and lower catalytic (GEF) activity. There is no evidence of aggregation or gain of function [L1, Z1].
  - In Z1, functional results "showed considerable variability" and did not clearly predict prognosis.
- **Immune involvement.** No autoimmune mechanism has been shown. The GBS-like picture comes from the infectious trigger, not from antibodies. Antibody and CSF data are in the full text, which I could not retrieve.
- **Omics, single-cell, CRISPR screens.** None reported.

**Suggested GO terms**
- GO:0005085 guanyl-nucleotide exchange factor activity
- GO:0006913 nucleocytoplasmic transport
- GO:0006606 protein import into nucleus
- GO:0007088 regulation of mitotic nuclear division
- GO:0009408 response to heat
- GO:0006979 response to oxidative stress
- GO:0008088 axo-dendritic transport
- GO:0019896 axonal transport of mitochondrion (speculative)

**Suggested CL terms**
- CL:0000100 motor neuron
- CL:0000101 sensory neuron (less certain)
- CL:0000057 fibroblast (model cell)
- CL:0000540 neuron

## 7. Anatomical structures affected

- **Primary:** the peripheral nervous system, specifically peripheral nerves and motor axons. UBERON:0000010 peripheral nervous system; UBERON:0001021 nerve.
- **Secondary:**
  - brain: cerebrum UBERON:0001869; cerebellum UBERON:0002037
  - respiratory muscles (diaphragm UBERON:0001103), through denervation
- **Distribution:** symmetric, lower limbs (UBERON:0002103 hindlimb) more than upper limbs [U]. Laterality is presumed bilateral.
- **Subcellular:**
  - nucleus GO:0005634
  - chromatin and condensed chromosomes GO:0000785 / GO:0000793
  - cytoplasm GO:0005737 [U]
  - nuclear pore and nucleocytoplasmic transport machinery (GO:0005643, by inference)
  - axon GO:0030424

## 8. Temporal development

- **Onset:** infancy or early childhood. Mean age at diagnosis was about 22 months [L1] or 20.2 months [Z1]. Onset is acute or subacute after infection.
- **Course:** episodic and relapsing (15/24 recurred), with a progressive trend, loss of walking, and ventilator dependence [L1, U]. The disease is lifelong.
- **Stages:** no formal staging exists.
- **Remission:** some patients recover partly between episodes; data are limited.
- **Critical period:** onset at 2 years or younger predicts worse survival [Z1]. By inference, febrile illnesses in early childhood are the key window of vulnerability.

## 9. Inheritance and population

- **Inheritance:** autosomal recessive [L1, U]. PanelApp records penetrance as complete [GE], but expressivity is clearly variable.
- **Prevalence and incidence:** unknown. Fewer than 40 patients have been published: 24 [L1] plus 10 [Z1].
- **Geography:** L1 families came from nine countries: Canada, Cyprus, Czechia, Germany, Iran, Saudi Arabia, Slovakia, Türkiye and the UK [L1].
  - Founder effects and the per-family role of consanguinity are not described in the abstracts.
- **Sex ratio:** 13 female : 11 male in L1, consistent with autosomal inheritance.
- **Anticipation and germline mosaicism:** not reported.
- **Carrier frequency:** not determined.

## 10. Diagnostics

- **Electrophysiology:** nerve conduction studies show an axonal pattern (L1 Methods). Exact findings are in the full text.
- **Imaging:** brain MRI may show progressive cerebral and cerebellar atrophy [U].
- **CSF, nerve biopsy and antiganglioside antibodies:** not available in the retrieved abstracts.
- **Genetic testing:**
  - Exome or genome sequencing was how the disease was discovered [L1].
  - RCC1 is on the Genomics England Hereditary neuropathy (Green) and DDG2P panels [GE], and on PanelApp Australia panels (pages found but not readable).
  - CMA, karyotype, FISH, mtDNA and repeat-expansion testing have no role.
- **Functional confirmation (research only):** thermal-shift and GEF assays, and Ran localisation in fibroblasts under stress [L1, Z1].
- **Clinical criteria:** none are standardised.
  - Suspect the disease in a child with acute axonal "GBS", especially if it recurs, is very young in onset, involves encephalopathy, or occurs with consanguinity [L1, P1].
- **Differential diagnosis:**
  - acute motor axonal neuropathy (AMAN) / GBS
  - acute flaccid myelitis
  - other genetic infection- or fever-triggered neuropathies, such as SEPT9 hereditary neuralgic amyotrophy and RANBP2 acute necrotizing encephalopathy
  - mitochondrial disease
  - early-onset CMT2 or SMA
  - Note: this list is expert inference, not from the retrieved sources.
- **Screening:** there is no newborn screening. Cascade testing of siblings is reasonable.

## 11. Outcome and prognosis

- **Mortality:** 15 of 24 died (62.5%) [L1].
- **Prognostic factor:** onset at 2 years or younger was linked to poorer survival (p = 0.047) [Z1]. Functional assay results did not clearly predict outcome [Z1].
- **Morbidity:** loss of walking, ventilator dependence, and neurodevelopmental impairment in some patients [U, Z1].
- **Survival curves, life expectancy and QoL instruments:** not available.

## 12. Treatment

- No disease-specific therapy exists, and no clinical trials were found.
- Several children were initially treated as GBS, because 13 of 24 were first diagnosed with it [P1]. Whether IVIG or plasma exchange helped is reported only in the full text, which I could not retrieve.
- **Supportive care (inferred standard care):**
  - mechanical ventilation: NCIT C70909 (suggested)
  - physical and occupational therapy: NCIT C15318 / C15320 (suggested)
  - prompt treatment of infections and fever (antipyretics)
  - orthoses
  - nutrition
  - ⚠️ These NCIT IDs are suggestions and were not verified.
- **Advanced therapies:** none. In principle, gene replacement or protein stabilisers could address the hypomorphic mechanism. This is speculative.
- **Pharmacogenomics:** not applicable.

## 13. Prevention

- **Primary:** genetic counselling for an autosomal recessive condition (25% recurrence risk for each pregnancy of carrier parents). Carrier testing, prenatal diagnosis and preimplantation genetic testing are possible once the familial variants are known.
- **Secondary:** early genetic diagnosis in children with atypical or recurrent axonal "GBS".
- **Tertiary (inferred, not evidence-based):**
  - routine vaccinations
  - infection avoidance
  - aggressive fever control
  - early hospital review during febrile illnesses
- **Public health:** not applicable.

## 14. Other species and natural disease

- **Animal disease:** no naturally occurring RCC1 neuropathy is recorded in animals. OMIA was not searched successfully.
- **Orthologs:**
  - mouse Rcc1: MGI:1913989, NCBI Gene 100088, Chr4
  - Drosophila RCC1 ortholog (*Bj1*): its human-vs-fly comparison is reviewed in Int J Mol Sci 2025, PMID 41373435
  - yeast SRM1/PRP20 and worm ran-3 (standard orthologs; IDs not retrieved)
- **Conservation:** the RCC1–Ran GEF function is deeply conserved across eukaryotes.
- **Zoonotic potential:** none.

## 15. Model organisms

- **Drosophila, humanised Rcc1 knock-in [L1]:**
  - altered Rcc1 function "leads to fatal intolerance to oxidative stress" [GE curator summary of L1]
  - reproduces the stress-triggered lethality
  - the neuropathy phenotype itself is not described in the abstract
- **Patient fibroblasts [L1, P1; Z1]:** under heat shock or oxidative stress they show Ran nuclear mislocalisation, impaired NCT, and TDP-43 mislocalisation.
- **In vitro recombinant RCC1 [L1, Z1]:** thermal-stability and GEF-activity assays.
- **Mouse:** MGI lists 30 Rcc1 alleles, but only 2 phenotypes from 1 allele were annotated. I could not confirm the phenotype names. No missense knock-in model of the disease has been reported.
- **Classic model:** the hamster tsBN2 temperature-sensitive RCC1 mutant cell line. It is historically important for showing that RCC1 is needed for the cell cycle, and was the line from which the human RCC1 cDNA was cloned by complementation (PMID 3678831).
- **Limitations:**
  - no iPSC-derived motor neuron model has been reported
  - there is no mammalian model of the neuropathy
  - fibroblasts are not the affected cell type

---

### Gaps needing the full texts (L1, P1, Z1)

Each family's variants and zygosity, consanguinity, specific infectious triggers, nerve conduction, MRI and CSF details, treatment responses (IVIG, plasma exchange, steroids), causes of death, per-feature frequencies, and gnomAD frequencies.

Sources:
- [Lancet Neurology 2025 (PMID 40683276)](https://pubmed.ncbi.nlm.nih.gov/40683276/)
- [Lancet Neurology full text](https://www.thelancet.com/journals/laneur/article/PIIS1474-4422(25)00198-X/fulltext)
- [medRxiv preprint](https://www.medrxiv.org/content/10.1101/2024.10.04.24314535v1)
- [Dev Med Child Neurol 2026 (PMID 42781744)](https://pubmed.ncbi.nlm.nih.gov/42781744/)
- [Wiley full text of the DMCN paper](https://onlinelibrary.wiley.com/doi/full/10.1111/dmcn.70550)
- [UniProt P18754](https://rest.uniprot.org/uniprotkb/P18754.txt)
- [Genomics England PanelApp, RCC1](https://panelapp.genomicsengland.co.uk/panels/85/gene/RCC1/)
- [PanelApp Australia, RCC1](https://panelapp-aus.org/panels/137/gene/RCC1/)
- [MGI Rcc1](https://www.informatics.jax.org/marker/MGI:1913989)
- [University of Manchester record of the Lancet paper](https://research.manchester.ac.uk/en/publications/acute-onset-axonal-neuropathy-following-infection-in-children-wit/)
- [ResearchGate copy of the preprint](https://www.researchgate.net/publication/384683388_Genetic_Risk_of_Axonal_Neuropathy_Following_Infection)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 10 |
| Resolved | 10 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| References weighed for topical relevance | 10 |
| On topic | 4 |
| Off topic | 0 |

All extracted references resolved successfully.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 51 |
| Resolved | 48 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 3 |

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `OMIM`, `NC_000001.11`, `MGI`.

48 of 51 terms resolved to a current term; the rest could not be looked up either way.