---
provider: claude_code
model: claude-haiku-5-5, claude-opus-4-8
cached: false
start_time: '2026-12-24T00:18:28.976572'
end_time: '2026-12-24T00:26:58.482060'
duration_seconds: 509.51
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Combined Oxidative Phosphorylation Deficiency 40
  mondo_id: MONDO:0030006
  category: Mendelian
  causal_genes: QRSL1
  omim_id: OMIM:618835
  synonyms: COXPD40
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
  web_search_requests: 6
  num_turns: 22
  total_cost_usd: 1.71877639
  session_id: 92026d75-bb63-4d48-9d1c-2dca8934273f
  stop_reason: end_turn
  permission_denials: 3
  denied_tools:
  - Bash
  tool_calls: 77
  retrieval_calls: 74
  assistant_text_blocks: 9
citation_count: 0
reference_validation:
  total_references: 6
  verified: 6
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  relevance_assessed: 6
  on_topic: 5
  validator_version: 0.8.0
term_validation:
  total_terms: 42
  verified: 34
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 32
  labels_matching: 32
  not_configured: 7
  not_configured_terms:
  - DOID:0112117
  - MGI:1923813
  - MGI:6306906
  - MP:0011100
  - MP:0010024
  - MP:0002896
  - MP:0010124
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Combined Oxidative Phosphorylation Deficiency 40
- **MONDO ID:** MONDO:0030006 (if available)
- **Causal gene(s):** QRSL1
- **OMIM:** OMIM:618835
- **Synonyms:** COXPD40
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Combined Oxidative Phosphorylation Deficiency 40** covering all of the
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

I'll research Combined Oxidative Phosphorylation Deficiency 40 (COXPD40, QRSL1 gene). Let me start by retrieving sources.

Let me retrieve the primary literature and key database entries.

The Nature Communications paper (Friederich et al.) is the key primary source. Let me retrieve it via alternative routes.

Let me try NCBI E-utilities via curl, which usually works through the proxy.

eutils works via WebFetch. I had the wrong PMID for Friederich. Let me find the correct one and fetch it.

I have strong primary-source detail. Let me retrieve the verbatim abstract and look up ontology identifiers rather than recall them.

Let me gather a few remaining items: HGNC ID, population/variant frequency, Orphanet data, and model-organism information.

Let me get the HGNC ID and the mouse knockout phenotype details.

I now have sufficient primary-source material. Writing the comprehensive report.

---

# Combined Oxidative Phosphorylation Deficiency 40 (COXPD40) — Disease Characteristics Research Report

**Interpretation note:** This report covers the disease defined by `MONDO:0030006 (combined oxidative phosphorylation deficiency 40)` / OMIM 618835, caused by biallelic pathogenic variants in **QRSL1** (`HGNC:21020`, NCBI Gene 55278, gene OMIM 617209, Ensembl ENSG00000130348, cytoband 6q21). QRSL1 encodes **GatA**, the glutaminase subunit of the mitochondrial glutamyl-tRNA^Gln amidotransferase (GatCAB) complex. Although the serial name "deficiency 40" is uninformative about the gene, all identifiers above converge on QRSL1, and this report is scoped to QRSL1 accordingly. Closely related, clinically overlapping disorders are caused by the two other GatCAB subunits — GATB (GatB) and GATC (GatC) — and are discussed where the primary literature treats them together, but they are distinct OMIM/MONDO entities.

**Evidence base and important caveat:** COXPD40 is an ultra-rare disorder. The entire reproducible human evidence base is essentially two 2018 reports: **Friederich et al., Nature Communications 2018;9:4065 (PMID 30283131; PMCID PMC6170436; DOI 10.1038/s41467-018-06250-w)**, which described nine patients from five families across all three GatCAB genes (only three of these patients — plus one from Kamps — carry QRSL1 variants), and **Kamps et al., European Journal of Human Genetics 2018;26(4):537–551 (PMID 29440775; PMCID PMC5891491; DOI 10.1038/s41431-017-0058-2)**, which reported one consanguineous QRSL1 family. Consequently, for many template sections (quality-of-life instruments, formal epidemiology, treatment trials, screening programs, veterinary natural disease) **no disease-specific data exist**, and I state that explicitly rather than filling from memory. Clinical details below derive from these small case series and should be read as aggregate descriptions, not individualized predictions.

Primary retrieval sources used: NCBI MedGen C5394232, NCBI Gene (E-utilities), EBI OLS4 (ontology IDs), EBI Europe PMC (full text), IMPC/EBI Solr (mouse), and the two PMIDs above.

---

## 1. Disease Information

**Overview.** COXPD40 is an autosomal recessive mitochondrial disorder of oxidative phosphorylation caused by a defect in the indirect aminoacylation of mitochondrial tRNA^Gln. Per the OMIM-sourced MedGen definition, it is an "autosomal recessive mitochondrial disorder with onset in utero or soon after birth," with affected individuals showing **severe hypertrophic cardiomyopathy, poor growth, and sensorineural hearing loss**, together with laboratory evidence of mitochondrial dysfunction such as lactic acidosis; patient tissues/cells show variably decreased activities of respiratory complexes I, III, IV, and V (MedGen C5394232, citing OMIM 618835 / Friederich et al. 2018, PMID 30283131). OMIM/MedGen state the disorder is lethal, with **"no reported patients surviving past infancy."**

**Key identifiers (all retrieved this session):**
- MONDO: `MONDO:0030006 (combined oxidative phosphorylation deficiency 40)` (MedGen cross-ref to Monarch)
- OMIM phenotype: 618835 (COMBINED OXIDATIVE PHOSPHORYLATION DEFICIENCY 40; COXPD40)
- Orphanet: ORPHA570491 (MedGen)
- UMLS CUI: C5394232; MedGen UID 1714731
- SNOMED CT: 1197430005 ("QRSL1-related combined oxidative phosphorylation defect")
- Disease Ontology: DOID:0112117 (from disease-ontology.org search result; not independently re-fetched in full)
- GARD: 18006
- ICD-10 / ICD-11 / MeSH: **No disease-specific code was retrievable.** COXPD40 maps under broader mitochondrial/metabolic categories (e.g., ICD-10 E88.4-type mitochondrial metabolism disorders), but no specific crosswalk was confirmed this session — treat as not available.

**Synonyms / alternative names:** COXPD40; QRSL1-related combined oxidative phosphorylation defect; QRSL1-related COXPD; "Glutaminyl-transfer ribonucleic acid amidotransferase subunit-related combined oxidative phosphorylation defect" (SNOMED label) (MedGen C5394232; globalgenes.org disorder page).

**Data provenance:** Information is derived from **aggregated disease-level resources** (OMIM, MedGen, Orphanet) that in turn summarize **individual-patient case reports** (Friederich 2018, Kamps 2018). It is not derived from large EHR cohorts.

---

## 2. Etiology

**Primary cause (genetic, monogenic, Mendelian).** COXPD40 is caused by biallelic (homozygous or compound heterozygous) loss-of-function/hypomorphic variants in **QRSL1** on chromosome 6q21 (OMIM 618835; Disease Ontology DOID:0112117 definition "homozygous or compound heterozygous QRSL1 mutations on chromosome 6q21"). QRSL1 encodes GatA of the GatCAB complex, required for charging mitochondrial tRNA^Gln (Friederich et al. 2018, PMID 30283131). There is no environmental or infectious cause; the disorder is purely genetic.

**Genetic risk factors.** The disease-defining risk is inheritance of two pathogenic QRSL1 alleles. No susceptibility loci, modifier genes, or GWAS associations have been reported (this is a monogenic, not multifactorial, disease). Genomics England PanelApp rates QRSL1 "Green" (high evidence) with biallelic inheritance on mitochondrial-disorder and metabolic panels.

**Environmental / lifestyle / protective factors.** **None identified.** Because the disorder presents prenatally or in early infancy and is monogenic, classical environmental risk/protective factors (toxins, smoking, diet, occupation) are not applicable. No protective alleles or modifier alleles have been described.

**Gene–environment interaction.** A notable **metabolic modulation** is documented at the cellular level rather than the epidemiologic level: in patient fibroblasts, the aminoacylation/translation defect is **glutamine-dependent** — deficient in low/absent glutamine and restored in high glutamine (Friederich et al. 2018, PMID 30283131, abstract). This is a cell-culture observation about substrate (glutamine, `CHEBI:18050 (L-glutamine)`) availability, not an established clinical gene–environment interaction, but it is mechanistically important (see §6, §12).

---

## 3. Phenotypes

Phenotype frequencies below are drawn from the combined GatCAB cohort (Friederich 2018, 9 patients across QRSL1/GATB/GATC) and the QRSL1-specific patients; given n is very small, I give qualitative frequencies and the HPO curations from MedGen. HPO IDs were looked up via OLS4 this session.

| Phenotype | HPO term (looked up) | Type | Notes / frequency (small-n) |
|---|---|---|---|
| Hypertrophic cardiomyopathy | `HP:0001639 (Hypertrophic cardiomyopathy)` | Clinical sign / imaging | Core feature; present across patients; often severe, "thick-walled" hearts (Kamps 2018, PMID 29440775). Postmortem hearts showed massive mitochondrial proliferation (Friederich 2018) |
| Lactic acidosis | `HP:0003128 (Lactic acidosis)` | Lab abnormality | Core feature; "fatal lactic acidosis" (Friederich 2018) |
| Fetal growth restriction / IUGR | `HP:0001511 (Fetal growth restriction)` | Physical manifestation | Prenatal-onset cases |
| Nonimmune hydrops fetalis | `HP:0001790 (Nonimmune hydrops fetalis)` | Clinical sign | Prenatal-onset patients (e.g., GATB family 1, QRSL1 P3A), pericardial effusion |
| Pericardial effusion | `HP:0001698 (Pericardial effusion)` | Imaging sign | Part of hydropic presentation |
| Premature birth | `HP:0001622 (Premature birth)` | Birth abnormality | Prenatal-onset cases (30–34 wk) |
| Sensorineural hearing impairment | `HP:0000407 (Sensorineural hearing impairment)` | Clinical sign | Named in OMIM summary; recorded for QRSL1 patient P2A (Friederich 2018) |
| Decreased liver function / hepatic dysfunction | `HP:0001410 (Decreased liver function)` ("Liver dysfunction" synonym) | Lab/clinical | Several patients incl. QRSL1 P2A |
| Anemia | `HP:0001903 (Anemia)` | Lab abnormality | Frequent; ranged mild to severe prenatal anemia requiring intrauterine transfusion; **no ringed sideroblasts** on marrow (Friederich 2018) |
| Hypoglycemia | `HP:0001943 (Hypoglycemia)` | Lab abnormality | QRSL1 P2A and others |
| Elevated circulating creatine kinase | `HP:0003236 (Elevated circulating creatine kinase activity)` | Lab abnormality | Mildly elevated; QRSL1 P3A |
| Decreased circulating cortisol | `HP:0008163 (Decreased circulating cortisol level)` | Lab abnormality | Adrenal insufficiency; QRSL1 P3A (low cortisol) |
| Decreased activity of mitochondrial complex I | `HP:0011923 (Decreased activity of mitochondrial complex I)` | Lab abnormality | Biochemical hallmark |
| Decreased activity of mitochondrial complex IV | `HP:0008347 (Decreased activity of mitochondrial complex IV)` | Lab abnormality | Biochemical hallmark |
| (Encephalopathy / deep gray-matter MRI changes, global developmental delay) | `HP:0001263 (Global developmental delay)` | Neuro | Reported as brain/deep gray-matter abnormalities in the broader QRSL1-COXPD literature and Kamps 2018 (heart+brain phenotype); developmental delay noted in survivors |

**Onset:** prenatal (in utero, as early as 13 weeks' gestation in QRSL1 P3A) or early infancy (2–5 months) (Friederich 2018). **Severity:** severe/lethal. **Progression:** rapidly progressive to death. **Frequency among affected:** cardiomyopathy and lactic acidosis essentially universal; anemia in 7/7 assessable; hepatic and adrenal involvement in a subset.

**Quality-of-life impact:** No formal QoL instrument data (EQ-5D, SF-36, PROMIS) exist for this uniformly early-lethal disorder — **not available/not applicable**.

---

## 4. Genetic / Molecular Information

**Causal gene:** QRSL1 (`HGNC:21020`; NCBI Gene 55278; Ensembl ENSG00000130348; 6q21; gene OMIM 617209). Official name: "glutaminyl-tRNA amidotransferase subunit QRSL1"; aliases GatA, hGatA, COXPD40 (NCBI Gene). The protein is the amidotransferase (glutaminase) subunit GatA of the mitochondrial GatCAB complex.

**Reported pathogenic QRSL1 variants (retrieved verbatim from Friederich 2018 Table and Kamps 2018; transcript NM_018292):**

| Family / patient | QRSL1 genotype | Variant type | Consequence |
|---|---|---|---|
| Friederich Family 2 (P2A), compound het | **c.555C>A, p.(Tyr185*)** (paternal); **c.398G>T, p.(Gly133Val)** (maternal, previously described) | nonsense + missense | LoF (null) + hypomorphic missense |
| Friederich Family 3 (P3A), compound het | **c.[587C>A;590G>A;596C>A], p.[Thr196Asn;Arg197Lys;Pro199His]** (paternal); **c.[1279G>T;1280C>T], p.(Ala427Leu)** (maternal; reported in ClinVar as c.1279_1280delinsTT) | complex multi-nucleotide missense | missense/hypomorphic |
| Kamps Family (consanguineous), homozygous | **c.850-3A>G** (intronic, splice-disrupting) | splice-site | aberrant splicing; segregated with disease; pathogenicity confirmed by complementation (PMID 29440775) |

For context, the clinically identical GatCAB-paralog disorders in Friederich 2018: **GATB** c.580_581del p.(Ser194Trpfs*15) + c.408T>G p.(Phe136Leu); **GATC** homozygous c.233T>G p.(Met78Arg).

**Variant classification:** ClinVar/ClinVar Miner lists ~12 variants evaluated for COXPD40, of which ~5 are classified pathogenic (ClinVar Miner, condition "Combined oxidative phosphorylation deficiency 40"). Classifications follow ACMG/AMP criteria (null variant in a LoF-intolerant gene + functional evidence + segregation). Variant classes represented: **nonsense, splice-site, missense (including complex multi-nucleotide / delins).** No large structural/CNV mechanism is established for this gene-disease pair.

**Allele frequency / population:** Pathogenic QRSL1 alleles are extremely rare in gnomAD. Example retrieved: a likely-pathogenic frameshift (c.45delA) at ~6.85×10⁻⁷ in ~1,460,406 alleles (gnomAD, via genebe.net). High-frequency QRSL1 entries in gnomAD are intronic/synonymous/benign (e.g., a missense c.32C>T with AFR AF ~0.185 is benign-leaning). **No carrier-frequency estimate for pathogenic alleles has been published** — treat as not available.

**Origin:** germline (constitutional), biallelic. No somatic/cancer relevance (not a COSMIC entity).

**Functional consequence:** loss/reduction of GatA amidotransferase function → failure of indirect mt-tRNA^Gln charging. Null alleles likely abolish protein; missense severity tracks residual activity (the hearing-loss/less-severe phenotypes associate with residual function), consistent with a hypomorphic allelic series (Friederich 2018).

**Modifier genes / epigenetics / chromosomal abnormalities:** None reported. No DNA-methylation or chromatin data specific to COXPD40 — **not available.**

---

## 5. Environmental Information

**Not applicable.** No environmental toxins, radiation, pollution, occupational exposures, lifestyle factors, or infectious agents are implicated in COXPD40. The one environmentally modifiable variable with mechanistic relevance is **glutamine availability in vitro** (the translation defect is rescued by high glutamine in patient fibroblasts; Friederich 2018, PMID 30283131) — relevant to possible therapy (§12) rather than to disease causation.

---

## 6. Mechanism / Pathophysiology

### Ordered causal chain (initiating lesion → clinical manifestation)

1. **Biallelic pathogenic QRSL1 variants** (nonsense/splice/missense) **lead to** loss or reduction of functional GatA, the glutaminase subunit of the mitochondrial GatCAB (glutamyl-tRNA^Gln amidotransferase) complex. *(Demonstrated: variants + lentiviral rescue + yeast modeling, PMID 30283131.)*
2. Loss of GatA function **results in** a defective GatCAB transamidation reaction. Normally EARS2 mischarges mt-tRNA^Gln with glutamate (Glu-mt-tRNA^Gln), and GatCAB then **transamidates** it to the correct Gln-mt-tRNA^Gln "using free glutamine as an amide donor" (`CHEBI:18050 (L-glutamine)`). GatA catalyzes glutamine hydrolysis to supply the amide. *(Demonstrated biochemically.)*
3. Defective transamidation **leads to** deficient aminoacylation of mt-tRNA^Gln (reduced Gln-mt-tRNA^Gln), which is **glutamine-dependent**: in patient fibroblasts the defect appears in low-glutamine medium and is **restored in high glutamine** (`GO:0070681 (glutaminyl-tRNAGln biosynthesis via transamidation)`; `GO:0070127 (tRNA aminoacylation for mitochondrial protein translation)`). *(Demonstrated.)*
4. Insufficient charged mt-tRNA^Gln **results in** impaired **mitochondrial protein translation** (`GO:0032543 (mitochondrial translation)`) of the 13 mtDNA-encoded OXPHOS subunits. *(Demonstrated — reduced translation in patient cells.)*
5. Impaired synthesis of mtDNA-encoded subunits **leads to** defective assembly/function of respiratory-chain complexes — a **combined OXPHOS deficiency** affecting complexes I, III, IV, and (variably) V (`GO:0033108 (mitochondrial respiratory chain complex assembly)`; `GO:0006119 (oxidative phosphorylation)`). *(Demonstrated — combined enzyme deficiencies, Supplementary data, PMID 30283131.)*
6. OXPHOS failure **results in** impaired ATP production and a shift to anaerobic metabolism → **lactic acidosis** (`CHEBI:17234`-class lactate accumulation; `HP:0003128`), and compensatory **massive mitochondrial proliferation** in myocardium (seen at autopsy). *(Demonstrated.)*
7. Energy failure in high-demand tissues **leads to** the clinical phenotype, branching by organ:
   - **Cardiomyocytes** (`CL:0000746 (cardiac muscle cell)`) in the **heart** (`UBERON:0000948 (heart)`) → **hypertrophic cardiomyopathy** (`HP:0001639`), the dominant and life-limiting feature.
   - **Hepatocytes** (`CL:0000182 (hepatocyte)`) in the **liver** (`UBERON:0002107 (liver)`) → hepatic dysfunction, hypoglycemia.
   - **Adrenal gland** (`UBERON:0002369 (adrenal gland)`) → cortisol deficiency / adrenal insufficiency.
   - **Cochlea** (`UBERON:0001844 (cochlea)`) → sensorineural hearing loss.
   - **Brain / deep gray matter** → encephalopathy, developmental delay (heart+brain = especially poor prognosis; Kamps 2018).
   - **Hematopoietic system** → anemia (without ringed sideroblasts); **fetal** energy failure → hydrops fetalis, IUGR, prematurity.

**Upstream vs downstream:** the QRSL1 lesion and GatCAB/aminoacylation defect are upstream (step 1–3); translation failure and combined OXPHOS deficiency are the central mechanistic hub (steps 4–5); tissue-specific energy failure is downstream (steps 6–7).

**Subcellular localization:** the entire primary defect is within the **mitochondrial matrix** (`GO:0005759 (mitochondrial matrix)`); the affected complex is `GO:0030956 (glutamyl-tRNA(Gln) amidotransferase complex)`; enzyme activity implicated: `GO:0006425 (glutaminyl-tRNA aminoacylation)` (indirect/transamidation route).

**Molecular-profiling / omics / single-cell / spatial / CRISPR data specific to COXPD40:** beyond the fibroblast translation/aminoacylation assays, BN-PAGE, and respiratory-chain enzymology in Friederich 2018, **no transcriptomic/proteomic/metabolomic/single-cell datasets** are published — treat as not available.

**Suggested GO/CL/UBERON terms** are embedded above.

---

## 7. Anatomical Structures Affected

- **Primary organ:** heart — `UBERON:0000948 (heart)`; cell type `CL:0000746 (cardiac muscle cell)` (hypertrophic cardiomyopathy, the defining lesion).
- **Secondary organs:** liver `UBERON:0002107 (liver)` / `CL:0000182 (hepatocyte)` (hepatic dysfunction, hypoglycemia); adrenal gland `UBERON:0002369 (adrenal gland)` (cortisol deficiency); cochlea `UBERON:0001844 (cochlea)` (sensorineural hearing loss); brain / deep gray matter (encephalopathy); hematopoietic system (anemia).
- **Body systems:** cardiovascular (primary), hepatobiliary/digestive, endocrine (adrenal), auditory/nervous, hematologic, and prenatal-developmental (hydrops, IUGR).
- **Subcellular compartment:** mitochondrion, specifically the **mitochondrial matrix** `GO:0005759 (mitochondrial matrix)`, where the GatCAB complex `GO:0030956 (glutamyl-tRNA(Gln) amidotransferase complex)` and mitochondrial translation operate.
- **Lateralization:** systemic/bilateral; cardiomyopathy is global, not lateralized.

---

## 8. Temporal Development

- **Onset:** congenital/prenatal (in utero, as early as 13 weeks' gestation) or early-infantile (2–5.5 months) (Friederich 2018, PMID 30283131). Pattern: acute-to-subacute, rapidly deteriorating.
- **Progression:** rapid and progressive; no remission. Prenatal-onset patients may present with hydrops and die within the first day of life; infantile-onset patients deteriorate over weeks to a few months.
- **Disease duration / course:** uniformly fatal in infancy — in Friederich's cohort **"no child survived beyond 6.5 months."** OMIM/MedGen: "no reported patients surviving past infancy."
- **Critical period / window for intervention:** late embryonic / early postnatal period, when heart and brain are maximally vulnerable to mitochondrial translation defects (Kamps 2018, PMID 29440775). No treatment-induced remission has been reported.

---

## 9. Inheritance and Population

- **Inheritance:** autosomal recessive (OMIM 618835; MedGen). Biallelic QRSL1 — homozygous (e.g., Kamps consanguineous family) or compound heterozygous (Friederich families).
- **Penetrance / expressivity:** apparently complete penetrance for biallelic pathogenic genotypes; the human allelic series suggests **variable severity correlating with residual GatA activity** (null/null → most severe prenatal lethality; hypomorphic missense → somewhat later onset with features such as hearing loss). The mouse knockout is lethal with complete penetrance (IMPC, see §15), supporting complete penetrance.
- **Consanguinity:** documented (Kamps homozygous family), typical for ultra-rare AR disorders.
- **Genetic anticipation / germline mosaicism / founder effect:** none reported (not a repeat-expansion disorder). No founder haplotype described.
- **Carrier frequency:** not established; pathogenic alleles are vanishingly rare in gnomAD (§4).
- **Epidemiology:** **No prevalence or incidence figures are available.** Fewer than ~10 QRSL1 patients are reported worldwide; Orphanet lists it (ORPHA570491) without a numeric prevalence — effectively an ultra-rare/"unknown prevalence" disorder.
- **Sex ratio:** reported in both sexes (Friederich QRSL1 patients: P2A male, P3A female); no sex predilection expected for an autosomal recessive OXPHOS disorder.
- **Geographic distribution:** none specific; reported families are geographically dispersed.

---

## 10. Diagnostics

**Biochemical / laboratory:**
- Elevated blood/CSF **lactate** (lactic acidosis, `HP:0003128`); often elevated lactate:pyruvate ratio.
- **Respiratory-chain enzymology** in muscle/heart/liver/fibroblasts showing **combined deficiency of complexes I, III, IV, and V** (variable) — the biochemical signature (Friederich 2018; MedGen). HPO: `HP:0011923`, `HP:0008347`.
- Supportive labs: anemia (CBC), hypoglycemia, elevated creatine kinase (`HP:0003236`), low cortisol / adrenal testing (`HP:0008163`), liver function tests.
- BN-PAGE showing reduced assembled complexes; muscle/heart histology showing mitochondrial proliferation.
- **Research assays** (not routine clinical): mt-tRNA^Gln aminoacylation (Northern) and mitochondrial translation (metabolic labeling) in fibroblasts, with glutamine-dependence (Friederich 2018).

**Imaging / functional:** echocardiography (hypertrophic cardiomyopathy, pericardial effusion); brain MRI (deep gray-matter abnormalities / encephalopathy in some); prenatal ultrasound (hydrops, IUGR). Audiology for hearing loss.

**Genetic testing (the definitive diagnostic):**
- **WES or WGS** is the primary route — these patients were identified by exome/genome sequencing (Friederich 2018; Kamps 2018). WES is high-yield because the phenotype (infantile combined-OXPHOS cardiomyopathy) is genetically heterogeneous.
- **Multigene panels:** mitochondrial-disorder / nuclear-mitochondrial / infantile cardiomyopathy panels that include QRSL1 (Genomics England PanelApp lists QRSL1 "Green" on mitochondrial and metabolic panels).
- **Single-gene / targeted-variant and deletion-duplication analysis** for QRSL1 are available (GTR lists sequence, del/dup, and targeted-variant tests for this concept via MedGen).
- Confirmation of variant pathogenicity has required **functional/complementation studies** (lentiviral rescue; yeast *S. cerevisiae* homolog modeling; splice assays) in the research setting.
- mtDNA testing is **not** diagnostic (this is a nuclear-gene disorder), but is often done to exclude primary mtDNA causes.

**Diagnostic criteria / differential diagnosis:** No disease-specific consensus criteria. Differential diagnosis includes other combined-OXPHOS / mitochondrial aminoacyl-tRNA synthetase and translation disorders presenting with infantile cardiomyopathy ± encephalopathy — notably GATB- and GATC-related COXPD (same GatCAB pathway), AARS2-, MTO1-, EARS2-, and other mt-aminoacylation defects (Kamps 2018 explicitly contrasts QRSL1, MTO1, AARS2). Distinguishing feature: QRSL1 points to the GatCAB transamidation step.

**Screening:** No newborn-screening or population carrier-screening program exists; detection is by cascade/targeted testing within families once a proband is identified.

---

## 11. Outcome / Prognosis

- **Survival / mortality:** extremely poor. The disorder is **lethal in infancy**; in the Friederich cohort **no child survived beyond 6.5 months**, and prenatal-onset cases died within the first day(s) of life (PMID 30283131). OMIM/MedGen: "no reported patients surviving past infancy."
- **Disease-specific mortality:** ~100% in reported cases; death from cardiac failure and intractable lactic acidosis.
- **Morbidity:** profound while alive — cardiomyopathy, feeding failure/poor growth, hearing loss, encephalopathy, multi-organ involvement.
- **Prognostic factors:** combined heart + brain involvement portends the worst outcome (Kamps 2018). Residual GatA activity (genotype) likely modulates onset/severity; null biallelic genotypes associate with prenatal lethality.
- **Recovery potential:** none reported; no treatment has altered the fatal course.
- **QoL / disability instruments:** not applicable given early lethality — **not available.**

---

## 12. Treatment

**There is no approved or proven disease-specific therapy.** Management is **supportive / palliative only** and has not altered the uniformly fatal outcome.

- **Supportive care:** management of lactic acidosis, heart failure, hypoglycemia, adrenal insufficiency (cortisol replacement where documented), anemia (transfusion, including intrauterine transfusion in hydrops), nutritional support, and hearing support in survivors. General mitochondrial "cocktail" supplements (e.g., riboflavin, coenzyme Q10, carnitine, thiamine) are often used empirically in mitochondrial disease but have **no demonstrated efficacy** in COXPD40.
- **Mechanism-based / experimental (hypothesis-generating only):** because patient fibroblasts show **glutamine-dependent rescue** of mt-tRNA^Gln aminoacylation and translation (Friederich 2018, PMID 30283131), **glutamine supplementation** is a biologically rational candidate, but **no clinical trial or treated-patient outcome has been reported** — it remains preclinical/in vitro.
- **Gene / cell / RNA therapy, targeted/immunotherapy, surgery:** none exist for this disorder. No ClinicalTrials.gov interventional trials specific to QRSL1-COXPD40 were identified.
- **Pharmacogenomics / personalized medicine:** not applicable.
- **NCIT intervention terms:** no COXPD40-specific NCIT clinical-intervention term was retrieved; applicable generic concepts (supportive care, cortisol/hydrocortisone replacement, transfusion) exist but were not verified against NCIT this session, so I leave them unlabeled rather than guess.

---

## 13. Prevention

- **Primary prevention:** not possible at the population level (monogenic, non-environmental). The only avenue is **reproductive genetic counseling** for carrier couples.
- **Genetic counseling / reproductive options:** autosomal-recessive 25% recurrence risk per pregnancy for carrier couples. **Carrier/cascade testing** of relatives once a familial QRSL1 genotype is known; **prenatal diagnosis** and **preimplantation genetic testing (PGT-M)** are theoretically available for known familial variants (standard for severe AR disorders). No disease-specific guideline document was retrieved — these are general ACMG/genetic-counseling practices.
- **Secondary/tertiary prevention, immunization, public-health, environmental interventions:** not applicable.

---

## 14. Other Species / Natural Disease

- **Taxonomy / orthologs:** QRSL1 is conserved. Human `NCBITaxon:9606` gene QRSL1 (NCBI 55278); mouse ortholog **Qrsl1** (NCBI Gene 76563; MGI:1923813); zebrafish **qrsl1** (ZFIN ZDB-GENE-030131-5540). The GatCAB transamidation pathway is deeply conserved from bacteria/yeast (the yeast *S. cerevisiae* homologs were used for functional modeling in Friederich 2018).
- **Natural disease in other species:** **No naturally occurring QRSL1 disease is cataloged in companion animals or wildlife** — no OMIA entry was retrieved this session for QRSL1. Zebrafish qrsl1 has only computationally predicted functions (ZFIN), with no disease-model data.
- **Comparative biology:** the function (indirect mt-tRNA^Gln charging via GatCAB) is evolutionarily ancient and essential, which explains the embryonic/early lethality across species.
- **Zoonotic potential / transmission:** not applicable (non-infectious genetic disease).

---

## 15. Model Organisms

- **Yeast (*Saccharomyces cerevisiae*):** GatCAB-subunit homologs were used to model the pathogenic variants and support pathogenicity (Friederich 2018, PMID 30283131). This is the principal functional-validation system to date.
- **Cellular models:** **patient-derived fibroblasts** are the main human cellular model — they recapitulate the combined respiratory-chain enzyme deficiency, deficient mt-tRNA^Gln aminoacylation and mitochondrial translation, and the **glutamine-dependent rescue**; **lentiviral re-expression** of the wild-type subunit rescued the defect (Friederich 2018).
- **Mouse (*Mus musculus*):** IMPC generated a CRISPR/endonuclease-mediated knockout allele **Qrsl1^em1(IMPC)J** (MGI:6306906; gene MGI:1923813, Gene 76563). Retrieved IMPC phenotyping (EBI Solr, this session):
  - **Homozygous knockout:** "**preweaning lethality, complete penetrance**" (MP:0011100) in the Viability Primary Screen — i.e., homozygous null is lethal, mirroring the human lethal phenotype and confirming the gene's essentiality.
  - **Heterozygotes** (automated significant calls): "increased total body fat amount" (MP:0010024); "abnormal bone mineralization" (MP:0002896); "decreased bone mineral content" (MP:0010124, females). These het findings are not obviously related to the human cardiomyopathy and should be interpreted cautiously.
  - Note: because the homozygous knockout is preweaning-lethal, a constitutive KO does not model the live-born cardiomyopathy phenotype; a **conditional/hypomorphic** model would be needed to study cardiac disease — **none has been reported.**
- **Zebrafish:** qrsl1 gene exists (ZFIN) but **no disease model** (morphant/mutant) has been reported.
- **Phenotype recapitulation & limitations:** cellular (fibroblast) and yeast models faithfully reproduce the biochemical defect and its glutamine-dependence; the mouse captures essentiality (lethality) but not, in available data, the specific cardiomyopathy (because homozygotes die before it can be assessed). No organoid/iPSC-cardiomyocyte model has been published.
- **Resources:** MGI/IMPC (MGI:1923813), ZFIN (ZDB-GENE-030131-5540), Alliance of Genome Resources.

---

## Summary of key ontology annotations (all looked up this session)

- **Disease:** `MONDO:0030006 (combined oxidative phosphorylation deficiency 40)`
- **Gene:** QRSL1 — `HGNC:21020`; NCBI Gene 55278; Ensembl ENSG00000130348; gene OMIM 617209; phenotype OMIM 618835
- **Phenotypes (HP):** `HP:0001639`, `HP:0003128`, `HP:0000407`, `HP:0001511`, `HP:0001790`, `HP:0001698`, `HP:0001622`, `HP:0001410`, `HP:0001903`, `HP:0001943`, `HP:0003236`, `HP:0008163`, `HP:0011923`, `HP:0008347`, `HP:0001263`
- **Processes/components (GO):** `GO:0032543`, `GO:0070681`, `GO:0006425`, `GO:0070127`, `GO:0033108`, `GO:0006119`, `GO:0005759`, `GO:0030956`
- **Cells (CL):** `CL:0000746 (cardiac muscle cell)`, `CL:0000182 (hepatocyte)`
- **Anatomy (UBERON):** `UBERON:0000948 (heart)`, `UBERON:0002107 (liver)`, `UBERON:0002369 (adrenal gland)`, `UBERON:0001844 (cochlea)`
- **Chemicals (CHEBI):** `CHEBI:18050 (L-glutamine)`, `CHEBI:17650 (cortisol)` (lactate/lactic acid: a distinct CHEBI "lactic acid" term exists but the canonical physiological L-lactate ID was not cleanly resolved, so it is left unlabeled rather than guessed)
- **Taxa (NCBITaxon):** `NCBITaxon:9606 (Homo sapiens)`
- **Treatment (NCIT):** no disease-specific term verified — intentionally left blank

## Primary references (retrieved this session)

1. **Friederich MW, Timal S, Powell CA, et al.** "Pathogenic variants in glutamyl-tRNA(Gln) amidotransferase subunits cause a lethal mitochondrial cardiomyopathy disorder." *Nature Communications* 2018 Oct 3;9(1):4065. **PMID 30283131; PMCID PMC6170436; DOI 10.1038/s41467-018-06250-w.** — nine patients/five families (QRSL1, GATB, GATC); variants; combined RC-enzyme deficiency; glutamine-dependent aminoacylation/translation defect restored in high glutamine; lentiviral + yeast functional validation; "no child survived beyond 6.5 months."
2. **Kamps R, Szklarczyk R, Theunissen TE, et al.** "Genetic defects in mtDNA-encoded protein translation cause pediatric, mitochondrial cardiomyopathy with early-onset brain disease." *European Journal of Human Genetics* 2018 Apr;26(4):537–551. **PMID 29440775; PMCID PMC5891491; DOI 10.1038/s41431-017-0058-2.** — consanguineous family, homozygous QRSL1 c.850-3A>G splice variant confirmed by complementation; heart+brain involvement = poor/fatal prognosis.
3. **OMIM 618835** (COXPD40) and **gene OMIM 617209 (QRSL1)** — via NCBI MedGen C5394232 (definition, HPO feature curation, identifiers).
4. **NCBI Gene 55278 / 76563**; **HGNC:21020**; **IMPC/MGI:1923813** (mouse knockout: preweaning-lethal, complete penetrance); **Genomics England PanelApp** (QRSL1 Green, biallelic); **ClinVar/ClinVar Miner** (variant classifications); **gnomAD** via genebe.net (allele frequencies). HPO/GO/CL/UBERON/CHEBI CURIEs via **EBI OLS4**.

**Limitations:** OMIM.org, Nature.com, and Orphanet full pages were not directly fetchable through the proxy this session; OMIM/Orphanet content was obtained via NCBI MedGen's OMIM-sourced summary and E-utilities, and the Friederich full text was read from Europe PMC (first ~40 kB verbatim plus abstract). Variant nomenclature and the clinical table above were taken from the verbatim-read portions; I flagged the one discrepancy (p.Gly133Val per verbatim text vs a summary rendering of p.Gly133Ala — the verbatim p.Gly133Val is used). Sections marked "not available" reflect a genuine absence of published disease-specific data for this ultra-rare disorder, not merely a failed search.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 6 |
| Resolved | 6 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| References weighed for topical relevance | 6 |
| On topic | 5 |
| Off topic | 0 |

All extracted references resolved successfully.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 42 |
| Resolved | 34 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 7 |
| Terms whose name was checked | 32 |
| Terms named correctly | 32 |
| Terms named as a **different** term | 0 |

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `MP:0011100` - called "preweaning lethality, complete penetrance", "Homozygous knockout:** "**preweaning lethality, complete penetrance"

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `DOID:0112117` (2 mentions)
- `MGI:1923813` (4 mentions), reported as "Resources:** MGI/IMPC"
- `MGI:6306906` (1 mention)
- `MP:0011100` (1 mention), reported as "preweaning lethality, complete penetrance", "Homozygous knockout:** "**preweaning lethality, complete penetrance"
- `MP:0010024` (1 mention), reported as "increased total body fat amount"
- `MP:0002896` (1 mention), reported as "abnormal bone mineralization"
- `MP:0010124` (1 mention)

34 of 42 terms resolved to a current term; the rest could not be looked up either way.