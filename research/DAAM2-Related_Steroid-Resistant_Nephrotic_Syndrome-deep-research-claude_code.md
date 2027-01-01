---
provider: claude_code
model: claude-haiku-5-5, claude-opus-4-8
cached: false
start_time: '2026-12-24T00:27:38.650359'
end_time: '2026-12-24T00:39:03.858680'
duration_seconds: 685.21
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: DAAM2-Related Steroid-Resistant Nephrotic Syndrome
  mondo_id: MONDO:0035459
  category: Mendelian
  causal_genes: DAAM2
  omim_id: not recorded
  synonyms: DAAM2-associated steroid-resistant nephrotic syndrome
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
  num_turns: 28
  total_cost_usd: 2.2607691
  session_id: 900d19b5-55ec-4214-9fc5-5f583d22bfc8
  stop_reason: end_turn
  permission_denials: 6
  denied_tools:
  - Bash
  tool_calls: 73
  retrieval_calls: 67
  assistant_text_blocks: 15
citation_count: 5
reference_validation:
  total_references: 10
  verified: 9
  not_found: 1
  unverifiable: 0
  confabulation_rate: 0.1
  relevance_assessed: 9
  on_topic: 5
  unresolved_references:
  - DOI:10.1016/j.ajhg.2020.11.008
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 3
  verified: 3
  not_found: 0
  obsolete: 0
  unverifiable: 0
  confabulation_rate: 0.0
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** DAAM2-Related Steroid-Resistant Nephrotic Syndrome
- **MONDO ID:** MONDO:0035459 (if available)
- **Causal gene(s):** DAAM2
- **OMIM:** not recorded
- **Synonyms:** DAAM2-associated steroid-resistant nephrotic syndrome
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **DAAM2-Related Steroid-Resistant Nephrotic Syndrome** covering all of the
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

I'll research this disease now, starting with searches across the key databases. Let me begin with several parallel searches.

Let me fetch the key primary sources in detail.

PMC and Wiley blocked automated fetches. Let me try Europe PMC and the journal site, which usually work.

Let me try the PubMed abstract page and the Helmholtz Munich PDF (likely a full-text copy).

Let me use the NCBI E-utilities API directly via curl, which is designed for programmatic access.

Let me try the E-utilities URL through the web-fetch agent instead.

Excellent — the E-utilities route works. Now let me get the full-text details (variants per family, clinical features) and the 2024 case report. Let me find PMIDs and fetch full text.

I have strong material. Let me make one more attempt at the 2020 paper's full text for the per-family variant table, retrying Europe PMC (the 500 may be transient) and its text-mining annotations API.

Let me pull the actual reported DAAM2 variants from ClinVar and gene details via E-utilities, which are reliable.

I have strong material. Let me nail down the OMIM phenotype number, MONDO ID, and the original 4-family variants via one more search and the Frontiers review table.

Now I have OMIM #619263 (NPHS24). Let me get the OMIM allelic variant details (the authoritative 4-family variant list) and the new 2026 Alport-like case report.

Let me get the original four-family variant table from the MedGen mirror and the Frontiers 2026 review.

Let me get the authoritative NPHS24 clinical description from MedGen and confirm pathogenic variants via a targeted ClinVar query — both through the working E-utilities route.

I have comprehensive primary-source material. Let me get a few remaining identifiers (HGNC ID, model-organism orthologs) to complete the ontology requirements.

I now have enough well-sourced material to write the report. A few primary full texts (PMC, OMIM, Wiley, Springer, Frontiers) refused automated fetches, but I retrieved the key data through NCBI E-utilities (PubMed abstracts, ClinVar, Gene, MedGen cross-references) and web search. I'll flag gaps honestly and note where ontology CURIEs could not be independently verified this session.

---

# Research Report: DAAM2-Related Steroid-Resistant Nephrotic Syndrome

**Interpretation note / disease identity.** This report concerns the Mendelian podocytopathy caused by biallelic (recessive) variants in **DAAM2** (Dishevelled-Associated Activator of Morphogenesis 2), the gene named in the template. In OMIM this disease is **Nephrotic syndrome, type 24 (NPHS24), #619263**, with the gene DAAM2 at **MIM \*606627** (confirmed via NCBI Gene and OMIM search results; [PubMed 33232676](https://pubmed.ncbi.nlm.nih.gov/33232676/)). The disease was first described by Schneider et al. in the *American Journal of Human Genetics* in 2020, who originally proposed the symbol NPHS22 (later standardized to NPHS24).

**Important identifier discrepancy (flagged per template instructions).** The template lists **MONDO:0035459**. In the ClinVar trait cross-references I retrieved, the DAAM2 disease "Nephrotic syndrome, type 24" maps to **MONDO:0031008**, Orphanet **567548**, MedGen **C5543267**, and OMIM **619263** — *not* to MONDO:0035459. Earlier search results indicated **MONDO:0035459** corresponds to "idiopathic multidrug-resistant nephrotic syndrome," a broader/different term that also carries a DAAM2-related ClinGen submission. Because the template instructs me to follow the causal gene (DAAM2), I have researched the DAAM2 disease (= NPHS24 = MONDO:0031008); **I recommend the knowledge-base entry reconcile MONDO:0035459 vs MONDO:0031008 during curation.** (Source: ClinVar trait cross-references via NCBI E-utilities esummary; verified this session.)

**Evidence base and data provenance.** This is an ultra-rare, recently described disorder. The evidence derives almost entirely from **aggregated disease-level literature** — one gene-discovery study with functional validation (Schneider et al. 2020, [PMID 33232676](https://pubmed.ncbi.nlm.nih.gov/33232676/)) plus a small number of subsequent single-family case reports ([PMID 38860410](https://pubmed.ncbi.nlm.nih.gov/38860410/); [PMID 42032623](https://pubmed.ncbi.nlm.nih.gov/42032623/)) and a related non-Mendelian podocyte-biology study in diabetic nephropathy ([PMID 33544843](https://pubmed.ncbi.nlm.nih.gov/33544843/)) — not from large EHR/patient-level registries. Total reported families worldwide are in the single digits.

**Ontology-term caveat.** Per the template's rule to cite only identifiers actually looked up, I provide CURIEs only for terms I verified this session (MONDO, OMIM, Orphanet, NCBI Gene, NCBITaxon 9606). HPO, GO, CL, UBERON, CHEBI, and NCIT services could not be queried (several key hosts refused automated fetches). Where those ontologies apply, I give the **concept in plain language and mark it "CURIE to be mapped in curation"** rather than guess an ID.

---

## 1. Disease Information

**Overview.** DAAM2-related SRNS (NPHS24) is an autosomal recessive **podocytopathy** presenting as **steroid-resistant nephrotic syndrome (SRNS)** — heavy proteinuria and hypoalbuminemia that does not respond to corticosteroids — with **focal segmental glomerulosclerosis (FSGS)** on biopsy and **podocyte foot-process effacement** on electron microscopy, frequently progressing to end-stage renal disease. The underlying defect is dysregulation of the podocyte actin cytoskeleton caused by loss of normal function of the formin DAAM2 ([Schneider et al. 2020, PMID 33232676](https://pubmed.ncbi.nlm.nih.gov/33232676/)).

**Key identifiers (verified this session):**
- **Gene:** DAAM2; NCBI Gene ID **23500**; OMIM gene **606627**; cytoband **6p21.2**; alias **NPHS24** (NCBI Gene esummary).
- **Disease/phenotype:** OMIM **#619263** (Nephrotic syndrome, type 24; NPHS24); **MONDO:0031008**; Orphanet **567548**; MedGen **C5543267** (ClinVar trait cross-references).
- **Template-supplied MONDO:0035459** — see discrepancy note above.
- **MeSH:** The gene-discovery paper is indexed under MeSH *Nephrotic Syndrome/genetics*, *Formins/metabolism*, *Microfilament Proteins/genetics*, *Podocytes/metabolism*, *Actins/metabolism*, *rho GTP-Binding Proteins/genetics* (PubMed MeSH, PMID 33232676). No disease-specific MeSH descriptor for NPHS24 was found.
- **ICD-10/ICD-11:** No DAAM2-specific code. It falls under generic nephrotic-syndrome coding (ICD-10 **N04**, nephrotic syndrome; ICD-11 **GB40.2**/steroid-resistant nephrotic syndrome groupings). *Not independently verified against the ICD browser this session — treat as approximate.*

**Synonyms / alternative names:**
- Nephrotic syndrome, type 24 (NPHS24)
- DAAM2-associated / DAAM2-related steroid-resistant nephrotic syndrome
- DAAM2-related disorder (ClinVar trait label)
- Originally proposed: NPHS22 (Schneider et al. 2020)

---

## 2. Etiology

**Primary cause — genetic.** The disease is **monogenic and autosomal recessive**, caused by **biallelic (homozygous or compound heterozygous) pathogenic variants in DAAM2**. Schneider et al. identified biallelic DAAM2 variants in **four unrelated families with SRNS** by whole-exome sequencing and demonstrated causality through functional rescue experiments ([PMID 33232676](https://pubmed.ncbi.nlm.nih.gov/33232676/); abstract retrieved via E-utilities). There is no environmental, infectious, or acquired cause for the Mendelian form.

**Genetic risk factors.** The causal determinant is biallelic loss-of-normal-function DAAM2 variants (see Section 4). No independent susceptibility loci or modifier genes have been established for the Mendelian disease. The functionally and physically interacting formin **INF2** (itself a well-known FSGS gene) co-localizes and co-immunoprecipitates with DAAM2 in podocytes (PMID 33232676), making it a biologically plausible interacting locus, though no epistatic/modifier relationship has been demonstrated in patients.

**Environmental risk factors.** None established for the Mendelian disease. (Of note, the *separate* observation that DAAM2 protein is **upregulated in acquired diabetic nephropathy and in remnant/hyperfiltering kidneys** — [Qi et al. 2021, PMID 33544843](https://pubmed.ncbi.nlm.nih.gov/33544843/) — concerns acquired podocyte stress, not the inherited disease, and should not be conflated with it.)

**Protective factors.** None reported (genetic or environmental). Not studied — this is too rare for such analyses.

**Gene–environment interactions.** None documented. Not applicable/not studied for this Mendelian disorder.

---

## 3. Phenotypes

Phenotype data come from a small number of reported individuals. Frequencies are qualitative given the tiny N. CURIEs for HPO are to be mapped in curation (HPO not queryable this session); I give the standard HPO concept names.

**Core renal phenotypes** (consistent across reported families; [PMID 33232676](https://pubmed.ncbi.nlm.nih.gov/33232676/)):

| Phenotype (type) | Characteristics | HPO concept (CURIE to map) |
|---|---|---|
| **Steroid-resistant nephrotic syndrome** (clinical/lab) | Onset early childhood; some second-decade onset reported; does not respond to corticosteroids; severe | "Steroid-resistant nephrotic syndrome" |
| **Proteinuria / nephrotic-range proteinuria** (lab) | Heavy; early childhood onset | "Proteinuria" / "Nephrotic range proteinuria" |
| **Hypoalbuminemia** (lab) | Part of nephrotic syndrome | "Hypoalbuminemia" |
| **Focal segmental glomerulosclerosis (FSGS)** (histopathology) | Dominant biopsy finding; progressive | "Focal segmental glomerulosclerosis" |
| **Podocyte foot-process effacement** (EM/pathology) | Shown on electron microscopy | "Podocyte foot process effacement" |
| **Progression to end-stage renal disease / CKD** (clinical) | Common course; progressive | "Stage 5 chronic kidney disease" / "Chronic kidney disease" |

Onset: described as **early childhood** typically, with the OMIM/MedGen summary noting onset of proteinuria and hypoalbuminemia in early childhood and some cases in the second decade (MedGen C5543267 description relayed via search; primary OMIM text not directly retrievable this session). Severity: generally **severe/progressive**. Inheritance: recessive.

**Extended/atypical phenotypes (phenotype-expansion reports — limited evidence, single families):**

- **Extrarenal dysmorphic/skeletal features (2024 Indian siblings; [PMID 38860410](https://pubmed.ncbi.nlm.nih.gov/38860410/)):** short stature, facial dysmorphism, deep-set toenails, myopia, increased calvarial thickness, and sloping ribs, in two siblings homozygous for a nonsense variant. The authors explicitly frame this as *"Expansion of the phenotypic spectrum or a blended phenotype?"* — i.e., it is uncertain whether these features are truly part of the DAAM2 phenotype or reflect a second, coexisting condition.
- **"Alport-like" glomerular picture (2026 single case; [PMID 42032623](https://pubmed.ncbi.nlm.nih.gov/42032623/)):** a young man homozygous for an FH2-domain DAAM2 variant with IgA nephropathy, **diffuse thinning of the glomerular basement membrane**, reduced segmental **type IV collagen α3** glomerular expression, and **bilateral keratoconus**. Presented as a hypothesis-generating broadening of the spectrum, unconfirmed.

**Quality-of-life impact.** No disease-specific QoL instrument data (EQ-5D/SF-36/PROMIS) exist for this ultra-rare disorder. By extrapolation from SRNS/FSGS generally, progression to ESRD imposes major burden (dialysis/transplant dependence); not quantified for DAAM2 specifically — **not available**.

---

## 4. Genetic / Molecular Information

**Causal gene.** **DAAM2** (HGNC symbol DAAM2; NCBI Gene **23500**; OMIM **606627**; chromosome **6p21.2**, GRCh38 NC_000006.12 ~chr6:39,792,375–39,904,868, 33 exons; NCBI Gene esummary). HGNC numeric ID could not be verified this session (genenames.org refused automated fetch) — **CURIE to be mapped in curation.** DAAM2 is a **formin** (Diaphanous-related formin family), an actin-nucleating/elongating protein. NCBI Gene functional summary (verbatim): *"Predicted to enable actin binding activity and small GTPase binding activity. Involved in several processes, including podocyte cell migration; regulation of actin filament polymerization; and regulation of filopodium assembly… Implicated in nephrotic syndrome type 24."*

**Protein domain architecture (formin family):** GTPase-binding domain (GBD), Diaphanous inhibitory domain (DID), coiled-coil/dimerization, **FH1** (profilin/actin-recruiting), **FH2** (the actin-polymerization core that nucleates and elongates linear actin filaments), and C-terminal **DAD** (Diaphanous autoregulatory domain). The 2026 Alport-like case specifically localizes its variant to the **FH2 domain** ([PMID 42032623](https://pubmed.ncbi.nlm.nih.gov/42032623/)).

**Pathogenic variants.** All nomenclature below is on transcript **NM_001201427.2**, verified this session via ClinVar (NCBI E-utilities esummary) unless noted:

| cDNA | Protein | Type | ClinVar germline classification | Trait |
|---|---|---|---|---|
| c.1004G>A | p.Arg335Gln (R335Q) | missense | **Pathogenic** (no assertion criteria) | Nephrotic syndrome, type 24 |
| c.1333C>T | p.Arg445Ter | nonsense | **Pathogenic** (no assertion criteria) | Nephrotic syndrome, type 24 |
| c.361G>C | p.Glu121Gln | missense | **Pathogenic** (no assertion criteria) | Nephrotic syndrome, type 24 |
| c.3083C>T | p.Ser1028Leu (also written S1027L) | missense | Conflicting classifications | Nephrotic syndrome, type 24 |
| c.1745C>A | p.Pro582His | missense | Conflicting classifications | NS type 24; idiopathic multidrug-resistant NS |
| c.196C>T | p.Arg66Ter | nonsense | **Likely pathogenic** | Nephrotic syndrome, type 24 |
| c.3058G>T | p.Gly1020Ter | nonsense | **Likely pathogenic** | Nephrotic syndrome, type 24 |
| c.2945_2957del | p.Lys982fs | frameshift | VUS | Nephrotic syndrome, type 24 |

- The two missense variants **p.Arg335Gln** (OMIM allelic variant .0003, family B1068) and **p.Ser1027/1028Leu** (OMIM .0005) were the functionally characterized founder examples in Schneider et al. 2020; per OMIM (relayed via search) they *"showed variable effects on actin nucleation, actin assembly, and autoregulatory functions."*
- **p.Arg66Ter (c.196C>T)** is the homozygous nonsense variant in the 2024 Indian siblings ([PMID 38860410](https://pubmed.ncbi.nlm.nih.gov/38860410/)), reported in exon 3.
- **Variant-nomenclature caution:** Secondary sources disagree on some residues (e.g., p.Arg335Gln vs p.Arg335His/p.Arg335Trp; p.Ser1027Leu vs p.Ser1028Leu vs the implausible "p.Ser103Leu" in one table). The ClinVar/NM_001201427.2 values above are the ones I verified; the per-family assignment for all five original variants could not be fully retrieved because the primary full text (PMC7820625) and OMIM allelic-variant page refused automated access this session.

**Variant class summary:** mixture of **missense** (altering FH2/regulatory function) and **truncating** (nonsense/frameshift, loss of function). The MeSH indexing of the discovery paper includes *Mutation, Missense*. The spectrum is consistent with **loss of normal DAAM2 actin-regulatory function** rather than classic gain-of-function.

**Allele frequency / population databases.** Not retrieved this session for individual variants; these are rare/private variants. The broad ClinVar landscape for DAAM2 is dominated by **VUS and benign** calls (hundreds of entries), with only a handful of pathogenic/likely-pathogenic alleles — consistent with an ultra-rare cause (gnomAD not queried this session).

**Somatic vs germline:** entirely **germline** (constitutional, recessive). Not a somatic/cancer gene in this context.

**Functional consequence:** **Loss of normal function / hypomorphic** actin-regulatory activity; in vitro the patient variants altered actin nucleation, assembly, and autoregulation, and failed to rescue podocyte defects (PMID 33232676). No established dominant-negative mechanism in patients (disease is recessive).

**Modifier genes / epigenetics / chromosomal abnormalities.** None established. A large chromosome-6 copy-number gain spanning the DAAM2 region exists in ClinVar but is a nonspecific multi-gene CNV, not an NPHS24 mechanism. No epigenetic data specific to this disease.

---

## 5. Environmental Information

**Not applicable to the Mendelian disease.** There are no established toxic, radiation, occupational, lifestyle, or infectious triggers for DAAM2-related SRNS; it is determined by genotype. (The acquired-disease DAAM2 upregulation in diabetic nephropathy, [PMID 33544843](https://pubmed.ncbi.nlm.nih.gov/33544843/), is a distinct context.)

---

## 6. Mechanism / Pathophysiology

### Ordered causal chain (initiating lesion → clinical manifestation)

1. **Biallelic loss-of-function/hypomorphic DAAM2 variants** (missense in regulatory/FH2 regions, or truncating) **lead to** a formin with impaired actin-regulatory activity. *(Demonstrated: in vitro actin assays showed altered nucleation/assembly/autoregulation; PMID 33232676.)*
2. Impaired DAAM2 **results in** dysregulated **actin filament polymerization and filopodium assembly** in podocytes. *(Demonstrated: WT DAAM2 cDNA rescued filopodia and migration in knockdown podocytes; patient missense cDNAs did not.)*
3. Because DAAM2 **co-localizes and physically interacts (co-immunoprecipitates) with INF2** — another actin-regulating formin mutated in FSGS — defective DAAM2 **leads to** broader disruption of the coordinated podocyte actin-remodeling machinery. *(Demonstrated: co-IP/co-localization; PMID 33232676.)*
4. Actin dysregulation **results in** failure of the podocyte to maintain its specialized actin-based architecture (foot processes and the slit diaphragm cytoskeleton). *(Inferred from cell and organism assays plus patient EM.)*
5. This **leads to** **foot-process effacement** and loss of the glomerular filtration barrier. *(Demonstrated in patients by EM; developmentally corroborated by Xenopus daam2 knockout showing glomerular maldevelopment rescued by WT DAAM2 mRNA.)*
6. Barrier failure **results in** **massive proteinuria → hypoalbuminemia → nephrotic syndrome**, which is **steroid-resistant** because the lesion is structural/genetic, not immune-responsive. *(Clinical observation.)*
7. Ongoing podocyte injury/loss **leads to** **FSGS** and **progression to ESRD**. *(Clinical/histologic observation.)*

Branch (hypothesis-generating, single reports): FH2-domain variants may additionally **lead to** glomerular basement-membrane/collagen-IV disturbance producing an **"Alport-like" picture** ([PMID 42032623](https://pubmed.ncbi.nlm.nih.gov/42032623/), *stated as an unconfirmed hypothesis*).

### Detail by category

- **Molecular pathways.** DAAM2 is a **Dishevelled (Dvl)-associated formin** in the formin family; the Daam subfamily links to **Wnt/Dishevelled signaling** (and, for Daam1, the Wnt/planar-cell-polarity pathway in mouse — [PMC7192421](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC7192421/)). In cultured podocytes, DAAM2 knockdown **activated Wnt/β-catenin signaling and downregulated mTORC1 and Rho activity** ([Qi et al. 2021, PMID 33544843](https://pubmed.ncbi.nlm.nih.gov/33544843/)). The discovery paper emphasizes **RhoA/rho-GTPase–coupled actin regulation** (MeSH *rho GTP-Binding Proteins/genetics*). *Caveat: Wnt/mTORC1/Rho findings are from acquired-disease/cell models, not from DAAM2-mutant patient kidneys.* [Pathway concepts: Wnt signaling, mTORC1 signaling, Rho GTPase cycle — GO/Reactome CURIEs to be mapped in curation.]
- **Cellular processes.** Regulation of actin filament polymerization, filopodium assembly, podocyte (cell) migration; cytoskeletal remodeling. [GO concepts to map: "regulation of actin filament polymerization," "regulation of filopodium assembly," "cell migration."]
- **Protein dysfunction.** Loss/impairment of formin FH2-mediated actin nucleation/elongation and FH1/DAD-mediated regulation; a hypomorphic actin-assembly machine.
- **Metabolic / biochemical.** No specific enzyme-deficiency or metabolite defect; the "biochemical abnormality" is defective actin-polymerization catalysis by the formin.
- **Immune involvement.** None primary; steroid resistance reflects a non-immune, structural podocyte defect.
- **Tissue-damage mechanism.** Podocyte cytoskeletal failure → foot-process effacement → podocyte injury/depletion → segmental sclerosis (FSGS) → progressive nephron loss.
- **Molecular profiling.** DAAM2 was identified in diabetic-nephropathy kidneys by **proteomics + RNA sequencing** as a podocyte-restricted differentially expressed protein ([PMID 33544843](https://pubmed.ncbi.nlm.nih.gov/33544843/)). No disease-specific single-cell/spatial/multi-omics datasets for Mendelian NPHS24 were found.
- **Functional genomics / model perturbation.** siRNA knockdown in human podocytes (migration/filopodia assays); **Xenopus tropicalis daam2 CRISPR knockout** (actin dysregulation, glomerular/pronephros maldevelopment, rescued by WT mRNA); pharmacologic rescue with the **formin activator IMM-01** restoring filopodia (PMID 33232676).

---

## 7. Anatomical Structures Affected

- **Primary organ:** **Kidney**, specifically the **glomerulus** — and within it the **glomerular visceral epithelial cell (podocyte)** and its foot processes / slit diaphragm. [UBERON "glomerulus"/"renal glomerulus"; CL "podocyte" — CURIEs to map.]
- **Tissue/cell level:** glomerular filtration barrier; podocyte is the targeted cell type. Secondary involvement of the glomerular basement membrane and type IV collagen suggested in one atypical case ([PMID 42032623](https://pubmed.ncbi.nlm.nih.gov/42032623/)).
- **Subcellular level:** the podocyte **actin cytoskeleton** (and filopodia); cytoplasmic localization of DAAM2 (abstract: DAAM2 localizes to cytoplasm in podocytes and kidney; NCBI Gene also notes nucleoplasm localization). [GO cellular-component "actin cytoskeleton," "filopodium," "cytoplasm" — CURIEs to map.]
- **Secondary/systemic:** consequences of nephrotic syndrome and CKD (edema, hypoalbuminemia, eventual ESRD requiring renal replacement). Reported extrarenal features in the expanded phenotype (skeletal/facial dysmorphism, eye — myopia/keratoconus) are of uncertain attribution.
- **Lateralization:** **bilateral** (systemic genetic kidney disease affecting both kidneys).
- **Body systems:** urinary/renal (primary); possibly ocular and skeletal in atypical reports (uncertain).

---

## 8. Temporal Development

- **Onset:** typically **early childhood** (proteinuria/hypoalbuminemia); some cases reported in the **second decade** (MedGen C5543267 summary relayed via search; primary OMIM text not directly retrievable). Congenital onset is implied by one 2026 report's framing ("congenital NPHS24"), though age-of-onset detail per family was not fully retrievable.
- **Onset pattern:** chronic/insidious proteinuric kidney disease.
- **Progression:** **progressive**, from nephrotic syndrome → FSGS → **chronic kidney disease / end-stage renal disease.** Rate variable.
- **Course:** chronic, lifelong; **steroid-resistant** (no corticosteroid-induced remission).
- **Remission:** spontaneous remission not described; by definition does not remit with steroids.
- **Critical window:** earliest opportunity is at genetic diagnosis — genotype-driven management (avoiding futile immunosuppression, planning for transplant). No proven disease-modifying intervention window is established.

---

## 9. Inheritance and Population

- **Inheritance:** **Autosomal recessive** (biallelic homozygous or compound-heterozygous DAAM2 variants). Rated "Green/strong" for NPHS24 in Genomics England and PanelApp Australia (upgraded from amber/moderate to green), though one gene-validity summary (GeneBe) labels it "limited." [MONDO:0031008; OMIM 619263.]
- **Penetrance / expressivity:** Presumed high penetrance for the renal phenotype in biallelic carriers, but formal penetrance/expressivity estimates are **not established** (too few families). Expressivity appears variable at the extrarenal level (dysmorphism/Alport-like features in isolated families).
- **Anticipation / mitochondrial / repeat expansion:** Not applicable (not a repeat or mitochondrial disorder).
- **Consanguinity / founder effects:** Homozygous variants in reported families (e.g., the 2024 Indian siblings homozygous for p.Arg66Ter) suggest consanguinity/founder context in some; specific consanguinity statements were not fully retrievable from primary full texts this session. No established founder allele.
- **Carrier frequency:** Not established; expected very low.
- **Epidemiology:** **Ultra-rare.** Fewer than ~10 families reported worldwide as of this report. Prevalence/incidence per 100,000 **not available** (below registry thresholds). Schneider et al. identified only four families in a large international SRNS cohort; a subsequent screen of a large nephrotic-syndrome cohort reportedly found no additional cases, underscoring rarity.
- **Demographics / geography:** Reported families include Middle Eastern/Egyptian (original cohort context), South Asian (India, 2024), and East Asian (China, 2026) origins — i.e., **globally distributed, not population-restricted.** No confirmed sex bias (autosomal recessive; male:female ~1:1 expected). Age distribution skews pediatric.

---

## 10. Diagnostics

- **Clinical/lab tests:** Urinalysis and urine protein quantification (nephrotic-range proteinuria), serum albumin (hypoalbuminemia), serum creatinine/eGFR for kidney function, lipid panel (nephrotic dyslipidemia). [LOINC codes not queried this session.]
- **Biopsy / pathology:** **Kidney biopsy** showing **FSGS** on light microscopy and **foot-process effacement** on **electron microscopy** is the characteristic structural signature (PMID 33232676). The 2026 atypical case additionally showed GBM thinning and reduced α3(IV) collagen staining ([PMID 42032623](https://pubmed.ncbi.nlm.nih.gov/42032623/)).
- **Imaging:** Renal ultrasound is supportive/nonspecific; no disease-specific imaging finding.
- **Genetic testing — the definitive diagnostic:** Because DAAM2-SRNS is indistinguishable clinically from other monogenic SRNS, diagnosis rests on genetics. Recommended approaches:
  - **Whole-exome sequencing (WES)** — the method by which the disease was discovered and most families identified (PMID 33232676; 38860410).
  - **Whole-genome sequencing (WGS)** and **targeted SRNS/podocytopathy gene panels** (DAAM2 is on proteinuric-renal-disease panels, e.g., Genomics England PanelApp panel 106 — "green") are appropriate; single-gene DAAM2 testing is reasonable only when phenotype/family points specifically.
  - Variant interpretation per **ACMG/AMP** guidelines; submit to ClinVar (current ClinVar DAAM2 landscape is dominated by VUS, so functional/segregation evidence is often needed).
  - Chromosomal microarray/karyotype/FISH/mtDNA/repeat-expansion testing: **not indicated** (point-mutation, autosomal recessive disease).
- **Omics-based diagnostics:** none clinically validated for this disease.
- **Clinical criteria / differential diagnosis:** Diagnose SRNS clinically (steroid-resistant nephrotic syndrome), confirm FSGS histologically, then **differentiate from the many other monogenic SRNS/FSGS genes** — e.g., NPHS1, NPHS2 (podocin), WT1, INF2, TRPC6, ACTN4, and other podocyte-cytoskeleton genes — by gene panel/exome. INF2 is of particular interest given its physical interaction with DAAM2.
- **Screening:** Cascade/carrier testing of relatives once the familial variant is known; prenatal/preimplantation testing possible for known biallelic familial variants. No population newborn screening.

---

## 11. Outcome / Prognosis

- **Renal prognosis:** Guarded. The phenotype is **progressive SRNS/FSGS with risk of ESRD** requiring dialysis or kidney transplantation (PMID 33232676; GeneCards/MalaCards describe progression to end-stage renal failure). Precise 5-/10-year renal-survival figures are **not available** (too few patients).
- **Response to therapy:** By definition **steroid-resistant**; monogenic SRNS generally also responds poorly to calcineurin inhibitors, which informs prognosis.
- **Transplant:** Because the defect is intrinsic to the podocyte (genetic), **post-transplant recurrence risk is expected to be low** compared with "primary"/circulating-factor FSGS — a general principle for monogenic podocytopathies (not specifically quantified for DAAM2). 
- **Mortality / life expectancy / QoL:** Driven by CKD/ESRD and its complications; no disease-specific mortality or validated QoL data exist.
- **Prognostic factors:** Biallelic truncating vs missense genotype, age of onset, and rate of GFR decline are plausible prognostic variables but **not formally validated** for DAAM2.

---

## 12. Treatment

**No DAAM2-specific or disease-modifying therapy is approved.** Management is that of genetic SRNS/FSGS and CKD. [NCIT CURIEs to be mapped in curation.]

- **Pharmacotherapy / general SRNS management:**
  - Corticosteroids are, by definition, **ineffective** (steroid-resistant); genetic confirmation supports **limiting/avoiding prolonged immunosuppression**.
  - **Supportive renoprotection:** RAAS blockade (ACE inhibitors / angiotensin-receptor blockers) to reduce proteinuria; management of edema (diuretics, salt restriction), dyslipidemia, and thrombotic risk. (Standard nephrotic-syndrome care; DAAM2-specific trials do not exist.)
  - *Mechanistic note on RAAS:* In acquired models, ACE inhibition significantly reduced glomerular DAAM2 ([PMID 33544843](https://pubmed.ncbi.nlm.nih.gov/33544843/)) — interesting but not a validated indication for the Mendelian disease.
- **Pharmacogenomics:** none established.
- **Advanced/experimental therapeutics:** None in trials for DAAM2 specifically. The discovery authors proposed that **DAAM2-associated SRNS "may be amenable to treatment using actin-regulating compounds,"** supported by the formin activator **IMM-01** rescuing filopodia in vitro (PMID 33232676) — a preclinical lead, **not a clinical therapy** and no NCT identifier.
- **Surgical/interventional & renal replacement:** For ESRD — **dialysis and kidney transplantation** (standard). 
- **Supportive/rehabilitative:** Nutrition, infection prophylaxis during nephrosis, pediatric nephrology multidisciplinary care.
- **Personalized medicine:** Genotype-guided decision to **avoid futile immunosuppression** and proceed to supportive care/transplant planning is the main precision-medicine application today.

---

## 13. Prevention

- **Primary prevention:** None possible (constitutional genetic disease). 
- **Reproductive/genetic prevention:** **Genetic counseling** for autosomal recessive recurrence risk (25% for carrier couples), **carrier/cascade testing** of relatives, and options of **prenatal diagnosis / preimplantation genetic testing** for known biallelic familial variants.
- **Secondary prevention:** Early genetic diagnosis to avoid harmful prolonged immunosuppression and to begin renoprotection (RAAS blockade) early.
- **Tertiary prevention:** CKD complication management, blood-pressure control, timely transplant planning.
- **Immunization / public-health / environmental interventions:** Not applicable beyond standard CKD/immunosuppression vaccination practice.

---

## 14. Other Species / Natural Disease

- **Taxonomy / orthologs (verified this session via NCBI Gene):**
  - Human DAAM2 — NCBI Gene **23500**; **NCBITaxon:9606** (*Homo sapiens*).
  - Mouse *Daam2* — NCBI Gene **76441**; chromosome 17 (*Mus musculus*; NCBITaxon 10090 — name confirmed, numeric taxid not separately retrieved).
  - *Xenopus tropicalis* *daam2* — NCBI Gene **101731433**; chromosome 5 (*Xenopus tropicalis*).
- **Natural disease in other species / veterinary relevance:** **None reported** (no OMIA entry retrieved; no naturally occurring animal DAAM2 nephropathy known). VBO breed terms not applicable.
- **Comparative biology:** DAAM2 is **evolutionarily conserved** (formin family present across vertebrates and invertebrates). Daam1/Daam2 function in Wnt/PCP and actin regulation is conserved; mouse *Daam1/Daam2* double loss causes placental defects and embryonic lethality ([PMC7192421](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC7192421/)).
- **Transmission / zoonosis:** Not applicable (non-infectious genetic disease).

---

## 15. Model Organisms

- **Xenopus tropicalis (frog):** The validating in-vivo model. **CRISPR knockout of *daam2*** produced **actin dysregulation and glomerular/pronephros maldevelopment**, **rescued by wild-type human DAAM2 mRNA** but not by mutant — directly supporting causality and the actin-dysregulation mechanism ([PMID 33232676](https://pubmed.ncbi.nlm.nih.gov/33232676/)). Strength: demonstrates in-vivo glomerular requirement and allows rescue/structure-function testing. Limitation: pronephric kidney differs from mammalian metanephros; developmental readout rather than chronic progressive FSGS/ESRD.
- **Cultured human podocytes (in vitro):** siRNA **DAAM2 knockdown** impairs **migration and filopodium formation**; **WT cDNA rescues, patient missense cDNAs do not**; **IMM-01 (formin activator) rescues filopodia** (PMID 33232676). In a separate acquired-disease context, podocyte DAAM2 knockdown altered adhesion, migration, Wnt/β-catenin, mTORC1, and Rho ([PMID 33544843](https://pubmed.ncbi.nlm.nih.gov/33544843/)). Strength: mechanistic/pharmacologic dissection. Limitation: cell line, not tissue.
- **In vitro biochemistry:** purified-protein actin-assembly (e.g., pyrene) assays showed patient variants alter DAAM2 actin nucleation/assembly/autoregulation (PMID 33232676).
- **Mouse:** No published DAAM2-specific podocyte/kidney disease model was retrieved; *Daam1/Daam2* double-knockout studies address embryonic/placental roles (PMC7192421), not an NPHS24 model. A dedicated mouse NPHS24 model appears to be a gap.
- **Resources:** MGI (mouse *Daam2*, Gene 76441), Xenbase/NCBI (*X. tropicalis daam2*, Gene 101731433). IMPC/KOMP status not checked this session.

---

## Key References (retrieved this session)

1. **Schneider R, Deutsch K, Hoeprich GJ, … Goode BL, Hildebrandt F.** "DAAM2 Variants Cause Nephrotic Syndrome via Actin Dysregulation." *Am J Hum Genet.* 2020 Dec 3;107(6):1113–1128. **PMID 33232676**; DOI 10.1016/j.ajhg.2020.11.008; PMCID PMC7820625. *(Gene discovery; 4 families; functional rescue; Xenopus KO; INF2 interaction; IMM-01; MeSH: Formins, Microfilament Proteins/genetics, Podocytes, Actins, rho GTP-Binding Proteins.)* — citation/abstract/MeSH verified via NCBI E-utilities.
2. **Pragna Lakshmi T, Saini N, Shah MA, Gowrishankar S, Dalal A, Ranganath P.** "Short stature and dysmorphic features in Asian Indian siblings with DAAM2-associated steroid-resistant nephrotic syndrome: Expansion of the phenotypic spectrum or a blended phenotype?" *Clin Genet.* 2024 Oct;106(4):494–499. **PMID 38860410**; DOI 10.1111/cge.14565. *(5th family / first from India; homozygous c.196C>T p.Arg66Ter; short stature + dysmorphism.)*
3. **Qi C, Alsomali F, Zhong J, Harris RC, Kon V, Yang H, Fogo AB.** "Increased dishevelled associated activator of morphogenesis 2, a new podocyte-associated protein, in diabetic nephropathy." *Nephrol Dial Transplant.* 2021 May 27;36(6):1006–1016. **PMID 33544843**; DOI 10.1093/ndt/gfab014. *(Podocyte-restricted DAAM2; Wnt/β-catenin↑, mTORC1↓, Rho↓, adhesion↑, migration↓ on knockdown; acquired-disease context.)*
4. **Yang D, Chen H, Fan Z, Fan J.** "Disheveled associated activator of morphogenesis 2 variants may produce alport-like changes: a case report." *Mol Cytogenet.* 2026 Apr;19(1):23. **PMID 42032623**; DOI 10.1186/s13039-026-00764-5. *(Homozygous FH2-domain variant; IgA nephropathy + GBM thinning + reduced α3(IV) collagen + keratoconus; proposed spectrum expansion.)*
5. Supporting identifiers verified via **NCBI Gene** (DAAM2 ID 23500; mouse 76441; *X. tropicalis* 101731433), **ClinVar** (variant table, trait cross-refs: MONDO:0031008, Orphanet 567548, MedGen C5543267, OMIM 619263), and **OMIM** entries #619263 / \*606627 (via search). Mouse *Daam1/Daam2* embryonic study: PMC7192421.

---

## Summary of gaps / data not retrievable this session

- Primary **full text** of Schneider et al. 2020 (PMC), **OMIM** entry pages, the **Wiley** 2024 and **Springer** 2026 full texts, the **Frontiers 2026** review, and **HGNC/gnomAD** pages refused automated fetches; I used PubMed abstracts, ClinVar, NCBI Gene, and MedGen cross-references (all via E-utilities) plus web-search summaries instead.
- The complete **per-family variant/zygosity/consanguinity table** for the four original families could not be fully assembled from primary text; the verified pathogenic/likely-pathogenic variants are listed from ClinVar (Section 4).
- **HPO/GO/CL/UBERON/CHEBI/NCIT CURIEs** were not independently verified and are flagged "to be mapped in curation"; **MONDO (0031008), OMIM, Orphanet, NCBI Gene, and NCBITaxon:9606** are verified.
- No epidemiologic rates, QoL instrument data, mouse NPHS24 model, or clinical-trial (NCT) entries exist for this ultra-rare disease.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 10 |
| Resolved | 9 |
| Unresolved (possible confabulation) | 1 |
| Unverifiable | 0 |
| References weighed for topical relevance | 9 |
| On topic | 5 |
| Off topic | 0 |

### Unresolved references

These identifiers did not resolve to a record and may be fabricated. A lookup that failed for transport reasons is indistinguishable from one that failed because the record does not exist, so spot-check before acting on them:

- `DOI:10.1016/j.ajhg.2020.11.008` (1 mention) - Identifier did not resolve to a record

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 3 |
| Resolved | 3 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 0 |

Every term resolved, and every label the report gave matched.