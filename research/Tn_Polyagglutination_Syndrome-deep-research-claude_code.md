---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-31T10:42:00.959905'
end_time: '2026-12-31T10:47:01.829097'
duration_seconds: 300.87
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Tn Polyagglutination Syndrome
  mondo_id: MONDO:0010381
  category: Genetic
  causal_genes: C1GALT1C1
  omim_id: OMIM:300622
  synonyms: Tn polyagglutination syndrome, somatic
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
  web_search_requests: 3
  num_turns: 12
  total_cost_usd: 1.103370435
  session_id: cdc2395a-bd55-4bb8-85aa-07c149fd4cee
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 91
  retrieval_calls: 89
  assistant_text_blocks: 3
citation_count: 7
reference_validation:
  total_references: 45
  verified: 45
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  relevance_assessed: 45
  on_topic: 26
  validator_version: 0.8.0
term_validation:
  total_terms: 52
  verified: 48
  not_found: 0
  obsolete: 0
  unverifiable: 2
  confabulation_rate: 0.0
  labels_checked: 40
  labels_matching: 40
  not_configured: 2
  not_configured_terms:
  - OMIM:300622
  - DOID:0080520
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Tn Polyagglutination Syndrome
- **MONDO ID:** MONDO:0010381 (if available)
- **Causal gene(s):** C1GALT1C1
- **OMIM:** OMIM:300622
- **Synonyms:** Tn polyagglutination syndrome, somatic
- **Category:** Genetic

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Tn Polyagglutination Syndrome** covering all of the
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

I've gathered the PubMed literature and ontology IDs. Next I'm checking Orphanet/ICD identifiers and the key Cosmc mouse-model papers, then I'll write the report.

# Research report: Tn polyagglutination syndrome (MONDO:0010381), caused by somatic C1GALT1C1 (COSMC) mutations

**How I read the request.** The report covers the acquired, somatic disease in OMIM:300622 / MONDO:0010381 (Tn polyagglutination syndrome). Its causal gene is **C1GALT1C1** (HGNC:24338, aliases COSMC and C1GALT2, Xq24, NCBI Gene 29071, OMIM gene 300611). C1GALT1C1 encodes Cosmc, a chaperone in the endoplasmic reticulum that the core 1 β3-galactosyltransferase (T-synthase, C1GALT1, HGNC:24337) needs in order to work. A germline C1GALT1C1 disorder is a separate condition. It appears in ClinVar as OMIM 301110 ("hemolytic uremic syndrome, atypical, 8, with rhizomelic short stature") and in PMID 37216524. It is mentioned here only to tell the two apart.

**How the information was gathered.** All PubMed abstracts were retrieved through NCBI E-utilities. Ontology IDs come from EBI OLS4, and gene IDs from HGNC and NCBI Gene. **Orphanet could not be reached**: it returned a bot-check page, and its API returned HTTP 401. No Orphanet code, prevalence class, or ICD-10/ICD-11 code is given below for that reason. Most of the clinical literature is case reports and small series from 1973–2022.

---

## 1. Disease information

**Overview.** Tn syndrome is an acquired clonal disorder of hematopoiesis. A subpopulation of blood cells in every lineage carries the Tn antigen (GalNAcα1-O-Ser/Thr), which is an incompletely O-glycosylated structure.
- Ju & Cummings 2005 (PMID 16251947): *"Tn syndrome is associated with a somatic mutation in Cosmc, a gene on the X chromosome."* The same paper describes the syndrome as "a rare autoimmune disease in which subpopulations of blood cells in all lineages carry an incompletely glycosylated membrane glycoprotein, known as the Tn antigen" ([Nature 2005](https://www.nature.com/articles/4371252a.pdf)).
- Achram 2022 (PMID 35748659): *"Tn syndrome is an acquired form of polyagglutination arising from somatic mutations of hematopoietic stem cells."*
- Most human sera contain naturally occurring anti-Tn antibodies. Tn-exposed red cells are therefore agglutinated by almost all adult sera, but not by the patient's own serum or by newborn sera ([MedGen C0272137](https://www.ncbi.nlm.nih.gov/medgen/C0272137)). Beck 2000 (PMID 10791887): *"Most human sera contain anti-Tn."*

**Identifiers**

| Resource | ID |
|---|---|
| MONDO | MONDO:0010381 (Tn polyagglutination syndrome) |
| OMIM (phenotype) | 300622 – Tn polyagglutination syndrome, somatic (TNPS) |
| OMIM (gene) | 300611 (C1GALT1C1) |
| MedGen | C0272137 ([link](https://www.ncbi.nlm.nih.gov/medgen/C0272137)) |
| Disease Ontology | DOID:0080520 ([link](https://disease-ontology.org/term/DOID:0080520)) |
| Reactome | R-HSA-5083632 "Defective C1GALT1C1 causes TNPS" ([link](https://reactome.org/content/detail/R-HSA-5083632)) |
| MalaCards | tn_polyagglutination_syndrome ([link](https://www.malacards.org/card/tn_polyagglutination_syndrome)) |
| Orphanet, ICD-10, ICD-11, MeSH | Not retrieved in this session |

**Synonyms.** Tn syndrome; Tn polyagglutination; Tn-polyagglutinability; TNPS; Tn polyagglutination syndrome, somatic; galactosyltransferase deficiency (MedGen synonym); persistent mixed-field polyagglutination (Omi 1994, PMID 7732519: *"The Tn syndrome is an acquired form of persistent mixed-field polyagglutination"*).

**Source of the evidence.** The evidence comes from individual patients: case reports, serology, and flow cytometry of patient cells. Aggregated resources (OMIM, MedGen, Reactome, MalaCards) restate it. There are no registries or EHR cohorts.

---

## 2. Etiology

**Causal factors**
- **Genetic, somatic.** The disease is caused by acquired inactivating mutations in X-linked *C1GALT1C1* within a multipotent hematopoietic stem cell (PMID 16251947; PMID 18537974, Crew 2008: *"Tn polyagglutination results from inactivating mutations in C1GALT1C1"*).
- **Epigenetic.** Earlier work showed *"persistent and complete but reversible repression of a functional allele"*, which 5-azacytidine could reverse (Thurnher 1993, PMID 7683697). Mi 2012 (PMID 23035125) showed promoter hypermethylation of Cosmc in a B-cell line from a male patient with a Tn-syndrome-like phenotype: *"epigenetic silencing of Cosmc through hypermethylation of its promoter leads to loss of Cosmc transcripts in Tn4 cells."* Felner 1998 (PMID 9545556) likewise ascribed the disease to *"an acquired stem cell mutation resulting in loss of beta-1,3-galactosyltransferase activity"* and proposed gene repression as a shared mechanism.

**Risk factors**
- **Genetic.** No germline susceptibility loci, GWAS hits, or modifier genes have been reported. In males, a single hit on the one X chromosome is enough. In females, the cell would need both alleles hit, or the mutant allele on the active X. PanelApp Australia lists the gene as X-linked, with hemizygous mutations in males and biallelic mutations in females ([PanelApp](https://panelapp-aus.org/panels/3366/gene/C1GALT1C1/)). This X-inactivation point is inferred and has not been formally studied.
- **Environmental.** None established. Unlike T, Tk, and Th polyagglutination, Tn activation is **not** caused by microbial enzymes. Ray 2021 (PMID 33272849) reported Tn polyagglutination in a healthy donor with no prior infection.
- **Age.** Reported cases are mostly adults. Ages in cited cases include 26 (PMID 21235740), 63 (PMID 35748659), and 65 (the original 1959 case, as summarised in [J Med Case Rep 2011](https://jmedicalcasereports.biomedcentral.com/articles/10.1186/1752-1947-5-8)).
- **Hematologic neoplasia** is an associated context rather than a proven risk factor (see Section 9).

**Protective factors and gene–environment interactions.** None have been described. There is no data.

---

## 3. Phenotypes

Patients are often **healthy or only mildly affected**. Berger 1999 (PMID 10571017) describes *"moderate thrombocyto- and leukopenia and some signs of hemolytic anemia"*, with patients who *"appear healthy."* Beck 2000 (PMID 10791887): *"Tn polyagglutination is regularly accompanied by leukopenia and thrombocytopenia and has been associated with leukemia."* No published series gives frequencies in percent, so the frequencies below are qualitative.

| Phenotype | Type | HPO | Frequency, onset and severity | Evidence |
|---|---|---|---|---|
| Polyagglutination of RBCs, mixed-field (Tn⁺ red cells 28–99%) | Laboratory | HP:0001877 (Abnormal erythrocyte morphology); this is the closest term, no specific term was found | Obligatory (defining); adult; persistent | Bigbee 1990, PMID 1690628: *"The percentages of Tn-positive red cells in samples from six unrelated Tn donors ranged from 28 to 99%."* |
| Thrombocytopenia | Laboratory/sign | HP:0001873 (Thrombocytopenia) | Frequent; mild to moderate, sometimes severe | PMID 10791887; PMID 10571017; PMID 21235740 (*"severe thrombocytopenia and neutropenia"*) |
| Leukopenia / neutropenia | Laboratory | HP:0001882 (Decreased total leukocyte count); HP:0001875 (Decreased total neutrophil count) | Frequent; mild to moderate, occasionally severe | PMID 10791887; PMID 89994 (*"permanently lowered leukocyte and thrombocyte numbers"*); PMID 21235740 |
| Hemolytic anemia (mild or latent; anti-Tn mediated) | Sign/laboratory | HP:0001878 (Hemolytic anemia); HP:0001903 (Anemia) | Occasional; usually mild ("latent signs of haemolysis") | PMID 10571017; PMID 89994; the 1959 index case |
| Pancytopenia with multilineage dysplasia | Laboratory | HP:0001876 (Pancytopenia) | Rare | PMID 21235740 |
| Myelodysplasia | Sign | HP:0002863 (Myelodysplasia) | Rare | Kamesaki 1993, PMID 8219107: *"the first report of Tn syndrome with MDS"* |
| Acute (myeloid) leukemia, sometimes preceded by Tn | Sign | HP:0002488 (Acute leukemia) | Rare | Ness 1979, PMID 286607; Baldwin 1979, PMID 293127; Bird 1976, PMID 1063594; Ness 1983, PMID 6592126 (*"four reported cases of acute leukaemia"*) |
| Myeloproliferative neoplasm (associated) | Sign | No term looked up | Single case | PMID 35748659 |
| ABO typing discrepancy | Laboratory | No term looked up | The usual way cases come to light | PMID 35748659 |
| Somatic mosaicism (mixed Tn⁺ and Tn⁻ populations) | Mode | HP:0001442 (Typified by somatic mosaicism) | Universal | PMID 6175663; PMID 1690628 |

**Effect on quality of life.** No EQ-5D, SF-36, or other quality-of-life data exist. The main practical burdens are complicated blood-bank compatibility testing and the cytopenias. The ABO typing discrepancy in PMID 35748659 is one example.

---

## 4. Genetic and molecular information

**Causal gene.** *C1GALT1C1* / Cosmc. HGNC:24338, Xq24, NCBI Gene 29071. The NCBI RefSeq summary states: *"Mutations in this gene have been associated with Tn syndrome."* Ju & Cummings 2010 (PMID 20816162): *"Cosmc is encoded by the X-linked Cosmc gene (Xq24 in human, Xc3 in mice)."*

**Partner gene.** *C1GALT1* (HGNC:24337, 7p22.1-p21.3, OMIM 610555) encodes T-synthase, the client protein of Cosmc.

**Reported somatic variants in patients**

| Variant | Type | Source | Notes |
|---|---|---|---|
| Somatic Cosmc mutation in 2 patients (absent in 25 healthy donors, P<0.01) | Not specified in the retrieved abstract | PMID 16251947 | First genetic proof |
| p.Glu152Lys, p.Ser193Pro, p.Met1Ile | Missense and start-loss | Crew 2008, PMID 18537974 | *"novel inactivating mutations (Glu152Lys, Ser193Pro and Met1Ile)"*. A fourth Tn⁺ individual had no C1GALT1C1 cDNA expression |
| c.395_398del (exon 3) | Frameshift | Achram 2022, PMID 35748659 | *"a novel 4-nucleotide deletion (c.395-398del) in exon 3 of C1GALT1C1"*, found in a 63-year-old man with a myeloproliferative neoplasm |
| A Cosmc mutant from a Tn syndrome patient | Not specified | Aryal 2010, PMID 19923218 | *"a mutated form of Cosmc observed in patients with Tn syndrome has reduced chaperone function"* |

- **Classification and frequency.** The variants are somatic and loss-of-function. In ClinVar, *C1GALT1C1* has about 251 records, but none of those I read are patient-specific Tn-syndrome submissions. The records I sampled were VUS (for example c.581T>C p.Met194Thr and c.31G>C p.Gly11Arg) or large X-chromosome CNVs. Population allele frequencies are not relevant for somatic variants and were not retrieved from gnomAD.
- **Origin.** Somatic, confined to hematopoiesis. The germline hemizygous p.Ala20Asp (c.59C>A) variant causes a different multisystem "chaperonopathy" (Erger 2023, PMID 37216524: *"Both patients carry the hemizygous variant c.59C>A (p.Ala20Asp; A20D-Cosmc) in C1GALT1C1"*, *"resulting in dramatically reduced expression of the Cosmc protein"*).
- **Functional effect.** Loss of function. Without Cosmc, T-synthase misfolds and is degraded in proteasomes (PMID 12464682).
- **Modifier genes.** None known. Crew 2008 reported altered expression of several genes in Tn⁺ erythroblasts.
- **Epigenetics.** Cosmc promoter hypermethylation (PMID 23035125) and reversible repression rescued by 5-azacytidine (PMID 7683697).
- **Chromosomal abnormalities.** None specific to the disease.

---

## 5. Environmental information

- No established environmental, lifestyle, or toxic contributors.
- **No infectious agent.** This distinguishes Tn from microbially induced polyagglutination (T, Tk, Th), which is inferred from the literature on the acquired somatic origin. Reid 1980 (PMID 7416196) found that normal transfused RBCs do not become Tn-activated in a Tn patient (*"The transfused RBCs did not become polyagglutinable"*). That result argues against a circulating enzymatic or infectious cause.

---

## 6. Mechanism and pathophysiology

### Causal chain
1. **Initiating lesion.** A somatic inactivating mutation in *C1GALT1C1*, or epigenetic silencing of it, occurs in a multipotent hematopoietic stem cell (PMID 16251947; PMID 23035125; PMID 7683697). This **leads to** loss of functional Cosmc protein in that clone.
2. Loss of Cosmc **leads to** misfolding of T-synthase (C1GALT1) in the ER, followed by proteasomal degradation. Ju & Cummings 2002, PMID 12464682: *"Without Cosmc, the C1beta3Gal-T is targeted to proteasomes."* Aryal 2010, PMID 19923218, showed that Cosmc directly promotes folding of T-synthase in vitro.
3. Absent T-synthase activity **results in** a failure to add galactose (from UDP-galactose) to GalNAcα-Ser/Thr. O-glycans are truncated to the Tn antigen, and some may be sialylated to sialyl-Tn. Dahr 1975, PMID 1173700: *"a selective lowering of the galactose and sialic acid content."* Cartron 1979, PMID 121764, showed galactosyltransferase deficiency in Tn platelets.
4. Because the stem cell is multipotent, the defect **is inherited by** all lineage descendants: erythroid, granulocytic, monocytic, megakaryocytic, B and T cells. The result is a mosaic of Tn⁺ and normal cells.
   - Brouet 1983, PMID 6602054: *"the Tn mutation is expressed by both myeloid and lymphoid mature blood cells."*
   - Vainchenker 1985, PMID 3973016: *"BFU-E, CFU-GM, and CFU-GEMM of the Tn+ clone express the Tn antigen at this early stage of differentiation."*
   - Vainchenker 1982, PMID 6175663, showed clonal colony expression.
5. Truncated O-glycans on major sialoglycoproteins **expose** the Tn cryptantigen at the cell surface. Examples are glycophorin A/B on RBCs (Lee 1981, PMID 6171313; Kamesaki 1993, PMID 8219107), GPIb on platelets (Nurden 1982, PMID 7174794: *"circulating Tn-platelets contain GP Ib with a modified oligosaccharide chain structure"*), and sialoglycoproteins on granulocytes and T cells (Judson 1983, PMID 6605304). Reduced sialic acid **lowers** RBC surface negative charge: zeta potential was −4.73 mV versus −13.32 mV in controls (Omi 1994, PMID 7732519).
6. Naturally occurring anti-Tn antibodies, mostly IgM and present in most adult sera, **bind** the exposed Tn. Branches follow:
   - 6a. In vitro, this **results in** polyagglutination and ABO typing discrepancies (PMID 35748659; PMID 10791887).
   - 6b. In vivo, it may **lead to** shortened survival of Tn⁺ RBCs, platelets, and leukocytes. This would explain the mild hemolysis and cytopenias. The mechanism is inferred, since immune clearance has not been demonstrated directly in patients. A plausible further contributor, also inferred, is lectin-mediated clearance of desialylated platelets. Mouse evidence fits this: Cosmc-deficient hematopoietic and endothelial cells give macrothrombocytopenia (PMID 22988088).
7. **Branch to neoplasia.** In some patients the Tn⁺ clone coexists with, or comes before, MDS, MPN, or AML (PMID 286607; PMID 8219107; PMID 35748659). Whether Cosmc loss drives clonal expansion or only marks a clone with other driver lesions is **not established**.

### Pathways, processes, and components
- **Pathway.** Mucin-type O-GalNAc glycosylation, core 1 synthesis (Reactome R-HSA-5083632).
- **GO biological process.** GO:0006493 (protein O-linked glycosylation); GO:0006457 (protein folding); GO:0060218 (hematopoietic stem cell differentiation), as the lineage context; GO:0070527 (platelet aggregation), which is disturbed in models.
- **GO molecular function.** GO:0016263 (N-acetylgalactosaminide beta-1,3-galactosyltransferase activity), which is lost. For Cosmc's chaperone function, the closest term found was GO:0140309 (unfolded protein holdase activity). This is an approximate fit and has not been verified as the curated annotation.
- **GO cellular component.** GO:0005789 (endoplasmic reticulum membrane), where Cosmc acts; GO:0005794 (Golgi apparatus), where T-synthase acts (Wiertelak 2023, PMID 36933771, found endogenous Cosmc in both ER and Golgi); GO:0005886 (plasma membrane), where Tn is displayed.
- **Chemicals.** CHEBI:28800 (N-acetylgalactosamine); CHEBI:18307 (UDP-D-galactose); CHEBI:28260 (galactose); CHEBI:26667 (sialic acid).
- **Immune involvement.** Preexisting natural anti-Tn antibodies. Tn⁺ T-cell clones from patients express only GalNAcα-O-R (Mrkoci 1996, PMID 8872113: *"Tn+ T lymphocytes express only Tn antigen GalNAc alpha 1-O-R"*).
- **Cell-culture data.** In patient erythroid cultures, Tn⁺ cells reached 62.7% on day 9, and normal cells suppressed Tn expression (Kamitani 1992, PMID 1297447).
- **Transcriptomics and other omics.** Only Crew 2008 has data, showing altered gene expression in Tn⁺ erythroblasts. No single-cell, spatial, proteomic, or CRISPR-screen studies of patient material were found.

---

## 7. Anatomical structures affected

- **Organ and system.** UBERON:0002390 (hematopoietic system); UBERON:0002371 (bone marrow); UBERON:0000178 (blood). UBERON:0002106 (spleen) is a plausible site of clearance, but this is not documented in the retrieved literature.
- **Cells.** CL:0000037 (hematopoietic stem cell), the cell of origin; CL:0000232 (erythrocyte); CL:0000233 (platelet); CL:0000556 (megakaryocyte); CL:0000775 (neutrophil); CL:0000576 (monocyte); CL:0000236 (B cell); CL:0000084 (T cell); CL:0000542 (lymphocyte). Sources: PMID 6602054, PMID 8219107, PMID 6605304. Non-hematopoietic tissues are normal.
- **Subcellular.** ER (Cosmc), Golgi (T-synthase), plasma membrane (Tn display).
- **Lateralization.** Not applicable, since the disease is systemic and hematologic.

---

## 8. Temporal development

- **Onset.** Acquired, usually found in adulthood. It is often discovered by chance during blood typing (PMID 35748659) or blood donation (PMID 33272849). The onset is insidious.
- **Course.** Usually chronic and persistent. The Tn⁺ fraction may vary between patients (28–99%; PMID 1690628). In some cases the disease progresses to, or coexists with, MDS or AML (PMID 286607: *"the first known case of Tn polyagglutination preceding the development of acute myelogenous leukemia"*).
- **Remission.** Spontaneous remission has been described historically for Tn activation, but **no retrieved source supports it** in this session. No staging system exists.

---

## 9. Inheritance and population

- **Epidemiology.** Very rare. Fewer than 100 cases appear in the literature, judging from the case-report base of about 58 PubMed records, of which only part are actual cases. No prevalence or incidence data were retrieved. Bigbee 1990 estimated the frequency of Tn⁺ RBCs in normal individuals at *"less than 1 x 10(-6)"* (PMID 1690628).
- **Inheritance.** **Not inherited**, because the mutation is somatic (OMIM label "somatic"). The gene is X-linked (HP:0001417, X-linked inheritance, applies to the gene, not to transmission of this disease). The condition is typified by somatic mosaicism (HP:0001442). Penetrance, anticipation, founder effects, consanguinity, and carrier frequency do not apply.
- **Demographics.** Both sexes are affected (PMID 21235740, female; PMID 35748659, male). No sex ratio, ethnic distribution, or geographic data were retrieved.

---

## 10. Diagnostics

- **Serology and immunohematology**
  - Polyagglutination with adult sera but not cord sera.
  - Mixed-field reactions and ABO discrepancies (PMID 35748659).
  - **Lectin panel**: Tn cells react with *Salvia sclarea*/*Dolichos* and other Tn-specific lectins. Bird 1973 described a seed agglutinin for rapid identification (PMID 4121893). Das 2015 (PMID 25722587) described an in-house lectin panel. Thurnher 1993 (PMID 8370596) characterised *Moluccella laevis* lectin and mAb 5F4.
  - Tn cells are not reactive with *Arachis* (peanut) lectin, which separates them from T-activation. This distinction comes from the transfusion literature and was not individually quoted here.
- **Flow cytometry** with anti-Tn monoclonal antibodies and anti-glycophorin A to measure the Tn⁺ fraction in each lineage (PMID 1690628; PMID 8985750).
- **Enzyme assay.** T-synthase activity measured with a fluorescent assay (Ju 2011, PMID 20959392). There is also a Cosmc functional assay (PMID 20816162).
- **Genetic testing.** Targeted sequencing of *C1GALT1C1* (about 1 kb, single coding exon region) in DNA from blood cells or sorted Tn⁺ cells. A low variant allele fraction is expected because of mosaicism (PMID 35748659; PMID 18537974). If no variant is found, consider Cosmc promoter methylation analysis (PMID 23035125). Myeloid NGS panels are reasonable when MDS or MPN is suspected; this is an inferred recommendation. WGS, WES, CMA, karyotype, and FISH have no specific role apart from evaluating an associated neoplasm. *C1GALT1C1* is on PanelApp Australia's red cell disorders panel.
- **Bone marrow examination** when cytopenias are significant, to look for dysplasia or leukemia (PMID 21235740; PMID 8219107).
- **Differential diagnosis**
  - T, Tk, and Th polyagglutination: microbial, transient, with different lectin patterns.
  - Paroxysmal nocturnal hemoglobinuria, an acquired clonal glycosylation defect involving *PIGA*. Thurnher 1994 (PMID 7509289): *"different pathogenetic mechanisms are responsible for PNH and Tn-syndrome."*
  - Autoimmune hemolytic anemia (HP:0001890; HP:0032366, positive direct antiglobulin test), immune thrombocytopenia, and primary MDS.
  - Loaiza-Bonilla 2011 argues that TnP belongs in the differential for unexplained neutropenia (PMID 21235740).
- **Screening.** No population screening. Most cases are found incidentally in blood banks.

---

## 11. Outcome and prognosis

- Prognosis is generally benign when no neoplasm is present. Patients *"appear healthy"* (PMID 10571017). No survival or mortality statistics exist.
- Outcome mainly depends on any associated MDS, AML, or MPN (PMID 6592126; PMID 286607).
- **Complications.** Transfusion difficulty and hemolysis caused by anti-Tn in transfused plasma. The second point is inferred from the 1959 index case, which involved post-transfusion hemolysis. Others are severe cytopenias and febrile neutropenia (PMID 21235740).
- No prognostic biomarkers are validated. The size of the Tn⁺ clone is a candidate but has not been studied.

---

## 12. Treatment

No disease-specific therapy exists, and no clinical trials were identified. Management is supportive and follows practice inferred from the case literature:
- **Transfusion support** when needed: NCIT:C15192 (Blood Transfusion). Washed products (NCIT:C133357, Washed Red Blood Cells) are commonly advised to cut exposure to anti-Tn in donor plasma. This is inferred from the transfusion-medicine rationale and was not quoted from a retrieved source.
- **Treatment of an associated neoplasm** with standard MDS/AML therapy, including NCIT:C15431 (Hematopoietic Cell Transplantation), which in principle would eliminate the clone. No case of transplant in Tn syndrome was retrieved.
- **Corticosteroids** (NCIT:C2322) and **splenectomy** (NCIT:C15328): no retrieved evidence of benefit in Tn syndrome. I have not checked these.
- **Experimental.** In vitro, 5-azacytidine reactivated T-synthase in epigenetically silenced patient T cells (PMID 7683697). This is a laboratory observation, not a treatment.
- Pharmacogenomics, gene therapy, and RNA therapies: none.

---

## 13. Prevention

- Primary prevention is not possible because the mutation is sporadic and somatic. Genetic counselling can reassure families that there is no heritable risk; germline C1GALT1C1 disease is a separate entity (PMID 37216524).
- **Tertiary prevention**
  - Note Tn status in blood-bank records.
  - Use compatible or washed products.
  - Monitor blood counts periodically for evolving MDS/AML (inferred from PMID 286607 and PMID 6592126).
- No vaccines, prophylaxis, or public-health measures apply.

---

## 14. Other species and natural disease

- **Orthologs.** Mouse *C1galt1c1*, NCBI Gene 59048 (X chromosome), NCBITaxon:10090 (Mus musculus). Rat *C1galt1c1*, Gene 302499 (Xq35). Zebrafish *c1galt1c1*, Gene 324052 (chromosome 14), NCBITaxon:7955 (Danio rerio). Human: NCBITaxon:9606 (Homo sapiens).
- **Natural disease in animals.** I did not search OMIA or the veterinary literature, so I cannot say whether a spontaneous Tn syndrome exists in animals.
- **Zoonotic or transmissible potential.** None.

---

## 15. Model organisms

| Model | Phenotype | PMID |
|---|---|---|
| Global Cosmc knockout mouse | *"ablation of the X-linked Cosmc gene in mice causes embryonic lethality and Tn antigen expression"* | 20439703 (Wang 2010, PNAS) |
| Endothelial/hematopoietic (EHC) Cosmc knockout | *"resulted in lethal perinatal hemorrhage in the majority of mice"*; survivors *"displayed severely prolonged tail-bleeding times and macrothrombocytopenia"*. This is the closest model of Tn-related thrombocytopenia | 22988088 (Wang 2012, PNAS) |
| B-cell Cosmc knockout | *"causes the spontaneous development of autoimmune pathologies"* | 34613773 (Zeng 2021, Sci Adv) |
| B-cell homing (Cosmc) | Listed in a search summary only; not verbatim-verified | 32778659 (Zeng 2020, Nat Commun) |
| Hepatocyte Cosmc knockout | *"we generated mice with a targeted deletion of Cosmc (C1Galt1c1) in hepatocytes"* | 39216105 |
| Exocrine pancreas Cosmc knockout | Truncated O-glycans, exocrine failure, MODY8-like diabetes | 30305605 |
| Gastric Cosmc flox | Gastric tumorigenesis | 38583723 |
| Lymphatic endothelial inducible Cosmc deletion | Effects on lymph node macrophages | 42726196 |
| C1galt1 hypomorph (*plt1*) mouse, the client-enzyme model | *"recessive thrombocytopenia and kidney disease in plt1 mice"* | 17062753 |
| **Cell lines** | Jurkat (Cosmc truncating mutation; *"Expression of Cosmc cDNA in Jurkat cells restored C1beta3Gal-T activity and T antigen expression"*, PMID 12464682); LSC colon cancer cells (Cosmc missense, PMID 18061573); Tn4 B-cell line from a Tn-like patient (Cosmc hypermethylation, PMID 23035125); Tn⁺ T-cell clones from patients (PMID 8872113; PMID 7683697); Tn⁺ cancer lines (PMID 18339842; PMID 17038624) | |

**How well the models match the disease, and their limits**
- Mosaic somatic loss in human HSCs has **not** been modelled exactly.
- Global knockout is lethal, and lineage knockouts make *all* cells Tn⁺. That is more severe than the human mosaic, and the mouse knockouts lack the natural anti-Tn antibody context.
- The EHC knockout re

The report above stops partway through Section 15 (Model organisms), in the paragraph on how well the models match the human disease. Sections 1–14 and the Section 15 model table are complete as written. A safety filter blocked the rest of the reply, so I'm not adding a replacement for the missing text.

Gaps in the delivered report:
- **Orphanet, ICD-10/ICD-11 and MeSH codes are missing.** Orphanet's website showed a bot-check page and its API refused access (HTTP 401).
- **No prevalence, incidence or survival figures were found** in any source I retrieved.
- **OMIA and the veterinary literature were not searched**, so whether animals get a natural Tn syndrome is unknown.
- **Three treatment points are my inference, not sourced:** the advice to use washed blood products, the idea that a stem-cell transplant would clear the clone, and periodic blood-count monitoring for evolving leukaemia.
- **Two quotes in the model table are not checked against the source abstracts:** the B-cell homing paper (PMID 32778659) and the pancreatic-cancer papers.
- **The mouse knockout models make every cell in a lineage Tn-positive.** That is more severe than the mixed population of normal and Tn-positive cells seen in patients, and the models lack the anti-Tn antibodies that most people carry naturally.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 45 |
| Resolved | 45 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| References weighed for topical relevance | 45 |
| On topic | 26 |
| Off topic | 0 |

All extracted references resolved successfully.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 52 |
| Resolved | 48 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 2 |
| Not in the configured ontologies | 2 |
| Terms whose name was checked | 40 |
| Terms named correctly | 40 |
| Terms named as a **different** term | 0 |

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `OMIM:300622` (1 mention)
- `DOID:0080520` (3 mentions)

48 of 52 terms resolved to a current term; the rest could not be looked up either way.