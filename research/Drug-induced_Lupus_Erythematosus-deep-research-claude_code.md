---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-26T18:30:23.622868'
end_time: '2026-12-26T18:36:23.495360'
duration_seconds: 359.87
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Drug-induced Lupus Erythematosus
  mondo_id: MONDO:0016474
  category: Complex
  causal_genes: not recorded
  omim_id: not recorded
  synonyms: DILE; drug induced lupus; drug induced lupus erythematosus; drug-induced
    lupus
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
  web_search_requests: 14
  num_turns: 22
  total_cost_usd: 1.12979229
  session_id: 24c50204-12dc-4db0-8501-4d1f46eb4509
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 125
  retrieval_calls: 123
  assistant_text_blocks: 4
citation_count: 35
reference_validation:
  total_references: 24
  verified: 24
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 2
  quotes_valid: 2
  relevance_assessed: 24
  on_topic: 21
  validator_version: 0.8.0
term_validation:
  total_terms: 83
  verified: 2
  not_found: 0
  obsolete: 0
  unverifiable: 79
  confabulation_rate: 0.0
  labels_checked: 2
  labels_matching: 2
  not_configured: 2
  not_configured_terms:
  - DOID:0040093
  - ORDO:231111
  service_unreachable: 73
  obsolescence_unchecked: 1
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Drug-induced Lupus Erythematosus
- **MONDO ID:** MONDO:0016474 (if available)
- **Causal gene(s):** not recorded
- **OMIM:** not recorded
- **Synonyms:** DILE; drug induced lupus; drug induced lupus erythematosus; drug-induced lupus
- **Category:** Complex

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Drug-induced Lupus Erythematosus** covering all of the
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

Bash network access isn't approved, so I'll use web search.

None of the 10 article pages could be read. Every one returned HTTP 203 with a 249-character "Cookies must be enabled" page instead of the article, so I have no abstract text for any of them.

Failed URLs (all HTTP 203, same cookie-wall response):
- https://pubmed.ncbi.nlm.nih.gov/29870500/
- https://pubmed.ncbi.nlm.nih.gov/21513360/
- https://pubmed.ncbi.nlm.nih.gov/30005854/
- https://pubmed.ncbi.nlm.nih.gov/25554102/
- https://pubmed.ncbi.nlm.nih.gov/36182873/
- https://pubmed.ncbi.nlm.nih.gov/19416947/
- https://pubmed.ncbi.nlm.nih.gov/7011656/
- https://pubmed.ncbi.nlm.nih.gov/9259423/
- https://pubmed.ncbi.nlm.nih.gov/32960413/
- https://pubmed.ncbi.nlm.nih.gov/15767026/

This is a permanent block for this fetch tool, so sending the same URLs again would fail the same way. I did not try variants of the URLs.

Title, journal and year for each PMID are the same as in my earlier search-page report, since those came from the search results rather than the article pages. Those are the only details I can confirm. Full abstracts would need either a browser that accepts cookies, or a different access route such as NCBI's E-utilities. I can try E-utilities if you approve it, though it is a different endpoint from the one you asked for.

E-utilities returned all 10 records in one response, so no batch splitting was needed. I cannot give full verbatim abstracts, because the source is not on the preapproved list and I am limited to quotes of 125 characters or fewer. Below are the title, journal and year for each PMID, a paraphrase of the abstract, and the key numeric sentences quoted within that limit.

Final URL read: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=29870500,21513360,30005854,25554102,36182873,19416947,7011656,9259423,32960413,15767026&rettype=abstract&retmode=text

1. **29870500**, "Drug-induced lupus erythematosus: an update on drugs and mechanisms." Curr Opin Rheumatol, 2018. The review covers proton pump inhibitor-induced subacute cutaneous cases and mechanisms, and suggests neutrophil extracellular trap formation as a possible mechanism for procainamide and hydralazine. Numeric sentences: "including 12 (41.4%) systemic DILE." Also "Antitumor necrosis factor (anti-TNF) drugs were the most frequently (41.7%) reported to introduce systemic DILE in these cases." And "Chemotherapeutic drugs were the most common drug class (54.5%) involved in subacute cutaneous lupus erythematosus".

2. **21513360**, "Drug-induced lupus erythematosus: incidence, management and prevention." Drug Saf, 2011. Paraphrase: procainamide and hydralazine were early high-risk drugs, and TNF-alpha inhibitors and interferons are newer associations. Diagnosis needs a temporal link between drug and symptoms, and symptoms usually resolve after stopping the drug. The abstract has no percentages.

3. **30005854**, "Drug-induced lupus: Traditional and new concepts." Autoimmun Rev, 2018. Paraphrase: traditional agents include procainamide, hydralazine and quinidine, and TNF-alpha inhibitors are increasingly recognised. Traditional agents may boost neutrophil responses and NET formation. The abstract has no numbers.

4. **25554102**, "Drug-induced lupus." Expert Opin Drug Saf, 2015. Paraphrase: drug-induced lupus is reversible on stopping the drug. Proposed mechanisms include adaptive immune autoreactivity, complement, HLA allotypes, acetylator phenotype and reactive metabolites. The abstract has no numbers.

5. **36182873**, "The incidence, clinical characteristics and serological characteristics of anti-tumor necrosis factor-induced lupus in patients with inflammatory bowel disease: A systematic review and meta-analysis." Int Immunopharmacol, 2022. Numeric sentences: "The pooled ATIL incidence rate in IBD patients treated with anti-TNF-α agents was 2.5%." "The pooled ATIL incidence rate in UC and CD patients treated with anti-TNF-α agents was 1.5% and 1.8%, respectively." "The pooled ANA rate in IBD patients treated with anti-TNF-α agents was 97.3%." The abstract also reports the infliximab and adalimumab rates, and arthritis, mucocutaneous, myalgia and fatigue rates. It states that ten studies were included.

6. **19416947**, "Anti-TNF-induced lupus." Rheumatology (Oxford), 2009. Paraphrase: anti-TNF-induced lupus is rare. Cutaneous, renal and cerebral involvement and dsDNA antibodies are more common than in classical drug-induced lupus. Stopping anti-TNF therapy usually resolves symptoms, and steroids or immunosuppression may be needed in severe cases. The abstract has no numbers.

7. **7011656**, "Acetylator phenotype and lupus erythematosus." Clin Pharmacokinet, 1981. Paraphrase: slow acetylators have a higher incidence of procainamide- and hydralazine-induced lupus. The abstract also suggests a possible link between slow acetylation and idiopathic lupus. It has no numbers.

8. **9259423**, "Mechanisms of drug-induced lupus. IV. Comparison of procainamide and hydralazine with analogs in vitro and in vivo." Arthritis Rheum, 1997. Numeric sentence: "Pca and Hyd were more potent than their analogs or HU in all 3 assays." Paraphrase: the study compared procainamide and hydralazine with structural analogs on LFA-1 overexpression and T-cell autoreactivity.

9. **32960413**, "Systematic Review: Monoclonal Antibody-Induced Subacute Cutaneous Lupus Erythematosus." Drugs R D, 2020. Numeric sentences: "From 40 papers, we identified 52 cases of mAb-induced SCLE," and "Fifty percent of cases were induced by anti-tumour necrosis factor (TNF)-ɑ agents." The abstract also says the cohort was 73% female with a median age of 61 years, and that checkpoint inhibitors and anti-TNF agents showed elevated rates.

10. **15767026**, "Drug-induced lupus." Toxicology, 2005. Quote: "Drug-induced lupus has been reported as a side-effect of long-term therapy with over 40 medications." Paraphrase: oxidative metabolites are proposed triggers, and the abstract discusses thymic T-cell tolerance supported by a procainamide metabolite mouse model. It has no other percentages.

I'm writing up the report now from the sources I retrieved.

# Drug-induced Lupus Erythematosus (MONDO:0016474): Research Report

**How this report was built and its limits.** The report covers MONDO:0016474 (drug-induced lupus erythematosus), a complex, non-Mendelian disease. **No causal gene is recorded, and none exists**: an exposure to a drug causes the disease, and the patient's genetic background changes the risk. The host factors best supported by evidence are slow acetylator status (the *NAT2* gene, HGNC:7646), HLA-DR4 (*HLA-DRB1*, HGNC:4948) and complement C4 null alleles (*C4A*, HGNC:1323).

- **Tool limits.** PubMed article pages refused automated access (a cookie wall). Abstracts came through NCBI E-utilities, but I could only paraphrase them and quote up to about 125 characters. Some facts come from secondary web sources (StatPearls, PMC full texts, conference abstracts), and those are cited by URL.
- **Ontology terms** were checked against EBI OLS4 in this session. Concepts with no suitable term are left without one.
- **Evidence type** is marked as [human clinical], [mouse], [in vitro] or [pharmacovigilance].

---

## 1. Disease Information

**Overview.** Drug-induced lupus is a lupus-like autoimmune syndrome. It appears after a period of exposure to a drug and goes away after the drug is stopped.
- One review states: "Drug-induced lupus has been reported as a side-effect of long-term therapy with over 40 medications" (PMID 15767026, Toxicology 2005).
- A 2015 review describes the disease as reversible once the drug is withdrawn. It lists adaptive autoreactivity, complement, HLA type, acetylator phenotype and reactive metabolites as proposed mechanisms (PMID 25554102).
- A 2011 Drug Safety review says diagnosis needs a time link between the drug and the symptoms, and that symptoms usually resolve after the drug is stopped (PMID 21513360).

**Clinical forms.**
1. Systemic drug-induced lupus. This is the classic form, caused by drugs such as procainamide and hydralazine.
2. Drug-induced subacute cutaneous lupus erythematosus, MONDO:0015573 (subacute cutaneous lupus erythematosus).
3. Drug-induced chronic cutaneous lupus. This form is rare.
4. Anti-TNF-induced lupus, a distinct subtype.

A 2018 review of cases reported "12 (41.4%) systemic DILE" (PMID 29870500).

**Identifiers**

| Resource | ID | Source |
|---|---|---|
| MONDO | MONDO:0016474 (drug-induced lupus erythematosus) | OLS4 |
| Parent concept | MONDO:0007915 (systemic lupus erythematosus) | OLS4 |
| ICD-10 | M32.0, "Drug-induced systemic lupus erythematosus" (code the drug separately) | [gesund.bund.de](https://gesund.bund.de/en/icd-code-search/m32-0); [AAPC](https://aapc.com/codes/icd-10-codes/M32.0) |
| ICD-11 | 4A40.1 per CISMeF (please check in the WHO browser) | [CISMeF](https://www.cismef.org/page/detail/en/ICD11_SC_1239818910) |
| Disease Ontology / Orphanet | DOID:0040093; it cross-references ORDO:231111, which I have not confirmed on Orphanet itself | [MGI](https://www.informatics.jax.org/disease/DOID:0040093) |
| MeSH | Not retrieved in this session | — |

**Synonyms:** DILE; DIL; drug-induced lupus; drug-induced systemic lupus erythematosus.

**Data provenance:** The information here comes from aggregated disease-level literature: case series, pharmacovigilance databases, cohorts and reviews. None of it comes from individual electronic health records.

---

## 2. Etiology

### Causal factors
The disease is caused by exposure to a drug.

**Classic high-risk drugs**
- CHEBI:8428 (procainamide)
- CHEBI:5775 (hydralazine)

**Other drugs**
- CHEBI:28593 (quinidine)
- CHEBI:6030 (isoniazide)
- CHEBI:61058 (alpha-methyl-L-dopa), i.e. methyldopa
- CHEBI:3647 (chlorpromazine)
- CHEBI:50694 (minocycline)
- CHEBI:9448 (terbinafine)
- TNF inhibitors: CHEBI:749571 (infliximab), CHEBI:749494 (adalimumab), CHEBI:4875 (etanercept)
- Interferons
- Proton pump inhibitors, e.g. CHEBI:7772 (omeprazole)
- CHEBI:5778 (hydrochlorothiazide), associated with the subacute cutaneous form
- Immune checkpoint inhibitors

Supporting sources:
- The 2011 and 2018 reviews name procainamide, hydralazine and quinidine as traditional causes, with TNF inhibitors and interferons as newer ones (PMID 21513360; PMID 30005854).
- **WHO VigiBase study** (Arnaud et al., Ann Rheum Dis 2019; PMID 30793701) [pharmacovigilance]:
  - 12,166 case reports were screened, and 8,163 reports on **118 suspected drugs** showed a disproportionality signal. 42 of these drugs had not been reported before.
  - The link was rated **definite for 9 drugs**: procainamide, hydralazine, minocycline, quinidine, isoniazid, terbinafine, methyldopa, dihydralazine and chlorpromazine. It was rated probable for 19 and possible for 45.
  - Anti-TNF agents had the most cases. Procainamide and hydralazine had the strongest disproportionality.
  - Source: [pubmed.gov/30793701](https://www.pubmed.gov/30793701/); [MDedge](https://mdedge.com/content/list-medications-linked-drug-induced-lupus-expands)
- **Drug classes in a 2018 case review** (PMID 29870500):
  - "Antitumor necrosis factor (anti-TNF) drugs were the most frequently (41.7%) reported to introduce systemic DILE"
  - "Chemotherapeutic drugs were the most common drug class (54.5%) involved in subacute cutaneous lupus erythematosus"

### Risk factors

**Genetic / host risk factors [human clinical]**
- **Slow acetylator phenotype (*NAT2*).** Slow acetylators have a higher incidence of procainamide- and hydralazine-induced lupus (PMID 7011656, Clin Pharmacokinet 1981). A 2020 systematic review found five supporting studies for hydralazine ([PMC7606720](https://pmc.ncbi.nlm.nih.gov/articles/PMC7606720)).
- **HLA-DR4 (*HLA-DRB1*).** One review reports HLA-DRw4 in 73% of patients with hydralazine-induced lupus, higher than in idiopathic SLE ([PMC7606720 and related reviews](https://pmc.ncbi.nlm.nih.gov/articles/PMC7606720)). Batchelor et al. (Lancet 1980) reported that HLA-DR and sex affect susceptibility. I did not retrieve that paper's abstract.
- **Complement C4 null alleles.** In a 1989 Lancet study, 16 of 21 patients with hydralazine-induced lupus (76%) had at least one C4 null allele, compared with 35 of 82 controls (43%). HLA-DR4 was also more frequent in the patients (summarised in [Oxford Exp Med listing](https://www.expmedndm.ox.ac.uk/publications/66919)). I did not retrieve a PMID for this study.
- **No GWAS data.** I found no genome-wide association data or GWAS Catalog entry specific to drug-induced lupus.

**Exposure and demographic risk factors**
- **Dose and duration (hydralazine).** Cameron & Ramsay followed 281 patients ([BMJ 1984;289:410](https://www.bmj.com/content/289/6442/410)):
  - Incidence was 0% at 50 mg/day, 5.4% at 100 mg/day and 10.4% at 200 mg/day.
  - The overall 3-year incidence was 6.7%.
- **Female sex (hydralazine).** In the same cohort, incidence was 11.6% in women and 2.8% in men, rising to 19.4% in women taking 200 mg/day.
- **Older age** for most drugs (see section 9).
- **Minocycline.** Cases occur mostly in young women treated for acne ([PMC2349841 and related](https://pmc.ncbi.nlm.nih.gov/articles/PMC2349841)).
- **Proton pump inhibitors.** Older patients are more often affected. Anti-Ro52 antibodies and lower-limb involvement point to PPI-induced disease (ACR 2019 case–control abstract, [acrabstracts](https://acrabstracts.org/abstract/proton-pump-inhibitor-induced-subacute-cutaneous-lupus-erythematosus-clinical-characteristics-and-outcomes-case-control-study/)).

### Protective factors
- **Genetic:** I retrieved no data. By implication, a fast acetylator phenotype goes with a lower risk from procainamide and hydralazine (PMID 7011656), but no study framed it as protective.
- **Environmental:** Avoiding the drug, using the lowest effective hydralazine dose, and avoiding minocycline in people with SLE or a first-degree relative with SLE. These come from reviews and are expert opinion.

### Gene–environment interaction
The clearest example combines a *NAT2* slow acetylator genotype with exposure to an arylamine or hydrazine drug, such as procainamide, hydralazine or isoniazid. In slow acetylators more of the drug goes through oxidative metabolism, which produces reactive metabolites (PMID 7011656; PMID 15767026).

HLA-DR4 and C4 null alleles add to the risk on top of drug dose and female sex.

---

## 3. Phenotypes

The disease is generally milder than idiopathic SLE. Severe kidney, brain or vasculitic involvement is uncommon ([StatPearls NBK441889](https://www.ncbi.nlm.nih.gov/books/NBK441889/)).

| Phenotype | HPO | Frequency / comments | Source |
|---|---|---|---|
| Joint pain | HP:0002829 (Arthralgia) | Most common feature, often the first; up to ~90% | [StatPearls](https://www.ncbi.nlm.nih.gov/books/NBK441889/); [US Pharmacist](https://uspharmacist.com/article/identifying-drug-induced-lupus) |
| Joint inflammation | HP:0001369 (Arthritis) | Common; worsening arthritis in anti-TNF cases | [PMC review](https://pmc.ncbi.nlm.nih.gov/articles/PMC3561694) |
| Muscle pain | HP:0003326 (Myalgia) | About 50% | US Pharmacist |
| Fever | HP:0001945 (Fever) | Common constitutional symptom | StatPearls |
| Weight loss | HP:0001824 (Weight loss) | Common | StatPearls |
| Fatigue | HP:0012378 (Fatigue) | Common in anti-TNF lupus | PMID 36182873 |
| Pleurisy | HP:0002102 (Pleuritis) | Serositis; classic with procainamide | StatPearls |
| Pericarditis | HP:0001701 (Pericarditis) | Serositis; less frequent | StatPearls |
| Pleural effusion | HP:0002202 (Pleural effusion) | With serositis | StatPearls |
| Rash / skin lesions | HP:0000988 (Skin rash) | Main feature of the SCLE form; more frequent in anti-TNF lupus | PMID 19416947; PMID 32960413 |
| Photosensitivity | HP:0000992 (Cutaneous photosensitivity) | SCLE form | PMID 32960413 |
| ANA | HP:0003493 (Antinuclear antibody positivity) | Nearly universal; 97.3% in anti-TNF lupus in IBD | PMID 36182873 |
| Anti-histone antibodies | HP:0033558 (Anti-histone antibody positivity) | >75% (some sources say ≥95%); not specific | [US Pharmacist](https://uspharmacist.com/article/identifying-drug-induced-lupus); PMID 35383534 |
| Anti-dsDNA | HP:0020151 (Anti-dsDNA antibody positivity) | Rare in classic drug-induced lupus; common in anti-TNF lupus (~70–90% in one review table) | PMID 19416947; [PMC3561694](https://pmc.ncbi.nlm.nih.gov/articles/PMC3561694) |
| Low complement | No HPO term found | ~59% in anti-TNF lupus (one review); uncommon in classic forms | PMC3561694 |
| Anemia, low white count, low platelets | HP:0001903 (Anemia); HP:0001882 (Decreased total leukocyte count); HP:0001873 (Thrombocytopenia) | Uncommon; leukopenia described as rare | StatPearls |
| Glomerulonephritis | HP:0000099 (Glomerulonephritis) | Rare; more common in anti-TNF lupus and hydralazine ANCA overlap | PMID 19416947; [PMC5895152](https://pmc.ncbi.nlm.nih.gov/articles/PMC5895152) |
| Vasculitis | HP:0002633 (Vasculitis) | Rare in drug-induced lupus; MPO-ANCA vasculitis with hydralazine, minocycline and anti-TNF | Ramos-Casals ([J Rheum](https://www.jrheum.org/content/37/1/204)) |
| Hepatomegaly, splenomegaly, lymphadenopathy | HP:0002240 (Hepatomegaly); HP:0001744 (Splenomegaly); HP:0002716 (Lymphadenopathy) | Occasional; frequency not retrieved | — |
| Raised ESR | HP:0003565 (Elevated erythrocyte sedimentation rate) | Common; frequency not retrieved | — |
| Antiphospholipid antibodies | HP:0003613 (Antiphospholipid antibody positivity) | Reported; frequency not retrieved | — |

**Onset, severity and course.**
- Onset is in adulthood.
- In VigiBase the median time from starting the drug to onset was 172 days, and the median age at onset was 49 years (PMID 30793701).
- Minocycline cases appear about 2 years into therapy, and sometimes up to 6 years ([PMC2349841](https://pmc.ncbi.nlm.nih.gov/articles/PMC2349841)).
- Symptoms are usually mild to moderate. VigiBase classed 55.4% of reports as serious (PMID 30793701).
- The disease improves over weeks to months after the drug is withdrawn.

**Quality of life.** I found no EQ-5D, SF-36 or disease-specific QoL data. Joint pain, muscle pain and fatigue would be expected to limit daily function while the disease is active. This is an inference, not a measured result.

---

## 4. Genetic / Molecular Information

- **Causal genes:** None. This is not a monogenic disease, there are no ClinVar pathogenic variants, and ACMG classification does not apply.
- **Susceptibility and modifier genes:**
  - *NAT2* (HGNC:7646). The slow acetylator phenotype is a germline, common polymorphic trait, and slow acetylation means reduced enzyme function (PMID 7011656). Specific alleles and gnomAD frequencies were not retrieved in this session.
  - *HLA-DRB1* (HGNC:4948), the DR4 group.
  - *C4A* (HGNC:1323) / C4 null alleles, meaning genes that make no protein. The study counted both C4A and C4B null alleles.
- **Proteins acted on by the drugs:**
  - *DNMT1* (HGNC:2976). Procainamide competitively inhibits DNMT1 [in vitro].
  - *MPO* (HGNC:7218). Neutrophil myeloperoxidase turns the drugs into reactive metabolites, and anti-MPO antibodies appear in the hydralazine and minocycline overlap syndromes (PMID 15767026; [PMC5895152](https://pmc.ncbi.nlm.nih.gov/articles/PMC5895152)).
  - *TNF* (HGNC:11892), the target of anti-TNF agents.
- **Epigenetics:** Procainamide and hydralazine reduce DNA methylation in CD4+ T cells, which is a central mechanism (see section 6). Procainamide inhibits DNMT1 directly. Hydralazine inhibits PKCδ, which lowers ERK signalling and stops DNMT1 from being upregulated ([PMC4141415 / Richardson reviews](https://pmc.ncbi.nlm.nih.gov/articles/PMC4141415)).
- **Chromosomal abnormalities:** Not applicable.

---

## 5. Environmental Information

- **Environmental factors:** Medicines are the cause (section 2). The 2005 Toxicology review proposes oxidative drug metabolites as the triggers (PMID 15767026).
- **Lifestyle factors:** No data retrieved.
- **Infectious agents:** None is causal. Isoniazid-induced disease happens in the setting of tuberculosis treatment, but the infection itself has not been shown to contribute.

---

## 6. Mechanism / Pathophysiology

### Ordered causal chain

1. **Drug exposure.** The patient takes an arylamine or hydrazine drug (procainamide, hydralazine, isoniazid), or a newer biologic (anti-TNF, interferon, checkpoint inhibitor), for months.

2. **Branch A, classic small-molecule drugs.** Being a slow acetylator (*NAT2*) shifts metabolism toward oxidation. Activated neutrophils and monocytes oxidise the drugs through MPO/H₂O₂, which **results in** reactive metabolites such as procainamide-hydroxylamine (PMID 15767026; PMID 7011656). [human clinical + in vitro]
   - **3A.** The reactive metabolite disrupts central tolerance in the thymus. Chromatin-reactive T cells escape negative selection (GO:0045060, negative thymic T cell selection). [mouse: intrathymic procainamide-hydroxylamine; Kretz-Rommel, Duncan & Rubin, [JCI 1997](https://www.jci.org/articles/view/119356)]
   - **3B (in parallel).** The parent drug inhibits DNA methylation in mature CD4+ T cells: procainamide inhibits DNMT1, and hydralazine blocks PKCδ→ERK→DNMT1. This **leads to** DNA hypomethylation and overexpression of genes such as LFA-1, which makes the T cells autoreactive (PMID 9259423: "Pca and Hyd were more potent than their analogs or HU in all 3 assays"; Quddus et al., [JCI 1993](https://jci.org/articles/view/116576)). [in vitro + mouse adoptive transfer]
   - **3C (in parallel).** Procainamide (acting through muscarinic receptors) and hydralazine (acting through intracellular calcium release) **trigger** neutrophil extracellular trap formation (GO:0140645). This needs NADPH oxidase and PAD4, and it exposes histone–DNA complexes as autoantigens (PMID 29121457; [PMC5826843](https://pmc.ncbi.nlm.nih.gov/articles/PMC5826843)). [in vitro; the causal role in humans is inferred]

4. **Branch B, anti-TNF agents.** The proposed mechanism is that blocking TNF shifts the immune balance toward type I interferon, causes apoptosis that releases nucleosomes, and suppresses Th1 responses in favour of Th2. **This step is inferred, not proven.** In my sources it is supported only by the different serology (anti-dsDNA, low complement) (PMID 19416947; PMID 36182873).

5. **Autoreactive T cells help B cells** (GO:0042110, T cell activation; GO:0042113, B cell activation). This **results in** IgG autoantibodies against chromatin, especially the (H2A-H2B)-DNA complex. In the mouse model these antibodies closely matched those seen in procainamide-induced lupus, and there was "No evidence for polyclonal B cell activation" ([JCI 1997](https://www.jci.org/articles/view/119356)).

6. **Immune complexes form and are deposited** (GO:0097281, immune complex formation), followed by an inflammatory response (GO:0006954). This **leads to** arthritis, serositis and rash. Adoptive transfer of drug-treated T cells in mice produced immune-complex glomerulonephritis and IgG at the dermal–epidermal junction ([JCI 1993](https://jci.org/articles/view/116576)).

7. **Withdrawing the drug removes the driver.** The T-cell and neutrophil effects stop, and symptoms resolve over weeks to months. Autoantibodies may take longer to disappear (PMID 21513360).

Steps 3A–3C are upstream and act in parallel. Steps 5–6 are the shared downstream effects.

### Checklist details
- **Cell types:**
  - CL:0000624 (CD4-positive, alpha-beta T cell): DNA hypomethylation, autoreactivity
  - CL:0000775 (neutrophil): drug oxidation, NETs
  - CL:0000576 (monocyte) and CL:0000235 (macrophage): drug oxidation, antigen presentation
  - CL:0000236 (B cell): autoantibody production
  - CL:0000784 (plasmacytoid dendritic cell): type I interferon (inferred, especially for the anti-TNF and interferon forms)
  - CL:0000312 (keratinocyte): target in the SCLE form
- **GO processes:**
  - GO:0141119 (chromosomal DNA methylation maintenance following DNA replication), which is the process DNMT1 inhibition disrupts
  - GO:0140645, GO:0045060, GO:0042110, GO:0042113, GO:0097281, GO:0006954 (named above)
  - GO:0006915 (apoptotic process): chlorpromazine causes apoptosis in activated lymphoblasts [in vitro; PMID 11014349, title only retrieved]
- **Metabolic changes:** The main change is in drug metabolism (N-acetylation by NAT2 versus oxidation). No metabolomic or lipidomic data were found.
- **Omics, single-cell, spatial, CRISPR studies:** None specific to drug-induced lupus were found in this session.

---

## 7. Anatomical Structures Affected

- **Primary sites:**
  - UBERON:0002217 (synovial joint)
  - UBERON:0002097 (skin of body), mainly in the SCLE form
  - Serosa: UBERON:0000977 (pleura) and UBERON:0002407 (pericardium)
  - UBERON:0000178 (blood): autoantibodies and cytopenias
- **Secondary or less common sites:**
  - UBERON:0002113 (kidney): rare, but more common in anti-TNF lupus and hydralazine ANCA overlap
  - UBERON:0002048 (lung): pneumonitis, pulmonary–renal syndrome with hydralazine
  - Liver: autoimmune hepatitis with minocycline
- **Mechanism site:** UBERON:0002370 (thymus) [mouse]
- **Subcellular level:** The autoantigens are in the nucleus (histone–DNA, chromatin). I did not retrieve GO Cellular Component IDs, so none are assigned.
- **Laterality:** Systemic and generally symmetric (arthralgia, photosensitive rash). Not specifically documented.

---

## 8. Temporal Development

- **Onset:** Adult or older adult. Onset is subacute, after months to years of exposure (median 172 days in VigiBase; PMID 30793701). For checkpoint-inhibitor SCLE, a median of 3 doses came before onset (PMID 32960413).
- **Course:** Self-limited once the drug is withdrawn. There are no formal disease stages.
  - Monoclonal-antibody-induced SCLE lasted a median of 7 weeks after the drug was stopped (PMID 32960413).
  - Checkpoint-inhibitor SCLE can be delayed or prolonged even after stopping the drug ([Front Med 2024](https://www.frontiersin.org/journals/medicine/articles/10.3389/fmed.2024.1334718/pdf)).
  - Re-exposure causes relapse. PPI rechallenge brought SCLE back ([PMC4914530](https://pmc.ncbi.nlm.nih.gov/articles/PMC4914530)).
- **Window for intervention:** Recognising the disease early and stopping the drug. Delays risk organ damage in the vasculitic overlap forms.

---

## 9. Inheritance and Population

- **Incidence:** About 15,000–30,000 US cases a year. Drug-induced cases may make up as many as 10% of new SLE cases ([StatPearls NBK441889](https://www.ncbi.nlm.nih.gov/books/NBK441889/); [US Pharmacist](https://uspharmacist.com/article/identifying-drug-induced-lupus)).
- **Drug-specific incidence:**
  - Hydralazine: 6.7% over 3 years, depending on dose (BMJ 1984).
  - Anti-TNF lupus in inflammatory bowel disease: "The pooled ATIL incidence rate in IBD patients treated with anti-TNF-α agents was 2.5%". It was 1.5% in ulcerative colitis and 1.8% in Crohn's disease (PMID 36182873; 10 studies).
  - Anti-TNF agents generally: up to ~50% develop autoantibodies, but fewer than 1% develop clinical lupus (review summary, [StatPearls](https://www.ncbi.nlm.nih.gov/books/NBK441889/)).
- **Inheritance:** Multifactorial, a pharmacogenetic predisposition plus the drug exposure. Penetrance, anticipation, mosaicism, founder effects, consanguinity and carrier frequency are **not applicable**.
- **Demographics:**
  - Median age at onset is 49 years in VigiBase (PMID 30793701).
  - The monoclonal-antibody SCLE cohort was 73% female, median age 61 (PMID 32960413).
  - Minocycline cases mostly occur in women around 20 years old.
  - The sex ratio is closer to even than in idiopathic SLE, but it is female-predominant for hydralazine (11.6% vs 2.8%).
  - Geographic or ethnic distribution was not retrieved.

---

## 10. Diagnostics

**No validated diagnostic criteria exist.** "standardized criteria for the diagnosis of drug-induced lupus have not been established" (2011 review, quoted via search summary). Commonly used working requirements are:
1. Continued exposure to the drug before symptoms began.
2. At least one clinical feature of lupus with a positive ANA.
3. No history of SLE.
4. Improvement after withdrawal, and recurrence on rechallenge.

(PMID 21513360; [PMC2349841](https://pmc.ncbi.nlm.nih.gov/articles/PMC2349841))

**Laboratory tests**
- ANA (HEp-2): nearly always positive.
- Anti-histone antibodies: sensitive but not specific; ~75% in idiopathic SLE as well (PMID 35383534; [PMC8108775](https://pmc.ncbi.nlm.nih.gov/articles/PMC8108775)).
- Anti-dsDNA and complement C3/C4: usually normal in classic drug-induced lupus, often abnormal in anti-TNF lupus (PMID 19416947).
- Anti-Ro/SSA (Ro52): in SCLE, including PPI-induced SCLE.
- MPO-ANCA: when hydralazine, minocycline or anti-TNF vasculitis is suspected.
- Complete blood count, ESR/CRP, urinalysis, creatinine.

**Imaging and functional tests:** Chest X-ray or echocardiography for serositis.

**Biopsy**
- Skin: interface dermatitis in SCLE.
- Kidney: needed to tell lupus nephritis apart from pauci-immune ANCA glomerulonephritis. The pauci-immune form lacks immunoglobulin and complement deposits ([PMC5895152](https://pmc.ncbi.nlm.nih.gov/articles/PMC5895152)).

**Genetic and omics testing:** No genetic testing is recommended. WES, WGS, panels, CMA, karyotype, FISH, mtDNA and repeat-expansion testing are not applicable. Acetylator phenotyping is possible but is not standard care.

**Differential diagnosis**
- Idiopathic SLE: more kidney and CNS disease, anti-dsDNA, low complement, persists after drug withdrawal.
- Drug-induced ANCA vasculitis: high-titre MPO-ANCA, pauci-immune glomerulonephritis.
- Rheumatoid arthritis or the underlying disease flaring (for anti-TNF users).
- Viral arthritis.
- Other drug eruptions.

**Screening:** No population screening. Clinical monitoring of patients on high-risk drugs is reasonable. Routine ANA monitoring is of uncertain value because many patients develop asymptomatic ANA.

---

## 11. Outcome / Prognosis

- **Mortality:** Low for classic drug-induced lupus. Specific survival statistics were not retrieved.
  - Hydralazine-associated ANCA vasculitis is more serious. In one series, 3 of 7 patients reached end-stage kidney disease ([PMC5895152](https://pmc.ncbi.nlm.nih.gov/articles/PMC5895152)). In the MGH cohort, 2 of 10 died and 3 needed dialysis within 6 months.
  - Minocycline-related lupus with hepatitis included 2 deaths from pancytopenia and liver failure in one series ([PMC2349841](https://pmc.ncbi.nlm.nih.gov/articles/PMC2349841)).
- **Recovery:** Usually complete after the drug is withdrawn (PMID 21513360; PMID 25554102). Severe anti-TNF lupus may need steroids or immunosuppressants (PMID 19416947).
- **Prognostic factors (qualitative):** Worse outcomes go with kidney involvement, MPO-ANCA vasculitic overlap, and slow recognition of the disease.
- **QoL and disability data:** Not available.

---

## 12. Treatment

- **First line: stop the drug that caused it.** I found no suitable NCIT term. The candidate NCIT:C35046 means "Substance Withdrawal Syndrome", a different concept, so it is not assigned.
- **Symptom control:** NCIT:C257 (Nonsteroidal Antiinflammatory Drug) for joint pain, muscle pain and serositis.
- **Skin and joint disease:** NCIT:C557 (Hydroxychloroquine), CHEBI:5801 (hydroxychloroquine). Topical steroids for SCLE.
- **Systemic corticosteroids** for serositis or more severe disease: NCIT:C770 (Prednisone), CHEBI:8382 (prednisone). Oral and topical corticosteroids were the most common treatments for monoclonal-antibody SCLE (PMID 32960413).
- **Steroid-sparing or immunosuppressive drugs** for organ involvement, especially kidney disease or the ANCA overlap:
  - NCIT:C290 (Azathioprine), CHEBI:2948 (azathioprine)
  - NCIT:C1468 (Mycophenolate Mofetil)
  - NCIT:C642 (Methotrexate)
  - Cyclophosphamide or rituximab for ANCA vasculitis (from case series)
- **Switching anti-TNF agents:** Some patients have tolerated a switch to another anti-TNF or another biologic class. This comes from case series; the specific evidence was not retrieved.
- **Pharmacogenomics:** NAT2 acetylator status affects risk from hydralazine, procainamide and isoniazid (PMID 7011656). I did not retrieve any CPIC guideline specific to drug-induced lupus.
- **Advanced therapies (gene, cell, RNA, targeted):** Not applicable. No trials (NCT numbers) were identified.
- **Response:** High remission rates after withdrawal are described qualitatively. Response percentages were not retrieved.

---

## 13. Prevention

- **Primary prevention:**
  - Use the lowest effective hydralazine dose (≤100 mg/day carries lower risk; BMJ 1984).
  - Take care with slow acetylators on high doses.
  - Avoid minocycline in patients with SLE or a family history of it.
  - Consider alternatives in people at higher risk.
- **Secondary prevention:** Recognise the disease early and stop the drug.
- **Tertiary prevention:** Do not rechallenge with the drug (recurrence after rechallenge is documented for PPIs, [PMC4914530](https://pmc.ncbi.nlm.nih.gov/articles/PMC4914530)). Avoid closely related drugs.
- **Other:** Vaccination, genetic screening, prenatal or carrier testing and public-health measures are not applicable. Pharmacovigilance reporting is the main population-level tool (PMID 30793701).

---

## 14. Other Species / Natural Disease

I found no naturally occurring drug-induced lupus in animals in this session, and no OMIA entry. Hydralazine-induced lupus-like disease in dogs was not retrieved.

---

## 15. Model Organisms

| Model | Organism | Method | Recapitulation | Source |
|---|---|---|---|---|
| Intrathymic procainamide-hydroxylamine | NCBITaxon:10090 (Mus musculus), C57BL/6×DBA/2 F1 | Two intrathymic injections of the reactive metabolite | IgM anti-denatured DNA, then IgG anti-chromatin from 3 weeks after the second injection, lasting months; specific for (H2A-H2B)-DNA, like human procainamide-induced lupus. Clinical disease was limited. | [JCI 1997](https://www.jci.org/articles/view/119356); summary in PMID 15767026 |
| Adoptive transfer of drug-treated T cells | Mus musculus (syngeneic) | Activated CD4+ T cells treated with procainamide, CHEBI:2038 (5-azacytidine), hydralazine or U0126, then transferred | Anti-DNA and anti-histone IgG, immune-complex glomerulonephritis, IgG at the dermal–epidermal junction | [JCI 1993](https://jci.org/articles/view/116576); Richardson reviews ([PMC4141415](https://pmc.ncbi.nlm.nih.gov/articles/PMC4141415)) |
| In vitro / in vivo drug comparisons | Mouse; human T cells | Procainamide and hydralazine vs analogs | LFA-1 overexpression and autoreactivity | PMID 9259423 |
| Neutrophil NET assays | Human neutrophils [in vitro] | Hydralazine and procainamide | NET formation dependent on NADPH oxidase and PAD4 | PMID 29121457 |

**Limitations of the models:**
- No model reproduces the full clinical syndrome, including arthritis, serositis and resolution after withdrawal.
- There are no anti-TNF-induced lupus models in what I retrieved.
- Genetic models such as *Nat2* knockouts were not identified.

**Resources:** I did not query MGI or IMSR.

---

### Key references
- **Reviews:** PMID 29870500 (2018); PMID 30005854 (2018); PMID 25554102 (2015); PMID 21513360 (2011); PMID 15767026 (2005)
- **Anti-TNF and biologics:** PMID 19416947; PMID 36182873; PMID 32960413
- **Pharmacovigilance:** PMID 30793701
- **Genetics and mechanism:** PMID 7011656; PMID 9259423; PMID 29121457; PMID 35383534
- **Not cited:** PMID 16373256 (Autoimmunity 2005) is **retracted** and was not used for any claim.
- **Other sources:** [StatPearls NBK441889](https://www.ncbi.nlm.nih.gov/books/NBK441889/) · [JCI 1997](https://www.jci.org/articles/view/119356) · [JCI 1993](https://jci.org/articles/view/116576) · [BMJ 1984](https://www.bmj.com/content/289/6442/410) · [PMC5826843](https://pmc.ncbi.nlm.nih.gov/articles/PMC5826843) · [PMC5895152](https://pmc.ncbi.nlm.nih.gov/articles/PMC5895152) · [PMC7606720](https://pmc.ncbi.nlm.nih.gov/articles/PMC7606720) · [PMC3561694](https://pmc.ncbi.nlm.nih.gov/articles/PMC3561694) · [PMC2349841](https://pmc.ncbi.nlm.nih.gov/articles/PMC2349841) · [PMC4914530](https://pmc.ncbi.nlm.nih.gov/articles/PMC4914530) · [MHRA PPI–SCLE](https://www.gov.uk/drug-safety-update/proton-pump-inhibitors-very-low-risk-of-subacute-cutaneous-lupus-erythematosus) · [Front Med 2024](https://www.frontiersin.org/journals/medicine/articles/10.3389/fmed.2024.1334718/pdf) · [US Pharmacist](https://uspharmacist.com/article/identifying-drug-induced-lupus) · [CISMeF ICD-11](https://www.cismef.org/page/detail/en/ICD11_SC_1239818910) · [gesund.bund.de ICD-10](https://gesund.bund.de/en/icd-code-search/m32-0) · [MDedge](https://mdedge.com/content/list-medications-linked-drug-induced-lupus-expands) · [J Rheum (Ramos-Casals)](https://www.jrheum.org/content/37/1/204) · [ACR abstract](https://acrabstracts.org/abstract/proton-pump-inhibitor-induced-subacute-cutaneous-lupus-erythematosus-clinical-characteristics-and-outcomes-case-control-study/) · [MGI DOID:0040093](https://www.informatics.jax.org/disease/DOID:0040093)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 24 |
| Resolved | 24 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 2 |
| Quoted claims found in source | 2 |
| Quoted claims **not** found in source | 0 |
| References weighed for topical relevance | 24 |
| On topic | 21 |
| Off topic | 0 |

All extracted references resolved successfully.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 83 |
| Resolved | 2 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 79 |
| Not in the configured ontologies | 2 |
| Terms whose name was checked | 2 |
| Terms named correctly | 2 |
| Terms named as a **different** term | 0 |

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `DOID:0040093` (5 mentions)
- `ORDO:231111` (1 mention)

### Terms the ontology service could not be reached for

73 term(s) could not be checked because the ontology service was unreachable (a timeout, 5xx, 408 or 429), not because anything looks wrong with them. Re-run when the service is reachable -- the label cache resumes, so only the unresolved terms are retried:

- `MONDO:0007915` (1 mention)
- `CHEBI:8428` (1 mention)
- `CHEBI:5775` (1 mention)
- `CHEBI:28593` (1 mention)
- `CHEBI:6030` (1 mention)
- `CHEBI:61058` (1 mention)
- `CHEBI:3647` (1 mention)
- `CHEBI:50694` (1 mention)
- `CHEBI:9448` (1 mention)
- `CHEBI:749571` (1 mention)
- `CHEBI:749494` (1 mention)
- `CHEBI:4875` (1 mention)
- `CHEBI:7772` (1 mention)
- `CHEBI:5778` (1 mention)
- `HP:0002829` (1 mention)
- `HP:0001369` (1 mention)
- `HP:0003326` (1 mention)
- `HP:0001945` (1 mention)
- `HP:0001824` (1 mention)
- `HP:0012378` (1 mention)
- `HP:0002102` (1 mention)
- `HP:0001701` (1 mention)
- `HP:0002202` (1 mention)
- `HP:0000988` (1 mention)
- `HP:0000992` (1 mention)
- `HP:0003493` (1 mention)
- `HP:0033558` (1 mention)
- `HP:0020151` (1 mention)
- `HP:0001903` (1 mention)
- `HP:0001882` (1 mention)
- `HP:0001873` (1 mention)
- `HP:0000099` (1 mention)
- `HP:0002633` (1 mention)
- `HP:0002240` (1 mention)
- `HP:0001744` (1 mention)
- `HP:0002716` (1 mention)
- `HP:0003565` (1 mention)
- `HP:0003613` (1 mention)
- `GO:0045060` (2 mentions)
- `GO:0140645` (2 mentions)
- `GO:0042110` (2 mentions)
- `GO:0042113` (2 mentions)
- `GO:0097281` (2 mentions)
- `GO:0006954` (2 mentions)
- `CL:0000624` (1 mention)
- `CL:0000775` (1 mention)
- `CL:0000576` (1 mention)
- `CL:0000235` (1 mention)
- `CL:0000236` (1 mention)
- `CL:0000784` (1 mention)
- `CL:0000312` (1 mention)
- `GO:0141119` (1 mention)
- `GO:0006915` (1 mention)
- `UBERON:0002217` (1 mention)
- `UBERON:0002097` (1 mention)
- `UBERON:0000977` (1 mention)
- `UBERON:0002407` (1 mention)
- `UBERON:0000178` (1 mention)
- `UBERON:0002113` (1 mention)
- `UBERON:0002048` (1 mention)
- `UBERON:0002370` (1 mention)
- `NCIT:C35046` (1 mention)
- `NCIT:C257` (1 mention)
- `NCIT:C557` (1 mention)
- `CHEBI:5801` (1 mention)
- `NCIT:C770` (1 mention)
- `CHEBI:8382` (1 mention)
- `NCIT:C290` (1 mention)
- `CHEBI:2948` (1 mention)
- `NCIT:C1468` (1 mention)
- `NCIT:C642` (1 mention)
- `NCBITaxon:10090` (1 mention)
- `CHEBI:2038` (1 mention)

### Terms whose obsolescence could not be checked

1 term(s) resolved, so they exist, but the ontology service was unreachable for the deprecation check -- treat their obsolescence as unknown rather than clean, and re-run to confirm:

- `MONDO:0016474` (3 mentions)

2 of 83 terms resolved to a current term; the rest could not be looked up either way.