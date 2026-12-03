---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-01T17:14:58.218694'
end_time: '2026-12-01T17:26:01.557420'
duration_seconds: 663.34
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: DIDA Syndrome
  mondo_id: MONDO:0980712
  category: Mendelian
  causal_genes: OSBPL2
  omim_id: OMIM:621400
  synonyms: DIDA; Dyschromatosis, Ichthyosis, Deafness, and Atopic Disease syndrome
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
  web_search_requests: 6
  num_turns: 31
  total_cost_usd: 2.3794158299999997
  session_id: c75ea757-764b-444b-92f5-9070fee44667
  stop_reason: end_turn
  permission_denials: 3
  denied_tools:
  - Bash
  tool_calls: 114
  retrieval_calls: 111
  assistant_text_blocks: 2
citation_count: 32
reference_validation:
  total_references: 35
  verified: 35
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 18
  quotes_valid: 16
  quotes_unsupported: 2
  unsupported_quote_references:
  - PMID:25759012
  - PMID:38701954
  quotes_not_checkable: 1
  relevance_assessed: 35
  on_topic: 15
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 39
  verified: 33
  not_found: 0
  obsolete: 0
  unverifiable: 6
  confabulation_rate: 0.0
  labels_checked: 13
  labels_matching: 10
  labels_variant: 3
  unresolvable_prefixes:
  - EXT_ID
  - Rhea
  - MGI
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** DIDA Syndrome
- **MONDO ID:** MONDO:0980712 (if available)
- **Causal gene(s):** OSBPL2
- **OMIM:** OMIM:621400
- **Synonyms:** DIDA; Dyschromatosis, Ichthyosis, Deafness, and Atopic Disease syndrome
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **DIDA Syndrome** covering all of the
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


## Output

Brief status: OMIM and the publisher page block automated fetches, so I'm getting the key DIDA paper's details (PMID 38701954) from Europe PMC, conference abstracts, and NCBI/Monarch records.

# DIDA Syndrome (Dyschromatosis, Ichthyosis, Deafness, and Atopic Disease), OSBPL2-related: Research Report for a Disease Knowledge Base

**Scope.** This report covers MONDO:0980712 / OMIM #621400. The disease is caused by **biallelic (compound heterozygous) variants in *OSBPL2*** (oxysterol-binding protein-like 2; HGNC:15761; OMIM *606731; 20q13.33). It should not be confused with the allelic disorder **DFNA67** (OMIM 616340), which is autosomal dominant nonsyndromic hearing loss caused by heterozygous *OSBPL2* frameshifts. DFNA67 data appear below only where they bear on OSBPL2 biology or on the deafness component.

**Access limits.** Several sources blocked automated access: omim.org (HTTP 403), the ScienceDirect full text of the index paper, Orphanet (bot check), gnomAD browser, NCBI GTR and NCBI Gene (reCAPTCHA). OMIM content was obtained indirectly from OMIM's ClinVar submissions and the OMIM-derived MedGen and Monarch records. Patient-level data come from the Monarch phenopacket-store. Only the abstract of the index paper was available, not the full text.

**Ontology IDs.** IDs are given only where they were retrieved in this session. Terms suggested without a retrieved ID are marked "(ID to be mapped)".

---

## 1. Disease Information

**Overview.** DIDA is an ultra-rare autosomal recessive genodermatosis-plus-deafness syndrome. It was first described in 2024 in one Chinese family (identical twin brothers). The index paper describes "a novel inherited condition called Dyschromatosis, Ichthyosis, Deafness, and Atopic Disease (DIDA) syndrome" that is "caused by compound heterozygous variants in the oxysterol-binding protein-related protein 2 (OSBPL2) gene" (Wang Y et al., *Biochim Biophys Acta Mol Basis Dis* 2024;1870(5):167207; **PMID 38701954**; DOI 10.1016/j.bbadis.2024.167207; abstract via [Europe PMC](https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:38701954%20AND%20SRC:MED&resultType=core&format=json)).

The OMIM-sourced MedGen definition describes "an autosomal recessive disorder" with:
- generalized hyperpigmentation with hypopigmented spots
- ichthyosis
- sensorineural hearing loss
- atopic dermatitis, asthma and allergic rhinitis

It adds that heterozygous *OSBPL2* mutation causes DFNA67 ([MedGen C6065925](https://www.ncbi.nlm.nih.gov/medgen/?term=621400)).

**Identifiers**

| Resource | ID | Source |
|---|---|---|
| OMIM (phenotype) | #621400 | [MedGen](https://www.ncbi.nlm.nih.gov/medgen/?term=621400), [Monarch](https://api.monarchinitiative.org/v3/api/entity/MONDO:0980712) |
| MONDO | MONDO:0980712. Parents: MONDO:0002254 (syndromic disease), MONDO:0003847 (hereditary disease) | [Monarch](https://api.monarchinitiative.org/v3/api/entity/MONDO:0980712); [OLS4](https://www.ebi.ac.uk/ols4/api/ontologies/mondo/terms?obo_id=MONDO:0980712) |
| MedGen / UMLS | MedGen UID 1896154; UMLS CUI C6065925 | MedGen, Monarch xrefs |
| OMIM (gene) | *606731 (OSBPL2) | HGNC; ClinVar OMIM SCVs |
| Orphanet | Not determined; the site blocked access. HGNC lists an Orphanet gene ID 422342 for *OSBPL2* | [HGNC](https://rest.genenames.org/fetch/symbol/OSBPL2) |
| ICD-10 / ICD-11 / MeSH | No disease-specific code or descriptor found. The index paper is indexed under the MeSH headings *Deafness*, *Ichthyosis*, *Phospholipase C beta*, *Keratinocytes*, *Oxysterol Binding Proteins* | Europe PMC record of PMID 38701954 |

**Synonyms.** DIDA; DIDA syndrome; "Dyschromatosis, ichthyosis, deafness, and atopic disease" (MedGen, Monarch). MONDO and OLS4 list no synonyms or definition.

**Data provenance.** All knowledge comes from **individual-patient data from one family (n = 2)**, reported in a conference abstract (ISID 2023, LB1729) and the 2024 index paper. Curated resources (OMIM, HPO annotations, Monarch, ClinVar OMIM SCVs) and two GA4GH phenopackets ([phenopacket-store/OSBPL2](https://github.com/monarch-initiative/phenopacket-store/tree/main/notebooks/OSBPL2)) re-aggregate that same family. No EHR or registry data exist.

---

## 2. Etiology

**Causal factors.** The cause is genetic: biallelic loss-of-function / hypomorphic variants in *OSBPL2*, inherited in trans.

The OMIM allelic-variant text, submitted to ClinVar as SCV007095879, reads: "In 2 Chinese identical twin brothers with dyschromatosis, ichthyosis, deafness, and atopic disease (DIDA; 621400), Wang et al. (2024) identified compound heterozygosity for mutations in the OSBPL2 gene… The unaffected parents were each heterozygous for 1 of the mutations" ([ClinVar VCV004526565 via E-utilities](https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=clinvar&id=4526565&rettype=vcv&is_variationid)).

**Genetic risk factors**
- The only established factor is biallelic *OSBPL2* variants (Section 4).
- No susceptibility loci, GWAS signals or modifier genes have been reported. The GWAS Catalog page for *OSBPL2* rendered no data.
- **Possible modifier pathway (hypothesis only).** The disease mechanism converges on PLCB3. *PLCB3* polymorphisms "were associated with human AD" (Ando T et al., *Cell Rep* 2014; **PMID 24412367**). Whether *PLCB3* variation modifies DIDA has not been studied.

**Environmental risk factors.** None reported. Family history is relevant: consanguinity was not reported, and the parents were heterozygous carriers.

**Protective factors.** None reported, genetic or environmental.

**Gene–environment interactions.** There are no human DIDA data.
- In an *OSBPL2*-disrupted pig model of the allelic hearing loss, "High-fat diet (HFD) feeding aggravated the development of HL and led to more severe hypercholesterolaemia" (Yao J et al., *J Genet Genomics* 2019; **PMID 31451425**). This is model-organism evidence and not established for DIDA.
- *OSBPL2* expression is down-regulated by 25-hydroxycholesterol via p53/SREBF2/NFYA (Wang Q et al., *J Steroid Biochem Mol Biol* 2019; **PMID 30391516**; title-level evidence only).

---

## 3. Phenotypes

Phenotype annotations are from OMIM-derived HPO annotations (Monarch; evidence ECO:0006017, PMID 38701954) and per-patient phenopackets (Patient II:1 and II:2; both male; disease onset **5 years** (P5Y); age at last encounter **23 years**) ([phenopacket-store](https://api.github.com/repos/monarch-initiative/phenopacket-store/contents/notebooks/OSBPL2)).

| Phenotype | HPO | Type | Frequency (n = 2) | Notes |
|---|---|---|---|---|
| Ichthyosis | HP:0008064 | Clinical sign (skin) | 2/2 | Core feature. The 2023 abstract calls it "skin keratosis" |
| Hyperkeratosis | HP:0000962 | Sign / histology | 1/1 assessed (II:1; not assessed in II:2) | Epidermal hyperkeratosis with hyperproliferation (biopsy) |
| Generalized hyperpigmentation | HP:0007440 | Sign (dyschromatosis) | 1/1 assessed | "generalized hyperpigmentation with hypopigmented spots" (MedGen) |
| Hypopigmented macule | HP:0020073 | Sign (dyschromatosis) | 1/1 assessed | — |
| Facial telangiectasia | HP:0007380 | Sign | 2/2 | — |
| Sensorineural hearing impairment | HP:0000407 | Sign / symptom | 2/2 | Severity, laterality and audiometric profile not available in retrieved sources |
| Atopic dermatitis | HP:0001047 | Sign / symptom | 1/2 (II:2 observed; II:1 explicitly excluded) | II:1 instead coded as eczematoid dermatitis |
| Eczematoid dermatitis | HP:0000964 | Sign | 1/1 assessed (II:1) | — |
| Asthma | HP:0002099 | Symptom / sign | 2/2 | — |
| Chronic rhinitis (allergic rhinitis per MedGen) | HP:0002257 | Symptom | 2/2 | — |
| Hyperthyroidism | HP:0000836 | Endocrine / lab | 1/2 (II:2 observed; II:1 excluded) | Unclear whether it belongs to the syndrome |
| Inheritance | HP:0000007 | Autosomal recessive | — | — |

**Laboratory and tissue findings (human).** From ISID 2023 abstract LB1729 (Wang Y, Zhao A, et al., "Study of OSBPL2-induced skin keratinization disorders via PLCB3"; [ISID 2023 Late-Breaking Abstracts, p. 29](https://isid2023.org/wp-content/uploads/2023/05/ISID_LateBreaking-Abstracts_Final-050523.pdf)):
- "the expression of OSBPL2 protein was significantly lower than in normal individuals."
- "The proliferation level of patient epidermis was higher than in normal individuals (P<0.01, P<0.05), and the expression of the terminal differentiation marker Involucrin was decreased (P<0.0001)."
- "both patient epidermis and OSBPL2 deficient cells showed a decrease in PLCB3 expression."

Serum IgE, eosinophil counts and thyroid function values were not available in retrieved sources.

**Characteristics**
- **Onset:** childhood. Disease onset is recorded at age 5 years in both twins; per-feature onset ages were not given.
- **Severity:** not quantified. Atopic disease involves skin, airways and nose in both twins.
- **Progression:** not described for DIDA. In the allelic DFNA67, hearing loss is progressive: "Onset… is in childhood, initially affecting the high frequencies and progressing to profound deafness in adulthood" (Thoenes M et al., *Orphanet J Rare Dis* 2015; **PMID 25759012**). Whether the DIDA hearing loss progresses has not been reported.
- **Expressivity:** varies even between the identical twins (atopic dermatitis vs eczematoid dermatitis; hyperthyroidism in one).

**Quality of life.** No QoL data (EQ-5D, DLQI, SF-36) have been published. Burden would be expected from chronic ichthyosis, eczema, asthma and hearing impairment, but this is not measured.

---

## 4. Genetic / Molecular Information

**Causal gene: *OSBPL2*.**
- Identifiers: HGNC:15761; NCBI Gene 9885; Ensembl ENSG00000130703; OMIM *606731; UniProt Q9H1P3 (OSBL2_HUMAN, 480 aa; alias ORP2 / ORP-2, KIAA0772).
- MANE Select transcript: NM_144498.4 / ENST00000313733.9.
- Location: 20q13.33 ([HGNC](https://rest.genenames.org/fetch/symbol/OSBPL2); [UniProt](https://rest.uniprot.org/uniprotkb/Q9H1P3.json)).
- GRCh38 gene span: chr20:62,231,922–62,296,213 per MGI's ortholog table, or 62,238,521–62,296,183 per ClinVar's gene record.
- UniProt lists the gene for DFNA67 (MIM 616340) and DIDA (MIM 621400). The DIDA entry is worded as "may be caused by variants" in the gene.

**Pathogenic variants (DIDA)**

| Allele | HGVS (normalized) | OMIM / legacy notation | GRCh38 | Class / consequence | Classification |
|---|---|---|---|---|---|
| 1 | NM_144498.4:c.-128-1G>C (phenopacket-store; ClinVar VCV003342674) | 606731.0003; "c.128-1G-C" or "c.-128-1G-C"; "IVS1, G-C, -1" | NC_000020.11:g.62256056G>C | Intron 1 canonical splice-acceptor. "shown to induce skipping of exon 2 with disruption of the reading frame" (OMIM text) | Pathogenic (OMIM, VCV004526565, no assertion criteria). The same HGVS change is classified **VUS** in VCV003342674 (criteria provided, single submitter, condition "not provided", evaluated 2026-09-09) |
| 2 | NM_144498.4:c.\*9_\*18del (3′-shifted; phenopacket-store) | 606731.0004; "c.1443+1_1443+10del"; "10-BP DEL, NT1443+1, 3-PRIME UTR" | NC_000020.11:g.62293896_62293905del (VCF chr20:62293887 AGGGCCTGGAG>A) | 10-bp 3′-UTR deletion. The OMIM text reports "reduced mRNA and protein expression" for the mutant in transfected cells | Pathogenic (OMIM, VCV004526564, no assertion criteria) |

Sources: [ClinVar esummary](https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=clinvar&id=4526565,4526564,3342674&retmode=json); phenopacket JSONs. The cohort file notes "HGVS nomenclature corrected by inspection for both variants."

- **Allele frequency:** both alleles are absent from 600 controls, ESP6500, 1000 Genomes, ExAC and gnomAD (OMIM text in SCV007095879). Constraint metrics (pLI/LOEUF) could not be retrieved because the gnomAD browser did not render.
- **Origin:** germline, biallelic in trans, confirmed by parental testing. No somatic involvement.
- **Functional consequence:** loss of function / reduced expression (hypomorphic or null). Patient epidermis "showed reduced OSBPL2 mRNA and protein levels compared to control skin" (OMIM text). Both alleles are noncoding (5′-UTR-intron splice acceptor and 3′-UTR deletion), which matters for variant detection (Section 10).
- **ACMG/AMP assessment (this report's own analysis, not a published classification):**
  - Supporting evidence: PM2 (absent from population databases), PM3 (in trans, confirmed by parental testing), PS3-level evidence at reduced strength (splicing and expression studies).
  - Segregation evidence is minimal: monozygotic twins count as a single informative meiosis set, and there is one family.
  - The discordant VUS call for allele 1 shows that independent support is still needed.

**Allelic disorder (DFNA67, OMIM 616340): context for genotype–phenotype contrast**

| Variant | Report |
|---|---|
| c.141_142delTG (p.Arg50Alafs\*103) | German family (**PMID 25759012**) |
| c.153_154delCT (p.Gln53Argfs\*100) | 7-generation Chinese family; also a missense c.583C>A (p.Leu195Met) (Xing G et al., *Genet Med* 2015; **PMID 25077649**) |
| c.158_159delAA (p.Gln53Argfs\*100) | Mongolian family, "autosomal dominant" (Wu N et al., *BMC Med Genet* 2019; **PMID 30894143**) |
| De novo p.Gln53 frameshift | 1 of 607 deafness families (0.16%); p.Gln53 described as a hotspot (Gu XN et al., *Zhonghua Yi Xue Za Zhi* 2025; **PMID 41017354**) |

- ClinVar lists additional pathogenic or likely pathogenic DFNA67 frameshifts: c.156_157del, c.158_159del, c.160_164del (p.Glu54fs) and c.180_181del (p.His60fs). OMIM numbers the original two as 606731.0001 and .0002.
- Mechanism contrast: "DFNA67 is a toxic proteinopathy… Mutant OSBPL2 accumulated intracellularly and bound to macroautophagy/autophagy proteins" (Koh YI et al., *Autophagy* 2022; **PMID 35253614**). DIDA instead involves reduced-expression alleles in trans with unaffected heterozygous parents. This supports a recessive loss-of-function mechanism distinct from the dominant toxic-protein mechanism of DFNA67 (an inference).

**Modifier genes.** None identified. *PLCB3* is a candidate modifier on mechanistic grounds (Section 6).

**Epigenetics.** No data.

**Chromosomal abnormalities.** None reported. Not applicable.

---

## 5. Environmental Information

- **Environmental factors, toxins, occupational exposures:** none reported for DIDA.
- **Lifestyle:** none reported for DIDA. Dietary fat worsens hearing loss and hypercholesterolaemia in *OSBPL2*-disrupted pigs (**PMID 31451425**), a model-organism finding.
- **Infectious agents:** not applicable.

---

## 6. Mechanism / Pathophysiology

### Ordered causal chain

1. **Biallelic noncoding *OSBPL2* variants** (c.-128-1G>C splice-acceptor in trans with c.\*9_\*18del 3′-UTR deletion) **lead to** exon 2 skipping and frameshift (allele 1), and **result in** reduced mRNA and protein output (allele 2). *Demonstrated in vitro (OMIM summary of PMID 38701954).*
2. Reduced transcripts **lead to** low OSBPL2/ORP2 protein in patient epidermis. *Demonstrated in patient skin (ISID LB1729; OMIM text).*
3. Loss of OSBPL2 **removes** its stabilizing interaction with PLCB3: "OSBPL2 effectively inhibits the ubiquitylation of PLCB3, thereby stabilizing PLCB3." Therefore "OSBPL2 variants lead to enhanced ubiquitination and subsequent degradation of PLCB3" (**PMID 38701954**). *Demonstrated in HEK293/HaCaT cell systems.* The abstract adds that "the degradation rate of PLCB3 was accelerated in OSBPL2-deficient cells" (LB1729).
4. Reduced PLCB3 (EC 3.1.4.11; hydrolyses PI(4,5)P2 to IP3 + DAG, Rhea:33179) **is proposed to alter** keratinocyte signaling "probably through the regulation of the ERK pathway and the cell cycle" ([UniProt Q01970](https://rest.uniprot.org/uniprotkb/Q01970.json), citing PMID 38701954). *The ERK and cell-cycle link is inferred ("probably").*
5. This **leads to** keratinocyte **hyperproliferation and delayed terminal differentiation**, with reduced involucrin. *Demonstrated in patient epidermis and OSBPL2-KO HaCaT cells.* Causality is supported by partial rescue: "after supplementing PLCB3 in OSBPL2-deficient cell lines, the affected proliferation and terminal differentiation levels of cells were partially restored" (LB1729).
6. This **results in** epidermal hyperkeratosis, "characterized by aberrant proliferation and delayed terminal differentiation" (**PMID 38701954**), which **manifests as** clinical **ichthyosis**.

**Branch A: deafness.** *Inferred for DIDA. The steps are demonstrated in OSBPL2-deficient animal and cell models of the allelic hearing loss.*
- OSBPL2 is "prominently expressed in stereocilia of cochlear outer and inner hair cells" (mouse; **PMID 25759012**).
- Loss of OSBPL2 **reduces AMPK activity and up-regulates SREBP2**: "Osbpl2/osbpl2b-KO resulted in a reduction of AMPK activity and up-regulation of Srebp2/srebp2" (Wang H et al., *Cell Death Dis* 2019; **PMID 31427568**). This **leads to** increased cholesterol biosynthesis, ROS and SQLE induction (**PMID 31356817**).
- In parallel, loss of OSBPL2 **impairs** autophagy via AMPK–TFEB, with lipid-droplet accumulation and apoptosis (Wang X et al., *Cell Signal* 2026; **PMID 42191057**).
- It **raises** ciliary PI(4,5)P2 and **impairs** Shh signaling: "OSBPL2 deficiency led to a significant increase of PI(4,5)P2 on the cilia membrane" (Shi H et al., *JCI Insight* 2022; **PMID 35041619**).
- It **disrupts** stria vascularis tight junctions via NF-κB: "significant SV leakage was detected in cochleae of 10-month-old Osbpl2-KO mice" (Yang Q et al., *Hear Res* 2025; **PMID 40975921**).
- These changes **lead to** hair-cell degeneration and apoptosis, which **results in** progressive sensorineural hearing loss (pig: **PMID 31451425**; mouse: **PMID 35041619**).
- **Conflicting evidence:** Koh et al. reported that "osbpl2 knockout mice… did not" develop hearing loss, while transgenic mice expressing mutant OSBPL2 did (**PMID 35253614**). Hearing loss from pure loss of function is therefore model-dependent. The DIDA twins are the main human evidence that biallelic reduced-function alleles are associated with sensorineural hearing loss.

**Branch B: atopic disease.** *Hypothesis; not tested in DIDA.*
- Reduced PLCB3, if it extends to immune cells, **could** enable mast-cell STAT5 hyperactivity. In mice, "phospholipase C-β3 (PLC-β3)-deficient mice spontaneously develop AD-like skin lesions". Mast cells increase "because of the increased Stat5 and reduced SHP-1 activities", and "Mast cells were required for both AD models" (Ando T et al., *Cell Rep* 2014; **PMID 24412367**).
- PLC-β3 "constitutively interacts with FcɛRI, Lyn, and SHP-1" (Xiao W et al., *Immunity* 2011; **PMID 21683628**).
- A second, also untested, route: the defective cornified barrier (step 6) could promote epicutaneous sensitization, leading to atopic march (asthma, rhinitis).
- OSBPL2 RNA is "Immune cell enhanced" (granulocyte-lineage enriched) in the Human Protein Atlas ([HPA](https://www.proteinatlas.org/ENSG00000130703.json)). This is compatible with an immune-cell role but does not show one.

**Branch C: dyschromatosis, facial telangiectasia, hyperthyroidism.** The mechanism is **unknown**. No melanocyte, vascular or thyroid studies exist.

### Checklist detail
- **Molecular pathways:** OSBPL2–PLCB3 protein stabilization (ubiquitin–degradation axis); phosphoinositide signaling (PI(4,5)P2 → IP3/DAG); ERK/cell-cycle (inferred); AMPK/SREBP2 sterol regulation; AMPK–TFEB autophagy; Shh/primary cilia; NF-κB (cochlea); PLCB3–SHP-1–STAT5 in mast cells (hypothetical for DIDA).
- **Protein function (ORP2):**
  - ORP2 is a lipid-transfer protein that exchanges cholesterol for PI(4,5)P2 at the plasma membrane: "ORP2-mediated enrichment of PM cholesterol was coupled with the removal of phosphatidylinositol 4, 5-bisphosphate" (Wang H et al., *Mol Cell* 2019; **PMID 30581148**). Tetramerization is required for this transfer.
  - It also transfers LDL-derived cholesterol from late endosomes and activates FAK (Takahashi K et al., *EMBO J* 2021; **PMID 34124795**).
  - It regulates F-actin: "ORP2-KO resulted in abnormal F-actin morphology characterized by impaired capacity to form lamellipodia" (Kentala H et al., *FASEB J* 2018; **PMID 29092904**).
  - It is a sterol receptor on lipid droplets (Hynynen R et al., *J Lipid Res* 2009; **PMID 19224871**). Review: Olkkonen VM et al. 2019, **PMID 30716465**.
  - In DIDA the protein defect is quantitative loss of protein (loss of function), not misfolding.
- **Metabolic / lipid changes:** no DIDA patient lipid or lipidomic data. Model data show raised cellular cholesterol and cholesteryl ester (**PMID 31356817**) and hypercholesterolaemia in pigs (**PMID 31451425**).
- **Molecular profiling:** no DIDA transcriptomic or proteomic datasets. Allelic and model data: 877 DEGs in *osbpl2b*−/− zebrafish inner ear and 2,112 DEGs in *Osbpl2*−/− OC-1 cells (Shi H et al., *BBRC* 2020; **PMID 31629475**). The index paper used interactor enrichment (proteomic pull-down) to identify PLCB3 (LB1729).
- **Epigenetic changes, single-cell, spatial, CRISPR screens:** none reported.

**Suggested GO terms**

| Category | Terms |
|---|---|
| Retrieved via UniProt GO annotations of OSBPL2 | cholesterol transport GO:0030301; intracellular cholesterol transport GO:0032367; phospholipid transport GO:0015914; plasma membrane organization GO:0007009; protein homotetramerization GO:0051289; cholesterol binding GO:0015485; cholesterol transfer activity GO:0120020; sterol transfer activity GO:0120015; phosphatidylinositol transfer activity GO:0008526; phosphatidylinositol-4,5-bisphosphate binding GO:0005546 |
| Disease-relevant BP terms (IDs to be mapped) | keratinocyte proliferation; keratinocyte differentiation; epidermis development; cornification; negative regulation of protein ubiquitination; phosphatidylinositol-mediated signaling; sensory perception of sound; cilium assembly; autophagy; mast cell activation |

**Suggested CL terms (IDs to be mapped):** keratinocyte (primary, demonstrated); basal cell of epidermis; cochlear inner hair cell and outer hair cell (model evidence); mast cell (hypothetical); melanocyte (hypothetical, for dyschromatosis).

---

## 7. Anatomical Structures Affected

**Organ level**
- Primary: skin (epidermis) and inner ear (cochlea).
- Atopic involvement: skin, lower airways (asthma) and nasal mucosa (rhinitis).
- Possible: thyroid (hyperthyroidism in 1/2).
- Systems: integumentary, auditory, respiratory, immune, ± endocrine.

**Tissue and cell level**
- Stratified squamous epidermis, where keratinocytes are hyperproliferative with reduced involucrin (demonstrated).
- Cochlear hair cells and stria vascularis (model evidence).
- Expression context: HPA lists OSBPL2 RNA as "Low tissue specificity… Detected in all", with enrichment noted in "Skin – Keratinocyte (other)" and granulocyte/neutrophil lineage enrichment in blood ([HPA JSON](https://www.proteinatlas.org/ENSG00000130703.json)).

**Subcellular level**
- GO CC from UniProt: cytosol GO:0005829; lipid droplet GO:0005811; plasma membrane GO:0005886; cytoplasmic side of plasma membrane GO:0009898; stereocilium GO:0032420; perinuclear endoplasmic reticulum GO:0097038.
- HPA immunofluorescence: cytosol.
- The pathogenic event (PLCB3 ubiquitination and degradation) is presumed cytosolic or at the plasma membrane. This is inferred.

**Suggested UBERON terms (IDs to be mapped):** epidermis; stratum corneum; skin of face (telangiectasia); cochlea; organ of Corti; stria vascularis; bronchus/lung; nasal cavity mucosa; thyroid gland.

**Lateralization.** Not reported for DIDA. Skin findings are described as generalized. In DFNA67, hearing loss is bilateral (**PMID 30894143**).

---

## 8. Temporal Development

- **Onset:** childhood, at about 5 years in both twins (phenopackets, P5Y). Congenital skin findings were not documented in retrieved sources.
- **Progression and stages:** no natural-history data. There are no staging systems.
- **Course:** chronic and lifelong (inferred from genetic etiology and persistence to age 23).
- **Remission:** none reported.
- **Critical periods:** if DFNA67 biology applies, high-frequency hearing loss beginning in childhood (**PMID 25759012**) argues for serial audiometry from diagnosis (inference).

---

## 9. Inheritance and Population

| Parameter | Data |
|---|---|
| Inheritance | Autosomal recessive (HP:0000007; MedGen; Monarch; phenopacket cohort) |
| Prevalence / incidence | Unknown. One family (2 affected identical twins) reported. Europe PMC searches (Dec 2026) found no further DIDA cases and no indexed citing reports |
| Penetrance | Unknown. Both biallelic twins affected; heterozygous parents described as "unaffected". Whether parents had formal audiometry is not stated in retrieved text, and heterozygous DFNA67 hearing loss can begin between 10 and 40 years (**PMID 30894143**) |
| Expressivity | Variable even within the monozygotic pair (atopic dermatitis vs eczematoid dermatitis; hyperthyroidism in one) |
| Anticipation / germline mosaicism | Not reported |
| Founder effects | Not established. The DIDA variants are private. The DFNA67 p.Gln53 frameshift hotspot is described in Chinese and Mongolian families (**PMID 41017354**, **PMID 30894143**) |
| Consanguinity | Not reported. The genotype is compound heterozygous, so consanguinity is not required |
| Carrier frequency | Unknown. Both DIDA alleles are absent from gnomAD |
| Populations / geography | Chinese (Han ethnicity not specified) |
| Sex ratio | 2 males (monozygotic twins). No sex bias can be inferred |
| Age distribution | Patients were 23 years old at last report |

---

## 10. Diagnostics

**Clinical and laboratory**
- **Skin biopsy:** hyperkeratosis; increased epidermal proliferation markers; decreased involucrin; reduced OSBPL2 and PLCB3 immunostaining in patient epidermis (LB1729; OMIM text). These tissue findings are the only disease-specific "biomarkers" reported. They are research-level and not validated.
- **Audiology:** pure-tone audiometry is indicated given sensorineural hearing loss (HP:0000407). Thresholds were not available in retrieved sources.
- **Atopy work-up:** asthma (pulmonary function testing) and allergic rhinitis are clinical diagnoses. No IgE or eosinophil data were retrieved.
- **Thyroid function tests:** relevant given hyperthyroidism in one twin.
- **Imaging, electrophysiology:** no DIDA-specific findings reported.

**Genetic testing**
- The original diagnosis used exome sequencing with Sanger confirmation: "Exome sequencing and Sanger sequencing was conducted in affected and unaffected family members" (**PMID 38701954**).
- **Practical caveat (analysis):** both DIDA alleles are noncoding. One is a splice-acceptor in the 5′-UTR intron (c.-128-1); the other is a 3′-UTR deletion (c.\*9_\*18del). Standard exome pipelines that filter UTR or "non-coding" calls could miss them. **Genome sequencing**, or exome analysis that keeps UTR and flanking-intron variants, is preferable.
- **RNA analysis** (RT-PCR of skin or blood RNA for exon 2 skipping, and allele-specific expression) can support pathogenicity, as done in the index study.
- **Gene panels:** *OSBPL2* appears on hereditary hearing-loss panels because of DFNA67 (Gu 2025 screened 607 deafness families; **PMID 41017354**). GTR was inaccessible, so panel contents could not be verified. Ichthyosis panels are unlikely to include *OSBPL2* (not verified).
- **Not indicated:** CMA, karyotype, FISH, mtDNA and repeat-expansion testing. No such mechanisms are reported.

**Omics-based diagnostics.** None validated.

**Clinical criteria.** No published diagnostic criteria. A working definition is the co-occurrence of ichthyosis/hyperkeratosis, dyschromatosis, sensorineural hearing loss and atopic disease with biallelic *OSBPL2* variants.

**Differential diagnosis**

| Condition | Gene / inheritance | Distinguishing features | Source |
|---|---|---|---|
| Keratitis–ichthyosis–deafness (KID) syndrome | *GJB2*, heterozygous missense (AD) | Keratitis and palmoplantar keratoderma | PMID 11912510; PMID 17381453; [MedlinePlus](https://medlineplus.gov/genetics/condition/keratitis-ichthyosis-deafness-syndrome) |
| Netherton syndrome | *SPINK5*, recessive | Ichthyosiform erythroderma, trichorrhexis invaginata, atopic manifestations and allergy, but no deafness | ISID 2023 LB1723 |
| Dyschromatosis universalis hereditaria | *SASH1* (DUH1, AD), *ABCB6* (DUH3, AD), DUH2 (AR) | Hyper- and hypopigmented macules from infancy, without ichthyosis or deafness | PMID 40511878; [PMC7417341](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC7417341/) |
| Biallelic *KITLG* disorder | *KITLG*, biallelic | Hypomelanosis with sensorineural hearing loss | Vona et al., *JEADV* 2022, DOI 10.1111/jdv.18207 (title-level) |
| DFNA67 | *OSBPL2*, heterozygous (AD) | Hearing loss only, no skin or atopic disease | PMID 25759012 |
| Common atopic dermatitis with unrelated hearing loss | — | Lacks ichthyosis and dyschromatosis | — |

**Screening.** No newborn or population screening. Cascade carrier testing of relatives is feasible once both familial variants are known.

---

## 11. Outcome / Prognosis

- **Survival:** both patients were alive at 23 years (phenopacket cohort file, "deceased": "no"). There are no mortality data, and life expectancy is unknown.
- **Morbidity:** chronic ichthyosis and eczema, asthma, allergic rhinitis and hearing impairment. Severity and disability have not been quantified.
- **QoL measures:** none published.
- **Complications:** none specifically reported. Asthma exacerbations and secondary skin infection are plausible but undocumented.
- **Prognostic factors and biomarkers:** none identified.

---

## 12. Treatment

**No DIDA-specific therapy has been reported or tested.** ClinicalTrials.gov returned **0 studies** for "OSBPL2", "DFNA67" and "dyschromatosis ichthyosis deafness" ([API query](https://clinicaltrials.gov/api/v2/studies?query.term=OSBPL2&pageSize=50)). Management would follow standard care of each component (ichthyosis skin care, atopic dermatitis and asthma/rhinitis control, hearing rehabilitation). DIDA-specific outcome data do not exist, and no guideline was retrieved.

Experimental and mechanism-based leads (none tested in DIDA):

| Agent | Evidence | Applicability to DIDA |
|---|---|---|
| Rapamycin (mTOR inhibitor / autophagy inducer) | "Rapamycin decreased the accumulation of mutant OSBPL2 and partially rescued hearing loss in mice", and "partially improved hearing loss and tinnitus in individuals with DFNA67" (**PMID 35253614**) | Uncertain. It targets toxic mutant-protein accumulation, a DFNA67 mechanism not expected in DIDA's reduced-expression alleles |
| Trehalose (autophagy enhancer) | Partially reversed autophagy defects and apoptosis in OSBPL2-deficient auditory cells (**PMID 42191057**) | Preclinical only |
| PLCB3 restoration or stabilization | PLCB3 supplementation partially restored proliferation and differentiation in OSBPL2-deficient keratinocytes (LB1729) | Conceptual target; no drug exists |
| AKT activation | Partially rescued OSBPL2-knockdown hair-cell apoptosis in an age-related hearing-loss model (**PMID 39475791**) | Preclinical only |

- **Gene, RNA and cell therapy:** none. Splice-switching ASOs for c.-128-1G>C are theoretically conceivable but unreported.
- **Pharmacogenomics:** none.
- **Surgical:** cochlear implantation for severe-to-profound loss would be standard practice but has not been reported in DIDA.
- **Suggested NCIT intervention concepts (IDs to be mapped):** Emollient; Keratolytic Agent; Topical Corticosteroid; Inhaled Corticosteroid; Antihistamine; Hearing Aid; Cochlear Implantation; Sirolimus (rapamycin; investigational in DFNA67 only); Genetic Counseling.

---

## 13. Prevention

- **Primary:** genetic counseling. Each child of two carrier parents has a 25% risk (standard autosomal recessive risk). Carrier testing of relatives and prenatal or preimplantation testing are possible once familial variants are known. No DIDA-specific guidance was published.
- **Counseling caveat:** carriers of *OSBPL2* truncating variants in exon 2–3 are at risk of DFNA67 hearing loss (AD). The DIDA heterozygous parents were reported unaffected, and the DIDA alleles are noncoding reduced-expression variants. Counseling should keep the two disorders separate. This is an interpretive point.
- **Secondary:** early audiological surveillance, and early asthma and atopy assessment, in diagnosed children (recommended practice; not studied).
- **Tertiary:** control of skin barrier dysfunction and atopic comorbidity. Avoiding high-fat diets is suggested only by the pig hearing-loss model (**PMID 31451425**).
- **Immunization, public-health and environmental interventions, prophylaxis:** not applicable or no data.

---

## 14. Other Species / Natural Disease

- **Naturally occurring disease:** none identified. OMIA was not queried successfully.
- *OSBPL2* appears in selection-signature or GWAS studies of yak domestication (**PMID 38233755**), Dehong humped cattle (**PMID 31887783**) and grouper antiviral resistance (**PMID 33609701**). These are title-level and not disease models.
- **Orthologs:** mouse *Osbpl2* (MGI:2442832; NCBI Gene 228983; Ensembl ENSMUSG00000039050; Chr2, GRCm39); zebrafish *osbpl2a* (ZFIN:ZDB-GENE-091116-46) and *osbpl2b* (ZFIN:ZDB-GENE-030131-6138).
- Zebrafish: "Osbpl2b was demonstrated to be the orthologous gene of human OSBPL2", with otic-vesicle expression (Liu C et al., *Int J Pediatr Otorhinolaryngol* 2016; **PMID 27063776**).
- The MGI homology cluster lists one rat ortholog (ID not retrieved). NCBI Taxon IDs were not retrieved in this session.
- **Zoonotic potential:** not applicable.

---

## 15. Model Organisms

| Model | Type | Key phenotype | DIDA recapitulation | Source |
|---|---|---|---|---|
| OSBPL2-KO HaCaT keratinocytes | Human cell line, CRISPR knockout | Hyperproliferation, reduced terminal differentiation, reduced PLCB3, faster PLCB3 degradation; partial rescue by PLCB3 | **Skin component recapitulated** (in vitro) | LB1729; PMID 38701954 |
| *Osbpl2*-KO mouse | Knockout | "progressive HL and abnormal cochlear development with defective cilia"; stria vascularis leakage at 10 months; hair-cell autophagy defects | Hearing component. Skin and atopy not reported | PMID 35041619; PMID 40975921; PMID 42191057 |
| *Osbpl2*<sup>em1Cya</sup>/*Osbpl2*<sup>em1Cya</sup> | CRISPR mouse (MGI:7331342) | MGI-annotated model of DFNA67 | Hearing | [MGI](https://www.informatics.jax.org/marker/MGI:2442832) |
| *Osbpl2*<sup>em1(IMPC)Bay</sup> | IMPC homozygous (MGI:7627386) | Only significant call: enlarged adrenal glands (MP:0000642), female | No skin, hearing or immune calls | [IMPC](https://www.ebi.ac.uk/mi/impc/solr/genotype-phenotype/select?q=marker_symbol:Osbpl2&rows=100&wt=json) |
| Mutant-OSBPL2 transgenic mouse vs *Osbpl2* KO | Transgenic / KO | Transgenic mutant: hearing loss. KO: no hearing loss | Conflicts with Shi 2022 | PMID 35253614 |
| *OSBPL2*-disrupted Bama minipig | CRISPR large animal | Progressive hearing loss, hair-cell degeneration, stereocilia defects, hypercholesterolaemia | Hearing (skin not reported) | PMID 31451425 |
| *osbpl2b*−/− zebrafish | Knockout | Raised cholesterol and ROS, reduced AMPK; 877 inner-ear DEGs | Hearing / lipid | PMID 31427568; PMID 31629475 |
| *Osbpl2*−/− OC-1 / HEI-OC1 auditory cells | Cell lines | Cholesterol ↑, SQLE ↑, ROS, autophagy defects, Rho/ROCK2 actin defects | Hearing (in vitro) | PMID 31356817; PMID 42191057; PMID 40391522 |
| *Plcb3*−/− mouse | Knockout of the downstream effector | Spontaneous mast-cell/STAT5-dependent AD-like dermatitis | Possible model of the **atopic** branch (hypothesis) | PMID 24412367 |

**Limitations**
- No organism model reproduces the full DIDA syndrome. Skin, pigment and atopic phenotypes of *Osbpl2*-null animals have not been reported.
- Hearing results conflict between mouse knockout lines.
- No model carries the human noncoding alleles. A knock-in of c.-128-1G>C or the 3′-UTR deletion, or iPSC-derived keratinocytes or organoids, would be the logical next model (suggestion).

**Resources:** MGI (13 *Osbpl2* alleles: 7 endonuclease-mediated, 2 gene-trap, 4 targeted), IMPC, ZFIN.

---

## Key Evidence Items (PMID, quote, evidence type)

| PMID | Verbatim quote | Evidence type |
|---|---|---|
| 38701954 | "caused by compound heterozygous variants in the oxysterol-binding protein-related protein 2 (OSBPL2) gene" | Human genetic |
| 38701954 | "OSBPL2 effectively inhibits the ubiquitylation of PLCB3, thereby stabilizing PLCB3" | In vitro |
| 38701954 | "OSBPL2 variants lead to enhanced ubiquitination and subsequent degradation of PLCB3" | In vitro |
| 38701954 | "epidermal hyperkeratosis, characterized by aberrant proliferation and delayed terminal differentiation" | Human tissue + in vitro |
| 35253614 | "Here, we show that DFNA67 is a toxic proteinopathy." | Mouse, human, in vitro (allelic) |
| 35041619 | "the Osbpl2-KO mice exhibited progressive HL and abnormal cochlear development with defective cilia." | Mouse |
| 31451425 | "The OSBPL2-disrupted pigs displayed progressive hearing loss (HL) with degeneration/apoptosis of cochlea hair cells" | Pig |
| 25759012 | "Osbpl2 was prominently expressed in stereocilia of cochlear outer and inner hair cells." | Mouse expression |
| 30581148 | "ORP2-mediated enrichment of PM cholesterol was coupled with the removal of phosphatidylinositol 4, 5-bisphosphate" | In vitro / structural |
| 24412367 | "phospholipase C-β3 (PLC-β3)-deficient mice spontaneously develop AD-like skin lesions" | Mouse (downstream effector) |

---

## Sources

- Wang Y et al. 2024, PMID 38701954: [Europe PMC record](https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:38701954%20AND%20SRC:MED&resultType=core&format=json); [ScienceDirect](https://www.sciencedirect.com/science/article/pii/S0925443924001960); [PubMed](https://pubmed.ncbi.nlm.nih.gov/38701954)
- ISID 2023 Late-Breaking Abstract LB1729 (Wang Y et al.): [PDF](https://isid2023.org/wp-content/uploads/2023/05/ISID_LateBreaking-Abstracts_Final-050523.pdf)
- OMIM #621400 (not directly accessible): [omim.org/entry/621400](https://omim.org/entry/621400); OMIM text via ClinVar [VCV004526565](https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=clinvar&id=4526565&rettype=vcv&is_variationid) / [VCV004526564](https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=clinvar&id=4526564&rettype=vcv&is_variationid)
- [MedGen C6065925](https://www.ncbi.nlm.nih.gov/medgen/?term=621400); [Monarch MONDO:0980712](https://api.monarchinitiative.org/v3/api/entity/MONDO:0980712); [OLS4](https://www.ebi.ac.uk/ols4/api/ontologies/mondo/terms?obo_id=MONDO:0980712)
- [Phenopacket-store OSBPL2](https://github.com/monarch-initiative/phenopacket-store/tree/main/notebooks/OSBPL2)
- [UniProt Q9H1P3](https://rest.uniprot.org/uniprotkb/Q9H1P3.json); [UniProt Q01970 (PLCB3)](https://rest.uniprot.org/uniprotkb/Q01970.json); [HGNC OSBPL2](https://rest.genenames.org/fetch/symbol/OSBPL2); [NCBI Gene 9885](https://www.ncbi.nlm.nih.gov/gene/9885); [HPA](https://www.proteinatlas.org/ENSG00000130703.json); [GeneCards](https://www.genecards.org/card/OSBPL2)
- [ClinVar DFNA67 records](https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=clinvar&term=OSBPL2[gene]+AND+DFNA67&retmax=50)
- [MGI Osbpl2](https://www.informatics.jax.org/marker/MGI:2442832); [IMPC Solr](https://www.ebi.ac.uk/mi/impc/solr/genotype-phenotype/select?q=marker_symbol:Osbpl2&rows=100&wt=json)
- DFNA67 and OSBPL2-biology abstracts via Europe PMC: PMIDs 25077649, 25759012, 30894143, 41017354, 35253614, 35041619, 31451425, 40975921, 42191057, 39475791, 30581148, 34124795, 29092904, 31427568, 31356817, 19224871, 30716465, 40349776, 27063776, 31629475
- Ando T et al. 2014 ([PMC4329986](https://pmc.ncbi.nlm.nih.gov/articles/PMC4329986), PMID 24412367); Xiao W et al. 2011 ([PMC3124618](https://pmc.ncbi.nlm.nih.gov/articles/PMC3124618), PMID 21683628)
- Differentials: [KID syndrome, MedlinePlus](https://medlineplus.gov/genetics/condition/keratitis-ichthyosis-deafness-syndrome); [PMID 11912510](https://pubmed.ncbi.nlm.nih.gov/11912510/); [PMID 17381453](https://pubmed.ncbi.nlm.nih.gov/17381453/); [SASH1 review PMID 40511878](https://pubmed.ncbi.nlm.nih.gov/40511878/); [SASH1 DUH family, PMC7417341](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC7417341/); [KITLG, JEADV 2022](https://onlinelibrary.wiley.com/doi/10.1111/jdv.18207)
- [ClinicalTrials.gov API (0 studies)](https://clinicaltrials.gov/api/v2/studies?query.term=OSBPL2&pageSize=50)
- [FIRST Skin Foundation news item](https://www.firstskinfoundation.org/news/osbpl2-compound-heterozygous-variants-cause-dyschromatosis-ichthyosis-deafness-and-atopic-disease-syndrome) (returned 404 at fetch)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 35 |
| Resolved | 35 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 18 |
| Quoted claims found in source | 16 |
| Quoted claims **not** found in source | 2 |
| Quoted claims with nothing to check against | 1 |
| References weighed for topical relevance | 35 |
| On topic | 15 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

1 of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:25759012`: "Onset… is in childhood, initially affecting the high frequencies and progressing to profound deafness in adulthood"
  - closest text in source: "RESULTS: Onset of hearing loss in the investigated ADNSHL family is in childhood, initially affecting the high frequencies and progressing to profound deafness in adulthood"
- `PMID:38701954` *(abstract only)*: "probably through the regulation of the ERK pathway and the cell cycle"
  - closest text in source: "A variety of human and cell studies were performed to explore the pathogenic process of keratosis"

### Quotes that could not be checked

There was no text to compare these against, so they are neither confirmed nor contradicted:

- `DOI:10.1016/j.bbadis.2024.167207`: "caused by compound heterozygous variants in the oxysterol-binding protein-related protein 2 (OSBPL2) gene"
  - Reference resolved but exposes no abstract or full text to search

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 39 |
| Resolved | 33 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 6 |
| Terms whose name was checked | 13 |
| Terms named correctly | 10 |
| Terms named as a **different** term | 0 |
| Terms whose name is worth a second look | 3 |

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `HP:0002257` (1 mention) - the report calls it "Chronic rhinitis (allergic rhinitis per MedGen)"; HP calls it **Chronic rhinitis**
- `HP:0000007` (2 mentions) - the report calls it "Inheritance"; HP calls it **Autosomal recessive inheritance**
- `MP:0000642` (1 mention) - the report calls it "Only significant call: enlarged adrenal glands"; MP calls it **enlarged adrenal glands**

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `EXT_ID`, `Rhea`, `MGI`.

33 of 39 terms resolved to a current term; the rest could not be looked up either way.