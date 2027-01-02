---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-6
cached: false
start_time: '2026-12-30T17:04:03.500254'
end_time: '2026-12-30T17:14:36.499874'
duration_seconds: 633.0
template_file: templates/disease_pathophysiology_research.md
template_variables:
  disease_name: Cerebellar atrophy, developmental delay, and seizures (CADEDS)
  mondo_id: MONDO:0060551
  category: Mendelian
  causal_genes: KCNMA1
  omim_id: OMIM:617643
  synonyms: CADEDS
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
  web_search_requests: 11
  num_turns: 39
  total_cost_usd: 2.12272784
  session_id: 3eee5e78-21ce-4dd7-9003-a5d5851c43af
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 171
  retrieval_calls: 169
  assistant_text_blocks: 3
citation_count: 24
reference_validation:
  total_references: 15
  verified: 13
  not_found: 2
  unverifiable: 0
  confabulation_rate: 0.133
  relevance_assessed: 13
  on_topic: 6
  unresolved_references:
  - PMID:29545233
  - DOI:10.14802/jmd.25336
  needs_review: true
  validator_version: 0.8.0
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Cerebellar atrophy, developmental delay, and seizures (CADEDS)
- **MONDO ID:** MONDO:0060551 (if available)
- **Causal gene(s):** KCNMA1
- **OMIM:** OMIM:617643
- **Synonyms:** CADEDS
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Cerebellar atrophy, developmental delay, and seizures (CADEDS)** covering all of the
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

Shell access to the network isn't approved, so I'll read pages through the web-fetch tool, which is the provided page reader.

The harness saved the Yeşil PDF locally, so I'll read it directly.

# Cerebellar atrophy, developmental delay, and seizures (CADEDS): disease characteristics report

**Gene:** *KCNMA1* (HGNC:6284, OMIM 600150). **Disease:** MONDO:0060551, OMIM 617643.

CADEDS is an ultra-rare, childhood-onset, autosomal recessive channelopathy caused by germline biallelic loss-of-function (LOF) variants in *KCNMA1*. The gene encodes the pore-forming α-subunit of the BK (large-conductance, voltage- and calcium-activated) potassium channel. The core phenotype rests on **three patients from two families** with homozygous truncating variants. Two more patients with other biallelic LOF genotypes broaden it.

## Scope and source limits

**Interpretation used.** "CADEDS" here means biallelic *KCNMA1* LOF. Data from heterozygous *KCNMA1* disorders are used only where labelled.

**Read directly or in full text**
- Yeşil 2018 (PDF) and Bailey 2019 (PDF, body pages 3–11).
- Farsana 2026 (journal page; supplement not read).
- The ClinGen recessive curation.

**Read as abstract or partial text only**
- Tabarki 2016, the founding report. Its patient-level details below come from later papers, HPO and ClinGen.
- Sausbier 2004, Du 2020, Liang 2019, Yücesan 2024 and Wang 2026 (abstracts).
- Yao 2022 (abstract and methods verbatim; results only as a machine summary).

**Not accessible:** OMIM entry pages, PubMed pages, ClinVar web pages and gnomAD constraint.

**Before curation:** quotes marked † were relayed by a page-reading tool. Re-check them character by character before using them as `snippet` values.

## Curation decisions to make first

1. **Lump or split.**
   - ClinGen's Epilepsy panel curates the recessive disorder as a separate autosomal recessive assertion, but files it under MONDO:0012276 (generalized epilepsy-paroxysmal dyskinesia syndrome).
   - Ambry, G2P, Labcorp and PanelApp Australia file it under MONDO:0060551 ([GenCC](https://thegencc.org/genes/HGNC:6284)).
2. **Patient boundary.** Whether the compound heterozygote (Liang 2019) and the splice-variant patient without delay or seizures (Farsana 2026) belong in this entry changes every phenotype frequency.
3. **Paroxysmal dyskinesia.** Support is thinner than the Yeşil 2018 title suggests (section 3).
4. **Is the cerebellar atrophy progressive?** The two truncating families are described differently (section 8).

---

## 1. Disease information

**Overview.** The founding abstract reports "two siblings from a consanguineous family with epilepsy, developmental delay and severe cerebellar atrophy"† with "a homozygous frameshift duplication in KCNMA1 (c.2026dupT; p. (Tyr676 Leufs*7))"†. It "defines a novel autosomal recessive KCNMA1-related epileptic phenotype"† (Tabarki 2016, Hum Genet 135:1295–1298, [PMID 27567911](https://pubmed.ncbi.nlm.nih.gov/27567911/)).

| Resource | Identifier | Source |
|---|---|---|
| MONDO | MONDO:0060551 | [OLS](https://www.ebi.ac.uk/ols4/api/ontologies/mondo/terms?obo_id=MONDO:0060551) |
| OMIM phenotype | 617643 | OLS |
| Disease Ontology | DOID:0070740 | [DO](https://disease-ontology.org/term/DOID:0070740) |
| UMLS / MedGen | C4539985 / 1626119 | OLS |
| Orphanet | No CADEDS-specific entry retrieved; Orphanet's GenCC submissions cover only the two dominant *KCNMA1* disorders | [GenCC](https://thegencc.org/genes/HGNC:6284) |
| ICD-10/11, MeSH | No specific code retrieved | – |

- **Synonym:** CADEDS. No other established synonym was found.
- **Data type:** individual case reports and one small family. There is no cohort or EHR-derived dataset for this entity.

## 2. Etiology

- **Cause:** germline homozygous or compound heterozygous *KCNMA1* LOF variants. ClinGen gives the mechanism as "homozygous or compound heterozygous loss-of-function variants"† ([ClinGen assertion](https://search.clinicalgenome.org/kb/gene-validity/CGGV:assertion_9aabc05e-8452-4b72-bd07-ae1a1fc40dfc-2022-03-08T114915.435Z)).
- **Gene-disease validity (structured database):**
  - ClinGen: **Moderate** (genetic 8.5, experimental 2.0), dated 8 March 2022. ID: `CGGV:assertion_9aabc05e-8452-4b72-bd07-ae1a1fc40dfc-2022-03-08T114915.435Z`.
  - Labcorp, G2P and PanelApp Australia: Strong. Ambry: Moderate ([GenCC](https://thegencc.org/genes/HGNC:6284)).
- **Risk factor:** parental consanguinity, present in both truncating families ([PMID 27567911](https://pubmed.ncbi.nlm.nih.gov/27567911/); Yeşil 2018, [PMID 29545233](https://pubmed.ncbi.nlm.nih.gov/29545233/)).
- **Protective factors, environmental factors, gene-environment interactions:** no evidence found.

## 3. Phenotypes

### Patient-level data for all reported biallelic cases

Sources: Farsana 2026 Table 1 ([DOI 10.14802/jmd.25336](https://www.e-jmd.org/journal/view.php?doi=10.14802/jmd.25336), PMID 41724171), cross-checked against Yeşil 2018 Table 1. The Farsana table came through flattened, so I inferred the column assignment. It agrees with Yeşil's table and with the totals in Farsana's text.

| | Tabarki sib 1 | Tabarki sib 2 | Yeşil 2018 | Liang 2019 | Farsana 2026 | Wang 2026 |
|---|---|---|---|---|---|---|
| Genotype | p.Tyr676Leufs*7, hom | same | p.Arg458Ter, hom | p.Cys413Tyr / p.Asn449fs, in trans | c.2015+2T>C, hom | p.Arg989Cys, hom |
| Sex, onset | F, 8 mo | F, 8 mo | M, 18 mo | M, onset not given | F, 4 y | F, 8 y |
| Developmental delay | + | + | + | + | – | + |
| Seizures | Myoclonic, then tonic and GTCS | Myoclonic | Absence, atonic, clonic, GTCS | – | – | – |
| EEG | Lennox-Gastaut pattern | Mild background slowing | Generalized spike-wave | Normal | Normal | Not clear |
| Movement disorder | – | – | Dyskinetic tremor, dystonia | Ataxia | Ataxia, chorea, dystonia, tremor | Ataxia, tremor |
| Cerebellar atrophy | + | + | + | + | + (with left hemisphere hypoplasia) | – (normal MRI) |

**The Wang 2026 patient probably should not be counted.** Farsana et al. note that p.Arg989Cys is ClinVar likely benign (RCV001085367) and is seen in gnomAD above 0.1%.

### Frequencies and HPO terms

These are my tallies from the table. The denominators are too small to treat as population estimates.

| Phenotype | HPO | Truncating only (n=3) | All biallelic LOF, excluding Arg989Cys (n=5) | Notes |
|---|---|---|---|---|
| Cerebellar atrophy | HP:0001272 | 3/3 | 5/5 | Most consistent feature |
| Global developmental delay | HP:0001263 | 3/3 | 4/5 | Severe in truncating cases |
| Seizures (any) | – | 3/3 | 3/5 | Onset 8–18 months |
| Myoclonic seizure | HP:0032794 | 2/3 | 2/5 | Both siblings |
| Bilateral tonic-clonic seizure | HP:0002069 | 2/3 | 2/5 | HPO annotates the sibling with HP:0007334 ("with focal onset") |
| Atonic seizure | HP:0010819 | 1/3 | 1/5 | Yeşil |
| Absence seizure | HP:0011147 (typical) | 1/3 | 1/5 | Subtype not specified in the source |
| EEG abnormality | HP:0002353 | 3/3 | 3/5 | |
| Delayed speech and language | HP:0000750 | 3/3 | Not fully reported | Yeşil patient: about 10 words |
| Generalized hypotonia | HP:0001290 | 2/2 siblings (HPO) | Axial hypotonia also in the Liang patient | |
| Never walked alone | HP:0002540 | 1/1 documented | – | Yeşil; sibling status not verified |
| Spasticity | HP:0001257 | 1/3 | 2/5 | Yeşil: lower-limb predominant |
| Tremor | HP:0001337 | 1/3 | 2/5 | |
| Dystonia | HP:0001332 | 1/3 | 2/5 | |
| Ataxia | HP:0001251 | Not documented | 2/5 | |
| Chorea | HP:0002072 | 0/3 | 1/5 | Farsana |
| Dysarthria | HP:0001260 | Not documented | 1/5 | Farsana |
| Microcephaly | HP:0000252 | Not documented | 1/5 | Farsana: 49 cm, <3rd centile at 7 y |

HPO's own [OMIM:617643 annotation](https://ontology.jax.org/api/network/annotation/OMIM:617643) uses only the Tabarki siblings. It lists infantile onset (HP:0003593) at 2/2.

### Points of caution

- **Paroxysmal dyskinesia (HP:0007166).**
  - Tabarki describes "cerebellar atrophy without paroxysmal dyskinesia"†.
  - Yeşil's title, abstract and Table 1 assign paroxysmal dyskinesia to the Arg458Ter patient. The clinical narrative records only "contractures on the large joints, dyskinetic tremor, and dystonia" and describes no paroxysmal events.
  - I would annotate dystonia and tremor, and treat paroxysmal dyskinesia as weakly supported.
- **Ataxia.** It is not documented in the truncating patients, perhaps because severe motor delay masks it (my inference).
- **Quality of life.** No EQ-5D, SF-36 or similar data were found. Function was severely limited in the Yeşil patient: "he never walked alone" and he "could talk approximately 10 simple words." The Farsana patient was milder, with an ICARS of 28/100 and no intellectual disability at age 7.

## 4. Genetic and molecular information

**Gene identifiers:** *KCNMA1*, HGNC:6284, NCBI Gene 3778, ENSG00000156113, UniProt Q12791, OMIM 600150, mouse ortholog MGI:99923 ([HGNC](https://rest.genenames.org/fetch/symbol/KCNMA1)).

### Reported biallelic variants (all germline)

| Variant (NM_001161352) | Type | Classification | Population frequency | Functional evidence |
|---|---|---|---|---|
| c.2026dup, p.Tyr676Leufs*7 (rs762705295) | Frameshift | ClinVar Pathogenic, VCV000437872, multiple submitters | gnomAD exomes AC 2, 1.4×10⁻⁶ ([Ensembl](https://rest.ensembl.org/variation/human/rs762705295?content-type=application/json;pops=1)) | None; putative LOF |
| c.1372C>T, p.Arg458Ter | Nonsense | ClinVar Pathogenic, VCV000691495, multiple submitters | Absent from ExAC, EVS and 1000 Genomes (Yeşil 2018) | Contradictory (below) |
| c.1238G>A, p.Cys413Tyr | Missense | Used by ClinGen as case evidence | Not retrieved | "reduced the BK current amplitude and shifted the activation curves toward positive potentials"† |
| c.1344dup, p.Asn449fs | Frameshift | Used by ClinGen as case evidence | Not retrieved | "abolished the BK current"† |
| c.2015+2T>C | Splice donor, intron 17 | Likely pathogenic (authors: PVS1_Strong, PM2) | Absent from gnomAD (authors) | None; in-frame exon 17 skipping is predicted, not shown |

Functional quotes for Cys413Tyr and Asn449fs: Liang 2019, [PMID 31152168](https://pubmed.ncbi.nlm.nih.gov/31152168/), patch clamp, in vitro.

**Other ClinVar entries.** Three likely pathogenic truncating or splice variants are listed under the CADEDS condition: c.602+1G>A, p.Met700fs and p.Ser725fs. Each has a single submitter. I found no published patients for them, so treat them as leads.

**Arg458Ter functional data conflict.** The abstract of Yücesan et al. says "We detected the gain of function effect for the mutation"†. It then concludes "the reported mutation causes the loss of function in the cell"† (Int J Neurosci 2024;134:1098–1103, [PMID 37269313](https://pubmed.ncbi.nlm.nih.gov/37269313/)). It should not be cited as clean support for either direction.

**Functional class.** LOF is well supported for the Liang alleles. For both homozygous truncating alleles it is inferred: Miller et al. state they "have not yet been verified in functional studies"† ([PMID 34224328](https://pubmed.ncbi.nlm.nih.gov/34224328/)).

**Genotype-phenotype.** Farsana et al. propose that partial LOF from in-frame exon skipping explains their patient's milder course. This is a hypothesis from one patient without RNA data.

**Modifier genes.** None established. The Yeşil patient also carried heterozygous *CACNA1H* p.Pro618Leu (rs60734921). The authors considered it a possible contributor to the epilepsy but not to the dyskinesia.

**Epigenetic and chromosomal abnormalities.** None reported.

### Distinguishing allelic disorders

| | CADEDS | GEPD / PNKD3 (OMIM 609446) | Liang-Wang syndrome (OMIM 618729) |
|---|---|---|---|
| Inheritance | AR | AD or de novo | De novo, AD |
| Mechanism | Biallelic LOF | Mostly gain of function | Heterozygous LOF |
| Distinguishing features | Cerebellar atrophy, severe delay | Paroxysmal dyskinesia, absence seizures | Malformations, dysmorphism, bone dysplasia |

Sources: Bailey 2019 ([PMID 31427379](https://pubmed.ncbi.nlm.nih.gov/31427379/)); Liang 2019; Miller 2021.

## 5. Environmental information

No environmental, lifestyle or infectious contributor has been reported. This section is not applicable to a fully genetic disorder of this kind.

## 6. Mechanism and pathophysiology

### Ordered causal chain

1. Biallelic *KCNMA1* LOF variants **lead to** absent or truncated BK α-subunit. *Inferred for Tyr676Leufs*7 and Arg458Ter; no patient RNA or protein data.*
2. Loss of the α-subunit **results in** absent or reduced BK current. *Demonstrated in vitro for Asn449fs (abolished) and Cys413Tyr (reduced), [PMID 31152168](https://pubmed.ncbi.nlm.nih.gov/31152168/).*
3. Reduced BK current **impairs** action potential repolarization and afterhyperpolarization. *Established BK physiology, reviewed in [PMID 31427379](https://pubmed.ncbi.nlm.nih.gov/31427379/).* The chain then branches.

**Branch A: cerebellar motor dysfunction (best supported, mouse)**

4a. BK loss in Purkinje cells **causes** "depolarization-induced inactivation of the action potential mechanism"†.
5a. This **results in** "a dramatic reduction in spontaneous activity of the BK(-/-) cerebellar Purkinje neurons"†.
6a. Cerebellar output is also impaired by "enhanced short-term depression at the only output synapses of the cerebellar cortex, in the deep cerebellar nuclei"†.
7a. Disturbed output **leads to** ataxia and incoordination in mice. *Steps 4a–7a: Sausbier 2004, [PMID 15194823](https://pubmed.ncbi.nlm.nih.gov/15194823/).* Extension to patients is *inferred*.

**Branch B: cerebellar atrophy (weakly supported)**

4b. BK dysfunction **may reduce** mitochondrial content and cell viability. *Shown for a different, heterozygous variant (Gly354Ser): "reduced neurite outgrowth, cell viability, and mitochondrial content"†, Du 2020, [PMID 32132200](https://pubmed.ncbi.nlm.nih.gov/32132200/).*
5b. Reduced viability **may lead to** neuronal loss and atrophy. *Inferred for biallelic null disease.*
- Alternative: Miller et al. note atrophy "may represent a consequence of seizures rather than a direct effect of channel dysfunction"†. Cerebellar atrophy in the seizure-free Liang and Farsana patients argues against seizures as the only cause (my inference).

**Branch C: epilepsy**

4c. BK loss **is predicted to produce** neuronal hyperexcitability. Bailey et al. say LOF "would broadly produce hyperexcitability, such as that resulting in seizure."
5c. Hyperexcitability **leads to** seizures. *Knockout mice "had spontaneous epilepsy, motor impairment, autophagic dysfunction"†, Yao 2022, [PMID 35095492](https://pubmed.ncbi.nlm.nih.gov/35095492/).*
- Counter-evidence: BK inhibition has been anticonvulsant in picrotoxin and pentylenetetrazole mouse models (Bailey 2019).

**Branch D: neurodevelopmental impairment**

4d. BK loss during brain development **leads to** developmental delay by an unknown route. *Inferred.* Tabarki notes "the sensitivity of the developing brain to both increased and decreased activity"† of these channels.

### Checklist items

- **Molecular profiling (mouse only).** Yao et al. propose that dysregulated expression, "especially astrocyte activation, neuroinflammation and autophagy, might be the molecular mechanism"†, with possible TRPML1 involvement. No human transcriptomic, proteomic, metabolomic, single-cell or spatial data were found.
- **Immune involvement.** Only the mouse neuroinflammation signal above.
- **Metabolic changes.** Metabolic tests were normal in the Yeşil patient. The Farsana patient had mildly raised lactate (23.9 and 28 mg/dL). Its significance is unknown.

### Suggested terms

| Ontology | Terms |
|---|---|
| GO molecular function | GO:0060072 large conductance calcium-activated potassium channel activity |
| GO biological process | GO:0071805 potassium ion transmembrane transport; GO:0019228 neuronal action potential; GO:0042391 regulation of membrane potential |
| GO cellular component | GO:0008076 voltage-gated potassium channel complex |
| Cell Ontology | CL:0000121 Purkinje cell |

## 7. Anatomical structures affected

- **Primary organ:** brain, with the cerebellum (UBERON:0002037) most consistently affected. In the Yeşil patient the atrophy was vermian and most prominent superiorly.
- **Cerebellar cortex (UBERON:0002129):** implicated through Purkinje cells, on mouse evidence.
- **Corticospinal tract (UBERON:0002707):** one patient. Diffusion tensor imaging at 14 years showed "thinning of the tegmental extending through corticospinal tracts" (Yeşil 2018).
- **White matter:** symmetric T2 hyperintensities in the retro-atrial periventricular deep white matter in the same patient.
- **Other brain findings:** mild cerebral atrophy and thin corpus callosum in the Liang patient; retro-cerebellar arachnoid cyst in the Farsana patient.
- **Subcellular:** plasma membrane channel complex. Mitochondria are implicated only by Gly354Ser data.
- **Lateralization:** atrophy is generally bilateral. The Farsana patient also had left cerebellar hemisphere hypoplasia.
- **Outside the nervous system:** BK is widely expressed and knockout mice have broad systemic phenotypes. No consistent systemic disease has been reported in biallelic patients. ECG and echocardiogram were normal in the Farsana patient.

## 8. Temporal development

- **Onset:** infantile in truncating cases (8, 8 and 18 months). The splice-variant patient was normal until 4 years.
  - Sources differ slightly on the siblings: Yeşil's table gives onset at 8 months, while its text says seizures began "around the age 1".
- **Course:** chronic and lifelong. No remission has been described.
- **Seizure evolution:** one sibling progressed from myoclonic to tonic and generalized tonic-clonic seizures.
- **Atrophy progression is unresolved:**
  - Tabarki siblings: "nonprogressive cerebellar atrophy," per Bailey 2019.
  - Yeşil patient: progressed between scans at about 3 and 14–15 years.
  - Different follow-up lengths may explain this (my inference).
- **Staging and critical periods:** none defined.

## 9. Inheritance and population

- **Inheritance:** autosomal recessive (HP:0000007).
- **Penetrance:** apparently complete in the few known homozygotes for truncating alleles. This cannot be estimated reliably because of ascertainment bias.
- **Heterozygotes:** ClinGen records heterozygous parents of patients with truncating variants as unaffected. This suggests simple haploinsufficiency is tolerated, unlike de novo heterozygous missense LOF alleles, some of which cause Liang-Wang syndrome. A dominant-negative effect of those missense alleles would explain the difference, but that is my inference.
- **Expressivity:** variable across genotypes and similar within the one sibship.
- **Prevalence and incidence:** not established. Farsana et al. count six biallelic patients in total. They found 81 of 87 published *KCNMA1* patients (93.1%) were heterozygous.
- **Carrier frequency:** not established. The Tyr676fs allele is about 1.4×10⁻⁶ in gnomAD exomes.
- **Founder effect:** none demonstrated.
- **Origin of reported cases:** Turkey (Yeşil), India (Farsana) and China (Wang). A search summary described the Tabarki sisters as Saudi; I did not confirm this in the paper.
- **Sex ratio:** 3 females and 2 males among the five LOF patients, which is uninformative.
- **Anticipation and germline mosaicism:** anticipation is not applicable; mosaicism has not been reported.

**Literature error to avoid:** Bailey 2019 lists Arg458Ter among de novo mutations in one passage. The primary report shows a homozygous variant in a child of third-degree consanguineous, healthy parents.

## 10. Diagnostics

- **Genetic testing (first line).** Exome sequencing identified the Yeşil patient, and by Bailey's account the Tabarki siblings. Genome sequencing should perform at least as well for non-coding splice variants (my inference). Bailey counted 29 commercial panels that included *KCNMA1* in 2019.
- **Chromosomal microarray.** No pathogenic biallelic *KCNMA1* deletions were found in this search. Microarray remains reasonable as part of a general developmental delay work-up (my judgement).
- **RNA studies.** Useful for splice variants. Farsana et al. say this "could not be performed in our patient"†.
- **MRI brain.** Cerebellar atrophy is the key finding, so review the superior vermis. Consider diffusion tensor imaging if spasticity is present.
- **EEG.** Findings range from mild slowing to generalized spike-wave to a Lennox-Gastaut pattern.
- **Laboratory tests.** No biomarker exists. Metabolic tests are mainly for exclusion.
- **EMG and nerve conduction.** EMG was normal in the Yeşil patient; nerve conduction was normal in the Farsana patient.
- **Diagnostic criteria.** None published.
- **Differential diagnosis.** First, the two allelic disorders in section 4. More broadly, other genetic causes of early-onset cerebellar atrophy with epilepsy, and other channelopathies. I retrieved no source that systematically compares these with CADEDS.
- **Screening.** No newborn screening. Cascade and carrier testing is feasible once familial variants are known.

## 11. Outcome and prognosis

- **Survival and mortality:** no data and no reported deaths found. The oldest documented patient was 15 years 11 months at report.
- **Morbidity:** severe motor and speech disability in truncating cases; large-joint contractures in the Yeşil patient.
- **Seizure prognosis:** relatively favourable in the few reported. Yeşil describes the siblings' seizures as "tractable" and their own patient's as "well-controlled by valproic acid."
- **Developmental prognosis:** poor with homozygous truncating variants. The splice-variant patient had no intellectual disability at age 7.
- **Prognostic factors:** residual channel function is a plausible but unproven predictor.

## 12. Treatment

No disease-modifying therapy exists, and no controlled trial has included CADEDS patients. All evidence below is anecdotal.

| Treatment | Evidence in biallelic patients | NCIT |
|---|---|---|
| Valproate | Seizures "well-controlled" in the Arg458Ter patient (Yeşil 2018). Bailey credits valproate and/or lamotrigine for one sibling. | NCIT:C264 Anticonvulsant Agent |
| Valproate plus levetiracetam | Second sibling "was treated effectively" (Bailey 2019) | NCIT:C264 |
| Clonazepam | Bailey says it was used for tremor, dystonia and spasticity in the Arg458Ter patient. **The Yeşil paper does not mention clonazepam**, so do not cite it for this. | – |
| Physical and other rehabilitation therapy | Supportive; no CADEDS-specific outcome data | NCIT:C15302 Physical Therapy |
| Genetic counseling | Standard for a recessive disorder | NCIT:C15240 Genetic Counseling |

**Evidence from other *KCNMA1* disorders that should not be transferred uncritically**
- **Stimulants.** Lisdexamfetamine reduced dyskinesia in six patients with the *gain-of-function* Asn999Ser variant, "ranging from a 10-fold decrease to complete resolution"† (Keros 2022, [PMID 35141357](https://pubmed.ncbi.nlm.nih.gov/35141357/)). No use in biallelic LOF was found.
- **Chlorzoxazone.** In the heterozygous Gly354Ser patient it "partially improved motor function, but ataxia continued to progress"† (Du 2020).
- **BK activators generally.** They need a channel to act on, so benefit is unlikely in true null genotypes. It is conceivable with residual channel, as in Cys413Tyr or an in-frame deletion (my inference).
- **BK-20.** This activator "improved spiking regularity in SCA1 Purkinje neurons"†, which is preclinical work in a different disease (Srinivasan 2022, [PMID 35489717](https://pubmed.ncbi.nlm.nih.gov/35489717/)).
- **Ethosuximide.** It worsened absence seizures in gain-of-function patients (Bailey 2019). Relevance to LOF is unknown.

**Pharmacogenomics.** No *KCNMA1*-specific guidance was found. Valproate generally warrants consideration of *POLG* disease in children with unexplained epilepsy and developmental regression. That is general clinical knowledge that I did not source here.

**Advanced therapies and trials.** No gene, cell or RNA therapy was found. ClinicalTrials.gov returned no CADEDS study. The only relevant *KCNMA1* hit was the Sanford rare disease registry, [NCT01793168](https://clinicaltrials.gov/study/NCT01793168) (recruiting), which lists "KCNMA1-Channelopathy" as a condition.

## 13. Prevention

- **Primary:** none beyond reproductive options. For carrier couples, recurrence risk is 25% per pregnancy. Prenatal or preimplantation testing is possible in principle once both variants are known.
- **Secondary:** testing of at-risk siblings allows earlier EEG, developmental assessment and intervention. No evidence shows that presymptomatic treatment changes outcome.
- **Tertiary:** seizure control, contracture prevention and developmental support, extrapolated from general practice.
- **Surveillance:** no published guideline. Given progression in one patient, periodic neurological review with repeat MRI if the examination changes seems reasonable (my suggestion).
- **Immunization, public health and environmental measures:** not applicable.

## 14. Other species and natural disease

- **Naturally occurring genetic disease:** none confirmed. My OMIA query did not filter properly, so this is **unresolved**, not negative.
- **Toxic phenocopy:** the BK inhibitors lolitrem B and paxilline "induced tremor and ataxia in mice and livestock" (Bailey 2019). This is acquired and non-genetic, but it supports BK loss as a cause of cerebellar motor signs.
- **Orthologs:** mouse *Kcnma1* (MGI:99923; NCBI Taxon 10090).
- **Zoonotic potential:** not applicable.

## 15. Model organisms

MGI lists **no model annotated to CADEDS** ([MGI, DOID:0070740](https://www.informatics.jax.org/disease/DOID:0070740)). The following are relevant by genotype.

| Model | Findings | Recapitulation | Limits |
|---|---|---|---|
| *Kcnma1*⁻/⁻ mouse, *Kcnma1*^tm1Ruth (MGI:3050114; [PMID 15194823](https://pubmed.ncbi.nlm.nih.gov/15194823/)) | Ataxia (MP:0001393), tremors (MP:0000745), impaired coordination (MP:0001405), abnormal eyeblink conditioning (MP:0002807); about 50% of Purkinje cells lack spontaneous firing ([MGI](https://www.informatics.jax.org/allele/allgenoviews/MGI:3050114)) | Good for motor signs | No seizure term listed; no atrophy found in the material I read |
| *Kcnma1*⁻/⁻ mouse, exon 4 16-bp deletion (Yao 2022, [PMID 35095492](https://pubmed.ncbi.nlm.nih.gov/35095492/)) | Spontaneous epilepsy, motor impairment, abnormal EEG, possible cognitive impairment | Best overall match; scored 2 points by ClinGen | Small groups, males only; atrophy apparently not examined |
| Purkinje-specific BK knockout (Cheron 2018, [PMID 29523816](https://pubmed.ncbi.nlm.nih.gov/29523816/)) | Reduced simple spike firing; "this abnormal PC rhythmicity is transmitted to DCN neurons"† | Isolates the Purkinje contribution to ataxia | Not designed to model epilepsy or delay |
| *Kcnma1*^H444Q/H444Q mouse (Park 2022, [PMID 35819138](https://pubmed.ncbi.nlm.nih.gov/35819138/)) | LOF missense; hyperkinetic behaviour | Partial | Not a CADEDS allele |
| Mice expressing Gly354Ser channel (Du 2020, [PMID 32132200](https://pubmed.ncbi.nlm.nih.gov/32132200/)) | "progressive impairment of several gait parameters"† | Models progressive ataxia | Mutant-channel expression, not null |

**Main gap:** no model carries Tyr676Leufs*7 or Arg458Ter, and I found no demonstration that BK knockout mice develop cerebellar atrophy, the most consistent human finding.

---

## Confidence summary

| Claim | Confidence | Basis |
|---|---|---|
| Biallelic *KCNMA1* LOF causes a recessive neurological disorder | Moderate to high | ClinGen Moderate; three GenCC Strong; knockout mouse |
| Cerebellar atrophy and developmental delay are core features | Moderate | 5/5 and 4/5 LOF patients |
| Seizures are a core feature | Moderate for truncating genotypes, low otherwise | 3/3 versus 0/2 |
| The truncating alleles are null | Low to moderate | Inferred; the only functional abstract contradicts itself |
| Purkinje dysfunction underlies the motor signs | Moderate | Strong mouse data, no human tissue |
| Mechanism of atrophy | Low | Extrapolated from another variant |
| Treatment response | Low | Three patients, uncontrolled |

**Highest-value next steps:** obtain the Tabarki 2016 full text and OMIM 617643 to confirm sibling ages, walking, speech, MRI and drug responses. Then settle the lump/split question before assigning phenotype frequencies.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 15 |
| Resolved | 13 |
| Unresolved (possible confabulation) | 2 |
| Unverifiable | 0 |
| References weighed for topical relevance | 13 |
| On topic | 6 |
| Off topic | 0 |

### Unresolved references

These identifiers did not resolve to a record and may be fabricated. A lookup that failed for transport reasons is indistinguishable from one that failed because the record does not exist, so spot-check before acting on them:

- `PMID:29545233` (3 mentions) - Identifier did not resolve to a record
- `DOI:10.14802/jmd.25336` (1 mention) - Identifier did not resolve to a record