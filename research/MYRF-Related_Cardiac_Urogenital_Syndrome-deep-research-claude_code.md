---
provider: claude_code
model: claude-haiku-5-5, claude-opus-4-8
cached: false
start_time: '2026-12-24T16:45:00.750862'
end_time: '2026-12-24T16:55:11.099793'
duration_seconds: 610.35
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: MYRF-Related Cardiac Urogenital Syndrome
  mondo_id: MONDO:0032653
  category: Mendelian
  causal_genes: MYRF
  omim_id: OMIM:618280
  synonyms: CUGS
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
  web_search_requests: 9
  num_turns: 23
  total_cost_usd: 1.8433966449999994
  session_id: 7feff954-1d66-4f4d-a8ec-fec45c004b70
  stop_reason: end_turn
  permission_denials: 1
  denied_tools:
  - Read
  tool_calls: 55
  retrieval_calls: 54
  assistant_text_blocks: 10
citation_count: 12
reference_validation:
  total_references: 17
  verified: 12
  not_found: 5
  unverifiable: 0
  confabulation_rate: 0.294
  quotes_checked: 8
  quotes_valid: 8
  relevance_assessed: 12
  on_topic: 12
  unresolved_references:
  - DOI:10.1002/ajmg.a.38620
  - DOI:10.1371/journal.pgen.1007822
  - DOI:10.1002/ajmg.a.61182
  - DOI:10.1002/mgg3.2139
  - DOI:10.1002/pd.6700
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 31
  verified: 30
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 30
  labels_matching: 30
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** MYRF-Related Cardiac Urogenital Syndrome
- **MONDO ID:** MONDO:0032653 (if available)
- **Causal gene(s):** MYRF
- **OMIM:** OMIM:618280
- **Synonyms:** CUGS
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **MYRF-Related Cardiac Urogenital Syndrome** covering all of the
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

I'll research MYRF-Related Cardiac Urogenital Syndrome. Let me start by loading my search tools and gathering sources.

Let me begin searching for primary literature on this disease.

Let me fetch the key primary sources in detail.

Rossetti 2019 gave rich data. GeneReviews was bot-blocked. Let me try the GeneReviews PDF mirror and read other primary papers.

Qi 2018 was read successfully. The bot-blocks are intermittent. Let me retry the blocked pages and look up ontology terms and HPO.

The bot-blocks persist on NCBI. Let me try Europe PMC (often more fetch-friendly) and the static mirrors for OMIM/MedGen.

Let me check the proxy README for fetch fixes, and gather remaining specifics via targeted searches.

Good data coming through. Let me get the full GeneReviews frequency table, the Monarch HPO curation, and remaining case reports.

I have rich data. Let me grab the recent fetal presentation paper (prenatal natural history) and confirm the Pinz 2018 citation and ClinVar variant classifications.

I now have a comprehensive, well-sourced evidence base from primary literature. Let me write the report.

---

# Research Report: MYRF-Related Cardiac Urogenital Syndrome (CUGS)

**Scope note / interpretation:** This report concerns the Mendelian disorder indexed as **MONDO:0032653**, **OMIM #618280** (CARDIAC-UROGENITAL SYNDROME; CUGS), caused by heterozygous variants in **MYRF** (myelin regulatory factor; **HGNC:1181**; gene OMIM *608329). The disease is also called **MYRF-related cardiac urogenital syndrome** and, in the current GeneReviews chapter, **MYRF-related ocular cardiac urogenital syndrome**. Where I could not retrieve a primary source for a specific data point, I say so in that section rather than filling it from memory. Several NCBI pages (GeneReviews HTML/PDF, OMIM, some PMC articles) were intermittently blocked by a bot-check during this session; where that happened I relied on the primary journal articles I could retrieve (Qi 2018, Rossetti 2019, Favier 2024) plus search-engine extractions of the GeneReviews frequency table, and I flag which facts rest on which.

**Evidence base retrieved this session (primary sources):**
- **Pinz et al. 2018**, *Am J Med Genet A* 176(4):969–972, DOI 10.1002/ajmg.a.38620, PMCID PMC5867271 (PMID likely 29446546) — original description. [PMC5867271](https://pmc.ncbi.nlm.nih.gov/articles/PMC5867271)
- **Qi et al. 2018**, *PLoS Genet* 14(12):e1007822, PMID **30532227**, PMCID PMC6301721, DOI 10.1371/journal.pgen.1007822. [PMC6301721](https://pmc.ncbi.nlm.nih.gov/articles/PMC6301721/)
- **Rossetti et al. 2019**, *Am J Med Genet A* 179(7):1376–1382, PMID **31069960**, PMCID PMC6557668, DOI 10.1002/ajmg.a.61182. [PMC6557668](https://pmc.ncbi.nlm.nih.gov/articles/PMC6557668)
- **Slaba et al. 2023**, *Mol Genet Genomic Med* 11(5):e2139, PMID **36695166**, PMCID PMC10178803, DOI 10.1002/mgg3.2139. [Wiley](https://onlinelibrary.wiley.com/doi/10.1002/mgg3.2139)
- **Favier et al. 2024**, *Prenat Diagn* 44(13):1647–1658, PMID **39542847**, PMCID PMC11628210, DOI 10.1002/pd.6700. [PMC11628210](https://pmc.ncbi.nlm.nih.gov/articles/PMC11628210/)
- **Scott DA et al., GeneReviews (2022; updated 2025)**, PMID **36375006**, Bookshelf [NBK586169](https://www.ncbi.nlm.nih.gov/books/NBK586169/) (accessed via search-engine extraction of Table 2 and text).

---

## 1. Disease Information

**Overview.** MYRF-related cardiac urogenital syndrome is a rare, autosomal dominant, multisystem congenital-anomaly syndrome caused by heterozygous (predominantly loss-of-function/haploinsufficiency) variants in **MYRF**. Its cardinal features are **congenital heart defects, urogenital/genital anomalies (including disorders of sex development in 46,XY individuals), congenital diaphragmatic hernia, and pulmonary hypoplasia**; the current GeneReviews chapter emphasizes that **eye anomalies (high hyperopia/nanophthalmos)** are also very common and proposes the expanded name "MYRF-related **ocular** cardiac urogenital syndrome" (GeneReviews, PMID 36375006). The Rossetti 2019 abstract states that "haploinsufficiency of MYRF causes a genetic syndrome whose cardinal features include congenital heart defects" (PMID 31069960).

**Key identifiers:**
- **MONDO:0032653** (cardiac-urogenital syndrome) — confirmed via NCBI MedGen/Monarch.
- **OMIM #618280** (disease; CARDIAC-UROGENITAL SYNDROME; CUGS); **OMIM *608329** (MYRF gene).
- **MedGen:** C4748946.
- **KEGG DISEASE:** H02488 ("Cardiac-urogenital syndrome") — [kegg.jp](https://www.kegg.jp/entry/H02488).
- **Gene:** MYRF — **HGNC:1181**, NCBI **Gene ID 745**, Ensembl **ENSG00000124920**; cytoband **11q12.2**.
- **Orphanet / ICD-10 / ICD-11 / MeSH:** I did **not** retrieve a specific Orphanet ORPHAcode, ICD-10/ICD-11 code, or dedicated MeSH descriptor for this syndrome in this session; these should be verified directly. (The condition is new enough — first described 2018 — that dedicated ICD codes may not exist.)
- **MONDO ontology label:** `MONDO:0032653 (cardiac-urogenital syndrome)`.

**Synonyms / alternative names:** cardiac-urogenital syndrome; CUGS; MYRF-CUGS; MYRF-related cardiac urogenital syndrome; MYRF-related ocular cardiac urogenital syndrome. Proposed-but-not-adopted names from the literature include "cardiac-urogenital-diaphragm-lung syndrome (CUDL syndrome)" and "MYRF-related congenital anomalies syndrome" (Rossetti 2019, PMID 31069960).

**Information source type:** Evidence is **aggregated from individual-patient case reports and small case series** (exome-sequencing studies, clinical case reports, and one prenatal cohort), then pooled in reviews and the GeneReviews chapter. It is **not** derived from population-level EHR registries; total reported individuals number only in the dozens.

---

## 2. Etiology

**Primary cause (genetic).** The disease is caused by heterozygous pathogenic variants in **MYRF**. Qi 2018 identified MYRF as a congenital diaphragmatic hernia gene via a statistical excess of damaging *de novo* variants ("damaging de novo variants in MYRF (P = 5.3×10⁻⁸)"; PMID 30532227). Rossetti 2019 concluded "loss of MYRF function is the likely mode of action of these variants" (PMID 31069960).

**Risk factors.**
- *Genetic:* The causal variant itself is the risk factor. Most are **de novo** (GeneReviews reports ~80.5%, i.e., 29/36 published individuals, had a de novo variant, as cited by Favier 2024; PMID 39542847). No susceptibility loci or modifier genes have been established (not reported in retrieved sources). MYRF is **constrained/depleted of loss-of-function variants in the general population**, consistent with dosage sensitivity (Qi 2018: MYRF "is depleted of LGD variants in the general population", PMID 30532227).
- *Environmental / demographic:* No environmental, occupational, infectious, or lifestyle risk factors have been identified — this is a monogenic developmental disorder. Advanced parental age is a general driver of de novo mutation but was **not** specifically studied here (not reported). There is a male predominance among postnatally ascertained cases, but this reflects ascertainment of 46,XY genital anomalies rather than a sex-specific risk (see §9).

**Protective factors.** None identified. No protective alleles, modifier variants, or environmental/dietary protective factors are reported (not addressed in retrieved literature).

**Gene–environment interactions.** None reported. The phenotype is attributed to MYRF dosage/function; marked **intrafamilial phenotypic variability** exists (Favier 2024: "a significant intrafamilial phenotypic variability making genetic counseling challenging", PMID 39542847) but the modifiers of this variability (genetic background, stochastic developmental effects) are unknown.

---

## 3. Phenotypes

All are **congenital clinical signs / structural malformations** (prenatal or neonatal onset), with later-emerging neurodevelopmental and ocular features in survivors. Frequencies vary substantially by ascertainment (prenatal vs. postnatal). Two frequency frames are given below: the **GeneReviews Table 2 pooled ranges** and the **prenatal cohort (Favier 2024, n=17)**.

| Phenotype | GeneReviews Table 2 range (PMID 36375006) | Pooled series (Rossetti, n=16, PMID 31069960) | Prenatal cohort whole-phenotype (Favier, n=17, PMID 39542847) | Suggested HPO term |
|---|---|---|---|---|
| Congenital heart defect (any) | 68%–90% | 15/16 (94%) | 15/17 (88%); 13/17 (76%) on US | `HP:0001627 (Abnormal heart morphology)` |
| Hypoplastic left heart syndrome | — | 7/16 (44%) | 14/17 (82%) | `HP:0004383 (Hypoplastic left ventricle)` |
| Scimitar anomaly / anomalous pulmonary venous return | — | 5/16 (31%) | 4/17 (24%) | `HP:0011626 (Scimitar anomaly)` |
| Anomalous origin of left coronary artery from pulmonary artery (ALCAPA) | — | — | reported in 3 individuals (Monarch curation, PMID 39779519) | `HP:0011638 (Anomalous origin of left coronary artery from the pulmonary artery)` |
| Congenital diaphragmatic hernia | 31%–59% | 10/16 (62.5%) | 12/17 (71%); 10/17 (59%) on US | `HP:0000776 (Congenital diaphragmatic hernia)` |
| Pulmonary hypoplasia | ~30% | 7/16 (44%) | 10/17 (59%) | `HP:0002089 (Pulmonary hypoplasia)` |
| Genital/urogenital anomaly (any) | 80%–89% | 12/16 (75%) | DSD 11/17 (65%) | `HP:0000062 (Ambiguous genitalia)` |
| 46,XY gonadal dysgenesis / undermasculinization | — | — | — | `HP:0000133 (Gonadal dysgenesis)` |
| Hypospadias | — | present | 7/14 (46,XY) | `HP:0000047 (Hypospadias)` |
| Cryptorchidism | — | present | 6/14 (46,XY) | `HP:0000028 (Cryptorchidism)` |
| Absent/aplastic uterus (46,XX internal anomalies) | — | present | present | `HP:0000151 (Aplasia of the uterus)` |
| Eye anomaly (high hyperopia/nanophthalmos) | 84% | — | present | `HP:0008499 (High hypermetropia)` |
| Renal anomaly | 4/17 (24%) | present (horseshoe kidney) | 2/17 | (no term retrieved) |
| Developmental delay / intellectual disability | 15/20 (75%) | present | present (3/4 survivors) | `HP:0001263 (Global developmental delay)` |
| Intestinal malrotation | present | present | present | `HP:0002566 (Intestinal malrotation)` |
| Hypothyroidism | present | — | — | `HP:0000821 (Hypothyroidism)` |
| Gonadoblastoma (tumor risk in dysgenetic gonads) | reported | — | — | `HP:0000150 (Gonadoblastoma)` |

(HPO IDs/labels above were retrieved from the Monarch Initiative dismech curation of MONDO:0032653; note that the curation binds "HLHS" to the HP label "Hypoplastic left ventricle" and "congenital heart defect" to "Abnormal heart morphology.")

**Phenotype characteristics:**
- *Onset:* Prenatal/congenital. Structural anomalies are detectable on prenatal ultrasound (Favier 2024). Neurodevelopmental and ocular features manifest/are recognized postnatally in survivors.
- *Severity:* **Highly variable**, from isolated dextrocardia to lethal hypoplastic left heart syndrome with CDH (GeneReviews; Rossetti 2019). Severe, poor-prognosis anomalies are over-represented prenatally (Favier 2024: "Severe congenital anomalies with a poor prognosis are more frequent than previously described in postnatal cases").
- *Progression:* The malformations are static/structural; prognosis is driven by cardiac and pulmonary severity (not progressive degeneration). Developmental delay, when present, ranges from mild speech delay to intellectual disability (GeneReviews notes lowest reported IQ 63).
- *Frequency:* See table.

**Quality-of-life impact:** Not formally measured with standardized instruments (EQ-5D/SF-36/PROMIS) in any retrieved source. Impact is dominated by neonatal survival (major cardiac/diaphragmatic surgery), lifelong consequences of complex congenital heart disease, disorders of sex development requiring urological/endocrine management, visual impairment from high hyperopia/nanophthalmos, and neurodevelopmental disability in survivors.

---

## 4. Genetic / Molecular Information

**Causal gene:** `HGNC:1181` **MYRF** (myelin regulatory factor; formerly C11orf9 / MRF / KIAA0954), NCBI Gene 745, Ensembl ENSG00000124920, chromosome **11q12.2**, gene OMIM *608329.

**Protein / normal function:** MYRF is a **membrane-bound (endoplasmic-reticulum–anchored) transcription factor**. Rossetti 2019: MYRF "encodes an endoplasmic reticulum membrane protein that undergoes auto-processing to release its N-terminal fragment which enters the nucleus, forms a homo-trimer, and functions as a transcription factor" (PMID 31069960). Qi 2018 abstract: "MYRF is a membrane associated transcriptional factor highly expressed in developing diaphragm" (PMID 30532227). It was first characterized as a master regulator of oligodendrocyte differentiation and CNS myelination (Rossetti 2019 cites Emery 2009 and Bujalka 2013).

**Pathogenic variants (reported, transcript NM_001127392.2/.3):**

*Frameshift/nonsense/splice (loss-of-function):*
- c.235dupG p.(Gly81Trpfs*45) — frameshift (Qi 2018)
- c.350_366delinsT p.(Gly117Valfs*31) — indel/frameshift (Rossetti 2019)
- c.1254_1255dupGA p.(Thr419Argfs*14) — frameshift (Chitayat fetus)
- c.1786C>T p.(Gln596*) — nonsense (Qi 2018)
- c.2518C>T p.(Arg840*) — nonsense (Pinz 2018)
- c.3239dupA p.(Glu1081Glyfs*5) — frameshift (Rossetti 2019)
- c.1904-1G>A — canonical splice acceptor (Qi 2018; recurrent in a multiplex family)
- c.2336+1G>A — canonical splice donor (Pinz 2018)
- c.1388+2T>G — splice donor (Slaba 2023, the two sisters)
- c.3118A>G p.(Arg1040Gly) — missense predicted to disrupt a splice donor; **ClinVar: Pathogenic** for Cardiac-urogenital syndrome (RCV000786766) (Rossetti 2019 Subject 1)

*Missense (cluster in DNA-binding domain and peptidase S74 / intramolecular chaperone domain):*
- c.1160T>C p.(Phe387Ser); c.1209G>C p.(Gln403His); c.1303G>A p.(Gly435Arg); c.1435C>G p.(Leu479Val) [ClinVar likely pathogenic, RCV001291141]; c.2036T>C p.(Val679Ala); c.2084G>A p.(Arg695His) (Qi 2018).
- c.1208A>G p.(Gln403Arg) — associated with a **distinct** phenotype (reversible encephalopathy with myelin vacuolization, no congenital anomalies; Kurahashi et al., cited by Rossetti 2019); shows "decreased transcriptional activity in luciferase assays."

Favier 2024 added **10 further unpublished variants**: "one missense and nine predicted truncating variants (three frameshift, three nonsense and three splice site variants)" (PMID 39542847).

**Variant classification:** Reported variants are classified **pathogenic / likely pathogenic** (ACMG/AMP framework) in ClinVar for cardiac-urogenital syndrome (e.g., RCV000786766 Pathogenic; RCV001291141 likely pathogenic). A dedicated ClinGen variant-curation expert panel tally was not retrieved. ClinVar Miner indexes MYRF variants studied for this condition ([clinvarminer.genetics.utah.edu](https://clinvarminer.genetics.utah.edu/variants-by-mondo-condition/32653/gene/MYRF)).

**Allele frequency:** Pathogenic variants are **absent from gnomAD** (Favier 2024 reported all variants absent from gnomAD); MYRF is a loss-of-function–constrained gene (Qi 2018).

**Somatic vs germline:** **Germline** (constitutional) — predominantly **de novo**; see mosaicism below.

**Functional consequences / mechanism of each class:**
- Truncating/splice variants: predicted **nonsense-mediated decay → haploinsufficiency / loss of function** (Rossetti 2019).
- Missense in DNA-binding domain: may act **dominant-negatively** by disrupting homotrimerization; variants in the intramolecular-chaperone (auto-cleavage) domain disrupt autoproteolysis → loss of function; C-terminal truncations "probably hypomorphic" (Favier 2024). Qi 2018: "disease associated variants abolish the transcription factor activity."

**Modifier genes:** None identified.

**Epigenetic information:** No disease-specific DNA-methylation signature or histone/chromatin findings were retrieved. (MYRF is itself a transcription factor; no episignature study was found.)

**Chromosomal abnormalities:** The syndrome is caused by point/small variants in MYRF, not large structural rearrangements. (Rossetti 2019 Subject 1 had incidental small CNVs in CD96/CNGB3 judged not to explain the phenotype.) Intragenic MYRF deletions/duplications are testable but no large recurrent deletion was reported.

---

## 5. Environmental Information

**Not applicable.** No environmental factors, toxins, radiation, pollutants, occupational exposures, lifestyle factors, or infectious agents are implicated. This is a monogenic developmental disorder caused by MYRF variants. No retrieved source identifies any non-genetic contributor.

---

## 6. Mechanism / Pathophysiology

**Ordered causal chain (initiating lesion → clinical manifestation):**

1. A **heterozygous MYRF variant** arises (usually de novo; occasionally transmitted via gonadal mosaicism) in the germline → the embryo carries one dysfunctional MYRF allele. *(demonstrated: variant detection)*
2. The variant **reduces functional MYRF**: truncating/splice variants trigger nonsense-mediated decay → **haploinsufficiency**; certain missense variants impair **autoproteolytic self-cleavage** or **homotrimerization** of the N-terminal transcription-factor fragment → loss of (or dominant-negative interference with) transcription-factor activity. *(partly demonstrated — RNA-seq and luciferase; partly inferred from variant position)*
3. Reduced MYRF transcription-factor activity in developing tissues **lowers transcription of MYRF target genes**. Qi 2018 showed down-regulation of putative targets including **GATA4** in patient-derived diaphragm fibroblasts by RNA-seq ("disease associated variants abolish the transcription factor activity"). *(demonstrated in vitro, patient cells)*
4. Because MYRF is **highly expressed in the developing diaphragm and heart** (Qi 2018) and is required in the developing heart, diaphragm, lung, gonad/genitalia, and eye, its deficiency **disrupts organogenesis** of these structures during early development. The pathway then **branches** by organ:
   - → **Diaphragm:** failed/incomplete diaphragm formation → **congenital diaphragmatic hernia** → *leads to* secondary **pulmonary hypoplasia** (herniated viscera compress developing lung) and pulmonary hypertension.
   - → **Heart:** abnormal cardiac morphogenesis → **hypoplastic left heart syndrome, scimitar/anomalous pulmonary venous return, coronary anomalies, arch hypoplasia, septal defects**.
   - → **Gonad/genital tract:** impaired gonadal and genital development → **46,XY disorders of sex development / undermasculinization, ambiguous genitalia, hypospadias, cryptorchidism**; and **46,XX internal anomalies** (absent/double uterus, hypoplastic ovaries).
   - → **Eye:** impaired ocular growth → **high hyperopia / nanophthalmos**.
   - → **Lung (venous-independent):** Rossetti 2019 inferred "MYRF plays a role in lung development that is independent of venous drainage to the heart or diaphragm development" (a fetus had lung hypoplasia without scimitar or CDH). *(inferred)*
5. The combined **cardiac + diaphragmatic/pulmonary insult** determines early survival; the **genital, ocular, and neurodevelopmental** features determine long-term morbidity in survivors.

**Molecular pathways:** MYRF-dependent transcriptional regulation (RNA polymerase II transcription regulation; sequence-specific DNA-binding transcription-factor activity) upstream of cardiac/diaphragm developmental programs (e.g., GATA4). No canonical Wnt/MAPK/mTOR pathway involvement was reported. Suggested GO terms (from Monarch curation): `GO:0003700 (DNA-binding transcription factor activity)`, `GO:0006357 (regulation of transcription by RNA polymerase II)`, `GO:0007507 (heart development)`, `GO:0060539 (diaphragm development)`, `GO:0030324 (lung development)`, `GO:0008406 (gonad development)`, `GO:0048806 (genitalia development)`.

**Cellular processes:** Cell-fate specification/differentiation during organogenesis; MYRF's canonical role is oligodendrocyte differentiation. **Protein dysfunction:** loss of the membrane-to-nucleus autoproteolytic activation and/or trimerization of the transcription-factor fragment. **Subcellular compartments:** endoplasmic reticulum membrane (full-length MYRF) → nucleus (cleaved N-terminal fragment) — suggested `GO:0005783 (endoplasmic reticulum)` and `GO:0005634 (nucleus)` were **not independently retrieved**, so I leave them unconfirmed.

**Metabolic/immune/oxidative/fibrosis mechanisms:** Not implicated; no metabolic enzyme deficiency, autoimmunity, or ischemia-driven injury. This is developmental, not degenerative or inflammatory.

**Molecular profiling:** Transcriptomics — Qi 2018 performed **RNA-seq on patient-derived diaphragm fibroblasts**, showing loss of MYRF transcription-factor activity and down-regulation of targets (e.g., GATA4). No proteomics, metabolomics, lipidomics, single-cell, or spatial-transcriptomics studies of this syndrome were retrieved.

**GO/CL suggestions:** GO terms as above. **CL (Cell Ontology) terms were not independently retrieved** this session; relevant cell types (oligodendrocyte, cardiomyocyte, diaphragm myofibroblast) are named in plain language rather than guessed as CURIEs.

---

## 7. Anatomical Structures Affected

**Organ level — primary:** heart (and great vessels/coronary arteries), diaphragm, lungs, gonads and internal/external genitalia, eyes. **Secondary:** kidneys (renal anomalies ~24%), intestine (malrotation), thyroid (hypothyroidism), spleen (accessory spleen reported), brain (developmental delay; occasional brain anomalies/microcephaly).

**Body systems:** cardiovascular, respiratory, reproductive/urogenital, musculoskeletal (diaphragm), ocular/visual, central nervous, gastrointestinal, endocrine.

**Tissue/cell level:** developing mesoderm-derived structures (cardiac, diaphragmatic muscle), gonadal/genital primordia, ocular tissues; MYRF's canonical cellular role is in **oligodendrocytes** (CNS myelination). Specific targeted cell populations in the malformed organs are not defined in retrieved human data.

**Subcellular level:** endoplasmic reticulum (site of membrane-tethered full-length MYRF) and nucleus (site of action of the cleaved transcription-factor fragment).

**Localization / laterality:** CDH is predominantly **left-sided** but right-sided cases occur (Qi 2018); scimitar anomaly characteristically involves the **right** lung/pulmonary veins; situs anomalies/dextrocardia occur. Many features are bilateral (eyes) or midline (diaphragm, heart).

**Ontology note:** **UBERON CURIEs were not independently retrieved** this session, so anatomical structures are named in plain language rather than assigned guessed identifiers (heart, diaphragm, lung, gonad, external genitalia, kidney, eye).

---

## 8. Temporal Development

- **Onset:** congenital/prenatal; structural malformations form during embryonic/fetal organogenesis and are frequently detectable on prenatal ultrasound (Favier 2024).
- **Onset pattern:** congenital (not acute/insidious in the usual sense).
- **Progression / course:** structural and static; prognosis is set early and dominated by cardiac + pulmonary/diaphragmatic severity. Not relapsing-remitting; not degenerative.
- **Disease duration:** lifelong for survivors; frequently **lethal in the perinatal period** in severe cases (see §11).
- **Critical period:** embryonic organogenesis (heart, diaphragm, gonad, eye development) — the window in which MYRF dosage matters; no postnatal therapeutic window to prevent the malformations themselves.
- **Remission:** not applicable (congenital structural disease).

---

## 9. Inheritance and Population

**Epidemiology:** No prevalence or incidence per 100,000 has been established — the disorder is **ultra-rare**. GeneReviews (PMID 36375006) reports **>60 individuals** identified with a pathogenic MYRF variant (including >20 unpublished and ~47 published cases plus a large multiplex family); earlier summaries cited 54. No population registry data (Orphanet point-prevalence, GBD, SEER) were retrieved.

**Inheritance:** **Autosomal dominant** (OMIM #618280). Most cases are **de novo** (~80.5%, 29/36 published; Favier 2024). 

**Penetrance / expressivity:** Appears **high penetrance** but with **markedly variable expressivity**, including **significant intrafamilial variability** (Favier 2024). Severity ranges from isolated dextrocardia to lethal HLHS+CDH (GeneReviews).

**Germline/gonadal mosaicism:** **Documented.** Slaba et al. 2023 reported **two affected sisters** with the same splice variant **c.1388+2T>G** and **unaffected, variant-negative parents** (non-paternity excluded), interpreted as the **first familial CUGS case attributable to gonadal mosaicism** (PMID 36695166). Qi 2018 also reported a recurrent c.1904-1G>A variant segregating in a family. This confers a **non-negligible sibling recurrence risk** even when parents test negative on blood.

**Genetic anticipation:** Not applicable (not a repeat-expansion disorder). **Founder effects / consanguinity:** none reported; **carrier frequency:** not applicable (dominant, de novo; variants absent from gnomAD).

**Population demographics:** No ethnic/geographic predilection reported; cases described across European, North American, and Chinese populations (e.g., Chinese 46,XY DSD case report, PMC9715973). **Sex ratio:** postnatally ascertained cohorts are **male-predominant** (e.g., Favier 2024 prenatal cohort: 14/17 were 46,XY), but this reflects **ascertainment via conspicuous 46,XY genital anomalies**; 46,XX individuals are affected (internal genital anomalies, cardiac/diaphragmatic defects) and may be under-ascertained. **Age distribution:** prenatal/neonatal predominantly.

---

## 10. Diagnostics

**Diagnostic basis:** GeneReviews states **no consensus clinical diagnostic criteria** have been published; diagnosis rests on **suggestive multisystem findings plus a heterozygous pathogenic/likely pathogenic MYRF variant** on molecular testing (PMID 36375006).

**Clinical tests / phenotyping:**
- **Imaging:** fetal/postnatal **echocardiography** (CHD, HLHS, scimitar/anomalous pulmonary venous return, coronary anomalies); **prenatal ultrasound** (CDH, cardiac defects, genital anomalies, nuchal translucency); chest imaging for diaphragmatic hernia and lung hypoplasia; **renal ultrasound**; GI contrast studies for malrotation; **ophthalmologic exam** for high hyperopia/nanophthalmos.
- **Endocrine/genital workup:** karyotype + hormonal evaluation for disorders of sex development; pelvic imaging for internal genitalia; thyroid function (hypothyroidism).
- **Biomarkers:** no specific biochemical biomarker; MYRF variant is the molecular marker.

**Genetic testing (per GeneReviews):** Diagnosis is molecular. Approaches: **single-gene MYRF sequencing** (detects missense, nonsense, splice-site variants and small indels) ± gene-targeted deletion/duplication analysis; **multigene panels** (congenital diaphragmatic hernia / congenital heart disease / DSD panels including MYRF); or **exome/genome sequencing** — the route by which the gene was originally discovered (Qi 2018; Rossetti 2019 searched a clinical database of ~12,000 exomes). Chromosomal microarray is typically normal (no recurrent CNV). Mitochondrial/repeat-expansion testing: not applicable.

**Clinical criteria / differential diagnosis:** Consider MYRF-CUGS when prenatal ultrasound shows CDH, HLHS, or genital anomalies (Favier 2024). Differential diagnoses include: **PAGOD syndrome** (`MONDO:0008741`; OMIM 202660 — Rossetti 2019 suggested screening PAGOD patients for MYRF), **scimitar syndrome** (isolated), other syndromic CDH, **Pallister-Killian, Smith-Lemli-Opitz, Denys-Drash, and Frasier syndromes** (Favier 2024), and other 46,XY DSD causes.

**Screening:** No newborn or population screening exists. **Cascade/prenatal testing** is used in families with a known variant; **prenatal diagnosis** is increasingly feasible by ultrasound + molecular confirmation (Favier 2024), though intrafamilial variability complicates counseling.

---

## 11. Outcome / Prognosis

**Survival/mortality:** Prognosis is often **poor**, driven by severe cardiac and diaphragmatic/pulmonary anomalies. In the prenatal cohort (Favier 2024, n=17): **termination of pregnancy 7/17 (41%)**, live birth 10/17 (59%), and **neonatal death in 6/10 liveborns (60%)**, most from CDH with HLHS or CDH with pulmonary hypoplasia (deaths at a mean of ~2 days). Favier 2024 abstract: "Severe congenital anomalies with a poor prognosis are more frequent than previously described in postnatal cases" (PMID 39542847). Rossetti 2019 described deaths in the neonatal period among reported subjects (e.g., Subject 2 died at ~1 month).

**Morbidity/function in survivors:** complex congenital heart disease (often requiring staged surgery), consequences of DSD, visual impairment (high hyperopia/nanophthalmos), and **developmental delay/intellectual disability (~75%)**, ranging from mild speech delay to ID (lowest reported IQ 63). Rossetti 2019: "individuals with loss-of-function variants in MYRF who survive the neonatal period should be monitored closely for signs of developmental delay and intellectual disability."

**Prognostic factors:** presence of HLHS and/or CDH with pulmonary hypoplasia predicts high perinatal mortality; milder cardiac phenotypes carry better survival. No molecular prognostic biomarker beyond variant severity is established.

**Quality-of-life measures:** no standardized QoL data retrieved.

---

## 12. Treatment

There is **no disease-specific or curative therapy**; management is **supportive and organ-directed** (symptomatic correction of malformations). GeneReviews provides management guidance (PMID 36375006).

- **Surgical/interventional:** **CDH repair**; **staged cardiac surgery/palliation** for HLHS and repair of other congenital heart defects; coronary anomaly repair (e.g., ALCAPA); **urogenital/genital reconstructive surgery** and management of DSD; **gonadectomy** consideration given **gonadoblastoma** risk in dysgenetic gonads; correction of intestinal malrotation. (Suggested NCIT: `NCIT:C15329 (Surgery)` was **not independently retrieved** and is therefore not asserted as a CURIE.)
- **Pharmacotherapy / supportive:** **thyroid replacement therapy for hypothyroidism** (per Monarch curation of GeneReviews); neonatal intensive-care support for pulmonary hypoplasia/pulmonary hypertension; hormonal management of DSD; management of heart failure.
- **Rehabilitative:** developmental services, early intervention, and therapies for developmental delay/intellectual disability in survivors; ophthalmologic correction (refractive) for high hyperopia.
- **Advanced/experimental therapeutics (gene therapy, cell therapy, RNA therapy, targeted/immunotherapy):** **none** reported for this disorder; no relevant clinical trials (NCT identifiers) were retrieved.
- **Pharmacogenomics / personalized medicine:** not applicable beyond genotype-informed counseling.

**Ontology note:** The one diagnosis-related NCIT term retrieved from the Monarch curation is `NCIT:C15709 (Genetic Testing)` (molecular genetic testing of MYRF). Specific NCIT clinical-intervention CURIEs for the surgeries/therapies above were **not independently retrieved**, so they are described in plain language rather than guessed.

---

## 13. Prevention

Primary prevention of the malformations is **not possible** (congenital, genetic). Prevention is limited to **reproductive/genetic strategies**:

- **Genetic counseling:** essential; de novo origin in most cases but a **gonadal-mosaicism recurrence risk** means empiric sibling recurrence risk is low-but-not-zero even with negative parental testing (Slaba 2023, PMID 36695166). Favier 2024 emphasizes counseling is "challenging" due to intrafamilial variability.
- **Prenatal diagnosis / PGT:** prenatal molecular testing and, in families with a known variant, preimplantation genetic testing are options; prenatal ultrasound can detect major anomalies (Favier 2024).
- **Secondary prevention (early detection) & tertiary prevention (complication avoidance):** surveillance in confirmed individuals — cardiac, ophthalmologic, developmental, thyroid, and **gonadal tumor (gonadoblastoma) monitoring/gonadectomy** in dysgenetic gonads.
- **Immunization, behavioral, public-health, environmental interventions, prophylactic medication:** not applicable.

---

## 14. Other Species / Natural Disease

- **Taxonomy:** The human gene is MYRF; MYRF is **evolutionarily conserved** across vertebrates (mouse, zebrafish) and is a conserved myelination/differentiation regulator. `NCBITaxon:9606 (Homo sapiens)` applies to the human disease. **Orthologous NCBI Gene IDs and NCBITaxon CURIEs for model species were not independently retrieved** this session, so I do not assert specific IDs.
- **Natural disease in other species:** **No naturally occurring animal counterpart of this specific syndrome** (OMIA entry) was retrieved. MYRF's conserved role is in myelination; disease modeling is experimental rather than a natural veterinary disease.
- **Comparative/veterinary relevance:** not established in retrieved sources.
- **Zoonotic/transmission:** not applicable (genetic disorder).

---

## 15. Model Organisms

Retrieved evidence on dedicated models of **this syndrome** is limited; most mechanistic support comes from patient-derived cells and from MYRF's established developmental biology:

- **Patient-derived cells (in vitro):** Qi 2018 used **patient diaphragm fibroblasts** with RNA-seq to show loss of MYRF transcription-factor activity and target down-regulation (PMID 30532227) — the key functional human-cell evidence.
- **Mouse:** MYRF is well studied in mouse as a master regulator of oligodendrocyte differentiation/CNS myelination (the canonical literature cited by Rossetti 2019: Emery et al. 2009; Bujalka et al. 2013; Koenning et al. 2012). Qi 2018's RNA-seq/target work implicates cardiac/diaphragm developmental programs. I did **not** retrieve, in this session, a published MYRF mouse model that specifically recapitulates the cardiac-urogenital-diaphragm phenotype; conditional/tissue-specific Myrf studies exist for myelination but their relevance to CUGS organ phenotypes was not confirmed here.
- **Zebrafish / Drosophila / C. elegans / yeast / organoid / iPSC models:** none specific to CUGS were retrieved.
- **Phenotype recapitulation / limitations:** Given the gaps above, I cannot state from retrieved primary sources how faithfully any animal model reproduces the human cardiac-urogenital-diaphragm phenotype. This is a genuine evidence gap; dedicated organ-development Myrf knockout/conditional studies should be sought directly (MGI, ZFIN, IMPC) to populate this section rigorously.
- **Model databases to consult:** MGI (mouse), ZFIN (zebrafish), IMPC/KOMP, Alliance of Genome Resources (`HGNC:1181` is indexed at alliancegenome.org).

---

## Summary of Ontology Term Suggestions (retrieved this session)

- **Disease:** `MONDO:0032653 (cardiac-urogenital syndrome)`; OMIM #618280; MedGen C4748946.
- **Gene:** `HGNC:1181 (MYRF)`; NCBI Gene 745; Ensembl ENSG00000124920; gene OMIM *608329.
- **Phenotypes (HPO):** `HP:0001627`, `HP:0004383`, `HP:0011626`, `HP:0011638`, `HP:0000776`, `HP:0002089`, `HP:0000062`, `HP:0000133`, `HP:0000028`, `HP:0000047`, `HP:0000151`, `HP:0008499`, `HP:0001263`, `HP:0002566`, `HP:0000821`, `HP:0000150` (labels in §3; sourced from Monarch dismech curation of MONDO:0032653).
- **Processes (GO):** `GO:0003700`, `GO:0006357`, `GO:0007507`, `GO:0060539`, `GO:0030324`, `GO:0008406`, `GO:0048806` (from the same curation).
- **Differential (MONDO):** `MONDO:0008741 (PAGOD syndrome)`.
- **Testing (NCIT):** `NCIT:C15709 (Genetic Testing)`.
- **Taxon:** `NCBITaxon:9606 (Homo sapiens)`.
- **Not retrieved (left blank rather than guessed):** UBERON anatomy CURIEs, CL cell-type CURIEs, CHEBI chemicals, most NCIT intervention terms, Orphanet/ICD/MeSH codes, and GO cellular-component CURIEs.

---

### Key caveats on evidence quality
The entire knowledge base rests on **small case series and case reports (dozens of individuals)**, with substantial **ascertainment bias** (prenatal cohorts show more severe, lethal phenotypes; postnatal cohorts show milder ones and male predominance). Frequency estimates are therefore imprecise and denominator-dependent. The syndrome was first defined in **2018** and nomenclature is still evolving (CUGS → "ocular cardiac urogenital" / proposed "CUDL"). No consensus diagnostic criteria, no QoL instruments, no approved disease-specific therapies, and no well-characterized CUGS-specific animal model were retrieved.

**Sources:** [Qi 2018 PLoS Genet (PMC6301721)](https://pmc.ncbi.nlm.nih.gov/articles/PMC6301721/) · [Rossetti 2019 AJMG A (PMC6557668)](https://pmc.ncbi.nlm.nih.gov/articles/PMC6557668) · [Pinz 2018 AJMG A (PMC5867271)](https://pmc.ncbi.nlm.nih.gov/articles/PMC5867271) · [Slaba 2023 Mol Genet Genomic Med (Wiley, DOI 10.1002/mgg3.2139)](https://onlinelibrary.wiley.com/doi/10.1002/mgg3.2139) · [Favier 2024 Prenat Diagn (PMC11628210)](https://pmc.ncbi.nlm.nih.gov/articles/PMC11628210/) · [GeneReviews NBK586169 (PMID 36375006)](https://www.ncbi.nlm.nih.gov/books/NBK586169/) · [KEGG H02488](https://www.kegg.jp/entry/H02488) · [NCBI Gene 745 / MYRF](https://www.ncbi.nlm.nih.gov/gene/745) · [Alliance of Genome Resources HGNC:1181](https://alliancegenome.org/gene/HGNC:1181) · [Monarch dismech curation PR #20940](https://github.com/monarch-initiative/dismech/pull/20940) · [ClinVar RCV000786766](https://www.ncbi.nlm.nih.gov/clinvar/RCV000786766) · [ClinVar Miner MONDO:0032653/MYRF](https://clinvarminer.genetics.utah.edu/variants-by-mondo-condition/32653/gene/MYRF)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 17 |
| Resolved | 12 |
| Unresolved (possible confabulation) | 5 |
| Unverifiable | 0 |
| Quoted claims checked | 8 |
| Quoted claims found in source | 8 |
| Quoted claims **not** found in source | 0 |
| References weighed for topical relevance | 12 |
| On topic | 12 |
| Off topic | 0 |

### Unresolved references

These identifiers did not resolve to a record and may be fabricated. A lookup that failed for transport reasons is indistinguishable from one that failed because the record does not exist, so spot-check before acting on them:

- `DOI:10.1002/ajmg.a.38620` (1 mention) - Identifier did not resolve to a record
- `DOI:10.1371/journal.pgen.1007822` (1 mention) - Identifier did not resolve to a record
- `DOI:10.1002/ajmg.a.61182` (1 mention) - Identifier did not resolve to a record
- `DOI:10.1002/mgg3.2139` (5 mentions) - Identifier did not resolve to a record
- `DOI:10.1002/pd.6700` (1 mention) - Identifier did not resolve to a record

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 31 |
| Resolved | 30 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Terms whose name was checked | 30 |
| Terms named correctly | 30 |
| Terms named as a **different** term | 0 |

30 of 31 terms resolved to a current term; the rest could not be looked up either way.