---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-09T19:57:43.118324'
end_time: '2026-12-09T20:04:38.259947'
duration_seconds: 415.14
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: VPS11-Related Dystonia
  mondo_id: MONDO:0030486
  category: Mendelian
  causal_genes: VPS11
  omim_id: OMIM:619637
  synonyms: DYT32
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
  web_search_requests: 7
  num_turns: 19
  total_cost_usd: 1.07492204
  session_id: 08a3b846-8c9f-47d0-8efc-9624c9fed2fd
  stop_reason: end_turn
  permission_denials: 3
  denied_tools:
  - Bash
  tool_calls: 108
  retrieval_calls: 105
  assistant_text_blocks: 2
citation_count: 6
reference_validation:
  total_references: 16
  verified: 11
  not_found: 3
  unverifiable: 2
  confabulation_rate: 0.214
  relevance_assessed: 11
  on_topic: 5
  unresolved_references:
  - DOI:10.1002/ana.26021
  - DOI:10.1016/j.prdoa.2025.100419
  - DOI:10.1093/brain/awab161
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 62
  verified: 60
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 58
  labels_matching: 58
  not_configured: 1
  not_configured_terms:
  - DOID:0060939
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** VPS11-Related Dystonia
- **MONDO ID:** MONDO:0030486 (if available)
- **Causal gene(s):** VPS11
- **OMIM:** OMIM:619637
- **Synonyms:** DYT32
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **VPS11-Related Dystonia** covering all of the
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

Working on it: I'm pulling the main VPS11 dystonia papers (Monfrini 2021, the HOPSAND reviews) and database records before I write the report.

I've gathered enough sources. Writing the report now.

# VPS11-Related Dystonia (DYT32): Disease Knowledge-Base Research Report

**Scope and interpretation.** This report covers **dystonia 32 (DYT32), MONDO:0030486 (dystonia 32), OMIM 619637**. It is caused by **biallelic variants in *VPS11*** (HGNC:14583; NCBI Gene 55823; OMIM gene entry 608549; chromosome 11q23.3). VPS11 is a core subunit shared by the HOPS and CORVET membrane-tethering complexes. Variants in the same gene also cause an allelic, infantile-onset disorder: hypomyelinating leukodystrophy 12, MONDO:0014732 (leukodystrophy, hypomyelinating, 12), OMIM 616683. That disorder is discussed only as context. DYT32 is a different gene and condition from the dominant VPS16 dystonia and the recessive VPS41 dystonia, although all three belong to the HOPS-associated group.

**Evidence base.** The evidence is extremely limited. As of December 2026, only **two published patients** have VPS11-associated dystonia:
- Monfrini et al. 2021, PMID 33452836
- Storck et al. 2026, PMID 41551069

All mechanistic data come from patient fibroblasts (in vitro) or are extrapolated from the leukodystrophy (HLD12) literature and model organisms. Many template fields therefore cannot be filled, and the report says so in each case.

**Source access.** PubMed and PMC web pages could not be fetched directly in this session. Abstracts and full texts came from the Europe PMC REST API, and ontology IDs from EBI OLS4. Quotations are verbatim but short excerpts.

---

## 1. Disease Information

**Overview.** NCBI MedGen (UID 1794239; UMLS C5562029) summarizes OMIM as follows:
- DYT32 is an **autosomal recessive neurologic disorder**.
- Onset is in **adolescence or adulthood**, with slow progression to **generalized dystonia** of the limbs, trunk, neck and larynx, causing dysarthria and dysphagia.
- Brain imaging may show basal ganglia abnormalities.
- Some patients have seizures, and the disease can evolve toward cerebellar ataxia and spastic paraplegia.
- MedGen cites Monfrini et al. 2021 and Storck et al. 2026. ([MedGen 1794239](https://www.ncbi.nlm.nih.gov/medgen/1794239))

OMIM places DYT32 among the **"HOPS-associated neurologic disorders" (HOPSANDs)**, a term proposed by Monfrini et al., Brain 2021 (PMID 33871597): *"We propose to name this group of diseases HOPS-associated neurological disorders (HOPSANDs)… which are mainly characterized by dystonic presentations."*

**Identifiers**

| Resource | ID |
|---|---|
| MONDO | MONDO:0030486 (dystonia 32) |
| OMIM (phenotype) | 619637 |
| OMIM (gene) | 608549 (VPS11) |
| MedGen / UMLS | 1794239 / C5562029 |
| Disease Ontology | DOID:0060939 ([DO](https://disease-ontology.org/term/DOID:0060939)) |
| Orphanet | None found. The MedGen page lists no ORPHA code. |
| ICD-10 / ICD-11 | No specific code. Generic dystonia codes would apply (not verified here). |
| MeSH | No specific descriptor. The parent concept "Dystonia" applies (not verified here). |
| Parent (MedGen) | Inherited dystonia (MedGen 1842468) |

**Synonyms:** Dystonia 32; DYT32; DYT-VPS11; VPS11-related (or VPS11-associated) dystonia; VPS11-associated neurodegeneration (the term proposed by Monfrini et al. 2021).

**Data source type:** Individual-patient case reports (two probands), aggregated into OMIM, MedGen and MONDO. No registry or EHR cohort data exist.

---

## 2. Etiology

**Causal factors**
- The cause is genetic: **biallelic (homozygous or compound heterozygous) missense or in-frame variants in *VPS11***, thought to cause partial loss of HOPS function.
- Monfrini 2021 (PMID 33452836): *"is the probable genetic cause of a novel form of generalized dystonia"*.
- Storck 2026 (PMID 41551069): *"The patient was found to be compound heterozygous for two missense variants in VPS11."*

**Risk factors**
- *Genetic:* Biallelic *VPS11* variants. Parental consanguinity was present in both reported families. In the Monfrini family it was distant and presumed; the family came from a geographically isolated village in Southern Italy. Storck's patient was "born… from a consanguineous union".
- *Environmental:* None established. In the Storck patient, a major acute deterioration (coma, myoclonic status epilepticus, basal ganglia diffusion changes) followed an "undocumented infection". The authors suggest this resembles metabolic decompensation in inborn errors of metabolism, but state that whether it is part of the disease "will require further evidence".
- *Age and sex:* One male (onset at 30) and one female (onset at 12). No sex bias can be inferred.

**Protective factors:** None known, genetic or environmental.

**Gene–environment interactions:** None demonstrated. The infection-triggered decompensation in Storck 2026 is a hypothesis-generating observation only. No CTD or GxE data are specific to VPS11 dystonia.

---

## 3. Phenotypes

Frequencies are counts out of 2 reported patients: P1 is the Monfrini 2021 patient and P2 is the Storck 2026 patient. The MedGen/OMIM clinical synopsis lists: dysphagia, dysarthria, torticollis, limb dystonia, lower-limb hyperreflexia, laryngeal dystonia, T2-hypointense basal ganglia and brain atrophy.

| Phenotype | HPO | Type | Onset / course | Frequency | Notes and QoL impact |
|---|---|---|---|---|---|
| Generalized dystonia | HP:0007325 (Generalized dystonia) | Sign | P1: began at 30 in the left arm and generalized within 5 years. P2: hemidystonia only. | 1/2 generalized | Severe disability in P1. DBS was ineffective. |
| Limb dystonia (first sign in P1) | HP:0002451 (Limb dystonia) | Sign | Adult onset | 1/2 (P1); P2 has hemidystonia | Asymmetric, left > right |
| Hemidystonia | HP:0032005 (Hemidystonia) | Sign | Adolescence and later | 1/2 (P2) | Left-sided |
| Torticollis / cervical dystonia | HP:0000473 (Torticollis) | Sign | Progressive | 2/2 | Botulinum toxin gave slight benefit in P1 |
| Laryngeal dystonia | HP:0012049 (Laryngeal dystonia) | Sign | Progressive | 1/2 | Contributes to anarthria |
| Facial involvement | HP:0012048 (Oromandibular dystonia), suggested; the source says "face" | Sign | — | 1/2 | — |
| Dysarthria, progressing to "complete anarthria" | HP:0001260 (Dysarthria) | Symptom | Progressive | 1/2 | Loss of verbal communication. Prevented neuropsychological testing. |
| Dysphagia | HP:0002015 (Dysphagia) | Symptom | Progressive | 2/2 | Moderate in P1. Aspiration and nutrition risk (inferred). |
| Lower limb hyperreflexia | HP:0002395 (Lower limb hyperreflexia) | Sign | — | 1/2 (P1); P2 has a four-limb pyramidal syndrome | — |
| Spastic paraplegia | HP:0001258 (Spastic paraplegia) | Sign | Present at age 21 in P2 | 1/2 | Phenotype resembling complicated HSP |
| Cerebellar ataxia | No exact HPO match retrieved. Nearest: HP:0002073 (Progressive cerebellar ataxia) | Sign | Adolescence and later | 1/2 | Gait impairment |
| Myoclonus (rest and action, asymmetric) | HP:0001336 (Myoclonus) | Sign | — | 1/2 | — |
| Myoclonic status epilepticus | HP:0032667 (Myoclonic status epilepticus) | Sign/EEG | Acute, after infection | 1/2 | PICU admission and coma |
| Seizure (OMIM synopsis: "some patients") | HP:0001250 (Seizure) | Sign | — | 1/2 (EEG-defined status) | — |
| Paroxysmal exercise-induced gait disturbance | No term looked up | Symptom | Age 12, episodic; remission from 12 to 17 | 1/2 (P2) | Initial presentation |
| T2 hypointense basal ganglia (pallidum, substantia nigra, red nucleus; possible iron) | HP:0012753 (T2 hypointense basal ganglia) | Imaging | — | 1/2 (absent in P2) | — |
| Brain atrophy (basal ganglia predominant) | HP:0012444 (Brain atrophy) | Imaging | — | 1/2 | — |
| Normal early development; cognition not overtly impaired (P1) | — | — | — | — | Formal testing not done |

**Mode and onset terms:** HP:0000007 (Autosomal recessive inheritance); HP:0003581 (Adult onset) for P1. Adolescent onset applies to P2; no exact HPO label was retrieved for it. HP:0003676 (Progressive).

**Quality of life:** No EQ-5D, SF-36 or disease-specific QoL data exist. Qualitatively, P1 progressed to anarthria, moderate dysphagia and severe generalized dystonia by age 40, which implies loss of communication and dependence. P2 had an ICU-level episode and residual ataxia and spastic paraplegia at age 21.

---

## 4. Genetic/Molecular Information

**Causal gene:** *VPS11* (HGNC:14583, "VPS11 core subunit of CORVET and HOPS complexes"; 11q23.3; NCBI Gene 55823), confirmed via [NCBI Gene](https://www.ncbi.nlm.nih.gov/gene/55823). It is the gene for OMIM 608549.

**Reported DYT32 variants**

| Variant | Zygosity | Domain | Population frequency | In silico | Classification | Source |
|---|---|---|---|---|---|---|
| c.136C>T, p.(Pro46Ser) | Homozygous | N-terminal β-propeller (Pro46 highly conserved) | Absent from 1000G and gnomAD (*"novel and absent from public databases"*) | PolyPhen-2 0.495 (possibly damaging); MutationTaster 0.999; CADD 23.4 | Not formally stated in the paper | PMID 33452836 |
| c.2171T>G, p.(Leu724Arg) (maternal) | Compound heterozygous | C-terminal region (exact domain not stated) | Absent from gnomAD v4.1.0 | Several tools predict pathogenic | Likely pathogenic (*"class IV ACMG: PS3 + PM2 + PP3"*, applied to the variant pair) | PMID 41551069 |
| c.2186G>T, p.(Arg729Leu) (paternal) | Compound heterozygous | As above | Absent from gnomAD v4.1.0 | Conflicting predictions | Likely pathogenic (as above) | PMID 41551069 |

- **Transcript:** Neither main text states the reference transcript.
- **ClinVar:** ClinVar records were not retrieved in this session.
- **Variant type:** All DYT32 variants are missense. None are null alleles.
- **Origin:** Germline. The Monfrini variant was confirmed as homozygous in the proband and heterozygous in three healthy siblings, and lies in a large homozygous chr11 region (GRCh37 chr11:117,985,545–123,454,978).

**Allelic HLD12 variants (for genotype–phenotype context)**
- **c.2536T>G, p.(Cys846Gly)** in the C-terminal RING-H2 domain. This is an Ashkenazi Jewish founder variant.
  - Edvardson 2015, PMID 26307567: *"This was shown to be a founder mutation with a carrier frequency of 0.6% in the AJ population."*
  - Zhang 2016, PMID 27120463, reported about 1 in 250.
- **p.Leu387_Gly395del** (in-frame deletion), Hörtnagel 2016, PMID 27473128.

Monfrini et al. propose that *VPS11* causes at least two phenotypes: infantile HLD12 and later-onset VPS11-associated neurodegeneration with dystonia. Storck 2026 concludes that the *"VPS11-associated clinical spectrum encompasses both, a white-matter pathology and dystonia."*

**Functional consequence:** Presumed partial loss of function (hypomorphic). In P1 fibroblasts the VPS11 protein level was slightly *increased*. This argues against simple protein instability and suggests a functional defect, which is inferred. Wild-type VPS11 rescued the phenotype, consistent with loss of function. For the HLD12 C846G variant: *"aberrant ubiquitination and accelerated turnover of VPS11 protein"* and impaired VPS11–VPS18 assembly (PMID 27120463).

**Modifier genes:** None known.

**Epigenetics:** No data.

**Chromosomal abnormalities:** None reported. Storck's trio WGS excluded CNVs and structural variants in dystonia genes.

---

## 5. Environmental Information

- **Environmental factors:** None established. No CTD entries specific to this disease were found.
- **Lifestyle factors:** None known.
- **Infectious agents:** Not causal. Infection may have triggered the acute decompensation in P2: herpes encephalitis was suspected and aciclovir given, but no pathogen was documented (PMID 41551069).

---

## 6. Mechanism / Pathophysiology

### Causal chain

1. **Biallelic hypomorphic *VPS11* missense variants**, in the N-terminal β-propeller (P46S) or the C-terminal region (L724R/R729L), **lead to** impaired VPS11 function. In P1, protein levels were not reduced. *(Human genetic and in vitro evidence.)*
2. Impaired VPS11 **results in** defective tethering and fusion by the **HOPS complex**, GO:0030897 (HOPS complex). The CORVET complex, GO:0033263 (CORVET complex), is possibly also affected, since VPS11 is shared, but this is inferred and not tested. HOPS *"promotes the fusion of late endosomes and autophagosomes with lysosomes"* (PMID 33452836). *(The HOPS-fusion defect is inferred for DYT32 variants. For C846G it was shown in a homologous yeast mutant: "moderate impairment of fusion of the late endosome to the vacuole", PMID 26307567.)*
3. The fusion defect **leads to** impaired **autophagosome–lysosome fusion**, GO:0061909 (autophagosome-lysosome fusion), and **late endosome to lysosome transport**, GO:1902774 (late endosome to lysosome transport). This **results in** accumulation of autophagosomes: increased p62, LC3A and LC3B with normal Beclin-1 in P1 fibroblasts, *"suggesting an accumulation of autophagosomes without autophagy induction"* (PMID 33452836). *(In vitro evidence. Formal flux assays such as bafilomycin were not performed.)*
4. In parallel, defective endolysosomal maturation **leads to** expansion of the lysosomal compartment. In P1 this appeared as increased LAMP1, GBA, GAA and ASAH1, roughly **3–4-fold** higher β-glucocerebrosidase, β-galactosidase and β-hexosaminidase activities, and **2–3-fold** higher plasma-membrane glycohydrolase activity (interpreted as exocytosis of stored vesicles). EM showed **large clear cytoplasmic vacuoles** in P1 fibroblasts, and similar vacuoles in P2 (PMID 41551069). *(In vitro.)* Monfrini et al. regard clear vacuoles as *"the pathological hallmark"* of VPS11-related disease.
5. **Rescue:** *"Transient overexpression of wild-type Vps11 protein in patient fibroblasts significantly improved the pathological phenotype at the protein level"* (PMID 33452836). This supports causality at the cellular level.
6. Lysosomal and autophagic dysfunction in neurons, CL:0000540 (neuron), particularly in basal ganglia circuits, **is hypothesized to lead to** neuronal dysfunction and degeneration. This is consistent with basal-ganglia-predominant atrophy. *(Inferred; no neuropathology exists.)*
   - **Branch A, iron:** The authors speculate that impaired lysosomal iron recycling **leads to** brain iron accumulation, which would explain pallidal, nigral and red-nucleus T2 hypointensity in P1. They caution that *"neuropathological evidence would be necessary to definitively establish the nature of MRI abnormalities"*. *(Speculative.)*
   - **Branch B, metabolic decompensation:** Stress such as infection may cause acute basal ganglia and temporal injury (DWI and FLAIR changes) with myoclonic status epilepticus, as in P2. *(Single observation.)*
   - **Branch C, white matter:** More severe loss of function, as with the C846G variant, **leads to** oligodendrocyte and myelination failure, CL:0000128 (oligodendrocyte), and the HLD12 phenotype. This is shown in zebrafish (PMID 27120463). Milder or hypomorphic variants may spare myelination and present as dystonia; this genotype–phenotype hypothesis is *inferred*.
7. Basal ganglia and cerebellar network dysfunction **results in** dystonia, dysarthria, dysphagia, pyramidal signs, ataxia and myoclonus.

### Checklist detail
- **Pathways:** Endosome–autophagosome–lysosome pathway. A 2025 review groups DYT-VPS11 with other dystonias converging on this pathway: *"growing convergence across multiple distinct forms of the disease onto core biological processes"* (Calakos & Zech, PMID 39467044). Relevant GO processes: GO:0016236 (macroautophagy), GO:0008333 (endosome to lysosome transport), GO:0007040 (lysosome organization), GO:0042144 (vacuole fusion, non-autophagic).
- **Protein dysfunction:** Missense changes in the β-propeller, which mediates protein–protein interactions, are predicted to disrupt HOPS assembly or interactions. No structural studies have been done.
- **Metabolic changes:** Increased lysosomal hydrolase activities. For HLD12, glycosphingolipid storage resembles prosaposin deficiency (PMID 27473128). This has not been shown for DYT32.
- **Immune involvement:** None demonstrated. Immunotherapy given empirically in P2 failed.
- **Omics, single-cell, CRISPR screens:** No disease-specific data.

---

## 7. Anatomical Structures Affected

- **Primary organ:** brain, UBERON:0000955 (brain). The body system is the nervous system.
- **Regions:**
  - basal ganglion, UBERON:0002420 (basal ganglion): P1 atrophy and pallidal T2 hypointensity
  - putamen, UBERON:0001874 (putamen), and caudate nucleus, UBERON:0001873 (caudate nucleus): P2 diffusion hyperintensity
  - striatum, UBERON:0002435 (striatum)
  - cerebellum, UBERON:0002037 (cerebellum): ataxia, inferred clinically
  - Substantia nigra and red nucleus (T2 hypointensity in P1): no UBERON IDs were looked up
- **Effector sites:** neck, UBERON:0000974 (neck); larynx, UBERON:0001737 (larynx); skeletal muscle tissue, UBERON:0001134 (skeletal muscle tissue). These are secondary sites of dystonic contraction, not primary pathology.
- **White matter**, UBERON:0002316 (white matter): affected in allelic HLD12, not in DYT32. P2's initial MRI was unremarkable.
- **Cells:**
  - neuron, CL:0000540 (neuron): presumed
  - medium spiny neuron, CL:1001474 (medium spiny neuron): hypothetical, given striatal involvement; not demonstrated
  - fibroblast, CL:0000057 (fibroblast): the experimental cell type
  - oligodendrocyte, CL:0000128 (oligodendrocyte): relevant to HLD12
- **Subcellular compartments:** GO:0005764 (lysosome); GO:0005770 (late endosome); GO:0005776 (autophagosome); GO:0030897 (HOPS complex).
- **Lateralization:** Asymmetric. P1 was left > right. P2 had left hemidystonia and left-sided myoclonus. MRI changes were symmetric in P1.

---

## 8. Temporal Development

- **Onset:** Adolescent (12 years, P2) to adult (30 years, P1). Onset was insidious: focal limb dystonia in P1, and paroxysmal exercise-induced gait episodes in P2.
- **Progression:**
  - P1: focal onset, generalized within about 5 years, anarthria by age 40.
  - P2: episodic onset, then remission from 12 to 17, then recurrence, an acute infection-associated decompensation with partial recovery, and finally an HSP-like ataxic-spastic phenotype at 21.
- **Course:** Chronic, lifelong and progressive, with possible episodic or stress-triggered exacerbations.
- **Staging:** None defined.
- **Remission:** P2 had a spontaneous 5-year remission of the episodic symptoms and partial recovery after the acute episode. There are no treatment-induced remissions.
- **Critical periods:** Unknown. Intercurrent infection may be a vulnerable period (hypothesis).

---

## 9. Inheritance and Population

- **Inheritance:** Autosomal recessive, HP:0000007 (Autosomal recessive inheritance). Heterozygous siblings and parents were unaffected.
- **Prevalence and incidence:** Unknown. Two patients have been reported worldwide (Italy; the second from a French genomic-medicine program with origin not stated).
- **Penetrance and expressivity:** Unknown. Expressivity appears highly variable: the two patients differ markedly in onset, course and MRI. Across the gene, phenotypes range from infantile HLD12 to adult dystonia.
- **Anticipation, mosaicism:** Not reported or not applicable.
- **Founder effects:** None for DYT32 variants. The founder variant in the allelic HLD12 is C846G in Ashkenazi Jews, with a carrier frequency of 0.6% (PMID 26307567).
- **Consanguinity:** Present in both families.
- **Carrier frequency:** Unknown for DYT32. All three DYT32 variants are absent from gnomAD.
- **Sex ratio:** 1 male and 1 female.

---

## 10. Diagnostics

- **Genetic testing (the diagnostic test):**
  - P1 was diagnosed by WES with homozygosity mapping, NCIT:C101295 (Whole Exome Sequencing).
  - P2 was diagnosed by trio WGS, NCIT:C101294 (Whole Genome Sequencing), within the French PFMG2025 program.
  - *VPS11* is on the Genomics England PanelApp "Early onset dystonia" panel ([PanelApp](https://panelapp.genomicsengland.co.uk/panels/192/gene/VPS11/)); its rating there was not checked.
  - GTR lists one sequence-analysis test and one deletion/duplication test for DYT32 (MedGen).
  - CMA, karyotype, FISH, mtDNA and repeat-expansion testing have no specific role, except to exclude differentials.
- **Imaging:** Brain MRI with T2* or SWI for pallidal, nigral and red-nucleus hypointensity (an NBIA-like pattern), plus basal ganglia atrophy. MRI may be normal early (P2), and acute DWI changes can appear in the putamen and caudate.
- **Electrophysiology:** In P1, neurophysiology was unremarkable. In P2, EEG showed background slowing and then myoclonic status epilepticus.
- **Laboratory:** No specific blood biomarker. CSF was normal apart from elevated tau during decompensation in P2.
- **Research-level cellular tests:** In fibroblasts, EM vacuoles, LC3 and p62 accumulation, LAMP1 increase and raised lysosomal hydrolase activities. Storck used the functional data as PS3 evidence.
- **Omics diagnostics:** None.
- **Clinical criteria:** No formal criteria exist.
- **Differential diagnosis:**
  - Other HOPSANDs: VPS16 dystonia, which is heterozygous with early onset and prominent cervical, bulbar and orofacial dystonia (PMID 32808683); VPS41 dystonia, which is biallelic with infantile-onset generalized dystonia.
  - NBIA disorders, given the pallidal T2 hypointensity. P1 was negative for known NBIA genes.
  - Dopa-responsive dystonia, which P2 was trialed for.
  - Other monogenic generalized dystonias.
  - Complicated hereditary spastic paraplegias, given P2's phenotype.
  - Autoimmune or infectious encephalitis and inborn errors of metabolism, for acute presentations.
  - HLD12, which is infantile with hypomyelination.
- **Screening:** None for this disorder. Cascade carrier testing of relatives is possible once familial variants are known.

---

## 11. Outcome/Prognosis

- **Survival and mortality:** No data. P1 was alive at at least 50 (DBS at age 50). P2 was alive at 21.
- **Morbidity:** Severe in P1, with anarthria, moderate dysphagia and generalized dystonia. Significant in P2, with ataxia, spastic paraplegia, and a prior coma or PICU stay.
- **Complications:** Dysphagia, with aspiration risk (inferred). Myoclonic status epilepticus (P2).
- **Recovery:** P2 recovered partially from the acute episode over months, and the DWI and FLAIR changes regressed by June 2023.
- **Prognostic factors and biomarkers:** Unknown.
- **QoL instruments:** No data.

---

## 12. Treatment

No disease-specific or approved therapy exists. All evidence is anecdotal (n = 2).

| Intervention | NCIT | Outcome |
|---|---|---|
| Levodopa (CHEBI:15765, "L-dopa") | NCIT:C611 (Levodopa) | No benefit in either patient |
| Anticholinergics, e.g. trihexyphenidyl (CHEBI:9720, Trihexyphenidyl). The specific agent was not named in the paper. | NCIT:C61988 (Trihexyphenidyl) | No benefit (P1) |
| Botulinum toxin | NCIT:C82623 (Botulinum Toxin Type A). The paper did not specify serotype A. | *Slight* improvement of neck and left-limb dystonia (P1) |
| Bilateral GPi deep brain stimulation at age 50 | NCIT:C21024 (Deep Brain Stimulation) | *"No significant improvement"* (P1) |
| Aciclovir, empirical immunotherapy and metabolic therapy during decompensation | — | Failed (P2). Details are in the supplement, which was not read. |
| Supportive care: physical therapy, speech and swallow therapy, nutrition | NCIT:C15302 (Physical Therapy). No exact speech-therapy NCIT term was retrieved. | No outcome data. Recommended by general dystonia practice (not sourced specifically). |

- **Gene, RNA, cell and targeted therapy:** None. Reviews suggest the lysosomal and autophagic pathway as a future therapeutic target (Brain 2021, PMID 33871597; Calakos & Zech 2025, PMID 39467044), without disease-specific data.
- **Pharmacogenomics:** None.
- **Clinical trials:** No DYT32 trials identified.
- **Related preclinical work:** A zebrafish study tested pro-myelinating drugs in the vps11 leukoencephalopathy model (Banerjee et al. 2025, *Neurosci Lett* 862:138280, PMID 40456507). This concerns HLD12, not dystonia, and only the title and identifiers were retrieved.

---

## 13. Prevention

- **Primary prevention:** None.
- **Genetic counseling**, NCIT:C15240 (Genetic Counseling): autosomal recessive inheritance means a 25% recurrence risk for sibs of an affected person when both parents are carriers. This is a standard AR calculation, not from a disease-specific source. Consanguinity raises the risk.
- **Reproductive options:** Carrier testing of relatives and prenatal or preimplantation testing are feasible once the familial variants are known. There are no disease-specific guidelines.
- **Population screening:** None for DYT32. For the allelic HLD12, C846G was recommended for the Ashkenazi carrier panel: *"The VPS11 p.Cys846Gly mutation should be added to the AJ carrier screening panel"* (PMID 26307567).
- **Tertiary prevention:** Dysphagia management to prevent aspiration (general practice). Possibly prompt management of infections, given P2's decompensation; this is speculative.
- **Vaccines, prophylaxis, public health:** Not applicable.

---

## 14. Other Species / Natural Disease

- **Naturally occurring disease:** No VPS11-associated disease in animals was found. OMIA was not searched successfully.
- **Orthologs:**
  - Zebrafish *vps11*, Danio rerio, NCBITaxon:7955 (Danio rerio)
  - Yeast *VPS11*, Saccharomyces cerevisiae, NCBITaxon:4932 (Saccharomyces cerevisiae)
  - Mouse and Drosophila orthologs exist (NCBITaxon:10090 (Mus musculus); NCBITaxon:7227 (Drosophila melanogaster)), but their gene IDs were not retrieved here.
- **Conservation:** P46 is highly conserved in mammals (PMID 33452836). C846 lies in an *"evolutionarily conserved cysteine-rich RING-H2 domain"* (PMID 27120463). The HOPS function is conserved from yeast to human.
- **Zoonotic potential:** Not applicable.

---

## 15. Model Organisms

No DYT32-specific model exists, meaning none carry the P46S or L724R/R729L variants or show dystonia.

| Model | Description | Recapitulation | Source |
|---|---|---|---|
| Zebrafish *vps11(plt)* (truncated RING-H2) | *"significant reduction in CNS myelination"* following extensive neuronal death in the hindbrain and midbrain | Models HLD12 (white matter and neurodegeneration), not dystonia | Zhang 2016, PMID 27120463 |
| Zebrafish *vps11(plt)* and *vps11(−/−)* null | Progressive visual and sensorimotor deficits: *"optokinetic response analysis performed at 5dpf indicated that the mutants were significantly visually impaired"*; loss of acoustic startle; faster habituation | Behavioral and neurological phenotype of leukoencephalopathy. Early larval lethality limits study of adult-onset disease. | Banerjee 2022, Sci Rep 12:3511, PMID 35241734 |
| Yeast *vps11* C846G homolog | Moderate impairment of late endosome–vacuole fusion | Mechanistic (HOPS fusion) | Edvardson 2015, PMID 26307567 |
| Patient fibroblasts (P46S; L724R/R729L) | Vacuolation, autophagosome accumulation, lysosomal expansion; rescue with wild-type VPS11 | Cellular phenotype; no neuronal context | PMIDs 33452836, 41551069 |
| Human cells with VPS11 knockdown | *"Reduced VPS11 expression leads to an impaired autophagic activity in human cells"* | Mechanistic | PMID 27120463 |

- **Limitations:** There is no mammalian (mouse) model, no iPSC-derived neuron model, and no model reproducing dystonia, basal ganglia iron, or adult onset.
- **Resources:** ZFIN entry for the Zhang 2016 paper ([ZDB-PUB-160428-3](https://zfin.org/ZDB-PUB-160428-3)).

---

## Key References

1. Monfrini E, et al. *A Novel Homozygous VPS11 Variant May Cause Generalized Dystonia.* Ann Neurol 2021;89(4):834–839. PMID 33452836; PMC8048445; doi:10.1002/ana.26021. Human clinical and in vitro evidence.
2. Storck A, et al. *Confirmation of biallelic VPS11 variants as a cause of complex dystonic syndrome.* Clin Park Relat Disord 2026;14:100419. PMID 41551069; PMC12808586; doi:10.1016/j.prdoa.2025.100419. Human clinical evidence with fibroblast EM.
3. Monfrini E, Zech M, Steel D, Kurian MA, Winkelmann J, Di Fonzo A. *HOPS-associated neurological disorders (HOPSANDs).* Brain 2021;144(9):2610–2615. PMID 33871597; doi:10.1093/brain/awab161. Review.
4. Steel D, Zech M, et al. *Loss-of-Function Variants in HOPS Complex Genes VPS16 and VPS41 Cause Early Onset Dystonia…* Ann Neurol 2020;88(5):867–877. PMID 32808683. Human genetic evidence; covers related HOPSANDs.
5. Edvardson S, et al. *Hypomyelination and developmental delay associated with VPS11 mutation in Ashkenazi-Jewish patients.* J Med Genet 2015;52(11):749–753. PMID 26307567. HLD12; yeast evidence.
6. Zhang J, et al. *A Founder Mutation in VPS11 Causes an Autosomal Recessive Leukoencephalopathy Linked to Autophagic Defects.* PLoS Genet 2016;12(4):e1005848. PMID 27120463. HLD12; cell and zebrafish evidence.
7. Hörtnagel K, et al. *The second report of a new hypomyelinating disease due to a defect in the VPS11 gene discloses a massive lysosomal involvement.* J Inherit Metab Dis 2016;39(6):849–857. PMID 27473128. HLD12 pathology.
8. Banerjee S, et al. *Vision and sensorimotor defects associated with loss of Vps11 function in a zebrafish model of genetic leukoencephalopathy.* Sci Rep 2022;12:3511. PMID 35241734. Model organism.
9. Schreglmann SR, Bhatia KP. *HOPS-Associated Neurological Disorders: Lysosomal Dysfunction as an Emerging Concept Underlying Dystonia.* Mov Disord Clin Pract 2022;9(4):452–453. PMID 35582316. Commentary; no abstract retrieved.
10. Calakos N, Zech M. *Emerging Molecular-Genetic Families in Dystonia: Endosome-Autophagosome-Lysosome and Integrated Stress Response Pathways.* Mov Disord 2025;40(1):7–21. PMID 39467044. Review.
11. NCBI MedGen UID 1794239, Dystonia 32: https://www.ncbi.nlm.nih.gov/medgen/1794239
12. NCBI Gene 55823 (VPS11): https://www.ncbi.nlm.nih.gov/gene/55823
13. Wiley landing page for reference 1: https://onlinelibrary.wiley.com/doi/full/10.1002/ana.26021

**Gaps:** No Orphanet, ICD or MeSH codes specific to DYT32; no ClinVar or gnomAD constraint data retrieved; no epidemiology, natural history, QoL or trial data; no mammalian or iPSC models. With only two cases, every phenotype frequency and prognostic statement is provisional.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 16 |
| Resolved | 11 |
| Unresolved (possible confabulation) | 3 |
| Unverifiable | 2 |
| References weighed for topical relevance | 11 |
| On topic | 5 |
| Off topic | 0 |

### Unresolved references

These identifiers did not resolve to a record and may be fabricated. A lookup that failed for transport reasons is indistinguishable from one that failed because the record does not exist, so spot-check before acting on them:

- `DOI:10.1002/ana.26021` (3 mentions) - Identifier did not resolve to a record
- `DOI:10.1016/j.prdoa.2025.100419` (1 mention) - Identifier did not resolve to a record
- `DOI:10.1093/brain/awab161` (1 mention) - Identifier did not resolve to a record

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 62 |
| Resolved | 60 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 1 |
| Terms whose name was checked | 58 |
| Terms named correctly | 58 |
| Terms named as a **different** term | 0 |

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `DOID:0060939` (3 mentions)

60 of 62 terms resolved to a current term; the rest could not be looked up either way.