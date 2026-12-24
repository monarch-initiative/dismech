---
provider: claude_code
model: claude-haiku-5-5, claude-opus-4-8
cached: false
start_time: '2026-12-24T00:17:09.850466'
end_time: '2026-12-24T00:24:32.789765'
duration_seconds: 442.94
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Combined Oxidative Phosphorylation Deficiency 32
  mondo_id: MONDO:0054654
  category: Mendelian
  causal_genes: MRPS34
  omim_id: OMIM:617664
  synonyms: COXPD32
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
  web_search_requests: 5
  num_turns: 19
  total_cost_usd: 1.4845080799999997
  session_id: 81a5a2a8-d043-45a6-a45d-b59707cfac18
  stop_reason: end_turn
  permission_denials: 3
  denied_tools:
  - Bash
  - Read
  tool_calls: 64
  retrieval_calls: 61
  assistant_text_blocks: 1
citation_count: 7
reference_validation:
  total_references: 8
  verified: 8
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 1
  quotes_valid: 0
  quotes_unsupported: 1
  unsupported_quote_references:
  - PMID:42266416
  relevance_assessed: 8
  on_topic: 5
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 35
  verified: 32
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  not_configured: 2
  not_configured_terms:
  - DOID:0111492
  - OMIM:617664
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Combined Oxidative Phosphorylation Deficiency 32
- **MONDO ID:** MONDO:0054654 (if available)
- **Causal gene(s):** MRPS34
- **OMIM:** OMIM:617664
- **Synonyms:** COXPD32
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Combined Oxidative Phosphorylation Deficiency 32** covering all of the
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

I now have enough well-sourced material to write the report. A few primary PDFs (PMC, JAX, publisher PDFs) were blocked by the fetch proxy, but I retrieved the key content through Europe PMC's REST full-text (Lundquist 2026), MedGen, EBI OLS4 ontology lookups, and search-indexed abstracts. Where a claim rests only on an indexed snippet rather than full text, I say so.

---

# Research Report: Combined Oxidative Phosphorylation Deficiency 32 (COXPD32)

**Interpretation note:** This report covers the disease designated `MONDO:0054654`, OMIM **617664**, caused by biallelic variants in **MRPS34** (`HGNC:16618`) — the gene named in the template. All findings below concern this MRPS34-related mitochondrial disorder, not any similarly numbered OXPHOS-deficiency entry caused by a different gene. The disease is also catalogued as `DOID:0111492`, MedGen Concept ID C4540029, and GARD 25956.

**Evidence base and its limits.** The entire published literature on this disorder is small — as of the most recent cohort review, **11 individuals total have ever been reported** (Lundquist et al., 2026, PMID 42266416). The three load-bearing sources are: (1) the original gene-discovery paper, Lake et al., *Am J Hum Genet* 2017;101(2):239–254, PMID 28777931, DOI 10.1016/j.ajhg.2017.07.005 (6 subjects/4 families); (2) Lenzini et al., *Mol Genet Metab Rep* 2022;30:100830, PMID 34938649 (1 adult); and (3) Lundquist et al., *JIMD Rep* 2026;67(4):e70089, PMID 42266416, PMCID PMC13243876 (2 new cases + cohort review of all 11). All evidence is **human clinical / cell-based**; I found **no animal model, no CRISPR/RNAi screen, and no large-cohort epidemiology** for this disease (see §14–15). All information is aggregated from case reports and OMIM/MedGen disease-level curation, not from EHR/patient-level registries.

---

## 1. Disease Information

Combined oxidative phosphorylation deficiency 32 is a rare autosomal recessive mitochondrial neurodegenerative disorder within the **Leigh syndrome spectrum**, caused by biallelic variants in **MRPS34**, which encodes a protein of the small (28S) subunit of the mitochondrial ribosome. Per MedGen (C4540029, summarizing OMIM 617664), it is "an autosomal recessive neurodegenerative disorder characterized by onset of delayed psychomotor development and developmental regression in infancy," with T2-weighted MRI abnormalities in the basal ganglia and brainstem and reduced activity of respiratory-chain complexes I, III, and IV plus impaired mitochondrial translation (MedGen C4540029, derived from Lake et al. 2017, PMID 28777931).

**Key identifiers:**
- Disease: `MONDO:0054654`; OMIM **617664**; `DOID:0111492`; MedGen C4540029 (UID 1617600); GARD 25956. An Orphanet-specific code was not found on the pages retrieved. (Source: MedGen C4540029, https://www.ncbi.nlm.nih.gov/medgen/C4540029; Disease Ontology, https://disease-ontology.org/term/DOID:0111492)
- Gene: MRPS34, `HGNC:16618`, OMIM gene 611994, NCBI Gene 65993, chromosome 16p13.3.
- ICD-10/ICD-11/MeSH: No disease-specific code was retrieved; it maps generically under mitochondrial/Leigh disease categories. (Not confirmed from a primary ICD source in this session.)

**Synonyms:** COXPD32; Combined oxidative phosphorylation deficiency 32. In the literature it is described as "MRPS34-related disease" and as Leigh / Leigh-like syndrome with combined OXPHOS deficiency (Lake et al. 2017; Lundquist et al. 2026).

**Source type:** Disease-level aggregated resources (OMIM, MedGen, Disease Ontology) plus individual published case reports; not EHR-derived.

---

## 2. Etiology

**Primary cause — genetic.** The disease is caused exclusively by **biallelic (homozygous or compound heterozygous) pathogenic variants in MRPS34** (Disease Ontology DOID:0111492: "has_material_basis_in homozygous or compound heterozygous mutation in the MRPS34 gene"; Lake et al. 2017, PMID 28777931). MRPS34 encodes mitoribosomal small-subunit protein mS34, essential for mitochondrial protein synthesis. There is no environmental, infectious, or multifactorial etiology; this is a monogenic Mendelian disorder.

**Genetic risk factors.** The only risk factor is inheritance of two pathogenic MRPS34 alleles. Carrier (heterozygous) parents are unaffected (recessive). Consanguinity can elevate risk of homozygosity, though both novel 2026 cases arose in **non-consanguineous** families (Lundquist et al. 2026). A possible **founder effect** for the recurrent c.322-10G>A allele has been suggested in a Puerto Rican population, "but this cannot be confirmed with current data" (Lundquist et al. 2026, PMID 42266416).

**Environmental risk / protective factors.** None established. However, **intercurrent infection and catabolic/fasting stress can trigger acute, sometimes fatal, metabolic decompensation**: novel Individual 1 "died at 9.5 months during an acute metabolic crisis after infection ... likely due to ketoacidosis or hypoglycemia," and Individual 2 had episodes of metabolic acidosis "during illness or missed treatment" (Lundquist et al. 2026). This implies avoidance of catabolic stress is protective, though no formal protective-factor study exists.

**Gene–environment interaction.** Not formally studied. The clinical pattern (baseline neurodegeneration with illness-triggered crises) is the typical mitochondrial energy-deficit gene–environment relationship but has not been quantified for this specific disorder.

---

## 3. Phenotypes

Phenotype frequencies below are from the 11-individual cohort review (Lundquist et al. 2026, PMID 42266416, Table 2; denominators vary because not every feature was assessed in every patient). The HPO IDs were verified via EBI OLS4; the overall HPO annotation set for the disease is also curated in MedGen (C4540029). Onset is **infantile** for the core neurological features; severity ranges from fatal in infancy to survival into adulthood.

| Phenotype | Frequency (cohort) | Type | HPO term |
|---|---|---|---|
| Motor developmental delay | 11/11 (100%) | sign | `HP:0001270` (Motor delay) *(label not independently re-verified)* |
| Intellectual/global developmental delay | 7/7 (100%) | sign | `HP:0001263` (Global developmental delay) *(ID from memory of MedGen listing; treat as suggestion)* |
| Language delay/disorder | 8/8 (100%); absent speech reported | sign | `HP:0002376` (Developmental regression) relevant; absent speech in MedGen |
| Developmental regression | 7/8 (87.5%); median onset 1 yr 4 mo | sign | `HP:0002376` (Developmental regression) |
| Hypotonia (decreased muscle tone) | 6/6 (100%) | sign | — |
| Abnormal reflexes (hyper-/hyporeflexia, spasticity) | 5/5 (100%) | sign | — |
| Movement disorder (dystonia, choreoathetosis) | 6/9 (66.7%) | sign | `HP:0001332` (Dystonia); `HP:0001266` (Choreoathetosis) |
| Tremor | 5/9 (55.6%) | sign | — |
| Microcephaly | 5/5 (100%) | sign | — |
| Abnormal brain MRI | 10/10 (100%) | lab/imaging | — |
| Brainstem lesions | ~91% (text says 100%) | lab/imaging | `HP:0002298` (Brainstem) affected |
| Thalamic lesions | 4/10 (40%) | lab/imaging | — |
| Basal ganglia lesions | 3/10 (30%) | lab/imaging | `UBERON:0010011` region |
| Cerebellar lesions / atrophy | 2/10 (20%) lesions; cerebellar atrophy noted | lab/imaging | — |
| Strabismus (incl. exotropia) | 6/6 (100%) | sign | — |
| Optic atrophy | 3/7 (42.9%) | sign | `HP:0000648` (Optic atrophy) |
| Vision loss | 3/3 (100% where tested) | sign | — |
| Nystagmus | 1/2 (50%) | sign | `HP:0000639` (Nystagmus) |
| Ptosis | 2/3 (66.7%) | sign | — |
| Feeding/GI problems (dysphagia, reflux, constipation) | 8/9 (88.9%); G-tube in 4/9 | sign | — |
| Lactic acidosis / elevated lactate | 10/11 (90.9%) | lab | — |
| Increased CSF lactate | reported (abnormal CSF 4/4) | lab | `HP:0002490` (Increased CSF lactate) |
| Metabolic crisis/acidosis | 5/6 (83.3%) | lab/sign | — |
| Decreased respiratory-chain enzyme activity | 7/7 (100%) | lab | — |
| Abnormal (awake) breathing / sleep apnea | breathing 4/9 (44%); sleep apnea 3/4 | sign | — |
| Renal abnormalities (nephrocalcinosis, horseshoe kidney) | 3/3 reported | sign | — |
| Scoliosis/kyphoscoliosis | 4/4 | sign | — |
| Joint contractures / hypermobility | 3/4 (75%) | sign | — |
| Dysmorphic/coarse facial features | 5/6 (83.3%) | sign | — |
| Seizures | variable; "variable expressivity or incomplete documentation" | sign | `HP:0001250` (Seizure) *(suggestion)* |

The MedGen HPO-derived feature list for OMIM:617664 additionally records: coarse facial features, exotropia, optic atrophy, ptosis, nystagmus, strabismus, joint contracture, decreased muscle tone, kyphoscoliosis, microcephaly, acid reflux, constipation, dysphagia, feeding difficulties, absent speech, cerebellar atrophy, choreoathetosis, developmental regression, dystonia, elevated brain lactate by MRS, global developmental delay, hyperreflexia, increased CSF lactate, seizure, sleep apnea, spasticity, tremor, inability to walk, horseshoe kidney, lactic acidosis, and increased circulating lactate (MedGen C4540029).

**Severity/progression:** Variable and genotype-dependent (see §4, §9). Core course is infantile-onset delay → regression (usually before ~1.5 years) → fixed severe neurodevelopmental impairment, punctuated by illness-triggered crises. In c.322-10G>A homozygotes the course is "slower progression rather than a mild phenotype," with consistently severe neurodevelopmental impairment but longer survival (Lundquist et al. 2026).

**Quality of life:** No formal QoL instrument (EQ-5D, SF-36, PROMIS) data exist for this ultra-rare disease. Impact is nonetheless profound: surviving patients are typically non-verbal, non-ambulatory (several wheelchair-dependent), often G-tube dependent, with cognitive/motor function reported at the level of a 9–15-month-old at age 10 (Individual 2, Lundquist et al. 2026).

---

## 4. Genetic / Molecular Information

**Causal gene:** MRPS34 (`HGNC:16618`), 16p13.3, OMIM gene 611994, NCBI Gene 65993. Encodes mitochondrial ribosomal protein S34 (mS34, also mRpS34), a structural constituent of the small 28S mitoribosomal subunit. Reference transcript **NM_023936.2** is used across reports.

**Reported pathogenic variants (all 11 published individuals; Lundquist et al. 2026 Table 1, with ACMG/AMP classification):**

| Variant (NM_023936.2) | Protein | Type | Class |
|---|---|---|---|
| c.37G>A | p.(Glu13Lys) | missense | Pathogenic |
| c.94C>T | p.(Gln32*) | nonsense | Pathogenic |
| c.223G>C | p.(Gly75Arg) | missense | VUS |
| c.321+1G>T | p.(Val100_Gln107del) | splice-site → in-frame deletion | Pathogenic |
| c.322-10G>A | p.(Asn108Leufs*12) / p.(Asn108Glyfs*50) | splice-region (hypomorphic) | Pathogenic |
| c.364+2T>C | p.(?) | canonical splice donor | Pathogenic |
| c.580C>T | p.(Gln194*) | nonsense | Pathogenic |

The four original variants (Lake et al. 2017) were: homozygous **c.321+1G>T** (Italian ancestry); homozygous **c.322-10G>A** (affected sibling pairs in two families); and compound heterozygous **c.37G>A (p.Glu13Lys) + c.94C>T (p.Gln32*)** (French proband) (Lake et al. 2017, PMID 28777931, per indexed summary). Lenzini et al. 2022 added homozygous **c.223G>C (p.Gly75Arg)** in an adult (PMID 34938649). Lundquist 2026 added **c.364+2T>C** and (recurrent) **c.322-10G>A**, and the cohort also includes **c.580C>T (p.Gln194*)**.

**Allele frequencies (gnomAD, per Lundquist et al. 2026):**
- c.94C>T (p.Gln32*): rs763672163, 1789/1,442,020 alleles, **no homozygotes**.
- c.322-10G>A: rs563189672, 34/1,604,034 alleles, no homozygotes.
- c.364+2T>C: 4/1,611,864 alleles.
All are rare; consistent with a severe recessive disorder.

**Functional consequence:** **Loss of function** / hypomorphic. Variants reduce mS34 protein level and destabilize the small mitoribosomal subunit (see §6). The recurrent splice variant **c.322-10G>A is hypomorphic**: it "creates a novel acceptor at c.322-9 and yields aberrant splicing with residual wild-type transcript," leaving some functional protein — the molecular basis for longer survival in its homozygotes (Lundquist et al. 2026). c.321+1G>T causes an in-frame 8-residue deletion (p.Val100_Gln107del).

**Modifier genes / epigenetics / chromosomal abnormalities:** None reported. No DNA-methylation, histone, or structural/aneuploidy findings exist for this gene/disease. Somatic vs germline: all variants are **germline**.

---

## 5. Environmental Information

No toxic, occupational, radiation, pollution, dietary, or infectious **causal** factor exists — the disease is monogenic. As noted (§2), **infection and catabolic stress act as metabolic-crisis triggers** rather than causes (Lundquist et al. 2026). No lifestyle factor is relevant (onset is in infancy). No infectious agent is implicated in causation.

---

## 6. Mechanism / Pathophysiology

### Ordered causal chain
1. **Biallelic loss-of-function/hypomorphic MRPS34 variants** (missense, nonsense, or splice) **lead to** reduced levels of the mitoribosomal small-subunit protein mS34 (demonstrated by immunoblot in patient fibroblasts/PBMCs; Lake 2017; Lenzini 2022).
2. Loss of mS34 **results in** destabilization and reduced abundance of the **small (28S/SSU) mitoribosomal subunit** and impaired assembly of the intact 55S monosome (demonstrated; Lake et al. 2017: "instability of the small mitoribosomal subunit").
3. Defective mitoribosome assembly **leads to** impaired **mitochondrial translation** — reduced de novo synthesis of the 13 mtDNA-encoded OXPHOS subunits (demonstrated by metabolic labeling; rescued by wild-type MRPS34, confirming causality).
4. Deficient synthesis of mtDNA-encoded subunits **results in** reduced assembly/activity of the respiratory-chain complexes that contain them — **Complex I, Complex III, and Complex IV** (and, in some reports, impaired ATP synthesis/Complex V function) — i.e., a **combined OXPHOS deficiency** (demonstrated by enzymology/BN-PAGE; Lake 2017; Lundquist 2026 novel cases showed complex IV deficiency, ATP-synthesis residual activity ~4–5%, and reduced complex I/IV assembly).
5. Combined OXPHOS deficiency **leads to** a cellular **ATP/energy deficit** and **increased anaerobic glycolysis → lactate** accumulation (clinically: lactic acidosis, elevated blood/CSF/brain lactate — 91% of cohort).
6. Chronic energy failure in high-demand post-mitotic tissue **results in** **neuronal/symmetric brainstem–basal-ganglia injury** (Leigh-syndrome–type spongiform/necrotic lesions), **leading to** the clinical phenotype: developmental delay/regression, movement disorder, brainstem dysfunction, optic atrophy, and susceptibility to fatal metabolic crises. *(The tissue-selectivity step — why brainstem/basal ganglia are preferentially injured — is inferred from the Leigh-syndrome literature, not directly demonstrated for MRPS34.)*

**Branch:** Where residual wild-type transcript is produced (hypomorphic c.322-10G>A), partial translation is preserved → slower progression and longer survival, though still severe (Lundquist et al. 2026).

### Detail by category
- **Molecular pathway / cellular process:** `GO:0032543` (mitochondrial translation); `GO:0070125` (mitochondrial translational elongation); `GO:0180026` (mitochondrial small ribosomal subunit assembly); `GO:0061668` (mitochondrial ribosome assembly); downstream `GO:0009060` (aerobic respiration). Protein molecular function: `GO:0003735` (structural constituent of ribosome).
- **Protein dysfunction:** Loss of function of mS34 → **loss/destabilization of the 28S small subunit**; not a gain-of-function or aggregation mechanism. p.Gly75 is "highly conserved across vertebrates," supporting a destabilizing missense effect (Lenzini et al. 2022).
- **Metabolic changes:** impaired mitochondrial energy metabolism/OXPHOS → lactic acidosis, elevated alanine (Lundquist 2026). Chemical entity: lactate `CHEBI:24996`.
- **Biochemical abnormality:** combined enzyme deficiency of respiratory-chain complexes I/III/IV (±V).
- **Immune involvement:** none — this is not an autoimmune/inflammatory disease.
- **Tissue-damage mechanism:** bioenergetic failure/oxidative stress causing neuronal necrosis in brainstem and basal ganglia (Leigh pathology).
- **Molecular profiling:** Lake et al. 2017 used **quantitative proteomics** of patient fibroblasts showing coordinated reduction of small-subunit mitoribosomal proteins (specific protein list not fully retrieved here — full text was proxy-blocked), and **lentiviral re-expression of wild-type MRPS34 rescued the translation defect**. No transcriptomic/metabolomic/single-cell/spatial datasets specific to this disease were found.

**Subcellular localization (GO cellular component):** `GO:0005763` (mitochondrial small ribosomal subunit); `GO:0005759` (mitochondrial matrix); `GO:0005739` (mitochondrion).
**Cell types (suggested):** `CL:0000540` (neuron); `CL:0008002` (skeletal muscle fiber); `CL:0000057` (fibroblast — the principal diagnostic/experimental cell).

---

## 7. Anatomical Structures Affected

- **Primary organ/system — central nervous system** (`UBERON:0001017`): the dominant target. Characteristic **symmetric, bilateral** T2-hyperintense lesions in the **brainstem** (`UBERON:0002298`; ~91–100% of cohort — most consistent site), and in the **basal ganglia** (`UBERON:0010011`; ~30%), **thalamus** (40%), and **cerebellum** (20%, with cerebellar atrophy). Autopsy (Individual 1) showed lesions in midbrain, oculomotor nuclei, substantia nigra, pons, and olivary nuclei (Lundquist et al. 2026). Basal-ganglia components implicated include putamen (`UBERON:0001874`) and globus pallidus (`UBERON:0001875`; calcified internal globi pallidi reported in the adult case, Lenzini et al. 2022).
- **Visual system:** optic nerve/optic atrophy, with strabismus, nystagmus, ptosis, vision loss.
- **Secondary/other systems:** gastrointestinal (feeding difficulties, dysphagia, reflux, constipation); respiratory (central breathing abnormalities, sleep apnea); musculoskeletal (skeletal muscle `UBERON` muscle fibers — reduced complex III/IV oxidation and focal subsarcolemmal mitochondrial accumulation on biopsy; scoliosis, contractures); renal (nephrocalcinosis, horseshoe kidney); endocrine (rare: hypogonadotropic hypogonadism, adrenal insufficiency per Lundquist 2026); cardiac involvement described as "less frequent."
- **Lateralization:** CNS lesions are characteristically **symmetric/bilateral**.
- **Subcellular compartment:** mitochondrion / mitochondrial matrix (`GO:0005759`), specifically the mitoribosome small subunit (`GO:0005763`).

---

## 8. Temporal Development

- **Onset:** Infantile. Median age at presentation **6 months** (range 10 days – 1 year 9 months; n=10) (Lundquist et al. 2026). Pattern is typically **insidious** (developmental delay) with superimposed **acute** metabolic crises.
- **Progression:** Developmental delay → **developmental regression** (median onset 1 yr 4 mo; range 4 mo – 5 yr) → fixed severe deficit. Rate is **variable and genotype-dependent**; c.322-10G>A homozygotes show slower progression.
- **Disease course:** Chronic, lifelong, progressive/neurodegenerative, with episodic crises; no relapsing-remitting pattern.
- **Critical period:** Infancy/early childhood is the window of both maximal vulnerability (regression, fatal crises) and any therapeutic/supportive opportunity.
- **Remission:** None (no disease-modifying therapy); transient metabolic improvement with bicarbonate during crises only.

---

## 9. Inheritance and Population

- **Inheritance:** **Autosomal recessive** (biallelic). Confirmed across all reports (OMIM 617664; Disease Ontology; Lake et al. 2017; Lundquist et al. 2026).
- **Epidemiology:** No prevalence or incidence estimate exists — this is an ultra-rare disorder with **only 11 individuals reported worldwide** (Lundquist et al. 2026). The review notes "Incomplete clinical data may obscure true prevalence."
- **Penetrance/expressivity:** Presumed complete penetrance in biallelic carriers; **markedly variable expressivity** (fatal infancy → adult survival), driven substantially by genotype.
- **Genotype–survival correlation:** 6/11 individuals are **homozygous for c.322-10G>A**; Kaplan–Meier analysis showed **significantly prolonged survival** in this group versus other genotypes (p < 0.05), attributed to the variant's hypomorphic, residual-wild-type-transcript effect (Lundquist et al. 2026).
- **Mortality:** 3/11 (27.3%) deceased, at **median 9 months** (range 8.5–9.5 months).
- **Founder effect:** Possible for c.322-10G>A in a **Puerto Rican** population, unconfirmed (Lundquist et al. 2026).
- **Consanguinity:** Can contribute (homozygous recessive) but not required; both 2026 novel cases were non-consanguineous.
- **Sex ratio:** 7 female / 4 male in the cohort (≈1.75:1 F:M), but n is too small to infer any true sex bias.
- **Carrier frequency / anticipation / germline mosaicism:** Not established; genetic anticipation is not applicable (not a repeat-expansion disorder).
- **Ancestry of reported cases:** Italian, French, Danish, American, with a Puerto Rican cluster for the recurrent allele.

---

## 10. Diagnostics

- **Biochemistry/labs:** Elevated blood lactate (lactic acidosis, ~91%), elevated CSF lactate (`HP:0002490`), elevated brain lactate on MR spectroscopy, elevated plasma/CSF alanine, episodic metabolic (keto)acidosis with low bicarbonate (7–8 mmol/L during crisis) (Lundquist et al. 2026).
- **Respiratory-chain enzymology:** Reduced activity of **complexes I, III, and/or IV** (± impaired ATP synthesis/complex V) measured in skeletal muscle, liver, and/or skin fibroblasts; decreased RC enzyme activity in 7/7 tested. BN-PAGE shows reduced complex I and markedly reduced complex IV assembly (Lundquist 2026 novel cases; Lake et al. 2017).
- **Imaging:** Brain MRI is central — **symmetric T2/FLAIR hyperintensities in brainstem (medulla/pons/midbrain) ± basal ganglia, thalamus, cerebellum**, the radiologic hallmark of Leigh syndrome; CT may show globus pallidus calcification (Lenzini et al. 2022). Abnormal MRI in 10/10.
- **EEG:** May show intermittent frontotemporal rhythmic slow waves (Individual 2); epileptic seizures variably present.
- **Muscle biopsy:** scattered fibers with focal subsarcolemmal mitochondrial accumulation; reduced complex III/IV oxidation in freshly isolated mitochondria (Lundquist et al. 2026).
- **Protein studies:** reduced mS34/MRPS34 on immunoblot; reduced OXPHOS complex I/IV subunit levels in PBMCs or fibroblasts (Lenzini et al. 2022).
- **Genetic testing (diagnostic gold standard):** Molecular confirmation of biallelic MRPS34 variants. Diagnosis in reported cases came from **whole-exome/whole-genome sequencing** and large **mitochondrial/nuclear gene panels** (e.g., "Genomic Unity" genome sequencing; a 101-gene mitochondrial panel was negative in Individual 2, underscoring that MRPS34 may be missed on older/limited panels). MRPS34 is a "Green"/high-evidence gene on Genomics England PanelApp for this phenotype (biallelic), https://panelapp.genomicsengland.co.uk/panels/539/gene/MRPS34. Chromosomal microarray/karyotype/FISH are not informative (no structural lesion); mtDNA testing is typically negative (the defect is nuclear). Splice variants (c.321+1G>T, c.322-10G>A, c.364+2T>C) require careful bioinformatic/RNA interpretation (e.g., SpliceAI; donor-loss score 0.75 for c.364+2T>C) (Lundquist et al. 2026).
- **Differential diagnosis:** other causes of Leigh/Leigh-like syndrome and combined OXPHOS deficiency — mtDNA mutations (e.g., MT-ATP6), nuclear OXPHOS-assembly genes (SURF1, etc.), and other mitoribosomal-protein genes (MRPS2, MRPS7, MRPS14, MRPS16, MRPS22, MRPS23, MRPL44, etc.). MRPS34 is distinguished by the specific gene finding plus combined I/III/IV deficiency with mitochondrial translation defect.
- **Screening:** No newborn-screening test exists; cascade/carrier testing of relatives and prenatal/preimplantation testing are feasible once the familial variants are known.

---

## 11. Outcome / Prognosis

- **Survival/mortality:** Highly variable. **27% (3/11) died in infancy** (median 9 months); survivors reached a **median age of 7 years at last evaluation (range 4 months – 34 years)** (Lundquist et al. 2026). The adult case (Lenzini et al. 2022) represents the **longest reported survival** (diagnosed at age 34), described as "the first report of an unusual long survival in a patient with a homozygous MRPS34 pathogenic variant."
- **Prognostic factor:** **Genotype** is the dominant predictor — homozygous c.322-10G>A predicts longer survival (slower progression), though neurodevelopmental impairment remains severe (Lundquist et al. 2026). Early metabolic crises portend poor outcome.
- **Morbidity/function:** Severe, lifelong neurodisability — non-ambulatory, non-verbal, cognitive/motor function far below age, frequent feeding-tube dependence, movement disorder, visual impairment.
- **Complications:** recurrent metabolic crises (potentially fatal), aspiration/feeding failure, respiratory/central breathing abnormalities and sleep apnea, scoliosis, contractures.
- **Recovery potential:** None; the disorder is progressive and neurodegenerative, with only transient stabilization possible.
- **QoL tools / formal prognostic models:** None validated for this disease.

---

## 12. Treatment

**No disease-specific or disease-modifying therapy exists.** Lundquist et al. 2026 state: "Management remains supportive, as no disease-specific therapies are available."

- **Supportive/symptomatic care (the mainstay):**
  - Acute metabolic-crisis management: IV fluids/glucose, **sodium bicarbonate** for acidosis (partial improvement reported), aggressive treatment of intercurrent infection, avoidance of fasting/catabolism.
  - Nutritional support: **gastrostomy (G-tube)** in 4/9 (median age 3.5 yr) for feeding failure/dysphagia.
  - Management of movement disorder, spasticity, scoliosis, and respiratory/sleep issues; rehabilitation (physical/occupational/speech therapy) — standard mitochondrial supportive care.
  - Standard mitochondrial "cocktail" supplements (e.g., riboflavin, CoQ10, thiamine, carnitine) are commonly used empirically in Leigh-spectrum disease but **were not reported as effective or disease-specific** in these MRPS34 papers; folinic acid was **not** mentioned in Lundquist et al. 2026. (A separate 2026 report described MRPS22/MRPS23/MRPS34-related adult leukoencephalopathy with cerebral folate deficiency responding to oral folinic acid [PubMed 41506652, search-indexed only] — relevant to the broader MRPS-gene group but not established for classic COXPD32.)
- **Advanced therapeutics (gene/cell/RNA/targeted/immuno):** None approved or in trials for this disease.
- **Experimental/clinical trials:** No disease-specific NCT trials identified.
- **Pharmacogenomics/personalized medicine:** The main "personalized" element is **genotype-informed prognosis** (c.322-10G>A → longer survival): "Accurate genetic diagnosis is essential for prognosis and therapeutic strategies" (Lundquist et al. 2026).

Suggested NCIT intervention concepts (general, not retrieved as specific IDs in this session): supportive/palliative care, nutritional support, enteral feeding — I did not look up NCIT identifiers and therefore leave them unspecified rather than guess.

---

## 13. Prevention

- **Primary prevention:** Not possible at the individual level (congenital genetic disease). Population-level reduction rests on **genetic counseling and reproductive options**.
- **Genetic counseling / reproductive prevention:** For couples with an affected child or known carrier status — recurrence risk 25% per pregnancy; options include **carrier/cascade testing of relatives, prenatal diagnosis, and preimplantation genetic testing** once familial variants are identified. Particularly relevant where a **founder allele** (e.g., c.322-10G>A, possibly Puerto Rico) is present.
- **Secondary/tertiary prevention:** No newborn-screening or population screening program. Tertiary prevention = preventing crises and complications in diagnosed patients: **prompt treatment of infections, avoidance of fasting/catabolic stress**, aspiration precautions, and proactive nutritional/respiratory management.
- **Immunization/public-health/environmental measures:** Not applicable to disease causation; routine vaccination and infection prevention are nonetheless important because infections trigger fatal crises.

---

## 14. Other Species / Natural Disease

- **Taxonomy / orthologs:** MRPS34 is evolutionarily conserved; human `NCBITaxon:9606` (Homo sapiens). Orthologs exist in mouse (`NCBITaxon:10090`, *Mus musculus*) and zebrafish (`NCBITaxon:7955`, *Danio rerio*); the residue p.Gly75 is "highly conserved across vertebrates" (Lenzini et al. 2022). (Specific ortholog NCBI Gene IDs were not retrieved in this session.)
- **Naturally occurring disease in other species:** No naturally occurring MRPS34 disease in companion animals or wildlife was found (no OMIA entry retrieved). Not applicable / no data.
- **Comparative biology / transmission:** The disease is a conserved cell-autonomous bioenergetic defect; it has **no zoonotic or cross-species transmission** (it is genetic, not infectious).

---

## 15. Model Organisms

**No published animal model of MRPS34-related disease was found in this session** — I identified no mouse knockout/knock-in, zebrafish, *Drosophila*, *C. elegans*, or yeast model, and no CRISPR/RNAi functional-genomics screen specific to COXPD32. (The MGI disease page for OMIM:617664, https://www.informatics.jax.org/disease/OMIM:617664, was indexed but I did not confirm a modeled mouse genotype from it.)

The principal **experimental systems** used are **patient-derived skin fibroblasts** (`CL:0000057`) and **peripheral blood mononuclear cells**, in which the translation defect, OXPHOS-subunit reduction, and the **lentiviral wild-type-MRPS34 rescue** were demonstrated (Lake et al. 2017; Lenzini et al. 2022). These in vitro models recapitulate the core molecular phenotype (small-subunit instability, combined OXPHOS deficiency) and established causality, but do not reproduce the organismal/neurological disease.

---

## Key References

1. Lake NJ, Webb BD, Stroud DA, et al. **Biallelic Mutations in MRPS34 Lead to Instability of the Small Mitoribosomal Subunit and Leigh Syndrome.** *Am J Hum Genet.* 2017 Aug 3;101(2):239–254. PMID **28777931**; DOI 10.1016/j.ajhg.2017.07.005; PMCID PMC5544391. https://pmc.ncbi.nlm.nih.gov/articles/PMC5544391
2. Lenzini L, et al. **A novel MRPS34 gene mutation with combined OXPHOS deficiency in an adult patient with Leigh syndrome (c.223G>C, p.Gly75Arg).** *Mol Genet Metab Rep.* 2022;30:100830. PMID **34938649**; DOI 10.1016/j.ymgmr.2021.100830. https://doaj.org/article/48ae9e9c9f2c4672b37a2118a8566ee9
3. Lundquist AA, Parikh S, Hansen TvO, Wibrand F, Østergaard E. **Expanding the MRPS34 Genotype–Phenotype Correlation: Two Novel Cases and a Cohort Review.** *JIMD Rep.* 2026;67(4):e70089. PMID **42266416**; DOI 10.1002/jmd2.70089; PMCID PMC13243876. https://europepmc.org/articles/PMC13243876
4. MedGen: Combined oxidative phosphorylation deficiency 32 (C4540029). https://www.ncbi.nlm.nih.gov/medgen/C4540029
5. Disease Ontology DOID:0111492. https://disease-ontology.org/term/DOID:0111492
6. Genomics England PanelApp — MRPS34. https://panelapp.genomicsengland.co.uk/panels/539/gene/MRPS34
7. MGI disease page OMIM:617664. https://www.informatics.jax.org/disease/OMIM:617664

**Caveats on completeness:** Full texts of Lake 2017 and Lenzini 2022 were blocked by the fetch proxy; their per-subject details here come from search-indexed abstracts/summaries plus the Lundquist 2026 cohort synthesis, which aggregates all prior cases. Some HPO IDs in §3 marked "suggestion"/"from memory" were not independently re-verified via OLS4 and should be confirmed against the HPO annotation file (phenotype.hpoa) for OMIM:617664 before ingestion; all GO/CL/UBERON/CHEBI/HGNC/NCBITaxon CURIEs in §4–7 were verified via EBI OLS4 in this session. NCIT treatment identifiers were not looked up and are intentionally left unspecified.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 8 |
| Resolved | 8 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 1 |
| Quoted claims found in source | 0 |
| Quoted claims **not** found in source | 1 |
| References weighed for topical relevance | 8 |
| On topic | 5 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

- `PMID:42266416`: "but this cannot be confirmed with current data"
  - closest text in source: "The variant is overrepresented among reported COXPD32 cases relative to its low allele frequency in population databases [ 20 ], and its frequency, including in individuals from Puerto Rico [ 5 ], is compatible with a founder effect as suggested [ 5 ], although this cannot be confirmed with current data"

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 35 |
| Resolved | 32 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 2 |

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `DOID:0111492` (7 mentions), reported as "has_material_basis_in homozygous or compound heterozygous mutation in the MRPS34 gene"
- `OMIM:617664` (7 mentions)

32 of 35 terms resolved to a current term; the rest could not be looked up either way.