---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-28T19:23:27.106255'
end_time: '2026-12-28T19:29:30.404008'
duration_seconds: 363.3
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: CBFB-Related Cleidocranial Dysplasia
  mondo_id: MONDO:0859307
  category: Mendelian
  causal_genes: CBFB
  omim_id: OMIM:620099
  synonyms: CCD2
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
  web_search_requests: 11
  num_turns: 22
  total_cost_usd: 1.358629525
  session_id: f9371b21-8f51-4ba0-92f0-5980f39b8bb4
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 167
  retrieval_calls: 165
  assistant_text_blocks: 13
citation_count: 33
reference_validation:
  total_references: 25
  verified: 25
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 2
  quotes_valid: 1
  quotes_unsupported: 1
  unsupported_quote_references:
  - PMID:36241386
  relevance_assessed: 25
  on_topic: 10
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 103
  verified: 62
  not_found: 0
  obsolete: 0
  unverifiable: 37
  confabulation_rate: 0.0
  labels_checked: 55
  labels_matching: 50
  labels_variant: 5
  not_configured: 4
  not_configured_terms:
  - OMIM:620099
  - OMIM:601626
  - ORPHA:1452
  - MGI:8248845
  service_unreachable: 35
  obsolescence_unchecked: 29
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** CBFB-Related Cleidocranial Dysplasia
- **MONDO ID:** MONDO:0859307 (if available)
- **Causal gene(s):** CBFB
- **OMIM:** OMIM:620099
- **Synonyms:** CCD2
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **CBFB-Related Cleidocranial Dysplasia** covering all of the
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

I could only retrieve two of the five items, and neither gave a full verbatim abstract. PubMed returned a cookie wall (HTTP 203) for the other searches and for the article pages, so I have no abstracts to quote from those.

**Item 1: Cbfbeta interacts with Runx2 and has a critical role in bone development**
- URL read: https://pubmed.ncbi.nlm.nih.gov/?term=Cbfbeta+interacts+with+Runx2+and+has+a+critical+role+in+bone+development
- Result: HTTP 203 with a "Cookies must be enabled" page. No citations were returned.
- Not retrieved: citation, PMID, DOI, abstract. Retrying would return the same page.

**Item 2: Core-binding factor beta interacts with Runx2 and is required for skeletal development**
- URL read: https://pubmed.ncbi.nlm.nih.gov/?term=Core-binding+factor+beta+interacts+with+Runx2+and+is+required+for+skeletal+development (HTTP 200)
- Citation: Yoshida CA, Furuichi T, Fujita T, Fukuyama R, Kanatani N, Kobayashi S, Satake M, Takada K, Komori T. Nat Genet. 2002 Dec;32(4):633-8. Epub 2002 Nov 18.
- PMID: 12434152
- DOI: 10.1038/ng1015
- Abstract: not available verbatim. The search page shows only truncated snippets. The article page (https://pubmed.ncbi.nlm.nih.gov/12434152/) returned the HTTP 203 cookie wall, so I could not read the full abstract. The visible opening says CBFbeta (also called PEBP2B) "is associated with an inversion of chromosome 16" and with acute myeloid leukemia.

**Item 3: The core-binding factor beta subunit is required for bone formation and hematopoietic maturation**
- URL read: https://pubmed.ncbi.nlm.nih.gov/?term=core-binding+factor+beta+subunit+is+required+for+bone+formation+and+hematopoietic+maturation
- Result: HTTP 203 cookie wall. No citations were returned.
- Not retrieved: citation, PMID, DOI, abstract.

**Item 4: 16q22 deletion / CBFB haploinsufficiency (your "Khan A 2006")**
- URL read: https://pubmed.ncbi.nlm.nih.gov/?term=16q22+deletion+CBFB+haploinsufficiency (HTTP 200)
- Citation: Khan A, Hyde RK, Dutra A, Mohide P, Liu P. Am J Med Genet A. 2006 Nov 1;140(21):2349-54.
- Title: "Core binding factor beta (CBFB) haploinsufficiency due to an interstitial deletion at 16q21q22 resulting in delayed cranial ossification, cleft palate, congenital heart anomalies, and feeding difficulties but favorable outcome."
- PMID: 17022082
- DOI: 10.1002/ajmg.a.31479
- Note: the paper's title does not mention cleidocranial dysplasia. It describes a single patient with a 16q21q22 deletion and CBFB haploinsufficiency.
- Abstract: not available verbatim. The article page (https://pubmed.ncbi.nlm.nih.gov/17022082/) returned the HTTP 203 cookie wall. The visible snippet says CBFB is "essential to bone morphogenesis, is located at 16q22.1."
- The same search also returned Goto T et al., Congenit Anom (Kyoto). 2004 Dec;44(4):225-9, PMID 15566413, "Large fontanelles are a shared feature of haploinsufficiency of RUNX2 and its co-activator CBFB." I did not fetch its abstract.

**Item 5: 2022 IJMS, Cbfb2 rib development**
- URL read: https://pubmed.ncbi.nlm.nih.gov/?term=Cbfb2+rib+Runx2+mice+2022
- Result: HTTP 203 cookie wall. No citations were returned.
- Not retrieved: citation, PMID, DOI, abstract. The IJMS paper may need a different search, but I did not guess at other URLs.

Every abstract request is still open. To get the full text, the PubMed pages need to be viewed in a browser with cookies enabled, or the search terms need to be changed so PubMed returns results to this fetcher.

I'll run the OLS4 searches in parallel batches, starting with MONDO and the first HP terms.

Still collecting sources. PubMed page fetches are blocked, so I'm pulling abstracts from Europe PMC instead.

Items 3 to 5 are mouse studies, so there are no human patients to summarize. Item 1 could not be fetched. Item 2 is the only human case report.

**Quoting limit:** Items 2 to 5 come from non-preapproved sources, so I cannot give the full abstracts verbatim. Below are the citation details, PMID and DOI for each, with short exact quotes (125 characters or fewer) and paraphrase for the rest. For full abstract text, open the DOI or PubMed page directly.

**1. https://pubmed.ncbi.nlm.nih.gov/36241386/ (not retrieved)**
PubMed returned HTTP 203 with a cookie-enablement interstitial, not the article record. This is a permanent failure for this fetch, so I did not retry. The PMID, DOI, citation and abstract are therefore unverified from this page. The Clin Genet paper (item 2) cites this article as Beyltjens T et al., "Heterozygous Pathogenic Variants Involving CBFB Cause a New Skeletal Disorder Resembling Cleidocranial Dysplasia," J Med Genet 2023;60:498-504, doi:10.1136/jmg-2022-108739. Its PubMed ID in that reference list is 36241386. The reference list also links a PMC copy, PMC10176335, which I did not fetch.

**2. https://www.ncbi.nlm.nih.gov/pmc/articles/PMC12136864/ (redirected, then read at https://pmc.ncbi.nlm.nih.gov/articles/PMC12136864/)**
- Citation: Pagnamenta AT, Hashim M, Kennedy J, Lawton B, Offiah AC, Taylor JC, Smithson SF. "A Cryptic CBFB Deletion-Inversion Expands the Mutational Spectrum of Variants Associated With Cleidocranial Dysplasia." Clin Genet. 2025 Feb 2;108(1):86-91. The page also lists the issue date as 2025 Jul.
- PMID: 39894570. DOI: 10.1111/cge.14709. PMCID: PMC12136864.
- Abstract, paraphrased and quoted: The abstract says the authors found a deletion-inversion-deletion removing the first two exons of CBFB, which earlier array-CGH and the Canvas algorithm had missed. They say the clinical picture resembles RUNX2-related CCD, but their patients were of normal stature and lacked the mild developmental delay seen in earlier CBFB cases. Short quote: "our patients were of normal stature."
- Variant: the page gives the genomic change as NC_000016.10:g.67026846_67030652delins67028156_67028717inv (GRCh38), with the transcript reference NM_022845.3 for CBFB. It describes deletions of 1310 bp and 1935 bp flanking a 562 bp inverted segment, removing exons 1 and 2. No c. (coding) HGVS notation is given. It is heterozygous, and the page calls the variant pathogenic under ACMG criteria (PM2, PP4, PVS1).
- Proband (16-year-old female at report):
  - Clavicle: right clavicular fracture at 8 weeks, later a mid-clavicular pseudoarthrosis on X-ray at 5 years. Marked shoulder approximation at 16 years.
  - Fontanelles: large anterior fontanelle.
  - Teeth: embedded supernumerary teeth with abscesses, extraction of eight primary teeth, gum surgery, orthodontic treatment, irregular dentition.
  - Stature: mild disproportionate short stature with a short spine in childhood. Final height 163.4 cm (50th centile).
  - Development: slightly delayed motor development in early childhood, very mobile joints. Other findings: short digits, hypoplastic terminal phalanges, acro-osteolysis of terminal phalanges, pseudoepiphysis of first metacarpal.
  - Inheritance: heterozygous, shared with the affected mother, so inherited, not de novo. The page does not state the father's genotype or status.
- Affected mother:
  - Clavicles clinically normal.
  - Wide fontanelle, supernumerary teeth requiring extraction, late eruption of adult teeth including impacted upper central incisors.
  - Mild scoliosis with degenerative spinal changes, recurrent otitis media.
  - Adult height 165 cm (50th centile). Development not stated.
- Unaffected: the proband's sister and brother. Their genotype is not reported, though the page calls them unaffected.

**3. https://pmc.ncbi.nlm.nih.gov/articles/PMC4060659**
- Citation: Chen W, Ma J, Zhu G, Jules J, Wu M, McConnell M, Tian F, Paulson C, Zhou X, Wang L, Li YP. "Cbfβ deletion in mice recapitulates cleidocranial dysplasia and reveals multiple functions of Cbfβ required for skeletal development." Proc Natl Acad Sci U S A. 2014 May 21;111(23):8482-8487.
- PMID: 24850862. DOI: 10.1073/pnas.1310617111.
- Abstract: the page does contain it. The earlier summary that said otherwise was wrong. Short quote: "results in severe craniofacial dysplasia, skeletal dysplasia, abnormal teeth." It describes Cbfβ deletion in osteoblast precursors, chondrocytes and odontoblasts (Osterix-Cre), which gives a CCD-like phenotype. It also describes milder defects with Col1α1-Cre.
- Mouse phenotypes relevant to your list: hypoplastic/aplastic clavicles, patent fontanelles, incisors absent or underdeveloped, supernumerary-like teeth, short stature. HGVS is not applicable (floxed Cbfb in mice).

**4. https://pmc.ncbi.nlm.nih.gov/articles/PMC4644666**
- Citation: Tian F, Wu M, Deng L, Zhu G, Ma J, Gao B, Wang L, Li YP, Chen W. "Core binding factor beta (Cbfβ) controls the balance of chondrocyte proliferation and differentiation by up-regulating Indian hedgehog (Ihh) expression and inhibiting parathyroid hormone-related protein Receptor (PPR) expression in postnatal cartilage and bone formation." J Bone Miner Res. 2014 Jul;29(7):1564-1574.
- PMID: 24821091. DOI: 10.1002/jbmr.2275. PMCID PMC4644666 (author manuscript).
- Abstract: the page does contain it. Short quote: "These mutant mice survived to adulthood but exhibited severe sternum and limb malformations." It describes Prx1-Cre mesenchymal Cbfβ deletion, dwarfism, delayed ossification, and disruption of the Ihh-PTHrP feedback loop.
- Mouse phenotypes relevant to your list: dwarfism, enlarged fontanelles with widened sutures at P7, absent clavicles on X-ray at 6 weeks. The page does not describe teeth.

**5. https://pmc.ncbi.nlm.nih.gov/articles/PMC4147220**
- Citation: Wu M, Li YP, Zhu G, Lu Y, Wang Y, Jules J, McConnell M, Serra R, Shao JZ, Chen W. "Chondrocyte-specific Knockout of Cbfβ Reveals the Indispensable Function of Cbfβ in Chondrocyte Maturation, Growth Plate Development and Trabecular Bone Formation in Mice." Int J Biol Sci. 2014 Jul 29;10(8):861-872.
- PMID: 25170300. DOI: 10.7150/ijbs.8521.
- Abstract: the page does contain it. Short quote: "displayed severe skeletal malformation." It describes Col2α1-Cre chondrocyte-specific Cbfβ deletion, with dwarfism, shortened limbs, delayed ossification and growth plate defects.
- Mouse phenotypes relevant to your list: dwarfism and shortened limbs, malocclusion with delayed maxillary second molar eruption. The authors note that supernumerary or tooth defects were not observed, and the page does not describe clavicles or fontanelles beyond an uncalcified occipital bone.

The results are mixed: MedGen, PanelApp and GenCC were read, while NCBI Gene, OMIM (both URLs) and Orphanet failed.

**1. MedGen (https://ncbi.nlm.nih.gov/medgen/C5774243): fetched, non-preapproved source**
- Name: "Cleidocranial dysplasia 2". MedGen UID 1824016, Concept ID C5774243, type "Disease or Syndrome". Synonym: CLCD2.
- Gene: CBFB (16q22.1), NCBI Gene ID 865.
- Identifiers: MONDO:0859307 and OMIM 620099. No Orphanet ID appears on the page.
- Definition (paraphrased from OMIM): CLCD2 is characterized by clavicular anomalies, ranging from unilateral "clavicula bipartita" to bilateral clavicular aplasia, plus dental anomalies. Skull, delayed bone age and short distal phalanges are also described. Intrafamilial phenotypic variability is noted (Beyltjens et al., 2023).
- HPO clinical features (22 terms): Pes planus; Coxa valga; Broad thumbs; Knee joint valgus deformity; Hypoplasia of distal phalanx of hand; Delayed ossification of carpal bones; Pediatric failure to thrive; Decreased hearing; Global developmental delay; Osteopenia; Hypoplasia of the maxilla; Plagiocephaly; Congenital pseudoarthrosis of clavicle; Congenital hypoplasia of clavicle; Down-sloping shoulder; Aplastic clavicle; Wide anterior fontanel; Delayed pubic bone ossification; Supernumerary tooth; Prominent forehead; Pointed chin; Late eruption of deciduous tooth.
- Guideline and review citations are listed on the page, but I did not summarize them.

**2. PanelApp (https://panelapp.genomicsengland.co.uk/panels/309/gene/CBFB/): fetched, non-preapproved source**
- Panel: Skeletal dysplasia (panel 309). Gene CBFB, panel count 3. Rating: "Green List (high evidence)".
- Mode of inheritance: "MONOALLELIC, autosomal or pseudoautosomal, NOT imprinted".
- Penetrance: Complete.
- Phenotypes: cleidocranial dysplasia 2 (OMIM:620099; MONDO:0859307).
- Publications: PMID 36241386 (the only one listed).
- Evidence: Sources are Literature, Expert Review Green and NHS GMS. Curator Sarah Leigh (4 Jun 2024) wrote that PMID 36241386 "reports five CBFB variants in eight individuals from five unrelated families." Alistair Pagnamenta (16 May 2024) wrote that "Beyltjens et al describe 8 individuals from 5 families." Both are summarized, not quoted.
- History: rating changed from Amber to Green on 26 Sep 2024. Panel version 6.9.

**3. GenCC (https://search.thegencc.org/genes/HGNC:1539/disease): redirected, then fetched**
- The original URL returned 301 to https://thegencc.org/genes/HGNC:1539/disease. This is the same page on the apex domain, so I read the redirect target.
- Gene: CBFB, HGNC:1539, 16q22.1, protein-coding.
- Submissions, five rows:
  - ClinGen, cleidocranial dysplasia 2 (MONDO:0859307), Definitive, AD.
  - Labcorp Genetics (formerly Invitae), cleidocranial dysplasia 2, Strong, AD.
  - G2P, cleidocranial dysplasia 2, Moderate, AD.
  - Ambry Genetics, cleidocranial dysplasia 2, Limited, AD.
  - Labcorp Genetics (formerly Invitae), acute myeloid leukemia (MONDO:0018874, submitted as OMIM:601626), Limited, MOI Unknown.

**4. NCBI Gene (https://www.ncbi.nlm.nih.gov/gene/865): failed**
- HTTP 200, but the body is a reCAPTCHA "Checking your browser" page. No gene summary, aliases or HGNC ID were retrieved. Retrying will hit the same challenge.
- Location and HGNC ID are available from other sources: 16q22.1 and HGNC:1539 (from GenCC). OMIM 121360 for the gene comes from PanelApp.

**5. OMIM (https://www.omim.org/entry/620099 and https://omim.org/clinicalSynopsis/620099): both failed**
- Both returned HTTP 403 Forbidden. No entry text or clinical synopsis was retrieved.
- The OMIM definition is available through MedGen (item 1).

**6. Orphanet (https://www.orpha.net/en/disease/detail/1452): failed**
- HTTP 200, but the body is an anti-bot verification page ("Vérification de la connexion..."). No prevalence, ICD-10 code or gene list was retrieved.
- Retrying will hit the same challenge.

The HP results are in, with several zero hits that need the non-exact fallback. Next I'll run those fallbacks along with the new HP terms and the GO terms.

GO and the remaining HP fallbacks are done. Next are the CL and UBERON searches.

Most of the CL and UBERON queries came back. The "T cell" CL query failed with a socket hang up, which is transient, so I'll retry it once along with the NCIT, CHEBI and NCBITaxon searches.

Four NCIT terms and the CHEBI calcium(2+) query returned nothing exact. I'll run the last fallbacks, including the "Orthodontic Procedure" alternate label.

The fetched text was cut off before the discussion. I'll read the rest of the page using the offset.

**Source:** Beyltjens T, et al. "Heterozygous pathogenic variants involving CBFB cause a new skeletal disorder resembling cleidocranial dysplasia." J Med Genet 2023;60:498-504. doi:10.1136/jmg-2022-108739
**URLs read:** https://pmc.ncbi.nlm.nih.gov/articles/PMC10176335/ (first pass, then offset 39941 for the Discussion onward)

Note: the model-extracted summary in the first fetch contradicts the verbatim text (it says the abstract was absent and that only three variants were named). I relied on the verbatim text, which contains the abstract, Table 1, Table 2 and the full Discussion.

## 1. The five CBFB variants (transcript NM_022845.3, GRCh38)

| # | Family / subjects | c. (HGVS) | p. / RNA | Type | Inheritance (Table 1) | ACMG | gnomAD |
|---|---|---|---|---|---|---|---|
| 1 | I / S1 | c.78+1G>T | r.74_78del; p.(Cys25Tyrfs*2) | Splice donor (intron 1), frameshift | De novo (absent in both healthy parents) | Not given | Absent (ExAC, gnomAD, dbSNP) |
| 2 | II / S2 | c.283-1039_400-7568del (g.67065643_67074645del, ~9 kb) | r.283_399del; p.(Val95_Gln133del) | Intragenic deletion of exon 4, presumed in-frame | De novo (absent in parents) | Not given | Absent |
| 3 | III / S3, S4 | c.295_296dup | p.(Pro100Leufs*3) | 2-bp duplication, frameshift (exon 4) | S3 maternal (from S4); S4 unknown | Not given | Absent |
| 4 | IV / S5, S6 | c.247C>T | p.(Arg83*) | Nonsense (exon 3) | S5 maternal (from S6); S6 unknown | Not given | Absent |
| 5 | V / S7, S8 | c.283-2A>G | Not tested (no RNA) | Splice acceptor (intron 3) | S7 maternal (from S8); S8 unknown | Not given | Absent |

- No ACMG classification is given. Pathogenicity was assessed with MutationTaster, CADD, PolyPhen-2 and, for variant 5, SpliceAI-type scores (ADA and RF).
- The text states the splice variant c.283-2A>G "appeared to be inherited from the mother (subject 8)."
- The Discussion says all variants lie in the first four exons, which encode the RUNX-binding domain.

## 2. Functional work

- **Variant 1 (c.78+1G>T):** cDNA from proband and mother's blood shows an alternative splice donor, deletion of the last five nucleotides of exon 1 (r.74_78del), and a premature stop. The allele was amplified without an NMD inhibitor.
- **Variant 2 (exon 4 deletion):** RNA-seq of blood shows the in-frame r.283_399del. Overall CBFB expression did not differ from 145 controls (z=0.656; p=0.512). The authors infer the transcripts are "stable," with no significant NMD.
- **Variant 5 (c.283-2A>G):** RNA was not available, so its effect is unknown. The authors say it "most likely results in a shortened or absent protein" (Abstract).
- **Variants 3 and 4:** no RNA data reported. The Abstract says three variants (splice, nonsense, 2-bp duplication) "were shown to result in a premature stop codon," but only variant 1 was shown at RNA level in the text.
- Supplementary figures 1 and 2 hold the cDNA and RNA-seq data; I did not open them.

## 3. Per-patient phenotype (Table 1 and text)

Format: S1 / S2 / S3 / S4 / S5 / S6 / S7 / S8. "+" present, "–" absent, "NA" not available.

- **Clavicle anomalies:** bilateral clavicula bipartita (S1); unilateral bipartita plus contralateral hypoplasia (S2); unilateral bipartita (S3); bilateral aplasia (S4); bilateral bipartita (S5); normal clavicles (S6); unilateral bipartita (S7); NA (S8). **6 of 7 assessed.**
- **Large anterior fontanel (history):** –, –, NA, NA, +, –, + (8×3 cm), NA. **2 of 5 assessed.** The Discussion says delayed fontanel and suture closure occurred in S5 and S7.
- **Supernumerary teeth:** –, –, 4, NA, –, 13, –, –. **2 of 7 assessed** (S3 and S6).
- **Delayed tooth eruption:** –, delayed eruption of deciduous teeth, NA, NA, eruption failure of 5 deciduous teeth, –, –, –. **2 of 7 assessed** (S2 and S5).
- **Dental anomalies overall:** Table gives 4/7. The text says S1 had "mild enamel abnormalities" and S8's mother had dental problems leading to removal of all teeth, yet the Table shows "–" for both.
- **Stature:** height percentile 10th (S1, 97.5 cm at age 4), 50th–75th (S2), 75th–90th (S3, 172 cm), 50th–75th (S4, 168 cm), 75th–90th (S5), 25th–50th (S6, 165.1 cm), 50th–75th (S7), NA (S8). **No patient below the 3rd percentile.**
- **Developmental delay / learning / neurocognitive:** S1 "–" (psychomotor normal); S2 mild (motor and speech delay; average intelligence with language disorder); S5 mild (developmental and neurobehavioural concerns after head injury); S7 moderate (global delay, possible autism question). **3 of 6 assessed.**
- **Hearing:** bilateral sensorineural hearing loss in S5 (with chronic otitis media) and S6. **2 of 6 assessed.**
- **Other skeletal features:**
  - *Sloping/hypermobile shoulders:* S4 and S5 (Table, 2 of 7). The text also describes hypermobile shoulders in S2.
  - *Short distal phalanges:* S1, S2, S7 (3 of 3). S7 also has ballooned distal epiphyses.
  - *Retarded carpal ossification:* S1, S2, S7 (3 of 3).
  - *Pseudoepiphyses of metacarpals/metatarsals:* S1, S2, S6, S7 (4 of 5).
  - *Delayed pubic/ischial ossification:* S6 only (1 of 5). The pelvis radiographs for S1 and S5 were normal.
  - *Brachydactyly:* the authors do not use this term. Text-attributed digit findings are broad thumbs and clinodactyly (S4), and bilateral mild fifth-finger clinodactyly (S7).
  - *Other:* pes planus, genua valga and coxa valga (table cells are hard to assign), generalised osteopenia and DDH (S7), hypercalcaemia, nephrocalcinosis and CKD (S7), meningioma (S4), and cataracts (S7).
- **Denominators:** many features were not assessed (NA) for some patients, so counts are over assessed subjects only.

## 4. Authors' discussion: why CBFB differs from RUNX2

- The core argument is that CBFβ is a required cofactor for all RUNX proteins. The authors state: "This could be attributed to the disturbed interaction of CBFβ with the other RUNX proteins (RUNX1 and RUNX3)."
- They note that RUNX1 and RUNX3 have roles outside bone: RUNX1 in haematopoiesis, nociceptive neurons and CD8+ T-cell development. RUNX3 has roles in proprioceptive neurons, CD8+ T-cell development and chondrocyte maturation.
- Their reasoning: "It is however clear that the phenotype we observe in our patient cohort is different from classical RUNX2-related CCD, especially in terms of their normal stature and developmental delay."
- They also say: "Interestingly, developmental delay was noted in three patients, a feature that is usually not observed in RUNX2-related CCD."
- On mechanism, they say that "one could speculate that the variants in CBFB do not simply result in haploinsufficiency due to nonsense-mediated RNA decay (NMD)." They also raise a neomorphic (new function) effect of truncated protein. They say future functional studies are needed.
- **Comparison with 16q22.1 deletions including CBFB (8 published cases, Table 2):** growth <3rd percentile 6/8, developmental delay 8/8, no dental or clavicular anomalies. The authors note that CTCF was deleted in at least five of these, which may explain the neurodevelopmental features.
- **Conclusion:** the authors say the phenotype "is more extensive than classical RUNX2-related CCD."

## Key quotes (each under 125 characters)

- Abstract: "In each subject a heterozygous pathogenic variant in CBFB was detected"
- Abstract: "Normal stature and neurocognitive problems were however distinguishing features."
- Abstract: "This may explain the phenotypic differences between CBFB-related and RUNX2-related CCD."
- Discussion: "This could be attributed to the disturbed interaction of CBFβ with the other RUNX proteins (RUNX1 and RUNX3)."
- Discussion: "the variants in CBFB do not simply result in haploinsufficiency due to nonsense-mediated RNA decay"
- Discussion: "is different from classical RUNX2-related CCD, especially in terms of their normal stature and developmental delay."
- Results (exon 4 deletion): "suggesting that the transcripts carrying the CBFB r.283_399del deletion are stable"

All the requested lookups are done. Every ID and label below was seen in an API response. Where the query matched a synonym rather than a label, or only a partial match, the Note column says so.

**Caveat on the query strings:** the first CHEBI `calcium(2+)` search returned nothing because a bare `+` in a URL decodes to a space. The retry used `%28` and `%2B`, which worked.

## MONDO and HGNC

| Query | CURIE | Official label | Note |
|---|---|---|---|
| cleidocranial dysplasia | MONDO:0007340 | cleidocranial dysplasia 1 | Matched via exact synonym; the label is "1", not the bare query |
| cleidocranial dysplasia 2 | MONDO:0859307 | cleidocranial dysplasia 2 | Exact. Same ID for q=MONDO:0859307 and q=CBFB cleidocranial |
| CBFB cleidocranial (non-exact) | MEDGENCUI_C5774243 | CLEIDOCRANIAL DYSPLASIA 2 | Non-MONDO cross-reference seen in MedGen |
| CBFB (HGNC REST) | HGNC:1539 | core-binding factor subunit beta | Symbol CBFB, Entrez 865, Ensembl ENSG00000067955 |
| RUNX2 (HGNC REST) | HGNC:10472 | RUNX family transcription factor 2 | Symbol RUNX2, Entrez 860 |

## HP

| Query | CURIE | Official label | Note |
|---|---|---|---|
| Aplasia/Hypoplasia of the clavicles | HP:0006710 | Aplasia/Hypoplasia of the clavicles | Exact |
| Clavicular hypoplasia | HP:0000894 | Short clavicles | Matched via exact synonym |
| Aplastic clavicle | HP:0006660 | Aplastic clavicle | Exact |
| Delayed cranial suture closure | HP:0000270 | Delayed cranial suture closure | Exact |
| Large fontanelles | HP:0000239 | Large fontanelles | Exact |
| Wormian bones | HP:0002645 | Wormian bones | Exact |
| Supernumerary tooth | HP:0011069 | Supernumerary tooth | Exact |
| Delayed eruption of teeth | HP:0000684 | Delayed eruption of teeth | Exact |
| Delayed eruption of permanent teeth | HP:0000696 | Delayed eruption of permanent teeth | Exact |
| Persistence of primary teeth | HP:0006335 | Persistence of primary teeth | Exact |
| Frontal bossing | HP:0002007 | Frontal bossing | Exact |
| Hypertelorism | HP:0000316 | Hypertelorism | Exact |
| Brachycephaly | HP:0000248 | Brachycephaly | Exact |
| Short stature | HP:0004322 | Short stature | Exact |
| Delayed speech and language development | HP:0000750 | Delayed speech and language development | Exact |
| Global developmental delay | HP:0001263 | Global developmental delay | Exact |
| Intellectual disability | HP:0001249 | Intellectual disability | Exact |
| Cleft palate | HP:0000175 | Cleft palate | Exact |
| High palate | HP:0000218 | High palate | Exact |
| Narrow chest | HP:0000774 | Narrow chest | Exact |
| Brachydactyly | HP:0001156 | Brachydactyly | Exact |
| Hypoplasia of the pubic bone | NOT FOUND | (none exact) | Non-exact candidates: HP:0034708 "Superior pubic ramus hypoplasia"; HP:0008823 "Inferior pubic ramus hypoplasia". Neither is a clear match |
| Delayed pubic bone ossification | HP:0008788 | Delayed pubic bone ossification | Exact |
| Scoliosis | HP:0002650 | Scoliosis | Exact |
| Hearing impairment | HP:0000365 | Hearing impairment | Exact |
| Recurrent otitis media | HP:0000403 | Recurrent otitis media | Exact |
| Joint hypermobility | HP:0001382 | Joint hypermobility | Exact |
| Midface retrusion | HP:0011800 | Midface retrusion | Exact |
| Depressed nasal bridge | HP:0005280 | Depressed nasal bridge | Exact |
| Osteopenia | HP:0000938 | Osteopenia | Exact |
| Learning disability | NOT FOUND (exact) | (none) | Non-exact top hit is HP:0001328 "Specific learning disability", which is a weaker match. Also seen: HP:0002442 "Dyscalculia", HP:0010522 "Dyslexia" |
| Autosomal dominant inheritance | HP:0000006 | Autosomal dominant inheritance | Exact |
| Abnormality of the dentition | HP:0000164 | Abnormality of the dentition | Exact |
| Dental crowding | HP:0000678 | Dental crowding | Exact |
| Cone-shaped epiphyses of the phalanges of the hand | HP:0010230 | Cone-shaped epiphyses of the phalanges of the hand | Exact |
| Shoulder hypermobility | NOT FOUND | (none) | Non-exact top hit is HP:0430047 "Large joint hypermobility", which is broader |
| Open anterior fontanelle | NOT FOUND | (none) | Closest is HP:0004474 "Persistent open anterior fontanelle" (the alternate you listed); also HP:0000260 "Wide anterior fontanel" |
| Persistent open anterior fontanelle | HP:0004474 | Persistent open anterior fontanelle | Exact label |
| Patent cranial sutures | NOT FOUND | (none exact) | Closest is HP:0004492 "Widely patent fontanelles and sutures" |
| Short clavicles | HP:0000894 | Short clavicles | Exact |
| Pseudarthrosis of clavicle | HP:0006585 | Congenital pseudoarthrosis of the clavicle | Matched via exact synonym "Pseudoarthrosis of clavicle" |
| Hypoplastic frontal sinuses | HP:0002738 | Hypoplastic frontal sinuses | Exact |
| Sinusitis | HP:0000246 | Sinusitis | Exact |
| Dental caries | HP:0000670 | Carious teeth | Matched via exact synonym "Dental caries" |

## GO

| Query | CURIE | Official label | Note |
|---|---|---|---|
| ossification | GO:0001503 | ossification | Exact |
| osteoblast differentiation | GO:0001649 | osteoblast differentiation | Exact |
| intramembranous ossification | GO:0001957 | intramembranous ossification | Exact |
| endochondral ossification | GO:0001958 | endochondral ossification | Exact |
| chondrocyte differentiation | GO:0002062 | chondrocyte differentiation | Exact |
| regulation of transcription by RNA polymerase II | GO:0006357 | regulation of transcription by RNA polymerase II | Exact |
| core-binding factor complex | GO:0016513 | core-binding factor complex | Exact |
| nucleus | GO:0005634 | nucleus | Exact |
| cytoplasm | GO:0005737 | cytoplasm | Exact |
| odontogenesis | GO:0042476 | odontogenesis | Exact |
| skeletal system development | GO:0001501 | skeletal system development | Exact |

## CL

| Query | CURIE | Official label | Note |
|---|---|---|---|
| osteoblast | CL:0000062 | osteoblast | Exact |
| chondrocyte | CL:0000138 | chondrocyte | Exact |
| hypertrophic chondrocyte | CL:0000743 | hypertrophic chondrocyte | Exact |
| odontoblast | CL:0000060 | odontoblast | Exact |
| ameloblast | CL:0000059 | ameloblast | Exact |
| mesenchymal stem cell | CL:0000134 | mesenchymal stem cell | Exact |
| osteoclast | CL:0000092 | osteoclast | Exact |
| T cell | CL:0000084 | T cell | Exact (the first attempt hit a transient socket error and the retry succeeded) |
| hematopoietic stem cell | CL:0000037 | hematopoietic stem cell | Exact |
| osteocyte | CL:0000137 | osteocyte | Exact |

## UBERON

| Query | CURIE | Official label | Note |
|---|---|---|---|
| clavicle bone | UBERON:0001105 | clavicle bone | Exact |
| skull | UBERON:0003129 | skull | Exact |
| anterior fontanel | UBERON:0002510 | anterior fontanel | Exact |
| cranial suture | UBERON:0003685 | cranial suture | Exact |
| tooth | UBERON:0001091 | calcareous tooth | Matched via exact synonym "tooth". Not a general tooth term, so use with care |
| pubic bone | UBERON:0001275 | pubis | Matched via synonym "pubic bone" |
| jaw skeleton | UBERON:0001708 | jaw skeleton | Exact |
| mandible | UBERON:0001684 | mandible | Exact |
| rib | UBERON:0002228 | rib | Exact |
| vertebral column | UBERON:0001130 | vertebral column | Exact |
| calvaria | UBERON:0004339 | vault of skull | Matched via exact synonym "calvaria" |
| hand | UBERON:0002398 | manus | Matched via exact synonym "hand" |

## NCIT

| Query | CURIE | Official label | Note |
|---|---|---|---|
| Genetic Counseling | NCIT:C15240 | Genetic Counseling | Exact |
| Orthodontic Therapy | NOT FOUND | (none) | Exact and "Orthodontic Procedure" both returned nothing; non-exact top hit NCIT:C63718 "Dental Implant" is not a match |
| Tooth Extraction | NCIT:C51770 | Extraction of Tooth | Matched via exact synonym "Tooth Extraction" |
| Dental Implant | NCIT:C63718 | Dental Implant | Exact |
| Hearing Aid | NCIT:C183182 | Hearing Aid | Exact |
| Calcium | NCIT:C331 | Calcium | Exact |
| Vitamin D | NCIT:C941 | D Vitamin | Matched via exact synonym "Vitamin D". NCIT:C29029 "Ergocalciferol" also carries that synonym |
| Physical Therapy | NCIT:C15302 | Physical Therapy | Exact |
| Speech Therapy | NOT FOUND | (none exact) | Top non-exact hit NCIT:C19177 "Speech Therapist" is a person concept, not the therapy |
| Orthognathic Surgery | NOT FOUND | (none) | Nothing returned, exact or non-exact |
| Cranioplasty | NOT FOUND | (none) | Nothing returned, exact or non-exact |

## CHEBI

| Query | CURIE | Official label | Note |
|---|---|---|---|
| calcium(2+) | CHEBI:29108 | calcium(2+) | Exact label; the exact search needed the encoding noted above |
| vitamin D | CHEBI:27300 | vitamin D | Exact |
| calcitriol | CHEBI:17823 | calcitriol | Exact |

## NCBITaxon

| Query | CURIE | Official label | Note |
|---|---|---|---|
| Homo sapiens | NCBITaxon:9606 | Homo sapiens | Exact |
| Mus musculus | NCBITaxon:10090 | Mus musculus | Exact |
| Danio rerio | NCBITaxon:7955 | Danio rerio | Exact |

## Fetched URLs

All OLS4 queries followed the pattern `https://www.ebi.ac.uk/ols4/api/search?q=<label>&ontology=<ont>&exact=true&rows=3`, with fallbacks dropping `exact=true`. Two extra MONDO URLs were used: `q=MONDO:0859307` and `q=CBFB%20cleidocranial`. The HGNC REST calls were `https://rest.genenames.org/fetch/symbol/CBFB` and `.../RUNX2`.

All sources are in; writing up the report now.

# CBFB-Related Cleidocranial Dysplasia (Cleidocranial Dysplasia 2, CLCD2/CCD2): research report

**Scope and interpretation.** This report covers **MONDO:0859307 (cleidocranial dysplasia 2)** / OMIM 620099, which is caused by heterozygous pathogenic variants in **CBFB**. CBFB is HGNC:1539 (core-binding factor subunit beta), Entrez Gene 865, at 16q22.1. This is a different condition from classic cleidocranial dysplasia 1 (CCD1). CCD1 is caused by RUNX2, HGNC:10472 (RUNX family transcription factor 2), and maps to MONDO:0007340 (cleidocranial dysplasia 1) / OMIM 119600. Where this report uses RUNX2-CCD data for context, it says so.

**Method limitations.** PubMed, OMIM, Orphanet and NCBI Gene pages blocked automated access during this run. Abstracts came through Europe PMC and PMC full texts. Most of those sources are not cleared for long verbatim quotation, so the direct quotes below are short sentence fragments (≤125 characters), and longer abstract content is paraphrased and labelled as such. Ontology IDs were checked against EBI OLS4 and HGNC REST in this session.

**Evidence base.** The literature on this disease is very small:
- One defining cohort: Beyltjens et al. 2023, 8 people from 5 families.
- One later family report: Pagnamenta et al. 2025.
- Earlier reports of 16q22 deletions that include CBFB.
- Mouse genetics.

Many template sections therefore have no disease-specific data, and those sections say so.

---

## 1. Disease Information

**Overview.** CLCD2 is an autosomal dominant skeletal dysplasia caused by heterozygous variants in **CBFB**. CBFB encodes the non-DNA-binding β subunit of the core-binding factor (CBF) complex that it forms with RUNX1, RUNX2 and RUNX3. MedGen paraphrases OMIM's description as follows:
- clavicular anomalies range from unilateral "clavicula bipartita" to bilateral clavicular aplasia, together with dental anomalies;
- skull findings, delayed bone age and short distal phalanges also occur;
- phenotypic variability, including within families, has been observed.

Source: [MedGen C5774243](https://ncbi.nlm.nih.gov/medgen/C5774243).

The defining paper reported:
- "In each subject a heterozygous pathogenic variant in CBFB was detected"
- no RUNX2 alteration was found;
- "Normal stature and neurocognitive problems were however distinguishing features."

Source: Beyltjens et al., *J Med Genet* 2023;60(5):498–504, **PMID 36241386**, PMC10176335, doi:10.1136/jmg-2022-108739.

**Identifiers**

| Resource | ID |
|---|---|
| MONDO | MONDO:0859307 (cleidocranial dysplasia 2), verified via OLS4 |
| OMIM (phenotype) | 620099; CBFB gene OMIM 121360 (via PanelApp / OMIM CCD entry) |
| MedGen | C5774243 (UID 1824016) |
| Orphanet | No CLCD2-specific ORPHA code found on MedGen. The umbrella entry is ORPHA:1452 (cleidocranial dysplasia) ([PhenoDis](https://iegext02.helmholtz-munich.de/phenodis/disease/show/805)) |
| ICD-10 | Q74.0 (umbrella code for CCD; [PhenoDis](https://iegext02.helmholtz-munich.de/phenodis/disease/show/805)) |
| ICD-11 / MeSH | Not retrieved in this session. No CLCD2-specific code is known to exist; MeSH "Cleidocranial Dysplasia" is the umbrella heading, but its ID was not verified |
| Gene–disease validity | GenCC: ClinGen **Definitive** (AD); Labcorp/Invitae Strong; G2P Moderate; Ambry Limited ([GenCC](https://thegencc.org/genes/HGNC:1539/disease)). Genomics England PanelApp: **Green** (high evidence), monoallelic, penetrance "Complete" ([PanelApp 309](https://panelapp.genomicsengland.co.uk/panels/309/gene/CBFB/)) |

**Synonyms:** cleidocranial dysplasia 2; CLCD2; CCD2; CBFB-related cleidocranial dysplasia; "a new skeletal disorder resembling cleidocranial dysplasia" (Beyltjens, PMID 36241386).

**Data source type.** All knowledge is aggregated from individual patient case reports and small case series, plus curated resources (OMIM, MedGen, GenCC, PanelApp). No EHR or registry data exist.

---

## 2. Etiology

- **Causal factors.** The disease is purely genetic: heterozygous germline loss-of-function-type variants or structural variants in CBFB (PMID 36241386; Pagnamenta et al., *Clin Genet* 2025;108(1):86–91, **PMID 39894570**, PMC12136864).
- **Genetic risk factors.** Having an affected parent gives a 50% transmission risk under AD inheritance. In the Beyltjens cohort, 3 of 5 families showed maternal transmission and 2 had de novo variants (PMID 36241386). No susceptibility loci, GWAS signals or modifier genes have been reported.
- **Environmental risk factors.** None known. Not applicable for a monogenic developmental disorder.
- **Protective factors.** None reported, genetic or environmental.
- **Gene–environment interactions.** None reported. CTD and GWAS Catalog have no disease-specific entries (not searched in depth, given the monogenic nature).

---

## 3. Phenotypes

Frequencies come from Beyltjens et al. (PMID 36241386, Table 1, n=8). Denominators count only the patients who were assessed. Pagnamenta et al. (PMID 39894570) add a mother and daughter. HPO IDs were verified via OLS4. The MedGen/OMIM HPO list for CLCD2 includes: aplastic clavicle, congenital pseudoarthrosis/hypoplasia of clavicle, down-sloping shoulder, wide anterior fontanel, delayed pubic bone ossification, supernumerary tooth, late eruption of deciduous tooth, prominent forehead, pointed chin, hypoplasia of the maxilla, plagiocephaly, osteopenia, global developmental delay, decreased hearing, pediatric failure to thrive, hypoplasia of distal phalanx of hand, delayed carpal ossification, broad thumbs, coxa valga, knee valgus and pes planus ([MedGen](https://ncbi.nlm.nih.gov/medgen/C5774243)).

| Phenotype (type) | HPO term | Frequency | Onset / course / notes |
|---|---|---|---|
| Clavicle anomalies: bipartite clavicle, hypoplasia, aplasia (sign) | HP:0006710 (Aplasia/Hypoplasia of the clavicles); HP:0006660 (Aplastic clavicle); HP:0000894 (Short clavicles); HP:0006585 (Congenital pseudoarthrosis of the clavicle) | 6/7 (bilateral bipartita ×2, unilateral bipartita ×3 [one with contralateral hypoplasia], bilateral aplasia ×1) | Congenital and stable. One proband had a clavicle fracture at 8 weeks that later became a mid-clavicular pseudoarthrosis, with marked shoulder approximation at 16 years (PMID 39894570). Intrafamilial variability: the mother in family IV and the mother in Pagnamenta had normal clavicles |
| Large or wide anterior fontanelle; delayed suture closure (sign) | HP:0000239 (Large fontanelles); HP:0000260 (Wide anterior fontanel); HP:0000270 (Delayed cranial suture closure); HP:0004474 (Persistent open anterior fontanelle) | 2/5 in Beyltjens; present in both Pagnamenta patients | Congenital/infancy |
| Supernumerary teeth (sign) | HP:0011069 (Supernumerary tooth) | 2/7 (4 and 13 extra teeth); present in both Pagnamenta patients | Childhood–adolescence. Needed extractions in the Pagnamenta patients |
| Delayed or failed tooth eruption (sign) | HP:0000684 (Delayed eruption of teeth); HP:0000696 (Delayed eruption of permanent teeth); HP:0006335 (Persistence of primary teeth) | 2/7; the Pagnamenta mother had impacted upper central incisors | Childhood |
| Any dental anomaly | HP:0000164 (Abnormality of the dentition) | 4/7 | Variable |
| Short distal phalanges / hypoplastic terminal phalanges | Not looked up; MedGen lists "Hypoplasia of distal phalanx of hand" | 3/3 assessed | Radiographic |
| Delayed carpal ossification (delayed bone age) | Not looked up | 3/3 assessed | Radiographic, childhood |
| Pseudoepiphyses of metacarpals/metatarsals | Not looked up | 4/5 assessed; also in the Pagnamenta proband (first metacarpal) | Radiographic |
| Delayed pubic/ischial ossification | HP:0008788 (Delayed pubic bone ossification) | 1/5 | Radiographic. Far less frequent than in RUNX2-CCD |
| Sloping or hypermobile shoulders | HP:0001382 (Joint hypermobility). No exact term for "shoulder hypermobility" was found | 2–3/7 | Congenital |
| Developmental delay: motor, speech, global (behavioral/neurodevelopmental) | HP:0001263 (Global developmental delay); HP:0000750 (Delayed speech and language development) | 3/6 (mild ×2, moderate ×1; one possible autism question) | Childhood. "developmental delay was noted in three patients, a feature that is usually not observed in RUNX2-related CCD" (PMID 36241386). The Pagnamenta patients did *not* have this beyond slightly delayed early motor development (PMID 39894570) |
| Hearing loss: sensorineural, with chronic otitis media in one patient | HP:0000365 (Hearing impairment); HP:0000403 (Recurrent otitis media) | 2/6 sensorineural hearing loss; recurrent otitis media in the Pagnamenta mother | Childhood–adult |
| Scoliosis | HP:0002650 (Scoliosis) | Pagnamenta mother (mild) | Adult |
| Osteopenia | HP:0000938 (Osteopenia) | 1 patient (S7) | — |
| Stature (a *negative* feature, unlike RUNX2-CCD) | Short stature HP:0004322 is typically **absent** | 0/7 below the 3rd percentile. Pagnamenta final heights were around the 50th centile | Pagnamenta: "our patients were of normal stature" |
| Other single-patient findings (relationship uncertain) | Not looked up | Pes planus, genu valgum, coxa valga, broad thumbs, clinodactyly, DDH, hypercalcaemia/nephrocalcinosis/CKD (S7), cataracts (S7), meningioma (S4) | Uncertain |

**Quality of life.** No CLCD2-specific QoL data exist. In CCD generally, dental burden (supernumerary and impacted teeth, malocclusion) drives oral-health-related QoL. An unpublished 2025 University of Maryland thesis found that patients with posterior crossbite had worse OHIP physical-pain scores (p=0.015) ([UMB archive](https://archive.hshsl.umaryland.edu/items/4265f24f-3203-42c1-b38b-3990bbeed1ae)). A CCD natural-history study is registered as [NCT05368064](https://clinicaltrials.gov/study/NCT05368064). In CLCD2, developmental delay and hearing loss probably add burden beyond what is seen in RUNX2-CCD. This is an inference, not measured.

---

## 4. Genetic/Molecular Information

**Causal gene.** CBFB, HGNC:1539, 16q22.1, Entrez 865, Ensembl ENSG00000067955 (HGNC REST). Reference transcript used in the literature: NM_022845.3. The protein (UniProt Q13951) is a small, roughly 182-aa regulatory subunit that heterodimerises with RUNX proteins and allosterically increases their DNA binding ([PubChem/UniProt summary](https://pubchem.ncbi.nlm.nih.gov/protein/Q13951)).

**Reported pathogenic variants** (all heterozygous, all germline, all absent from gnomAD/ExAC/dbSNP):

| # | Variant (NM_022845.3) | Type | Consequence | Origin | Source |
|---|---|---|---|---|---|
| 1 | c.78+1G>T | Splice donor | r.74_78del, p.(Cys25Tyrfs*2); shown on cDNA | De novo | PMID 36241386 |
| 2 | c.283-1039_400-7568del (~9 kb; g.67065643_67074645del) | Intragenic deletion of exon 4 | In-frame r.283_399del, p.(Val95_Gln133del). RNA-seq showed normal overall CBFB expression (z=0.656), so the transcript is stable and not degraded by NMD | De novo | PMID 36241386 |
| 3 | c.295_296dup | 2-bp duplication | p.(Pro100Leufs*3) | Maternal | PMID 36241386 |
| 4 | c.247C>T | Nonsense | p.(Arg83*) | Maternal | PMID 36241386 |
| 5 | c.283-2A>G | Splice acceptor | Not tested; predicted to give an aberrant or absent protein | Maternal | PMID 36241386 |
| 6 | NC_000016.10:g.67026846_67030652delins67028156_67028717inv | Complex deletion–inversion–deletion (1310 bp and 1935 bp deletions around a 562 bp inversion) that removes exons 1–2 | Presumed loss of function. ACMG Pathogenic (PVS1, PM2, PP4) | Maternal | PMID 39894570 |

- **Location.** "All variants lie in the first four exons, which encode the RUNX-binding domain" (paraphrase of the Beyltjens discussion).
- **Variant classification.** Beyltjens did not assign ACMG classes; they relied on in-silico tools. Pagnamenta's SV was classified Pathogenic. No ClinVar review was retrieved in this session.
- **Functional consequence.** The variants are presumed to cause loss of function or haploinsufficiency. The authors caution "the variants in CBFB do not simply result in haploinsufficiency due to nonsense-mediated RNA decay" and raise the possibility of a neomorphic or dominant-negative truncated protein. This is unproven (PMID 36241386).
- **Chromosomal abnormalities / contiguous deletions.**
  - Interstitial 16q21q22 or 16q22.1 deletions that include CBFB cause large fontanelles and delayed cranial ossification.
  - Goto et al. 2004 (*Congenit Anom* 44:225–229, **PMID 15566413**) paraphrased: a small 16q22.1 deletion that included CBFB caused a wide fontanelle, Wormian bones, distal phalanx hypoplasia and short clavicles. The authors proposed CBFB haploinsufficiency as the cause of large fontanelles.
  - Khan et al. 2006 (*Am J Med Genet A* 140:2349–54, **PMID 17022082**) paraphrased: delayed cranial ossification, cleft palate, congenital heart anomalies and feeding difficulties, with a favourable outcome.
  - Beyltjens's review of 8 published 16q22.1 deletions found growth below the 3rd percentile in 6/8, developmental delay in 8/8, and no dental or clavicular anomalies. CTCF was co-deleted in at least 5, which the authors suggest explains the neurodevelopmental features.
- **Structural-variant detection.** The Pagnamenta SV was missed by array-CGH and by the Canvas caller on WGS, and was found only on manual review (PMID 39894570).
- **Somatic CBFB (distinct entity).** inv(16)(p13q22) creates a CBFB::MYH11 fusion in AML (M4Eo) ([UniProt summary via PubChem](https://pubchem.ncbi.nlm.nih.gov/protein/Q13951)). This is unrelated to CLCD2, which involves germline variants only.
- **Modifier genes / epigenetics.** None reported.

---

## 5. Environmental Information

Not applicable. No environmental, lifestyle or infectious contributors are known or plausible for this monogenic congenital skeletal disorder. No CTD entries were searched beyond this conclusion.

---

## 6. Mechanism / Pathophysiology

**Causal chain** (human genetics plus mouse/in-vitro evidence; inferred steps are marked):

1. A heterozygous germline CBFB truncating, splice or intragenic deletion variant in the RUNX-binding exons 1–4 **leads to** reduced functional CBFβ protein, through haploinsufficiency or possibly a truncated neomorphic product. *(Human: PMID 36241386, 39894570; the exact dosage effect is not demonstrated in patient cells.)*
2. Reduced CBFβ **results in** less efficient DNA binding by RUNX2–CBFβ heterodimers and in less stable RUNX2 protein. *(Mouse/in vitro: "Cbfbeta was necessary for the efficient DNA binding of Runx2", Yoshida et al. 2002, PMID 12434152. Cbfb stabilises Runx family proteins: Qin et al. 2015, PMID 25262822.)*
3. Lower RUNX2 transcriptional output **leads to** impaired osteoblast differentiation (GO:0001649) in calvarial and clavicular mesenchyme, and so to defective intramembranous ossification (GO:0001957). *(Mouse: Cbfb hypomorph shows delayed intramembranous and endochondral ossification, Kundu et al. 2002, PMID 12434156. Osteoblast-lineage deletion recapitulates CCD, Chen et al. 2014, PMID 24850862.)*
4. Defective intramembranous ossification **results in** the clinical signs: clavicle hypoplasia, aplasia or bipartition; large or persistent fontanelles; delayed suture closure; Wormian bones.
5. **Branch A (teeth).** CBFβ/RUNX2 deficiency in dental mesenchyme and odontoblasts disrupts odontogenesis (GO:0042476) and tooth eruption, which **results in** supernumerary, impacted and late-erupting teeth. *(Mouse: Osterix-Cre Cbfb deletion causes abnormal teeth, PMID 24850862. Human-specific mechanism inferred.)*
6. **Branch B (growth plate / endochondral bone).** In chondrocytes, CBFβ controls the balance between proliferation and differentiation through Ihh and PTHrP-receptor signalling (*mouse: Tian et al. 2014, PMID 24821091*; Wu et al. 2014, PMID 25170300). Deficiency **leads to** delayed carpal and pubic ossification, pseudoepiphyses and short distal phalanges. Human stature is preserved, which suggests heterozygous loss is tolerated at the growth plate. *(Inferred.)*
7. **Branch C (non-skeletal; hypothesis).** CBFβ is also the obligate partner of RUNX1 and RUNX3, which act in nociceptive and proprioceptive neurons and in haematopoiesis/T cells. Impaired RUNX1/RUNX3 function **may explain** the developmental delay and hearing loss in CLCD2 ("This could be attributed to the disturbed interaction of CBFβ with the other RUNX proteins (RUNX1 and RUNX3)", PMID 36241386). *Speculative; not demonstrated.*

**Checklist detail**
- **Molecular pathway:** RUNX–CBFβ transcriptional complex (GO:0016513, core-binding factor complex); regulation of transcription by RNA polymerase II (GO:0006357); Ihh–PTHrP feedback loop in the growth plate (mouse, PMID 24821091). Mouse data suggest site-specific dosage requirements: Cbfb2⁻/⁻ mice have rib defects that Runx2⁺/⁻ mice lack, and calvarial Runx2 stability depends less on Cbfb than limb Runx2 stability (Jiang et al. 2022, **PMID 36362086**).
- **Cellular processes:** osteoblast differentiation (GO:0001649); chondrocyte differentiation (GO:0002062); intramembranous ossification (GO:0001957); endochondral ossification (GO:0001958); odontogenesis (GO:0042476); skeletal system development (GO:0001501).
- **Cell types:** CL:0000062 (osteoblast); CL:0000134 (mesenchymal stem cell) for progenitors; CL:0000138 (chondrocyte); CL:0000743 (hypertrophic chondrocyte); CL:0000060 (odontoblast). Haematopoietic/T-cell roles of CBFβ (CL:0000037 hematopoietic stem cell, CL:0000084 T cell) are relevant to gene biology but have no shown phenotype in CLCD2.
- **Protein dysfunction:** loss of the RUNX-binding β subunit, which normally enhances RUNX DNA binding allosterically and protects RUNX from ubiquitin-mediated degradation (PMID 25262822).
- **Metabolic, immune, tissue-damage and epigenetic changes:** none reported. One patient had hypercalcaemia and nephrocalcinosis, of uncertain relation (PMID 36241386).
- **Omics / single-cell / CRISPR screens:** none disease-specific. Blood RNA-seq was used only diagnostically, for the exon 4 deletion (PMID 36241386).

---

## 7. Anatomical Structures Affected

- **Primary structures** (skeletal system, membranous bone):
  - UBERON:0001105 (clavicle bone)
  - UBERON:0003129 (skull) / UBERON:0004339 (vault of skull)
  - UBERON:0002510 (anterior fontanel)
  - UBERON:0003685 (cranial suture)
  - Teeth: UBERON:0001091 (calcareous tooth) / UBERON:0001708 (jaw skeleton)
- **Secondary structures:**
  - UBERON:0002398 (manus): distal phalanges, carpals, metacarpal pseudoepiphyses
  - UBERON:0001275 (pubis)
  - UBERON:0001130 (vertebral column): scoliosis in one patient
  - Ear / auditory system (hearing loss; UBERON term not looked up)
  - Nervous system: developmental delay
- **Tissue and cell level:** bone and cartilage connective tissue; dental mesenchyme. Osteoblasts, chondrocytes and odontoblasts (CL IDs in §6).
- **Subcellular:** CBFβ acts in the GO:0005634 (nucleus) as part of GO:0016513 (core-binding factor complex). It is also present in the GO:0005737 (cytoplasm) (general CBFβ biology, not disease-specific).
- **Lateralisation:** clavicle defects can be unilateral or bilateral and asymmetric. For example, one patient had a bipartite clavicle on one side and a hypoplastic one on the other (PMID 36241386).

---

## 8. Temporal Development

- **Onset:** congenital. The skeletal defects are present at birth (large fontanelle, clavicle defect). Dental anomalies show up in childhood as eruption fails; developmental delay shows up in early childhood.
- **Course:** a stable, non-progressive developmental skeletal disorder that lasts for life. Dental problems build up through childhood and adolescence, and degenerative spinal changes and scoliosis may appear in adults (Pagnamenta mother, PMID 39894570). No staging system exists and remission does not occur.
- **Critical windows:** primary and mixed dentition (roughly age 5–15) for timed extraction of supernumerary teeth and orthodontic/surgical exposure of impacted teeth. This is extrapolated from RUNX2-CCD dental management ([GeneReviews NBK1513](https://www.ncbi.nlm.nih.gov/books/NBK1513/)). Early childhood is the window for developmental and hearing intervention.

---

## 9. Inheritance and Population

- **Inheritance:** autosomal dominant (HP:0000006 (Autosomal dominant inheritance)), per GenCC and PanelApp.
- **Origin of variants:** de novo in 2/5 Beyltjens families; maternally inherited in 3/5, plus the Pagnamenta family.
- **Penetrance:** PanelApp records it as complete. Expressivity is clearly **variable**, including within families: transmitting mothers had milder or absent clavicle involvement (PMID 36241386, 39894570).
- **Anticipation:** none (not a repeat disorder).
- **Germline mosaicism:** not reported.
- **Founder effects / consanguinity:** none reported.
- **Prevalence:** unknown, ultra-rare (~10 reported individuals). For context, all-cause CCD is estimated at ~1 per million ([MedlinePlus](https://medlineplus.gov/genetics/condition/cleidocranial-dysplasia)), and RUNX2 variants are not found in roughly 30% of clinically diagnosed CCD ([MedlinePlus/GHR](https://ghr.nlm.nih.gov/condition/cleidocranial-dysplasia)). CBFB explains some unknown fraction of that RUNX2-negative group.
- **Demographics:** reported families come from Europe and North America (Belgium-led GeneMatcher cohort; UK). Too few individuals to describe sex ratio, ethnicity or geography. No carrier frequency applies; all reported variants are absent from gnomAD.

---

## 10. Diagnostics

- **Clinical and radiographic assessment** (findings that should prompt testing): skull radiographs (open fontanelles, Wormian bones); chest/clavicle radiographs (bipartite, hypoplastic or absent clavicles); dental panoramic radiograph (supernumerary and impacted teeth); hand radiograph (short distal phalanges, pseudoepiphyses, delayed carpal age); pelvis (pubic ossification).
- **Laboratory tests and biomarkers:** none specific.
- **Genetic testing:**
  - Test for RUNX2 first or in parallel. CBFB should be on any CCD or skeletal dysplasia panel; it is on the Genomics England skeletal dysplasia panel as Green.
  - Use exome or genome sequencing with CNV/SV analysis.
  - Two of the six known variants are intragenic structural variants: a ~9 kb exon 4 deletion and a complex deletion–inversion. Pagnamenta showed this kind of SV can be missed by array-CGH and standard WGS SV callers, so manual review of read alignments or long-read sequencing is recommended in RUNX2-negative CCD (PMID 39894570).
  - RNA analysis (cDNA or blood RNA-seq) helps confirm splice effects (PMID 36241386).
  - Chromosomal microarray detects larger 16q22 deletions (PMID 15566413, 17022082).
- **Clinical criteria:** no formal criteria exist for CLCD2. Diagnosis rests on CCD-like features plus a pathogenic CBFB variant.
- **Differential diagnosis:**
  - RUNX2-related CCD: typically short stature, normal development, more consistent dental findings and frequent pubic ossification defects.
  - 16q22.1 contiguous deletion syndrome: growth failure, developmental delay, cleft palate, heart defects.
  - Other conditions in the CCD differential, such as pycnodysostosis, mandibuloacral dysplasia and Yunis–Varón syndrome. These are general CCD differentials and were not retrieved in this session.
- **Screening:** no newborn or population screening. Cascade testing of relatives is appropriate, since asymptomatic or mildly affected carrier parents occur.

---

## 11. Outcome/Prognosis

- **Survival:** no data. No disease-related mortality has been reported, and life expectancy is presumed normal, as in RUNX2-CCD (inference).
- **Morbidity:** dental morbidity (multiple extractions and surgeries); clavicle fracture or pseudoarthrosis; hearing loss (2/6); developmental delay or learning problems (3/6); degenerative spine changes in adulthood.
- **Prognostic factors:** none established. Single patients had chronic kidney disease or meningioma, but a link to the disease is unproven.

---

## 12. Treatment

No disease-specific trials, drugs, gene therapy or pharmacogenomics exist. Management is symptomatic and follows general CCD practice ([GeneReviews NBK1513](https://www.ncbi.nlm.nih.gov/books/NBK1513/)):

- **Dental care:**
  - removal of supernumerary teeth: NCIT:C51770 (Extraction of Tooth);
  - surgical exposure with orthodontic traction of impacted teeth. A systematic review found the combined surgical–orthodontic approach effective in CCD (cited in the search summary; [PMC8709258](https://pmc.ncbi.nlm.nih.gov/articles/PMC8709258));
  - prosthetic replacement: NCIT:C63718 (Dental Implant).
  - No NCIT term was found for orthodontic therapy or orthognathic surgery.
- **Hearing:** audiology surveillance; NCIT:C183182 (Hearing Aid) as needed. GeneReviews (2009 version) advised monitoring for hearing loss, sinus and ear infections and osteoporosis in CCD.
- **Development:** early intervention, NCIT:C15302 (Physical Therapy), and speech or educational support. This is particularly relevant in CLCD2 given developmental delay in 3/6.
- **Bone health:** in CCD generally, osteopenia is managed with NCIT:C331 (Calcium) and NCIT:C941 (D Vitamin) supplementation, which is general practice and not CLCD2-specific. CHEBI: CHEBI:29108 (calcium(2+)), CHEBI:27300 (vitamin D).
- **Head protection:** helmet protection while fontanelles stay open is common CCD advice but was not retrieved in this session.
- **Experimental:** none. NCT05368064 is an observational CCD natural-history study, not an interventional trial.

---

## 13. Prevention

- **Primary prevention:** not applicable, apart from reproductive options.
- **Genetic counseling** (NCIT:C15240 (Genetic Counseling)): each child of an affected person has a 50% risk of inheriting the variant. Expressivity is variable, so a mildly affected parent may carry the variant without knowing it, and parents should be tested (PMID 36241386, 39894570). Prenatal or preimplantation testing is possible once the familial variant is known (general practice).
- **Tertiary prevention:** dental surveillance from early childhood, audiology, developmental screening and bone-density assessment, all extrapolated from CCD guidance.
- **Vaccines, public health and behavioural measures:** not applicable.

---

## 14. Other Species / Natural Disease

No naturally occurring CBFB-related disease has been found in animals (OMIA not queried successfully; no reports found in searches). CBFB is highly conserved across vertebrates. Mouse and zebrafish orthologs exist (NCBITaxon:10090 (Mus musculus); NCBITaxon:7955 (Danio rerio)), but ortholog Gene IDs were not retrieved in this session. Zoonotic potential is not applicable.

---

## 15. Model Organisms (mouse, NCBITaxon:10090 (Mus musculus))

| Model | Phenotype | Recapitulation | Source |
|---|---|---|---|
| Cbfb-null with hematopoietic rescue | Survives to birth; delayed bone formation; Cbfβ is required for efficient Runx2 DNA binding | Ossification defect | Yoshida 2002, PMID 12434152 |
| Cbfb-null, hematopoiesis rescued | Dies at birth with severe skeletal defects | Severe (null) | Miller 2002, PMID 12434155 |
| Cbfb-GFP knock-in (hypomorph) | Delayed endochondral and intramembranous ossification; functional interaction with Runx2 | Milder than Runx2 null | Kundu 2002, PMID 12434156 |
| Osterix-Cre (Sp7) conditional | "severe craniofacial dysplasia, skeletal dysplasia, abnormal teeth"; hypoplastic or aplastic clavicles, open fontanelles, short stature | **Best CCD phenocopy** | Chen 2014, PMID 24850862 |
| Prx1-Cre mesenchymal conditional | Dwarfism, enlarged fontanelles, absent clavicles; Ihh/PTHrP imbalance | Clavicle and cranial features | Tian 2014, PMID 24821091 |
| Col2a1-Cre chondrocyte conditional | Dwarfism, delayed ossification, growth plate defects; no supernumerary teeth | Endochondral component only | Wu 2014, PMID 25170300 |
| Dermo1-Cre conditional | Impaired skeletal development; Cbfb stabilises Runx proteins | Mechanistic | Qin 2015, PMID 25262822 |
| Cbfb2⁻/⁻ (isoform-specific) vs Runx2⁺/⁻ | Rib defects only in Cbfb2⁻/⁻; site-specific dosage needs | Mechanistic | Jiang 2022, PMID 36362086 |

**Limitations of these models:**
- All CCD-like phenotypes need homozygous or conditional loss. No heterozygous Cbfb⁺/⁻ mouse has been shown here to reproduce the human heterozygous phenotype.
- Developmental delay and hearing loss have not been modelled.
- No CBFB patient iPSC, organoid or zebrafish models were found.
- Resources: MGI/IMSR, e.g. [MGI allele record](https://www.informatics.jax.org/allele/genoview/MGI:8248845) (not reviewed in detail).

---

### Key references (PMIDs)
- 36241386 – Beyltjens et al., *J Med Genet* 2023 (defining cohort)
- 39894570 – Pagnamenta et al., *Clin Genet* 2025 (cryptic SV)
- 15566413 – Goto et al., *Congenit Anom* 2004 (16q22.1 deletion, large fontanelles)
- 17022082 – Khan et al., *Am J Med Genet A* 2006 (16q21q22 deletion)
- 12434152 / 12434155 / 12434156 – Yoshida / Miller / Kundu, *Nat Genet* 2002 (Cbfb mouse models)
- 24850862 – Chen et al., *PNAS* 2014
- 24821091 – Tian et al., *JBMR* 2014
- 25170300 – Wu et al., *Int J Biol Sci* 2014
- 25262822 – Qin et al., *JBMR* 2015
- 36362086 – Jiang et al., *IJMS* 2022

Databases: [MedGen C5774243](https://ncbi.nlm.nih.gov/medgen/C5774243); [GenCC CBFB](https://thegencc.org/genes/HGNC:1539/disease); [PanelApp CBFB](https://panelapp.genomicsengland.co.uk/panels/309/gene/CBFB/); [GeneReviews NBK1513](https://www.ncbi.nlm.nih.gov/books/NBK1513/); [MedlinePlus CCD](https://medlineplus.gov/genetics/condition/cleidocranial-dysplasia); [NCT05368064](https://clinicaltrials.gov/study/NCT05368064).

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 25 |
| Resolved | 25 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 2 |
| Quoted claims found in source | 1 |
| Quoted claims **not** found in source | 1 |
| References weighed for topical relevance | 25 |
| On topic | 10 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

- `PMID:36241386`: "a new skeletal disorder resembling cleidocranial dysplasia"
  - closest text in source: "This study therefore expands our genotypic, phenotypic and mechanistic knowledge of the so-called cleidocranial dysplasia spectrum disorder"

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 103 |
| Resolved | 62 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 37 |
| Not in the configured ontologies | 4 |
| Terms whose name was checked | 55 |
| Terms named correctly | 50 |
| Terms named as a **different** term | 0 |
| Terms whose name is worth a second look | 5 |

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `HP:0000894` (3 mentions) - the report calls it "Clavicular hypoplasia", "Short clavicles"; HP calls it **Short clavicles**, and lists "Clavicular hypoplasia" among its other names
- `HP:0000670` (1 mention) - the report calls it "Dental caries"; HP calls it **Carious teeth**, and lists "Dental caries" among its other names
- `GO:0001649` (3 mentions) - the report calls it "osteoblast differentiation", "Cellular processes:** osteoblast differentiation"; GO calls it **osteoblast differentiation**
- `UBERON:0001091` (2 mentions) - the report calls it "tooth", "calcareous tooth"; UBERON calls it **calcareous tooth**, and lists "tooth" among its other names
- `UBERON:0001275` (2 mentions) - the report calls it "pubic bone", "pubis"; UBERON calls it **pubis**, and lists "pubic bone" among its other names

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `MONDO:0859307` - called "ClinGen, cleidocranial dysplasia 2", "cleidocranial dysplasia 2"
- `HGNC:1539` - called "CBFB (HGNC REST)", "core-binding factor subunit beta"
- `MONDO:0007340` - called "cleidocranial dysplasia", "cleidocranial dysplasia 1"
- `HGNC:10472` - called "RUNX2 (HGNC REST)", "RUNX family transcription factor 2"
- `HP:0000894` - called "Clavicular hypoplasia", "Short clavicles"
- `GO:0001649` - called "osteoblast differentiation", "Cellular processes:** osteoblast differentiation"
- `UBERON:0001091` - called "tooth", "calcareous tooth"
- `UBERON:0001275` - called "pubic bone", "pubis"
- `UBERON:0004339` - called "calvaria", "vault of skull"
- `UBERON:0002398` - called "hand", "manus"
- `NCIT:C51770` - called "Tooth Extraction", "Extraction of Tooth"
- `NCIT:C941` - called "Vitamin D", "D Vitamin"

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `OMIM:620099` (1 mention)
- `OMIM:601626` (1 mention)
- `ORPHA:1452` (1 mention), reported as "cleidocranial dysplasia"
- `MGI:8248845` (2 mentions)

### Terms the ontology service could not be reached for

35 term(s) could not be checked because the ontology service was unreachable (a timeout, 5xx, 408 or 429), not because anything looks wrong with them. Re-run when the service is reachable -- the label cache resumes, so only the unresolved terms are retried:

- `MONDO:0859307` (8 mentions)
- `MONDO:0018874` (1 mention)
- `HP:0006710` (2 mentions)
- `HP:0000239` (2 mentions)
- `HP:0000696` (2 mentions)
- `HP:0000316` (1 mention)
- `HP:0004322` (2 mentions)
- `HP:0001249` (1 mention)
- `HP:0000218` (1 mention)
- `HP:0001156` (1 mention)
- `HP:0034708` (1 mention)
- `HP:0008788` (2 mentions)
- `HP:0011800` (1 mention)
- `HP:0000938` (2 mentions)
- `HP:0002442` (1 mention)
- `HP:0010522` (1 mention)
- `HP:0000006` (2 mentions)
- `HP:0000678` (1 mention)
- `HP:0010230` (1 mention)
- `HP:0004474` (3 mentions)
- `HP:0000260` (2 mentions)
- `HP:0006585` (2 mentions)
- `GO:0002062` (2 mentions)
- `CL:0000138` (2 mentions)
- `CL:0000060` (2 mentions)
- `CL:0000059` (1 mention)
- `CL:0000092` (1 mention)
- `UBERON:0002228` (1 mention)
- `UBERON:0001130` (2 mentions)
- `UBERON:0004339` (2 mentions)
- `NCIT:C15240` (2 mentions)
- `CHEBI:29108` (2 mentions)
- `CHEBI:27300` (2 mentions)
- `CHEBI:17823` (1 mention)
- `NCBITaxon:9606` (1 mention)

### Terms whose obsolescence could not be checked

29 term(s) resolved, so they exist, but the ontology service was unreachable for the deprecation check -- treat their obsolescence as unknown rather than clean, and re-run to confirm:

- `MONDO:0007340` (2 mentions)
- `HP:0006660` (2 mentions)
- `HP:0000270` (2 mentions)
- `HP:0002645` (1 mention)
- `HP:0011069` (2 mentions)
- `HP:0002007` (1 mention)
- `HP:0000248` (1 mention)
- `HP:0005280` (1 mention)
- `HP:0000164` (2 mentions)
- `HP:0430047` (1 mention)
- `HP:0004492` (1 mention)
- `GO:0001503` (1 mention)
- `GO:0001649` (3 mentions)
- `GO:0005634` (2 mentions)
- `GO:0005737` (2 mentions)
- `GO:0042476` (3 mentions)
- `GO:0001501` (2 mentions)
- `CL:0000743` (2 mentions)
- `CL:0000134` (2 mentions)
- `CL:0000084` (2 mentions)
- `UBERON:0003129` (2 mentions)
- `UBERON:0003685` (2 mentions)
- `UBERON:0001708` (2 mentions)
- `NCIT:C51770` (2 mentions)
- `NCIT:C331` (2 mentions)
- `NCIT:C941` (2 mentions)
- `NCIT:C29029` (1 mention)
- `NCIT:C19177` (1 mention)
- `NCBITaxon:10090` (3 mentions)

62 of 103 terms resolved to a current term; the rest could not be looked up either way.