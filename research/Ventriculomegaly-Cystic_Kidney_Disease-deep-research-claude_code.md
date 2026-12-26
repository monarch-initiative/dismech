---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-25T19:21:03.409261'
end_time: '2026-12-25T19:26:49.514790'
duration_seconds: 346.11
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Ventriculomegaly-Cystic Kidney Disease
  mondo_id: MONDO:0009063
  category: Mendelian
  causal_genes: CRB2
  omim_id: OMIM:219730
  synonyms: VMCKD; congenital nephrosis-cerebral ventriculomegaly syndrome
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
  web_search_requests: 17
  num_turns: 22
  total_cost_usd: 1.40460925
  session_id: e5bac5f3-0573-4ba1-bef9-09f11cc4ef2e
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 109
  retrieval_calls: 107
  assistant_text_blocks: 2
citation_count: 20
reference_validation:
  total_references: 16
  verified: 16
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 2
  quotes_valid: 0
  quotes_unsupported: 2
  unsupported_quote_references:
  - PMID:25557780
  - PMC:PMC4289687
  relevance_assessed: 16
  on_topic: 12
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 68
  verified: 65
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 60
  labels_matching: 60
  not_configured: 2
  not_configured_terms:
  - ORPHA:443988
  - DOID:0111625
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Ventriculomegaly-Cystic Kidney Disease
- **MONDO ID:** MONDO:0009063 (if available)
- **Causal gene(s):** CRB2
- **OMIM:** OMIM:219730
- **Synonyms:** VMCKD; congenital nephrosis-cerebral ventriculomegaly syndrome
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Ventriculomegaly-Cystic Kidney Disease** covering all of the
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

Bash network seems blocked; use WebSearch.

# Ventriculomegaly-Cystic Kidney Disease (VMCKD; MONDO:0009063, OMIM 219730): research report

**How I read the request:** I treated this as the disease for MONDO:0009063 (ventriculomegaly-cystic kidney disease), OMIM 219730, caused by biallelic variants in **CRB2** (HGNC:18688, crumbs cell polarity complex component 2; OMIM gene 609720; chromosome 9q33.3). Where it matters for gene-level mechanism and phenotype spectrum, I also cover the allelic kidney-only disorder caused by the same gene, CRB2-related steroid-resistant nephrotic syndrome / focal segmental glomerulosclerosis 9 (MONDO:0014539 (focal segmental glomerulosclerosis 9)). I flag it each time I do.

**Method and limits:** I found sources with web search and page fetches. I fully read the Slavotinek 2015, Ebarasi 2015, Lamont 2016, Möller-Kerutt 2021 and Tessier 2023 papers. Other sources are cited at abstract or snippet level, and the text says so where it matters. I looked up every ontology ID in EBI OLS4 or the HGNC REST service during this session. I did not retrieve ICD-10/ICD-11 or MeSH codes, the Orphanet page itself, gnomAD data, ClinGen curations or retinal mouse-model papers, so those fields are left blank rather than filled in from memory.

---

## 1. Disease information

**Overview.** NCBI MedGen defines VMCKD as "a severe autosomal recessive developmental disorder" with cerebral ventricles that dilate in utero and microscopic renal tubular cysts ([MedGen 346584](https://ncbi.nlm.nih.gov/medgen/346584)). The CRB2 link was first published by Slavotinek et al. (2015). Their title describes the phenotype as "Resembling Congenital Nephrosis, Finnish Type, with Cerebral Ventriculomegaly and Raised Alpha-Fetoprotein" ([PMID 25557780](https://pmc.ncbi.nlm.nih.gov/articles/PMC4289687); Am J Hum Genet 2015;96:162–169). The authors concluded: *"We conclude that the phenotype associated with CRB2 mutations is pleiotropic."* The broader term **CRB2-related syndrome** is now used for the whole spectrum ([Lamont 2016, PMID 27004616](https://pmc.ncbi.nlm.nih.gov/articles/PMC5027675)).

**Identifiers**

| Resource | ID | Source |
|---|---|---|
| MONDO | MONDO:0009063 (ventriculomegaly-cystic kidney disease) | OLS4 |
| OMIM | 219730 (phenotype); 609720 (CRB2 gene) | MedGen; HGNC |
| Orphanet | ORPHA:443988, per MedGen cross-reference | [MedGen](https://ncbi.nlm.nih.gov/medgen/346584) |
| MedGen | 346584 | [MedGen](https://ncbi.nlm.nih.gov/medgen/346584) |
| KEGG DISEASE | H02951 | [KEGG](https://www.kegg.jp/entry/H02951) |
| Disease Ontology | DOID:0111625 | [DO](https://disease-ontology.org/term/DOID:0111625/owl) |
| ICD-10 / ICD-11 / MeSH | Not retrieved; no specific code was found in this search | — |

**Synonyms:** VMCKD; congenital nephrosis-cerebral ventriculomegaly syndrome ([MGI/DO](https://www.informatics.jax.org/disease/219730)); CRB2-related syndrome (PMID 27004616).

**Type of evidence:** Almost everything known comes from published case reports and small case series: fetuses, often from terminated pregnancies, and a few children. There is no registry or EHR-derived cohort. One 2025 *Pediatric Nephrology* article refers to "the largest cohort to date" (Aduteum et al.), but I only saw it as a snippet (see §11).

---

## 2. Etiology

- **Cause:** Biallelic (homozygous or compound heterozygous) germline loss-of-function variants in *CRB2*. Lamont 2016 states: *"In all cases, compound heterozygosity or homozygosity for sequence variants predicted to affect function in … CRB2 … were demonstrated"* (PMID 27004616). Mode of inheritance: HP:0000007 (Autosomal recessive inheritance).
- **Genetic risk factors:**
  - Parental carrier status. Consanguinity appears in some SRNS families, which are homozygous Turkish kindreds in Ebarasi 2015 ([PMID 25557779](https://pmc.ncbi.nlm.nih.gov/articles/PMC4289689)).
  - Ashkenazi Jewish ancestry carries a common p.Asn800Lys allele, with an estimated carrier frequency of 1/64 (Jaron et al., Clin Genet 2016;90:540–544; [abstract via HUJI CRIS](https://cris.huji.ac.il/en/publications/expanding-the-phenotype-of-crb2-mutationsa-new-ciliopathy-syndrom/); I did not retrieve the PMID).
- **Possible modifiers:**
  - Lamont 2016 found *"additional sequence variants in genes involved in kidney development and ciliopathies, which may modify the phenotype"*. Examples are NPHS2 p.(Arg229Gln), BBS7, BBS12, NPHP4 and TTC21B.
  - Slavotinek 2015 reported a heterozygous NPHS1 c.1440+1G>A variant and a PKD1 VUS in one child.
  - Jaron 2016 proposed "possible digenic/triallelic inheritance" with a TTC21B splice variant.
  - All of this is speculative. No modifier has been formally established.
- **Environmental risk factors, protective factors, gene–environment interactions:** None reported. I found no evidence of any.

---

## 3. Phenotypes

The main frequency data come from Lamont 2016, Table 1, covering 11 molecularly confirmed CRB2 cases (PMID 27004616). This is a small series that was biased by how cases were found.

| Phenotype | HPO term | Frequency (n=11 unless stated) | Onset / notes |
|---|---|---|---|
| Ventriculomegaly | HP:0002119 (Ventriculomegaly) | 9/11 (82%) | Prenatal (2nd trimester); can progress |
| Hydrocephalus (non-communicating) | HP:0000238 (Hydrocephalus) | Frequent; 3/3 fetuses in Tessier 2023 | Prenatal; severe |
| Aqueductal stenosis/atresia | HP:0002410 (Aqueductal stenosis) | 3/11; atresia in 3/3 fetuses ([PMID 36803301](https://pmc.ncbi.nlm.nih.gov/articles/PMC9940441)) | Prenatal |
| Gray matter / periventricular heterotopia | HP:0002282 (Gray matter heterotopia); HP:0007165 (Periventricular heterotopia) | 3/11 | Prenatal |
| Cerebellar hypoplasia | HP:0001321 (Cerebellar hypoplasia) | 1/11 | — |
| Seizures | HP:0001250 (Seizure) | 1/11 | Postnatal |
| Macrocephaly | HP:0000256 (Macrocephaly) | 2/3 fetuses (Tessier 2023) | Prenatal |
| Echogenic kidneys | HP:0004719 (Hyperechogenic kidneys) | 6/11 | Prenatal ultrasound |
| Renal micro- or macrocysts | HP:0000107 (Renal cyst) | 4/11; medullary cysts in 2/3 fetuses (Tessier) | Prenatal histology |
| Congenital (Finnish-type) nephrosis | HP:0008677 (Congenital nephrotic syndrome) | 3/11 | Prenatal/neonatal |
| Nephrotic syndrome / SRNS / proteinuria | HP:0000100 (Nephrotic syndrome); HP:0012588 (Steroid-resistant nephrotic syndrome); HP:0000093 (Proteinuria) | Predominant in the 2025 cohort (snippet); defining feature of allelic SRNS | Infancy–childhood |
| FSGS on biopsy | HP:0000097 (Focal segmental glomerulosclerosis) | 4/5 biopsied SRNS individuals (Ebarasi 2015) | Childhood (3–6 y) |
| Kidney failure | HP:0003774 (Stage 5 chronic kidney disease) | Child in Slavotinek 2015 had renal failure (died at 7 mo); 1 patient in 2025 cohort transplanted at 10 y | Variable |
| Elevated maternal serum AFP | HP:0011432 (Elevated maternal circulating alpha-fetoprotein concentration) | 7/7 tested | MSAFP up to 18 MoM (Slavotinek) |
| Elevated amniotic fluid AFP | No HPO term found in OLS | 6/6 tested (18–96 MoM) | — |
| Ventricular septal defect | HP:0001629 (Ventricular septal defect) | 1/11 | — |
| Atrial septal defect | HP:0001631 (Atrial septal defect) | 1/11 | — |
| Pericardial effusion | HP:0001698 (Pericardial effusion) | 2/11 | Fetal |
| Scimitar syndrome | HP:0011626 (Scimitar anomaly) | 1/11 | — |
| Pulmonary hypoplasia | HP:0002089 (Pulmonary hypoplasia) | One sibling in Jaron 2016 | — |
| Camptodactyly | HP:0012385 (Camptodactyly) | 1 fetus (Tessier 2023) | — |
| Abnormal optic nerve / retina | — | 2/11 / 1/11 | Fetal retinal histology normal in Tessier fetus 3 |

Other single observations in Lamont 2016: uterus didelphys (1/11) and B-cell lymphoma (1/11, in a child who died at 3 years).

**Severity:** Overall severe, with a range. Tessier 2023 describes it as running from "a severe prenatal disease with severe renal anomalies variably associated with hydrocephalus to postnatal isolated renal anomalies", and one fetus had isolated hydrocephalus with no kidney involvement.

**Quality of life:** No EQ-5D, SF-36 or other QoL studies were found. The expected burden comes from hydrocephalus (neurodevelopmental impairment, shunting) and from chronic nephrotic syndrome or CKD, but this is inferred, not measured.

---

## 4. Genetic and molecular information

- **Gene:** *CRB2*: HGNC:18688; Entrez 286204; OMIM 609720; 9q33.3 (HGNC REST; MedGen).
- **Protein:** A transmembrane protein with a large extracellular domain of EGF-like and laminin-G-like repeats. Disease missense variants cluster in exon 7, which encodes extracellular EGF-like domains: p.Cys620Ser, p.Arg628Cys and p.Cys629Ser (Ebarasi 2015). KEGG notes that it is expressed mainly in human fetal eye, RPE/choroid, brain and kidney ([KEGG H02951](https://www.kegg.jp/entry/H02951)).

**Reported variants** (from PMIDs 25557780, 25557779, 27004616 and 36803301; NM_173689):

| Variant | Type | Context |
|---|---|---|
| c.1859G>C p.Cys620Ser | Missense (EGF Cys) | Homozygous, SRNS/FSGS (Turkey); loss of function in zebrafish complementation |
| c.1882C>T p.Arg628Cys | Missense | SRNS, in trans with the dup below |
| c.1886G>C p.Cys629Ser | Missense | Homozygous SRNS (Turkey); partial rescue |
| c.3746G>A p.Arg1249Gln | Missense (VUS in Lamont) | Homozygous SRNS |
| c.1897C>T p.Arg633Trp | Missense | Homozygous child: VM, periventricular heterotopias, renal failure. ClinVar: Pathogenic ([RCV000157662](https://https.ncbi.nlm.nih.gov/clinvar/RCV000157662.5)) |
| c.1928A>C p.Glu643Ala | Missense | Compound heterozygous with N800K |
| c.2277G>A p.Trp759Ter | Nonsense | Compound heterozygous with N800K (fetuses) |
| c.2325C>A p.Cys775Ter | Nonsense | Tessier 2023 |
| c.2400C>G p.Asn800Lys | Missense | Recurrent; Ashkenazi founder candidate (carrier frequency ~1/64); seen in gnomAD heterozygotes (58 individuals, per Tessier) |
| c.3089_3104dup p.Gly1036Alafs*43 | Frameshift (16-bp dup) | Recurrent; de novo in one SRNS case; with N800K in Jaron and Tessier families |
| c.1494G>T p.Trp498Cys; c.3227A>C p.Asp1076Ala | Missense | Homozygous sibs (Lamont) |
| c.3291_3292delCT p.Cys1098Serfs*53 | Frameshift | Lamont patient 1 |
| c.3343C>T p.Arg1115Cys (VUS); c.3385T>C p.Cys1129Arg | Missense | Lamont |

- **Variant classes:** Missense (most common, often removing a cysteine in an EGF domain), nonsense and frameshift variants. No large structural variants were reported.
- **Origin:** Germline. One de novo allele has been seen (Ebarasi 2015).
- **Functional consequence:** Loss of function. Ebarasi 2015: *"CRB2 mutations result in loss of function and therefore constitute causative mutations."* Möller-Kerutt 2021 showed that SRNS-associated CRB2 variants were held in the ER and caused ER stress instead of reaching the cell surface ([PMID 33687977](https://pmc.ncbi.nlm.nih.gov/articles/PMC8259666)).
- **Genotype–phenotype:** There is a possible but unproven pattern. Truncating variants and the N800K/frameshift combinations appear in severe prenatal (VM plus kidney) cases. Homozygous EGF-domain missense variants (exon 7) appear in childhood-onset isolated SRNS/FSGS. This is my inference from the case tables, not a formal analysis.
- **Modifier genes:** See §2. None established.
- **Epigenetics:** None reported.
- **Chromosomal abnormalities:** Not a feature. Karyotypes were done in some cases, but the tabulated results could not be reliably extracted.

---

## 5. Environmental information

There are no known environmental, lifestyle or infectious contributors. This is a monogenic developmental disorder.

---

## 6. Mechanism and pathophysiology

### Ordered causal chain

1. **Biallelic *CRB2* loss-of-function variants** (missense, nonsense, frameshift) **result in** absent CRB2 protein, or misfolded CRB2 held in the ER (demonstrated in vitro for SRNS missense variants; PMID 33687977).
2. **ER retention leads to** loss of apical/junctional CRB2 at the cell surface **and** to ER stress. *Branch A (ER stress)* is shown in cultured cells and podocyte-knockout mice; its role in human disease is inferred.
3. **Loss of CRB2 at the surface disrupts** the Crumbs apical polarity complex in polarized epithelia and junction remodelling. In mouse, CRB2 is "required to remove, rather than maintain, apical junctions" during gastrulation EMT and is linked to apical myosin IIB regulation (Ramkumar 2016, Nat Cell Biol 18:1281, doi:10.1038/ncb3442). This is shown in mouse embryos.
4. The mechanism then branches by tissue:
   - **4a. Kidney, glomerulus:** CRB2 normally sits in the podocyte slit diaphragm and binds nephrin through their extracellular domains (PMID 33687977). **Loss leads to** nephrin being mistrafficked to the apical side and slit diaphragms not forming. This is shown in zebrafish *crb2b* morphants and mutants ([Ebarasi 2009, PMID 19393641](https://zfin.org/ZDB-PUB-090429-8); PMID 25557779) and in mouse.
     - **→ leads to** foot-process effacement or disorganization and a failed filtration barrier. **→ results in** heavy proteinuria / congenital or steroid-resistant nephrotic syndrome.
     - **→** podocyte apoptosis and actin cytoskeleton disruption ([Tanoue 2021, PMID 34654837](https://www.nature.com/articles/s41598-021-00159-z)) **lead to** FSGS, tubulointerstitial fibrosis and, eventually, CKD stage 5.
   - **4b. Kidney, tubules:** By a mechanism that has not been shown, presumably defective epithelial polarity in developing tubules (inferred), this **results in** tubular micro/macrocysts and echogenic kidneys.
   - **4c. Fetal kidney, AFP:** Fetal proteinuria from congenital nephrosis **leads to** AFP leaking into amniotic fluid and maternal serum, so MSAFP and AFAFP are raised. This is inferred by analogy to Finnish-type nephrosis (Slavotinek 2015).
   - **4d. Brain:** Loss of CRB2 in neuroepithelial/radial glial progenitors of the ventricular zone **leads to** abnormal apical constriction and integrity of the ventricular lining.
     - **→ results in** atresia (not stenosis) of the aqueduct of Sylvius and of the central canal of the medulla, with rosette formation (human fetal neuropathology; PMID 36803301). Quote: *"the pathological mechanisms underlying hydrocephalus secondary to CRB2 variations are not due to stenosis but to atresia of both Sylvius Aqueduct and central medullar canal."* PAR complex components were normally localized in those fetuses.
     - **→** obstructed CSF flow **leads to** non-communicating hydrocephalus / ventriculomegaly.
     - **Disordered progenitor delamination also leads to** periventricular heterotopias.
     - *Conflicting mouse evidence:* a Research Square preprint (rs-10244145, not peer-reviewed) reports that deleting Crb2 in cortical progenitors (Emx1-Cre) causes ventriculomegaly by P0 with ependymal depletion **without** aqueductal stenosis. Foxj1-Cre ependymal deletion caused no ventriculomegaly, which points to a progenitor-level defect.
   - **4e. Heart and lung:** Septal defects, pericardial effusion and pulmonary hypoplasia occur, but the mechanism has not been studied.

### Checklist detail

- **Pathways:** Crumbs/apical polarity complex (CRB–PALS1–PATJ, by protein family; not directly retrieved here); actomyosin regulation in EMT (Ramkumar 2016); ER stress / unfolded protein response (PMID 33687977). I did not retrieve primary evidence linking human disease to Hippo or Notch signalling.
- **Suggested GO terms:** GO:0035089 (establishment of apical/basal cell polarity); GO:0001837 (epithelial to mesenchymal transition); GO:0072015 (podocyte development); GO:0034976 (response to endoplasmic reticulum stress); GO:0090660 (cerebrospinal fluid circulation). Cellular components: GO:0016324 (apical plasma membrane); GO:0036057 (slit diaphragm); GO:0005912 (adherens junction).
- **Suggested CL terms:** CL:0000653 (podocyte); CL:1000494 (nephron tubule epithelial cell); CL:0000681 (radial glial cell); CL:0000065 (ependymal cell); CL:0002586 (retinal pigment epithelial cell) as an expression site.
- **Immune involvement:** Secondary only. Podocyte-knockout mice show upregulated inflammatory markers (PMID 33687977) and CD68+ hemosiderin-laden interstitial macrophages (PMID 34654837). Separately, a *Crb2-immunization* mouse model of idiopathic nephrotic syndrome exists ([PMID 35985815](https://pubmed.ncbi.nlm.nih.gov/35985815/)). It is an autoimmune model, not a genetic one.
- **Metabolic changes, epigenetics, omics, single-cell or spatial data, CRISPR screens:** None published for this disease, as far as I found.

---

## 7. Anatomical structures affected

- **Primary organs:** UBERON:0002113 (kidney); UBERON:0000955 (brain).
- **Secondary organs:** UBERON:0000948 (heart); lung (pulmonary hypoplasia); UBERON:0000966 (retina) and optic nerve, rarely.
- **Specific sites:**
  - Kidney: UBERON:0000074 (renal glomerulus), UBERON:0009773 (renal tubule), including medullary cysts.
  - Brain: UBERON:0005282 (ventricular system of brain), UBERON:0002285 (telencephalic ventricle), UBERON:0002289 (midbrain cerebral aqueduct), UBERON:0002291 (central canal of spinal cord). Tessier 2023 describes the central canal of the medulla specifically.
- **Cells:** Podocytes, tubular epithelium, ventricular-zone neuroepithelial/radial glial cells, ependyma (see §6).
- **Subcellular:** Apical plasma membrane, slit diaphragm, adherens junctions, and the ER for retained mutants.
- **Lateralization:** Bilateral (both kidneys; symmetric ventriculomegaly in the reported fetuses).

---

## 8. Temporal development

- **Onset:** Congenital or prenatal. Second-trimester findings include raised MSAFP/AFAFP, echogenic kidneys and ventriculomegaly (17–25 weeks in the reported fetuses; PMIDs 25557780, 36803301). The allelic kidney-only presentation (SRNS/FSGS) starts in childhood, with FSGS at 3–6 years (PMID 25557779).
- **Progression:**
  - Ventriculomegaly can progress to hydrocephalus. This is shown in the mouse preprint (P0→P21) and in human hydrocephalus requiring management.
  - Nephrotic syndrome can progress to FSGS and CKD stage 5. In mice: albuminuria at 2 months, then FSGS and fibrosis at 6 months (PMID 34654837).
- **Course:** Chronic and lifelong. Many pregnancies are terminated.
- **Remission:** None reported. The disease is steroid-resistant by definition in the SRNS allelic form.
- **Critical window:** The second-trimester ultrasound/AFP window gives the chance to diagnose prenatally and counsel the family.

---

## 9. Inheritance and population

- **Inheritance:** Autosomal recessive (MedGen; all published cases).
- **Penetrance:** Biallelic carriers appear fully penetrant for some phenotype. The organs involved vary (kidney only, brain only, or both).
- **Expressivity:** Highly variable, even within one family: in Tessier 2023, one family had renal cysts and the other isolated hydrocephalus.
- **Anticipation and germline mosaicism:** Not reported. One de novo allele has been described (PMID 25557779).
- **Founder effects:** p.Asn800Lys is likely an Ashkenazi founder allele (carrier frequency ~1/64; Jaron 2016). Consanguineous Turkish families carry homozygous EGF-domain missense variants (Ebarasi 2015).
- **Prevalence:** Unknown. Tessier 2023 counted 34 published biallelic cases. GARD's rarediseases.info.nih.gov entry gives an estimate of about 1,000 US cases ([GARD JSON](https://rarediseases.info.nih.gov/assets/singles/17757.json)). That figure looks like a generic band and is not backed by data.
- **Sex ratio:** No sex bias expected or reported. Both sexes are affected.
- **Geography:** Cases reported from North America, Europe, Turkey and Israel. No incidence data.

---

## 10. Diagnostics

- **Prenatal:**
  - MSAFP and AFAFP are raised, often very high (MSAFP 18 MoM; AFAFP 18–96 MoM).
  - Ultrasound shows enlarged or echogenic kidneys and ventriculomegaly, sometimes with pericardial effusion or a VSD (PMID 25557780).
  - Slavotinek 2015 concluded that CRB2-related syndrome is "an important consideration in the evaluation of high MSAFP/AFAFP where a renal cause is suspected."
- **Postnatal laboratory tests:** Proteinuria, hypoalbuminemia (HP:0003073 (Hypoalbuminemia)), edema (HP:0000969 (Edema)), and rising creatinine as CKD develops.
- **Imaging:** Fetal/postnatal ultrasound and MRI (ventriculomegaly, aqueductal obstruction, heterotopias); renal ultrasound (echogenicity, cysts).
- **Pathology:**
  - Kidney: Finnish-type congenital nephrosis pattern with tubular microcysts in the fetus (PMID 25557780); FSGS on biopsy in childhood SRNS (PMID 25557779).
  - Brain: atresia of the aqueduct and central canal with ependymal rosettes (PMID 36803301).
- **Genetic testing:**
  - Exome sequencing found the gene and remains the main diagnostic tool (PMIDs 25557780, 27004616, 36803301).
  - *CRB2* is included in SRNS NGS panels (1,010 SRNS families screened by NGS in Ebarasi 2015). It should also be on fetal hydrocephalus and congenital nephrotic syndrome panels.
  - Targeted testing for p.Asn800Lys and p.Gly1036Alafs*43 is reasonable in Ashkenazi families (Jaron 2016).
  - CMA, karyotype, FISH, mtDNA and repeat-expansion testing are not relevant except to rule out other diagnoses.
- **Differential diagnosis:**
  - Finnish-type congenital nephrosis (NPHS1): high AFP and nephrosis but no ventriculomegaly.
  - Other SRNS genes, e.g. NPHS2.
  - Ciliopathies (Meckel, Bardet-Biedl, nephronophthisis): cystic kidneys plus CNS anomalies. Lamont and Jaron both raise the ciliopathy overlap.
  - Other congenital hydrocephalus genes with apical constriction defects (MPDZ, CCDC88C), which Tessier 2023 notes share the mechanism.
  - Open neural tube defects, which also raise MSAFP.
- **Omics diagnostics:** None established.
- **Screening:** No newborn screening. Carrier screening could be considered in Ashkenazi populations (inference from the 1/64 carrier frequency).

---

## 11. Outcome and prognosis

- **Severe prenatal presentation:** Many affected pregnancies were terminated (17–25 weeks in published fetuses). One child with VM, heterotopias and renal failure died at 7 months (PMID 25557780).
- **Lamont 2016 outcomes** (n=5 new cases): alive at 8 months, 2 months and 6 years; deceased at 1 week and at 3 years (the latter had B-cell lymphoma).
- **2025 *Pediatric Nephrology* report** (doi:10.1007/s00467-025-06827-w; snippet only, full text not retrieved): the largest cohort showed *"kidney involvement, primarily nephrotic syndrome (NS) without kidney failure or early demise, [as] the predominant feature, often accompanied by central nervous system and cardiac anomalies"*. Only one patient reached CKD stage 5, with a kidney transplant at age 10. This suggests a milder postnatal course than the early fetal series implied. Cohort size and survival figures are unverified.
- **Complications:** Hydrocephalus-related neurodisability; nephrotic complications (edema); CKD/ESKD.
- **Prognostic factors:**
  - Prenatal onset with severe kidney involvement plus hydrocephalus versus postnatal isolated renal disease (Tessier 2023).
  - Possibly variant type (see §4).
  - There are no validated prognostic biomarkers.
- **QoL measures, 5- and 10-year survival:** Not available.

---

## 12. Treatment

There is no disease-specific therapy, and there are no clinical trials (I found none on the search). Management is supportive and extrapolated from general care of SRNS and hydrocephalus:

- **Nephrotic syndrome:**
  - Genetic SRNS is generally unresponsive to steroids. Treatments sometimes tried include NCIT:C2322 (Corticosteroid), e.g. CHEBI:8382 (prednisone), and NCIT:C146638 (Calcineurin Inhibitor), e.g. CHEBI:4031 (cyclosporin A) and CHEBI:756389 (tacrolimus).
  - I retrieved no CRB2-specific response data.
  - Antiproteinuric NCIT:C247 (ACE Inhibitor) is used as standard supportive care, again without CRB2-specific data.
- **Kidney failure:** NCIT:C15221 (Dialysis) and NCIT:C15265 (Kidney Transplantation). One transplant at 10 years is reported in the 2025 cohort. Post-transplant recurrence was not retrieved.
- **Hydrocephalus:** NCIT:C168483 (Ventriculoperitoneal Shunt Placement). Endoscopic third ventriculostomy has no NCIT term found. Tessier's finding of atresia of both the aqueduct and the medullary central canal could affect which procedure is chosen. That is my inference; no outcome data exist.
- **Other:** NCIT:C15284 (Nephrectomy) is sometimes used in congenital nephrosis generally, with no CRB2 data. Cardiac defects are managed by standard repair.
- **Pharmacogenomics, gene, cell, RNA, targeted or immunotherapies:** None. The ER-retention mechanism (PMID 33687977) suggests chaperone or ER-stress-modulating approaches as a research direction. This is speculative.
- **Genetic counseling:** NCIT:C15240 (Genetic Counseling).

---

## 13. Prevention

- **Primary prevention:** Carrier testing and preimplantation genetic testing for families with known variants. Population carrier screening could be considered for Ashkenazi Jews (p.Asn800Lys, 1/64), but I found no guideline recommending it.
- **Secondary prevention:** Prenatal diagnosis through raised MSAFP/AFAFP plus ultrasound, confirmed by fetal exome or targeted testing (PMID 25557780).
- **Tertiary prevention:** Monitor proteinuria and renal function and track ventricular size, to step in early with shunting or renal replacement.
- **Vaccination, behavioural, environmental and public-health measures:** Not applicable.
- **Recurrence risk:** 25% per pregnancy for carrier parents (autosomal recessive).

---

## 14. Other species and natural disease

- **Naturally occurring animal disease:** None found. I did not search OMIA directly.
- **Orthologues:** Mouse *Crb2* (Ensembl ENSMUSG00000035403, from the GeneGlobe snippet); zebrafish *crb2b*, which is expressed in podocytes (PMID 19393641).
  - Taxa: NCBITaxon:9606 (Homo sapiens), NCBITaxon:10090 (Mus musculus), NCBITaxon:7955 (Danio rerio).
- **Conservation:** Crumbs proteins are conserved apical polarity determinants. However, Ramkumar 2016 found **no** epiblast polarity defect in *Crb2*−/− mice. This points to a function different from *Drosophila* Crumbs: junction removal during ingression.
- **Zoonotic potential:** Not applicable.

---

## 15. Model organisms

| Model | Design | Phenotype | Recapitulation and limits | Source |
|---|---|---|---|---|
| Mouse *Crb2*−/− (germline) | Gene targeting | Gastrulation defect, failed EMT/ingression, impaired mesoderm/endoderm, lethal by E12.5 | Too severe; no kidney or brain phenotype can be assessed | Xiao 2011, Dev Dyn 240:2646, [PMID 22072575](https://zendy.io/title/10.1002/dvdy.22778); Ramkumar 2016 (doi:10.1038/ncb3442) |
| Mouse podocyte cKO (Nphs2-Cre / Six2-Cre) | Conditional | Proteinuria right after birth; foot-process disorganization; glomerulosclerosis; loss of slit diaphragm targeting; ER stress | Good model of the nephrotic/SRNS part | Möller-Kerutt 2021, PMID 33687977 |
| Mouse *Crb2*fl/fl; pod-Cre | Conditional | Massive albuminuria and microhematuria at 2 months; FSGS (sclerotic index 1.61 vs 0.07), fibrosis, CD68+ hemosiderin-laden macrophages at 6 months; podocyte apoptosis | Models progressive FSGS | Tanoue 2021, PMID 34654837 |
| Mouse Emx1-Cre / Nestin-Cre *Crb2* cKO | Conditional (neural progenitors) | Early ventriculomegaly/hydrocephalus with periventricular heterotopias and ependymal depletion; Foxj1-Cre (ependyma) causes no ventriculomegaly | Models the brain part; aqueduct reported patent, unlike the human atresia | Research Square preprint rs-10244145 (not peer-reviewed); Nestin-Cre spinal cord study (search snippet) |
| Zebrafish *crb2b* morphant/mutant | Morpholino; LoF mutant | Disorganized podocyte foot processes, slit diaphragms lost, nephrin mislocalized apically, filtration barrier leaks | Used for human-variant complementation (WT rescue leaves 9% mutants vs 19% with p.Cys620Ser) | PMID 19393641; PMID 25557779 |
| Crb2-immunization mouse | Induced autoimmune | Idiopathic nephrotic syndrome-like disease | Not a genetic model; relevant to podocyte antigenicity | PMID 35985815 |

- **Applications:** Studying podocyte slit diaphragm biology and nephrin trafficking, ER-stress therapeutics, functional testing of variants (zebrafish complementation), and the mechanism of CSF-pathway development.
- **Gaps:** No model reproduces the combined prenatal brain-plus-kidney syndrome, renal tubular cysts or AFP elevation. No iPSC or organoid models were found. I did not retrieve retinal *Crb2* mouse models.
- **Resources:** MGI (disease page [219730](https://www.informatics.jax.org/disease/219730)); ZFIN (ZDB-PUB-090429-8, ZDB-PUB-150106-6).

---

## Key evidence items (quotes verbatim from retrieved text)

| PMID | Evidence type | Quote |
|---|---|---|
| 25557780 | Human clinical | "We report five fetuses and a child from three families" / "Two fetuses with cerebral ventriculomegaly and renal microcysts were compound heterozygotes for p.Asn800Lys and p.Trp759Ter" / "We conclude that the phenotype associated with CRB2 mutations is pleiotropic" |
| 25557779 | Human + zebrafish | "we here identify recessive mutations in Crumbs homolog 2 (CRB2) in four different families affected by SRNS" / "CRB2 mutations result in loss of function and therefore constitute causative mutations" |
| 27004616 | Human clinical | "Phenotypic analyses showed that ventriculomegaly was a common clinical manifestation (9/11 confirmed cases)" / "establishes ventriculomegaly and hydrocephalus as frequent manifestations" |
| 36803301 | Human neuropathology | "Here, we report 3 cases from 2 families with congenital hydrocephalus due to bi-allelic variations in CRB2" / "While 2 cases presented with renal cysts, one case presented with isolated hydrocephalus." |
| 33687977 | Mouse + in vitro | "Crb2 podKO mice developed proteinuria directly after birth" / "Crb2 is an essential component of the podocyte's slit diaphragm, interacting with Nephrin." |
| 34654837 | Mouse | Knockouts "develop massive albuminuria and microhematuria 2-month after birth" (from search snippet) |
| 22072575 | Mouse | Crb2 deficiency causes disturbed epiblast polarity at the primitive streak and "embryonic lethality by embryonic day 12.5" (abstract snippet) |
| 19393641 | Zebrafish | Nephrin is "apically mis-localized in podocytes from crb2b morphants" (abstract snippet) |

**Gaps that need follow-up:** PMIDs for Jaron 2016 and Ramkumar 2016; full text of the 2025 *Pediatric Nephrology* cohort (cohort size, survival, treatment response, transplant recurrence); ICD and MeSH codes; ClinGen gene–disease validity; gnomAD allele frequencies; retinal phenotype data.

### Sources
- [Slavotinek 2015, PMC4289687](https://pmc.ncbi.nlm.nih.gov/articles/PMC4289687)
- [Ebarasi 2015, PMC4289689](https://pmc.ncbi.nlm.nih.gov/articles/PMC4289689)
- [Lamont 2016, PMC5027675](https://pmc.ncbi.nlm.nih.gov/articles/PMC5027675)
- [Tessier 2023, PMC9940441](https://pmc.ncbi.nlm.nih.gov/articles/PMC9940441)
- [Möller-Kerutt 2021, PMC8259666](https://pmc.ncbi.nlm.nih.gov/articles/PMC8259666)
- [Tanoue 2021, Sci Rep](https://www.nature.com/articles/s41598-021-00159-z)
- [Xiao 2011, Dev Dyn](https://zendy.io/title/10.1002/dvdy.22778)
- [Ramkumar 2016, Nat Cell Biol](https://link.springer.com/10.1038/ncb3442)
- [Ebarasi 2009, ZFIN](https://zfin.org/ZDB-PUB-090429-8)
- [Jaron 2016 abstract, HUJI CRIS](https://cris.huji.ac.il/en/publications/expanding-the-phenotype-of-crb2-mutationsa-new-ciliopathy-syndrom/)
- [Pediatric Nephrology 2025](https://link.springer.com/article/10.1007/s00467-025-06827-w)
- [Crb2 immunization model, PMID 35985815](https://pubmed.ncbi.nlm.nih.gov/35985815/)
- [Mouse neural Crb2 preprint, Research Square](https://www.researchsquare.com/article/rs-10244145/v1)
- [MedGen 346584](https://ncbi.nlm.nih.gov/medgen/346584)
- [KEGG H02951](https://www.kegg.jp/entry/H02951)
- [MGI 219730](https://www.informatics.jax.org/disease/219730)
- [Disease Ontology DOID:0111625](https://disease-ontology.org/term/DOID:0111625/owl)
- [GARD](https://rarediseases.info.nih.gov/assets/singles/17757.json)
- [ClinVar RCV000157662](https://https.ncbi.nlm.nih.gov/clinvar/RCV000157662.5)
- [GeneCards CRB2](https://www.genecards.org/card/CRB2)
- EBI OLS4 and HGNC REST, for ontology IDs

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 16 |
| Resolved | 16 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 2 |
| Quoted claims found in source | 0 |
| Quoted claims **not** found in source | 2 |
| References weighed for topical relevance | 16 |
| On topic | 12 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

- `PMID:25557780`: "Resembling Congenital Nephrosis, Finnish Type, with Cerebral Ventriculomegaly and Raised Alpha-Fetoprotein"
  - closest text in source: "We report five fetuses and a child from three families who shared a phenotype comprising cerebral ventriculomegaly and echogenic kidneys with histopathological findings of congenital nephrosis"
- `PMC:PMC4289687`: "Resembling Congenital Nephrosis, Finnish Type, with Cerebral Ventriculomegaly and Raised Alpha-Fetoprotein"
  - closest text in source: "We report five fetuses and a child from three families who shared a phenotype comprising cerebral ventriculomegaly and echogenic kidneys with histopathological findings of congenital nephrosis"

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 68 |
| Resolved | 65 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 2 |
| Terms whose name was checked | 60 |
| Terms named correctly | 60 |
| Terms named as a **different** term | 0 |

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `ORPHA:443988` (1 mention)
- `DOID:0111625` (5 mentions), reported as "Disease Ontology"

65 of 68 terms resolved to a current term; the rest could not be looked up either way.