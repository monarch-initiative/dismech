---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-18T20:07:36.139938'
end_time: '2026-12-18T20:15:19.544956'
duration_seconds: 463.41
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Familial Caudal Dysgenesis
  mondo_id: MONDO:0010831
  category: Mendelian
  causal_genes: VANGL1
  omim_id: OMIM:600145
  synonyms: Rudd-Klimek syndrome; caudal regression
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
  num_turns: 16
  total_cost_usd: 1.228799875
  session_id: 2f6a30fd-8826-41c3-a449-1cf8c2200b85
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 159
  retrieval_calls: 157
  assistant_text_blocks: 4
citation_count: 16
reference_validation:
  total_references: 47
  verified: 46
  not_found: 1
  unverifiable: 0
  confabulation_rate: 0.021
  relevance_assessed: 46
  on_topic: 21
  unresolved_references:
  - DOI:10.1016/j.mod.2009.12.002
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 67
  verified: 63
  not_found: 0
  obsolete: 0
  unverifiable: 2
  confabulation_rate: 0.0
  labels_checked: 58
  labels_matching: 58
  not_configured: 2
  not_configured_terms:
  - OMIM:600145
  - ORPHA:1768
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Familial Caudal Dysgenesis
- **MONDO ID:** MONDO:0010831 (if available)
- **Causal gene(s):** VANGL1
- **OMIM:** OMIM:600145
- **Synonyms:** Rudd-Klimek syndrome; caudal regression
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Familial Caudal Dysgenesis** covering all of the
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

Curl isn't permitted; I'll use WebSearch and the web-fetch agent.

The ten PMIDs were re-read from the Europe PMC EXT_ID endpoint, and all returned HTTP 200 with the full abstractText. The broad VANGL1 query returned 177 hits, and I could read only parts of them verbatim (details under the last heading). Quotes are kept to 120 characters or fewer. Each PMID's abstract is paraphrased, so the paraphrases rest on the abstract text only, not the full papers.

## 17409324, Kibar Z et al., N Engl J Med 2007 (DOI 10.1056/nejmoa060651)

**(a) Findings**
- Three VANGL1 mutations were found in patients with neural-tube defects (NTDs).
- V239I and R274Q were found in familial cases. M328T was found in a sporadic case.
- V239I arose as a spontaneous mutation in a familial setting.
- V239I abolished binding of VANGL1 to disheveled-1, -2 and -3 in a protein-protein interaction assay.
- Phenotypes named are anencephaly and spina bifida.
- The abstract does not give patient numbers, which family carried which variant, carrier phenotypes, caudal regression or sacral agenesis, inheritance model, or penetrance. It also does not state whether V239I is de novo, only that it was spontaneous.

**(b) Quotes**
- "familial types (V239I and R274Q) and a sporadic type (M328T) of the disease"
- "including a spontaneous mutation (V239I) appearing in a familial setting"
- "These findings implicate VANGL1 as a risk factor in human neural-tube defects."

## 2225526, Rudd NL and Klimek ML, Clin Genet 1990 (DOI 10.1111/j.1399-0004.1990.tb03567.x)

**(a) Findings**
- The report describes one sibship of four sibs with varying degrees of caudal dysgenesis.
- Case 1 had aberrant umbilical cord vasculature with a single umbilical artery near the placental insertion.
- Cases 2 and 3 had full sirenomelia. Case 2 is not described further in the abstract. Case 3 had a complex congenital heart defect.
- Case 4 had an imperforate anus and an excessively long umbilical cord.
- The father's half-sib had an imperforate anus, a rectovaginal fistula and genitourinary anomalies. This person is a relative, not one of the four sibs.
- Number of kindreds: the abstract describes one family and does not state a number. Affected count: four sibs with caudal dysgenesis, plus one paternal half-sib with related anomalies.
- Inheritance: the authors say "a dominant gene with reduced penetrance is likely." This is their hypothesis, not a demonstrated model. The title's "major dominant gene" is stronger than the abstract's wording.

**(b) Quotes**
- "Four sibs with varying degrees of caudal dysgenesis are described."
- "Cases 2 and 3 showed full sirenomelia, one with a complex congenital heart defect."
- "A dominant gene with reduced penetrance is likely."

## 18296642, Torban E et al., PNAS 2008 (DOI 10.1073/pnas.0712126105)

**(a) Findings**
- The authors created a Vangl1 loss-of-function mouse (Vangl1gt).
- Vangl1gt/+ and Vangl1gt/gt mice are viable and fertile.
- Vangl1gt/gt mice have subtle changes in inner hair cell polarity in the cochlea.
- Double heterozygotes Vangl1gt/+;Vangl2lp/+ have severe craniorachischisis, inner ear defects (disorganized stereociliary bundles) and an aberrant right subclavian artery.
- Vangl1gt/+ and Vangl2lp/+ single heterozygotes are healthy.
- The conclusion is that genetic interaction between Vangl1 and Vangl2 causes NTDs.
- For humans, the abstract says heterozygosity for mutant VANGL1 variants is associated with NTDs in a cohort of sporadic and familial cases. No cohort size or variant list is given.

**(b) Quotes**
- "Vangl1(gt/+);Vangl2(lp/+) double heterozygotes show profound developmental defects"
- "genetic interaction between Vangl1 and Vangl2 genes causes neural tube defects"
- "in a human cohort of sporadic and familial cases"

## 19319979, Kibar Z et al., Hum Mutat 2009 (DOI 10.1002/humu.21026)

**(a) Findings**
- The study screened VANGL1 in a large cohort of various ethnic origins. The abstract does not give the cohort size.
- Five novel missense variants were identified: p.Ser83Leu, p.Phe153Ser, p.Arg181Gln, p.Leu202Phe and p.Ala404Ser.
- The variants occur in sporadic and familial cases of spinal dysraphisms.
- All five affect evolutionarily conserved residues.
- None were found in the controls analyzed.
- Inheritance, penetrance, and carrier phenotypes are not reported in the abstract.
- The authors describe VANGL1 as a risk factor for spinal NTDs.

**(b) Quotes**
- "All five variants affect evolutionary conserved residues and are absent from all controls analyzed."
- "occurring in sporadic and familial cases of spinal dysraphisms"

## 21142127, Iliescu A et al., Biochemistry 2011 (DOI 10.1021/bi101286d)

**(a) Findings**
- The study covers the mouse loop-tail (Lp) Vangl2 alleles D255E, S464N and R259L. It also covers the ENU-induced allele Lp(m2Jus)(R259L).
- S464N and R259L mutant proteins fail to reach the plasma membrane in polarized MDCK cells. They are retained in the endoplasmic reticulum, colocalizing with calreticulin.
- Mutant half-life is about 3 h, compared with about 22 h for wild type.
- Mutant proteins are degraded in a proteasome-dependent, MG132-sensitive way.
- Co-expressing the mutants with wild type does not change wild-type localization. The authors conclude that the codominant Lp trait reflects haploinsufficiency, not a dominant-negative effect.
- The abstract mentions human VANGL1 and VANGL2 mutations but does not describe any specific human variant or patient.

**(b) Quotes**
- "The mutant variants are retained intracellularly in the endoplasmic reticulum"
- "codominant nature of the Lp trait in vivo is due to haploid insufficiency"

## 20043994, Reynolds A et al., Mech Dev 2010 (DOI 10.1016/j.mod.2009.12.002)

**(a) Findings**
- The study uses zebrafish convergent extension (CE) as a functional assay.
- Morpholino knockdown of tri, the zebrafish ortholog of Vangl2, shortens the body axis and widens somites.
- Wild-type human VANGL1 partly rescues the knockdown phenotype.
- Human variants p.Val239Ile and p.Met328Thr fail to rescue.
- Overexpressing wild-type VANGL1 severely disrupts CE. Overexpressing either variant does not.
- The authors conclude that both variants most likely act as loss-of-function alleles.
- The abstract gives no patient numbers or inheritance information.

**(b) Quotes**
- "overexpression of either p.Val239Ile or p.Met328Thr variant failed to do so"
- "co-injection of two human VANGL1 variants, p.Val239Ile and p.Met328Thr, failed to rescue this phenotype"

## 28007035, Porsch RM et al., BMC Med Genet 2016 (DOI 10.1186/s12881-016-0359-2)

**(a) Findings**
- This is a pilot study of whole-exome sequencing and copy-number analysis in four Caucasian trios with caudal regression syndrome (CRS).
- De novo variants were found in SPTBN5, MORN1 and ZNF330.
- Inherited predicted-damaging variants were found in PDZD2 (homozygous) and CLTCL1 (compound heterozygous).
- Predicted-damaging variants were also found in PTEN (heterozygous), GLTSCR2 (compound heterozygous) and VANGL1 (heterozygous).
- The abstract does not say which trio carried VANGL1, or what phenotype that individual had.
- Two copy-number deletions were found in one CRS patient: a de novo deletion at chr3q13.13 and a homozygous deletion at chr8p23.2. Both overlap previously reported CNVs.
- The authors conclude that the findings show shared genetic features across CRS patients.

**(b) Quotes**
- "exome sequencing and copy number variation (CNV) analyses implicate a number of candidate genes"
- "and in VANGL1 (heterozygous) were identified"
- "These genes had previously been linked with the CRS phenotype."

## 35274497, Pitsava G et al., Birth Defects Res 2022 (DOI 10.1002/bdr2.1987)

**(a) Findings**
- Exome sequencing was performed on 28 child-parent trios and two child-father duos with non-syndromic sacral agenesis (SA). Eight trios had maternal pregestational diabetes and 20 did not.
- Three children had heterozygous ID1 missense variants with CADD above 20. Two inherited the variant from their father and one from their mother.
- Rare missense variants were found in PDZD2 (one child) and SPTBN5 (two children).
- Recessive and X-linked analyses identified five and two missense variants respectively. Compound heterozygous variants occurred in several genes.
- Twelve de novo variants were found, each in a different gene in a different child.
- The authors describe this as the first study to report a possible association between ID1 and non-syndromic SA.
- VANGL1 is not mentioned in this abstract.

**(b) Quotes**
- "Three children had heterozygous missense variants in ID1"
- "this is the first study reporting a possible association between ID1 and non-syndromic SA"

## 22892949, De Marco P et al., J Mol Neurosci 2013 (DOI 10.1007/s12031-012-9871-9)

**(a) Findings**
- DVL2 and DVL3 were screened in 473 patients with NTDs. Rare variants were genotyped in 639 ethnically matched controls.
- Seven rare missense variants were found that are absent from all controls.
- Two DVL2 variants, p.Tyr667Cys and p.Ala53Val, were predicted to be damaging in silico.
- A 1-bp insertion, c.1801_1802insG, in exon 15 of DVL2 is predicted to truncate the protein. It was found in a patient with a complex form of caudal agenesis.
- The abstract does not give inheritance or penetrance.
- The authors conclude that rare DVL2 variants may be risk factors for NTDs.

**(b) Quotes**
- "We identified seven rare missense mutations that were absent in all controls analyzed."
- "identified in a patient with a complex form of caudal agenesis"

## 39417583, Wang M et al., Development 2024 (DOI 10.1242/dev.202829)

**(a) Findings**
- The study uses a zebrafish ptk7a knockout as a model of congenital scoliosis.
- Maternal-zygotic ptk7a mutants have severe convergence and extension defects in the notochord.
- The malformed notochord shows excess apoptosis, fewer vacuolated cells, a less stiff extracellular matrix, fewer caveolae and loosened junctions.
- The mutants develop focal kinks, abnormal mineralization, and congenital vertebral malformations (CVMs) that appear only at the anterior spine.
- Loss of vangl2 also causes excess notochord apoptosis with CVMs.
- The abstract gives no human patient numbers.

**(b) Quotes**
- "Loss of function of another PCP gene, vangl2, also revealed excessive apoptosis"
- "CVMs exclusively at the anterior spine"

## Broad query: VANGL1 AND (caudal OR sacral)

The API returned hitCount 177. I read raw JSON for the first chunk (about the first 40,000 characters, roughly ten records) and for the chunk at offset 139,841 (about 40,000 characters). The middle of the result set, roughly 100,000 characters, came back only as a model-generated summary, and so did the last 16,595 characters. Records from summaries are marked as unverified below. I did not read the remaining hits, so this list is not complete.

Verified from raw JSON:
- **PMID 34014041**, Cheng C et al., Mol Genet Genomic Med 2021 (DOI 10.1002/mgg3.1710). VANGL1 c.1151C>G (p.P384R) was found in a fetus with tethered spinal cord and sacrococcygeal lipoma. The same variant was reported in a Klippel-Feil patient. The trio was tested, and the mother had no abnormalities. This is the most directly relevant hit.
- **PMID 42559403**, Abiha UE et al., Surg Neurol Int 2026 (DOI 10.25259/sni_211_2026). A familial CRS case in a 12-year-old boy whose mother had partial sacral agenesis. The visible abstract does not mention VANGL1, so the match may come from full text.
- **PMID 37815931**, Derrick CJ et al., Hum Mol Genet 2024 (DOI 10.1093/hmg/ddad171). Rescue assays of germline VANGL2 variants in vangl2 knockout zebrafish. The title concerns VANGL2, but it appears in the VANGL1 results.
- **PMID 38291488**, Szoszkiewicz A et al., Orphanet J Rare Dis 2024. A review of 118 genes linked to vertebral malformations. VANGL1 is not visible in the abstract.
- **PMID 36958756**, Mwamanenge N et al., BMJ Case Rep 2023. A CRS case in a preterm infant whose mother did not have diabetes. VANGL1 is not visible in the abstract.

From the model summary (unverified, check directly):
- **PMID 38669183**, Feng X et al., PNAS 2024 (DOI 10.1073/pnas.2310283121). "Core planar cell polarity genes VANGL1 and VANGL2 in predisposition to congenital vertebral malformations." This looks like the most important additional hit.
- **PMID 40412385**, Dev Cell 2025 (DOI 10.1016/j.devcel.2025.04.026). Title begins "Disrupted endosomal trafficking of the Vangl-Celsr polarity complex."
- **PMID 39479418**, J Indian Assoc Pediatr Surg 2024. Genetic markers of spina bifida in an Indian cohort. Whether VANGL1 is discussed is unknown.
- **PMID 36204402**, Radiol Case Rep 2022. Caudal regression syndrome radiology with a review of 83 cases.

I did not fetch the NEJM 2010 comment (PMID 20558380), which the 17409324 record lists.

URLs read:
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A17409324&resultType=core&format=json
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A2225526&resultType=core&format=json
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A18296642&resultType=core&format=json
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A19319979&resultType=core&format=json
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A21142127&resultType=core&format=json
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A20043994&resultType=core&format=json
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A28007035&resultType=core&format=json
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A35274497&resultType=core&format=json
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A22892949&resultType=core&format=json
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A39417583&resultType=core&format=json
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=VANGL1%20AND%20%28caudal%20OR%20sacral%29&resultType=core&format=json&pageSize=25 (read at offsets 0 and 139841)

I'm getting the last two missing pieces: the family details from the full 2007 NEJM paper, and epidemiology data on caudal regression. After that I'll write the report.

# Familial Caudal Dysgenesis (MONDO:0010831), caused by VANGL1: research report

**How I scoped this report.** The target is the disease with MONDO:0010831 (familial caudal dysgenesis) and OMIM:600145, linked to the causal gene **VANGL1** ([HGNC:15512](https://rest.genenames.org/fetch/symbol/VANGL1), 1p13.1). The records attached to these identifiers actually describe two different clinical entities, and that matters for curation:

1. **The OMIM:600145 / UniProt entity.** Its title is "Sacral defect with anterior meningocele" (SDAM). UniProt links the VANGL1 variant p.Val239Ile to it, citing Kibar et al. 2007 (PMID 17409324).
2. **The MONDO / Orphanet / GARD entity.** Its definition, the synonym "Rudd-Klimek syndrome", and the sirenomelia-to-single-umbilical-artery spectrum come from a family reported by Rudd & Klimek in 1990 (PMID 2225526). I found no evidence that this family was ever tested for VANGL1.

This report follows the identifiers given and flags clearly which facts apply to which entity.

**Access limits.** In this session OMIM, Orphanet, ClinVar, PubMed web pages and the full NEJM article all blocked automated access. Bibliographic data and abstracts come from the Europe PMC REST API. Gene and protein data come from HGNC and UniProt REST. Disease cross-references come from Monarch, MedGen, GARD and Pharos. Ontology IDs come from EBI OLS4. Abstract quotes are kept short (≤120 characters) because of tool limits.

---

## 1. Disease information

**Overview.** MedGen and GARD both carry the MONDO definition, which describes familial caudal dysgenesis as *"a rare, genetic, developmental defect during embryogenesis disorder"*. It involves varying degrees of caudal dysgenesis in several members of one family, ranging from a single umbilical artery or imperforate anus to full sirenomelia. The spectrum includes lumbosacral agenesis, anal atresia or ectopia, genitourinary anomalies, VATER/VACTERL features and facial dysmorphism ([MedGen 418973](https://www.ncbi.nlm.nih.gov/medgen/418973); [GARD 215](https://rarediseases.info.nih.gov/assets/singles/215.json)).

UniProt and Pharos describe the OMIM:600145 entity (SDAM) differently: *"Form of caudal dysgenesis. It is present at birth and becomes symptomatic later in life, usually because of obstructive labor in females, chronic constipation, or meningitis. Inheritance is autosomal dominant."* ([UniProt Q8TAA9](https://rest.uniprot.org/uniprotkb/Q8TAA9.json); [Pharos](https://pharos.nih.gov/diseases/familial%20caudal%20dysgenesis)).

**Identifiers**

| System | ID | Source |
|---|---|---|
| MONDO | MONDO:0010831 (familial caudal dysgenesis) | OLS4; Monarch |
| OMIM | 600145. Title per UniProt/Pharos: "Sacral defect with anterior meningocele" (SDAM) | UniProt DI-02277 |
| Orphanet | ORPHA:1768 | GARD, MedGen |
| GARD | 0000215 | GARD |
| MedGen / UMLS | 418973 / C2931053 | MedGen |
| NCIt | C99054 | GARD, Pharos |
| SNOMED CT | 722493007 | MedGen |
| ICD-10, MeSH | None assigned (listed as null in GARD) | GARD |

- **Related, distinct entity.** MONDO:0017607 (caudal regression sequence) is the sporadic and largely non-genetic form and should not be merged with this one. MONDO:0018075 (neural tube defect) and MONDO:0008449 (spina bifida) are also relevant (OLS4).
- **Synonyms.** Rudd-Klimek syndrome; caudal regression; SDAM (a related synonym); caudal dysgenesis, familial type (Monarch, GARD).
- **Data provenance.** All information is aggregated at the disease level (OMIM, Orphanet, MONDO, HPO annotations) or comes from published case and family reports. No EHR or registry cohorts exist.

## 2. Etiology

**Causal factors**

- **Genetic: VANGL1 heterozygous missense, autosomal dominant.** Kibar et al. 2007 found three VANGL1 mutations: *"familial types (V239I and R274Q) and a sporadic type (M328T) of the disease"*, *"including a spontaneous mutation (V239I) appearing in a familial setting"*. They conclude: *"These findings implicate VANGL1 as a risk factor in human neural-tube defects."* (PMID 17409324, N Engl J Med 2007;356:1432–7). UniProt assigns V239I (VAR_035209) to SDAM/600145, and R274Q and M328T to NTD (MIM 182940).
- **The original Rudd-Klimek family.** *"Four sibs with varying degrees of caudal dysgenesis are described."* Two of them had full sirenomelia. A paternal half-sib had imperforate anus, rectovaginal fistula and genitourinary anomalies. The authors concluded: *"A dominant gene with reduced penetrance is likely."* (PMID 2225526, Clin Genet 1990;38:170–5). No molecular diagnosis was retrieved for this family.

**Genetic risk factors (spectrum overlap)**

- Other VANGL1 variants seen in spinal dysraphism: p.Ser83Leu, p.Phe153Ser, p.Arg181Gln, p.Leu202Phe and p.Ala404Ser, *"occurring in sporadic and familial cases of spinal dysraphisms"* (PMID 19319979).
- A VANGL1 c.1151C>G (p.Pro384Arg) variant was found in a fetus with tethered cord and sacrococcygeal lipoma. It was inherited from an unaffected mother (PMID 34014041).
- **VANGL2:** p.Arg482His in a girl with caudal agenesis and tethered cord. Overall, VANGL2 variants were found in about 2.5% of closed spinal NTDs (PMID 20738329).
- **DVL2:** a truncating c.1801_1802insG *"identified in a patient with a complex form of caudal agenesis"* (PMID 22892949).
- **Sacral agenesis / caudal regression syndrome exome studies.**
  - A heterozygous VANGL1 variant was among the candidates found in 4 caudal regression trios (PMID 28007035).
  - ID1 missense variants were found in 3 of 30 non-syndromic sacral agenesis families (PMID 35274497).
- **Congenital vertebral malformations:** rare damaging VANGL1/VANGL2 variants, supported by a Vangl1 p.R258H knock-in mouse (PMID 38669183).

**Environmental risk factors** (shown for the general caudal regression phenotype, not for VANGL1-positive families):

- Maternal pregestational diabetes. Prevalence of caudal regression in infants of diabetic mothers is cited as *"1 in 350 live births"* (Kylat & Bader 2020, PMID 33158301). It is described as *"an important risk factor"* (PMID 38750326).
- A familial case report notes: *"Most cases are sporadic and associated with maternal diabetes"* (PMID 42559403).

**Protective factors.** No specific data were found. Folic acid (CHEBI:27470 (folic acid)) is protective for NTDs generally, but I retrieved no evidence on caudal dysgenesis specifically.

**Gene–environment interaction.** In Vangl1 p.R258H knock-in mice, vertebral malformations appeared *"in a Vangl gene dose- and environment-dependent manner"* (PMID 38669183, mouse). No human gene–environment data exist for this entity.

## 3. Phenotypes

HPO annotations come from OMIM:600145 via GARD and Monarch. In the source records, the first seven terms below are tagged "Occasional (5–29%)". Monarch cites several of them as observed in "1 of 4 cases" in PMID 17409324. Onset is congenital (HP:0003577 (Congenital onset)), and GARD lists age of onset as neonatal or infancy. The anomaly itself is static, but symptoms often appear later in life.

| Phenotype | HPO | Frequency / notes |
|---|---|---|
| Tethered cord | HP:0002144 (Tethered cord) | Occasional; 1 of 4 (PMID 17409324 via Monarch) |
| Myelomeningocele | HP:0002475 (Myelomeningocele) | Occasional; 1 of 4 |
| Myeloschisis | HP:0030708 (Myeloschisis) | Occasional |
| Dermal sinus tract | HP:0020223 (Dermal sinus tract) | Occasional |
| Hydrocephalus | HP:0000238 (Hydrocephalus) | Occasional |
| Hydromyelia | HP:0100565 (Hydromyelia) | Occasional |
| Bilateral clubfoot | HP:0001776 (Bilateral talipes equinovarus) | Occasional |
| Sacral agenesis | HP:0010305 (Absence of the sacrum) | Core feature; frequency not given |
| Hemisacrum | HP:0009790 (Hemisacrum) | — |
| Anterior sacral meningocele | HP:0007293 (Anterior sacral meningocele) | Defining feature of SDAM |
| Meningocele | HP:0002435 (Meningocele) | — |
| Sacral lipoma | HP:0012033 (Sacral lipoma) | — |
| Dermoid cyst | HP:0025247 (Dermoid cyst) | — |
| Neurogenic bladder | HP:0000011 (Neurogenic bladder) | Later-life symptom |
| Urinary retention | HP:0000016 (Urinary retention) | — |
| Constipation | HP:0002019 (Constipation) | Chronic; presenting symptom (UniProt) |
| Meningitis | HP:0001287 (Meningitis) | Complication of meningocele/sinus (UniProt) |
| Rectal abscess | HP:0005224 (Rectal abscess) | — |
| Back pain; headache | HP:0003418 (Back pain); HP:0002315 (Headache) | — |
| Rudd-Klimek spectrum | HP:0010497 (Sirenomelia); HP:0001195 (Single umbilical artery); HP:0002023 (Anal atresia) | PMID 2225526 (1 family) |

- **Quality of life.** No EQ-5D, SF-36 or other quality-of-life data exist for this entity. The main burden is expected to come from bladder and bowel dysfunction, infections and obstetric complications, but this is an inference.

## 4. Genetic and molecular information

**VANGL1 gene and protein**

- **Gene:** HGNC:15512 (VANGL1). Entrez 81839; OMIM 610132; Ensembl ENSG00000173218; location 1p13.1.
- **Protein:** UniProt Q8TAA9, 524 amino acids. It has four helical transmembrane segments (residues 118–138, 152–172, 183–203 and 223–243). The N-terminus (1–117) and C-terminal tail (244–524) are cytoplasmic.
- **Interactions:** it forms a heterodimer with VANGL2, and its C-terminal region binds DVL1, DVL2 and DVL3 (UniProt).
- **Paralog:** HGNC:15511 (VANGL2), at 1q23.2.

**Variants**

| Variant | Annotation (UniProt) | Functional data |
|---|---|---|
| p.Val239Ile (VAR_035209) | SDAM/600145; familial; arose spontaneously | Abolishes DVL1/2/3 binding (PMID 17409324). Fails to rescue a zebrafish convergent-extension defect, so it behaves as a likely loss-of-function allele (PMID 20043994) |
| p.Arg274Gln (VAR_035210) | NTD; familial per the abstract | DVL binding preserved |
| p.Met328Thr (VAR_035211) | NTD; sporadic | DVL binding preserved; fails to rescue in zebrafish (PMID 20043994) |
| p.Ser83Leu, p.Phe153Ser, p.Arg181Gln, p.Leu202Phe, p.Ala404Ser | NTD, uncertain significance | Conserved residues; absent from controls (PMID 19319979) |
| c.1151C>G p.Pro384Arg | Tethered cord / lipoma; also Klippel-Feil | Unaffected carrier mother (PMID 34014041) |

- **Variant class and origin:** all are germline missense variants. The proposed mechanism is loss of function or haploinsufficiency. Reynolds et al.: *"overexpression of either p.Val239Ile or p.Met328Thr variant failed to do so"* (PMID 20043994).
- **ACMG classification and allele frequencies:** ClinVar and gnomAD could not be accessed, so ACMG classes and population allele frequencies were not retrieved. UniProt lists the 2009 variants as "uncertain significance".
- **Modifiers:** the main candidate is VANGL2, by analogy with the mouse digenic interaction (PMID 18296642). Not shown in humans.
- **Epigenetics:** no data.
- **Chromosomal abnormalities:** none specific to this entity. CNVs at 3q13.13 (de novo) and 8p23.2 have been reported in caudal regression syndrome (PMID 28007035).

## 5. Environmental information

- No toxin, occupational or infectious causes are known.
- Maternal diabetes is the main non-genetic association for the caudal regression phenotype (PMIDs 33158301, 38750326). Its relevance to VANGL1-positive families is unknown.
- Relevant chemicals: CHEBI:17234 (glucose), in the context of maternal hyperglycemia. Retinoic acid metabolism is highlighted as a pathway of interest in a genetics review (PMID 32200015).

## 6. Mechanism and pathophysiology

**Causal chain** (inferred steps are marked as such)

1. A heterozygous germline missense variant in VANGL1 (e.g., p.Val239Ile) leads to a defective VANGL1 protein. Evidence: human genetics (PMID 17409324).
2. The defective protein cannot bind Dishevelled (DVL1–3), which disrupts the core planar cell polarity (PCP) complex. Evidence: in vitro (PMID 17409324). In the mouse, both Vangl1 and Vangl2 bind Dvl through their C-terminal half (PMID 15456783).
   - **Branch, a mechanism shown in mouse for Vangl2:** other Vangl missense alleles are instead retained in the endoplasmic reticulum and degraded by the proteasome (half-life about 3 h versus about 22 h for wild type). This produces haploinsufficiency rather than a dominant-negative effect (PMID 21142127).
3. Reduced PCP signaling, GO:0060071 (Wnt signaling pathway, planar cell polarity pathway), impairs GO:0060026 (convergent extension). Evidence: zebrafish, where the variants fail to rescue (PMID 20043994).
4. Impaired convergent extension in caudal axial tissues leads to faulty GO:0001843 (neural tube closure) and malformed caudal vertebrae. This step is inferred for the sacral region. It is supported by mouse Vangl1/2 vertebral anomalies (PMID 38669183) and by zebrafish notochord/vertebral defects after vangl2 loss (PMID 39417583).
5. The result is congenital lumbosacral and neural anomalies: sacral agenesis or hemisacrum, anterior sacral meningocele, lipoma, dermal sinus, tethered cord, and myelomeningocele.
6. These anomalies cause downstream clinical problems: neurogenic bladder and bowel (constipation, urinary retention), meningitis through a sinus tract or meningocele, and obstructed labor from a presacral mass. This step is inferred from the UniProt and OMIM descriptions.

Incomplete penetrance (PMID 2225526; unaffected carriers in PMIDs 34014041 and 20738329) suggests that a second genetic or environmental hit is needed. Mouse evidence: Vangl1/Vangl2 double heterozygotes, but not single heterozygotes, develop craniorachischisis (PMID 18296642).

**Other mechanism categories**

- **GO terms:** GO:0001736 (establishment of planar polarity); GO:0009948 (anterior/posterior axis specification); GO:0001756 (somitogenesis); GO:0005886 (plasma membrane) as the location of VANGL1. I did not find a GO term for Dishevelled binding in OLS4.
- **Cell types:** CL:0000710 (neurecto-epithelial cell), chosen as the closest match for neuroepithelium; CL:0000221 (ectodermal cell); CL:0000222 (mesodermal cell).
- **Not reported:** metabolic, immune, omics, single-cell or CRISPR-screen findings for this disease.

## 7. Anatomical structures

- **Primary:** UBERON:0003690 (fused sacrum), UBERON:0001350 (coccyx), UBERON:0002414 (lumbar vertebra), UBERON:0002240 (spinal cord), UBERON:0010743 (meningeal cluster) for the meninges, UBERON:0001049 (neural tube) during embryogenesis, and UBERON:0002328 (notochord) in models.
- **Secondary:** UBERON:0001255 (urinary bladder) and UBERON:0000159 (anal canal).
- **Body systems:** skeletal, nervous, genitourinary and gastrointestinal.
- **Subcellular:** GO:0005886 (plasma membrane). Some mutant Vangl proteins are mislocalized to the endoplasmic reticulum (PMID 21142127).
- **Laterality:** midline. Defects can be asymmetric, as in hemisacrum (HP:0009790).

## 8. Temporal development

- **Onset:** congenital. The critical window is embryonic, during caudal neurulation and axial elongation. The exact timing in humans was not retrieved.
- **Course:** the malformation is static and lifelong. Symptoms may first appear in childhood or adulthood (UniProt). There are no remissions. No natural history studies exist.

## 9. Inheritance and population

- **Inheritance:** autosomal dominant, HP:0000006 (Autosomal dominant inheritance) (Monarch, citing PMID 17409324; GARD).
- **Penetrance:** reduced, HP:0003829 (Typified by incomplete penetrance) (PMID 2225526). Expressivity is variable, HP:0003828 (Variable expressivity). A 2026 report describes a boy with complex dysraphism whose mother had only partial sacral agenesis, *"suggesting familial CRS with variable expressivity"* (PMID 42559403).
- **De novo variants:** V239I arose as a "spontaneous" mutation within a family (PMID 17409324).
- **Not reported:** anticipation, founder effects, consanguinity, carrier frequency.
- **Epidemiology:** GARD gives a world estimate of "1 to 8,000" individuals and about 1,000 in the USA. Caudal regression overall affects *"1-3 newborn infants per 100,000 live births"* (PMID 33158301), or 1–2 per 100,000 (PMID 38786298). The familial VANGL1 form is a very small fraction of this; there are no data to quantify it. No sex-ratio or geographic data were found.

## 10. Diagnostics

- **Imaging:** spinal MRI, NCIT:C16809 (Magnetic Resonance Imaging), and prenatal or postnatal ultrasound, NCIT:C17230 (Ultrasound Imaging). Fetal MRI and early postnatal MRI are recommended for caudal regression syndrome. Classification uses the Renshaw system (*"based on the degree of vertebral column agenesis"*) and the Pang system (conus position) (PMID 38750326).
- **Genetic testing:** single-gene VANGL1 testing, or exome sequencing, NCIT:C101295 (Whole Exome Sequencing), including PCP genes (VANGL1, VANGL2, DVL2). Exome trios have been used in caudal regression and sacral agenesis (PMIDs 28007035, 35274497). Interpretation is limited by incomplete penetrance and uncertain-significance variants. No dedicated GTR panel was verified.
- **Biomarkers and lab tests:** none.
- **Differential diagnosis:**
  - Currarino syndrome: the triad of *"sacral anomaly, anorectal malformation, and a presacral mass"* (PMID 42864507), associated with MNX1 (PMID 42230008) and autosomal dominant (PMID 35755101).
  - Sporadic caudal regression syndrome, often diabetes-associated.
  - VACTERL association.
  - Isolated NTDs.
  - Sirenomelia (European prevalence about 1 per 100,000; PMID 42089392).
- **Screening:** no newborn or carrier screening. Imaging of at-risk relatives can be considered, given the variable expressivity (PMID 42559403).

## 11. Outcome and prognosis

- **Survival:** no survival data specific to this entity. Survival depends on severity: full sirenomelia in the Rudd-Klimek family is generally lethal, whereas SDAM-type cases survive into adulthood (UniProt).
- **Complications:** meningitis, neurogenic bladder, chronic constipation, obstructed labor, and recurrent infection of a sinus tract or dermoid (PMID 42559403). Orthopedic issues in caudal regression syndrome include spinal deformity, spinopelvic instability and lower-limb deformity (PMID 36980147).
- **Quality of life and prognostic biomarkers:** no data.

## 12. Treatment

No disease-specific drug, gene, RNA or cell therapies exist, and no clinical trials were identified. Care is multidisciplinary (PMIDs 38750326, 36980147):

- **Neurosurgery,** NCIT:C15656 (Neurosurgical Procedure): detethering, resection of lipoma, dermoid or sinus, and repair of meningocele. Example: an L4–S1 laminectomy with detethering under intraoperative neuromonitoring (PMID 42559403).
- **Urological management** of neurogenic bladder. I found no NCIT term for clean intermittent catheterization.
- **Bowel management,** and orthopedic surgery for spinopelvic and limb deformity (PMID 36980147).
- **Rehabilitation:** NCIT:C15302 (Physical Therapy).
- **Genetic counseling:** NCIT:C15240 (Genetic Counseling).
- **Pharmacogenomics:** not applicable.

## 13. Prevention

- **Primary prevention:** for diabetes-associated caudal regression, preconception glycemic control is the logical intervention. Its effect specifically in VANGL1 families is unproven. Folic acid, NCIT:C510 (Folic Acid), is general NTD prevention, but no data exist for this entity.
- **Secondary prevention:** prenatal ultrasound and fetal MRI in at-risk pregnancies (PMID 38750326). Prenatal or preimplantation testing is possible once a familial variant is known. Counseling has to address reduced penetrance; unaffected carrier parents have been documented (PMIDs 34014041, 20738329).
- **Tertiary prevention:** early detethering, and surveillance of bladder and bowel function.
- **Not applicable:** vaccines and public-health measures.

## 14. Other species

- **Taxa:** NCBITaxon:9606 (Homo sapiens), NCBITaxon:10090 (Mus musculus), NCBITaxon:7955 (Danio rerio), NCBITaxon:7227 (Drosophila melanogaster).
- **Conservation:** VANGL1 is a vertebrate homolog of Drosophila Strabismus/Van Gogh (PMID 11431695). PCP function is conserved from fly to mammals.
- **Veterinary:** I did not search OMIA, and found no naturally occurring animal disease. Not zoonotic.

## 15. Model organisms

| Model | Phenotype | Notes and limitations |
|---|---|---|
| Mouse Vangl1 gene-trap (Vangl1^gt) | gt/+ and gt/gt mice are viable and fertile; subtle polarity defects in cochlear hair cells | Single-gene loss does not reproduce caudal dysgenesis (PMID 18296642) |
| Mouse Vangl1^gt/+;Vangl2^Lp/+ | *"profound developmental defects"*: craniorachischisis, inner ear defects, aberrant right subclavian artery | Shows digenic interaction; the phenotype is more severe than in humans (PMID 18296642) |
| Mouse Vangl2 Looptail (Lp) | Craniorachischisis; alleles fail to bind Dvl and are retained in the endoplasmic reticulum | PMIDs 11431695, 15456783, 21142127 |
| Mouse Vangl1 p.R258H knock-in | Vertebral malformations, dependent on gene dose and environment | Most relevant to axial skeleton defects (PMID 38669183) |
| Zebrafish tri (vangl2) morphant with human VANGL1 rescue | Short axis, broad somites; V239I and M328T fail to rescue | Functional assay for variants (PMID 20043994) |
| Zebrafish ptk7a and vangl2 mutants | Notochord apoptosis, congenital vertebral malformations | PMID 39417583 |

- **Resources:** MGI (Vangl1, Vangl2), ZFIN.
- **Gaps:** no model specifically reproduces anterior sacral meningocele or sacral agenesis. The SDAM genotype–phenotype link rests on one family (PMID 17409324) and on mouse data that are only by analogy.

---

## Key evidence gaps

- I could not obtain the per-family phenotypes in Kibar 2007. In particular, I could not confirm which family had SDAM; only the UniProt and Monarch annotations indicate this.
- I could not retrieve OMIM clinical-synopsis text, Orphanet prevalence and ICD codes, or ClinVar and gnomAD data.
- I found no published evidence linking the Rudd-Klimek sirenomelia family to VANGL1. The current MONDO/GARD merging of these entities should be reviewed by a curator.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 47 |
| Resolved | 46 |
| Unresolved (possible confabulation) | 1 |
| Unverifiable | 0 |
| References weighed for topical relevance | 46 |
| On topic | 21 |
| Off topic | 0 |

### Unresolved references

These identifiers did not resolve to a record and may be fabricated. A lookup that failed for transport reasons is indistinguishable from one that failed because the record does not exist, so spot-check before acting on them:

- `DOI:10.1016/j.mod.2009.12.002` (1 mention) - Identifier did not resolve to a record

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 67 |
| Resolved | 63 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 2 |
| Not in the configured ontologies | 2 |
| Terms whose name was checked | 58 |
| Terms named correctly | 58 |
| Terms named as a **different** term | 0 |

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `OMIM:600145` (4 mentions)
- `ORPHA:1768` (1 mention), reported as "Orphanet"

63 of 67 terms resolved to a current term; the rest could not be looked up either way.