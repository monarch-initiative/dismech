---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-04T11:32:38.177152'
end_time: '2026-12-04T11:36:58.329196'
duration_seconds: 260.15
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Cataracts, Hearing Impairment, Nephrotic Syndrome, and Enterocolitis
  mondo_id: MONDO:0957400
  category: Mendelian
  causal_genes: DKC1, NOP10
  omim_id: not recorded
  synonyms: CHINE syndrome; CHINE1; CHINE2; nephrotic syndrome with cataracts, hearing
    impairment, and enterocolitis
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
  num_turns: 14
  total_cost_usd: 0.9430039149999999
  session_id: 1de7990e-86a6-460c-9756-88ad46dd1c9b
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 22
  retrieval_calls: 20
  assistant_text_blocks: 3
citation_count: 16
reference_validation:
  total_references: 6
  verified: 6
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 4
  quotes_valid: 3
  quotes_unsupported: 1
  unsupported_quote_references:
  - PMC:PMC2882227
  relevance_assessed: 6
  on_topic: 5
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 59
  verified: 58
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 9
  labels_matching: 5
  labels_variant: 4
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Cataracts, Hearing Impairment, Nephrotic Syndrome, and Enterocolitis
- **MONDO ID:** MONDO:0957400 (if available)
- **Causal gene(s):** DKC1, NOP10
- **OMIM:** not recorded
- **Synonyms:** CHINE syndrome; CHINE1; CHINE2; nephrotic syndrome with cataracts, hearing impairment, and enterocolitis
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Cataracts, Hearing Impairment, Nephrotic Syndrome, and Enterocolitis** covering all of the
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


## Output

Checking the primary paper and the OMIM entries; next I'm getting the full text through Europe PMC.

Now looking for later case reports, Orphanet/MONDO entries, and the model organisms.

# CHINE syndrome (Cataracts, Hearing Impairment, Nephrotic Syndrome, and Enterocolitis; MONDO:0957400): research report

**How I read the request:** The target is the grouping MONDO:0957400, which covers two forms caused by **DKC1** (dyskerin, Xq28) and **NOP10** (15q14). They are listed in OMIM as **CHINE1** (#301108, DKC1, X-linked) and **CHINE2** (#620425, NOP10, autosomal recessive). The OMIM "not recorded" field in the template probably reflects that this MONDO term groups both entries. I could not open the MONDO record itself, so the MONDO:0957400 mapping is taken from the template and is unchecked.

**Limits on the evidence:**
- Almost everything known comes from one primary paper: Balogh et al., *PNAS* 2020;117(26):15137–15147, PMID 32554502, PMC7334496, doi:10.1073/pnas.2002328117.
- I could not get its complete verbatim text. The PDF was too large or blocked, and the Europe PMC XML returned an error. Details marked "(PMC summary)" come from a partial, model-extracted reading of the PMC page and should be checked against the article.
- I could read the OMIM #301108 entry only through a model summary of a mirror. The #620425 entry would not load; its content here comes from search snippets.
- My searches found no later case reports, though the search index may have missed them. I did not query ClinVar, gnomAD or Orphanet directly. Where a section has no retrieved data, it says so.

---

## 1. Disease information

**Overview.** CHINE syndrome is a very rare infantile-onset disorder affecting several organs:
- steroid-resistant nephrotic syndrome
- congenital or early cataracts
- sensorineural hearing loss
- enterocolitis
- death in early childhood

It is caused by hypomorphic variants at the interface where two proteins of the same RNA-modifying complex bind: **dyskerin (DKC1)** and **NOP10**. Both are core proteins of the box H/ACA small nucleolar ribonucleoprotein (snoRNP), which modifies RNA by pseudouridylation. The variants reduce rRNA pseudouridylation, which the authors propose causes ribosomal dysfunction.

The disease is allelic with dyskeratosis congenita (DC), but patients lack the typical mucocutaneous signs of DC. The abstract states: "We found telomere attrition in both pedigrees, but no mucocutaneous abnormalities suggestive of DC" (PMID 32554502). It concludes the disorder is "the consequence of defective snoRNP pseudouridylation and ribosomal dysfunction" (PMID 32554502).

**Identifiers**

| Resource | ID |
|---|---|
| MONDO | MONDO:0957400 (from the template; not checked) |
| OMIM | #301108 CHINE1 (DKC1, Xq28, "?" provisional, phenotypic series PS301108); #620425 CHINE2 (NOP10, 15q14) ([OMIM mirror 301108](https://git.lsit.ucsb.edu/publicdata/nih-gov/raw/branch/main/www.ncbi.nlm.nih.gov/omim/301108)) |
| MedGen | 1840207 (CHINE1); 1841226 ([MedGen](https://ncbi.nlm.nih.gov/medgen/1841226)); GTR condition C5830590 (CHINE2) ([GTR](https://ncbi.nlm.nih.gov/gtr/conditions/C5830590)) |
| KEGG DISEASE | H03003 ([KEGG](https://www.kegg.jp/entry/H03003+-ja)) |
| Orphanet | none found |
| ICD-10/ICD-11, MeSH | no specific code or descriptor found; nearest are generic codes, e.g., ICD-10 N04 nephrotic syndrome and Q87.8 other specified congenital malformation syndromes (my assignment, not retrieved from a source) |

**Synonyms:** CHINE syndrome; CHINE1 (DKC1-related, X-linked); CHINE2 (NOP10-related, autosomal recessive); nephrotic syndrome with cataracts, hearing impairment, and enterocolitis.

**Source type:** The data come from individual-patient case reports: two pedigrees in one study. They are not from registries or electronic health records.

## 2. Etiology

**Causal factors**
- The cause is genetic: germline hypomorphic missense variants.
  - **DKC1 c.616G>A p.Glu206Lys**, hemizygous in males and heterozygous in females.
  - **NOP10 c.47C>T p.Thr16Met**, homozygous (PMID 32554502).
- Mechanistically, the variants weaken the dyskerin–NOP10 interface and disturb the catalytic site, which reduces rRNA pseudouridylation.

**Genetic risk factors**
- In females, the main modifier of severity is the X-inactivation pattern. Females heterozygous for p.Glu206Lys had cataracts and sensorineural deafness, "but nephrotic syndrome in only one case of skewed X-inactivation" (PMID 32554502).
- NOP10 disease arose in a pedigree studied by linkage to 15q14 (PMC summary). I could not confirm whether the parents were consanguineous; homozygosity makes it plausible.

**Environmental risk factors:** none described.

**Protective factors:** none identified. Random or favourable X-inactivation in carrier females appears to protect against the kidney phenotype (inferred from the skewed-X-inactivation finding).

**Gene–environment interactions:** none reported.

## 3. Phenotypes

These come from 6 affected DKC1 males, 7 phenotypically affected DKC1 heterozygous females (plus 2 unaffected carriers), and 2 NOP10 homozygotes (PMID 32554502; OMIM 301108). Frequencies in the table are approximate counts from the Table 1 extraction, which may be incomplete.

| Phenotype | HPO (suggested) | Onset / course | Frequency |
|---|---|---|---|
| Steroid-resistant nephrotic syndrome | HP:0008677 (Congenital nephrotic syndrome) / HP:0000100 (Nephrotic syndrome); HP:0031263 (Steroid-resistant nephrotic syndrome) | Infancy to 2.5 y; progressive | DKC1 males: most or all; NOP10: 2/2; females: 1/7 nephrotic plus 1 with non-nephrotic proteinuria (HP:0000093) |
| FSGS / MPGN on biopsy | HP:0000097 (FSGS); HP:0000793 (Membranoproliferative glomerulonephritis) | Childhood | NOP10 IV:3 FSGS; V:2 MPGN; diffuse foot-process effacement (PMC summary) |
| Cataract | HP:0000518; HP:0000519 (Congenital cataract) | Infancy in males and NOP10; age 4–17 y in females | Nearly all males; 2/2 NOP10; 5/7 females |
| Sensorineural hearing impairment | HP:0000407 | Congenital (NOP10, "at birth"); age 1.5–17 y in females | Universal among affected people |
| Enterocolitis | HP:0004387 | Infancy | Males and NOP10 patients; never in females (OMIM) |
| Failure to thrive | HP:0001508 | Infancy | Common in both sexes |
| Bone marrow failure | HP:0005528 | Childhood | 3 DKC1 males (OMIM) |
| Retinitis pigmentosa / pigmentary retinopathy | HP:0000510 / HP:0000580 | Childhood or adolescence | 3 females |
| Microphthalmia | HP:0000568 | Congenital | 2 females (OMIM); also zebrafish |
| Mandibular / maxillary hypoplasia | HP:0000347 / HP:0000327 | Congenital | 2 females each |
| Cerebellar atrophy (vermis); cerebellar hypoplasia (NOP10 V:2) | HP:0001272; HP:0001321 | — | 2 females; 1 NOP10 patient |
| Pineal hypoplasia | (no exact HPO term; use HP:0012422 or free text) | — | 2 females |
| Hypomyelination | HP:0003429 | — | NOP10 V:2 (PMC summary; abbreviation uncertain) |
| Mild hyperkeratosis | HP:0000962 | — | 1 female |
| Short telomeres (lab) | HP:0031413 (Telomere shortening) | — | Both pedigrees |
| Reduced rRNA pseudouridine (lab) | (no HPO term) | — | Patient PBMCs |
| Early death | HP:0003811 (Neonatal death is not appropriate) / HP:0011420 (Age of death) | 2.5–7.5 y (males), ~3 y (NOP10) | All males and NOP10 patients |

**Quality of life:** No formal quality-of-life studies exist. Morbidity is severe: dual sensory impairment (cataract plus deafness), renal failure needing renal replacement therapy (PMC summary: female IV:4 needed it by about 6 y), chronic enterocolitis and failure to thrive.

## 4. Genetic and molecular information

**Causal genes**
- **DKC1** (dyskerin pseudouridine synthase 1)
  - HGNC:2890 (my recollection; not checked this session), OMIM *300126, Xq28.
  - Allelic disorders: X-linked DC (DKCX, OMIM 305000) and Hoyeraal–Hreidarsson syndrome.
- **NOP10** (NOP10 ribonucleoprotein)
  - OMIM *606471, 15q14.
  - Allelic disorder: autosomal recessive DC (DKCB1, OMIM 224230). The first NOP10 DC mutation was reported by Walne et al., *Hum Mol Genet* 2007, PMID 17507419: "the first documented mutations in NOP10 as the genetic basis for one subtype of autosomal recessive DC" ([PMC2882227](https://pmc.ncbi.nlm.nih.gov/articles/PMC2882227)).

**Variants (PMID 32554502)**

**DKC1 c.616G>A, p.Glu206Lys** (OMIM allelic variant 300126.0016)
- Found by linkage to a 5.1-Mb region on distal Xq (LOD 3.01), followed by sequencing.
- Arose de novo in the founder generation; germline mosaicism in I:2 was presumed.
- Affects a universally conserved glutamate.
- Absent from gnomAD and "in 555 alleles of 368 ethnically matched controls".
- Classified Pathogenic by ACMG/AMP criteria (PS2, PM1, PM2, PP1–PP3).

**NOP10 c.47C>T, p.Thr16Met, homozygous** (OMIM 606471.0003)
- Found by linkage to 2.6 Mb at 15q14 (LOD 3.03) and exome sequencing.
- Not found in the general population (PMC summary).
- Classified Likely pathogenic (PM1, PM2, PP1, PP3).

**Variant class and effect**
- Both are missense, germline, and hypomorphic (partial loss of function). They are not null.
- They sit at the dyskerin–NOP10 interface, "distinct from DC-associated sites" (abstract paraphrase).
- I did not retrieve ClinVar records.

**Modifier genes and epigenetics:** X-chromosome inactivation skewing, an epigenetic mechanism, modifies severity in females. No other modifiers have been reported.

**Chromosomal abnormalities:** none.

## 5. Environmental information

No environmental, lifestyle or infectious causes are known; the disorder is purely genetic. The enterocolitis is not reported to have an infectious cause (this is not stated in the retrieved text).

## 6. Mechanism / pathophysiology

**Causal chain**
1. A germline missense variant at the dyskerin–NOP10 interface (DKC1 E206K or NOP10 T16M) **leads to** altered hydrogen bonding between dyskerin and NOP10.
   - Evidence: pressure-tuning fluorescence spectroscopy and 600-ns molecular dynamics (in vitro and computational; PMC summary).
   - The complex still forms (co-immunoprecipitation), but NOP10 T16M protein levels are reduced in patient cells.
2. The altered interface **results in** displacement of dyskerin's catalytic Asp125 from the target uridine in the H/ACA snoRNP active site. This was predicted computationally by molecular dynamics.
3. A less efficient catalytic site **leads to** reduced pseudouridylation of rRNA.
   - Shown by HPLC-MS on patient PBMCs: lower Ψ/U ratio (human).
   - Shown as reduced 18S pseudouridylation in zebrafish dkc1 mutants.
   - **Tissue specificity:** patient fibroblasts and skin showed normal levels (PMC summary).
4. Hypomodified rRNA **leads to** ribosomal dysregulation: higher 28S/18S ratio and upregulation of ribosome-assembly genes in zebrafish (model organism).
5. Ribosomal stress **leads to** Tp53 stabilization and a cell-cycle/proliferation defect (zebrafish).
   - Loss of tp53 did not rescue the phenotype, apart from partial rescue of blood formation. A p53-independent pathway is therefore implied.
6. Impaired proliferation and differentiation of highly demanding tissues **results in** organ-specific disease. This tissue link is inferred, not shown directly in human tissue. Branches:
   - **6a. Kidney:** loss of podocytes (fewer Wt1+ podocytes in fish) → foot-process effacement and FSGS/MPGN → steroid-resistant nephrotic syndrome → kidney failure.
   - **6b. Lens:** lens fibre differentiation defect → cataract (fish lens opacity, microphthalmia).
   - **6c. Inner ear:** hair-cell or otic defect → sensorineural deafness (fish inner-ear defects).
   - **6d. Intestine:** undifferentiated gut epithelium → enterocolitis.
   - **6e. Bone marrow:** haematopoietic defect → bone marrow failure in some males.
7. **Parallel branch: telomeres.** Reduced H/ACA function **may lead to** lower TERC stability and telomere attrition, which was seen in both families. However, zebrafish mutants had the phenotype "in the absence of telomere attrition" (abstract). That makes telomere shortening an accompanying feature rather than the main driver, which the authors infer.

**Molecular profiling:** zebrafish RNA-seq at 36 hpf (SRA PRJNA548449) showed upregulation of ribosome-assembly genes (PMC summary). No human transcriptomic, proteomic, metabolomic, single-cell or spatial data exist.

**Supporting mouse data (DC context, not CHINE)**
- Hypomorphic *Dkc1^m* mice (about 30% expression) reproduce DC and show reduced rRNA Ψ (Ruggero et al., *Science* 2003;299:259–262; PMID not retrieved).
- Their ribosomes are defective in IRES-dependent translation of mRNAs including p27(Kip1), Bcl-xL and XIAP (Yoon et al., *Science* 2006; PMID not retrieved; described in search snippets, e.g., [PMC3222873](https://pmc.ncbi.nlm.nih.gov/articles/PMC3222873)).

**Suggested GO terms**

| Aspect | Terms |
|---|---|
| Biological process | GO:0031118 rRNA pseudouridine synthesis; GO:0000154 rRNA modification; GO:0042254 ribosome biogenesis; GO:0007004 telomere maintenance via telomerase; GO:0072112 podocyte differentiation (glomerular visceral epithelial cell differentiation); GO:0070306 lens fiber cell differentiation; GO:0007605 sensory perception of sound; GO:0072331 signal transduction by p53 class mediator; GO:0051726 regulation of cell cycle |
| Molecular function | GO:0009982 pseudouridine synthase activity |
| Cellular component | GO:0031429 box H/ACA snoRNP complex; GO:0005730 nucleolus; GO:0005697 telomerase holoenzyme complex |

**Suggested CL terms:** CL:0000653 podocyte; CL:0011004 lens fiber cell; CL:0000202 auditory hair cell; CL:0002563 intestinal epithelial cell; CL:0000037 hematopoietic stem cell.

## 7. Anatomical structures affected

**Organs and systems**
- Primary: kidney / glomerulus (UBERON:0002113 / UBERON:0000074); lens (UBERON:0000965); inner ear / cochlea (UBERON:0001846 / UBERON:0001844); intestine (UBERON:0000160).
- Secondary: bone marrow (UBERON:0002371); retina (UBERON:0000966); cerebellar vermis (UBERON:0004720); pineal gland (UBERON:0001905); mandible and maxilla (UBERON:0001684, UBERON:0002397).
- Systems: renal, visual, auditory, digestive, haematopoietic, nervous, craniofacial.

**Cells:** podocytes, lens fibre cells, cochlear hair cells, intestinal epithelium, haematopoietic progenitors.

**Subcellular:** nucleolus and Cajal bodies, where the H/ACA snoRNP and scaRNPs act (GO:0005730, GO:0015030), and the ribosome (GO:0005840).

**Laterality:** cataracts and hearing loss are bilateral (implied by the need for hearing aids and cataract surgery; laterality is not explicitly stated in the retrieved text).

## 8. Temporal development

**Onset**
- Congenital or infantile in males and NOP10 homozygotes. Deafness is present "at birth" in NOP10 patients, and nephrotic syndrome starts in infancy up to 2.5 y.
- In heterozygous females, onset ranges from childhood to adolescence: hearing loss at 1.5–17 y, cataract at 4–17 y.

**Progression**
- In males and NOP10 patients, the course is rapidly progressive and lethal: death at 2.5–7.5 y (DKC1) and about 3 y (NOP10).
- In females, the course is chronic and compatible with survival into the 40s to 60s (ages 11–60 at last follow-up).

**Remission:** none reported. The nephrotic syndrome is steroid-resistant.

**Critical periods:** early infancy, when hearing rehabilitation and cataract surgery matter for sensory development (clinical inference).

## 9. Inheritance and population

**Epidemiology:** only 2 families have been reported worldwide (PMID 32554502). Prevalence and incidence are unknown; it is ultra-rare.

**Inheritance**
- **CHINE1 (DKC1):** X-linked. OMIM lists X-linked dominant with incomplete penetrance in females, with males more severely affected.
  - Two heterozygous females were unaffected.
  - Expressivity in females is variable and tracks with X-inactivation skewing.
- **CHINE2 (NOP10):** autosomal recessive (homozygous).

**Other inheritance features**
- Germline mosaicism was presumed in the DKC1 founder.
- No anticipation.
- No founder effects or carrier frequencies are known. The variants are absent from gnomAD (DKC1, stated directly; NOP10, "not found in the general population").

**Demographics:** The DKC1 family was described as having ethnically matched controls, but I did not retrieve the specific ethnicity or geography of either family. In CHINE1, males are more severely affected. Both NOP10 patients are listed as female in the extracted table, but the abstract says "two children", so sex should be checked.

## 10. Diagnostics

**Laboratory**
- Urinalysis and urine protein:creatinine ratio for proteinuria.
- Serum albumin.
- Renal function.
- Full blood count for bone marrow failure.

**Biopsy**
- Kidney: FSGS or MPGN, with diffuse podocyte foot-process effacement on electron microscopy (PMC summary).

**Sensory testing**
- Audiology: ABR and otoacoustic emissions for sensorineural loss.
- Slit-lamp examination for cataract.
- Fundoscopy and ERG for retinopathy (suggested).

**Imaging:** brain MRI showed cerebellar vermis atrophy or hypoplasia, pineal hypoplasia, and possibly hypomyelination.

**Specialised (research) tests**
- Telomere length by flow-FISH, Southern blot or MM-qPCR. Telomeres were shortened; Southern blot P = 0.038 versus age-matched controls (PMC summary).
- rRNA Ψ/U ratio by HPLC-MS in PBMCs (research only). Fibroblasts are not informative.
- X-inactivation assay in female carriers.

**Genetic testing**
- Exome or genome sequencing, or a panel for steroid-resistant nephrotic syndrome or telomere biology disorders that includes DKC1 and NOP10.
- Single-variant (cascade) testing within families.
- Exome sequencing found the NOP10 variant.
- Chromosomal microarray, karyotype, FISH, mtDNA and repeat-expansion testing have no role.

**Differential diagnosis**
- Dyskeratosis congenita / Hoyeraal–Hreidarsson syndrome: mucocutaneous triad, no nephrotic syndrome.
- Galloway–Mowat syndrome: nephrotic syndrome with microcephaly.
- Other genetic steroid-resistant nephrotic syndrome (NPHS1, NPHS2, WT1).
- Alport syndrome: hearing loss, nephropathy and lenticonus.
- Congenital infections, e.g. rubella: cataract, deafness, renal disease.
- Mitochondrial disease, e.g. COQ-related steroid-resistant nephrotic syndrome with deafness.

**Screening:** no newborn screening. Cascade carrier testing of female relatives and family members at risk is appropriate.

## 11. Outcome / prognosis

- **Males and NOP10 homozygotes:** all died in early childhood, at 2.5–7.5 y and about 3 y respectively (PMID 32554502). I could not read the specific causes of death; the table asterisk footnote was cut off.
- **Females:** survive into adulthood, with dual sensory impairment. One female (IV:4) had nephrotic syndrome and needed renal replacement in childhood (PMC summary).

**Complications:** kidney failure, bone marrow failure, chronic enterocolitis and malnutrition, and blindness or deafness.

**Prognostic factors:** sex and genotype (hemizygous/homozygous versus heterozygous), and X-inactivation skewing. No prognostic biomarkers have been validated.

## 12. Treatment

No disease-specific therapy exists, and there are no clinical trials (none found). Management is supportive.

| Intervention | Notes | Suggested NCIT term |
|---|---|---|
| Corticosteroids | Nephrotic syndrome was **steroid-resistant**; cataracts were present before steroids, so they are not steroid-induced (PMC summary) | Corticosteroid therapy |
| Dialysis / kidney transplantation | Renal replacement was used in at least one female (PMC summary); transplant outcomes not reported | Dialysis (C15248); Kidney transplantation (C157952) |
| Cataract extraction | Surgery ages are given in Table 1 | Cataract extraction |
| Hearing aids / cochlear implant | Hearing aids were used (age at fitting recorded) | Hearing aid; Cochlear implantation |
| Nutritional support for enterocolitis and failure to thrive | — | Nutritional support |
| Haematopoietic stem cell transplantation | Not reported in CHINE; used in DC-related bone marrow failure. Extrapolating, telomere-biology-disorder precautions (reduced-intensity conditioning) would apply | Hematopoietic stem cell transplantation |

I checked the NCIT codes for dialysis and kidney transplantation only from memory; verify all NCIT codes before use.

**Not applicable or not available:** pharmacogenomics, gene therapy, RNA therapies, targeted therapies and immunotherapies. Wild-type human DKC1 mRNA rescued zebrafish mutants, which proves the principle but is not a therapy.

## 13. Prevention

- **Primary:** genetic counselling.
  - X-linked (DKC1): carrier females have a 50% risk of affected sons and a 50% risk of carrier daughters, who may have deafness or cataracts.
  - Autosomal recessive (NOP10): 25% recurrence risk.
  - Prenatal diagnosis or PGT-M is possible once the familial variant is known.
  - Presumed germline mosaicism in the DKC1 founder justifies offering testing even when parents test negative.
- **Secondary:** early hearing, eye and urine screening of at-risk infants and of carrier females.
- **Tertiary:** monitoring for kidney failure and bone marrow failure; telomere-disorder-aware care (avoid unnecessary genotoxic exposures). This is extrapolated from DC practice.
- **Not applicable:** vaccines, public-health measures, prophylactic drugs.

## 14. Other species / natural disease

No naturally occurring animal disease has been described; I did not query OMIA. DKC1/Cbf5 and NOP10/Nop10 are conserved from yeast and archaea to humans. In yeast, a catalytic cbf5-D95A mutant reduced IRES-mediated translation by more than 90% ([PMC3222873](https://pmc.ncbi.nlm.nih.gov/articles/PMC3222873)), which supports the conserved link between pseudouridylation and ribosome function. Not zoonotic.

## 15. Model organisms

**Zebrafish (*Danio rerio*, NCBI Taxon 7955; *dkc1*) — the main CHINE model** (PMID 32554502; ZFIN ZDB-PUB-200620-13)
- Alleles: *elu1* and *elu8* (null), *elu2* (hypomorph).
- Null mutants die by about 5 dpf. They show:
  - opaque lenses and microphthalmia
  - inner-ear defects
  - an undifferentiated gut
  - hypoplastic pronephros with fewer Wt1+ podocytes
  - haematopoietic and jaw-cartilage defects
  - a disorganised pineal gland
- *elu2* hypomorphs are viable but growth-retarded.
- Abstract quote: "Zebrafish dkc1 mutants recapitulate the human phenotype and show reduced 18S pseudouridylation, ribosomal dysregulation, and a cell-cycle defect in the absence of telomere attrition."
- Rescue: human wild-type DKC1 mRNA rescues the phenotype; p.Glu206Lys gives only limited rescue, which supports pathogenicity.
- Tp53 is stabilised, but tp53 loss does not rescue the phenotype.
- Limitations: larval lethality prevents study of chronic or progressive disease. Kidney phenotype is limited to the pronephros. No NOP10 fish model was reported.

**Mouse (*Mus musculus*, Taxon 10090; *Dkc1*)**
- The hypomorphic *Dkc1^m* line models X-linked DC (bone marrow failure, cancer, reduced rRNA Ψ, IRES translation defects; Ruggero 2003, *Science* 299:259).
- No kidney, lens or ear phenotype resembling CHINE was reported in the snippets I retrieved.
- No CHINE-specific knock-in (E206K or T16M) has been reported.

**Patient cells:** PBMCs and fibroblasts from both families were used. Fibroblasts lack the pseudouridylation defect, which limits their use as a model.

**Resources:** ZFIN, MGI.

---

### Main evidence summary

| Claim | Evidence type | Source |
|---|---|---|
| DKC1 E206K and NOP10 T16M cause the syndrome | Human genetics (linkage + sequencing) | PMID 32554502 |
| Variants disrupt the dyskerin–NOP10 interface and catalytic site | In vitro / computational | PMID 32554502 |
| Reduced rRNA Ψ in patients | Human cells (PBMC) | PMID 32554502 |
| Zebrafish model reproduces the phenotype without telomere attrition | Model organism | PMID 32554502 |
| X-linked, incomplete penetrance in females, phenotypic series | Curated database | OMIM #301108, #620425 |
| NOP10 allelic AR dyskeratosis congenita | Human genetics | PMID 17507419 |

### Sources
- [Balogh et al. 2020, PNAS (PMC7334496)](https://pmc.ncbi.nlm.nih.gov/articles/PMC7334496/) · [PubMed 32554502](https://www.pubmed.gov/32554502/) · [ZFIN record](https://zfin.org/ZDB-PUB-200620-13) · [UCL manuscript](https://discovery.ucl.ac.uk/id/eprint/10098892/1/Chandler_Combined%20manuscript_final_28.4.20.pdf) · [Orphanews summary](https://international.orphanews.org/newsletter-en/scientific/nl/en20201015.html)
- [OMIM #301108 (mirror)](https://git.lsit.ucsb.edu/publicdata/nih-gov/raw/branch/main/www.ncbi.nlm.nih.gov/omim/301108) · [OMIM #620425 (mirror)](https://git.lsit.ucsb.edu/publicdata/nih-gov/raw/commit/a3492137cada35c1427e5783c176e4344e6cbb56/www.ncbi.nlm.nih.gov/omim/620425) · [OMIM *606471 NOP10](https://git.lsit.ucsb.edu/publicdata/nih-gov/raw/branch/main/www.ncbi.nlm.nih.gov/omim/606471)
- [MedGen 1840207](https://https.ncbi.nlm.nih.gov/medgen/1840207) · [MedGen 1841226](https://ncbi.nlm.nih.gov/medgen/1841226) · [GTR C5830590](https://ncbi.nlm.nih.gov/gtr/conditions/C5830590) · [KEGG H03003](https://www.kegg.jp/entry/H03003+-ja) · [MalaCards CHINE2](https://malacards.org/card/cataracts_hearing_impairment_nephrotic_syndrome_and_enterocolitis_2)
- [Walne et al. 2007 HMG (PMC2882227)](https://pmc.ncbi.nlm.nih.gov/articles/PMC2882227) · [Jack et al. / Dkc1 IRES (PMC3222873)](https://pmc.ncbi.nlm.nih.gov/articles/PMC3222873) · [Meier 2003 Nat Genet commentary](https://www.einsteinmed.edu/labs/tom-meier/publications/Meier_NatGenet_03.pdf)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 6 |
| Resolved | 6 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 4 |
| Quoted claims found in source | 3 |
| Quoted claims **not** found in source | 1 |
| References weighed for topical relevance | 6 |
| On topic | 5 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

- `PMC:PMC2882227`: "the first documented mutations in NOP10 as the genetic basis for one subtype of autosomal recessive DC"
  - closest text in source: "These findings identify the genetic basis of one subtype of AR-DC being due to the first documented mutations in NOP10"

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 59 |
| Resolved | 58 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Terms whose name was checked | 9 |
| Terms named correctly | 5 |
| Terms named as a **different** term | 0 |
| Terms whose name is worth a second look | 4 |

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `HP:0003429` (1 mention) - the report calls it "Hypomyelination"; HP calls it **CNS hypomyelination**
- `HP:0000962` (1 mention) - the report calls it "Mild hyperkeratosis"; HP calls it **Hyperkeratosis**
- `HP:0031413` (1 mention) - the report calls it "Telomere shortening"; HP calls it **Short telomere length**
- `UBERON:0002371` (1 mention) - the report calls it "Secondary: bone marrow"; UBERON calls it **bone marrow**

58 of 59 terms resolved to a current term; the rest could not be looked up either way.