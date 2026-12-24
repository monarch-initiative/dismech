---
provider: claude_code
model: claude-haiku-5-5, claude-opus-4-8
cached: false
start_time: '2026-12-23T19:50:43.810533'
end_time: '2026-12-23T19:58:07.625880'
duration_seconds: 443.82
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: LACC1-Related Juvenile Arthritis
  mondo_id: MONDO:0032920
  category: Mendelian
  causal_genes: LACC1
  omim_id: OMIM:618795
  synonyms: LACC1-associated juvenile arthritis; LACC1 deficiency; JUVAR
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
  num_turns: 24
  total_cost_usd: 1.7568651149999999
  session_id: 07e24352-4f9b-46ee-9bb8-6b630a5cb59e
  stop_reason: end_turn
  permission_denials: 3
  denied_tools:
  - Bash
  - Read
  tool_calls: 67
  retrieval_calls: 64
  assistant_text_blocks: 11
citation_count: 0
reference_validation:
  total_references: 24
  verified: 22
  not_found: 2
  unverifiable: 0
  confabulation_rate: 0.083
  quotes_checked: 3
  quotes_valid: 2
  quotes_unsupported: 1
  unsupported_quote_references:
  - PMID:33718577
  relevance_assessed: 22
  on_topic: 12
  unresolved_references:
  - DOI:10.1002/art.38877
  - DOI:10.1016/j.cell.2019.12.017
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 26
  verified: 23
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 23
  labels_matching: 23
  not_configured: 2
  not_configured_terms:
  - OMIM:618795
  - GARD:0016382
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** LACC1-Related Juvenile Arthritis
- **MONDO ID:** MONDO:0032920 (if available)
- **Causal gene(s):** LACC1
- **OMIM:** OMIM:618795
- **Synonyms:** LACC1-associated juvenile arthritis; LACC1 deficiency; JUVAR
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **LACC1-Related Juvenile Arthritis** covering all of the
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

I'll research this disease now. Let me start by loading the search tools and running initial queries.

Let me retrieve key primary sources and find more details.

Let me retrieve full text of the key papers to extract PMIDs and specific quotes.

One agent succeeded via PMC; others hit CAPTCHA. Let me check the proxy README for the PMC fix.

Let me retrieve abstracts and PMIDs via NCBI E-utilities and Europe PMC, which avoid the web CAPTCHA.

Let me use Europe PMC (not CAPTCHA-gated) to get PMIDs and abstracts.

Let me get exact PMIDs/DOIs for the foundational papers via precise Europe PMC queries.

I have strong primary-source coverage. Now let me confirm ontology terms (MONDO, HGNC, HPO, GO, CL, UBERON) via the EBI Ontology Lookup Service and get the HGNC ID.

Let me retrieve the HGNC/gene IDs and mouse model information to complete the report.

Let me get a couple more specifics — the mouse Lacc1 knockout immunity study and the founder variant population frequency.

I now have strong primary-source coverage. Here is the report.

---

# Disease Characteristics Report: LACC1-Related Juvenile Arthritis

**Interpretation note:** This report covers the Mendelian disorder `MONDO:0032920 (juvenile arthritis due to defect in LACC1)`, equivalently OMIM:618795 (JUVAR), caused by biallelic variants in the **LACC1** gene (`HGNC:26789 (LACC1)`; aliases FAMIN, C13orf31). This is distinct from common polygenic/sporadic juvenile idiopathic arthritis (JIA), and distinct from the *LACC1* common-variant associations with Crohn disease and leprosy. The MONDO identifier, gene, and OMIM number in the template are mutually consistent and were used as the anchor. Where a template sub-item has no disease-specific published data, that is stated rather than filled from general knowledge.

A caution on sourcing: NCBI PMC and several publisher/REST endpoints (genenames.org, Ensembl REST, rupress.org) were intermittently CAPTCHA-gated or proxy-refused in this session. Bibliographic metadata, abstracts, and ontology IDs below were retrieved from Europe PMC (EBI), the EBI Ontology Lookup Service (OLS4), MedGen/LOVD/GeneCards search snippets, and the open PMC copy of the 2021 review. Full-text figure-level detail of the mechanistic papers (Cader 2016/2020, Omarjee 2021) could not be opened directly; those claims rest on the retrieved abstracts/metadata and are flagged accordingly.

---

## 1. Disease Information

**Overview.** LACC1-related juvenile arthritis is a rare autosomal-recessive, early-childhood-onset inflammatory arthropathy caused by biallelic loss-of-function or hypomorphic variants in *LACC1*. It was first delineated as a monogenic form of systemic JIA by Wakil et al. (2015), who studied 13 patients with systemic JIA from 5 consanguineous Saudi families and, using linkage analysis, homozygosity mapping and whole-exome sequencing, identified a homoallelic missense mutation in *LACC1* that segregated with disease in all five families (PMID 25220867, *Arthritis Rheumatol* 2015;67(1):288–295, DOI 10.1002/art.38877). The clinical spectrum includes systemic JIA-like disease (quotidian fever, rash, hepatosplenomegaly, lymphadenopathy), rheumatoid-factor–negative polyarticular JIA, and extended oligoarticular disease, with high intra- and inter-familial variability. Al-Mayouf et al. (2021) reviewed 43 patients and proposed, on the basis of autosomal-recessive inheritance and strong genetic evidence, that "LACC1-associated juvenile arthritis" be regarded as a distinct disorder (PMID 33718577, *Int J Pediatr Adolesc Med* 2021;8(1):44–47, DOI 10.1016/j.ijpam.2020.11.005).

**Key identifiers (retrieved).**
- MONDO: `MONDO:0032920 (juvenile arthritis due to defect in LACC1)` (OLS4, with related synonym "JUVAR", type abbreviation)
- OMIM: 618795 (equivalentTo MONDO; confirmed in OLS4 xrefs)
- GARD: GARD:0016382 (OLS4 xref)
- Gene: `HGNC:26789 (LACC1)`, approved name "laccase domain containing 1" (OLS4 HGNC lookup)
- MedGen: CN263340 ("Juvenile arthritis due to defect in LACC1"; gene at 13q14.11) (MedGen search snippet)
- LOVD disease #06224 (JUVAR), inheritance listed as autosomal recessive, one gene (LACC1) (databases.lovd.nl snippet)
- Orphanet: **no Orphanet code was listed** in the MONDO record (OLS4). ICD-10/ICD-11 and MeSH-specific codes for this monogenic entity were **not retrieved**; clinically the phenotype is coded under juvenile idiopathic arthritis categories (e.g., KEGG DISEASE H01672 maps JIA generally).

**Synonyms / alternative names:** LACC1-associated juvenile arthritis; LACC1 deficiency; JUVAR; juvenile arthritis due to defect in LACC1; (gene aliases driving older literature: FAMIN, C13orf31).

**Source type:** Information is a mix of individual patient data aggregated into small case series/cohorts (e.g., the 43-patient review, PMID 33718577; the 3-sibling Moroccan family, PMID 30872671) and disease-level/ontology resources (MONDO, MedGen, LOVD, GeneCards). There is no large EHR-derived or registry-level dataset for this specific monogenic entity.

---

## 2. Etiology

**Primary cause — genetic.** The disease is monogenic and Mendelian: biallelic (homozygous or compound-heterozygous) pathogenic variants in *LACC1* (`HGNC:26789`). Causality is supported by segregation in multiple consanguineous families and complete penetrance in the founding cohort (Wakil 2015, PMID 25220867), and by functional loss-of-expression demonstrated in patient macrophages (Omarjee 2021, PMID 33606008). There is no demonstrated infectious or toxic primary cause.

**Genetic risk factors.**
- *Causal variants:* see §4. The dominant founder allele is c.850T>C (p.Cys284Arg / p.C284R), present in 22/43 patients in the review cohort (PMID 33718577).
- *Susceptibility/modifier loci:* Distinct from the Mendelian disease, the common *LACC1* variant rs3764147 (p.Ile254Val) is a susceptibility/risk allele for Crohn disease and leprosy and is functionally hypomorphic (Cader 2016, PMID 27478939; Li Y et al. 2025 showed Crohn-associated promoter variants modulate *LACC1* transcription and T-cell metabolism, PMID 40089498, *Nat Commun* DOI 10.1038/s41467-025-57744-3). No formal modifier-gene mapping for the Mendelian arthritis was retrieved.

**Environmental risk factors.** The overwhelming demographic risk factor is **consanguinity**, reported in ~93% (40/43) of the review cohort (PMID 33718577) — a structural (not causal) risk that raises homozygosity for rare recessive alleles. No toxin, occupational, dietary, or infectious trigger has been established as a risk factor specific to this monogenic disease (not reported in retrieved literature).

**Protective factors.** No genetic or environmental protective factors specific to LACC1-related arthritis were identified in the retrieved literature. (For the common-variant Crohn/leprosy biology, the Ile254 allele is the ancestral/lower-risk state relative to Val254 — Cader 2016, PMID 27478939 — but this does not translate to a protective factor for the Mendelian disorder.) **Data not available.**

**Gene–environment interactions.** Not formally characterized for this disorder. Mechanistically, because FAMIN/LACC1 governs macrophage responses to microbial/innate stimuli (Cader 2016, PMID 27478939), gene–environment (infection) interplay is biologically plausible but **not demonstrated** for arthritis onset in these patients.

---

## 3. Phenotypes

Phenotype frequencies below are from the 43-patient review (Al-Mayouf 2021, PMID 33718577) unless noted; the web-fetch agent reported some table tallies as approximate, so counts are given as published with that caveat. Severity/progression descriptors are from the same source and from Wakil 2015 (PMID 25220867) and Rabionet 2019 (PMID 30872671).

| Phenotype | Type | Frequency (cohort) | Suggested HPO term |
|---|---|---|---|
| Arthritis (chronic, symmetric, erosive) | Clinical sign | 43/43 large-joint; 31/43 small-joint; 37/43 (86%) progressive erosive | `HP:0001369 (Arthritis)`; `HP:0040311 (Symmetric polyarthritis)`; `HP:0005681 (Juvenile idiopathic arthritis)` |
| Recurrent/quotidian fever | Symptom | 22/43 | `HP:0001954 (Recurrent fever)` |
| Skin rash (erythematous) | Physical manifestation | 16/43 | `HP:0000988 (Skin rash)` |
| Splenomegaly / hepatomegaly (hepatosplenomegaly) | Clinical sign | 8/43 hepatosplenomegaly | `HP:0001744 (Splenomegaly)`; `HP:0002240 (Hepatomegaly)` |
| Lymphadenopathy | Clinical sign | 7/43 | `HP:0002716 (Lymphadenopathy)` |
| Persistent limb lymphedema | Physical manifestation | 10/43 (23.3%) | `HP:0001004 (Lymphedema)` |
| Elevated inflammatory markers / leukocytosis | Lab abnormality | leukocytosis 23/43; "marked increase in inflammatory markers" (MedGen) | `HP:0011227 (Elevated circulating C-reactive protein concentration)` |
| Pericarditis (serositis) | Clinical sign | 3/43 | (no term looked up) |

Additional features reported in individual families in the review: recurrent perioral/periorbital angioedema (with normal C1-esterase workup), bilateral hip dysplasia with single kidney and refractory hypertension, and plastic bronchitis (PMID 33718577). RF-positivity was rare (2/43 RF-positive polyarticular). Rabionet's siblings had RF-negative polyarticular, erosive, early-onset disease (PMID 30872671).

**Phenotype characteristics.**
- *Age of onset:* early childhood; mean age at onset 3.2 years (SD 1.8); onset at or before age 2 in 37/43 (86%) (PMID 33718577). Classified as pediatric/childhood onset.
- *Severity:* moderate-to-severe, typically erosive and treatment-refractory.
- *Progression:* chronic/progressive in 40/43 (93%); erosive in 86%. Systemic features can be episodic (quotidian fever) early, with chronic arthritis dominating.
- *Variability:* high clinical variability even within the same family; "no clear phenotype–genotype correlation" (PMID 33718577).

**Quality-of-life impact.** No formal QoL instrument data (EQ-5D, SF-36, CHAQ/PROMIS) specific to this disorder were retrieved. **Data not available**; functional impact is inferred from the high rate of progressive erosive polyarthritis and poor treatment response.

---

## 4. Genetic / Molecular Information

**Causal gene.** *LACC1* — `HGNC:26789 (LACC1)`, "laccase domain containing 1"; aliases FAMIN, C13orf31, FLJ38725, "fatty acid metabolism–immunity nexus" (OLS4 HGNC record). Chromosomal location 13q14.11 (MedGen CN263340 snippet). The **Ensembl ENSG ID and NCBI Gene ID could not be retrieved** (REST endpoints proxy-refused); the *LACC1* gene OMIM number was **not separately retrieved** (disease OMIM is 618795).

**Pathogenic variants (reported in the Mendelian disease).** From Wakil 2015 (PMID 25220867), Rabionet 2019 (PMID 30872671), the 43-patient review table (PMID 33718577), and Alblooshi 2025 (PMID 40713900):

| Variant (cDNA) | Protein | Type | Note |
|---|---|---|---|
| c.850T>C | p.Cys284Arg (p.C284R) | Missense | **Founder** allele; 22/43 in review; original Saudi families (Wakil 2015); shown as complete loss of function in vitro (Cader 2016) |
| c.760A>G | p.Ile254Val (p.I254V) | Missense | Hypomorphic; also the common Crohn/leprosy risk variant (Cader 2016) |
| c.1240C>T | p.Ala414Thr | Missense | review family 13 |
| c.832G>C | p.Ala278Pro | Missense | review family 17 |
| c.827delC | p.Thr276Lysfs*2 | Frameshift | review families 10/11 |
| c.128delG / c.128_129delGT | p.Cys43Tyrfs*6 | Frameshift | Moroccan siblings (Rabionet 2019); biallelic LOF |
| c.988del | p.Ile330del | In-frame del (inferred) | review family 14 |
| c.3G>A | p.0 | Start-loss (inferred) | review family 12 |
| c.658G>A | p.Asp220Asn | Missense | novel; large consanguineous family, reduced LACC1 expression in macrophages (Alblooshi 2025, *Hum Genomics* 19:85, DOI 10.1186/s40246-025-00800-2) |

- *Classification (ACMG/AMP):* Treated as pathogenic/likely pathogenic on segregation + functional data in the primary papers; I did not retrieve ClinVar/VarSome per-variant assertions, so exact ClinVar classifications are **not confirmed here**.
- *Allele frequency:* The founder c.850T>C is rare and enriched in consanguineous Middle Eastern populations; specific gnomAD frequencies were **not retrieved** (gnomAD/dbSNP not directly queried). Rabionet's frameshift was supported by genotyping 352 healthy Moroccan controls (search snippet), consistent with a rare recessive allele.
- *Somatic vs germline:* **Germline** only; no somatic/COSMIC role.
- *Functional consequence:* Loss of function / hypomorphic. p.C284R = complete LOF; p.I254V = hypomorphic (Cader 2016, PMID 27478939). Omarjee 2021 described patient variants as "loss-of-expression" mutations (PMID 33606008).

**Modifier genes.** None established for the Mendelian disorder. **Data not available.**

**Epigenetic information.** No disease-specific methylation/histone data retrieved. (The 2025 review notes a miR-211-5p/KDM2B/*LACC1* regulatory axis in LACC1 biology generally — Li F et al. 2025, PMID 41376621, DOI 10.3389/fimmu.2025.1698702 — but not in this arthritis.) **Data not available for the disease.**

**Chromosomal abnormalities.** None; this is a single-gene point-mutation/indel disorder. No aneuploidy/translocation involvement.

---

## 5. Environmental Information

- **Environmental factors:** None established as causal or contributory (no toxin/radiation/pollution link reported). **Not applicable/not reported.**
- **Lifestyle factors:** None reported.
- **Infectious agents:** No infectious trigger is required or established for the Mendelian arthritis. Biologically, LACC1/FAMIN sits at the host–microbe interface (it "determined resilience to endotoxin shock" and regulates antibacterial macrophage function — Cader 2016, PMID 27478939; GeneCards), and *LACC1* common variants affect leprosy (*Mycobacterium leprae*) susceptibility, but no pathogen is implicated as a cause of the juvenile-arthritis phenotype. The principal non-genetic determinant is **consanguinity** (demographic, see §2).

---

## 6. Mechanism / Pathophysiology

**Ordered causal chain (initiating lesion → clinical manifestation).** Steps marked *(inferred)* are mechanistically plausible from the cited work but not demonstrated end-to-end in patients.

1. Biallelic loss-of-function / hypomorphic *LACC1* variant (e.g., p.C284R, p.Cys43Tyrfs*6) **leads to** loss or reduced expression of functional FAMIN protein in myeloid cells (Wakil 2015 PMID 25220867; Rabionet 2019 PMID 30872671; Omarjee 2021 PMID 33606008; Alblooshi 2025 PMID 40713900).
2. Loss of FAMIN enzymatic activity **results in** failure of the FAMIN-enabled purine nucleotide cycle — FAMIN normally carries adenosine deaminase, purine-nucleoside phosphorylase and S-methyl-5′-thioadenosine phosphorylase activities and runs a purine nucleotide cycle between adenosine, IMP and adenylosuccinate (consuming aspartate, releasing fumarate) in macrophages (Cader 2020, *Cell* PMID 31978345, DOI 10.1016/j.cell.2019.12.017).
3. In parallel, loss of FAMIN **disrupts** its complex with fatty acid synthase (FASN) on peroxisomes and the resulting flux through de novo lipogenesis, fatty-acid oxidation and glycolysis (Cader 2016, *Nat Immunol* PMID 27478939).
4. These metabolic defects **lead to** impaired macrophage bioenergetics — in patient macrophages, reduced autophagy flux, defective lipid-droplet accumulation and reduced mitochondrial respiration; LACC1 interacts with the autophagy regulators RACK1 and AMPK (Omarjee 2021 PMID 33606008). Notably, Omarjee reported LACC1 deficiency **did not** alter inflammasome activation, type-I-interferon, or NF-κB regulation — contrasting with the earlier inflammasome/ROS emphasis of Cader 2016.
5. Dysregulated macrophage immunometabolism **results in** aberrant/chronic innate inflammatory signaling *(inferred)* — the 2025 review frames the control point as an M-CSF/AKT/mTOR/LACC1 axis regulating autophagy, with downstream LACC1/AMPK/NLRP3, LACC1/NF-κB, LACC1/MAPK and LACC1/ROS/NOD2 nodes (Li F et al. 2025, PMID 41376621).
6. Chronic innate inflammation **leads to** synovial inflammation and systemic inflammatory features (fever, rash, hepatosplenomegaly, elevated acute-phase reactants) *(inferred at tissue level)*.
7. Persistent synovitis **results in** progressive, erosive joint damage (86% erosive) and, in a subset, persistent limb lymphedema (Al-Mayouf 2021, PMID 33718577).

**Upstream vs downstream.** Upstream = *LACC1* genotype → FAMIN enzyme/metabolic loss (purine cycle, lipid/FASN, autophagy). Downstream = macrophage immunometabolic dysfunction → cytokine-driven synovitis → erosive arthritis.

**Cell types / processes (ontology suggestions).**
- Cells: macrophages/monocytes — `CL:0000235 (macrophage)`.
- Processes: `GO:0006163 (purine nucleotide metabolic process)`, `GO:0004731 (purine-nucleoside phosphorylase activity)`, `GO:0016491 (oxidoreductase activity)` (laccase domain), `GO:0019395 (fatty acid oxidation)`, `GO:0006914 (autophagy)`, `GO:0006954 (inflammatory response)`.
- Compartments: `GO:0005777 (peroxisome)` (FASN complex), `GO:0005739 (mitochondrion)` (respiration).

**Molecular profiling.** Transcriptomic/RNA-seq work in the LPS lung-injury conditional-KO model implicated LPAR3 and PI3K/AKT/mTOR (He et al. 2026, PMID 42681690). No disease-specific proteomic/metabolomic/lipidomic patient signatures were retrieved, though the purine-cycle (fumarate/aspartate) and lipid phenotypes above are mechanistically metabolomic/lipidomic in nature (Cader 2016/2020). Single-cell/spatial data specific to this disorder: **not retrieved**.

---

## 7. Anatomical Structures Affected

- **Organ/system level:** Musculoskeletal system — joints (primary); reticuloendothelial/immune system (spleen, liver, lymph nodes) in systemic disease; serosa (pericardium) in a minority; lymphatic system (persistent limb lymphedema in ~23%). (Al-Mayouf 2021, PMID 33718577; MedGen CN263340.)
- **Tissue/cell level:** Synovium (inflamed synovial membrane) and articular cartilage/bone (erosive damage). The effector cell population is the **macrophage/monocyte** lineage — `CL:0000235 (macrophage)` (Cader 2016 PMID 27478939; Omarjee 2021 PMID 33606008).
- **Subcellular level:** `GO:0005777 (peroxisome)` (FAMIN–FASN complex), `GO:0005739 (mitochondrion)` (respiration defect); autophagosomal/autophagy machinery (`GO:0006914 (autophagy)`).
- **Localization (UBERON):** `UBERON:0002217 (synovial joint)`; `UBERON:0002018 (synovial membrane of synovial joint)`. Joint involvement is **symmetric/bilateral and polyarticular** (large joints in all, small joints in most) — `HP:0040311 (Symmetric polyarthritis)`.

---

## 8. Temporal Development

- **Onset:** Pediatric/early childhood; mean 3.2 years, ≤2 years in 86% (PMID 33718577). Onset pattern ranges from acute systemic (fever/rash) to insidious polyarticular.
- **Progression:** Chronic in 93%; progressive erosive arthritis in 86%. No formal staging system exists for this monogenic entity; course is best described as **chronic-progressive**, often with sequential joint accrual.
- **Course pattern:** Early systemic features may be episodic; articular disease is typically persistent/progressive and treatment-refractory.
- **Duration:** Chronic, lifelong (no self-limited course documented).
- **Remission:** Complete response was uncommon (4/43, 9.3%) and treatment-induced; spontaneous remission not reported (PMID 33718577).
- **Critical window:** No validated intervention window defined; the authors suggest early genetic diagnosis in early-onset familial arthritis to guide counseling and anticipate poor treatment response (PMID 33718577). Macrophage-activation syndrome was notably absent in the review cohort.

---

## 9. Inheritance and Population

- **Inheritance:** Autosomal recessive (LOVD #06224; Wakil 2015 PMID 25220867; Al-Mayouf 2021 PMID 33718577 — "autosomal recessive disorder").
- **Penetrance:** Reported complete in the original five families with the founder allele (Wakil 2015, PMID 25220867).
- **Expressivity:** Variable — high clinical variability including within families; "no clear phenotype–genotype correlation" (PMID 33718577).
- **Anticipation:** Not applicable (not a repeat-expansion disorder).
- **Germline mosaicism:** Not reported.
- **Founder effect:** Yes — c.850T>C (p.C284R) behaves as a founder allele, carried by 22/43 patients, concentrated in Saudi/Middle Eastern families (PMID 25220867; PMID 33718577).
- **Consanguinity:** Major contributor — ~93% of cases from consanguineous unions (PMID 33718577).
- **Carrier frequency:** Not retrieved (gnomAD not queried directly). **Data not available.**

**Epidemiology / demographics.**
- *Prevalence/incidence:* No population prevalence or incidence figures exist; "worldwide frequency is unknown" (PMID 33718577). The disorder is ultra-rare (fewer than ~55 published patients to date across sources).
- *Affected populations / geography:* Reported ethnicities in the 43-patient cohort: 22 Saudi, 11 Turkish, 3 Moroccan, 3 Indian, 2 Jordanian, 2 Lebanese (PMID 33718577); additional reports from a Moroccan family (PMID 30872671) and an Emirati/consanguineous family (PMID 40713900). Clustering reflects populations with high consanguinity rates.
- *Sex ratio:* Female predominance in the review cohort — 29 female : 14 male (~2:1) (PMID 33718577).
- *Age distribution:* Affected individuals present in early childhood (see §8).

---

## 10. Diagnostics

- **Laboratory / inflammatory markers:** Elevated acute-phase reactants (CRP, ESR), leukocytosis (23/43), markedly raised inflammatory markers (MedGen CN263340; PMID 33718577). `HP:0011227 (Elevated circulating C-reactive protein concentration)`. RF usually negative; ANA variable (not systematically retrieved).
- **Biomarkers:** No validated specific biomarker; diagnosis is molecular. Mechanistically, reduced LACC1 protein expression in patient-derived macrophages has been used as a functional readout (Alblooshi 2025, PMID 40713900; Omarjee 2021 "loss-of-expression", PMID 33606008).
- **Imaging:** Radiographic erosive arthritis in the large majority (86% erosive) — plain radiography/MRI document joint erosion and synovitis; specific imaging protocols not detailed in retrieved sources.
- **Genetic testing (the diagnostic mainstay):** The disease was defined by **whole-exome sequencing** plus homozygosity mapping in consanguineous families (Wakil 2015 PMID 25220867; Al-Mayouf 2021 PMID 33718577). WES/WGS, targeted gene panels including *LACC1*, or single-gene sequencing (with Sanger confirmation and segregation) are appropriate; chromosomal microarray/karyotype/FISH are not relevant (point mutations/small indels). Confirmation of biallelic status and parental carrier testing is standard. In-silico modeling and macrophage expression assays supplement variant interpretation (Alblooshi 2025, PMID 40713900).
- **Clinical criteria / differential diagnosis:** Patients meet ILAR JIA category criteria (systemic, RF-negative polyarticular, etc.) but the monogenic cause is distinguished by early onset (≤2 yr), consanguinity/family history, treatment refractoriness, and recessive inheritance. Differential: polygenic/sporadic systemic and polyarticular JIA, other monogenic autoinflammatory arthritides (e.g., NOD2/Blau syndrome, which was the most recurrent finding in an independent JIA multiplex-pedigree WGS study — Avery et al., *G3* PMID 42466628), and chronic infection. MedGen notes some patients have systemic features (fever, rash, lymphadenopathy, hepato-/splenomegaly).
- **Screening:** No newborn/population screening; **cascade/carrier testing** of relatives in affected consanguineous families is the practical approach. Al-Mayouf recommends genetic testing for early-onset chronic arthritis with positive family history (PMID 33718577).

---

## 11. Outcome / Prognosis

- **Survival/mortality:** No disease-specific mortality or survival statistics were retrieved; the disorder is not characteristically fatal but causes substantial morbidity. **Mortality data not available.** Macrophage activation syndrome was absent in the 43-patient cohort (PMID 33718577).
- **Morbidity/function:** High — progressive erosive arthritis in 86%, persistent limb lymphedema in 23%, often with disability from joint destruction. Formal disability/QoL scores not retrieved.
- **Disease course / complications:** Chronic progressive arthritis; complications reported in individual patients include angioedema, hip dysplasia, single kidney with refractory hypertension, and plastic bronchitis (PMID 33718577).
- **Treatment response as prognostic marker:** Generally poor. In the review cohort: poor response 26/43 (60.5%), partial 13/43 (30.2%), complete only 4/43 (9.3%); the four complete responders did well on corticosteroid + methotrexate + anti-TNF or anti-IL-6 (PMID 33718577).
- **Prognostic factors / biomarkers:** No validated molecular prognostic biomarker. Early onset, erosive disease, and refractoriness mark worse outcome; "no clear phenotype–genotype correlation" limits genotype-based prognostication (PMID 33718577).

---

## 12. Treatment

*(No disease-specific regulatory-approved therapy exists; management is empirical, extrapolated from JIA.)*

- **Pharmacotherapy:** Conventional synthetic DMARD **methotrexate** (all 43 patients) plus **systemic corticosteroids** (PMID 33718577). Suggested NCIT concepts: methotrexate, adrenal corticosteroid (NCIT IDs not looked up).
- **Biologics (used sequentially in 93%):** anti-TNF agents, anti-IL-1, anti-IL-6 (e.g., tocilizumab), rituximab (anti-CD20), and abatacept (CTLA4-Ig); some patients required >3 sequential biologics (PMID 33718577). Best complete responses were with anti-TNF or anti-IL-6 added to MTX + steroid.
- **Advanced/targeted/RNA/cell/gene therapies:** None established or in trials specific to this disorder. **Data not available.** (Mechanistic rationale for targeting macrophage metabolism/IL-1/IL-6 pathways exists but is not clinically validated here.)
- **Surgical/interventional, supportive, rehabilitative:** Not specifically reported; standard JIA supportive care (physiotherapy, management of erosive joints, lymphedema care) is implied by the phenotype but not detailed in retrieved sources.
- **Experimental trials:** No NCT identifiers specific to LACC1-related arthritis were retrieved.
- **Treatment outcomes / adverse events:** Response rates above; drug-specific adverse-event data not separately retrieved.
- **Strategy / precision medicine:** Aggressive step-up MTX → sequential biologics; genotype does not yet guide drug choice (PMID 33718577). Pharmacogenomics specific to this disease: **not available**.

---

## 13. Prevention

- **Primary prevention:** No way to prevent the monogenic disease itself; the actionable lever is **genetic counseling in consanguineous families** and informed reproductive planning. Public-health reduction of consanguinity-related recessive disease burden is the population-level analog.
- **Genetic screening / counseling:** Carrier testing and **cascade screening** of relatives of affected probands; prenatal/preimplantation genetic testing is feasible once the familial biallelic variant is known (general principle; disease-specific guidelines not retrieved). Al-Mayouf et al. recommend early genetic testing in early-onset chronic arthritis with positive family history to aid diagnosis, counseling, and outcome prediction (PMID 33718577).
- **Secondary prevention:** Early molecular diagnosis to start DMARD/biologic therapy promptly and limit erosive damage (inferred clinical rationale).
- **Tertiary prevention:** Standard JIA complication management (prevent joint destruction, treat lymphedema/serositis).
- **Immunization / vaccines / prophylaxis / behavioral / environmental interventions:** Not applicable or not reported for this genetic disease.

---

## 14. Other Species / Natural Disease

- **Taxonomy / ortholog:** *LACC1* is conserved; a murine ortholog *Lacc1* exists and is used experimentally (see §15). Human species and NCBI Taxon/NCBI Gene CURIEs were **not looked up** this session, so no NCBITaxon/Entrez IDs are asserted here. Cader 2020 noted FAMIN has **prokaryotic orthologs** (e.g., the bacterial protein YlmD), which share adenosine deaminase/PNP/MTA-phosphorylase activities (PMID 31978345).
- **Natural disease in companion animals/wildlife:** No naturally occurring *LACC1* arthropathy in other species was retrieved (OMIA not queried successfully). **Data not available.**
- **Comparative biology / evolutionary conservation:** The enzyme's purine-metabolic function is deeply conserved from bacteria to humans (Cader 2020, PMID 31978345), supporting cross-species mechanistic study.
- **Transmission / zoonosis:** Not applicable (non-infectious genetic disease).

---

## 15. Model Organisms

- **Mouse (*Mus musculus*, *Lacc1*):** The best-retrieved recent model is a **macrophage-specific conditional *Lacc1* knockout** showing that *Lacc1* loss **exacerbated LPS-induced acute lung injury** and inflammatory response via an LPAR3/PI3K/AKT/mTOR axis (He Y et al. 2026, *Biomarker Research* 14:107, PMID 42681690, DOI 10.1186/s40364-026-00967-3; THP-1 knockdown recapitulated the pro-inflammatory phenotype). This supports a protective/anti-inflammatory role for LACC1 in macrophages, consistent with the human loss-of-function disease.
  - *Note:* A germline *Lacc1*-knockout arthritis study (reported in the broader literature to modulate TNF/IL-17 in mouse arthritis models) did **not surface** in Europe PMC ranking this session, so I cannot cite it with a verified PMID. **Flagged as a gap.**
- **Cellular / in vitro models:** Human monocyte-derived macrophages and THP-1 cells are the principal systems — used to show the FAMIN–FASN peroxisomal metabolic complex and inflammasome/ROS effects (Cader 2016, PMID 27478939), the purine nucleotide cycle (Cader 2020, PMID 31978345), autophagy/RACK1/AMPK and mitochondrial-respiration defects in patient macrophages (Omarjee 2021, PMID 33606008), and reduced LACC1 expression in patient macrophages (Alblooshi 2025, PMID 40713900). The bacterial ortholog **YlmD** served as a crystallographic/enzymatic surrogate (Cader 2020, PMID 31978345).
- **Phenotype recapitulation / limitations:** Mouse and cellular models reproduce the **macrophage immunometabolic and inflammatory** phenotype well, but a faithful spontaneous erosive-polyarthritis model mirroring the human disease was not documented in retrieved sources; most data are infection/LPS or metabolic readouts rather than the articular phenotype. **Partial recapitulation.**
- **Resources (MGI/IMPC/etc.):** Specific MGI/IMSR allele identifiers were **not retrieved** this session.

---

## Key References (verified this session)

1. Wakil SM, et al. "Association of a mutation in LACC1 with a monogenic form of systemic juvenile idiopathic arthritis." *Arthritis Rheumatol.* 2015;67(1):288–295. **PMID 25220867**; DOI 10.1002/art.38877.
2. Cader MZ, et al. "C13orf31 (FAMIN) is a central regulator of immunometabolic function." *Nat Immunol.* 2016;17:1046–1056. **PMID 27478939**; DOI 10.1038/ni.3532.
3. Cader MZ, et al. "FAMIN Is a Multifunctional Purine Enzyme Enabling the Purine Nucleotide Cycle." *Cell.* 2020;180(2):278–295.e23. **PMID 31978345**; DOI 10.1016/j.cell.2019.12.017.
4. Rabionet R, et al. "Biallelic loss-of-function LACC1/FAMIN mutations presenting as RF-negative polyarticular JIA." *Sci Rep.* 2019;9:4579. **PMID 30872671**; DOI 10.1038/s41598-019-40874-2.
5. Omarjee O, et al. "LACC1 deficiency links juvenile arthritis with autophagy and metabolism in macrophages." *J Exp Med.* 2021;218(3):e20201006. **PMID 33606008**; DOI 10.1084/jem.20201006.
6. Al-Mayouf SM, et al. "New or vanishing frontiers: LACC1-associated juvenile arthritis." *Int J Pediatr Adolesc Med.* 2021;8(1):44–47. **PMID 33718577**; DOI 10.1016/j.ijpam.2020.11.005. (PMC7922844)
7. Alblooshi H, et al. "A novel LACC1 variant c.658G>A (p.Asp220Asn) in familial juvenile arthritis." *Hum Genomics.* 2025;19:85. **PMID 40713900**; DOI 10.1186/s40246-025-00800-2.
8. Li F, et al. "The research progress of LACC1." *Front Immunol.* 2025;16:1698702. **PMID 41376621**; DOI 10.3389/fimmu.2025.1698702.
9. Li Y, et al. "Crohn's Disease-associated variant in LACC1 modulates T cell gene expression, metabolism and T cell function." *Nat Commun.* 2025;16. **PMID 40089498**; DOI 10.1038/s41467-025-57744-3.
10. He Y, et al. "LACC1 attenuates LPS-induced acute lung injury … LPAR3/PI3K/AKT/mTOR." *Biomark Res.* 2026;14:107. **PMID 42681690**; DOI 10.1186/s40364-026-00967-3.
11. Correia Marques M, et al. "New discoveries in the genetics and genomics of systemic JIA." *Expert Rev Clin Immunol.* 2024;20(9):1053–1064. **PMID 38641907**; DOI 10.1080/1744666x.2024.2345868.

**Ontology terms used (looked up via OLS4):** `MONDO:0032920 (juvenile arthritis due to defect in LACC1)`; `HGNC:26789 (LACC1)`; `HP:0001369 (Arthritis)`, `HP:0040311 (Symmetric polyarthritis)`, `HP:0005681 (Juvenile idiopathic arthritis)`, `HP:0001370 (Rheumatoid arthritis)`, `HP:0001954 (Recurrent fever)`, `HP:0000988 (Skin rash)`, `HP:0001744 (Splenomegaly)`, `HP:0002240 (Hepatomegaly)`, `HP:0002716 (Lymphadenopathy)`, `HP:0001004 (Lymphedema)`, `HP:0011227 (Elevated circulating C-reactive protein concentration)`; `CL:0000235 (macrophage)`; `GO:0006163 (purine nucleotide metabolic process)`, `GO:0004731 (purine-nucleoside phosphorylase activity)`, `GO:0016491 (oxidoreductase activity)`, `GO:0019395 (fatty acid oxidation)`, `GO:0006914 (autophagy)`, `GO:0006954 (inflammatory response)`, `GO:0005777 (peroxisome)`, `GO:0005739 (mitochondrion)`; `UBERON:0002217 (synovial joint)`, `UBERON:0002018 (synovial membrane of synovial joint)`.

**Principal data gaps (not retrievable this session):** exact ClinVar classifications and gnomAD/carrier frequencies for individual variants; Ensembl/NCBI Gene IDs and *LACC1* gene-OMIM number; Orphanet/ICD/MeSH codes for the monogenic entity; formal QoL and mortality/survival data; a verified germline-*Lacc1*-knockout arthritis mouse paper; OMIA/veterinary natural-disease data; CHEBI chemical terms (none asserted without lookup). Several mechanistic claims rest on retrieved abstracts because full texts (PMC, rupress) were CAPTCHA/proxy-blocked.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 24 |
| Resolved | 22 |
| Unresolved (possible confabulation) | 2 |
| Unverifiable | 0 |
| Quoted claims checked | 3 |
| Quoted claims found in source | 2 |
| Quoted claims **not** found in source | 1 |
| References weighed for topical relevance | 22 |
| On topic | 12 |
| Off topic | 0 |

### Unresolved references

These identifiers did not resolve to a record and may be fabricated. A lookup that failed for transport reasons is indistinguishable from one that failed because the record does not exist, so spot-check before acting on them:

- `DOI:10.1002/art.38877` (2 mentions) - Identifier did not resolve to a record
- `DOI:10.1016/j.cell.2019.12.017` (2 mentions) - Identifier did not resolve to a record

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

- `PMID:33718577`: "worldwide frequency is unknown"
  - Text part not found as substring: 'worldwide frequency is unknown'

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 26 |
| Resolved | 23 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 2 |
| Terms whose name was checked | 23 |
| Terms named correctly | 23 |
| Terms named as a **different** term | 0 |

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `OMIM:618795` (1 mention), reported as "JUVAR"
- `GARD:0016382` (1 mention), reported as "OLS4 xref"

23 of 26 terms resolved to a current term; the rest could not be looked up either way.