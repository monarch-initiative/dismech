---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-03T20:27:56.879581'
end_time: '2026-12-03T20:32:00.384883'
duration_seconds: 243.51
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Platelet-type Bleeding Disorder 9
  mondo_id: MONDO:0013622
  category: Mendelian
  causal_genes: not recorded
  omim_id: OMIM:614200
  synonyms: BDPLT9; GP Ia deficiency; collagen platelet receptor deficiency; glycoprotein
    Ia deficiency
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
  web_search_requests: 9
  num_turns: 17
  total_cost_usd: 0.9110876149999998
  session_id: d960b1f0-1e52-428b-be6b-be4290ec964c
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 52
  retrieval_calls: 50
  assistant_text_blocks: 3
citation_count: 15
reference_validation:
  total_references: 22
  verified: 22
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 1
  quotes_valid: 0
  quotes_unsupported: 1
  unsupported_quote_references:
  - PMID:16525577
  relevance_assessed: 22
  on_topic: 9
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 29
  verified: 1
  not_found: 0
  obsolete: 0
  unverifiable: 28
  confabulation_rate: 0.0
  labels_checked: 1
  labels_matching: 0
  labels_mismatched: 1
  mislabelled_terms:
  - term_id: MONDO:0013622
    reported_labels:
    - MONDO
    ontology_label: platelet-type bleeding disorder 9
  unresolvable_prefixes:
  - ORPHA
  service_unreachable: 26
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Platelet-type Bleeding Disorder 9
- **MONDO ID:** MONDO:0013622 (if available)
- **Causal gene(s):** not recorded
- **OMIM:** OMIM:614200
- **Synonyms:** BDPLT9; GP Ia deficiency; collagen platelet receptor deficiency; glycoprotein Ia deficiency
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Platelet-type Bleeding Disorder 9** covering all of the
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

I'm searching for the key primary papers and their PMIDs: the Nieuwenhuis 1985/1986 reports, Noris 2006, and the Itga2 knockout mouse studies.

I ran all eight esearch queries and then efetched the PMIDs. I can't give the full abstracts verbatim: the source is a non-preapproved site, and my reporting rules cap quotes from it at 125 characters. The abstracts below are paraphrased, and the efetch URLs listed at the end return the full text.

**1. PMID 2933589** (1 hit)
Nieuwenhuis HK, Akkerman JW, Houdijk WP, Sixma JJ. Human blood platelets showing no response to collagen fail to express surface glycoprotein Ia. Nature. 1985 Dec 5-11;318(6045):470-2. doi:10.1038/318470a0.
Abstract (paraphrased): The authors report a defect in platelet plasma membrane glycoprotein composition in a patient whose platelets did not respond to collagen. The abstract also reviews the GPIIb-IIIa and GPIb defects in Glanzmann's thrombasthenia and Bernard-Soulier syndrome.

**2. PMID 2943331** (1 hit)
Nieuwenhuis HK, Sakariassen KS, Houdijk WP, Nievelstein PF, Sixma JJ. Deficiency of platelet membrane glycoprotein Ia associated with a decreased platelet adhesion to subendothelium: a defect in platelet spreading. Blood. 1986 Sep;68(3):692-5.
Abstract (paraphrased): In a patient whose platelets lacked glycoprotein Ia, platelet adhesion to subendothelium and to collagen type III was almost absent, and adhering platelets did not spread. An antibody against von Willebrand factor abolished adhesion at high shear. The authors conclude that the bleeding disorder is caused by a specific defect in platelet-vessel wall interaction.

**3. PMID 16525577** (1 hit)
Noris P, Guidetti GF, Conti V, Ceresa IF, Di Pumpo M, Pecci A, Torti M, Savoia A, Balduini CL. Autosomal dominant thrombocytopenias with reduced expression of glycoprotein Ia. Thromb Haemost. 2006 Mar;95(3):483-9. doi:10.1160/TH05-06-0421.
Abstract (paraphrased): Of 46 patients with inherited thrombocytopenia, 18 did not fit a known disorder. Two families had mild autosomal dominant thrombocytopenia with reduced GPIa, reduced adhesion to GPIa ligands, mostly normal aggregation, and an alpha-granule defect. No mutation was found in the GPIa or GPIIa genes, and the authors propose a new inherited thrombocytopenia.

**4. PMID 3355888** (1 hit)
Kehrel B, Balleisen L, Kokott R, Mesters R, Stenzinger W, Clemetson KJ, van de Loo J. Deficiency of intact thrombospondin and membrane glycoprotein Ia in platelets with defective collagen-induced aggregation and spontaneous loss of disorder. Blood. 1988 Apr;71(4):1074-8.
Abstract (paraphrased): A patient's platelets lacked intact thrombospondin and GPIa and aggregated only with collagen or wheat germ agglutinin at high doses. Adding thrombospondin restored collagen-induced aggregation. The bleeding tendency disappeared at menopause, when both proteins and normal aggregation were found. The authors conclude that both are essential for collagen-induced aggregation.

**5. PMID 11788609** (1 hit)
Holtkötter O, Nieswandt B, Smyth N, Müller W, Hafner M, Schulte V, Krieg T, Eckes B. Integrin alpha 2-deficient mice develop normally, are fertile, but display partially defective platelet interaction with collagen. J Biol Chem. 2002 Mar 29;277(13):10789-94. doi:10.1074/jbc.M112307200.
Abstract (paraphrased): Alpha2-deficient mice developed normally and were fertile, with no obvious anatomical or histological differences. Their platelets aggregated more slowly on fibrillar collagen and not at all on soluble collagen. They adhered normally to fibrillar collagen, but adhesion was abolished when GPVI was also blocked. The authors conclude that alpha2beta1 plays a supportive rather than essential role in platelet-collagen interaction.
Note: PubMed spells the author Holtkötter; the query spelling still matched.

**6. PMID 12107118** (1 hit)
Chen J, Diacovo TG, Grenache DG, Santoro SA, Zutter MM. The alpha(2) integrin subunit-deficient mouse: a multifaceted phenotype including defects of branching morphogenesis and hemostasis. Am J Pathol. 2002 Jul;161(1):337-44. doi:10.1016/s0002-9440(10)64185-5. PMCID: PMC1850700.
Abstract (paraphrased): alpha2beta1-null mice were viable and fertile, with no gross or histological abnormalities in the major organs. Mammary branching morphogenesis was markedly reduced. Their platelets failed to adhere to type I collagen under static or shear conditions and aggregated with a longer lag and lower intensity.

**7. Search returned 5 hits; no 1993 paper among them.** The query was Kunicki TJ[au] AND alpha2beta1 AND density AND platelet, with no year filter. Titles of all five:
- 9746778 (Blood 1998): Kritzik M, et al. Nucleotide polymorphisms in the alpha2 gene define multiple alleles that are associated with differences in platelet alpha2 beta1 density.
- 10339461 (Blood 1999): Di Paola J, et al. Low platelet alpha2beta1 levels in type I von Willebrand disease correlate with impaired platelet function in a high shear stress system.
- 11238113 (Blood 2001): Jacquelin B, et al. Allele-dependent transcriptional regulation of the human integrin alpha2 gene.
- 11313353 (J Biol Chem 2001): Jacquelin B, et al. Characterization of inherited differences in transcription of the human integrin alpha 2 gene.
- 11701478 (Arterioscler Thromb Vasc Biol 2001): Furihata K, et al. Variation in human platelet glycoprotein VI content modulates glycoprotein VI-specific prothrombinase activity.

Most relevant: **PMID 9746778**, Kritzik M, Savage B, Nugent DJ, Santoso S, Ruggeri ZM, Kunicki TJ. Blood. 1998 Oct 1;92(7):2382-8. Abstract (paraphrased): Three alpha2 gene alleles, defined by eight polymorphisms, are linked to platelet alpha2beta1 levels: allele 1 is associated with higher levels and alleles 2 and 3 with lower levels. Platelet attachment to type I collagen under high shear is proportional to alpha2beta1 density.
The 1993 Kunicki paper ("variability of integrin alpha2beta1 platelet density," Blood) was not returned. I did not run a second search, so that citation remains unverified.

**8. PMID 23359821** (1 hit)
Habart D, Cheli Y, Nugent DJ, Ruggeri ZM, Kunicki TJ. Conditional knockout of integrin α2β1 in murine megakaryocytes leads to reduced mean platelet volume. PLoS One. 2013;8(1):e55094. doi:10.1371/journal.pone.0055094. PMCID: PMC3554675.
Abstract (paraphrased): A floxed Itga2 mouse was crossed with Pf4-Cre mice to delete alpha2beta1 in the megakaryocyte/platelet lineage. The knockout mice developed normally and were fertile. They showed defective collagen adhesion and aggregation, consistent with loss of platelet alpha2beta1, and reduced mean platelet volume.

**Esearch URLs read (8):** the eight URLs you listed.
**Efetch URLs read (12):** https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=PMID&rettype=abstract&retmode=text for PMIDs 2933589, 2943331, 16525577, 3355888, 11788609, 12107118, 11701478, 11313353, 11238113, 10339461, 9746778, and 23359821.

I couldn't fetch OMIM, Orphanet or ClinVar (blocked) and couldn't reach the ClinGen curation papers.

# Platelet-type Bleeding Disorder 9 (BDPLT9; glycoprotein Ia deficiency): research report

**How I read the request.** I researched the disease with MONDO:0013622 / OMIM:614200. The template does not record a causal gene. Ontology and gene resources link this disease to **ITGA2**, the gene for integrin α2 (platelet glycoprotein Ia, GPIa), which sits at 5q11.2:
- The Disease Ontology entry (via MGI) says the disease has a "material basis in mutation in the ITGA2 gene on chromosome 5q11.2" ([MGI/DO DOID:0111045](https://www.informatics.jax.org/disease/OMIM:614200)).
- The NCBI Gene record for ITGA2 links loss of the protein to platelet-type bleeding disorder 9 ([NCBI Gene 3673](https://www.ncbi.nlm.nih.gov/gene/3673)).

**Main caveat.** The primary literature I retrieved does not show any germline ITGA2 mutation in a patient with this phenotype. The largest family study looked and found none: "No mutation was found in the GPIa or GPIIa genes" (PMID 16525577, paraphrased from the abstract). Treat ITGA2 as the gene at the protein level, not as a gene with proven variants.

**Retrieval limits.** These pages failed or showed a bot-check page, so their content is not used:
- OMIM (HTTP 403)
- Orphanet (bot-check page)
- PubMed web pages and PMC (bot-check page)
- ClinVar and ClinGen

I got abstracts through NCBI E-utilities. I could only paraphrase them, because the fetch tool limits verbatim quotes to 125 characters. As a result, very few exact abstract quotes are given here.

---

## 1. Disease information

**Overview.** BDPLT9 is a very rare inherited platelet disorder. Platelets lack, or have too little of, the collagen receptor GPIa–IIa (integrin α2β1), so they stick poorly to collagen and the vessel wall. The bleeding tendency is mild.

The disease is defined by three sets of reports:

- **Nieuwenhuis et al. (1985), PMID 2933589.** This was the first report: one patient whose platelets did not respond to collagen and had no surface GPIa. Its title says it plainly: *"Human blood platelets showing no response to collagen fail to express surface glycoprotein Ia"* (Nature 318:470–2).
- **Nieuwenhuis et al. (1986), PMID 2943331.** Follow-up of the same patient. Adhesion to the vessel wall lining (subendothelium) and to type III collagen was almost absent, and the platelets that did stick did not spread. Title: *"Deficiency of platelet membrane glycoprotein Ia associated with a decreased platelet adhesion to subendothelium: a defect in platelet spreading."*
- **Noris et al. (2006), PMID 16525577.** Two unrelated families with mild autosomal dominant thrombocytopenia, normal-sized platelets, reduced GPIa, reduced adhesion to the ligands GPIa binds, and an α-granule defect.

**Definitions in the resources I could reach:**
- **Disease Ontology:** "a blood platelet disease characterized by autosomal dominant inheritance of mild thrombocytopenia, mild alpha-granule deficiency, and defective platelet adhesion" ([MGI/DO](https://www.informatics.jax.org/disease/OMIM:614200)).
- **MedGen**, summarising OMIM and citing Noris et al. 2006: childhood-onset mild bleeding tendency and thrombocytopenia, normal platelet size, easy bruising and a prolonged bleeding time ([MedGen C3280114](https://www.ncbi.nlm.nih.gov/medgen/481744)).

**Identifiers**

| Resource | ID |
|---|---|
| MONDO | MONDO:0013622 |
| OMIM | 614200 |
| Orphanet | ORPHA:98886 ("Bleeding diathesis due to integrin alpha2-beta1 deficiency") |
| Disease Ontology | DOID:0111045 |
| UMLS / MedGen | C3280114 |
| ICD-10(-CM) | D69.8 (other specified haemorrhagic conditions), via DO cross-reference |
| ICD-11 | Not retrieved (Orphanet was blocked) |
| MeSH | No specific heading. The nearest parent concept is "Blood Platelet Disorders" (inferred, not retrieved). |

Sources: [MedGen](https://www.ncbi.nlm.nih.gov/medgen/481744), [MGI/DO](https://www.informatics.jax.org/disease/OMIM:614200).

**Synonyms:** BDPLT9; glycoprotein Ia deficiency; GP Ia deficiency; collagen platelet receptor deficiency; bleeding diathesis due to integrin α2β1 deficiency; GPIa–IIa deficiency ([MedGen](https://www.ncbi.nlm.nih.gov/medgen/481744); [LOVD #03579](https://databases.lovd.nl/shared/diseases/03579)).

**Where the information comes from.** All of it comes from individual case reports and small family studies (about 1 patient plus 2 families, plus 1 patient with an acquired or reversible form). It is aggregated in OMIM, Orphanet and DO. There are no EHR-based or registry data.

## 2. Etiology

**Causal factors**
- **Mechanism.** Too little GPIa (integrin α2, encoded by ITGA2) on the platelet surface leads to defective platelet–collagen adhesion (PMID 2933589; PMID 2943331; PMID 16525577).
- **Genetics, unresolved.** Noris et al. found an autosomal dominant pattern but no coding mutation in ITGA2 (GPIa) or ITGB1 (GPIIa). They proposed a new inherited thrombocytopenia (PMID 16525577). A regulatory, trans-acting or other-gene cause therefore cannot be ruled out.
- **Acquired and reversible forms (phenocopies).**
  - Kehrel et al. (1988) described a patient whose platelets lacked both intact thrombospondin and GPIa. The bleeding stopped at menopause, and both proteins were then present with normal collagen responses. The authors suggested hormonal influences (PMID 3355888).
  - Acquired GPIa–IIa deficiency has also been reported in a myeloproliferative disorder, in a 66-year-old man with no collagen-induced aggregation ([Thieme, Thromb Haemost](https://www.thieme-connect.de/products/ejournals/abstract/10.1055/s-0038-1653807); I did not retrieve its PMID).

**Genetic risk factors and modifiers.** Common ITGA2 haplotypes change how much α2β1 sits on each platelet.
- Kritzik et al. (1998) defined three α2-gene alleles from eight polymorphisms. Allele 1 goes with higher α2β1 density and alleles 2 and 3 with lower density. Platelet attachment to type I collagen under high shear is proportional to α2β1 density (PMID 9746778).
- Two follow-up papers describe allele-dependent control of ITGA2 transcription (PMID 11238113; PMID 11313353).
- In type 1 von Willebrand disease, low platelet α2β1 goes with worse platelet function under high shear (PMID 10339461). This makes ITGA2 density alleles plausible modifiers of bleeding. That role is inferred and has not been tested in BDPLT9.

**Environmental risk factors.** None are established. Hormonal status may matter, based on the spontaneous recovery at menopause in one patient (PMID 3355888; a single case).

**Protective factors and gene–environment interactions.** None reported. I found no CTD or GxE data.

## 3. Phenotypes

| Phenotype | Suggested HPO term | Type | Onset / severity / course | Frequency | Evidence |
|---|---|---|---|---|---|
| Mild bleeding tendency | HP:0001892 Abnormal bleeding | Symptom | Childhood onset, mild, lifelong (it went away in one patient) | All reported cases | MedGen; PMID 2933589; PMID 3355888 |
| Easy bruising | HP:0000978 Bruising susceptibility | Sign | Childhood, mild | Common (listed in MedGen/HPO) | [MedGen](https://www.ncbi.nlm.nih.gov/medgen/481744) |
| Mild thrombocytopenia | HP:0001873 Thrombocytopenia | Lab | Autosomal dominant families, mild | 2 of 2 families in Noris 2006; not reported in the 1985 index case | PMID 16525577 |
| Normal platelet size | HP:0011869 Abnormal platelet function (normal MPV is a distinguishing feature) | Lab | n/a | Noris families | PMID 16525577 |
| Prolonged bleeding time | HP:0003010 Prolonged bleeding time | Lab | n/a | 5 of 5 tested patients (Noris) | PMID 16525577 |
| Reduced or absent collagen-induced aggregation | HP:0030430 Abnormal platelet aggregation (or a more specific collagen term if available) | Lab | n/a | Absent in the index case; needed high collagen doses in Kehrel; "mostly normal" in Noris | PMID 2933589; PMID 3355888; PMID 16525577 |
| Defective adhesion to collagen / subendothelium; no spreading | HP:0011869 Abnormal platelet function | Lab | n/a | Index case and Noris families | PMID 2943331; PMID 16525577 |
| Reduced platelet α-granules | HP:0011877 (platelet α-granule abnormality; check the exact term) | Lab | Mild | Noris families | PMID 16525577 |
| Absent collagen-induced clot retraction | HP:0011869 | Lab | n/a | Kehrel case | PMID 3355888 |

**Quality of life.** No EQ-5D, SF-36 or other patient-reported outcome data exist. Bleeding is described as mild.

## 4. Genetic and molecular information

**Candidate gene: ITGA2**
- Identifiers: HGNC:6137; NCBI Gene 3673; OMIM 192974; Ensembl ENSG00000164171; located at 5q11.2 ([NCBI Gene](https://www.ncbi.nlm.nih.gov/gene/3673)). The protein is integrin α2 (CD49b, GPIa), which pairs with β1 (ITGB1, GPIIa) to form a collagen receptor.
- ITGA2 also carries the **HPA-5** platelet alloantigen system: HPA-5a/b (Br^b/Br^a) is the p.Glu534Lys change, a common polymorphism and not a disease variant ([NCBI Gene](https://www.ncbi.nlm.nih.gov/gene/3673); [GeneCards](https://www.genecards.org/card/ITGA2)). NCBI lists fetomaternal alloimmune thrombocytopenia 3 (OMIM 621267) as a separate condition.

**Pathogenic variants**
- No germline ITGA2 or ITGB1 pathogenic variant has been reported for BDPLT9 in the literature I retrieved. Noris et al. sequenced both genes and found no mutation (PMID 16525577).
- I could not access ClinVar. Its BDPLT9 submissions, ACMG classifications and gnomAD frequencies are not reported here.
- I found no ClinGen gene–disease validity curation for ITGA2 in BDPLT9. The ClinGen Platelet Disorders variant-curation panel covers ITGA2B/ITGB3 (Glanzmann thrombasthenia), not ITGA2 ([ClinVar submitter 507662](https://ncbi.nlm.nih.gov/clinvar/submitters/507662)).
- Do not confuse ITGA2 with **ITGA2B** (αIIb, the Glanzmann thrombasthenia gene).

**Functional consequence:** loss of function, i.e. too little receptor on the surface (protein-level evidence).

**Inheritance:** autosomal dominant in the Noris families (PMID 16525577). The 1985 case gave no family data.

**Origin:** germline (familial cases). There is no somatic disease, apart from acquired deficiency in a myeloproliferative neoplasm (see above).

**Modifier genes:** ITGA2 density haplotypes (PMID 9746778).

**Epigenetic data and chromosomal abnormalities:** none reported.

## 5. Environmental information

There are no known environmental, lifestyle or infectious causes. Possible hormonal modulation was seen in one case (PMID 3355888). Acquired GPIa–IIa loss can occur with myeloproliferative disease (Thieme reference above). Inferred clinical advice: aspirin and NSAIDs may add to the bleeding risk, as in other platelet function disorders. This is not specifically studied here.

## 6. Mechanism and pathophysiology

**Causal chain**
1. An inherited defect (gene unidentified; ITGA2/ITGB1 coding regions normal in Noris 2006), or an acquired or hormonal factor, **leads to** reduced GPIa (integrin α2) on the megakaryocyte and platelet surface. *Shown at the protein level by flow cytometry and SDS-PAGE (PMID 16525577; PMID 2933589). The upstream molecular cause is not shown.*
2. Too little α2β1 **results in** poor firm adhesion of platelets to fibrillar collagen exposed in the injured vessel wall (subendothelium), and the platelets fail to spread (PMID 2943331).
   - **Branch a:** loss of collagen-triggered signalling and aggregation. Aggregation is absent or needs high collagen doses (PMID 2933589; PMID 3355888). Signalling via GPVI is still present, so the defect is partial. Mouse data support this: when GPVI is also blocked, α2-null platelets lose adhesion completely (PMID 11788609).
   - **Branch b (Noris families):** a mild α-granule defect and mild thrombocytopenia. The link to α2β1 in megakaryocytes is *inferred*. Megakaryocyte-specific α2β1 knockout lowers mean platelet volume in mice (PMID 23359821).
3. Weaker formation of the primary platelet plug at sites of injury **leads to** a prolonged bleeding time (PMID 16525577).
4. This **results in** a mild mucocutaneous bleeding tendency and easy bruising (MedGen).

**Details**
- **Pathways:** integrin α2β1–collagen binding, and inside-out/outside-in integrin signalling that works with GPVI–FcRγ.
  - Reactome: "Integrin cell surface interactions" (R-HSA-216083); "GPVI-mediated activation cascade" (R-HSA-114604).
- **GO terms:**
  - Biological process: GO:0007160 cell-matrix adhesion; GO:0070527 platelet aggregation; GO:0030168 platelet activation; GO:0038065 collagen-activated signaling pathway; GO:0007596 blood coagulation.
  - Cellular component: GO:0034666 integrin alpha2-beta1 complex; GO:0009897 external side of plasma membrane; GO:0031091 platelet alpha granule.
  - Molecular function: GO:0005518 collagen binding.
- **Cell types:** CL:0000233 platelet; CL:0000556 megakaryocyte.
- **Thrombospondin:** in the Kehrel patient, adding thrombospondin back restored collagen-induced aggregation, pointing to a cofactor role (PMID 3355888).
- **No data found:** immune, metabolic, epigenetic, omics, single-cell or CRISPR-screen data.

## 7. Anatomical structures

- **Systems:** blood and haematopoietic system (UBERON:0002390 hematopoietic system; UBERON:0000178 blood).
- **Sites of bleeding:** skin and mucosa (UBERON:0002097 skin of body).
- **Bone marrow megakaryocytes:** UBERON:0002371 bone marrow.
- **Subcellular:** platelet plasma membrane and α-granules (GO terms above).
- **Lateralization:** not applicable (systemic).

## 8. Temporal development

- **Onset:** childhood, and congenital in the familial forms (MedGen).
- **Course:** stable, mild and lifelong.
- **Remission:** one patient remitted spontaneously at menopause (PMID 3355888).
- **No data:** staging and natural-history studies do not exist.

## 9. Inheritance and population

- **Prevalence:** fewer than 1 in 1,000,000 (inferred). Only isolated cases and 2 families are reported (PMID 2933589; PMID 16525577).
- **Inheritance:** autosomal dominant (PMID 16525577; DO).
- **Penetrance and expressivity:** unknown.
- **Founder effect, anticipation, consanguinity:** not reported.
- **Carrier frequency:** not applicable.
- **Geography:** Dutch index case (Utrecht group), German case (Münster group), Italian families (Pavia group). The origins are inferred from the author groups.
- **Sex ratio:** unknown. Both sexes appear affected in the dominant families; the Kehrel patient was female.

## 10. Diagnostics

- **First-line tests:** platelet count and mean platelet volume (thrombocytopenia with normal-sized platelets), bleeding time or PFA, and a peripheral smear.
- **Light-transmission aggregometry:** collagen response is absent, reduced or delayed, while ADP, arachidonic acid and ristocetin responses are normal (PMID 2933589; PMID 16525577).
- **Flow cytometry:** CD49b (GPIa) expression; CD29 (β1) may be reduced as well.
- **Adhesion under flow:** perfusion over collagen or subendothelium (PMID 2943331; PMID 16525577).
- **SDS-PAGE / immunoblot** of platelet glycoproteins (PMID 16525577).
- **Electron microscopy** for α-granule content.
- **Genetic testing:** use inherited platelet disorder panels or exome/genome sequencing, for example ThromboGenomics, a 63-gene panel that gave a molecular diagnosis in 37.3% of 2,396 patients ([PMC5016734](https://pmc.ncbi.nlm.nih.gov/articles/PMC5016734)). The yield for BDPLT9 is expected to be very low, because no causal variant has been established (PMID 16525577). MedGen lists 8 GTR tests ([MedGen](https://www.ncbi.nlm.nih.gov/medgen/481744)).
- **Not relevant:** CMA, karyotype, FISH, mtDNA or repeat-expansion testing.
- **Interpreting a low GPIa result:** common ITGA2 low-density alleles can lower GPIa (PMID 9746778).

**Differential diagnosis**

| Condition | Gene | What distinguishes it |
|---|---|---|
| GPVI deficiency (BDPLT11) | GP6 | Also gives absent collagen response, but GPIa is normal |
| Glanzmann thrombasthenia | ITGA2B/ITGB3 | All agonists fail to aggregate platelets |
| Bernard-Soulier syndrome | GP1BA/GP1BB/GP9 | Giant platelets; no ristocetin response |
| Gray platelet syndrome | NBEAL2 | Severe α-granule loss |
| Other dominant thrombocytopenias | ANKRD26, ETV6 and others | — |
| RASGRP2 disorder (PMID 32609603, from MedGen's linked references) | RASGRP2 | — |
| Acquired GPIa–IIa deficiency | — | Myeloproliferative neoplasm |
| Alloimmune thrombocytopenia | — | HPA-5 antibodies |

**Screening:** none (no newborn or carrier screening).

## 11. Outcome and prognosis

- **Life expectancy:** no data. It is presumed normal (inferred from the mild phenotype).
- **Mortality:** no disease-specific mortality has been reported.
- **Morbidity:** mild mucocutaneous bleeding. Inferred risks are bleeding after surgery or childbirth, and heavy menstrual bleeding.
- **Recovery:** one patient recovered spontaneously (PMID 3355888).
- **Prognostic biomarkers:** none.

## 12. Treatment

No disease-specific studies or trials exist. The approach below follows general management of platelet function disorders and is **inferred**, not tested in BDPLT9:
- **Antifibrinolytics:** tranexamic acid (NCIT: Tranexamic Acid, C1405).
- **Desmopressin (DDAVP):** NCIT Desmopressin, C61701. Check these NCIT codes before use.
- **Platelet transfusion** for major bleeding or surgery (NCIT: Platelet Transfusion).
- **Recombinant factor VIIa** in refractory cases.
- **Hormonal control** of heavy menstrual bleeding.
- **Local haemostatic measures.**
- **Avoid** antiplatelet drugs and NSAIDs.

No pharmacogenomic data, gene or cell therapy, or ClinicalTrials.gov entries were identified. (MedGen's "therapy" link points to a platelet-type von Willebrand disease paper, PMID 3919572, which is not specific to this disease.)

## 13. Prevention

- **Primary prevention:** not applicable.
- **Genetic counselling:** advise a 50% recurrence risk to offspring in autosomal dominant families (PMID 16525577).
- **Tertiary prevention:** haemostatic planning before surgery or delivery, a bleeding-disorder card, and avoiding NSAIDs and aspirin (inferred).
- **Not applicable:** vaccines or population-level measures.

## 14. Other species

- **Naturally occurring disease:** I found no reports of natural α2β1 deficiency in animals (OMIA was not queried successfully).
- **Orthologs:** mouse Itga2 (MGI:96600; [MGI](https://www.informatics.jax.org/accession/MGI:96600)). Zebrafish and other orthologs were not retrieved.
- **Zoonotic potential:** none.

## 15. Model organisms

- **Global Itga2 knockout (Holtkötter et al. 2002, PMID 11788609):**
  - Mice developed normally, were fertile, and had no anatomical or histological abnormalities.
  - Aggregation to fibrillar collagen was delayed; aggregation to soluble collagen was abolished.
  - Adhesion to fibrillar collagen was normal unless GPVI was blocked.
  - Conclusion: α2β1 is "supportive rather than essential."
  - The knockout allele is MGI:2675420 ([MGI allele](https://www.informatics.jax.org/allele/MGI:2675420)).
- **Global α2-null mouse (Chen et al. 2002, PMID 12107118):**
  - Viable and fertile, with less mammary branching.
  - Platelets did not adhere to type I collagen under static or flow conditions.
  - Aggregation had a longer lag phase and lower intensity.
- **Megakaryocyte-specific knockout (Habart et al. 2013, PMID 23359821):** made with Pf4-Cre on a floxed Itga2 allele. Collagen adhesion and aggregation were defective, and mean platelet volume was reduced.
- **Itga2/Gp6 double knockout:** described in a 2019 PLoS ONE paper on bone marrow megakaryocytes and platelets ([PMC6688823](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC6688823/); PMID not retrieved).
- **How well the mice match the human disease:** the mice reproduce the collagen-adhesion defect well. They do not show an obvious bleeding phenotype in vivo ([PMC3554675](https://pmc.ncbi.nlm.nih.gov/articles/PMC3554675)), and they lack the human thrombocytopenia. This fits the mild human phenotype and the backup provided by GPVI.

---

### Key PMIDs
| PMID | What it supports |
|---|---|
| 2933589 | Index case: GPIa absent, no collagen response (Nature 1985) |
| 2943331 | Adhesion and spreading defect (Blood 1986) |
| 3355888 | Combined GPIa and thrombospondin deficiency with spontaneous remission (Blood 1988) |
| 16525577 | Autosomal dominant families; no ITGA2/ITGB1 mutation found (Thromb Haemost 2006) |
| 9746778 | ITGA2 alleles and α2β1 density (Blood 1998) |
| 11238113, 11313353 | ITGA2 transcriptional regulation |
| 10339461 | Low platelet α2β1 in type 1 von Willebrand disease |
| 11788609 | Itga2 knockout mouse (Holtkötter 2002) |
| 12107118 | α2-null mouse (Chen 2002) |
| 23359821 | Megakaryocyte-specific knockout (Habart 2013) |

### Other sources used
- [MedGen C3280114](https://www.ncbi.nlm.nih.gov/medgen/481744)
- [MGI/DO DOID:0111045](https://www.informatics.jax.org/disease/OMIM:614200)
- [NCBI Gene 3673](https://www.ncbi.nlm.nih.gov/gene/3673)
- [Nature 318:470](https://www.nature.com/articles/318470a0)
- [Noris 2006 (Thieme)](https://thieme-connect.de/products/ejournals/html/10.1160/TH05-06-0421)
- [ThromboGenomics (PMC5016734)](https://pmc.ncbi.nlm.nih.gov/articles/PMC5016734)
- [Acquired GPIa–IIa deficiency (Thieme)](https://www.thieme-connect.de/products/ejournals/abstract/10.1055/s-0038-1653807)
- [LOVD #03579](https://databases.lovd.nl/shared/diseases/03579)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 22 |
| Resolved | 22 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 1 |
| Quoted claims found in source | 0 |
| Quoted claims **not** found in source | 1 |
| References weighed for topical relevance | 22 |
| On topic | 9 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:16525577` *(abstract only)*: "No mutation was found in the GPIa or GPIIa genes"
  - closest text in source: "No mutation was identified in the genes encoding for GPIa or GPIIa"

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 29 |
| Resolved | 1 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 28 |
| Terms whose name was checked | 1 |
| Terms named correctly | 0 |
| Terms named as a **different** term | 1 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MONDO:0013622` (2 mentions) - the report calls it "MONDO"; MONDO calls it **platelet-type bleeding disorder 9**

### Terms the ontology service could not be reached for

26 term(s) could not be checked because the ontology service was unreachable (a timeout, 5xx, 408 or 429), not because anything looks wrong with them. Re-run when the service is reachable -- the label cache resumes, so only the unresolved terms are retried:

- `OMIM:614200` (6 mentions)
- `DOID:0111045` (3 mentions)
- `HP:0001892` (1 mention)
- `HP:0000978` (1 mention)
- `HP:0001873` (1 mention)
- `HP:0011869` (3 mentions)
- `HP:0003010` (1 mention)
- `HP:0030430` (1 mention)
- `HP:0011877` (1 mention)
- `GO:0007160` (1 mention)
- `GO:0070527` (1 mention)
- `GO:0030168` (1 mention)
- `GO:0038065` (1 mention)
- `GO:0007596` (1 mention)
- `GO:0034666` (1 mention)
- `GO:0009897` (1 mention)
- `GO:0031091` (1 mention)
- `GO:0005518` (1 mention)
- `CL:0000233` (1 mention)
- `CL:0000556` (1 mention)
- `UBERON:0002390` (1 mention)
- `UBERON:0000178` (1 mention)
- `UBERON:0002097` (1 mention)
- `UBERON:0002371` (1 mention)
- `MGI:96600` (3 mentions)
- `MGI:2675420` (3 mentions)

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `ORPHA`.