---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-16T17:42:23.309916'
end_time: '2026-12-16T17:46:04.307391'
duration_seconds: 221.0
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: CD8A Deficiency
  mondo_id: MONDO:0012161
  category: Mendelian
  causal_genes: CD8A
  omim_id: OMIM:608957
  synonyms: familial CD8 deficiency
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
  web_search_requests: 4
  num_turns: 12
  total_cost_usd: 0.836101305
  session_id: fa2fc728-b54f-47cc-8cdd-3dca8db75632
  stop_reason: end_turn
  permission_denials: 3
  denied_tools:
  - Bash
  tool_calls: 54
  retrieval_calls: 51
  assistant_text_blocks: 1
citation_count: 11
reference_validation:
  total_references: 12
  verified: 9
  not_found: 3
  unverifiable: 0
  confabulation_rate: 0.25
  relevance_assessed: 9
  on_topic: 7
  unresolved_references:
  - DOI:10.1007/s10875-015-0213-x
  - DOI:10.1016/0092-8674(91)90462-8
  - DOI:10.3324/haematol.2011.041301
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 30
  verified: 26
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 26
  labels_matching: 26
  not_configured: 3
  not_configured_terms:
  - OMIM:608957
  - DOID:0061082
  - MGI:88346
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** CD8A Deficiency
- **MONDO ID:** MONDO:0012161 (if available)
- **Causal gene(s):** CD8A
- **OMIM:** OMIM:608957
- **Synonyms:** familial CD8 deficiency
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **CD8A Deficiency** covering all of the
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

# CD8A deficiency (familial CD8 deficiency): research report for a disease knowledge base entry

**Scope:** This report covers the disease with MONDO:0012161 and OMIM:608957. Its causal gene is **CD8A** (HGNC:1706, "CD8 subunit alpha"; NCBI Gene 925). I left out conditions that only resemble it, such as TAP or ZAP-70 deficiency and other causes of low CD8 counts, except where they are needed for differential diagnosis.

**How the sources were retrieved:**
- PubMed article pages were blocked by a browser check, so abstract content came through Europe PMC, PubMed search-result snippets, JCI and MDPI pages, and web search.
- Some Europe PMC abstracts could only be retrieved in paraphrase. Verbatim quotes are given only where the exact text was retrieved.
- I did not query ClinVar, gnomAD, Orphanet or ICD directly. Wherever a section depends on them, I say so.
- Ontology IDs were checked against the OLS4 API and the HGNC REST service.

---

## 1. Disease information

**Overview.** Familial CD8 deficiency is a very rare autosomal recessive T-cell immunodeficiency caused by biallelic loss-of-function variants in **CD8A**. Its features are:
- an almost complete absence of CD8+ T cells in the blood;
- an expanded population of CD3+ TCRαβ+ CD4−CD8− ("double-negative") T cells;
- in symptomatic people, recurrent sino-pulmonary bacterial infections that can progress to bronchiectasis.

It was first described in a consanguineous Spanish Gypsy (Roma) family ([de la Calle-Martin et al., J Clin Invest 2001, PMID 11435463](https://pubmed.ncbi.nlm.nih.gov/11435463/); [JCI full text](https://www.jci.org/articles/view/10993)).

Verbatim quote from the abstract: *"A 25-year-old man, from a consanguineous family, with recurrent bacterial infections and total absence of CD8+ cells, was studied. Ab deficiencies and ZAP-70 and TAP defects were ruled out."*

**Identifiers**

| Resource | Identifier |
|---|---|
| MONDO | MONDO:0012161 (susceptibility to respiratory infections associated with CD8alpha chain mutation). "Familial CD8 deficiency" is an exact synonym (OLS4). |
| OMIM | 608957 ([LOVD Disease #02805](https://databases.lovd.nl/shared/diseases/02805); [MGI disease page](https://www.informatics.jax.org/disease/OMIM:608957)) |
| Disease Ontology | DOID:0061082, "immunodeficiency 116", according to a web summary. I did not check it directly. |
| OMIM allelic variant | 186910.0001 (G90S, equivalent to G111S) ([PhenoDis](https://iegext02.helmholtz-munich.de/phenodis/disease/show/1246)) |
| Orphanet / ICD-10 / ICD-11 / MeSH | Not retrieved in this session. No disease-specific MeSH heading is known to exist. |

**Synonyms:** familial CD8 deficiency; CD8 deficiency, familial; CD8α deficiency; susceptibility to respiratory infections associated with CD8alpha chain mutation; immunodeficiency 116 (DOID).

**Source type.** All knowledge comes from individual case reports and family studies (human clinical evidence). There are no registries or EHR cohorts.

---

## 2. Etiology

**Causal factor.** The disease is caused by homozygous germline loss-of-function variants in CD8A (2p). Two variants have been reported:
1. **c.331G>A, p.Gly111Ser.** The 2001 paper numbered it gly90→ser (mature-protein numbering). It lies in the immunoglobulin (V-like) domain of CD8α ([PMID 11435463](https://pubmed.ncbi.nlm.nih.gov/11435463/); [PMID 17658607](https://pubmed.ncbi.nlm.nih.gov/17658607/)).
2. **NM_001768.7:c.319C>T, p.Arg107Ter.** This is a nonsense variant at GRCh38 chr2:86790412G>A, homozygous in a Saudi child ([Asseri et al., Healthcare (Basel) 2026, PMID 41975971](https://www.mdpi.com/2227-9032/14/7/969)).

**Genetic risk factors**
- Parental consanguinity was present in every reported family.
- Ancestry is a risk factor: p.Gly111Ser is a founder allele in Spanish Roma. Mancebo et al. screened 1,127 controls and found the variant only in Spanish Gypsy individuals, at a carrier rate of 0.4% ([PMID 17658607](https://pubmed.ncbi.nlm.nih.gov/17658607/)).
- A Portuguese patient also carried p.Gly111Ser ([PMID 26563160](https://pubmed.ncbi.nlm.nih.gov/26563160/), as tabulated in PMID 41975971).

**Environmental risk factors.** None are known. The pathogens behind the infections are discussed in Section 5.

**Protective factors.** None have been identified. The genotype itself is not enough to cause illness: two homozygous sisters in the index family had no symptoms when reported ([PMID 11435463](https://pubmed.ncbi.nlm.nih.gov/11435463/)). This suggests unidentified modifiers, possibly genetic, environmental or exposure-related. The cause has not been established.

**Gene–environment interactions.** None have been documented. CTD and GWAS data have no disease-specific entries. The gap between affected and unaffected homozygous siblings is consistent with, but does not prove, a role for infectious exposure history.

---

## 3. Phenotypes

The cohort is very small: about 6 genotyped individuals, 4 of them symptomatic ([PMID 41975971](https://www.mdpi.com/2227-9032/14/7/969) literature table). Frequencies are therefore given as counts.

| Phenotype | Suggested HPO term | Type | Onset / course | Frequency | Sources |
|---|---|---|---|---|---|
| Near-absent blood CD8+ T cells | HP:0005415 (Decreased total CD8+ T cell proportion) | Lab | Congenital; stable | 6/6 genotyped | 11435463; 41975971 |
| Expanded CD3+TCRαβ+CD4−CD8− T cells | No exact HPO term found | Lab | Congenital | All studied (3/3 in the index family; 29.5% of lymphocytes in the 2026 case) | 11435463; 21546492; 41975971 |
| Relative or absolute increase in CD4+ T cells | HP:0032219 (Increased total CD4+ T cell proportion). This is the closest term and was not stated by the authors. | Lab | — | Variable | 41975971 (CD4 44.1%) |
| Recurrent respiratory infections | HP:0002205 (Recurrent respiratory infections) | Sign/symptom | Childhood onset (2026 case: symptoms by age 5); chronic | 4/4 symptomatic | 17658607; 26563160; 41975971 |
| Recurrent bacterial infections | HP:0002718 (Recurrent bacterial infections) | Sign | Chronic | Index case; *H. influenzae* in the 2026 case | 11435463; 41975971 |
| Chronic or recurrent sinusitis | HP:0011108 (Recurrent sinusitis) | Sign | Chronic | ≥3/4 | 41975971 table |
| Bronchiectasis | HP:0002110 (Bronchiectasis) | Sign (imaging) | Progressive | 3/4 (index, French/Portuguese, Saudi) | 41975971 table |
| Chronic obstructive lung disease leading to respiratory failure | HP:0006510 (Chronic pulmonary obstruction) | Sign | Progressive; fatal in the index case at age 33 | 1/4 | 41975971 table (secondary) |
| Recurrent otitis media | HP:0000403 (Recurrent otitis media) | Sign | — | Not well documented. Listed only as a candidate term. | — |
| Failure to thrive or low growth percentiles | Not looked up | Sign | Childhood | 1–2/4 | 41975971 table |
| Asthma-like presentation (chronic wet cough, "uncontrolled asthma") | Not looked up | Symptom | Childhood | 1/4 | 41975971 |
| Normal immunoglobulin levels and normal NK cells | — | Lab (pertinent negatives) | — | Reported in the 2026 case (NK 17%) | 41975971 |

**Clinical summaries from the reports**
- **Severity varies widely.** It ranges from no symptoms (the two homozygous sisters) to fatal chronic lung disease. Verbatim quote from the 2001 abstract: *"Sequence analysis detected a homozygous missense mutation in the immunoglobulin domain of the CD8α molecule in three out of ten family members studied."* Only the index patient had symptoms.
- **Spanish Gypsy woman, aged 16–18** (reports disagree on age): repeated respiratory infections from childhood, with lung parenchyma preserved ([PMID 17658607](https://pubmed.ncbi.nlm.nih.gov/17658607/)).
- **French report, 14-year-old boy of Portuguese origin** ([Dumontet et al. 2015, PMID 26563160](https://doi.org/10.1007/s10875-015-0213-x)): the authors concluded that CD8 deficiency increases susceptibility to recurrent respiratory infections while TCR-mediated T-cell proliferation stays intact.

**Quality of life.** No EQ-5D, SF-36 or other quality-of-life data exist. Chronic suppurative lung disease, repeated hospital stays (7 admissions in 2 years in the 2026 case) and progressive bronchiectasis are the main burdens.

---

## 4. Genetic and molecular information

- **Gene:** CD8A, HGNC:1706; NCBI Gene 925; OMIM gene 186910. It encodes the CD8α chain, a type I transmembrane glycoprotein with an Ig V-like ectodomain. On T cells it forms CD8αβ heterodimers and on some cells CD8αα homodimers. The cytoplasmic tail binds the kinase LCK and acts as a coreceptor for MHC class I. GO:0042288 (MHC class I protein binding) is the relevant function term.
- **Variants:**

| Variant | Type | Classification | Population data | Consequence |
|---|---|---|---|---|
| c.331G>A, p.Gly111Ser (= Gly90Ser) | Missense in the Ig domain | Pathogenic, per literature tabulation. I did not check ClinVar. | Carrier rate 0.4% in Spanish Roma; absent in non-Roma controls (n = 1,127 screened) | Loss of function. The mutant protein is retained in the cytoplasm and absent from the cell surface ([Bernardo et al., Haematologica 2011, PMID 21546492](https://haematologica.org/article/view/6047)). |
| c.319C>T, p.Arg107Ter | Nonsense | Likely pathogenic (ACMG/AMP, per the authors) | Novel; gnomAD frequency not reported | Predicted loss of function (truncation, or nonsense-mediated decay) |

- **Origin:** germline, homozygous, in every case.
- **Founder effect:** Verbatim quote from Mancebo et al. 2008 ([PMID 17658607](https://pubmed.ncbi.nlm.nih.gov/17658607/)): *"Analysis of microsatellite markers flanking the CD8A mutated gene revealed a shared polymorphic haplotype suggesting a common founder for p.Gly111Ser mutation that causes CD8 deficiency in the Spanish Gypsy population."*
- **Modifier genes:** none identified.
- **Epigenetics:** no disease-specific data.
- **Chromosomal abnormalities:** none reported.
- **Other CD8A associations:** CD8A polymorphisms have been linked to severity of chronic rhinosinusitis (PMID 23640800, title only retrieved). This is a separate, non-Mendelian association.

---

## 5. Environmental information

- There are no toxic, occupational or lifestyle causes.
- **Infectious agents:** these are consequences of the disease, not its cause.
  - *Haemophilus influenzae* was cultured from the 2026 patient (NCBITaxon not looked up) ([PMID 41975971](https://www.mdpi.com/2227-9032/14/7/969)).
  - Earlier reports describe recurrent bacterial respiratory infections without consistently naming organisms.
- Notably, patients have not shown the severe viral susceptibility that might be expected from losing CD8+ cytotoxic T cells. Bernardo et al. ([PMID 21546492](https://haematologica.org/article/view/6047)) attribute this to compensation by double-negative cytotoxic T cells.

---

## 6. Mechanism and pathophysiology

### Causal chain

1. **Initiating lesion:** a homozygous CD8A loss-of-function variant, either p.Gly111Ser in the Ig domain or p.Arg107Ter. *(Demonstrated in humans.)*
2. **Loss of surface CD8α.** For p.Gly111Ser, the mutant CD8α is retained intracellularly. Transfected 293T cells show cytoplasmic retention, consistent with misfolding in the secretory pathway, GO:0005783 (endoplasmic reticulum). The protein therefore fails to reach GO:0005886 (plasma membrane). *(Retention demonstrated in vitro, PMID 21546492. That it happens in the ER is inferred.)* For p.Arg107Ter, absent or truncated protein is *inferred*.
3. **No CD8αα or CD8αβ coreceptor.** Without it, thymocytes cannot bind MHC class I or recruit LCK during TCR engagement. This impairs GO:0043368 (positive T cell selection) and GO:0043374 (CD8-positive, alpha-beta T cell differentiation). *(Inferred from human phenotype; demonstrated in Cd8a-knockout mice. Fung-Leung et al., Cell 1991; DOI 10.1016/0092-8674(91)90462-8; PMID not retrieved.)*
4. **Near-complete absence of conventional CL:0000625 (CD8-positive, alpha-beta T cell) in the periphery.** *(Demonstrated in humans.)*
5. **Branch A, compensation:** MHC class I-restricted T cells develop without the coreceptor and expand as CD3+TCRαβ+CD4−CD8− cells. These are mostly effector or effector-memory cells, with few naive cells, low TREC levels and a skewed TCR Vβ repertoire. They have mildly reduced cytotoxicity and proliferation ([PMID 21546492](https://haematologica.org/article/view/6047)). This partly preserves antiviral and cytotoxic immunity. *(Demonstrated ex vivo, human.)*
   **Branch B, residual defect:** the loss of CD8 co-engagement leads to suboptimal class I-restricted cytotoxic surveillance of respiratory epithelium. *(The mechanism is inferred, not proven.)*
6. **Recurrent bacterial sino-pulmonary infections,** despite normal antibodies and NK cells. *(Human clinical observation. Why the infections are mainly bacterial is unexplained.)*
7. **Chronic airway infection and inflammation lead to bronchiectasis, chronic sinusitis and chronic suppurative lung disease.** In severe cases this ends in respiratory failure (the index patient died aged 33, per PMID 41975971's table). *(Observed clinically. The tissue-damage step follows the general pathogenesis of bronchiectasis and was not studied specifically.)*
8. **Modifier branch:** some homozygous individuals remain asymptomatic. This points to incomplete penetrance of the clinical phenotype, but not of the immunophenotype. *(Observed.)*

### Mechanism checklist

- **Pathways:** GO:0050852 (T cell receptor signaling pathway), through loss of coreceptor-LCK recruitment. TCR-mediated proliferation is preserved in vitro ([PMID 26563160](https://pubmed.ncbi.nlm.nih.gov/26563160/)), which suggests the main defect is in thymic selection and antigen sensitivity rather than in proximal signaling machinery.
- **Cell types:**
  - CL:0000625 (CD8-positive, alpha-beta T cell): absent.
  - CL:0002489 (double negative thymocyte): a thymocyte term, listed only as a related developmental stage. The expanded peripheral double-negative αβ T cells have no confirmed CL term.
  - CL:0000623 (natural killer cell): preserved. NK cells normally express CD8αα, but this expression is lost in patients. This last point is inferred and was not shown in the retrieved texts.
- **Metabolic changes, lipidomics, metabolomics, spatial omics, single-cell data, CRISPR screens:** no data available.
- **Transcriptomics:** none. Repertoire skewing and low TREC levels are the main molecular findings (PMID 21546492).

---

## 7. Anatomical structures affected

- **Primary site:** the immune system. UBERON:0002370 (thymus) is the site of the developmental defect (inferred); UBERON:0000178 (blood) is where the defect is detected.
- **Secondary sites:** respiratory tract, including UBERON:0002048 (lung), UBERON:0002185 (bronchus) and the paranasal sinuses (maxillary mucosal thickening; UBERON term not looked up).
- **Cells:** see Section 6.
- **Subcellular:** GO:0005886 (plasma membrane), where CD8α is absent, and GO:0005783 (endoplasmic reticulum), where it is likely retained (inferred).
- **Laterality:** bronchiectasis was bilateral, cylindrical in the 2026 case.

---

## 8. Temporal development

- **Onset:** the immunophenotype is congenital. Infections begin in childhood (2026 case: chronic cough and "asthma" diagnosed at 5; Spanish woman: infections from childhood). The index case was recognized at 25.
- **Course:** chronic and lifelong. Lung damage is progressive when infections go uncontrolled.
- **Remission:** no spontaneous remission is reported. The 2015 patient improved on IVIG ([PMID 41975971](https://www.mdpi.com/2227-9032/14/7/969) table; secondary report).
- **Critical period:** early diagnosis in childhood, before bronchiectasis forms, is the window for prevention (Asseri et al. recommend early lymphocyte immunophenotyping).

---

## 9. Inheritance and population

- **Inheritance:** HP:0000007 (Autosomal recessive inheritance).
- **Penetrance:** complete for the immunophenotype; incomplete for clinical disease (2 of 5 homozygotes in the earlier literature had no symptoms).
- **Expressivity:** variable.
- **Anticipation and mosaicism:** not applicable or not reported.
- **Founder effect:** p.Gly111Ser in Spanish Roma (Gypsies), with a carrier rate of 0.4% ([PMID 17658607](https://pubmed.ncbi.nlm.nih.gov/17658607/)). It was also found in a patient of Portuguese origin.
- **Consanguinity:** present in all reported families (Spain ×2, Saudi Arabia; Portuguese family status not verified).
- **Prevalence:** unknown. About 6 genotyped individuals have been published as of 2026: 4 symptomatic and 2 asymptomatic sisters.
- **Geography:** Spain, Portugal/France and Saudi Arabia.
- **Sex:** 2 symptomatic males and 1 symptomatic female in the earlier reports, plus 1 male (2026) and 2 asymptomatic females. There is no evidence of sex bias.

---

## 10. Diagnostics

**Laboratory tests**
- **Lymphocyte immunophenotyping by flow cytometry** is the key test. It shows CD8+ cells below 1%; the 2026 case had 0.02% after gating out doublets. It also shows a raised CD3+CD4−CD8− population and confirms that the double-negative cells express TCRαβ rather than TCRγδ.
- Normal immunoglobulins, normal NK cells and preserved T-cell proliferation help separate this disease from other combined immunodeficiencies.
- **Anti-CD8 clone caveat (inference):** the 2026 report used clone SK1. A missense variant could in principle alter an antibody epitope, so a second antibody clone and genetic confirmation are prudent.

**Exclusions used in the index case:** antibody deficiency, ZAP-70 deficiency and TAP deficiency (MHC class I deficiency) ([PMID 11435463](https://pubmed.ncbi.nlm.nih.gov/11435463/)).

**Differential diagnosis**
- **ZAP-70 deficiency:** CD8 lymphopenia, but nonfunctional CD4 cells and severe combined immunodeficiency-like disease.
- **TAP1/TAP2/TAPBP deficiency (MHC class I deficiency):** low CD8 counts, bronchiectasis and granulomas; low surface HLA class I.
- **CD8B deficiency or other causes of low CD8 counts.**
- **ALPS (autoimmune lymphoproliferative syndrome):** raised double-negative T cells, but with lymphoproliferation and autoimmunity; CD8 present.
- **Primary ciliary dyskinesia, cystic fibrosis and antibody deficiencies:** other causes of bronchiectasis.

**Genetic testing**
- Whole-exome sequencing made the 2026 diagnosis (dried blood spot, 155× coverage).
- CD8A is on Genomics England PanelApp primary immunodeficiency panels, rated amber since 2018 ([PanelApp](https://panelapp.genomicsengland.co.uk/panels/398/gene/CD8A)).
- Targeted testing for c.331G>A is reasonable in Roma patients.
- Chromosomal microarray, karyotype, FISH, mtDNA and repeat-expansion testing are not relevant.

**Screening**
- Newborn TREC screening would not be expected to detect this disease, because the T-cell count is near normal overall (inference).
- Cascade testing of siblings is appropriate.

---

## 11. Outcome and prognosis

- **Mortality:** the index patient died at 33 of respiratory failure (reported in the PMID 41975971 literature table; primary follow-up source not retrieved). The other patients were alive when reported.
- **Morbidity:** recurrent hospital admissions, bronchiectasis and chronic sinusitis.
- **Prognostic factors:** likely early diagnosis, infection control and the degree of established lung damage (inferred). No validated biomarkers exist, and no survival statistics are available.

---

## 12. Treatment

There is no disease-specific therapy or guideline. Reported management:

| Intervention | NCIT | Evidence |
|---|---|---|
| Prophylactic antibiotics (azithromycin three times weekly) | NCIT:C51993 (Antibiotic Prophylaxis) | 2026 case; outcome short-term ([PMID 41975971](https://www.mdpi.com/2227-9032/14/7/969)) |
| IVIG 0.5 g/kg every 3 weeks | No term found | Improvement in the 2015 patient (secondary report in PMID 41975971). Deliberately not started in the 2026 case because immunoglobulins were normal. |
| Airway clearance physiotherapy; tapering of unnecessary asthma drugs | — | 2026 case |
| Hematopoietic stem cell transplantation | NCIT:C15431 (Hematopoietic Cell Transplantation) | Not reported for this disease. Theoretically curative but unjustified given the mild-to-moderate phenotype. |

- No gene therapy, RNA therapy or clinical trials were found.
- Pharmacogenomics is not applicable.

---

## 13. Prevention

- **Primary prevention:** genetic counseling for consanguineous families and Spanish Roma carriers. Carrier testing and prenatal or preimplantation testing are possible once the familial variant is known.
- **Secondary prevention:** immunophenotyping of children with recurrent sinopulmonary infections or "difficult asthma", as Asseri et al. 2026 recommend; screening of siblings.
- **Tertiary prevention:**
  - antibiotic prophylaxis;
  - airway clearance;
  - routine vaccination. No disease-specific contraindication to live vaccines is documented. This is inferred and should be decided case by case.
- **Public health:** no specific measures.

---

## 14. Other species and natural disease

- No naturally occurring CD8A deficiency was found in animals. I did not query OMIA in this session.
- **Orthologs:** mouse *Cd8a* (MGI:88346, NCBITaxon:10090 (Mus musculus)). The mouse NCBI Gene ID was not retrieved.
- The coreceptor's role in class I-restricted selection is conserved between mouse and human (see Section 15).
- No zoonotic or transmission considerations apply.

---

## 15. Model organisms

**Cd8a knockout mouse** (Fung-Leung et al., *Cell* 1991;65:443–449, DOI 10.1016/0092-8674(91)90462-8; PMID not retrieved). Verbatim quotes from its abstract:
- *"Cytotoxic response of T lymphocytes from these mice against alloantigens and viral antigens is dramatically decreased. Proliferative response against alloantigens and in vivo help to B lymphocytes, however, are not affected."*
- *"CD8 is necessary for the maturation and positive selection of class I MHC restricted cytotoxic T lymphocytes but is not required on any of the intermediate thymocyte populations."*

**How well the mouse matches the human disease**
- *Matches:* loss of CD8+ cytotoxic T cells and preserved helper function.
- *Differs:* the human expansion of double-negative TCRαβ cells and the bacterial bronchiectasis phenotype have not been specifically described in mice.
- *Wider use:* Cd8a-knockout mice are widely used to study CD8 T-cell function in infection, cardiovascular and other models (e.g., PMIDs 31322426, 39146540, 42885142; titles only retrieved).

**Cellular models:** 293T cells transfected with mutant CD8α were used to show that the protein is retained intracellularly ([PMID 21546492](https://haematologica.org/article/view/6047)).

No zebrafish, invertebrate or iPSC models were identified. Resources: MGI, IMSR.

---

## Key evidence list

| PMID | Citation | Evidence type | Key finding |
|---|---|---|---|
| 11435463 | de la Calle-Martin O et al., J Clin Invest 2001;108:117–123, doi:10.1172/JCI10993 | Human, family | First family; homozygous Gly90Ser (=Gly111Ser); 2 asymptomatic homozygous sisters; expanded double-negative αβ T cells |
| 17658607 | Mancebo E et al., Mol Immunol 2008;45:479–484, doi:10.1016/j.molimm.2007.05.022 | Human, population | Second patient; Roma founder haplotype; carrier rate 0.4% |
| 21546492 | Bernardo I et al., Haematologica 2011;96:1195–1203, doi:10.3324/haematol.2011.041301 | Human ex vivo and in vitro | Mutant CD8α retained in cytoplasm; double-negative cells are effector/memory, class I-restricted cytotoxic cells |
| 26563160 | Dumontet E et al., J Clin Immunol 2015;35:692–695, doi:10.1007/s10875-015-0213-x | Human case | Recurrent respiratory infections; TCR-driven proliferation intact |
| 41975971 | Asseri AA et al., Healthcare (Basel) 2026;14:969, doi:10.3390/healthcare14070969 | Human case and literature review | Novel p.Arg107Ter; asthma-like presentation; summary of all published cases |
| — | Fung-Leung WP et al., Cell 1991;65:443–449, doi:10.1016/0092-8674(91)90462-8 | Mouse knockout | CD8 needed for class I-restricted cytotoxic T-cell development |

**Gaps:**
- ClinVar and gnomAD records were not checked.
- Orphanet, ICD and MeSH codes were not retrieved.
- The primary source for the index patient's death has not been confirmed.
- No HPO term was found for the expanded double-negative T cells.
- No data exist on quality of life, epidemiology or omics.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 12 |
| Resolved | 9 |
| Unresolved (possible confabulation) | 3 |
| Unverifiable | 0 |
| References weighed for topical relevance | 9 |
| On topic | 7 |
| Off topic | 0 |

### Unresolved references

These identifiers did not resolve to a record and may be fabricated. A lookup that failed for transport reasons is indistinguishable from one that failed because the record does not exist, so spot-check before acting on them:

- `DOI:10.1007/s10875-015-0213-x` (3 mentions) - Identifier did not resolve to a record
- `DOI:10.1016/0092-8674(91)90462-8` (3 mentions) - Identifier did not resolve to a record
- `DOI:10.3324/haematol.2011.041301` (1 mention) - Identifier did not resolve to a record

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 30 |
| Resolved | 26 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 3 |
| Terms whose name was checked | 26 |
| Terms named correctly | 26 |
| Terms named as a **different** term | 0 |

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `OMIM:608957` (3 mentions)
- `DOID:0061082` (1 mention)
- `MGI:88346` (1 mention)

26 of 30 terms resolved to a current term; the rest could not be looked up either way.