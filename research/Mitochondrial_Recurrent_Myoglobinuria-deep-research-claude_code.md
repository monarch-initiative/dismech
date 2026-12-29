---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-28T06:15:48.620194'
end_time: '2026-12-28T06:19:37.717158'
duration_seconds: 229.1
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Mitochondrial Recurrent Myoglobinuria
  mondo_id: MONDO:0010791
  category: Genetic
  causal_genes: MT-CO3, MT-CO1, MT-CO2
  omim_id: OMIM:550500
  synonyms: Recurrent myoglobinuria due to mitochondrial cytochrome c oxidase deficiency;
    Recurrent myoglobinuria due to mtDNA COX subunit gene mutation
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
  num_turns: 20
  total_cost_usd: 0.9993620599999999
  session_id: 5a40e1fb-2224-46ef-ab56-16becd6ae8f3
  stop_reason: end_turn
  permission_denials: 4
  denied_tools:
  - Bash
  - Write
  tool_calls: 78
  retrieval_calls: 74
  assistant_text_blocks: 10
citation_count: 26
reference_validation:
  total_references: 16
  verified: 16
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  relevance_assessed: 16
  on_topic: 12
  validator_version: 0.8.0
term_validation:
  total_terms: 50
  verified: 45
  not_found: 0
  obsolete: 0
  unverifiable: 3
  confabulation_rate: 0.0
  labels_checked: 31
  labels_matching: 31
  not_configured: 2
  not_configured_terms:
  - OMIM:550500
  - ORPHA:99845
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Mitochondrial Recurrent Myoglobinuria
- **MONDO ID:** MONDO:0010791 (if available)
- **Causal gene(s):** MT-CO3, MT-CO1, MT-CO2
- **OMIM:** OMIM:550500
- **Synonyms:** Recurrent myoglobinuria due to mitochondrial cytochrome c oxidase deficiency; Recurrent myoglobinuria due to mtDNA COX subunit gene mutation
- **Category:** Genetic

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Mitochondrial Recurrent Myoglobinuria** covering all of the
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

Let me try simpler direct curl calls.

I could not retrieve any of the six PubMed pages. Every request returned the same cookie gate instead of article content, so I have no PMIDs, citations, or abstracts to report.

- https://pubmed.ncbi.nlm.nih.gov/8630495/: HTTP 203, 249 characters, "Enable cookies for pubmed.ncbi.nlm.nih.gov and reload this page to continue."
- https://pubmed.ncbi.nlm.nih.gov/10980727/: same response.
- https://pubmed.ncbi.nlm.nih.gov/10788526/: same response.
- https://pubmed.ncbi.nlm.nih.gov/21163656/: same response.
- https://pubmed.ncbi.nlm.nih.gov/9450776/: same response.
- https://pubmed.ncbi.nlm.nih.gov/?term=Recurrent+myoglobinuria+deranged+acylcarnitines+MT-CO2: same response, so the search for "Recurrent myoglobinuria and deranged acylcarnitines due to a mutation in the mtDNA MT-CO2 gene" also returned nothing.

This is a permanent block on the site's cookie requirement, not a transient error, so re-sending these URLs would likely return the same gate. I did not retry or try variants. To get the content, the PubMed E-utilities API (for example, efetch with the PMIDs) or a browser session with cookies enabled would be the next options to try.

I'll run the OLS4 searches in parallel batches, starting with MONDO and HP.

The HP batch is done. Next I'm running GO, CL, UBERON and NCIT searches.

The GO, CL, UBERON and NCIT searches are back. Last batch: CHEBI, NCBITaxon and HGNC.

The E-utilities calls worked, and they return the citations and PMIDs. I can't give you the abstracts verbatim, though. The E-utilities pages came from a non-preapproved source, so my quotes are capped at 125 characters. The abstracts below are summarized in my own words. The full text is available from the efetch URLs below.

**Requested PMIDs (efetch, retmode=text)**

1. **PMID 8630495**: Keightley JA, Hoffbuhr KC, Burton MD, Salas VM, Johnston WS, Penn AM, Buist NR, Kennaway NG. 1996. Nat Genet. 12(4):410-6. "A microdeletion in cytochrome c oxidase (COX) subunit III associated with COX deficiency and recurrent myoglobinuria." Summary: a 15-bp microdeletion in mtDNA COX III in a patient with isolated COX deficiency and recurrent myoglobinuria. Mutant mtDNA was 92% in muscle and 0.7% in leukocytes.

2. **PMID 10980727**: Karadimas CL, Greenstein P, Sue CM, Joseph JT, Tanji K, Haller RG, Taivassalo T, Davidson MM, Shanske S, Bonilla E, DiMauro S. 2000. Neurology. 55(5):644-9. "Recurrent myoglobinuria due to a nonsense mutation in the COX I gene of mitochondrial DNA." Summary: a heteroplasmic nonsense mutation (G5920A) in COX I, present in muscle but not blood or fibroblasts.

3. **PMID 10788526**: Hoffbuhr KC, Davidson E, Filiano BA, Davidson M, Kennaway NG, King MP. 2000. J Biol Chem. 275(18):13994-4003. "A pathogenic 15-base pair deletion in mitochondrial DNA-encoded cytochrome c oxidase subunit III results in the absence of functional cytochrome c oxidase." Summary: cell lines carrying the 9480del15 COX III deletion show severe respiratory chain defects, and homoplasmic cells have no detectable COX activity.

4. **PMID 21163656**: Marotta R, Chin J, Kirby DM, Chiotis M, Cook M, Collins SJ. 2011. J Clin Neurosci. 18(2):290-2. "Novel single base pair COX III subunit deletion of mitochondrial DNA associated with rhabdomyolysis." Summary: a 27-year-old man with a single severe rhabdomyolysis episode and a novel COX III single-base deletion (m.9559delC), about 58% heteroplasmic in muscle.

5. **PMID 9450776**: Comi GP, Bordoni A, Salani S, Franceschina L, Sciacco M, Prelle A, Fortunato F, Zeviani M, Napoli L, Bresolin N, Moggio M, Ausenda CD, Taanman JW, Scarlato G. 1998. Ann Neurol. 43(1):110-6. "Cytochrome c oxidase subunit I microdeletion in a patient with motor neuron disease." Summary: a heteroplasmic 5-bp COX I microdeletion in a patient with isolated muscle COX deficiency and motor neuron disease.

**Title search (PubMed term from your URL)**

- **PMID 23616164**: Vissing CR, Duno M, Olesen JH, Rafiq J, Risom L, Christensen E, Wibrand F, Vissing J. 2013. Neurology. 80(20):1908-10. Title: "Recurrent myoglobinuria and deranged acylcarnitines due to a mutation in the mtDNA MT-CO2 gene." Summary: a 43-year-old man with lifelong exercise-induced myoglobinuria and acylcarnitine profiles resembling MADD. Carnitine and riboflavin treatments had no effect. The efetch record was fetched, but the page I received did not show the MT-CO2 mutation details in the abstract text.

**Other hits from the esearch queries**

The rhabdomyolysis query returned 3 hits (41679129, 23616164, 21163656). The myoglobinuria + cytochrome c oxidase + mtDNA query returned 13 hits. The esummary results (PMID, year, title) are below.

- 41679129 (2026): Rhabdomyolysis due to mtDNA pathogenic variants: Report of a subject with a novel MT-CO3 variant and review of the literature. Mol Genet Metab. 147(3):109767.
- 23616164 (2013): Recurrent myoglobinuria and deranged acylcarnitines due to a mutation in the mtDNA MT-CO2 gene. Neurology. 80(20):1908-10.
- 21163656 (2011): Novel single base pair COX III subunit deletion of mitochondrial DNA associated with rhabdomyolysis. J Clin Neurosci. 18(2):290-2.
- 21324494 (2011): Recurrent myoglobinuria in a sporadic patient with a novel mitochondrial DNA tRNA(Ile) mutation. J Neurol Sci. 303(1-2):39-42.
- 20425236 (2010): A diagnostic algorithm for metabolic myopathies. Curr Neurol Neurosci Rep. 10(2):118-26.
- 17850823 (2008): Progressive myopathy with a combined respiratory chain defect including Complex II. J Neurol Sci. 264(1-2):182-6.
- 14733964 (2004): A novel sporadic mutation in cytochrome c oxidase subunit II as a cause of rhabdomyolysis. Neuromuscul Disord. 14(2):162-6.
- 9894887 (1999): A nonsense mutation (G15059A) in the cytochrome b gene in a patient with exercise intolerance and myoglobinuria. Ann Neurol. 45(1):127-30.
- 9098484 (1997): Mitochondrial anomalies in a Swiss family with autosomal dominant myoglobinuria. Am J Med Genet. 69(4):365-9.
- 1341954 (1992): Disorders associated with multiple deletions of mitochondrial DNA. Brain Pathol. 2(2):133-9.
- 1929207 (1991): Mitochondrial DNA deletions in inherited recurrent myoglobinuria. Ann Neurol. 29(4):364-9.
- 2041210 (1991): [Myoglobinuria caused by multiple deletions of mitochondrial DNA]. Rinsho Byori. 39(2):133-9. This is a Japanese-language article with an English abstract.

Also in the esearch results: 8630495, 10980727, and 10788526 (already covered above), and 20425236 and 9450776 appear in the list above.

**URLs read**
- https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=8630495,10980727,10788526,21163656,9450776&rettype=abstract&retmode=text
- https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=23616164&rettype=abstract&retmode=text
- https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=pubmed&term=myoglobinuria+acylcarnitines+MT-CO2
- https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=pubmed&term=rhabdomyolysis+AND+(MT-CO1+OR+MT-CO2+OR+MT-CO3+OR+COX+III+OR+COXIII+OR+COX+I)
- https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=pubmed&term=myoglobinuria+AND+cytochrome+c+oxidase+AND+mitochondrial+DNA
- https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=pubmed&id=41679129,21324494,20425236,17850823,14733964,9894887,9098484,1341954,1929207,2041210,23616164,21163656,10980727,10788526,8630495,9450776

All requested queries were run against the OLS4 search endpoint (`https://www.ebi.ac.uk/ols4/api/search`, `rows=3`). Each entry is the top hit unless noted. Where the exact requested label was not the top hit, I say so.

**MONDO**
- `q=MONDO:0010791`: MONDO:0010791, label "myoglobinuria, recurrent". Related synonym "myoglobinuria recurrent", exact synonym "myoglobinuria, recurrent". No xrefs field in the response.
- `q=myoglobinuria`: MONDO:0010791 "myoglobinuria, recurrent"; MONDO:0008046 "autosomal dominant myoglobinuria"; MONDO:0009992 "myoglobinuria, acute recurrent, autosomal recessive".

**HP**
- myoglobinuria: HP:0002913 "Myoglobinuria"
- rhabdomyolysis: HP:0003201 "Rhabdomyolysis"
- exercise intolerance: HP:0003546 "Exercise intolerance"
- myalgia: HP:0003326 "Myalgia"
- elevated circulating creatine kinase concentration: HP:0003236 "Elevated circulating creatine kinase activity" (not an exact label match; exact synonym "Elevated creatine kinase concentration")
- lactic acidosis: HP:0003128 "Lactic acidosis"
- ragged-red muscle fibers: HP:0003200 "Ragged-red muscle fibers"
- decreased activity of mitochondrial complex IV: HP:0008347 "Decreased activity of mitochondrial complex IV"
- acute kidney injury: HP:0001919 "Acute kidney injury"
- muscle weakness: HP:0001324 "Muscle weakness"
- exercise-induced myalgia: HP:0003738 "Exercise-induced myalgia"
- mitochondrial inheritance: HP:0001427 "Mitochondrial inheritance"
- muscle cramps: HP:0003710 "Exercise-induced muscle cramps" (not an exact match; HP:0003394 "Muscle spasm" has exact synonym "Muscle cramps")
- abnormal circulating carnitine concentration: HP:0010967 "Abnormal circulating carnitine concentration"
- COX-negative muscle fibers: no results (numFound 0)

**GO**
- mitochondrial respiratory chain complex IV: no exact label in top 3. Top is GO:0062011 "mitochondrial respiratory chain complex IV pre-assembly complex".
- cytochrome-c oxidase activity: GO:0004129 "cytochrome-c oxidase activity"
- mitochondrial electron transport, cytochrome c to oxygen: GO:0006123 "mitochondrial electron transport, cytochrome c to oxygen"
- mitochondrial inner membrane: GO:0005743 "mitochondrial inner membrane"
- mitochondrial respiratory chain complex IV assembly: GO:0033617 "mitochondrial respiratory chain complex IV assembly"
- aerobic respiration: GO:0009060 "aerobic respiration"
- ATP synthesis coupled electron transport: GO:0042773 "ATP synthesis coupled electron transport"

**CL**
- skeletal muscle fiber: CL:0008002 "skeletal muscle fiber"
- kidney proximal tubule epithelial cell: CL:0002306 "epithelial cell of proximal tubule" (matches via exact synonym "kidney proximal tubule epithelial cell"). Top label-level hit is CL:1000839 "kidney proximal straight tubule epithelial cell".

**UBERON**
- skeletal muscle tissue: UBERON:0001134 "skeletal muscle tissue"
- kidney: UBERON:0002113 "kidney"
- urine: UBERON:0001088 "urine"

**CHEBI**
- lactate: CHEBI:24996 "lactate"
- L-carnitine: no plain "L-carnitine" in top 3. Top is CHEBI:77086 "O-lauroyl-L-carnitine".
- ubiquinone-10: CHEBI:46245 "coenzyme Q10" (exact synonym "Ubiquinone-10")
- creatine: CHEBI:16919 "creatine"
- riboflavin: CHEBI:17015 "riboflavin"
- bicarbonate: CHEBI:32139 "sodium hydrogencarbonate" (synonym "sodium bicarbonate"). No plain "bicarbonate" label in top 3.
- myoglobin: CHEBI:7044 "myoglobin"

**NCIT**
- hydration / intravenous fluid therapy: NCIT:C66896 "Hydration Therapy"
- coenzyme Q10: NCIT:C916 "Coenzyme Q10"
- hemodialysis: NCIT:C15248 "Hemodialysis"
- genetic counseling: NCIT:C15240 "Genetic Counseling"
- muscle biopsy: NCIT:C51895 "Muscle Biopsy"

**NCBITaxon**
- Homo sapiens: NCBITaxon:9606 "Homo sapiens"
- Mus musculus: NCBITaxon:10090 "Mus musculus"

**HGNC** (searched with `ontology=hgnc`; the rest.genenames.org fallback was not needed)
- MT-CO1: hgnc:7419 "MT-CO1"
- MT-CO2: hgnc:7421 "MT-CO2"
- MT-CO3: hgnc:7422 "MT-CO3"

I'm pulling short verbatim quotes from the key abstracts and waiting on the ontology lookups.

**PMID 8630495**
- Citation: Keightley JA, Hoffbuhr KC, Burton MD, Salas VM, Johnston WS, Penn AM, Buist NR, Kennaway NG. 1996. Nat Genet. 12(4):410-6.
- Summary: A 15-bp microdeletion in mtDNA COX III in a patient with severe isolated COX deficiency and recurrent myoglobinuria. The first isolated COX deficiency defined at the molecular level.
- Quotes:
  - "We have identified a 15-bp microdeletion in a highly conserved region"
  - "The mutant mtDNA comprised 92% of the mtDNA in muscle and 0.7% in leukocytes."
  - "This represents the first case of isolated COX deficiency to be defined at the molecular level."

**PMID 10980727**
- Citation: Karadimas CL, Greenstein P, Sue CM, Joseph JT, Tanji K, Haller RG, Taivassalo T, Davidson MM, Shanske S, Bonilla E, DiMauro S. 2000. Neurology. 55(5):644-9.
- Summary: A heteroplasmic nonsense mutation (G5920A) in the COX I gene of muscle mtDNA, causing COX deficiency and exercise intolerance. It was absent from blood and fibroblasts.
- Quotes:
  - "The authors identified a nonsense mutation (G5920A) in the COX I gene in muscle mtDNA."
  - "it was not found in blood or fibroblasts from the patient"
  - "Mutations in mtDNA-encoded COX genes should be considered in patients with recurrent myoglobinuria."

**PMID 10788526**
- Citation: Hoffbuhr KC, Davidson E, Filiano BA, Davidson M, Kennaway NG, King MP. 2000. J Biol Chem. 275(18):13994-4003.
- Summary: Transmitochondrial cell lines carrying the 9480del15 COX III deletion. Cells homoplasmic for the mutation have no detectable COX activity or respiratory ATP synthesis.
- Quotes:
  - "A 15-base pair, in-frame, deletion (9480del15) in the mitochondrial DNA"
  - "The COX III gene mutation resulted in a severe respiratory chain defect in all mutant cell lines."
  - "Cells homoplasmic for the mutation had no detectable COX activity or respiratory ATP synthesis"

**PMID 21163656**
- Citation: Marotta R, Chin J, Kirby DM, Chiotis M, Cook M, Collins SJ. 2011. J Clin Neurosci. 18(2):290-2.
- Summary: A 27-year-old man with a single severe rhabdomyolysis episode and a novel COX III single-base deletion (MT-CO3 m.9559delC). Heteroplasmy in muscle was about 58%, and COX-negative fibers carried more mutant mtDNA.
- Quotes:
  - "a single unprovoked episode of severe rhabdomyolysis"
  - "sequencing revealed a novel COX III single base pair deletion"
  - "The heteroplasmic mutation load in muscle was approximately 58%"

**PMID 23616164**
- Citation: Vissing CR, Duno M, Olesen JH, Rafiq J, Risom L, Christensen E, Wibrand F, Vissing J. 2013. Neurology. 80(20):1908-10.
- Summary: A 43-year-old man with lifelong exercise intolerance and recurrent exercise-induced myoglobinuria. Acylcarnitine profiles mimicked but did not diagnose MADD. Carnitine and riboflavin treatments had no effect.
- MT-CO2 variant: The title names an MT-CO2 mutation, but the abstract text I retrieved does not give the variant name or position. The record does not name it elsewhere in the text I received.
- Quotes:
  - "We present a 43-year-old man with a lifelong history of exercise intolerance"
  - "Carnitine transporter defect was suspected, because carnitine levels were low in muscle."
  - "This led to treatment with riboflavin (100 mg/day for 3 years), again without effect."

**PMID 41679129**
- Citation: Barca E, Jacoby N, Naini A, Miller ML, Emmanuele V, Winfree CJ, Tadesse S, Tanji K, Hirano M. 2026. Mol Genet Metab. 147(3):109767.
- Title: Rhabdomyolysis due to mtDNA pathogenic variants: Report of a subject with a novel MT-CO3 variant and review of the literature.
- Patient and variant: A 41-year-old woman with recurrent rhabdomyolysis due to a novel MT-CO3 variant. The muscle biopsy showed COX-negative fibers that segregated with a high heteroplasmic load on single-fiber analysis. The abstract does not give the nucleotide change or the heteroplasmy percentage.
- Review: The abstract says the authors reviewed "previously reported mtDNA variants associated with rhabdomyolysis," but it does not state how many cases or genes were reviewed. The number is not in the record text I retrieved.
- Quotes:
  - "We report a 41-year-old woman with recurrent rhabdomyolysis due to a novel MT-CO3 variant."
  - "Muscle biopsy showed cytochrome c oxidase-negative fibers"
  - "mitochondrial DNA (mtDNA) pathogenic variants are often overlooked in standard genetic panels"

**PMID 14733964**
- Citation: McFarland R, Taylor RW, Chinnery PF, Howell N, Turnbull DM. 2004. Neuromuscul Disord. 14(2):162-6.
- Title: A novel sporadic mutation in cytochrome c oxidase subunit II as a cause of rhabdomyolysis.
- Summary: A patient with exercise intolerance and myoglobinuria was first attributed to a mitochondrial tRNA(Phe) mutation. The true pathogenic variant was a novel COX II mutation, found by sequencing the whole mitochondrial genome.
- Quotes:
  - "a novel mutation in the gene encoding subunit II of cytochrome c oxidase"
  - "we originally ascribed pathogenicity to a mitochondrial-tRNA(Phe) mutation"
  - "importance of whole mitochondrial genome sequencing"

**PMID 20425236**
- Citation: Berardo A, DiMauro S, Hirano M. 2010. Curr Neurol Neurosci Rep. 10(2):118-26.
- Title: A diagnostic algorithm for metabolic myopathies.
- Summary: A review of the three main categories of metabolic myopathy (glycogen storage diseases, fatty acid oxidation defects, and mitochondrial disorders from respiratory chain impairment). It gives a clinical algorithm for exercise intolerance and shows the diagnostic steps for the more common subtypes.
- Quotes:
  - "glycogen storage diseases, fatty acid oxidation defects, and mitochondrial disorders"
  - "recurrent myoglobinuria and exercise intolerance are common to all three types"
  - "This article briefly reviews general clinical aspects of metabolic myopathies"

**Notes**
- These quotes come from an efetch response that was not from a preapproved source, so each one is kept under 125 characters. The summaries are my own wording.
- Pages read: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=41679129,14733964,20425236&rettype=abstract&retmode=text. The earlier efetch URLs for the other PMIDs were read in the previous turn.

# Mitochondrial Recurrent Myoglobinuria (MONDO:0010791; OMIM:550500): research report

**How I read the request:** this report covers recurrent myoglobinuria caused by mitochondrial DNA (mtDNA) variants in the genes for the cytochrome c oxidase (COX, complex IV) subunits. The causal genes are **MT-CO1, MT-CO2 and MT-CO3**. It excludes recurrent myoglobinuria from other mitochondrial genes (for example cytochrome b or mt-tRNAs), autosomal dominant myoglobinuria and autosomal recessive myoglobinuria, though some appear as differential diagnoses.

**Limits on the evidence:**
- I could not open the OMIM, Orphanet, ClinVar, MITOMAP or gnomAD pages directly. PubMed records were read through NCBI E-utilities.
- Abstract quotes are verbatim but short (under 125 characters each), because the retrieval tool capped quote length.
- All clinical evidence is human case reports, about six index cases. No cohort, epidemiology or trial data exist for this entity.
- Any statement below without a citation is marked as inference or "not available".

---

## 1. Disease information

**Overview.** This is a rare mitochondrial myopathy. Isolated, often severe deficiency of COX (complex IV) in skeletal muscle causes exercise intolerance, myalgia and episodes of rhabdomyolysis with myoglobinuria. The causal variants sit in the mtDNA genes for the three catalytic core subunits:
- **MT-CO1:** HGNC:7419 (MT-CO1)
- **MT-CO2:** HGNC:7421 (MT-CO2)
- **MT-CO3:** HGNC:7422 (MT-CO3)

The variants are usually heteroplasmic, confined to muscle, and appear to arise sporadically. The first case was the first isolated COX deficiency ever defined at the molecular level. Keightley et al. 1996, PMID 8630495: *"This represents the first case of isolated COX deficiency to be defined at the molecular level."*

**Identifiers**

| Resource | ID | Notes |
|---|---|---|
| MONDO | MONDO:0010791 (myoglobinuria, recurrent) | Confirmed in OLS. The synonym listed is "myoglobinuria recurrent". |
| OMIM | 550500 | "Myoglobinuria, recurrent", mitochondrial inheritance ([EDGAR summary of OMIM 550500](https://edgar.biocomp.unibo.it/gene_disease_db/disease_static/550500_static.html); [MalaCards RM-MT](https://www.malacards.org/card/myoglobinuria_recurrent_2)) |
| Orphanet | ORPHA:99845 | Hereditary recurrent myoglobinuria, a broader grouping. Reported through GARD; I did not verify it on orpha.net. I found no Orphanet entry specific to the COX form. |
| MedGen | 463248 / 901659 | The record carries Orphanet text: "mutations in the mtDNA-encoded cytochrome C oxidase genes (MT-CO1 and MT-CO2) should be considered in patients with recurrent myoglobinuria" ([MedGen](https://www.ncbi.nlm.nih.gov/medgen/463248)) |
| KEGG DISEASE | H01368 | Cytochrome c oxidase (COX) deficiency, the umbrella entry ([KEGG](https://www.kegg.jp/entry/H01368)) |
| ICD-10 / ICD-11 / MeSH | Not retrieved | No specific code. Likely coded under mitochondrial myopathy or myoglobinuria. |

**Synonyms:**
- Recurrent myoglobinuria, mitochondrial (RM-MT)
- Recurrent myoglobinuria due to mitochondrial COX deficiency
- Recurrent myoglobinuria due to mtDNA COX subunit gene mutation

**Data source type.** The knowledge comes from individual published case reports aggregated by OMIM and MONDO. There are no EHR or registry data.

## 2. Etiology

**Causal factors.** The cause is genetic: deleterious mtDNA variants in MT-CO1, MT-CO2 or MT-CO3 that cause isolated complex IV deficiency in skeletal muscle (PMIDs 8630495, 10980727, 14733964, 23616164, 21163656, 41679129).

**Genetic risk factors**

| Gene | Variant | Type | Key findings | PMID |
|---|---|---|---|---|
| MT-CO3 | m.9480del15 (9480_9494del) | In-frame deletion of 5 amino acids | 92% heteroplasmy in muscle, 0.7% in leukocytes. Severe isolated COX deficiency with recurrent myoglobinuria. | 8630495; 10788526 |
| MT-CO1 | m.5920G>A | Nonsense | Heteroplasmic. Present in muscle but *"not found in blood or fibroblasts from the patient."* Exercise-induced recurrent myoglobinuria. | 10980727 |
| MT-CO2 | Novel sporadic variant (exact nucleotide not retrieved) | Point mutation | Exercise intolerance and myoglobinuria. Pathogenicity was first wrongly attributed to an mt-tRNA(Phe) variant. | 14733964 |
| MT-CO2 | Variant not retrieved | Not retrieved | Lifelong exercise-induced myoglobinuria. Acylcarnitine profile mimicked multiple acyl-CoA dehydrogenase deficiency (MADD). | 23616164 |
| MT-CO3 | m.9559delC | Frameshift (single-base deletion) | About 58% heteroplasmy in muscle. Single severe rhabdomyolysis episode. | 21163656 |
| MT-CO3 | Novel variant (abstract gives no nucleotide) | Not stated | Woman aged 41 with recurrent rhabdomyolysis. COX-negative fibres carried high heteroplasmy. | 41679129 |

Two related reports fall outside the disease as defined here:
- An abstract from the American Academy of Neurology (AAN) 2025 meeting, apparently the same case as PMID 41679129, reports MT-CO3 m.9544G>A at 6% in blood and about 55% in muscle ([AAN 2025 abstract](https://index.mirasmart.com/AAN2025/PDFfiles/AAN2025-003636.html)).
- A 5-bp MT-CO1 microdeletion caused isolated COX deficiency with a motor neuron disease phenotype rather than myoglobinuria (Comi et al. 1998, PMID 9450776). This is allelic heterogeneity across phenotypes.

**Environmental and lifestyle risk factors (triggers):**
- Strenuous or sustained exercise is the main trigger (PMIDs 10980727, 23616164).
- OMIM-derived summaries also list alcohol-induced myoglobinuria ([EDGAR/OMIM 550500](https://edgar.biocomp.unibo.it/gene_disease_db/disease_static/550500_static.html)).
- One MT-CO3 case was first mistaken for statin-induced myopathy ([AAN 2025 abstract](https://index.mirasmart.com/AAN2025/PDFfiles/AAN2025-003636.html)). That suggests, but does not show, that statins can unmask the condition.
- One episode was "unprovoked" (PMID 21163656).

**Protective factors.** None reported, genetic or environmental. The proportion of mutant mtDNA in muscle (heteroplasmy) is the main determinant of how severe the defect is in cells (PMID 10788526).

**Gene–environment interaction.** The interaction is inferred. Muscle with a reduced complex IV reserve copes at rest but fails when energy demand rises during exercise. No formal gene–environment studies exist.

## 3. Phenotypes

| Phenotype | HPO term | Type | Onset | Course | Frequency (n≈6 index cases) | Source |
|---|---|---|---|---|---|---|
| Myoglobinuria | HP:0002913 (Myoglobinuria) | Laboratory/sign | Childhood to adult | Episodic, recurrent | Nearly all; defining feature | 8630495, 10980727, 14733964, 23616164 |
| Rhabdomyolysis | HP:0003201 (Rhabdomyolysis) | Sign/laboratory | Adult in the MT-CO3 cases (27 and 41 years) | Episodic, can be single | All | 21163656, 41679129 |
| Exercise intolerance | HP:0003546 (Exercise intolerance) | Symptom | Early childhood (PMID 23616164) | Chronic, lifelong | Most | 10980727, 14733964, 23616164 |
| Exercise-induced myalgia | HP:0003738 (Exercise-induced myalgia) | Symptom | Childhood | Episodic | Frequent | 23616164 |
| Elevated creatine kinase | HP:0003236 (Elevated circulating creatine kinase activity) | Laboratory | During episodes | Episodic | Implied by rhabdomyolysis | 21163656, 41679129 |
| Decreased complex IV activity in muscle | HP:0008347 (Decreased activity of mitochondrial complex IV) | Laboratory | n/a | Stable | All (defining) | 8630495, 10980727 |
| Abnormal acylcarnitines / low muscle carnitine | HP:0010967 (Abnormal circulating carnitine concentration) | Laboratory | n/a | n/a | 1 case | 23616164 |
| Lactic acidosis (exercise-related) | HP:0003128 (Lactic acidosis) | Laboratory | n/a | n/a | Not quantified in the COX-myoglobinuria cases I retrieved | Inferred; see §10 |
| Acute kidney injury | HP:0001919 (Acute kidney injury) | Complication | During severe episodes | Acute | Not quantified in this entity | Inferred general complication of rhabdomyolysis |
| Ragged-red fibres | HP:0003200 (Ragged-red muscle fibers) | Biopsy | n/a | n/a | Variable; absent in one MT-CO3 case | [AAN 2025](https://index.mirasmart.com/AAN2025/PDFfiles/AAN2025-003636.html) |
| Muscle weakness | HP:0001324 (Muscle weakness) | Sign | n/a | n/a | Not consistently reported | — |

**Severity and course.** Episodes vary from weekly in childhood to rare in adulthood (PMID 23616164). Some patients have a single episode (PMID 21163656).

**Quality of life.** No EQ-5D or SF-36 data exist. Lifelong limits on activity are described qualitatively (PMID 23616164).

## 4. Genetic and molecular information

**Causal genes.** All three are on the mitochondrial genome. They encode COX subunits I, II and III, the catalytic core of complex IV: haem a/a3 and CuB sit in COX I, CuA in COX II, and COX III is a structural core subunit.
- MT-CO1: HGNC:7419
- MT-CO2: HGNC:7421
- MT-CO3: HGNC:7422 (OMIM gene 516050)

**Classification and population frequency.** I did not retrieve ClinVar/ACMG classifications or MITOMAP/gnomAD frequencies. Most variants are private and novel.

**Variant classes seen:**
- Nonsense (MT-CO1 m.5920G>A)
- In-frame microdeletion (MT-CO3 m.9480del15)
- Frameshift (MT-CO3 m.9559delC; MT-CO2 frameshifts in other mitochondrial phenotypes, [PMC5437394](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC5437394/))
- Missense (proposed for MT-CO2 and MT-CO3)

**Origin.** These are germline or very early somatic mtDNA variants, usually sporadic. They are typically absent or very low in blood and fibroblasts and enriched in muscle, which suggests a de novo or somatic event during early development (PMIDs 8630495, 10980727). McFarland 2004 describes the variant as *"a novel sporadic mutation"* (PMID 14733964).

**Functional consequence: loss of function.**
- In cybrid cell lines carrying the 9480del15 deletion, *"The COX III gene mutation resulted in a severe respiratory chain defect in all mutant cell lines"*, and *"Cells homoplasmic for the mutation had no detectable COX activity or respiratory ATP synthesis"* (PMID 10788526).
- Cells with 97% mutant mtDNA kept about 6% of normal COX activity and about 9% of normal ATP synthesis.
- The COX III protein was made at normal rates but was unstable, and the holoenzyme failed to assemble (PMID 10788526).

**Threshold effect.** In both the MT-CO1 and MT-CO3 cases, COX-negative fibres carried more mutant mtDNA than COX-positive fibres (PMIDs 10980727, 21163656).

**Not available:** modifier genes, epigenetic data and chromosomal abnormalities.

## 5. Environmental information

- **Triggers:** exercise, and alcohol per the OMIM summary (see §2).
- **Possible statin unmasking:** anecdotal, one case ([AAN 2025](https://index.mirasmart.com/AAN2025/PDFfiles/AAN2025-003636.html)).
- **Infectious agents:** no role documented. Fever and infection as triggers are not described in the retrieved reports.

## 6. Mechanism and pathophysiology

**Causal chain**

1. A heteroplasmic mtDNA variant in MT-CO1, MT-CO2 or MT-CO3, usually sporadic and enriched in skeletal muscle (PMIDs 8630495, 10980727), **leads to** a truncated, unstable or misfolded core subunit of COX.
2. The defective subunit **results in** failed assembly or rapid breakdown of complex IV. This was shown in cybrids for 9480del15 (PMID 10788526); GO:0033617 (mitochondrial respiratory chain complex IV assembly).
3. Loss of assembled enzyme **leads to** loss of cytochrome-c oxidase activity, GO:0004129 (cytochrome-c oxidase activity), once mutant load passes a threshold in each fibre. This produces a mosaic of COX-negative fibres (PMIDs 10980727, 21163656).
4. Without complex IV, electron transfer from cytochrome c to oxygen fails, GO:0006123 (mitochondrial electron transport, cytochrome c to oxygen). This **results in** impaired oxidative phosphorylation and ATP synthesis, GO:0042773 (ATP synthesis coupled electron transport). ATP synthesis fell to about 9% of normal in cybrids (PMID 10788526).
5. Under exercise, the ATP supply of skeletal muscle fibres, CL:0008002 (skeletal muscle fiber), falls short of demand. This **leads to** an energy crisis in the fibre. *Inferred* by analogy with other metabolic myopathies (Berardo et al. 2010, PMID 20425236: *"recurrent myoglobinuria and exercise intolerance are common to all three types"*).
   - **Branch 5a:** The respiratory block also impairs fatty acid β-oxidation flux. This **results in** accumulation of acylcarnitines that mimics MADD, plus low muscle carnitine (PMID 23616164). The mechanism is *inferred*: a redox (NADH/FADH₂) backlog.
   - **Branch 5b:** Pyruvate is diverted to lactate, CHEBI:24996 (lactate). *Inferred* general feature of respiratory-chain myopathy.
6. ATP depletion **leads to** failure of sarcolemmal ion pumps, calcium overload and necrosis of muscle fibres (rhabdomyolysis). *Inferred*, a general mechanism of rhabdomyolysis that has not been studied specifically in this disease.
7. Myoglobin, CHEBI:7044 (myoglobin), and creatine kinase are released into the blood. This **results in** myoglobinuria, UBERON:0001088 (urine), and raised CK.
8. Myoglobin load on the renal tubules **can lead to** acute kidney injury, affecting CL:0002306 (epithelial cell of proximal tubule) in UBERON:0002113 (kidney). *Inferred* general complication.

**Further detail:**
- **Upstream vs downstream:** steps 1–3 are the primary molecular lesion; steps 4–8 follow on.
- **Immune involvement:** none described.
- **Omics:** no transcriptomic, proteomic, metabolomic, single-cell or CRISPR data exist for this entity.
- **Cellular compartment:** GO:0005743 (mitochondrial inner membrane).

## 7. Anatomical structures affected

- **Primary:** UBERON:0001134 (skeletal muscle tissue); CL:0008002 (skeletal muscle fiber). Involvement is mosaic, fibre by fibre.
- **Secondary:** UBERON:0002113 (kidney), through myoglobinuric kidney injury (inferred). Body systems: muscular, with secondary urinary involvement.
- **Tissue specificity:** the variant is largely limited to muscle and is low or absent in blood and fibroblasts (PMIDs 8630495, 10980727).
- **Subcellular:** GO:0005743 (mitochondrial inner membrane), complex IV.
- **Lateralization:** bilateral and generalized.

## 8. Temporal development

- **Onset:** early childhood with weekly episodes (PMID 23616164), or adulthood (27 years, PMID 21163656; 41 years, PMID 41679129).
- **Onset pattern:** acute episodes on a background of chronic exercise intolerance.
- **Course:** episodic and relapsing for life. Episodes may become less frequent with age as activity is self-limited (PMID 23616164).
- **Remission:** spontaneous between episodes.
- **Critical periods:** periods of exertion.
- **Disease stages:** no staging system exists.

## 9. Inheritance and population

- **Inheritance:** mitochondrial, HP:0001427 (Mitochondrial inheritance). In practice cases are sporadic: no maternal transmission was documented in the cases retrieved, and McFarland 2004 calls the variant *"sporadic"*.
- **Penetrance and expressivity:** depend on heteroplasmy. Expressivity varies (single vs recurrent episodes).
- **Not applicable or not documented:** anticipation, founder effects, consanguinity and carrier frequency.
- **Prevalence and incidence:** unknown. There are about six published index cases.
- **Sex:** cases include men (PMIDs 14733964 male per summary, 23616164, 21163656) and a woman (PMID 41679129). No sex ratio can be estimated.
- **Geography:** reports come from the USA, UK, Denmark and Australia.

## 10. Diagnostics

**Laboratory tests:**
- Serum CK during episodes.
- Urine myoglobin.
- Renal function.
- Lactate.
- Plasma acylcarnitines. These can be misleading: they mimicked MADD in PMID 23616164 (*"Carnitine transporter defect was suspected, because carnitine levels were low in muscle."*).

**Muscle biopsy** (NCIT:C51895, Muscle Biopsy) is central:
- COX histochemistry shows COX-negative fibres (*"Muscle biopsy showed cytochrome c oxidase-negative fibers"*, PMID 41679129).
- Ragged-red fibres may be absent.
- Spectrophotometric assays of the respiratory chain show isolated complex IV deficiency.

**Genetic testing:**
- Sequence the **whole mtDNA in muscle**. Blood can miss the variant: 0.7% in leukocytes (PMID 8630495), absent in blood (PMID 10980727), 6% in blood vs 55% in muscle ([AAN 2025](https://index.mirasmart.com/AAN2025/PDFfiles/AAN2025-003636.html)).
- McFarland 2004 stresses the *"importance of whole mitochondrial genome sequencing"* (PMID 14733964).
- Single-fibre PCR of COX-negative vs COX-positive fibres helps establish pathogenicity.
- Barca et al. 2026 note that mtDNA variants *"are often overlooked in standard genetic panels"* (PMID 41679129).
- Exome sequencing and nuclear-gene panels will miss these variants unless they include mtDNA. Microarray, karyotype, FISH and repeat-expansion testing do not apply.

**Exercise testing:** forearm or cycle testing can show impaired oxidative capacity (inferred from the metabolic-myopathy algorithm, PMID 20425236).

**Differential diagnosis** (PMID 20425236, unless noted):
- Glycogen storage diseases, e.g. McArdle disease
- Fatty acid oxidation defects, e.g. CPT2 deficiency, MADD, carnitine transporter defect
- Other mtDNA variants: cytochrome b (PMID 9894887), mt-tRNA(Ile) (PMID 21324494), mt-tRNA(Phe) (PMID 9066365), m.3243A>T (PMID 23220830)
- Multiple mtDNA deletions (PMID 1929207)
- Statin myopathy, LPIN1 deficiency and RYR1-related disease. These are standard differentials and were not specifically retrieved here.

**Screening:** no newborn or carrier screening exists.

## 11. Outcome and prognosis

- **Survival:** no data. No deaths are reported in the retrieved cases, and patients survived into their fifth decade (aged 43, PMID 23616164).
- **Morbidity:** chronic exercise limitation, plus risk of acute kidney injury during severe episodes (inferred).
- **Prognostic factors:** muscle heteroplasmy level and the proportion of COX-negative fibres (inferred from PMIDs 10788526, 21163656).
- **Quality-of-life instruments:** none studied.

## 12. Treatment

There is no disease-specific therapy.

**Acute treatment of rhabdomyolysis** (standard care, not studied in this disease):
- Aggressive intravenous hydration, NCIT:C66896 (Hydration Therapy)
- Electrolyte management
- Hemodialysis for acute kidney failure, NCIT:C15248 (Hemodialysis)

**Supplements:**
- Carnitine and riboflavin were tried in the MT-CO2 case without effect: *"This led to treatment with riboflavin (100 mg/day for 3 years), again without effect."* (PMID 23616164). CHEBI:17015 (riboflavin).
- Coenzyme Q10, NCIT:C916 (Coenzyme Q10) / CHEBI:46245 (coenzyme Q10), is commonly used in mitochondrial myopathy, but there is no evidence for it in this entity.

**Rehabilitation:** moderate, graded aerobic training is used in mitochondrial myopathies generally. It has not been evaluated in this entity.

**Gene, cell and RNA therapies:** none available. Heteroplasmy-shifting approaches (mitochondrially targeted nucleases, base editors) remain preclinical. I retrieved no specific citation for them.

**Clinical trials and pharmacogenomics:** no NCT trials specific to this entity were found. There are no pharmacogenomic data.

## 13. Prevention

- **Primary prevention:** not applicable. Cases are sporadic.
- **Tertiary prevention:**
  - Avoid strenuous, unaccustomed exertion and, per the OMIM summary, alcohol.
  - Use caution with potentially myotoxic drugs such as statins (anecdotal).
  - Hydrate early and check CK when symptoms appear.
- **Genetic counseling:** NCIT:C15240 (Genetic Counseling). Recurrence risk to offspring is probably low when the variant is absent from blood and germline tissues. This is inferred and the risk is not quantified.
- **Vaccination, screening programs, public health measures, prophylactic drugs:** none.

## 14. Other species

No naturally occurring animal disease has been reported. The MT-CO genes are highly conserved across mammals (OMIA not searched).

## 15. Model organisms

- **Cell models:** 143B ρ0 transmitochondrial cybrids carrying 0%, 97% and 100% MT-CO3 9480del15. They reproduce the biochemical defect (absent COX activity, unstable COX III, failed assembly) but not the tissue-level episodic phenotype (Hoffbuhr et al. 2000, PMID 10788526).
- **Mouse** (NCBITaxon:10090, Mus musculus): mice carrying the mtDNA COI T6589C (V421A) variant are homoplasmic. They show about 50% loss of complex IV activity, hypertrophic cardiomyopathy and growth retardation, with complex IV deficiency in brain, heart, liver and muscle.
  - Sources: patent [US8203030B2](https://patents.google.com/patent/US8203030) and a summary table at [PMC4364530](https://pmc.ncbi.nlm.nih.gov/articles/PMC4364530/table/T4).
  - The primary peer-reviewed paper was not retrieved.
  - Exercise-induced rhabdomyolysis has not been shown, so the model does not reproduce the myoglobinuric phenotype.
- **Limitations:**
  - Nuclear genome editing does not work on mtDNA, so models need cybrid or embryonic stem cell routes.
  - No model reproduces muscle-restricted heteroplasmy together with episodic myoglobinuria.

---

## Key references

| PMID | Citation |
|---|---|
| 8630495 | Keightley JA et al. *Nat Genet* 1996;12:410–6. MT-CO3 15-bp microdeletion. |
| 10788526 | Hoffbuhr KC et al. *J Biol Chem* 2000;275:13994–14003. Cybrid functional study of 9480del15. |
| 10980727 | Karadimas CL et al. *Neurology* 2000;55:644–9. MT-CO1 G5920A nonsense variant. |
| 14733964 | McFarland R et al. *Neuromuscul Disord* 2004;14:162–6. Sporadic MT-CO2 variant with rhabdomyolysis. |
| 23616164 | Vissing CR et al. *Neurology* 2013;80:1908–10. MT-CO2 case with myoglobinuria and acylcarnitine abnormalities. |
| 21163656 | Marotta R et al. *J Clin Neurosci* 2011;18:290–2. MT-CO3 m.9559delC. |
| 41679129 | Barca E et al. *Mol Genet Metab* 2026;147:109767. Novel MT-CO3 variant plus review of mtDNA variants causing rhabdomyolysis. |
| 9450776 | Comi GP et al. *Ann Neurol* 1998;43:110–6. MT-CO1 microdeletion with motor neuron disease (allelic). |
| 20425236 | Berardo A, DiMauro S, Hirano M. *Curr Neurol Neurosci Rep* 2010;10:118–26. Diagnostic algorithm for metabolic myopathies. |

Sources: [MalaCards RM-MT](https://www.malacards.org/card/myoglobinuria_recurrent_2) · [EDGAR OMIM 550500](https://edgar.biocomp.unibo.it/gene_disease_db/disease_static/550500_static.html) · [MedGen 463248](https://www.ncbi.nlm.nih.gov/medgen/463248) · [KEGG H01368](https://www.kegg.jp/entry/H01368) · [Nature Genetics 1996](https://www.nature.com/articles/ng0496-410) · [AAN 2025 abstract](https://index.mirasmart.com/AAN2025/PDFfiles/AAN2025-003636.html) · [PMC5437394](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC5437394/) · [US8203030B2](https://patents.google.com/patent/US8203030) · [PMC4364530](https://pmc.ncbi.nlm.nih.gov/articles/PMC4364530/table/T4) · [PubMed 21163656](https://pubmed.ncbi.nlm.nih.gov/21163656/) · [PubMed 9450776](https://pubmed.ncbi.nlm.nih.gov/9450776/) · Ontology IDs from [EBI OLS4](https://www.ebi.ac.uk/ols4/)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 16 |
| Resolved | 16 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| References weighed for topical relevance | 16 |
| On topic | 12 |
| Off topic | 0 |

All extracted references resolved successfully.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 50 |
| Resolved | 45 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 3 |
| Not in the configured ontologies | 2 |
| Terms whose name was checked | 31 |
| Terms named correctly | 31 |
| Terms named as a **different** term | 0 |

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `HGNC:7422` - called "MT-CO3", "OMIM gene 516050"

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `OMIM:550500` (1 mention)
- `ORPHA:99845` (1 mention), reported as "Orphanet"

45 of 50 terms resolved to a current term; the rest could not be looked up either way.