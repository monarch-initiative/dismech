---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-16T18:38:08.242324'
end_time: '2026-12-16T18:43:23.255523'
duration_seconds: 315.01
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: CARASIL Type 1
  mondo_id: MONDO:0979867
  category: Mendelian
  causal_genes: NOTCH3
  omim_id: OMIM:621295
  synonyms: CARASIL1; biallelic NOTCH3 loss-of-function small vessel disease; recessive
    early-onset arteriopathy and cavitating leukoencephalopathy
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
  web_search_requests: 3
  num_turns: 14
  total_cost_usd: 0.9119291
  session_id: 3d393c54-1b93-42e0-8be9-dc9d75ce4744
  stop_reason: end_turn
  permission_denials: 3
  denied_tools:
  - Bash
  tool_calls: 110
  retrieval_calls: 107
  assistant_text_blocks: 2
citation_count: 10
reference_validation:
  total_references: 17
  verified: 17
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 9
  quotes_valid: 7
  quotes_unsupported: 2
  unsupported_quote_references:
  - PMID:25870235
  - PMID:37688971
  relevance_assessed: 17
  on_topic: 13
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 62
  verified: 59
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 46
  labels_matching: 46
  not_configured: 2
  not_configured_terms:
  - OMIM:621295
  - DOID:0061227
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** CARASIL Type 1
- **MONDO ID:** MONDO:0979867 (if available)
- **Causal gene(s):** NOTCH3
- **OMIM:** OMIM:621295
- **Synonyms:** CARASIL1; biallelic NOTCH3 loss-of-function small vessel disease; recessive early-onset arteriopathy and cavitating leukoencephalopathy
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **CARASIL Type 1** covering all of the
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

Gathering the key primary papers (Pippucci 2015, Stellingwerff 2022, the 2024 genotype-phenotype series) and the PMIDs and ontology IDs next.

# CARASIL Type 1 (MONDO:0979867): disease report for biallelic NOTCH3 loss-of-function small vessel disease

**Scope.** This report is about **MONDO:0979867 (cerebral arteriopathy, autosomal recessive, with subcortical infarcts and leukoencephalopathy 1)**, OMIM:621295. Its causal gene is **NOTCH3**, recorded as HGNC:7883 (NOTCH3), "notch receptor 3", NCBI Gene 4854. It is a different disease from CARASIL caused by *HTRA1*, which MONDO lists as **MONDO:0010829 (cerebral arteriopathy, autosomal recessive, with subcortical infarcts and leukoencephalopathy 2)** and whose exact synonym is "CARASIL". It is also different from dominant CADASIL, **MONDO:0000914 (cerebral arteriopathy, autosomal dominant, with subcortical infarcts and leukoencephalopathy, type 1)**. I took "CARASIL1" to mean the recessive disease caused by **biallelic NOTCH3 loss-of-function (LoF)** variants. Biallelic cysteine-altering NOTCH3 missense variants cause a CADASIL-spectrum disease and are discussed only for contrast.

**How the evidence was gathered.** I could not open PubMed web pages (they returned a browser check), the OMIM 621295 entry, or Orphanet. Abstracts came from NCBI E-utilities and full texts from PMC. Where I quote an abstract, the quote is short. Frequency figures from Iruzubieta et al. 2024 come from a summary of the article's Table 1 and should be checked against the original before they go into the knowledge base.

---

## 1. Disease Information

**Overview.** CARASIL1 is an autosomal recessive cerebral small vessel disease that starts in infancy or childhood. It is caused by homozygous or compound heterozygous NOTCH3 LoF variants.
- The largest series, 26 patients with biallelic LoF variants (Iruzubieta et al., eBioMedicine 2024, PMID 39191170, https://pmc.ncbi.nlm.nih.gov/articles/PMC11400611), says such variants "lead to a neurodevelopmental disorder" with spasticity, childhood-onset stroke and "periatrial white matter volume loss resembling periventricular leukomalacia."
- The same paper says biallelic cysteine-involving missense variants "fall within CADASIL spectrum phenotype."
- The same paper says "monoallelic carriers of loss-of-function variants are predominantly asymptomatic."

**Identifiers**

| Resource | Identifier | Source |
|---|---|---|
| MONDO | MONDO:0979867 (cerebral arteriopathy, autosomal recessive, with subcortical infarcts and leukoencephalopathy 1) | OLS4 lookup |
| OMIM | 621295 | MGI disease page https://www.informatics.jax.org/disease/OMIM:621295 ; PanelApp https://panelapp.genomicsengland.co.uk/panels/1311/gene/NOTCH3/ |
| Disease Ontology | DOID:0061227 | MGI page (above) |
| Gene | HGNC:7883 (NOTCH3); Entrez 4854; Ensembl ENSG00000074181 | HGNC REST |
| Orphanet, ICD-10, ICD-11, MeSH | Not retrieved. A specific code may not exist yet. | — |

**Synonyms.**
- Names in the sources: "autosomal recessive cerebral arteriopathy with subcortical infarcts and leukoencephalopathy 1" (MGI) and "Cerebral arteriopathy, autosomal recessive, with subcortical infarcts and leukoencephalopathy 1" (PanelApp).
- Names from the literature: "recessive early-onset arteriopathy and cavitating leukoencephalopathy" (PMID 25870235), "early-onset vascular leukoencephalopathy" (PMID 35026854), "autosomal recessive NOTCH3-related leukodystrophy" (PMID 37688971) and "familial Sneddon syndrome with pediatric stroke" (PMID 32980981).
- NCBI Gene lists CARASIL1 as an alias of NOTCH3.

**Status in curated resources.**
- PanelApp changed NOTCH3's inheritance mode to "BOTH monoallelic and biallelic" on 11 Dec 2026, citing PMID 39191170.
- PanelApp's "mode of pathogenicity" field still says LoF variants do not cause the phenotype. This is an internal inconsistency on the page.

**Data source type.** All the evidence is aggregated from case reports and case series. No EHR or registry data was found.

---

## 2. Etiology

**Cause**
- Germline biallelic LoF variants in NOTCH3 on chromosome 19p13 (MGI definition).
- The variants are nonsense, frameshift and splice-site changes. One cysteine-sparing intracellular missense variant has been seen in trans with a frameshift (PMID 39191170).
- In the first patient, the null allele "abolish[ed] NOTCH3 expression" through mRNA decay (Pippucci et al., EMBO Mol Med 2015, PMID 25870235, https://pmc.ncbi.nlm.nih.gov/articles/PMC4459822).

**Genetic risk factors**
- Parental consanguinity is the main risk factor. Consanguineous families were reported in PMIDs 25870235 (Italy), 32980981 (Sneddon family), 38824264 (Iran) and 41196431 (Morocco).
- Allele frequency: gnomAD contains 306 NOTCH3 LoF variants, an aggregate allele frequency of about 0.6 per 1,000 (van Asbeck et al., Neurology 2025, PMID 40882175).
  - My own inference from Hardy–Weinberg, not a published figure: about 0.12% of people carry one LoF allele, and roughly 1 in 3 million would be biallelic if mating were random.

**Heterozygous carriers**
- Heterozygous LoF variants are not fully benign.
- The van Asbeck study looked at UK Biobank (n=102) and a clinical cohort (n=69). It found white matter hyperintensities (WMH) in 28 of 32 (88%), lacunes in 12 of 32 (38%) and stroke in 11 of 69 (15%).
- Its conclusion was that the carrier phenotype "remains subclinical in most cases but may be exacerbated by cardiovascular risk factors and aging" (PMID 40882175).

**Environmental and protective factors.** None have been described for the biallelic disease.

**Gene–environment interaction.** None has been studied in biallelic patients. In heterozygous carriers, cardiovascular risk factors and age are proposed modifiers (PMID 40882175).

---

## 3. Phenotypes

Frequencies are for biallelic LoF patients (n≈23–26) from Iruzubieta 2024 (PMID 39191170), taken from a summary of Table 1.

| Phenotype | HPO term | Frequency | Onset, course and notes |
|---|---|---|---|
| Developmental delay | HP:0001263 (Global developmental delay) | 92% (24/26) | Presents at 9–14 months in PMID 35026854 |
| Intellectual disability | HP:0001249 (Intellectual disability) | 80% (20/25), mostly severe | Lifelong |
| Spasticity, or spastic tetraparesis | HP:0001257 (Spasticity); HP:0001285 (Spastic tetraparesis) | 76% (19/25) | Spastic tetraparesis in a 12-year-old (PMID 41196431); "later pyramidal signs" (PMID 37688971) |
| Stroke, childhood-onset | HP:0001297 (Stroke); HP:0032325 (Lacunar stroke) | 48% (12/25) | Pediatric stroke (PMID 32980981); multiple lacunar infarcts (PMID 25870235) |
| Seizures or epilepsy | HP:0001250 (Seizure) | 40% (10/25) | PMIDs 35026854, 37688971, 38824264, 41196431 |
| Leukoencephalopathy | HP:0002352 (Leukoencephalopathy) | 100% (24/24) | Defining MRI feature |
| Periventricular, periatrial volume loss | HP:0006970 (Periventricular leukomalacia) — resembles it, not true perinatal PVL | 78% (18/23) | Distinguishes the disease from CADASIL |
| Enlarged lateral ventricles | HP:0002119 (Ventriculomegaly) | 87% (20/23) | — |
| Hemorrhage or calcification | HP:0002170 (Intracranial hemorrhage); HP:0002514 (Cerebral calcification) | 68% (13/19) | Microbleeds and microcalcifications (PMID 35026854) |
| Livedo reticularis or racemosa (Sneddon-like) | HP:0033505 (Livedo reticularis) | 4/23 (any skin finding 7/23, 30%) | PMIDs 25870235, 32980981, 38824264 |
| Intracranial aneurysm | HP:0004944 (Dilatation of the cerebral artery) | Rare (1 in the series) | Two saccular MCA aneurysms of 4 and 2.5 mm (PMID 25870235) |
| Thin corpus callosum, cerebellar or brainstem atrophy | HP:0033725 (Thin corpus callosum); HP:0001272 (Cerebellar atrophy) | Brainstem involvement 38% | PMID 25870235 |
| Ataxia, cognitive decline | — (no HPO terms looked up) | Case report | PMID 38824264 |
| Eye misalignment, visual impairment | — (no HPO terms looked up) | Case report | PMID 37688971 |
| Aphasia, dysphagia, nocturnal hypoventilation, polycythemia | HP:0002381 (Aphasia); HP:0002015 (Dysphagia); HP:0001901 (Polycythemia) | Single adult case | Late stage, PMID 25870235 |
| Headache or migraine (heterozygous parents) | HP:0002315 (Headache); HP:0002076 (Migraine) | 14% of carrier parents | PMID 39191170 |

**Onset.** Mean onset is 28 months, ranging from congenital to 17 years (PMID 39191170, summary). Relevant HPO terms are HP:0003593 (Infantile onset) and HP:0011463 (Childhood onset).

**Quality of life.** No formal measures such as EQ-5D or SF-36 have been published. The adult case became wheelchair-dependent, aphasic and dysphagic and needed CPAP (PMID 25870235), which shows severe disability.

---

## 4. Genetic and Molecular Information

**Gene.** NOTCH3 is recorded as HGNC:7883 (NOTCH3) at 19p13 and encodes the transmembrane receptor Notch receptor 3. The reference transcript is NM_000435.3.

**Reported biallelic LoF variants** (germline, homozygous unless stated)

| Variant | Type | Population | Source |
|---|---|---|---|
| c.2898C>A, p.(Cys966*) | Nonsense; mRNA decay shown | Italian, consanguineous | PMID 25870235 |
| p.(Arg735Ter) | Nonsense, EGF repeat 19 | Consanguineous Sneddon family | PMID 32980981 |
| c.2203C>T, p.(Arg735Ter) | Nonsense | Omani siblings | PMID 37688971 |
| c.2984delC | Frameshift | Iranian, consanguineous | PMID 38824264 |
| c.2985_2991del, p.(Gln996ArgfsTer274) | Frameshift | Moroccan, consanguineous | PMID 41196431 |
| Biallelic cysteine-sparing variants in exons 1, 32 and 33 | Interpreted as LoF | 2 families | PMID 35026854 |
| 14 distinct alleles: 1 splice, 4 stop-gain, 8 frameshift, 1 missense in trans | Mixed LoF | 15 families | PMID 39191170 |

**Notes on the variants**
- **Classification:** ClinVar and ACMG classifications were not retrieved.
- **Origin:** all variants are germline. No somatic disease is known.
- **Functional effect:** loss of function. Truncating variants in exon 33 downstream of the ankyrin (ANK) domain are a separate gain-of-function disorder, lateral meningocele syndrome, MONDO:0007537 (lateral meningocele syndrome) (PMID 39191170). Exon 33 truncations should therefore not be assumed to cause CARASIL1.
- **Allelic disorders:** the same gene causes CADASIL, MONDO:0000914, through cysteine-altering missense variants. CARASIL1, CADASIL and lateral meningocele syndrome are allelic. Iruzubieta et al. propose "a NOTCH3-SVD classification depending on dosage and variant type."
- **Modifier genes:** none identified.
- **Epigenetics and chromosomal abnormalities:** none reported. The first proband's variant lay within a 7.9 Mb autozygous region (PMID 25870235).

---

## 5. Environmental Information

No environmental, lifestyle or infectious causes are known. Vascular risk factors and aging may make heterozygous carriers worse (PMID 40882175). It is plausible, but untested, that the same applies to biallelic patients. No infectious agent is involved.

---

## 6. Mechanism and Pathophysiology

**Causal chain**
1. A biallelic NOTCH3 truncating or frameshift variant **leads to** nonsense-mediated decay of the mutant mRNA and absence of NOTCH3 protein. Shown in patient tissue: proband mRNA was "dramatically reduced", with allele-specific decay (PMID 25870235).
2. Absent NOTCH3 **results in** impaired Notch signalling in vascular smooth muscle cells (VSMCs), CL:0000359 (vascular associated smooth muscle cell), and probably pericytes, CL:0000669 (pericyte).
   - Pippucci et al. found that HES1, HEY1 and HEYL were *not* reduced in muscle.
   - TBX2, KCNA5, NRIP2 and CDH6 were reduced and TIMP4 was increased (PMID 25870235).
3. Loss of signalling **results in** failed arterial specification and postnatal maturation of VSMCs.
   - In mice, "Notch3 is required for arterial identity and maturation of vascular smooth muscle cells" (Domenga et al., Genes Dev 2004, PMID 15545631).
   - Extending this to humans is an inference.
4. Immature or degenerating mural cells **lead to** reduced myogenic tone and poor regulation of cerebral resistance arteries, including impaired vasoreactivity.
   - Mouse evidence includes "a dramatic reduction in pressure-induced myogenic tone" (PMID 18818417).
   - Reduced RhoA activity and myosin light chain phosphorylation (PMID 18818417).
   - Impaired calcium entry with Cacna1h down-regulated in renal arterioles (PMID 36555708).
   - In humans, KCNA5 (a potassium channel that regulates arterial tone) is reduced (PMID 25870235).
5. Structural arteriopathy follows.
   - Patient biopsies show VSMC degeneration and multilayered basement membrane, GO:0005604 (basement membrane), without granular osmiophilic material (GOM) (PMID 25870235; no GOM in 3 skin biopsies in PMID 39191170).
   - Muscle small vessels have thickened walls.
   - The aneurysms and stenoses seen in some patients suggest arterial wall fragility (inferred).
6. Chronic hypoperfusion and ischemia of the deep white matter during brain development **leads to** leukoencephalopathy with periatrial volume loss that looks like PVL, cavitation, lacunes and microbleeds or calcification (PMIDs 39191170, 25870235, 35026854).
   - Hypoperfusion as the cause is inferred. Perfusion has not been measured in patients.
   - **Branch A, developing brain:** injury during infancy **leads to** developmental delay, intellectual disability, spastic tetraparesis and epilepsy.
   - **Branch B, any age:** thrombotic or occlusive events **lead to** childhood stroke. Skin vessels are also involved, producing livedo reticularis or a Sneddon-like picture.

**How this differs from CADASIL.** CARASIL1 is a dosage-loss disease. CADASIL involves NOTCH3 extracellular domain aggregation and GOM. The CADASIL review by Mizuno et al. (PMID 32457593) discusses gain versus loss of signalling for atypical, null and homozygous variants.

**Suggested GO terms**
- GO:0007219 (Notch signaling pathway)
- GO:0035886 (vascular associated smooth muscle cell differentiation)
- GO:0060840 (artery development)
- GO:0097746 (blood vessel diameter maintenance)
- GO:0005886 (plasma membrane), where the receptor is located
- GO:0031012 (extracellular matrix)

**Suggested CL terms**
- CL:0000359 (vascular associated smooth muscle cell)
- CL:0000669 (pericyte)
- CL:2000043 (brain pericyte)
- CL:0000115 (endothelial cell): in mice, NOTCH3 is not required for endothelial arterial specification (PMID 15545631)
- CL:0000128 (oligodendrocyte): a likely secondary target of white matter injury (inferred)

**Omics.** The only molecular profiling is a targeted RT-qPCR panel in the first proband (PMID 25870235). No transcriptomic, proteomic, single-cell or CRISPR-screen data were found.

---

## 7. Anatomical Structures Affected

**Primary**
- UBERON:0000955 (brain)
- UBERON:0002437 (cerebral hemisphere white matter), particularly periventricular and periatrial regions, with the U-fibres spared
- Small cerebral arteries and arterioles: UBERON:0001637 (artery), UBERON:0001980 (arteriole)

**Other affected regions**
- UBERON:0002285 (telencephalic ventricle), enlarged
- UBERON:0002420 (basal ganglion), with lacunes
- UBERON:0000988 (pons), with infarcts
- Thalamus, cerebellum and corpus callosum (PMID 25870235)

**Systemic**
- UBERON:0002097 (skin of body): livedo, with VSMC degeneration on electron microscopy
- UBERON:0001134 (skeletal muscle tissue): thickened small-vessel walls

**Spared**
- The anterior temporal lobes are spared (PMIDs 35026854, 38824264), which is a key difference from CADASIL.

**Laterality.** Bilateral and diffuse (PMID 41196431: "bilateral periventricular white matter abnormalities").

---

## 8. Temporal Development

- **Onset:** infancy to early childhood. The mean is 28 months and the range runs from congenital to 17 years (PMID 39191170). Onset is gradual, as developmental delay, or sudden, as seizures or stroke.
- **Course:** chronic and progressive, with stroke-like episodes added on top.
  - One proband progressed from childhood onset to severe disability by his twenties (PMID 25870235).
  - In another report, pyramidal signs appeared later (PMID 37688971).
- **Stages:** no formal staging exists.
- **Remission:** none reported.
- **Critical window:** early childhood, when white matter is developing. This is inferred from the PVL-like pattern.

---

## 9. Inheritance and Population

- **Inheritance:** HP:0000007 (Autosomal recessive inheritance).
- **Epidemiology:** prevalence and incidence are unknown. The condition is extremely rare: about 26 published and unpublished LoF patients in the 2024 series, plus later case reports (PMIDs 38824264, 41196431).
- **Penetrance and expressivity:** biallelic LoF appears fully penetrant, but severity varies.
  - Some patients have a severe neurodevelopmental disorder.
  - Others present later with ataxia, cognitive decline and livedo (PMID 38824264).
  - Carriers show reduced, age-dependent subclinical small vessel disease (PMID 40882175). The heterozygous parents in PMID 25870235 had mild white matter changes on MRI.
- **Anticipation and germline mosaicism:** neither reported.
- **Consanguinity:** frequent, seen in most of the families reported.
- **Founder effects:** p.Arg735Ter recurs in a Sneddon family and in an Omani family. Whether a founder effect explains this has not been established.
- **Geography:** cases reported from Italy, Oman, Iran and Morocco, and from Dutch and international cohorts.
- **Sex ratio:** not determined.
- **Carrier frequency:** about 1 in 800, derived from the gnomAD LoF allele frequency (PMID 40882175).

---

## 10. Diagnostics

**MRI**
- Diffuse leukoencephalopathy with a "sunburst" pattern of perivascular extension (100%).
- Periatrial volume loss resembling PVL.
- Ventriculomegaly, lacunes, microbleeds and calcifications.
- Anterior temporal poles spared (PMIDs 39191170, 35026854).
- Cavitation was described in the first case (PMID 25870235).
- MR or CT angiography can detect aneurysms and stenoses.

**Biopsy**
- Skin or muscle electron microscopy shows VSMC degeneration and multilayered basement membrane, with **no GOM**. This separates CARASIL1 from CADASIL, where the biallelic cysteine-variant series found GOM in all five biopsies (PMID 39191170).
- Reduced NOTCH3 mRNA in tissue was used in research only (PMID 25870235).

**Genetic testing**
- First-line testing is exome or genome sequencing, or a leukodystrophy or small vessel disease panel that includes NOTCH3. PanelApp lists NOTCH3 as green on its CADASIL panel 1311.
- Sanger sequencing should be used to confirm segregation.
- Exons that target panels may not cover well, such as exons 1, 32 and 33 (PMID 35026854), need full-gene analysis.
- Pathogenic LoF alleles must be distinguished from exon 33 gain-of-function truncations.
- Chromosomal microarray, karyotype, FISH, mitochondrial DNA and repeat expansion tests have no role, apart from excluding other diagnoses.

**Diagnostic criteria:** none have been published. Diagnosis rests on biallelic NOTCH3 LoF variants plus a compatible phenotype.

**Differential diagnosis**
- Perinatal periventricular leukomalacia or cerebral palsy, because the MRI pattern is similar.
- HTRA1-CARASIL, MONDO:0010829, which has adult onset, alopecia and spondylosis.
- COL4A1/COL4A2 disease.
- CADASIL, MONDO:0000914.
- Sneddon syndrome, MONDO:0008436 (Sneddon syndrome).
- ADA2 deficiency.
- Aicardi–Goutières syndrome, because of the calcifications.
- Other leukodystrophies.

**Screening:** no newborn screening. Cascade carrier testing in affected families is possible.

---

## 11. Outcome and Prognosis

- **Survival:** no survival, life expectancy or mortality data are available. None of the retrieved abstracts reports a death, and the 2024 series did not report mortality.
- **Morbidity:**
  - Severe intellectual disability and spastic tetraparesis in most patients.
  - Recurrent stroke.
  - Epilepsy.
  - In adulthood, loss of mobility, aphasia, dysphagia and hypoventilation (PMID 25870235).
- **Prognostic factors and biomarkers:** none established.

---

## 12. Treatment

No disease-specific therapy exists, and no trials (NCT records) were found. Care is supportive and has not been tested in this condition:
- Antiseizure medicines, NCIT:C264 (Anticonvulsant Agent).
- Physiotherapy, occupational therapy and speech therapy: NCIT:C15302 (Physical Therapy), NCIT:C121351 (Occupational Therapy), NCIT:C159273 (Speech Language Therapy).
- Spasticity management.
- Feeding support, including gastrostomy if dysphagia develops, NCIT:C52006 (Gastrostomy).
- Ventilatory support such as CPAP (PMID 25870235).
- Antiplatelet therapy, NCIT:C1327 (Antiplatelet Agent), may be considered for ischemic stroke. There is no evidence for it, it should be weighed against microbleed or hemorrhage risk, and no source endorses it.

Gene replacement for a recessive LoF disorder is a reasonable idea, but no programme has been reported. No pharmacogenomic data exist.

---

## 13. Prevention

- **Genetic counseling:** NCIT:C15240 (Genetic Counseling). Each sibling has a 25% recurrence risk. Carrier testing of relatives, prenatal diagnosis and preimplantation genetic diagnosis are options once the familial variants are known.
- **Carriers:** heterozygous carriers may benefit from controlling vascular risk factors, given the subclinical small vessel disease reported (PMID 40882175). This is my inference, not a guideline.
- **Other measures:** there is no vaccine, population screening or prophylaxis.

---

## 14. Other Species and Natural Disease

- No naturally occurring animal disease was found. OMIA was not searched successfully.
- The orthologues are mouse *Notch3* in NCBITaxon:10090 (Mus musculus) and zebrafish *notch3* in NCBITaxon:7955 (Danio rerio). Their NCBI Gene IDs were not retrieved.
- The role of Notch3 in mural cells is conserved: arterial VSMC maturation in mouse (PMID 15545631).
- The disease is not zoonotic.

---

## 15. Model Organisms

**Notch3 knockout mouse.** These mice are a model of NOTCH3 loss of function, not a full model of the human disease.
- Homozygous null mice "developed normally and... were viable and fertile" (Krebs et al., Genesis 2003, PMID 14595837).
- Adult mice have structurally abnormal distal arteries, poorly matured VSMCs and defective myogenic responses (PMID 15545631).
- Pressure-induced myogenic tone in cerebral and tail arteries is greatly reduced (PMID 18818417).
- Renal afferent arterioles contract poorly because calcium entry is deficient (PMID 36555708).
- There are no aggregates or GOM, which matches the human LoF pathology (PMID 39191170).

**Limitation.** No overt leukoencephalopathy, PVL-like injury or childhood stroke has been reported in the mice, so the human neurodevelopmental phenotype is not reproduced. MGI lists no mouse models annotated to OMIM:621295.

**Other models.** Cysteine-variant CADASIL mouse models exist but model the CADASIL branch (Joutel 2011, PMID 20967782). No zebrafish, iPSC or organoid model of biallelic LoF disease was found.

**Model resources:** MGI and IMSR.

---

## Key references (PMIDs)

**Human studies**
- 25870235 – Pippucci et al., EMBO Mol Med 2015: the first homozygous null case.
- 32980981 – Greisenegger et al., J Neurol 2021: homozygous nonsense variant in familial Sneddon syndrome with pediatric stroke.
- 35026854 – Stellingwerff et al., Neuropediatrics 2022: early-onset vascular leukoencephalopathy.
- 37688971 – Al-Amrani et al., Pediatr Neurol 2023: Omani siblings and literature review.
- 38824264 – Tasharrofi et al., Mol Biol Rep 2024: Iranian case and incidental carriers.
- 39191170 – Iruzubieta et al., eBioMedicine 2024: the cohort of 50 biallelic patients and the proposed classification.
- 41196431 – Ouskri et al., Neurogenetics 2025: Moroccan case.
- 40882175 – van Asbeck et al., Neurology 2025: small vessel disease in monoallelic LoF carriers.
- 32457593 – Mizuno et al., Front Aging Neurosci 2020: CADASIL review.

**Mouse studies**
- 14595837 – Krebs et al., Genesis 2003.
- 15545631 – Domenga et al., Genes Dev 2004.
- 18818417 – Belin de Chantemèle et al., ATVB 2008.
- 36555708 – Helle et al., Int J Mol Sci 2022.
- 20967782 – Joutel, Bioessays 2011.

**Sources:**
- [PMC4459822 (Pippucci 2015)](https://pmc.ncbi.nlm.nih.gov/articles/PMC4459822)
- [PMC11400611 (Iruzubieta 2024)](https://pmc.ncbi.nlm.nih.gov/articles/PMC11400611)
- [PMC7224236 (Mizuno 2020)](https://pmc.ncbi.nlm.nih.gov/articles/PMC7224236)
- [Thieme, Stellingwerff 2022](https://www.thieme-connect.de/products/ejournals/html/10.1055/a-1739-2722)
- [MGI OMIM:621295](https://www.informatics.jax.org/disease/OMIM:621295)
- [PanelApp NOTCH3](https://panelapp.genomicsengland.co.uk/panels/1311/gene/NOTCH3/)
- [NCBI Gene NOTCH3](https://www.ncbi.nlm.nih.gov/gene?term=4854)
- [KEGG disease entry](https://www.kegg.jp/entry/H01910+H00536+H01757+H01893)
- [NCBI E-utilities efetch](https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=35026854,32980981,37688971,38824264,41196431,40882175,14595837,18818417,36555708&rettype=abstract&retmode=text)
- [EBI OLS4](https://www.ebi.ac.uk/ols4/)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 17 |
| Resolved | 17 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 9 |
| Quoted claims found in source | 7 |
| Quoted claims **not** found in source | 2 |
| References weighed for topical relevance | 17 |
| On topic | 13 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

1 of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:25870235`: "recessive early-onset arteriopathy and cavitating leukoencephalopathy"
  - closest text in source: "We describe a patient with childhood-onset arteriopathy, cavitating leukoencephalopathy with cerebral white matter abnormalities presented as diffuse cavitations, multiple lacunar infarctions and disseminated microbleeds"
- `PMID:37688971` *(abstract only)*: "later pyramidal signs"
  - Text part not found as substring: 'later pyramidal signs' (note: only abstract available for PMID:37688971, full text may contain this excerpt)

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 62 |
| Resolved | 59 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 2 |
| Terms whose name was checked | 46 |
| Terms named correctly | 46 |
| Terms named as a **different** term | 0 |

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `OMIM:621295` (6 mentions)
- `DOID:0061227` (1 mention), reported as "Disease Ontology"

59 of 62 terms resolved to a current term; the rest could not be looked up either way.