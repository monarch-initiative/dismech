---
provider: claude_code
model: claude-haiku-5-5, claude-opus-4-8
cached: false
start_time: '2026-12-24T16:56:18.898534'
end_time: '2026-12-24T17:00:58.489089'
duration_seconds: 279.59
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: CD36 Deficiency
  mondo_id: MONDO:0012031
  category: Mendelian
  causal_genes: CD36
  omim_id: OMIM:608404
  synonyms: BDPLT10; CD36 inherited bleeding disorder, platelet-type; inherited bleeding
    disorder, platelet-type caused by mutation in CD36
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
  web_search_requests: 14
  num_turns: 17
  total_cost_usd: 1.2317019
  session_id: c155fb3e-aeac-449d-b700-0c6683e5102c
  stop_reason: end_turn
  tool_calls: 16
  retrieval_calls: 16
  assistant_text_blocks: 5
citation_count: 36
reference_validation:
  total_references: 16
  verified: 16
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  relevance_assessed: 16
  on_topic: 6
  validator_version: 0.8.0
term_validation:
  total_terms: 5
  verified: 1
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 1
  labels_matching: 1
  not_configured: 3
  not_configured_terms:
  - OMIM:608404
  - MeSH:C564245
  - UMLS:C1842090
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** CD36 Deficiency
- **MONDO ID:** MONDO:0012031 (if available)
- **Causal gene(s):** CD36
- **OMIM:** OMIM:608404
- **Synonyms:** BDPLT10; CD36 inherited bleeding disorder, platelet-type; inherited bleeding disorder, platelet-type caused by mutation in CD36
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **CD36 Deficiency** covering all of the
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

I'll research CD36 Deficiency comprehensively. Let me start with multiple parallel searches to establish the foundations.

Let me gather more on CD36 function/pathophysiology, associations, and model organisms.

Let me look up ontology identifiers, Orphanet/HPO data, FNAIT, and gene/protein details.

Let me get HPO phenotype terms and a few remaining PMIDs, plus confirm the Aitman SHR paper.

I have gathered sufficient sourced material. Writing the report now.

---

# Comprehensive Research Report: CD36 Deficiency (MONDO:0012031)

**Interpretation note:** This report covers CD36 Deficiency, the condition caused by biallelic loss-of-function variants in the **CD36** gene (platelet glycoprotein IV / glycoprotein IIIb / fatty acid translocase / scavenger receptor class B member 3), corresponding to OMIM:608404 and also catalogued as "Platelet-type bleeding disorder 10 (BDPLT10)." The entity spans a hematologic/transfusion-medicine phenotype (the "platelet-type bleeding disorder" framing of the OMIM/MONDO entry) and a broader metabolic/cardiovascular phenotype tied to the same gene. Both are addressed. Confirmed cross-references: MONDO:0012031 = OMIM:608404 = MeSH:C564245 = UMLS:C1842090 ([Pharos](https://pharos.nih.gov/idg/diseases/umls:C1842090); [NORD/MONDO](https://rarediseases.org/mondo-disease/platelet-type-bleeding-disorder-10/)).

A general caveat applies throughout: much of the primary literature is from East Asian (especially Japanese and Chinese) and sub-Saharan African cohorts, uses several incompatible nucleotide-numbering conventions for CD36, and consists largely of case reports, small cohorts, and reviews rather than large trials ([Rac et al. review, 2007](https://doi.org/10.2119/2006-00088.Rac)).

---

## 1. Disease Information

**Overview.** CD36 deficiency is the complete or platelet-restricted absence of surface expression of CD36, a ~88-kDa heavily glycosylated class B scavenger receptor expressed on platelets, monocytes/macrophages, microvascular endothelium, adipocytes, cardiac and skeletal myocytes, and other tissues. The deficiency is clinically heterogeneous: it is frequently asymptomatic, but is clinically important as (a) the molecular basis of the **Nak(a)** platelet alloantigen-negative state, causing platelet transfusion refractoriness (PTR) and fetal/neonatal alloimmune thrombocytopenia (FNAIT); and (b) a model of altered fatty-acid handling linked to insulin resistance, abnormal myocardial fatty-acid imaging, and some cardiomyopathies ([pathophysiology review, PMID 12732446](https://pubmed.ncbi.nlm.nih.gov/12732446/); [KEGG H01108](https://www.kegg.jp/entry/H01108)).

**Key identifiers (retrieved this session).**
- MONDO:0012031 (platelet-type bleeding disorder 10)
- OMIM:608404
- MeSH:C564245
- UMLS:C1842090
- KEGG DISEASE: H01108
- Gene locus: CD36, chromosome 7q21.11 ([MedGen mirror](https://git.lsit.ucsb.edu/publicdata/nih-gov/raw/commit/a3492137cada35c1427e5783c176e4344e6cbb56/www.ncbi.nlm.nih.gov/medgen/C1842090/index.html)) — note one older review gives the band as 7q11.2, so the exact band is cited inconsistently ([Rac et al.](https://doi.org/10.2119/2006-00088.Rac)).
- *Not retrieved this session:* the Orphanet ORPHA number, the ICD-10/ICD-11 code, and the HGNC numeric ID. A NORD page points to an Orphanet summary but the ID did not surface ([rarediseases.org](https://rarediseases.org/?p=267389)). I therefore do not state these to avoid guessing.

**Synonyms/alternative names.** CD36 deficiency; platelet glycoprotein IV (GPIV) deficiency; glycoprotein IIIb deficiency; Nak(a)-negative phenotype; BDPLT10; inherited bleeding disorder, platelet-type, caused by mutation in CD36 ([MedGen/GTR](https://view.ncbi.nlm.nih.gov/gtr/conditions/C1842090); [NORD/MONDO](https://rarediseases.org/mondo-disease/platelet-type-bleeding-disorder-10/)).

**Source type.** The knowledge base here draws from **both** individual-patient data (case reports, pedigrees, platelet-donor registries, PET imaging series) and aggregated disease-level resources (OMIM, MedGen, KEGG, UniProt, reviews). It is not EHR-derived at scale.

**Suggested ontology term:** MONDO:0012031 (platelet-type bleeding disorder 10) — retrieved and confirmed.

---

## 2. Etiology

**Primary cause (genetic).** CD36 deficiency is a Mendelian, autosomal recessive trait caused by homozygous or compound-heterozygous loss-of-function variants in **CD36**; surface deficiency requires biallelic inactivation, while heterozygotes typically retain reduced-but-present expression ([Pharos](https://pharos.nih.gov/idg/diseases/umls:C1842090); [Kashiwagi et al., J Clin Invest 1995, PMC441438](https://pmc.ncbi.nlm.nih.gov/articles/PMC441438)).

**Two molecular/phenotypic subtypes:**
- **Type I:** CD36 absent on *both* platelets and monocytes/macrophages (and broadly on other tissues) — the "whole-body" deficiency state and the one at risk of anti-CD36 alloimmunization.
- **Type II:** CD36 absent on platelets only, with near-normal monocyte/macrophage expression ([KEGG H01108](https://www.kegg.jp/entry/H01108); [Kashiwagi et al. 1995, PMC441438](https://pmc.ncbi.nlm.nih.gov/articles/PMC441438)).

**Genetic risk factors / causal variants.** See Section 4 for variant detail. Key recurrent alleles include the East Asian **c.478C>T (p.Pro90Ser)** and the **c.329_330delAC** frameshift, and the sub-Saharan African nonsense **T1264G (rs3211938)** ([Kashiwagi 1995, PMC441438](https://pmc.ncbi.nlm.nih.gov/articles/PMC441438); [2024 Sci Rep](https://link.springer.com/10.1038/s41598-024-58491-z); [Fry et al., PMID 19403559](https://pubmed.ncbi.nlm.nih.gov/19403559/)).

**Environmental risk factors.** None cause the deficiency itself (it is germline). However, the *clinically significant complications* are triggered by **sensitizing exposures** — pregnancy and transfusion/transplantation — which expose CD36-deficient (type I) individuals to CD36 antigen and induce anti-CD36 (anti-Nak(a)) alloantibodies ([Xu et al., Thromb Haemost 2013](https://www.thieme-connect.de/products/ejournals/pdf/10.1160/TH13-05-0435.pdf)). Diet is a demonstrated modifier of the *metabolic* phenotype in animal models (see Section 15).

**Protective factors.** The African T1264G null allele shows signatures of **positive selection** in the Yoruba (allele frequency ~26%), historically hypothesized to relate to malaria, though a case-control study found **no association with severe malaria phenotypes** (pooled allelic OR ~1.0) ([Fry et al., PMID 19403559](https://pubmed.ncbi.nlm.nih.gov/19403559/)). So a clear protective selective pressure is proposed but unproven.

**Gene–environment interactions.** The two best-supported GxE axes: (1) **antigen exposure × type I genotype → alloimmunization** (transfusion/pregnancy); and (2) **dietary macronutrient composition × CD36 genotype → insulin-resistance phenotype**, where CD36 loss improves insulin responsiveness on high-starch/low-fat diets but predisposes on high-fructose diets ([Hajri/Abumrad, JCI 2001](https://www.jci.org/articles/view/14596)).

---

## 3. Phenotypes

The condition is notable for **frequent subclinical status** — many CD36-deficient individuals are detected only incidentally (platelet donor typing, abnormal cardiac fatty-acid imaging) ([pathophysiology review, PMID 12732446](https://pubmed.ncbi.nlm.nih.gov/12732446/); UniProt summary via [KEGG](https://www.kegg.jp/entry/H01108)).

**Hematologic phenotypes** (MedGen lists the first three as HPO-annotated features of BDPLT10) ([MedGen/GTR](https://view.ncbi.nlm.nih.gov/gtr/conditions/C1842090)):
- **Thrombocytopenia** — reduced circulating platelet count. Type: laboratory/clinical sign. Onset can be congenital when due to alloimmune (FNAIT) mechanisms.
- **Giant platelets / macrothrombocytopenia** — platelets >7 µm (often 10–20 µm). Type: morphologic/laboratory.
- **Prolonged bleeding time** — laboratory abnormality.
- **Abnormal/variable bleeding tendency** — sources explicitly disagree on severity. UniProt describes "macrothrombocytopenia without notable hemostatic problems and bleeding tendency," whereas Disease Ontology and a German clinical guideline describe a *variable* bleeding tendency, and at least one cohort reported "thrombocytopenia and increased bleeding" with a CD36 LoF mutation ([summarized across MedGen, UniProt, DO, and AWMF S2k guideline](https://register.awmf.org/assets/guideline_bkp/086-004tab1_S2k_Therapie-angeborener-thrombozytaerer-Erkrankungen_2020-04.pdf)). **Characterize bleeding as variable, not constant.**

**Transfusion/immune phenotypes (secondary, exposure-dependent):**
- **Platelet transfusion refractoriness (PTR)** from anti-CD36 — because CD36-negative donors are rare, "a CD36 antibody is expected to lead to incompatibility of most (if not all) platelet units crossmatched" ([AOB narrative review](https://aob.amegroups.org/article/view/6611/html)).
- **Fetal/neonatal alloimmune thrombocytopenia (FNAIT)**, up to hydrops fetalis with anemia + thrombocytopenia ([Int J Hematol 2018 case](https://www.aminer.cn/pub/5997a3120cf2e94a31a937e1/); [Xu et al. 2013](https://www.thieme-connect.de/products/ejournals/pdf/10.1160/TH13-05-0435.pdf)).

**Metabolic/cardiac phenotypes (same gene, broader CD36 role):**
- **Abnormal myocardial long-chain fatty-acid uptake** — markedly reduced/absent myocardial accumulation of the palmitate analog **¹²³I-BMIPP** on scintigraphy, a near-constant finding in type I deficiency; onset detectable in adulthood, stable ([PMC2845711](https://pmc.ncbi.nlm.nih.gov/articles/PMC2845711); [PMC4983248](https://pmc.ncbi.nlm.nih.gov/articles/PMC4983248)).
- **Insulin resistance / components of metabolic syndrome** — association reported in humans and strong in rat models; human evidence more variable ([Aitman et al. 1999, PMID 9916795](https://www.nature.com/articles/ng0199_76/email/correspondent/c1/new); [Hajri/Abumrad JCI 2001](https://www.jci.org/articles/view/14596)).
- **Cardiomyopathy (hypertrophic and others)** — human reports link CD36 deficiency to some cardiomyopathies, mechanism inferred from impaired cardiac fatty-acid utilization ([PMC2845711](https://pmc.ncbi.nlm.nih.gov/articles/PMC2845711)). Causality at the individual level is not firmly established.

**Severity/progression/frequency.** Hematologic bleeding: mild/variable, non-progressive. Alloimmune complications: episodic, exposure-triggered, potentially severe (fetal loss, refractory thrombocytopenia). Metabolic/cardiac: chronic, generally subclinical to moderate. Frequency among CD36-deficient individuals is not well quantified per-phenotype in the retrieved sources.

**Quality-of-life impact.** No EQ-5D/SF-36/PROMIS data were retrieved for this disease; QoL impact is not quantified in the literature found. The clearest QoL burdens are reproductive (recurrent fetal loss in sensitized mothers) and transfusion-support difficulty.

**Suggested HPO phenotype labels** (CURIEs *not retrieved* this session — do not code without checking the HPO browser against OMIM:608404): "Thrombocytopenia," "Giant platelets," "Prolonged bleeding time," "Abnormal bleeding." I decline to print HP:####### identifiers I did not look up.

---

## 4. Genetic / Molecular Information

**Causal gene.** CD36 (platelet glycoprotein IV; GPIIIb; FAT/fatty acid translocase; SCARB3), 7q21.11, gene MIM 173510. HGNC:CD36 (numeric ID not retrieved this session).

**Representative pathogenic variants:**

| Variant | Type | Population / note | Source |
|---|---|---|---|
| **c.478C>T, p.Pro90Ser** | missense → post-translational maturation defect; precursor degraded | Most common defect in Japanese; >50% of type I alleles in early series; also central to type II | [Kashiwagi 1995, PMC441438](https://pmc.ncbi.nlm.nih.gov/articles/PMC441438) |
| **c.329_330delAC** | frameshift → premature termination/truncation | East Asian; strongly associated with **type I** (haplotype with 5′ c.-132A>C) | [2024 Sci Rep](https://link.springer.com/10.1038/s41598-024-58491-z); [Int J Hematol 2018 case](https://www.aminer.cn/pub/5997a3120cf2e94a31a937e1/) |
| c.220C>T; c.430-1G>C; c.1006+2T>G | nonsense / splice → truncation | East Asian premature-termination set | [2024 Sci Rep](https://link.springer.com/10.1038/s41598-024-58491-z) |
| 839–841del→insAAAAC | complex indel → frameshift + premature stop | East Asian | [Kashiwagi, Hum Genet 2001](https://link.springer.com/doi/10.1007/s004390100525) |
| **T1264G (p.Tyr→stop region; rs3211938)** | nonsense → NMD | Sub-Saharan African (Yoruba ~26%); gnomAD AF ~0.00458 with 414 homozygotes | [Fry et al., PMID 19403559](https://pubmed.ncbi.nlm.nih.gov/19403559/); [GeneBe](https://genebe.net/variant/hg38/rs3211938) |
| c.1079T>G, p.Leu360Ter | nonsense; disrupts acetyl-LDL binding | French pedigree; gnomAD AF ~0.00017–0.0014 (release-dependent) | [ClinVar 632507](https://https.ncbi.nlm.nih.gov/clinvar/variation/632507) |
| p.Pro191Leu | missense | 84 heterozygotes across 5 ethnic groups, gnomAD global ~0.0297% | [Sci Rep 2019](https://www.nature.com/articles/s41598-019-53388-8.pdf) |

**Numbering caveat:** different authors use different nucleotide-numbering systems for CD36, making variant coordinates ambiguous across papers (e.g., apparent insAC vs delAC discrepancies) ([Rac et al. 2007](https://doi.org/10.2119/2006-00088.Rac)). Variant coordinates above should be re-normalized to a defined reference transcript (e.g., NM_001001548) before database entry.

**ACMG classification.** Truncating variants (c.329_330delAC, c.220C>T, splice c.430-1G>C, c.1006+2T>G) are premature-termination/LoF; several CD36 null alleles are catalogued but, paradoxically, some (e.g., rs3211938) are labeled "likely benign" in variant classifiers because homozygous deficiency is often clinically silent at the population level ([GeneBe](https://genebe.net/variant/hg38/rs3211938); [2024 Sci Rep](https://link.springer.com/10.1038/s41598-024-58491-z)). Formal ClinVar/ClinGen per-variant classifications were not comprehensively retrieved.

**Functional consequence:** loss of function (reduced/absent surface CD36). For p.Pro90Ser the mechanism is a **post-translational maturation/trafficking defect** — the mutant precursor fails to mature and is degraded, rather than a transcription failure ([Kashiwagi 1995, PMC441438](https://pmc.ncbi.nlm.nih.gov/articles/PMC441438)).

**Modifier genes / epigenetics / chromosomal abnormalities.** The East Asian **c.-132A>C** 5′-region variant acts as part of a haplotype associated with type I severity ([2024 Sci Rep](https://link.springer.com/10.1038/s41598-024-58491-z)). The SHR rat allele arose from **unequal recombination of a duplicated ancestral gene** (a structural/copy-number event) ([Aitman et al. 1999, PMID 9916795](https://www.nature.com/articles/ng0199_76/email/correspondent/c1/new)). No human DNA-methylation/histone data specific to this disease were retrieved; the type I vs type II split is thought to reflect allelic/tissue-specific expression rather than classic epigenetic silencing ([Kashiwagi 1995](https://pmc.ncbi.nlm.nih.gov/articles/PMC441438)).

**Origin:** germline (inherited). Somatic/COSMIC involvement is not relevant to this Mendelian trait.

---

## 5. Environmental Information

- **Environmental/occupational toxins, radiation, pollution:** no causal role; the deficiency is genetic.
- **Lifestyle factors:** dietary macronutrient composition modifies the *metabolic* expression (high-fructose vs high-starch; saturated fatty acids disrupt CD36–insulin-receptor interaction) ([Hajri/Abumrad JCI 2001](https://www.jci.org/articles/view/14596); [PMC6014550](https://pmc.ncbi.nlm.nih.gov/articles/PMC6014550)).
- **Infectious agents:** CD36 is a **host receptor** for *Plasmodium falciparum*–infected erythrocyte sequestration (binds CIDRα domains of PfEMP1); this is relevant to the gene's biology and to proposed malaria-driven selection of null alleles, not a cause of the deficiency ([Barnwell et al., JCI 1989](https://www.jci.org/articles/view/114234); [CD36 structure-function review, PMC6386811](https://pmc.ncbi.nlm.nih.gov/articles/PMC6386811)).

---

## 6. Mechanism / Pathophysiology

CD36 is a dimeric, ditopic (two transmembrane domains, large extracellular loop, two short cytoplasmic tails) class B scavenger receptor and multiligand receptor: it binds **thrombospondin-1 (TSP-1), oxidized LDL, long-chain fatty acids, anionic phospholipids, apoptotic cells, and malaria-infected erythrocytes** ([Silverstein & Febbraio, Sci Signal 2009, PMID 19471024](https://pubmed.ncbi.nlm.nih.gov/19471024/)).

### Causal chain A — Hematologic / alloimmune (the OMIM/MONDO "platelet-type bleeding disorder")
1. Biallelic CD36 LoF variant (e.g., p.Pro90Ser maturation defect) **leads to** failure of CD36 precursor to mature → degradation → **absent platelet surface GPIV** ([Kashiwagi 1995](https://pmc.ncbi.nlm.nih.gov/articles/PMC441438)).
2. Loss of platelet CD36 **results in** the Nak(a)-negative phenotype and mild/variable platelet dysfunction and macrothrombocytopenia (mechanism of the morphology change *inferred*, not fully demonstrated) ([MedGen](https://view.ncbi.nlm.nih.gov/gtr/conditions/C1842090)).
3. In **type I** individuals, exposure to CD36 antigen via transfusion/pregnancy **leads to** anti-CD36 (anti-Nak(a)) alloantibody formation ([Xu et al. 2013](https://www.thieme-connect.de/products/ejournals/pdf/10.1160/TH13-05-0435.pdf)).
4. Anti-CD36 IgG binding to CD36+ donor or fetal platelets **results in** Fc-dependent platelet clearance; **IgG subclass influences clearance efficiency and thus severity** ([2025 mechanistic study, summarized](https://aob.amegroups.org/article/view/6611/html)).
5. This **results in** PTR (transfusion) or FNAIT/hydrops (pregnancy) — the clinically dangerous manifestations.

### Causal chain B — Metabolic / cardiac (same gene, broader tissue role)
1. Biallelic CD36 LoF **leads to** absent CD36 on myocytes/adipocytes → **reduced long-chain fatty-acid uptake** (fatty acid translocase function lost) ([Aitman 1999](https://www.nature.com/articles/ng0199_76/email/correspondent/c1/new)).
2. Reduced cardiac FA uptake **results in** absent/low myocardial BMIPP accumulation and a **compensatory switch to glucose (and ketone) utilization** by the heart ([PMC4983248](https://pmc.ncbi.nlm.nih.gov/articles/PMC4983248)).
3. Altered FA handling, modulated by diet and by loss of a CD36–insulin-receptor interaction (disrupted by saturated fatty acids), **leads to** insulin resistance / dyslipidemia in susceptible contexts ([PMC6014550](https://pmc.ncbi.nlm.nih.gov/articles/PMC6014550); [Hajri/Abumrad 2001](https://www.jci.org/articles/view/14596)).
4. Branch: under metabolic stress (fasting, insulin resistance) impaired cardiac energy flexibility **is proposed to** contribute to cardiomyopathy/hypertrophy (*inferred* in humans) ([PMC2845711](https://pmc.ncbi.nlm.nih.gov/articles/PMC2845711); [gatekeeper review, PMID 37882731](https://pubmed.ncbi.nlm.nih.gov/37882731/)).

### Causal chain C — Vascular/immune (receptor biology; relevant to CD36 as a drug target rather than to the deficiency's harm)
- Macrophage CD36 normally mediates **oxLDL uptake → foam-cell formation → atherosclerosis**; Cd36-null macrophages take up oxLDL poorly and develop smaller lesions in atherosclerosis-prone mice. Thus CD36 *deficiency* is, in this axis, atheroprotective in models ([Febbraio JCI 2001, PMC200943](https://pmc.ncbi.nlm.nih.gov/articles/PMC200943); [Silverstein 2009](https://pubmed.ncbi.nlm.nih.gov/19471024/)).
- Endothelial CD36–TSP-1 binding is a **negative regulator of angiogenesis** (triggers endothelial apoptosis); loss would be expected to de-repress angiogenesis (consequence in human deficiency not characterized) ([Silverstein & Febbraio 2009](https://pubmed.ncbi.nlm.nih.gov/19471024/)).

**Upstream vs downstream.** Upstream = CD36 LoF variant and absent surface receptor. Downstream = (A) alloimmunization/clearance, (B) metabolic rewiring/cardiac imaging change, (C) altered oxLDL/TSP-1 handling.

**Cell types involved:** platelets, monocytes/macrophages, microvascular/brain endothelium, adipocytes, cardiomyocytes, skeletal myocytes.

**Suggested ontology terms (labels only; CURIEs not retrieved this session, so not coded):** biological processes — "long-chain fatty acid transport," "receptor-mediated endocytosis of oxidized LDL," "negative regulation of angiogenesis," "platelet clearance / Fc-receptor mediated phagocytosis"; cell types — "platelet," "macrophage," "endothelial cell," "adipocyte," "cardiac muscle cell." I decline to print GO/CL IDs I did not look up.

---

## 7. Anatomical Structures Affected

- **Primary cells/tissues:** platelets (megakaryocyte lineage) and monocytes/macrophages (type I). Hematologic/reticuloendothelial system.
- **Secondary/other systems:** cardiovascular (myocardium — fatty-acid metabolism), adipose and skeletal muscle (metabolism), microvascular and brain endothelium (TSP-1/angiogenesis; malaria sequestration), small-intestinal/oral epithelium and taste (CD36 fat sensing — biology, not clearly a disease manifestation) ([Silverstein & Febbraio 2009, PMID 19471024](https://pubmed.ncbi.nlm.nih.gov/19471024/); [Barnwell 1989](https://www.jci.org/articles/view/114234)).
- **Body systems:** hematologic/immune (primary disease burden); cardiovascular/endocrine-metabolic (secondary).
- **Subcellular:** plasma membrane (receptor localization); for p.Pro90Ser the defect manifests as retention/degradation of the immature precursor in the secretory/degradation pathway (ER/cytoplasm) rather than normal surface trafficking ([Kashiwagi 1995, PMC441438](https://pmc.ncbi.nlm.nih.gov/articles/PMC441438)).
- **Lateralization:** not applicable (systemic cellular trait).

**Suggested ontology terms (labels only; CURIEs not retrieved):** UBERON — "blood," "myocardium," "adipose tissue"; GO cellular component — "plasma membrane." Not coded to avoid guessing.

---

## 8. Temporal Development

- **Onset:** congenital (germline) at the molecular level; detection is usually incidental in adulthood (platelet typing, abnormal cardiac imaging). Alloimmune complications are **exposure-timed** — neonatal (FNAIT) or at any age after transfusion/pregnancy ([Xu et al. 2013](https://www.thieme-connect.de/products/ejournals/pdf/10.1160/TH13-05-0435.pdf)).
- **Progression:** The core deficiency is **stable/non-progressive**. Bleeding tendency is mild/variable and lifelong. Metabolic/cardiac features are chronic and may evolve with age/diet.
- **Course patterns:** alloimmune events are **episodic/exposure-driven**; FNAIT can recur and worsen in successive at-risk pregnancies.
- **Critical windows:** pregnancy (for FNAIT prevention/monitoring) and peri-transfusion periods are the key intervention windows ([Int J Hematol 2018 case](https://www.aminer.cn/pub/5997a3120cf2e94a31a937e1/)).

---

## 9. Inheritance and Population

**Inheritance:** autosomal recessive; surface deficiency requires biallelic LoF. Penetrance for the *hematologic bleeding* phenotype is low/variable (often silent); penetrance for *abnormal cardiac fatty-acid imaging* appears high in type I. Expressivity is variable ([Pharos](https://pharos.nih.gov/idg/diseases/umls:C1842090); [PMC2845711](https://pmc.ncbi.nlm.nih.gov/articles/PMC2845711)).

**Epidemiology (platelet CD36-negative / deficiency prevalence):**
- **Japan:** Type II ~4.0–5.7%; Type I ~0.3–0.56% (Yanai et al. 2000: type I 0.5%, type II 5.7% in 790 subjects; Kashiwagi et al. 2001: 0.3% and 4.0%) ([review via PMID 12031598 search](https://pubmed.ncbi.nlm.nih.gov/12031598/); [JMG 2002](https://jmg.bmj.com/content/39/4/286.full.pdf)).
- **China (South):** type I ~0.5%, type II ~1.3% ([Xu et al. 2013](https://www.thieme-connect.de/products/ejournals/pdf/10.1160/TH13-05-0435.pdf)).
- **Taiwan:** ~4% lack platelet CD36 ([NCT00015639 NIH source](https://clinicaltrials.gov/study/NCT00015639)).
- **African ancestry:** ~2.4% of African Americans lack platelet CD36; sub-Saharan prevalence of CD36-negativity reported as high as ~7.7%; the T1264G null allele reaches ~26% in Yoruba ([NCT00015639](https://clinicaltrials.gov/study/NCT00015639); [AOB review](https://aob.amegroups.org/article/view/6611/html); [Fry et al., PMID 19403559](https://pubmed.ncbi.nlm.nih.gov/19403559/)).
- **Europeans/Caucasians:** rare; anti-CD36 is correspondingly very rare in this group ([AOB review](https://aob.amegroups.org/article/view/6611/html)).

**Founder effects / population distribution:** distinct molecular bases in East Asia (p.Pro90Ser, c.329_330delAC) vs sub-Saharan Africa (T1264G); the African allele shows signatures of positive selection ([Fry et al., PMID 19403559](https://pubmed.ncbi.nlm.nih.gov/19403559/); [JCI 1995](https://pmc.ncbi.nlm.nih.gov/articles/PMC441438)).

**Carrier frequency:** Given type II ~4% in Japan, heterozygote carriage is common in East Asian populations; a single pooled LoF carrier frequency was not retrieved — gnomAD per-variant data vary widely (e.g., rs3211938 AF ~0.0046 with 414 homozygotes globally) ([GeneBe](https://genebe.net/variant/hg38/rs3211938)).

**Sex ratio / age distribution / consanguinity / anticipation / mosaicism:** not specifically quantified in retrieved sources. No repeat-expansion/anticipation mechanism (not applicable). Consanguinity would raise homozygote risk per standard AR genetics but no disease-specific data were retrieved.

---

## 10. Diagnostics

**Platelet/immunohematology (core):**
- **Flow cytometry** for CD36 (FA6-152 or similar anti-CD36) on **platelets and monocytes** to classify type I (both negative) vs type II (platelet-negative, monocyte-positive) — the defining diagnostic test ([Kashiwagi 1995, PMC441438](https://pmc.ncbi.nlm.nih.gov/articles/PMC441438)).
- **Anti-CD36 (anti-Nak(a)) alloantibody detection:** MAIPA (monoclonal antibody immobilization of platelet antigens, with optimized capture clones), **ELISA**, and **SPRCA**; a 2025 preprint recommends **ELISA + SPRCA screening with reflex confirmatory testing** to improve accuracy ([Research Square 2025 preprint](https://assets-eu.researchsquare.com/files/rs-7551923/v1/61dcf74023fd45070942e6dc.html); [AOB review](https://aob.amegroups.org/article/view/6611/html)).
- **Platelet count, bleeding time/PFA, blood film** (thrombocytopenia, giant platelets).

**Cardiac/metabolic adjuncts:**
- **¹²³I-BMIPP myocardial scintigraphy:** absent/markedly reduced cardiac uptake is a hallmark of (type I) CD36 deficiency and historically how many cases were discovered ([PMC2845711](https://pmc.ncbi.nlm.nih.gov/articles/PMC2845711); [PMC4983248](https://pmc.ncbi.nlm.nih.gov/articles/PMC4983248)).

**Genetic testing:** single-gene CD36 sequencing (Sanger or NGS) to confirm biallelic LoF and genotype known recurrent alleles (p.Pro90Ser, c.329_330delAC in East Asians; T1264G in African ancestry). WES/WGS and bleeding-disorder/platelet gene panels can include CD36. CMA/karyotype/FISH/mtDNA/repeat testing are generally not indicated (point-variant AR disease), though the SHR precedent shows copy-number mechanisms are possible ([2024 Sci Rep](https://link.springer.com/10.1038/s41598-024-58491-z); [Aitman 1999](https://www.nature.com/articles/ng0199_76/email/correspondent/c1/new)).

**Differential diagnosis:** other inherited macrothrombocytopenias (e.g., MYH9-related disorders, Bernard-Soulier), immune thrombocytopenia, HLA-mediated PTR (distinguished because anti-CD36 PTR persists despite HLA-matched units), and other causes of FNAIT (anti-HPA-1a). Distinguishing feature: absent platelet CD36 by flow with anti-CD36 alloantibody ([AOB review](https://aob.amegroups.org/article/view/6611/html)).

**Screening:** In high-prevalence populations, CD36 typing of blood/platelet donors enables a registry of CD36-negative donors (e.g., the NIH Japanese-donor identification study); cascade/partner testing is relevant for FNAIT risk ([NCT00015639](https://clinicaltrials.gov/study/NCT00015639)). No newborn-screening program exists for this condition in the sources retrieved.

---

## 11. Outcome / Prognosis

- **Overall prognosis:** generally good; many individuals are asymptomatic lifelong. The deficiency itself does not shorten life in the retrieved literature.
- **Mortality/morbidity:** concentrated in **alloimmune complications** — FNAIT can cause fetal death/hydrops; PTR complicates management of patients needing platelet support ([Int J Hematol 2018 case](https://www.aminer.cn/pub/5997a3120cf2e94a31a937e1/); [AOB review](https://aob.amegroups.org/article/view/6611/html)). Quantitative survival/mortality rates were not available.
- **Complications:** refractory thrombocytopenia, bleeding during alloimmune episodes; recurrent pregnancy loss in sensitized mothers; possible contribution to insulin resistance/cardiomyopathy (uncertain at individual level).
- **Prognostic factors:** type I (vs II) status (alloimmunization risk), prior sensitization, and **anti-CD36 IgG subclass** (influences platelet-clearance severity) ([2025 mechanistic work via AOB review](https://aob.amegroups.org/article/view/6611/html)).
- **Recovery:** alloimmune thrombocytopenia responds to CD36-negative platelet support and immunomodulation; the underlying deficiency is permanent.
- No EQ-5D/SF-36/PROMIS or disability-registry data retrieved.

---

## 12. Treatment

There is **no treatment for the deficiency itself**; management targets complications.

**Transfusion/immune management (PTR & FNAIT):**
- **CD36-negative (antigen-matched) platelets** from registry donors — first-line for anti-CD36 PTR; HLA-matched units alone fail if anti-CD36 is present ([AOB review](https://aob.amegroups.org/article/view/6611/html)).
- **IVIG and rituximab** desensitization: a reported patient with combined anti-CD36 + anti-HLA class I improved — "Desensitization treatment with IVIG and rituximab lowered anti-CD36 and HLA Ab levels, and the CCI of PLT transfusion improved significantly" ([AOB review](https://aob.amegroups.org/article/view/6611/html)).
- **FNAIT:** antenatal maternal IVIG (± steroids) and, in severe fetal anemia/thrombocytopenia, **serial intrauterine transfusion with compatible red cells and CD36-null platelets** ([Int J Hematol 2018 case](https://www.aminer.cn/pub/5997a3120cf2e94a31a937e1/)).

**Metabolic/cardiac:** standard management of insulin resistance/cardiomyopathy if present; CD36 is being explored as a **therapeutic target** in metabolic disease (gatekeeper review), but that concerns inhibiting CD36, not treating deficiency ([PMID 37882731](https://pubmed.ncbi.nlm.nih.gov/37882731/)).

**Advanced therapeutics:** No approved gene/cell/RNA therapy for CD36 deficiency was found. Experimental trials specific to the deficiency were not identified beyond the donor-identification study ([NCT00015639](https://clinicaltrials.gov/study/NCT00015639)).

**Pharmacogenomics / personalized medicine:** the key "personalized" element is **antigen-matched (CD36-negative) donor selection** and genotype-informed FNAIT risk counseling.

**Suggested NCIT labels (CURIEs not retrieved):** "Intravenous Immunoglobulin," "Rituximab," "Platelet Transfusion." Not coded to avoid guessing IDs.

---

## 13. Prevention

- **Primary:** not preventable (germline). The preventable event is **alloimmunization** — minimize unnecessary transfusion and, where feasible, use CD36-compatible products in known CD36-negative individuals ([AOB review](https://aob.amegroups.org/article/view/6611/html)).
- **Secondary (early detection):** donor CD36 typing and CD36-negative donor registries in high-prevalence populations; antibody screening when PTR or FNAIT is suspected — "Testing of anti-Naka antibodies should be considered in FNAIT and PTR suspected cases" ([Xu et al. 2013](https://www.thieme-connect.de/products/ejournals/pdf/10.1160/TH13-05-0435.pdf)).
- **Tertiary:** antenatal IVIG, fetal monitoring, intrauterine transfusion to prevent fetal loss in sensitized pregnancies ([Int J Hematol 2018 case](https://www.aminer.cn/pub/5997a3120cf2e94a31a937e1/)).
- **Genetic counseling:** AR recurrence counseling; FNAIT risk assessment for CD36-negative women and their partners; prenatal/cascade testing where indicated.
- **Immunization / public health / environmental interventions:** not applicable. No vaccine or prophylactic drug exists.

---

## 14. Other Species / Natural Disease

- **Orthologs:** CD36 is evolutionarily conserved; functional orthologs characterized in mouse (Cd36) and rat (Cd36). NCBI Gene/NCBITaxon IDs not retrieved this session, so not coded.
- **Rat — natural/spontaneous model:** The **spontaneously hypertensive rat (SHR)** carries a *natural* Cd36 defect (arising from unequal recombination of a duplicated ancestral gene), causing insulin resistance, defective fatty-acid metabolism, and hypertriglyceridemia — a naturally occurring CD36-deficiency disease model ([Aitman et al., Nat Genet 1999, PMID 9916795](https://www.nature.com/articles/ng0199_76/email/correspondent/c1/new); [Pravenec, Nat Genet 2001](https://www.nature.com/articles/ng0201_156)).
- **Comparative biology:** the rat/mouse models reproduce the **metabolic** axis well (fatty-acid uptake, insulin resistance, atheroprotection) but the **hematologic alloimmune** axis is human/transfusion-specific. Companion-animal (OMIA) natural CD36 disease and zoonotic relevance were not identified in retrieved sources.

---

## 15. Model Organisms

- **Cd36-null mouse (knockout):** >60% reduction in fatty-acid uptake/utilization by heart, oxidative skeletal muscle, and adipose tissue; ~50–80% reduced myocardial BMIPP; fasting hypoglycemia; **diet-dependent insulin phenotype** (improved on high-starch/low-fat; impaired on high-fructose; partial protection against high-fat-diet resistance); reduced macrophage oxLDL uptake and smaller atherosclerotic lesions in atherogenic backgrounds ([Febbraio JCI 2001, PMC200943](https://pmc.ncbi.nlm.nih.gov/articles/PMC200943); [Hajri/Abumrad JCI 2001](https://www.jci.org/articles/view/14596); [PMC4983248](https://pmc.ncbi.nlm.nih.gov/articles/PMC4983248)).
- **SHR rat (spontaneous + transgenic rescue):** natural Cd36 deficiency drives insulin resistance/dyslipidemia; **transgenic Cd36 re-expression ameliorates insulin resistance and lowers serum fatty acids**; short-chain fatty-acid supplementation reverses hyperinsulinemia and cardiac hypertrophy ([Aitman 1999, PMID 9916795](https://www.nature.com/articles/ng0199_76/email/correspondent/c1/new); [Pravenec 2001](https://www.nature.com/articles/ng0201_156)).
- **Malaria chimeric mouse (P. berghei ANKA):** bone-marrow chimeras reveal a **dual role** — hematopoietic CD36 partially protective, non-hematopoietic CD36 associated with experimental cerebral malaria death ([Malaria Journal, PMC1832198](https://pmc.ncbi.nlm.nih.gov/articles/PMC1832198)).

**Phenotype recapitulation:** strong for metabolic/fatty-acid and atherosclerosis endpoints; the human **alloimmune/transfusion** phenotype (anti-CD36, PTR, FNAIT) is **not modeled** in animals. **Limitations:** species differences in diet responses and the absence of the human alloimmunization context. **Resources (databases not individually queried this session):** MGI (mouse), RGD (rat — several CD36 references surfaced at [RGD](https://rgd.mcw.edu/tools/references/references_view.cgi?id=68930)).

---

## Key References (PMIDs confirmed or primary sources retrieved this session)

- Aitman TJ et al. Identification of Cd36 (Fat) as an insulin-resistance gene… *Nat Genet* 1999;21:76–83. **PMID 9916795**.
- Pravenec M et al. Transgenic Cd36 rescue in SHR. *Nat Genet* 2001;27:156–158. [link](https://www.nature.com/articles/ng0201_156)
- Kashiwagi H et al. Molecular basis of CD36 deficiency (478C>T / Pro90Ser). *J Clin Invest* 1995;95:1040–1046. [PMC441438](https://pmc.ncbi.nlm.nih.gov/articles/PMC441438)
- Yamamoto N / Tomiyama Y et al. Pathophysiology of human genetic CD36 deficiency. **PMID 12732446**.
- Genomic heterogeneity of type II CD36 deficiency. **PMID 12031598**.
- Fry AE et al. Positive selection of a CD36 nonsense variant in sub-Saharan Africa; no association with severe malaria. **PMID 19403559**.
- Silverstein RL, Febbraio M. CD36, a scavenger receptor involved in immunity, metabolism, angiogenesis, and behavior. *Sci Signal* 2009. **PMID 19471024**.
- CD36 as a gatekeeper of myocardial lipid metabolism and therapeutic target. **PMID 37882731**.
- Do anti-CD36 antibodies cause only FNAIT? *Br J Haematol* 2023. **PMID 37455425**.
- Xu X et al. CD36 deficiency in South Chinese / anti-Naka risk. *Thromb Haemost* 2013. [link](https://www.thieme-connect.de/products/ejournals/pdf/10.1160/TH13-05-0435.pdf)
- 2024 Sci Rep: genomic/molecular heterogeneity, type I haplotype (c.-132A>C + c.329_330delAC). [link](https://link.springer.com/10.1038/s41598-024-58491-z)
- Barnwell JW et al. CD36 as receptor for P. falciparum-infected erythrocytes. *J Clin Invest* 1989. [link](https://www.jci.org/articles/view/114234)
- Febbraio M et al. Cd36-null mouse / atherosclerosis. *J Clin Invest* 2001. [PMC200943](https://pmc.ncbi.nlm.nih.gov/articles/PMC200943)

---

### Caveats and gaps (not retrieved / uncertain)
- **Ontology CURIEs beyond MONDO:0012031 were not individually verified** this session (HPO HP:#######, GO, CL, UBERON, CHEBI, NCIT, NCBITaxon, HGNC numeric ID, Orphanet ORPHA, ICD codes). Labels are provided; codes should be confirmed in the respective browsers before knowledge-base entry rather than taken from this report.
- Chromosome band is cited as 7q21.11 (MedGen) vs 7q11.2 (older review) — verify.
- Several PMIDs (e.g., Kashiwagi 1995, Yanai 2000) were accessed via PMC/journal records; their numeric PMIDs were not all explicitly confirmed and are cited by PMC/DOI instead.
- Per-phenotype frequencies, QoL metrics, formal penetrance/expressivity figures, sex ratio, and pooled LoF carrier frequency are **not well quantified** in the retrieved literature.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 16 |
| Resolved | 16 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| References weighed for topical relevance | 16 |
| On topic | 6 |
| Off topic | 0 |

All extracted references resolved successfully.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 5 |
| Resolved | 1 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 3 |
| Terms whose name was checked | 1 |
| Terms named correctly | 1 |
| Terms named as a **different** term | 0 |

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `OMIM:608404` (4 mentions)
- `MeSH:C564245` (2 mentions)
- `UMLS:C1842090` (2 mentions)

1 of 5 terms resolved to a current term; the rest could not be looked up either way.