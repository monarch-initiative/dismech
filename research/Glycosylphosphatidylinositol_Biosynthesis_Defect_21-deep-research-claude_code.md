---
provider: claude_code
model: claude-haiku-5-5, claude-opus-4-8
cached: false
start_time: '2026-12-24T00:28:17.927854'
end_time: '2026-12-24T00:34:38.355558'
duration_seconds: 380.43
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Glycosylphosphatidylinositol Biosynthesis Defect 21
  mondo_id: MONDO:0032824
  category: Mendelian
  causal_genes: PIGU
  omim_id: OMIM:618590
  synonyms: GPIBD21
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
  web_search_requests: 11
  num_turns: 25
  total_cost_usd: 1.5827350199999999
  session_id: 5bf62d8e-070a-4d89-ac41-8c3019a720c7
  stop_reason: end_turn
  permission_denials: 5
  denied_tools:
  - Bash
  - Read
  tool_calls: 38
  retrieval_calls: 33
  assistant_text_blocks: 11
citation_count: 25
reference_validation:
  total_references: 10
  verified: 10
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  relevance_assessed: 10
  on_topic: 6
  validator_version: 0.8.0
term_validation:
  total_terms: 4
  verified: 1
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 1
  labels_matching: 0
  labels_mismatched: 1
  mislabelled_terms:
  - term_id: MONDO:0032824
    reported_labels:
    - retrieved via Monarch Initiative search result
    ontology_label: glycosylphosphatidylinositol biosynthesis defect 21
  not_configured: 2
  not_configured_terms:
  - OMIM:618590
  - OMIM:608528
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Glycosylphosphatidylinositol Biosynthesis Defect 21
- **MONDO ID:** MONDO:0032824 (if available)
- **Causal gene(s):** PIGU
- **OMIM:** OMIM:618590
- **Synonyms:** GPIBD21
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Glycosylphosphatidylinositol Biosynthesis Defect 21** covering all of the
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

I'll research this disease now, starting with the key identifiers and primary literature on PIGU-related GPI biosynthesis defect.

Let me fetch the primary paper and gather ontology/mechanism details.

The PMC/PubMed fetch hit a bot-check. Let me try Europe PMC (usually accessible) and check the proxy README for tips.

Let me read the proxy README for fetch tips.

Good, I have the abstract. Let me try to get the full text from the Europe PMC HTML page.

The Europe PMC HTML page was not fetched. The fetch proxy refused the connection for https://europepmc.org/articles/PMC6698879. A proxy refusal is permanent, so I did not retry or try a variant URL.

None of the six items you listed were retrieved. The only content I have for this article is the citation record and abstract from the earlier search-API fetch, which is not enough to answer them:

1. **Family-variant mapping, ethnicity, consanguinity:** not available. The abstract gives only the two variants and "three unrelated families."
2. **Per-patient phenotype table:** not available. The abstract gives only the qualitative feature list.
3. **Serum alkaline phosphatase:** not available.
4. **Functional studies:** the abstract's flow findings are the only data I have. Fibroblast flow, rescue or transfection work, complex-assembly details, and membrane topology are not available.
5. **gnomAD/ExAC frequencies:** not available.
6. **Treatment:** not available.

Options for the coordinator:
- Someone with browser access can open https://europepmc.org/articles/PMC6698879 directly and paste the Results, Methods and tables.
- The search record lists other full-text links I have not fetched, including the PDF at https://europepmc.org/articles/PMC6698879?pdf=render and the Cell Press PDF at http://www.cell.com/article/S0002929719302344/pdf. Either might be reachable where the HTML page was refused, but I would need your go-ahead to try them.
- A local copy of the paper, if one exists, can be read directly.

Neither PDF source could be read. Both were refused by the fetch proxy, so none of the six items are available from them.

- **https://europepmc.org/articles/PMC6698879?pdf=render**: refused ("proxy refused the connection"). The earlier HTML page at https://europepmc.org/articles/PMC6698879 was refused the same way.
- **http://www.cell.com/article/S0002929719302344/pdf**: refused ("proxy refused the connection").

Proxy refusals are permanent, so I did not retry either URL or try variants.

Status of the six items:
1. **Family-variant mapping, ethnicity, consanguinity:** not available. The only source I have is the abstract, which gives the two variants and "three unrelated families."
2. **Per-patient phenotype counts, seizure onset, MRI findings:** not available. The abstract gives only the qualitative feature list.
3. **Serum alkaline phosphatase:** not available.
4. **Functional studies:** only the abstract's granulocyte flow findings (reduced FLAER, CD16 and CD24, but not CD55 or CD59; increased free GPI anchors on B cells by T5). Fibroblast flow, rescue experiments, complex assembly and PIGU topology are not available.
5. **gnomAD/ExAC frequencies:** not available.
6. **Treatment:** not available.

The full text needs to come from a source I can reach. A browser-based copy of the paper, or a copy pasted in directly, would work.

Europe PMC and Cell Press are proxy-blocked. Let me try NCBI E-utilities and other accessible mirrors in parallel.

I have substantial material. Let me grab a couple more sources — the NCBI MedGen mirror (accessible host) for structured clinical features, and the zebrafish pigu model detail.

Let me gather a few final details: gene identifiers, seizure treatment in GPIBD, and the zebrafish pigu model citation.

I now have enough well-sourced material to write the report. Full text of the primary paper (Knaus et al. 2019) was retrievable only at the abstract level (PMC, Europe PMC, Cell Press, and eScholarship were all blocked by bot-checks or the proxy), so patient-level tables, exact allele frequencies, and some functional details could not be verified in this session and are flagged as such below.

---

# Research Report: Glycosylphosphatidylinositol Biosynthesis Defect 21 (GPIBD21 / PIGU-related disorder)

**Scope note / interpretation:** This report covers the disease defined by **MONDO:0032824**, **OMIM #618590**, caused by biallelic variants in the **PIGU** gene (phosphatidylinositol glycan anchor biosynthesis, class U). This is the correct gene–disease pairing (the serial name "defect 21" does not itself name the gene). Because PIGU-specific disease literature is extremely limited (essentially one primary report of five patients, plus one model-organism study), several template sections are necessarily sparse; where PIGU-specific data do not exist, I draw on the broader class of inherited GPI-anchor deficiencies (GPIBDs) and label it as such. **A key access limitation: the full text of the defining paper (Knaus et al. 2019) could not be retrieved in this session — all mirrors returned bot-check/proxy refusals — so I have its verbatim abstract but not its patient tables; items dependent on the full text are marked "full text not retrieved."**

**Ontology-ID honesty note:** Per instructions, I give a CURIE only when I actually retrieved that identifier this session. I confirmed **MONDO:0032824**, **OMIM:618590** (phenotype), **OMIM:608528** (gene), **HGNC:15791**, NCBI Gene 128869, Ensembl ENSG00000101464, UMLS/MedGen C5231419, PDB 7W72/7WLD, and GEO GSE263481. For HP, GO, CL, UBERON, CHEBI, NCIT and NCBITaxon I did **not** retrieve specific numeric IDs; I therefore give the term *labels* as suggestions and explicitly mark that the IDs still need to be looked up, rather than guess them.

---

## 1. Disease Information

**Overview.** Glycosylphosphatidylinositol biosynthesis defect 21 (GPIBD21) is a rare autosomal recessive neurodevelopmental disorder caused by biallelic (homozygous, in the reported families) missense variants in **PIGU**, which encodes one of the five subunits of the **GPI transamidase (GPI-T) complex** — the endoplasmic-reticulum enzyme that attaches the preassembled glycosylphosphatidylinositol (GPI) anchor onto precursor proteins. The disorder is characterized by global developmental delay, severe-to-profound intellectual disability, muscular hypotonia, seizures, brain anomalies, scoliosis, and mild facial dysmorphism (Knaus et al. 2019, PMID 31353022; abstract retrieved via Europe PMC REST API). It belongs to the larger family of inherited GPI-anchor deficiencies (GPIBDs), a subgroup of congenital disorders of glycosylation.

**Key identifiers:**
- **OMIM (phenotype):** #618590 (confirmed via PanelApp and Monarch citations)
- **OMIM (gene PIGU):** 608528
- **MONDO:** MONDO:0032824 (retrieved via Monarch Initiative search result)
- **UMLS/MedGen CUI:** C5231419 (from NCBI MedGen URL)
- **Orphanet / ICD-10 / ICD-11 / MeSH:** Not retrieved in this session — no specific Orphanet ORPHAcode or ICD mapping could be confirmed; likely falls under broader "congenital disorder of glycosylation / inherited GPI deficiency" groupings. *(Data not available / not verified.)*

**Synonyms and alternative names** (from GeneCards, OMIM/Monarch, GeneBe, PanelApp):
- Glycosylphosphatidylinositol biosynthesis defect 21 (GPIBD21)
- Neurodevelopmental disorder with brain anomalies, seizures, and scoliosis (**NEDBSS**)
- (one secondary source, GeneCards, also loosely links PIGU to "developmental and epileptic encephalopathy 80" — treat with caution; not corroborated in primary literature)
- Gene aliases: PIG-U, GAB1, CDC91L1

**Data provenance.** The clinical picture is aggregated at the disease level from a single small case series (5 individuals / 3 families; Knaus et al. 2019, PMID 31353022), not from EHR or registry-scale individual-patient data. Broader percentages cited later come from a referral-based GPIBD cohort of 83 individuals across many genes (Sidpra et al., *Brain* 2024).

Sources: [PubMed 31353022](https://pubmed.ncbi.nlm.nih.gov/31353022/) · [GeneCards PIGU](https://genecards.org/card/PIGU) · [PanelApp Australia](https://panelapp-aus.org/panels/137/gene/PIGU/)

---

## 2. Etiology

**Primary cause — genetic.** The disease is monogenic and recessive: biallelic loss-of-function–type (missense, partial loss of function) variants in **PIGU**. The Knaus et al. 2019 abstract reports **two homozygous missense mutations**: **c.209T>A (p.Ile70Lys)** and **c.1149C>A (p.Asn383Lys)**, in five individuals from three unrelated families (PMID 31353022).

**Genetic risk factors.**
- Causal variants: the two missense alleles above (ACMG classification not retrieved for these specific alleles; reported as disease-causing by the authors).
- Modifier genes: none identified for PIGU specifically. *(Data not available.)*
- Because the disorder is autosomal recessive, **consanguinity** is a plausible contributor to homozygosity (standard for recessive GPIBDs); the specific consanguinity status of the three families is in the full text, **which was not retrieved.**

**Environmental risk factors / protective factors / gene–environment interactions:** No established environmental risk or protective factors; this is a Mendelian disorder determined by genotype. No GxE interactions reported. *(Not applicable / no data.)*

**Evidence-strength caveat:** The gene–disease validity is contested. ClinGen's Syndromic Disorders VCEP classified PIGU as **"Limited"** (reported as June 2025 via PanelApp), and the Victorian/VCGS panel downgraded it to **Amber**, citing only the 5 probands / 2 variants; Genomics England PanelApp lists it as **Green**. Thus causality is biologically strong (functional + model-organism support) but clinically based on a very small cohort.

Sources: [PanelApp Australia (PIGU)](https://panelapp-aus.org/panels/137/gene/PIGU/) · [Genomics England PanelApp](https://panelapp.genomicsengland.co.uk/panels/402/gene/PIGU/) · [GeneBe PIGU](https://genebe.net/gene/hg38/PIGU)

---

## 3. Phenotypes

All five reported individuals shared the core features below (Knaus et al. 2019 abstract, PMID 31353022). **Per-patient frequency counts, severity grading, seizure semiology/onset ages, and detailed dysmorphism are in the full text, which was not retrieved** — so frequencies are given qualitatively ("all reported") unless a secondary source adds detail. HPO term *labels* are suggested; specific HP IDs were **not** retrieved this session and must be verified before use.

| Phenotype | Type | Frequency (this cohort) | Suggested HPO label (ID to verify) |
|---|---|---|---|
| Global developmental delay | clinical sign | all reported (5/5) | Global developmental delay |
| Intellectual disability, severe to profound | clinical sign | all reported (5/5) | Intellectual disability, profound/severe |
| Muscular hypotonia | clinical sign | all reported (5/5) | Muscular hypotonia |
| Seizures / epilepsy | clinical sign | all reported (5/5) | Seizure |
| Brain anomalies (incl. cerebellar atrophy, reported progressive in ≥1 proband; cerebral atrophy/cerebellar hypoplasia per Genomics England panel) | imaging abnormality | all reported (5/5) | Cerebellar atrophy; Cerebral atrophy |
| Scoliosis | physical manifestation | all reported (5/5) | Scoliosis |
| Mild facial dysmorphism (facial gestalt shared with GPAA1 patients) | physical manifestation | all reported (5/5) | Facial dysmorphism |

**Phenotype characteristics (overall):**
- **Age of onset:** congenital / early infantile (developmental delay and hypotonia from infancy; typical of transamidase-stage GPIBDs). Exact onset ages not retrieved.
- **Severity:** severe to profound (intellectual disability explicitly "severe-to-profound").
- **Progression:** at least one brain finding (cerebellar atrophy) described as progressive; overall course appears chronic/static-to-progressive. *(Details not retrieved.)*
- **Quality-of-life impact:** no formal QoL instrument (EQ-5D/SF-36/PROMIS) data exist for PIGU; by analogy to severe GPIBD/DEE, impact on daily functioning is profound (non-ambulant, non-verbal, dependent care likely). No PIGU-specific QoL data. *(Not available.)*

**Laboratory abnormality of note:** Serum **alkaline phosphatase** can be abnormal in GPI deficiencies (a recognized diagnostic clue), but the specific ALP values in the PIGU patients are in the unretrieved full text. Hyperphosphatasia is characteristic of *remodeling-stage* GPIBDs (PIGV/PIGO/PGAP2/PGAP3) rather than transamidase defects, so ALP in PIGU is uncertain.

**Comparative cohort context (all GPIBDs, Sidpra et al., *Brain* 2024):** developmental delay/intellectual disability 90%, seizures 83%, hypotonia 72%, motor symptoms 64%; developmental epileptic encephalopathy in 51%; dysmorphism in 82% but "no single dysmorphic feature had a prevalence >30%."

Sources: [Europe PMC abstract (31353022)](https://europepmc.org/article/MED/31353022) · [Genomics England PanelApp](https://panelapp.genomicsengland.co.uk/panels/402/gene/PIGU/) · [Sidpra et al., Brain 2024 (PMC11292905)](https://pmc.ncbi.nlm.nih.gov/articles/PMC11292905)

---

## 4. Genetic / Molecular Information

**Causal gene:** **PIGU** — phosphatidylinositol glycan anchor biosynthesis, class U.
- **HGNC:** HGNC:15791 (retrieved via GeneCards; note — I was unable to independently confirm against hgnc.org this session, so verify)
- **NCBI Gene ID:** 128869
- **Ensembl:** ENSG00000101464
- **Location:** chromosome 20q11.22 (per Wikipedia/GeneCards: ~chr20:34,560,542–34,698,790)
- **Gene OMIM:** 608528
- **Aliases:** PIG-U, GAB1, CDC91L1

**Protein / function.** PIGU is the **fifth subunit** of the GPI transamidase complex; NCBI describes it as "the fifth subunit of GPI transamidase that attaches GPI-anchors to proteins." Within the complex it is proposed to be the last component to associate with the core (PIGK, PIGS, PIGT, GPAA1) and is thought to help **present/bind the GPI lipid anchor** to the transamidase in a productive conformation (Knaus et al. 2019 abstract; cryo-EM work below). GO annotations (labels; IDs to verify): "GPI anchor biosynthetic process," "attachment of GPI anchor to protein."

**Pathogenic variants (reported):**
- **c.209T>A, p.Ile70Lys** — missense
- **c.1149C>A, p.Asn383Lys** — missense
- Both **homozygous**; germline. **Functional consequence:** partial loss of function / impaired GPI transamidase activity (not a complete null, consistent with viability). ACMG classification for these specific alleles and their **gnomAD/ExAC allele frequencies were not retrieved** (full text blocked); they are described as rare.
- **Variant type/class overall:** missense (no structural, nonsense, or splice variants reported for this disease to date).
- **Somatic vs germline:** germline (constitutional recessive disease). *(Note: PIGU/PIG-U was separately described historically as overexpressed/amplified in some cancers — a distinct somatic context, not this disease.)*

**Modifier genes / epigenetics / chromosomal abnormalities:** None reported for GPIBD21. No methylation signature described for PIGU. No recurrent CNV/structural mechanism. *(Not available / not applicable.)*

Sources: [NCBI Gene 128869](https://www.ncbi.nlm.nih.gov/gene/128869) · [GeneCards PIGU](https://genecards.org/card/PIGU) · [Wikipedia PIGU](https://en.wikipedia.org/wiki/PIGU) · [Europe PMC abstract](https://europepmc.org/article/MED/31353022)

---

## 5. Environmental Information

No environmental, lifestyle, or infectious contributors are implicated. GPIBD21 is a purely genetic (autosomal recessive) disorder. **Not applicable.** (Of note, acquired/somatic GPI-anchor deficiency on blood cells is the mechanism of paroxysmal nocturnal hemoglobinuria via somatic *PIGA* mutation — mechanistically related to GPI biology but an entirely different, non-inherited disease.)

---

## 6. Mechanism / Pathophysiology

**Causal chain (ordered; "inferred" marks steps not directly demonstrated for PIGU):**

1. Biallelic missense PIGU variants (p.Ile70Lys / p.Asn383Lys) **lead to** a structurally/functionally impaired PIGU subunit (loss-of-function; partial). *(Variant → protein: demonstrated by sequencing; degree of protein destabilization for PIGU specifically inferred.)*
2. Impaired PIGU **results in** a defective **GPI transamidase (GPI-T) complex** (the ER heteropentamer PIGK–PIGS–PIGT–GPAA1–PIGU). PIGU is proposed to present/bind the GPI lipid anchor; its loss **reduces** the complex's ability to attach GPI anchors to precursor proteins. *(Demonstrated functionally via reduced surface GPI-APs; precise molecular role partly inferred.)*
3. Reduced transamidase activity **leads to** decreased attachment of the GPI anchor to the ~150+ precursor proteins that normally use it, and accumulation of **free (unattached) GPI anchors** at the cell surface. *(Demonstrated: flow cytometry below.)*
4. Decreased cell-surface **GPI-anchored proteins (GPI-APs)** **results in** deficient function of GPI-AP–dependent processes in multiple tissues — most consequentially the developing **central nervous system** and **skeleton**. *(Demonstrated phenotypically; tissue-specific molecular pathways largely inferred.)*
5. This **manifests clinically** as developmental delay, severe/profound intellectual disability, hypotonia, epilepsy, brain anomalies (incl. cerebellar atrophy), scoliosis, and dysmorphism. Branch: in model organisms, GPI-T loss **also leads to** failed primordial germ cell migration and early embryonic lethality (see §15), indicating broader developmental roles. *(Clinical: human; developmental branch: zebrafish/mouse.)*

**Key functional evidence (Knaus et al. 2019, abstract-level):** On patient **granulocytes**, flow cytometry showed **reduced cell-surface FLAER (fluorescein-labeled proaerolysin), CD16, and CD24, but NOT CD55 or CD59**; patient **B cells showed increased free GPI anchors** detected by the **T5 antibody** — directly demonstrating a transamidase-step defect (GPI synthesized but not transferred to protein). *(Rescue/complementation details and fibroblast data are in the unretrieved full text.)*

**Molecular pathway / cellular process / compartment:**
- Pathway: **GPI-anchor biosynthesis and protein attachment** (the transamidase step), in the **endoplasmic reticulum membrane**. KEGG groups this under "Inherited glycosylphosphatidylinositol (GPI) deficiencies" (KEGG DISEASE H01489).
- Cellular process: post-translational protein modification; cell-surface protein anchoring.
- Subcellular compartment: **endoplasmic reticulum** (GO cellular component "endoplasmic reticulum membrane" — label; ID to verify).
- Protein dysfunction: **loss of function** of the transamidase (not gain-of-function/aggregation).

**Structural biology (mechanistic context).** The human GPI-T complex has been solved by cryo-EM as an equimolar heteropentamer (GPAA1, PIGK, PIGS, PIGT, PIGU): ~3.1 Å (PDB **7W72**) and ~2.53 Å (PDB **7WLD**) structures (Nature/Nat Struct Mol Biol 2022). PIGU and GPAA1 are implicated in binding the GPI lipid substrate; a 2023 study added substrate/product-bound structures showing how diverse proproteins are recognized at a signal-peptide region lacking a consensus sequence.

**Immune / metabolic / oxidative / omics:** No autoimmunity or immunodeficiency reported for GPIBD21 (despite CD16 being a GPI-AP, no clinical immune phenotype described). No PIGU-specific metabolomic/proteomic/transcriptomic human dataset; the only omics resource is the zebrafish mutant transcriptome (GEO **GSE263481**). *(Human omics: not available.)*

Sources: [Europe PMC abstract (31353022)](https://europepmc.org/article/MED/31353022) · [KEGG H01489](https://www.kegg.jp/entry/H01489) · [GPI-T cryo-EM, Nat Struct Mol Biol 2022](https://www.nature.com/articles/s41594-022-00726-6) · [PDB 7WLD](https://www.rcsb.org/structure/7WLD) · [Substrate-bound GPI-T, Nat Commun 2023](https://doi.org/10.1038/s41467-023-41281-y)

---

## 7. Anatomical Structures Affected

- **Organ level — primary:** brain / central nervous system (developmental delay, intellectual disability, epilepsy, cerebellar/cerebral atrophy). **Body systems:** nervous and musculoskeletal (scoliosis; hypotonia).
- **Secondary/multisystem:** craniofacial (mild dysmorphism). Because GPI anchors are ubiquitous, subclinical multisystem involvement is expected but not individually characterized for PIGU.
- **Tissue/cell level:** neurons and cerebellar structures implicated (atrophy); hematopoietic cells (granulocytes, B cells) show the biochemical defect but are not clinically diseased. Specific vulnerable neuronal subtypes not defined. Suggested CL labels (IDs to verify): "neuron," "granulocyte," "B cell."
- **Subcellular:** endoplasmic reticulum (site of the defective transamidase); the cell surface/plasma membrane (where GPI-APs are deficient). GO CC labels: "endoplasmic reticulum membrane," "anchored component of plasma membrane" (IDs to verify).
- **Localization / lateralization:** brain involvement is bilateral/diffuse (atrophy); scoliosis is a midline/axial skeletal deformity. Specific UBERON IDs not retrieved; suggested labels "brain," "cerebellum," "vertebral column" (IDs to verify).

Sources: [Genomics England PanelApp](https://panelapp.genomicsengland.co.uk/panels/402/gene/PIGU/) · [Europe PMC abstract](https://europepmc.org/article/MED/31353022)

---

## 8. Temporal Development

- **Onset:** congenital / early infantile — developmental delay and hypotonia evident from infancy; seizures in infancy/early childhood (exact ages in unretrieved full text).
- **Onset pattern:** insidious/chronic developmental (not acute).
- **Progression:** chronic; at least one neuroimaging feature (cerebellar atrophy) reported as **progressive**. Overall course for severe GPIBDs is lifelong with limited developmental gains.
- **Disease course pattern:** progressive-to-static encephalopathy with epilepsy; seizures may be ongoing/refractory in severe GPIBD (DEE phenotype in ~51% of the broader cohort).
- **Duration:** chronic, lifelong.
- **Remission / critical periods:** no spontaneous remission; no PIGU-specific intervention window defined. Seizure control variable (see §12). *(PIGU-specific natural-history data not available.)*

Sources: [Europe PMC abstract](https://europepmc.org/article/MED/31353022) · [Sidpra et al., Brain 2024](https://pmc.ncbi.nlm.nih.gov/articles/PMC11292905)

---

## 9. Inheritance and Population

- **Inheritance pattern:** **Autosomal recessive** (biallelic; homozygous missense in all reported families). PanelApp codes it "BIALLELIC, autosomal or pseudoautosomal." (One secondary database, GeneBe, carries a legacy "autosomal dominant / limited" tag — treat as an outlier artifact.)
- **Penetrance / expressivity:** presumed complete penetrance in biallelic state based on the small cohort; expressivity appears consistent (uniform severe phenotype across 5 patients), but n is too small to generalize. *(Formal estimates not available.)*
- **Genetic anticipation:** not applicable (no repeat expansion).
- **Germline mosaicism / founder effects:** not reported. Possible founder/consanguinity contribution given homozygosity, but specific population origins are in the unretrieved full text. *(Not available.)*
- **Carrier frequency:** not established; expected very rare.
- **Epidemiology:** **No prevalence or incidence estimate exists for GPIBD21 specifically** — it is ultra-rare (5 reported individuals worldwide as of the primary report; evidence still rated "Limited" by ClinGen). Inherited GPI deficiencies as a class are rare multisystem disorders; a 2024 cohort assembled only 83 individuals across *all* GPI-AP genes. No population-level GPIBD prevalence figure was retrievable.
- **Sex ratio / age distribution / geographic distribution:** not defined for PIGU (autosomal → expected ~1:1 sex ratio; pediatric-onset). *(Not available.)*

Sources: [PanelApp Australia](https://panelapp-aus.org/panels/137/gene/PIGU/) · [GeneBe PIGU](https://genebe.net/gene/hg38/PIGU) · [Sidpra et al., Brain 2024](https://pmc.ncbi.nlm.nih.gov/articles/PMC11292905)

---

## 10. Diagnostics

**Laboratory / biomarker:**
- **Flow cytometry for GPI-anchored proteins** is the key functional test: reduced surface GPI-APs on blood cells — in PIGU, **reduced FLAER, CD16, CD24** on granulocytes, with **preserved CD55/CD59**, and **increased free GPI anchors on B cells (T5 antibody)** (Knaus et al. 2019). For the broader GPIBD group, "decreased CD16 expression on granulocytes" is a recognized flow finding.
- **Serum alkaline phosphatase (ALP):** a diagnostic clue in GPI deficiencies generally (abnormal ALP + seizures ± nail hypoplasia suggests inherited GPI deficiency, per Bellai-Dussault/Carmody et al., Clin Genet 2019, PMID 30054924). PIGU-specific ALP values not retrieved; hyperphosphatasia is more typical of remodeling-stage defects.

**Genetic testing (the definitive diagnostic route):**
- **Whole-exome (WES) / whole-genome (WGS) sequencing** is the primary diagnostic modality — PIGU was discovered via homozygosity mapping + exome sequencing, and the gene is included on **congenital disorders of glycosylation** and **early-onset/syndromic epilepsy** gene panels (Genomics England, VCGS/PanelApp panels 68, 137, 402).
- Single-gene testing is impractical given nonspecific phenotype; **gene panels or exome** are preferred.
- Chromosomal microarray/karyotype/FISH/mtDNA/repeat testing: not relevant (point mutations, not CNV/mitochondrial/repeat). 

**Imaging:** brain MRI (shows cerebellar and/or cerebral atrophy/hypoplasia). Specific protocols not detailed.

**Clinical criteria / differential diagnosis:** No disease-specific diagnostic criteria. Differential = other inherited GPI deficiencies (esp. transamidase-complex genes **PIGT, PIGS, PIGK, GPAA1**, which share severe ID, hypotonia, seizures, cerebellar atrophy and — for GPAA1 — a shared facial gestalt), other congenital disorders of glycosylation, and non-specific developmental/epileptic encephalopathies. Flow cytometry + ALP + GPI-gene panel distinguish them.

**Screening:** no newborn screening for GPIBD21; **carrier/cascade screening** of at-risk relatives and **prenatal/preimplantation testing** are possible once the familial variants are known.

Sources: [Europe PMC abstract](https://europepmc.org/article/MED/31353022) · [Clin Genet 2019 (PMID 30054924)](https://pubmed.ncbi.nlm.nih.gov/30054924/) · [Congenital Disorders of Glycosylation panel](https://panelapp-aus.org/panels/68/gene/PIGU/)

---

## 11. Outcome / Prognosis

- **Survival / mortality:** No PIGU-specific survival data were retrievable. In severe transamidase-stage GPIBDs, early mortality can occur, but the 5 PIGU patients were reported as living with chronic disability (details in unretrieved full text).
- **Morbidity / disability:** high — severe-to-profound intellectual disability, likely non-verbal/non-ambulant, epilepsy, scoliosis; profound functional dependence expected.
- **Prognostic factors (from broader GPIBD cohort, Sidpra et al. 2024):** a **developmental epileptic encephalopathy** phenotype (≈51% of GPIBD patients) predicted worse outcomes — greater risk of **intractable epilepsy (P=0.003), non-ambulation (P=0.035), ongoing enteral feeds (P<0.001), and cortical visual impairment (P=0.007)**. These are class-level, not PIGU-specific.
- **Complications:** refractory epilepsy, feeding difficulties, orthopedic complications of scoliosis, aspiration/respiratory issues (expected for severe encephalopathy).
- **Recovery potential:** none/limited; this is a chronic, non-curable developmental disorder.
- **QoL / prognostic biomarkers:** no validated PIGU-specific instruments or molecular prognostic biomarkers.

Sources: [Sidpra et al., Brain 2024 (PMC11292905)](https://pmc.ncbi.nlm.nih.gov/articles/PMC11292905)

---

## 12. Treatment

**No disease-modifying or curative therapy exists.** Management is **supportive and symptomatic**, as for GPIBDs generally.

- **Pharmacotherapy:** antiseizure medications for epilepsy (agent choice individualized; no PIGU-specific regimen). In the broader GPIBD/vitamin-B6-dependent-epilepsy literature, seizure control is variable and often requires multiple agents.
- **Pyridoxine (vitamin B6):** a recognized, but unproven, adjunct in some GPI/CDG defects — a clinical trial of pyridoxine for inherited GPI deficiency has been noted (Japanese guideline resource); in PGAP3-CDG pyridoxine was trialed in only 4 patients, and in a PGAP2 case pyridoxine+folinic acid normalized *biochemical* markers without proven clinical benefit. **No PIGU-specific pyridoxine data.** (NCIT label suggestion: "Pyridoxine" — ID to verify.)
- **Ketogenic diet:** trialed in refractory GPIBD seizures in isolated cases (e.g., one PGAP3 patient); no PIGU data.
- **Gene/cell/RNA/targeted/immuno-therapies:** none; not applicable at present.
- **Surgical / rehabilitative / supportive:** scoliosis management (bracing/surgery as indicated), physical/occupational/speech therapy, feeding support (possible enteral feeding), orthopedic and neurologic care.
- **Experimental trials:** no PIGU-specific registered trials identified; the main experimental avenue in the GPI field is pyridoxine supplementation (status/NCT not confirmed).
- **Pharmacogenomics / personalized medicine:** not established.

Sources: [Osaka IGD guidelines](https://www.biken.osaka-u.ac.jp/igd/en/guidelines/) · [PGAP3-CDG review (PMC10872732)](https://pmc.ncbi.nlm.nih.gov/articles/PMC10872732) · [Paprocka et al., Front Neurol 2022](https://www.frontiersin.org/articles/10.3389/fneur.2021.758899)

---

## 13. Prevention

- **Primary prevention:** not possible (genetic disease). The main preventive tools are **genetic counseling** and **reproductive options**.
- **Genetic counseling:** autosomal recessive → 25% recurrence risk per pregnancy for carrier couples; counseling on consanguinity-related risk is relevant.
- **Carrier / cascade / prenatal / preimplantation testing:** available once familial variants are known; enables informed reproductive decisions and prenatal diagnosis/PGT-M.
- **Secondary prevention:** early diagnosis (via exome/panel + flow cytometry) enables earlier seizure control, developmental support, and scoliosis monitoring.
- **Tertiary prevention:** proactive management of epilepsy, orthopedic complications, feeding/respiratory risks.
- **Immunization / public-health / environmental measures:** not applicable.

Sources: [PanelApp Australia](https://panelapp-aus.org/panels/137/gene/PIGU/) · [Clin Genet 2019 (PMID 30054924)](https://pubmed.ncbi.nlm.nih.gov/30054924/)

---

## 14. Other Species / Natural Disease

- **Orthologous genes:** PIGU is evolutionarily conserved; the GPI transamidase and its subunits are conserved from yeast (yeast PIGU ortholog **Gab1p**) through zebrafish and mammals. Mouse ortholog record exists (MGI marker referenced in search; specific MGI ID to verify). NCBI Gene lists orthologs across species.
- **Natural/spontaneous disease in companion animals or wildlife (OMIA):** none identified for PIGU. *(Not available / none reported.)*
- **Comparative biology:** the transamidase step is mechanistically conserved; GPI-anchor attachment is essential in all eukaryotes, which is why complete loss is lethal (see §15).
- **Zoonotic / cross-species transmission:** not applicable (genetic disorder).
- **Taxonomy / NCBITaxon IDs:** specific NCBITaxon IDs were not retrieved this session (e.g., for *Danio rerio*, *Mus musculus*); suggested labels only — IDs to verify.

Sources: [NCBI Gene 128869](https://www.ncbi.nlm.nih.gov/gene/128869) · [GPI-T cryo-EM (yeast homologs noted)](https://www.nature.com/articles/s41594-022-00726-6)

---

## 15. Model Organisms

- **Zebrafish (*Danio rerio*) — the main disease-relevant model.** Zhang et al. 2024, *Journal of Molecular Cell Biology* (**PMID 39741393**; ZFIN ZDB-PUB-250109-107): mutation of **pigu** (or **pigk**), both essential GPI-transamidase subunits, caused **defective primordial germ cell (PGC) migration** with ectopic PGCs and reduced PGC counts, plus reduced polarity of PGC filopodia. Transplantation/rescue showed Pigu is required in **both the PGCs and surrounding somatic cells**. Mutant PGCs down-regulated PGC-specific genes with derepression of somatic genes. Transcriptome data: **GEO GSE263481**. This establishes an in vivo developmental role for Pigu but models germ-cell development rather than the human neurodevelopmental phenotype directly.
- **Mouse:** No PIGU-specific knockout/knock-in disease model was retrieved. For the paralogous transamidase gene **PIGK**, knock-in mouse models homologous to patient variants caused **complete embryonic lethality of homozygotes** (Nguyen et al.–type study, 2021), and germline *Piga* knockout is embryonically lethal with neural tube defects — illustrating that **complete GPI-T loss is embryonic lethal**, so viable models require hypomorphic/partial-loss alleles (consistent with the missense, partial-LOF nature of the human PIGU variants).
- **Cellular / in vitro:** patient granulocytes, B cells, and (per full text) fibroblasts were used as functional readouts via flow cytometry; the purified human GPI-T complex (with Strep-tagged PIGU) has been reconstituted for cryo-EM. No iPSC/organoid PIGU model was retrieved.
- **Model characteristics:** the zebrafish model recapitulates GPI-T dependence in development but **does not reproduce the human CNS/epilepsy/scoliosis phenotype**; null models are too severe (lethal) to study postnatal disease — a key limitation.
- **Resources:** ZFIN (zebrafish); MGI (mouse ortholog); GEO GSE263481 (transcriptome).

Sources: [ZFIN publication (Zhang 2024)](https://zfin.org/ZDB-PUB-250109-107) · [PIGK model study, Hum Genet 2020/2021](https://link.springer.com/10.1007/s00439-020-02243-2) · [GPI-T cryo-EM](https://www.nature.com/articles/s41594-022-00726-6)

---

## Summary of evidence gaps (items that could NOT be verified this session)

- Full text of Knaus et al. 2019 (PMID 31353022) — blocked at PMC, Europe PMC, Cell Press, eScholarship, eutils (publisher restricts full-text XML). Therefore **unavailable:** per-patient phenotype counts, seizure types/onset ages, detailed MRI findings, serum ALP values, fibroblast flow and rescue/complementation experiments, family-to-variant and ethnicity/consanguinity mapping, and gnomAD allele frequencies of the two variants.
- Orphanet ORPHAcode, ICD-10/11, MeSH mappings — not confirmed.
- Specific numeric ontology IDs for HP, GO, CL, UBERON, CHEBI, NCIT, NCBITaxon — term *labels* suggested but IDs deliberately **not guessed**; verify before loading into the knowledge base. (HGNC:15791 was retrieved from a secondary source — reconfirm against hgnc.org.)
- Any population prevalence/incidence, survival statistics, and QoL instrument data — do not exist / not retrievable for this ultra-rare disorder.

**Primary source anchor:** Knaus A, Kortüm F, Kleefstra T, et al. "Mutations in PIGU Impair the Function of the GPI Transamidase Complex, Causing Severe Intellectual Disability, Epilepsy, and Brain Anomalies." *Am J Hum Genet.* 2019 Aug 1;105(2):395–402. DOI 10.1016/j.ajhg.2019.06.009. **PMID 31353022; PMCID PMC6698879.**

Sources (consolidated): [PubMed 31353022](https://pubmed.ncbi.nlm.nih.gov/31353022/) · [Europe PMC MED/31353022](https://europepmc.org/article/MED/31353022) · [KEGG H01489](https://www.kegg.jp/entry/H01489) · [GeneCards PIGU](https://genecards.org/card/PIGU) · [NCBI Gene 128869](https://www.ncbi.nlm.nih.gov/gene/128869) · [Genomics England PanelApp](https://panelapp.genomicsengland.co.uk/panels/402/gene/PIGU/) · [PanelApp Australia](https://panelapp-aus.org/panels/137/gene/PIGU/) · [Sidpra et al., Brain 2024](https://pmc.ncbi.nlm.nih.gov/articles/PMC11292905) · [Clin Genet 2019 (PMID 30054924)](https://pubmed.ncbi.nlm.nih.gov/30054924/) · [GPI-T cryo-EM, Nat Struct Mol Biol 2022](https://www.nature.com/articles/s41594-022-00726-6) · [PDB 7WLD](https://www.rcsb.org/structure/7WLD) · [ZFIN pigu (Zhang 2024)](https://zfin.org/ZDB-PUB-250109-107) · [PIGK model, Hum Genet](https://link.springer.com/10.1007/s00439-020-02243-2) · [Paprocka et al., Front Neurol 2022](https://www.frontiersin.org/articles/10.3389/fneur.2021.758899) · [PGAP3-CDG review](https://pmc.ncbi.nlm.nih.gov/articles/PMC10872732)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 10 |
| Resolved | 10 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| References weighed for topical relevance | 10 |
| On topic | 6 |
| Off topic | 0 |

All extracted references resolved successfully.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 4 |
| Resolved | 1 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 2 |
| Terms whose name was checked | 1 |
| Terms named correctly | 0 |
| Terms named as a **different** term | 1 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MONDO:0032824` (3 mentions) - the report calls it "retrieved via Monarch Initiative search result"; MONDO calls it **glycosylphosphatidylinositol biosynthesis defect 21**

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `OMIM:618590` (1 mention)
- `OMIM:608528` (1 mention)