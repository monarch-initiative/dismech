---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-16T17:42:23.061490'
end_time: '2026-12-16T17:52:14.265099'
duration_seconds: 591.2
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: ATP6AP1-Related Congenital Disorder of Glycosylation
  mondo_id: MONDO:0010504
  category: Mendelian
  causal_genes: ATP6AP1
  omim_id: OMIM:300972
  synonyms: ATP6AP1 primary immunodeficiency disease; ATP6AP1-CDG; ATP6AP1-congenital
    disorder of glycosylation; CDG IIs; CDG2S; CDGIIs; IMD47; congenital disorder
    of glycosylation, type IIs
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
  num_turns: 25
  total_cost_usd: 1.5057520600000003
  session_id: 31c4d93a-24cc-4e2c-9278-68cfe6137938
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 124
  retrieval_calls: 122
  assistant_text_blocks: 5
citation_count: 17
reference_validation:
  total_references: 19
  verified: 19
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 12
  quotes_valid: 11
  quotes_unsupported: 1
  unsupported_quote_references:
  - PMID:22087256
  relevance_assessed: 19
  on_topic: 15
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 63
  verified: 60
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 41
  labels_matching: 41
  not_configured: 2
  not_configured_terms:
  - OMIM:300972
  - MGI:5638540
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** ATP6AP1-Related Congenital Disorder of Glycosylation
- **MONDO ID:** MONDO:0010504 (if available)
- **Causal gene(s):** ATP6AP1
- **OMIM:** OMIM:300972
- **Synonyms:** ATP6AP1 primary immunodeficiency disease; ATP6AP1-CDG; ATP6AP1-congenital disorder of glycosylation; CDG IIs; CDG2S; CDGIIs; IMD47; congenital disorder of glycosylation, type IIs
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **ATP6AP1-Related Congenital Disorder of Glycosylation** covering all of the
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

I'm collecting the primary sources now, including several case reports with their PMIDs. Next I'll read the 2016 original paper and the 2023 cohort, and look for model organisms and identifiers.

I've launched a search for the remaining PMIDs (structure paper, osteoclast work, related Golgi-homeostasis CDGs, and any further case reports). Meanwhile I'll check the ClinVar and gnomAD context.

All eight requests returned data. Items 5 and 6 and the Ac45 mouse search needed follow-up queries. The Abbas query returned HTTP 503 once and succeeded on retry. Item 8 is partial: the response was too large to read in full.

**1) Qin A et al. 2011, PLoS ONE**
- PMID 22087256. First author Qin A. PLoS One 2011, vol 6, e27155.
- Title: "Versatile roles of V-ATPases accessory subunit Ac45 in osteoclast formation and function."
- Key sentence: "the V-ATPase accessory subunit Ac45 participates in both osteoclast formation and function."
- Ac45 knockdown impaired acidification and endocytosis and reduced osteoclastogenesis (paraphrase).
- Insertion of the neomycin cassette in the Ac45-Flox(Neo) mice caused CNS developmental disturbances and embryonic lethality (paraphrase). This is the closest mouse Ac45 knockout finding.

**2) Abbas YM et al. 2020, Science**
- PMID 32165585. First author Abbas YM. Science 2020, vol 367, pp 1240-1246.
- Title: "Structure of V-ATPase from the mammalian brain."
- Key sentence: "The c ring encloses the transmembrane anchors for cleaved ATP6AP1/Ac45 and ATP6AP2/PRR."
- Rat brain V-ATPase, cryo-EM structure.

**3) Barua S et al. 2022, Cold Spring Harb Mol Case Stud**
- PMID 35732497 (confirmed). First author Barua S. CSH Mol Case Stud 2022, vol 8, issue 4.
- Title: "Expanding the phenotype of ATP6AP1 deficiency."
- Variant: novel de novo in-frame deletion c.230_232delACT (p.Tyr77del), found in identical twins by exome sequencing.
- Features: acute liver failure and jaundice. Prenatal: cystic hygroma, atrial septal defect, ventriculomegaly. Postnatal: pectus carinatum, connective tissue abnormalities, hypospadias. Neurological involvement was absent.

**4) Rujano MA et al. 2017, J Exp Med**
- PMID 29127204. First author Rujano MA. J Exp Med 2017, vol 214, pp 3707-3729.
- Title: "Mutations in the X-linked ATP6AP2 cause a glycosylation disorder with autophagic defects."
- Key sentence: "ATP6AP2 deficiency in the mouse liver caused hypoglycosylation of serum proteins and autophagy defects."
- Two hemizygous ATP6AP2 missense variants were identified. The paper reports impaired V-ATPase assembly.

**5) Jansen JC et al. 2016, Am J Hum Genet (TMEM199)**
- PMID 26833330. First author Jansen JC. AJHG 2016, vol 98, pp 322-330.
- Title: "TMEM199 Deficiency Is a Disorder of Golgi Homeostasis Characterized by Elevated Aminotransferases, Alkaline Phosphatase, and Cholesterol and Abnormal Glycosylation."
- Key sentence: "TMEM199 deficiency results in a hepatic phenotype with abnormal glycosylation."
- Four individuals with different TMEM199 mutations were identified.

**6) Jansen JC et al. 2016, Am J Hum Genet (CCDC115)**
- PMID 26833332. First author Jansen JC. AJHG 2016, vol 98, pp 310-321.
- Title: "CCDC115 Deficiency Causes a Disorder of Golgi Homeostasis with Abnormal Protein Glycosylation."
- Key sentence: "Our study reveals CCDC115 deficiency as a disorder of Golgi homeostasis."
- Homozygous missense c.92T>C (p.Leu31Ser) was the recurrent variant. Abnormal N- and O-glycosylation was seen on serum proteins.

**7) Ac45 / ATP6AP1 in mouse knockout or synaptic vesicle work**
- No mouse Ac45 knockout or synaptic vesicle paper appeared in the top hits. The Ac45 OR ATP6AP1 AND mouse AND knockout query returned only unrelated reviews.
- The closest match is Dulac A et al. 2021, eNeuro, PMID 34620624. First author Dulac A. Eneuro 2021, vol 8, issue 5.
  - Title: "A Novel Neuron-Specific Regulator of the V-ATPase in Drosophila."
  - It is a Drosophila study, not mouse. Key sentence: "CG31030 knock-down induces a major defect in synaptic vesicle acidification."
  - The paper's protein is the Ac45-related protein (VhaAC45RP).
- The Ac45 AND synaptic vesicle query was not re-run after a second 503, so I did not verify a mouse equivalent.

**8) ATP6AP1 AND (CDG OR glycosylation OR immunodeficiency), 364 hits total**
- Partly verified (verbatim records):
  - 40927402 (2025), Clin Case Rep: "Congenital Disorder of Glycosylation Following ATP6AP1 Deficiency With Normal Liver Function: A Case Report." First ATP6AP1-CDG case in Iran; novel hemizygous deletion c.111_116del (p.Ala40_Ala41del).
  - 43010644 (2026), J Pediatr Gastroenterol Nutr: "Liver transplantation in congenital disorders of glycosylation: A systematic review." Includes 5 ATP6AP1-CDG recipients.
  - 43119368 (2026, Chinese-language): clinicopathological analysis of 13 CDG liver cases, including ATP6AP1.
  - 38959600 (2024), Mol Genet Metab: FCDGC natural history cohort of 280 individuals. Not ATP6AP1-specific.
  - 38075676 (2023), Front Genet: ATP6AP2-CDG, novel variant c.185G>A (p.Gly62Glu). This is ATP6AP2, not ATP6AP1.
- From the model-extracted summary (not verbatim, unverified against the records):
  - 38878498 (2024): cryptic intronic variants causing defective ATP6AP1 mRNA processing.
  - 37108612 (2023): ATP6AP1-CDG case with liver transplantation.
  - 36651831 (2023): plasma N-glycan profiling of an ATP6AP1-CDG cohort.
  - Others in that list (2023-2026) appear to be general CDG or immunology reviews.
- Not read: a large part of the 25-hit response. Text from roughly character 39,816 to 139,816 was summarized, and the final 64,928 characters were never read. Re-querying with cursorMark or a narrower query would be needed for the full list.

**Pages read**
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=Versatile%20roles%20of%20V-ATPases%20accessory%20subunit%20Ac45&resultType=core&format=json&pageSize=3
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=Structure%20of%20V-ATPase%20from%20the%20mammalian%20brain&resultType=core&format=json&pageSize=3
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=Expanding%20the%20phenotype%20of%20ATP6AP1%20deficiency&resultType=core&format=json&pageSize=3
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=Mutations%20in%20the%20X-linked%20ATP6AP2%20cause%20a%20glycosylation%20disorder%20with%20autophagic%20defects&resultType=core&format=json&pageSize=3
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TMEM199%20deficiency%20is%20a%20disorder%20of%20Golgi%20homeostasis%20characterized%20by%20elevated%20aminotransferases&resultType=core&format=json&pageSize=3
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=CCDC115%20deficiency%20causes%20a%20disorder%20of%20Golgi%20homeostasis%20with%20abnormal%20protein%20glycosylation&resultType=core&format=json&pageSize=3
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=(Ac45%20OR%20ATP6AP1)%20AND%20(synaptic%20OR%20secretion%20OR%20%22dense%20core%22)&resultType=core&format=json&pageSize=3
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=%22Ac45%22%20AND%20%22synaptic%20vesicle%22&resultType=core&format=json&pageSize=3
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=ATP6AP1%20AND%20(CDG%20OR%20glycosylation%20OR%20immunodeficiency)&resultType=core&format=json&pageSize=25 (plus one offset read at 139816)

The ClinVar check is done. I'm waiting on the background PMID search before writing the report.

# ATP6AP1-Related Congenital Disorder of Glycosylation (ATP6AP1-CDG; IMD47; CDG IIs): research report

**Scope and limits.** This report covers the disease linked to MONDO:0010504 (immunodeficiency 47) and OMIM:300972. It is caused by hemizygous variants in **ATP6AP1** (HGNC:868, ATPase H+ transporting accessory protein 1; protein Ac45). Sources were retrieved during this session from PubMed, PMC, Europe PMC, the EBI Ontology Lookup Service, HGNC and ClinVar mirrors.

Several sources could not be read in full:
- **Table 1 of Jansen et al. 2016**, which has per-patient counts, was an image.
- **The Alharbi et al. 2023 cohort paper** (PMID 36651831): only the abstract was available.
- **Not retrieved at all:** Orphanet, ICD-10/11 and MeSH codes; gnomAD frequencies; a direct ClinVar record.

Phenotype frequencies below are therefore mostly qualitative or counted from individual reports. Gaps are marked where they occur.

---

## 1. Disease information

**Overview.** ATP6AP1-CDG is an X-linked recessive disorder of Golgi homeostasis. It involves abnormal protein glycosylation, liver disease and, in many patients, humoral immunodeficiency.

The founding paper (Jansen et al., *Nat Commun* 2016; **PMID 27231034**; doi:10.1038/ncomms11600) reported "11 male patients with hemizygous missense mutations in ATP6AP1." These patients showed "an immunodeficiency phenotype associated with hypogammaglobulinemia, hepatopathy," together with neurocognitive abnormalities and abnormal glycosylation (https://pubmed.ncbi.nlm.nih.gov/27231034/).

A 2023 cohort summarizes it as: "ATP6AP1-CDG is an X-linked disorder typically characterized by hepatopathy, immunodeficiency, and an abnormal type II transferrin glycosylation pattern" (Alharbi et al., *J Inherit Metab Dis* 2023; **PMID 36651831**; PMC10047170).

**Identifiers**
- **Mondo:** MONDO:0010504 (immunodeficiency 47). OLS returned no separate Mondo term labelled "ATP6AP1-CDG" or "CDG type 2s".
- **OMIM:** 300972.
- **Gene:** HGNC:868 (ATP6AP1).
- **Orphanet, ICD-10/ICD-11, MeSH:** not retrieved. The Orphanet code could not be confirmed.

**Synonyms:** ATP6AP1-CDG; ATP6AP1 primary immunodeficiency disease; CDG IIs / CDG2S / CDGIIs; IMD47; congenital disorder of glycosylation type IIs.

**Data source type:** All knowledge comes from aggregated case reports and small cohorts of individual patients. There is no registry-level or EHR dataset specific to this disease. The Frontiers in CDG Consortium (FCDGC) lists the disorder and cites about 30 reported individuals (https://rarediseasesnetwork.org/index.php/fcdgc/atp6ap1).

---

## 2. Etiology

**Causal factor.** The cause is genetic: hemizygous loss-of-function (hypomorphic) variants in ATP6AP1 on chromosome X. These impair the role of Ac45 as a V-ATPase assembly factor and accessory subunit. Jansen 2016 states: "Our work unmasks Ac45 as the functional ortholog of yeast V-ATPase assembly factor Voa1" (PMID 27231034).

**Genetic risk factors**
- Being male and hemizygous for a pathogenic ATP6AP1 allele.
- Variants arise either by maternal inheritance or de novo:
  - The mother was a heterozygous carrier in Ondruskova 2020 (PMID 32216104) and Semenova 2023 (PMID 37108612).
  - Variants were de novo in Barua 2022 (PMID 35732497) and in two of three patients in Morales-Romero 2024 (PMID 38878498).
- **Modifier genes:** none identified. Alharbi 2023 documents "intrafamilial phenotypic variability," which points to unidentified modifiers or environmental factors (PMID 36651831).

**Environmental risk factors:** none are known to cause the disease.

**Protective factors:** none identified, genetic or environmental.

**Gene–environment interactions:** none documented. Infections act as clinical triggers of morbidity in patients with hypogammaglobulinemia, but they do not cause the disease.

---

## 3. Phenotypes

Onset is typically in infancy: neonatal jaundice in some, and presentation within the first months in most reported infants. Severity is highly variable, ranging from death from liver failure in the first year to survival into the fourth decade.

| Phenotype | HPO term | Type | Frequency and notes | Source |
|---|---|---|---|---|
| Liver disease, from mild transaminase elevation to cirrhosis and liver failure | HP:0002910 (Elevated circulating hepatic transaminase concentration); HP:0001394 (Cirrhosis); HP:0001399 (Hepatic failure) | Sign / lab | Most frequent feature. "Hepatopathy ranged from mild hypertransaminasemia to cirrhosis and end-stage liver failure." Two of 11 original patients died of liver failure. | PMID 27231034 |
| Hypogammaglobulinemia | HP:0005432 (Transient hypogammaglobulinemia of infancy) is the closest OLS match; no exact "Hypogammaglobulinemia" term was returned, so a curator should verify | Lab | Common. "Recurrent bacterial infections were associated with hypogammaglobulinemia." Some patients responded poorly to vaccines. | PMID 27231034 |
| Recurrent bacterial infections | HP:0002718 (Recurrent bacterial infections) | Symptom | Common. Recurrent plantar abscesses in the Met428Ile family; recurrent GI infections in the Iranian case. | PMID 27231034; 32395412; 40927402 |
| Abnormal transferrin glycosylation (type II) | HP:0012301 (Type II transferrin isoform profile); HP:0003160 (Abnormal isoelectric focusing of serum transferrin) | Lab | "abnormal profiles of transferrin in all studied patients" (2016). Can normalize after liver transplant (37108612). One patient with isolated immune deficiency had normal transferrin (36651831). | PMID 27231034; 36651831 |
| Low copper and ceruloplasmin | HP:0011967 (Decreased circulating copper concentration); HP:0010837 (Decreased circulating ceruloplasmin concentration) | Lab | Frequent | PMID 27231034; 32216104 |
| Elevated alkaline phosphatase | HP:0003155 (Elevated circulating alkaline phosphatase concentration) | Lab | Frequent. More than 10-fold elevated in the Semenova case. | PMID 27231034; 37108612 |
| Hepatosplenomegaly / splenomegaly | HP:0001433 (Hepatosplenomegaly); HP:0001744 (Splenomegaly) | Sign | Several reports | PMID 27231034; 32216104; 37108612 |
| Jaundice / cholestasis | HP:0000952 (Jaundice); HP:0006579 (Prolonged neonatal jaundice); HP:0001396 (Cholestasis) | Sign | Neonatal or infantile onset in severe cases | PMID 32216104; 37108612; 35732497 |
| Leukopenia / neutropenia | HP:0001882 (Decreased total leukocyte count); HP:0001875 (Decreased total neutrophil count) | Lab | Leukopenia in some patients. Neutropenia is not explicitly described in the retrieved texts. | PMID 27231034; 32395412 |
| Thrombocytopenia | HP:0001873 (Thrombocytopenia) | Lab | Occasional | PMID 37108612 |
| Mild intellectual disability, behavioural abnormalities, epilepsy | HP:0001256 (Mild intellectual disability); HP:0001250 (Seizure) | Neuro / behavioural | Variable. Present in the Glu346Lys sibships. Families 1, 2 and 6 had no cognitive impairment. The Iranian infant had early seizures. | PMID 27231034; 40927402 |
| Hypotonia | HP:0001252 (Hypotonia) | Sign | Single case | PMID 40927402 |
| Dystonia | HP:0001332 (Dystonia) | Neuro | Rare. Added to the phenotype in 2023. | PMID 36651831 |
| Hepatocellular carcinoma | HP:0001402 (Hepatocellular carcinoma) | Complication | Rare | PMID 36651831 |
| Sensorineural hearing loss | HP:0000407 (Sensorineural hearing impairment) | Sign | Family 1 (Met428Ile): onset around 6–8 years, progressing to total deafness, treated with cochlear implants. | PMID 27231034; 32395412 |
| Alopecia | HP:0001596 (Alopecia) | Sign | Progressive to total, in the Met428Ile family | PMID 32395412 |
| Proteinuria | HP:0000093 (Proteinuria) | Lab | 2 of 3 affected males and 2 of 3 carrier females in one family | PMID 32395412 |
| Cutis laxa | HP:0000973 (Cutis laxa) | Sign | Resolved by 6 months in one sib (Leu74Pro). Connective-tissue abnormalities in the Barua twins. | PMID 32216104; 35732497 |
| Muscle weakness with raised CK | HP:0003236 (Elevated circulating creatine kinase activity) | Lab | Glu346Lys patients | PMID 27231034 |
| Hypokalemia | HP:0002900 (Hypokalemia) | Lab | 2 patients | PMID 27231034 |
| Hyperopia | HP:0008499 (High hypermetropia) is the closest match; the exact degree is unknown | Sign | Family 1 | PMID 27231034 |
| Prenatal and congenital anomalies | Not mapped | Sign | Cystic hygroma, ASD, ventriculomegaly, pectus carinatum and hypospadias in the de novo p.Tyr77del twins | PMID 35732497 |

The FCDGC also lists pancreatic insufficiency and anemia (https://fcdgc.rarediseasesnetwork.org/diseases-studied/atp6ap1-congenital-disorder-glycosylation-atp6ap1-cdg).

**Quality of life:** no EQ-5D, SF-36 or disease-specific QoL data were found. Qualitatively, the main burdens are:
- liver failure needing transplantation;
- repeated hospital admissions for infections (PMID 40927402);
- deafness needing cochlear implants (PMID 32395412).

---

## 4. Genetic and molecular information

**Gene:** ATP6AP1 (HGNC:868) on chromosome X. The ClinVar mirror places Glu346Lys at chrX:154,435,338 (hg38). The gene has 10 exons (reference NM_001183) and encodes Ac45, a type-I transmembrane glycoprotein accessory subunit of the V0 domain of the V-ATPase (PMID 27231034; 32165585).

**Reported variants.** All variants were germline and hemizygous in affected males.

| Variant | Type | Phenotype notes | PMID |
|---|---|---|---|
| c.1284G>A, p.Met428Ile | Missense | Original family 1. Long survival (ages 18–36), deafness, alopecia, proteinuria. In yeast it "appeared indistinguishable from non-mutated Ac45." | 27231034; 32395412 |
| c.431T>C, p.Leu144Pro | Missense | Family 2 | 27231034 |
| c.1036G>A, p.Glu346Lys | Missense, recurrent | Three unrelated sib pairs, with cirrhosis, epilepsy and ID. "most severely compromised" in yeast. ClinVar ID 236241, likely pathogenic with 2 stars per a mirror; not checked against ClinVar directly. | 27231034; https://genebe.net/variant/hg38/rs878853277 |
| c.938A>G, p.Tyr313Cys | Missense | Family 6; also the Semenova transplant case. ACMG VUS (PM2, PP3, PP5) in that report. | 27231034; 37108612 |
| c.649T>A, p.Tyr217Asn; c.542T>G, p.Leu181Arg | Missense | Listed among previously published variants | Table in 32216104 |
| c.221T>C, p.Leu74Pro | Missense, maternally inherited | Two sibs who died of liver failure before age 1. Absent from gnomAD and 1000 Genomes. | 32216104 |
| c.230_232delACT, p.Tyr77del | In-frame deletion, de novo | Identical twins with acute liver failure and no neurological involvement | 35732497 |
| c.111_116del, p.Ala40_Ala41del | In-frame deletion in a poly-Ala tract | Likely pathogenic (ACMG). Iranian infant with infections and seizures, normal liver. | 40927402 |
| c.289-233C>T; c.289-289G>A | Deep intronic splicing variants; the latter de novo | Found only by genome sequencing plus RNA-seq. "ATP6AP1 underexpression and aberrant splicing." | 38878498 |
| Four novel variants (details not retrieved) | — | 11 new patients | 36651831 |

**Classification:** Most variants are pathogenic or likely pathogenic in published reports. At least one (Tyr313Cys) was formally a VUS in the 2023 report despite earlier functional data.

**Population frequency:** the reported variants are absent or ultra-rare in gnomAD (e.g., Leu74Pro, Tyr313Cys per PMIDs 32216104 and 37108612). gnomAD itself was not queried.

**Functional consequence:** partial loss of function, i.e. hypomorphic alleles. Evidence:
- Mutant Ac45 fails to rescue the V-ATPase growth defect in voa1 yeast.
- Patient liver shows "a strong reduction in the expression of the ∼62- and ∼40-kDa Ac45 variants" (PMID 27231034).
- Full-length ATP6AP1 falls to 29% (cortex) and 42% (liver) of control levels, and the mutant protein is less stable on cycloheximide chase (PMID 32216104).
- Complete null alleles have not been reported in humans. Their likely lethality is inferred from the mouse data in section 15.

**Modifier genes, epigenetics, chromosomal abnormalities:** none reported.

---

## 5. Environmental information

There are no environmental, lifestyle or infectious causes. Infections are complications of the immunodeficiency, not causes of the disease. Not applicable otherwise.

---

## 6. Mechanism and pathophysiology

### Causal chain

1. A hemizygous ATP6AP1 variant (missense, in-frame deletion or deep-intronic splice variant) **leads to** reduced amount or stability of Ac45, or loss of its function (PMID 27231034; 32216104; 38878498).
2. Loss of Ac45, which is the functional ortholog of yeast Voa1, **results in** inefficient V0-domain assembly of the vacuolar H⁺-ATPase in the ER. This is shown in yeast complementation; in human cells it is inferred by analogy with yeast. Structurally, "The c ring encloses the transmembrane anchors for cleaved ATP6AP1/Ac45 and ATP6AP2/PRR" (PMID 32165585).
3. Reduced V-ATPase activity **leads to** poor acidification of the Golgi and other secretory and endolysosomal compartments. This is inferred: Golgi pH was not measured in patient cells. In murine cells, Ac45 knockdown "impair[s] intracellular acidification and endocytosis" (PMID 22087256).
4. Abnormal Golgi pH **results in** mislocalized or poorly active glycosyltransferases. This in turn **leads to** truncated N-glycans lacking galactose and sialic acid ("truncated glycans lacking galactose and sialic acid in all patients"), plus O-glycan hyposialylation of apoC-III. Both N- and O-glycosylation are affected (PMID 27231034).
5. From here the mechanism **branches**:
   - **5a. Liver.** Hypoglycosylation and secretory/lysosomal dysfunction in hepatocytes lead to:
     - abnormal serum glycoproteins (type II transferrin);
     - low ceruloplasmin and copper, with hepatic copper accumulation (286.7 µg/g dry weight vs 16.3–44.4 in controls);
     - oxidative stress, with increased ROS in fibroblasts;
     - lysosomal abnormalities.

     These progress to hepatitis, cholestasis, fibrosis/cirrhosis, liver failure and occasionally HCC (PMID 32216104; 36651831). The copper/ROS link to injury is suggested, not proven.
   - **5b. B cells and plasma cells.** Abnormal glycosylation of immunoglobulins (raised high-mannose Man4/Man5GlcNAc2) and probably impaired antibody production lead to hypogammaglobulinemia and recurrent bacterial infections. The immunoglobulin glycan defect persists after liver transplant because it is lymphocyte-intrinsic (PMID 36651831). Jansen 2016 found a B-cell-specific ~50-kDa Ac45 isoform.
   - **5c. Brain.** Ac45 is abundant in neurons as the processed ~40-kDa form. The authors inferred that loss leads to epilepsy, mild intellectual disability and dystonia in some patients (PMID 27231034; 36651831).
   - **5d. Other tissues.** Hearing loss, alopecia, proteinuria and connective-tissue or cutis laxa features have no demonstrated mechanism (PMID 32395412; 35732497).

### Supporting detail

- **Protein processing.** The 62-kDa intact precursor "is proteolytically cleaved by furin." Its form differs by tissue: the 40-kDa form dominates in brain, the 50-kDa form in B cells, and the 62-kDa form in liver. In yeast, the processed C-terminal half functioned only with an added ER-retrieval dilysine motif. In hepatocytes Ac45 sits "mainly ... to the ER, and ER-to-Golgi Intermediate Compartment (ERGIC)" (PMID 27231034).
- **Related disorders (pathway context).** CCDC115-CDG (PMID 26833332), TMEM199-CDG (PMID 26833330) and ATP6AP2-CDG, in which ATP6AP2 variants reduce binding to ATP6AP1 (PMID 29127204), affect the same V0 assembly machinery. All are "disorder[s] of Golgi homeostasis" with liver involvement.
- **Omics.** RNA-seq showed ATP6AP1 underexpression and aberrant splicing (PMID 38878498). Fractionated plasma N-glycan profiling linked glycan patterns to phenotypes (PMID 36651831). No single-cell, spatial, proteomic, CRISPR-screen or epigenetic data specific to ATP6AP1-CDG were found.

**GO terms**
- GO:0070072 (vacuolar proton-transporting V-type ATPase complex assembly)
- GO:0033179 (proton-transporting V-type ATPase, V0 domain)
- GO:0061795 (Golgi lumen acidification)
- GO:0007042 (lysosomal lumen acidification)
- GO:0006487 (protein N-linked glycosylation)
- GO:0030316 (osteoclast differentiation), from the mouse cell data

**Cell types:** CL:0000182 (hepatocyte); CL:0000236 (B cell); CL:0000786 (plasma cell); CL:0000540 (neuron); CL:0000092 (osteoclast), from model data only.

**Chemicals:** CHEBI:29036 (copper(2+)); CHEBI:12936 (D-galactose) and CHEBI:17012 (N-acetylneuraminic acid), the residues missing from truncated glycans.

---

## 7. Anatomical structures affected

- **Primary:** UBERON:0002107 (liver).
- **Immune system:** B cells and plasma cells, giving the immunodeficiency. UBERON:0002106 (spleen), with splenomegaly.
- **Secondary or variable:**
  - UBERON:0000955 (brain): epilepsy, ID, dystonia.
  - UBERON:0001844 (cochlea): inferred from the sensorineural deafness.
  - UBERON:0002113 (kidney): proteinuria with a normal biopsy (PMID 32395412).
  - Skin and hair, muscle (raised CK), and the pancreas (insufficiency, per FCDGC).
- **Subcellular:** GO:0005789 (endoplasmic reticulum membrane); ERGIC; the Golgi lumen; lysosomes, with abnormalities on hepatic histology (PMID 36651831).
- **Lateralization:** systemic and bilateral (e.g., bilateral deafness). Not otherwise applicable.

---

## 8. Temporal development

- **Onset:** congenital or infantile. Neonatal icterus has been seen (PMID 32216104), jaundice by 3 months (PMID 37108612), and seizures from 45 days (PMID 40927402). Prenatal findings have been reported in de novo twins (PMID 35732497).
- **Course:** chronic and lifelong. It falls into two broad patterns:
  - early, rapidly progressive liver failure with death or transplant in infancy (PMIDs 32216104, 37108612, 35732497);
  - milder chronic disease, in which liver abnormalities may *decrease* with age while hearing loss, alopecia and proteinuria progress (PMID 32395412).
- **Stages:** no formal staging exists.
- **Remission:** none occurs spontaneously. Liver transplantation corrects liver-derived glycoprotein abnormalities but not the immune ones (PMID 36651831; 43010644).
- **Critical period:** the first year of life, because of the risk of fulminant liver failure.

---

## 9. Inheritance and population

- **Inheritance:** HP:0001419 (X-linked recessive inheritance). All affected individuals reported so far are male.
- **Carrier females:** they have normal transferrin IEF. However, 2 of 3 had persistent mild proteinuria and 1 had progressive hearing loss (PMID 32395412). Expression in females is therefore not entirely absent.
- **Penetrance and expressivity:** penetrance appears complete in hemizygous males. Expressivity is markedly variable, both between and within families (PMID 36651831).
- **De novo variants:** documented (PMIDs 35732497, 38878498). Germline mosaicism has not been reported.
- **Founder effect:** no founder has been established. Glu346Lys recurred in three unrelated families (PMID 27231034).
- **Anticipation:** not applicable.
- **Consanguinity:** not relevant to X-linked inheritance, although one case had consanguineous parents (PMID 40927402).
- **Epidemiology:** ultra-rare. FCDGC cites about 30 reported individuals. With the 11 patients from 2016, 11 from 2023 and subsequent reports, the published count is roughly 35–40. This is an estimate from retrieved papers, not an authoritative count.
- **Prevalence, incidence and carrier frequency:** unknown.
- **Geography:** reported in Europe and North America (PMIDs 27231034, 36651831), the Czech Republic (32216104), Poland (32395412), Russia (a Buryat patient; 37108612), Spain (38878498) and Iran (40927402).
- **Sex ratio:** affected individuals are male. Carrier females have only minor findings.

---

## 10. Diagnostics

**Biochemical screening**
- Serum transferrin isoelectric focusing or mass spectrometry shows a type II pattern.
- ApoC-III IEF shows decreased sialylation in most patients (PMID 27231034).
- Plasma N-glycan profiling, including fractionated immunoglobulin glycans with raised Man4/Man5GlcNAc2, detects cases with normal transferrin (PMID 36651831).
- **Caveats:**
  - Transferrin testing may be normal after liver transplant (PMID 37108612) and in some patients with isolated immune deficiency (PMID 36651831).
  - It was "initially diagnosed as idiopathic hepatitis" in one case (PMID 37108612).

**Supporting laboratory tests**
- Liver panel: ALT/AST, ALP, bilirubin, coagulation.
- Copper and ceruloplasmin, which are low.
- Immunoglobulins (IgG/IgA/IgM) and vaccine responses.
- CBC for leukopenia or thrombocytopenia.
- AFP, given the risk of HCC.
- Urine protein.

**Histology:** micronodular cirrhosis (PMID 27231034); lysosomal abnormalities (PMID 36651831); hepatic copper accumulation (PMID 32216104).

**Genetic testing**
- Exome sequencing identified the original cases (PMID 27231034).
- CDG or cholestasis panels that include ATP6AP1 can be used.
- **Genome sequencing plus RNA-seq** is needed for deep-intronic variants missed by exome (PMID 38878498).
- Single-gene or targeted testing is appropriate for family members.
- CMA, karyotype, FISH, mtDNA and repeat-expansion testing have no role.

**Differential diagnosis**
- Other V-ATPase/Golgi-homeostasis CDGs: CCDC115-CDG and TMEM199-CDG (both autosomal recessive, with raised cholesterol, transaminases and ALP; PMIDs 26833332, 26833330) and ATP6AP2-CDG (X-linked; PMID 29127204).
- Wilson disease, because of the low ceruloplasmin and hepatic copper.
- Other causes of neonatal cholestasis.
- Primary antibody deficiencies.
- ATP6V0A2-CDG / cutis laxa.

**Screening:** there is no newborn screening. Cascade testing of maternal relatives is feasible.

---

## 11. Outcome and prognosis

- **Survival:** variable.
  - Early deaths from liver failure: 2 of the original 11 (PMID 27231034), both Leu74Pro sibs before age 1 (PMID 32216104), and an untested brother who died at 23 months (PMID 40927402).
  - Long-term survivors: the Met428Ile family members were alive at 18, 25 and 36 years (PMID 32395412).
  - No formal survival statistics exist.
- **Liver transplantation:** a 2026 systematic review included 5 ATP6AP1-CDG recipients among 12 CDG liver transplants. "Ten of 12 recipients (83.3%) were alive with a functioning graft." Transplant "generally corrected hepatic synthetic dysfunction and liver-derived glycoprotein abnormalities," but "immune, neurological, and pancreatic manifestations persisted." The authors conclude it "should not be considered a systemic cure" (Lipiński et al., *JPGN* 2026; **PMID 43010644**). Results for the ATP6AP1 recipients were not given separately in the abstract.
- **Complications:**
  - cirrhosis, liver failure and HCC (PMID 36651831);
  - severe infections;
  - post-transplant immunosuppression toxicity: tacrolimus-associated ileal perforation and colitis requiring a switch to everolimus (PMID 37108612);
  - deafness.
- **Prognostic factors:** severe neonatal liver disease predicts early death. The genotypes Leu74Pro, Tyr77del and Glu346Lys appear more severe and Met428Ile milder, but this is based on very small numbers. Plasma glycan profiles show "associations with varying phenotypes" (PMID 36651831).
- **QoL and disability:** not formally measured.

---

## 12. Treatment

There is no disease-specific therapy (FCDGC). Management is supportive and directed at the affected organs.

| Intervention | NCIT term | Evidence |
|---|---|---|
| Intravenous immunoglobulin replacement | NCIT:C121331 (Intravenous Immunoglobulin Therapy) | "Several patients were successfully treated with intravenous immunoglobulins" (PMID 27231034). 400 mg/kg monthly plus antimicrobial prophylaxis in the Iranian infant, though infections still broke through (PMID 40927402). |
| Liver transplantation | NCIT:C15271 (Liver Transplantation) | 3 successful transplants in Alharbi 2023 (PMID 36651831); a living-donor transplant at 10 months (PMID 37108612); systematic review (PMID 43010644). |
| Immunosuppression after transplant | NCIT:C1311 (Tacrolimus); NCIT:C48387 (Everolimus) | Severe colitis and perforation on tacrolimus, improved on everolimus (PMID 37108612). This may indicate particular vulnerability, but it is a single case. |
| Antiepileptics (phenobarbital) | — | Single case (PMID 40927402) |
| Cochlear implantation | — | For progressive deafness (PMID 32395412) |
| Ursodiol | NCIT:C1818 (Ursodiol) | No ATP6AP1-specific evidence was retrieved. Listed only as a candidate term for supportive cholestasis care. |

- **Gene, cell, RNA or targeted therapy:** none reported.
- **Clinical trials:** no NCT trials specific to ATP6AP1-CDG were found. The FCDGC natural history study covers CDGs broadly (PMID 38959600; not ATP6AP1-specific).
- **Pharmacogenomics:** not applicable.
- **Treatment algorithm:** no formal guideline exists. A pragmatic approach is to monitor liver function, immunoglobulins, copper, AFP, hearing and proteinuria; use IVIG for hypogammaglobulinemia; and refer for transplant if liver failure develops.

---

## 13. Prevention

- **Primary prevention:** not applicable beyond reproductive options.
- **Genetic counseling:**
  - A carrier mother has a 50% risk of passing the variant to each son.
  - Carrier testing of at-risk female relatives is possible.
  - Prenatal or preimplantation testing is possible once the familial variant is known.
  - De novo cases carry a low recurrence risk, though germline mosaicism cannot be excluded.
- **Secondary prevention:** early transferrin or glycan testing and genetic testing in infants with unexplained cholestasis or hepatitis plus low copper/ceruloplasmin or hypogammaglobulinemia.
- **Tertiary prevention:**
  - IVIG and antimicrobial prophylaxis to prevent infections.
  - HCC surveillance with AFP and imaging. This is an inference from the reported HCC (PMID 36651831), not a guideline.
  - Hearing and renal surveillance in long-term survivors.
- **Vaccination:** responses may be poor (PMID 27231034). No specific vaccine guidance was retrieved.

---

## 14. Other species and natural disease

- **Naturally occurring disease in animals:** none found. OMIA was not queried.
- **Conservation:** Ac45 is the functional ortholog of *Saccharomyces cerevisiae* (NCBITaxon:4932) Voa1 (PMID 27231034). The mouse ortholog *Atp6ap1* (Ac45) is in *Mus musculus* (NCBITaxon:10090) (https://ncbi.nlm.nih.gov/gene/54411).
- *Drosophila melanogaster* (NCBITaxon:7227) has Ac45-related proteins; the neuron-specific VhaAC45RP (CG31030) is required for synaptic vesicle acidification (PMID 34620624).
- **Zoonotic potential:** not applicable.

---

## 15. Model organisms

- **Yeast (*S. cerevisiae* voa1 mutants).** The key functional model. "Processed wild-type Ac45, but not its disease mutants, restored V-ATPase-dependent growth in Voa1 mutant yeast" (PMID 27231034). It can rank variant severity: Glu346Lys is the most severe and Met428Ile behaves like wild type.
- **Mouse.**
  - The Atp6ap1^tm1Mhzh (Ac45-Flox(Neo)) allele: insertion of the neomycin cassette caused CNS developmental disturbances and embryonic lethality. This prevented the intended osteoclast-specific Ctsk-Cre analysis (Qin et al., *PLoS ONE* 2011; **PMID 22087256**; MGI:5638540). The result suggests strong hypomorphism or loss of Ac45 is incompatible with brain development.
  - siRNA knockdown in bone-marrow-derived osteoclasts shows that Ac45 "participates in both osteoclast formation and function" (PMID 22087256).
  - No mouse model reproducing the human hepatic, immune or glycosylation phenotype was found.
- **Human cell models.**
  - Patient fibroblasts show ROS, catalase and LAMP2 changes and protein instability (PMID 32216104).
  - HAP1 cells expressing intronic variants reproduce the splicing defects (PMID 38878498).
  - No iPSC or organoid models were found.
- **Related models.** Liver-specific Atp6ap2 deletion in mice causes serum-protein hypoglycosylation and autophagy defects (PMID 29127204). This is a mechanistic proxy for the shared V0 assembly pathway, not an ATP6AP1 model.
- **Limitations:** there is no in-vivo model with hypomorphic patient alleles, and the immune and liver phenotypes have not been modelled.

---

## Key references

| PMID | Citation |
|---|---|
| 27231034 | Jansen EJ et al., *Nat Commun* 2016 (original description; PMC4894975) |
| 36651831 | Alharbi H et al., *J Inherit Metab Dis* 2023 (11 new patients; N-glycan profiling) |
| 32216104 | Ondruskova N et al., *J Inherit Metab Dis* 2020 (p.Leu74Pro; copper, ROS) |
| 32395412 | Lipiński P et al., *JIMD Rep* 2020 (follow-up; female carriers) |
| 37108612 | Semenova N et al., *Int J Mol Sci* 2023 (liver transplant) |
| 35732497 | Barua S et al., *Cold Spring Harb Mol Case Stud* 2022 (de novo p.Tyr77del twins) |
| 38878498 | Morales-Romero B et al., *Mol Genet Metab* 2024 (deep intronic variants) |
| 40927402 | Jabbaripour Sarmadian A et al., *Clin Case Rep* 2025 (normal liver function) |
| 43010644 | Lipiński P et al., *JPGN* 2026 (systematic review of liver transplant in CDG) |
| 32165585 | Abbas YM et al., *Science* 2020 (V-ATPase structure) |
| 22087256 | Qin A et al., *PLoS ONE* 2011 (Ac45 in osteoclasts; mouse lethality) |
| 26833330 | Jansen JC et al., *AJHG* 2016 (TMEM199-CDG, related disorder) |
| 26833332 | Jansen JC et al., *AJHG* 2016 (CCDC115-CDG, related disorder) |
| 29127204 | Rujano MA et al., *J Exp Med* 2017 (ATP6AP2-CDG, related disorder) |
| 34620624 | Dulac A et al., *eNeuro* 2021 (Drosophila VhaAC45RP) |

**Other sources:**
- Frontiers in CDG Consortium page: https://fcdgc.rarediseasesnetwork.org/diseases-studied/atp6ap1-congenital-disorder-glycosylation-atp6ap1-cdg
- ClinVar mirror for Glu346Lys: https://genebe.net/variant/hg38/rs878853277
- MGI allele: https://www.informatics.jax.org/allele/MGI:5638540
- Ontology IDs verified through the EBI OLS4 API: https://www.ebi.ac.uk/ols4/
- HGNC record: https://rest.genenames.org/fetch/symbol/ATP6AP1

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 19 |
| Resolved | 19 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 12 |
| Quoted claims found in source | 11 |
| Quoted claims **not** found in source | 1 |
| References weighed for topical relevance | 19 |
| On topic | 15 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:22087256` *(abstract only)*: "impair[s] intracellular acidification and endocytosis"
  - closest text in source: "Using a siRNA-based approach, we show that targeted suppression of Ac45 impairs intracellular acidification and endocytosis, both are prerequisite for osteoclastic bone resorptive function in vitro"

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 63 |
| Resolved | 60 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 2 |
| Terms whose name was checked | 41 |
| Terms named correctly | 41 |
| Terms named as a **different** term | 0 |

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `OMIM:300972` (1 mention)
- `MGI:5638540` (3 mentions)

60 of 63 terms resolved to a current term; the rest could not be looked up either way.