---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-25T23:16:25.424257'
end_time: '2026-12-25T23:25:53.335946'
duration_seconds: 567.91
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: TRPM3-Related Neurodevelopmental Disorder
  mondo_id: MONDO:0859365
  category: Mendelian
  causal_genes: TRPM3
  omim_id: OMIM:620224
  synonyms: TRPM3-NDD; NEDHFSS; TRPM3-associated developmental and epileptic encephalopathy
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
  num_turns: 24
  total_cost_usd: 1.4239761
  session_id: 4f0da651-bc0d-4411-901f-590f531d0ad1
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 110
  retrieval_calls: 108
  assistant_text_blocks: 3
citation_count: 12
reference_validation:
  total_references: 24
  verified: 24
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 15
  quotes_valid: 13
  quotes_unsupported: 2
  unsupported_quote_references:
  - PMID:31278393
  - PMID:32427099
  relevance_assessed: 24
  on_topic: 20
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 59
  verified: 58
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 44
  labels_matching: 44
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** TRPM3-Related Neurodevelopmental Disorder
- **MONDO ID:** MONDO:0859365 (if available)
- **Causal gene(s):** TRPM3
- **OMIM:** OMIM:620224
- **Synonyms:** TRPM3-NDD; NEDHFSS; TRPM3-associated developmental and epileptic encephalopathy
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **TRPM3-Related Neurodevelopmental Disorder** covering all of the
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

Europe PMC works through the fetch agent. Next I'll try pulling the full abstracts straight from its API.

I have the core sources and ontology IDs. Next I'm making one more attempt to get the full-text cohort numbers from the two main papers.

# TRPM3-Related Neurodevelopmental Disorder (TRPM3-NDD): Research Report

**Scope and interpretation.** This report covers the autosomal dominant neurodevelopmental disorder caused by heterozygous variants in **TRPM3** (HGNC:17992). It corresponds to MONDO:0859365 and OMIM #620224. TRPM3 variants are also described in a separate ocular phenotype, inherited cataract and glaucoma. That is mentioned only to separate it from this disorder.

**Source limitations:**
- PubMed, the GeneReviews chapter on NCBI Bookshelf and the eLife website all blocked automated fetching. Most abstracts and full-text data therefore come from Europe PMC and PubMed Central.
- The GeneReviews chapter (PMID 36821706) was seen only as a Europe PMC record summary, so its frequency tables were not read.
- Orphanet, ICD-10/11 and MeSH codes, ClinGen curation status, ClinVar counts and gnomAD frequencies were not retrieved and are marked as such.
- Quotations are short excerpts taken from Europe PMC or PMC records.

---

## 1. Disease Information

**Overview.** TRPM3-NDD is a monogenic, autosomal dominant neurodevelopmental disorder caused by heterozygous, mostly de novo, gain-of-function missense variants in **TRPM3**. TRPM3 encodes a Ca²⁺-permeable non-selective cation channel that responds to heat and to the neurosteroid pregnenolone sulfate.

The OMIM entry is titled "Neurodevelopmental disorder with hypotonia, dysmorphic facies, and skeletal anomalies, with or without seizures" ([OMIM 620224 mirror](https://git.lsit.ucsb.edu/publicdata/nih-gov/raw/branch/main/www.ncbi.nlm.nih.gov/omim/620224)).

Core features:
- developmental delay or intellectual disability
- hypotonia
- epilepsy, often a developmental and epileptic encephalopathy (DEE) or DEE with spike-wave activation in sleep (DEE-SWAS)
- ocular, musculoskeletal and cerebellar features
- altered pain perception

These features are described in Dyment et al. 2019 (PMID 31278393), Burglen et al. 2023 (PMID 36648066) and Jolitz et al. 2025 (PMID 39749750).

**Identifiers**

| Resource | Identifier |
|---|---|
| MONDO | MONDO:0859365 (neurodevelopmental disorder with hypotonia, dysmorphic facies, and skeletal anomalies, with or without seizures), confirmed via OLS |
| Parent concept | MONDO:0100620 (developmental and epileptic encephalopathy), for the epileptic subset |
| OMIM (phenotype) | #620224 |
| OMIM (gene) | *608961 (TRPM3) |
| Gene | HGNC:17992 (TRPM3); NCBI Gene 80036; locus 9q21.12-q21.13 (HGNC REST) |
| GeneReviews | "TRPM3-Related Neurodevelopmental Disorder", Dyment D, Lines M, Innes AM; NBK589387; PMID 36821706; first published 2023-02-23 per Europe PMC |
| NORD | Has a "TRPM3-related neurodevelopmental disorder" page ([NORD](https://rarediseases.org/rare-diseases/trpm3-related-neurodevelopmental-disorder/)) |
| Orphanet / ICD-10 / ICD-11 / MeSH | Not retrieved. No disease-specific code was confirmed. |

**Synonyms:** TRPM3-NDD; TRPM3-related neurodevelopmental disorder; NEDHFSS (the template's abbreviation; search results also show the variant "NEDFSS"); TRPM3-associated DEE; TRPM3-linked DEE-SWAS (PMID 36929095).

**Evidence base.** All evidence is aggregated from case series, cohort reports and case reports of individual patients (Section 3). No EHR-based or registry-based studies were found.

---

## 2. Etiology

**Causal factors.** The disease is genetic. It is caused by germline heterozygous TRPM3 missense variants, and rarely a start-loss variant, that increase channel activity.
- The 2023 eLife cohort states: "All disease-associated variants exhibited a robust gain-of-function phenotype" (Burglen et al., *eLife* 2023;12:e81032, PMID 36648066, PMC9886277).
- The authors conclude their data "establish gain-of-function of TRPM3 as the cause of a spectrum of autosomal dominant neurodevelopmental disorders" (PMID 36648066).

**Genetic risk factors**
- **Recurrent p.Val1002Met** (NM_001366145.2), previously reported as p.Val837Met and p.Val990Met under other isoform numberings (PMID 36929095). This is the most common variant: 24 of 43 patients (56%) in the 2025 cohort (PMID 39749750).
- **Other reported variants:** p.Pro1102Gln (previously p.Pro937Gln or P1090Q), p.Ser1133Pro, p.Asp614Val, p.Leu769Val, p.Val1002Leu, p.Val1002Gly, p.Gly1007Ser, p.Asn1126Asp, p.Met1Ile, p.Arg114Cys, p.Ala606Thr, p.Val1123Ile and p.Trp1139Ser (PMIDs 31278393, 36648066, 39749750, 37684057).

**Environmental risk factors.** None identified. Section 5 discusses theoretical modulators.

**Protective factors.** No protective variants or protective environmental factors have been reported. One interpretive point: truncating variants and microdeletions occur throughout TRPM3 in the general population. This argues against haploinsufficiency, so loss of one TRPM3 copy is not expected to cause this disorder. Dyment et al. note that "the occurrence of truncating variants and microdeletions in the general population suggests a pathomechanism other than simple haploinsufficiency" (paraphrase of PMID 31278393).

**Gene–environment interactions.** No human data were found. Mechanistically, TRPM3 is gated by heat and pregnenolone sulfate (PMID 21555074). Disease variants increase the channel's sensitivity to both. Van Hoeymissen et al. (2020) report "increased basal activity and sensitivity to stimulation by pregnenolone sulfate and by heat" (paraphrase of PMID 32427099). Fever- or neurosteroid-triggered worsening is therefore plausible, but it has not been shown clinically. One patient in Burglen et al. had febrile seizures only (PMID 36648066, PMC full text).

---

## 3. Phenotypes

Frequencies come mainly from the largest cohort: 43 individuals from 41 families, median age 10 years (range 1.3–63), 60% female (Jolitz et al., *Ann Neurol* 2025;97(3):561-570, PMID 39749750, PMC11831877). Supplementary data are from Burglen et al. 2023 (n=10, PMID 36648066).

Key abstract quote (PMID 39749750): developmental delay and/or intellectual disability (93%), global or axial hypotonia (77%), ocular involvement (70%), musculoskeletal anomalies (65%) and dysmorphic features (58%). "Epilepsy was diagnosed in 31 patients (72%), classified in all as developmental and epileptic encephalopathy…"

| Phenotype | HPO term | Frequency | Onset / course / notes |
|---|---|---|---|
| Developmental delay / ID | HP:0001263 (Global developmental delay); HP:0001249 (Intellectual disability) | 93% (40/43) | Infancy; lifelong. Mild to severe. In Burglen et al., ID was present in all 10 (text) or 9/10 (table); the two counts conflict. |
| Speech delay | HP:0000750 (Delayed speech and language development) | Common; no exact % retrieved | Improved on primidone in some patients (PMID 39749750) |
| Hypotonia | HP:0001290 (Generalized hypotonia) | 77% (global or axial) | Congenital or neonatal. Case example: unable to sit independently until 20 months (PMID 39639951). |
| Epilepsy | HP:0001250 (Seizure) | 72% (31/43) | Median onset 24 months (IQR 25 months; range 1 month to 7 years). Onset under 1 year in 6 patients. Drug-resistant in 26% (8/31). |
| DEE / DEE-SWAS | MONDO:0100620 (developmental and epileptic encephalopathy); HP:0031491 (Continuous spike and waves during slow sleep) | DEE 61% and DEE-SWAS 39% of patients with epilepsy. CSWS in 10/20 sleep EEGs. | Can be associated with developmental regression (PMID 36929095) |
| Absence seizures | HP:0002121 (Generalized non-motor (absence) seizure) | 36% of patients with epilepsy (typical and atypical) | Per PMID 39749750 |
| Generalized tonic-clonic seizures | HP:0025190 (Bilateral tonic-clonic seizure with generalized onset) | 29% of patients with epilepsy | Per PMID 39749750 |
| Developmental regression | HP:0002376 (Developmental regression) | Reported in DEE-SWAS; no % retrieved | Halted with primidone in 2 cases (PMID 36929095) |
| Abnormal EEG | Not mapped to an HPO term | 85% (28/33 awake EEGs) | An abnormal EEG without seizures also occurs (PMID 39639951) |
| Strabismus | HP:0000486 (Strabismus) | 47% (20/43) | Per PMID 39749750 |
| Hyperopia / myopia | HP:0000540 (Hypermetropia); HP:0000545 (Myopia) | 6/43 each; astigmatism 3/43 | Per PMID 39749750 |
| Nystagmus | HP:0000639 (Nystagmus) | 14% (6/43); 2–3/10 in Burglen et al. | Part of the cerebellar phenotype |
| Ataxia | HP:0001251 (Ataxia) | 14% (6/43); 4/10 in Burglen et al. | Ataxia improved on primidone in one patient (PMID 36648066 author response) |
| Cerebellar atrophy | HP:0001272 (Cerebellar atrophy) | 6/37 MRIs (16%); 5/8 MRIs in Burglen et al. | Progressive on serial MRI in 3 patients (PMID 36648066) |
| Pain/heat insensitivity | HP:0007021 (Pain insensitivity) | 26% (11/43); 4/10 in Burglen et al. | Notable because TRPM3 is a nociceptor channel (PMID 21555074) |
| Autism / autistic traits | HP:0000717 (Autism) | 30% (13/43) | Psychiatric or behavioral problems in 47%; aggression in 14% |
| Hip dysplasia | HP:0001385 (Hip dysplasia) | 23% | Per PMID 39749750 |
| Scoliosis | HP:0002650 (Scoliosis) | 23% | Per PMID 39749750 |
| Talipes equinovarus/equinus | HP:0001762 (Talipes equinovarus) | 21% | Also torticollis 12%, pes planus/valgus 14%, pectus excavatum 9%, hypermobility/dislocation 7% |
| Dysmorphic features | HP:0000337 (Broad forehead); HP:0000490 (Deeply set eye); HP:0000347 (Micrognathia) | 58% overall | See note below |
| Microcephaly / short stature | Not mapped to an HPO term | 3/10 and 2/10 in Burglen et al. | Per PMID 36648066 |
| Cerebral palsy-like features | Not mapped to an HPO term | Case report | p.Asn1126Asp (PMID 37684057) |

Notes on the table:
- **Dysmorphic features.** The facial gestalt (broad forehead, deep-set eyes, prominent nasal root, bulbous nasal tip, large ear lobes, short philtrum, micrognathia) comes from GeneReviews and OMIM search-result summaries. These were not read directly.
- **Ocular findings in the 2025 cohort** also included ptosis (4), cerebral visual impairment (4) and cataract (1), out of 30/43 with any ocular finding.
- **Quality of life.** No EQ-5D, SF-36 or disease-specific quality-of-life data exist. The main burdens are inferred from the phenotype: lifelong ID, seizures (including drug-resistant epilepsy), behavioral problems, mobility limits from hypotonia, ataxia and orthopedic issues, and risk of unnoticed injury from pain insensitivity.

---

## 4. Genetic / Molecular Information

**Gene.** TRPM3, transient receptor potential cation channel subfamily M member 3. HGNC:17992; OMIM *608961; NCBI Gene 80036; chromosome 9q21.12-q21.13. Variant nomenclature uses NM_001366145.2 (ENST00000677713.2; UniProt isoform Q9HCF6-3) (PMID 39749750).

**Nomenclature warning.** The recurrent variant appears under three names: p.Val837Met (2019), V990M (2020) and p.Val1002Met (2023 onward). The Pro variant likewise appears as p.Pro937Gln, P1090Q and p.Pro1102Gln (PMIDs 31278393, 32427099, 36929095).

**Key variants**

| Variant (NM_001366145.2) | Origin | Location / effect | Source |
|---|---|---|---|
| p.Val1002Met (c.3004G>A; legacy c.2509G>A p.Val837Met) | Recurrent, de novo | S4–S5 linker, "a conserved region thought to change conformation during channel opening". Large increase in basal activity and a non-canonical (voltage-sensor) current. | PMIDs 31278393, 32427099, 32343227 |
| p.Pro1102Gln | De novo | Junction of the pore loop and an adjacent α-helix (extracellular S6). Increased heat sensitivity. | PMIDs 31278393, 32343227 |
| p.Ser1133Pro (c.3397T>C) | De novo | Gain of function | PMIDs 36648066, 36929095 |
| p.Asp614Val, p.Leu769Val, p.Val1002Leu, p.Val1002Gly, p.Asn1126Asp | De novo | Gain of function | PMID 36648066 |
| p.Gly1007Ser | Paternal (father mildly affected), plus a separate de novo case | Gain of function | PMIDs 36648066, 39749750 |
| p.Met1Ile | Maternal | Start-loss | PMID 39749750 (summary-level) |
| p.Asn1126Asp | De novo, found by WGS with Exomiser | CP-like phenotype | PMID 37684057 |

Notes:
- The c. notation for p.Val1002Met above is taken from the 2023 paper. Becker et al. list "c.2004G > A/p.Val1002Met" in their abstract, which is a different cDNA designation. Verify the c. notation before use.
- Overall, the 2025 cohort had 15 distinct variants in 43 individuals, and gain of function had been shown functionally for variants carried by 81% of patients (PMID 39749750). No truncating or loss-of-function variants have been reported as causal.

**Remaining genetic items**
- **ACMG classification / ClinVar:** Not retrieved. Recurrent p.Val1002Met is described as pathogenic in a case report (PMID 39639951).
- **Allele frequency:** gnomAD was not queried. Disease variants are described as absent from or rare in population databases (not verified here).
- **Germline vs somatic:** All variants are germline. No somatic mosaicism was reported in the sources reviewed.
- **Functional consequence:** Gain of function, with increased basal activity and increased sensitivity to pregnenolone sulfate and heat (PMIDs 32427099, 32343227, 36648066). In co-expression with wild-type channels, mimicking heterozygosity, basal activity was still elevated (PMID 36648066).
- **Modifier genes and epigenetics:** None reported.
- **Chromosomal abnormalities:** TRPM3 deletions in the general population are not considered pathogenic for this disorder (PMID 31278393). No CNV mechanism has been described.
- **Allelic disorder:** TRPM3 c.195A>G p.(Ile65Met) segregated with autosomal dominant congenital cataract and high-tension glaucoma in a five-generation family. "the first evidence that TRPM3 is associated with inherited ocular disease in humans" (Bennett et al., *PLoS One* 2014, PMID 25090642). Cataract was seen in 1/43 TRPM3-NDD patients (PMID 39749750).

---

## 5. Environmental Information

- **Environmental factors, toxins and lifestyle:** None are causal or known to modify the disease (no data).
- **Infectious agents:** Not applicable.
- **Theoretical modulators (inferred, not shown clinically):**
  - Heat or fever and endogenous neurosteroids (pregnenolone sulfate, CHEBI:35420) activate TRPM3, and disease variants increase sensitivity to both (PMID 32427099).
  - Some drugs act on TRPM3. Primidone (CHEBI:8412) inhibits it. Mefenamic acid (CHEBI:6717) is a known TRPM3 inhibitor from the pharmacology literature, but that was not verified in this session.

---

## 6. Mechanism / Pathophysiology

### Ordered causal chain

1. A **heterozygous germline missense variant** in TRPM3 arises, usually de novo, at hotspots in the S4–S5 linker (p.Val1002), S5, the pore or S6 region (p.Pro1102, p.Asn1126, p.Ser1133) or the cytoplasmic domains (PMIDs 31278393, 39749750).
2. This **alters channel gating**. Mechanisms include a destabilized closed state, a voltage-sensor-domain (non-canonical) cation leak for Val1002Met, and greater heat sensitivity for Pro1102Gln. Zhao et al.: "The Val to Met substitution in the S4-S5 loop induced a larger increase in basal activity" (PMID 32343227). Shown in vitro in HEK293T cells.
3. Altered gating **results in increased basal Ca²⁺/cation influx** and greater responses to pregnenolone sulfate and heat, even when the mutant is co-expressed with wild-type TRPM3. The abstract describes "increased basal activity resulting in cellular calcium overload" (PMID 36648066). Shown in vitro.
4. Constitutive Ca²⁺ influx **is presumed to cause neuronal hyperexcitability and disturbed Ca²⁺ signaling** in TRPM3-expressing brain neurons. This step is inferred, not shown in neurons with patient variants. TRPM3 activation increases glutamatergic transmission onto cerebellar Purkinje neurons (cited in a review found via search, [PMC8057083](https://pmc.ncbi.nlm.nih.gov/articles/PMC8057083/); primary source not retrieved).
5. The mechanism then branches:
   - **5a. Cortical and thalamocortical circuits.** Hyperexcitability is thought to lead to epileptic networks: DEE, DEE-SWAS or CSWS, and absence and tonic-clonic seizures. Inferred; the clinical evidence is in PMIDs 36929095 and 39749750. A preclinical mouse study (Gyéresi et al., *Br J Pharmacol*, PMID 42764190, read only at summary level) reported that Trpm3 knockout reduced kainate-seizure severity and pharmacological activation worsened seizures. This supports a pro-convulsant role for TRPM3 activity.
   - **5b. Cerebellum.** Ca²⁺ overload in cerebellar neurons is thought to lead to cerebellar atrophy (progressive in some patients), ataxia, nystagmus and hypotonia (PMID 36648066). The link to Ca²⁺ excitotoxicity is inferred.
   - **5c. Developing brain.** Disturbed Ca²⁺-dependent neurodevelopment is thought to lead to global developmental delay, ID, autism and behavioral features. Inferred.
   - **5d. Peripheral sensory neurons.** TRPM3 is a heat nociceptor in small-diameter DRG and trigeminal neurons (PMID 21555074). Chronic overactivity is thought to cause altered pain and heat perception, seen as insensitivity in 26% of patients. A possible explanation is desensitization or loss of nociceptor function, but this is speculative.
   - **5e. Skeletal and ocular tissues.** The basis for hip dysplasia, clubfoot and scoliosis (possibly secondary to hypotonia) and for strabismus is unknown. TRPM3 is expressed in lens, and cataract is linked through the allelic p.Ile65Met variant (PMID 25090642).
6. **Pharmacological reversal.** Primidone binds TRPM3 and inhibits the overactive mutant channels: "Both mutants were inhibited by the TRPM3 antagonist primidone" (PMID 32343227). Cryo-EM structures show the binding sites for primidone, pregnenolone sulfate and CIM0216 (Yin et al., *Nat Struct Mol Biol* 2025, PMID 39809942). Clinically, primidone reduces seizures and improves development (PMIDs 36929095, 39749750). This supports the gain-of-function chain in step 3.

### Checklist detail

- **Protein dysfunction:** Gain of function of an ion channel (biochemical class: ion channel defect). Not misfolding or aggregation. Some variants in the S1–S4 ligand pocket alter ligand affinity and can "invert the functional outcome of ligand binding" (Bazeli et al., *Nat Commun* 2026, PMID 41922314). This matters for variant-specific pharmacology.
- **Molecular pathways:**
  - Ca²⁺ signaling: GO:0070588 (calcium ion transmembrane transport)
  - Channel activity: GO:0005262 (calcium channel activity); GO:0005261 (monoatomic cation channel activity)
  - Neurosteroid response: GO:0071383 (cellular response to steroid hormone stimulus)
  - Thermal nociception: GO:0050965 (detection of temperature stimulus involved in sensory perception of pain)
  - Excitability: GO:0098908 (regulation of neuronal action potential)
  - Redox: two pore-loop cysteines regulate TRPM3 activity (PMID 41530372, read only at summary level)
- **Cell types:** CL:0000540 (neuron); CL:0000121 (Purkinje cell); CL:0001031 (cerebellar granule cell); CL:0000101 (sensory neuron); CL:0000706 (choroid plexus epithelial cell); CL:0000128 (oligodendrocyte). Involvement of the last three cell types is based on general TRPM3 expression knowledge and was not verified for this disease in this session.
- **Subcellular location:** GO:0005886 (plasma membrane).
- **Not reported:** immune involvement, metabolic changes, epigenetic changes, and omics, single-cell or CRISPR-screen data specific to this disease.

---

## 7. Anatomical Structures Affected

- **Primary organ:**
  - UBERON:0000955 (brain), including UBERON:0000956 (cerebral cortex), the seizure substrate
  - UBERON:0002037 (cerebellum): atrophy, ataxia, nystagmus
- **Peripheral nervous system:** UBERON:0000044 (dorsal root ganglion), where TRPM3 nociceptors relate to pain insensitivity (PMID 21555074).
- **Eye:** UBERON:0000970 (eye). Findings are strabismus, refractive error and nystagmus. UBERON:0000965 (lens of camera-type eye) is involved in the allelic cataract disorder and in a single NDD patient.
- **Skeletal system:** UBERON:0001434 (skeletal system): hip, spine and feet.
- **Other:** UBERON:0001886 (choroid plexus) is a TRPM3-expressing site, but its role in the disease is unknown.
- **Lateralization:** Findings are bilateral or generalized. No lateralization has been reported.

---

## 8. Temporal Development

- **Onset:** Congenital or infantile. Hypotonia and developmental delay appear in infancy. Seizures begin at a median of 24 months (range 1 month to 7 years) (PMID 39749750).
- **Course:**
  - Developmental features are chronic and lifelong; patients up to age 63 have been reported.
  - Epilepsy can follow an epileptic-encephalopathy course, including SWAS with regression (PMID 36929095).
  - Cerebellar atrophy was progressive in 3 patients on serial MRI (PMID 36648066).
  - No formal staging system exists.
- **Remission:** Treatment-induced. With primidone, 5 of 7 patients with drug-resistant epilepsy became seizure-free on primidone alone, and CSWS resolved in 2 patients (PMIDs 39749750, 36929095). No spontaneous remission was documented.
- **Critical period:** DEE-SWAS in early childhood, when regression may be halted by treatment, is a likely window for intervention (inferred from PMID 36929095).

---

## 9. Inheritance and Population

- **Inheritance:** HP:0000006 (Autosomal dominant inheritance).
  - 41 of 43 variants arose de novo; 2 were inherited, one maternal and one paternal (PMID 39749750).
  - A father carrying p.Gly1007Ser was "mildly affected" (PMID 36648066).
  - GeneReviews (Europe PMC summary): the disorder is usually de novo, and each child of an affected person has a 50% risk.
- **Penetrance and expressivity:** Penetrance appears high. Expressivity is variable: the mildly affected parent and the range of epilepsy presence and severity both show this.
  - p.Val1002Met is associated with more developmental delay and epilepsy: "Patients with the variant p.Val1002Met (n = 24) significantly more often had developmental delay and epilepsy" (PMID 39749750).
  - In the Burglen cohort, which had no Val1002Met carriers, only 2 of 10 had confirmed epilepsy (PMID 36648066).
- **Not reported:** anticipation, founder effects and a role for consanguinity.
- **Germline mosaicism:** No cases were reported in the retrieved sources. It remains a theoretical recurrence risk for families with an apparently de novo variant.
- **Prevalence and incidence:** Unknown. About 43 individuals had been reported as of 2025 (PMID 39749750), plus later case reports.
- **Demographics:** Reported cases come from Europe, North America and other regions. The 2025 cohort was 60% female and the 2023 cohort was 8 female and 2 male. Neither indicates a true sex bias.

---

## 10. Diagnostics

- **Genetic testing:** Diagnosis rests on finding a heterozygous pathogenic TRPM3 variant (GeneReviews summary, PMID 36821706).
  - **Exome or genome sequencing, ideally as a trio:** The original variants were found by trio exome sequencing (PMID 31278393). WGS with phenotype-driven Exomiser prioritization identified a case (PMID 37684057). Multigene epilepsy or NDD panels that include TRPM3 are an alternative; whether TRPM3 is included on specific panels was not verified.
  - **Chromosomal microarray:** Not diagnostic, since deletions are not pathogenic (PMID 31278393).
  - **Karyotype, FISH, mtDNA and repeat-expansion testing:** Not applicable.
- **EEG:** Abnormal in 85% of patients. Sleep EEG is essential to detect CSWS, found in 50% of sleep EEGs (PMID 39749750).
- **MRI:** Normal in 62%. Cerebellar atrophy was found in 6, ventriculomegaly in 4 and cerebral atrophy in 2 (PMID 39749750).
- **Functional testing:** Ca²⁺ imaging or patch clamp in HEK293T cells can show gain of function for variants of uncertain significance (VUS) (PMID 36648066). This is a research tool, not a clinical test.
- **Ophthalmology and orthopedics:** Eye examination for strabismus, refraction and nystagmus. Hip, spine and foot assessment.
- **Biomarkers and laboratory tests:** None.
- **Omics-based diagnostics:** None.
- **Diagnostic criteria:** No consensus criteria exist.
- **Differential diagnosis:** Not retrieved from a source. As general guidance, consider other genetic DEEs and DEE-SWAS-associated genes (e.g., GRIN2A is a well-known SWAS gene, not verified in this session), cerebellar-atrophy NDDs, and congenital hypotonia syndromes. Molecular testing is the only way to distinguish them.
- **Screening:** No newborn or carrier screening exists. Targeted parental testing is used for counseling.

---

## 11. Outcome / Prognosis

- **Survival:** No mortality data are available. No deaths were reported in the 2025 cohort; this is from a summary-level read only. Life expectancy is unknown, but adults up to 63 years have been reported.
- **Morbidity:** Lifelong ID; epilepsy in 72%, drug-resistant in 26% of those with epilepsy; behavioral problems in 47%; ocular and orthopedic morbidity; possible injury from pain insensitivity. In 2 cases, untreated DEE-SWAS caused regression.
- **Prognostic factors:**
  - p.Val1002Met predicts more developmental delay and epilepsy (PMID 39749750).
  - Primidone response may modify the outcome. All treated patients showed "an improvement in seizure frequency, motor and speech development, and/or learning capability" (paraphrase of the PMID 39749750 abstract).
- **Quality-of-life instruments:** No data.

---

## 12. Treatment

- **Precision therapy with primidone** (CHEBI:8412; NCIT:C47686 (Primidone)):
  - **Mechanism:** Primidone is an anticonvulsant that also directly inhibits TRPM3. The 2025 structural paper says it "has proven effective in treating patients" (PMID 39809942).
  - **Case reports:** Two children with pharmacoresistant DEE-SWAS (p.Ser1133Pro and p.Val1002Met) were treated. "In both children, developmental regression was stopped, psychomotor development improved, and CSWS was no longer detectable" (Becker et al., *Epilepsia* 2023;64:e61-e68, PMID 36929095).
  - **Cohort data (PMID 39749750):**
    - 10 of 31 patients with epilepsy were treated.
    - Median dose was 5.5 mg/kg/d (range 1.8–11.5); the authors recommend up to 10 mg/kg/d.
    - Six received monotherapy and 4 combination therapy.
    - 9 of 10 improved; 1 was treated too briefly to assess.
    - 5 of 7 patients with drug-resistant epilepsy became seizure-free on primidone monotherapy.
    - Adverse effects: "Common adverse effects were sedation and drowsiness". High starting doses caused side effects in 3 patients.
    - Fluvoxamine was used in 3 patients to lower phenobarbital levels. Phenobarbital (CHEBI:8069) is primidone's metabolite.
    - Authors' recommendation: primidone "should be considered in every child with a TRPM3 gain-of-function variant."
  - **Beyond seizures:** In one patient, ataxia improved and the EEG normalized on primidone (PMID 36648066 author response).
  - **Evidence level:** Retrospective case series only. No randomized trials. Use is off-label.
- **Other anti-seizure medications** (NCIT:C264 (Anticonvulsant Agent)):
  - Valproate controlled seizures in 4 of 5 patients.
  - Levetiracetam was stopped in 8 of 10 patients for lack of effect or side effects.
  - Topiramate, ethosuximide, phenobarbital, zonisamide, oxcarbazepine, diazepam, sulthiame, clobazam and lamotrigine were used occasionally (PMID 39749750).
  - Recent DEE-SWAS reviews list primidone for TRPM3 gain of function as a precision option (Specchio et al., *Epilepsia* 2026, PMID 42047579; Samanta, *Children* 2026, PMID 42650333).
- **Pharmacogenomics:** No CPIC guidance specific to this disorder. Variant-specific ligand responses are possible (PMID 41922314).
- **Supportive and rehabilitative care:**
  - NCIT:C15302 (Physical Therapy)
  - NCIT:C121351 (Occupational Therapy)
  - Speech therapy (NCIT:C159273, label "Speech Language Therapy" per OLS)
  - Orthopedic management of hip dysplasia, scoliosis and clubfoot
  - Ophthalmologic correction
  - Behavioral and psychiatric support
  - Per the GeneReviews summary, management is supportive, with annual ophthalmologic and hearing evaluations.
- **Gene, cell, RNA, surgical and immune therapies:** None reported. TRPM3 antagonists are proposed as a therapeutic class (PMID 36648066). No ClinicalTrials.gov NCT number was identified; the registry was not searched directly.

---

## 13. Prevention

- **Primary prevention:** Not applicable, since most cases are de novo.
- **Genetic counseling** (NCIT:C15240 (Genetic Counseling)):
  - Test the parents.
  - If a parent carries the variant, possibly with a mild phenotype, recurrence risk is 50%.
  - If the variant is de novo, recurrence risk is low but above the population risk, because germline mosaicism is possible. This is a general principle and has not been documented for TRPM3.
  - Prenatal or preimplantation testing is possible once the familial variant is known (general principle).
- **Secondary prevention:** Early diagnosis by exome or genome sequencing in infants with hypotonia, delay or seizures. Periodic sleep EEG to detect SWAS. Early primidone when indicated (inferred from PMIDs 36929095 and 39749750).
- **Tertiary prevention:** Orthopedic and ophthalmologic surveillance. Injury prevention for patients with pain insensitivity.
- **Not applicable:** Vaccines, public health measures and environmental interventions.

---

## 14. Other Species / Natural Disease

- No naturally occurring TRPM3 disease in animals was found (OMIA was not searched directly).
- **Orthologs:** Mouse Trpm3 (NCBITaxon:10090 (Mus musculus)) is functionally conserved: it is a heat- and pregnenolone-sulfate-gated nociceptor channel (PMID 21555074). Mouse TRPM3 cryo-EM structures with primidone show conserved drug-binding sites (PMID 39809942).
- **Zoonotic potential:** Not applicable.

---

## 15. Model Organisms

- **Trpm3 knockout mouse:** "TRPM3-deficient mice exhibited clear deficits in their avoidance responses to noxious heat and in the development of inflammatory heat hyperalgesia" (Vriens et al., *Neuron* 2011;70:482-494, PMID 21555074).
  - The model is relevant to pain and heat sensing.
  - It does not model the gain-of-function NDD.
  - A Trpm3 knockout also reduced kainate-induced seizure severity in the lateral amygdala, and TRPM3 activation worsened seizures (PMID 42764190, summary-level read).
- **Patient-variant knock-in mice:** No published patient-variant knock-in model (e.g., Val1002Met) was found in this search. This is a key gap.
- **Cellular models:**
  - HEK293T heterologous expression with Ca²⁺ imaging (Fura-2, GCaMP6) and whole-cell patch clamp is the main functional platform (PMIDs 32427099, 32343227, 36648066).
  - Cryo-EM of mouse TRPM3 (PMID 39809942) and human or pocket-mutant structures (PMID 41922314).
- **Limitations of current models:** HEK cells do not capture neurodevelopment, cerebellar degeneration or network epilepsy. Knockout mice model the opposite mechanism, loss rather than gain of function. No iPSC or organoid models were identified.
- **Resources:** MGI, IMPC and the other model-organism databases were not queried in this session.

---

### Key References (retrieved this session)

| PMID | Citation |
|---|---|
| 31278393 | Dyment DA et al. "De novo substitutions of TRPM3 cause intellectual disability and epilepsy." *Eur J Hum Genet* 2019;27:1611-1618. doi:10.1038/s41431-019-0462-x |
| 32427099 | Van Hoeymissen E et al. "Gain of channel function and modified gating properties in TRPM3 mutants causing intellectual disability and epilepsy." *eLife* 2020;9:e57190 |
| 32343227 | Zhao S et al. "Disease-associated mutations in the human TRPM3 render the channel overactive via two distinct mechanisms." *eLife* 2020;9:e55634 |
| 33853504 | Zhao S, Rohacs T. "The newest TRP channelopathy…" *Channels* 2021;15:386-397 |
| 36648066 | Burglen L et al. "Gain-of-function variants in the ion channel gene TRPM3 underlie a spectrum of neurodevelopmental disorders." *eLife* 2023;12:e81032 |
| 36821706 | Dyment D, Lines M, Innes AM. "TRPM3-Related Neurodevelopmental Disorder." GeneReviews (NBK589387), 2023 |
| 36929095 | Becker LL et al. "Primidone improves symptoms in TRPM3-linked DEE-SWAS." *Epilepsia* 2023;64:e61-e68 |
| 37684057 | Sundaramurthi JC et al. "De novo TRPM3 missense variant… cerebral palsy." *Cold Spring Harb Mol Case Stud* 2023;9:a006293 |
| 38522727 | Roelens R et al. "Neurodevelopmental disorders caused by variants in TRPM3." *BBA Mol Cell Res* 2024;1871:119709 |
| 39639951 | Pawelak A et al. "Case Report: Expanded delineation of phenotype of TRPM3-related neurodevelopmental disorders." *Front Pediatr* 2024;12:1435053 |
| 39749750 | Jolitz L et al. "Phenotype Spectrum of TRPM3-Associated Disorders." *Ann Neurol* 2025;97:561-570 |
| 39809942 | Yin Y et al. "Molecular basis of neurosteroid and anticonvulsant regulation of TRPM3." *Nat Struct Mol Biol* 2025;32:828-840 |
| 41922314 | Bazeli B et al. "Stereoselectivity and functional plasticity of a common ligand-binding pocket in TRPM3." *Nat Commun* 2026;17:4556 |
| 42047579 | Specchio N et al. DEE-SWAS review. *Epilepsia* 2026 |
| 42650333 | Samanta D. DEE-SWAS review. *Children* 2026 |
| 42764190 | Gyéresi A et al. "TRPM3 regulates fear memory encoding and seizure susceptibility in the lateral amygdala." *Br J Pharmacol* (summary-level read only) |
| 21555074 | Vriens J et al. "TRPM3 is a nociceptor channel involved in the detection of noxious heat." *Neuron* 2011;70:482-494 |
| 25090642 | Bennett TM et al. "Mutation of the melastatin-related cation channel, TRPM3, underlies inherited cataract and glaucoma." *PLoS One* 2014;9:e104000 |

Web sources: [PMC9886277](https://pmc.ncbi.nlm.nih.gov/articles/PMC9886277/) · [PMC11831877](https://pmc.ncbi.nlm.nih.gov/articles/PMC11831877/) · [PMC6777445](https://pmc.ncbi.nlm.nih.gov/articles/PMC6777445) · [PMC7253177](https://pmc.ncbi.nlm.nih.gov/articles/PMC7253177) · [PMC8057083](https://pmc.ncbi.nlm.nih.gov/articles/PMC8057083/) · [PMC4121231](https://pmc.ncbi.nlm.nih.gov/articles/PMC4121231) · [OMIM 620224 mirror](https://git.lsit.ucsb.edu/publicdata/nih-gov/raw/branch/main/www.ncbi.nlm.nih.gov/omim/620224) · [GeneReviews NBK589387](https://www.ncbi.nlm.nih.gov/books/NBK589387) (access blocked) · [NORD](https://rarediseases.org/rare-diseases/trpm3-related-neurodevelopmental-disorder/) · [Europe PMC REST API](https://www.ebi.ac.uk/europepmc/webservices/rest/) · [EBI OLS4](https://www.ebi.ac.uk/ols4/) · [HGNC REST](https://rest.genenames.org/fetch/symbol/TRPM3)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 24 |
| Resolved | 24 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 15 |
| Quoted claims found in source | 13 |
| Quoted claims **not** found in source | 2 |
| References weighed for topical relevance | 24 |
| On topic | 20 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

- `PMID:31278393`: "the occurrence of truncating variants and microdeletions in the general population suggests a pathomechanism other than simple haploinsufficiency"
  - closest text in source: "General-population truncating variants and microdeletions occur throughout TRPM3, suggesting a pathomechanism other than simple haploinsufficiency"
- `PMID:32427099`: "increased basal activity and sensitivity to stimulation by pregnenolone sulfate and by heat"
  - closest text in source: "Here we demonstrate that both mutations (V990M and P1090Q) have distinct effects on TRPM3 gating, including increased basal activity, higher sensitivity to stimulation by the endogenous neurosteroid pregnenolone sulfate (PS) and heat, and altered response to ligand modulation"

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 59 |
| Resolved | 58 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Terms whose name was checked | 44 |
| Terms named correctly | 44 |
| Terms named as a **different** term | 0 |

58 of 59 terms resolved to a current term; the rest could not be looked up either way.