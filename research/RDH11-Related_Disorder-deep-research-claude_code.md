---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-25T16:34:33.929874'
end_time: '2026-12-25T16:43:00.480534'
duration_seconds: 506.55
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: RDH11-Related Disorder
  mondo_id: MONDO:0014495
  category: Mendelian
  causal_genes: RDH11
  omim_id: OMIM:616108
  synonyms: retinal dystrophy-juvenile cataract-short stature syndrome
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
  num_turns: 12
  total_cost_usd: 1.10674674
  session_id: fb1179a4-3ab0-4064-9f9b-6b29986e878e
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 128
  retrieval_calls: 126
  assistant_text_blocks: 2
citation_count: 9
reference_validation:
  total_references: 23
  verified: 23
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 6
  quotes_valid: 6
  relevance_assessed: 23
  on_topic: 11
  off_topic: 2
  off_topic_references:
  - PMID:14674758
  - PMID:11245473
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 78
  verified: 75
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 47
  labels_matching: 47
  not_configured: 2
  not_configured_terms:
  - OMIM:616108
  - ORPHA:436245
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** RDH11-Related Disorder
- **MONDO ID:** MONDO:0014495 (if available)
- **Causal gene(s):** RDH11
- **OMIM:** OMIM:616108
- **Synonyms:** retinal dystrophy-juvenile cataract-short stature syndrome
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **RDH11-Related Disorder** covering all of the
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

Brief update: I've collected the main RDH11 clinical papers (Xie 2014 and Liu 2022) and the mouse papers. Next I'm screening recent PubMed records and looking up ontology IDs.

# RDH11-Related Disorder (RDJCSS, MONDO:0014495): research report

**Scope.** This report covers the disease with MONDO:0014495 and OMIM:616108. Its causal gene is **RDH11**, retinol dehydrogenase 11, HGNC:17964 (RDH11), on chromosome 14q24.1. In this report, "RDH11-related disorder" means any disease caused by biallelic RDH11 variants. That includes the original RDJCSS description and the broader phenotypes reported up to 2026, which add myopathy and microcephaly.

**How the evidence was gathered.**
- I searched PubMed directly. The query "RDH11" returned 63 records, and all of them were screened.
- I read the full text of four key papers through PubMed Central: Xie 2014, Karali 2026, Stephenson 2025/26, and Liu 2022 (abstract only).
- I looked up ontology terms in EBI OLS4 and gene identifiers in HGNC.
- Some quotes below are short excerpts relayed by a fetching tool from abstracts or full texts. Check them against the source before using them verbatim in the knowledge base.
- Several databases could not be queried in this run: ClinVar in full, gnomAD constraint, ICD/MeSH, Orphanet prevalence pages, MGI/IMPC and OMIA. Where this matters, the section says so.

---

## 1. Disease information

**Overview.** RDJCSS is a rare autosomal recessive syndrome caused by loss-of-function variants in both copies of RDH11. Its main features are:
- rod-cone retinal dystrophy (retinitis pigmentosa, RP) beginning in the first or second decade
- juvenile or congenital cataracts, often appearing before the retinal symptoms
- neurodevelopmental impairment
- facial and dental anomalies
- variably, short stature, microcephaly and juvenile-onset vacuolar myopathy with high creatine kinase (hyperCKemia)

**First description.** Xie et al. 2014 (PMID:24916380) described "three siblings, born to asymptomatic parents of Italian–American descent." The authors concluded that "deleterious mutations in RDH11, an important enzyme for vision-related and systemic retinoic acid metabolism, cause a new syndrome with RP."

**Proposed reclassification (2026).** A 16-patient cohort (Radio et al., PMID:41904678) proposed renaming it "syndromic intellectual disability with muscular (juvenile myopathy) and ocular (retinal dystrophy) involvement."

**Identifiers.**

| Resource | ID | Source |
|---|---|---|
| MONDO | MONDO:0014495 (retinitis pigmentosa-juvenile cataract-short stature-intellectual disability syndrome) | OLS4 |
| OMIM (phenotype) | 616108 | [MedGen 863679](https://ncbi.nlm.nih.gov/medgen/863679), [KEGG H02292](https://www.kegg.jp/entry/H02292) |
| OMIM (gene) | 607849 | HGNC |
| Orphanet | ORPHA:436245 | MedGen/rarediseases snippets ([GTR C4015242](https://www.ncbi.nlm.nih.gov/gtr/conditions/C4015242)) |
| UMLS/MedGen | C4015242 | GTR |
| KEGG Disease | H02292 | KEGG |
| ICD-10/ICD-11, MeSH | Not retrieved. There is probably no disease-specific code; the general RP code (ICD-10 H35.52) is likely used, but this was not verified. | — |

**Synonyms:** RDJCSS; retinal dystrophy, juvenile cataracts, and short stature syndrome; retinal dystrophy-juvenile cataract-short stature syndrome; retinitis pigmentosa-juvenile cataract-short stature-intellectual disability syndrome ([NORD/MONDO page](https://rarediseases.org/mondo-disease/retinitis-pigmentosa-juvenile-cataract-short-stature-intellectual-disability-syndrome/)). A mild retinal-only variant has been named **RESORVA**, short for "Retinal pigment Epitheliopathy due to Sub-Optimal Recycling of Vitamin A" (PMID:41459630).

**Type of evidence.** All of it comes from individual patients in case reports and multicentre case series. There are no registries or EHR-based aggregate data.

## 2. Etiology

**Cause.** The disease is genetic. Both copies of RDH11 carry loss-of-function variants, either homozygous or compound heterozygous. Radio et al. state: "Most pathogenic variants were truncating, supporting RDH11 loss of function as the mechanism of disease" (PMID:41904678).

**Genetic risk factors:**
- having biallelic pathogenic RDH11 variants
- consanguinity: several families are consanguineous, and one family with "non-consanguineous" parents had a large run of homozygosity on chromosome 14 (Karali 2026, PMID:42749779)

No susceptibility loci, GWAS associations or modifier genes have been reported. Stephenson et al. suggest **transcriptional adaptation** may modify the retinal phenotype through upregulation of the paralogs RDH5/RDH10 in the RPE and RDH12/RDH8 in rods. They state this "lacks direct experimental evidence" (PMID:41459630).

**Environmental risk, protective factors and gene–environment interactions:** none documented in humans. One plausible interaction, inferred from mice only: Rdh11-/- mice keep their tissue retinol levels on a normal diet but have about 35% lower all-trans-retinol in testis and liver on a vitamin A-deficient diet (PMID:29567832). This suggests dietary vitamin A status could interact with RDH11 deficiency, but it has not been tested in patients.

## 3. Phenotypes

Data sources:
- **Xie 2014** (PMID:24916380): 3 siblings, compound heterozygous for p.Arg67\*/p.Arg108\*
- **Liu 2022** (PMID:34988992): 1 Chinese patient
- **Stephenson 2025** (PMID:41459630): 1 boy
- **Radio 2026** (PMID:41904678): 16 individuals from 9 families; feature counts are not in the abstract
- **Karali 2026** (PMID:42749779): 8 individuals from 7 families; counts below are from its Discussion

The families in Radio and Karali partly overlap, so the counts cannot be pooled.

| Phenotype | HPO | Frequency / onset / course | Evidence |
|---|---|---|---|
| Rod-cone dystrophy / RP | HP:0000510 (Rod-cone dystrophy) | 3/3 in Xie; 7/8 in Karali (one patient's data missing); absent (normal ERG) in the RESORVA case. Visual symptoms start at 5–22 y and progress. | Xie: "Atypical for RP features included mottled macula at an early age and peripapillary sparing of the retinal pigment epithelium." |
| Nyctalopia | HP:0000662 (Nyctalopia) | Onset at 8–10 y in Xie; worsened after cataract surgery | PMID:24916380 |
| Juvenile / congenital cataract | HP:0001118 (Juvenile cataract); HP:0000519 (Developmental cataract) | 8/8 in Karali, bilateral and needing surgery ("bilateral congenital or early-childhood cataracts requiring surgical intervention"); 3/3 in Xie, operated at 8–10 y; lenses clear in the RESORVA case. Often comes before retinal symptoms. | PMID:42749779, 24916380 |
| Abnormal ERG | HP:0000512 (Abnormal electroretinogram); HP:0030469 (Abnormal dark-adapted electroretinogram) | "Almost extinguished" in 2/3 siblings (Xie); scotopic response non-recordable in 4 Karali patients; rod responses more affected than cone | PMID:24916380, 42749779 |
| Attenuated retinal arterioles | HP:0007843 (Attenuation of retinal blood vessels) | Xie, case 1 | PMID:24916380 |
| Bone-spicule pigment | HP:0007737 (Spicular pigmentation of the retina) | Only in the oldest sibling in Xie; absent in the younger ones and in RESORVA | PMID:24916380, 41459630 |
| Salt-and-pepper / mottled RPE | HP:0007814 (Retinal pigment epithelial mottling); HP:0007793 (Granular macular appearance), an approximate match | Siblings in Xie; yellow RPE deposits in RESORVA | PMID:24916380, 41459630 |
| RPE atrophy | HP:0007722 (Retinal pigment epithelial atrophy) | Localized, Xie case 1 | PMID:24916380 |
| Constricted visual field | HP:0001133 (Constriction of peripheral visual field) | Xie case 1 | PMID:24916380 |
| Reduced / progressive visual loss | HP:0007663 (Reduced visual acuity); HP:0000529 (Progressive visual loss) | Visual acuity relatively preserved early (20/20–20/30 in Xie) | PMID:24916380 |
| Cystoid macular edema | not looked up | 3/7 with retinopathy in Karali | PMID:42749779 |
| Global developmental delay / motor delay | HP:0001263 (Global developmental delay); HP:0001270 (Motor delay); HP:0007010 (Poor fine motor coordination) | 3/3 in Xie (psychomotor delay, poor fine motor skills); 7/8 in Karali had some neurodevelopmental disorder | PMID:24916380, 42749779 |
| Intellectual / learning disability | HP:0001249 (Intellectual disability); HP:0001328 (Specific learning disability) | Learning difficulties and special education in Xie; intellectual disability in Liu and Karali | PMID:34988992, 42749779 |
| Autism | HP:0000717 (Autism) | 1/8 in Karali; mild autism in RESORVA | PMID:42749779, 41459630 |
| Seizures | not looked up | 3/8 in Karali | PMID:42749779 |
| Microcephaly | HP:0000252 (Microcephaly) | 6/8 in Karali (congenital); reported in Radio and RESORVA; not reported in Xie | PMID:42749779, 41904678 |
| Short stature / growth restriction | HP:0004322 (Short stature); HP:0001511 (Fetal growth restriction) | 3/3 in Xie (two below the 5th centile); 3/8 in Karali; Radio found it "less frequent than previously reported" | PMID:24916380, 41904678 |
| Facial dysmorphism | HP:0001999 (Abnormal facial shape); HP:0000272 (Malar flattening); HP:0000582 (Upslanted palpebral fissure); HP:0000429 (Abnormal morphology of the nasal alae); HP:0009907 (Attached earlobe) | Abnormal nasal alae 3/3, malar hypoplasia 2/3, upslanting fissures 3/3, attached earlobes 2/3 (Xie); micrognathia and protruding ears (Karali) | PMID:24916380 |
| Dental anomalies | HP:0000687 (Widely spaced teeth); HP:0000689 (Dental malocclusion); HP:0000677 (Oligodontia) | Spacing and malocclusion 3/3 in Xie; oligodontia in RESORVA | PMID:24916380, 41459630 |
| Myopathy | HP:0003198 (Myopathy); HP:0001324 (Muscle weakness); HP:0003805 (Rimmed vacuoles), proposed for vacuolar degeneration | Liu (with RDH11 protein mislocalized in muscle); Radio: "frequently showing juvenile-onset progressive myopathy with vacuolar degeneration"; only 1/8 in Karali, where muscle was not systematically assessed | PMID:34988992, 41904678 |
| HyperCKemia | HP:0003236 (Elevated circulating creatine kinase activity) | Radio: "prodromic asymptomatic hyperCKemia"; Karali patient P1 from age 16 | PMID:41904678, 42749779 |

**Inheritance:** HP:0000007 (Autosomal recessive inheritance).

**Quality of life.** No EQ-5D, SF-36 or other quality-of-life data exist. Reported functional burden includes low vision and night blindness, cataract surgery in childhood, the need for special education, physical and occupational therapy, and orthodontic treatment (PMID:24916380).

## 4. Genetic and molecular information

**Gene.** RDH11 (HGNC:17964), 14q24.1, Entrez Gene 51109, Ensembl ENSG00000072042, OMIM 607849. Aliases include PSDR1, ARSDR1, MDT1, SDR7C1, RalR1 and SCALD (mouse). It is a microsomal short-chain dehydrogenase/reductase (SDR) that prefers NADP(H). Its main activity is reducing all-trans-retinal: "50-fold more efficient" at reducing all-trans-retinal than at oxidizing retinol (PMID:12036956). Purified enzyme kinetics: Km is 0.12 µM for all-trans-retinal and 0.6 µM for retinol, with catalytic efficiency of 150,000 min⁻¹ mM⁻¹ for reduction and 18,000 min⁻¹ mM⁻¹ for oxidation (PMID:14674758). It has dual specificity for all-trans and cis retinoids (PMID:12226107). The canonical transcript is NM_016026.4.

**Pathogenic variants.** The table is from Karali 2026, Table 3 (PMID:42749779), plus the primary reports. All are germline; none are somatic.

| Variant (NM_016026.4) | Type | Classification | gnomAD v4.1.1 AF | Reports |
|---|---|---|---|---|
| c.199C>T p.(Arg67\*) | nonsense | Pathogenic (ClinVar VCV000161115) | 9.16×10⁻⁶ | Xie 2014 (compound heterozygous); Karali family 1 (homozygous) |
| c.322C>T p.(Arg108\*) | nonsense | Pathogenic (ClinVar VCV000161116) | 1.3×10⁻⁵ | Xie 2014 |
| c.235G>T p.(Glu79\*) | nonsense | Pathogenic (Karali's ACMG call) | 6.87×10⁻⁷ | Karali; Radio |
| c.749G>A p.(Trp250\*) | nonsense | Pathogenic (Karali); Likely pathogenic in ClinVar | 7.52×10⁻⁶ | Karali |
| c.601_608del p.(Ala201Serfs\*35) | frameshift | Pathogenic | absent | Karali (novel) |
| c.688_689insGC p.(Val230Glyfs\*18) | frameshift | Pathogenic | absent | Karali (novel) |
| c.413C>T p.(Thr138Ile) | missense | Likely pathogenic (Karali); VUS in ClinVar | 1.64×10⁻⁵ | Karali (consanguineous sibship) |
| c.455G>A p.(Gly152Asp) | missense, last base of exon 2 (splice acceptor) | Likely pathogenic (Karali); VUS in ClinVar | 4.79×10⁻⁶ | Karali |
| c.216C>A p.(Cys72\*) | nonsense | Pathogenic (ClinVar) | absent | Stephenson (RESORVA) |
| c.75-3C>A | splice, exon 2 skipping, p.(Lys26Serfs\*38) | — | absent | Liu 2022 |
| c.938T>C p.(Leu313Pro) | missense | — | absent | Liu 2022 |
| c.74+1G>C; exon 1 deletion; c.269_273dup; c.433C>T p.(His145Tyr); c.500C>G p.(Ser167\*); c.606C>A p.(Tyr202\*); c.829G>T p.(Glu277\*); c.914T>C p.(Leu305Pro); c.284T>A p.(Leu95\*); c.484G>T p.(Glu162\*) | mixed | — | ≤2×10⁻⁶ or absent | Radio 2026 and ClinVar, as listed by Karali |

**Functional consequence.** Loss of function. Truncating alleles are predicted to undergo nonsense-mediated decay (NMD), but this has not been tested experimentally. Missense changes were assessed by structural modelling with NAD(P)H (PMID:41904678). Liu 2022 showed RDH11 protein mislocalized in patient muscle. Stephenson noted that, by SpliceAI prediction, the Xie variants may cause in-frame skipping of exon 3, giving p.(Gly65_Ala116del) and possibly some residual protein.

**Other genomic features.** No modifier genes have been confirmed. No epigenetic data exist. No chromosomal abnormalities have been reported; the only CNV mentioned is an incidental Yp11.32 duplication in the RESORVA case, judged non-causal. gnomAD constraint metrics were not retrieved.

## 5. Environmental information

No environmental, lifestyle or infectious causes have been reported. The only plausible environmental modifier is the dietary vitamin A link described in Section 2, which rests on mouse data only (PMID:29567832).

## 6. Mechanism and pathophysiology

**Causal chain.** Steps marked *(inferred)* have not been shown in humans.

1. **Biallelic truncating or missense RDH11 variants** lead to absent or nonfunctional RDH11 protein. Shown genetically and supported by NMD prediction and structural modelling (PMID:41904678, 42749779); muscle mislocalization was shown in one patient (PMID:34988992).
2. **Loss of NADPH-dependent retinaldehyde reductase activity in the ER membrane** reduces reduction of all-trans-retinal to all-trans-retinol in tissues that express RDH11. Shown in Rdh11-/- mouse testis and liver microsomes, where conversion was 3-fold and 1.7-fold slower (PMID:29567832).
3. From here the mechanism branches:
   - **3a. Retina and RPE (visual cycle).** Loss of RDH11's 11-cis-retinol dehydrogenase role in the RPE, alongside RDH5, and its all-trans-retinal reductase role in photoreceptors, alongside RDH12/RDH8, leads to slower regeneration of 11-cis-retinal. Shown in mice: delayed dark adaptation after strong bleaching, with "RDH11 has a measurable role in regenerating the visual pigment by complementing RDH5" (PMID:15634683). The Rdh5/Rdh11 double knockout accumulates cis-retinyl esters. A second knockout study found dark adaptation "delayed by a factor of 2.5-3" but concluded RDH11 "is not involved in the visual cycle" proper (PMID:15790565), so the mouse evidence conflicts.
     - This leads to accumulation of toxic retinaldehyde and possibly lipid-peroxidation aldehydes *(inferred)*. RDH11 protects cultured cells from 4-hydroxynonenal, but unlike RDH12 it did not protect mouse photoreceptors (PMID:19686838).
     - That in turn leads to RPE dysfunction (mottling, yellow deposits, absent autofluorescence) and then rod-greater-than-cone photoreceptor degeneration, which presents as RP *(inferred in humans; the mouse retina is not degenerated)*.
   - **3b. Lens.** Juvenile cataract has no proposed mechanism; Karali says it "deserves further investigation" (PMID:42749779). A possible contributor is altered retinoid or aldehyde detoxification in lens fibres *(speculative)*.
   - **3c. Developmental and systemic retinoic acid (RA) homeostasis.** Abnormal RA synthesis or retinol storage (PMID:12226107, 29567832, 30731079) would disturb RA gradients during neurogenesis and neural crest migration. This is put forward as the cause of microcephaly, intellectual disability and craniofacial or dental anomalies (Karali; *inferred*). The direction of the RA change in humans is unknown: RDH11 is described as both supporting RA synthesis and restraining it as a retinal reductase (PMID:32359649).
   - **3d. Skeletal muscle.** Loss of RDH11 leads to juvenile vacuolar myopathy with hyperCKemia (PMID:41904678). The proposed mechanisms are disrupted RA signalling in myoblast differentiation (Karali, *hypothesis*) and/or disturbed cholesterol and mitochondrial homeostasis. Supporting the latter, RDH11 is regulated by SREBP2, and silencing it in mouse liver reduced cardiolipin and electron-transport-chain proteins (PMID:39362601). Applying this to muscle is *speculative*.

**Supporting detail:**
- **Pathways and processes:** retinol metabolism; visual cycle; RA biosynthesis; SREBP-regulated sterol metabolism (PMID:12807874, 38417553, 39362601).
- **GO terms:**
  - processes: GO:0042572 (retinol metabolic process), GO:0042574 (retinal metabolic process), GO:0001523 (retinoid metabolic process), GO:0002138 (retinoic acid biosynthetic process), GO:0007601 (visual perception), GO:1990603 (dark adaptation), GO:0046185 (aldehyde catabolic process)
  - functions: GO:0052650 (all-trans-retinol dehydrogenase (NADP+) activity), GO:0102354 (11-cis-retinol dehydrogenase (NADP+) activity)
  - component: GO:0005789 (endoplasmic reticulum membrane)
- **Chemicals:**
  - substrates and products: CHEBI:17898 (all-trans-retinal), CHEBI:17336 (all-trans-retinol), CHEBI:16302 (11-cis-retinol), CHEBI:16066 (11-cis-retinal), CHEBI:15367 (all-trans-retinoic acid)
  - cofactor: CHEBI:16474 (NADPH)
  - aldehyde substrate: CHEBI:32585 (4-hydroxynon-2-enal)
- **Cell types:** CL:0002586 (retinal pigment epithelial cell), CL:0000604 (retinal rod cell), CL:0000573 (retinal cone cell), CL:0011004 (lens fiber cell), CL:0008002 (skeletal muscle fiber).
- **Expression:** In mouse retina, Rdh11 expression is "low and constant", suggesting "a housekeeping function" (PMID:18326732). Translating ribosome affinity purification (TRAP) data cited by Stephenson show Rdh11 in both rods and RPE, with more in RPE. RDH11 is high in prostate epithelium and widely expressed in other tissues (PMID:11245473, 14674758).
- **Immune or epigenetic involvement; omics; single-cell or CRISPR data in patients:** none reported. RDH11 transcription in RPE rises with age in healthy donors (PMID:33934486). This is expression data only, not disease data.

## 7. Anatomical structures affected

- **Primary structures:**
  - UBERON:0000966 (retina), especially UBERON:0001782 (pigmented layer of retina) and UBERON:0001787 (photoreceptor layer of retina); relative sparing of the fovea and of the RPE around the optic disc, UBERON:0001783 (optic disc)
  - UBERON:0000053 (macula lutea), which shows mottling
  - UBERON:0000965 (lens of camera-type eye)
- **Other systems:**
  - central nervous system: microcephaly, intellectual disability; one patient had white-matter changes, a thin corpus callosum and cerebellar volume loss (Karali)
  - UBERON:0001134 (skeletal muscle tissue)
  - craniofacial skeleton and teeth
  - growth
- **Subcellular:** GO:0005789 (endoplasmic reticulum membrane), facing the cytosol (PMID:14674758).
- **Laterality:** eye disease is bilateral and symmetric.

## 8. Temporal development

- **Onset:**
  - prenatal or congenital: microcephaly, intrauterine growth restriction
  - early childhood: psychomotor delay; cataract, from congenital up to about age 13 at diagnosis
  - first and second decades: night blindness and RP, with visual symptoms starting at 5–22 y and RP diagnosed at 8–35 y
  - juvenile: hyperCKemia, then progressive myopathy
  - Onset is insidious.
- **Progression:** chronic and progressive. Severity tracks with age: in Xie the oldest sibling had bone spicules, a constricted field and a severely reduced ERG, while the younger siblings were milder. Adult patients in their 30s–60s had non-recordable ERGs (Karali). There are no natural-history studies or formal staging, and no remission. Cataract surgery is the only time-sensitive intervention, and timing it matters to prevent amblyopia when the cataract is congenital.

## 9. Inheritance and population

- **Inheritance:** autosomal recessive. Parents are unaffected heterozygotes. Penetrance of the retinal phenotype seems high, but expressivity varies widely: compare RESORVA (normal ERG, clear lens) with extinguished ERGs in other patients (PMID:41459630). No anticipation or germline mosaicism has been reported.
- **Prevalence:** unknown; ultra-rare. About 30 patients from about 20 families have been published. Overlap between cohorts makes the exact number uncertain.
- **Relative frequency:** In non-Finnish Europeans, the expected number of RDH11 patients is about "58-fold less" than for RDH12, "93-fold lower" than for RDH5, and "118-fold lower" than for RPE65 (PMID:42749779).
- **Populations:** Italian or Italian-American, German, Turkish, British, Black British, South Asian (Indian and Sri Lankan), Iranian and Chinese.
- **Founder effects and consanguinity:** consanguinity is common in the later cohorts, and Karali raises possible founder effects. p.Arg67\* has been seen in more than one Italian-ancestry family.
- **Carrier frequency:** not formally estimated. Individual alleles have gnomAD frequencies at or below about 1.6×10⁻⁵.
- **Sex ratio:** no sex bias is expected; Karali's cohort was 5 male and 3 female.

## 10. Diagnostics

- **Ophthalmic tests:**
  - full-field ERG: rod-cone pattern, scotopic loss greater than photopic
  - fundus autofluorescence: a hyperautofluorescent ring with sparing around the optic disc, or absent autofluorescence in RESORVA
  - SD-OCT: loss of outer retina parafoveally, with the fovea spared
  - Goldmann/Humphrey visual fields; dark-adaptometry, where thresholds are raised
  - slit-lamp examination for cataract (PMID:24916380, 41459630)
- **Systemic tests:**
  - serum creatine kinase (CK), including in patients without muscle symptoms (Radio)
  - neuromuscular examination and muscle biopsy, which shows vacuolar degeneration
  - growth and head-circumference charts; developmental and cognitive assessment; brain MRI if indicated; dental assessment
- **Genetic testing:** exome sequencing has been the diagnostic method in essentially every reported case (NCIT:C101295 (Whole Exome Sequencing)), including trio exome and an undiagnosed-disease hackathon. RDH11 should be included on inherited retinal dystrophy panels and on syndromic intellectual disability and myopathy panels. Panel inclusion was not verified in GTR. Recommended approach: ES/GS or a broad panel, then confirm biallelic phase by parental testing. CMA, karyotype, mtDNA testing and repeat-expansion testing have no role except in the differential diagnosis.
- **Biomarkers:** no disease-specific biomarker. Raised CK is a non-specific early sign. No serum retinoid data have been reported in patients.
- **Diagnostic criteria:** none formally established.
- **Differential diagnosis:**
  - syndromic RP with cataract or neurodevelopmental features: Usher syndrome (Xie excluded CDH23 because hearing was normal); Bardet-Biedl syndrome; Cohen syndrome; peroxisomal disorders; neuronal ceroid lipofuscinoses
  - RDH5-related fundus albipunctatus and RDH12-related LCA/RP, for the retinal phenotype
  - vacuolar myopathies, for the muscle phenotype
- **Screening:** no newborn screening. Cascade carrier testing and testing of siblings are possible once the familial variants are known.

## 11. Outcome and prognosis

- **Survival and life expectancy:** no data. Reported patients have lived into their 60s (Karali P4, age 62).
- **Morbidity:**
  - progressive visual loss towards extinguished ERG and constricted fields
  - surgical complications: aphakia, retinal detachment at 36 y (P4), cystoid macular edema
  - lifelong intellectual disability
  - progressive weakness in the myopathy subgroup
- **Single-patient comorbidities, not clearly attributable to RDH11:** sinus node dysfunction needing a pacemaker; thromboses
- **Prognostic factors:** age and possibly variant type. Residual protein from in-frame exon-skipping alleles versus complete NMD was suggested to explain retinal variability, but this is speculative (PMID:41459630).
- **Quality-of-life measures and prognostic biomarkers:** none available.

## 12. Treatment

There is no disease-modifying therapy. Management is supportive:
- **Cataract extraction:** NCIT:C157809 (Cataract Surgery). In Xie it was done in the same year symptoms began, and night vision worsened afterwards.
- **Cystoid macular edema:** treated with acetazolamide in one patient (Karali P2; carbonic anhydrase inhibitor). This was a single case report, not a recommendation.
- **Low-vision support:** NCIT term not found.
- **Developmental support:** NCIT:C15302 (Physical Therapy), NCIT:C121351 (Occupational Therapy) and NCIT:C159269 (Special Education) (PMID:24916380).
- **Dental:** NCIT:C64248 (Orthodontic Treatment).
- **Counselling:** NCIT:C15240 (Genetic Counseling).
- **Muscle and cardiac:** neuromuscular follow-up. A cardiac check is reasonable given the one patient with sinus node dysfunction; this is expert inference, not a guideline.
- **Pharmacogenomics:** none.
- **Gene, cell or RNA therapy and clinical trials:** none found. Because the disease is loss of function and RDH11 is small, gene replacement is theoretically possible, but multisystem involvement limits an eye-only strategy.
- **Dietary or retinoid supplementation:** not studied. It could carry risk given uncertain RA homeostasis.
- **Treatment algorithms and response data:** none.

## 13. Prevention

- **Primary prevention:** carrier testing in families and consanguineous communities, preimplantation genetic testing (PGT-M) and prenatal diagnosis once the familial variants are known.
- **Secondary prevention:** early detection of cataract to prevent amblyopia; early CK and neuromuscular screening, with Karali calling for "future longitudinal studies with targeted screening."
- **Tertiary prevention:** monitoring for cystoid macular edema and retinal detachment; long-term follow-up even of mild retinal phenotypes ("long-term monitoring is needed", PMID:41459630).
- **Vaccines, public-health measures and prophylaxis:** not applicable.

## 14. Other species and natural disease

- No naturally occurring animal disease is reported; OMIA was not queried.
- Orthologs: mouse Rdh11 (SCALD) in NCBITaxon:10090 (Mus musculus) is SREBP-regulated and reduces short-chain aldehydes and retinals with NADPH; highest expression is in liver and testis, with some in retina (PMID:12807874). A zebrafish ortholog in NCBITaxon:7955 (Danio rerio) is expected but its Gene ID was not retrieved.
- In Japanese eel, rdh11/12-like enzymes act as 17-ketosteroid reductases in sex steroid synthesis (PMID:33271196).
- Overall, the enzyme's function is conserved across vertebrates, while its substrate range varies.
- No zoonotic or cross-species transmission is relevant.

## 15. Model organisms

**Rdh11-/- knockout mice.** Two independent lines exist (PMID:15634683, 15790565).
- **Phenotypes reproduced:** mild retinoid-cycle defects. Dark adaptation is delayed after strong bleaching. The Rdh5-/-Rdh11-/- double knockout stores 73% more cis-retinyl esters than Rdh5-/- alone.
- **Systemic phenotype:** impaired retinol maintenance in liver and testis on a vitamin A-deficient diet (PMID:29567832). Embryos from Rdh11-/- dams have more retinyl esters (PMID:30731079).
- **Hepatic cholesterol and mitochondrial effects:** shown by Rdh11 silencing in mouse liver (PMID:39362601).

**What the mouse does not reproduce:** retinal degeneration (normal morphology "during development or aging"), cataract, microcephaly, growth failure and myopathy. Xie noted the human phenotype was "surprisingly and uniformly severe" by comparison.

**Other models:**
- in vitro: HEK293 cells for 4-HNE protection (PMID:19686838); purified Sf9-expressed enzyme (PMID:14674758)
- No zebrafish, iPSC or organoid models of the disease have been reported.
- Model databases (MGI, IMPC) were not queried.

**Research uses:** retinoid flux and the visual cycle, redundancy between paralogs, and the role of vitamin A diet. There is a clear need for muscle- and brain-focused models.

---

### Key references (PMIDs)
24916380 (Xie 2014), 34988992 (Liu 2022), 41459630 (Stephenson 2025/26), 41904678 (Radio 2026), 42749779 (Karali 2026), 15634683, 15790565, 29567832, 30731079, 12226107, 12036956, 14674758, 12807874, 16787387, 19686838, 18326732, 39362601, 32359649.

Web sources: [MedGen 863679](https://ncbi.nlm.nih.gov/medgen/863679) · [KEGG H02292](https://www.kegg.jp/entry/H02292) · [GTR C4015242](https://www.ncbi.nlm.nih.gov/gtr/conditions/C4015242) · [NORD/MONDO](https://rarediseases.org/mondo-disease/retinitis-pigmentosa-juvenile-cataract-short-stature-intellectual-disability-syndrome/) · [Univ. Arizona Hereditary Ocular Diseases](https://disorders.eyes.arizona.edu/node/2482) · [PubMed 34988992](https://pubmed.ncbi.nlm.nih.gov/34988992/) · [PMC4189905](https://pmc.ncbi.nlm.nih.gov/articles/PMC4189905) · [PMC13743764](https://pmc.ncbi.nlm.nih.gov/articles/PMC13743764/) · [PMC13066773](https://pmc.ncbi.nlm.nih.gov/articles/PMC13066773/)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 23 |
| Resolved | 23 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 6 |
| Quoted claims found in source | 6 |
| Quoted claims **not** found in source | 0 |
| References weighed for topical relevance | 23 |
| On topic | 11 |
| Off topic | 2 |

### References that may not be about this subject

These identifiers resolve, so they are not fabrications, but the records they resolve to share almost none of this report's vocabulary. That is a clue and not a verdict - a paper can be relevant in ways its title and abstract do not spell out - so read them before deciding:

- `PMID:14674758` (3 mentions) - Properties of short-chain dehydrogenase/reductase RalR1: characterization of purified enzyme, its orientation in the microsomal membrane, and distribution in human tissues and cell lines.
  - shared terms: retinal
- `PMID:11245473` (1 mention) - Prostate short-chain dehydrogenase reductase 1 (PSDR1): a new member of the short-chain steroid dehydrogenase/reductase family highly expressed in normal and neoplastic prostate epithelium.
  - shared terms: gene

Weighed against this report's own most characteristic terms: `rdh11`, `karali`, `patient`, `xie`, `retinal`, `disease`, `cataract`, `variant`, `loss`, `phenotype`, `myopathy`, `muscle`, `microcephaly`, `visual`, `mouse`, `radio`, `disability`, `gene`, `intellectual`, `stephenson`.

All extracted references resolved successfully.
Resolving is not the same as being relevant, though - see the references listed above as possibly off topic.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 78 |
| Resolved | 75 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 2 |
| Terms whose name was checked | 47 |
| Terms named correctly | 47 |
| Terms named as a **different** term | 0 |

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `OMIM:616108` (1 mention)
- `ORPHA:436245` (1 mention), reported as "Orphanet"

75 of 78 terms resolved to a current term; the rest could not be looked up either way.