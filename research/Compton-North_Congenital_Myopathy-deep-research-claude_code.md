---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-02T17:44:52.791468'
end_time: '2026-12-02T18:05:55.142735'
duration_seconds: 1262.35
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Compton-North Congenital Myopathy
  mondo_id: MONDO:0012929
  category: Mendelian
  causal_genes: CNTN1
  omim_id: OMIM:612540
  synonyms: Congenital Myopathy 12; CMYO12; MYPCN; Myopathy, congenital, Compton-North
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
  num_turns: 46
  total_cost_usd: 3.671111489999998
  session_id: a484dba4-9664-4069-8c91-7716eaf76021
  stop_reason: end_turn
  permission_denials: 3
  denied_tools:
  - Bash
  tool_calls: 203
  retrieval_calls: 200
  assistant_text_blocks: 4
citation_count: 26
reference_validation:
  total_references: 23
  verified: 23
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 6
  quotes_valid: 3
  quotes_unsupported: 3
  unsupported_quote_references:
  - PMID:40356365
  relevance_assessed: 23
  on_topic: 10
  off_topic: 4
  off_topic_references:
  - PMID:11069942
  - PMID:14567914
  - PMID:31641127
  - PMC:PMC6805957
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 92
  verified: 76
  not_found: 0
  obsolete: 0
  unverifiable: 16
  confabulation_rate: 0.0
  labels_checked: 38
  labels_matching: 28
  labels_mismatched: 7
  mislabelled_terms:
  - term_id: DOID:0080101
    reported_labels:
    - Disease Ontology
    ontology_label: Compton-North congenital myopathy
  - term_id: GO:0007274
    reported_labels:
    - hypothesized
    ontology_label: neuromuscular synaptic transmission
  - term_id: GO:0042383
    reported_labels:
    - site of secondary protein loss
    ontology_label: sarcolemma
  - term_id: GO:0016010
    reported_labels:
    - secondary
    ontology_label: dystrophin-associated glycoprotein complex
  - term_id: CL:0000100
    reported_labels:
    - inferred
    ontology_label: motor neuron
  - term_id: UBERON:0001103
    reported_labels:
    - respiratory muscles, including the diaphragm
    ontology_label: diaphragm
  - term_id: NCBITaxon:10090
    reported_labels:
    - Cntn1
    - Mouse *Cntn1
    ontology_label: Mus musculus
  labels_variant: 3
  unresolvable_prefixes:
  - ORPHA
  - GARD
  - OMIM
  - NC_000012.12
  - OMIA
  - MGI
  service_unreachable: 7
  obsolescence_unchecked: 1
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Compton-North Congenital Myopathy
- **MONDO ID:** MONDO:0012929 (if available)
- **Causal gene(s):** CNTN1
- **OMIM:** OMIM:612540
- **Synonyms:** Congenital Myopathy 12; CMYO12; MYPCN; Myopathy, congenital, Compton-North
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Compton-North Congenital Myopathy** covering all of the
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

Gathering primary sources: the original 2008 CNTN1 paper, the OMIM entries, the 2011 mouse study, and the later case reports.

Core papers retrieved; now pulling the 2020 Vienna fetal-akinesia case details, the Boyle 2001 paranode paper, and the database records (Orphanet, MGI, ZFIN).

Nearly done collecting; verifying the last few citations (the zebrafish cntn1b mutant paper and the anti-contactin-1 autoimmune papers), then I'll write the report.

# Compton-North Congenital Myopathy (CMYO12; *CNTN1*): Disease Characteristics Report

**Scope.** This report covers **Compton-North congenital myopathy** (MONDO:0012929; OMIM #612540; Orphanet ORPHA:210163). It is caused by **biallelic loss-of-function variants in *CNTN1***, the gene for contactin-1, on chromosome 12q12 (HGNC:2171; NCBI Gene 1272; OMIM *600016). It is a different disease from the other numbered congenital myopathies (CMYO1–CMYO2x), which are caused by other genes. The search was run on 2026-12-02.

**Access limits.** Several sources could not be read directly:
- omim.org returned HTTP 403.
- orpha.net returned a bot-check page.
- The ClinVar and PubMed web pages returned reCAPTCHA pages.

Workarounds used:
- OMIM and Orphanet content was taken from mirrors that reproduce it: NCBI MedGen, the NIH GARD JSON record, and MGI/DOID.
- ClinVar records were read through NCBI E-utilities.
- Full texts were read from PMC or Europe PMC where they opened.

Claims I could not verify are marked as such.

**Evidence labels:**
- **[H]** human clinical
- **[M]** mouse
- **[Z]** zebrafish
- **[IV]** in vitro / biochemical
- **[C]** computational or database
- **[Inf]** my own inference, not shown experimentally

---

## 1. Disease Information

### Overview
Compton-North congenital myopathy (CNCM) is an ultra-rare, autosomal recessive, lethal congenital myopathy of the fetal-akinesia type. The OMIM-derived definition (via NCBI MedGen, https://www.ncbi.nlm.nih.gov/medgen/393406) reads:

> "Congenital myopathy-12 (CMYO12) is an autosomal recessive disorder characterized by severe neonatal hypotonia resulting in feeding difficulties and respiratory failure within the first months of life." "There is evidence of the disorder in utero, with decreased fetal movements and polyhydramnios." "Skeletal muscle biopsy shows myopathic changes with disrupted sarcomeres and minicore-like structures (Compton et al., 2008)."

The Orphanet-derived definition (via GARD, https://rarediseases.info.nih.gov/assets/singles/17111.json) reads:

> "Congenital lethal myopathy, Compton-North type is a rare, genetic, lethal, non-dystrophic congenital myopathy disorder characterized, antenatally, by fetal akinesia, intrauterine growth restriction and polyhydramnios, and, following birth, by severe neonatal hypotonia, severe generalized skeletal, bulbar and respiratory muscle weakness, multiple flexion contractures, and normal creatine kinase serum levels."

The disease was defined by Compton et al. (2008) in a consanguineous Egyptian family (PMID 19026398). A second consanguineous family was found by exome sequencing in a fetal-akinesia cohort (Reischer et al. 2020, PMID 32779773).

### Identifiers

| System | Identifier | Source |
|---|---|---|
| MONDO | MONDO:0012929 "Compton-North congenital myopathy" | EBI OLS; GARD and MedGen cross-references |
| OMIM (phenotype) | #612540 Congenital myopathy 12; CMYO12 | MedGen; GARD |
| OMIM (gene) | *600016 CNTN1 | UniProt Q12860; NCBI Gene |
| Orphanet | ORPHA:210163 "Congenital lethal myopathy, Compton-North type" | GARD; UniProt |
| GARD | GARD:0017111 | GARD JSON |
| UMLS / MedGen | C2675527 / MedGen UID 393406 | MedGen |
| MeSH | C567261 (supplementary concept) | GARD cross-references |
| Disease Ontology | DOID:0080101 | GARD; MGI |
| ICD-10 | No disease-specific code; the GARD ICD-10 field is null. Nearest category is **G71.2 Congenital myopathies** | https://gesund.bund.de/en/icd-code-suche/g71-2 |
| ICD-11 | Parent category **8C72 Congenital myopathies** (subcodes 8C72.0/.1/.Y/.Z). Taken from a third-party mirror; check against the WHO browser | https://www.findacode.com/icd-11/code-1185572073.html |
| Wikidata | Q21505528 | https://en.wikipedia.org/wiki/Compton%E2%80%93North_congenital_myopathy |
| Related grouping term | MONDO:0019952 "congenital myopathy" (I did not verify the parent–child relationship) | OLS |

### Synonyms
- Congenital myopathy 12
- CMYO12
- CMYP12 (an alias of the NCBI Gene record)
- MYPCN
- Myopathy, congenital, Compton-North
- Congenital lethal myopathy, Compton-North type
- "miopatía congénita letal tipo compton-north" (GARD Spanish name)

### Nature of the evidence
All knowledge comes from disease-level aggregation of two published families (six affected individuals), database curation, and animal models. No EHR, registry or natural-history cohort exists. GenCC and PanelApp curation is summarized in §4.

---

## 2. Etiology

### Disease causal factors
- **Genetic and monogenic.** The cause is homozygous loss-of-function variants in *CNTN1*.
- **Original family** (Compton et al. 2008, PMID 19026398, [H]): homozygosity mapping and candidate-gene analysis found a mutation in *CNTN1* "that segregates with disease" (Europe PMC abstract).
- **Second family** (Reischer et al. 2020, PMID 32779773, [H]): "In case 6 an intragenic deletion of the exons 2 to 15 and 18 to 19 of CNTN1 was detected by exome sequencing, leading to the diagnosis of congenital myopathy Compton-North."
- **Mechanism.** The cause is the loss of the contactin-1 cell-adhesion protein (details in §6).

### Risk factors
- **Genetic.** Both parents must carry a pathogenic *CNTN1* allele. No susceptibility loci or GWAS signals are known.
- **Consanguinity.** Both reported families were consanguineous. Compton et al. describe "a large consanguineous family of Egyptian background", and Reischer et al. write "case 6 and case 7 were siblings of a consanguineous couple."
- **Family history.** A previously affected child means a 25% recurrence risk for each pregnancy, which follows from autosomal recessive inheritance [Inf].
- **Environmental, lifestyle, age, sex.** None are known or expected.

### Protective factors
None known, genetic or environmental. No modifier or protective alleles have been described.

### Gene–environment interactions
None described. In mice, Davisson et al. (2011, PMID 22242131, [M]) report that the *Cntn1* mutation "is not highly sensitive to genetic background effects". The phenotype was similar on BALB/c, C57BL/6J and DBA/2J crosses.

---

## 3. Phenotypes

### Clinical summary of the original family [H]
Source: Compton 2008 full text, PMC2668069 (https://pmc.ncbi.nlm.nih.gov/articles/PMC2668069).

- Four affected infants: V:2, V:3, V:4 and V:7.
- **Antenatal:** reduced fetal movements on ultrasound in the 2nd and 3rd trimesters. The pregnancies were complicated by polyhydramnios and growth retardation. All four were born preterm, at 28–35 weeks.
- **Three infants** had no spontaneous movement and died shortly after birth.
- **Patient V:7** (female) was ventilated from birth for poor respiratory effort, with no primary lung disease. She was:
  - hypotonic, with absent deep tendon reflexes, no suck or swallow, absent Moro reflex, and unresponsive to external stimuli;
  - dysmorphic: scaphocephaly, hypertelorism, high-arched palate, arachnodactyly, camptodactyly and single palmar creases;
  - affected by flexion contractures, most marked at the elbows and hips.
- V:7 died at about 1 month of respiratory failure triggered by aspiration. Autopsy showed normal gross morphology of all organs, including the CNS.
- Echocardiogram and head ultrasound were normal. CK was 70 U/L (normal 0–230).

### Second family [H]
- Two sibling fetuses or neonates (Reischer cases 6 and 7) with fetal akinesia syndrome. Cohort inclusion required decreased or absent fetal movement plus limb arthrogryposis.
- The PanelApp curator's summary of PMID 32779773 says they "died after 3 and 5 days".
- Per-case ultrasound data are in an image-only table that I could not read.
- PanelApp adds: "Although there are two unrelated families reported with biallelic CNTN1 variants, myopathy was only reported in one" (https://panelapp.genomicsengland.co.uk/panels/225/gene/CNTN1/). No muscle biopsy was reported for this family.

### Phenotype table
Frequency is the HPO annotation from OMIM:612540 as distributed by GARD; "n/g" means not given. Counts come from the case reports. With six patients in total, every frequency is approximate.

| Phenotype | HPO | Type | Onset | Frequency (HPO annotation) / case data |
|---|---|---|---|---|
| Decreased fetal movement | HP:0001558 | Sign (prenatal) | Antenatal, 2nd–3rd trimester | Very frequent (80–99%); 4/4 Compton plus Reischer family |
| Fetal akinesia sequence | HP:0001989 | Sign | Antenatal | n/g. MedGen also lists "Pena-Shokeir syndrome type I" |
| Akinesia | HP:0002304 | Sign | Antenatal / neonatal | n/g; 3/4 Compton infants had no spontaneous movement |
| Polyhydramnios | HP:0001561 | Sign (pregnancy) | Antenatal | n/g; reported in the Compton pregnancies |
| Small for gestational age / IUGR | HP:0001518 / HP:0001511 | Sign | Antenatal | n/g; "growth retardation" in the Compton pregnancies |
| Premature birth | HP:0001622 | Sign | Birth | Very frequent; 4/4 (28–35 weeks) |
| Hypotonia / Neonatal hypotonia | HP:0001252 / HP:0001319 | Sign | Neonatal | Very frequent |
| Muscle weakness | HP:0001324 | Sign | Neonatal | Very frequent |
| Respiratory insufficiency due to muscle weakness | HP:0002747 | Sign | Neonatal | n/g; ventilator-dependent from birth (V:7) |
| Respiratory failure | HP:0002878 | Sign | Neonatal / infancy | Cause of death in V:7 (with aspiration) |
| Feeding difficulties | HP:0011968 | Symptom | Neonatal | Occasional (5–29%) per annotation, although V:7 had no suck or swallow |
| Poor suck | HP:0002033 | Sign | Neonatal | n/g |
| Areflexia | HP:0001284 | Sign | Neonatal | Occasional (5–29%) |
| Arthrogryposis multiplex congenita | HP:0002804 | Sign | Congenital | Flexion contractures in V:7; limb arthrogryposis was an inclusion criterion in Reischer (term chosen by me) |
| Joint contracture of the hand | HP:0009473 | Sign | Congenital | n/g |
| Jaw contracture | HP:0033333 | Sign | Congenital | Occasional (5–29%) |
| Camptodactyly | HP:0012385 | Sign | Congenital | n/g |
| Overlapping fingers | HP:0010557 | Sign | Congenital | n/g |
| Arachnodactyly | HP:0001166 | Sign | Congenital | n/g |
| Scaphocephaly / Dolichocephaly | HP:0030799 / HP:0000268 | Physical | Congenital | n/g |
| Hypertelorism | HP:0000316 | Physical | Congenital | n/g |
| High palate / High, narrow palate | HP:0000218 / HP:0002705 | Physical | Congenital | n/g |
| Oval face | HP:0000300 | Physical | Congenital | n/g |
| Single transverse palmar crease | HP:0000954 | Physical | Congenital | V:7 (term chosen by me) |
| Pulmonary artery stenosis | HP:0004415 | Sign | Neonatal | Occasional (5–29%). Source not identified; V:7's echocardiogram was normal |
| Global developmental delay | HP:0001263 | Sign | Infancy | Occasional (5–29%). Hard to assess given early death |
| Normal serum CK | (no HPO term found in OLS) | Laboratory | — | CK 70 U/L in V:7; "all serum levels were normal" |
| Increased variability in muscle fiber diameter | HP:0003557 | Lab / biopsy | Fetal (biopsy at ~35 weeks developmental age) | Minor variation, 7–15 µm (V:7) |
| Minicore-like lesions | HP:0003789 (Minicore myopathy) or HP:0003787 (Type 1 and type 2 muscle fiber minicore regions) | Biopsy (EM) | — | Foci of sarcomere disruption "reminiscent of minicores" |
| Z-band disorganization | HP:0020203 Z-band streaming (approximate match) | Biopsy (EM) | — | V:7 |
| Neonatal death / Death in infancy | HP:0003811 / HP:0001522 | Outcome | Days to ~1 month | 6/6 reported patients |

- **Behavioural phenotypes.** None described, apart from being "unresponsive to external stimuli" (V:7). Central nervous system and peripheral involvement "could not be well documented because of early death", per the Compton discussion as summarized from the full text.
- **Severity and progression.** Uniformly severe from before birth. Death comes before any progression can be measured.
- **Quality of life.** No EQ-5D, SF-36 or PROMIS data exist. Functionally, affected infants are fully dependent on ventilation and cannot feed orally (V:7). The impact on quality of life is maximal and the condition is incompatible with survival beyond infancy in all reported cases.

---

## 4. Genetic and Molecular Information

### Causal gene

| Attribute | Value | Source |
|---|---|---|
| Symbol / name | *CNTN1*, contactin 1. Aliases: F3, GP135, CMYO12, CMYP12, MYPCN | NCBI Gene via E-utilities |
| HGNC / NCBI Gene / Ensembl | HGNC:2171 / 1272 / ENSG00000018236 | UniProt Q12860 |
| Location | 12q12; NC_000012.12:40,692,438–41,072,414 (GRCh38); 28 exons | NCBI Gene |
| MANE Select | NM_001843.4 / NP_001834.2 (ENST00000551295.7) | UniProt |
| Protein | Contactin-1 (also "Glycoprotein gp135" and "Neural cell surface protein F3"), 1,018 aa, 113.3 kDa | UniProt |

**NCBI Gene summary:**

> "The protein encoded by this gene is a member of the immunoglobulin superfamily. It is a glycosylphosphatidylinositol (GPI)-anchored neuronal membrane protein that functions as a cell adhesion molecule. It may play a role in the formation of axon connections in the developing nervous system."

### Pathogenic variants

**Published, disease-confirmed variants [H]:**

| Variant | Type | Zygosity | Family | Consequence | Classification |
|---|---|---|---|---|---|
| NM_001843.4:c.871dup (p.Ser291fs). Reported as c.871dupT, "S291fsX296", exon 8, using NM_001843.2 numbering | 1-bp duplication, frameshift, premature stop in Ig domain 3 | Homozygous; parents heterozygous | Egyptian, 4 affected (PMID 19026398) | Transcript markedly reduced. Authors: "likely to be rapidly degraded by nonsense-mediated decay" (NMD not tested directly) | ClinVar VCV000009539: Pathogenic, "no assertion criteria provided" (OMIM-sourced). Protein alias S280fs reflects isoform 2 numbering |
| Deletion of exons 2–15 and exons 18–19 | Intragenic multi-exon deletion | Homozygous | Consanguineous family at a Vienna centre, 2 sibs (PMID 32779773) | Predicted null | Authors: "Novel variant, prediction: pathogenic". Reported to be in ClinVar as RCV004006198 and OMIM 600016.0002 (search-engine snippet of OMIM; not opened) |

**Other ClinVar pathogenic or likely pathogenic *CNTN1* variants with the condition "Compton-North congenital myopathy"** [C]. These are clinical-laboratory submissions. Their phenotype and zygosity are not public and they may come from carrier screening.

| Variant (NM_001843.4) | Class | ClinVar | Last evaluated |
|---|---|---|---|
| c.62del (p.Glu21fs) | Frameshift | Pathogenic (uid 1432053) | 2021-04-04 |
| c.215dup (p.Val74fs) | Frameshift | Pathogenic (VCV000568623)* | 2022-03-08 |
| c.268C>T (p.Arg90Ter) | Nonsense | Pathogenic (VCV002126618) | 2022-10-21 |
| c.1074del (p.Ile359fs) | Frameshift | Pathogenic (VCV000655024) | 2018-10-02 |
| c.1362G>A (p.Trp454Ter) | Nonsense | Pathogenic (VCV003662140) | 2024-08-12 |
| c.1615del (p.Val539fs) | Frameshift | Pathogenic (uid 1445514) | 2021-03-16 |
| c.2506del (p.Lys835_Ile836insTer) | Frameshift / nonsense | Pathogenic (VCV000651866; RCV000807301)* | 2022-02-03 |
| c.2512G>T (p.Glu838Ter) | Nonsense | Pathogenic (VCV003716597) | 2024-07-01 |
| c.2597_2710+7delinsTT | Indel spanning a splice site | Likely pathogenic (uid 1348320) | 2020-10-30 |
| c.2632_2636del (p.Phe878fs) | Frameshift | Pathogenic (uid 1455215) | 2021-10-07 |
| c.2711-1G>A | Canonical splice-acceptor | Likely pathogenic (VCV003722051) | 2024-10-02 |
| c.202C>T (p.Arg68Ter) | Nonsense | Likely pathogenic (VCV000620468; condition "not provided")* | 2018-11-21 |

\* Read from a tool-generated summary of the E-utilities JSON rather than verbatim text. Re-verify before ingesting.

Several *CNTN1* missense variants are classified as VUS, for example c.2252G>A p.Gly751Glu, c.1051C>T p.Pro351Ser and c.2983G>A p.Ala995Thr. **No pathogenic missense variant has been reported.** Every disease-confirmed allele is null.

### Variant class, origin and functional consequence
- **Variant classes:** frameshift, nonsense, canonical splice, and multi-exon deletion.
- **Origin:** germline, inherited from carrier parents. No somatic disease role is known. UniProt lists one somatic colorectal-cancer missense, P794H, which is unrelated.
- **Functional consequence:** loss of function. The expression array showed *CNTN1* was 7.9-fold lower (probe 227202_at) or 16.7-fold lower (227209_at) in patient muscle. It was called "present" in all six controls and "absent" in all three patients (Compton 2008 full text).

### Allele frequency and constraint [C]
- c.871dupT was absent from 121 healthy controls (242 chromosomes) and 27 unrelated myopathy patients (54 chromosomes) (PMID 19026398).
- gnomAD frequencies for individual variants were not retrieved.
- **gnomAD constraint for *CNTN1*** (GRCh38, gnomAD GraphQL API):
  - pLI = 0.99999986
  - LoF observed/expected = 38/126.4 (o/e 0.30; LOEUF 0.394)
  - missense o/e = 0.81 (Z = 2.89)
- **Interpretation [Inf]:** the gene is strongly depleted of LoF variants, yet heterozygous carrier parents were unaffected. This suggests selection against heterozygous LoF, possibly through neural effects, but no heterozygous phenotype has been shown.

### Curation status [C]
- **GenCC** (https://thegencc.org/genes/HGNC:2171), all autosomal recessive:
  - Labcorp Genetics (Invitae): **Strong**
  - Ambry Genetics: **Moderate**
  - Orphanet: **Supportive**
- **Genomics England PanelApp**, congenital myopathy panel 225: **Amber (moderate evidence)**. Mode of inheritance "BIALLELIC, autosomal or pseudoautosomal"; "Penetrance: Complete". Curator, 28 May 2026: the gene "can only be rated amber on this panel with current evidence (one family and functional evidence)". Individual reviewers have rated it Green (2019, 2026), Amber (2023) and Red (2017).
- **ClinGen gene–disease validity:** not retrieved.

### Modifier genes, epigenetics, chromosomal abnormalities
- **Modifier genes:** none known. In mice, Davisson et al. raise possible compensation by Cntn2–4 as one reason the mouse lacks a myopathy (hypothesis only).
- **Epigenetics:** no data.
- **Chromosomal:** ClinVar has large 12q copy-number changes that span *CNTN1* with the trait "See cases", for example VCV000149635, a 12q12–13.11 heterozygous loss (read from summary). A heterozygous deletion would cause CNCM only if paired in trans with a LoF allele on the other chromosome [Inf]. None has been reported.

---

## 5. Environmental Information

- **Environmental factors, toxins, lifestyle, infectious agents:** not applicable. No non-genetic contributor has been described or is biologically plausible for this fully penetrant monogenic disease.
- **CTD and other toxicogenomic links to CNCM:** none found.
- **Acquired contactin-1 disease (not environmental).** Autoimmune targeting of contactin-1 causes a different, acquired disease: anti-CNTN1 IgG4 autoimmune nodopathy or CIDP, sometimes with membranous glomerulonephritis (Fehmi et al. 2023, PMID 36893151; Caballero-Avila et al. 2025, PMID 39601182). This is a mechanistic parallel, not a risk factor for CNCM.

---

## 6. Mechanism and Pathophysiology

### Ordered causal chain

1. **Initiating lesion.** Biallelic null *CNTN1* alleles (c.871dupT frameshift in Ig domain 3, or exon 2–15/18–19 deletions) **lead to** loss of contactin-1 protein. The muscle transcript is "absent" on arrays, and NMD is presumed but not tested [H] (PMID 19026398). Null mice lack the protein on western blot [M] (PMID 10595523; 22242131).
2. **Loss of the GPI-anchored adhesion and receptor molecule** at three demonstrated sites. The mechanism branches here:
   - **2A. Paranodal axoglial junctions.** Contactin-1 normally forms a cis complex with Caspr/CNTNAP1. Rios et al. (2000) report that "contactin colocalizes and forms a cis complex with Caspr in the paranodes and juxtamesaxon" [IV/M] (PMID 11069942). Its absence "impedes intracellular transport and surface expression of Caspr" and "disrupts junctional attachment at the paranode", leaving glial NF155 disengaged [M] (Boyle 2001, PMID 11395001).
   - **2B. Na⁺-channel complexes.** Contactin-1 binds the Na⁺-channel β1 subunit. Kazarinova-Noyes et al. report "contactin interacts specifically with the beta1 subunit" and that contactin increases functional channel expression [IV] (PMID 11567041). Loss **is predicted to reduce** surface Na⁺-channel density [Inf].
   - **2C. Neuromuscular junction (NMJ).** In normal human and mouse quadriceps, contactin-1 is restricted to the NMJ, where it colocalizes with α-bungarotoxin [H/M] (PMID 19026398). Loss **is proposed to impair** nerve–muscle adhesion and signalling. This is a hypothesis; NMJ transmission has not been measured in patients.
   - **2D. CNS development.** Contactin-1 acts as a Notch ligand. Hu et al. (2003) write "Here, we show that F3/contactin acts as a functional ligand of Notch" for oligodendrocyte maturation [IV/M] (PMID 14567914). It also guides cerebellar granule-cell axons and dendrites [M] (PMID 10595523).
3. **Downstream neural dysfunction.**
   - From 2A and 2B: in null mice, paranodal septate-like junctions fail, Kv1.1/Kv1.2 channels mislocalize (nodal Na⁺-channel clustering is preserved), and nerve conduction velocity is reduced **"3-fold"** [M] (PMID 11395001). This **results in** slowed and unreliable motor-nerve conduction [M]; in humans this is inferred [Inf].
   - From 2D: cerebellar microorganization defects **result in** ataxia [M]. In humans, CNS involvement is suggested by the abstract's "central nervous system involvement" and V:7's unresponsiveness, but autopsy showed grossly normal CNS [H].
4. **Functional denervation and NMJ failure lead to secondary sarcolemmal protein loss** [H]. In all four Compton patients, β2-syntrophin, α-dystrobrevin and integrin α7 were absent from the sarcolemma, while dystrophin, the sarcoglycans, α/β-dystroglycan, laminin α2 and α1/β1-syntrophin were normal. α-dystrobrevin was retained at the NMJ.
   - The prior work this rests on: "denervation specifically affects expression of the syntrophin-dystrobrevin subcomplex" (Compton 2005, PMID 15835271).
   - The authors therefore regard the syntrophin and dystrobrevin loss as secondary. The step is inferred, not demonstrated causally.
   - No *ITGA7* coding mutation was found.
5. **Myopathic remodelling** [H]. This **results in** mild fibre-size variation, mildly increased endomysial collagen, focal sarcomere disruption with Z-band disorganization, reduced mitochondria, and "minicore"-like lesions on EM. It is unclear whether these are primary or secondary to impaired innervation [Inf].
6. **Fetal akinesia.** Neural dysfunction (steps 2–3), and possibly NMJ or muscle dysfunction (steps 4–5), **lead to** absent or reduced fetal movement [H]. This in turn **leads to**:
   - the fetal akinesia deformation sequence: multiple flexion contractures, camptodactyly and jaw contracture, plus craniofacial deformation such as scaphocephaly and high palate [Inf, as a standard FADS mechanism];
   - polyhydramnios, from impaired fetal swallowing [Inf];
   - growth restriction and preterm birth [H, observed].
7. **Neonatal manifestations.** Generalized skeletal, bulbar and respiratory weakness **results in** apnoea or poor respiratory effort, inability to suck or swallow, and aspiration. These **lead to** respiratory failure and death within days to about 1 month [H].

**Unresolved controversy.** The mouse does not reproduce the myopathy:
- Davisson et al. (2011, PMID 22242131) found normal NMJ morphology, no myopathy and normal specific force. They concluded: "the Cntn1 mutant mice do not show evidence for a myopathy, but instead the phenotype is likely to be caused by dysfunction in the nervous system."
- Compton et al. likewise saw no change in syntrophin or dystrobrevin in null-mouse muscle.
- Davisson et al. proposed that species differences in muscle expression, Cntn2–4 compensation, a toxic N-terminal fragment, or earlier neurological lethality might explain the discordance. They did not favour a non-causal role for *CNTN1* in humans.
- More recent work classifies nodal and paranodal genes (for example *CNTNAP1* and *GLDN*) as "inherited nodopathies that present as fetal akinesia" (Haliloğlu & Ravenscroft 2025, PMID 40356365).

Taken together [Inf], **CNCM may be at least partly a neurogenic or nodal disorder that presents as a congenital myopathy.** Compton et al. themselves placed it on a "continuum in the clinical spectrum of congenital myopathies and congenital myasthenic syndromes."

### Checklist detail
- **Protein dysfunction.** UniProt Q12860 domain architecture:
  - signal peptide 1–20
  - six Ig-like C2-type domains (41–131, 137–223, 241–326, 331–407, 413–500, 504–601)
  - four fibronectin type-III domains (606–1000)
  - GPI-anchor amidated Ser993; propeptide about 994–1018
  - nine N-glycosylation sites
  - structures: PDB 3S97 (Ig1–2 region, 133–329) and 2EE2 (an FN3 domain)
  
  Disease alleles are truncating or deleting, so the result is complete loss of function. No gain of function or dominant-negative effect is known. Davisson et al. speculated about a truncated N-terminal fragment, but this is untested.
- **Interactors** (UniProt/IntAct): CNTNAP1 (cis), NOTCH1, TNR, PTPRZ1 (carbonic-anhydrase domain; PMID 20133774 as cited by UniProt), NRCAM, PTPRB, CNTNAP2 and MCAM. Compton et al. also discuss tenascin binding through Ig3 and links to biglycan.
- **Pathways:** Notch signalling (contactin-1 as ligand; Notch/Deltex1 for oligodendrocyte maturation; PMID 14567914); assembly of the paranodal axoglial junction; Na⁺-channel trafficking.
- **Cellular processes:** cell adhesion, axon guidance, myelination and paranode assembly, NMJ maintenance (proposed). No primary apoptotic, autophagic or inflammatory mechanism has been described.
- **Metabolic and immune involvement:** none intrinsic to the disease. Mutant mice show starvation-type hepatic steatosis secondary to failure to thrive [M] (PMID 22242131).
- **Tissue damage:** non-dystrophic. There is no necrosis or regeneration, and CK is normal.
- **Molecular profiling:**
  - Muscle transcriptomics: Affymetrix U133 Plus 2.0 on 3 patients vs 6 controls found 14 genes differentially expressed in the linkage interval, with *CNTN1* the most striking [H]. Genome-wide results were not available to me.
  - No proteomic, metabolomic, lipidomic, single-cell, spatial, multi-omic or CRISPR-screen data exist for this disease.
- **Expression context [C].** Human Protein Atlas (ENSG00000018236): RNA "Tissue enhanced" (brain nTPM 120.8); single-cell groups highest in glial cells (nCPM 1546) and neuronal cells (1245); protein "Tissue enriched" in cerebral cortex. UniProt notes low expression in skeletal muscle. This fits a predominantly neural protein whose muscle pool is confined to the NMJ.

### Suggested GO terms
GO IDs were retrieved from UniProt or EBI OLS.

- **Biological process:**
  - cell-cell adhesion GO:0098609
  - cell adhesion GO:0007155
  - axon guidance GO:0007411
  - brain development GO:0007420
  - paranodal junction assembly GO:0030913
  - myelination GO:0042552
  - Notch signaling pathway GO:0007219
  - neuromuscular junction development GO:0007528
  - neuromuscular synaptic transmission GO:0007274 (hypothesized)
  - cerebellar granule cell differentiation GO:0021707
- **Molecular function:** cell-cell adhesion mediator activity GO:0098632
- **Cellular component:**
  - plasma membrane GO:0005886
  - axon GO:0030424
  - paranodal junction GO:0033010
  - node of Ranvier GO:0033268
  - neuromuscular junction GO:0031594
  - sarcolemma GO:0042383 (site of secondary protein loss)
  - dystrophin-associated glycoprotein complex GO:0016010 (secondary)

### Suggested CL terms
- skeletal muscle fiber CL:0008002
- motor neuron CL:0000100 (inferred)
- myelinating Schwann cell CL:0000218; Schwann cell CL:0002573
- oligodendrocyte CL:0000128
- cerebellar granule cell CL:0001031
- cerebellar Golgi cell CL:0000119

### CHEBI
No small-molecule entities are causally involved. The GPI anchor is structurally relevant, but I did not retrieve a CHEBI ID for it.

---

## 7. Anatomical Structures Affected

- **Primary organs and tissues:**
  - skeletal muscle tissue (UBERON:0001134); the biopsy site was quadriceps femoris (UBERON:0001377)
  - the neuromuscular junction (no UBERON class found in OLS; use GO:0031594)
- **Peripheral nervous system:** nerve (UBERON:0001021). Nerve biopsy was histologically normal in V:7 [H]. Paranodal and conduction defects are shown in mice [M].
- **Secondary or implicated sites:**
  - respiratory muscles, including the diaphragm (UBERON:0001103), inferred from ventilatory failure [Inf]
  - bulbar musculature (suck and swallow failure)
  - joints and limbs (contractures)
  - craniofacial skeleton (deformations)
  - brain (UBERON:0000955), cerebellum (UBERON:0002037) and spinal cord (UBERON:0002240), from mouse data and the authors' report of CNS involvement. Autopsy CNS was grossly normal.
  - Pulmonary artery stenosis appears only as an "occasional" HPO annotation.
- **Body systems:** musculoskeletal, nervous (central and peripheral), respiratory, and digestive (feeding).
- **Cell level:** see the CL list in §6.
- **Subcellular level:** GPI-anchored outer-leaflet plasma membrane; NMJ postsynaptic and perisynaptic region; paranodal axolemma; sarcolemma (secondary loss of the β2-syntrophin/α-dystrobrevin subcomplex and integrin α7). In dystroglycanopathy muscle (*FKRP*, *FKTN*, *POMGNT1*), contactin-1 is mislocalized to the sarcolemma [H] (PMID 19026398).
- **Lateralization:** bilateral, symmetric and generalized.

---

## 8. Temporal Development

- **Onset:** antenatal, with reduced fetal movements by the 2nd–3rd trimester [H]. In the Reischer cohort, fetal akinesia was suspected at 12–34 weeks (mean 23) across all genetic causes; the CNTN1-specific gestational age was not readable. Onset is congenital and chronic-intrauterine, not acute.
- **Progression:** there are no stages. The course is rapidly fatal: three infants died shortly after birth, one at about 1 month, and two at 3 and 5 days.
- **Course and duration:** static-severe until death. No remission, spontaneous or treatment-induced.
- **Critical periods [Inf]:** fetal neuromuscular development, which determines the deformation sequence, and the prenatal window for diagnosis and delivery planning.
- **Mouse timeline [M]:** smaller than littermates by postnatal day 4–7, "emaciated and ataxic" by 2 weeks, death by postnatal day 18–30 (PMID 22242131). Berglund et al. report survival "only until postnatal day 18" (PMID 10595523).

---

## 9. Inheritance and Population

- **Inheritance:** autosomal recessive. Shown by segregation with obligate heterozygous parents and a parametric LOD of about 4 (Methods: 3.99) at 12p12.1–q12, a 14 cM interval between D12S1688 and D12S1663 containing 76 genes (PMID 19026398).
- **Penetrance:** complete (PanelApp). **Expressivity:** consistently lethal in both families. Reischer et al. describe a severe phenotype "almost independent of the type of variant."
- **Anticipation, germline mosaicism, founder effect:** none reported; there is no repeat mechanism.
- **Consanguinity:** present in both families.
- **Carrier frequency:** not established. gnomAD allele counts were not retrieved, and strong LoF constraint (LOEUF 0.39) suggests that carriers of null alleles are rare.
- **Prevalence and incidence:**
  - Orphanet prevalence class: not retrieved.
  - GARD record fields read "USA_Estimate: 1,000" and "World_Estimate: 1 to 8,000". These look like generic estimates and conflict with case counts; treat them as unreliable.
  - Wikipedia infobox: "0.0001%".
  - Realistically, **6 affected individuals in 2 families** have been published (2008, 2020). Wikipedia still states that "only four infants from a heavily consanguineous Egyptian Australian family have been described."
- **Populations and geography:** an Egyptian-origin family studied in Australia, and a family diagnosed in Vienna, Austria (ethnicity not reported). No geographic clustering or variant-specific geography is known.
- **Sex ratio:** not determinable. V:7 was female; the other sexes were not stated.
- **Age distribution:** prenatal and neonatal only.

---

## 10. Diagnostics

### Clinical and laboratory
- **Serum CK:** normal (70 U/L in V:7). This helps distinguish CNCM from dystrophic and dystroglycanopathy causes.
- **Muscle biopsy, light microscopy** (quadriceps, about 35 weeks developmental age): mild fibre-size variation (7–15 µm), mildly increased endomysial collagen, and "internal clear regions" (wustl.edu summary).
- **Electron microscopy:** focal sarcomere disruption, Z-band disorganization, reduced mitochondria, "minicore"-like foci.
- **Immunohistochemistry (key pattern):** absent sarcolemmal β2-syntrophin, α-dystrobrevin and integrin α7, with retained dystrophin, sarcoglycans, dystroglycans, laminin α2, collagen VI and α1/β1-syntrophin. The ~59 kDa β2-syntrophin band was absent on immunoblot. This pattern is **not specific**: other patients with the same secondary deficiency had no *CNTN1* mutation.
- **Nerve biopsy:** normal histology in V:7.
- **EMG and NCS:** not reported for any patient. Mouse NCV is reduced 3-fold. Electrophysiology, including repetitive stimulation and NCS, is a sensible but unvalidated investigation [Inf].
- **Imaging:**
  - prenatal ultrasound: reduced or absent movement, polyhydramnios, growth restriction, contractures
  - fetal MRI was used to confirm akinesia in the Reischer cohort
  - in V:7, echocardiogram and head ultrasound were normal
- **Biomarkers:** none validated.

### Genetic testing
- **Recommended approach:** exome or genome sequencing **with CNV calling**. The Reischer deletions were found by exome sequencing (Illumina Nextera Rapid Capture, HiSeq 3000). Rapid genomic testing "should be considered in all cases of unexplained fetal akinesia and contractures," and "periodic and systematic reanalysis of genomic data (every 12–18 months) is likely to result in additional new diagnoses" (Haliloğlu & Ravenscroft 2025, PMID 40356365).
- **Chromosomal microarray:** the Reischer cohort had normal CMA in all fetuses except one UPD14 case. This implies routine CMA did not detect the intragenic *CNTN1* deletions [Inf]. CMA alone is insufficient.
- **Gene panels:** *CNTN1* is on Genomics England's congenital myopathy panel (Amber) and on PanelApp Australia's paediatric myopathy panel (rating not retrieved). Chen (2012, PMID 22482962) lists *CNTN1* among NMJ genes for prenatal FADS testing: "neuromuscular junction genes such as CHRNA1, CHRND, CHRNG, CNTN1, DOK7, RAPSN, and SYNE1".
- **Single-gene testing:** appropriate for cascade or prenatal testing once familial variants are known; Reischer confirmed the sibling (case 7) this way.
- **Not indicated:** karyotype and FISH (no structural mechanism), mtDNA, and repeat-expansion tests for *CNTN1*. *DMPK* expansion testing is still needed in the differential, because congenital DM1 was found in the same fetal-akinesia cohort.
- **Omics diagnostics:** muscle RNA expression showed absent *CNTN1* transcript [H]. RNA-seq could support variant interpretation (for example splice variants such as c.2711-1G>A) [Inf].

### Clinical criteria
No standardized diagnostic criteria exist. Diagnosis rests on a fetal-akinesia or lethal congenital myopathy phenotype plus biallelic pathogenic *CNTN1* variants.

### Differential diagnosis

| Condition / genes | Distinguishing features |
|---|---|
| Fetal akinesia from AChR/NMJ genes (*CHRNG*, *CHRNA1*, *CHRND*, *RAPSN*, *DOK7*) | Pterygia (multiple pterygium syndrome); NMJ gene findings on sequencing (PMID 22482962) |
| *RYR1*, *NEB*, *TNNT3* congenital myopathies and arthrogryposis | Structural myopathy features (cores, rods); *TNNT3* dominant distal arthrogryposis (PMID 32779773) |
| Nodopathies: *CNTNAP1*, *GLDN* (LCCS11) | Reduced motor NCV and hypomyelination. *GLDN* can be non-lethal, whereas CNTN1 cases are "only associated with a severe phenotype" (PMID 32779773; 40356365) |
| Congenital myotonic dystrophy type 1 | *DMPK* CTG expansion; maternal history (PMID 32779773) |
| Amyoplasia | Sporadic; fatty muscle replacement on post-mortem MRI (PMID 32779773) |
| Dystroglycanopathies (*FKRP*, *FKTN*, *POMGNT1*) | Raised CK; reduced glycosylated α-dystroglycan; sarcolemmal contactin-1 mislocalization (PMID 19026398) |
| Acquired anti-CNTN1 nodopathy | Not congenital; adult-onset autoimmune (PMID 36893151) |

### Screening
- No newborn screening; it would not be practicable given prenatal onset.
- Carrier screening and cascade testing of relatives in known families.
- Expanded reproductive carrier screening "may reduce the incidence and burden of fetal akinesias" (PMID 40356365).

---

## 11. Outcome and Prognosis

- **Survival:** 0/6 reported patients survived past infancy. Three died "shortly after birth", two at 3 and 5 days, and one at about 1 month on ventilation. Life expectancy is days to weeks. No treatment has altered this.
- **Disease-specific mortality:** 100% in reported cases. Causes were respiratory failure, including aspiration-precipitated failure.
- **Morbidity and disability:** total. Patients are ventilator-dependent, cannot feed orally, and have multiple contractures.
- **Quality of life:** no instrument data.
- **Complications:** aspiration, respiratory failure, and growth failure (in mice, starvation-type hepatic steatosis).
- **Recovery potential:** none reported.
- **Prognostic factors and biomarkers:** none identified. Prenatal severity (akinesia, polyhydramnios) is uniformly severe.

---

## 12. Treatment

- **Disease-specific pharmacotherapy:** none.
  - Although Compton et al. placed CNCM on a continuum with congenital myasthenic syndromes, **no trial or case use of acetylcholinesterase inhibitors or other NMJ-directed drugs** appears in the retrieved literature. Any such use would be speculative.
  - Pharmacogenomics: not applicable.
- **Advanced therapeutics:** no gene, cell, ASO, siRNA or targeted therapy exists or is in development. Challenges [Inf]: multi-tissue neural and NMJ expression, a GPI-anchored membrane protein, and onset in mid-gestation.
- **Clinical trials:** ClinicalTrials.gov API v2 returned **0 studies** for the condition "Compton-North" (queried 2026-12-02). Hits for "CNTN1" relate to anti-contactin-1 CIDP (rituximab, e.g. NCT06325943) and to multiple sclerosis biomarkers (NCT05351411), not to CNCM.
- **Supportive care (general guidance for congenital myopathies):** Wang et al. (2012) "aims to provide care guidelines for congenital myopathies". Its five working groups are genetics/diagnosis, neurology, pulmonology, gastroenterology/nutrition/speech/oral care, and orthopedics/rehabilitation (PMID 22431881; only the abstract was retrieved).
  - Respiratory support: mechanical ventilation (NCIT:C70909) was used from birth in V:7. Tracheostomy (NCIT:C15341, "Tracheotomy") is a theoretical option.
  - Nutrition: gastrostomy (NCIT:C52006) or enteral feeding [Inf, given absent suck and swallow].
  - Physical therapy (NCIT:C15302) and occupational therapy (NCIT:C121351) for contractures [Inf].
  - Palliative care (NCIT:C15292, "Palliative Therapy") is central given uniform lethality [Inf].
  - Genetic counseling (NCIT:C15240).
- **Treatment outcomes and adverse events:** no data.
- **Treatment algorithm [Inf]:** prenatal diagnosis; perinatal planning with the family covering resuscitation and ventilation goals; supportive or palliative pathway.

---

## 13. Prevention

- **Primary prevention:** no vaccination or environmental measure is relevant. Reproductive options for carrier couples [Inf]: prenatal diagnosis by targeted familial-variant testing, as in the Reischer sibling, and preimplantation genetic testing. The latter is standard reproductive practice; no CNCM-specific report was retrieved.
- **Secondary prevention:** early prenatal recognition of fetal akinesia (ultrasound for reduced movement, polyhydramnios, contractures), followed by rapid exome or genome sequencing with CNV analysis (PMID 40356365).
- **Tertiary prevention:** prevent aspiration and respiratory decompensation with supportive measures [Inf].
- **Screening:** carrier screening in consanguineous or at-risk couples; cascade testing of relatives.
- **Counseling:** 25% recurrence risk per pregnancy for carrier couples; heterozygous carriers are unaffected (Compton parents). Haliloğlu and Ravenscroft write that "accurate genetic diagnosis is critical to genetic counseling and informing family planning."
- **Public health, behavioural, prophylaxis:** not applicable.

---

## 14. Other Species and Natural Disease

- **Naturally occurring disease:** none found. No OMIA entry links *CNTN1* to disease in dogs, cattle, sheep or horses. OMIA's related entry is canine *CNTNAP1* laryngeal paralysis–polyneuropathy (OMIA:002301-9615), which is a different gene.
- **Orthologs:**
  - Mouse *Cntn1* (NCBITaxon:10090): NCBI Gene 12805; MGI:105980; Chr15 F, 46.39 cM
  - Zebrafish (NCBITaxon:7955): *cntn1a* (ZDB-GENE-030427-1) and *cntn1b* (ZDB-GENE-041210-236), a teleost duplication; IDs taken from MGI links
  - Rat (NCBITaxon:10116): one ortholog per MGI; ID not retrieved
  - Sheep (NCBITaxon:9940): *CNTN1* NCBI Gene 101118005, no disease
  - Human: NCBITaxon:9606
- **Comparative biology:** neural loss-of-function phenotypes (ataxia, paranodal disruption, early lethality) are conserved across mouse and zebrafish. The myopathic component has **not** been recapitulated in any species.
- **Zoonotic potential and cross-species transmission:** not applicable.

---

## 15. Model Organisms

| Model | Allele / type | Background | Key phenotypes | Recapitulation | Reference |
|---|---|---|---|---|---|
| Mouse | *Cntn1*^tm1Brns^ (MGI:2384082): targeted null, PGK-neo insertion in exon 3 | R1 ES cells (129X1/SvJ × 129S1/Sv); mixed background | "Contactin-/- mutants displayed a severe ataxic phenotype consistent with defects in the cerebellum"; death by P18; granule-cell axon guidance and dendrite defects. Paranodal junction loss, Caspr mis-trafficking, Kv1 mislocalization, 3-fold NCV reduction. Weakness and growth retardation. Sarcolemmal syntrophin and dystrobrevin normal | Neural yes; myopathy not shown | PMID 10595523; 11395001; 19026398 |
| Mouse | *Cntn1*^m1J^: spontaneous (BALB/cJ, 1979); lesion not identified; protein undetectable | BALB/c; crossed to B6 and DBA/2J | Smaller by P4–7; ataxia; 80% dead by P18–20, all by P30. **Normal NMJs, normal muscle histology and EM, normal specific force**; slower time to peak twitch (25.1 vs 21.1 ms) | Neural yes; "do not show evidence for a myopathy" | PMID 22242131 |
| Mouse | *Cntn1*^usl^ "unsteady small lethal" (MGI:5523802): spontaneous; "A G-to-A point mutation at postition [sic] 1091 of the cDNA (NM_001159647) results in premature truncation at position 364 of the encoded protein (p.W364*)" | MRL/MpJ-Fas^lpr^; congenic B6.MRL-Cntn1^usl^/GrsrJ (JAX 023062, per search result) | Splayed hind legs, staggering gait, death by 3 weeks (MGI description via search) | Listed by MGI as a CNCM model | Harris BS et al. 2013, MGI Direct Data Submission (J:203032; no PMID) |
| Zebrafish | *cntn1a* expression | — | "Contactin1a (Cntn1a) is a zebrafish homolog of contactin1 (F3/F11/contactin) in mammals"; expressed in oligodendrocytes; upregulated during CNS regeneration | Not a disease model | PMID 17425960 |
| Zebrafish | *cntn1b*^−/−^ mutant | — | Per the full-text search snippet: smaller, infertile, ataxic swimming, myelin mistargeting. The abstract states "axonal recognition by myelin is impaired with myelin growing on top of previously myelinated fibers" | Neural / myelin only | Djannatian et al. 2019, PMID 31641127 |

- **MGI:** 12 *Cntn1* alleles in total. Its summary reads "Mutations of this gene result in growth retardation, progressive ataxia and death prior to weaning." MGI lists three homozygous genotypes as CNCM (DOID:0080101) models: *Cntn1*^m1J^ and two *Cntn1*^usl^ backgrounds (J:222308).
- **Limitations:** no model shows the human myopathy, the NMJ pathology, or the loss of sarcolemmal β2-syntrophin and α-dystrobrevin. Mouse death at 2–3 weeks may come before a myopathy could appear. Rodent fetal akinesia is not modelled.
- **Missing models:** no patient iPSC, myotube or organoid models were found.
- **Research uses:** paranode and axoglial biology, Na⁺/K⁺-channel organization, cerebellar development, and testing whether CNCM is a primary myopathy or a neurogenic disorder. Untested experiments that would help [Inf]: NMJ electrophysiology in null mice, and muscle-specific conditional knockouts.
- **Resources:** MGI (https://www.informatics.jax.org/marker/MGI:105980), JAX/IMSR strains, ZFIN.

---

## Key evidence items (PMID with exact quote)

| PMID | Evidence type | Quote |
|---|---|---|
| 19026398 | [H] | Disorder is on a "continuum in the clinical spectrum of congenital myopathies and congenital myasthenic syndromes"; CNTN1 mutation "segregates with disease" |
| 19026398 (full text) | [M as reported] | Null mice are "severely ataxic, exhibit muscle weakness and growth retardation, and die within the first 18 days of life" |
| 32779773 | [H] | "In case 6 an intragenic deletion of the exons 2 to 15 and 18 to 19 of CNTN1 was detected by exome sequencing, leading to the diagnosis of congenital myopathy Compton-North." |
| 32779773 | [H] | "…congenital myopathy Compton-North, resulting from homozygous CNTN1 variants, are only associated with a severe phenotype, leading to death early in life, mostly after the first days." |
| 22242131 | [M] | "the Cntn1 mutant mice do not show evidence for a myopathy, but instead the phenotype is likely to be caused by dysfunction in the nervous system." |
| 10595523 | [M] | "Contactin-/- mutants displayed a severe ataxic phenotype consistent with defects in the cerebellum" |
| 11395001 | [M] | Contactin ablation "impedes intracellular transport and surface expression of Caspr" and "disrupts junctional attachment at the paranode"; NCV reduced "3-fold" |
| 11069942 | [IV/M] | "contactin colocalizes and forms a cis complex with Caspr in the paranodes and juxtamesaxon." |
| 11567041 | [IV] | "contactin interacts specifically with the beta1 subunit" |
| 14567914 | [IV/M] | "Here, we show that F3/contactin acts as a functional ligand of Notch." |
| 15835271 | [H] | "denervation specifically affects expression of the syntrophin-dystrobrevin subcomplex" |
| 40356365 | Review | "Defects in proteins critical to formation and function of the nodes of Ranvier can result in inherited nodopathies that present as fetal akinesia." |
| 22431881 | Guideline | "This consensus statement aims to provide care guidelines for congenital myopathies." |

## Gaps
- No natural-history data or prevalence study exists, and the Orphanet prevalence class was not retrieved.
- No EMG or NCS has been done in any patient.
- No muscle biopsy exists for the second family.
- Per-case prenatal data for the second family are in an image-only table I could not read.
- The phenotypes of ClinVar laboratory submissions are unknown.
- Whether CNCM is a primary myopathy or a neurogenic or nodal disorder is unresolved.
- OMIM, Orphanet and ClinGen pages could not be accessed directly.

## Sources
- Compton AG et al. Am J Hum Genet 2008;83:714–724. PMID 19026398. https://pmc.ncbi.nlm.nih.gov/articles/PMC2668069 ; https://pubmed.ncbi.nlm.nih.gov/19026398/
- Reischer T et al. Prenat Diagn 2020;40:1532–1539. PMID 32779773. https://pubmed.ncbi.nlm.nih.gov/32779773/ (full text via Europe PMC, PMC7756553)
- Davisson MT et al. PLoS One 2011;6:e29538. PMID 22242131. https://pmc.ncbi.nlm.nih.gov/articles/PMC3248457
- Berglund EO et al. Neuron 1999;24:739–750. PMID 10595523.
- Boyle ME et al. Neuron 2001;30:385–397. PMID 11395001.
- Rios JC et al. J Neurosci 2000;20:8354–8364. PMID 11069942.
- Kazarinova-Noyes K et al. J Neurosci 2001;21:7517–7525. PMID 11567041.
- Hu QD et al. Cell 2003;115:163–175. PMID 14567914.
- Compton AG et al. J Neuropathol Exp Neurol 2005;64:350–361. PMID 15835271.
- Wang CH et al. J Child Neurol 2012;27:363–382. PMID 22431881.
- Haliloğlu G, Ravenscroft G. J Neuromuscul Dis 2025;12:577–593. PMID 40356365. https://doi.org/10.1177/22143602251339357
- Chen CP. Taiwan J Obstet Gynecol 2012;51:12–17. PMID 22482962.
- Schweitzer J et al. Mol Cell Neurosci 2007;35:194–207. PMID 17425960.
- Djannatian M et al. Nat Commun 2019;10:4794. PMID 31641127. https://pmc.ncbi.nlm.nih.gov/articles/PMC6805957
- Fehmi J et al. PLoS One 2023;18:e0281156. PMID 36893151. https://pmc.ncbi.nlm.nih.gov/articles/PMC9997925/
- Caballero-Avila M et al. Ann Neurol 2025;97:529–541. PMID 39601182.
- NCBI MedGen 393406: https://www.ncbi.nlm.nih.gov/medgen/393406
- NIH GARD 17111: https://rarediseases.info.nih.gov/assets/singles/17111.json
- UniProt Q12860: https://rest.uniprot.org/uniprotkb/Q12860.txt
- NCBI Gene 1272 (E-utilities); ClinVar (E-utilities), VCV000009539, VCV000655024, VCV002126618, VCV003662140, VCV003716597, VCV003722051, VCV000651866: https://www.ncbi.nlm.nih.gov/clinvar/RCV000807301.2/
- GenCC: https://thegencc.org/genes/HGNC:2171
- Genomics England PanelApp: https://panelapp.genomicsengland.co.uk/panels/225/gene/CNTN1/
- gnomAD API (CNTN1 constraint): https://gnomad.broadinstitute.org/
- Human Protein Atlas: https://www.proteinatlas.org/ENSG00000018236.json
- MGI: https://www.informatics.jax.org/marker/MGI:105980 ; https://informatics.jax.org/allele/MGI:2384082 ; https://www.informatics.jax.org/allele/MGI:5523802 ; https://www.informatics.jax.org/disease/612540
- ClinicalTrials.gov API v2: https://clinicaltrials.gov/api/v2/studies?query.cond=Compton-North
- ICD codes: https://gesund.bund.de/en/icd-code-suche/g71-2 ; https://www.findacode.com/icd-11/code-1185572073.html
- Wikipedia: https://en.wikipedia.org/wiki/Compton%E2%80%93North_congenital_myopathy
- Neuromuscular Disease Center (WUSTL): https://neuromuscular.wustl.edu/synmg.html
- OMIA (CNTNAP1 canine entry, for contrast): https://omia.org/gene388255222/
- EBI OLS4 (ontology ID lookups): https://www.ebi.ac.uk/ols4/

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 23 |
| Resolved | 23 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 6 |
| Quoted claims found in source | 3 |
| Quoted claims **not** found in source | 3 |
| References weighed for topical relevance | 23 |
| On topic | 10 |
| Off topic | 4 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:40356365` *(abstract only)*: "inherited nodopathies that present as fetal akinesia"
  - closest text in source: "With unbiased screening approaches, including sequencing of comprehensive disease gene panels, exomes and genomes, novel genes and phenotypic expansions associated with known human disease genes have been uncovered in the setting of fetal akinesia"
- `PMID:40356365` *(abstract only)*: "periodic and systematic reanalysis of genomic data (every 12–18 months) is likely to result in additional new diagnoses"
  - closest text in source: "Comprehensive phenotyping and periodic reanalysis with appropriate genomic tools are valuable strategies when faced with initial inconclusive results"
- `PMID:40356365` *(abstract only)*: "may reduce the incidence and burden of fetal akinesias"
  - closest text in source: "With unbiased screening approaches, including sequencing of comprehensive disease gene panels, exomes and genomes, novel genes and phenotypic expansions associated with known human disease genes have been uncovered in the setting of fetal akinesia"

### References that may not be about this subject

These identifiers resolve, so they are not fabrications, but the records they resolve to share almost none of this report's vocabulary. That is a clue and not a verdict - a paper can be relevant in ways its title and abstract do not spell out - so read them before deciding:

- `PMID:11069942` (2 mentions) - Contactin-associated protein (Caspr) and contactin form a complex that is targeted to the paranodal junctions during myelination.
  - shared terms: genetic, protein
- `PMID:14567914` (3 mentions) - F3/contactin acts as a functional ligand for Notch during oligodendrocyte maturation.
  - shared terms: genetic, protein
- `PMID:31641127` (2 mentions) - Two adhesive systems cooperatively regulate axon ensheathment and myelin growth in the CNS.
  - shared terms: genetic, protein
- `PMC:PMC6805957` (2 mentions) - Two adhesive systems cooperatively regulate axon ensheathment and myelin growth in the CNS.
  - shared terms: genetic, protein

Weighed against this report's own most characteristic terms: `cntn1`, `myopathy`, `gene`, `congenital`, `muscle`, `disease`, `phenotype`, `fetal`, `inf`, `family`, `akinesia`, `compton`, `genetic`, `reischer`, `variant`, `protein`, `patient`, `normal`, `contracture`, `found`.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 92 |
| Resolved | 76 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 16 |
| Terms whose name was checked | 38 |
| Terms named correctly | 28 |
| Terms named as a **different** term | 7 |
| Terms whose name is worth a second look | 3 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `DOID:0080101` (2 mentions) - the report calls it "Disease Ontology"; DOID calls it **Compton-North congenital myopathy**
- `GO:0007274` (1 mention) - the report calls it "hypothesized"; GO calls it **neuromuscular synaptic transmission**
- `GO:0042383` (1 mention) - the report calls it "site of secondary protein loss"; GO calls it **sarcolemma**
- `GO:0016010` (1 mention) - the report calls it "secondary"; GO calls it **dystrophin-associated glycoprotein complex**
- `CL:0000100` (1 mention) - the report calls it "inferred"; CL calls it **motor neuron**
- `UBERON:0001103` (1 mention) - the report calls it "respiratory muscles, including the diaphragm"; UBERON calls it **diaphragm**
- `NCBITaxon:10090` (1 mention) - the report calls it "Cntn1", "Mouse *Cntn1"; NCBITaxon calls it **Mus musculus**

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `UBERON:0001021` (1 mention) - the report calls it "Peripheral nervous system:** nerve"; UBERON calls it **nerve**, and lists "peripheral nerve" among its other names
- `NCIT:C70909` (1 mention) - the report calls it "Respiratory support: mechanical ventilation"; NCIT calls it **Mechanical Ventilation**
- `NCIT:C52006` (1 mention) - the report calls it "Nutrition: gastrostomy"; NCIT calls it **Gastrostomy**

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `NCBITaxon:10090` - called "Cntn1", "Mouse *Cntn1"

### Terms the ontology service could not be reached for

7 term(s) could not be checked because the ontology service was unreachable (a timeout, 5xx, 408 or 429), not because anything looks wrong with them. Re-run when the service is reachable -- the label cache resumes, so only the unresolved terms are retried:

- `MONDO:0012929` (2 mentions)
- `MONDO:0019952` (1 mention)
- `HP:0002304` (1 mention)
- `HP:0001561` (1 mention)
- `HP:0001511` (1 mention)
- `GO:0007528` (1 mention)
- `NCIT:C15292` (1 mention)

### Terms whose obsolescence could not be checked

1 term(s) resolved, so they exist, but the ontology service was unreachable for the deprecation check -- treat their obsolescence as unknown rather than clean, and re-run to confirm:

- `HP:0001558` (1 mention)

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `ORPHA`, `GARD`, `OMIM`, `NC_000012.12`, `OMIA`, `MGI`.