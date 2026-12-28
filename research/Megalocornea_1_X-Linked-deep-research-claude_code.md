---
provider: claude_code
model: claude-haiku-5-5, claude-opus-4-8
cached: false
start_time: '2026-12-23T19:49:13.765349'
end_time: '2026-12-23T19:55:12.045266'
duration_seconds: 358.28
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Megalocornea 1, X-Linked
  mondo_id: MONDO:0010649
  category: Mendelian
  causal_genes: CHRDL1
  omim_id: OMIM:309300
  synonyms: megalocornea 1, X-linked, X-linked recessive; congenital anterior megalophthalmia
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
  web_search_requests: 21
  num_turns: 31
  total_cost_usd: 1.786033485
  session_id: 43f7b66c-f9ff-4967-869a-4be4bfe0ab97
  stop_reason: end_turn
  permission_denials: 3
  denied_tools:
  - Bash
  - Read
  tool_calls: 40
  retrieval_calls: 37
  assistant_text_blocks: 2
citation_count: 24
reference_validation:
  total_references: 10
  verified: 10
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 1
  quotes_valid: 1
  relevance_assessed: 10
  on_topic: 5
  validator_version: 0.8.0
term_validation:
  total_terms: 17
  verified: 8
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 2
  labels_matching: 2
  not_configured: 8
  not_configured_terms:
  - OMIM:309300
  - OMIM:249300
  - OMIM:249310
  - ORPHA:91489
  - DOID:0060305
  - MGI:1933172
  - OMIM:300350
  - Orphanet:91489
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Megalocornea 1, X-Linked
- **MONDO ID:** MONDO:0010649 (if available)
- **Causal gene(s):** CHRDL1
- **OMIM:** OMIM:309300
- **Synonyms:** megalocornea 1, X-linked, X-linked recessive; congenital anterior megalophthalmia
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Megalocornea 1, X-Linked** covering all of the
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

The proxy refuses direct fetches to these medical hosts and Bash needs approval I can't get non-interactively. WebSearch is working well, so I'll gather the remaining facts through targeted searches.

# Research Report: Megalocornea 1, X-Linked (MGC1)

**MONDO:0010649** (isolated congenital megalocornea) · **OMIM:309300** · **Causal gene: CHRDL1 (HGNC:29861)**

> **Scope/interpretation note:** This report covers the X-linked, non-syndromic form of megalocornea caused by loss-of-function variants in **CHRDL1** — the entity labeled "Megalocornea 1, X-linked / MGC1" in OMIM:309300 and mapped in MONDO as MONDO:0010649 "isolated congenital megalocornea." It is distinct from (a) autosomal recessive megalocornea (OMIM:249300), (b) the syndromic megalocornea–mental retardation (Neuhäuser) syndrome (OMIM:249310), and (c) megalocornea occurring secondarily in buphthalmos/congenital glaucoma. Where sources discuss "megalocornea" generically (educational pages, surgical case series), I note that those data apply to the broader clinical phenotype rather than being molecularly confirmed CHRDL1 cases.
>
> **A note on sourcing:** During this session the agent proxy refused direct fetches to PMC, PLOS, UCL Discovery, EyeWiki and AAO, and Bash/curl were not permitted, so I could not retrieve full-text PDFs or the live OMIM/Orphanet/HPO pages. All factual content below comes from web-search retrieval of those sources' indexed text (including abstract-level excerpts and database cross-references). I have flagged every place where a claim rests only on a secondary summary or where a primary field (e.g., the OMIM clinical synopsis table, exact variant lists) could not be directly confirmed. PMIDs/DOIs given were confirmed by search except where noted.

---

## 1. Disease Information

**Overview.** X-linked megalocornea (MGC1) is a rare, congenital, bilateral, non-progressive developmental defect of the **anterior segment of the eye** characterized by symmetric enlargement of the corneal diameter (generally ≥12.5–13 mm) in the presence of **normal intraocular pressure (IOP)**, together with a **deep anterior chamber** and a **thin central cornea**, and without the corneal edema or Descemet-membrane breaks that accompany congenital glaucoma. The causal gene is **CHRDL1** (chordin-like 1) on Xq23, encoding the secreted BMP antagonist **ventroptin** ([Webb et al. 2012, Am J Hum Genet 90(2):247-259, PMID 22284829, DOI 10.1016/j.ajhg.2011.12.019](https://pmc.ncbi.nlm.nih.gov/articles/PMC3276677/); [KEGG H02104](https://www.kegg.jp/entry/H02104); [EyeWiki: Megalocornea](https://eyewiki.aao.org/Megalocornea)).

**Key identifiers:**
- OMIM: **309300** (MEGALOCORNEA; MGC1); causal gene CHRDL1 = OMIM **300350** ([OMIM 309300](https://www.omim.org/entry/309300))
- Mondo: **MONDO:0010649** (isolated congenital megalocornea)
- Orphanet: **ORPHA:91489** (isolated congenital megalocornea / congenital anterior megalophthalmia) ([Orphanet mirror data](https://rarediseases.info.nih.gov/assets/singles/12648.json))
- Disease Ontology: **DOID:0060305**
- SNOMED CT: **734026006**; GARD: 0012648 (cross-references listed via [conceptlibrary MONDO:0010649](https://conceptlibrary.saildatabank.com/api/v1/ontology/node/MONDO:0010649/))
- MedGen: C0423320 ([MedGen](https://www.ncbi.nlm.nih.gov/medgen/C0423320)); LOVD disease #04410 ([LOVD](https://databases.lovd.nl/shared/diseases/04410))
- MeSH: no dedicated MGC1 descriptor retrieved (cornea = MeSH D003315 via UBERON mapping)
- ICD-10/ICD-11: a specific code for megalocornea was not confirmed in retrieved sources (commonly coded under congenital corneal malformations, e.g., Q13.4; not verified here).

**Synonyms / alternative names:** megalocornea 1, X-linked; X-linked recessive megalocornea; MGC1; isolated/simple congenital megalocornea; **anterior megalophthalmos / congenital anterior megalophthalmia** (used when the whole anterior segment is enlarged) ([Frontiers in Medicine 2022 anterior megalophthalmos cohort](https://www.frontiersin.org/articles/10.3389/fmed.2022.732452/full); EyeWiki).

**Data source type:** The knowledge base for this disease is **aggregated disease-level** (OMIM, Orphanet, HPO, gene databases) built on **small case series and multi-family genetic studies** (Webb 2012: 7 families; Davidson 2014: 10 families; Dudakova/Hardcastle 2022: 10 families), rather than EHR/population cohorts. No large individual-patient registry was identified.

---

## 2. Etiology

**Primary cause — genetic.** MGC1 is a monogenic Mendelian disorder caused by **loss-of-function alterations in CHRDL1**. Webb et al. identified "copy-number variation, frameshift, missense, splice-site and nonsense mutations in the Chordin-like 1 gene (CHRDL1) on Xq23" across seven unrelated MGC1 families ([Webb 2012, PMID 22284829](https://pmc.ncbi.nlm.nih.gov/articles/PMC3276677/)). There is **no infectious, toxic, or environmental cause**; megalocornea is a developmental malformation.

**Genetic risk factors.** The disease *is* the genetic lesion — hemizygous (male) CHRDL1 loss-of-function is causal, not merely a susceptibility factor. No separate susceptibility loci or established modifier genes have been reported. A common-variant signal in CHRDL1 has been associated with **central corneal thickness (CCT)** as a quantitative trait: Davidson et al. reported rs149956316 in intron 6 as "the most significantly associated SNP (p = 6.81×10⁻⁶) on the X-chromosome" for CCT ([Davidson 2014, PLoS One 9(8):e104163, DOI 10.1371/journal.pone.0104163](https://pmc.ncbi.nlm.nih.gov/articles/PMC4122416/)). (Whether CHRDL1 replicates in the large multiethnic CCT GWAS of 44,039 individuals could not be confirmed from retrieved text.)

**Environmental / lifestyle risk factors.** None established. The principal "risk factor" is **male sex** (hemizygosity for an X-linked recessive allele) and a **positive family history** consistent with X-linked transmission.

**Protective factors.** None identified; no protective alleles or dietary/lifestyle factors are described for a congenital structural malformation.

**Gene–environment interactions.** None reported — not applicable to this developmental Mendelian disorder.

---

## 3. Phenotypes

Phenotypes below are drawn from the molecular case series (Webb 2012; Davidson 2014; Dudakova/Hardcastle 2022; Pfirrmann 2015) and from clinical reference pages describing the megalocornea/anterior-megalophthalmos phenotype. Frequencies in CHRDL1-confirmed males are near-complete for the corneal signs (penetrant) but less well quantified for downstream complications.

| Phenotype | Type | Characteristics | Suggested HPO term |
|---|---|---|---|
| **Enlarged corneal diameter** (≥12.5–13 mm, bilateral, symmetric) | Clinical sign / physical | **Congenital onset**; non-progressive; essentially fully penetrant in affected males | **HP:0000485 (megalocornea)** (verified via MONDO/HPO cross-reference) |
| **Reduced/thin central corneal thickness (CCT)** | Clinical sign / lab (pachymetry) | Congenital; described as "a common feature of **all** MGC1 patients with a CHRDL1 mutation" ([Davidson 2014](https://pmc.ncbi.nlm.nih.gov/articles/PMC4122416/)) | "decreased corneal thickness" (HPO term ID not verified) |
| **Deep anterior chamber / enlarged ciliary ring** | Clinical sign | Congenital, stable | "abnormality of the anterior chamber" (exact ID not verified) |
| **Normal IOP (absence of glaucoma at diagnosis)** | Clinical sign (distinguishing feature) | In 8 reported CHRDL1 families, affected males had no raised IOP, glaucoma, or significant visual loss (per search summary of MGC1 literature) | n/a |
| **Astigmatism / myopia, photophobia** | Symptom/refractive | Variable; myopia linked to lens/axial geometry | "astigmatism," "myopia" (IDs not verified) |
| **Iris changes** (stromal atrophy/hypoplasia, transillumination defects, increased pigmentation, iridodonesis, dilator weakness/miosis) | Clinical sign | Variable; from a posteriorly displaced, stretched iris–lens diaphragm (EyeWiki; Frontiers 2022) | "iris hypoplasia," "iris transillumination defect" (IDs not verified) |
| **Mosaic (shagreen) corneal degeneration; arcus juvenilis** | Clinical sign | Later-onset (adult) features (OMIM-derived text via PMC/KEGG) | corneal arcus (ID not verified) |
| **Presenile/premature cataract** | Clinical sign | Adult-onset, typically ~30–50 yr; in an anterior-megalophthalmos cohort 11/30 eyes (36.7%) had premature cataract ([Frontiers 2022](https://www.frontiersin.org/articles/10.3389/fmed.2022.732452/full)) | **HP:0000518 (cataract)** (verified); subtypes HP:0000519 (congenital cataract), HP:0000523 (subcapsular cataract) (verified) |
| **Ectopia lentis / lens subluxation, phacodonesis, zonular weakness** | Clinical sign | Adult; 22/30 eyes (73.3%) with zonular weakness/subluxation in the AM cohort ([Frontiers 2022](https://www.frontiersin.org/articles/10.3389/fmed.2022.732452/full)) | "ectopia lentis" (ID not verified) |

**Carrier females:** usually unaffected; a subtle phenotype of **reduced corneal thickness** (and in one carrier, unilateral keratoconus) was reported, with normal corneal diameters ([Dudakova/Hardcastle et al. 2022, Acta Ophthalmol 100(4):431-439, DOI 10.1111/aos.15022](https://discovery.ucl.ac.uk/id/eprint/10137613/)).

**Quality-of-life impact:** Isolated MGC1 is largely compatible with good vision; the main QoL burden derives from refractive error and from later complications (cataract, lens subluxation, glaucoma). No disease-specific EQ-5D/SF-36/PROMIS data were identified.

---

## 4. Genetic / Molecular Information

**Causal gene.** **CHRDL1** (chordin-like 1), HGNC:29861; OMIM 300350; Entrez Gene 91851; Ensembl **ENSG00000101938**; UniProt **Q9BU40**; location **Xq23** (GRCh38 NC_000023.11, ~110,673,856–110,795,817, complement strand); **13 exons** ([NCBI Gene 91851](https://www.ncbi.nlm.nih.gov/gtr/genes/91851); [GTR/Gene summary](https://ncbi.nlm.nih.gov/gtr/genes/91851)). Protein synonyms: **ventroptin, neuralin-1, neurogenesin-1, chordin-like 1** ([UniProt Q9BU40 / Human Protein Atlas](https://www.proteinatlas.org/Q9BU40)).

**Pathogenic variants.**
- **Variant classes:** copy-number deletions, frameshift, missense, splice-site, and nonsense ([Webb 2012, PMID 22284829](https://pmc.ncbi.nlm.nih.gov/articles/PMC3276677/)).
- **Structural / CNV:** Webb et al. reported a ~250-kb segmental deletion at Xq23 encompassing the 3′ end of CHRDL1 in a four-generation family, and a separate ~270–600-kb deletion encompassing the entire gene with distinct breakpoints (search summary of Webb 2012 full text).
- **Specific variants (examples):** frameshift **c.807_808delTC [p.His270Trpfs*22]**, presumed loss of function ([Pfirrmann et al. 2015, Hum Mol Genet 24(11):3119-32, DOI 10.1093/hmg/ddv063](https://sigmaaldrich.com/PH/en/tech-docs/paper/626086)); novel **p.(Pro56Leufs*8)** reported in an X-linked megalocornea case ([case report, PMC3968246](https://pmc.ncbi.nlm.nih.gov/articles/PMC3968246/)). Dudakova/Hardcastle 2022 reported **nine pathogenic/likely pathogenic variants plus one VUS (eight novel)** across 10 families ([Acta Ophthalmol 2022](https://discovery.ucl.ac.uk/id/eprint/10137613/)). Exact HGVS lists for all variants could not be fully retrieved (they reside in the papers' tables / LOVD #04410).
- **Classification (ACMG/AMP):** variants are reported as pathogenic/likely pathogenic, with occasional VUS; loss-of-function (frameshift/nonsense/splice/whole-gene deletion) is the dominant class.
- **Allele frequency:** causal variants are private/rare; not represented at appreciable frequency in gnomAD (consistent with a rare X-linked disorder) — specific gnomAD frequencies not retrieved.
- **Origin:** **germline**; no somatic role (developmental, not neoplastic).
- **Functional consequence:** **loss of function** of ventroptin (a secreted BMP antagonist) ([Pfirrmann 2015](https://sigmaaldrich.com/PH/en/tech-docs/paper/626086)).

**Modifier genes:** none established (phenotypic variability noted within families, e.g., the Pfirrmann family with "broad phenotypic variability," but no modifier locus mapped).

**Epigenetic information:** none specific to MGC1 identified. Being X-linked, **X-inactivation** is relevant to the mildness/variability of any phenotype in heterozygous carrier females, though not formally characterized for CHRDL1.

**Chromosomal abnormalities:** submicroscopic **Xq23 deletions** involving CHRDL1 (above); no recurrent large cytogenetic rearrangement is characteristic.

---

## 5. Environmental Information

Not applicable. MGC1 is a congenital monogenic malformation with **no known environmental, lifestyle, or infectious contributors**. No toxin, radiation, occupational, dietary, or pathogen association was identified in retrieved sources.

---

## 6. Mechanism / Pathophysiology

### Causal chain (initiating lesion → clinical manifestation)

1. A **germline loss-of-function variant in CHRDL1** (deletion/frameshift/nonsense/splice/missense) on Xq23 **leads to** absent or non-functional secreted **ventroptin** in a hemizygous male ([Webb 2012](https://pmc.ncbi.nlm.nih.gov/articles/PMC3276677/); [Pfirrmann 2015](https://sigmaaldrich.com/PH/en/tech-docs/paper/626086)).
2. Loss of ventroptin **results in** loss of **BMP antagonism** (ventroptin normally binds/inhibits BMP4 and BMP2) in the developing eye, where CHRDL1 is expressed in the anterior periocular mesenchyme, corneal stroma/endothelium, lens, trabecular meshwork and retina (Webb 2012 expression data).
3. Deficient antagonism **alters local BMP signaling** during anterior-segment morphogenesis. In the Xenopus model, chrdl1 knockdown **leads to** reduced *bmp4* expression and altered downstream signaling: "phospho-SMAD1/5 is altered and BMP receptor 1A is reduced," interpreted as **negative-feedback regulation** of the pathway following deficient BMP antagonism ([Pfirrmann 2015](https://sigmaaldrich.com/PH/en/tech-docs/paper/626086)). *(Mechanistic step partly inferred from the animal model.)*
4. Dysregulated BMP signaling in the periocular mesenchyme/corneal precursors **results in** overgrowth/enlargement of the anterior segment — increased corneal diameter, deep anterior chamber, enlarged ciliary ring — and a **thin corneal stroma** (reduced CCT) ([Webb 2012](https://pmc.ncbi.nlm.nih.gov/articles/PMC3276677/); [Davidson 2014](https://pmc.ncbi.nlm.nih.gov/articles/PMC4122416/)).
5. The enlarged/stretched anterior segment **leads to** a posteriorly displaced, mechanically stressed **iris–lens diaphragm and zonular apparatus**, which over years **results in** downstream complications: iris stromal atrophy and transillumination, **zonular weakness → phacodonesis/ectopia lentis**, **premature cataract**, pigment liberation, and increased **glaucoma** susceptibility ([Frontiers 2022](https://www.frontiersin.org/articles/10.3389/fmed.2022.732452/full); EyeWiki). *(Downstream, mechanical/secondary branch.)*
6. A parallel branch: ventroptin/CHRDL1 is preferentially expressed in the adult **limbal stem cell niche**, suggesting a continuing role in **corneal homeostasis/maintenance** beyond development ([Pfirrmann 2015](https://sigmaaldrich.com/PH/en/tech-docs/paper/626086)).

### Checklist detail
- **Molecular pathway:** **BMP (bone morphogenetic protein) signaling** — ventroptin is a secreted BMP antagonist regulating BMP2/BMP4 and the SMAD1/5/8 cascade (BMPR1A); loss produces negative feedback with reduced *bmp4* and altered pSMAD1/5 ([Pfirrmann 2015](https://sigmaaldrich.com/PH/en/tech-docs/paper/626086)). Suggested GO concepts: *BMP signaling pathway* and *negative regulation of BMP signaling pathway* (specific GO IDs not verified in this session).
- **Cellular processes:** anterior-segment/periocular mesenchyme (neural-crest–derived) morphogenesis and patterning; corneal stromal/endothelial development.
- **Protein dysfunction:** loss of function of a secreted extracellular BMP-antagonist (not misfolding/aggregation-type; whole-gene deletions give true nullizygosity).
- **Metabolic/immune/infectious involvement:** none — not a metabolic, autoimmune, or inflammatory disease.
- **Tissue-level:** developmental overgrowth and thinning of corneal stroma; mechanical stretch of iris/zonule downstream.
- **Molecular profiling (omics):** no disease-specific transcriptomic/proteomic/metabolomic signature identified beyond the CCT common-variant association (Davidson 2014). CHRDL1 developmental expression gradients ("double gradient," ventral retina vs dorsal BMP4) are well described in chick retina work but pertain to retinotectal patterning rather than the anterior-segment disease ([chick ventroptin studies](https://pmc.ncbi.nlm.nih.gov/articles/PMC2862114)).

**Cell types / anatomy (ontology suggestions):** cornea = **UBERON:0000964** (verified); anterior segment of eyeball = **UBERON:0001801** (verified); corneal epithelial cell = **CL:0000575** (verified). Corneal endothelial cell and periocular/neural-crest mesenchyme CL terms were not verified in this session.

---

## 7. Anatomical Structures Affected

- **Primary organ:** the **eye**, specifically the **anterior segment** (**UBERON:0001801**) — the **cornea** (**UBERON:0000964**), anterior chamber, ciliary ring, iris, lens and zonules.
- **Tissue/cell level:** corneal **stroma and endothelium** (neural-crest–derived periocular mesenchyme); corneal epithelium (**CL:0000575**); iris stroma and dilator muscle; lens and its zonular apparatus; trabecular meshwork. CHRDL1 is expressed in cornea, lens, trabecular meshwork and retina during development, and in the adult limbal stem-cell niche ([Webb 2012](https://pmc.ncbi.nlm.nih.gov/articles/PMC3276677/); [Pfirrmann 2015](https://sigmaaldrich.com/PH/en/tech-docs/paper/626086)).
- **Subcellular:** ventroptin is a **secreted/extracellular** protein; the relevant compartment is the **extracellular space**, acting on cell-surface BMP receptors (BMPR1A). (GO cellular-component CURIEs not verified here.)
- **Secondary involvement:** retina/posterior segment not primarily affected in the human anterior-segment disease, though complications such as **retinal detachment** can arise secondary to lens pathology/surgery.
- **Lateralization:** **bilateral and symmetric** (a defining feature).
- **Body systems:** ocular only in the isolated X-linked form (no systemic involvement — distinguishing it from syndromic Neuhäuser syndrome).

---

## 8. Temporal Development

- **Onset:** **congenital** — enlarged corneal diameter is present/notable at birth; corneal diameter generally >12.5 mm at birth (OMIM-derived text via PMC/KEGG).
- **Onset pattern:** developmental/congenital (non-acute).
- **Progression of the primary trait:** **non-progressive and stable** — a defining distinction from the progressive corneal enlargement (buphthalmos) of congenital glaucoma ([EyeWiki](https://eyewiki.aao.org/Megalocornea); AAO).
- **Later/secondary features (age-dependent):** mosaic (shagreen) degeneration and arcus juvenilis in adulthood; **presenile cataract typically ~30–50 years**; lens subluxation and glaucoma in adults.
- **Disease course:** **chronic/lifelong** structural condition; the corneal phenotype is stable, while complication risk accrues with age.
- **Critical period / intervention windows:** developmental (anterior-segment morphogenesis) for the primary lesion — not therapeutically accessible; the actionable windows are **monitoring and timely management** of adult-onset cataract, lens subluxation and glaucoma.

---

## 9. Inheritance and Population

**Epidemiology.** Megalocornea is described consistently as **rare**, but **no incidence or prevalence figure exists**: AAO's Ophthalmic Pearls and StatPearls both state there are **no epidemiologic studies** on incidence/prevalence, and Orphanet lists prevalence as "no data available" ([AAO Ophthalmic Pearls](https://aao.org/eyenet/article/fundamentals-of-megalocornea); [StatPearls](https://statpearls.com/point-of-care/90296); [Orphanet mirror](https://rarediseases.info.nih.gov/assets/singles/12648.json)).

**Inheritance.**
- **Pattern:** predominantly **X-linked recessive** (CHRDL1 at Xq23); rare families reportedly show autosomal dominant or autosomal recessive patterns ([EyeWiki](https://eyewiki.aao.org/Megalocornea); KEGG).
- **Sex ratio:** strong **male predominance (~90% of cases)**, attributed to X-linked recessive inheritance (EyeWiki). (A separate review's statement that X-linked recessive inheritance accounts for ~50% of anterior-megalophthalmos patients conflicts with the 90% figure and may reflect a broader phenotype definition — treat with caution.)
- **Penetrance:** essentially **complete in hemizygous males** for the corneal phenotype; **carrier females usually unaffected**, with a possible subtle reduced-CCT phenotype in some ([Dudakova/Hardcastle 2022](https://discovery.ucl.ac.uk/id/eprint/10137613/)).
- **Expressivity:** variable, including within families (Pfirrmann family with broad variability).
- **Transmission genetics:** affected males do not transmit to sons; all daughters are obligate carriers; affected grandsons can occur via carrier daughters ([Arizona Hereditary Ocular Diseases](https://disorders.eyes.arizona.edu/disorders/megalocornea)).
- **Anticipation, germline mosaicism, founder effects, consanguinity, carrier frequency:** no established anticipation (not a repeat-expansion disorder); no founder mutation, germline-mosaicism data, or carrier-frequency estimate identified. Consanguinity is relevant mainly to the autosomal recessive / syndromic forms, not X-linked MGC1.

**Population demographics.** No ethnic or geographic predilection established; reported families are geographically diverse (British, New Zealand, Vietnamese, Czech in the 2022 cohort) ([Dudakova/Hardcastle 2022](https://discovery.ucl.ac.uk/id/eprint/10137613/)). Age distribution spans congenital diagnosis through adult complications.

---

## 10. Diagnostics

**Clinical/ophthalmic examination (primary):**
- **Corneal diameter (keratometry/white-to-white):** bilateral horizontal diameter **≥13 mm** (some use ≥12.5 mm), symmetric, with **normal IOP** — the core diagnostic finding ([AAO](https://aao.org/eyenet/article/fundamentals-of-megalocornea); EyeWiki).
- **Pachymetry:** reduced central corneal thickness supports the diagnosis ([Davidson 2014](https://pmc.ncbi.nlm.nih.gov/articles/PMC4122416/)).
- **Slit-lamp/gonioscopy:** deep anterior chamber, enlarged ciliary ring, iris transillumination/atrophy, pigment, clear cornea without Descemet breaks or edema.
- **Anterior-segment imaging / ultrasound (biometry, UBM):** ultrasonography is described as a reliable tool to distinguish MGC1 from **primary congenital glaucoma (PCG)** (search summary of MGC1 literature).
- **Tonometry:** normal IOP (critical to exclude buphthalmos/glaucoma).

**Genetic testing:**
- **Single-gene testing / targeted sequencing of CHRDL1** (coding region, X chromosome) is confirmatory; detection must include **CNV/deletion analysis** (e.g., MLPA/array-CGH/chromosomal microarray) because whole-gene and partial deletions are a recognized cause ([Webb 2012](https://pmc.ncbi.nlm.nih.gov/articles/PMC3276677/)).
- **Gene panels / WES / WGS:** anterior-segment dysgenesis or inherited-eye-disease panels and exome/genome sequencing are reasonable when the phenotype overlaps with syndromes; WGS better captures CNVs and non-coding/breakpoint variants.
- **Karyotype/FISH, mtDNA, repeat-expansion testing:** not indicated (not a cytogenetic, mitochondrial, or repeat-expansion disease).
- NIH rare-disease records note diagnosis is made by **clinical examination and confirmed by DNA testing** ([rarediseases.info.nih.gov](https://rarediseases.info.nih.gov/assets/singles/12648.json)); LOVD curates CHRDL1/MGC1 variants ([LOVD #04410](https://databases.lovd.nl/shared/diseases/04410)).

**Differential diagnosis:** **congenital/primary glaucoma (buphthalmos)** — the key exclusion (progressive, raised IOP, corneal edema, Descemet/Haab striae); high axial myopia; keratoglobus; **Neuhäuser (megalocornea–mental retardation) syndrome** and other syndromic megalocornea; Marfan/other connective-tissue disorders with ectopia lentis ([EyeWiki](https://eyewiki.aao.org/Megalocornea); AAO).

**Omics-based diagnostics / biomarkers:** none established beyond genetics; no circulating biomarker.

**Screening:** **cascade genetic/carrier testing** of at-risk relatives and prenatal/pre-implantation testing are possible once a familial CHRDL1 variant is known; no population newborn screening exists.

---

## 11. Outcome / Prognosis

- **Survival/mortality:** MGC1 is **not life-limiting**; no excess mortality (isolated ocular malformation). Life expectancy is normal.
- **Visual prognosis:** generally **good** in isolated MGC1 — in reported CHRDL1 families, affected males had **no significant visual loss** and normal IOP at report; vision is typically correctable with refraction.
- **Morbidity/complications (disease course):** refractive error (astigmatism, myopia); **premature cataract** (~30–50 yr); **ectopia lentis/lens subluxation** and zonular weakness; **glaucoma** (increased risk via angle/iris abnormalities and pigment); less commonly retinal detachment ([EyeWiki](https://eyewiki.aao.org/Megalocornea); [Frontiers 2022](https://www.frontiersin.org/articles/10.3389/fmed.2022.732452/full)).
- **Surgical prognosis:** cataract surgery is higher-risk — in a case series cited by EyeWiki, **IOL displacement was the most common postoperative complication (~25%)**, with retinal detachment, zonular dehiscence, scleral wound leak, posterior capsule tear and cystoid macular edema also reported.
- **Prognostic factors:** development of zonular weakness/subluxation and cataract drives long-term visual morbidity; no molecular prognostic biomarker established.
- **QoL measures:** no disease-specific instruments identified.

---

## 12. Treatment

There is **no cure and no disease-modifying/molecular therapy**; management is supportive/anticipatory and surgical for complications ([Cleveland Clinic](https://my.clevelandclinic.org/health/diseases/25078-megalocornea); AAO; EyeWiki).

- **Pharmacotherapy:** none specific; standard **antiglaucoma medications** if glaucoma develops. No pharmacogenomic considerations specific to MGC1.
- **Refractive correction:** spectacles/contact lenses for astigmatism/myopia; keratorefractive surgery has been reported but with limited data given rarity — individualized decisions.
- **Surgical/interventional:** **cataract/lens surgery** is the main intervention, with technique modifications for the large anterior chamber, enlarged capsular bag, zonular insufficiency and phacodonesis; **multifocal and extended-depth-of-focus IOLs are generally avoided** because of decentration risk ([EyeWiki](https://eyewiki.aao.org/Megalocornea); [Frontiers 2022](https://www.frontiersin.org/articles/10.3389/fmed.2022.732452/full)). Capsular tension rings / scleral- or iris-fixated IOLs may be needed for zonular weakness/ectopia lentis (general ophthalmic practice).
- **Advanced therapeutics (gene/cell/RNA/targeted/immunotherapy):** none in clinical use or trial identified for MGC1.
- **Experimental treatments / clinical trials:** no MGC1-specific interventional trials identified.
- **Treatment outcomes/adverse events:** see §11 (IOL displacement ~25%, etc.).
- **Suggested NCIT terms:** cataract extraction / intraocular lens implantation / spectacle correction (specific NCIT CURIEs not verified in this session).

---

## 13. Prevention

- **Primary prevention:** not possible for a congenital genetic malformation.
- **Secondary prevention (early detection/monitoring):** lifelong **ophthalmic surveillance** — periodic IOP checks (glaucoma), lens/zonule assessment (subluxation), and cataract monitoring — is the mainstay (AAO; EyeWiki).
- **Genetic prevention/reproductive options:** **genetic counseling** for X-linked inheritance; **carrier testing** of at-risk females; **prenatal/pre-implantation genetic testing** when a familial CHRDL1 variant is known.
- **Immunization / behavioral / public-health / environmental / prophylaxis:** not applicable.
- **Tertiary prevention:** careful surgical planning (as in §12) to prevent complications; avoidance of IOL types prone to decentration.

---

## 14. Other Species / Natural Disease

- **Orthologous gene:** mouse **Chrdl1** (MGI:1933172; [MGI marker page](https://www.informatics.jax.org/marker/MGI:1933172)); orthologs also in Xenopus and chick.
- **Natural disease in animals:** no naturally occurring animal equivalent of MGC1 identified (no OMIA entry retrieved); this is primarily a human disorder studied via engineered/experimental models.
- **Comparative biology:** CHRDL1/ventroptin function (BMP antagonism, eye development) is **evolutionarily conserved** — the retinal dorsoventral patterning role of ventroptin (ventral retina, opposing dorsal BMP4) is well characterized in **chick**, and anterior-eye expression is conserved in mouse and Xenopus ([chick ventroptin studies, PMC2862114](https://pmc.ncbi.nlm.nih.gov/articles/PMC2862114); [Pfirrmann 2015](https://sigmaaldrich.com/PH/en/tech-docs/paper/626086)).
- **Zoonotic/transmission:** not applicable.

*(NCBITaxon CURIEs for mouse/Xenopus/chick were not freshly looked up in this session and are omitted to avoid guessing.)*

---

## 15. Model Organisms

**Xenopus laevis (frog) — best phenotypic model.** Pfirrmann et al. (2015) performed a **morpholino knockdown of chrdl1** and showed chrdl1 is "specifically expressed in the ocular tissue at late developmental stages" and that "the chrdl1 knockdown **directly resembles the human XMC phenotype** and confirms CHRDL1 deficiency to cause XMC." Mechanistically, knockdown reduced *bmp4* expression and altered pSMAD1/5 with reduced BMPR1A, interpreted as negative-feedback dysregulation of BMP signaling ([Pfirrmann 2015, Hum Mol Genet 24(11):3119-32, DOI 10.1093/hmg/ddv063](https://sigmaaldrich.com/PH/en/tech-docs/paper/626086)). This is the **first in vivo disease model** and recapitulates the human anterior-segment phenotype well.

**Mouse (Mus musculus) Chrdl1 knockout — poor phenotypic model.** A 2020 *Cornea* study found male **Chrdl1-KO mice do not have larger corneal diameters** than wild type; instead KO corneas were **thicker** and anterior chambers **shallower** — the **converse** of the human phenotype — and retinal-thalamic projections and other ocular measures did not differ significantly. The authors concluded the KO mouse **does not recapitulate human MGC1**, though Chrdl1 does play a role in mouse ocular development ([Ocular Manifestations of Chordin-Like 1 Knockout Mice](https://www.aminer.cn/pub/5ece3dd79fced0a24bc24336/ocular-manifestations-of-chordin-like-knockout-mice)). Gene: Chrdl1, **MGI:1933172**.

**Chick (Gallus gallus):** used to define ventroptin's role as a BMP4/BMP2 antagonist establishing retinal dorsoventral and anteroposterior patterning (double-gradient expression; misexpression alters retinal gene expression and axon projections) — informative for gene function, not for the anterior-segment disease ([PMC2862114](https://pmc.ncbi.nlm.nih.gov/articles/PMC2862114)).

**Model characteristics summary:** Xenopus knockdown = strong phenotype recapitulation (enlarged anterior segment, BMP-pathway readouts); mouse KO = limited/opposite ocular phenotype (useful for developmental role, not for modeling megalocornea); chick = developmental mechanism of BMP antagonism. Cellular/organoid/iPSC MGC1 models were not identified in retrieved sources.

**Resources:** MGI (mouse Chrdl1, MGI:1933172); Xenbase (chrdl1); no dedicated MGC1 model repository identified.

---

## Key References

1. **Webb TR, Matarin M, Gardner JC, et al.** X-Linked Megalocornea Caused by Mutations in CHRDL1 Identifies an Essential Role for Ventroptin in Anterior Segment Development. *Am J Hum Genet.* 2012;90(2):247-259. **PMID 22284829**; DOI 10.1016/j.ajhg.2011.12.019. [PMC3276677](https://pmc.ncbi.nlm.nih.gov/articles/PMC3276677/)
2. **Davidson AE, Cheong SS, Hysi PG, et al.** Association of CHRDL1 Mutations and Variants with X-linked Megalocornea, Neuhäuser Syndrome and Central Corneal Thickness. *PLoS One.* 2014;9(8):e104163. DOI 10.1371/journal.pone.0104163. [PMC4122416](https://pmc.ncbi.nlm.nih.gov/articles/PMC4122416/)
3. **Pfirrmann T, Emmerich D, Ruokonen P, et al.** Molecular mechanism of CHRDL1-mediated X-linked megalocornea in humans and in Xenopus model. *Hum Mol Genet.* 2015;24(11):3119-3132. DOI 10.1093/hmg/ddv063. [record](https://sigmaaldrich.com/PH/en/tech-docs/paper/626086)
4. **Dudakova L, Hardcastle AJ, et al.** Novel disease-causing variants and phenotypic features of X-linked megalocornea. *Acta Ophthalmol.* 2022;100(4):431-439. DOI 10.1111/aos.15022. [UCL Discovery](https://discovery.ucl.ac.uk/id/eprint/10137613/)
5. Case report: X-linked megalocornea associated with CHRDL1 p.(Pro56Leufs*8). [PMC3968246](https://pmc.ncbi.nlm.nih.gov/articles/PMC3968246/)
6. Clinical reference: [EyeWiki – Megalocornea](https://eyewiki.aao.org/Megalocornea); [AAO EyeNet – Fundamentals of Megalocornea](https://aao.org/eyenet/article/fundamentals-of-megalocornea); [StatPearls](https://statpearls.com/point-of-care/90296); [Frontiers in Medicine 2022 – anterior megalophthalmos cohort](https://www.frontiersin.org/articles/10.3389/fmed.2022.732452/full).
7. Gene/ontology: [NCBI Gene 91851 / GTR](https://ncbi.nlm.nih.gov/gtr/genes/91851); [UniProt/Protein Atlas Q9BU40](https://www.proteinatlas.org/Q9BU40); [OMIM 309300](https://www.omim.org/entry/309300); [MGI:1933172](https://www.informatics.jax.org/marker/MGI:1933172); [KEGG H02104](https://www.kegg.jp/entry/H02104); [MONDO:0010649](https://conceptlibrary.saildatabank.com/api/v1/ontology/node/MONDO:0010649/); [UBERON:0000964 (cornea)](https://fantom2.gsc.riken.jp/5/sstar/UBERON:0000964).

## Verified ontology terms used
- **MONDO:0010649** (isolated congenital megalocornea) · **DOID:0060305** · **OMIM:309300** (MGC1), **OMIM:300350** (CHRDL1), **OMIM:249300** (AR megalocornea), **OMIM:249310** (Neuhäuser/MMR) · **Orphanet:91489**
- **HP:0000485** (megalocornea); **HP:0000518** (cataract), **HP:0000519** (congenital cataract), **HP:0000523** (subcapsular cataract)
- **HGNC:29861** (CHRDL1); Ensembl ENSG00000101938; UniProt Q9BU40; Entrez 91851; MGI:1933172
- **UBERON:0000964** (cornea); **UBERON:0001801** (anterior segment of eyeball); **CL:0000575** (corneal epithelial cell)

**Terms deliberately not assigned (not verified this session):** GO terms for BMP signaling / negative regulation of BMP signaling; CL term for corneal endothelial cell / periocular (neural-crest) mesenchyme; HPO IDs for corneal arcus, decreased corneal thickness, ectopia lentis, astigmatism, myopia, iris hypoplasia; NCIT treatment terms; NCBITaxon IDs for mouse/Xenopus/chick; precise ICD-10/ICD-11 and MeSH codes. These should be looked up directly in the relevant browsers (QuickGO/AmiGO, OLS, hpo.jax.org) before entry into the knowledge base.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 10 |
| Resolved | 10 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 1 |
| Quoted claims found in source | 1 |
| Quoted claims **not** found in source | 0 |
| References weighed for topical relevance | 10 |
| On topic | 5 |
| Off topic | 0 |

All extracted references resolved successfully.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 17 |
| Resolved | 8 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 8 |
| Terms whose name was checked | 2 |
| Terms named correctly | 2 |
| Terms named as a **different** term | 0 |

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `OMIM:309300` (3 mentions)
- `OMIM:249300` (2 mentions)
- `OMIM:249310` (2 mentions)
- `ORPHA:91489` (1 mention)
- `DOID:0060305` (2 mentions)
- `MGI:1933172` (8 mentions)
- `OMIM:300350` (1 mention)
- `Orphanet:91489` (1 mention)

8 of 17 terms resolved to a current term; the rest could not be looked up either way.