---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-29T14:06:39.648925'
end_time: '2026-12-29T14:11:51.436792'
duration_seconds: 311.79
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Hemifacial Myohyperplasia
  mondo_id: MONDO:0011723
  category: Genetic
  causal_genes: PIK3CA
  omim_id: OMIM:606773
  synonyms: HFMH; HMH; hypertrophy and asymmetry of the facial muscles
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
  web_search_requests: 4
  num_turns: 14
  total_cost_usd: 0.9635512100000001
  session_id: 07f71ce0-a5db-4ea2-b918-798097c08d46
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 91
  retrieval_calls: 89
  assistant_text_blocks: 3
citation_count: 18
reference_validation:
  total_references: 17
  verified: 17
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 11
  quotes_valid: 10
  quotes_unsupported: 1
  unsupported_quote_references:
  - PMID:20583183
  relevance_assessed: 17
  on_topic: 10
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 57
  verified: 47
  not_found: 0
  obsolete: 0
  unverifiable: 2
  confabulation_rate: 0.0
  labels_checked: 40
  labels_matching: 40
  not_configured: 8
  not_configured_terms:
  - EXT_ID:42121892
  - EXT_ID:12476465
  - EXT_ID:33389762
  - EXT_ID:40611650
  - EXT_ID:24349801
  - ORPHA:141148
  - EXT_ID:37712948
  - OMIM:606773
  service_unreachable: 1
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Hemifacial Myohyperplasia
- **MONDO ID:** MONDO:0011723 (if available)
- **Causal gene(s):** PIK3CA
- **OMIM:** OMIM:606773
- **Synonyms:** HFMH; HMH; hypertrophy and asymmetry of the facial muscles
- **Category:** Genetic

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Hemifacial Myohyperplasia** covering all of the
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

Status: the core sources are in hand (OMIM, the 2023 JEM PIK3CA paper, GARD/Orphanet, case reports). Next I'm checking ontology IDs and looking for literature from after 2023.

**Core records for the five PMIDs** (all fetched from the URL pattern you specified, HTTP 200 for each)

**1. PMID 42121892: Alpelisib in PIK3CA-Related Overgrowth Spectrum (PROS): A Systematic Review of Real-World Evidence in over 100 Patients.**
- Journal: Cells, vol. 15(9), 788. Year: 2026. Open access (CC BY).
- Authors: Pellegrino F et al.
- Summary: Systematic review of 17 publications covering 114 patients with PROS treated with alpelisib. Reports the following:
  - 68.4% of patients were pediatric, with a median age at treatment start of 12 years.
  - Clinical improvement in at least one manifestation in 111 patients (97.3%).
  - Radiological response (≥20% reduction in lesion volume) in 26 of 60 evaluable cases (47.3%).
  - Adverse events in 64 patients (56.1%), mostly mild, with hyperglycemia and diarrhea most common.
- Verbatim excerpts: "Adverse events were reported in 64 patients (56.1%) and were generally mild and manageable, with hyperglycemia and diarrhea being the most common."
- HFMH relevance: The abstract does not mention hemifacial myohyperplasia or give an HFMH patient count. It describes "soft-tissue hypertrophy" among PROS manifestations. Any HFMH-specific subgroup would be in the full text, which I did not read.

**2. PMID 12476465: Hemifacial myohyperplasia: an additional case.**
- Journal: American journal of medical genetics. Part A, vol. 116A(1), pp. 103-104. Year: 2003.
- Authors: Castillo Taucher S, Pardo Vargas RA, Caivi León D.
- Summary: The record is a letter/comment, and it has no abstract. Its metadata link it as a "Comment on" PMID 11746014 (Lee et al., 2001, the original HFMH description). The record does not state a patient count or clinical details.

**3. PMID 33389762: Differentiating Moebius syndrome and other congenital facial weakness disorders with electrodiagnostic studies.**
- Journal: Muscle & Nerve, vol. 63(4), pp. 516-524. Year: 2021.
- Authors: Lehky T et al. (Moebius Syndrome Research Consortium).
- Summary: Electrodiagnostic (EDx) study of 43 prospectively enrolled subjects with congenital facial weakness. Findings:
  - Moebius syndrome and hereditary congenital facial paresis had low-amplitude cranial nerve 7 responses with no other neuropathic or myopathic findings.
  - TUBB3 variant carriers also had a generalized sensorimotor axonal polyneuropathy with demyelinating features.
  - Myopathic findings appeared in Carey-Fineman-Ziter syndrome, myotonic dystrophy, other undefined myopathies, and CFW with arthrogryposis or ophthalmoplegia.
- Verbatim excerpt: "MBS and hereditary congenital facial paresis (HCFP) subjects had low-amplitude cranial nerve 7 responses".
- HFMH relevance: No HFMH patients are described. The record does not mention hemifacial myohyperplasia.

**4. PMID 40611650: Multimodality Craniofacial Phenotyping of Congenital Facial Weakness Disorders.**
- Journal: Cleft Palate-Craniofacial Journal, vol. 63(6), pp. 1455-1468. Year: 2026. Not open access by the record's flag.
- Authors: Almpani K et al. (Moebius Syndrome Research Consortium).
- Summary: Prospective cohort of 60 people with congenital facial weakness (Moebius syndrome, hereditary congenital facial palsy, TUBB3 syndrome, Carey-Fineman-Ziter syndrome, and others). It reports craniofacial and dental phenotypes, with the following examples:
  - Moebius syndrome: lagophthalmos (90.9%), tongue fissures (72.4%).
  - Carey-Fineman-Ziter syndrome: oblong face (100%), abnormal hearing (60%).
- Verbatim excerpt: "Congenital facial weakness can result in abnormal craniofacial development in addition to the loss of facial movement."
- HFMH relevance: No HFMH patients are described. The record does not mention hemifacial myohyperplasia.

**5. PMID 24349801: Clinical and imaging findings of true hemifacial hyperplasia.**
- Journal: Case Reports in Dentistry, vol. 2013, 152528. Year: 2013. Open access (CC BY).
- Authors: Bhuta BA et al.
- Summary: Single case report of a 25-year-old male with marked unilateral facial asymmetry involving bone, teeth, and soft tissue, characterized by CT imaging. The authors call this "true hemifacial hyperplasia," which is a separate entity from hemifacial myohyperplasia.
- Verbatim excerpt: "We report an interesting case of true hemifacial hyperplasia in a 25-year-old male".
- HFMH relevance: One patient, with the bone and teeth involvement typical of hemifacial hyperplasia rather than the muscle-predominant pattern of HFMH.

**Summary of the HFMH questions**
- Number of HFMH patients: None of these five records gives a count. Of the earlier results, the 2023 J Exp Med paper (PMID 37712948) reports five pediatric patients.
- Electrodiagnostic findings for HFMH: None. The EDx study (PMID 33389762) covers congenital facial weakness, not HFMH.
- Alpelisib outcomes and adverse events: PMID 42121892 is the only source here, and it covers PROS in general, not HFMH specifically.
- Clinical features of HFMH: Not described in these five records. The 2001 original description (PMID 11746014) and the 2023 J Exp Med paper cover these.

I did not reproduce full abstracts. Quotes are limited to short excerpts because the fetcher marked these pages as coming from a non-preapproved source.

Final URLs read:
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:42121892%20AND%20SRC:MED&resultType=core&format=json
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:12476465%20AND%20SRC:MED&resultType=core&format=json
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:33389762%20AND%20SRC:MED&resultType=core&format=json
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:40611650%20AND%20SRC:MED&resultType=core&format=json
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:24349801%20AND%20SRC:MED&resultType=core&format=json

# Hemifacial Myohyperplasia (HFMH): Disease Characteristics Report

**How I read the request:** This report covers the disease with identifier MONDO:0011723 (hemifacial myohyperplasia), OMIM #606773. Its causal gene is **PIK3CA** (HGNC:8975). The disease is caused by **somatic, mosaic, gain-of-function variants in PIK3CA** that are confined to the affected muscle. OMIM #133900 (isolated hemifacial hypertrophy/hyperplasia) is a different entry, and is discussed here only as a differential diagnosis.

**Limits of the evidence:**
- Fewer than 20 HFMH patients have been described in the literature.
- Only one study (Bayard et al., 2023, PMID 37712948) gives molecular, mechanistic and treatment data. Many sections below therefore say that data are not available.
- PubMed web pages could not be fetched directly in this session. Bibliographic data came from Europe PMC, PMC, OMIM (through a mirror) and GARD.
- Most source pages only allowed short excerpts to be quoted. Where I could not copy an abstract word for word, I paraphrase it and say so.
- ClinVar, gnomAD, COSMIC, KEGG/Reactome, OMIA and MGI were not queried. Statements that depend on them are marked as not retrieved.

---

## 1. Disease Information

**Overview.** OMIM describes HFMH this way: "Hemifacial myohyperplasia (HFMH) is a rare cause of facial asymmetry exclusively involving facial muscles" ([OMIM #606773 mirror](https://git.lsit.ucsb.edu/publicdata/nih-gov/raw/commit/a3492137cada35c1427e5783c176e4344e6cbb56/www.ncbi.nlm.nih.gov/omim/606773), summarizing PMID 37712948).

- **Entry status.** OMIM marks the entry with a number sign (#) "because of evidence that hemifacial myohyperplasia (HFMH) is caused by somatic mutation in the PIK3CA gene (171834) on chromosome 3q."
- **GARD description.** GARD calls it "a developmental disorder that frequently affects the right side of the face" ([GARD 10084 JSON](https://rarediseases.info.nih.gov/assets/singles/10084.json)).
- **Original description.** Lee et al. (2001) first proposed HFMH as a distinct syndrome: "We suggest that the term 'hemifacial myohyperplasia' be used to describe this specific and unique condition" (PMID 11746014, Am J Med Genet 103:326–333).
- **Earlier report.** Staffenberg et al. (1998) had already reported six similar patients as "Hypertrophy and asymmetry of the facial muscles: a previously unrecognized association" (PMID 9600442, Ann Plast Surg 40:533–537).

**Identifiers** (from OMIM and GARD):

| Resource | ID |
|---|---|
| MONDO | MONDO:0011723 (hemifacial myohyperplasia) |
| Parent concept | MONDO:1040002 (PIK3CA-related overgrowth spectrum). HFMH is described as a muscle-restricted member of this spectrum (PMID 37712948). The formal MONDO parent link was not checked. |
| OMIM | #606773. Locus 3q26.32, gene PIK3CA *171834, mapping key 3 |
| Orphanet | ORPHA:141148 |
| MeSH | C535862 (supplementary concept) |
| MedGen / UMLS | 339781 / C1847521 |
| SNOMED CT | 699420006 |
| GARD | 0010084 |
| ICD-10 / ICD-11 | No specific code is listed in GARD. No ICD-11 code was found. |

**Synonyms:** HFMH; HMH; hemifacial myohyperplasia sequence (PMID 20583183); hypertrophy and asymmetry of the facial muscles (PMID 9600442); Spanish name "miohiperplasia hemifacial" (GARD).

**Source type:** All information comes from aggregated resources (OMIM, Orphanet, GARD, HPO annotations) and from small case series. No EHR or registry data exist.

---

## 2. Etiology

**Cause.** HFMH is caused by a post-zygotic (somatic) activating variant in PIK3CA that is present in a subset of cells in the affected muscle. The direct evidence is Bayard et al., 2023, J Exp Med 220(11):e20230926, PMID 37712948, PMC10503430 ([PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC10503430)).

- Abstract: "we identified a somatic gain-of-function mutation of PIK3CA in five pediatric patients with HFMH" ([Europe PMC record](https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:37712948%20AND%20SRC:MED&resultType=core&format=json)).
- The authors conclude that PIK3CA gain-of-function mutations explain all five cases. Every variant found was an already-established pathogenic hotspot.
- Somatic mosaicism had been suspected earlier. Pereira-Perdomo et al. (2010) wrote that "HMH may represent another example of somatic mosaicism" (PMID 20583183).

**Genetic risk factors.** The only known genetic factor is the causal somatic PIK3CA variant (E542K, E545K or H1047R in the published cases). No susceptibility loci, GWAS signals or modifier genes have been reported.

**Environmental risk factors.** None are known. Age, sex and family history are not risk factors, because the variant arises sporadically after conception.

**Protective factors.** None are known, genetic or environmental.

**Gene–environment interactions.** None have been described. This is not applicable for a sporadic somatic disorder.

---

## 3. Phenotypes

**Sources:**
- OMIM clinical synopsis.
- HPO annotations as shown in GARD (source OMIM:606773).
- Lee 2001 (PMID 11746014): 3 new patients plus 6 reviewed from Staffenberg 1998.
- Pereira-Perdomo 2010 (PMID 20583183): 1 patient.
- Bayard 2023 (PMID 37712948): 5 patients.

| Phenotype | Suggested HPO term | Type | Frequency (evidence) | Notes |
|---|---|---|---|---|
| Unilateral hypertrophy of facial, masticatory and neck muscles | HP:0005323 (Hemifacial hypertrophy); HP:0003712 (Skeletal muscle hypertrophy) | Physical sign / imaging | Defining feature, 100%. HPO frequency: very frequent (80–99%) | MRI showed hypertrophy of "facial, masticatory (pterygoids and masseter), and neck (scalene and sternocleidomastoid) muscles" (PMID 37712948) |
| Facial asymmetry | HP:0000324 (Facial asymmetry) | Sign | 100% | Present from birth |
| Chin skin dimpling | HP:0010751 (Dimple chin) | Sign | 9/9 (Lee 2001 + review); 5/5 (Bayard). HPO: very frequent | Present on the affected side |
| Small nasal vestibule | No HPO term verified | Sign | 5/5 (Bayard). Common in Lee 2001 | — |
| Narrow palpebral fissure | HP:0045025 (Narrow palpebral fissure) | Sign | 4/5 (Bayard). HPO: very frequent | — |
| Eyebrow ptosis (unilateral) | HP:0031623 (Brow ptosis). The HPO annotation uses HP:0000508 (Ptosis) | Sign | 4/5 (Bayard). HPO: very frequent | OMIM's synopsis says *eyebrow* ptosis, so HP:0031623 fits better |
| Chin deviation | No HPO term verified | Sign | 4/5 clinically; 3/4 on CT (Bayard) | — |
| Dysmorphic ear / auricular displacement | HP:0031703 (Abnormal ear morphology) | Sign | 4/5 (Bayard). Common in Lee 2001 | — |
| Nasal deviation | HP:0004411 (Deviated nasal septum), as in the HPO annotation; HP:0011831 (Deviated nasal tip) may fit better | Sign | 3/5 (Bayard). HPO: frequent (30–79%) | — |
| Lip commissure canting | HP:0009941 (Asymmetry of the mouth) | Sign | 3/5 (Bayard) | — |
| Malar flattening | No HPO term verified | Sign | "Commonly seen" (Lee 2001, via OMIM) | — |
| Facial weakness or paresis | HP:0010628 (Facial palsy) | Sign | Occasional (Lee 2001; Pereira-Perdomo 2010) | Facial nerve conduction was normal despite paresis (PMID 20583183) |
| Enophthalmos, orbital dystopia | HP:0000490 (Deeply set eye) | Sign | Single case (PMID 20583183) | — |
| Ipsilateral maxillary/mandibular growth impairment | HP:0000327 (Hypoplasia of the maxilla); HP:0000347 (Micrognathia) | Skeletal / imaging | CT bone anomalies in 4/5; major deformity in 1/5 (Bayard). Mild maxillary and sphenoid hypoplasia in 1 case (PMID 20583183) | Thought to be secondary to the muscle disorder |
| Hyperactive or "spasm-like" muscles | No term verified | Sign | Staffenberg 1998 described "hyperactive muscles"; one 3-year-old had spasm (PMID 32802630) | Can be mistaken for orofacial dystonia ([Necker press release](https://maladiesrares-necker.aphp.fr/press-release-hemifacial-myohyperplasia-a-study-describes-the-mechanism-of-this-rare-facial-malformation-and-proposes-a-medicinal-treatment/)) |
| Somatic mosaicism | HP:0001442 (Typified by somatic mosaicism) | Mode-of-inheritance term | 100% | — |

**Notable negatives:**
- Lee 2001 found no hyperplasia of bone or other organs.
- EMG and blink reflex were normal in all 5 patients in Bayard 2023.
- "Standard histology was normal" on muscle biopsy.

**Onset, severity and course:**
- Onset is congenital. Orphanet lists onset as neonatal.
- Severity varies, from mild asymmetry to major skeletal deformity.
- The course has not been described systematically. Patients have been reported up to age 15 (Bayard) without regression, which implies the condition persists.

**Quality of life:** No QoL instrument (EQ-5D, SF-36, FACE-Q) has been used in HFMH.
- The main impacts are aesthetic and psychosocial (facial disfigurement) and functional (facial movement, possibly speech and eye closure).
- Earlier treatments often failed to help. Botulinum toxin gave "no relevant esthetic or functional results" (PMID 37712948).

---

## 4. Genetic / Molecular Information

**Causal gene.** PIK3CA (HGNC:8975) encodes p110α, the catalytic subunit of class IA PI3K. It sits at 3q26.32 (OMIM *171834).

**Published pathogenic variants** (Bayard 2023, Table 1). DNA from muscle biopsies (oral mucosa, buccinator, masseter) was sequenced by NGS.

| Patient | Age | Variant | Protein domain | VAF in muscle | OMIM allele |
|---|---|---|---|---|---|
| 1 | 4 | c.1633G>A p.Glu545Lys | Helical | 15% | .0003 |
| 2 | 6 | c.3140A>G p.His1047Arg | Kinase | 25% | .0013 |
| 3 | 9 | c.1624G>A p.Glu542Lys | Helical | 12% | .0009 |
| 4 | 14 | c.1624G>A p.Glu542Lys | Helical | 21% | .0009 |
| 5 | 15 | c.1633G>A p.Glu545Lys | Helical | 14% | .0003 |

The protein-domain column is standard PIK3CA domain mapping and was not separately retrieved in this session.

**Variant characteristics:**
- **Classification.** All are missense hotspot variants that the authors describe as already characterized as pathogenic. The ClinVar/ACMG entries were not retrieved in this session.
- **Origin.** All are somatic, at VAF 12–25% in affected muscle. No germline cases are reported.
- **Population allele frequency.** Not retrieved. As post-zygotic activating hotspots, they are not expected as constitutional variants.
- **Functional effect.** Gain of function. Affected muscle showed more phosphorylated AKT and S6RP than controls in 4/4 biopsied patients (PMID 37712948).

**Broader PIK3CA mosaicism context.** In 1,197 patients tested for disorders of somatic mosaicism at about 2000× coverage, "371 clinically reportable variants in PIK3CA were identified in 368 patients" (Mojarad et al., Genet Med Open 2023, PMID 39669231, [PMC11613552](https://pmc.ncbi.nlm.nih.gov/articles/PMC11613552)). This supports deep sequencing of affected tissue as the way to detect low-level variants.

**Modifier genes, epigenetics, chromosomal abnormalities:** None reported.

---

## 5. Environmental Information

- No environmental, toxic, lifestyle or infectious causes are known.
- This category does not apply to a sporadic post-zygotic mosaic disorder.

---

## 6. Mechanism / Pathophysiology

### Causal chain

1. **A post-zygotic PIK3CA hotspot variant arises** in an early embryonic precursor of the cranial and neck muscles. *This is inferred.* It is based on the variant being restricted to muscle and on the earlier hypothesis of "a primary disorder of somitomeric myoblasts around the fourth gestational week" (PMID 20583183, as summarized by OMIM). The timing has not been shown directly.
2. The p110α variant (E542K/E545K, helical domain; H1047R, kinase domain) **leads to constitutive PI3K activity** and more PIP3 production. This is established for these alleles in general and was not re-tested in HFMH.
3. Higher PI3K activity **leads to activation of AKT and then mTORC1** (phosphorylated S6RP). This was shown in patient muscle (P-AKT and P-S6RP raised in 4/4 biopsies).
4. Anabolic mTORC1 signalling **leads to hypertrophy of striated muscle cells**, meaning larger fibres rather than more fibres.
   - In mice: "KI67 immunostaining did not show hyperplasia." MRI showed muscle volume "approximately twice as in controls" (PMID 37712948).
   - The term "myo*hyperplasia*" therefore describes the clinical picture. The mouse data point to hypertrophy.
5. **Metabolic branch (shown in mice).** Mutant muscle shows more glucose uptake (FDG-PET), altered mitochondrial membrane potential, lower mitochondrial mass, and LC-MS metabolite changes in ATP production and anabolic pathways. Systemically this **leads to hypoglycemia** with low insulin and IGF-1. Whether patients with limited mosaic muscle have any systemic metabolic effect is unknown. Patient plasma metabolites did change on alpelisib.
6. **Clinical branch.** Unilateral hypertrophy of the facial, masticatory and neck muscles **results in facial asymmetry and soft-tissue signs**: chin dimpling, narrow palpebral fissure, brow ptosis, nasal and lip deviation.
7. **Secondary skeletal branch (inferred).** Abnormal muscle bulk and pull during growth **leads to ipsilateral maxillary and mandibular growth impairment and chin deviation** (CT in 4/5). OMIM's summary of Pereira-Perdomo calls the bony and nerve changes "likely secondary". The mechanism is inferred, not shown.
8. **Reversibility.** Blocking PI3Kα with alpelisib **leads to less AKT/S6 phosphorylation and smaller muscle volume**. This was shown in mice for both prevention and reversal. In patients, target engagement and clinical softening were documented.

### Checklist detail

- **Pathways:**
  - GO:0043491 (phosphatidylinositol 3-kinase/protein kinase B signal transduction)
  - GO:0031929 (TOR signaling)
  - Molecular function: GO:0046934 (1-phosphatidylinositol-4,5-bisphosphate 3-kinase activity)
  - Complex: GO:0005943 (phosphatidylinositol 3-kinase complex, class IA)
- **Cellular process:** GO:0014734 (skeletal muscle hypertrophy).
- **Cell types:**
  - CL:0008002 (skeletal muscle fiber): the main affected cell.
  - CL:0000056 (myoblast): proposed cell of origin, inferred.
  - CL:0000594 (skeletal muscle satellite cell): possible involvement. The cell carrying the variant is unknown.
- **Subcellular:** GO:0005739 (mitochondrion). Mitochondrial dysfunction was seen in the mouse model.
- **Immune system, tissue damage, epigenetics:** Nothing reported. Histology was normal, with no inflammation or fibrosis described.
- **Omics:**
  - Targeted plasma metabolomics was done in mice and in patients before and 6 months after alpelisib. Patients showed "significant changes in key metabolite levels involved in mitochondria and anabolic activities."
  - No transcriptomic, proteomic, single-cell or spatial data exist.

---

## 7. Anatomical Structures Affected

**Organ level:**
- Primary: skeletal muscle of the head and neck (musculoskeletal system).
- Secondary: craniofacial skeleton (maxilla, mandible). Facial nerve function is sometimes reported as paresis, but nerve conduction is normal.

**UBERON terms:**
- UBERON:0001456 (face)
- UBERON:0001577 (facial muscle)
- UBERON:0001582 (buccinator muscle)
- UBERON:0001597 (masseter muscle)
- UBERON:0006720 (pterygoid muscle); UBERON:0006718 (medial pterygoid muscle); UBERON:0006719 (lateral pterygoid muscle)
- UBERON:0001128 (sternocleidomastoid)
- UBERON:0008611 (scalene muscle)
- UBERON:0001134 (skeletal muscle tissue)
- UBERON:0002397 (maxilla)
- UBERON:0001684 (mandible)

**Tissue and cell level:** Striated muscle, CL:0008002 (skeletal muscle fiber). Bone and other organs are spared at the primary level (Lee 2001).

**Subcellular level:** GO:0005739 (mitochondrion), from mouse data. Class IA PI3K acts at the plasma membrane; no GO term was verified for this.

**Lateralization:** Always unilateral. GARD states it frequently affects the right side; no quantitative side data are available.

---

## 8. Temporal Development

- **Onset:** Congenital or neonatal (Orphanet via GARD). It is thought to originate around gestational week 4 (hypothesis, PMID 20583183).
- **Progression:** There are no natural-history data. The asymmetry persists through childhood. Skeletal effects build up during growth, as the authors infer from the bone findings.
- **Remission:** No spontaneous remission has been reported. Alpelisib produced partial improvement.
- **Critical period:**
  - Facial skeletal growth in childhood may be the window in which treatment could limit secondary bone deformity. This is inferred.
  - The mouse prevention arm (started 48 h after induction) worked better than the reversal arm.

---

## 9. Inheritance and Population

- **Prevalence:** Unknown. GARD gives an estimated US figure of "1,000" and a world estimate of "1 to 8,000". These are GARD's estimates, not Orphanet prevalence classes. Fewer than 20 cases have been published (Europe PMC search: 12 records mention the term).
- **Incidence:** Not available.
- **Inheritance:** Not inherited. OMIM lists "Somatic mutation." The following therefore do not apply: penetrance in the Mendelian sense, anticipation, founder effects, consanguinity and carrier frequency.
- **Expressivity:** Variable, from mild asymmetry to major skeletal deformity.
- **Germline mosaicism:** Not reported.
- **Sex ratio:** Unknown. The Bayard series had 3 girls and 2 boys.
- **Geography:** Cases have been reported from the USA (Lee 2001; Staffenberg 1998), Colombia (Pereira-Perdomo 2010), Chile (Castillo Taucher 2003, PMID 12476465), Israel (PMID 32802630) and France (Bayard 2023). There is no known population predilection.

---

## 10. Diagnostics

**Clinical criteria.** No formal criteria exist. Diagnosis rests on:
- congenital unilateral enlargement of the facial, masticatory and neck muscles with the typical soft-tissue signs;
- imaging showing muscle-predominant involvement;
- no primary bone or other organ hyperplasia.

**Imaging:**
- MRI shows thickened ipsilateral muscles (facial, pterygoids, masseter, scalene, sternocleidomastoid).
- CT is used to assess secondary bone anomalies.
- 3D facial surface imaging was used to monitor treatment (PMID 37712948).

**Electrophysiology:** EMG, blink reflex and facial nerve conduction are normal (PMID 37712948; PMID 20583183). This helps tell HFMH apart from neuropathic causes of facial weakness or spasm.

**Biopsy:**
- Standard histology is normal.
- Immunofluorescence shows more P-AKT and P-S6RP. This is a pathway-activation biomarker for research use.

**Genetic testing:**
- The approach that worked was deep NGS of **affected muscle** to detect variants at 12–25% VAF.
- A PIK3CA hotspot or overgrowth panel on tissue is appropriate. Large DNA-mosaicism cohorts used about 2000× coverage (PMID 39669231).
- Blood-based germline WES, WGS, CMA, karyotype, FISH, mtDNA and repeat-expansion testing are not informative for the causal lesion. The blood negativity in HFMH patients was not reported in the retrieved text.
- Liquid biopsy (cell-free DNA) has not been studied in HFMH.

**Differential diagnosis:**
- **True or partial hemifacial hyperplasia/hypertrophy (OMIM 133900).** Bone, teeth and soft tissue are involved (e.g., PMID 24349801).
- **Hemifacial lipomatosis.** Fat-predominant overgrowth, described as a subtype of partial hemifacial hyperplasia (PMID 19926700; PMID 23071970).
- **Other PROS phenotypes** with facial overgrowth.
- **Craniofacial microsomia.** Staffenberg noted overlapping features (PMID 9600442).
- **Hemifacial spasm or orofacial dystonia,** which HFMH can mimic.
- **Congenital facial weakness disorders** such as Moebius syndrome (PMID 33389762). These show low-amplitude facial nerve responses, unlike HFMH.

**Screening:** Not applicable. No newborn, carrier or cascade screening is relevant.

---

## 11. Outcome / Prognosis

- **Survival:** No effect on survival or mortality has been reported. Life expectancy is presumed normal, but no data confirm this.
- **Morbidity:**
  - Facial disfigurement.
  - Possible functional impairment of facial expression.
  - Secondary skeletal deformity of the jaw and maxilla in some patients.
  - Repeated surgery: one child had 5 operations between 2015 and 2018 (PMID 32802630).
- **QoL measures:** None published.
- **Complications:** Secondary bone deformity. Systemic hypoglycemia is seen in mice; it has not been reported in patients.
- **Prognostic factors and biomarkers:** None established.

---

## 12. Treatment

### Targeted pharmacotherapy

**Drug:** Alpelisib, an oral PI3Kα inhibitor. Terms: NCIT:C94214 (Alpelisib); CHEBI:231324 (alpelisib); NCIT:C93352 (Targeted Therapy).

**Use in HFMH (Bayard 2023, PMID 37712948):**
- 5 children were treated under compassionate use (Novartis supply, French authorization).
- Dose: 50 mg once daily, taken orally at breakfast.

**Outcomes:**
- "Clinical meaningful hemifacial volume reduction with softer tissues within 3–4 wk."
- All patients showed "clinical, esthetical, and radiological improvement with proof of target engagement" (abstract, as summarized in a search result).
- At 6 months, MRI showed "a modest mean muscular volume reduction of 2.56%."
- AKT and S6RP phosphorylation was blunted in 4/4 patients, "demonstrating that alpelisib penetrated into skeletal muscles at this dose."

**Safety:** "The drug was well tolerated with no adverse events reported by patients and parents."
- Wider PROS context: a 2026 systematic review of 114 alpelisib-treated PROS patients reported adverse events in 56.1%, "generally mild and manageable, with hyperglycemia and diarrhea being the most common." It also reported clinical improvement in 97.3% and a ≥20% volume reduction in 47.3% of evaluable cases (Pellegrino et al., Cells 2026, PMID 42121892). This review is not specific to HFMH.

**Mouse data:** 50 mg/kg/day prevented and reversed muscle overgrowth and corrected glucose, insulin and IGF-1.

### Other treatments

- **Botulinum toxin** (NCIT:C82623 (Botulinum Toxin Type A); CHEBI:749424 (onabotulinumtoxina)):
  - Gave no meaningful benefit in 2 of the Bayard patients.
  - Was used before surgery in PMID 32802630.
- **Surgery** (NCIT:C15749 (Tumor Debulking), the closest NCIT term; verify it is still current):
  - Serial debulking of hypertrophic muscle with facial nerve preservation, plus muscle and nerve grafts.
  - Conclusion of that report: HMH "may be treated using maximal resection of the hypertrophic muscles with careful preservation of the facial nerve" (Zissman et al., PRS Global Open 2020, PMID 32802630).
  - Excision was needed in 2 of 6 patients in Staffenberg 1998.
  - Orthognathic or skeletal surgery may be needed for secondary deformity. This is inferred, and no HFMH-specific series exists.

### Not available or not applicable

- No pharmacogenomic data.
- No gene, cell or RNA therapies.
- No immunotherapy.
- No registered HFMH-specific trials were identified. ClinicalTrials.gov was not directly searched.
- No HFMH-specific rehabilitation protocols.

### Treatment strategy (from the evidence, not a guideline)

1. Confirm the diagnosis by imaging and tissue PIK3CA testing.
2. Consider alpelisib, off-label or compassionate use. Alpelisib is approved for PROS in some jurisdictions, but this was not verified here.
3. Use surgical debulking or skeletal correction for residual deformity.

Combining alpelisib with surgery has not been studied.

---

## 13. Prevention

- **Primary prevention:** Not possible, because the variant is sporadic and post-zygotic.
- **Prenatal or preimplantation testing:** Not applicable.
- **Genetic counseling:** Recurrence risk is expected to be very low, because the variant is somatic and not inherited (OMIM: "Somatic mutation").
- **Secondary and tertiary prevention:** Early diagnosis may avoid ineffective treatment, such as botulinum toxin or surgery for presumed spasm or dystonia. It may also allow early PI3Kα inhibition to reduce secondary skeletal deformity. This is inferred and has not been shown clinically.
- **Vaccination, prophylaxis, public health measures:** Not applicable.

---

## 14. Other Species / Natural Disease

- No naturally occurring HFMH has been reported in animals. OMIA was not searched in this session.
- The PIK3CA–AKT–mTOR pathway is highly conserved across vertebrates. Mouse *Pik3ca* is the ortholog; its NCBI Gene ID was not retrieved.
- Species: NCBITaxon:9606 (Homo sapiens); NCBITaxon:10090 (Mus musculus).
- No zoonotic or transmission aspect.

---

## 15. Model Organisms

**PIK3CA_HSA-CreER mouse** (Bayard 2023, PMID 37712948; NCBITaxon:10090 (Mus musculus)):

- **Genetics:**
  - Driver: HSA-CreER (JAX 025750), a tamoxifen-inducible Cre specific to skeletal muscle.
  - Responder: R26StopFLP110* (JAX 012343), which carries "a constitutively active chimera" of p110.
  - Reporter: ROSA26 tdTomato/EGFP.
  - Induction: tamoxifen (CHEBI:41774 (tamoxifen)) 40 mg/kg/day by gavage for 5 days at 6 weeks of age.
- **Phenotypes:**
  - Skeletal muscle volume about 2× controls on MRI at 15 weeks.
  - Hypertrophic fibres without proliferation (KI67 negative).
  - Reduced fat and higher grip strength.
  - Early weight gain.
  - Hypoglycemia with low insulin and IGF-1.
  - More muscle FDG uptake.
  - Mitochondrial dysfunction: altered membrane potential, lower mass.
- **Pharmacology:** Alpelisib at 50 mg/kg/day prevented overgrowth when started 48 h after induction, and reduced established overgrowth.
- **Limitations:**
  - The authors note that the transgene "is not found in human pathology." It is a chimeric p110* rather than a human hotspot allele.
  - Recombination affects muscles throughout the body rather than unilateral cranial muscle, and starts in adulthood rather than in embryos. It therefore does not model craniofacial asymmetry or secondary bone effects.
  - Survival was not reported in the text retrieved.
- **Applications:** Studying muscle-autonomous PI3K signalling, metabolic effects, and preclinical testing of PI3K pathway inhibitors.
- **Other models:** No zebrafish, Drosophila, iPSC or organoid models of HFMH were found. MGI and IMSR were not searched.

---

## Key References

| PMID | Citation |
|---|---|
| 37712948 | Bayard C, …, Khonsari R, Canaud G. Hemifacial myohyperplasia is due to somatic muscular PIK3CA gain-of-function mutations and responds to pharmacological inhibition. *J Exp Med* 2023;220(11):e20230926. doi:10.1084/jem.20230926. [PMC10503430](https://pmc.ncbi.nlm.nih.gov/articles/PMC10503430) |
| 11746014 | Lee S, Sze R, Murakami C, Gruss J, Cunningham M. Hemifacial myohyperplasia: description of a new syndrome. *Am J Med Genet* 2001;103:326–333 |
| 9600442 | Staffenberg DA, et al. Hypertrophy and asymmetry of the facial muscles: a previously unrecognized association. *Ann Plast Surg* 1998;40:533–537 |
| 20583183 | Pereira-Perdomo DF, Vélez-Forero J, Prada-Madrid R. Hemifacial myohyperplasia sequence. *Am J Med Genet A* 2010;152A:1770–1773 |
| 12476465 | Castillo Taucher S, et al. Hemifacial myohyperplasia: an additional case. *Am J Med Genet A* 2003;116A:103–104 |
| 32802630 | Zissman S, Cooperman Y, Leshem D, Gur E. Progressive surgical management of hemifacial myohyperplasia. *Plast Reconstr Surg Glob Open* 2020;8:e2724. [PMC7413792](https://pmc.ncbi.nlm.nih.gov/articles/PMC7413792) |
| 39669231 | Mojarad BA, et al. Profiling PIK3CA variants in disorders of somatic mosaicism. *Genet Med Open* 2023;1:100815 |
| 42121892 | Pellegrino F, et al. Alpelisib in PROS: systematic review of real-world evidence. *Cells* 2026;15(9):788 |
| 19926700, 23071970, 24349801 | Differential diagnosis: hemifacial lipomatosis and true hemifacial hyperplasia |

**Web sources:**
- [OMIM #606773 (mirror)](https://git.lsit.ucsb.edu/publicdata/nih-gov/raw/commit/a3492137cada35c1427e5783c176e4344e6cbb56/www.ncbi.nlm.nih.gov/omim/606773)
- [GARD record 10084](https://rarediseases.info.nih.gov/assets/singles/10084.json)
- [JEM article](https://rupress.org/jem/article/220/11/e20230926/276272/Hemifacial-myohyperplasia-is-due-to-somatic)
- [Necker press release](https://maladiesrares-necker.aphp.fr/press-release-hemifacial-myohyperplasia-a-study-describes-the-mechanism-of-this-rare-facial-malformation-and-proposes-a-medicinal-treatment/)
- [Institut Imagine summary](https://www.institutimagine.org/en/hemifacial-myohyperplasia-due-somatic-muscular-pik3ca-gain-function-mutations-and-responds-1779)
- [NORD Mondo page](https://rarediseases.org/mondo-disease/hemifacial-myohyperplasia/)
- [GeneReviews: PIK3CA-related overgrowth spectrum (NBK153722)](https://www.ncbi.nlm.nih.gov/books/NBK153722/)
- Ontology IDs were checked against the [EBI OLS4 API](https://www.ebi.ac.uk/ols4/) and [HGNC REST](https://rest.genenames.org/fetch/symbol/PIK3CA).

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 17 |
| Resolved | 17 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 11 |
| Quoted claims found in source | 10 |
| Quoted claims **not** found in source | 1 |
| References weighed for topical relevance | 17 |
| On topic | 10 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:20583183` *(abstract only)*: "a primary disorder of somitomeric myoblasts around the fourth gestational week"
  - closest text in source: "We postulate that this condition originates around the fourth gestational week at any step of cranial muscle development from somitomeres to branchial arches, most probably due to prolonged period of proliferation during cranial muscle development, subsequent abnormal contact between cranial neural crest (CNC) cells and cranial myoblasts, and an impaired interaction among CNC cells and cranial myoblasts derivatives"

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 57 |
| Resolved | 47 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 2 |
| Not in the configured ontologies | 8 |
| Terms whose name was checked | 40 |
| Terms named correctly | 40 |
| Terms named as a **different** term | 0 |

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `EXT_ID:42121892` (2 mentions)
- `EXT_ID:12476465` (2 mentions)
- `EXT_ID:33389762` (2 mentions)
- `EXT_ID:40611650` (2 mentions)
- `EXT_ID:24349801` (2 mentions)
- `ORPHA:141148` (1 mention), reported as "Orphanet"
- `EXT_ID:37712948` (2 mentions)
- `OMIM:606773` (1 mention)

### Terms the ontology service could not be reached for

1 term(s) could not be checked because the ontology service was unreachable (a timeout, 5xx, 408 or 429), not because anything looks wrong with them. Re-run when the service is reachable -- the label cache resumes, so only the unresolved terms are retried:

- `HP:0005323` (1 mention)

47 of 57 terms resolved to a current term; the rest could not be looked up either way.