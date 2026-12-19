---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-03T22:33:20.293302'
end_time: '2026-12-03T22:38:28.126366'
duration_seconds: 307.83
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: ZFHX3-Related Epilepsy
  mondo_id: MONDO:0980988
  category: Mendelian
  causal_genes: ZFHX3
  omim_id: OMIM:621500
  synonyms: EIG20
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
  web_search_requests: 2
  num_turns: 9
  total_cost_usd: 0.7050097550000001
  session_id: 1d283ff8-cfa6-4d15-ae49-a8c7f8184f82
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 23
  retrieval_calls: 21
  assistant_text_blocks: 2
citation_count: 5
reference_validation:
  total_references: 10
  verified: 10
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 2
  quotes_valid: 2
  relevance_assessed: 10
  on_topic: 4
  validator_version: 0.8.0
term_validation:
  total_terms: 30
  verified: 27
  not_found: 0
  obsolete: 1
  unverifiable: 2
  confabulation_rate: 0.0
  labels_checked: 11
  labels_matching: 2
  labels_mismatched: 2
  mislabelled_terms:
  - term_id: MONDO:0980988
    reported_labels:
    - MONDO
    ontology_label: epilepsy, idiopathic generalized 20
  - term_id: UBERON:0016525
    reported_labels:
    - 'Cortical regions** implied by EEG foci: frontal'
    ontology_label: frontal lobe
  labels_variant: 7
  obsolete_terms:
  - term_id: CL:0008030
    ontology_label: obsolete excitatory neuron
  unresolvable_prefixes:
  - OMIM
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** ZFHX3-Related Epilepsy
- **MONDO ID:** MONDO:0980988 (if available)
- **Causal gene(s):** ZFHX3
- **OMIM:** OMIM:621500
- **Synonyms:** EIG20
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **ZFHX3-Related Epilepsy** covering all of the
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

Quick update: I've confirmed the core primary source (He et al. 2024, J Med Genet, PMID 38508705) and the FlyBase/DO records. Next I'm getting the full abstract and details on ZFHX3 biology.

# ZFHX3-Related Epilepsy (EIG20; OMIM 621500): Research Report

**How this report reads the request.** This report covers the autosomal recessive epilepsy caused by **biallelic (compound heterozygous) variants in *ZFHX3*** (zinc finger homeobox 3, chromosome 16q22). OMIM lists it as #621500, "Epilepsy, idiopathic generalized, 20" (EIG20). Three other *ZFHX3* conditions are not this disease. They appear only for mechanistic context and to help with differential diagnosis:
- dominant *ZFHX3* haploinsufficiency syndromic intellectual disability;
- spinocerebellar ataxia type 4 (SCA4), caused by a GGC repeat expansion;
- atrial-fibrillation association.

**Evidence base.** The disease was defined from one primary study: He et al., *J Med Genet* 2024;61(7):652–660, PMID 38508705, PMC11228202, DOI 10.1136/jmg-2023-109725 ([PubMed](https://pubmed.ncbi.nlm.nih.gov/38508705/); [medRxiv preprint](https://www.medrxiv.org/content/10.1101/2023.07.16.23292551.full.pdf); [JMG blog](https://blogs.bmj.com/jmg/2024/03/21/zfhx3-variants-cause-childhood-partial-epilepsy-and-infantile-spasms-with-favorable-outcomes/)). It describes 8 patients. Every population-level statement below (frequencies, prognosis) therefore rests on n = 8.

**Retrieval caveats.**
- I could not fetch the PubMed page or the medRxiv PDF directly; both were blocked. I read the article's metadata and full text through Europe PMC.
- The Table 1 rows for cases 1–5 were read verbatim. Details for cases 6–8, the burden statistics and the Drosophila numbers come from a machine-extracted summary of the rest of the full text. They are marked **[unverified]** and should be checked against PMC11228202 before curation.
- The PubMed abstract could only be quoted in short excerpts.
- I did not retrieve MONDO:0980988, HGNC or NCBI Gene IDs. They are flagged where used.

---

## 1. Disease Information

**Overview.** EIG20 is an autosomal recessive childhood-onset epilepsy. Seizures are mainly focal (partial) and can become secondarily generalized tonic-clonic seizures. Some patients have developmental and epileptic encephalopathy (DEE) with infantile spasms or non-convulsive status epilepticus.
- The Disease Ontology/MGI definition, derived from OMIM, describes partial epilepsy with onset "usually early in the first decade", evolving to complex partial and secondarily generalized tonic-clonic seizures, with focal and sometimes diffuse EEG abnormalities. It states the disease "has_material_basis_in compound heterozygous mutation in the ZFHX3 gene on chromosome 16q22" ([MGI/DO](https://www.informatics.jax.org/disease/OMIM:621500)).
- FlyBase summarizes the OMIM text this way: onset is usually early in the first decade, though early-teenage onset has been reported. Most patients develop normally, but some with severe, frequent seizures have global developmental delay ([FlyBase FBhh0001620](https://flybase.org/reports/FBhh0001620)).

**Naming caveat.** The OMIM title says "idiopathic generalized", but the seizures described are focal, with secondary generalization.

**Identifiers**

| Resource | ID | Status |
|---|---|---|
| OMIM | #621500 | Retrieved (MGI, FlyBase) |
| Disease Ontology | DOID:0070783, "idiopathic generalized epilepsy 20" | Retrieved ([MGI](https://www.informatics.jax.org/disease/OMIM:621500)) |
| FlyBase human disease | FBhh0001620; parent FBhh0001648 | Retrieved |
| MONDO | MONDO:0980988 | From the request; not verified in this session |
| Orphanet / ICD-10 / ICD-11 / MeSH | No disease-specific entry found | Use generic epilepsy codes, e.g. ICD-10 G40.x; MeSH "Epilepsy" |

**Synonyms:** EIG20; epilepsy, idiopathic generalized, 20; ZFHX3-related childhood partial epilepsy.

**Source type:** The description comes from aggregated case-level data (one trio-exome cohort), not from EHR data.

## 2. Etiology

**Cause.** The cause is biallelic germline *ZFHX3* variants, mostly missense. In He et al. 2024, trio exome sequencing of 378 children with partial epilepsy found **"Compound heterozygous ZFHX3 variants … in eight unrelated cases"**. The authors concluded that **"ZFHX3 is a novel causative gene of childhood partial epilepsy and DEE"** (PMID 38508705).

**Genetic evidence**
- The burden of *ZFHX3* variants was significantly higher in cases than in controls (PMID 38508705).
- [unverified] Detailed statistics:
  - compound heterozygotes in 8/378 cases vs 5/1942 asymptomatic parents, p = 2.80×10⁻⁴;
  - vs gnomAD co-occurrence, p = 2.70×10⁻¹⁹;
  - aggregate-frequency comparison with Epi25 controls, p = 3.56×10⁻¹⁸;
  - recessive burden vs ExAC East Asian, p = 8.52×10⁻⁷ (Bonferroni-corrected p = 0.017).

**Other factors**
- **Risk factors:** Having two parents who carry *ZFHX3* variants. Each parent in the study was a heterozygous, unaffected carrier. No environmental risk factors have been reported.
- **Protective factors:** None reported. Indirectly, the authors propose that *ZFHX3* expression falls after birth, which may explain the favourable course (see §8).
- **Gene–environment interactions:** None reported. No CTD or GxE data are specific to this disease.

## 3. Phenotypes

All frequencies are out of n = 8 (PMID 38508705; case 6–8 data [unverified]).

| Phenotype | HPO (suggested) | Frequency | Onset / course |
|---|---|---|---|
| Focal-onset seizures | HP:0007359 | 8/8 | Infancy to early adolescence; [unverified] range 5 mo–13 y, median 5 y |
| Focal to bilateral tonic-clonic seizures (sGTCS) | HP:0007334 | At least 3/8 (cases 1, 2, 5) | 1–2/year to 1–5/month |
| Focal impaired-awareness (complex partial) seizures | HP:0002384 | At least 3/8 (cases 3, 4, 5) | — |
| Infantile/epileptic spasms | HP:0012469 | 2/8 | Infancy; one case had >10 events/day (case 4) |
| Non-convulsive status epilepticus | HP:0032661 | 1/8 | Frequent episodes |
| Developmental and epileptic encephalopathy | HP:0200134 | 3/8 (cases 4, 6, 7) | Infancy or toddlerhood |
| Global developmental delay | HP:0001263 | 3/8 | Linked to severe, frequent seizures |
| Abnormal EEG: focal/multifocal spike-slow or sharp-slow waves, frontal/temporal/occipital; polyspike-slow | HP:0002353; HP:0011185 | 8/8 | Interictal |
| Normal brain MRI | Negative finding | [unverified] 8/8 | — |

- **Severity spectrum:** 5/8 had mild partial epilepsy; 3/8 had DEE (PMID 38508705).
- **Quality of life:** No QoL instruments (EQ-5D, PedsQL) have been reported. The main burden is likely in the DEE subgroup (developmental delay), since all patients became seizure-free.

## 4. Genetic/Molecular Information

**Gene.** *ZFHX3* (synonym ATBF1) on 16q22.
- HGNC:777 and NCBI Gene 3104 were not retrieved in this session and must be verified.
- Reference transcript: **NM_006885.4** (PMID 38508705).
- Constraint [unverified]: pLI 0.997, LOEUF 0.147, pHaplo 1. In other words, the gene is highly intolerant of heterozygous loss of function.

**Reported variants (He et al. 2024, NM_006885.4)**

| Case | Allele 1 | Allele 2 | Sex / onset | Diagnosis | ASMs → outcome |
|---|---|---|---|---|---|
| 1 | c.314C>T p.Pro105Leu | c.2282G>C p.Gly761Ala | M / childhood | PE (sGTCS) | LEV → seizure-free 1 y |
| 2 | c.2419G>A p.Glu807Lys | c.10853C>A p.Pro3618Gln | F / childhood | PE | LTG → seizure-free 1.5 y |
| 3 | c.2671T>C p.Phe891Leu | c.9583_9584insT p.Pro3195LeufsTer44 | M / toddler | PE (CPS) | OXC → seizure-free 1 y |
| 4 | c.2686G>A p.Ala896Thr | c.10439C>T p.Ala3480Val | M / infant | DEE (spasms + CPS), GDD | LEV + LTG → seizure-free 2 y |
| 5 | c.4125_4127del p.Ala1376del | c.10853C>A p.Pro3618Gln | M / childhood | PE | OXC + VPA → seizure-free 5 y |
| 6 [unverified] | c.5152A>C p.Met1718Leu | c.10510G>C p.Val3504Leu | M / toddler | DEE, GDD | VPA, LEV, LTG |
| 7 [unverified] | c.6161C>T p.Ala2054Val | c.10445G>T p.Ser3482Ile | M / infant | DEE, GDD | VPA, PER, LEV |
| 8 [unverified] | c.10445G>T p.Ser3482Ile | c.10853C>A p.Pro3618Gln | F / childhood | PE | TPM |

PE = partial epilepsy; DEE = developmental and epileptic encephalopathy; GDD = global developmental delay. Drug abbreviations are expanded in §12.

**Variant classes**
- The 16 alleles comprise 13 distinct variants: 11 missense, 1 frameshift and 1 in-frame deletion (PMID 38508705).
- Recurrent alleles: p.Pro3618Gln (3 cases) and p.Ser3482Ile (2 cases).
- Genotype–phenotype: the abstract reports that patients with variants at the C-/N-terminal ends had milder epilepsy ([FlyBase](https://flybase.org/reports/FBhh0001620)).

**Origin and frequency**
- All variants are germline and inherited: "All of the ZFHX3 compound heterozygous variants were inherited from their asymptomatic parents" (PMC11228202).
- All variants were absent from gnomAD or rare (MAF < 0.005). [unverified] p.Pro3618Gln MAF is 0.000301.

**ClinVar/ACMG:** I did not retrieve ClinVar classifications for these alleles.

**Functional consequence** (inferred, not demonstrated)
- Hypomorphic, partial loss of function. The authors argue that biallelic null alleles may be lethal, so missense/hypomorphic combinations cause epilepsy.
- In silico modelling predicted that 6 missense variants reduce protein stability and 2 alter hydrogen bonding [unverified].
- **Contrast with the dominant disorder:** heterozygous truncating variants or deletions cause a *dominant* syndromic intellectual disability. Pérez Baca et al. 2024, *Am J Hum Genet* 111:509–528, PMID 38412861, describe 42 individuals with "protein-truncating variants (PTVs) or (partial) deletions of ZFHX3". This means the EIG20 parental carriers are mostly missense carriers, not LoF carriers.

**Modifier genes, epigenetics, chromosomal abnormalities**
- No modifier genes or epigenetic data have been reported for EIG20.
- *ZFHX3* LoF (the dominant ID disorder) causes a specific whole-blood DNA methylation episignature (PMID 38412861). Whether this applies to biallelic missense EIG20 has not been tested.
- (Partial) *ZFHX3* deletions at 16q22 cause the dominant ID syndrome, not EIG20 (PMID 38412861).

## 5. Environmental Information

No environmental, lifestyle or infectious factors have been reported. As in other epilepsies, sleep deprivation and fever could act as general seizure triggers, but none were documented in this cohort. This section does not apply as a cause.

## 6. Mechanism / Pathophysiology

**Causal chain**

1. Biallelic hypomorphic *ZFHX3* variants (mostly missense, one allele from each carrier parent) **lead to** reduced or altered function of the ZFHX3 transcription factor. *Inferred* from in silico stability predictions; no functional assay of the human variants has been published (PMID 38508705).
2. Reduced ZFHX3 function **results in** dysregulated transcription of its neuronal targets. ZFHX3 binds AT motifs (PMID 26232227), mainly at promoters of nervous-system genes, and interacts with the BAF chromatin-remodelling complex and the cleavage/polyadenylation complex (PMID 38412861). *Inferred* for EIG20; shown for ZFHX3 in general.
3. Altered neuronal gene programmes during development **lead to** neuronal hyperexcitability. *Shown in Drosophila:* knocking down the fly orthologue *zfh2* increased spontaneous EPSP frequency in excitatory projection neurons ([unverified] 0.63 vs 0.10 Hz, p < 0.0001) (PMID 38508705).
4. Hyperexcitability **results in** seizures. In flies, knockdown increased bang-sensitive seizure-like behaviour ([unverified] 18.7% vs about 4–7% in controls) and prolonged recovery (PMID 38508705). In humans this appears as focal seizures that may generalize.
   - **4a. Mild branch** (C-/N-terminal variants): focal epilepsy with normal development.
   - **4b. Severe branch:** frequent seizures (spasms or NCSE) **lead to** DEE with global developmental delay.
5. *ZFHX3* orthologue expression is high in embryonic stages and "decreased dramatically after birth" (summarised from PMID 38508705). The authors propose this **leads to** age-related waning of the defect, and therefore to seizure freedom on standard ASMs. This step is a *hypothesis, not tested*.

**Checklist detail**
- **Pathways:** The authors cite Hippo/YAP and mTOR as ZFHX3 targets, but neither was tested in EIG20.
- **Circadian transcriptional axis:** ZFHX3 sets circadian period through AT-motif regulation of SCN neuropeptides (Parsons et al., *Cell* 2015;162:607–621, PMID 26232227).
- **Protein:** ZFHX3 is a large nuclear protein with multiple zinc fingers and homeodomains. Its nuclear levels rise during brain development (PMID 38412861).
- **Metabolic, immune and tissue-damage mechanisms:** none reported.
- **Omics:** none from EIG20 patients. ChIP-seq (ZFHX3 binding) and blood episignature data exist for the dominant disorder only (PMID 38412861).

**Suggested GO terms**
- GO:0006357 regulation of transcription by RNA polymerase II
- GO:0030182 neuron differentiation
- GO:0042752 regulation of circadian rhythm
- GO:0019228 neuronal action potential / regulation of neuronal excitability (approximate)
- GO:0007268 chemical synaptic transmission

**Suggested CL terms**
- CL:0000540 neuron
- CL:0008030 glutamatergic (excitatory) neuron
- CL:0000598 pyramidal neuron (inferred; not tested)

## 7. Anatomical Structures Affected

- **Organ and system:** the brain (UBERON:0000955) and central nervous system (UBERON:0001017).
- **Cortical regions** implied by EEG foci: frontal (UBERON:0016525), temporal (UBERON:0016538) and occipital lobes (UBERON:0002021) (PMID 38508705).
- **Structural brain changes:** none; MRI was normal [unverified].
- **Cell level:** cortical neurons, inferred from excitatory-neuron hyperactivity in flies.
- **Subcellular:** nucleus (GO:0005634) and chromatin (GO:0000785) (PMID 38412861).
- **Lateralization:** variable — unilateral right- or left-sided foci, bilateral, or diffuse.
- **Other organs:** no extra-neurological involvement has been reported in EIG20. Dominant *ZFHX3* disorders include short stature, brachydactyly and cleft palate (PMID 38412861). A 2026 case report describes arrhythmia (PMID 41871970).

## 8. Temporal Development

- **Onset:** infancy to early adolescence; [unverified] 5 months–13 years, median about 5 years. Infant onset is associated with spasms and DEE. Onset is paroxysmal.
- **Course:** epileptic, not progressive. All 8 patients became seizure-free on antiseizure medication. The 3 DEE patients did so "without ACTH or steroids", with 1–5 years of seizure freedom at report (PMID 38508705). Remission was treatment-associated.
- **Duration and long-term outcome:** unknown. Age at last follow-up was not given, and there are no adult or long-term data.
- **Critical period:** infancy and early childhood, when *ZFHX3* expression is highest. Early seizure control may reduce developmental impact (inferred).

## 9. Inheritance and Population

- **Inheritance:** autosomal recessive, by compound heterozygosity ([FlyBase](https://flybase.org/reports/FBhh0001620); PMID 38508705). Carrier parents are asymptomatic.
- **Penetrance and expressivity:** biallelic penetrance is unknown. Expressivity is variable, from mild focal epilepsy to DEE.
- **Not reported:** anticipation (SCA4 shows anticipation, PMID 38035881, but that is a different mechanism), germline mosaicism, consanguinity and founder effects.
- **Epidemiology:** no prevalence or incidence data. In one Chinese partial-epilepsy cohort, 8/378 (2.1%) cases had biallelic *ZFHX3* variants (PMID 38508705).
- **Populations:** all reported patients are Chinese (Guangzhou cohort). The sex ratio is 6 M : 2 F [partly unverified].
- **Carrier frequency:** not established. Individual variants have MAF < 0.005.

## 10. Diagnostics

- **Genetic testing:** exome sequencing, ideally trio-based, is the method that found the disease. Phasing (parental testing) is essential to confirm compound heterozygosity. *ZFHX3* is a very large gene, about 3,700 codons, rich in rare missense variants. Interpretation therefore needs strict frequency filtering and phase confirmation.
- **Copy-number testing:** chromosomal microarray detects 16q22 deletions. These point to the dominant ID syndrome, not EIG20.
- **SCA4 repeat:** long-read sequencing or repeat-primed PCR detects the GGC expansion (PMIDs 38035881, 38684900). This is not relevant to EIG20 except in differential diagnosis.
- **EEG:** focal or multifocal spike-slow or sharp-slow waves; polyspike-slow in DEE.
- **MRI:** normal (supports a non-lesional cause).
- **Biomarkers, labs, omics:** none. A blood DNA-methylation episignature exists for *ZFHX3* haploinsufficiency (PMID 38412861) and could help separate that disorder from EIG20.
- **Clinical criteria:** none specific. Use ILAE seizure and epilepsy classification.
- **Differential diagnosis:**
  - other childhood focal epilepsies, e.g. self-limited epilepsy with centrotemporal spikes;
  - other genetic DEE/infantile-spasm syndromes;
  - dominant *ZFHX3* syndromic ID (heterozygous PTV or deletion, with dysmorphism and short stature);
  - SCA4 (adult-onset ataxia, GGC expansion).
- **Screening:** no newborn or population screening. Cascade testing of siblings is possible.

## 11. Outcome/Prognosis

- **Seizures:** favourable — 8/8 seizure-free on antiseizure medication (PMID 38508705). There are no mortality, survival or SUDEP data.
- **Development:**
  - The 5 patients with mild partial epilepsy had normal development (case 8 [unverified]).
  - 3/8 with DEE had global developmental delay. Their long-term cognitive outcome is unknown.
- **Prognostic factors** (inferred): infant onset, spasms or NCSE, and frequent seizures predict DEE and developmental delay. Variant position may also matter (C-/N-terminal variants were milder).
- **Quality of life:** no data.

## 12. Treatment

**Standard antiseizure medications** (PMID 38508705). Single drugs worked in mild cases; combinations were used in DEE.

| Drug | Use in the cohort | Suggested NCIT term |
|---|---|---|
| Levetiracetam (LEV) | Cases 1, 4, 6, 7 | Levetiracetam |
| Lamotrigine (LTG) | Cases 2, 4, 6 | Lamotrigine |
| Oxcarbazepine (OXC) | Cases 3, 5 | Oxcarbazepine |
| Valproate (VPA) | Cases 5, 6, 7 | Valproic acid |
| Perampanel (PER) | Case 7 | Perampanel |
| Topiramate (TPM) | Case 8 | Topiramate |

- **Infantile spasms:** controlled without ACTH or corticosteroids.
- **Not reported:** response-rate statistics beyond 8/8 seizure freedom, adverse-event data, pharmacogenomic guidance specific to *ZFHX3*, epilepsy surgery, gene therapy, ASOs, and clinical trials. A ClinicalTrials.gov search for *ZFHX3* epilepsy found no NCT records.
- **Supportive care:** developmental therapy (PT, OT, speech) for the DEE subgroup — general practice, not studied specifically.

## 13. Prevention

- **Primary prevention:** not applicable except through reproductive options.
- **Genetic counselling:** two carrier parents have a 25% recurrence risk per pregnancy. Prenatal or preimplantation testing is possible once both familial variants are known. A heterozygous *carrier* of a *ZFHX3* **truncating** variant is different: that person is at risk of the dominant ID disorder, not a silent carrier (PMID 38412861).
- **Tertiary prevention:** early diagnosis and ASM treatment to limit the developmental impact of frequent seizures (inferred).

## 14. Other Species / Natural Disease

- **Natural disease:** none found; no OMIA entry was identified.
- **Fly orthologue:** Drosophila *zfh2* (FBgn0004607, *D. melanogaster*, NCBITaxon:7227). FlyBase scores it a high-scoring orthologue of ZFHX3/ZFHX4 ([FlyBase](https://flybase.org/reports/FBhh0001620)).
- **Mouse orthologue:** *Zfhx3* (*Mus musculus*, NCBITaxon:10090), with well-studied circadian functions (PMID 26232227).
- **Conservation:** AT-motif transcriptional regulation and roles in neural development appear conserved.
- **Zoonotic or cross-species transmission:** not applicable.

## 15. Model Organisms

**Drosophila** (PMID 38508705)
- *Model:* ubiquitous RNAi knockdown of *zfh2* (UAS-Zfh2-RNAi TH01656.N × tub-Gal4).
- *Recapitulates:* seizure-like bang sensitivity, longer recovery, and higher sEPSP frequency in projection neurons.
- *Does not show:* any change in larval body length [unverified].
- *Limitations:* knockdown rather than patient alleles; an invertebrate brain; no developmental phenotype.
- *Annotation oddity:* FlyBase annotates the related line zfh2^HMC03043 to SCA4 rather than to EIG20.

**Mouse**
- *Zfhx3^Sci* ("short circuit") is a dominant missense allele that shortens circadian period and reduces AT-motif activation (PMID 26232227).
- Another *Zfhx3* missense mutant impairs growth and hypothalamic gene expression (PMID 37713040).
- No epilepsy phenotype has been reported in mouse *Zfhx3* models, and MGI lists 0 models for OMIM:621500 ([MGI](https://www.informatics.jax.org/disease/OMIM:621500)).

**Cell models**
- Patient fibroblasts and iPSCs exist for SCA4 (polyglycine *ZFHX3*, impaired autophagy) (PMID 38684900).
- No EIG20 iPSC or organoid models exist.

**Research gaps**
- Knock-in mice carrying patient compound-heterozygous alleles.
- Functional assays of the human missense variants.
- Larger, multi-ethnic cohorts.

---

## Key references (retrieved this session)
- He MF, Liu LH, … Yi YH, Liao WP. ZFHX3 variants cause childhood partial epilepsy and infantile spasms with favourable outcomes. *J Med Genet* 2024;61(7):652–660. PMID 38508705; PMC11228202. https://pubmed.ncbi.nlm.nih.gov/38508705/
- Pérez Baca MDR, et al. Haploinsufficiency of ZFHX3 … causes syndromic intellectual disability. *Am J Hum Genet* 2024;111:509–528. PMID 38412861.
- Wallenius J, et al. Exonic trinucleotide repeat expansions in ZFHX3 cause SCA4. *Am J Hum Genet* 2024;111:82–95. PMID 38035881.
- Figueroa KP, et al. A GGC-repeat expansion in ZFHX3 … causes SCA4 and impairs autophagy. *Nat Genet* 2024;56:1080–1089. PMID 38684900.
- Parsons MJ, et al. The regulatory factor ZFHX3 modifies circadian function in SCN via an AT motif-driven axis. *Cell* 2015;162:607–621. PMID 26232227.
- Kuroda Y, et al. A case report of arrhythmia in ZFHX3-related neurodevelopmental disorder. *Congenit Anom* 2026. PMID 41871970.
- Dutta D, et al. ZFHX3-associated neural tube defect. *BMJ Case Rep* 2025. PMID 41198152.
- MGI/Disease Ontology DOID:0070783: https://www.informatics.jax.org/disease/OMIM:621500
- FlyBase FBhh0001620: https://flybase.org/reports/FBhh0001620
- medRxiv preprint: https://www.medrxiv.org/content/10.1101/2023.07.16.23292551.full.pdf

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 10 |
| Resolved | 10 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 2 |
| Quoted claims found in source | 2 |
| Quoted claims **not** found in source | 0 |
| References weighed for topical relevance | 10 |
| On topic | 4 |
| Off topic | 0 |

All extracted references resolved successfully.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 30 |
| Resolved | 27 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 1 |
| Unverifiable | 2 |
| Terms whose name was checked | 11 |
| Terms named correctly | 2 |
| Terms named as a **different** term | 2 |
| Terms whose name is worth a second look | 7 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MONDO:0980988` (2 mentions) - the report calls it "MONDO"; MONDO calls it **epilepsy, idiopathic generalized 20**
- `UBERON:0016525` (1 mention) - the report calls it "Cortical regions** implied by EEG foci: frontal"; UBERON calls it **frontal lobe**

### Obsolete terms

These terms are real but deprecated. Citing one is not a fabrication; it does mean the report is naming something the ontology has retired:

- `CL:0008030` (obsolete excitatory neuron) (1 mention)

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `HP:0007334` (1 mention) - the report calls it "Focal to bilateral tonic-clonic seizures (sGTCS)"; HP calls it **Bilateral tonic-clonic seizure with focal onset**, and lists "Focal to bilateral tonic-clonic seizure" among its other names
- `HP:0002384` (1 mention) - the report calls it "Focal impaired-awareness (complex partial) seizures"; HP calls it **Focal impaired awareness seizure**, and lists "Focal impaired awareness seizures" among its other names
- `HP:0012469` (1 mention) - the report calls it "Infantile/epileptic spasms"; HP calls it **Infantile spasms**
- `HP:0032661` (1 mention) - the report calls it "Non-convulsive status epilepticus"; HP calls it **Generalized convulsive status epilepticus**
- `HP:0200134` (1 mention) - the report calls it "Developmental and epileptic encephalopathy"; HP calls it **Epileptic encephalopathy**
- `UBERON:0000955` (1 mention) - the report calls it "Organ and system:** the brain"; UBERON calls it **brain**, and lists "the brain" among its other names
- `GO:0005634` (1 mention) - the report calls it "Subcellular:** nucleus"; GO calls it **nucleus**, and lists "cell nucleus" among its other names

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `OMIM`.