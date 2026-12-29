---
provider: claude_code
model: claude-haiku-5-5, claude-opus-4-8
cached: false
start_time: '2026-12-24T08:33:59.696031'
end_time: '2026-12-24T08:39:16.838681'
duration_seconds: 317.14
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Microcephaly, Progressive, With Simplified Gyral Pattern And Cerebellar
    Hypoplasia
  mondo_id: MONDO:0980935
  category: Mendelian
  causal_genes: CRNKL1
  omim_id: OMIM:621436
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
  - claude-opus-4-8
  web_search_requests: 5
  num_turns: 9
  total_cost_usd: 0.9996530600000001
  session_id: 23149044-f0c0-4f6b-a400-5ea88724ab82
  stop_reason: end_turn
  tool_calls: 13
  retrieval_calls: 13
  assistant_text_blocks: 4
citation_count: 17
reference_validation:
  total_references: 7
  verified: 7
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 1
  quotes_valid: 0
  quotes_unsupported: 1
  unsupported_quote_references:
  - PMC:PMC12256911
  relevance_assessed: 7
  on_topic: 7
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 7
  verified: 4
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 3
  labels_matching: 2
  labels_variant: 1
  not_configured: 2
  not_configured_terms:
  - OMIM:621436
  - MGI:1914127
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Microcephaly, Progressive, With Simplified Gyral Pattern And Cerebellar Hypoplasia
- **MONDO ID:** MONDO:0980935 (if available)
- **Causal gene(s):** CRNKL1
- **OMIM:** OMIM:621436
- **Synonyms:** not recorded
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Microcephaly, Progressive, With Simplified Gyral Pattern And Cerebellar Hypoplasia** covering all of the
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

I'll research this disease now. Let me start with targeted searches for the gene CRNKL1 and the specific disease entity.

The primary paper is the 2025 AJHG report. Let me fetch it and the OMIM entry for details.

I have rich detail from the primary paper. OMIM is blocked by the proxy, but I have its summary content from the first search. Let me look up a few ontology identifiers and gene/model-organism details to support the report accurately.

I now have enough well-sourced material to write the report. Writing it inline below.

---

# Comprehensive Research Report

## Microcephaly, Progressive, With Simplified Gyral Pattern And Cerebellar Hypoplasia (MGCH)

**MONDO:0980935 · OMIM:621436 · Causal gene: *CRNKL1* (HGNC:15762)**

> **Interpretation note / scope statement:** This is an ultra-rare, very recently delineated Mendelian neurodevelopmental disorder. The disease entity (OMIM #621436, MGCH) was defined by a **single primary publication** — Ray Das et al., *American Journal of Human Genetics*, 2025 (PMID 40857589) — describing **ten unrelated families** with **de novo missense variants in *CRNKL1*** (crooked neck pre-mRNA splicing factor-like 1; gene MIM 610952). Essentially all disease-level knowledge derives from that one cohort plus its zebrafish/cell-model functional work. For most template subsections (treatment, prevention, epidemiology, prognosis beyond the cohort, veterinary disease, omics-based diagnostics) **no disease-specific data exist**, and I say so explicitly in each. I was unable to retrieve the OMIM pages directly (omim.org was refused by the environment's proxy); OMIM content below is drawn from an indexed OMIM summary retrieved via search and is cross-checked against the primary paper where possible. Those items are flagged.

A note on nomenclature up front, as requested: the disease name does **not** contain a gene serial number, but the causal gene is **_CRNKL1_** (also known as **SYF3**), encoding a tetratricopeptide-repeat (TPR) spliceosomal factor. All findings below pertain to the *CRNKL1*-related disorder, not to the phenotypically overlapping pontocerebellar/microcephaly disorders caused by *PPIL1*, *PRP17/PPIE*, *PRPF19*, or *SF3B1*, which are discussed only for comparison.

---

## 1. Disease Information

**Overview.** MGCH is an autosomal dominant, de novo, early-onset neurodevelopmental disorder characterized by **extreme prenatal-onset and progressive microcephaly**, a **markedly simplified cortical gyral pattern / lissencephaly**, **pontocerebellar hypoplasia**, **early-onset seizures**, and **severe-to-profound neurodevelopmental disability** (most individuals non-ambulant and non-verbal). It is caused by recurrent heterozygous missense variants in *CRNKL1*, a component of the spliceosome's PRP19/NineTeen Complex (NTC) region (Ray Das et al. 2025, AJHG, PMID 40857589; [cell.com](https://www.cell.com/ajhg/fulltext/S0002-9297(25)00211-3); [PMC12256911](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC12256911/)).

**Key identifiers.**
- **MONDO:** MONDO:0980935 (per request header; I could not independently retrieve the MONDO record this session).
- **OMIM phenotype:** #621436 — "MICROCEPHALY, PROGRESSIVE, WITH SIMPLIFIED GYRAL PATTERN AND CEREBELLAR HYPOPLASIA; MGCH" ([omim.org/entry/621436](https://omim.org/entry/621436), retrieved via search summary).
- **OMIM gene:** *CRNKL1*, MIM *610952 ([omim.org/entry/610952](https://www.ncbi.nlm.nih.gov/omim/610952)).
- **Orphanet / ICD-10 / ICD-11 / MeSH:** No dedicated Orphanet, ICD, or MeSH code was retrievable for this specific entity — expected given its 2025 delineation. **Not available / not yet assigned.**
- **Gene identifiers:** HGNC:15762; NCBI Gene ID **51340**; Ensembl **ENSG00000101343**; UniProt **Q9BZJ0**; cytogenetic location **20p11.23** ([Atlas of Genetics and Oncology](https://atlasgeneticsoncology.org/gene/54239/welcome); [GeneCards](https://www.genecards.org/card/CRNKL1)).

**Synonyms / alternative names.** Disease: **MGCH**; descriptively "progressive microcephaly with simplified gyral pattern and cerebellar hypoplasia," and (from the primary paper's framing) "severe microcephaly and pontocerebellar hypoplasia with seizures." Gene aliases: **SYF3**; "crooked neck-like protein 1"; the *Drosophila* ortholog is *crooked neck (crn)* ([GeneCards](https://www.genecards.org/card/CRNKL1); PMC12256911).

**Information source type.** Disease-level knowledge is derived from **aggregated individual-patient data** collected across an international research cohort (trio exome sequencing of a New Zealand index case, then GeneMatcher/DECIPHER matchmaking and international collaboration), **not** from EHR mining or a disease registry (PMID 40857589; PMC12256911). GenCC curates the gene–disease relationship as **Moderate** with autosomal dominant inheritance ([thegencc.org/genes/HGNC:15762](https://thegencc.org/genes/HGNC:15762)).

---

## 2. Etiology

**Primary cause (genetic).** The disorder is caused by **heterozygous, de novo missense variants in *CRNKL1***. Nine of ten individuals carry a substitution at **Arg267** (p.Arg267Cys or p.Arg267His); the tenth carries p.Arg301Gly. CRNKL1 is a spliceosomal protein, so the disease is a **spliceosomopathy / splicing-factor neurodevelopmental disorder** (PMID 40857589; PMC12256911). OMIM classifies inheritance as **autosomal dominant** ([omim.org/entry/621436](https://omim.org/entry/621436)).

**Genetic risk factors.** The disease-causing variants are themselves the etiology — there is no reported susceptibility-locus/GWAS or modifier-gene architecture. The variants are **recurrent and specific** (two independent changes at a single residue, Arg267), which the authors interpret as evidence against simple haploinsufficiency and in favor of a specific altered-function mechanism (PMC12256911). Residues Arg267 (TPR repeat 2) and Arg301 (TPR repeat 3) are **fully evolutionarily conserved**; c.800G>A (p.Arg267His) is **absent from gnomAD v4.1** (PMC12256911).

**Environmental risk factors.** **None identified.** As a Mendelian de novo disorder, there are no established toxic, lifestyle, occupational, or infectious risk factors. De novo mutations in general show weak associations with advanced paternal age, but **no such analysis was reported for this cohort** — treat as not established.

**Protective factors (genetic or environmental).** **None identified / not applicable.** No protective alleles or modifier variants have been described.

**Gene–environment interactions.** **None reported / not applicable.**

---

## 3. Phenotypes

All frequencies below are from the single ten-individual cohort (Table 1 of PMID 40857589; PMC12256911) unless noted; denominators are small and some cells are listed "N/A," so percentages are approximate. Ontology CURIEs are given only where I confirmed the identifier this session.

| Phenotype | Type | Frequency (cohort) | Onset / course / severity | Suggested HPO |
|---|---|---|---|---|
| **Progressive microcephaly** (median OFC ≈ −4.17 SD at birth → −9.18 SD at last exam; individual values to **−11.7 SD**) | Physical/growth | ~10/10 | **Prenatal onset, progressive** decline with age; severe–profound | **HP:0000252** (Microcephaly); **HP:0000253** (Progressive microcephaly) |
| **Simplified cortical gyral pattern / lissencephaly** | Clinical sign (imaging) | **10/10** | Congenital, structural | (Simplified gyral pattern of cerebral cortex / Lissencephaly — IDs not looked up this session) |
| **Pontocerebellar hypoplasia** | Clinical sign (imaging) | **9/10** (P6 N/A) | Congenital, structural | (Pontocerebellar hypoplasia / Cerebellar hypoplasia — IDs not looked up this session) |
| **Seizures / epilepsy** | Symptom/sign | **8/10** (text: "8 of 9," onset **<1 year**) | Early-infantile onset | (Seizure — ID not looked up this session) |
| **Severe–profound intellectual disability / neurodevelopmental disability** | Behavioral/cognitive | **8/10** scored "++"; text: "all individuals" | Early, severe; most **non-ambulant and non-verbal** | (Profound global developmental delay — ID not looked up this session) |
| **Progressive post-natal weight decline** (average at birth) | Growth | significant (p = 0.015) | Progressive; attributed to feeding difficulties / secondary causes | — |
| **Facial features** (arched eyebrows, prominent ears, short/broad philtrum, wide-spaced teeth, full cheeks) | Dysmorphism | variable, **not universal / no consistent dysmorphism** | Congenital | — |
| **Height** | Growth | "not significantly affected" | — | — |

Direct quotes supporting key claims (PMC12256911):
- "Microcephaly is extreme, with pre-natal onset and a progressive decline as individuals age."
- Median OFC "−4.17 standard deviations (SDs) at birth and −9.18 SDs at the most recent exam."
- "All individuals have severe neurodevelopmental disability, and most are non-ambulant and non-verbal."
- "Eight out of nine affected individuals have had seizures, with an onset before 1 year of age."
- MRI shows "a markedly simplified cortical gyral pattern and pontocerebellar hypoplasia, with increased extra-axial spaces"; figure legend: "lissencephaly and heavily reduced gyration, prominent cerebrospinal fluid (CSF)-filled spaces in the skull cavity, and pontocerebellar hypoplasia."
- "There were no consistent non-neurological features" and "no consistent facial dysmorphism."

**Explicitly NOT reported** for this cohort (absence of data, not confirmed absence of feature): visual-fixation detail, tone pattern (spasticity vs. hypotonia), formal feeding/swallow findings beyond weight, cardiac/renal/skeletal involvement. *(Note: an indexed OMIM summary additionally mentions "poor visual fixation," "absent speech," "corpus callosum abnormalities," and "enlarged ventricles" — [omim.org/entry/621436](https://omim.org/entry/621436) — but I could not confirm these against the retrieved primary-paper text, so treat them as OMIM-sourced and provisional.)*

**Quality-of-life impact.** No formal QoL instruments (EQ-5D, SF-36, PROMIS) have been applied. Qualitatively, the phenotype (profound disability, non-ambulatory, non-verbal, refractory early seizures, feeding difficulty) implies total dependence for daily care and major QoL burden; this is inference from the clinical description, not a measured outcome (PMC12256911).

---

## 4. Genetic / Molecular Information

**Causal gene.** *CRNKL1* (crooked neck pre-mRNA splicing factor-like 1 / SYF3), HGNC:15762, NCBI Gene 51340, OMIM gene *610952, chromosome **20p11.23**, minus strand, ~17 exons (~20,034,368–20,056,046, GRCh38) ([Atlas of Genetics and Oncology](https://atlasgeneticsoncology.org/gene/54239/welcome); [GeneCards](https://www.genecards.org/card/CRNKL1)). The protein contains **16 TPR repeats** with N- and C-terminal extensions (PMC12256911).

**Pathogenic variants** (transcript **NM_016652.6**; PMID 40857589; PMC12256911):

| Variant (cDNA) | Protein | Individuals | Notes |
|---|---|---|---|
| **c.799C>T** | **p.Arg267Cys** | P1, P2, P3 (3) | TPR repeat 2 |
| **c.800G>A** | **p.Arg267His** | P4–P8 (5) | TPR repeat 2; **absent from gnomAD v4.1** |
| **c.901C>G** | **p.Arg301Gly** | P10 (1) | TPR repeat 3, 34 aa downstream of Arg267 |

- **Variant type/class:** all **missense**; all at fully conserved arginine residues.
- **Classification (ACMG/AMP):** The paper establishes pathogenicity through recurrence + de novo occurrence + functional data; note that ClinVar at the time of the gene searches still listed some *CRNKL1* variants as VUS ([GeneCards](https://www.genecards.org/card/CRNKL1)), reflecting how new the entity is. The cohort variants meet strong criteria (de novo, recurrent, absent/rare in population databases, functionally damaging).
- **Allele frequency:** c.800G>A absent from gnomAD v4.1; the recurrent Arg267 residue changes are not population polymorphisms (PMC12256911).
- **Origin:** **germline, de novo** (confirmed de novo in 8/10; de novo status "N/A" for P3 and P9; index case confirmed by Sanger segregation). Not somatic.
- **Functional consequence:** Authors "speculate that the CRNKL1 substitutions act in a **dominant-negative** manner to ultimately **reduce CRNKL1 function, impairing accurate and efficient splicing**." They initially hypothesized "gain-of-function or dominant-negative." Arguments **against** haploinsufficiency: variant recurrence at a single residue and the existence of gnomAD pLoF variants. Structurally, Arg267/Arg301 side chains point toward Glu232/Glu266 in neighboring helices, suggesting disrupted stabilizing ionic interactions within the TPR solenoid (PMC12256911).

**Modifier genes.** None identified.

**Epigenetic information.** No disease-specific methylation/histone data. *CRNKL1* variants have not been reported to produce a diagnostic DNA-methylation episignature. **Not available.**

**Chromosomal abnormalities.** None — this is a single-nucleotide / missense disorder, not a CNV/structural/aneuploidy syndrome (PMC12256911).

Suggested gene annotation: **HGNC:15762** (CRNKL1); **GO:0000398** (mRNA splicing, via spliceosome) as the protein's core biological process ([ZFIN GO:0000398](https://zfin.org/GO:0000398)).

---

## 5. Environmental Information

- **Environmental factors / toxins / radiation / occupational exposure:** **None — not applicable.** Monogenic de novo disorder.
- **Lifestyle factors:** **Not applicable.**
- **Infectious agents:** **Not applicable** (though note that congenital microcephaly broadly can have infectious causes such as congenital Zika/CMV — these are differential diagnoses, not causes of *CRNKL1*-MGCH).

---

## 6. Mechanism / Pathophysiology

### Ordered causal chain (initiating lesion → clinical manifestation)

1. A **de novo missense variant** arises in *CRNKL1* at a conserved TPR-repeat arginine (Arg267→Cys/His, or Arg301→Gly) → alters a residue that normally forms stabilizing ionic interactions (with Glu232/Glu266) within the TPR solenoid. *(Structural inference from residue geometry; PMC12256911.)*
2. The altered CRNKL1/SYF3 protein is incorporated into the spliceosome (**steady-state protein levels appear preserved**; mRNA unchanged in patient fibroblasts) → but **acts in a dominant-negative manner that reduces effective CRNKL1 function**. *(Stated as the authors' speculation, not proven.)*
3. Reduced CRNKL1 function → **impaired accurate and efficient pre-mRNA splicing by the spliceosome**, in the PRP19/NTC region where CRNKL1 sits near PPIL1 and PRP17 during the Bact→activated transition. *(Leads to.)*
4. Splicing disruption → **increased intron retention and broad transcriptome dysregulation** (shown directly by *CRNKL1* knockdown in HeLa: ~2,632 genes down, ~2,521 up, nearly all spliceosomal transcripts up, WBP4 down; intron retention increased). *(Results in.)*
5. Transcriptome/splicing disruption → **cellular stress with p53 activation, reduced proliferation, and increased apoptosis** (zebrafish mutant-mRNA injection: EdU+ proliferating cells 85%→~30–35%; activated caspase-3 ~38–40% vs minimal in WT; "striking" p53 staining). *(Results in.)*
6. Reduced neural progenitor proliferation + increased cell death during brain development → **failure of brain growth: minimal brain/eye development, developmental delay** (zebrafish) and, in humans, **extreme prenatal-onset microcephaly with simplified gyration/lissencephaly and pontocerebellar hypoplasia**. *(Leads to.)*
7. Structural/developmental brain failure → **severe-to-profound neurodevelopmental disability and early-onset seizures**, the clinical endpoint. *(Results in; final manifestation.)*

**Branch point:** the authors note two non-exclusive downstream consequences of spliceosome perturbation — (a) a quantitative splicing-fidelity defect (intron retention), and (b) a cell-stress/p53 axis impairing the proliferation–apoptosis balance in neural progenitors. Both plausibly converge on microcephaly (PMC12256911).

### Detail by category

- **Molecular pathways:** Core process is **pre-mRNA splicing via the spliceosome** (GO:0000398). CRNKL1/SYF3 "is an associated member of the **PRP19 subcomplex** (NineTeen Complex/NTC)," joining "at the early Bact maturation state, before PRP2 priming," and "lies in close proximity to PPIL1 and PRP17." Downregulated signaling pathways identified in knockdown/zebrafish data include **Rho/Rac1/Cdc42 GTPase signaling** and **cellular senescence** pathways (PMC12256911).
- **Cellular processes:** reduced **cell proliferation** (progenitor pool depletion), increased **apoptosis**, **cell-cycle checkpoint** dysregulation, and **cellular stress** (p53). Altered transcripts enriched for "RNA processing and cell-cycle checkpoints" (PMC12256911).
- **Protein dysfunction:** TPR-repeat substitution predicted to disrupt intra-solenoid ionic contacts; **steady-state levels preserved** (so not primarily a degradation/loss-of-protein defect), supporting an **altered-/dominant-negative-function** model rather than haploinsufficiency (PMC12256911).
- **Metabolic / biochemical / immune / tissue-damage categories:** No specific metabolic, enzymatic-deficiency, or immune mechanism is implicated; the "tissue damage" mechanism is developmental (apoptosis + failed proliferation), not ischemic/fibrotic/oxidative in the classical sense (though p53-linked stress is invoked) (PMC12256911).
- **Epigenetic changes:** none reported.
- **Molecular profiling / omics:** **Transcriptomics** — patient fibroblasts (p.Arg267His, P4/P5) showed a **mild** signature (only ~93 genes down, 25 up; log2FC ≈ −0.12; mutant-allele expressed, allele depth 32:74 and 24:55), whereas **HeLa siRNA knockdown** and **zebrafish mutant-mRNA** models showed large transcriptome shifts (zebrafish: ~4,614 down / ~4,715 up; downregulated nervous-system development, axon guidance, RNA/rRNA processing, Rho/Rac1/Cdc42). Datasets deposited at NCBI **GEO: GSE294226 and GSE294227** ([OmicsDI GSE294226](https://www.omicsdi.org/dataset/geo/GSE294226); PMC12256911). **Proteomics/metabolomics/lipidomics/single-cell/spatial:** none performed. **Functional genomics screen:** targeted siRNA knockdown (HeLa), not a genome-wide CRISPR/RNAi screen.

**Suggested ontology terms:** biological process **GO:0000398** (mRNA splicing, via spliceosome); cell types involved are chiefly **neural progenitor cells / radial glia** and developing neurons (CL IDs not looked up this session).

---

## 7. Anatomical Structures Affected

- **Organ level:** **Brain** is the primary affected organ — specifically the **cerebral cortex** (simplified gyration/lissencephaly), **cerebellum** and **pons/brainstem** (pontocerebellar hypoplasia), with enlarged extra-axial CSF spaces. Body system: **central nervous system**. Secondary: growth/feeding (progressive weight decline) (PMC12256911).
- **Tissue/cell level:** affected tissue is **neuroepithelium / developing CNS**; the mechanistically implicated cell populations are **proliferating neural progenitors** (reduced EdU incorporation) undergoing excess apoptosis (PMC12256911). *(CL identifiers not confirmed this session.)*
- **Subcellular level:** disease biology centers on the **nucleus / spliceosomal complex** (CRNKL1 is a nuclear splicing factor) ([GeneCards](https://www.genecards.org/card/CRNKL1)). *(GO cellular-component IDs not confirmed this session; spliceosomal complex is the relevant compartment.)*
- **Localization / lateralization:** brain involvement is **bilateral and symmetric** (diffuse simplified gyration + midline pontocerebellar hypoplasia) (PMC12256911). *(UBERON IDs not looked up this session.)*

---

## 8. Temporal Development

- **Onset:** **congenital, prenatal.** Microcephaly has prenatal onset (OFC already ≈ −4 SD at birth; one infant −4.9 SD at birth); brain malformations are developmental. Seizures begin in infancy (**< 1 year**) (PMC12256911).
- **Onset pattern:** **chronic/congenital** with a **progressive** microcephaly component.
- **Progression:** head growth **progressively worsens** (median OFC −4.17 SD at birth → −9.18 SD at latest exam, to −11.7 SD); weight **progressively declines** (p = 0.015); neurodevelopmental disability is severe/static-to-progressive. No formal staging system exists for this disorder (PMC12256911).
- **Disease course / duration:** **chronic, lifelong.** Survival is variable — **four of ten individuals are deceased** (at <1 y, 4 y, 5 y, and 16 y), while **several have reached adulthood** (PMC12256911).
- **Remission:** none — not a remitting disorder.
- **Critical period:** the vulnerable window is **fetal/early neurodevelopment** (neural progenitor proliferation), consistent with the prenatal microcephaly and zebrafish early-embryo phenotype; this is the mechanistic point of no return rather than a therapeutic window (PMC12256911).

---

## 9. Inheritance and Population

- **Epidemiology — prevalence/incidence:** **Unknown / not established.** Only **ten individuals worldwide** have been reported (PMID 40857589). This is an ultra-rare disorder; no prevalence or incidence figures are available.
- **Inheritance pattern:** **Autosomal dominant, de novo** ([omim.org/entry/621436](https://omim.org/entry/621436); PMC12256911). All informative cases arose de novo; no vertical transmission reported (consistent with severity/reduced reproductive fitness).
- **Penetrance / expressivity:** With only de novo cases, **penetrance appears complete** for the reported variants; **expressivity is relatively consistent** (a recognizable, specific phenotype across families), though microcephaly severity ranges ~−5 to −11.7 SD (PMC12256911).
- **Genetic anticipation:** Not applicable (not a repeat-expansion disorder).
- **Germline mosaicism:** Not reported; given de novo origin, theoretical recurrence risk from parental gonadal mosaicism exists but is unquantified.
- **Founder effects / consanguinity:** None — de novo dominant; the Arg267 recurrence reflects a **mutational hotspot**, not a founder haplotype. Consanguinity is not relevant (PMC12256911).
- **Carrier frequency:** Not applicable (dominant, de novo). Note: biallelic *loss-of-function* tolerance is implied by gnomAD pLoF variants, which is mechanistically relevant but not a "carrier" concept here.
- **Population demographics / geography:** Families span **Germany, northern Europe, USA, New Zealand, Malaysia (×2), Belgium, Japan, UK, Estonia** — i.e., **globally distributed, no ethnic clustering** (PMC12256911).
- **Sex ratio:** Reported cohort **4 male : 6 female** (P1 M, P2 F, P3 F, P4 F, P5 M, P6 F, P7 M, P8 F, P9 M, P10 F) — no evident sex bias (autosomal) (PMC12256911).
- **Age distribution:** affected from birth; cohort includes infants through adults.

---

## 10. Diagnostics

- **Primary diagnostic modality — genetic testing.** Diagnosis is **molecular**, by detection of a heterozygous de novo pathogenic *CRNKL1* missense variant. The cohort was ascertained largely through **trio exome sequencing (WES)** and matchmaking (GeneMatcher, DECIPHER) (PMID 40857589; PMC12256911).
  - **WES/WGS (trio):** the effective diagnostic approach — detects the recurrent missense changes and establishes de novo status. **Gene panels:** *CRNKL1* is now included in relevant diagnostic panels — e.g., **PanelApp Australia "Cerebellar and Pontocerebellar Hypoplasia"** and **"Polymicrogyria and Schizencephaly"** panels ([panelapp-aus.org/panels/72/gene/CRNKL1](https://panelapp-aus.org/panels/72/gene/CRNKL1/); [panelapp-aus.org/panels/18/gene/CRNKL1](https://panelapp-aus.org/panels/18/gene/CRNKL1/)). **Single-gene testing:** appropriate once phenotype is recognized. **CMA/karyotype/FISH/mtDNA/repeat-expansion testing:** not diagnostic (disorder is a point mutation, not CNV/aneuploidy/repeat/mitochondrial).
- **Imaging — central to recognition.** **Brain MRI** shows the diagnostic constellation: **markedly simplified gyral pattern / lissencephaly**, **pontocerebellar hypoplasia**, and **enlarged extra-axial CSF spaces** (PMC12256911). Microcephaly is documented by serial **OFC measurement** (growth charts, SD scores).
- **Electrophysiology:** EEG is clinically indicated for the early-onset seizures (seizure semiology/EEG specifics not detailed in the cohort). **Not characterized in the literature.**
- **Laboratory tests / biomarkers:** **No specific blood/urine/enzyme biomarker exists.** CRNKL1 mRNA is unchanged in patient fibroblasts (so expression assays are not diagnostic). RNA-seq from patient fibroblasts showed only a mild signature, limiting a transcriptomic diagnostic test (PMC12256911).
- **Biopsy / pathology:** Not used diagnostically.
- **Omics-based diagnostics:** Not established clinically.
- **Clinical criteria:** No formal consensus criteria; diagnosis = characteristic MRI + extreme progressive microcephaly + de novo *CRNKL1* variant.
- **Differential diagnosis (distinguishing features):** other **microcephaly with simplified gyral pattern (MCSZ-type)** and **pontocerebellar hypoplasia** disorders, including spliceosomopathies — **_PPIL1_- and _PRP17/PPIE_-related** pontocerebellar hypoplasia (biallelic; milder microcephaly, less severe imaging, more neurodegeneration), **_PRPF19_-related** NDD (facial dysmorphism 5/5, vision abnormalities 3/5, **no structural brain anomalies**), **_SF3B1_-related** NDD, and the snRNA disorders **_RNU4-2_/_RNU5_** (PMC12256911; [medRxiv U4/U5 snRNA](https://www.medrxiv.org/content/10.1101/2024.10.07.24314689.full.pdf); [RNU4-2 PMC11338827](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC11338827/); [SF3B1 PMC12902031](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC12902031/)). Non-genetic mimics of congenital microcephaly (congenital infection — Zika/CMV/toxoplasma, fetal alcohol, etc.) should be excluded clinically.
- **Screening:** No newborn/carrier/cascade screening exists or is warranted (de novo dominant). Prenatal/postnatal detection of severe microcephaly on ultrasound/MRI can prompt genetic testing.

---

## 11. Outcome / Prognosis

- **Survival / mortality:** Guarded. **4/10 reported individuals died** (at <1 year, 4 years, 5 years, 16 years); **several reached adulthood** — so outcome is **variable**, ranging from early-childhood death to survival into adult life (PMID 40857589; PMC12256911). No formal survival curves or life-expectancy figures exist.
- **Morbidity / function:** **Severe** — profound neurodevelopmental disability, most individuals **non-ambulant and non-verbal**, refractory early seizures, progressive microcephaly and weight loss/feeding difficulty → total care dependence (PMC12256911).
- **Quality-of-life measures:** none formally applied (see §3).
- **Complications:** seizures (early, likely refractory), feeding difficulties with progressive weight decline, and the general complications of profound neurodisability (aspiration, respiratory infections) are expected though not itemized in the cohort.
- **Recovery potential:** none — static/progressive structural brain disorder; no reported improvement.
- **Prognostic factors / biomarkers:** None validated. Microcephaly severity (to −11.7 SD) and seizure burden are plausible severity markers but not formally shown to predict survival. The authors call for **longer follow-up** to determine whether a neurodegenerative component (as in *PPIL1/PRP17*) emerges (PMC12256911).

---

## 12. Treatment

**No disease-specific or disease-modifying therapy exists.** The primary report does not discuss treatment or management (PMC12256911). Care is, by inference from the phenotype, **entirely supportive/symptomatic**:

- **Pharmacotherapy:** none specific. **Anti-seizure medications** would be used for the early-onset epilepsy per standard pediatric epilepsy practice (specific regimens not reported). **Pharmacogenomics:** not applicable.
- **Advanced therapeutics (gene/cell/RNA/targeted/immuno):** **None developed or in trials.** The dominant-negative splicing mechanism is a conceptual rationale for future **allele-selective/antisense approaches**, but this is speculative and not under investigation for *CRNKL1*. No ClinicalTrials.gov entries identified for this disorder.
- **Surgical/interventional:** none specific (supportive procedures such as gastrostomy for feeding difficulty would follow general practice).
- **Supportive / rehabilitative:** symptom management, nutritional support for feeding difficulty/weight loss, seizure control, and physical/occupational/speech therapy and developmental support — standard for profound neurodevelopmental disability (inferred).
- **Experimental treatments:** none reported.
- **Treatment outcomes / adverse events / algorithms / combination / personalized approaches:** **Not available.**

*(No NCIT intervention terms are asserted, as no disease-specific intervention is defined in the literature.)*

---

## 13. Prevention

- **Primary prevention:** Not possible — the disorder arises from **de novo** mutations; there is no modifiable risk factor, vaccine, or behavioral intervention.
- **Secondary prevention / screening:** No population or genetic screening is applicable (de novo dominant, no carrier state). Prenatal imaging detection of severe microcephaly can enable earlier molecular diagnosis but does not prevent disease.
- **Reproductive counseling:** For a family with one affected de novo-confirmed child, **recurrence risk is low but not zero** owing to possible parental gonadal mosaicism; **prenatal testing / preimplantation genetic testing** for the specific familial variant can be offered in a future pregnancy. (This is standard genetic-counseling practice for de novo dominant disorders; not spelled out in the primary paper.)
- **Immunization / public-health / environmental / prophylaxis:** **Not applicable.**

---

## 14. Other Species / Natural Disease

- **Orthologous genes / taxonomy:** *CRNKL1* is deeply conserved. Orthologs/functional counterparts used in research include **mouse *Crnkl1* (MGI:1914127)** ([informatics.jax.org/marker/MGI:1914127](https://www.informatics.jax.org/marker/MGI:1914127)), **rat *Crnkl1*** ([Rat Genome Database](https://rgd.mcw.edu/rgdweb/report/gene/main.html?id=620507)), **zebrafish *crnkl1*** ([ZFIN ZDB-GENE-040426-694](https://zfin.org/ZDB-GENE-040426-694); reference transcript NM_200946.1), the yeast ortholog **Clf1p/Syf3**, and the *Drosophila* ortholog **crooked neck (crn)** ([GeneCards](https://www.genecards.org/card/CRNKL1); PMC12256911). *(NCBITaxon IDs not looked up this session.)*
- **Naturally occurring disease in other species / breeds / veterinary relevance:** **None reported.** No OMIA entry or spontaneous animal disease is described; no VBO breed association. The disorder is known only in humans; animal involvement is experimental (see §15).
- **Comparative biology / evolutionary conservation:** The affected residues (Arg267, Arg301) are **fully conserved**, and the human p.Arg267His and p.Arg301Gly variants correspond to zebrafish **p.Arg105His** and **p.Arg139Gly**, respectively — a conservation that enabled functional modeling. The yeast Clf1p data (repeat-2 deletion inhibits splicing) underscore conserved importance of the same TPR region for splicing (PMC12256911).
- **Transmission / zoonotic potential:** **Not applicable** (genetic developmental disorder).

---

## 15. Model Organisms

The functional validation of MGCH relied chiefly on **zebrafish** plus **human cell-based** systems (PMID 40857589; PMC12256911):

- **Zebrafish (*Danio rerio*):** **mRNA over-expression / variant-modeling** (not a stable knockout). Injection of mutant *crnkl1* mRNA (p.Arg105His ≈ human Arg267His; p.Arg139Gly ≈ human Arg301Gly) produced, at 24 hpf, a developmental phenotype (ventralization, **minimal brain and eye development**) in **41% (Arg105His)** and **47% (Arg139Gly)** of embryos vs **0%** for wild-type/STOP mRNA; **EdU+ proliferating cells fell from 85% to ~30–35%**; **activated caspase-3 rose to ~38–40%** (vs minimal in WT; p < 0.0001); **p53 staining was "striking."** Zebrafish RNA-seq (WT vs Arg105His, 24 hpf): ~4,614 genes down / ~4,715 up, with downregulation of nervous-system development, axon guidance, RNA/rRNA processing and Rho/Rac1/Cdc42 GTPase signaling. **Phenotype recapitulation:** strongly recapitulates the **impaired brain growth / microcephaly-like** phenotype and the proposed proliferation–apoptosis mechanism. **Limitation:** an acute mRNA-injection (not a germline model); splicing analysis was "not robust enough for interpretation" owing to read depth.
- **Human cell models:**
  - **Patient dermal fibroblasts** (P4, P5; p.Arg267His) — mutant allele expressed; *CRNKL1* mRNA unchanged; only a mild RNA-seq signature (~93 down / 25 up). **Limitation:** mild cellular phenotype, no robust antibody for protein quantification.
  - **HeLa siRNA knockdown** (~80% knockdown) — large transcriptome shift (~2,632 down / ~2,521 up), up-regulation of nearly all spliceosomal transcripts, increased **intron retention**; models **loss of function** rather than the patient allele specifically.
  - **HEK293FT FLAG-CRNKL1 over-expression** — showed "no obvious reduction in steady-state protein levels," informing the dominant-negative (not degradation) interpretation.
- **Mouse/rat:** orthologs exist (**MGI:1914127**; RGD) but **no published *Crnkl1* disease model** for this disorder was found. **Resources:** MGI (mouse), RGD (rat), ZFIN (zebrafish) curate the orthologs.
- **Data/resources:** model transcriptomic data deposited at **NCBI GEO GSE294226 and GSE294227** ([OmicsDI](https://www.omicsdi.org/dataset/geo/GSE294226)).

---

## Evidence summary & key citations

**Primary (human clinical + functional), landmark/defining paper:**
- Ray Das S, … Bicknell LS. "Recurrent de novo variants in the spliceosomal factor CRNKL1 are associated with severe microcephaly and pontocerebellar hypoplasia with seizures." *Am J Hum Genet* 2025;112(7):1722–1732. **PMID 40857589**; **DOI 10.1016/j.ajhg.2025.05.013**; **PMC12256911**. ([cell.com](https://www.cell.com/ajhg/fulltext/S0002-9297(25)00211-3); [PMC](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC12256911/))

**Database / identifier sources:**
- OMIM #621436 (phenotype) and *610952 (*CRNKL1* gene) — [omim.org/entry/621436](https://omim.org/entry/621436); [omim.org/entry/610952](https://www.ncbi.nlm.nih.gov/omim/610952). *(Pages not directly retrievable this session; content via indexed summary.)*
- Gene identifiers (HGNC:15762; NCBI 51340; Ensembl ENSG00000101343; UniProt Q9BZJ0; 20p11.23) — [Atlas of Genetics and Oncology](https://atlasgeneticsoncology.org/gene/54239/welcome); [GeneCards](https://www.genecards.org/card/CRNKL1).
- GenCC gene–disease validity (Moderate, AD) — [thegencc.org/genes/HGNC:15762](https://thegencc.org/genes/HGNC:15762).
- Diagnostic panels — [PanelApp Australia #72](https://panelapp-aus.org/panels/72/gene/CRNKL1/); [#18](https://panelapp-aus.org/panels/18/gene/CRNKL1/).
- Model-organism orthologs — [MGI:1914127](https://www.informatics.jax.org/marker/MGI:1914127); [ZFIN crnkl1](https://zfin.org/ZDB-GENE-040426-694); [RGD](https://rgd.mcw.edu/rgdweb/report/gene/main.html?id=620507).
- GEO data — [OmicsDI GSE294226](https://www.omicsdi.org/dataset/geo/GSE294226).
- Comparator spliceosome disorders — [RNU4-2, PMC11338827](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC11338827/); [U4/U5 snRNA, medRxiv](https://www.medrxiv.org/content/10.1101/2024.10.07.24314689.full.pdf); [SF3B1, PMC12902031](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC12902031/).

**Confirmed ontology terms used (looked up this session):** HGNC:15762 (CRNKL1); HP:0000252 (Microcephaly); HP:0000253 (Progressive microcephaly); GO:0000398 (mRNA splicing, via spliceosome). Other candidate HPO/GO/CL/UBERON/NCBITaxon/NCIT terms (e.g., for pontocerebellar hypoplasia, lissencephaly, seizures, neural progenitor cells, cerebellum/pons, spliceosomal complex, affected species, interventions) were **not asserted** because I did not verify their identifiers in this session — per the report's requirement to cite only looked-up identifiers.

**Overall evidence maturity:** This is a **single-cohort, 2025-defined disorder (n=10)** with supportive zebrafish and cell-model functional data. Confidence is high for the **gene–disease association and core phenotype**; the **dominant-negative mechanism is explicitly stated as speculative** by the authors; and **treatment, prevention, epidemiology (rates), long-term natural history, and veterinary/naturally-occurring disease data are essentially absent.**

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 7 |
| Resolved | 7 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 1 |
| Quoted claims found in source | 0 |
| Quoted claims **not** found in source | 1 |
| References weighed for topical relevance | 7 |
| On topic | 7 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMC:PMC12256911` *(abstract only)*: "RNA processing and cell-cycle checkpoints"
  - closest text in source: "RNA sequencing analysis of injected zebrafish embryos showed broad transcriptomic changes, with altered expression of neuronal and cell cycle genes"

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 7 |
| Resolved | 4 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 2 |
| Terms whose name was checked | 3 |
| Terms named correctly | 2 |
| Terms named as a **different** term | 0 |
| Terms whose name is worth a second look | 1 |

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `GO:0000398` (7 mentions) - the report calls it "pre-mRNA splicing via the spliceosome", "mRNA splicing, via spliceosome"; GO calls it **mRNA splicing, via spliceosome**

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `GO:0000398` - called "pre-mRNA splicing via the spliceosome", "mRNA splicing, via spliceosome"
- `MGI:1914127` - called "Crnkl1", "Model-organism orthologs"

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `OMIM:621436` (1 mention)
- `MGI:1914127` (7 mentions), reported as "Crnkl1", "Model-organism orthologs"

4 of 7 terms resolved to a current term; the rest could not be looked up either way.