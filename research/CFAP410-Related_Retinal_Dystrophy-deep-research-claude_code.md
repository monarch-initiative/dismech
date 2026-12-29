---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-28T17:51:14.835774'
end_time: '2026-12-28T17:56:59.277656'
duration_seconds: 344.44
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: CFAP410-Related Retinal Dystrophy
  mondo_id: MONDO:0060507
  category: Mendelian
  causal_genes: CFAP410
  omim_id: OMIM:617547
  synonyms: retinal dystrophy with macular staphyloma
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
  web_search_requests: 5
  num_turns: 15
  total_cost_usd: 1.0087963800000002
  session_id: f8489662-e317-41ec-b7dd-4ddb9de4ff7e
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 108
  retrieval_calls: 106
  assistant_text_blocks: 2
citation_count: 11
reference_validation:
  total_references: 31
  verified: 31
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 12
  quotes_valid: 12
  relevance_assessed: 31
  on_topic: 23
  validator_version: 0.8.0
term_validation:
  total_terms: 58
  verified: 36
  not_found: 0
  obsolete: 0
  unverifiable: 21
  confabulation_rate: 0.0
  labels_checked: 31
  labels_matching: 31
  not_configured: 1
  not_configured_terms:
  - ORPHA:653709
  service_unreachable: 20
  obsolescence_unchecked: 11
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** CFAP410-Related Retinal Dystrophy
- **MONDO ID:** MONDO:0060507 (if available)
- **Causal gene(s):** CFAP410
- **OMIM:** OMIM:617547
- **Synonyms:** retinal dystrophy with macular staphyloma
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **CFAP410-Related Retinal Dystrophy** covering all of the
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

I've gathered the core literature and ontology IDs. Now I'm checking Orphanet, animal models and trials before I write the report.

# CFAP410-Related Retinal Dystrophy (Retinal Dystrophy With or Without Macular Staphyloma, RDMS): Research Report

**Scope and how this report was compiled:** This report covers MONDO:0060507 (retinal dystrophy with or without macular staphyloma), OMIM 617547. The causal gene is **CFAP410** (HGNC:1260, formerly *C21orf2*, on chromosome 21q22.3). I looked the MONDO ID up in EBI OLS4 and it matches this disease. Sources were PubMed and Europe PMC records (abstracts were read verbatim), the full text of Schmidt et al. 2025 (partly), and OLS4 for ontology IDs.

The OMIM and nature.com pages could not be fetched (DNS failure, HTTP 403/503). Three other gaps affect the report:
- Only the abstract of Sangermano et al. 2024 was available.
- I did not query ClinicalTrials.gov, gnomAD or ClinVar directly.
- Some cohort figures from Schmidt et al. 2025 came from a summary of truncated full text. They are marked † and should be checked against the article (PMC12006490) before entry.

---

## 1. Disease Information

**Overview.** RDMS is an autosomal recessive, early-onset inherited retinal dystrophy caused by biallelic variants in CFAP410. The protein is found in the photoreceptor primary cilium, so the disease is classed as a retinal ciliopathy.
- Most patients have a cone-rod pattern, and some have a rod-cone or retinitis pigmentosa (RP) pattern.
- Many, but not all, have a posterior or macular staphyloma without high myopia.
- A minority also have skeletal features of axial spondylometaphyseal dysplasia (SMDAX) or short stature.

**Key evidence:**
- The original report is titled "C21orf2 is mutated in recessive early-onset retinal dystrophy with macular staphyloma and encodes a protein that localises to the photoreceptor primary cilium" (Khan et al. 2015, PMID 26294103).
- The largest cohort found: "A cone-rod dystrophy pattern was observed roughly two times more commonly than rod-cone dystrophy. A minority of patients (22.4%) presented with skeletal abnormalities consistent with axial spondylometaphyseal dysplasia (SMDAX)" (Schmidt et al. 2025, PMID 40246852).

**Identifiers:**

| Resource | ID | Status |
|---|---|---|
| MONDO | MONDO:0060507 (retinal dystrophy with or without macular staphyloma) | Checked in OLS4; synonym "RDMS" |
| OMIM | 617547 (phenotype) | Given in the brief |
| Orphanet | ORPHA:653709 | Appears in the OMIM record header in search results ([NCBI OMIM view](https://view.ncbi.nlm.nih.gov/omim/617547)); the Orphanet page itself was not opened |
| KEGG Disease | H02914 | [KEGG](https://www.kegg.jp/entry/H02914) |
| MedGen | 1381980 | [MedGen](https://www.ncbi.nlm.nih.gov/medgen/1381980) |
| ICD-10/ICD-11, MeSH | — | Not retrieved; no disease-specific code found |

**Synonyms:** retinal dystrophy with or without macular staphyloma; RDMS; retinal dystrophy with macular staphyloma; CFAP410-related retinopathy (Li et al. 2023, PMID 38153748); C21orf2-associated retinal dystrophy; CFAP410-associated cone-rod dystrophy / retinitis pigmentosa.

**Data source type:** All information comes from case reports, case series and multicentre retrospective cohorts of individual patients (about 50 or more patients published). There are no EHR-scale data.

**Related MONDO terms:**
- MONDO:0011211 (axial spondylometaphyseal dysplasia): the allelic syndromic form.
- MONDO:0015993 (cone-rod dystrophy) and MONDO:0019200 (retinitis pigmentosa): the parent phenotype classes.

## 2. Etiology

**Cause:** The disease is monogenic, caused by biallelic germline loss-of-function or destabilising variants in CFAP410 (PMID 26294103, 27548899, 39516462, 40246852).

**Genetic risk factors:**
- **Consanguinity.** The first families were consanguineous Saudi families found through autozygome-guided exome sequencing. *C21orf2* was first proposed as a candidate gene in Abu-Safieh et al. 2013 (PMID 23105016) and confirmed in Khan et al. 2015 (PMID 26294103). Seven of the 49 patients in Schmidt et al. 2025 had consanguineous parents or grandparents.†
- **Recurrent allele p.(Arg73Pro) (c.218G>C).** This variant was on at least one allele in 20 of 49 patients (30.6% of pathogenic alleles) in Schmidt et al. 2025.†
- **ALS link (separate trait).** Heterozygous CFAP410 variants have been linked to amyotrophic lateral sclerosis (ALS) risk:
  - "C21ORF2 mutations point towards primary cilia dysfunction in amyotrophic lateral sclerosis" (De Decker et al. 2025, PMID 39703094; title only read).
  - Ferguson et al. 2025 (PMID 40933646) studied functional ALS variants.
  - One patient had RP before familial ALS, caused by a homozygous CFAP410 variant (Kurashige et al. 2020, PMID 31431468; a letter with no abstract).
  - This is a related but distinct association.

**Environmental risk factors:** None are known.

**Protective factors:** None are known.

**Gene–environment interactions:** None have been reported.

## 3. Phenotypes

Frequencies are from Schmidt et al. 2025 (n=49)† unless another source is given.

| Phenotype | HPO | Type / onset / course | Frequency / evidence |
|---|---|---|---|
| Reduced visual acuity | HP:0007663 (Reduced visual acuity) | Symptom; childhood onset, progressive | 49/49 (100%).† Khan: "All three probands were first noted to have decreased vision at 3-6 years old" (PMID 26294103). Acuity ranged from 20/20 to no light perception† |
| Cone-rod dystrophy | HP:0000548 (Cone-rod dystrophy) | Sign (ERG pattern) | 26/43 with ERG had a cone-rod pattern and 3 a cone pattern† |
| Rod-cone dystrophy / RP | HP:0000510 (Rod-cone dystrophy) | Sign | 15/43, 9 of them with an RP phenotype.† Li 2023: 6/9 RP and 3/9 cone-rod (PMID 38153748) |
| Photophobia | HP:0000613 (Photophobia) | Symptom | 23/49 (~47%)† |
| Prolonged light-to-dark adaptation | — (no HP term looked up) | Symptom | 21/49;† named as a common feature in the abstract of PMID 40246852 |
| Nyctalopia (night blindness) | HP:0000662 (Nyctalopia) | Symptom | 20/49 (~41%)† |
| Dyschromatopsia (reduced colour vision) | HP:0007641 (Dyschromatopsia) | Symptom | 20/49† |
| Constriction of peripheral visual field | HP:0001133 (Constriction of peripheral visual field) | Sign | 10/49† |
| Nystagmus | HP:0000639 (Nystagmus) | Sign | 7/49 (~14%)† |
| Posterior/macular staphyloma | HP:0030856 (Posterior staphyloma); no HPO term exists for "macular staphyloma" | Sign | 3/3 in Khan 2015; 7 of the patients imaged with OCT in Li 2023; 6/49 in Schmidt 2025 (4 bilateral).† Seen despite "only mild myopia or high hyperopia" (PMID 26294103) |
| Macular atrophy | HP:0007401 (Macular atrophy) | Sign; advanced stage | 15/49 macular or RPE atrophy† |
| Bone-spicule pigmentation | HP:0007737 (Spicular pigmentation of the retina) | Sign | 28/49.† Chiu 2022 case had "no obvious retinal pigmentation" (PMID 34915818) |
| Attenuation of retinal vessels | HP:0007843 (Attenuation of retinal blood vessels) | Sign | 10/49;† vessel narrowing also in Khan 2015 |
| Optic disc pallor | HP:0000543 (Optic disc pallor) | Sign | 8/49† |
| Abnormal / undetectable ERG | HP:0000512 (Abnormal electroretinogram); HP:0000550 (Undetectable electroretinogram) | Lab / functional | Khan 2015: "non-recordable electroretinography" in adults. Li 2023: "severely reduced cone response and mildly to severely reduced rod response" |
| Refractive error (mild myopia or high hyperopia) | HP:0000545 (Myopia); HP:0000540 (Hypermetropia) | Sign | Khan 2015; refraction is not systematically reported in Schmidt 2025† |
| Cataract | — (no HP term looked up) | Sign; secondary | 13/49, 7 operated† |
| Short stature | HP:0004322 (Short stature) | Physical; syndromic subset | 8/49.† Also reported in Khan 2015 (1 of 3, with obesity), Chiu 2022 and Suga 2016 (RP with skeletal defects) |
| Skeletal anomalies (SMDAX spectrum: scoliosis, hip dysplasia, rib/chest changes) | HP:0000773 (Short ribs); HP:0000774 (Narrow chest) | Physical | 11/49 (22.4%)† |
| Obesity | HP:0001513 (Obesity) | Physical | Single case (PMID 26294103) |

**Imaging hallmark.** "Double hyperautofluorescence rings" were seen on ultra-widefield fundus autofluorescence in 6 of 8 patients and proposed as a sign of this disease (Li et al. 2023, PMID 38153748).

**Onset terms:** HP:0011463 (Childhood onset), with some cases HP:0003593 (Infantile onset).

**Quality of life:** No QoL instrument data (EQ-5D, NEI-VFQ-25) have been published. The impact comes from early central vision loss and photophobia, then night blindness and field loss in rod-cone forms. The inference is that this affects schooling, reading and mobility.

## 4. Genetic / Molecular Information

**Gene:** CFAP410 (HGNC:1260), cilia and flagella associated protein 410, formerly *C21orf2*/*LRRC76*, on chromosome 21q22.3. It was first characterised in Scott et al. 1998 (PMID 9465297).

**Protein architecture:**
- **N-terminal domain (NTD):** a leucine-rich repeat (LRR) motif with an LRR C-terminal cap (LRRCT).
- **C-terminal domain (CTD):** a helical domain.
- "CFAP410 adopts a bimodular architecture" (Stadler et al. 2025, PMID 40018707).
- "The C-terminus of CFAP410 forms a tetrameric helical bundle that is essential for its localization to the basal body" (Stadler et al. 2024, PMID 39255848).

**Reported variants (all germline, biallelic):**

| Variant | Type | Source |
|---|---|---|
| c.218G>C p.(Arg73Pro) | Missense (LRR), most frequent | PMID 40246852, 39516462 |
| c.436_466del p.(Glu146Serfs*6) | Frameshift | PMID 26294103 |
| p.Cys61Tyr | Missense | PMID 26294103 |
| c.320A>G p.(Tyr107Cys), homozygous | Missense (LRRCT) | PMID 27548899 |
| p.(Tyr107His) + p.(Val111Met) | Missense (LRRCT) | PMID 27548899 |
| c.319T>C p.(Tyr107His) + c.347C>T p.(Pro116Leu) | Missense | PMID 37901396 |
| c.340_351dup p.(Thr114_Arg117dup) | In-frame duplication (LRRCT) | PMID 34915818, 38153748 |
| c.144-6_159del; c.545+1G>A | Splice | PMID 38153748 |
| c.373+91A>G | Deep-intronic, aberrant splicing | PMID 39516462 |
| c.96+6T>A; c.96+1G>A; p.Ala12SerfsTer60; p.Met109AlafsTer10; p.Glu96Lys; p.Leu23Pro; an exon deletion | Splice / frameshift / missense / CNV | PMID 40246852† |
| p.(Leu224Pro) | Missense (CTD; SMDAX) | PMID 39255848 |

**Variant classes and genotype–phenotype findings:**
- Across 31 variants in Schmidt et al. 2025 there were 13 missense, 12 frameshift or deletion and 2 splice variants.† The abstract states: "Patients with the most severe ophthalmic and skeletal phenotypes had disease-associated variants within conserved leucine-rich regions of CFAP410."
- Sangermano et al. 2024 (PMID 39516462) found no clear correlation between variant and phenotype severity: "the frequently encountered missense variant p.(Arg73Pro), often found in syndromic cases, was also associated with non-syndromic retinal degeneration." Their abstract also says c.373+91A>G is "the first likely pathogenic deep-intronic variant identified in this gene."
- **Gene-level frequency:** CFAP410 accounted for 0.6% of mutations in 163 Chinese cone-rod dystrophy probands (Huang et al. 2016, PMID 26992781).

**Functional consequence: loss of function.**
- "The identified C21orf2 mutations decreased protein stability and affected cytoplasmic localization of C21orf2" (Suga 2016, PMID 27548899).
- Yang 2023 (PMID 37901396) found reduced stability of mutant protein in HEK293T cells and "ubiquitination level was altered."
- Stadler 2025 (PMID 40018707) concluded "the single-residue mutations in the CFAP410-NTD cause human diseases by destabilizing the structure."
- Iyer et al. 2019 (PMID 29343210) made computational predictions of structural effects.

**Not retrieved or not established:**
- ACMG classifications and gnomAD allele frequencies were not retrieved. Check ClinVar, for example RCV000492052 ([ClinVar](https://ncbi.nlm.nih.gov/clinvar/RCV000492052)).
- Modifier genes: none established. In an Ashkenazi family, genome sequencing implicated two independent genes. One affected relative had a homozygous deletion affecting a retinal transcript of *C21orf2* (Gustafson et al. 2017, PMID 28837078).
- Epigenetics: none reported for the retinal disease.
- Chromosomal abnormalities: no recurrent ones. Exon-level deletions have been reported.†

## 5. Environmental Information

There are no known environmental, lifestyle or infectious contributors. Avoiding bright light (photophobia management) is supportive care, not a disease modifier.

## 6. Mechanism / Pathophysiology

**Causal chain:**
1. Biallelic CFAP410 variants (missense in the LRR/LRRCT, truncating, or splice) **lead to** destabilised or absent CFAP410 protein. This is shown in cells (PMID 27548899, 37901396) and by structural analysis (PMID 40018707).
2. Loss or misfolding of the LRR domain **results in** loss of binding to NEK1. "Endogenous NEK1 and C21ORF2 form a tight complex in human cells", and AlphaFold predicts "an extended binding interface between a leucine-rich repeat domain in C21orf2" and the NEK1 C-terminal interaction domain (PMID 37188479; cell lines).
   - **Branch A:** CTD defects such as p.Leu224Pro **disrupt** tetramer assembly and **lead to** loss of basal body localisation (PMID 39255848; *T. brucei* and structural data).
3. Loss of a functional NEK1–CFAP410 complex at the ciliary basal body **leads to** impaired assembly and/or maintenance of the cilium. Kinase-dead NEK1 or mutants that weaken CFAP410 binding "compromise ciliogenesis" (PMID 37188479).
4. In photoreceptors, CFAP410 sits at the daughter basal body, adjacent centriole and connecting cilium (PMID 26294103, 26974433). Defective connecting-cilium function **is inferred to lead to** faulty transport to the outer segment. This step is inferred and not shown in a retinal model.
5. Cones, then rods, degenerate (inferred). This **results in** reduced or extinguished ERGs, ellipsoid-zone loss, macular atrophy and bone-spicule pigment migration (clinical, PMID 40246852, 38153748).
6. Clinical result: early loss of acuity, photophobia and dyschromatopsia, then nyctalopia and field constriction.
   - **Branch B (staphyloma):** Macular or posterior staphyloma without high myopia **is associated with** the disease. The mechanism linking ciliary dysfunction to scleral ectasia is unknown and not demonstrated.
   - **Branch C (skeletal):** CFAP410 loss in chondrocytes **is linked to** abnormal cartilage differentiation, which leads to SMDAX features and short stature. "Functional data in chondrocyte suggest C21orf2 is implicated in cartilage differentiation" (PMID 26974433).
   - **Branch D (DNA repair, uncertain retinal relevance):** CFAP410 knockdown impairs homologous recombination: "homologous recombination, but not non-homologous end joining repair, was found to be impaired after C21ORF2 attenuation" (Fang 2015, PMID 26290490). This was confirmed in PMID 37188479. It is relevant to ALS models (PMID 40933646). A role in retinal degeneration has not been shown.

**Suggested GO terms:**
- GO:0060271 (cilium assembly)
- GO:1905515 (non-motile cilium assembly)
- GO:0045494 (photoreceptor cell maintenance)
- GO:0006302 (double-strand break repair)

**Suggested CL terms:**
- CL:0000573 (retinal cone cell)
- CL:0000604 (retinal rod cell)
- CL:0000210 (photoreceptor cell)
- CL:0002586 (retinal pigment epithelial cell), secondary
- CL:0000138 (chondrocyte), syndromic branch

**Not involved or not studied:**
- Metabolic and immune involvement: none reported.
- Omics: no transcriptomic, proteomic or single-cell studies of patient tissue were found.
- The gene was linked to ciliogenesis through an siRNA ciliogenesis screen (Wheway et al. 2015, PMID 26167768; I did not read the abstract verbatim).

## 7. Anatomical Structures Affected

**Organ level:**
- **Primary:** UBERON:0000970 (eye), specifically UBERON:0000966 (retina).
- **Secondary:** UBERON:0001773 (sclera), as staphyloma.
- **Syndromic:** UBERON:0001434 (skeletal system) and UBERON:0002228 (rib).
- **Body systems:** visual system; musculoskeletal system in the syndromic subset.

**Tissue and cell level:**
- UBERON:0001787 (photoreceptor layer of retina), UBERON:0000053 (macula lutea) and UBERON:0001786 (fovea centralis).
- Cones and rods (CL terms above).

**Subcellular level:**
- GO:0032391 (photoreceptor connecting cilium)
- GO:0036064 (ciliary basal body)
- GO:0005814 (centriole)
- GO:0005929 (cilium)
- Downstream effect on GO:0001750 (photoreceptor outer segment) is inferred.

**Lateralization:** Bilateral and symmetric. Staphyloma was bilateral in 4 of 6 patients who had it.†

## 8. Temporal Development

**Onset:**
- Mean age at onset of visual symptoms was 11.4 years (median 6.0; range under 1 month to 50 years).† 37 of 49 patients had onset before age 18.†
- In Khan 2015, all three probands first had reduced vision at ages 3–6 years.
- Onset is insidious.

**Progression:**
- Disease is chronic and slowly progressive. Mean LogMAR acuity was 0.81 at first visit and 0.83 at the most recent visit.†
- Staging by fundus autofluorescence:†
  - Cone-rod form: perimacular hyperautofluorescence, then a bright perifoveal ring with peripheral hypoautofluorescence.
  - Rod-cone form: a macular hyperautofluorescent ring, then peripapillary hypoautofluorescence and peripheral RPE atrophy.
- On OCT, ellipsoid-zone fragmentation progresses to outer retinal loss and macular atrophy.†
- Chiu 2022 reported 16 years of follow-up (PMID 34915818).

**Remission:** None.

**Critical periods:** Childhood is the window for future gene-directed therapy, before outer retinal loss. This is inferred and not studied.

## 9. Inheritance and Population

**Inheritance and penetrance:**
- Inheritance is autosomal recessive: HP:0000007 (Autosomal recessive inheritance).
- Penetrance in biallelic carriers appears complete.
- Expressivity is variable: non-syndromic versus SMDAX-syndromic, cone-rod versus rod-cone, and staphyloma present or absent (PMID 40246852, 39516462).
- No anticipation and no germline mosaicism have been reported.

**Epidemiology:**
- Prevalence and incidence are unknown. It is ultra-rare, with about 50 or more published patients: 49 in Schmidt 2025, 16 families in Sangermano 2024, and a review of 34 earlier cases (Shinbashi et al. 2023, PMID 36950666).

**Population distribution:**
- Patients have been reported from Saudi Arabia (PMID 26294103), Japan (PMID 27548899), China (PMID 26992781, 37901396, 38153748), Korea (Shin et al. 2020, PMID 33307614), Taiwan (PMID 41692763), Ashkenazi Jewish families (PMID 28837078) and multi-ethnic international cohorts. Of the 21 patients with recorded ancestry in Schmidt 2025, 17 were European.†
- Founder effect: p.(Arg73Pro) is recurrent, but no haplotype analysis was retrieved.
- Carrier frequency: not retrieved.
- Sex ratio: 20 male and 29 female in Schmidt 2025, consistent with no sex bias.†

## 10. Diagnostics

**Electrophysiology:** Full-field ERG shows cone-predominant or combined loss, often non-recordable in adults (PMID 26294103, 38153748).

**Imaging:**
- OCT and swept-source OCT show staphyloma, ellipsoid-zone loss and outer retinal thinning (PMID 37901396, 38153748).
- Ultra-widefield fundus autofluorescence can show double hyperautofluorescent rings (PMID 38153748).
- Visual fields, and colour vision testing.

**Laboratory and biomarkers:** No specific laboratory tests or biomarkers exist.

**Genetic testing:**
- Use an inherited retinal disease (IRD) gene panel or exome that includes CFAP410. Genomics England PanelApp lists *C21orf2* on its retinal disorders panel ([PanelApp](https://panelapp.genomicsengland.co.uk/panels/307/gene/C21orf2)).
- Genome sequencing and RNA analysis matter because of deep-intronic and splice variants. c.373+91A>G was missed by coding-only approaches (PMID 39516462), and exome sequencing failed in the Ashkenazi family where genome sequencing succeeded (PMID 28837078).
- CNV analysis can detect exon deletions.†
- Karyotype, FISH, mtDNA and repeat expansion testing are not indicated.
- NCIT:C15709 (Genetic Testing).

**Differential diagnosis:**
- Other cone-rod dystrophies, such as CNGA3, the most common cause in the Chinese cohort (PMID 26992781).
- Other ciliopathy RP genes.
- Pathologic myopia with staphyloma. Distinguishing feature: in RDMS the staphyloma occurs without high myopia.
- Syndromic ciliopathies with skeletal involvement, such as NEK1-related axial SMD (PMID 28123176) and Jeune syndrome. A CFAP410 Jeune case is reported (McInerney-Leo et al. 2017, PMID 28422394).

**Screening:** Cascade testing of siblings and carrier testing in consanguineous families. No population screening exists.

**Recommended work-up (practical inference):** Skeletal survey and height assessment in confirmed cases, given the 22.4% skeletal rate.

## 11. Outcome / Prognosis

- **Survival:** No reported effect on life expectancy. Vision outcome ranges from preserved 20/20 to no light perception.†
- **Morbidity:** Childhood-onset visual disability that progresses slowly. Associated features are cataract (13/49)† and skeletal morbidity in the syndromic subset.
- **Prognostic factors:** Variants in conserved leucine-rich regions are linked to more severe ophthalmic and skeletal disease (PMID 40246852). This is disputed by PMID 39516462.
- **Recovery:** Not expected.
- **Prognostic biomarkers:** None.
- **Quality of life:** No QoL data exist.

## 12. Treatment

**No disease-modifying therapy exists.** No CFAP410-specific clinical trials were identified, though I did not query ClinicalTrials.gov directly.

**Pharmacotherapy:** None. Pharmacogenomics is not applicable. One patient reportedly received growth hormone, with no response recorded; this is unverified.†

**Supportive care:**
- Refraction and low-vision rehabilitation. No NCIT term was found for "low vision aid".
- Tinted lenses or sunglasses for photophobia: NCIT:C211881 (Sunglasses).
- Cataract surgery when indicated (7/49 had it).†
- Orthopaedic care for scoliosis or hip dysplasia in SMDAX.

**Gene therapy:**
- No preclinical CFAP410 gene therapy studies were found.
- The CFAP410 coding sequence is small (about 256 amino acids, based on the p.Leu224 residue in the CTD and the reported frameshifts). This would make it suitable for AAV packaging, but this is inferred.
- NCIT:C15238 (Gene Therapy) is a prospective term only.
- Splice-modulating antisense oligonucleotides could in principle target deep-intronic c.373+91A>G. This is speculative and has not been reported.

**Genetic counselling:** NCIT:C15240 (Genetic Counseling).

## 13. Prevention

- **Primary prevention:** None available apart from reproductive options.
- **Genetic counselling:** Recurrence risk is 25% for carrier couples. Options include carrier testing in at-risk relatives and consanguineous families, prenatal diagnosis or PGT once familial variants are known, and cascade testing of siblings.
- **Secondary prevention:** Early molecular diagnosis enables trial eligibility and rehabilitation.
- **Tertiary prevention:** Monitor for cataract and skeletal complications.
- **Not applicable:** Vaccines, behavioural or public-health measures, and prophylaxis.

## 14. Other Species / Natural Disease

- No naturally occurring CFAP410 disease was found in animals. I did not search OMIA.
- **Conservation:** CFAP410 is conserved from humans to protists. Crystal structures of the CTD exist for human, *Trypanosoma brucei* and *Chlamydomonas* (NCBITaxon:3055, Chlamydomonas reinhardtii), all forming a tetrameric bundle (PMID 39255848). The *T. brucei* NTD structure has been solved at 1.0 Å (PMID 40018707).
- **Orthologs:** The mouse ortholog is NCBI Gene 67884 ([NCBI Gene](https://ncbi.nlm.nih.gov/gene/67884)), in NCBITaxon:10090 (Mus musculus).
- **Zoonotic potential:** Not applicable.

## 15. Model Organisms

- **Mammalian:**
  - A conditional *Cfap410* knockout mouse is offered commercially ([genOway](https://www.genoway.com/product/knockout-mouse-models/cfap410)).
  - MGI lists targeted alleles, according to NCBI Gene.
  - **No published retinal phenotype of a Cfap410 mouse was found.** This is a major gap.
- **Zebrafish:** ALS-related work has reported motor phenotypes, according to search snippets that I did not verify. No zebrafish retinal model was found.
- **Protist:** *T. brucei* models CFAP410 localisation to the basal body and the disruptive effect of p.Leu224Pro (PMID 39255848).
- **Cellular models:**
  - HEK293T overexpression to measure variant stability and ubiquitination (PMID 37901396, 27548899).
  - Human cell lines for NEK1 complex and ciliogenesis assays (PMID 37188479).
  - DNA repair knockdown assays (PMID 26290490).
  - Chondrocyte differentiation (PMID 26974433).
  - ALS iPSC and motor neuron models (PMID 39227882, 40933646).
- **Not found:** iPSC-derived retinal organoids for RDMS.
- **Limitations:** No animal or organoid model yet reproduces photoreceptor degeneration or staphyloma.

---

### Key references (PMIDs checked in PubMed/Europe PMC)
- 26294103 Khan 2015 Br J Ophthalmol
- 23105016 Abu-Safieh 2013 Genome Res
- 27548899 Suga 2016 IOVS
- 26974433 Wang 2016 PLoS One
- 26992781 Huang 2016 Exp Eye Res
- 28837078 Gustafson 2017 Genes
- 31431468 Kurashige 2020 JNNP
- 33307614 Shin 2020 Korean J Ophthalmol
- 34915818 Chiu 2022 Ophthalmic Genet
- 36950666 Shinbashi 2023 Clin Case Rep
- 37901396 Yang 2023 Front Med
- 38153748 Li 2023 IOVS
- 37188479 Gregorczyk 2023 Life Sci Alliance
- 26290490 Fang 2015 ABBS
- 39255848 Stadler 2024 Open Biol
- 40018707 Stadler 2025 Front Cell Dev Biol
- 39516462 Sangermano 2024 npj Genom Med (DOI 10.1038/s41525-024-00439-3)
- 40246852 Schmidt 2025 npj Genom Med (DOI 10.1038/s41525-025-00489-1; PMC12006490)
- 39703094 De Decker 2025 Brain
- 40933646 Ferguson 2025 iScience
- 28422394 McInerney-Leo 2017 Am J Med Genet A
- 28123176 Wang 2017 J Hum Genet

Sources: [NCBI OMIM 617547](https://view.ncbi.nlm.nih.gov/omim/617547) · [KEGG H02914](https://www.kegg.jp/entry/H02914) · [MedGen](https://www.ncbi.nlm.nih.gov/medgen/1381980) · [ClinVar RCV000492052](https://ncbi.nlm.nih.gov/clinvar/RCV000492052) · [Frontiers Yang 2023](https://www.frontiersin.org/articles/10.3389/fmed.2023.1216427) · [BJO Khan 2015](https://bjo.bmj.com/content/99/12/1725.info) · [PanelApp](https://panelapp.genomicsengland.co.uk/panels/307/gene/C21orf2) · [genOway Cfap410](https://www.genoway.com/product/knockout-mouse-models/cfap410) · [NCBI Gene 67884](https://ncbi.nlm.nih.gov/gene/67884) · [Europe PMC REST](https://www.ebi.ac.uk/europepmc/webservices/rest/) · [EBI OLS4](https://www.ebi.ac.uk/ols4/)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 31 |
| Resolved | 31 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 12 |
| Quoted claims found in source | 12 |
| Quoted claims **not** found in source | 0 |
| References weighed for topical relevance | 31 |
| On topic | 23 |
| Off topic | 0 |

All extracted references resolved successfully.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 58 |
| Resolved | 36 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 21 |
| Not in the configured ontologies | 1 |
| Terms whose name was checked | 31 |
| Terms named correctly | 31 |
| Terms named as a **different** term | 0 |

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `ORPHA:653709` (1 mention), reported as "Orphanet"

### Terms the ontology service could not be reached for

20 term(s) could not be checked because the ontology service was unreachable (a timeout, 5xx, 408 or 429), not because anything looks wrong with them. Re-run when the service is reachable -- the label cache resumes, so only the unresolved terms are retried:

- `HP:0000613` (1 mention)
- `HP:0007641` (1 mention)
- `HP:0000639` (1 mention)
- `HP:0030856` (1 mention)
- `HP:0000773` (1 mention)
- `GO:0045494` (1 mention)
- `CL:0000210` (1 mention)
- `UBERON:0000966` (1 mention)
- `UBERON:0001773` (1 mention)
- `UBERON:0001434` (1 mention)
- `UBERON:0001787` (1 mention)
- `UBERON:0000053` (1 mention)
- `UBERON:0001786` (1 mention)
- `GO:0032391` (1 mention)
- `NCIT:C15709` (1 mention)
- `NCIT:C211881` (1 mention)
- `NCIT:C15238` (1 mention)
- `NCIT:C15240` (1 mention)
- `NCBITaxon:3055` (1 mention)
- `NCBITaxon:10090` (1 mention)

### Terms whose obsolescence could not be checked

11 term(s) resolved, so they exist, but the ontology service was unreachable for the deprecation check -- treat their obsolescence as unknown rather than clean, and re-run to confirm:

- `MONDO:0060507` (2 mentions)
- `HP:0007663` (1 mention)
- `HP:0000548` (1 mention)
- `HP:0001133` (1 mention)
- `HP:0007737` (1 mention)
- `HP:0007843` (1 mention)
- `HP:0000540` (1 mention)
- `HP:0004322` (1 mention)
- `GO:0006302` (1 mention)
- `GO:0001750` (1 mention)
- `HP:0000007` (1 mention)

36 of 58 terms resolved to a current term; the rest could not be looked up either way.