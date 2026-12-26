---
provider: claude_code
cached: false
start_time: '2026-12-23T19:49:02.461153'
end_time: '2026-12-23T19:57:13.365395'
duration_seconds: 490.9
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: CK Syndrome
  mondo_id: MONDO:0010441
  category: Mendelian
  causal_genes: NSDHL
  omim_id: OMIM:300831
  synonyms: CK syndrome, X-linked recessive; X-linked intellectual disability-microcephaly-cortical
    malformation-thin habitus syndrome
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
  web_search_requests: 7
  num_turns: 31
  total_cost_usd: 1.9413812800000008
  session_id: 4500f919-796d-40aa-92c6-6308400c3e09
  stop_reason: end_turn
  permission_denials: 4
  denied_tools:
  - Bash
  - mcp__plugin_pubmed_PubMed__search_articles
  tool_calls: 231
  retrieval_calls: 227
  assistant_text_blocks: 1
citation_count: 43
reference_validation:
  total_references: 29
  verified: 28
  not_found: 1
  unverifiable: 0
  confabulation_rate: 0.034
  quotes_checked: 12
  quotes_valid: 12
  relevance_assessed: 28
  on_topic: 16
  unresolved_references:
  - PMID:14567972
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 93
  verified: 87
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 59
  labels_matching: 59
  not_configured: 5
  not_configured_terms:
  - DOID:0111898
  - GARD:0017210
  - ORPHA:251383
  - OMIA:002117
  - OMIM:300831
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** CK Syndrome
- **MONDO ID:** MONDO:0010441 (if available)
- **Causal gene(s):** NSDHL
- **OMIM:** OMIM:300831
- **Synonyms:** CK syndrome, X-linked recessive; X-linked intellectual disability-microcephaly-cortical malformation-thin habitus syndrome
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **CK Syndrome** covering all of the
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

# CK Syndrome (MONDO:0010441): Disease Characteristics Report

CK syndrome (CKS; OMIM 300831) is a very rare X-linked recessive neurodevelopmental disorder. It is caused by hemizygous, partial loss-of-function (hypomorphic) variants in ***NSDHL*** (HGNC:13398; OMIM 300275; Xq28), which encodes a sterol C4-decarboxylase of cholesterol biosynthesis. It is allelic to, but clinically distinct from, CHILD syndrome, MONDO:0010621 (CHILD syndrome).

**Scope and evidence limits**
- "CK syndrome" here means the NSDHL disorder only. It has nothing to do with creatine kinase.
- The primary literature is about four clinical papers. I read their abstracts, not their full texts. The full text of the key paper (McLarren 2010) could not be retrieved.
- Clinical detail comes mainly from the GeneReviews chapter (NBK51754, updated 5 Sept 2024). Entries marked "secondhand" come from a database summary of a paper I did not read.
- Quotes are short exact excerpts. HP, GO and other terms were looked up in OLS, JAX or UniProt.

---

## 1. Disease Information

**Overview.** The disorder combines intellectual disability, infantile seizures, microcephaly, cortical malformation, a characteristic face and a thin build. McLarren et al. state: "CK syndrome (CKS) is an X-linked recessive intellectual disability syndrome" ([PMID:21129721](https://pubmed.ncbi.nlm.nih.gov/21129721/), 2010). The name was proposed in 2009: "We propose the name of this new syndrome to be CK syndrome." ([PMID:19842190](https://pubmed.ncbi.nlm.nih.gov/19842190/)).

| Resource | Identifier | Source |
|---|---|---|
| MONDO | MONDO:0010441 (CK syndrome) | [OLS](https://www.ebi.ac.uk/ols4/api/ontologies/mondo/terms?obo_id=MONDO:0010441) |
| OMIM | 300831 (gene 300275) | OLS |
| Orphanet | 251383 | OLS |
| Disease Ontology / GARD | DOID:0111898 / GARD:0017210 | OLS |
| UMLS / MedGen | C3151781 / 463131 | OLS |
| SNOMED CT | 773329005 | [GARD](https://rarediseases.info.nih.gov/assets/singles/17210.json) |
| ICD-10, ICD-11, MeSH | None found. The Orphanet page could not be read. | – |

**Synonyms** (OLS)
- CK syndrome, X-linked recessive
- X-linked intellectual disability-microcephaly-cortical malformation-thin habitus syndrome
- "Mental retardation, X-linked, with thin body habitus and cortical malformation" (historic, discouraged)

**Data type.** The information is aggregated from published families and disease-level resources, not from EHR data.

---

## 2. Etiology

**Causal factor.** The cause is monogenic: germline hypomorphic NSDHL variants. GeneReviews states: "CK syndrome-associated variants cause partial loss of enzyme function." ([NBK51754](https://www.ncbi.nlm.nih.gov/books/NBK51754/)).

**Risk factors**
- *Genetic:* male sex with an NSDHL hypomorphic allele, usually inherited from a heterozygous mother. Each pregnancy of a heterozygous mother carries a 50% transmission risk (NBK51754).
- *Transmission distortion:* "A highly significant preferential transmission of the mutation was observed in this and previous families" ([PMID:25900314](https://pubmed.ncbi.nlm.nih.gov/25900314/), 2015). This rests on few families, so ascertainment bias is possible (my caution).
- *Environmental:* none identified.

**Protective factors and gene-environment interactions.** None reported in the sources retrieved. The variants are temperature-sensitive in vitro, which raises the question of whether fever worsens enzyme function. I found no clinical data on this, so it is speculation.

---

## 3. Phenotypes

Frequency bands are Orphanet's (very frequent = 80–99%; frequent = 30–79%), taken from the [GARD](https://rarediseases.info.nih.gov/assets/singles/17210.json) and [JAX HPO](https://ontology.jax.org/api/network/annotation/ORPHA:251383) records. They are category estimates from very few families, not measured percentages. GeneReviews gives only "all", "most" or "some".

### Neurological and behavioral

| Phenotype | Frequency | Detail |
|---|---|---|
| HP:0001249 (Intellectual disability) | Very frequent | Mild to severe (PMID:19842190) |
| HP:0001263 (Global developmental delay) | Very frequent | Also in the Indian case ([PMID:34091503](https://pubmed.ncbi.nlm.nih.gov/34091503/)) |
| HP:0000750 (Delayed speech and language development); HP:0001344 (Absent speech) | Very frequent (delay) | "Most cannot speak." (NBK51754) |
| HP:0001250 (Seizure) | All reported males | "All affected males have developed seizures in infancy." They range from many brief daily unresponsive episodes to prolonged generalized tonic-clonic seizures (NBK51754) |
| HP:0002126 (Polymicrogyria) | Very frequent | Most consistent MRI finding (NBK51754) |
| HP:0001302 (Pachygyria) | Very frequent | Polymicrogyria and/or pachygyria in 2 imaged members of the first family ([OMIM mirror](https://git.lsit.ucsb.edu/publicdata/nih-gov/raw/branch/main/www.ncbi.nlm.nih.gov/omim/300831)) |
| HP:0000252 (Microcephaly) | All reported males | More than 2–3 SD below the mean (NBK51754) |
| HP:0000718 (Aggressive behavior) | Frequent | Begins in infancy or early childhood (NBK51754) |
| HP:0007018 (Attention deficit hyperactivity disorder); HP:0000752 (Hyperactivity) | Frequent (hyperactivity) | "Most" males (NBK51754) |
| HP:0000737 (Irritability) | Very frequent | "Most" males (NBK51754) |
| HP:0002360 (Sleep disturbance) | Very frequent | Orphanet/HPO |
| HP:0001290 (Generalized hypotonia) | Frequent | Orphanet/HPO |
| HP:0001257 (Spasticity) | Reported | Lithuanian family (PMID:25900314) |
| HP:0002273 (Tetraparesis); HP:0034392 (Joint contracture) | Reported | NBK51754 |
| HP:0000763 (Sensory neuropathy) | One case | PMID:34091503 |

### Craniofacial and ocular

| Phenotype | Frequency |
|---|---|
| HP:0000276 (Long face); HP:0000275 (Narrow face) | Very frequent |
| HP:0007874 (Almond-shaped palpebral fissure); HP:0000582 (Upslanted palpebral fissure); HP:0000286 (Epicanthus) | Very frequent |
| HP:0000426 (Prominent nasal bridge); HP:0000272 (Malar flattening) | Very frequent |
| HP:0000218 (High palate); HP:0000678 (Dental crowding); HP:0000308 (Microretrognathia) | Very frequent |
| HP:0000358 (Posteriorly rotated ears) | Very frequent |
| HP:0001357 (Plagiocephaly) | Reported (PMID:25900314) |
| HP:0000486 (Strabismus) | Very frequent |
| HP:0000648 (Optic atrophy) | Reported (PMID:25900314) |

### Skeletal, growth, cardiac and prenatal

| Phenotype | Frequency and detail |
|---|---|
| HP:0001533 (Slender build) | All reported males (NBK51754) |
| HP:0100807 (Long fingers); HP:0010511 (Long toe) | Very frequent |
| HP:0002751 (Kyphoscoliosis); HP:0002938 (Lumbar hyperlordosis) | Very frequent per Orphanet; GeneReviews says only "some" have scoliosis and kyphosis |
| HP:0001382 (Joint hypermobility) | Frequent |
| HP:0001712 (Left ventricular hypertrophy) | One case, concentric (PMID:34091503) |
| HP:0001558 (Decreased fetal movement) | Lithuanian family (PMID:25900314) |

**Source conflicts**
- *Stature:* GeneReviews says "Linear growth is normal". A 2012 expression study described "disproportionate short stature" ([PMID:22113624](https://pubmed.ncbi.nlm.nih.gov/22113624/)). I favor GeneReviews, whose authors reviewed the clinical reports.
- *Autism:* GeneReviews says affected males do not meet ADI-R/ADOS criteria. [Hu et al. 2018](https://pmc.ncbi.nlm.nih.gov/articles/PMC6208182/) says they partly meet them. The two can be reconciled as subthreshold traits.

**Laboratory findings**
- Plasma and CSF cholesterol and plasma 24S-hydroxycholesterol are normal. Methyl sterols are raised in patient cells and CSF (PMID:21129721).
- HP:0003107 (Abnormal circulating cholesterol concentration) is explicitly excluded in the GARD record.

**Course and quality of life.** Seizures begin neonatally or in infancy. The other features appear to be lifelong and developmental. No formal quality-of-life study (EQ-5D, SF-36) was found. Absent speech, epilepsy, aggression and motor impairment would be expected to dominate daily burden (inference).

---

## 4. Genetic and Molecular Information

**Gene and protein** ([UniProt Q15738](https://rest.uniprot.org/uniprotkb/Q15738.txt))
- NSDHL: HGNC:13398, NCBI Gene 50814, MANE transcript NM_015922.3.
- Product: 373 aa sterol-4-alpha-carboxylate 3-dehydrogenase, decarboxylating (EC 1.1.1.170); a homodimer.
- Structures: PDB 6JKG and 6JKH.

### Pathogenic variants associated with CK syndrome (NM_015922.3)

| Variant | Class | Family | Classification and evidence |
|---|---|---|---|
| c.696_698del, p.Lys232del (rs121909833) | In-frame deletion, exon 7 | Original five-generation family of Russian Doukhobor descent, seven affected males | Pathogenic ([Ensembl/ClinVar](https://rest.ensembl.org/variation/human/rs121909833?content-type=application/json)); PMID:19842190, 21129721 |
| c.1098dup, p.Arg367SerfsTer33 (rs121909834) | Late frameshift extending into the 3′ UTR | Three-generation family from an X-exome screen | Pathogenic for CKS, single submitter with criteria ([MyVariant/ClinVar](https://myvariant.info/v1/query?q=rs121909834&fields=clinvar)); absent from 224 controls (OMIM); [PMID:19377476](https://pubmed.ncbi.nlm.nih.gov/19377476/), 21129721 |
| c.455G>A, p.Gly152Asp (rs2521798824) | Missense | Five-generation Lithuanian family | SIFT 0.01, PolyPhen 1.0 ([VEP](https://rest.ensembl.org/vep/human/hgvs/ENST00000370274:c.455G%3EA?content-type=application/json)); no ClinVar classification provided; PMID:25900314 |

- GeneReviews says these three variants "have been consistently associated with CK syndrome."
- ClinVar also carries c.387del (p.Ile129fs) as likely pathogenic for both CK and CHILD syndrome. An early frameshift would be expected to be null, so the CK label looks doubtful without clinical data (my interpretation).
- The variant in the 2021 Indian case is not stated in the abstract, and I could not confirm it.

**Other genetic attributes**
- *Allele frequency:* no gnomAD frequency was returned for any of the three variants. This means "not retrieved", not "confirmed absent".
- *Origin:* germline.
- *Functional consequence:* hypomorphic loss of function through protein instability.
- *Gene-disease validity:* ClinGen rates NSDHL–CK syndrome **Moderate** (20 Jan 2021) ([ClinGen](https://search.clinicalgenome.org/kb/genes/HGNC:13398)).
- *Structural variants:* no large deletions or duplications have been reported in CKS (NBK51754). A maternally inherited 260-kb Xq28 duplication including NSDHL was found in an 8-year-old boy with autism and normal cognition. It is a separate entity ([PMID:30376821](https://pubmed.ncbi.nlm.nih.gov/30376821/)).
- *Modifier genes and epigenetics:* no data found.

**Genotype-phenotype logic.** Null or severe alleles cause CHILD syndrome in heterozygous females and are usually lethal in males. Partial-function alleles allow male survival with a brain-predominant disease (NBK51754).

---

## 5. Environmental Information

No toxic, lifestyle or infectious contributors have been reported. This section is not applicable to a fully penetrant monogenic disorder.

---

## 6. Mechanism and Pathophysiology

### Ordered causal chain

1. A hemizygous NSDHL variant (p.Lys232del, p.Arg367SerfsTer33 or p.Gly152Asp) **leads to** a misfolded, unstable enzyme. *Demonstrated for the first two in patient-variant assays (PMID:21129721).*
2. Misfolding at 37 °C **results in** degradation and low NSDHL abundance, with some function retained at 30 °C. *Demonstrated in vitro (OMIM, citing PMID:21129721; PMID:40222685).*
3. Low abundance **causes** partial loss of sterol C4-demethylation. *Supported by raised methyl sterols and yeast complementation.*
4. The enzymatic block **branches**:
   - **4a.** Methyl sterols accumulate in cells and CSF. *Demonstrated in patients.*
   - **4b.** Local brain cholesterol synthesis may fall at critical stages. *Inferred: patient CSF and plasma cholesterol are normal.*
5. Branch 4a **is proposed to lead to** neurotoxicity and disturbed neurogenesis. *Hypothesis in humans, supported by mouse data.*
6. Branch 4b **may lead to** reduced Sonic hedgehog signaling and less progenitor proliferation. *Demonstrated in Nsdhl-null mouse cerebellar precursors; inferred in humans.*
7. Disturbed progenitor proliferation, migration and neuron survival **results in** polymicrogyria/pachygyria and microcephaly. *Inferred from mouse models and patient MRI.*
8. Cortical malformation **results in** seizures, intellectual disability and probably the behavioral phenotype. GeneReviews attributes seizures to it as likely; *the rest is inferred.*
9. The thin habitus, facial features and skeletal findings have **no demonstrated mechanism**.

### Supporting detail

**Protein dysfunction**
- The mutant proteins "show temperature-sensitive protein stability and complementation in Erg26-deficient yeast." (PMID:21129721).
- A 2025 survey of 13 missense mutants and one deletion found "protein expression levels were low for all mutants". Some were rescued at 30 °C or by CHEBI:17754 (glycerol). HSP70 and HSP90 were needed for optimal expression ([PMID:40222685](https://pubmed.ncbi.nlm.nih.gov/40222685/)).
- UniProt annotates residues 370–373 as a motif that prevents secretion from the ER. The c.1098dup frameshift begins at residue 367, so it should destroy this motif (my inference, not tested in the sources read).
- Terms: GO:0006457 (protein folding).

**Biochemical abnormality**
- NSDHL performs NAD(P)+-dependent oxidative decarboxylation of C4 methyl groups in post-squalene cholesterol synthesis (UniProt).
- Cells grown in cholesterol-depleted medium show raised methyl- and carboxysterols and slightly low cholesterol (NBK51754).
- Terms: GO:0006695 (cholesterol biosynthetic process); CHEBI:16113 (cholesterol); CHEBI:15889 (sterol); CHEBI:18009 (NADP(+)).

**Toxic precursor versus deficiency**
- "We hypothesize that methyl sterol accumulation, not only cholesterol deficiency, causes CKS" (PMID:21129721).
- 4-methyl sterol build-up "causes severe cellular and developmental phenotypes in all organisms" ([PMID:30691248](https://pubmed.ncbi.nlm.nih.gov/30691248/), review, 2019).
- In mice lacking the partner enzyme Hsd17b7, abnormal sterol precursors were linked to precocious neurogenesis and cortical dysgenesis ([PMID:26921468](https://pubmed.ncbi.nlm.nih.gov/26921468/), 2016).

**Why the brain is vulnerable**
- "Due to the blood-brain barrier, brain tissue cannot utilize dietary or peripherally produced cholesterol." ([PMID:20929975](https://pubmed.ncbi.nlm.nih.gov/20929975/), review, 2011).

**Hedgehog signaling**
- In radial-glia *Nsdhl* knockout mice, defective SHH signaling impaired granule precursor proliferation. In culture "this defect is almost completely rescued by supplementation of the culture media with exogenous cholesterol". Methyl sterol accumulation appeared linked to cell death ([PMID:25652406](https://pubmed.ncbi.nlm.nih.gov/25652406/), 2015).
- McLarren et al. concluded that reduced hedgehog signaling does not fully explain CKS (from a search excerpt of [the article](https://www.cell.com/ajhg/fulltext/S0002-9297(10)00591-4), not a full reading).
- Terms: GO:0007224 (smoothened signaling pathway); GO:0061351 (neural precursor cell proliferation); GO:0006915 (apoptotic process); GO:0001764 (neuron migration); GO:0021987 (cerebral cortex development).

**EGFR trafficking**
- Loss of SC4MOL or NSDHL increased EGFR degradation in tumor cells, and EGFR activation was reduced in NSDHL-deficient mouse skin ([PMID:23125191](https://pubmed.ncbi.nlm.nih.gov/23125191/), 2013). Relevance to CKS is unproven.
- Term: GO:0007173 (epidermal growth factor receptor signaling pathway).

**Upstream regulation**
- mTORC1 controls sterol synthesis genes in developing mouse cortex ([PMID:34204880](https://pubmed.ncbi.nlm.nih.gov/34204880/), 2021). This is contextual, not CKS-specific.

**Cell types involved:** CL:0000681 (radial glial cell); CL:0010012 (cerebral cortex neuron); CL:0002362 (cerebellar granule cell precursor).

**Not available for CKS:** immune involvement, transcriptomics, proteomics, epigenomics, single-cell or spatial data, and CRISPR screens.

---

## 7. Anatomical Structures Affected

| Level | Structures |
|---|---|
| Primary organ | UBERON:0000955 (brain), especially UBERON:0000956 (cerebral cortex) |
| Eye | UBERON:0000941 (cranial nerve II), affected in optic atrophy |
| Musculoskeletal | UBERON:0001130 (vertebral column); limbs and digits |
| Cardiac | UBERON:0002084 (heart left ventricle), one case |
| Fluid compartment | UBERON:0001359 (cerebrospinal fluid), raised methyl sterols |
| Subcellular | GO:0005789 (endoplasmic reticulum membrane); GO:0005811 (lipid droplet) (UniProt) |

- **Tissue expression:** NSDHL is found in cholesterol- and steroid-producing tissues and in all peripheral tissues affected by CHILD or CK syndrome (PMID:22113624). In mice, postnatal brain expression is highest in cortical and hippocampal neurons ([PMID:19631568](https://pubmed.ncbi.nlm.nih.gov/19631568/)).
- **Lateralization:** no asymmetric pattern has been described in CKS, unlike the unilateral lesions of CHILD syndrome. Whether the cortical malformation is symmetric was not stated in the sources read.

---

## 8. Temporal Development

- **Onset:** congenital. Malformations arise before birth. Weak fetal movements were seen in one family (PMID:25900314). Seizures were neonatal in the original family (OMIM) and infantile in all reported males (NBK51754). Term: HP:0003623 (Neonatal onset).
- **Progression:** no staging system or longitudinal natural history study exists. The underlying picture appears static, but spasticity, contractures and spinal curvature may emerge as secondary problems (inference).
- **Duration:** lifelong. Remission has not been described.
- **Critical period:** probably fetal cortical development through early postnatal life. In mice, in situ brain cholesterol synthesis becomes essential once the blood-brain barrier forms and maternal supply ends (PMID:25652406).

---

## 9. Inheritance and Population

**Epidemiology**
- "The prevalence of CK syndrome is unknown; it is thought to be rare." (NBK51754). No incidence data exist.
- "To date, 25 affected males from three unrelated families have been reported" (NBK51754). The 2015 paper had counted 13 patients from two families (PMID:25900314). The Indian boy (PMID:34091503) should represent a fourth family, so the GeneReviews family count may not include him.
- GARD lists "1 to 8,000" people worldwide. This is a broad modelled range, not an observed count.

**Genetics**

| Attribute | Finding |
|---|---|
| Inheritance | HP:0001419 (X-linked recessive inheritance) |
| Penetrance | "Penetrance appears to be complete in NSDHL-related disorders." (NBK51754) |
| Expressivity | Variable; intellectual disability ranges from mild to severe even within one family (PMID:19842190) |
| Female carriers | "Carrier females have normal physical appearance and intelligence." (PMID:19842190). Irritability and aggression have been reported in some (NBK51754) |
| Anticipation | Not reported |
| Germline mosaicism | Possible in mothers of simplex cases, giving a low sibling risk above population level (NBK51754) |
| Founder effect | Not established; the original family is of Doukhobor descent (OMIM) |
| Consanguinity | Not relevant to an X-linked trait |
| Carrier frequency | Unknown |

**Demographics.** Essentially all reported patients are male. Families are of Russian Doukhobor, Lithuanian and Indian origin, plus one from the X-exome cohort. This reflects ascertainment, not known ethnic risk.

---

## 10. Diagnostics

**Diagnostic standard.** "The diagnosis of CK syndrome is established in a male proband with a hemizygous NSDHL hypomorphic pathogenic variant" ([PMID:21290788](https://pubmed.ncbi.nlm.nih.gov/21290788/)). No consensus clinical criteria have been published. A variant of uncertain significance neither confirms nor excludes the diagnosis (NBK51754).

**Genetic testing**

| Test | Utility |
|---|---|
| NSDHL sequencing | Detects 100% of known CKS variants (NBK51754); this rests on only three variants |
| Intellectual disability or epilepsy panel | Useful; a 542-gene panel solved the Lithuanian family (PMID:25900314) |
| Exome or genome sequencing | Preferred when the phenotype is nonspecific, which is typical |
| Deletion/duplication analysis | No CKS yield so far |
| Karyotype, FISH, mtDNA, repeat testing | Not indicated for CKS itself; may be used to exclude other causes |

**Biochemical tests**
- Standard serum cholesterol is normal and **cannot exclude CKS**. Serum methyl sterols are also almost always normal.
- Informative tests are methyl sterols in lymphoblastoid cells grown in cholesterol-depleted medium (NBK51754) and in CSF (PMID:21129721). These are best used to support variant interpretation.

**Imaging and physiology**
- Brain MRI for polymicrogyria or pachygyria; EEG; spine radiographs as needed; ophthalmologic examination (NBK51754).
- An echocardiogram is reasonable given one report of ventricular hypertrophy. This is my suggestion, not a GeneReviews recommendation.
- No diagnostic biopsy or pathology finding is established.

**Differential diagnosis** (condensed from GeneReviews Table 3)

| Disorder | Gene | Features that distinguish it from CKS |
|---|---|---|
| MONDO:0010655 (intellectual developmental disorder, X-linked, syndromic, Lujan-Fryns type) | MED12 | Large head, short philtrum, hypernasal speech |
| MONDO:0010664 (intellectual developmental disorder, X-linked, syndromic, Snyder-Robinson type) | SMS | Osteoporosis, prominent lower lip, unsteady gait |
| ZDHHC9-related intellectual disability | ZDHHC9 | No other dysmorphic features |
| MONDO:0010653 (Renpenning syndrome) | PQBP1 | Short stature, heart defects, cleft palate, microphthalmia |
| MONDO:0010278 (Christianson syndrome) | SLC9A6 | Truncal ataxia, ophthalmoplegia |
| MONDO:0008426 (Shprintzen-Goldberg syndrome) | SKI | Craniosynostosis, cardiovascular and abdominal wall defects |
| Alpha-thalassemia X-linked intellectual disability | ATRX | Short stature, infantile hypotonia |
| Early-onset cblC disease | MMACHC | Megaloblastic anemia, pigmentary retinopathy |
| X-linked intellectual disability with epilepsy | ATP6AP2 | Progressive gait disturbance, pes planus |

**Screening.** I found no evidence of newborn screening for CKS. Cascade testing of maternal relatives is appropriate once the family variant is known.

---

## 11. Outcome and Prognosis

- **Survival:** "It is unknown whether life span in males with CK syndrome is abnormal." "One reported individual is alive at age 62 years" (NBK51754). No survival or mortality rates exist.
- **Morbidity:** severe communication impairment, epilepsy, behavioral disturbance, spasticity or contractures, scoliosis and visual impairment.
- **Reproduction:** "To date, no male with CK syndrome has reproduced." (NBK51754).
- **Recovery:** not expected, because the cortical malformation is structural (inference).
- **Prognostic factors or biomarkers:** none validated. Degree of residual enzyme activity and seizure control are plausible but untested.

---

## 12. Treatment

There is no disease-specific treatment, and GeneReviews notes that no clinical practice guidelines exist. Care is supportive: NCIT:C15747 (Supportive Care).

| Need | Management (NBK51754) | NCIT term |
|---|---|---|
| Epilepsy | Standard antiseizure medication by an experienced neurologist; "none has been demonstrated effective specifically for this disorder" | NCIT:C264 (Anticonvulsant Agent) |
| Aggression, ADHD | Behavior modification and/or drug therapy | NCIT:C15184 (Behavioral Intervention) |
| Developmental delay | Early intervention, individualized education | NCIT:C159269 (Special Education) |
| Speech | Speech-language evaluation and support | NCIT:C159273 (Speech Language Therapy) |
| Spasticity, contractures | Stretching, positioning and mobility devices | NCIT:C15302 (Physical Therapy); NCIT:C121351 (Occupational Therapy) |
| Scoliosis | Management by an orthopedist | – |
| Strabismus, low vision | Ophthalmology and low-vision services | – |
| Family support | Social work, care coordination, transition planning from about age 10 | – |

**Surveillance.** Review development, behavior, seizures and spine yearly or as needed, with eye follow-up as advised by the ophthalmologist (NBK51754).

**Experimental approaches (none tested in CKS patients)**
- *Trials:* ClinicalTrials.gov returned zero studies for "NSDHL" and for "CK syndrome" ([query](https://clinicaltrials.gov/api/v2/studies?query.term=NSDHL), December 2026).
- *Protein rescue:* chemical chaperones are the most CKS-relevant lead, because the disease alleles are unstable but partly functional. Evidence is in vitro only (PMID:40222685).
- *Pathway-directed statin plus cholesterol:* case-level topical use is reported in **CHILD** skin disease ([PMID:40464756](https://pubmed.ncbi.nlm.nih.gov/40464756/), [PMID:42083494](https://pubmed.ncbi.nlm.nih.gov/42083494/); titles only read). In *Hsd17b7* mutant mice, "Combined administration of a statin and dietary cholesterol in utero achieved partial reversal" (PMID:26921468). Neither supports use in CKS patients today.
- *Gene, cell and RNA therapies; pharmacogenomics:* nothing CKS-specific was found.

---

## 13. Prevention

- **Primary:** NCIT:C15240 (Genetic Counseling) and reproductive options. Prenatal and preimplantation genetic testing are possible once the familial variant is known (NBK51754).
- **Recurrence risk:** with a heterozygous mother, each son has a 50% chance of being affected and each daughter a 50% chance of being heterozygous. The mother of an affected male should be offered NCIT:C15709 (Genetic Testing); fathers do not need testing (NBK51754).
- **Secondary:** early molecular diagnosis to guide seizure, vision and developmental care.
- **Tertiary:** surveillance for scoliosis, contractures and seizure change.
- **Immunization, public health, environmental and prophylactic measures:** no disease-specific measures. Routine care applies.

---

## 14. Other Species and Natural Disease

No natural animal counterpart of CK syndrome is known. Natural *NSDHL* disease in animals resembles CHILD syndrome, with skin lesions in heterozygous females.

| Species | Finding | Source |
|---|---|---|
| NCBITaxon:9615 (Canis lupus familiaris), Labrador Retriever | Deletion of >14 kb removing the last three exons; lesions along Blaschko's lines; two male littermates of an affected dog died at birth | [PMID:28739597](https://pubmed.ncbi.nlm.nih.gov/28739597/), 2017 |
| NCBITaxon:9615 (Canis lupus familiaris), Chihuahua cross | c.718_722delGAACA, p.Glu240Profs*17; progressive epidermal nevi | [PMID:33143176](https://pubmed.ncbi.nlm.nih.gov/33143176/), 2020 |
| NCBITaxon:9685 (Felis catus), domestic shorthair | Heterozygous missense variant; lesions resembling linear verrucous nevi | [PMID:30474267](https://pubmed.ncbi.nlm.nih.gov/30474267/), 2019 |

[OMIA](https://omia.org/results/?search_type=advanced&gene_symbol=NSDHL) lists these as OMIA:002117-9615 (dog) and OMIA:002117-9685 (cat). The pathway is deeply conserved: mouse NSDHL rescues *erg26*-deficient yeast ([PMID:14567972](https://pubmed.ncbi.nlm.nih.gov/14567972/)). The disorder is not transmissible.

---

## 15. Model Organisms

MGI lists **zero mouse models annotated to CK syndrome** ([MGI](https://www.informatics.jax.org/disease/OMIM:300831)). The available models inform the mechanism but do not reproduce the disease. The mouse gene is *Nsdhl* (NCBI Gene 18194).

| Model | Key findings | Relevance to CKS |
|---|---|---|
| Bare patches (Bpa) and striated (Str) mice, NCBITaxon:10090 (Mus musculus) | Allelic *Nsdhl* mutations; X-linked dominant and male-lethal ([PMID:10369263](https://pubmed.ncbi.nlm.nih.gov/10369263/)) | Models CHILD syndrome better |
| Str alleles | Two Str alleles behave as hypomorphs in yeast (PMID:14567972) | Closest allele class, but males still die |
| Mutant male embryos | Most alleles lethal at E10.5–13.5 with a thin, poorly vascularized UBERON:0003946 (placenta labyrinth) ([PMID:15639195](https://pubmed.ncbi.nlm.nih.gov/15639195/)); hedgehog signaling implicated ([PMID:17028112](https://pubmed.ncbi.nlm.nih.gov/17028112/)) | Explains lethality of severe alleles |
| Mutant male embryonic brain | Thin, disorganized cortex, more apoptosis, less proliferation (secondhand: OMIM summary citing McLarren 2010) | Direct cortical parallel |
| Bpa(1H)/+ mosaic females | Mutant cells in cortex and retina are lost over the animal's life (PMID:19631568) | May bear on mild carrier phenotype (inference) |
| Conditional *Nsdhl*(tm1.1Hrm) with GFAP-cre | Males born alive; ataxia by postnatal day 8–10, then death; loss of cortical and hippocampal neurons; cerebellar apoptosis (PMID:25652406) | Best CNS model, but null and much more severe |
| *Hsd17b7* "rudolph" mouse | Abnormal sterols, reduced hedgehog response, forebrain defects ([PMID:21912524](https://pubmed.ncbi.nlm.nih.gov/21912524/)) | Same pathway, different gene |
| *erg26*-deficient NCBITaxon:4932 (Saccharomyces cerevisiae) | Tests function of human and mouse alleles | Useful for classifying variants |
| Patient lymphoblastoid cells | Raised methyl sterols | Biochemical assay |

**Main gap.** No knock-in mouse carrying a human CKS allele was found. A 2026 review of post-lanosterol disorder models lists Smith-Lemli-Opitz, desmosterolosis, lathosterolosis and CHILD syndrome in its abstract, but not CK syndrome ([PMID:42589509](https://pubmed.ncbi.nlm.nih.gov/42589509/)). Patient-derived neurons or cortical organoids would be a logical next step.

---

## Recent Developments (2021–2026)

- **2021:** the phenotype was extended to ventricular hypertrophy and sensory neuropathy, and the authors warned "that CK syndrome may be unrecognized due to limited clinical knowledge" (PMID:34091503).
- **2021:** human NSDHL crystal structures were published with a new inhibitor ([PMID:32140747](https://pubmed.ncbi.nlm.nih.gov/32140747/)).
- **2024:** GeneReviews was comprehensively updated (NBK51754).
- **2025:** mutant protein rescue by low temperature or glycerol was shown in vitro (PMID:40222685).
- My searches found no new CK syndrome patient report after 2021.

## Confidence and Key Gaps

| Statement | Confidence |
|---|---|
| Hypomorphic NSDHL variants cause CKS | High; segregation in several families plus functional data, though ClinGen's formal rating is Moderate |
| Core phenotype (intellectual disability, infantile seizures, microcephaly, thin habitus) | High |
| Exact phenotype percentages | Low; no reliable counts found |
| Methyl sterol toxicity as the main driver | Moderate; a hypothesis with supporting patient and mouse data |
| Reduced hedgehog signaling in human CKS | Low; mouse evidence only |
| Prevalence and life expectancy | Unknown |

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 29 |
| Resolved | 28 |
| Unresolved (possible confabulation) | 1 |
| Unverifiable | 0 |
| Quoted claims checked | 12 |
| Quoted claims found in source | 12 |
| Quoted claims **not** found in source | 0 |
| References weighed for topical relevance | 28 |
| On topic | 16 |
| Off topic | 0 |

### Unresolved references

These identifiers did not resolve to a record and may be fabricated. A lookup that failed for transport reasons is indistinguishable from one that failed because the record does not exist, so spot-check before acting on them:

- `PMID:14567972` (4 mentions) - Identifier did not resolve to a record

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 93 |
| Resolved | 87 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 5 |
| Terms whose name was checked | 59 |
| Terms named correctly | 59 |
| Terms named as a **different** term | 0 |

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `DOID:0111898` (1 mention)
- `GARD:0017210` (1 mention)
- `ORPHA:251383` (2 mentions)
- `OMIA:002117` (2 mentions)
- `OMIM:300831` (2 mentions)

87 of 93 terms resolved to a current term; the rest could not be looked up either way.