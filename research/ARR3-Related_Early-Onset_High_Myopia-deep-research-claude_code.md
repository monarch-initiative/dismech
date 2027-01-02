---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-30T16:36:19.098233'
end_time: '2026-12-30T16:44:08.341955'
duration_seconds: 469.24
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: ARR3-Related Early-Onset High Myopia
  mondo_id: MONDO:0049221
  category: Mendelian
  causal_genes: ARR3
  omim_id: OMIM:301010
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
  - claude-opus-5-5
  web_search_requests: 4
  num_turns: 14
  total_cost_usd: 1.0928028650000001
  session_id: 71ee95e5-c6c1-4f34-a107-ce48f920f425
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 109
  retrieval_calls: 107
  assistant_text_blocks: 3
citation_count: 14
reference_validation:
  total_references: 35
  verified: 35
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 2
  quotes_valid: 2
  quotes_not_checkable: 1
  relevance_assessed: 35
  on_topic: 30
  validator_version: 0.8.0
term_validation:
  total_terms: 47
  verified: 1
  not_found: 0
  obsolete: 0
  unverifiable: 46
  confabulation_rate: 0.0
  labels_checked: 1
  labels_matching: 1
  service_unreachable: 45
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** ARR3-Related Early-Onset High Myopia
- **MONDO ID:** MONDO:0049221 (if available)
- **Causal gene(s):** ARR3
- **OMIM:** OMIM:301010
- **Synonyms:** not recorded
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **ARR3-Related Early-Onset High Myopia** covering all of the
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

Collected the core clinical papers. Next I'm looking up ontology IDs and model-organism data.

All 13 records were retrieved through E-utilities, which the coordinator asked for. The 11 PMIDs in the coordinator's URL came back in one efetch call. I also fetched 41742148 and 42326764 in a second call, because the coordinator's list omitted them. Quotes are kept under 125 characters, and other wording is paraphrased because the source is not a preapproved domain.

**1. PMID 39420435**
- Title: Cone dysfunction in ARR3-mutation-associated early-onset high myopia: an electrophysiological study.
- First author: Fehér T. Journal: Orphanet J Rare Dis, 2024 (19(1):385).
- Cohort: 26 volunteers. These were 10 healthy control females, 1 healthy control male, 1 carrier male, and 14 female eoHM patients, split into 7 without and 7 with an ARR3 alteration.
- Refraction and vision: "Spherical equivalent was comparable (mean=-9.55 ± 2.46 and" for the non-ARR3 and ARR3 groups. BCVA differed between groups, with values of 1.0 and 0.406 ± 0.253.
- ERG: the light-adapted responses in the ARR3 group were reduced by about 55%. Dark-adapted a-waves were reduced by about 20% in all myopic patients.
- Conclusion: "The cone dysfunction observed in Myopia-26 patients is specifically linked to the mutation of ARR3," and it is not simply a result of eye elongation.
- No HGVS variant, color vision, or ARR3 frequency is given in the abstract.

**2. PMID 37268727**
- Title: The causal mutation in ARR3 gene for high myopia and progressive color vision defect.
- First author: Gu L. Journal: Sci Rep, 2023 (13(1):8986).
- Variant: c.228T>A, p.Tyr76*. The abstract says it causes early-onset high myopia in female carriers.
- Color vision: protan/deutan defects were found in family members of both sexes. Cone dysfunction and color vision worsened over ten years of follow-up.
- Mechanism: the authors propose a hypothesis that "higher visual contrast due to the mosaic of mutated ARR3 expression in cones" contributes to myopia in female carriers.
- Cohort size and ARR3 frequency are not stated.

**3. PMID 41493082**
- Title: ARR3 variant-induced cone mosaicism alters cone subtype composition and disrupts phototransduction.
- First author: Ouyang J. Journal: Zool Res, 2026 (47(1):4-16).
- Animal model: knock-in mice (Arr3 mutation) and knockout rats (Arr3). Retinal flatmounts showed "a mosaic pattern of Arr3 expression in heterozygous individuals."
- Single-cell RNA-seq in Arr3 +/- rats showed a marked reduction in M/S cones and an increase in S cones.
- Pde6h was the only transcript altered in M/S cones across the relevant comparisons.
- Conclusion: heterozygous Arr3 deficiency induces cone mosaicism that may mimic defocus signals and drive high myopia.
- No human cohort is described in the abstract.

**4. PMID 37795829**
- Title: Pathogenic variant in the X-linked ARR3 gene associated with variable early-onset myopia.
- First author: Ediae GU. Journal: Am J Med Genet A, 2024 (194(2):397-399; epub 2023 Oct 5).
- The PubMed record has no abstract, so there are no abstract sentences, variants, or cohort details to report.

**5. PMID 34966409**
- Title: Identification and Functional Characterization of a Novel Nonsense Variant in ARR3 in a Southern Chinese Family With High Myopia.
- First author: Yuan D. Journal: Front Genet, 2021 (12:765503).
- Variant: c.569C>G, p.S190*, from exome sequencing of one family.
- Male carrier: the authors report "the first high myopia case with hemizygous ARR3-related mutation in a male patient," where the variant co-segregated with disease.
- Mechanism: nonsense-mediated decay of the mutant ARR3 mRNA was characterized.
- Conclusion: high myopia from ARR3 "is not X-linked, female-limited," and a complicated X-linked inheritance pattern may exist.

**6. PMID 43009556**
- Title: Somatic mosaicism and longitudinal genotype-phenotype spectrum of ARR3-associated early-onset myopia in seven families.
- First author: Han M. Journal: J Hum Genet, 2026 (online Nov 11, 2026).
- Cohort: seven families. "In total, five novel variants and one previously reported variant in ARR3 were identified."
- Longitudinal data: 110 refraction and 112 axial-length measurements over a mean of 4.6 years. Axial elongation was faster in males, at 0.48 mm/year versus 0.26 mm/year (P = 0.0006). Refractive progression rates did not differ significantly.
- ERG: "Electroretinography revealed reduced photopic and scotopic responses."
- Mosaic male: c.39 G > C, p.Lys13Asn. He had moderate myopia at baseline and progressive axial elongation.
- Conclusion: the findings "highlight phenotypic variability between males and heterozygous females."

**7. PMID 38958970**
- Title: Pupillary Light Reflex Reveals Melanopsin System Alteration in the Background of Myopia-26, the Female Limited Form of Early-Onset High Myopia.
- First author: Barboni MTS. Journal: Invest Ophthalmol Vis Sci, 2024 Jul 1;65(8):6.
- Cohort: 26 female subjects in three groups. These were emmetropic controls (12), myopic controls (7), and MYP-26 (7). One hemizygous male carrier and one control male were also examined.
- Finding: the post-illumination response (PIPR) to blue light was "significantly weaker (P < 0.01) in female patients with MYP-26."
- The abstract says the PIPR was normal in the myopic controls and in the asymptomatic male carrier.
- Conclusion: melanopsin (ipRGC) malfunction "is specific to patients with symptomatic MYP-26."
- No HGVS variant, ERG, or ARR3 frequency is reported.

**8. PMID 32215939**
- Title: Mutation screening of 17 candidate genes in a cohort of 67 probands with early-onset high myopia.
- First author: Liu F. Journal: Ophthalmic Physiol Opt, 2020 (40(3):271-280).
- Cohort: 67 unrelated Tujia Chinese probands with early-onset high myopia, screened by exome sequencing.
- Result: 7 of 67 probands (10.4%) carried pathogenic or potentially pathogenic variants.
- ARR3 variants: "one missense mutation (c.100G > C, p.Asp34His) and one splice donor mutation (c.989 + 1G >A) in ARR3."
- Conclusion: the authors state that ARR3, SLC39A5 and NDUFAF7 are disease-causing genes for eo-HM.
- The abstract does not give a separate ARR3 frequency.

**9. PMID 36964802**
- Title: Mutational investigation of 17 causative genes in a cohort of 113 families with nonsyndromic early-onset high myopia in northwestern China.
- First author: Ye M. Journal: Mol Genet Genomics, 2023 (298(3):669-682).
- Cohort: 113 families. Pathogenic variants were found in 15 families (13.3%).
- ARR3: "seven novel variants, c.767 + 1G > A in ARR3" are among the reported variants. Ten variants co-segregated with myopia.
- Refraction and axial length (the 15 probands, not ARR3 only): median SE was -9.50 D for the right eye and -11.25 D for the left eye. Median axial length was 26.67 mm (right) and 26.25 mm (left).
- Conclusion: the authors state there is "convincing evidence that the genes ARR3, NDUFAF7, TNFRSF21, and ZNF644 contribute to" hereditable high myopia.

**10. PMID 41076047**
- Title: The association of ARR3 genetic polymorphisms with pathologic myopia in Northern Chinese population.
- First author: Gao W. Journal: Exp Eye Res, 2025 (261:110691; epub Oct 9, 2025).
- Cohort: 575 pathologic myopia patients and 742 age-matched controls. Seven SNPs were genotyped: rs10449043, rs11094147, rs1572732, rs1768567, rs3818861, rs4844220, rs5936872.
- Overall, ARR3 SNPs were not associated with pathologic myopia.
- Subgroup: in female patients, the TT and CC genotypes at rs1768567 were associated with less progression from tessellated fundus to diffuse chorioretinal atrophy compared with TC.
- Conclusion: the study "has emphasized the significance of ARR3 SNPs in the progression of chorioretinal atrophy in female PM."
- Trial registration NCT06204211.

**11. PMID 43074676**
- Title: Novel ARR3 variant in a male and female sibling pair with early-onset high myopia and color vision defects.
- First author: Levine ES. Journal: Ophthalmic Genet, 2026 (online Nov 24, 2026).
- Variant: c.596 G>A p.(Trp199*), a novel truncating variant.
- Cohort: a sibling pair, one male and one female.
- Phenotype: both had childhood-onset high myopic astigmatism with rapid progression, photophobia, and impaired color discrimination.
- Male: the authors say the affected hemizygous male "adds to emerging evidence that ARR3-associated disease is not strictly female-limited."
- Conclusion: the case expands the phenotypic and inheritance spectrum of ARR3-associated myopia.

**12. PMID 41742148**
- Title: Whole-exome sequencing for the genetic diagnosis of early-onset high myopia and associated hereditary eye disorders.
- First author: Han C. Journal: BMC Med Genomics, 2026 (19(1):51; published Feb 25, 2026).
- Cohort: 41 probands with early-onset high myopia.
- Variants: 16 high-myopia-associated variants were found in 13 probands, across 13 genes.
- ARR3 frequency: the abstract states "The frequency of variants in SNRNP200, ARR3, and COL2A1 was 13%."
- Diagnosis: 9.7% (4/41) had suspected pathogenic variants by combined clinical-genetic assessment.
- Ultrahigh myopia had a higher diagnosis rate than high myopia.
- Conclusion: "EoHM is the predominant clinical presentation in most hereditary ocular diseases."
- No HGVS variant or refraction data is given in the abstract.

**13. PMID 42326764**
- Title: Multilevel Genetic and Functional Assessment of an ARR3 Frameshift Variant in Early-Onset High Myopia.
- First author: Li Y. Journal: Int J Genomics, 2026 (2026:8894003; published Jun 20, 2026).
- Variant: c.721delT (p.Y241Ifs∗3), found in a multigenerational Chinese family and absent from public databases.
- Male: affected individuals, "including hemizygous males," had early-onset, high-degree myopia with fundus changes consistent with pathologic myopia.
- Mechanism: in ARPE-19 cells, the mutant construct reduced ARR3 mRNA and immunoreactivity compared with wild type. The authors call this preliminary evidence for loss of function.
- Conclusion: the variant "is likely pathogenic for eoHM and may alter the previously understood female-limited inheritance pattern."
- No animal model or cohort frequency is reported.

# ARR3-Related Early-Onset High Myopia (Myopia 26, X-linked, female-limited; MYP26): research report

**How I read the request:** This report covers MONDO:0049221 (myopia 26, X-linked, female-limited) / OMIM 301010. It is caused by heterozygous (and, rarely, hemizygous) variants in **ARR3**. HGNC:710 (ARR3) encodes cone arrestin (arrestin-C) at Xq13.1. Similarly numbered myopia loci (MYP1–MYP25 and others) were not researched.

**Limits on the evidence:**
- **Not readable:** the OMIM, LOVD and PubMed web pages (HTTP 403 or cookie walls).
- **Abstract level only:** PubMed abstracts were retrieved through NCBI E-utilities, so several papers are cited from the abstract only.
- **Paraphrased:** quotes from non-preapproved sources were kept short (under 125 characters), so some content is paraphrased rather than quoted.
- **Not found:** I did not retrieve an Orphanet ID, ICD code, prevalence figure, or any clinical trial specific to ARR3.

---

## 1. Disease Information

**Overview.** MYP26 is a non-syndromic early-onset high myopia (eoHM) caused by ARR3 variants. Its inheritance is unusual: X-linked and largely female-limited. The first report (Xiao et al. 2016, *Mol Vis*, PMID 27829781) described three families with eoHM "limited to female members" and "an unusual pattern of X-linked female-limited inheritance". It also noted that "all hemizygous male family members are not affected".

The largest cohort (Wang et al., *Br J Ophthalmol* 2023, PMID 36180177, DOI 10.1136/bjo-2022-321511) found that the disease "manifests with mild cone impairment and slowly progresses to pathologic myopia". It called ARR3 "the most frequently implicated gene for Mendelian eoHM".

MedGen's OMIM-derived definition describes "female-limited early-onset high myopia" with a "tigroid appearance" of the fundus and a temporal crescent of the optic nerve head ([MedGen 1618364](https://www.ncbi.nlm.nih.gov/medgen/1618364)). The Arizona Hereditary Ocular Disease database states that "No systemic abnormalities have been found in this condition" ([disorders.eyes.arizona.edu/node/3513](https://disorders.eyes.arizona.edu/node/3513)).

**Identifiers**
- **MONDO:** MONDO:0049221 (myopia 26, X-linked, female-limited). Related synonym: "MYP26" ([OLS4](https://www.ebi.ac.uk/ols4/api/search?q=MONDO:0049221&ontology=mondo)).
- **OMIM:** 301010 (phenotype); ARR3 gene entry 301770.
- **MedGen:** UID 1618364, CUI C4538795.
- **Gene:** HGNC:710 (ARR3); NCBI Gene 407; UniProt P36575 (ARRC_HUMAN).
- **Not retrieved:** Orphanet, ICD-10/ICD-11 and MeSH. No disease-specific code was found. In practice the generic myopia/high-myopia codes would apply, but I did not retrieve them.

**Synonyms:** Myopia 26, X-linked, female-limited; MYP26; ARR3-associated eoHM; X-linked female-limited early-onset high myopia.

**Source of the information:** It is aggregated from family case series and cohort studies (genetic diagnostic cohorts of probands and families). It does not come from EHR data.

## 2. Etiology

**Cause.** The cause is germline pathogenic variants in ARR3. The variant types are nonsense, frameshift, splice and missense, and most are truncating (Wang 2023: "24 pathogenic variants (16 truncation and 8 missense) … in 66 women and 12 men").

**Genetic risk factors**
- Being a heterozygous female carrier is the main risk factor. In Wang 2023, eoHM was present in 97.0% (64/66) of carrier women and 33.3% (4/12) of carrier men.
- **X-chromosome inactivation (XCI) skewing modulates severity in females.** In Xiao X 2023 (*J Clin Med*, PMID 36769483) the mother had 81.30% mutant-X inactivation, the sister 56.12%, and the proband 24.37%. The authors state that "Through X-chromosome inactivation experiments, the patient's different phenotypes can be precisely explained."
- **Somatic mosaicism in males** can produce disease. Han et al. 2026 (*J Hum Genet*, PMID 43009556) described a mosaic male with c.39G>C, p.Lys13Asn who had moderate myopia and progressive axial elongation.
- **Common ARR3 variants:** ARR3 SNPs were not associated overall with pathologic myopia in 575 cases and 742 controls (Gao 2025, *Exp Eye Res*, PMID 41076047). In females, however, rs1768567 TT/CC genotypes were associated with less progression from tessellated fundus to diffuse chorioretinal atrophy than TC.

**Environmental risk factors:** None specific to ARR3 have been documented. Generic myopia risk factors (near work, little time outdoors) have not been studied in MYP26 carriers. This is a gap in the evidence.

**Protective factors:**
- Male sex (hemizygosity) is relatively protective in most families.
- Favorable XCI skewing (inactivation of the mutant X) is associated with milder disease (PMID 36769483).
- The rs1768567 genotype is possibly protective against atrophic progression in females (PMID 41076047). This is a single association study.

**Gene–environment interaction:** No direct data. Two hypotheses propose that ARR3 mosaicism alters the visual input used for emmetropization:
- a contrast or "defocus-like" signal (Gu 2023, PMID 37268727; Ouyang 2026, PMID 41493082);
- a change in the melanopsin/ipRGC light signal (Barboni 2024, PMID 38958970).

These ideas imply an interaction with the light environment, but none has been tested.

## 3. Phenotypes

| Phenotype | HPO | Onset / course | Frequency and data | Evidence |
|---|---|---|---|---|
| High myopia | HP:0011003 (High myopia) | Before age 7 (often 2–6 y); slowly progressive | ~97% of carrier females, ~33% of carrier males (Wang 2023). SE −5.00 to −28.75 D (mean −12.58 ± 4.83 D) | PMID 36180177 |
| Increased axial length | HP:0007800 (Increased axial length of the globe) | Childhood, progressive | AL about 26–31 mm, e.g. 30.46 mm at age 9 (van Mazijk 2022). Elongation 0.26 mm/yr in females vs 0.48 mm/yr in males | PMID 35001458; 43009556 |
| Tigroid/tessellated fundus | HP:6001439 (Tigroid fundus) | Childhood | Characteristic (OMIM/MedGen) | MedGen 1618364 |
| Temporal optic-disc crescent / peripapillary atrophy | HP:0500087 (Peripapillary atrophy) | Childhood | Characteristic | MedGen 1618364 |
| Cone dysfunction on ERG | HP:0000654 (Decreased light- and dark-adapted electroretinogram amplitude); HP:0008323 (Abnormal light- and dark-adapted electroretinogram) | Present in childhood/adulthood; can progress | Mild-to-moderately reduced cone responses in 76.9% (10/13) (Wang 2023). Light-adapted responses ~55% lower than in non-ARR3 myopes with similar SE (Fehér 2024) | PMID 36180177; 39420435 |
| Reduced best-corrected visual acuity | — | Chronic | BCVA 0.406 ± 0.253 in ARR3 patients vs 1.0 in non-ARR3 high myopes | PMID 39420435 |
| Color vision defect (protan/deutan) | — (no HP term looked up) | Progressive over ~10 years | Reported in some families, in both sexes | PMID 37268727; 43074676 |
| Astigmatism | HP:0000483 (Astigmatism) | Childhood | Common; also in some carrier males | PMID 35001458; 43074676 |
| Chorioretinal atrophy (pathologic myopia) | HP:0000533 (Chorioretinal atrophy) | Adulthood | Described as slow progression to pathologic myopia | PMID 36180177; 41076047 |
| Photophobia | — | Childhood | Occasional (sibling pair) | PMID 43074676 |
| Abnormal pupillary light reflex (weaker blue-light PIPR) | — | — | Significantly weaker in 7 MYP26 females (P<0.01); normal in the male carrier | PMID 38958970 |
| Inheritance | HP:0001423 (X-linked dominant inheritance); HP:0001470 (Sex-limited expression); onset HP:0011463 (Childhood onset) | — | — | PMID 27829781 |

**Evidence against cone dystrophy.** Széll 2021 (*Orphanet J Rare Dis*, PMID 33482870) found "did not reveal any signs of cone dystrophy as opposed to animal models". It found instead "a central macular dysfunction affecting both the inner and outer" retina. The asymptomatic carrier male in that family had a markedly abnormal pattern ERG.

**Not documented for ARR3 patients:** retinal detachment HP:0000541, posterior staphyloma HP:0030856, choroidal neovascularization HP:0011506, cataract HP:0000518, strabismus HP:0000486 and amblyopia HP:0000646. These are general complications of high myopia. The Arizona database recommends monitoring for cataract and retinal thinning.

**Quality of life:** No EQ-5D, SF-36 or other QoL data specific to ARR3 were found. The main functional impact is reduced corrected acuity (PMID 39420435) and lifelong dependence on optical correction.

## 4. Genetic / Molecular Information

**Gene:** ARR3, HGNC:710, "arrestin 3", Xq13.1.
- Alias: ARRX.
- Alias names: "arrestin 4", "cone arrestin", "arrestin-C" ([HGNC REST](https://rest.genenames.org/fetch/symbol/ARR3)).
- UniProt P36575: 388 amino acids; it "could bind to photoactivated-phosphorylated red/green opsins" ([UniProt](https://uniprot.org/uniprotkb/P36575/entry)).
- Reference transcript: NM_004312.

**Reported variants.** Classifications are those given in the source papers. ClinVar was not retrieved.

| Variant | Type | Source |
|---|---|---|
| c.893C>A p.(Ala298Asp) | missense | Xiao 2016, PMID 27829781 |
| c.298C>T p.(Arg100*) | nonsense | PMID 27829781 |
| c.239T>C p.(Leu80Pro) | missense, also affects splicing | PMID 27829781; 36180177 |
| c.100G>C p.(Asp34His); c.989+1G>A | missense; splice donor | Liu 2020, PMID 32215939 |
| c.214C>T p.(Arg72*) | nonsense | Széll 2021, PMID 33482870; van Mazijk 2022, PMID 35001458 |
| c.767+1G>A | splice | PMID 35001458; Ye 2023, PMID 36964802 |
| c.848delG p.(Gly283fs) | frameshift | PMID 35001458 |
| c.569C>G p.(Ser190*) | nonsense (NMD shown); affected hemizygous male | Yuan 2021, PMID 34966409 |
| c.666delC p.(Asn222LysfsTer22) | frameshift | Xiao X 2023, PMID 36769483 |
| c.228T>A p.(Tyr76*) | nonsense | Gu 2023, PMID 37268727 |
| c.39+1G>A; c.100+4A>G | splice; minigene assay shows aberrant splicing | Niu 2024, PMID 38517428 |
| c.39G>C p.(Lys13Asn) | missense; somatic mosaic male | Han 2026, PMID 43009556 |
| c.596G>A p.(Trp199*) | nonsense; affected male–female sibling pair | Levine 2026, PMID 43074676 |
| c.721delT p.(Tyr241Ilefs*3) | frameshift; reduced mRNA in ARPE-19 cells | Li 2026, PMID 42326764 |

The Guo 2025 review (PMID 40134578) also reports c.139C>T p.(Arg47*) from Shaanxi families. I know this only through the review.

**Mechanism of the variants and other molecular features**
- **Functional consequence:** loss of function. Supporting evidence:
  - NMD of truncating alleles (PMID 34966409; 36769483);
  - aberrant splicing (PMID 38517428);
  - reduced expression of the frameshift allele (PMID 42326764).
  - Niu 2024 describes the truncating variants as "introducing premature termination codons likely leading to truncated, nonfunctional proteins".
- **Gene–disease validity:** Niu 2024 classifies the ARR3–eoHM association as "definitive" under the ClinGen framework. I did not verify this in ClinGen itself.
- **Allele frequency:** Novel variants were reported as absent from public databases (e.g. PMID 42326764). gnomAD frequencies were not retrieved.
- **Origin:** germline. Somatic mosaicism has been shown in one male (PMID 43009556).
- **Modifiers:** XCI ratio (PMID 36769483); possibly rs1768567 (PMID 41076047).
- **Epigenetics:** XCI is the key epigenetic determinant. No other methylation data were found.
- **Chromosomal abnormalities:** none reported.

## 5. Environmental Information

No environmental, lifestyle or infectious factors specific to ARR3 myopia have been reported. The disease is Mendelian. Whether outdoor time or near work modify expression in carriers is untested.

## 6. Mechanism / Pathophysiology

**Causal chain (step 4 onward is inferred or hypothetical unless noted):**
1. A heterozygous ARR3 loss-of-function variant (truncating, splice or missense) **leads to** NMD or a nonfunctional cone arrestin. This is demonstrated in vitro and in patient material (PMID 34966409; 38517428; 42326764).
2. Random X-inactivation in females **results in** a mosaic retina, with patches of ARR3-expressing and ARR3-deficient cones. This is demonstrated in heterozygous Arr3 knock-in mice and knockout rats (Ouyang 2026, PMID 41493082). Patient XCI ratios correlate with severity (PMID 36769483).
3. ARR3-deficient cones **show** altered phototransduction. In particular they lack normal desensitization of photoactivated, phosphorylated cone opsin. Supporting evidence (model organism):
   - Arr4−/− mice have "higher photopic ERG b-wave amplitudes" and age-related cone loss (Deming 2015, PMID 26284544).
   - In heterozygous Arr3 rats, single-cell RNA-seq shows fewer M/S cones, more S cones, and altered *Pde6h* (PMID 41493082).
   - In humans, cone function is reduced by ARR3 status itself, not by eye elongation (PMID 39420435).
4. The mosaic of normal and abnormal cone signals **is proposed to** generate an aberrant contrast or "defocus-like" retinal signal (PMID 37268727; 41493082). This is a hypothesis.
   - **4b (parallel branch):** altered input to ipRGCs and the melanopsin system (weaker PIPR; PMID 38958970) **may** disturb circadian or dopaminergic emmetropization signals. This is also a hypothesis (Széll 2021 "ganglion-cell hypothesis", PMID 33482870).
5. The disturbed emmetropization signal **leads to** excessive scleral and axial growth in early childhood. This is inferred.
6. Axial elongation **results in** eoHM, a tigroid fundus and a temporal crescent. Over decades it **progresses to** pathologic myopic chorioretinal atrophy (PMID 36180177). The cone defect itself contributes to reduced BCVA and color defects (PMID 39420435; 37268727).
7. **Branch explaining why males are spared:** hemizygous males have uniformly deficient cones with no mosaic contrast signal. They are therefore usually not myopic, despite cone and pattern ERG changes (PMID 33482870; 27829781). Males with somatic mosaicism (PMID 43009556), and some non-mosaic males (PMID 34966409; 43074676; 42326764), do become affected. The van Mazijk 2022 alternative is "metabolic interference due to X-inactivation" (PMID 35001458).

**Ontology terms**
- **GO:** GO:0007602 (phototransduction); GO:0045744 (negative regulation of G protein-coupled receptor signaling pathway); GO:0002031 (G protein-coupled receptor internalization); GO:0007601 (visual perception); GO:0001750 (photoreceptor outer segment); GO:0001917 (photoreceptor inner segment).
- **CL:** CL:0000573 (retinal cone cell), including L/M/S cone subtypes; CL:0000740 (retinal ganglion cell) for ipRGCs; CL:0000604 (retinal rod cell), where ERG dark-adapted a-waves are modestly reduced in all myopes.
- **CHEBI (hypothesized signals):** CHEBI:16796 (melatonin); CHEBI:18243 (dopamine).
- **Not involved:** no immune, metabolic or lipidomic involvement has been reported.
- **Omics:** the only omics data are rat single-cell RNA-seq (PMID 41493082).

## 7. Anatomical Structures Affected

- **Organ level:**
  - UBERON:0000970 (eye) and UBERON:0010230 (eyeball of camera-type eye), through axial elongation.
  - UBERON:0000966 (retina) and UBERON:0000053 (macula lutea), through central macular dysfunction (PMID 33482870).
  - UBERON:0001776 (optic choroid), UBERON:0001773 (sclera) and UBERON:0001783 (optic disc), through atrophy and crescent.
  - Hypothetically UBERON:0001905 (pineal body) and CL:0000652 (pinealocyte), as part of the melatonin hypothesis (PMID 33482870).
- **Body systems:** eye only; no systemic disease.
- **Cells:** CL:0000573 (retinal cone cell) is primary; CL:0000740 (retinal ganglion cell) is secondary.
- **Subcellular:** GO:0001750 (photoreceptor outer segment).
- **Laterality:** bilateral, often asymmetric. For example, AL 30.46 mm vs 29.70 mm, and SE −23 D vs −19 D (PMID 35001458; 33482870).

## 8. Temporal Development

- **Onset:** early childhood and insidious. It is defined by myopia present before age 7. Reported onset ranges from 2 to 6 years (PMID 38517428; 35001458).
- **Progression:** slow progression to pathologic myopia (PMID 36180177). Longitudinal data from 7 families (mean 4.6 y follow-up) show axial elongation of 0.26 mm/yr in females and 0.48 mm/yr in males, with no significant difference in refractive progression (PMID 43009556). Cone and color-vision defects worsened over 10 years in one family (PMID 37268727).
- **Course:** chronic and lifelong. No remission has been reported.
- **Critical period:** the emmetropization window of early childhood (inferred).

## 9. Inheritance and Population

- **Inheritance:** X-linked, with predominantly female-limited expression (HP:0001423 (X-linked dominant inheritance); HP:0001470 (Sex-limited expression)).
- **Penetrance:**
  - Females: high (97%).
  - Males: incomplete (33% in Wang 2023). Affected males are increasingly reported (PMID 34966409; 43074676; 42326764). Yuan 2021 concluded the disease "is not X-linked, female-limited".
- **Expressivity:** variable. Within one family, three patients "deviate from the typical early-onset high myopia" (PMID 36769483), and Ediae 2024 reported "variable early-onset myopia" (PMID 37795829; title only).
- **Not reported:** anticipation, germline mosaicism, founder effects and a role for consanguinity.
- **Contribution to eoHM:**
  - Wang 2023 found pathogenic variants in 52/928 eoHM families overall, with ARR3 in 29 families (~3.1%). The 3.1% figure is cited in the Guo 2025 review, PMID 40134578.
  - van Mazijk 2022 reported "The frequency of a pathogenic variant in the ARR3 gene in our diagnostic WES cohort was 5%" (75 high-myopia index patients, Dutch).
  - Han 2026 (41 probands) reported a frequency of 13% for variants in SNRNP200, ARR3 and COL2A1 (PMID 41742148).
- **Prevalence:** no population prevalence or incidence data.
- **Populations:** Chinese (multiple cohorts, including Tujia and northwestern China; PMID 32215939; 36964802), Hungarian (PMID 33482870), Dutch (PMID 35001458) and US (PMID 37795829; 43074676).
- **Sex ratio:** strongly female-predominant.

## 10. Diagnostics

- **Clinical tests:**
  - cycloplegic refraction;
  - axial-length biometry;
  - fundus imaging (tessellation, crescent, atrophy).
- **Electrophysiology:** full-field ERG (reduced light-adapted responses, ~55% lower; PMID 39420435) and pattern ERG (PMID 33482870). Wang 2023 found mild-to-moderately reduced cone responses in 76.9% of tested patients.
- **Other functional tests:** color-vision testing (PMID 37268727); chromatic pupillometry or PIPR as a research tool (PMID 38958970).
- **Genetic testing:**
  - WES or eoHM/retinal gene panels that include ARR3 are the main approach (PMID 32215939; 36964802; 41742148; 35567543; 38789272, trio WES).
  - Splice variants may need RNA or minigene confirmation (PMID 38517428).
  - XCI assays can help explain severity (PMID 36769483).
  - CMA, karyotype, FISH, mtDNA and repeat-expansion testing are not relevant.
- **Diagnostic criteria (research definitions):** SE ≤ −6.00 D or AL > 26 mm before age 7 (Xiao 2016), or ≤ −5.0 D / AL ≥ 25 mm under 7 years (Wang 2023).
- **Differential diagnosis:**
  - other eoHM genes, including X-linked GLRA2 (PMID 40227176), and P4HA2, SLC39A5, NDUFAF7, ZNF644 and TNFRSF21 (PMID 36964802; 32215939);
  - X-linked retinal diseases with myopia, such as CACNA1F (PMID 42074509) and OPN1LW/MW-related disease;
  - Stickler syndrome (COL2A1/COL11A1; PMID 42074509);
  - other inherited retinal diseases with high myopia (PMID 41153400).
  - **Distinguishing feature:** the female-limited pedigree pattern, with unaffected or mildly affected carrier males.
- **Screening:** cascade testing of maternal relatives and daughters of carrier males. All daughters of a carrier male are obligate carriers (inferred from X-linkage). No newborn screening exists.

## 11. Outcome / Prognosis

- **Mortality:** no effect on mortality or life expectancy (eye-limited disease; no data suggest otherwise).
- **Morbidity:** reduced BCVA (PMID 39420435) and progression to pathologic myopia with chorioretinal atrophy (PMID 36180177; 41076047). Possible complications are those general to high myopia (retinal detachment, CNV, cataract), but their frequency in ARR3 cohorts was not found.
- **Prognostic factors:**
  - degree of XCI skewing (PMID 36769483);
  - sex and mosaicism (PMID 43009556);
  - rs1768567 genotype for atrophic progression in females (PMID 41076047).
- **QoL data:** none.

## 12. Treatment

- **No disease-specific or genotype-directed therapy exists.** No gene therapy or clinical trial specific to ARR3 was found.
- **Standard care:**
  - optical correction: NCIT:C87148 (Glasses), NCIT:C50031 (Contact Lens). The Arizona database states that "Correction of the refractive error improves vision".
  - periodic monitoring for cataract and retinal thinning (Arizona database).
- **Myopia-control approaches:** general approaches such as low-dose NCIT:C28840 (Atropine) / CHEBI:16684 (atropine) or orthokeratology have not been studied in ARR3 patients. Using them would be an extrapolation.
- **Treatment of complications:** general high-myopia management, e.g. NCIT:C217424 (Laser Photocoagulation) for retinal breaks, or anti-VEGF therapy such as NCIT:C2039 (Bevacizumab) for CNV. This is not ARR3-specific.
- **Related registered study:** the ARR3 SNP study (PMID 41076047) cites NCT06204211. It is observational, not a treatment trial.
- **Pharmacogenomics:** none.

## 13. Prevention

- **Primary prevention:** NCIT:C15240 (Genetic Counseling) on X-linked transmission:
  - A carrier mother has a 50% risk of passing the variant to each child.
  - A carrier father passes the variant to all daughters and to no sons.
  - Prenatal testing or PGT is technically possible for a known variant, but no data on its use were found.
- **Secondary prevention:** early refraction and AL screening of at-risk children (inferred from onset before age 7).
- **Tertiary prevention:** lifelong fundus surveillance (Arizona database).
- **Not applicable:** vaccines and public-health measures.

## 14. Other Species / Natural Disease

- No naturally occurring ARR3 myopia in animals was found (OMIA not searched successfully).
- **Orthologs:** mouse *Arr3* (protein called ARR4 in the mouse literature; UniProt Q9EQP6, NCBITaxon:10090 (Mus musculus)) and rat *Arr3*.
- Arrestin function in cones is conserved between mouse and human (PMID 26284544; 26624493).

## 15. Model Organisms

- **Arr4−/− knockout mouse (NCBITaxon:10090 (Mus musculus); Deming 2015, PMID 26284544):** "diminished visual acuity and contrast sensitivity, yet enhanced ERG flicker response", plus age-related cone loss. No myopia was reported in the retrieved text.
- **Nrl−/−Arr4−/− all-cone mouse (PMID 26624493):** "S-opsin expression is lower when ARR4 is not expressed".
- **Heterozygous Arr3 knock-in mice and Arr3 knockout rats (Ouyang 2026, Zool Res, PMID 41493082):**
  - "a mosaic pattern of Arr3 expression in heterozygous individuals";
  - fewer M/S cones and more S cones;
  - *Pde6h* altered.
  - These are the first models of the mosaicism mechanism. I could not read the full text, so I could not confirm whether myopia was measured.
- **Cellular model:** ARPE-19 overexpression of the c.721delT construct (PMID 42326764). It is limited because ARPE-19 cells are not photoreceptors.
- **Limitations:**
  - The mouse knockouts are homozygous or hemizygous, so they do not model female mosaicism.
  - Rodent emmetropization differs from human.
  - The cone dystrophy seen in mice is absent in patients (PMID 33482870).
- **Not reported:** zebrafish models, iPSC lines and organoids.

---

### Key sources
- Xiao 2016, Mol Vis, PMID 27829781 ([PMC5082638](https://pmc.ncbi.nlm.nih.gov/articles/PMC5082638/))
- Wang 2023, Br J Ophthalmol, PMID 36180177 ([PMC10579186](https://pmc.ncbi.nlm.nih.gov/articles/PMC10579186/))
- van Mazijk 2022, Hum Mutat, PMID 35001458 ([PMC9303208](https://pmc.ncbi.nlm.nih.gov/articles/PMC9303208/))
- Xiao X 2023, J Clin Med, PMID 36769483 ([PMC9917903](https://pmc.ncbi.nlm.nih.gov/articles/PMC9917903/))
- Niu 2024, IOVS, PMID 38517428 ([PMC10981162](https://pmc.ncbi.nlm.nih.gov/articles/PMC10981162/))
- Széll 2021, Orphanet J Rare Dis, PMID 33482870 ([PMC7825233](https://pmc.ncbi.nlm.nih.gov/articles/PMC7825233/))
- Deming 2015, PMID 26284544 ([PMC4544185](https://pmc.ncbi.nlm.nih.gov/articles/PMC4544185/)); PMID 26624493 ([PMC4669854](https://pmc.ncbi.nlm.nih.gov/articles/PMC4669854/))
- Guo 2025 review, PMID 40134578 ([Frontiers](https://www.frontiersin.org/articles/10.3389/fcell.2025.1551135/full))
- Abstract-level only (E-utilities): PMIDs 39420435, 37268727, 41493082, 34966409, 43009556, 38958970, 32215939, 36964802, 41076047, 43074676, 41742148, 42326764
- Databases: [MedGen](https://www.ncbi.nlm.nih.gov/medgen/1618364), [Arizona HODD](https://disorders.eyes.arizona.edu/node/3513), [UniProt P36575](https://uniprot.org/uniprotkb/P36575/entry), HGNC REST, and EBI OLS4 (all ontology CURIEs above were looked up there)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 35 |
| Resolved | 35 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 2 |
| Quoted claims found in source | 2 |
| Quoted claims **not** found in source | 0 |
| Quoted claims with nothing to check against | 1 |
| References weighed for topical relevance | 35 |
| On topic | 30 |
| Off topic | 0 |

### Quotes that could not be checked

There was no text to compare these against, so they are neither confirmed nor contradicted:

- `PMID:37795829`: "variable early-onset myopia"
  - Reference resolved but exposes no abstract or full text to search

All extracted references resolved successfully.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 47 |
| Resolved | 1 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 46 |
| Terms whose name was checked | 1 |
| Terms named correctly | 1 |
| Terms named as a **different** term | 0 |

### Terms the ontology service could not be reached for

45 term(s) could not be checked because the ontology service was unreachable (a timeout, 5xx, 408 or 429), not because anything looks wrong with them. Re-run when the service is reachable -- the label cache resumes, so only the unresolved terms are retried:

- `MONDO:0049221` (4 mentions)
- `HP:0007800` (1 mention)
- `HP:6001439` (1 mention)
- `HP:0500087` (1 mention)
- `HP:0000654` (1 mention)
- `HP:0008323` (1 mention)
- `HP:0000483` (1 mention)
- `HP:0000533` (1 mention)
- `HP:0001423` (2 mentions)
- `HP:0001470` (2 mentions)
- `HP:0011463` (1 mention)
- `HP:0000541` (1 mention)
- `HP:0030856` (1 mention)
- `HP:0011506` (1 mention)
- `HP:0000518` (1 mention)
- `HP:0000486` (1 mention)
- `HP:0000646` (1 mention)
- `GO:0007602` (1 mention)
- `GO:0045744` (1 mention)
- `GO:0002031` (1 mention)
- `GO:0007601` (1 mention)
- `GO:0001750` (2 mentions)
- `GO:0001917` (1 mention)
- `CL:0000573` (2 mentions)
- `CL:0000740` (2 mentions)
- `CL:0000604` (1 mention)
- `CHEBI:16796` (1 mention)
- `CHEBI:18243` (1 mention)
- `UBERON:0000970` (1 mention)
- `UBERON:0010230` (1 mention)
- `UBERON:0000966` (1 mention)
- `UBERON:0000053` (1 mention)
- `UBERON:0001776` (1 mention)
- `UBERON:0001773` (1 mention)
- `UBERON:0001783` (1 mention)
- `UBERON:0001905` (1 mention)
- `CL:0000652` (1 mention)
- `NCIT:C87148` (1 mention)
- `NCIT:C50031` (1 mention)
- `NCIT:C28840` (1 mention)
- `CHEBI:16684` (1 mention)
- `NCIT:C217424` (1 mention)
- `NCIT:C2039` (1 mention)
- `NCIT:C15240` (1 mention)
- `NCBITaxon:10090` (2 mentions)

1 of 47 terms resolved to a current term; the rest could not be looked up either way.