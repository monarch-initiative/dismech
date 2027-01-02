---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-30T22:52:22.918746'
end_time: '2026-12-30T22:58:08.657273'
duration_seconds: 345.74
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: TSEN2-Related Neurodevelopmental Disorder With or Without Thrombotic
    Microangiopathy
  mondo_id: MONDO:1060216
  category: Mendelian
  causal_genes: TSEN2
  omim_id: not recorded
  synonyms: TSEN2-related disorder; TRACK syndrome; pontocerebellar hypoplasia type
    2B; PCH2B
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
  num_turns: 15
  total_cost_usd: 1.1109399550000003
  session_id: a9b0d36b-d98b-4546-ae55-17b4d7d9cee6
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 120
  retrieval_calls: 118
  assistant_text_blocks: 2
citation_count: 11
reference_validation:
  total_references: 16
  verified: 16
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 4
  quotes_valid: 4
  relevance_assessed: 16
  on_topic: 7
  validator_version: 0.8.0
term_validation:
  total_terms: 65
  verified: 62
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 43
  labels_matching: 43
  not_configured: 2
  not_configured_terms:
  - OMIM:612389
  - MGI:2141599
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** TSEN2-Related Neurodevelopmental Disorder With or Without Thrombotic Microangiopathy
- **MONDO ID:** MONDO:1060216 (if available)
- **Causal gene(s):** TSEN2
- **OMIM:** not recorded
- **Synonyms:** TSEN2-related disorder; TRACK syndrome; pontocerebellar hypoplasia type 2B; PCH2B
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **TSEN2-Related Neurodevelopmental Disorder With or Without Thrombotic Microangiopathy** covering all of the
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

I have the main papers on the TRACK and PCH2B literature. Next I'm getting the details from the remaining case reports, checking ontology terms, and looking for animal-model data.

# Research report: TSEN2-related neurodevelopmental disorder with or without thrombotic microangiopathy (MONDO:1060216)

**Scope.** This report covers the disease identified by MONDO:1060216 (TSEN2-related neurodevelopmental disorder with or without thrombotic microangiopathy). An OLS4 lookup confirmed that label. The causal gene is **TSEN2**, HGNC:28422 (TSEN2), "tRNA splicing endonuclease subunit 2", on chromosome 3p25.2. I treat the disease as one spectrum with two literature-defined presentations:
- **Pontocerebellar hypoplasia type 2B (PCH2B):** MONDO:0012890 (pontocerebellar hypoplasia type 2B), OMIM #612389.
- **TRACK syndrome:** TSEN2-related Atypical hemolytic uremic syndrome, Craniofacial malformations, Kidney failure.

**How the sources were checked.** PubMed pages were blocked by a cookie wall, so I read abstracts and metadata through Europe PMC, PMC, ZFIN and publisher pages. Only short verbatim fragments are quoted. Quotes marked "abstract" were seen on PubMed search-result pages or Europe PMC records. Some full-text details for Canpolat 2022 (PMID 34964109) and Durak 2023 (PMID 37338178) could not be read, and the text says so where it matters.

**Evidence base.** All human evidence is from case reports and small case series. There are no registries, natural history studies or trials.

---

## 1. Disease information

**Overview.** This is an autosomal recessive disorder caused by biallelic TSEN2 variants. TSEN2 is a catalytic subunit of the tRNA splicing endonuclease (TSEN). It presents in two ways:

1. **PCH2B.**
   - Prenatal-onset neurodegeneration with progressive microcephaly, severe developmental delay, hypotonia or dystonia, seizures, and hypoplasia of the pons and cerebellum.
   - Budde et al. 2008 (PMID 18711368) first linked TSEN subunits to PCH. The abstract says: "Our findings point to RNA processing as a new basic cellular impairment" ([PubMed 18711368](https://pubmed.ncbi.nlm.nih.gov/18711368/); [Nat Genet](https://www.nature.com/articles/ng.204)).
2. **TRACK syndrome.**
   - An intronic founder variant causes microcephaly, craniofacial malformations, growth and intellectual impairment, and childhood atypical HUS that progresses to end-stage kidney disease (Canpolat et al. 2022, PMID 34964109; [PMC10357464](https://pmc.ncbi.nlm.nih.gov/articles/PMC10357464)).
   - Abstract: "all the individuals that we report developed atypical hemolytic uremic syndrome (aHUS) with thrombotic microangiopathy" … "which we propose to name with the acronym TRACK syndrome."

**Identifiers**

| Resource | ID |
|---|---|
| MONDO | MONDO:1060216 (TSEN2-related neurodevelopmental disorder with or without thrombotic microangiopathy); related: MONDO:0012890 (pontocerebellar hypoplasia type 2B), MONDO:0016759 (pontocerebellar hypoplasia type 2), MONDO:0016244 (atypical hemolytic-uremic syndrome), MONDO:0019737 (thrombotic microangiopathy) |
| OMIM | PCH2B #612389; gene *608753 ([MedGen C2676466](https://ncbi.nlm.nih.gov/medgen/C2676466); [MGI disease page](https://www.informatics.jax.org/disease/OMIM:612389)). TRACK syndrome has no separate OMIM entry that I could find. |
| Orphanet / ICD-10 / ICD-11 / MeSH | Not retrieved in this session |

**Synonyms.** TSEN2-related disorder; TRACK syndrome; pontocerebellar hypoplasia type 2B; PCH2B.

**Source type.** All knowledge comes from aggregated published case reports and series, not from EHR data.

---

## 2. Etiology

**Causal factor.** The disease is genetic: biallelic germline TSEN2 variants.

- **PCH2B variants** are missense, nonsense or splice variants found in homozygous or compound-heterozygous form (PMIDs 18711368, 20952379, 23562994, 40858833).
- **TRACK variant:** homozygous intronic c.914‑5T>A on transcript NM_001145394, a founder variant in Turkish consanguineous families (PMID 34964109; [PMC10357464](https://pmc.ncbi.nlm.nih.gov/articles/PMC10357464)).
  - A 2026 case report names the variant c.1100‑5T>A ([DergiPark 1833482](https://dergipark.org.tr/en/pub/pprjournal/article/1833482), DOI 10.21765/pprjournal.1833482).
  - That is probably the same variant written on a different transcript, but this is an inference I did not verify.

**Risk factors.**
- The main risk factor is parental consanguinity. All four TRACK families were consanguineous (PMID 34964109), as was the proband in the 2026 report.
- Turkish ancestry is a risk factor for the TRACK founder allele.
- No environmental risk factors are known.

**Protective factors, gene–environment interactions, modifiers.** None reported.

Allelic severity does appear to matter:
- The TRACK splice variant is described as causing "only partial loss-of-function of TSEN2" (PMC10357464).
- p.(Tyr309Cys) "was associated with severe clinical symptoms in both homozygous and compound heterozygous states" (Hayashi 2025, PMID 40858833, abstract).

Infections may trigger aHUS episodes. The 2026 proband first presented with fever and cough. Whether infection actually triggers episodes is not proven.

---

## 3. Phenotypes

The cohorts are too small for reliable frequencies. Counts are given where a source states them.

| Phenotype | HPO | Presentation / notes | Source |
|---|---|---|---|
| Microcephaly, often progressive | HP:0000252 (Microcephaly); HP:0000253 (Progressive microcephaly) | In both presentations; congenital/early, progressive in PCH2B; reported in all 6 TRACK patients | 23562994; 40858833; 34964109 |
| Hypoplasia of pons and cerebellum | HP:0012110 (Hypoplasia of the pons); HP:0001321 (Cerebellar hypoplasia) | PCH2B; MRI shows brainstem, cerebellar and vermis hypoplasia | 23562994 |
| Global developmental delay / intellectual disability | HP:0001263 (Global developmental delay); HP:0001249 (Intellectual disability) | Severe in PCH2B; TRACK has "growth and intellectual" impairment, but development was normal in the 2026 case | 34964109; DergiPark 2026 |
| Seizures (myoclonic-tonic, epilepsy) | HP:0001250 (Seizure); HP:0002123 (Generalized myoclonic seizure) | PCH2B; the 2026 TRACK case was on antiepileptics | 23562994; 40858833 |
| Hypotonia | HP:0001252 (Hypotonia) | "severe hypotonia" | 23562994 |
| Dystonia, chorea | HP:0001332 (Dystonia); HP:0002072 (Chorea) | Dystonia in the Hayashi patient; dyskinesia is typical of PCH2 overall (TSEN54 data) | 40858833; 20952379 |
| Cerebellar atrophy / cerebral involvement | HP:0002059 (Cerebral atrophy) | Bierhals noted cerebral involvement resembling PCH4 | 23562994 |
| Clonus, dysphagia, failure to thrive | HP:0002169 (Clonus); HP:0002015 (Dysphagia); HP:0001508 (Failure to thrive) | Disease Ontology description of PCH2B | [MGI OMIM:612389](https://www.informatics.jax.org/disease/OMIM:612389) |
| Craniofacial malformations | No exact HP term found | In all TRACK patients | 34964109 |
| Growth delay / short stature | HP:0001510 (Growth delay); HP:0004322 (Short stature) | TRACK | 34964109 |
| Atypical HUS / TMA | HP:0005575 (Hemolytic-uremic syndrome) | TRACK; childhood onset, in 6/6 | 34964109 |
| Microangiopathic hemolytic anemia | HP:0001937 (Microangiopathic hemolytic anemia) | TRACK | 34964109 (secondary summary) |
| Thrombocytopenia | HP:0001873 (Thrombocytopenia) | TRACK | same |
| Proteinuria | HP:0000093 (Proteinuria) | TRACK | same |
| Severe hypertension | HP:0000822 (Hypertension) | TRACK | same |
| End-stage kidney disease | HP:0003774 (Stage 5 chronic kidney disease) | TRACK; 4/6 at about 5–9.5 years in Table 1 | PMC10357464 |
| Cardiac involvement | HP:0001638 (Cardiomyopathy) as an approximation | Cardiac involvement in Durak 2023; left atrial dilation in the 2026 case | 37338178; DergiPark 2026 |

**Quality of life.** No formal quality-of-life studies were found. Impact can be inferred to be severe: profound neurodisability in PCH2B, and dependence on dialysis or transplantation in TRACK.

---

## 4. Genetic and molecular information

**Gene record.** TSEN2, HGNC:28422 (TSEN2), from the HGNC REST record:
- Location 3p25.2
- Entrez 80746; Ensembl ENSG00000154743
- OMIM 608753; UniProt Q8NCE0

**Reported variants** (all germline, biallelic)

| Variant | Type | Context | Source |
|---|---|---|---|
| Homozygous missense in a Pakistani patient (OMIM 608753.0001) | missense | First PCH2B case | 18711368; via [Phenodis](https://iegext02.helmholtz-munich.de/phenodis/disease/show/11419) |
| c.926A>G p.(Tyr309Cys), NM_025265.4 | missense, recurrent | Namavar family Pa1, in trans with a splice variant; Hayashi 2025 | 20952379; 40858833 |
| c.1048C>T p.(Arg350*) | nonsense (novel) | In trans with Y309C | 40858833 |
| c.934G>A p.(Gly312Arg) + c.691C>T p.(Gln231*) | missense + nonsense | Compound heterozygous, PCH2 | 23562994 |
| c.914‑5T>A, NM_001145394 (= c.1100‑5T>A in the 2026 report, see Section 2) | intronic splice-acceptor, founder | TRACK, homozygous | 34964109; DergiPark 2026 |

**Variant classification.** I did not retrieve ClinVar classifications.

**Functional consequences.** The mechanism is loss of function, hypomorphic in TRACK:
- The c.914‑5T>A variant creates an alternative acceptor site. Transcripts either skip exon 10 or insert two residues (Pro–Val), giving partial loss of function (PMC10357464).
- Hayashi 2025 modelled p.(Tyr309Cys) and reported that it "moderately destabilizes the TSEN2-TSEN54 interface" (abstract).

**Population data.** Allele frequencies (gnomAD) were not retrieved.

**Modifier genes, epigenetics, chromosomal abnormalities.** None reported.

---

## 5. Environmental information

- No environmental, lifestyle or infectious causes are known.
- A febrile respiratory illness came before aHUS presentation in one case (DergiPark 2026). This is anecdotal.

---

## 6. Mechanism and pathophysiology

**Ordered causal chain**

1. Biallelic TSEN2 variants **lead to** reduced amount or activity of the TSEN2 catalytic subunit. This is shown for the TRACK splice variant (PMC10357464). For p.Tyr309Cys it is predicted from structural modelling (PMID 40858833).
2. Reduced TSEN2 function **results in** impaired assembly or catalysis of the heterotetrameric TSEN complex (TSEN2/TSEN34/TSEN54/TSEN15).
   - Cryo-EM shows that TSEN54 together with regions of TSEN34 and TSEN2 recognizes the mature pre-tRNA body, and that TSEN2 and TSEN54 insertion loops cover the splice sites (Yuan 2023, PMID 37770519).
   - Pre-tRNA cleavage works by a "molecular ruler mechanism" (Zhang 2023, PMID 37028420).
   - The link between patient variants and these structural roles is partly inferred.
3. Impaired TSEN function **leads to** defective excision of introns from intron-containing pre-tRNAs (GO:0006388, tRNA splicing, via endonucleolytic cleavage and ligation). The result is an altered mature tRNA pool.
   - Demonstrated in patient blood: "Bulk RNA sequencing of peripheral blood cells of four affected individuals revealed abnormal tRNA transcripts" (34964109, abstract).
   - Loss of in vitro tRNA cleavage has been shown for TSEN15 variants (Breuss 2016, PMID 27392077). For TSEN2 this is inferred by analogy.
4. **Branch A, nervous system:** tRNA deficiency in neural progenitors and neurons **leads to** neuronal death, especially in the pons and cerebellum. This **results in** pontocerebellar hypoplasia, progressive microcephaly, developmental delay and seizures.
   - The cell-death step comes from tsen54 zebrafish models (increased brain cell death, PMID 21273289) and Drosophila Tsen54 mutants (apoptosis, smaller brain lobes, PMID 35132432).
   - For TSEN2 it is inferred.
5. **Branch B, vascular and kidney (TRACK, hypomorphic splice allele):** TSEN2 deficiency in endothelium **leads to** endothelial dysfunction and thrombotic microangiopathy. This **results in** aHUS (hemolysis, thrombocytopenia, hypertension, proteinuria) and progressive kidney failure.
   - The authors propose linking "tRNA biology with vascular endothelial homeostasis."
   - Zebrafish tsen2 exon‑10 morphants show blood pooling, abnormal vessel branching, enlarged pericardium and kidney cysts/edema (PMC10357464).
   - The endothelial mechanism is hypothesized, not proven. Lack of benefit from plasma exchange (Durak 2023, PMID 37338178) suggests that circulating complement-factor deficiency is not the main driver. That is an inference.
6. **Branch C, craniofacial and growth:** developmental tRNA deficiency **leads to** craniofacial malformation and growth delay. Zebrafish morphants had a smaller anterior cranium. The mechanism is unknown.

Why the splice allele produces kidney and vascular disease while PCH2B missense alleles mainly produce brain disease is unexplained.

**Ontology terms**
- **GO:** GO:0006388 (tRNA splicing, via endonucleolytic cleavage and ligation); GO:0000213 (tRNA-intron lyase activity); GO:0000214 (tRNA-intron endonuclease complex); GO:0008033 (tRNA processing); GO:0006397 (mRNA processing); GO:0005634 (nucleus); GO:0005730 (nucleolus). TSEN's role in mRNA processing and its nucleolar location come from general TSEN biology and were not verified in this session.
- **CL:** CL:0011020 (neural progenitor cell); CL:0000540 (neuron); CL:0001031 (cerebellar granule cell); CL:0000121 (Purkinje cell); CL:0000115 (endothelial cell); CL:0002188 (glomerular endothelial cell); CL:0000232 (erythrocyte) and CL:0000233 (platelet) as consumed or damaged cells in TMA.

**Molecular profiling.** The only data is bulk blood RNA-seq showing abnormal tRNA transcripts (34964109). I found no proteomic, metabolomic, single-cell or CRISPR data.

---

## 7. Anatomical structures affected

- **Primary organs:**
  - UBERON:0000955 (brain), especially UBERON:0000988 (pons) and UBERON:0002037 (cerebellum); also UBERON:0000956 (cerebral cortex) (PMID 23562994).
  - UBERON:0002113 (kidney), specifically UBERON:0000074 (renal glomerulus) through TMA.
  - UBERON:0004638 (blood vessel endothelium).
- **Secondary involvement:**
  - Heart (cardiac involvement, left atrial dilation).
  - Craniofacial skeleton.
  - Hematologic system (hemolysis, thrombocytopenia).
- **Subcellular:** GO:0000214 (tRNA-intron endonuclease complex), nucleus.
- **Laterality:** bilateral and symmetric (developmental and systemic).

---

## 8. Temporal development

- **Onset:**
  - PCH2B starts prenatally or congenitally (PCH2 is described as having prenatal onset, PMID 18711368).
  - In TRACK, microcephaly and dysmorphism are present early. aHUS starts in childhood, for example at 2.5 years in the 2026 case.
- **Progression:**
  - Microcephaly in PCH2B is progressive.
  - In TRACK, kidney disease progresses to ESKD at about 5–9.5 years (PMC10357464, Table 1).
- **Remission:** none spontaneous. Eculizumab did not prevent progression in the reports summarized in Section 12.
- **Critical period:** early childhood, before ESKD, may be the window for kidney-protective treatment. This is speculative.

---

## 9. Inheritance and population

- **Inheritance:** autosomal recessive ([Phenodis](https://iegext02.helmholtz-munich.de/phenodis/disease/show/11419); PMID 34964109).
- **Prevalence:** unknown, and very rare.
  - "very few cases of TSEN2-related PCH2B reported to date" (Hayashi 2025, abstract).
  - In the Namavar PCH cohort of 169 patients from 141 families, TSEN2 accounted for a small minority. A secondary summary says 3 individuals (1.8%); I did not verify that figure against the paper (PMID 20952379).
  - TSEN54 causes most PCH2 ("Most patients with PCH2 have mutations in TSEN54, with occasional mutations found in TSEN34 or TSEN2", Graham 2010, PMID 20803644, abstract).
- **Founder effect:** the TRACK c.914‑5T>A variant is a Turkish founder allele (34964109; DergiPark 2026; Durak 2023 is also from Turkey).
- **Consanguinity:** frequent.
- **Penetrance and expressivity:** penetrance is presumably complete. Expressivity varies: one TRACK patient had normal development (DergiPark 2026).
- **Other parameters:** no anticipation is expected; germline mosaicism and carrier frequency were not reported.
- **Sex ratio:** the 2026 case was male and the Durak case female. No ratio can be derived.

---

## 10. Diagnostics

- **Imaging:**
  - Brain MRI shows pontine and cerebellar hypoplasia, and sometimes cerebral involvement (PMID 23562994).
  - Prenatal imaging diagnosis of PCH2 is discussed in Graham 2010 (PMID 20803644).
- **Laboratory tests for TMA in TRACK:** blood counts (anemia, thrombocytopenia), hemolysis markers, proteinuria and kidney function. The 2026 case had "labs consistent with thrombotic microangiopathy."
- **Genetic testing:**
  - Exome sequencing identified the variant in the 2026 case.
  - Panels covering PCH genes (TSEN54, TSEN2, TSEN34, TSEN15, RARS2, CLP1, among others) and aHUS genes should include TSEN2. TSEN2 is now listed among non-complement aHUS genes alongside DGKE and INF2 (Gülhan 2024, PMID 38523374, abstract).
  - Intronic coverage matters: the founder variant sits at position −5, so exome pipelines must capture near-splice intronic positions. That is an inference.
  - RT-PCR or RNA-seq can confirm splicing effects (PMID 34964109).
- **Not relevant:** CMA, karyotype, FISH, mtDNA and repeat testing.
- **Differential diagnosis:**
  - PCH2A (TSEN54) and PCH2C (TSEN34), distinguished genetically.
  - Other PCH types, such as RARS2-related PCH1/6.
  - Complement-mediated aHUS (CFH, CFI, MCP and others) and DGKE nephropathy.
  - The combination of microcephaly/craniofacial anomalies with TMA points to TRACK.
- **Screening:** no newborn screening. Cascade or carrier testing is possible in families.

---

## 11. Outcome and prognosis

- **PCH2B:** a severe neurodegenerative course. Long-term survival data specific to TSEN2 are lacking.
- **TRACK (Canpolat Table 1, n=6):**
  - 2 died (at 11.5 and about 12.75 years).
  - 2 were alive with functioning kidney transplants (ages 12 and 10.25).
  - The others were on peritoneal dialysis or hemodialysis (PMC10357464).
- **2026 case:** alive at 6 years on peritoneal dialysis. Two siblings with similar features died with early renal failure.
- **Complications:** ESKD, severe hypertension, cardiac involvement, epilepsy.
- **Prognostic factors:**
  - Allele type: the splice hypomorph gives the TRACK phenotype.
  - p.Tyr309Cys is associated with severe PCH (PMID 40858833).
- **Biomarkers and quality-of-life data:** none validated or measured.

---

## 12. Treatment

There is no disease-specific therapy. Treatment is supportive.

- **Eculizumab, NCIT:C48386 (Eculizumab):**
  - The 2026 patient receives it every two weeks.
  - A secondary search summary said eculizumab was tried in several cases but all patients still progressed to kidney failure, with one relapse during treatment. I could not trace that statement to a primary source, so it is unverified.
- **Plasmapheresis, NCIT:C15304 (Plasmapheresis):** failed in Durak 2023. The authors conclude it "may not be beneficial in some cases of aHUS, especially due to genetic mutations" (37338178, paraphrased from a search snippet).
- **Kidney replacement:**
  - NCIT:C15297 (Peritoneal Dialysis); NCIT:C15248 (Hemodialysis).
  - NCIT:C15265 (Kidney Transplantation): 2 TRACK patients had functioning grafts (PMC10357464). The search summary also reported that TMA recurred on day 3 after transplant in one patient. That is unverified.
- **Neurologic and supportive care** for PCH2B is general PCH practice, not TSEN2-specific evidence:
  - NCIT:C264 (Anticonvulsant Agent)
  - NCIT:C52006 (Gastrostomy) for dysphagia
  - NCIT:C15302 (Physical Therapy)
  - Antihypertensives
- **Gene, RNA or cell therapy; clinical trials:** none identified.
- **Pharmacogenomics:** not applicable.

---

## 13. Prevention

- **Primary prevention:** genetic counseling for the 25% recurrence risk to carrier parents; carrier testing of relatives; prenatal or preimplantation diagnosis once familial variants are known. Founder-variant testing is relevant in Turkish consanguineous families.
- **Secondary prevention:** early kidney and blood monitoring (blood pressure, urinalysis, hemolysis markers) in confirmed TRACK patients. This is reasoned from the natural history, not from a guideline.
- **Tertiary prevention:** blood pressure control, seizure control, nutritional support, and transplant planning.
- **Not applicable:** vaccines, public-health measures, environmental measures.

---

## 14. Other species and natural disease

- No naturally occurring TSEN2 disease is recorded in animals.
- **Orthologs:**
  - Mouse *Tsen2*: MGI:2141599, NCBI Gene 381802, NCBITaxon:10090 (Mus musculus). Alliance notes: "Human ortholog(s) of this gene implicated in pontocerebellar hypoplasia type 2B."
  - Zebrafish tsen2 (NCBITaxon:7955, Danio rerio) was used experimentally, but I did not retrieve its ZFIN or NCBI Gene ID.
- **Conservation:** TSEN is related to archaeal splicing endonucleases (PMID 37770519).
- **Zoonotic relevance:** none.

---

## 15. Model organisms

| Model | Details | Recapitulation | Source |
|---|---|---|---|
| Zebrafish tsen2 splice-blocking morpholino (exon 10 skipping), in Tg(fli1:EGFP) | Transient knockdown | Smaller forebrain and midbrain, smaller anterior cranium, blood pooling, abnormal vessel branching, enlarged pericardium, kidney cysts and edema at 7 dpf. "produced phenotypes similar to human patients" | 34964109; [ZFIN ZDB-PUB-211230-53](https://zfin.org/ZDB-PUB-211230-53) |
| Zebrafish tsen54 morphants and ENU stop mutant (related gene) | Knockdown; mutant | Loss of brain structural definition, increased brain cell death, mutants die by 9 dpf | Kasher 2011, PMID 21273289 ([ZFIN](https://zfin.org/ZDB-PUB-110131-36)) |
| *Drosophila melanogaster* (NCBITaxon:7227) Tsen54 and cbc (CLP1) mutants | Loss-of-function alleles | Reduced viability, locomotion and brain lobe volume; apoptosis. Tsen2 RNAi had little effect on adult viability | Schmidt 2022, PMID 35132432 ([PMC8935212](https://pmc.ncbi.nlm.nih.gov/articles/PMC8935212)) |
| Mouse Tsen2 | No published model found; IMPC phenotype query returned nothing | — | IMPC Solr |
| Human brain organoids (TSEN54 founder variant, PCH2A) | Reported in a KIT thesis I could not open | — | [KIT](https://publikationen.bibliothek.kit.edu/1000178164/156484983) |

**Limitations.**
- Morpholino data can include off-target effects.
- No stable TSEN2 vertebrate genetic model exists.
- The kidney and endothelial mechanism has not been tested in mammals.

---

## Key references (PMIDs)

- **18711368**: Budde BS et al., *Nat Genet* 2008. TSEN mutations cause PCH2/PCH4.
- **20952379**: Namavar Y et al., *Brain* 2011. PCH cohort, new TSEN2 variants.
- **20803644**: Graham JM Jr et al., *Am J Med Genet A* 2010. PCH2 imaging and prenatal diagnosis.
- **23562994**: Bierhals T et al., *Eur J Med Genet* 2013. TSEN2 PCH2 review plus two variants.
- **34964109**: Canpolat N et al., *Clin Genet* 2022 (PMC10357464). TRACK syndrome.
- **37338178**: Durak C et al., *J Clin Apher* 2023. Plasma exchange failure in TRACK.
- **38523374**: Gülhan B, *Turk J Pediatr* 2024. Pediatric HUS review naming TSEN2.
- **40858833**: Hayashi Y et al., *J Hum Genet* 2025. Biallelic TSEN2 PCH2, p.(Tyr309Cys)/p.(Arg350*).
- **41621844**: Lin X et al., 2026 (in Chinese). Compound-heterozygous TSEN2 PCH2B. Abstract not read.
- **37028420** (Zhang 2023, *Mol Cell*) and **37770519** (Yuan 2023, *Nat Commun*): TSEN cryo-EM structures.
- **27392077**: Breuss 2016. TSEN15 PCH, loss of tRNA cleavage.
- **21273289**: Kasher 2011. Zebrafish tsen54.
- **35132432**: Schmidt 2022. Drosophila PCH model.
- DergiPark 2026, DOI 10.21765/pprjournal.1833482: TRACK case report with the c.1100‑5T>A numbering.

**Gaps I could not fill in this session:** Orphanet, ICD and MeSH codes; ClinVar classifications; gnomAD allele frequencies; full TRACK treatment details (eculizumab response, post-transplant recurrence), which are in the parts of Canpolat 2022 and Durak 2023 I could not read; and the exact relationship between the c.914‑5T>A and c.1100‑5T>A numberings.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 16 |
| Resolved | 16 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 4 |
| Quoted claims found in source | 4 |
| Quoted claims **not** found in source | 0 |
| References weighed for topical relevance | 16 |
| On topic | 7 |
| Off topic | 0 |

All extracted references resolved successfully.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 65 |
| Resolved | 62 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 2 |
| Terms whose name was checked | 43 |
| Terms named correctly | 43 |
| Terms named as a **different** term | 0 |

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `OMIM:612389` (4 mentions)
- `MGI:2141599` (1 mention)

62 of 65 terms resolved to a current term; the rest could not be looked up either way.