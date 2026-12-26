---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-26T09:49:59.159550'
end_time: '2026-12-26T09:58:08.702343'
duration_seconds: 489.54
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: GNB2-Related Neurodevelopmental Disorder
  mondo_id: MONDO:0859185
  category: Mendelian
  causal_genes: GNB2
  omim_id: OMIM:619503
  synonyms: NEDHYDF; GNB2-related neurodevelopmental disease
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
  num_turns: 20
  total_cost_usd: 1.2659648899999998
  session_id: 59b29d55-43b0-469d-b6a1-6bdb03df2dff
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 112
  retrieval_calls: 110
  assistant_text_blocks: 2
citation_count: 13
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
  total_terms: 41
  verified: 5
  not_found: 0
  obsolete: 0
  unverifiable: 32
  confabulation_rate: 0.0
  labels_checked: 2
  labels_matching: 2
  not_configured: 4
  not_configured_terms:
  - OMIM:619503
  - MEDGEN:1794184
  - UMLS:C5561974
  - MGI:95784
  service_unreachable: 31
  obsolescence_unchecked: 4
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** GNB2-Related Neurodevelopmental Disorder
- **MONDO ID:** MONDO:0859185 (if available)
- **Causal gene(s):** GNB2
- **OMIM:** OMIM:619503
- **Synonyms:** NEDHYDF; GNB2-related neurodevelopmental disease
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **GNB2-Related Neurodevelopmental Disorder** covering all of the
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

Still gathering sources: I'm pulling the abstracts for the key GNB2 papers now.

The research is finished. Here is the report.

# GNB2-Related Neurodevelopmental Disorder (NEDHYDF): Research Report

**How I scoped this:** The report covers the disorder with MONDO:0859185 (neurodevelopmental disorder with hypotonia and dysmorphic facies), OMIM:619503. It is caused by heterozygous, usually de novo, missense variants in **GNB2**. GNB2 encodes the G-protein β2 subunit (Gβ2): HGNC:4398 (GNB2), 7q22.1, Entrez 2783, Ensembl ENSG00000172354, gene MIM 139390, UniProt P62879. A different, non-syndromic GNB2 heart rhythm disorder (sinus node dysfunction with AV block, p.Arg52Leu) is covered only as related biology. It is not part of the NEDHYDF phenotype.

**Limits on the evidence:**
- **Main cohort paper.** I could not get the full text of the main cohort paper (Tan et al. 2022, PMID 34183358); PubMed and BMJ blocked automated access. Its per-feature frequency table is therefore not reported here.
- **What frequencies are based on.** Frequencies come from the abstract, OMIM's synopsis as mirrored by MedGen, the three Tan p.Ala73Thr patients tabulated by Glassford et al. 2026, and single case reports.
- **OMIM.** omim.org returned HTTP 403.
- **Quotes.** Quotes are verbatim only where marked. Some abstract wording comes from retrieval summaries and may be paraphrased.

---

## 1. Disease Information

**Overview.** NEDHYDF is a congenital neurodevelopmental disorder. Its main features are global developmental delay and hypotonia from birth, variable intellectual disability, and facial dysmorphism.
- OMIM's description, as mirrored on [MedGen 1794184](https://ncbi.nlm.nih.gov/medgen/1794184) and paraphrased: "global developmental delay and hypotonia apparent from birth… variable intellectual impairment… often with speech delay and delayed walking."
- Seizures are generally absent. A few patients have single seizures or late-onset epilepsy.
- Other possible features: congenital heart defects without arrhythmia, nonspecific kidney anomalies, joint contractures or joint hyperextensibility, dry skin, and cryptorchidism.
- Both neurological and non-neurological features vary considerably between patients.

Tan et al. concluded: *"Missense variants in GNB2 cause a congenital neurodevelopmental disorder with variable syndromic features"* (Tan NB et al., J Med Genet 2022;59:511–516, PMID 34183358, DOI 10.1136/jmedgenet-2020-107462; [PubMed](https://pubmed.ncbi.nlm.nih.gov/34183358/)).

**Identifiers**

| Resource | ID |
|---|---|
| MONDO | MONDO:0859185 (neurodevelopmental disorder with hypotonia and dysmorphic facies). OLS xrefs: OMIM:619503, MEDGEN:1794184, UMLS:C5561974. No Orphanet xref. |
| OMIM | 619503 (phenotype); 139390 (GNB2 gene) |
| MedGen / UMLS | 1794184 / C5561974 |
| KEGG DISEASE | H02885 ([KEGG](https://www.kegg.jp/entry/H02885)) |
| ICD-11 | LD90.Y, via KEGG: "Conditions with disorders of intellectual development as a relevant clinical feature" |
| LOVD disease | #06937 ([LOVD](https://databases.lovd.nl/shared/diseases/06937)) |
| Orphanet, ICD-10, MeSH | No disease-specific entry found |

**Synonyms:** NEDHYDF; GNB2-related neurodevelopmental disease, as titled by Lansdon et al. 2021 (PMID 33971351); GNB2-related syndromic intellectual disability.

**Data source type:** All evidence comes from published case reports and case series of individual patients, plus disease-level aggregators (OMIM, MedGen, KEGG, ClinVar). There are no registry or EHR data.

## 2. Etiology

- **Cause.** The disorder is genetic: heterozygous missense variants in GNB2, de novo in nearly all reported patients (PMID 34183358; PMID 31698099; PMID 33971351). One family showed transmission from a mildly affected mother in whom the variant had itself arisen de novo (Glassford et al. 2026, PMID 42328347).
- **Genetic risk factors.** Recurrent variants are p.(Ala73Thr), p.(Gly77Arg), p.(Lys89Glu) and p.(Lys89Thr). p.(Gly77Trp) has also been reported (Section 4).
- **Environmental risk factors.** None are known. Advanced parental age is a general risk for de novo variants, but it has not been studied for GNB2.
- **Protective factors and gene–environment interactions.** None are reported. No data are available in CTD or GWAS resources for this disorder.

## 3. Phenotypes

The cohort data available:
- Tan 2022: 12 unrelated individuals. OMIM counts 11; the paper reports 12. *"All individuals have DD/ID with variable dysmorphism and extraneurologic features."*
- Fukuda 2020: 1 patient, p.Gly77Arg.
- Lansdon 2021: 1 patient, p.Gly77Trp.
- Glassford 2026: 3 family members, p.Ala73Thr.

| Phenotype | HPO term | Frequency / notes | Onset, severity, course |
|---|---|---|---|
| Developmental delay / intellectual disability | not confirmed (OLS lookup failed) | Universal: 12/12 in Tan | Congenital or infantile. Mild with p.Ala73Thr (all 3 Tan A73T patients mild); moderate in the Fukuda patient (DQ 49 at age 5). Static. |
| Hypotonia | HP:0001252 (Hypotonia) | Core feature per OMIM. 1/3 Tan A73T; present in Fukuda, Lansdon? (not stated), and both Glassford brothers | From birth or infancy. "Muscle hypotonia was seen since infancy" (Fukuda). |
| Motor delay | HP:0001270 (Motor delay) | Common. Fukuda: crawled at 26 mo, walked at 5 y. Glassford boys walked at 16 and 23 mo | Infancy |
| Speech delay | HP:0000750 (Delayed speech and language development) | Common. Fukuda: first words at 2 y, two-word phrases at 5.5 y. Speech regression at 8–12 mo in Glassford proband | Infancy |
| Autistic behaviour | HP:0000729 (Autistic behavior) | Listed as common in Tan; 3/3 Tan A73T; both Glassford boys (proband met ASD criteria) | Childhood |
| Facial dysmorphism | HP:0001999 (Abnormal facial shape) | "Prominent" in most patients (OMIM); non-specific gestalt. Reported features include brachycephaly, thick eyebrows or medial eyebrow flaring, thin upper lip, micrognathia, prominent chin, tall forehead, broad nasal tip, widely spaced eyes (Hypertelorism, HP:0000316) | Congenital |
| Seizures | HP:0001250 (Seizure) | Generally absent. Tan A73T P2 had 4–5 generalized seizures from age 14; P1 had one possible episode. Lansdon G77W patient had epilepsy | Late or variable |
| Strabismus | HP:0000486 (Strabismus) | Exotropia (Fukuda; Tan P3); esotropia (both Glassford boys) | Childhood |
| Joint contractures / arthrogryposis | HP:0034392 (Joint contracture) | Fukuda: multiple congenital contractures that gradually improved with physical therapy. OMIM lists contractures or hyperextensibility | Congenital; improving |
| Macrocephaly / overgrowth | HP:0000256 (Macrocephaly); HP:0001548 (Overgrowth) | Lansdon G77W: "overgrowth". Glassford family: macrocephaly in all 3 (mother OFC 61 cm, >97th centile) | Possible expansion of the phenotype |
| Congenital heart defect (no arrhythmia) | none assigned | Occasional (OMIM). 0/3 Tan A73T; transient mild aortic dilatation in one Glassford brother. Fukuda patient had normal ECG and echocardiogram | Congenital |
| Renal anomalies | none assigned | Occasional, nonspecific (OMIM) | — |
| Constipation | not confirmed | Both Glassford brothers | Childhood |
| Brain MRI abnormality | HP:0002500 (Abnormal cerebral white matter morphology) | Variable. Fukuda MRI normal. Glassford brother: periventricular white matter changes and thin corpus callosum. Proband: mild ventricular asymmetry | — |
| Pilocytic astrocytoma | HP:0033680 (Pilocytic astrocytoma) | 1 patient (Glassford younger brother; cerebellar, CNS WHO grade 1, found at 13 mo, resected at 18 mo). The association is unproven | Infancy |
| Feeding difficulties, scoliosis/lordosis, cryptorchidism, dry skin | HP:0011968 (Feeding difficulties); HP:0002650 (Scoliosis) | Listed among MedGen/OMIM features; frequency unknown | — |

**Genotype–phenotype.** According to OMIM, as summarized in search results, patients with A73T "had a somewhat milder phenotype." The Glassford family supports this: the mother earned a master's degree.

**Quality of life.** No formal QoL studies exist (no EQ-5D or SF-36 data). Reported functional burdens include needing orthoses for hypotonia, educational support, and therapy services for autism and speech (PMID 42328347).

## 4. Genetic/Molecular Information

**Gene:** GNB2, HGNC:4398 (GNB2). Reference transcript NM_005273.3. Gβ2 is a 340-amino-acid WD40 β-propeller protein with about 90% identity to Gβ1 (Fukuda 2020, PMID 31698099).

**Reported NEDHYDF variants** (all missense, germline, heterozygous)

| Variant (NM_005273.3) | Evidence | Notes |
|---|---|---|
| c.217G>A p.(Ala73Thr) | Recurrent in Tan (3 patients, P1–P3); familial in Glassford 2026 | ClinVar RCV001582411: pathogenic/likely pathogenic, 5 submissions. Lab-reported gnomAD max MAF 0.01% (PMID 42328347). Milder phenotype. |
| c.229G>A p.(Gly77Arg) | Fukuda 2020; recurrent in Tan | Absent from gnomAD, HGVD and 2KJPN. CADD 31; PolyPhen-2 HVAR 0.921; SIFT 0; Grantham 125. The identical change at Gly77 of GNB1 is pathogenic. LOVD #0000578276. |
| c.229G>T p.(Gly77Trp) | Lansdon 2021 (PMID 33971351) | Patient had epilepsy and overgrowth |
| p.(Lys89Glu), p.(Lys89Thr) | Recurrent in Tan | cDNA not retrieved |
| Fifth Tan variant | — | Identity not retrieved |

**Variant class:** missense only. No loss-of-function (truncating) variants or CNVs have been reported for NEDHYDF.

**Gene constraint (gnomAD, as cited by Fukuda):** missense Z = 3.1 and pLI = 1.0. Fukuda notes this suggests *"GNB2 may be intolerant to pathogenic variants in humans."*

**Functional consequence:**
- Tan: the variants lie *"at the universally conserved shared interface with the Gα subunit,"* and *"modelling suggests weaken this interaction"* (computational evidence).
- Whether this acts as loss-of-function, gain-of-function (for example, free Gβγ signalling) or dominant-negative is **not experimentally established**.
- The missense-only pattern and recurrent hotspots resemble GNB1 encephalopathy.

**Related but distinct allele:** p.Arg52Leu causes familial sinus node dysfunction with AV block (Stallmeyer et al., Circ Res 2017;120:e33–e44, PMID 28219978).
- It is a gain of function: it enhanced GIRK (Kir3.1/Kir3.4) activation.
- hiPSC-cardiomyocyte data (Verkerk et al., BMC Cardiovasc Disord 2026, PMID 42834367) show increased IK,ACh and slower spontaneous firing, rescued by the GIRK blocker XAF-1407.

**Somatic variants:** Somatic activating GNB2 variants occur in tumours and are linked to reduced treatment sensitivity, as noted in PMID 42328347. This is relevant to, but not proof of, the single astrocytoma case. In that tumour, FISH showed a BRAF 7q34 rearrangement or tandem duplication in 55% of cells.

**Modifier genes, epigenetics, chromosomal abnormalities:** None are reported. Karyotype and array CGH were normal in the Fukuda patient.

## 5. Environmental Information

There are no known environmental, lifestyle or infectious contributors. Fukuda explicitly excluded prenatal alcohol exposure in their patient.

## 6. Mechanism / Pathophysiology

**Causal chain** (most steps are inferred; there is no direct functional study of NEDHYDF variants)

1. A germline heterozygous missense variant in GNB2 (hotspots Ala73, Gly77, Lys89) **results in** an amino-acid substitution on the Gα-binding surface of the Gβ2 β-propeller. *Demonstrated in patients (PMID 34183358, 31698099, 33971351).*
2. The substitution **is predicted to weaken** Gα–Gβγ binding in the heterotrimer. *Computational modelling only (PMID 34183358).*
3. Weaker binding **is hypothesized to lead to** abnormal G-protein cycling. Gβγ may be released or available inappropriately, or its effectors (GIRK channels, adenylyl cyclases, PLCβ, and Ca²⁺ channels) may be signalled incorrectly. *Inferred by analogy with GNB1 and with the GNB2 R52L GIRK gain of function (PMID 28219978, 42834367).*
   - **Branch A (cortical development):** Gβ2 normally scaffolds the MP1–MEK1–ERK1/2 complex in migrating neocortical neurons. Knocking down Gβ2 *"impairs the morphogenetic transformation of migrating neurons from multipolar to bipolar and subsequently delays neuronal migration,"* and this was rescued by active MEK1 (Guo et al., Cereb Cortex 2017;27:3414–3426, PMID 28334111; mouse in vivo). Disturbed ERK signalling **may lead to** abnormal cortical development. *Inferred for patient variants.*
   - **Branch B (synaptic and neuronal excitability):** Abnormal GPCR–Gβγ–GIRK and GABA_B signalling **may alter** neuronal excitability. *Inferred; KEGG places H02885 under the GABAergic synapse pathway (hsa04727).*
   - **Branch C (neuromuscular):** Gβ1/Gβ2 localize to the postsynaptic compartment of skeletal muscle. Abnormal signalling **might impair** neuromuscular synapses and contribute to hypotonia or arthrogryposis. *Hypothesis from Fukuda 2020.*
4. Abnormal neurodevelopment **results in** developmental delay, intellectual disability, hypotonia, autism and, occasionally, seizures. *Clinical observation.*
5. Abnormal signalling in non-neural tissues (heart, kidney, connective tissue, growth) **may account for** the variable extraneurological features: occasional heart and kidney defects, contractures, and macrocephaly or overgrowth. *Speculative.*

**GO terms:**
- GO:0005834 (heterotrimeric G-protein complex)
- GO:0007186 (G protein-coupled receptor signaling pathway)
- GO:0007188 (adenylate cyclase-modulating G protein-coupled receptor signaling pathway)
- GO:0007399 (nervous system development)

**CL terms:** CL:0000540 (neuron); CL:0000746 (cardiac muscle cell) and CL:1000409 (myocyte of sinoatrial node), relevant to the GNB2 rhythm phenotype; CL:0000127 (astrocyte), relevant to the astrocytoma case.

**Not available:** No transcriptomic, proteomic, metabolomic, single-cell or CRISPR-screen data exist for this disorder.

## 7. Anatomical Structures Affected

- **Primary:** UBERON:0001017 (central nervous system) and UBERON:0000955 (brain). MRI ranges from normal (Fukuda) to periventricular white matter change with a thin corpus callosum (Glassford).
- **Secondary:** UBERON:0001134 (skeletal muscle tissue), for hypotonia and contractures; UBERON:0000948 (heart), for occasional structural defects; kidney; eye (strabismus).
- **Related GNB2 rhythm phenotype only:** UBERON:0002351 (sinoatrial node) and UBERON:0002352 (atrioventricular node).
- **Subcellular:** GO:0005834 (heterotrimeric G-protein complex), at the inner face of the plasma membrane. No GO ID was confirmed for "plasma membrane."
- **Lateralization:** Not applicable; the disorder is systemic and bilateral.

## 8. Temporal Development

- **Onset:** Congenital. Hypotonia and delay are evident from birth or infancy. Contractures were present at birth in the Fukuda case.
- **Course:** A static neurodevelopmental disorder with no reported regression, apart from early speech regression in one patient. Contractures improved with physical therapy (Fukuda).
- **Late features:** Seizures may begin in adolescence (onset at age 14 in Tan A73T P2).
- **Natural history:** No natural-history studies exist. The oldest reported patients are adults: a 26-year-old in Tan, and the Glassford mother in her 30s.
- **Critical periods:** None defined. Early developmental intervention is the logical window.

## 9. Inheritance and Population

- **Inheritance:** HP:0000006 (Autosomal dominant inheritance). Almost all cases are de novo. The first documented vertical transmission is mother to two sons (PMID 42328347).
- **Expressivity:** Variable. In the Glassford family, the mother was mildly affected and the sons were more affected.
- **Penetrance:** Unknown; apparently high.
- **Mosaicism:** Not assessed. The Glassford methods note that low-level mosaicism could not be excluded.
- **Anticipation, founder effects, consanguinity:** None reported.
- **Prevalence:** Unknown and ultra-rare, with roughly 15–17 published individuals. Overlap between the Fukuda patient and the Tan cohort was not verified.
- **Populations:** Reported in Japanese (Fukuda), Australian-led international (Tan) and US (Lansdon, Glassford) patients.
- **Sex ratio:** Tan A73T P1–P3 were male, the Fukuda patient was female, and the Glassford family includes a female carrier. Data are too limited for a ratio.

## 10. Diagnostics

**Genetic testing**
- **Exome or genome sequencing:** Trio exome or genome sequencing is the diagnostic route in every published case. All variants were found by WES or trio-WES (Fukuda used Agilent SureSelect v6 trio-WES).
- **Gene panels:** GNB2 is on ID panels, for example [PanelApp Australia](https://panelapp-aus.org/panels/250/gene/GNB2/) "Intellectual disability syndromic and non-syndromic."
- **Variant interpretation:** Assess the variant at the Gα-interface hotspots, check de novo status, and compare with paralogous GNB1 pathogenic residues.
- **Other tests:** Chromosomal microarray and karyotype are non-diagnostic (normal in Fukuda). Mitochondrial DNA testing, repeat-expansion testing and FISH have no role.

**Clinical work-up** (no biomarker exists)

| Test | Findings reported |
|---|---|
| Metabolic screening | Normal (Fukuda) |
| EEG | Variable: normal, background slowing, or sharp activity |
| Nerve conduction | Normal (Fukuda) |
| Brain MRI | Normal to non-specific white matter changes |
| Echocardiogram, renal ultrasound | Recommended given occasional structural defects |
| ECG | Fukuda advises that *"electrocardiogram check should be kept in mind,"* given GNB2's rhythm role and an increased heart rate in mutant mice |

**Differential diagnosis**
- GNB1 encephalopathy: shares the Gly77 hotspot and has very similar features (DD, hypotonia, strabismus, tapered fingers). Fukuda notes >70% of GNB1 patients have ID, hypotonia and dysmorphism.
- GNAO1 and GNAI1 disorders.
- GNB5-related autosomal recessive syndrome with sinus bradycardia.
- Other causes of arthrogryposis with hypotonia.
- Macrocephaly/overgrowth syndromes.

**Screening:** No newborn or carrier screening exists. Cascade testing of parents is advised; the Glassford family shows a mildly affected parent can carry the variant.

## 11. Outcome/Prognosis

- **Survival:** No deaths have been reported, and life expectancy data are not available. Adults up to the fourth decade have been described.
- **Morbidity:** Lifelong developmental disability, from mild (A73T; independent adult with a graduate degree) to moderate (G77R, DQ 49). Autism and motor impairment needing orthoses also contribute.
- **Complications:** Seizures (rare, late onset), one possible CNS tumour, and occasional cardiac and renal anomalies.
- **Prognostic factors:** Genotype may matter: A73T appears milder (OMIM; PMID 42328347). There are no prognostic biomarkers.

## 12. Treatment

No disease-specific or targeted therapy exists, and no clinical trials were found. Management is supportive:
- **Physical therapy:** NCIT:C15302 (Physical Therapy), with ankle-foot orthoses. In the Fukuda case, arthrogryposis improved with physical therapy.
- **Occupational therapy:** NCIT:C121351 (Occupational Therapy).
- **Speech therapy** (no NCIT ID confirmed) and applied behaviour analysis for autism (PMID 42328347).
- **Antiseizure medication** as needed (no NCIT ID confirmed).
- **Other symptomatic care:** Strabismus care, constipation management, and tympanostomy tubes for recurrent otitis (PMID 42328347).
- **Surgery:** Resection of the pilocytic astrocytoma in one child, with no recurrence at 2 y 5 mo (PMID 42328347).
- **Cardiac:** NCIT:C94198 (Cardiac Pacemaker) is relevant only to the separate GNB2 R52L rhythm disorder, not to NEDHYDF so far.
- **Experimental:** The GIRK blocker XAF-1407 rescued R52L hiPSC-cardiomyocytes in vitro (PMID 42834367). It has not been tested for NEDHYDF.
- **Not available:** No pharmacogenomic, gene, RNA or cell therapy data exist.

## 13. Prevention

- **Primary prevention:** Not applicable, because the disorder is de novo.
- **Genetic counselling** (NCIT:C15240, Genetic Counseling):
  - Recurrence risk is low (germline-mosaicism level) when parents test negative.
  - If a parent carries the variant, the risk is 50% per pregnancy, and the parent may be mildly affected (PMID 42328347).
  - Prenatal or preimplantation testing is possible once the familial variant is known.
- **Tertiary prevention:** Early developmental therapies; cardiac and renal evaluation; EEG if events occur; ophthalmology review; and, by analogy, ECG surveillance.

## 14. Other Species / Natural Disease

- **Orthologs:** Gnb2 in mouse, NCBITaxon:10090 (Mus musculus), MGI:95784. Gβ1/2/4 are highly conserved paralogs.
- **Natural disease:** No naturally occurring GNB2 disease in animals was found (OMIA not searched successfully).
- **Zoonotic potential:** Not applicable.

## 15. Model Organisms

- **Mouse knockout (IMPC):** CRISPR allele Gnb2em1(IMPC)J on C57BL/6NJ, homozygous ([IMPC](https://mousephenotype.org/data/genes/MGI:95784); [MGI](https://www.informatics.jax.org/marker/phenotypes/MGI:95784)).
  - Six of 17 tested systems were significantly affected: behaviour/neurological (hyperactivity, decreased thigmotaxis), cardiovascular (increased heart rate), vision/eye, haematopoietic and immune (increased leukocytes), and metabolism.
  - Fukuda cites abnormal behavioural responses to light and a shortened RR/PQ/ST interval.
  - Limitations: this is a null allele, while patients carry heterozygous missense variants. Facial dysmorphism and ID-equivalent phenotypes were not modelled.
- **Mouse in utero knockdown:** Gβ2 knockdown in embryonic neocortex delays radial migration through ERK1/2 (PMID 28334111). This supports a neurodevelopmental role.
- **hiPSC-cardiomyocytes:** p.Arg52Leu patient-derived lines model the rhythm phenotype only (PMID 42834367).
- **Missing models:** No knock-in model of NEDHYDF variants (A73T, G77R/W, K89E/T) and no zebrafish or Drosophila model were found. A GNB1 encephalopathy mouse model exists (PMID 43108005) and is a useful comparator.

---

### Key references

- Tan NB et al. Recurrent de novo missense variants in GNB2 can cause syndromic intellectual disability. *J Med Genet* 2022;59:511–516. PMID 34183358. https://pubmed.ncbi.nlm.nih.gov/34183358/
- Fukuda T et al. Exome reports: A de novo GNB2 variant associated with global developmental delay, intellectual disability, and dysmorphic features. *Eur J Med Genet* 2020;63:103804. PMID 31698099. Full text: https://hama-med.repo.nii.ac.jp/record/3608/files/EJMG-63-103804.pdf
- Lansdon LA et al. Second patient with GNB2-related neurodevelopmental disease. *Eur J Med Genet* 2021;64:104243. PMID 33971351. https://pubmed.ncbi.nlm.nih.gov/33971351/
- Glassford M, Jennings C, Slavotinek A. Familial p.(Ala73Thr) variant in GNB2… pilocytic astrocytoma. *Clin Case Rep* 2026;14:e72913. PMID 42328347. https://pmc.ncbi.nlm.nih.gov/articles/PMC13275534/
- Stallmeyer B et al. A mutation in GNB2 causes familial sinus node and AV conduction dysfunction. *Circ Res* 2017;120:e33–e44. PMID 28219978. https://pubmed.ncbi.nlm.nih.gov/28219978/
- Verkerk AO et al. p.Arg52Leu in GNB2 causes gain-of-function… hiPSC-CMs. *BMC Cardiovasc Disord* 2026;26:873. PMID 42834367.
- Guo Y et al. Gβ2 regulates the multipolar–bipolar transition of newborn neurons. *Cereb Cortex* 2017;27:3414–3426. PMID 28334111. https://www.pubmed.gov/28334111/
- MedGen 1794184: https://ncbi.nlm.nih.gov/medgen/1794184
- ClinVar RCV001582411: https://www.ncbi.nlm.nih.gov/clinvar/RCV001582411/
- KEGG H02885: https://www.kegg.jp/entry/H02885
- IMPC Gnb2: https://mousephenotype.org/data/genes/MGI:95784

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
| Terms checked | 41 |
| Resolved | 5 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 32 |
| Not in the configured ontologies | 4 |
| Terms whose name was checked | 2 |
| Terms named correctly | 2 |
| Terms named as a **different** term | 0 |

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `OMIM:619503` (2 mentions)
- `MEDGEN:1794184` (1 mention)
- `UMLS:C5561974` (1 mention)
- `MGI:95784` (6 mentions)

### Terms the ontology service could not be reached for

31 term(s) could not be checked because the ontology service was unreachable (a timeout, 5xx, 408 or 429), not because anything looks wrong with them. Re-run when the service is reachable -- the label cache resumes, so only the unresolved terms are retried:

- `MONDO:0859185` (2 mentions)
- `HP:0001252` (1 mention)
- `HP:0001270` (1 mention)
- `HP:0000729` (1 mention)
- `HP:0001999` (1 mention)
- `HP:0001250` (1 mention)
- `HP:0000486` (1 mention)
- `HP:0034392` (1 mention)
- `HP:0001548` (1 mention)
- `HP:0002500` (1 mention)
- `HP:0002650` (1 mention)
- `GO:0005834` (2 mentions)
- `GO:0007186` (1 mention)
- `GO:0007188` (1 mention)
- `GO:0007399` (1 mention)
- `CL:0000540` (1 mention)
- `CL:0000746` (1 mention)
- `CL:1000409` (1 mention)
- `CL:0000127` (1 mention)
- `UBERON:0001017` (1 mention)
- `UBERON:0000955` (1 mention)
- `UBERON:0001134` (1 mention)
- `UBERON:0000948` (1 mention)
- `UBERON:0002351` (1 mention)
- `UBERON:0002352` (1 mention)
- `HP:0000006` (1 mention)
- `NCIT:C15302` (1 mention)
- `NCIT:C121351` (1 mention)
- `NCIT:C94198` (1 mention)
- `NCIT:C15240` (1 mention)
- `NCBITaxon:10090` (1 mention)

### Terms whose obsolescence could not be checked

4 term(s) resolved, so they exist, but the ontology service was unreachable for the deprecation check -- treat their obsolescence as unknown rather than clean, and re-run to confirm:

- `HP:0000750` (1 mention)
- `HP:0000316` (1 mention)
- `HP:0000256` (1 mention)
- `HP:0011968` (1 mention)

5 of 41 terms resolved to a current term; the rest could not be looked up either way.