---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-31T23:17:59.457925'
end_time: '2026-12-31T23:22:00.599826'
duration_seconds: 241.14
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: ARHGAP29-related Non-syndromic Orofacial Cleft
  mondo_id: MONDO:1060132
  category: Mendelian
  causal_genes: ARHGAP29
  omim_id: not recorded
  synonyms: ARHGAP29-related nonsyndromic orofacial cleft; ARHGAP29-related non-syndromic
    cleft lip with or without cleft palate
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
  num_turns: 15
  total_cost_usd: 1.0644847700000004
  session_id: 0310e596-6182-4ff6-b363-76792824f06d
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 58
  retrieval_calls: 56
  assistant_text_blocks: 2
citation_count: 13
reference_validation:
  total_references: 24
  verified: 24
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  relevance_assessed: 24
  on_topic: 22
  validator_version: 0.8.0
term_validation:
  total_terms: 36
  verified: 35
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 26
  labels_matching: 26
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** ARHGAP29-related Non-syndromic Orofacial Cleft
- **MONDO ID:** MONDO:1060132 (if available)
- **Causal gene(s):** ARHGAP29
- **OMIM:** not recorded
- **Synonyms:** ARHGAP29-related nonsyndromic orofacial cleft; ARHGAP29-related non-syndromic cleft lip with or without cleft palate
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **ARHGAP29-related Non-syndromic Orofacial Cleft** covering all of the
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

Still gathering sources: now getting the remaining PMIDs (Savastano 2017, the 2025 mouse studies, the 1p22 GWAS).

# ARHGAP29-related non-syndromic orofacial cleft (MONDO:1060132): research report

**Scope:** This report covers MONDO:1060132 (ARHGAP29-related non-syndromic orofacial cleft). The causal gene is **ARHGAP29** (HGNC:30207), which encodes Rho GTPase activating protein 29 and sits at chromosome 1p22.1. I included both cleft lip with or without cleft palate (CL/P) and isolated cleft palate (CPO), because the published phenotype range covers both.

**Sources and limits:** I checked identifiers against EBI OLS4 and the HGNC REST service. I read the primary papers as full text in PMC where possible; a few details came from search-engine summaries and are marked as such. PubMed abstract pages were blocked by a cookie wall, so one PMID could not be confirmed (Savastano 2017, cited by DOI). I did not retrieve sources on epidemiology, treatment outcomes, quality of life, or NCIT terms specific to this gene, and those sections say so.

---

## 1. Disease information

**Overview.** MONDO describes the disease as *"Any orofacial cleft in which the cause of the disease is a mutation in the ARHGAP29 gene."* (OLS4, MONDO:1060132). People carry a heterozygous, usually loss-of-function (LoF) ARHGAP29 variant. The variant is passed down as a dominant trait with incomplete penetrance and variable expressivity. The cleft ranges from a microform cleft lip to a complete bilateral cleft lip and palate, and some carriers have cleft palate only (Ranji et al. 2024, PMID 39506048; Liu et al. 2017, PMID 28029220).

**Identifiers**

| Resource | ID |
|---|---|
| MONDO | MONDO:1060132 (ARHGAP29-related non-syndromic orofacial cleft). No synonyms recorded; no child terms. |
| Gene | HGNC:30207 (ARHGAP29); OMIM gene 610496; NCBI Gene 9411; Ensembl ENSG00000137962; alias PARG1 |
| OMIM phenotype | None recorded for this disease |
| Orphanet, ICD-10/11, MeSH | No gene-specific entry retrieved. It falls under the general cleft lip/palate categories. |

**Synonyms:** ARHGAP29-related nonsyndromic orofacial cleft; ARHGAP29-related non-syndromic cleft lip with or without cleft palate.

**Source of the data:** Everything comes from published family and cohort studies, not from EHRs or aggregated disease-level resources.

## 2. Etiology

**Primary cause.** Heterozygous germline ARHGAP29 variants, mostly truncating.
- Savastano et al. (Clin Genet 2017;91:683–689, DOI 10.1111/cge.12823; PMID not confirmed) studied 188 familial NSCL/P probands. They found *"a significant mutational burden ... for LoF (Sequence Kernel Association Test, P=0.0005) but not for missense variants in ARHGAP29"* and concluded that *"rare variants leading to haploinsufficiency of ARHGAP29 represent an important etiological clefting mechanism."* These quotes are from the abstract as returned by search.

**How the gene was found.**
- A GWAS mapped a CL/P locus to 1p22, near ABCA4. Beaty et al. 2010 (PMID 20436469) is titled *"A genome-wide association study of cleft lip with and without cleft palate identifies risk variants near MAFB and ABCA4."*
- Leslie et al. 2012 (PMID 23008150) proposed ARHGAP29 as the gene behind that signal: *"Sequencing of ARHGAP29 revealed eight potentially deleterious variants in cases."*

**Genetic risk factors**
- **Rare variants.** Known LoF and missense variants are listed in Section 4.
- **Common variants.** Letra et al. 2014 (PMID 25163644) studied families of non-Hispanic white (NHW) and Hispanic ancestry:
  - *"Two intronic SNPs (rs1541098 and rs3789688) showed strong association with NSCL/P in all NHW families."* The p-values were 0.0005 and 0.0002.
  - *"A SNP in the 3′ UTR (rs1576593) also showed strong association."*
  - There was no association in Hispanic families.
- **Gene–gene interactions.**
  - Letra et al. 2014 reported rs3789688 × TP63 rs4575879 (P=0.00001), plus interactions with PBX2 and WNT3, and no ARHGAP29–IRF6 interaction.
  - Wang et al. 2020 (PMID 32211112) reported BMP4 × ARHGAP29 interactions in Han Chinese trios with cleft lip only. I saw only the title, not the data.
- **Common variants do not explain penetrance.** In Savastano 2017, the IRF6 GWAS SNP rs642961 and the 1p22 SNPs rs560426 and rs4147811 *"do not seem to contribute to the penetrance"* in co-segregation analysis.

**Environmental risk, protective factors, and gene–environment interactions:** I found no ARHGAP29-specific data. General cleft risk factors (maternal smoking, folate status and others) were not retrieved in this session and are not asserted here.

## 3. Phenotypes

| Phenotype | HPO | Type | Onset | Frequency / notes |
|---|---|---|---|---|
| Orofacial cleft (umbrella term) | HP:0000202 (Orofacial cleft) | Physical malformation | Congenital | About 89% of carriers affected in Ranji 2024 (8/9); 59% penetrance in Savastano 2017 |
| Cleft lip with cleft palate | HP:0410030 (Cleft lip) + HP:0000175 (Cleft palate) | Malformation | Congenital | The most common presentation. Examples: complete unilateral left CLP; complete bilateral CLP (Ranji 2024, PMID 39506048); CLP with palatal fistula (Tang 2020, PMID 33150183) |
| Unilateral cleft lip | HP:0100333 (Unilateral cleft lip); HP:5201001 (Complete unilateral cleft lip) | Malformation | Congenital | Reported (Ranji 2024, family F1, p.Met1Thr; variant classed as VUS) |
| Bilateral cleft lip | HP:0100336 (Bilateral cleft lip); HP:5201011 (Complete bilateral cleft lip) | Malformation | Congenital | Reported (Ranji 2024, family F4) |
| Microform cleft lip | HP:5201013 (Microform bilateral cleft lip) or HP:0011340 (Incomplete cleft of the upper lip) | Malformation | Congenital | Ranji 2024: phenotypes ranged *"from microform CL"* |
| Isolated cleft palate, soft only or soft plus hard | HP:0000175 (Cleft palate); HP:0000185 (Cleft soft palate) | Malformation | Congenital | Liu 2017 (PMID 28029220), one CPO family with p.Ser552Pro: 4 affected relatives had a soft-palate-only cleft and 3 had a hard-and-soft palate cleft |
| Dental anomalies | HP:0000668 (Hypodontia), tentative | Sign | Childhood | The Tang 2020 proband had "altered dentition". Not characterized further. |

**Severity, progression and quality of life**
- Severity varies widely, even within a family.
- The malformation does not progress.
- Quality-of-life data were not retrieved for this gene-defined group.
- Common cleft sequelae include HP:0011968 (Feeding difficulties), HP:0000220 (Velopharyngeal insufficiency) and HP:0000405 (Conductive hearing impairment). These are general cleft associations, not documented specifically in ARHGAP29 carriers.

## 4. Genetic and molecular information

**Gene:** ARHGAP29, HGNC:30207, 1p22.1, OMIM 610496. The protein is a RhoGAP, with the suggested GO term GO:0005096 (GTPase activator activity). Ranji 2024 reports a gnomAD pLI of 1.0, which means LoF variants are not tolerated in the general population.

**Reported variants.** RefSeq transcripts NM_004815.3 / NM_004815.4.

| Variant | Type | Phenotype and cohort | Classification / evidence | Reference |
|---|---|---|---|---|
| c.62_63delCT, p.(Ser21Tyrfs*20) | Frameshift | NSCL/P | Found in unaffected relatives too (incomplete penetrance) | Leslie 2012, PMID 23008150 |
| c.976A>T, p.(Lys326*) | Nonsense | NSCL/P | Modeled in a mouse knock-in (K326X) | Leslie 2012; Paul 2017, PMID 28817352 |
| 14 missense variants (e.g., p.Thr26Ala, p.Arg616His, p.Thr622Met, p.Ala832Thr, p.Ile845Val, p.Arg1142Gln) | Missense | NSCL/P | Rare variants in 4.6% of cases vs 2.7% of controls (p=0.03); not significant after Bonferroni correction | Leslie 2012 |
| Four LoF, five missense, one in-frame deletion | Mixed | 188 familial NSCL/P | Burden signal for LoF only | Savastano 2017 (DOI 10.1111/cge.12823) |
| Exon 1 truncating variant | Truncating | One Indian NSCL/P subject | Title only retrieved | Chandrasekharan 2014, PMID 25512736 |
| Splicing variant | Splice | NSCL/P | Title only retrieved | Yu 2022, PMID 32698641 |
| c.1654T>C, p.(Ser552Pro) | Missense | CPO family | Lost activity in a zebrafish assay; one unaffected carrier | Liu 2017, PMID 28029220 |
| c.2615C>T, p.(Ala872Val) | Missense | Chinese NSCL/P family | ACMG criteria PM1, PM2, PP1; absent from gnomAD; one unaffected carrier | Tang 2020, PMID 33150183 |
| c.451C>T, p.(Leu151Phe) | Missense | Chinese NSCL/P family | Mentioned in the introduction only | Chi 2024, PMID 40230422 |
| c.2T>C, p.(Met1Thr) | Start-loss | Unilateral CL | VUS; did not segregate with the cleft | Ranji 2024, PMID 39506048 |
| c.1112delA, p.(Lys371Serfs*12) | Frameshift | Complete unilateral left CLP | Pathogenic | Ranji 2024 |
| c.1939C>T, p.(Arg647*) | Nonsense | Complete left CLP | Likely pathogenic | Ranji 2024 |
| c.3170delA, p.(Asn1057Ilefs*34) | Frameshift | Complete bilateral CLP; carrier mother unaffected | Likely pathogenic | Ranji 2024 |

**Other molecular features**
- **Allele frequency:** The pathogenic variants listed are absent or ultra-rare in gnomAD, ExAC and 1000 Genomes (Tang 2020; Liu 2017).
- **Origin:** Germline.
- **Mechanism:** Haploinsufficiency (LoF). Some missense variants reduce protein activity in functional assays (Liu 2017).
- **Modifier genes:** None proven. TP63, PBX2, WNT3 and BMP4 are candidates from the interaction studies above.
- **Epigenetics and chromosomal abnormalities:** No data retrieved.

**Key abstract quotes**
- Ranji 2024: *"it may be mutated in ∼4% of them (4/97 in our cohort) with high penetrance (89%)."*
- Liu 2017: *"A functional assay in zebrafish embryos showed that the encoded protein lacks the activity possessed by its wild-type (WT) counterpart."*

## 5. Environmental information

No environmental, lifestyle or infectious factors specific to ARHGAP29 were found. Infectious agents are not applicable.

## 6. Mechanism and pathophysiology

**Causal chain**
1. A heterozygous ARHGAP29 LoF variant **leads to** reduced ARHGAP29 protein. This is shown in mice: K326X heterozygotes make less than 50% of wild-type protein (Paul 2017, PMID 28817352).
2. Less RhoGAP activity **results in** too much active RhoA–ROCK signaling in the craniofacial epithelium. This is partly demonstrated: RHOA and ROCK1 go up in Arhgap29⁻/⁻ palates (Chi 2024, PMID 40230422). In humans it is inferred.
3. Too much Rho/ROCK signaling **leads to** changes in the actomyosin cytoskeleton and cell contractility, including higher phospho-myosin regulatory light chain and α-SMA. It also changes epithelial cell shape: larger area, lower circularity, and a thicker, disorganized palatal epithelium. This was shown in ectodermal conditional knockout mice, with no change in proliferation or cell death (Adelizzi 2025/2026, PMID 40161602 / 42272439).
4. **Branch A, periderm:** Abnormal periderm function (ARHGAP29 is found in periderm cells) **leads to** abnormal oral epithelial adhesions. In K326X/+ embryos, 59% had improper epithelial contacts at E13.5 versus 0 of 10 wild-type embryos (Paul 2017).
   **Branch B, palatal shelves:** Changes in epithelial morphology **result in** delayed elevation and fusion of the palatal shelves (Adelizzi).
5. Adhesions and delayed shelf movement **result in** failed or delayed palatal fusion, and cleft palate in conditional or null mice. Cleft palate penetrance is 28.6% in Chi 2024 and 31.25% in Zhang 2025 (PMID 40429791).
6. In humans, **inferred:** the same process happening during lip and palate formation leads to CL/P or CPO, with incomplete penetrance.

**Upstream regulation by IRF6.**
- ARHGAP29 sits downstream of IRF6. Arhgap29 protein was 2.8-fold lower in the skin of Irf6-deficient embryos (Leslie 2012).
- Biggs et al. 2014 (PMID 24777480): *"The expression of Arhgap29, a Rho GTPase-activating protein, was reduced in Irf6-deficient keratinocytes."* Migration defects in those keratinocytes were rescued by the ROCK inhibitor Y27632.
- Chi 2024 also saw IRF6 reduced in Arhgap29-null palates. This points to a feedback loop rather than a simple linear pathway.

**Molecular profiling (mouse RNA-seq)**
- Chi 2024, E14.5 palate: 33 genes changed, enriched for the Wnt and NF-κB pathways (TRAF6 and p-IκBα up).
- Zhang 2025: 531 differentially expressed genes in the E17.5 mandible and 310 in the E13.5 digits, involving calcium and MAPK signaling. Col10a1 was reduced.
- Human omics and single-cell data: none found.
- Not applicable: metabolic changes, immune involvement, tissue damage mechanisms.

**Suggested ontology terms**
- **GO:** GO:0005096 (GTPase activator activity); GO:0035024 (negative regulation of Rho protein signal transduction); GO:0032956 (regulation of actin cytoskeleton organization); GO:0062009 (secondary palate development); GO:1903929 (primary palate development)
- **CL:** CL:0000078 (peridermal cell); CL:0000312 (keratinocyte); CL:0000066 (epithelial cell)

## 7. Anatomical structures affected

- **Organ level:**
  - UBERON:0001834 (upper lip)
  - UBERON:0001716 (secondary palate)
  - UBERON:0005619 (secondary palatal shelf)
  - UBERON:0001734 (palatine uvula), a possible site
  - Body system: craniofacial.
- **Tissue level:**
  - UBERON:0005658 (secondary palatal shelf epithelium)
  - UBERON:0003055 (periderm)
- **Subcellular level:** GO:0005737 (cytoplasm) and GO:0005911 (cell-cell junction) are suggested as likely sites of the actin and junction machinery. This is inferred; localization was not characterized in patients.
- **Laterality:** Unilateral (often left) and bilateral clefts are both reported (Ranji 2024).
- **Other organs in mice:** Complete null mice also show limb, tooth, eye, heart and skeletal defects (Chi 2024; Zhang 2025). These have **not** been reported in human carriers, which fits the disease being non-syndromic.

## 8. Temporal development

- The cleft is congenital, arising in the embryo during lip fusion and palatal shelf elevation and fusion. In mice the critical window is roughly E13.5–E14.5 (Paul 2017; Adelizzi).
- The malformation is stable and lifelong, with no progression or remission. The critical period for intervention is embryonic.

## 9. Inheritance and population

- **Inheritance:** HP:0000006 (Autosomal dominant inheritance) with HP:0003829 (Typified by incomplete penetrance).
- **Penetrance estimates:**
  - 59% (Savastano 2017)
  - 89% (8/9 carriers; Ranji 2024)
  - Per variant: Ala872Val 80% and Ser552Pro 87%. Ranji 2024's Table 1 cites a previously reported range of 59–100%.
- **Expressivity:** Highly variable, from microform CL to bilateral CLP, and CPO.
- **Share of cases explained:**
  - About 4% of familial NsOFC (4/97; Ranji 2024).
  - 1 of 10 families solved by exome sequencing among 51 Chinese CL/P patients (Tang 2020).
- **Populations:** Cases have been reported in Filipino, US, Brazilian, Belgian/European, Chinese and Indian people.
- **Not reported:** founder effects, anticipation, germline mosaicism, a role for consanguinity.
- **Not retrieved:** prevalence and sex ratio specific to this gene.

## 10. Diagnostics

- **Diagnosis** is clinical: physical examination of the lip and palate, with prenatal ultrasound for cleft lip. The method is stated generally; no sources were retrieved.
- **Genetic testing:**
  - Exome sequencing found every recent case (Liu 2017; Tang 2020; Ranji 2024).
  - Gene panels for NsOFC should include ARHGAP29. Savastano 2017 suggests *"genetic testing for this gene might be taken into consideration in genetic counseling of familial cases."*
  - Chromosomal microarray, karyotyping, FISH, mtDNA testing and repeat-expansion testing have no specific role.
- **Variant interpretation:** Use segregation testing carefully, because unaffected carriers are expected. Treat missense variants with caution, since Savastano found no missense burden signal.
- **Differential diagnosis:**
  - IRF6-related van der Woude syndrome (lip pits) and other syndromic clefts.
  - EEC-like features (ectrodactyly, ectodermal dysplasia) seen in null mice (Chi 2024). Human TP63-related EEC syndrome is a relevant differential; it was not retrieved here.
  - Other monogenic NsOFC genes.
- **Screening:** No newborn screening. Cascade testing of relatives is possible.

## 11. Outcome and prognosis

I found no ARHGAP29-specific data on survival, morbidity or quality of life. Carriers are reported without other anomalies, so prognosis is presumably that of the isolated cleft type and its repair (inferred). Complete null mice mostly die before postnatal day 7 (Chi 2024), and homozygous K326X is embryonically lethal (Paul 2017). No human homozygotes have been reported.

## 12. Treatment

- There is no gene-specific therapy, pharmacotherapy, pharmacogenomics, or gene-, cell- or RNA-based therapy.
- Care follows standard multidisciplinary cleft management: lip and palate repair, speech, feeding, hearing, orthodontic and dental care. I did not retrieve sources on this, so specific timing and outcome claims are omitted.
- No clinical trials were found for this gene.
- NCIT terms were not looked up and are omitted.

## 13. Prevention

- Primary prevention specific to this gene is not established.
- **Genetic counseling:** Each child of a carrier has a 50% chance of inheriting the variant. Because penetrance is incomplete (59–89%), the risk of a cleft per child is lower than 50%. This is inferred from the penetrance data, which also means an unaffected parent may be a carrier.
- Prenatal or preimplantation testing is technically possible once the familial variant is known.

## 14. Other species and natural disease

- No naturally occurring animal disease was identified. No OMIA search was completed.
- Orthologs are used experimentally in NCBITaxon:10090 (Mus musculus) and NCBITaxon:7955 (Danio rerio).

## 15. Model organisms

| Model | Allele / design | Phenotype | Reference |
|---|---|---|---|
| Mouse, knock-in | Arhgap29^K326X (human p.Lys326*) | Heterozygotes: less than 50% protein; oral adhesions in 75% at E13.5 and 52% at E14.5; palatal shelf elevation delayed (72% vs 100% elevated at E14.5); no clefts at birth. Homozygotes lethal before E8.5. | Paul 2017, PMID 28817352 |
| Mouse, null | Arhgap29^em1J | Heterozygotes show a milder adhesion phenotype | Paul 2017 |
| Mouse, CRISPR knockout | Arhgap29⁻/⁻ | Cleft palate 28.6% (4/14); EEC-like features (ectrodactyly, microphthalmia, enamel defects, VSD); IRF6 down; RHOA and ROCK1 up | Chi 2024, PMID 40230422 |
| Mouse, knockout | Arhgap29⁻/⁻ | Cleft palate 31.25%; Meckel's cartilage fusion delayed; ectrodactyly 96.7% | Zhang 2025, PMID 40429791 |
| Mouse, conditional knockout | Early ectodermal deletion (later K14-Cre and K6-Cre deletions had no cleft) | Palatal fusion delayed at E14.5; partially penetrant cleft palate at E18.5; contractility markers increased | Adelizzi 2025/2026, PMID 40161602 / 42272439 |
| Zebrafish | Embryo functional rescue assay | p.Ser552Pro protein lacks wild-type activity | Liu 2017 |
| Cells | Irf6-deficient mouse keratinocytes | Arhgap29 reduced; migration defects rescued by ROCK inhibition | Biggs 2014, PMID 24777480 |

**What the models capture and miss:**
- Heterozygous mice reproduce the subclinical susceptibility (adhesions, delay) but not overt clefts. This matches incomplete penetrance, but it means cleft lip itself has not been modeled.
- Complete null mice have syndromic features that human heterozygotes do not show.

---

## Sources
- [Leslie et al. 2012, PMC3501616](https://pmc.ncbi.nlm.nih.gov/articles/PMC3501616/) (PMID 23008150)
- [Liu et al. 2017, PMC5388577](https://pmc.ncbi.nlm.nih.gov/articles/PMC5388577/) (PMID 28029220)
- [Paul et al. 2017, PMC5613885](https://pmc.ncbi.nlm.nih.gov/articles/PMC5613885/) (PMID 28817352)
- [Ranji et al. 2024, PMC11711499](https://pmc.ncbi.nlm.nih.gov/articles/PMC11711499/) (PMID 39506048)
- [Chi et al. 2024, PMC11995055](https://pmc.ncbi.nlm.nih.gov/articles/PMC11995055/) (PMID 40230422)
- [Letra et al. 2014, PMC4623315](https://pmc.ncbi.nlm.nih.gov/articles/PMC4623315/) (PMID 25163644)
- [Tang et al. 2020, PMC7603555](https://pmc.ncbi.nlm.nih.gov/articles/PMC7603555/) (PMID 33150183)
- [Biggs et al. 2014, PMC4075356](https://pmc.ncbi.nlm.nih.gov/articles/PMC4075356/) (PMID 24777480)
- [Zhang et al. 2025, PMC12111240](https://pmc.ncbi.nlm.nih.gov/articles/PMC12111240/) (PMID 40429791)
- [Savastano et al. 2017, UCL Discovery](https://discovery.ucl.ac.uk/id/eprint/1502133/) (DOI 10.1111/cge.12823)
- [Adelizzi et al. bioRxiv 2025](https://www.biorxiv.org/content/10.1101/2025.03.11.642653.full.pdf) and [U Iowa record, Development 2026](https://iro.uiowa.edu/esploro/outputs/journalArticle/The-ectodermal-loss-of-ARHGAP29-alters/9985173064602771)
- [Beaty et al. 2010, PubMed 20436469](https://pubmed.ncbi.nlm.nih.gov/20436469/)
- EBI OLS4 (MONDO, HP, GO, UBERON, CL, NCBITaxon) and HGNC REST (ARHGAP29)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 24 |
| Resolved | 24 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| References weighed for topical relevance | 24 |
| On topic | 22 |
| Off topic | 0 |

All extracted references resolved successfully.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 36 |
| Resolved | 35 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Terms whose name was checked | 26 |
| Terms named correctly | 26 |
| Terms named as a **different** term | 0 |

35 of 36 terms resolved to a current term; the rest could not be looked up either way.