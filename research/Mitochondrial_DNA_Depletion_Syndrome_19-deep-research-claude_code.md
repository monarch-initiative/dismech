---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-04T01:07:47.566479'
end_time: '2026-12-04T01:10:52.735715'
duration_seconds: 185.17
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Mitochondrial DNA Depletion Syndrome 19
  mondo_id: MONDO:0033545
  category: Mendelian
  causal_genes: SLC25A10
  omim_id: OMIM:618972
  synonyms: MTDPS19; SLC25A10 deficiency; mitochondrial dicarboxylate carrier deficiency;
    DIC deficiency; intractable epileptic encephalopathy with complex I deficiency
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
  web_search_requests: 15
  num_turns: 22
  total_cost_usd: 0.8952206149999999
  session_id: 69b6db2f-bb0c-4da6-a193-0da0af3f6c22
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 30
  retrieval_calls: 28
  assistant_text_blocks: 3
citation_count: 28
reference_validation:
  total_references: 12
  verified: 6
  not_found: 0
  unverifiable: 6
  confabulation_rate: 0.0
  quotes_checked: 3
  quotes_valid: 0
  quotes_unsupported: 3
  unsupported_quote_references:
  - PMID:29211846
  quotes_not_checkable: 2
  relevance_assessed: 6
  on_topic: 2
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 7
  verified: 1
  not_found: 0
  obsolete: 0
  unverifiable: 6
  confabulation_rate: 0.0
  labels_checked: 1
  labels_matching: 0
  labels_mismatched: 1
  mislabelled_terms:
  - term_id: DOID:0070450
    reported_labels:
    - Disease Ontology
    ontology_label: mitochondrial DNA depletion syndrome 19
  unresolvable_prefixes:
  - ORPHA
  - OMIM
  - MGI
  service_unreachable: 2
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Mitochondrial DNA Depletion Syndrome 19
- **MONDO ID:** MONDO:0033545 (if available)
- **Causal gene(s):** SLC25A10
- **OMIM:** OMIM:618972
- **Synonyms:** MTDPS19; SLC25A10 deficiency; mitochondrial dicarboxylate carrier deficiency; DIC deficiency; intractable epileptic encephalopathy with complex I deficiency
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Mitochondrial DNA Depletion Syndrome 19** covering all of the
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

Still collecting sources: I have the first patient report (Punzi 2018) and a possible second case. Next I'm reading those papers and the ClinGen curation.

Direct page fetches are blocked by the proxy, so I'm using targeted web searches for the remaining sections.

**Interpretation:** This report covers Mitochondrial DNA Depletion Syndrome 19 (MTDPS19; OMIM 618972; MONDO:0033545). It is an autosomal recessive disorder caused by biallelic loss-of-function variants in **SLC25A10**, the nuclear gene for the mitochondrial dicarboxylate carrier (DIC), located at 17q25.3. No similarly named entity with a different gene was mixed in.

**Method limits:** The proxy blocked direct fetches of PubMed, PMC, OMIM, OUP, Europe PMC, Cambridge Core, MedGen and GeneBe. All findings below come from web-search result text, abstract mirrors and database snippets. I could not read the full text of the index paper (Punzi et al. 2018), so the clinical detail is thinner than it would be from that paper. Where a quote below comes from a search snippet and not the original abstract, I say so. I give HPO, GO, CL, UBERON, CHEBI and NCIT suggestions as **term labels only**. I did not retrieve their numeric IDs in this session, so they should be looked up before ingestion.

---

## 1. Disease Information

**Overview.** MTDPS19 is an extremely rare mitochondrial disease. It was first described in one boy with severe, intractable epileptic encephalopathy, respiratory-chain complex I deficiency and mtDNA depletion in skeletal muscle. In that patient, trio exome sequencing found compound heterozygous loss-of-function variants in SLC25A10 (Punzi et al., *Hum Mol Genet* 2018;27(3):499–504, **PMID 29211846**, DOI 10.1093/hmg/ddx419; https://www.pubmed.gov/29211846/; https://academic.oup.com/hmg/article/27/3/499/4683548).

- Abstract quote (via search snippet of PMID 29211846): *"Here, we report the first recessive mutations of SLC25A10 associated to an inherited severe mitochondrial neurodegenerative disorder."*
- The OMIM gene–phenotype map lists it as **"?Mitochondrial DNA depletion syndrome 19 | 618972 | Autosomal recessive | 3 | SLC25A10 | 606794"**. The "?" means OMIM considers the gene–disease link provisional (OMIM mirror, https://0-www-ncbi-nlm-nih-gov.brum.beds.ac.uk/omim/618972).

**Identifiers retrieved**

| Resource | ID | Source |
|---|---|---|
| OMIM (phenotype) | 618972 | omim mirror above |
| OMIM (gene) | 606794 | https://omim.org/entry/606794 |
| MONDO | MONDO:0033545 | cross-reference on OMIM mirror |
| Disease Ontology | DOID:0070450 | https://disease-ontology.org/term/DOID:0070450 |
| UMLS / MedGen | C5436514 (MedGen UID 1770258) | https://ncbi.nlm.nih.gov/medgen/C5436514 |
| Orphanet | ORPHA:254875 | listed as a cross-reference on the OMIM mirror page. I could not confirm the Orphanet label; it is probably the broader encephalomyopathic MTDPS grouping. Verify. |
| LOVD disease | #07003 | https://databases.lovd.nl/shared/diseases/07003 |
| MGI disease page | OMIM:618972 | https://www.informatics.jax.org/disease/OMIM:618972 |
| ICD-10 / ICD-11 / MeSH | Not retrieved. No disease-specific code is expected; the generic mitochondrial-disease codes would apply. | — |

**Synonyms:** MTDPS19; SLC25A10 deficiency; DIC deficiency / mitochondrial dicarboxylate carrier deficiency (the Palmieri 2020 review section is titled "SLC25A10 (dicarboxylate carrier, DIC) deficiency"; https://www.mdpi.com/2218-273X/10/4/655); intractable epileptic encephalopathy with complex I deficiency.

**Source of information:** Almost all of it comes from individual patient case reports: one well-characterised patient (PMID 29211846) and one possible second patient (PMID 35499102). Aggregated resources (OMIM, MedGen, ClinGen, PanelApp) are built on these reports.

---

## 2. Etiology

**Causal factors**
- **Genetic:** biallelic (compound heterozygous) loss-of-function variants in SLC25A10 (PMID 29211846).
- No environmental or infectious cause is known.
- **Mechanism:** loss of the DIC protein and its transport function (see §6).

**Risk factors**
- **Genetic:** having two pathogenic SLC25A10 alleles; risk to siblings follows autosomal recessive inheritance. The index patient was "born at term from non-consanguineous healthy parents" (search snippet of the Punzi 2018 article).
- **Strength of the gene–disease link:**
  - ClinGen Mitochondrial Disease Gene Curation Expert Panel: **"Limited"** for SLC25A10 → primary mitochondrial disease (AR), approved 20 Nov 2023 under SOP v9 (GenCC submission: https://search.thegencc.org/submissions/GENCC_000102-HGNC_10980-MONDO_0044970-HP_0000007-GENCC_100004). The supporting evidence was the case-level data plus the experimental data in PMIDs 16027120 and 29211846.
  - Labcorp/Invitae also classed MTDPS19 as Limited.
  - PanelApp Australia and Ambry rate it **Moderate** (https://panelapp-aus.org/panels/entities/SLC25A10).
- **Environmental risk factors:** none documented. This is a reasonable inference only: as in other mitochondrial disease, high energy demand (fever, intercurrent illness) could trigger decompensation. The yeast data showing sensitivity to oxidative stress (§6) is consistent with this, but there is no human evidence.

**Protective factors:** none known, genetic or environmental.

**Gene–environment interaction:**
- The only relevant evidence is experimental. Yeast lacking the orthologue (ΔDIC1) "displays growth defect in respiratory medium after addition of H2O2" (search snippet of PMID 29211846).
- The authors conclude: *"SLC25A10 loss-of-function causes pathological disarrangements in respiratory-demanding conditions and oxidative stress vulnerability."*
- This is model-organism evidence only.

---

## 3. Phenotypes

**Evidence base:** one well-characterised patient (PMID 29211846), plus one adult female with compound heterozygous SLC25A10 variants and other confounding variants (PMID 35499102). Frequencies cannot be estimated. Each feature below is reported in 1 of 1 or 1 of 2 patients.

Features listed by MedGen/OMIM for MTDPS19 (search snippet of https://ncbi.nlm.nih.gov/medgen/C5436514): hypospadias, hearing impairment, dyskinesia, hypoplasia of the corpus callosum, focal-onset seizures, microcytic anemia, generalized hypotonia.

| Phenotype | Type | Onset / course | Seen in | Suggested HPO label |
|---|---|---|---|---|
| Intractable (drug-resistant) epileptic encephalopathy | Sign/symptom | Childhood; progressive ("progressive form of epileptic encephalopathy") | Patient 1 | Epileptic encephalopathy; Focal-onset seizure |
| Severe hypotonia | Sign | Early childhood | Patient 1; also hypotonia in patient 2 | Generalized hypotonia |
| Dyskinesia | Sign | Not specified | Patient 1 (MedGen) | Dyskinesia |
| Hypoplasia of the corpus callosum | Imaging | Probably congenital | Patient 1 (MedGen) | Hypoplasia of the corpus callosum |
| Hearing impairment | Sign | Not specified | Patient 1 (MedGen); patient 2 | Hearing impairment |
| Microcytic anemia | Lab | Not specified | Patient 1 (MedGen) | Microcytic anemia |
| Hypospadias | Congenital anomaly | Congenital | Patient 1 (male) | Hypospadias |
| Complex I deficiency in muscle (~27% of control) | Lab / biopsy | — | Patient 1 | Decreased activity of mitochondrial complex I |
| mtDNA depletion in muscle (~40% lower than control) | Lab / biopsy | — | Patient 1 | Mitochondrial DNA depletion (muscle) |
| Spasticity, quadriparesis | Sign | — | Patient 2 | Spasticity; Spastic tetraparesis |
| Early menopause / premature ovarian insufficiency | Endocrine | Age 18 | Patient 2 | Premature ovarian insufficiency |

The complex I and mtDNA figures (27%, 40%) come from secondary snippets quoting OMIM. I could not check them against the paper.

**Patient 2** (*Twin Res Hum Genet*, ~2022, **PMID 35499102**; https://pubmed.ncbi.nlm.nih.gov/35499102):
- Quote (snippet): *"we discuss the second case that resulted from simultaneous mutations in the aforementioned gene resulting in hearing loss, spasticity, hypotonia and quadriparesis in an 18-year-old female referred to us due to menopause."*
- She also carried heterozygous HFE and TTN variants: *"simultaneous heterozygous mutations within SLC25A10, HFE and TTN genes."*
- Whether her phenotype is caused by SLC25A10 is therefore uncertain. Treat her features as provisional, not as established MTDPS19 features.

**Quality of life:** no QoL instruments (EQ-5D, SF-36, PedsQL) have been reported. From the phenotype, the impact is inferred to be profound: drug-resistant seizures, severe hypotonia, and dependence for daily activities.

---

## 4. Genetic / Molecular Information

**Gene**
- SLC25A10, solute carrier family 25 member 10 (mitochondrial dicarboxylate carrier).
- HGNC:10980 (from the GenCC URL); NCBI Gene 1468 (https://ncbi.nlm.nih.gov/gtr/genes/1468); OMIM 606794; UniProt Q9UBX3 (from the DrugBank polypeptide URL); location 17q25.3.
- **Function:** *"exchanges dicarboxylates, such as malate and succinate, for phosphate, sulfate, and other small molecules"* across the inner mitochondrial membrane (NCBI Gene summary via search). The exchange is electroneutral (DrugBank, https://go.drugbank.com/polypeptides/Q9UBX3).

**Reported variants.** The Palmieri et al. 2020 review, Suppl. Table S1 (https://ricerca.uniba.it/retrieve/dd9e0c67-75cf-1e9c-e053-3a05fe0a45ef/biomolecules-Review-2020-suppl.pdf), cites the Punzi patient:

| Variant | Predicted effect | Class | Allele / notes |
|---|---|---|---|
| c.304A>T | p.Lys102* | Nonsense; truncates TM helices H3–H6 | One allele (OMIM 606794.0001/.0002) |
| c.790-37G>A | Deep intronic | Splicing; aberrant splicing reported | Same allele as c.684C>T ("a silent and an intron mutation in one allele") |
| c.684C>T | p.Pro228Pro | Synonymous; possible effect on splicing or RNA | Also reported in patient 2 (PMID 35499102) |

- **Discrepancy:** a snippet of the Punzi figure legend calls the other allele a "frame shift mutation", while Table S1 lists it as p.Lys102* (nonsense). Check against the paper.
- A 2022 *Molecules* review notes the region including TM helices H3–H6 "is not translated due to the premature stop codon mutation" (https://pmc.ncbi.nlm.nih.gov/articles/PMC9182050/figure/molecules-27-03494-f006).
- I did not retrieve the transcript (NM_) accession, gnomAD frequencies or ClinVar classifications. ClinVar does list MTDPS19 as a condition for SLC25A10 variants (https://clinvarminer.genetics.utah.edu/variants-by-mondo-condition/18158/gene/SLC25A10/pathogenic).

**Functional consequence: loss of function** (PMID 29211846):
- Abstract quote (via snippet): *"SLC25A10 mutations are associated with reduction in RNA quantity and aberrant RNA splicing, and to absence of SLC25A10 protein and its transporting function."*
- Fibroblasts: "10-fold decrease in SLC25A10 transcripts"; Western blot "did not detect the SLC25A10 protein" (OMIM 606794 snippet).

**Other molecular categories**
- **Origin:** germline only.
- **Modifier genes:** none established. In patient 2, the HFE and TTN variants were proposed by the authors as possible contributors (PMID 35499102); this is speculative.
- **Epigenetics:** no data.
- **Chromosomal abnormalities:** none reported.

---

## 5. Environmental Information

- No environmental, lifestyle or infectious causes are known.
- No CTD or toxicology data are specific to this disease.
- Not applicable beyond the oxidative-stress sensitivity seen in models (§2).

---

## 6. Mechanism / Pathophysiology

### Causal chain

1. **Biallelic SLC25A10 variants** (nonsense or frameshift on one allele; synonymous plus deep intronic on the other) **lead to** reduced SLC25A10 mRNA (about 10-fold) and aberrant splicing. *Demonstrated in patient fibroblasts* (PMID 29211846).
2. **This results in** absence of DIC protein from the inner mitochondrial membrane and loss of dicarboxylate (malate/succinate) ↔ phosphate exchange. *Demonstrated: protein undetectable; transport function absent* (PMID 29211846).
3. **Loss of DIC-mediated malate export leads to three downstream effects:**
   - **3a.** Less cytosolic malate is available for malic-enzyme-derived NADPH, contributing to a **4-fold fall in NADPH/NADP⁺ and GSH/GSSG ratios** in patient fibroblasts (*demonstrated*, OMIM 606794 snippet of PMID 29211846). The link from malate export to NADPH is *inferred*. It is supported by work in NSCLC cells, where SLC25A10 supports "NADPH production independent of the PPP pathway" (https://pmc.ncbi.nlm.nih.gov/articles/PMC4496216/). The authors found that DIC does *not* transport glutathione ("SLC25A10 is unable to transport glutathione"), so the GSH loss is secondary to redox imbalance rather than to loss of direct GSH import. Cancer studies proposing DIC-mediated GSH transport conflict with this (§6 detail).
   - **3b.** Less malate is available as the counter-substrate for citrate export (citrate–malate shuttle), which **reduces** de novo lipogenesis. *Demonstrated in HepG2 and 3T3-L1 cells* (Mizuarai et al. 2005, **PMID 16027120**). Its relevance to the human disease is *inferred*.
   - **3c.** Impaired malate export reduces hepatic gluconeogenesis from lactate and pyruvate. *Demonstrated in liver-specific knockout mice* (bioRxiv preprint 10.1101/2024.09.12.612761; PubMed-indexed preprint PMID 39314408). Its relevance to the patient phenotype is unknown.
4. **The redox imbalance (3a) results in** greater vulnerability to oxidative stress. In yeast, the ΔDIC1 strain grows poorly on respiratory medium with H₂O₂ (PMID 29211846, model organism).
5. **Steps 2–4 lead to** impaired respiration and **mtDNA depletion**: ΔDIC1 yeast show "impairment in mitochondrial respiration and decrease in mtDNA copy number" (PMID 29211846). Patient muscle had about 40% lower mtDNA. Exactly *how* loss of carrier flux causes mtDNA loss is **unknown**. Affinage notes that the link between "transport flux, cristae formation, and mtDNA maintenance is unknown" (https://affinage.wi.mit.edu/gene/SLC25A10).
6. **mtDNA depletion, together with redox and TCA-cycle disturbance, results in** OXPHOS deficiency, mainly **complex I** (about 27% of control activity in muscle).
7. **Energy failure in high-demand tissues leads to** neuronal dysfunction (intractable epileptic encephalopathy, dyskinesia), hypotonia and probably sensorineural hearing loss. This tissue-level step is *inferred* from mitochondrial-disease biology and has not been demonstrated for SLC25A10.

### Checklist detail

- **Pathways:** citrate–malate shuttle and lipogenesis; TCA-cycle anaplerosis and cataplerosis; gluconeogenesis; NADPH and glutathione redox homeostasis; mtDNA maintenance.
- **Suggested GO BP labels:** dicarboxylic acid transport; malate transmembrane transport; succinate transmembrane transport; phosphate ion transmembrane transport; mitochondrial DNA metabolic process / maintenance; cellular response to oxidative stress; fatty acid biosynthetic process; gluconeogenesis.
- **Suggested GO MF labels:** dicarboxylic acid transmembrane transporter activity; antiporter activity.
- **Protein dysfunction:** complete loss of function (no protein). There is no evidence of gain of function or dominant-negative effects.
- **Metabolic changes:** lower NADPH/NADP⁺ and GSH/GSSG; reduced malate-dependent citrate export (cell models); reduced lactate/pyruvate-driven gluconeogenesis (mouse).
- **Immune involvement:** none reported.
- **Tissue damage:** oxidative stress (inferred from redox data and yeast H₂O₂ sensitivity).
- **Ferroptosis and GSH transport (context only):** cancer studies propose DIC-mediated GSH transport and resistance to ferroptosis:
  - cervical cancer: *Cell Death Discov* 2025, PMID 41057306 per the MedChemExpress listing, https://www.ncbi.nlm.nih.gov/pmc/articles/PMC12504685/;
  - prostate cancer: https://www.ncbi.nlm.nih.gov/pmc/articles/PMC12092617/;
  - H9c2 cardiomyocytes.
  
  These conflict with Punzi's transport assay. They are not disease-specific.
- **Omics:** no transcriptomic, proteomic, metabolomic, single-cell, spatial or CRISPR-screen data specific to this disease were found.
- **Suggested CL labels:** neuron (cerebral cortical neuron), skeletal muscle fibre, fibroblast (diagnostic tissue), hepatocyte (model data), cochlear hair cell (inferred for hearing loss).
- **Suggested CHEBI labels:** L-malate; succinate; malonate; phosphate; sulfate; citrate; NADPH; glutathione / glutathione disulfide; hydrogen peroxide.

---

## 7. Anatomical Structures Affected

- **Primary organs:** brain (cerebral cortex, corpus callosum) and skeletal muscle. **Secondary:** inner ear (hearing loss), haematopoietic system (microcytic anaemia), genitourinary system (hypospadias, congenital). Ovary is possible from patient 2 but unconfirmed.
- **Body systems:** nervous, musculoskeletal, auditory, haematological, reproductive.
- **Suggested UBERON labels:** brain; cerebral cortex; corpus callosum; skeletal muscle tissue; inner ear / cochlea; penis/urethra (hypospadias); ovary (provisional); liver (model data).
- **Subcellular:** mitochondrial inner membrane, where DIC is an integral membrane carrier, and mitochondrial nucleoid (site of the mtDNA loss). Suggested GO CC labels: mitochondrial inner membrane; mitochondrial nucleoid.
- **Lateralization:** systemic and bilateral (inferred). No asymmetry has been reported.

---

## 8. Temporal Development

- **Onset:** childhood (index patient symptomatic in childhood, studied at age 9). The exact age at seizure onset was not retrievable. Hypospadias and corpus callosum hypoplasia point to prenatal involvement.
- **Course:** progressive ("progressive form of epileptic encephalopathy", search snippet).
- **Duration:** lifelong.
- **Remission:** none reported.
- **Staging:** no staging system exists.
- **Critical periods:** not defined. In general, early diagnosis matters for seizure management and genetic counselling.

---

## 9. Inheritance and Population

- **Inheritance:** autosomal recessive (OMIM; GenCC).
- **Epidemiology:** prevalence is unknown, with 1–2 reported individuals. It is an ultra-rare disorder (Orphanet prevalence class not retrieved).
- **Penetrance and expressivity:** cannot be estimated. The two possible patients differ a great deal (paediatric epileptic encephalopathy vs. adolescent spastic quadriparesis with ovarian failure). This could mean variable expressivity or that the second case is not caused by SLC25A10.
- **Consanguinity:** the index family was non-consanguineous.
- **Not reported:** founder effects, anticipation, germline mosaicism.
- **Carrier frequency:** not retrieved from gnomAD.
- **Demographics:** the index patient's origin was not retrieved; the authors are an Italian group. Patient 2's origin was not retrieved. Sex: 1 male, 1 female (provisional).

---

## 10. Diagnostics

- **Laboratory:** plasma and CSF lactate (values not retrieved); standard metabolic work-up for mitochondrial disease.
- **Muscle biopsy:** respiratory-chain enzyme assays (complex I about 27% of control) and mtDNA copy number by qPCR (about 40% reduction), as in PMID 29211846.
- **Fibroblast studies** (functional confirmation of variants):
  - SLC25A10 RNA quantity and RT-PCR for splicing;
  - Western blot for DIC protein;
  - transport assays in proteoliposomes;
  - NADPH/NADP⁺ and GSH/GSSG ratios.
- **Imaging:** brain MRI (hypoplasia of the corpus callosum).
- **Electrophysiology:** EEG for epileptic encephalopathy; audiometry or ABR for hearing.
- **Genetic testing:**
  - Exome or genome sequencing, ideally as a trio, was the diagnostic route (PMID 29211846; PMID 35499102). SLC25A10 appears on mitochondrial and epilepsy gene panels (Genomics England PanelApp: https://panelapp.genomicsengland.co.uk/panels/entities/SLC25A10).
  - Genome sequencing or RNA-seq is especially useful because one causal allele combined a synonymous and a deep-intronic variant (c.790-37G>A), which exome filtering can miss.
  - mtDNA sequencing and copy number help separate this from primary mtDNA disease.
  - CMA, karyotype, FISH and repeat-expansion testing are not relevant except to exclude other causes.
- **Diagnostic criteria:** no formal criteria exist. Diagnosis rests on biallelic SLC25A10 variants plus mitochondrial biochemical evidence.
- **Differential diagnosis:** other MTDPS genes (POLG, TWNK, TK2, DGUOK, SUCLA2, SUCLG1, RRM2B, FBXL4, MPV17); other SLC25 carrier deficiencies (SLC25A1, SLC25A12, SLC25A22, SLC25A42; reviewed by Palmieri 2020, https://www.mdpi.com/2218-273X/10/4/655); isolated complex I deficiency; other genetic developmental and epileptic encephalopathies.
- **Screening:** no newborn screening. Carrier and cascade testing is possible once the family variants are known.

---

## 11. Outcome / Prognosis

- No survival or life-expectancy data exist. The index patient was alive at 9 years with a severe, progressive, drug-resistant course; patient 2 was 18 at report.
- **Morbidity:** severe neurodevelopmental disability, intractable seizures, hypotonia, hearing loss.
- **Complications:** inferred from mitochondrial epileptic encephalopathies (status epilepticus, aspiration, respiratory infection); not documented for this disorder.
- No prognostic biomarkers or QoL measurements exist.

---

## 12. Treatment

- **No disease-specific therapy exists.** I could not retrieve treatment details from Punzi et al. The epilepsy is described as "intractable", which implies it resisted multiple antiseizure drugs.
- **Supportive management (general mitochondrial-disease practice; not evidence specific to this disease):**
  - antiseizure medication, avoiding valproate in suspected mtDNA-maintenance disorders;
  - possibly a mitochondrial cofactor "cocktail" (coenzyme Q10, riboflavin, carnitine);
  - nutritional support;
  - hearing aids or cochlear implant;
  - physiotherapy, occupational and speech therapy.
- **Speculative, mechanism-based idea:** antioxidant or NADPH/GSH-supporting approaches (e.g., N-acetylcysteine), based on the redox defect. **No supporting clinical data were found.**
- Suggested NCIT labels: Antiepileptic Agent; Coenzyme Q10; Riboflavin; Levocarnitine; Acetylcysteine; Physical Therapy; Speech Therapy; Hearing Aid.
- **Gene, cell, RNA or targeted therapies:** none. No ClinicalTrials.gov entries specific to SLC25A10 were found.
- **Pharmacogenomics:** none.

---

## 13. Prevention

- **Primary prevention:** genetic counselling for families (recurrence risk 25% per pregnancy for carrier parents); carrier testing of relatives; prenatal diagnosis or PGT-M once both familial variants are confirmed.
- **Secondary prevention:** no population screening; early exome or genome testing in children with epileptic encephalopathy and complex I deficiency.
- **Tertiary prevention:** seizure control, avoiding mitochondrial-toxic drugs (inferred), managing intercurrent illness and fever (inferred).
- **Vaccination and public-health measures:** not applicable.

---

## 14. Other Species / Natural Disease

- No naturally occurring animal disease was found (OMIA not queried successfully).
- **Orthologues:** mouse Slc25a10 (NCBI Gene 27376, MGI:1353497; https://www.ncbi.nlm.nih.gov/gene/27376); *S. cerevisiae* DIC1, described as "the ortholog and functional analog of SLC25A10" (PMID 29211846; SGD reference S000207255, https://www.yeastgenome.org/reference/S000207255).
- **Conservation:** the role of mitochondrial dicarboxylate exchange is conserved from yeast to mammals (review: https://pmc.ncbi.nlm.nih.gov/articles/PMC8539049/).
- **Zoonotic potential:** not applicable.

---

## 15. Model Organisms

| Model | Type | Key phenotype | Recapitulation | Source |
|---|---|---|---|---|
| *S. cerevisiae* ΔDIC1 | Knockout (yeast) | Impaired respiration; lower mtDNA copy number; H₂O₂ sensitivity on respiratory medium | Good for mtDNA depletion and OXPHOS defect; no neurological phenotype | PMID 29211846 |
| Patient fibroblasts | Primary human cells | No DIC protein; ~10× less mRNA; 4× lower NADPH/NADP⁺ and GSH/GSSG | Molecular phenotype | PMID 29211846 |
| HepG2 / 3T3-L1 siRNA knockdown | In vitro (human hepatoma, mouse preadipocyte) | Less citrate export, lower ACC1 and malonyl-CoA, less triglyceride | Metabolic function only | PMID 16027120 |
| Hepa1-6 CRISPR knockout | In vitro (mouse hepatoma) | Disordered glucose homeostasis, more oxidative stress, damaged ETC function | Partial (redox, ETC) | snippet via search (PMC11419125); not verified |
| Mouse whole-body knockout-first (EUCOMM tm1a, MGI:4460471) | Mammalian KO | Viable; lower body weight at weaning in both sexes, normalised by about 6 weeks | Poor: no reported seizures or neurological disease | bioRxiv 10.1101/2024.09.12.612761 (PMID 39314408); https://www.informatics.jax.org/allele/MGI:4460471 |
| Mouse liver-specific knockout (DiC LivKO) | Conditional KO | Less lactate/pyruvate-driven gluconeogenesis, hyperglycaemia and hyperinsulinaemia on Western diet | Not a disease model; physiology | same preprint |
| Commercial KOs (genOway conditional; Cyagen S-KO-08892) | Mouse | Vendor-claimed "metabolic dysfunction, reduced growth" | Not peer reviewed | https://www.genoway.com/product/knockout-mouse-models/slc25a10 |

**Limitations:** no model reproduces the epileptic encephalopathy. Neural-specific knockout, iPSC-derived neurons and zebrafish models have not been reported (none found). MGI lists 4 phenotypes from 1 allele (https://informatics.jax.org/marker/phenotypes/MGI:1353497), but I could not retrieve the specific terms.

---

## Key evidence summary (PMIDs)

- **29211846:** Punzi G et al., *Hum Mol Genet* 2018. Index patient, variants, fibroblast and yeast work. Primary evidence.
- **35499102:** *Twin Res Hum Genet* (~2022). Possible second patient (18-year-old female; confounding HFE and TTN variants).
- **16027120:** Mizuarai S et al., *J Biol Chem* 2005. Slc25a10 as the malate supplier for lipogenic citrate export (in vitro).
- **39314408 / bioRxiv 10.1101/2024.09.12.612761:** Pape, Falls-Hubert, Taylor et al. 2024. DiC mediates hepatic gluconeogenesis (mouse; preprint).
- **Palmieri F, Scarcia P, Monné M**, *Biomolecules* 2020;10(4):655. Review of SLC25 diseases. PMID not retrieved.
- **41057306:** SLC25A10 and ferroptosis in cervical cancer. Context only.

**Main gaps to close by direct access to the Punzi 2018 full text and OMIM 618972:**
- age at onset, seizure types, EEG and MRI details;
- lactate values and treatment response;
- the exact transcript and the frameshift-vs-nonsense discrepancy;
- gnomAD allele frequencies and ClinVar classifications;
- the Orphanet label for ORPHA:254875;
- numeric IDs for all suggested ontology terms.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 12 |
| Resolved | 6 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 6 |
| Quoted claims checked | 3 |
| Quoted claims found in source | 0 |
| Quoted claims **not** found in source | 3 |
| Quoted claims with nothing to check against | 2 |
| References weighed for topical relevance | 6 |
| On topic | 2 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:29211846` *(abstract only)*: "displays growth defect in respiratory medium after addition of H2O2"
  - closest text in source: "Whole exome sequencing was performed in a familiar trio (trio-WES) with a child affected by severe epileptic encephalopathy associated with respiratory complex I deficiency and mitochondrial DNA depletion in skeletal muscle"
- `PMID:29211846` *(abstract only)*: "impairment in mitochondrial respiration and decrease in mtDNA copy number"
  - closest text in source: "The yeast SLC25A10 ortholog knockout strain showed defects in mitochondrial respiration and mitochondrial DNA content, similarly to what observed in the patient skeletal muscle, and growth susceptibility to oxidative stress"
- `PMID:29211846` *(abstract only)*: "the ortholog and functional analog of SLC25A10"
  - closest text in source: "Genetic and functional analyses conducted on patient fibroblasts showed that SLC25A10 mutations are associated with reduction in RNA quantity and aberrant RNA splicing, and to absence of SLC25A10 protein and its transporting function"

### Quotes that could not be checked

There was no text to compare these against, so they are neither confirmed nor contradicted:

- `PMC:PMC9182050`: "is not translated due to the premature stop codon mutation"
  - The PMC ID service was unreachable, so the quote was not checked
- `PMC:PMC4496216`: "NADPH production independent of the PPP pathway"
  - The PMC ID service was unreachable, so the quote was not checked

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 7 |
| Resolved | 1 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 6 |
| Terms whose name was checked | 1 |
| Terms named correctly | 0 |
| Terms named as a **different** term | 1 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `DOID:0070450` (3 mentions) - the report calls it "Disease Ontology"; DOID calls it **mitochondrial DNA depletion syndrome 19**

### Terms the ontology service could not be reached for

2 term(s) could not be checked because the ontology service was unreachable (a timeout, 5xx, 408 or 429), not because anything looks wrong with them. Re-run when the service is reachable -- the label cache resumes, so only the unresolved terms are retried:

- `MONDO:0033545` (2 mentions)
- `MGI:4460471` (3 mentions)

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `ORPHA`, `OMIM`, `MGI`.