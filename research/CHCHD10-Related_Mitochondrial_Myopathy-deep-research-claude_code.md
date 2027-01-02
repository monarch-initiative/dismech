---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-31T00:51:44.430844'
end_time: '2026-12-31T00:59:16.503530'
duration_seconds: 452.07
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: CHCHD10-Related Mitochondrial Myopathy
  mondo_id: MONDO:0014532
  category: Mendelian
  causal_genes: CHCHD10
  omim_id: OMIM:616209
  synonyms: isolated mitochondrial myopathy, autosomal dominant; IMMD; CHCHD10 mitochondrial
    myopathy; CHCHD10 G58R myopathy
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
  web_search_requests: 16
  num_turns: 25
  total_cost_usd: 1.9527854800000002
  session_id: b0ad9d66-ba1a-4fbc-96e6-884162ff2644
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 117
  retrieval_calls: 115
  assistant_text_blocks: 3
citation_count: 22
reference_validation:
  total_references: 26
  verified: 26
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  relevance_assessed: 26
  on_topic: 23
  validator_version: 0.8.0
term_validation:
  total_terms: 52
  verified: 49
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 43
  labels_matching: 43
  not_configured: 2
  not_configured_terms:
  - ORPHA:457050
  - OMIM:616209
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** CHCHD10-Related Mitochondrial Myopathy
- **MONDO ID:** MONDO:0014532 (if available)
- **Causal gene(s):** CHCHD10
- **OMIM:** OMIM:616209
- **Synonyms:** isolated mitochondrial myopathy, autosomal dominant; IMMD; CHCHD10 mitochondrial myopathy; CHCHD10 G58R myopathy
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **CHCHD10-Related Mitochondrial Myopathy** covering all of the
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

Bash network seems blocked; I'll use WebSearch and web-fetch.

I'm gathering sources. I have OMIM, the original papers and the mouse-model papers so far; next are GeneReviews and checks on the ontology IDs.

# CHCHD10-Related Mitochondrial Myopathy (Autosomal Dominant Isolated Mitochondrial Myopathy, IMMD): Research Report

**Scope.** This report covers MONDO:0014532 (autosomal dominant mitochondrial myopathy with exercise intolerance), also catalogued as OMIM #616209. The causal gene is **CHCHD10**: HGNC:15559 (CHCHD10), on chromosome 22q11.23, OMIM *615903.

CHCHD10 variants also cause other diseases, each with its own OMIM entry:
- frontotemporal dementia and/or ALS 2 (FTDALS2, OMIM 615911)
- spinal muscular atrophy, Jokela type (SMAJ, OMIM 615048)

I cover those only where they inform the myopathy. The most important case is the S59L knock-in mouse, which has a myopathy and cardiomyopathy and is the best-studied CHCHD10 model.

**How the sources were obtained.** PubMed E-utilities could not be reached from this environment. The literature was therefore found through web search and full-text pages (OMIM mirror, PMC, JCI, GeneReviews NBK304142). All ontology CURIEs were checked against EBI OLS4 or the Monarch API.

**Evidence base.** Only **two families** with the myopathy have been published: the Puerto Rican kindred and the UK family. Statements about frequency are therefore based on very small numbers.

---

## 1. Disease Information

**Overview.** OMIM describes the disease this way: *"Autosomal dominant isolated mitochondrial myopathy (IMMD) is characterized by onset of proximal lower limb weakness and exercise intolerance in the first decade of life."* The disease is slowly progressive. Facial, upper-limb and distal muscles become involved later. Patients may have respiratory compromise (Heiman-Patterson et al., 1997, PMID 9324076) or a severe, fatal cardiomyopathy (Shammas et al., 2022, PMID 35700042). Source: [OMIM 616209 mirror](https://git.lsit.ucsb.edu/publicdata/nih-gov/raw/branch/main/www.ncbi.nlm.nih.gov/omim/616209).

**Identifiers**

| Resource | ID |
|---|---|
| MONDO | MONDO:0014532 (autosomal dominant mitochondrial myopathy with exercise intolerance) ([Monarch](https://monarchinitiative.org/MONDO:0014532)) |
| OMIM | #616209, "MYOPATHY, ISOLATED MITOCHONDRIAL, AUTOSOMAL DOMINANT; IMMD". The gene relationship is flagged provisional ("?"). |
| Orphanet | ORPHA:457050, cross-referenced to MONDO:0014532 and OMIM 616209 ([NIH GARD JSON](https://rarediseases.info.nih.gov/assets/singles/17794.json); [MedGen](https://www.ncbi.nlm.nih.gov/medgen/863950)) |
| MedGen | C4015513 ([MedGen 863950](https://www.ncbi.nlm.nih.gov/medgen/863950)) |
| GeneReviews | "CHCHD10-Related Disorders", NBK304142, PMID 26131548 |
| ICD-10 / ICD-11 / MeSH | Not retrieved; no disease-specific code was found. A general mitochondrial myopathy code would apply by inference only. |

**Synonyms.** Isolated mitochondrial myopathy, autosomal dominant; IMMD; autosomal dominant mitochondrial myopathy with exercise intolerance; CHCHD10 mitochondrial myopathy; CHCHD10 G58R myopathy.

**Source of the information.** Everything here comes from aggregated, disease-level resources (OMIM, GeneReviews, Orphanet) and published family case series. None of it comes from EHR data.

---

## 2. Etiology

**Primary cause.** The disease is caused by heterozygous germline missense variants in CHCHD10. Two have been reported:
- **p.[Arg15Ser;Gly58Arg]**, two variants on the same allele (in cis), in the Puerto Rican family (Ajroud-Driss et al., 2015, PMID 25193783).
- **p.Gly58Arg** alone, in the UK family (Shammas et al., 2022, PMID 35700042).

OMIM states the R15S/G58R allele *"segregated completely with the disorder in the family."* In cultured cells, G58R and R15S/G58R caused mitochondrial fragmentation but R15S alone did not, *"suggest[ing] that the R15S variant may not be pathogenic"* ([OMIM 616209](https://git.lsit.ucsb.edu/publicdata/nih-gov/raw/branch/main/www.ncbi.nlm.nih.gov/omim/616209)). The UK family carrying G58R alone confirms that **G58R is the causal change**.

**Mechanism in brief.** The best-supported mechanism is a toxic gain of function. Mutant CHCHD10 misfolds and aggregates in the mitochondrial inner membrane and intermembrane space, which activates OMA1 stress signalling (PMID 35700042; Section 6).

**Risk factors**
- *Genetic:* the only established risk factor is carrying a pathogenic CHCHD10 variant, inherited dominantly or arising de novo. No modifier genes have been identified in humans.
- *Sex and pregnancy (mouse only):* in S55L knock-in mice (equivalent to human S59L), breeding females lived shorter lives than females that had not bred (p=0.0018) and had reduced ejection fraction at 80–90 days (Anderson et al., 2019, PMID 30877432, [PMC6571048](https://pmc.ncbi.nlm.nih.gov/articles/PMC6571048)). The 2024 high-fat-diet study likewise describes "severe pregnancy-associated cardiomyopathy" in these females (PMID 38724625). The relevance to human pregnancy in G58R carriers is **unknown**.
- *Environmental:* none identified.

**Protective factors**
- *Genetic:* OMA1 protects in the mouse. G58R knock-in mice that also lack OMA1 die as neonates (PMID 35700042). In the S55L model, by contrast, making OMA1 catalytically inactive *delayed* cardiomyopathy (EMBO Mol Med 2025, DOI 10.1038/s44321-025-00358-5). Whether OMA1 activity is protective or harmful may therefore depend on the context and the stage of disease.
- *Environmental (mouse):* a chronic high-fat diet improved ventricular dysfunction and extended survival in S55L mice (Southwell et al., 2024, EMBO Mol Med 16:1352–1378, PMID 38724625, [PMC11178915](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC11178915/)).
- *Humans:* no protective factors have been studied.

**Gene–environment interactions.** The only evidence is from mice. Diet changes the severity of cardiomyopathy (high-fat diet: PMID 38724625), and pregnancy worsens it (PMID 30877432). No human data were found, and the Comparative Toxicogenomics Database (CTD) was not searched.

---

## 3. Phenotypes

Frequencies are based on two families:
- **PR**: Puerto Rican kindred, 15 affected members (Heiman-Patterson et al., 1997, PMID 9324076; Ajroud-Driss et al., 2015, PMID 25193783).
- **UK**: mother and two sons (Shammas et al., 2022, PMID 35700042).

| Phenotype | HPO term | Type | Onset / course | Frequency | Source |
|---|---|---|---|---|---|
| Exercise intolerance | HP:0003546 (Exercise intolerance) | Symptom | First decade; slowly progressive | PR 15/15 | 9324076, 25193783 |
| Proximal lower-limb weakness | HP:0003701 (Proximal muscle weakness); HP:0003325 (Limb-girdle muscle weakness) | Sign | First decade | PR 15/15; UK 3/3 | 9324076, 35700042 |
| Neck flexor and shoulder-girdle weakness | HP:0008997 (Proximal upper limb muscle weakness) | Sign | Second decade | PR, most | 25193783 |
| Distal leg weakness | HP:0002460 (Distal muscle weakness) | Sign | Second decade | PR | 9324076 |
| Mild facial weakness | HP:0030319 (Weakness of facial musculature) | Sign | Third to fourth decades | PR | 25193783 |
| Restrictive lung function | HP:0002091 (Restrictive ventilatory defect) | Functional test | Moderate to severe | PR: "all" affected | 9324076 (via OMIM) |
| Short stature | HP:0004322 (Short stature) | Physical | Childhood | PR, some | OMIM; GeneReviews |
| Delayed motor milestones, positive Gowers sign, frequent falls | HP:0002194 (Delayed gross motor development); HP:0003391 (Gowers sign) | Sign | Childhood | UK proband | 35700042 |
| Cardiomyopathy, often fatal | HP:0001638 (Cardiomyopathy) | Sign | Childhood to early adulthood | UK 3/3; PR 0/15 | 35700042, 25193783 |
| Lactic acidemia | HP:0003128 (Lactic acidosis); HP:0002151 (Increased circulating lactate concentration) | Laboratory | — | PR, some (no values given) | 9324076 |
| Raised CK | HP:0003236 (Elevated circulating creatine kinase activity) | Laboratory | — | PR, some (no values given) | 9324076 |
| Myopathic EMG | HP:0003458 (EMG: myopathic abnormalities) | Electrophysiology | — | PR | 9324076 |
| Ragged-red fibres | HP:0003200 (Ragged-red muscle fibers) | Biopsy | — | PR (3 biopsies); UK mother | 9324076, 35700042 |
| Abnormal mitochondria (circular cristae, globular inclusions) | HP:0008316 (Abnormal mitochondria in muscle tissue) | Biopsy/EM | — | PR | 25193783 |
| Lipid (and glycogen) accumulation in fibres | HP:0012240 (Increased intramyocellular lipid droplets) | Biopsy | — | PR; UK proband (type I fibres) | 25193783, 35700042 |
| Reduced complex IV activity | HP:0008347 (Decreased activity of mitochondrial complex IV) | Biochemical | — | PR (6% of control); UK | 25193783, 35700042 |
| Multiple mtDNA deletions | HP:0003689 (Multiple mitochondrial DNA deletions) | Molecular | — | UK proband (muscle). PR: none on Southern blot. | 35700042, 25193783 |
| Ptosis; deafness | HP:0000508 (Ptosis) | Sign | — | Listed for CHCHD10 myopathy in general, not documented in the G58R families | GeneReviews |

**Other HPO terms that apply:**
- Inheritance: HP:0000006 (Autosomal dominant inheritance)
- Course: HP:0003676 (Progressive)
- Mouse finding of possible relevance: HP:0001678 (Atrioventricular block), seen in G58R knock-in mice

**Cognition.** In the PR family, cognitive, sensory and cerebellar function were normal ([OMIM](https://git.lsit.ucsb.edu/publicdata/nih-gov/raw/branch/main/www.ncbi.nlm.nih.gov/omim/616209)).

**Quality of life.** No EQ-5D, SF-36 or other formal quality-of-life data exist. Functional impact can be inferred from the case descriptions:
- The UK proband used a wheelchair by age 20 and needed a heart transplant.
- Restrictive lung disease and exercise intolerance limit activity.

---

## 4. Genetic/Molecular Information

**Gene.** CHCHD10, HGNC:15559 (CHCHD10), "coiled-coil-helix-coiled-coil-helix domain containing 10", formerly C22orf16.
- Location: 22q11.23, GRCh38 chr22:23,765,834–23,767,972; 4 exons.
- Transcript and protein: MANE NM_213720.3 / NP_998885.1; UniProt Q8WYQ3.
- Protein structure: an unstructured N-terminal region, a hydrophobic helix, and a C-terminal CHCH domain.
- Expression: ubiquitous, highest in heart and liver, high in skeletal muscle.
- Sources: [OMIM 615903](https://git.lsit.ucsb.edu/publicdata/nih-gov/raw/branch/main/www.ncbi.nlm.nih.gov/omim/615903); GeneReviews.

**Pathogenic variants for IMMD**

| Variant | Type | Classification | Population frequency | Notes |
|---|---|---|---|---|
| NM_213720.3:c.172G>C, p.Gly58Arg (rs730880033; chr22:23767463 C>G, hg38) | Missense | ClinVar: Pathogenic (VariationID 242618), with no assertion criteria (0 stars) per the [GeneBe](https://genebe.net/variant/hg38/chr22-23767463-C-G) aggregator. GeneBe's own ACMG call is Likely pathogenic. | Reported absent from gnomAD (via GeneBe; not checked directly in gnomAD). Ajroud-Driss found it absent from 1,481 Caucasian and 80 Hispanic controls (including 32 Puerto Rican), from 1000 Genomes, and from 55 Puerto Rican exomes. | Germline. Arose de novo in the UK mother. |
| c.[43C>A;172G>C], p.[Arg15Ser;Gly58Arg] | Two missense changes in cis | Listed by GeneReviews as a notable pathogenic allele | Absent from controls | R15S alone did not fragment mitochondria |

**Origin.** All variants are germline. No somatic involvement has been described.

**Functional consequence: toxic gain of function or dominant negative, not loss of function.**
- OMIM, summarising Shammas et al. (2022), calls it a *"toxic gain-of-function effect."*
- Anderson et al. (2019) found that CHCHD10 knockout *"does not induce disease pathology or activate the mtISR, indicating that CHCHD10-dependent disease pathology is not caused by loss-of-function"* (PMID 30877432).
- Straub et al. (HMG; cited by OMIM as PMID 33749723) proposed that mutations activate OMA1 either through dominant-negative action or by lowering the threshold at which CHCHD10 triggers OMA1 ([PMC7268789](https://pmc.ncbi.nlm.nih.gov/articles/PMC7268789)).

**Other CHCHD10 alleles and their phenotypes** (OMIM 615903; GeneReviews):
- S59L (c.176C>T): FTD/ALS with myopathy and cerebellar ataxia (Bannwarth et al., 2014, PMID 24934289).
- G66V (c.197G>T): Finnish founder variant causing SMAJ and axonal CMT (Penttilä et al., 2015, PMID 25428574).
- R15L (c.44G>T): ALS, classified as a VUS in OMIM.

GeneReviews states that *"No genotype-phenotype correlations have been identified."*

**Modifier genes.** None are known in humans. OMA1, DELE1 and CHCHD2 modify the phenotype in mice (Section 6).

**Epigenetics.** No data.

**Chromosomal abnormalities.** None. Gene-targeted deletion/duplication analysis has detected no pathogenic CNVs (GeneReviews).

---

## 5. Environmental Information

No environmental, toxic, occupational, lifestyle or infectious causes are known; none were found in the literature retrieved. The only relevant data are from mice: diet (protective high-fat diet, PMID 38724625) and pregnancy (worsening, PMID 30877432). No pathogen is involved.

---

## 6. Mechanism / Pathophysiology

### Ordered causal chain

1. A **heterozygous CHCHD10 p.G58R** missense variant (human germline) **leads to** a misfolding-prone CHCHD10 protein in the mitochondrial intermembrane space and at cristae junctions (PMID 25193783; 35700042).
2. The misfolded protein **forms aggregates**: punctate, mostly intramitochondrial aggregates in heart and skeletal muscle of G58R knock-in mice. In S55L/S59L mice, CHCHD10 co-aggregates with its paralog CHCHD2, only in affected tissues. The result is *"a toxic protein stress to the inner mitochondrial membrane"* (PMID 35700042; 30877432). *Evidence: mouse and cell models; aggregation has not been shown directly in human muscle.*
3. This inner-membrane stress **activates the protease OMA1** (PMID 35700042; Straub et al., PMC7268789). From here the mechanism branches:
   - **3a. Local branch.** OMA1 processes OPA1, which **results in** mitochondrial fragmentation and cristae remodelling: dilated cristae with membranous inclusions. In humans these appear as abnormal circular cristae and globular inclusions. The OPA1 step is inferred from OMA1's known substrate; fragmentation itself was demonstrated.
   - **3b. Global branch.** OMA1 cleaves **DELE1**, which activates **HRI → eIF2α phosphorylation → the integrated stress response (mtISR)**. Shammas et al. describe this as *"activating the integrated stress response through cleavage of DAP3-binding cell death enhancer 1 (DELE1)."* In S55L mice, the mtISR is driven together with mTORC1 and induces FGF21-type myokines, serine/one-carbon metabolism and NADPH-oxidase/antioxidant responses that deplete heme (PMID 30877432; Sayles et al., 2022, PMID 35263592).
   - **3c. Branch outcome.** In G58R mice this response is **adaptive**: *"the survival of CHCHD10-KI mice depended on a protective stress response mediated by the mitochondrial metalloendopeptidase OMA1"* (PMID 35700042). In S55L hearts, the chronic mtISR becomes **maladaptive**: blunting it with Oma1-E324Q *"delays cardiomyopathy onset without rescuing CHCHD10 insolubility, cristae defects or OXPHOS impairment"* (EMBO Mol Med, 19 Dec 2025, DOI 10.1038/s44321-025-00358-5).
4. Disrupted intermembrane-space proteostasis and cristae **lead to** OXPHOS deficiency, worst in complex IV:
   - human PR muscle: complex I+III 20%, II+III 12% and IV 6% of control (PMID 25193783)
   - G58R mice: reduced complex I and IV (PMID 35700042)
   - cytochrome c oxidation impaired, with abnormal copper handling; exogenous cytochrome c rescued respiration (EMBO Mol Med 2025)
   - in S55L hearts, metabolic rewiring **precedes** the OXPHOS defect (PMID 35263592)
5. Cristae and inner-membrane damage **are associated with** secondary mtDNA instability: multiple deletions with a distinct signature (shorter direct repeats at breakpoints), rising with age, and about a 2-fold fall in mtDNA copy number in heart and muscle (Shammas et al., 2023, PMID 37815936). *This step is inferred to be downstream, not causal.*
6. The energy failure in high-demand striated muscle **results in**:
   - **6a. Skeletal muscle:** exercise intolerance, proximal weakness, ragged-red fibres, lipid and glycogen accumulation, lactic acidemia. This is chronic and slowly progressive.
   - **6b. Heart (some families):** progressive cardiomyopathy and conduction block (AV block in mice), which **leads to** heart failure, transplantation or death.
   - **6c. Respiratory muscles:** restrictive ventilatory defect.

### Supporting detail

- **Normal protein function.** CHCHD10 is a small intermembrane-space protein enriched at cristae junctions. It interacts with MIC60/mitofilin in the MICOS complex. The S59L variant causes MICOS disassembly and loss of cristae junctions (Genin et al., 2016, PMID 26666268, [PMC4718158](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC4718158/)).
- **Proteomic/isoform response.** Shammas et al. also describe *"an isoform switch in the terminal complex of the electron transport chain"* as part of the response (PMID 35700042).
- **Metabolomics (mouse).** Sayles et al. report *"extensive cardiac metabolic rewiring triggered by proteotoxic ISRmt"*, in which *"ISRmt and metabolic rewiring precede OXPHOS defects"* (PMID 35263592; [PMC9013208](https://pmc.ncbi.nlm.nih.gov/articles/PMC9013208)).
- **Serum biomarker.** Serum FGF21 was markedly raised in the UK proband (about 5000 pg/mL, from a summary of the JCI paper and not checked verbatim). It was also raised from 180 days in S55L mice.
- **Neuromuscular junction.** CHCHD10 is enriched at the postsynaptic NMJ. Muscle-specific knockout impairs AChR clustering (Xiao et al., 2020, PMID 31261376).
- **Immune involvement.** None described.
- **Epigenetics, single-cell, spatial and CRISPR-screen data.** None found specific to this disease.

**Suggested GO terms:**
- GO:0005758 (mitochondrial intermembrane space)
- GO:0030061 (mitochondrial crista)
- GO:0042407 (cristae formation)
- GO:0007005 (mitochondrion organization)
- GO:0000266 (mitochondrial fission)
- GO:0140467 (integrated stress response signaling)
- GO:0006119 (oxidative phosphorylation)
- GO:0000423 (mitophagy); the high-fat diet promoted mitophagy in mice

**Suggested CL terms:**
- CL:0008002 (skeletal muscle fiber)
- CL:0000189 (slow muscle cell); type I fibres accumulate lipid
- CL:0000746 (cardiac muscle cell)

---

## 7. Anatomical Structures Affected

- **Primary organ:** skeletal muscle, UBERON:0001134 (skeletal muscle tissue). Proximal lower-limb muscles are affected first, then neck flexors, shoulder girdle, distal and facial muscles. Weakness is bilateral and symmetric (inferred from the descriptions).
- **Secondary organs:**
  - heart, UBERON:0000948 (heart) / UBERON:0002349 (myocardium): cardiomyopathy in the UK family and in all mouse models
  - respiratory muscles, UBERON:0001103 (diaphragm): restrictive defect. Diaphragm involvement is inferred, not shown.
- **Body systems:** musculoskeletal, cardiovascular, respiratory. The nervous system is spared in IMMD. NMJ and motor-neuron changes occur in S59L mice.
- **Cells:** CL:0008002 (skeletal muscle fiber), CL:0000746 (cardiac muscle cell).
- **Subcellular:** GO:0005743 (mitochondrial inner membrane), GO:0005758 (mitochondrial intermembrane space), GO:0030061 (mitochondrial crista).

---

## 8. Temporal Development

- **Onset:** insidious, in the first decade, with exercise intolerance and proximal leg weakness. In the UK family, motor milestones were already delayed in early childhood.
- **Progression in the PR family:** slow. New muscle groups become involved over decades: second decade (neck and shoulder), third to fourth decade (face).
- **Progression in the UK family:** more rapid. The proband used a wheelchair by 20, had a heart transplant, and died. His mother died at 34 and a brother died in childhood. Shammas et al. (2023) state that all affected UK G58R members had cardiomyopathy and died before age 35, whereas PR family members lack cardiomyopathy and appear to have a normal lifespan (PMID 37815936).
- **Course and duration:** progressive and lifelong. No disease stages have been defined.
- **Remission:** none reported. Six PR patients reported subjective improvement on steroids (Heiman-Patterson et al., 1997, PMID 9324076, via OMIM).
- **Critical periods:** in mice, survival of G58R knock-ins depends on OMA1 in the neonatal period, and pregnancy precipitates cardiomyopathy in S55L females.

---

## 9. Inheritance and Population

- **Inheritance:** autosomal dominant, HP:0000006 (Autosomal dominant inheritance).
- **De novo:** documented once (the UK mother). The overall de novo rate is unknown. If neither parent carries the variant, GeneReviews estimates a 1% recurrence risk for siblings because of possible germline mosaicism.
- **Penetrance:** appears complete in both families, but the numbers are small. GeneReviews calls penetrance across CHCHD10 disorders *"difficult to estimate."*
- **Expressivity:** variable between families with the same G58R change; cardiomyopathy appears in UK 3/3 and PR 0/15. Shammas et al. (2023) suggested mtDNA-deletion burden as one possible modifier (PMID 37815936).
- **Anticipation:** none reported.
- **Founder effect:** none established for G58R. Founder effects are known for G66V in Finland (SMAJ).
- **Consanguinity:** not relevant.
- **Carrier frequency:** effectively zero, since G58R is absent from gnomAD (via GeneBe).
- **Prevalence and incidence:** unknown. Two families are reported (OMIM, "two unrelated families", last curated August 2022). GeneReviews counts about 100 people with any CHCHD10 pathogenic variant, across all CHCHD10 phenotypes.
- **Geography:** Puerto Rico/USA and the UK.
- **Sex ratio:** no bias evident; both sexes are affected.

---

## 10. Diagnostics

**Laboratory**
- Serum CK and lactate are variably raised.
- Serum FGF21 was markedly raised in the UK proband.

**Muscle biopsy**
- ragged-red fibres; COX-negative fibres (UK mother)
- type I fibre lipid droplets; glycogen
- EM: increased mitochondria with circular cristae and globular inclusions
- respiratory-chain enzyme assays, worst for complex IV
- long-range PCR or sequencing for multiple mtDNA deletions

**Other tests**
- EMG: myopathic pattern.
- Pulmonary function tests: restrictive pattern.
- Cardiac assessment: echocardiography and ECG for cardiomyopathy and AV block. This is recommended on the basis of the UK family; no formal guideline exists.

**Genetic testing (GeneReviews)**
- The diagnosis requires a heterozygous pathogenic or likely pathogenic CHCHD10 variant.
- Sequence analysis detects about 100% of variants.
- A multigene mitochondrial or myopathy panel, or exome/genome sequencing, is preferred. Single-gene testing is *"rarely useful and typically NOT recommended."*
- Caveat: part of exon 2 may have low exome coverage.
- mtDNA testing alone can mislead. Multiple deletions in muscle suggest a nuclear mtDNA-maintenance disorder, and CHCHD10 belongs on that list.
- Chromosomal microarray, karyotype, FISH and repeat-expansion testing are not indicated.
- No omics-based diagnostics have been validated.

**Clinical criteria.** No standardized criteria exist. Diagnosis rests on the clinical picture plus a pathogenic variant.

**Differential diagnosis.** GeneReviews gives no myopathy-specific list. The following are inferred from the phenotype, not from a retrieved source:
- other nuclear mtDNA-maintenance myopathies (POLG, TWNK, RRM2B, TK2)
- primary mtDNA myopathies
- lipid storage myopathies
- limb-girdle muscular dystrophies

**Screening.** No newborn screening exists. Cascade testing of at-risk relatives is possible once the familial variant is known.

---

## 11. Outcome/Prognosis

- **Survival:**
  - PR family: no cardiac involvement and apparently normal lifespan (PMID 37815936).
  - UK family: death before 35 in all three affected members, from cardiomyopathy or, in the proband, lymphoma after transplant.
  - No formal survival statistics exist.
- **Morbidity:** progressive weakness leading to loss of ambulation (UK proband by age 20), restrictive respiratory impairment, and heart failure.
- **Prognostic factors:** the presence of cardiomyopathy is the main determinant of survival. No validated biomarkers exist; FGF21 and mtDNA-deletion burden are candidates.
- **Quality of life:** no formal measures exist.

---

## 12. Treatment

No disease-modifying treatment exists, and none has been tested in clinical trials. ClinicalTrials.gov was not searched in this run.

| Intervention | NCIT term | Evidence |
|---|---|---|
| Corticosteroids | NCIT:C2322 (Corticosteroid) | 6 PR patients reported improvement. This is an uncontrolled report (PMID 9324076). |
| Heart transplantation | NCIT:C15246 (Heart Transplantation) | UK proband; he died of lymphoma soon after (PMID 35700042). |
| Physical therapy, bracing, stretching | NCIT:C15302 (Physical Therapy) | Supportive care per GeneReviews. |
| Genetic counselling | NCIT:C15240 (Genetic Counseling) | GeneReviews. |
| Palliative care | NCIT:C15292 (Palliative Therapy) | General principle for advanced disease. |

**Other supportive measures (GeneReviews):**
- adequate nutrition
- baseline evaluations: neurological exam, EMG, pulmonary function tests, audiology
- avoid or use with caution: baclofen *"can sometimes worsen muscle weakness"*

**Preclinical candidates:**
- High-fat diet in S55L mice: improved ventricular function and survival, reduced aggregates, increased mitophagy (PMID 38724625).
- Blunting the OMA1/mtISR pathway in S55L mice: delayed cardiomyopathy (EMBO Mol Med 2025). However, OMA1 loss is lethal on the G58R background (PMID 35700042), so this strategy needs caution and depends on the variant.
- Cytochrome c supplementation rescued respiration in isolated mitochondria (in vitro).
- Antisense knockdown of OMA1 was used as a research tool in G58R hearts (PMID 35700042). Lowering CHCHD10 itself would be a logical strategy for a gain-of-function disease, since knockout is tolerated in mice (PMID 30877432), but no studies of this were found.

**Not applicable:** pharmacogenomics, gene or cell therapy, immunotherapy.

---

## 13. Prevention

- **Primary prevention:** none is possible beyond reproductive options. Prenatal and preimplantation genetic testing are available once the familial variant is known (GeneReviews).
- **Secondary prevention:** cascade testing of relatives. Predictive testing of asymptomatic minors is generally discouraged for adult-onset CHCHD10 disease, but IMMD begins in childhood, so testing children with symptoms is appropriate.
- **Tertiary prevention:**
  - cardiac surveillance (echocardiography and ECG/Holter), inferred from the UK family's lethal cardiomyopathy and mouse AV block
  - pulmonary function monitoring
  - avoiding agents that worsen weakness
  - pregnancy-related cardiac risk is plausible from mouse data but unproven in humans
- **Counselling:** 50% risk to offspring. About 1% sibling recurrence risk if the parents test negative.
- **Not applicable:** vaccines, public-health or environmental measures.

---

## 14. Other Species / Natural Disease

- No naturally occurring CHCHD10 disease has been reported in animals. OMIA was not searched in this run.
- Orthologues exist in mouse and fly. Mouse Chchd10 S55 corresponds to human S59; fly G80 corresponds to human G58 ([bioRxiv 753558](https://www.biorxiv.org/content/10.1101/753558v1.full.pdf)). NCBI Gene IDs for the orthologues were not retrieved.
- Species: NCBITaxon:9606 (Homo sapiens), NCBITaxon:10090 (Mus musculus), NCBITaxon:7227 (Drosophila melanogaster).
- The aggregation, OMA1 activation and complex IV deficiency mechanisms are shared between human cells and mice.
- No zoonotic or transmission relevance.

---

## 15. Model Organisms

| Model | Phenotype | How well it matches human IMMD | Reference |
|---|---|---|---|
| **Chchd10 G58R heterozygous knock-in mouse** | Smaller, lower body weight, premature death; myopathy with small fibres and motor deficits; reduced cardiac function with **AV block**; reduced complex I and IV; multiple mtDNA deletions and lower copy number in heart; punctate intramitochondrial aggregates. With Oma1 knockout: neonatal lethality. | High. This is the model for the exact human variant. The dissertation abstract describes "severe myopathy from birth and a cardiomyopathy later in life." | Shammas 2022, PMID 35700042; [Cambridge thesis](https://doi.org/10.17863/CAM.105851) |
| **Chchd10 S55L (S59L-equivalent) knock-in mouse**, Manfredi lab | Progressive motor deficits, myopathy, cardiomyopathy; lifespan 344 ± 6.7 days; CHCHD10/CHCHD2 aggregates; mTORC1-driven mtISR | Good for the myopathy and cardiomyopathy, but a different variant and disease (FTD/ALS) | Anderson 2019, PMID 30877432 |
| **Chchd10 S59L/+ knock-in mouse**, Paquis lab | OXPHOS deficit in muscle by 3 months, before NMJ and motor-neuron loss; fatal cardiomyopathy before 14 months; myopathy at about 1 year; TDP-43 aggregates | Good for the muscle and heart features | Genin 2019, Acta Neuropathol 138:123–145, PMID 30874923 |
| S55L × Oma1-E324Q | Delayed cardiomyopathy | Mechanistic | EMBO Mol Med 2025 |
| S55L + high-fat diet | Improved heart function and survival | Therapeutic | PMID 38724625 |
| Chchd10 knockout (global) and muscle-specific knockout | Global knockout: minimal pathology. Muscle-specific knockout: NMJ defects. | Shows the disease is not loss of function | PMID 30877432; Xiao 2020, PMID 31261376 |
| Drosophila transgenic G80R (human G58R) and S81L (human S59L) | S59L toxicity mediated by TDP-43 and PINK1; G58R phenotypes not detailed in what I retrieved | Limited | Baek et al., Nat Commun 2021 ([PMC7997989](https://pmc.ncbi.nlm.nih.gov/articles/PMC7997989)) |
| HEK293T cells and patient fibroblasts | G58R fragments mitochondria and activates the DELE1/OMA1 pathway | In vitro | PMID 25193783; 35700042; 24934289 |

**Model limitations:**
- Mouse models develop cardiomyopathy consistently, whereas only the UK family did.
- The S59L models add neurodegeneration, which is absent in IMMD.
- Mouse survival is strongly influenced by sex and pregnancy.

**Resources.** MGI lists OMIM:616209 ([MGI](https://www.informatics.jax.org/disease/OMIM:616209)).

---

## Gaps in what could be retrieved

- The PubMed API was unavailable, so the full verbatim abstracts of the JCI and Acta Neuropathologica papers could not be checked. Quotes above come from OMIM text or search-retrieved abstract excerpts.
- Not retrieved: ICD-10/ICD-11/MeSH codes, the ClinVar and gnomAD primary records, ClinicalTrials.gov, OMIA, and NCBI Gene orthologue IDs.
- The GeneReviews version retrieved was last updated 27 May 2021. It predates the 2022 UK family and states that human cardiomyopathy had not been described.
- No new human IMMD families after 2022 were found in this search.

## Sources
- [OMIM #616209 (mirror)](https://git.lsit.ucsb.edu/publicdata/nih-gov/raw/branch/main/www.ncbi.nlm.nih.gov/omim/616209); [OMIM *615903 (mirror)](https://git.lsit.ucsb.edu/publicdata/nih-gov/raw/branch/main/www.ncbi.nlm.nih.gov/omim/615903)
- [GeneReviews NBK304142](https://www.ncbi.nlm.nih.gov/sites/books/NBK304142/)
- [Ajroud-Driss 2015, PMC4796476](https://pmc.ncbi.nlm.nih.gov/articles/PMC4796476)
- [Shammas 2022 JCI](https://www.jci.org/articles/view/157504) / [PMC9282932](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC9282932/)
- [Anderson 2019, PMC6571048](https://pmc.ncbi.nlm.nih.gov/articles/PMC6571048)
- [Genin 2019](https://link.springer.com/content/pdf/10.1007/s00401-019-01988-z.pdf)
- [Shammas 2023, PMC10729859](https://pmc.ncbi.nlm.nih.gov/articles/PMC10729859/)
- [Sayles 2022, PMC9013208](https://pmc.ncbi.nlm.nih.gov/articles/PMC9013208)
- [Southwell 2024, PMC11178915](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC11178915/)
- [EMBO Mol Med 2025, PMC12905356](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC12905356/)
- [Straub et al., PMC7268789](https://pmc.ncbi.nlm.nih.gov/articles/PMC7268789)
- [Genin 2016, PMC4718158](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC4718158/)
- [Baek 2021, PMC7997989](https://pmc.ncbi.nlm.nih.gov/articles/PMC7997989)
- [GeneBe G58R](https://genebe.net/variant/hg38/chr22-23767463-C-G)
- [MedGen](https://www.ncbi.nlm.nih.gov/medgen/863950); [Monarch MONDO:0014532](https://monarchinitiative.org/MONDO:0014532); [MGI](https://www.informatics.jax.org/disease/OMIM:616209)
- EBI OLS4 / Monarch API, for ontology term checks

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 26 |
| Resolved | 26 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| References weighed for topical relevance | 26 |
| On topic | 23 |
| Off topic | 0 |

All extracted references resolved successfully.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 52 |
| Resolved | 49 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 2 |
| Terms whose name was checked | 43 |
| Terms named correctly | 43 |
| Terms named as a **different** term | 0 |

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `ORPHA:457050` (1 mention)
- `OMIM:616209` (4 mentions)

49 of 52 terms resolved to a current term; the rest could not be looked up either way.