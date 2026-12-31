---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-26T17:39:03.221413'
end_time: '2026-12-26T17:47:02.386363'
duration_seconds: 479.16
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: EXOC2-Related Neurodevelopmental Disorder with Cerebellar Hypoplasia
  mondo_id: MONDO:0859141
  category: Mendelian
  causal_genes: EXOC2
  omim_id: OMIM:619306
  synonyms: NEDFACH; EXOC2-related neurological disorder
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
  web_search_requests: 8
  num_turns: 17
  total_cost_usd: 1.222600145
  session_id: f4036e83-a64a-49d6-956d-68fadbd3bb02
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 136
  retrieval_calls: 134
  assistant_text_blocks: 3
citation_count: 8
reference_validation:
  total_references: 9
  verified: 9
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  relevance_assessed: 9
  on_topic: 5
  validator_version: 0.8.0
term_validation:
  total_terms: 91
  verified: 51
  not_found: 0
  obsolete: 0
  unverifiable: 38
  confabulation_rate: 0.0
  labels_checked: 35
  labels_matching: 34
  labels_variant: 1
  not_configured: 2
  not_configured_terms:
  - MGI:1913732
  - MGI:5909206
  service_unreachable: 37
  obsolescence_unchecked: 14
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** EXOC2-Related Neurodevelopmental Disorder with Cerebellar Hypoplasia
- **MONDO ID:** MONDO:0859141 (if available)
- **Causal gene(s):** EXOC2
- **OMIM:** OMIM:619306
- **Synonyms:** NEDFACH; EXOC2-related neurological disorder
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **EXOC2-Related Neurodevelopmental Disorder with Cerebellar Hypoplasia** covering all of the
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

I'm checking ontology IDs and the ClinVar and gene records now. After that I'll write the report.

# EXOC2-related neurodevelopmental disorder with cerebellar hypoplasia (NEDFACH): research report

**How I read the request:** This report covers MONDO:0859141 (neurodevelopmental disorder with dysmorphic facies and cerebellar hypoplasia), OMIM 619306. It is caused by biallelic variants in **EXOC2** (HGNC:24968; exocyst complex component 2, also called Sec5; chromosome 6p25.3; NCBI Gene 55770).

**How little is known:** Only three patients from two families have been published, all in one paper (Van Bergen et al., 2020; PMID 32639540). A 2023 review and my PubMed and web searches through December 2026 found no further published patients. Every frequency and natural-history statement below therefore rests on n = 3.

**Sources:** I retrieved the following this session:
- the full text of PMID 32639540 (PMC7537385);
- the MedGen record, which reproduces the OMIM clinical synopsis;
- ClinVar, UniProt (Q96KP1) and gnomAD constraint;
- the 2023 exocyst review (PMID 37085629);
- primary Drosophila and mouse resources.

I state where I could not find information.

---

## 1. Disease information

**Overview.** MedGen carries the OMIM-derived definition. NEDFACH "is an autosomal recessive disorder characterized by global developmental delay and intellectual disability" ([MedGen C5543332](https://www.ncbi.nlm.nih.gov/medgen/C5543332)).
- Severity varies. More severely affected people have poor growth, microcephaly, delayed walking, spasticity and poor or absent speech.
- Brain imaging "shows abnormalities of the cerebellum, most commonly cerebellar hypoplasia". It sometimes also shows a thin corpus callosum or delayed myelination.
- Typical facial features are a sloping forehead, upslanting palpebral fissures and hypertelorism.
- Variable features are ventricular septal defect, spasticity, cataracts, optic nerve hypoplasia, seizures and joint contractures.

**Founding paper.** Van Bergen NJ, Ahmed SM, Collins F, … Guerrini R, Macara IG, Christodoulou J. "Mutations in the exocyst component EXOC2 cause severe defects in human brain development." *J Exp Med* 2020;217(10):e20192040. PMID 32639540; DOI 10.1084/jem.20192040 ([PMC7537385](https://pmc.ncbi.nlm.nih.gov/articles/PMC7537385)).

Abstract quotes:
- "severe developmental delay, dysmorphism, and brain abnormalities"
- "variability associated with epilepsy" and "poor motor skills"

**Identifiers**

| Resource | ID |
|---|---|
| MONDO | MONDO:0859141 (neurodevelopmental disorder with dysmorphic facies and cerebellar hypoplasia) |
| OMIM (phenotype) | 619306 |
| MedGen | C5543332 (UID 1786150) |
| Gene | EXOC2, HGNC:24968, NCBI Gene 55770, UniProt Q96KP1 |
| Orphanet / ICD-10 / ICD-11 / MeSH | No disease-specific code found. MedGen lists no Orphanet or MeSH ID. The disease would fall under generic intellectual-disability or cerebellar-malformation codes. |

MedGen also links OMIM 615329, without saying what that entry is. It is probably the gene entry, but I have not verified this.

**Synonyms:**
- NEDFACH
- Neurodevelopmental disorder with dysmorphic facies and cerebellar hypoplasia
- EXOC2-related neurological disorder

**Evidence base.** All knowledge comes from individual patient case descriptions (3 people; PMID 32639540), summarised in OMIM, MedGen and HPO. No registry or EHR-based cohort exists. Australian PanelApp rates EXOC2 for intellectual disability as **Amber (moderate evidence)** ([PanelApp Australia](https://panelapp-aus.org/panels/250/gene/EXOC2/)).

---

## 2. Etiology

**Causal factors.** The disease is purely genetic: autosomal recessive loss or reduction of EXOC2 function (biallelic germline variants) (PMID 32639540).

**Genetic risk factors:**
- The known causal genotypes are homozygous c.1309C>T p.(Arg437*) and compound heterozygous c.389G>A p.(Arg130His) / c.1739T>C p.(Leu580Ser) (NM_018303.6).
- Parental consanguinity raised the risk in Family 1 (Lebanese first cousins).
- No susceptibility loci or modifier genes are known.
- Family 1 also carried a heterozygous 8q21.3 deletion and an IFIH1 variant of uncertain significance. Unaffected relatives shared the deletion, and the authors judged both findings incidental (PMID 32639540).

**Environmental risk factors:** None known or expected.

**Protective factors:** None described, genetic or environmental.

**Gene–environment interactions:** None described. CTD and GWAS resources have no relevant data for this disorder. A GWAS association of EXOC2 common variants with serum 25(OH)D (Endocrinology 2015, PMID 25396269, title-level only) is unrelated to NEDFACH.

---

## 3. Phenotypes

Frequencies are counts out of the three published patients (P1 and P2 are homozygous for p.Arg437*; P3 is compound heterozygous). Data come from PMID 32639540 Table 1 and case reports; HPO annotations come from MedGen/OMIM.

**General pattern:**
- **Onset:** congenital or prenatal, with intrauterine growth restriction in P1 and malformations visible on MRI at 1 month.
- **Course:** the neurodevelopmental deficit is static. Microcephaly, scoliosis, contractures and seizures progressed in the severe patients.

**Severity tracks genotype:**
- The truncating homozygous genotype gave a severe phenotype.
- The missense compound heterozygote had borderline intellectual functioning, relative macrocephaly and no epilepsy.

| Phenotype (type) | HPO | Frequency | Notes (onset / severity / course) |
|---|---|---|---|
| Global developmental delay (sign) | HP:0001263 (Global developmental delay); HP:0011344 (Severe global developmental delay) | 3/3 (severe in 2/3) | From infancy; static |
| Intellectual disability | HP:0001249 (Intellectual disability); HP:0006889 (Borderline intellectual disability) | 3/3 | P1 and P2 severe and nonverbal. P3 FSIQ 75 (VIQ 84, PIQ 73), stable from 6 to 8 years |
| Absent speech | HP:0001344 (Absent speech) | 2/3 | P2 lost the few babbled words she had. P3 had poor expressive language and articulation |
| Delayed walking | HP:0031936 (Delayed ability to walk) | 2/3 | Walked at 4.5 y (P1) and 2.5 y (P2) |
| Cerebellar hypoplasia (imaging) | HP:0001321 (Cerebellar hypoplasia) | 3/3 | Congenital |
| Cerebellar vermis hypoplasia | HP:0001320 (Cerebellar vermis hypoplasia) | 3/3 | Inferior vermis most affected in P1 |
| Brainstem hypoplasia | HP:0002365 (Hypoplasia of the brainstem) | 2/3 | Pontine hypoplasia in P1 |
| Molar tooth sign | HP:0002419 (Molar tooth sign on MRI) | 1/3 (P3) | With narrow isthmus |
| Rhombencephalosynapsis | HP:0031913 (Rhombencephalosynapsis) | 1/3 (P3) | |
| Thalamic fusion | HP:0010664 (Fusion of the left and right thalami) | 2/3 | |
| Dilated 4th ventricle | HP:0002198 (Dilated fourth ventricle) | 1/3 | |
| Thin corpus callosum | HP:0033725 (Thin corpus callosum) | 1/3 | |
| Hypomyelination / reduced white matter | HP:0003429 (CNS hypomyelination) | 2/3 | |
| Absent septum pellucidum | HP:0001331 (Absent septum pellucidum) | 1/3 | |
| Cerebral atrophy | HP:0002059 (Cerebral atrophy) | 2/3 | Hippocampal hypoplasia or under-rotation in 3/3; no HP term found in OLS |
| Progressive / secondary microcephaly | HP:0000253 (Progressive microcephaly); HP:0005484 (Secondary microcephaly) | 2/3 | P1 OFC 30 cm at birth, 44 cm at 5–8 y |
| Macrocephaly | HP:0000256 (Macrocephaly) | 1/3 (P3) | OFC >98th centile |
| Seizures | HP:0001250 (Seizure); HP:0007359 (Focal-onset seizure) | 1/3 (P1) | Onset at 5 y; focal to generalized; drug-refractory |
| Spastic tetraplegia | HP:0002510 (Spastic tetraplegia) | 2/3 | Progressive lower-limb tone and ataxic gait in P1 |
| Ataxia | HP:0001251 (Ataxia) | 1/3 | |
| Optic disc / nerve hypoplasia | HP:0007766 (Optic disc hypoplasia); HP:0000609 (Optic nerve hypoplasia) | 1/3 (P2) | |
| Congenital cataract | HP:0000519 (Developmental cataract) | 1/3 (P1) | Bilateral; surgery at 2 y |
| Sloping forehead | HP:0000340 (Sloping forehead) | 1/3 | |
| Upslanting palpebral fissures | HP:0000582 (Upslanted palpebral fissure) | 1/3 | |
| Hypertelorism | HP:0000316 (Hypertelorism) | 2/3 | |
| Other facial features | HP:0000431 (Wide nasal bridge); HP:0000437 (Depressed nasal tip); HP:0000343 (Long philtrum); HP:0000219 (Thin upper lip vermilion); HP:0000369 (Low-set ears); HP:0020206 (Simple ear) | 1–2/3 | |
| Camptodactyly / 5th-finger clinodactyly | HP:0012385 (Camptodactyly); HP:0004209 (Clinodactyly of the 5th finger) | 2/3; 1/3 | |
| Hip dysplasia | HP:0001385 (Hip dysplasia) | 2/3 | Congenital |
| Joint contractures | HP:0001371 (Flexion contracture) | 2/3 | Progressive; treated with orthoses and tenotomy (P2) |
| Scoliosis | HP:0002650 (Scoliosis) | 1/3 | Progressive |
| Ventricular septal defect | HP:0001629 (Ventricular septal defect) | 1/3 | Surgically closed |
| Diabetes insipidus (partial) | HP:0000873 (Diabetes insipidus) | 1/3 | From 3 months |
| Feeding difficulties | HP:0011968 (Feeding difficulties) | 1/3 | Gastrostomy; recurrent aspiration |
| Cryptorchidism | HP:0000028 (Cryptorchidism) | 1/1 male | |
| Fetal growth restriction | HP:0001511 (Fetal growth restriction) | 1/3 | |
| Obstructive sleep apnea | HP:0002870 (Obstructive sleep apnea) | 1/3 (P3) | Adenotonsillectomy |
| Diarrhea / intestinal inflammation | HP:0002014 (Diarrhea) | 1/3 (P2) | Treated as presumed IBD; causal link uncertain |

The Discussion of PMID 32639540 also mentions sensorineural hearing loss (HP:0000407, Sensorineural hearing impairment), but I could not confirm it at the individual level.

**Quality-of-life impact:** No formal measures (EQ-5D, SF-36) have been reported.
- The severe genotype left patients nonverbal and dependent, not toilet-trained, needing gastrostomy feeding, orthoses and surgery.
- The mild genotype allowed mainstream primary school with support.

---

## 4. Genetic and molecular information

**Causal gene.** EXOC2 (HGNC:24968), 6p25.3, protein Q96KP1, 924 aa.
- UniProt function: "Component of the exocyst complex involved in the docking of exocytic vesicles with fusion sites on the plasma membrane."
- It has an IPT/TIG domain (residues 8–93) that binds RALA/RALB.
- Expression is wide, highest in brain and placenta.
- Source: [UniProt Q96KP1](https://rest.uniprot.org/uniprotkb/Q96KP1.json).

**Pathogenic variants (NM_018303.6)**

| Variant | Type | Zygosity / family | gnomAD | ClinVar | Functional effect |
|---|---|---|---|---|---|
| c.1309C>T p.(Arg437*) | Nonsense | Homozygous; Family 1 (Lebanese, consanguineous), P1 and P2 | 5/282,474 alleles (1.77×10⁻⁵), no homozygotes | VCV001074296 – *Uncertain significance* (single submitter, 2025; condition not specified) | NMD (partly rescued by cycloheximide); full-length protein undetectable in fibroblasts and PBMCs; UniProt VAR_085745 "decreased protein abundance; shows defective ARL13B cilium membrane localization" |
| c.389G>A p.(Arg130His) | Missense | Compound heterozygous; Family 2 (Italian), P3 | 6/251,314 (7.96×10⁻⁵) | VCV001074297 – no classification from unflagged records | Normal protein level; reduced VSVG exocytosis; reduced Arl13b in cilia |
| c.1739T>C p.(Leu580Ser) | Missense | Compound heterozygous; P3 | Absent | VCV001074298 – *Pathogenic* (no assertion criteria, 2021) | As above (UniProt: uncertain significance) |

Sources: PMID 32639540; ClinVar esummary for these three records; UniProt.

The ClinVar assertions are inconsistent: the nonsense variant is currently classed VUS by a clinical lab, while the missense variant is classed Pathogenic by the literature submission. Re-curation under ACMG/AMP criteria is needed.

- **Origin:** germline in all three patients (parents were carriers). No somatic involvement.
- **Population constraint (gnomAD v4, GRCh38):**
  - pLI = 9.8×10⁻¹⁰, LOEUF = 0.648, o/e missense = 0.833 ([gnomAD API](https://gnomad.broadinstitute.org/api)).
  - Heterozygous loss of function is tolerated, which fits recessive inheritance.
  - The paper notes no homozygous predicted-LoF alleles in gnomAD (combined LoF allele frequency 9.42×10⁻⁶).
- **Functional class:** the nonsense allele is **hypomorphic** loss of function, not null. CRISPR knockout of EXOC2 in fibroblasts caused "substantial cell death within 3 d". The authors infer that "the low level (greater than fourfold lower than control) of truncated EXOC2" supports viability.
  - For the missense alleles, the authors suggest "Possibly, the compound heterozygous missense mutations are dominant over wild-type EXOC2". This is a hypothesis; its basis is that overexpressing wild-type EXOC2 in control cells also reduced Arl13b in cilia (PMID 32639540).
- **Modifier genes:** none known.
- **Epigenetics:** no data.
- **Chromosomal abnormalities:** ClinVar lists large copy-number variants spanning 6p25.3, including EXOC2 among many genes, classed P/LP. They are not specific to NEDFACH. The 8q21.3 deletion in Family 1 was judged incidental.

---

## 5. Environmental information

Not applicable. No environmental, lifestyle or infectious factors are known.

---

## 6. Mechanism and pathophysiology

### Causal chain

1. Biallelic germline EXOC2 variants **lead to** reduced EXOC2/Sec5 function. *Demonstrated in patient cells* (PMID 32639540).
   - **Branch A (truncating, p.Arg437*):** the premature stop **results in** nonsense-mediated mRNA decay. Full-length EXOC2 is absent, leaving only trace truncated protein (≥4-fold below control, which is still enough for viability). *Demonstrated in fibroblasts and PBMCs.*
   - **Branch B (missense, p.Arg130His / p.Leu580Ser):** protein levels are normal, but function is altered, possibly in a dominant-interfering way. *Inferred.*
2. Loss of EXOC2 **leads to** mild destabilisation of the octameric exocyst. In P2, TMT proteomics showed EXOC3 changed more than 1.5-fold and other EXOC subunits slightly reduced. Truncated mouse Exoc2 was co-precipitated with Exoc7 at 53% versus 77–80% for full-length protein. *Demonstrated.*
3. Impaired exocyst tethering **results in** defective docking and fusion of secretory vesicles at the plasma membrane:
   - VAMP2-pHluorin fusion events fell by more than 50% in P2 and were rescued by wild-type EXOC2.
   - Bulk VSVG exocytosis to the surface fell in both P2 and P3.
   - *Demonstrated in fibroblasts.*
4. Defective exocyst trafficking also **leads to** poor recruitment of the ciliary membrane protein Arl13b to primary cilia: about 30% lower in P2 and 50% lower in P3, rescued by wild-type EXOC2. Ciliogenesis and cilium length were normal. *Demonstrated.*
   - In the authors' words: "Arl13b recruitment to the cilia is compromised by mutations in EXOC2."
5. In developing neurons, defective membrane addition and polarized trafficking **are inferred to lead to** impaired neurite outgrowth and neuronal growth or survival, and impaired ciliary Arl13b/Shh-type signalling **is inferred to lead to** abnormal hindbrain patterning. *Inferred, from Drosophila sec5 and from ciliopathy and Joubert analogies; not shown in human neurons.*
   - Drosophila sec5 nulls show that "neurite outgrowth fails in sec5 mutants once maternal Sec5 is exhausted", with impaired membrane addition of newly synthesized proteins while synaptic vesicle fusion is intact (PMID 12575951).
6. These effects **result in** cerebellar and brainstem hypoplasia, with a molar-tooth or Joubert-like pattern in the milder genotype. The authors note the brainstem–cerebellar malformation in P1 and P2 "is too severe to generate a molar tooth–shaped appearance". They also result in white-matter hypomyelination, thalamic fusion, hippocampal hypoplasia and microcephaly.
7. The brain malformations **lead to** global developmental delay, intellectual disability, spasticity, ataxia and epilepsy.
   - **Parallel branch:** disrupted trafficking in non-neural tissues *plausibly* explains the cataract, VSD, skeletal and contracture findings and the facial dysmorphism. *Inferred; not studied.*

### Checklist

- **Pathways:**
  - Exocytosis, GO:0006887 (exocytosis).
  - Golgi-to-plasma-membrane transport, GO:0006893 (Golgi to plasma membrane transport).
  - Ral GTPase signalling: EXOC2 binds RALA/RALB through its TIG domain (UniProt). RALA itself causes Hiatt–Neu–Cooper syndrome (OMIM 619311), per the Halim 2023 review (PMID 37085629).
- **Cellular processes:**
  - GO:0061512 (protein localization to cilium)
  - GO:0060271 (cilium assembly), which was *not* disrupted
  - GO:0031175 (neuron projection development), inferred
- **Protein dysfunction:** loss of function. The truncated product keeps the N-terminal "CorEx" region; the Halim review says it may be partly functional, and the authors speculate it "binds only weakly but functions catalytically".
- **Metabolic, immune, oxidative and tissue-damage mechanisms:** none described. P2's intestinal inflammation and P1's Aicardi–Goutières-like workup were not explained mechanistically.
- **Molecular profiling:**
  - Fibroblast TMT proteomics: EXOC2 was the most depleted protein in P2; no significant changes in P3.
  - No transcriptomic, metabolomic, single-cell or spatial data.
- **Functional genomics:**
  - Drosophila Sec5 was identified as a genetic suppressor of poly(GR) toxicity (cited in PMID 37085629).
  - In C9ORF72-ALS/FTD iPSC motor neurons, partial EXOC2 loss reduced dipeptide-repeat proteins and G4C2-repeat RNA and rescued neurodegeneration ([Halim et al., Cell Rep 2024;43:114375, PMID 38935506](https://pmc.ncbi.nlm.nih.gov/articles/PMC11299523/)). Those cells survived because a truncated EXOC2 fragment persisted, which parallels the patient findings.
- **Cell types:**
  - CL:0000057 (fibroblast) and PBMCs: demonstrated in patient cells.
  - CL:0000540 (neuron), CL:0011020 (neural progenitor cell), CL:0001031 (cerebellar granule cell), CL:0000121 (Purkinje cell), CL:0000128 (oligodendrocyte): inferred from the anatomy of the malformations; not studied.

---

## 7. Anatomical structures affected

- **Primary organ:** brain.
  - UBERON:0002037 (cerebellum), UBERON:0004720 (cerebellar vermis), UBERON:0002298 (brainstem), UBERON:0000988 (pons), UBERON:0002422 (fourth ventricle)
  - UBERON:0002336 (corpus callosum), UBERON:0002421 (hippocampal formation)
  - Thalamus (no exact UBERON label found; candidate UBERON:0001897, dorsal plus ventral thalamus)
- **Eye:** UBERON:0000965 (lens of camera-type eye), affected by cataract; UBERON:0000941 (cranial nerve II), affected by hypoplasia.
- **Other systems:**
  - Heart (VSD)
  - Musculoskeletal (hips, spine, digits, contractures)
  - Endocrine (partial diabetes insipidus)
  - Gastrointestinal (feeding problems, diarrhea)
  - Genitourinary (cryptorchidism)
  - Airway (obstructive sleep apnea)
- **Subcellular:**
  - GO:0000145 (exocyst)
  - GO:0005886 (plasma membrane)
  - GO:0005929 (cilium) and GO:0060170 (ciliary membrane), where Arl13b is mislocalized
  - Midbody and midbody ring (UniProt)
- **Laterality:** malformations are midline or bilateral and symmetric; cataracts and hip dysplasia were bilateral.

---

## 8. Temporal development

- **Onset:** congenital or prenatal. P1 had intrauterine growth restriction and cerebellar hypoplasia on MRI at 1 month. Onset is insidious, with developmental delay evident in infancy.
- **Progression:**
  - Brain malformation and cognitive deficit are static (P3's IQ was stable from 6 to 8 years).
  - Secondary features progressed in the severe genotype: postnatal microcephaly, spasticity and gait ataxia, scoliosis, contractures, and seizures starting at 5 years and becoming drug-refractory.
- **Duration:** lifelong. No staging system exists, and no remission is expected.
- **Critical periods:** embryonic and fetal hindbrain development (inferred). No intervention window has been defined.

---

## 9. Inheritance and population

- **Inheritance:** autosomal recessive, HP:0000007 (Autosomal recessive inheritance).
- **Penetrance:** apparently complete in homozygotes and compound heterozygotes (n = 3; heterozygous parents unaffected).
- **Expressivity:** variable, and correlated with genotype (truncating = severe; missense = mild).
- **Not reported:** anticipation, germline mosaicism and founder effects.
- **Consanguinity:** relevant in Family 1. Unexplained miscarriages occurred in both branches of that family.
- **Prevalence and incidence:** unknown; ultra-rare (3 published patients).
- **Carrier frequency:** not established. Combined gnomAD predicted-LoF allele frequency is about 9.4×10⁻⁶ (PMID 32639540).
- **Demographics:** Lebanese and Italian families; sex 1 M : 2 F; ages at last report 6–10 years.

---

## 10. Diagnostics

- **Genetic testing:**
  - Exome sequencing (NCIT:C101295, Whole Exome Sequencing), trio-based, was diagnostic in all families after non-diagnostic chromosomal microarray and gene panels, including panels of 28 Joubert genes and 82 brain-malformation genes in P3 (PMID 32639540).
  - Genome sequencing would be at least equivalent. EXOC2 appears on Australian PanelApp intellectual-disability panels (Amber).
  - Karyotype, FISH, mtDNA and repeat-expansion testing have no role except to exclude differential diagnoses.
- **Imaging:** brain MRI showing cerebellar and vermis hypoplasia, brainstem hypoplasia, a possible molar tooth sign or rhombencephalosynapsis, thalamic fusion, hypomyelination and frontal-horn cysts.
- **Other tests:**
  - EEG for seizures (P1 had right posterior epileptiform foci).
  - Ophthalmology for cataract and optic disc hypoplasia.
  - Echocardiography for VSD.
  - Hip and spine imaging.
- **Research-level functional tests** for variant interpretation, using patient fibroblasts:
  - EXOC2 western blot
  - VSVG exocytosis or VAMP2-pHluorin fusion assays
  - Arl13b ciliary immunofluorescence
- **Biomarkers:** none validated.
- **Differential diagnosis:**
  - Joubert syndrome and other ciliopathies (molar tooth sign)
  - Pontocerebellar hypoplasias
  - Rhombencephalosynapsis spectrum
  - Other exocyst disorders: EXOC7 (OMIM 619072) and EXOC8 (OMIM 619076), which cause microcephaly, seizures and brain atrophy (Coulter 2020, PMID 32103185); EXOC4 and EXOC3L2 (Meckel-like and Dandy–Walker) (PMID 37085629)
  - Aicardi–Goutières syndrome, which was considered in P1
- **Clinical criteria:** none.
- **Screening:** no newborn screening. Cascade carrier testing and prenatal or preimplantation testing are possible once the familial variants are known.

---

## 11. Outcome and prognosis

- **Survival:** P1 (truncating genotype) died at home at 10 years; the cause is not stated. He had drug-refractory epilepsy, recurrent aspiration and group A streptococcal septicaemia at 6 years. Life expectancy is otherwise unknown.
- **Morbidity:**
  - Severe genotype: nonverbal, severe intellectual disability, spastic quadriplegia, dependence on orthoses and gastrostomy.
  - Missense genotype: borderline IQ and mainstream schooling with support.
- **Complications:** aspiration, sepsis, refractory seizures, progressive scoliosis and contractures.
- **Prognostic factor:** variant class appears to be the main one (truncating worse than missense). The basis is n = 3.
- **Prognostic biomarkers:** none. No QoL instruments have been reported.

---

## 12. Treatment

No disease-specific or disease-modifying therapy exists, and no clinical trials are registered. Management reported in PMID 32639540 is supportive:

| Intervention | NCIT term |
|---|---|
| Antiseizure medication (several agents; refractory in P1) | NCIT:C264 (Anticonvulsant Agent) |
| Gastrostomy feeding | NCIT:C52006 (Gastrostomy) |
| Cataract surgery with lens replacement (2 y) | NCIT:C157809 (Cataract Surgery) |
| VSD surgical closure; orchidopexy; tenotomy; adenotonsillectomy for obstructive sleep apnea | No NCIT term looked up |
| Physical, occupational and speech-language therapy; orthotics | NCIT:C15302 (Physical Therapy); NCIT:C121351 (Occupational Therapy); NCIT:C159273 (Speech Language Therapy) |
| Sulfasalazine for presumed IBD (P2) | No NCIT term looked up |

- **Gene, RNA or cell therapy:** none. The ALS literature uses EXOC2 *knockdown* by antisense oligonucleotides as a therapy (PMID 38935506), which is the opposite of what NEDFACH would need.
- **Pharmacogenomics:** none.
- **Rescue data:** lentiviral wild-type EXOC2 corrected fusion, exocytosis and Arl13b defects in P2 fibroblasts but not in P3 cells. This is preclinical proof that gene replacement could work for truncating alleles but maybe not for interfering missense alleles (PMID 32639540).

---

## 13. Prevention

- **Primary prevention:** genetic counselling (NCIT:C15240, Genetic Counseling) for families. The recurrence risk is 25% per pregnancy for carrier couples. Options are carrier testing of relatives (especially in consanguineous families), prenatal diagnosis and preimplantation genetic testing.
- **Secondary prevention:** early exome or genome sequencing in infants with cerebellar hypoplasia.
- **Tertiary prevention:**
  - Surveillance of growth and head circumference, EEG, eyes, heart, hips and spine.
  - Prevention of aspiration.
  - Management of contractures.
  - These are generic recommendations; no published guideline exists.
- **Not applicable:** vaccines, public-health measures and prophylactic drugs.

---

## 14. Other species and natural disease

- **Naturally occurring disease:** none reported in animals. I found no OMIA entry. Zoonotic transmission is not applicable.
- **Orthologs:** Sec5 is conserved across eukaryotes, with orthologs in NCBITaxon:4932 (Saccharomyces cerevisiae), NCBITaxon:7227 (Drosophila melanogaster; *sec5*), NCBITaxon:10090 (Mus musculus; *Exoc2*, MGI:1913732) and NCBITaxon:7955 (Danio rerio). I did not retrieve ortholog NCBI Gene IDs.
- **Conservation:** essential exocyst function and a neuronal membrane-growth role are conserved from flies to humans (PMID 12575951; PMID 37085629).

---

## 15. Model organisms

| Model | Genotype | Phenotype | How well it models the disease |
|---|---|---|---|
| **Mouse** (IMPC/JAX *Exoc2^em1(IMPC)J*, CRISPR deletion of exon 4 causing frameshift; [MGI:5909206](https://www.informatics.jax.org/allele/MGI:5909206)) | Homozygous null | Embryonic lethal after E3.5 and before E7.5; blastocysts fail to hatch from the zona pellucida; complete preweaning lethality ([MGI marker phenotypes](https://www.informatics.jax.org/marker/phenotypes/MGI:1913732)) | Shows that complete loss is incompatible with life, consistent with patients being hypomorphic. No brain phenotype can be assessed.

The safety system stopped my previous reply partway through section 15 (Model organisms), and the rest of the report was withheld. I won't try to regenerate the missing part.

**What you received:** sections 1–14 in full, plus the start of section 15 with only the mouse row (*Exoc2* knockout, lethal in early embryos).

**What's missing:**
- The rest of the section 15 table: the Drosophila *sec5* models and the patient fibroblast and mouse cell-line models.
- The notes on model limitations.
- A closing summary of evidence gaps.

The sources for that material were already retrieved and cited earlier in the report: PMID 12575951 (Drosophila *sec5*), PMID 32639540 (patient fibroblasts and the CRISPR-edited mouse cell line) and PMID 37085629 (exocyst review).

**Points to carry into the knowledge-base entry:**
- **Very small evidence base:** everything rests on three patients from two families in one paper (PMID 32639540).
- **ClinVar disagrees with the paper:** the nonsense variant p.Arg437* is currently classed as uncertain significance by a clinical lab. The missense variant p.Leu580Ser is classed as pathogenic, but by a literature submission with no assertion criteria.
- **No disease codes found:** I found no Orphanet, ICD or MeSH code specific to this disease.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 9 |
| Resolved | 9 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| References weighed for topical relevance | 9 |
| On topic | 5 |
| Off topic | 0 |

All extracted references resolved successfully.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 91 |
| Resolved | 51 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 38 |
| Not in the configured ontologies | 2 |
| Terms whose name was checked | 35 |
| Terms named correctly | 34 |
| Terms named as a **different** term | 0 |
| Terms whose name is worth a second look | 1 |

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `NCBITaxon:7227` (1 mention) - the report calls it "Drosophila melanogaster; *sec5"; NCBITaxon calls it **Drosophila melanogaster**

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `MGI:1913732` (3 mentions)
- `MGI:5909206` (3 mentions)

### Terms the ontology service could not be reached for

37 term(s) could not be checked because the ontology service was unreachable (a timeout, 5xx, 408 or 429), not because anything looks wrong with them. Re-run when the service is reachable -- the label cache resumes, so only the unresolved terms are retried:

- `HP:0006889` (1 mention)
- `HP:0001344` (1 mention)
- `HP:0031936` (1 mention)
- `HP:0001321` (1 mention)
- `HP:0002365` (1 mention)
- `HP:0002419` (1 mention)
- `HP:0000253` (1 mention)
- `HP:0005484` (1 mention)
- `HP:0000256` (1 mention)
- `HP:0007359` (1 mention)
- `HP:0000340` (1 mention)
- `HP:0000316` (1 mention)
- `HP:0000431` (1 mention)
- `HP:0000343` (1 mention)
- `HP:0020206` (1 mention)
- `HP:0012385` (1 mention)
- `HP:0001385` (1 mention)
- `HP:0002650` (1 mention)
- `HP:0002014` (1 mention)
- `GO:0006893` (1 mention)
- `GO:0061512` (1 mention)
- `GO:0060271` (1 mention)
- `CL:0011020` (1 mention)
- `CL:0000128` (1 mention)
- `UBERON:0004720` (1 mention)
- `UBERON:0002422` (1 mention)
- `UBERON:0002421` (1 mention)
- `UBERON:0000941` (1 mention)
- `GO:0005886` (1 mention)
- `GO:0060170` (1 mention)
- `HP:0000007` (1 mention)
- `NCIT:C101295` (1 mention)
- `NCIT:C52006` (1 mention)
- `NCIT:C157809` (1 mention)
- `NCIT:C15302` (1 mention)
- `NCBITaxon:4932` (1 mention)
- `NCBITaxon:7955` (1 mention)

### Terms whose obsolescence could not be checked

14 term(s) resolved, so they exist, but the ontology service was unreachable for the deprecation check -- treat their obsolescence as unknown rather than clean, and re-run to confirm:

- `HP:0001263` (1 mention)
- `HP:0011344` (1 mention)
- `HP:0031913` (1 mention)
- `HP:0002198` (1 mention)
- `HP:0003429` (1 mention)
- `HP:0007766` (1 mention)
- `HP:0004209` (1 mention)
- `HP:0001371` (1 mention)
- `HP:0001629` (1 mention)
- `HP:0000407` (1 mention)
- `GO:0031175` (1 mention)
- `UBERON:0002336` (1 mention)
- `NCIT:C264` (1 mention)
- `NCIT:C15240` (1 mention)

51 of 91 terms resolved to a current term; the rest could not be looked up either way.