---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-30T12:50:26.068383'
end_time: '2026-12-30T12:55:43.266553'
duration_seconds: 317.2
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Neurodevelopmental Disorder with Achalasia, Polyneuropathy, and Alacrima
  mondo_id: MONDO:0979875
  category: Mendelian
  causal_genes: NDC1
  omim_id: OMIM:621328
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
  web_search_requests: 9
  num_turns: 15
  total_cost_usd: 0.91241686
  session_id: 33319494-67ce-49fd-bb97-e1af35b42fa1
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 109
  retrieval_calls: 107
  assistant_text_blocks: 2
citation_count: 14
reference_validation:
  total_references: 7
  verified: 7
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 2
  quotes_valid: 2
  relevance_assessed: 7
  on_topic: 3
  validator_version: 0.8.0
term_validation:
  total_terms: 76
  verified: 72
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 63
  labels_matching: 63
  not_configured: 3
  not_configured_terms:
  - OMIM:621328
  - DOID:0070807
  - MGI:1920037
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Neurodevelopmental Disorder with Achalasia, Polyneuropathy, and Alacrima
- **MONDO ID:** MONDO:0979875 (if available)
- **Causal gene(s):** NDC1
- **OMIM:** OMIM:621328
- **Synonyms:** not recorded
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Neurodevelopmental Disorder with Achalasia, Polyneuropathy, and Alacrima** covering all of the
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

Let me fetch the full text for specifics.

I've gathered the sources and am now writing the report.

# Neurodevelopmental Disorder with Achalasia, Polyneuropathy, and Alacrima (NEDAPA), caused by NDC1

**How I scoped this:** The report covers the disease with MONDO:0979875 and OMIM:621328, caused by biallelic variants in **NDC1** (NDC1 transmembrane nucleoporin; HGNC:25525 (NDC1); gene OMIM 610115). Almost everything known about it comes from one primary study: Smits et al., *HGG Advances* 2024 (PMID 39003500; PMC11375137). It describes 7 patients from 4 consanguineous families. In this one search session I found no later NDC1 patient reports. Many sections below are therefore marked as having no data, and the frequencies are provisional.

**Evidence limits:**
- I read the main text of PMID 39003500 through a fetch agent, but not its supplementary tables (S1–S3).
- PubMed E-utilities were not available to me. PMIDs that I could not retrieve directly are flagged, and those claims are cited by URL instead.
- The paper's publisher license meant direct quotes had to be short (no more than 125 characters).

---

## 1. Disease Information

**Overview.** NEDAPA is an autosomal recessive condition that looks like triple A (Allgrove) syndrome but lacks the adrenal component. It begins in infancy and combines:
- developmental delay or intellectual disability,
- motor impairment,
- severe motor demyelinating polyneuropathy with secondary axonal damage,
- alacrima (absent tears),
- achalasia or dysphagia.

Adrenal insufficiency is absent (PMID 39003500). Abstract quotes:
- "None of the affected individuals has adrenal insufficiency."
- "This report provides evidence that biallelic NDC1 variants can cause a neurological phenotype similar to triple A syndrome." (Discussion)

The Disease Ontology definition (DOID:0070807, https://disease-ontology.org/term/DOID:0070807/owl) reads: "mild developmental delay/impaired intellectual development, variable achalasia, and peripheral motor polyneuropathy without endocrine abnormalities that has_material_basis_in homozygous mutation in the NDC1 gene."

**Identifiers**

| Resource | ID | Note |
|---|---|---|
| MONDO | MONDO:0979875 (neurodevelopmental disorder with achalasia, polyneuropathy, and alacrima) | Cross-references OMIM:621328 and MedGen 1896133 (checked in OLS4) |
| OMIM | 621328 (disease); 610115 (gene) | |
| Disease Ontology | DOID:0070807 | |
| MedGen | 1896133 | |
| Orphanet | Not found | |
| ICD-10/ICD-11 | No specific code found | |
| MeSH | No specific heading found | |

**Synonyms:**
- NEDAPA (MalaCards, https://www.malacards.org/card/neurodevelopmental_disorder_with_achalasia_polyneuropathy_and_alacrima; UniProt Q9BTX1, https://www.uniprot.org/uniprotkb/Q9BTX1/entry)
- "NDC1-related triple A-like syndrome" (descriptive term from the paper's title)

**Source type.** The data are aggregated case-level findings from one published series (7 patients). No EHR or registry data exist.

## 2. Etiology

- **Cause.** The disease is monogenic, caused by homozygous NDC1 variants in the C-terminal tail of the protein. These variants weaken binding to ALADIN, the protein encoded by AAAS (PMID 39003500).
- **Genetic risk factors.**
  - Inheriting two pathogenic alleles is required.
  - Parental consanguinity was present in all 4 families (PMID 39003500).
  - No susceptibility loci or modifier genes are known.
- **Environmental risk factors.** None reported. The disease is not expected to have environmental causes.
- **Protective factors.** None known, genetic or environmental.
- **Gene–environment interactions.** No data.

## 3. Phenotypes

Frequencies come from Table 1 of PMID 39003500 (n = 7). In all patients, onset was in the first year of life.

| Phenotype | HPO | Frequency | Notes |
|---|---|---|---|
| Motor impairment / motor delay | HP:0001270 (Motor delay) | 7/7 | |
| Intellectual disability | HP:0001249 (Intellectual disability) | 6–7/7 | The text says "all", but Table 1 lists 2-II as "no". Severity ranged from borderline to severe |
| Global developmental delay | HP:0001263 (Global developmental delay) | Most | |
| Clinical signs of polyneuropathy | HP:0007108 (Demyelinating peripheral neuropathy) | 6/7 | EMG-confirmed in 3/7. EMG showed "a motor demyelinating polyneuropathy with secondary axonal injury" |
| Secondary axonal injury | HP:0000764 (Peripheral axonal degeneration) | 3/3 tested by EMG | |
| Hyporeflexia | HP:0001265 (Hyporeflexia) | Common (count not given) | Listed as a feature that separates NDC1 from AAAS in Table 2 |
| Distal muscle hypotrophy (hands and feet) | HP:0003693 (Distal amyotrophy) | 4/7 | Muscle CT in 1-I showed severe gastrocnemius/soleus atrophy with fat infiltration |
| Alacrima / hypolacrima | HP:0000522 (Alacrima) | 5/7 | |
| Dysphagia / achalasia | HP:0002015 (Dysphagia); HP:0002571 (Achalasia) | 5/7 with dysphagia | Formal achalasia diagnosis in 1–2 patients (the text is inconsistent) |
| Choking | HP:0030842 (Choking episodes) | ~5/7 ("near-choking") | |
| Vomiting | HP:0002013 (Vomiting) | Reported | |
| Facial weakness | HP:0010628 (Facial palsy) | 5/7 | |
| Tongue fasciculations | HP:0001308 (Tongue fasciculations) | 4/7 | |
| Hypotonia | HP:0001252 (Hypotonia) | 4/7 | |
| Nasal speech | HP:0001611 (Hypernasal speech) | 4/7 | |
| Growth delay | HP:0001510 (Growth delay) | 4/7 | |
| Tapered fingers | HP:0001182 (Tapered finger) | 3/7 | |
| Hyperkeratosis | HP:0000962 (Hyperkeratosis) | 2/7 | |
| Epilepsy | HP:0001250 (Seizure) | 2/7 | |
| Other autonomic features | HP:0002270 (Abnormality of the autonomic nervous system) | 2/7 | |
| Limited heart-rate variability | HP:0031860 (Abnormal heart rate variability) | 1–2/7 | The text is inconsistent |
| Mild ventricular dilatation on MRI | HP:0002119 (Ventriculomegaly) | 2/7 | Prominent perivascular spaces were also seen. There was no major malformation |
| Facial features | HP:0000494 (Downslanted palpebral fissures); HP:0000218 (High palate); HP:0000384 (Preauricular skin tag) | Isolated cases | Also a long, thin nose |
| Adrenal insufficiency | (absent) | 0/7 | Cortisol and ACTH-stimulation tests were normal |

- **Onset:** HP:0003593 (Infantile onset).
- **Progression:** Not formally characterized. Patients were followed to ages 10–26 years.
- **Quality of life:** No formal measures (EQ-5D, SF-36) have been published. The main burdens follow from the features above: dysphagia with choking risk, motor disability from the neuropathy, intellectual disability, and dry eyes.

## 4. Genetic / Molecular Information

**Gene.** NDC1, HGNC:25525 (NDC1); UniProt Q9BTX1. The protein is a transmembrane nucleoporin with six transmembrane domains. Both of its ends face the pore channel. Its C-terminal tail binds ALADIN and NUP155 (PMID 39003500).

**Reported variants** (all homozygous, all in the C-terminal tail; transcript NM_018087.5):

| Family | cDNA | Effect | Type | gnomAD | In silico |
|---|---|---|---|---|---|
| 1 and 2 (4 patients) | c.892-21G>A | r.892_984del, p.(Ala298_Lys328del) | Deep intronic splice variant (intron 8). Causes exon 9 skipping in about 60% of reads, giving an in-frame 30-amino-acid deletion | Absent (v2.1.1) | SpliceAI Δ 0.27 |
| 3 (2 patients) | c.1706C>T | p.(Ser569Leu) | Missense | Absent | CADD 28.7; PolyPhen2 probably damaging; SIFT tolerated |
| 4 (1 patient) | c.1720G>A | p.(Ala574Thr) | Missense | Absent | CADD 27.1; PolyPhen2 probably damaging |

Source: PMID 39003500.

- **ACMG classification.** Not stated in the main text. ClinVar entries were not retrieved in this session.
- **Panel listing.** PanelApp Australia rates NDC1 "green" (high evidence) on its intellectual disability panel (https://panelapp-aus.org/panels/250/gene/NDC1/).
- **Origin.** All variants are germline. Families 1 and 2 share the same variant, which may point to a shared founder, but the paper does not test this.
- **Functional consequence.** The variants are hypomorphic (partial) loss of function. Structural modeling on the *Xenopus* nuclear pore structure shows that Ala574 directly contacts ALADIN and that Ser569 forms intramolecular contacts. Both changes are predicted to make the NDC1–ALADIN pair less stable. The authors note that the variant "does not directly affect the NDC1 transmembrane domains" (PMID 39003500).
- **Modifier genes, epigenetics, chromosomal abnormalities.** None reported. In family 1, a maternally inherited 215 kb duplication at 3q13 was judged unrelated.

## 5. Environmental Information

There are no known environmental, lifestyle, or infectious contributors. This section does not apply to this disease.

## 6. Mechanism / Pathophysiology

**Causal chain:**

1. Biallelic hypomorphic NDC1 variants in the C-terminal tail (exon 9 skipping, p.Ser569Leu, p.Ala574Thr) **lead to** an NDC1 protein that binds ALADIN less well. This rests on structural modeling and indirect evidence; reduced binding was not measured directly (PMID 39003500).
2. Reduced binding **results in** less ALADIN reaching the nuclear envelope. This was demonstrated in patient fibroblasts by immunofluorescence (n = 2 experiments). It fits earlier work showing NDC1 is ALADIN's main anchor in the nuclear pore (Kind et al. 2009, PMID 19782045) and that NDC1 binding is needed to target ALADIN to pores (BBRC 2009;389(1), https://www.osti.gov/biblio/22199862; I could not retrieve its PMID).
3. In parallel, the mutant NDC1 **leads to** fewer new nuclear pores being inserted after cell division: 4.05 vs 4.58 pores/µm² by 3D-SIM in CDT1-positive cells. Pore distribution during interphase was unchanged (PMID 39003500). This builds on NDC1's known role in pore assembly (Mansfeld et al., *Mol Cell* 2006, https://research-collection.ethz.ch/handle/20.500.11850/23013; I could not retrieve its PMID).
4. **Branch A, inferred:** loss of ALADIN at the pore, as in AAAS-related triple A syndrome, **probably results in** dysfunction of autonomic and secretory tissues: the lacrimal glands (alacrima) and the esophageal myenteric innervation (achalasia). Possible routes include impaired selective nuclear import, which NDC1 depletion causes (OSTI 22199862), or oxidative stress as described for ALADIN. Neither has been shown in NDC1 patients.
5. **Branch B, inferred:** impaired pore function in long-lived peripheral motor neurons and/or Schwann cells **leads to** demyelinating polyneuropathy with secondary axonal loss. That in turn **results in** distal amyotrophy, hyporeflexia, and facial and bulbar weakness (tongue fasciculations, nasal speech). The authors argue that neuropathy without endocrine disease contradicts the idea that triple A neuropathy comes from ACTH-receptor defects (PMID 39003500).
6. **Branch C, inferred:** the effect on the central nervous system **results in** developmental delay or intellectual disability and, in 2/7, epilepsy. The mechanism is unknown.
7. **Missing branch:** adrenal function is spared. The authors suggest that adrenal involvement in AAAS disease depends on ALADIN functions unrelated to the nuclear pore (PMID 39003500).

**Checklist coverage:**
- **Pathways and processes:** GO:0051292 (nuclear pore complex assembly); GO:0090204 (protein localization to nuclear pore); GO:0006606 (protein import into nucleus); GO:0031468 (nuclear membrane reassembly); GO:0051664 (nuclear pore localization); GO:0006406 (mRNA export from nucleus); GO:0042552 (myelination) for the downstream defect, which is inferred.
- **Protein dysfunction:** reduced binding between subunits of a complex. No misfolding or aggregation has been shown.
- **Metabolic, immune, epigenetic, omics:** no data. The only transcriptomic data are diagnostic RNA-seq showing exon 9 skipping, tested with and without cycloheximide. No single-cell, proteomic, or CRISPR-screen data exist for this disease.
- **Cell types:**
  - CL:0000218 (myelinating Schwann cell) and CL:0000100 (motor neuron): inferred.
  - CL:0007011 (enteric neuron): inferred.
  - CL:0002620 (skin fibroblast): the experimental system used.
  - For lacrimal gland secretory cells I found no CL term.

## 7. Anatomical Structures Affected

- **Primary structures:**
  - UBERON:0001021 (nerve), meaning peripheral nerves
  - UBERON:0001817 (lacrimal gland)
  - UBERON:0001043 (esophagus) and UBERON:0004550 (gastroesophageal sphincter)
  - UBERON:0002439 (myenteric nerve plexus): inferred
  - UBERON:0000955 (brain)
- **Secondary structures:**
  - UBERON:0001134 (skeletal muscle tissue), including UBERON:0001388 (gastrocnemius) with neurogenic atrophy
  - UBERON:0001723 (tongue)
  - UBERON:0001647 (facial nerve): inferred from the facial weakness
  - UBERON:0002097 (skin of body), for the hyperkeratosis
- **Spared:** UBERON:0002369 (adrenal gland).
- **Subcellular:** GO:0005643 (nuclear pore); GO:0005635 (nuclear envelope); GO:0031965 (nuclear membrane).
- **Laterality:** The neuropathy is bilateral and length-dependent, with distal predominance.

## 8. Temporal Development

- **Onset:** infancy (first year of life), with insidious onset of feeding problems and delayed development (PMID 39003500).
- **Course:** chronic and lifelong. Patients were assessed between ages 10 and about 26 years.
- **Progression:** whether the neuropathy progresses, and how fast, has not been formally studied. No disease stages are defined.
- **Remission:** none reported.
- **Critical periods:** early feeding and swallowing management is a plausible window for intervention, but it has not been studied.

## 9. Inheritance and Population

- **Inheritance:** HP:0000007 (Autosomal recessive inheritance). All patients are homozygous, and parents and one unaffected sister are heterozygous carriers (PMID 39003500).
- **Prevalence and incidence:** unknown. Seven patients have been reported worldwide.
- **Penetrance:** appears complete in homozygotes within these families.
- **Expressivity:** variable. Intellectual disability ranged from none or borderline to severe, and alacrima was absent in one patient.
- **Anticipation and germline mosaicism:** not reported.
- **Consanguinity:** present in 4/4 families.
- **Founder effect:** possible for c.892-21G>A, which is shared by families 1 and 2, but not shown.
- **Carrier frequency:** all three variants are absent from gnomAD.
- **Ancestry and geography:** not stated in the main text. Co-authors are based in Iran, Germany, and Australia, but family origin should be checked in Supplementary Table S1.
- **Sex ratio:** per-patient sex was not retrieved.

## 10. Diagnostics

- **Genetic testing:**
  - Exome sequencing finds the missense variants.
  - The deep intronic variant c.892-21G>A was **missed by the initial exome sequencing and SNP array**. It was found only after diagnostic RNA-seq showed reduced exon 9 expression, followed by re-analysis of the exome (PMID 39003500).
  - Genome sequencing plus RNA-seq, or minigene testing, is therefore useful for AAAS-negative patients.
  - Relevant NCIT terms: NCIT:C101295 (Whole Exome Sequencing); NCIT:C124261 (Whole Transcriptome Sequencing).
- **Electrophysiology:** NCIT:C38056 (Electromyography). Nerve conduction and EMG show motor demyelinating polyneuropathy with secondary axonal injury.
- **Endocrine tests:** baseline cortisol (CHEBI:17650 (cortisol)) and ACTH-stimulation testing (CHEBI:3892 (corticotropin)) are normal. These separate NEDAPA from AAAS disease.
- **Other tests:**
  - Imaging and contrast swallow or manometry to assess achalasia.
  - Schirmer test for tear production (not explicitly described).
  - Brain MRI, which is normal or shows mild ventriculomegaly.
  - Muscle imaging (CT), which shows distal neurogenic atrophy.
- **Biomarkers, other omics, CMA, karyotype, mtDNA, repeat testing:** not applicable, or no data.
- **Clinical criteria:** none standardized. The authors recommend that "NDC1 variants should be considered in individuals with alacrima, achalasia, and neurological defects, mostly severe peripheral neuropathy" (PMID 39003500).
- **Differential diagnosis:**
  - AAAS-related triple A syndrome: has adrenal insufficiency (about 70–80%) and postural hypotension. Hyporeflexia is listed as an NDC1 feature in Table 2.
  - GMPPA-related alacrima, achalasia, and impaired intellectual development syndrome (MedGen https://www.ncbi.nlm.nih.gov/medgen/1640947).
  - TRAPPC11-related disorders.
  - Other demyelinating Charcot-Marie-Tooth-type neuropathies.
- **Screening:** there is no newborn screening. Cascade carrier testing is possible within families.

## 11. Outcome / Prognosis

- **Survival:** no deaths were reported. Patients were alive at ages 10–26. Life expectancy is unknown.
- **Morbidity:**
  - Motor disability from the neuropathy.
  - Intellectual disability.
  - Dysphagia with near-choking events, a likely aspiration risk (inferred).
  - Growth delay in 4/7.
  - Epilepsy in 2/7.
- **Quality-of-life measures:** none published.
- **Prognostic factors and biomarkers:** none known. Severity may differ by variant (for example, p.Ala574Thr in a patient with severe intellectual disability), but n = 1 per variant is far too few to conclude anything.

## 12. Treatment

There is no disease-specific therapy. Care is supportive and borrowed from triple A syndrome care. In the NDC1 series, the only treatment documented is achalasia surgery in one patient; the type was not specified (PMID 39003500).

| Intervention | NCIT | Evidence for NEDAPA |
|---|---|---|
| Surgery for achalasia, e.g. Heller myotomy | NCIT:C157873 (Heller Myotomy) | Surgery in 1 patient. The type was not specified, so Heller myotomy is extrapolated |
| Esophageal dilation | NCIT:C70908 (Esophageal Dilation) | Extrapolated |
| Botulinum toxin injection | NCIT:C82623 (Botulinum Toxin Type A) | Extrapolated |
| Gastrostomy feeding | NCIT:C52006 (Gastrostomy) | Extrapolated |
| Tear substitutes / lubricating eye drops | No NCIT term found | Extrapolated |
| Physical and occupational therapy | NCIT:C15302 (Physical Therapy); NCIT:C121351 (Occupational Therapy) | Extrapolated, for the neuropathy and motor delay |
| Speech-language therapy | NCIT:C159273 (Speech Language Therapy) | Extrapolated, for nasal speech and dysphagia |
| Antiseizure medication | — | For the 2/7 with epilepsy |
| Genetic counseling | NCIT:C15240 (Genetic Counseling) | Recommended |

- **Pharmacogenomics, gene, cell, or RNA therapy:** none. No clinical trials were found.
- **Monitoring:** periodic adrenal testing is reasonable while the phenotype is still poorly defined, but this is my inference, not a guideline.

## 13. Prevention

- **Primary prevention:** carrier testing and genetic counseling for consanguineous families with a known variant. Prenatal or preimplantation diagnosis is technically possible once familial variants are known.
- **Secondary prevention:** early genetic diagnosis in infants with alacrima, feeding problems, and hypotonia.
- **Tertiary prevention (inferred, not studied):**
  - eye lubrication to prevent corneal damage,
  - managing dysphagia to prevent aspiration and malnutrition,
  - orthotics and physiotherapy for the neuropathy.
- **Vaccines, public health measures, prophylactic drugs:** not applicable.

## 14. Other Species / Natural Disease

- **Natural disease:** no naturally occurring NDC1 disease was found in companion or farm animals (OMIA not specifically searched).
- **Conservation:** NDC1 is conserved from yeast (*Saccharomyces cerevisiae*, NCBITaxon:4932) through *Xenopus laevis* (NCBITaxon:8355) to mammals. In yeast, the Ndc1 interaction network is involved in pore assembly (PMID 19414609).
- **Structural comparison:** the variants were modeled on the *Xenopus* nuclear pore NDC1–ALADIN structure (cited in PMID 39003500).
- **Zoonotic potential:** not applicable.

## 15. Model Organisms

- **Mouse** (*Mus musculus*, NCBITaxon:10090):
  - The *sks* (skeletal fusions with sterility) mutant carries a GG→TT change in exon 6 of *Tmem48*, the mouse Ndc1 gene. It causes aberrant splicing with exon 6 skipping.
  - Phenotype: sterility in both sexes from defective gametogenesis, plus fused vertebrae and ribs. A wild-type genomic transgene fully rescued it.
  - Source: Akiyama et al., *J Biol Chem* 2013;288:31830–41 (PMID 24045954, from search metadata; PMC3814776; MGI https://www.informatics.jax.org/marker/MGI:1920037).
  - A later study links NDC1 with SEPT12 at the spermatid nuclear envelope (CL:0000018 (spermatid)) during spermiogenesis (PMC5133908).
  - **Recapitulation:** poor. No neuropathy, alacrima, or achalasia phenotypes have been reported in *sks* mice, and the patients' skeletal and fertility status is not described. I found no knock-in mouse carrying a patient variant.
- **Cellular models:**
  - Patient skin fibroblasts (CL:0002620 (skin fibroblast)) show reduced ALADIN at the nuclear envelope and reduced pore insertion after division.
  - HEK293T cells were used for the minigene splicing assay.
  - HeLa cells and *Xenopus* egg extracts were used for NDC1 knockdown and depletion in pore-assembly studies (Mansfeld 2006; Kind 2009, PMID 19782045).
- **Zebrafish, fly, worm models:** none found.
- **Gaps:** there are no iPSC-derived motor neuron or Schwann cell models, and no models of lacrimal or enteric involvement.

---

### Sources
- Smits et al. 2024, *HGG Advances*: https://pubmed.ncbi.nlm.nih.gov/39003500/ ; https://pmc.ncbi.nlm.nih.gov/articles/PMC11375137/
- Kind et al. 2009, *BBRC*: https://www.pubmed.gov/19782045/
- NDC1 is required for targeting of ALADIN to nuclear pores (*BBRC* 2009;389): https://www.osti.gov/biblio/22199862
- Mansfeld et al. 2006, *Mol Cell*: https://research-collection.ethz.ch/handle/20.500.11850/23013
- Akiyama et al. 2013, *J Biol Chem*: https://mouseion.jax.org/stfb2013/171 ; MGI: https://www.informatics.jax.org/marker/MGI:1920037
- SEPT12–NDC1 study: https://pmc.ncbi.nlm.nih.gov/articles/PMC5133908
- Yeast Ndc1 interaction network: https://pubmed.ncbi.nlm.nih.gov/19414609/
- Disease Ontology DOID:0070807: https://disease-ontology.org/term/DOID:0070807/owl
- MalaCards: https://www.malacards.org/card/neurodevelopmental_disorder_with_achalasia_polyneuropathy_and_alacrima
- UniProt Q9BTX1: https://www.uniprot.org/uniprotkb/Q9BTX1/entry
- PanelApp Australia: https://panelapp-aus.org/panels/250/gene/NDC1/
- GMPPA-related syndrome (MedGen): https://www.ncbi.nlm.nih.gov/medgen/1640947
- Ontology IDs were checked against EBI OLS4 and HGNC REST.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 7 |
| Resolved | 7 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 2 |
| Quoted claims found in source | 2 |
| Quoted claims **not** found in source | 0 |
| References weighed for topical relevance | 7 |
| On topic | 3 |
| Off topic | 0 |

All extracted references resolved successfully.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 76 |
| Resolved | 72 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 3 |
| Terms whose name was checked | 63 |
| Terms named correctly | 63 |
| Terms named as a **different** term | 0 |

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `OMIM:621328` (2 mentions)
- `DOID:0070807` (6 mentions), reported as "Disease Ontology"
- `MGI:1920037` (3 mentions)

72 of 76 terms resolved to a current term; the rest could not be looked up either way.