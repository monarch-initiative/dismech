---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-28T01:35:28.682842'
end_time: '2026-12-28T01:40:01.143169'
duration_seconds: 272.46
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Intellectual Developmental Disorder, Autosomal Dominant 66
  mondo_id: MONDO:0030891
  category: Mendelian
  causal_genes: ATP2B1
  omim_id: OMIM:619910
  synonyms: MRD66; mental retardation, autosomal dominant 66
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
  num_turns: 11
  total_cost_usd: 0.8566710850000001
  session_id: b4531b2f-98f2-486c-99f7-c7078228dce4
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 106
  retrieval_calls: 104
  assistant_text_blocks: 1
citation_count: 3
reference_validation:
  total_references: 11
  verified: 11
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  relevance_assessed: 11
  on_topic: 6
  validator_version: 0.8.0
term_validation:
  total_terms: 57
  verified: 52
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 42
  labels_matching: 42
  not_configured: 4
  not_configured_terms:
  - OMIM:619910
  - DOID:0061039
  - MEDGEN:1812470
  - UMLS:C5677000
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Intellectual Developmental Disorder, Autosomal Dominant 66
- **MONDO ID:** MONDO:0030891 (if available)
- **Causal gene(s):** ATP2B1
- **OMIM:** OMIM:619910
- **Synonyms:** MRD66; mental retardation, autosomal dominant 66
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Intellectual Developmental Disorder, Autosomal Dominant 66** covering all of the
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

# Intellectual Developmental Disorder, Autosomal Dominant 66 (MRD66; caused by ATP2B1)

**How this report was built.** The target is the disease identified by MONDO:0030891, OMIM:619910 and causal gene **ATP2B1** (HGNC:814). I searched the web, fetched pages and used the EBI OLS4 and HGNC APIs. PubMed article pages were blocked by a cookie wall, so abstracts came from Europe PMC. Some quotes were capped in length and are given as short exact excerpts with paraphrase around them.

Parts of the founding cohort paper (Rahimi 2022) could not be read word for word. These are its Discussion, its supplementary data, and the separate Table 1 page (the table itself came through within the main article text). Claims drawn only from those parts are marked **[unverified]**. No ICD-10, ICD-11, MeSH or Orphanet code was found, and none is invented here.

---

## 1. Disease Information

**Overview.** MRD66 is a rare autosomal dominant neurodevelopmental disorder caused by heterozygous, usually de novo, pathogenic variants in **ATP2B1**. ATP2B1 encodes PMCA1, a plasma-membrane calcium pump that depends on calmodulin.

- The OMIM-derived definition on MedGen reads: *"Autosomal dominant intellectual developmental disorder-66 (MRD66) is characterized by global developmental delay"*. It goes on to describe mildly to moderately impaired intellectual development and mild speech delay. Seizures of variable type occur in about 50%, and dysmorphic, stature and skeletal features are possible ([MedGen C5677000](https://ncbi.nlm.nih.gov/medgen/C5677000)).
- The Disease Ontology / MGI definition reads: *"An autosomal dominant intellectual developmental disorder characterized by global developmental delay with mildly to moderately impaired intellectual development and mild speech delay that has_material_basis_in heterozygous mutation in the ATP2B1 gene on chromosome 12q21."* ([MGI](https://informatics.jax.org/disease/OMIM:619910))

**Identifiers**

| Resource | ID |
|---|---|
| MONDO | MONDO:0030891 (intellectual developmental disorder, autosomal dominant 66) |
| OMIM (phenotype) | 619910 |
| OMIM (gene) | 108731 (ATP2B1) |
| Disease Ontology | DOID:0061039 |
| MedGen / UMLS | MedGen UID 1812470 / C5677000 |
| Orphanet | No cross-reference in the MONDO record or on MedGen |
| ICD-10 / ICD-11 / MeSH | No disease-specific code found. It falls under intellectual disability generally. |

The MONDO cross-references (OMIM:619910, DOID:0061039, MEDGEN:1812470, UMLS:C5677000) come from OLS4.

**Synonyms:** MRD66; mental retardation, autosomal dominant 66 ("MENTAL RETARDATION, AUTOSOMAL DOMINANT 66" on MedGen); autosomal dominant intellectual developmental disorder 66.

**Source of the information:** Everything comes from individual-patient case series and case reports, then aggregated in OMIM, HPO and MedGen. There are no EHR or registry data.

---

## 2. Etiology

**Causal factors (genetic):**
- Heterozygous loss-of-function variants (missense and nonsense) in ATP2B1.
- The founding paper concluded that its findings *"imply that de novo variants in ATP2B1 lead to a monogenic form of neurodevelopmental disorder"* (Rahimi et al., Am J Hum Genet 2022;109:944–952, PMID: 35358416, [PMC9118097](https://pmc.ncbi.nlm.nih.gov/articles/PMC9118097/)).
- A 2026 study likewise states that MRD66 *"is caused by heterozygous pathogenic de novo variants in ATP2B1"* and that *"only 12 pathogenic de novo ATP2B1 variants have been reported in MRD66"* (Zang et al., Exp Biol Med 2026;251:10834, PMID: 41853798).

**Related ATP2B1 phenotypes (allelic, not MRD66 itself):**
- **Biallelic loss of function** (compound heterozygous c.3060+2T>G / c.2938G>T p.(Val980Leu)) caused a neurodevelopmental malformation syndrome with *"persistent hypocalcemia from primary hypoparathyroidism"* (Yap et al., Eur J Hum Genet 2024;32:125–129, PMID: 37926713).
- **Generalized epilepsy without neurodevelopmental disorder** was reported in 5 individuals from 2 families. The variants were de novo p.Ile974Val and co-segregating p.Asp26Asn (Zhu et al., Seizure 2025;131:369–377, PMID: 40834682). The abstract describes epilepsy-associated variants as missense with *"relatively little damage."*

**Risk factors:**
- The only known risk factor is a new (de novo) germline variant. Advanced parental age has not been studied.
- No environmental risk factors are known.
- Common ATP2B1 variants are well-established blood-pressure and hypertension GWAS loci, for example: *"the ATP2B1 gene is associated with hypertension not only in people of European origin"* (Hirawa et al., Curr Opin Nephrol Hypertens 2013, PMID: 23324996). There is no evidence that they affect neurodevelopmental risk.

**Protective factors and gene–environment interactions:** None reported. Nothing is listed in CTD or GxE resources for this disease.

---

## 3. Phenotypes

**Main source:** the 12 individuals in Rahimi 2022 (PMID: 35358416). They were 4 female and 8 male, aged 3–51 years at last examination. One further case was published in 2026 (PMID: 41853798).

The paper's text and its Table 1 disagree on how severe the intellectual disability was. The text gives 7/12 borderline–mild, 3/12 moderate and 2/12 moderate–severe. The table gives 6 mild, 3 moderate and 3 unclassified.

| Phenotype | HPO term | Frequency (Rahimi 2022) | Onset / course / notes |
|---|---|---|---|
| Global developmental delay | HP:0001263 (Global developmental delay) | 12/12 ("All individuals showed clear signs of DD") | Infancy or early childhood; stable or non-progressive as far as reported |
| Intellectual disability | HP:0001256 (Mild intellectual disability), HP:0002342 (Moderate intellectual disability) | about 58% borderline–mild; about 25% moderate; about 17% moderate–severe (text) | Lifelong |
| Speech delay | HP:0000750 (Delayed speech and language development) | All; median age at first words 26 mo (range 12–36) | Childhood |
| Motor delay | HP:0001270 (Motor delay) | "Most"; median age at walking 20 mo (range 16–36) | Childhood |
| Autism / autistic behaviour | HP:0000717 (Autism) | 5/11–12 | Childhood |
| Other behavioural problems (sleep, compulsions, hyperactivity) | HP:0000708 (Atypical behavior), HP:0002360 (Sleep disturbance) | 1 each (3 in total) | — |
| Seizures | HP:0001250 (Seizure) | 6/12 (50%); one more had an abnormal EEG only | Types variable |
| Infantile spasms | HP:0012469 (Infantile spasms) | 1/12 (individual 12); also the 2026 case, onset at 2 months | Infantile onset; the 2026 case had multifocal epileptiform discharges |
| Hypotonia | HP:0001252 (Hypotonia) | 2/12 | — |
| Distal limb anomalies: toe clinodactyly, 5th-finger clinodactyly, arachnodactyly, hypermobile thumb | HP:0030084 (Clinodactyly), HP:0001155 (Abnormality of the hand), HP:0001760 (Abnormal foot morphology) | 4/12 | Congenital |
| Minor facial dysmorphism | — | 6/12; "no apparent shared facial gestalt" | Congenital |
| Short stature or growth restriction | — | 2/12; the 2026 case was below −2 SD | — |
| Marfanoid habitus, scoliosis, pectus carinatum or excavatum | — | 2/12 marfanoid; scoliosis 2/12; pectus 1 each | — |
| Abnormal brain MRI (non-overlapping findings, e.g. cerebral cavernous malformation) | — | 3/12 | — |
| Congenital heart defects (secundum ASD; transposition of the great vessels; aortic root dilation) | — | 1 each | — |

The HPO annotations listed on MedGen are: arachnodactyly; clinodactyly of the 5th finger; clinodactyly of toe; complete transposition of great vessels; ostium secundum ASD; aneurysm of aortic root; cavernous hemangioma of brain; low-set ears; seizure; global developmental delay; autistic behavior; intellectual disability; infantile spasms; decreased muscle tone; scoliosis; congenital pectus carinatum; brachycephaly; plagiocephaly; pectus excavatum; sparse hair ([MedGen](https://ncbi.nlm.nih.gov/medgen/C5677000)). Inheritance is coded as HP:0000006 (Autosomal dominant inheritance).

**The 2026 case (PMID: 41853798):**
- Female infant; infantile spasms beginning at 2 months.
- Gesell developmental quotients 65–74 at 8 months. She could not sit independently.
- Growth below −2 SD; normal MRI.
- The authors say she "may progress to moderate ID" (summary-derived).

**Quality of life:** No EQ-5D, SF-36 or other validated quality-of-life data exist. The impact is inferred from intellectual disability, autism and epilepsy where present.

---

## 4. Genetic and Molecular Information

**Gene:** ATP2B1, HGNC:814 (ATP2B1).
- Full name: "ATPase plasma membrane Ca2+ transporting 1", also known as PMCA1.
- Location: 12q21.33.
- NCBI Gene 490; Ensembl ENSG00000070961; UniProt P20020; OMIM 108731 (HGNC REST / OLS4).

**Reported MRD66 variants** (Rahimi 2022, transcript NM_001001323.2; plus the 2026 case):

| Individual | cDNA | Protein | Type | Origin |
|---|---|---|---|---|
| 1 | c.716A>G | p.Asp239Gly | missense | de novo |
| 2 | c.791C>T | p.Thr264Ile | missense | de novo |
| 3 | c.1274C>A | p.Thr425Lys | missense | de novo |
| 4 | c.1376A>G | p.His459Arg | missense | de novo |
| 5 | c.2288G>C | p.Arg763Pro | missense | de novo |
| 6 | c.2365C>T | p.Arg789Cys | missense | de novo (seen once in gnomAD) |
| 7 | c.2470G>A | p.Glu824Lys | missense | de novo |
| 8 | c.2570A>G | p.Gln857Arg | missense | de novo |
| 9 | c.2972G>A | p.Arg991Gln | missense | unknown (parents unavailable) |
| 10 | c.2632C>T | p.Gln878* | nonsense | de novo |
| 11 | c.458G>A | p.Trp153* | nonsense | unknown |
| 12 | c.1789C>T | p.Arg597* | nonsense | unknown |
| 2026 case | c.2140A>C (NM_001366521.1) | p.Thr714Pro | missense | de novo; likely pathogenic (PS2, PM2_Supporting, PP2, PP3) |

**Population frequency and constraint:**
- All variants were absent from gnomAD except individual 6's.
- ATP2B1 is highly constrained: pLI = 1.00 and missense Z = 5.29, with a *"significantly reduced number of truncating and missense variants"* (PMID: 35358416).
- CADD scores were 25.6–32 and REVEL scores 0.85–0.98.
- 7 of the 9 missense variants lie in defined domains (E1-E2 ATPase, cation-transporter ATPase, HAD-like hydrolase). Thr425, Gln857 and Arg991 line the transmembrane Ca²⁺ exit pathway.

**Origin:** Germline, mostly de novo. No somatic role has been described.

**Functional consequence:** Loss of function.
- All 9 missense variants reduced Ca²⁺ export in HEK293 cells: *"all variants lead to a significant decrease in Ca2+ export capacity compared with the wild-type construct"*. Several also mislocalized the protein (PMID: 35358416).
- The nonsense variants are predicted to trigger nonsense-mediated decay. This was not tested.
- The authors favour haploinsufficiency over a dominant-negative effect, citing pLI and overlapping deletion cases **[unverified: Discussion not read]**.

**ClinVar classifications:** Not retrieved directly in this session.

**Modifier genes and epigenetics:** None reported.

**Chromosomal abnormalities:** Deletions at 12q21 that include ATP2B1 are said in the Rahimi Discussion to produce overlapping features **[unverified]**. No DECIPHER data were retrieved.

---

## 5. Environmental Information

No environmental, lifestyle or infectious factors are known. This is a monogenic disorder; nothing is recorded in CTD for it.

---

## 6. Mechanism / Pathophysiology

**Causal chain**

1. A heterozygous germline ATP2B1 variant (de novo missense or nonsense) occurs. *(Human genetics, demonstrated.)*
2. **Branch A (nonsense):** the truncating variant leads to nonsense-mediated mRNA decay, which results in about 50% less PMCA1 protein. *(Inferred from variant position, not tested.)*
   **Branch B (missense):** the substitution destabilizes the protein and/or impairs its trafficking. This leads to retention inside the cell, so less pump reaches the plasma membrane. *(Shown in HEK293/HEK293T: D239G, T264I, R991Q (PMID: 35358416) and T714P (PMID: 41853798).)* It also leads to lower intrinsic transport activity in pump domains and the Ca²⁺ exit pathway. *(Shown: higher τ for Ca²⁺ clearance with all 9 missense variants.)*
3. Less calcium is exported across the plasma membrane, so cytosolic Ca²⁺ is cleared more slowly and resting levels rise. The 2026 study reports a *"significant 2.07-fold increase in basal"* Ca²⁺ in cells expressing the mutant (PMID: 41853798). *(In vitro, demonstrated.)*
4. Abnormal Ca²⁺ homeostasis in neurons, where the brain-predominant ATP2B1a isoform is expressed, is expected to disturb Ca²⁺-dependent signalling, synaptic transmission and neuronal development. *(Inferred; not shown in neurons or animal models of the disorder.)*
5. This results in developmental delay and intellectual disability, autism, and a lower seizure threshold (seizures in about 50%). *(Clinical association; the mechanistic link is inferred.)*
6. A parallel, non-neural branch: PMCA1 is a ubiquitous "housekeeping" pump. Reduced activity in other tissues may explain the variable skeletal, limb, growth and cardiac features. *(Speculative.)* In the biallelic state, more severe loss leads to primary hypoparathyroidism and hypocalcemia (PMID: 37926713), suggesting a role in parathyroid chief cells.

**Supporting detail and terms**

- **Protein function** (UniProt P20020): P-type Ca²⁺-ATPase that is activated by calmodulin. It hydrolyses CHEBI:15422 (ATP) to move CHEBI:29108 (calcium(2+)) out of the cell.
  - GO:0005388 (P-type calcium transporter activity)
  - GO:0016887 (ATP hydrolysis activity)
  - GO:0005516 (calmodulin binding)
- **Processes:**
  - GO:1990034 (calcium ion export across plasma membrane)
  - GO:0006874 (intracellular calcium ion homeostasis)
  - GO:0050804 (modulation of chemical synaptic transmission) — inferred
  - GO:0030182 (neuron differentiation) — inferred
- **Cell types:**
  - CL:0000540 (neuron), plus subtypes CL:0000679 (glutamatergic neuron) and CL:0000617 (GABAergic neuron) — inferred, no cell-type data
  - CL:0000446 (chief cell of parathyroid gland) — biallelic phenotype only
- **Upstream vs downstream:** The variant, loss of protein or misfolding and mistrafficking are upstream. Changes in Ca²⁺ dynamics are midstream. Disordered neuronal circuits and the clinical phenotype are downstream.
- **Not reported:** Immune, metabolic, transcriptomic, proteomic, single-cell or CRISPR-screen data specific to MRD66.

---

## 7. Anatomical Structures Affected

- **Primary:**
  - UBERON:0000955 (brain) and UBERON:0001017 (central nervous system): intellectual disability, autism, seizures.
  - UBERON:0000956 (cerebral cortex) — inferred.
- **Secondary or variable:**
  - UBERON:0002398 (manus) and UBERON:0002387 (pes): clinodactyly, arachnodactyly.
  - Skeleton: scoliosis, pectus.
  - Heart and great vessels: ASD, transposition, aortic root dilation, each in a single individual.
- **Biallelic ATP2B1 only:** UBERON:0001132 (parathyroid gland). Periventricular heterotopia was also seen.
- **Subcellular:** GO:0005886 (plasma membrane), where the wild-type protein sits. Mutant protein accumulates in the cytoplasm. GO:0045202 (synapse) and GO:0042734 (presynaptic membrane) are inferred neuronal sites.
- **Lateralization:** Not applicable; findings are bilateral or systemic. Brain MRI findings varied between individuals.

---

## 8. Temporal Development

- **Onset:** Congenital or infantile. Delays are evident in the first years of life (first words at about 26 months, walking at about 20 months). Seizures can begin as early as 2 months (infantile spasms; PMID: 41853798).
- **Course:** A chronic, lifelong condition with a static developmental course. There is no evidence of regression or neurodegeneration; the oldest reported patient is 51.
- **Natural history:** No staging system or natural-history studies exist.
- **Critical periods:** Infancy, for seizure control (particularly infantile spasms) and early developmental intervention. This is inferred from general neurodevelopmental practice.
- **Remission:** Not described.

---

## 9. Inheritance and Population

- **Inheritance:** Autosomal dominant, HP:0000006 (Autosomal dominant inheritance). Variants are mostly de novo (9 of 12 confirmed, plus the 2026 case).
- **Prevalence and incidence:** Unknown. About 13 MRD66 patients have been published (PMID: 41853798).
- **Penetrance and expressivity:** Expressivity is variable; OMIM and MedGen describe phenotype and severity as highly variable. Penetrance for MRD66 variants cannot be estimated.
  - Milder missense variants (e.g. p.Ile974Val, p.Asp26Asn) cause generalized epilepsy without neurodevelopmental disorder and were inherited within families (PMID: 40834682). This suggests an allelic spectrum.
  - Biallelic loss of function gives a more severe syndrome (PMID: 37926713).
- **Not reported:** Anticipation (not expected), germline mosaicism, founder effects, a role for consanguinity, carrier frequency.
- **Demographics:** Patients have been reported in Europe and North America (2022 consortium cohort) and China (2026 case). The 2022 cohort was 8 male and 4 female, which is too small to infer a sex ratio. Ages range from infancy to 51 years.

---

## 10. Diagnostics

- **Genetic testing is the only definitive diagnostic method.**
  - Trio exome sequencing (NCIT:C101295, Whole Exome Sequencing) identified the cases in 2022 and 2026.
  - Genome sequencing or intellectual disability/epilepsy gene panels that include ATP2B1 are suitable alternatives.
  - Chromosomal microarray can detect 12q21 deletions.
  - Karyotype, FISH, mtDNA and repeat-expansion testing are not informative.
- **Variant interpretation:**
  - Segregation (de novo status, PS2).
  - Absence from gnomAD.
  - Missense constraint.
  - Functional assays: Ca²⁺ extrusion imaging and plasma-membrane localization in HEK293 cells.
- **Ancillary tests:**
  - EEG if seizures are suspected; HP:0002521 (Hypsarrhythmia) is relevant to infantile spasms.
  - Brain MRI; findings are nonspecific.
  - Echocardiography should be considered given the isolated cardiac defects (inferred).
  - Serum calcium and parathyroid hormone are particularly relevant when biallelic variants are suspected (HP:0000829 (Hypoparathyroidism), HP:0002901 (Hypocalcemia)).
- **Biomarkers and omics:** None established.
- **Clinical criteria:** None standardized. There is no recognizable facial gestalt.
- **Differential diagnosis:** Other monogenic intellectual disability/autism/epilepsy disorders, including other calcium-handling or ATPase genes. This is a general consideration; no specific comparison was retrieved.
- **Screening:** No newborn or carrier screening exists. After a proband is diagnosed, parents can be tested.

---

## 11. Outcome / Prognosis

- **Survival:** No mortality data. Adult survival is documented (to 51 years). Life expectancy has not been studied.
- **Morbidity:** Mild–moderate (occasionally more severe) intellectual disability, autism, and epilepsy in about half. Some outcomes were "favourable" in the allelic epilepsy-only group (PMID: 40834682).
- **Prognostic factors:** No genotype–phenotype correlation by domain has been established in the small cohort (PMID: 35358416). The 2026 authors suggested that persistent EEG background abnormality may predict a poorer cognitive outcome (summary-derived).
- **Quality-of-life measures:** None exist.

---

## 12. Treatment

- **No disease-specific or genotype-guided therapy exists.** No clinical trials are registered for MRD66.
- **Supportive care:**
  - Antiseizure medication, NCIT:C264 (Anticonvulsant Agent). No ATP2B1-specific response data exist.
  - Standard infantile-spasm therapies such as NCIT:C87611 (Vigabatrin) or NCIT:C2282 (Corticotropin) would apply in principle, but their use and response were **not reported** in the 2026 case.
  - The 2026 paper mentions a ketogenic diet, but the reference it cites does not support efficacy for this condition (noted inconsistency).
- **Rehabilitation:** NCIT:C15302 (Physical Therapy), NCIT:C121351 (Occupational Therapy), speech/language therapy (no exact NCIT term found), and educational and behavioural support for autism.
- **Pharmacogenomics, gene therapy, ASOs, cell therapy:** None reported.

---

## 13. Prevention

- **Primary prevention:** Not possible, since most variants are de novo.
- **Genetic counseling** (NCIT:C15240, Genetic Counseling):
  - Recurrence risk for parents of a de novo proband is low but not zero, because of possible germline mosaicism (general principle, not documented for ATP2B1).
  - An affected individual has a 50% transmission risk.
  - Prenatal or preimplantation testing is possible once the familial variant is known.
- **Tertiary prevention:** Seizure monitoring, developmental surveillance, and cardiac and skeletal assessment where indicated.
- **Not applicable:** Vaccines, public-health measures, prophylaxis.

---

## 14. Other Species / Natural Disease

- No naturally occurring ATP2B1-related neurodevelopmental disease has been found in animals; no OMIA search was performed.
- ATP2B1 orthologs are conserved across vertebrates and invertebrates, in NCBITaxon:10090 (Mus musculus), NCBITaxon:7955 (Danio rerio) and NCBITaxon:7227 (Drosophila melanogaster). Ortholog gene IDs were not retrieved.
- Not applicable: zoonotic potential, transmission.

---

## 15. Model Organisms

- **Global Pmca1 (Atp2b1) knockout mouse** (NCBITaxon:10090 (Mus musculus); Okunade et al., J Biol Chem 2004, PMID: 15178683):
  - *"Loss of both copies of the gene encoding PMCA1 caused embryolethality"*
  - *"heterozygous mutants had no overt disease phenotype."*
  - Pmca1 heterozygosity unmasked a phenotype on a Pmca4⁻/⁻ background. The authors concluded PMCA1 has *"an essential housekeeping or developmental function."*
  - **Limitation:** Heterozygous mice, the genetic equivalent of MRD66, showed no overt phenotype, and neurobehavioural testing was not reported in the abstract.
- **Smooth-muscle-specific Atp2b1 knockout** (Kobayashi et al., Hypertension 2012, PMID: 22311909):
  - *"KO mice showed significantly higher systolic blood pressure"*, with increased Ca²⁺ in vascular smooth muscle cells (CL:0000359 (vascular associated smooth muscle cell)).
  - This models the blood-pressure GWAS association, not MRD66.
- **Cellular models:** HEK293 and HEK293T cells overexpressing YFP- or mScarlet-tagged ATP2B1a variants, used for Ca²⁺ extrusion and localization (PMIDs 35358416, 41853798). Patient fibroblasts were used for the biallelic case (PMID: 37926713).
- **Gaps:** MGI lists **0 mouse models** for OMIM:619910. No neuron-specific knockout, knock-in of a patient variant, iPSC-derived neurons, zebrafish or fly models of MRD66 were found.
- **Resources:** MGI, IMPC.

---

### Key references
- Rahimi MJ et al. *De novo variants in ATP2B1 lead to neurodevelopmental delay.* Am J Hum Genet 2022;109(5):944–952. PMID: 35358416; doi:10.1016/j.ajhg.2022.03.009; [PMC9118097](https://pmc.ncbi.nlm.nih.gov/articles/PMC9118097/). The PMC page notes a published correction (Am J Hum Genet 2025;112(12):3046), which was not read. PubMed lists a 2025 item with the same title and no abstract (PMID: 41223852), probably that correction.
- Zang H et al. *A novel de novo ATP2B1 variant causes autosomal dominant intellectual developmental disorder 66…* Exp Biol Med 2026;251:10834. PMID: 41853798; doi:10.3389/ebm.2026.10834.
- Yap P et al. *Biallelic ATP2B1 variants as a likely cause of a novel neurodevelopmental malformation syndrome with primary hypoparathyroidism.* Eur J Hum Genet 2024;32:125–129. PMID: 37926713.
- Zhu JH et al. *ATP2B1 variants associated with generalized epilepsy without neurodevelopmental disorders…* Seizure 2025;131:369–377. PMID: 40834682.
- Okunade GW et al. J Biol Chem 2004;279:33742–50. PMID: 15178683.
- Kobayashi Y et al. Hypertension 2012;59:854–60. PMID: 22311909.
- Hirawa N et al. Curr Opin Nephrol Hypertens 2013;22:177–84. PMID: 23324996.
- [MedGen C5677000](https://ncbi.nlm.nih.gov/medgen/C5677000); [MGI OMIM:619910](https://informatics.jax.org/disease/OMIM:619910).

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 11 |
| Resolved | 11 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| References weighed for topical relevance | 11 |
| On topic | 6 |
| Off topic | 0 |

All extracted references resolved successfully.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 57 |
| Resolved | 52 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 4 |
| Terms whose name was checked | 42 |
| Terms named correctly | 42 |
| Terms named as a **different** term | 0 |

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `OMIM:619910` (7 mentions)
- `DOID:0061039` (2 mentions), reported as "Disease Ontology"
- `MEDGEN:1812470` (1 mention)
- `UMLS:C5677000` (1 mention)

52 of 57 terms resolved to a current term; the rest could not be looked up either way.