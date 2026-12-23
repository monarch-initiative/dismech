---
provider: claude_code
model: claude-haiku-5-5, claude-opus-4-8
cached: false
start_time: '2026-12-23T19:48:27.289741'
end_time: '2026-12-23T19:56:55.192905'
duration_seconds: 507.9
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: MHC Class I Deficiency 1
  mondo_id: MONDO:0971006
  category: Mendelian
  causal_genes: TAP1
  omim_id: OMIM:604571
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
  web_search_requests: 6
  num_turns: 25
  total_cost_usd: 1.898219535
  session_id: 9cc16a1f-6bff-44e4-88e0-f166936a5f98
  stop_reason: end_turn
  permission_denials: 4
  denied_tools:
  - Bash
  - Read
  tool_calls: 90
  retrieval_calls: 86
  assistant_text_blocks: 10
citation_count: 4
reference_validation:
  total_references: 25
  verified: 21
  not_found: 4
  unverifiable: 0
  confabulation_rate: 0.16
  quotes_checked: 2
  quotes_valid: 1
  quotes_unsupported: 1
  unsupported_quote_references:
  - PMID:41298860
  relevance_assessed: 21
  on_topic: 11
  off_topic: 1
  off_topic_references:
  - PMID:40885191
  unresolved_references:
  - DOI:10.1007/s00405-008-0610-3
  - DOI:10.1002/art.23675
  - DOI:10.1016/j.jdcr.2024.05.042
  - DOI:10.1016/j.immuni.2025.08.003
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 33
  verified: 32
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** MHC Class I Deficiency 1
- **MONDO ID:** MONDO:0971006 (if available)
- **Causal gene(s):** TAP1
- **OMIM:** OMIM:604571
- **Synonyms:** not recorded
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **MHC Class I Deficiency 1** covering all of the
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

I'll research this disease now. Let me start by retrieving sources on MHC Class I Deficiency 1 (TAP1-related).

Let me fetch the key review and case report sources, plus OMIM and HPO.

Let me check the proxy README for fetch workarounds and try alternate sources.

Let me gather primary literature details via search and try Europe PMC (often not blocked).

Let me try the Europe PMC REST API via curl (different host, usually allowed).

curl needs approval I can't grant here. Let me use the web-fetch agent for the EBI Europe PMC API and other NCBI resources (which worked for MedGen).

Europe PMC API works well. Let me pull verbatim abstracts for the key papers via PubMed eutils (XML API) and Europe PMC.

I have strong coverage. Let me get short verbatim quotes, specific variants, and HPO term IDs in a final round.

EBI hosts work. Let me get verified ontology IDs via the EBI Ontology Lookup Service.

I now have comprehensive, well-sourced material and verified ontology IDs. Writing the report inline.

---

# Comprehensive Research Report: MHC Class I Deficiency 1 (TAP1 Deficiency / Bare Lymphocyte Syndrome Type I)

**Interpretation note:** This report concerns **MHC class I deficiency 1** (`MONDO:0971006`, OMIM 604571), the autosomal recessive immunodeficiency caused by biallelic loss-of-function variants in the **TAP1** gene (`HGNC:43`; NCBI Gene 6890), encoding subunit 1 of the Transporter associated with Antigen Processing. It is the TAP1-specific form of "bare lymphocyte syndrome type I" / "HLA class I deficiency," and must be distinguished from the allied forms caused by other genes: MHC1D2/TAP2 (OMIM 620813; `MONDO:0971011`), MHC1D3/TAPBP (OMIM 620814; `MONDO:0971012`), and MHC1D4/B2M (OMIM 241600). Because much of the classic literature studied "TAP deficiency syndrome" as a clinical entity in which TAP1 and TAP2 patients are phenotypically identical, some clinical/mechanistic evidence below is drawn from mixed TAP1/TAP2 cohorts; this is flagged where relevant.

A recurring limitation: several primary sources (OMIM, MedlinePlus, rupress/JHI, Europe PMC HTML, PMC full text, and the HPO/Monarch APIs) were not retrievable through the available fetch proxy in this session. Where a section could not be grounded in retrieved text, it is marked **[Not retrieved]** rather than filled from memory. Clinical/genetic facts below are grounded in NCBI MedGen (which reproduces OMIM text), PubMed abstracts via the NCBI E-utilities API, and the EBI OLS ontology service.

---

## 1. Disease Information

**Overview.** Per the OMIM text reproduced by NCBI MedGen (UID 346868, concept C1858266; https://www.ncbi.nlm.nih.gov/medgen/346868): *"MHC class I deficiency-1 (MHC1D1) is an autosomal recessive immunologic disorder characterized by the onset of recurrent and chronic bacterial sinobronchial infections in the first or second decades of life."* Affected cells show decreased or absent surface expression of HLA class I molecules (HLA-A, -B, -C), which gives the disorder its historical name, bare lymphocyte syndrome type I (BLS I). The disease is one of the inborn errors of immunity affecting the MHC class I antigen-presentation pathway (review: Gadola et al., *J Hum Immun* 2025, PMID 42169988), which "manifest as chronic respiratory infections, granulomatous skin lesions, and related severe symptoms."

**Key identifiers (all verified in this session):**
- **MONDO:** `MONDO:0971006` (MHC class I deficiency 1) — verified via EBI OLS
- **OMIM:** 604571
- **MedGen:** UID 346868 / CUI C1858266
- **SNOMED CT:** 725136003 (from MedGen)
- **Gene:** TAP1 — `HGNC:43`, NCBI Gene 6890, cytogenetic location **6p21.32** (MedGen)
- **Broader MONDO grouping:** `MONDO:0011476` (MHC class I deficiency)
- **ICD-10/ICD-11, MeSH, Orphanet:** **[Not retrieved]** — specific codes could not be confirmed from a primary source this session (MedlinePlus and Orphanet were proxy-blocked).

**Synonyms / alternative names** (MedGen): BARE LYMPHOCYTE SYNDROME, TYPE I; BLS, TYPE I; HLA CLASS I DEFICIENCY, 1; MHC class I deficiency 1. The literature also uses "TAP deficiency syndrome" and "TAP1 deficiency."

**Nature of information source.** The knowledge base is derived from aggregated disease-level resources (OMIM/MedGen, HPO-style clinical synopsis) **plus** individual-patient case reports and small case series — TAP1 deficiency is very rare, so most clinical knowledge is case-level EHR/clinical-report data synthesized in scoping reviews (e.g., Ponsford et al. 2025, PMID 41298860).

---

## 2. Etiology

**Primary cause (genetic).** Biallelic (homozygous or compound heterozygous) loss-of-function variants in **TAP1**. de la Salle et al. (1999, *J Clin Invest*, PMID 10074495, DOI 10.1172/JCI5687) established the entity, titled *"HLA class I deficiencies due to mutations in subunit 1 of the peptide transporter TAP1."* They noted prior cases were TAP2: *"Three cases of HLA class I deficiency have previously been shown to … result from the absence of a functional TAP2 subunit,"* then *"found these patients to be TAP1-deficient."* The earliest recognized inherited TAP deficiency was reported by de la Salle et al. (1994, *Science*, PMID 7517574): *"An inherited human deficiency in the TAP transporter was identified in two siblings"* (the 1994 abstract did not specify the subunit).

**Genetic risk factors.**
- Causal: homozygous/compound-heterozygous LOF variants in TAP1 (nonsense/stop-gain, frameshift, splice). Example: Villa-Forte et al. 2008 (PMID 18668571) — a novel variant *"results in a stop codon in the catalytic domain of TAP1."* Bermejo-Olivera et al. 2026 (PMID 41954665) report a *"homozygous … nonsense mutation in TAP1."*
- **Consanguinity** is a contributing factor given autosomal recessive inheritance, although Ponsford et al. (2025, PMID 41298860) report that *"consanguinity"* (together with abnormal CD8 count) *"offered low sensitivity for MHC I deficiency (~ 50%)"* — i.e., many patients are not consanguineous.
- Modifier genes: **[Not retrieved]** — no specific modifier loci identified in retrieved sources.

**Environmental / infectious contributing factors.** The disease is monogenic, but infections both reveal and drive it: recurrent bacterial sinopulmonary infection is the core clinical feature, and **rubella virus** (wild-type or vaccine-derived) is a demonstrated driver of the characteristic cutaneous granulomas. Ponsford et al. 2025 (PMID 41298860): *"rubella virus (RuV) infection was a likely driver of the associated inflammation"* and *"diagnosis should prompt testing for RuV."* A dedicated serology study exists (Luciani et al. 2025, *J Hum Immun*, DOI 10.70962/jhi.20250103). Severe herpesvirus infections and EBV-driven lymphoma are later complications (Gadola 2025, PMID 42169988; Bermejo-Olivera 2026, PMID 41954665).

**Protective factors / gene–environment interaction:** No protective alleles were identified in retrieved sources. The principal gene–environment interaction is that loss of MHC-I antigen presentation permits persistent viral antigen (notably rubella) in tissue, triggering autoinflammatory granuloma — **[direct mechanistic GxE data beyond this association not retrieved]**.

---

## 3. Phenotypes

Phenotypes below combine the OMIM/MedGen clinical synopsis (https://www.ncbi.nlm.nih.gov/medgen/346868) with case-report/review evidence. HPO identifiers were verified via EBI OLS this session.

| Phenotype | Type | Notes on onset/severity/frequency | Suggested HPO term |
|---|---|---|---|
| Bronchiectasis | Clinical sign / structural | "childhood-onset bronchiectasis… common" (Ponsford 2025, PMID 41298860); progressive | `HP:0002110` (Bronchiectasis) |
| Chronic/recurrent sinopulmonary bacterial infection | Symptom/sign | Onset 1st–2nd decade; chronic, progressive (MedGen/OMIM) | `HP:0002718` (Recurrent bacterial infections); `HP:0002205` (Recurrent respiratory infections) |
| Chronic sinusitis / pansinusitis | Clinical sign | Frequent; nasal sinus involvement (MedGen; Villa-Forte 2008 "severe pansinusitis") | `HP:0011109` (Chronic sinusitis) |
| Nasal polyposis | Physical manifestation | "Polyp of nasal cavity" listed in synopsis (MedGen) | `HP:0100582` (Nasal polyposis) |
| Chronic otitis media | Clinical sign | Listed in synopsis (MedGen); Caversaccio 2008 (PMID 18283480) | `HP:0000389` (Chronic otitis media) |
| Conductive hearing impairment | Lab/functional | Caversaccio 2008 (PMID 18283480) | `HP:0000405` (Conductive hearing impairment) |
| Chronic necrotizing granulomatous skin lesions / skin ulcers | Physical manifestation | "chronic necrotizing granulomatous lesions… may be severe, may develop later" (MedGen); ulcers on face/arms/legs, often adolescence/young adulthood; Ponsford 2025 index case "7-year history of localized skin ulceration" | `HP:0200042` (Skin ulcer); `HP:6000070` (Cutaneous granuloma) |
| Granulomatous lesions of nasal cavity/upper respiratory tract | Sign | MedGen | (use `HP:6000070` / respiratory HPO) |
| Vasculitis | Sign/pathology | "vasculitis is often observed in HLA class I-deficient patients" (de la Salle 1999, PMID 10074495) | `HP:0002633` (Vasculitis) |
| Decreased CD8+ T cells | Lab abnormality | Low but present CD8 αβ T cells (de la Salle 1994, PMID 7517574); abnormal CD8 count has only ~50% sensitivity (Ponsford 2025) | `HP:0005415` (Decreased total CD8+ T cell proportion) |
| Pulmonary emphysema; recurrent bronchitis; bronchiolitis/panbronchiolitis; bronchial obstruction | Signs | MedGen synopsis | (respiratory HPO terms) |

**Variable expressivity / asymptomatic individuals.** A notable feature: some patients with significant MHC-I deficiency remain largely asymptomatic. Ponsford 2025 (PMID 41298860): *"at least four individuals reaching adulthood without clinical symptoms."* OMIM/MedGen also note some patients are asymptomatic. Severity is therefore **variable**. **Systemic infections and diarrhea are not observed** (MedGen).

**Note:** The MedGen synopsis also lists "Congenital ectopic lens" under eye abnormalities; this appears anomalous relative to the OMIM narrative and is flagged as unverified/possibly a data-mapping artifact.

**Quality-of-life data (EQ-5D/SF-36/PROMIS):** **[Not retrieved]** — no formal QoL instrument data found; impact is inferred from chronic progressive lung disease, disfiguring skin ulceration, and long diagnostic delay (>decade, Ponsford 2025).

---

## 4. Genetic / Molecular Information

**Causal gene.** TAP1 (`HGNC:43`; NCBI Gene 6890; chromosome 6p21.32, within the MHC class II region). TAP1 encodes an ABC-family transmembrane transporter subunit that heterodimerizes with TAP2.

**Pathogenic variants (from retrieved case literature).**
- **Stop-gain/nonsense:** Villa-Forte 2008 (PMID 18668571): novel variant producing *"a stop codon in the catalytic domain of TAP1."* Bermejo-Olivera 2026 (PMID 41954665): *"homozygous … nonsense mutation in TAP1."*
- **Novel variants (nomenclature not in retrieved abstracts):** Samarkandy 2024 (PMID 39345282, JAAD Case Rep) describes *"novel TAP1 and TAP2 pathogenic variants"*; Wang 2024 (PMID 38680488, Front Immunol) reports a novel TAP1 variant. **Exact c./p. nomenclature was not available in retrieved abstracts** (full texts were behind access challenges).
- **Variant type/class:** predominantly loss-of-function (nonsense, and historically premature stop codons); the 2017 case report (PMID 28161407) described a novel premature stop codon in two siblings.
- **Functional consequence:** loss of function → no functional TAP1 → failure of TAP heterodimer assembly.
- **Classification:** ACMG-pathogenic LOF variants; specific ClinVar/VarSome records **[Not retrieved]**.
- **Allele frequency (gnomAD):** **[Not retrieved]**; disease is ultra-rare and alleles are private/family-specific.
- **Origin:** germline, autosomal recessive (no somatic/COSMIC relevance).

**Modifier genes / epigenetics / chromosomal abnormalities:** **[Not retrieved]** — no modifier, methylation, or cytogenetic data found for this specific entity.

**Suggested annotations:** gene `HGNC:43` (TAP1); process `GO:0046968` (peptide antigen transport); `GO:0015440` (ABC-type peptide transporter activity — best OLS match for peptide-transporting ATPase activity; treat as approximate).

---

## 5. Environmental Information

- **Infectious agents.** Chronic/recurrent bacterial respiratory infection is central (sinobronchial bacteria). **Rubella virus** (wild-type and vaccine-derived) is established as a driver of cutaneous granulomas (Ponsford 2025, PMID 41298860; Luciani 2025, DOI 10.70962/jhi.20250103; Wang 2024, PMID 38680488). **Herpesviruses** (severe infections) and **EBV** (B-cell lymphoma) are complications (Gadola 2025, PMID 42169988; Bermejo-Olivera 2026, PMID 41954665).
  - Suggested chemical/organism annotation: `NCBITaxon:9606` (Homo sapiens, host). (Rubella/EBV NCBITaxon IDs not looked up this session.)
- **Toxins / occupational / lifestyle factors:** Not causal; disease is monogenic. **[No specific environmental toxin or lifestyle data retrieved.]** Avoidance of smoking and prompt infection control are clinically relevant to lung-disease progression (inferred).

---

## 6. Mechanism / Pathophysiology

### Ordered causal chain (initiating lesion → clinical manifestation)

1. **Biallelic loss-of-function variant in TAP1** → absence of functional TAP1 protein (demonstrated; de la Salle 1999, PMID 10074495).
2. Loss of TAP1 **leads to** failure to assemble the TAP1–TAP2 heterodimeric transporter → **impaired ATP-driven translocation of cytosolic (proteasome-derived) peptides into the endoplasmic reticulum** (demonstrated; TAP is an ABC transporter using ATP — cryo-EM, Lee et al. 2025, *Immunity*, PMID 40885191: *"we determined cryo-electron microscopy structures of the human TAP heterodimer in multiple functional states"*; nucleotide-driven inward→outward transition drives peptide release into the ER).
3. Absence of ER peptide supply **results in** empty/unstable MHC class I molecules that cannot complete loading in the peptide-loading complex (TAP + tapasin + calreticulin + ERp57 + MHC I) → **MHC class I retained in the ER and degraded** (de la Salle 1999: *"This defect leads to unstable HLA class I molecules and their retention in the endoplasmic reticulum"*).
4. This **results in** markedly decreased surface HLA class I (HLA-A/-B/-C) on cells (de la Salle 1994: *"The expression on the cell surface of class I proteins was very low"*).
5. Branch A — **CD8 T-cell compartment:** low surface MHC-I **leads to** largely impaired thymic positive selection of CD8+ T cells → low peripheral naïve CD8+ T cells (Gadola 2025 review, PMID 42169988; de la Salle 1994: CD8+ αβ T cells "low but significant"). Impaired MHC-I presentation of bacterial antigens by lung macrophages (`CL:1001603`) is proposed to weaken control of respiratory bacteria → **recurrent/chronic sinobronchial infection → bronchiectasis → respiratory failure**.
6. Branch B — **NK-cell "missing self" autoreactivity:** absent MHC-I removes inhibitory ligands for NK cells. NK cells are hyporesponsive ex vivo but become **auto-aggressive upon cytokine activation** (Patil, Theresine & Zimmer 2021 review; consistent with TAP-knockout mice). Autoreactive NK cells and γδ T cells (`CL:0000798`) in blood (Moins-Teisserenc et al.) are implicated in **tissue destruction → necrotizing granulomatous skin/airway lesions and vasculitis** — clinically and histologically mimicking granulomatosis with polyangiitis (`MONDO:0012105`) (de la Salle 1999: *"vasculitis is often observed"*; Gadola 2025 warns of misdiagnosis with autoimmune disease). *This NK-/γδ-mediated tissue-damage step is mechanistically inferred from immunophenotyping and mouse models, not fully demonstrated in human lesions.*
7. Branch C — **defective viral antigen clearance:** loss of MHC-I/CD8 surveillance **permits** persistence of rubella virus in skin → chronic granulomatous ulceration (Ponsford 2025; Wang 2024), and of EBV/herpesviruses → severe infection and EBV-driven lymphoma (Bermejo-Olivera 2026). Interestingly, overall viral susceptibility is not greater than in TAP2 deficiency and TAP1 absence is "compatible with life" (de la Salle 1999), reflecting partial redundancy (residual TAP-independent peptide loading; preserved NK/γδ immunity).

### Checklist coverage
- **Molecular pathway:** MHC class I antigen processing/presentation; `GO:0019885` (antigen processing and presentation of endogenous peptide antigen via MHC class I); `GO:0046968` (peptide antigen transport).
- **Protein dysfunction:** loss of function of an ABC transporter subunit; failure of heterodimer assembly and ATP-dependent peptide translocation (`CHEBI:15422`, ATP). Downstream MHC-I misfolding/ER retention.
- **Subcellular compartment:** endoplasmic reticulum, `GO:0005783` (endoplasmic reticulum) — site of peptide loading.
- **Immune involvement:** combined immunodeficiency + autoinflammation; low CD8 T cells (`CL:0000625`), dysregulated NK cells (`CL:0000623`), autoreactive γδ T cells (`CL:0000798`).
- **Tissue-damage mechanism:** immune-mediated necrotizing granulomatous inflammation and vasculitis; chronic bacterial lung damage.
- **Omics / single-cell / CRISPR / proteomics / metabolomics:** **[Not retrieved]** for this specific entity. Cryo-EM structural data on the transporter itself: Lee 2025 (PMID 40885191).

---

## 7. Anatomical Structures Affected

- **Primary organs/systems:** respiratory system — paranasal sinuses (`UBERON:0001825`, paranasal sinus), nasal cavity, bronchi (`UBERON:0002185`, bronchus) and lungs (bronchiectasis, emphysema, panbronchiolitis); middle ear (chronic otitis media, conductive hearing loss). Skin (`UBERON:0002097`, skin of body) — ulcerating necrotizing granulomas, typically face, arms, legs.
- **Secondary involvement:** blood vessels (vasculitis); potential systemic spread of granulomatous/autoinflammatory disease; lymphoid tissue (EBV lymphoma as a complication).
- **Cell populations:** CD8+ αβ T cells (`CL:0000625`, reduced), NK cells (`CL:0000623`, dysregulated), γδ T cells (`CL:0000798`), lung macrophages (`CL:1001603`, impaired antigen presentation). All nucleated cells show reduced surface HLA class I.
- **Subcellular:** endoplasmic reticulum (`GO:0005783`).
- **Lateralization:** skin and sinopulmonary disease are typically bilateral/multifocal (inferred from case descriptions; no formal laterality data retrieved).

---

## 8. Temporal Development

- **Onset:** recurrent/chronic bacterial sinobronchial infections typically begin in the **first or second decade of life** (OMIM/MedGen). Granulomatous skin lesions and ulcers tend to **develop later**, often in adolescence/young adulthood (MedGen; Ponsford 2025 index case had a 7-year ulceration history at age 32). Onset pattern: **insidious/chronic**.
- **Progression:** slow but **progressive**; recurrent bacterial infection causes cumulative lung damage (bronchiectasis → respiratory failure). Natural-history scoping data: 1,184 patient-years across 45 individuals (Ponsford 2025).
- **Course:** chronic, lifelong. Highly **variable** — ranging from asymptomatic adults to fatal respiratory disease.
- **Critical window for intervention:** early diagnosis and aggressive infection control before established bronchiectasis; Ponsford 2025 emphasizes that **diagnostic delay frequently exceeds a decade**, a missed opportunity.
- **Remission patterns:** skin granulomas may heal spontaneously in milder cases (noted in sibling reports); otherwise chronic. Treatment-induced remission data limited.

---

## 9. Inheritance and Population

- **Inheritance:** autosomal recessive (OMIM/MedGen; Ponsford 2025: *"Autosomal recessive mutations in TAP1, TAP2, TAPBP, or B2M"*).
- **Penetrance/expressivity:** incomplete penetrance / highly variable expressivity — asymptomatic homozygous adults are documented (Ponsford 2025; OMIM).
- **Epidemiology:** **ultra-rare.** No reliable prevalence/incidence figure exists; incidence "is not known" (per IDbase factfile). The most systematic count: **45 unique individuals from 36 reports** worldwide (Ponsford et al. 2025, PMID 41298860) — this pools all MHC-I-deficiency genes, not TAP1 alone. The 2000 review (Gadola, PMID 10931128) described 10 patients from 7 families (6 TAP1, 4 TAP2); 2000+2005 reviews together ~15 confirmed TAP-deficient patients. The condition is believed **underdiagnosed** (often misattributed to recurrent respiratory infection of unknown cause, or to Wegener's granulomatosis/GPA).
- **Consanguinity:** a contributor (AR disease) but present in only ~50% (Ponsford 2025).
- **Founder effects / carrier frequency / specific population distribution:** **[Not retrieved]** — reported patients are geographically diverse (Italian, Japanese, and others in de la Salle 1999).
- **Sex ratio / age distribution:** no robust figures; individual reports include both sexes (e.g., 20- and 32-year-old women; male EBV-lymphoma patient).

---

## 10. Diagnostics

- **Screening/first-line immunology:** **flow cytometry showing decreased or absent surface HLA class I (HLA-A/-B/-C)** on lymphocytes/monocytes is the hallmark screening test (OMIM/MedGen definition). Low CD8+ T-cell counts are supportive but **~50% sensitivity** (Ponsford 2025) — a normal CD8 count does **not** exclude the diagnosis.
  - Suggested lab HPO: `HP:0005415` (Decreased total CD8+ T cell proportion).
- **Confirmatory genetic testing:** sequencing of **TAP1** (and TAP2, TAPBP, B2M), via targeted single-gene testing, immunodeficiency gene panels, or exome/genome sequencing. de la Salle and subsequent groups confirmed defects at the molecular level; recent cases use NGS (Samarkandy 2024; Wang 2024; Bermejo-Olivera 2026). (Specific panel/GTR entries **[Not retrieved]**.)
- **Infection workup for granulomas:** test lesions for **rubella virus** (immunofluorescence/PCR/serology) — Ponsford 2025: *"diagnosis should prompt testing for RuV"*; Luciani 2025 serology.
- **Imaging / histopathology:** chest imaging for bronchiectasis; skin/sinus biopsy shows necrotizing granulomatous inflammation (histologically mimicking GPA/Wegener's — Villa-Forte 2008, PMID 18668571; Moins-Teisserenc).
- **Differential diagnosis:** **granulomatosis with polyangiitis** (`MONDO:0012105`, Wegener's) is the key mimic — distinguished by low surface HLA-I, ANCA status, and genetics; also MHC-II deficiency (BLS II), common variable immunodeficiency, cystic fibrosis/primary ciliary dyskinesia (for bronchiectasis). Gadola 2025 explicitly warns against misdiagnosis as autoimmune disease because immunosuppression is harmful.
- **ENT-specific:** Caversaccio 2008 (PMID 18283480) notes chronic rhinosinusitis and conductive hearing loss are nonspecific and HLA-I deficiency "should be considered when routine examination has not led to a diagnosis."

---

## 11. Outcome / Prognosis

- **Mortality:** Ponsford 2025 (PMID 41298860): *"Five deaths were reported (median age 36 years), typically linked to respiratory complications."* Progressive lung damage from recurrent bacterial infection may ultimately cause respiratory failure and death (Gadola 2000, PMID 10931128).
- **Major complications:** bronchiectasis and progressive obstructive/suppurative lung disease; disfiguring necrotizing granulomatous skin ulceration; vasculitis; conductive hearing loss; **increased risk of skin cancer** and **severe herpesvirus infections** (Gadola 2025, PMID 42169988); **EBV-driven diffuse large B-cell lymphoma** (Bermejo-Olivera 2026, PMID 41954665 — rituximab-refractory, transient response to tabelecleucel).
- **Variability:** prognosis ranges from asymptomatic survival into adulthood to fatal respiratory failure. Disease course is chronic/lifelong.
- **Prognostic factors:** degree of lung damage at diagnosis; infection burden; development of malignancy or severe viral infection. Long diagnostic delay worsens outcomes (established bronchiectasis). Formal survival curves / validated prognostic biomarkers **[Not retrieved]**.

---

## 12. Treatment

**No curative pharmacotherapy is established; management is supportive and infection-focused.** Gadola 2025 (PMID 42169988) stresses *"the necessity of infection-focused treatment, given the risks associated with immunosuppressive therapy"* — immunosuppression (as would be used for GPA) is harmful here.

- **Antibacterial / supportive:** aggressive and often prophylactic antibiotics for sinopulmonary infection, airway clearance/physiotherapy for bronchiectasis. Caversaccio 2008 (PMID 18283480): *"conservative treatment is the treatment of choice for TAP-deficient patients."* (NCIT: `NCIT:C15620` Antibiotic Therapy.)
- **Immunoglobulin replacement:** used in some immunodeficiency contexts; specific efficacy in TAP1 deficiency **[not clearly established in retrieved sources]**. (NCIT: `NCIT:C62710` Immunoglobulin Therapy.)
- **Skin lesions:** topical calcineurin inhibition gave *"modest improvement"* in the rubella-driven ulcer case (Ponsford 2025). Treating underlying rubella/infection is key; avoid broad immunosuppression.
- **EBV lymphoma:** standard anti-CD20 (rituximab) may fail; EBV-specific T-cell therapy (**tabelecleucel**) gave partial/transient benefit (Bermejo-Olivera 2026, PMID 41954665). (NCIT cell-therapy term not looked up.)
- **Hematopoietic stem cell transplantation** (`NCIT:C15431`, Hematopoietic Cell Transplantation): a theoretical definitive option for the immunodeficiency, but **its use/outcomes in TAP1 deficiency were not documented in retrieved sources** — flagged as not established.
- **Gene/RNA therapy, pharmacogenomics, targeted/immuno-therapy algorithms:** **[Not retrieved]** / not applicable — no approved disease-specific therapy. No active TAP1-specific trials retrieved.

---

## 13. Prevention

- **Primary prevention:** none for the monogenic disease itself. **Genetic counseling** for autosomal recessive recurrence risk (25% per pregnancy for carrier couples); carrier/cascade testing and prenatal/preimplantation genetic testing are applicable in principle given a known familial variant. (Specific guideline documents **[Not retrieved]**.)
- **Secondary prevention:** **early diagnosis** (flow cytometry for surface HLA-I + genetics) to shorten the >decade diagnostic delay (Ponsford 2025) and start infection control before bronchiectasis becomes fixed.
- **Tertiary prevention:** prophylactic antibiotics, airway clearance, vaccination against respiratory pathogens, and surveillance for skin cancer and herpesvirus/EBV complications (implied by Gadola 2025). **Caution:** live rubella vaccine is relevant because vaccine-derived rubella can drive granulomas (Luciani 2025) — a specific prevention consideration.
- **Immunization note:** routine immunization is generally appropriate, but vaccine-derived rubella granulomas are a documented risk; individualized decisions needed. (No formal guideline retrieved.)

---

## 14. Other Species / Natural Disease

- **Taxonomy:** human disease — `NCBITaxon:9606` (Homo sapiens).
- **Orthologous genes:** mouse *Tap1*/*Tap2* orthologs exist (specific NCBI Gene IDs not looked up this session).
- **Naturally occurring disease in other species / OMIA / veterinary / zoonotic relevance:** **[Not retrieved / not applicable]** — no natural animal counterpart of TAP1 deficiency was found in retrieved sources; this is not a zoonotic or cross-species transmissible disease.

---

## 15. Model Organisms

- **TAP-knockout mice** are the principal model. Patil, Theresine & Zimmer (2021) report that human HLA-I-deficient NK cells behave like their murine counterparts — *"hypo-responsive ex vivo, auto-aggressive upon cytokine-mediated activation."*
- A spontaneous mouse strain ("eightless," few CD8+ T cells) linked to **TAP2** protein deficiency has been used to model human TAP deficiency syndrome; NK cells from TAP-deficient patients had no cytotoxic activity in functional tests (per retrieved review summaries).
- **Phenotype recapitulation:** mouse models reproduce the low-CD8 and NK "missing-self" dysregulation; they are valuable for the immunophenotype and self-tolerance questions.
- **Limitations:** mouse models do not reproduce the human bacterial sinobronchial/granulomatous and rubella-driven cutaneous phenotype well. (Detailed MGI/IMPC allele records **[Not retrieved]** this session.)

---

## Key References (retrieved this session)

- de la Salle H, et al. *Homozygous human TAP peptide transporter mutation in HLA class I deficiency.* Science 1994;265(5169):237–41. PMID 7517574, DOI 10.1126/science.7517574.
- de la Salle H, Zimmer J, et al. *HLA class I deficiencies due to mutations in subunit 1 of the peptide transporter TAP1.* J Clin Invest 1999;103(5):R9–R13. PMID 10074495, DOI 10.1172/JCI5687. https://www.jci.org/articles/view/5687
- Gadola SD, Moins-Teisserenc HT, Trowsdale J, Gross WL, Cerundolo V. *TAP deficiency syndrome.* Clin Exp Immunol 2000;121(2):173–8. PMID 10931128, DOI 10.1046/j.1365-2249.2000.01264.x.
- Caversaccio M, et al. *TAP deficiency syndrome: chronic rhinosinusitis and conductive hearing loss.* Eur Arch Otorhinolaryngol 2008;265(10):1289–92. PMID 18283480, DOI 10.1007/s00405-008-0610-3.
- Villa-Forte A, de la Salle H, et al. *HLA class I deficiency syndrome mimicking Wegener's granulomatosis.* Arthritis Rheum 2008;58(8):2579–82. PMID 18668571, DOI 10.1002/art.23675.
- Wang Q, et al. *Rubella virus-associated cutaneous granuloma in an adult with TAP1 deficiency.* Front Immunol 2024;15:1366840. PMID 38680488, DOI 10.3389/fimmu.2024.1366840.
- Samarkandy S, Khafaji R, Alshareef A. *Type I bare lymphocyte syndrome with novel TAP1 and TAP2 pathogenic variants.* JAAD Case Rep 2024;51:22–25. PMID 39345282, DOI 10.1016/j.jdcr.2024.05.042. https://www.ncbi.nlm.nih.gov/pmc/articles/PMC11437240/
- Ponsford MJ, et al. *TAP-I Deficiency Presenting With Chronic Granulomatous Rubella Virus-Driven Cutaneous Ulceration: A Case Report and Scoping Literature Review.* J Clin Immunol 2025;46(1):1. PMID 41298860, DOI 10.1007/s10875-025-01919-6.
- Gadola SD, Ardeniz Ö, Cuapio A, Zimmer J, Ljunggren HG. *Inborn errors of immunity affecting the MHC class I pathway for antigen presentation.* J Hum Immun 2025;1(2):e20250029. PMID 42169988, DOI 10.70962/jhi.20250029.
- Luciani L, et al. *Serological diagnosis of chronic skin granulomas caused by wild-type or vaccine-derived rubella virus in patients with inherited HLA class I deficiency.* J Hum Immun 2025. DOI 10.70962/jhi.20250103.
- Bermejo-Olivera FJ, et al. *First Case of TAP1 Deficiency with EBV B-Cell Lymphoma Treated with Cellular Immunotherapy.* J Clin Immunol 2026;46(1):52. PMID 41954665, DOI 10.1007/s10875-026-01997-0.
- Lee J, Manon V, Chen J. *Nucleotide-dependent conformational changes direct peptide export by the transporter associated with antigen processing.* Immunity 2025;58(9):2166–2175.e4. PMID 40885191, DOI 10.1016/j.immuni.2025.08.003.
- NCBI MedGen: https://www.ncbi.nlm.nih.gov/medgen/346868 (MHC class I deficiency 1; reproduces OMIM 604571 text).
- Ontology IDs verified via EBI OLS4 (https://www.ebi.ac.uk/ols4): MONDO:0971006, MONDO:0011476, HP:0002110, HP:0011109, HP:0002718, HP:0002205, HP:0200042, HP:0100582, HP:0000389, HP:0000405, HP:0002633, HP:6000070, HP:0005415, GO:0019885, GO:0046968, GO:0015440, GO:0005783, CL:0000625, CL:0000623, CL:0000798, CL:1001603, UBERON:0002185, UBERON:0002097, UBERON:0001825, CHEBI:15422, HGNC:43, NCBITaxon:9606, NCIT:C15431, NCIT:C15620, NCIT:C62710, MONDO:0012105.

**Summary of gaps (not retrievable this session):** exact c./p. variant nomenclature for recent cases; gnomAD allele frequencies; ICD/Orphanet/MeSH codes; formal QoL data; HPO frequency annotations from the HPO/Monarch API; detailed omics (transcriptomic/proteomic/metabolomic) and functional-genomics data; MGI/IMPC allele records; and primary veterinary/natural-disease data. These were blocked at the fetch proxy (OMIM, MedlinePlus, rupress/JHI, Europe PMC HTML, PMC full text, HPO/Monarch) and should be filled directly from those resources.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 25 |
| Resolved | 21 |
| Unresolved (possible confabulation) | 4 |
| Unverifiable | 0 |
| Quoted claims checked | 2 |
| Quoted claims found in source | 1 |
| Quoted claims **not** found in source | 1 |
| References weighed for topical relevance | 21 |
| On topic | 11 |
| Off topic | 1 |

### Unresolved references

These identifiers did not resolve to a record and may be fabricated. A lookup that failed for transport reasons is indistinguishable from one that failed because the record does not exist, so spot-check before acting on them:

- `DOI:10.1007/s00405-008-0610-3` (1 mention) - Identifier did not resolve to a record
- `DOI:10.1002/art.23675` (1 mention) - Identifier did not resolve to a record
- `DOI:10.1016/j.jdcr.2024.05.042` (1 mention) - Identifier did not resolve to a record
- `DOI:10.1016/j.immuni.2025.08.003` (1 mention) - Identifier did not resolve to a record

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

- `PMID:41298860`: "childhood-onset bronchiectasis… common"
  - Text part not found as substring: 'childhood-onset bronchiectasis… common'

### References that may not be about this subject

These identifiers resolve, so they are not fabrications, but the records they resolve to share almost none of this report's vocabulary. That is a clue and not a verdict - a paper can be relevant in ways its title and abstract do not spell out - so read them before deciding:

- `PMID:40885191` (3 mentions) - Nucleotide-dependent conformational changes direct peptide export by the transporter associated with antigen processing.
  - shared terms: class

Weighed against this report's own most characteristic terms: `disease`, `ponsford`, `deficiency`, `class`, `infection`, `tap1`, `chronic`, `skin`, `gadola`, `granulomatous`, `respiratory`, `tap2`, `cell`, `medgen`, `bacterial`, `gene`, `mhc`, `hla`, `bronchiectasis`, `recurrent`.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 33 |
| Resolved | 32 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |

32 of 33 terms resolved to a current term; the rest could not be looked up either way.