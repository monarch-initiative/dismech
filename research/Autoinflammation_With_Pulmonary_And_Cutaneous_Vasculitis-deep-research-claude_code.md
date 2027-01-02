---
provider: claude_code
model: claude-haiku-5-5, claude-opus-4-8
cached: false
start_time: '2026-12-30T19:49:00.196785'
end_time: '2026-12-30T19:56:46.014491'
duration_seconds: 465.82
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Autoinflammation With Pulmonary and Cutaneous Vasculitis
  mondo_id: MONDO:0957204
  category: Mendelian
  causal_genes: HCK
  omim_id: OMIM:620296
  synonyms: not recorded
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
  - claude-opus-4-8
  web_search_requests: 2
  num_turns: 19
  total_cost_usd: 1.39850557
  session_id: 60e4ec04-dd0c-4c3c-93f5-fd0000178422
  stop_reason: end_turn
  permission_denials: 3
  denied_tools:
  - Bash
  - Read
  tool_calls: 79
  retrieval_calls: 76
  assistant_text_blocks: 7
citation_count: 7
reference_validation:
  total_references: 7
  verified: 7
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 2
  quotes_valid: 1
  quotes_unsupported: 1
  unsupported_quote_references:
  - PMID:41382121
  relevance_assessed: 7
  on_topic: 3
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 40
  verified: 36
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 36
  labels_matching: 36
  not_configured: 3
  not_configured_terms:
  - MEDGEN:1841007
  - OMIM:620296
  - UMLS:C5830371
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Autoinflammation With Pulmonary and Cutaneous Vasculitis
- **MONDO ID:** MONDO:0957204 (if available)
- **Causal gene(s):** HCK
- **OMIM:** OMIM:620296
- **Synonyms:** not recorded
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Autoinflammation With Pulmonary and Cutaneous Vasculitis** covering all of the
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

I'll research this disease now. Let me start by retrieving sources from the key databases.

Let me retrieve the primary sources in detail.

Several sites hit bot-checks. Let me check the proxy README and try NCBI E-utilities directly.

Good progress. Let me retrieve structured data from APIs (HPO, MONDO, gene, Europe PMC for verbatim abstract).

EBI hosts work. Let me retrieve UniProt protein data and ontology term IDs for the key phenotypes/cell types/anatomy via EBI's OLS and Proteins APIs.

Let me fill a few remaining gaps (general term IDs and the mouse ortholog).

I now have a solid retrieved evidence base. I'll note upfront that abstract text was accessible only via metadata APIs (full-text publisher pages were blocked), so I paraphrase with citations and quote only what I retrieved verbatim. Writing the report now.

---

# Research Report: Autoinflammation With Pulmonary and Cutaneous Vasculitis (AIPCV)

**Causal gene: *HCK* (HCK proto-oncogene, Src family tyrosine kinase; HGNC:4840).** This report concerns the autosomal dominant autoinflammatory disease `MONDO:0957204 (autoinflammation with pulmonary and cutaneous vasculitis)` / OMIM 620296, caused by germline gain-of-function variants in *HCK*. Note that the parent name "HCK PROTOONCOGENE" in OMIM 142370 refers to the **gene**; the disease phenotype entry is OMIM 620296. The *HCK* assignment and identifiers below were confirmed against MedGen (C5830371), OLS4/MONDO, and UniProt (P08631), all retrieved this session.

**Scope and evidence caveat.** This is an ultra-rare, very recently delineated Mendelian disorder. The entire published evidence base is a handful of patients: the index report of one patient by Kanderova et al. 2022 (PMID 34536415), a 2025 pediatric case by Berdeli et al. (PMID 41382121), and references in a 2024 pediatric-dermatology abstract and a 2025 preprint to a small number of additional families. Essentially all quantitative claims (frequencies, prognosis, treatment response) rest on single cases and must be read as provisional. Where I could not retrieve a source for a requested item, I say so rather than fill it from memory.

**Retrieval limitations this session.** OMIM.org, PubMed/PMC HTML, MalaCards, mygene.info, UniProt REST, JAX HPO and Monarch APIs were blocked by the proxy or by bot-challenges. I obtained data instead from: NCBI E-utilities (bibliographic records), MedGen, EBI OLS4 (MONDO + ontology IDs), EBI Proteins API (UniProt P08631), and Europe PMC (bibliographic + partial abstract). Publisher full texts of the two key papers could not be read, so mechanistic detail is drawn from their abstracts/records and from the OMIM/MedGen summaries of them.

---

## 1. Disease Information

**Overview.** Autoinflammation with pulmonary and cutaneous vasculitis (AIPCV; also abbreviated APCV in some sources) is a monogenic disorder of innate-immune dysregulation. Per the OMIM summary quoted on MedGen: *"Autoinflammation with pulmonary and cutaneous vasculitis (AIPCV) is a disorder of immune dysregulation manifest as skin lesions (petechiae and purpura) appearing soon after birth followed by progressive pulmonary involvement causing restrictive lung disease and respiratory insufficiency. Other features may include hepatosplenomegaly and anemia (Kanderova et al., 2022)."* (MedGen UID 1841007, quoting OMIM 620296).

**Key identifiers** (all retrieved this session):
- **OMIM:** 620296 (phenotype); 142370 (*HCK* gene)
- **MONDO:** `MONDO:0957204 (autoinflammation with pulmonary and cutaneous vasculitis)` (OLS4)
- **MedGen:** UID 1841007; **UMLS CUI:** C5830371
- **Gene:** *HCK* (NCBI Gene 3055; HGNC:4840)
- **Orphanet / ICD-10 / ICD-11 / MeSH:** Not found in the MONDO or MedGen cross-reference sets retrieved this session (the MONDO record lists only MEDGEN:1841007, OMIM:620296, UMLS:C5830371). These coding systems appear not to have assigned a dedicated code to this very new entity, or it was not retrievable; **not available/confirmed**.

**Synonyms / alternative names:** "AIPCV"; "autoinflammation with pulmonary and cutaneous vasculitis"; the index paper's descriptive term "early-onset pulmonary and cutaneous vasculitis driven by constitutively active SRC-family kinase HCK" (PMID 34536415). The 2024 abstract/preprint context places it within "Src-family kinase-related autoinflammatory diseases." The disease template's stated synonym field ("not recorded") is consistent with MONDO carrying no synonyms (OLS4: synonyms = empty list).

**Information source type:** Aggregated disease-level resources (OMIM, MedGen, MONDO) plus individual-patient clinical/functional reports (Kanderova 2022; Berdeli 2025). Not EHR-derived.

---

## 2. Etiology

**Primary cause — genetic (monogenic, gain-of-function).** The disease is caused by heterozygous activating variants in *HCK* that remove or disrupt the C-terminal autoinhibitory tyrosine (Tyr522), yielding a constitutively active Src-family kinase. Evidence type: human genetics + in-vitro functional studies.

- **Index variant:** de novo heterozygous nonsense **p.Tyr515\*** (Y515X), truncating the protein before the C-terminal regulatory tail (Kanderova et al. 2022, PMID 34536415; OMIM 142370 allelic variant per the web summary). Because the protein kinase domain spans residues 262–515 and the inhibitory Tyr522 lies in the C-terminal tail (UniProt P08631), a stop at 515 deletes Tyr522 — removing autoinhibition.
- **Second reported variant:** novel splice-site **c.1016-5T>C**, absent from genomic databases, in a 6-year-old girl (Berdeli et al. 2025, PMID 41382121).
- **Additional variant referenced in secondary sources:** a missense **p.Tyr522Phe (Y522F)** — mechanistically the canonical constitutively-activating substitution of the inhibitory tyrosine — was described in an infantile-onset vasculitis family in a 2024 pediatric-dermatology poster abstract (per web search of the Wiley abstract); UniProt independently notes that the engineered Y522F mutant "gives a constitutively active kinase." I could not retrieve the primary peer-reviewed description of a germline Y522F patient this session, so treat this as **lower-confidence**.

**Risk factors.**
- *Genetic:* The causal variants are themselves the determinant; at least the index case was **de novo** (not inherited), and the splice variant was **novel/absent from databases**. No susceptibility loci, modifier genes, or GWAS associations exist for this Mendelian condition (none retrievable; **not applicable/not available**).
- *Environmental/demographic:* None established. With de novo dominant variants, advanced paternal age is a general theoretical factor for new mutations but is **not reported** for this disease.

**Protective factors.** None identified (genetic or environmental); **not available** — expected for a dominant gain-of-function disorder.

**Gene–environment interactions.** None reported. Mechanistically, because HCK sits downstream of Fcγ receptors, integrins and cytokine receptors (UniProt P08631), infectious/inflammatory stimuli could plausibly amplify an already hyperactive kinase, but this is **inferred, not demonstrated**. Notably the Berdeli patient was repeatedly misdiagnosed and treated as recurrent respiratory *infection* for years (PMID 41382121), illustrating clinical overlap rather than a proven trigger interaction.

---

## 3. Phenotypes

Phenotype set from MedGen's HPO-derived feature list for OMIM 620296 and the two case reports. **No per-feature frequency data are published** (the cohort is too small); frequencies below are qualitative. HP IDs were looked up in OLS4 this session.

**Cutaneous (near-universal in reported cases):**
- Cutaneous/skin vasculitis — `HP:0200029 (Vasculitis in the skin)` — the most consistent feature across reported probands (web search of PanelApp noted it present in all probands). Onset: **neonatal/soon after birth** (OMIM summary). Clinical sign; progressive/episodic.
- Petechiae — `HP:0000967 (Petechiae)` — neonatal onset.
- Purpura — `HP:0000979 (Purpura)` — neonatal onset.
Evidence: human (OMIM/MedGen; PMID 34536415, 41382121).

**Respiratory (defining, progressive, the main driver of severity):**
- Interstitial pneumonia / interstitial lung disease — closest HPO terms retrieved: `HP:0006530 (Abnormal pulmonary interstitial morphology)` (exact synonym "Interstitial lung disease") and the MedGen-listed "Interstitial pneumonia." Chronic lung inflammation progressing to **pulmonary fibrosis** `HP:0002206 (Pulmonary fibrosis)` (PMID 34536415).
- Restrictive ventilatory defect / restrictive lung disease — `HP:0002091 (Restrictive ventilatory defect)`.
- Respiratory failure / respiratory insufficiency — `HP:0002878 (Respiratory failure)`.
- Recurrent respiratory infections (or recurrent upper-respiratory infection) — `HP:0002205 (Recurrent respiratory infections)` — prominent misleading early feature in the Berdeli case (chronic cough, exertional dyspnea since age ~1.5 yr; PMID 41382121).
Type: clinical signs + functional (PFT) abnormalities. Severity: **severe/progressive**, the principal determinant of outcome. Onset: infancy–childhood.

**Hematologic / reticuloendothelial:**
- Anemia — `HP:0001903 (Anemia)`.
- Splenomegaly — `HP:0001744 (Splenomegaly)`.
- Hepatomegaly ("large liver") — `HP:0002240 (Hepatomegaly)`.
Type: lab/physical signs. Frequency: "may occur" (OMIM summary), i.e. **variable**.

**Systemic autoinflammatory:**
- Recurrent/episodic fever — `HP:0001954 (Recurrent fever)` (Berdeli case, PMID 41382121). Type: symptom.
- Systemic autoinflammation — `HP:0033428 (Systemic autoinflammation)` / abnormal inflammatory response `HP:0012647 (Abnormal inflammatory response)`.
- Elevated acute-phase reactants, e.g. `HP:0011227 (Elevated circulating C-reactive protein concentration)` — inferred from "complete clinical and laboratory remission" on treatment (PMID 41382121); specific values **not retrieved**.

**Symptom progression / course.** Cutaneous onset neonatally, followed by **progressive** pulmonary disease → restrictive physiology → respiratory insufficiency (OMIM). Autoinflammatory flares may be **episodic** (recurrent fevers). 

**Quality-of-life impact.** No formal QoL instruments (EQ-5D/SF-36/PROMIS) have been applied to this disorder (**not available**). Qualitatively, progressive restrictive lung disease with exertional dyspnea and respiratory failure implies major functional impairment; the Berdeli child had years of morbidity and repeated treatment before diagnosis (PMID 41382121).

---

## 4. Genetic / Molecular Information

**Causal gene.** *HCK* — tyrosine-protein kinase HCK; NCBI Gene **3055**; HGNC:**4840**; Ensembl **ENSG00000101336**; UniProt **P08631** (HCK_HUMAN); OMIM gene **142370**; cytogenetic location **20q11.21** (MedGen; UniProt cross-refs). A non-receptor Src-family kinase. `HGNC:4840 (HCK)`.

**Pathogenic variants reported:**

| Variant (cDNA / protein) | Type | Origin | Functional consequence | Source |
|---|---|---|---|---|
| p.Tyr515* (Y515X) | Nonsense/truncating | de novo, heterozygous | Deletes C-terminal tail incl. inhibitory Tyr522 → constitutive activation (gain-of-function) | Kanderova 2022, PMID 34536415; OMIM 142370 |
| c.1016-5T>C | Splice-site (intronic, -5) | Germline; novel, absent from databases | Presumed activating; functional data limited | Berdeli 2025, PMID 41382121 |
| p.Tyr522Phe (Y522F) | Missense | Germline (family); lower-confidence primary source | Loss of inhibitory phospho-site → constitutive activation (UniProt: Y522F "gives a constitutively active kinase") | 2024 Pediatric Dermatology abstract (secondary); UniProt P08631 |

- **Variant classification (ACMG/AMP):** Not retrieved from ClinVar this session (ClinVar/VarSome not accessed). Based on de novo occurrence + functional data, Y515* is reported as pathogenic/gain-of-function (PMID 34536415). The splice variant was reported as a novel candidate (PMID 41382121). **ClinVar accession-level classifications: not available this session.**
- **Allele frequency:** The index variant is de novo and the splice variant "absent from genomic databases" (PMID 41382121) — i.e. effectively **absent from gnomAD** (gnomAD not directly queried this session).
- **Somatic vs germline:** **Germline** (constitutional). (Note: somatically, aberrant HCK activation by BCR-ABL is implicated in leukemia per UniProt — a separate, non-germline context.)
- **Functional consequence:** **Gain-of-function / constitutive kinase activation** (not loss-of-function). Mechanism = removal/disruption of the autoinhibitory C-terminal Tyr522, whose phosphorylation normally suppresses activity (UniProt P08631: "Phosphorylation at Tyr-522 inhibits activity"; "Phosphorylation at Tyr-411 is needed for optimal activity").

**Modifier genes:** None identified (**not available**).

**Epigenetic information:** None reported for this disease (**not available**).

**Chromosomal abnormalities:** None — this is a point-variant/splice disorder, not a copy-number/structural syndrome (**not applicable**).

---

## 5. Environmental Information

- **Environmental / occupational / toxic factors:** None established; the disease is monogenic (**not applicable/not available**).
- **Lifestyle factors:** None established.
- **Infectious agents:** No causative or confirmed triggering pathogen. Recurrent respiratory *infections* are a clinical feature/consequence and a source of misdiagnosis (PMID 41382121), not a cause. Mechanistically HCK lies downstream of Fcγ-receptor signaling (UniProt P08631), so immune-complex/infectious stimuli could theoretically amplify inflammation — **inferred only**.

---

## 6. Mechanism / Pathophysiology

**Ordered causal chain** (from the index functional study, PMID 34536415, and UniProt P08631 regulatory annotation; steps marked *(inferred)* where not directly demonstrated):

1. A germline *HCK* variant (nonsense p.Tyr515\*, or disruption of Tyr522, or splice c.1016-5T>C) **removes or disrupts the C-terminal autoinhibitory tyrosine Tyr522** → eliminates the normal SH2–phospho-Tyr522 intramolecular clamp. (UniProt: autoinhibited via intramolecular SH2/SH3 interactions; phospho-Tyr522 inhibits.)
2. Loss of autoinhibition **leads to a constitutively active HCK kinase**, reflected by increased phosphorylation of the activation-loop **Tyr411** (OMIM summary of PMID 34536415; UniProt: "Phosphorylation at Tyr-411 is needed for optimal activity").
3. Constitutive HCK activity in myeloid cells **results in enhanced peptidyl-tyrosine phosphorylation** `GO:0018108 (peptidyl-tyrosine phosphorylation)` of downstream substrates (per UniProt: CBL, VAV1, STAT5B, GAB1/2, FCGR2A, WAS, etc.) and amplified `GO:0038093 (Fc receptor signaling pathway)` output.
4. This **leads to priming and hyperactivation of neutrophils, monocytes and macrophages** → increased `GO:0016477 (cell migration)` / `GO:0030593 (neutrophil chemotaxis)` and increased `GO:0045730 (respiratory burst)` with reactive oxygen species `CHEBI:26523 (reactive oxygen species)` production (PMID 34536415).
5. Hyperactive myeloid cells **drive excess inflammatory cytokine production** `GO:0001816 (cytokine production)` — reported pro-inflammatory mediators include IL-1β, IL-6, IL-8/CXCL8 and TNF-α (per web summaries of PMID 34536415) → systemic `GO:0006954 (inflammatory response)` and `HP:0033428 (Systemic autoinflammation)`.
6. Enhanced leukocyte migration + cytokines **result in inflammatory leukocyte infiltration of skin and lung vasculature** → `HP:0200029 (Vasculitis in the skin)` (petechiae/purpura) and pulmonary vascular/interstitial inflammation (biopsies showed inflammatory leukocyte infiltration; PMID 34536415).
7. Sustained pulmonary inflammation **leads to interstitial lung disease progressing to fibrosis** `HP:0002206 (Pulmonary fibrosis)` → restrictive physiology `HP:0002091` → respiratory failure `HP:0002878`. *(Fibrosis as the downstream tissue-damage endpoint.)*

**Branch point / therapeutic logic:** Because HCK feeds JAK/STAT-coupled cytokine-receptor signaling and amplifies IL-1/IL-6-type inflammation, two therapeutic branches are rational and both have single-case support: (a) **JAK1/2 inhibition (ruxolitinib)** dampens cytokine-receptor signaling and benefited the lung disease in the index case (PMID 34536415); (b) **IL-1β blockade** interrupts a key downstream cytokine and achieved remission in the Berdeli case (PMID 41382121).

- **Upstream vs downstream:** Upstream = constitutive HCK kinase activity (initiating lesion). Downstream = myeloid priming → ROS/respiratory burst, chemotaxis, cytokine surge → tissue infiltration → vasculitis/ILD/fibrosis.
- **Cell types:** `CL:0000775 (neutrophil)`, `CL:0000576 (monocyte)`, `CL:0000235 (macrophage)`, `CL:0000097 (mast cell)`, within the broader `CL:0000763 (myeloid cell)` compartment; HCK is also expressed in B-lymphoid cells (UniProt).
- **Molecular pathway families:** Src-family kinase signaling; Fcγ-receptor/ITAM signaling; cytokine-receptor → JAK/STAT (HCK phosphorylates STAT5B per UniProt); NADPH-oxidase/respiratory-burst pathway. (KEGG/Reactome pathway IDs not separately retrieved this session.)
- **Protein dysfunction:** Gain-of-function (not misfolding/aggregation): loss of the intramolecular autoinhibitory clamp. Domains (UniProt P08631): SH3 (78–138), SH2 (144–241), protein kinase (262–515), active site ~381, ATP-binding ~268–276/290, activating Tyr411, inhibitory Tyr522.
- **Subcellular compartments:** HCK localizes to `membrane`/lipid rafts, lysosome, podosome membrane, cytosol, secretory/azurophil granules, and (p59 isoform) caveolae, focal adhesions, Golgi and nucleus (UniProt). GO cellular-component IDs not individually looked up this session.
- **Metabolic/biochemical changes:** No specific metabolite defect; the relevant biochemical abnormality is dysregulated tyrosine-kinase signaling and oxidative burst. No metabolomic/lipidomic signatures reported (**not available**).
- **Omics / single-cell / spatial / CRISPR screens:** No published transcriptomic, proteomic, single-cell or functional-genomics screen datasets specific to this disease were retrieved (**not available**); functional work to date is targeted (kinase activity, phospho-Tyr, cytokine/ROS assays, biopsy histology).

---

## 7. Anatomical Structures Affected

- **Primary organs:** Lung `UBERON:0002048 (lung)` (respiratory system) and skin `UBERON:0002097 (skin of body)` (integumentary system) — the two namesake sites of vasculitis.
- **Secondary/associated:** Spleen `UBERON:0002106 (spleen)` (splenomegaly) and liver `UBERON:0002107 (liver)` (hepatomegaly); hematopoietic system (anemia); systemic vasculature (vasculitis).
- **Body systems:** Respiratory, integumentary/cutaneous, cardiovascular (vasculitis), reticuloendothelial/immune, hematologic.
- **Tissue level:** Pulmonary interstitium and alveolar/vascular walls; dermal small vessels (leukocytoclastic-type vasculitic infiltrate implied by petechiae/purpura + biopsy infiltration, PMID 34536415).
- **Cell populations (effectors):** `CL:0000775 (neutrophil)`, `CL:0000576 (monocyte)`, `CL:0000235 (macrophage)`, `CL:0000097 (mast cell)` — the HCK-expressing innate effector cells (UniProt).
- **Subcellular:** See §6 (membrane/lipid rafts, lysosome/granules, podosomes, cytosol).
- **Localization / laterality:** Lung involvement is **bilateral/diffuse** (interstitial); skin lesions widespread. Exact laterality descriptors not formally coded (**not available**).

---

## 8. Temporal Development

- **Onset:** Congenital/neonatal for skin lesions ("appearing soon after birth"), early childhood for recognized pulmonary disease (OMIM summary; Berdeli case symptomatic from ~1.5 yr, PMID 41382121). Overall **early-onset / pediatric**.
- **Onset pattern:** Cutaneous component effectively congenital; pulmonary component **chronic and insidious/progressive**; systemic flares **episodic** (recurrent fever).
- **Progression:** Progressive pulmonary involvement → restrictive lung disease → respiratory insufficiency (OMIM). Rate appears **variable** but can be relentless without effective immunomodulation.
- **Disease course:** Chronic, lifelong (no cure). Treatment-induced remission is possible (anti-IL-1β produced "complete clinical and laboratory remission," PMID 41382121; ruxolitinib benefited lung disease, PMID 34536415).
- **Critical window:** Early diagnosis and institution of targeted anti-cytokine/JAK therapy before irreversible pulmonary fibrosis is the implied window of opportunity (inferred from case outcomes).
- **Remission:** Reported as **treatment-induced**, not spontaneous. A fatal course despite partial response to ruxolitinib was noted in web-search secondary sourcing — **not independently verified** this session.

---

## 9. Inheritance and Population

- **Inheritance pattern:** **Autosomal dominant** (OMIM 620296; MONDO). Driven by heterozygous gain-of-function variants; the index case was **de novo** (PMID 34536415).
- **Penetrance / expressivity:** Insufficient data for formal estimates; given de novo dominant gain-of-function biology, penetrance is presumably high but **not quantified** (**not available**). Expressivity appears variable (variable pulmonary severity noted in secondary sources).
- **Genetic anticipation / repeat expansion:** Not applicable (not a repeat disorder).
- **Germline mosaicism / founder effects / consanguinity / carrier frequency:** None reported; carrier frequency not applicable for a de novo dominant GOF condition; variants absent from population databases (**not available/not applicable**).
- **Epidemiology — prevalence/incidence:** **Not established.** Ultra-rare; only a few patients/families published worldwide since 2021–2022. No Orphanet prevalence class or registry figure was retrievable this session.
- **Demographics:** Reported patients include females (index 17-yr-old girl, PMID 34536415; Berdeli 6-yr-old girl, PMID 41382121); no sex predilection can be inferred from so few cases. No ethnic/geographic clustering established (de novo and private variants).

---

## 10. Diagnostics

- **Laboratory:** Markers of systemic inflammation (elevated acute-phase reactants, e.g. CRP — `HP:0011227`); anemia on CBC `HP:0001903`. Specific cutoff values not retrieved. Functional research assays demonstrating the mechanism (HCK kinase activity, phospho-Tyr411, cytokine/ROS production in patient myeloid cells) supported diagnosis in the index case (PMID 34536415).
- **Imaging:** Chest CT/HRCT for interstitial lung disease/fibrosis (implied by restrictive disease and fibrosis; specific protocols not detailed in retrieved records).
- **Functional tests:** Pulmonary function testing showing a **restrictive ventilatory defect** `HP:0002091` (OMIM summary).
- **Biopsy/pathology:** Skin and lung biopsies showing **inflammatory leukocyte infiltration** / vasculitis (PMID 34536415).
- **Genetic testing — the definitive diagnostic:** 
  - **Whole-exome sequencing (WES)** identified the causal variant in the Berdeli case after a standard autoinflammatory **gene panel was negative** (PMID 41382121) — highlighting that *HCK* may not be on older panels.
  - **WGS/WES** or a modern autoinflammatory/vasculitis panel including *HCK* is the recommended approach; *HCK* is listed on Genomics England PanelApp autoinflammatory/rare-inflammatory-skin panels (web search; rated Green on at least one, Amber/under-review on others).
  - Single-gene *HCK* sequencing is appropriate once suspected. CMA/karyotype/FISH/mtDNA/repeat-expansion testing are **not applicable** (point/splice variant disorder).
- **Omics-based diagnostics:** RNA-seq could confirm the splice effect of c.1016-5T>C (inferred utility; not reported). Otherwise **not applicable/not available**.
- **Clinical criteria:** No formal/society diagnostic criteria exist (too new). Diagnosis = compatible phenotype (neonatal cutaneous vasculitis + progressive ILD + systemic inflammation) + pathogenic *HCK* variant + supportive functional data.
- **Differential diagnosis:** Other monogenic autoinflammatory/vasculitis and interferonopathy syndromes with early-onset skin + lung disease — notably **SAVI** (STING1-associated vasculopathy with ILD and acral necrosis; see the overlapping phenotype in Chia et al. 2016, PMID 26584874), COPA syndrome, DADA2, other Src-family-kinase disorders (e.g. *FGR*), and recurrent-infection mimics (the Berdeli patient was long misdiagnosed as recurrent respiratory infection; PMID 41382121). *HCK* genotype + constitutive kinase activity distinguishes AIPCV.
- **Screening:** No population or newborn screening (ultra-rare, de novo). Cascade testing applies only if a parent carries the variant.

---

## 11. Outcome / Prognosis

- **Survival/mortality:** No cohort survival data. The disease is **potentially life-threatening** through progressive restrictive lung disease and respiratory insufficiency (OMIM). A fatal course despite partial ruxolitinib response is referenced in secondary web sources (**not independently verified** this session). Conversely, the Berdeli case achieved **complete clinical and laboratory remission** on anti-IL-1β (PMID 41382121).
- **Morbidity/disability:** Dominated by chronic lung disease (exertional dyspnea, restrictive physiology, risk of fibrosis/respiratory failure) and chronic cutaneous vasculitis; anemia and hepatosplenomegaly add burden. No ICF/standardized disability or QoL measures published (**not available**).
- **Prognostic factors (inferred):** Degree of established pulmonary fibrosis before treatment; responsiveness to targeted anti-cytokine/JAK therapy. The key modifiable factor appears to be timely immunomodulation.
- **Prognostic biomarkers:** None validated (**not available**); acute-phase reactants track inflammatory activity/treatment response (PMID 41382121).

---

## 12. Treatment

No approved or guideline-based therapy exists; management is extrapolated from the few reported cases and from autoinflammatory-disease principles.

**Pharmacotherapy / targeted immunomodulation (the mainstay):**
- **JAK1/2 inhibition — ruxolitinib** `CHEBI:66919 (ruxolitinib)`: benefited the inflammatory lung disease in the index patient (PMID 34536415). Rationale: blocks cytokine-receptor/JAK-STAT signaling downstream of the HCK-amplified inflammatory loop. Corresponding intervention concept: JAK inhibitor therapy (NCIT term not separately retrieved this session).
- **IL-1β blockade (anti-IL-1β; e.g., canakinumab-class)**: achieved **complete clinical and laboratory remission** in the Berdeli case (PMID 41382121). Verbatim (Europe PMC abstract excerpt): *"Anti-IL1B targeted therapy achieved complete clinical and laboratory remission."*
- **Corticosteroids / conventional immunosuppressants:** Commonly used in autoinflammatory vasculitis; specific efficacy in AIPCV not detailed in retrieved records. In the overlapping SAVI differential, conventional immunosuppression was of limited benefit while JAK inhibitors showed promise (PMID 26584874) — supporting the targeted-therapy emphasis here.
- **Other anti-cytokine options (IL-6 blockade, TNF inhibition):** Mechanistically plausible given the reported IL-6/TNF elevations, but I retrieved **no case evidence** for these specifically in AIPCV.

**Pharmacogenomics:** None established (**not available**).

**Advanced therapeutics (gene/cell/RNA therapy, CAR-T):** None reported or in trials for this disease (**not available**). In principle, because the pathogenic variant is a dominant gain-of-function, allele-selective knockdown (ASO/siRNA) or a direct HCK/Src-kinase inhibitor would be rational future strategies — **speculative, no data**.

**Surgical/interventional:** None specific (supportive only; e.g., management of respiratory failure).

**Supportive/rehabilitative:** Oxygen/respiratory support, pulmonary rehabilitation, management of anemia, infection prophylaxis/treatment — standard supportive care (inferred from the restrictive lung phenotype; not detailed in retrieved records).

**Experimental / clinical trials:** No disease-specific NCT trials were retrieved this session (**not available**); given rarity, management is individualized/off-label.

**Treatment strategy summary:** Targeted anti-inflammatory therapy guided by mechanism — JAK1/2 inhibition and/or IL-1β blockade — begun early to prevent irreversible pulmonary fibrosis, is the emerging approach, each supported by a single published case.

---

## 13. Prevention

- **Primary prevention:** Not possible — genetic, largely de novo. No vaccination or risk-factor modification applies.
- **Secondary prevention (early detection):** Early genetic diagnosis (WES/WGS, autoinflammatory panels including *HCK*) in infants with neonatal cutaneous vasculitis + unexplained progressive lung disease, enabling early targeted therapy before fibrosis — the principal actionable "prevention" lever (inferred from case courses, PMID 34536415, 41382121).
- **Tertiary prevention:** Anti-cytokine/JAK therapy to prevent progression to respiratory failure; infection surveillance.
- **Genetic counseling:** For families, an affected de novo proband carries low recurrence risk for siblings (barring germline mosaicism); an affected individual has 50% transmission risk (autosomal dominant). Prenatal/preimplantation testing is theoretically possible once a variant is known. (General AD counseling principles; no disease-specific guideline retrieved.)
- **Screening programs / immunization / public-health / environmental measures:** Not applicable.

---

## 14. Other Species / Natural Disease

- **Taxonomy / orthologs:** Human *HCK* has clear orthologs:
  - Mouse **Hck** — NCBI Gene **15162**, "Hck proto-oncogene, Src family tyrosine kinase," chromosome 2 (`NCBITaxon:10090 (Mus musculus)`; retrieved via E-utilities).
  - Zebrafish **hck** — ZFIN ZDB-GENE-090313-72 (web search result; `NCBITaxon:7955 (Danio rerio)` — taxon label not separately verified in ontology this session).
- **Natural disease in animals:** No naturally occurring *HCK*-driven autoinflammatory disease in companion animals or wildlife was retrieved (OMIA not accessed this session; **not available**).
- **Comparative biology:** HCK is an evolutionarily conserved Src-family kinase; orthology is well established across vertebrates (mouse, zebrafish). Disease-mechanism conservation is inferred from the conserved SH3/SH2/kinase architecture and regulatory tyrosines, not from a described animal disease.
- **Transmission / zoonosis:** Not applicable (genetic disease).

---

## 15. Model Organisms

- **Mouse:** *Hck* (Gene 15162) is the primary mammalian model gene. General *Hck* knockout and *Hck*-related mouse resources exist (MGI/IMPC not directly queried this session). Notably, the index paper's author list includes mouse-modeling groups (A. Poh, M. Ernst), and prior literature describes a constitutively active *Hck* knock-in mouse (Hck^F/F, analogous to Y522F) with myeloid-driven inflammatory lung pathology — mechanistically concordant with the human disease — but I could **not retrieve that specific primary citation this session**, so treat as lower-confidence.
- **Zebrafish:** *hck* ortholog exists (ZFIN ZDB-GENE-090313-72); no disease-specific model retrieved.
- **In vitro / cellular models:** The functional characterization used **patient primary myeloid cells** and **heterologous expression of mutant vs. wild-type HCK** to measure kinase activity, phospho-Tyr411, cytokine and ROS output (PMID 34536415) — the main experimental system establishing causality.
- **Model types available (knockout/knock-in/conditional/humanized):** Constitutively active knock-in strategies (mimicking Tyr522 loss) are the most phenotype-relevant; detailed strain inventory **not retrieved** (MGI/IMSR not accessed).
- **Phenotype recapitulation / limitations:** A constitutively active *Hck* mouse would be expected to recapitulate myeloid-driven lung/skin inflammation; species differences in cutaneous vasculitis presentation and the human-specific splice variant are likely limitations. **Not formally benchmarked in retrieved sources.**

---

## Key References (retrieved this session)

- **Kanderova V, Svobodova T, Borna S, … Brdicka T, Hrusak O, Lebl J.** "Early-onset pulmonary and cutaneous vasculitis driven by constitutively active SRC-family kinase HCK." *J Allergy Clin Immunol.* 2022 Apr;149(4):1464–1472.e3. Epub 2021 Sep 15. doi:10.1016/j.jaci.2021.07.046. **PMID 34536415.** (Index report; de novo p.Tyr515*; gain-of-function; ruxolitinib benefit.)
- **Berdeli A, Ismayilova S, Gürbüz N.** "Novel HCK-associated mutation causing autoinflammatory disorder with pulmonary manifestations in a pediatric patient." *Pediatr Rheumatol Online J.* 2025 Dec 11;24(1):1. doi:10.1186/s12969-025-01170-8. **PMID 41382121; PMCID PMC12801773.** (6-yr-old girl; novel splice c.1016-5T>C; anti-IL-1β remission.)
- **Chia J, Eroglu FK, Özen S, Orhan D, Montealegre-Sanchez G, de Jesus AA, Goldbach-Mansky R, Cowen EW.** "Failure to thrive, interstitial lung disease, and progressive digital necrosis with onset in infancy." *J Am Acad Dermatol.* 2016 Jan;74(1):186–9. doi:10.1016/j.jaad.2015.10.007. **PMID 26584874.** (SAVI — cited here only as differential/overlap, not an HCK disease.)
- **OMIM** 620296 (phenotype) and 142370 (*HCK* gene) — via MedGen summary.
- **MedGen** UID 1841007 (UMLS C5830371); **MONDO:0957204** (OLS4); **UniProt P08631** (HCK, EBI Proteins API); **NCBI Gene** 3055 (human), 15162 (mouse).

**Database/web sources consulted:** [OMIM 142370](https://www.ncbi.nlm.nih.gov/omim/142370) · [MedGen C5830371](https://www.ncbi.nlm.nih.gov/medgen/1841007) · [PubMed 34536415](https://pubmed.ncbi.nlm.nih.gov/34536415/) · [JACI full text](https://www.jacionline.org/article/S0091-6749(21)01395-6/fulltext) · [PubMed 41382121 / PMC12801773](https://pmc.ncbi.nlm.nih.gov/articles/PMC12801773/) · [MalaCards AIPCV](https://www.malacards.org/card/autoinflammation_with_pulmonary_and_cutaneous_vasculitis) · [PanelApp HCK](https://panelapp.genomicsengland.co.uk/panels/1075/) · UniProt P08631, OLS4 (MONDO/HP/GO/CL/UBERON/CHEBI), NCBI E-utilities.

---

### Summary of data gaps (not retrievable this session)
Orphanet/ICD/MeSH codes; ClinVar accession-level ACMG classifications; gnomAD numeric frequencies; quantitative epidemiology (prevalence/incidence); per-phenotype frequencies; formal QoL/survival statistics; disease-specific clinical trials; MGI/IMPC mouse-strain inventory and the specific constitutively-active *Hck* mouse citation; omics datasets. Full-text of the two primary papers was blocked, so mechanistic detail derives from their abstracts/records plus OMIM/MedGen/UniProt — verbatim quotation was limited by source-access policy, and I have flagged every claim resting on secondary web summaries as lower-confidence.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 7 |
| Resolved | 7 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 2 |
| Quoted claims found in source | 1 |
| Quoted claims **not** found in source | 1 |
| References weighed for topical relevance | 7 |
| On topic | 3 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

- `PMID:41382121`: "absent from genomic databases"
  - Text part not found as substring: 'absent from genomic databases'

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 40 |
| Resolved | 36 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 3 |
| Terms whose name was checked | 36 |
| Terms named correctly | 36 |
| Terms named as a **different** term | 0 |

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `MEDGEN:1841007` (1 mention)
- `OMIM:620296` (1 mention)
- `UMLS:C5830371` (1 mention)

36 of 40 terms resolved to a current term; the rest could not be looked up either way.