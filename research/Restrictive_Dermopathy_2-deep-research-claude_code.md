---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-18T20:48:22.212989'
end_time: '2026-12-18T20:53:18.019792'
duration_seconds: 295.81
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Restrictive Dermopathy 2
  mondo_id: MONDO:0030781
  category: Genetic
  causal_genes: LMNA
  omim_id: OMIM:619793
  synonyms: RSDM2; restrictive dermopathy 2, lethal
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
  num_turns: 16
  total_cost_usd: 1.081047865
  session_id: dfe040ea-e68e-44be-b88a-36705e5ff706
  stop_reason: end_turn
  permission_denials: 3
  denied_tools:
  - Bash
  tool_calls: 122
  retrieval_calls: 119
  assistant_text_blocks: 2
citation_count: 9
reference_validation:
  total_references: 14
  verified: 14
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 11
  quotes_valid: 10
  quotes_unsupported: 1
  unsupported_quote_references:
  - PMID:15843403
  quotes_not_checkable: 1
  relevance_assessed: 14
  on_topic: 8
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 61
  verified: 57
  not_found: 0
  obsolete: 0
  unverifiable: 2
  confabulation_rate: 0.0
  labels_checked: 44
  labels_matching: 44
  not_configured: 2
  not_configured_terms:
  - DOID:0070370
  - ORPHA:1662
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Restrictive Dermopathy 2
- **MONDO ID:** MONDO:0030781 (if available)
- **Causal gene(s):** LMNA
- **OMIM:** OMIM:619793
- **Synonyms:** RSDM2; restrictive dermopathy 2, lethal
- **Category:** Genetic

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Restrictive Dermopathy 2** covering all of the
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

Gathering sources: OMIM entry, key papers, and ontology IDs.

# Restrictive Dermopathy 2 (RSDM2; MONDO:0030781; OMIM #619793): Disease Characteristics Report

**Scope and caveats.** This report covers the LMNA-associated form, restrictive dermopathy 2 (MONDO:0030781 (restrictive dermopathy 2); OMIM #619793). The causal gene is **LMNA** (HGNC:6636 (lamin A/C); OMIM *150330), on chromosome 1q22. The much more common recessive form, restrictive dermopathy 1 (RSDM1; MONDO:0800042 (restrictive dermopathy 1)), is caused by *ZMPSTE24* (HGNC:12877 (zinc metallopeptidase STE24)). It appears here only where it explains the shared mechanism.

Very few RSDM2 patients have been published: the founding report describes two, plus a handful of LMNA cases described as RD-like. My retrieval had several limits:
- OMIM content came from a mirror, and only part of it was read.
- Some abstracts could be quoted only in short fragments.
- The Orphanet, OMIM and FDA primary pages could not be opened directly.
- Where a claim comes from a summary rather than verbatim text, I say so.

---

## 1. Disease Information

**Overview.** Restrictive dermopathy (RD) is a rare, lethal genodermatosis. It is characterized mainly by:
- intrauterine growth retardation
- tight, rigid skin with erosions
- an early neonatal lethal course

OMIM summarizes it as follows: "Liveborn children usually die within the first week of life" ([OMIM #619793 mirror](https://git.lsit.ucsb.edu/publicdata/nih-gov/raw/branch/main/www.ncbi.nlm.nih.gov/omim/619793); PMID 15317753).

RSDM2 is the autosomal dominant form. It is caused by heterozygous, usually de novo, LMNA mutations that remove all or part of exon 11. These produce a truncated, permanently farnesylated prelamin A. Navarro et al. (2005) state that "RD is either a primary or a secondary laminopathy, caused by dominant de novo LMNA mutations or, more frequently, recessive null ZMPSTE24 mutations, most of which lie in a mutation hotspot within exon 9" (PMID 15843403).

**Identifiers**

| Resource | ID |
|---|---|
| MONDO | MONDO:0030781 (restrictive dermopathy 2). Parent group: MONDO:0031213 (restrictive dermopathy) |
| OMIM | #619793. Phenotypic series PS275210, which also contains RSDM1 #275210 (ZMPSTE24) |
| MedGen / GTR | C5676942 ([MedGen](https://ncbi.nlm.nih.gov/medgen/C5676942)) |
| Disease Ontology | DOID:0070370 ([DO](https://disease-ontology.org/term/DOID:0070370)) |
| Orphanet | ORPHA:1662, "Lethal restrictive dermopathy". This is the umbrella entry, not gene-specific ([PhenoDis mirror](https://iegext02.helmholtz-munich.de/phenodis/disease/show/1141)) |
| ICD-10 | Q82.8 (other specified congenital malformations of skin), as listed by Orphanet-derived sources ([PhenoDis](https://iegext02.helmholtz-munich.de/phenodis/disease/show/1141)) |
| ICD-11 | Not retrieved |
| KEGG | H00663, Restrictive dermopathy ([KEGG](https://www.kegg.jp/entry/H00663)) |
| MeSH | A supplementary concept, "tight skin contracture syndrome, lethal", exists, since PubMed expands the query to it. Its descriptor ID was not retrieved |

**Synonyms:** RSDM2; restrictive dermopathy 2, lethal (OMIM). Umbrella synonyms for RD include tight skin contracture syndrome (lethal) and lethal restrictive dermopathy (PMID 15317753; Orphanet).

**Source type:** All information is aggregated disease-level data from case reports and series, OMIM and Orphanet. There are no EHR-derived data.

---

## 2. Etiology

**Causal factors.** RSDM2 is monogenic. A heterozygous LMNA splice-altering mutation leads to complete or partial skipping of exon 11. Navarro et al. (2004) found that in "2 of 9 patients … heterozygous splicing mutations in the LMNA gene, resulting in the complete or partial loss of exon 11" occurred (OMIM, citing PMID 15317753). The abstract says this produces a truncated prelamin A. In one patient, the mutation was confirmed to be de novo (OMIM).

**Genetic risk factors**
- The only established risk factor is carrying a pathogenic LMNA exon-11 splice variant. Most of these arise de novo (see §4).
- **Related but distinct cases:**
  - Youn et al. (2010) reported an "Autosomal recessive LMNA mutation causing restrictive dermopathy" (PMID 20662858). This letter has no abstract, and the variant was not retrieved.
  - Starke et al. (2013) described a "Progeroid laminopathy with restrictive dermopathy-like features caused by an isodisomic LMNA mutation p.R435C" (homozygous c.1303C>T) (PMID 23804595).
  - Neither of these fits the autosomal dominant RSDM2 definition.

**Environmental risk factors:** None are known. This is a germline genetic disease.

**Protective factors:** None are known in humans.

In the mouse, reducing lamin A/prelamin A dosage is protective. "Zmpste24(-/-)Lmna(+/-) mice were entirely normal" (Fong et al. 2004, PMID 15608054). This is model-organism evidence from the ZMPSTE24-deficiency model, not RSDM2 itself.

**Gene–environment interactions:** No data.

---

## 3. Phenotypes

The phenotypes below come from the OMIM RSDM2 clinical synopsis (retrieved as a summary), the Navarro 2004 abstract (PMID 15317753), and the RD description in Navarro 2014 (PMID 24169522). That paper lists:
- IUGR and fetal hypokinesia deformation sequence as the first signs
- at birth, rigid tight skin with flexural erosions, epidermal hyperkeratosis, microstomia in an open "O" shape, a small pinched nose, microretrognathia, and sparse or absent eyelashes and eyebrows
- bone mineralization defects, thin dysplastic clavicles and generalized arthrogryposis
- early neonatal death, usually from pulmonary insufficiency

No per-phenotype frequencies exist for RSDM2, because n≈2. Frequencies below are qualitative. Onset is prenatal or congenital for all, and severity is severe.

| Phenotype | Type | HPO | Notes / source |
|---|---|---|---|
| Intrauterine growth retardation | Prenatal sign | HP:0001511 (Fetal growth restriction) | Cardinal feature (OMIM; PMID 15317753) |
| Decreased fetal movement / hypokinesia | Prenatal sign | HP:0001558 (Decreased fetal movement); HP:0001989 (Fetal akinesia sequence) | OMIM synopsis; PMID 24169522 |
| Tight, rigid skin | Physical sign | HP:0100679 (Lack of skin elasticity) | Cardinal feature, all cases. HPO has no exact "taut skin" term |
| Skin erosions (flexural) | Sign | HP:0200041 (Skin erosion) | OMIM; PMID 24169522 |
| Prominent superficial vasculature | Sign | HP:0007394 (Prominent superficial blood vessels) | OMIM synopsis |
| Epidermal hyperkeratosis | Histologic | HP:0000962 (Hyperkeratosis) | OMIM; PMID 24169522 |
| Thin dermis, absent elastic fibres | Histologic | HP:0000963 (Thin skin); HP:0034943 (Decreased dermal collagen), the latter tentative | OMIM synopsis |
| Micro/retrognathia | Sign | HP:0000347 (Micrognathia) | OMIM; PMID 24169522 |
| Small, fixed open mouth | Sign | HP:0000160 (Narrow mouth) | PMID 24169522 |
| Beaked or pinched nose | Sign | HP:0000444 (Convex nasal ridge) | OMIM ("beaked nose") |
| Proptosis / exophthalmia | Sign | No HPO term retrieved | OMIM (patient 2) |
| Sparse or absent eyelashes and eyebrows | Sign | HP:0000653 (Sparse eyelashes); HP:0000561 (Absent eyelashes) | PMID 15317753 |
| Hypoplastic, short clavicles | Skeletal | HP:0000894 (Short clavicles) | OMIM; PMID 15317753 |
| Low bone density / mineralization defect | Skeletal | HP:0000938 (Osteopenia); HP:0002703 (Abnormality of skull ossification) | PMID 15317753; PMID 24169522 |
| Joint contractures (hip, knee, elbow, fingers), arthrogryposis | Skeletal | HP:0002804 (Arthrogryposis multiplex congenita); HP:0001371 (Flexion contracture) | OMIM; PMID 24169522 |
| Acro-osteolysis of distal phalanges | Skeletal | No HPO term retrieved | OMIM synopsis |
| Kyphosis | Skeletal | No HPO term retrieved | OMIM synopsis |
| Pulmonary hypoplasia / respiratory distress | Respiratory | HP:0002089 (Pulmonary hypoplasia); HP:0002093 (Respiratory insufficiency) | PMID 15317753; OMIM |
| Feeding problems, rectal prolapse, hernia | GI | Not mapped | OMIM synopsis |
| Early death | Outcome | HP:0003811 (Neonatal death) | OMIM |
| Inheritance | — | HP:0000006 (Autosomal dominant inheritance) | OMIM |

**Quality of life.** There are no QoL instruments or data. The disease is usually fatal in the neonatal period. Survivors have immobility from contractures, respiratory failure, and painful, eroded skin.

---

## 4. Genetic / Molecular Information

**Causal gene:** LMNA (HGNC:6636 (lamin A/C); OMIM 150330; 1q22). LMNA encodes lamins A and C, made by alternative splicing. Only the lamin A isoform is made as a CaaX-terminated prelamin A, so only lamin A depends on ZMPSTE24 cleavage.

**Pathogenic variants reported for RSDM2**

| OMIM allele | Variant | Effect | Evidence |
|---|---|---|---|
| 150330.0022 | c.1824C>T (p.Gly608Gly), the classic HGPS variant | Activates a cryptic donor site in exon 11, causing **partial** exon 11 loss (a 150-nt deletion). The result is progerin (Δ50 prelamin A) | OMIM: the alleles in PMID 15317753 cause "complete or partial loss of exon 11 (150330.0036 and 150330.0022, respectively)". The OMIM text elsewhere identifies .0022 as "the 1824C-T mutation" |
| 150330.0036 | **Inferred:** c.1968+1G>A (IVS11+1G>A), the exon 11 donor splice site | **Complete** exon 11 skipping (OMIM), giving a truncated prelamin A without the ZMPSTE24 cleavage site | The HGVS name was **not** directly verified in OMIM. It is inferred from Moulson et al. 2007 (PMID 17469202), which cites .0036 for its c.1968+1G>A patient |

Moulson et al. (2007) describe "two patients with extraordinarily severe progeria" carrying "c.1968+1G>A; or IVS11+1G>A" and a "novel synonymous coding region mutation (c.1821G>A/p.V607V)." Both increase use of the exon 11 cryptic donor and raise the progerin-to-lamin A ratio above that seen in typical HGPS (PMID 17469202; [PubMed](https://pubmed.ncbi.nlm.nih.gov/17469202/)). This supports a severity continuum: HGPS → neonatal progeria → RSDM2, driven by the dose of farnesylated prelamin A or progerin. That continuum is an interpretive synthesis.

**Classification, frequency, origin**
- ClinVar/ACMG classifications were not retrieved in this session. The c.1824C>T variant is widely regarded as pathogenic for HGPS, but its ClinVar entry was not checked here.
- gnomAD frequencies were not retrieved. These variants are expected to be absent or ultra-rare, given their de novo dominant lethality (inference).
- All reported variants are germline, and at least one was confirmed de novo (OMIM). Somatic mosaicism has not been reported for RSDM2.

**Functional consequence.** The variants act as a dominant gain of toxic function, not haploinsufficiency. A permanently farnesylated, carboxymethylated, truncated prelamin A accumulates at the nuclear lamina. Evidence that LMNA haploinsufficiency itself is benign comes from Lmna+/- rescue of Zmpste24-/- mice (PMID 15608054).

**Other levels**
- Modifier genes: none known.
- Epigenetics: no RSDM2-specific data.
- Chromosomal abnormalities: none. The Starke 2013 RD-like case arose through uniparental isodisomy, but it is recessive and does not fit the RSDM2 definition (PMID 23804595).

---

## 5. Environmental Information

There are no environmental, lifestyle or infectious factors. This section is not applicable.

---

## 6. Mechanism / Pathophysiology

**Causal chain**

1. A heterozygous germline (usually de novo) LMNA splice mutation (c.1968+1G>A or c.1824C>T) **leads to** complete or partial skipping of exon 11 in lamin A transcripts (PMID 15317753; PMID 17469202).
2. Exon 11 loss **results in** a prelamin A that keeps its C-terminal CaaX box but lacks the ZMPSTE24 upstream cleavage site, which lies in the region encoded by exon 11. The protein is farnesylated (GO:0018343 (protein farnesylation)) but cannot undergo the final endoproteolytic step (GO:0016485 (protein processing)). Navarro 2005 notes "Prelamin A accumulation … a shared pathophysiological feature in recessive and dominant RD" (PMID 15843403).
3. The permanently farnesylated, truncated prelamin A **is retained at** the inner nuclear membrane and lamina (GO:0005652 (nuclear lamina); GO:0005637 (nuclear inner membrane)). There it acts dominantly and **disrupts** lamina architecture (GO:0006998 (nuclear envelope organization); GO:0006997 (nucleus organization)). In RD cells, Navarro 2004 showed abnormal nuclear size and shape and mislocalized lamin-associated proteins (PMID 15317753; demonstrated in ZMPSTE24-RD fibroblasts, inferred for LMNA-RD).
4. **Branch (severity determinant):** the more toxic prelamin A relative to mature lamin A, the more severe the phenotype.
   - Complete exon 11 skipping, or higher cryptic-splice use, **leads to** neonatal-lethal RD or severe progeria.
   - Partial use, as in classic HGPS, **leads to** childhood progeria.

   Evidence: PMID 17469202 (progerin dose and severity). Barrowman et al. 2012 add that "Complete loss-of-function alleles are associated with RD, whereas retention of partial, measureable activity results in MAD-B or severe progeria" (PMID 22718200; ZMPSTE24 side of the same axis).
5. Nuclear dysfunction in mesenchymal and epidermal cells, chiefly dermal fibroblasts (CL:0002551 (fibroblast of dermis)), keratinocytes (CL:0000312 (keratinocyte)) and adipocytes (CL:0000136 (adipocyte)), **is inferred to lead to** defective dermal development. Histology shows a thin dermis, absent elastic fibres, poor subcutaneous fat and hyperkeratosis (OMIM synopsis). The exact downstream signalling, such as altered extracellular-matrix gene expression, has **not been demonstrated** for RSDM2. Relevant processes: GO:0030199 (collagen fibril organization); GO:0030216 (keratinocyte differentiation).
6. A rigid, non-distensible skin **leads to** fetal akinesia/hypokinesia deformation sequence. The results are arthrogryposis, micrognathia, a fixed open mouth, pulmonary hypoplasia and possibly polyhydramnios. This is inferred, by analogy with other fetal akinesia sequences, from the clinical description in PMID 24169522.
7. Bone involvement (clavicular hypoplasia, poor skull ossification) **arises in parallel** from the same lamina defect in osteogenic cells. Zmpste24-/- mice show "multiple spontaneous bone fractures" (PMID 12235369).
8. Pulmonary hypoplasia plus a restricted chest wall **leads to** respiratory insufficiency, and that **results in** neonatal death (PMID 24169522; OMIM).

**Checklist notes**
- **Immune and metabolic involvement:** not a primary feature. Zmpste24-deficient mice show adipocyte alterations (PMID 11923874).
- **Therapeutic implication:** farnesylation of prelamin A is required for its toxicity. This is the rationale for FTIs and for statins plus aminobisphosphonates, which extended longevity in Zmpste24-/- mice (PMID 18587406).
- **Omics, single-cell, spatial and CRISPR data:** none specific to RSDM2.
- **Chemicals:** farnesyl diphosphate is the farnesyl donor, CHEBI:17407 (2-trans,6-trans-farnesyl diphosphate).

---

## 7. Anatomical Structures Affected

- **Primary:** skin.
  - UBERON:0002097 (skin of body)
  - UBERON:0002067 (dermis)
  - Epidermis: an exact UBERON term was not retrieved. The retrieved UBERON:0002025 (stratum basale of epidermis) is a layer, not the whole epidermis.
- **Skeleton and joints:**
  - UBERON:0001105 (clavicle bone)
  - UBERON:0003129 (skull)
  - joints, with no generic term retrieved
- **Lungs:** UBERON:0002048 (lung), through pulmonary hypoplasia.
- **Subcutaneous fat:** UBERON:0002190 (subcutaneous adipose tissue), reduced.
- **Prenatal:** UBERON:0001987 (placenta). Placental and umbilical cord anomalies are reported in RD generally, but this was not verified for RSDM2.
- **Cells:** CL:0002551 (fibroblast of dermis), CL:0000312 (keratinocyte), CL:0000136 (adipocyte), CL:0000057 (fibroblast).
- **Subcellular:** GO:0005652 (nuclear lamina), GO:0005637 (nuclear inner membrane).
- **Lateralization:** bilateral and generalized.

---

## 8. Temporal Development

- **Onset:** prenatal. IUGR and reduced fetal movement are usually detectable in the second or third trimester (PMID 24169522). Orphanet lists the onset as "Antenatal, Neonatal" ([PhenoDis](https://iegext02.helmholtz-munich.de/phenodis/disease/show/1141)).
- **Course:** rapidly fatal. Liveborn infants usually die within the first week (OMIM; PMID 15317753). There are no defined stages and no remission.
- **RSDM2 exception:** the OMIM text, as retrieved in summary form, reports that one of Navarro's LMNA patients died at about 6 months and the other was alive at 5 months. This suggests LMNA-RD may be slightly less uniformly lethal than ZMPSTE24-RD. That reading is unverified and should be checked against the full text.
- **Critical period:** the second and third trimester, for prenatal diagnosis and planning of delivery and palliative care.

---

## 9. Inheritance and Population

- **Inheritance:** autosomal dominant, typically de novo (OMIM). The recurrence risk is low but not zero, because parental germline mosaicism is theoretically possible. No germline mosaicism has been reported in the literature retrieved.
- **Penetrance and expressivity:** presumed complete for the RD-causing exon 11 skip. Expressivity follows a spectrum (RD ↔ neonatal progeria ↔ HGPS) according to splice efficiency (PMID 17469202).
- **Anticipation and founder effects:** not applicable or not reported. The recurrent c.1085dupT founder question concerns ZMPSTE24, and Navarro 2014 found no founder effect (PMID 24169522).
- **Consanguinity:** relevant to recessive RSDM1, not to RSDM2.
- **Epidemiology:** Orphanet-derived data list RD overall as about "30 cases" published ([PhenoDis](https://iegext02.helmholtz-munich.de/phenodis/disease/show/1141)). RSDM2 is a small minority: 2 of 9 patients in the founding series (PMID 15317753), and Navarro 2014 found mostly ZMPSTE24 causes (PMID 24169522). Prevalence and incidence are unknown.
- **Sex ratio:** no data. Both of Navarro's LMNA patients were female, per the OMIM summary.
- **Geography and ancestry:** no data.

---

## 10. Diagnostics

**Prenatal ultrasound:** IUGR, reduced fetal movement and fixed joint contractures (fetal akinesia), micrognathia, and possibly polyhydramnios (PMID 24169522, general RD).

**Postnatal clinical picture:** taut, shiny skin with visible vessels and flexural erosions, a fixed "O" mouth, and contractures.

**Radiographs:** thin or hypoplastic clavicles, poorly mineralized skull with wide fontanelles, and thin ribs and long bones (PMID 15317753; OMIM).

**Skin biopsy:**
- hyperkeratotic epidermis
- thin dermis with absent elastic fibres and reduced collagen organization
- flat dermal–epidermal junction
- reduced fat (OMIM synopsis)

**Molecular and cellular tests**
- **Immunoblot or immunofluorescence on fibroblasts:** shows prelamin A accumulation and absence of mature lamin A. Navarro 2005: "In all cases, we find a complete absence of both ZMPSTE24 and mature Lamin A associated with Prelamin A accumulation" (PMID 15843403). In LMNA-RD, a truncated prelamin A or progerin band is expected. Nuclear shape abnormalities can be seen (PMID 15317753).
- **RT-PCR/RNA-seq:** can demonstrate exon 11 skipping. This is a research-level rather than standardized test.

**Genetic testing**
- The recommended path is to sequence ZMPSTE24 first, which explains most cases, then LMNA, with particular attention to exon 11 and its intron 11 donor site (Navarro 2014, PMID 24169522; from a summary, not verbatim).
- Exome or genome sequencing captures both genes. Laminopathy and progeroid panels include LMNA and ZMPSTE24.
- CMA, karyotype, FISH, mtDNA and repeat testing are not indicated.
- Three clinically typical RD cases had no mutation in either gene (PMID 24169522).

**Differential diagnosis**
- RSDM1 (ZMPSTE24; recessive): clinically indistinguishable, so genetic testing decides.
- Neonatal or severe HGPS (MONDO:0008310 (Hutchinson-Gilford progeria syndrome)): these cases survive longer.
- Mandibuloacral dysplasia (MONDO:0016584 (mandibuloacral dysplasia)).
- Other fetal akinesia deformation sequences (Pena–Shokeir) and arthrogryposis syndromes.
- Neu–Laxova syndrome.
- Harlequin ichthyosis and collodion baby, and epidermolysis bullosa (erosions).

**Screening:** no newborn screening exists. Prenatal molecular diagnosis is possible once the family variant is known.

---

## 11. Outcome / Prognosis

- RD is uniformly lethal. "The prognosis is poor with all reported cases resulting in stillbirth or neonatal death" (Ververi 2023, PMID 36876346). RD is "one of the most deleterious laminopathies identified so far in humans" (PMID 15317753).
- The cause of death is respiratory insufficiency from pulmonary hypoplasia and restricted chest movement (PMID 24169522).
- Other complications: skin erosions with infection risk, feeding problems, rectal prolapse and hernias (OMIM synopsis).
- RSDM2 may allow survival of months in some cases. This is OMIM-summary data on n=2 and unverified.
- Prognostic factor (inferred): the degree of exon 11 mis-splicing, that is, the ratio of farnesylated prelamin A to lamin A (PMID 17469202).
- There are no survival statistics, QoL measures or recovery potential to report.

---

## 12. Treatment

**No disease-modifying treatment has been evaluated in RSDM2.**

**Supportive and palliative care**
- Respiratory support with NCIT:C70909 (Mechanical Ventilation).
- Skin and wound care for erosions.
- Nutrition support.
- Pain control.
- Comfort-focused care with NCIT:C15292 (Palliative Therapy).
- Genetic counseling with NCIT:C15240 (Genetic Counseling).

**Lonafarnib (Zokinvy)**
- Lonafarnib is a farnesyltransferase inhibitor: CHEBI:47097 (lonafarnib); NCIT:C1829 (Lonafarnib); class NCIT:C2020 (Farnesyl Transferase Inhibitor).
- It was approved by the FDA on 20 November 2020 for HGPS and for processing-deficient progeroid laminopathies. The qualifying groups are a "heterozygous LMNA mutation with progerin-like protein accumulation" or "homozygous or compound heterozygous ZMPSTE24 mutations" ([DailyMed label](https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=956a142f-35d6-4fe3-8aef-7e4878d275ed); [FDA label](https://www.accessdata.fda.gov/drugsatfda_docs/nda/2020/213969Orig1s000lbl.pdf); [Drugs review](https://link.springer.com/doi/10.1007/s40265-020-01464-z)).
- RSDM2 mechanistically falls within the "heterozygous LMNA, progerin-like accumulation" indication.
- There is **no reported use** in RD neonates, and its applicability is speculative given death in the first week.
- In HGPS, lonafarnib monotherapy "compared with no treatment, was associated with a lower mortality rate" (Gordon 2018, PMID 29710166).

**Experimental (preclinical only)**
- Statins combined with aminobisphosphonates extended longevity in Zmpste24-/- mice (PMID 18587406).
- No RSDM2-specific NCT trials were identified.

**Other categories:** pharmacogenomics, gene therapy, cell therapy and RNA therapy have no RSDM2 data. ASO splice-correction targeting the exon 11 cryptic site has been studied for HGPS, but this was not retrieved here.

---

## 13. Prevention

- **Primary:** not possible for de novo events.
- **Recurrence counseling:** families get recurrence counseling covering a low empiric risk and the possibility of germline mosaicism (inferred).
- **Prenatal testing:** after an affected pregnancy, prenatal molecular diagnosis or preimplantation genetic testing for the known LMNA variant is possible. Navarro 2014 documents prenatal diagnosis in RD families, for ZMPSTE24 (PMID 24169522).
- **Early detection:** prenatal ultrasound for IUGR and akinesia allows planning of delivery and palliative care.
- **Tertiary prevention:** skin infection prevention and respiratory support.
- Vaccination, public-health and behavioral measures are not applicable.

---

## 14. Other Species / Natural Disease

- No naturally occurring RD or LMNA restrictive dermopathy was identified in animals. OMIA was not queried successfully, so this is uncertain.
- Lamins and ZMPSTE24 (the yeast Ste24 homolog) are evolutionarily conserved.
- There is no zoonotic relevance.
- Species involved: NCBITaxon:9606 (Homo sapiens); model species NCBITaxon:10090 (Mus musculus).

---

## 15. Model Organisms

No mouse carrying an RSDM2 LMNA exon-11-skipping allele was retrieved in this session. The models below are the closest mechanistic proxies.

| Model | Key findings | PMID |
|---|---|---|
| Zmpste24-/- mouse (Pendás 2002) | "prelamin A is a specific substrate for Zmpste24"; muscular and adipocyte alterations | 11923874 |
| Zmpste24-/- mouse (Bergo 2002) | "multiple spontaneous bone fractures", muscle weakness, prelamin A processing defect | 12235369 |
| Zmpste24-/- Lmna+/- (Fong 2004) | Rescue: "Zmpste24(-/-)Lmna(+/-) mice were entirely normal", which shows prelamin A dosage toxicity | 15608054 |
| Zmpste24-/- treated with statin plus aminobisphosphonate (Varela 2008) | Extended longevity, a pharmacological proof of concept | 18587406 |
| Lmna knock-in mice making non-farnesylated prelamin A (reviewed in Davies 2011) | "exclusive production of nonfarnesylated prelamin A leads to cardiomyopathy" | 21647293 |
| Patient fibroblasts (in vitro) | Prelamin A accumulation, abnormal nuclear shape, mislocalized lamina partners | 15317753; 15843403 |

**Recapitulation and limitations:**
- Zmpste24-/- mice develop a postnatal progeroid phenotype (bone, muscle, fat). They do not reproduce the fetal tight skin, akinesia sequence and neonatal lethality of human RD.
- They also model the recessive form rather than a dominant LMNA allele.

**Resources:** MGI and IMSR (not queried).

---

## Key references (PMIDs)

- 15317753: Navarro et al., *Hum Mol Genet* 2004. Founding description of LMNA-RD.
- 15843403: Navarro et al., *Hum Mol Genet* 2005.
- 24169522: Navarro et al., *Eur J Hum Genet* 2014 (epub 2013). ZMPSTE24 mutation update and RD review.
- 17469202: Moulson et al., *Hum Mutat* 2007. c.1968+1G>A and c.1821G>A, progerin dose.
- 22718200: Barrowman et al., *Hum Mol Genet* 2012.
- 23804595: Starke et al., *Aging* 2013.
- 20662858: Youn et al., *Clin Genet* 2010.
- 36876346: Ververi et al., *Clin Dysmorphol* 2023.
- 34647350: Scott et al., *Pediatr Dermatol* 2021. States that RD is "caused by mutations in LMNA or ZMPSTE24".
- 18470519: Thill et al., *Arch Gynecol Obstet* 2008.
- Mouse and treatment studies: 11923874, 12235369, 15608054, 18587406, 21647293, 29710166.

**Gaps to check before entering this in the knowledge base:**
- the exact HGVS name of OMIM allele 150330.0036
- the survival ages of Navarro's two LMNA patients
- ClinVar and gnomAD data
- the ICD-11 and MeSH identifiers
- Orphanet prevalence and coding, taken from the primary Orphanet page

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 14 |
| Resolved | 14 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 11 |
| Quoted claims found in source | 10 |
| Quoted claims **not** found in source | 1 |
| Quoted claims with nothing to check against | 1 |
| References weighed for topical relevance | 14 |
| On topic | 8 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:15843403` *(abstract only)*: "Prelamin A accumulation … a shared pathophysiological feature in recessive and dominant RD"
  - closest text in source: "The accumulation of truncated or normal length Prelamin A is, therefore, a shared pathophysiological feature in recessive and dominant RD"

### Quotes that could not be checked

There was no text to compare these against, so they are neither confirmed nor contradicted:

- `DOI:10.1007/s40265-020-01464-z`: "homozygous or compound heterozygous ZMPSTE24 mutations"
  - Reference resolved but exposes no abstract or full text to search

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 61 |
| Resolved | 57 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 2 |
| Not in the configured ontologies | 2 |
| Terms whose name was checked | 44 |
| Terms named correctly | 44 |
| Terms named as a **different** term | 0 |

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `DOID:0070370` (3 mentions)
- `ORPHA:1662` (1 mention)

57 of 61 terms resolved to a current term; the rest could not be looked up either way.