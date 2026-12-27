---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-16T17:58:19.394579'
end_time: '2026-12-16T18:05:16.044440'
duration_seconds: 416.65
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Immunodeficiency 113 With Autoimmunity And Autoinflammation
  mondo_id: MONDO:0957920
  category: Mendelian
  causal_genes: ARPC5
  omim_id: OMIM:620565
  synonyms: IMD113; ARPC5 deficiency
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
  web_search_requests: 5
  num_turns: 17
  total_cost_usd: 1.0604430249999997
  session_id: 15868f80-cfd2-4af7-ab6c-983ad5b6a8a5
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 128
  retrieval_calls: 126
  assistant_text_blocks: 2
citation_count: 10
reference_validation:
  total_references: 9
  verified: 9
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 4
  quotes_valid: 4
  relevance_assessed: 9
  on_topic: 9
  validator_version: 0.8.0
term_validation:
  total_terms: 91
  verified: 86
  not_found: 0
  obsolete: 0
  unverifiable: 3
  confabulation_rate: 0.0
  labels_checked: 69
  labels_matching: 69
  not_configured: 2
  not_configured_terms:
  - DOID:0051056
  - OMIM:620565
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Immunodeficiency 113 With Autoimmunity And Autoinflammation
- **MONDO ID:** MONDO:0957920 (if available)
- **Causal gene(s):** ARPC5
- **OMIM:** OMIM:620565
- **Synonyms:** IMD113; ARPC5 deficiency
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Immunodeficiency 113 With Autoimmunity And Autoinflammation** covering all of the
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

I've confirmed the disease identity and the Sindram 2023 paper. Next I'm pulling details from the main Nunes-Santos 2023 Nature Communications paper and looking for later case reports.

# Immunodeficiency 113 with autoimmunity and autoinflammation (IMD113; ARPC5 deficiency): research report

**How I scoped this.** This report covers the disease with MONDO:0957920 (immunodeficiency 113 with autoimmunity and autoinflammation) / OMIM 620565. It is caused by biallelic loss-of-function variants in **ARPC5**, HGNC:708 (ARPC5). ARPC5 encodes the p16-ARC subunit of the Arp2/3 actin-nucleating complex. It is a different gene from the other Arp2/3 immunodeficiency gene, ARPC1B (HGNC:704). The evidence comes from three human families with five affected children, three of them genotyped. That makes every frequency, prognosis and treatment statement below provisional.

**Sources I could not reach.**
- OMIM: the page returned HTTP 403, so OMIM-derived content comes through NCBI MedGen.
- Orphanet, ICD and MeSH: no disease-specific entries were found.
- The Nature.com page was behind a login, so the Nunes-Santos paper was read in PubMed Central.

---

## 1. Disease information

**Overview.** NCBI MedGen (C5882711), which reproduces the OMIM-derived definition, describes IMD113 as follows ([MedGen](https://www.ncbi.nlm.nih.gov/medgen/C5882711)):
- An autosomal recessive complex immune disorder that starts in infancy.
- It causes recurrent infections, usually together with autoimmunity and autoinflammation. Examples are hemolytic anemia, thrombocytopenia, hepatosplenomegaly, leukocytosis or neutrophilia, and raised acute-phase reactants.
- Less consistent features are celiac disease or enteropathy, ileus, nephropathy, eczema and dermatomyositis, plus facial dysmorphism, scoliosis and poor wound healing.
- The disorder is attributed to "dysregulation of the actin cytoskeleton in certain cell lineages."

**Key publications**
- **Nunes-Santos CJ et al.** "Inherited ARPC5 mutations cause an actinopathy impairing cell motility and disrupting cytokine signaling." *Nat Commun* 2023;14:3708. PMID 37349293; DOI 10.1038/s41467-023-39272-0 ([PMC10287756](https://pmc.ncbi.nlm.nih.gov/articles/PMC10287756/)). This is the founding report and the basis of the OMIM entry. Abstract: "two unrelated patients presenting with recurrent and severe infections, early-onset autoimmunity, inflammation, and dysmorphisms."
- **Sindram E et al.** "ARPC5 deficiency leads to severe early-onset systemic inflammation and mortality." *Dis Model Mech* 2023;16(7):dmm050145. PMID 37382373; DOI 10.1242/dmm.050145 ([PMC10387347](https://pmc.ncbi.nlm.nih.gov/articles/PMC10387347/)).
- **Vasconcellos LRC, Huang SCM et al.** "Branched actin networks mediate macrophage-dependent host-microbiota homeostasis." *Science* 2025;390(6774):728–734. PMID 41231985; DOI 10.1126/science.adr9571 ([PMC7618398](https://pmc.ncbi.nlm.nih.gov/articles/PMC7618398/)). This is a mouse study.

**Identifiers**
- MONDO:0957920 (immunodeficiency 113 with autoimmunity and autoinflammation). The label was confirmed through EBI OLS.
- OMIM 620565.
- MedGen C5882711 (UID 1851770).
- Disease Ontology DOID:0051056 ([DO](https://disease-ontology.org/term/DOID:0051056)).
- LOVD disease #07160 ([LOVD](https://databases.lovd.nl/shared/diseases/07160)).
- Orphanet, ICD-10, ICD-11 and MeSH: I found no specific code. The condition would fall under the generic categories for combined or other immunodeficiencies.

**Synonyms**
- IMD113.
- ARPC5 deficiency.
- "Immunodeficiency 133 with autoimmunity and autoinflammation." MedGen and some gene resources list this, apparently as a numbering error ([MedGen](https://www.ncbi.nlm.nih.gov/medgen/C5882711); [PanelApp Australia](https://panelapp-aus.org/panels/137/gene/ARPC5/)).
- "ARPC5 actinopathy," used descriptively by Nunes-Santos et al.

**Data provenance.** All data are individual-patient case descriptions from three families. There are no registry or EHR cohort data.

---

## 2. Etiology

- **Cause.** The disease is monogenic. It results from germline biallelic (homozygous) null variants in ARPC5 at chromosome 1q25.3 (NCBI Gene 10092) ([MedGen](https://www.ncbi.nlm.nih.gov/medgen/C5882711)).
- **Genetic risk factors.**
  - All reported families were consanguineous: one of Lebanese descent and two Iranian (PMID 37349293; PMID 37382373).
  - Heterozygous parents and carrier siblings were asymptomatic. Nunes-Santos et al. took this as evidence of autosomal recessive inheritance without haploinsufficiency (PMID 37349293).
  - Heterozygous Arpc5+/− mice were normal (PMID 37382373).
- **Modifier or co-occurring variants.** Patient P2 also carried a homozygous BRINP2 p.R62W variant. The authors suggested it might contribute to her neurological phenotype (PMID 37349293). No other modifier genes are known.
- **Environmental factors.** No environmental cause is known.
  - Indirect evidence comes from mice. Disease in hematopoietic Arpc5-knockout mice depends on the microbiota: an antibiotic cocktail from 4 weeks of age prevented the enteritis and the systemic inflammation (PMID 41231985).
  - Microbial exposure is therefore a plausible trigger of the inflammatory component. This is inferred from the mouse model and has not been shown in humans.
- **Protective factors and gene–environment interactions.** None are documented in humans. The antibiotic-dependent rescue in mice is the only gene–environment interaction described.

---

## 3. Phenotypes

The denominator is the three genotyped patients: P1 and P2 (PMID 37349293) and VI.5 (PMID 37382373). Two presumed-affected, ungenotyped siblings are noted separately: P2's older sister, and VI.4 in the Sindram family.

| Phenotype (type) | HPO term | Patients (n/3 genotyped; plus siblings) | Onset / course | Source |
|---|---|---|---|---|
| Recurrent or severe bacterial infections (sign) | HP:0002718 (Recurrent bacterial infections) | 3/3, plus both siblings | Neonatal or infancy; persistent | 37349293, 37382373 |
| *S. aureus* infections | HP:0002726 (Recurrent Staphylococcus aureus infection) | P1; P2's sister | Infancy | 37349293 |
| Fungal infections: *Candida*, *Aspergillus fumigatus* pneumonia | HP:0002841 (Recurrent fungal infections) | 1/3 (P1) | Childhood | 37349293 |
| Viral infections | HP:0004429 (Recurrent viral infections) | 1/3 (P1) | — | 37349293 |
| Sepsis, as the cause of death | HP:0100806 (Sepsis) | VI.5 and VI.4 (3 months) | Fatal | 37382373 |
| Neonatal omphalitis | HP:0032435 (Neonatal omphalitis) | 1/3 (P2) | Neonatal | 37349293 |
| Thrombocytopenia (lab) | HP:0001873 (Thrombocytopenia) | 2/3 (P1, VI.5), plus VI.4; from 1 month in the Sindram siblings | Early infancy | 37349293, 37382373 |
| Autoimmune hemolytic anemia, Coombs-positive; Evans syndrome in P1 (no HPO term for Evans syndrome was found) | HP:0001890 (Autoimmune hemolytic anemia) | 1/3 | Infancy | 37349293 |
| Hepatosplenomegaly | HP:0001433 (Hepatosplenomegaly) | 1/3, plus P2's sister | Infancy | 37349293 |
| Neutrophilia or leukocytosis (lab) | HP:0011897 (Increased total neutrophil count); HP:0001974 (Increased total leukocyte count) | 2/3 (P1, P2) | Persistent | 37349293 |
| Monocytosis (lab) | HP:0012311 (Increased total monocyte count) | P1 (lympho-monocytosis); VI.5 | — | 37349293, 37382373 |
| Persistently raised CRP / acute-phase reactants (lab) | HP:0011227 (Elevated circulating C-reactive protein concentration) | 2/3 | Persistent | 37349293 |
| Raised IgE (lab) | HP:0003212 (Increased circulating IgE concentration) | P2 | — | 37349293 |
| Inverted CD4:CD8 ratio, low Tregs (lab) | HP:0033222 (Inverted CD4:CD8 ratio) | P1 | — | 37349293 |
| GI and pulmonary bleeding; fatal hemoptysis and hematochezia | HP:0002105 (Hemoptysis); HP:0002573 (Hematochezia) | P1; hematochezia also in P2's sister | Infancy; terminal event at 15 y | 37349293 |
| Diarrhea or enteropathy | HP:0002014 (Diarrhea) | VI.5 | Infancy | 37382373 |
| Celiac disease | HP:0002608 (Celiac disease) | P1 | — | 37349293 |
| Recurrent paralytic ileus | HP:0002590 (Paralytic ileus) | P1 | Episodic | 37349293 |
| Oral ulcers | HP:0000155 (Oral ulcer) | VI.5, VI.4 | Infancy | 37382373 |
| Autoimmune hepatitis | HP:5210421 (Autoimmune hepatitis) | P1 | — | 37349293 |
| Minimal change nephropathy | HP:0012579 (Minimal change glomerulonephritis) | P1 | — | 37349293 |
| Hypothyroidism | HP:0000821 (Hypothyroidism) | P1 | — | 37349293 |
| Eczema | HP:0000964 (Eczematoid dermatitis) | P1 | — | 37349293 |
| Dermatomyositis-like focal myositis | HP:0100614 (Myositis) | P1 | — | 37349293 |
| Poor wound healing | HP:0001058 (Poor wound healing) | 2/3 (P1, P2) | — | 37349293 |
| Pneumatoceles; pulmonary alveolar proteinosis (no HPO term confirmed for the latter) | HP:0025419 (Pulmonary pneumatocele) | 2/3 | — | 37349293 |
| Facial dysmorphism | HP:0001999 (Abnormal facial shape) | P1 | Congenital | 37349293 |
| Short stature; fetal growth restriction | HP:0004322 (Short stature); HP:0001511 (Fetal growth restriction) | P1 | Prenatal onset | 37349293 |
| Scoliosis | HP:0002650 (Scoliosis) | 2/3 | — | 37349293 |
| Developmental delay, spasticity, brain atrophy (possibly BRINP2-related) | HP:0001263 (Global developmental delay); HP:0001257 (Spasticity); HP:0002059 (Cerebral atrophy) | P2 | Progressive | 37349293 |
| Congenital heart disease | HP:0001631 (Atrial septal defect); HP:0001642 (Pulmonic stenosis); HP:0001655 (Patent foramen ovale) | ASD and pulmonary stenosis in VI.5; PFO in VI.4 | Congenital | 37382373 |
| Cleft palate, hypoplastic corpus callosum, hydrocephalus, pulmonary hypertension | HP:0000175 (Cleft palate); HP:0002079 (Hypoplasia of the corpus callosum); HP:0000238 (Hydrocephalus); HP:0002092 (Pulmonary arterial hypertension) | VI.4 (ungenotyped sibling) | Congenital / infancy | 37382373 |

**Other P1 findings** (PMID 37349293):
- Multiple autoantibodies.
- IgG, IgA and IgM normal or high.
- Increased age-associated B cells.
- Raised NKT cells; normal NK cells.
- Antibody responses to polysaccharide antigens that were not sustained.
- Bone marrow dysplasia without increased megakaryocytes.

**Other P2 findings:** multifocal aseptic bone lesions (PMID 37349293).

**Quality of life.** No validated quality-of-life (QoL) data exist. Qualitatively, the burden is severe: repeated hospital admissions, multisystem autoimmunity and death in infancy or adolescence. These are the assumed functional impacts.

The HPO annotation list in MedGen matches the features above ([MedGen](https://www.ncbi.nlm.nih.gov/medgen/C5882711)).

---

## 4. Genetic and molecular information

- **Gene.** ARPC5, HGNC:708 (ARPC5): actin-related protein 2/3 complex subunit 5 (p16-ARC). Location 1q25.3; NCBI Gene 10092.
- **Paralog.** ARPC5L, HGNC:23366 (ARPC5L), is 67% identical (PMID 37382373).
- **Pathogenic variants** (all homozygous, germline, predicted null):

| Variant | Type | Family | Population frequency | Source |
|---|---|---|---|---|
| NM_005717 c.23C>A, p.(Ser8*) | Nonsense; CADD 38 | P1, Lebanese descent | Absent from gnomAD v2.1.1 | 37349293 |
| NM_005717 c.11_12insTG, p.(Thr5Alafs*47) | Frameshift; CADD 24.4 | P2, Iranian | Absent from gnomAD v2.1.1 | 37349293 |
| ENST00000359856.11 c.189delT, p.(Ile64Serfs*8), exon 2 | Frameshift | VI.5, Iranian | Absent from gnomAD, TOPMed, All of Us, ESP and 1000 Genomes; not in ClinVar or LOVD at publication | 37382373 |

- **Classification.** ClinVar classifications were not retrieved in this session. Under ACMG criteria these variants would most likely be called pathogenic or likely pathogenic, given their null effect (PVS1), absence from population databases and functional rescue. That is my inference, not a retrieved classification.
- **Functional consequence.** Loss of function.
  - P1 had no detectable ARPC5 protein in PBMCs, T-cell blasts or fibroblasts, even though mRNA was present (PMID 37349293).
  - The c.189delT allele abolished ARPC5 mRNA and protein (PMID 37382373).
  - Re-expressing wild-type ARPC5 rescued the defect. The authors state this "confirmed disease causality for ARPC5 mutations" (PMID 37349293).
- **Gene–disease curation.** PanelApp Australia rates ARPC5 as green (high evidence) for biallelic inheritance ([PanelApp](https://panelapp-aus.org/panels/137/gene/ARPC5/)).
- **Modifiers, epigenetics, chromosomal abnormalities.** Apart from the possible BRINP2 contribution in P2, no data are available. Sindram et al. excluded a 22q11 deletion because of the phenotypic overlap with DiGeorge syndrome (PMID 37382373).
- **Somatic variants.** Not relevant. All variants are germline.

---

## 5. Environmental information

- No toxic, lifestyle or occupational factors are known.
- **Infectious agents** are complications rather than causes:
  - NCBITaxon:1280 (Staphylococcus aureus)
  - NCBITaxon:746128 (Aspergillus fumigatus)
  - NCBITaxon:287 (Pseudomonas aeruginosa)
  - *Candida* spp.

  (PMID 37349293.)
- **Commensal microbiota** trigger ileal inflammation in mice (PMID 41231985). Abstract: "This condition was initiated by microbiota breaching the ileal mucosa and led to systemic inflammation."

---

## 6. Mechanism and pathophysiology

### Causal chain

1. Biallelic null ARPC5 variants **lead to** absent ARPC5 protein (shown in patient cells; PMID 37349293, 37382373).
2. Absent ARPC5 **results in** fewer and abnormal Arp2/3 complexes (shown in human cells; PMID 37349293).
   - ARPC5-containing complexes are absent.
   - ARPC2-containing complexes are reduced and migrate abnormally.
   - ARPC1A and ARPC1B levels fall.
   - Discussion: "Although quantitatively decreased and qualitatively altered, the assembly of Arp2/3 complexes was not completely abrogated."
3. **ARPC5L does not compensate.** ARPC5L was upregulated in the Sindram knockout lines (PMID 37382373), whereas Nunes-Santos found that ARPC5L accumulation was not affected (PMID 37349293). In mice, ARPC5L-containing complexes are dispensable (PMID 41231985).
4. Defective Arp2/3 complexes **lead to** impaired branched actin nucleation, GO:0034314 (Arp2/3 complex-mediated actin nucleation), and impaired GO:0030032 (lamellipodium assembly). The mechanism then branches:
   - **4a. Cell motility.** Lamellipodia are replaced by filopodia, and cell spreading, focal adhesions and stress fibres are reduced. This **results in**:
     - impaired GO:0016477 (cell migration) and wound closure in fibroblasts and HeLa cells
     - neutrophil chemotaxis towards fMLF that was "severely impaired"
     - in Jurkat ARPC5−/− cells, a failure to respond to CXCL12. The two studies disagree here: Nunes-Santos found normal Jurkat migration (PMID 37349293; 37382373).

     Defective migration of neutrophils and fibroblasts **likely contributes to** recurrent bacterial and fungal infections and poor wound healing. This link is inferred by the authors.
   - **4b. Phagocyte function.** This is shown in mice; in humans it is inferred. ARPC5-deficient macrophages show reduced phagocytosis and fail to kill intracellular bacteria. The abstract states: "macrophages lacking ARPC5 struggled to phagocytose and kill intra-cellular bacteria." In mice this **leads to** the microbiota breaching the ileal mucosa, which **results in** enteritis and systemic inflammation with neutrophilia, monocytosis, raised CRP and splenomegaly (PMID 41231985). This plausibly parallels the human enteropathy, hepatosplenomegaly and neutrophilia, but that parallel is inferred.
   - **4c. IL-6 signalling.** Shown in patient cells.
     - Surface IL-6Rα is very low on CD4+ T cells, and gp130 is mildly reduced. Healthy T cells treated with the Arp2/3 inhibitor CHEBI:78843 (CK-666) also lose surface IL-6Rα and shed soluble IL-6Rα (1.4-fold).
     - This **leads to** loss of classical IL-6 signalling: IL-6-induced STAT3 phosphorylation is "nearly absent," while IL-21, OSM and IL-11 responses are preserved.
     - At the same time, raised plasma sIL-6Rα and IL-6/sIL-6Rα complexes **drive** intact trans-signalling (STAT3 responds to hyper-IL-6).
     - This in turn **is proposed to drive** persistent CRP elevation and inflammation (PMID 37349293). Abstract: "Disruption of IL-6 classical but not trans-signaling highlights their differential roles in the disease." GO:0070102 (interleukin-6-mediated signaling pathway).
   - **4d. Platelets and megakaryocytes.** Thrombocytopenia is multifactorial: marrow dysplasia, sequestration from hepatosplenomegaly, and autoimmunity (Evans syndrome). The authors draw an analogy with the platelet defects of ARPC1B deficiency (PMID 37349293).
   - **4e. Adaptive immune dysregulation.** P1 had low Tregs, increased age-associated B cells, multiple autoantibodies and AIHA, which **are associated with** multi-organ autoimmunity. The causal link is not demonstrated. In-depth T-cell testing of TCR signalling, proliferation and cytokine responses "failed to detect deleterious consequences" (PMID 37349293).
   - **4f. Development.** Ubiquitous Arpc5 loss in mice causes developmental defects and embryonic death by E9.5: absent second pharyngeal arch and cardiac outflow tract, and fewer somites (PMID 37382373). The congenital heart, palate and brain anomalies in the Sindram family are plausibly related, but in humans this remains inferred.
5. Together, infection susceptibility, hyperinflammation and autoimmunity **result in** early death from sepsis, bleeding or respiratory disease.

### Ontology terms for this section

- **GO terms:**
  - GO:0005885 (Arp2/3 protein complex)
  - GO:0034314 (Arp2/3 complex-mediated actin nucleation)
  - GO:0030036 (actin cytoskeleton organization)
  - GO:0030032 (lamellipodium assembly)
  - GO:0016477 (cell migration)
  - GO:0030593 (neutrophil chemotaxis)
  - GO:0042060 (wound healing)
  - GO:0048041 (focal adhesion assembly)
  - GO:0031589 (cell-substrate adhesion)
  - GO:0070102 (interleukin-6-mediated signaling pathway)
- **CL terms:**
  - CL:0000775 (neutrophil)
  - CL:0000235 (macrophage)
  - CL:0000057 (fibroblast)
  - CL:0000624 (CD4-positive, alpha-beta T cell)
  - CL:0000815 (regulatory T cell)
  - CL:0000236 (B cell)
  - CL:0000233 (platelet)
  - CL:0000556 (megakaryocyte)
  - CL:0000623 (natural killer cell)

### Omics

No transcriptomic, proteomic, single-cell or CRISPR-screen datasets specific to IMD113 were found. The mouse study reports one microbiome shift before disease onset: more Clostridia and fewer Bacteroidia at 4 weeks (PMID 41231985).

---

## 7. Anatomical structures

- **Primary system:** the immune and haematopoietic system. UBERON:0000178 (blood), UBERON:0002371 (bone marrow), UBERON:0002106 (spleen).
- **Secondary involvement:**
  - UBERON:0002107 (liver): autoimmune hepatitis, hepatomegaly
  - UBERON:0000160 (intestine): enteropathy, celiac disease, ileus, bleeding; the ileum in mice
  - UBERON:0002048 (lung): pneumonias, pneumatoceles, alveolar proteinosis, haemoptysis
  - UBERON:0002113 (kidney): minimal change disease
  - UBERON:0002097 (skin of body): eczema, poor wound healing
  - skeletal muscle: myositis
  - UBERON:0001130 (vertebral column): scoliosis
  - UBERON:0000955 (brain): atrophy, hypoplastic corpus callosum
  - UBERON:0007118 (umbilicus): omphalitis
  - the heart
- **Subcellular:** the cortical actin cytoskeleton, lamellipodia and focal adhesions, GO:0005885 (Arp2/3 protein complex); and the plasma membrane receptor IL-6Rα.
- **Lateralisation:** not applicable (systemic disease).

---

## 8. Temporal development

- **Onset:** neonatal to early infancy, as omphalitis, invasive infection, or thrombocytopenia from 1 month. P1 also had prenatal growth restriction (PMID 37349293, 37382373).
- **Course:** chronic, progressive and lifelong, with episodic infections and flares such as ileus.
- **Remission:** P1's response to steroids, rituximab and high-dose IVIG was "partial and unsustained" (PMID 37349293). No spontaneous remission has been reported.
- **Critical window:** the first months of life. Four of five affected children died at 3–6 months or by 1 year.
- **Disease staging:** none exists.

---

## 9. Inheritance and population

- **Inheritance:** autosomal recessive, HP:0000007 (Autosomal recessive inheritance).
- **Penetrance:** complete so far, in a very small sample. Heterozygotes are unaffected (PMID 37349293).
- **Expressivity:** variable. Survival ranged from 3 months to 15 years, and neurological and congenital features differed between families.
- **Prevalence:** unknown. Only three families (five children) have been reported. Orphanet gives no prevalence figure.
- **Consanguinity:** present in all three families.
- **Ancestry:** Middle Eastern (Lebanese and Iranian), with different private variants in each family. No founder effect is described.
- **Sex:** all three genotyped patients were female, and the ungenotyped siblings were one male and one female. This is too few patients to infer a sex ratio.
- **Carrier frequency:** unknown. All three variants are absent from gnomAD.
- **Germline mosaicism and anticipation:** not reported.

---

## 10. Diagnostics

**Laboratory findings that should raise suspicion** (PMID 37349293, 37382373):
- Full blood count: thrombocytopenia, neutrophilia, monocytosis, anaemia.
- Persistently high CRP.
- Coombs-positive haemolysis.
- Immunoglobulins normal or high, sometimes with raised IgE.
- Lymphocyte subsets: inverted CD4:CD8 ratio, low Tregs.
- Autoantibodies.
- Bone marrow dysplasia.

**Research or functional assays** (not clinically validated):
- ARPC5 western blot.
- Blue-native gels of Arp2/3 complexes.
- Fibroblast or neutrophil spreading and migration.
- Surface IL-6Rα on CD4+ T cells, and IL-6-induced pSTAT3.
- Plasma sIL-6Rα.

**Genetic testing**
- Exome or genome sequencing (NCIT:C101295, Whole Exome Sequencing) identified all three cases.
- ARPC5 is on inborn-errors-of-immunity panels such as the PanelApp Australia panel.
- CMA (chromosomal microarray) or FISH can exclude a 22q11 deletion in syndromic cases.

**Differential diagnosis**
- ARPC1B deficiency. Similar features (thrombocytopenia, eczema, inflammation), but ARPC5 expression is normal in ARPC1B patients and fibroblast migration is unaffected (PMID 37349293).
- Wiskott–Aldrich syndrome, DOCK8 deficiency, STAT3-related and IL6R/IL6ST defects, and other actinopathies.
- DiGeorge syndrome in syndromic infants (PMID 37382373).
- Very-early-onset IBD.

**Clinical criteria:** none are standardised.

**Screening:** no newborn screening exists. Prenatal or cascade carrier testing is feasible: sibling VI.6 was tested prenatally and found to be heterozygous (PMID 37382373).

---

## 11. Outcome and prognosis

All five known affected children have died:

| Patient | Age at death | Cause |
|---|---|---|
| P1 | 15 years | Sudden haemoptysis and haematochezia |
| P2 | 1 year | Neurological and respiratory progression |
| P2's sister | 6 months | Perineal necrotic infection |
| VI.4 and VI.5 | 3 months each | Sepsis |

(PMID 37349293, 37382373.) The Science paper summarises the human condition as "inflammation and immunodeficiency after birth, leading to early mortality" (PMID 41231985).

- **Prognostic factors and biomarkers:** none have been established. Survival rates and QoL measures are not available.

---

## 12. Treatment

**Treatments reported in patients** (P1, PMID 37349293). Results were "partial and unsustained":
- NCIT:C2322 (Corticosteroid)
- NCIT:C1702 (Rituximab)
- NCIT:C121331 (Intravenous Immunoglobulin Therapy), high dose

Antimicrobial treatment of infections is implied in the reports.

**Tested only in vitro or in mice**
- NCIT:C84217 (Tocilizumab) and sgp130Fc blocked hyper-IL-6 (trans-signalling) responses in P1's cells, in a single experiment. Nunes-Santos et al. propose that IL-6 trans-signalling may be a therapeutic target (PMID 37349293). Unlike sgp130Fc, which blocks only trans-signalling, tocilizumab blocks both classical and trans-signalling. No patient has been treated with either.
- NCIT:C15431 (Hematopoietic Cell Transplantation), modelled in mice:
  - Wild-type innate cells or mononuclear phagocytes transferred into busulfan-conditioned young knockout mice prevented the pathology.
  - Knockout bone marrow transferred the disease into wild-type hosts.
  - The authors suggest bone marrow transplantation could reverse the human immunodeficiency. This has not been tested in patients (PMID 41231985).
  - The non-haematopoietic features (development, fibroblast wound healing) would presumably not be corrected by HSCT. This is inferred.
- Antibiotics prevented disease in mice (PMID 41231985).

**Not available:** gene therapy, RNA therapies, clinical trials (I found no NCT entries) and pharmacogenomic data.

**Supportive care**, by analogy with other inborn errors of immunity rather than from disease-specific data:
- antimicrobial prophylaxis
- IVIG
- management of cytopenias and autoimmunity
- wound care
- nutritional support

---

## 13. Prevention

- **Primary prevention:** genetic counselling for consanguineous families with a 25% recurrence risk; carrier testing; prenatal or preimplantation diagnosis once the familial variant is known. Prenatal testing has been done in practice (PMID 37382373).
- **Tertiary prevention:** infection prophylaxis is inferred from mouse antibiotic rescue and general immunodeficiency practice; there is no human evidence. Early referral for consideration of HSCT is also inferred.
- **Vaccination:** no disease-specific data. Live vaccines would generally be avoided in suspected combined immunodeficiency, but this is not retrieved disease-specific guidance.

---

## 14. Other species and natural disease

- **Naturally occurring disease:** none found in animals, and there is no OMIA entry.
- **Orthologues** are conserved in vertebrates:
  - mouse *Arpc5*, NCBITaxon:10090 (Mus musculus)
  - zebrafish, NCBITaxon:7955 (Danio rerio); the zebrafish gene ID was not retrieved.
- **Zoonotic potential:** not applicable.

---

## 15. Model organisms

| Model | Phenotype | Recapitulation | Source |
|---|---|---|---|
| *Arpc5*−/− mouse, ubiquitous (exon 2 floxed × Pgk1-cre) | No live homozygotes. Growth arrest and death by E9.5; absent second pharyngeal arch and outflow tract; 14–15 somite pairs vs 19–20 in controls. Heterozygotes normal. | Developmental role only; too lethal to model the immune disease | PMID 37382373 |
| *Arpc5* fl/fl Vav1-iCre mouse, haematopoietic deletion | Ileal enteritis after weaning (inflammation absent at 4 weeks, present at 8–15 weeks). Raised CRP, neutrophilia, monocytosis, low CD4 T cells, splenomegaly, myeloid-biased haematopoiesis, poor weight gain, bacteria in the spleen. Prevented by antibiotics and by wild-type innate-cell transfer. When combined with Rag-deficiency (C5ΔVav/RagKO), all mice reached a humane endpoint at about 6 weeks. | Good for the inflammatory and haematological features; congenital features not modelled | PMID 41231985 |
| *Arpc5l* fl/fl Vav1-iCre mouse | No pathology | Shows ARPC5L is dispensable | PMID 41231985 |
| CRISPR ARPC5−/− HeLa, Jurkat, THP-1 (c.191delT) and MDA-MB-231 cells | Reduced spreading, migration and actin polymerisation; ARPC5L upregulated | Cellular defect | PMID 37382373 |
| P1 primary fibroblasts, neutrophils and T cells, with ARPC5 rescue | Lamellipodia lost; IL-6R signalling defect; rescue restores function | Patient-derived | PMID 37349293 |

- **Limitations:** the mouse enteritis is confined to the ileum, while patients have broader autoimmunity. The models do not capture the patients' T-cell autoimmunity. No iPSC or zebrafish models were found.
- **Model resources:** MGI lists OMIM:620565 ([MGI](https://www.informatics.jax.org/disease/OMIM:620565)).

---

## Key abstract quotes

- PMID 37349293: "This defect compromises multiple cell lineages and functions, and when protein expression is reestablished in-vitro, the Arp2/3 complex conformation and functions are rescued."
- PMID 37382373: "Through whole-exome sequencing, we identified a biallelic ARPC5 frameshift variant in a female child who presented with recurrent infections, multiple congenital anomalies, diarrhea, and thrombocytopenia, and suffered early demise from sepsis."
- PMID 41231985: "loss of ARPC5, but not the ARPC5L isoform, in the mouse hematopoietic system caused early-onset intestinal inflammation after weaning."

## Gaps

- No ClinVar records were retrieved.
- No Orphanet or ICD codes were found.
- No natural-history, QoL, trial or HSCT outcome data exist for patients.
- I found no human case reports published after 2023, although the searches did not cover 2026 comprehensively.

**Sources:**
- [Nunes-Santos et al., Nat Commun 2023 (PMC10287756)](https://pmc.ncbi.nlm.nih.gov/articles/PMC10287756/)
- [Sindram et al., Dis Model Mech 2023 (PMC10387347)](https://pmc.ncbi.nlm.nih.gov/articles/PMC10387347/)
- [Vasconcellos, Huang et al., Science 2025 (PMC7618398)](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC7618398/)
- [MedGen C5882711](https://www.ncbi.nlm.nih.gov/medgen/C5882711)
- [PanelApp Australia ARPC5](https://panelapp-aus.org/panels/137/gene/ARPC5/)
- [Disease Ontology DOID:0051056](https://disease-ontology.org/term/DOID:0051056)
- [LOVD disease 07160](https://databases.lovd.nl/shared/diseases/07160)
- [MGI OMIM:620565](https://www.informatics.jax.org/disease/OMIM:620565)
- [Crick publication page](https://www.crick.ac.uk/research/publications/branched-actin-networks-mediate-macrophage-dependent-host-microbiota-homeostasis)
- EBI OLS4, used for ontology term lookups

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 9 |
| Resolved | 9 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 4 |
| Quoted claims found in source | 4 |
| Quoted claims **not** found in source | 0 |
| References weighed for topical relevance | 9 |
| On topic | 9 |
| Off topic | 0 |

All extracted references resolved successfully.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 91 |
| Resolved | 86 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 3 |
| Not in the configured ontologies | 2 |
| Terms whose name was checked | 69 |
| Terms named correctly | 69 |
| Terms named as a **different** term | 0 |

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `DOID:0051056` (5 mentions)
- `OMIM:620565` (5 mentions)

86 of 91 terms resolved to a current term; the rest could not be looked up either way.