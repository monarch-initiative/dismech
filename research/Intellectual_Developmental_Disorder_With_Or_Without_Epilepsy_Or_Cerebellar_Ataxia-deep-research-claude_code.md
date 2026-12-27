---
provider: claude_code
model: claude-haiku-5-5, claude-opus-4-8
cached: false
start_time: '2026-12-23T19:46:37.034902'
end_time: '2026-12-23T19:53:25.775811'
duration_seconds: 408.74
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Intellectual Developmental Disorder With Or Without Epilepsy Or Cerebellar
    Ataxia
  mondo_id: MONDO:0060745
  category: Mendelian
  causal_genes: RORA
  omim_id: OMIM:618060
  synonyms: IDDECA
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
  web_search_requests: 12
  num_turns: 26
  total_cost_usd: 1.6711362999999997
  session_id: 3ab6e97e-d817-45ff-b1ce-aece2327bd80
  stop_reason: end_turn
  tool_calls: 37
  retrieval_calls: 37
  assistant_text_blocks: 8
citation_count: 29
reference_validation:
  total_references: 14
  verified: 12
  not_found: 2
  unverifiable: 0
  confabulation_rate: 0.143
  quotes_checked: 2
  quotes_valid: 1
  quotes_unsupported: 1
  unsupported_quote_references:
  - PMID:29656859
  relevance_assessed: 12
  on_topic: 7
  unresolved_references:
  - DOI:10.1016/j.ajhg.2018.02.021
  - PMC:PMC7246805
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 8
  verified: 4
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  not_configured: 3
  not_configured_terms:
  - OMIM:618060
  - EXT_ID:39707840
  - MGI:104661
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Intellectual Developmental Disorder With Or Without Epilepsy Or Cerebellar Ataxia
- **MONDO ID:** MONDO:0060745 (if available)
- **Causal gene(s):** RORA
- **OMIM:** OMIM:618060
- **Synonyms:** IDDECA
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Intellectual Developmental Disorder With Or Without Epilepsy Or Cerebellar Ataxia** covering all of the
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

I'll research this disease thoroughly, retrieving sources before writing. Let me load the search tools and begin.

Let me retrieve the key primary sources and run additional searches in parallel.

OMIM and the HAL preprint were blocked by the proxy. Let me get the Guissart abstract from PubMed and the large 2025 Talarico cohort, plus epidemiology/ontology data.

Let me retrieve the Talarico cohort details, the clinical characteristics database, and the Guissart abstract via the E-utilities API.

PMC is accessible. Let me get the Guissart full text from PMC and the newest 2025 variant paper.

Let me try alternate hosts for the Guissart and Talarico full texts, plus ClinGen/Orphanet data.

I have strong primary-source coverage. Let me do a final batch to pin down ontology identifiers (which I must not guess) before writing.

I have enough well-sourced material to write the report. A note on retrieval limits: OMIM, Orphanet, the HAL/repository preprints, and the humandiseasegenes.nl curation were all refused by the environment's fetch proxy, and PubMed/some PMC pages returned bot-checks. I therefore reconstructed the Guissart 2018 content from the NCBI E-utilities abstract and search summaries, and obtained the Talarico 2025 cohort from the Europe PMC REST record; the 2026 Busco case report and several mechanism papers were retrieved in full. Gaps are flagged in each section.

---

# Research Report: Intellectual Developmental Disorder With or Without Epilepsy or Cerebellar Ataxia (IDDECA)

**MONDO:0060745 · OMIM:618060 · Causal gene: RORA (`HGNC:10258`)**

*Interpretation note:* This report concerns the disorder caused by heterozygous variants in **RORA** (RAR-related orphan receptor A, `HGNC:10258`), per the identifiers supplied. "IDDECA" (OMIM #618060) is the correct target; it should not be confused with the many serially numbered "intellectual developmental disorder, autosomal dominant/recessive N" entries. The causal gene is **RORA**, encoding the nuclear receptor RORα (ROR-alpha), located at chromosome 15q22.2.

---

## 1. Disease Information

**Overview.** IDDECA is a rare autosomal dominant neurodevelopmental disorder caused by heterozygous variants in *RORA*. The core clinical picture is a triad of (1) developmental disability/intellectual disability, (2) cerebellar anomalies (ataxia, hypotonia, tremor, cerebellar hypoplasia/atrophy), and (3) epilepsy that frequently includes myoclonic seizure types; autistic features are prominent in a subset. The disorder was first defined as a human Mendelian condition in 2018 ([Guissart et al. 2018, Am J Hum Genet 102:744–759, PMID 29656859, DOI 10.1016/j.ajhg.2018.02.021](https://pubmed.ncbi.nlm.nih.gov/29656859/)), and the largest case series to date describes "a unique triad of developmental disabilities, cerebellar anomalies, and myoclonic seizures" in 40 individuals ([Talarico et al. 2025, Genet Med 27(4):101347, PMID 39707840, DOI 10.1016/j.gim.2024.101347](https://pubmed.ncbi.nlm.nih.gov/39707840/)).

**Key identifiers.**
- OMIM phenotype: **618060** (IDDECA); OMIM gene: **600825** (RORA) ([OMIM listing via search](https://omim.org/entry/618060); OMIM page itself was not directly retrievable in this session).
- MONDO: **MONDO:0060745** (per the task identifiers; the Monarch/MONDO record could not be directly retrieved here).
- Gene: **RORA**, `HGNC:10258`, NCBI Gene ID **6095**, Ensembl **ENSG00000069667**, UniProt **P35398** ([NCBI Gene 6095](https://www.ncbi.nlm.nih.gov/gene/6095); [GenCC HGNC:10258](https://thegencc.org/genes/HGNC:10258); [DrugBank P35398](https://go.drugbank.com/polypeptides/P35398)).
- MedGen concept: **C4748041** ([NIH GTR](https://www.ncbi.nlm.nih.gov/gtr/genes/6095/)).
- Orphanet / ICD-10 / ICD-11 / MeSH: **not retrieved** in this session (Orphanet and the ICD-11 browser were not reachable); not stated here rather than guessed.

**Synonyms / alternative names.** IDDECA; "Intellectual developmental disorder with or without epilepsy or cerebellar ataxia"; "RORA-related neurodevelopmental disorder" / "RORA-neurodevelopmental disorder" ([Talarico 2025](https://pubmed.ncbi.nlm.nih.gov/39707840/)); historically the two-phenotype framing of "syndromic intellectual disability with either autism or cerebellar ataxia" ([Guissart 2018](https://pubmed.ncbi.nlm.nih.gov/29656859/)). Gene-level aliases (NOT disease synonyms): NR1F1, RZRA, ROR1, ROR2, ROR3, RZR-ALPHA ([NIH GTR](https://www.ncbi.nlm.nih.gov/gtr/genes/6095/)).

**Source type.** The knowledge base derives almost entirely from **aggregated, individual-patient case-level reports** compiled into case series (Guissart 2018; Talarico 2025; single case reports), not from population EHR or registry-level resources. There is no disease-level epidemiological registry.

---

## 2. Etiology

**Primary cause.** IDDECA is a **monogenic disorder** caused by heterozygous pathogenic/likely pathogenic variants in *RORA*. Inheritance is autosomal dominant; the large majority of cases are **de novo** (29/33 variants, ~88%, in the Talarico cohort), with a minority inherited (4/33) and one shared ([Talarico 2025, Europe PMC core record, PMID 39707840](https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:39707840)). The GenCC gene–disease validity is curated as **Strong** (G2P) / **Moderate** (Ambry), autosomal dominant ([GenCC HGNC:10258](https://thegencc.org/genes/HGNC:10258)).

**Genetic risk factors.** The causal lesion is the *RORA* variant itself. Two mechanistic classes are recognized, with genotype-driven effect (see §4 and §6):
- Loss-of-function / haploinsufficiency (truncating variants; ligand-binding-domain missense) → ID with autistic features.
- Dominant-toxic / dominant-negative effect (DNA-binding-domain missense) → ID with cerebellar ataxia and cerebellar atrophy ([Guissart 2018](https://pubmed.ncbi.nlm.nih.gov/29656859/); [Talarico 2025](https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:39707840)).

No susceptibility loci or modifier genes are established for the Mendelian disorder. Separately, *RORA* is a **candidate autism gene** implicated through reduced expression and a proposed androgen/estrogen–aromatase feedback loop ([Sarachana et al. 2011, PLoS ONE, PMC3040206](https://pmc.ncbi.nlm.nih.gov/articles/PMC3040206); [Sarachana & Hu 2013, Mol Autism 4:14/4:39](https://molecularautism.biomedcentral.com/track/pdf/10.1186/2040-2392-4-39)) — this is relevant to pathophysiology but is not the Mendelian etiology of IDDECA.

**Environmental risk factors, protective factors, gene–environment interactions.** **Not applicable / not reported.** IDDECA is a monogenic disorder; no environmental, lifestyle, dietary, or infectious risk or protective factors, and no gene–environment interactions, were identified in the retrieved literature.

---

## 3. Phenotypes

Frequencies below are from the Talarico 2025 cohort (40 individuals; denominators vary by feature as assessed) unless noted ([Talarico 2025, Europe PMC core record](https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:39707840)).

| Phenotype | Type | Frequency | HPO suggestion (confirmed IDs only) |
|---|---|---|---|
| Developmental disability (global developmental delay) | Clinical/behavioral | 32/37 (86.5%) | — |
| Intellectual disability (mild→severe) | Clinical | 22/32 (68.8%) | *(HP ID not confirmed in session)* |
| Cerebellar signs incl. ataxia | Clinical sign | 25/34 (73.5%) | *(HP ID not confirmed)* |
| Epilepsy | Clinical | 18/38 (47.4%) | *(HP ID not confirmed)* |
| Myoclonic seizure types (among those w/ epilepsy) | Clinical | 11/18 (61.1%) | — |
| Cerebellar hypoplasia/atrophy (imaging, among those affected) | Imaging | 16/25 (64.0%) | **HP:0001272** (Cerebellar atrophy); **HP:0006855** (Cerebellar vermis atrophy); **HP:0008278** (Cerebellar cortical atrophy) |
| Autistic features / ASD | Behavioral | Prominent subset (esp. LoF variants) ([Guissart 2018](https://pubmed.ncbi.nlm.nih.gov/29656859/)) | — |
| Hypotonia, tremor, poor coordination | Clinical | Common ("most"; per OMIM summary via search) | — |
| Cone/rod dystrophy (rapid visual loss) | Clinical/lab | 1 individual ([Talarico 2025](https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:39707840)) | — |

HPO IDs confirmed in session: **HP:0001272 "Cerebellar atrophy"** ([MGeND annotation](https://mgend.ncgm.go.jp/disease/info/b75fad1cd44252a8817765817387720b)), with subtypes **HP:0006855** (vermis atrophy) and **HP:0008278** (cortical atrophy) from the same search. I did **not** verify IDs for intellectual disability, ataxia, or seizures and therefore do not assert them.

**Epilepsy sub-classification** (n=18 with epilepsy; [Talarico 2025](https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:39707840)): genetic generalized epilepsy 10/18 (55.6%) — of which 5 had epilepsy with eyelid myoclonia and 1 epilepsy with myoclonic absence; developmental and epileptic encephalopathy 5/18 (27.8%); unclassified 3/18 (16.7%).

**Onset / severity / progression.** Developmental features present from infancy/childhood; epilepsy onset is variable. Severity ranges from mild ID with autistic features to severe ID with motor abnormalities. Cerebellar involvement can be early-onset, late-onset, or progressive ([Talarico 2025](https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:39707840)); an adult case documented **progressive** cerebellar deterioration with loss of ambulation ([Busco et al. 2026, Eur J Neurol 33(7):e70699, PMID 42438296, DOI 10.1111/ene.70699](https://pmc.ncbi.nlm.nih.gov/articles/PMC13358359/)). Marked **intrafamilial variable expressivity** was documented for one segregating frameshift variant ([Unsel-Bolat et al. 2026, Clin Genet 109(5):951–956, PMID 41387281, DOI 10.1111/cge.70120](https://pubmed.ncbi.nlm.nih.gov/41387281/)).

**Quality-of-life impact.** No formal QoL instrument (EQ-5D, SF-36, PROMIS) data were retrieved. Functionally, severe cases lose independent ambulation and require mobility aids ([Busco 2026](https://pmc.ncbi.nlm.nih.gov/articles/PMC13358359/)); ID, epilepsy, and ataxia collectively impair daily functioning.

---

## 4. Genetic / Molecular Information

**Causal gene.** *RORA* (`HGNC:10258`; OMIM 600825; NCBI 6095; Ensembl ENSG00000069667), 15q22.2, encoding nuclear receptor RORα (UniProt P35398), a member of the NR1 nuclear-hormone-receptor subfamily (gene symbol NR1F1) ([NCBI Gene 6095](https://www.ncbi.nlm.nih.gov/gene/6095); [DrugBank P35398](https://go.drugbank.com/polypeptides/P35398)). Reference transcript used clinically: **NM_134261.3** ([ClinVar RCV000664410](https://www.ncbi.nlm.nih.gov/clinvar/RCV000664410/); [Busco 2026](https://pmc.ncbi.nlm.nih.gov/articles/PMC13358359/)).

**Pathogenic variants — spectrum.** In the Talarico cohort of 33 variants: **frameshift 18/33 (54.5%), missense 9/33 (27.3%), nonsense/stop 6/33 (18.2%)**; detected by genome/exome sequencing (21), chromosomal microarray (7), and gene panel (4) ([Talarico 2025](https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:39707840)). Guissart's founding series described **16 individuals from 13 families**: three copy-number deletions (two de novo, one dominantly inherited over three generations), one disrupting duplication, and nine de novo point mutations ([Guissart 2018 abstract via E-utilities, PMID 29656859](https://pubmed.ncbi.nlm.nih.gov/29656859/)). Structural/CNV events include whole-gene deletions and a 15q21.2–q22.2 deletion encompassing *RORA* ([Unsel-Bolat 2026](https://pubmed.ncbi.nlm.nih.gov/41387281/)).

**Specific variant examples (retrieved):**
- c.1019del (p.Arg340fs) — frameshift, classified pathogenic in ClinVar ([ClinVar RCV000664410](https://www.ncbi.nlm.nih.gov/clinvar/RCV000664410/)).
- c.551C>G (p.Pro184Arg) — novel hinge-region (domain D) missense, GRCh38 chr15:60511495G>C, classified **VUS** (PM2, PP2, PP4) ([Busco 2026](https://pmc.ncbi.nlm.nih.gov/articles/PMC13358359/)).
- c.499C>T (p.Gln167*) — de novo nonsense; c.683_686del (p.Glu228Valfs*78) — segregating frameshift ([Unsel-Bolat 2026](https://pubmed.ncbi.nlm.nih.gov/41387281/)).

**Variant classification.** Per ACMG/AMP, reported disease variants span pathogenic/likely pathogenic (truncating, recurrent DBD missense) to VUS (novel missense outside canonical domains) ([Busco 2026](https://pmc.ncbi.nlm.nih.gov/articles/PMC13358359/); [ClinVar by condition](https://clinvarminer.genetics.utah.edu/variants-by-condition/Intellectual%20developmental%20disorder%20with%20or%20without%20epilepsy%20or%20cerebellar%20ataxia)).

**Allele frequency / population constraint.** *RORA* shows strong depletion of truncating variation (gnomAD LoF Z ≈ 4.30; observed/expected ≈ 0.22) and moderate missense constraint (missense Z ≈ 2.58; o/e ≈ 0.59); pLI ≈ 0.40 (below the 0.9 LoF-intolerance cutoff, discordant with the high LoF Z) ([GeneBe gnomAD summary](https://genebe.net/gene/hg38/RORA)). The Busco report cites a missense Z of 3.41 ([Busco 2026](https://pmc.ncbi.nlm.nih.gov/articles/PMC13358359/)). Disease variants are absent/ultra-rare in population databases (PM2 applied).

**Somatic vs germline.** Germline (constitutional); predominantly de novo. No somatic/cancer role is relevant to IDDECA.

**Functional consequences — two mechanisms (genotype-specific).** This is the defining molecular feature ([Guissart 2018](https://pubmed.ncbi.nlm.nih.gov/29656859/); [Busco 2026](https://pmc.ncbi.nlm.nih.gov/articles/PMC13358359/)):
- **Ligand-binding-domain (LBD) missense + truncating variants → loss of function / haploinsufficiency** → milder ID with autistic features.
- **DNA-binding-domain (DBD) missense → dominant-toxic (dominant-negative) effect** → ID with cerebellar ataxia and atrophy. Talarico confirmed DBD missense correlates with a **more severe cerebellar phenotype** ([Talarico 2025](https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:39707840)).

**Modifier genes.** None established. Intrafamilial variable expressivity suggests unidentified modifiers or stochastic factors ([Unsel-Bolat 2026](https://pubmed.ncbi.nlm.nih.gov/41387281/)).

**Epigenetic information.** No IDDECA-specific DNA-methylation episignature was retrieved. (RORα itself can interact with HDAC-related pathways — relevant to valproate response, §12.)

**Chromosomal abnormalities.** Contiguous 15q21–q22 deletions encompassing *RORA* cause the disorder via haploinsufficiency ([Guissart 2018](https://pubmed.ncbi.nlm.nih.gov/29656859/); [Unsel-Bolat 2026](https://pubmed.ncbi.nlm.nih.gov/41387281/)).

---

## 5. Environmental Information

**Not applicable.** No environmental, lifestyle, or infectious contributors were identified. IDDECA is a monogenic, predominantly de novo disorder.

---

## 6. Mechanism / Pathophysiology

### Ordered causal chain (initiating lesion → clinical manifestation)

1. A heterozygous *RORA* variant arises (de novo in ~88% of cases) → altered RORα nuclear receptor dosage or function ([Talarico 2025](https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:39707840)).
2. **Branch A — truncating or LBD missense variant** → *reduced RORα activity (haploinsufficiency / loss of function)* ([Guissart 2018](https://pubmed.ncbi.nlm.nih.gov/29656859/)).
   **Branch B — DBD missense variant** → *the mutant receptor still occupies/interferes but mis-functions, producing a dominant-toxic/dominant-negative effect* on RORα-dependent transcription ([Guissart 2018](https://pubmed.ncbi.nlm.nih.gov/29656859/); [Busco 2026](https://pmc.ncbi.nlm.nih.gov/articles/PMC13358359/)).
3. Impaired RORα transcriptional output at ROR response elements (RORE; core 5′-AGGTCA-3′ with 5′ A/T-rich extension) → **reduced expression of RORα target genes** required for cerebellar development, demonstrated in mouse as *Shh, Gli1, Ptch, Itpr1, Pcp2, Pcp4, Slc1a6* ([Gold et al. 2003, Neuron, PMID 14687547](https://pubmed.ncbi.nlm.nih.gov/14687547/); [Atlas Genetics](https://atlasgeneticsoncology.org/gene/42142/)).
4. Loss of RORα → **cell-intrinsic Purkinje cell differentiation failure, dendritic underdevelopment, and degeneration** (the *staggerer* phenotype) → secondary loss of granule and inferior-olivary inputs → cerebellar hypoplasia/atrophy ([Chen et al./staggerer review, Springer](https://link.springer.com/article/10.1080/14734220600750184); [Takeo et al. 2015, J Neurosci 35:12518, dendrite development](https://www.jneurosci.org/content/35/36/12518)).
5. Reduced Purkinje-to-granule-precursor Sonic hedgehog signaling → decreased granule-cell proliferation; recombinant Shh rescues this in RORα-deficient cerebellum (*demonstrated in mouse*) ([Gold et al. 2003, Neuron](https://www.cell.com/neuron/fulltext/S0896-6273(03)00769-4)).
6. Disrupted cerebellar cytoarchitecture → **ataxia, hypotonia, tremor, dysmetria** clinically; and loss of cerebellar inhibitory output is *hypothesized* to raise cortico-cerebellar excitability, contributing to cortical myoclonus (*inferred, not demonstrated*) ([Busco 2026](https://pmc.ncbi.nlm.nih.gov/articles/PMC13358359/)).
7. Broader RORα roles in forebrain/neuronal transcription (and the proposed RORα–aromatase–sex-hormone loop) → **intellectual disability, autistic features, epilepsy** (*mechanism for the cognitive/autism components is less directly demonstrated*) ([Sarachana 2011, PMC3040206](https://pmc.ncbi.nlm.nih.gov/articles/PMC3040206)).
8. Cross-species validation: morpholino knockdown of zebrafish ortholog *roraa* shrinks the developing cerebellum, and wild-type human *RORA* mRNA rescues it, establishing RORα's conserved requirement for cerebellar size ([Guissart 2018](https://pubmed.ncbi.nlm.nih.gov/29656859/)).

### Checklist detail
- **Molecular pathways:** RORα nuclear-receptor transcription at RORE elements; **Sonic hedgehog (Shh–Gli–Ptch) pathway** (upstream driver of granule proliferation); calcium-signaling genes (e.g., *Itpr1*) ([Gold 2003](https://pubmed.ncbi.nlm.nih.gov/14687547/)). RORα also regulates cerebral cholesterol/oxysterol metabolism via **CYP39A1** (24S-hydroxycholesterol) ([Ogawa et al. 2020, PMC7246805](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC7246805/)).
- **Cellular processes:** Purkinje cell differentiation, dendritogenesis, survival; secondary neuronal apoptosis of granule/olivary neurons ([staggerer review](https://link.springer.com/article/10.1080/14734220600750184)).
- **Protein dysfunction:** DBD missense → dominant-toxic/dominant-negative receptor; LBD/truncating → loss of function. RORα ligand pocket binds cholesterol/oxysterol derivatives (ligand-dependent coactivator recruitment) ([Busco 2026](https://pmc.ncbi.nlm.nih.gov/articles/PMC13358359/); [DrugBank P35398](https://go.drugbank.com/polypeptides/P35398)).
- **Metabolic changes:** Altered cerebral cholesterol/24S-hydroxycholesterol handling (CYP39A1) ([Ogawa 2020, PMC7246805](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC7246805/)).
- **Immune/inflammation, tissue-damage (fibrosis/ischemia):** Not primary to IDDECA.
- **Molecular profiling (transcriptomics):** Cerebellar gene-chip profiling in staggerer defined the RORα target set ([Gold 2003](https://pubmed.ncbi.nlm.nih.gov/14687547/)). No human IDDECA proteomic/metabolomic/single-cell/spatial datasets were retrieved.

**Ontology suggestions (concept-level; exact GO/CL/UBERON/CHEBI IDs were not verified in session, so not asserted):** biological processes — cerebellar Purkinje cell differentiation, nuclear receptor activity, cholesterol homeostasis (mouse *Rora* GO annotations: "nuclear receptor activity," "cerebellar Purkinje cell differentiation," "cholesterol homeostasis" — [NCBI mouse Rora Gene 19883](https://www.ncbi.nlm.nih.gov/gene/19883)); cell type — Purkinje cell; anatomy — cerebellum / cerebellar vermis; chemical — cholesterol, oxysterol, valproic acid.

---

## 7. Anatomical Structures Affected

- **Primary organ / system:** Central nervous system — the **cerebellum** (especially the **vermis**) is the principal structural target; cerebellar hypoplasia and atrophy are hallmark findings ([Talarico 2025](https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:39707840); [Busco 2026 — "marked vermian atrophy"](https://pmc.ncbi.nlm.nih.gov/articles/PMC13358359/)). Broader cerebral/cortical involvement is implicated by ID, autism, and epilepsy, with enlarged pericerebellar and periencephalic subarachnoid spaces (cortical volume loss) on MRI in an adult case ([Busco 2026](https://pmc.ncbi.nlm.nih.gov/articles/PMC13358359/)).
- **Tissue/cell level:** Cerebellar cortex neurons — **Purkinje cells** (primary, cell-intrinsic target), with secondary granule-cell and inferior-olivary neuron loss ([staggerer review](https://link.springer.com/article/10.1080/14734220600750184); [Gold 2003](https://www.cell.com/neuron/fulltext/S0896-6273(03)00769-4)).
- **Subcellular level:** **Nucleus** (RORα acts as a nuclear/transcription factor); ligand binding involves cholesterol-derivative handling. Dendritic arbor of Purkinje neurons is a key affected compartment ([Takeo 2015, J Neurosci](https://www.jneurosci.org/content/35/36/12518)).
- **Localization / lateralization:** Bilateral, midline-predominant (vermian) cerebellar involvement ([Busco 2026](https://pmc.ncbi.nlm.nih.gov/articles/PMC13358359/)).

**Ontology suggestions (concept-level, IDs not verified in session):** UBERON cerebellum / cerebellar vermis; CL cerebellar Purkinje cell / granule cell; GO-CC nucleus.

---

## 8. Temporal Development

- **Onset:** Congenital/early-childhood neurodevelopmental features (developmental delay, hypotonia). Epilepsy onset variable (childhood through adolescence; febrile seizures from 9 months and generalized seizures from age 15 in one case) ([Busco 2026](https://pmc.ncbi.nlm.nih.gov/articles/PMC13358359/)).
- **Progression:** Cerebellar involvement is categorized as early-onset, late-onset, or **progressive**, with serial imaging suggesting possible progression of cerebellar atrophy ([Talarico 2025](https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:39707840)). An adult case showed **subacute, severe motor deterioration** with loss of independent ambulation in the 7th decade ([Busco 2026](https://pmc.ncbi.nlm.nih.gov/articles/PMC13358359/)).
- **Course / duration:** Chronic, lifelong. ID is static-to-slowly-progressive; cerebellar signs may worsen over time.
- **Remission:** No spontaneous remission. Treatment-responsive worsening of ataxia/tremor was observed on valproate withdrawal/reintroduction (see §12) ([Busco 2026](https://pmc.ncbi.nlm.nih.gov/articles/PMC13358359/)).
- **Critical periods:** Cerebellar development (fetal/early postnatal Purkinje-cell differentiation) is the key vulnerability window mechanistically ([Gold 2003](https://pubmed.ncbi.nlm.nih.gov/14687547/)).

---

## 9. Inheritance and Population

- **Epidemiology:** Rare; no formal prevalence/incidence figure exists. A clinical-genetics resource estimated only ~20 *RORA* alterations identified worldwide as of the Guissart report (pre-2025) ([Phenomegene professionals page, via search](https://phenomegene.org/rora/professionals/)); the field has since expanded to ~40+ individuals ([Talarico 2025](https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:39707840)). Orphanet point-prevalence not retrieved.
- **Inheritance pattern:** **Autosomal dominant** ([GenCC HGNC:10258](https://thegencc.org/genes/HGNC:10258)). Predominantly **de novo** (29/33 variants); rare inherited transmission including a three-generation family ([Guissart 2018](https://pubmed.ncbi.nlm.nih.gov/29656859/); [Talarico 2025](https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:39707840)).
- **Penetrance / expressivity:** Variable; a single segregating frameshift produced markedly different phenotypes within one family — the first documented **variable expressivity** in RORA disorders ([Unsel-Bolat 2026](https://pubmed.ncbi.nlm.nih.gov/41387281/)).
- **Genetic anticipation:** Not applicable (not a repeat-expansion disorder).
- **Germline mosaicism / founder effects / consanguinity / carrier frequency:** Not reported; de novo dominant mechanism makes carrier screening inapplicable.
- **Population demographics:** No ethnic predilection established; reported cohorts are international. **Sex ratio:** not formally reported for IDDECA (note: *RORA*'s broader autism association carries a hypothesized male-bias mechanism via androgen suppression of RORα — [Sarachana 2011](https://pmc.ncbi.nlm.nih.gov/articles/PMC3040206)). Age distribution spans infancy to adulthood.

---

## 10. Diagnostics

- **Genetic testing (definitive):** Diagnosis rests on molecular identification of a heterozygous *RORA* variant. In the Talarico cohort, diagnoses were made by **genome/exome sequencing (21), chromosomal microarray (7 — for CNVs/deletions), and multigene NDD/epilepsy panels (4)** ([Talarico 2025](https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:39707840)). WES/WGS is high-yield; **CMA** is needed to detect 15q21–q22 deletions/duplications; gene panels including *RORA* are an option ([Unsel-Bolat 2026](https://pubmed.ncbi.nlm.nih.gov/41387281/)). A movement-disorder panel may be negative, with the diagnosis made on an NDD-targeted exome ([Busco 2026](https://pmc.ncbi.nlm.nih.gov/articles/PMC13358359/)). Sanger confirmation and parental/segregation testing are standard.
- **Neuroimaging:** Brain **MRI** is central — cerebellar hypoplasia and/or atrophy, superior-vermis-predominant atrophy, enlarged subarachnoid spaces ([Talarico 2025](https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:39707840); [Busco 2026](https://pmc.ncbi.nlm.nih.gov/articles/PMC13358359/)).
- **Electrophysiology (EEG):** Used to characterize epilepsy; may show generalized/myoclonic patterns, or diffuse slowing without epileptiform activity in later stages ([Busco 2026](https://pmc.ncbi.nlm.nih.gov/articles/PMC13358359/)).
- **Clinical criteria / differential diagnosis:** No formal diagnostic criteria; diagnosis is molecular + phenotypic triad. Differential includes other genetic cerebellar hypoplasia/ataxia syndromes, myoclonic epilepsies, and syndromic ID/ASD; distinguished by *RORA* genotype. A movement-disorder/ataxia gene panel is typically run first ([Busco 2026](https://pmc.ncbi.nlm.nih.gov/articles/PMC13358359/)).
- **Biomarkers / lab tests / omics diagnostics / liquid biopsy:** None established beyond DNA testing; CSF, nerve conduction, and ophthalmoscopy were normal in the adult case (used to exclude alternatives) ([Busco 2026](https://pmc.ncbi.nlm.nih.gov/articles/PMC13358359/)).
- **Screening:** Not amenable to population/newborn/carrier screening (de novo dominant). Cascade testing applies in rare inherited families.

---

## 11. Outcome / Prognosis

- **Survival / mortality:** No excess early mortality reported; not a lethal disorder per retrieved data (adult survival to ≥61 years documented) ([Busco 2026](https://pmc.ncbi.nlm.nih.gov/articles/PMC13358359/)). No life-expectancy or mortality statistics retrieved.
- **Morbidity / disability:** Chronic disability from ID, epilepsy, and progressive ataxia; severe cases lose independent ambulation and require walkers ([Busco 2026](https://pmc.ncbi.nlm.nih.gov/articles/PMC13358359/)). Formal QoL/disability (ICF, EQ-5D) data not available.
- **Disease course / complications:** Progressive cerebellar degeneration in a subset, seizures, cone/rod dystrophy in one case ([Talarico 2025](https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:39707840)). Recovery potential is limited, though symptomatic motor improvement with valproate was striking in one case.
- **Prognostic factors:** **Genotype is prognostic** — DBD missense variants predict a more severe cerebellar phenotype; LoF/LBD variants predict milder, autism-weighted presentations ([Talarico 2025](https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:39707840); [Guissart 2018](https://pubmed.ncbi.nlm.nih.gov/29656859/)). No molecular prognostic biomarkers beyond genotype.

---

## 12. Treatment

There is **no disease-modifying or gene-targeted therapy**; management is symptomatic and supportive. No treatment guidelines exist ([Busco 2026](https://pmc.ncbi.nlm.nih.gov/articles/PMC13358359/)).

- **Pharmacotherapy (antiseizure / symptomatic):**
  - **Valproate / valproic acid** — controls generalized tonic-clonic seizures and, in one adult case, produced **marked improvement of tremor and gait with return to independent walking**; withdrawal caused severe worsening, reintroduction reversed it. Proposed action via GABAergic enhancement and HDAC inhibition addressing a cortical-myoclonic component ([Busco 2026](https://pmc.ncbi.nlm.nih.gov/articles/PMC13358359/)). *(NCIT concept: valproic acid; CHEBI: valproic acid — exact IDs not verified in session.)*
  - **Primidone** — earlier seizure control ([Busco 2026](https://pmc.ncbi.nlm.nih.gov/articles/PMC13358359/)).
  - Authors suggest **levetiracetam or clonazepam** as options for cortical hyperexcitability/myoclonus ([Busco 2026](https://pmc.ncbi.nlm.nih.gov/articles/PMC13358359/)).
  - Ineffective/poorly tolerated in one case: **biperiden** (inefficacy), **levodopa/benserazide** (worsened gait) ([Busco 2026](https://pmc.ncbi.nlm.nih.gov/articles/PMC13358359/)).
- **Advanced therapeutics (gene/cell/RNA/targeted/immuno):** None reported; no clinical trials retrieved.
- **Surgical/interventional:** None specific.
- **Supportive & rehabilitative:** Standard NDD care — physical, occupational, and speech therapy; mobility aids; seizure management; developmental and educational support (general supportive-care inference; no IDDECA-specific rehab trials retrieved).
- **Pharmacogenomics / personalized medicine:** Genotype may inform severity expectations; no genotype-guided drug protocol established.
- **Treatment outcomes / adverse events:** Response data limited to single/anecdotal cases; valproate response notable but not generalizable ([Busco 2026](https://pmc.ncbi.nlm.nih.gov/articles/PMC13358359/)).

**NCIT suggestions (concept-level, IDs not verified in session):** valproic acid, levetiracetam, clonazepam, primidone, physical therapy, occupational therapy, speech therapy.

---

## 13. Prevention

- **Primary prevention:** None possible for de novo dominant variants.
- **Secondary prevention:** Early molecular diagnosis enables early intervention (developmental therapies, seizure control) and imaging surveillance for progressive cerebellar atrophy ([Talarico 2025](https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:39707840)).
- **Tertiary prevention:** Antiseizure therapy, rehabilitation, and mobility support to limit disability ([Busco 2026](https://pmc.ncbi.nlm.nih.gov/articles/PMC13358359/)).
- **Genetic counseling:** Appropriate given autosomal dominant inheritance; de novo cases carry low recurrence risk (with caveat of gonadal mosaicism), while inherited/segregating variants carry up to 50% transmission risk with **variable expressivity** that complicates prediction ([Unsel-Bolat 2026](https://pubmed.ncbi.nlm.nih.gov/41387281/)). Prenatal/preimplantation testing is feasible for known familial variants.
- **Immunization / public-health / environmental / behavioral prevention:** Not applicable.

---

## 14. Other Species / Natural Disease

- **Orthologs / taxonomy:** Mouse *Rora* — **MGI:104661**, NCBI Gene **19883**, chromosome 9 ([MGI:104661](https://www.informatics.jax.org/marker/MGI:104661); [NCBI Gene 19883](https://www.ncbi.nlm.nih.gov/gene/19883)). Zebrafish orthologs *roraa* (ZFIN **ZDB-GENE-060306-2**, NCBI 564951) and *rorab* (ZFIN ZDB-GENE-040426-855, NCBI 554722) ([ZFIN roraa](https://zfin.org/ZDB-GENE-060306-2); [MGI homology](https://www.informatics.jax.org/homology/cluster/key/52003267)). *(NCBITaxon IDs for Mus musculus / Danio rerio not individually verified in session.)*
- **Natural disease (comparative):** The **staggerer (sg) mouse** is a naturally occurring spontaneous mutant with a homozygous intragenic *Rora* deletion, exhibiting ataxic gait from Purkinje cell neurodegeneration — the classic animal correlate ([staggerer review, Springer](https://link.springer.com/article/10.1080/14734220600750184); [isoform study, PMID 9226375](https://pubmed.ncbi.nlm.nih.gov/9226375/)). Veterinary/companion-animal natural disease (OMIA) was not retrieved.
- **Evolutionary conservation:** RORα's role in cerebellar development is conserved from zebrafish to human, demonstrated by *roraa* knockdown/human-mRNA rescue ([Guissart 2018](https://pubmed.ncbi.nlm.nih.gov/29656859/)).
- **Transmission / zoonosis:** Not applicable.

---

## 15. Model Organisms

- **Mouse — *staggerer* (natural/spontaneous *Rora* loss of function):** homozygotes show ataxia, Purkinje cell degeneration, and secondary granule/olivary neuron loss; recapitulates the cerebellar/ataxic component of IDDECA well ([staggerer review](https://link.springer.com/article/10.1080/14734220600750184); [chapter](https://link.springer.com/chapter/10.1007/978-3-031-15070-8_67)). Used to define RORα target genes (*Shh, Gli1, Ptch, Itpr1, Pcp2, Pcp4, Slc1a6*) and Purkinje dendrite programs ([Gold 2003](https://pubmed.ncbi.nlm.nih.gov/14687547/); [Takeo 2015](https://www.jneurosci.org/content/35/36/12518)).
- **Zebrafish:** morpholino knockdown of *roraa* reduces developing cerebellar size; rescued by wild-type human *RORA* mRNA — used for in-vivo variant functional testing ([Guissart 2018](https://pubmed.ncbi.nlm.nih.gov/29656859/)).
- **In vitro:** transactivation/reporter assays distinguished LBD loss-of-function from DBD dominant-toxic variant effects ([Guissart 2018](https://pubmed.ncbi.nlm.nih.gov/29656859/)).
- **Model characteristics / limitations:** The mouse strongly models cerebellar/motor features but not the human cognitive/autistic and epileptic phenotypes directly; zebrafish captures the developmental cerebellar-size phenotype but is a transient knockdown model. Homozygous mouse vs heterozygous human dosage differs, limiting genotype-phenotype mapping.
- **Resources:** MGI ([MGI:104661](https://www.informatics.jax.org/marker/MGI:104661)); ZFIN ([roraa](https://zfin.org/ZDB-GENE-060306-2)); Alliance of Genome Resources orthology.

---

## Summary of evidence gaps (not retrievable this session)
OMIM #618060 full text, Orphanet entry/prevalence, ICD-10/ICD-11 and MeSH codes, the HPO disease-annotation set and verified HP/GO/CL/UBERON/CHEBI/NCIT/NCBITaxon IDs beyond those explicitly cited (HP:0001272/0006855/0008278; HGNC:10258; MGI:104661), and the full texts of Guissart 2018 and Talarico 2025 (reconstructed from the NCBI abstract and Europe PMC core record respectively) were blocked by the fetch proxy or paywalled. Figures attributed to those two papers should be verified against the primary PDFs before final curation.

### Key primary sources
- Guissart C, et al. *Dual Molecular Effects of Dominant RORA Mutations Cause Two Variants of Syndromic Intellectual Disability with Either Autism or Cerebellar Ataxia.* Am J Hum Genet. 2018;102(5):744–759. PMID 29656859; DOI 10.1016/j.ajhg.2018.02.021.
- Talarico M, et al. *RORA-neurodevelopmental disorder: A unique triad of developmental disabilities, cerebellar anomalies, and myoclonic seizures.* Genet Med. 2025;27(4):101347. PMID 39707840; DOI 10.1016/j.gim.2024.101347.
- Busco V, et al. *A Novel RORA Hinge-Region Variant in Adult IDDECA With Cerebellar Atrophy and Marked Response to Valproate.* Eur J Neurol. 2026;33(7):e70699. PMID 42438296; DOI 10.1111/ene.70699.
- Unsel-Bolat G, et al. *Novel RORA Variants Reveal Genotype-Phenotype Diversity and Variable Expressivity in Neurodevelopmental Disorders.* Clin Genet. 2026;109(5):951–956. PMID 41387281; DOI 10.1111/cge.70120.
- Gold DA, et al. *RORα coordinates reciprocal signaling in cerebellar development through sonic hedgehog and calcium-dependent pathways.* Neuron. 2003. PMID 14687547.
- Sarachana T, et al. *RORA candidate autism gene / aromatase regulation.* PLoS ONE 2011 (PMC3040206); Mol Autism 2013.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 14 |
| Resolved | 12 |
| Unresolved (possible confabulation) | 2 |
| Unverifiable | 0 |
| Quoted claims checked | 2 |
| Quoted claims found in source | 1 |
| Quoted claims **not** found in source | 1 |
| References weighed for topical relevance | 12 |
| On topic | 7 |
| Off topic | 0 |

### Unresolved references

These identifiers did not resolve to a record and may be fabricated. A lookup that failed for transport reasons is indistinguishable from one that failed because the record does not exist, so spot-check before acting on them:

- `DOI:10.1016/j.ajhg.2018.02.021` (2 mentions) - Identifier did not resolve to a record
- `PMC:PMC7246805` (5 mentions) - Identifier did not resolve to a record

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:29656859` *(abstract only)*: "syndromic intellectual disability with either autism or cerebellar ataxia"
  - closest text in source: "Through a multi-centric collaboration, we identified three copy-number variant deletions (two de novo and one dominantly inherited in three generations), one de novo disrupting duplication, and nine de novo point mutations (three truncating, one canonical splice site, and five missense mutations) involving RORA in 16 individuals from 13 families with variable neurodevelopmental delay and intellectual disability (ID)-associated autistic features, cerebellar ataxia, and epilepsy"

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 8 |
| Resolved | 4 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 3 |

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `OMIM:618060` (1 mention)
- `EXT_ID:39707840` (19 mentions)
- `MGI:104661` (7 mentions)

4 of 8 terms resolved to a current term; the rest could not be looked up either way.