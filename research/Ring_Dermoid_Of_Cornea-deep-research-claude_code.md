---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-28T21:54:18.633061'
end_time: '2026-12-28T22:00:36.071553'
duration_seconds: 377.44
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Ring Dermoid of Cornea
  mondo_id: MONDO:0008387
  category: Mendelian
  causal_genes: PITX2
  omim_id: OMIM:180550
  synonyms: Ring dermoid syndrome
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
  num_turns: 17
  total_cost_usd: 1.1483645450000002
  session_id: 97797df1-481b-445e-9079-1cd4df3aacc9
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 119
  retrieval_calls: 117
  assistant_text_blocks: 2
citation_count: 12
reference_validation:
  total_references: 21
  verified: 21
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 1
  quotes_valid: 1
  quotes_not_checkable: 1
  relevance_assessed: 21
  on_topic: 11
  validator_version: 0.8.0
term_validation:
  total_terms: 54
  verified: 3
  not_found: 0
  obsolete: 0
  unverifiable: 49
  confabulation_rate: 0.0
  labels_checked: 2
  labels_matching: 2
  not_configured: 2
  not_configured_terms:
  - ORPHA:91481
  - OMIM:180550
  service_unreachable: 48
  obsolescence_unchecked: 1
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Ring Dermoid of Cornea
- **MONDO ID:** MONDO:0008387 (if available)
- **Causal gene(s):** PITX2
- **OMIM:** OMIM:180550
- **Synonyms:** Ring dermoid syndrome
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Ring Dermoid of Cornea** covering all of the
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

Gathering sources for the report. Next I'll fetch the main abstracts and database records.

I have the sources I need and am writing up the report.

# Ring Dermoid of Cornea (MONDO:0008387): Disease Characteristics Report

**How I read the request and what limits the report.** The disease studied here is MONDO:0008387 (ring dermoid of cornea), OMIM 180550. Its causal gene is **PITX2** (HGNC:9005; paired-like homeodomain 2; 4q25). The condition is extremely rare. The whole primary literature is one founding family report (Mattos et al. 1980, PMID 7387508), one gene-identification report (Xia et al. 2004, PMID 15591271), and two structural-biology papers on the variant protein (PMID 21052876, PMID 22224469). I could not retrieve the full text or abstract of Xia et al. 2004: PubMed, BMJ and ResearchGate blocked access, and the Europe PMC record has no abstract. So pedigree size, LOD scores and per-patient phenotype counts from that paper are **not reported**. Statements about it come from secondary records (OMIM-derived mirrors, KEGG, the University of Arizona Hereditary Ocular Diseases database, and later citing papers), and each is marked as such.

---

## 1. Disease Information

**Overview.** OMIM's definition, reproduced in MedGen, is that ring dermoid of cornea (RDC) "is an autosomal dominant condition characterized by bilateral annular limbal dermoids with corneal and conjunctival extension (summary by Xia et al., 2004)" ([MedGen C1867155](https://www.ncbi.nlm.nih.gov/medgen/C1867155)). KEGG gives the same picture: "an autosomal dominantly inherited syndrome characterised by bilateral annular limbal dermoids with corneal and conjunctival extension. A mutation in PITX2 has been identified in the individuals affected by the RDC" ([KEGG H01149](https://www.kegg.jp/entry/H01149)).

The original description is by Mattos, Contreras and O'Donnell (1980), "Ring dermoid syndrome. A new syndrome of autosomal dominantly inherited, bilateral, annular limbal dermoids with corneal and conjunctival extension," Arch Ophthalmol 98:1059–61, **PMID 7387508**. Their abstract states: *"The unique bilateral, annular configuration of the dermoids is pathognomonic of this syndrome."* (retrieved via Europe PMC).

**Identifiers**

| Resource | ID | Source |
|---|---|---|
| MONDO | MONDO:0008387 (ring dermoid of cornea) | OLS4; MedGen |
| OMIM | 180550 | MedGen; KEGG |
| Orphanet | ORPHA:91481 | MedGen |
| MeSH (supplementary concept) | C535684 | KEGG |
| ICD-11 | 2F36.Y, under 2F36 "Benign neoplasm of eye or ocular adnexa" | KEGG |
| ICD-10 | No specific code found | — |
| SNOMED CT | 723499000 | MedGen |
| UMLS/MedGen | C1867155 | MedGen |
| KEGG Disease | H01149 | KEGG |
| GTR | [C1867155](https://www.ncbi.nlm.nih.gov/gtr/conditions/C1867155) | — |

**Synonyms:** Ring dermoid syndrome; RDC; Dermoid of cornea, ring ([MedGen](https://www.ncbi.nlm.nih.gov/medgen/C1867155); [LOVD disease #01548](https://databases.lovd.nl/my_genome/diseases/01548)).

**Type of evidence.** All of the information comes from published family and case reports and from curated disease-level resources (OMIM, Orphanet, KEGG, MedGen). No EHR or registry data exist.

---

## 2. Etiology

**Causal factors.** The cause is genetic: a heterozygous germline missense variant in PITX2 that segregates in an autosomal dominant pattern. In the Chinese family, OMIM (via mirrors) reports that Xia et al. (2004) found heterozygosity for an **R62H** variant in PITX2 (OMIM allelic variant 601542.0012). The variant was absent in 8 unaffected family members ([PhenoDis mirror of OMIM](https://iegext02.helmholtz-munich.de/phenodis/disease/show/7191)). The Arizona database states: "A G185A substitution in the PITX2 gene (4q25) cosegregated with the ocular disease in the Chinese family" ([Arizona Hereditary Ocular Diseases](https://disorders.eyes.arizona.edu/disorders/cornea-ring-dermoid)). The Xia paper's own conclusion, as quoted by secondary sources, was that "these findings suggest mutations in PITX2 as a potential cause of RDC" (PMID 15591271).

- **Genetic risk factors:** having an affected parent (50% transmission risk; see §9). No susceptibility loci, GWAS signals or modifier genes have been reported.
- **Environmental risk factors:** none reported.
- **Protective factors (genetic or environmental):** none reported.
- **Gene–environment interactions:** none reported (no CTD entries found).

**Genetic heterogeneity and phenocopies.** Not every familial limbal dermoid involves PITX2:
- Zhu et al. (2012, PMID 23166879) studied a mother and son with bilateral limbal dermoids that "did not show the diffuse annular lesions of the Ring dermoid syndrome." They found "No mutation was detected in the gene PITX2 in this pedigree" and concluded "this phenotype in this family is a distinctive entity."
- A separate report mapped familial corneal dermoids to Xq24-qter (PMID 11594343; only the title and metadata were retrieved).

---

## 3. Phenotypes

Sources are Mattos 1980 (PMID 7387508; five patients across three generations), OMIM/MedGen HPO annotations, and the Arizona database. No frequencies have been published. Where I give one, it comes from the description of the Mattos family.

| Phenotype | HPO term | Type | Onset | Frequency / notes | Evidence |
|---|---|---|---|---|---|
| Bilateral annular limbal dermoids extending onto the cornea and conjunctiva | HP:0001140 (Limbal dermoid) | Clinical sign (structural) | Congenital, HP:0003577 (Congenital onset) | Obligate, defining feature (all patients in the founding family) | PMID 7387508; OMIM |
| Abnormal corneal limbus | HP:0025348 (Abnormal corneal limbus morphology) | Sign | Congenital | Obligate | MedGen HPO list |
| Conjunctival dermolipoma / conjunctival extension (~5 mm per Mattos) | HP:0500070 (Conjunctival dermolipoma) | Sign | Congenital | Common | MedGen; PMID 7387508 |
| Conjunctival keratinization plaques and hairs | No good HPO match found | Sign | Congenital | Reported in the founding family | PMID 7387508 |
| Corneal lipid deposition | HP:0001084 (Corneal arcus) is the nearest available term | Sign | Childhood onward | Reported | PMID 7387508 |
| Astigmatism (irregular, from corneal distortion) | HP:0031792 (Irregular astigmatism); HP:0000483 (Astigmatism) | Sign / refractive | Childhood | Reported as "secondary" | PMID 7387508; Arizona |
| Amblyopia | HP:0000646 (Amblyopia) | Sign / functional | Childhood | Secondary; frequency unknown | PMID 7387508; MedGen |
| Strabismus | HP:0000486 (Strabismus) | Sign | Childhood | Secondary | PMID 7387508 |
| Corneal opacity / progressive visual loss in older individuals | HP:0007957 (Corneal opacity); HP:0007663 (Reduced visual acuity) | Sign / symptom | Progressive with age | "Corneal changes, primary or secondary, lead to progressive vision loss in older individuals" | Arizona |
| Glaucoma | HP:0000501 (Glaucoma) | Sign | Variable | "Some patients" | Arizona |
| Congenital cataract | HP:0000519 (Developmental cataract) | Sign | Congenital | "Some patients" | Arizona |
| Inheritance | HP:0000006 (Autosomal dominant inheritance) | — | — | — | OMIM |

**Extraocular features.** Mattos et al. described **no extraocular anomalies**, and the Arizona database says no systemic disease is part of the condition. This is the main feature separating RDC from Goldenhar syndrome and from PITX2-related Axenfeld-Rieger syndrome.

**Severity and progression.** Severity varies, from segmental to full-circumference ("can be segmental or extend for the full limbal circumference," Arizona). The lesions themselves are congenital and structurally stable. The visual consequences (astigmatism, amblyopia, corneal opacification) can progress.

**Quality of life.** No EQ-5D, SF-36 or other QoL data exist. Expected effects are reduced vision from amblyopia or astigmatism and cosmetic disfigurement. This is inferred, not measured.

---

## 4. Genetic / Molecular Information

**Causal gene.** PITX2, HGNC:9005 (paired like homeodomain 2), NCBI Gene 5308, OMIM gene 601542, located at 4q25. It encodes "a homeodomain transcription factor required for normal development of multiple organs, including eye, heart, and pituitary" ([KEGG H01149](https://www.kegg.jp/entry/H01149)).

**Pathogenic variant (the only one described for RDC)**

| Field | Value |
|---|---|
| Legacy name (Xia 2004) | c.185G>A, p.Arg62His (R62H), numbered on the PITX2A isoform |
| Homeodomain numbering | R24H, i.e. position 24 of the 60-residue homeodomain (PMID 21052876; PMID 22224469) |
| MANE Select | NM_000325.6:c.344G>A, p.Arg115His; Ensembl ENST00000355080.10 gives c.185G>A, p.Arg62His. Also called p.R108H and p.R68H in other isoforms ([GeneBe](https://genebe.net/variant/hg38/rs104893862); ClinVar esummary) |
| Genomic | GRCh38 chr4:110621231 C>T |
| dbSNP | rs104893862 |
| ClinVar | VCV000008094: Pathogenic/Likely pathogenic, "criteria provided, multiple submitters, no conflicts" (6 SCVs, last evaluated 2026-02-04). Conditions listed now: Anterior segment dysgenesis 4, Axenfeld-Rieger syndrome type 1, Inborn genetic diseases. The older OMIM-derived submission (RCV000008562 / SCV000028770) asserted it as pathogenic for ring dermoid of cornea, with "no assertion criteria provided" |
| ACMG (GeneBe automated) | Pathogenic (PS3, PS4_Supporting, PM1, PM2, PP1, PP3, PP5) |
| Population frequency | Absent from gnomAD; ALFA AC 0/AN 3614 ([GeneBe](https://genebe.net/variant/hg38/rs104893862)) |
| Origin | Germline, inherited |
| Variant class | Missense, in the DNA-binding homeodomain |

**One allele, more than one phenotype.** The same p.R62H change has been reported in patients with Axenfeld-Rieger syndrome, and ClinVar now lists ARS1 and ASGD4 as its conditions. So R62H is not specific to RDC, and RDC lies on the PITX2 anterior-segment-dysgenesis spectrum. A related example: the de novo PITX2 c.323G>A (p.R108H) variant caused a "corneal plana-like phenotype with peripheral scleralization" (PMID 36727872). The reviews PMID 35791109 and PMID 39097141 place PITX2 among the genes with "the broadest spectrum of ASD conditions."

**Functional consequence.** Doerdelmann et al. (2012, PMID 22224469) solved the solution NMR structures of the wild-type PITX2 homeodomain and the R24H (=R62H) mutant. Both keep the canonical homeodomain fold. The mutation:
- roughly doubles DNA-binding affinity;
- lowers thermal stability by about 5 °C, with only local changes in dynamics;
- reduces transactivation by full-length Pitx2c by about 25%.

The authors say these effects fit a milder clinical deficiency than other PITX2 homeodomain mutations. The abstract describes it as "a R24H mutant that causes autosomal dominantly inherited ring dermoid of the cornea syndrome." The data therefore point to a **partial loss of function or altered function (hypomorph)**, not a null allele. The NMR assignments are in PMID 21052876: "the R24H mutation that induces ring dermoid of the cornea syndrome." A broad homeodomain variant study (PMID 38600112) shows that many disease variants change DNA-binding affinity or specificity. Its abstract does not name PITX2.

**Modifier genes:** none reported. **Epigenetics:** none reported. **Chromosomal abnormalities:** none reported for RDC. Note that 4q25 deletions involving PITX2 cause Axenfeld-Rieger syndrome, not RDC; this is general context and was not sourced for RDC.

---

## 5. Environmental Information

There are no known environmental, lifestyle or infectious contributors. This section does not apply.

---

## 6. Mechanism / Pathophysiology

**Causal chain (much of it inferred, because there are no RDC-specific mechanistic studies):**

1. A heterozygous germline PITX2 c.185G>A (p.Arg62His; homeodomain R24H) variant **changes** a conserved arginine in the DNA-binding homeodomain. *(Demonstrated in humans: PMID 15591271; OMIM.)*
2. The amino-acid change **leads to** a PITX2 protein with higher DNA-binding affinity, lower thermal stability, and about 25% less transactivation. *(Demonstrated in vitro: PMID 22224469.)*
3. Reduced or altered PITX2 transcriptional output **results in** a partial dosage deficit in PITX2-dependent tissues. *(Inferred. Pitx2 development is dosage-sensitive in mice: "Heterozygotes for either allele have eye abnormalities consistent with Rieger syndrome," PMID 10498698.)*
4. In the periocular mesenchyme derived from cranial neural crest, PITX2 deficiency **disturbs** specification of the limbus, corneal stroma and sclera. *(Inferred for RDC. Demonstrated in mice that Pitx2 "is intrinsically required in neural crest for specification of corneal endothelium, corneal stroma and the sclera," PMID 16203745.)*
5. Mis-specification at the corneoscleral limbus **leads to** ectopic differentiation of skin-like (dermal/epidermal) tissue, i.e. a choristoma, in a ring around the limbus. *(Inferred. Supported by zebrafish pitx2 mutants that develop "corneal dermoids," with Wnt pathway and collagen I/V transcript changes, PMID 29506241. Histology in the founding family confirmed dermoid choristoma, PMID 7387508.)*
6. Annular dermoids, with keratinized conjunctiva, hairs and lipid deposits, **result in** corneal distortion, which **leads to** irregular astigmatism and corneal opacification. *(Clinical observation: PMID 7387508.)*
7. **Branch A:** astigmatism and anisometropia in childhood **lead to** amblyopia and strabismus. **Branch B:** a wider anterior-segment-dysgenesis effect of PITX2 **may result in** glaucoma or congenital cataract in some patients. *(Clinical reports; Branch B is inferred from the PITX2/ASD spectrum.)*

**Pathways.** PITX2 lies downstream of Wnt/β-catenin, and its homeodomain is described as a component of TGF-β and Wnt/β-catenin signalling (PMID 21052876; PMID 33844046). KEGG maps the disease to hsa04350 (TGF-beta signaling pathway). Retinoic acid signalling in ocular neural crest acts upstream of Pitx2 (cited secondarily in Gage-lab reviews, [PMC4206698](https://pmc.ncbi.nlm.nih.gov/articles/PMC4206698)).

**GO terms**
- GO:0000981 (DNA-binding transcription factor activity, RNA polymerase II-specific)
- GO:0043565 (sequence-specific DNA binding)
- GO:0006357 (regulation of transcription by RNA polymerase II)
- GO:0001654 (eye development)
- GO:0048593 (camera-type eye morphogenesis)
- GO:0001755 (neural crest cell migration)
- Cellular component: GO:0005634 (nucleus)

**CL terms**
- CL:0011012 (neural crest cell)
- CL:0008019 (mesenchymal cell)
- CL:0002363 (keratocyte)
- CL:0000575 (corneal epithelial cell)
- Cells in the ectopic dermoid tissue: CL:0000312 (keratinocyte), CL:0002559 (hair follicle cell), CL:0002000021 is not a valid ID; use CL:2000021 (sebaceous gland cell), CL:0000136 (adipocyte), CL:0000057 (fibroblast)

**Not involved:** no metabolic, immune or epigenetic mechanisms have been reported. **Omics:** no transcriptomic, proteomic, single-cell or spatial data exist for human RDC. The only omics data are bulk eye transcriptomics in pitx2-deficient zebrafish (PMID 29506241).

---

## 7. Anatomical Structures Affected

- **Primary organ:** UBERON:0000970 (eye), specifically UBERON:0006761 (corneo-scleral junction), which carries the synonym "corneal limbus"; UBERON:0000964 (cornea); UBERON:0001811 (conjunctiva).
- **Secondary involvement:**
  - UBERON:0001801 (anterior segment of eyeball), through glaucoma or cataract in some patients;
  - UBERON:0001772 (corneal epithelium) and UBERON:0001777 (substantia propria of cornea), through lipid deposition and opacity. UBERON:0001777 was suggested by OLS as the stroma term and was not separately verified.
- **Developmental tissue:** UBERON:0004017 (periocular mesenchyme), inferred.
- **Body system:** visual system only; no extraocular involvement (PMID 7387508).
- **Tissue level:** a choristoma of ectopic dermal connective tissue and keratinized epithelium, with adnexal structures (hair follicles) and fat.
- **Subcellular:** GO:0005634 (nucleus), the site of PITX2 transcription-factor action.
- **Lateralization:** characteristically **bilateral and annular** (PMID 7387508). The Arizona database notes dermoids "may be unilateral or bilateral" and segmental or full-circumference.

---

## 8. Temporal Development

- **Onset:** congenital, present at birth (Arizona; PMID 7387508). Orphanet lists onset as neonatal/infancy ([PhenoDis](https://iegext02.helmholtz-munich.de/phenodis/disease/show/7191)).
- **Course:** the lesion is stable and lifelong. Visual consequences develop in childhood (amblyopia) and can progress later ("progressive vision loss in older individuals," Arizona).
- **Stages:** none defined. The general limbal dermoid grading (grade I superficial; grades II–III deeper) is used for surgical planning (PMID 23576860).
- **Remission:** none spontaneous.
- **Critical period:** the amblyopia-sensitive window of early childhood. Mattos et al. recommend early surgery, and PMID 23576860 advises that amblyopia treatment continue after surgery.

---

## 9. Inheritance and Population

- **Prevalence:** fewer than 30 cases described (Orphanet, via [PhenoDis](https://iegext02.helmholtz-munich.de/phenodis/disease/show/7191)). There are no incidence data.
- **Inheritance:** autosomal dominant, HP:0000006 (Autosomal dominant inheritance). "Males and females are affected equally, and can both transmit the disorder with a risk of 50% for each child" (Arizona).
- **Families reported:**
  - a Peruvian family, in which the grandmother, all three of her daughters and one of the two sons of a daughter were affected (OMIM summary via mirrors; PMID 7387508);
  - a large Chinese family with PITX2 R62H (PMID 15591271).
- **Penetrance:** appears complete in these families. Only two families are reported, so data are insufficient.
- **Expressivity:** variable (segmental to full-ring; glaucoma or cataract in only some patients).
- **Homozygosity:** figure captions of Xia et al. 2004, quoted by secondary search results, indicate that one patient (III-12) was **homozygous** for 185G>A. I could not retrieve the phenotype comparison from the primary text.
- **Not reported:** anticipation, germline mosaicism, founder effects, a role for consanguinity, or carrier frequency. The variant is absent from gnomAD.
- **Sex ratio:** approximately 1:1, expected for autosomal dominant inheritance.
- **Geography:** Peru and China. This reflects which families happen to have been reported, not a known distribution.

---

## 10. Diagnostics

- **Clinical diagnosis:** slit-lamp finding of bilateral annular limbal dermoids with corneal and conjunctival extension in a patient with a positive family history. Mattos describes the annular configuration as "pathognomonic" (PMID 7387508).
- **Histopathology:** an excised lesion shows dermoid choristoma, i.e. ectopic skin-like tissue (PMID 7387508).
- **Ophthalmic work-up** (inferred from the Arizona recommendations): refraction and astigmatism assessment, amblyopia screening, intraocular pressure and gonioscopy for glaucoma, and lens examination for cataract. Corneal topography or anterior-segment OCT can help in surgical planning; this is general practice and not RDC-specific literature.
- **Genetic testing:** sequencing of PITX2, either as a single gene or within anterior-segment-dysgenesis panels. GTR lists tests ([GTR C1867155](https://www.ncbi.nlm.nih.gov/gtr/conditions/C1867155)). WES has identified other PITX2 corneal phenotypes (PMID 36727872). About 50% of congenital anterior segment disorders overall receive a genetic diagnosis (PMID 39097141). CMA is reasonable if PITX2 deletion is suspected, but no deletion has been reported for RDC.
- **No laboratory biomarkers, omics or electrophysiology** are relevant.
- **Differential diagnosis:**
  - Sporadic limbal/epibulbar dermoid (usually unilateral and inferotemporal; no family history);
  - Goldenhar syndrome / MONDO:0015397 (craniofacial microsomia), which has extraocular features;
  - non-PITX2 familial limbal dermoid (PMID 23166879) and X-linked corneal dermoids (PMID 11594343);
  - MONDO:0008386 (Axenfeld-Rieger syndrome type 1), which has dental and umbilical anomalies, posterior embryotoxon and iris hypoplasia;
  - MONDO:0011414 (Peters anomaly);
  - PITX2-related corneal plana / scleralization (PMID 36727872).
- **Screening:** no population screening. Relatives of patients can be offered cascade testing for the familial variant.

---

## 11. Outcome / Prognosis

- **Survival:** not affected. This is a non-systemic ocular malformation, and no mortality has been reported.
- **Morbidity:** irregular astigmatism, amblyopia, strabismus (PMID 7387508), progressive corneal opacification and vision loss in older individuals, and glaucoma or cataract in some patients (Arizona).
- **QoL / disability:** no measured data.
- **Prognostic factors:** inferred from general limbal dermoid literature (PMID 23576860), not RDC-specific:
  - extent and depth of the lesion (grade);
  - degree of central corneal involvement;
  - how early and how well amblyopia is treated;
  - presence of glaucoma.
- **No prognostic biomarkers.**

---

## 12. Treatment

There are no disease-specific drug, gene or cell therapies and no clinical trials. Management follows the approach for pediatric limbal dermoids (review PMID 23576860).

- **Conservative care for grade I lesions:**
  - refractive correction, NCIT:C87148 (Glasses);
  - amblyopia therapy by occlusion or patching (no verified NCIT term found);
  - lubrication.
- **Surgery** (Mattos 1980 recommends early surgery; Arizona says "Surgical excision may be necessary in patients with extensive disease"):
  - simple excision or keratectomy, NCIT:C15232 (Excision);
  - lamellar keratoplasty (no NCIT term found);
  - penetrating keratoplasty, NCIT:C222070 (Penetrating Keratoplasty), for deep or central lesions;
  - amniotic membrane transplantation and limbal stem-cell transplantation (no NCIT terms found).

  PMID 23576860 concludes: "Combinations of these approaches seem to yield better and more stable long-term ocular surface cosmesis" and are associated with fewer complications than excision and lamellar keratoplasty alone. The annular, 360° form of RDC is especially hard to manage because excising the whole ring threatens the limbal stem-cell population. This point is inferred and not documented in RDC-specific outcome data.
- **Monitoring:** "Patients need to be monitored for cataracts, amblyopia, and glaucoma" (Arizona). Glaucoma or cataract, if present, is managed in the standard way.
- **Pharmacogenomics, gene therapy, RNA therapy, targeted therapy, immunotherapy:** none.
- **Counseling:** NCIT:C15240 (Genetic Counseling).

---

## 13. Prevention

- **Primary prevention:** not possible beyond reproductive options. Genetic counseling covers the 50% recurrence risk. Prenatal or preimplantation testing is technically possible once the familial PITX2 variant is known; this is general practice, and no RDC-specific reports were found.
- **Secondary prevention:** examine at-risk newborns early (eye exam, then refraction) so amblyopia is caught and treated during the sensitive period.
- **Tertiary prevention:** regular monitoring for amblyopia, glaucoma and cataract (Arizona), and amblyopia treatment continued after surgery (PMID 23576860).
- **Vaccination, behavioral, public-health and environmental measures:** not applicable.

---

## 14. Other Species / Natural Disease

- **PITX2-associated ring dermoid has not been documented in animals.** OMIA was not checked directly.
- **Ocular dermoids do occur naturally in animals:**
  - cross-bred calves, NCBITaxon:9913 (Bos taurus), with a 3-year retrospective study of cause (PMID 26623284; title only retrieved);
  - a foal, NCBITaxon:9796 (Equus caballus), with bilateral intraocular choristoma (PMID 40070042; title only).
  - No link to PITX2 has been reported for either.
- **Orthologs:** Pitx2 in mouse, NCBITaxon:10090 (Mus musculus), and pitx2 in zebrafish, NCBITaxon:7955 (Danio rerio), are used as models (below). The homeodomain is highly conserved; this is general knowledge and was not specifically sourced. Ortholog NCBI Gene IDs were not retrieved.
- **Zoonotic potential:** none.

---

## 15. Model Organisms

| Model | Genetics | Ocular phenotype | Relevance to RDC | Evidence |
|---|---|---|---|---|
| Zebrafish (NCBITaxon:7955), TALEN-induced pitx2 lesions | Homozygous mutants | Abnormal cornea, iris and iridocorneal angle; **corneal dermoids**; craniofacial dysmorphism. Eye transcriptome shows Wnt pathway and collagen I/V changes | The **only model with corneal dermoids**; supports PITX2 deficiency as a cause | PMID 29506241 (model organism) |
| Mouse Pitx2 hypomorph and null (NCBITaxon:10090) | Allelic series | Heterozygotes: "eye abnormalities consistent with Rieger syndrome"; nulls: "optic nerve coloboma and absence of ocular muscles" | Shows dosage sensitivity; no dermoids | PMID 10498698 |
| Mouse Pitx2 null | Knockout | Dysgenesis of extraocular muscle; "thickening of the mesothelial layer of cornea" | Corneal involvement; no dermoids | PMID 10572050 |
| Mouse neural-crest-specific Pitx2 knockout | Conditional | Pitx2 "intrinsically required in neural crest for specification of corneal endothelium, corneal stroma and the sclera" | Shows the cell-autonomous neural-crest/periocular-mesenchyme role, which underlies the limbal choristoma hypothesis | PMID 16203745 |
| In vitro: recombinant PITX2 homeodomain, wild type vs R24H | NMR, DNA binding, transactivation assays | Not applicable | Only variant-specific functional data | PMID 21052876; PMID 22224469 |

**Limitations:**
- No model carries the R62H (R24H) knock-in.
- Mouse models mostly recapitulate Axenfeld-Rieger or severe anterior-segment arrest rather than limbal dermoids.
- Zebrafish dermoids arise on a homozygous loss-of-function background, whereas the human variant is heterozygous and hypomorphic.

**Resources:** MGI lists OMIM:180550 ([MGI](https://www.informatics.jax.org/disease/OMIM:180550)); ZFIN has the pitx2 alleles.

---

## Evidence gaps

- Only two families have ever been described.
- The primary Xia et al. 2004 data could not be accessed for this report.
- No phenotype frequencies, natural-history data or QoL data exist.
- No RDC-specific surgical outcome series exist.
- ClinVar now attaches R62H to ARS1 and ASGD4 rather than to RDC. RDC is best treated as part of the PITX2 anterior-segment-dysgenesis spectrum, with a gene–disease link supported mainly by a single family.

## Key sources

- Mattos J et al. 1980, Arch Ophthalmol. PMID 7387508
- Xia K et al. 2004, J Med Genet 41:e129. PMID 15591271 ([PMC1735645](https://pmc.ncbi.nlm.nih.gov/articles/PMC1735645))
- Doerdelmann T et al. 2012, Biochemistry. PMID 22224469
- Doerdelmann T et al. 2011, Biomol NMR Assign. PMID 21052876
- Zhu J et al. 2012, Int J Ophthalmol. PMID 23166879 ([PMC3484697](https://pmc.ncbi.nlm.nih.gov/articles/PMC3484697))
- Hendee KE et al. 2018, Hum Mol Genet (zebrafish). PMID 29506241
- Gage PJ et al. 1999, Development. PMID 10498698
- Kitamura K et al. 1999, Development. PMID 10572050
- Evans AL & Gage PJ 2005, Hum Mol Genet. PMID 16203745
- Limbal dermoid management review, Clin Ophthalmol 2013. PMID 23576860
- PITX2 R108H corneal plana-like case, Cornea 2023. PMID 36727872
- Anterior segment dysgenesis reviews: PMID 35791109 (2022), PMID 39097141 (2024); Pitx genes review: PMID 33844046 (2021)
- Databases:
  - [KEGG H01149](https://www.kegg.jp/entry/H01149)
  - [MedGen C1867155](https://www.ncbi.nlm.nih.gov/medgen/C1867155)
  - [GTR](https://www.ncbi.nlm.nih.gov/gtr/conditions/C1867155)
  - [PhenoDis/Orphanet mirror](https://iegext02.helmholtz-munich.de/phenodis/disease/show/7191)
  - [Arizona Hereditary Ocular Diseases](https://disorders.eyes.arizona.edu/disorders/cornea-ring-dermoid)
  - [GeneBe rs104893862](https://genebe.net/variant/hg38/rs104893862)
  - ClinVar VCV000008094, via NCBI E-utilities
  - [NORD/MONDO page](https://rarediseases.org/mondo-disease/ring-dermoid-of-cornea/)
  - [MGI](https://www.informatics.jax.org/disease/OMIM:180550)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 21 |
| Resolved | 21 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 1 |
| Quoted claims found in source | 1 |
| Quoted claims **not** found in source | 0 |
| Quoted claims with nothing to check against | 1 |
| References weighed for topical relevance | 21 |
| On topic | 11 |
| Off topic | 0 |

### Quotes that could not be checked

There was no text to compare these against, so they are neither confirmed nor contradicted:

- `PMID:15591271`: "these findings suggest mutations in PITX2 as a potential cause of RDC"
  - Reference resolved but exposes no abstract or full text to search

All extracted references resolved successfully.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 54 |
| Resolved | 3 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 49 |
| Not in the configured ontologies | 2 |
| Terms whose name was checked | 2 |
| Terms named correctly | 2 |
| Terms named as a **different** term | 0 |

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `NCBITaxon:10090` - called "Mus musculus", "Mouse Pitx2 hypomorph and null"
- `NCBITaxon:7955` - called "Danio rerio", "Zebrafish"

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `ORPHA:91481` (1 mention), reported as "Orphanet"
- `OMIM:180550` (4 mentions)

### Terms the ontology service could not be reached for

48 term(s) could not be checked because the ontology service was unreachable (a timeout, 5xx, 408 or 429), not because anything looks wrong with them. Re-run when the service is reachable -- the label cache resumes, so only the unresolved terms are retried:

- `HP:0001140` (1 mention)
- `HP:0025348` (1 mention)
- `HP:0500070` (1 mention)
- `HP:0001084` (1 mention)
- `HP:0031792` (1 mention)
- `HP:0000646` (1 mention)
- `HP:0000486` (1 mention)
- `HP:0007957` (1 mention)
- `HP:0007663` (1 mention)
- `HP:0000501` (1 mention)
- `HP:0000519` (1 mention)
- `HP:0000006` (2 mentions)
- `GO:0000981` (1 mention)
- `GO:0043565` (1 mention)
- `GO:0006357` (1 mention)
- `GO:0001654` (1 mention)
- `GO:0048593` (1 mention)
- `GO:0001755` (1 mention)
- `GO:0005634` (2 mentions)
- `CL:0011012` (1 mention)
- `CL:0008019` (1 mention)
- `CL:0002363` (1 mention)
- `CL:0000575` (1 mention)
- `CL:0000312` (1 mention)
- `CL:0002559` (1 mention)
- `CL:0002000021` (1 mention)
- `CL:2000021` (1 mention)
- `CL:0000136` (1 mention)
- `CL:0000057` (1 mention)
- `UBERON:0000970` (1 mention)
- `UBERON:0006761` (1 mention)
- `UBERON:0000964` (1 mention)
- `UBERON:0001811` (1 mention)
- `UBERON:0001801` (1 mention)
- `UBERON:0001772` (1 mention)
- `UBERON:0001777` (2 mentions)
- `UBERON:0004017` (1 mention)
- `MONDO:0015397` (1 mention)
- `MONDO:0008386` (1 mention)
- `MONDO:0011414` (1 mention)
- `NCIT:C87148` (1 mention)
- `NCIT:C15232` (1 mention)
- `NCIT:C222070` (1 mention)
- `NCIT:C15240` (1 mention)
- `NCBITaxon:9913` (1 mention)
- `NCBITaxon:9796` (1 mention)
- `NCBITaxon:10090` (2 mentions)
- `NCBITaxon:7955` (2 mentions)

### Terms whose obsolescence could not be checked

1 term(s) resolved, so they exist, but the ontology service was unreachable for the deprecation check -- treat their obsolescence as unknown rather than clean, and re-run to confirm:

- `HP:0003577` (1 mention)

3 of 54 terms resolved to a current term; the rest could not be looked up either way.