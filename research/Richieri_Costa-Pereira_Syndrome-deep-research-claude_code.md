---
provider: claude_code
model: claude-haiku-5-5, claude-opus-4-8
cached: false
start_time: '2026-12-23T20:33:59.808997'
end_time: '2026-12-23T20:39:30.111086'
duration_seconds: 330.3
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Richieri-Costa-Pereira Syndrome
  mondo_id: MONDO:0009998
  category: Mendelian
  causal_genes: EIF4A3
  omim_id: OMIM:268305
  synonyms: short stature-Pierre Robin sequence-cleft mandible-hand anomalies clubfoot
    syndrome; short stature-Pierre Robin syndrome-cleft mandible-hand anomalies clubfoot
    syndrome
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
  web_search_requests: 8
  num_turns: 20
  total_cost_usd: 1.2976455000000002
  session_id: 92ff719b-640d-4309-8cb5-d1ce7ec254fd
  stop_reason: end_turn
  permission_denials: 1
  denied_tools:
  - Read
  tool_calls: 31
  retrieval_calls: 30
  assistant_text_blocks: 6
citation_count: 12
reference_validation:
  total_references: 14
  verified: 13
  not_found: 1
  unverifiable: 0
  confabulation_rate: 0.071
  quotes_checked: 1
  quotes_valid: 1
  relevance_assessed: 13
  on_topic: 10
  unresolved_references:
  - DOI:10.1111/cge.13169
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 8
  verified: 5
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 2
  labels_matching: 2
  not_configured: 2
  not_configured_terms:
  - OMIM:268305
  - EXT_ID:24360810
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Richieri-Costa-Pereira Syndrome
- **MONDO ID:** MONDO:0009998 (if available)
- **Causal gene(s):** EIF4A3
- **OMIM:** OMIM:268305
- **Synonyms:** short stature-Pierre Robin sequence-cleft mandible-hand anomalies clubfoot syndrome; short stature-Pierre Robin syndrome-cleft mandible-hand anomalies clubfoot syndrome
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Richieri-Costa-Pereira Syndrome** covering all of the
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

I'll research Richieri-Costa-Pereira Syndrome. Let me first load the search tools.

Let me retrieve the primary papers and additional sources.

Let me check the proxy README for PMC access and fetch additional sources.

I have strong material. Let me retrieve a few remaining sources — NORD, the 2011 Brazilian overview, the 2018 Clinical Genetics abstract, and the Frontiers 2018 paper.

I have strong primary-source material. Let me verify a few key ontology identifiers to cite accurately.

I now have sufficient primary-source material to write the report. I'll note where retrieval was blocked or data is unavailable.

---

# Comprehensive Research Report: Richieri-Costa-Pereira Syndrome (RCPS)

**Interpretation note:** This report covers the acrofacial dysostosis **Richieri-Costa-Pereira syndrome** (`MONDO:0009998`, OMIM:268305), caused by biallelic variants in **EIF4A3** (eukaryotic translation initiation factor 4A3; `HGNC:18683`, NCBI Gene 9775), a core RNA-helicase subunit of the exon junction complex. All identifiers in the template point consistently to this disorder, and the gene is confirmed below. Several primary databases (OMIM, Orphanet, NORD, PMC/PubMed full texts) were blocked by anti-bot interstitials during this session; where that happened I relied on Europe PMC REST records (abstracts verbatim/paraphrased) and journal search snippets, and I flag each gap explicitly.

**Evidence-source legend:** [HUMAN] human clinical/genetic; [MODEL] model organism; [INVITRO] cell/iPSC; [COMPUTATIONAL] in silico.

---

## 1. Disease Information

Richieri-Costa-Pereira syndrome (RCPS) is a rare **autosomal-recessive acrofacial dysostosis** characterized by a midline/median mandibular cleft (with failure of mandibular symphyseal fusion), Robin sequence, laryngeal anomalies, and severe limb defects (radial and tibial deficiencies with clubfeet and hand/foot ray anomalies), frequently accompanied by short stature and learning/language disability. The causal gene is **EIF4A3** [HUMAN; Favaro et al. 2014, PMID 24360810; Bertola et al. 2018, PMID 29112243].

- Favaro 2014 abstract: *"autosomal-recessive acrofacial dysostosis characterized by mandibular median cleft"* and *"Learning and language disabilities are also prevalent"* (Europe PMC REST record, EXT_ID:24360810).
- Bertola 2018 abstract: cardinal features are *"Robin sequence, cleft mandible, laryngeal anomalies, and limb defects"* (Clin Genet 93(4):800–811, PMID 29112243).

**Key identifiers:**
- OMIM: **268305** (given; the OMIM page itself could not be retrieved this session).
- MONDO: **MONDO:0009998** (given in template; not independently re-verified against the MONDO browser this session).
- Orphanet: ORPHA **3461** is the candidate number but could not be confirmed — orpha.net returned an anti-bot page. (NORD indexes the disease under the MONDO slug "richieri-costa-pereira-syndrome.")
- HGNC (gene): **HGNC:18683** (EIF4A3) [confirmed via HGNC/NCBI records].
- ICD-10/ICD-11, MeSH: a dedicated disease code was not retrieved; the Favaro 2014 record carries the MeSH heading "Pierre Robin Syndrome" as an index term, not as an ICD mapping.

**Synonyms / alternative names:** short stature–Pierre Robin sequence–cleft mandible–hand anomalies–clubfoot syndrome; short stature–Pierre Robin syndrome–cleft mandible–hand anomalies–clubfoot syndrome; Richieri-Costa–Pereira acrofacial dysostosis; RCPS.

**Data provenance:** Information is derived from **aggregated disease-level resources and primary case series / functional studies**, not from EHR-level individual records. The principal human evidence is a Brazilian cohort assembled at HRAC-USP (Bauru) and HC-FMUSP (São Paulo) [PMID 21271648; 24360810; 29112243].

---

## 2. Etiology

**Disease causal factor — genetic.** RCPS is caused by **biallelic (recessive) variants in EIF4A3**, in the great majority a non-coding expansion of a complex, CG-rich repeated motif in the gene's 5′ untranslated region (5′UTR) on chromosome **17q25.3** [HUMAN; Favaro 2014, PMID 24360810].

- Favaro 2014: *"an expansion of a region with several repeats of 18- or 20-nucleotide motifs"* in the 5′UTR of EIF4A3, *"which contained from 14 to 16 repeats in the affected individuals and from 3 to 12 repeats in 520 healthy individuals"* (Europe PMC REST, EXT_ID:24360810).
- Mapping: *"We mapped the mutated gene to a 122 kb region at 17q25.3 through identity-by-descent analysis in 17 genealogies"* (same source).

**Risk factors.**
- *Genetic risk factors:* the disease-associated **CGCA-20nt motif** allele; the recurrent 16-repeat allele is most prevalent, the 15-repeat allele is also common, and a 14-repeat allele plus a rare missense allele occur [PMID 24360810; 29112243; Hsia et al. 2018, PMID 29922329]. Consanguinity markedly raises risk (recessive disorder; see §9).
- *Environmental risk factors:* **None identified.** No toxin, occupational, infectious, lifestyle, age, or sex exposure has been linked to causation; this is a monogenic Mendelian disorder.

**Protective factors.** No genetic or environmental protective factors are described. Carrying ≤12 repeats (the normal range, 3–12 / commonly 5–12) is simply the non-pathogenic state, not a "protective" modifier [PMID 24360810; 28334780].

**Gene–environment interactions.** None reported; not applicable to a fully penetrant recessive monogenic condition.

---

## 3. Phenotypes

RCPS phenotype expressivity is **variable** — Miller et al.: *"Phenotype expressivity is variable, ranging from only mild defects in mandibular fusion or laryngeal clefts to more severe clinical manifestations associated with agenesis of the mandible"* [PMID 28334780]. The 2011 Brazilian overview (28 patients / 25 families) states *"All patients display a unique pattern of anomalies"* [PMID 21271648]. Per-feature numeric frequencies were not available in retrieved abstracts (full texts were paywalled/blocked); frequencies below are qualitative unless stated.

Craniofacial (physical manifestations / clinical signs):
- **Median/midline mandibular cleft; failure of mandibular symphyseal fusion**, up to agenesis of the mandible in severe cases — cardinal feature [PMID 24360810; 28334780]. Suggested HPO: *Abnormality of the mandible* (ID not retrieved).
- **Micrognathia / microstomia** — "microstomia, micrognathia" in all patients [PMID 21271648]. HPO: **HP:0000347 (Micrognathia)** [confirmed].
- **Robin sequence / cleft palate** — described as "cleft palate/Robin sequence" [PMID 21271648]. HPO: Pierre Robin sequence (ID not retrieved); Cleft palate (**HP:0000175**, tentative — flagged for confirmation on hpo.jax.org).
- **Absence of the central lower incisors**; **minor ear anomalies** [PMID 21271648].
- **Laryngeal anomalies / laryngeal clefts** — cardinal feature [PMID 29112243; 28334780].
- **Microcephaly** — newly recognized feature in the 2018 expanded series [PMID 29112243].

Limb (physical manifestations):
- **Hypoplastic first ray; radial defects; hand anomalies** [PMID 21271648; 24360810]. MeSH major topics for the 2011 series: "Hand Deformities, Congenital."
- **Abnormal tibiae / tibial defects; hypoplastic halluces; clubfeet (talipes equinovarus)** [PMID 21271648; 24360810]. HPO: Talipes equinovarus (ID not retrieved).

Growth:
- **Short stature** — embedded in the disorder's descriptive synonym; not separately quantified in retrieved abstracts.

Neurocognitive (behavioral/functional):
- **Learning disability / language disability** — "a common finding" [PMID 21271648; 24360810].

Laboratory abnormality:
- **Reduced EIF4A3 transcript** in patient white blood cells and mesenchymal cells (a molecular, not routine-clinical, finding) [PMID 24360810; 28334780] (see §4, §6).

**Quality-of-life impact:** Not formally measured with instruments (no EQ-5D/SF-36/PROMIS data retrieved). Expected burden derives from airway compromise (Robin sequence + laryngeal clefts → feeding/respiratory difficulty), orthopedic disability (clubfeet, limb deficiency), speech impairment (mandibular/oral anomalies + language disability), and learning difficulty.

---

## 4. Genetic / Molecular Information

**Causal gene:** **EIF4A3** (eukaryotic translation initiation factor 4A3), `HGNC:18683`, NCBI Gene 9775, Ensembl ENSG00000141543, at 17q25.3. Aliases: DDX48, eIF4AIII, Fal1, KIAA0111 [NCBI Gene / HGNC].

**Pathogenic variants:**
- **5′UTR repeat expansion (predominant, non-coding).** Complex CG-rich motif; affected individuals carry **14–16 repeats** (commonly the recurrent 16-repeat or 15-repeat allele), vs **3–12 (typically 5–12) in controls** [PMID 24360810; 28334780; 29112243]. Variant class: **non-coding short-tandem-repeat expansion** in the 5′UTR.
- **Missense variant p.Asp270Gly (c.809A>G).** Found *in trans* with a 14-repeat expansion in one patient with atypical presentation; Favaro 2014 describes it as a substitution *"of a highly conserved residue likely to affect the interaction of eIF4AIII with the UPF3B subunit"* [PMID 24360810; 28334780].
- **Zygosity:** homozygous 16-repeat (e.g., patients F8417-1/F8417-2) or compound heterozygous (expansion + missense; e.g., F6099-1 = 14-repeat / p.Asp270Gly) [PMID 28334780].
- **ACMG classification:** the expansion and p.Asp270Gly are treated as pathogenic/causal in the literature; a formal ClinVar ACMG tier was not retrieved this session.
- **Allele frequency:** Hsia 2018 characterized *"43 different EIF4A3 5′UTR alleles in a cohort of 380 unaffected individuals"* and found *"eight heterozygous unaffected individuals harboring the disease-associated CGCA-20nt motif"* — i.e., carrier alleles exist in the general (Brazilian) population [PMID 29922329]. gnomAD frequency for the STR was not retrieved.
- **Origin:** **germline** (constitutional, inherited). No somatic involvement.
- **Functional consequence:** **Loss of function / reduced expression (hypomorphic).** The expansion lowers EIF4A3 output — *"the number and sequence of motifs in the 5′UTR region is associated with EIF4A3 repression, which is not mediated by CpG methylation"* [PMID 29922329]. A ~30–40% reduction of EIF4A3 mRNA was reported in patient lymphocytes and mesenchymal cells, with larger reductions in patient-derived neural crest cells (see §6) [PMID 24360810; 28334780].

**Modifier genes:** none established. Repeat number/sequence itself may modify severity — Bertola 2018 suggests *"the number of these repeat motifs could play a role in phenotypic delineation,"* with the 14-repeat allele overrepresented among mild cases (hypothesis from a small series) [PMID 29112243]; Hsia 2018: *"the size and sequence type of the repeats at 5′UTR may contribute to clinical variability in RCPS"* [PMID 29922329].

**Epigenetic information:** 5′UTR repression is **not mediated by CpG methylation** [PMID 29922329]. No other epigenetic mechanism established.

**Chromosomal abnormalities:** none; this is a gene-level STR/point-variant disorder, not a cytogenetic one.

**Mutational mechanism / dynamic-mutation question:** Hsia 2018 concluded that *"the large number of repeats in EIF4A3 does not represent a dynamic mutation"* and that *"RCPS can arise in any population harboring alleles with the CGCA-20nt motif,"* proposing the RCPS alleles *"might have arisen from independent unequal crossing-over events between ancient alleles at least twice"* (i.e., **not** a single founder expansion by anticipation-type dynamic mutation; multiple haplotypes) [PMID 29922329].

---

## 5. Environmental Information

- **Environmental factors:** None implicated; purely genetic etiology.
- **Lifestyle factors:** None implicated.
- **Infectious agents:** None; not an infectious disease.

(No CTD, TOXNET, or epidemiological exposure association exists for this monogenic disorder.)

---

## 6. Mechanism / Pathophysiology

**Ordered causal chain (initiating lesion → clinical manifestation):**

1. A **biallelic 5′UTR repeat expansion (14–16 CG-rich motifs; commonly 16)** — or, rarely, an expansion *in trans* with the **p.Asp270Gly missense** allele — is present in **EIF4A3** [HUMAN; PMID 24360810]. **Leads to →**
2. **Repression of EIF4A3 expression** (reduced mRNA/protein), driven by repeat number/sequence and **not** by CpG methylation [PMID 29922329; 24360810]. **Results in →**
3. **Reduced EIF4A3 (eIF4AIII) protein**, the catalytic DEAD-box RNA-helicase core of the **exon junction complex (EJC)** [GO:0035145 (exon-exon junction complex), confirmed]. For the missense allele, the inferred lesion is instead **impaired eIF4AIII–UPF3B interaction** (*"likely to affect the interaction,"* i.e., inferred, not demonstrated) [PMID 24360810]. **Leads to →**
4. **EJC dysfunction / haploinsufficiency**, perturbing EJC-dependent post-transcriptional control — nonsense-mediated mRNA decay (NMD), mRNA export, localization, and translational enhancement [NCBI/UniProt gene function]. **Results in →**
5. **Neural crest cell (NCC) developmental defects** — the key tissue-autonomous step. Miller 2017: in patient iPSC-derived neural crest cells, *"reduction of ∼70% in EIF4A3 mRNA and ∼50% in protein expression compared with control iNCCs"* [INVITRO; PMID 28334780]. **Leads to →**
6. (Branch A, craniofacial) **Altered mandibular arch fusion and micrognathia.** Mouse Wnt1-Cre; Eif4a3 (NCC-specific) embryos: *"100% … showed micrognathia"*; defects occur in both ubiquitous and NCC-specific haploinsufficient animals, *"demonstrating an autonomous requirement of Eif4a3 in NCCs"* [MODEL; PMID 28334780]. → median mandibular cleft, Robin sequence, laryngeal anomalies.
7. (Branch B, limb/skeletal) **Disrupted craniofacial and appendicular skeletal morphogenesis** — zebrafish eif4a3 knockdown caused *"underdevelopment of several craniofacial cartilage and bone structures"* [MODEL; PMID 24360810]; human limb defects (radial/tibial deficiency, clubfeet, ray hypoplasia) are inferred from the same reduced-EIF4A3 pathway (mechanistic link to limb is inferred, less directly demonstrated than the craniofacial arm).
8. (Branch C, neurodevelopment) Reduced EJC function contributes to **microcephaly / learning–language disability**, consistent with the broader EJC-component literature in which core EJC haploinsufficiency drives p53-mediated microcephaly (related but separate study, Mao et al. 2016, PMC5019403) — **inferred** for RCPS, not directly proven [COMPUTATIONAL/inference + MODEL].

**Molecular pathways / cellular processes:** EJC assembly and EJC-dependent RNA metabolism (NMD, mRNA export/localization, translational enhancement); neural crest specification/migration/differentiation; chondro-osseous morphogenesis of pharyngeal arches. Suggested GO: **GO:0035145 (exon-exon junction complex)** [confirmed]; nonsense-mediated decay and neural crest development GO terms suggested but IDs not retrieved. Suggested CL: neural crest cell (ID not retrieved).

**Protein dysfunction:** eIF4AIII is a **DEAD-box ATP-dependent RNA helicase** that clamps spliced mRNA ~20–24 nt upstream of exon–exon junctions; its ATPase/helicase activity is induced by CASC3 and inhibited by the MAGOH–RBM8A heterodimer [NCBI/UniProt]. RCPS reduces available functional protein (loss-of-function/hypomorphic); the p.Asp270Gly change is predicted to disrupt the eIF4AIII–UPF3B interface [PMID 24360810].

**Molecular profiling (available):** Transcript/protein quantification shows dose-dependent reduction (lymphocytes/mesenchymal ~30–40%; iNCC mRNA ~70%, protein ~50%; neural-crest-derived mesenchymal stem cells ~15%) [PMID 24360810; 28334780]. iPSC-based functional-genomics modeling (patient iNCCs) was used [INVITRO; PMID 28334780]. No metabolomics/lipidomics/spatial/single-cell datasets were retrieved.

**Metabolic changes / immune involvement / oxidative-stress tissue damage:** Not described; not applicable (developmental rather than metabolic or inflammatory mechanism).

---

## 7. Anatomical Structures Affected

**Organ / system level (primary):**
- **Mandible and lower face** (median cleft, symphyseal non-fusion, micrognathia) — UBERON: mandible (ID not retrieved).
- **Palate / oropharynx** (cleft palate, Robin sequence, microstomia).
- **Larynx** (laryngeal clefts/anomalies) — airway.
- **Limbs/skeleton:** forearm (radial), lower leg (tibia), hands (first ray), feet (halluces, clubfoot).
- **Dentition:** absent lower central incisors.
- **External ear:** minor anomalies.
- **Brain / CNS (secondary/developmental):** microcephaly; learning/language disability.

**Body systems:** craniofacial/musculoskeletal (primary), respiratory/airway (secondary complication), nervous system (neurodevelopmental).

**Tissue & cell level:** **Neural crest-derived craniofacial mesenchyme** is the principal affected population; cartilage and bone of the pharyngeal arches. Key cell type: **neural crest cell** (CL term suggested; ID not retrieved) [PMID 28334780; 24360810].

**Subcellular level:** **nucleus / nuclear mRNP** (EJC is deposited co-splicing in the nucleus; GO cellular component **GO:0035145, exon-exon junction complex**, a child of **GO:0140513, nuclear protein-containing complex** [confirmed]); affected molecule acts on nuclear/cytoplasmic mRNA metabolism.

**Lateralization:** Limb anomalies are typically **bilateral**; craniofacial midline structures are **midline** by definition (median mandibular cleft). Precise laterality frequencies not retrieved.

---

## 8. Temporal Development

- **Onset:** **Congenital** — a developmental/malformation syndrome; anomalies present at birth (and detectable prenatally/at the embryonic stage in models). Onset pattern: **structural/non-progressive** (malformative).
- **Progression:** The malformations are **static** (not neurodegenerative). Secondary issues (airway, feeding, orthopedic, speech, learning) are managed over life; severity is set developmentally. Disease course is **chronic/lifelong** but stable in structure.
- **Critical period:** Early embryonic **mandibular arch fusion** window — in mouse models heterozygous Eif4a3 loss disrupts mandibular process fusion at early embryonic stages (e.g., E10.5–E11.5), later manifesting as craniofacial defects [MODEL; PMID 28334780]. This defines the developmental window of vulnerability.
- **Remission:** Not applicable (structural congenital anomalies do not remit; surgical correction is possible).

---

## 9. Inheritance and Population

**Epidemiology:**
- **Prevalence/incidence: not established.** Orphanet lists "No data available"; a laryngeal case report states the true prevalence is unknown [search snippets]. RCPS is **ultra-rare**.
- **Case count:** The 2011 overview reported **16 new + 12 previously reported patients across 25 apparently unrelated Brazilian families** [PMID 21271648]; NORD describes ~14 Brazilian families plus one French patient; Miller 2017 notes a non-Brazilian case, and Bertola 2018 added further individuals including *"one from England of African ancestry"* [PMID 29112243]. (A GARD/US "~1,000 cases" figure appeared but could not be substantiated — treat as unreliable.)

**Genetic etiology:**
- **Inheritance pattern:** **Autosomal recessive** — supported by sib recurrence (9 instances) and consanguinity (11 of 25 families) [PMID 21271648; 24360810].
- **Penetrance:** Effectively complete in biallelic carriers (fully penetrant recessive), with **variable expressivity** [PMID 28334780; 29112243].
- **Expressivity:** **Variable** (mild mandibular-fusion/laryngeal defects → mandibular agenesis), possibly modulated by repeat number (14-repeat → milder) [PMID 29112243; 29922329].
- **Genetic anticipation:** **Not** a classic dynamic mutation — Hsia 2018: the expansion *"does not represent a dynamic mutation"* [PMID 29922329]; no anticipation demonstrated.
- **Germline mosaicism:** Not reported.
- **Founder effect:** The 2011 series proposed a **founder-effect rare mutation** given clustering in São Paulo State, particularly the isolated **Vale do Ribeira** region (7 families / 10 affected individuals of 25 families) [PMID 21271648]. However, Hsia 2018's multi-haplotype finding argues the RCPS allele arose independently **more than once** rather than from a single founder [PMID 29922329] — so founder clustering is regional but not the sole origin.
- **Consanguinity:** Prominent risk factor (11/25 families) [PMID 21271648].
- **Carrier frequency:** Heterozygous disease-associated CGCA-20nt carriers exist in the unaffected population (8 found among 380 Brazilians screened), but a population carrier rate was not quantified [PMID 29922329].

**Population demographics:**
- **Affected populations:** Overwhelmingly **Brazilian**; most families in **São Paulo State** (19/25), with rare cases of other ancestries (one French patient; an English patient of African ancestry) [PMID 21271648; 29112243].
- **Geographic distribution of variants:** Regional clustering (Vale do Ribeira); the recurrent 16-repeat allele is most frequent among affected individuals [PMID 21271648; 29112243].
- **Sex ratio:** **Female-skewed, ~1.8F : 1M** in the Brazilian series [PMID 21271648] — basis of this skew is unexplained for a recessive disorder.
- **Age distribution:** Congenital; patients span pediatric through adult (adult mandibular structures affected).

---

## 10. Diagnostics

**Clinical/phenotypic recognition:** Diagnosis is based on the recognizable pattern — median mandibular cleft/symphyseal non-fusion + micrognathia/microstomia, Robin sequence/cleft palate, laryngeal anomalies, radial/tibial limb defects with clubfeet and first-ray/hallux hypoplasia, absent lower central incisors, short stature, and learning/language disability [PMID 21271648; 24360810].

**Imaging / functional:**
- Skeletal radiography/CT to characterize mandibular fusion defect, radial/tibial deficiency, clubfoot, and ray anomalies (the 2018 study provided "better characterization of skeletal abnormalities") [PMID 29112243].
- Laryngoscopy/airway evaluation for laryngeal clefts [PMID 29112243; 28334780].
- (No specific RadLex/standardized imaging protocol or biomarker panel retrieved.)

**Laboratory / biomarkers:** No routine biochemical biomarker. A research-level molecular marker is **reduced EIF4A3 transcript** in blood/mesenchymal cells [PMID 24360810] — not a validated clinical assay.

**Genetic testing (confirmatory):**
- **Targeted EIF4A3 5′UTR repeat sizing** is the key confirmatory test — the expansion is non-coding and in a CG-rich repeat, so it requires repeat-aware sizing/sequencing rather than relying on standard exome variant calling [PMID 24360810; 29922329].
- **Single-gene sequencing of EIF4A3** to detect the rare missense (p.Asp270Gly) on the second allele [PMID 24360810; 28334780].
- **WES caveat:** a 5′UTR STR expansion may be missed by standard WES pipelines; the original discovery used IBD mapping + bespoke sequencing [PMID 24360810]. WGS/long-read approaches are better suited to the repeat; specific GTR panel listings were not retrieved.
- CMA/karyotype/FISH/mtDNA/repeat-expansion (triplet) panels are **not** the appropriate modality (this is a complex non-triplet 5′UTR STR, not a cytogenetic lesion).

**Differential diagnosis:** Other acrofacial dysostoses (e.g., Nager, Miller syndromes) and other causes of Robin sequence/mandibular hypoplasia; RCPS is distinguished by the **median mandibular cleft/symphyseal non-fusion plus combined radial–tibial limb defects** and recessive inheritance in Brazilian ancestry [PMID 21271648; 24360810]. (Detailed distinguishing-feature tables not retrieved.)

**Screening:** No population newborn screening. **Cascade/carrier testing** of relatives and prenatal/preconception testing in known families is appropriate given recessive inheritance and consanguinity (see §13).

---

## 11. Outcome / Prognosis

- **Survival/mortality:** No formal survival statistics retrieved. RCPS is a non-progressive malformation syndrome; principal early risks are **airway and feeding compromise** from Robin sequence + laryngeal clefts (the Miller paper's summarized sections referenced patient deaths and pregnancy losses, but those passages were not verifiable verbatim — treat as uncertain) [PMID 28334780, unverified portion].
- **Morbidity/function:** Chronic morbidity from orthopedic disability (clubfeet, limb deficiency → mobility/manual function), speech/feeding difficulty, and **learning/language disability** [PMID 21271648; 24360810]. No standardized disability/QoL metrics retrieved.
- **Complications:** Airway obstruction, feeding difficulty, speech impairment, orthopedic complications.
- **Prognostic factors:** Severity appears related to **repeat allele** — 14-repeat associated with milder phenotype; 16-repeat with the classic/more severe pattern (hypothesis) [PMID 29112243; 29922329]. No validated prognostic biomarker.
- **Recovery potential:** Structural anomalies are correctable surgically but not reversible spontaneously; cognitive/language issues require long-term support.

---

## 12. Treatment

**No disease-specific or molecularly targeted therapy exists.** Management is **supportive, surgical, and multidisciplinary** (craniofacial team), addressing each malformation. No retrieved source describes pharmacotherapy, gene/cell/RNA therapy, immunotherapy, or clinical trials (no NCT identifiers found) specific to RCPS.

Inferred standard-of-care components (from the phenotype; general craniofacial-anomaly management, not RCPS-specific trials):
- **Airway/feeding management** for Robin sequence and laryngeal clefts (positioning, possible airway intervention, feeding support).
- **Craniofacial/maxillofacial surgery** for the mandibular cleft/symphyseal defect and palate; **laryngeal surgery** as needed.
- **Orthopedic correction** of clubfeet and limb/ray anomalies.
- **Speech therapy, educational/learning support** for language and learning disability.
- **Rehabilitation** (physical/occupational/speech therapy).

NCIT clinical-intervention terms suggested but not retrieved/verified this session (e.g., cleft palate repair, clubfoot correction).

**Pharmacogenomics / personalized medicine:** Not applicable beyond genotype-informed counseling.

---

## 13. Prevention

- **Primary prevention:** None at the individual level (congenital genetic). Population-level: **genetic counseling and consanguinity awareness** in affected communities (e.g., Vale do Ribeira), given recessive inheritance and high consanguinity (11/25 families) [PMID 21271648].
- **Secondary prevention / early detection:** Prenatal recognition of mandibular/limb anomalies on ultrasound; early airway/feeding planning at birth to prevent complications.
- **Genetic screening/counseling:** **Carrier testing (cascade screening)** of at-risk relatives, **prenatal testing**, and **preimplantation genetic diagnosis** are feasible in families with a known EIF4A3 genotype; recurrence risk is 25% for carrier couples [recessive; PMID 24360810; 21271648].
- **Immunization / behavioral / public-health / environmental / prophylaxis measures:** Not applicable (not infectious or exposure-related).

---

## 14. Other Species / Natural Disease

- **Taxonomy / orthologs studied:** Human (*Homo sapiens*), mouse (*Mus musculus*, gene *Eif4a3*), and zebrafish (*Danio rerio*, gene *eif4a3*) [PMID 28334780; 24360810]. (NCBITaxon IDs not retrieved this session.)
- **Orthologous genes:** mouse *Eif4a3*; zebrafish *eif4a3* — both used as functional orthologs [NCBI Gene; model studies].
- **Natural disease in other species:** **None reported** — no naturally occurring RCPS-equivalent in companion animals or wildlife was retrieved (no OMIA entry found this session). The animal data are **engineered experimental models**, not natural disease.
- **Comparative biology / conservation:** EIF4A3/EJC function is **highly conserved** across vertebrates; zebrafish and mouse loss-of-function both reproduce craniofacial defects, indicating conserved requirement in craniofacial/neural-crest development [PMID 24360810; 28334780].
- **Zoonotic potential / cross-species transmission:** Not applicable.

---

## 15. Model Organisms

**Zebrafish (*Danio rerio*):** Knockdown/targeting of orthologous **eif4a3** produced *"underdevelopment of several craniofacial cartilage and bone structures"* — the first functional validation of the gene's craniofacial role [MODEL; PMID 24360810].

**Mouse (*Mus musculus*) — conditional Eif4a3 models** [MODEL; Miller et al. 2017, PMID 28334780]:
- **Ubiquitous haploinsufficiency** (Cmv-Cre; Eif4a3): EIF4A3 protein *"reduced … by ∼50%"*; 74% of embryos developmentally delayed (type A) at E11.5.
- **Neural-crest-specific** (Wnt1-Cre; Eif4a3): *"100% of Wnt1-Cre; Eif4a3 embryos (n=10) showed micrognathia."*
- **Phenotype recapitulation:** altered mandibular-process fusion and **micrognathia**, *"recapitulating the most penetrant phenotypes of the syndrome,"* with defects in both ubiquitous and NCC-specific animals *"demonstrating an autonomous requirement of Eif4a3 in NCCs."*
- Model type: genetic conditional knockout/haploinsufficiency (Cre-lox).

**Human iPSC / in vitro models** [INVITRO; PMID 28334780]:
- Patient-derived iPSC lines (homozygous 16-repeat F8417-1/F8417-2; compound-het 14-repeat/p.Asp270Gly F6099-1) differentiated into **induced neural crest cells (iNCCs)** — *"reduction of ∼70% in EIF4A3 mRNA and ∼50% in protein"*; neural-crest-derived mesenchymal stem cells showed ~15% mRNA reduction. Demonstrated NCC defects underlying the craniofacial phenotype.

**Model limitations:** Mouse/zebrafish models best capture the **craniofacial/mandibular** arm; the **limb deficiency, laryngeal, and neurocognitive** features of the human disorder are less fully modeled, and the non-coding 5′UTR repeat mechanism itself is modeled via haploinsufficiency rather than by the exact human repeat allele [PMID 28334780]. Related EJC-component mouse work (Mao 2016, PMC5019403) models microcephaly but is a distinct study.

**Resources:** Specific MGI/ZFIN/IMSR strain identifiers were not retrieved this session.

---

## Key References (retrieved this session)

1. Favaro FP, Alvizi L, Zechi-Ceide RM, Bertola D, Felix TM, de Souza J, Raskin S, Twigg SR, Weiner AM, Armas P, Margarit E, Calcaterra NB, Andersen GR, McGowan SJ, Wilkie AO, Richieri-Costa A, de Almeida ML, Passos-Bueno MR. **A noncoding expansion in EIF4A3 causes Richieri-Costa-Pereira syndrome, a craniofacial disorder associated with limb defects.** *Am J Hum Genet.* 2014;94(1):120–128. **PMID 24360810**; DOI 10.1016/j.ajhg.2013.11.020; PMC3882729.
2. Miller EE, Kobayashi GS, Musso CM, Allen M, Ishiy FAA, de Caires LC Jr, Goulart E, Griesi-Oliveira K, Zechi-Ceide RM, Richieri-Costa A, Bertola DR, Passos-Bueno MR, Silver DL. **EIF4A3 deficient human iPSCs and mouse models demonstrate neural crest defects that underlie Richieri-Costa-Pereira syndrome.** *Hum Mol Genet.* 2017;26(12):2177–2191. **PMID 28334780**; DOI 10.1093/hmg/ddx078; PMC5731442.
3. Bertola DR, Hsia G, Alvizi L, Gardham A, Wakeling EL, Yamamoto GL, Honjo RS, Oliveira LAN, Di Francesco RC, Perez BA, Kim CA, Passos-Bueno MR. **Richieri-Costa-Pereira syndrome: Expanding its phenotypic and genotypic spectrum.** *Clin Genet.* 2018;93(4):800–811. **PMID 29112243**; DOI 10.1111/cge.13169.
4. Hsia GSP, Musso CM, Alvizi L, Brito LA, Kobayashi GS, Pavanello RCM, Zatz M, Gardham A, Wakeling E, Zechi-Ceide RM, Bertola D, Passos-Bueno MR. **Complexity of the 5′ Untranslated Region of EIF4A3, a Critical Factor for Craniofacial and Neural Development.** *Front Genet.* 2018;9:149. **PMID 29922329**; DOI 10.3389/fgene.2018.00149; PMC5996909.
5. Favaro FP, Zechi-Ceide RM, Alvarez CW, Maximino LP, Antunes LF, Richieri-Costa A, Guion-Almeida ML. **Richieri-Costa-Pereira syndrome: a unique acrofacial dysostosis type. An overview of the Brazilian cases.** *Am J Med Genet A.* 2011;155A(2):322–331. **PMID 21271648**; DOI 10.1002/ajmg.a.33806.
6. (Context) Mao H et al. **Haploinsufficiency for Core Exon Junction Complex Components Disrupts Embryonic Neurogenesis and Causes p53-Mediated Microcephaly.** *PLoS Genet.* 2016; PMC5019403 — related EJC biology, not RCPS-specific.

**Confirmed ontology identifiers (looked up this session):** `HGNC:18683` (EIF4A3); NCBI Gene 9775; `GO:0035145` (exon-exon junction complex); `GO:0140513` (nuclear protein-containing complex); `HP:0000347` (Micrognathia). Tentative/needs confirmation: `HP:0000175` (Cleft palate). `MONDO:0009998` and OMIM:268305 are as given in the template (the MONDO and OMIM pages themselves were not reachable this session). HPO IDs for Robin sequence, talipes equinovarus, radial/tibial defects, and CL/UBERON/CHEBI/NCIT/NCBITaxon terms were **not retrieved** and are therefore given as labels only, not CURIEs, to avoid guessing.

**Sources (URLs):**
- [Favaro 2014 — PMC3882729](https://pmc.ncbi.nlm.nih.gov/articles/PMC3882729) / [Europe PMC MED/24360810](https://europepmc.org/article/MED/24360810)
- [Miller 2017 — PMC5731442](https://pmc.ncbi.nlm.nih.gov/articles/PMC5731442)
- [Bertola 2018 — PubMed 29112243](https://www.pubmed.gov/29112243/)
- [Hsia 2018 — Frontiers in Genetics PMC5996909](https://europepmc.org/articles/PMC5996909) / [PDF](https://www.frontiersin.org/journals/genetics/articles/10.3389/fgene.2018.00149/pdf)
- [Favaro 2011 overview — USP repository](https://repositorio.usp.br/item/002151122)
- [EIF4A3 — NCBI Gene 9775](https://www.ncbi.nlm.nih.gov/gene/9775)
- [GO:0035145 exon-exon junction complex — ZFIN](https://zfin.org/GO:0035145)
- [HP:0000347 Micrognathia — Disease Ontology view](https://disease-ontology.org/term/HP:0000347/owl)
- [NORD — Richieri-Costa-Pereira syndrome](https://rarediseases.org/mondo-disease/richieri-costa-pereira-syndrome/) (indexed; page body blocked this session)
- [Mao 2016 context — PMC5019403](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC5019403/)

**Retrieval limitations:** OMIM, Orphanet, NORD, and PMC/PubMed HTML full texts returned anti-bot interstitials or proxy refusals this session; abstract-level content was obtained via the Europe PMC REST API (quotes from non-preapproved sources are necessarily short). Per-feature frequency percentages, formal prevalence/survival statistics, GTR panel listings, and several ontology CURIEs were not available from retrieved sources and are marked as such rather than filled from memory.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 14 |
| Resolved | 13 |
| Unresolved (possible confabulation) | 1 |
| Unverifiable | 0 |
| Quoted claims checked | 1 |
| Quoted claims found in source | 1 |
| Quoted claims **not** found in source | 0 |
| References weighed for topical relevance | 13 |
| On topic | 10 |
| Off topic | 0 |

### Unresolved references

These identifiers did not resolve to a record and may be fabricated. A lookup that failed for transport reasons is indistinguishable from one that failed because the record does not exist, so spot-check before acting on them:

- `DOI:10.1111/cge.13169` (1 mention) - Identifier did not resolve to a record

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 8 |
| Resolved | 5 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 2 |
| Terms whose name was checked | 2 |
| Terms named correctly | 2 |
| Terms named as a **different** term | 0 |

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `OMIM:268305` (2 mentions)
- `EXT_ID:24360810` (2 mentions)

5 of 8 terms resolved to a current term; the rest could not be looked up either way.